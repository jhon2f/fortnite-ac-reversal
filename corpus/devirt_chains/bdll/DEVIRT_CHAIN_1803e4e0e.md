# Devirtualized pseudocode — chain bdll_1803e4e0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4e0e` |
| seed | `0x774d2c8412f9ffe2` |
| insns_emulated | `4000` |
| expected_insns | `904` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 7151 |
| stmts after lifting | 8007 |
| constant-only writes before fold | 7247 |
| constant-only writes after fold  | 7247 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6632 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff030
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17b6
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2792)
    t2 = (v2910 - v2798)
    t3 = (v2926 + v2918)
    t4 = (v2798 + v2792)
    t5 = (v2940 + v2936)
    t6 = (v2948 - v2906)
    t7 = (v3458 + v3451)
    t8 = (v3474 + v3466)
    t9 = (v3584 - v3594)
   t10 = (v3606 + v3598)
   t11 = (v3594 + v2906)
   t12 = (v5254 - v3156)
   t13 = (v5264 + v5256)
   t14 = (v5334 + v3176)
   t15 = concat(extract<63:8>(v5338), 0x1)
   t16 = concat(extract<63:8>(v5266), 0x1)
   t17 = zext<?>(v5384)
   t18 = (v5389 - v5387)
   t19 = (v5425 - v5387)
   t20 = (v5432 - v5419)
   t21 = (v5448 + v5440)
   t22 = (v5419 + v5387)
   t23 = (v5458 + v5472)
   t24 = -(v5472)
   t25 = (v5450 - v5472)
   t26 = (v5669 - v5676)
   t27 = (v5686 + v5678)
   t28 = -(v5676)
   t29 = (v5720 - v5722)
   t30 = (v5742 + v5726)
   t31 = -(v5726)
   t32 = (v5766 + v5792)
   t33 = (v5782 - v5792)
   t34 = (v5774 - v5792)
   t35 = zext<?>(v5886)
   t36 = zext<?>(v5894)
   t37 = zext<?>(v5903)
   t38 = zext<?>(v5910)
   t39 = (v5919 >> 0x14)
   t40 = zext<?>(v5937)
   t41 = zext<?>(v5949)
   t42 = zext<?>(v5952)
   t43 = zext<?>(v5960)
   t44 = zext<?>(v5968)
   t45 = (v5906 >> 0x15)
   t46 = zext<?>(v5994)
   t47 = zext<?>(v5997)
   t48 = concat(0x0, (((~(v6007) & ~(v6011)) == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, (((~(v6026) & ~(v6030)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6034)
   t51 = zext<?>(v6043)
   t52 = zext<?>(v6048)
   t53 = zext<?>(v6057)
   t54 = (v6058 << 0x15)
   t55 = (v5969 | v6068)
   t56 = (v6084 >> 0x29)
   t57 = zext<?>(v6102)
   t58 = zext<?>(v6121)
   t59 = zext<?>(v6129)
   t60 = (v6082 >> 0x2a)
   t61 = zext<?>(v6164)
   t62 = zext<?>(v6173)
   t63 = concat(0x0, (((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v6205)
   t65 = concat(0x0, ((v6226 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v6230)
   t67 = zext<?>(v6233)
   t68 = zext<?>(v6241)
   t69 = concat(0x0, (((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v6273)
   t71 = zext<?>(v6282)
   t72 = concat(0x0, ((v6303 == 1) ? 0x1 : 0x0))
   t73 = (v6307 & v6075)
   t74 = zext<?>(v6316)
   t75 = zext<?>(v6319)
   t76 = zext<?>(v6327)
   t77 = zext<?>(v6335)
   t78 = zext<?>(v6346)
   t79 = zext<?>(v6354)
   t80 = zext<?>(v6363)
   t81 = zext<?>(v6372)
   t82 = (v6364 << 0x2a)
   t83 = (v6309 | v6380)
   t84 = (v6396 >> 0x3f)
   t85 = zext<?>(v6414)
   t86 = (v6394 >> 0x3e)
   t87 = zext<?>(v6436)
   t88 = zext<?>(v6444)
   t89 = concat(extract<63:8>(v6415), (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v6226 == 1) ? 0x1 : 0x0) & v6202))
   t91 = concat(0x0, ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202)))
   t92 = zext<?>(v6478)
   t93 = concat(extract<63:8>(v6445), ((v6492 == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v6445), (((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))))
   t95 = concat(extract<63:8>(v6445), ((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v6445), (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444)))
   t97 = concat(0x0, (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((v6303 == 1) ? 0x1 : 0x0) & v6270))
   t99 = concat(0x0, ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270)))
  t100 = zext<?>(v6547)
  t101 = zext<?>(v6556)
  t102 = concat(0x0, ((v6570 == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))))
  t104 = concat(0x0, ((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)) ^ (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444))))
  t106 = zext<?>(v6596)
  t107 = (v6597 << 0x3f)
  t108 = ((extract<0:0>((v6387 >> 0x3f)) == 0) ? v6387 : (v6387 & (v6387 - 0x8000000000000000)))
  t109 = (v6607 | v6599)
  t110 = (v6635 - v6609)
  t111 = (v6627 - v6609)
  t112 = (v6651 - v6647)
  t113 = (v6667 + v6659)
  t114 = (v6609 + v6647)
  t115 = (v6637 - v6647)
  t116 = (v6677 + v6697)
  t117 = (v6685 - v6697)
  t118 = (v6669 - v6697)
  t119 = concat(extract<63:8>(v6753), 0x1)
  t120 = (v6948 & 0xffffffffffffff00)
  t121 = (v6957 | v6950)
  t122 = (v6966 * v6959)
  t123 = (v6972 * v6959)
  t124 = (v6974 + v6946)
  t125 = (v6993 + v6968)
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2050)
  t134 = extract<55:48>(v2050)
  t135 = extract<47:40>(v2050)
  t136 = extract<39:32>(v2050)
  t137 = extract<31:24>(v2050)
  t138 = extract<23:16>(v2050)
  t139 = extract<15:8>(v2050)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2247)
  t183 = extract<55:48>(v2247)
  t184 = extract<47:40>(v2247)
  t185 = extract<39:32>(v2247)
  t186 = extract<31:24>(v2247)
  t187 = extract<23:16>(v2247)
  t188 = extract<15:8>(v2247)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2792)
  t211 = extract<55:48>(v2792)
  t212 = extract<47:40>(v2792)
  t213 = extract<39:32>(v2792)
  t214 = extract<31:24>(v2792)
  t215 = extract<23:16>(v2792)
  t216 = extract<15:8>(v2792)
  t217 = extract<63:56>(v3345)
  t218 = extract<55:48>(v3345)
  t219 = extract<47:40>(v3345)
  t220 = extract<39:32>(v3345)
  t221 = extract<31:24>(v3345)
  t222 = extract<23:16>(v3345)
  t223 = extract<15:8>(v3345)
  t224 = extract<63:56>(v3358)
  t225 = extract<55:48>(v3358)
  t226 = extract<47:40>(v3358)
  t227 = extract<39:32>(v3358)
  t228 = extract<31:24>(v3358)
  t229 = extract<23:16>(v3358)
  t230 = extract<15:8>(v3358)
  t231 = extract<63:56>(v3371)
  t232 = extract<55:48>(v3371)
  t233 = extract<47:40>(v3371)
  t234 = extract<39:32>(v3371)
  t235 = extract<31:24>(v3371)
  t236 = extract<23:16>(v3371)
  t237 = extract<15:8>(v3371)
  t238 = extract<63:56>(v3384)
  t239 = extract<55:48>(v3384)
  t240 = extract<47:40>(v3384)
  t241 = extract<39:32>(v3384)
  t242 = extract<31:24>(v3384)
  t243 = extract<23:16>(v3384)
  t244 = extract<15:8>(v3384)
  t245 = extract<63:56>(v3399)
  t246 = extract<55:48>(v3399)
  t247 = extract<47:40>(v3399)
  t248 = extract<39:32>(v3399)
  t249 = extract<31:24>(v3399)
  t250 = extract<23:16>(v3399)
  t251 = extract<15:8>(v3399)
  t252 = extract<63:56>(v3412)
  t253 = extract<55:48>(v3412)
  t254 = extract<47:40>(v3412)
  t255 = extract<39:32>(v3412)
  t256 = extract<31:24>(v3412)
  t257 = extract<23:16>(v3412)
  t258 = extract<15:8>(v3412)
  t259 = extract<63:56>(v5338)
  t260 = extract<55:48>(v5338)
  t261 = extract<47:40>(v5338)
  t262 = extract<39:32>(v5338)
  t263 = extract<31:24>(v5338)
  t264 = extract<23:16>(v5338)
  t265 = extract<15:8>(v5338)
  t266 = extract<31:0>(v5377)
  t267 = extract<63:56>(v5537)
  t268 = extract<55:48>(v5537)
  t269 = extract<47:40>(v5537)
  t270 = extract<39:32>(v5537)
  t271 = extract<31:24>(v5537)
  t272 = extract<23:16>(v5537)
  t273 = extract<15:8>(v5537)
  t274 = extract<63:56>(v5844)
  t275 = extract<55:48>(v5844)
  t276 = extract<47:40>(v5844)
  t277 = extract<39:32>(v5844)
  t278 = extract<31:24>(v5844)
  t279 = extract<23:16>(v5844)
  t280 = extract<15:8>(v5844)
  t281 = (0xbac5f579 & extract<31:0>(v5884))
  t282 = (v5886 + v5886)
  t283 = extract<31:0>((v5874 + v5884))
  t284 = (v5903 - v5894)
  t285 = (extract<31:0>(v5921) & 0x191eabac)
  t286 = extract<31:0>(v5947)
  t287 = (v5949 & 0x1fffff)
  t288 = (v5903 & 0x1fffff)
  t289 = (v5910 & 0x1fffff)
  t290 = extract<31:0>((v5987 + v5978))
  t291 = (extract<31:0>(v5978) & 0x1fffff)
  t292 = (v5952 - v5960)
  t293 = (v5968 - v5960)
  t294 = (v5994 + extract<31:0>(v6015))
  t295 = extract<31:0>(v6015)
  t296 = (v6034 - v5937)
  t297 = (v6048 - extract<31:0>(v6032))
  t298 = (extract<31:0>(v6086) & 0x3810c8)
  t299 = extract<63:56>(v6103)
  t300 = extract<55:48>(v6103)
  t301 = extract<47:40>(v6103)
  t302 = extract<39:32>(v6103)
  t303 = extract<31:24>(v6102)
  t304 = extract<23:16>(v6102)
  t305 = extract<15:8>(v6102)
  t306 = (v6034 & 0x1fffff)
  t307 = (v6057 & 0x1fffff)
  t308 = (0x1c0864 + extract<31:0>(v6137))
  t309 = (extract<31:0>(v6137) & 0x1fffff)
  t310 = (v5997 - v6121)
  t311 = (0xc8f55d6 + v6043)
  t312 = (v6205 & 0x1fffff)
  t313 = extract<31:0>(v6228)
  t314 = (v6230 & v6043)
  t315 = (v6233 | extract<31:0>(v6196))
  t316 = (v6129 - v6121)
  t317 = extract<31:0>(v6032)
  t318 = (v5937 + extract<31:0>(v6032))
  t319 = -(v6273)
  t320 = (v6282 & 0x1fffff)
  t321 = extract<31:0>(v6305)
  t322 = (v6316 & extract<31:0>(v6032))
  t323 = (v6319 | extract<31:0>(v6264))
  t324 = (v6164 + v6241)
  t325 = (v6335 & 0x1fffff)
  t326 = (v6335 - v6102)
  t327 = (v6354 - v6327)
  t328 = (0x1fffff & v6363)
  t329 = extract<31:0>(v6398)
  t330 = (extract<31:0>(v6422) & 0x1)
  t331 = (v6436 ^ v6414)
  t332 = (v6173 - v6346)
  t333 = (v6241 + 0x1c0864)
  t334 = (v6478 & 0x1fffff)
  t335 = (v6372 - v6346)
  t336 = (v6327 + v6102)
  t337 = -(v6547)
  t338 = (v6556 & 0x1fffff)
  t339 = (((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)) ^ (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444)))
  t340 = zext<?>(v6595)
  t341 = extract<63:56>(v6811)
  t342 = extract<55:48>(v6811)
  t343 = extract<47:40>(v6811)
  t344 = extract<39:32>(v6811)
  t345 = extract<31:24>(v6811)
  t346 = extract<23:16>(v6811)
  t347 = extract<15:8>(v6811)
  t348 = extract<63:56>(v6824)
  t349 = extract<55:48>(v6824)
  t350 = extract<47:40>(v6824)
  t351 = extract<39:32>(v6824)
  t352 = extract<31:24>(v6824)
  t353 = extract<23:16>(v6824)
  t354 = extract<15:8>(v6824)
  t355 = extract<63:56>(v6837)
  t356 = extract<55:48>(v6837)
  t357 = extract<47:40>(v6837)
  t358 = extract<39:32>(v6837)
  t359 = extract<31:24>(v6837)
  t360 = extract<23:16>(v6837)
  t361 = extract<15:8>(v6837)
  t362 = extract<63:56>(v6753)
  t363 = extract<55:48>(v6753)
  t364 = extract<47:40>(v6753)
  t365 = extract<39:32>(v6753)
  t366 = extract<31:24>(v6753)
  t367 = extract<23:16>(v6753)
  t368 = extract<15:8>(v6753)
  t369 = extract<63:56>(v6997)
  t370 = extract<55:48>(v6997)
  t371 = extract<47:40>(v6997)
  t372 = extract<39:32>(v6997)
  t373 = extract<31:24>(v6997)
  t374 = extract<23:16>(v6997)
  t375 = extract<15:8>(v6997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800973db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e13899: mov rbp, rsp
    rbp = v2770;

    // 0x180e138a3: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180e138ab: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180e138e7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180e13925: mov rcx, r15
    rcx = v2906;

    // 0x180e13928: sub rcx, r9
    rcx = t1;

    // 0x180e1392b: sub rcx, rdi
    rcx = t2;

    // 0x180e13938: add rsi, rcx
    rsi = t3;

    // 0x180e1393b: imul rsi, rax
    rsi = v2928;

    // 0x180e1393f: add rdi, r9
    rdi = t4;

    // 0x180e13942: mov rdx, r9
    rdx = v2792;

    // 0x180e13953: mov r10, r8
    r10 = v2849;

    // 0x180e13956: xor r10, r9
    r10 = v2961;

    // 0x180e1395d: mov rcx, r10
    rcx = v2972;

    // 0x180e13964: mov rax, r10
    rax = v2972;

    // 0x180e1396e: add rdi, rsi
    rdi = t5;

    // 0x180e13982: mov r9, r8
    r9 = v2849;

    // 0x180e13985: xor r9, rsi
    r9 = v3020;

    // 0x180e1398c: mov rcx, r9
    rcx = v3031;

    // 0x180e13993: mov r10, r9
    r10 = v3031;

    // 0x180e139be: mov r10, r8
    r10 = v2849;

    // 0x180e139c1: xor r10, rsi
    r10 = v3087;

    // 0x180e139c8: mov rcx, r10
    rcx = v3098;

    // 0x180e139cf: mov r11, r10
    r11 = v3098;

    // 0x180e13a0e: mov r13, rsi
    r13 = v3176;

    // 0x180e13a28: mov r10, r8
    r10 = v2849;

    // 0x180e13a2b: xor r10, r9
    r10 = v3213;

    // 0x180e13a32: mov rcx, r10
    rcx = v3224;

    // 0x180e13a39: mov r11, r10
    r11 = v3224;

    // 0x180e13a71: mov rcx, r9
    rcx = v3285;

    // 0x180e13a74: mov r14, r9
    r14 = v3285;

    // 0x180e13a82: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e13a8e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e13a99: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e13aa2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e13aab: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e13ab4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e13ac3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180e13acb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e13ad7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180e13b05: sub rdx, r15
    rdx = t6;

    // 0x180e13b08: add rdx, rcx
    rdx = t7;

    // 0x180e13b15: add rcx, rdx
    rcx = t8;

    // 0x180e13b4a: mov rdi, r10
    rdi = v3397;

    // 0x180e13b5d: mov r10, rsi
    r10 = v3560;

    // 0x180e13b67: add rdi, r9
    rdi = v3550;

    // 0x180e13b6a: mov r13, qword ptr [rbp - 0x18]
    r13 = v2868;

    // 0x180e13b6e: imul rcx, r13
    rcx = v3476;

    // 0x180e13b72: sub rdi, rcx
    rdi = t9;

    // 0x180e13b7f: add rsi, rdi
    rsi = t10;

    // 0x180e13b82: add rcx, r15
    rcx = t11;

    // 0x180e13b85: mov r11, qword ptr [rbp - 0x10]
    r11 = v2836;

    // 0x180e13b89: imul rsi, r11
    rsi = v3608;

    // 0x180e13b95: mov rcx, rdx
    rcx = v3630;

    // 0x180e13ba2: sub rsi, rdx
    rsi = v3653;

    // 0x180e13ba9: add rsi, rcx
    rsi = v3645;

    // 0x180e13bac: imul rcx, r13
    rcx = v3645;

    // 0x180e13bbd: mov r15, rsi
    r15 = v3698;

    // 0x180e13bca: mov rdi, r8
    rdi = v2849;

    // 0x180e13bcd: xor rdi, rsi
    rdi = v3708;

    // 0x180e13bd4: mov rcx, rdi
    rcx = v3719;

    // 0x180e13bdb: mov r9, rdi
    r9 = v3719;

    // 0x180e13bef: mov rdi, r9
    rdi = v3759;

    // 0x180e13c06: mov rsi, rcx
    rsi = v3779;

    // 0x180e13c09: mov rdx, rcx
    rdx = v3779;

    // 0x180e13c0c: xor rsi, rax
    rsi = v3781;

    // 0x180e13c13: mov rcx, rsi
    rcx = v3794;

    // 0x180e13c1a: mov r9, rsi
    r9 = v3794;

    // 0x180e13c31: mov rbx, rdx
    rbx = v3785;

    // 0x180e13c34: xor rbx, r10
    rbx = v3830;

    // 0x180e13c3b: mov rcx, rbx
    rcx = v3841;

    // 0x180e13c42: mov rsi, rbx
    rsi = v3841;

    // 0x180e13c98: mov rbx, rdx
    rbx = v3785;

    // 0x180e13c9b: xor rbx, r9
    rbx = v3934;

    // 0x180e13ca2: mov rcx, rbx
    rcx = v3956;

    // 0x180e13ca9: mov r14, rbx
    r14 = v3956;

    // 0x180e13ce0: mov r10, rdx
    r10 = v3785;

    // 0x180e13ce3: xor r10, r9
    r10 = v4032;

    // 0x180e13cea: mov rcx, r10
    rcx = v4043;

    // 0x180e13cf1: mov r14, r10
    r14 = v4043;

    // 0x180e13d26: mov r10, rdx
    r10 = v3785;

    // 0x180e13d29: xor r10, r9
    r10 = v4113;

    // 0x180e13d30: mov rcx, r10
    rcx = v4124;

    // 0x180e13d37: mov r14, r10
    r14 = v4124;

    // 0x180e13d51: sub r14, rax
    r14 = v4182;

    // 0x180e13d6b: mov rbx, r8
    rbx = v2849;

    // 0x180e13d6e: xor rbx, rsi
    rbx = v4207;

    // 0x180e13d75: mov rcx, rbx
    rcx = v4218;

    // 0x180e13d7c: mov r10, rbx
    r10 = v4218;

    // 0x180e13d83: shr r10, cl
    r10 = v4233;

    // 0x180e13d8a: add r9, rax
    r9 = v3910;

    // 0x180e13d9e: mov rbx, r8
    rbx = v2849;

    // 0x180e13da1: xor rbx, rax
    rbx = v4270;

    // 0x180e13da8: mov rcx, rbx
    rcx = v4281;

    // 0x180e13daf: mov rsi, rbx
    rsi = v4281;

    // 0x180e13dcd: mov rbx, r8
    rbx = v2849;

    // 0x180e13dd0: mov r15, r8
    r15 = v2849;

    // 0x180e13dd3: xor rbx, rax
    rbx = v4328;

    // 0x180e13dda: mov rcx, rbx
    rcx = v4341;

    // 0x180e13de1: mov r14, rbx
    r14 = v4341;

    // 0x180e13e12: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x180e13e23: sub r11, r9
    r11 = v4417;

    // 0x180e13e2d: imul r11, rax
    r11 = v4419;

    // 0x180e13e4b: mov r10, r8
    r10 = v2849;

    // 0x180e13e4e: xor r10, rdx
    r10 = v4471;

    // 0x180e13e55: mov rcx, r10
    rcx = v4482;

    // 0x180e13e5c: mov r14, r10
    r14 = v4482;

    // 0x180e13e9f: mov r10, r8
    r10 = v2849;

    // 0x180e13ea2: xor r10, rdx
    r10 = v4573;

    // 0x180e13ea9: mov rcx, r10
    rcx = v4584;

    // 0x180e13eb0: mov rax, r10
    rax = v4584;

    // 0x180e13ecb: mov rcx, rax
    rcx = v4624;

    // 0x180e13ece: sub rcx, r9
    rcx = v4642;

    // 0x180e13eeb: mov r13, r15
    r13 = v4332;

    // 0x180e13eee: mov rbx, r15
    rbx = v4332;

    // 0x180e13ef1: xor rbx, r10
    rbx = v4670;

    // 0x180e13ef8: mov rcx, rbx
    rcx = v4683;

    // 0x180e13eff: mov rsi, rbx
    rsi = v4683;

    // 0x180e13f13: xor r15, r14
    r15 = v4712;

    // 0x180e13f1a: mov rcx, r15
    rcx = v4721;

    // 0x180e13f28: mov r12, r15
    r12 = v4721;

    // 0x180e13f2f: shr r12, cl
    r12 = v4747;

    // 0x180e13f5a: mov rbx, r13
    rbx = v4672;

    // 0x180e13f5d: xor rbx, r10
    rbx = v4799;

    // 0x180e13f64: mov rcx, rbx
    rcx = v4810;

    // 0x180e13f6b: mov r14, rbx
    r14 = v4810;

    // 0x180e13f91: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2836;

    // 0x180e13f9b: lea r10, [r11 + r8]
    r10 = v4440;

    // 0x180e13f9f: lea r12, [r10 + r9]
    r12 = v4881;

    // 0x180e13fb8: imul rbx, rax
    rbx = v4887;

    // 0x180e13fbe: mov rdi, rdx
    rdi = v4870;

    // 0x180e14008: mov rax, r13
    rax = v4672;

    // 0x180e1400b: xor rax, rdx
    rax = v4984;

    // 0x180e14012: mov rcx, rax
    rcx = v5006;

    // 0x180e14019: mov r12, rax
    r12 = v5006;

    // 0x180e1404a: xor r13, rax
    r13 = v5072;

    // 0x180e14051: mov rcx, r13
    rcx = v5081;

    // 0x180e14058: mov r12, r13
    r12 = v5081;

    // 0x180e14072: sub r12, r9
    r12 = v5130;

    // 0x180e14078: sub r12, r8
    r12 = v5145;

    // 0x180e1407e: sub r12, r14
    r12 = v5161;

    // 0x180e1408e: add r9, qword ptr [rbp - 0x90]
    r9 = v3332;

    // 0x180e1409b: add r9, r14
    r9 = v5203;

    // 0x180e140ab: mov r8, rdi
    r8 = v5112;

    // 0x180e140b2: add rcx, rax
    rcx = v5221;

    // 0x180e140bc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3345;

    // 0x180e140c0: sub rcx, qword ptr [rbp - 0x40]
    rcx = t12;

    // 0x180e140ce: add rax, rcx
    rax = t13;

    // 0x180e140d1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x180e140dc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4951;

    // 0x180e140e4: mov r10, qword ptr [rbp - 0x68]
    r10 = v4895;

    // 0x180e140f1: or rdx, r8
    rdx = v5309;

    // 0x180e140f4: mov rbx, r8
    rbx = v5229;

    // 0x180e140f7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4555;

    // 0x180e140fb: or rdx, r11
    rdx = v5316;

    // 0x180e140fe: imul rdx, rax
    rdx = v5266;

    // 0x180e14102: add rdx, qword ptr [rbp - 0x28]
    rdx = t14;

    // 0x180e1410a: mov dl, byte ptr [rbp - 2]
    rdx = t15;

    // 0x180e1410d: or dl, byte ptr [rbp - 3]
    rdx = t15;

    // 0x180e14110: mov r8, qword ptr [rbp - 0x70]
    r8 = v4427;

    // 0x180e14114: mov al, byte ptr [rbp - 4]
    rax = t16;

    // 0x180e14117: or al, r8b
    rax = t16;

    // 0x180e1411a: or dl, al
    rdx = t15;

    // 0x180e1411c: mov eax, edx
    rax = t17;

    // 0x180e1411e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x180e14122: mov r9, qword ptr [rbp - 0x38]
    r9 = v3358;

    // 0x180e14126: sub r9, rdx
    r9 = t18;

    // 0x180e1412c: or rax, r11
    rax = v5399;

    // 0x180e14133: imul rax, r9
    rax = v5391;

    // 0x180e14144: sub rcx, rdx
    rcx = t19;

    // 0x180e14147: sub rcx, rax
    rcx = t20;

    // 0x180e14154: add rsi, rcx
    rsi = t21;

    // 0x180e14157: lea rcx, [rax + rdx]
    rcx = t22;

    // 0x180e1415b: mov rdx, r9
    rdx = v5391;

    // 0x180e14161: mov rax, rsi
    rax = v5450;

    // 0x180e14164: imul rax, r10
    rax = v5470;

    // 0x180e14168: add rcx, rax
    rcx = t23;

    // 0x180e1416b: sub rdx, rax
    rdx = t24;

    // 0x180e1416e: sub rsi, rax
    rsi = t25;

    // 0x180e14175: mov r14, rdi
    r14 = v5287;

    // 0x180e14178: add rcx, rdx
    rcx = v5476;

    // 0x180e1417b: sub rsi, rdx
    rsi = v5492;

    // 0x180e14189: add rsi, rcx
    rsi = v5506;

    // 0x180e1419a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3785;

    // 0x180e141a1: mov rax, r9
    rax = v5558;

    // 0x180e141a4: xor rax, rdx
    rax = v5556;

    // 0x180e141ab: mov rcx, rax
    rcx = v5569;

    // 0x180e141b2: mov rsi, rax
    rsi = v5569;

    // 0x180e141c9: mov rax, r9
    rax = v5558;

    // 0x180e141cc: xor rax, rdi
    rax = v5605;

    // 0x180e141d3: mov rcx, rax
    rcx = v5616;

    // 0x180e141d6: mov r9, rax
    r9 = v5616;

    // 0x180e141ff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3371;

    // 0x180e14203: sub rdx, rdi
    rdx = t26;

    // 0x180e14210: add rcx, rdx
    rcx = t27;

    // 0x180e14218: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3630;

    // 0x180e1421c: sub rsi, rdi
    rsi = t28;

    // 0x180e1421f: sub rsi, rcx
    rsi = v5702;

    // 0x180e14222: mov rdx, rsi
    rdx = v5710;

    // 0x180e14225: mov r9, rsi
    r9 = v5710;

    // 0x180e14228: imul rdx, r8
    rdx = v5718;

    // 0x180e1422c: add rcx, rdx
    rcx = v5722;

    // 0x180e1422f: sub r9, rdx
    r9 = t29;

    // 0x180e14232: mov rsi, rdi
    rsi = v5676;

    // 0x180e14235: add rsi, rcx
    rsi = t30;

    // 0x180e14238: neg rcx
    rcx = t31;

    // 0x180e1423b: mov rdx, rcx
    rdx = v5752;

    // 0x180e14242: add rsi, rdx
    rsi = v5744;

    // 0x180e14245: sub r9, rdx
    r9 = v5734;

    // 0x180e14248: sub rcx, rdx
    rcx = v5752;

    // 0x180e1424b: mov rdx, r9
    rdx = v5774;

    // 0x180e1424e: imul rdx, r10
    rdx = v5790;

    // 0x180e14252: add rsi, rdx
    rsi = t32;

    // 0x180e14255: sub rcx, rdx
    rcx = t33;

    // 0x180e14258: sub r9, rdx
    r9 = t34;

    // 0x180e1425f: add rsi, rcx
    rsi = v5796;

    // 0x180e14262: sub r9, rcx
    r9 = v5812;

    // 0x180e14269: add r9, rsi
    r9 = v5824;

    // 0x180e1428d: mov rax, qword ptr [rbp - 0x78]
    rax = v3399;

    // 0x180e14291: and ecx, eax
    rcx = t35;

    // 0x180e14293: add ecx, ecx
    rcx = t36;

    // 0x180e14295: lea r10d, [r11 + rax]
    r10 = t37;

    // 0x180e14299: mov rsi, rax
    rsi = v5884;

    // 0x180e1429c: mov eax, r10d
    rax = t37;

    // 0x180e1429f: sub r10d, ecx
    r10 = t38;

    // 0x180e142a2: mov rcx, rsi
    rcx = v5906;

    // 0x180e142a5: shr rcx, 0x14
    rcx = t39;

    // 0x180e142a9: mov rdx, r11
    rdx = v5874;

    // 0x180e142b0: and ecx, edx
    rcx = t40;

    // 0x180e142b8: mov rdx, rsi
    rdx = v5906;

    // 0x180e142bb: mov edi, edx
    rdi = t41;

    // 0x180e142bd: and edi, r13d
    rdi = t42;

    // 0x180e142c0: and eax, r13d
    rax = t43;

    // 0x180e142c3: and r10d, r13d
    r10 = t44;

    // 0x180e142c6: mov r14, rsi
    r14 = v5906;

    // 0x180e142c9: shr rsi, 0x15
    rsi = t45;

    // 0x180e142cd: mov rdx, r11
    rdx = v5874;

    // 0x180e142d4: lea r8d, [rdx + rsi]
    r8 = t46;

    // 0x180e142d8: and esi, r13d
    rsi = t47;

    // 0x180e142e2: seta dil
    rdi = t48;

    // 0x180e142ec: seta r9b
    r9 = t49;

    // 0x180e142f0: add r8d, edi
    r8 = t50;

    // 0x180e142f3: mov r12d, edi
    r12 = t51;

    // 0x180e142f6: mov ebx, r8d
    rbx = t50;

    // 0x180e142f9: sub r8d, ecx
    r8 = t52;

    // 0x180e142fc: sub r8d, r9d
    r8 = t53;

    // 0x180e142ff: mov r15d, r8d
    r15 = t53;

    // 0x180e14302: shl r8, 0x15
    r8 = t54;

    // 0x180e14306: or r10, r8
    r10 = t55;

    // 0x180e14309: mov r8, r14
    r8 = v5976;

    // 0x180e1430c: mov rdi, r14
    rdi = v5976;

    // 0x180e1430f: shr rdi, 0x29
    rdi = t56;

    // 0x180e14313: mov rax, r11
    rax = v5874;

    // 0x180e1431a: and edi, eax
    rdi = t57;

    // 0x180e14320: and ebx, r13d
    rbx = t58;

    // 0x180e14323: and r15d, r13d
    r15 = t59;

    // 0x180e14326: shr r8, 0x2a
    r8 = t60;

    // 0x180e1432a: mov rax, r11
    rax = v5874;

    // 0x180e14335: add eax, r8d
    rax = t61;

    // 0x180e14338: and r8d, r13d
    r8 = t62;

    // 0x180e14340: seta r14b
    r14 = t63;

    // 0x180e14348: add edx, r12d
    rdx = t64;

    // 0x180e14353: sete dil
    rdi = t65;

    // 0x180e14357: mov esi, edi
    rsi = t66;

    // 0x180e14359: and esi, r12d
    rsi = t67;

    // 0x180e1435c: or esi, r14d
    rsi = t68;

    // 0x180e14365: seta r12b
    r12 = t69;

    // 0x180e1436d: add ecx, r9d
    rcx = t70;

    // 0x180e14370: neg ecx
    rcx = t71;

    // 0x180e1437a: sete bl
    rbx = t72;

    // 0x180e14387: and rcx, r10
    rcx = t73;

    // 0x180e1438a: mov r10d, ebx
    r10 = t74;

    // 0x180e1438d: and r10d, r9d
    r10 = t75;

    // 0x180e14390: or r10d, r12d
    r10 = t76;

    // 0x180e14393: add eax, esi
    rax = t77;

    // 0x180e14395: mov r15d, eax
    r15 = t77;

    // 0x180e14398: and r15d, r13d
    r15 = t78;

    // 0x180e1439b: sub eax, dword ptr [rbp - 0x10]
    rax = t79;

    // 0x180e1439e: sub eax, r10d
    rax = t80;

    // 0x180e143a1: and r13d, eax
    r13 = t81;

    // 0x180e143a4: shl rax, 0x2a
    rax = t82;

    // 0x180e143a8: or rcx, rax
    rcx = t83;

    // 0x180e143ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3399;

    // 0x180e143af: mov rax, rdx
    rax = v6394;

    // 0x180e143b2: shr rax, 0x3f
    rax = t84;

    // 0x180e143b6: mov r9, r11
    r9 = v5874;

    // 0x180e143bd: xor eax, r9d
    rax = t85;

    // 0x180e143c0: shr rdx, 0x3e
    rdx = t86;

    // 0x180e143c8: and edx, r11d
    rdx = t87;

    // 0x180e143cb: xor edx, eax
    rdx = t88;

    // 0x180e143cd: mov r9, rdx
    r9 = v6445;

    // 0x180e143d3: seta al
    rax = t89;

    // 0x180e143d6: and dil, byte ptr [rbp - 0x30]
    rdi = t90;

    // 0x180e143da: or r14b, dil
    r14 = t91;

    // 0x180e143dd: add esi, dword ptr [rbp - 0x48]
    rsi = t92;

    // 0x180e143e6: sete dl
    rdx = t93;

    // 0x180e143e9: and dl, r14b
    rdx = t94;

    // 0x180e143ec: or dl, al
    rdx = t95;

    // 0x180e143ee: xor dl, r9b
    rdx = t96;

    // 0x180e143f4: seta dil
    rdi = t97;

    // 0x180e143f8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3679;

    // 0x180e143ff: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3885;

    // 0x180e1440a: and bl, byte ptr [rbp - 0x20]
    rbx = t98;

    // 0x180e1440d: or r12b, bl
    r12 = t99;

    // 0x180e14410: add r10d, dword ptr [rbp - 0x10]
    r10 = t100;

    // 0x180e14414: neg r10d
    r10 = t101;

    // 0x180e1441e: sete sil
    rsi = t102;

    // 0x180e14422: and sil, r12b
    rsi = t103;

    // 0x180e14425: or sil, dil
    rsi = t104;

    // 0x180e14428: xor sil, dl
    rsi = t105;

    // 0x180e1442b: movzx edx, sil
    rdx = t106;

    // 0x180e1442f: shl rdx, 0x3f
    rdx = t107;

    // 0x180e14433: btr rcx, 0x3f
    rcx = t108;

    // 0x180e14438: or rcx, rdx
    rcx = t109;

    // 0x180e14445: mov r8, qword ptr [rbp - 0x50]
    r8 = v2794;

    // 0x180e14453: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3384;

    // 0x180e1445a: sub rdi, rcx
    rdi = t110;

    // 0x180e1445d: mov r9, qword ptr [rbp - 0x28]
    r9 = v5401;

    // 0x180e14461: imul r9, rdi
    r9 = v6637;

    // 0x180e14465: sub rsi, rcx
    rsi = t111;

    // 0x180e14468: sub rsi, r9
    rsi = t112;

    // 0x180e14475: add rdx, rsi
    rdx = t113;

    // 0x180e14478: add rcx, r9
    rcx = t114;

    // 0x180e1447b: sub rdi, r9
    rdi = t115;

    // 0x180e1447e: mov rsi, rdx
    rsi = v6669;

    // 0x180e14481: mov r9, qword ptr [rbp - 0x68]
    r9 = v4895;

    // 0x180e14485: imul rsi, r9
    rsi = v6693;

    // 0x180e14489: add rcx, rsi
    rcx = t116;

    // 0x180e1448c: sub rdi, rsi
    rdi = t117;

    // 0x180e1448f: sub rdx, rsi
    rdx = t118;

    // 0x180e14492: mov r14, qword ptr [rbp - 0x60]
    r14 = v4951;

    // 0x180e1449a: add rcx, rdi
    rcx = v6701;

    // 0x180e1449d: sub rdx, rdi
    rdx = v6717;

    // 0x180e144a0: mov r11, qword ptr [rbp - 0x98]
    r11 = v5323;

    // 0x180e144ab: add rdx, rcx
    rdx = v6731;

    // 0x180e144ae: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3560;

    // 0x180e144bb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4672;

    // 0x180e144c2: sub rax, rsi
    rax = v6531;

    // 0x180e144c5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4531;

    // 0x180e144d3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180e144da: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5235;

    // 0x180e144e5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5338;

    // 0x180e144ee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5537;

    // 0x180e144f7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5844;

    // 0x180e14508: setne dl
    rdx = t119;

    // 0x180e1450b: or dl, byte ptr [rbp - 1]
    rdx = t119;

    // 0x180e14511: mov r15, qword ptr [rbp - 0x70]
    r15 = v4427;

    // 0x180e14515: and dl, r15b
    rdx = t119;

    // 0x180e14518: or dl, r9b
    rdx = t119;

    // 0x180e14527: add rdx, rsi
    rdx = v6777;

    // 0x180e14532: mov rax, r8
    rax = v6618;

    // 0x180e14539: mov rdx, rax
    rdx = v6936;

    // 0x180e1453c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3412;

    // 0x180e14543: mov rax, rdi
    rax = v6946;

    // 0x180e14546: and rax, 0xffffffffffffff00
    rax = t120;

    // 0x180e1454f: or rdx, rax
    rdx = t121;

    // 0x180e1455c: imul rax, rdx
    rax = t122;

    // 0x180e1456a: imul rsi, rdx
    rsi = t123;

    // 0x180e1456e: add rsi, rdi
    rsi = t124;

    // 0x180e14571: or rcx, r11
    rcx = v6870;

    // 0x180e14574: imul rcx, rsi
    rcx = v6978;

    // 0x180e14578: add rcx, rax
    rcx = t125;

    // 0x180e1458d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3332;

    // 0x180e145af: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3285;

    // 0x180e145c7: sub rsi, rax
    rsi = v7018;

    // 0x180e145cd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4555;

    // 0x180e145d5: sub rsi, rcx
    rsi = v7062;

    // 0x180e145e5: add rcx, rax
    rcx = v7048;

    // 0x180e145f2: add rax, rcx
    rax = v7110;

    // 0x180e145f9: add rax, rdi
    rax = v7112;

    // 0x180e14624: add rax, r8
    rax = v7160;

    // 0x180e1462c: sub r8, rax
    r8 = v7156;

    // 0x180e14639: add rcx, r8
    rcx = v7182;

    // 0x180e1463c: imul rcx, r15
    rcx = v7184;

    // 0x180e14654: sub r8, rdx
    r8 = v7196;

    // 0x180e14665: imul rdi, r9
    rdi = v7228;

    // 0x180e1467d: sub r8, r9
    r8 = v7234;

    // 0x180e14687: add rax, qword ptr [rbp - 0x110]
    rax = v3313;

    // 0x180e14691: add rax, rdx
    rax = v7284;

    // 0x180e14697: add rax, r9
    rax = v7300;

    // 0x180e1469a: add rax, r8
    rax = v7308;

    // 0x180e146b4: pop rbp
    rbp = v2057;

    // 0x1803cc813: mov rsp, r12
    rsp = v6796;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6811;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6824;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6837;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6753;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6908;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6997;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803cc823: call qword ptr [rax + 0x48]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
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
    *(uint8_t*)0x7fff001fee7f = t133;
    *(uint8_t*)0x7fff001fee7e = t134;
    *(uint8_t*)0x7fff001fee7d = t135;
    *(uint8_t*)0x7fff001fee7c = t136;
    *(uint8_t*)0x7fff001fee7b = t137;
    *(uint8_t*)0x7fff001fee7a = t138;
    *(uint8_t*)0x7fff001fee79 = t139;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001feebf = t147;
    *(uint8_t*)0x7fff001feebe = t148;
    *(uint8_t*)0x7fff001feebd = t149;
    *(uint8_t*)0x7fff001feebc = t150;
    *(uint8_t*)0x7fff001feebb = t151;
    *(uint8_t*)0x7fff001feeba = t152;
    *(uint8_t*)0x7fff001feeb9 = t153;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t154;
    *(uint8_t*)0x7fff001feec6 = t155;
    *(uint8_t*)0x7fff001feec5 = t156;
    *(uint8_t*)0x7fff001feec4 = t157;
    *(uint8_t*)0x7fff001feec3 = t158;
    *(uint8_t*)0x7fff001feec2 = t159;
    *(uint8_t*)0x7fff001feec1 = t160;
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
    *(uint8_t*)0x7fff001feee7 = t161;
    *(uint8_t*)0x7fff001feee6 = t162;
    *(uint8_t*)0x7fff001feee5 = t163;
    *(uint8_t*)0x7fff001feee4 = t164;
    *(uint8_t*)0x7fff001feee3 = t165;
    *(uint8_t*)0x7fff001feee2 = t166;
    *(uint8_t*)0x7fff001feee1 = t167;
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
    *(uint8_t*)0x7fff001feeff = t168;
    *(uint8_t*)0x7fff001feefe = t169;
    *(uint8_t*)0x7fff001feefd = t170;
    *(uint8_t*)0x7fff001feefc = t171;
    *(uint8_t*)0x7fff001feefb = t172;
    *(uint8_t*)0x7fff001feefa = t173;
    *(uint8_t*)0x7fff001feef9 = t174;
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
    *(uint8_t*)0x7fff001fef0f = t175;
    *(uint8_t*)0x7fff001fef0e = t176;
    *(uint8_t*)0x7fff001fef0d = t177;
    *(uint8_t*)0x7fff001fef0c = t178;
    *(uint8_t*)0x7fff001fef0b = t179;
    *(uint8_t*)0x7fff001fef0a = t180;
    *(uint8_t*)0x7fff001fef09 = t181;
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
    *(uint8_t*)0x7fff001fef37 = t182;
    *(uint8_t*)0x7fff001fef36 = t183;
    *(uint8_t*)0x7fff001fef35 = t184;
    *(uint8_t*)0x7fff001fef34 = t185;
    *(uint8_t*)0x7fff001fef33 = t186;
    *(uint8_t*)0x7fff001fef32 = t187;
    *(uint8_t*)0x7fff001fef31 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef7f = t196;
    *(uint8_t*)0x7fff001fef7e = t197;
    *(uint8_t*)0x7fff001fef7d = t198;
    *(uint8_t*)0x7fff001fef7c = t199;
    *(uint8_t*)0x7fff001fef7b = t200;
    *(uint8_t*)0x7fff001fef7a = t201;
    *(uint8_t*)0x7fff001fef79 = t202;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t203;
    *(uint8_t*)0x7fff001fefbe = t204;
    *(uint8_t*)0x7fff001fefbd = t205;
    *(uint8_t*)0x7fff001fefbc = t206;
    *(uint8_t*)0x7fff001fefbb = t207;
    *(uint8_t*)0x7fff001fefba = t208;
    *(uint8_t*)0x7fff001fefb9 = t209;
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

    // 0x1803e4e25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800973ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800973fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e13898: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e138ca: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1d37aa927ea18d3;

    // 0x180e138cd: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180e138dd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1d37aa927ea18d4;

    // 0x180e138e3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x180e138fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1883eefd3feec3b0;

    // 0x180e13902: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2868;

    // 0x180e13910: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1883eefd3feec3af;

    // 0x180e13916: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180e13945: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t210;
    *(uint8_t*)0x7fff001fee06 = t211;
    *(uint8_t*)0x7fff001fee05 = t212;
    *(uint8_t*)0x7fff001fee04 = t213;
    *(uint8_t*)0x7fff001fee03 = t214;
    *(uint8_t*)0x7fff001fee02 = t215;
    *(uint8_t*)0x7fff001fee01 = t216;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180e139fd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3156;

    // 0x180e13a11: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3176;

    // 0x180e13a57: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x619af09ebd9bbb6b;

    // 0x180e13a77: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3285;

    // 0x180e13a87: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3313;

    // 0x180e13a92: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0x47;
    *(uint8_t*)0x7fff001feda5 = 0xda;
    *(uint8_t*)0x7fff001feda4 = 0xeb;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0xb7;
    *(uint8_t*)0x7fff001feda1 = 0xda;
    *(uint64_t*)0x7fff001feda0 = v3332;

    // 0x180e13a9e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t217;
    *(uint8_t*)0x7fff001fee16 = t218;
    *(uint8_t*)0x7fff001fee15 = t219;
    *(uint8_t*)0x7fff001fee14 = t220;
    *(uint8_t*)0x7fff001fee13 = t221;
    *(uint8_t*)0x7fff001fee12 = t222;
    *(uint8_t*)0x7fff001fee11 = t223;
    *(uint64_t*)0x7fff001fee10 = v3345;

    // 0x180e13aa7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t224;
    *(uint8_t*)0x7fff001fedfe = t225;
    *(uint8_t*)0x7fff001fedfd = t226;
    *(uint8_t*)0x7fff001fedfc = t227;
    *(uint8_t*)0x7fff001fedfb = t228;
    *(uint8_t*)0x7fff001fedfa = t229;
    *(uint8_t*)0x7fff001fedf9 = t230;
    *(uint64_t*)0x7fff001fedf8 = v3358;

    // 0x180e13ab0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t231;
    *(uint8_t*)0x7fff001fedee = t232;
    *(uint8_t*)0x7fff001feded = t233;
    *(uint8_t*)0x7fff001fedec = t234;
    *(uint8_t*)0x7fff001fedeb = t235;
    *(uint8_t*)0x7fff001fedea = t236;
    *(uint8_t*)0x7fff001fede9 = t237;
    *(uint64_t*)0x7fff001fede8 = v3371;

    // 0x180e13abc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x180e13ad3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t245;
    *(uint8_t*)0x7fff001fedbe = t246;
    *(uint8_t*)0x7fff001fedbd = t247;
    *(uint8_t*)0x7fff001fedbc = t248;
    *(uint8_t*)0x7fff001fedbb = t249;
    *(uint8_t*)0x7fff001fedba = t250;
    *(uint8_t*)0x7fff001fedb9 = t251;
    *(uint64_t*)0x7fff001fedb8 = v3399;

    // 0x180e13adf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t252;
    *(uint8_t*)0x7fff001fed2e = t253;
    *(uint8_t*)0x7fff001fed2d = t254;
    *(uint8_t*)0x7fff001fed2c = t255;
    *(uint8_t*)0x7fff001fed2b = t256;
    *(uint8_t*)0x7fff001fed2a = t257;
    *(uint8_t*)0x7fff001fed29 = t258;
    *(uint64_t*)0x7fff001fed28 = v3412;

    // 0x180e13af0: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001fed17 = 0xee;
    *(uint8_t*)0x7fff001fed16 = 0x83;
    *(uint8_t*)0x7fff001fed15 = 0x3c;
    *(uint8_t*)0x7fff001fed14 = 0x59;
    *(uint8_t*)0x7fff001fed13 = 0x1a;
    *(uint8_t*)0x7fff001fed12 = 0xe9;
    *(uint8_t*)0x7fff001fed11 = 0xd6;
    *(uint64_t*)0x7fff001fed10 = v3184;

    // 0x180e13afe: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x5d;
    *(uint8_t*)0x7fff001fede6 = 0xc3;
    *(uint8_t*)0x7fff001fede5 = 0xb8;
    *(uint8_t*)0x7fff001fede4 = 0xf1;
    *(uint8_t*)0x7fff001fede3 = 0xb7;
    *(uint8_t*)0x7fff001fede2 = 0x81;
    *(uint8_t*)0x7fff001fede1 = 0x6d;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180e13b25: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3397;

    // 0x180e13b60: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x180e13b91: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3630;

    // 0x180e13bb3: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3679;

    // 0x180e13bf2: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xea;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0x4a;
    *(uint8_t*)0x7fff001fed4c = 0x2a;
    *(uint8_t*)0x7fff001fed4b = 0xe2;
    *(uint8_t*)0x7fff001fed4a = 0xec;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v3759;

    // 0x180e13c5b: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3885;

    // 0x180e13c83: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180e13c91: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3785;

    // 0x180e13cca: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180e13d11: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa217fe87d72f0737;

    // 0x180e13d18: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180e13d43: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4153;

    // 0x180e13e29: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x180e13e34: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xef;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0xf3;
    *(uint8_t*)0x7fff001fed6b = 0xb;
    *(uint8_t*)0x7fff001fed6a = 0xfb;
    *(uint8_t*)0x7fff001fed69 = 0x7f;
    *(uint64_t*)0x7fff001fed68 = v4444;

    // 0x180e13e7d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xed;
    *(uint8_t*)0x7fff001fed76 = 0xb2;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0x34;
    *(uint8_t*)0x7fff001fed73 = 0xd5;
    *(uint8_t*)0x7fff001fed72 = 0x59;
    *(uint8_t*)0x7fff001fed71 = 0x85;
    *(uint64_t*)0x7fff001fed70 = v4531;

    // 0x180e13e91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4555;

    // 0x180e13ec4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x16;
    *(uint8_t*)0x7fff001fed66 = 0xdc;
    *(uint8_t*)0x7fff001fed65 = 0x96;
    *(uint8_t*)0x7fff001fed64 = 0xb2;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0xa4;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v4624;

    // 0x180e13f21: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180e13fb4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4895;

    // 0x180e13fe5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4951;

    // 0x180e14001: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4672;

    // 0x180e14039: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45e5b014be6b9111;

    // 0x180e140b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xfa;
    *(uint8_t*)0x7fff001fed8e = 0x42;
    *(uint8_t*)0x7fff001fed8d = 0x15;
    *(uint8_t*)0x7fff001fed8c = 0xcf;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v5235;

    // 0x180e14106: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t259;
    *(uint8_t*)0x7fff001fedf6 = t260;
    *(uint8_t*)0x7fff001fedf5 = t261;
    *(uint8_t*)0x7fff001fedf4 = t262;
    *(uint8_t*)0x7fff001fedf3 = t263;
    *(uint8_t*)0x7fff001fedf2 = t264;
    *(uint8_t*)0x7fff001fedf1 = t265;
    *(uint64_t*)0x7fff001fedf0 = v5338;

    // 0x180e1411c: mov eax, edx
    *(bytes<0>*)<sym> = t266;

    // 0x180e1412f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x180e14182: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5323;

    // 0x180e1418c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t267;
    *(uint8_t*)0x7fff001fedfe = t268;
    *(uint8_t*)0x7fff001fedfd = t269;
    *(uint8_t*)0x7fff001fedfc = t270;
    *(uint8_t*)0x7fff001fedfb = t271;
    *(uint8_t*)0x7fff001fedfa = t272;
    *(uint8_t*)0x7fff001fedf9 = t273;
    *(uint64_t*)0x7fff001fedf8 = v5537;

    // 0x180e1426c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t274;
    *(uint8_t*)0x7fff001fedde = t275;
    *(uint8_t*)0x7fff001feddd = t276;
    *(uint8_t*)0x7fff001feddc = t277;
    *(uint8_t*)0x7fff001feddb = t278;
    *(uint8_t*)0x7fff001fedda = t279;
    *(uint8_t*)0x7fff001fedd9 = t280;
    *(uint64_t*)0x7fff001fedd8 = v5844;

    // 0x180e14291: and ecx, eax
    *(bytes<0>*)<sym> = t281;

    // 0x180e14293: add ecx, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x180e14295: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t283;

    // 0x180e1429f: sub r10d, ecx
    *(bytes<0>*)<sym> = t284;

    // 0x180e142b0: and ecx, edx
    *(bytes<0>*)<sym> = t285;

    // 0x180e142bb: mov edi, edx
    *(bytes<0>*)<sym> = t286;

    // 0x180e142bd: and edi, r13d
    *(bytes<0>*)<sym> = t287;

    // 0x180e142c0: and eax, r13d
    *(bytes<0>*)<sym> = t288;

    // 0x180e142c3: and r10d, r13d
    *(bytes<0>*)<sym> = t289;

    // 0x180e142d4: lea r8d, [rdx + rsi]
    *(bytes<0>*)<sym> = t290;

    // 0x180e142d8: and esi, r13d
    *(bytes<0>*)<sym> = t291;

    // 0x180e142db: cmp edi, eax
    *(bytes<0>*)<sym> = t292;

    // 0x180e142e9: cmp r10d, eax
    *(bytes<0>*)<sym> = t293;

    // 0x180e142f0: add r8d, edi
    *(bytes<0>*)<sym> = t294;

    // 0x180e142f3: mov r12d, edi
    *(bytes<0>*)<sym> = t295;

    // 0x180e142f9: sub r8d, ecx
    *(bytes<0>*)<sym> = t296;

    // 0x180e142fc: sub r8d, r9d
    *(bytes<0>*)<sym> = t297;

    // 0x180e1431a: and edi, eax
    *(bytes<0>*)<sym> = t298;

    // 0x180e1431c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
    *(uint64_t*)0x7fff001fee20 = v6103;

    // 0x180e14320: and ebx, r13d
    *(bytes<0>*)<sym> = t306;

    // 0x180e14323: and r15d, r13d
    *(bytes<0>*)<sym> = t307;

    // 0x180e14331: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1c;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v6146;

    // 0x180e14335: add eax, r8d
    *(bytes<0>*)<sym> = t308;

    // 0x180e14338: and r8d, r13d
    *(bytes<0>*)<sym> = t309;

    // 0x180e1433e: cmp esi, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x180e14344: mov dword ptr [rbp - 0x30], r12d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = v6043;

    // 0x180e14348: add edx, r12d
    *(bytes<0>*)<sym> = t311;

    // 0x180e1434d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t312;

    // 0x180e14357: mov esi, edi
    *(bytes<0>*)<sym> = t313;

    // 0x180e14359: and esi, r12d
    *(bytes<0>*)<sym> = t314;

    // 0x180e1435c: or esi, r14d
    *(bytes<0>*)<sym> = t315;

    // 0x180e14362: cmp r15d, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x180e14369: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = t317;

    // 0x180e1436d: add ecx, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x180e14370: neg ecx
    *(bytes<0>*)<sym> = t319;

    // 0x180e14374: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t320;

    // 0x180e1438a: mov r10d, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x180e1438d: and r10d, r9d
    *(bytes<0>*)<sym> = t322;

    // 0x180e14390: or r10d, r12d
    *(bytes<0>*)<sym> = t323;

    // 0x180e14393: add eax, esi
    *(bytes<0>*)<sym> = t324;

    // 0x180e14398: and r15d, r13d
    *(bytes<0>*)<sym> = t325;

    // 0x180e1439b: sub eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t326;

    // 0x180e1439e: sub eax, r10d
    *(bytes<0>*)<sym> = t327;

    // 0x180e143a1: and r13d, eax
    *(bytes<0>*)<sym> = t328;

    // 0x180e143bd: xor eax, r9d
    *(bytes<0>*)<sym> = t329;

    // 0x180e143c8: and edx, r11d
    *(bytes<0>*)<sym> = t330;

    // 0x180e143cb: xor edx, eax
    *(bytes<0>*)<sym> = t331;

    // 0x180e143d0: cmp r8d, r15d
    *(bytes<0>*)<sym> = t332;

    // 0x180e143dd: add esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t333;

    // 0x180e143e0: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t334;

    // 0x180e143f1: cmp r13d, r15d
    *(bytes<0>*)<sym> = t335;

    // 0x180e14410: add r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t336;

    // 0x180e14414: neg r10d
    *(bytes<0>*)<sym> = t337;

    // 0x180e14417: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t338;

    // 0x180e1442b: movzx edx, sil
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x180e144e1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0x15;
    *(uint8_t*)0x7fff001fee44 = 0xcf;
    *(uint8_t*)0x7fff001fee43 = 0x43;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0xbb;
    *(uint64_t*)0x7fff001fee40 = v6798;

    // 0x180e144e9: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v6811;

    // 0x180e144f2: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t348;
    *(uint8_t*)0x7fff001fee7e = t349;
    *(uint8_t*)0x7fff001fee7d = t350;
    *(uint8_t*)0x7fff001fee7c = t351;
    *(uint8_t*)0x7fff001fee7b = t352;
    *(uint8_t*)0x7fff001fee7a = t353;
    *(uint8_t*)0x7fff001fee79 = t354;
    *(uint64_t*)0x7fff001fee78 = v6824;

    // 0x180e144fb: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t355;
    *(uint8_t*)0x7fff001feebe = t356;
    *(uint8_t*)0x7fff001feebd = t357;
    *(uint8_t*)0x7fff001feebc = t358;
    *(uint8_t*)0x7fff001feebb = t359;
    *(uint8_t*)0x7fff001feeba = t360;
    *(uint8_t*)0x7fff001feeb9 = t361;
    *(uint64_t*)0x7fff001feeb8 = v6837;

    // 0x180e14500: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t362;
    *(uint8_t*)0x7fff001feec6 = t363;
    *(uint8_t*)0x7fff001feec5 = t364;
    *(uint8_t*)0x7fff001feec4 = t365;
    *(uint8_t*)0x7fff001feec3 = t366;
    *(uint8_t*)0x7fff001feec2 = t367;
    *(uint8_t*)0x7fff001feec1 = t368;
    *(uint64_t*)0x7fff001feec0 = v6753;

    // 0x180e1452a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6908;

    // 0x180e1457b: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t369;
    *(uint8_t*)0x7fff001fefbe = t370;
    *(uint8_t*)0x7fff001fefbd = t371;
    *(uint8_t*)0x7fff001fefbc = t372;
    *(uint8_t*)0x7fff001fefbb = t373;
    *(uint8_t*)0x7fff001fefba = t374;
    *(uint8_t*)0x7fff001fefb9 = t375;
    *(uint64_t*)0x7fff001fefb8 = v6997;

    // 0x180e145fc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1d;
    *(uint8_t*)0x7fff001fefde = 0xb8;
    *(uint8_t*)0x7fff001fefdd = 0x5a;
    *(uint8_t*)0x7fff001fefdc = 0x57;
    *(uint8_t*)0x7fff001fefdb = 0x5;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v7124;

    // 0x180e14604: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0xc0;
    *(uint8_t*)0x7fff001fefe5 = 0x14;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v7054;

    // 0x1803cc816: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x1803cc81b;

    // 0x1803cc823: call qword ptr [rax + 0x48]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x1803cc826;

    // 0x17b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
