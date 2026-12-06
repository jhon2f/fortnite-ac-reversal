# Devirtualized pseudocode — chain driver_1403e6aae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6aae` |
| seed | `0x1db91e5711122c26` |
| insns_emulated | `3573` |
| expected_insns | `949` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 934 |
| raw mem_writes | 6215 |
| stmts after lifting | 2183 |
| constant-only writes before fold | 1156 |
| constant-only writes after fold  | 1156 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259ce
```

## CSE common sub-expressions

```
    t1 = (v2820 & v2833)
    t2 = (v2835 >> 0x26)
    t3 = (v3430 ^ v2053)
    t4 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t5 = (v4708 ^ v4704)
    t6 = (v4710 * v4704)
    t7 = (v4721 >> 0x3c)
    t8 = (v4730 >> 0x20)
    t9 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t10 = (v4748 ^ v4746)
   t11 = (v4752 * v4746)
   t12 = (v4763 >> 0x3c)
   t13 = (v4772 >> 0x20)
   t14 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t15 = (v4739 ^ v4717)
   t16 = (v4788 * v4704)
   t17 = (v4781 ^ v4759)
   t18 = (v4799 * v4746)
   t19 = (v4795 ^ v4806)
   t20 = (v4817 ^ v4810)
   t21 = (v4841 ^ v4839)
   t22 = (v4843 * v4839)
   t23 = (v4854 >> 0x3c)
   t24 = (v4863 >> 0x20)
   t25 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t26 = (v4872 ^ v4850)
   t27 = (v4879 * v4839)
   t28 = (v4886 ^ v4806)
   t29 = (v4897 ^ v4890)
   t30 = (v4974 | v4899)
   t31 = concat(extract<63:8>(v4976), ((v4981 == 1) ? 0x1 : 0x0))
   t32 = (v4987 ^ v4985)
   t33 = (v5000 * v4985)
   t34 = (v5011 >> 0x3c)
   t35 = (v5020 >> 0x20)
   t36 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t37 = (v5029 ^ v5007)
   t38 = (v5049 * v4985)
   t39 = concat(0x0, (0x1 & ((v4981 == 1) ? 0x1 : 0x0)))
   t40 = (v5056 ^ v4806)
   t41 = (v5076 ^ v5069)
   t42 = concat(0x0, ((v5083 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5101)
   t44 = zext<?>(v5104)
   t45 = (v5127 ^ v5125)
   t46 = (v5129 * v5125)
   t47 = (v5140 >> 0x3c)
   t48 = (v5149 >> 0x20)
   t49 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t50 = (v5158 ^ v5136)
   t51 = (v5165 * v5125)
   t52 = (v5172 ^ v4806)
   t53 = (v5176 - v5183)
   t54 = (v5199 + v5191)
   t55 = (v5201 * v5112)
   t56 = (v5209 + v5183)
   t57 = (v5421 - v5213)
   t58 = (v5643 - v5213)
   t59 = (v5645 - v5444)
   t60 = (v5665 ^ v5661)
   t61 = (v5667 * v5661)
   t62 = (v5678 >> 0x3c)
   t63 = (v5687 >> 0x20)
   t64 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t65 = (v5703 + v5653)
   t66 = (v5696 ^ v5674)
   t67 = (v5713 * v5661)
   t68 = (v5726 ^ v5724)
   t69 = (v5728 * v5724)
   t70 = (v5739 >> 0x3c)
   t71 = (v5748 >> 0x20)
   t72 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t73 = (v5757 ^ v5735)
   t74 = (v5764 * v5724)
   t75 = (v5771 ^ v5720)
   t76 = (v5784 ^ v5782)
   t77 = (v5786 * v5782)
   t78 = (v5797 >> 0x3c)
   t79 = (v5806 >> 0x20)
   t80 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
   t81 = (v5822 ^ v5775)
   t82 = (v5815 ^ v5793)
   t83 = (v5831 * v5782)
   t84 = (v5838 ^ v5720)
   t85 = (v5849 ^ v5842)
   t86 = (v5851 | v5824)
   t87 = (v5867 ^ v5865)
   t88 = (v5869 * v5865)
   t89 = (v5880 >> 0x3c)
   t90 = (v5889 >> 0x20)
   t91 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t92 = (v5898 ^ v5876)
   t93 = (v5905 * v5865)
   t94 = (v5912 ^ v5720)
   t95 = (v5923 ^ v5916)
   t96 = (v5947 + v5213)
   t97 = (v5957 - v5949)
   t98 = (v5925 | v5858)
   t99 = concat(0x0, ((v5996 == 1) ? 0x1 : 0x0))
  t100 = (v6002 ^ v6000)
  t101 = (v6004 * v6000)
  t102 = (v6015 >> 0x3c)
  t103 = (v6024 >> 0x20)
  t104 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
  t105 = (v6033 ^ v6011)
  t106 = (v6047 * v6000)
  t107 = (v6054 ^ v5720)
  t108 = (v6058 - v5213)
  t109 = (v6076 - v5444)
  t110 = (v6108 + v6100)
  t111 = (v5949 + v4514)
  t112 = (v6126 + v6138)
  t113 = (v6167 | v4942)
  t114 = (v6189 - v6187)
  t115 = (v6169 * v6191)
  t116 = (v6231 + v6199)
  t117 = -(v6233)
  t118 = (v6199 + v6249)
  t119 = (v6191 - v6253)
  t120 = (v6269 - v6233)
  t121 = (v6271 - v6249)
  t122 = (v6249 + v6233)
  t123 = (v6399 - v6401)
  t124 = (v6468 - v6470)
  t125 = zext<?>(v6507)
  t126 = zext<?>(v6515)
  t127 = zext<?>(v6547)
  t128 = (v6582 >> 0x1d)
  t129 = zext<?>(v6591)
  t130 = zext<?>(v6594)
  t131 = concat(0x0, (((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6636)
  t134 = zext<?>(v6647)
  t135 = zext<?>(v6655)
  t136 = zext<?>(v6664)
  t137 = zext<?>(v6673)
  t138 = (v6665 << 0x1d)
  t139 = (v6524 >> 0x3a)
  t140 = concat(0x0, extract<7:0>(v6702))
  t141 = concat(0x0, (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6728)
  t143 = concat(extract<63:8>(v6729), ((v6742 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (((((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v6729), (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6770)
  t148 = zext<?>(v6779)
  t149 = concat(extract<63:8>(v6648), ((v6793 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, (extract<7:0>(v6702) + (((((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))))
  t151 = concat(0x0, ((((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0) & ((v6793 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, (((((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0) & ((v6793 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0) & ((v6793 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702)))
  t154 = concat(0x0, ((extract<7:0>(v6702) + (((((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))) - ((((((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0) & ((v6793 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702))))
  t155 = (v6688 & v6843)
  t156 = zext<?>(v6853)
  t157 = (v6854 << 0x3a)
  t158 = (v6845 | v6856)
  t159 = (v6870 - v6863)
  t160 = (v6989 | v4899)
  t161 = (v6998 - v7000)
  t162 = (v6991 | v4819)
  t163 = concat(extract<63:8>(v7067), ((v7026 == 0) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v7067), (((v7026 == 0) ? 0x1 : 0x0) & 0x96))
  t165 = zext<?>(v7132)
  t166 = (v7124 | v7133)
  t167 = (v7142 * v7002)
  t168 = (v7151 + v7000)
  t169 = (v7176 - v7174)
  t170 = (v7196 * v7204)
  t171 = (v7204 * v7178)
  t172 = -(v7174)
  t173 = (v7174 + v7210)
  t174 = (v7216 - v7210)
  t175 = (v7178 - v7210)
  t176 = (v7224 + v7250)
  t177 = (v7248 - v7250)
  t178 = (v7306 - v7304)
  t179 = (v7350 + v7342)
  t180 = -(v7206)
  t181 = (v7444 + v7436)
  t182 = (v7436 - v7454)
  t183 = (v7466 + v7458)
  t184 = (v7468 + 0x4011)
  t185 = (v7496 + v7488)
  t186 = (v7518 + v7510)
  t187 = (v7532 + v7206)
  t188 = (v7540 + v7454)
  t189 = (v7580 + v7572)
  t190 = (v7582 + v7030)
  t191 = (v7766 * v7764)
  t192 = (v7772 >> 0x20)
  t193 = (v7781 >> 0x3c)
  t194 = (v7774 >> (zext<64>(extract<7:0>(v7783)) & 0x3f))
  t195 = (v7790 ^ v7768)
  t196 = (v7799 * v7764)
  t197 = (v7806 ^ v7760)
  t198 = (v7762 << 0x30)
  t199 = (v7817 | v7656)
  t200 = (v7831 * v7810)
  t201 = -(v7833)
  t202 = (v7849 * v7810)
  t203 = (v7855 ^ v7760)
  t204 = (v7857 ^ v7851)
  t205 = (v7871 * v7810)
  t206 = (v7877 - v7873)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2050)
  t215 = extract<55:48>(v2050)
  t216 = extract<47:40>(v2050)
  t217 = extract<39:32>(v2050)
  t218 = extract<31:24>(v2050)
  t219 = extract<23:16>(v2050)
  t220 = extract<15:8>(v2050)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2051)
  t243 = extract<55:48>(v2051)
  t244 = extract<47:40>(v2051)
  t245 = extract<39:32>(v2051)
  t246 = extract<31:24>(v2051)
  t247 = extract<23:16>(v2051)
  t248 = extract<15:8>(v2051)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2403)
  t271 = extract<55:48>(v2403)
  t272 = extract<47:40>(v2403)
  t273 = extract<39:32>(v2403)
  t274 = extract<31:24>(v2403)
  t275 = extract<23:16>(v2403)
  t276 = extract<15:8>(v2403)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2049)
  t285 = extract<55:48>(v2049)
  t286 = extract<47:40>(v2049)
  t287 = extract<39:32>(v2049)
  t288 = extract<31:24>(v2049)
  t289 = extract<23:16>(v2049)
  t290 = extract<15:8>(v2049)
  t291 = extract<63:56>(v3571)
  t292 = extract<55:48>(v3571)
  t293 = extract<47:40>(v3571)
  t294 = extract<39:32>(v3571)
  t295 = extract<31:24>(v3571)
  t296 = extract<23:16>(v3571)
  t297 = extract<15:8>(v3571)
  t298 = extract<63:56>(v4527)
  t299 = extract<55:48>(v4527)
  t300 = extract<47:40>(v4527)
  t301 = extract<39:32>(v4527)
  t302 = extract<31:24>(v4527)
  t303 = extract<23:16>(v4527)
  t304 = extract<15:8>(v4527)
  t305 = extract<63:56>(v4540)
  t306 = extract<55:48>(v4540)
  t307 = extract<47:40>(v4540)
  t308 = extract<39:32>(v4540)
  t309 = extract<31:24>(v4540)
  t310 = extract<23:16>(v4540)
  t311 = extract<15:8>(v4540)
  t312 = extract<63:56>(v4553)
  t313 = extract<55:48>(v4553)
  t314 = extract<47:40>(v4553)
  t315 = extract<39:32>(v4553)
  t316 = extract<31:24>(v4553)
  t317 = extract<23:16>(v4553)
  t318 = extract<15:8>(v4553)
  t319 = extract<63:56>(v4566)
  t320 = extract<55:48>(v4566)
  t321 = extract<47:40>(v4566)
  t322 = extract<39:32>(v4566)
  t323 = extract<31:24>(v4566)
  t324 = extract<23:16>(v4566)
  t325 = extract<15:8>(v4566)
  t326 = extract<63:56>(v4579)
  t327 = extract<55:48>(v4579)
  t328 = extract<47:40>(v4579)
  t329 = extract<39:32>(v4579)
  t330 = extract<31:24>(v4579)
  t331 = extract<23:16>(v4579)
  t332 = extract<15:8>(v4579)
  t333 = extract<63:56>(v4592)
  t334 = extract<55:48>(v4592)
  t335 = extract<47:40>(v4592)
  t336 = extract<39:32>(v4592)
  t337 = extract<31:24>(v4592)
  t338 = extract<23:16>(v4592)
  t339 = extract<15:8>(v4592)
  t340 = extract<63:56>(v4607)
  t341 = extract<55:48>(v4607)
  t342 = extract<47:40>(v4607)
  t343 = extract<39:32>(v4607)
  t344 = extract<31:24>(v4607)
  t345 = extract<23:16>(v4607)
  t346 = extract<15:8>(v4607)
  t347 = extract<63:56>(v4819)
  t348 = extract<55:48>(v4819)
  t349 = extract<47:40>(v4819)
  t350 = extract<39:32>(v4819)
  t351 = extract<31:24>(v4819)
  t352 = extract<23:16>(v4819)
  t353 = extract<15:8>(v4819)
  t354 = extract<63:56>(v4899)
  t355 = extract<55:48>(v4899)
  t356 = extract<47:40>(v4899)
  t357 = extract<39:32>(v4899)
  t358 = extract<31:24>(v4899)
  t359 = extract<23:16>(v4899)
  t360 = extract<15:8>(v4899)
  t361 = extract<63:56>(v4750)
  t362 = extract<55:48>(v4750)
  t363 = extract<47:40>(v4750)
  t364 = extract<39:32>(v4750)
  t365 = extract<31:24>(v4750)
  t366 = extract<23:16>(v4750)
  t367 = extract<15:8>(v4750)
  t368 = extract<63:56>(v5078)
  t369 = extract<55:48>(v5078)
  t370 = extract<47:40>(v5078)
  t371 = extract<39:32>(v5078)
  t372 = extract<31:24>(v5078)
  t373 = extract<23:16>(v5078)
  t374 = extract<15:8>(v5078)
  t375 = (0x1 & ((v4981 == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v5100)
  t377 = (extract<31:0>(v5098) & v5101)
  t378 = extract<63:56>(v5105)
  t379 = extract<55:48>(v5105)
  t380 = extract<47:40>(v5105)
  t381 = extract<39:32>(v5105)
  t382 = extract<31:24>(v5104)
  t383 = extract<23:16>(v5104)
  t384 = extract<15:8>(v5104)
  t385 = extract<63:56>(v6058)
  t386 = extract<55:48>(v6058)
  t387 = extract<47:40>(v6058)
  t388 = extract<39:32>(v6058)
  t389 = extract<31:24>(v6058)
  t390 = extract<23:16>(v6058)
  t391 = extract<15:8>(v6058)
  t392 = extract<63:56>(v6148)
  t393 = extract<55:48>(v6148)
  t394 = extract<47:40>(v6148)
  t395 = extract<39:32>(v6148)
  t396 = extract<31:24>(v6148)
  t397 = extract<23:16>(v6148)
  t398 = extract<15:8>(v6148)
  t399 = extract<63:56>(v6169)
  t400 = extract<55:48>(v6169)
  t401 = extract<47:40>(v6169)
  t402 = extract<39:32>(v6169)
  t403 = extract<31:24>(v6169)
  t404 = extract<23:16>(v6169)
  t405 = extract<15:8>(v6169)
  t406 = extract<63:56>(v6449)
  t407 = extract<55:48>(v6449)
  t408 = extract<47:40>(v6449)
  t409 = extract<39:32>(v6449)
  t410 = extract<31:24>(v6449)
  t411 = extract<23:16>(v6449)
  t412 = extract<15:8>(v6449)
  t413 = extract<31:0>(v5663)
  t414 = (v6515 & 0x1fffffff)
  t415 = extract<31:0>(v6584)
  t416 = -(v6547)
  t417 = (v6591 + extract<31:0>(v6617))
  t418 = (v6636 & 0x1fffffff)
  t419 = (v6636 - v6594)
  t420 = (v6655 - extract<31:0>(v6634))
  t421 = (0x1fffffff & v6664)
  t422 = -(v6647)
  t423 = (extract<31:0>(v6584) + extract<31:0>(v6617))
  t424 = (v6728 & 0x1fffffff)
  t425 = (v6673 - v6647)
  t426 = (v6594 + extract<31:0>(v6634))
  t427 = -(v6770)
  t428 = (v6779 & 0x1fffffff)
  t429 = ((extract<7:0>(v6702) + (((((~(v6611) & ~(v6615)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6720) & ~(v6724)) == 1) ? 0x1 : 0x0))) - ((((((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0) & ((v6793 == 1) ? 0x1 : 0x0)) | (((~(v6762) & ~(v6766)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702)))
  t430 = zext<?>(v6852)
  t431 = extract<63:56>(v7030)
  t432 = extract<55:48>(v7030)
  t433 = extract<47:40>(v7030)
  t434 = extract<39:32>(v7030)
  t435 = extract<31:24>(v7030)
  t436 = extract<23:16>(v7030)
  t437 = extract<15:8>(v7030)
  t438 = extract<63:56>(v6364)
  t439 = extract<55:48>(v6364)
  t440 = extract<47:40>(v6364)
  t441 = extract<39:32>(v6364)
  t442 = extract<31:24>(v6364)
  t443 = extract<23:16>(v6364)
  t444 = extract<15:8>(v6364)
  t445 = extract<63:56>(v7054)
  t446 = extract<55:48>(v7054)
  t447 = extract<47:40>(v7054)
  t448 = extract<39:32>(v7054)
  t449 = extract<31:24>(v7054)
  t450 = extract<23:16>(v7054)
  t451 = extract<15:8>(v7054)
  t452 = extract<63:56>(v6892)
  t453 = extract<55:48>(v6892)
  t454 = extract<47:40>(v6892)
  t455 = extract<39:32>(v6892)
  t456 = extract<31:24>(v6892)
  t457 = extract<23:16>(v6892)
  t458 = extract<15:8>(v6892)
  t459 = (((v7026 == 0) ? 0x1 : 0x0) & 0x96)
  t460 = zext<?>(v7131)
  t461 = extract<63:56>(v7155)
  t462 = extract<55:48>(v7155)
  t463 = extract<47:40>(v7155)
  t464 = extract<39:32>(v7155)
  t465 = extract<31:24>(v7155)
  t466 = extract<23:16>(v7155)
  t467 = extract<15:8>(v7155)
  t468 = extract<63:56>(v7285)
  t469 = extract<55:48>(v7285)
  t470 = extract<47:40>(v7285)
  t471 = extract<39:32>(v7285)
  t472 = extract<31:24>(v7285)
  t473 = extract<23:16>(v7285)
  t474 = extract<15:8>(v7285)
  t475 = extract<63:56>(v7638)
  t476 = extract<55:48>(v7638)
  t477 = extract<47:40>(v7638)
  t478 = extract<39:32>(v7638)
  t479 = extract<31:24>(v7638)
  t480 = extract<23:16>(v7638)
  t481 = extract<15:8>(v7638)
  t482 = extract<63:56>(v7646)
  t483 = extract<55:48>(v7646)
  t484 = extract<47:40>(v7646)
  t485 = extract<39:32>(v7646)
  t486 = extract<31:24>(v7646)
  t487 = extract<23:16>(v7646)
  t488 = extract<15:8>(v7646)
  t489 = extract<63:56>(v7678)
  t490 = extract<55:48>(v7678)
  t491 = extract<47:40>(v7678)
  t492 = extract<39:32>(v7678)
  t493 = extract<31:24>(v7678)
  t494 = extract<23:16>(v7678)
  t495 = extract<15:8>(v7678)
  t496 = extract<63:56>(v7676)
  t497 = extract<55:48>(v7676)
  t498 = extract<47:40>(v7676)
  t499 = extract<39:32>(v7676)
  t500 = extract<31:24>(v7676)
  t501 = extract<23:16>(v7676)
  t502 = extract<15:8>(v7676)
  t503 = extract<7:0>(v7824)
  t504 = (0x2 * extract<7:0>(v7824))
  t505 = (0x3 * extract<7:0>(v7824))
  t506 = (0x4 * extract<7:0>(v7824))
  t507 = (0x5 * extract<7:0>(v7824))
  t508 = (0x6 * extract<7:0>(v7824))
  t509 = (0x7 * extract<7:0>(v7824))
  t510 = (0x8 * extract<7:0>(v7824))
  t511 = (0x9 * extract<7:0>(v7824))
  t512 = (0xa * extract<7:0>(v7824))
  t513 = (0xb * extract<7:0>(v7824))
  t514 = (0xc * extract<7:0>(v7824))
  t515 = (0xd * extract<7:0>(v7824))
  t516 = (0xe * extract<7:0>(v7824))
  t517 = (0xf * extract<7:0>(v7824))
  t518 = (0x10 * extract<7:0>(v7824))
  t519 = (0x11 * extract<7:0>(v7824))
  t520 = (0x12 * extract<7:0>(v7824))
  t521 = (0x13 * extract<7:0>(v7824))
  t522 = (0x14 * extract<7:0>(v7824))
  t523 = (0x15 * extract<7:0>(v7824))
  t524 = (0x16 * extract<7:0>(v7824))
  t525 = (0x17 * extract<7:0>(v7824))
  t526 = (0x18 * extract<7:0>(v7824))
  t527 = (0x19 * extract<7:0>(v7824))
  t528 = (0x1a * extract<7:0>(v7824))
  t529 = (0x1b * extract<7:0>(v7824))
  t530 = (0x1c * extract<7:0>(v7824))
  t531 = (0x1d * extract<7:0>(v7824))
  t532 = (0x1e * extract<7:0>(v7824))
  t533 = (0x1f * extract<7:0>(v7824))
  t534 = (0x20 * extract<7:0>(v7824))
  t535 = (0x21 * extract<7:0>(v7824))
  t536 = (0x22 * extract<7:0>(v7824))
  t537 = (0x23 * extract<7:0>(v7824))
  t538 = (0x24 * extract<7:0>(v7824))
  t539 = (0x25 * extract<7:0>(v7824))
  t540 = (0x26 * extract<7:0>(v7824))
  t541 = (0x27 * extract<7:0>(v7824))
  t542 = (0x28 * extract<7:0>(v7824))
  t543 = (0x29 * extract<7:0>(v7824))
  t544 = (0x2a * extract<7:0>(v7824))
  t545 = (0x2b * extract<7:0>(v7824))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401505b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414694d4: mov rbp, rsp
    rbp = v2783;

    // 0x1414694e3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1414694ef: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14146950d: mov rsi, rax
    rsi = v2820;

    // 0x141469510: mov rcx, rdi
    rcx = v2807;

    // 0x14146951b: and rax, r8
    rax = t1;

    // 0x14146951e: mov rdx, rdi
    rdx = v2807;

    // 0x141469527: shr rsi, 0x26
    rsi = t2;

    // 0x14146952f: add rcx, rsi
    rcx = v2878;

    // 0x141469532: mov rsi, rcx
    rsi = v2882;

    // 0x14146953d: add rcx, rax
    rcx = v2866;

    // 0x141469559: mov r9, r11
    r9 = v2805;

    // 0x141469560: mov rax, r11
    rax = v2805;

    // 0x141469567: mov r8, rcx
    r8 = v2906;

    // 0x141469571: mov rbx, rcx
    rbx = v2906;

    // 0x1414695aa: mov rdi, rcx
    rdi = v2906;

    // 0x1414695bd: mov r10, r11
    r10 = v2805;

    // 0x1414695f5: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x141469623: mov r11, qword ptr [rbp - 0x28]
    r11 = v3086;

    // 0x14146962a: or r11, rax
    r11 = v3312;

    // 0x141469643: mov rbx, rcx
    rbx = v3354;

    // 0x141469658: mov r14, rcx
    r14 = v3375;

    // 0x14146966d: mov r9, rcx
    r9 = v3396;

    // 0x14146968e: mov r10, rcx
    r10 = v3422;

    // 0x14146969e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1414696ad: mov rcx, rax
    rcx = v3443;

    // 0x1414696b3: mov rdx, rcx
    rdx = v3447;

    // 0x1414696c6: mov rdx, r9
    rdx = v3398;

    // 0x1414696c9: or rdx, rbx
    rdx = v3356;

    // 0x1414696d7: add r13, rdi
    r13 = v3488;

    // 0x1414696f7: mov rcx, rax
    rcx = v3443;

    // 0x141469709: xor r10, qword ptr [r12 + 0xf8]
    r10 = t3;

    // 0x141469718: add r15, rdi
    r15 = v3589;

    // 0x141469750: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14146976b: imul r9, rdi
    r9 = v3678;

    // 0x141469793: imul rdx, r14
    rdx = v3717;

    // 0x1414697bd: mov r8, rbx
    r8 = v3356;

    // 0x1414697c8: add r9, rdi
    r9 = v3783;

    // 0x1414697fc: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x141469800: mov rcx, r11
    rcx = v3863;

    // 0x141469811: mov rax, rcx
    rax = v3867;

    // 0x141469817: mov rdi, rax
    rdi = v3878;

    // 0x141469823: imul rbx, r14
    rbx = v3855;

    // 0x141469841: add rax, rdi
    rax = v3883;

    // 0x141469850: add rcx, rax
    rcx = v3938;

    // 0x141469860: add r14, r14
    r14 = v3950;

    // 0x141469863: mov rdi, rcx
    rdi = v3940;

    // 0x141469866: sub rcx, r14
    rcx = v3940;

    // 0x141469869: mov r14, rax
    r14 = v3922;

    // 0x141469876: mov r14, rax
    r14 = v3922;

    // 0x1414698bb: mov rax, rdx
    rax = v4084;

    // 0x1414698df: add r14, rcx
    r14 = v4140;

    // 0x1414698ec: mov rdx, r11
    rdx = v3863;

    // 0x1414698ef: mov rdi, r11
    rdi = v3863;

    // 0x1414698f2: xor rdi, rsi
    rdi = v4160;

    // 0x1414698f9: mov rcx, rdi
    rcx = v4173;

    // 0x141469900: mov rax, rdi
    rax = v4173;

    // 0x141469914: xor r11, r10
    r11 = v4202;

    // 0x14146991b: mov rcx, r11
    rcx = v4211;

    // 0x141469922: mov rbx, r11
    rbx = v4211;

    // 0x141469944: mov r11, rdx
    r11 = v4162;

    // 0x141469947: mov r10, rdx
    r10 = v4162;

    // 0x14146994a: xor r10, rdi
    r10 = v4262;

    // 0x141469951: mov rcx, r10
    rcx = v4275;

    // 0x141469958: mov rdx, r10
    rdx = v4275;

    // 0x141469976: mov r10, r11
    r10 = v4264;

    // 0x141469979: mov rsi, r11
    rsi = v4264;

    // 0x14146997c: xor r10, rdi
    r10 = v4322;

    // 0x141469983: mov rcx, r10
    rcx = v4335;

    // 0x14146998a: mov r11, r10
    r11 = v4335;

    // 0x1414699b8: mov rdi, rbx
    rdi = v4258;

    // 0x1414699e6: mov rdi, rsi
    rdi = v4326;

    // 0x1414699e9: xor rdi, rdx
    rdi = v4446;

    // 0x1414699f0: mov rcx, rdi
    rcx = v4457;

    // 0x1414699f7: mov r11, rdi
    r11 = v4457;

    // 0x141469a18: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141469a20: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141469a2c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141469a35: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141469a41: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141469a50: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141469a5f: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141469a6b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141469a73: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141469a82: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141469a91: mov rax, qword ptr [rbp - 0x28]
    rax = v3319;

    // 0x141469a95: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3552;

    // 0x141469a99: mov rax, qword ptr [rdx + rax]
    rax = t4;

    // 0x141469ad9: mov rsi, rax
    rsi = v4684;

    // 0x141469aed: mov r10, rcx
    r10 = v4605;

    // 0x141469af0: mov r8, rcx
    r8 = v4605;

    // 0x141469af3: xor r8, rdx
    r8 = t5;

    // 0x141469af6: imul r8, rdx
    r8 = t6;

    // 0x141469afa: mov rcx, r8
    rcx = v4717;

    // 0x141469afd: shr rcx, 0x3c
    rcx = t7;

    // 0x141469b01: mov rax, r8
    rax = v4717;

    // 0x141469b04: shr rax, 0x20
    rax = t8;

    // 0x141469b08: shr rax, cl
    rax = t9;

    // 0x141469b15: mov r15, r10
    r15 = v4706;

    // 0x141469b18: mov r13, r10
    r13 = v4706;

    // 0x141469b1b: xor r15, r11
    r15 = t10;

    // 0x141469b1e: imul r15, r11
    r15 = t11;

    // 0x141469b22: mov rcx, r15
    rcx = v4759;

    // 0x141469b25: shr rcx, 0x3c
    rcx = t12;

    // 0x141469b29: mov r10, r15
    r10 = v4759;

    // 0x141469b2c: shr r10, 0x20
    r10 = t13;

    // 0x141469b30: shr r10, cl
    r10 = t14;

    // 0x141469b33: xor rax, r8
    rax = t15;

    // 0x141469b36: imul rax, rdx
    rax = t16;

    // 0x141469b3a: xor r10, r15
    r10 = t17;

    // 0x141469b3d: imul r10, r11
    r10 = t18;

    // 0x141469b41: xor rax, r10
    rax = t19;

    // 0x141469b4e: xor rcx, rax
    rcx = t20;

    // 0x141469b51: mov r15, rcx
    r15 = v4819;

    // 0x141469b65: mov rdx, r13
    rdx = v4750;

    // 0x141469b68: xor rdx, rax
    rdx = t21;

    // 0x141469b6b: imul rdx, rax
    rdx = t22;

    // 0x141469b6f: mov rcx, rdx
    rcx = v4850;

    // 0x141469b72: shr rcx, 0x3c
    rcx = t23;

    // 0x141469b76: mov r8, rdx
    r8 = v4850;

    // 0x141469b79: shr r8, 0x20
    r8 = t24;

    // 0x141469b7d: shr r8, cl
    r8 = t25;

    // 0x141469b80: xor r8, rdx
    r8 = t26;

    // 0x141469b83: imul r8, rax
    r8 = t27;

    // 0x141469b87: xor r8, r10
    r8 = t28;

    // 0x141469b94: xor rcx, r8
    rcx = t29;

    // 0x141469ba2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3249;

    // 0x141469bb2: mov rdi, rsi
    rdi = v4921;

    // 0x141469bb5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3645;

    // 0x141469bcc: sub r11, rbx
    r11 = v4960;

    // 0x141469bcf: imul r11, rax
    r11 = v4962;

    // 0x141469bd3: mov rax, r15
    rax = v4826;

    // 0x141469bd6: or rax, rcx
    rax = t30;

    // 0x141469bd9: sete al
    rax = t31;

    // 0x141469be6: mov r8, r13
    r8 = v4750;

    // 0x141469bf0: xor r8, rdx
    r8 = t32;

    // 0x141469bf3: imul r8, rdx
    r8 = t33;

    // 0x141469bf7: mov rcx, r8
    rcx = v5007;

    // 0x141469bfa: shr rcx, 0x3c
    rcx = t34;

    // 0x141469bfe: mov r15, r8
    r15 = v5007;

    // 0x141469c01: shr r15, 0x20
    r15 = t35;

    // 0x141469c05: shr r15, cl
    r15 = t36;

    // 0x141469c16: xor r15, r8
    r15 = t37;

    // 0x141469c19: imul r15, rdx
    r15 = t38;

    // 0x141469c1d: mov rcx, rsi
    rcx = v4940;

    // 0x141469c20: and cl, al
    rcx = t39;

    // 0x141469c22: xor r15, r10
    r15 = t40;

    // 0x141469c2f: xor rax, r15
    rax = t41;

    // 0x141469c3e: sete dl
    rdx = t42;

    // 0x141469c41: movzx eax, cl
    rax = t43;

    // 0x141469c44: and edx, eax
    rdx = t44;

    // 0x141469c46: mov rsi, rdx
    rsi = v5105;

    // 0x141469c57: mov rdx, r13
    rdx = v4750;

    // 0x141469c5a: xor rdx, rax
    rdx = t45;

    // 0x141469c5d: imul rdx, rax
    rdx = t46;

    // 0x141469c61: mov rcx, rdx
    rcx = v5136;

    // 0x141469c64: shr rcx, 0x3c
    rcx = t47;

    // 0x141469c68: mov r8, rdx
    r8 = v5136;

    // 0x141469c6b: shr r8, 0x20
    r8 = t48;

    // 0x141469c6f: shr r8, cl
    r8 = t49;

    // 0x141469c72: xor r8, rdx
    r8 = t50;

    // 0x141469c75: imul r8, rax
    r8 = t51;

    // 0x141469c79: xor r8, r10
    r8 = t52;

    // 0x141469c7c: add r11, rbx
    r11 = v4970;

    // 0x141469c7f: sub r8, r11
    r8 = t53;

    // 0x141469c8c: add r14, r8
    r14 = t54;

    // 0x141469c8f: imul r14, rsi
    r14 = t55;

    // 0x141469c93: add r14, r11
    r14 = t56;

    // 0x141469ca0: mov rsi, r12
    rsi = v4663;

    // 0x141469ca3: mov rdx, r12
    rdx = v4663;

    // 0x141469ca6: xor rdx, rax
    rdx = v5221;

    // 0x141469cad: mov rcx, rdx
    rcx = v5234;

    // 0x141469cb4: mov r10, rdx
    r10 = v5234;

    // 0x141469cc8: mov r9, r12
    r9 = v4663;

    // 0x141469ccb: xor r9, r8
    r9 = v5263;

    // 0x141469cd2: mov rcx, r9
    rcx = v5274;

    // 0x141469cd9: mov r11, r9
    r11 = v5274;

    // 0x141469d0b: mov r8, r12
    r8 = v4663;

    // 0x141469d0e: xor r8, rdx
    r8 = v5341;

    // 0x141469d15: mov rcx, r8
    rcx = v5352;

    // 0x141469d1c: mov r9, r8
    r9 = v5352;

    // 0x141469d3d: mov r13, rdi
    r13 = v4938;

    // 0x141469d43: mov r11, qword ptr [rbp - 0x18]
    r11 = v3377;

    // 0x141469d54: sub r12, r14
    r12 = t57;

    // 0x141469d5e: imul r12, rdx
    r12 = v5423;

    // 0x141469d72: mov r8, rsi
    r8 = v5223;

    // 0x141469d7c: xor r8, rdx
    r8 = v5457;

    // 0x141469d83: mov rcx, r8
    rcx = v5479;

    // 0x141469d8a: mov r9, r8
    r9 = v5479;

    // 0x141469db3: mov r11, rdx
    r11 = v5550;

    // 0x141469dc0: mov r8, rsi
    r8 = v5223;

    // 0x141469dc3: xor r8, rdx
    r8 = v5554;

    // 0x141469dca: mov rcx, r8
    rcx = v5565;

    // 0x141469dd1: mov r9, r8
    r9 = v5565;

    // 0x141469df6: mov rax, r9
    rax = v5625;

    // 0x141469df9: sub rax, r14
    rax = t58;

    // 0x141469dfc: sub rax, r12
    rax = t59;

    // 0x141469e09: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4566;

    // 0x141469e10: mov r8, r15
    r8 = v5663;

    // 0x141469e13: xor r8, rdx
    r8 = t60;

    // 0x141469e16: imul r8, rdx
    r8 = t61;

    // 0x141469e1a: mov rcx, r8
    rcx = v5674;

    // 0x141469e1d: shr rcx, 0x3c
    rcx = t62;

    // 0x141469e21: mov r10, r8
    r10 = v5674;

    // 0x141469e24: shr r10, 0x20
    r10 = t63;

    // 0x141469e28: shr r10, cl
    r10 = t64;

    // 0x141469e35: add rbx, rax
    rbx = t65;

    // 0x141469e38: xor r10, r8
    r10 = t66;

    // 0x141469e3b: imul r10, rdx
    r10 = t67;

    // 0x141469e49: mov r8, r15
    r8 = v5663;

    // 0x141469e4c: xor r8, rdx
    r8 = t68;

    // 0x141469e4f: imul r8, rdx
    r8 = t69;

    // 0x141469e53: mov rcx, r8
    rcx = v5735;

    // 0x141469e56: shr rcx, 0x3c
    rcx = t70;

    // 0x141469e5a: mov rax, r8
    rax = v5735;

    // 0x141469e5d: shr rax, 0x20
    rax = t71;

    // 0x141469e61: shr rax, cl
    rax = t72;

    // 0x141469e64: xor rax, r8
    rax = t73;

    // 0x141469e67: imul rax, rdx
    rax = t74;

    // 0x141469e6b: xor rax, r10
    rax = t75;

    // 0x141469e78: mov r8, r15
    r8 = v5663;

    // 0x141469e7b: xor r8, rdx
    r8 = t76;

    // 0x141469e7e: imul r8, rdx
    r8 = t77;

    // 0x141469e82: mov rcx, r8
    rcx = v5793;

    // 0x141469e85: shr rcx, 0x3c
    rcx = t78;

    // 0x141469e89: mov r9, r8
    r9 = v5793;

    // 0x141469e8c: shr r9, 0x20
    r9 = t79;

    // 0x141469e90: shr r9, cl
    r9 = t80;

    // 0x141469e9d: xor rcx, rax
    rcx = t81;

    // 0x141469ea0: xor r9, r8
    r9 = t82;

    // 0x141469ea3: imul r9, rdx
    r9 = t83;

    // 0x141469ea7: xor r9, r10
    r9 = t84;

    // 0x141469eb4: xor rdx, r9
    rdx = t85;

    // 0x141469eb7: or rdx, rcx
    rdx = t86;

    // 0x141469ec4: mov r8, r15
    r8 = v5663;

    // 0x141469ec7: xor r8, rax
    r8 = t87;

    // 0x141469eca: imul r8, rax
    r8 = t88;

    // 0x141469ece: mov rcx, r8
    rcx = v5876;

    // 0x141469ed1: shr rcx, 0x3c
    rcx = t89;

    // 0x141469ed5: mov r9, r8
    r9 = v5876;

    // 0x141469ed8: shr r9, 0x20
    r9 = t90;

    // 0x141469edc: shr r9, cl
    r9 = t91;

    // 0x141469edf: xor r9, r8
    r9 = t92;

    // 0x141469ee2: imul r9, rax
    r9 = t93;

    // 0x141469ee6: xor r9, r10
    r9 = t94;

    // 0x141469ef3: xor rcx, r9
    rcx = t95;

    // 0x141469efa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3356;

    // 0x141469f04: lea rsi, [r12 + rbx]
    rsi = v5444;

    // 0x141469f08: add rsi, r14
    rsi = t96;

    // 0x141469f15: sub r9, rsi
    r9 = t97;

    // 0x141469f26: or rcx, rdx
    rcx = t98;

    // 0x141469f29: sete dil
    rdi = t99;

    // 0x141469f37: mov rax, r15
    rax = v5663;

    // 0x141469f3a: xor rax, rdx
    rax = t100;

    // 0x141469f3d: imul rax, rdx
    rax = t101;

    // 0x141469f41: mov rcx, rax
    rcx = v6011;

    // 0x141469f44: shr rcx, 0x3c
    rcx = t102;

    // 0x141469f48: mov r8, rax
    r8 = v6011;

    // 0x141469f4b: shr r8, 0x20
    r8 = t103;

    // 0x141469f4f: shr r8, cl
    r8 = t104;

    // 0x141469f55: xor r8, rax
    r8 = t105;

    // 0x141469f58: imul r8, rdx
    r8 = t106;

    // 0x141469f5c: xor r8, r10
    r8 = t107;

    // 0x141469f63: sub r8, r14
    r8 = t108;

    // 0x141469f66: sub r8, r12
    r8 = t109;

    // 0x141469f69: sub r8, rbx
    r8 = v6084;

    // 0x141469f6c: sub r8, r9
    r8 = v6092;

    // 0x141469f79: add rdx, r8
    rdx = t110;

    // 0x141469f7c: add rsi, qword ptr [rbp - 0x70]
    rsi = t111;

    // 0x141469f80: add rsi, r9
    rsi = v6118;

    // 0x141469f91: add rsi, rax
    rsi = t112;

    // 0x141469f94: add rsi, rdx
    rsi = v6140;

    // 0x141469f9e: mov rax, qword ptr [rbp - 0x10]
    rax = v5105;

    // 0x141469fa2: or rax, qword ptr [rbp - 0xa8]
    rax = t113;

    // 0x141469fad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3571;

    // 0x141469fb1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4527;

    // 0x141469fb8: sub rsi, rdx
    rsi = t114;

    // 0x141469fbb: imul rax, rsi
    rax = t115;

    // 0x141469fc7: mov r10, qword ptr [rbp - 0x88]
    r10 = v5223;

    // 0x141469fce: mov r14, r10
    r14 = v6218;

    // 0x141469fd7: mov rcx, rdx
    rcx = v6187;

    // 0x141469fda: add rcx, rax
    rcx = t116;

    // 0x141469fdd: sub r14, rcx
    r14 = t117;

    // 0x141469fe0: imul r14, qword ptr [rbp - 0x20]
    r14 = v6241;

    // 0x141469fe5: add rax, r14
    rax = t118;

    // 0x141469fe8: sub rsi, rax
    rsi = t119;

    // 0x141469feb: mov rax, qword ptr [rbp - 0x68]
    rax = v4592;

    // 0x141469fef: sub rax, rcx
    rax = t120;

    // 0x141469ff2: sub rax, r14
    rax = t121;

    // 0x141469ff5: add r14, rcx
    r14 = t122;

    // 0x141469ff8: mov rcx, rsi
    rcx = v6261;

    // 0x141469ffb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5596;

    // 0x14146a003: sub rax, rcx
    rax = v6279;

    // 0x14146a006: sub rsi, rcx
    rsi = v6261;

    // 0x14146a009: add r14, rcx
    r14 = v6287;

    // 0x14146a00c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5967;

    // 0x14146a014: sub rsi, rax
    rsi = v6311;

    // 0x14146a017: add r14, rax
    r14 = v6319;

    // 0x14146a022: add r14, rsi
    r14 = v6341;

    // 0x14146a032: or r9, qword ptr [rbp - 0x40]
    r9 = v3396;

    // 0x14146a036: mov rax, qword ptr [rbp - 0x48]
    rax = v4540;

    // 0x14146a03a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4750;

    // 0x14146a041: sub rax, rcx
    rax = t123;

    // 0x14146a044: or rdi, r8
    rdi = v6327;

    // 0x14146a04b: mov r13, rdi
    r13 = v6411;

    // 0x14146a04e: or r13, r9
    r13 = v6392;

    // 0x14146a051: or r13, rdx
    r13 = v6297;

    // 0x14146a058: add rax, rcx
    rax = v6401;

    // 0x14146a05f: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x14146a063: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4637;

    // 0x14146a06a: sub rax, rcx
    rax = t124;

    // 0x14146a071: add rax, rcx
    rax = v6470;

    // 0x14146a078: mov rsi, r10
    rsi = v6218;

    // 0x14146a07d: or eax, r15d
    rax = t125;

    // 0x14146a080: add r10d, r15d
    r10 = t126;

    // 0x14146a083: mov r12, r15
    r12 = v5663;

    // 0x14146a086: mov edi, r10d
    rdi = t126;

    // 0x14146a095: and edi, ecx
    rdi = t127;

    // 0x14146a09a: mov r11, rsi
    r11 = v6503;

    // 0x14146a0ad: mov rcx, r12
    rcx = v6524;

    // 0x14146a0b0: shr rcx, 0x1d
    rcx = t128;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    rbx = t129;

    // 0x14146a0b8: or r11d, ecx
    r11 = t130;

    // 0x14146a0bf: seta dl
    rdx = t131;

    // 0x14146a0c7: seta al
    rax = t132;

    // 0x14146a0ca: add ebx, edx
    rbx = t133;

    // 0x14146a0cc: mov edi, ebx
    rdi = t133;

    // 0x14146a0ce: and edi, r8d
    rdi = t134;

    // 0x14146a0d1: sub ebx, r11d
    rbx = t135;

    // 0x14146a0d4: sub ebx, eax
    rbx = t136;

    // 0x14146a0d6: and r8d, ebx
    r8 = t137;

    // 0x14146a0d9: shl rbx, 0x1d
    rbx = t138;

    // 0x14146a0dd: or r10, rbx
    r10 = v6681;

    // 0x14146a0e4: shr r12, 0x3a
    r12 = t139;

    // 0x14146a0ea: or bl, r12b
    rbx = t140;

    // 0x14146a0f0: seta r15b
    r15 = t141;

    // 0x14146a0f4: add ecx, edx
    rcx = t142;

    // 0x14146a0fc: sete cl
    rcx = t143;

    // 0x14146a0ff: and dl, cl
    rdx = t144;

    // 0x14146a101: or dl, r15b
    rdx = t145;

    // 0x14146a107: seta cl
    rcx = t146;

    // 0x14146a10a: add r11d, eax
    r11 = t147;

    // 0x14146a10d: neg r11d
    r11 = t148;

    // 0x14146a117: sete dil
    rdi = t149;

    // 0x14146a11b: add sil, r12b
    rsi = t140;

    // 0x14146a11e: add sil, dl
    rsi = t150;

    // 0x14146a121: and al, dil
    rax = t151;

    // 0x14146a124: or al, cl
    rax = t152;

    // 0x14146a126: add al, bl
    rax = t153;

    // 0x14146a128: sub sil, al
    rsi = t154;

    // 0x14146a135: and r10, rax
    r10 = t155;

    // 0x14146a138: movzx eax, sil
    rax = t156;

    // 0x14146a13c: shl rax, 0x3a
    rax = t157;

    // 0x14146a140: or r10, rax
    r10 = t158;

    // 0x14146a143: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4579;

    // 0x14146a14a: sub r8, r10
    r8 = t159;

    // 0x14146a151: add r8, r10
    r8 = v6863;

    // 0x14146a154: mov r11, r8
    r11 = v6884;

    // 0x14146a157: mov r8, qword ptr [rbp - 0x58]
    r8 = v5596;

    // 0x14146a15b: or r9, r8
    r9 = v6894;

    // 0x14146a15e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2807;

    // 0x14146a162: mov rax, qword ptr [rbp - 0x28]
    rax = v3319;

    // 0x14146a16d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4084;

    // 0x14146a177: add rax, r9
    rax = v6905;

    // 0x14146a17a: sub rdx, r9
    rdx = v6921;

    // 0x14146a17d: sub rcx, r9
    rcx = v6907;

    // 0x14146a180: mov r12, qword ptr [rbp - 0x18]
    r12 = v5967;

    // 0x14146a188: add rax, rdx
    rax = v6929;

    // 0x14146a18b: sub rcx, rdx
    rcx = v6945;

    // 0x14146a18e: mov r13, qword ptr [rbp - 0x80]
    r13 = v6040;

    // 0x14146a196: add rcx, rax
    rcx = v6959;

    // 0x14146a199: mov rax, qword ptr [rbp - 0xd0]
    rax = v5078;

    // 0x14146a1a0: or rax, qword ptr [rbp - 0xd8]
    rax = t160;

    // 0x14146a1a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4592;

    // 0x14146a1ab: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4620;

    // 0x14146a1b2: sub rsi, rdi
    rsi = t161;

    // 0x14146a1b8: mov r9, qword ptr [rbp - 0x38]
    r9 = v6372;

    // 0x14146a1bf: or rax, qword ptr [rbp - 0xe0]
    rax = t162;

    // 0x14146a1c6: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x14146a1cd: mov r15, qword ptr [rbp - 0x90]
    r15 = v6148;

    // 0x14146a1db: mov rax, qword ptr [rbp - 0x48]
    rax = v6449;

    // 0x14146a1e3: mov rax, qword ptr [rbp - 0x50]
    rax = v6484;

    // 0x14146a1f9: setne al
    rax = t163;

    // 0x14146a1fc: or al, dl
    rax = t163;

    // 0x14146a1fe: and al, r9b
    rax = t164;

    // 0x14146a201: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6411;

    // 0x14146a205: mov rcx, rbx
    rcx = v7118;

    // 0x14146a208: mov r11, qword ptr [rbp - 0x20]
    r11 = v5431;

    // 0x14146a20c: or rcx, r11
    rcx = v7122;

    // 0x14146a20f: movzx eax, al
    rax = t165;

    // 0x14146a212: or rcx, rax
    rcx = t166;

    // 0x14146a215: or rcx, r8
    rcx = v7135;

    // 0x14146a218: mov r14, r8
    r14 = v6894;

    // 0x14146a21b: imul rcx, rsi
    rcx = t167;

    // 0x14146a21f: add rcx, rdi
    rcx = t168;

    // 0x14146a229: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4553;

    // 0x14146a230: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4607;

    // 0x14146a237: sub rdi, rsi
    rdi = t169;

    // 0x14146a244: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4684;

    // 0x14146a259: add rax, rdx
    rax = v7194;

    // 0x14146a25c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6169;

    // 0x14146a260: imul rax, rcx
    rax = t170;

    // 0x14146a264: imul rcx, rdi
    rcx = t171;

    // 0x14146a268: mov r8, qword ptr [rbp - 0x118]
    r8 = v4667;

    // 0x14146a26f: sub r8, rsi
    r8 = t172;

    // 0x14146a272: add rsi, rcx
    rsi = t173;

    // 0x14146a275: sub r8, rcx
    r8 = t174;

    // 0x14146a278: sub rdi, rcx
    rdi = t175;

    // 0x14146a27b: mov rcx, rdi
    rcx = v7240;

    // 0x14146a27e: imul r8, r11
    r8 = v7232;

    // 0x14146a282: add rsi, r8
    rsi = t176;

    // 0x14146a285: sub rcx, r8
    rcx = t177;

    // 0x14146a288: mov rdi, r14
    rdi = v7149;

    // 0x14146a28b: mov r8, rbx
    r8 = v7118;

    // 0x14146a28e: or r8, r14
    r8 = v7149;

    // 0x14146a295: add rcx, rsi
    rcx = v7254;

    // 0x14146a29f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4402;

    // 0x14146a2a6: mov r14, qword ptr [rbp - 0x30]
    r14 = v6058;

    // 0x14146a2aa: sub r14, rcx
    r14 = t178;

    // 0x14146a2ad: mov r8, qword ptr [rbp - 0x70]
    r8 = v4514;

    // 0x14146a2c5: mov rbx, rdi
    rbx = v7270;

    // 0x14146a2c8: sub r14, rsi
    r14 = v7308;

    // 0x14146a2d5: add rdi, r14
    rdi = t179;

    // 0x14146a2d8: add rsi, rcx
    rsi = v7318;

    // 0x14146a2ec: add rcx, rdi
    rcx = v7370;

    // 0x14146a31f: sub rdx, rax
    rdx = t180;

    // 0x14146a32c: add rsi, rdx
    rsi = t181;

    // 0x14146a32f: imul rsi, r11
    rsi = v7446;

    // 0x14146a333: sub rdx, rsi
    rdx = t182;

    // 0x14146a340: add rdi, rdx
    rdi = t183;

    // 0x14146a343: add rdi, 0x4011
    rdi = t184;

    // 0x14146a34e: sub rdx, rdi
    rdx = v7458;

    // 0x14146a35b: add r8, rdx
    r8 = t185;

    // 0x14146a362: sub rdx, r8
    rdx = v7488;

    // 0x14146a36f: add r9, rdx
    r9 = t186;

    // 0x14146a376: add rcx, qword ptr [rbp - 0x78]
    rcx = v3441;

    // 0x14146a37a: add rcx, rax
    rcx = t187;

    // 0x14146a37d: add rcx, rsi
    rcx = t188;

    // 0x14146a380: add rcx, rdi
    rcx = v7548;

    // 0x14146a383: add rcx, r8
    rcx = v7556;

    // 0x14146a386: add rcx, r9
    rcx = v7564;

    // 0x14146a393: add rax, rcx
    rax = t189;

    // 0x14146a396: add rax, r15
    rax = t190;

    // 0x14146a399: mov r12, r10
    r12 = v7028;

    // 0x14146a3a3: pop rbp
    rbp = v2057;

    // 0x1403c289d: mov rsp, r12
    rsp = v7598;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6364;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7054;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7067;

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
    r9 = v6892;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6981;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7155;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7285;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7632;

    // 0x14014ff7b: mov rax, rcx
    rax = v7626;

    // 0x14014ff88: mov r10, rsi
    r10 = v7760;

    // 0x14014ff8b: imul r10, r8
    r10 = t191;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7768;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t192;

    // 0x14014ff96: mov rcx, r10
    rcx = v7768;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t193;

    // 0x14014ff9d: shr rbx, cl
    rbx = t194;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7682;

    // 0x14014ffa3: xor rbx, r10
    rbx = t195;

    // 0x14014ffa6: imul rbx, r8
    rbx = t196;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t197;

    // 0x14014ffad: shl rax, 0x30
    rax = t198;

    // 0x14014ffb1: or rax, r9
    rax = t199;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t200;

    // 0x14014ffc9: neg rcx
    rcx = t201;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t202;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t203;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t204;

    // 0x14014fff8: imul rdx, rbx
    rdx = t205;

    // 0x140150003: sub r9, rdx
    r9 = t206;

    // 0x140150006: mov rdx, rax
    rdx = v7824;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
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
    *(uint8_t*)0x7fff001fee77 = t214;
    *(uint8_t*)0x7fff001fee76 = t215;
    *(uint8_t*)0x7fff001fee75 = t216;
    *(uint8_t*)0x7fff001fee74 = t217;
    *(uint8_t*)0x7fff001fee73 = t218;
    *(uint8_t*)0x7fff001fee72 = t219;
    *(uint8_t*)0x7fff001fee71 = t220;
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
    *(uint8_t*)0x7fff001fee97 = t221;
    *(uint8_t*)0x7fff001fee96 = t222;
    *(uint8_t*)0x7fff001fee95 = t223;
    *(uint8_t*)0x7fff001fee94 = t224;
    *(uint8_t*)0x7fff001fee93 = t225;
    *(uint8_t*)0x7fff001fee92 = t226;
    *(uint8_t*)0x7fff001fee91 = t227;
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
    *(uint8_t*)0x7fff001feecf = t228;
    *(uint8_t*)0x7fff001feece = t229;
    *(uint8_t*)0x7fff001feecd = t230;
    *(uint8_t*)0x7fff001feecc = t231;
    *(uint8_t*)0x7fff001feecb = t232;
    *(uint8_t*)0x7fff001feeca = t233;
    *(uint8_t*)0x7fff001feec9 = t234;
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
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001fef2f = t242;
    *(uint8_t*)0x7fff001fef2e = t243;
    *(uint8_t*)0x7fff001fef2d = t244;
    *(uint8_t*)0x7fff001fef2c = t245;
    *(uint8_t*)0x7fff001fef2b = t246;
    *(uint8_t*)0x7fff001fef2a = t247;
    *(uint8_t*)0x7fff001fef29 = t248;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t249;
    *(uint8_t*)0x7fff001fef3e = t250;
    *(uint8_t*)0x7fff001fef3d = t251;
    *(uint8_t*)0x7fff001fef3c = t252;
    *(uint8_t*)0x7fff001fef3b = t253;
    *(uint8_t*)0x7fff001fef3a = t254;
    *(uint8_t*)0x7fff001fef39 = t255;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t256;
    *(uint8_t*)0x7fff001fef46 = t257;
    *(uint8_t*)0x7fff001fef45 = t258;
    *(uint8_t*)0x7fff001fef44 = t259;
    *(uint8_t*)0x7fff001fef43 = t260;
    *(uint8_t*)0x7fff001fef42 = t261;
    *(uint8_t*)0x7fff001fef41 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef97 = t270;
    *(uint8_t*)0x7fff001fef96 = t271;
    *(uint8_t*)0x7fff001fef95 = t272;
    *(uint8_t*)0x7fff001fef94 = t273;
    *(uint8_t*)0x7fff001fef93 = t274;
    *(uint8_t*)0x7fff001fef92 = t275;
    *(uint8_t*)0x7fff001fef91 = t276;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t277;
    *(uint8_t*)0x7fff001fef9e = t278;
    *(uint8_t*)0x7fff001fef9d = t279;
    *(uint8_t*)0x7fff001fef9c = t280;
    *(uint8_t*)0x7fff001fef9b = t281;
    *(uint8_t*)0x7fff001fef9a = t282;
    *(uint8_t*)0x7fff001fef99 = t283;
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
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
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

    // 0x1403e6ac5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401505c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401505cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401505e4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1414694d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414694eb: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x141469581: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141469589: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3086;

    // 0x1414695b9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1414695cb: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695d4: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695e2: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695ee: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146962d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v3319;

    // 0x14146963d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe07361b356047132;

    // 0x141469652: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x32afab0e03a50a1a;

    // 0x141469667: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x32afab0e03a50a19;

    // 0x141469670: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3396;

    // 0x1414696d3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3441;

    // 0x141469701: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3552;

    // 0x141469711: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v3571;

    // 0x141469732: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5a23343220fff451;

    // 0x141469735: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141469745: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5a23343220fff452;

    // 0x14146974c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3645;

    // 0x14146978f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3377;

    // 0x1414697c0: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x1414697d5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xaa;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0x6e;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0x59;
    *(uint8_t*)0x7fff001fed99 = 0x9;
    *(uint64_t*)0x7fff001fed98 = v3249;

    // 0x141469892: cmp rdi, r14
    *(bytes<0>*)<sym> = v4009;

    // 0x14146989b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414698ad: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xb4;
    *(uint8_t*)0x7fff001fed16 = 0x73;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v4084;

    // 0x1414699be: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xc7;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0xa6;
    *(uint8_t*)0x7fff001fed0c = 0xfc;
    *(uint8_t*)0x7fff001fed0b = 0x7;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0x98;
    *(uint64_t*)0x7fff001fed08 = v4402;

    // 0x141469a15: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84ccb21ee0143d8d;

    // 0x141469a1c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x26;
    *(uint8_t*)0x7fff001fedc6 = 0x1d;
    *(uint8_t*)0x7fff001fedc5 = 0x3d;
    *(uint8_t*)0x7fff001fedc4 = 0x7b;
    *(uint8_t*)0x7fff001fedc3 = 0xc1;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x31;
    *(uint64_t*)0x7fff001fedc0 = v4514;

    // 0x141469a25: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t298;
    *(uint8_t*)0x7fff001fed7e = t299;
    *(uint8_t*)0x7fff001fed7d = t300;
    *(uint8_t*)0x7fff001fed7c = t301;
    *(uint8_t*)0x7fff001fed7b = t302;
    *(uint8_t*)0x7fff001fed7a = t303;
    *(uint8_t*)0x7fff001fed79 = t304;
    *(uint64_t*)0x7fff001fed78 = v4527;

    // 0x141469a31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v4540;

    // 0x141469a3a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t312;
    *(uint8_t*)0x7fff001fed26 = t313;
    *(uint8_t*)0x7fff001fed25 = t314;
    *(uint8_t*)0x7fff001fed24 = t315;
    *(uint8_t*)0x7fff001fed23 = t316;
    *(uint8_t*)0x7fff001fed22 = t317;
    *(uint8_t*)0x7fff001fed21 = t318;
    *(uint64_t*)0x7fff001fed20 = v4553;

    // 0x141469a49: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t319;
    *(uint8_t*)0x7fff001fed96 = t320;
    *(uint8_t*)0x7fff001fed95 = t321;
    *(uint8_t*)0x7fff001fed94 = t322;
    *(uint8_t*)0x7fff001fed93 = t323;
    *(uint8_t*)0x7fff001fed92 = t324;
    *(uint8_t*)0x7fff001fed91 = t325;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x141469a58: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t326;
    *(uint8_t*)0x7fff001fed4e = t327;
    *(uint8_t*)0x7fff001fed4d = t328;
    *(uint8_t*)0x7fff001fed4c = t329;
    *(uint8_t*)0x7fff001fed4b = t330;
    *(uint8_t*)0x7fff001fed4a = t331;
    *(uint8_t*)0x7fff001fed49 = t332;
    *(uint64_t*)0x7fff001fed48 = v4579;

    // 0x141469a67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v4592;

    // 0x141469a7b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t340;
    *(uint8_t*)0x7fff001fed2e = t341;
    *(uint8_t*)0x7fff001fed2d = t342;
    *(uint8_t*)0x7fff001fed2c = t343;
    *(uint8_t*)0x7fff001fed2b = t344;
    *(uint8_t*)0x7fff001fed2a = t345;
    *(uint8_t*)0x7fff001fed29 = t346;
    *(uint64_t*)0x7fff001fed28 = v4607;

    // 0x141469a8a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x32;
    *(uint8_t*)0x7fff001fed3d = 0x6;
    *(uint8_t*)0x7fff001fed3c = 0x29;
    *(uint8_t*)0x7fff001fed3b = 0xd9;
    *(uint8_t*)0x7fff001fed3a = 0xab;
    *(uint8_t*)0x7fff001fed39 = 0x20;
    *(uint64_t*)0x7fff001fed38 = v4620;

    // 0x141469a9d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = v1039;
    *(uint8_t*)0x7fff001fed6e = v1037;
    *(uint8_t*)0x7fff001fed6d = v1035;
    *(uint8_t*)0x7fff001fed6c = v1033;
    *(uint8_t*)0x7fff001fed6b = v1031;
    *(uint8_t*)0x7fff001fed6a = v1029;
    *(uint8_t*)0x7fff001fed69 = v1027;
    *(uint64_t*)0x7fff001fed68 = v4637;

    // 0x141469aae: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141469ac7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4667;

    // 0x141469adc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4684;

    // 0x141469b54: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t347;
    *(uint8_t*)0x7fff001fed56 = t348;
    *(uint8_t*)0x7fff001fed55 = t349;
    *(uint8_t*)0x7fff001fed54 = t350;
    *(uint8_t*)0x7fff001fed53 = t351;
    *(uint8_t*)0x7fff001fed52 = t352;
    *(uint8_t*)0x7fff001fed51 = t353;
    *(uint64_t*)0x7fff001fed50 = v4819;

    // 0x141469b97: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t354;
    *(uint8_t*)0x7fff001fed5e = t355;
    *(uint8_t*)0x7fff001fed5d = t356;
    *(uint8_t*)0x7fff001fed5c = t357;
    *(uint8_t*)0x7fff001fed5b = t358;
    *(uint8_t*)0x7fff001fed5a = t359;
    *(uint8_t*)0x7fff001fed59 = t360;
    *(uint64_t*)0x7fff001fed58 = v4899;

    // 0x141469bad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x96;

    // 0x141469bbb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4942;

    // 0x141469be9: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t361;
    *(uint8_t*)0x7fff001fed86 = t362;
    *(uint8_t*)0x7fff001fed85 = t363;
    *(uint8_t*)0x7fff001fed84 = t364;
    *(uint8_t*)0x7fff001fed83 = t365;
    *(uint8_t*)0x7fff001fed82 = t366;
    *(uint8_t*)0x7fff001fed81 = t367;
    *(uint64_t*)0x7fff001fed80 = v4750;

    // 0x141469c12: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4152;

    // 0x141469c32: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v5078;

    // 0x141469c41: movzx eax, cl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x141469c44: and edx, eax
    *(bytes<0>*)<sym> = t377;

    // 0x141469c49: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
    *(uint64_t*)0x7fff001fee20 = v5105;

    // 0x141469d5a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5431;

    // 0x141469d75: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5223;

    // 0x141469dad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2e1ed8f61ea2bcf6;

    // 0x141469de1: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5596;

    // 0x141469def: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x10;
    *(uint8_t*)0x7fff001fed76 = 0xa0;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x19;
    *(uint8_t*)0x7fff001fed73 = 0xf3;
    *(uint8_t*)0x7fff001fed72 = 0x9a;
    *(uint8_t*)0x7fff001fed71 = 0x6b;
    *(uint64_t*)0x7fff001fed70 = v5625;

    // 0x141469f1c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5967;

    // 0x141469f5f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v6058;

    // 0x141469f97: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v6148;

    // 0x141469fa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
    *(uint64_t*)0x7fff001fee20 = v6169;

    // 0x14146a01a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6040;

    // 0x14146a02a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6372;

    // 0x14146a047: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6411;

    // 0x14146a05b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v6449;

    // 0x14146a074: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = v1039;
    *(uint8_t*)0x7fff001fede6 = v1037;
    *(uint8_t*)0x7fff001fede5 = v1035;
    *(uint8_t*)0x7fff001fede4 = v1033;
    *(uint8_t*)0x7fff001fede3 = v1031;
    *(uint8_t*)0x7fff001fede2 = v1029;
    *(uint8_t*)0x7fff001fede1 = v1027;
    *(uint64_t*)0x7fff001fede0 = v6484;

    // 0x14146a07d: or eax, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x14146a080: add r10d, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x14146a095: and edi, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    *(bytes<0>*)<sym> = t415;

    // 0x14146a0b8: or r11d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x14146a0bd: cmp eax, edi
    *(bytes<0>*)<sym> = t416;

    // 0x14146a0c4: cmp r10d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x14146a0ca: add ebx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x14146a0ce: and edi, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x14146a0d1: sub ebx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x14146a0d4: sub ebx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x14146a0d6: and r8d, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x14146a0ed: cmp r15d, edi
    *(bytes<0>*)<sym> = t422;

    // 0x14146a0f4: add ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x14146a0f6: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t424;

    // 0x14146a104: cmp r8d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x14146a10a: add r11d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x14146a10d: neg r11d
    *(bytes<0>*)<sym> = t427;

    // 0x14146a110: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t428;

    // 0x14146a138: movzx eax, sil
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x14146a1d4: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t431;
    *(uint8_t*)0x7fff001fee46 = t432;
    *(uint8_t*)0x7fff001fee45 = t433;
    *(uint8_t*)0x7fff001fee44 = t434;
    *(uint8_t*)0x7fff001fee43 = t435;
    *(uint8_t*)0x7fff001fee42 = t436;
    *(uint8_t*)0x7fff001fee41 = t437;
    *(uint64_t*)0x7fff001fee40 = v7030;

    // 0x14146a1d7: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v6364;

    // 0x14146a1df: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v7054;

    // 0x14146a1e7: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = v1039;
    *(uint8_t*)0x7fff001fee8e = v1037;
    *(uint8_t*)0x7fff001fee8d = v1035;
    *(uint8_t*)0x7fff001fee8c = v1033;
    *(uint8_t*)0x7fff001fee8b = v1031;
    *(uint8_t*)0x7fff001fee8a = v1029;
    *(uint8_t*)0x7fff001fee89 = v1027;
    *(uint64_t*)0x7fff001fee88 = v7067;

    // 0x14146a1eb: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t452;
    *(uint8_t*)0x7fff001fef2e = t453;
    *(uint8_t*)0x7fff001fef2d = t454;
    *(uint8_t*)0x7fff001fef2c = t455;
    *(uint8_t*)0x7fff001fef2b = t456;
    *(uint8_t*)0x7fff001fef2a = t457;
    *(uint8_t*)0x7fff001fef29 = t458;
    *(uint64_t*)0x7fff001fef28 = v6892;

    // 0x14146a1f2: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v6981;

    // 0x14146a20f: movzx eax, al
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x14146a222: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t461;
    *(uint8_t*)0x7fff001fef46 = t462;
    *(uint8_t*)0x7fff001fef45 = t463;
    *(uint8_t*)0x7fff001fef44 = t464;
    *(uint8_t*)0x7fff001fef43 = t465;
    *(uint8_t*)0x7fff001fef42 = t466;
    *(uint8_t*)0x7fff001fef41 = t467;
    *(uint64_t*)0x7fff001fef40 = v7155;

    // 0x14146a298: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v7285;

    // 0x14146a2ef: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7382;

    // 0x14146a30a: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7411;

    // 0x1403c28a0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1403c28a5;

    // 0x1403c28ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1403c28b1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t475;
    *(uint8_t*)0x7fff001feff6 = t476;
    *(uint8_t*)0x7fff001feff5 = t477;
    *(uint8_t*)0x7fff001feff4 = t478;
    *(uint8_t*)0x7fff001feff3 = t479;
    *(uint8_t*)0x7fff001feff2 = t480;
    *(uint8_t*)0x7fff001feff1 = t481;
    *(uint64_t*)0x7fff001feff0 = v7638;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t482;
    *(uint8_t*)0x7fff001fefee = t483;
    *(uint8_t*)0x7fff001fefed = t484;
    *(uint8_t*)0x7fff001fefec = t485;
    *(uint8_t*)0x7fff001fefeb = t486;
    *(uint8_t*)0x7fff001fefea = t487;
    *(uint8_t*)0x7fff001fefe9 = t488;
    *(uint64_t*)0x7fff001fefe8 = v7646;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t489;
    *(uint8_t*)0x7fff001fefe6 = t490;
    *(uint8_t*)0x7fff001fefe5 = t491;
    *(uint8_t*)0x7fff001fefe4 = t492;
    *(uint8_t*)0x7fff001fefe3 = t493;
    *(uint8_t*)0x7fff001fefe2 = t494;
    *(uint8_t*)0x7fff001fefe1 = t495;
    *(uint64_t*)0x7fff001fefe0 = v7678;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v7676;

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
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;
```
