# Devirtualized pseudocode — chain bdll_180409064

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409064` |
| seed | `0x85a4ebe63bb07cd3` |
| insns_emulated | `4000` |
| expected_insns | `939` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db680cfd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2885 |
| raw mem_writes | 5045 |
| stmts after lifting | 6440 |
| constant-only writes before fold | 3891 |
| constant-only writes after fold  | 3891 |
| byte-stores coalesced | 338 |
| stmts killed by DCE | 3329 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db680cff
```

## CSE common sub-expressions

```
    t1 = (v3347 & v3345)
    t2 = (0x8 + v3343)
    t3 = (v3345 & v3356)
    t4 = (v3365 >> 0x28)
    t5 = zext<?>(v3382)
    t6 = (v3383 << 0x28)
    t7 = (v3358 + v3400)
    t8 = (v3408 + v3391)
    t9 = (v3416 - v2792)
   t10 = (v3424 - v3318)
   t11 = zext<?>(v3640)
   t12 = zext<?>(v3643)
   t13 = zext<?>(v3651)
   t14 = zext<?>(v3656)
   t15 = (v3664 >> 0x15)
   t16 = zext<?>(v3673)
   t17 = zext<?>(v3676)
   t18 = zext<?>(v3692)
   t19 = (v3693 << 0x15)
   t20 = (v3657 | v3703)
   t21 = zext<?>(v3717)
   t22 = (v3725 >> 0x2a)
   t23 = zext<?>(v3734)
   t24 = zext<?>(v3737)
   t25 = zext<?>(v3753)
   t26 = (v3754 << 0x2a)
   t27 = (v3710 & v3771)
   t28 = (v3773 | v3764)
   t29 = zext<?>(v3787)
   t30 = (v3795 >> 0x3f)
   t31 = concat(0x3ffffffff, (((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x3ffffffff, ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797)))
   t33 = zext<?>(v3822)
   t34 = (v3823 << 0x3f)
   t35 = ((extract<0:0>((v3780 >> 0x3f)) == 0) ? v3780 : (v3780 & (v3780 - 0x8000000000000000)))
   t36 = (v3833 | v3825)
   t37 = (v3846 & v3842)
   t38 = (v3356 & v3842)
   t39 = (v3343 >> 0x25)
   t40 = zext<?>(v3877)
   t41 = (v3878 << 0x25)
   t42 = (v3886 | v3855)
   t43 = (v3893 - v3835)
   t44 = (v3910 + v3835)
   t45 = (v3941 - v3914)
   t46 = (v3933 + v3943)
   t47 = zext<?>(v3967)
   t48 = zext<?>(v3970)
   t49 = zext<?>(v3978)
   t50 = (v3986 >> 0x1e)
   t51 = zext<?>(v4006)
   t52 = zext<?>(v4009)
   t53 = zext<?>(v4025)
   t54 = zext<?>(v4034)
   t55 = (v4026 << 0x1e)
   t56 = (v3979 | v4042)
   t57 = (v4056 >> 0x3c)
   t58 = concat(extract<63:8>(v4058), (extract<7:0>(v4058) + zext<?>(v4067)))
   t59 = (v4217 & v4049)
   t60 = zext<?>(v4227)
   t61 = (v4228 << 0x3c)
   t62 = (v4219 - v3914)
   t63 = (v4237 + v4230)
   t64 = concat(extract<63:8>(v4857), 0x1)
   t65 = concat(extract<63:8>(v4857), 0x0)
   t66 = -(v4982)
   t67 = (v5039 - v5026)
   t68 = (v5085 + v5077)
   t69 = (v6552 - v6550)
   t70 = (v6572 - v6550)
   t71 = (v6595 + v6587)
   t72 = (v7102 - v7094)
   t73 = (v7118 - v7094)
   t74 = (v7258 - v7260)
   t75 = (v7276 - v7260)
   t76 = (v7787 * v7785)
   t77 = (v7793 >> 0x20)
   t78 = (v7802 >> 0x3c)
   t79 = (v7795 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
   t80 = (v8843 ^ v7847)
   t81 = (v10646 & v10648)
   t82 = (0x8 + v10644)
   t83 = (v10657 & v10648)
   t84 = (v10666 >> 0x23)
   t85 = zext<?>(v10683)
   t86 = (v10684 << 0x23)
   t87 = (v10659 - v10692)
   t88 = (v10707 + v10700)
   t89 = zext<?>(v10729)
   t90 = zext<?>(v10732)
   t91 = (v10740 >> 0x1d)
   t92 = concat(0x0, ((v10760 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v10768)
   t94 = (v10777 << 0x1d)
   t95 = (v10733 | v10779)
   t96 = (v10793 >> 0x3a)
   t97 = concat(0xbd60b1b1b7bca8, ((v10807 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((v10760 == 1) ? 0x1 : 0x0) & ((v10807 == 1) ? 0x1 : 0x0)))
   t99 = concat(0x0, ((((v10760 == 1) ? 0x1 : 0x0) & ((v10807 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10795)))
  t100 = (v10826 & v10786)
  t101 = zext<?>(v10836)
  t102 = (v10837 << 0x3a)
  t103 = (v10828 - v10692)
  t104 = (v10846 + v10839)
  t105 = (v10854 - v10725)
  t106 = (v10725 + v10692)
  t107 = -(v12635)
  t108 = (v12631 - v12635)
  t109 = (v12663 - v12659)
  t110 = (v12681 - v12635)
  t111 = (v12719 - v12659)
  t112 = (v12705 + v12659)
  t113 = (v12798 - v12796)
  t114 = (v12796 + v12812)
  t115 = (v12824 - v12816)
  t116 = (v12812 + v12834)
  t117 = (v12800 - v12838)
  t118 = -(v12816)
  t119 = (v12870 - v12834)
  t120 = (v12834 + v12816)
  t121 = (v13347 - v13341)
  t122 = (v13319 - v13341)
  t123 = (v13369 - v13365)
  t124 = (v13387 - v13341)
  t125 = (v13425 - v13365)
  t126 = (v13411 + v13365)
  t127 = (v13484 - v13482)
  t128 = (v13980 * v13978)
  t129 = (v13986 >> 0x20)
  t130 = (v13995 >> 0x3c)
  t131 = (v13988 >> (zext<64>(extract<7:0>(v13997)) & 0x3f))
  t132 = (v15341 & v15339)
  t133 = (0x8 + v15337)
  t134 = (v15339 & v15350)
  t135 = (v15359 >> 0x28)
  t136 = zext<?>(v15376)
  t137 = (v15377 << 0x28)
  t138 = (v15352 + v15394)
  t139 = (v15402 + v15385)
  t140 = (v15410 - v14786)
  t141 = (v15418 - v15312)
  t142 = (v15487 - v15434)
  t143 = (v15503 + v15434)
  t144 = (v15519 + v15527)
  t145 = zext<?>(v15634)
  t146 = zext<?>(v15637)
  t147 = zext<?>(v15645)
  t148 = zext<?>(v15650)
  t149 = (v15658 >> 0x15)
  t150 = zext<?>(v15667)
  t151 = zext<?>(v15670)
  t152 = zext<?>(v15686)
  t153 = (v15687 << 0x15)
  t154 = (v15651 | v15697)
  t155 = zext<?>(v15711)
  t156 = (v15719 >> 0x2a)
  t157 = zext<?>(v15728)
  t158 = zext<?>(v15731)
  t159 = zext<?>(v15747)
  t160 = (v15748 << 0x2a)
  t161 = (v15704 & v15765)
  t162 = (v15767 | v15758)
  t163 = zext<?>(v15781)
  t164 = (v15789 >> 0x3f)
  t165 = concat(0x3ffffffff, (((~(v15800) & ~(v15804)) == 1) ? 0x1 : 0x0))
  t166 = concat(0x3ffffffff, ((((~(v15800) & ~(v15804)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15791)))
  t167 = zext<?>(v15816)
  t168 = (v15817 << 0x3f)
  t169 = ((extract<0:0>((v15774 >> 0x3f)) == 0) ? v15774 : (v15774 & (v15774 - 0x8000000000000000)))
  t170 = (v15827 | v15819)
  t171 = (v15840 & v15836)
  t172 = (v15350 & v15836)
  t173 = (v15337 >> 0x25)
  t174 = zext<?>(v15871)
  t175 = (v15872 << 0x25)
  t176 = (v15880 | v15849)
  t177 = (v15887 - v15829)
  t178 = (v15904 + v15829)
  t179 = (v15935 - v15908)
  t180 = (v15927 + v15937)
  t181 = zext<?>(v15961)
  t182 = zext<?>(v15964)
  t183 = zext<?>(v15972)
  t184 = (v15980 >> 0x1e)
  t185 = zext<?>(v16000)
  t186 = zext<?>(v16003)
  t187 = zext<?>(v16019)
  t188 = zext<?>(v16028)
  t189 = (v16020 << 0x1e)
  t190 = (v15973 | v16036)
  t191 = (v16050 >> 0x3c)
  t192 = concat(extract<63:8>(v16052), (extract<7:0>(v16052) + zext<?>(v16061)))
  t193 = (v16211 & v16043)
  t194 = zext<?>(v16221)
  t195 = (v16222 << 0x3c)
  t196 = (v16213 - v15908)
  t197 = (v16231 + v16224)
  t198 = (v15908 + v15955)
  t199 = (v16239 - v15955)
  t200 = zext<?>(v16431)
  t201 = zext<?>(v16436)
  t202 = zext<?>(v16445)
  t203 = zext<?>(v16448)
  t204 = zext<?>(v16459)
  t205 = zext<?>(v16467)
  t206 = (v16477 >> 0x15)
  t207 = (v16497 >> 0x15)
  t208 = concat(0x0, (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((v16546 == 0) ? 0x1 : 0x0))
  t210 = zext<?>(v16550)
  t211 = zext<?>(v16561)
  t212 = zext<?>(v16570)
  t213 = (v16571 << 0x15)
  t214 = (v16468 | v16581)
  t215 = zext<?>(v16595)
  t216 = (v16603 >> 0x2a)
  t217 = (v16434 >> 0x2a)
  t218 = zext<?>(v16619)
  t219 = zext<?>(v16628)
  t220 = zext<?>(v16637)
  t221 = concat(0x0, (((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, ((v16674 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v16689)
  t224 = zext<?>(v16692)
  t225 = zext<?>(v16700)
  t226 = concat(0x0, ((v16727 == 0) ? 0x1 : 0x0))
  t227 = concat(0x0, ((v16727 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v16733)
  t229 = (v16588 & v16742)
  t230 = zext<?>(v16751)
  t231 = zext<?>(v16754)
  t232 = zext<?>(v16762)
  t233 = zext<?>(v16772)
  t234 = zext<?>(v16781)
  t235 = (v16782 << 0x2a)
  t236 = (v16744 | v16792)
  t237 = (v16806 >> 0x3f)
  t238 = (v16815 >> 0x3f)
  t239 = zext<?>(v16831)
  t240 = zext<?>(v16842)
  t241 = zext<?>(v16850)
  t242 = zext<?>(v16859)
  t243 = concat(0x1fff, (((~(v16869) & ~(v16873)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0)))
  t245 = concat(0x0, ((((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0) | (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0))))
  t246 = concat(extract<63:8>(v16877), ((v16900 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v16877), (((v16900 == 1) ? 0x1 : 0x0) & ((((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0) | (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0)))))
  t248 = concat(0x0, (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0)))
  t249 = concat(0x0, (((v16727 == 0) ? 0x1 : 0x0) | (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0))))
  t250 = concat(extract<63:8>(v16877), ((((v16900 == 1) ? 0x1 : 0x0) & ((((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0) | (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0)))) | (((~(v16869) & ~(v16873)) == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v16860), ((v16937 == 0) ? 0x1 : 0x0))
  t252 = concat(0x1fff, ((v16937 == 1) ? 0x1 : 0x0))
  t253 = concat(0x1fff, (((v16937 == 1) ? 0x1 : 0x0) & (((v16727 == 0) ? 0x1 : 0x0) | (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0)))))
  t254 = concat(0x1fff, ((((v16937 == 1) ? 0x1 : 0x0) & (((v16727 == 0) ? 0x1 : 0x0) | (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0)))) | ((v16937 == 0) ? 0x1 : 0x0)))
  t255 = concat(0x1fff, (((((v16937 == 1) ? 0x1 : 0x0) & (((v16727 == 0) ? 0x1 : 0x0) | (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0)))) | ((v16937 == 0) ? 0x1 : 0x0)) ^ ((((v16900 == 1) ? 0x1 : 0x0) & ((((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0) | (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0)))) | (((~(v16869) & ~(v16873)) == 1) ? 0x1 : 0x0))))
  t256 = zext<?>(v16972)
  t257 = (v16973 << 0x3f)
  t258 = ((extract<0:0>((v16799 >> 0x3f)) == 0) ? v16799 : (v16799 & (v16799 - 0x8000000000000000)))
  t259 = (v16983 | v16975)
  t260 = (v16992 - v16985)
  t261 = -(v16985)
  t262 = (v17010 - v17004)
  t263 = (v17054 - v16985)
  t264 = (v17061 - v17048)
  t265 = (v17048 + v16985)
  t266 = (v17077 + v17087)
  t267 = (v17069 - v17087)
  t268 = (v17107 + v17099)
  t269 = (v17159 + v17091)
  t270 = (v18574 - v18572)
  t271 = (v18594 - v18572)
  t272 = (v18617 + v18609)
  t273 = (v18641 - v18633)
  t274 = -(v18850)
  t275 = (v18860 + v18655)
  t276 = (v18864 + v18572)
  t277 = -(v18951)
  t278 = (v18975 + v18951)
  t279 = (v18983 - v19025)
  t280 = -(v19061)
  t281 = (v19077 + v19053)
  t282 = (v19100 - v19102)
  t283 = (v19112 + v19102)
  t284 = (v19124 - v19116)
  t285 = (v19140 - v19116)
  t286 = (v19126 - v19162)
  t287 = (v19162 + v19116)
  t288 = (v19180 - v19116)
  t289 = (v19182 + v18908)
  t290 = (v19198 - v19158)
  t291 = (v19234 + v19226)
  t292 = (v19244 + v19218)
  t293 = (v19280 - v19282)
  t294 = (v19298 - v19282)
  t295 = (v19282 + v19320)
  t296 = (v19284 - v19320)
  t297 = -(v19356)
  t298 = (v19372 + v19348)
  t299 = -(v19404)
  t300 = (v19418 - v19414)
  t301 = (v19404 + v19414)
  t302 = (v19406 - v19414)
  t303 = (v19439 + v19428)
  t304 = (v19447 - v19428)
  t305 = (v19471 + v19455)
  t306 = (v19809 * v19807)
  t307 = (v19815 >> 0x20)
  t308 = (v19824 >> 0x3c)
  t309 = (v19817 >> (zext<64>(extract<7:0>(v19826)) & 0x3f))
  t310 = (v19811 ^ v19833)
  t311 = (v19871 * v19807)
  t312 = (v19878 ^ v19645)
  t313 = (v19933 * v19882)
  t314 = (v19939 ^ v19935)
  t315 = zext<?>(v19961)
  t316 = (v19971 * v19882)
  t317 = (v19977 ^ v19973)
  t318 = (((v20005 | v20009) == 1) ? v19923 : v19995)
  t319 = (((~(v20026) & ~(v20030)) == 1) ? v19979 : v20022)
  t320 = (v20034 * v19882)
  t321 = (v20040 ^ v19645)
  t322 = (v20053 ^ v20036)
  t323 = (v20067 * v19882)
  t324 = (v20073 - v20069)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2050)
  t333 = extract<55:48>(v2050)
  t334 = extract<47:40>(v2050)
  t335 = extract<39:32>(v2050)
  t336 = extract<31:24>(v2050)
  t337 = extract<23:16>(v2050)
  t338 = extract<15:8>(v2050)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2048)
  t347 = extract<55:48>(v2048)
  t348 = extract<47:40>(v2048)
  t349 = extract<39:32>(v2048)
  t350 = extract<31:24>(v2048)
  t351 = extract<23:16>(v2048)
  t352 = extract<15:8>(v2048)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2054)
  t368 = extract<55:48>(v2054)
  t369 = extract<47:40>(v2054)
  t370 = extract<39:32>(v2054)
  t371 = extract<31:24>(v2054)
  t372 = extract<23:16>(v2054)
  t373 = extract<15:8>(v2054)
  t374 = extract<63:56>(v2051)
  t375 = extract<55:48>(v2051)
  t376 = extract<47:40>(v2051)
  t377 = extract<39:32>(v2051)
  t378 = extract<31:24>(v2051)
  t379 = extract<23:16>(v2051)
  t380 = extract<15:8>(v2051)
  t381 = extract<63:56>(v2247)
  t382 = extract<55:48>(v2247)
  t383 = extract<47:40>(v2247)
  t384 = extract<39:32>(v2247)
  t385 = extract<31:24>(v2247)
  t386 = extract<23:16>(v2247)
  t387 = extract<15:8>(v2247)
  t388 = extract<63:56>(v2058)
  t389 = extract<55:48>(v2058)
  t390 = extract<47:40>(v2058)
  t391 = extract<39:32>(v2058)
  t392 = extract<31:24>(v2058)
  t393 = extract<23:16>(v2058)
  t394 = extract<15:8>(v2058)
  t395 = extract<63:56>(v2053)
  t396 = extract<55:48>(v2053)
  t397 = extract<47:40>(v2053)
  t398 = extract<39:32>(v2053)
  t399 = extract<31:24>(v2053)
  t400 = extract<23:16>(v2053)
  t401 = extract<15:8>(v2053)
  t402 = extract<63:56>(v2057)
  t403 = extract<55:48>(v2057)
  t404 = extract<47:40>(v2057)
  t405 = extract<39:32>(v2057)
  t406 = extract<31:24>(v2057)
  t407 = extract<23:16>(v2057)
  t408 = extract<15:8>(v2057)
  t409 = (v3358 - v3349)
  t410 = (extract<31:0>(v3367) + zext<?>(v3376))
  t411 = extract<31:0>(v3343)
  t412 = (v3640 & 0x1fffff)
  t413 = extract<31:0>((0x8 + v3343))
  t414 = (v3651 & 0x1fffff)
  t415 = extract<31:0>(v3666)
  t416 = (v3673 & 0x1fffff)
  t417 = (v3656 - v3643)
  t418 = (extract<31:0>(v3666) + zext<?>(v3686))
  t419 = (v3692 & 0x1fffff)
  t420 = extract<31:0>(v3727)
  t421 = (v3734 & 0x1fffff)
  t422 = (v3717 - v3676)
  t423 = (extract<31:0>(v3727) + zext<?>(v3747))
  t424 = (v3753 & 0x1fffff)
  t425 = (v3737 - v3787)
  t426 = ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797))
  t427 = zext<?>(v3821)
  t428 = (v3855 - v3848)
  t429 = (extract<31:0>(v3862) + zext<?>(v3871))
  t430 = extract<31:0>(v3844)
  t431 = (v3967 & 0x3fffffff)
  t432 = (v3651 & 0x3fffffff)
  t433 = extract<63:56>(v3844)
  t434 = extract<55:48>(v3844)
  t435 = extract<47:40>(v3844)
  t436 = extract<39:32>(v3844)
  t437 = extract<31:24>(v3844)
  t438 = extract<23:16>(v3844)
  t439 = extract<15:8>(v3844)
  t440 = extract<31:0>(v3999)
  t441 = (v4006 & 0x3fffffff)
  t442 = (v3978 - v3970)
  t443 = (extract<31:0>(v3999) + zext<?>(v4019))
  t444 = (0x3fffffff & v4025)
  t445 = (v4034 - v4009)
  t446 = extract<63:56>(v4086)
  t447 = extract<55:48>(v4086)
  t448 = extract<47:40>(v4086)
  t449 = extract<39:32>(v4086)
  t450 = extract<31:24>(v4086)
  t451 = extract<23:16>(v4086)
  t452 = extract<15:8>(v4086)
  t453 = extract<63:56>(v4099)
  t454 = extract<55:48>(v4099)
  t455 = extract<47:40>(v4099)
  t456 = extract<39:32>(v4099)
  t457 = extract<31:24>(v4099)
  t458 = extract<23:16>(v4099)
  t459 = extract<15:8>(v4099)
  t460 = extract<63:56>(v4112)
  t461 = extract<55:48>(v4112)
  t462 = extract<47:40>(v4112)
  t463 = extract<39:32>(v4112)
  t464 = extract<31:24>(v4112)
  t465 = extract<23:16>(v4112)
  t466 = extract<15:8>(v4112)
  t467 = extract<63:56>(v4125)
  t468 = extract<55:48>(v4125)
  t469 = extract<47:40>(v4125)
  t470 = extract<39:32>(v4125)
  t471 = extract<31:24>(v4125)
  t472 = extract<23:16>(v4125)
  t473 = extract<15:8>(v4125)
  t474 = extract<63:56>(v4138)
  t475 = extract<55:48>(v4138)
  t476 = extract<47:40>(v4138)
  t477 = extract<39:32>(v4138)
  t478 = extract<31:24>(v4138)
  t479 = extract<23:16>(v4138)
  t480 = extract<15:8>(v4138)
  t481 = extract<63:56>(v4151)
  t482 = extract<55:48>(v4151)
  t483 = extract<47:40>(v4151)
  t484 = extract<39:32>(v4151)
  t485 = extract<31:24>(v4151)
  t486 = extract<23:16>(v4151)
  t487 = extract<15:8>(v4151)
  t488 = extract<63:56>(v4177)
  t489 = extract<55:48>(v4177)
  t490 = extract<47:40>(v4177)
  t491 = extract<39:32>(v4177)
  t492 = extract<31:24>(v4177)
  t493 = extract<23:16>(v4177)
  t494 = extract<15:8>(v4177)
  t495 = (extract<7:0>(v4058) + zext<?>(v4067))
  t496 = zext<?>(v4226)
  t497 = extract<63:56>(v4253)
  t498 = extract<55:48>(v4253)
  t499 = extract<47:40>(v4253)
  t500 = extract<39:32>(v4253)
  t501 = extract<31:24>(v4253)
  t502 = extract<23:16>(v4253)
  t503 = extract<15:8>(v4253)
  t504 = extract<63:56>(v5141)
  t505 = extract<55:48>(v5141)
  t506 = extract<47:40>(v5141)
  t507 = extract<39:32>(v5141)
  t508 = extract<31:24>(v5141)
  t509 = extract<23:16>(v5141)
  t510 = extract<15:8>(v5141)
  t511 = extract<63:56>(v6850)
  t512 = extract<55:48>(v6850)
  t513 = extract<47:40>(v6850)
  t514 = extract<39:32>(v6850)
  t515 = extract<31:24>(v6850)
  t516 = extract<23:16>(v6850)
  t517 = extract<15:8>(v6850)
  t518 = extract<63:56>(v7354)
  t519 = extract<55:48>(v7354)
  t520 = extract<47:40>(v7354)
  t521 = extract<39:32>(v7354)
  t522 = extract<31:24>(v7354)
  t523 = extract<23:16>(v7354)
  t524 = extract<15:8>(v7354)
  t525 = extract<63:56>(v7621)
  t526 = extract<55:48>(v7621)
  t527 = extract<47:40>(v7621)
  t528 = extract<39:32>(v7621)
  t529 = extract<31:24>(v7621)
  t530 = extract<23:16>(v7621)
  t531 = extract<15:8>(v7621)
  t532 = extract<63:56>(v7641)
  t533 = extract<55:48>(v7641)
  t534 = extract<47:40>(v7641)
  t535 = extract<39:32>(v7641)
  t536 = extract<31:24>(v7641)
  t537 = extract<23:16>(v7641)
  t538 = extract<15:8>(v7641)
  t539 = extract<63:56>(v7637)
  t540 = extract<55:48>(v7637)
  t541 = extract<47:40>(v7637)
  t542 = extract<39:32>(v7637)
  t543 = extract<31:24>(v7637)
  t544 = extract<23:16>(v7637)
  t545 = extract<15:8>(v7637)
  t546 = extract<63:56>(v7595)
  t547 = extract<55:48>(v7595)
  t548 = extract<47:40>(v7595)
  t549 = extract<39:32>(v7595)
  t550 = extract<31:24>(v7595)
  t551 = extract<23:16>(v7595)
  t552 = extract<15:8>(v7595)
  t553 = extract<63:56>(v7651)
  t554 = extract<55:48>(v7651)
  t555 = extract<47:40>(v7651)
  t556 = extract<39:32>(v7651)
  t557 = extract<31:24>(v7651)
  t558 = extract<23:16>(v7651)
  t559 = extract<15:8>(v7651)
  t560 = extract<63:56>(v7629)
  t561 = extract<55:48>(v7629)
  t562 = extract<47:40>(v7629)
  t563 = extract<39:32>(v7629)
  t564 = extract<31:24>(v7629)
  t565 = extract<23:16>(v7629)
  t566 = extract<15:8>(v7629)
  t567 = extract<63:56>(v7841)
  t568 = extract<55:48>(v7841)
  t569 = extract<47:40>(v7841)
  t570 = extract<39:32>(v7841)
  t571 = extract<31:24>(v7841)
  t572 = extract<23:16>(v7841)
  t573 = extract<15:8>(v7841)
  t574 = extract<63:56>(v7811)
  t575 = extract<55:48>(v7811)
  t576 = extract<47:40>(v7811)
  t577 = extract<39:32>(v7811)
  t578 = extract<31:24>(v7811)
  t579 = extract<23:16>(v7811)
  t580 = extract<15:8>(v7811)
  t581 = extract<63:56>(v7835)
  t582 = extract<55:48>(v7835)
  t583 = extract<47:40>(v7835)
  t584 = extract<39:32>(v7835)
  t585 = extract<31:24>(v7835)
  t586 = extract<23:16>(v7835)
  t587 = extract<15:8>(v7835)
  t588 = extract<63:56>(v7804)
  t589 = extract<55:48>(v7804)
  t590 = extract<47:40>(v7804)
  t591 = extract<39:32>(v7804)
  t592 = extract<31:24>(v7804)
  t593 = extract<23:16>(v7804)
  t594 = extract<15:8>(v7804)
  t595 = extract<63:56>(v7853)
  t596 = extract<55:48>(v7853)
  t597 = extract<47:40>(v7853)
  t598 = extract<39:32>(v7853)
  t599 = extract<31:24>(v7853)
  t600 = extract<23:16>(v7853)
  t601 = extract<15:8>(v7853)
  t602 = extract<63:56>(v7623)
  t603 = extract<55:48>(v7623)
  t604 = extract<47:40>(v7623)
  t605 = extract<39:32>(v7623)
  t606 = extract<31:24>(v7623)
  t607 = extract<23:16>(v7623)
  t608 = extract<15:8>(v7623)
  t609 = extract<63:56>(v8048)
  t610 = extract<55:48>(v8048)
  t611 = extract<47:40>(v8048)
  t612 = extract<39:32>(v8048)
  t613 = extract<31:24>(v8048)
  t614 = extract<23:16>(v8048)
  t615 = extract<15:8>(v8048)
  t616 = extract<63:56>(v7844)
  t617 = extract<55:48>(v7844)
  t618 = extract<47:40>(v7844)
  t619 = extract<39:32>(v7844)
  t620 = extract<31:24>(v7844)
  t621 = extract<23:16>(v7844)
  t622 = extract<15:8>(v7844)
  t623 = extract<63:56>(v7850)
  t624 = extract<55:48>(v7850)
  t625 = extract<47:40>(v7850)
  t626 = extract<39:32>(v7850)
  t627 = extract<31:24>(v7850)
  t628 = extract<23:16>(v7850)
  t629 = extract<15:8>(v7850)
  t630 = extract<63:56>(v7838)
  t631 = extract<55:48>(v7838)
  t632 = extract<47:40>(v7838)
  t633 = extract<39:32>(v7838)
  t634 = extract<31:24>(v7838)
  t635 = extract<23:16>(v7838)
  t636 = extract<15:8>(v7838)
  t637 = extract<63:56>(v8649)
  t638 = extract<55:48>(v8649)
  t639 = extract<47:40>(v8649)
  t640 = extract<39:32>(v8649)
  t641 = extract<31:24>(v8649)
  t642 = extract<23:16>(v8649)
  t643 = extract<15:8>(v8649)
  t644 = extract<63:56>(v8776)
  t645 = extract<55:48>(v8776)
  t646 = extract<47:40>(v8776)
  t647 = extract<39:32>(v8776)
  t648 = extract<31:24>(v8776)
  t649 = extract<23:16>(v8776)
  t650 = extract<15:8>(v8776)
  t651 = extract<63:56>(v8845)
  t652 = extract<55:48>(v8845)
  t653 = extract<47:40>(v8845)
  t654 = extract<39:32>(v8845)
  t655 = extract<31:24>(v8845)
  t656 = extract<23:16>(v8845)
  t657 = extract<15:8>(v8845)
  t658 = extract<63:56>(v8863)
  t659 = extract<55:48>(v8863)
  t660 = extract<47:40>(v8863)
  t661 = extract<39:32>(v8863)
  t662 = extract<31:24>(v8863)
  t663 = extract<23:16>(v8863)
  t664 = extract<15:8>(v8863)
  t665 = extract<63:56>(v8902)
  t666 = extract<55:48>(v8902)
  t667 = extract<47:40>(v8902)
  t668 = extract<39:32>(v8902)
  t669 = extract<31:24>(v8902)
  t670 = extract<23:16>(v8902)
  t671 = extract<15:8>(v8902)
  t672 = extract<63:56>(v8915)
  t673 = extract<55:48>(v8915)
  t674 = extract<47:40>(v8915)
  t675 = extract<39:32>(v8915)
  t676 = extract<31:24>(v8915)
  t677 = extract<23:16>(v8915)
  t678 = extract<15:8>(v8915)
  t679 = extract<63:56>(v8928)
  t680 = extract<55:48>(v8928)
  t681 = extract<47:40>(v8928)
  t682 = extract<39:32>(v8928)
  t683 = extract<31:24>(v8928)
  t684 = extract<23:16>(v8928)
  t685 = extract<15:8>(v8928)
  t686 = extract<63:56>(v8941)
  t687 = extract<55:48>(v8941)
  t688 = extract<47:40>(v8941)
  t689 = extract<39:32>(v8941)
  t690 = extract<31:24>(v8941)
  t691 = extract<23:16>(v8941)
  t692 = extract<15:8>(v8941)
  t693 = (v10659 - v10650)
  t694 = (extract<31:0>(v10668) + zext<?>(v10677))
  t695 = extract<31:0>((0x8 + v10644))
  t696 = (v10729 & 0x1fffffff)
  t697 = (v10732 - 0x8)
  t698 = (extract<31:0>(v10744) + extract<31:0>(v10766))
  t699 = (v10768 & 0x1fffffff)
  t700 = ((((v10760 == 1) ? 0x1 : 0x0) & ((v10807 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10795))
  t701 = zext<?>(v10835)
  t702 = extract<63:56>(v12762)
  t703 = extract<55:48>(v12762)
  t704 = extract<47:40>(v12762)
  t705 = extract<39:32>(v12762)
  t706 = extract<31:24>(v12762)
  t707 = extract<23:16>(v12762)
  t708 = extract<15:8>(v12762)
  t709 = extract<63:56>(v12917)
  t710 = extract<55:48>(v12917)
  t711 = extract<47:40>(v12917)
  t712 = extract<39:32>(v12917)
  t713 = extract<31:24>(v12917)
  t714 = extract<23:16>(v12917)
  t715 = extract<15:8>(v12917)
  t716 = extract<63:56>(v13463)
  t717 = extract<55:48>(v13463)
  t718 = extract<47:40>(v13463)
  t719 = extract<39:32>(v13463)
  t720 = extract<31:24>(v13463)
  t721 = extract<23:16>(v13463)
  t722 = extract<15:8>(v13463)
  t723 = extract<63:56>(v13498)
  t724 = extract<55:48>(v13498)
  t725 = extract<47:40>(v13498)
  t726 = extract<39:32>(v13498)
  t727 = extract<31:24>(v13498)
  t728 = extract<23:16>(v13498)
  t729 = extract<15:8>(v13498)
  t730 = extract<63:56>(v13805)
  t731 = extract<55:48>(v13805)
  t732 = extract<47:40>(v13805)
  t733 = extract<39:32>(v13805)
  t734 = extract<31:24>(v13805)
  t735 = extract<23:16>(v13805)
  t736 = extract<15:8>(v13805)
  t737 = extract<63:56>(v13825)
  t738 = extract<55:48>(v13825)
  t739 = extract<47:40>(v13825)
  t740 = extract<39:32>(v13825)
  t741 = extract<31:24>(v13825)
  t742 = extract<23:16>(v13825)
  t743 = extract<15:8>(v13825)
  t744 = extract<63:56>(v13821)
  t745 = extract<55:48>(v13821)
  t746 = extract<47:40>(v13821)
  t747 = extract<39:32>(v13821)
  t748 = extract<31:24>(v13821)
  t749 = extract<23:16>(v13821)
  t750 = extract<15:8>(v13821)
  t751 = extract<63:56>(v13779)
  t752 = extract<55:48>(v13779)
  t753 = extract<47:40>(v13779)
  t754 = extract<39:32>(v13779)
  t755 = extract<31:24>(v13779)
  t756 = extract<23:16>(v13779)
  t757 = extract<15:8>(v13779)
  t758 = extract<63:56>(v13835)
  t759 = extract<55:48>(v13835)
  t760 = extract<47:40>(v13835)
  t761 = extract<39:32>(v13835)
  t762 = extract<31:24>(v13835)
  t763 = extract<23:16>(v13835)
  t764 = extract<15:8>(v13835)
  t765 = extract<63:56>(v13813)
  t766 = extract<55:48>(v13813)
  t767 = extract<47:40>(v13813)
  t768 = extract<39:32>(v13813)
  t769 = extract<31:24>(v13813)
  t770 = extract<23:16>(v13813)
  t771 = extract<15:8>(v13813)
  t772 = extract<63:56>(v14034)
  t773 = extract<55:48>(v14034)
  t774 = extract<47:40>(v14034)
  t775 = extract<39:32>(v14034)
  t776 = extract<31:24>(v14034)
  t777 = extract<23:16>(v14034)
  t778 = extract<15:8>(v14034)
  t779 = extract<63:56>(v14004)
  t780 = extract<55:48>(v14004)
  t781 = extract<47:40>(v14004)
  t782 = extract<39:32>(v14004)
  t783 = extract<31:24>(v14004)
  t784 = extract<23:16>(v14004)
  t785 = extract<15:8>(v14004)
  t786 = extract<63:56>(v14028)
  t787 = extract<55:48>(v14028)
  t788 = extract<47:40>(v14028)
  t789 = extract<39:32>(v14028)
  t790 = extract<31:24>(v14028)
  t791 = extract<23:16>(v14028)
  t792 = extract<15:8>(v14028)
  t793 = extract<63:56>(v13997)
  t794 = extract<55:48>(v13997)
  t795 = extract<47:40>(v13997)
  t796 = extract<39:32>(v13997)
  t797 = extract<31:24>(v13997)
  t798 = extract<23:16>(v13997)
  t799 = extract<15:8>(v13997)
  t800 = extract<63:56>(v14046)
  t801 = extract<55:48>(v14046)
  t802 = extract<47:40>(v14046)
  t803 = extract<39:32>(v14046)
  t804 = extract<31:24>(v14046)
  t805 = extract<23:16>(v14046)
  t806 = extract<15:8>(v14046)
  t807 = extract<63:56>(v13976)
  t808 = extract<55:48>(v13976)
  t809 = extract<47:40>(v13976)
  t810 = extract<39:32>(v13976)
  t811 = extract<31:24>(v13976)
  t812 = extract<23:16>(v13976)
  t813 = extract<15:8>(v13976)
  t814 = extract<63:56>(v14241)
  t815 = extract<55:48>(v14241)
  t816 = extract<47:40>(v14241)
  t817 = extract<39:32>(v14241)
  t818 = extract<31:24>(v14241)
  t819 = extract<23:16>(v14241)
  t820 = extract<15:8>(v14241)
  t821 = extract<63:56>(v14037)
  t822 = extract<55:48>(v14037)
  t823 = extract<47:40>(v14037)
  t824 = extract<39:32>(v14037)
  t825 = extract<31:24>(v14037)
  t826 = extract<23:16>(v14037)
  t827 = extract<15:8>(v14037)
  t828 = extract<63:56>(v14043)
  t829 = extract<55:48>(v14043)
  t830 = extract<47:40>(v14043)
  t831 = extract<39:32>(v14043)
  t832 = extract<31:24>(v14043)
  t833 = extract<23:16>(v14043)
  t834 = extract<15:8>(v14043)
  t835 = extract<63:56>(v14031)
  t836 = extract<55:48>(v14031)
  t837 = extract<47:40>(v14031)
  t838 = extract<39:32>(v14031)
  t839 = extract<31:24>(v14031)
  t840 = extract<23:16>(v14031)
  t841 = extract<15:8>(v14031)
  t842 = (v15352 - v15343)
  t843 = (extract<31:0>(v15361) + zext<?>(v15370))
  t844 = extract<31:0>(v15337)
  t845 = (v15634 & 0x1fffff)
  t846 = extract<31:0>((0x8 + v15337))
  t847 = (v15645 & 0x1fffff)
  t848 = extract<31:0>(v15660)
  t849 = (v15667 & 0x1fffff)
  t850 = (v15650 - v15637)
  t851 = (extract<31:0>(v15660) + zext<?>(v15680))
  t852 = (v15686 & 0x1fffff)
  t853 = extract<31:0>(v15721)
  t854 = (v15728 & 0x1fffff)
  t855 = (v15711 - v15670)
  t856 = (extract<31:0>(v15721) + zext<?>(v15741))
  t857 = (v15747 & 0x1fffff)
  t858 = (v15731 - v15781)
  t859 = ((((~(v15800) & ~(v15804)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15791))
  t860 = zext<?>(v15815)
  t861 = (v15849 - v15842)
  t862 = (extract<31:0>(v15856) + zext<?>(v15865))
  t863 = extract<31:0>(v15838)
  t864 = (v15961 & 0x3fffffff)
  t865 = (v15645 & 0x3fffffff)
  t866 = extract<63:56>(v15838)
  t867 = extract<55:48>(v15838)
  t868 = extract<47:40>(v15838)
  t869 = extract<39:32>(v15838)
  t870 = extract<31:24>(v15838)
  t871 = extract<23:16>(v15838)
  t872 = extract<15:8>(v15838)
  t873 = extract<31:0>(v15993)
  t874 = (v16000 & 0x3fffffff)
  t875 = (v15972 - v15964)
  t876 = (extract<31:0>(v15993) + zext<?>(v16013))
  t877 = (0x3fffffff & v16019)
  t878 = (v16028 - v16003)
  t879 = extract<63:56>(v16080)
  t880 = extract<55:48>(v16080)
  t881 = extract<47:40>(v16080)
  t882 = extract<39:32>(v16080)
  t883 = extract<31:24>(v16080)
  t884 = extract<23:16>(v16080)
  t885 = extract<15:8>(v16080)
  t886 = extract<63:56>(v16093)
  t887 = extract<55:48>(v16093)
  t888 = extract<47:40>(v16093)
  t889 = extract<39:32>(v16093)
  t890 = extract<31:24>(v16093)
  t891 = extract<23:16>(v16093)
  t892 = extract<15:8>(v16093)
  t893 = extract<63:56>(v16132)
  t894 = extract<55:48>(v16132)
  t895 = extract<47:40>(v16132)
  t896 = extract<39:32>(v16132)
  t897 = extract<31:24>(v16132)
  t898 = extract<23:16>(v16132)
  t899 = extract<15:8>(v16132)
  t900 = extract<63:56>(v16145)
  t901 = extract<55:48>(v16145)
  t902 = extract<47:40>(v16145)
  t903 = extract<39:32>(v16145)
  t904 = extract<31:24>(v16145)
  t905 = extract<23:16>(v16145)
  t906 = extract<15:8>(v16145)
  t907 = extract<63:56>(v16171)
  t908 = extract<55:48>(v16171)
  t909 = extract<47:40>(v16171)
  t910 = extract<39:32>(v16171)
  t911 = extract<31:24>(v16171)
  t912 = extract<23:16>(v16171)
  t913 = extract<15:8>(v16171)
  t914 = extract<31:24>(v16192)
  t915 = extract<23:16>(v16192)
  t916 = extract<15:8>(v16192)
  t917 = extract<31:0>(v16192)
  t918 = (extract<7:0>(v16052) + zext<?>(v16061))
  t919 = zext<?>(v16220)
  t920 = extract<63:56>(v16247)
  t921 = extract<55:48>(v16247)
  t922 = extract<47:40>(v16247)
  t923 = extract<39:32>(v16247)
  t924 = extract<31:24>(v16247)
  t925 = extract<23:16>(v16247)
  t926 = extract<15:8>(v16247)
  t927 = extract<31:0>(v16429)
  t928 = (v16431 - extract<31:0>(v16434))
  t929 = extract<31:0>(v16434)
  t930 = -(v16445)
  t931 = (v16448 & 0x1fffff)
  t932 = (v16436 & 0x1fffff)
  t933 = extract<63:56>(v16192)
  t934 = extract<55:48>(v16192)
  t935 = extract<47:40>(v16192)
  t936 = extract<39:32>(v16192)
  t937 = extract<63:56>(v16188)
  t938 = extract<55:48>(v16188)
  t939 = extract<47:40>(v16188)
  t940 = extract<39:32>(v16188)
  t941 = extract<31:24>(v16188)
  t942 = extract<23:16>(v16188)
  t943 = extract<15:8>(v16188)
  t944 = (v16459 - v16467)
  t945 = (extract<31:0>(v16490) + extract<31:0>(v16532))
  t946 = (v16550 - extract<31:0>(v16510))
  t947 = (v16561 - extract<31:0>(v16548))
  t948 = (v16570 & 0x1fffff)
  t949 = (extract<31:0>(v16510) + extract<31:0>(v16548))
  t950 = -(v16619)
  t951 = (v16628 & 0x1fffff)
  t952 = (v16637 - v16595)
  t953 = (v16550 & 0x1fffff)
  t954 = extract<31:0>(v16676)
  t955 = (v16689 & extract<31:0>(v16532))
  t956 = (v16692 | extract<31:0>(v16660))
  t957 = (v16700 + extract<31:0>(v16605))
  t958 = extract<31:0>(v16731)
  t959 = (v16751 & extract<31:0>(v16548))
  t960 = (v16754 | extract<31:0>(v16729))
  t961 = (v16733 - extract<31:0>(v16612))
  t962 = (v16772 - v16762)
  t963 = (v16762 + extract<31:0>(v16612))
  t964 = (v16781 & 0x1fffff)
  t965 = -(v16831)
  t966 = (v16850 & 0x1fffff)
  t967 = (v16859 - v16842)
  t968 = (v16733 & 0x1fffff)
  t969 = (((((v16937 == 1) ? 0x1 : 0x0) & (((v16727 == 0) ? 0x1 : 0x0) | (((v16727 == 1) ? 0x1 : 0x0) & ((v16546 == 0) ? 0x1 : 0x0)))) | ((v16937 == 0) ? 0x1 : 0x0)) ^ ((((v16900 == 1) ? 0x1 : 0x0) & ((((~(v16654) & ~(v16658)) == 1) ? 0x1 : 0x0) | (((v16674 == 1) ? 0x1 : 0x0) & (((~(v16526) & ~(v16530)) == 1) ? 0x1 : 0x0)))) | (((~(v16869) & ~(v16873)) == 1) ? 0x1 : 0x0)))
  t970 = zext<?>(v16971)
  t971 = extract<63:56>(v17010)
  t972 = extract<55:48>(v17010)
  t973 = extract<47:40>(v17010)
  t974 = extract<39:32>(v17010)
  t975 = extract<31:24>(v17010)
  t976 = extract<23:16>(v17010)
  t977 = extract<15:8>(v17010)
  t978 = extract<63:56>(v16985)
  t979 = extract<55:48>(v16985)
  t980 = extract<47:40>(v16985)
  t981 = extract<39:32>(v16985)
  t982 = extract<31:24>(v16985)
  t983 = extract<23:16>(v16985)
  t984 = extract<15:8>(v16985)
  t985 = extract<63:56>(v17163)
  t986 = extract<55:48>(v17163)
  t987 = extract<47:40>(v17163)
  t988 = extract<39:32>(v17163)
  t989 = extract<31:24>(v17163)
  t990 = extract<23:16>(v17163)
  t991 = extract<15:8>(v17163)
  t992 = extract<63:56>(v18872)
  t993 = extract<55:48>(v18872)
  t994 = extract<47:40>(v18872)
  t995 = extract<39:32>(v18872)
  t996 = extract<31:24>(v18872)
  t997 = extract<23:16>(v18872)
  t998 = extract<15:8>(v18872)
  t999 = extract<63:56>(v19081)
  t1000 = extract<55:48>(v19081)
  t1001 = extract<47:40>(v19081)
  t1002 = extract<39:32>(v19081)
  t1003 = extract<31:24>(v19081)
  t1004 = extract<23:16>(v19081)
  t1005 = extract<15:8>(v19081)
  t1006 = extract<63:56>(v19248)
  t1007 = extract<55:48>(v19248)
  t1008 = extract<47:40>(v19248)
  t1009 = extract<39:32>(v19248)
  t1010 = extract<31:24>(v19248)
  t1011 = extract<23:16>(v19248)
  t1012 = extract<15:8>(v19248)
  t1013 = extract<63:56>(v18997)
  t1014 = extract<55:48>(v18997)
  t1015 = extract<47:40>(v18997)
  t1016 = extract<39:32>(v18997)
  t1017 = extract<31:24>(v18997)
  t1018 = extract<23:16>(v18997)
  t1019 = extract<15:8>(v18997)
  t1020 = extract<63:56>(v19376)
  t1021 = extract<55:48>(v19376)
  t1022 = extract<47:40>(v19376)
  t1023 = extract<39:32>(v19376)
  t1024 = extract<31:24>(v19376)
  t1025 = extract<23:16>(v19376)
  t1026 = extract<15:8>(v19376)
  t1027 = extract<63:56>(v19475)
  t1028 = extract<55:48>(v19475)
  t1029 = extract<47:40>(v19475)
  t1030 = extract<39:32>(v19475)
  t1031 = extract<31:24>(v19475)
  t1032 = extract<23:16>(v19475)
  t1033 = extract<15:8>(v19475)
  t1034 = extract<63:56>(v19639)
  t1035 = extract<55:48>(v19639)
  t1036 = extract<47:40>(v19639)
  t1037 = extract<39:32>(v19639)
  t1038 = extract<31:24>(v19639)
  t1039 = extract<23:16>(v19639)
  t1040 = extract<15:8>(v19639)
  t1041 = extract<63:56>(v19643)
  t1042 = extract<55:48>(v19643)
  t1043 = extract<47:40>(v19643)
  t1044 = extract<39:32>(v19643)
  t1045 = extract<31:24>(v19643)
  t1046 = extract<23:16>(v19643)
  t1047 = extract<15:8>(v19643)
  t1048 = extract<63:56>(v19663)
  t1049 = extract<55:48>(v19663)
  t1050 = extract<47:40>(v19663)
  t1051 = extract<39:32>(v19663)
  t1052 = extract<31:24>(v19663)
  t1053 = extract<23:16>(v19663)
  t1054 = extract<15:8>(v19663)
  t1055 = extract<63:56>(v19659)
  t1056 = extract<55:48>(v19659)
  t1057 = extract<47:40>(v19659)
  t1058 = extract<39:32>(v19659)
  t1059 = extract<31:24>(v19659)
  t1060 = extract<23:16>(v19659)
  t1061 = extract<15:8>(v19659)
  t1062 = extract<63:56>(v19617)
  t1063 = extract<55:48>(v19617)
  t1064 = extract<47:40>(v19617)
  t1065 = extract<39:32>(v19617)
  t1066 = extract<31:24>(v19617)
  t1067 = extract<23:16>(v19617)
  t1068 = extract<15:8>(v19617)
  t1069 = extract<63:56>(v19673)
  t1070 = extract<55:48>(v19673)
  t1071 = extract<47:40>(v19673)
  t1072 = extract<39:32>(v19673)
  t1073 = extract<31:24>(v19673)
  t1074 = extract<23:16>(v19673)
  t1075 = extract<15:8>(v19673)
  t1076 = extract<63:56>(v19651)
  t1077 = extract<55:48>(v19651)
  t1078 = extract<47:40>(v19651)
  t1079 = extract<39:32>(v19651)
  t1080 = extract<31:24>(v19651)
  t1081 = extract<23:16>(v19651)
  t1082 = extract<15:8>(v19651)
  t1083 = extract<63:56>(v19799)
  t1084 = extract<55:48>(v19799)
  t1085 = extract<47:40>(v19799)
  t1086 = extract<39:32>(v19799)
  t1087 = extract<31:24>(v19799)
  t1088 = extract<23:16>(v19799)
  t1089 = extract<15:8>(v19799)
  t1090 = extract<63:56>(v19801)
  t1091 = extract<55:48>(v19801)
  t1092 = extract<47:40>(v19801)
  t1093 = extract<39:32>(v19801)
  t1094 = extract<31:24>(v19801)
  t1095 = extract<23:16>(v19801)
  t1096 = extract<15:8>(v19801)
  t1097 = extract<31:0>(v19941)
  t1098 = -(v19923)
  t1099 = extract<63:56>(v19923)
  t1100 = extract<55:48>(v19923)
  t1101 = extract<47:40>(v19923)
  t1102 = extract<39:32>(v19923)
  t1103 = extract<31:24>(v19923)
  t1104 = extract<23:16>(v19923)
  t1105 = extract<15:8>(v19923)
  t1106 = -(v19988)
  t1107 = extract<63:56>(v19645)
  t1108 = extract<55:48>(v19645)
  t1109 = extract<47:40>(v19645)
  t1110 = extract<39:32>(v19645)
  t1111 = extract<31:24>(v19645)
  t1112 = extract<23:16>(v19645)
  t1113 = extract<15:8>(v19645)
  t1114 = extract<7:0>(v20069)
  t1115 = (0x2 * extract<7:0>(v20069))
  t1116 = (0x3 * extract<7:0>(v20069))
  t1117 = (0x4 * extract<7:0>(v20069))
  t1118 = (0x5 * extract<7:0>(v20069))
  t1119 = (0x6 * extract<7:0>(v20069))
  t1120 = (0x7 * extract<7:0>(v20069))
  t1121 = (0x8 * extract<7:0>(v20069))
  t1122 = (0x9 * extract<7:0>(v20069))
  t1123 = (0xa * extract<7:0>(v20069))
  t1124 = (0xb * extract<7:0>(v20069))
  t1125 = (0xc * extract<7:0>(v20069))
  t1126 = (0xd * extract<7:0>(v20069))
  t1127 = (0xe * extract<7:0>(v20069))
  t1128 = (0xf * extract<7:0>(v20069))
  t1129 = (0x10 * extract<7:0>(v20069))
  t1130 = (0x11 * extract<7:0>(v20069))
  t1131 = (0x12 * extract<7:0>(v20069))
  t1132 = (0x13 * extract<7:0>(v20069))
  t1133 = (0x14 * extract<7:0>(v20069))
  t1134 = (0x15 * extract<7:0>(v20069))
  t1135 = (0x16 * extract<7:0>(v20069))
  t1136 = (0x17 * extract<7:0>(v20069))
  t1137 = (0x18 * extract<7:0>(v20069))
  t1138 = (0x19 * extract<7:0>(v20069))
  t1139 = (0x1a * extract<7:0>(v20069))
  t1140 = (0x1b * extract<7:0>(v20069))
  t1141 = (0x1c * extract<7:0>(v20069))
  t1142 = (0x1d * extract<7:0>(v20069))
  t1143 = (0x1e * extract<7:0>(v20069))
  t1144 = (0x1f * extract<7:0>(v20069))
  t1145 = (0x20 * extract<7:0>(v20069))
  t1146 = (0x21 * extract<7:0>(v20069))
  t1147 = (0x22 * extract<7:0>(v20069))
  t1148 = (0x23 * extract<7:0>(v20069))
  t1149 = (0x24 * extract<7:0>(v20069))
  t1150 = (0x25 * extract<7:0>(v20069))
  t1151 = (0x26 * extract<7:0>(v20069))
  t1152 = (0x27 * extract<7:0>(v20069))
  t1153 = (0x28 * extract<7:0>(v20069))
  t1154 = (0x29 * extract<7:0>(v20069))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016c6ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181672887: mov rbp, rsp
    rbp = v2770;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816728b6: mov rdx, rax
    rdx = v2800;

    // 0x1816728cc: mov rbx, rdi
    rbx = v2826;

    // 0x1816728e9: mov r8, rdi
    r8 = v2858;

    // 0x1816728f6: mov rax, rsi
    rax = v2864;

    // 0x181672909: imul rdi, r8
    rdi = v2884;

    // 0x18167290d: mov r15, r8
    r15 = v2860;

    // 0x181672921: mov r8, r9
    r8 = v2794;

    // 0x181672924: xor r8, rax
    r8 = v2917;

    // 0x18167292b: mov rcx, r8
    rcx = v2928;

    // 0x181672932: mov r11, r8
    r11 = v2928;

    // 0x181672954: mov rdi, r9
    rdi = v2794;

    // 0x181672957: xor rdi, rax
    rdi = v2987;

    // 0x18167295e: mov rcx, rdi
    rcx = v2998;

    // 0x181672965: mov r8, rdi
    r8 = v2998;

    // 0x181672990: mov r8, r9
    r8 = v2794;

    // 0x181672993: mov r13, r9
    r13 = v2794;

    // 0x18167299a: xor r8, rax
    r8 = v3054;

    // 0x1816729a1: mov rcx, r8
    rcx = v3078;

    // 0x1816729a8: mov r9, r8
    r9 = v3078;

    // 0x1816729df: mov r8, r13
    r8 = v3058;

    // 0x1816729e2: xor r8, rdi
    r8 = v3161;

    // 0x1816729e9: mov rcx, r8
    rcx = v3172;

    // 0x1816729f0: mov r9, r8
    r9 = v3172;

    // 0x181672a1b: mov rdi, rcx
    rdi = v3233;

    // 0x181672a2c: mov rdx, r14
    rdx = v2796;

    // 0x181672a59: mov rcx, rdi
    rcx = v3240;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181672a6c: imul rax, r15
    rax = v3283;

    // 0x181672a83: mov r13, rdi
    r13 = v3339;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181672a95: mov r8, r15
    r8 = v3343;

    // 0x181672a98: and r8, rcx
    r8 = t1;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t2;

    // 0x181672a9f: and rcx, rdi
    rcx = t3;

    // 0x181672aa2: mov r9, r15
    r9 = v3343;

    // 0x181672aa5: shr r9, 0x28
    r9 = t4;

    // 0x181672aac: adc r9d, 0
    r9 = t5;

    // 0x181672ab0: shl r9, 0x28
    r9 = t6;

    // 0x181672ac1: add rcx, r8
    rcx = t7;

    // 0x181672ac4: add rcx, r9
    rcx = t8;

    // 0x181672ac7: sub rcx, r10
    rcx = t9;

    // 0x181672aca: sub rcx, rax
    rcx = t10;

    // 0x181672af9: sub r8, rcx
    r8 = v3493;

    // 0x181672afc: add r11, rcx
    r11 = v3509;

    // 0x181672b03: add r11, r8
    r11 = v3525;

    // 0x181672b27: mov rcx, rbx
    rcx = v2828;

    // 0x181672b2a: or rcx, r13
    rcx = v3341;

    // 0x181672b3e: mov r13, r10
    r13 = v2792;

    // 0x181672b55: mov esi, r15d
    rsi = t11;

    // 0x181672b58: and esi, r8d
    rsi = t12;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t13;

    // 0x181672b5f: mov ecx, eax
    rcx = t13;

    // 0x181672b61: and ecx, r8d
    rcx = t14;

    // 0x181672b64: mov r9, r15
    r9 = v3343;

    // 0x181672b67: shr r9, 0x15
    r9 = t15;

    // 0x181672b6b: mov ebx, r9d
    rbx = t16;

    // 0x181672b6e: and ebx, r8d
    rbx = t17;

    // 0x181672b73: adc r9d, 0
    r9 = t18;

    // 0x181672b77: mov esi, r9d
    rsi = t18;

    // 0x181672b7a: shl r9, 0x15
    r9 = t19;

    // 0x181672b7e: or rcx, r9
    rcx = t20;

    // 0x181672b81: and esi, r8d
    rsi = t21;

    // 0x181672b84: mov r9, r15
    r9 = v3343;

    // 0x181672b87: shr r9, 0x2a
    r9 = t22;

    // 0x181672b8b: mov r10d, r9d
    r10 = t23;

    // 0x181672b8e: and r10d, r8d
    r10 = t24;

    // 0x181672b93: adc r9d, 0
    r9 = t25;

    // 0x181672b97: mov esi, r9d
    rsi = t25;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t26;

    // 0x181672ba8: and rcx, rbx
    rcx = t27;

    // 0x181672bab: or rcx, r9
    rcx = t28;

    // 0x181672bae: and esi, r8d
    rsi = t29;

    // 0x181672bb1: mov r9, r15
    r9 = v3343;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t30;

    // 0x181672bbb: seta bl
    rbx = t31;

    // 0x181672bbe: xor bl, r9b
    rbx = t32;

    // 0x181672bc1: movzx esi, bl
    rsi = t33;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t34;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t35;

    // 0x181672bcd: or rcx, rsi
    rcx = t36;

    // 0x181672bda: mov r10, r15
    r10 = v3343;

    // 0x181672bdd: mov r9, r15
    r9 = v3343;

    // 0x181672be0: and r9, rsi
    r9 = t37;

    // 0x181672be3: and rdi, rsi
    rdi = t38;

    // 0x181672be6: shr r15, 0x25
    r15 = t39;

    // 0x181672bed: adc r15d, 0
    r15 = t40;

    // 0x181672bf1: shl r15, 0x25
    r15 = t41;

    // 0x181672bf5: or r15, rdi
    r15 = t42;

    // 0x181672bf8: sub r15, rcx
    r15 = t43;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2860;

    // 0x181672bff: imul r15, r8
    r15 = v3900;

    // 0x181672c03: add r15, rcx
    r15 = t44;

    // 0x181672c20: mov rsi, r13
    rsi = v3606;

    // 0x181672c23: sub rsi, r15
    rsi = t45;

    // 0x181672c26: add rcx, rsi
    rcx = t46;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v3341;

    // 0x181672c36: mov edi, r10d
    rdi = t47;

    // 0x181672c39: and edi, esi
    rdi = t48;

    // 0x181672c3b: and eax, esi
    rax = t49;

    // 0x181672c3d: mov r9, r10
    r9 = v3844;

    // 0x181672c44: shr r9, 0x1e
    r9 = t50;

    // 0x181672c48: mov ebx, r9d
    rbx = t51;

    // 0x181672c4b: and ebx, esi
    rbx = t52;

    // 0x181672c4f: adc r9d, 0
    r9 = t53;

    // 0x181672c53: and esi, r9d
    rsi = t54;

    // 0x181672c56: shl r9, 0x1e
    r9 = t55;

    // 0x181672c5a: or rax, r9
    rax = t56;

    // 0x181672c5d: mov rdi, r10
    rdi = v3844;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t57;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2957;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3619;

    // 0x181672d08: adc dil, 0
    rdi = t58;

    // 0x181672d16: and r11, rax
    r11 = t59;

    // 0x181672d19: movzx eax, dil
    rax = t60;

    // 0x181672d1d: shl rax, 0x3c
    rax = t61;

    // 0x181672d21: sub r11, r15
    r11 = t62;

    // 0x181672d24: add r11, rax
    r11 = t63;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = v3914;

    // 0x181672d2f: sub r11, rcx
    r11 = v4245;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3255;

    // 0x181672d60: imul rdi, r8
    rdi = v4304;

    // 0x181672d98: sub rax, rcx
    rax = v4364;

    // 0x181672dac: add rdi, rcx
    rdi = v4390;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v3472;

    // 0x181672db7: add rdi, rdx
    rdi = v4398;

    // 0x181672dc2: mov rax, r9
    rax = v4198;

    // 0x181672dc8: mov r14, rsi
    r14 = v4194;

    // 0x181672de2: mov rdx, r9
    rdx = v4198;

    // 0x181672ded: mov rax, rsi
    rax = v4194;

    // 0x181672e1b: or r8, rcx
    r8 = v4578;

    // 0x181672e20: mov rcx, r9
    rcx = v4198;

    // 0x181672e88: or r8, rcx
    r8 = v4776;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4198;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4194;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4253;

    // 0x181672ec5: sete dl
    rdx = t64;

    // 0x181672ec8: and dl, r9b
    rdx = t65;

    // 0x181672ed1: or dl, cl
    rdx = t65;

    // 0x181672eec: btr r8, 0x3f
    r8 = v4783;

    // 0x181672ef1: or r8, rax
    r8 = v4953;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4177;

    // 0x181672ef8: sub rcx, r8
    rcx = v4970;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v2860;

    // 0x181672eff: imul rcx, r15
    rcx = v4972;

    // 0x181672f03: mov rax, r11
    rax = v4859;

    // 0x181672f06: sub rax, r8
    rax = v4986;

    // 0x181672f11: sub rax, rcx
    rax = t66;

    // 0x181672f14: mov rdx, rcx
    rdx = v4982;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v3255;

    // 0x181672f28: sub rcx, r8
    rcx = v5032;

    // 0x181672f2b: sub rcx, rdx
    rcx = t67;

    // 0x181672f2e: add rdx, r8
    rdx = v5026;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v3341;

    // 0x181672f39: add rdx, rax
    rdx = v5055;

    // 0x181672f3c: sub rcx, rax
    rcx = v5047;

    // 0x181672f49: add r8, rcx
    r8 = t68;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x181672f5a: mov rsi, r14
    rsi = v5097;

    // 0x181672f5d: xor rsi, rax
    rsi = v5095;

    // 0x181672f64: mov rcx, rsi
    rcx = v5108;

    // 0x181672f6b: mov rdi, rsi
    rdi = v5108;

    // 0x181672f7a: add r8, rdx
    r8 = v5069;

    // 0x181672f9f: mov rdx, r14
    rdx = v5097;

    // 0x181672fa2: xor rdx, rdi
    rdx = v5177;

    // 0x181672fa9: mov rcx, rdx
    rcx = v5188;

    // 0x181672fb0: mov rsi, rdx
    rsi = v5188;

    // 0x181672fc7: mov r10, r14
    r10 = v5097;

    // 0x181672fca: xor r10, r9
    r10 = v5224;

    // 0x181672fd1: mov rcx, r10
    rcx = v5235;

    // 0x181672fd8: mov rdx, r10
    rdx = v5235;

    // 0x181672ffa: mov r9, r14
    r9 = v5097;

    // 0x181672ffd: xor r9, rdi
    r9 = v5286;

    // 0x181673004: mov rcx, r9
    rcx = v5297;

    // 0x18167300b: mov r10, r9
    r10 = v5297;

    // 0x18167304e: sub rsi, rax
    rsi = v5375;

    // 0x181673059: imul rsi, r9
    rsi = v5377;

    // 0x18167306d: mov r9, r14
    r9 = v5097;

    // 0x181673070: xor r9, rdi
    r9 = v5411;

    // 0x181673077: mov rcx, r9
    rcx = v5422;

    // 0x18167307e: mov r10, r9
    r10 = v5422;

    // 0x1816730a8: mov r15, rdi
    r15 = v5493;

    // 0x1816730b5: mov r9, r14
    r9 = v5097;

    // 0x1816730b8: xor r9, rdi
    r9 = v5497;

    // 0x1816730bf: mov rcx, r9
    rcx = v5508;

    // 0x1816730c6: mov r10, r9
    r10 = v5508;

    // 0x1816730e4: add rsi, rax
    rsi = v5398;

    // 0x1816730fb: add rdi, rsi
    rdi = v5575;

    // 0x181673108: mov rsi, r11
    rsi = v4859;

    // 0x18167310b: xor rsi, rdx
    rsi = v5613;

    // 0x181673112: mov rcx, rsi
    rcx = v5624;

    // 0x181673119: mov rax, rsi
    rax = v5624;

    // 0x181673130: mov r10, r11
    r10 = v4859;

    // 0x181673133: xor r10, r9
    r10 = v5660;

    // 0x18167313a: mov rcx, r10
    rcx = v5671;

    // 0x181673141: mov rsi, r10
    rsi = v5671;

    // 0x181673163: mov r9, r11
    r9 = v4859;

    // 0x181673166: xor r9, rdx
    r9 = v5722;

    // 0x18167316d: mov rcx, r9
    rcx = v5733;

    // 0x181673174: mov r10, r9
    r10 = v5733;

    // 0x1816731a2: mov r10, r12
    r10 = v5063;

    // 0x1816731d6: mov rbx, r11
    rbx = v4859;

    // 0x1816731e0: mov r9, r11
    r9 = v4859;

    // 0x1816731e3: xor r9, rsi
    r9 = v5845;

    // 0x1816731ea: mov rcx, r9
    rcx = v5869;

    // 0x1816731f1: mov r11, r9
    r11 = v5869;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v4412;

    // 0x181673241: mov rsi, rbx
    rsi = v5847;

    // 0x181673244: xor rsi, rdx
    rsi = v5961;

    // 0x18167324b: mov rcx, rsi
    rcx = v5972;

    // 0x181673252: mov r8, rsi
    r8 = v5972;

    // 0x18167326a: mov rax, r8
    rax = v6012;

    // 0x181673270: sub rax, r15
    rax = v6032;

    // 0x18167328a: mov rsi, r14
    rsi = v5097;

    // 0x18167328d: xor rsi, rax
    rsi = v6058;

    // 0x181673294: mov rcx, rsi
    rcx = v6069;

    // 0x18167329b: mov r9, rsi
    r9 = v6069;

    // 0x1816732b2: mov rbx, r14
    rbx = v5097;

    // 0x1816732b5: xor rbx, r11
    rbx = v6105;

    // 0x1816732bc: mov rcx, rbx
    rcx = v6116;

    // 0x1816732c3: mov rsi, rbx
    rsi = v6116;

    // 0x1816732e5: mov r11, r14
    r11 = v5097;

    // 0x1816732e8: xor r11, rax
    r11 = v6167;

    // 0x1816732ef: mov rcx, r11
    rcx = v6178;

    // 0x1816732f6: mov rbx, r11
    rbx = v6178;

    // 0x181673328: mov r8, r13
    r8 = v5030;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v3472;

    // 0x181673339: add rsi, rdi
    rsi = v5605;

    // 0x181673367: mov r10, r14
    r10 = v5097;

    // 0x18167336a: mov r13, r14
    r13 = v5097;

    // 0x18167336d: xor r13, r11
    r13 = v6313;

    // 0x181673374: mov rcx, r13
    rcx = v6326;

    // 0x18167337b: mov r14, r13
    r14 = v6326;

    // 0x1816733b3: mov rbx, r10
    rbx = v6315;

    // 0x1816733b6: xor rbx, r11
    rbx = v6401;

    // 0x1816733bd: mov rcx, rbx
    rcx = v6412;

    // 0x1816733c4: mov r14, rbx
    r14 = v6412;

    // 0x1816733db: sub r14, r15
    r14 = v6459;

    // 0x1816733de: sub r14, rdx
    r14 = v6467;

    // 0x1816733e1: sub r14, rax
    r14 = v6475;

    // 0x1816733f8: add rsi, rax
    rsi = v6501;

    // 0x18167340c: add rbx, rcx
    rbx = v6519;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v3844;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4086;

    // 0x18167341e: sub rdi, r11
    rdi = t69;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v5539;

    // 0x181673425: mov rax, r14
    rax = v6562;

    // 0x181673439: sub rcx, r11
    rcx = t70;

    // 0x18167343c: sub rcx, rax
    rcx = v6579;

    // 0x181673449: add rdx, rcx
    rdx = t71;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5819;

    // 0x181673457: add rdx, rax
    rdx = v6566;

    // 0x18167345a: mov rcx, rdi
    rcx = v6554;

    // 0x18167345d: sub rcx, rdx
    rcx = v6619;

    // 0x181673464: add rcx, rdx
    rcx = v6611;

    // 0x181673480: add r8, rdi
    r8 = v6647;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5385;

    // 0x181673487: imul r8, rsi
    r8 = v6649;

    // 0x1816734a3: sub rdi, rax
    rdi = v6663;

    // 0x1816734bb: sub rdi, rax
    rdi = v6696;

    // 0x1816734cb: mov r10, r12
    r10 = v5954;

    // 0x1816734d6: sub rdi, rax
    rdi = v6729;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v6280;

    // 0x1816734ee: sub rdi, r15
    rdi = v6764;

    // 0x181673509: or r13, rax
    r13 = v6782;

    // 0x18167350c: mov rax, rcx
    rax = v6633;

    // 0x181673516: add rax, rcx
    rax = v6633;

    // 0x181673519: add rax, r11
    rax = v6550;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v3255;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2826;

    // 0x181673547: or rdi, r9
    rdi = v6605;

    // 0x18167354a: mov r12, r14
    r12 = v6562;

    // 0x18167354d: or rdi, r14
    rdi = v6562;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v4125;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v4198;

    // 0x18167355b: sub rax, r14
    rax = v6927;

    // 0x18167355e: or rdi, r13
    rdi = v6821;

    // 0x181673561: or rdi, r10
    rdi = v6747;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v4099;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4859;

    // 0x181673576: sub rax, rcx
    rax = v6957;

    // 0x181673579: mov rbx, r12
    rbx = v6918;

    // 0x181673580: add rdi, r14
    rdi = v6929;

    // 0x181673583: sub r14, rcx
    r14 = v6929;

    // 0x181673586: sub r14, rbx
    r14 = v6983;

    // 0x18167358d: add r14, rbx
    r14 = v6971;

    // 0x181673590: add rcx, r14
    rcx = v7003;

    // 0x181673593: sub rax, r14
    rax = v6961;

    // 0x18167359a: add rcx, rax
    rcx = v7027;

    // 0x18167359d: add rax, r14
    rax = v7003;

    // 0x1816735a7: add rax, rcx
    rax = v7031;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3619;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v4194;

    // 0x1816735b9: sub rcx, rax
    rcx = v7078;

    // 0x1816735bc: imul rcx, rsi
    rcx = v7082;

    // 0x1816735c0: add rcx, rax
    rcx = v7090;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4112;

    // 0x1816735ca: sub rdx, rcx
    rdx = t72;

    // 0x1816735cd: mov rbx, r12
    rbx = v6918;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3844;

    // 0x1816735d8: sub rsi, rcx
    rsi = t73;

    // 0x1816735db: sub rsi, rbx
    rsi = v7120;

    // 0x1816735e6: sub rdx, r14
    rdx = v7104;

    // 0x1816735e9: add r14, rcx
    r14 = v7094;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1816735f6: sub rax, rbx
    rax = v7168;

    // 0x1816735f9: sub rax, rsi
    rax = v7176;

    // 0x181673600: add r14, rdx
    r14 = v7150;

    // 0x181673603: sub rax, rdx
    rax = v7184;

    // 0x181673617: add r11, r14
    r11 = v7196;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4138;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4151;

    // 0x18167363a: sub rax, rcx
    rax = t74;

    // 0x18167363d: mov rdi, r12
    rdi = v6918;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4164;

    // 0x18167364b: sub rsi, rcx
    rsi = t75;

    // 0x18167364e: sub rsi, rdi
    rsi = v7278;

    // 0x181673655: add rsi, rdi
    rsi = v7272;

    // 0x181673658: add rcx, rsi
    rcx = v7260;

    // 0x18167365b: sub rax, rsi
    rax = v7262;

    // 0x181673662: add rcx, rax
    rcx = v7306;

    // 0x181673665: add rax, rsi
    rax = v7298;

    // 0x18167366f: add rax, rcx
    rax = v7326;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v5385;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v4963;

    // 0x181673685: sub rdi, rax
    rdi = v7380;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4988;

    // 0x181673690: sub rcx, r12
    rcx = v7396;

    // 0x181673697: or r13, r10
    r13 = v6747;

    // 0x18167369a: add rax, r12
    rax = v7392;

    // 0x18167369d: sub rdi, r12
    rdi = v7384;

    // 0x1816736a0: add rax, rcx
    rax = v7406;

    // 0x1816736a3: sub rdi, rcx
    rdi = v7425;

    // 0x1816736aa: add rdi, rax
    rdi = v7433;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v7501;

    // 0x1816736db: add r8, qword ptr [rbp - 0x30]
    r8 = v7509;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v7517;

    // 0x1816736e3: add r8, r15
    r8 = v7525;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v7533;

    // 0x181673701: mov r12, rdx
    r12 = v7234;

    // 0x18167370b: pop rbp
    rbp = v2057;

    // 0x1803be1fa: mov rsp, r12
    rsp = v7567;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6850;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7059;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7226;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6975;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7354;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7453;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v7601;

    // 0x180019c53: mov rbp, rdx
    rbp = v7611;

    // 0x180019c56: mov rsi, rcx
    rsi = v7609;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5141;

    // 0x180019c6b: mov rdi, r9
    rdi = v7623;

    // 0x180019c6e: imul rdi, rdx
    rdi = t76;

    // 0x180019c72: mov r8, rdi
    r8 = v7789;

    // 0x180019c75: shr r8, 0x20
    r8 = t77;

    // 0x180019c79: mov rcx, rdi
    rcx = v7789;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t78;

    // 0x180019c80: shr r8, cl
    r8 = t79;

    // 0x180019e8d: pop rbx
    rbx = v7629;

    // 0x180019e8e: pop rbp
    rbp = v7651;

    // 0x180019e8f: pop rdi
    rdi = v7595;

    // 0x180019e90: pop rsi
    rsi = v7637;

    // 0x180019e91: pop r12
    r12 = v7631;

    // 0x180019e93: pop r13
    r13 = v7641;

    // 0x180019e95: pop r14
    r14 = v7621;

    // 0x180019e97: pop r15
    r15 = v7617;

    // 0x180390143: pop rax
    rax = v7649;

    // 0x18039025e: pop rbx
    rbx = v7835;

    // 0x18039025f: pop rax
    rax = v7924;

    // 0x1803901b4: pop rax
    rax = v8051;

    // 0x181521d5c: mov rax, qword ptr [r12]
    rax = v8478;

    // 0x180c24141: mov rbp, rsp
    rbp = v8571;

    // 0x180c2414b: mov rax, qword ptr [r12]
    rax = v8511;

    // 0x180c24153: mov r10, qword ptr [r12 + 0x198]
    r10 = v8532;

    // 0x180c2417a: mov rdi, rdx
    rdi = v8634;

    // 0x180c24181: mov rax, qword ptr [r12 + 8]
    rax = v7841;

    // 0x180c241a7: imul rax, rdi
    rax = v8681;

    // 0x180c241be: mov r9, rsi
    r9 = v8710;

    // 0x180c241c5: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v8199;

    // 0x180c241db: mov rdx, rsi
    rdx = v8729;

    // 0x180c241f1: mov rdx, qword ptr [r12 + 0x38]
    rdx = v7811;

    // 0x180c241fd: mov r8, rdi
    r8 = v8725;

    // 0x180c24207: mov rax, qword ptr [r12 + 0x50]
    rax = v8035;

    // 0x180c24217: add rcx, rsi
    rcx = v8810;

    // 0x180c2421a: mov rax, qword ptr [r12 + 0x120]
    rax = v7844;

    // 0x180c24222: xor rax, qword ptr [r12 + 0xf8]
    rax = t80;

    // 0x180c24231: mov rax, qword ptr [r12 + 0x78]
    rax = v7804;

    // 0x180c2423d: mov rax, qword ptr [r12 + 0x80]
    rax = v7785;

    // 0x180c2424c: mov rax, qword ptr [r12 + 0xa0]
    rax = v7856;

    // 0x180c2425b: mov rax, qword ptr [r12 + 0xb8]
    rax = v7853;

    // 0x180c2426a: mov rax, qword ptr [r12 + 0xc8]
    rax = v7623;

    // 0x180c24279: mov rax, qword ptr [r12 + 0xf0]
    rax = v8048;

    // 0x180c24288: mov rax, qword ptr [r12 + 0x138]
    rax = v7850;

    // 0x180c24297: mov rax, qword ptr [r12 + 0x170]
    rax = v8212;

    // 0x180c242bb: mov rdx, r11
    rdx = v8969;

    // 0x180c242be: xor rdx, rax
    rdx = v8971;

    // 0x180c242c5: mov rcx, rdx
    rcx = v8982;

    // 0x180c242cc: mov rsi, rdx
    rsi = v8982;

    // 0x180c242dd: mov rdi, rsi
    rdi = v9018;

    // 0x180c242ea: mov rdx, r11
    rdx = v8969;

    // 0x180c242ed: xor rdx, rax
    rdx = v9024;

    // 0x180c242f4: mov rcx, rdx
    rcx = v9035;

    // 0x180c242fb: mov rsi, rdx
    rsi = v9035;

    // 0x180c2430f: mov r9, rdi
    r9 = v9022;

    // 0x180c24329: mov rdx, r11
    rdx = v8969;

    // 0x180c2432c: xor rdx, rax
    rdx = v9093;

    // 0x180c24333: mov rcx, rdx
    rcx = v9104;

    // 0x180c2433a: mov rsi, rdx
    rsi = v9104;

    // 0x180c2434e: mov r14, r9
    r14 = v9082;

    // 0x180c2436c: mov rsi, r10
    rsi = v8606;

    // 0x180c2438f: or rcx, rdi
    rcx = v9086;

    // 0x180c2439f: mov rdi, r11
    rdi = v8969;

    // 0x180c243a2: xor rdi, rdx
    rdi = v9231;

    // 0x180c243a9: mov rcx, rdi
    rcx = v9242;

    // 0x180c243b0: mov r8, rdi
    r8 = v9242;

    // 0x180c2440b: imul rsi, rcx
    rsi = v9352;

    // 0x180c24413: mov r12, r11
    r12 = v8969;

    // 0x180c24416: mov r8, r11
    r8 = v8969;

    // 0x180c2441d: mov rax, r11
    rax = v8969;

    // 0x180c24444: sub rax, r11
    rax = v9442;

    // 0x180c24471: mov rdx, r12
    rdx = v9387;

    // 0x180c24474: xor rdx, rbx
    rdx = v9513;

    // 0x180c2447b: mov rcx, rdx
    rcx = v9524;

    // 0x180c24482: mov rax, rdx
    rax = v9524;

    // 0x180c24489: shr rax, cl
    rax = v9539;

    // 0x180c244a0: mov r13, r12
    r13 = v9387;

    // 0x180c244a3: xor r13, rbx
    r13 = v9571;

    // 0x180c244aa: mov rcx, r13
    rcx = v9582;

    // 0x180c244b1: mov rsi, r13
    rsi = v9582;

    // 0x180c244dc: mov rdx, r12
    rdx = v9387;

    // 0x180c244df: xor rdx, r13
    rdx = v9638;

    // 0x180c244e6: mov rcx, rdx
    rcx = v9649;

    // 0x180c244ed: mov rax, rdx
    rax = v9649;

    // 0x180c2450b: mov rdx, r12
    rdx = v9387;

    // 0x180c2450e: xor rdx, rdi
    rdx = v9696;

    // 0x180c24515: mov rcx, rdx
    rcx = v9707;

    // 0x180c2451c: mov r13, rdx
    r13 = v9707;

    // 0x180c2455a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8606;

    // 0x180c2456d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9372;

    // 0x180c24574: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9323;

    // 0x180c24591: imul r14, rax
    r14 = v9364;

    // 0x180c245a4: sub r10, rsi
    r10 = v9899;

    // 0x180c245a7: mov rax, qword ptr [rbp - 0x58]
    rax = v8725;

    // 0x180c245ae: add r9, rsi
    r9 = v9921;

    // 0x180c245b6: add r9, r10
    r9 = v9929;

    // 0x180c245d1: lea rcx, [r12 + rax]
    rcx = v9953;

    // 0x180c245fc: mov rcx, rdx
    rcx = v9951;

    // 0x180c24603: mov r10, rdx
    r10 = v10010;

    // 0x180c24606: mov rdx, rcx
    rdx = v10008;

    // 0x180c2460c: mov rsi, rcx
    rsi = v10008;

    // 0x180c24615: mov rdi, r12
    rdi = v9387;

    // 0x180c24618: sub rdi, rcx
    rdi = v10045;

    // 0x180c2461b: mov r9, rcx
    r9 = v10008;

    // 0x180c24625: mov rcx, rdi
    rcx = v10047;

    // 0x180c24642: add rdi, rsi
    rdi = v10117;

    // 0x180c2465a: mov rsi, r9
    rsi = v10055;

    // 0x180c2465d: sub rsi, r12
    rsi = v10166;

    // 0x180c24667: mov r9, r12
    r9 = v9387;

    // 0x180c24694: or r8, rcx
    r8 = v10070;

    // 0x180c246b1: mov rbx, r8
    rbx = v10272;

    // 0x180c246b4: xor rbx, r10
    rbx = v10308;

    // 0x180c246bb: mov rcx, rbx
    rcx = v10319;

    // 0x180c246c2: mov rdi, rbx
    rdi = v10319;

    // 0x180c246e5: mov r14, r8
    r14 = v10272;

    // 0x180c246e8: xor r14, rbx
    r14 = v10375;

    // 0x180c246ef: mov rcx, r14
    rcx = v10386;

    // 0x180c246f6: mov r10, r14
    r10 = v10386;

    // 0x180c24714: mov r12, r8
    r12 = v10272;

    // 0x180c24717: xor r12, r14
    r12 = v10433;

    // 0x180c2471e: mov rcx, r12
    rcx = v10444;

    // 0x180c24725: mov rbx, r12
    rbx = v10444;

    // 0x180c24750: xor r8, r10
    r8 = v10500;

    // 0x180c24757: mov rcx, r8
    rcx = v10509;

    // 0x180c2475e: mov r14, r8
    r14 = v10509;

    // 0x180c247af: or rcx, qword ptr [rbp - 0x30]
    rcx = v10620;

    // 0x180c247b3: imul rcx, r11
    rcx = v10000;

    // 0x180c247b7: mov r8, qword ptr [rbp - 0x60]
    r8 = v8649;

    // 0x180c247bb: mov rsi, r8
    rsi = v10644;

    // 0x180c247c8: and rsi, rdi
    rsi = t81;

    // 0x180c247cb: lea rdx, [r8 + 8]
    rdx = t82;

    // 0x180c247cf: and rdx, rdi
    rdx = t83;

    // 0x180c247d2: mov rdi, r8
    rdi = v10644;

    // 0x180c247d5: shr rdi, 0x23
    rdi = t84;

    // 0x180c247dc: adc edi, 0
    rdi = t85;

    // 0x180c247e2: shl rdi, 0x23
    rdi = t86;

    // 0x180c247e6: sub rdx, rcx
    rdx = t87;

    // 0x180c247e9: add rdx, rdi
    rdx = t88;

    // 0x180c247ec: mov r11, qword ptr [rbp - 8]
    r11 = v8634;

    // 0x180c247f0: imul rdx, r11
    rdx = v10715;

    // 0x180c247f4: lea eax, [r8 + 8]
    rax = t89;

    // 0x180c247f8: and eax, 0x1fffffff
    rax = t90;

    // 0x180c247fd: mov rdi, r8
    rdi = v10644;

    // 0x180c24800: mov r10, r8
    r10 = v10644;

    // 0x180c24803: shr rdi, 0x1d
    rdi = t91;

    // 0x180c2480c: setb sil
    rsi = t92;

    // 0x180c24810: add edi, esi
    rdi = t93;

    // 0x180c24812: mov r8, rdi
    r8 = v10769;

    // 0x180c24815: shl r8, 0x1d
    r8 = t94;

    // 0x180c24819: or rax, r8
    rax = t95;

    // 0x180c2481c: mov r8, r10
    r8 = v10742;

    // 0x180c2481f: shr r8, 0x3a
    r8 = t96;

    // 0x180c24829: sete bl
    rbx = t97;

    // 0x180c2482c: and sil, bl
    rsi = t98;

    // 0x180c2482f: add sil, r8b
    rsi = t99;

    // 0x180c2483c: and rdi, rax
    rdi = t100;

    // 0x180c2483f: movzx eax, sil
    rax = t101;

    // 0x180c24843: shl rax, 0x3a
    rax = t102;

    // 0x180c24847: sub rdi, rcx
    rdi = t103;

    // 0x180c2484a: add rdi, rax
    rdi = t104;

    // 0x180c2484d: sub rdi, rdx
    rdi = t105;

    // 0x180c24850: add rdx, rcx
    rdx = t106;

    // 0x180c24853: mov r12, qword ptr [rbp - 0x10]
    r12 = v8710;

    // 0x180c24863: mov rax, qword ptr [rbp - 0x58]
    rax = v8725;

    // 0x180c2487b: mov r15, qword ptr [rbp - 0x38]
    r15 = v8606;

    // 0x180c248a2: imul rdx, r11
    rdx = v10930;

    // 0x180c248d7: mov rsi, r9
    rsi = v10187;

    // 0x180c248da: xor rsi, rdx
    rsi = v11005;

    // 0x180c248e1: mov rcx, rsi
    rcx = v11016;

    // 0x180c248e8: mov rdi, rsi
    rdi = v11016;

    // 0x180c24917: mov r9, qword ptr [rbp - 0x70]
    r9 = v8954;

    // 0x180c2491b: mov rsi, r9
    rsi = v11079;

    // 0x180c2491e: xor rsi, rax
    rsi = v11077;

    // 0x180c24925: mov rcx, rsi
    rcx = v11090;

    // 0x180c2492c: mov rdx, rsi
    rdx = v11090;

    // 0x180c2493a: mov r11, rdi
    r11 = v11119;

    // 0x180c24955: mov rdi, r9
    rdi = v11079;

    // 0x180c24958: xor rdi, rsi
    rdi = v11150;

    // 0x180c2495f: mov rcx, rdi
    rcx = v11161;

    // 0x180c24966: mov rax, rdi
    rax = v11161;

    // 0x180c24991: mov rdi, r9
    rdi = v11079;

    // 0x180c24994: xor rdi, rdx
    rdi = v11217;

    // 0x180c2499b: mov rcx, rdi
    rcx = v11228;

    // 0x180c249a2: mov r8, rdi
    r8 = v11228;

    // 0x180c249a9: shr r8, cl
    r8 = v11243;

    // 0x180c249ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v10884;

    // 0x180c249d2: sub r13, r14
    r13 = v11047;

    // 0x180c249d9: add r13, r14
    r13 = v11299;

    // 0x180c249e9: imul rsi, qword ptr [rbp - 0x30]
    rsi = v11323;

    // 0x180c249fb: mov rdx, qword ptr [rbp - 8]
    rdx = v8634;

    // 0x180c24a09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9866;

    // 0x180c24a10: mov r8, rdx
    r8 = v11345;

    // 0x180c24a1e: or rdx, r15
    rdx = v11376;

    // 0x180c24a25: imul r11, rdx
    r11 = v11337;

    // 0x180c24a39: mov rdi, r9
    rdi = v11079;

    // 0x180c24a3c: xor rdi, rdx
    rdi = v11420;

    // 0x180c24a43: mov rcx, rdi
    rcx = v11431;

    // 0x180c24a4a: mov r10, rdi
    r10 = v11431;

    // 0x180c24a7b: mov r8, rdx
    r8 = v11501;

    // 0x180c24a8c: xor r9, rdx
    r9 = v11521;

    // 0x180c24a93: mov rcx, r9
    rcx = v11530;

    // 0x180c24a9a: mov rbx, r9
    rbx = v11530;

    // 0x180c24ad0: mov r12, r14
    r12 = v11299;

    // 0x180c24ad3: xor r12, rbx
    r12 = v11601;

    // 0x180c24ada: mov rcx, r12
    rcx = v11612;

    // 0x180c24ae1: mov rdx, r12
    rdx = v11612;

    // 0x180c24af8: sub r8, r10
    r8 = v11643;

    // 0x180c24b0c: mov rax, r14
    rax = v11299;

    // 0x180c24b0f: xor rax, r12
    rax = v11670;

    // 0x180c24b16: mov rcx, rax
    rcx = v11681;

    // 0x180c24b1d: mov rbx, rax
    rbx = v11681;

    // 0x180c24b3b: mov rax, r14
    rax = v11299;

    // 0x180c24b3e: xor rax, rdi
    rax = v11728;

    // 0x180c24b45: mov rcx, rax
    rcx = v11739;

    // 0x180c24b4c: mov r12, rax
    r12 = v11739;

    // 0x180c24b7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v8710;

    // 0x180c24b9f: mov rdi, r14
    rdi = v11299;

    // 0x180c24ba2: xor rdi, rax
    rdi = v11841;

    // 0x180c24ba9: mov rcx, rdi
    rcx = v11852;

    // 0x180c24bb0: mov r12, rdi
    r12 = v11852;

    // 0x180c24be5: mov rdi, r14
    rdi = v11299;

    // 0x180c24be8: xor rdi, rax
    rdi = v11925;

    // 0x180c24bef: mov rcx, rdi
    rcx = v11936;

    // 0x180c24bf6: mov r12, rdi
    r12 = v11936;

    // 0x180c24c13: sub r12, r10
    r12 = v11992;

    // 0x180c24c16: sub r12, r8
    r12 = v12000;

    // 0x180c24c2d: add rsi, r10
    rsi = v12034;

    // 0x180c24c30: add rsi, r8
    rsi = v12042;

    // 0x180c24c44: mov r12, r9
    r12 = v11967;

    // 0x180c24c4e: add rcx, rax
    rcx = v12060;

    // 0x180c24c5d: mov rdx, rcx
    rdx = v12104;

    // 0x180c24c60: or rdx, rax
    rdx = v12106;

    // 0x180c24c66: lea rsi, [rcx + rax]
    rsi = v12106;

    // 0x180c24c73: add rdx, rcx
    rdx = v12117;

    // 0x180c24c94: or rdx, rdi
    rdx = v12176;

    // 0x180c24c9a: mov rsi, rcx
    rsi = v12199;

    // 0x180c24c9d: or rsi, rax
    rsi = v12106;

    // 0x180c24ca0: add rax, rcx
    rax = v12106;

    // 0x180c24caf: add rsi, rcx
    rsi = v12218;

    // 0x180c24cc6: or rsi, rdi
    rsi = v12275;

    // 0x180c24cd3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10008;

    // 0x180c24cda: mov r10, rbx
    r10 = v12298;

    // 0x180c24cdd: xor r10, r8
    r10 = v12296;

    // 0x180c24ce4: mov rcx, r10
    rcx = v12309;

    // 0x180c24ceb: mov rdi, r10
    rdi = v12309;

    // 0x180c24cff: mov r11, rbx
    r11 = v12298;

    // 0x180c24d02: xor r11, r9
    r11 = v12338;

    // 0x180c24d09: mov rcx, r11
    rcx = v12349;

    // 0x180c24d10: mov rax, r11
    rax = v12349;

    // 0x180c24d42: mov r9, rbx
    r9 = v12298;

    // 0x180c24d45: xor r9, rdi
    r9 = v12416;

    // 0x180c24d4c: mov rcx, r9
    rcx = v12427;

    // 0x180c24d53: mov r10, r9
    r10 = v12427;

    // 0x180c24d74: sub rsi, rdx
    rsi = v12289;

    // 0x180c24d8a: mov r9, rbx
    r9 = v12298;

    // 0x180c24d8d: xor r9, r8
    r9 = v12507;

    // 0x180c24d94: mov rcx, r9
    rcx = v12518;

    // 0x180c24d9b: mov r10, r9
    r10 = v12518;

    // 0x180c24da5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10959;

    // 0x180c24dac: mov r11, qword ptr [rbp - 0x90]
    r11 = v11284;

    // 0x180c24dd5: or rax, qword ptr [rbp - 0xb0]
    rax = v10620;

    // 0x180c24de4: mov r8, qword ptr [rbp - 0x50]
    r8 = v8776;

    // 0x180c24de8: sub r8, rdi
    r8 = v12619;

    // 0x180c24deb: mov rcx, r8
    rcx = v12621;

    // 0x180c24dee: mov r10, r8
    r10 = v12621;

    // 0x180c24df1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9303;

    // 0x180c24df5: imul rcx, r9
    rcx = v12629;

    // 0x180c24df9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v8889;

    // 0x180c24e00: sub r11, rdi
    r11 = v12639;

    // 0x180c24e03: sub r11, rcx
    r11 = t107;

    // 0x180c24e06: mov r13, qword ptr [rbp - 0x28]
    r13 = v11389;

    // 0x180c24e0a: imul r11, r13
    r11 = v12649;

    // 0x180c24e0e: sub r10, rcx
    r10 = t108;

    // 0x180c24e11: sub r10, r11
    r10 = t109;

    // 0x180c24e14: mov r8, qword ptr [rbp - 0x60]
    r8 = v8649;

    // 0x180c24e18: sub r8, rdi
    r8 = v12679;

    // 0x180c24e1b: sub r8, rcx
    r8 = t110;

    // 0x180c24e1e: add rcx, rdx
    rcx = v12635;

    // 0x180c24e21: add rcx, rsi
    rcx = v12697;

    // 0x180c24e24: mov r15, qword ptr [rbp - 0x20]
    r15 = v11501;

    // 0x180c24e2c: sub r8, r10
    r8 = v12689;

    // 0x180c24e2f: sub r8, r11
    r8 = t111;

    // 0x180c24e32: add rcx, r11
    rcx = t112;

    // 0x180c24e35: add rcx, r10
    rcx = v12735;

    // 0x180c24e38: or r12, qword ptr [rbp - 8]
    r12 = v11815;

    // 0x180c24e40: add rcx, r8
    rcx = v12743;

    // 0x180c24e43: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8474;

    // 0x180c24e4a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12085;

    // 0x180c24e55: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8845;

    // 0x180c24e5c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8863;

    // 0x180c24e63: sub rdi, rdx
    rdi = t113;

    // 0x180c24e66: mov rcx, r9
    rcx = v12633;

    // 0x180c24e69: mov r11, r9
    r11 = v12633;

    // 0x180c24e6c: imul rcx, rdi
    rcx = v12800;

    // 0x180c24e70: add rdx, rcx
    rdx = t114;

    // 0x180c24e73: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8902;

    // 0x180c24e7a: sub rsi, rdx
    rsi = t115;

    // 0x180c24e7d: imul rsi, r13
    rsi = v12826;

    // 0x180c24e81: add rcx, rsi
    rcx = t116;

    // 0x180c24e84: sub rdi, rcx
    rdi = t117;

    // 0x180c24e8b: mov r9, qword ptr [rbp - 0x18]
    r9 = v10884;

    // 0x180c24e8f: mov rcx, r9
    rcx = v12858;

    // 0x180c24e92: sub rcx, rdx
    rcx = t118;

    // 0x180c24e95: sub rcx, rdi
    rcx = v12862;

    // 0x180c24e98: sub rcx, rsi
    rcx = t119;

    // 0x180c24e9b: add rsi, rdx
    rsi = t120;

    // 0x180c24e9e: add rsi, rdi
    rsi = v12886;

    // 0x180c24ea9: add rsi, rcx
    rsi = v12894;

    // 0x180c24eb0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10168;

    // 0x180c24ecc: mov rdx, rcx
    rdx = v12948;

    // 0x180c24ecf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10246;

    // 0x180c24ee0: or rcx, rdx
    rcx = v12963;

    // 0x180c24ee3: mov r10, qword ptr [rbp - 0x40]
    r10 = v10279;

    // 0x180c24eeb: add r10, qword ptr [rbp - 0x48]
    r10 = v10200;

    // 0x180c24ef2: imul r10, rax
    r10 = v13006;

    // 0x180c24ef9: mov r8, qword ptr [rbp - 0x110]
    r8 = v8876;

    // 0x180c24f00: sub r8, r10
    r8 = v13026;

    // 0x180c24f03: mov rdx, r8
    rdx = v13028;

    // 0x180c24f06: imul rdx, r11
    rdx = v13036;

    // 0x180c24f0a: mov r11, rbx
    r11 = v12298;

    // 0x180c24f0d: sub r11, r10
    r11 = v13042;

    // 0x180c24f13: imul r11, qword ptr [rbp - 0x98]
    r11 = v13052;

    // 0x180c24f1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8725;

    // 0x180c24f1f: sub rcx, r10
    rcx = v13064;

    // 0x180c24f22: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9323;

    // 0x180c24f29: mov rdi, rcx
    rdi = v13066;

    // 0x180c24f3f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v13104;

    // 0x180c24f51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8606;

    // 0x180c24f65: mov rdx, r8
    rdx = v13028;

    // 0x180c24f68: sub rdx, rdi
    rdx = v13153;

    // 0x180c24f75: sub rsi, rdx
    rsi = v13175;

    // 0x180c24f78: mov r8, rdx
    r8 = v13171;

    // 0x180c24f88: add r10, rdi
    r10 = v13143;

    // 0x180c24f8b: add r10, rcx
    r10 = v13112;

    // 0x180c24f8e: add r10, r8
    r10 = v13211;

    // 0x180c24f95: mov rcx, rbx
    rcx = v13118;

    // 0x180c24fa8: mov r13, qword ptr [rbp - 0x70]
    r13 = v8954;

    // 0x180c24fac: mov rdi, r13
    rdi = v13250;

    // 0x180c24fb3: add rdi, r9
    rdi = v12858;

    // 0x180c24fb6: mov r8, r9
    r8 = v12858;

    // 0x180c24fbc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9387;

    // 0x180c24fc3: add r10, rdx
    r10 = v13219;

    // 0x180c24fcd: sub rbx, r8
    rbx = v13277;

    // 0x180c24fd8: mov r12, qword ptr [rbp - 0x118]
    r12 = v8915;

    // 0x180c24fdf: sub r12, rdx
    r12 = v13317;

    // 0x180c24fec: mov r9, qword ptr [rbp - 0x30]
    r9 = v9303;

    // 0x180c24ff0: imul rax, r9
    rax = v13327;

    // 0x180c24ffe: imul rcx, r9
    rcx = v13335;

    // 0x180c25002: imul r9, r12
    r9 = v13319;

    // 0x180c25006: mov r11, qword ptr [rbp - 0x60]
    r11 = v8649;

    // 0x180c2500a: sub r11, rdx
    r11 = v13345;

    // 0x180c2500d: sub r11, r9
    r11 = t121;

    // 0x180c25010: mov r15, qword ptr [rbp - 0x28]
    r15 = v11389;

    // 0x180c25014: imul r11, r15
    r11 = v13355;

    // 0x180c25018: sub r12, r9
    r12 = t122;

    // 0x180c2501b: sub r12, r11
    r12 = t123;

    // 0x180c2501e: mov r10, qword ptr [rbp - 0x120]
    r10 = v8928;

    // 0x180c25025: sub r10, rdx
    r10 = v13385;

    // 0x180c25028: sub r10, r9
    r10 = t124;

    // 0x180c2502b: add r9, r8
    r9 = v13341;

    // 0x180c2502e: add r9, rbx
    r9 = v13403;

    // 0x180c25031: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11501;

    // 0x180c25039: sub r10, r12
    r10 = v13395;

    // 0x180c2503c: sub r10, r11
    r10 = t125;

    // 0x180c2503f: add r9, r11
    r9 = t126;

    // 0x180c25042: add r9, r12
    r9 = v13441;

    // 0x180c25045: mov r11, qword ptr [rbp - 0x50]
    r11 = v12751;

    // 0x180c2504d: add r9, r10
    r9 = v13449;

    // 0x180c25057: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8941;

    // 0x180c2505e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v11047;

    // 0x180c25065: sub r8, rdx
    r8 = t127;

    // 0x180c2506c: add r8, rdx
    r8 = v13482;

    // 0x180c2508f: add rdx, rdi
    rdx = v13534;

    // 0x180c25092: sub rsi, rdi
    rsi = v13530;

    // 0x180c25095: or r11, rbx
    r11 = v13419;

    // 0x180c2509c: add rsi, rdx
    rsi = v13538;

    // 0x180c250d6: imul rdx, r15
    rdx = v13623;

    // 0x180c250ee: sub rcx, rsi
    rcx = v13635;

    // 0x180c25103: sub rcx, rdi
    rcx = v13657;

    // 0x180c2511e: add rdx, rsi
    rdx = v13701;

    // 0x180c25121: add rdx, rdi
    rdx = v13709;

    // 0x180c25124: add rdx, r8
    rdx = v13717;

    // 0x180c25138: mov r12, r14
    r12 = v12770;

    // 0x180c25142: pop rbp
    rbp = v7838;

    // 0x1803dd6df: mov rsp, r12
    rsp = v13751;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7841;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12762;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12917;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13284;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7613;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7856;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7853;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13463;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8048;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7847;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7844;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13498;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13565;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7838;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7655;

    // 0x18005cdf6: mov r15, r9
    r15 = v13807;

    // 0x18005cdf9: mov rbx, r8
    rbx = v13785;

    // 0x18005ce01: mov r9, rcx
    r9 = v13793;

    // 0x18005ce0e: mov rdi, rcx
    rdi = v13793;

    // 0x18005ce11: imul rdi, rdx
    rdi = t128;

    // 0x18005ce15: mov r8, rdi
    r8 = v13982;

    // 0x18005ce18: shr r8, 0x20
    r8 = t129;

    // 0x18005ce1c: mov rcx, rdi
    rcx = v13982;

    // 0x18005ce1f: shr rcx, 0x3c
    rcx = t130;

    // 0x18005ce23: shr r8, cl
    r8 = t131;

    // 0x18005d036: pop rbx
    rbx = v13813;

    // 0x18005d037: pop rbp
    rbp = v13835;

    // 0x18005d038: pop rdi
    rdi = v13779;

    // 0x18005d039: pop rsi
    rsi = v13821;

    // 0x18005d03a: pop r12
    r12 = v13815;

    // 0x18005d03c: pop r13
    r13 = v13825;

    // 0x18005d03e: pop r14
    r14 = v13805;

    // 0x18005d040: pop r15
    r15 = v13801;

    // 0x180390143: pop rax
    rax = v13833;

    // 0x18039025e: pop rbx
    rbx = v14028;

    // 0x18039025f: pop rax
    rax = v14117;

    // 0x1803901b4: pop rax
    rax = v14244;

    // 0x18156eb48: mov rax, qword ptr [r12]
    rax = v14671;

    // 0x181672887: mov rbp, rsp
    rbp = v14764;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v14392;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v14405;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v14725;

    // 0x1816728b6: mov rdx, rax
    rdx = v14794;

    // 0x1816728cc: mov rbx, rdi
    rbx = v14820;

    // 0x1816728e9: mov r8, rdi
    r8 = v14852;

    // 0x1816728f6: mov rax, rsi
    rax = v14858;

    // 0x181672909: imul rdi, r8
    rdi = v14878;

    // 0x18167290d: mov r15, r8
    r15 = v14854;

    // 0x181672921: mov r8, r9
    r8 = v14788;

    // 0x181672924: xor r8, rax
    r8 = v14911;

    // 0x18167292b: mov rcx, r8
    rcx = v14922;

    // 0x181672932: mov r11, r8
    r11 = v14922;

    // 0x181672954: mov rdi, r9
    rdi = v14788;

    // 0x181672957: xor rdi, rax
    rdi = v14981;

    // 0x18167295e: mov rcx, rdi
    rcx = v14992;

    // 0x181672965: mov r8, rdi
    r8 = v14992;

    // 0x181672990: mov r8, r9
    r8 = v14788;

    // 0x181672993: mov r13, r9
    r13 = v14788;

    // 0x18167299a: xor r8, rax
    r8 = v15048;

    // 0x1816729a1: mov rcx, r8
    rcx = v15072;

    // 0x1816729a8: mov r9, r8
    r9 = v15072;

    // 0x1816729df: mov r8, r13
    r8 = v15052;

    // 0x1816729e2: xor r8, rdi
    r8 = v15155;

    // 0x1816729e9: mov rcx, r8
    rcx = v15166;

    // 0x1816729f0: mov r9, r8
    r9 = v15166;

    // 0x181672a1b: mov rdi, rcx
    rdi = v15227;

    // 0x181672a2c: mov rdx, r14
    rdx = v14790;

    // 0x181672a59: mov rcx, rdi
    rcx = v15234;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v14228;

    // 0x181672a6c: imul rax, r15
    rax = v15277;

    // 0x181672a83: mov r13, rdi
    r13 = v15333;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v14034;

    // 0x181672a95: mov r8, r15
    r8 = v15337;

    // 0x181672a98: and r8, rcx
    r8 = t132;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t133;

    // 0x181672a9f: and rcx, rdi
    rcx = t134;

    // 0x181672aa2: mov r9, r15
    r9 = v15337;

    // 0x181672aa5: shr r9, 0x28
    r9 = t135;

    // 0x181672aac: adc r9d, 0
    r9 = t136;

    // 0x181672ab0: shl r9, 0x28
    r9 = t137;

    // 0x181672ac1: add rcx, r8
    rcx = t138;

    // 0x181672ac4: add rcx, r9
    rcx = t139;

    // 0x181672ac7: sub rcx, r10
    rcx = t140;

    // 0x181672aca: sub rcx, rax
    rcx = t141;

    // 0x181672acd: imul rcx, r13
    rcx = v15426;

    // 0x181672af9: sub r8, rcx
    r8 = t142;

    // 0x181672afc: add r11, rcx
    r11 = t143;

    // 0x181672aff: imul r8, r14
    r8 = v15511;

    // 0x181672b03: add r11, r8
    r11 = t144;

    // 0x181672b27: mov rcx, rbx
    rcx = v14822;

    // 0x181672b2a: or rcx, r13
    rcx = v15335;

    // 0x181672b2d: imul r14, rcx
    r14 = v15569;

    // 0x181672b3e: mov r13, r10
    r13 = v14786;

    // 0x181672b55: mov esi, r15d
    rsi = t145;

    // 0x181672b58: and esi, r8d
    rsi = t146;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t147;

    // 0x181672b5f: mov ecx, eax
    rcx = t147;

    // 0x181672b61: and ecx, r8d
    rcx = t148;

    // 0x181672b64: mov r9, r15
    r9 = v15337;

    // 0x181672b67: shr r9, 0x15
    r9 = t149;

    // 0x181672b6b: mov ebx, r9d
    rbx = t150;

    // 0x181672b6e: and ebx, r8d
    rbx = t151;

    // 0x181672b73: adc r9d, 0
    r9 = t152;

    // 0x181672b77: mov esi, r9d
    rsi = t152;

    // 0x181672b7a: shl r9, 0x15
    r9 = t153;

    // 0x181672b7e: or rcx, r9
    rcx = t154;

    // 0x181672b81: and esi, r8d
    rsi = t155;

    // 0x181672b84: mov r9, r15
    r9 = v15337;

    // 0x181672b87: shr r9, 0x2a
    r9 = t156;

    // 0x181672b8b: mov r10d, r9d
    r10 = t157;

    // 0x181672b8e: and r10d, r8d
    r10 = t158;

    // 0x181672b93: adc r9d, 0
    r9 = t159;

    // 0x181672b97: mov esi, r9d
    rsi = t159;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t160;

    // 0x181672ba8: and rcx, rbx
    rcx = t161;

    // 0x181672bab: or rcx, r9
    rcx = t162;

    // 0x181672bae: and esi, r8d
    rsi = t163;

    // 0x181672bb1: mov r9, r15
    r9 = v15337;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t164;

    // 0x181672bbb: seta bl
    rbx = t165;

    // 0x181672bbe: xor bl, r9b
    rbx = t166;

    // 0x181672bc1: movzx esi, bl
    rsi = t167;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t168;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t169;

    // 0x181672bcd: or rcx, rsi
    rcx = t170;

    // 0x181672bda: mov r10, r15
    r10 = v15337;

    // 0x181672bdd: mov r9, r15
    r9 = v15337;

    // 0x181672be0: and r9, rsi
    r9 = t171;

    // 0x181672be3: and rdi, rsi
    rdi = t172;

    // 0x181672be6: shr r15, 0x25
    r15 = t173;

    // 0x181672bed: adc r15d, 0
    r15 = t174;

    // 0x181672bf1: shl r15, 0x25
    r15 = t175;

    // 0x181672bf5: or r15, rdi
    r15 = t176;

    // 0x181672bf8: sub r15, rcx
    r15 = t177;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v14854;

    // 0x181672bff: imul r15, r8
    r15 = v15894;

    // 0x181672c03: add r15, rcx
    r15 = t178;

    // 0x181672c20: mov rsi, r13
    rsi = v15600;

    // 0x181672c23: sub rsi, r15
    rsi = t179;

    // 0x181672c26: add rcx, rsi
    rcx = t180;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v15335;

    // 0x181672c2d: imul rcx, r13
    rcx = v15945;

    // 0x181672c36: mov edi, r10d
    rdi = t181;

    // 0x181672c39: and edi, esi
    rdi = t182;

    // 0x181672c3b: and eax, esi
    rax = t183;

    // 0x181672c3d: mov r9, r10
    r9 = v15838;

    // 0x181672c44: shr r9, 0x1e
    r9 = t184;

    // 0x181672c48: mov ebx, r9d
    rbx = t185;

    // 0x181672c4b: and ebx, esi
    rbx = t186;

    // 0x181672c4f: adc r9d, 0
    r9 = t187;

    // 0x181672c53: and esi, r9d
    rsi = t188;

    // 0x181672c56: shl r9, 0x1e
    r9 = t189;

    // 0x181672c5a: or rax, r9
    rax = t190;

    // 0x181672c5d: mov rdi, r10
    rdi = v15838;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t191;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v14704;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v14004;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v13997;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v13978;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14049;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v13976;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v14241;

    // 0x181672cc2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v14040;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v14043;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14951;

    // 0x181672ceb: mov rsi, qword ptr [rsi + rdx]
    rsi = v8863;

    // 0x181672cf9: mov r9, qword ptr [rdx + r11]
    r9 = v8863;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15613;

    // 0x181672d08: adc dil, 0
    rdi = t192;

    // 0x181672d16: and r11, rax
    r11 = t193;

    // 0x181672d19: movzx eax, dil
    rax = t194;

    // 0x181672d1d: shl rax, 0x3c
    rax = t195;

    // 0x181672d21: sub r11, r15
    r11 = t196;

    // 0x181672d24: add r11, rax
    r11 = t197;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = t198;

    // 0x181672d2f: sub r11, rcx
    r11 = t199;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v15249;

    // 0x181672d60: imul rdi, r8
    rdi = v16298;

    // 0x181672d84: imul rcx, r13
    rcx = v16337;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v15466;

    // 0x181672db3: imul rdx, rax
    rdx = v16376;

    // 0x181672dbe: imul r11, rax
    r11 = v16260;

    // 0x181672dc2: mov rax, r9
    rax = v16192;

    // 0x181672dc5: mov r8d, eax
    r8 = t200;

    // 0x181672dc8: mov r14, rsi
    r14 = v16188;

    // 0x181672dcb: sub r8d, r14d
    r8 = t201;

    // 0x181672dce: mov ecx, r14d
    rcx = t202;

    // 0x181672dd1: neg ecx
    rcx = t203;

    // 0x181672dd8: and ecx, edx
    rcx = t204;

    // 0x181672dda: and r8d, edx
    r8 = t205;

    // 0x181672de2: mov rdx, r9
    rdx = v16192;

    // 0x181672de9: shr rdx, 0x15
    rdx = t206;

    // 0x181672ded: mov rax, rsi
    rax = v16188;

    // 0x181672df4: shr rax, 0x15
    rax = t207;

    // 0x181672dfe: seta r13b
    r13 = t208;

    // 0x181672e07: setne r15b
    r15 = t209;

    // 0x181672e0b: add edx, r13d
    rdx = t210;

    // 0x181672e0e: mov ecx, edx
    rcx = t210;

    // 0x181672e10: sub ecx, eax
    rcx = t211;

    // 0x181672e12: sub ecx, r15d
    rcx = t212;

    // 0x181672e15: mov esi, ecx
    rsi = t212;

    // 0x181672e17: shl rcx, 0x15
    rcx = t213;

    // 0x181672e1b: or r8, rcx
    r8 = t214;

    // 0x181672e1e: and esi, ebx
    rsi = t215;

    // 0x181672e20: mov rcx, r9
    rcx = v16192;

    // 0x181672e23: shr rcx, 0x2a
    rcx = t216;

    // 0x181672e27: shr r14, 0x2a
    r14 = t217;

    // 0x181672e2b: add eax, r15d
    rax = t218;

    // 0x181672e2e: neg eax
    rax = t219;

    // 0x181672e30: and eax, ebx
    rax = t220;

    // 0x181672e37: seta r9b
    r9 = t221;

    // 0x181672e43: sete dil
    rdi = t222;

    // 0x181672e4b: mov r12d, edi
    r12 = t223;

    // 0x181672e4e: and r12d, r13d
    r12 = t224;

    // 0x181672e51: or r12d, r9d
    r12 = t225;

    // 0x181672e5b: setne r10b
    r10 = t226;

    // 0x181672e5f: sete bl
    rbx = t227;

    // 0x181672e62: add r12d, ecx
    r12 = t228;

    // 0x181672e6f: and r8, rax
    r8 = t229;

    // 0x181672e72: mov eax, ebx
    rax = t230;

    // 0x181672e74: and eax, r15d
    rax = t231;

    // 0x181672e77: or eax, r10d
    rax = t232;

    // 0x181672e7a: mov ecx, r12d
    rcx = t228;

    // 0x181672e7d: sub ecx, r14d
    rcx = t233;

    // 0x181672e80: sub ecx, eax
    rcx = t234;

    // 0x181672e82: mov edx, ecx
    rdx = t234;

    // 0x181672e84: shl rcx, 0x2a
    rcx = t235;

    // 0x181672e88: or r8, rcx
    r8 = t236;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v16192;

    // 0x181672e8f: shr rcx, 0x3f
    rcx = t237;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16188;

    // 0x181672e97: shr rsi, 0x3f
    rsi = t238;

    // 0x181672e9d: add eax, r14d
    rax = t239;

    // 0x181672ea5: and edx, ecx
    rdx = t240;

    // 0x181672ea7: neg eax
    rax = t241;

    // 0x181672ea9: and eax, ecx
    rax = t242;

    // 0x181672ead: seta cl
    rcx = t243;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16247;

    // 0x181672eb8: and dil, r13b
    rdi = t244;

    // 0x181672ebb: or r9b, dil
    r9 = t245;

    // 0x181672ec5: sete dl
    rdx = t246;

    // 0x181672ec8: and dl, r9b
    rdx = t247;

    // 0x181672ecb: and bl, r15b
    rbx = t248;

    // 0x181672ece: or r10b, bl
    r10 = t249;

    // 0x181672ed1: or dl, cl
    rdx = t250;

    // 0x181672ed5: setne al
    rax = t251;

    // 0x181672ed8: sete cl
    rcx = t252;

    // 0x181672edb: and cl, r10b
    rcx = t253;

    // 0x181672ede: or cl, al
    rcx = t254;

    // 0x181672ee0: xor cl, sil
    rcx = t254;

    // 0x181672ee3: xor cl, dl
    rcx = t255;

    // 0x181672ee5: movzx eax, cl
    rax = t256;

    // 0x181672ee8: shl rax, 0x3f
    rax = t257;

    // 0x181672eec: btr r8, 0x3f
    r8 = t258;

    // 0x181672ef1: or r8, rax
    r8 = t259;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16171;

    // 0x181672ef8: sub rcx, r8
    rcx = t260;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v14854;

    // 0x181672eff: imul rcx, r15
    rcx = v16994;

    // 0x181672f03: mov rax, r11
    rax = v16879;

    // 0x181672f06: sub rax, r8
    rax = t261;

    // 0x181672f11: sub rax, rcx
    rax = t262;

    // 0x181672f14: mov rdx, rcx
    rdx = v17004;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v15249;

    // 0x181672f28: sub rcx, r8
    rcx = t263;

    // 0x181672f2b: sub rcx, rdx
    rcx = t264;

    // 0x181672f2e: add rdx, r8
    rdx = t265;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v15335;

    // 0x181672f35: imul rax, r12
    rax = v17040;

    // 0x181672f39: add rdx, rax
    rdx = t266;

    // 0x181672f3c: sub rcx, rax
    rcx = t267;

    // 0x181672f49: add r8, rcx
    r8 = t268;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v14788;

    // 0x181672f5a: mov rsi, r14
    rsi = v17119;

    // 0x181672f5d: xor rsi, rax
    rsi = v17117;

    // 0x181672f64: mov rcx, rsi
    rcx = v17130;

    // 0x181672f6b: mov rdi, rsi
    rdi = v17130;

    // 0x181672f75: imul r8, qword ptr [rbp - 8]
    r8 = v17109;

    // 0x181672f7a: add r8, rdx
    r8 = t269;

    // 0x181672f9f: mov rdx, r14
    rdx = v17119;

    // 0x181672fa2: xor rdx, rdi
    rdx = v17199;

    // 0x181672fa9: mov rcx, rdx
    rcx = v17210;

    // 0x181672fb0: mov rsi, rdx
    rsi = v17210;

    // 0x181672fc7: mov r10, r14
    r10 = v17119;

    // 0x181672fca: xor r10, r9
    r10 = v17246;

    // 0x181672fd1: mov rcx, r10
    rcx = v17257;

    // 0x181672fd8: mov rdx, r10
    rdx = v17257;

    // 0x181672ffa: mov r9, r14
    r9 = v17119;

    // 0x181672ffd: xor r9, rdi
    r9 = v17308;

    // 0x181673004: mov rcx, r9
    rcx = v17319;

    // 0x18167300b: mov r10, r9
    r10 = v17319;

    // 0x18167304e: sub rsi, rax
    rsi = v17397;

    // 0x181673059: imul rsi, r9
    rsi = v17399;

    // 0x18167306d: mov r9, r14
    r9 = v17119;

    // 0x181673070: xor r9, rdi
    r9 = v17433;

    // 0x181673077: mov rcx, r9
    rcx = v17444;

    // 0x18167307e: mov r10, r9
    r10 = v17444;

    // 0x1816730a8: mov r15, rdi
    r15 = v17515;

    // 0x1816730b5: mov r9, r14
    r9 = v17119;

    // 0x1816730b8: xor r9, rdi
    r9 = v17519;

    // 0x1816730bf: mov rcx, r9
    rcx = v17530;

    // 0x1816730c6: mov r10, r9
    r10 = v17530;

    // 0x1816730e4: add rsi, rax
    rsi = v17420;

    // 0x1816730fb: add rdi, rsi
    rdi = v17597;

    // 0x181673108: mov rsi, r11
    rsi = v16879;

    // 0x18167310b: xor rsi, rdx
    rsi = v17635;

    // 0x181673112: mov rcx, rsi
    rcx = v17646;

    // 0x181673119: mov rax, rsi
    rax = v17646;

    // 0x181673130: mov r10, r11
    r10 = v16879;

    // 0x181673133: xor r10, r9
    r10 = v17682;

    // 0x18167313a: mov rcx, r10
    rcx = v17693;

    // 0x181673141: mov rsi, r10
    rsi = v17693;

    // 0x181673163: mov r9, r11
    r9 = v16879;

    // 0x181673166: xor r9, rdx
    r9 = v17744;

    // 0x18167316d: mov rcx, r9
    rcx = v17755;

    // 0x181673174: mov r10, r9
    r10 = v17755;

    // 0x1816731a2: mov r10, r12
    r10 = v17085;

    // 0x1816731c2: imul r15, rsi
    r15 = v17833;

    // 0x1816731d6: mov rbx, r11
    rbx = v16879;

    // 0x1816731e0: mov r9, r11
    r9 = v16879;

    // 0x1816731e3: xor r9, rsi
    r9 = v17867;

    // 0x1816731ea: mov rcx, r9
    rcx = v17891;

    // 0x1816731f1: mov r11, r9
    r11 = v17891;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v16406;

    // 0x181673241: mov rsi, rbx
    rsi = v17869;

    // 0x181673244: xor rsi, rdx
    rsi = v17983;

    // 0x18167324b: mov rcx, rsi
    rcx = v17994;

    // 0x181673252: mov r8, rsi
    r8 = v17994;

    // 0x18167326a: mov rax, r8
    rax = v18034;

    // 0x18167328a: mov rsi, r14
    rsi = v17119;

    // 0x18167328d: xor rsi, rax
    rsi = v18080;

    // 0x181673294: mov rcx, rsi
    rcx = v18091;

    // 0x18167329b: mov r9, rsi
    r9 = v18091;

    // 0x1816732b2: mov rbx, r14
    rbx = v17119;

    // 0x1816732b5: xor rbx, r11
    rbx = v18127;

    // 0x1816732bc: mov rcx, rbx
    rcx = v18138;

    // 0x1816732c3: mov rsi, rbx
    rsi = v18138;

    // 0x1816732e5: mov r11, r14
    r11 = v17119;

    // 0x1816732e8: xor r11, rax
    r11 = v18189;

    // 0x1816732ef: mov rcx, r11
    rcx = v18200;

    // 0x1816732f6: mov rbx, r11
    rbx = v18200;

    // 0x181673328: mov r8, r13
    r8 = v17052;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v15466;

    // 0x181673335: lea rsi, [r15 + rdx]
    rsi = v17854;

    // 0x181673350: imul rax, rbx
    rax = v18294;

    // 0x181673367: mov r10, r14
    r10 = v17119;

    // 0x18167336a: mov r13, r14
    r13 = v17119;

    // 0x18167336d: xor r13, r11
    r13 = v18335;

    // 0x181673374: mov rcx, r13
    rcx = v18348;

    // 0x18167337b: mov r14, r13
    r14 = v18348;

    // 0x1816733b3: mov rbx, r10
    rbx = v18337;

    // 0x1816733b6: xor rbx, r11
    rbx = v18423;

    // 0x1816733bd: mov rcx, rbx
    rcx = v18434;

    // 0x1816733c4: mov r14, rbx
    r14 = v18434;

    // 0x1816733de: sub r14, rdx
    r14 = v18489;

    // 0x18167340c: add rbx, rcx
    rbx = v18541;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v15838;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16080;

    // 0x18167341e: sub rdi, r11
    rdi = t270;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v17561;

    // 0x181673425: mov rax, r14
    rax = v18584;

    // 0x181673439: sub rcx, r11
    rcx = t271;

    // 0x18167343c: sub rcx, rax
    rcx = v18601;

    // 0x181673449: add rdx, rcx
    rdx = t272;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v17841;

    // 0x181673453: imul rdx, r9
    rdx = v18619;

    // 0x181673457: add rdx, rax
    rdx = v18629;

    // 0x18167345a: mov rcx, rdi
    rcx = v18576;

    // 0x18167345d: sub rcx, rdx
    rcx = t273;

    // 0x181673464: add rcx, rdx
    rcx = v18633;

    // 0x181673480: add r8, rdi
    r8 = v18669;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v17407;

    // 0x181673487: imul r8, rsi
    r8 = v18671;

    // 0x1816734a3: sub rdi, rax
    rdi = v18685;

    // 0x1816734b3: imul rax, r9
    rax = v18728;

    // 0x1816734cb: mov r10, r12
    r10 = v17976;

    // 0x1816734d6: sub rdi, rax
    rdi = v18751;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v18302;

    // 0x1816734ea: imul r15, rax
    r15 = v18796;

    // 0x181673509: or r13, rax
    r13 = v18804;

    // 0x18167350c: mov rax, rcx
    rax = v18655;

    // 0x18167350f: neg rax
    rax = t274;

    // 0x181673512: imul rax, r13
    rax = v18852;

    // 0x181673516: add rax, rcx
    rax = t275;

    // 0x181673519: add rax, r11
    rax = t276;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14667;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v15249;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v14820;

    // 0x181673547: or rdi, r9
    rdi = v18627;

    // 0x18167354a: mov r12, r14
    r12 = v18584;

    // 0x18167354d: or rdi, r14
    rdi = v18933;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v16119;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v16192;

    // 0x18167355b: sub rax, r14
    rax = t277;

    // 0x181673561: or rdi, r10
    rdi = v18961;

    // 0x181673564: imul rdi, rax
    rdi = v18953;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v16093;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16879;

    // 0x181673576: sub rax, rcx
    rax = v18979;

    // 0x181673579: mov rbx, r12
    rbx = v18940;

    // 0x181673580: add rdi, r14
    rdi = t278;

    // 0x181673583: sub r14, rcx
    r14 = v18951;

    // 0x181673586: sub r14, rbx
    r14 = v19005;

    // 0x181673589: imul r14, r9
    r14 = v19013;

    // 0x18167358d: add r14, rbx
    r14 = v19021;

    // 0x181673590: add rcx, r14
    rcx = v19025;

    // 0x181673593: sub rax, r14
    rax = t279;

    // 0x18167359a: add rcx, rax
    rcx = v19033;

    // 0x18167359d: add rax, r14
    rax = v19025;

    // 0x1816735a0: neg rax
    rax = t280;

    // 0x1816735a3: imul rax, r13
    rax = v19069;

    // 0x1816735a7: add rax, rcx
    rax = t281;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15613;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v16188;

    // 0x1816735b9: sub rcx, rax
    rcx = t282;

    // 0x1816735bc: imul rcx, rsi
    rcx = v19104;

    // 0x1816735c0: add rcx, rax
    rcx = t283;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v16106;

    // 0x1816735ca: sub rdx, rcx
    rdx = t284;

    // 0x1816735cd: mov rbx, r12
    rbx = v18940;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15838;

    // 0x1816735d8: sub rsi, rcx
    rsi = t285;

    // 0x1816735db: sub rsi, rbx
    rsi = v19142;

    // 0x1816735de: imul rsi, r9
    rsi = v19150;

    // 0x1816735e2: lea r14, [rbx + rsi]
    r14 = v19158;

    // 0x1816735e6: sub rdx, r14
    rdx = t286;

    // 0x1816735e9: add r14, rcx
    r14 = t287;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v14786;

    // 0x1816735f0: sub rax, rcx
    rax = t288;

    // 0x1816735f3: add rax, r11
    rax = t289;

    // 0x1816735f6: sub rax, rbx
    rax = v19190;

    // 0x1816735f9: sub rax, rsi
    rax = t290;

    // 0x181673600: add r14, rdx
    r14 = v19172;

    // 0x181673603: sub rax, rdx
    rax = v19206;

    // 0x181673610: add r11, rax
    r11 = t291;

    // 0x181673613: imul r11, r13
    r11 = v19236;

    // 0x181673617: add r11, r14
    r11 = t292;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14667;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v16132;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v16145;

    // 0x18167363a: sub rax, rcx
    rax = t293;

    // 0x18167363d: mov rdi, r12
    rdi = v18940;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v16158;

    // 0x18167364b: sub rsi, rcx
    rsi = t294;

    // 0x18167364e: sub rsi, rdi
    rsi = v19300;

    // 0x181673651: imul rsi, r9
    rsi = v19308;

    // 0x181673655: add rsi, rdi
    rsi = v19316;

    // 0x181673658: add rcx, rsi
    rcx = t295;

    // 0x18167365b: sub rax, rsi
    rax = t296;

    // 0x181673662: add rcx, rax
    rcx = v19328;

    // 0x181673665: add rax, rsi
    rax = v19320;

    // 0x181673668: neg rax
    rax = t297;

    // 0x18167366b: imul rax, r13
    rax = v19364;

    // 0x18167366f: add rax, rcx
    rax = t298;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v17407;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v14788;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v16985;

    // 0x181673685: sub rdi, rax
    rdi = t299;

    // 0x181673688: imul r12, rdi
    r12 = v19406;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17010;

    // 0x181673690: sub rcx, r12
    rcx = t300;

    // 0x181673693: imul rcx, r9
    rcx = v19420;

    // 0x181673697: or r13, r10
    r13 = v18843;

    // 0x18167369a: add rax, r12
    rax = t301;

    // 0x18167369d: sub rdi, r12
    rdi = t302;

    // 0x1816736a0: add rax, rcx
    rax = t303;

    // 0x1816736a3: sub rdi, rcx
    rdi = t304;

    // 0x1816736a6: imul rdi, r13
    rdi = v19463;

    // 0x1816736aa: add rdi, rax
    rdi = t305;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v19523;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v19539;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v19555;

    // 0x181673701: mov r12, rdx
    r12 = v19256;

    // 0x18167370b: pop rbp
    rbp = v14031;

    // 0x1803b5dcb: mov rsp, r12
    rsp = v19589;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14034;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18872;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19081;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19248;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13797;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18997;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14046;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19376;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14241;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14040;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14037;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14043;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19475;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14031;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13839;

    // 0x180019c50: mov r15, r8
    r15 = v19623;

    // 0x180019c53: mov rbp, rdx
    rbp = v19633;

    // 0x180019c56: mov rsi, rcx
    rsi = v19631;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v17163;

    // 0x180019c6b: mov rdi, r9
    rdi = v19645;

    // 0x180019c6e: imul rdi, rdx
    rdi = t306;

    // 0x180019c72: mov r8, rdi
    r8 = v19811;

    // 0x180019c75: shr r8, 0x20
    r8 = t307;

    // 0x180019c79: mov rcx, rdi
    rcx = v19811;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t308;

    // 0x180019c80: shr r8, cl
    r8 = t309;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v19850;

    // 0x180019c97: sub rcx, r12
    rcx = v19852;

    // 0x180019ca3: xor rdi, r8
    rdi = t310;

    // 0x180019ca6: imul rdi, rdx
    rdi = t311;

    // 0x180019caa: xor rdi, r9
    rdi = t312;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v19848;

    // 0x180019cb8: sub rcx, r13
    rcx = v19902;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v19805;

    // 0x180019cc4: sub rax, r13
    rax = v19850;

    // 0x180019cd1: imul rcx, rdi
    rcx = t313;

    // 0x180019cdf: xor r15, rcx
    r15 = t314;

    // 0x180019ce7: mov rbp, rax
    rbp = v19925;

    // 0x180019cea: mov ecx, r15d
    rcx = t315;

    // 0x180019cfa: imul rcx, rdi
    rcx = t316;

    // 0x180019d08: xor rdx, rcx
    rdx = t317;

    // 0x180019d0b: mov rcx, rdx
    rcx = v19979;

    // 0x180019d0e: xor rcx, rbp
    rcx = v19986;

    // 0x180019d11: add rbp, rax
    rbp = v19925;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t318;

    // 0x180019d23: cmova rbp, rdx
    rbp = t319;

    // 0x180019d31: imul rax, rdi
    rax = t320;

    // 0x180019d44: xor rcx, r9
    rcx = t321;

    // 0x180019d47: xor rcx, rax
    rcx = t322;

    // 0x180019d54: imul rax, rdi
    rax = t323;

    // 0x180019d5f: sub r8, rax
    r8 = t324;

    // 0x180019d62: mov rdx, rbp
    rdx = v20032;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t332;
    *(uint8_t*)0x7fff001fee7e = t333;
    *(uint8_t*)0x7fff001fee7d = t334;
    *(uint8_t*)0x7fff001fee7c = t335;
    *(uint8_t*)0x7fff001fee7b = t336;
    *(uint8_t*)0x7fff001fee7a = t337;
    *(uint8_t*)0x7fff001fee79 = t338;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t346;
    *(uint8_t*)0x7fff001feebe = t347;
    *(uint8_t*)0x7fff001feebd = t348;
    *(uint8_t*)0x7fff001feebc = t349;
    *(uint8_t*)0x7fff001feebb = t350;
    *(uint8_t*)0x7fff001feeba = t351;
    *(uint8_t*)0x7fff001feeb9 = t352;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t353;
    *(uint8_t*)0x7fff001feec6 = t354;
    *(uint8_t*)0x7fff001feec5 = t355;
    *(uint8_t*)0x7fff001feec4 = t356;
    *(uint8_t*)0x7fff001feec3 = t357;
    *(uint8_t*)0x7fff001feec2 = t358;
    *(uint8_t*)0x7fff001feec1 = t359;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t360;
    *(uint8_t*)0x7fff001feee6 = t361;
    *(uint8_t*)0x7fff001feee5 = t362;
    *(uint8_t*)0x7fff001feee4 = t363;
    *(uint8_t*)0x7fff001feee3 = t364;
    *(uint8_t*)0x7fff001feee2 = t365;
    *(uint8_t*)0x7fff001feee1 = t366;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t367;
    *(uint8_t*)0x7fff001feefe = t368;
    *(uint8_t*)0x7fff001feefd = t369;
    *(uint8_t*)0x7fff001feefc = t370;
    *(uint8_t*)0x7fff001feefb = t371;
    *(uint8_t*)0x7fff001feefa = t372;
    *(uint8_t*)0x7fff001feef9 = t373;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t374;
    *(uint8_t*)0x7fff001fef0e = t375;
    *(uint8_t*)0x7fff001fef0d = t376;
    *(uint8_t*)0x7fff001fef0c = t377;
    *(uint8_t*)0x7fff001fef0b = t378;
    *(uint8_t*)0x7fff001fef0a = t379;
    *(uint8_t*)0x7fff001fef09 = t380;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t381;
    *(uint8_t*)0x7fff001fef36 = t382;
    *(uint8_t*)0x7fff001fef35 = t383;
    *(uint8_t*)0x7fff001fef34 = t384;
    *(uint8_t*)0x7fff001fef33 = t385;
    *(uint8_t*)0x7fff001fef32 = t386;
    *(uint8_t*)0x7fff001fef31 = t387;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t388;
    *(uint8_t*)0x7fff001fef66 = t389;
    *(uint8_t*)0x7fff001fef65 = t390;
    *(uint8_t*)0x7fff001fef64 = t391;
    *(uint8_t*)0x7fff001fef63 = t392;
    *(uint8_t*)0x7fff001fef62 = t393;
    *(uint8_t*)0x7fff001fef61 = t394;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t395;
    *(uint8_t*)0x7fff001fef7e = t396;
    *(uint8_t*)0x7fff001fef7d = t397;
    *(uint8_t*)0x7fff001fef7c = t398;
    *(uint8_t*)0x7fff001fef7b = t399;
    *(uint8_t*)0x7fff001fef7a = t400;
    *(uint8_t*)0x7fff001fef79 = t401;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t402;
    *(uint8_t*)0x7fff001fefbe = t403;
    *(uint8_t*)0x7fff001fefbd = t404;
    *(uint8_t*)0x7fff001fefbc = t405;
    *(uint8_t*)0x7fff001fefbb = t406;
    *(uint8_t*)0x7fff001fefba = t407;
    *(uint8_t*)0x7fff001fefb9 = t408;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18040907b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016c6be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016c6cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t402;
    *(uint8_t*)0x7fff001fee36 = t403;
    *(uint8_t*)0x7fff001fee35 = t404;
    *(uint8_t*)0x7fff001fee34 = t405;
    *(uint8_t*)0x7fff001fee33 = t406;
    *(uint8_t*)0x7fff001fee32 = t407;
    *(uint8_t*)0x7fff001fee31 = t408;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa23f431a7347cdd;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v2826;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa23f431a7347cde;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2957;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3233;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3299;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf175bd5046401aa6;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t409;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t410;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3341;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xb61fca577fca8fbe;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3472;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3255;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3619;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t413;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t417;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t418;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t420;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t423;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t428;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t431;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t432;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t442;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t443;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4073;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t446;
    *(uint8_t*)0x7fff001fedf6 = t447;
    *(uint8_t*)0x7fff001fedf5 = t448;
    *(uint8_t*)0x7fff001fedf4 = t449;
    *(uint8_t*)0x7fff001fedf3 = t450;
    *(uint8_t*)0x7fff001fedf2 = t451;
    *(uint8_t*)0x7fff001fedf1 = t452;
    *(uint64_t*)0x7fff001fedf0 = v4086;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t453;
    *(uint8_t*)0x7fff001fed76 = t454;
    *(uint8_t*)0x7fff001fed75 = t455;
    *(uint8_t*)0x7fff001fed74 = t456;
    *(uint8_t*)0x7fff001fed73 = t457;
    *(uint8_t*)0x7fff001fed72 = t458;
    *(uint8_t*)0x7fff001fed71 = t459;
    *(uint64_t*)0x7fff001fed70 = v4099;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t460;
    *(uint8_t*)0x7fff001fed6e = t461;
    *(uint8_t*)0x7fff001fed6d = t462;
    *(uint8_t*)0x7fff001fed6c = t463;
    *(uint8_t*)0x7fff001fed6b = t464;
    *(uint8_t*)0x7fff001fed6a = t465;
    *(uint8_t*)0x7fff001fed69 = t466;
    *(uint64_t*)0x7fff001fed68 = v4112;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t467;
    *(uint8_t*)0x7fff001fed7e = t468;
    *(uint8_t*)0x7fff001fed7d = t469;
    *(uint8_t*)0x7fff001fed7c = t470;
    *(uint8_t*)0x7fff001fed7b = t471;
    *(uint8_t*)0x7fff001fed7a = t472;
    *(uint8_t*)0x7fff001fed79 = t473;
    *(uint64_t*)0x7fff001fed78 = v4125;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t474;
    *(uint8_t*)0x7fff001fed5e = t475;
    *(uint8_t*)0x7fff001fed5d = t476;
    *(uint8_t*)0x7fff001fed5c = t477;
    *(uint8_t*)0x7fff001fed5b = t478;
    *(uint8_t*)0x7fff001fed5a = t479;
    *(uint8_t*)0x7fff001fed59 = t480;
    *(uint64_t*)0x7fff001fed58 = v4138;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t481;
    *(uint8_t*)0x7fff001fed66 = t482;
    *(uint8_t*)0x7fff001fed65 = t483;
    *(uint8_t*)0x7fff001fed64 = t484;
    *(uint8_t*)0x7fff001fed63 = t485;
    *(uint8_t*)0x7fff001fed62 = t486;
    *(uint8_t*)0x7fff001fed61 = t487;
    *(uint64_t*)0x7fff001fed60 = v4151;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4164;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t488;
    *(uint8_t*)0x7fff001fede6 = t489;
    *(uint8_t*)0x7fff001fede5 = t490;
    *(uint8_t*)0x7fff001fede4 = t491;
    *(uint8_t*)0x7fff001fede3 = t492;
    *(uint8_t*)0x7fff001fede2 = t493;
    *(uint8_t*)0x7fff001fede1 = t494;
    *(uint64_t*)0x7fff001fede0 = v4177;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint32_t*)0x7fff001ff140 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4412;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4198;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4194;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4988;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4963;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5385;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5819;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4859;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff027 = t504;
    *(uint8_t*)0x7fff001ff026 = t505;
    *(uint8_t*)0x7fff001ff025 = t506;
    *(uint8_t*)0x7fff001ff024 = t507;
    *(uint8_t*)0x7fff001ff023 = t508;
    *(uint8_t*)0x7fff001ff022 = t509;
    *(uint8_t*)0x7fff001ff021 = t510;
    *(uint64_t*)0x7fff001ff020 = v5141;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6012;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6280;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6531;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6681;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6714;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6749;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v6806;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint64_t*)0x7fff001fee40 = v6531;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
    *(uint64_t*)0x7fff001fee78 = v6850;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v7059;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v7226;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint64_t*)0x7fff001feee0 = v6975;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t518;
    *(uint8_t*)0x7fff001fef0e = t519;
    *(uint8_t*)0x7fff001fef0d = t520;
    *(uint8_t*)0x7fff001fef0c = t521;
    *(uint8_t*)0x7fff001fef0b = t522;
    *(uint8_t*)0x7fff001fef0a = t523;
    *(uint8_t*)0x7fff001fef09 = t524;
    *(uint64_t*)0x7fff001fef08 = v7354;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7453;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x180019c40: push r15
    *(uint64_t*)0x7fff001feff0 = v7617;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t525;
    *(uint8_t*)0x7fff001fefee = t526;
    *(uint8_t*)0x7fff001fefed = t527;
    *(uint8_t*)0x7fff001fefec = t528;
    *(uint8_t*)0x7fff001fefeb = t529;
    *(uint8_t*)0x7fff001fefea = t530;
    *(uint8_t*)0x7fff001fefe9 = t531;
    *(uint64_t*)0x7fff001fefe8 = v7621;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint8_t*)0x7fff001fefe4 = t535;
    *(uint8_t*)0x7fff001fefe3 = t536;
    *(uint8_t*)0x7fff001fefe2 = t537;
    *(uint8_t*)0x7fff001fefe1 = t538;
    *(uint64_t*)0x7fff001fefe0 = v7641;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v7631;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t539;
    *(uint8_t*)0x7fff001fefd6 = t540;
    *(uint8_t*)0x7fff001fefd5 = t541;
    *(uint8_t*)0x7fff001fefd4 = t542;
    *(uint8_t*)0x7fff001fefd3 = t543;
    *(uint8_t*)0x7fff001fefd2 = t544;
    *(uint8_t*)0x7fff001fefd1 = t545;
    *(uint64_t*)0x7fff001fefd0 = v7637;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t546;
    *(uint8_t*)0x7fff001fefce = t547;
    *(uint8_t*)0x7fff001fefcd = t548;
    *(uint8_t*)0x7fff001fefcc = t549;
    *(uint8_t*)0x7fff001fefcb = t550;
    *(uint8_t*)0x7fff001fefca = t551;
    *(uint8_t*)0x7fff001fefc9 = t552;
    *(uint64_t*)0x7fff001fefc8 = v7595;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t553;
    *(uint8_t*)0x7fff001fefc6 = t554;
    *(uint8_t*)0x7fff001fefc5 = t555;
    *(uint8_t*)0x7fff001fefc4 = t556;
    *(uint8_t*)0x7fff001fefc3 = t557;
    *(uint8_t*)0x7fff001fefc2 = t558;
    *(uint8_t*)0x7fff001fefc1 = t559;
    *(uint64_t*)0x7fff001fefc0 = v7651;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t560;
    *(uint8_t*)0x7fff001fefbe = t561;
    *(uint8_t*)0x7fff001fefbd = t562;
    *(uint8_t*)0x7fff001fefbc = t563;
    *(uint8_t*)0x7fff001fefbb = t564;
    *(uint8_t*)0x7fff001fefba = t565;
    *(uint8_t*)0x7fff001fefb9 = t566;
    *(uint64_t*)0x7fff001fefb8 = v7629;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7783;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v7841;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7649;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v7910;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t574;
    *(uint8_t*)0x7fff001fee7e = t575;
    *(uint8_t*)0x7fff001fee7d = t576;
    *(uint8_t*)0x7fff001fee7c = t577;
    *(uint8_t*)0x7fff001fee7b = t578;
    *(uint8_t*)0x7fff001fee7a = t579;
    *(uint8_t*)0x7fff001fee79 = t580;
    *(uint64_t*)0x7fff001fee78 = v7811;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v7924;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v7835;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v8035;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t588;
    *(uint8_t*)0x7fff001feebe = t589;
    *(uint8_t*)0x7fff001feebd = t590;
    *(uint8_t*)0x7fff001feebc = t591;
    *(uint8_t*)0x7fff001feebb = t592;
    *(uint8_t*)0x7fff001feeba = t593;
    *(uint8_t*)0x7fff001feeb9 = t594;
    *(uint64_t*)0x7fff001feeb8 = v7804;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7785;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7613;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint64_t*)0x7fff001feee0 = v7856;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t595;
    *(uint8_t*)0x7fff001feefe = t596;
    *(uint8_t*)0x7fff001feefd = t597;
    *(uint8_t*)0x7fff001feefc = t598;
    *(uint8_t*)0x7fff001feefb = t599;
    *(uint8_t*)0x7fff001feefa = t600;
    *(uint8_t*)0x7fff001feef9 = t601;
    *(uint64_t*)0x7fff001feef8 = v7853;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8051;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8199;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t602;
    *(uint8_t*)0x7fff001fef0e = t603;
    *(uint8_t*)0x7fff001fef0d = t604;
    *(uint8_t*)0x7fff001fef0c = t605;
    *(uint8_t*)0x7fff001fef0b = t606;
    *(uint8_t*)0x7fff001fef0a = t607;
    *(uint8_t*)0x7fff001fef09 = t608;
    *(uint64_t*)0x7fff001fef08 = v7623;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t609;
    *(uint8_t*)0x7fff001fef36 = t610;
    *(uint8_t*)0x7fff001fef35 = t611;
    *(uint8_t*)0x7fff001fef34 = t612;
    *(uint8_t*)0x7fff001fef33 = t613;
    *(uint8_t*)0x7fff001fef32 = t614;
    *(uint8_t*)0x7fff001fef31 = t615;
    *(uint64_t*)0x7fff001fef30 = v8048;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7847;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t616;
    *(uint8_t*)0x7fff001fef66 = t617;
    *(uint8_t*)0x7fff001fef65 = t618;
    *(uint8_t*)0x7fff001fef64 = t619;
    *(uint8_t*)0x7fff001fef63 = t620;
    *(uint8_t*)0x7fff001fef62 = t621;
    *(uint8_t*)0x7fff001fef61 = t622;
    *(uint64_t*)0x7fff001fef60 = v7844;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t623;
    *(uint8_t*)0x7fff001fef7e = t624;
    *(uint8_t*)0x7fff001fef7d = t625;
    *(uint8_t*)0x7fff001fef7c = t626;
    *(uint8_t*)0x7fff001fef7b = t627;
    *(uint8_t*)0x7fff001fef7a = t628;
    *(uint8_t*)0x7fff001fef79 = t629;
    *(uint64_t*)0x7fff001fef78 = v7850;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8212;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t630;
    *(uint8_t*)0x7fff001fefbe = t631;
    *(uint8_t*)0x7fff001fefbd = t632;
    *(uint8_t*)0x7fff001fefbc = t633;
    *(uint8_t*)0x7fff001fefbb = t634;
    *(uint8_t*)0x7fff001fefba = t635;
    *(uint8_t*)0x7fff001fefb9 = t636;
    *(uint64_t*)0x7fff001fefb8 = v7838;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7655;

    // 0x1803be226: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8478;

    // 0x181521d6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8511;

    // 0x181521d7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8532;

    // 0x180c24140: push rbp
    *(uint8_t*)0x7fff001fee37 = t630;
    *(uint8_t*)0x7fff001fee36 = t631;
    *(uint8_t*)0x7fff001fee35 = t632;
    *(uint8_t*)0x7fff001fee34 = t633;
    *(uint8_t*)0x7fff001fee33 = t634;
    *(uint8_t*)0x7fff001fee32 = t635;
    *(uint8_t*)0x7fff001fee31 = t636;
    *(uint64_t*)0x7fff001fee30 = v7838;

    // 0x180c2414f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8593;

    // 0x180c24174: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a48ffebc897d22e;

    // 0x180c2417d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8634;

    // 0x180c24186: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t637;
    *(uint8_t*)0x7fff001fedd6 = t638;
    *(uint8_t*)0x7fff001fedd5 = t639;
    *(uint8_t*)0x7fff001fedd4 = t640;
    *(uint8_t*)0x7fff001fedd3 = t641;
    *(uint8_t*)0x7fff001fedd2 = t642;
    *(uint8_t*)0x7fff001fedd1 = t643;
    *(uint64_t*)0x7fff001fedd0 = v8649;

    // 0x180c241b7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfb6a32874546f55e;

    // 0x180c241c1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8710;

    // 0x180c241d7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8729;

    // 0x180c241f6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t644;
    *(uint8_t*)0x7fff001fede6 = t645;
    *(uint8_t*)0x7fff001fede5 = t646;
    *(uint8_t*)0x7fff001fede4 = t647;
    *(uint8_t*)0x7fff001fede3 = t648;
    *(uint8_t*)0x7fff001fede2 = t649;
    *(uint8_t*)0x7fff001fede1 = t650;
    *(uint64_t*)0x7fff001fede0 = v8776;

    // 0x180c24200: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8725;

    // 0x180c2420c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v8818;

    // 0x180c2422a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t651;
    *(uint8_t*)0x7fff001fed36 = t652;
    *(uint8_t*)0x7fff001fed35 = t653;
    *(uint8_t*)0x7fff001fed34 = t654;
    *(uint8_t*)0x7fff001fed33 = t655;
    *(uint8_t*)0x7fff001fed32 = t656;
    *(uint8_t*)0x7fff001fed31 = t657;
    *(uint64_t*)0x7fff001fed30 = v8845;

    // 0x180c24236: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t658;
    *(uint8_t*)0x7fff001fed3e = t659;
    *(uint8_t*)0x7fff001fed3d = t660;
    *(uint8_t*)0x7fff001fed3c = t661;
    *(uint8_t*)0x7fff001fed3b = t662;
    *(uint8_t*)0x7fff001fed3a = t663;
    *(uint8_t*)0x7fff001fed39 = t664;
    *(uint64_t*)0x7fff001fed38 = v8863;

    // 0x180c24245: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xd0;
    *(uint8_t*)0x7fff001fed25 = 0x49;
    *(uint8_t*)0x7fff001fed24 = 0xbb;
    *(uint8_t*)0x7fff001fed23 = 0x13;
    *(uint8_t*)0x7fff001fed22 = 0x31;
    *(uint8_t*)0x7fff001fed21 = 0x11;
    *(uint64_t*)0x7fff001fed20 = v8876;

    // 0x180c24254: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8889;

    // 0x180c24263: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t665;
    *(uint8_t*)0x7fff001fed2e = t666;
    *(uint8_t*)0x7fff001fed2d = t667;
    *(uint8_t*)0x7fff001fed2c = t668;
    *(uint8_t*)0x7fff001fed2b = t669;
    *(uint8_t*)0x7fff001fed2a = t670;
    *(uint8_t*)0x7fff001fed29 = t671;
    *(uint64_t*)0x7fff001fed28 = v8902;

    // 0x180c24272: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t672;
    *(uint8_t*)0x7fff001fed1e = t673;
    *(uint8_t*)0x7fff001fed1d = t674;
    *(uint8_t*)0x7fff001fed1c = t675;
    *(uint8_t*)0x7fff001fed1b = t676;
    *(uint8_t*)0x7fff001fed1a = t677;
    *(uint8_t*)0x7fff001fed19 = t678;
    *(uint64_t*)0x7fff001fed18 = v8915;

    // 0x180c24281: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t679;
    *(uint8_t*)0x7fff001fed16 = t680;
    *(uint8_t*)0x7fff001fed15 = t681;
    *(uint8_t*)0x7fff001fed14 = t682;
    *(uint8_t*)0x7fff001fed13 = t683;
    *(uint8_t*)0x7fff001fed12 = t684;
    *(uint8_t*)0x7fff001fed11 = t685;
    *(uint64_t*)0x7fff001fed10 = v8928;

    // 0x180c24290: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t686;
    *(uint8_t*)0x7fff001fed0e = t687;
    *(uint8_t*)0x7fff001fed0d = t688;
    *(uint8_t*)0x7fff001fed0c = t689;
    *(uint8_t*)0x7fff001fed0b = t690;
    *(uint8_t*)0x7fff001fed0a = t691;
    *(uint8_t*)0x7fff001fed09 = t692;
    *(uint64_t*)0x7fff001fed08 = v8941;

    // 0x180c2429f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8954;

    // 0x180c24351: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9082;

    // 0x180c2436f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v8606;

    // 0x180c243ce: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c243db: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9303;

    // 0x180c243ec: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v9323;

    // 0x180c243f0: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v8474;

    // 0x180c2440f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9372;

    // 0x180c24430: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c2443b: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180c2444a: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2458d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9866;

    // 0x180c245e2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2461e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10008;

    // 0x180c2462b: cmp rcx, rsi
    *(bytes<0>*)<sym> = v10070;

    // 0x180c24632: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c24648: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24660: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v10168;

    // 0x180c2466a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9387;

    // 0x180c24671: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v10200;

    // 0x180c24677: cmp rdx, rsi
    *(bytes<0>*)<sym> = v10021;

    // 0x180c2467e: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v10233;

    // 0x180c24689: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v10246;

    // 0x180c2469b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10279;

    // 0x180c247a8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10620;

    // 0x180c247d9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t693;

    // 0x180c247dc: adc edi, 0
    *(bytes<0>*)<sym> = t694;

    // 0x180c247f4: lea eax, [r8 + 8]
    *(bytes<0>*)<sym> = t695;

    // 0x180c247f8: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t696;

    // 0x180c24809: cmp eax, 8
    *(bytes<0>*)<sym> = t697;

    // 0x180c24810: add edi, esi
    *(bytes<0>*)<sym> = t698;

    // 0x180c24823: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t699;

    // 0x180c2483f: movzx eax, sil
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x180c2485f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10884;

    // 0x180c248a9: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v10959;

    // 0x180c248ff: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v11047;

    // 0x180c2493d: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v11119;

    // 0x180c249c7: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v11284;

    // 0x180c24a02: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v11347;

    // 0x180c24a17: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v11376;

    // 0x180c24a21: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11389;

    // 0x180c24a6b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3455129be86b5470;

    // 0x180c24a7e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11501;

    // 0x180c24b87: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v11815;

    // 0x180c24bd4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec7f9ab4b80caece;

    // 0x180c24c47: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v11967;

    // 0x180c24c51: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12085;

    // 0x180c24c6c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24c7d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v12125;

    // 0x180c24ca8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24cb9: cmp rax, rsi
    *(bytes<0>*)<sym> = v12210;

    // 0x180c24db3: mov qword ptr [r11 + rcx], r13
    *(uint64_t*)0x7fff001ff020 = v11313;

    // 0x180c24dcd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xae40c5b5593b88ee;

    // 0x180c24e4e: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v12772;

    // 0x180c24e51: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t702;
    *(uint8_t*)0x7fff001fee7e = t703;
    *(uint8_t*)0x7fff001fee7d = t704;
    *(uint8_t*)0x7fff001fee7c = t705;
    *(uint8_t*)0x7fff001fee7b = t706;
    *(uint8_t*)0x7fff001fee7a = t707;
    *(uint8_t*)0x7fff001fee79 = t708;
    *(uint64_t*)0x7fff001fee78 = v12762;

    // 0x180c24ea5: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v12751;

    // 0x180c24eac: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t709;
    *(uint8_t*)0x7fff001feebe = t710;
    *(uint8_t*)0x7fff001feebd = t711;
    *(uint8_t*)0x7fff001feebc = t712;
    *(uint8_t*)0x7fff001feebb = t713;
    *(uint8_t*)0x7fff001feeba = t714;
    *(uint8_t*)0x7fff001feeb9 = t715;
    *(uint64_t*)0x7fff001feeb8 = v12917;

    // 0x180c24ec8: cmp rcx, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24fc6: mov qword ptr [r14 + 0x80], r10
    *(uint64_t*)0x7fff001feec0 = v13284;

    // 0x180c25050: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t716;
    *(uint8_t*)0x7fff001fef0e = t717;
    *(uint8_t*)0x7fff001fef0d = t718;
    *(uint8_t*)0x7fff001fef0c = t719;
    *(uint8_t*)0x7fff001fef0b = t720;
    *(uint8_t*)0x7fff001fef0a = t721;
    *(uint8_t*)0x7fff001fef09 = t722;
    *(uint64_t*)0x7fff001fef08 = v13463;

    // 0x180c2506f: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t723;
    *(uint8_t*)0x7fff001fef7e = t724;
    *(uint8_t*)0x7fff001fef7d = t725;
    *(uint8_t*)0x7fff001fef7c = t726;
    *(uint8_t*)0x7fff001fef7b = t727;
    *(uint8_t*)0x7fff001fef7a = t728;
    *(uint8_t*)0x7fff001fef79 = t729;
    *(uint64_t*)0x7fff001fef78 = v13498;

    // 0x180c2509f: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v13565;

    // 0x180c250bb: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13594;

    // 0x18005cde6: push r15
    *(uint64_t*)0x7fff001feff0 = v13801;

    // 0x18005cde8: push r14
    *(uint8_t*)0x7fff001fefef = t730;
    *(uint8_t*)0x7fff001fefee = t731;
    *(uint8_t*)0x7fff001fefed = t732;
    *(uint8_t*)0x7fff001fefec = t733;
    *(uint8_t*)0x7fff001fefeb = t734;
    *(uint8_t*)0x7fff001fefea = t735;
    *(uint8_t*)0x7fff001fefe9 = t736;
    *(uint64_t*)0x7fff001fefe8 = v13805;

    // 0x18005cdea: push r13
    *(uint8_t*)0x7fff001fefe7 = t737;
    *(uint8_t*)0x7fff001fefe6 = t738;
    *(uint8_t*)0x7fff001fefe5 = t739;
    *(uint8_t*)0x7fff001fefe4 = t740;
    *(uint8_t*)0x7fff001fefe3 = t741;
    *(uint8_t*)0x7fff001fefe2 = t742;
    *(uint8_t*)0x7fff001fefe1 = t743;
    *(uint64_t*)0x7fff001fefe0 = v13825;

    // 0x18005cdec: push r12
    *(uint64_t*)0x7fff001fefd8 = v13815;

    // 0x18005cdee: push rsi
    *(uint8_t*)0x7fff001fefd7 = t744;
    *(uint8_t*)0x7fff001fefd6 = t745;
    *(uint8_t*)0x7fff001fefd5 = t746;
    *(uint8_t*)0x7fff001fefd4 = t747;
    *(uint8_t*)0x7fff001fefd3 = t748;
    *(uint8_t*)0x7fff001fefd2 = t749;
    *(uint8_t*)0x7fff001fefd1 = t750;
    *(uint64_t*)0x7fff001fefd0 = v13821;

    // 0x18005cdef: push rdi
    *(uint8_t*)0x7fff001fefcf = t751;
    *(uint8_t*)0x7fff001fefce = t752;
    *(uint8_t*)0x7fff001fefcd = t753;
    *(uint8_t*)0x7fff001fefcc = t754;
    *(uint8_t*)0x7fff001fefcb = t755;
    *(uint8_t*)0x7fff001fefca = t756;
    *(uint8_t*)0x7fff001fefc9 = t757;
    *(uint64_t*)0x7fff001fefc8 = v13779;

    // 0x18005cdf0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t758;
    *(uint8_t*)0x7fff001fefc6 = t759;
    *(uint8_t*)0x7fff001fefc5 = t760;
    *(uint8_t*)0x7fff001fefc4 = t761;
    *(uint8_t*)0x7fff001fefc3 = t762;
    *(uint8_t*)0x7fff001fefc2 = t763;
    *(uint8_t*)0x7fff001fefc1 = t764;
    *(uint64_t*)0x7fff001fefc0 = v13835;

    // 0x18005cdf1: push rbx
    *(uint8_t*)0x7fff001fefbf = t765;
    *(uint8_t*)0x7fff001fefbe = t766;
    *(uint8_t*)0x7fff001fefbd = t767;
    *(uint8_t*)0x7fff001fefbc = t768;
    *(uint8_t*)0x7fff001fefbb = t769;
    *(uint8_t*)0x7fff001fefba = t770;
    *(uint8_t*)0x7fff001fefb9 = t771;
    *(uint64_t*)0x7fff001fefb8 = v13813;

    // 0x18005cdfc: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fef80 = v13795;

    // 0x18005ce26: test rbx, rbx
    *(bytes<0>*)<sym> = v13963;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t772;
    *(uint8_t*)0x7fff001fee4e = t773;
    *(uint8_t*)0x7fff001fee4d = t774;
    *(uint8_t*)0x7fff001fee4c = t775;
    *(uint8_t*)0x7fff001fee4b = t776;
    *(uint8_t*)0x7fff001fee4a = t777;
    *(uint8_t*)0x7fff001fee49 = t778;
    *(uint64_t*)0x7fff001fee48 = v14034;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v13833;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14103;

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
    *(uint8_t*)0x7fff001fee7f = t779;
    *(uint8_t*)0x7fff001fee7e = t780;
    *(uint8_t*)0x7fff001fee7d = t781;
    *(uint8_t*)0x7fff001fee7c = t782;
    *(uint8_t*)0x7fff001fee7b = t783;
    *(uint8_t*)0x7fff001fee7a = t784;
    *(uint8_t*)0x7fff001fee79 = t785;
    *(uint64_t*)0x7fff001fee78 = v14004;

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
    *(uint64_t*)0x7fff001fee28 = v14117;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v14028;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v14228;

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
    *(uint8_t*)0x7fff001feebf = t793;
    *(uint8_t*)0x7fff001feebe = t794;
    *(uint8_t*)0x7fff001feebd = t795;
    *(uint8_t*)0x7fff001feebc = t796;
    *(uint8_t*)0x7fff001feebb = t797;
    *(uint8_t*)0x7fff001feeba = t798;
    *(uint8_t*)0x7fff001feeb9 = t799;
    *(uint64_t*)0x7fff001feeb8 = v13997;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v13978;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13797;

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
    *(uint64_t*)0x7fff001feee0 = v14049;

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
    *(uint8_t*)0x7fff001feeff = t800;
    *(uint8_t*)0x7fff001feefe = t801;
    *(uint8_t*)0x7fff001feefd = t802;
    *(uint8_t*)0x7fff001feefc = t803;
    *(uint8_t*)0x7fff001feefb = t804;
    *(uint8_t*)0x7fff001feefa = t805;
    *(uint8_t*)0x7fff001feef9 = t806;
    *(uint64_t*)0x7fff001feef8 = v14046;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14244;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v14392;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t807;
    *(uint8_t*)0x7fff001fef0e = t808;
    *(uint8_t*)0x7fff001fef0d = t809;
    *(uint8_t*)0x7fff001fef0c = t810;
    *(uint8_t*)0x7fff001fef0b = t811;
    *(uint8_t*)0x7fff001fef0a = t812;
    *(uint8_t*)0x7fff001fef09 = t813;
    *(uint64_t*)0x7fff001fef08 = v13976;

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
    *(uint8_t*)0x7fff001fef37 = t814;
    *(uint8_t*)0x7fff001fef36 = t815;
    *(uint8_t*)0x7fff001fef35 = t816;
    *(uint8_t*)0x7fff001fef34 = t817;
    *(uint8_t*)0x7fff001fef33 = t818;
    *(uint8_t*)0x7fff001fef32 = t819;
    *(uint8_t*)0x7fff001fef31 = t820;
    *(uint64_t*)0x7fff001fef30 = v14241;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14040;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t821;
    *(uint8_t*)0x7fff001fef66 = t822;
    *(uint8_t*)0x7fff001fef65 = t823;
    *(uint8_t*)0x7fff001fef64 = t824;
    *(uint8_t*)0x7fff001fef63 = t825;
    *(uint8_t*)0x7fff001fef62 = t826;
    *(uint8_t*)0x7fff001fef61 = t827;
    *(uint64_t*)0x7fff001fef60 = v14037;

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
    *(uint8_t*)0x7fff001fef7f = t828;
    *(uint8_t*)0x7fff001fef7e = t829;
    *(uint8_t*)0x7fff001fef7d = t830;
    *(uint8_t*)0x7fff001fef7c = t831;
    *(uint8_t*)0x7fff001fef7b = t832;
    *(uint8_t*)0x7fff001fef7a = t833;
    *(uint8_t*)0x7fff001fef79 = t834;
    *(uint64_t*)0x7fff001fef78 = v14043;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v14405;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t835;
    *(uint8_t*)0x7fff001fefbe = t836;
    *(uint8_t*)0x7fff001fefbd = t837;
    *(uint8_t*)0x7fff001fefbc = t838;
    *(uint8_t*)0x7fff001fefbb = t839;
    *(uint8_t*)0x7fff001fefba = t840;
    *(uint8_t*)0x7fff001fefb9 = t841;
    *(uint64_t*)0x7fff001fefb8 = v14031;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v13839;

    // 0x1803dd70b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14671;

    // 0x18156eb59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14704;

    // 0x18156eb6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14725;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t835;
    *(uint8_t*)0x7fff001fee36 = t836;
    *(uint8_t*)0x7fff001fee35 = t837;
    *(uint8_t*)0x7fff001fee34 = t838;
    *(uint8_t*)0x7fff001fee33 = t839;
    *(uint8_t*)0x7fff001fee32 = t840;
    *(uint8_t*)0x7fff001fee31 = t841;
    *(uint64_t*)0x7fff001fee30 = v14031;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce7;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14820;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce8;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v14854;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14951;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14788;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v14977;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15227;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v15293;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6ba3419d96480ab0;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t842;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t843;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v15335;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x304d4ea4cfd27fc8;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v15466;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x19;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0x7f;
    *(uint8_t*)0x7fff001feddb = 0x4;
    *(uint8_t*)0x7fff001fedda = 0x9e;
    *(uint8_t*)0x7fff001fedd9 = 0xb3;
    *(uint64_t*)0x7fff001fedd8 = v15249;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v14786;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0xfc;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0x90;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x81;
    *(uint64_t*)0x7fff001feda0 = v15613;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t844;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t845;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t846;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t848;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t849;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t850;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t851;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t852;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t853;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t855;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t856;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t857;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t858;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t861;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t862;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t863;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t864;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t865;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t866;
    *(uint8_t*)0x7fff001fedce = t867;
    *(uint8_t*)0x7fff001fedcd = t868;
    *(uint8_t*)0x7fff001fedcc = t869;
    *(uint8_t*)0x7fff001fedcb = t870;
    *(uint8_t*)0x7fff001fedca = t871;
    *(uint8_t*)0x7fff001fedc9 = t872;
    *(uint64_t*)0x7fff001fedc8 = v15838;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t874;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t875;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t876;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t877;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t878;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v16067;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v16080;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t886;
    *(uint8_t*)0x7fff001fed76 = t887;
    *(uint8_t*)0x7fff001fed75 = t888;
    *(uint8_t*)0x7fff001fed74 = t889;
    *(uint8_t*)0x7fff001fed73 = t890;
    *(uint8_t*)0x7fff001fed72 = t891;
    *(uint8_t*)0x7fff001fed71 = t892;
    *(uint64_t*)0x7fff001fed70 = v16093;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0xd0;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0xbb;
    *(uint8_t*)0x7fff001fed6b = 0x13;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v16106;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16119;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t893;
    *(uint8_t*)0x7fff001fed5e = t894;
    *(uint8_t*)0x7fff001fed5d = t895;
    *(uint8_t*)0x7fff001fed5c = t896;
    *(uint8_t*)0x7fff001fed5b = t897;
    *(uint8_t*)0x7fff001fed5a = t898;
    *(uint8_t*)0x7fff001fed59 = t899;
    *(uint64_t*)0x7fff001fed58 = v16132;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t900;
    *(uint8_t*)0x7fff001fed66 = t901;
    *(uint8_t*)0x7fff001fed65 = t902;
    *(uint8_t*)0x7fff001fed64 = t903;
    *(uint8_t*)0x7fff001fed63 = t904;
    *(uint8_t*)0x7fff001fed62 = t905;
    *(uint8_t*)0x7fff001fed61 = t906;
    *(uint64_t*)0x7fff001fed60 = v16145;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v16158;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t907;
    *(uint8_t*)0x7fff001fede6 = t908;
    *(uint8_t*)0x7fff001fede5 = t909;
    *(uint8_t*)0x7fff001fede4 = t910;
    *(uint8_t*)0x7fff001fede3 = t911;
    *(uint8_t*)0x7fff001fede2 = t912;
    *(uint8_t*)0x7fff001fede1 = t913;
    *(uint64_t*)0x7fff001fede0 = v16171;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001fed3b = t914;
    *(uint8_t*)0x7fff001fed3a = t915;
    *(uint8_t*)0x7fff001fed39 = t916;
    *(uint32_t*)0x7fff001fed38 = t917;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t920;
    *(uint8_t*)0x7fff001fedee = t921;
    *(uint8_t*)0x7fff001feded = t922;
    *(uint8_t*)0x7fff001fedec = t923;
    *(uint8_t*)0x7fff001fedeb = t924;
    *(uint8_t*)0x7fff001fedea = t925;
    *(uint8_t*)0x7fff001fede9 = t926;
    *(uint64_t*)0x7fff001fede8 = v16247;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v16406;

    // 0x181672dc5: mov r8d, eax
    *(bytes<0>*)<sym> = t927;

    // 0x181672dcb: sub r8d, r14d
    *(bytes<0>*)<sym> = t928;

    // 0x181672dce: mov ecx, r14d
    *(bytes<0>*)<sym> = t929;

    // 0x181672dd1: neg ecx
    *(bytes<0>*)<sym> = t930;

    // 0x181672dd8: and ecx, edx
    *(bytes<0>*)<sym> = t931;

    // 0x181672dda: and r8d, edx
    *(bytes<0>*)<sym> = t932;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t933;
    *(uint8_t*)0x7fff001fedbe = t934;
    *(uint8_t*)0x7fff001fedbd = t935;
    *(uint8_t*)0x7fff001fedbc = t936;
    *(uint8_t*)0x7fff001fedbb = t914;
    *(uint8_t*)0x7fff001fedba = t915;
    *(uint8_t*)0x7fff001fedb9 = t916;
    *(uint64_t*)0x7fff001fedb8 = v16192;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t937;
    *(uint8_t*)0x7fff001fee0e = t938;
    *(uint8_t*)0x7fff001fee0d = t939;
    *(uint8_t*)0x7fff001fee0c = t940;
    *(uint8_t*)0x7fff001fee0b = t941;
    *(uint8_t*)0x7fff001fee0a = t942;
    *(uint8_t*)0x7fff001fee09 = t943;
    *(uint64_t*)0x7fff001fee08 = v16188;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = t944;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = v16459;

    // 0x181672e0b: add edx, r13d
    *(bytes<0>*)<sym> = t945;

    // 0x181672e10: sub ecx, eax
    *(bytes<0>*)<sym> = t946;

    // 0x181672e12: sub ecx, r15d
    *(bytes<0>*)<sym> = t947;

    // 0x181672e1e: and esi, ebx
    *(bytes<0>*)<sym> = t948;

    // 0x181672e2b: add eax, r15d
    *(bytes<0>*)<sym> = t949;

    // 0x181672e2e: neg eax
    *(bytes<0>*)<sym> = t950;

    // 0x181672e30: and eax, ebx
    *(bytes<0>*)<sym> = t951;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = t952;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t953;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v14667;

    // 0x181672e4b: mov r12d, edi
    *(bytes<0>*)<sym> = t954;

    // 0x181672e4e: and r12d, r13d
    *(bytes<0>*)<sym> = t955;

    // 0x181672e51: or r12d, r9d
    *(bytes<0>*)<sym> = t956;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = v16637;

    // 0x181672e62: add r12d, ecx
    *(bytes<0>*)<sym> = t957;

    // 0x181672e72: mov eax, ebx
    *(bytes<0>*)<sym> = t958;

    // 0x181672e74: and eax, r15d
    *(bytes<0>*)<sym> = t959;

    // 0x181672e77: or eax, r10d
    *(bytes<0>*)<sym> = t960;

    // 0x181672e7d: sub ecx, r14d
    *(bytes<0>*)<sym> = t961;

    // 0x181672e80: sub ecx, eax
    *(bytes<0>*)<sym> = t962;

    // 0x181672e9d: add eax, r14d
    *(bytes<0>*)<sym> = t963;

    // 0x181672ea5: and edx, ecx
    *(bytes<0>*)<sym> = t964;

    // 0x181672ea7: neg eax
    *(bytes<0>*)<sym> = t965;

    // 0x181672ea9: and eax, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = t967;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t968;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = v16859;

    // 0x181672ee5: movzx eax, cl
    *(bytes<0>*)<sym> = t969;
    *(bytes<0>*)<sym> = t970;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t971;
    *(uint8_t*)0x7fff001fede6 = t972;
    *(uint8_t*)0x7fff001fede5 = t973;
    *(uint8_t*)0x7fff001fede4 = t974;
    *(uint8_t*)0x7fff001fede3 = t975;
    *(uint8_t*)0x7fff001fede2 = t976;
    *(uint8_t*)0x7fff001fede1 = t977;
    *(uint64_t*)0x7fff001fede0 = v17010;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t978;
    *(uint8_t*)0x7fff001fedee = t979;
    *(uint8_t*)0x7fff001feded = t980;
    *(uint8_t*)0x7fff001fedec = t981;
    *(uint8_t*)0x7fff001fedeb = t982;
    *(uint8_t*)0x7fff001fedea = t983;
    *(uint8_t*)0x7fff001fede9 = t984;
    *(uint64_t*)0x7fff001fede8 = v16985;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17407;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17561;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17841;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16879;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff027 = t985;
    *(uint8_t*)0x7fff001ff026 = t986;
    *(uint8_t*)0x7fff001ff025 = t987;
    *(uint8_t*)0x7fff001ff024 = t988;
    *(uint8_t*)0x7fff001ff023 = t989;
    *(uint8_t*)0x7fff001ff022 = t990;
    *(uint8_t*)0x7fff001ff021 = t991;
    *(uint64_t*)0x7fff001ff020 = v17163;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x78;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0x7d;
    *(uint8_t*)0x7fff001fee1b = 0x11;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0x27;
    *(uint64_t*)0x7fff001fee18 = v18034;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18302;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x8c;
    *(uint8_t*)0x7fff001fed9e = 0xda;
    *(uint8_t*)0x7fff001fed9d = 0x74;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x90;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0x50;
    *(uint64_t*)0x7fff001fed98 = v18553;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18703;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x3a;
    *(uint8_t*)0x7fff001fee02 = 0xb9;
    *(uint8_t*)0x7fff001fee01 = 0x6d;
    *(uint64_t*)0x7fff001fee00 = v18736;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18771;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18828;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint8_t*)0x7fff001fee43 = 0x90;
    *(uint8_t*)0x7fff001fee42 = 0xb7;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v18553;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t992;
    *(uint8_t*)0x7fff001fee7e = t993;
    *(uint8_t*)0x7fff001fee7d = t994;
    *(uint8_t*)0x7fff001fee7c = t995;
    *(uint8_t*)0x7fff001fee7b = t996;
    *(uint8_t*)0x7fff001fee7a = t997;
    *(uint8_t*)0x7fff001fee79 = t998;
    *(uint64_t*)0x7fff001fee78 = v18872;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t999;
    *(uint8_t*)0x7fff001feebe = t1000;
    *(uint8_t*)0x7fff001feebd = t1001;
    *(uint8_t*)0x7fff001feebc = t1002;
    *(uint8_t*)0x7fff001feebb = t1003;
    *(uint8_t*)0x7fff001feeba = t1004;
    *(uint8_t*)0x7fff001feeb9 = t1005;
    *(uint64_t*)0x7fff001feeb8 = v19081;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t1006;
    *(uint8_t*)0x7fff001feec6 = t1007;
    *(uint8_t*)0x7fff001feec5 = t1008;
    *(uint8_t*)0x7fff001feec4 = t1009;
    *(uint8_t*)0x7fff001feec3 = t1010;
    *(uint8_t*)0x7fff001feec2 = t1011;
    *(uint8_t*)0x7fff001feec1 = t1012;
    *(uint64_t*)0x7fff001feec0 = v19248;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t1013;
    *(uint8_t*)0x7fff001feee6 = t1014;
    *(uint8_t*)0x7fff001feee5 = t1015;
    *(uint8_t*)0x7fff001feee4 = t1016;
    *(uint8_t*)0x7fff001feee3 = t1017;
    *(uint8_t*)0x7fff001feee2 = t1018;
    *(uint8_t*)0x7fff001feee1 = t1019;
    *(uint64_t*)0x7fff001feee0 = v18997;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1020;
    *(uint8_t*)0x7fff001fef0e = t1021;
    *(uint8_t*)0x7fff001fef0d = t1022;
    *(uint8_t*)0x7fff001fef0c = t1023;
    *(uint8_t*)0x7fff001fef0b = t1024;
    *(uint8_t*)0x7fff001fef0a = t1025;
    *(uint8_t*)0x7fff001fef09 = t1026;
    *(uint64_t*)0x7fff001fef08 = v19376;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1027;
    *(uint8_t*)0x7fff001fefb6 = t1028;
    *(uint8_t*)0x7fff001fefb5 = t1029;
    *(uint8_t*)0x7fff001fefb4 = t1030;
    *(uint8_t*)0x7fff001fefb3 = t1031;
    *(uint8_t*)0x7fff001fefb2 = t1032;
    *(uint8_t*)0x7fff001fefb1 = t1033;
    *(uint64_t*)0x7fff001fefb0 = v19475;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v19504;

    // 0x1803b5dce: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5dd3;

    // 0x1803b5ddb: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5de0;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1034;
    *(uint8_t*)0x7fff001feff6 = t1035;
    *(uint8_t*)0x7fff001feff5 = t1036;
    *(uint8_t*)0x7fff001feff4 = t1037;
    *(uint8_t*)0x7fff001feff3 = t1038;
    *(uint8_t*)0x7fff001feff2 = t1039;
    *(uint8_t*)0x7fff001feff1 = t1040;
    *(uint64_t*)0x7fff001feff0 = v19639;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1041;
    *(uint8_t*)0x7fff001fefee = t1042;
    *(uint8_t*)0x7fff001fefed = t1043;
    *(uint8_t*)0x7fff001fefec = t1044;
    *(uint8_t*)0x7fff001fefeb = t1045;
    *(uint8_t*)0x7fff001fefea = t1046;
    *(uint8_t*)0x7fff001fefe9 = t1047;
    *(uint64_t*)0x7fff001fefe8 = v19643;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1048;
    *(uint8_t*)0x7fff001fefe6 = t1049;
    *(uint8_t*)0x7fff001fefe5 = t1050;
    *(uint8_t*)0x7fff001fefe4 = t1051;
    *(uint8_t*)0x7fff001fefe3 = t1052;
    *(uint8_t*)0x7fff001fefe2 = t1053;
    *(uint8_t*)0x7fff001fefe1 = t1054;
    *(uint64_t*)0x7fff001fefe0 = v19663;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v19653;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1055;
    *(uint8_t*)0x7fff001fefd6 = t1056;
    *(uint8_t*)0x7fff001fefd5 = t1057;
    *(uint8_t*)0x7fff001fefd4 = t1058;
    *(uint8_t*)0x7fff001fefd3 = t1059;
    *(uint8_t*)0x7fff001fefd2 = t1060;
    *(uint8_t*)0x7fff001fefd1 = t1061;
    *(uint64_t*)0x7fff001fefd0 = v19659;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1062;
    *(uint8_t*)0x7fff001fefce = t1063;
    *(uint8_t*)0x7fff001fefcd = t1064;
    *(uint8_t*)0x7fff001fefcc = t1065;
    *(uint8_t*)0x7fff001fefcb = t1066;
    *(uint8_t*)0x7fff001fefca = t1067;
    *(uint8_t*)0x7fff001fefc9 = t1068;
    *(uint64_t*)0x7fff001fefc8 = v19617;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1069;
    *(uint8_t*)0x7fff001fefc6 = t1070;
    *(uint8_t*)0x7fff001fefc5 = t1071;
    *(uint8_t*)0x7fff001fefc4 = t1072;
    *(uint8_t*)0x7fff001fefc3 = t1073;
    *(uint8_t*)0x7fff001fefc2 = t1074;
    *(uint8_t*)0x7fff001fefc1 = t1075;
    *(uint64_t*)0x7fff001fefc0 = v19673;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1076;
    *(uint8_t*)0x7fff001fefbe = t1077;
    *(uint8_t*)0x7fff001fefbd = t1078;
    *(uint8_t*)0x7fff001fefbc = t1079;
    *(uint8_t*)0x7fff001fefbb = t1080;
    *(uint8_t*)0x7fff001fefba = t1081;
    *(uint8_t*)0x7fff001fefb9 = t1082;
    *(uint64_t*)0x7fff001fefb8 = v19651;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v19805;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v19805;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1083;
    *(uint8_t*)0x7fff001fefb6 = t1084;
    *(uint8_t*)0x7fff001fefb5 = t1085;
    *(uint8_t*)0x7fff001fefb4 = t1086;
    *(uint8_t*)0x7fff001fefb3 = t1087;
    *(uint8_t*)0x7fff001fefb2 = t1088;
    *(uint8_t*)0x7fff001fefb1 = t1089;
    *(uint64_t*)0x7fff001fefb0 = v19799;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v19904;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1090;
    *(uint8_t*)0x7fff001fef86 = t1091;
    *(uint8_t*)0x7fff001fef85 = t1092;
    *(uint8_t*)0x7fff001fef84 = t1093;
    *(uint8_t*)0x7fff001fef83 = t1094;
    *(uint8_t*)0x7fff001fef82 = t1095;
    *(uint8_t*)0x7fff001fef81 = t1096;
    *(uint64_t*)0x7fff001fef80 = v19801;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1097;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t1098;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1099;
    *(uint8_t*)0x7fff001fefae = t1100;
    *(uint8_t*)0x7fff001fefad = t1101;
    *(uint8_t*)0x7fff001fefac = t1102;
    *(uint8_t*)0x7fff001fefab = t1103;
    *(uint8_t*)0x7fff001fefaa = t1104;
    *(uint8_t*)0x7fff001fefa9 = t1105;
    *(uint64_t*)0x7fff001fefa8 = v19923;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1106;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1107;
    *(uint8_t*)0x7fff001fefa6 = t1108;
    *(uint8_t*)0x7fff001fefa5 = t1109;
    *(uint8_t*)0x7fff001fefa4 = t1110;
    *(uint8_t*)0x7fff001fefa3 = t1111;
    *(uint8_t*)0x7fff001fefa2 = t1112;
    *(uint8_t*)0x7fff001fefa1 = t1113;
    *(uint64_t*)0x7fff001fefa0 = v19645;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;
```
