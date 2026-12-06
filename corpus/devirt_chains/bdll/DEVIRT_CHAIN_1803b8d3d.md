# Devirtualized pseudocode — chain bdll_1803b8d3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8d3d` |
| seed | `0xd9563b30fed33768` |
| insns_emulated | `5107` |
| expected_insns | `1292` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x49928cb77b97a294` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2387 |
| raw mem_writes | 6987 |
| stmts after lifting | 4550 |
| constant-only writes before fold | 2849 |
| constant-only writes after fold  | 2849 |
| byte-stores coalesced | 205 |
| stmts killed by DCE | 2058 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x49928cb77b978f6c
   rcx = 0xa5bfa7c889b14869
   rdx = 0x22fc0d41b74b3aa0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x49928cb77b97a296
```

## CSE common sub-expressions

```
    t1 = (v3554 - v2805)
    t2 = (v3588 + v3567)
    t3 = (v3595 - v2944)
    t4 = (v3603 - v3550)
    t5 = (v3619 + v3611)
    t6 = (v3637 + v3645)
    t7 = (v6681 + v6697)
    t8 = (v6699 - v6693)
    t9 = (v6725 + v6791)
   t10 = -(v7277)
   t11 = (v7299 - v7273)
   t12 = (v7263 - v7323)
   t13 = (v7331 - v7349)
   t14 = (v7339 + v7349)
   t15 = (v7361 + v7371)
   t16 = (v7432 ^ v7440)
   t17 = (v7442 - v6664)
   t18 = (v7525 - v7461)
   t19 = (v7527 - v7521)
   t20 = (v7551 + v7535)
   t21 = zext<?>(v7767)
   t22 = zext<?>(v7775)
   t23 = zext<?>(v7784)
   t24 = zext<?>(v7791)
   t25 = (v7800 >> 0x1b)
   t26 = zext<?>(v7820)
   t27 = zext<?>(v7873)
   t28 = zext<?>(v7881)
   t29 = (v7889 >> 0x1c)
   t30 = zext<?>(v7920)
   t31 = concat(0x0, (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, (((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v7963)
   t34 = zext<?>(v7974)
   t35 = zext<?>(v7982)
   t36 = zext<?>(v7991)
   t37 = zext<?>(v8000)
   t38 = (v7992 << 0x1c)
   t39 = (v7882 | v8008)
   t40 = (v8022 >> 0x37)
   t41 = zext<?>(v8051)
   t42 = (v8059 >> 0x38)
   t43 = concat(extract<63:8>(v7874), (((~(v8077) & ~(v8081)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v8085)
   t45 = concat(extract<63:8>(v8086), ((v8099 == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, (((((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)) | (((~(v8077) & ~(v8081)) == 1) ? 0x1 : 0x0)))
   t48 = concat(extract<63:8>(v7375), (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v8179)
   t50 = zext<?>(v8188)
   t51 = concat(extract<63:8>(v8164), ((v8202 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, ((((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, (((((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)) | (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, ((((((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)) | (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8051)))
   t55 = concat(0x0, (0x1d + extract<7:0>(v8061)))
   t56 = concat(0x0, ((0x1d + extract<7:0>(v8061)) + (((((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)) | (((~(v8077) & ~(v8081)) == 1) ? 0x1 : 0x0))))
   t57 = concat(0x0, (((0x1d + extract<7:0>(v8061)) + (((((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)) | (((~(v8077) & ~(v8081)) == 1) ? 0x1 : 0x0))) - ((((((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)) | (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8051))))
   t58 = (v8015 & v8252)
   t59 = zext<?>(v8262)
   t60 = (v8263 << 0x38)
   t61 = (v8254 | v8265)
   t62 = (v8292 ^ v7440)
   t63 = (v7440 - v8272)
   t64 = (v8338 + v8272)
   t65 = (v8344 + v8385)
   t66 = (v8397 - v8389)
   t67 = (v8422 - v8385)
   t68 = (v8440 - v8385)
   t69 = (v8470 + v8494)
   t70 = (v8478 - v8506)
   t71 = (v8486 + v8506)
   t72 = (v8518 + v8528)
   t73 = -(v8551)
   t74 = (v8565 + v8551)
   t75 = (v8588 - v8416)
   t76 = (v8590 - v8409)
   t77 = (v8606 + v8598)
   t78 = (v8649 + v8645)
   t79 = (v8819 - v8795)
   t80 = (v8855 + v8835)
   t81 = (v8882 * v8884)
   t82 = (v8886 + v8890)
   t83 = (v8925 * v8884)
   t84 = (v8323 + v8890)
   t85 = (v8927 + v8890)
   t86 = (v8947 + v2873)
   t87 = (v8931 - v8921)
   t88 = (v8939 - v8921)
   t89 = (v8949 - v8921)
   t90 = (v8921 + v2921)
   t91 = (v8965 - v8989)
   t92 = (v8973 - v8989)
   t93 = (v8981 + v8989)
   t94 = (v9001 - v9019)
   t95 = (v9009 + v9019)
   t96 = (v10275 - v9526)
   t97 = (v10309 + v10288)
   t98 = (v10316 - v9665)
   t99 = (v10324 - v10271)
  t100 = (v10340 + v10332)
  t101 = (v13402 + v13418)
  t102 = -(v13998)
  t103 = (v14020 - v13994)
  t104 = (v13984 - v14044)
  t105 = (v14153 ^ v14161)
  t106 = (v14163 - v13385)
  t107 = (v14246 - v14182)
  t108 = zext<?>(v14488)
  t109 = zext<?>(v14496)
  t110 = zext<?>(v14505)
  t111 = zext<?>(v14512)
  t112 = (v14521 >> 0x1b)
  t113 = zext<?>(v14541)
  t114 = zext<?>(v14594)
  t115 = zext<?>(v14602)
  t116 = (v14610 >> 0x1c)
  t117 = zext<?>(v14641)
  t118 = concat(0x0, (((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, (((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v14684)
  t121 = zext<?>(v14695)
  t122 = zext<?>(v14703)
  t123 = zext<?>(v14712)
  t124 = zext<?>(v14721)
  t125 = (v14713 << 0x1c)
  t126 = (v14603 | v14729)
  t127 = (v14743 >> 0x37)
  t128 = zext<?>(v14772)
  t129 = (v14780 >> 0x38)
  t130 = concat(extract<63:8>(v14595), (((~(v14798) & ~(v14802)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v14806)
  t132 = concat(extract<63:8>(v14807), ((v14820 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, ((((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0) & ((v14820 == 1) ? 0x1 : 0x0)))
  t134 = concat(0x0, (((((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0) & ((v14820 == 1) ? 0x1 : 0x0)) | (((~(v14798) & ~(v14802)) == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v14096), (((~(v14840) & ~(v14844)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v14900)
  t137 = zext<?>(v14909)
  t138 = concat(0x7fff001ff0, ((v14923 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0) & ((v14923 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, (((((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0) & ((v14923 == 1) ? 0x1 : 0x0)) | (((~(v14840) & ~(v14844)) == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, ((((((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0) & ((v14923 == 1) ? 0x1 : 0x0)) | (((~(v14840) & ~(v14844)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14772)))
  t142 = concat(0x0, (0x1d + extract<7:0>(v14782)))
  t143 = concat(0x0, ((0x1d + extract<7:0>(v14782)) + (((((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0) & ((v14820 == 1) ? 0x1 : 0x0)) | (((~(v14798) & ~(v14802)) == 1) ? 0x1 : 0x0))))
  t144 = concat(0x0, (((0x1d + extract<7:0>(v14782)) + (((((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0) & ((v14820 == 1) ? 0x1 : 0x0)) | (((~(v14798) & ~(v14802)) == 1) ? 0x1 : 0x0))) - ((((((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0) & ((v14923 == 1) ? 0x1 : 0x0)) | (((~(v14840) & ~(v14844)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14772))))
  t145 = (v14736 & v14973)
  t146 = zext<?>(v14983)
  t147 = (v14984 << 0x38)
  t148 = (v14975 | v14986)
  t149 = (v15013 ^ v14161)
  t150 = (v14161 - v14993)
  t151 = (v15065 + v15106)
  t152 = (v15118 - v15110)
  t153 = (v15143 - v15106)
  t154 = (v15161 - v15106)
  t155 = (v15191 + v15215)
  t156 = -(v15272)
  t157 = (v15309 - v15137)
  t158 = (v15311 - v15130)
  t159 = (v15327 + v15319)
  t160 = (v15370 + v15366)
  t161 = (v15603 * v15605)
  t162 = (v15607 + v15611)
  t163 = (v15646 * v15605)
  t164 = (v15044 + v15611)
  t165 = (v15648 + v15611)
  t166 = (v15668 + v9594)
  t167 = (v15652 - v15642)
  t168 = (v15660 - v15642)
  t169 = (v15670 - v15642)
  t170 = (v15642 + v9642)
  t171 = (v16401 * v16399)
  t172 = (v16407 >> 0x20)
  t173 = (v16416 >> 0x3c)
  t174 = (v16409 >> (zext<64>(extract<7:0>(v16418)) & 0x3f))
  t175 = (v16425 ^ v16403)
  t176 = (v16432 * v16399)
  t177 = (v16439 ^ v16241)
  t178 = (v16467 * v16443)
  t179 = (v16473 ^ v16241)
  t180 = (v16475 ^ v16469)
  t181 = (v16489 * v16443)
  t182 = (v16495 ^ v16491)
  t183 = (v16443 * v16397)
  t184 = (v16534 - v16530)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v3030)
  t270 = extract<55:48>(v3030)
  t271 = extract<47:40>(v3030)
  t272 = extract<39:32>(v3030)
  t273 = extract<31:24>(v3030)
  t274 = extract<23:16>(v3030)
  t275 = extract<15:8>(v3030)
  t276 = extract<63:56>(v3043)
  t277 = extract<55:48>(v3043)
  t278 = extract<47:40>(v3043)
  t279 = extract<39:32>(v3043)
  t280 = extract<31:24>(v3043)
  t281 = extract<23:16>(v3043)
  t282 = extract<15:8>(v3043)
  t283 = extract<63:56>(v3069)
  t284 = extract<55:48>(v3069)
  t285 = extract<47:40>(v3069)
  t286 = extract<39:32>(v3069)
  t287 = extract<31:24>(v3069)
  t288 = extract<23:16>(v3069)
  t289 = extract<15:8>(v3069)
  t290 = extract<63:56>(v3082)
  t291 = extract<55:48>(v3082)
  t292 = extract<47:40>(v3082)
  t293 = extract<39:32>(v3082)
  t294 = extract<31:24>(v3082)
  t295 = extract<23:16>(v3082)
  t296 = extract<15:8>(v3082)
  t297 = extract<63:56>(v3095)
  t298 = extract<55:48>(v3095)
  t299 = extract<47:40>(v3095)
  t300 = extract<39:32>(v3095)
  t301 = extract<31:24>(v3095)
  t302 = extract<23:16>(v3095)
  t303 = extract<15:8>(v3095)
  t304 = extract<63:56>(v3108)
  t305 = extract<55:48>(v3108)
  t306 = extract<47:40>(v3108)
  t307 = extract<39:32>(v3108)
  t308 = extract<31:24>(v3108)
  t309 = extract<23:16>(v3108)
  t310 = extract<15:8>(v3108)
  t311 = extract<63:56>(v3121)
  t312 = extract<55:48>(v3121)
  t313 = extract<47:40>(v3121)
  t314 = extract<39:32>(v3121)
  t315 = extract<31:24>(v3121)
  t316 = extract<23:16>(v3121)
  t317 = extract<15:8>(v3121)
  t318 = extract<63:56>(v3134)
  t319 = extract<55:48>(v3134)
  t320 = extract<47:40>(v3134)
  t321 = extract<39:32>(v3134)
  t322 = extract<31:24>(v3134)
  t323 = extract<23:16>(v3134)
  t324 = extract<15:8>(v3134)
  t325 = extract<63:56>(v3160)
  t326 = extract<55:48>(v3160)
  t327 = extract<47:40>(v3160)
  t328 = extract<39:32>(v3160)
  t329 = extract<31:24>(v3160)
  t330 = extract<23:16>(v3160)
  t331 = extract<15:8>(v3160)
  t332 = extract<63:56>(v3567)
  t333 = extract<55:48>(v3567)
  t334 = extract<47:40>(v3567)
  t335 = extract<39:32>(v3567)
  t336 = extract<31:24>(v3567)
  t337 = extract<23:16>(v3567)
  t338 = extract<15:8>(v3567)
  t339 = extract<63:56>(v6795)
  t340 = extract<55:48>(v6795)
  t341 = extract<47:40>(v6795)
  t342 = extract<39:32>(v6795)
  t343 = extract<31:24>(v6795)
  t344 = extract<23:16>(v6795)
  t345 = extract<15:8>(v6795)
  t346 = extract<63:56>(v7555)
  t347 = extract<55:48>(v7555)
  t348 = extract<47:40>(v7555)
  t349 = extract<39:32>(v7555)
  t350 = extract<31:24>(v7555)
  t351 = extract<23:16>(v7555)
  t352 = extract<15:8>(v7555)
  t353 = (0xce194fb & extract<31:0>(v7440))
  t354 = (v7767 + v7767)
  t355 = extract<31:0>((v7757 + v7440))
  t356 = (v7784 - v7775)
  t357 = (extract<31:0>(v7802) & 0xaee8b6e1)
  t358 = (v7784 & 0xfffffff)
  t359 = (v7791 & 0xfffffff)
  t360 = (0xd7745b70 + extract<31:0>(v7891))
  t361 = (0xce194fb - v7873)
  t362 = (v7881 - v7873)
  t363 = (v7920 + extract<31:0>(v7944))
  t364 = (v7963 & 0xfffffff)
  t365 = (v7963 - v7820)
  t366 = (v7982 - extract<31:0>(v7961))
  t367 = (0xfffffff & v7991)
  t368 = (extract<31:0>(v8024) & 0x3a)
  t369 = (0x7745b70 - v7974)
  t370 = (extract<31:0>(v7891) + extract<31:0>(v7944))
  t371 = (v8085 & 0xfffffff)
  t372 = (v8000 - v7974)
  t373 = extract<63:56>(v8140)
  t374 = extract<55:48>(v8140)
  t375 = extract<47:40>(v8140)
  t376 = extract<39:32>(v8140)
  t377 = extract<31:24>(v8140)
  t378 = extract<23:16>(v8140)
  t379 = extract<15:8>(v8140)
  t380 = extract<63:56>(v7375)
  t381 = extract<55:48>(v7375)
  t382 = extract<47:40>(v7375)
  t383 = extract<39:32>(v7375)
  t384 = extract<31:24>(v7375)
  t385 = extract<23:16>(v7375)
  t386 = extract<15:8>(v7375)
  t387 = extract<63:56>(v8164)
  t388 = extract<55:48>(v8164)
  t389 = extract<47:40>(v8164)
  t390 = extract<39:32>(v8164)
  t391 = extract<31:24>(v8164)
  t392 = extract<23:16>(v8164)
  t393 = extract<15:8>(v8164)
  t394 = (v7820 + extract<31:0>(v7961))
  t395 = -(v8179)
  t396 = (v8188 & 0xfffffff)
  t397 = (((0x1d + extract<7:0>(v8061)) + (((((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)) | (((~(v8077) & ~(v8081)) == 1) ? 0x1 : 0x0))) - ((((((~(v7955) & ~(v7959)) == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)) | (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8051)))
  t398 = zext<?>(v8261)
  t399 = extract<63:56>(v8354)
  t400 = extract<55:48>(v8354)
  t401 = extract<47:40>(v8354)
  t402 = extract<39:32>(v8354)
  t403 = extract<31:24>(v8354)
  t404 = extract<23:16>(v8354)
  t405 = extract<15:8>(v8354)
  t406 = extract<63:56>(v8532)
  t407 = extract<55:48>(v8532)
  t408 = extract<47:40>(v8532)
  t409 = extract<39:32>(v8532)
  t410 = extract<31:24>(v8532)
  t411 = extract<23:16>(v8532)
  t412 = extract<15:8>(v8532)
  t413 = extract<63:56>(v8569)
  t414 = extract<55:48>(v8569)
  t415 = extract<47:40>(v8569)
  t416 = extract<39:32>(v8569)
  t417 = extract<31:24>(v8569)
  t418 = extract<23:16>(v8569)
  t419 = extract<15:8>(v8569)
  t420 = extract<63:56>(v8657)
  t421 = extract<55:48>(v8657)
  t422 = extract<47:40>(v8657)
  t423 = extract<39:32>(v8657)
  t424 = extract<31:24>(v8657)
  t425 = extract<23:16>(v8657)
  t426 = extract<15:8>(v8657)
  t427 = extract<63:56>(v8863)
  t428 = extract<55:48>(v8863)
  t429 = extract<47:40>(v8863)
  t430 = extract<39:32>(v8863)
  t431 = extract<31:24>(v8863)
  t432 = extract<23:16>(v8863)
  t433 = extract<15:8>(v8863)
  t434 = extract<63:56>(v9045)
  t435 = extract<55:48>(v9045)
  t436 = extract<47:40>(v9045)
  t437 = extract<39:32>(v9045)
  t438 = extract<31:24>(v9045)
  t439 = extract<23:16>(v9045)
  t440 = extract<15:8>(v9045)
  t441 = extract<63:56>(v9099)
  t442 = extract<55:48>(v9099)
  t443 = extract<47:40>(v9099)
  t444 = extract<39:32>(v9099)
  t445 = extract<31:24>(v9099)
  t446 = extract<23:16>(v9099)
  t447 = extract<15:8>(v9099)
  t448 = extract<63:56>(v9486)
  t449 = extract<55:48>(v9486)
  t450 = extract<47:40>(v9486)
  t451 = extract<39:32>(v9486)
  t452 = extract<31:24>(v9486)
  t453 = extract<23:16>(v9486)
  t454 = extract<15:8>(v9486)
  t455 = extract<63:56>(v9751)
  t456 = extract<55:48>(v9751)
  t457 = extract<47:40>(v9751)
  t458 = extract<39:32>(v9751)
  t459 = extract<31:24>(v9751)
  t460 = extract<23:16>(v9751)
  t461 = extract<15:8>(v9751)
  t462 = extract<63:56>(v9764)
  t463 = extract<55:48>(v9764)
  t464 = extract<47:40>(v9764)
  t465 = extract<39:32>(v9764)
  t466 = extract<31:24>(v9764)
  t467 = extract<23:16>(v9764)
  t468 = extract<15:8>(v9764)
  t469 = extract<63:56>(v9790)
  t470 = extract<55:48>(v9790)
  t471 = extract<47:40>(v9790)
  t472 = extract<39:32>(v9790)
  t473 = extract<31:24>(v9790)
  t474 = extract<23:16>(v9790)
  t475 = extract<15:8>(v9790)
  t476 = extract<63:56>(v9803)
  t477 = extract<55:48>(v9803)
  t478 = extract<47:40>(v9803)
  t479 = extract<39:32>(v9803)
  t480 = extract<31:24>(v9803)
  t481 = extract<23:16>(v9803)
  t482 = extract<15:8>(v9803)
  t483 = extract<63:56>(v9816)
  t484 = extract<55:48>(v9816)
  t485 = extract<47:40>(v9816)
  t486 = extract<39:32>(v9816)
  t487 = extract<31:24>(v9816)
  t488 = extract<23:16>(v9816)
  t489 = extract<15:8>(v9816)
  t490 = extract<63:56>(v9829)
  t491 = extract<55:48>(v9829)
  t492 = extract<47:40>(v9829)
  t493 = extract<39:32>(v9829)
  t494 = extract<31:24>(v9829)
  t495 = extract<23:16>(v9829)
  t496 = extract<15:8>(v9829)
  t497 = extract<63:56>(v9842)
  t498 = extract<55:48>(v9842)
  t499 = extract<47:40>(v9842)
  t500 = extract<39:32>(v9842)
  t501 = extract<31:24>(v9842)
  t502 = extract<23:16>(v9842)
  t503 = extract<15:8>(v9842)
  t504 = extract<63:56>(v9855)
  t505 = extract<55:48>(v9855)
  t506 = extract<47:40>(v9855)
  t507 = extract<39:32>(v9855)
  t508 = extract<31:24>(v9855)
  t509 = extract<23:16>(v9855)
  t510 = extract<15:8>(v9855)
  t511 = extract<63:56>(v9881)
  t512 = extract<55:48>(v9881)
  t513 = extract<47:40>(v9881)
  t514 = extract<39:32>(v9881)
  t515 = extract<31:24>(v9881)
  t516 = extract<23:16>(v9881)
  t517 = extract<15:8>(v9881)
  t518 = extract<63:56>(v10288)
  t519 = extract<55:48>(v10288)
  t520 = extract<47:40>(v10288)
  t521 = extract<39:32>(v10288)
  t522 = extract<31:24>(v10288)
  t523 = extract<23:16>(v10288)
  t524 = extract<15:8>(v10288)
  t525 = (0xce194fb & extract<31:0>(v14161))
  t526 = (v14488 + v14488)
  t527 = extract<31:0>((v14478 + v14161))
  t528 = (v14505 - v14496)
  t529 = (extract<31:0>(v14523) & 0xaee8b6e1)
  t530 = (v14505 & 0xfffffff)
  t531 = (v14512 & 0xfffffff)
  t532 = (0xd7745b70 + extract<31:0>(v14612))
  t533 = (0xce194fb - v14594)
  t534 = (v14602 - v14594)
  t535 = (v14641 + extract<31:0>(v14665))
  t536 = (v14684 & 0xfffffff)
  t537 = (v14684 - v14541)
  t538 = (v14703 - extract<31:0>(v14682))
  t539 = (0xfffffff & v14712)
  t540 = (extract<31:0>(v14745) & 0x3a)
  t541 = (0x7745b70 - v14695)
  t542 = (extract<31:0>(v14612) + extract<31:0>(v14665))
  t543 = (v14806 & 0xfffffff)
  t544 = (v14721 - v14695)
  t545 = extract<63:56>(v14096)
  t546 = extract<55:48>(v14096)
  t547 = extract<47:40>(v14096)
  t548 = extract<39:32>(v14096)
  t549 = extract<31:24>(v14096)
  t550 = extract<23:16>(v14096)
  t551 = extract<15:8>(v14096)
  t552 = (v14541 + extract<31:0>(v14682))
  t553 = -(v14900)
  t554 = (v14909 & 0xfffffff)
  t555 = (((0x1d + extract<7:0>(v14782)) + (((((~(v14659) & ~(v14663)) == 1) ? 0x1 : 0x0) & ((v14820 == 1) ? 0x1 : 0x0)) | (((~(v14798) & ~(v14802)) == 1) ? 0x1 : 0x0))) - ((((((~(v14676) & ~(v14680)) == 1) ? 0x1 : 0x0) & ((v14923 == 1) ? 0x1 : 0x0)) | (((~(v14840) & ~(v14844)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14772)))
  t556 = zext<?>(v14982)
  t557 = extract<63:56>(v15075)
  t558 = extract<55:48>(v15075)
  t559 = extract<47:40>(v15075)
  t560 = extract<39:32>(v15075)
  t561 = extract<31:24>(v15075)
  t562 = extract<23:16>(v15075)
  t563 = extract<15:8>(v15075)
  t564 = extract<63:56>(v15253)
  t565 = extract<55:48>(v15253)
  t566 = extract<47:40>(v15253)
  t567 = extract<39:32>(v15253)
  t568 = extract<31:24>(v15253)
  t569 = extract<23:16>(v15253)
  t570 = extract<15:8>(v15253)
  t571 = extract<63:56>(v15290)
  t572 = extract<55:48>(v15290)
  t573 = extract<47:40>(v15290)
  t574 = extract<39:32>(v15290)
  t575 = extract<31:24>(v15290)
  t576 = extract<23:16>(v15290)
  t577 = extract<15:8>(v15290)
  t578 = extract<63:56>(v15378)
  t579 = extract<55:48>(v15378)
  t580 = extract<47:40>(v15378)
  t581 = extract<39:32>(v15378)
  t582 = extract<31:24>(v15378)
  t583 = extract<23:16>(v15378)
  t584 = extract<15:8>(v15378)
  t585 = extract<63:56>(v15766)
  t586 = extract<55:48>(v15766)
  t587 = extract<47:40>(v15766)
  t588 = extract<39:32>(v15766)
  t589 = extract<31:24>(v15766)
  t590 = extract<23:16>(v15766)
  t591 = extract<15:8>(v15766)
  t592 = extract<63:56>(v15820)
  t593 = extract<55:48>(v15820)
  t594 = extract<47:40>(v15820)
  t595 = extract<39:32>(v15820)
  t596 = extract<31:24>(v15820)
  t597 = extract<23:16>(v15820)
  t598 = extract<15:8>(v15820)
  t599 = extract<63:56>(v16247)
  t600 = extract<55:48>(v16247)
  t601 = extract<47:40>(v16247)
  t602 = extract<39:32>(v16247)
  t603 = extract<31:24>(v16247)
  t604 = extract<23:16>(v16247)
  t605 = extract<15:8>(v16247)
  t606 = extract<63:56>(v16251)
  t607 = extract<55:48>(v16251)
  t608 = extract<47:40>(v16251)
  t609 = extract<39:32>(v16251)
  t610 = extract<31:24>(v16251)
  t611 = extract<23:16>(v16251)
  t612 = extract<15:8>(v16251)
  t613 = extract<63:56>(v16271)
  t614 = extract<55:48>(v16271)
  t615 = extract<47:40>(v16271)
  t616 = extract<39:32>(v16271)
  t617 = extract<31:24>(v16271)
  t618 = extract<23:16>(v16271)
  t619 = extract<15:8>(v16271)
  t620 = extract<63:56>(v16267)
  t621 = extract<55:48>(v16267)
  t622 = extract<47:40>(v16267)
  t623 = extract<39:32>(v16267)
  t624 = extract<31:24>(v16267)
  t625 = extract<23:16>(v16267)
  t626 = extract<15:8>(v16267)
  t627 = extract<63:56>(v16259)
  t628 = extract<55:48>(v16259)
  t629 = extract<47:40>(v16259)
  t630 = extract<39:32>(v16259)
  t631 = extract<31:24>(v16259)
  t632 = extract<23:16>(v16259)
  t633 = extract<15:8>(v16259)
  t634 = extract<7:0>(v16536)
  t635 = (0x2 * extract<7:0>(v16536))
  t636 = (0x3 * extract<7:0>(v16536))
  t637 = (0x4 * extract<7:0>(v16536))
  t638 = (0x5 * extract<7:0>(v16536))
  t639 = (0x6 * extract<7:0>(v16536))
  t640 = (0x7 * extract<7:0>(v16536))
  t641 = (0x8 * extract<7:0>(v16536))
  t642 = (0x9 * extract<7:0>(v16536))
  t643 = (0xa * extract<7:0>(v16536))
  t644 = (0xb * extract<7:0>(v16536))
  t645 = (0xc * extract<7:0>(v16536))
  t646 = (0xd * extract<7:0>(v16536))
  t647 = (0xe * extract<7:0>(v16536))
  t648 = (0xf * extract<7:0>(v16536))
  t649 = (0x10 * extract<7:0>(v16536))
  t650 = (0x11 * extract<7:0>(v16536))
  t651 = (0x12 * extract<7:0>(v16536))
  t652 = (0x13 * extract<7:0>(v16536))
  t653 = (0x14 * extract<7:0>(v16536))
  t654 = (0x15 * extract<7:0>(v16536))
  t655 = (0x16 * extract<7:0>(v16536))
  t656 = (0x17 * extract<7:0>(v16536))
  t657 = (0x18 * extract<7:0>(v16536))
  t658 = (0x19 * extract<7:0>(v16536))
  t659 = (0x1a * extract<7:0>(v16536))
  t660 = (0x1b * extract<7:0>(v16536))
  t661 = (0x1c * extract<7:0>(v16536))
  t662 = (0x1d * extract<7:0>(v16536))
  t663 = (0x1e * extract<7:0>(v16536))
  t664 = (0x1f * extract<7:0>(v16536))
  t665 = (0x20 * extract<7:0>(v16536))
  t666 = (0x21 * extract<7:0>(v16536))
  t667 = (0x22 * extract<7:0>(v16536))
  t668 = (0x23 * extract<7:0>(v16536))
  t669 = (0x24 * extract<7:0>(v16536))
  t670 = (0x25 * extract<7:0>(v16536))
  t671 = (0x26 * extract<7:0>(v16536))
  t672 = (0x27 * extract<7:0>(v16536))
  t673 = (0x28 * extract<7:0>(v16536))
  t674 = (0x29 * extract<7:0>(v16536))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181006eea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811899f6: mov rbp, rsp
    rbp = v2770;

    // 0x181189a00: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181189a0b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x181189a13: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x181189a51: mov rsi, rdx
    rsi = v2807;

    // 0x181189a58: mov r8, rdi
    r8 = v2867;

    // 0x181189a89: mov rdi, rdx
    rdi = v2921;

    // 0x181189aa0: mov rbx, rsi
    rbx = v2865;

    // 0x181189acf: imul rax, r8
    rax = v3005;

    // 0x181189ad3: mov r15, r8
    r15 = v2869;

    // 0x181189ada: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181189ae3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181189aec: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181189af8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181189b04: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181189b13: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181189b22: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181189b31: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181189b40: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181189b5e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181189b6d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181189b8a: mov r8, r11
    r8 = v3186;

    // 0x181189b8d: xor r8, rdi
    r8 = v3188;

    // 0x181189b94: mov rcx, r8
    rcx = v3199;

    // 0x181189b9b: mov rax, r8
    rax = v3199;

    // 0x181189bb2: mov r9, r11
    r9 = v3186;

    // 0x181189bb5: xor r9, r8
    r9 = v3235;

    // 0x181189bbc: mov rcx, r9
    rcx = v3246;

    // 0x181189bc3: mov r13, r9
    r13 = v3246;

    // 0x181189bfe: mov r8, r11
    r8 = v3186;

    // 0x181189c01: xor r8, rax
    r8 = v3326;

    // 0x181189c08: mov rcx, r8
    rcx = v3337;

    // 0x181189c0f: mov r9, r8
    r9 = v3337;

    // 0x181189c16: shr r9, cl
    r9 = v3352;

    // 0x181189c42: or rcx, rdi
    rcx = v3306;

    // 0x181189c52: mov r8, r11
    r8 = v3186;

    // 0x181189c55: xor r8, rdi
    r8 = v3440;

    // 0x181189c5c: mov rcx, r8
    rcx = v3451;

    // 0x181189c63: mov r9, r8
    r9 = v3451;

    // 0x181189c9f: imul rsi, rcx
    rsi = v2995;

    // 0x181189ca3: mov rcx, r10
    rcx = v3134;

    // 0x181189cad: sub rcx, r14
    rcx = t1;

    // 0x181189cc4: add rax, rcx
    rax = t2;

    // 0x181189cc7: sub rax, rdx
    rax = t3;

    // 0x181189cca: sub rax, rsi
    rax = t4;

    // 0x181189cd7: add rcx, rax
    rcx = t5;

    // 0x181189ce0: imul rcx, r15
    rcx = v3621;

    // 0x181189ce4: add rdx, rcx
    rdx = t6;

    // 0x181189d1a: mov rax, r11
    rax = v3186;

    // 0x181189d24: mov rsi, rax
    rsi = v3705;

    // 0x181189d35: mov r13, rsi
    r13 = v3714;

    // 0x181189d3a: mov rsi, rdx
    rsi = v3744;

    // 0x181189d44: mov r10, r11
    r10 = v3186;

    // 0x181189d8b: mov rax, rdi
    rax = v3659;

    // 0x181189d92: mov rcx, rdi
    rcx = v3659;

    // 0x181189d9d: mov r8, rdi
    r8 = v3659;

    // 0x181189de7: mov r10, r13
    r10 = v3742;

    // 0x181189e22: mov r12, qword ptr [rbp - 0x20]
    r12 = v3905;

    // 0x181189e5c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3186;

    // 0x181189e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v3659;

    // 0x181189eee: or rdx, rsi
    rdx = v4468;

    // 0x181189f06: or rdx, rcx
    rdx = v4484;

    // 0x181189f13: mov r8, rdx
    r8 = v4500;

    // 0x181189f16: xor r8, rdi
    r8 = v4507;

    // 0x181189f1d: mov rcx, r8
    rcx = v4518;

    // 0x181189f24: mov rsi, r8
    rsi = v4518;

    // 0x181189f38: mov r11, rdx
    r11 = v4500;

    // 0x181189f3b: xor r11, r10
    r11 = v4547;

    // 0x181189f42: mov rcx, r11
    rcx = v4558;

    // 0x181189f49: mov rbx, r11
    rbx = v4558;

    // 0x181189f7b: mov r10, rdx
    r10 = v4500;

    // 0x181189f7e: xor r10, r8
    r10 = v4625;

    // 0x181189f85: mov rcx, r10
    rcx = v4636;

    // 0x181189f8c: mov r11, r10
    r11 = v4636;

    // 0x181189fba: xor rdx, rdi
    rdx = v4699;

    // 0x181189fc1: mov rcx, rdx
    rcx = v4708;

    // 0x181189fc8: mov r10, rdx
    r10 = v4708;

    // 0x18118a001: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3532;

    // 0x18118a017: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3186;

    // 0x18118a01b: xor rsi, rax
    rsi = v4822;

    // 0x18118a022: mov rcx, rsi
    rcx = v4833;

    // 0x18118a029: mov rdi, rsi
    rdi = v4833;

    // 0x18118a055: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3147;

    // 0x18118a05c: mov rdi, r13
    rdi = v4892;

    // 0x18118a066: mov rcx, rdi
    rcx = v4903;

    // 0x18118a06d: mov r9, rdi
    r9 = v4903;

    // 0x18118a081: mov r10, r13
    r10 = v4892;

    // 0x18118a08b: mov rcx, r10
    rcx = v4943;

    // 0x18118a092: mov r11, r10
    r11 = v4943;

    // 0x18118a0c4: mov rdi, r13
    rdi = v4892;

    // 0x18118a0ce: mov rcx, rdi
    rcx = v5021;

    // 0x18118a0d5: mov r10, rdi
    r10 = v5021;

    // 0x18118a0f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v3659;

    // 0x18118a0fa: mov rsi, r12
    rsi = v5077;

    // 0x18118a0fd: mov r15, qword ptr [rbp - 0x28]
    r15 = v3855;

    // 0x18118a107: mov r14, qword ptr [rbp - 0x18]
    r14 = v2869;

    // 0x18118a10b: imul rsi, r14
    rsi = v5091;

    // 0x18118a10f: imul rax, rbx
    rax = v4882;

    // 0x18118a126: mov r10, r13
    r10 = v4892;

    // 0x18118a130: mov rcx, r10
    rcx = v5136;

    // 0x18118a137: mov r11, r10
    r11 = v5136;

    // 0x18118a163: mov r11, r8
    r11 = v5202;

    // 0x18118a170: mov r10, r13
    r10 = v4892;

    // 0x18118a17a: mov rcx, r10
    rcx = v5217;

    // 0x18118a181: mov rbx, r10
    rbx = v5217;

    // 0x18118a188: shr rbx, cl
    rbx = v5232;

    // 0x18118a1a7: mov rcx, rbx
    rcx = v5277;

    // 0x18118a1be: add r15, rax
    r15 = v5105;

    // 0x18118a1d7: imul rax, rcx
    rax = v5338;

    // 0x18118a1db: mov r11, rcx
    r11 = v5346;

    // 0x18118a1e2: mov rcx, r12
    rcx = v5077;

    // 0x18118a1f5: mov rdi, rsi
    rdi = v5246;

    // 0x18118a1fc: sub rsi, r12
    rsi = v5246;

    // 0x18118a1ff: mov r9, rdi
    r9 = v5384;

    // 0x18118a20d: mov rdi, r12
    rdi = v5077;

    // 0x18118a210: mov r13, r12
    r13 = v5077;

    // 0x18118a230: or rdx, rsi
    rdx = v5436;

    // 0x18118a23d: mov r8, rdx
    r8 = v5492;

    // 0x18118a240: xor r8, rsi
    r8 = v5499;

    // 0x18118a247: mov rcx, r8
    rcx = v5510;

    // 0x18118a24e: mov rdi, r8
    rdi = v5510;

    // 0x18118a255: shr rdi, cl
    rdi = v5525;

    // 0x18118a269: mov r9, rdx
    r9 = v5492;

    // 0x18118a26c: xor r9, r8
    r9 = v5550;

    // 0x18118a273: mov rcx, r9
    rcx = v5561;

    // 0x18118a27a: mov rsi, r9
    rsi = v5561;

    // 0x18118a298: mov r9, rdx
    r9 = v5492;

    // 0x18118a29b: xor r9, r8
    r9 = v5608;

    // 0x18118a2a2: mov rcx, r9
    rcx = v5619;

    // 0x18118a2a9: mov r10, r9
    r10 = v5619;

    // 0x18118a2d7: or rdi, rcx
    rdi = v5650;

    // 0x18118a2e7: mov r8, rdx
    r8 = v5492;

    // 0x18118a2ea: xor r8, rdi
    r8 = v5693;

    // 0x18118a2f1: mov rcx, r8
    rcx = v5704;

    // 0x18118a2f8: mov r9, r8
    r9 = v5704;

    // 0x18118a336: xor rdx, rdi
    rdx = v5781;

    // 0x18118a33d: mov rcx, rdx
    rcx = v5790;

    // 0x18118a344: mov r8, rdx
    r8 = v5790;

    // 0x18118a35f: mov rcx, r8
    rcx = v5830;

    // 0x18118a37f: mov rdi, r13
    rdi = v5427;

    // 0x18118a382: xor rdi, rsi
    rdi = v5876;

    // 0x18118a389: mov rcx, rdi
    rcx = v5887;

    // 0x18118a390: mov r10, rdi
    r10 = v5887;

    // 0x18118a3a7: mov r9, r13
    r9 = v5427;

    // 0x18118a3aa: xor r9, r8
    r9 = v5923;

    // 0x18118a3b1: mov rcx, r9
    rcx = v5934;

    // 0x18118a3b8: mov rdi, r9
    rdi = v5934;

    // 0x18118a3da: mov r8, r13
    r8 = v5427;

    // 0x18118a3dd: xor r8, rsi
    r8 = v5985;

    // 0x18118a3e4: mov rcx, r8
    rcx = v5996;

    // 0x18118a3eb: mov r9, r8
    r9 = v5996;

    // 0x18118a3f2: shr r9, cl
    r9 = v6011;

    // 0x18118a419: imul rdx, r12
    rdx = v5868;

    // 0x18118a437: mov rdi, r13
    rdi = v5427;

    // 0x18118a43a: xor rdi, rsi
    rdi = v6092;

    // 0x18118a441: mov rcx, rdi
    rcx = v6103;

    // 0x18118a448: mov r8, rdi
    r8 = v6103;

    // 0x18118a477: mov r9, rsi
    r9 = v6166;

    // 0x18118a484: mov rdi, r13
    rdi = v5427;

    // 0x18118a487: xor rdi, rsi
    rdi = v6175;

    // 0x18118a48e: mov rcx, rdi
    rcx = v6186;

    // 0x18118a495: mov r8, rdi
    r8 = v6186;

    // 0x18118a4d0: mov r10, r9
    r10 = v6173;

    // 0x18118a4e7: add r15, rcx
    r15 = v6310;

    // 0x18118a4f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3186;

    // 0x18118a4fc: mov rsi, rdi
    rsi = v6339;

    // 0x18118a4ff: xor rsi, rax
    rsi = v6337;

    // 0x18118a506: mov rcx, rsi
    rcx = v6350;

    // 0x18118a50d: mov rdx, rsi
    rdx = v6350;

    // 0x18118a524: xor rdi, rsi
    rdi = v6386;

    // 0x18118a52b: mov rcx, rdi
    rcx = v6395;

    // 0x18118a532: mov r8, rdi
    r8 = v6395;

    // 0x18118a57b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2805;

    // 0x18118a589: mov rsi, r13
    rsi = v6485;

    // 0x18118a590: mov r9, rcx
    r9 = v6457;

    // 0x18118a5b9: mov r9, r13
    r9 = v6485;

    // 0x18118a5f4: or r15, rcx
    r15 = v6657;

    // 0x18118a60b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3532;

    // 0x18118a60f: imul rdx, r13
    rdx = v6689;

    // 0x18118a613: mov r14, qword ptr [rbp - 0x58]
    r14 = v3030;

    // 0x18118a617: add rcx, r14
    rcx = t7;

    // 0x18118a61a: sub rcx, rdx
    rcx = t8;

    // 0x18118a62d: or r12, r10
    r12 = v5774;

    // 0x18118a634: or r12, r11
    r12 = v6733;

    // 0x18118a63e: mov rax, r12
    rax = v6751;

    // 0x18118a641: mov r12, qword ptr [rbp - 0x28]
    r12 = v5248;

    // 0x18118a645: or rax, r12
    rax = v6769;

    // 0x18118a64f: imul rcx, rax
    rcx = v6707;

    // 0x18118a653: add rsi, rcx
    rsi = t9;

    // 0x18118a662: mov r11, qword ptr [rbp - 0x30]
    r11 = v5246;

    // 0x18118a694: mov r9, rdi
    r9 = v6905;

    // 0x18118a69b: or rax, r9
    rax = v6915;

    // 0x18118a6d8: or rax, rcx
    rax = v7001;

    // 0x18118a6db: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3186;

    // 0x18118a70f: mov r9, rsi
    r9 = v7113;

    // 0x18118a716: or rbx, r9
    rbx = v7123;

    // 0x18118a719: mov r9, qword ptr [rbp - 0x100]
    r9 = v3742;

    // 0x18118a74e: or rbx, rcx
    rbx = v7216;

    // 0x18118a751: sub rbx, rax
    rbx = v7230;

    // 0x18118a754: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4796;

    // 0x18118a758: mov rcx, rsi
    rcx = v7245;

    // 0x18118a75f: add rax, rcx
    rax = v7249;

    // 0x18118a762: mov r9, qword ptr [rbp - 0x60]
    r9 = v3043;

    // 0x18118a766: sub r9, rax
    r9 = v7261;

    // 0x18118a769: mov rdx, r9
    rdx = v7263;

    // 0x18118a76c: imul rdx, r13
    rdx = v7271;

    // 0x18118a770: add rcx, rdx
    rcx = v7273;

    // 0x18118a773: sub rbx, rcx
    rbx = t10;

    // 0x18118a77a: mov rcx, r14
    rcx = v6697;

    // 0x18118a77d: sub rcx, rax
    rcx = v7297;

    // 0x18118a780: sub rcx, rdx
    rcx = t11;

    // 0x18118a783: sub rcx, rbx
    rcx = v7307;

    // 0x18118a786: add rbx, rdx
    rbx = v7273;

    // 0x18118a789: sub r9, rbx
    r9 = t12;

    // 0x18118a78c: add rbx, rax
    rbx = v7323;

    // 0x18118a78f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5346;

    // 0x18118a793: imul rcx, rdx
    rcx = v7315;

    // 0x18118a797: sub r9, rcx
    r9 = t13;

    // 0x18118a79a: add rbx, rcx
    rbx = t14;

    // 0x18118a79d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6733;

    // 0x18118a7a1: imul r9, rdi
    r9 = v7353;

    // 0x18118a7a5: add rbx, r9
    rbx = t15;

    // 0x18118a7a8: mov rax, qword ptr [rbp - 0xb8]
    rax = v3411;

    // 0x18118a7af: or rax, r12
    rax = v6771;

    // 0x18118a7b2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3313;

    // 0x18118a7b9: or rcx, qword ptr [rbp - 0xb0]
    rcx = v3515;

    // 0x18118a7c0: or rcx, rax
    rcx = v7385;

    // 0x18118a7c3: mov r9, rcx
    r9 = v7401;

    // 0x18118a7e5: mov r13, qword ptr [rbp - 0x88]
    r13 = v3160;

    // 0x18118a7ec: xor rax, r13
    rax = t16;

    // 0x18118a7ef: sub rax, r15
    rax = t17;

    // 0x18118a7f6: add rax, r15
    rax = v6664;

    // 0x18118a80e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5407;

    // 0x18118a820: add rcx, r9
    rcx = v7505;

    // 0x18118a823: imul rcx, rdx
    rcx = v7513;

    // 0x18118a827: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3069;

    // 0x18118a82e: sub rdx, rax
    rdx = t18;

    // 0x18118a834: sub rdx, rcx
    rdx = t19;

    // 0x18118a837: imul rdx, rdi
    rdx = v7543;

    // 0x18118a83b: add rdx, rax
    rdx = t20;

    // 0x18118a845: mov r15, qword ptr [rbp - 0x78]
    r15 = v4250;

    // 0x18118a85e: mov r9, qword ptr [rbp - 0x50]
    r9 = v4324;

    // 0x18118a866: mov rdx, rcx
    rdx = v7612;

    // 0x18118a86d: or r15, rdx
    r15 = v7586;

    // 0x18118a88b: or r15, rax
    r15 = v7665;

    // 0x18118a88e: mov r11, r15
    r11 = v7672;

    // 0x18118a895: mov rax, r9
    rax = v7610;

    // 0x18118a89c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4269;

    // 0x18118a8a0: or rcx, rax
    rcx = v7694;

    // 0x18118a8ae: or rcx, rax
    rcx = v7712;

    // 0x18118a8b1: mov rdi, rcx
    rdi = v7726;

    // 0x18118a8d4: and eax, r13d
    rax = t21;

    // 0x18118a8d7: add eax, eax
    rax = t22;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    r15 = t23;

    // 0x18118a8dd: mov r8, rcx
    r8 = v7757;

    // 0x18118a8e0: mov ecx, r15d
    rcx = t23;

    // 0x18118a8e3: sub r15d, eax
    r15 = t24;

    // 0x18118a8e6: mov rdx, r13
    rdx = v7440;

    // 0x18118a8e9: shr rdx, 0x1b
    rdx = t25;

    // 0x18118a8ed: mov r10, r8
    r10 = v7787;

    // 0x18118a8f0: mov rax, r8
    rax = v7787;

    // 0x18118a8f7: and edx, eax
    rdx = t26;

    // 0x18118a900: imul rsi, rdi
    rsi = v7828;

    // 0x18118a914: and ecx, r8d
    rcx = t27;

    // 0x18118a917: and r15d, r8d
    r15 = t28;

    // 0x18118a91a: mov rsi, r13
    rsi = v7440;

    // 0x18118a91d: shr rsi, 0x1c
    rsi = t29;

    // 0x18118a921: mov r9, r10
    r9 = v7809;

    // 0x18118a924: mov r11, r10
    r11 = v7809;

    // 0x18118a937: add r9d, esi
    r9 = t30;

    // 0x18118a93f: seta r8b
    r8 = t31;

    // 0x18118a948: seta al
    rax = t32;

    // 0x18118a94b: add r9d, r8d
    r9 = t33;

    // 0x18118a94e: mov r10d, r9d
    r10 = t33;

    // 0x18118a951: and r10d, r12d
    r10 = t34;

    // 0x18118a954: sub r9d, edx
    r9 = t35;

    // 0x18118a957: sub r9d, eax
    r9 = t36;

    // 0x18118a95a: and r12d, r9d
    r12 = t37;

    // 0x18118a95d: shl r9, 0x1c
    r9 = t38;

    // 0x18118a961: or r15, r9
    r15 = t39;

    // 0x18118a964: mov rdi, r13
    rdi = v7440;

    // 0x18118a967: shr rdi, 0x37
    rdi = t40;

    // 0x18118a96f: mov r9, r11
    r9 = v7900;

    // 0x18118a976: and edi, r9d
    rdi = t41;

    // 0x18118a979: mov r9, r13
    r9 = v7440;

    // 0x18118a97c: shr r9, 0x38
    r9 = t42;

    // 0x18118a987: seta cl
    rcx = t43;

    // 0x18118a98a: add esi, r8d
    rsi = t44;

    // 0x18118a993: sete sil
    rsi = t45;

    // 0x18118a997: and r8b, sil
    r8 = t46;

    // 0x18118a99a: or r8b, cl
    r8 = t47;

    // 0x18118a9a0: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x18118a9a7: mov rsi, qword ptr [rbp - 8]
    rsi = v6318;

    // 0x18118a9af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6795;

    // 0x18118a9c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7555;

    // 0x18118a9cc: seta bl
    rbx = t48;

    // 0x18118a9cf: add edx, eax
    rdx = t49;

    // 0x18118a9d1: neg edx
    rdx = t50;

    // 0x18118a9d9: sete cl
    rcx = t51;

    // 0x18118a9dc: and al, cl
    rax = t52;

    // 0x18118a9de: or al, bl
    rax = t53;

    // 0x18118a9e0: add al, dil
    rax = t54;

    // 0x18118a9e3: add r11b, r9b
    r11 = t55;

    // 0x18118a9e6: add r11b, r8b
    r11 = t56;

    // 0x18118a9e9: sub r11b, al
    r11 = t57;

    // 0x18118a9f6: and r15, rax
    r15 = t58;

    // 0x18118a9f9: movzx eax, r11b
    rax = t59;

    // 0x18118a9fd: shl rax, 0x38
    rax = t60;

    // 0x18118aa01: or r15, rax
    r15 = t61;

    // 0x18118aa0e: mov r9, qword ptr [rbp - 0x40]
    r9 = v2865;

    // 0x18118aa22: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3411;

    // 0x18118aa29: or rcx, qword ptr [rbp - 0xc0]
    rcx = v3313;

    // 0x18118aa30: or rcx, qword ptr [rbp - 0xb0]
    rcx = v3515;

    // 0x18118aa37: or rcx, qword ptr [rbp - 0xd8]
    rcx = v6773;

    // 0x18118aa3e: xor r11, r13
    r11 = t62;

    // 0x18118aa41: sub r13, r15
    r13 = t63;

    // 0x18118aa44: imul r13, rcx
    r13 = v8330;

    // 0x18118aa48: mov rax, qword ptr [rbp - 0x78]
    rax = v7672;

    // 0x18118aa4c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7847;

    // 0x18118aa53: add r13, r15
    r13 = t64;

    // 0x18118aa5d: mov r14, r15
    r14 = v8272;

    // 0x18118aa60: sub r14, rax
    r14 = v8373;

    // 0x18118aa63: mov r8, qword ptr [rbp - 0x68]
    r8 = v3532;

    // 0x18118aa67: imul r14, r8
    r14 = v8375;

    // 0x18118aa6b: add rcx, r14
    rcx = t65;

    // 0x18118aa6e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7828;

    // 0x18118aa72: sub rdi, rcx
    rdi = t66;

    // 0x18118aa82: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2805;

    // 0x18118aa8d: mov rsi, rdx
    rsi = v8418;

    // 0x18118aa90: sub rsi, rax
    rsi = v8420;

    // 0x18118aa93: sub rsi, r14
    rsi = t67;

    // 0x18118aa96: mov r10, qword ptr [rbp - 0x128]
    r10 = v3082;

    // 0x18118aa9d: sub r10, rax
    r10 = v8438;

    // 0x18118aaa0: sub r10, r14
    r10 = t68;

    // 0x18118aaa3: add r14, rax
    r14 = v8385;

    // 0x18118aaa6: mov rax, qword ptr [rbp - 0x28]
    rax = v5248;

    // 0x18118aaae: sub rsi, rdi
    rsi = v8430;

    // 0x18118aab1: sub r10, rdi
    r10 = v8448;

    // 0x18118aab4: add r14, rdi
    r14 = v8456;

    // 0x18118aac1: add rsi, rdi
    rsi = t69;

    // 0x18118aac4: mov r15, qword ptr [rbp - 0x20]
    r15 = v5346;

    // 0x18118aac8: imul rsi, r15
    rsi = v8496;

    // 0x18118aacc: sub r10, rsi
    r10 = t70;

    // 0x18118aacf: add r14, rsi
    r14 = t71;

    // 0x18118aad2: mov r13, qword ptr [rbp - 0x18]
    r13 = v6733;

    // 0x18118aad6: imul r10, r13
    r10 = v8510;

    // 0x18118aada: add r14, r10
    r14 = t72;

    // 0x18118aae5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3095;

    // 0x18118aaec: mov r10, qword ptr [rbp - 0x70]
    r10 = v3659;

    // 0x18118aaf0: sub r10, rsi
    r10 = t73;

    // 0x18118aaf3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6751;

    // 0x18118aafa: imul r10, r14
    r10 = v8555;

    // 0x18118aafe: add r10, rsi
    r10 = t74;

    // 0x18118ab09: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3108;

    // 0x18118ab10: sub rsi, rbx
    rsi = t75;

    // 0x18118ab13: sub rsi, rcx
    rsi = t76;

    // 0x18118ab20: add rcx, rsi
    rcx = t77;

    // 0x18118ab2e: or rsi, qword ptr [rbp - 0x150]
    rsi = v2835;

    // 0x18118ab35: or rsi, r13
    rsi = v8526;

    // 0x18118ab38: mov r10, r13
    r10 = v8526;

    // 0x18118ab3b: imul rsi, rcx
    rsi = v8608;

    // 0x18118ab42: add rdx, rsi
    rdx = t78;

    // 0x18118ab4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v5246;

    // 0x18118ab52: mov rsi, r13
    rsi = v8682;

    // 0x18118ab58: mov r9, qword ptr [rbp - 0x10]
    r9 = v3186;

    // 0x18118ab5c: mov rdi, r9
    rdi = v8693;

    // 0x18118ab6a: sub rdi, rsi
    rdi = v8697;

    // 0x18118ab6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4796;

    // 0x18118ab75: add rsi, rcx
    rsi = v8725;

    // 0x18118ab78: sub r9, rsi
    r9 = v8693;

    // 0x18118ab7f: add rcx, r9
    rcx = v8745;

    // 0x18118ab82: sub rdi, rcx
    rdi = v8715;

    // 0x18118ab89: mov rcx, r11
    rcx = v8323;

    // 0x18118ab8c: sub rcx, rsi
    rcx = v8769;

    // 0x18118ab8f: sub rcx, r9
    rcx = v8771;

    // 0x18118ab92: sub rcx, rdi
    rcx = v8779;

    // 0x18118ab95: imul rcx, r15
    rcx = v8787;

    // 0x18118ab99: mov rbx, r15
    rbx = v8504;

    // 0x18118ab9c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3121;

    // 0x18118aba3: sub rdx, rsi
    rdx = v8801;

    // 0x18118aba6: sub rdx, r9
    rdx = v8803;

    // 0x18118aba9: sub rdx, rdi
    rdx = v8811;

    // 0x18118abac: sub rdx, rcx
    rdx = t79;

    // 0x18118abaf: imul rdx, r10
    rdx = v8827;

    // 0x18118abb3: add r9, rsi
    r9 = v8729;

    // 0x18118abb6: add r9, rdi
    r9 = v8765;

    // 0x18118abb9: add r9, rcx
    r9 = v8795;

    // 0x18118abbc: add r9, rdx
    r9 = t80;

    // 0x18118abd1: mov r10, qword ptr [rbp - 0x120]
    r10 = v3134;

    // 0x18118abd8: imul rsi, r10
    rsi = t81;

    // 0x18118abdc: mov r9, qword ptr [rbp - 0x158]
    r9 = v2892;

    // 0x18118abe3: add rsi, r9
    rsi = t82;

    // 0x18118abf0: imul rdx, r8
    rdx = v8900;

    // 0x18118abfe: imul rcx, r8
    rcx = v8906;

    // 0x18118ac02: mov r15, rax
    r15 = v8464;

    // 0x18118ac05: or r8, rax
    r8 = v8383;

    // 0x18118ac08: imul r8, rsi
    r8 = v8892;

    // 0x18118ac16: imul rsi, r10
    rsi = t83;

    // 0x18118ac1a: add r11, r9
    r11 = t84;

    // 0x18118ac1d: add rsi, r9
    rsi = t85;

    // 0x18118ac20: mov r9, qword ptr [rbp - 0x140]
    r9 = v3567;

    // 0x18118ac27: add r9, qword ptr [rbp - 0x170]
    r9 = t86;

    // 0x18118ac2e: sub r11, r8
    r11 = t87;

    // 0x18118ac31: sub rsi, r8
    rsi = t88;

    // 0x18118ac34: sub r9, r8
    r9 = t89;

    // 0x18118ac37: add r8, qword ptr [rbp - 0x160]
    r8 = t90;

    // 0x18118ac3e: imul r11, rbx
    r11 = v8957;

    // 0x18118ac42: sub rsi, r11
    rsi = t91;

    // 0x18118ac45: sub r9, r11
    r9 = t92;

    // 0x18118ac48: add r8, r11
    r8 = t93;

    // 0x18118ac4b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5774;

    // 0x18118ac52: imul rsi, r10
    rsi = v8993;

    // 0x18118ac56: sub r9, rsi
    r9 = t94;

    // 0x18118ac59: add r8, rsi
    r8 = t95;

    // 0x18118ac5c: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6173;

    // 0x18118ac67: add r8, r9
    r8 = v9031;

    // 0x18118ac72: mov rax, qword ptr [rbp - 0xa8]
    rax = v3147;

    // 0x18118ac79: mov rsi, r13
    rsi = v8682;

    // 0x18118ac7f: imul rsi, r14
    rsi = v9068;

    // 0x18118ac8e: mov rax, qword ptr [rbp - 0x88]
    rax = v8354;

    // 0x18118aca7: mov r9, qword ptr [rbp - 0x168]
    r9 = v3173;

    // 0x18118acbc: mov rdi, rsi
    rdi = v9120;

    // 0x18118acbf: mov r8, qword ptr [rbp - 0x58]
    r8 = v7737;

    // 0x18118acc6: add rax, rdi
    rax = v9126;

    // 0x18118acce: add r8, rax
    r8 = v9124;

    // 0x18118acd1: mov r14, r8
    r14 = v9146;

    // 0x18118ace8: add r8, rdi
    r8 = v9126;

    // 0x18118aceb: sub r8, rax
    r8 = v9178;

    // 0x18118acee: add rax, qword ptr [rbp - 0x50]
    rax = v7900;

    // 0x18118acf2: mov rsi, r9
    rsi = v9170;

    // 0x18118acf5: imul rsi, rbx
    rsi = v9202;

    // 0x18118ad06: sub r9, r8
    r9 = v9216;

    // 0x18118ad09: add rax, r8
    rax = v9232;

    // 0x18118ad10: add rax, r9
    rax = v9252;

    // 0x18118ad1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5277;

    // 0x18118ad22: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5830;

    // 0x18118ad40: mov rdi, rsi
    rdi = v9297;

    // 0x18118ad50: imul rax, r10
    rax = v9289;

    // 0x18118ad77: sub rcx, rax
    rcx = v8908;

    // 0x18118ad88: imul rdi, rbx
    rdi = v9372;

    // 0x18118ada3: imul r8, r10
    r8 = v9396;

    // 0x18118adb1: add rax, rdx
    rax = v9340;

    // 0x18118adba: add rax, rcx
    rax = v9444;

    // 0x18118add5: pop rbp
    rbp = v2057;

    // 0x1811899f6: mov rbp, rsp
    rbp = v9491;

    // 0x181189a00: mov rax, qword ptr [r12]
    rax = v8127;

    // 0x181189a0b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x181189a13: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9321;

    // 0x181189a51: mov rsi, rdx
    rsi = v9528;

    // 0x181189a58: mov r8, rdi
    r8 = v9588;

    // 0x181189a89: mov rdi, rdx
    rdi = v9642;

    // 0x181189aa0: mov rbx, rsi
    rbx = v9586;

    // 0x181189ad3: mov r15, r8
    r15 = v9590;

    // 0x181189ada: mov rcx, qword ptr [r12 + 8]
    rcx = v8140;

    // 0x181189ae3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v7375;

    // 0x181189aec: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181189af8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8164;

    // 0x181189b04: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8532;

    // 0x181189b13: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8569;

    // 0x181189b22: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v8657;

    // 0x181189b31: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8863;

    // 0x181189b40: mov r10, qword ptr [r12 + 0xf0]
    r10 = v9045;

    // 0x181189b4f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9080;

    // 0x181189b5e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9099;

    // 0x181189b6d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9256;

    // 0x181189b8a: mov r8, r11
    r8 = v9907;

    // 0x181189b8d: xor r8, rdi
    r8 = v9909;

    // 0x181189b94: mov rcx, r8
    rcx = v9920;

    // 0x181189b9b: mov rax, r8
    rax = v9920;

    // 0x181189bb2: mov r9, r11
    r9 = v9907;

    // 0x181189bb5: xor r9, r8
    r9 = v9956;

    // 0x181189bbc: mov rcx, r9
    rcx = v9967;

    // 0x181189bc3: mov r13, r9
    r13 = v9967;

    // 0x181189bfe: mov r8, r11
    r8 = v9907;

    // 0x181189c01: xor r8, rax
    r8 = v10047;

    // 0x181189c08: mov rcx, r8
    rcx = v10058;

    // 0x181189c0f: mov r9, r8
    r9 = v10058;

    // 0x181189c16: shr r9, cl
    r9 = v10073;

    // 0x181189c42: or rcx, rdi
    rcx = v10027;

    // 0x181189c52: mov r8, r11
    r8 = v9907;

    // 0x181189c55: xor r8, rdi
    r8 = v10161;

    // 0x181189c5c: mov rcx, r8
    rcx = v10172;

    // 0x181189c63: mov r9, r8
    r9 = v10172;

    // 0x181189c9f: imul rsi, rcx
    rsi = v9716;

    // 0x181189ca3: mov rcx, r10
    rcx = v9855;

    // 0x181189cad: sub rcx, r14
    rcx = t96;

    // 0x181189cc4: add rax, rcx
    rax = t97;

    // 0x181189cc7: sub rax, rdx
    rax = t98;

    // 0x181189cca: sub rax, rsi
    rax = t99;

    // 0x181189cd7: add rcx, rax
    rcx = t100;

    // 0x181189ce4: add rdx, rcx
    rdx = v10358;

    // 0x181189d1a: mov rax, r11
    rax = v9907;

    // 0x181189d24: mov rsi, rax
    rsi = v10426;

    // 0x181189d35: mov r13, rsi
    r13 = v10435;

    // 0x181189d3a: mov rsi, rdx
    rsi = v10465;

    // 0x181189d44: mov r10, r11
    r10 = v9907;

    // 0x181189d8b: mov rax, rdi
    rax = v10380;

    // 0x181189d92: mov rcx, rdi
    rcx = v10380;

    // 0x181189d9d: mov r8, rdi
    r8 = v10380;

    // 0x181189de7: mov r10, r13
    r10 = v10463;

    // 0x181189e22: mov r12, qword ptr [rbp - 0x20]
    r12 = v10626;

    // 0x181189e5c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9907;

    // 0x181189e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v10380;

    // 0x181189eee: or rdx, rsi
    rdx = v11189;

    // 0x181189f06: or rdx, rcx
    rdx = v11205;

    // 0x181189f13: mov r8, rdx
    r8 = v11221;

    // 0x181189f16: xor r8, rdi
    r8 = v11228;

    // 0x181189f1d: mov rcx, r8
    rcx = v11239;

    // 0x181189f24: mov rsi, r8
    rsi = v11239;

    // 0x181189f38: mov r11, rdx
    r11 = v11221;

    // 0x181189f3b: xor r11, r10
    r11 = v11268;

    // 0x181189f42: mov rcx, r11
    rcx = v11279;

    // 0x181189f49: mov rbx, r11
    rbx = v11279;

    // 0x181189f7b: mov r10, rdx
    r10 = v11221;

    // 0x181189f7e: xor r10, r8
    r10 = v11346;

    // 0x181189f85: mov rcx, r10
    rcx = v11357;

    // 0x181189f8c: mov r11, r10
    r11 = v11357;

    // 0x181189fba: xor rdx, rdi
    rdx = v11420;

    // 0x181189fc1: mov rcx, rdx
    rcx = v11429;

    // 0x181189fc8: mov r10, rdx
    r10 = v11429;

    // 0x18118a001: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10253;

    // 0x18118a017: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9907;

    // 0x18118a01b: xor rsi, rax
    rsi = v11543;

    // 0x18118a022: mov rcx, rsi
    rcx = v11554;

    // 0x18118a029: mov rdi, rsi
    rdi = v11554;

    // 0x18118a055: mov r13, qword ptr [rbp - 0xa8]
    r13 = v9868;

    // 0x18118a05c: mov rdi, r13
    rdi = v11613;

    // 0x18118a05f: xor rdi, rsi
    rdi = v11611;

    // 0x18118a066: mov rcx, rdi
    rcx = v11624;

    // 0x18118a06d: mov r9, rdi
    r9 = v11624;

    // 0x18118a081: mov r10, r13
    r10 = v11613;

    // 0x18118a084: xor r10, r8
    r10 = v11653;

    // 0x18118a08b: mov rcx, r10
    rcx = v11664;

    // 0x18118a092: mov r11, r10
    r11 = v11664;

    // 0x18118a0c4: mov rdi, r13
    rdi = v11613;

    // 0x18118a0c7: xor rdi, rsi
    rdi = v11731;

    // 0x18118a0ce: mov rcx, rdi
    rcx = v11742;

    // 0x18118a0d5: mov r10, rdi
    r10 = v11742;

    // 0x18118a0f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v10380;

    // 0x18118a0fa: mov rsi, r12
    rsi = v11798;

    // 0x18118a0fd: mov r15, qword ptr [rbp - 0x28]
    r15 = v10576;

    // 0x18118a107: mov r14, qword ptr [rbp - 0x18]
    r14 = v9590;

    // 0x18118a10f: imul rax, rbx
    rax = v11603;

    // 0x18118a126: mov r10, r13
    r10 = v11613;

    // 0x18118a129: xor r10, r8
    r10 = v11846;

    // 0x18118a130: mov rcx, r10
    rcx = v11857;

    // 0x18118a137: mov r11, r10
    r11 = v11857;

    // 0x18118a163: mov r11, r8
    r11 = v11923;

    // 0x18118a170: mov r10, r13
    r10 = v11613;

    // 0x18118a173: xor r10, r8
    r10 = v11927;

    // 0x18118a17a: mov rcx, r10
    rcx = v11938;

    // 0x18118a181: mov rbx, r10
    rbx = v11938;

    // 0x18118a1a7: mov rcx, rbx
    rcx = v11998;

    // 0x18118a1be: add r15, rax
    r15 = v11826;

    // 0x18118a1db: mov r11, rcx
    r11 = v12067;

    // 0x18118a1e2: mov rcx, r12
    rcx = v11798;

    // 0x18118a1f5: mov rdi, rsi
    rdi = v11967;

    // 0x18118a1fc: sub rsi, r12
    rsi = v11967;

    // 0x18118a1ff: mov r9, rdi
    r9 = v12105;

    // 0x18118a20d: mov rdi, r12
    rdi = v11798;

    // 0x18118a210: mov r13, r12
    r13 = v11798;

    // 0x18118a230: or rdx, rsi
    rdx = v12157;

    // 0x18118a23d: mov r8, rdx
    r8 = v12213;

    // 0x18118a240: xor r8, rsi
    r8 = v12220;

    // 0x18118a247: mov rcx, r8
    rcx = v12231;

    // 0x18118a24e: mov rdi, r8
    rdi = v12231;

    // 0x18118a255: shr rdi, cl
    rdi = v12246;

    // 0x18118a269: mov r9, rdx
    r9 = v12213;

    // 0x18118a26c: xor r9, r8
    r9 = v12271;

    // 0x18118a273: mov rcx, r9
    rcx = v12282;

    // 0x18118a27a: mov rsi, r9
    rsi = v12282;

    // 0x18118a298: mov r9, rdx
    r9 = v12213;

    // 0x18118a29b: xor r9, r8
    r9 = v12329;

    // 0x18118a2a2: mov rcx, r9
    rcx = v12340;

    // 0x18118a2a9: mov r10, r9
    r10 = v12340;

    // 0x18118a2d7: or rdi, rcx
    rdi = v12371;

    // 0x18118a2e7: mov r8, rdx
    r8 = v12213;

    // 0x18118a2ea: xor r8, rdi
    r8 = v12414;

    // 0x18118a2f1: mov rcx, r8
    rcx = v12425;

    // 0x18118a2f8: mov r9, r8
    r9 = v12425;

    // 0x18118a336: xor rdx, rdi
    rdx = v12502;

    // 0x18118a33d: mov rcx, rdx
    rcx = v12511;

    // 0x18118a344: mov r8, rdx
    r8 = v12511;

    // 0x18118a35f: mov rcx, r8
    rcx = v12551;

    // 0x18118a365: sub rcx, rax
    rcx = v12571;

    // 0x18118a37f: mov rdi, r13
    rdi = v12148;

    // 0x18118a382: xor rdi, rsi
    rdi = v12597;

    // 0x18118a389: mov rcx, rdi
    rcx = v12608;

    // 0x18118a390: mov r10, rdi
    r10 = v12608;

    // 0x18118a3a7: mov r9, r13
    r9 = v12148;

    // 0x18118a3aa: xor r9, r8
    r9 = v12644;

    // 0x18118a3b1: mov rcx, r9
    rcx = v12655;

    // 0x18118a3b8: mov rdi, r9
    rdi = v12655;

    // 0x18118a3da: mov r8, r13
    r8 = v12148;

    // 0x18118a3dd: xor r8, rsi
    r8 = v12706;

    // 0x18118a3e4: mov rcx, r8
    rcx = v12717;

    // 0x18118a3eb: mov r9, r8
    r9 = v12717;

    // 0x18118a3f2: shr r9, cl
    r9 = v12732;

    // 0x18118a437: mov rdi, r13
    rdi = v12148;

    // 0x18118a43a: xor rdi, rsi
    rdi = v12813;

    // 0x18118a441: mov rcx, rdi
    rcx = v12824;

    // 0x18118a448: mov r8, rdi
    r8 = v12824;

    // 0x18118a477: mov r9, rsi
    r9 = v12887;

    // 0x18118a484: mov rdi, r13
    rdi = v12148;

    // 0x18118a487: xor rdi, rsi
    rdi = v12896;

    // 0x18118a48e: mov rcx, rdi
    rcx = v12907;

    // 0x18118a495: mov r8, rdi
    r8 = v12907;

    // 0x18118a4ac: sub r8, rax
    r8 = v12954;

    // 0x18118a4af: sub r8, rdx
    r8 = v12962;

    // 0x18118a4c6: add r15, rax
    r15 = v12988;

    // 0x18118a4c9: add r15, rdx
    r15 = v12996;

    // 0x18118a4d0: mov r10, r9
    r10 = v12894;

    // 0x18118a4e7: add r15, rcx
    r15 = v13031;

    // 0x18118a4f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9907;

    // 0x18118a4fc: mov rsi, rdi
    rsi = v13060;

    // 0x18118a4ff: xor rsi, rax
    rsi = v13058;

    // 0x18118a506: mov rcx, rsi
    rcx = v13071;

    // 0x18118a50d: mov rdx, rsi
    rdx = v13071;

    // 0x18118a524: xor rdi, rsi
    rdi = v13107;

    // 0x18118a52b: mov rcx, rdi
    rcx = v13116;

    // 0x18118a532: mov r8, rdi
    r8 = v13116;

    // 0x18118a57b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9526;

    // 0x18118a589: mov rsi, r13
    rsi = v13206;

    // 0x18118a590: mov r9, rcx
    r9 = v13178;

    // 0x18118a5b9: mov r9, r13
    r9 = v13206;

    // 0x18118a5f4: or r15, rcx
    r15 = v13378;

    // 0x18118a60b: mov r13, qword ptr [rbp - 0x68]
    r13 = v10253;

    // 0x18118a613: mov r14, qword ptr [rbp - 0x58]
    r14 = v9751;

    // 0x18118a617: add rcx, r14
    rcx = t101;

    // 0x18118a61a: sub rcx, rdx
    rcx = v13420;

    // 0x18118a61d: add rdx, rax
    rdx = v13392;

    // 0x18118a62d: or r12, r10
    r12 = v13016;

    // 0x18118a634: or r12, r11
    r12 = v12073;

    // 0x18118a63e: mov rax, r12
    rax = v13472;

    // 0x18118a641: mov r12, qword ptr [rbp - 0x28]
    r12 = v11969;

    // 0x18118a645: or rax, r12
    rax = v13492;

    // 0x18118a653: add rsi, rcx
    rsi = v13446;

    // 0x18118a662: mov r11, qword ptr [rbp - 0x30]
    r11 = v11967;

    // 0x18118a694: mov r9, rdi
    r9 = v13626;

    // 0x18118a69b: or rax, r9
    rax = v13636;

    // 0x18118a6d8: or rax, rcx
    rax = v13722;

    // 0x18118a6db: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9907;

    // 0x18118a70f: mov r9, rsi
    r9 = v13834;

    // 0x18118a716: or rbx, r9
    rbx = v13844;

    // 0x18118a719: mov r9, qword ptr [rbp - 0x100]
    r9 = v10463;

    // 0x18118a74e: or rbx, rcx
    rbx = v13937;

    // 0x18118a751: sub rbx, rax
    rbx = v13951;

    // 0x18118a754: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11517;

    // 0x18118a758: mov rcx, rsi
    rcx = v13966;

    // 0x18118a75f: add rax, rcx
    rax = v13970;

    // 0x18118a762: mov r9, qword ptr [rbp - 0x60]
    r9 = v9764;

    // 0x18118a766: sub r9, rax
    r9 = v13982;

    // 0x18118a769: mov rdx, r9
    rdx = v13984;

    // 0x18118a76c: imul rdx, r13
    rdx = v13992;

    // 0x18118a770: add rcx, rdx
    rcx = v13994;

    // 0x18118a773: sub rbx, rcx
    rbx = t102;

    // 0x18118a77a: mov rcx, r14
    rcx = v13418;

    // 0x18118a77d: sub rcx, rax
    rcx = v14018;

    // 0x18118a780: sub rcx, rdx
    rcx = t103;

    // 0x18118a783: sub rcx, rbx
    rcx = v14028;

    // 0x18118a786: add rbx, rdx
    rbx = v13994;

    // 0x18118a789: sub r9, rbx
    r9 = t104;

    // 0x18118a78c: add rbx, rax
    rbx = v14044;

    // 0x18118a78f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12067;

    // 0x18118a797: sub r9, rcx
    r9 = v14052;

    // 0x18118a79a: add rbx, rcx
    rbx = v14060;

    // 0x18118a79d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13454;

    // 0x18118a7a5: add rbx, r9
    rbx = v14082;

    // 0x18118a7a8: mov rax, qword ptr [rbp - 0xb8]
    rax = v10132;

    // 0x18118a7af: or rax, r12
    rax = v13492;

    // 0x18118a7b2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10034;

    // 0x18118a7b9: or rcx, qword ptr [rbp - 0xb0]
    rcx = v10236;

    // 0x18118a7c0: or rcx, rax
    rcx = v14106;

    // 0x18118a7c3: mov r9, rcx
    r9 = v14122;

    // 0x18118a7e5: mov r13, qword ptr [rbp - 0x88]
    r13 = v9881;

    // 0x18118a7ec: xor rax, r13
    rax = t105;

    // 0x18118a7ef: sub rax, r15
    rax = t106;

    // 0x18118a7f6: add rax, r15
    rax = v13385;

    // 0x18118a80e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12128;

    // 0x18118a820: add rcx, r9
    rcx = v14226;

    // 0x18118a827: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9790;

    // 0x18118a82e: sub rdx, rax
    rdx = t107;

    // 0x18118a831: add rax, rcx
    rax = v14182;

    // 0x18118a834: sub rdx, rcx
    rdx = v14248;

    // 0x18118a83b: add rdx, rax
    rdx = v14256;

    // 0x18118a845: mov r15, qword ptr [rbp - 0x78]
    r15 = v10971;

    // 0x18118a85e: mov r9, qword ptr [rbp - 0x50]
    r9 = v11045;

    // 0x18118a866: mov rdx, rcx
    rdx = v14333;

    // 0x18118a86d: or r15, rdx
    r15 = v14307;

    // 0x18118a88b: or r15, rax
    r15 = v14386;

    // 0x18118a88e: mov r11, r15
    r11 = v14393;

    // 0x18118a895: mov rax, r9
    rax = v14331;

    // 0x18118a89c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10990;

    // 0x18118a8a0: or rcx, rax
    rcx = v14415;

    // 0x18118a8ae: or rcx, rax
    rcx = v14433;

    // 0x18118a8b1: mov rdi, rcx
    rdi = v14447;

    // 0x18118a8d4: and eax, r13d
    rax = t108;

    // 0x18118a8d7: add eax, eax
    rax = t109;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    r15 = t110;

    // 0x18118a8dd: mov r8, rcx
    r8 = v14478;

    // 0x18118a8e0: mov ecx, r15d
    rcx = t110;

    // 0x18118a8e3: sub r15d, eax
    r15 = t111;

    // 0x18118a8e6: mov rdx, r13
    rdx = v14161;

    // 0x18118a8e9: shr rdx, 0x1b
    rdx = t112;

    // 0x18118a8ed: mov r10, r8
    r10 = v14508;

    // 0x18118a8f0: mov rax, r8
    rax = v14508;

    // 0x18118a8f7: and edx, eax
    rdx = t113;

    // 0x18118a900: imul rsi, rdi
    rsi = v14549;

    // 0x18118a914: and ecx, r8d
    rcx = t114;

    // 0x18118a917: and r15d, r8d
    r15 = t115;

    // 0x18118a91a: mov rsi, r13
    rsi = v14161;

    // 0x18118a91d: shr rsi, 0x1c
    rsi = t116;

    // 0x18118a921: mov r9, r10
    r9 = v14530;

    // 0x18118a924: mov r11, r10
    r11 = v14530;

    // 0x18118a937: add r9d, esi
    r9 = t117;

    // 0x18118a93f: seta r8b
    r8 = t118;

    // 0x18118a948: seta al
    rax = t119;

    // 0x18118a94b: add r9d, r8d
    r9 = t120;

    // 0x18118a94e: mov r10d, r9d
    r10 = t120;

    // 0x18118a951: and r10d, r12d
    r10 = t121;

    // 0x18118a954: sub r9d, edx
    r9 = t122;

    // 0x18118a957: sub r9d, eax
    r9 = t123;

    // 0x18118a95a: and r12d, r9d
    r12 = t124;

    // 0x18118a95d: shl r9, 0x1c
    r9 = t125;

    // 0x18118a961: or r15, r9
    r15 = t126;

    // 0x18118a964: mov rdi, r13
    rdi = v14161;

    // 0x18118a967: shr rdi, 0x37
    rdi = t127;

    // 0x18118a96f: mov r9, r11
    r9 = v14621;

    // 0x18118a976: and edi, r9d
    rdi = t128;

    // 0x18118a979: mov r9, r13
    r9 = v14161;

    // 0x18118a97c: shr r9, 0x38
    r9 = t129;

    // 0x18118a987: seta cl
    rcx = t130;

    // 0x18118a98a: add esi, r8d
    rsi = t131;

    // 0x18118a993: sete sil
    rsi = t132;

    // 0x18118a997: and r8b, sil
    r8 = t133;

    // 0x18118a99a: or r8b, cl
    r8 = t134;

    // 0x18118a9a0: mov r12, qword ptr [rbp - 0x118]
    r12 = v8125;

    // 0x18118a9a7: mov rsi, qword ptr [rbp - 8]
    rsi = v13039;

    // 0x18118a9af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v13516;

    // 0x18118a9c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14276;

    // 0x18118a9cc: seta bl
    rbx = t135;

    // 0x18118a9cf: add edx, eax
    rdx = t136;

    // 0x18118a9d1: neg edx
    rdx = t137;

    // 0x18118a9d9: sete cl
    rcx = t138;

    // 0x18118a9dc: and al, cl
    rax = t139;

    // 0x18118a9de: or al, bl
    rax = t140;

    // 0x18118a9e0: add al, dil
    rax = t141;

    // 0x18118a9e3: add r11b, r9b
    r11 = t142;

    // 0x18118a9e6: add r11b, r8b
    r11 = t143;

    // 0x18118a9e9: sub r11b, al
    r11 = t144;

    // 0x18118a9f6: and r15, rax
    r15 = t145;

    // 0x18118a9f9: movzx eax, r11b
    rax = t146;

    // 0x18118a9fd: shl rax, 0x38
    rax = t147;

    // 0x18118aa01: or r15, rax
    r15 = t148;

    // 0x18118aa0e: mov r9, qword ptr [rbp - 0x40]
    r9 = v9586;

    // 0x18118aa22: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10132;

    // 0x18118aa29: or rcx, qword ptr [rbp - 0xc0]
    rcx = v10034;

    // 0x18118aa30: or rcx, qword ptr [rbp - 0xb0]
    rcx = v10236;

    // 0x18118aa37: or rcx, qword ptr [rbp - 0xd8]
    rcx = v13494;

    // 0x18118aa3e: xor r11, r13
    r11 = t149;

    // 0x18118aa41: sub r13, r15
    r13 = t150;

    // 0x18118aa48: mov rax, qword ptr [rbp - 0x78]
    rax = v14393;

    // 0x18118aa4c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14568;

    // 0x18118aa53: add r13, r15
    r13 = v14993;

    // 0x18118aa5d: mov r14, r15
    r14 = v14993;

    // 0x18118aa60: sub r14, rax
    r14 = v15094;

    // 0x18118aa63: mov r8, qword ptr [rbp - 0x68]
    r8 = v10253;

    // 0x18118aa67: imul r14, r8
    r14 = v15096;

    // 0x18118aa6b: add rcx, r14
    rcx = t151;

    // 0x18118aa6e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14549;

    // 0x18118aa72: sub rdi, rcx
    rdi = t152;

    // 0x18118aa82: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9526;

    // 0x18118aa8d: mov rsi, rdx
    rsi = v15139;

    // 0x18118aa90: sub rsi, rax
    rsi = v15141;

    // 0x18118aa93: sub rsi, r14
    rsi = t153;

    // 0x18118aa96: mov r10, qword ptr [rbp - 0x128]
    r10 = v9803;

    // 0x18118aa9d: sub r10, rax
    r10 = v15159;

    // 0x18118aaa0: sub r10, r14
    r10 = t154;

    // 0x18118aaa3: add r14, rax
    r14 = v15106;

    // 0x18118aaa6: mov rax, qword ptr [rbp - 0x28]
    rax = v11969;

    // 0x18118aaae: sub rsi, rdi
    rsi = v15151;

    // 0x18118aab1: sub r10, rdi
    r10 = v15169;

    // 0x18118aab4: add r14, rdi
    r14 = v15177;

    // 0x18118aac1: add rsi, rdi
    rsi = t155;

    // 0x18118aac4: mov r15, qword ptr [rbp - 0x20]
    r15 = v12067;

    // 0x18118aacc: sub r10, rsi
    r10 = v15199;

    // 0x18118aacf: add r14, rsi
    r14 = v15207;

    // 0x18118aad2: mov r13, qword ptr [rbp - 0x18]
    r13 = v13454;

    // 0x18118aada: add r14, r10
    r14 = v15239;

    // 0x18118aae5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9816;

    // 0x18118aaec: mov r10, qword ptr [rbp - 0x70]
    r10 = v10380;

    // 0x18118aaf0: sub r10, rsi
    r10 = t156;

    // 0x18118aaf3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v13472;

    // 0x18118aafe: add r10, rsi
    r10 = v15272;

    // 0x18118ab09: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9829;

    // 0x18118ab10: sub rsi, rbx
    rsi = t157;

    // 0x18118ab13: sub rsi, rcx
    rsi = t158;

    // 0x18118ab20: add rcx, rsi
    rcx = t159;

    // 0x18118ab2e: or rsi, qword ptr [rbp - 0x150]
    rsi = v9556;

    // 0x18118ab35: or rsi, r13
    rsi = v15350;

    // 0x18118ab38: mov r10, r13
    r10 = v15247;

    // 0x18118ab3b: imul rsi, rcx
    rsi = v15329;

    // 0x18118ab42: add rdx, rsi
    rdx = t160;

    // 0x18118ab4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v11967;

    // 0x18118ab52: mov rsi, r13
    rsi = v15403;

    // 0x18118ab58: mov r9, qword ptr [rbp - 0x10]
    r9 = v9907;

    // 0x18118ab5c: mov rdi, r9
    rdi = v15414;

    // 0x18118ab6a: sub rdi, rsi
    rdi = v15418;

    // 0x18118ab6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11517;

    // 0x18118ab75: add rsi, rcx
    rsi = v15446;

    // 0x18118ab78: sub r9, rsi
    r9 = v15414;

    // 0x18118ab7f: add rcx, r9
    rcx = v15466;

    // 0x18118ab82: sub rdi, rcx
    rdi = v15436;

    // 0x18118ab89: mov rcx, r11
    rcx = v15044;

    // 0x18118ab8c: sub rcx, rsi
    rcx = v15490;

    // 0x18118ab8f: sub rcx, r9
    rcx = v15492;

    // 0x18118ab92: sub rcx, rdi
    rcx = v15500;

    // 0x18118ab99: mov rbx, r15
    rbx = v15225;

    // 0x18118ab9c: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9842;

    // 0x18118aba3: sub rdx, rsi
    rdx = v15522;

    // 0x18118aba6: sub rdx, r9
    rdx = v15524;

    // 0x18118aba9: sub rdx, rdi
    rdx = v15532;

    // 0x18118abac: sub rdx, rcx
    rdx = v15540;

    // 0x18118abb3: add r9, rsi
    r9 = v15450;

    // 0x18118abb6: add r9, rdi
    r9 = v15486;

    // 0x18118abb9: add r9, rcx
    r9 = v15516;

    // 0x18118abbc: add r9, rdx
    r9 = v15556;

    // 0x18118abd1: mov r10, qword ptr [rbp - 0x120]
    r10 = v9855;

    // 0x18118abd8: imul rsi, r10
    rsi = t161;

    // 0x18118abdc: mov r9, qword ptr [rbp - 0x158]
    r9 = v9613;

    // 0x18118abe3: add rsi, r9
    rsi = t162;

    // 0x18118abf0: imul rdx, r8
    rdx = v15621;

    // 0x18118abfe: imul rcx, r8
    rcx = v15627;

    // 0x18118ac02: mov r15, rax
    r15 = v15185;

    // 0x18118ac05: or r8, rax
    r8 = v15104;

    // 0x18118ac08: imul r8, rsi
    r8 = v15613;

    // 0x18118ac16: imul rsi, r10
    rsi = t163;

    // 0x18118ac1a: add r11, r9
    r11 = t164;

    // 0x18118ac1d: add rsi, r9
    rsi = t165;

    // 0x18118ac20: mov r9, qword ptr [rbp - 0x140]
    r9 = v10288;

    // 0x18118ac27: add r9, qword ptr [rbp - 0x170]
    r9 = t166;

    // 0x18118ac2e: sub r11, r8
    r11 = t167;

    // 0x18118ac31: sub rsi, r8
    rsi = t168;

    // 0x18118ac34: sub r9, r8
    r9 = t169;

    // 0x18118ac37: add r8, qword ptr [rbp - 0x160]
    r8 = t170;

    // 0x18118ac42: sub rsi, r11
    rsi = v15686;

    // 0x18118ac45: sub r9, r11
    r9 = v15694;

    // 0x18118ac48: add r8, r11
    r8 = v15702;

    // 0x18118ac4b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v12495;

    // 0x18118ac56: sub r9, rsi
    r9 = v15722;

    // 0x18118ac59: add r8, rsi
    r8 = v15730;

    // 0x18118ac5c: mov r11, qword ptr [rbp - 0xf8]
    r11 = v12894;

    // 0x18118ac67: add r8, r9
    r8 = v15752;

    // 0x18118ac72: mov rax, qword ptr [rbp - 0xa8]
    rax = v9868;

    // 0x18118ac79: mov rsi, r13
    rsi = v15403;

    // 0x18118ac7c: sub rsi, rax
    rsi = v15787;

    // 0x18118ac83: add rsi, rax
    rsi = v15785;

    // 0x18118ac8e: mov rax, qword ptr [rbp - 0x88]
    rax = v15075;

    // 0x18118aca7: mov r9, qword ptr [rbp - 0x168]
    r9 = v9894;

    // 0x18118acbc: mov rdi, rsi
    rdi = v15841;

    // 0x18118acbf: mov r8, qword ptr [rbp - 0x58]
    r8 = v14458;

    // 0x18118acc6: add rax, rdi
    rax = v15847;

    // 0x18118acce: add r8, rax
    r8 = v15845;

    // 0x18118acd1: mov r14, r8
    r14 = v15867;

    // 0x18118ace8: add r8, rdi
    r8 = v15847;

    // 0x18118aceb: sub r8, rax
    r8 = v15899;

    // 0x18118acee: add rax, qword ptr [rbp - 0x50]
    rax = v14621;

    // 0x18118acf2: mov rsi, r9
    rsi = v15891;

    // 0x18118acf9: sub r8, rsi
    r8 = v15907;

    // 0x18118acfc: sub r9, rsi
    r9 = v15891;

    // 0x18118acff: add rax, rsi
    rax = v15915;

    // 0x18118ad06: sub r9, r8
    r9 = v15937;

    // 0x18118ad09: add rax, r8
    rax = v15945;

    // 0x18118ad10: add rax, r9
    rax = v15965;

    // 0x18118ad1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11998;

    // 0x18118ad22: mov rdi, qword ptr [rbp - 0x108]
    rdi = v12551;

    // 0x18118ad40: mov rdi, rsi
    rdi = v16018;

    // 0x18118ad54: add rsi, rax
    rsi = v16030;

    // 0x18118ad77: sub rcx, rax
    rcx = v15629;

    // 0x18118ad8c: sub rcx, rdi
    rcx = v16083;

    // 0x18118ada7: sub rcx, r8
    rcx = v16099;

    // 0x18118adb1: add rax, rdx
    rax = v16061;

    // 0x18118adb4: add rax, rdi
    rax = v16149;

    // 0x18118adb7: add rax, r8
    rax = v16157;

    // 0x18118adba: add rax, rcx
    rax = v16165;

    // 0x18118add5: pop rbp
    rbp = v9486;

    // 0x1803ec9c5: mov rsp, r12
    rsp = v14846;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14861;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14096;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14885;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15253;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15290;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15378;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15584;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15766;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15801;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15820;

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
    rax = v15977;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v16239;

    // 0x18006d796: mov r8, rdx
    r8 = v16241;

    // 0x18006d799: imul r8, rax
    r8 = t171;

    // 0x18006d79d: mov r15, r8
    r15 = v16403;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t172;

    // 0x18006d7a4: mov rcx, r8
    rcx = v16403;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t173;

    // 0x18006d7ab: shr r15, cl
    r15 = t174;

    // 0x18006d7ae: xor r15, r8
    r15 = t175;

    // 0x18006d7b1: imul r15, rax
    r15 = t176;

    // 0x18006d7b5: xor r15, rdx
    r15 = t177;

    // 0x18006d7d3: imul rax, r15
    rax = t178;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t179;

    // 0x18006d7e4: xor rdi, rax
    rdi = t180;

    // 0x18006d7f1: imul rax, r15
    rax = t181;

    // 0x18006d7ff: xor rbx, rax
    rbx = t182;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t183;

    // 0x18006d855: sub rax, r15
    rax = t184;

    // 0x18006d858: mov rcx, rdi
    rcx = v16482;

    // 0x18006d85b: mov rdx, rbx
    rdx = v16497;

    // 0x18006d862: pop rbx
    rbx = v16259;

    // 0x18006d863: pop rdi
    rdi = v16225;

    // 0x18006d864: pop rsi
    rsi = v16267;

    // 0x18006d865: pop r12
    r12 = v16261;

    // 0x18006d867: pop r13
    r13 = v16271;

    // 0x18006d869: pop r14
    r14 = v16251;

    // 0x18006d86b: pop r15
    r15 = v16247;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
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
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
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
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b8d54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181006efb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181006f0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811899f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181189a04: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x181189a34: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9b72be40d0de05eb;

    // 0x181189a3b: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v2835;

    // 0x181189a4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9b72be40d0de05ec;

    // 0x181189a68: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v2873;

    // 0x181189a72: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v2892;

    // 0x181189a8c: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v2921;

    // 0x181189aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2865;

    // 0x181189aae: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2964;

    // 0x181189ad6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x181189adf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t269;
    *(uint8_t*)0x7fff001fedde = t270;
    *(uint8_t*)0x7fff001feddd = t271;
    *(uint8_t*)0x7fff001feddc = t272;
    *(uint8_t*)0x7fff001feddb = t273;
    *(uint8_t*)0x7fff001fedda = t274;
    *(uint8_t*)0x7fff001fedd9 = t275;
    *(uint64_t*)0x7fff001fedd8 = v3030;

    // 0x181189ae8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t276;
    *(uint8_t*)0x7fff001fedd6 = t277;
    *(uint8_t*)0x7fff001fedd5 = t278;
    *(uint8_t*)0x7fff001fedd4 = t279;
    *(uint8_t*)0x7fff001fedd3 = t280;
    *(uint8_t*)0x7fff001fedd2 = t281;
    *(uint8_t*)0x7fff001fedd1 = t282;
    *(uint64_t*)0x7fff001fedd0 = v3043;

    // 0x181189af1: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3056;

    // 0x181189afd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t283;
    *(uint8_t*)0x7fff001feda6 = t284;
    *(uint8_t*)0x7fff001feda5 = t285;
    *(uint8_t*)0x7fff001feda4 = t286;
    *(uint8_t*)0x7fff001feda3 = t287;
    *(uint8_t*)0x7fff001feda2 = t288;
    *(uint8_t*)0x7fff001feda1 = t289;
    *(uint64_t*)0x7fff001feda0 = v3069;

    // 0x181189b0c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t290;
    *(uint8_t*)0x7fff001fed0e = t291;
    *(uint8_t*)0x7fff001fed0d = t292;
    *(uint8_t*)0x7fff001fed0c = t293;
    *(uint8_t*)0x7fff001fed0b = t294;
    *(uint8_t*)0x7fff001fed0a = t295;
    *(uint8_t*)0x7fff001fed09 = t296;
    *(uint64_t*)0x7fff001fed08 = v3082;

    // 0x181189b1b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v3095;

    // 0x181189b2a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t304;
    *(uint8_t*)0x7fff001fecfe = t305;
    *(uint8_t*)0x7fff001fecfd = t306;
    *(uint8_t*)0x7fff001fecfc = t307;
    *(uint8_t*)0x7fff001fecfb = t308;
    *(uint8_t*)0x7fff001fecfa = t309;
    *(uint8_t*)0x7fff001fecf9 = t310;
    *(uint64_t*)0x7fff001fecf8 = v3108;

    // 0x181189b39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t311;
    *(uint8_t*)0x7fff001fecee = t312;
    *(uint8_t*)0x7fff001feced = t313;
    *(uint8_t*)0x7fff001fecec = t314;
    *(uint8_t*)0x7fff001feceb = t315;
    *(uint8_t*)0x7fff001fecea = t316;
    *(uint8_t*)0x7fff001fece9 = t317;
    *(uint64_t*)0x7fff001fece8 = v3121;

    // 0x181189b48: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t318;
    *(uint8_t*)0x7fff001fed16 = t319;
    *(uint8_t*)0x7fff001fed15 = t320;
    *(uint8_t*)0x7fff001fed14 = t321;
    *(uint8_t*)0x7fff001fed13 = t322;
    *(uint8_t*)0x7fff001fed12 = t323;
    *(uint8_t*)0x7fff001fed11 = t324;
    *(uint64_t*)0x7fff001fed10 = v3134;

    // 0x181189b57: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3147;

    // 0x181189b66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t325;
    *(uint8_t*)0x7fff001fedae = t326;
    *(uint8_t*)0x7fff001fedad = t327;
    *(uint8_t*)0x7fff001fedac = t328;
    *(uint8_t*)0x7fff001fedab = t329;
    *(uint8_t*)0x7fff001fedaa = t330;
    *(uint8_t*)0x7fff001feda9 = t331;
    *(uint64_t*)0x7fff001feda8 = v3160;

    // 0x181189b75: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3173;

    // 0x181189bed: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3313;

    // 0x181189c23: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3286;

    // 0x181189c39: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3411;

    // 0x181189c83: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189c8a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x181189c9b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3532;

    // 0x181189ca6: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x181189cb0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t332;
    *(uint8_t*)0x7fff001fecf6 = t333;
    *(uint8_t*)0x7fff001fecf5 = t334;
    *(uint8_t*)0x7fff001fecf4 = t335;
    *(uint8_t*)0x7fff001fecf3 = t336;
    *(uint8_t*)0x7fff001fecf2 = t337;
    *(uint8_t*)0x7fff001fecf1 = t338;
    *(uint64_t*)0x7fff001fecf0 = v3567;

    // 0x181189d0c: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x181189d2c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d47: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3186;

    // 0x181189d4f: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d5c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d83: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3855;

    // 0x181189d8e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3659;

    // 0x181189d99: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3905;

    // 0x181189dc7: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dcf: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dea: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v3742;

    // 0x181189dfd: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e04: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e12: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e40: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e4a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e66: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e75: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4250;

    // 0x181189e7b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4269;

    // 0x181189e82: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e97: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4324;

    // 0x181189ea7: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ead: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ebc: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ffd: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4796;

    // 0x18118a158: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc24898a8362160f;

    // 0x18118a192: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5248;

    // 0x18118a1a0: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v5277;

    // 0x18118a1de: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5346;

    // 0x18118a1f8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5246;

    // 0x18118a206: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5407;

    // 0x18118a21a: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5436;

    // 0x18118a223: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18118a319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a358: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v5830;

    // 0x18118a41d: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5774;

    // 0x18118a466: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x792936e9fe79467a;

    // 0x18118a4d3: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v6173;

    // 0x18118a4ea: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6318;

    // 0x18118a5a4: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x18118a5ca: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x18118a5cf: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x18118a630: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6733;

    // 0x18118a637: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v6751;

    // 0x18118a648: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6773;

    // 0x18118a656: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v6795;

    // 0x18118a684: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a68b: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a6b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a6fb: cmp dword ptr [rbp - 0x94], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a706: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a727: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a73c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a7c6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7401;

    // 0x18118a80a: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a83e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t346;
    *(uint8_t*)0x7fff001feda6 = t347;
    *(uint8_t*)0x7fff001feda5 = t348;
    *(uint8_t*)0x7fff001feda4 = t349;
    *(uint8_t*)0x7fff001feda3 = t350;
    *(uint8_t*)0x7fff001feda2 = t351;
    *(uint8_t*)0x7fff001feda1 = t352;
    *(uint64_t*)0x7fff001feda0 = v7555;

    // 0x18118a857: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a870: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a891: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v7672;

    // 0x18118a8c1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7737;

    // 0x18118a8d4: and eax, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x18118a8d7: add eax, eax
    *(bytes<0>*)<sym> = t354;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t355;

    // 0x18118a8e3: sub r15d, eax
    *(bytes<0>*)<sym> = t356;

    // 0x18118a8f7: and edx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x18118a8fc: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7828;

    // 0x18118a904: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7847;

    // 0x18118a914: and ecx, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x18118a917: and r15d, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x18118a937: add r9d, esi
    *(bytes<0>*)<sym> = t360;

    // 0x18118a93d: cmp eax, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x18118a945: cmp r15d, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x18118a94b: add r9d, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x18118a951: and r10d, r12d
    *(bytes<0>*)<sym> = t364;

    // 0x18118a954: sub r9d, edx
    *(bytes<0>*)<sym> = t365;

    // 0x18118a957: sub r9d, eax
    *(bytes<0>*)<sym> = t366;

    // 0x18118a95a: and r12d, r9d
    *(bytes<0>*)<sym> = t367;

    // 0x18118a96b: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v7900;

    // 0x18118a976: and edi, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x18118a984: cmp r14d, r10d
    *(bytes<0>*)<sym> = t369;

    // 0x18118a98a: add esi, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x18118a98d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t371;

    // 0x18118a99d: cmp r12d, r10d
    *(bytes<0>*)<sym> = t372;

    // 0x18118a9ab: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v8127;

    // 0x18118a9b6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v8140;

    // 0x18118a9bb: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t380;
    *(uint8_t*)0x7fff001fee7e = t381;
    *(uint8_t*)0x7fff001fee7d = t382;
    *(uint8_t*)0x7fff001fee7c = t383;
    *(uint8_t*)0x7fff001fee7b = t384;
    *(uint8_t*)0x7fff001fee7a = t385;
    *(uint8_t*)0x7fff001fee79 = t386;
    *(uint64_t*)0x7fff001fee78 = v7375;

    // 0x18118a9c7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v8164;

    // 0x18118a9cf: add edx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x18118a9d1: neg edx
    *(bytes<0>*)<sym> = t395;

    // 0x18118a9d3: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t396;

    // 0x18118a9f9: movzx eax, r11b
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x18118aa56: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v8354;

    // 0x18118aadd: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t406;
    *(uint8_t*)0x7fff001feec6 = t407;
    *(uint8_t*)0x7fff001feec5 = t408;
    *(uint8_t*)0x7fff001feec4 = t409;
    *(uint8_t*)0x7fff001feec3 = t410;
    *(uint8_t*)0x7fff001feec2 = t411;
    *(uint8_t*)0x7fff001feec1 = t412;
    *(uint64_t*)0x7fff001feec0 = v8532;

    // 0x18118ab01: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t413;
    *(uint8_t*)0x7fff001feee6 = t414;
    *(uint8_t*)0x7fff001feee5 = t415;
    *(uint8_t*)0x7fff001feee4 = t416;
    *(uint8_t*)0x7fff001feee3 = t417;
    *(uint8_t*)0x7fff001feee2 = t418;
    *(uint8_t*)0x7fff001feee1 = t419;
    *(uint64_t*)0x7fff001feee0 = v8569;

    // 0x18118ab62: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t420;
    *(uint8_t*)0x7fff001feefe = t421;
    *(uint8_t*)0x7fff001feefd = t422;
    *(uint8_t*)0x7fff001feefc = t423;
    *(uint8_t*)0x7fff001feefb = t424;
    *(uint8_t*)0x7fff001feefa = t425;
    *(uint8_t*)0x7fff001feef9 = t426;
    *(uint64_t*)0x7fff001feef8 = v8657;

    // 0x18118abbf: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t427;
    *(uint8_t*)0x7fff001fef0e = t428;
    *(uint8_t*)0x7fff001fef0d = t429;
    *(uint8_t*)0x7fff001fef0c = t430;
    *(uint8_t*)0x7fff001fef0b = t431;
    *(uint8_t*)0x7fff001fef0a = t432;
    *(uint8_t*)0x7fff001fef09 = t433;
    *(uint64_t*)0x7fff001fef08 = v8863;

    // 0x18118ac6a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t434;
    *(uint8_t*)0x7fff001fef36 = t435;
    *(uint8_t*)0x7fff001fef35 = t436;
    *(uint8_t*)0x7fff001fef34 = t437;
    *(uint8_t*)0x7fff001fef33 = t438;
    *(uint8_t*)0x7fff001fef32 = t439;
    *(uint8_t*)0x7fff001fef31 = t440;
    *(uint64_t*)0x7fff001fef30 = v9045;

    // 0x18118ac86: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v9080;

    // 0x18118ac95: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t441;
    *(uint8_t*)0x7fff001fef66 = t442;
    *(uint8_t*)0x7fff001fef65 = t443;
    *(uint8_t*)0x7fff001fef64 = t444;
    *(uint8_t*)0x7fff001fef63 = t445;
    *(uint8_t*)0x7fff001fef62 = t446;
    *(uint8_t*)0x7fff001fef61 = t447;
    *(uint64_t*)0x7fff001fef60 = v9099;

    // 0x18118ad13: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v9256;

    // 0x18118ad57: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9321;

    // 0x1811899f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v9486;

    // 0x181189a04: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x91;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0xc6;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x1c;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v9513;

    // 0x181189a34: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffbff50dca0f747d;

    // 0x181189a3b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9556;

    // 0x181189a4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffbff50dca0f747e;

    // 0x181189a68: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v9594;

    // 0x181189a72: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v9613;

    // 0x181189a8c: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v9642;

    // 0x181189aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x23;
    *(uint8_t*)0x7fff001fedf6 = 0x25;
    *(uint8_t*)0x7fff001fedf5 = 0x87;
    *(uint8_t*)0x7fff001fedf4 = 0xf;
    *(uint8_t*)0x7fff001fedf3 = 0xbe;
    *(uint8_t*)0x7fff001fedf2 = 0x35;
    *(uint8_t*)0x7fff001fedf1 = 0xcc;
    *(uint64_t*)0x7fff001fedf0 = v9586;

    // 0x181189aae: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9685;

    // 0x181189ad6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9590;

    // 0x181189adf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t455;
    *(uint8_t*)0x7fff001fedde = t456;
    *(uint8_t*)0x7fff001feddd = t457;
    *(uint8_t*)0x7fff001feddc = t458;
    *(uint8_t*)0x7fff001feddb = t459;
    *(uint8_t*)0x7fff001fedda = t460;
    *(uint8_t*)0x7fff001fedd9 = t461;
    *(uint64_t*)0x7fff001fedd8 = v9751;

    // 0x181189ae8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v9764;

    // 0x181189af1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v9777;

    // 0x181189afd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t469;
    *(uint8_t*)0x7fff001feda6 = t470;
    *(uint8_t*)0x7fff001feda5 = t471;
    *(uint8_t*)0x7fff001feda4 = t472;
    *(uint8_t*)0x7fff001feda3 = t473;
    *(uint8_t*)0x7fff001feda2 = t474;
    *(uint8_t*)0x7fff001feda1 = t475;
    *(uint64_t*)0x7fff001feda0 = v9790;

    // 0x181189b0c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t476;
    *(uint8_t*)0x7fff001fed0e = t477;
    *(uint8_t*)0x7fff001fed0d = t478;
    *(uint8_t*)0x7fff001fed0c = t479;
    *(uint8_t*)0x7fff001fed0b = t480;
    *(uint8_t*)0x7fff001fed0a = t481;
    *(uint8_t*)0x7fff001fed09 = t482;
    *(uint64_t*)0x7fff001fed08 = v9803;

    // 0x181189b1b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t483;
    *(uint8_t*)0x7fff001fed06 = t484;
    *(uint8_t*)0x7fff001fed05 = t485;
    *(uint8_t*)0x7fff001fed04 = t486;
    *(uint8_t*)0x7fff001fed03 = t487;
    *(uint8_t*)0x7fff001fed02 = t488;
    *(uint8_t*)0x7fff001fed01 = t489;
    *(uint64_t*)0x7fff001fed00 = v9816;

    // 0x181189b2a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t490;
    *(uint8_t*)0x7fff001fecfe = t491;
    *(uint8_t*)0x7fff001fecfd = t492;
    *(uint8_t*)0x7fff001fecfc = t493;
    *(uint8_t*)0x7fff001fecfb = t494;
    *(uint8_t*)0x7fff001fecfa = t495;
    *(uint8_t*)0x7fff001fecf9 = t496;
    *(uint64_t*)0x7fff001fecf8 = v9829;

    // 0x181189b39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t497;
    *(uint8_t*)0x7fff001fecee = t498;
    *(uint8_t*)0x7fff001feced = t499;
    *(uint8_t*)0x7fff001fecec = t500;
    *(uint8_t*)0x7fff001feceb = t501;
    *(uint8_t*)0x7fff001fecea = t502;
    *(uint8_t*)0x7fff001fece9 = t503;
    *(uint64_t*)0x7fff001fece8 = v9842;

    // 0x181189b48: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t504;
    *(uint8_t*)0x7fff001fed16 = t505;
    *(uint8_t*)0x7fff001fed15 = t506;
    *(uint8_t*)0x7fff001fed14 = t507;
    *(uint8_t*)0x7fff001fed13 = t508;
    *(uint8_t*)0x7fff001fed12 = t509;
    *(uint8_t*)0x7fff001fed11 = t510;
    *(uint64_t*)0x7fff001fed10 = v9855;

    // 0x181189b57: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9868;

    // 0x181189b66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t511;
    *(uint8_t*)0x7fff001fedae = t512;
    *(uint8_t*)0x7fff001fedad = t513;
    *(uint8_t*)0x7fff001fedac = t514;
    *(uint8_t*)0x7fff001fedab = t515;
    *(uint8_t*)0x7fff001fedaa = t516;
    *(uint8_t*)0x7fff001feda9 = t517;
    *(uint64_t*)0x7fff001feda8 = v9881;

    // 0x181189b75: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9894;

    // 0x181189bed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10034;

    // 0x181189c23: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v10007;

    // 0x181189c39: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10132;

    // 0x181189c83: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189c8a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10236;

    // 0x181189c9b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10253;

    // 0x181189ca6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v9526;

    // 0x181189cb0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t518;
    *(uint8_t*)0x7fff001fecf6 = t519;
    *(uint8_t*)0x7fff001fecf5 = t520;
    *(uint8_t*)0x7fff001fecf4 = t521;
    *(uint8_t*)0x7fff001fecf3 = t522;
    *(uint8_t*)0x7fff001fecf2 = t523;
    *(uint8_t*)0x7fff001fecf1 = t524;
    *(uint64_t*)0x7fff001fecf0 = v10288;

    // 0x181189d01: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181189d0c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v8125;

    // 0x181189d2c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d47: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9907;

    // 0x181189d4f: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d5c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189d83: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v10576;

    // 0x181189d8e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10380;

    // 0x181189d99: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10626;

    // 0x181189dae: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181189dc7: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dcf: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189dea: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10463;

    // 0x181189dfd: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e04: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e12: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e40: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e4a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e66: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e75: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10971;

    // 0x181189e7b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10990;

    // 0x181189e82: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189e97: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v11045;

    // 0x181189ea7: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ead: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ebc: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181189ed6: mov dword ptr [rbp - 0x48], r13d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181189ffd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11517;

    // 0x18118a158: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5077d7c8d0cc9494;

    // 0x18118a192: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11969;

    // 0x18118a1a0: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xb6;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0x5f;
    *(uint8_t*)0x7fff001fed24 = 0x50;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0x99;
    *(uint8_t*)0x7fff001fed21 = 0xf5;
    *(uint64_t*)0x7fff001fed20 = v11998;

    // 0x18118a1de: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12067;

    // 0x18118a1f8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11967;

    // 0x18118a206: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12128;

    // 0x18118a21a: cmp rsi, rcx
    *(bytes<0>*)<sym> = v12157;

    // 0x18118a223: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18118a319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a358: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x90;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0x17;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0x7;
    *(uint8_t*)0x7fff001fed2a = 0xfe;
    *(uint8_t*)0x7fff001fed29 = 0x34;
    *(uint64_t*)0x7fff001fed28 = v12551;

    // 0x18118a41d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12495;

    // 0x18118a466: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x792936e9fe79467a;

    // 0x18118a4d3: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12894;

    // 0x18118a4ea: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0xa4;
    *(uint8_t*)0x7fff001fee2e = 0x86;
    *(uint8_t*)0x7fff001fee2d = 0x1f;
    *(uint8_t*)0x7fff001fee2c = 0x28;
    *(uint8_t*)0x7fff001fee2b = 0xa0;
    *(uint8_t*)0x7fff001fee2a = 0xe3;
    *(uint8_t*)0x7fff001fee29 = 0xb2;
    *(uint64_t*)0x7fff001fee28 = v13039;

    // 0x18118a5a4: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x18118a5ca: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x18118a5cf: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x18118a630: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13454;

    // 0x18118a637: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13472;

    // 0x18118a648: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13494;

    // 0x18118a656: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v13516;

    // 0x18118a684: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a68b: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a6b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a6fb: cmp dword ptr [rbp - 0x94], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a706: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18118a727: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a73c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a7c6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14122;

    // 0x18118a80a: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a83e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v14276;

    // 0x18118a857: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a870: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18118a891: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14393;

    // 0x18118a8c1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x3f;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x2c;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0xac;
    *(uint8_t*)0x7fff001fedda = 0xac;
    *(uint8_t*)0x7fff001fedd9 = 0x5c;
    *(uint64_t*)0x7fff001fedd8 = v14458;

    // 0x18118a8d4: and eax, r13d
    *(bytes<0>*)<sym> = t525;

    // 0x18118a8d7: add eax, eax
    *(bytes<0>*)<sym> = t526;

    // 0x18118a8d9: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t527;

    // 0x18118a8e3: sub r15d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x18118a8f7: and edx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x18118a8fc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v14549;

    // 0x18118a904: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v14568;

    // 0x18118a914: and ecx, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x18118a917: and r15d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x18118a937: add r9d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x18118a93d: cmp eax, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x18118a945: cmp r15d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x18118a94b: add r9d, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x18118a951: and r10d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x18118a954: sub r9d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x18118a957: sub r9d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x18118a95a: and r12d, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x18118a96b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x1d;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0x45;
    *(uint8_t*)0x7fff001fede4 = 0xb7;
    *(uint8_t*)0x7fff001fede3 = 0xc;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v14621;

    // 0x18118a976: and edi, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x18118a984: cmp r14d, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x18118a98a: add esi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x18118a98d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t543;

    // 0x18118a99d: cmp r12d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x18118a9ab: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x1f;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0xb2;
    *(uint64_t*)0x7fff001fee40 = v14848;

    // 0x18118a9b6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v14861;

    // 0x18118a9bb: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t545;
    *(uint8_t*)0x7fff001fee7e = t546;
    *(uint8_t*)0x7fff001fee7d = t547;
    *(uint8_t*)0x7fff001fee7c = t548;
    *(uint8_t*)0x7fff001fee7b = t549;
    *(uint8_t*)0x7fff001fee7a = t550;
    *(uint8_t*)0x7fff001fee79 = t551;
    *(uint64_t*)0x7fff001fee78 = v14096;

    // 0x18118a9c7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v14885;

    // 0x18118a9cf: add edx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x18118a9d1: neg edx
    *(bytes<0>*)<sym> = t553;

    // 0x18118a9d3: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t554;

    // 0x18118a9f9: movzx eax, r11b
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x18118aa56: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t557;
    *(uint8_t*)0x7fff001fedae = t558;
    *(uint8_t*)0x7fff001fedad = t559;
    *(uint8_t*)0x7fff001fedac = t560;
    *(uint8_t*)0x7fff001fedab = t561;
    *(uint8_t*)0x7fff001fedaa = t562;
    *(uint8_t*)0x7fff001feda9 = t563;
    *(uint64_t*)0x7fff001feda8 = v15075;

    // 0x18118aadd: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v15253;

    // 0x18118ab01: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t571;
    *(uint8_t*)0x7fff001feee6 = t572;
    *(uint8_t*)0x7fff001feee5 = t573;
    *(uint8_t*)0x7fff001feee4 = t574;
    *(uint8_t*)0x7fff001feee3 = t575;
    *(uint8_t*)0x7fff001feee2 = t576;
    *(uint8_t*)0x7fff001feee1 = t577;
    *(uint64_t*)0x7fff001feee0 = v15290;

    // 0x18118ab62: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t578;
    *(uint8_t*)0x7fff001feefe = t579;
    *(uint8_t*)0x7fff001feefd = t580;
    *(uint8_t*)0x7fff001feefc = t581;
    *(uint8_t*)0x7fff001feefb = t582;
    *(uint8_t*)0x7fff001feefa = t583;
    *(uint8_t*)0x7fff001feef9 = t584;
    *(uint64_t*)0x7fff001feef8 = v15378;

    // 0x18118abbf: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v15584;

    // 0x18118ac6a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v15766;

    // 0x18118ac86: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v15801;

    // 0x18118ac95: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v15820;

    // 0x18118ad13: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x1d;
    *(uint8_t*)0x7fff001fefb6 = 0x77;
    *(uint8_t*)0x7fff001fefb5 = 0x45;
    *(uint8_t*)0x7fff001fefb4 = 0xb7;
    *(uint8_t*)0x7fff001fefb3 = 0xc;
    *(uint8_t*)0x7fff001fefb2 = 0xe1;
    *(uint8_t*)0x7fff001fefb1 = 0x94;
    *(uint64_t*)0x7fff001fefb0 = v15977;

    // 0x18118ad57: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v16042;

    // 0x1803ec9c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec9cd;

    // 0x1803ec9d5: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec9da;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t599;
    *(uint8_t*)0x7fff001feff6 = t600;
    *(uint8_t*)0x7fff001feff5 = t601;
    *(uint8_t*)0x7fff001feff4 = t602;
    *(uint8_t*)0x7fff001feff3 = t603;
    *(uint8_t*)0x7fff001feff2 = t604;
    *(uint8_t*)0x7fff001feff1 = t605;
    *(uint64_t*)0x7fff001feff0 = v16247;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v16251;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v16271;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v16261;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v16267;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf0;
    *(uint64_t*)0x7fff001fefc8 = v16225;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t627;
    *(uint8_t*)0x7fff001fefc6 = t628;
    *(uint8_t*)0x7fff001fefc5 = t629;
    *(uint8_t*)0x7fff001fefc4 = t630;
    *(uint8_t*)0x7fff001fefc3 = t631;
    *(uint8_t*)0x7fff001fefc2 = t632;
    *(uint8_t*)0x7fff001fefc1 = t633;
    *(uint64_t*)0x7fff001fefc0 = v16259;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x49928cb77b978f6c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t634;
    *(uint8_t*)0x49928cb77b978f6c = t634;

    // 0x49928cb77b978f6e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t635;
    *(uint8_t*)0x49928cb77b978f6c = t635;

    // 0x49928cb77b978f70: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t636;
    *(uint8_t*)0x49928cb77b978f6c = t636;

    // 0x49928cb77b978f72: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t637;
    *(uint8_t*)0x49928cb77b978f6c = t637;

    // 0x49928cb77b978f74: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t638;
    *(uint8_t*)0x49928cb77b978f6c = t638;

    // 0x49928cb77b978f76: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t639;
    *(uint8_t*)0x49928cb77b978f6c = t639;

    // 0x49928cb77b978f78: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t640;
    *(uint8_t*)0x49928cb77b978f6c = t640;

    // 0x49928cb77b978f7a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t641;
    *(uint8_t*)0x49928cb77b978f6c = t641;

    // 0x49928cb77b978f7c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t642;
    *(uint8_t*)0x49928cb77b978f6c = t642;

    // 0x49928cb77b978f7e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t643;
    *(uint8_t*)0x49928cb77b978f6c = t643;

    // 0x49928cb77b978f80: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t644;
    *(uint8_t*)0x49928cb77b978f6c = t644;

    // 0x49928cb77b978f82: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t645;
    *(uint8_t*)0x49928cb77b978f6c = t645;

    // 0x49928cb77b978f84: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t646;
    *(uint8_t*)0x49928cb77b978f6c = t646;

    // 0x49928cb77b978f86: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t647;
    *(uint8_t*)0x49928cb77b978f6c = t647;

    // 0x49928cb77b978f88: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t648;
    *(uint8_t*)0x49928cb77b978f6c = t648;

    // 0x49928cb77b978f8a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t649;
    *(uint8_t*)0x49928cb77b978f6c = t649;

    // 0x49928cb77b978f8c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t650;
    *(uint8_t*)0x49928cb77b978f6c = t650;

    // 0x49928cb77b978f8e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t651;
    *(uint8_t*)0x49928cb77b978f6c = t651;

    // 0x49928cb77b978f90: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t652;
    *(uint8_t*)0x49928cb77b978f6c = t652;

    // 0x49928cb77b978f92: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t653;
    *(uint8_t*)0x49928cb77b978f6c = t653;

    // 0x49928cb77b978f94: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t654;
    *(uint8_t*)0x49928cb77b978f6c = t654;

    // 0x49928cb77b978f96: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t655;
    *(uint8_t*)0x49928cb77b978f6c = t655;

    // 0x49928cb77b978f98: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t656;
    *(uint8_t*)0x49928cb77b978f6c = t656;

    // 0x49928cb77b978f9a: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t657;
    *(uint8_t*)0x49928cb77b978f6c = t657;

    // 0x49928cb77b978f9c: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t658;
    *(uint8_t*)0x49928cb77b978f6c = t658;

    // 0x49928cb77b978f9e: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t659;
    *(uint8_t*)0x49928cb77b978f6c = t659;

    // 0x49928cb77b978fa0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t660;
    *(uint8_t*)0x49928cb77b978f6c = t660;

    // 0x49928cb77b978fa2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t661;
    *(uint8_t*)0x49928cb77b978f6c = t661;

    // 0x49928cb77b978fa4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t662;
    *(uint8_t*)0x49928cb77b978f6c = t662;

    // 0x49928cb77b978fa6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t663;
    *(uint8_t*)0x49928cb77b978f6c = t663;

    // 0x49928cb77b978fa8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t664;
    *(uint8_t*)0x49928cb77b978f6c = t664;

    // 0x49928cb77b978faa: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t665;
    *(uint8_t*)0x49928cb77b978f6c = t665;

    // 0x49928cb77b978fac: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t666;
    *(uint8_t*)0x49928cb77b978f6c = t666;

    // 0x49928cb77b978fae: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t667;
    *(uint8_t*)0x49928cb77b978f6c = t667;

    // 0x49928cb77b978fb0: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t668;
    *(uint8_t*)0x49928cb77b978f6c = t668;

    // 0x49928cb77b978fb2: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t669;
    *(uint8_t*)0x49928cb77b978f6c = t669;

    // 0x49928cb77b978fb4: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t670;
    *(uint8_t*)0x49928cb77b978f6c = t670;

    // 0x49928cb77b978fb6: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t671;
    *(uint8_t*)0x49928cb77b978f6c = t671;

    // 0x49928cb77b978fb8: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t672;
    *(uint8_t*)0x49928cb77b978f6c = t672;

    // 0x49928cb77b978fba: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t673;
    *(uint8_t*)0x49928cb77b978f6c = t673;

    // 0x49928cb77b978fbc: add byte ptr [rax], al
    *(uint8_t*)0x49928cb77b978f6c = t674;
    *(uint8_t*)0x49928cb77b978f6c = t674;
```
