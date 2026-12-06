# Devirtualized pseudocode — chain bdll_1803936f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803936f1` |
| seed | `0xffe1b09c73788fed` |
| insns_emulated | `877` |
| expected_insns | `785` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 776 |
| raw mem_writes | 1066 |
| stmts after lifting | 1842 |
| constant-only writes before fold | 1120 |
| constant-only writes after fold  | 1120 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3337 + v3329)
    t2 = (v3368 + v3360)
    t3 = (v3417 + v3409)
    t4 = (v3459 + v3440)
    t5 = (v3360 + v2247)
    t6 = (v4739 ^ v4737)
    t7 = (v4741 * v4737)
    t8 = (v4752 >> 0x3c)
    t9 = (v4761 >> 0x20)
   t10 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t11 = (v4770 ^ v4748)
   t12 = (v4787 * v4737)
   t13 = (v4800 ^ v4798)
   t14 = (v4802 * v4798)
   t15 = (v4813 >> 0x3c)
   t16 = (v4822 >> 0x20)
   t17 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t18 = (v4831 ^ v4809)
   t19 = (v4838 * v4798)
   t20 = (v4794 ^ v4845)
   t21 = (v4856 ^ v4849)
   t22 = (v4867 ^ v4865)
   t23 = (v4869 * v4865)
   t24 = (v4880 >> 0x3c)
   t25 = (v4889 >> 0x20)
   t26 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t27 = (v4898 ^ v4876)
   t28 = (v4905 * v4865)
   t29 = (v4912 ^ v4845)
   t30 = (v4925 ^ v4923)
   t31 = (v4927 * v4923)
   t32 = (v4938 >> 0x3c)
   t33 = (v4947 >> 0x20)
   t34 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t35 = (v4963 ^ v4916)
   t36 = (v4965 | v4858)
   t37 = (v4956 ^ v4934)
   t38 = (v4979 * v4923)
   t39 = (v4986 ^ v4845)
   t40 = (v4997 ^ v4990)
   t41 = (v4999 | v4972)
   t42 = concat(0x0, ((v5063 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5069)
   t44 = (v5079 ^ v5077)
   t45 = (v5081 * v5077)
   t46 = (v5092 >> 0x3c)
   t47 = (v5101 >> 0x20)
   t48 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
   t49 = (v5110 ^ v5088)
   t50 = (v5117 * v5077)
   t51 = (v5124 ^ v4845)
   t52 = (v5128 - v4317)
   t53 = (v5135 - v4546)
   t54 = (v5151 - v5043)
   t55 = (v5167 + v5159)
   t56 = (v5169 * v5070)
   t57 = (v5195 + v5203)
   t58 = (v5228 - v5230)
   t59 = concat(extract<63:8>(v5207), 0x0)
   t60 = concat(extract<63:8>(v5203), 0x52)
   t61 = concat(extract<63:8>(v5207), 0x52)
   t62 = zext<?>(v5260)
   t63 = (v4104 - v5230)
   t64 = (v5377 + v5397)
   t65 = (v5395 - v5397)
   t66 = (v5409 * v5070)
   t67 = (v5417 + v5401)
   t68 = (v5598 + v5600)
   t69 = (v5598 - v5641)
   t70 = (v5667 - v5663)
   t71 = (v5675 + v5600)
   t72 = (v5693 - v5618)
   t73 = (v5701 - v5663)
   t74 = (v5780 - v5798)
   t75 = (v5788 + v5798)
   t76 = (v5802 * v5421)
   t77 = (v5810 + v5818)
   t78 = (v5879 + v5881)
   t79 = (v5879 - v5911)
   t80 = (v5939 - v5935)
   t81 = (v5947 + v5881)
   t82 = (v6047 - v6065)
   t83 = (v6069 * v5070)
   t84 = (v6262 - v6260)
   t85 = (v6278 - v6260)
   t86 = (v6313 - v6296)
   t87 = (v6323 * v6331)
   t88 = (v6252 * v6331)
   t89 = (v6331 | v6240)
   t90 = (v6350 - v6188)
   t91 = (v6366 - v6382)
   t92 = (v6386 * v6341)
   t93 = (v6394 + v6402)
   t94 = (v6429 + v6296)
   t95 = (v6333 + v6437)
   t96 = (v6522 - v6488)
   t97 = (v6530 - v6518)
   t98 = (v6538 * v6341)
   t99 = (v6566 + v6546)
  t100 = (v6662 + v6337)
  t101 = (v6678 + v6670)
  t102 = (v6680 + v5207)
  t103 = (v6844 * v6842)
  t104 = (v6850 >> 0x20)
  t105 = (v6859 >> 0x3c)
  t106 = (v6852 >> (zext<64>(extract<7:0>(v6861)) & 0x3f))
  t107 = (v6868 ^ v6846)
  t108 = (v6875 * v6842)
  t109 = (v6882 ^ v6840)
  t110 = (v6893 * v6886)
  t111 = (v6899 ^ v6895)
  t112 = (v6886 * v6916)
  t113 = (v6922 ^ v6918)
  t114 = (v6941 * v6838)
  t115 = extract<127:64>((zext<?>(v6941) * zext<?>(v6838)))
  t116 = extract<63:0>(bvudiv(concat(v6944, v6943), zext<?>(v6730)))
  t117 = extract<63:0>(bvurem(concat(v6944, v6943), zext<?>(v6730)))
  t118 = extract<63:56>(v2059)
  t119 = extract<55:48>(v2059)
  t120 = extract<47:40>(v2059)
  t121 = extract<39:32>(v2059)
  t122 = extract<31:24>(v2059)
  t123 = extract<23:16>(v2059)
  t124 = extract<15:8>(v2059)
  t125 = extract<63:56>(v2050)
  t126 = extract<55:48>(v2050)
  t127 = extract<47:40>(v2050)
  t128 = extract<39:32>(v2050)
  t129 = extract<31:24>(v2050)
  t130 = extract<23:16>(v2050)
  t131 = extract<15:8>(v2050)
  t132 = extract<63:56>(v2056)
  t133 = extract<55:48>(v2056)
  t134 = extract<47:40>(v2056)
  t135 = extract<39:32>(v2056)
  t136 = extract<31:24>(v2056)
  t137 = extract<23:16>(v2056)
  t138 = extract<15:8>(v2056)
  t139 = extract<63:56>(v2048)
  t140 = extract<55:48>(v2048)
  t141 = extract<47:40>(v2048)
  t142 = extract<39:32>(v2048)
  t143 = extract<31:24>(v2048)
  t144 = extract<23:16>(v2048)
  t145 = extract<15:8>(v2048)
  t146 = extract<63:56>(v2049)
  t147 = extract<55:48>(v2049)
  t148 = extract<47:40>(v2049)
  t149 = extract<39:32>(v2049)
  t150 = extract<31:24>(v2049)
  t151 = extract<23:16>(v2049)
  t152 = extract<15:8>(v2049)
  t153 = extract<63:56>(v2055)
  t154 = extract<55:48>(v2055)
  t155 = extract<47:40>(v2055)
  t156 = extract<39:32>(v2055)
  t157 = extract<31:24>(v2055)
  t158 = extract<23:16>(v2055)
  t159 = extract<15:8>(v2055)
  t160 = extract<63:56>(v2054)
  t161 = extract<55:48>(v2054)
  t162 = extract<47:40>(v2054)
  t163 = extract<39:32>(v2054)
  t164 = extract<31:24>(v2054)
  t165 = extract<23:16>(v2054)
  t166 = extract<15:8>(v2054)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2247)
  t175 = extract<55:48>(v2247)
  t176 = extract<47:40>(v2247)
  t177 = extract<39:32>(v2247)
  t178 = extract<31:24>(v2247)
  t179 = extract<23:16>(v2247)
  t180 = extract<15:8>(v2247)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2053)
  t189 = extract<55:48>(v2053)
  t190 = extract<47:40>(v2053)
  t191 = extract<39:32>(v2053)
  t192 = extract<31:24>(v2053)
  t193 = extract<23:16>(v2053)
  t194 = extract<15:8>(v2053)
  t195 = extract<63:56>(v2057)
  t196 = extract<55:48>(v2057)
  t197 = extract<47:40>(v2057)
  t198 = extract<39:32>(v2057)
  t199 = extract<31:24>(v2057)
  t200 = extract<23:16>(v2057)
  t201 = extract<15:8>(v2057)
  t202 = extract<63:56>(v3339)
  t203 = extract<55:48>(v3339)
  t204 = extract<47:40>(v3339)
  t205 = extract<39:32>(v3339)
  t206 = extract<31:24>(v3339)
  t207 = extract<23:16>(v3339)
  t208 = extract<15:8>(v3339)
  t209 = extract<63:56>(v3370)
  t210 = extract<55:48>(v3370)
  t211 = extract<47:40>(v3370)
  t212 = extract<39:32>(v3370)
  t213 = extract<31:24>(v3370)
  t214 = extract<23:16>(v3370)
  t215 = extract<15:8>(v3370)
  t216 = extract<63:56>(v3419)
  t217 = extract<55:48>(v3419)
  t218 = extract<47:40>(v3419)
  t219 = extract<39:32>(v3419)
  t220 = extract<31:24>(v3419)
  t221 = extract<23:16>(v3419)
  t222 = extract<15:8>(v3419)
  t223 = extract<63:56>(v3461)
  t224 = extract<55:48>(v3461)
  t225 = extract<47:40>(v3461)
  t226 = extract<39:32>(v3461)
  t227 = extract<31:24>(v3461)
  t228 = extract<23:16>(v3461)
  t229 = extract<15:8>(v3461)
  t230 = extract<63:56>(v3480)
  t231 = extract<55:48>(v3480)
  t232 = extract<47:40>(v3480)
  t233 = extract<39:32>(v3480)
  t234 = extract<31:24>(v3480)
  t235 = extract<23:16>(v3480)
  t236 = extract<15:8>(v3480)
  t237 = extract<63:56>(v4078)
  t238 = extract<55:48>(v4078)
  t239 = extract<47:40>(v4078)
  t240 = extract<39:32>(v4078)
  t241 = extract<31:24>(v4078)
  t242 = extract<23:16>(v4078)
  t243 = extract<15:8>(v4078)
  t244 = extract<63:56>(v4091)
  t245 = extract<55:48>(v4091)
  t246 = extract<47:40>(v4091)
  t247 = extract<39:32>(v4091)
  t248 = extract<31:24>(v4091)
  t249 = extract<23:16>(v4091)
  t250 = extract<15:8>(v4091)
  t251 = extract<63:56>(v4106)
  t252 = extract<55:48>(v4106)
  t253 = extract<47:40>(v4106)
  t254 = extract<39:32>(v4106)
  t255 = extract<31:24>(v4106)
  t256 = extract<23:16>(v4106)
  t257 = extract<15:8>(v4106)
  t258 = extract<63:56>(v4132)
  t259 = extract<55:48>(v4132)
  t260 = extract<47:40>(v4132)
  t261 = extract<39:32>(v4132)
  t262 = extract<31:24>(v4132)
  t263 = extract<23:16>(v4132)
  t264 = extract<15:8>(v4132)
  t265 = (extract<31:0>(v5067) & 0x1)
  t266 = extract<63:56>(v5207)
  t267 = extract<55:48>(v5207)
  t268 = extract<47:40>(v5207)
  t269 = extract<39:32>(v5207)
  t270 = extract<31:24>(v5207)
  t271 = extract<23:16>(v5207)
  t272 = extract<15:8>(v5207)
  t273 = extract<31:0>(v5253)
  t274 = extract<63:56>(v5070)
  t275 = extract<55:48>(v5070)
  t276 = extract<47:40>(v5070)
  t277 = extract<39:32>(v5070)
  t278 = extract<31:24>(v5069)
  t279 = extract<23:16>(v5069)
  t280 = extract<15:8>(v5069)
  t281 = extract<63:56>(v5215)
  t282 = extract<55:48>(v5215)
  t283 = extract<47:40>(v5215)
  t284 = extract<39:32>(v5215)
  t285 = extract<31:24>(v5215)
  t286 = extract<23:16>(v5215)
  t287 = extract<15:8>(v5215)
  t288 = extract<63:56>(v5434)
  t289 = extract<55:48>(v5434)
  t290 = extract<47:40>(v5434)
  t291 = extract<39:32>(v5434)
  t292 = extract<31:24>(v5434)
  t293 = extract<23:16>(v5434)
  t294 = extract<15:8>(v5434)
  t295 = extract<63:56>(v5822)
  t296 = extract<55:48>(v5822)
  t297 = extract<47:40>(v5822)
  t298 = extract<39:32>(v5822)
  t299 = extract<31:24>(v5822)
  t300 = extract<23:16>(v5822)
  t301 = extract<15:8>(v5822)
  t302 = extract<63:56>(v6089)
  t303 = extract<55:48>(v6089)
  t304 = extract<47:40>(v6089)
  t305 = extract<39:32>(v6089)
  t306 = extract<31:24>(v6089)
  t307 = extract<23:16>(v6089)
  t308 = extract<15:8>(v6089)
  t309 = extract<63:56>(v6296)
  t310 = extract<55:48>(v6296)
  t311 = extract<47:40>(v6296)
  t312 = extract<39:32>(v6296)
  t313 = extract<31:24>(v6296)
  t314 = extract<23:16>(v6296)
  t315 = extract<15:8>(v6296)
  t316 = extract<63:56>(v6406)
  t317 = extract<55:48>(v6406)
  t318 = extract<47:40>(v6406)
  t319 = extract<39:32>(v6406)
  t320 = extract<31:24>(v6406)
  t321 = extract<23:16>(v6406)
  t322 = extract<15:8>(v6406)
  t323 = extract<63:56>(v6445)
  t324 = extract<55:48>(v6445)
  t325 = extract<47:40>(v6445)
  t326 = extract<39:32>(v6445)
  t327 = extract<31:24>(v6445)
  t328 = extract<23:16>(v6445)
  t329 = extract<15:8>(v6445)
  t330 = extract<63:56>(v6574)
  t331 = extract<55:48>(v6574)
  t332 = extract<47:40>(v6574)
  t333 = extract<39:32>(v6574)
  t334 = extract<31:24>(v6574)
  t335 = extract<23:16>(v6574)
  t336 = extract<15:8>(v6574)
  t337 = extract<63:56>(v6766)
  t338 = extract<55:48>(v6766)
  t339 = extract<47:40>(v6766)
  t340 = extract<39:32>(v6766)
  t341 = extract<31:24>(v6766)
  t342 = extract<23:16>(v6766)
  t343 = extract<15:8>(v6766)
  t344 = extract<63:56>(v6724)
  t345 = extract<55:48>(v6724)
  t346 = extract<47:40>(v6724)
  t347 = extract<39:32>(v6724)
  t348 = extract<31:24>(v6724)
  t349 = extract<23:16>(v6724)
  t350 = extract<15:8>(v6724)
  t351 = extract<63:56>(v6758)
  t352 = extract<55:48>(v6758)
  t353 = extract<47:40>(v6758)
  t354 = extract<39:32>(v6758)
  t355 = extract<31:24>(v6758)
  t356 = extract<23:16>(v6758)
  t357 = extract<15:8>(v6758)
  t358 = (v6752 & v6901)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809efd87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dcccf6: mov rbp, rsp
    rbp = v2770;

    // 0x180dccd00: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180dccd05: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180dccd3d: mov rax, rdx
    rax = v2836;

    // 0x180dccd44: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180dccd69: imul r8, rax
    r8 = v2872;

    // 0x180dccdb4: imul rcx, rax
    rcx = v2955;

    // 0x180dccdcb: mov r9, rsi
    r9 = v2984;

    // 0x180dccdee: imul rsi, r9
    rsi = v3015;

    // 0x180dccdf2: mov rax, r9
    rax = v2986;

    // 0x180dccdf9: mov rdx, rdi
    rdx = v2792;

    // 0x180dcce2d: mov r9, r14
    r9 = v2851;

    // 0x180dcce30: xor r9, rsi
    r9 = v3104;

    // 0x180dcce37: mov rcx, r9
    rcx = v3115;

    // 0x180dcce3e: mov rdi, r9
    rdi = v3115;

    // 0x180dcce55: mov r15, rcx
    r15 = v3146;

    // 0x180dcce69: mov r9, r14
    r9 = v2851;

    // 0x180dcce6c: xor r9, rdx
    r9 = v3167;

    // 0x180dcce73: mov rcx, r9
    rcx = v3178;

    // 0x180dcce7a: mov rsi, r9
    rsi = v3178;

    // 0x180dccea5: mov r11, r14
    r11 = v2851;

    // 0x180dccea8: xor r11, rdi
    r11 = v3235;

    // 0x180dcceaf: mov rcx, r11
    rcx = v3246;

    // 0x180dcceb6: mov r9, r11
    r9 = v3246;

    // 0x180dccedb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180dcceed: mov rcx, r11
    rcx = v3319;

    // 0x180dccef3: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180dccef8: add rdi, rcx
    rdi = t1;

    // 0x180dccf0f: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180dccf17: add rdi, rcx
    rdi = t2;

    // 0x180dccf35: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180dccf3d: add rdi, r11
    rdi = t3;

    // 0x180dccf5b: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180dccf63: add rdi, r11
    rdi = t4;

    // 0x180dccf6d: add rcx, qword ptr [r12 + 0xf0]
    rcx = t5;

    // 0x180dccf7c: imul r15, rax
    r15 = v3154;

    // 0x180dccfa4: mov r11, r14
    r11 = v2851;

    // 0x180dccfa7: xor r11, r9
    r11 = v3540;

    // 0x180dccfae: mov rcx, r11
    rcx = v3551;

    // 0x180dccfb5: mov rbx, r11
    rbx = v3551;

    // 0x180dccfea: mov r11, r14
    r11 = v2851;

    // 0x180dccfed: xor r11, r9
    r11 = v3619;

    // 0x180dccff4: mov rcx, r11
    rcx = v3630;

    // 0x180dccffb: mov rbx, r11
    rbx = v3630;

    // 0x180dcd038: mov r11, r14
    r11 = v2851;

    // 0x180dcd03b: xor r11, rdi
    r11 = v3719;

    // 0x180dcd042: mov rcx, r11
    rcx = v3730;

    // 0x180dcd049: mov r9, r11
    r9 = v3730;

    // 0x180dcd05d: mov r15, r14
    r15 = v2851;

    // 0x180dcd060: xor r15, rbx
    r15 = v3759;

    // 0x180dcd067: mov rcx, r15
    rcx = v3770;

    // 0x180dcd06e: mov rsi, r15
    rsi = v3770;

    // 0x180dcd0a0: mov r11, r14
    r11 = v2851;

    // 0x180dcd0a3: xor r11, r9
    r11 = v3837;

    // 0x180dcd0aa: mov rcx, r11
    rcx = v3848;

    // 0x180dcd0b1: mov rbx, r11
    rbx = v3848;

    // 0x180dcd0d2: mov r9, rcx
    r9 = v3897;

    // 0x180dcd0f2: mov r10, qword ptr [rbp - 0x28]
    r10 = v2836;

    // 0x180dcd107: sub r11, rdx
    r11 = v3976;

    // 0x180dcd10a: imul r11, rcx
    r11 = v3978;

    // 0x180dcd11b: mov rdi, r12
    rdi = v2673;

    // 0x180dcd128: mov rax, r14
    rax = v2851;

    // 0x180dcd12b: xor rax, r12
    rax = v4012;

    // 0x180dcd132: mov rcx, rax
    rcx = v4023;

    // 0x180dcd139: mov r13, rax
    r13 = v4023;

    // 0x180dcd143: mov rcx, rdi
    rcx = v4010;

    // 0x180dcd14a: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x180dcd154: mov rdi, qword ptr [rcx + 8]
    rdi = v2059;

    // 0x180dcd15c: mov rdi, qword ptr [rcx + 0x38]
    rdi = v2050;

    // 0x180dcd167: mov rdi, qword ptr [rcx + 0xb8]
    rdi = v2054;

    // 0x180dcd16e: mov r15, qword ptr [rcx + 0xc8]
    r15 = v2051;

    // 0x180dcd187: mov rcx, qword ptr [rcx + 0x120]
    rcx = v2058;

    // 0x180dcd1aa: mov rax, r10
    rax = v3956;

    // 0x180dcd1e7: mov r8, r14
    r8 = v2851;

    // 0x180dcd1ea: xor r8, rax
    r8 = v4229;

    // 0x180dcd1f1: mov rcx, r8
    rcx = v4240;

    // 0x180dcd1f8: mov r10, r8
    r10 = v4240;

    // 0x180dcd20c: add r11, rdx
    r11 = v3986;

    // 0x180dcd223: add rdx, r11
    rdx = v4287;

    // 0x180dcd230: mov r10, r14
    r10 = v2851;

    // 0x180dcd233: xor r10, rsi
    r10 = v4325;

    // 0x180dcd23a: mov rcx, r10
    rcx = v4336;

    // 0x180dcd241: mov r8, r10
    r8 = v4336;

    // 0x180dcd255: mov r11, r14
    r11 = v2851;

    // 0x180dcd258: xor r11, rax
    r11 = v4365;

    // 0x180dcd25f: mov rcx, r11
    rcx = v4376;

    // 0x180dcd266: mov rbx, r11
    rbx = v4376;

    // 0x180dcd298: mov rsi, r14
    rsi = v2851;

    // 0x180dcd29b: xor rsi, rax
    rsi = v4443;

    // 0x180dcd2a2: mov rcx, rsi
    rcx = v4454;

    // 0x180dcd2a9: mov r11, rsi
    r11 = v4454;

    // 0x180dcd2ca: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x180dcd2d1: mov r12, qword ptr [rbp - 0x50]
    r12 = v2915;

    // 0x180dcd2ec: imul rsi, rcx
    rsi = v4525;

    // 0x180dcd300: mov r10, r14
    r10 = v2851;

    // 0x180dcd303: xor r10, rax
    r10 = v4559;

    // 0x180dcd30a: mov rcx, r10
    rcx = v4570;

    // 0x180dcd311: mov r11, r10
    r11 = v4570;

    // 0x180dcd346: xor r14, rax
    r14 = v4643;

    // 0x180dcd34d: mov rcx, r14
    rcx = v4652;

    // 0x180dcd354: mov r10, r14
    r10 = v4652;

    // 0x180dcd372: mov r8, r10
    r8 = v4701;

    // 0x180dcd385: mov rbx, rdi
    rbx = v4104;

    // 0x180dcd388: xor rbx, r10
    rbx = t6;

    // 0x180dcd38b: imul rbx, r10
    rbx = t7;

    // 0x180dcd38f: mov rcx, rbx
    rcx = v4748;

    // 0x180dcd392: shr rcx, 0x3c
    rcx = t8;

    // 0x180dcd396: mov r11, rbx
    r11 = v4748;

    // 0x180dcd399: shr r11, 0x20
    r11 = t9;

    // 0x180dcd39d: shr r11, cl
    r11 = t10;

    // 0x180dcd3ad: xor r11, rbx
    r11 = t11;

    // 0x180dcd3b0: imul r11, r10
    r11 = t12;

    // 0x180dcd3be: mov rbx, rdi
    rbx = v4104;

    // 0x180dcd3c1: xor rbx, r10
    rbx = t13;

    // 0x180dcd3c4: imul rbx, r10
    rbx = t14;

    // 0x180dcd3c8: mov rcx, rbx
    rcx = v4809;

    // 0x180dcd3cb: shr rcx, 0x3c
    rcx = t15;

    // 0x180dcd3cf: mov r8, rbx
    r8 = v4809;

    // 0x180dcd3d2: shr r8, 0x20
    r8 = t16;

    // 0x180dcd3d6: shr r8, cl
    r8 = t17;

    // 0x180dcd3d9: xor r8, rbx
    r8 = t18;

    // 0x180dcd3dc: imul r8, r10
    r8 = t19;

    // 0x180dcd3e0: xor r11, r8
    r11 = t20;

    // 0x180dcd3ed: xor r10, r11
    r10 = t21;

    // 0x180dcd3fa: mov r14, rdi
    r14 = v4104;

    // 0x180dcd3fd: xor r14, rbx
    r14 = t22;

    // 0x180dcd400: imul r14, rbx
    r14 = t23;

    // 0x180dcd404: mov rcx, r14
    rcx = v4876;

    // 0x180dcd407: shr rcx, 0x3c
    rcx = t24;

    // 0x180dcd40b: mov r11, r14
    r11 = v4876;

    // 0x180dcd40e: shr r11, 0x20
    r11 = t25;

    // 0x180dcd412: shr r11, cl
    r11 = t26;

    // 0x180dcd415: xor r11, r14
    r11 = t27;

    // 0x180dcd418: imul r11, rbx
    r11 = t28;

    // 0x180dcd41c: xor r11, r8
    r11 = t29;

    // 0x180dcd429: mov r14, rdi
    r14 = v4104;

    // 0x180dcd42c: xor r14, rbx
    r14 = t30;

    // 0x180dcd42f: imul r14, rbx
    r14 = t31;

    // 0x180dcd433: mov rcx, r14
    rcx = v4934;

    // 0x180dcd436: shr rcx, 0x3c
    rcx = t32;

    // 0x180dcd43a: mov r12, r14
    r12 = v4934;

    // 0x180dcd43d: shr r12, 0x20
    r12 = t33;

    // 0x180dcd441: shr r12, cl
    r12 = t34;

    // 0x180dcd44e: xor rcx, r11
    rcx = t35;

    // 0x180dcd451: or rcx, r10
    rcx = t36;

    // 0x180dcd454: xor r12, r14
    r12 = t37;

    // 0x180dcd457: imul r12, rbx
    r12 = t38;

    // 0x180dcd45b: xor r12, r8
    r12 = t39;

    // 0x180dcd468: xor rbx, r12
    rbx = t40;

    // 0x180dcd46f: mov r12, qword ptr [rbp - 0x10]
    r12 = v2986;

    // 0x180dcd479: lea r10, [rsi + rax]
    r10 = v4546;

    // 0x180dcd491: imul r11, r15
    r11 = v5033;

    // 0x180dcd49c: or rbx, rcx
    rbx = t41;

    // 0x180dcd4a5: sete r9b
    r9 = t42;

    // 0x180dcd4a9: and r9d, r12d
    r9 = t43;

    // 0x180dcd4b6: mov r14, rdi
    r14 = v4104;

    // 0x180dcd4b9: xor r14, rbx
    r14 = t44;

    // 0x180dcd4bc: imul r14, rbx
    r14 = t45;

    // 0x180dcd4c0: mov rcx, r14
    rcx = v5088;

    // 0x180dcd4c3: shr rcx, 0x3c
    rcx = t46;

    // 0x180dcd4c7: mov r12, r14
    r12 = v5088;

    // 0x180dcd4ca: shr r12, 0x20
    r12 = t47;

    // 0x180dcd4ce: shr r12, cl
    r12 = t48;

    // 0x180dcd4d1: xor r12, r14
    r12 = t49;

    // 0x180dcd4d4: imul r12, rbx
    r12 = t50;

    // 0x180dcd4d8: xor r12, r8
    r12 = t51;

    // 0x180dcd4db: sub r12, rdx
    r12 = t52;

    // 0x180dcd4de: sub r12, rsi
    r12 = t53;

    // 0x180dcd4e1: sub r12, rax
    r12 = v5143;

    // 0x180dcd4e4: sub r12, r11
    r12 = t54;

    // 0x180dcd4f1: add rax, r12
    rax = t55;

    // 0x180dcd50b: imul rax, r9
    rax = t56;

    // 0x180dcd50f: add rcx, rax
    rcx = t57;

    // 0x180dcd512: mov rsi, rcx
    rsi = v5207;

    // 0x180dcd51c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4091;

    // 0x180dcd523: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4132;

    // 0x180dcd52a: sub r10, r11
    r10 = t58;

    // 0x180dcd52d: mov cl, byte ptr [rbp - 0x18]
    rcx = t59;

    // 0x180dcd530: mov al, byte ptr [rbp - 0x38]
    rax = t60;

    // 0x180dcd533: or cl, al
    rcx = t61;

    // 0x180dcd538: or al, bl
    rax = t60;

    // 0x180dcd53a: mov r8d, eax
    r8 = t62;

    // 0x180dcd53d: mov rax, qword ptr [rbp - 0xa8]
    rax = v4187;

    // 0x180dcd54f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3499;

    // 0x180dcd57a: mov r12, r13
    r12 = v4683;

    // 0x180dcd584: mov rdx, r10
    rdx = v5232;

    // 0x180dcd58b: sub rdi, r11
    rdi = t63;

    // 0x180dcd58e: lea rcx, [rax + r11]
    rcx = v5230;

    // 0x180dcd592: sub rdi, rax
    rdi = v5369;

    // 0x180dcd595: sub rdx, rax
    rdx = v5363;

    // 0x180dcd598: mov rax, rdx
    rax = v5387;

    // 0x180dcd59b: imul rdi, r15
    rdi = v5379;

    // 0x180dcd59f: add rcx, rdi
    rcx = t64;

    // 0x180dcd5a2: sub rax, rdi
    rax = t65;

    // 0x180dcd5a5: imul rax, r9
    rax = t66;

    // 0x180dcd5a9: mov r13, r9
    r13 = v5070;

    // 0x180dcd5b0: add rax, rcx
    rax = t67;

    // 0x180dcd5b3: mov r14, qword ptr [rbp - 0x68]
    r14 = v4010;

    // 0x180dcd5c8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3908;

    // 0x180dcd5da: add rsi, rcx
    rsi = v5474;

    // 0x180dcd5dd: mov rax, qword ptr [rbp - 0x58]
    rax = v3958;

    // 0x180dcd5e1: imul rsi, rax
    rsi = v5476;

    // 0x180dcd5f9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4211;

    // 0x180dcd608: or rsi, rax
    rsi = v5484;

    // 0x180dcd60b: mov rdi, rsi
    rdi = v5536;

    // 0x180dcd61c: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x180dcd623: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3288;

    // 0x180dcd63e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3339;

    // 0x180dcd64f: lea rax, [r10 + rbx]
    rax = t68;

    // 0x180dcd657: mov rdx, r8
    rdx = v5579;

    // 0x180dcd65a: sub rdx, rax
    rdx = v5608;

    // 0x180dcd65d: imul rdx, rdi
    rdx = v5610;

    // 0x180dcd671: mov r8, rsi
    r8 = v5567;

    // 0x180dcd674: lea rdi, [rax + rdx]
    rdi = v5618;

    // 0x180dcd678: mov r9, r11
    r9 = v5631;

    // 0x180dcd68b: imul r9, qword ptr [rbp - 0x28]
    r9 = v5655;

    // 0x180dcd690: sub r10, rdi
    r10 = t69;

    // 0x180dcd693: sub r10, r9
    r10 = t70;

    // 0x180dcd696: add r10, rbx
    r10 = t71;

    // 0x180dcd699: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3370;

    // 0x180dcd69d: sub rsi, rax
    rsi = v5691;

    // 0x180dcd6a0: sub rsi, rdx
    rsi = t72;

    // 0x180dcd6ad: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3306;

    // 0x180dcd6be: sub rsi, r9
    rsi = t73;

    // 0x180dcd6c7: mov rdx, r10
    rdx = v5683;

    // 0x180dcd6ca: mov rax, r10
    rax = v5683;

    // 0x180dcd6d1: sub rsi, rax
    rsi = v5740;

    // 0x180dcd6d4: sub rdx, rax
    rdx = v5764;

    // 0x180dcd6d7: add rdi, rax
    rdi = v5756;

    // 0x180dcd6da: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5041;

    // 0x180dcd6e1: imul rsi, r12
    rsi = v5772;

    // 0x180dcd6e5: sub rdx, rsi
    rdx = t74;

    // 0x180dcd6e8: add rdi, rsi
    rdi = t75;

    // 0x180dcd6eb: imul rdx, r13
    rdx = t76;

    // 0x180dcd6ef: add rdi, rdx
    rdi = t77;

    // 0x180dcd703: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3391;

    // 0x180dcd727: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3419;

    // 0x180dcd738: lea rax, [rdx + r15]
    rax = t78;

    // 0x180dcd741: mov rdi, rsi
    rdi = v5862;

    // 0x180dcd744: sub rdi, rax
    rdi = v5889;

    // 0x180dcd747: imul rdi, qword ptr [rbp - 8]
    rdi = v5891;

    // 0x180dcd74f: lea r9, [rax + rdi]
    r9 = v5899;

    // 0x180dcd753: mov r10, r14
    r10 = v5903;

    // 0x180dcd766: mov r13, qword ptr [rbp - 0x28]
    r13 = v4533;

    // 0x180dcd76a: imul r10, r13
    r10 = v5925;

    // 0x180dcd76e: sub rdx, r9
    rdx = t79;

    // 0x180dcd771: sub rdx, r10
    rdx = t80;

    // 0x180dcd774: add rdx, r15
    rdx = t81;

    // 0x180dcd777: mov r15, qword ptr [rbp - 0x38]
    r15 = v5276;

    // 0x180dcd77b: add r15, qword ptr [rbp - 0x108]
    r15 = v3440;

    // 0x180dcd782: sub r15, rax
    r15 = v5965;

    // 0x180dcd7a1: mov rax, rdx
    rax = v5955;

    // 0x180dcd7a4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4683;

    // 0x180dcd7af: sub r15, rax
    r15 = v6007;

    // 0x180dcd7b2: sub rdx, rax
    rdx = v5955;

    // 0x180dcd7b5: add r9, rax
    r9 = v6023;

    // 0x180dcd7b8: mov r8, r12
    r8 = v5796;

    // 0x180dcd7bb: imul r15, r12
    r15 = v6039;

    // 0x180dcd7bf: sub rdx, r15
    rdx = t82;

    // 0x180dcd7c5: imul rdx, qword ptr [rbp - 0x10]
    rdx = t83;

    // 0x180dcd7ca: add r9, rdx
    r9 = v6085;

    // 0x180dcd7cd: mov rax, qword ptr [rbp - 0x68]
    rax = v4010;

    // 0x180dcd7d8: sub rcx, qword ptr [rbp - 0x18]
    rcx = v5501;

    // 0x180dcd7e9: imul rdx, r13
    rdx = v6120;

    // 0x180dcd801: mov r12, rbx
    r12 = v6033;

    // 0x180dcd808: or r12, r13
    r12 = v5933;

    // 0x180dcd80b: mov rax, qword ptr [rbp - 0x30]
    rax = v3908;

    // 0x180dcd817: sub rsi, rax
    rsi = v5862;

    // 0x180dcd81a: imul rsi, qword ptr [rbp - 8]
    rsi = v6180;

    // 0x180dcd81f: sub r14, rax
    r14 = v5903;

    // 0x180dcd832: sub rcx, r15
    rcx = v6143;

    // 0x180dcd842: imul r13, r8
    r13 = v6228;

    // 0x180dcd846: mov r9, r8
    r9 = v6063;

    // 0x180dcd859: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4078;

    // 0x180dcd85d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4106;

    // 0x180dcd864: sub r10, rcx
    r10 = t84;

    // 0x180dcd867: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5332;

    // 0x180dcd86f: mov r8, qword ptr [rbp - 0x70]
    r8 = v4119;

    // 0x180dcd873: sub r8, rcx
    r8 = t85;

    // 0x180dcd876: sub r8, rdx
    r8 = v6280;

    // 0x180dcd879: imul r8, r9
    r8 = v6288;

    // 0x180dcd881: mov rcx, r10
    rcx = v6264;

    // 0x180dcd884: sub rcx, rdx
    rcx = v6311;

    // 0x180dcd887: mov r10, rdx
    r10 = v6274;

    // 0x180dcd88a: sub rcx, r8
    rcx = t86;

    // 0x180dcd88d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5070;

    // 0x180dcd891: imul rcx, r8
    rcx = t87;

    // 0x180dcd895: imul rbx, r8
    rbx = t88;

    // 0x180dcd899: or r8, r9
    r8 = t89;

    // 0x180dcd89c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3461;

    // 0x180dcd8a3: sub rdx, rax
    rdx = v6348;

    // 0x180dcd8a6: add rax, rdi
    rax = v5999;

    // 0x180dcd8a9: sub rdx, rsi
    rdx = t90;

    // 0x180dcd8af: imul r14, r12
    r14 = v6210;

    // 0x180dcd8b3: sub rdx, r14
    rdx = t91;

    // 0x180dcd8b9: imul rdx, r8
    rdx = t92;

    // 0x180dcd8bd: add rax, rdx
    rax = t93;

    // 0x180dcd8c0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4010;

    // 0x180dcd8cb: mov rax, qword ptr [rbp - 0x80]
    rax = v4078;

    // 0x180dcd8cf: add rax, r10
    rax = v6427;

    // 0x180dcd8d2: add rax, qword ptr [rbp - 0x70]
    rax = t94;

    // 0x180dcd8d6: add rcx, rax
    rcx = t95;

    // 0x180dcd8ea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3908;

    // 0x180dcd8f2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3480;

    // 0x180dcd8fd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5579;

    // 0x180dcd901: sub rcx, rdx
    rcx = v6478;

    // 0x180dcd904: imul rcx, qword ptr [rbp - 8]
    rcx = v6480;

    // 0x180dcd909: sub r11, rdx
    r11 = v5631;

    // 0x180dcd91c: imul r11, r12
    r11 = v6510;

    // 0x180dcd920: sub rdi, rdx
    rdi = v6472;

    // 0x180dcd923: sub rdi, rcx
    rdi = t96;

    // 0x180dcd926: sub rdi, r11
    rdi = t97;

    // 0x180dcd929: imul rdi, r8
    rdi = t98;

    // 0x180dcd92d: add rdx, qword ptr [rbp - 0x60]
    rdx = v5721;

    // 0x180dcd937: add rdx, rdi
    rdx = t99;

    // 0x180dcd95d: add rax, qword ptr [rbp - 0x118]
    rax = v2792;

    // 0x180dcd968: add rax, qword ptr [rbp - 0x18]
    rax = v6630;

    // 0x180dcd970: add rax, r15
    rax = v6646;

    // 0x180dcd976: add rax, rbx
    rax = t100;

    // 0x180dcd983: add rcx, rax
    rcx = t101;

    // 0x180dcd986: add rcx, qword ptr [rbp - 0xc8]
    rcx = t102;

    // 0x180dcd98d: mov r12, rsi
    r12 = v6414;

    // 0x180dcd997: pop rbp
    rbp = v2057;

    // 0x1803d3d1a: mov rsp, r12
    rsp = v6696;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5434;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5822;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6089;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6406;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6445;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6574;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6740;

    // 0x18014a178: mov rax, rcx
    rax = v6738;

    // 0x18014a185: mov rsi, rcx
    rsi = v6738;

    // 0x18014a188: imul rsi, r11
    rsi = t103;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6846;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t104;

    // 0x18014a193: mov rcx, rsi
    rcx = v6846;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t105;

    // 0x18014a19a: shr rdx, cl
    rdx = t106;

    // 0x18014a19d: xor rdx, rsi
    rdx = t107;

    // 0x18014a1a0: imul rdx, r11
    rdx = t108;

    // 0x18014a1a4: xor rdx, rax
    rdx = t109;

    // 0x18014a1b1: imul rax, rdx
    rax = t110;

    // 0x18014a1bf: xor rcx, rax
    rcx = t111;

    // 0x18014a1d1: imul rdx, rax
    rdx = t112;

    // 0x18014a1df: xor rsi, rdx
    rsi = t113;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6901;

    // 0x18014a1ea: mov rax, r11
    rax = v6931;

    // 0x18014a1ed: mul r10
    rax = t114;
    rdx = t115;

    // 0x18014a1f0: div r8
    rax = t116;
    rdx = t117;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t118;
    *(uint8_t*)0x7fff001fee4e = t119;
    *(uint8_t*)0x7fff001fee4d = t120;
    *(uint8_t*)0x7fff001fee4c = t121;
    *(uint8_t*)0x7fff001fee4b = t122;
    *(uint8_t*)0x7fff001fee4a = t123;
    *(uint8_t*)0x7fff001fee49 = t124;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t125;
    *(uint8_t*)0x7fff001fee7e = t126;
    *(uint8_t*)0x7fff001fee7d = t127;
    *(uint8_t*)0x7fff001fee7c = t128;
    *(uint8_t*)0x7fff001fee7b = t129;
    *(uint8_t*)0x7fff001fee7a = t130;
    *(uint8_t*)0x7fff001fee79 = t131;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t132;
    *(uint8_t*)0x7fff001fee26 = t133;
    *(uint8_t*)0x7fff001fee25 = t134;
    *(uint8_t*)0x7fff001fee24 = t135;
    *(uint8_t*)0x7fff001fee23 = t136;
    *(uint8_t*)0x7fff001fee22 = t137;
    *(uint8_t*)0x7fff001fee21 = t138;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t139;
    *(uint8_t*)0x7fff001feebe = t140;
    *(uint8_t*)0x7fff001feebd = t141;
    *(uint8_t*)0x7fff001feebc = t142;
    *(uint8_t*)0x7fff001feebb = t143;
    *(uint8_t*)0x7fff001feeba = t144;
    *(uint8_t*)0x7fff001feeb9 = t145;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t146;
    *(uint8_t*)0x7fff001feec6 = t147;
    *(uint8_t*)0x7fff001feec5 = t148;
    *(uint8_t*)0x7fff001feec4 = t149;
    *(uint8_t*)0x7fff001feec3 = t150;
    *(uint8_t*)0x7fff001feec2 = t151;
    *(uint8_t*)0x7fff001feec1 = t152;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t153;
    *(uint8_t*)0x7fff001feee6 = t154;
    *(uint8_t*)0x7fff001feee5 = t155;
    *(uint8_t*)0x7fff001feee4 = t156;
    *(uint8_t*)0x7fff001feee3 = t157;
    *(uint8_t*)0x7fff001feee2 = t158;
    *(uint8_t*)0x7fff001feee1 = t159;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t160;
    *(uint8_t*)0x7fff001feefe = t161;
    *(uint8_t*)0x7fff001feefd = t162;
    *(uint8_t*)0x7fff001feefc = t163;
    *(uint8_t*)0x7fff001feefb = t164;
    *(uint8_t*)0x7fff001feefa = t165;
    *(uint8_t*)0x7fff001feef9 = t166;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t167;
    *(uint8_t*)0x7fff001fef0e = t168;
    *(uint8_t*)0x7fff001fef0d = t169;
    *(uint8_t*)0x7fff001fef0c = t170;
    *(uint8_t*)0x7fff001fef0b = t171;
    *(uint8_t*)0x7fff001fef0a = t172;
    *(uint8_t*)0x7fff001fef09 = t173;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t174;
    *(uint8_t*)0x7fff001fef36 = t175;
    *(uint8_t*)0x7fff001fef35 = t176;
    *(uint8_t*)0x7fff001fef34 = t177;
    *(uint8_t*)0x7fff001fef33 = t178;
    *(uint8_t*)0x7fff001fef32 = t179;
    *(uint8_t*)0x7fff001fef31 = t180;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t188;
    *(uint8_t*)0x7fff001fef7e = t189;
    *(uint8_t*)0x7fff001fef7d = t190;
    *(uint8_t*)0x7fff001fef7c = t191;
    *(uint8_t*)0x7fff001fef7b = t192;
    *(uint8_t*)0x7fff001fef7a = t193;
    *(uint8_t*)0x7fff001fef79 = t194;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t195;
    *(uint8_t*)0x7fff001fefbe = t196;
    *(uint8_t*)0x7fff001fefbd = t197;
    *(uint8_t*)0x7fff001fefbc = t198;
    *(uint8_t*)0x7fff001fefbb = t199;
    *(uint8_t*)0x7fff001fefba = t200;
    *(uint8_t*)0x7fff001fefb9 = t201;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180393708: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809efd98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809efda9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dcccf5: push rbp
    *(uint8_t*)0x7fff001fee37 = t195;
    *(uint8_t*)0x7fff001fee36 = t196;
    *(uint8_t*)0x7fff001fee35 = t197;
    *(uint8_t*)0x7fff001fee34 = t198;
    *(uint8_t*)0x7fff001fee33 = t199;
    *(uint8_t*)0x7fff001fee32 = t200;
    *(uint8_t*)0x7fff001fee31 = t201;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dccd24: cmp r10, rax
    *(bytes<0>*)<sym> = 0x939321eddd4fe799;

    // 0x180dccd37: cmp r10, rax
    *(bytes<0>*)<sym> = 0x939321eddd4fe79a;

    // 0x180dccd40: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x180dccd77: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8059ca02e19314ab;

    // 0x180dccd8a: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8059ca02e19314ac;

    // 0x180dccd90: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2915;

    // 0x180dccdc4: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2cfe86aa10464f74;

    // 0x180dccdf5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2986;

    // 0x180dccdfc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x180dcced4: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x40;
    *(uint8_t*)0x7fff001fed56 = 0xa0;
    *(uint8_t*)0x7fff001fed55 = 0x94;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0x52;
    *(uint8_t*)0x7fff001fed51 = 0x50;
    *(uint64_t*)0x7fff001fed50 = v3288;

    // 0x180dccee3: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3306;

    // 0x180dccefb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t202;
    *(uint8_t*)0x7fff001fed4e = t203;
    *(uint8_t*)0x7fff001fed4d = t204;
    *(uint8_t*)0x7fff001fed4c = t205;
    *(uint8_t*)0x7fff001fed4b = t206;
    *(uint8_t*)0x7fff001fed4a = t207;
    *(uint8_t*)0x7fff001fed49 = t208;
    *(uint64_t*)0x7fff001fed48 = v3339;

    // 0x180dccf1a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t209;
    *(uint8_t*)0x7fff001fedd6 = t210;
    *(uint8_t*)0x7fff001fedd5 = t211;
    *(uint8_t*)0x7fff001fedd4 = t212;
    *(uint8_t*)0x7fff001fedd3 = t213;
    *(uint8_t*)0x7fff001fedd2 = t214;
    *(uint8_t*)0x7fff001fedd1 = t215;
    *(uint64_t*)0x7fff001fedd0 = v3370;

    // 0x180dccf2b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x3c;
    *(uint8_t*)0x7fff001fed3e = 0x44;
    *(uint8_t*)0x7fff001fed3d = 0x2e;
    *(uint8_t*)0x7fff001fed3c = 0x4e;
    *(uint8_t*)0x7fff001fed3b = 0x52;
    *(uint8_t*)0x7fff001fed3a = 0x47;
    *(uint8_t*)0x7fff001fed39 = 0x62;
    *(uint64_t*)0x7fff001fed38 = v3391;

    // 0x180dccf40: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t216;
    *(uint8_t*)0x7fff001fed36 = t217;
    *(uint8_t*)0x7fff001fed35 = t218;
    *(uint8_t*)0x7fff001fed34 = t219;
    *(uint8_t*)0x7fff001fed33 = t220;
    *(uint8_t*)0x7fff001fed32 = t221;
    *(uint8_t*)0x7fff001fed31 = t222;
    *(uint64_t*)0x7fff001fed30 = v3419;

    // 0x180dccf54: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0x14;
    *(uint8_t*)0x7fff001fed2d = 0x1d;
    *(uint8_t*)0x7fff001fed2c = 0x68;
    *(uint8_t*)0x7fff001fed2b = 0x6c;
    *(uint8_t*)0x7fff001fed2a = 0x59;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v3440;

    // 0x180dccf66: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t223;
    *(uint8_t*)0x7fff001feda6 = t224;
    *(uint8_t*)0x7fff001feda5 = t225;
    *(uint8_t*)0x7fff001feda4 = t226;
    *(uint8_t*)0x7fff001feda3 = t227;
    *(uint8_t*)0x7fff001feda2 = t228;
    *(uint8_t*)0x7fff001feda1 = t229;
    *(uint64_t*)0x7fff001feda0 = v3461;

    // 0x180dccf75: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t230;
    *(uint8_t*)0x7fff001fed26 = t231;
    *(uint8_t*)0x7fff001fed25 = t232;
    *(uint8_t*)0x7fff001fed24 = t233;
    *(uint8_t*)0x7fff001fed23 = t234;
    *(uint8_t*)0x7fff001fed22 = t235;
    *(uint8_t*)0x7fff001fed21 = t236;
    *(uint64_t*)0x7fff001fed20 = v3480;

    // 0x180dccf80: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3499;

    // 0x180dccf93: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x881da154794f7d5f;

    // 0x180dccfd6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe214c73bd87032e3;

    // 0x180dcd00b: mov dword ptr [rbp - 0x40], r15d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180dcd025: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa46c562c03b6c6c5;

    // 0x180dcd02b: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180dcd0da: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3908;

    // 0x180dcd0e2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x180dcd0f9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3958;

    // 0x180dcd111: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x3f;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0x96;
    *(uint8_t*)0x7fff001fed73 = 0xec;
    *(uint8_t*)0x7fff001fed72 = 0xef;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v3990;

    // 0x180dcd146: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4010;

    // 0x180dcd14d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xb2;
    *(uint8_t*)0x7fff001fedad = 0xef;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0x11;
    *(uint8_t*)0x7fff001fedaa = 0x10;
    *(uint8_t*)0x7fff001feda9 = 0x5c;
    *(uint64_t*)0x7fff001feda8 = v4065;

    // 0x180dcd158: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t237;
    *(uint8_t*)0x7fff001fedb6 = t238;
    *(uint8_t*)0x7fff001fedb5 = t239;
    *(uint8_t*)0x7fff001fedb4 = t240;
    *(uint8_t*)0x7fff001fedb3 = t241;
    *(uint8_t*)0x7fff001fedb2 = t242;
    *(uint8_t*)0x7fff001fedb1 = t243;
    *(uint64_t*)0x7fff001fedb0 = v4078;

    // 0x180dcd160: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t244;
    *(uint8_t*)0x7fff001fed7e = t245;
    *(uint8_t*)0x7fff001fed7d = t246;
    *(uint8_t*)0x7fff001fed7c = t247;
    *(uint8_t*)0x7fff001fed7b = t248;
    *(uint8_t*)0x7fff001fed7a = t249;
    *(uint8_t*)0x7fff001fed79 = t250;
    *(uint64_t*)0x7fff001fed78 = v4091;

    // 0x180dcd175: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t251;
    *(uint8_t*)0x7fff001fed5e = t252;
    *(uint8_t*)0x7fff001fed5d = t253;
    *(uint8_t*)0x7fff001fed5c = t254;
    *(uint8_t*)0x7fff001fed5b = t255;
    *(uint8_t*)0x7fff001fed5a = t256;
    *(uint8_t*)0x7fff001fed59 = t257;
    *(uint64_t*)0x7fff001fed58 = v4106;

    // 0x180dcd183: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4119;

    // 0x180dcd18e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v4132;

    // 0x180dcd19f: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x180333527 = 0x0;
    *(uint8_t*)0x180333526 = 0x0;
    *(uint8_t*)0x180333525 = 0x0;
    *(uint8_t*)0x180333524 = 0x0;
    *(uint8_t*)0x180333523 = 0x0;
    *(uint8_t*)0x180333522 = 0x0;
    *(uint8_t*)0x180333521 = 0x0;
    *(uint64_t*)0x180333520 = v2851;

    // 0x180dcd1bf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xe2;
    *(uint8_t*)0x7fff001fed8e = 0xa3;
    *(uint8_t*)0x7fff001fed8d = 0x7d;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0xab;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v4187;

    // 0x180dcd1d6: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4211;

    // 0x180dcd2e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4533;

    // 0x180dcd335: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa03e66f8e5f988f2;

    // 0x180dcd36e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x57;
    *(uint8_t*)0x7fff001fede6 = 0xf3;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0xa8;
    *(uint8_t*)0x7fff001fede3 = 0x9f;
    *(uint8_t*)0x7fff001fede2 = 0xc6;
    *(uint8_t*)0x7fff001fede1 = 0xdf;
    *(uint64_t*)0x7fff001fede0 = v4701;

    // 0x180dcd495: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5041;

    // 0x180dcd4a9: and r9d, r12d
    *(bytes<0>*)<sym> = t265;

    // 0x180dcd515: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t266;
    *(uint8_t*)0x7fff001fed6e = t267;
    *(uint8_t*)0x7fff001fed6d = t268;
    *(uint8_t*)0x7fff001fed6c = t269;
    *(uint8_t*)0x7fff001fed6b = t270;
    *(uint8_t*)0x7fff001fed6a = t271;
    *(uint8_t*)0x7fff001fed69 = t272;
    *(uint64_t*)0x7fff001fed68 = v5207;

    // 0x180dcd53a: mov r8d, eax
    *(bytes<0>*)<sym> = t273;

    // 0x180dcd556: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5276;

    // 0x180dcd576: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5332;

    // 0x180dcd57d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4683;

    // 0x180dcd5ac: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
    *(uint64_t*)0x7fff001fee20 = v5070;

    // 0x180dcd5b7: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t281;
    *(uint8_t*)0x7fff001fee46 = t282;
    *(uint8_t*)0x7fff001fee45 = t283;
    *(uint8_t*)0x7fff001fee44 = t284;
    *(uint8_t*)0x7fff001fee43 = t285;
    *(uint8_t*)0x7fff001fee42 = t286;
    *(uint8_t*)0x7fff001fee41 = t287;
    *(uint64_t*)0x7fff001fee40 = v5215;

    // 0x180dcd5ba: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t288;
    *(uint8_t*)0x7fff001fee7e = t289;
    *(uint8_t*)0x7fff001fee7d = t290;
    *(uint8_t*)0x7fff001fee7c = t291;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
    *(uint64_t*)0x7fff001fee78 = v5434;

    // 0x180dcd5e5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xfd;
    *(uint8_t*)0x7fff001fedf6 = 0x66;
    *(uint8_t*)0x7fff001fedf5 = 0xf0;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0x45;
    *(uint8_t*)0x7fff001fedf2 = 0x57;
    *(uint8_t*)0x7fff001fedf1 = 0xe2;
    *(uint64_t*)0x7fff001fedf0 = v5486;

    // 0x180dcd604: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5521;

    // 0x180dcd60e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5536;

    // 0x180dcd63a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0xcc;
    *(uint8_t*)0x7fff001feddd = 0xa;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0x1a;
    *(uint8_t*)0x7fff001fedda = 0xb3;
    *(uint8_t*)0x7fff001fedd9 = 0xe8;
    *(uint64_t*)0x7fff001fedd8 = v5579;

    // 0x180dcd6ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x86;
    *(uint8_t*)0x7fff001fedd6 = 0xe4;
    *(uint8_t*)0x7fff001fedd5 = 0xa3;
    *(uint8_t*)0x7fff001fedd4 = 0x98;
    *(uint8_t*)0x7fff001fedd3 = 0xa3;
    *(uint8_t*)0x7fff001fedd2 = 0x9e;
    *(uint8_t*)0x7fff001fedd1 = 0x2a;
    *(uint64_t*)0x7fff001fedd0 = v5721;

    // 0x180dcd6f2: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t295;
    *(uint8_t*)0x7fff001feebe = t296;
    *(uint8_t*)0x7fff001feebd = t297;
    *(uint8_t*)0x7fff001feebc = t298;
    *(uint8_t*)0x7fff001feebb = t299;
    *(uint8_t*)0x7fff001feeba = t300;
    *(uint8_t*)0x7fff001feeb9 = t301;
    *(uint64_t*)0x7fff001feeb8 = v5822;

    // 0x180dcd7d1: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t302;
    *(uint8_t*)0x7fff001feec6 = t303;
    *(uint8_t*)0x7fff001feec5 = t304;
    *(uint8_t*)0x7fff001feec4 = t305;
    *(uint8_t*)0x7fff001feec3 = t306;
    *(uint8_t*)0x7fff001feec2 = t307;
    *(uint8_t*)0x7fff001feec1 = t308;
    *(uint64_t*)0x7fff001feec0 = v6089;

    // 0x180dcd7ed: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xa3;
    *(uint8_t*)0x7fff001fee16 = 0x6c;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xaa;
    *(uint8_t*)0x7fff001fee13 = 0x3d;
    *(uint8_t*)0x7fff001fee12 = 0xe;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v6128;

    // 0x180dcd87d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t309;
    *(uint8_t*)0x7fff001fedc6 = t310;
    *(uint8_t*)0x7fff001fedc5 = t311;
    *(uint8_t*)0x7fff001fedc4 = t312;
    *(uint8_t*)0x7fff001fedc3 = t313;
    *(uint8_t*)0x7fff001fedc2 = t314;
    *(uint8_t*)0x7fff001fedc1 = t315;
    *(uint64_t*)0x7fff001fedc0 = v6296;

    // 0x180dcd8c4: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t316;
    *(uint8_t*)0x7fff001feee6 = t317;
    *(uint8_t*)0x7fff001feee5 = t318;
    *(uint8_t*)0x7fff001feee4 = t319;
    *(uint8_t*)0x7fff001feee3 = t320;
    *(uint8_t*)0x7fff001feee2 = t321;
    *(uint8_t*)0x7fff001feee1 = t322;
    *(uint64_t*)0x7fff001feee0 = v6406;

    // 0x180dcd8d9: mov qword ptr [rsi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t323;
    *(uint8_t*)0x7fff001fef0e = t324;
    *(uint8_t*)0x7fff001fef0d = t325;
    *(uint8_t*)0x7fff001fef0c = t326;
    *(uint8_t*)0x7fff001fef0b = t327;
    *(uint8_t*)0x7fff001fef0a = t328;
    *(uint8_t*)0x7fff001fef09 = t329;
    *(uint64_t*)0x7fff001fef08 = v6445;

    // 0x180dcd93a: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t330;
    *(uint8_t*)0x7fff001fef36 = t331;
    *(uint8_t*)0x7fff001fef35 = t332;
    *(uint8_t*)0x7fff001fef34 = t333;
    *(uint8_t*)0x7fff001fef33 = t334;
    *(uint8_t*)0x7fff001fef32 = t335;
    *(uint8_t*)0x7fff001fef31 = t336;
    *(uint64_t*)0x7fff001fef30 = v6574;

    // 0x180dcd956: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x14;
    *(uint8_t*)0x7fff001fefde = 0xf3;
    *(uint8_t*)0x7fff001fefdd = 0x7a;
    *(uint8_t*)0x7fff001fefdc = 0x66;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0xbb;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v6603;

    // 0x1803d3d1d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x1803d3d22;

    // 0x1803d3d2a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x1803d3d2f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t337;
    *(uint8_t*)0x7fff001feff6 = t338;
    *(uint8_t*)0x7fff001feff5 = t339;
    *(uint8_t*)0x7fff001feff4 = t340;
    *(uint8_t*)0x7fff001feff3 = t341;
    *(uint8_t*)0x7fff001feff2 = t342;
    *(uint8_t*)0x7fff001feff1 = t343;
    *(uint64_t*)0x7fff001feff0 = v6766;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t344;
    *(uint8_t*)0x7fff001fefee = t345;
    *(uint8_t*)0x7fff001fefed = t346;
    *(uint8_t*)0x7fff001fefec = t347;
    *(uint8_t*)0x7fff001fefeb = t348;
    *(uint8_t*)0x7fff001fefea = t349;
    *(uint8_t*)0x7fff001fefe9 = t350;
    *(uint64_t*)0x7fff001fefe8 = v6724;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t351;
    *(uint8_t*)0x7fff001fefe6 = t352;
    *(uint8_t*)0x7fff001fefe5 = t353;
    *(uint8_t*)0x7fff001fefe4 = t354;
    *(uint8_t*)0x7fff001fefe3 = t355;
    *(uint8_t*)0x7fff001fefe2 = t356;
    *(uint8_t*)0x7fff001fefe1 = t357;
    *(uint64_t*)0x7fff001fefe0 = v6758;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6752;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t358;
```
