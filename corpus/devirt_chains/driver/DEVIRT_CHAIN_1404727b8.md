# Devirtualized pseudocode — chain driver_1404727b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404727b8` |
| seed | `0x8435d04d44b37607` |
| insns_emulated | `4000` |
| expected_insns | `1017` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b2e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 7428 |
| stmts after lifting | 3581 |
| constant-only writes before fold | 2085 |
| constant-only writes after fold  | 2085 |
| byte-stores coalesced | 249 |
| stmts killed by DCE | 1556 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b2e6
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2809)
    t2 = (v3062 + v2898)
    t3 = (v3305 - v3307)
    t4 = (v3062 + v3309)
    t5 = (v2826 + v3307)
    t6 = (v3341 + v3367)
    t7 = (v3546 - v3548)
    t8 = (v3560 + v3550)
    t9 = (v3575 + v3567)
   t10 = (v3624 + v3550)
   t11 = (v3639 + v3631)
   t12 = (v2898 + v3664)
   t13 = (v3664 + v3309)
   t14 = (v3688 - v3704)
   t15 = (v3704 + v3651)
   t16 = (v3773 - v3763)
   t17 = (v3780 - v3716)
   t18 = (v3796 + v3788)
   t19 = (v3763 + v3307)
   t20 = (v3806 + v3716)
   t21 = (v3814 + v3822)
   t22 = (v5617 ^ v5613)
   t23 = (v5619 * v5613)
   t24 = (v5630 >> 0x3c)
   t25 = (v5658 >> 0x20)
   t26 = zext<?>(v5669)
   t27 = (v5662 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t28 = (v5672 ^ v5626)
   t29 = (v5688 ^ v5686)
   t30 = (v5690 * v5686)
   t31 = (v5701 >> 0x3c)
   t32 = (v5710 >> 0x20)
   t33 = zext<?>(v5721)
   t34 = (v5714 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t35 = (v5679 * v5613)
   t36 = (v5724 ^ v5697)
   t37 = (v5735 * v5686)
   t38 = (v5731 ^ v5742)
   t39 = (v5755 ^ v5753)
   t40 = (v5757 * v5753)
   t41 = (v5768 >> 0x3c)
   t42 = (v5777 >> 0x20)
   t43 = zext<?>(v5788)
   t44 = (v5781 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
   t45 = (v5798 ^ v5746)
   t46 = (v5791 ^ v5764)
   t47 = (v5807 * v5753)
   t48 = (v5814 ^ v5742)
   t49 = (v5825 ^ v5818)
   t50 = (v5827 | v5800)
   t51 = concat(0x973057, ((v5891 == 1) ? 0x1 : 0x0))
   t52 = (v5897 ^ v5895)
   t53 = (v5899 * v5895)
   t54 = (v5910 >> 0x3c)
   t55 = (v5919 >> 0x20)
   t56 = zext<?>(v5930)
   t57 = (v5923 >> (zext<64>(extract<7:0>(v5912)) & 0x3f))
   t58 = concat(0x973057, (((v5891 == 1) ? 0x1 : 0x0) & 0x1))
   t59 = (v5933 ^ v5906)
   t60 = (v5947 * v5895)
   t61 = (v5954 ^ v5742)
   t62 = concat(0x0, ((v5980 == 1) ? 0x1 : 0x0))
   t63 = (v5988 ^ v5986)
   t64 = (v5990 * v5986)
   t65 = (v6001 >> 0x3c)
   t66 = (v6010 >> 0x20)
   t67 = zext<?>(v6021)
   t68 = (v6014 >> (zext<64>(extract<7:0>(v6003)) & 0x3f))
   t69 = zext<?>(v6032)
   t70 = zext<?>(v6035)
   t71 = (v6024 ^ v5997)
   t72 = (v6054 * v5986)
   t73 = (v6061 ^ v5742)
   t74 = (v6065 - v5352)
   t75 = (v6072 - v5375)
   t76 = (v6088 - v5882)
   t77 = (v6104 + v6096)
   t78 = (v6106 * v6036)
   t79 = (v6132 + v6140)
   t80 = zext<?>(v6163)
   t81 = zext<?>(v6168)
   t82 = zext<?>(v6176)
   t83 = zext<?>(v6185)
   t84 = zext<?>(v6190)
   t85 = (v6199 >> 0x1d)
   t86 = (v6208 >> 0x1d)
   t87 = zext<?>(v6217)
   t88 = zext<?>(v6227)
   t89 = zext<?>(v6230)
   t90 = zext<?>(v6238)
   t91 = zext<?>(v6246)
   t92 = (v6254 >> 0x1e)
   t93 = (v6263 >> 0x1e)
   t94 = zext<?>(v6272)
   t95 = zext<?>(v6275)
   t96 = concat(0x0, (((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6334)
   t99 = zext<?>(v6345)
  t100 = zext<?>(v6353)
  t101 = zext<?>(v6362)
  t102 = zext<?>(v6371)
  t103 = (v6363 << 0x1e)
  t104 = (v6247 | v6379)
  t105 = (v6393 >> 0x3b)
  t106 = (v6166 >> 0x3b)
  t107 = zext<?>(v6411)
  t108 = (v6402 >> 0x3c)
  t109 = (v5615 >> 0x3c)
  t110 = concat(extract<63:8>(v6276), (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6443)
  t112 = concat(extract<63:8>(v6444), ((v6457 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0) & ((v6457 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, (((((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0) & ((v6457 == 1) ? 0x1 : 0x0)) | (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v6372), (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6485)
  t117 = zext<?>(v6494)
  t118 = concat(extract<63:8>(v6495), ((v6508 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) & ((v6508 == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, (((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) & ((v6508 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) & ((v6508 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411)))
  t122 = concat(extract<63:8>(v6426), (extract<7:0>(v6426) + extract<7:0>(v6419)))
  t123 = concat(extract<63:8>(v6426), ((extract<7:0>(v6426) + extract<7:0>(v6419)) + (((((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0) & ((v6457 == 1) ? 0x1 : 0x0)) | (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0))))
  t124 = concat(extract<63:8>(v6426), (((extract<7:0>(v6426) + extract<7:0>(v6419)) + (((((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0) & ((v6457 == 1) ? 0x1 : 0x0)) | (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0))) - ((((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) & ((v6508 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411))))
  t125 = (v6558 & v6386)
  t126 = zext<?>(v6568)
  t127 = (v6569 << 0x3c)
  t128 = (v6560 | v6571)
  t129 = (v6585 - v6578)
  t130 = (v6613 + v6620)
  t131 = (v6624 - v6601)
  t132 = (v6626 + v6634)
  t133 = (v6587 - v6650)
  t134 = (v6666 - v6601)
  t135 = -(v6601)
  t136 = (v6601 + v6646)
  t137 = (v6668 - v6646)
  t138 = (v6680 - v6646)
  t139 = (v6712 + v6747)
  t140 = (v6730 - v6747)
  t141 = (v6778 | v5869)
  t142 = (v6770 * v6780)
  t143 = (v6787 + v6762)
  t144 = (v6803 - v6810)
  t145 = (v6820 + v6812)
  t146 = (v6810 + v6830)
  t147 = (v6853 - v6842)
  t148 = (v6855 + v6846)
  t149 = -(v6842)
  t150 = -(v6893)
  t151 = (v6885 + v6917)
  t152 = (v6901 - v6917)
  t153 = (v6937 + v6929)
  t154 = (v6939 * v6780)
  t155 = (v6947 + v6921)
  t156 = (v6959 - v6620)
  t157 = (v6961 - v6613)
  t158 = (v6979 + v6977)
  t159 = (v7027 | v7034)
  t160 = (v7043 * v6981)
  t161 = (v6622 + v7054)
  t162 = (v7056 + v7050)
  t163 = (v7072 | v7034)
  t164 = (v7093 | v6644)
  t165 = (v7102 * v7095)
  t166 = (v7108 + v7104)
  t167 = (v7124 - v7126)
  t168 = (v7231 * v7128)
  t169 = (v7238 + v7126)
  t170 = -(v7265)
  t171 = (v7277 + v7309)
  t172 = -(v7309)
  t173 = (v7321 * v7086)
  t174 = (v7329 + v7313)
  t175 = (v7379 - v7421)
  t176 = (v7439 - v7417)
  t177 = (v7493 - v7471)
  t178 = (v7501 * v6780)
  t179 = (v7521 + v7471)
  t180 = (v7529 + v7509)
  t181 = (v7675 * v6036)
  t182 = (v7719 + v7683)
  t183 = (v7735 + v7727)
  t184 = (v7737 + v6144)
  t185 = zext<?>(v8561)
  t186 = zext<?>(v8638)
  t187 = zext<?>(v8715)
  t188 = zext<?>(v8868)
  t189 = zext<?>(v9097)
  t190 = zext<?>(v9136)
  t191 = zext<?>(v9213)
  t192 = zext<?>(v9328)
  t193 = zext<?>(v9367)
  t194 = zext<?>(v9406)
  t195 = (0x20 + v9575)
  t196 = ((v9688 == 1) ? v9690 : v9681)
  t197 = concat(extract<63:8>(v9607), ((v9688 == 1) ? 0x1 : 0x0))
  t198 = concat(0x140400b, ((v9688 == 1) ? 0x1 : 0x0))
  t199 = (v9562 ^ v9728)
  t200 = ((v9742 == 0) ? v9694 : v9728)
  t201 = ((v9742 == 0) ? v9748 : v9746)
  t202 = ((v9742 == 0) ? v9765 : v9763)
  t203 = ((v9742 == 0) ? v9765 : v9769)
  t204 = ((v9742 == 1) ? v9575 : v9620)
  t205 = ((v9742 == 1) ? v9730 : v9622)
  t206 = ((v9742 == 0) ? v9624 : v9781)
  t207 = ((v9801 == 0) ? v9773 : v9730)
  t208 = ((v9801 == 0) ? v9577 : v9785)
  t209 = ((v9801 == 0) ? v9590 : v9624)
  t210 = ((v9801 == 0) ? v9607 : v9789)
  t211 = ((v9823 == 0) ? v9562 : v9811)
  t212 = ((v9832 == 0) ? v9836 : v9834)
  t213 = (v10145 * v10143)
  t214 = (v10151 >> 0x20)
  t215 = (v10160 >> 0x3c)
  t216 = (v10153 >> (zext<64>(extract<7:0>(v10162)) & 0x3f))
  t217 = (v10169 ^ v10147)
  t218 = (v10178 * v10143)
  t219 = (v10185 ^ v10139)
  t220 = (v10141 << 0x30)
  t221 = (v10196 | v10035)
  t222 = (v10210 * v10189)
  t223 = -(v10212)
  t224 = (v10228 * v10189)
  t225 = (v10234 ^ v10139)
  t226 = (v10236 ^ v10230)
  t227 = (v10250 * v10189)
  t228 = (v10256 - v10252)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2809)
  t314 = extract<55:48>(v2809)
  t315 = extract<47:40>(v2809)
  t316 = extract<39:32>(v2809)
  t317 = extract<31:24>(v2809)
  t318 = extract<23:16>(v2809)
  t319 = extract<15:8>(v2809)
  t320 = extract<63:56>(v3403)
  t321 = extract<55:48>(v3403)
  t322 = extract<47:40>(v3403)
  t323 = extract<39:32>(v3403)
  t324 = extract<31:24>(v3403)
  t325 = extract<23:16>(v3403)
  t326 = extract<15:8>(v3403)
  t327 = extract<63:56>(v3416)
  t328 = extract<55:48>(v3416)
  t329 = extract<47:40>(v3416)
  t330 = extract<39:32>(v3416)
  t331 = extract<31:24>(v3416)
  t332 = extract<23:16>(v3416)
  t333 = extract<15:8>(v3416)
  t334 = extract<63:56>(v3442)
  t335 = extract<55:48>(v3442)
  t336 = extract<47:40>(v3442)
  t337 = extract<39:32>(v3442)
  t338 = extract<31:24>(v3442)
  t339 = extract<23:16>(v3442)
  t340 = extract<15:8>(v3442)
  t341 = extract<63:56>(v3481)
  t342 = extract<55:48>(v3481)
  t343 = extract<47:40>(v3481)
  t344 = extract<39:32>(v3481)
  t345 = extract<31:24>(v3481)
  t346 = extract<23:16>(v3481)
  t347 = extract<15:8>(v3481)
  t348 = extract<63:56>(v3494)
  t349 = extract<55:48>(v3494)
  t350 = extract<47:40>(v3494)
  t351 = extract<39:32>(v3494)
  t352 = extract<31:24>(v3494)
  t353 = extract<23:16>(v3494)
  t354 = extract<15:8>(v3494)
  t355 = extract<63:56>(v3507)
  t356 = extract<55:48>(v3507)
  t357 = extract<47:40>(v3507)
  t358 = extract<39:32>(v3507)
  t359 = extract<31:24>(v3507)
  t360 = extract<23:16>(v3507)
  t361 = extract<15:8>(v3507)
  t362 = extract<63:56>(v3750)
  t363 = extract<55:48>(v3750)
  t364 = extract<47:40>(v3750)
  t365 = extract<39:32>(v3750)
  t366 = extract<31:24>(v3750)
  t367 = extract<23:16>(v3750)
  t368 = extract<15:8>(v3750)
  t369 = extract<31:0>(v5632)
  t370 = extract<31:0>(v5703)
  t371 = extract<31:0>(v5770)
  t372 = extract<31:0>(v5912)
  t373 = (v5958 - v5965)
  t374 = extract<31:0>(v6003)
  t375 = (((v5891 == 1) ? 0x1 : 0x0) & 0x1)
  t376 = zext<?>(v6031)
  t377 = (extract<31:0>(v5984) & v6032)
  t378 = extract<63:56>(v6036)
  t379 = extract<55:48>(v6036)
  t380 = extract<47:40>(v6036)
  t381 = extract<39:32>(v6036)
  t382 = extract<31:24>(v6035)
  t383 = extract<23:16>(v6035)
  t384 = extract<15:8>(v6035)
  t385 = extract<63:56>(v6144)
  t386 = extract<55:48>(v6144)
  t387 = extract<47:40>(v6144)
  t388 = extract<39:32>(v6144)
  t389 = extract<31:24>(v6144)
  t390 = extract<23:16>(v6144)
  t391 = extract<15:8>(v6144)
  t392 = extract<31:0>(v5615)
  t393 = (v6163 & extract<31:0>(v6166))
  t394 = (v6168 + v6168)
  t395 = extract<31:0>((v6166 + v5615))
  t396 = (v6185 - v6176)
  t397 = (extract<31:0>(v6210) & extract<31:0>(v6201))
  t398 = extract<31:0>(v6166)
  t399 = (v6227 & 0x3fffffff)
  t400 = (v6185 & 0x3fffffff)
  t401 = (v6190 & 0x3fffffff)
  t402 = extract<31:0>((v6256 + v6265))
  t403 = (extract<31:0>(v6265) & 0x3fffffff)
  t404 = (v6230 - v6238)
  t405 = (v6246 - v6238)
  t406 = (v6272 + extract<31:0>(v6298))
  t407 = (v6334 & 0x3fffffff)
  t408 = (v6334 - v6217)
  t409 = (v6353 - extract<31:0>(v6315))
  t410 = (0x3fffffff & v6362)
  t411 = (extract<31:0>(v6395) & extract<31:0>(v6404))
  t412 = (v6275 - v6345)
  t413 = (extract<31:0>(v6256) + extract<31:0>(v6298))
  t414 = (v6443 & 0x3fffffff)
  t415 = (v6371 - v6345)
  t416 = (v6217 + extract<31:0>(v6315))
  t417 = -(v6485)
  t418 = (v6494 & 0x3fffffff)
  t419 = (((extract<7:0>(v6426) + extract<7:0>(v6419)) + (((((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0) & ((v6457 == 1) ? 0x1 : 0x0)) | (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0))) - ((((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) & ((v6508 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411)))
  t420 = zext<?>(v6567)
  t421 = extract<63:56>(v7156)
  t422 = extract<55:48>(v7156)
  t423 = extract<47:40>(v7156)
  t424 = extract<39:32>(v7156)
  t425 = extract<31:24>(v7156)
  t426 = extract<23:16>(v7156)
  t427 = extract<15:8>(v7156)
  t428 = extract<63:56>(v6791)
  t429 = extract<55:48>(v6791)
  t430 = extract<47:40>(v6791)
  t431 = extract<39:32>(v6791)
  t432 = extract<31:24>(v6791)
  t433 = extract<23:16>(v6791)
  t434 = extract<15:8>(v6791)
  t435 = extract<63:56>(v6951)
  t436 = extract<55:48>(v6951)
  t437 = extract<47:40>(v6951)
  t438 = extract<39:32>(v6951)
  t439 = extract<31:24>(v6951)
  t440 = extract<23:16>(v6951)
  t441 = extract<15:8>(v6951)
  t442 = extract<63:56>(v7064)
  t443 = extract<55:48>(v7064)
  t444 = extract<47:40>(v7064)
  t445 = extract<39:32>(v7064)
  t446 = extract<31:24>(v7064)
  t447 = extract<23:16>(v7064)
  t448 = extract<15:8>(v7064)
  t449 = extract<63:56>(v7242)
  t450 = extract<55:48>(v7242)
  t451 = extract<47:40>(v7242)
  t452 = extract<39:32>(v7242)
  t453 = extract<31:24>(v7242)
  t454 = extract<23:16>(v7242)
  t455 = extract<15:8>(v7242)
  t456 = extract<63:56>(v7333)
  t457 = extract<55:48>(v7333)
  t458 = extract<47:40>(v7333)
  t459 = extract<39:32>(v7333)
  t460 = extract<31:24>(v7333)
  t461 = extract<23:16>(v7333)
  t462 = extract<15:8>(v7333)
  t463 = extract<63:56>(v7537)
  t464 = extract<55:48>(v7537)
  t465 = extract<47:40>(v7537)
  t466 = extract<39:32>(v7537)
  t467 = extract<31:24>(v7537)
  t468 = extract<23:16>(v7537)
  t469 = extract<15:8>(v7537)
  t470 = extract<63:56>(v7781)
  t471 = extract<55:48>(v7781)
  t472 = extract<47:40>(v7781)
  t473 = extract<39:32>(v7781)
  t474 = extract<31:24>(v7781)
  t475 = extract<23:16>(v7781)
  t476 = extract<15:8>(v7781)
  t477 = extract<63:56>(v7787)
  t478 = extract<55:48>(v7787)
  t479 = extract<47:40>(v7787)
  t480 = extract<39:32>(v7787)
  t481 = extract<31:24>(v7787)
  t482 = extract<23:16>(v7787)
  t483 = extract<15:8>(v7787)
  t484 = extract<63:56>(v7793)
  t485 = extract<55:48>(v7793)
  t486 = extract<47:40>(v7793)
  t487 = extract<39:32>(v7793)
  t488 = extract<31:24>(v7793)
  t489 = extract<23:16>(v7793)
  t490 = extract<15:8>(v7793)
  t491 = extract<63:56>(v7801)
  t492 = extract<55:48>(v7801)
  t493 = extract<47:40>(v7801)
  t494 = extract<39:32>(v7801)
  t495 = extract<31:24>(v7801)
  t496 = extract<23:16>(v7801)
  t497 = extract<15:8>(v7801)
  t498 = extract<63:56>(v7831)
  t499 = extract<55:48>(v7831)
  t500 = extract<47:40>(v7831)
  t501 = extract<39:32>(v7831)
  t502 = extract<31:24>(v7831)
  t503 = extract<23:16>(v7831)
  t504 = extract<15:8>(v7831)
  t505 = extract<63:56>(v7811)
  t506 = extract<55:48>(v7811)
  t507 = extract<47:40>(v7811)
  t508 = extract<39:32>(v7811)
  t509 = extract<31:24>(v7811)
  t510 = extract<23:16>(v7811)
  t511 = extract<15:8>(v7811)
  t512 = extract<63:56>(v7815)
  t513 = extract<55:48>(v7815)
  t514 = extract<47:40>(v7815)
  t515 = extract<39:32>(v7815)
  t516 = extract<31:24>(v7815)
  t517 = extract<23:16>(v7815)
  t518 = extract<15:8>(v7815)
  t519 = extract<63:56>(v7817)
  t520 = extract<55:48>(v7817)
  t521 = extract<47:40>(v7817)
  t522 = extract<39:32>(v7817)
  t523 = extract<31:24>(v7817)
  t524 = extract<23:16>(v7817)
  t525 = extract<15:8>(v7817)
  t526 = extract<63:56>(v7823)
  t527 = extract<55:48>(v7823)
  t528 = extract<47:40>(v7823)
  t529 = extract<39:32>(v7823)
  t530 = extract<31:24>(v7823)
  t531 = extract<23:16>(v7823)
  t532 = extract<15:8>(v7823)
  t533 = extract<63:56>(v8203)
  t534 = extract<55:48>(v8203)
  t535 = extract<47:40>(v8203)
  t536 = extract<39:32>(v8203)
  t537 = extract<31:24>(v8203)
  t538 = extract<23:16>(v8203)
  t539 = extract<15:8>(v8203)
  t540 = extract<63:56>(v7833)
  t541 = extract<55:48>(v7833)
  t542 = extract<47:40>(v7833)
  t543 = extract<39:32>(v7833)
  t544 = extract<31:24>(v7833)
  t545 = extract<23:16>(v7833)
  t546 = extract<15:8>(v7833)
  t547 = extract<63:56>(v7837)
  t548 = extract<55:48>(v7837)
  t549 = extract<47:40>(v7837)
  t550 = extract<39:32>(v7837)
  t551 = extract<31:24>(v7837)
  t552 = extract<23:16>(v7837)
  t553 = extract<15:8>(v7837)
  t554 = concat(v7894, v7895, v7896, v7897, v7898, v7899, v7900, v7901, v7875, v7876, v7877, v7878, v7879, v7880, v7881, v7882)
  t555 = concat(v7924, v7925, v7926, v7927, v7928, v7929, v7930, v7931, v7905, v7906, v7907, v7908, v7909, v7910, v7911, v7912)
  t556 = concat(v7965, v7966, v7967, v7968, v7969, v7970, v7971, v7972, v7954, v7955, v7956, v7957, v7958, v7959, v7960, v7961)
  t557 = concat(v8071, v8072, v8073, v8074, v8075, v8076, v8077, v8078, v8033, v8034, v8035, v8036, v8037, v8038, v8039, v8040)
  t558 = concat(v8261, v8262, v8263, v8264, v8265, v8266, v8267, v8268, v8250, v8251, v8252, v8253, v8254, v8255, v8256, v8257)
  t559 = concat(v8283, v8284, v8285, v8286, v8287, v8288, v8289, v8290, v8272, v8273, v8274, v8275, v8276, v8277, v8278, v8279)
  t560 = concat(v8324, v8325, v8326, v8327, v8328, v8329, v8330, v8331, v8305, v8306, v8307, v8308, v8309, v8310, v8311, v8312)
  t561 = concat(v8384, v8385, v8386, v8387, v8388, v8389, v8390, v8391, v8365, v8366, v8367, v8368, v8369, v8370, v8371, v8372)
  t562 = concat(v8414, v8415, v8416, v8417, v8418, v8419, v8420, v8421, v8395, v8396, v8397, v8398, v8399, v8400, v8401, v8402)
  t563 = concat(v8425, v8426, v8427, v8428, v8429, v8430, v8431, v8432, v8406, v8407, v8408, v8409, v8410, v8411, v8412, v8413)
  t564 = extract<63:56>(v9562)
  t565 = extract<55:48>(v9562)
  t566 = extract<47:40>(v9562)
  t567 = extract<39:32>(v9562)
  t568 = extract<31:24>(v9562)
  t569 = extract<23:16>(v9562)
  t570 = extract<15:8>(v9562)
  t571 = extract<63:56>(v9577)
  t572 = extract<55:48>(v9577)
  t573 = extract<47:40>(v9577)
  t574 = extract<39:32>(v9577)
  t575 = extract<31:24>(v9577)
  t576 = extract<23:16>(v9577)
  t577 = extract<15:8>(v9577)
  t578 = extract<63:56>(v9590)
  t579 = extract<55:48>(v9590)
  t580 = extract<47:40>(v9590)
  t581 = extract<39:32>(v9590)
  t582 = extract<31:24>(v9590)
  t583 = extract<23:16>(v9590)
  t584 = extract<15:8>(v9590)
  t585 = extract<63:56>(v9607)
  t586 = extract<55:48>(v9607)
  t587 = extract<47:40>(v9607)
  t588 = extract<39:32>(v9607)
  t589 = extract<31:24>(v9607)
  t590 = extract<23:16>(v9607)
  t591 = extract<15:8>(v9607)
  t592 = extract<63:56>(v9622)
  t593 = extract<55:48>(v9622)
  t594 = extract<47:40>(v9622)
  t595 = extract<39:32>(v9622)
  t596 = extract<31:24>(v9622)
  t597 = extract<23:16>(v9622)
  t598 = extract<15:8>(v9622)
  t599 = extract<63:56>(v9620)
  t600 = extract<55:48>(v9620)
  t601 = extract<47:40>(v9620)
  t602 = extract<39:32>(v9620)
  t603 = extract<31:24>(v9620)
  t604 = extract<23:16>(v9620)
  t605 = extract<15:8>(v9620)
  t606 = ((v9688 == 1) ? 0x1 : 0x0)
  t607 = extract<63:56>(v9750)
  t608 = extract<55:48>(v9750)
  t609 = extract<47:40>(v9750)
  t610 = extract<39:32>(v9750)
  t611 = extract<31:24>(v9750)
  t612 = extract<23:16>(v9750)
  t613 = extract<15:8>(v9750)
  t614 = extract<63:56>(v9825)
  t615 = extract<55:48>(v9825)
  t616 = extract<47:40>(v9825)
  t617 = extract<39:32>(v9825)
  t618 = extract<31:24>(v9825)
  t619 = extract<23:16>(v9825)
  t620 = extract<15:8>(v9825)
  t621 = extract<63:56>(v9803)
  t622 = extract<55:48>(v9803)
  t623 = extract<47:40>(v9803)
  t624 = extract<39:32>(v9803)
  t625 = extract<31:24>(v9803)
  t626 = extract<23:16>(v9803)
  t627 = extract<15:8>(v9803)
  t628 = extract<63:56>(v9805)
  t629 = extract<55:48>(v9805)
  t630 = extract<47:40>(v9805)
  t631 = extract<39:32>(v9805)
  t632 = extract<31:24>(v9805)
  t633 = extract<23:16>(v9805)
  t634 = extract<15:8>(v9805)
  t635 = extract<63:56>(v9807)
  t636 = extract<55:48>(v9807)
  t637 = extract<47:40>(v9807)
  t638 = extract<39:32>(v9807)
  t639 = extract<31:24>(v9807)
  t640 = extract<23:16>(v9807)
  t641 = extract<15:8>(v9807)
  t642 = extract<63:56>(v9809)
  t643 = extract<55:48>(v9809)
  t644 = extract<47:40>(v9809)
  t645 = extract<39:32>(v9809)
  t646 = extract<31:24>(v9809)
  t647 = extract<23:16>(v9809)
  t648 = extract<15:8>(v9809)
  t649 = extract<63:56>(v9744)
  t650 = extract<55:48>(v9744)
  t651 = extract<47:40>(v9744)
  t652 = extract<39:32>(v9744)
  t653 = extract<31:24>(v9744)
  t654 = extract<23:16>(v9744)
  t655 = extract<15:8>(v9744)
  t656 = extract<63:56>(v9775)
  t657 = extract<55:48>(v9775)
  t658 = extract<47:40>(v9775)
  t659 = extract<39:32>(v9775)
  t660 = extract<31:24>(v9775)
  t661 = extract<23:16>(v9775)
  t662 = extract<15:8>(v9775)
  t663 = extract<63:56>(v9779)
  t664 = extract<55:48>(v9779)
  t665 = extract<47:40>(v9779)
  t666 = extract<39:32>(v9779)
  t667 = extract<31:24>(v9779)
  t668 = extract<23:16>(v9779)
  t669 = extract<15:8>(v9779)
  t670 = extract<63:56>(v9783)
  t671 = extract<55:48>(v9783)
  t672 = extract<47:40>(v9783)
  t673 = extract<39:32>(v9783)
  t674 = extract<31:24>(v9783)
  t675 = extract<23:16>(v9783)
  t676 = extract<15:8>(v9783)
  t677 = extract<63:56>(v10017)
  t678 = extract<55:48>(v10017)
  t679 = extract<47:40>(v10017)
  t680 = extract<39:32>(v10017)
  t681 = extract<31:24>(v10017)
  t682 = extract<23:16>(v10017)
  t683 = extract<15:8>(v10017)
  t684 = extract<63:56>(v10025)
  t685 = extract<55:48>(v10025)
  t686 = extract<47:40>(v10025)
  t687 = extract<39:32>(v10025)
  t688 = extract<31:24>(v10025)
  t689 = extract<23:16>(v10025)
  t690 = extract<15:8>(v10025)
  t691 = extract<63:56>(v10057)
  t692 = extract<55:48>(v10057)
  t693 = extract<47:40>(v10057)
  t694 = extract<39:32>(v10057)
  t695 = extract<31:24>(v10057)
  t696 = extract<23:16>(v10057)
  t697 = extract<15:8>(v10057)
  t698 = extract<63:56>(v10055)
  t699 = extract<55:48>(v10055)
  t700 = extract<47:40>(v10055)
  t701 = extract<39:32>(v10055)
  t702 = extract<31:24>(v10055)
  t703 = extract<23:16>(v10055)
  t704 = extract<15:8>(v10055)
  t705 = extract<7:0>(v10203)
  t706 = (0x2 * extract<7:0>(v10203))
  t707 = (0x3 * extract<7:0>(v10203))
  t708 = (0x4 * extract<7:0>(v10203))
  t709 = (0x5 * extract<7:0>(v10203))
  t710 = (0x6 * extract<7:0>(v10203))
  t711 = (0x7 * extract<7:0>(v10203))
  t712 = (0x8 * extract<7:0>(v10203))
  t713 = (0x9 * extract<7:0>(v10203))
  t714 = (0xa * extract<7:0>(v10203))
  t715 = (0xb * extract<7:0>(v10203))
  t716 = (0xc * extract<7:0>(v10203))
  t717 = (0xd * extract<7:0>(v10203))
  t718 = (0xe * extract<7:0>(v10203))
  t719 = (0xf * extract<7:0>(v10203))
  t720 = (0x10 * extract<7:0>(v10203))
  t721 = (0x11 * extract<7:0>(v10203))
  t722 = (0x12 * extract<7:0>(v10203))
  t723 = (0x13 * extract<7:0>(v10203))
  t724 = (0x14 * extract<7:0>(v10203))
  t725 = (0x15 * extract<7:0>(v10203))
  t726 = (0x16 * extract<7:0>(v10203))
  t727 = (0x17 * extract<7:0>(v10203))
  t728 = (0x18 * extract<7:0>(v10203))
  t729 = (0x19 * extract<7:0>(v10203))
  t730 = (0x1a * extract<7:0>(v10203))
  t731 = (0x1b * extract<7:0>(v10203))
  t732 = (0x1c * extract<7:0>(v10203))
  t733 = (0x1d * extract<7:0>(v10203))
  t734 = (0x1e * extract<7:0>(v10203))
  t735 = (0x1f * extract<7:0>(v10203))
  t736 = (0x20 * extract<7:0>(v10203))
  t737 = (0x21 * extract<7:0>(v10203))
  t738 = (0x22 * extract<7:0>(v10203))
  t739 = (0x23 * extract<7:0>(v10203))
  t740 = (0x24 * extract<7:0>(v10203))
  t741 = (0x25 * extract<7:0>(v10203))
  t742 = (0x26 * extract<7:0>(v10203))
  t743 = (0x27 * extract<7:0>(v10203))
  t744 = (0x28 * extract<7:0>(v10203))
  t745 = (0x29 * extract<7:0>(v10203))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415a0367: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1b667: mov rbp, rsp
    rbp = v2783;

    // 0x140a1b671: mov r13, r12
    r13 = v2673;

    // 0x140a1b674: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a1b67c: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140a1b688: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140a1b6ae: mov rdi, rcx
    rdi = v2807;

    // 0x140a1b6b1: mov r9, rcx
    r9 = v2807;

    // 0x140a1b6b4: xor rdi, rax
    rdi = v2835;

    // 0x140a1b6bb: mov rdx, rdi
    rdx = v2848;

    // 0x140a1b6cd: mov rbx, rdi
    rbx = v2848;

    // 0x140a1b6db: sub rsi, r10
    rsi = t1;

    // 0x140a1b6e5: mov r10, rbx
    r10 = v2913;

    // 0x140a1b6f2: mov rdi, r9
    rdi = v2839;

    // 0x140a1b6f5: mov rbx, r9
    rbx = v2839;

    // 0x140a1b6f8: xor rdi, rax
    rdi = v2919;

    // 0x140a1b6ff: mov rdx, rdi
    rdx = v2932;

    // 0x140a1b706: mov r9, rdi
    r9 = v2932;

    // 0x140a1b711: shr r9, cl
    r9 = v2949;

    // 0x140a1b735: mov rdi, rbx
    rdi = v2923;

    // 0x140a1b738: mov r15, rbx
    r15 = v2923;

    // 0x140a1b742: xor rdi, r9
    rdi = v2992;

    // 0x140a1b749: mov rdx, rdi
    rdx = v3016;

    // 0x140a1b750: mov rbx, rdi
    rbx = v3016;

    // 0x140a1b79c: mov r9, r15
    r9 = v2996;

    // 0x140a1b79f: xor r9, rax
    r9 = v3117;

    // 0x140a1b7a6: mov rdx, r9
    rdx = v3128;

    // 0x140a1b7ad: mov r15, r9
    r15 = v3128;

    // 0x140a1b7d2: lea rdx, [rdi + rsi]
    rdx = t2;

    // 0x140a1b7e4: mov r15, rax
    r15 = v3195;

    // 0x140a1b832: mov r9, rcx
    r9 = v3288;

    // 0x140a1b843: mov rcx, r10
    rcx = v3303;

    // 0x140a1b846: mov r11, qword ptr [rbp - 0x70]
    r11 = v2809;

    // 0x140a1b84a: sub rcx, r11
    rcx = t3;

    // 0x140a1b84d: add rdi, rcx
    rdi = t4;

    // 0x140a1b850: sub rdi, rdx
    rdi = v3317;

    // 0x140a1b853: add r8, r11
    r8 = t5;

    // 0x140a1b856: add r8, rdx
    r8 = v3333;

    // 0x140a1b85d: or r9, rbx
    r9 = v3239;

    // 0x140a1b860: imul rdi, r9
    rdi = v3325;

    // 0x140a1b864: add r8, rdi
    r8 = t6;

    // 0x140a1b86e: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140a1b876: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140a1b87e: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140a1b891: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x140a1b89c: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140a1b8a7: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x140a1b8b5: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140a1b8c3: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x140a1b8ce: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x140a1b8dc: mov rax, qword ptr [r13 + 0x198]
    rax = v2729;

    // 0x140a1b8f8: mov rax, r11
    rax = v3307;

    // 0x140a1b902: sub rax, r14
    rax = t7;

    // 0x140a1b912: add rdi, rax
    rdi = t8;

    // 0x140a1b91f: add rdx, rdi
    rdx = t9;

    // 0x140a1b92a: mov rdi, r10
    rdi = v3303;

    // 0x140a1b930: sub rdi, rdx
    rdi = v3602;

    // 0x140a1b933: imul rdi, r9
    rdi = v3610;

    // 0x140a1b944: add r8, rax
    r8 = t10;

    // 0x140a1b951: add r9, r8
    r9 = t11;

    // 0x140a1b972: add rsi, r8
    rsi = t12;

    // 0x140a1b975: add rsi, r9
    rsi = v3672;

    // 0x140a1b978: add r8, rcx
    r8 = t13;

    // 0x140a1b97b: add rdx, r14
    rdx = v3548;

    // 0x140a1b97e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3680;

    // 0x140a1b983: sub r8, rsi
    r8 = t14;

    // 0x140a1b986: imul r8, rbx
    r8 = v3708;

    // 0x140a1b9a2: mov rcx, qword ptr [rdi + rdx]
    rcx = v3442;

    // 0x140a1b9ad: add rsi, rax
    rsi = t15;

    // 0x140a1b9bd: sub rax, rsi
    rax = t16;

    // 0x140a1b9c0: sub rax, r8
    rax = t17;

    // 0x140a1b9cd: add rcx, rax
    rcx = t18;

    // 0x140a1b9d0: add rsi, r11
    rsi = t19;

    // 0x140a1b9d3: add rsi, r8
    rsi = t20;

    // 0x140a1b9d6: imul rcx, r9
    rcx = v3798;

    // 0x140a1b9da: add rsi, rcx
    rsi = t21;

    // 0x140a1b9f5: mov rdi, rcx
    rdi = v3836;

    // 0x140a1b9f8: mov r8, rcx
    r8 = v3836;

    // 0x140a1b9fb: xor rdi, rax
    rdi = v3838;

    // 0x140a1ba02: mov rsi, rdi
    rsi = v3851;

    // 0x140a1ba12: mov r15, rdi
    r15 = v3851;

    // 0x140a1ba30: mov rdi, r8
    rdi = v3842;

    // 0x140a1ba33: mov r11, r8
    r11 = v3842;

    // 0x140a1ba36: xor rdi, rax
    rdi = v3912;

    // 0x140a1ba3d: mov rsi, rdi
    rsi = v3925;

    // 0x140a1ba44: mov r9, rdi
    r9 = v3925;

    // 0x140a1ba72: mov rdi, r11
    rdi = v3916;

    // 0x140a1ba75: mov r14, r11
    r14 = v3916;

    // 0x140a1ba78: xor rdi, rax
    rdi = v3985;

    // 0x140a1ba7f: mov rsi, rdi
    rsi = v3998;

    // 0x140a1ba86: mov r9, rdi
    r9 = v3998;

    // 0x140a1bae4: mov rsi, r14
    rsi = v3989;

    // 0x140a1baeb: xor rsi, r11
    rsi = v4111;

    // 0x140a1baf2: mov r8, rsi
    r8 = v4133;

    // 0x140a1baf9: mov r9, rsi
    r9 = v4133;

    // 0x140a1bb39: lea rsi, [rdx + r13]
    rsi = v4060;

    // 0x140a1bb63: mov r9, qword ptr [rbp - 0x10]
    r9 = v3258;

    // 0x140a1bb67: imul rcx, r9
    rcx = v4235;

    // 0x140a1bb6e: imul r10, qword ptr [rbp - 0x20]
    r10 = v4282;

    // 0x140a1bb8a: add r13, rdx
    r13 = v4320;

    // 0x140a1bb93: mov r8, qword ptr [rbp - 0x18]
    r8 = v3737;

    // 0x140a1bb97: imul rsi, r8
    rsi = v4312;

    // 0x140a1bbec: mov r13, qword ptr [rbp - 0x40]
    r13 = v3206;

    // 0x140a1bbf4: add rdi, rsi
    rdi = v4432;

    // 0x140a1bbf7: imul rdi, r9
    rdi = v4446;

    // 0x140a1bc32: imul rsi, r8
    rsi = v4485;

    // 0x140a1bc4a: mov rdi, r14
    rdi = v3989;

    // 0x140a1bc4d: xor rdi, rax
    rdi = v4542;

    // 0x140a1bc54: mov rsi, rdi
    rsi = v4553;

    // 0x140a1bc5b: mov r8, rdi
    r8 = v4553;

    // 0x140a1bc65: shr r8, cl
    r8 = v4570;

    // 0x140a1bc6f: mov r9, r8
    r9 = v4593;

    // 0x140a1bc7c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3429;

    // 0x140a1bc80: mov rax, r14
    rax = v4601;

    // 0x140a1bc8a: mov rsi, rax
    rsi = v4612;

    // 0x140a1bc91: mov rdi, rax
    rdi = v4612;

    // 0x140a1bca3: mov r15, r9
    r15 = v4647;

    // 0x140a1bcb7: mov rbx, r14
    rbx = v4601;

    // 0x140a1bcc1: mov rsi, rbx
    rsi = v4678;

    // 0x140a1bcc8: mov r10, rbx
    r10 = v4678;

    // 0x140a1bcf0: mov r8, r14
    r8 = v4601;

    // 0x140a1bcfa: mov rsi, r8
    rsi = v4751;

    // 0x140a1bd01: mov r9, r8
    r9 = v4751;

    // 0x140a1bd3f: mov r9, r14
    r9 = v4601;

    // 0x140a1bd49: mov rsi, r9
    rsi = v4838;

    // 0x140a1bd50: mov r10, r9
    r10 = v4838;

    // 0x140a1bd8f: mov r11, rax
    r11 = v4919;

    // 0x140a1bd99: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3258;

    // 0x140a1bd9f: mov r10, rax
    r10 = v4943;

    // 0x140a1bdba: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2923;

    // 0x140a1bdc1: xor rdi, rax
    rdi = v4981;

    // 0x140a1bdc8: mov rdx, rdi
    rdx = v4992;

    // 0x140a1bdcf: mov r8, rdi
    r8 = v4992;

    // 0x140a1bdf6: sub rax, rsi
    rax = v5047;

    // 0x140a1bdf9: imul rax, r10
    rax = v5049;

    // 0x140a1bdfd: add rax, rsi
    rax = v5057;

    // 0x140a1be14: add rcx, rax
    rcx = v5061;

    // 0x140a1be17: mov r11, rcx
    r11 = v5091;

    // 0x140a1be24: mov rdi, r14
    rdi = v4601;

    // 0x140a1be2e: mov rdx, rdi
    rdx = v5112;

    // 0x140a1be3c: mov r8, rdi
    r8 = v5112;

    // 0x140a1be5a: mov r9, r14
    r9 = v4601;

    // 0x140a1be64: mov rdx, r9
    rdx = v5184;

    // 0x140a1be6b: mov rsi, r9
    rsi = v5184;

    // 0x140a1be75: shr rsi, cl
    rsi = v5201;

    // 0x140a1be99: mov r9, r14
    r9 = v4601;

    // 0x140a1bea3: mov rdx, r9
    rdx = v5255;

    // 0x140a1beaa: mov r10, r9
    r10 = v5255;

    // 0x140a1bede: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3239;

    // 0x140a1beee: mov r10, r11
    r10 = v5099;

    // 0x140a1befb: imul r12, rcx
    r12 = v5354;

    // 0x140a1bf1a: mov r9, r14
    r9 = v4601;

    // 0x140a1bf24: mov rdx, r9
    rdx = v5417;

    // 0x140a1bf2b: mov r11, r9
    r11 = v5417;

    // 0x140a1bf64: mov rbx, rdx
    rbx = v5494;

    // 0x140a1bf7c: mov rdx, r14
    rdx = v5523;

    // 0x140a1bf83: mov r9, r14
    r9 = v5523;

    // 0x140a1bf9d: mov r14, r10
    r14 = v5352;

    // 0x140a1bfc1: mov r13, qword ptr [rbp - 0x60]
    r13 = v3494;

    // 0x140a1bfc5: mov r9, r13
    r9 = v5615;

    // 0x140a1bfc8: xor r9, r10
    r9 = t22;

    // 0x140a1bfcb: imul r9, r10
    r9 = t23;

    // 0x140a1bfcf: mov rdx, r9
    rdx = v5626;

    // 0x140a1bfd2: shr rdx, 0x3c
    rdx = t24;

    // 0x140a1bfd6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2822;

    // 0x140a1bfe0: mov rdi, r9
    rdi = v5626;

    // 0x140a1bfe5: shr rdi, cl
    rdi = t25;

    // 0x140a1bfe8: mov ecx, edx
    rcx = t26;

    // 0x140a1bfea: shr rdi, cl
    rdi = t27;

    // 0x140a1bfed: xor rdi, r9
    rdi = t28;

    // 0x140a1bffa: mov rdx, r13
    rdx = v5615;

    // 0x140a1bffd: xor rdx, r9
    rdx = t29;

    // 0x140a1c000: imul rdx, r9
    rdx = t30;

    // 0x140a1c004: mov r8, rdx
    r8 = v5697;

    // 0x140a1c007: shr r8, 0x3c
    r8 = t31;

    // 0x140a1c00b: mov r11, rdx
    r11 = v5697;

    // 0x140a1c010: shr r11, cl
    r11 = t32;

    // 0x140a1c013: mov ecx, r8d
    rcx = t33;

    // 0x140a1c016: shr r11, cl
    r11 = t34;

    // 0x140a1c019: imul rdi, r10
    rdi = t35;

    // 0x140a1c01d: xor r11, rdx
    r11 = t36;

    // 0x140a1c020: imul r11, r9
    r11 = t37;

    // 0x140a1c024: xor rdi, r11
    rdi = t38;

    // 0x140a1c031: mov r9, r13
    r9 = v5615;

    // 0x140a1c034: xor r9, r8
    r9 = t39;

    // 0x140a1c037: imul r9, r8
    r9 = t40;

    // 0x140a1c03b: mov rdx, r9
    rdx = v5764;

    // 0x140a1c03e: shr rdx, 0x3c
    rdx = t41;

    // 0x140a1c042: mov r10, r9
    r10 = v5764;

    // 0x140a1c047: shr r10, cl
    r10 = t42;

    // 0x140a1c04a: mov ecx, edx
    rcx = t43;

    // 0x140a1c04c: shr r10, cl
    r10 = t44;

    // 0x140a1c059: xor rcx, rdi
    rcx = t45;

    // 0x140a1c05c: xor r10, r9
    r10 = t46;

    // 0x140a1c05f: imul r10, r8
    r10 = t47;

    // 0x140a1c063: xor r10, r11
    r10 = t48;

    // 0x140a1c070: xor rdx, r10
    rdx = t49;

    // 0x140a1c07a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3737;

    // 0x140a1c081: lea rdi, [r12 + r15]
    rdi = v5375;

    // 0x140a1c09d: imul r8, rsi
    r8 = v5861;

    // 0x140a1c0a1: or rdx, rcx
    rdx = t50;

    // 0x140a1c0a4: sete r9b
    r9 = t51;

    // 0x140a1c0b2: mov r10, r13
    r10 = v5615;

    // 0x140a1c0b5: xor r10, r14
    r10 = t52;

    // 0x140a1c0b8: imul r10, r14
    r10 = t53;

    // 0x140a1c0bc: mov rsi, r10
    rsi = v5906;

    // 0x140a1c0bf: shr rsi, 0x3c
    rsi = t54;

    // 0x140a1c0c3: mov rdx, r10
    rdx = v5906;

    // 0x140a1c0c8: shr rdx, cl
    rdx = t55;

    // 0x140a1c0cb: mov ecx, esi
    rcx = t56;

    // 0x140a1c0cd: shr rdx, cl
    rdx = t57;

    // 0x140a1c0d0: and r9b, bl
    r9 = t58;

    // 0x140a1c0d3: xor rdx, r10
    rdx = t59;

    // 0x140a1c0d6: imul rdx, r14
    rdx = t60;

    // 0x140a1c0da: xor rdx, r11
    rdx = t61;

    // 0x140a1c0ec: sete sil
    rsi = t62;

    // 0x140a1c0f0: mov r14, rsi
    r14 = v5982;

    // 0x140a1c0fd: mov r10, r13
    r10 = v5615;

    // 0x140a1c100: xor r10, rsi
    r10 = t63;

    // 0x140a1c103: imul r10, rsi
    r10 = t64;

    // 0x140a1c107: mov rdx, r10
    rdx = v5997;

    // 0x140a1c10a: shr rdx, 0x3c
    rdx = t65;

    // 0x140a1c10e: mov rbx, r10
    rbx = v5997;

    // 0x140a1c113: shr rbx, cl
    rbx = t66;

    // 0x140a1c116: mov ecx, edx
    rcx = t67;

    // 0x140a1c118: shr rbx, cl
    rbx = t68;

    // 0x140a1c11b: movzx eax, r9b
    rax = t69;

    // 0x140a1c11f: and r14d, eax
    r14 = t70;

    // 0x140a1c126: xor rbx, r10
    rbx = t71;

    // 0x140a1c129: imul rbx, rsi
    rbx = t72;

    // 0x140a1c12d: xor rbx, r11
    rbx = t73;

    // 0x140a1c130: sub rbx, qword ptr [rbp - 0xa0]
    rbx = t74;

    // 0x140a1c137: sub rbx, r12
    rbx = t75;

    // 0x140a1c13a: sub rbx, r15
    rbx = v6080;

    // 0x140a1c13d: sub rbx, r8
    rbx = t76;

    // 0x140a1c14a: add rax, rbx
    rax = t77;

    // 0x140a1c161: imul rax, r14
    rax = t78;

    // 0x140a1c165: add rcx, rax
    rcx = t79;

    // 0x140a1c16c: mov eax, r13d
    rax = t80;

    // 0x140a1c16f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3481;

    // 0x140a1c176: and eax, r11d
    rax = t81;

    // 0x140a1c179: add eax, eax
    rax = t82;

    // 0x140a1c17b: lea ecx, [r11 + r13]
    rcx = t83;

    // 0x140a1c17f: mov r10d, ecx
    r10 = t83;

    // 0x140a1c182: sub ecx, eax
    rcx = t84;

    // 0x140a1c184: mov rax, r11
    rax = v6166;

    // 0x140a1c187: shr rax, 0x1d
    rax = t85;

    // 0x140a1c18b: mov rdx, r13
    rdx = v5615;

    // 0x140a1c18e: shr rdx, 0x1d
    rdx = t86;

    // 0x140a1c192: and edx, eax
    rdx = t87;

    // 0x140a1c199: mov edi, r11d
    rdi = t88;

    // 0x140a1c19c: and edi, ebx
    rdi = t89;

    // 0x140a1c19e: and r10d, ebx
    r10 = t90;

    // 0x140a1c1a1: and ecx, ebx
    rcx = t91;

    // 0x140a1c1a3: mov r8, r13
    r8 = v5615;

    // 0x140a1c1a6: shr r8, 0x1e
    r8 = t92;

    // 0x140a1c1aa: mov r9, r11
    r9 = v6166;

    // 0x140a1c1ad: shr r9, 0x1e
    r9 = t93;

    // 0x140a1c1b1: lea eax, [r8 + r9]
    rax = t94;

    // 0x140a1c1b5: and r9d, ebx
    r9 = t95;

    // 0x140a1c1bd: seta sil
    rsi = t96;

    // 0x140a1c1c6: seta dil
    rdi = t97;

    // 0x140a1c1d4: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4358;

    // 0x140a1c1db: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4523;

    // 0x140a1c1e6: add eax, esi
    rax = t98;

    // 0x140a1c1e8: mov r10d, eax
    r10 = t98;

    // 0x140a1c1eb: and r10d, ebx
    r10 = t99;

    // 0x140a1c1ee: sub eax, edx
    rax = t100;

    // 0x140a1c1f0: sub eax, edi
    rax = t101;

    // 0x140a1c1f2: and ebx, eax
    rbx = t102;

    // 0x140a1c1f4: shl rax, 0x1e
    rax = t103;

    // 0x140a1c1f8: or rcx, rax
    rcx = t104;

    // 0x140a1c1fb: mov rax, r13
    rax = v5615;

    // 0x140a1c1fe: shr rax, 0x3b
    rax = t105;

    // 0x140a1c202: mov r12, r11
    r12 = v6166;

    // 0x140a1c205: shr r11, 0x3b
    r11 = t106;

    // 0x140a1c209: and eax, r11d
    rax = t107;

    // 0x140a1c20c: shr r12, 0x3c
    r12 = t108;

    // 0x140a1c210: shr r13, 0x3c
    r13 = t109;

    // 0x140a1c217: seta r9b
    r9 = t110;

    // 0x140a1c21b: add r8d, esi
    r8 = t111;

    // 0x140a1c225: sete r8b
    r8 = t112;

    // 0x140a1c229: and sil, r8b
    rsi = t113;

    // 0x140a1c22c: or sil, r9b
    rsi = t114;

    // 0x140a1c232: seta bl
    rbx = t115;

    // 0x140a1c235: add edx, edi
    rdx = t116;

    // 0x140a1c237: neg edx
    rdx = t117;

    // 0x140a1c23f: sete dl
    rdx = t118;

    // 0x140a1c242: and dil, dl
    rdi = t119;

    // 0x140a1c245: or dil, bl
    rdi = t120;

    // 0x140a1c248: add dil, al
    rdi = t121;

    // 0x140a1c24b: add r13b, r12b
    r13 = t122;

    // 0x140a1c24e: add r13b, sil
    r13 = t123;

    // 0x140a1c251: sub r13b, dil
    r13 = t124;

    // 0x140a1c25e: and rdx, rcx
    rdx = t125;

    // 0x140a1c261: movzx eax, r13b
    rax = t126;

    // 0x140a1c265: shl rax, 0x3c
    rax = t127;

    // 0x140a1c269: or rdx, rax
    rdx = t128;

    // 0x140a1c26c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3403;

    // 0x140a1c270: sub r9, rdx
    r9 = t129;

    // 0x140a1c273: mov rcx, r9
    rcx = v6587;

    // 0x140a1c27b: add rdx, rcx
    rdx = v6578;

    // 0x140a1c288: mov r10, qword ptr [rbp - 0x50]
    r10 = v2822;

    // 0x140a1c28f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2809;

    // 0x140a1c293: lea r8, [rbx + r12]
    r8 = t130;

    // 0x140a1c297: mov rax, r8
    rax = v6622;

    // 0x140a1c29a: sub rax, rdx
    rax = t131;

    // 0x140a1c2a7: add rax, rsi
    rax = t132;

    // 0x140a1c2aa: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4943;

    // 0x140a1c2b1: imul rax, r13
    rax = v6636;

    // 0x140a1c2b5: add rcx, rax
    rcx = v6646;

    // 0x140a1c2b8: sub r9, rcx
    r9 = t133;

    // 0x140a1c2bb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3442;

    // 0x140a1c2bf: sub rcx, rdx
    rcx = t134;

    // 0x140a1c2c2: mov r14, qword ptr [rbp - 0x68]
    r14 = v3989;

    // 0x140a1c2c6: mov r11, r14
    r11 = v6676;

    // 0x140a1c2c9: sub r11, rdx
    r11 = t135;

    // 0x140a1c2cc: lea rdi, [rdx + rax]
    rdi = t136;

    // 0x140a1c2d0: sub rcx, rax
    rcx = t137;

    // 0x140a1c2d3: sub r11, rax
    r11 = t138;

    // 0x140a1c2d6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4963;

    // 0x140a1c2de: add rdi, rcx
    rdi = v6688;

    // 0x140a1c2e1: mov rax, r9
    rax = v6658;

    // 0x140a1c2e4: sub rax, rcx
    rax = v6720;

    // 0x140a1c2e7: sub r11, rcx
    r11 = v6698;

    // 0x140a1c2ea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5494;

    // 0x140a1c2ee: or rdx, qword ptr [rbp - 0x38]
    rdx = v5362;

    // 0x140a1c2f2: imul rax, rdx
    rax = v6722;

    // 0x140a1c2fa: add rdi, rax
    rdi = t139;

    // 0x140a1c2fd: sub r11, rax
    r11 = t140;

    // 0x140a1c300: mov r15, qword ptr [rbp - 0x18]
    r15 = v6036;

    // 0x140a1c304: or r15, qword ptr [rbp - 0x10]
    r15 = t141;

    // 0x140a1c308: imul r11, r15
    r11 = t142;

    // 0x140a1c30c: add r11, rdi
    r11 = t143;

    // 0x140a1c319: mov rcx, r10
    rcx = v6611;

    // 0x140a1c31f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3416;

    // 0x140a1c326: sub rdi, r9
    rdi = t144;

    // 0x140a1c333: add rax, rdi
    rax = t145;

    // 0x140a1c336: imul rax, r13
    rax = v6822;

    // 0x140a1c33a: add r9, rax
    r9 = t146;

    // 0x140a1c33d: mov r10, r9
    r10 = v6834;

    // 0x140a1c34d: mov r9, r12
    r9 = v6620;

    // 0x140a1c350: sub r9, r10
    r9 = t147;

    // 0x140a1c353: add r9, rdi
    r9 = t148;

    // 0x140a1c356: mov rdi, r14
    rdi = v6676;

    // 0x140a1c359: sub rdi, r10
    rdi = t149;

    // 0x140a1c360: add r10, rdi
    r10 = v6842;

    // 0x140a1c363: add rax, rdi
    rax = v6830;

    // 0x140a1c366: sub r9, rdi
    r9 = v6863;

    // 0x140a1c369: neg rax
    rax = t150;

    // 0x140a1c36c: imul rax, rdx
    rax = v6909;

    // 0x140a1c370: add r10, rax
    r10 = t151;

    // 0x140a1c373: sub r9, rax
    r9 = t152;

    // 0x140a1c380: add rdi, r9
    rdi = t153;

    // 0x140a1c383: imul rdi, r15
    rdi = t154;

    // 0x140a1c387: add rdi, r10
    rdi = t155;

    // 0x140a1c38a: mov rax, qword ptr [rbp - 0x78]
    rax = v3442;

    // 0x140a1c38e: sub rax, r12
    rax = t156;

    // 0x140a1c391: sub rax, rbx
    rax = t157;

    // 0x140a1c394: mov r9, rax
    r9 = v6969;

    // 0x140a1c3a1: add rax, r9
    rax = t158;

    // 0x140a1c3b0: or r10, qword ptr [rbp - 0xf0]
    r10 = v3288;

    // 0x140a1c3b7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5494;

    // 0x140a1c3bb: or rbx, rsi
    rbx = v6706;

    // 0x140a1c3be: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5362;

    // 0x140a1c3c2: or r10, rcx
    r10 = v7016;

    // 0x140a1c3c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5869;

    // 0x140a1c3cc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6036;

    // 0x140a1c3d0: or r10, rsi
    r10 = t159;

    // 0x140a1c3d3: or r10, rbx
    r10 = v7036;

    // 0x140a1c3d6: imul r10, rax
    r10 = t160;

    // 0x140a1c3e4: add r8, rax
    r8 = t161;

    // 0x140a1c3e7: add r8, r10
    r8 = t162;

    // 0x140a1c3ea: or rcx, rdx
    rcx = v7016;

    // 0x140a1c3ed: or rcx, rsi
    rcx = t163;

    // 0x140a1c3f0: or rcx, rbx
    rcx = v7079;

    // 0x140a1c3f3: mov rax, rcx
    rax = v7086;

    // 0x140a1c3f6: or rax, r13
    rax = t164;

    // 0x140a1c403: imul rsi, rax
    rsi = t165;

    // 0x140a1c411: add rax, rsi
    rax = t166;

    // 0x140a1c414: mov r10, qword ptr [rbp - 0x88]
    r10 = v2923;

    // 0x140a1c41f: mov rsi, r12
    rsi = v6620;

    // 0x140a1c422: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3520;

    // 0x140a1c429: sub rsi, r12
    rsi = t167;

    // 0x140a1c432: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5470;

    // 0x140a1c440: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2805;

    // 0x140a1c447: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6144;

    // 0x140a1c46f: or rax, r15
    rax = v6780;

    // 0x140a1c472: imul rax, rsi
    rax = t168;

    // 0x140a1c476: add rax, r12
    rax = t169;

    // 0x140a1c480: mov r9, qword ptr [rbp - 0x28]
    r9 = v4919;

    // 0x140a1c484: mov rax, r9
    rax = v7261;

    // 0x140a1c487: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3494;

    // 0x140a1c49d: add rsi, rdx
    rsi = v7265;

    // 0x140a1c4a0: mov r8, r10
    r8 = v7118;

    // 0x140a1c4a3: sub r8, rdx
    r8 = t170;

    // 0x140a1c4b4: add r8, rdi
    r8 = v7287;

    // 0x140a1c4b7: imul r8, r13
    r8 = v7301;

    // 0x140a1c4bb: add rsi, r8
    rsi = t171;

    // 0x140a1c4be: sub rdi, r8
    rdi = t172;

    // 0x140a1c4c1: imul rdi, rcx
    rdi = t173;

    // 0x140a1c4c5: add rdi, rsi
    rdi = t174;

    // 0x140a1c4e7: mov rax, r9
    rax = v7261;

    // 0x140a1c4fc: mov r10, qword ptr [rbp - 0x108]
    r10 = v3507;

    // 0x140a1c503: mov r11, qword ptr [rbp - 0x68]
    r11 = v3989;

    // 0x140a1c507: sub r10, r11
    r10 = v7375;

    // 0x140a1c50e: add r11, rax
    r11 = v7387;

    // 0x140a1c511: sub rdi, r11
    rdi = v7354;

    // 0x140a1c521: imul r9, r13
    r9 = v7409;

    // 0x140a1c525: add rax, r9
    rax = v7417;

    // 0x140a1c528: sub r10, rax
    r10 = t175;

    // 0x140a1c52b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3750;

    // 0x140a1c532: sub rdi, r11
    rdi = v7437;

    // 0x140a1c535: sub rdi, r9
    rdi = t176;

    // 0x140a1c538: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4963;

    // 0x140a1c540: sub r10, rdi
    r10 = v7429;

    // 0x140a1c543: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6740;

    // 0x140a1c547: imul r10, rcx
    r10 = v7461;

    // 0x140a1c54b: mov rax, qword ptr [rbp - 0x58]
    rax = v3429;

    // 0x140a1c54f: sub rax, r11
    rax = v7475;

    // 0x140a1c555: sub rax, rdi
    rax = v7485;

    // 0x140a1c558: sub rax, r10
    rax = t177;

    // 0x140a1c55b: imul rax, r15
    rax = t178;

    // 0x140a1c55f: add r9, r11
    r9 = v7417;

    // 0x140a1c562: add r9, rdi
    r9 = v7513;

    // 0x140a1c565: add r9, r10
    r9 = t179;

    // 0x140a1c568: add r9, rax
    r9 = t180;

    // 0x140a1c598: add rax, r8
    rax = v7585;

    // 0x140a1c59b: imul rax, r13
    rax = v7587;

    // 0x140a1c5b3: sub r8, rdx
    r8 = v7599;

    // 0x140a1c5c3: imul rdi, rcx
    rdi = v7631;

    // 0x140a1c5d7: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7653;

    // 0x140a1c5ec: imul r9, qword ptr [rbp - 0x18]
    r9 = t181;

    // 0x140a1c5f1: add rsi, qword ptr [rbp - 0x90]
    rsi = v3468;

    // 0x140a1c5fb: add rsi, rdx
    rsi = v7695;

    // 0x140a1c604: add rsi, r9
    rsi = t182;

    // 0x140a1c611: add rax, rsi
    rax = t183;

    // 0x140a1c614: add rax, qword ptr [rbp - 0x20]
    rax = t184;

    // 0x140a1c618: mov r12, r14
    r12 = v7154;

    // 0x140a1c622: pop rbp
    rbp = v2057;

    // 0x1404344e1: mov rsp, r12
    rsp = v7753;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6791;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6951;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7064;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7120;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7242;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7333;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7537;

    // 0x14038d2f8: pop rax
    rax = v7813;

    // 0x14038d313: pop rax
    rax = v8081;

    // 0x14038d3d5: pop rbx
    rbx = v7831;

    // 0x14038d3d6: pop rax
    rax = v8128;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v8190;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8506;

    // 0x14038efcd: mov rsp, r12
    rsp = v8473;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;

    // 0x14038f004: mov r12, rsp
    r12 = v8546;

    // 0x141407120: mov rbp, rsp
    rbp = v9540;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v7781;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v7787;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7793;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v7801;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v7811;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v8203;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v7833;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v7837;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t195;

    // 0x1414071a0: cmove rax, rcx
    rax = t196;

    // 0x1414071b2: sete dl
    rdx = t197;

    // 0x1414071bc: or bl, dl
    rbx = t198;

    // 0x1414071c8: xor r8, r15
    r8 = t199;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t200;

    // 0x1414071df: cmovne rcx, rax
    rcx = t201;

    // 0x1414071f2: cmovne rax, rdx
    rax = t202;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t203;

    // 0x141407201: mov rdi, r10
    rdi = v9575;

    // 0x141407204: cmove r14, r10
    r14 = t204;

    // 0x14140720b: cmove r13, r8
    r13 = t205;

    // 0x141407212: cmovne r10, r11
    r10 = t206;

    // 0x141407220: mov rcx, rax
    rcx = v9777;

    // 0x141407228: cmovne r8, rdi
    r8 = t207;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t208;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t209;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t210;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t211;

    // 0x141407250: cmovne rbx, rdi
    rbx = t212;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v9750;

    // 0x1414072b0: pop rbp
    rbp = v7823;

    // 0x14040cf83: mov rsp, r12
    rsp = v9521;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9825;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v9803;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9805;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9807;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9809;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9744;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7815;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7817;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7823;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9775;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9779;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9783;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10011;

    // 0x14014ff7b: mov rax, rcx
    rax = v10005;

    // 0x14014ff88: mov r10, rsi
    r10 = v10139;

    // 0x14014ff8b: imul r10, r8
    r10 = t213;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10147;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t214;

    // 0x14014ff96: mov rcx, r10
    rcx = v10147;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t215;

    // 0x14014ff9d: shr rbx, cl
    rbx = t216;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10061;

    // 0x14014ffa3: xor rbx, r10
    rbx = t217;

    // 0x14014ffa6: imul rbx, r8
    rbx = t218;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t219;

    // 0x14014ffad: shl rax, 0x30
    rax = t220;

    // 0x14014ffb1: or rax, r9
    rax = t221;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t222;

    // 0x14014ffc9: neg rcx
    rcx = t223;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t224;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t225;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t226;

    // 0x14014fff8: imul rdx, rbx
    rdx = t227;

    // 0x140150003: sub r9, rdx
    r9 = t228;

    // 0x140150006: mov rdx, rax
    rdx = v10203;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404727cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415a0378: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415a0386: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1415a039b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a1b666: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1b684: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x140a1b73b: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v2923;

    // 0x140a1b779: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2917;

    // 0x140a1b7cf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa10ac975a33114c4;

    // 0x140a1b7f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x681085e45d231029;

    // 0x140a1b804: cmp r12, rax
    *(bytes<0>*)<sym> = 0x681085e45d23102a;

    // 0x140a1b816: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc21920f99c7c4756;

    // 0x140a1b81c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3258;

    // 0x140a1b82c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc21920f99c7c4755;

    // 0x140a1b835: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3288;

    // 0x140a1b859: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3239;

    // 0x140a1b867: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140a1b872: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3390;

    // 0x140a1b87a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t320;
    *(uint8_t*)0x7fff001fedee = t321;
    *(uint8_t*)0x7fff001feded = t322;
    *(uint8_t*)0x7fff001fedec = t323;
    *(uint8_t*)0x7fff001fedeb = t324;
    *(uint8_t*)0x7fff001fedea = t325;
    *(uint8_t*)0x7fff001fede9 = t326;
    *(uint64_t*)0x7fff001fede8 = v3403;

    // 0x140a1b882: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v3416;

    // 0x140a1b88d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3429;

    // 0x140a1b898: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t334;
    *(uint8_t*)0x7fff001fedbe = t335;
    *(uint8_t*)0x7fff001fedbd = t336;
    *(uint8_t*)0x7fff001fedbc = t337;
    *(uint8_t*)0x7fff001fedbb = t338;
    *(uint8_t*)0x7fff001fedba = t339;
    *(uint8_t*)0x7fff001fedb9 = t340;
    *(uint64_t*)0x7fff001fedb8 = v3442;

    // 0x140a1b8a3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3455;

    // 0x140a1b8ae: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3468;

    // 0x140a1b8bc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v3481;

    // 0x140a1b8ca: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t348;
    *(uint8_t*)0x7fff001fedd6 = t349;
    *(uint8_t*)0x7fff001fedd5 = t350;
    *(uint8_t*)0x7fff001fedd4 = t351;
    *(uint8_t*)0x7fff001fedd3 = t352;
    *(uint8_t*)0x7fff001fedd2 = t353;
    *(uint8_t*)0x7fff001fedd1 = t354;
    *(uint64_t*)0x7fff001fedd0 = v3494;

    // 0x140a1b8d5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t355;
    *(uint8_t*)0x7fff001fed2e = t356;
    *(uint8_t*)0x7fff001fed2d = t357;
    *(uint8_t*)0x7fff001fed2c = t358;
    *(uint8_t*)0x7fff001fed2b = t359;
    *(uint8_t*)0x7fff001fed2a = t360;
    *(uint8_t*)0x7fff001fed29 = t361;
    *(uint64_t*)0x7fff001fed28 = v3507;

    // 0x140a1b8e3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x37;
    *(uint8_t*)0x7fff001fed3e = 0xda;
    *(uint8_t*)0x7fff001fed3d = 0xba;
    *(uint8_t*)0x7fff001fed3c = 0x4e;
    *(uint8_t*)0x7fff001fed3b = 0x4a;
    *(uint8_t*)0x7fff001fed3a = 0x48;
    *(uint8_t*)0x7fff001fed39 = 0x5f;
    *(uint64_t*)0x7fff001fed38 = v3520;

    // 0x140a1b8f4: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fed27 = t334;
    *(uint8_t*)0x7fff001fed26 = t335;
    *(uint8_t*)0x7fff001fed25 = t336;
    *(uint8_t*)0x7fff001fed24 = t337;
    *(uint8_t*)0x7fff001fed23 = t338;
    *(uint8_t*)0x7fff001fed22 = t339;
    *(uint8_t*)0x7fff001fed21 = t340;
    *(uint64_t*)0x7fff001fed20 = v3442;

    // 0x140a1b922: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3206;

    // 0x140a1b997: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2211441d454b8366;

    // 0x140a1b99e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3737;

    // 0x140a1b9a6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t362;
    *(uint8_t*)0x7fff001fed36 = t363;
    *(uint8_t*)0x7fff001fed35 = t364;
    *(uint8_t*)0x7fff001fed34 = t365;
    *(uint8_t*)0x7fff001fed33 = t366;
    *(uint8_t*)0x7fff001fed32 = t367;
    *(uint8_t*)0x7fff001fed31 = t368;
    *(uint64_t*)0x7fff001fed30 = v3750;

    // 0x140a1bae7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3989;

    // 0x140a1bb1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ab56d17bcb5db8f;

    // 0x140a1bb9e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0xe;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0xa8;
    *(uint8_t*)0x7fff001fed62 = 0x66;
    *(uint8_t*)0x7fff001fed61 = 0xaa;
    *(uint64_t*)0x7fff001fed60 = v4358;

    // 0x140a1bc39: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v4523;

    // 0x140a1bca6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x99;
    *(uint8_t*)0x7fff001fed5e = 0xec;
    *(uint8_t*)0x7fff001fed5d = 0x20;
    *(uint8_t*)0x7fff001fed5c = 0x2c;
    *(uint8_t*)0x7fff001fed5b = 0xb8;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v4647;

    // 0x140a1bd92: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4919;

    // 0x140a1bda2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4943;

    // 0x140a1bdac: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4963;

    // 0x140a1bece: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x140a1bef7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5362;

    // 0x140a1bf02: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xc3;
    *(uint8_t*)0x7fff001fed7e = 0x1e;
    *(uint8_t*)0x7fff001fed7d = 0xfe;
    *(uint8_t*)0x7fff001fed7c = 0xb7;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v5379;

    // 0x140a1bf4f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x5c;
    *(uint8_t*)0x7fff001fed86 = 0x5a;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0x28;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0x64;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint64_t*)0x7fff001fed80 = v5470;

    // 0x140a1bf67: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5494;

    // 0x140a1bfa0: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5352;

    // 0x140a1bfe8: mov ecx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x140a1c013: mov ecx, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x140a1c04a: mov ecx, edx
    *(bytes<0>*)<sym> = t371;

    // 0x140a1c099: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5869;

    // 0x140a1c0cb: mov ecx, esi
    *(bytes<0>*)<sym> = t372;

    // 0x140a1c0e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x140a1c116: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x140a1c11b: movzx eax, r9b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x140a1c11f: and r14d, eax
    *(bytes<0>*)<sym> = t377;

    // 0x140a1c122: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t378;
    *(uint8_t*)0x7fff001fee1e = t379;
    *(uint8_t*)0x7fff001fee1d = t380;
    *(uint8_t*)0x7fff001fee1c = t381;
    *(uint8_t*)0x7fff001fee1b = t382;
    *(uint8_t*)0x7fff001fee1a = t383;
    *(uint8_t*)0x7fff001fee19 = t384;
    *(uint64_t*)0x7fff001fee18 = v6036;

    // 0x140a1c168: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v6144;

    // 0x140a1c16c: mov eax, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x140a1c176: and eax, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x140a1c179: add eax, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140a1c17b: lea ecx, [r11 + r13]
    *(bytes<0>*)<sym> = t395;

    // 0x140a1c182: sub ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x140a1c192: and edx, eax
    *(bytes<0>*)<sym> = t397;

    // 0x140a1c199: mov edi, r11d
    *(bytes<0>*)<sym> = t398;

    // 0x140a1c19c: and edi, ebx
    *(bytes<0>*)<sym> = t399;

    // 0x140a1c19e: and r10d, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x140a1c1a1: and ecx, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x140a1c1b1: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t402;

    // 0x140a1c1b5: and r9d, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x140a1c1ba: cmp edi, r10d
    *(bytes<0>*)<sym> = t404;

    // 0x140a1c1c3: cmp ecx, r10d
    *(bytes<0>*)<sym> = t405;

    // 0x140a1c1e2: mov qword ptr [r10 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v6321;

    // 0x140a1c1e6: add eax, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140a1c1eb: and r10d, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x140a1c1ee: sub eax, edx
    *(bytes<0>*)<sym> = t408;

    // 0x140a1c1f0: sub eax, edi
    *(bytes<0>*)<sym> = t409;

    // 0x140a1c1f2: and ebx, eax
    *(bytes<0>*)<sym> = t410;

    // 0x140a1c209: and eax, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x140a1c214: cmp r9d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x140a1c21b: add r8d, esi
    *(bytes<0>*)<sym> = t413;

    // 0x140a1c21e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t414;

    // 0x140a1c22f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x140a1c235: add edx, edi
    *(bytes<0>*)<sym> = t416;

    // 0x140a1c237: neg edx
    *(bytes<0>*)<sym> = t417;

    // 0x140a1c239: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t418;

    // 0x140a1c261: movzx eax, r13b
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x140a1c2f6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6740;

    // 0x140a1c44b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t421;
    *(uint8_t*)0x7fff001fee46 = t422;
    *(uint8_t*)0x7fff001fee45 = t423;
    *(uint8_t*)0x7fff001fee44 = t424;
    *(uint8_t*)0x7fff001fee43 = t425;
    *(uint8_t*)0x7fff001fee42 = t426;
    *(uint8_t*)0x7fff001fee41 = t427;
    *(uint64_t*)0x7fff001fee40 = v7156;

    // 0x140a1c44e: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
    *(uint64_t*)0x7fff001fee48 = v6791;

    // 0x140a1c452: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t435;
    *(uint8_t*)0x7fff001fee76 = t436;
    *(uint8_t*)0x7fff001fee75 = t437;
    *(uint8_t*)0x7fff001fee74 = t438;
    *(uint8_t*)0x7fff001fee73 = t439;
    *(uint8_t*)0x7fff001fee72 = t440;
    *(uint8_t*)0x7fff001fee71 = t441;
    *(uint64_t*)0x7fff001fee70 = v6951;

    // 0x140a1c456: mov qword ptr [r14 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t442;
    *(uint8_t*)0x7fff001feece = t443;
    *(uint8_t*)0x7fff001feecd = t444;
    *(uint8_t*)0x7fff001feecc = t445;
    *(uint8_t*)0x7fff001feecb = t446;
    *(uint8_t*)0x7fff001feeca = t447;
    *(uint8_t*)0x7fff001feec9 = t448;
    *(uint64_t*)0x7fff001feec8 = v7064;

    // 0x140a1c45d: mov qword ptr [r14 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7120;

    // 0x140a1c479: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v7242;

    // 0x140a1c4c8: mov qword ptr [r14 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v7333;

    // 0x140a1c56b: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v7537;

    // 0x140a1c587: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7566;

    // 0x1404344f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1404344f5;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t470;
    *(uint8_t*)0x7fff001fee3e = t471;
    *(uint8_t*)0x7fff001fee3d = t472;
    *(uint8_t*)0x7fff001fee3c = t473;
    *(uint8_t*)0x7fff001fee3b = t474;
    *(uint8_t*)0x7fff001fee3a = t475;
    *(uint8_t*)0x7fff001fee39 = t476;
    *(uint64_t*)0x7fff001fee38 = v7781;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t477;
    *(uint8_t*)0x7fff001fee66 = t478;
    *(uint8_t*)0x7fff001fee65 = t479;
    *(uint8_t*)0x7fff001fee64 = t480;
    *(uint8_t*)0x7fff001fee63 = t481;
    *(uint8_t*)0x7fff001fee62 = t482;
    *(uint8_t*)0x7fff001fee61 = t483;
    *(uint64_t*)0x7fff001fee60 = v7787;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7791;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t484;
    *(uint8_t*)0x7fff001fee86 = t485;
    *(uint8_t*)0x7fff001fee85 = t486;
    *(uint8_t*)0x7fff001fee84 = t487;
    *(uint8_t*)0x7fff001fee83 = t488;
    *(uint8_t*)0x7fff001fee82 = t489;
    *(uint8_t*)0x7fff001fee81 = t490;
    *(uint64_t*)0x7fff001fee80 = v7793;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t491;
    *(uint8_t*)0x7fff001feebe = t492;
    *(uint8_t*)0x7fff001feebd = t493;
    *(uint8_t*)0x7fff001feebc = t494;
    *(uint8_t*)0x7fff001feebb = t495;
    *(uint8_t*)0x7fff001feeba = t496;
    *(uint8_t*)0x7fff001feeb9 = t497;
    *(uint64_t*)0x7fff001feeb8 = v7801;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v7813;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8067;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8081;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8115;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v8128;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t498;
    *(uint8_t*)0x7fff001fee1e = t499;
    *(uint8_t*)0x7fff001fee1d = t500;
    *(uint8_t*)0x7fff001fee1c = t501;
    *(uint8_t*)0x7fff001fee1b = t502;
    *(uint8_t*)0x7fff001fee1a = t503;
    *(uint8_t*)0x7fff001fee19 = t504;
    *(uint64_t*)0x7fff001fee18 = v7831;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8190;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t505;
    *(uint8_t*)0x7fff001fef1e = t506;
    *(uint8_t*)0x7fff001fef1d = t507;
    *(uint8_t*)0x7fff001fef1c = t508;
    *(uint8_t*)0x7fff001fef1b = t509;
    *(uint8_t*)0x7fff001fef1a = t510;
    *(uint8_t*)0x7fff001fef19 = t511;
    *(uint64_t*)0x7fff001fef18 = v7811;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v8206;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v7815;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t519;
    *(uint8_t*)0x7fff001fef36 = t520;
    *(uint8_t*)0x7fff001fef35 = t521;
    *(uint8_t*)0x7fff001fef34 = t522;
    *(uint8_t*)0x7fff001fef33 = t523;
    *(uint8_t*)0x7fff001fef32 = t524;
    *(uint8_t*)0x7fff001fef31 = t525;
    *(uint64_t*)0x7fff001fef30 = v7817;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7819;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t526;
    *(uint8_t*)0x7fff001fef56 = t527;
    *(uint8_t*)0x7fff001fef55 = t528;
    *(uint8_t*)0x7fff001fef54 = t529;
    *(uint8_t*)0x7fff001fef53 = t530;
    *(uint8_t*)0x7fff001fef52 = t531;
    *(uint8_t*)0x7fff001fef51 = t532;
    *(uint64_t*)0x7fff001fef50 = v7823;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7825;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t533;
    *(uint8_t*)0x7fff001fef86 = t534;
    *(uint8_t*)0x7fff001fef85 = t535;
    *(uint8_t*)0x7fff001fef84 = t536;
    *(uint8_t*)0x7fff001fef83 = t537;
    *(uint8_t*)0x7fff001fef82 = t538;
    *(uint8_t*)0x7fff001fef81 = t539;
    *(uint64_t*)0x7fff001fef80 = v8203;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t540;
    *(uint8_t*)0x7fff001fef8e = t541;
    *(uint8_t*)0x7fff001fef8d = t542;
    *(uint8_t*)0x7fff001fef8c = t543;
    *(uint8_t*)0x7fff001fef8b = t544;
    *(uint8_t*)0x7fff001fef8a = t545;
    *(uint8_t*)0x7fff001fef89 = t546;
    *(uint64_t*)0x7fff001fef88 = v7833;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t547;
    *(uint8_t*)0x7fff001fefa6 = t548;
    *(uint8_t*)0x7fff001fefa5 = t549;
    *(uint8_t*)0x7fff001fefa4 = t550;
    *(uint8_t*)0x7fff001fefa3 = t551;
    *(uint8_t*)0x7fff001fefa2 = t552;
    *(uint8_t*)0x7fff001fefa1 = t553;
    *(uint64_t*)0x7fff001fefa0 = v7837;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8506;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8528;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t554;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v7894;
    *(uint8_t*)0x7fff001fedde = v7895;
    *(uint8_t*)0x7fff001feddd = v7896;
    *(uint8_t*)0x7fff001feddc = v7897;
    *(uint8_t*)0x7fff001feddb = v7898;
    *(uint8_t*)0x7fff001fedda = v7899;
    *(uint8_t*)0x7fff001fedd9 = v7900;
    *(uint8_t*)0x7fff001fedd7 = v7875;
    *(uint8_t*)0x7fff001fedd6 = v7876;
    *(uint8_t*)0x7fff001fedd5 = v7877;
    *(uint8_t*)0x7fff001fedd4 = v7878;
    *(uint8_t*)0x7fff001fedd3 = v7879;
    *(uint8_t*)0x7fff001fedd2 = v7880;
    *(uint8_t*)0x7fff001fedd1 = v7881;
    *(uint128_t*)0x7fff001fedd0 = v8561;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t555;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v7924;
    *(uint8_t*)0x7fff001fedfe = v7925;
    *(uint8_t*)0x7fff001fedfd = v7926;
    *(uint8_t*)0x7fff001fedfc = v7927;
    *(uint8_t*)0x7fff001fedfb = v7928;
    *(uint8_t*)0x7fff001fedfa = v7929;
    *(uint8_t*)0x7fff001fedf9 = v7930;
    *(uint8_t*)0x7fff001fedf7 = v7905;
    *(uint8_t*)0x7fff001fedf6 = v7906;
    *(uint8_t*)0x7fff001fedf5 = v7907;
    *(uint8_t*)0x7fff001fedf4 = v7908;
    *(uint8_t*)0x7fff001fedf3 = v7909;
    *(uint8_t*)0x7fff001fedf2 = v7910;
    *(uint8_t*)0x7fff001fedf1 = v7911;
    *(uint128_t*)0x7fff001fedf0 = v8638;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t556;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7965;
    *(uint8_t*)0x7fff001fee1e = v7966;
    *(uint8_t*)0x7fff001fee1d = v7967;
    *(uint8_t*)0x7fff001fee1c = v7968;
    *(uint8_t*)0x7fff001fee1b = v7969;
    *(uint8_t*)0x7fff001fee1a = v7970;
    *(uint8_t*)0x7fff001fee19 = v7971;
    *(uint8_t*)0x7fff001fee17 = v7954;
    *(uint8_t*)0x7fff001fee16 = v7955;
    *(uint8_t*)0x7fff001fee15 = v7956;
    *(uint8_t*)0x7fff001fee14 = v7957;
    *(uint8_t*)0x7fff001fee13 = v7958;
    *(uint8_t*)0x7fff001fee12 = v7959;
    *(uint8_t*)0x7fff001fee11 = v7960;
    *(uint128_t*)0x7fff001fee10 = v8715;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t557;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v8071;
    *(uint8_t*)0x7fff001fee5e = v8072;
    *(uint8_t*)0x7fff001fee5d = v8073;
    *(uint8_t*)0x7fff001fee5c = v8074;
    *(uint8_t*)0x7fff001fee5b = v8075;
    *(uint8_t*)0x7fff001fee5a = v8076;
    *(uint8_t*)0x7fff001fee59 = v8077;
    *(uint8_t*)0x7fff001fee58 = v8078;
    *(uint8_t*)0x7fff001fee57 = v8033;
    *(uint8_t*)0x7fff001fee56 = v8034;
    *(uint8_t*)0x7fff001fee55 = v8035;
    *(uint8_t*)0x7fff001fee54 = v8036;
    *(uint8_t*)0x7fff001fee53 = v8037;
    *(uint8_t*)0x7fff001fee52 = v8038;
    *(uint8_t*)0x7fff001fee51 = v8039;
    *(uint128_t*)0x7fff001fee50 = v8868;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t558;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v8261;
    *(uint8_t*)0x7fff001feebe = v8262;
    *(uint8_t*)0x7fff001feebd = v8263;
    *(uint8_t*)0x7fff001feebc = v8264;
    *(uint8_t*)0x7fff001feebb = v8265;
    *(uint8_t*)0x7fff001feeba = v8266;
    *(uint8_t*)0x7fff001feeb9 = v8267;
    *(uint8_t*)0x7fff001feeb7 = v8250;
    *(uint8_t*)0x7fff001feeb6 = v8251;
    *(uint8_t*)0x7fff001feeb5 = v8252;
    *(uint8_t*)0x7fff001feeb4 = v8253;
    *(uint8_t*)0x7fff001feeb3 = v8254;
    *(uint8_t*)0x7fff001feeb2 = v8255;
    *(uint8_t*)0x7fff001feeb1 = v8256;
    *(uint128_t*)0x7fff001feeb0 = v9097;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t559;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v8283;
    *(uint8_t*)0x7fff001feece = v8284;
    *(uint8_t*)0x7fff001feecd = v8285;
    *(uint8_t*)0x7fff001feecc = v8286;
    *(uint8_t*)0x7fff001feecb = v8287;
    *(uint8_t*)0x7fff001feeca = v8288;
    *(uint8_t*)0x7fff001feec9 = v8289;
    *(uint8_t*)0x7fff001feec7 = v8272;
    *(uint8_t*)0x7fff001feec6 = v8273;
    *(uint8_t*)0x7fff001feec5 = v8274;
    *(uint8_t*)0x7fff001feec4 = v8275;
    *(uint8_t*)0x7fff001feec3 = v8276;
    *(uint8_t*)0x7fff001feec2 = v8277;
    *(uint8_t*)0x7fff001feec1 = v8278;
    *(uint128_t*)0x7fff001feec0 = v9136;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t560;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v8324;
    *(uint8_t*)0x7fff001feeee = v8325;
    *(uint8_t*)0x7fff001feeed = v8326;
    *(uint8_t*)0x7fff001feeec = v8327;
    *(uint8_t*)0x7fff001feeeb = v8328;
    *(uint8_t*)0x7fff001feeea = v8329;
    *(uint8_t*)0x7fff001feee9 = v8330;
    *(uint8_t*)0x7fff001feee7 = v8305;
    *(uint8_t*)0x7fff001feee6 = v8306;
    *(uint8_t*)0x7fff001feee5 = v8307;
    *(uint8_t*)0x7fff001feee4 = v8308;
    *(uint8_t*)0x7fff001feee3 = v8309;
    *(uint8_t*)0x7fff001feee2 = v8310;
    *(uint8_t*)0x7fff001feee1 = v8311;
    *(uint128_t*)0x7fff001feee0 = v9213;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t561;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v8384;
    *(uint8_t*)0x7fff001fef1e = v8385;
    *(uint8_t*)0x7fff001fef1d = v8386;
    *(uint8_t*)0x7fff001fef1c = v8387;
    *(uint8_t*)0x7fff001fef1b = v8388;
    *(uint8_t*)0x7fff001fef1a = v8389;
    *(uint8_t*)0x7fff001fef19 = v8390;
    *(uint8_t*)0x7fff001fef17 = v8365;
    *(uint8_t*)0x7fff001fef16 = v8366;
    *(uint8_t*)0x7fff001fef15 = v8367;
    *(uint8_t*)0x7fff001fef14 = v8368;
    *(uint8_t*)0x7fff001fef13 = v8369;
    *(uint8_t*)0x7fff001fef12 = v8370;
    *(uint8_t*)0x7fff001fef11 = v8371;
    *(uint128_t*)0x7fff001fef10 = v9328;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t562;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v8414;
    *(uint8_t*)0x7fff001fef2e = v8415;
    *(uint8_t*)0x7fff001fef2d = v8416;
    *(uint8_t*)0x7fff001fef2c = v8417;
    *(uint8_t*)0x7fff001fef2b = v8418;
    *(uint8_t*)0x7fff001fef2a = v8419;
    *(uint8_t*)0x7fff001fef29 = v8420;
    *(uint8_t*)0x7fff001fef27 = v8395;
    *(uint8_t*)0x7fff001fef26 = v8396;
    *(uint8_t*)0x7fff001fef25 = v8397;
    *(uint8_t*)0x7fff001fef24 = v8398;
    *(uint8_t*)0x7fff001fef23 = v8399;
    *(uint8_t*)0x7fff001fef22 = v8400;
    *(uint8_t*)0x7fff001fef21 = v8401;
    *(uint128_t*)0x7fff001fef20 = v9367;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t563;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v8425;
    *(uint8_t*)0x7fff001fef3e = v8426;
    *(uint8_t*)0x7fff001fef3d = v8427;
    *(uint8_t*)0x7fff001fef3c = v8428;
    *(uint8_t*)0x7fff001fef3b = v8429;
    *(uint8_t*)0x7fff001fef3a = v8430;
    *(uint8_t*)0x7fff001fef39 = v8431;
    *(uint8_t*)0x7fff001fef37 = v8406;
    *(uint8_t*)0x7fff001fef36 = v8407;
    *(uint8_t*)0x7fff001fef35 = v8408;
    *(uint8_t*)0x7fff001fef34 = v8409;
    *(uint8_t*)0x7fff001fef33 = v8410;
    *(uint8_t*)0x7fff001fef32 = v8411;
    *(uint8_t*)0x7fff001fef31 = v8412;
    *(uint128_t*)0x7fff001fef30 = v9406;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t526;
    *(uint8_t*)0x7fff001fedc6 = t527;
    *(uint8_t*)0x7fff001fedc5 = t528;
    *(uint8_t*)0x7fff001fedc4 = t529;
    *(uint8_t*)0x7fff001fedc3 = t530;
    *(uint8_t*)0x7fff001fedc2 = t531;
    *(uint8_t*)0x7fff001fedc1 = t532;
    *(uint64_t*)0x7fff001fedc0 = v7823;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v9562;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v9577;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t578;
    *(uint8_t*)0x7fff001fed9e = t579;
    *(uint8_t*)0x7fff001fed9d = t580;
    *(uint8_t*)0x7fff001fed9c = t581;
    *(uint8_t*)0x7fff001fed9b = t582;
    *(uint8_t*)0x7fff001fed9a = t583;
    *(uint8_t*)0x7fff001fed99 = t584;
    *(uint64_t*)0x7fff001fed98 = v9590;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t585;
    *(uint8_t*)0x7fff001fed96 = t586;
    *(uint8_t*)0x7fff001fed95 = t587;
    *(uint8_t*)0x7fff001fed94 = t588;
    *(uint8_t*)0x7fff001fed93 = t589;
    *(uint8_t*)0x7fff001fed92 = t590;
    *(uint8_t*)0x7fff001fed91 = t591;
    *(uint64_t*)0x7fff001fed90 = v9607;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v9577;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v9590;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v9622;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint8_t*)0x7fff001fefdb = t603;
    *(uint8_t*)0x7fff001fefda = t604;
    *(uint8_t*)0x7fff001fefd9 = t605;
    *(uint64_t*)0x7fff001fefd8 = v9620;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v9624;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9694;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t606;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t607;
    *(uint8_t*)0x7fff001fedb6 = t608;
    *(uint8_t*)0x7fff001fedb5 = t609;
    *(uint8_t*)0x7fff001fedb4 = t610;
    *(uint8_t*)0x7fff001fedb3 = t611;
    *(uint8_t*)0x7fff001fedb2 = t612;
    *(uint8_t*)0x7fff001fedb1 = t613;
    *(uint64_t*)0x7fff001fedb0 = v9750;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t606;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t606;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t606;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v9840;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t614;
    *(uint8_t*)0x7fff001fedd6 = t615;
    *(uint8_t*)0x7fff001fedd5 = t616;
    *(uint8_t*)0x7fff001fedd4 = t617;
    *(uint8_t*)0x7fff001fedd3 = t618;
    *(uint8_t*)0x7fff001fedd2 = t619;
    *(uint8_t*)0x7fff001fedd1 = t620;
    *(uint64_t*)0x7fff001fedd0 = v9825;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v9803;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t628;
    *(uint8_t*)0x7fff001fee1e = t629;
    *(uint8_t*)0x7fff001fee1d = t630;
    *(uint8_t*)0x7fff001fee1c = t631;
    *(uint8_t*)0x7fff001fee1b = t632;
    *(uint8_t*)0x7fff001fee1a = t633;
    *(uint8_t*)0x7fff001fee19 = t634;
    *(uint64_t*)0x7fff001fee18 = v9805;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t635;
    *(uint8_t*)0x7fff001fee56 = t636;
    *(uint8_t*)0x7fff001fee55 = t637;
    *(uint8_t*)0x7fff001fee54 = t638;
    *(uint8_t*)0x7fff001fee53 = t639;
    *(uint8_t*)0x7fff001fee52 = t640;
    *(uint8_t*)0x7fff001fee51 = t641;
    *(uint64_t*)0x7fff001fee50 = v9807;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v9903;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t642;
    *(uint8_t*)0x7fff001feeb6 = t643;
    *(uint8_t*)0x7fff001feeb5 = t644;
    *(uint8_t*)0x7fff001feeb4 = t645;
    *(uint8_t*)0x7fff001feeb3 = t646;
    *(uint8_t*)0x7fff001feeb2 = t647;
    *(uint8_t*)0x7fff001feeb1 = t648;
    *(uint64_t*)0x7fff001feeb0 = v9809;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t649;
    *(uint8_t*)0x7fff001feebe = t650;
    *(uint8_t*)0x7fff001feebd = t651;
    *(uint8_t*)0x7fff001feebc = t652;
    *(uint8_t*)0x7fff001feebb = t653;
    *(uint8_t*)0x7fff001feeba = t654;
    *(uint8_t*)0x7fff001feeb9 = t655;
    *(uint64_t*)0x7fff001feeb8 = v9744;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t656;
    *(uint8_t*)0x7fff001fef1e = t657;
    *(uint8_t*)0x7fff001fef1d = t658;
    *(uint8_t*)0x7fff001fef1c = t659;
    *(uint8_t*)0x7fff001fef1b = t660;
    *(uint8_t*)0x7fff001fef1a = t661;
    *(uint8_t*)0x7fff001fef19 = t662;
    *(uint64_t*)0x7fff001fef18 = v9775;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t663;
    *(uint8_t*)0x7fff001fef26 = t664;
    *(uint8_t*)0x7fff001fef25 = t665;
    *(uint8_t*)0x7fff001fef24 = t666;
    *(uint8_t*)0x7fff001fef23 = t667;
    *(uint8_t*)0x7fff001fef22 = t668;
    *(uint8_t*)0x7fff001fef21 = t669;
    *(uint64_t*)0x7fff001fef20 = v9779;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t670;
    *(uint8_t*)0x7fff001fef3e = t671;
    *(uint8_t*)0x7fff001fef3d = t672;
    *(uint8_t*)0x7fff001fef3c = t673;
    *(uint8_t*)0x7fff001fef3b = t674;
    *(uint8_t*)0x7fff001fef3a = t675;
    *(uint8_t*)0x7fff001fef39 = t676;
    *(uint64_t*)0x7fff001fef38 = v9783;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t677;
    *(uint8_t*)0x7fff001fef86 = t678;
    *(uint8_t*)0x7fff001fef85 = t679;
    *(uint8_t*)0x7fff001fef84 = t680;
    *(uint8_t*)0x7fff001fef83 = t681;
    *(uint8_t*)0x7fff001fef82 = t682;
    *(uint8_t*)0x7fff001fef81 = t683;
    *(uint64_t*)0x7fff001fef80 = v10017;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t684;
    *(uint8_t*)0x7fff001fef7e = t685;
    *(uint8_t*)0x7fff001fef7d = t686;
    *(uint8_t*)0x7fff001fef7c = t687;
    *(uint8_t*)0x7fff001fef7b = t688;
    *(uint8_t*)0x7fff001fef7a = t689;
    *(uint8_t*)0x7fff001fef79 = t690;
    *(uint64_t*)0x7fff001fef78 = v10025;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t691;
    *(uint8_t*)0x7fff001fef76 = t692;
    *(uint8_t*)0x7fff001fef75 = t693;
    *(uint8_t*)0x7fff001fef74 = t694;
    *(uint8_t*)0x7fff001fef73 = t695;
    *(uint8_t*)0x7fff001fef72 = t696;
    *(uint8_t*)0x7fff001fef71 = t697;
    *(uint64_t*)0x7fff001fef70 = v10057;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t698;
    *(uint8_t*)0x7fff001fef6e = t699;
    *(uint8_t*)0x7fff001fef6d = t700;
    *(uint8_t*)0x7fff001fef6c = t701;
    *(uint8_t*)0x7fff001fef6b = t702;
    *(uint8_t*)0x7fff001fef6a = t703;
    *(uint8_t*)0x7fff001fef69 = t704;
    *(uint64_t*)0x7fff001fef68 = v10055;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;
```
