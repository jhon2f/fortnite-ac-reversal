# Devirtualized pseudocode — chain bdll_1803f8c71

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f8c71` |
| seed | `0x4e5cec85aadcd72a` |
| insns_emulated | `4000` |
| expected_insns | `891` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efaacb3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1859 |
| raw mem_writes | 6538 |
| stmts after lifting | 4729 |
| constant-only writes before fold | 2562 |
| constant-only writes after fold  | 2562 |
| byte-stores coalesced | 292 |
| stmts killed by DCE | 1941 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x600000000400
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efaacb5
```

## CSE common sub-expressions

```
    t1 = (v3006 * v2055)
    t2 = (v3052 + v3037)
    t3 = (v3499 - v2826)
    t4 = (v3501 + v3481)
    t5 = (v3517 + v3509)
    t6 = (v3531 >> 0x26)
    t7 = (0x8 + v3205)
    t8 = (v3540 & v3542)
    t9 = zext<?>(v3559)
   t10 = (v3560 << 0x26)
   t11 = (v3544 - v2826)
   t12 = (v3575 + v3568)
   t13 = (v3583 - v3527)
   t14 = -(v3220)
   t15 = (v3747 ^ v3743)
   t16 = (v3749 * v3743)
   t17 = (v3760 >> 0x3c)
   t18 = (v3769 >> 0x20)
   t19 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t20 = (v3787 ^ v3785)
   t21 = (v3791 * v3785)
   t22 = (v3802 >> 0x3c)
   t23 = (v3811 >> 0x20)
   t24 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t25 = (v3778 ^ v3756)
   t26 = (v3827 * v3743)
   t27 = (v3820 ^ v3798)
   t28 = (v3838 * v3785)
   t29 = (v3851 ^ v3849)
   t30 = (v3853 * v3849)
   t31 = (v3864 >> 0x3c)
   t32 = (v3873 >> 0x20)
   t33 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t34 = (v3882 ^ v3860)
   t35 = (v3889 * v3849)
   t36 = (v3603 + v2803)
   t37 = (v3900 + 0xffffffffffffff08)
   t38 = -(v3603)
   t39 = (v3834 ^ v3845)
   t40 = (v4008 + v3990)
   t41 = (v3896 ^ v3845)
   t42 = concat(0x0, ((v4033 == 1) ? 0x1 : 0x0))
   t43 = (v4047 ^ v4045)
   t44 = (v4049 * v4045)
   t45 = (v4060 >> 0x3c)
   t46 = (v4069 >> 0x20)
   t47 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t48 = (v4078 ^ v4056)
   t49 = (v4085 * v4045)
   t50 = (v4092 ^ v3845)
   t51 = concat(0x0, ((v4118 == 1) ? 0x1 : 0x0))
   t52 = (v4141 ^ v4139)
   t53 = (v4143 * v4139)
   t54 = (v4154 >> 0x3c)
   t55 = (v4163 >> 0x20)
   t56 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t57 = (v4172 ^ v4150)
   t58 = (v4179 * v4139)
   t59 = (v4186 ^ v3845)
   t60 = zext<?>(v4197)
   t61 = concat(extract<63:8>(v4198), (((v4118 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0)))
   t62 = concat(0x0, ((v4222 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4226)
   t64 = zext<?>(v4428)
   t65 = zext<?>(v4431)
   t66 = (v4010 * v4432)
   t67 = (v4474 - v4450)
   t68 = (v4497 + v4450)
   t69 = (v4645 - v4652)
   t70 = (v4668 + v4660)
   t71 = (v4940 - v4754)
   t72 = (v5139 - v4942)
   t73 = (v5188 + v5180)
   t74 = (v5421 - v5411)
   t75 = concat(extract<63:8>(v5154), 0x0)
   t76 = (v5641 - v4942)
   t77 = (v5675 + v5667)
   t78 = (v5411 + v5694)
   t79 = (v5712 + v5704)
   t80 = zext<?>(v5861)
   t81 = concat(extract<63:8>(v5862), (((v4222 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0)))
   t82 = zext<?>(v5872)
   t83 = zext<?>(v5877)
   t84 = zext<?>(v5885)
   t85 = (v5805 * v5909)
   t86 = (v5909 * v5793)
   t87 = extract<127:64>((zext<?>(v5909) * 0xffffffff69fab7b8))
   t88 = (v5923 + v5916)
   t89 = (v5922 + v5786)
   t90 = (v5927 + zext<?>(v5937))
   t91 = (v6109 - v6111)
   t92 = -(v6111)
   t93 = concat(0x0, ((v4033 == 0) ? 0x1 : 0x0))
   t94 = concat(0xd278c7007cb3f8, ((v4222 == 0) ? 0x1 : 0x0))
   t95 = concat(0xd278c7007cb3f8, (((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)))
   t96 = concat(0xd278c7007cb3f8, ((((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)) | ((v4033 == 0) ? 0x1 : 0x0)))
   t97 = zext<?>(v6402)
   t98 = (v6393 * v6403)
   t99 = (v6356 - v6416)
  t100 = (v6439 + v6431)
  t101 = (v6472 + v3990)
  t102 = (v6488 * v6496)
  t103 = (v6502 + v6498)
  t104 = (v6480 * v6496)
  t105 = (v6496 * v6531)
  t106 = (v6498 - v6512)
  t107 = (v6537 + v6545)
  t108 = (v6572 + v6564)
  t109 = (v6545 + v6597)
  t110 = (v6531 + v6619)
  t111 = (v6649 + v6641)
  t112 = (v6792 - v2859)
  t113 = (v6794 + v6802)
  t114 = (v6812 + v3205)
  t115 = (v6814 - v2813)
  t116 = (v6905 - v6903)
  t117 = (v6919 - v6903)
  t118 = (v7107 + v7105)
  t119 = (v7140 * v7138)
  t120 = (v7138 - v7142)
  t121 = (v7165 + v6527)
  t122 = (v7175 - v6527)
  t123 = (v7177 + v7185)
  t124 = (v7187 + 0x85b0)
  t125 = (v6533 + v3166)
  t126 = (v7252 + v6512)
  t127 = (v7308 + v7300)
  t128 = (v7310 + v5739)
  t129 = zext<?>(v7356)
  t130 = (v7547 * v7545)
  t131 = (v7553 >> 0x20)
  t132 = (v7562 >> 0x3c)
  t133 = (v7555 >> (zext<64>(extract<7:0>(v7564)) & 0x3f))
  t134 = concat(extract<63:8>(v7613), 0x0)
  t135 = (v8758 + v8794)
  t136 = zext<?>(v8896)
  t137 = concat(extract<63:8>(v8897), 0x1)
  t138 = (v9182 - v9184)
  t139 = (v8440 + v9186)
  t140 = (v9194 - v9175)
  t141 = (v9235 & v9233)
  t142 = (0x8 + v9184)
  t143 = (v9244 & v9233)
  t144 = (v9253 >> 0x27)
  t145 = zext<?>(v9270)
  t146 = (v9246 + v9186)
  t147 = (v9271 << 0x27)
  t148 = (v9279 + v9287)
  t149 = (v9294 - v9175)
  t150 = (v9302 - v9210)
  t151 = (v9175 + v9184)
  t152 = (v9318 + v9210)
  t153 = (v9326 + v9334)
  t154 = (v8794 + v8682)
  t155 = (v9843 - v9839)
  t156 = (v9859 - v9839)
  t157 = (v9861 - v9877)
  t158 = (v9869 + v9877)
  t159 = (v9897 + v9889)
  t160 = (v9899 + v9907)
  t161 = (v9934 ^ v9930)
  t162 = (v9936 * v9930)
  t163 = (v9947 >> 0x3c)
  t164 = (v9956 >> 0x20)
  t165 = (v9958 >> (zext<64>(extract<7:0>(v9949)) & 0x3f))
  t166 = (v9965 ^ v9943)
  t167 = (v9983 ^ v9981)
  t168 = (v9985 * v9981)
  t169 = (v9996 >> 0x3c)
  t170 = (v10005 >> 0x20)
  t171 = (v10007 >> (zext<64>(extract<7:0>(v9998)) & 0x3f))
  t172 = (v9979 * v9930)
  t173 = (v10014 ^ v9992)
  t174 = (v10025 * v9981)
  t175 = (v10038 ^ v10036)
  t176 = (v10040 * v10036)
  t177 = (v10051 >> 0x3c)
  t178 = (v10060 >> 0x20)
  t179 = (v10062 >> (zext<64>(extract<7:0>(v10053)) & 0x3f))
  t180 = (v10069 ^ v10047)
  t181 = (v10076 * v10036)
  t182 = (v10083 ^ v10032)
  t183 = (v10094 ^ v10087)
  t184 = (v10105 ^ v10103)
  t185 = (v10107 * v10103)
  t186 = (v10118 >> 0x3c)
  t187 = (v10127 >> 0x20)
  t188 = (v10129 >> (zext<64>(extract<7:0>(v10120)) & 0x3f))
  t189 = (v10136 ^ v10114)
  t190 = (v10143 * v10103)
  t191 = (v10150 ^ v10032)
  t192 = (v10161 ^ v10154)
  t193 = (v10230 ^ v10032)
  t194 = (v10250 + v10232)
  t195 = (v10163 | v10096)
  t196 = concat(0x0, ((v10272 == 1) ? 0x1 : 0x0))
  t197 = (v10278 ^ v10276)
  t198 = (v10280 * v10276)
  t199 = (v10291 >> 0x3c)
  t200 = (v10300 >> 0x20)
  t201 = (v10302 >> (zext<64>(extract<7:0>(v10293)) & 0x3f))
  t202 = (v10309 ^ v10287)
  t203 = (v10316 * v10276)
  t204 = (v10323 ^ v10032)
  t205 = concat(0x0, ((v10342 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v10365)
  t207 = (v10252 * v10366)
  t208 = (v10514 - v10490)
  t209 = (v10524 + v10490)
  t210 = (v10906 - v10898)
  t211 = (v10916 + v10908)
  t212 = (v11075 - v10992)
  t213 = concat(extract<63:8>(v10490), 0x0)
  t214 = zext<?>(v11296)
  t215 = concat(extract<63:8>(v11297), 0x0)
  t216 = (v11415 - v10992)
  t217 = (v11417 - v11098)
  t218 = (v11433 + v11425)
  t219 = (v11447 ^ v11443)
  t220 = (v11449 * v11443)
  t221 = (v11460 >> 0x3c)
  t222 = (v11469 >> 0x20)
  t223 = (v11471 >> (zext<64>(extract<7:0>(v11462)) & 0x3f))
  t224 = (v11487 ^ v11485)
  t225 = (v11489 * v11485)
  t226 = (v11500 >> 0x3c)
  t227 = (v11509 >> 0x20)
  t228 = (v11511 >> (zext<64>(extract<7:0>(v11502)) & 0x3f))
  t229 = (v11478 ^ v11456)
  t230 = (v11525 * v11443)
  t231 = (v11518 ^ v11496)
  t232 = (v11536 * v11485)
  t233 = (v11543 ^ v11532)
  t234 = (v11554 ^ v11547)
  t235 = (v11565 ^ v11563)
  t236 = (v11567 * v11563)
  t237 = (v11578 >> 0x3c)
  t238 = (v11587 >> 0x20)
  t239 = (v11589 >> (zext<64>(extract<7:0>(v11580)) & 0x3f))
  t240 = (v11596 ^ v11574)
  t241 = (v11603 * v11563)
  t242 = (v11610 ^ v11532)
  t243 = (v11621 ^ v11614)
  t244 = (v11632 ^ v11630)
  t245 = (v11634 * v11630)
  t246 = (v11645 >> 0x3c)
  t247 = (v11654 >> 0x20)
  t248 = (v11656 >> (zext<64>(extract<7:0>(v11647)) & 0x3f))
  t249 = (v11623 | v11556)
  t250 = (v11663 ^ v11641)
  t251 = (v11677 * v11630)
  t252 = (v11684 ^ v11532)
  t253 = (v11695 ^ v11688)
  t254 = (v11741 + v10992)
  t255 = (v11751 - v11743)
  t256 = (v11697 | v11670)
  t257 = concat(0x0, ((v11790 == 1) ? 0x1 : 0x0))
  t258 = (v11798 ^ v11794)
  t259 = (v11800 * v11794)
  t260 = (v11811 >> 0x3c)
  t261 = (v11820 >> 0x20)
  t262 = (v11822 >> (zext<64>(extract<7:0>(v11813)) & 0x3f))
  t263 = (v11829 ^ v11807)
  t264 = (v11836 * v11794)
  t265 = (v11843 ^ v11532)
  t266 = (v11847 - v10992)
  t267 = (v11854 - v11098)
  t268 = (v11870 - v11774)
  t269 = (v11886 + v11878)
  t270 = (v11743 + v8353)
  t271 = (v11896 + v11774)
  t272 = (v11912 + v11904)
  t273 = zext<?>(v11922)
  t274 = (v11888 * v11923)
  t275 = (v11914 + v11930)
  t276 = (v11966 - v11970)
  t277 = (v11989 + v11970)
  t278 = (v11970 & 0xffffffffffffff00)
  t279 = (v12027 | v12020)
  t280 = (v12036 * v12029)
  t281 = (v12029 - v12012)
  t282 = (v12038 - v12012)
  t283 = (v12056 - v12052)
  t284 = (v12074 - v12012)
  t285 = (v12076 - v12052)
  t286 = (v12052 + v12012)
  t287 = (v12122 | v11761)
  t288 = (v12106 * v12124)
  t289 = (v12114 + v12131)
  t290 = -(v12143)
  t291 = (v12143 + v12157)
  t292 = (v12163 - v12170)
  t293 = (v12186 + v12178)
  t294 = (v12170 + v12196)
  t295 = (v12196 + v12157)
  t296 = (v12147 - v12208)
  t297 = (v12224 - v12200)
  t298 = (v12238 * v12124)
  t299 = (v12246 + v12254)
  t300 = (v12292 - v12282)
  t301 = (v12308 * v12290)
  t302 = (v12310 - v12302)
  t303 = (v12314 - v12304)
  t304 = (v12330 - v12302)
  t305 = (v12332 - v12304)
  t306 = (v12304 + v12302)
  t307 = (v12362 * v12124)
  t308 = (v12370 + v12378)
  t309 = (v12290 - v12390)
  t310 = (v12400 + v12390)
  t311 = (v12419 - v12404)
  t312 = (v12433 - v12404)
  t313 = (v12435 - v12429)
  t314 = (v12429 + v12404)
  t315 = (v12443 * v12124)
  t316 = (v12451 + v12459)
  t317 = (v12471 - v12473)
  t318 = (v12483 + v12475)
  t319 = concat(extract<63:8>(v12135), 0x1)
  t320 = concat(extract<63:8>(v12135), 0x0)
  t321 = (v12412 | v12124)
  t322 = (v12608 * v12485)
  t323 = (v12621 + v12615)
  t324 = (v12668 * v12686)
  t325 = (v12682 - v12688)
  t326 = (v12700 + v12692)
  t327 = (v12724 + v12692)
  t328 = (v12726 - v12720)
  t329 = (v12744 + v12734)
  t330 = (v12758 + v12692)
  t331 = (v12762 - v12742)
  t332 = (v12776 - v12772)
  t333 = (v12792 + v12784)
  t334 = (v12802 - v12742)
  t335 = (v12816 - v12772)
  t336 = (v12832 * v12124)
  t337 = (v12688 + v12678)
  t338 = (v12844 + v12742)
  t339 = (v12852 + v12772)
  t340 = (v12876 + v12868)
  t341 = (v12878 + v12840)
  t342 = zext<?>(v13030)
  t343 = (v13052 * v12929)
  t344 = extract<127:64>((zext<?>(v13052) * 0xcf94c8c1327fc324))
  t345 = (v12937 * v13045)
  t346 = (v13055 + v13059)
  t347 = (v13054 + v8521)
  t348 = (v13063 + zext<?>(v13073))
  t349 = (v13109 + v10232)
  t350 = (v13111 * v12686)
  t351 = (v13123 - v13119)
  t352 = (v13119 + v13133)
  t353 = (v13143 - v13135)
  t354 = (v13169 + v13167)
  t355 = (v13187 + v13179)
  t356 = (v13249 * v12686)
  t357 = (v13255 * v12686)
  t358 = (v13261 + v13257)
  t359 = (v13257 - v13271)
  t360 = (v13283 + v13275)
  t361 = (v13305 + v13297)
  t362 = (v13297 - v13315)
  t363 = (v13327 + v13319)
  t364 = (v13349 + v13341)
  t365 = (v13341 - v13359)
  t366 = (v13371 + v13363)
  t367 = (v13373 * v13028)
  t368 = (v13251 + v12756)
  t369 = (v13385 + v13271)
  t370 = (v13401 + v13315)
  t371 = (v13417 + v13359)
  t372 = (v13425 + v13381)
  t373 = (v13441 + v13433)
  t374 = (v13443 + v11947)
  t375 = zext<?>(v13545)
  t376 = (v13678 * v13676)
  t377 = (v13684 >> 0x20)
  t378 = (v13693 >> 0x3c)
  t379 = (v13686 >> (zext<64>(extract<7:0>(v13695)) & 0x3f))
  t380 = (v13680 ^ v13702)
  t381 = (v13742 * v13676)
  t382 = (v13749 ^ v13515)
  t383 = (v13804 * v13753)
  t384 = (v13821 ^ v13806)
  t385 = zext<?>(v13832)
  t386 = (v13842 * v13753)
  t387 = (v13848 ^ v13844)
  t388 = (((v13876 | v13880) == 1) ? v13794 : v13866)
  t389 = (((~(v13897) & ~(v13901)) == 1) ? v13850 : v13893)
  t390 = (v13905 * v13753)
  t391 = (v13911 ^ v13515)
  t392 = (v13924 ^ v13907)
  t393 = (v13938 * v13753)
  t394 = (v13944 - v13940)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2050)
  t403 = extract<55:48>(v2050)
  t404 = extract<47:40>(v2050)
  t405 = extract<39:32>(v2050)
  t406 = extract<31:24>(v2050)
  t407 = extract<23:16>(v2050)
  t408 = extract<15:8>(v2050)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2247)
  t452 = extract<55:48>(v2247)
  t453 = extract<47:40>(v2247)
  t454 = extract<39:32>(v2247)
  t455 = extract<31:24>(v2247)
  t456 = extract<23:16>(v2247)
  t457 = extract<15:8>(v2247)
  t458 = extract<63:56>(v2058)
  t459 = extract<55:48>(v2058)
  t460 = extract<47:40>(v2058)
  t461 = extract<39:32>(v2058)
  t462 = extract<31:24>(v2058)
  t463 = extract<23:16>(v2058)
  t464 = extract<15:8>(v2058)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v3037)
  t480 = extract<55:48>(v3037)
  t481 = extract<47:40>(v3037)
  t482 = extract<39:32>(v3037)
  t483 = extract<31:24>(v3037)
  t484 = extract<23:16>(v3037)
  t485 = extract<15:8>(v3037)
  t486 = extract<63:56>(v3054)
  t487 = extract<55:48>(v3054)
  t488 = extract<47:40>(v3054)
  t489 = extract<39:32>(v3054)
  t490 = extract<31:24>(v3054)
  t491 = extract<23:16>(v3054)
  t492 = extract<15:8>(v3054)
  t493 = extract<63:56>(v3088)
  t494 = extract<55:48>(v3088)
  t495 = extract<47:40>(v3088)
  t496 = extract<39:32>(v3088)
  t497 = extract<31:24>(v3088)
  t498 = extract<23:16>(v3088)
  t499 = extract<15:8>(v3088)
  t500 = extract<63:56>(v3153)
  t501 = extract<55:48>(v3153)
  t502 = extract<47:40>(v3153)
  t503 = extract<39:32>(v3153)
  t504 = extract<31:24>(v3153)
  t505 = extract<23:16>(v3153)
  t506 = extract<15:8>(v3153)
  t507 = extract<63:56>(v3179)
  t508 = extract<55:48>(v3179)
  t509 = extract<47:40>(v3179)
  t510 = extract<39:32>(v3179)
  t511 = extract<31:24>(v3179)
  t512 = extract<23:16>(v3179)
  t513 = extract<15:8>(v3179)
  t514 = extract<63:56>(v3192)
  t515 = extract<55:48>(v3192)
  t516 = extract<47:40>(v3192)
  t517 = extract<39:32>(v3192)
  t518 = extract<31:24>(v3192)
  t519 = extract<23:16>(v3192)
  t520 = extract<15:8>(v3192)
  t521 = extract<63:56>(v3207)
  t522 = extract<55:48>(v3207)
  t523 = extract<47:40>(v3207)
  t524 = extract<39:32>(v3207)
  t525 = extract<31:24>(v3207)
  t526 = extract<23:16>(v3207)
  t527 = extract<15:8>(v3207)
  t528 = extract<63:56>(v3222)
  t529 = extract<55:48>(v3222)
  t530 = extract<47:40>(v3222)
  t531 = extract<39:32>(v3222)
  t532 = extract<31:24>(v3222)
  t533 = extract<23:16>(v3222)
  t534 = extract<15:8>(v3222)
  t535 = extract<31:24>(v3062)
  t536 = extract<23:16>(v3062)
  t537 = extract<15:8>(v3062)
  t538 = extract<7:0>(v3062)
  t539 = extract<31:0>(v3062)
  t540 = extract<63:56>(v3205)
  t541 = extract<55:48>(v3205)
  t542 = extract<47:40>(v3205)
  t543 = extract<39:32>(v3205)
  t544 = extract<31:24>(v3205)
  t545 = extract<23:16>(v3205)
  t546 = extract<15:8>(v3205)
  t547 = (v3544 - 0x8)
  t548 = (extract<31:0>(v3533) + zext<?>(v3553))
  t549 = extract<63:56>(v3724)
  t550 = extract<55:48>(v3724)
  t551 = extract<47:40>(v3724)
  t552 = extract<39:32>(v3724)
  t553 = extract<31:24>(v3724)
  t554 = extract<23:16>(v3724)
  t555 = extract<15:8>(v3724)
  t556 = extract<63:56>(v3902)
  t557 = extract<55:48>(v3902)
  t558 = extract<47:40>(v3902)
  t559 = extract<39:32>(v3902)
  t560 = extract<31:24>(v3902)
  t561 = extract<23:16>(v3902)
  t562 = extract<15:8>(v3902)
  t563 = extract<63:56>(v3990)
  t564 = extract<55:48>(v3990)
  t565 = extract<47:40>(v3990)
  t566 = extract<39:32>(v3990)
  t567 = extract<31:24>(v3990)
  t568 = extract<23:16>(v3990)
  t569 = extract<15:8>(v3990)
  t570 = (v4018 - v4025)
  t571 = ((v4033 == 1) ? 0x1 : 0x0)
  t572 = (v4096 - v4103)
  t573 = extract<31:0>(v4122)
  t574 = (v4190 - v4207)
  t575 = extract<31:0>(v4224)
  t576 = ((v4222 == 1) ? 0x1 : 0x0)
  t577 = (((v4118 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0))
  t578 = zext<?>(v4427)
  t579 = (v4428 & v4226)
  t580 = extract<63:56>(v4432)
  t581 = extract<55:48>(v4432)
  t582 = extract<47:40>(v4432)
  t583 = extract<39:32>(v4432)
  t584 = extract<31:24>(v4431)
  t585 = extract<23:16>(v4431)
  t586 = extract<15:8>(v4431)
  t587 = extract<63:56>(v4942)
  t588 = extract<55:48>(v4942)
  t589 = extract<47:40>(v4942)
  t590 = extract<39:32>(v4942)
  t591 = extract<31:24>(v4942)
  t592 = extract<23:16>(v4942)
  t593 = extract<15:8>(v4942)
  t594 = extract<63:56>(v5606)
  t595 = extract<55:48>(v5606)
  t596 = extract<47:40>(v5606)
  t597 = extract<39:32>(v5606)
  t598 = extract<31:24>(v5606)
  t599 = extract<23:16>(v5606)
  t600 = extract<15:8>(v5606)
  t601 = extract<63:56>(v5739)
  t602 = extract<55:48>(v5739)
  t603 = extract<47:40>(v5739)
  t604 = extract<39:32>(v5739)
  t605 = extract<31:24>(v5739)
  t606 = extract<23:16>(v5739)
  t607 = extract<15:8>(v5739)
  t608 = (((v4222 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0))
  t609 = zext<?>(v5871)
  t610 = (extract<31:0>(v5875) & v5872)
  t611 = (v5877 | 0x1)
  t612 = extract<63:56>(v5747)
  t613 = extract<55:48>(v5747)
  t614 = extract<47:40>(v5747)
  t615 = extract<39:32>(v5747)
  t616 = extract<31:24>(v5747)
  t617 = extract<23:16>(v5747)
  t618 = extract<15:8>(v5747)
  t619 = extract<63:56>(v5935)
  t620 = extract<55:48>(v5935)
  t621 = extract<47:40>(v5935)
  t622 = extract<39:32>(v5935)
  t623 = extract<31:24>(v5935)
  t624 = extract<23:16>(v5935)
  t625 = extract<15:8>(v5935)
  t626 = extract<63:56>(v5943)
  t627 = extract<55:48>(v5943)
  t628 = extract<47:40>(v5943)
  t629 = extract<39:32>(v5943)
  t630 = extract<31:24>(v5943)
  t631 = extract<23:16>(v5943)
  t632 = extract<15:8>(v5943)
  t633 = extract<63:56>(v6296)
  t634 = extract<55:48>(v6296)
  t635 = extract<47:40>(v6296)
  t636 = extract<39:32>(v6296)
  t637 = extract<31:24>(v6296)
  t638 = extract<23:16>(v6296)
  t639 = extract<15:8>(v6296)
  t640 = ((((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)) | ((v4033 == 0) ? 0x1 : 0x0))
  t641 = zext<?>(v6401)
  t642 = extract<63:56>(v6403)
  t643 = extract<55:48>(v6403)
  t644 = extract<47:40>(v6403)
  t645 = extract<39:32>(v6403)
  t646 = extract<31:24>(v6402)
  t647 = extract<23:16>(v6402)
  t648 = extract<15:8>(v6402)
  t649 = extract<63:56>(v6416)
  t650 = extract<55:48>(v6416)
  t651 = extract<47:40>(v6416)
  t652 = extract<39:32>(v6416)
  t653 = extract<31:24>(v6416)
  t654 = extract<23:16>(v6416)
  t655 = extract<15:8>(v6416)
  t656 = extract<63:56>(v6512)
  t657 = extract<55:48>(v6512)
  t658 = extract<47:40>(v6512)
  t659 = extract<39:32>(v6512)
  t660 = extract<31:24>(v6512)
  t661 = extract<23:16>(v6512)
  t662 = extract<15:8>(v6512)
  t663 = extract<63:56>(v6702)
  t664 = extract<55:48>(v6702)
  t665 = extract<47:40>(v6702)
  t666 = extract<39:32>(v6702)
  t667 = extract<31:24>(v6702)
  t668 = extract<23:16>(v6702)
  t669 = extract<15:8>(v6702)
  t670 = extract<63:56>(v6973)
  t671 = extract<55:48>(v6973)
  t672 = extract<47:40>(v6973)
  t673 = extract<39:32>(v6973)
  t674 = extract<31:24>(v6973)
  t675 = extract<23:16>(v6973)
  t676 = extract<15:8>(v6973)
  t677 = extract<63:56>(v7037)
  t678 = extract<55:48>(v7037)
  t679 = extract<47:40>(v7037)
  t680 = extract<39:32>(v7037)
  t681 = extract<31:24>(v7037)
  t682 = extract<23:16>(v7037)
  t683 = extract<15:8>(v7037)
  t684 = extract<63:56>(v7119)
  t685 = extract<55:48>(v7119)
  t686 = extract<47:40>(v7119)
  t687 = extract<39:32>(v7119)
  t688 = extract<31:24>(v7119)
  t689 = extract<23:16>(v7119)
  t690 = extract<15:8>(v7119)
  t691 = extract<63:56>(v7146)
  t692 = extract<55:48>(v7146)
  t693 = extract<47:40>(v7146)
  t694 = extract<39:32>(v7146)
  t695 = extract<31:24>(v7146)
  t696 = extract<23:16>(v7146)
  t697 = extract<15:8>(v7146)
  t698 = extract<63:56>(v7201)
  t699 = extract<55:48>(v7201)
  t700 = extract<47:40>(v7201)
  t701 = extract<39:32>(v7201)
  t702 = extract<31:24>(v7201)
  t703 = extract<23:16>(v7201)
  t704 = extract<15:8>(v7201)
  t705 = concat(v5976, v5977, v5978, v5979, v5980, v5981, v5982, v5983, v5965, v5966, v5967, v5968, v5969, v5970, v5971, v5972)
  t706 = extract<63:56>(v7377)
  t707 = extract<55:48>(v7377)
  t708 = extract<47:40>(v7377)
  t709 = extract<39:32>(v7377)
  t710 = extract<31:24>(v7377)
  t711 = extract<23:16>(v7377)
  t712 = extract<15:8>(v7377)
  t713 = extract<63:56>(v7381)
  t714 = extract<55:48>(v7381)
  t715 = extract<47:40>(v7381)
  t716 = extract<39:32>(v7381)
  t717 = extract<31:24>(v7381)
  t718 = extract<23:16>(v7381)
  t719 = extract<15:8>(v7381)
  t720 = extract<63:56>(v7401)
  t721 = extract<55:48>(v7401)
  t722 = extract<47:40>(v7401)
  t723 = extract<39:32>(v7401)
  t724 = extract<31:24>(v7401)
  t725 = extract<23:16>(v7401)
  t726 = extract<15:8>(v7401)
  t727 = extract<63:56>(v7391)
  t728 = extract<55:48>(v7391)
  t729 = extract<47:40>(v7391)
  t730 = extract<39:32>(v7391)
  t731 = extract<31:24>(v7391)
  t732 = extract<23:16>(v7391)
  t733 = extract<15:8>(v7391)
  t734 = extract<63:56>(v7397)
  t735 = extract<55:48>(v7397)
  t736 = extract<47:40>(v7397)
  t737 = extract<39:32>(v7397)
  t738 = extract<31:24>(v7397)
  t739 = extract<23:16>(v7397)
  t740 = extract<15:8>(v7397)
  t741 = extract<63:56>(v7354)
  t742 = extract<55:48>(v7354)
  t743 = extract<47:40>(v7354)
  t744 = extract<39:32>(v7354)
  t745 = extract<31:24>(v7354)
  t746 = extract<23:16>(v7354)
  t747 = extract<15:8>(v7354)
  t748 = extract<63:56>(v7411)
  t749 = extract<55:48>(v7411)
  t750 = extract<47:40>(v7411)
  t751 = extract<39:32>(v7411)
  t752 = extract<31:24>(v7411)
  t753 = extract<23:16>(v7411)
  t754 = extract<15:8>(v7411)
  t755 = extract<63:56>(v7389)
  t756 = extract<55:48>(v7389)
  t757 = extract<47:40>(v7389)
  t758 = extract<39:32>(v7389)
  t759 = extract<31:24>(v7389)
  t760 = extract<23:16>(v7389)
  t761 = extract<15:8>(v7389)
  t762 = extract<63:56>(v7601)
  t763 = extract<55:48>(v7601)
  t764 = extract<47:40>(v7601)
  t765 = extract<39:32>(v7601)
  t766 = extract<31:24>(v7601)
  t767 = extract<23:16>(v7601)
  t768 = extract<15:8>(v7601)
  t769 = extract<63:56>(v7571)
  t770 = extract<55:48>(v7571)
  t771 = extract<47:40>(v7571)
  t772 = extract<39:32>(v7571)
  t773 = extract<31:24>(v7571)
  t774 = extract<23:16>(v7571)
  t775 = extract<15:8>(v7571)
  t776 = extract<63:56>(v7595)
  t777 = extract<55:48>(v7595)
  t778 = extract<47:40>(v7595)
  t779 = extract<39:32>(v7595)
  t780 = extract<31:24>(v7595)
  t781 = extract<23:16>(v7595)
  t782 = extract<15:8>(v7595)
  t783 = extract<63:56>(v7564)
  t784 = extract<55:48>(v7564)
  t785 = extract<47:40>(v7564)
  t786 = extract<39:32>(v7564)
  t787 = extract<31:24>(v7564)
  t788 = extract<23:16>(v7564)
  t789 = extract<15:8>(v7564)
  t790 = extract<63:56>(v7616)
  t791 = extract<55:48>(v7616)
  t792 = extract<47:40>(v7616)
  t793 = extract<39:32>(v7616)
  t794 = extract<31:24>(v7616)
  t795 = extract<23:16>(v7616)
  t796 = extract<15:8>(v7616)
  t797 = extract<63:56>(v7613)
  t798 = extract<55:48>(v7613)
  t799 = extract<47:40>(v7613)
  t800 = extract<39:32>(v7613)
  t801 = extract<31:24>(v7613)
  t802 = extract<23:16>(v7613)
  t803 = extract<15:8>(v7613)
  t804 = extract<63:56>(v7383)
  t805 = extract<55:48>(v7383)
  t806 = extract<47:40>(v7383)
  t807 = extract<39:32>(v7383)
  t808 = extract<31:24>(v7383)
  t809 = extract<23:16>(v7383)
  t810 = extract<15:8>(v7383)
  t811 = extract<63:56>(v7808)
  t812 = extract<55:48>(v7808)
  t813 = extract<47:40>(v7808)
  t814 = extract<39:32>(v7808)
  t815 = extract<31:24>(v7808)
  t816 = extract<23:16>(v7808)
  t817 = extract<15:8>(v7808)
  t818 = extract<63:56>(v7607)
  t819 = extract<55:48>(v7607)
  t820 = extract<47:40>(v7607)
  t821 = extract<39:32>(v7607)
  t822 = extract<31:24>(v7607)
  t823 = extract<23:16>(v7607)
  t824 = extract<15:8>(v7607)
  t825 = extract<63:56>(v7604)
  t826 = extract<55:48>(v7604)
  t827 = extract<47:40>(v7604)
  t828 = extract<39:32>(v7604)
  t829 = extract<31:24>(v7604)
  t830 = extract<23:16>(v7604)
  t831 = extract<15:8>(v7604)
  t832 = extract<63:56>(v7610)
  t833 = extract<55:48>(v7610)
  t834 = extract<47:40>(v7610)
  t835 = extract<39:32>(v7610)
  t836 = extract<31:24>(v7610)
  t837 = extract<23:16>(v7610)
  t838 = extract<15:8>(v7610)
  t839 = extract<63:56>(v7598)
  t840 = extract<55:48>(v7598)
  t841 = extract<47:40>(v7598)
  t842 = extract<39:32>(v7598)
  t843 = extract<31:24>(v7598)
  t844 = extract<23:16>(v7598)
  t845 = extract<15:8>(v7598)
  t846 = extract<63:56>(v8565)
  t847 = extract<55:48>(v8565)
  t848 = extract<47:40>(v8565)
  t849 = extract<39:32>(v8565)
  t850 = extract<31:24>(v8565)
  t851 = extract<23:16>(v8565)
  t852 = extract<15:8>(v8565)
  t853 = extract<63:56>(v8578)
  t854 = extract<55:48>(v8578)
  t855 = extract<47:40>(v8578)
  t856 = extract<39:32>(v8578)
  t857 = extract<31:24>(v8578)
  t858 = extract<23:16>(v8578)
  t859 = extract<15:8>(v8578)
  t860 = extract<63:56>(v8604)
  t861 = extract<55:48>(v8604)
  t862 = extract<47:40>(v8604)
  t863 = extract<39:32>(v8604)
  t864 = extract<31:24>(v8604)
  t865 = extract<23:16>(v8604)
  t866 = extract<15:8>(v8604)
  t867 = extract<63:56>(v8630)
  t868 = extract<55:48>(v8630)
  t869 = extract<47:40>(v8630)
  t870 = extract<39:32>(v8630)
  t871 = extract<31:24>(v8630)
  t872 = extract<23:16>(v8630)
  t873 = extract<15:8>(v8630)
  t874 = extract<63:56>(v8643)
  t875 = extract<55:48>(v8643)
  t876 = extract<47:40>(v8643)
  t877 = extract<39:32>(v8643)
  t878 = extract<31:24>(v8643)
  t879 = extract<23:16>(v8643)
  t880 = extract<15:8>(v8643)
  t881 = extract<63:56>(v8656)
  t882 = extract<55:48>(v8656)
  t883 = extract<47:40>(v8656)
  t884 = extract<39:32>(v8656)
  t885 = extract<31:24>(v8656)
  t886 = extract<23:16>(v8656)
  t887 = extract<15:8>(v8656)
  t888 = extract<63:56>(v8669)
  t889 = extract<55:48>(v8669)
  t890 = extract<47:40>(v8669)
  t891 = extract<39:32>(v8669)
  t892 = extract<31:24>(v8669)
  t893 = extract<23:16>(v8669)
  t894 = extract<15:8>(v8669)
  t895 = extract<63:56>(v8682)
  t896 = extract<55:48>(v8682)
  t897 = extract<47:40>(v8682)
  t898 = extract<39:32>(v8682)
  t899 = extract<31:24>(v8682)
  t900 = extract<23:16>(v8682)
  t901 = extract<15:8>(v8682)
  t902 = extract<63:56>(v8695)
  t903 = extract<55:48>(v8695)
  t904 = extract<47:40>(v8695)
  t905 = extract<39:32>(v8695)
  t906 = extract<31:24>(v8695)
  t907 = extract<23:16>(v8695)
  t908 = extract<15:8>(v8695)
  t909 = extract<63:56>(v8802)
  t910 = extract<55:48>(v8802)
  t911 = extract<47:40>(v8802)
  t912 = extract<39:32>(v8802)
  t913 = extract<31:24>(v8802)
  t914 = extract<23:16>(v8802)
  t915 = extract<15:8>(v8802)
  t916 = extract<31:0>(v8402)
  t917 = (v9246 - v9237)
  t918 = (extract<31:0>(v9255) + zext<?>(v9264))
  t919 = extract<63:56>(v9911)
  t920 = extract<55:48>(v9911)
  t921 = extract<47:40>(v9911)
  t922 = extract<39:32>(v9911)
  t923 = extract<31:24>(v9911)
  t924 = extract<23:16>(v9911)
  t925 = extract<15:8>(v9911)
  t926 = extract<63:56>(v10232)
  t927 = extract<55:48>(v10232)
  t928 = extract<47:40>(v10232)
  t929 = extract<39:32>(v10232)
  t930 = extract<31:24>(v10232)
  t931 = extract<23:16>(v10232)
  t932 = extract<15:8>(v10232)
  t933 = (v10327 - v10334)
  t934 = (extract<31:0>(v10363) & extract<31:0>(v10274))
  t935 = extract<63:56>(v10366)
  t936 = extract<55:48>(v10366)
  t937 = extract<47:40>(v10366)
  t938 = extract<39:32>(v10366)
  t939 = extract<31:24>(v10365)
  t940 = extract<23:16>(v10365)
  t941 = extract<15:8>(v10365)
  t942 = extract<63:56>(v10854)
  t943 = extract<55:48>(v10854)
  t944 = extract<47:40>(v10854)
  t945 = extract<39:32>(v10854)
  t946 = extract<31:24>(v10854)
  t947 = extract<23:16>(v10854)
  t948 = extract<15:8>(v10854)
  t949 = extract<63:56>(v11272)
  t950 = extract<55:48>(v11272)
  t951 = extract<47:40>(v11272)
  t952 = extract<39:32>(v11272)
  t953 = extract<31:24>(v11272)
  t954 = extract<23:16>(v11272)
  t955 = extract<15:8>(v11272)
  t956 = extract<31:0>(v11119)
  t957 = (extract<31:0>(v11792) & 0x1)
  t958 = extract<63:56>(v11923)
  t959 = extract<55:48>(v11923)
  t960 = extract<47:40>(v11923)
  t961 = extract<39:32>(v11923)
  t962 = extract<31:24>(v11922)
  t963 = extract<23:16>(v11922)
  t964 = extract<15:8>(v11922)
  t965 = extract<63:56>(v11947)
  t966 = extract<55:48>(v11947)
  t967 = extract<47:40>(v11947)
  t968 = extract<39:32>(v11947)
  t969 = extract<31:24>(v11947)
  t970 = extract<23:16>(v11947)
  t971 = extract<15:8>(v11947)
  t972 = extract<63:56>(v12526)
  t973 = extract<55:48>(v12526)
  t974 = extract<47:40>(v12526)
  t975 = extract<39:32>(v12526)
  t976 = extract<31:24>(v12526)
  t977 = extract<23:16>(v12526)
  t978 = extract<15:8>(v12526)
  t979 = extract<63:56>(v12135)
  t980 = extract<55:48>(v12135)
  t981 = extract<47:40>(v12135)
  t982 = extract<39:32>(v12135)
  t983 = extract<31:24>(v12135)
  t984 = extract<23:16>(v12135)
  t985 = extract<15:8>(v12135)
  t986 = extract<63:56>(v12258)
  t987 = extract<55:48>(v12258)
  t988 = extract<47:40>(v12258)
  t989 = extract<39:32>(v12258)
  t990 = extract<31:24>(v12258)
  t991 = extract<23:16>(v12258)
  t992 = extract<15:8>(v12258)
  t993 = extract<63:56>(v12382)
  t994 = extract<55:48>(v12382)
  t995 = extract<47:40>(v12382)
  t996 = extract<39:32>(v12382)
  t997 = extract<31:24>(v12382)
  t998 = extract<23:16>(v12382)
  t999 = extract<15:8>(v12382)
  t1000 = extract<63:56>(v12463)
  t1001 = extract<55:48>(v12463)
  t1002 = extract<47:40>(v12463)
  t1003 = extract<39:32>(v12463)
  t1004 = extract<31:24>(v12463)
  t1005 = extract<23:16>(v12463)
  t1006 = extract<15:8>(v12463)
  t1007 = extract<63:56>(v12629)
  t1008 = extract<55:48>(v12629)
  t1009 = extract<47:40>(v12629)
  t1010 = extract<39:32>(v12629)
  t1011 = extract<31:24>(v12629)
  t1012 = extract<23:16>(v12629)
  t1013 = extract<15:8>(v12629)
  t1014 = extract<63:56>(v12886)
  t1015 = extract<55:48>(v12886)
  t1016 = extract<47:40>(v12886)
  t1017 = extract<39:32>(v12886)
  t1018 = extract<31:24>(v12886)
  t1019 = extract<23:16>(v12886)
  t1020 = extract<15:8>(v12886)
  t1021 = (0x1 | v11922)
  t1022 = extract<63:56>(v13071)
  t1023 = extract<55:48>(v13071)
  t1024 = extract<47:40>(v13071)
  t1025 = extract<39:32>(v13071)
  t1026 = extract<31:24>(v13071)
  t1027 = extract<23:16>(v13071)
  t1028 = extract<15:8>(v13071)
  t1029 = extract<63:56>(v13079)
  t1030 = extract<55:48>(v13079)
  t1031 = extract<47:40>(v13079)
  t1032 = extract<39:32>(v13079)
  t1033 = extract<31:24>(v13079)
  t1034 = extract<23:16>(v13079)
  t1035 = extract<15:8>(v13079)
  t1036 = extract<63:56>(v13201)
  t1037 = extract<55:48>(v13201)
  t1038 = extract<47:40>(v13201)
  t1039 = extract<39:32>(v13201)
  t1040 = extract<31:24>(v13201)
  t1041 = extract<23:16>(v13201)
  t1042 = extract<15:8>(v13201)
  t1043 = concat(v13099, v13100, v13101, v13102, v13103, v13104, v13105, v13106, v13088, v13089, v13090, v13091, v13092, v13093, v13094, v13095)
  t1044 = extract<63:56>(v13509)
  t1045 = extract<55:48>(v13509)
  t1046 = extract<47:40>(v13509)
  t1047 = extract<39:32>(v13509)
  t1048 = extract<31:24>(v13509)
  t1049 = extract<23:16>(v13509)
  t1050 = extract<15:8>(v13509)
  t1051 = extract<63:56>(v13513)
  t1052 = extract<55:48>(v13513)
  t1053 = extract<47:40>(v13513)
  t1054 = extract<39:32>(v13513)
  t1055 = extract<31:24>(v13513)
  t1056 = extract<23:16>(v13513)
  t1057 = extract<15:8>(v13513)
  t1058 = extract<63:56>(v13533)
  t1059 = extract<55:48>(v13533)
  t1060 = extract<47:40>(v13533)
  t1061 = extract<39:32>(v13533)
  t1062 = extract<31:24>(v13533)
  t1063 = extract<23:16>(v13533)
  t1064 = extract<15:8>(v13533)
  t1065 = extract<63:56>(v13523)
  t1066 = extract<55:48>(v13523)
  t1067 = extract<47:40>(v13523)
  t1068 = extract<39:32>(v13523)
  t1069 = extract<31:24>(v13523)
  t1070 = extract<23:16>(v13523)
  t1071 = extract<15:8>(v13523)
  t1072 = extract<63:56>(v13529)
  t1073 = extract<55:48>(v13529)
  t1074 = extract<47:40>(v13529)
  t1075 = extract<39:32>(v13529)
  t1076 = extract<31:24>(v13529)
  t1077 = extract<23:16>(v13529)
  t1078 = extract<15:8>(v13529)
  t1079 = extract<63:56>(v13487)
  t1080 = extract<55:48>(v13487)
  t1081 = extract<47:40>(v13487)
  t1082 = extract<39:32>(v13487)
  t1083 = extract<31:24>(v13487)
  t1084 = extract<23:16>(v13487)
  t1085 = extract<15:8>(v13487)
  t1086 = extract<63:56>(v13543)
  t1087 = extract<55:48>(v13543)
  t1088 = extract<47:40>(v13543)
  t1089 = extract<39:32>(v13543)
  t1090 = extract<31:24>(v13543)
  t1091 = extract<23:16>(v13543)
  t1092 = extract<15:8>(v13543)
  t1093 = extract<63:56>(v13521)
  t1094 = extract<55:48>(v13521)
  t1095 = extract<47:40>(v13521)
  t1096 = extract<39:32>(v13521)
  t1097 = extract<31:24>(v13521)
  t1098 = extract<23:16>(v13521)
  t1099 = extract<15:8>(v13521)
  t1100 = extract<63:56>(v13672)
  t1101 = extract<55:48>(v13672)
  t1102 = extract<47:40>(v13672)
  t1103 = extract<39:32>(v13672)
  t1104 = extract<31:24>(v13672)
  t1105 = extract<23:16>(v13672)
  t1106 = extract<15:8>(v13672)
  t1107 = extract<63:56>(v13717)
  t1108 = extract<55:48>(v13717)
  t1109 = extract<47:40>(v13717)
  t1110 = extract<39:32>(v13717)
  t1111 = extract<31:24>(v13717)
  t1112 = extract<23:16>(v13717)
  t1113 = extract<15:8>(v13717)
  t1114 = extract<31:0>(v13823)
  t1115 = -(v13794)
  t1116 = extract<63:56>(v13794)
  t1117 = extract<55:48>(v13794)
  t1118 = extract<47:40>(v13794)
  t1119 = extract<39:32>(v13794)
  t1120 = extract<31:24>(v13794)
  t1121 = extract<23:16>(v13794)
  t1122 = extract<15:8>(v13794)
  t1123 = -(v13859)
  t1124 = extract<63:56>(v13515)
  t1125 = extract<55:48>(v13515)
  t1126 = extract<47:40>(v13515)
  t1127 = extract<39:32>(v13515)
  t1128 = extract<31:24>(v13515)
  t1129 = extract<23:16>(v13515)
  t1130 = extract<15:8>(v13515)
  t1131 = extract<7:0>(v13940)
  t1132 = (0x2 * extract<7:0>(v13940))
  t1133 = (0x3 * extract<7:0>(v13940))
  t1134 = (0x4 * extract<7:0>(v13940))
  t1135 = (0x5 * extract<7:0>(v13940))
  t1136 = (0x6 * extract<7:0>(v13940))
  t1137 = (0x7 * extract<7:0>(v13940))
  t1138 = (0x8 * extract<7:0>(v13940))
  t1139 = (0x9 * extract<7:0>(v13940))
  t1140 = (0xa * extract<7:0>(v13940))
  t1141 = (0xb * extract<7:0>(v13940))
  t1142 = (0xc * extract<7:0>(v13940))
  t1143 = (0xd * extract<7:0>(v13940))
  t1144 = (0xe * extract<7:0>(v13940))
  t1145 = (0xf * extract<7:0>(v13940))
  t1146 = (0x10 * extract<7:0>(v13940))
  t1147 = (0x11 * extract<7:0>(v13940))
  t1148 = (0x12 * extract<7:0>(v13940))
  t1149 = (0x13 * extract<7:0>(v13940))
  t1150 = (0x14 * extract<7:0>(v13940))
  t1151 = (0x15 * extract<7:0>(v13940))
  t1152 = (0x16 * extract<7:0>(v13940))
  t1153 = (0x17 * extract<7:0>(v13940))
  t1154 = (0x18 * extract<7:0>(v13940))
  t1155 = (0x19 * extract<7:0>(v13940))
  t1156 = (0x1a * extract<7:0>(v13940))
  t1157 = (0x1b * extract<7:0>(v13940))
  t1158 = (0x1c * extract<7:0>(v13940))
  t1159 = (0x1d * extract<7:0>(v13940))
  t1160 = (0x1e * extract<7:0>(v13940))
  t1161 = (0x1f * extract<7:0>(v13940))
  t1162 = (0x20 * extract<7:0>(v13940))
  t1163 = (0x21 * extract<7:0>(v13940))
  t1164 = (0x22 * extract<7:0>(v13940))
  t1165 = (0x23 * extract<7:0>(v13940))
  t1166 = (0x24 * extract<7:0>(v13940))
  t1167 = (0x25 * extract<7:0>(v13940))
  t1168 = (0x26 * extract<7:0>(v13940))
  t1169 = (0x27 * extract<7:0>(v13940))
  t1170 = (0x28 * extract<7:0>(v13940))
  t1171 = (0x29 * extract<7:0>(v13940))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812caddc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180536fb1: mov rbp, rsp
    rbp = v2791;

    // 0x180536fbb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180536fc3: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x180536fdf: mov rdx, rax
    rdx = v2826;

    // 0x180536ffc: mov rdi, rsi
    rdi = v2859;

    // 0x180537019: mov r9, rsi
    r9 = v2897;

    // 0x180537048: mov r13, rsi
    r13 = v2948;

    // 0x180537065: or rsi, rbx
    rsi = v2929;

    // 0x180537097: mov r11, rcx
    r11 = v3016;

    // 0x1805370a1: imul r8, qword ptr [r12 + 0xa0]
    r8 = t1;

    // 0x1805370b9: add rcx, r8
    rcx = t2;

    // 0x1805370bc: mov rdi, rcx
    rdi = v3054;

    // 0x1805370c6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805370d1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180537104: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180537110: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18053711c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180537128: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180537137: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x18053713f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18053714e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180537156: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180537165: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1805371c2: mov rdi, rdx
    rdi = v2830;

    // 0x1805371e9: mov rdi, r9
    rdi = v2899;

    // 0x1805371ec: or rdi, r12
    rdi = v3366;

    // 0x1805371ef: imul r8, rdi
    r8 = v3339;

    // 0x18053722b: imul r8, rdi
    r8 = v3429;

    // 0x180537254: mov rdi, r14
    rdi = v3205;

    // 0x180537257: sub rdi, rax
    rdi = t3;

    // 0x18053725a: add rdi, rdx
    rdi = t4;

    // 0x180537267: add rdx, rdi
    rdx = t5;

    // 0x18053726a: imul rdx, r13
    rdx = v3519;

    // 0x18053726e: mov rdi, r14
    rdi = v3205;

    // 0x180537271: shr rdi, 0x26
    rdi = t6;

    // 0x180537275: lea rsi, [r14 + 8]
    rsi = t7;

    // 0x180537283: and rsi, r8
    rsi = t8;

    // 0x18053728a: adc edi, 0
    rdi = t9;

    // 0x18053728d: shl rdi, 0x26
    rdi = t10;

    // 0x180537291: sub rsi, rax
    rsi = t11;

    // 0x180537294: add rsi, rdi
    rsi = t12;

    // 0x180537297: sub rsi, rdx
    rsi = t13;

    // 0x18053729e: add rsi, rdx
    rsi = v3527;

    // 0x1805372a1: mov rdx, r10
    rdx = v2813;

    // 0x1805372d4: imul rdi, r13
    rdi = v3640;

    // 0x1805372f0: add r14, rdi
    r14 = v3665;

    // 0x1805372f3: mov rax, r9
    rax = v3397;

    // 0x1805372f6: sub rax, rcx
    rax = t14;

    // 0x1805372fd: add rax, rcx
    rax = v3220;

    // 0x18053730e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3222;

    // 0x180537315: mov rdi, rdx
    rdi = v3745;

    // 0x180537318: xor rdi, rax
    rdi = t15;

    // 0x18053731b: imul rdi, rax
    rdi = t16;

    // 0x18053731f: mov rcx, rdi
    rcx = v3756;

    // 0x180537322: shr rcx, 0x3c
    rcx = t17;

    // 0x180537326: mov r11, rdi
    r11 = v3756;

    // 0x180537329: shr r11, 0x20
    r11 = t18;

    // 0x18053732d: shr r11, cl
    r11 = t19;

    // 0x18053733a: mov r9, rdx
    r9 = v3745;

    // 0x18053733d: mov r10, rdx
    r10 = v3745;

    // 0x180537340: xor r9, r8
    r9 = t20;

    // 0x180537343: imul r9, r8
    r9 = t21;

    // 0x180537347: mov rcx, r9
    rcx = v3798;

    // 0x18053734a: shr rcx, 0x3c
    rcx = t22;

    // 0x18053734e: mov rdx, r9
    rdx = v3798;

    // 0x180537351: shr rdx, 0x20
    rdx = t23;

    // 0x180537355: shr rdx, cl
    rdx = t24;

    // 0x180537358: xor r11, rdi
    r11 = t25;

    // 0x18053735b: imul r11, rax
    r11 = t26;

    // 0x18053735f: xor rdx, r9
    rdx = t27;

    // 0x180537362: imul rdx, r8
    rdx = t28;

    // 0x180537370: mov rdi, r10
    rdi = v3789;

    // 0x180537373: xor rdi, rax
    rdi = t29;

    // 0x180537376: imul rdi, rax
    rdi = t30;

    // 0x18053737a: mov rcx, rdi
    rcx = v3860;

    // 0x18053737d: shr rcx, 0x3c
    rcx = t31;

    // 0x180537381: mov r8, rdi
    r8 = v3860;

    // 0x180537384: shr r8, 0x20
    r8 = t32;

    // 0x180537388: shr r8, cl
    r8 = t33;

    // 0x18053738b: xor r8, rdi
    r8 = t34;

    // 0x18053738e: imul r8, rax
    r8 = t35;

    // 0x180537392: lea rax, [rsi + rbp]
    rax = t36;

    // 0x180537396: add rax, -0xf8
    rax = t37;

    // 0x1805373a0: neg rsi
    rsi = t38;

    // 0x1805373cb: mov r14, r12
    r14 = v3364;

    // 0x1805373ce: xor r11, rdx
    r11 = t39;

    // 0x1805373df: add rax, r11
    rax = t40;

    // 0x1805373e2: xor r8, rdx
    r8 = t41;

    // 0x1805373f6: sete sil
    rsi = t42;

    // 0x180537408: mov r8, r10
    r8 = v3789;

    // 0x18053740b: xor r8, rdi
    r8 = t43;

    // 0x18053740e: imul r8, rdi
    r8 = t44;

    // 0x180537412: mov rcx, r8
    rcx = v4056;

    // 0x180537415: shr rcx, 0x3c
    rcx = t45;

    // 0x180537419: mov r9, r8
    r9 = v4056;

    // 0x18053741c: shr r9, 0x20
    r9 = t46;

    // 0x180537420: shr r9, cl
    r9 = t47;

    // 0x180537423: xor r9, r8
    r9 = t48;

    // 0x180537426: imul r9, rdi
    r9 = t49;

    // 0x18053742a: xor r9, rdx
    r9 = t50;

    // 0x18053743c: sete dil
    rdi = t51;

    // 0x180537440: mov r11, rdi
    r11 = v4120;

    // 0x180537458: mov r8, r10
    r8 = v3789;

    // 0x18053745b: xor r8, rdi
    r8 = t52;

    // 0x18053745e: imul r8, rdi
    r8 = t53;

    // 0x180537462: mov rcx, r8
    rcx = v4150;

    // 0x180537465: shr rcx, 0x3c
    rcx = t54;

    // 0x180537469: mov r9, r8
    r9 = v4150;

    // 0x18053746c: shr r9, 0x20
    r9 = t55;

    // 0x180537470: shr r9, cl
    r9 = t56;

    // 0x180537473: xor r9, r8
    r9 = t57;

    // 0x180537476: imul r9, rdi
    r9 = t58;

    // 0x18053747a: xor r9, rdx
    r9 = t59;

    // 0x18053747d: mov ebx, r11d
    rbx = t60;

    // 0x180537480: and bl, sil
    rbx = t61;

    // 0x180537492: sete dl
    rdx = t62;

    // 0x180537495: mov r11d, edx
    r11 = t63;

    // 0x1805374ac: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3235;

    // 0x1805374b3: mov r8, r12
    r8 = v4242;

    // 0x1805374b6: xor r8, rdi
    r8 = v4240;

    // 0x1805374bd: mov rcx, r8
    rcx = v4253;

    // 0x1805374c4: mov rdx, r8
    rdx = v4253;

    // 0x1805374cb: shr rdx, cl
    rdx = v4268;

    // 0x1805374df: mov r8, r12
    r8 = v4242;

    // 0x1805374e2: xor r8, rdi
    r8 = v4293;

    // 0x1805374e9: mov rcx, r8
    rcx = v4304;

    // 0x1805374f0: mov r9, r8
    r9 = v4304;

    // 0x18053751b: mov r9, r12
    r9 = v4242;

    // 0x18053751e: xor r9, rdi
    r9 = v4360;

    // 0x180537525: mov rcx, r9
    rcx = v4371;

    // 0x18053752c: mov r10, r9
    r10 = v4371;

    // 0x18053754d: movzx edi, bl
    rdi = t64;

    // 0x180537550: and edi, r11d
    rdi = t65;

    // 0x18053755a: imul rax, rdi
    rax = t66;

    // 0x180537575: sub rdi, rax
    rdi = t67;

    // 0x180537583: imul rdi, r9
    rdi = v4476;

    // 0x180537597: mov r9, r12
    r9 = v4242;

    // 0x18053759a: xor r9, r8
    r9 = v4510;

    // 0x1805375a1: mov rcx, r9
    rcx = v4521;

    // 0x1805375a8: mov r10, r9
    r10 = v4521;

    // 0x1805375dd: mov r9, r12
    r9 = v4242;

    // 0x1805375e0: xor r9, r8
    r9 = v4594;

    // 0x1805375e7: mov rcx, r9
    rcx = v4605;

    // 0x1805375ee: mov r10, r9
    r10 = v4605;

    // 0x180537602: add rdi, rax
    rdi = t68;

    // 0x180537605: sub r10, rdi
    r10 = t69;

    // 0x180537612: add rcx, r10
    rcx = t70;

    // 0x180537626: mov r10, rcx
    r10 = v4698;

    // 0x180537633: mov r9, qword ptr [rbp - 0x90]
    r9 = v3397;

    // 0x18053763a: mov rdx, r9
    rdx = v4706;

    // 0x18053763d: xor rdx, rax
    rdx = v4704;

    // 0x180537644: mov rcx, rdx
    rcx = v4717;

    // 0x18053764b: mov r8, rdx
    r8 = v4717;

    // 0x180537655: add r10, rdi
    r10 = v4652;

    // 0x180537658: mov r11, r10
    r11 = v4746;

    // 0x18053766c: mov rdi, r9
    rdi = v4706;

    // 0x18053766f: mov r10, r9
    r10 = v4706;

    // 0x180537672: xor rdi, rdx
    rdi = v4767;

    // 0x180537679: mov rcx, rdi
    rcx = v4780;

    // 0x180537680: mov rax, rdi
    rax = v4780;

    // 0x1805376ab: mov r8, r9
    r8 = v4706;

    // 0x1805376ae: xor r8, rdi
    r8 = v4836;

    // 0x1805376b5: mov rcx, r8
    rcx = v4847;

    // 0x1805376bc: mov r9, r8
    r9 = v4847;

    // 0x1805376e9: mov r13, r15
    r13 = v2815;

    // 0x1805376f3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2929;

    // 0x180537704: mov r15, r11
    r15 = v4754;

    // 0x180537707: sub r9, r11
    r9 = t71;

    // 0x180537718: mov rbx, r9
    rbx = v4965;

    // 0x18053772b: mov r11, r10
    r11 = v4771;

    // 0x18053772e: mov r9, r10
    r9 = v4771;

    // 0x180537731: xor r9, rdi
    r9 = v4980;

    // 0x180537738: mov rcx, r9
    rcx = v4993;

    // 0x18053773f: mov r10, r9
    r10 = v4993;

    // 0x180537769: mov r8, rdi
    r8 = v5064;

    // 0x180537776: mov r9, r11
    r9 = v4982;

    // 0x180537779: xor r9, rdi
    r9 = v5068;

    // 0x180537780: mov rcx, r9
    rcx = v5079;

    // 0x180537787: mov r10, r9
    r10 = v5079;

    // 0x1805377a5: sub r10, r15
    r10 = t72;

    // 0x1805377a8: mov r8, r15
    r8 = v4942;

    // 0x1805377b2: mov rdi, rbx
    rdi = v4969;

    // 0x1805377bc: sub r10, rbx
    r10 = v5146;

    // 0x1805377c9: add r11, r10
    r11 = t73;

    // 0x1805377d6: mov r9, r12
    r9 = v4242;

    // 0x1805377d9: xor r9, rax
    r9 = v5198;

    // 0x1805377e0: mov rcx, r9
    rcx = v5209;

    // 0x1805377e7: mov rdx, r9
    rdx = v5209;

    // 0x1805377fb: mov rbx, r12
    rbx = v4242;

    // 0x1805377fe: xor rbx, r10
    rbx = v5238;

    // 0x180537805: mov rcx, rbx
    rcx = v5249;

    // 0x18053780c: mov r15, rbx
    r15 = v5249;

    // 0x18053783e: mov r10, r12
    r10 = v4242;

    // 0x180537841: xor r10, r9
    r10 = v5316;

    // 0x180537848: mov rcx, r10
    rcx = v5327;

    // 0x18053784f: mov rbx, r10
    rbx = v5327;

    // 0x180537878: mov rsi, r14
    rsi = v3988;

    // 0x180537889: add r15, r8
    r15 = v5154;

    // 0x180537896: mov r9, r10
    r9 = v5419;

    // 0x180537899: sub r9, r15
    r9 = t74;

    // 0x1805378ad: sete r8b
    r8 = t75;

    // 0x1805378bb: mov r14, r12
    r14 = v4242;

    // 0x1805378be: mov rax, r12
    rax = v4242;

    // 0x1805378c1: xor rax, rbx
    rax = v5457;

    // 0x1805378c8: mov rcx, rax
    rcx = v5470;

    // 0x1805378cf: mov r12, rax
    r12 = v5470;

    // 0x1805378e0: and r8b, sil
    r8 = t75;

    // 0x1805378ff: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3460;

    // 0x180537915: mov r12, r14
    r12 = v5459;

    // 0x180537918: xor r12, rax
    r12 = v5549;

    // 0x18053791f: mov rcx, r12
    rcx = v5560;

    // 0x180537926: mov rbx, r12
    rbx = v5560;

    // 0x180537930: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3902;

    // 0x180537934: mov r13, qword ptr [rbp - 0x138]
    r13 = v3929;

    // 0x180537944: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3724;

    // 0x180537948: mov r13, qword ptr [rbp - 0x28]
    r13 = v3946;

    // 0x18053794c: mov r14, qword ptr [rbp - 0x130]
    r14 = v3973;

    // 0x180537961: mov rax, rbx
    rax = v5634;

    // 0x180537964: sub rax, qword ptr [rbp - 0x100]
    rax = t76;

    // 0x18053796b: sub rax, qword ptr [rbp - 0x108]
    rax = v5643;

    // 0x180537972: sub rax, r11
    rax = v5651;

    // 0x180537975: sub rax, r9
    rax = v5659;

    // 0x180537982: add rcx, rax
    rcx = t77;

    // 0x18053798b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3075;

    // 0x180537992: add r15, r8
    r15 = t78;

    // 0x180537995: add r15, r9
    r15 = v5696;

    // 0x1805379a2: add rax, r15
    rax = t79;

    // 0x1805379a9: mov r12, rdi
    r12 = v5687;

    // 0x1805379b0: add rax, rcx
    rax = v5714;

    // 0x1805379b3: mov r13, rax
    r13 = v5739;

    // 0x1805379c4: mov r14, qword ptr [rbp - 0x158]
    r14 = v3114;

    // 0x1805379ce: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3285;

    // 0x1805379dc: or rcx, rax
    rcx = v5773;

    // 0x1805379e2: mov r9, qword ptr [rbp - 0x48]
    r9 = v3101;

    // 0x1805379e6: mov rdi, r9
    rdi = v5801;

    // 0x1805379ec: mov rax, qword ptr [rbp - 0x118]
    rax = v2815;

    // 0x180537a00: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2950;

    // 0x180537a13: mov eax, dword ptr [rbp - 0x9c]
    rax = t80;

    // 0x180537a19: and al, byte ptr [rbp - 2]
    rax = t81;

    // 0x180537a1c: movzx edx, al
    rdx = t82;

    // 0x180537a1f: mov rax, qword ptr [rbp - 0x140]
    rax = v4120;

    // 0x180537a26: and eax, edx
    rax = t83;

    // 0x180537a28: or eax, r15d
    rax = t84;

    // 0x180537a2b: or eax, r12d
    rax = t84;

    // 0x180537a2e: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4680;

    // 0x180537a35: or eax, r12d
    rax = t84;

    // 0x180537a38: or eax, dword ptr [rbp - 0x20]
    rax = t84;

    // 0x180537a3b: imul rdi, rax
    rdi = t85;

    // 0x180537a3f: mov r15, rax
    r15 = v5909;

    // 0x180537a42: mul r14
    rax = t86;
    rdx = t87;

    // 0x180537a45: add rdx, rdi
    rdx = t88;

    // 0x180537a48: add rax, rcx
    rax = t89;

    // 0x180537a4b: adc rdx, r9
    rdx = t90;

    // 0x180537a4e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x180537a60: mov r9, qword ptr [rbp - 0x58]
    r9 = v3298;

    // 0x180537a64: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3140;

    // 0x180537a68: sub rdx, r9
    rdx = v5988;

    // 0x180537a6b: mov rax, qword ptr [rbp - 0x78]
    rax = v3127;

    // 0x180537a6f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3259;

    // 0x180537a73: sbb rax, rdi
    rax = v5998;

    // 0x180537a7a: mov rcx, rax
    rcx = v6010;

    // 0x180537a7d: mov rax, r15
    rax = v5920;

    // 0x180537a83: add rdx, rcx
    rdx = v6014;

    // 0x180537a86: add rax, r9
    rax = v5986;

    // 0x180537a94: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3397;

    // 0x180537a9b: mov rdx, rcx
    rdx = v6069;

    // 0x180537aae: mov rax, rsi
    rax = v5545;

    // 0x180537ab1: sub rax, rcx
    rax = v6090;

    // 0x180537ab4: mov r13, rcx
    r13 = v6069;

    // 0x180537aba: mov r14, qword ptr [rbp - 0x88]
    r14 = v3153;

    // 0x180537ac1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3205;

    // 0x180537ac8: sub r14, r15
    r14 = t91;

    // 0x180537add: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2969;

    // 0x180537ae4: or rdi, rcx
    rdi = v6134;

    // 0x180537ae7: or rdi, r12
    rdi = v5900;

    // 0x180537aee: mov rcx, rdi
    rcx = v6161;

    // 0x180537af9: mov rdi, r13
    rdi = v6100;

    // 0x180537b13: sub rax, r15
    rax = t92;

    // 0x180537b16: add rax, rsi
    rax = v6248;

    // 0x180537b19: sub rax, rcx
    rax = v6256;

    // 0x180537b1c: mov rdi, r14
    rdi = v6113;

    // 0x180537b1f: sub rdi, rcx
    rdi = v6272;

    // 0x180537b22: add rcx, r15
    rcx = v6111;

    // 0x180537b25: mov r14, qword ptr [rbp - 0x128]
    r14 = v4952;

    // 0x180537b30: add rcx, rax
    rcx = v6282;

    // 0x180537b37: sub rdi, rax
    rdi = v6274;

    // 0x180537b3a: mov rcx, r8
    rcx = v5694;

    // 0x180537b44: mov rax, rcx
    rax = v6325;

    // 0x180537b47: mov r8, rcx
    r8 = v6325;

    // 0x180537b57: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5431;

    // 0x180537b61: or cl, byte ptr [rbp - 0x70]
    rcx = t93;

    // 0x180537b64: mov bl, byte ptr [rbp - 0x40]
    rbx = t94;

    // 0x180537b67: or bl, byte ptr [rbp - 0x50]
    rbx = t95;

    // 0x180537b6a: or bl, cl
    rbx = t96;

    // 0x180537b72: movzx ecx, bl
    rcx = t97;

    // 0x180537b79: imul r9, rcx
    r9 = t98;

    // 0x180537b81: sub rax, r9
    rax = t99;

    // 0x180537b8e: add rcx, rax
    rcx = t100;

    // 0x180537b91: mov r9, rcx
    r9 = v6441;

    // 0x180537ba9: add rbx, qword ptr [rbp - 0x80]
    rbx = t101;

    // 0x180537bb4: mov r8, qword ptr [rbp - 0x150]
    r8 = v4432;

    // 0x180537bbb: imul r10, r8
    r10 = t102;

    // 0x180537bc9: add rax, r10
    rax = t103;

    // 0x180537bcc: imul rax, qword ptr [rbp - 0x148]
    rax = v6504;

    // 0x180537bd8: imul rbx, r8
    rbx = t104;

    // 0x180537be6: imul r8, r15
    r8 = t105;

    // 0x180537bea: sub r10, rax
    r10 = t106;

    // 0x180537bf7: lea rax, [r10 + r11]
    rax = t107;

    // 0x180537c03: sub r10, rax
    r10 = v6537;

    // 0x180537c10: add rax, r10
    rax = t108;

    // 0x180537c1b: sub r10, rax
    r10 = v6564;

    // 0x180537c1e: add r11, r10
    r11 = t109;

    // 0x180537c21: mov rax, qword ptr [rbp - 0x20]
    rax = v5110;

    // 0x180537c29: sub r10, r11
    r10 = v6597;

    // 0x180537c2c: add r15, r10
    r15 = t110;

    // 0x180537c2f: mov rcx, r13
    rcx = v6364;

    // 0x180537c36: sub r10, r15
    r10 = v6619;

    // 0x180537c43: add r13, r10
    r13 = t111;

    // 0x180537c46: mov r10, qword ptr [rbp - 0x28]
    r10 = v5687;

    // 0x180537c56: or r10, rcx
    r10 = v6635;

    // 0x180537c59: mov rsi, r10
    rsi = v6680;

    // 0x180537c5c: or rsi, rax
    rsi = v6613;

    // 0x180537c5f: mov rax, rdi
    rax = v6315;

    // 0x180537c66: add rax, qword ptr [rbp - 0x68]
    rax = v6296;

    // 0x180537c6a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x180537c75: mov rax, qword ptr [rbp - 0x168]
    rax = v3179;

    // 0x180537c7c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5593;

    // 0x180537c80: sub rax, rcx
    rax = v6723;

    // 0x180537c83: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6121;

    // 0x180537c94: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6161;

    // 0x180537c9f: or r12, rsi
    r12 = v6689;

    // 0x180537ca6: add r12, rcx
    r12 = v6725;

    // 0x180537cad: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3192;

    // 0x180537cb4: sub rcx, qword ptr [rbp - 0x188]
    rcx = t112;

    // 0x180537cc5: add rcx, rax
    rcx = t113;

    // 0x180537cc8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2840;

    // 0x180537ccf: add rax, qword ptr [rbp - 0xd0]
    rax = t114;

    // 0x180537cd6: sub rax, qword ptr [rbp - 0x160]
    rax = t115;

    // 0x180537cdd: mov r12, rdx
    r12 = v6746;

    // 0x180537ce4: sub rax, r12
    rax = v6822;

    // 0x180537ce7: sub rcx, r12
    rcx = v6804;

    // 0x180537cea: add r12, qword ptr [rbp - 0x170]
    r12 = v3016;

    // 0x180537cf5: sub rcx, rax
    rcx = v6844;

    // 0x180537cf8: add r12, rax
    r12 = v6852;

    // 0x180537cff: add r12, rcx
    r12 = v6872;

    // 0x180537d09: mov rax, qword ptr [rbp - 0x198]
    rax = v3088;

    // 0x180537d10: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3207;

    // 0x180537d17: sub rdi, rax
    rdi = t116;

    // 0x180537d1e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3222;

    // 0x180537d25: sub rcx, rax
    rcx = t117;

    // 0x180537d28: lea r12, [rdx + rax]
    r12 = v6903;

    // 0x180537d2c: sub rcx, rdx
    rcx = v6921;

    // 0x180537d2f: mov rax, rdi
    rax = v6907;

    // 0x180537d32: sub rax, rdx
    rax = v6939;

    // 0x180537d39: add r12, rcx
    r12 = v6929;

    // 0x180537d3c: sub rax, rcx
    rax = v6941;

    // 0x180537d43: add rax, r12
    rax = v6953;

    // 0x180537d4d: or r10, qword ptr [rbp - 0x10]
    r10 = v6134;

    // 0x180537d51: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2969;

    // 0x180537d58: or rcx, r14
    rcx = v6290;

    // 0x180537d5b: or rcx, qword ptr [rbp - 0xa8]
    rcx = v4680;

    // 0x180537d62: or rcx, r10
    rcx = v6992;

    // 0x180537d65: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5110;

    // 0x180537d69: or rcx, rsi
    rcx = v7022;

    // 0x180537d74: mov rax, qword ptr [rbp - 0x190]
    rax = v3054;

    // 0x180537d7b: sub rax, rcx
    rax = v7035;

    // 0x180537d85: or r10, qword ptr [rbp - 0xe0]
    r10 = v2897;

    // 0x180537d8c: or r10, rsi
    r10 = v7056;

    // 0x180537d8f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3235;

    // 0x180537d96: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3397;

    // 0x180537d9d: sub rax, rcx
    rax = v7070;

    // 0x180537da4: add r10, rcx
    r10 = v7072;

    // 0x180537dae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3285;

    // 0x180537db5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6416;

    // 0x180537db9: add rcx, rax
    rcx = t118;

    // 0x180537dbc: mov rax, qword ptr [rbp - 0x40]
    rax = v6661;

    // 0x180537dc0: add rax, rcx
    rax = v7109;

    // 0x180537dca: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3272;

    // 0x180537dd1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6403;

    // 0x180537dd5: imul rcx, rax
    rcx = t119;

    // 0x180537dd9: sub rax, rcx
    rax = t120;

    // 0x180537de3: mov rax, qword ptr [rbp - 0x18]
    rax = v5773;

    // 0x180537de7: add rax, rbx
    rax = t121;

    // 0x180537dea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6451;

    // 0x180537dee: sub rdx, rbx
    rdx = t122;

    // 0x180537dfb: lea rsi, [rdx + rcx]
    rsi = t123;

    // 0x180537dff: add rsi, 0x85b0
    rsi = t124;

    // 0x180537e0e: add rsi, rax
    rsi = v7167;

    // 0x180537e18: mov rax, qword ptr [rbp - 0x98]
    rax = v6325;

    // 0x180537e34: add r8, qword ptr [rbp - 0xf0]
    r8 = t125;

    // 0x180537e3b: add r8, qword ptr [rbp - 0x80]
    r8 = t126;

    // 0x180537e3f: add r8, qword ptr [rbp - 0x50]
    r8 = v7260;

    // 0x180537e43: add r8, qword ptr [rbp - 0x48]
    r8 = v7268;

    // 0x180537e47: add r8, r11
    r8 = v7276;

    // 0x180537e4a: add r8, r15
    r8 = v7284;

    // 0x180537e4d: add r8, r13
    r8 = v7292;

    // 0x180537e5a: add rcx, r8
    rcx = t127;

    // 0x180537e5d: add rcx, qword ptr [rbp - 0x38]
    rcx = t128;

    // 0x180537e61: mov r12, r9
    r12 = v6710;

    // 0x180537e6b: pop rbp
    rbp = v2057;

    // 0x1803e3217: mov rsp, r12
    rsp = v7326;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t129;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6702;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6773;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6884;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6973;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7037;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7086;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v7361;

    // 0x180019c53: mov rbp, rdx
    rbp = v7371;

    // 0x180019c56: mov rsi, rcx
    rsi = v7369;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5606;

    // 0x180019c6b: mov rdi, r9
    rdi = v7383;

    // 0x180019c6e: imul rdi, rdx
    rdi = t130;

    // 0x180019c72: mov r8, rdi
    r8 = v7549;

    // 0x180019c75: shr r8, 0x20
    r8 = t131;

    // 0x180019c79: mov rcx, rdi
    rcx = v7549;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t132;

    // 0x180019c80: shr r8, cl
    r8 = t133;

    // 0x180019e8d: pop rbx
    rbx = v7389;

    // 0x180019e8e: pop rbp
    rbp = v7411;

    // 0x180019e8f: pop rdi
    rdi = v7354;

    // 0x180019e90: pop rsi
    rsi = v7397;

    // 0x180019e91: pop r12
    r12 = v7391;

    // 0x180019e93: pop r13
    r13 = v7401;

    // 0x180019e95: pop r14
    r14 = v7381;

    // 0x180019e97: pop r15
    r15 = v7377;

    // 0x180390143: pop rax
    rax = v7409;

    // 0x18039025e: pop rbx
    rbx = v7595;

    // 0x18039025f: pop rax
    rax = v7684;

    // 0x1803901b4: pop rax
    rax = v7811;

    // 0x1809df200: mov rax, qword ptr [r12]
    rax = v8238;

    // 0x1816d1914: mov rbp, rsp
    rbp = v8331;

    // 0x1816d191e: mov rax, qword ptr [r12]
    rax = v8271;

    // 0x1816d1929: mov r13, qword ptr [r12 + 0xc0]
    r13 = v7959;

    // 0x1816d1931: mov r10, qword ptr [r12 + 0x198]
    r10 = v8292;

    // 0x1816d1946: mov r9, rax
    r9 = v8372;

    // 0x1816d195d: setb r14b
    r14 = t134;

    // 0x1816d1977: mov r8, rcx
    r8 = v8425;

    // 0x1816d1988: mov rdi, rsi
    rdi = v8440;

    // 0x1816d198e: mov rcx, rdi
    rcx = v8444;

    // 0x1816d19a1: imul rax, r8
    rax = v8464;

    // 0x1816d19ee: mov rcx, qword ptr [r12 + 8]
    rcx = v7601;

    // 0x1816d19f7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v7571;

    // 0x1816d1a03: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7795;

    // 0x1816d1a0f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7564;

    // 0x1816d1a1b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7545;

    // 0x1816d1a2a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v7613;

    // 0x1816d1a36: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v7383;

    // 0x1816d1a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7808;

    // 0x1816d1a51: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7607;

    // 0x1816d1a60: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7604;

    // 0x1816d1a6f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7610;

    // 0x1816d1a7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7972;

    // 0x1816d1ab2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v7616;

    // 0x1816d1ad3: mov rbx, r10
    rbx = v8368;

    // 0x1816d1ae6: add r8, rcx
    r8 = t135;

    // 0x1816d1b1b: mov r12, rbx
    r12 = v8783;

    // 0x1816d1b22: mov rax, r11
    rax = v8861;

    // 0x1816d1b29: mov r9, rdi
    r9 = v8444;

    // 0x1816d1b3c: mov r9d, r14d
    r9 = t136;

    // 0x1816d1b3f: or r9b, al
    r9 = t137;

    // 0x1816d1b46: imul r11, r9
    r11 = v8888;

    // 0x1816d1b6b: mov r11, rdi
    r11 = v8444;

    // 0x1816d1b7e: imul r14, r9
    r14 = v8953;

    // 0x1816d1ba3: mov r14, rdi
    r14 = v8444;

    // 0x1816d1bcd: imul r15, r9
    r15 = v9006;

    // 0x1816d1c2b: mov r15, qword ptr [rbp - 0x68]
    r15 = v8630;

    // 0x1816d1c2f: sub r11, r15
    r11 = t138;

    // 0x1816d1c32: add rsi, r11
    rsi = t139;

    // 0x1816d1c35: sub rsi, r8
    rsi = t140;

    // 0x1816d1c38: imul rsi, r9
    rsi = v9202;

    // 0x1816d1c58: mov rax, r15
    rax = v9184;

    // 0x1816d1c5b: and rax, r14
    rax = t141;

    // 0x1816d1c5e: lea r9, [r15 + 8]
    r9 = t142;

    // 0x1816d1c62: and r9, r14
    r9 = t143;

    // 0x1816d1c65: mov r14, r15
    r14 = v9184;

    // 0x1816d1c68: shr r14, 0x27
    r14 = t144;

    // 0x1816d1c6f: adc r14d, 0
    r14 = t145;

    // 0x1816d1c73: add r9, r11
    r9 = t146;

    // 0x1816d1c76: shl r14, 0x27
    r14 = t147;

    // 0x1816d1c7a: add r9, r14
    r9 = t148;

    // 0x1816d1c7d: sub r9, r8
    r9 = t149;

    // 0x1816d1c80: sub r9, rsi
    r9 = t150;

    // 0x1816d1c83: add r8, r15
    r8 = t151;

    // 0x1816d1c86: add r8, rsi
    r8 = t152;

    // 0x1816d1c89: imul r9, rbx
    r9 = v9310;

    // 0x1816d1c8d: add r8, r9
    r8 = t153;

    // 0x1816d1c9d: mov rsi, rdi
    rsi = v8444;

    // 0x1816d1cb7: imul r11, r9
    r11 = v9367;

    // 0x1816d1ccf: mov r15, r12
    r15 = v8859;

    // 0x1816d1cf6: mov rsi, rdi
    rsi = v8444;

    // 0x1816d1d09: imul r11, r9
    r11 = v9476;

    // 0x1816d1d24: mov rsi, rdi
    rsi = v8444;

    // 0x1816d1d37: imul r11, r9
    r11 = v9536;

    // 0x1816d1d62: imul rsi, r9
    rsi = v9594;

    // 0x1816d1da1: mov r12, qword ptr [rbp - 0x90]
    r12 = v8425;

    // 0x1816d1da8: imul r14, r12
    r14 = v9672;

    // 0x1816d1dcc: mov r10, qword ptr [rbp - 0x60]
    r10 = v8861;

    // 0x1816d1dd0: imul rdi, r10
    rdi = v9713;

    // 0x1816d1dfe: imul r11, rbx
    r11 = v9754;

    // 0x1816d1e29: imul rdi, r12
    rdi = v9831;

    // 0x1816d1e2d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t154;

    // 0x1816d1e34: sub rcx, rdi
    rcx = t155;

    // 0x1816d1e37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8802;

    // 0x1816d1e3b: sub rsi, rdi
    rsi = t156;

    // 0x1816d1e41: imul rcx, r10
    rcx = v9851;

    // 0x1816d1e45: sub rsi, rcx
    rsi = t157;

    // 0x1816d1e48: add rdi, rcx
    rdi = t158;

    // 0x1816d1e55: add rcx, rdi
    rcx = t159;

    // 0x1816d1e58: imul rsi, rbx
    rsi = v9881;

    // 0x1816d1e5c: add rcx, rsi
    rcx = t160;

    // 0x1816d1e6d: mov r9, qword ptr [rbp - 0x80]
    r9 = v8565;

    // 0x1816d1e71: mov rdx, r9
    rdx = v9932;

    // 0x1816d1e74: xor rdx, rax
    rdx = t161;

    // 0x1816d1e77: imul rdx, rax
    rdx = t162;

    // 0x1816d1e7b: mov rcx, rdx
    rcx = v9943;

    // 0x1816d1e7e: shr rcx, 0x3c
    rcx = t163;

    // 0x1816d1e82: mov rsi, rdx
    rsi = v9943;

    // 0x1816d1e85: shr rsi, 0x20
    rsi = t164;

    // 0x1816d1e89: shr rsi, cl
    rsi = t165;

    // 0x1816d1e8c: xor rsi, rdx
    rsi = t166;

    // 0x1816d1e8f: mov r10, rsi
    r10 = v9972;

    // 0x1816d1e9c: mov rdi, r9
    rdi = v9932;

    // 0x1816d1e9f: xor rdi, rsi
    rdi = t167;

    // 0x1816d1ea2: imul rdi, rsi
    rdi = t168;

    // 0x1816d1ea6: mov rcx, rdi
    rcx = v9992;

    // 0x1816d1ea9: shr rcx, 0x3c
    rcx = t169;

    // 0x1816d1ead: mov rdx, rdi
    rdx = v9992;

    // 0x1816d1eb0: shr rdx, 0x20
    rdx = t170;

    // 0x1816d1eb4: shr rdx, cl
    rdx = t171;

    // 0x1816d1eb7: imul r10, rax
    r10 = t172;

    // 0x1816d1ebb: xor rdx, rdi
    rdx = t173;

    // 0x1816d1ebe: imul rdx, rsi
    rdx = t174;

    // 0x1816d1ecc: mov rsi, r9
    rsi = v9932;

    // 0x1816d1ecf: xor rsi, rax
    rsi = t175;

    // 0x1816d1ed2: imul rsi, rax
    rsi = t176;

    // 0x1816d1ed6: mov rcx, rsi
    rcx = v10047;

    // 0x1816d1ed9: shr rcx, 0x3c
    rcx = t177;

    // 0x1816d1edd: mov rdi, rsi
    rdi = v10047;

    // 0x1816d1ee0: shr rdi, 0x20
    rdi = t178;

    // 0x1816d1ee4: shr rdi, cl
    rdi = t179;

    // 0x1816d1ee7: xor rdi, rsi
    rdi = t180;

    // 0x1816d1eea: imul rdi, rax
    rdi = t181;

    // 0x1816d1eee: xor rdi, rdx
    rdi = t182;

    // 0x1816d1efb: xor rax, rdi
    rax = t183;

    // 0x1816d1f08: mov rdi, r9
    rdi = v9932;

    // 0x1816d1f0b: xor rdi, rsi
    rdi = t184;

    // 0x1816d1f0e: imul rdi, rsi
    rdi = t185;

    // 0x1816d1f12: mov rcx, rdi
    rcx = v10114;

    // 0x1816d1f15: shr rcx, 0x3c
    rcx = t186;

    // 0x1816d1f19: mov r11, rdi
    r11 = v10114;

    // 0x1816d1f1c: shr r11, 0x20
    r11 = t187;

    // 0x1816d1f20: shr r11, cl
    r11 = t188;

    // 0x1816d1f23: xor r11, rdi
    r11 = t189;

    // 0x1816d1f26: imul r11, rsi
    r11 = t190;

    // 0x1816d1f2a: xor r11, rdx
    r11 = t191;

    // 0x1816d1f37: xor rcx, r11
    rcx = t192;

    // 0x1816d1f6a: mov rsi, r10
    rsi = v10021;

    // 0x1816d1f6d: xor rsi, rdx
    rsi = t193;

    // 0x1816d1f81: add rbx, rsi
    rbx = t194;

    // 0x1816d1f86: or rcx, rax
    rcx = t195;

    // 0x1816d1f89: sete sil
    rsi = t196;

    // 0x1816d1f97: mov rax, r9
    rax = v9932;

    // 0x1816d1f9a: xor rax, rdi
    rax = t197;

    // 0x1816d1f9d: imul rax, rdi
    rax = t198;

    // 0x1816d1fa1: mov rcx, rax
    rcx = v10287;

    // 0x1816d1fa4: shr rcx, 0x3c
    rcx = t199;

    // 0x1816d1fa8: mov r11, rax
    r11 = v10287;

    // 0x1816d1fab: shr r11, 0x20
    r11 = t200;

    // 0x1816d1faf: shr r11, cl
    r11 = t201;

    // 0x1816d1fb2: xor r11, rax
    r11 = t202;

    // 0x1816d1fb5: imul r11, rdi
    r11 = t203;

    // 0x1816d1fb9: xor r11, rdx
    r11 = t204;

    // 0x1816d1fc9: mov rax, qword ptr [rbp - 0xa8]
    rax = v9155;

    // 0x1816d1fd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9024;

    // 0x1816d1fd7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9043;

    // 0x1816d1ff2: sete r9b
    r9 = t205;

    // 0x1816d1ff6: and r9d, esi
    r9 = t206;

    // 0x1816d200a: mov rsi, rcx
    rsi = v10359;

    // 0x1816d200d: mov rdx, rcx
    rdx = v10359;

    // 0x1816d2010: xor rsi, r10
    rsi = v10384;

    // 0x1816d2017: mov rcx, rsi
    rcx = v10397;

    // 0x1816d201e: mov rax, rsi
    rax = v10397;

    // 0x1816d2032: mov r8, rdx
    r8 = v10388;

    // 0x1816d2035: mov r11, rdx
    r11 = v10388;

    // 0x1816d2038: xor r8, rdi
    r8 = v10426;

    // 0x1816d203f: mov rcx, r8
    rcx = v10439;

    // 0x1816d2046: mov rdx, r8
    rdx = v10439;

    // 0x1816d205e: imul rbx, r9
    rbx = t207;

    // 0x1816d2076: sub rdi, rbx
    rdi = t208;

    // 0x1816d2079: imul rdi, rcx
    rdi = v10516;

    // 0x1816d20a9: mov rsi, r11
    rsi = v10430;

    // 0x1816d20ac: xor rsi, rax
    rsi = v10573;

    // 0x1816d20b3: mov rcx, rsi
    rcx = v10584;

    // 0x1816d20ba: mov r8, rsi
    r8 = v10584;

    // 0x1816d20ce: mov r15, qword ptr [rbp - 0x58]
    r15 = v9436;

    // 0x1816d20d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v9396;

    // 0x1816d210a: mov rsi, r11
    rsi = v10430;

    // 0x1816d2114: xor rsi, rax
    rsi = v10674;

    // 0x1816d211b: mov rcx, rsi
    rcx = v10696;

    // 0x1816d2122: mov r8, rsi
    r8 = v10696;

    // 0x1816d2136: mov r13, qword ptr [rbp - 0x28]
    r13 = v9496;

    // 0x1816d217a: mov r8, r11
    r8 = v10430;

    // 0x1816d217d: xor r8, rax
    r8 = v10812;

    // 0x1816d2184: mov rcx, r8
    rcx = v10823;

    // 0x1816d218b: mov r9, r8
    r9 = v10823;

    // 0x1816d219f: mov r15, qword ptr [rbp - 0x38]
    r15 = v8656;

    // 0x1816d21a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v9556;

    // 0x1816d21b9: add rdi, rbx
    rdi = t209;

    // 0x1816d21bc: mov rax, r9
    rax = v10880;

    // 0x1816d21bf: sub rax, rdi
    rax = t210;

    // 0x1816d21cc: add r13, rax
    r13 = t211;

    // 0x1816d21e8: mov r9, qword ptr [rbp - 0x88]
    r9 = v8708;

    // 0x1816d21ef: mov rsi, r9
    rsi = v10952;

    // 0x1816d21f2: xor rsi, rdx
    rsi = v10950;

    // 0x1816d21f9: mov rcx, rsi
    rcx = v10963;

    // 0x1816d2200: mov rax, rsi
    rax = v10963;

    // 0x1816d220a: add r13, rdi
    r13 = v10898;

    // 0x1816d221e: mov rsi, r9
    rsi = v10952;

    // 0x1816d2221: mov r10, r9
    r10 = v10952;

    // 0x1816d2224: xor rsi, rdx
    rsi = v11011;

    // 0x1816d222b: mov rcx, rsi
    rcx = v11024;

    // 0x1816d2232: mov rdi, rsi
    rdi = v11024;

    // 0x1816d2243: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9417;

    // 0x1816d2247: mov r9, qword ptr [rbp - 0x60]
    r9 = v8861;

    // 0x1816d2258: sub r12, r13
    r12 = t212;

    // 0x1816d2262: imul r12, rcx
    r12 = v11077;

    // 0x1816d2276: sete bl
    rbx = t213;

    // 0x1816d2286: mov rsi, r10
    rsi = v11015;

    // 0x1816d2289: mov r15, r10
    r15 = v11015;

    // 0x1816d228c: xor rsi, rdx
    rsi = v11125;

    // 0x1816d2293: mov rcx, rsi
    rcx = v11138;

    // 0x1816d229a: mov rdi, rsi
    rdi = v11138;

    // 0x1816d22ae: mov r8, qword ptr [rbp - 0x30]
    r8 = v9625;

    // 0x1816d22b2: mov r10, qword ptr [rbp - 0x50]
    r10 = v10211;

    // 0x1816d22e6: mov rsi, r15
    rsi = v11129;

    // 0x1816d22e9: xor rsi, rdx
    rsi = v11230;

    // 0x1816d22f0: mov rcx, rsi
    rcx = v11241;

    // 0x1816d22f7: mov rdi, rsi
    rdi = v11241;

    // 0x1816d230b: mov r8, qword ptr [rbp - 0x10]
    r8 = v9911;

    // 0x1816d231a: mov r14d, ebx
    r14 = t214;

    // 0x1816d231d: and r14b, r10b
    r14 = t215;

    // 0x1816d2320: and r14b, r9b
    r14 = t215;

    // 0x1816d2345: mov rsi, r15
    rsi = v11129;

    // 0x1816d2348: xor rsi, rdx
    rsi = v11346;

    // 0x1816d234f: mov rcx, rsi
    rcx = v11357;

    // 0x1816d2356: mov rdi, rsi
    rdi = v11357;

    // 0x1816d2371: mov rax, rdi
    rax = v11397;

    // 0x1816d2374: sub rax, r13
    rax = t216;

    // 0x1816d2377: sub rax, r12
    rax = t217;

    // 0x1816d2384: add r11, rax
    r11 = t218;

    // 0x1816d2391: mov r10, qword ptr [rbp - 0x68]
    r10 = v8630;

    // 0x1816d2395: mov rsi, r10
    rsi = v11445;

    // 0x1816d2398: xor rsi, rax
    rsi = t219;

    // 0x1816d239b: imul rsi, rax
    rsi = t220;

    // 0x1816d239f: mov rcx, rsi
    rcx = v11456;

    // 0x1816d23a2: shr rcx, 0x3c
    rcx = t221;

    // 0x1816d23a6: mov rdx, rsi
    rdx = v11456;

    // 0x1816d23a9: shr rdx, 0x20
    rdx = t222;

    // 0x1816d23ad: shr rdx, cl
    rdx = t223;

    // 0x1816d23ba: mov rbx, r10
    rbx = v11445;

    // 0x1816d23bd: xor rbx, r9
    rbx = t224;

    // 0x1816d23c0: imul rbx, r9
    rbx = t225;

    // 0x1816d23c4: mov rcx, rbx
    rcx = v11496;

    // 0x1816d23c7: shr rcx, 0x3c
    rcx = t226;

    // 0x1816d23cb: mov r15, rbx
    r15 = v11496;

    // 0x1816d23ce: shr r15, 0x20
    r15 = t227;

    // 0x1816d23d2: shr r15, cl
    r15 = t228;

    // 0x1816d23d5: xor rdx, rsi
    rdx = t229;

    // 0x1816d23d8: imul rdx, rax
    rdx = t230;

    // 0x1816d23dc: xor r15, rbx
    r15 = t231;

    // 0x1816d23df: imul r15, r9
    r15 = t232;

    // 0x1816d23e3: xor r15, rdx
    r15 = t233;

    // 0x1816d23f0: xor rax, r15
    rax = t234;

    // 0x1816d23fd: mov r9, r10
    r9 = v11445;

    // 0x1816d2400: xor r9, rsi
    r9 = t235;

    // 0x1816d2403: imul r9, rsi
    r9 = t236;

    // 0x1816d2407: mov rcx, r9
    rcx = v11574;

    // 0x1816d240a: shr rcx, 0x3c
    rcx = t237;

    // 0x1816d240e: mov rbx, r9
    rbx = v11574;

    // 0x1816d2411: shr rbx, 0x20
    rbx = t238;

    // 0x1816d2415: shr rbx, cl
    rbx = t239;

    // 0x1816d2418: xor rbx, r9
    rbx = t240;

    // 0x1816d241b: imul rbx, rsi
    rbx = t241;

    // 0x1816d241f: xor rbx, rdx
    rbx = t242;

    // 0x1816d242c: xor rsi, rbx
    rsi = t243;

    // 0x1816d2439: mov rbx, r10
    rbx = v11445;

    // 0x1816d243c: xor rbx, r9
    rbx = t244;

    // 0x1816d243f: imul rbx, r9
    rbx = t245;

    // 0x1816d2443: mov rcx, rbx
    rcx = v11641;

    // 0x1816d2446: shr rcx, 0x3c
    rcx = t246;

    // 0x1816d244a: mov r15, rbx
    r15 = v11641;

    // 0x1816d244d: shr r15, 0x20
    r15 = t247;

    // 0x1816d2451: shr r15, cl
    r15 = t248;

    // 0x1816d2454: or rsi, rax
    rsi = t249;

    // 0x1816d2457: xor r15, rbx
    r15 = t250;

    // 0x1816d245a: imul r15, r9
    r15 = t251;

    // 0x1816d245e: xor r15, rdx
    r15 = t252;

    // 0x1816d246b: xor rcx, r15
    rcx = t253;

    // 0x1816d247d: mov r14, qword ptr [rbp - 0x48]
    r14 = v9417;

    // 0x1816d2484: mov r10, qword ptr [rbp - 0x78]
    r10 = v9231;

    // 0x1816d248b: lea r15, [r12 + r11]
    r15 = v11098;

    // 0x1816d248f: add r15, r13
    r15 = t254;

    // 0x1816d249c: sub rax, r15
    rax = t255;

    // 0x1816d24a6: imul rax, rdi
    rax = v11753;

    // 0x1816d24ac: or rcx, rsi
    rcx = t256;

    // 0x1816d24af: sete dil
    rdi = t257;

    // 0x1816d24bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8630;

    // 0x1816d24c1: mov r9, rsi
    r9 = v11796;

    // 0x1816d24c4: xor r9, r8
    r9 = t258;

    // 0x1816d24c7: imul r9, r8
    r9 = t259;

    // 0x1816d24cb: mov rcx, r9
    rcx = v11807;

    // 0x1816d24ce: shr rcx, 0x3c
    rcx = t260;

    // 0x1816d24d2: mov rbx, r9
    rbx = v11807;

    // 0x1816d24d5: shr rbx, 0x20
    rbx = t261;

    // 0x1816d24d9: shr rbx, cl
    rbx = t262;

    // 0x1816d24dc: xor rbx, r9
    rbx = t263;

    // 0x1816d24df: imul rbx, r8
    rbx = t264;

    // 0x1816d24e3: xor rbx, rdx
    rbx = t265;

    // 0x1816d24e6: sub rbx, r13
    rbx = t266;

    // 0x1816d24e9: sub rbx, r12
    rbx = t267;

    // 0x1816d24ec: sub rbx, r11
    rbx = v11862;

    // 0x1816d24ef: sub rbx, rax
    rbx = t268;

    // 0x1816d24fc: add rcx, rbx
    rcx = t269;

    // 0x1816d24ff: add r15, qword ptr [rbp - 0xa0]
    r15 = t270;

    // 0x1816d2506: add r15, rax
    r15 = t271;

    // 0x1816d2513: add rax, r15
    rax = t272;

    // 0x1816d2516: and edi, r10d
    rdi = t273;

    // 0x1816d2519: imul rcx, rdi
    rcx = t274;

    // 0x1816d251d: mov r8, rdi
    r8 = v11923;

    // 0x1816d2527: add rax, rcx
    rax = t275;

    // 0x1816d252e: mov rdx, rsi
    rdx = v11796;

    // 0x1816d2531: mov r15, rsi
    r15 = v11796;

    // 0x1816d2534: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8578;

    // 0x1816d253b: sub rdx, rsi
    rdx = t276;

    // 0x1816d253e: mov r10, qword ptr [rbp - 0x38]
    r10 = v10928;

    // 0x1816d2542: or r10, qword ptr [rbp - 0x40]
    r10 = v10496;

    // 0x1816d2546: imul rdx, r10
    rdx = v11972;

    // 0x1816d254a: mov r11, r14
    r11 = v11728;

    // 0x1816d2554: add rdx, rsi
    rdx = t277;

    // 0x1816d2557: and rsi, 0xffffffffffffff00
    rsi = t278;

    // 0x1816d2561: or rax, rsi
    rax = t279;

    // 0x1816d256e: imul rsi, rax
    rsi = t280;

    // 0x1816d2572: sub rax, rdx
    rax = t281;

    // 0x1816d2575: mov r13, qword ptr [rbp - 0x20]
    r13 = v11085;

    // 0x1816d2579: imul rax, r13
    rax = v12042;

    // 0x1816d257d: sub rsi, rdx
    rsi = t282;

    // 0x1816d2580: sub rsi, rax
    rsi = t283;

    // 0x1816d2583: mov rbx, qword ptr [rbp - 0x120]
    rbx = v8669;

    // 0x1816d258a: mov rdi, rbx
    rdi = v12072;

    // 0x1816d258d: sub rdi, rdx
    rdi = t284;

    // 0x1816d2590: sub rdi, rax
    rdi = t285;

    // 0x1816d2593: add rax, rdx
    rax = t286;

    // 0x1816d2596: mov r12, qword ptr [rbp - 0x18]
    r12 = v11706;

    // 0x1816d259e: sub rdi, rsi
    rdi = v12084;

    // 0x1816d25a1: add rax, rsi
    rax = v12092;

    // 0x1816d25a4: mov r14, r8
    r14 = v11934;

    // 0x1816d25a7: or r14, qword ptr [rbp - 0x10]
    r14 = t287;

    // 0x1816d25ab: imul rdi, r14
    rdi = t288;

    // 0x1816d25af: add rax, rdi
    rax = t289;

    // 0x1816d25b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8604;

    // 0x1816d25b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10430;

    // 0x1816d25c0: sub rdx, rcx
    rdx = t290;

    // 0x1816d25c3: mov rsi, r10
    rsi = v11982;

    // 0x1816d25c6: imul rsi, rdx
    rsi = v12147;

    // 0x1816d25d7: add rcx, rsi
    rcx = t291;

    // 0x1816d25da: sub rdi, rcx
    rdi = t292;

    // 0x1816d25e7: add r8, rdi
    r8 = t293;

    // 0x1816d25ea: imul r8, r13
    r8 = v12188;

    // 0x1816d25ee: add rcx, r8
    rcx = t294;

    // 0x1816d25f1: add r8, rsi
    r8 = t295;

    // 0x1816d25f4: sub rdx, r8
    rdx = t296;

    // 0x1816d2601: sub rsi, rcx
    rsi = t297;

    // 0x1816d2608: sub rdx, rsi
    rdx = v12216;

    // 0x1816d260b: add rsi, rcx
    rsi = v12200;

    // 0x1816d260e: imul rdx, r14
    rdx = t298;

    // 0x1816d2612: add rsi, rdx
    rsi = t299;

    // 0x1816d2615: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8617;

    // 0x1816d261c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9024;

    // 0x1816d2626: imul rdi, r10
    rdi = v12270;

    // 0x1816d262d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8565;

    // 0x1816d2631: mov r9, rcx
    r9 = v12290;

    // 0x1816d2634: sub r9, rdi
    r9 = t300;

    // 0x1816d2637: mov r11, rdi
    r11 = v12282;

    // 0x1816d263a: imul r9, r13
    r9 = v12294;

    // 0x1816d2648: imul rdi, rcx
    rdi = t301;

    // 0x1816d264c: sub rdi, r11
    rdi = t302;

    // 0x1816d264f: sub rdi, r9
    rdi = t303;

    // 0x1816d2652: mov r8, r15
    r8 = v11968;

    // 0x1816d2655: sub r8, r11
    r8 = t304;

    // 0x1816d2658: sub r8, r9
    r8 = t305;

    // 0x1816d265b: add r9, r11
    r9 = t306;

    // 0x1816d265e: mov r11, r12
    r11 = v12100;

    // 0x1816d2665: sub r8, rdi
    r8 = v12340;

    // 0x1816d2668: add r9, rdi
    r9 = v12348;

    // 0x1816d266b: imul r8, r14
    r8 = t307;

    // 0x1816d266f: add r9, r8
    r9 = t308;

    // 0x1816d2672: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8643;

    // 0x1816d2679: sub rcx, rdi
    rcx = t309;

    // 0x1816d267c: imul rcx, r10
    rcx = v12392;

    // 0x1816d2680: add rcx, rdi
    rcx = t310;

    // 0x1816d2683: or r11, r13
    r11 = v12050;

    // 0x1816d2686: mov rdx, rbx
    rdx = v12072;

    // 0x1816d2689: sub rdx, rcx
    rdx = t311;

    // 0x1816d268c: imul rdx, r11
    rdx = v12421;

    // 0x1816d2690: mov r8, qword ptr [rbp - 0x140]
    r8 = v8695;

    // 0x1816d2697: sub r8, rcx
    r8 = t312;

    // 0x1816d269a: sub r8, rdx
    r8 = t313;

    // 0x1816d269d: add rdx, rcx
    rdx = t314;

    // 0x1816d26a0: imul r8, r14
    r8 = t315;

    // 0x1816d26a4: add rdx, r8
    rdx = t316;

    // 0x1816d26a7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8682;

    // 0x1816d26ae: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9803;

    // 0x1816d26b5: sub r8, rcx
    r8 = t317;

    // 0x1816d26c2: add rdi, r8
    rdi = t318;

    // 0x1816d26c5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v10783;

    // 0x1816d26d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v9417;

    // 0x1816d26ea: mov r15, qword ptr [rbp - 0x148]
    r15 = v8234;

    // 0x1816d26f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v11947;

    // 0x1816d270e: setne al
    rax = t319;

    // 0x1816d2711: or al, r8b
    rax = t319;

    // 0x1816d2714: and al, bl
    rax = t320;

    // 0x1816d2716: or r11, r14
    r11 = t321;

    // 0x1816d271c: or r11, rax
    r11 = v12599;

    // 0x1816d271f: imul r11, rdi
    r11 = t322;

    // 0x1816d2730: add rax, r11
    rax = t323;

    // 0x1816d2759: mov r8, qword ptr [rbp - 0x108]
    r8 = v8366;

    // 0x1816d2779: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10366;

    // 0x1816d2780: imul rax, rbx
    rax = t324;

    // 0x1816d2784: sub r8, rax
    r8 = t325;

    // 0x1816d2791: add rsi, r8
    rsi = t326;

    // 0x1816d2794: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9155;

    // 0x1816d279b: add rcx, rsi
    rcx = v12702;

    // 0x1816d279e: imul rcx, r10
    rcx = v12712;

    // 0x1816d27a2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10190;

    // 0x1816d27a9: add rdx, r8
    rdx = t327;

    // 0x1816d27ac: sub rdx, rcx
    rdx = t328;

    // 0x1816d27af: mov r10, rcx
    r10 = v12720;

    // 0x1816d27bc: add rcx, rdx
    rcx = t329;

    // 0x1816d27c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8591;

    // 0x1816d27d4: add rdi, r8
    rdi = t330;

    // 0x1816d27d7: mov r13, qword ptr [rbp - 0x20]
    r13 = v11085;

    // 0x1816d27db: imul rcx, r13
    rcx = v12746;

    // 0x1816d27df: sub rdi, r10
    rdi = t331;

    // 0x1816d27e2: sub rdi, rcx
    rdi = t332;

    // 0x1816d27ef: add r8, rdi
    r8 = t333;

    // 0x1816d27f2: add rsi, qword ptr [rbp - 0x88]
    rsi = v12702;

    // 0x1816d27f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v11706;

    // 0x1816d2801: sub rsi, r10
    rsi = t334;

    // 0x1816d2804: sub rsi, rcx
    rsi = t335;

    // 0x1816d2807: sub rsi, r8
    rsi = v12824;

    // 0x1816d280a: imul rsi, r14
    rsi = t336;

    // 0x1816d280e: add rax, r9
    rax = t337;

    // 0x1816d2811: add rax, r10
    rax = t338;

    // 0x1816d2814: add rax, rcx
    rax = t339;

    // 0x1816d2817: add rax, r8
    rax = v12860;

    // 0x1816d2824: add rcx, rax
    rcx = t340;

    // 0x1816d2827: add rcx, rsi
    rcx = t341;

    // 0x1816d2831: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8734;

    // 0x1816d2849: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8721;

    // 0x1816d2863: mov rax, qword ptr [rbp - 0x90]
    rax = v8425;

    // 0x1816d286a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9231;

    // 0x1816d2870: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8861;

    // 0x1816d28a4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11923;

    // 0x1816d28ab: or ecx, r14d
    rcx = t342;

    // 0x1816d28ae: or ecx, edi
    rcx = t342;

    // 0x1816d28b0: or ecx, r8d
    rcx = t342;

    // 0x1816d28b3: mov rax, rcx
    rax = v13045;

    // 0x1816d28b6: mul rdx
    rax = t343;
    rdx = t344;

    // 0x1816d28b9: imul rsi, rcx
    rsi = t345;

    // 0x1816d28bd: add rdx, rsi
    rdx = t346;

    // 0x1816d28c0: add rax, qword ptr [rbp - 0x170]
    rax = t347;

    // 0x1816d28c7: adc rdx, qword ptr [rbp - 0x178]
    rdx = t348;

    // 0x1816d28e6: add rax, qword ptr [rbp - 0x110]
    rax = t349;

    // 0x1816d28ed: imul rax, rbx
    rax = t350;

    // 0x1816d28f1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11397;

    // 0x1816d28f8: sub rdx, rax
    rdx = t351;

    // 0x1816d28fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8353;

    // 0x1816d2902: add rax, rsi
    rax = t352;

    // 0x1816d290f: sub rcx, rax
    rcx = t353;

    // 0x1816d2912: mov r8, qword ptr [rbp - 0x38]
    r8 = v10928;

    // 0x1816d291a: sub rdx, rcx
    rdx = v13125;

    // 0x1816d291d: mov r9, rdx
    r9 = v13159;

    // 0x1816d292a: add rdx, r9
    rdx = t354;

    // 0x1816d292d: add rcx, rax
    rcx = v13135;

    // 0x1816d293a: add rax, rcx
    rax = t355;

    // 0x1816d2941: add rax, rdx
    rax = v13189;

    // 0x1816d296d: imul rax, rbx
    rax = t356;

    // 0x1816d297b: imul rdx, rbx
    rdx = t357;

    // 0x1816d2989: add rcx, rdx
    rcx = t358;

    // 0x1816d298c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13263;

    // 0x1816d2991: sub rdx, rcx
    rdx = t359;

    // 0x1816d299e: add rsi, rdx
    rsi = t360;

    // 0x1816d29a5: sub rdx, rsi
    rdx = v13275;

    // 0x1816d29b2: add rdi, rdx
    rdi = t361;

    // 0x1816d29b5: imul rdi, r13
    rdi = v13307;

    // 0x1816d29b9: sub rdx, rdi
    rdx = t362;

    // 0x1816d29c6: add r8, rdx
    r8 = t363;

    // 0x1816d29cd: sub rdx, r8
    rdx = v13319;

    // 0x1816d29da: add r9, rdx
    r9 = t364;

    // 0x1816d29dd: imul r9, qword ptr [rbp - 0x10]
    r9 = v13351;

    // 0x1816d29e2: sub rdx, r9
    rdx = t365;

    // 0x1816d29ef: add r10, rdx
    r10 = t366;

    // 0x1816d29f2: imul r10, r14
    r10 = t367;

    // 0x1816d29f6: add rax, r12
    rax = t368;

    // 0x1816d29f9: add rax, rcx
    rax = t369;

    // 0x1816d29fc: add rax, rsi
    rax = v13393;

    // 0x1816d29ff: add rax, rdi
    rax = t370;

    // 0x1816d2a02: add rax, r8
    rax = v13409;

    // 0x1816d2a05: add rax, r9
    rax = t371;

    // 0x1816d2a08: add rax, r10
    rax = t372;

    // 0x1816d2a15: add rcx, rax
    rcx = t373;

    // 0x1816d2a18: add rcx, qword ptr [rbp - 0x28]
    rcx = t374;

    // 0x1816d2a1c: mov r12, r15
    r12 = v12524;

    // 0x1816d2a26: pop rbp
    rbp = v7598;

    // 0x1803f8496: mov rsp, r12
    rsp = v13459;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7601;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t129;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12135;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12258;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12382;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7373;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7616;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7613;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12463;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7808;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7607;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12629;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7610;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12886;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7598;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t375;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7415;

    // 0x18006d4e4: mov r14, r8
    r14 = v13493;

    // 0x18006d4e7: mov r12, rdx
    r12 = v13503;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v13501;

    // 0x18006d4f7: mov rdi, r9
    rdi = v13515;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t376;

    // 0x18006d4fe: mov r8, rdi
    r8 = v13680;

    // 0x18006d501: shr r8, 0x20
    r8 = t377;

    // 0x18006d505: mov rcx, rdi
    rcx = v13680;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t378;

    // 0x18006d50c: shr r8, cl
    r8 = t379;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v11272;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v13721;

    // 0x18006d52d: sub rcx, r15
    rcx = v13723;

    // 0x18006d539: xor rdi, r8
    rdi = t380;

    // 0x18006d53c: imul rdi, rdx
    rdi = t381;

    // 0x18006d540: xor rdi, r9
    rdi = t382;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v13719;

    // 0x18006d54f: sub rcx, r12
    rcx = v13773;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v13670;

    // 0x18006d55b: sub rax, r12
    rax = v13721;

    // 0x18006d568: imul rcx, rdi
    rcx = t383;

    // 0x18006d57b: xor r13, rcx
    r13 = t384;

    // 0x18006d57e: mov rbp, rax
    rbp = v13796;

    // 0x18006d581: mov ecx, r13d
    rcx = t385;

    // 0x18006d591: imul rcx, rdi
    rcx = t386;

    // 0x18006d59f: xor rdx, rcx
    rdx = t387;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v13850;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v13857;

    // 0x18006d5a8: add rbp, rax
    rbp = v13796;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t388;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t389;

    // 0x18006d5c8: imul rax, rdi
    rax = t390;

    // 0x18006d5db: xor rcx, r9
    rcx = t391;

    // 0x18006d5de: xor rcx, rax
    rcx = t392;

    // 0x18006d5eb: imul rax, rdi
    rax = t393;

    // 0x18006d5f6: sub r8, rax
    r8 = t394;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v13903;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t402;
    *(uint8_t*)0x7fff001fee7e = t403;
    *(uint8_t*)0x7fff001fee7d = t404;
    *(uint8_t*)0x7fff001fee7c = t405;
    *(uint8_t*)0x7fff001fee7b = t406;
    *(uint8_t*)0x7fff001fee7a = t407;
    *(uint8_t*)0x7fff001fee79 = t408;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t416;
    *(uint8_t*)0x7fff001feebe = t417;
    *(uint8_t*)0x7fff001feebd = t418;
    *(uint8_t*)0x7fff001feebc = t419;
    *(uint8_t*)0x7fff001feebb = t420;
    *(uint8_t*)0x7fff001feeba = t421;
    *(uint8_t*)0x7fff001feeb9 = t422;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t423;
    *(uint8_t*)0x7fff001feec6 = t424;
    *(uint8_t*)0x7fff001feec5 = t425;
    *(uint8_t*)0x7fff001feec4 = t426;
    *(uint8_t*)0x7fff001feec3 = t427;
    *(uint8_t*)0x7fff001feec2 = t428;
    *(uint8_t*)0x7fff001feec1 = t429;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t430;
    *(uint8_t*)0x7fff001feee6 = t431;
    *(uint8_t*)0x7fff001feee5 = t432;
    *(uint8_t*)0x7fff001feee4 = t433;
    *(uint8_t*)0x7fff001feee3 = t434;
    *(uint8_t*)0x7fff001feee2 = t435;
    *(uint8_t*)0x7fff001feee1 = t436;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t437;
    *(uint8_t*)0x7fff001feefe = t438;
    *(uint8_t*)0x7fff001feefd = t439;
    *(uint8_t*)0x7fff001feefc = t440;
    *(uint8_t*)0x7fff001feefb = t441;
    *(uint8_t*)0x7fff001feefa = t442;
    *(uint8_t*)0x7fff001feef9 = t443;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t444;
    *(uint8_t*)0x7fff001fef0e = t445;
    *(uint8_t*)0x7fff001fef0d = t446;
    *(uint8_t*)0x7fff001fef0c = t447;
    *(uint8_t*)0x7fff001fef0b = t448;
    *(uint8_t*)0x7fff001fef0a = t449;
    *(uint8_t*)0x7fff001fef09 = t450;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t451;
    *(uint8_t*)0x7fff001fef36 = t452;
    *(uint8_t*)0x7fff001fef35 = t453;
    *(uint8_t*)0x7fff001fef34 = t454;
    *(uint8_t*)0x7fff001fef33 = t455;
    *(uint8_t*)0x7fff001fef32 = t456;
    *(uint8_t*)0x7fff001fef31 = t457;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t458;
    *(uint8_t*)0x7fff001fef66 = t459;
    *(uint8_t*)0x7fff001fef65 = t460;
    *(uint8_t*)0x7fff001fef64 = t461;
    *(uint8_t*)0x7fff001fef63 = t462;
    *(uint8_t*)0x7fff001fef62 = t463;
    *(uint8_t*)0x7fff001fef61 = t464;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t465;
    *(uint8_t*)0x7fff001fef7e = t466;
    *(uint8_t*)0x7fff001fef7d = t467;
    *(uint8_t*)0x7fff001fef7c = t468;
    *(uint8_t*)0x7fff001fef7b = t469;
    *(uint8_t*)0x7fff001fef7a = t470;
    *(uint8_t*)0x7fff001fef79 = t471;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t472;
    *(uint8_t*)0x7fff001fefbe = t473;
    *(uint8_t*)0x7fff001fefbd = t474;
    *(uint8_t*)0x7fff001fefbc = t475;
    *(uint8_t*)0x7fff001fefbb = t476;
    *(uint8_t*)0x7fff001fefba = t477;
    *(uint8_t*)0x7fff001fefb9 = t478;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f8c88: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812caded: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812cadf8: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x273a62580795cad32a2761a596054848;

    // 0x1812cae0e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180536fb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180536ff2: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xfe;
    *(uint64_t*)0x7fff001fec90 = v2840;

    // 0x180536fff: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v2859;

    // 0x180537012: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd125bb3e5af29551;

    // 0x18053701c: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2897;

    // 0x18053702f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd125bb3e5af29552;

    // 0x180537041: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x43e7ce7b624a9d2c;

    // 0x180537057: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x43e7ce7b624a9d2b;

    // 0x18053705e: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2969;

    // 0x18053709a: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3016;

    // 0x1805370aa: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t479;
    *(uint8_t*)0x7fff001fec86 = t480;
    *(uint8_t*)0x7fff001fec85 = t481;
    *(uint8_t*)0x7fff001fec84 = t482;
    *(uint8_t*)0x7fff001fec83 = t483;
    *(uint8_t*)0x7fff001fec82 = t484;
    *(uint8_t*)0x7fff001fec81 = t485;
    *(uint64_t*)0x7fff001fec80 = v3037;

    // 0x1805370bf: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t486;
    *(uint8_t*)0x7fff001feca6 = t487;
    *(uint8_t*)0x7fff001feca5 = t488;
    *(uint8_t*)0x7fff001feca4 = t489;
    *(uint8_t*)0x7fff001feca3 = t490;
    *(uint8_t*)0x7fff001feca2 = t491;
    *(uint8_t*)0x7fff001feca1 = t492;
    *(uint64_t*)0x7fff001feca0 = v3054;

    // 0x1805370ca: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3075;

    // 0x1805370d6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t493;
    *(uint8_t*)0x7fff001fec9e = t494;
    *(uint8_t*)0x7fff001fec9d = t495;
    *(uint8_t*)0x7fff001fec9c = t496;
    *(uint8_t*)0x7fff001fec9b = t497;
    *(uint8_t*)0x7fff001fec9a = t498;
    *(uint8_t*)0x7fff001fec99 = t499;
    *(uint64_t*)0x7fff001fec98 = v3088;

    // 0x1805370e2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x1805370eb: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3114;

    // 0x1805370f7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3127;

    // 0x180537100: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3140;

    // 0x180537109: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t504;
    *(uint8_t*)0x7fff001fedaa = t505;
    *(uint8_t*)0x7fff001feda9 = t506;
    *(uint64_t*)0x7fff001feda8 = v3153;

    // 0x180537115: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3166;

    // 0x180537121: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t507;
    *(uint8_t*)0x7fff001fecce = t508;
    *(uint8_t*)0x7fff001feccd = t509;
    *(uint8_t*)0x7fff001feccc = t510;
    *(uint8_t*)0x7fff001feccb = t511;
    *(uint8_t*)0x7fff001fecca = t512;
    *(uint8_t*)0x7fff001fecc9 = t513;
    *(uint64_t*)0x7fff001fecc8 = v3179;

    // 0x180537130: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t514;
    *(uint8_t*)0x7fff001fecbe = t515;
    *(uint8_t*)0x7fff001fecbd = t516;
    *(uint8_t*)0x7fff001fecbc = t517;
    *(uint8_t*)0x7fff001fecbb = t518;
    *(uint8_t*)0x7fff001fecba = t519;
    *(uint8_t*)0x7fff001fecb9 = t520;
    *(uint64_t*)0x7fff001fecb8 = v3192;

    // 0x180537147: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t521;
    *(uint8_t*)0x7fff001fecb6 = t522;
    *(uint8_t*)0x7fff001fecb5 = t523;
    *(uint8_t*)0x7fff001fecb4 = t524;
    *(uint8_t*)0x7fff001fecb3 = t525;
    *(uint8_t*)0x7fff001fecb2 = t526;
    *(uint8_t*)0x7fff001fecb1 = t527;
    *(uint64_t*)0x7fff001fecb0 = v3207;

    // 0x18053715e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t528;
    *(uint8_t*)0x7fff001fed5e = t529;
    *(uint8_t*)0x7fff001fed5d = t530;
    *(uint8_t*)0x7fff001fed5c = t531;
    *(uint8_t*)0x7fff001fed5b = t532;
    *(uint8_t*)0x7fff001fed5a = t533;
    *(uint8_t*)0x7fff001fed59 = t534;
    *(uint64_t*)0x7fff001fed58 = v3222;

    // 0x18053716d: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3235;

    // 0x180537174: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180537183: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3259;

    // 0x18053718f: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x27;
    *(uint8_t*)0x7fff001fec8e = 0x3a;
    *(uint8_t*)0x7fff001fec8d = 0x62;
    *(uint8_t*)0x7fff001fec8c = 0x58;
    *(uint8_t*)0x7fff001fec8b = 0x7;
    *(uint8_t*)0x7fff001fec8a = 0x95;
    *(uint8_t*)0x7fff001fec89 = 0xca;
    *(uint64_t*)0x7fff001fec88 = v3272;

    // 0x18053719e: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3285;

    // 0x1805371ad: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3298;

    // 0x1805371b1: mov dword ptr [rsi + r11], edi
    *(uint8_t*)0x7fff001ff197 = t535;
    *(uint8_t*)0x7fff001ff196 = t536;
    *(uint8_t*)0x7fff001ff195 = t537;
    *(uint8_t*)0x7fff001ff194 = t538;
    *(uint32_t*)0x7fff001ff194 = t539;

    // 0x1805371e2: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x65631f49be1bb4ee;

    // 0x180537207: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3397;

    // 0x180537232: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v2813;

    // 0x18053723c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3460;

    // 0x18053724d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t540;
    *(uint8_t*)0x7fff001fed66 = t541;
    *(uint8_t*)0x7fff001fed65 = t542;
    *(uint8_t*)0x7fff001fed64 = t543;
    *(uint8_t*)0x7fff001fed63 = t544;
    *(uint8_t*)0x7fff001fed62 = t545;
    *(uint8_t*)0x7fff001fed61 = t546;
    *(uint64_t*)0x7fff001fed60 = v3205;

    // 0x180537286: cmp rsi, 8
    *(bytes<0>*)<sym> = t547;

    // 0x18053728a: adc edi, 0
    *(bytes<0>*)<sym> = t548;

    // 0x1805372e8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x180537300: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v3724;

    // 0x18053739c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t556;
    *(uint8_t*)0x7fff001fee06 = t557;
    *(uint8_t*)0x7fff001fee05 = t558;
    *(uint8_t*)0x7fff001fee04 = t559;
    *(uint8_t*)0x7fff001fee03 = t560;
    *(uint8_t*)0x7fff001fee02 = t561;
    *(uint8_t*)0x7fff001fee01 = t562;
    *(uint64_t*)0x7fff001fee00 = v3902;

    // 0x1805373a7: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3929;

    // 0x1805373b9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x1805373c4: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v3973;

    // 0x1805373d1: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t563;
    *(uint8_t*)0x7fff001fedb6 = t564;
    *(uint8_t*)0x7fff001fedb5 = t565;
    *(uint8_t*)0x7fff001fedb4 = t566;
    *(uint8_t*)0x7fff001fedb3 = t567;
    *(uint8_t*)0x7fff001fedb2 = t568;
    *(uint8_t*)0x7fff001fedb1 = t569;
    *(uint64_t*)0x7fff001fedb0 = v3990;

    // 0x1805373ef: cmp r8, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x1805373fa: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t571;
    *(uint8_t*)0x7fff001fee2e = t571;

    // 0x180537439: cmp r9, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x180537443: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v4120;

    // 0x18053747d: mov ebx, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x18053748f: cmp r9, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x180537495: mov r11d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x180537498: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint32_t*)0x7fff001fed94 = t575;

    // 0x18053754d: movzx edi, bl
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x180537550: and edi, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x180537553: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t580;
    *(uint8_t*)0x7fff001fece6 = t581;
    *(uint8_t*)0x7fff001fece5 = t582;
    *(uint8_t*)0x7fff001fece4 = t583;
    *(uint8_t*)0x7fff001fece3 = t584;
    *(uint8_t*)0x7fff001fece2 = t585;
    *(uint8_t*)0x7fff001fece1 = t586;
    *(uint64_t*)0x7fff001fece0 = v4432;

    // 0x18053755e: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x18053757c: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v4484;

    // 0x1805375cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x745ca693aefc5a25;

    // 0x18053761b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4680;

    // 0x1805376ec: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x18053770d: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4952;

    // 0x180537762: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf70d3195275fdc76;

    // 0x180537797: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5110;

    // 0x1805377ab: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t587;
    *(uint8_t*)0x7fff001fed36 = t588;
    *(uint8_t*)0x7fff001fed35 = t589;
    *(uint8_t*)0x7fff001fed34 = t590;
    *(uint8_t*)0x7fff001fed33 = t591;
    *(uint8_t*)0x7fff001fed32 = t592;
    *(uint8_t*)0x7fff001fed31 = t593;
    *(uint64_t*)0x7fff001fed30 = v4942;

    // 0x1805377b5: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4969;

    // 0x18053787b: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v3988;

    // 0x18053789f: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5431;

    // 0x1805378f2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5de1085d980bc5fc;

    // 0x180537940: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5593;

    // 0x180537953: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001ff027 = t594;
    *(uint8_t*)0x7fff001ff026 = t595;
    *(uint8_t*)0x7fff001ff025 = t596;
    *(uint8_t*)0x7fff001ff024 = t597;
    *(uint8_t*)0x7fff001ff023 = t598;
    *(uint8_t*)0x7fff001ff022 = t599;
    *(uint8_t*)0x7fff001ff021 = t600;
    *(uint64_t*)0x7fff001ff020 = v5606;

    // 0x1805379ac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5687;

    // 0x1805379b6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t601;
    *(uint8_t*)0x7fff001fedfe = t602;
    *(uint8_t*)0x7fff001fedfd = t603;
    *(uint8_t*)0x7fff001fedfc = t604;
    *(uint8_t*)0x7fff001fedfb = t605;
    *(uint8_t*)0x7fff001fedfa = t606;
    *(uint8_t*)0x7fff001fedf9 = t607;
    *(uint64_t*)0x7fff001fedf8 = v5739;

    // 0x1805379d8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5773;

    // 0x180537a13: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t575;

    // 0x180537a1c: movzx edx, al
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x180537a26: and eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180537a28: or eax, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x180537a55: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t612;
    *(uint8_t*)0x7fff001fee46 = t613;
    *(uint8_t*)0x7fff001fee45 = t614;
    *(uint8_t*)0x7fff001fee44 = t615;
    *(uint8_t*)0x7fff001fee43 = t616;
    *(uint8_t*)0x7fff001fee42 = t617;
    *(uint8_t*)0x7fff001fee41 = t618;
    *(uint64_t*)0x7fff001fee40 = v5747;

    // 0x180537a58: mov qword ptr [r14 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t619;
    *(uint8_t*)0x7fff001fee5e = t620;
    *(uint8_t*)0x7fff001fee5d = t621;
    *(uint8_t*)0x7fff001fee5c = t622;
    *(uint8_t*)0x7fff001fee5b = t623;
    *(uint8_t*)0x7fff001fee5a = t624;
    *(uint8_t*)0x7fff001fee59 = t625;
    *(uint64_t*)0x7fff001fee58 = v5935;

    // 0x180537a5c: mov qword ptr [r14 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = t626;
    *(uint8_t*)0x7fff001fee66 = t627;
    *(uint8_t*)0x7fff001fee65 = t628;
    *(uint8_t*)0x7fff001fee64 = t629;
    *(uint8_t*)0x7fff001fee63 = t630;
    *(uint8_t*)0x7fff001fee62 = t631;
    *(uint8_t*)0x7fff001fee61 = t632;
    *(uint64_t*)0x7fff001fee60 = v5943;

    // 0x180537a8c: mov qword ptr [r14 + 0x28], rax
    *(uint64_t*)0x7fff001fee68 = v6031;

    // 0x180537a90: mov qword ptr [r14 + 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v6039;

    // 0x180537acf: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6121;

    // 0x180537ad9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6134;

    // 0x180537aea: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6161;

    // 0x180537b00: cmp rax, rdx
    *(bytes<0>*)<sym> = v6102;

    // 0x180537b06: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180537b33: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v6296;

    // 0x180537b4a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6325;

    // 0x180537b72: movzx ecx, bl
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x180537b75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t642;
    *(uint8_t*)0x7fff001fedc6 = t643;
    *(uint8_t*)0x7fff001fedc5 = t644;
    *(uint8_t*)0x7fff001fedc4 = t645;
    *(uint8_t*)0x7fff001fedc3 = t646;
    *(uint8_t*)0x7fff001fedc2 = t647;
    *(uint8_t*)0x7fff001fedc1 = t648;
    *(uint64_t*)0x7fff001fedc0 = v6403;

    // 0x180537b7d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t649;
    *(uint8_t*)0x7fff001fedd6 = t650;
    *(uint8_t*)0x7fff001fedd5 = t651;
    *(uint8_t*)0x7fff001fedd4 = t652;
    *(uint8_t*)0x7fff001fedd3 = t653;
    *(uint8_t*)0x7fff001fedd2 = t654;
    *(uint8_t*)0x7fff001fedd1 = t655;
    *(uint64_t*)0x7fff001fedd0 = v6416;

    // 0x180537b98: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x180537bd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint8_t*)0x7fff001fedb1 = t662;
    *(uint64_t*)0x7fff001fedb0 = v6512;

    // 0x180537bff: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6549;

    // 0x180537c17: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6582;

    // 0x180537c4e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6661;

    // 0x180537c71: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t663;
    *(uint8_t*)0x7fff001fee7e = t664;
    *(uint8_t*)0x7fff001fee7d = t665;
    *(uint8_t*)0x7fff001fee7c = t666;
    *(uint8_t*)0x7fff001fee7b = t667;
    *(uint8_t*)0x7fff001fee7a = t668;
    *(uint8_t*)0x7fff001fee79 = t669;
    *(uint64_t*)0x7fff001fee78 = v6702;

    // 0x180537ca9: mov qword ptr [r9 + 0x78], r12
    *(uint64_t*)0x7fff001feeb8 = v6773;

    // 0x180537d02: mov qword ptr [r9 + 0x80], r12
    *(uint64_t*)0x7fff001feec0 = v6884;

    // 0x180537d46: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t670;
    *(uint8_t*)0x7fff001fef0e = t671;
    *(uint8_t*)0x7fff001fef0d = t672;
    *(uint8_t*)0x7fff001fef0c = t673;
    *(uint8_t*)0x7fff001fef0b = t674;
    *(uint8_t*)0x7fff001fef0a = t675;
    *(uint8_t*)0x7fff001fef09 = t676;
    *(uint64_t*)0x7fff001fef08 = v6973;

    // 0x180537d7e: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t677;
    *(uint8_t*)0x7fff001fef3e = t678;
    *(uint8_t*)0x7fff001fef3d = t679;
    *(uint8_t*)0x7fff001fef3c = t680;
    *(uint8_t*)0x7fff001fef3b = t681;
    *(uint8_t*)0x7fff001fef3a = t682;
    *(uint8_t*)0x7fff001fef39 = t683;
    *(uint64_t*)0x7fff001fef38 = v7037;

    // 0x180537da7: mov qword ptr [r9 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v7086;

    // 0x180537dc3: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t684;
    *(uint8_t*)0x7fff001fefde = t685;
    *(uint8_t*)0x7fff001fefdd = t686;
    *(uint8_t*)0x7fff001fefdc = t687;
    *(uint8_t*)0x7fff001fefdb = t688;
    *(uint8_t*)0x7fff001fefda = t689;
    *(uint8_t*)0x7fff001fefd9 = t690;
    *(uint64_t*)0x7fff001fefd8 = v7119;

    // 0x180537ddc: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v7146;

    // 0x180537e11: mov qword ptr [r9 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t698;
    *(uint8_t*)0x7fff001fefee = t699;
    *(uint8_t*)0x7fff001fefed = t700;
    *(uint8_t*)0x7fff001fefec = t701;
    *(uint8_t*)0x7fff001fefeb = t702;
    *(uint8_t*)0x7fff001fefea = t703;
    *(uint8_t*)0x7fff001fefe9 = t704;
    *(uint64_t*)0x7fff001fefe8 = v7201;

    // 0x180537e2d: mov qword ptr [r9 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7222;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t705;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t706;
    *(uint8_t*)0x7fff001feff6 = t707;
    *(uint8_t*)0x7fff001feff5 = t708;
    *(uint8_t*)0x7fff001feff4 = t709;
    *(uint8_t*)0x7fff001feff3 = t710;
    *(uint8_t*)0x7fff001feff2 = t711;
    *(uint8_t*)0x7fff001feff1 = t712;
    *(uint64_t*)0x7fff001feff0 = v7377;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t713;
    *(uint8_t*)0x7fff001fefee = t714;
    *(uint8_t*)0x7fff001fefed = t715;
    *(uint8_t*)0x7fff001fefec = t716;
    *(uint8_t*)0x7fff001fefeb = t717;
    *(uint8_t*)0x7fff001fefea = t718;
    *(uint8_t*)0x7fff001fefe9 = t719;
    *(uint64_t*)0x7fff001fefe8 = v7381;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t720;
    *(uint8_t*)0x7fff001fefe6 = t721;
    *(uint8_t*)0x7fff001fefe5 = t722;
    *(uint8_t*)0x7fff001fefe4 = t723;
    *(uint8_t*)0x7fff001fefe3 = t724;
    *(uint8_t*)0x7fff001fefe2 = t725;
    *(uint8_t*)0x7fff001fefe1 = t726;
    *(uint64_t*)0x7fff001fefe0 = v7401;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t727;
    *(uint8_t*)0x7fff001fefde = t728;
    *(uint8_t*)0x7fff001fefdd = t729;
    *(uint8_t*)0x7fff001fefdc = t730;
    *(uint8_t*)0x7fff001fefdb = t731;
    *(uint8_t*)0x7fff001fefda = t732;
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint64_t*)0x7fff001fefd8 = v7391;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t734;
    *(uint8_t*)0x7fff001fefd6 = t735;
    *(uint8_t*)0x7fff001fefd5 = t736;
    *(uint8_t*)0x7fff001fefd4 = t737;
    *(uint8_t*)0x7fff001fefd3 = t738;
    *(uint8_t*)0x7fff001fefd2 = t739;
    *(uint8_t*)0x7fff001fefd1 = t740;
    *(uint64_t*)0x7fff001fefd0 = v7397;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t741;
    *(uint8_t*)0x7fff001fefce = t742;
    *(uint8_t*)0x7fff001fefcd = t743;
    *(uint8_t*)0x7fff001fefcc = t744;
    *(uint8_t*)0x7fff001fefcb = t745;
    *(uint8_t*)0x7fff001fefca = t746;
    *(uint8_t*)0x7fff001fefc9 = t747;
    *(uint64_t*)0x7fff001fefc8 = v7354;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t748;
    *(uint8_t*)0x7fff001fefc6 = t749;
    *(uint8_t*)0x7fff001fefc5 = t750;
    *(uint8_t*)0x7fff001fefc4 = t751;
    *(uint8_t*)0x7fff001fefc3 = t752;
    *(uint8_t*)0x7fff001fefc2 = t753;
    *(uint8_t*)0x7fff001fefc1 = t754;
    *(uint64_t*)0x7fff001fefc0 = v7411;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t755;
    *(uint8_t*)0x7fff001fefbe = t756;
    *(uint8_t*)0x7fff001fefbd = t757;
    *(uint8_t*)0x7fff001fefbc = t758;
    *(uint8_t*)0x7fff001fefbb = t759;
    *(uint8_t*)0x7fff001fefba = t760;
    *(uint8_t*)0x7fff001fefb9 = t761;
    *(uint64_t*)0x7fff001fefb8 = v7389;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7543;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t762;
    *(uint8_t*)0x7fff001fee4e = t763;
    *(uint8_t*)0x7fff001fee4d = t764;
    *(uint8_t*)0x7fff001fee4c = t765;
    *(uint8_t*)0x7fff001fee4b = t766;
    *(uint8_t*)0x7fff001fee4a = t767;
    *(uint8_t*)0x7fff001fee49 = t768;
    *(uint64_t*)0x7fff001fee48 = v7601;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7409;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7670;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = v5976;
    *(uint8_t*)0x7fff001fee66 = v5977;
    *(uint8_t*)0x7fff001fee65 = v5978;
    *(uint8_t*)0x7fff001fee64 = v5979;
    *(uint8_t*)0x7fff001fee63 = v5980;
    *(uint8_t*)0x7fff001fee62 = v5981;
    *(uint8_t*)0x7fff001fee61 = v5982;
    *(uint8_t*)0x7fff001fee5f = v5965;
    *(uint8_t*)0x7fff001fee5e = v5966;
    *(uint8_t*)0x7fff001fee5d = v5967;
    *(uint8_t*)0x7fff001fee5c = v5968;
    *(uint8_t*)0x7fff001fee5b = v5969;
    *(uint8_t*)0x7fff001fee5a = v5970;
    *(uint8_t*)0x7fff001fee59 = v5971;
    *(uint128_t*)0x7fff001fee58 = v7356;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t769;
    *(uint8_t*)0x7fff001fee7e = t770;
    *(uint8_t*)0x7fff001fee7d = t771;
    *(uint8_t*)0x7fff001fee7c = t772;
    *(uint8_t*)0x7fff001fee7b = t773;
    *(uint8_t*)0x7fff001fee7a = t774;
    *(uint8_t*)0x7fff001fee79 = t775;
    *(uint64_t*)0x7fff001fee78 = v7571;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7684;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t776;
    *(uint8_t*)0x7fff001fee26 = t777;
    *(uint8_t*)0x7fff001fee25 = t778;
    *(uint8_t*)0x7fff001fee24 = t779;
    *(uint8_t*)0x7fff001fee23 = t780;
    *(uint8_t*)0x7fff001fee22 = t781;
    *(uint8_t*)0x7fff001fee21 = t782;
    *(uint64_t*)0x7fff001fee20 = v7595;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7795;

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
    *(uint8_t*)0x7fff001feebf = t783;
    *(uint8_t*)0x7fff001feebe = t784;
    *(uint8_t*)0x7fff001feebd = t785;
    *(uint8_t*)0x7fff001feebc = t786;
    *(uint8_t*)0x7fff001feebb = t787;
    *(uint8_t*)0x7fff001feeba = t788;
    *(uint8_t*)0x7fff001feeb9 = t789;
    *(uint64_t*)0x7fff001feeb8 = v7564;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7545;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7373;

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
    *(uint8_t*)0x7fff001feee7 = t790;
    *(uint8_t*)0x7fff001feee6 = t791;
    *(uint8_t*)0x7fff001feee5 = t792;
    *(uint8_t*)0x7fff001feee4 = t793;
    *(uint8_t*)0x7fff001feee3 = t794;
    *(uint8_t*)0x7fff001feee2 = t795;
    *(uint8_t*)0x7fff001feee1 = t796;
    *(uint64_t*)0x7fff001feee0 = v7616;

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
    *(uint8_t*)0x7fff001feeff = t797;
    *(uint8_t*)0x7fff001feefe = t798;
    *(uint8_t*)0x7fff001feefd = t799;
    *(uint8_t*)0x7fff001feefc = t800;
    *(uint8_t*)0x7fff001feefb = t801;
    *(uint8_t*)0x7fff001feefa = t802;
    *(uint8_t*)0x7fff001feef9 = t803;
    *(uint64_t*)0x7fff001feef8 = v7613;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7811;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7959;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t804;
    *(uint8_t*)0x7fff001fef0e = t805;
    *(uint8_t*)0x7fff001fef0d = t806;
    *(uint8_t*)0x7fff001fef0c = t807;
    *(uint8_t*)0x7fff001fef0b = t808;
    *(uint8_t*)0x7fff001fef0a = t809;
    *(uint8_t*)0x7fff001fef09 = t810;
    *(uint64_t*)0x7fff001fef08 = v7383;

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
    *(uint8_t*)0x7fff001fef37 = t811;
    *(uint8_t*)0x7fff001fef36 = t812;
    *(uint8_t*)0x7fff001fef35 = t813;
    *(uint8_t*)0x7fff001fef34 = t814;
    *(uint8_t*)0x7fff001fef33 = t815;
    *(uint8_t*)0x7fff001fef32 = t816;
    *(uint8_t*)0x7fff001fef31 = t817;
    *(uint64_t*)0x7fff001fef30 = v7808;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t818;
    *(uint8_t*)0x7fff001fef3e = t819;
    *(uint8_t*)0x7fff001fef3d = t820;
    *(uint8_t*)0x7fff001fef3c = t821;
    *(uint8_t*)0x7fff001fef3b = t822;
    *(uint8_t*)0x7fff001fef3a = t823;
    *(uint8_t*)0x7fff001fef39 = t824;
    *(uint64_t*)0x7fff001fef38 = v7607;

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
    *(uint8_t*)0x7fff001fef67 = t825;
    *(uint8_t*)0x7fff001fef66 = t826;
    *(uint8_t*)0x7fff001fef65 = t827;
    *(uint8_t*)0x7fff001fef64 = t828;
    *(uint8_t*)0x7fff001fef63 = t829;
    *(uint8_t*)0x7fff001fef62 = t830;
    *(uint8_t*)0x7fff001fef61 = t831;
    *(uint64_t*)0x7fff001fef60 = v7604;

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
    *(uint8_t*)0x7fff001fef7f = t832;
    *(uint8_t*)0x7fff001fef7e = t833;
    *(uint8_t*)0x7fff001fef7d = t834;
    *(uint8_t*)0x7fff001fef7c = t835;
    *(uint8_t*)0x7fff001fef7b = t836;
    *(uint8_t*)0x7fff001fef7a = t837;
    *(uint8_t*)0x7fff001fef79 = t838;
    *(uint64_t*)0x7fff001fef78 = v7610;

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
    *(uint64_t*)0x7fff001fefb0 = v7972;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t839;
    *(uint8_t*)0x7fff001fefbe = t840;
    *(uint8_t*)0x7fff001fefbd = t841;
    *(uint8_t*)0x7fff001fefbc = t842;
    *(uint8_t*)0x7fff001fefbb = t843;
    *(uint8_t*)0x7fff001fefba = t844;
    *(uint8_t*)0x7fff001fefb9 = t845;
    *(uint64_t*)0x7fff001fefb8 = v7598;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7415;

    // 0x1803e3243: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8238;

    // 0x1809df211: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8271;

    // 0x1809df222: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8292;

    // 0x1816d1913: push rbp
    *(uint8_t*)0x7fff001fee37 = t839;
    *(uint8_t*)0x7fff001fee36 = t840;
    *(uint8_t*)0x7fff001fee35 = t841;
    *(uint8_t*)0x7fff001fee34 = t842;
    *(uint8_t*)0x7fff001fee33 = t843;
    *(uint8_t*)0x7fff001fee32 = t844;
    *(uint8_t*)0x7fff001fee31 = t845;
    *(uint64_t*)0x7fff001fee30 = v7598;

    // 0x1816d1922: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2b;
    *(uint8_t*)0x7fff001fed96 = 0x84;
    *(uint8_t*)0x7fff001fed95 = 0x51;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint64_t*)0x7fff001fed90 = v8353;

    // 0x1816d1949: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x91;
    *(uint8_t*)0x7fff001fece6 = 0x95;
    *(uint8_t*)0x7fff001fece5 = 0xfb;
    *(uint8_t*)0x7fff001fece4 = 0x2d;
    *(uint8_t*)0x7fff001fece3 = 0xac;
    *(uint8_t*)0x7fff001fece2 = 0xa2;
    *(uint8_t*)0x7fff001fece1 = 0x13;
    *(uint64_t*)0x7fff001fece0 = v8372;

    // 0x1816d195a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8d4a6ddd035ebb6f;

    // 0x1816d1961: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1816d1971: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8d4a6ddd035ebb70;

    // 0x1816d197a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8425;

    // 0x1816d19b8: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x87;
    *(uint8_t*)0x7fff001fecce = 0x2f;
    *(uint8_t*)0x7fff001feccd = 0x5c;
    *(uint8_t*)0x7fff001feccc = 0xa3;
    *(uint8_t*)0x7fff001feccb = 0xfc;
    *(uint8_t*)0x7fff001fecca = 0x93;
    *(uint8_t*)0x7fff001fecc9 = 0x6f;
    *(uint64_t*)0x7fff001fecc8 = v8494;

    // 0x1816d19ce: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x30;
    *(uint8_t*)0x7fff001fecc6 = 0x6b;
    *(uint8_t*)0x7fff001fecc5 = 0x37;
    *(uint8_t*)0x7fff001fecc4 = 0x3e;
    *(uint8_t*)0x7fff001fecc3 = 0xcd;
    *(uint8_t*)0x7fff001fecc2 = 0x80;
    *(uint8_t*)0x7fff001fecc1 = 0x3c;
    *(uint64_t*)0x7fff001fecc0 = v8521;

    // 0x1816d19d9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8540;

    // 0x1816d19f3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t846;
    *(uint8_t*)0x7fff001fedb6 = t847;
    *(uint8_t*)0x7fff001fedb5 = t848;
    *(uint8_t*)0x7fff001fedb4 = t849;
    *(uint8_t*)0x7fff001fedb3 = t850;
    *(uint8_t*)0x7fff001fedb2 = t851;
    *(uint8_t*)0x7fff001fedb1 = t852;
    *(uint64_t*)0x7fff001fedb0 = v8565;

    // 0x1816d19fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t853;
    *(uint8_t*)0x7fff001fed1e = t854;
    *(uint8_t*)0x7fff001fed1d = t855;
    *(uint8_t*)0x7fff001fed1c = t856;
    *(uint8_t*)0x7fff001fed1b = t857;
    *(uint8_t*)0x7fff001fed1a = t858;
    *(uint8_t*)0x7fff001fed19 = t859;
    *(uint64_t*)0x7fff001fed18 = v8578;

    // 0x1816d1a08: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v8591;

    // 0x1816d1a14: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t860;
    *(uint8_t*)0x7fff001fed0e = t861;
    *(uint8_t*)0x7fff001fed0d = t862;
    *(uint8_t*)0x7fff001fed0c = t863;
    *(uint8_t*)0x7fff001fed0b = t864;
    *(uint8_t*)0x7fff001fed0a = t865;
    *(uint8_t*)0x7fff001fed09 = t866;
    *(uint64_t*)0x7fff001fed08 = v8604;

    // 0x1816d1a23: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xd0;
    *(uint8_t*)0x7fff001fed05 = 0x49;
    *(uint8_t*)0x7fff001fed04 = 0xbb;
    *(uint8_t*)0x7fff001fed03 = 0x13;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0x11;
    *(uint64_t*)0x7fff001fed00 = v8617;

    // 0x1816d1a32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t867;
    *(uint8_t*)0x7fff001fedce = t868;
    *(uint8_t*)0x7fff001fedcd = t869;
    *(uint8_t*)0x7fff001fedcc = t870;
    *(uint8_t*)0x7fff001fedcb = t871;
    *(uint8_t*)0x7fff001fedca = t872;
    *(uint8_t*)0x7fff001fedc9 = t873;
    *(uint64_t*)0x7fff001fedc8 = v8630;

    // 0x1816d1a3e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t874;
    *(uint8_t*)0x7fff001fecfe = t875;
    *(uint8_t*)0x7fff001fecfd = t876;
    *(uint8_t*)0x7fff001fecfc = t877;
    *(uint8_t*)0x7fff001fecfb = t878;
    *(uint8_t*)0x7fff001fecfa = t879;
    *(uint8_t*)0x7fff001fecf9 = t880;
    *(uint64_t*)0x7fff001fecf8 = v8643;

    // 0x1816d1a4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t881;
    *(uint8_t*)0x7fff001fedfe = t882;
    *(uint8_t*)0x7fff001fedfd = t883;
    *(uint8_t*)0x7fff001fedfc = t884;
    *(uint8_t*)0x7fff001fedfb = t885;
    *(uint8_t*)0x7fff001fedfa = t886;
    *(uint8_t*)0x7fff001fedf9 = t887;
    *(uint64_t*)0x7fff001fedf8 = v8656;

    // 0x1816d1a59: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t888;
    *(uint8_t*)0x7fff001fed16 = t889;
    *(uint8_t*)0x7fff001fed15 = t890;
    *(uint8_t*)0x7fff001fed14 = t891;
    *(uint8_t*)0x7fff001fed13 = t892;
    *(uint8_t*)0x7fff001fed12 = t893;
    *(uint8_t*)0x7fff001fed11 = t894;
    *(uint64_t*)0x7fff001fed10 = v8669;

    // 0x1816d1a68: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t895;
    *(uint8_t*)0x7fff001fed86 = t896;
    *(uint8_t*)0x7fff001fed85 = t897;
    *(uint8_t*)0x7fff001fed84 = t898;
    *(uint8_t*)0x7fff001fed83 = t899;
    *(uint8_t*)0x7fff001fed82 = t900;
    *(uint8_t*)0x7fff001fed81 = t901;
    *(uint64_t*)0x7fff001fed80 = v8682;

    // 0x1816d1a77: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t902;
    *(uint8_t*)0x7fff001fecf6 = t903;
    *(uint8_t*)0x7fff001fecf5 = t904;
    *(uint8_t*)0x7fff001fecf4 = t905;
    *(uint8_t*)0x7fff001fecf3 = t906;
    *(uint8_t*)0x7fff001fecf2 = t907;
    *(uint8_t*)0x7fff001fecf1 = t908;
    *(uint64_t*)0x7fff001fecf0 = v8695;

    // 0x1816d1a86: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8708;

    // 0x1816d1a95: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8721;

    // 0x1816d1aa4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8734;

    // 0x1816d1aab: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v8234;

    // 0x1816d1ac4: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x306b373ecd803cdc;

    // 0x1816d1ae9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t909;
    *(uint8_t*)0x7fff001fee26 = t910;
    *(uint8_t*)0x7fff001fee25 = t911;
    *(uint8_t*)0x7fff001fee24 = t912;
    *(uint8_t*)0x7fff001fee23 = t913;
    *(uint8_t*)0x7fff001fee22 = t914;
    *(uint8_t*)0x7fff001fee21 = t915;
    *(uint64_t*)0x7fff001fee20 = v8802;

    // 0x1816d1b04: cmp r10, r9
    *(bytes<0>*)<sym> = 0x5c1dc0ae13534ae3;

    // 0x1816d1b18: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5c1dc0ae13534ae4;

    // 0x1816d1b25: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8861;

    // 0x1816d1b3c: mov r9d, r14d
    *(bytes<0>*)<sym> = t916;

    // 0x1816d1bc6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0xd2;
    *(uint8_t*)0x7fff001fed9d = 0x2e;
    *(uint8_t*)0x7fff001fed9c = 0xa4;
    *(uint8_t*)0x7fff001fed9b = 0xfe;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0x8a;
    *(uint64_t*)0x7fff001fed98 = v9024;

    // 0x1816d1bd1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9043;

    // 0x1816d1bf1: cmp r11d, 1
    *(bytes<0>*)<sym> = 0x7c323;

    // 0x1816d1bfd: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xfff83cdc;

    // 0x1816d1c0d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9155;

    // 0x1816d1c48: cmp r12, r9
    *(bytes<0>*)<sym> = 0x1f3fd84132e56400;

    // 0x1816d1c6c: cmp r9, rax
    *(bytes<0>*)<sym> = t917;

    // 0x1816d1c6f: adc r14d, 0
    *(bytes<0>*)<sym> = t918;

    // 0x1816d1cc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9396;

    // 0x1816d1ce5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9436;

    // 0x1816d1d13: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9496;

    // 0x1816d1d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9556;

    // 0x1816d1d69: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v8366;

    // 0x1816d1d73: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xa2;
    *(uint8_t*)0x7fff001fee06 = 0x9b;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v9625;

    // 0x1816d1dfa: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9231;

    // 0x1816d1e12: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x36;
    *(uint8_t*)0x7fff001fed36 = 0x33;
    *(uint8_t*)0x7fff001fed35 = 0xc8;
    *(uint8_t*)0x7fff001fed34 = 0xa9;
    *(uint8_t*)0x7fff001fed33 = 0x14;
    *(uint8_t*)0x7fff001fed32 = 0xa5;
    *(uint8_t*)0x7fff001fed31 = 0x40;
    *(uint64_t*)0x7fff001fed30 = v9803;

    // 0x1816d1e5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t919;
    *(uint8_t*)0x7fff001fee26 = t920;
    *(uint8_t*)0x7fff001fee25 = t921;
    *(uint8_t*)0x7fff001fee24 = t922;
    *(uint8_t*)0x7fff001fee23 = t923;
    *(uint8_t*)0x7fff001fee22 = t924;
    *(uint8_t*)0x7fff001fee21 = t925;
    *(uint64_t*)0x7fff001fee20 = v9911;

    // 0x1816d1f47: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xea;
    *(uint8_t*)0x7fff001fedee = 0x16;
    *(uint8_t*)0x7fff001feded = 0x75;
    *(uint8_t*)0x7fff001fedec = 0xf2;
    *(uint8_t*)0x7fff001fedeb = 0xab;
    *(uint8_t*)0x7fff001fedea = 0x95;
    *(uint8_t*)0x7fff001fede9 = 0x91;
    *(uint64_t*)0x7fff001fede8 = v9417;

    // 0x1816d1f52: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xa7;
    *(uint8_t*)0x7fff001fed3e = 0x47;
    *(uint8_t*)0x7fff001fed3d = 0x3e;
    *(uint8_t*)0x7fff001fed3c = 0x32;
    *(uint8_t*)0x7fff001fed3b = 0xf;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0x38;
    *(uint64_t*)0x7fff001fed38 = v10190;

    // 0x1816d1f66: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v10211;

    // 0x1816d1f70: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t926;
    *(uint8_t*)0x7fff001fed26 = t927;
    *(uint8_t*)0x7fff001fed25 = t928;
    *(uint8_t*)0x7fff001fed24 = t929;
    *(uint8_t*)0x7fff001fed23 = t930;
    *(uint8_t*)0x7fff001fed22 = t931;
    *(uint8_t*)0x7fff001fed21 = t932;
    *(uint64_t*)0x7fff001fed20 = v10232;

    // 0x1816d1fc6: cmp r11, rax
    *(bytes<0>*)<sym> = t933;

    // 0x1816d1fdb: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1816d1ff6: and r9d, esi
    *(bytes<0>*)<sym> = t934;

    // 0x1816d1ff9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t935;
    *(uint8_t*)0x7fff001fed46 = t936;
    *(uint8_t*)0x7fff001fed45 = t937;
    *(uint8_t*)0x7fff001fed44 = t938;
    *(uint8_t*)0x7fff001fed43 = t939;
    *(uint8_t*)0x7fff001fed42 = t940;
    *(uint8_t*)0x7fff001fed41 = t941;
    *(uint64_t*)0x7fff001fed40 = v10366;

    // 0x1816d2068: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10496;

    // 0x1816d208f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x45;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x4a;
    *(uint8_t*)0x7fff001fed4a = 0x7b;
    *(uint8_t*)0x7fff001fed49 = 0x49;
    *(uint64_t*)0x7fff001fed48 = v10544;

    // 0x1816d209c: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1816d20d6: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001feca0 = v10615;

    // 0x1816d20f1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0xf5;
    *(uint8_t*)0x7fff001fed52 = 0xa0;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v10650;

    // 0x1816d20fc: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816d210d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10430;

    // 0x1816d213a: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001feca0 = v10615;

    // 0x1816d2160: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe2;
    *(uint8_t*)0x7fff001fed5e = 0x80;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0x99;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0x8a;
    *(uint64_t*)0x7fff001fed58 = v10783;

    // 0x1816d216d: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1816d21a7: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001feca7 = t942;
    *(uint8_t*)0x7fff001feca6 = t943;
    *(uint8_t*)0x7fff001feca5 = t944;
    *(uint8_t*)0x7fff001feca4 = t945;
    *(uint8_t*)0x7fff001feca3 = t946;
    *(uint8_t*)0x7fff001feca2 = t947;
    *(uint8_t*)0x7fff001feca1 = t948;
    *(uint64_t*)0x7fff001feca0 = v10854;

    // 0x1816d21b5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0x46;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0xa8;
    *(uint8_t*)0x7fff001fedda = 0x67;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v10880;

    // 0x1816d21d6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10928;

    // 0x1816d225e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11085;

    // 0x1816d2273: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb3094204dd903164;

    // 0x1816d2279: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816d22b6: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001feca7 = 0xb8;
    *(uint8_t*)0x7fff001feca6 = 0xb4;
    *(uint8_t*)0x7fff001feca5 = 0x62;
    *(uint8_t*)0x7fff001feca4 = 0x4;
    *(uint8_t*)0x7fff001feca3 = 0x41;
    *(uint8_t*)0x7fff001feca2 = 0x94;
    *(uint8_t*)0x7fff001feca1 = 0x9f;
    *(uint64_t*)0x7fff001feca0 = v11171;

    // 0x1816d22d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5d54e8358c88b65;

    // 0x1816d22d9: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1816d230f: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff027 = t949;
    *(uint8_t*)0x7fff001ff026 = t950;
    *(uint8_t*)0x7fff001ff025 = t951;
    *(uint8_t*)0x7fff001ff024 = t952;
    *(uint8_t*)0x7fff001ff023 = t953;
    *(uint8_t*)0x7fff001ff022 = t954;
    *(uint8_t*)0x7fff001ff021 = t955;
    *(uint64_t*)0x7fff001ff020 = v11272;

    // 0x1816d231a: mov r14d, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x1816d2332: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ec873d9f76f6772;

    // 0x1816d2338: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816d236a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x61;
    *(uint8_t*)0x7fff001fed76 = 0xf2;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v11397;

    // 0x1816d2475: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11706;

    // 0x1816d24a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11761;

    // 0x1816d2516: and edi, r10d
    *(bytes<0>*)<sym> = t957;

    // 0x1816d2520: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t958;
    *(uint8_t*)0x7fff001fed6e = t959;
    *(uint8_t*)0x7fff001fed6d = t960;
    *(uint8_t*)0x7fff001fed6c = t961;
    *(uint8_t*)0x7fff001fed6b = t962;
    *(uint8_t*)0x7fff001fed6a = t963;
    *(uint8_t*)0x7fff001fed69 = t964;
    *(uint64_t*)0x7fff001fed68 = v11923;

    // 0x1816d252a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t965;
    *(uint8_t*)0x7fff001fee0e = t966;
    *(uint8_t*)0x7fff001fee0d = t967;
    *(uint8_t*)0x7fff001fee0c = t968;
    *(uint8_t*)0x7fff001fee0b = t969;
    *(uint8_t*)0x7fff001fee0a = t970;
    *(uint8_t*)0x7fff001fee09 = t971;
    *(uint64_t*)0x7fff001fee08 = v11947;

    // 0x1816d26f5: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t972;
    *(uint8_t*)0x7fff001fee46 = t973;
    *(uint8_t*)0x7fff001fee45 = t974;
    *(uint8_t*)0x7fff001fee44 = t975;
    *(uint8_t*)0x7fff001fee43 = t976;
    *(uint8_t*)0x7fff001fee42 = t977;
    *(uint8_t*)0x7fff001fee41 = t978;
    *(uint64_t*)0x7fff001fee40 = v12526;

    // 0x1816d26f8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t979;
    *(uint8_t*)0x7fff001fee7e = t980;
    *(uint8_t*)0x7fff001fee7d = t981;
    *(uint8_t*)0x7fff001fee7c = t982;
    *(uint8_t*)0x7fff001fee7b = t983;
    *(uint8_t*)0x7fff001fee7a = t984;
    *(uint8_t*)0x7fff001fee79 = t985;
    *(uint64_t*)0x7fff001fee78 = v12135;

    // 0x1816d26fc: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t986;
    *(uint8_t*)0x7fff001feebe = t987;
    *(uint8_t*)0x7fff001feebd = t988;
    *(uint8_t*)0x7fff001feebc = t989;
    *(uint8_t*)0x7fff001feebb = t990;
    *(uint8_t*)0x7fff001feeba = t991;
    *(uint8_t*)0x7fff001feeb9 = t992;
    *(uint64_t*)0x7fff001feeb8 = v12258;

    // 0x1816d2700: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t993;
    *(uint8_t*)0x7fff001feec6 = t994;
    *(uint8_t*)0x7fff001feec5 = t995;
    *(uint8_t*)0x7fff001feec4 = t996;
    *(uint8_t*)0x7fff001feec3 = t997;
    *(uint8_t*)0x7fff001feec2 = t998;
    *(uint8_t*)0x7fff001feec1 = t999;
    *(uint64_t*)0x7fff001feec0 = v12382;

    // 0x1816d2707: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1000;
    *(uint8_t*)0x7fff001fef0e = t1001;
    *(uint8_t*)0x7fff001fef0d = t1002;
    *(uint8_t*)0x7fff001fef0c = t1003;
    *(uint8_t*)0x7fff001fef0b = t1004;
    *(uint8_t*)0x7fff001fef0a = t1005;
    *(uint8_t*)0x7fff001fef09 = t1006;
    *(uint64_t*)0x7fff001fef08 = v12463;

    // 0x1816d2733: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1007;
    *(uint8_t*)0x7fff001fef66 = t1008;
    *(uint8_t*)0x7fff001fef65 = t1009;
    *(uint8_t*)0x7fff001fef64 = t1010;
    *(uint8_t*)0x7fff001fef63 = t1011;
    *(uint8_t*)0x7fff001fef62 = t1012;
    *(uint8_t*)0x7fff001fef61 = t1013;
    *(uint64_t*)0x7fff001fef60 = v12629;

    // 0x1816d282a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1014;
    *(uint8_t*)0x7fff001fefb6 = t1015;
    *(uint8_t*)0x7fff001fefb5 = t1016;
    *(uint8_t*)0x7fff001fefb4 = t1017;
    *(uint8_t*)0x7fff001fefb3 = t1018;
    *(uint8_t*)0x7fff001fefb2 = t1019;
    *(uint8_t*)0x7fff001fefb1 = t1020;
    *(uint64_t*)0x7fff001fefb0 = v12886;

    // 0x1816d28ab: or ecx, r14d
    *(bytes<0>*)<sym> = t1021;

    // 0x1816d28ce: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t1022;
    *(uint8_t*)0x7fff001fefc6 = t1023;
    *(uint8_t*)0x7fff001fefc5 = t1024;
    *(uint8_t*)0x7fff001fefc4 = t1025;
    *(uint8_t*)0x7fff001fefc3 = t1026;
    *(uint8_t*)0x7fff001fefc2 = t1027;
    *(uint8_t*)0x7fff001fefc1 = t1028;
    *(uint64_t*)0x7fff001fefc0 = v13071;

    // 0x1816d28d5: mov qword ptr [r15 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t1029;
    *(uint8_t*)0x7fff001fefce = t1030;
    *(uint8_t*)0x7fff001fefcd = t1031;
    *(uint8_t*)0x7fff001fefcc = t1032;
    *(uint8_t*)0x7fff001fefcb = t1033;
    *(uint8_t*)0x7fff001fefca = t1034;
    *(uint8_t*)0x7fff001fefc9 = t1035;
    *(uint64_t*)0x7fff001fefc8 = v13079;

    // 0x1816d2944: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1036;
    *(uint8_t*)0x7fff001fefde = t1037;
    *(uint8_t*)0x7fff001fefdd = t1038;
    *(uint8_t*)0x7fff001fefdc = t1039;
    *(uint8_t*)0x7fff001fefdb = t1040;
    *(uint8_t*)0x7fff001fefda = t1041;
    *(uint8_t*)0x7fff001fefd9 = t1042;
    *(uint64_t*)0x7fff001fefd8 = v13201;

    // 0x1816d295c: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13230;

    // 0x1803f8499: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803f849e;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1043;

    // 0x1803f84a6: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803f84ab;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t1044;
    *(uint8_t*)0x7fff001feff6 = t1045;
    *(uint8_t*)0x7fff001feff5 = t1046;
    *(uint8_t*)0x7fff001feff4 = t1047;
    *(uint8_t*)0x7fff001feff3 = t1048;
    *(uint8_t*)0x7fff001feff2 = t1049;
    *(uint8_t*)0x7fff001feff1 = t1050;
    *(uint64_t*)0x7fff001feff0 = v13509;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t1051;
    *(uint8_t*)0x7fff001fefee = t1052;
    *(uint8_t*)0x7fff001fefed = t1053;
    *(uint8_t*)0x7fff001fefec = t1054;
    *(uint8_t*)0x7fff001fefeb = t1055;
    *(uint8_t*)0x7fff001fefea = t1056;
    *(uint8_t*)0x7fff001fefe9 = t1057;
    *(uint64_t*)0x7fff001fefe8 = v13513;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t1058;
    *(uint8_t*)0x7fff001fefe6 = t1059;
    *(uint8_t*)0x7fff001fefe5 = t1060;
    *(uint8_t*)0x7fff001fefe4 = t1061;
    *(uint8_t*)0x7fff001fefe3 = t1062;
    *(uint8_t*)0x7fff001fefe2 = t1063;
    *(uint8_t*)0x7fff001fefe1 = t1064;
    *(uint64_t*)0x7fff001fefe0 = v13533;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = t1065;
    *(uint8_t*)0x7fff001fefde = t1066;
    *(uint8_t*)0x7fff001fefdd = t1067;
    *(uint8_t*)0x7fff001fefdc = t1068;
    *(uint8_t*)0x7fff001fefdb = t1069;
    *(uint8_t*)0x7fff001fefda = t1070;
    *(uint8_t*)0x7fff001fefd9 = t1071;
    *(uint64_t*)0x7fff001fefd8 = v13523;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1072;
    *(uint8_t*)0x7fff001fefd6 = t1073;
    *(uint8_t*)0x7fff001fefd5 = t1074;
    *(uint8_t*)0x7fff001fefd4 = t1075;
    *(uint8_t*)0x7fff001fefd3 = t1076;
    *(uint8_t*)0x7fff001fefd2 = t1077;
    *(uint8_t*)0x7fff001fefd1 = t1078;
    *(uint64_t*)0x7fff001fefd0 = v13529;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t1079;
    *(uint8_t*)0x7fff001fefce = t1080;
    *(uint8_t*)0x7fff001fefcd = t1081;
    *(uint8_t*)0x7fff001fefcc = t1082;
    *(uint8_t*)0x7fff001fefcb = t1083;
    *(uint8_t*)0x7fff001fefca = t1084;
    *(uint8_t*)0x7fff001fefc9 = t1085;
    *(uint64_t*)0x7fff001fefc8 = v13487;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1086;
    *(uint8_t*)0x7fff001fefc6 = t1087;
    *(uint8_t*)0x7fff001fefc5 = t1088;
    *(uint8_t*)0x7fff001fefc4 = t1089;
    *(uint8_t*)0x7fff001fefc3 = t1090;
    *(uint8_t*)0x7fff001fefc2 = t1091;
    *(uint8_t*)0x7fff001fefc1 = t1092;
    *(uint64_t*)0x7fff001fefc0 = v13543;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t1093;
    *(uint8_t*)0x7fff001fefbe = t1094;
    *(uint8_t*)0x7fff001fefbd = t1095;
    *(uint8_t*)0x7fff001fefbc = t1096;
    *(uint8_t*)0x7fff001fefbb = t1097;
    *(uint8_t*)0x7fff001fefba = t1098;
    *(uint8_t*)0x7fff001fefb9 = t1099;
    *(uint64_t*)0x7fff001fefb8 = v13521;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v13670;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v13670;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t1100;
    *(uint8_t*)0x7fff001fefb6 = t1101;
    *(uint8_t*)0x7fff001fefb5 = t1102;
    *(uint8_t*)0x7fff001fefb4 = t1103;
    *(uint8_t*)0x7fff001fefb3 = t1104;
    *(uint8_t*)0x7fff001fefb2 = t1105;
    *(uint8_t*)0x7fff001fefb1 = t1106;
    *(uint64_t*)0x7fff001fefb0 = v13672;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13775;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t1107;
    *(uint8_t*)0x7fff001fef86 = t1108;
    *(uint8_t*)0x7fff001fef85 = t1109;
    *(uint8_t*)0x7fff001fef84 = t1110;
    *(uint8_t*)0x7fff001fef83 = t1111;
    *(uint8_t*)0x7fff001fef82 = t1112;
    *(uint8_t*)0x7fff001fef81 = t1113;
    *(uint64_t*)0x7fff001fef80 = v13717;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t1114;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t1115;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1116;
    *(uint8_t*)0x7fff001fefae = t1117;
    *(uint8_t*)0x7fff001fefad = t1118;
    *(uint8_t*)0x7fff001fefac = t1119;
    *(uint8_t*)0x7fff001fefab = t1120;
    *(uint8_t*)0x7fff001fefaa = t1121;
    *(uint8_t*)0x7fff001fefa9 = t1122;
    *(uint64_t*)0x7fff001fefa8 = v13794;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t1123;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1124;
    *(uint8_t*)0x7fff001fefa6 = t1125;
    *(uint8_t*)0x7fff001fefa5 = t1126;
    *(uint8_t*)0x7fff001fefa4 = t1127;
    *(uint8_t*)0x7fff001fefa3 = t1128;
    *(uint8_t*)0x7fff001fefa2 = t1129;
    *(uint8_t*)0x7fff001fefa1 = t1130;
    *(uint64_t*)0x7fff001fefa0 = v13515;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;
```
