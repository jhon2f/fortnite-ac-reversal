# Devirtualized pseudocode — chain driver_140496415

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496415` |
| seed | `0xae65ba1100f10b57` |
| insns_emulated | `3775` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1616` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 6646 |
| stmts after lifting | 1925 |
| constant-only writes before fold | 921 |
| constant-only writes after fold  | 921 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 437 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1618
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3192)
    t2 = zext<?>(v3233)
    t3 = (v3241 >> 0x1f)
    t4 = concat(0x0, (((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3300)
    t6 = zext<?>(v3326)
    t7 = zext<?>(v3335)
    t8 = (v3327 << 0x1f)
    t9 = (v3234 | v3343)
   t10 = (v3357 >> 0x3e)
   t11 = concat(extract<63:8>(v3336), (((~(v3377) & ~(v3381)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3385)
   t13 = concat(extract<63:8>(v3386), ((v3399 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, (((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)) | (((~(v3377) & ~(v3381)) == 1) ? 0x1 : 0x0)))
   t16 = concat(extract<63:8>(v3336), 0x1)
   t17 = concat(0x0, ((((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)) | (((~(v3377) & ~(v3381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3359)))
   t18 = (v3466 & v3350)
   t19 = zext<?>(v3476)
   t20 = (v3477 << 0x3e)
   t21 = (v3468 | v3479)
   t22 = (v3495 ^ v3493)
   t23 = (v3499 * v3493)
   t24 = (v3510 >> 0x3c)
   t25 = (v3519 >> 0x20)
   t26 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t27 = (v3528 ^ v3506)
   t28 = (v3535 * v3493)
   t29 = (v3548 ^ v3546)
   t30 = (v3552 * v3546)
   t31 = (v3563 >> 0x3c)
   t32 = (v3572 >> 0x20)
   t33 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t34 = (v3581 ^ v3559)
   t35 = (v3588 * v3546)
   t36 = (v3542 ^ v3595)
   t37 = (v3608 ^ v3599)
   t38 = (v3619 ^ v3617)
   t39 = (v3632 * v3617)
   t40 = (v3643 >> 0x3c)
   t41 = (v3652 >> 0x20)
   t42 = (v3654 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t43 = (v3661 ^ v3639)
   t44 = (v3668 * v3617)
   t45 = (v3675 ^ v3606)
   t46 = (v3697 ^ v3679)
   t47 = (v3699 | v3610)
   t48 = concat(0x0, ((v3718 == 1) ? 0x1 : 0x0))
   t49 = (v3724 ^ v3722)
   t50 = (v3726 * v3722)
   t51 = (v3737 >> 0x3c)
   t52 = (v3746 >> 0x20)
   t53 = (v3748 >> (zext<64>(extract<7:0>(v3739)) & 0x3f))
   t54 = (v3755 ^ v3733)
   t55 = (v3762 * v3722)
   t56 = (v3769 ^ v3606)
   t57 = concat(0x0, ((v3788 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3794)
   t59 = (v3180 * v3802)
   t60 = (v3833 + v3841)
   t61 = (v3892 & v3905)
   t62 = (v3905 >> 0x22)
   t63 = concat(extract<63:8>(v3606), 0x73)
   t64 = zext<?>(v4180)
   t65 = (v4193 >> 0x1d)
   t66 = zext<?>(v4229)
   t67 = zext<?>(v4237)
   t68 = (v4245 >> 0x1e)
   t69 = zext<?>(v4272)
   t70 = concat(0x0, (((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4315)
   t72 = zext<?>(v4326)
   t73 = zext<?>(v4350)
   t74 = (v4342 << 0x1e)
   t75 = (v4238 | v4358)
   t76 = (v3190 >> 0x3b)
   t77 = (v4395 >> 0x3c)
   t78 = concat(0x0, (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4435)
   t80 = concat(extract<63:8>(v4436), ((v4449 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, ((((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0) & ((v4449 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0) & ((v4449 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, extract<7:0>(v4418))
   t84 = concat(0x0, (extract<7:0>(v4418) + (((((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0) & ((v4449 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0))))
   t85 = (v4548 & v4365)
   t86 = zext<?>(v4558)
   t87 = (v4559 << 0x3c)
   t88 = (v4550 | v4561)
   t89 = (v4568 - v4590)
   t90 = (v4606 + v4598)
   t91 = (v4627 - v4637)
   t92 = (v4649 + v4641)
   t93 = (v4637 + v4590)
   t94 = (v4667 + v4659)
   t95 = (v5067 ^ v5065)
   t96 = (v5069 * v5065)
   t97 = (v5080 >> 0x3c)
   t98 = (v5089 >> 0x20)
   t99 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
  t100 = (v5098 ^ v5076)
  t101 = (v5114 ^ v5112)
  t102 = (v5116 * v5112)
  t103 = (v5127 >> 0x3c)
  t104 = (v5136 >> 0x20)
  t105 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
  t106 = (v5105 * v5065)
  t107 = (v5145 ^ v5123)
  t108 = (v5156 * v5112)
  t109 = (v5152 ^ v5163)
  t110 = (v5176 ^ v5174)
  t111 = (v5178 * v5174)
  t112 = (v5189 >> 0x3c)
  t113 = (v5198 >> 0x20)
  t114 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
  t115 = (v5214 ^ v5167)
  t116 = (v5207 ^ v5185)
  t117 = (v5223 * v5174)
  t118 = (v5230 ^ v5163)
  t119 = (v5241 ^ v5234)
  t120 = (v5243 | v5216)
  t121 = (v5259 ^ v5257)
  t122 = (v5261 * v5257)
  t123 = (v5272 >> 0x3c)
  t124 = (v5281 >> 0x20)
  t125 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t126 = (v5290 ^ v5268)
  t127 = (v5297 * v5257)
  t128 = (v5304 ^ v5163)
  t129 = (v5315 ^ v5308)
  t130 = (v5317 | v5250)
  t131 = concat(0x0, ((v5367 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5377)
  t133 = (v4112 ^ v5398)
  t134 = (v5400 * v5398)
  t135 = (v5411 >> 0x3c)
  t136 = (v5420 >> 0x20)
  t137 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t138 = (v5429 ^ v5407)
  t139 = (v5436 * v5398)
  t140 = (v5443 ^ v5163)
  t141 = (v5447 - v5454)
  t142 = (v5470 + v5462)
  t143 = (v5484 ^ v5480)
  t144 = (v5486 * v5480)
  t145 = (v5497 >> 0x3c)
  t146 = (v5506 >> 0x20)
  t147 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
  t148 = (v5515 ^ v5493)
  t149 = (v5531 ^ v5529)
  t150 = (v5535 * v5529)
  t151 = (v5546 >> 0x3c)
  t152 = (v5555 >> 0x20)
  t153 = (v5557 >> (zext<64>(extract<7:0>(v5548)) & 0x3f))
  t154 = (v5522 * v5480)
  t155 = (v5564 ^ v5542)
  t156 = (v5575 * v5529)
  t157 = (v5582 ^ v5571)
  t158 = (v5595 ^ v5593)
  t159 = (v5597 * v5593)
  t160 = (v5608 >> 0x3c)
  t161 = (v5617 >> 0x20)
  t162 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t163 = (v5633 ^ v5586)
  t164 = (v5626 ^ v5604)
  t165 = (v5642 * v5593)
  t166 = (v5649 ^ v5571)
  t167 = (v5660 ^ v5653)
  t168 = (v5662 | v5635)
  t169 = (v5678 ^ v5676)
  t170 = (v5680 * v5676)
  t171 = (v5691 >> 0x3c)
  t172 = (v5700 >> 0x20)
  t173 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
  t174 = (v5709 ^ v5687)
  t175 = (v5716 * v5676)
  t176 = (v5723 ^ v5571)
  t177 = (v5734 ^ v5727)
  t178 = (v5472 * v5385)
  t179 = (v5454 + v5743)
  t180 = -(v5773)
  t181 = (v5783 - v5771)
  t182 = (v5736 | v5669)
  t183 = concat(0x0, ((v5822 == 1) ? 0x1 : 0x0))
  t184 = (v5828 ^ v5826)
  t185 = (v5830 * v5826)
  t186 = (v5841 >> 0x3c)
  t187 = (v5850 >> 0x20)
  t188 = (v5852 >> (zext<64>(extract<7:0>(v5843)) & 0x3f))
  t189 = zext<?>(v5866)
  t190 = (v5859 ^ v5837)
  t191 = (v5874 * v5826)
  t192 = (v5881 ^ v5571)
  t193 = (v5903 - v5454)
  t194 = (v5905 - v5743)
  t195 = (v5913 - v5806)
  t196 = (v5931 ^ v5929)
  t197 = (v5933 * v5929)
  t198 = (v5944 >> 0x3c)
  t199 = (v5953 >> 0x20)
  t200 = (v5955 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
  t201 = (v5969 + v5921)
  t202 = (v5962 ^ v5940)
  t203 = (v5979 * v5929)
  t204 = (v5992 ^ v5990)
  t205 = (v5994 * v5990)
  t206 = (v6005 >> 0x3c)
  t207 = (v6014 >> 0x20)
  t208 = (v6016 >> (zext<64>(extract<7:0>(v6007)) & 0x3f))
  t209 = (v6023 ^ v6001)
  t210 = (v6030 * v5990)
  t211 = (v6037 ^ v5986)
  t212 = (v6050 ^ v6048)
  t213 = (v6054 * v6048)
  t214 = (v6065 >> 0x3c)
  t215 = (v6074 >> 0x20)
  t216 = (v6076 >> (zext<64>(extract<7:0>(v6067)) & 0x3f))
  t217 = (v6090 ^ v6041)
  t218 = (v6083 ^ v6061)
  t219 = (v6099 * v6048)
  t220 = (v6106 ^ v5986)
  t221 = (v6117 ^ v6110)
  t222 = (v6119 | v6092)
  t223 = (v6135 ^ v6133)
  t224 = (v6137 * v6133)
  t225 = (v6148 >> 0x3c)
  t226 = (v6157 >> 0x20)
  t227 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
  t228 = (v6166 ^ v6144)
  t229 = (v6173 * v6133)
  t230 = (v6180 ^ v5986)
  t231 = (v6191 ^ v6184)
  t232 = (v5971 * v5867)
  t233 = (v6193 | v6126)
  t234 = concat(0x0, ((v6216 == 0) ? 0x1 : 0x0))
  t235 = (v5806 + v6200)
  t236 = (v6222 - v6220)
  t237 = (v6232 + v6224)
  t238 = (v6244 ^ v6242)
  t239 = (v6246 * v6242)
  t240 = (v6257 >> 0x3c)
  t241 = (v6266 >> 0x20)
  t242 = (v6270 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
  t243 = (v6277 ^ v6268)
  t244 = (v6313 * v6242)
  t245 = (v6320 ^ v3606)
  t246 = (v5775 - v5806)
  t247 = (v6342 - v6200)
  t248 = (v6370 + v6324)
  t249 = (v6372 + v6362)
  t250 = (v5771 + v4047)
  t251 = (v6388 + v6220)
  t252 = (v6412 + v6404)
  t253 = (v6464 | v5345)
  t254 = (v6500 * v6466)
  t255 = (v6525 + v6521)
  t256 = (v6521 - v6537)
  t257 = (v6541 + v6560)
  t258 = (v6562 * v5867)
  t259 = (v5867 | v6535)
  t260 = (v6456 ^ v6575)
  t261 = (v6584 - v6577)
  t262 = (v6508 * v6586)
  t263 = (v6577 + v6594)
  t264 = (v6606 - v6598)
  t265 = (v6608 * v6568)
  t266 = (v6620 - v6598)
  t267 = (v6598 + v6616)
  t268 = (v6622 - v6616)
  t269 = (v6616 + v6594)
  t270 = (v6586 - v6646)
  t271 = (v6733 - v6731)
  t272 = (v6735 - v6724)
  t273 = (v6751 + v6743)
  t274 = concat(extract<63:8>(v6743), 0x0)
  t275 = concat(extract<63:8>(v6594), ((v5367 == 0) ? 0x1 : 0x0))
  t276 = concat(extract<63:8>(v6594), (((v5367 == 0) ? 0x1 : 0x0) & 0x84))
  t277 = zext<?>(v6786)
  t278 = (v6789 * v6791)
  t279 = (v6791 | v6568)
  t280 = zext<?>(v6805)
  t281 = (v6806 | v6568)
  t282 = (v6836 * v6753)
  t283 = (v6857 + v6843)
  t284 = -(v6886)
  t285 = (v6822 * v6888)
  t286 = (v6896 + v6886)
  t287 = (v6575 - v6919)
  t288 = (v6829 * v6921)
  t289 = (v6929 + v6919)
  t290 = (v6952 - v6954)
  t291 = (v6964 - v6954)
  t292 = (v6797 * v6956)
  t293 = (v6954 + v6974)
  t294 = (v6966 - v6974)
  t295 = (v6956 - v6974)
  t296 = (v7049 - v7047)
  t297 = (v7059 + v7051)
  t298 = (v7047 + v4047)
  t299 = (v7077 + v7069)
  t300 = (v7110 - v6564)
  t301 = (v7120 + v7112)
  t302 = (v7134 + v7142)
  t303 = (v6793 + v2807)
  t304 = (v7156 + v6537)
  t305 = (v7164 + v6564)
  t306 = (v7196 + v7188)
  t307 = (v7198 + v6426)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<31:0>(v3190)
  t393 = (v3192 & 0x7fffffff)
  t394 = -(v3233)
  t395 = extract<31:0>(v3243)
  t396 = (v3300 + extract<31:0>(v3290))
  t397 = (0x7fffffff & v3326)
  t398 = -(v3335)
  t399 = (extract<31:0>(v3243) + extract<31:0>(v3290))
  t400 = (v3385 & 0x7fffffff)
  t401 = ((((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)) | (((~(v3377) & ~(v3381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3359))
  t402 = zext<?>(v3475)
  t403 = extract<63:56>(v3550)
  t404 = extract<55:48>(v3550)
  t405 = extract<47:40>(v3550)
  t406 = extract<39:32>(v3550)
  t407 = extract<31:24>(v3550)
  t408 = extract<23:16>(v3550)
  t409 = extract<15:8>(v3550)
  t410 = extract<63:56>(v3606)
  t411 = extract<55:48>(v3606)
  t412 = extract<47:40>(v3606)
  t413 = extract<39:32>(v3606)
  t414 = extract<31:24>(v3606)
  t415 = extract<23:16>(v3606)
  t416 = extract<15:8>(v3606)
  t417 = (v3773 - v3780)
  t418 = (extract<31:0>(v3792) & extract<31:0>(v3720))
  t419 = extract<63:56>(v3795)
  t420 = extract<55:48>(v3795)
  t421 = extract<47:40>(v3795)
  t422 = extract<39:32>(v3795)
  t423 = extract<31:24>(v3794)
  t424 = extract<23:16>(v3794)
  t425 = extract<15:8>(v3794)
  t426 = extract<63:56>(v3905)
  t427 = extract<55:48>(v3905)
  t428 = extract<47:40>(v3905)
  t429 = extract<39:32>(v3905)
  t430 = extract<31:24>(v3905)
  t431 = extract<23:16>(v3905)
  t432 = extract<15:8>(v3905)
  t433 = extract<63:56>(v4060)
  t434 = extract<55:48>(v4060)
  t435 = extract<47:40>(v4060)
  t436 = extract<39:32>(v4060)
  t437 = extract<31:24>(v4060)
  t438 = extract<23:16>(v4060)
  t439 = extract<15:8>(v4060)
  t440 = extract<63:56>(v4073)
  t441 = extract<55:48>(v4073)
  t442 = extract<47:40>(v4073)
  t443 = extract<39:32>(v4073)
  t444 = extract<31:24>(v4073)
  t445 = extract<23:16>(v4073)
  t446 = extract<15:8>(v4073)
  t447 = extract<63:56>(v4099)
  t448 = extract<55:48>(v4099)
  t449 = extract<47:40>(v4099)
  t450 = extract<39:32>(v4099)
  t451 = extract<31:24>(v4099)
  t452 = extract<23:16>(v4099)
  t453 = extract<15:8>(v4099)
  t454 = extract<63:56>(v4114)
  t455 = extract<55:48>(v4114)
  t456 = extract<47:40>(v4114)
  t457 = extract<39:32>(v4114)
  t458 = extract<31:24>(v4114)
  t459 = extract<23:16>(v4114)
  t460 = extract<15:8>(v4114)
  t461 = extract<63:56>(v4127)
  t462 = extract<55:48>(v4127)
  t463 = extract<47:40>(v4127)
  t464 = extract<39:32>(v4127)
  t465 = extract<31:24>(v4127)
  t466 = extract<23:16>(v4127)
  t467 = extract<15:8>(v4127)
  t468 = (v4180 & 0x3fffffff)
  t469 = extract<31:0>(v4247)
  t470 = -(v4229)
  t471 = (v4272 + extract<31:0>(v4296))
  t472 = (v4315 & 0x3fffffff)
  t473 = (0x3fffffff & v4315)
  t474 = -(v4326)
  t475 = (extract<31:0>(v4247) + extract<31:0>(v4296))
  t476 = (v4435 & 0x3fffffff)
  t477 = (extract<7:0>(v4418) + (((((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0) & ((v4449 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0)))
  t478 = zext<?>(v4557)
  t479 = extract<63:56>(v4568)
  t480 = extract<55:48>(v4568)
  t481 = extract<47:40>(v4568)
  t482 = extract<39:32>(v4568)
  t483 = extract<31:24>(v4568)
  t484 = extract<23:16>(v4568)
  t485 = extract<15:8>(v4568)
  t486 = extract<63:56>(v4681)
  t487 = extract<55:48>(v4681)
  t488 = extract<47:40>(v4681)
  t489 = extract<39:32>(v4681)
  t490 = extract<31:24>(v4681)
  t491 = extract<23:16>(v4681)
  t492 = extract<15:8>(v4681)
  t493 = (extract<31:0>(v5371) & 0x1)
  t494 = extract<63:56>(v5378)
  t495 = extract<55:48>(v5378)
  t496 = extract<47:40>(v5378)
  t497 = extract<39:32>(v5378)
  t498 = extract<31:24>(v5377)
  t499 = extract<23:16>(v5377)
  t500 = extract<15:8>(v5377)
  t501 = (extract<31:0>(v5824) & 0x1)
  t502 = extract<63:56>(v5885)
  t503 = extract<55:48>(v5885)
  t504 = extract<47:40>(v5885)
  t505 = extract<39:32>(v5885)
  t506 = extract<31:24>(v5885)
  t507 = extract<23:16>(v5885)
  t508 = extract<15:8>(v5885)
  t509 = extract<63:56>(v6324)
  t510 = extract<55:48>(v6324)
  t511 = extract<47:40>(v6324)
  t512 = extract<39:32>(v6324)
  t513 = extract<31:24>(v6324)
  t514 = extract<23:16>(v6324)
  t515 = extract<15:8>(v6324)
  t516 = extract<63:56>(v6426)
  t517 = extract<55:48>(v6426)
  t518 = extract<47:40>(v6426)
  t519 = extract<39:32>(v6426)
  t520 = extract<31:24>(v6426)
  t521 = extract<23:16>(v6426)
  t522 = extract<15:8>(v6426)
  t523 = extract<63:56>(v6466)
  t524 = extract<55:48>(v6466)
  t525 = extract<47:40>(v6466)
  t526 = extract<39:32>(v6466)
  t527 = extract<31:24>(v6466)
  t528 = extract<23:16>(v6466)
  t529 = extract<15:8>(v6466)
  t530 = extract<63:56>(v6541)
  t531 = extract<55:48>(v6541)
  t532 = extract<47:40>(v6541)
  t533 = extract<39:32>(v6541)
  t534 = extract<31:24>(v6541)
  t535 = extract<23:16>(v6541)
  t536 = extract<15:8>(v6541)
  t537 = extract<63:56>(v6698)
  t538 = extract<55:48>(v6698)
  t539 = extract<47:40>(v6698)
  t540 = extract<39:32>(v6698)
  t541 = extract<31:24>(v6698)
  t542 = extract<23:16>(v6698)
  t543 = extract<15:8>(v6698)
  t544 = extract<63:56>(v6688)
  t545 = extract<55:48>(v6688)
  t546 = extract<47:40>(v6688)
  t547 = extract<39:32>(v6688)
  t548 = extract<31:24>(v6688)
  t549 = extract<23:16>(v6688)
  t550 = extract<15:8>(v6688)
  t551 = extract<31:0>(v6779)
  t552 = (((v5367 == 0) ? 0x1 : 0x0) & 0x84)
  t553 = zext<?>(v6804)
  t554 = extract<63:56>(v6865)
  t555 = extract<55:48>(v6865)
  t556 = extract<47:40>(v6865)
  t557 = extract<39:32>(v6865)
  t558 = extract<31:24>(v6865)
  t559 = extract<23:16>(v6865)
  t560 = extract<15:8>(v6865)
  t561 = extract<63:56>(v6900)
  t562 = extract<55:48>(v6900)
  t563 = extract<47:40>(v6900)
  t564 = extract<39:32>(v6900)
  t565 = extract<31:24>(v6900)
  t566 = extract<23:16>(v6900)
  t567 = extract<15:8>(v6900)
  t568 = extract<63:56>(v6933)
  t569 = extract<55:48>(v6933)
  t570 = extract<47:40>(v6933)
  t571 = extract<39:32>(v6933)
  t572 = extract<31:24>(v6933)
  t573 = extract<23:16>(v6933)
  t574 = extract<15:8>(v6933)
  t575 = extract<63:56>(v7028)
  t576 = extract<55:48>(v7028)
  t577 = extract<47:40>(v7028)
  t578 = extract<39:32>(v7028)
  t579 = extract<31:24>(v7028)
  t580 = extract<23:16>(v7028)
  t581 = extract<15:8>(v7028)
  t582 = extract<63:56>(v7091)
  t583 = extract<55:48>(v7091)
  t584 = extract<47:40>(v7091)
  t585 = extract<39:32>(v7091)
  t586 = extract<31:24>(v7091)
  t587 = extract<23:16>(v7091)
  t588 = extract<15:8>(v7091)
  t589 = extract<7:0>(v7274)
  t590 = (0x2 * extract<7:0>(v7274))
  t591 = (0x3 * extract<7:0>(v7274))
  t592 = (0x4 * extract<7:0>(v7274))
  t593 = (0x5 * extract<7:0>(v7274))
  t594 = (0x6 * extract<7:0>(v7274))
  t595 = (0x7 * extract<7:0>(v7274))
  t596 = (0x8 * extract<7:0>(v7274))
  t597 = (0x9 * extract<7:0>(v7274))
  t598 = (0xa * extract<7:0>(v7274))
  t599 = (0xb * extract<7:0>(v7274))
  t600 = (0xc * extract<7:0>(v7274))
  t601 = (0xd * extract<7:0>(v7274))
  t602 = (0xe * extract<7:0>(v7274))
  t603 = (0xf * extract<7:0>(v7274))
  t604 = (0x10 * extract<7:0>(v7274))
  t605 = (0x11 * extract<7:0>(v7274))
  t606 = (0x12 * extract<7:0>(v7274))
  t607 = (0x13 * extract<7:0>(v7274))
  t608 = (0x14 * extract<7:0>(v7274))
  t609 = (0x15 * extract<7:0>(v7274))
  t610 = (0x16 * extract<7:0>(v7274))
  t611 = (0x17 * extract<7:0>(v7274))
  t612 = (0x18 * extract<7:0>(v7274))
  t613 = (0x19 * extract<7:0>(v7274))
  t614 = (0x1a * extract<7:0>(v7274))
  t615 = (0x1b * extract<7:0>(v7274))
  t616 = (0x1c * extract<7:0>(v7274))
  t617 = (0x1d * extract<7:0>(v7274))
  t618 = (0x1e * extract<7:0>(v7274))
  t619 = (0x1f * extract<7:0>(v7274))
  t620 = (0x20 * extract<7:0>(v7274))
  t621 = (0x21 * extract<7:0>(v7274))
  t622 = (0x22 * extract<7:0>(v7274))
  t623 = (0x23 * extract<7:0>(v7274))
  t624 = (0x24 * extract<7:0>(v7274))
  t625 = (0x25 * extract<7:0>(v7274))
  t626 = (0x26 * extract<7:0>(v7274))
  t627 = (0x27 * extract<7:0>(v7274))
  t628 = (0x28 * extract<7:0>(v7274))
  t629 = (0x29 * extract<7:0>(v7274))
  t630 = (0x2a * extract<7:0>(v7274))
  t631 = (0x2b * extract<7:0>(v7274))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141837bb4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a0345e: mov rbp, rsp
    rbp = v2783;

    // 0x142a03468: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a03470: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142a0347f: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x142a034b7: mov r9, rdx
    r9 = v2862;

    // 0x142a034c1: mov rcx, rax
    rcx = v2866;

    // 0x142a034d7: imul rdx, r9
    rdx = v2888;

    // 0x142a0351c: imul r11, r9
    r11 = v2997;

    // 0x142a03548: mov rsi, rdx
    rsi = v3056;

    // 0x142a03573: imul rax, rsi
    rax = v3109;

    // 0x142a035b4: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142a035bc: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x142a035c4: mov ecx, r14d
    rcx = t1;

    // 0x142a035c7: sub ecx, r15d
    rcx = t1;

    // 0x142a035dd: and ecx, r9d
    rcx = t2;

    // 0x142a035e0: mov r10, r14
    r10 = v3190;

    // 0x142a035e3: shr r10, 0x1f
    r10 = t3;

    // 0x142a035e7: mov rdi, r15
    rdi = v3188;

    // 0x142a035fd: seta bl
    rbx = t4;

    // 0x142a03603: mov r12d, r10d
    r12 = t5;

    // 0x142a03606: sub r12d, edi
    r12 = t5;

    // 0x142a0360e: add r12d, ebx
    r12 = t6;

    // 0x142a03611: and r9d, r12d
    r9 = t7;

    // 0x142a03614: shl r12, 0x1f
    r12 = t8;

    // 0x142a03618: or rcx, r12
    rcx = t9;

    // 0x142a0361b: mov r12, r14
    r12 = v3190;

    // 0x142a0361e: shr r12, 0x3e
    r12 = t10;

    // 0x142a03622: mov r13, r15
    r13 = v3188;

    // 0x142a0362c: seta r9b
    r9 = t11;

    // 0x142a03630: add r10d, ebx
    r10 = t12;

    // 0x142a0363a: sete r10b
    r10 = t13;

    // 0x142a0363e: and bl, r10b
    rbx = t14;

    // 0x142a03641: or bl, r9b
    rbx = t15;

    // 0x142a0364a: sete r9b
    r9 = t16;

    // 0x142a03657: add bl, r12b
    rbx = t17;

    // 0x142a0365a: sub bl, r8b
    rbx = t17;

    // 0x142a03667: and rdi, rcx
    rdi = t18;

    // 0x142a0366a: movzx ecx, bl
    rcx = t19;

    // 0x142a0366d: shl rcx, 0x3e
    rcx = t20;

    // 0x142a03671: or rdi, rcx
    rdi = t21;

    // 0x142a0367e: mov r9, rdi
    r9 = v3486;

    // 0x142a03681: mov r10, rdi
    r10 = v3486;

    // 0x142a03684: xor r9, r8
    r9 = t22;

    // 0x142a03687: imul r9, r8
    r9 = t23;

    // 0x142a0368b: mov rcx, r9
    rcx = v3506;

    // 0x142a0368e: shr rcx, 0x3c
    rcx = t24;

    // 0x142a03692: mov rdi, r9
    rdi = v3506;

    // 0x142a03695: shr rdi, 0x20
    rdi = t25;

    // 0x142a03699: shr rdi, cl
    rdi = t26;

    // 0x142a0369c: xor rdi, r9
    rdi = t27;

    // 0x142a0369f: imul rdi, r8
    rdi = t28;

    // 0x142a036ad: mov r9, r10
    r9 = v3497;

    // 0x142a036b0: mov r12, r10
    r12 = v3497;

    // 0x142a036b3: xor r9, r8
    r9 = t29;

    // 0x142a036b6: imul r9, r8
    r9 = t30;

    // 0x142a036ba: mov rcx, r9
    rcx = v3559;

    // 0x142a036bd: shr rcx, 0x3c
    rcx = t31;

    // 0x142a036c1: mov r10, r9
    r10 = v3559;

    // 0x142a036c4: shr r10, 0x20
    r10 = t32;

    // 0x142a036c8: shr r10, cl
    r10 = t33;

    // 0x142a036cb: xor r10, r9
    r10 = t34;

    // 0x142a036ce: imul r10, r8
    r10 = t35;

    // 0x142a036d2: xor rdi, r10
    rdi = t36;

    // 0x142a036d5: mov rbx, r10
    rbx = v3595;

    // 0x142a036e2: xor r8, rdi
    r8 = t37;

    // 0x142a036ef: mov r9, r12
    r9 = v3550;

    // 0x142a036f9: xor r9, rdi
    r9 = t38;

    // 0x142a036fc: imul r9, rdi
    r9 = t39;

    // 0x142a03700: mov rcx, r9
    rcx = v3639;

    // 0x142a03703: shr rcx, 0x3c
    rcx = t40;

    // 0x142a03707: mov r10, r9
    r10 = v3639;

    // 0x142a0370a: shr r10, 0x20
    r10 = t41;

    // 0x142a0370e: shr r10, cl
    r10 = t42;

    // 0x142a03711: xor r10, r9
    r10 = t43;

    // 0x142a03714: imul r10, rdi
    r10 = t44;

    // 0x142a03718: xor r10, rbx
    r10 = t45;

    // 0x142a03729: xor rcx, r10
    rcx = t46;

    // 0x142a0372e: or rcx, r8
    rcx = t47;

    // 0x142a03731: sete dil
    rdi = t48;

    // 0x142a0373f: mov r9, r12
    r9 = v3550;

    // 0x142a03742: xor r9, r8
    r9 = t49;

    // 0x142a03745: imul r9, r8
    r9 = t50;

    // 0x142a03749: mov rcx, r9
    rcx = v3733;

    // 0x142a0374c: shr rcx, 0x3c
    rcx = t51;

    // 0x142a03750: mov r10, r9
    r10 = v3733;

    // 0x142a03753: shr r10, 0x20
    r10 = t52;

    // 0x142a03757: shr r10, cl
    r10 = t53;

    // 0x142a0375a: xor r10, r9
    r10 = t54;

    // 0x142a0375d: imul r10, r8
    r10 = t55;

    // 0x142a03761: xor r10, rbx
    r10 = t56;

    // 0x142a03776: sete cl
    rcx = t57;

    // 0x142a03779: and ecx, edi
    rcx = t58;

    // 0x142a0377b: mov rdi, rcx
    rdi = v3795;

    // 0x142a03795: imul rsi, rdi
    rsi = t59;

    // 0x142a03799: add rcx, rsi
    rcx = t60;

    // 0x142a037ab: add r11, rcx
    r11 = v3861;

    // 0x142a037bc: mov rcx, r15
    rcx = v3188;

    // 0x142a037c2: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x142a037c6: mov rdi, qword ptr [r8 + 0xf8]
    rdi = v2053;

    // 0x142a037cd: and rax, rdi
    rax = t61;

    // 0x142a037d3: mov rsi, rax
    rsi = v3914;

    // 0x142a037d6: mov rcx, rdx
    rcx = v3915;

    // 0x142a037eb: mov rdx, r15
    rdx = v3188;

    // 0x142a03800: mov rax, rdi
    rax = v3905;

    // 0x142a03806: mov r10, rax
    r10 = v3976;

    // 0x142a03809: mov r9, rdx
    r9 = v3977;

    // 0x142a0380c: shr rdi, 0x22
    rdi = t62;

    // 0x142a03810: mov rax, rdi
    rax = v3985;

    // 0x142a03816: mov r13, rax
    r13 = v3994;

    // 0x142a03819: add r13, r10
    r13 = v3981;

    // 0x142a03828: add r13, rsi
    r13 = v3919;

    // 0x142a0382e: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x142a03835: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x142a03840: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x142a03853: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x142a0385b: mov r12, qword ptr [r8 + 0x88]
    r12 = v2058;

    // 0x142a03862: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x142a03870: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x142a0387e: mov rcx, qword ptr [r8 + 0x198]
    rcx = v2729;

    // 0x142a03896: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2919;

    // 0x142a0389a: mov bl, byte ptr [rbp - 0x30]
    rbx = t63;

    // 0x142a038a8: lea r10d, [r14 + r13]
    r10 = t64;

    // 0x142a038ac: mov eax, r10d
    rax = t64;

    // 0x142a038af: sub r10d, ecx
    r10 = t64;

    // 0x142a038b2: mov rsi, r14
    rsi = v3190;

    // 0x142a038b5: shr rsi, 0x1d
    rsi = t65;

    // 0x142a038b9: mov rcx, r13
    rcx = v4031;

    // 0x142a038ce: and eax, r15d
    rax = t66;

    // 0x142a038d1: and r10d, r15d
    r10 = t67;

    // 0x142a038d4: mov rsi, r14
    rsi = v3190;

    // 0x142a038d7: shr rsi, 0x1e
    rsi = t68;

    // 0x142a038db: mov r8, r13
    r8 = v4031;

    // 0x142a038e8: add r8d, esi
    r8 = t69;

    // 0x142a038f0: seta r9b
    r9 = t70;

    // 0x142a038fe: add r8d, r9d
    r8 = t71;

    // 0x142a03901: mov edi, r8d
    rdi = t71;

    // 0x142a03904: and edi, r15d
    rdi = t72;

    // 0x142a03907: sub r8d, ecx
    r8 = t71;

    // 0x142a0390a: sub r8d, r11d
    r8 = t71;

    // 0x142a0390d: and r15d, r8d
    r15 = t73;

    // 0x142a03910: shl r8, 0x1e
    r8 = t74;

    // 0x142a03914: or r10, r8
    r10 = t75;

    // 0x142a0391a: mov rax, r13
    rax = v4031;

    // 0x142a03923: mov rdx, r14
    rdx = v3190;

    // 0x142a03926: shr r14, 0x3b
    r14 = t76;

    // 0x142a03931: shr rdx, 0x3c
    rdx = t77;

    // 0x142a03937: seta bl
    rbx = t78;

    // 0x142a0393a: add esi, r9d
    rsi = t79;

    // 0x142a03943: sete sil
    rsi = t80;

    // 0x142a03947: and r9b, sil
    r9 = t81;

    // 0x142a0394a: or r9b, bl
    r9 = t82;

    // 0x142a0396a: add al, dl
    rax = t83;

    // 0x142a0396c: add al, r9b
    rax = t84;

    // 0x142a0396f: sub al, r11b
    rax = t84;

    // 0x142a0397c: and rcx, r10
    rcx = t85;

    // 0x142a0397f: movzx eax, al
    rax = t86;

    // 0x142a03982: shl rax, 0x3c
    rax = t87;

    // 0x142a03986: or rcx, rax
    rcx = t88;

    // 0x142a0398d: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x142a03994: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3925;

    // 0x142a0399b: sub rcx, rax
    rcx = t89;

    // 0x142a039a8: add rdx, rcx
    rdx = t90;

    // 0x142a039b5: mov r13, qword ptr [rbp - 0x68]
    r13 = v2820;

    // 0x142a039bf: mov r14, qword ptr [rbp - 0x38]
    r14 = v3056;

    // 0x142a039c3: imul rdx, r14
    rdx = v4608;

    // 0x142a039c7: sub rcx, rdx
    rcx = t91;

    // 0x142a039d4: add rsi, rcx
    rsi = t92;

    // 0x142a039d7: add rdx, rax
    rdx = t93;

    // 0x142a039e4: add rax, rdx
    rax = t94;

    // 0x142a039ec: add rax, rsi
    rax = v4669;

    // 0x142a039f9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4086;

    // 0x142a039fd: mov r8, rdx
    r8 = v4691;

    // 0x142a03a07: mov rcx, r8
    rcx = v4702;

    // 0x142a03a0e: mov rdi, r8
    rdi = v4702;

    // 0x142a03a22: mov r10, rdx
    r10 = v4691;

    // 0x142a03a25: mov r11, rdx
    r11 = v4691;

    // 0x142a03a2f: mov rcx, r10
    rcx = v4744;

    // 0x142a03a36: mov rdx, r10
    rdx = v4744;

    // 0x142a03a68: mov r8, r11
    r8 = v4735;

    // 0x142a03a72: mov rcx, r8
    rcx = v4823;

    // 0x142a03a79: mov r9, r8
    r9 = v4823;

    // 0x142a03aa4: mov r9, r11
    r9 = v4735;

    // 0x142a03aae: mov rcx, r9
    rcx = v4890;

    // 0x142a03ab5: mov r10, r9
    r10 = v4890;

    // 0x142a03ae9: mov r9, r11
    r9 = v4735;

    // 0x142a03af3: mov rcx, r9
    rcx = v4973;

    // 0x142a03afa: mov r10, r9
    r10 = v4973;

    // 0x142a03b0e: mov r11, qword ptr [rbp - 0x40]
    r11 = v3873;

    // 0x142a03b42: mov rdx, r12
    rdx = v4112;

    // 0x142a03b45: xor rdx, rdi
    rdx = t95;

    // 0x142a03b48: imul rdx, rdi
    rdx = t96;

    // 0x142a03b4c: mov rcx, rdx
    rcx = v5076;

    // 0x142a03b4f: shr rcx, 0x3c
    rcx = t97;

    // 0x142a03b53: mov rsi, rdx
    rsi = v5076;

    // 0x142a03b56: shr rsi, 0x20
    rsi = t98;

    // 0x142a03b5a: shr rsi, cl
    rsi = t99;

    // 0x142a03b5d: xor rsi, rdx
    rsi = t100;

    // 0x142a03b6a: mov r9, r12
    r9 = v4112;

    // 0x142a03b6d: xor r9, r8
    r9 = t101;

    // 0x142a03b70: imul r9, r8
    r9 = t102;

    // 0x142a03b74: mov rcx, r9
    rcx = v5123;

    // 0x142a03b77: shr rcx, 0x3c
    rcx = t103;

    // 0x142a03b7b: mov rdx, r9
    rdx = v5123;

    // 0x142a03b7e: shr rdx, 0x20
    rdx = t104;

    // 0x142a03b82: shr rdx, cl
    rdx = t105;

    // 0x142a03b85: imul rsi, rdi
    rsi = t106;

    // 0x142a03b89: xor rdx, r9
    rdx = t107;

    // 0x142a03b8c: imul rdx, r8
    rdx = t108;

    // 0x142a03b90: xor rsi, rdx
    rsi = t109;

    // 0x142a03b9d: mov r8, r12
    r8 = v4112;

    // 0x142a03ba0: xor r8, rdi
    r8 = t110;

    // 0x142a03ba3: imul r8, rdi
    r8 = t111;

    // 0x142a03ba7: mov rcx, r8
    rcx = v5185;

    // 0x142a03baa: shr rcx, 0x3c
    rcx = t112;

    // 0x142a03bae: mov r9, r8
    r9 = v5185;

    // 0x142a03bb1: shr r9, 0x20
    r9 = t113;

    // 0x142a03bb5: shr r9, cl
    r9 = t114;

    // 0x142a03bc2: xor rcx, rsi
    rcx = t115;

    // 0x142a03bc5: xor r9, r8
    r9 = t116;

    // 0x142a03bc8: imul r9, rdi
    r9 = t117;

    // 0x142a03bcc: xor r9, rdx
    r9 = t118;

    // 0x142a03bd9: xor rsi, r9
    rsi = t119;

    // 0x142a03bdc: or rsi, rcx
    rsi = t120;

    // 0x142a03be9: mov r8, r12
    r8 = v4112;

    // 0x142a03bec: xor r8, rdi
    r8 = t121;

    // 0x142a03bef: imul r8, rdi
    r8 = t122;

    // 0x142a03bf3: mov rcx, r8
    rcx = v5268;

    // 0x142a03bf6: shr rcx, 0x3c
    rcx = t123;

    // 0x142a03bfa: mov r9, r8
    r9 = v5268;

    // 0x142a03bfd: shr r9, 0x20
    r9 = t124;

    // 0x142a03c01: shr r9, cl
    r9 = t125;

    // 0x142a03c04: xor r9, r8
    r9 = t126;

    // 0x142a03c07: imul r9, rdi
    r9 = t127;

    // 0x142a03c0b: xor r9, rdx
    r9 = t128;

    // 0x142a03c18: xor rcx, r9
    rcx = t129;

    // 0x142a03c1b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2864;

    // 0x142a03c2e: sub r11, rax
    r11 = v5335;

    // 0x142a03c39: imul r11, r8
    r11 = v5337;

    // 0x142a03c3d: or rcx, rsi
    rcx = t130;

    // 0x142a03c45: sete cl
    rcx = t131;

    // 0x142a03c4c: and ecx, edi
    rcx = t132;

    // 0x142a03c4e: mov r10, rcx
    r10 = v5378;

    // 0x142a03c5f: xor r12, rsi
    r12 = t133;

    // 0x142a03c62: imul r12, rsi
    r12 = t134;

    // 0x142a03c66: mov rcx, r12
    rcx = v5407;

    // 0x142a03c69: shr rcx, 0x3c
    rcx = t135;

    // 0x142a03c6d: mov rdi, r12
    rdi = v5407;

    // 0x142a03c70: shr rdi, 0x20
    rdi = t136;

    // 0x142a03c74: shr rdi, cl
    rdi = t137;

    // 0x142a03c77: xor rdi, r12
    rdi = t138;

    // 0x142a03c7a: imul rdi, rsi
    rdi = t139;

    // 0x142a03c7e: xor rdi, rdx
    rdi = t140;

    // 0x142a03c81: add r11, rax
    r11 = v5358;

    // 0x142a03c84: sub rdi, r11
    rdi = t141;

    // 0x142a03c91: add rbx, rdi
    rbx = t142;

    // 0x142a03c9e: mov r8, qword ptr [rbp - 0x60]
    r8 = v4099;

    // 0x142a03ca2: mov rsi, r8
    rsi = v5482;

    // 0x142a03ca5: xor rsi, rdx
    rsi = t143;

    // 0x142a03ca8: imul rsi, rdx
    rsi = t144;

    // 0x142a03cac: mov rcx, rsi
    rcx = v5493;

    // 0x142a03caf: shr rcx, 0x3c
    rcx = t145;

    // 0x142a03cb3: mov rax, rsi
    rax = v5493;

    // 0x142a03cb6: shr rax, 0x20
    rax = t146;

    // 0x142a03cba: shr rax, cl
    rax = t147;

    // 0x142a03cbd: xor rax, rsi
    rax = t148;

    // 0x142a03cca: mov r9, r8
    r9 = v5482;

    // 0x142a03ccd: mov r12, r8
    r12 = v5482;

    // 0x142a03cd0: xor r9, rdi
    r9 = t149;

    // 0x142a03cd3: imul r9, rdi
    r9 = t150;

    // 0x142a03cd7: mov rcx, r9
    rcx = v5542;

    // 0x142a03cda: shr rcx, 0x3c
    rcx = t151;

    // 0x142a03cde: mov rsi, r9
    rsi = v5542;

    // 0x142a03ce1: shr rsi, 0x20
    rsi = t152;

    // 0x142a03ce5: shr rsi, cl
    rsi = t153;

    // 0x142a03ce8: imul rax, rdx
    rax = t154;

    // 0x142a03cec: xor rsi, r9
    rsi = t155;

    // 0x142a03cef: imul rsi, rdi
    rsi = t156;

    // 0x142a03cf3: xor rsi, rax
    rsi = t157;

    // 0x142a03d00: mov rdi, r8
    rdi = v5482;

    // 0x142a03d03: xor rdi, rdx
    rdi = t158;

    // 0x142a03d06: imul rdi, rdx
    rdi = t159;

    // 0x142a03d0a: mov rcx, rdi
    rcx = v5604;

    // 0x142a03d0d: shr rcx, 0x3c
    rcx = t160;

    // 0x142a03d11: mov r9, rdi
    r9 = v5604;

    // 0x142a03d14: shr r9, 0x20
    r9 = t161;

    // 0x142a03d18: shr r9, cl
    r9 = t162;

    // 0x142a03d25: xor rcx, rsi
    rcx = t163;

    // 0x142a03d28: xor r9, rdi
    r9 = t164;

    // 0x142a03d2b: imul r9, rdx
    r9 = t165;

    // 0x142a03d2f: xor r9, rax
    r9 = t166;

    // 0x142a03d3c: xor rdi, r9
    rdi = t167;

    // 0x142a03d3f: or rdi, rcx
    rdi = t168;

    // 0x142a03d4c: mov rsi, r8
    rsi = v5482;

    // 0x142a03d4f: xor rsi, rdx
    rsi = t169;

    // 0x142a03d52: imul rsi, rdx
    rsi = t170;

    // 0x142a03d56: mov rcx, rsi
    rcx = v5687;

    // 0x142a03d59: shr rcx, 0x3c
    rcx = t171;

    // 0x142a03d5d: mov r9, rsi
    r9 = v5687;

    // 0x142a03d60: shr r9, 0x20
    r9 = t172;

    // 0x142a03d64: shr r9, cl
    r9 = t173;

    // 0x142a03d67: xor r9, rsi
    r9 = t174;

    // 0x142a03d6a: imul r9, rdx
    r9 = t175;

    // 0x142a03d6e: xor r9, rax
    r9 = t176;

    // 0x142a03d7b: xor rcx, r9
    rcx = t177;

    // 0x142a03d7e: imul rbx, r10
    rbx = t178;

    // 0x142a03d8b: mov r8, r14
    r8 = v4635;

    // 0x142a03d94: lea rdx, [r11 + rbx]
    rdx = t179;

    // 0x142a03d98: mov r15, rdx
    r15 = v5771;

    // 0x142a03d9b: neg r15
    r15 = t180;

    // 0x142a03da8: sub rsi, rdx
    rsi = t181;

    // 0x142a03db3: imul rsi, r9
    rsi = v5785;

    // 0x142a03dba: or rcx, rdi
    rcx = t182;

    // 0x142a03dbd: sete r9b
    r9 = t183;

    // 0x142a03dcb: mov r14, r12
    r14 = v5533;

    // 0x142a03dce: xor r14, r10
    r14 = t184;

    // 0x142a03dd1: imul r14, r10
    r14 = t185;

    // 0x142a03dd5: mov rcx, r14
    rcx = v5837;

    // 0x142a03dd8: shr rcx, 0x3c
    rcx = t186;

    // 0x142a03ddc: mov rdi, r14
    rdi = v5837;

    // 0x142a03ddf: shr rdi, 0x20
    rdi = t187;

    // 0x142a03de3: shr rdi, cl
    rdi = t188;

    // 0x142a03de6: and r9d, r8d
    r9 = t189;

    // 0x142a03de9: xor rdi, r14
    rdi = t190;

    // 0x142a03dec: imul rdi, r10
    rdi = t191;

    // 0x142a03df0: xor rdi, rax
    rdi = t192;

    // 0x142a03df7: mov r10, rdi
    r10 = v5885;

    // 0x142a03dfa: sub r10, r11
    r10 = t193;

    // 0x142a03dfd: sub r10, rbx
    r10 = t194;

    // 0x142a03e00: sub r10, rsi
    r10 = t195;

    // 0x142a03e0d: mov r14, r12
    r14 = v5533;

    // 0x142a03e10: xor r14, rbx
    r14 = t196;

    // 0x142a03e13: imul r14, rbx
    r14 = t197;

    // 0x142a03e17: mov rcx, r14
    rcx = v5940;

    // 0x142a03e1a: shr rcx, 0x3c
    rcx = t198;

    // 0x142a03e1e: mov r11, r14
    r11 = v5940;

    // 0x142a03e21: shr r11, 0x20
    r11 = t199;

    // 0x142a03e25: shr r11, cl
    r11 = t200;

    // 0x142a03e32: add rax, r10
    rax = t201;

    // 0x142a03e35: xor r11, r14
    r11 = t202;

    // 0x142a03e38: imul r11, rbx
    r11 = t203;

    // 0x142a03e46: mov rbx, r12
    rbx = v5533;

    // 0x142a03e49: xor rbx, r10
    rbx = t204;

    // 0x142a03e4c: imul rbx, r10
    rbx = t205;

    // 0x142a03e50: mov rcx, rbx
    rcx = v6001;

    // 0x142a03e53: shr rcx, 0x3c
    rcx = t206;

    // 0x142a03e57: mov r14, rbx
    r14 = v6001;

    // 0x142a03e5a: shr r14, 0x20
    r14 = t207;

    // 0x142a03e5e: shr r14, cl
    r14 = t208;

    // 0x142a03e61: xor r14, rbx
    r14 = t209;

    // 0x142a03e64: imul r14, r10
    r14 = t210;

    // 0x142a03e68: xor r14, r11
    r14 = t211;

    // 0x142a03e75: mov rbx, r12
    rbx = v5533;

    // 0x142a03e78: mov rdi, r12
    rdi = v5533;

    // 0x142a03e7b: xor rbx, r10
    rbx = t212;

    // 0x142a03e7e: imul rbx, r10
    rbx = t213;

    // 0x142a03e82: mov rcx, rbx
    rcx = v6061;

    // 0x142a03e85: shr rcx, 0x3c
    rcx = t214;

    // 0x142a03e89: mov r12, rbx
    r12 = v6061;

    // 0x142a03e8c: shr r12, 0x20
    r12 = t215;

    // 0x142a03e90: shr r12, cl
    r12 = t216;

    // 0x142a03e9d: xor rcx, r14
    rcx = t217;

    // 0x142a03ea0: xor r12, rbx
    r12 = t218;

    // 0x142a03ea3: imul r12, r10
    r12 = t219;

    // 0x142a03ea7: xor r12, r11
    r12 = t220;

    // 0x142a03eb4: xor r10, r12
    r10 = t221;

    // 0x142a03eb7: or r10, rcx
    r10 = t222;

    // 0x142a03ec4: mov r14, rdi
    r14 = v6052;

    // 0x142a03ec7: xor r14, rbx
    r14 = t223;

    // 0x142a03eca: imul r14, rbx
    r14 = t224;

    // 0x142a03ece: mov rcx, r14
    rcx = v6144;

    // 0x142a03ed1: shr rcx, 0x3c
    rcx = t225;

    // 0x142a03ed5: mov r12, r14
    r12 = v6144;

    // 0x142a03ed8: shr r12, 0x20
    r12 = t226;

    // 0x142a03edc: shr r12, cl
    r12 = t227;

    // 0x142a03edf: xor r12, r14
    r12 = t228;

    // 0x142a03ee2: imul r12, rbx
    r12 = t229;

    // 0x142a03ee6: xor r12, r11
    r12 = t230;

    // 0x142a03ef3: xor rcx, r12
    rcx = t231;

    // 0x142a03ef6: imul rax, r9
    rax = t232;

    // 0x142a03efd: or rcx, r10
    rcx = t233;

    // 0x142a03f00: setne r11b
    r11 = t234;

    // 0x142a03f04: lea r10, [rsi + rax]
    r10 = t235;

    // 0x142a03f08: mov rcx, r15
    rcx = v5775;

    // 0x142a03f0b: sub rcx, r10
    rcx = t236;

    // 0x142a03f18: add r14, rcx
    r14 = t237;

    // 0x142a03f25: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3550;

    // 0x142a03f2c: xor rdi, r12
    rdi = t238;

    // 0x142a03f2f: imul rdi, r12
    rdi = t239;

    // 0x142a03f33: mov rcx, rdi
    rcx = v6253;

    // 0x142a03f36: shr rcx, 0x3c
    rcx = t240;

    // 0x142a03f3a: mov rbx, rdi
    rbx = v6253;

    // 0x142a03f3d: mov r8, rdi
    r8 = v6253;

    // 0x142a03f40: shr rbx, 0x20
    rbx = t241;

    // 0x142a03f44: shr rbx, cl
    rbx = t242;

    // 0x142a03f47: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3138;

    // 0x142a03f4e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3795;

    // 0x142a03f58: xor rbx, r8
    rbx = t243;

    // 0x142a03f5b: imul rbx, r12
    rbx = t244;

    // 0x142a03f5f: xor rbx, qword ptr [rbp - 0x48]
    rbx = t245;

    // 0x142a03f67: sub r15, rsi
    r15 = t246;

    // 0x142a03f6a: sub r15, rax
    r15 = t247;

    // 0x142a03f71: sub r15, r14
    r15 = v6350;

    // 0x142a03f7e: add rax, rbx
    rax = t248;

    // 0x142a03f81: add rax, r15
    rax = t249;

    // 0x142a03f84: add rdx, qword ptr [rbp - 0x80]
    rdx = t250;

    // 0x142a03f88: add rdx, r10
    rdx = t251;

    // 0x142a03f8b: add rdx, r14
    rdx = v6396;

    // 0x142a03f98: add rsi, rdx
    rsi = t252;

    // 0x142a03f9f: add rsi, rax
    rsi = v6414;

    // 0x142a03fc0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5378;

    // 0x142a03fc4: or rsi, qword ptr [rbp - 0x30]
    rsi = t253;

    // 0x142a03fd3: or rdi, qword ptr [rbp - 0x58]
    rdi = v3026;

    // 0x142a03fd7: or rdi, r9
    rdi = v5867;

    // 0x142a03feb: mov r10, rsi
    r10 = v6466;

    // 0x142a03ff2: imul rcx, rsi
    rcx = t254;

    // 0x142a04000: add rbx, rcx
    rbx = t255;

    // 0x142a04003: mov r8, qword ptr [rbp - 0x28]
    r8 = v5793;

    // 0x142a04007: imul rbx, r8
    rbx = v6527;

    // 0x142a0400b: sub rcx, rbx
    rcx = t256;

    // 0x142a0401c: lea r15, [rcx + rdx]
    r15 = t257;

    // 0x142a04020: imul r15, r9
    r15 = t258;

    // 0x142a04024: or r9, r8
    r9 = t259;

    // 0x142a04027: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4114;

    // 0x142a0402e: xor rax, r8
    rax = t260;

    // 0x142a04031: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4060;

    // 0x142a04038: sub rcx, rax
    rcx = t261;

    // 0x142a0403b: imul r10, rcx
    r10 = t262;

    // 0x142a0403f: add rax, r10
    rax = t263;

    // 0x142a04042: mov r12, qword ptr [rbp - 0x60]
    r12 = v4099;

    // 0x142a04046: sub r12, rax
    r12 = t264;

    // 0x142a04049: imul r12, r9
    r12 = t265;

    // 0x142a0404d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4086;

    // 0x142a04051: sub rsi, rax
    rsi = t266;

    // 0x142a04054: add rax, r12
    rax = t267;

    // 0x142a04057: sub rsi, r12
    rsi = t268;

    // 0x142a0405a: add r12, r10
    r12 = t269;

    // 0x142a0405d: sub rcx, r12
    rcx = t270;

    // 0x142a04064: add rax, rsi
    rax = v6630;

    // 0x142a04067: sub rcx, rsi
    rcx = v6654;

    // 0x142a0406a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6295;

    // 0x142a04072: add rcx, rax
    rcx = v6666;

    // 0x142a04075: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x142a04079: mov rax, qword ptr [rbp - 0x10]
    rax = v6426;

    // 0x142a04091: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2805;

    // 0x142a04098: mov rax, qword ptr [rbp - 0xb0]
    rax = v4073;

    // 0x142a0409f: sub rax, rcx
    rax = t271;

    // 0x142a040a2: sub rax, r12
    rax = t272;

    // 0x142a040af: add r13, rax
    r13 = t273;

    // 0x142a040b2: mov al, byte ptr [rbp - 2]
    rax = t274;

    // 0x142a040b8: mov r10b, byte ptr [rbp - 0x40]
    r10 = t275;

    // 0x142a040bc: or r10b, al
    r10 = t275;

    // 0x142a040bf: and r10b, r14b
    r10 = t276;

    // 0x142a040c2: mov r14d, r10d
    r14 = t277;

    // 0x142a040cf: mov r10, qword ptr [rbp - 0x18]
    r10 = v6466;

    // 0x142a040d3: imul rax, r10
    rax = t278;

    // 0x142a040d7: or r10, r9
    r10 = t279;

    // 0x142a040da: movzx r14d, r14b
    r14 = t280;

    // 0x142a040de: or r14, r9
    r14 = t281;

    // 0x142a040e1: or rdx, r11
    rdx = v6286;

    // 0x142a040e4: or rdi, rdx
    rdi = v6491;

    // 0x142a040e7: or r14, rdx
    r14 = v6808;

    // 0x142a040ea: or rdx, r10
    rdx = v6797;

    // 0x142a040ed: imul rdx, r13
    rdx = t282;

    // 0x142a04101: add r13, rdx
    r13 = t283;

    // 0x142a04108: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3188;

    // 0x142a0410f: mov r9, qword ptr [rbp - 0x50]
    r9 = v4568;

    // 0x142a04113: sub rcx, r9
    rcx = t284;

    // 0x142a04116: imul rdi, rcx
    rdi = t285;

    // 0x142a0411a: add rdi, r9
    rdi = t286;

    // 0x142a04124: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4140;

    // 0x142a0412b: sub r8, rdx
    r8 = t287;

    // 0x142a0412e: imul r14, r8
    r14 = t288;

    // 0x142a04132: add r14, rdx
    r14 = t289;

    // 0x142a0413c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4127;

    // 0x142a04143: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4099;

    // 0x142a04147: sub r9, rdx
    r9 = t290;

    // 0x142a0414a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3905;

    // 0x142a04151: sub rcx, rdx
    rcx = t291;

    // 0x142a04154: imul r10, r9
    r10 = t292;

    // 0x142a04158: add rdx, r10
    rdx = t293;

    // 0x142a0415b: sub rcx, r10
    rcx = t294;

    // 0x142a0415e: sub r9, r10
    r9 = t295;

    // 0x142a04165: add rdx, rcx
    rdx = v6978;

    // 0x142a04168: sub r9, rcx
    r9 = v6994;

    // 0x142a0416b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6295;

    // 0x142a04173: add r9, rdx
    r9 = v7006;

    // 0x142a0417d: mov r8, qword ptr [rbp - 0x38]
    r8 = v5885;

    // 0x142a04181: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6324;

    // 0x142a04185: sub rdi, r8
    rdi = t296;

    // 0x142a04192: add rdx, rdi
    rdx = t297;

    // 0x142a04195: add r8, qword ptr [rbp - 0x80]
    r8 = t298;

    // 0x142a041a3: add r9, r8
    r9 = t299;

    // 0x142a041aa: add r9, rdx
    r9 = v7079;

    // 0x142a041b4: mov r8, qword ptr [rbp - 0x58]
    r8 = v6541;

    // 0x142a041b8: sub r8, r15
    r8 = t300;

    // 0x142a041c5: add rdx, r8
    rdx = t301;

    // 0x142a041cc: sub r8, rdx
    r8 = v7112;

    // 0x142a041d9: add r8, rdi
    r8 = t302;

    // 0x142a041e0: add rax, qword ptr [rbp - 0x90]
    rax = t303;

    // 0x142a041e7: add rax, rbx
    rax = t304;

    // 0x142a041ea: add rax, r15
    rax = t305;

    // 0x142a041ed: add rax, rdx
    rax = v7172;

    // 0x142a041f0: add rax, r8
    rax = v7180;

    // 0x142a041fd: add rdx, rax
    rdx = t306;

    // 0x142a04200: add rdx, qword ptr [rbp - 0x10]
    rdx = t307;

    // 0x142a04204: mov r12, rsi
    r12 = v6696;

    // 0x142a0420e: pop rbp
    rbp = v2057;

    // 0x1404518c7: mov rsp, r12
    rsp = v7214;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6688;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6865;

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
    rsi = v2058;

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
    rax = v6900;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6933;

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
    rdx = v7028;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404518d7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14049642c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141837bc5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141837bd3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141837be8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xdd;
    *(uint8_t*)0x7fff001fefe6 = 0xb;
    *(uint8_t*)0x7fff001fefe5 = 0x59;
    *(uint8_t*)0x7fff001fefe4 = 0x88;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0xd8;
    *(uint8_t*)0x7fff001fefe1 = 0x76;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142a0345d: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a03478: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x142a0349e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1c764620f7b23cc7;

    // 0x142a034a1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142a034b1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1c764620f7b23cc8;

    // 0x142a034db: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x142a034e5: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2919;

    // 0x142a03502: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142a0352c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xed42d45daa65f7;

    // 0x142a03532: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3026;

    // 0x142a03542: cmp r8, rax
    *(bytes<0>*)<sym> = 0xed42d45daa65f8;

    // 0x142a0354b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x142a0355c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xdd;
    *(uint8_t*)0x7fff001fedce = 0xb;
    *(uint8_t*)0x7fff001fedcd = 0x59;
    *(uint8_t*)0x7fff001fedcc = 0x88;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0xd8;
    *(uint8_t*)0x7fff001fedc9 = 0x76;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x142a03583: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xee874dc9b81e3a72;

    // 0x142a03589: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3138;

    // 0x142a035c4: mov ecx, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x142a035ca: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x142a035dd: and ecx, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x142a035f1: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a035fa: cmp r12d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x142a03603: mov r12d, r10d
    *(bytes<0>*)<sym> = t395;

    // 0x142a0360e: add r12d, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x142a03611: and r9d, r12d
    *(bytes<0>*)<sym> = t397;

    // 0x142a03629: cmp edi, r9d
    *(bytes<0>*)<sym> = t398;

    // 0x142a03630: add r10d, ebx
    *(bytes<0>*)<sym> = t399;

    // 0x142a03633: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t400;

    // 0x142a03644: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0366a: movzx ecx, bl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x142a036f2: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t403;
    *(uint8_t*)0x7fff001fed9e = t404;
    *(uint8_t*)0x7fff001fed9d = t405;
    *(uint8_t*)0x7fff001fed9c = t406;
    *(uint8_t*)0x7fff001fed9b = t407;
    *(uint8_t*)0x7fff001fed9a = t408;
    *(uint8_t*)0x7fff001fed99 = t409;
    *(uint64_t*)0x7fff001fed98 = v3550;

    // 0x142a0371b: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t410;
    *(uint8_t*)0x7fff001fedee = t411;
    *(uint8_t*)0x7fff001feded = t412;
    *(uint8_t*)0x7fff001fedec = t413;
    *(uint8_t*)0x7fff001fedeb = t414;
    *(uint8_t*)0x7fff001fedea = t415;
    *(uint8_t*)0x7fff001fede9 = t416;
    *(uint64_t*)0x7fff001fede8 = v3606;

    // 0x142a0376e: cmp r10, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x142a03779: and ecx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x142a0377e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t419;
    *(uint8_t*)0x7fff001fee16 = t420;
    *(uint8_t*)0x7fff001fee15 = t421;
    *(uint8_t*)0x7fff001fee14 = t422;
    *(uint8_t*)0x7fff001fee13 = t423;
    *(uint8_t*)0x7fff001fee12 = t424;
    *(uint8_t*)0x7fff001fee11 = t425;
    *(uint64_t*)0x7fff001fee10 = v3795;

    // 0x142a037ae: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0xb4;
    *(uint8_t*)0x7fff001fedf5 = 0x1a;
    *(uint8_t*)0x7fff001fedf4 = 0xfa;
    *(uint8_t*)0x7fff001fedf3 = 0x77;
    *(uint8_t*)0x7fff001fedf2 = 0x5a;
    *(uint8_t*)0x7fff001fedf1 = 0x64;
    *(uint64_t*)0x7fff001fedf0 = v3873;

    // 0x142a037e7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3925;

    // 0x142a037ee: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3188;

    // 0x142a037f9: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v3905;

    // 0x142a03831: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xc1;
    *(uint8_t*)0x7fff001fedb6 = 0xaf;
    *(uint8_t*)0x7fff001fedb5 = 0xec;
    *(uint8_t*)0x7fff001fedb4 = 0xce;
    *(uint8_t*)0x7fff001fedb3 = 0xbe;
    *(uint8_t*)0x7fff001fedb2 = 0x63;
    *(uint8_t*)0x7fff001fedb1 = 0x3e;
    *(uint64_t*)0x7fff001fedb0 = v4047;

    // 0x142a03839: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t433;
    *(uint8_t*)0x7fff001fed8e = t434;
    *(uint8_t*)0x7fff001fed8d = t435;
    *(uint8_t*)0x7fff001fed8c = t436;
    *(uint8_t*)0x7fff001fed8b = t437;
    *(uint8_t*)0x7fff001fed8a = t438;
    *(uint8_t*)0x7fff001fed89 = t439;
    *(uint64_t*)0x7fff001fed88 = v4060;

    // 0x142a03844: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v4073;

    // 0x142a0384f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v4086;

    // 0x142a03857: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t447;
    *(uint8_t*)0x7fff001fedd6 = t448;
    *(uint8_t*)0x7fff001fedd5 = t449;
    *(uint8_t*)0x7fff001fedd4 = t450;
    *(uint8_t*)0x7fff001fedd3 = t451;
    *(uint8_t*)0x7fff001fedd2 = t452;
    *(uint8_t*)0x7fff001fedd1 = t453;
    *(uint64_t*)0x7fff001fedd0 = v4099;

    // 0x142a03869: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v4114;

    // 0x142a03877: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v4127;

    // 0x142a03885: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x53;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0x7d;
    *(uint8_t*)0x7fff001fed7c = 0x78;
    *(uint8_t*)0x7fff001fed7b = 0x4b;
    *(uint8_t*)0x7fff001fed7a = 0xb1;
    *(uint8_t*)0x7fff001fed79 = 0x23;
    *(uint64_t*)0x7fff001fed78 = v4140;

    // 0x142a0389d: mov byte ptr [rax + rcx], bl
    *(uint8_t*)0x7fff001fed50 = 0x73;

    // 0x142a038a8: lea r10d, [r14 + r13]
    *(bytes<0>*)<sym> = t392;

    // 0x142a038ce: and eax, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x142a038d1: and r10d, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x142a038e8: add r8d, esi
    *(bytes<0>*)<sym> = t469;

    // 0x142a038ee: cmp edi, eax
    *(bytes<0>*)<sym> = t470;

    // 0x142a038f7: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a038fe: add r8d, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x142a03904: and edi, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x142a0390d: and r15d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x142a03935: cmp ebx, edi
    *(bytes<0>*)<sym> = t474;

    // 0x142a0393a: add esi, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x142a0393d: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t476;

    // 0x142a0394d: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a03958: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0397f: movzx eax, al
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x142a03989: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v4568;

    // 0x142a03b12: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = t486;
    *(uint8_t*)0x7fff001ff00e = t487;
    *(uint8_t*)0x7fff001ff00d = t488;
    *(uint8_t*)0x7fff001ff00c = t489;
    *(uint8_t*)0x7fff001ff00b = t490;
    *(uint8_t*)0x7fff001ff00a = t491;
    *(uint8_t*)0x7fff001ff009 = t492;
    *(uint64_t*)0x7fff001ff008 = v4681;

    // 0x142a03b2c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb6b5351f64eea45c;

    // 0x142a03c35: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5345;

    // 0x142a03c4c: and ecx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x142a03c51: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t498;
    *(uint8_t*)0x7fff001fee1a = t499;
    *(uint8_t*)0x7fff001fee19 = t500;
    *(uint64_t*)0x7fff001fee18 = v5378;

    // 0x142a03d88: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x142a03daf: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5793;

    // 0x142a03de6: and r9d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x142a03df3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
    *(uint64_t*)0x7fff001fedf8 = v5885;

    // 0x142a03f54: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6295;

    // 0x142a03f63: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t509;
    *(uint8_t*)0x7fff001fedee = t510;
    *(uint8_t*)0x7fff001feded = t511;
    *(uint8_t*)0x7fff001fedec = t512;
    *(uint8_t*)0x7fff001fedeb = t513;
    *(uint8_t*)0x7fff001fedea = t514;
    *(uint8_t*)0x7fff001fede9 = t515;
    *(uint64_t*)0x7fff001fede8 = v6324;

    // 0x142a03fa2: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v6426;

    // 0x142a03fee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t523;
    *(uint8_t*)0x7fff001fee1e = t524;
    *(uint8_t*)0x7fff001fee1d = t525;
    *(uint8_t*)0x7fff001fee1c = t526;
    *(uint8_t*)0x7fff001fee1b = t527;
    *(uint8_t*)0x7fff001fee1a = t528;
    *(uint8_t*)0x7fff001fee19 = t529;
    *(uint64_t*)0x7fff001fee18 = v6466;

    // 0x142a0400e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t530;
    *(uint8_t*)0x7fff001fedde = t531;
    *(uint8_t*)0x7fff001feddd = t532;
    *(uint8_t*)0x7fff001feddc = t533;
    *(uint8_t*)0x7fff001feddb = t534;
    *(uint8_t*)0x7fff001fedda = t535;
    *(uint8_t*)0x7fff001fedd9 = t536;
    *(uint64_t*)0x7fff001fedd8 = v6541;

    // 0x142a0407d: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v6698;

    // 0x142a04080: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v6688;

    // 0x142a040c2: mov r14d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x142a040da: movzx r14d, r14b
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x142a04104: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v6865;

    // 0x142a0411d: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v6900;

    // 0x142a04135: mov qword ptr [rsi + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t568;
    *(uint8_t*)0x7fff001fef46 = t569;
    *(uint8_t*)0x7fff001fef45 = t570;
    *(uint8_t*)0x7fff001fef44 = t571;
    *(uint8_t*)0x7fff001fef43 = t572;
    *(uint8_t*)0x7fff001fef42 = t573;
    *(uint8_t*)0x7fff001fef41 = t574;
    *(uint64_t*)0x7fff001fef40 = v6933;

    // 0x142a04176: mov qword ptr [rsi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
    *(uint64_t*)0x7fff001fefb0 = v7028;

    // 0x142a041ad: mov qword ptr [rsi + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v7091;

    // 0x1404518ca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1404518cf;

    // 0x1404518d7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1404518db;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;
```
