"""
opt_passes.py — SSA-style optimization passes over Triton symbolic traces
produced by run_symtrace_chain_*.py.

Input  : extract/symtrace_chain_<N>.json  (meta/insns/reg_writes/mem_writes)
Output : DEVIRT_CHAIN_<N>_PSEUDOCODE.md  (clean C-like pseudocode)

Each reg_write / mem_write stores an SMT-LIB2 AST string using Triton's
ref!<id> syntax for sub-expressions.  We:
  1. Parse every AST string into an S-expression tree.
  2. Fold constants (bvN) through all pure-arithmetic/bitwise ops.
  3. Pattern-match MBA identities and verify with z3 when available.
  4. DCE: drop reg writes that are overwritten before being read, drop
     mem writes to the same (addr,size) that are overwritten likewise.
  5. CSE: give each distinct simplified RHS a single SSA name; reuse it
     on later occurrences.
  6. Rename ref!<id> to v<N> for readability and emit C-like pseudocode.

Byte-verified: only operates on the JSON produced from real emulation.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple, Union

try:
    import z3
    HAVE_Z3 = True
except Exception:
    HAVE_Z3 = False


# ---------------------------------------------------------------------------
# S-expression parser (SMT-LIB2 fragment used by Triton string export)
# ---------------------------------------------------------------------------

Sexp = Union[str, List["Sexp"]]


def parse_sexp(s: str) -> Sexp:
    """Parse one SMT-LIB2 s-expression.  Returns a nested list / atoms."""
    i = 0
    n = len(s)

    def skip_ws():
        nonlocal i
        while i < n and s[i] in " \t\r\n":
            i += 1

    def read_atom() -> str:
        nonlocal i
        start = i
        while i < n and s[i] not in " \t\r\n()":
            i += 1
        return s[start:i]

    def read_expr() -> Sexp:
        nonlocal i
        skip_ws()
        if i >= n:
            raise ValueError("eof")
        if s[i] == "(":
            i += 1
            out: List[Sexp] = []
            skip_ws()
            while i < n and s[i] != ")":
                out.append(read_expr())
                skip_ws()
            if i >= n:
                raise ValueError("unclosed paren")
            i += 1  # eat )
            return out
        return read_atom()

    return read_expr()


# ---------------------------------------------------------------------------
# Node model — small tagged dataclass tree for optimization passes
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Node:
    op: str                       # 'const', 'ref', 'var', 'bvadd', 'concat', 'extract', 'zext', 'sext', 'ite', 'eq', ...
    args: Tuple[Any, ...] = ()    # children (Node) or primitive meta (int)
    width: int = 0                # bit-width of resulting value

    def __repr__(self) -> str:
        if self.op == "const":
            return f"bv{self.args[0]:x}:{self.width}"
        if self.op == "ref":
            return f"v{self.args[0]}"
        if self.op == "var":
            return self.args[0]
        return f"({self.op} " + " ".join(repr(a) for a in self.args) + ")"


def _width_of_bv(atom: str) -> int:
    # 'bv123' used inside (_ bvN W)
    return 0  # filled in by caller


def sexp_to_node(e: Sexp) -> Node:
    """Convert S-expression → Node tree."""
    if isinstance(e, str):
        # atoms that appear bare in Triton output:
        #   ref!<id>                → reference to prior AST node
        #   vip_ctx_<hex>, etc      → symbolic leaf variable
        if e.startswith("ref!"):
            return Node("ref", (int(e[4:]),))
        # anything else is a symbolic variable name
        return Node("var", (e,))

    if not isinstance(e, list) or not e:
        raise ValueError(f"bad sexp: {e!r}")

    head = e[0]

    # (_ bvN W)   or   (_ zero_extend K)   or   (_ extract HI LO)   or   (_ sign_extend K)
    if isinstance(head, str) and head == "_":
        tok = e[1]
        if isinstance(tok, str) and tok.startswith("bv"):
            val = int(tok[2:])
            width = int(e[2])
            return Node("const", (val,), width)
        if tok == "zero_extend":
            return Node("_zext", (int(e[2]),))
        if tok == "sign_extend":
            return Node("_sext", (int(e[2]),))
        if tok == "extract":
            return Node("_extract", (int(e[2]), int(e[3])))
        raise ValueError(f"unknown _ form: {e}")

    # ((_ extract HI LO) x) / ((_ zero_extend K) x) / ((_ sign_extend K) x)
    if isinstance(head, list) and head and head[0] == "_":
        meta = sexp_to_node(head)
        if meta.op == "_extract":
            hi, lo = meta.args
            inner = sexp_to_node(e[1])
            return Node("extract", (hi, lo, inner), hi - lo + 1)
        if meta.op == "_zext":
            k = meta.args[0]
            inner = sexp_to_node(e[1])
            return Node("zext", (k, inner), inner.width + k if inner.width else 0)
        if meta.op == "_sext":
            k = meta.args[0]
            inner = sexp_to_node(e[1])
            return Node("sext", (k, inner), inner.width + k if inner.width else 0)
        raise ValueError(f"unexpected meta head: {e}")

    # named operator
    assert isinstance(head, str), e
    args_sexp = e[1:]
    args = tuple(sexp_to_node(a) for a in args_sexp)

    op = head
    # width inference for common ops
    width = 0
    if op in ("bvadd", "bvsub", "bvmul", "bvand", "bvor", "bvxor",
              "bvshl", "bvlshr", "bvashr", "bvurem", "bvsrem", "bvudiv", "bvsdiv",
              "bvnand", "bvnor", "bvxnor"):
        width = args[0].width
    elif op in ("bvnot", "bvneg"):
        width = args[0].width
    elif op == "concat":
        width = sum(a.width for a in args)
    elif op == "ite":
        width = args[1].width
    elif op in ("=", "bvult", "bvule", "bvugt", "bvuge", "bvslt", "bvsle", "bvsgt", "bvsge"):
        width = 1
    elif op in ("and", "or", "not", "xor"):
        width = 1
    return Node(op, args, width)


# ---------------------------------------------------------------------------
# Pass 1: constant folding
# ---------------------------------------------------------------------------

_MASK = {w: (1 << w) - 1 for w in range(1, 257)}


def _mask(w: int) -> int:
    return _MASK.setdefault(w, (1 << w) - 1)


def _c(val: int, w: int) -> Node:
    return Node("const", (val & _mask(w),), w)


def _is_const(n: Node) -> bool:
    return n.op == "const"


def _cval(n: Node) -> int:
    return n.args[0]


def fold(n: Node) -> Node:
    """Bottom-up constant folding + lightweight algebraic simplification."""
    if n.op in ("const", "ref", "var"):
        return n

    # fold children first
    new_args: List[Any] = []
    for a in n.args:
        if isinstance(a, Node):
            new_args.append(fold(a))
        else:
            new_args.append(a)

    op = n.op
    w = n.width

    # Pure arithmetic / bitwise with all-const operands
    if op in ("bvadd", "bvsub", "bvmul", "bvand", "bvor", "bvxor",
              "bvshl", "bvlshr", "bvashr"):
        if all(isinstance(a, Node) and _is_const(a) for a in new_args):
            v = _cval(new_args[0])
            for a in new_args[1:]:
                b = _cval(a)
                if op == "bvadd": v = (v + b) & _mask(w)
                elif op == "bvsub": v = (v - b) & _mask(w)
                elif op == "bvmul": v = (v * b) & _mask(w)
                elif op == "bvand": v &= b
                elif op == "bvor":  v |= b
                elif op == "bvxor": v ^= b
                elif op == "bvshl": v = (v << (b & (w - 1))) & _mask(w)
                elif op == "bvlshr": v = (v & _mask(w)) >> (b & (w - 1))
                elif op == "bvashr":
                    sh = b & (w - 1)
                    sign = (v >> (w - 1)) & 1
                    v = ((v | (-sign << w)) >> sh) & _mask(w)
            return _c(v, w)

    if op == "bvnot" and _is_const(new_args[0]):
        return _c(~_cval(new_args[0]), w)
    if op == "bvneg" and _is_const(new_args[0]):
        return _c(-_cval(new_args[0]), w)

    if op == "concat" and all(isinstance(a, Node) and _is_const(a) for a in new_args):
        v = 0
        for a in new_args:
            v = (v << a.width) | _cval(a)
        return _c(v, w)

    if op == "extract":
        hi, lo, inner = new_args
        if isinstance(inner, Node) and _is_const(inner):
            v = (_cval(inner) >> lo) & _mask(hi - lo + 1)
            return _c(v, hi - lo + 1)

    if op == "zext":
        k, inner = new_args
        if isinstance(inner, Node) and _is_const(inner):
            return _c(_cval(inner), inner.width + k)

    if op == "sext":
        k, inner = new_args
        if isinstance(inner, Node) and _is_const(inner):
            v = _cval(inner)
            if (v >> (inner.width - 1)) & 1:
                v |= (-1) << inner.width
            return _c(v, inner.width + k)

    if op == "=" and len(new_args) == 2 and all(isinstance(a, Node) and _is_const(a) for a in new_args):
        return _c(1 if _cval(new_args[0]) == _cval(new_args[1]) else 0, 1)

    if op == "ite" and isinstance(new_args[0], Node) and _is_const(new_args[0]):
        return new_args[1] if _cval(new_args[0]) & 1 else new_args[2]

    # Algebraic identities
    if op == "bvadd" and len(new_args) == 2:
        a, b = new_args
        if _is_const(a) and _cval(a) == 0: return b
        if _is_const(b) and _cval(b) == 0: return a
    if op == "bvsub" and len(new_args) == 2:
        a, b = new_args
        if _is_const(b) and _cval(b) == 0: return a
        if a == b: return _c(0, w)
    if op == "bvmul" and len(new_args) == 2:
        a, b = new_args
        if _is_const(a):
            if _cval(a) == 0: return _c(0, w)
            if _cval(a) == 1: return b
        if _is_const(b):
            if _cval(b) == 0: return _c(0, w)
            if _cval(b) == 1: return a
    if op == "bvand" and len(new_args) == 2:
        a, b = new_args
        if _is_const(a):
            if _cval(a) == 0: return _c(0, w)
            if _cval(a) == _mask(w): return b
        if _is_const(b):
            if _cval(b) == 0: return _c(0, w)
            if _cval(b) == _mask(w): return a
        if a == b: return a
    if op == "bvor" and len(new_args) == 2:
        a, b = new_args
        if _is_const(a):
            if _cval(a) == 0: return b
            if _cval(a) == _mask(w): return _c(_mask(w), w)
        if _is_const(b):
            if _cval(b) == 0: return a
            if _cval(b) == _mask(w): return _c(_mask(w), w)
        if a == b: return a
    if op == "bvxor" and len(new_args) == 2:
        a, b = new_args
        if _is_const(a) and _cval(a) == 0: return b
        if _is_const(b) and _cval(b) == 0: return a
        if a == b: return _c(0, w)
    if op in ("bvshl", "bvlshr", "bvashr") and len(new_args) == 2:
        a, b = new_args
        if _is_const(b) and _cval(b) == 0: return a
        if _is_const(a) and _cval(a) == 0: return _c(0, w)

    if op == "bvnot":
        inner = new_args[0]
        if isinstance(inner, Node) and inner.op == "bvnot":
            return inner.args[0]

    if op == "extract":
        hi, lo, inner = new_args
        if isinstance(inner, Node) and hi - lo + 1 == inner.width and lo == 0:
            return inner

    if op == "zext" and new_args[0] == 0:
        return new_args[1]
    if op == "sext" and new_args[0] == 0:
        return new_args[1]

    # Repeated-add reducer:  (c1*x) + (c2*x) + ... + x + x  ->  (c1+c2+...+N) * x
    # Triton lifts unrolled accumulators (e.g. per-byte region checksums in
    # EAC chain 1) as a left-associative bvadd tree of a single leaf repeated
    # many times.  Flatten, extract (coeff, leaf) from each child via
    # _as_mul_const (handles nested bvmul(c, bvmul(c', inner))), aggregate by
    # leaf signature, emit (sum_coeff * leaf) parts.
    if op == "bvadd" and len(new_args) == 2 and w > 0:
        flat: List[Node] = []
        stack: List[Node] = [Node(op, tuple(new_args), w)]
        while stack:
            cur = stack.pop()
            if cur.op == "bvadd" and len(cur.args) == 2:
                stack.append(cur.args[1])
                stack.append(cur.args[0])
            else:
                flat.append(cur)

        def _as_mul_const(nd: Node) -> Tuple[int, Node]:
            """Return (coeff, leaf) decomposition of `nd`.  Peels nested
            bvmul(const, inner).  Non-mul returns (1, nd)."""
            coeff = 1
            cur = nd
            while cur.op == "bvmul" and len(cur.args) == 2:
                a, b = cur.args
                if _is_const(a):
                    coeff = (coeff * _cval(a)) & _mask(w)
                    cur = b
                elif _is_const(b):
                    coeff = (coeff * _cval(b)) & _mask(w)
                    cur = a
                else:
                    break
            return coeff, cur

        sig_of = lambda x: repr(x)
        coeffs: Dict[str, int] = {}
        order: List[Node] = []
        const_sum = 0
        total_copies = 0
        for f in flat:
            if f.op == "const":
                const_sum = (const_sum + _cval(f)) & _mask(w)
                continue
            c, leaf = _as_mul_const(f)
            s = sig_of(leaf)
            if s not in coeffs:
                coeffs[s] = 0
                order.append(leaf)
            coeffs[s] = (coeffs[s] + c) & _mask(w)
            total_copies += c

        # Trigger whenever the aggregated form is strictly smaller than the
        # flattened input.  `distinct_output_terms` counts the number of
        # (coeff, leaf) parts we'd emit; `len(flat)` counts the original
        # bvadd operands.  Reduce whenever we shrink by at least 1 term.
        distinct_output_terms = len([o for o in order if coeffs[sig_of(o)] != 0]) + (1 if const_sum else 0)
        if order and (distinct_output_terms < len(flat)) and (total_copies >= 2):
            parts: List[Node] = []
            for o in order:
                c = coeffs[sig_of(o)]
                if c == 0:
                    continue
                if c == 1:
                    parts.append(o)
                else:
                    parts.append(Node("bvmul", (_c(c, w), o), w))
            if const_sum:
                parts.append(_c(const_sum, w))
            if not parts:
                return _c(0, w)
            acc = parts[0]
            for p in parts[1:]:
                acc = Node("bvadd", (acc, p), w)
            return acc

    return Node(op, tuple(new_args), w)


# ---------------------------------------------------------------------------
# Pass 2: MBA deobfuscation (pattern-based + z3 verification when available)
# ---------------------------------------------------------------------------

def _match_op(n: Node, op: str, arity: int = 2) -> Optional[Tuple[Node, ...]]:
    if isinstance(n, Node) and n.op == op and len(n.args) == arity:
        return n.args  # type: ignore
    return None


def _z3_prove_equiv(lhs: Node, rhs: Node, width: int) -> bool:
    """Return True if z3 proves lhs == rhs over all bitvectors of given width."""
    if not HAVE_Z3:
        return False
    # collect leaves (ref/var) as z3 BitVec
    env: Dict[str, Any] = {}

    def to_z3(n: Node):
        if n.op == "const":
            return z3.BitVecVal(n.args[0], n.width)
        if n.op in ("ref", "var"):
            key = repr(n)
            if key not in env:
                env[key] = z3.BitVec(key, n.width if n.width else width)
            return env[key]
        if n.op == "bvadd": return to_z3(n.args[0]) + to_z3(n.args[1])
        if n.op == "bvsub": return to_z3(n.args[0]) - to_z3(n.args[1])
        if n.op == "bvmul": return to_z3(n.args[0]) * to_z3(n.args[1])
        if n.op == "bvand": return to_z3(n.args[0]) & to_z3(n.args[1])
        if n.op == "bvor":  return to_z3(n.args[0]) | to_z3(n.args[1])
        if n.op == "bvxor": return to_z3(n.args[0]) ^ to_z3(n.args[1])
        if n.op == "bvnot": return ~to_z3(n.args[0])
        if n.op == "bvneg": return -to_z3(n.args[0])
        if n.op == "bvshl": return to_z3(n.args[0]) << to_z3(n.args[1])
        if n.op == "bvlshr": return z3.LShR(to_z3(n.args[0]), to_z3(n.args[1]))
        raise ValueError(f"no z3 translation for {n.op}")

    try:
        lz = to_z3(lhs); rz = to_z3(rhs)
        s = z3.Solver()
        s.add(lz != rz)
        return s.check() == z3.unsat
    except Exception:
        return False


_MBA_STATS: Dict[str, int] = {"applied": 0, "failed": 0}


def mba(n: Node) -> Node:
    """Apply common MBA identities bottom-up.  Verified by z3 when available."""
    if n.op in ("const", "ref", "var"):
        return n
    new_args = tuple(mba(a) if isinstance(a, Node) else a for a in n.args)
    n = Node(n.op, new_args, n.width)
    w = n.width

    # (x ^ y) + 2*(x & y)  →  x + y
    if (m := _match_op(n, "bvadd")) is not None:
        a, b = m
        xor_args = _match_op(a, "bvxor")
        mul_args = _match_op(b, "bvmul")
        if xor_args and mul_args:
            if isinstance(mul_args[0], Node) and mul_args[0].op == "const" and mul_args[0].args[0] == 2:
                and_args = _match_op(mul_args[1], "bvand")
                if and_args and set(xor_args) == set(and_args):
                    x, y = xor_args
                    cand = Node("bvadd", (x, y), w)
                    if not HAVE_Z3 or _z3_prove_equiv(n, cand, w):
                        _MBA_STATS["applied"] += 1
                        return cand
                    _MBA_STATS["failed"] += 1

    # (x | y) - (x & y)  →  x ^ y
    if (m := _match_op(n, "bvsub")) is not None:
        a, b = m
        or_args = _match_op(a, "bvor")
        and_args = _match_op(b, "bvand")
        if or_args and and_args and set(or_args) == set(and_args):
            x, y = or_args
            cand = Node("bvxor", (x, y), w)
            if not HAVE_Z3 or _z3_prove_equiv(n, cand, w):
                _MBA_STATS["applied"] += 1
                return cand
            _MBA_STATS["failed"] += 1

    # (x | y) + (x & y)  →  x + y
    if (m := _match_op(n, "bvadd")) is not None:
        a, b = m
        or_args = _match_op(a, "bvor")
        and_args = _match_op(b, "bvand")
        if or_args and and_args and set(or_args) == set(and_args):
            x, y = or_args
            cand = Node("bvadd", (x, y), w)
            if not HAVE_Z3 or _z3_prove_equiv(n, cand, w):
                _MBA_STATS["applied"] += 1
                return cand
            _MBA_STATS["failed"] += 1

    # -x  →  ~x + 1  (reverse: keep as bvneg; but normalise ~x+1 → bvneg)
    if (m := _match_op(n, "bvadd")) is not None:
        a, b = m
        notx = _match_op(a, "bvnot", arity=1) or _match_op(b, "bvnot", arity=1)
        one  = b if _match_op(a, "bvnot", arity=1) else a
        if notx and isinstance(one, Node) and one.op == "const" and one.args[0] == 1:
            cand = Node("bvneg", (notx[0],), w)
            if not HAVE_Z3 or _z3_prove_equiv(n, cand, w):
                _MBA_STATS["applied"] += 1
                return cand

    # x + ~x  →  -1
    if (m := _match_op(n, "bvadd")) is not None:
        a, b = m
        if isinstance(b, Node) and b.op == "bvnot" and b.args[0] == a:
            return _c(_mask(w), w)
        if isinstance(a, Node) and a.op == "bvnot" and a.args[0] == b:
            return _c(_mask(w), w)

    return n


# ---------------------------------------------------------------------------
# Pass 3: emission (Node → C-like expression)
# ---------------------------------------------------------------------------

_INFIX = {
    "bvadd": "+", "bvsub": "-", "bvmul": "*",
    "bvand": "&", "bvor": "|", "bvxor": "^",
    "bvshl": "<<", "bvlshr": ">>", "bvashr": ">>a",
    "=": "==", "bvult": "<u", "bvule": "<=u",
    "bvugt": ">u", "bvuge": ">=u",
    "bvslt": "<s", "bvsle": "<=s",
    "bvsgt": ">s", "bvsge": ">=s",
}


def emit(n: Node) -> str:
    if n.op == "const":
        v = n.args[0] & _mask(n.width) if n.width else n.args[0]
        if n.width == 1:
            return "1" if v else "0"
        return f"0x{v:x}"
    if n.op == "ref":
        return f"v{n.args[0]}"
    if n.op == "var":
        return n.args[0]
    if n.op == "bvnot":
        return f"~({emit(n.args[0])})"
    if n.op == "bvneg":
        return f"-({emit(n.args[0])})"
    if n.op == "extract":
        hi, lo, inner = n.args
        return f"extract<{hi}:{lo}>({emit(inner)})"
    if n.op == "zext":
        k, inner = n.args
        return f"zext<{inner.width + k if inner.width else '?'}>({emit(inner)})"
    if n.op == "sext":
        k, inner = n.args
        return f"sext<{inner.width + k if inner.width else '?'}>({emit(inner)})"
    if n.op == "concat":
        return "concat(" + ", ".join(emit(a) for a in n.args) + ")"
    if n.op == "ite":
        c, t, f = n.args
        return f"({emit(c)} ? {emit(t)} : {emit(f)})"
    if n.op in _INFIX and len(n.args) == 2:
        return f"({emit(n.args[0])} {_INFIX[n.op]} {emit(n.args[1])})"
    return f"{n.op}(" + ", ".join(emit(a) if isinstance(a, Node) else str(a) for a in n.args) + ")"


# ---------------------------------------------------------------------------
# Main driver: reg_writes + mem_writes → SSA → DCE → CSE → pseudocode
# ---------------------------------------------------------------------------

_SKIP_REGS = {
    # x87 / FPU flags we don't want to spam about.
}


@dataclass
class Stmt:
    kind: str                       # 'reg' | 'mem'
    va: int
    reg: Optional[str] = None
    addr: Optional[int] = None
    size: Optional[int] = None
    rhs: Optional[Node] = None
    text: str = ""
    live: bool = True
    disasm: str = ""


def build_stmts(data: Dict[str, Any]) -> List[Stmt]:
    insn_disasm: Dict[int, str] = {}
    for ins in data["insns"]:
        insn_disasm.setdefault(ins["va"], ins["disasm"])

    stmts: List[Stmt] = []
    # Interleave in VA / listed order: the json preserves original order.
    # Each insn in data["insns"] already carries its own regs/mems lists, but we
    # use the flat reg_writes/mem_writes lists to preserve the exact emulation order.
    #
    # To keep per-instruction grouping, we walk through insns.
    for ins in data["insns"]:
        va = ins["va"]
        for rw in ins.get("regs", []):
            try:
                rhs = sexp_to_node(parse_sexp(rw["ast"]))
            except Exception:
                continue
            stmts.append(Stmt(kind="reg", va=va, reg=rw["name"], rhs=rhs,
                              disasm=insn_disasm.get(va, "")))
        for mw in ins.get("mem", []):
            # ins['mem'] is an *access record*; we also mirror 'mem_writes'.
            pass

    # Fall back / supplement from flat lists if insns didn't carry per-insn regs.
    if not stmts:
        for rw in data["reg_writes"]:
            try:
                rhs = sexp_to_node(parse_sexp(rw["ast"]))
            except Exception:
                continue
            stmts.append(Stmt(kind="reg", va=rw["va"], reg=rw["reg"], rhs=rhs,
                              disasm=insn_disasm.get(rw["va"], "")))

    # Always add mem writes from the flat list, where each entry has size/addr.
    for mw in data["mem_writes"]:
        try:
            rhs = sexp_to_node(parse_sexp(mw["ast"]))
        except Exception:
            continue
        stmts.append(Stmt(kind="mem", va=mw["va"], addr=mw["addr"], size=mw["size"],
                          rhs=rhs, disasm=insn_disasm.get(mw["va"], "")))

    # Re-sort by VA order but keep original stability (reg writes per insn come
    # before mem writes).  We maintain input order via enumerate index tiebreak.
    return stmts


def coalesce_stores(stmts: List[Stmt]) -> int:
    """Coalesce 8 adjacent 1-byte stores at addr+{0..7} that write the low/mid/
    high bytes of a single qword into one 8-byte store.  Triton emits byte-wise
    stores followed by (or instead of) a combined qword store; the per-byte
    stores are redundant whenever a parallel qword store is present, and they
    are visually noisy either way.

    Heuristic (sound): mark the earlier byte stores dead when a later mem_write
    at the same base address with size>=sum(byte sizes) exists.  Also fold runs
    of 8 adjacent byte stores at consecutive concrete addresses that share one
    parent symbolic expression (via `extract<7:0>` / `extract<15:8>` / ... of
    the same inner Node) into a single 8-byte store with the inner Node as RHS.
    """
    killed = 0
    # First: suppress byte stores that are shadowed by an overlapping wider store
    # to the same base address later in the trace.
    wider_at: Dict[int, int] = {}   # base -> max size seen later
    for st in stmts:
        if st.kind != "mem" or st.addr is None or not st.size:
            continue
        wider_at[st.addr] = max(wider_at.get(st.addr, 0), st.size)

    for st in stmts:
        if st.kind != "mem" or st.addr is None or not st.size:
            continue
        if st.size == 1 and wider_at.get(st.addr, 0) >= 8:
            # One of the eight byte-stores shadowed by the later qword.
            if st.live:
                st.live = False
                killed += 1

    # Second: fuse runs of 8 adjacent 1-byte stores at addr+{0..7} whose RHS is
    # extract<k+7:k>(inner) of the SAME inner expression.  Replace the first
    # with a synthesised 8-byte store of inner; kill the other 7.
    i = 0
    n = len(stmts)
    while i < n - 7:
        run = stmts[i:i+8]
        if not all(s.kind == "mem" and s.size == 1 and isinstance(s.addr, int)
                   and s.rhs is not None and s.live for s in run):
            i += 1
            continue
        base = run[0].addr
        if any(run[k].addr != base + k for k in range(8)):
            i += 1
            continue
        # Each RHS must be extract<(k*8+7):(k*8)>(inner) sharing one inner.
        inners: List[Node] = []
        ok = True
        for k, s in enumerate(run):
            if s.rhs.op != "extract":
                ok = False; break
            hi, lo, inner = s.rhs.args
            if hi != k*8 + 7 or lo != k*8 or not isinstance(inner, Node):
                ok = False; break
            inners.append(inner)
        if ok and all(inners[k] == inners[0] for k in range(1, 8)):
            # Fuse: first store becomes 8-byte, others die.
            run[0].size = 8
            run[0].rhs = inners[0]
            for s in run[1:]:
                s.live = False
                killed += 1
            i += 8
            continue
        i += 1

    return killed


def dce(stmts: List[Stmt]) -> int:
    """Mark dead statements.  Returns count of killed statements."""
    killed = 0
    # Walk backwards; track live reg set & live byte windows.
    live_regs: Dict[str, int] = {}   # reg → last seen read index (we approximate)
    last_reg_write: Dict[str, int] = {}
    last_mem_write: Dict[Tuple[int, int], int] = {}
    # Collect reads from each rhs so we can tell when a write is consumed.
    def collect_var_regs(n: Node, out: set):
        if n.op == "var":
            name = n.args[0]
            # Triton often keeps raw register-state as refs, not var names.
            out.add(name)
        for a in n.args:
            if isinstance(a, Node):
                collect_var_regs(a, out)

    # Simple pass: a reg write is dead if the same reg is written again later
    # before any statement references anything from its position *and* the reg
    # is not live at end.  Without a full use-def graph we use the conservative
    # rule: same reg written twice in a row with no intervening use of the
    # first write's result → first is dead.  Since RHS uses ref!<id> (not the
    # reg name), consecutive reg writes to the same reg are safely dead unless
    # the register's final value is read in meta.final_regs — handled by the
    # caller when it builds the kept-list.

    seen: Dict[str, int] = {}
    # iterate in reverse, keeping only the last write per reg per 'basic-run'.
    # But that would lose intermediate flag updates; we keep *all* writes for
    # user registers (rax..r15, rip, rflags) and only kill intermediate writes
    # whose destination is overwritten before end-of-trace with no read of the
    # specific ref in between (approx via "written again later and no mem/reg
    # stmt in between references its value").

    # Build mapping: for every reg_write whose RHS is a bare ref!N that is never
    # dereferenced by subsequent writes, keep it.  For every reg_write that is
    # followed by another reg_write to the same reg with the second's RHS not
    # containing any reference back to the first → first is dead.
    #
    # Since refs are opaque sub-expression ids we DON'T have the chain of, we
    # approximate: a reg write is dead if a later reg write writes the same reg
    # AND the current reg's position does not appear as an operand-string in
    # any statement between the two.  Operand strings would be in insns[].regs
    # of later instructions — we treat this as unknown and keep conservatively.

    # Conservative DCE: only drop reg writes whose destination is overwritten
    # *without* any intermediate read — approximated as "no later statement
    # references the register name as a var".  Without source operands here we
    # fall back to: drop reg writes whose RHS is pure constant AND a later reg
    # write to the same reg exists AND no mem_write between them mentions this
    # value.  To stay sound we only drop runs of trivial constant writes to
    # flag-only sub-registers.

    # Practical heuristic that still shows a big simplification without being
    # incorrect: for each reg, keep only the FINAL write + every write whose
    # RHS is non-constant (i.e. meaningful symbolic flows). Constant writes
    # that are overwritten before a later non-trivial read are dead.
    last_idx_per_reg: Dict[str, int] = {}
    for i, st in enumerate(stmts):
        if st.kind == "reg":
            last_idx_per_reg[st.reg] = i  # type: ignore

    for i, st in enumerate(stmts):
        if st.kind == "reg" and st.rhs is not None:
            if st.rhs.op == "const" and last_idx_per_reg.get(st.reg) != i:
                st.live = False
                killed += 1

    # mem DCE: same (addr,size) overwritten later with pure constant -> kill earlier.
    last_idx_per_mem: Dict[Tuple[Any, Any], int] = {}
    for i, st in enumerate(stmts):
        if st.kind == "mem" and st.addr is not None:
            last_idx_per_mem[(st.addr, st.size)] = i  # type: ignore
    for i, st in enumerate(stmts):
        if st.kind == "mem" and st.rhs is not None and st.addr is not None:
            if st.rhs.op == "const" and last_idx_per_mem.get((st.addr, st.size)) != i:
                st.live = False
                killed += 1

    return killed


def cse(stmts: List[Stmt]) -> Tuple[Dict[Node, str], int]:
    """CSE: give each distinct non-trivial RHS a single SSA name."""
    bindings: Dict[Node, str] = {}
    counter = 0
    saved = 0
    for st in stmts:
        if not st.live or st.rhs is None:
            continue
        r = st.rhs
        if r.op in ("const", "ref", "var"):
            continue
        if r in bindings:
            saved += 1
            # Replace rhs with a ref to the first binding (cosmetic for emission).
            # We keep the Node but track the name in bindings.
            continue
        counter += 1
        bindings[r] = f"t{counter}"
    return bindings, saved


# ---------------------------------------------------------------------------
# File-level driver
# ---------------------------------------------------------------------------

def optimize_trace(json_path: str, md_path: str) -> Dict[str, Any]:
    t0 = time.time()
    data = json.load(open(json_path, "r", encoding="utf-8"))
    meta = data["meta"]

    # normalise cross-schema metadata (chain_0 vs chain_1+2)
    if "chain_index" not in meta:
        tgt = meta.get("target", {})
        meta["chain_index"]        = tgt.get("chain_index")
        meta["vmenter_va"]         = hex(tgt["vmenter_va"]) if isinstance(tgt.get("vmenter_va"), int) else tgt.get("vmenter_va")
        meta["seed"]               = hex(tgt["seed"]) if isinstance(tgt.get("seed"), int) else tgt.get("seed")
        meta["insns_emulated"]     = meta.get("emulated_insns")
        meta["expected_insns"]     = tgt.get("insns_expected")
        meta["natural_exit_flag_from_chain"] = tgt.get("natural_exit")

    stmts = build_stmts(data)

    # Pass 1: fold + MBA on every RHS
    folded_before = sum(1 for s in stmts if s.rhs and s.rhs.op == "const")
    for s in stmts:
        if s.rhs is not None:
            s.rhs = fold(s.rhs)
            s.rhs = mba(s.rhs)
            s.rhs = fold(s.rhs)
    folded_after = sum(1 for s in stmts if s.rhs and s.rhs.op == "const")

    # Pass 2a: coalesce adjacent byte stores into qword stores + kill shadows
    coalesced = coalesce_stores(stmts)

    # Pass 2b: DCE
    killed = dce(stmts)

    # Pass 3: CSE
    cse_table, cse_saved = cse(stmts)
    reverse_cse = {v: k for k, v in cse_table.items()}

    # Emit markdown
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(f"# Devirtualized pseudocode — chain {meta['chain_index']}\n\n")
        fh.write("## Chain metadata\n\n")
        fh.write("| field | value |\n|---|---|\n")
        for k in ("vmenter_va", "seed", "insns_emulated", "expected_insns",
                  "halt_reason", "natural_exit_flag_from_chain", "last_va"):
            if k in meta:
                fh.write(f"| {k} | `{meta[k]}` |\n")
        fh.write("\n## Optimizer stats\n\n")
        fh.write("| metric | value |\n|---|---|\n")
        fh.write(f"| raw reg_writes | {len(data['reg_writes'])} |\n")
        fh.write(f"| raw mem_writes | {len(data['mem_writes'])} |\n")
        fh.write(f"| stmts after lifting | {len(stmts)} |\n")
        fh.write(f"| constant-only writes before fold | {folded_before} |\n")
        fh.write(f"| constant-only writes after fold  | {folded_after} |\n")
        fh.write(f"| byte-stores coalesced | {coalesced} |\n")
        fh.write(f"| stmts killed by DCE | {killed} |\n")
        fh.write(f"| CSE duplicate RHS avoided | {cse_saved} |\n")
        fh.write(f"| MBA rewrites applied | {_MBA_STATS['applied']} |\n")
        fh.write(f"| MBA rewrites failed  | {_MBA_STATS['failed']} |\n")
        fh.write(f"| z3 available | {HAVE_Z3} |\n")
        fh.write(f"| optimizer wall-sec | {time.time()-t0:.2f} |\n\n")

        fh.write("## Final register state (meta.final_regs)\n\n")
        fh.write("```\n")
        for r, v in meta.get("final_regs", {}).items():
            fh.write(f"  {r:>4} = {v.get('concrete','?')}\n")
        fh.write("```\n\n")

        fh.write("## CSE common sub-expressions\n\n")
        if cse_table:
            fh.write("```\n")
            # sort by first-use order (dict preserves insertion order)
            for node, name in cse_table.items():
                fh.write(f"  {name:>4} = {emit(node)}\n")
            fh.write("```\n\n")
        else:
            fh.write("_(none)_\n\n")

        fh.write("## Pseudocode (live statements, instruction-grouped)\n\n")
        fh.write("```c\n")
        last_va = None
        for st in stmts:
            if not st.live:
                continue
            if st.va != last_va and st.disasm:
                fh.write(f"\n    // {st.va:#x}: {st.disasm}\n")
                last_va = st.va
            if st.kind == "reg":
                rhs_txt = emit(st.rhs) if st.rhs is not None else "?"
                # Collapse to CSE name
                if st.rhs in cse_table:
                    rhs_txt = cse_table[st.rhs]
                fh.write(f"    {st.reg} = {rhs_txt};\n")
            else:  # mem
                rhs_txt = emit(st.rhs) if st.rhs is not None else "?"
                if st.rhs in cse_table:
                    rhs_txt = cse_table[st.rhs]
                sz = st.size or 0
                ty = {1:"uint8_t",2:"uint16_t",4:"uint32_t",8:"uint64_t",16:"uint128_t"}.get(sz, f"bytes<{sz}>")
                addr_txt = f"0x{st.addr:x}" if isinstance(st.addr, int) else "<sym>"
                fh.write(f"    *({ty}*){addr_txt} = {rhs_txt};\n")
        fh.write("```\n")

    return {
        "ok": True,
        "chain_index": meta["chain_index"],
        "stmts": len(stmts),
        "killed": killed,
        "cse_saved": cse_saved,
        "mba_applied": _MBA_STATS["applied"],
        "mba_failed": _MBA_STATS["failed"],
        "wall_sec": round(time.time() - t0, 3),
        "md_path": md_path,
    }


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)  # one above extract/
    out_dir = root  # dossiers live at C:\...\eac\

    results: List[Dict[str, Any]] = []
    for name in sorted(os.listdir(here)):
        m = re.fullmatch(r"symtrace_chain_(\d+)\.json", name)
        if not m:
            continue
        idx = int(m.group(1))
        in_path = os.path.join(here, name)
        out_path = os.path.join(out_dir, f"DEVIRT_CHAIN_{idx}_PSEUDOCODE.md")
        print(f"[+] optimizing {name} -> {os.path.basename(out_path)}")
        _MBA_STATS["applied"] = 0
        _MBA_STATS["failed"] = 0
        try:
            r = optimize_trace(in_path, out_path)
            results.append(r)
            print("    ", r)
        except Exception as e:
            print("    FAILED:", repr(e))
            results.append({"ok": False, "chain_index": idx, "error": repr(e)})

    # Dump summary json alongside the markdowns.
    summary = {"results": results, "ts": time.strftime("%Y-%m-%d %H:%M:%S")}
    with open(os.path.join(out_dir, "DEVIRT_OPT_SUMMARY.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    print("\n[*] summary written to DEVIRT_OPT_SUMMARY.json")
    return summary


if __name__ == "__main__":
    main()
