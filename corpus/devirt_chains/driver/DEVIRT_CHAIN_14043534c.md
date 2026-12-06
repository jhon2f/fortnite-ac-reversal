# Devirtualized pseudocode — chain driver_14043534c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043534c` |
| seed | `0xe99b2fdd7e6d3bfa` |
| insns_emulated | `3999` |
| expected_insns | `1312` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1234 |
| raw mem_writes | 6834 |
| stmts after lifting | 2976 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 882 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4c
```

## CSE common sub-expressions

```
    t1 = (v2827 - v2805)
    t2 = (v2829 + v2848)
    t3 = (v2850 - v2811)
    t4 = (v2829 + v2959)
    t5 = (v2961 - v2811)
    t6 = (v2811 + v2805)
    t7 = (v3689 ^ v3687)
    t8 = (v3693 * v3687)
    t9 = (v3704 >> 0x3c)
   t10 = (v3713 >> 0x20)
   t11 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t12 = (v3731 ^ v3729)
   t13 = (v3746 * v3729)
   t14 = (v3757 >> 0x3c)
   t15 = (v3766 >> 0x20)
   t16 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t17 = (v3722 ^ v3700)
   t18 = (v3782 * v3687)
   t19 = (v3775 ^ v3753)
   t20 = (v3793 * v3729)
   t21 = (v3789 ^ v3800)
   t22 = (v3811 ^ v3804)
   t23 = (v3822 ^ v3820)
   t24 = (v3824 * v3820)
   t25 = (v3835 >> 0x3c)
   t26 = (v3844 >> 0x20)
   t27 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t28 = (v3853 ^ v3831)
   t29 = (v3860 * v3820)
   t30 = (v3867 ^ v3800)
   t31 = (v3878 ^ v3871)
   t32 = (v3880 | v3813)
   t33 = concat(0x0, ((v4085 == 1) ? 0x1 : 0x0))
   t34 = (v4275 ^ v4273)
   t35 = (v4277 * v4273)
   t36 = (v4288 >> 0x3c)
   t37 = (v4297 >> 0x20)
   t38 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t39 = (v4306 ^ v4284)
   t40 = (v4326 * v4273)
   t41 = (v4333 ^ v3800)
   t42 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4419)
   t44 = (v4433 ^ v4429)
   t45 = (v4435 * v4429)
   t46 = (v4446 >> 0x3c)
   t47 = (v4455 >> 0x20)
   t48 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t49 = (v4464 ^ v4442)
   t50 = (v4501 * v4429)
   t51 = (v4514 ^ v4512)
   t52 = (v4516 * v4512)
   t53 = (v4527 >> 0x3c)
   t54 = (v4536 >> 0x20)
   t55 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t56 = (v4545 ^ v4523)
   t57 = (v4552 * v4512)
   t58 = zext<?>(v4563)
   t59 = zext<?>(v4566)
   t60 = (v4559 ^ v4508)
   t61 = concat(extract<63:8>(v4420), ((v4589 == 1) ? 0x1 : 0x0))
   t62 = (v4599 ^ v4597)
   t63 = (v4603 * v4597)
   t64 = (v4614 >> 0x3c)
   t65 = (v4623 >> 0x20)
   t66 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t67 = (v4632 ^ v4610)
   t68 = (v4669 * v4597)
   t69 = (v4676 ^ v4508)
   t70 = concat(0x65178f33bc3809, ((v4695 == 1) ? 0x1 : 0x0))
   t71 = (v4705 ^ v4703)
   t72 = (v4707 * v4703)
   t73 = (v4718 >> 0x3c)
   t74 = (v4727 >> 0x20)
   t75 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t76 = (v4736 ^ v4714)
   t77 = (v4743 * v4703)
   t78 = (v4750 ^ v4508)
   t79 = zext<?>(v4761)
   t80 = concat(extract<63:8>(v4762), (((v4695 == 1) ? 0x1 : 0x0) & ((v4589 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4793)
   t83 = zext<?>(v4803)
   t84 = zext<?>(v4811)
   t85 = (v4819 * v4812)
   t86 = (v4831 + v4821)
   t87 = (v4839 - v4847)
   t88 = (v4857 + v4849)
   t89 = (v4949 * v4825)
   t90 = (v4957 + v4965)
   t91 = (v4982 - v5005)
   t92 = (v5036 + v5028)
   t93 = (v5136 * v4969)
   t94 = (v5144 - v5093)
   t95 = (v5148 - v5130)
   t96 = (v5166 + v5164)
   t97 = (v5731 ^ v5727)
   t98 = (v5733 * v5727)
   t99 = (v5744 >> 0x3c)
  t100 = (v5753 >> 0x20)
  t101 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
  t102 = (v5762 ^ v5740)
  t103 = (v5778 ^ v5776)
  t104 = (v5780 * v5776)
  t105 = (v5791 >> 0x3c)
  t106 = (v5800 >> 0x20)
  t107 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t108 = (v5769 * v5727)
  t109 = (v5809 ^ v5787)
  t110 = (v5820 * v5776)
  t111 = (v5827 ^ v5816)
  t112 = (v5840 ^ v5838)
  t113 = (v5842 * v5838)
  t114 = (v5853 >> 0x3c)
  t115 = (v5862 >> 0x20)
  t116 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
  t117 = (v5878 ^ v5831)
  t118 = (v5871 ^ v5849)
  t119 = (v5887 * v5838)
  t120 = (v5894 ^ v5816)
  t121 = (v5905 ^ v5898)
  t122 = (v5907 | v5880)
  t123 = (v5923 ^ v5921)
  t124 = (v5925 * v5921)
  t125 = (v5936 >> 0x3c)
  t126 = (v5945 >> 0x20)
  t127 = (v5947 >> (zext<64>(extract<7:0>(v5938)) & 0x3f))
  t128 = (v5954 ^ v5932)
  t129 = (v5961 * v5921)
  t130 = (v5968 ^ v5816)
  t131 = (v5979 ^ v5972)
  t132 = (v5981 | v5914)
  t133 = concat(0x0, ((v6038 == 1) ? 0x1 : 0x0))
  t134 = (v6048 ^ v6046)
  t135 = (v6050 * v6046)
  t136 = (v6061 >> 0x3c)
  t137 = (v6070 >> 0x20)
  t138 = (v6072 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
  t139 = (v6079 ^ v6057)
  t140 = (v6086 * v6046)
  t141 = (v6093 ^ v5816)
  t142 = (v6123 - v6115)
  t143 = (v6133 + v6125)
  t144 = zext<?>(v6145)
  t145 = (v6135 * v6146)
  t146 = (v6173 + v6115)
  t147 = (v6216 - v6177)
  t148 = (v6234 - v6232)
  t149 = (v6269 - v6261)
  t150 = (v6177 + v4089)
  t151 = (v6303 + v6295)
  t152 = (v6336 & v5729)
  t153 = (v6340 + v6340)
  t154 = (v5729 + v6355)
  t155 = (v6357 - v6347)
  t156 = (v6359 & v6369)
  t157 = (v6378 >> 0x2a)
  t158 = (v6338 >> 0x29)
  t159 = zext<?>(v6394)
  t160 = zext<?>(v6410)
  t161 = (v6361 & v6369)
  t162 = zext<?>(v6434)
  t163 = zext<?>(v6443)
  t164 = (v6444 << 0x2a)
  t165 = (v6452 | v6419)
  t166 = (v6466 - v6459)
  t167 = -(v6532)
  t168 = (v6532 + v6554)
  t169 = (v6468 - v6566)
  t170 = zext<?>(v6582)
  t171 = concat(extract<63:8>(v6583), (((v4359 == 1) ? 0x1 : 0x0) & v4270))
  t172 = concat(extract<63:8>(v6097), ((v4695 == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v6097), (((v4695 == 1) ? 0x1 : 0x0) & v4789))
  t174 = concat(extract<63:8>(v6097), ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v6608)
  t176 = concat(extract<63:8>(v6609), ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0))))
  t177 = concat(extract<63:8>(v6097), (((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)))
  t178 = zext<?>(v6626)
  t179 = concat(extract<63:8>(v6627), ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))))
  t180 = -(v6558)
  t181 = (v6637 * v6645)
  t182 = (v6574 - v6647)
  t183 = (v6558 + v6647)
  t184 = (v6721 - v6647)
  t185 = concat(0x95dbb2, (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0))
  t186 = concat(0x95dbb2, ((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) - zext<?>(v6769)))
  t187 = concat(0x95dbb2, (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) - zext<?>(v6769)) << 0x5))
  t188 = concat(extract<63:8>(v6627), (((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t189 = concat(extract<63:8>(v6627), ((((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) - zext<?>(v6769)) << 0x5)))
  t190 = (v6806 & v6804)
  t191 = zext<?>(v6816)
  t192 = (v6817 | v6808)
  t193 = (v6826 * v6819)
  t194 = (v6828 - v6558)
  t195 = (v6832 - v6647)
  t196 = (v6896 - v6889)
  t197 = (v6898 + v6906)
  t198 = (v6645 | v5994)
  t199 = (v6959 + v6967)
  t200 = (v6969 * v6922)
  t201 = (v6908 - v6975)
  t202 = zext<?>(v7010)
  t203 = zext<?>(v7013)
  t204 = zext<?>(v7021)
  t205 = zext<?>(v7032)
  t206 = zext<?>(v7037)
  t207 = zext<?>(v7045)
  t208 = zext<?>(v7054)
  t209 = zext<?>(v7057)
  t210 = zext<?>(v7066)
  t211 = (v7074 >> 0x1a)
  t212 = (v7083 >> 0x19)
  t213 = zext<?>(v7094)
  t214 = concat(0x0, ((v7111 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, (((~(v7128) & ~(v7132)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7136)
  t217 = zext<?>(v7147)
  t218 = zext<?>(v7152)
  t219 = zext<?>(v7161)
  t220 = (v7162 << 0x1a)
  t221 = (v7067 | v7172)
  t222 = zext<?>(v7188)
  t223 = zext<?>(v7196)
  t224 = (v7204 >> 0x34)
  t225 = (v7085 >> 0x33)
  t226 = zext<?>(v7220)
  t227 = concat(0x0, ((v7237 == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, ((v7257 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7261)
  t230 = zext<?>(v7269)
  t231 = concat(0x0, (((~(v7286) & ~(v7290)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7301)
  t233 = concat(0x0, ((v7308 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7312)
  t235 = zext<?>(v7320)
  t236 = zext<?>(v7328)
  t237 = zext<?>(v7336)
  t238 = zext<?>(v7345)
  t239 = zext<?>(v7354)
  t240 = (v7355 << 0x34)
  t241 = (v7179 & v7370)
  t242 = (v7372 | v7363)
  t243 = (v6959 - v6971)
  t244 = (v6971 + v6940)
  t245 = (v7415 + v7379)
  t246 = (v7469 + v7461)
  t247 = (v7615 - v7613)
  t248 = (v7645 + v7613)
  t249 = zext<?>(v7726)
  t250 = zext<?>(v7734)
  t251 = (v7749 - v7751)
  t252 = (v7761 + v7751)
  t253 = zext<?>(v7795)
  t254 = (v7810 >> 0x17)
  t255 = zext<?>(v7839)
  t256 = zext<?>(v7842)
  t257 = concat(0x0, (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((~(v7876) & ~(v7880)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7884)
  t260 = zext<?>(v7895)
  t261 = zext<?>(v7903)
  t262 = zext<?>(v7912)
  t263 = zext<?>(v7921)
  t264 = (v7913 << 0x17)
  t265 = (v7943 >> 0x2e)
  t266 = zext<?>(v7963)
  t267 = concat(0x0, (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7988)
  t269 = concat(0x0, ((v8009 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v8013)
  t271 = zext<?>(v8021)
  t272 = concat(0x0, (((~(v8038) & ~(v8042)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v8080)
  t274 = zext<?>(v8089)
  t275 = concat(0x0, ((v8110 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v8114)
  t277 = zext<?>(v8122)
  t278 = zext<?>(v8130)
  t279 = zext<?>(v8139)
  t280 = zext<?>(v8148)
  t281 = zext<?>(v8157)
  t282 = (v8166 & v7936)
  t283 = (v8158 << 0x2e)
  t284 = (v8168 | v8175)
  t285 = (v8189 * v8182)
  t286 = (v8182 - v8195)
  t287 = (v8205 + v8195)
  t288 = (v8191 - v8209)
  t289 = (v8211 * v6146)
  t290 = (v8209 + v8219)
  t291 = (v8219 + v8205)
  t292 = -(v8239)
  t293 = (v8241 - v8635)
  t294 = (v8653 * v8635)
  t295 = (v8655 - v8231)
  t296 = concat(extract<63:8>(v8730), (v4792 & v4789))
  t297 = zext<?>(v8751)
  t298 = (v8752 | v8743)
  t299 = (v8761 * v8754)
  t300 = (v8855 * v8832)
  t301 = (v8868 - v8862)
  t302 = (v8832 - v8862)
  t303 = (v8948 - v8941)
  t304 = (v8950 + v8958)
  t305 = (v9013 * v8994)
  t306 = (v8976 - v9015)
  t307 = (v9030 + v8958)
  t308 = (v9061 - v9059)
  t309 = (v9071 + v9063)
  t310 = (v9073 * v9081)
  t311 = (v9083 + v9059)
  t312 = (v9125 * v9081)
  t313 = (v9152 - v9087)
  t314 = (v9115 - v9133)
  t315 = (v9174 + v9166)
  t316 = (v9218 - v9188)
  t317 = (v9233 + v9225)
  t318 = (v9300 - v9302)
  t319 = (v9314 + v9302)
  t320 = (v9346 - v9339)
  t321 = (v9356 + v9348)
  t322 = (v9372 + v9366)
  t323 = (v9401 - v9399)
  t324 = (v9399 + v8968)
  t325 = (v9469 + v9467)
  t326 = (v9510 - v9502)
  t327 = (v9502 + v4089)
  t328 = (v9528 + v9520)
  t329 = (v9577 + v9569)
  t330 = (v9591 + v9599)
  t331 = (v9621 + v9133)
  t332 = (v9661 + v9653)
  t333 = (v9663 + v6317)
  t334 = (v9845 * v9843)
  t335 = (v9851 >> 0x20)
  t336 = (v9860 >> 0x3c)
  t337 = (v9853 >> (zext<64>(extract<7:0>(v9862)) & 0x3f))
  t338 = (v9869 ^ v9847)
  t339 = (v9878 * v9843)
  t340 = (v9885 ^ v9839)
  t341 = (v9841 << 0x30)
  t342 = (v9896 | v9735)
  t343 = (v9910 * v9889)
  t344 = -(v9912)
  t345 = (v9928 * v9889)
  t346 = (v9934 ^ v9839)
  t347 = (v9936 ^ v9930)
  t348 = (v9950 * v9889)
  t349 = (v9956 - v9952)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2050)
  t358 = extract<55:48>(v2050)
  t359 = extract<47:40>(v2050)
  t360 = extract<39:32>(v2050)
  t361 = extract<31:24>(v2050)
  t362 = extract<23:16>(v2050)
  t363 = extract<15:8>(v2050)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2056)
  t379 = extract<55:48>(v2056)
  t380 = extract<47:40>(v2056)
  t381 = extract<39:32>(v2056)
  t382 = extract<31:24>(v2056)
  t383 = extract<23:16>(v2056)
  t384 = extract<15:8>(v2056)
  t385 = extract<63:56>(v2051)
  t386 = extract<55:48>(v2051)
  t387 = extract<47:40>(v2051)
  t388 = extract<39:32>(v2051)
  t389 = extract<31:24>(v2051)
  t390 = extract<23:16>(v2051)
  t391 = extract<15:8>(v2051)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2055)
  t400 = extract<55:48>(v2055)
  t401 = extract<47:40>(v2055)
  t402 = extract<39:32>(v2055)
  t403 = extract<31:24>(v2055)
  t404 = extract<23:16>(v2055)
  t405 = extract<15:8>(v2055)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2403)
  t414 = extract<55:48>(v2403)
  t415 = extract<47:40>(v2403)
  t416 = extract<39:32>(v2403)
  t417 = extract<31:24>(v2403)
  t418 = extract<23:16>(v2403)
  t419 = extract<15:8>(v2403)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2805)
  t435 = extract<55:48>(v2805)
  t436 = extract<47:40>(v2805)
  t437 = extract<39:32>(v2805)
  t438 = extract<31:24>(v2805)
  t439 = extract<23:16>(v2805)
  t440 = extract<15:8>(v2805)
  t441 = extract<63:56>(v3691)
  t442 = extract<55:48>(v3691)
  t443 = extract<47:40>(v3691)
  t444 = extract<39:32>(v3691)
  t445 = extract<31:24>(v3691)
  t446 = extract<23:16>(v3691)
  t447 = extract<15:8>(v3691)
  t448 = extract<63:56>(v4102)
  t449 = extract<55:48>(v4102)
  t450 = extract<47:40>(v4102)
  t451 = extract<39:32>(v4102)
  t452 = extract<31:24>(v4102)
  t453 = extract<23:16>(v4102)
  t454 = extract<15:8>(v4102)
  t455 = extract<63:56>(v4128)
  t456 = extract<55:48>(v4128)
  t457 = extract<47:40>(v4128)
  t458 = extract<39:32>(v4128)
  t459 = extract<31:24>(v4128)
  t460 = extract<23:16>(v4128)
  t461 = extract<15:8>(v4128)
  t462 = extract<63:56>(v4141)
  t463 = extract<55:48>(v4141)
  t464 = extract<47:40>(v4141)
  t465 = extract<39:32>(v4141)
  t466 = extract<31:24>(v4141)
  t467 = extract<23:16>(v4141)
  t468 = extract<15:8>(v4141)
  t469 = extract<63:56>(v4154)
  t470 = extract<55:48>(v4154)
  t471 = extract<47:40>(v4154)
  t472 = extract<39:32>(v4154)
  t473 = extract<31:24>(v4154)
  t474 = extract<23:16>(v4154)
  t475 = extract<15:8>(v4154)
  t476 = extract<63:56>(v4169)
  t477 = extract<55:48>(v4169)
  t478 = extract<47:40>(v4169)
  t479 = extract<39:32>(v4169)
  t480 = extract<31:24>(v4169)
  t481 = extract<23:16>(v4169)
  t482 = extract<15:8>(v4169)
  t483 = extract<63:56>(v4182)
  t484 = extract<55:48>(v4182)
  t485 = extract<47:40>(v4182)
  t486 = extract<39:32>(v4182)
  t487 = extract<31:24>(v4182)
  t488 = extract<23:16>(v4182)
  t489 = extract<15:8>(v4182)
  t490 = extract<63:56>(v4195)
  t491 = extract<55:48>(v4195)
  t492 = extract<47:40>(v4195)
  t493 = extract<39:32>(v4195)
  t494 = extract<31:24>(v4195)
  t495 = extract<23:16>(v4195)
  t496 = extract<15:8>(v4195)
  t497 = extract<63:56>(v4208)
  t498 = extract<55:48>(v4208)
  t499 = extract<47:40>(v4208)
  t500 = extract<39:32>(v4208)
  t501 = extract<31:24>(v4208)
  t502 = extract<23:16>(v4208)
  t503 = extract<15:8>(v4208)
  t504 = extract<63:56>(v4236)
  t505 = extract<55:48>(v4236)
  t506 = extract<47:40>(v4236)
  t507 = extract<39:32>(v4236)
  t508 = extract<31:24>(v4236)
  t509 = extract<23:16>(v4236)
  t510 = extract<15:8>(v4236)
  t511 = extract<31:0>(v4264)
  t512 = extract<63:56>(v4167)
  t513 = extract<55:48>(v4167)
  t514 = extract<47:40>(v4167)
  t515 = extract<39:32>(v4167)
  t516 = extract<31:24>(v4167)
  t517 = extract<23:16>(v4167)
  t518 = extract<15:8>(v4167)
  t519 = (v4337 - v4344)
  t520 = extract<31:0>(v4417)
  t521 = extract<63:56>(v4473)
  t522 = extract<55:48>(v4473)
  t523 = extract<47:40>(v4473)
  t524 = extract<39:32>(v4473)
  t525 = extract<31:24>(v4473)
  t526 = extract<23:16>(v4473)
  t527 = extract<15:8>(v4473)
  t528 = (v4563 & v4419)
  t529 = (v4574 - v4581)
  t530 = (v4680 - v4687)
  t531 = extract<31:0>(v4697)
  t532 = (v4754 - v4771)
  t533 = extract<31:0>(v4783)
  t534 = (((v4695 == 1) ? 0x1 : 0x0) & ((v4589 == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v4792)
  t536 = extract<31:24>(v4793)
  t537 = extract<23:16>(v4793)
  t538 = extract<15:8>(v4793)
  t539 = (v4793 & extract<31:0>(v4783))
  t540 = (v4803 | v4566)
  t541 = extract<63:56>(v4825)
  t542 = extract<55:48>(v4825)
  t543 = extract<47:40>(v4825)
  t544 = extract<39:32>(v4825)
  t545 = extract<31:24>(v4811)
  t546 = extract<23:16>(v4811)
  t547 = extract<15:8>(v4811)
  t548 = extract<63:56>(v6097)
  t549 = extract<55:48>(v6097)
  t550 = extract<47:40>(v6097)
  t551 = extract<39:32>(v6097)
  t552 = extract<31:24>(v6097)
  t553 = extract<23:16>(v6097)
  t554 = extract<15:8>(v6097)
  t555 = (extract<31:0>(v6044) & 0x1)
  t556 = extract<63:56>(v6146)
  t557 = extract<55:48>(v6146)
  t558 = extract<47:40>(v6146)
  t559 = extract<39:32>(v6146)
  t560 = extract<31:24>(v6145)
  t561 = extract<23:16>(v6145)
  t562 = extract<15:8>(v6145)
  t563 = extract<63:56>(v6317)
  t564 = extract<55:48>(v6317)
  t565 = extract<47:40>(v6317)
  t566 = extract<39:32>(v6317)
  t567 = extract<31:24>(v6317)
  t568 = extract<23:16>(v6317)
  t569 = extract<15:8>(v6317)
  t570 = (extract<31:0>(v6387) & 0x385967)
  t571 = (v6371 - v6355)
  t572 = (extract<31:0>(v6380) + zext<?>(v6404))
  t573 = (v6371 - v6419)
  t574 = (v6410 - (v6394 + zext<?>(v6428)))
  t575 = (v6434 + 0x3c2cb3)
  t576 = extract<31:0>(v6585)
  t577 = extract<31:0>(v6618)
  t578 = ((((v4359 == 1) ? 0x1 : 0x0) & v4270) - (((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)))
  t579 = ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))))
  t580 = ((((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) - zext<?>(v6769)) << 0x5))
  t581 = zext<?>(v6815)
  t582 = extract<63:56>(v6868)
  t583 = extract<55:48>(v6868)
  t584 = extract<47:40>(v6868)
  t585 = extract<39:32>(v6868)
  t586 = extract<31:24>(v6868)
  t587 = extract<23:16>(v6868)
  t588 = extract<15:8>(v6868)
  t589 = extract<63:56>(v6922)
  t590 = extract<55:48>(v6922)
  t591 = extract<47:40>(v6922)
  t592 = extract<39:32>(v6922)
  t593 = extract<31:24>(v6922)
  t594 = extract<23:16>(v6922)
  t595 = extract<15:8>(v6922)
  t596 = extract<31:0>(v7008)
  t597 = (v7010 & 0x14c85f)
  t598 = (v7013 + v7013)
  t599 = extract<31:0>((v7008 + v7030))
  t600 = (v7032 & 0x3ffffff)
  t601 = -(v7021)
  t602 = extract<31:0>((v7008 + v7046))
  t603 = (v7054 + 0x214c85f)
  t604 = (v7057 & 0x3ffffff)
  t605 = (extract<31:0>(v7087) & 0xf15967)
  t606 = (v7037 - 0x214c85f)
  t607 = (v7066 - v7037)
  t608 = (extract<31:0>(v7076) + extract<31:0>(v7117))
  t609 = extract<31:0>((v7137 + v7145))
  t610 = (v7147 - v7094)
  t611 = (v7152 - extract<31:0>(v7134))
  t612 = (v7147 & 0x3ffffff)
  t613 = (v7161 & 0x3ffffff)
  t614 = (extract<31:0>(v7213) & 0x390)
  t615 = (v7188 - 0x78acb3)
  t616 = (v7136 & 0x3ffffff)
  t617 = (extract<31:0>(v7259) & extract<31:0>(v7117))
  t618 = (v7261 | extract<31:0>(v7243))
  t619 = (v7196 - v7188)
  t620 = (v7094 + extract<31:0>(v7134))
  t621 = (extract<31:0>(v7310) & extract<31:0>(v7134))
  t622 = (v7312 | extract<31:0>(v7292))
  t623 = (v7320 | v7220)
  t624 = (v7269 + extract<31:0>(v7206))
  t625 = (v7336 - v7328)
  t626 = (v7345 + 0x1c8)
  t627 = extract<63:56>(v7379)
  t628 = extract<55:48>(v7379)
  t629 = extract<47:40>(v7379)
  t630 = extract<39:32>(v7379)
  t631 = extract<31:24>(v7379)
  t632 = extract<23:16>(v7379)
  t633 = extract<15:8>(v7379)
  t634 = extract<63:56>(v7485)
  t635 = extract<55:48>(v7485)
  t636 = extract<47:40>(v7485)
  t637 = extract<39:32>(v7485)
  t638 = extract<31:24>(v7485)
  t639 = extract<23:16>(v7485)
  t640 = extract<15:8>(v7485)
  t641 = extract<63:56>(v7660)
  t642 = extract<55:48>(v7660)
  t643 = extract<47:40>(v7660)
  t644 = extract<39:32>(v7660)
  t645 = extract<31:24>(v7660)
  t646 = extract<23:16>(v7660)
  t647 = extract<15:8>(v7660)
  t648 = extract<31:0>(v7724)
  t649 = extract<63:56>(v7765)
  t650 = extract<55:48>(v7765)
  t651 = extract<47:40>(v7765)
  t652 = extract<39:32>(v7765)
  t653 = extract<31:24>(v7765)
  t654 = extract<23:16>(v7765)
  t655 = extract<15:8>(v7765)
  t656 = (v7734 & 0x7fffff)
  t657 = extract<31:0>(v7814)
  t658 = -(v7795)
  t659 = (v7839 + extract<31:0>(v7865))
  t660 = (v7884 & 0x7fffff)
  t661 = (v7884 - v7842)
  t662 = (v7903 - extract<31:0>(v7882))
  t663 = (0x7fffff & v7912)
  t664 = extract<31:0>(v7945)
  t665 = -(v7895)
  t666 = (extract<31:0>(v7814) + extract<31:0>(v7865))
  t667 = (v7988 & 0x7fffff)
  t668 = (extract<31:0>(v8011) & extract<31:0>(v7865))
  t669 = (v8013 | extract<31:0>(v7986))
  t670 = (v7921 - v7895)
  t671 = (v7842 + extract<31:0>(v7882))
  t672 = -(v8080)
  t673 = (v8089 & 0x7fffff)
  t674 = (extract<31:0>(v8112) & extract<31:0>(v7882))
  t675 = (v8114 | extract<31:0>(v8061))
  t676 = (v8122 + v7963)
  t677 = (v8139 + v8021)
  t678 = (v8148 - v8130)
  t679 = extract<63:56>(v8505)
  t680 = extract<55:48>(v8505)
  t681 = extract<47:40>(v8505)
  t682 = extract<39:32>(v8505)
  t683 = extract<31:24>(v8505)
  t684 = extract<23:16>(v8505)
  t685 = extract<15:8>(v8505)
  t686 = extract<63:56>(v8518)
  t687 = extract<55:48>(v8518)
  t688 = extract<47:40>(v8518)
  t689 = extract<39:32>(v8518)
  t690 = extract<31:24>(v8518)
  t691 = extract<23:16>(v8518)
  t692 = extract<15:8>(v8518)
  t693 = extract<63:56>(v8531)
  t694 = extract<55:48>(v8531)
  t695 = extract<47:40>(v8531)
  t696 = extract<39:32>(v8531)
  t697 = extract<31:24>(v8531)
  t698 = extract<23:16>(v8531)
  t699 = extract<15:8>(v8531)
  t700 = extract<63:56>(v8555)
  t701 = extract<55:48>(v8555)
  t702 = extract<47:40>(v8555)
  t703 = extract<39:32>(v8555)
  t704 = extract<31:24>(v8555)
  t705 = extract<23:16>(v8555)
  t706 = extract<15:8>(v8555)
  t707 = extract<63:56>(v8568)
  t708 = extract<55:48>(v8568)
  t709 = extract<47:40>(v8568)
  t710 = extract<39:32>(v8568)
  t711 = extract<31:24>(v8568)
  t712 = extract<23:16>(v8568)
  t713 = extract<15:8>(v8568)
  t714 = extract<63:56>(v8711)
  t715 = extract<55:48>(v8711)
  t716 = extract<47:40>(v8711)
  t717 = extract<39:32>(v8711)
  t718 = extract<31:24>(v8711)
  t719 = extract<23:16>(v8711)
  t720 = extract<15:8>(v8711)
  t721 = (v4792 & v4789)
  t722 = zext<?>(v8750)
  t723 = extract<63:56>(v8920)
  t724 = extract<55:48>(v8920)
  t725 = extract<47:40>(v8920)
  t726 = extract<39:32>(v8920)
  t727 = extract<31:24>(v8920)
  t728 = extract<23:16>(v8920)
  t729 = extract<15:8>(v8920)
  t730 = extract<63:56>(v9015)
  t731 = extract<55:48>(v9015)
  t732 = extract<47:40>(v9015)
  t733 = extract<39:32>(v9015)
  t734 = extract<31:24>(v9015)
  t735 = extract<23:16>(v9015)
  t736 = extract<15:8>(v9015)
  t737 = extract<63:56>(v9038)
  t738 = extract<55:48>(v9038)
  t739 = extract<47:40>(v9038)
  t740 = extract<39:32>(v9038)
  t741 = extract<31:24>(v9038)
  t742 = extract<23:16>(v9038)
  t743 = extract<15:8>(v9038)
  t744 = extract<63:56>(v9133)
  t745 = extract<55:48>(v9133)
  t746 = extract<47:40>(v9133)
  t747 = extract<39:32>(v9133)
  t748 = extract<31:24>(v9133)
  t749 = extract<23:16>(v9133)
  t750 = extract<15:8>(v9133)
  t751 = extract<63:56>(v9279)
  t752 = extract<55:48>(v9279)
  t753 = extract<47:40>(v9279)
  t754 = extract<39:32>(v9279)
  t755 = extract<31:24>(v9279)
  t756 = extract<23:16>(v9279)
  t757 = extract<15:8>(v9279)
  t758 = extract<63:56>(v9318)
  t759 = extract<55:48>(v9318)
  t760 = extract<47:40>(v9318)
  t761 = extract<39:32>(v9318)
  t762 = extract<31:24>(v9318)
  t763 = extract<23:16>(v9318)
  t764 = extract<15:8>(v9318)
  t765 = extract<63:56>(v9380)
  t766 = extract<55:48>(v9380)
  t767 = extract<47:40>(v9380)
  t768 = extract<39:32>(v9380)
  t769 = extract<31:24>(v9380)
  t770 = extract<23:16>(v9380)
  t771 = extract<15:8>(v9380)
  t772 = extract<63:56>(v9483)
  t773 = extract<55:48>(v9483)
  t774 = extract<47:40>(v9483)
  t775 = extract<39:32>(v9483)
  t776 = extract<31:24>(v9483)
  t777 = extract<23:16>(v9483)
  t778 = extract<15:8>(v9483)
  t779 = extract<63:56>(v9544)
  t780 = extract<55:48>(v9544)
  t781 = extract<47:40>(v9544)
  t782 = extract<39:32>(v9544)
  t783 = extract<31:24>(v9544)
  t784 = extract<23:16>(v9544)
  t785 = extract<15:8>(v9544)
  t786 = extract<63:56>(v9717)
  t787 = extract<55:48>(v9717)
  t788 = extract<47:40>(v9717)
  t789 = extract<39:32>(v9717)
  t790 = extract<31:24>(v9717)
  t791 = extract<23:16>(v9717)
  t792 = extract<15:8>(v9717)
  t793 = extract<63:56>(v9725)
  t794 = extract<55:48>(v9725)
  t795 = extract<47:40>(v9725)
  t796 = extract<39:32>(v9725)
  t797 = extract<31:24>(v9725)
  t798 = extract<23:16>(v9725)
  t799 = extract<15:8>(v9725)
  t800 = extract<63:56>(v9757)
  t801 = extract<55:48>(v9757)
  t802 = extract<47:40>(v9757)
  t803 = extract<39:32>(v9757)
  t804 = extract<31:24>(v9757)
  t805 = extract<23:16>(v9757)
  t806 = extract<15:8>(v9757)
  t807 = extract<63:56>(v9755)
  t808 = extract<55:48>(v9755)
  t809 = extract<47:40>(v9755)
  t810 = extract<39:32>(v9755)
  t811 = extract<31:24>(v9755)
  t812 = extract<23:16>(v9755)
  t813 = extract<15:8>(v9755)
  t814 = extract<7:0>(v9903)
  t815 = (0x2 * extract<7:0>(v9903))
  t816 = (0x3 * extract<7:0>(v9903))
  t817 = (0x4 * extract<7:0>(v9903))
  t818 = (0x5 * extract<7:0>(v9903))
  t819 = (0x6 * extract<7:0>(v9903))
  t820 = (0x7 * extract<7:0>(v9903))
  t821 = (0x8 * extract<7:0>(v9903))
  t822 = (0x9 * extract<7:0>(v9903))
  t823 = (0xa * extract<7:0>(v9903))
  t824 = (0xb * extract<7:0>(v9903))
  t825 = (0xc * extract<7:0>(v9903))
  t826 = (0xd * extract<7:0>(v9903))
  t827 = (0xe * extract<7:0>(v9903))
  t828 = (0xf * extract<7:0>(v9903))
  t829 = (0x10 * extract<7:0>(v9903))
  t830 = (0x11 * extract<7:0>(v9903))
  t831 = (0x12 * extract<7:0>(v9903))
  t832 = (0x13 * extract<7:0>(v9903))
  t833 = (0x14 * extract<7:0>(v9903))
  t834 = (0x15 * extract<7:0>(v9903))
  t835 = (0x16 * extract<7:0>(v9903))
  t836 = (0x17 * extract<7:0>(v9903))
  t837 = (0x18 * extract<7:0>(v9903))
  t838 = (0x19 * extract<7:0>(v9903))
  t839 = (0x1a * extract<7:0>(v9903))
  t840 = (0x1b * extract<7:0>(v9903))
  t841 = (0x1c * extract<7:0>(v9903))
  t842 = (0x1d * extract<7:0>(v9903))
  t843 = (0x1e * extract<7:0>(v9903))
  t844 = (0x1f * extract<7:0>(v9903))
  t845 = (0x20 * extract<7:0>(v9903))
  t846 = (0x21 * extract<7:0>(v9903))
  t847 = (0x22 * extract<7:0>(v9903))
  t848 = (0x23 * extract<7:0>(v9903))
  t849 = (0x24 * extract<7:0>(v9903))
  t850 = (0x25 * extract<7:0>(v9903))
  t851 = (0x26 * extract<7:0>(v9903))
  t852 = (0x27 * extract<7:0>(v9903))
  t853 = (0x28 * extract<7:0>(v9903))
  t854 = (0x29 * extract<7:0>(v9903))
  t855 = (0x2a * extract<7:0>(v9903))
  t856 = (0x2b * extract<7:0>(v9903))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426679ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142262222: mov rbp, rsp
    rbp = v2770;

    // 0x14226222c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14226223b: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142262243: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14226225b: mov rdx, rax
    rdx = v2818;

    // 0x142262268: sub rax, rsi
    rax = t1;

    // 0x142262279: lea rcx, [rax + r8]
    rcx = t2;

    // 0x14226227d: sub rcx, r15
    rcx = t3;

    // 0x142262284: mov r10, rdx
    r10 = v2825;

    // 0x1422622e1: add rax, rdi
    rax = t4;

    // 0x1422622e4: sub rax, r15
    rax = t5;

    // 0x1422622e7: sub rax, rcx
    rax = v2969;

    // 0x1422622f1: add r15, rsi
    r15 = t6;

    // 0x1422622f4: add r15, rcx
    r15 = v2991;

    // 0x1422622f7: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422622ff: add r15, rax
    r15 = v2999;

    // 0x142262302: mov rax, rcx
    rax = v3007;

    // 0x142262305: mov rsi, rcx
    rsi = v3007;

    // 0x142262469: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142262471: mov r14, r12
    r14 = v2673;

    // 0x14226247b: mov rsi, rdx
    rsi = v3421;

    // 0x1422624f1: mov rcx, r8
    rcx = v3563;

    // 0x14226251f: add rcx, rdx
    rcx = v3612;

    // 0x142262522: mov r12, rcx
    r12 = v3624;

    // 0x142262539: mov rax, r8
    rax = v3563;

    // 0x142262553: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x142262561: mov rax, rcx
    rax = v3685;

    // 0x142262564: mov rdi, rcx
    rdi = v3685;

    // 0x142262567: xor rax, r10
    rax = t7;

    // 0x14226256a: imul rax, r10
    rax = t8;

    // 0x14226256e: mov rcx, rax
    rcx = v3700;

    // 0x142262571: shr rcx, 0x3c
    rcx = t9;

    // 0x142262575: mov rdx, rax
    rdx = v3700;

    // 0x142262578: shr rdx, 0x20
    rdx = t10;

    // 0x14226257c: shr rdx, cl
    rdx = t11;

    // 0x142262589: mov rsi, rdi
    rsi = v3691;

    // 0x14226258c: mov r14, rdi
    r14 = v3691;

    // 0x142262593: xor rsi, r8
    rsi = t12;

    // 0x142262596: imul rsi, r8
    rsi = t13;

    // 0x14226259a: mov rcx, rsi
    rcx = v3753;

    // 0x14226259d: shr rcx, 0x3c
    rcx = t14;

    // 0x1422625a1: mov rdi, rsi
    rdi = v3753;

    // 0x1422625a4: shr rdi, 0x20
    rdi = t15;

    // 0x1422625a8: shr rdi, cl
    rdi = t16;

    // 0x1422625ab: xor rdx, rax
    rdx = t17;

    // 0x1422625ae: imul rdx, r10
    rdx = t18;

    // 0x1422625b2: xor rdi, rsi
    rdi = t19;

    // 0x1422625b5: imul rdi, r8
    rdi = t20;

    // 0x1422625b9: xor rdx, rdi
    rdx = t21;

    // 0x1422625c6: xor rax, rdx
    rax = t22;

    // 0x1422625d3: mov rsi, r14
    rsi = v3733;

    // 0x1422625d6: xor rsi, rdx
    rsi = t23;

    // 0x1422625d9: imul rsi, rdx
    rsi = t24;

    // 0x1422625dd: mov rcx, rsi
    rcx = v3831;

    // 0x1422625e0: shr rcx, 0x3c
    rcx = t25;

    // 0x1422625e4: mov r8, rsi
    r8 = v3831;

    // 0x1422625e7: shr r8, 0x20
    r8 = t26;

    // 0x1422625eb: shr r8, cl
    r8 = t27;

    // 0x1422625ee: xor r8, rsi
    r8 = t28;

    // 0x1422625f1: imul r8, rdx
    r8 = t29;

    // 0x1422625f5: xor r8, rdi
    r8 = t30;

    // 0x142262602: xor rcx, r8
    rcx = t31;

    // 0x14226260c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3059;

    // 0x142262614: mov r10, qword ptr [rbp - 0x60]
    r10 = v3097;

    // 0x14226261c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3135;

    // 0x142262628: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3173;

    // 0x142262634: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3211;

    // 0x142262640: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3249;

    // 0x14226264c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3287;

    // 0x142262658: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3325;

    // 0x14226267d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3505;

    // 0x142262689: imul r12, qword ptr [rbp - 0x58]
    r12 = v3632;

    // 0x142262697: or rcx, rax
    rcx = t32;

    // 0x14226269a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x1422626a1: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1422626ab: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1422626c1: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x1422626cc: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x1422626d7: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x1422626e5: mov r12, qword ptr [rcx + 0xf8]
    r12 = v2053;

    // 0x1422626ec: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x1422626fa: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x142262708: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x142262716: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x142262736: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2805;

    // 0x14226274c: mov rsi, r15
    rsi = v4238;

    // 0x14226274f: sete dl
    rdx = t33;

    // 0x14226275f: mov r8, qword ptr [rbp - 0x48]
    r8 = v3691;

    // 0x142262763: xor r8, r15
    r8 = t34;

    // 0x142262766: imul r8, r15
    r8 = t35;

    // 0x14226276a: mov rcx, r8
    rcx = v4284;

    // 0x14226276d: shr rcx, 0x3c
    rcx = t36;

    // 0x142262771: mov r10, r8
    r10 = v4284;

    // 0x142262774: shr r10, 0x20
    r10 = t37;

    // 0x142262778: shr r10, cl
    r10 = t38;

    // 0x14226277b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3912;

    // 0x142262783: xor r10, r8
    r10 = t39;

    // 0x142262786: imul r10, r15
    r10 = t40;

    // 0x14226278a: xor r10, rdi
    r10 = t41;

    // 0x14226279c: mov rcx, rsi
    rcx = v4262;

    // 0x14226279f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3929;

    // 0x1422627a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3946;

    // 0x1422627af: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3963;

    // 0x1422627b7: mov rax, qword ptr [rbp - 0x38]
    rax = v3980;

    // 0x1422627bf: mov r10, rcx
    r10 = v4361;

    // 0x1422627c2: sete dl
    rdx = t42;

    // 0x1422627c5: mov r9d, edx
    r9 = t43;

    // 0x1422627d8: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4154;

    // 0x1422627df: mov rdi, r8
    rdi = v4431;

    // 0x1422627e2: xor rdi, rdx
    rdi = t44;

    // 0x1422627e5: imul rdi, rdx
    rdi = t45;

    // 0x1422627e9: mov rcx, rdi
    rcx = v4442;

    // 0x1422627ec: shr rcx, 0x3c
    rcx = t46;

    // 0x1422627f0: mov rax, rdi
    rax = v4442;

    // 0x1422627f3: shr rax, 0x20
    rax = t47;

    // 0x1422627f7: shr rax, cl
    rax = t48;

    // 0x1422627fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3997;

    // 0x1422627fe: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4182;

    // 0x142262809: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3393;

    // 0x142262814: mov r14, r10
    r14 = v4415;

    // 0x142262817: xor rax, rdi
    rax = t49;

    // 0x14226281a: imul rax, rdx
    rax = t50;

    // 0x142262828: mov rsi, r8
    rsi = v4431;

    // 0x14226282b: xor rsi, rdx
    rsi = t51;

    // 0x14226282e: imul rsi, rdx
    rsi = t52;

    // 0x142262832: mov rcx, rsi
    rcx = v4523;

    // 0x142262835: shr rcx, 0x3c
    rcx = t53;

    // 0x142262839: mov rdi, rsi
    rdi = v4523;

    // 0x14226283c: shr rdi, 0x20
    rdi = t54;

    // 0x142262840: shr rdi, cl
    rdi = t55;

    // 0x142262843: xor rdi, rsi
    rdi = t56;

    // 0x142262846: imul rdi, rdx
    rdi = t57;

    // 0x14226284a: mov edx, dword ptr [rbp - 0x78]
    rdx = t58;

    // 0x14226284d: and edx, r9d
    rdx = t59;

    // 0x142262850: xor rdi, rax
    rdi = t60;

    // 0x142262860: sete r9b
    r9 = t61;

    // 0x142262872: mov rdi, r8
    rdi = v4431;

    // 0x142262875: mov r11, r8
    r11 = v4431;

    // 0x142262878: xor rdi, rsi
    rdi = t62;

    // 0x14226287b: imul rdi, rsi
    rdi = t63;

    // 0x14226287f: mov rcx, rdi
    rcx = v4610;

    // 0x142262882: shr rcx, 0x3c
    rcx = t64;

    // 0x142262886: mov r8, rdi
    r8 = v4610;

    // 0x142262889: shr r8, 0x20
    r8 = t65;

    // 0x14226288d: shr r8, cl
    r8 = t66;

    // 0x142262890: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3363;

    // 0x142262897: mov r10, qword ptr [rbp - 0x98]
    r10 = v4026;

    // 0x1422628a2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4043;

    // 0x1422628a6: mov r10, qword ptr [rbp - 0x88]
    r10 = v3535;

    // 0x1422628b1: xor r8, rdi
    r8 = t67;

    // 0x1422628b4: imul r8, rsi
    r8 = t68;

    // 0x1422628b8: xor r8, rax
    r8 = t69;

    // 0x1422628c8: sete r10b
    r10 = t70;

    // 0x1422628da: mov rdi, r11
    rdi = v4601;

    // 0x1422628dd: xor rdi, rsi
    rdi = t71;

    // 0x1422628e0: imul rdi, rsi
    rdi = t72;

    // 0x1422628e4: mov rcx, rdi
    rcx = v4714;

    // 0x1422628e7: shr rcx, 0x3c
    rcx = t73;

    // 0x1422628eb: mov r8, rdi
    r8 = v4714;

    // 0x1422628ee: shr r8, 0x20
    r8 = t74;

    // 0x1422628f2: shr r8, cl
    r8 = t75;

    // 0x1422628f5: xor r8, rdi
    r8 = t76;

    // 0x1422628f8: imul r8, rsi
    r8 = t77;

    // 0x1422628fc: xor r8, rax
    r8 = t78;

    // 0x1422628ff: mov eax, r10d
    rax = t79;

    // 0x142262902: and al, r9b
    rax = t80;

    // 0x142262917: sete cl
    rcx = t81;

    // 0x142262920: movzx eax, al
    rax = t82;

    // 0x142262929: and eax, ecx
    rax = t83;

    // 0x14226292b: or eax, edx
    rax = t84;

    // 0x14226292d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3666;

    // 0x142262934: imul rcx, rax
    rcx = t85;

    // 0x142262938: mov rsi, rax
    rsi = v4812;

    // 0x14226293b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3449;

    // 0x142262942: mov rax, qword ptr [rbp - 0xb0]
    rax = v3636;

    // 0x14226294c: add rax, rcx
    rax = t86;

    // 0x14226294f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4058;

    // 0x142262956: sub rax, r10
    rax = t87;

    // 0x142262963: add r8, rax
    r8 = t88;

    // 0x142262973: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3563;

    // 0x14226297a: mov rax, r9
    rax = v4876;

    // 0x14226299d: mov r15, qword ptr [rbp - 0x70]
    r15 = v2825;

    // 0x1422629a5: add rax, rdx
    rax = v4908;

    // 0x1422629c8: imul rdx, rsi
    rdx = t89;

    // 0x1422629cc: mov rbx, rsi
    rbx = v4825;

    // 0x1422629d3: add rcx, rdx
    rcx = t90;

    // 0x1422629de: mov r12, qword ptr [rbp - 0x58]
    r12 = v2927;

    // 0x1422629e2: imul rax, r12
    rax = v4922;

    // 0x1422629f0: sub rcx, rax
    rcx = t91;

    // 0x1422629fd: add rax, rcx
    rax = t92;

    // 0x142262a00: mov r10, rax
    r10 = v5038;

    // 0x142262a10: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3007;

    // 0x142262a1e: mov rcx, rsi
    rcx = v5061;

    // 0x142262a21: mov r11, rsi
    r11 = v5061;

    // 0x142262a55: add rcx, rsi
    rcx = v5110;

    // 0x142262a58: imul rcx, r12
    rcx = v5122;

    // 0x142262a5c: mov rax, r11
    rax = v5071;

    // 0x142262a65: imul rax, rbx
    rax = t93;

    // 0x142262a69: sub rax, r9
    rax = t94;

    // 0x142262a6c: sub rax, rcx
    rax = t95;

    // 0x142262a6f: mov rsi, rax
    rsi = v5156;

    // 0x142262a7c: add rax, rsi
    rax = t96;

    // 0x142262a85: mov r15, qword ptr [rbp - 0x138]
    r15 = v2908;

    // 0x142262a90: add r9, rax
    r9 = v5184;

    // 0x142262ac4: imul rsi, r12
    rsi = v5245;

    // 0x142262ad5: mov r14, r13
    r14 = v2807;

    // 0x142262b02: mov rbx, rcx
    rbx = v5312;

    // 0x142262b13: mov r11, qword ptr [rbp - 0x100]
    r11 = v2792;

    // 0x142262b1a: mov r9, r11
    r9 = v5328;

    // 0x142262b1d: xor r9, rax
    r9 = v5326;

    // 0x142262b24: mov rcx, r9
    rcx = v5339;

    // 0x142262b2b: mov rsi, r9
    rsi = v5339;

    // 0x142262b35: add rbx, rdi
    rbx = v5320;

    // 0x142262b50: mov rdi, r11
    rdi = v5328;

    // 0x142262b53: mov r13, r11
    r13 = v5328;

    // 0x142262b56: xor rdi, rax
    rdi = v5398;

    // 0x142262b5d: mov rcx, rdi
    rcx = v5411;

    // 0x142262b64: mov r9, rdi
    r9 = v5411;

    // 0x142262b71: mov rbx, r9
    rbx = v5440;

    // 0x142262b7e: xor r11, r9
    r11 = v5449;

    // 0x142262b85: mov rcx, r11
    rcx = v5458;

    // 0x142262b8c: mov rdi, r11
    rdi = v5458;

    // 0x142262bae: mov r9, r13
    r9 = v5402;

    // 0x142262bb1: xor r9, rax
    r9 = v5509;

    // 0x142262bb8: mov rcx, r9
    rcx = v5520;

    // 0x142262bbf: mov r11, r9
    r11 = v5520;

    // 0x142262c26: mov r11, r13
    r11 = v5402;

    // 0x142262c29: xor r11, r9
    r11 = v5648;

    // 0x142262c30: mov rcx, r11
    rcx = v5659;

    // 0x142262c37: mov rbx, r11
    rbx = v5659;

    // 0x142262c6f: mov r10, qword ptr [rbp - 0x60]
    r10 = v4141;

    // 0x142262c73: mov r9, r10
    r9 = v5729;

    // 0x142262c76: xor r9, rdi
    r9 = t97;

    // 0x142262c79: imul r9, rdi
    r9 = t98;

    // 0x142262c7d: mov rcx, r9
    rcx = v5740;

    // 0x142262c80: shr rcx, 0x3c
    rcx = t99;

    // 0x142262c84: mov rsi, r9
    rsi = v5740;

    // 0x142262c87: shr rsi, 0x20
    rsi = t100;

    // 0x142262c8b: shr rsi, cl
    rsi = t101;

    // 0x142262c8e: xor rsi, r9
    rsi = t102;

    // 0x142262c9b: mov rbx, r10
    rbx = v5729;

    // 0x142262c9e: xor rbx, r11
    rbx = t103;

    // 0x142262ca1: imul rbx, r11
    rbx = t104;

    // 0x142262ca5: mov rcx, rbx
    rcx = v5787;

    // 0x142262ca8: shr rcx, 0x3c
    rcx = t105;

    // 0x142262cac: mov r9, rbx
    r9 = v5787;

    // 0x142262caf: shr r9, 0x20
    r9 = t106;

    // 0x142262cb3: shr r9, cl
    r9 = t107;

    // 0x142262cb6: imul rsi, rdi
    rsi = t108;

    // 0x142262cba: xor r9, rbx
    r9 = t109;

    // 0x142262cbd: imul r9, r11
    r9 = t110;

    // 0x142262cc1: xor r9, rsi
    r9 = t111;

    // 0x142262cce: mov r11, r10
    r11 = v5729;

    // 0x142262cd1: xor r11, rdi
    r11 = t112;

    // 0x142262cd4: imul r11, rdi
    r11 = t113;

    // 0x142262cd8: mov rcx, r11
    rcx = v5849;

    // 0x142262cdb: shr rcx, 0x3c
    rcx = t114;

    // 0x142262cdf: mov rbx, r11
    rbx = v5849;

    // 0x142262ce2: shr rbx, 0x20
    rbx = t115;

    // 0x142262ce6: shr rbx, cl
    rbx = t116;

    // 0x142262cf3: xor rcx, r9
    rcx = t117;

    // 0x142262cf6: xor rbx, r11
    rbx = t118;

    // 0x142262cf9: imul rbx, rdi
    rbx = t119;

    // 0x142262cfd: xor rbx, rsi
    rbx = t120;

    // 0x142262d0a: xor r9, rbx
    r9 = t121;

    // 0x142262d0d: or r9, rcx
    r9 = t122;

    // 0x142262d1a: mov r11, r10
    r11 = v5729;

    // 0x142262d1d: xor r11, rdi
    r11 = t123;

    // 0x142262d20: imul r11, rdi
    r11 = t124;

    // 0x142262d24: mov rcx, r11
    rcx = v5932;

    // 0x142262d27: shr rcx, 0x3c
    rcx = t125;

    // 0x142262d2b: mov rbx, r11
    rbx = v5932;

    // 0x142262d2e: shr rbx, 0x20
    rbx = t126;

    // 0x142262d32: shr rbx, cl
    rbx = t127;

    // 0x142262d35: xor rbx, r11
    rbx = t128;

    // 0x142262d38: imul rbx, rdi
    rbx = t129;

    // 0x142262d3c: xor rbx, rsi
    rbx = t130;

    // 0x142262d49: xor rcx, rbx
    rcx = t131;

    // 0x142262d64: sub rdi, rax
    rdi = v6012;

    // 0x142262d67: imul rdi, r11
    rdi = v6014;

    // 0x142262d6e: or rcx, r9
    rcx = t132;

    // 0x142262d71: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4990;

    // 0x142262d79: sete r11b
    r11 = t133;

    // 0x142262d87: mov r8, r10
    r8 = v5729;

    // 0x142262d8a: xor r8, rdx
    r8 = t134;

    // 0x142262d8d: imul r8, rdx
    r8 = t135;

    // 0x142262d91: mov rcx, r8
    rcx = v6057;

    // 0x142262d94: shr rcx, 0x3c
    rcx = t136;

    // 0x142262d98: mov r9, r8
    r9 = v6057;

    // 0x142262d9b: shr r9, 0x20
    r9 = t137;

    // 0x142262d9f: shr r9, cl
    r9 = t138;

    // 0x142262da2: xor r9, r8
    r9 = t139;

    // 0x142262da5: imul r9, rdx
    r9 = t140;

    // 0x142262da9: xor r9, rsi
    r9 = t141;

    // 0x142262db3: add rdi, rax
    rdi = v6022;

    // 0x142262db6: mov rcx, r9
    rcx = v6097;

    // 0x142262db9: sub rcx, rdi
    rcx = t142;

    // 0x142262dc6: add rax, rcx
    rax = t143;

    // 0x142262dc9: mov rcx, r12
    rcx = v5003;

    // 0x142262dcc: and r11d, ecx
    r11 = t144;

    // 0x142262dd6: mov rdx, rcx
    rdx = v6164;

    // 0x142262dd9: imul rax, r11
    rax = t145;

    // 0x142262ddd: add rax, rdi
    rax = t146;

    // 0x142262de6: mov r8, qword ptr [rbp - 0x20]
    r8 = v4825;

    // 0x142262dfe: sub rdx, rax
    rdx = t147;

    // 0x142262e05: mov r12, rsi
    r12 = v6214;

    // 0x142262e08: lea rsi, [rax + rdx]
    rsi = v6177;

    // 0x142262e16: sub rdi, rsi
    rdi = t148;

    // 0x142262e24: add rsi, rdi
    rsi = v6232;

    // 0x142262e31: sub rcx, rsi
    rcx = t149;

    // 0x142262e34: add rax, qword ptr [rbp - 0x118]
    rax = t150;

    // 0x142262e3b: add rax, rdx
    rax = v6279;

    // 0x142262e3e: add rax, rdi
    rax = v6287;

    // 0x142262e4b: add rdx, rax
    rdx = t151;

    // 0x142262e52: add rdx, rcx
    rdx = v6305;

    // 0x142262e63: mov r8, r10
    r8 = v5729;

    // 0x142262e66: and rax, r10
    rax = t152;

    // 0x142262e69: add rax, rax
    rax = t153;

    // 0x142262e76: lea rcx, [r10 + rdx]
    rcx = t154;

    // 0x142262e7a: mov rsi, rcx
    rsi = v6357;

    // 0x142262e7d: sub rcx, rax
    rcx = t155;

    // 0x142262e8a: and rsi, rdi
    rsi = t156;

    // 0x142262e8d: mov rax, r10
    rax = v5729;

    // 0x142262e90: shr rax, 0x2a
    rax = t157;

    // 0x142262e94: shr r8, 0x29
    r8 = t158;

    // 0x142262e98: and r8d, 0x385967
    r8 = t159;

    // 0x142262ea2: adc eax, 0
    rax = t160;

    // 0x142262ea5: and rcx, rdi
    rcx = t161;

    // 0x142262eab: sbb eax, r8d
    rax = t162;

    // 0x142262eae: add eax, 0x3c2cb3
    rax = t163;

    // 0x142262eb3: shl rax, 0x2a
    rax = t164;

    // 0x142262eb7: or rax, rcx
    rax = t165;

    // 0x142262eba: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4102;

    // 0x142262ec1: sub rdx, rax
    rdx = t166;

    // 0x142262ecd: mov r11, rbx
    r11 = v6042;

    // 0x142262ed7: mov rsi, rbx
    rsi = v6042;

    // 0x142262edd: mov rcx, rdx
    rcx = v6468;

    // 0x142262ee8: add rax, rcx
    rax = v6459;

    // 0x142262ef9: sub rsi, rax
    rsi = t167;

    // 0x142262efc: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6546;

    // 0x142262f01: add rax, rsi
    rax = t168;

    // 0x142262f04: add rsi, rcx
    rsi = v6554;

    // 0x142262f07: sub rdx, rsi
    rdx = t169;

    // 0x142262f0a: mov r10d, dword ptr [rbp - 0x90]
    r10 = t170;

    // 0x142262f11: and r10b, byte ptr [rbp - 0x78]
    r10 = t171;

    // 0x142262f15: mov r9b, byte ptr [rbp - 0x28]
    r9 = t172;

    // 0x142262f19: and r9b, byte ptr [rbp - 0x88]
    r9 = t173;

    // 0x142262f20: and r9b, byte ptr [rbp - 0x68]
    r9 = t174;

    // 0x142262f24: mov ecx, r10d
    rcx = t175;

    // 0x142262f27: and cl, r9b
    rcx = t176;

    // 0x142262f2a: add r9b, r10b
    r9 = t177;

    // 0x142262f2d: mov ebx, r9d
    rbx = t178;

    // 0x142262f30: sub bl, cl
    rbx = t179;

    // 0x142262f32: sub rdi, rax
    rdi = t180;

    // 0x142262f35: mov r13, qword ptr [rbp - 0x18]
    r13 = v6146;

    // 0x142262f39: imul rdi, r13
    rdi = t181;

    // 0x142262f3d: sub rdx, rdi
    rdx = t182;

    // 0x142262f40: mov r15, r12
    r15 = v6230;

    // 0x142262f4b: lea rsi, [rax + rdi]
    rsi = t183;

    // 0x142262f4f: add rsi, rdx
    rsi = v6676;

    // 0x142262f65: sub r11, rax
    r11 = t180;

    // 0x142262f68: sub r11, rdi
    r11 = t184;

    // 0x142262f6b: sub r11, rdx
    r11 = v6729;

    // 0x142262f73: add rsi, r11
    rsi = v6678;

    // 0x142262f79: seta cl
    rcx = t185;

    // 0x142262f7f: sbb cl, 0
    rcx = t186;

    // 0x142262f82: shl cl, 5
    rcx = t187;

    // 0x142262f85: and bl, 0x1f
    rbx = t188;

    // 0x142262f88: or bl, cl
    rbx = t189;

    // 0x142262f91: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4102;

    // 0x142262f98: and rcx, r9
    rcx = t190;

    // 0x142262f9b: movzx r9d, bl
    r9 = t191;

    // 0x142262f9f: or r9, rcx
    r9 = t192;

    // 0x142262fac: imul rcx, r9
    rcx = t193;

    // 0x142262fb0: sub rcx, rax
    rcx = t194;

    // 0x142262fb3: sub rcx, rdi
    rcx = t195;

    // 0x142262fb6: sub rcx, rdx
    rcx = v6840;

    // 0x142262fb9: sub rcx, r11
    rcx = v6848;

    // 0x142262fc1: add rcx, rsi
    rcx = v6749;

    // 0x142262fd8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3691;

    // 0x142262fdc: sub r12, rax
    r12 = t196;

    // 0x142262fe9: add r12, r8
    r12 = t197;

    // 0x142262fec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5720;

    // 0x142262ff4: or r13, qword ptr [rbp - 0x10]
    r13 = t198;

    // 0x142262ffc: add rax, rcx
    rax = v6889;

    // 0x142263006: mov rax, qword ptr [rbp - 0xe0]
    rax = v4182;

    // 0x14226300d: lea r11, [r8 + rax]
    r11 = t199;

    // 0x142263011: imul r11, r13
    r11 = t200;

    // 0x142263015: add rcx, r11
    rcx = v6971;

    // 0x142263018: sub r12, rcx
    r12 = t201;

    // 0x14226301b: mov rax, r12
    rax = v6983;

    // 0x142263026: mov rax, qword ptr [rbp - 0x50]
    rax = v4208;

    // 0x14226302a: mov ecx, eax
    rcx = t202;

    // 0x14226302c: and ecx, 0x14c85f
    rcx = t203;

    // 0x142263032: add ecx, ecx
    rcx = t204;

    // 0x142263039: lea edi, [rax + rdx]
    rdi = t205;

    // 0x142263041: and edi, esi
    rdi = t206;

    // 0x142263043: neg ecx
    rcx = t207;

    // 0x142263045: lea r14d, [rax + rcx]
    r14 = t208;

    // 0x142263049: add r14d, 0x214c85f
    r14 = t209;

    // 0x142263050: and r14d, esi
    r14 = t210;

    // 0x142263053: mov r10, rax
    r10 = v7008;

    // 0x142263056: shr r10, 0x1a
    r10 = t211;

    // 0x14226305a: mov rcx, rax
    rcx = v7008;

    // 0x14226305d: mov r13, rax
    r13 = v7008;

    // 0x142263060: shr rcx, 0x19
    rcx = t212;

    // 0x142263064: and ecx, 0xf15967
    rcx = t213;

    // 0x14226306f: setb r15b
    r15 = t214;

    // 0x142263078: seta sil
    rsi = t215;

    // 0x14226307c: add r10d, r15d
    r10 = t216;

    // 0x142263084: lea r9d, [r10 + rbx]
    r9 = t217;

    // 0x142263088: mov edi, r9d
    rdi = t217;

    // 0x14226308b: sub r9d, ecx
    r9 = t218;

    // 0x14226308e: sub r9d, esi
    r9 = t219;

    // 0x142263091: mov edx, r9d
    rdx = t219;

    // 0x142263094: shl r9, 0x1a
    r9 = t220;

    // 0x142263098: or r14, r9
    r14 = t221;

    // 0x1422630a0: and edi, eax
    rdi = t222;

    // 0x1422630a2: and edx, eax
    rdx = t223;

    // 0x1422630a4: mov r9, r13
    r9 = v7085;

    // 0x1422630a7: shr r9, 0x34
    r9 = t224;

    // 0x1422630ab: shr r13, 0x33
    r13 = t225;

    // 0x1422630af: and r13d, 0x390
    r13 = t226;

    // 0x1422630ba: setb al
    rax = t227;

    // 0x1422630c6: sete bl
    rbx = t228;

    // 0x1422630c9: and ebx, r15d
    rbx = t229;

    // 0x1422630cc: or ebx, eax
    rbx = t230;

    // 0x1422630d2: seta al
    rax = t231;

    // 0x1422630d7: add ecx, esi
    rcx = t232;

    // 0x1422630d9: sete dl
    rdx = t233;

    // 0x1422630dc: and edx, esi
    rdx = t234;

    // 0x1422630de: or edx, eax
    rdx = t235;

    // 0x1422630e0: or edx, r13d
    rdx = t236;

    // 0x1422630e3: add ebx, r9d
    rbx = t237;

    // 0x1422630e6: sub ebx, edx
    rbx = t238;

    // 0x1422630e8: add ebx, 0x1c8
    rbx = t239;

    // 0x1422630ee: shl rbx, 0x34
    rbx = t240;

    // 0x1422630fc: and r14, rax
    r14 = t241;

    // 0x1422630ff: or r14, rbx
    r14 = t242;

    // 0x142263106: sub r8, r11
    r8 = t243;

    // 0x142263109: add r11, qword ptr [rbp - 0x58]
    r11 = t244;

    // 0x14226310d: mov rax, qword ptr [rbp - 0x68]
    rax = v6993;

    // 0x142263111: sub r8, rax
    r8 = v7397;

    // 0x142263114: sub r12, rax
    r12 = v6983;

    // 0x142263117: add r11, rax
    r11 = v7405;

    // 0x14226311a: add r8, r14
    r8 = t245;

    // 0x14226311d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6244;

    // 0x142263125: sub r12, r8
    r12 = v7423;

    // 0x142263128: add r11, r8
    r11 = v7431;

    // 0x142263135: add rax, r11
    rax = t246;

    // 0x142263138: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6196;

    // 0x142263140: add rax, r12
    rax = v7471;

    // 0x142263151: mov rax, qword ptr [rbp - 0x150]
    rax = v4223;

    // 0x14226315c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4115;

    // 0x142263166: imul rax, qword ptr [rbp - 0x10]
    rax = v7514;

    // 0x142263176: add r11, rax
    r11 = v7522;

    // 0x14226317c: mov rdx, rcx
    rdx = v7554;

    // 0x14226317f: mov rax, rsi
    rax = v7447;

    // 0x142263182: or rax, qword ptr [rbp - 0x38]
    rax = v6230;

    // 0x142263186: mov rcx, rdi
    rcx = v7479;

    // 0x142263189: or rax, rdi
    rax = v7479;

    // 0x142263193: add r11, rdx
    r11 = v7562;

    // 0x142263196: mov rax, qword ptr [rbp - 0xd8]
    rax = v5266;

    // 0x1422631a2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3691;

    // 0x1422631a6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4128;

    // 0x1422631ad: sub rsi, rdx
    rsi = t247;

    // 0x1422631b6: or rdi, rcx
    rdi = v7627;

    // 0x1422631b9: mov r8, rcx
    r8 = v7573;

    // 0x1422631bc: mov rax, rsi
    rax = v7617;

    // 0x1422631bf: imul rax, rdi
    rax = v7643;

    // 0x1422631c7: add rax, rdx
    rax = t248;

    // 0x1422631db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3007;

    // 0x1422631f4: add rdx, rcx
    rdx = v7681;

    // 0x1422631fb: mov r9, qword ptr [rbp - 0x140]
    r9 = v6042;

    // 0x142263205: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4195;

    // 0x14226320c: or eax, ecx
    rax = t249;

    // 0x14226320e: lea esi, [r9 + rcx]
    rsi = t250;

    // 0x142263212: mov r8, rcx
    r8 = v7724;

    // 0x142263215: mov ecx, esi
    rcx = t250;

    // 0x142263219: mov rax, qword ptr [rbp - 0x60]
    rax = v4141;

    // 0x14226321d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4208;

    // 0x142263221: sub rax, rdx
    rax = t251;

    // 0x142263224: imul rax, rdi
    rax = v7753;

    // 0x142263228: add rax, rdx
    rax = t252;

    // 0x14226323b: and ecx, r14d
    rcx = t253;

    // 0x142263241: mov r13, r8
    r13 = v7737;

    // 0x142263244: mov r10, r8
    r10 = v7737;

    // 0x142263247: shr r13, 0x17
    r13 = t254;

    // 0x14226324b: mov rdx, r9
    rdx = v7720;

    // 0x142263257: lea r8d, [rdx + r13]
    r8 = t255;

    // 0x14226325b: or edx, r13d
    rdx = t256;

    // 0x142263262: seta al
    rax = t257;

    // 0x14226326a: seta r15b
    r15 = t258;

    // 0x14226326e: add r8d, eax
    r8 = t259;

    // 0x142263271: mov ecx, r8d
    rcx = t259;

    // 0x142263274: and ecx, r14d
    rcx = t260;

    // 0x142263277: sub r8d, edx
    r8 = t261;

    // 0x14226327a: sub r8d, r15d
    r8 = t262;

    // 0x14226327d: and r14d, r8d
    r14 = t263;

    // 0x142263280: shl r8, 0x17
    r8 = t264;

    // 0x142263284: or rsi, r8
    rsi = v7929;

    // 0x142263287: mov rdi, r10
    rdi = v7812;

    // 0x14226328a: shr rdi, 0x2e
    rdi = t265;

    // 0x14226328e: mov r10, r9
    r10 = v7720;

    // 0x142263298: or r8d, edi
    r8 = t266;

    // 0x1422632a0: seta r12b
    r12 = t267;

    // 0x1422632a4: add r13d, eax
    r13 = t268;

    // 0x1422632b0: sete bl
    rbx = t269;

    // 0x1422632b3: and ebx, eax
    rbx = t270;

    // 0x1422632b5: or ebx, r12d
    rbx = t271;

    // 0x1422632bd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5009;

    // 0x1422632c4: mov r14, qword ptr [rbp - 0x98]
    r14 = v5589;

    // 0x1422632d3: seta al
    rax = t272;

    // 0x1422632e0: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5198;

    // 0x1422632e7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5368;

    // 0x1422632f2: add edx, r15d
    rdx = t273;

    // 0x1422632f5: neg edx
    rdx = t274;

    // 0x1422632ff: sete cl
    rcx = t275;

    // 0x142263302: and ecx, r15d
    rcx = t276;

    // 0x142263305: or ecx, eax
    rcx = t277;

    // 0x142263307: add ecx, r8d
    rcx = t278;

    // 0x14226330a: add r10d, edi
    r10 = t279;

    // 0x14226330d: add r10d, ebx
    r10 = t280;

    // 0x142263310: sub r10d, ecx
    r10 = t281;

    // 0x14226331d: and rax, rsi
    rax = t282;

    // 0x142263320: shl r10, 0x2e
    r10 = t283;

    // 0x142263324: or rax, r10
    rax = t284;

    // 0x142263331: imul rdx, rax
    rdx = t285;

    // 0x142263335: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4154;

    // 0x14226333c: sub rax, rcx
    rax = t286;

    // 0x14226333f: imul rax, qword ptr [rbp - 0x10]
    rax = v8197;

    // 0x142263344: lea r14, [rax + rcx]
    r14 = t287;

    // 0x142263348: sub rdx, r14
    rdx = t288;

    // 0x14226334b: imul rdx, qword ptr [rbp - 0x18]
    rdx = t289;

    // 0x142263350: add r14, rdx
    r14 = t290;

    // 0x142263353: add rdx, rax
    rdx = t291;

    // 0x142263356: mov r15, rdx
    r15 = v8231;

    // 0x142263359: neg r15
    r15 = t292;

    // 0x14226335c: mov r13, r15
    r13 = v8241;

    // 0x142263364: add r14, r13
    r14 = v8223;

    // 0x142263371: mov rax, r9
    rax = v7720;

    // 0x1422633c0: or r9, r12
    r9 = v8381;

    // 0x1422633f6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2673;

    // 0x1422633fd: mov r10, qword ptr [rbp - 0x70]
    r10 = v6317;

    // 0x142263404: mov r10, qword ptr [rbp - 0x90]
    r10 = v6868;

    // 0x14226340f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7485;

    // 0x14226341b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7660;

    // 0x142263426: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7765;

    // 0x142263431: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7701;

    // 0x142263454: add r9, rax
    r9 = v8620;

    // 0x142263457: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4154;

    // 0x14226345e: sub r15, rcx
    r15 = t293;

    // 0x142263461: add r15, r9
    r15 = v8637;

    // 0x14226346e: imul rax, rcx
    rax = t294;

    // 0x142263472: sub rax, rdx
    rax = t295;

    // 0x142263475: sub r15, r13
    r15 = v8645;

    // 0x142263478: sub rax, r13
    rax = v8659;

    // 0x14226347b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6244;

    // 0x142263483: add r14, r15
    r14 = v8255;

    // 0x142263486: sub rax, r15
    rax = v8675;

    // 0x142263489: mov r10, qword ptr [rbp - 0x20]
    r10 = v6196;

    // 0x142263491: add rax, r14
    rax = v8689;

    // 0x14226349b: mov eax, dword ptr [rbp - 0xc8]
    rax = t82;

    // 0x1422634a1: and al, byte ptr [rbp - 0x88]
    rax = t296;

    // 0x1422634a7: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3363;

    // 0x1422634b8: movzx eax, al
    rax = t297;

    // 0x1422634bb: or rax, rcx
    rax = t298;

    // 0x1422634c8: imul rcx, rax
    rcx = t299;

    // 0x1422634cc: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2792;

    // 0x1422634d3: sub rax, rsi
    rax = v8754;

    // 0x1422634da: sub rcx, rsi
    rcx = v8763;

    // 0x1422634dd: sub rcx, rax
    rcx = v8781;

    // 0x1422634e0: add rax, rsi
    rax = v8767;

    // 0x1422634e7: add rcx, rax
    rcx = v8797;

    // 0x1422634f1: mov r14, r8
    r14 = v8503;

    // 0x1422634f4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2805;

    // 0x1422634fb: sub rdx, rsi
    rdx = v8830;

    // 0x1422634fe: mov r11, qword ptr [rbp - 0x38]
    r11 = v6230;

    // 0x142263502: mov rax, r11
    rax = v8840;

    // 0x142263505: mov r9, qword ptr [rbp - 0x40]
    r9 = v5720;

    // 0x142263509: or rax, r9
    rax = v8844;

    // 0x14226350c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6922;

    // 0x142263510: or rax, r8
    rax = v8853;

    // 0x142263513: imul rax, rdx
    rax = t300;

    // 0x142263517: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4102;

    // 0x14226351e: sub rdi, rsi
    rdi = v8866;

    // 0x142263521: lea rcx, [rax + rsi]
    rcx = v8862;

    // 0x142263525: sub rdi, rax
    rdi = t301;

    // 0x142263528: sub rdx, rax
    rdx = t302;

    // 0x14226352f: add rcx, rdi
    rcx = v8876;

    // 0x142263532: mov rax, rdx
    rax = v8886;

    // 0x142263535: sub rax, rdi
    rax = v8906;

    // 0x14226353c: add rax, rcx
    rax = v8898;

    // 0x142263557: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4208;

    // 0x14226355b: sub rsi, rdi
    rsi = t303;

    // 0x142263568: lea rdx, [rsi + rcx]
    rdx = t304;

    // 0x14226356c: mov rax, r9
    rax = v8844;

    // 0x142263573: add rdi, rdx
    rdi = v8941;

    // 0x142263576: sub rsi, rdx
    rsi = v8950;

    // 0x142263579: mov r9, qword ptr [rbp - 0x48]
    r9 = v8048;

    // 0x142263587: mov rdx, r8
    rdx = v8853;

    // 0x14226358a: imul rdx, r9
    rdx = t305;

    // 0x142263592: sub rsi, rdx
    rsi = t306;

    // 0x142263595: add rsi, rcx
    rsi = t307;

    // 0x142263598: mov rbx, rsi
    rbx = v9038;

    // 0x14226359f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5604;

    // 0x1422635a6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6097;

    // 0x1422635ad: sub rsi, rcx
    rsi = t308;

    // 0x1422635ba: add r8, rsi
    r8 = t309;

    // 0x1422635bd: mov r9, qword ptr [rbp - 0x18]
    r9 = v6146;

    // 0x1422635c1: imul r8, r9
    r8 = t310;

    // 0x1422635c5: add r8, rcx
    r8 = t311;

    // 0x1422635e0: add r13, rcx
    r13 = v9101;

    // 0x1422635e3: imul r13, qword ptr [rbp - 0x10]
    r13 = v9103;

    // 0x1422635f8: imul rax, r9
    rax = t312;

    // 0x14226360e: sub r10, r8
    r10 = t313;

    // 0x142263615: sub rcx, rax
    rcx = t314;

    // 0x142263622: add r9, rcx
    r9 = t315;

    // 0x142263629: mov r12, qword ptr [rbp - 0x158]
    r12 = v4169;

    // 0x142263650: add r14, r12
    r14 = v9188;

    // 0x14226365d: mov rax, qword ptr [rbp - 0xd8]
    rax = v5266;

    // 0x142263667: sub r11, r12
    r11 = t316;

    // 0x142263674: add r12, r11
    r12 = t317;

    // 0x142263677: add r12, r15
    r12 = v9235;

    // 0x14226367a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6244;

    // 0x142263682: add r14, r12
    r14 = v9206;

    // 0x142263685: sub r15, r12
    r15 = v9202;

    // 0x142263688: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6196;

    // 0x142263690: add r15, r14
    r15 = v9257;

    // 0x142263693: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1422636a2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4182;

    // 0x1422636a9: mov r14, qword ptr [rbp - 0x78]
    r14 = v7379;

    // 0x1422636ad: sub r11, r14
    r11 = t318;

    // 0x1422636b0: mov r15, qword ptr [rbp - 0x58]
    r15 = v7634;

    // 0x1422636b4: imul r11, r15
    r11 = v9304;

    // 0x1422636b8: add r11, r14
    r11 = t319;

    // 0x1422636d0: mov rax, qword ptr [rbp - 0x108]
    rax = v4195;

    // 0x1422636d7: sub rax, r11
    rax = t320;

    // 0x1422636e4: add r14, rax
    r14 = t321;

    // 0x1422636e7: imul r14, r15
    r14 = v9358;

    // 0x1422636f8: add r15, r14
    r15 = t322;

    // 0x142263703: mov rax, qword ptr [rbp - 0x28]
    rax = v9015;

    // 0x142263707: mov r14, qword ptr [rbp - 0x48]
    r14 = v8994;

    // 0x14226370b: sub r14, rax
    r14 = t323;

    // 0x14226370e: add rax, rdi
    rax = t324;

    // 0x142263711: sub r14, rbx
    r14 = v9403;

    // 0x142263714: mov r11, qword ptr [rbp - 0x50]
    r11 = v9038;

    // 0x142263718: sub r11, rbx
    r11 = v9427;

    // 0x14226371b: add rax, rbx
    rax = v9411;

    // 0x142263722: mov r15, rdx
    r15 = v9251;

    // 0x142263725: sub r11, r14
    r11 = v9429;

    // 0x142263728: add rax, r14
    rax = v9437;

    // 0x14226372b: mov rdi, rax
    rdi = v9459;

    // 0x142263738: add rax, rdi
    rax = t325;

    // 0x14226373f: add rax, r11
    rax = v9471;

    // 0x14226374a: add r10, r8
    r10 = v9087;

    // 0x142263757: sub rax, r10
    rax = t326;

    // 0x14226375a: add r10, qword ptr [rbp - 0x118]
    r10 = t327;

    // 0x14226376b: add rdx, r10
    rdx = t328;

    // 0x142263772: mov rbx, rsi
    rbx = v9273;

    // 0x142263775: add rdx, rax
    rdx = v9530;

    // 0x14226378f: sub rcx, r9
    rcx = v9166;

    // 0x14226379c: add rdx, rcx
    rdx = t329;

    // 0x1422637a3: sub rcx, rdx
    rcx = v9569;

    // 0x1422637b0: add rcx, rsi
    rcx = t330;

    // 0x1422637b7: add rax, qword ptr [rbp - 0x128]
    rax = v3421;

    // 0x1422637c1: add rax, qword ptr [rbp - 0x10]
    rax = t331;

    // 0x1422637c5: add rax, r9
    rax = v9629;

    // 0x1422637c8: add rax, rdx
    rax = v9637;

    // 0x1422637cb: add rax, rcx
    rax = v9645;

    // 0x1422637d8: add rcx, rax
    rcx = t332;

    // 0x1422637db: add rcx, qword ptr [rbp - 0x70]
    rcx = t333;

    // 0x1422637e6: pop rbp
    rbp = v2057;

    // 0x14040e30f: mov rsp, r12
    rsp = v9287;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8518;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8531;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7594;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8555;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8568;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8711;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8920;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9279;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9318;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9483;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9711;

    // 0x14014ff7b: mov rax, rcx
    rax = v9705;

    // 0x14014ff88: mov r10, rsi
    r10 = v9839;

    // 0x14014ff8b: imul r10, r8
    r10 = t334;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9847;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t335;

    // 0x14014ff96: mov rcx, r10
    rcx = v9847;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t336;

    // 0x14014ff9d: shr rbx, cl
    rbx = t337;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9761;

    // 0x14014ffa3: xor rbx, r10
    rbx = t338;

    // 0x14014ffa6: imul rbx, r8
    rbx = t339;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t340;

    // 0x14014ffad: shl rax, 0x30
    rax = t341;

    // 0x14014ffb1: or rax, r9
    rax = t342;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t343;

    // 0x14014ffc9: neg rcx
    rcx = t344;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t345;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t346;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t347;

    // 0x14014fff8: imul rdx, rbx
    rdx = t348;

    // 0x140150003: sub r9, rdx
    r9 = t349;

    // 0x140150006: mov rdx, rax
    rdx = v9903;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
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
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t364;
    *(uint8_t*)0x7fff001fee96 = t365;
    *(uint8_t*)0x7fff001fee95 = t366;
    *(uint8_t*)0x7fff001fee94 = t367;
    *(uint8_t*)0x7fff001fee93 = t368;
    *(uint8_t*)0x7fff001fee92 = t369;
    *(uint8_t*)0x7fff001fee91 = t370;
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
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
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
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t392;
    *(uint8_t*)0x7fff001fef3e = t393;
    *(uint8_t*)0x7fff001fef3d = t394;
    *(uint8_t*)0x7fff001fef3c = t395;
    *(uint8_t*)0x7fff001fef3b = t396;
    *(uint8_t*)0x7fff001fef3a = t397;
    *(uint8_t*)0x7fff001fef39 = t398;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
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
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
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
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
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

    // 0x140435363: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142667a00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142667a11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142262221: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142262234: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14226226b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t434;
    *(uint8_t*)0x7fff001fed16 = t435;
    *(uint8_t*)0x7fff001fed15 = t436;
    *(uint8_t*)0x7fff001fed14 = t437;
    *(uint8_t*)0x7fff001fed13 = t438;
    *(uint8_t*)0x7fff001fed12 = t439;
    *(uint8_t*)0x7fff001fed11 = t440;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x142262287: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2825;

    // 0x142262295: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe931b486645cc68f;

    // 0x142262298: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422622a9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe931b486645cc690;

    // 0x1422622bc: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe4af144b2e72980;

    // 0x1422622c3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x1422622d1: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe4af144b2e7297f;

    // 0x142262308: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x14226232c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3059;

    // 0x14226234d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3097;

    // 0x14226236e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3135;

    // 0x14226238f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3173;

    // 0x1422623b0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3211;

    // 0x1422623d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3249;

    // 0x1422623f2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3287;

    // 0x142262413: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x142262434: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x23;
    *(uint8_t*)0x7fff001fed26 = 0x7;
    *(uint8_t*)0x7fff001fed25 = 0xf0;
    *(uint8_t*)0x7fff001fed24 = 0xb3;
    *(uint8_t*)0x7fff001fed23 = 0xc4;
    *(uint8_t*)0x7fff001fed22 = 0xe7;
    *(uint8_t*)0x7fff001fed21 = 0xe1;
    *(uint64_t*)0x7fff001fed20 = v3363;

    // 0x142262455: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x9b;
    *(uint8_t*)0x7fff001fed6e = 0x18;
    *(uint8_t*)0x7fff001fed6d = 0xae;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x142262474: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14226247e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3421;

    // 0x14226248b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3449;

    // 0x1422624bc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3505;

    // 0x1422624da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x65;
    *(uint8_t*)0x7fff001fedae = 0x17;
    *(uint8_t*)0x7fff001fedad = 0x8f;
    *(uint8_t*)0x7fff001fedac = 0x33;
    *(uint64_t*)0x7fff001feda8 = v3535;

    // 0x1422624f4: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3563;

    // 0x142262532: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3636;

    // 0x14226254c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3666;

    // 0x14226258f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v3691;

    // 0x142262605: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2908;

    // 0x142262624: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3912;

    // 0x142262630: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3929;

    // 0x14226263c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3946;

    // 0x142262648: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3963;

    // 0x142262654: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3980;

    // 0x142262660: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3997;

    // 0x142262676: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4026;

    // 0x142262685: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4043;

    // 0x14226268e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4058;

    // 0x1422626a4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0xe8;
    *(uint8_t*)0x7fff001fed1d = 0x87;
    *(uint8_t*)0x7fff001fed1c = 0x37;
    *(uint8_t*)0x7fff001fed1b = 0x20;
    *(uint8_t*)0x7fff001fed1a = 0x31;
    *(uint8_t*)0x7fff001fed19 = 0x38;
    *(uint64_t*)0x7fff001fed18 = v4089;

    // 0x1422626af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t448;
    *(uint8_t*)0x7fff001fed66 = t449;
    *(uint8_t*)0x7fff001fed65 = t450;
    *(uint8_t*)0x7fff001fed64 = t451;
    *(uint8_t*)0x7fff001fed63 = t452;
    *(uint8_t*)0x7fff001fed62 = t453;
    *(uint8_t*)0x7fff001fed61 = t454;
    *(uint64_t*)0x7fff001fed60 = v4102;

    // 0x1422626ba: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4115;

    // 0x1422626c5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t455;
    *(uint8_t*)0x7fff001fed4e = t456;
    *(uint8_t*)0x7fff001fed4d = t457;
    *(uint8_t*)0x7fff001fed4c = t458;
    *(uint8_t*)0x7fff001fed4b = t459;
    *(uint8_t*)0x7fff001fed4a = t460;
    *(uint8_t*)0x7fff001fed49 = t461;
    *(uint64_t*)0x7fff001fed48 = v4128;

    // 0x1422626d3: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v4141;

    // 0x1422626de: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t469;
    *(uint8_t*)0x7fff001fed46 = t470;
    *(uint8_t*)0x7fff001fed45 = t471;
    *(uint8_t*)0x7fff001fed44 = t472;
    *(uint8_t*)0x7fff001fed43 = t473;
    *(uint8_t*)0x7fff001fed42 = t474;
    *(uint8_t*)0x7fff001fed41 = t475;
    *(uint64_t*)0x7fff001fed40 = v4154;

    // 0x1422626f3: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t476;
    *(uint8_t*)0x7fff001fecde = t477;
    *(uint8_t*)0x7fff001fecdd = t478;
    *(uint8_t*)0x7fff001fecdc = t479;
    *(uint8_t*)0x7fff001fecdb = t480;
    *(uint8_t*)0x7fff001fecda = t481;
    *(uint8_t*)0x7fff001fecd9 = t482;
    *(uint64_t*)0x7fff001fecd8 = v4169;

    // 0x142262701: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t483;
    *(uint8_t*)0x7fff001fed56 = t484;
    *(uint8_t*)0x7fff001fed55 = t485;
    *(uint8_t*)0x7fff001fed54 = t486;
    *(uint8_t*)0x7fff001fed53 = t487;
    *(uint8_t*)0x7fff001fed52 = t488;
    *(uint8_t*)0x7fff001fed51 = t489;
    *(uint64_t*)0x7fff001fed50 = v4182;

    // 0x14226270f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v4195;

    // 0x14226271d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v4208;

    // 0x14226272f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4223;

    // 0x142262744: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed07 = t504;
    *(uint8_t*)0x7fff001fed06 = t505;
    *(uint8_t*)0x7fff001fed05 = t506;
    *(uint8_t*)0x7fff001fed04 = t507;
    *(uint8_t*)0x7fff001fed03 = t508;
    *(uint8_t*)0x7fff001fed02 = t509;
    *(uint8_t*)0x7fff001fed01 = t510;
    *(uint64_t*)0x7fff001fed00 = v4236;

    // 0x142262748: mov qword ptr [r10 + r15], r8
    *(uint8_t*)0x7fff001fed07 = t455;
    *(uint8_t*)0x7fff001fed06 = t456;
    *(uint8_t*)0x7fff001fed05 = t457;
    *(uint8_t*)0x7fff001fed04 = t458;
    *(uint8_t*)0x7fff001fed03 = t459;
    *(uint8_t*)0x7fff001fed02 = t460;
    *(uint8_t*)0x7fff001fed01 = t461;
    *(uint64_t*)0x7fff001fed00 = v4128;

    // 0x142262752: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = t511;

    // 0x14226277f: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v4167;

    // 0x142262799: cmp r10, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1422627a3: mov qword ptr [rsi + rcx], r14
    *(uint64_t*)0x7fff001fed00 = v4115;

    // 0x1422627ab: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed07 = t462;
    *(uint8_t*)0x7fff001fed06 = t463;
    *(uint8_t*)0x7fff001fed05 = t464;
    *(uint8_t*)0x7fff001fed04 = t465;
    *(uint8_t*)0x7fff001fed03 = t466;
    *(uint8_t*)0x7fff001fed02 = t467;
    *(uint8_t*)0x7fff001fed01 = t468;
    *(uint64_t*)0x7fff001fed00 = v4141;

    // 0x1422627b3: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed07 = t490;
    *(uint8_t*)0x7fff001fed06 = t491;
    *(uint8_t*)0x7fff001fed05 = t492;
    *(uint8_t*)0x7fff001fed04 = t493;
    *(uint8_t*)0x7fff001fed03 = t494;
    *(uint8_t*)0x7fff001fed02 = t495;
    *(uint8_t*)0x7fff001fed01 = t496;
    *(uint64_t*)0x7fff001fed00 = v4195;

    // 0x1422627bb: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fed07 = t476;
    *(uint8_t*)0x7fff001fed06 = t477;
    *(uint8_t*)0x7fff001fed05 = t478;
    *(uint8_t*)0x7fff001fed04 = t479;
    *(uint8_t*)0x7fff001fed03 = t480;
    *(uint8_t*)0x7fff001fed02 = t481;
    *(uint8_t*)0x7fff001fed01 = t482;
    *(uint64_t*)0x7fff001fed00 = v4169;

    // 0x1422627c5: mov r9d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1422627c8: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = t520;

    // 0x142262805: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed07 = t521;
    *(uint8_t*)0x7fff001fed06 = t522;
    *(uint8_t*)0x7fff001fed05 = t523;
    *(uint8_t*)0x7fff001fed04 = t524;
    *(uint8_t*)0x7fff001fed03 = t525;
    *(uint8_t*)0x7fff001fed02 = t526;
    *(uint8_t*)0x7fff001fed01 = t527;
    *(uint64_t*)0x7fff001fed00 = v4473;

    // 0x142262810: mov qword ptr [r11 + r10], rcx
    *(uint64_t*)0x7fff001fed00 = v4486;

    // 0x14226284a: mov edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t511;

    // 0x14226284d: and edx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x14226285d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x14226289e: mov qword ptr [r10 + r14], rcx
    *(uint64_t*)0x7fff001fed00 = v4639;

    // 0x1422628ad: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed07 = 0x65;
    *(uint8_t*)0x7fff001fed06 = 0x17;
    *(uint8_t*)0x7fff001fed05 = 0x8f;
    *(uint8_t*)0x7fff001fed04 = 0x33;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0x38;
    *(uint8_t*)0x7fff001fed01 = 0x9;
    *(uint64_t*)0x7fff001fed00 = v4656;

    // 0x1422628c5: cmp r8, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x1422628ff: mov eax, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x14226290f: cmp r8, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x14226291a: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t533;

    // 0x142262920: movzx eax, al
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x142262923: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint32_t*)0x7fff001fed68 = v4793;

    // 0x142262929: and eax, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14226292b: or eax, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1422629cf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t541;
    *(uint8_t*)0x7fff001fee16 = t542;
    *(uint8_t*)0x7fff001fee15 = t543;
    *(uint8_t*)0x7fff001fee14 = t544;
    *(uint8_t*)0x7fff001fee13 = t545;
    *(uint8_t*)0x7fff001fee12 = t546;
    *(uint8_t*)0x7fff001fee11 = t547;
    *(uint64_t*)0x7fff001fee10 = v4825;

    // 0x1422629da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4990;

    // 0x1422629e9: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x33;
    *(uint8_t*)0x7fff001fed79 = 0x51;
    *(uint64_t*)0x7fff001fed78 = v5009;

    // 0x142262a93: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xd4;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x87;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0xc5;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v5198;

    // 0x142262b38: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x14;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v5368;

    // 0x142262bf5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5589;

    // 0x142262bff: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0x41;
    *(uint8_t*)0x7fff001fed71 = 0x60;
    *(uint64_t*)0x7fff001fed70 = v5604;

    // 0x142262c55: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc54131cf401df7a;

    // 0x142262d56: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5994;

    // 0x142262dac: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t548;
    *(uint8_t*)0x7fff001fed86 = t549;
    *(uint8_t*)0x7fff001fed85 = t550;
    *(uint8_t*)0x7fff001fed84 = t551;
    *(uint8_t*)0x7fff001fed83 = t552;
    *(uint8_t*)0x7fff001fed82 = t553;
    *(uint8_t*)0x7fff001fed81 = t554;
    *(uint64_t*)0x7fff001fed80 = v6097;

    // 0x142262dcc: and r11d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x142262dcf: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t556;
    *(uint8_t*)0x7fff001fee1e = t557;
    *(uint8_t*)0x7fff001fee1d = t558;
    *(uint8_t*)0x7fff001fee1c = t559;
    *(uint8_t*)0x7fff001fee1b = t560;
    *(uint8_t*)0x7fff001fee1a = t561;
    *(uint8_t*)0x7fff001fee19 = t562;
    *(uint64_t*)0x7fff001fee18 = v6146;

    // 0x142262ded: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6196;

    // 0x142262e1c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6244;

    // 0x142262e55: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t563;
    *(uint8_t*)0x7fff001fedc6 = t564;
    *(uint8_t*)0x7fff001fedc5 = t565;
    *(uint8_t*)0x7fff001fedc4 = t566;
    *(uint8_t*)0x7fff001fedc3 = t567;
    *(uint8_t*)0x7fff001fedc2 = t568;
    *(uint8_t*)0x7fff001fedc1 = t569;
    *(uint64_t*)0x7fff001fedc0 = v6317;

    // 0x142262e98: and r8d, 0x385967
    *(bytes<0>*)<sym> = t570;

    // 0x142262e9f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t571;

    // 0x142262ea2: adc eax, 0
    *(bytes<0>*)<sym> = t572;

    // 0x142262ea8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x142262eab: sbb eax, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x142262eae: add eax, 0x3c2cb3
    *(bytes<0>*)<sym> = t575;

    // 0x142262ed0: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6042;

    // 0x142262ee0: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5720;

    // 0x142262f0a: mov r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t520;

    // 0x142262f24: mov ecx, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x142262f2d: mov ebx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x142262f43: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6230;

    // 0x142262f55: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0xb4;
    *(uint8_t*)0x7fff001fed5d = 0x28;
    *(uint8_t*)0x7fff001fed5c = 0xce;
    *(uint8_t*)0x7fff001fed5b = 0x95;
    *(uint8_t*)0x7fff001fed5a = 0xdb;
    *(uint8_t*)0x7fff001fed59 = 0xb2;
    *(uint64_t*)0x7fff001fed58 = v5266;

    // 0x142262f76: cmp r10b, r9b
    *(bytes<0>*)<sym> = t578;

    // 0x142262f7c: cmp r9b, bl
    *(bytes<0>*)<sym> = t579;

    // 0x142262f9b: movzx r9d, bl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x142262fc4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t582;
    *(uint8_t*)0x7fff001feda6 = t583;
    *(uint8_t*)0x7fff001feda5 = t584;
    *(uint8_t*)0x7fff001feda4 = t585;
    *(uint8_t*)0x7fff001feda3 = t586;
    *(uint8_t*)0x7fff001feda2 = t587;
    *(uint8_t*)0x7fff001feda1 = t588;
    *(uint64_t*)0x7fff001feda0 = v6868;

    // 0x142262ff8: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v6922;

    // 0x142262fff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6940;

    // 0x142263022: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6993;

    // 0x14226302a: mov ecx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14226302c: and ecx, 0x14c85f
    *(bytes<0>*)<sym> = t597;

    // 0x142263032: add ecx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x142263039: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t599;

    // 0x142263041: and edi, esi
    *(bytes<0>*)<sym> = t600;

    // 0x142263043: neg ecx
    *(bytes<0>*)<sym> = t601;

    // 0x142263045: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x142263049: add r14d, 0x214c85f
    *(bytes<0>*)<sym> = t603;

    // 0x142263050: and r14d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x142263064: and ecx, 0xf15967
    *(bytes<0>*)<sym> = t605;

    // 0x14226306d: cmp edi, edx
    *(bytes<0>*)<sym> = t606;

    // 0x142263075: cmp r14d, edi
    *(bytes<0>*)<sym> = t607;

    // 0x14226307c: add r10d, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x142263084: lea r9d, [r10 + rbx]
    *(bytes<0>*)<sym> = t609;

    // 0x14226308b: sub r9d, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x14226308e: sub r9d, esi
    *(bytes<0>*)<sym> = t611;

    // 0x1422630a0: and edi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1422630a2: and edx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1422630af: and r13d, 0x390
    *(bytes<0>*)<sym> = t614;

    // 0x1422630b8: cmp edi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x1422630bf: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x1422630c9: and ebx, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x1422630cc: or ebx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x1422630d0: cmp edx, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1422630d7: add ecx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x1422630dc: and edx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1422630de: or edx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x1422630e0: or edx, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x1422630e3: add ebx, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x1422630e6: sub ebx, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1422630e8: add ebx, 0x1c8
    *(bytes<0>*)<sym> = t626;

    // 0x142263102: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t627;
    *(uint8_t*)0x7fff001fedbe = t628;
    *(uint8_t*)0x7fff001fedbd = t629;
    *(uint8_t*)0x7fff001fedbc = t630;
    *(uint8_t*)0x7fff001fedbb = t631;
    *(uint8_t*)0x7fff001fedba = t632;
    *(uint8_t*)0x7fff001fedb9 = t633;
    *(uint64_t*)0x7fff001fedb8 = v7379;

    // 0x142263143: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t634;
    *(uint8_t*)0x7fff001fedce = t635;
    *(uint8_t*)0x7fff001fedcd = t636;
    *(uint8_t*)0x7fff001fedcc = t637;
    *(uint8_t*)0x7fff001fedcb = t638;
    *(uint8_t*)0x7fff001fedca = t639;
    *(uint8_t*)0x7fff001fedc9 = t640;
    *(uint64_t*)0x7fff001fedc8 = v7485;

    // 0x1422631c3: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7634;

    // 0x1422631ca: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t641;
    *(uint8_t*)0x7fff001fed4e = t642;
    *(uint8_t*)0x7fff001fed4d = t643;
    *(uint8_t*)0x7fff001fed4c = t644;
    *(uint8_t*)0x7fff001fed4b = t645;
    *(uint8_t*)0x7fff001fed4a = t646;
    *(uint8_t*)0x7fff001fed49 = t647;
    *(uint64_t*)0x7fff001fed48 = v7660;

    // 0x1422631f7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7701;

    // 0x14226320c: or eax, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x14226320e: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x14226322b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t649;
    *(uint8_t*)0x7fff001fedd6 = t650;
    *(uint8_t*)0x7fff001fedd5 = t651;
    *(uint8_t*)0x7fff001fedd4 = t652;
    *(uint8_t*)0x7fff001fedd3 = t653;
    *(uint8_t*)0x7fff001fedd2 = t654;
    *(uint8_t*)0x7fff001fedd1 = t655;
    *(uint64_t*)0x7fff001fedd0 = v7765;

    // 0x14226323b: and ecx, r14d
    *(bytes<0>*)<sym> = t656;

    // 0x142263257: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t657;

    // 0x14226325b: or edx, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x142263260: cmp edi, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x142263268: cmp esi, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x14226326e: add r8d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x142263274: and ecx, r14d
    *(bytes<0>*)<sym> = t660;

    // 0x142263277: sub r8d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14226327a: sub r8d, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x14226327d: and r14d, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x142263298: or r8d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x14226329e: cmp ebx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x1422632a4: add r13d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x1422632a9: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t667;

    // 0x1422632b3: and ebx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1422632b5: or ebx, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x1422632ba: cmp r14d, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1422632cf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8048;

    // 0x1422632ee: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8067;

    // 0x1422632f2: add edx, r15d
    *(bytes<0>*)<sym> = t671;

    // 0x1422632f5: neg edx
    *(bytes<0>*)<sym> = t672;

    // 0x1422632f9: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t673;

    // 0x142263302: and ecx, r15d
    *(bytes<0>*)<sym> = t674;

    // 0x142263305: or ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x142263307: add ecx, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x14226330a: add r10d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x14226330d: add r10d, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x142263310: sub r10d, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14226338d: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226339b: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x1422633c6: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422633d4: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422633e5: test r10d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x1422633f4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x142263401: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t679;
    *(uint8_t*)0x7fff001fee46 = t680;
    *(uint8_t*)0x7fff001fee45 = t681;
    *(uint8_t*)0x7fff001fee44 = t682;
    *(uint8_t*)0x7fff001fee43 = t683;
    *(uint8_t*)0x7fff001fee42 = t684;
    *(uint8_t*)0x7fff001fee41 = t685;
    *(uint64_t*)0x7fff001fee40 = v8505;

    // 0x14226340b: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t686;
    *(uint8_t*)0x7fff001fee4e = t687;
    *(uint8_t*)0x7fff001fee4d = t688;
    *(uint8_t*)0x7fff001fee4c = t689;
    *(uint8_t*)0x7fff001fee4b = t690;
    *(uint8_t*)0x7fff001fee4a = t691;
    *(uint8_t*)0x7fff001fee49 = t692;
    *(uint64_t*)0x7fff001fee48 = v8518;

    // 0x142263413: mov qword ptr [r8 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t693;
    *(uint8_t*)0x7fff001fee76 = t694;
    *(uint8_t*)0x7fff001fee75 = t695;
    *(uint8_t*)0x7fff001fee74 = t696;
    *(uint8_t*)0x7fff001fee73 = t697;
    *(uint8_t*)0x7fff001fee72 = t698;
    *(uint8_t*)0x7fff001fee71 = t699;
    *(uint64_t*)0x7fff001fee70 = v8531;

    // 0x142263417: mov qword ptr [r8 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7594;

    // 0x142263422: mov qword ptr [r8 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t700;
    *(uint8_t*)0x7fff001fee96 = t701;
    *(uint8_t*)0x7fff001fee95 = t702;
    *(uint8_t*)0x7fff001fee94 = t703;
    *(uint8_t*)0x7fff001fee93 = t704;
    *(uint8_t*)0x7fff001fee92 = t705;
    *(uint8_t*)0x7fff001fee91 = t706;
    *(uint64_t*)0x7fff001fee90 = v8555;

    // 0x14226342a: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t707;
    *(uint8_t*)0x7fff001feece = t708;
    *(uint8_t*)0x7fff001feecd = t709;
    *(uint8_t*)0x7fff001feecc = t710;
    *(uint8_t*)0x7fff001feecb = t711;
    *(uint8_t*)0x7fff001feeca = t712;
    *(uint8_t*)0x7fff001feec9 = t713;
    *(uint64_t*)0x7fff001feec8 = v8568;

    // 0x142263435: mov qword ptr [r8 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8581;

    // 0x142263494: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t714;
    *(uint8_t*)0x7fff001fef2e = t715;
    *(uint8_t*)0x7fff001fef2d = t716;
    *(uint8_t*)0x7fff001fef2c = t717;
    *(uint8_t*)0x7fff001fef2b = t718;
    *(uint8_t*)0x7fff001fef2a = t719;
    *(uint8_t*)0x7fff001fef29 = t720;
    *(uint64_t*)0x7fff001fef28 = v8711;

    // 0x1422634b8: movzx eax, al
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x1422634ea: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8809;

    // 0x14226353f: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v8920;

    // 0x142263583: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0xd1;
    *(uint8_t*)0x7fff001feded = 0xc;
    *(uint8_t*)0x7fff001fedec = 0x60;
    *(uint8_t*)0x7fff001fedeb = 0x5d;
    *(uint8_t*)0x7fff001fedea = 0xa5;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v8994;

    // 0x14226358e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t730;
    *(uint8_t*)0x7fff001fee0e = t731;
    *(uint8_t*)0x7fff001fee0d = t732;
    *(uint8_t*)0x7fff001fee0c = t733;
    *(uint8_t*)0x7fff001fee0b = t734;
    *(uint8_t*)0x7fff001fee0a = t735;
    *(uint8_t*)0x7fff001fee09 = t736;
    *(uint64_t*)0x7fff001fee08 = v9015;

    // 0x14226359b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t737;
    *(uint8_t*)0x7fff001fede6 = t738;
    *(uint8_t*)0x7fff001fede5 = t739;
    *(uint8_t*)0x7fff001fede4 = t740;
    *(uint8_t*)0x7fff001fede3 = t741;
    *(uint8_t*)0x7fff001fede2 = t742;
    *(uint8_t*)0x7fff001fede1 = t743;
    *(uint64_t*)0x7fff001fede0 = v9038;

    // 0x1422635fc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t744;
    *(uint8_t*)0x7fff001fee26 = t745;
    *(uint8_t*)0x7fff001fee25 = t746;
    *(uint8_t*)0x7fff001fee24 = t747;
    *(uint8_t*)0x7fff001fee23 = t748;
    *(uint8_t*)0x7fff001fee22 = t749;
    *(uint8_t*)0x7fff001fee21 = t750;
    *(uint64_t*)0x7fff001fee20 = v9133;

    // 0x14226369a: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t751;
    *(uint8_t*)0x7fff001fef66 = t752;
    *(uint8_t*)0x7fff001fef65 = t753;
    *(uint8_t*)0x7fff001fef64 = t754;
    *(uint8_t*)0x7fff001fef63 = t755;
    *(uint8_t*)0x7fff001fef62 = t756;
    *(uint8_t*)0x7fff001fef61 = t757;
    *(uint64_t*)0x7fff001fef60 = v9279;

    // 0x1422636bb: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t758;
    *(uint8_t*)0x7fff001fef96 = t759;
    *(uint8_t*)0x7fff001fef95 = t760;
    *(uint8_t*)0x7fff001fef94 = t761;
    *(uint8_t*)0x7fff001fef93 = t762;
    *(uint8_t*)0x7fff001fef92 = t763;
    *(uint8_t*)0x7fff001fef91 = t764;
    *(uint64_t*)0x7fff001fef90 = v9318;

    // 0x1422636fb: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t765;
    *(uint8_t*)0x7fff001fef9e = t766;
    *(uint8_t*)0x7fff001fef9d = t767;
    *(uint8_t*)0x7fff001fef9c = t768;
    *(uint8_t*)0x7fff001fef9b = t769;
    *(uint8_t*)0x7fff001fef9a = t770;
    *(uint8_t*)0x7fff001fef99 = t771;
    *(uint64_t*)0x7fff001fef98 = v9380;

    // 0x142263742: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v9483;

    // 0x142263778: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t779;
    *(uint8_t*)0x7fff001fefde = t780;
    *(uint8_t*)0x7fff001fefdd = t781;
    *(uint8_t*)0x7fff001fefdc = t782;
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint64_t*)0x7fff001fefd8 = v9544;

    // 0x14040e312: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x14040e317;

    // 0x14040e31f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x14040e323;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t786;
    *(uint8_t*)0x7fff001feff6 = t787;
    *(uint8_t*)0x7fff001feff5 = t788;
    *(uint8_t*)0x7fff001feff4 = t789;
    *(uint8_t*)0x7fff001feff3 = t790;
    *(uint8_t*)0x7fff001feff2 = t791;
    *(uint8_t*)0x7fff001feff1 = t792;
    *(uint64_t*)0x7fff001feff0 = v9717;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t793;
    *(uint8_t*)0x7fff001fefee = t794;
    *(uint8_t*)0x7fff001fefed = t795;
    *(uint8_t*)0x7fff001fefec = t796;
    *(uint8_t*)0x7fff001fefeb = t797;
    *(uint8_t*)0x7fff001fefea = t798;
    *(uint8_t*)0x7fff001fefe9 = t799;
    *(uint64_t*)0x7fff001fefe8 = v9725;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t800;
    *(uint8_t*)0x7fff001fefe6 = t801;
    *(uint8_t*)0x7fff001fefe5 = t802;
    *(uint8_t*)0x7fff001fefe4 = t803;
    *(uint8_t*)0x7fff001fefe3 = t804;
    *(uint8_t*)0x7fff001fefe2 = t805;
    *(uint8_t*)0x7fff001fefe1 = t806;
    *(uint64_t*)0x7fff001fefe0 = v9757;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v9755;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;
```
