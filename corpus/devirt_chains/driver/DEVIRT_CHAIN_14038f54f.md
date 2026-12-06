# Devirtualized pseudocode — chain driver_14038f54f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f54f` |
| seed | `0xb8dce11fb782d0aa` |
| insns_emulated | `10000` |
| expected_insns | `1155` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x449e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 18792 |
| stmts after lifting | 19877 |
| constant-only writes before fold | 19134 |
| constant-only writes after fold  | 19134 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 18433 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff060
   rdx = 0x7fff001ff020
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44a0
```

## CSE common sub-expressions

```
    t1 = (v4738 >> 0x21)
    t2 = (v4736 + v4747)
    t3 = (v4749 & v4090)
    t4 = zext<?>(v4766)
    t5 = zext<?>(v4769)
    t6 = (v4770 << 0x21)
    t7 = (v4778 | v4751)
    t8 = (v4792 - v4785)
    t9 = (v4736 + v4819)
   t10 = (v4821 & v4090)
   t11 = zext<?>(v4838)
   t12 = (v4839 << 0x21)
   t13 = (v4847 | v4823)
   t14 = (v4861 - v4854)
   t15 = (v5198 >> 0x25)
   t16 = (v5196 + v4819)
   t17 = (v5207 & v5209)
   t18 = zext<?>(v5226)
   t19 = (v5227 << 0x25)
   t20 = (v5211 - v5169)
   t21 = (v5284 + v5235)
   t22 = (v5740 ^ v5736)
   t23 = (v5742 * v5736)
   t24 = (v5753 >> 0x3c)
   t25 = (v5762 >> 0x20)
   t26 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
   t27 = (v5771 ^ v5749)
   t28 = (v5790 * v5736)
   t29 = (v5803 ^ v5801)
   t30 = (v5807 * v5801)
   t31 = (v5818 >> 0x3c)
   t32 = (v5827 >> 0x20)
   t33 = (v5829 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
   t34 = (v5836 ^ v5814)
   t35 = (v5843 * v5801)
   t36 = (v5797 ^ v5850)
   t37 = (v5863 ^ v5861)
   t38 = (v5865 * v5861)
   t39 = (v5876 >> 0x3c)
   t40 = (v5885 >> 0x20)
   t41 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t42 = (v5901 ^ v5854)
   t43 = (v5894 ^ v5872)
   t44 = (v5923 * v5861)
   t45 = (v5930 ^ v5850)
   t46 = (v5943 ^ v5941)
   t47 = (v5945 * v5941)
   t48 = (v5956 >> 0x3c)
   t49 = (v5965 >> 0x20)
   t50 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
   t51 = (v5981 ^ v5934)
   t52 = (v5974 ^ v5952)
   t53 = (v6003 * v5941)
   t54 = (v6010 ^ v5850)
   t55 = (v6021 ^ v6014)
   t56 = (v6089 | v5910)
   t57 = (v6091 | v6030)
   t58 = concat(0x0, ((v6110 == 1) ? 0x1 : 0x0))
   t59 = (v6116 ^ v6114)
   t60 = (v6118 * v6114)
   t61 = (v6129 >> 0x3c)
   t62 = (v6138 >> 0x20)
   t63 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
   t64 = (v6147 ^ v6125)
   t65 = (v6173 * v6114)
   t66 = (v6180 ^ v5850)
   t67 = (v6223 + v6215)
   t68 = (v6734 ^ v6730)
   t69 = (v6736 * v6730)
   t70 = (v6747 >> 0x3c)
   t71 = (v6756 >> 0x20)
   t72 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
   t73 = (v6765 ^ v6743)
   t74 = (v6782 * v6730)
   t75 = (v6795 ^ v6793)
   t76 = (v6797 * v6793)
   t77 = (v6808 >> 0x3c)
   t78 = (v6817 >> 0x20)
   t79 = (v6819 >> (zext<64>(extract<7:0>(v6810)) & 0x3f))
   t80 = (v6826 ^ v6804)
   t81 = (v6833 * v6793)
   t82 = (v6789 ^ v6840)
   t83 = concat(0x8edf273e36d45b, ((v6883 == 1) ? 0x1 : 0x0))
   t84 = (v6889 ^ v6887)
   t85 = (v6891 * v6887)
   t86 = (v6902 >> 0x3c)
   t87 = (v6911 >> 0x20)
   t88 = (v6913 >> (zext<64>(extract<7:0>(v6904)) & 0x3f))
   t89 = (v6920 ^ v6898)
   t90 = (v6927 * v6887)
   t91 = (v6934 ^ v6840)
   t92 = concat(0x0, ((v6953 == 1) ? 0x1 : 0x0))
   t93 = (v6963 ^ v6961)
   t94 = (v6965 * v6961)
   t95 = (v6976 >> 0x3c)
   t96 = (v6985 >> 0x20)
   t97 = (v6987 >> (zext<64>(extract<7:0>(v6978)) & 0x3f))
   t98 = (v6994 ^ v6972)
   t99 = (v7001 * v6961)
  t100 = (v7008 ^ v6840)
  t101 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
  t102 = (v7037 ^ v7035)
  t103 = (v7039 * v7035)
  t104 = (v7050 >> 0x3c)
  t105 = (v7059 >> 0x20)
  t106 = (v7061 >> (zext<64>(extract<7:0>(v7052)) & 0x3f))
  t107 = (v7068 ^ v7046)
  t108 = (v7075 * v7035)
  t109 = (v7082 ^ v6840)
  t110 = (v7138 + v7130)
  t111 = concat(0x0, (((v6953 == 1) ? 0x1 : 0x0) & ((v6883 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, ((((v6953 == 1) ? 0x1 : 0x0) & ((v6883 == 1) ? 0x1 : 0x0)) & ((v7027 == 1) ? 0x1 : 0x0)))
  t113 = zext<?>(v7207)
  t114 = (v7264 - v7266)
  t115 = (v7268 - v7257)
  t116 = (v7284 + v7276)
  t117 = concat(0x8edf273e36d45b, (((v6883 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x8edf273e36d45b, ((((v6883 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) & ((v6953 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v7479)
  t120 = (v7596 | v5903)
  t121 = (v7611 - v7609)
  t122 = (v7598 | v5983)
  t123 = concat(0x0, ((v7644 == 0) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v7644 == 0) ? 0x1 : 0x0) | 0x1))
  t125 = concat(0x0, ((((v7644 == 0) ? 0x1 : 0x0) | 0x1) & 0x3f))
  t126 = zext<?>(v7722)
  t127 = (v7725 * v7613)
  t128 = (v7732 + v7609)
  t129 = (v8287 - v7757)
  t130 = (v8289 - v8280)
  t131 = (v8307 + v8305)
  t132 = (v8467 + v8459)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2057)
  t190 = extract<55:48>(v2057)
  t191 = extract<47:40>(v2057)
  t192 = extract<39:32>(v2057)
  t193 = extract<31:24>(v2057)
  t194 = extract<23:16>(v2057)
  t195 = extract<15:8>(v2057)
  t196 = extract<63:56>(v2403)
  t197 = extract<55:48>(v2403)
  t198 = extract<47:40>(v2403)
  t199 = extract<39:32>(v2403)
  t200 = extract<31:24>(v2403)
  t201 = extract<23:16>(v2403)
  t202 = extract<15:8>(v2403)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2049)
  t211 = extract<55:48>(v2049)
  t212 = extract<47:40>(v2049)
  t213 = extract<39:32>(v2049)
  t214 = extract<31:24>(v2049)
  t215 = extract<23:16>(v2049)
  t216 = extract<15:8>(v2049)
  t217 = extract<63:56>(v3349)
  t218 = extract<55:48>(v3349)
  t219 = extract<47:40>(v3349)
  t220 = extract<39:32>(v3349)
  t221 = extract<31:24>(v3349)
  t222 = extract<23:16>(v3349)
  t223 = extract<15:8>(v3349)
  t224 = extract<63:56>(v3388)
  t225 = extract<55:48>(v3388)
  t226 = extract<47:40>(v3388)
  t227 = extract<39:32>(v3388)
  t228 = extract<31:24>(v3388)
  t229 = extract<23:16>(v3388)
  t230 = extract<15:8>(v3388)
  t231 = extract<63:56>(v3401)
  t232 = extract<55:48>(v3401)
  t233 = extract<47:40>(v3401)
  t234 = extract<39:32>(v3401)
  t235 = extract<31:24>(v3401)
  t236 = extract<23:16>(v3401)
  t237 = extract<15:8>(v3401)
  t238 = extract<63:56>(v3442)
  t239 = extract<55:48>(v3442)
  t240 = extract<47:40>(v3442)
  t241 = extract<39:32>(v3442)
  t242 = extract<31:24>(v3442)
  t243 = extract<23:16>(v3442)
  t244 = extract<15:8>(v3442)
  t245 = (v4751 - v4747)
  t246 = extract<31:0>(v4740)
  t247 = (v4766 + zext<?>(v4760))
  t248 = (v4823 - v4819)
  t249 = (extract<31:0>(v4740) + zext<?>(v4832))
  t250 = (v5211 - v4819)
  t251 = (extract<31:0>(v5200) + zext<?>(v5220))
  t252 = extract<63:56>(v5616)
  t253 = extract<55:48>(v5616)
  t254 = extract<47:40>(v5616)
  t255 = extract<39:32>(v5616)
  t256 = extract<31:24>(v5616)
  t257 = extract<23:16>(v5616)
  t258 = extract<15:8>(v5616)
  t259 = extract<63:56>(v5903)
  t260 = extract<55:48>(v5903)
  t261 = extract<47:40>(v5903)
  t262 = extract<39:32>(v5903)
  t263 = extract<31:24>(v5903)
  t264 = extract<23:16>(v5903)
  t265 = extract<15:8>(v5903)
  t266 = extract<63:56>(v5983)
  t267 = extract<55:48>(v5983)
  t268 = extract<47:40>(v5983)
  t269 = extract<39:32>(v5983)
  t270 = extract<31:24>(v5983)
  t271 = extract<23:16>(v5983)
  t272 = extract<15:8>(v5983)
  t273 = extract<63:56>(v6023)
  t274 = extract<55:48>(v6023)
  t275 = extract<47:40>(v6023)
  t276 = extract<39:32>(v6023)
  t277 = extract<31:24>(v6023)
  t278 = extract<23:16>(v6023)
  t279 = extract<15:8>(v6023)
  t280 = (v6868 - v6875)
  t281 = (v6938 - v6945)
  t282 = ((v6953 == 1) ? 0x1 : 0x0)
  t283 = (v7012 - v7019)
  t284 = ((v7027 == 1) ? 0x1 : 0x0)
  t285 = extract<63:56>(v7086)
  t286 = extract<55:48>(v7086)
  t287 = extract<47:40>(v7086)
  t288 = extract<39:32>(v7086)
  t289 = extract<31:24>(v7086)
  t290 = extract<23:16>(v7086)
  t291 = extract<15:8>(v7086)
  t292 = ((((v6953 == 1) ? 0x1 : 0x0) & ((v6883 == 1) ? 0x1 : 0x0)) & ((v7027 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v7206)
  t294 = ((((v6883 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) & ((v6953 == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v7478)
  t296 = ((((v7644 == 0) ? 0x1 : 0x0) | 0x1) & 0x3f)
  t297 = zext<?>(v7721)
  t298 = extract<63:56>(v7736)
  t299 = extract<55:48>(v7736)
  t300 = extract<47:40>(v7736)
  t301 = extract<39:32>(v7736)
  t302 = extract<31:24>(v7736)
  t303 = extract<23:16>(v7736)
  t304 = extract<15:8>(v7736)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f9fe74: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409404dc: mov rbp, rsp
    rbp = v2783;

    // 0x1409404e6: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1409404ee: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1409404f6: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x14094051c: mov rsi, r14
    rsi = v2807;

    // 0x14094051f: xor rsi, r10
    rsi = v2822;

    // 0x140940526: mov rcx, rsi
    rcx = v2833;

    // 0x14094052d: mov rax, rsi
    rax = v2833;

    // 0x140940537: mov rcx, r9
    rcx = v2820;

    // 0x14094054e: mov rbx, r14
    rbx = v2807;

    // 0x140940551: xor rbx, r11
    rbx = v2890;

    // 0x140940558: mov rcx, rbx
    rcx = v2901;

    // 0x14094055f: mov rdi, rbx
    rdi = v2901;

    // 0x1409405a1: mov r10, r14
    r10 = v2807;

    // 0x1409405a8: xor r10, rax
    r10 = v2978;

    // 0x1409405af: mov rcx, r10
    rcx = v3000;

    // 0x1409405b6: mov r11, r10
    r11 = v3000;

    // 0x1409405ca: mov rax, rdi
    rax = v2951;

    // 0x1409405f2: xor r14, r8
    r14 = v3088;

    // 0x1409405f9: mov rcx, r14
    rcx = v3097;

    // 0x140940600: mov r11, r14
    r11 = v3097;

    // 0x140940635: mov rax, qword ptr [rbp - 0x10]
    rax = v2864;

    // 0x14094063c: imul rax, rcx
    rax = v3185;

    // 0x140940640: mov rdi, rcx
    rdi = v3176;

    // 0x140940651: mov r14, r15
    r14 = v2809;

    // 0x140940676: mov r11, rcx
    r11 = v3245;

    // 0x140940679: mov r8, rcx
    r8 = v3245;

    // 0x140940697: add rdx, rsi
    rdx = v3305;

    // 0x1409406a1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409406ac: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409406cd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409406d9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1409406e5: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14094070b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140940738: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14094077d: imul rsi, rdi
    rsi = v3530;

    // 0x140940794: add rax, rcx
    rax = v3574;

    // 0x1409407ba: mov rax, rdx
    rax = v3615;

    // 0x1409407da: mov r8, qword ptr [rbp - 0x60]
    r8 = v2807;

    // 0x1409407ec: mov r15, r12
    r15 = v3679;

    // 0x140940835: mov rax, r11
    rax = v3811;

    // 0x14094083c: or rdx, rax
    rdx = v3820;

    // 0x140940853: add r12, rdx
    r12 = v3827;

    // 0x14094085d: mov r13, r8
    r13 = v3677;

    // 0x140940883: or r11, r12
    r11 = v3868;

    // 0x140940886: mov rax, r9
    rax = v2820;

    // 0x14094088c: mov r12, qword ptr [rbp - 0x20]
    r12 = v3176;

    // 0x140940890: imul rax, r12
    rax = v3958;

    // 0x14094089b: mov rcx, r13
    rcx = v3972;

    // 0x1409408ca: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2864;

    // 0x1409408d2: imul r15, r12
    r15 = v4027;

    // 0x1409408d6: mov rdi, r12
    rdi = v3966;

    // 0x1409408eb: add rcx, r11
    rcx = v4059;

    // 0x1409408fd: mov r12, r8
    r12 = v3677;

    // 0x140940923: or rax, r11
    rax = v4092;

    // 0x140940926: mov rcx, r9
    rcx = v2820;

    // 0x140940929: sub rcx, rax
    rcx = v4132;

    // 0x14094092c: imul rcx, rdi
    rcx = v4134;

    // 0x140940930: mov rbx, r13
    rbx = v3972;

    // 0x140940933: sub rbx, rax
    rbx = v4146;

    // 0x140940936: add rax, rcx
    rax = v4142;

    // 0x14094095c: or rcx, rax
    rcx = v4188;

    // 0x14094095f: mov rax, r9
    rax = v2820;

    // 0x140940965: imul rax, rdi
    rax = v4229;

    // 0x140940969: mov rbx, r13
    rbx = v3972;

    // 0x140940993: or rsi, rax
    rsi = v4283;

    // 0x140940999: imul r9, rdi
    r9 = v4320;

    // 0x14094099d: mov rax, r13
    rax = v3972;

    // 0x1409409a0: mov r12, r13
    r12 = v3972;

    // 0x1409409d0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2864;

    // 0x1409409d8: imul rdx, rdi
    rdx = v4381;

    // 0x1409409dc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3262;

    // 0x1409409e6: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x1409409f4: add rax, rcx
    rax = v4415;

    // 0x140940a24: imul rdx, rdi
    rdx = v4475;

    // 0x140940a38: add rax, rcx
    rax = v4505;

    // 0x140940a68: imul rdx, rdi
    rdx = v4565;

    // 0x140940a7c: add rax, rcx
    rax = v4595;

    // 0x140940aa8: mov rdx, rsi
    rdx = v4379;

    // 0x140940aae: imul rdx, rdi
    rdx = v4657;

    // 0x140940ac2: add rax, rcx
    rax = v4693;

    // 0x140940adb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3401;

    // 0x140940adf: mov rdx, rsi
    rdx = v4736;

    // 0x140940ae2: shr rdx, 0x21
    rdx = t1;

    // 0x140940aeb: lea rcx, [rsi + rax]
    rcx = t2;

    // 0x140940aef: and rcx, r8
    rcx = t3;

    // 0x140940af5: mov eax, edx
    rax = t4;

    // 0x140940af7: adc eax, 0
    rax = t5;

    // 0x140940afa: shl rax, 0x21
    rax = t6;

    // 0x140940afe: or rax, rcx
    rax = t7;

    // 0x140940b01: mov rcx, r13
    rcx = v3972;

    // 0x140940b04: sub rcx, rax
    rcx = t8;

    // 0x140940b1b: lea rax, [rsi + rbx]
    rax = t9;

    // 0x140940b1f: and rax, r8
    rax = t10;

    // 0x140940b25: adc edx, 0
    rdx = t11;

    // 0x140940b28: shl rdx, 0x21
    rdx = t12;

    // 0x140940b2c: or rdx, rax
    rdx = t13;

    // 0x140940b2f: mov rax, r13
    rax = v3972;

    // 0x140940b32: sub rax, rdx
    rax = t14;

    // 0x140940b39: mov r13, r10
    r13 = v3243;

    // 0x140940b65: mov r8, r9
    r8 = v4405;

    // 0x140940b68: mov rdx, r9
    rdx = v4405;

    // 0x140940b98: mov rdx, r8
    rdx = v4918;

    // 0x140940bcd: mov r10, r11
    r10 = v4387;

    // 0x140940bed: mov r11, qword ptr [rbp - 0x90]
    r11 = v3414;

    // 0x140940c01: sub r11, rax
    r11 = v5078;

    // 0x140940c14: add r8, rax
    r8 = v5104;

    // 0x140940c1b: add r8, r10
    r8 = v5112;

    // 0x140940c22: mov r10, r9
    r10 = v4969;

    // 0x140940c25: sub r9, rcx
    r9 = v4969;

    // 0x140940c2c: add r9, rcx
    r9 = v4907;

    // 0x140940c33: mov rdi, r12
    rdi = v4334;

    // 0x140940c3d: mov r8, r15
    r8 = v4905;

    // 0x140940c44: mov rax, qword ptr [rbp - 0x28]
    rax = v3349;

    // 0x140940c48: mov r15, rax
    r15 = v5196;

    // 0x140940c4b: shr r15, 0x25
    r15 = t15;

    // 0x140940c4f: lea r11, [rax + rbx]
    r11 = t16;

    // 0x140940c5d: and r11, rax
    r11 = t17;

    // 0x140940c63: adc r15d, 0
    r15 = t18;

    // 0x140940c67: shl r15, 0x25
    r15 = t19;

    // 0x140940c75: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x140940c79: mov rbx, rdx
    rbx = v5244;

    // 0x140940c7c: xor rbx, rax
    rbx = v5242;

    // 0x140940c83: mov rcx, rbx
    rcx = v5255;

    // 0x140940c8a: mov r12, rbx
    r12 = v5255;

    // 0x140940c94: sub r11, rdi
    r11 = t20;

    // 0x140940c97: add r11, r15
    r11 = t21;

    // 0x140940cc1: mov r14, rdx
    r14 = v5244;

    // 0x140940cc4: xor r14, rbx
    r14 = v5332;

    // 0x140940ccb: mov rcx, r14
    rcx = v5343;

    // 0x140940cd2: mov r15, r14
    r15 = v5343;

    // 0x140940ce6: mov r13, rdx
    r13 = v5244;

    // 0x140940ce9: xor r13, r12
    r13 = v5372;

    // 0x140940cf0: mov rcx, r13
    rcx = v5383;

    // 0x140940cf7: mov rax, r13
    rax = v5383;

    // 0x140940d29: mov r15, rdx
    r15 = v5244;

    // 0x140940d2c: xor r15, r14
    r15 = v5450;

    // 0x140940d33: mov rcx, r15
    rcx = v5461;

    // 0x140940d3a: mov r12, r15
    r12 = v5461;

    // 0x140940d65: mov r12, rdx
    r12 = v5244;

    // 0x140940d68: xor r12, r15
    r12 = v5517;

    // 0x140940d6f: mov rcx, r12
    rcx = v5528;

    // 0x140940d76: mov r13, r12
    r13 = v5528;

    // 0x140940da2: mov r13, r15
    r13 = v5596;

    // 0x140940db2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3401;

    // 0x140940dc8: xor rdx, rsi
    rdx = v5631;

    // 0x140940dcf: mov rcx, rdx
    rcx = v5640;

    // 0x140940dd6: mov r14, rdx
    r14 = v5640;

    // 0x140940de0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4999;

    // 0x140940dfc: sub r14, rdi
    r14 = v5711;

    // 0x140940e16: mov r8, qword ptr [rbp - 0x28]
    r8 = v3349;

    // 0x140940e1a: mov r10, r8
    r10 = v5738;

    // 0x140940e1d: xor r10, rax
    r10 = t22;

    // 0x140940e20: imul r10, rax
    r10 = t23;

    // 0x140940e24: mov rcx, r10
    rcx = v5749;

    // 0x140940e27: shr rcx, 0x3c
    rcx = t24;

    // 0x140940e2b: mov rdx, r10
    rdx = v5749;

    // 0x140940e2e: shr rdx, 0x20
    rdx = t25;

    // 0x140940e32: shr rdx, cl
    rdx = t26;

    // 0x140940e39: add r12, rdi
    r12 = v5328;

    // 0x140940e3c: xor rdx, r10
    rdx = t27;

    // 0x140940e3f: imul rdx, rax
    rdx = t28;

    // 0x140940e4d: mov r10, r8
    r10 = v5738;

    // 0x140940e50: mov rsi, r8
    rsi = v5738;

    // 0x140940e53: xor r10, rdi
    r10 = t29;

    // 0x140940e56: imul r10, rdi
    r10 = t30;

    // 0x140940e5a: mov rcx, r10
    rcx = v5814;

    // 0x140940e5d: shr rcx, 0x3c
    rcx = t31;

    // 0x140940e61: mov rax, r10
    rax = v5814;

    // 0x140940e64: shr rax, 0x20
    rax = t32;

    // 0x140940e68: shr rax, cl
    rax = t33;

    // 0x140940e6b: xor rax, r10
    rax = t34;

    // 0x140940e6e: imul rax, rdi
    rax = t35;

    // 0x140940e72: xor rdx, rax
    rdx = t36;

    // 0x140940e7f: mov rbx, r8
    rbx = v5738;

    // 0x140940e82: xor rbx, r10
    rbx = t37;

    // 0x140940e85: imul rbx, r10
    rbx = t38;

    // 0x140940e89: mov rcx, rbx
    rcx = v5872;

    // 0x140940e8c: shr rcx, 0x3c
    rcx = t39;

    // 0x140940e90: mov rdi, rbx
    rdi = v5872;

    // 0x140940e93: shr rdi, 0x20
    rdi = t40;

    // 0x140940e97: shr rdi, cl
    rdi = t41;

    // 0x140940ea4: xor rcx, rdx
    rcx = t42;

    // 0x140940ea7: mov r14, rcx
    r14 = v5903;

    // 0x140940eb1: xor rdi, rbx
    rdi = t43;

    // 0x140940eb4: imul rdi, r10
    rdi = t44;

    // 0x140940eb8: xor rdi, rax
    rdi = t45;

    // 0x140940ec5: mov r10, r8
    r10 = v5738;

    // 0x140940ec8: xor r10, rdx
    r10 = t46;

    // 0x140940ecb: imul r10, rdx
    r10 = t47;

    // 0x140940ecf: mov rcx, r10
    rcx = v5952;

    // 0x140940ed2: shr rcx, 0x3c
    rcx = t48;

    // 0x140940ed6: mov rbx, r10
    rbx = v5952;

    // 0x140940ed9: shr rbx, 0x20
    rbx = t49;

    // 0x140940edd: shr rbx, cl
    rbx = t50;

    // 0x140940eea: xor rcx, rdi
    rcx = t51;

    // 0x140940eed: mov rdi, rcx
    rdi = v5983;

    // 0x140940ef7: xor rbx, r10
    rbx = t52;

    // 0x140940efa: imul rbx, rdx
    rbx = t53;

    // 0x140940efe: xor rbx, rax
    rbx = t54;

    // 0x140940f0b: xor rcx, rbx
    rcx = t55;

    // 0x140940f0e: mov rdx, rcx
    rdx = v6023;

    // 0x140940f18: mov r10, qword ptr [rbp - 0x58]
    r10 = v3212;

    // 0x140940f1f: mov r15, qword ptr [rbp - 0x80]
    r15 = v3243;

    // 0x140940f34: sub r8, r12
    r8 = v6067;

    // 0x140940f42: mov rcx, rdi
    rcx = v5990;

    // 0x140940f45: or rcx, r14
    rcx = t56;

    // 0x140940f4b: or rcx, rdx
    rcx = t57;

    // 0x140940f4e: sete r13b
    r13 = t58;

    // 0x140940f5c: mov rdi, rsi
    rdi = v5805;

    // 0x140940f5f: xor rdi, rdx
    rdi = t59;

    // 0x140940f62: imul rdi, rdx
    rdi = t60;

    // 0x140940f66: mov rcx, rdi
    rcx = v6125;

    // 0x140940f69: shr rcx, 0x3c
    rcx = t61;

    // 0x140940f6d: mov rbx, rdi
    rbx = v6125;

    // 0x140940f70: shr rbx, 0x20
    rbx = t62;

    // 0x140940f74: shr rbx, cl
    rbx = t63;

    // 0x140940f81: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5124;

    // 0x140940f90: mov rcx, qword ptr [r11 + rcx]
    rcx = v5669;

    // 0x140940f94: xor rbx, rdi
    rbx = t64;

    // 0x140940f97: imul rbx, rdx
    rbx = t65;

    // 0x140940f9b: xor rbx, rax
    rbx = t66;

    // 0x140940faa: sub rbx, rax
    rbx = v6184;

    // 0x140940fb7: add rax, rbx
    rax = t67;

    // 0x140940fc8: add r8, rax
    r8 = v6251;

    // 0x140940fcb: mov rsi, rax
    rsi = v6251;

    // 0x140940fdf: sub r14, r8
    r14 = v6276;

    // 0x140940fe2: sub r14, r12
    r14 = v6278;

    // 0x140940fef: mov rbx, rcx
    rbx = v6171;

    // 0x140940ff2: mov rax, rcx
    rax = v6171;

    // 0x140940ffc: mov rcx, rax
    rcx = v6307;

    // 0x140941003: mov rdx, rax
    rdx = v6307;

    // 0x14094100a: shr rdx, cl
    rdx = v6322;

    // 0x14094101a: mov r11, rbx
    r11 = v6296;

    // 0x140941024: mov rcx, r11
    rcx = v6354;

    // 0x14094102b: mov rax, r11
    rax = v6354;

    // 0x140941043: mov r10, qword ptr [rbp - 0x50]
    r10 = v4905;

    // 0x14094107b: mov rdi, rbx
    rdi = v6296;

    // 0x140941085: mov rcx, rdi
    rcx = v6472;

    // 0x14094108c: mov r9, rdi
    r9 = v6472;

    // 0x1409410bf: mov rdi, rbx
    rdi = v6296;

    // 0x1409410c2: mov r15, rbx
    r15 = v6296;

    // 0x1409410d3: mov rcx, rdi
    rcx = v6559;

    // 0x1409410da: mov r9, rdi
    r9 = v6559;

    // 0x140941115: mov rdi, r15
    rdi = v6539;

    // 0x14094111f: mov rcx, rdi
    rcx = v6652;

    // 0x140941126: mov r9, rdi
    r9 = v6652;

    // 0x14094113e: mov r10, qword ptr [rbp - 0x38]
    r10 = v6202;

    // 0x140941146: add rax, r14
    rax = v6422;

    // 0x140941149: sub r9, rax
    r9 = v6692;

    // 0x140941156: mov r12, qword ptr [rbp - 0x88]
    r12 = v3388;

    // 0x14094115d: mov r13, r12
    r13 = v6732;

    // 0x140941160: xor r13, rax
    r13 = t68;

    // 0x140941163: imul r13, rax
    r13 = t69;

    // 0x140941167: mov rcx, r13
    rcx = v6743;

    // 0x14094116a: shr rcx, 0x3c
    rcx = t70;

    // 0x14094116e: mov rdi, r13
    rdi = v6743;

    // 0x140941171: shr rdi, 0x20
    rdi = t71;

    // 0x140941175: shr rdi, cl
    rdi = t72;

    // 0x140941185: xor rdi, r13
    rdi = t73;

    // 0x140941188: imul rdi, rax
    rdi = t74;

    // 0x140941196: mov r13, r12
    r13 = v6732;

    // 0x140941199: xor r13, r9
    r13 = t75;

    // 0x14094119c: imul r13, r9
    r13 = t76;

    // 0x1409411a0: mov rcx, r13
    rcx = v6804;

    // 0x1409411a3: shr rcx, 0x3c
    rcx = t77;

    // 0x1409411a7: mov rax, r13
    rax = v6804;

    // 0x1409411aa: shr rax, 0x20
    rax = t78;

    // 0x1409411ae: shr rax, cl
    rax = t79;

    // 0x1409411b1: xor rax, r13
    rax = t80;

    // 0x1409411b4: imul rax, r9
    rax = t81;

    // 0x1409411c6: xor rdi, rax
    rdi = t82;

    // 0x1409411d6: sete r15b
    r15 = t83;

    // 0x1409411e4: mov r9, r12
    r9 = v6732;

    // 0x1409411e7: xor r9, rdi
    r9 = t84;

    // 0x1409411ea: imul r9, rdi
    r9 = t85;

    // 0x1409411ee: mov rcx, r9
    rcx = v6898;

    // 0x1409411f1: shr rcx, 0x3c
    rcx = t86;

    // 0x1409411f5: mov r13, r9
    r13 = v6898;

    // 0x1409411f8: shr r13, 0x20
    r13 = t87;

    // 0x1409411fc: shr r13, cl
    r13 = t88;

    // 0x1409411ff: xor r13, r9
    r13 = t89;

    // 0x140941202: imul r13, rdi
    r13 = t90;

    // 0x140941206: xor r13, rax
    r13 = t91;

    // 0x140941216: sete sil
    rsi = t92;

    // 0x140941228: mov r9, r12
    r9 = v6732;

    // 0x14094122b: xor r9, rdi
    r9 = t93;

    // 0x14094122e: imul r9, rdi
    r9 = t94;

    // 0x140941232: mov rcx, r9
    rcx = v6972;

    // 0x140941235: shr rcx, 0x3c
    rcx = t95;

    // 0x140941239: mov r13, r9
    r13 = v6972;

    // 0x14094123c: shr r13, 0x20
    r13 = t96;

    // 0x140941240: shr r13, cl
    r13 = t97;

    // 0x140941243: xor r13, r9
    r13 = t98;

    // 0x140941246: imul r13, rdi
    r13 = t99;

    // 0x14094124a: xor r13, rax
    r13 = t100;

    // 0x14094125a: sete bl
    rbx = t101;

    // 0x14094126a: mov r13, r12
    r13 = v6732;

    // 0x14094126d: xor r13, r9
    r13 = t102;

    // 0x140941270: imul r13, r9
    r13 = t103;

    // 0x140941274: mov rcx, r13
    rcx = v7046;

    // 0x140941277: shr rcx, 0x3c
    rcx = t104;

    // 0x14094127b: mov rdi, r13
    rdi = v7046;

    // 0x14094127e: shr rdi, 0x20
    rdi = t105;

    // 0x140941282: shr rdi, cl
    rdi = t106;

    // 0x140941285: xor rdi, r13
    rdi = t107;

    // 0x140941288: imul rdi, r9
    rdi = t108;

    // 0x14094128c: xor rdi, rax
    rdi = t109;

    // 0x140941296: mov rax, rdi
    rax = v7086;

    // 0x140941299: sub rax, r10
    rax = v7104;

    // 0x14094129c: sub rax, qword ptr [rbp - 0xb8]
    rax = v7106;

    // 0x1409412a3: sub rax, r14
    rax = v7114;

    // 0x1409412a6: sub rax, rdx
    rax = v7122;

    // 0x1409412b3: add rcx, rax
    rcx = t110;

    // 0x1409412b6: mov rax, qword ptr [rbp - 0x40]
    rax = v5782;

    // 0x1409412ba: add rax, qword ptr [rbp - 0x98]
    rax = v3336;

    // 0x1409412c1: add rax, r8
    rax = v7150;

    // 0x1409412c4: add rax, r14
    rax = v7158;

    // 0x1409412c7: add rax, rdx
    rax = v7166;

    // 0x1409412d7: and sil, r15b
    rsi = t111;

    // 0x1409412da: and sil, bl
    rsi = t112;

    // 0x1409412dd: movzx eax, sil
    rax = t113;

    // 0x1409412e8: mov rdi, rax
    rdi = v7210;

    // 0x1409412ef: add rdx, rcx
    rdx = v7184;

    // 0x140941300: mov r8, qword ptr [rbp - 0x58]
    r8 = v3212;

    // 0x140941307: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3349;

    // 0x14094130b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x14094130f: sub rcx, rsi
    rcx = t114;

    // 0x140941312: sub rcx, rax
    rcx = t115;

    // 0x14094131f: add rdx, rcx
    rdx = t116;

    // 0x140941332: mov r13, qword ptr [rbp - 0x10]
    r13 = v6049;

    // 0x140941336: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6233;

    // 0x14094133d: or r13, r9
    r13 = v7314;

    // 0x140941344: mov rax, qword ptr [rbp - 0x20]
    rax = v6409;

    // 0x140941348: or rax, rdi
    rax = v7221;

    // 0x14094134f: or r13, rax
    r13 = v7336;

    // 0x140941352: or r13, qword ptr [rbp - 0x18]
    r13 = v6846;

    // 0x14094135a: add r10, rdx
    r10 = v7304;

    // 0x140941367: mov r14, qword ptr [rbp - 0x100]
    r14 = v3375;

    // 0x14094136e: sub r14, r12
    r14 = v7384;

    // 0x140941376: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3362;

    // 0x14094137d: sbb rdx, rbx
    rdx = v7396;

    // 0x140941392: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4905;

    // 0x1409413a2: and r15b, byte ptr [rbp - 1]
    r15 = t117;

    // 0x1409413a6: and r15b, byte ptr [rbp - 2]
    r15 = t118;

    // 0x1409413aa: mov rax, qword ptr [rbp - 0x80]
    rax = v3243;

    // 0x1409413b0: mov r11, rsi
    r11 = v7433;

    // 0x1409413b3: movzx esi, r15b
    rsi = t119;

    // 0x1409413bd: mov r15, r8
    r15 = v7255;

    // 0x1409413d3: mov rcx, rdx
    rcx = v7533;

    // 0x1409413d6: mov rax, rsi
    rax = v7526;

    // 0x1409413dc: add rdx, rcx
    rdx = v7537;

    // 0x1409413df: add rax, r12
    rax = v7382;

    // 0x1409413e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3388;

    // 0x1409413ec: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4806;

    // 0x1409413f3: sub r8, rcx
    r8 = v7570;

    // 0x1409413fa: add r8, rcx
    r8 = v7572;

    // 0x1409413fd: mov r11, r8
    r11 = v7586;

    // 0x140941400: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6023;

    // 0x140941407: or r14, qword ptr [rbp - 0xe0]
    r14 = t120;

    // 0x140941413: mov r9, qword ptr [rbp - 0x110]
    r9 = v3481;

    // 0x14094141a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3401;

    // 0x14094141e: sub rcx, r9
    rcx = t121;

    // 0x140941421: mov r15, qword ptr [rbp - 0x28]
    r15 = v7336;

    // 0x140941425: or r15, qword ptr [rbp - 0x18]
    r15 = v6846;

    // 0x140941430: or r14, qword ptr [rbp - 0xe8]
    r14 = t122;

    // 0x140941437: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x14094143e: mov r14, qword ptr [rbp - 0x38]
    r14 = v7234;

    // 0x14094145a: setne al
    rax = t123;

    // 0x14094145d: or al, r8b
    rax = t124;

    // 0x140941460: and al, bl
    rax = t125;

    // 0x140941462: movzx eax, al
    rax = t126;

    // 0x140941465: or rax, r15
    rax = v7723;

    // 0x140941468: imul rax, rcx
    rax = t127;

    // 0x14094146c: add rax, r9
    rax = t128;

    // 0x140941481: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x1409414a0: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6296;

    // 0x1409414a7: mov r11, rdi
    r11 = v7775;

    // 0x1409414b1: mov rcx, r11
    rcx = v7786;

    // 0x1409414b8: mov r9, r11
    r9 = v7786;

    // 0x1409414d8: mov rcx, rdi
    rcx = v7828;

    // 0x1409414df: mov rdx, rdi
    rdx = v7828;

    // 0x140941514: add rax, r10
    rax = v7757;

    // 0x140941517: mov r9, r10
    r9 = v7757;

    // 0x14094152e: mov rcx, r10
    rcx = v7757;

    // 0x140941557: mov r11, qword ptr [rbp - 0x18]
    r11 = v6846;

    // 0x140941562: add rax, r9
    rax = v7905;

    // 0x140941565: sub r8, r9
    r8 = v7999;

    // 0x140941568: mov r9, qword ptr [rbp - 0x40]
    r9 = v7210;

    // 0x140941570: add r8, rax
    r8 = v8007;

    // 0x140941595: mov rdx, rax
    rdx = v8059;

    // 0x1409415c0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x1409415c4: sub rcx, rdx
    rcx = v8124;

    // 0x1409415cb: mov rdi, r11
    rdi = v7993;

    // 0x1409415ce: sub rax, rdx
    rax = v8115;

    // 0x1409415d1: add rdx, rcx
    rdx = v8138;

    // 0x1409415d4: sub rax, rcx
    rax = v8144;

    // 0x1409415db: mov r11, r9
    r11 = v8023;

    // 0x1409415de: add rax, rdx
    rax = v8152;

    // 0x1409415f3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3429;

    // 0x1409415fa: sub rdx, rcx
    rdx = v8197;

    // 0x140941602: mov rax, qword ptr [rbp - 0x128]
    rax = v3416;

    // 0x140941609: sbb rax, r8
    rax = v8209;

    // 0x140941610: mov r9, rax
    r9 = v8219;

    // 0x140941613: mov rax, rsi
    rax = v7526;

    // 0x140941619: add rdx, r9
    rdx = v8223;

    // 0x14094161c: add rax, rcx
    rax = v8195;

    // 0x140941640: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3442;

    // 0x140941647: sub rcx, r10
    rcx = t129;

    // 0x14094164a: sub rcx, rax
    rcx = t130;

    // 0x14094164d: mov rdx, rcx
    rdx = v8297;

    // 0x14094165a: add rcx, rdx
    rcx = t131;

    // 0x140941671: add rdx, rcx
    rdx = v8331;

    // 0x140941686: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3468;

    // 0x14094168d: sub rdx, rcx
    rdx = v8362;

    // 0x140941695: mov rax, qword ptr [rbp - 0x140]
    rax = v3455;

    // 0x14094169c: sbb rax, r8
    rax = v8374;

    // 0x1409416a3: mov r9, rax
    r9 = v8384;

    // 0x1409416a6: mov rax, rsi
    rax = v7526;

    // 0x1409416ac: add rdx, r9
    rdx = v8388;

    // 0x1409416af: add rax, rcx
    rax = v8360;

    // 0x1409416d7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7086;

    // 0x1409416de: sub rdx, rax
    rdx = v8457;

    // 0x1409416eb: add rcx, rdx
    rcx = t132;

    // 0x1409416f2: add rax, qword ptr [rbp - 0x98]
    rax = v3336;

    // 0x140941706: add rdx, rcx
    rdx = v8491;

    // 0x14094171b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7316;

    // 0x140941731: mov rdx, rcx
    rdx = v8528;

    // 0x14094173e: add rcx, rdx
    rcx = v8534;

    // 0x140941745: add rax, qword ptr [rbp - 0x90]
    rax = v3414;

    // 0x14094174c: add rax, rcx
    rax = v8548;

    // 0x140941766: pop rbp
    rbp = v2057;

    // 0x14044c267: mov rsp, r12
    rsp = v7646;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7372;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7594;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7736;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8174;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8339;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044c277: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t140;
    *(uint8_t*)0x7fff001fee76 = t141;
    *(uint8_t*)0x7fff001fee75 = t142;
    *(uint8_t*)0x7fff001fee74 = t143;
    *(uint8_t*)0x7fff001fee73 = t144;
    *(uint8_t*)0x7fff001fee72 = t145;
    *(uint8_t*)0x7fff001fee71 = t146;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t147;
    *(uint8_t*)0x7fff001fee96 = t148;
    *(uint8_t*)0x7fff001fee95 = t149;
    *(uint8_t*)0x7fff001fee94 = t150;
    *(uint8_t*)0x7fff001fee93 = t151;
    *(uint8_t*)0x7fff001fee92 = t152;
    *(uint8_t*)0x7fff001fee91 = t153;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t154;
    *(uint8_t*)0x7fff001feece = t155;
    *(uint8_t*)0x7fff001feecd = t156;
    *(uint8_t*)0x7fff001feecc = t157;
    *(uint8_t*)0x7fff001feecb = t158;
    *(uint8_t*)0x7fff001feeca = t159;
    *(uint8_t*)0x7fff001feec9 = t160;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t168;
    *(uint8_t*)0x7fff001fef2e = t169;
    *(uint8_t*)0x7fff001fef2d = t170;
    *(uint8_t*)0x7fff001fef2c = t171;
    *(uint8_t*)0x7fff001fef2b = t172;
    *(uint8_t*)0x7fff001fef2a = t173;
    *(uint8_t*)0x7fff001fef29 = t174;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t175;
    *(uint8_t*)0x7fff001fef3e = t176;
    *(uint8_t*)0x7fff001fef3d = t177;
    *(uint8_t*)0x7fff001fef3c = t178;
    *(uint8_t*)0x7fff001fef3b = t179;
    *(uint8_t*)0x7fff001fef3a = t180;
    *(uint8_t*)0x7fff001fef39 = t181;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t182;
    *(uint8_t*)0x7fff001fef46 = t183;
    *(uint8_t*)0x7fff001fef45 = t184;
    *(uint8_t*)0x7fff001fef44 = t185;
    *(uint8_t*)0x7fff001fef43 = t186;
    *(uint8_t*)0x7fff001fef42 = t187;
    *(uint8_t*)0x7fff001fef41 = t188;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t196;
    *(uint8_t*)0x7fff001fef96 = t197;
    *(uint8_t*)0x7fff001fef95 = t198;
    *(uint8_t*)0x7fff001fef94 = t199;
    *(uint8_t*)0x7fff001fef93 = t200;
    *(uint8_t*)0x7fff001fef92 = t201;
    *(uint8_t*)0x7fff001fef91 = t202;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t203;
    *(uint8_t*)0x7fff001fef9e = t204;
    *(uint8_t*)0x7fff001fef9d = t205;
    *(uint8_t*)0x7fff001fef9c = t206;
    *(uint8_t*)0x7fff001fef9b = t207;
    *(uint8_t*)0x7fff001fef9a = t208;
    *(uint8_t*)0x7fff001fef99 = t209;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t210;
    *(uint8_t*)0x7fff001fefb6 = t211;
    *(uint8_t*)0x7fff001fefb5 = t212;
    *(uint8_t*)0x7fff001fefb4 = t213;
    *(uint8_t*)0x7fff001fefb3 = t214;
    *(uint8_t*)0x7fff001fefb2 = t215;
    *(uint8_t*)0x7fff001fefb1 = t216;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038f566: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f9fe85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f9fe93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f9fea8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x65;
    *(uint8_t*)0x7fff001fefe6 = 0x2d;
    *(uint8_t*)0x7fff001fefe5 = 0xfd;
    *(uint8_t*)0x7fff001fefe4 = 0xc4;
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409404db: push rbp
    *(uint8_t*)0x7fff001fee37 = t189;
    *(uint8_t*)0x7fff001fee36 = t190;
    *(uint8_t*)0x7fff001fee35 = t191;
    *(uint8_t*)0x7fff001fee34 = t192;
    *(uint8_t*)0x7fff001fee33 = t193;
    *(uint8_t*)0x7fff001fee32 = t194;
    *(uint8_t*)0x7fff001fee31 = t195;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14094053d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x14094058e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140940594: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1409405a4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1409405cd: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2951;

    // 0x1409405dd: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409405e5: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140940622: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14094062d: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140940643: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3176;

    // 0x140940654: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfa29dd5b117156b7;

    // 0x140940657: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140940668: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfa29dd5b117156b8;

    // 0x14094067c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140940683: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3262;

    // 0x14094069a: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1409406a5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xbe;
    *(uint8_t*)0x7fff001fed9e = 0x75;
    *(uint8_t*)0x7fff001fed9d = 0x41;
    *(uint8_t*)0x7fff001fed9c = 0xac;
    *(uint8_t*)0x7fff001fed9b = 0x9;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0x4a;
    *(uint64_t*)0x7fff001fed98 = v3336;

    // 0x1409406b1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t217;
    *(uint8_t*)0x7fff001fee0e = t218;
    *(uint8_t*)0x7fff001fee0d = t219;
    *(uint8_t*)0x7fff001fee0c = t220;
    *(uint8_t*)0x7fff001fee0b = t221;
    *(uint8_t*)0x7fff001fee0a = t222;
    *(uint8_t*)0x7fff001fee09 = t223;
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x1409406ba: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3362;

    // 0x1409406c6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3375;

    // 0x1409406d2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t224;
    *(uint8_t*)0x7fff001fedae = t225;
    *(uint8_t*)0x7fff001fedad = t226;
    *(uint8_t*)0x7fff001fedac = t227;
    *(uint8_t*)0x7fff001fedab = t228;
    *(uint8_t*)0x7fff001fedaa = t229;
    *(uint8_t*)0x7fff001feda9 = t230;
    *(uint64_t*)0x7fff001feda8 = v3388;

    // 0x1409406e1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t231;
    *(uint8_t*)0x7fff001fedce = t232;
    *(uint8_t*)0x7fff001fedcd = t233;
    *(uint8_t*)0x7fff001fedcc = t234;
    *(uint8_t*)0x7fff001fedcb = t235;
    *(uint8_t*)0x7fff001fedca = t236;
    *(uint8_t*)0x7fff001fedc9 = t237;
    *(uint64_t*)0x7fff001fedc8 = v3401;

    // 0x1409406f5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3416;

    // 0x140940704: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3429;

    // 0x140940713: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t238;
    *(uint8_t*)0x7fff001fed06 = t239;
    *(uint8_t*)0x7fff001fed05 = t240;
    *(uint8_t*)0x7fff001fed04 = t241;
    *(uint8_t*)0x7fff001fed03 = t242;
    *(uint8_t*)0x7fff001fed02 = t243;
    *(uint8_t*)0x7fff001fed01 = t244;
    *(uint64_t*)0x7fff001fed00 = v3442;

    // 0x140940722: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3455;

    // 0x140940731: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3468;

    // 0x140940740: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x4;
    *(uint8_t*)0x7fff001fed26 = 0xee;
    *(uint8_t*)0x7fff001fed25 = 0x9c;
    *(uint8_t*)0x7fff001fed24 = 0x52;
    *(uint8_t*)0x7fff001fed23 = 0x21;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0x63;
    *(uint64_t*)0x7fff001fed20 = v3481;

    // 0x14094076c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3414;

    // 0x140940869: cmp r15, rax
    *(bytes<0>*)<sym> = v3685;

    // 0x14094086f: cmp r15, rdi
    *(bytes<0>*)<sym> = v3685;

    // 0x140940879: cmp r12, rax
    *(bytes<0>*)<sym> = v3868;

    // 0x1409408f8: mov word ptr [r11 + rcx], ax
    *(uint16_t*)0x7fff001fece0 = 0x0;

    // 0x140940914: cmp rbx, r11
    *(bytes<0>*)<sym> = v3836;

    // 0x140940950: cmp rax, r11
    *(bytes<0>*)<sym> = v4188;

    // 0x140940989: cmp rax, r11
    *(bytes<0>*)<sym> = v4283;

    // 0x140940a89: movdqu xmmword ptr [rcx + rax], xmm2
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x140940af2: cmp rcx, rax
    *(bytes<0>*)<sym> = t245;

    // 0x140940af5: mov eax, edx
    *(bytes<0>*)<sym> = t246;

    // 0x140940af7: adc eax, 0
    *(bytes<0>*)<sym> = t247;

    // 0x140940b0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4806;

    // 0x140940b22: cmp rax, rbx
    *(bytes<0>*)<sym> = t248;

    // 0x140940b25: adc edx, 0
    *(bytes<0>*)<sym> = t249;

    // 0x140940b3c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3243;

    // 0x140940b4d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8dda03d4e8f9bd6a;

    // 0x140940bab: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x65;
    *(uint8_t*)0x7fff001fedde = 0x2d;
    *(uint8_t*)0x7fff001feddd = 0xfd;
    *(uint8_t*)0x7fff001feddc = 0xc4;
    *(uint8_t*)0x7fff001feddb = 0x45;
    *(uint8_t*)0x7fff001fedda = 0x40;
    *(uint8_t*)0x7fff001fedd9 = 0x74;
    *(uint64_t*)0x7fff001fedd8 = v3212;

    // 0x140940bbc: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4999;

    // 0x140940c1e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5124;

    // 0x140940c40: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4905;

    // 0x140940c60: cmp r11, rbx
    *(bytes<0>*)<sym> = t250;

    // 0x140940c63: adc r15d, 0
    *(bytes<0>*)<sym> = t251;

    // 0x140940d9b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x403e91d97c53093e;

    // 0x140940db6: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed87 = t252;
    *(uint8_t*)0x7fff001fed86 = t253;
    *(uint8_t*)0x7fff001fed85 = t254;
    *(uint8_t*)0x7fff001fed84 = t255;
    *(uint8_t*)0x7fff001fed83 = t256;
    *(uint8_t*)0x7fff001fed82 = t257;
    *(uint8_t*)0x7fff001fed81 = t258;
    *(uint64_t*)0x7fff001fed80 = v5616;

    // 0x140940de4: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8e;
    *(uint8_t*)0x7fff001fed86 = 0xdf;
    *(uint8_t*)0x7fff001fed85 = 0x27;
    *(uint8_t*)0x7fff001fed84 = 0x3e;
    *(uint8_t*)0x7fff001fed83 = 0x36;
    *(uint8_t*)0x7fff001fed82 = 0xd4;
    *(uint8_t*)0x7fff001fed81 = 0x5b;
    *(uint64_t*)0x7fff001fed80 = v5669;

    // 0x140940deb: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5682;

    // 0x140940eaa: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t259;
    *(uint8_t*)0x7fff001fed56 = t260;
    *(uint8_t*)0x7fff001fed55 = t261;
    *(uint8_t*)0x7fff001fed54 = t262;
    *(uint8_t*)0x7fff001fed53 = t263;
    *(uint8_t*)0x7fff001fed52 = t264;
    *(uint8_t*)0x7fff001fed51 = t265;
    *(uint64_t*)0x7fff001fed50 = v5903;

    // 0x140940ef0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t266;
    *(uint8_t*)0x7fff001fed4e = t267;
    *(uint8_t*)0x7fff001fed4d = t268;
    *(uint8_t*)0x7fff001fed4c = t269;
    *(uint8_t*)0x7fff001fed4b = t270;
    *(uint8_t*)0x7fff001fed4a = t271;
    *(uint8_t*)0x7fff001fed49 = t272;
    *(uint64_t*)0x7fff001fed48 = v5983;

    // 0x140940f11: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t273;
    *(uint8_t*)0x7fff001fed5e = t274;
    *(uint8_t*)0x7fff001fed5d = t275;
    *(uint8_t*)0x7fff001fed5c = t276;
    *(uint8_t*)0x7fff001fed5b = t277;
    *(uint8_t*)0x7fff001fed5a = t278;
    *(uint8_t*)0x7fff001fed59 = t279;
    *(uint64_t*)0x7fff001fed58 = v6023;

    // 0x140940f26: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6049;

    // 0x140940f85: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5157;

    // 0x140940f9e: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v5782;

    // 0x140940fa6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6202;

    // 0x140940fbd: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6233;

    // 0x140940fce: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6251;

    // 0x14094104d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6409;

    // 0x140941064: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa379531030b3b453;

    // 0x14094106e: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1409410aa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x57a14df829895e9;

    // 0x1409410b1: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1409410c5: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0x27;
    *(uint8_t*)0x7fff001fed64 = 0x3e;
    *(uint8_t*)0x7fff001fed63 = 0x36;
    *(uint8_t*)0x7fff001fed62 = 0xd4;
    *(uint8_t*)0x7fff001fed61 = 0x5b;
    *(uint64_t*)0x7fff001fed60 = v6296;

    // 0x140941104: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe889fbf7e7f7bbe2;

    // 0x14094113a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x81;
    *(uint8_t*)0x7fff001fedee = 0x14;
    *(uint8_t*)0x7fff001feded = 0xae;
    *(uint8_t*)0x7fff001fedec = 0xb5;
    *(uint8_t*)0x7fff001fedeb = 0x3f;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0x26;
    *(uint64_t*)0x7fff001fede8 = v6692;

    // 0x1409411be: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6846;

    // 0x1409411d3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x140941213: cmp r13, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x14094121a: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t282;
    *(uint8_t*)0x7fff001fee2e = t282;

    // 0x140941257: cmp r13, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x14094125d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t284;
    *(uint8_t*)0x7fff001fee2f = t284;

    // 0x14094128f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t285;
    *(uint8_t*)0x7fff001fed76 = t286;
    *(uint8_t*)0x7fff001fed75 = t287;
    *(uint8_t*)0x7fff001fed74 = t288;
    *(uint8_t*)0x7fff001fed73 = t289;
    *(uint8_t*)0x7fff001fed72 = t290;
    *(uint8_t*)0x7fff001fed71 = t291;
    *(uint64_t*)0x7fff001fed70 = v7086;

    // 0x1409412dd: movzx eax, sil
    *(bytes<0>*)<sym> = t292;
    *(bytes<0>*)<sym> = t293;

    // 0x1409412eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7210;

    // 0x1409412f2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x50;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0xf4;
    *(uint8_t*)0x7fff001fedfc = 0x57;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0x69;
    *(uint8_t*)0x7fff001fedf9 = 0x8e;
    *(uint64_t*)0x7fff001fedf8 = v7234;

    // 0x140941340: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7316;

    // 0x14094134b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7336;

    // 0x1409413b3: movzx esi, r15b
    *(bytes<0>*)<sym> = t294;
    *(bytes<0>*)<sym> = t295;

    // 0x140941442: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x50;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0x57;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x8e;
    *(uint64_t*)0x7fff001fee40 = v7648;

    // 0x140941446: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7372;

    // 0x14094144b: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7554;

    // 0x140941450: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7562;

    // 0x140941455: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7594;

    // 0x140941462: movzx eax, al
    *(bytes<0>*)<sym> = t296;
    *(bytes<0>*)<sym> = t297;

    // 0x14094146f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
    *(uint64_t*)0x7fff001feec8 = v7736;

    // 0x140941539: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfffffffe7d9e023a;

    // 0x140941573: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8029;

    // 0x1409415a6: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1409415e1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8174;

    // 0x140941622: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8240;

    // 0x14094162a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8248;

    // 0x140941674: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8339;

    // 0x1409416b5: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8405;

    // 0x1409416bd: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8413;

    // 0x140941709: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0xcc;
    *(uint8_t*)0x7fff001fefdc = 0xb;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0xb7;
    *(uint8_t*)0x7fff001fefd9 = 0x63;
    *(uint64_t*)0x7fff001fefd8 = v8499;

    // 0x14044c26a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x14044c26f;

    // 0x14044c277: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14044c27b;

    // 0x449e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
