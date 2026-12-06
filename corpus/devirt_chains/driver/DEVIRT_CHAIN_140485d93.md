# Devirtualized pseudocode — chain driver_140485d93

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140485d93` |
| seed | `0x5a1c40b75f7ea784` |
| insns_emulated | `3607` |
| expected_insns | `949` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cedb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 897 |
| raw mem_writes | 6313 |
| stmts after lifting | 2102 |
| constant-only writes before fold | 1097 |
| constant-only writes after fold  | 1097 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 556 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cedd
```

## CSE common sub-expressions

```
    t1 = (v2820 & v2833)
    t2 = (v2835 >> 0x26)
    t3 = (v3430 ^ v2053)
    t4 = (v4708 ^ v4704)
    t5 = (v4710 * v4704)
    t6 = (v4721 >> 0x3c)
    t7 = (v4730 >> 0x20)
    t8 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
    t9 = (v4748 ^ v4746)
   t10 = (v4752 * v4746)
   t11 = (v4763 >> 0x3c)
   t12 = (v4772 >> 0x20)
   t13 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t14 = (v4739 ^ v4717)
   t15 = (v4788 * v4704)
   t16 = (v4781 ^ v4759)
   t17 = (v4799 * v4746)
   t18 = (v4795 ^ v4806)
   t19 = (v4817 ^ v4810)
   t20 = (v4841 ^ v4839)
   t21 = (v4843 * v4839)
   t22 = (v4854 >> 0x3c)
   t23 = (v4863 >> 0x20)
   t24 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t25 = (v4872 ^ v4850)
   t26 = (v4879 * v4839)
   t27 = (v4886 ^ v4806)
   t28 = (v4897 ^ v4890)
   t29 = (v4974 | v4899)
   t30 = concat(extract<63:8>(v4976), ((v4981 == 1) ? 0x1 : 0x0))
   t31 = (v4987 ^ v4985)
   t32 = (v5000 * v4985)
   t33 = (v5011 >> 0x3c)
   t34 = (v5020 >> 0x20)
   t35 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t36 = (v5029 ^ v5007)
   t37 = (v5049 * v4985)
   t38 = concat(0x0, (0x1 & ((v4981 == 1) ? 0x1 : 0x0)))
   t39 = (v5056 ^ v4806)
   t40 = (v5076 ^ v5069)
   t41 = concat(0x0, ((v5083 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5101)
   t43 = zext<?>(v5104)
   t44 = (v5127 ^ v5125)
   t45 = (v5129 * v5125)
   t46 = (v5140 >> 0x3c)
   t47 = (v5149 >> 0x20)
   t48 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t49 = (v5158 ^ v5136)
   t50 = (v5165 * v5125)
   t51 = (v5172 ^ v4806)
   t52 = (v5176 - v5183)
   t53 = (v5199 + v5191)
   t54 = (v5201 * v5112)
   t55 = (v5209 + v5183)
   t56 = (v5421 - v5213)
   t57 = (v5643 - v5213)
   t58 = (v5645 - v5444)
   t59 = (v5665 ^ v5661)
   t60 = (v5667 * v5661)
   t61 = (v5678 >> 0x3c)
   t62 = (v5687 >> 0x20)
   t63 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t64 = (v5703 + v5653)
   t65 = (v5696 ^ v5674)
   t66 = (v5713 * v5661)
   t67 = (v5726 ^ v5724)
   t68 = (v5728 * v5724)
   t69 = (v5739 >> 0x3c)
   t70 = (v5748 >> 0x20)
   t71 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t72 = (v5757 ^ v5735)
   t73 = (v5764 * v5724)
   t74 = (v5771 ^ v5720)
   t75 = (v5784 ^ v5782)
   t76 = (v5786 * v5782)
   t77 = (v5797 >> 0x3c)
   t78 = (v5806 >> 0x20)
   t79 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
   t80 = (v5822 ^ v5775)
   t81 = (v5815 ^ v5793)
   t82 = (v5831 * v5782)
   t83 = (v5838 ^ v5720)
   t84 = (v5849 ^ v5842)
   t85 = (v5851 | v5824)
   t86 = (v5867 ^ v5865)
   t87 = (v5869 * v5865)
   t88 = (v5880 >> 0x3c)
   t89 = (v5889 >> 0x20)
   t90 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t91 = (v5898 ^ v5876)
   t92 = (v5905 * v5865)
   t93 = (v5912 ^ v5720)
   t94 = (v5923 ^ v5916)
   t95 = (v5947 + v5213)
   t96 = (v5957 - v5949)
   t97 = (v5925 | v5858)
   t98 = concat(0x0, ((v5996 == 1) ? 0x1 : 0x0))
   t99 = (v6002 ^ v6000)
  t100 = (v6004 * v6000)
  t101 = (v6015 >> 0x3c)
  t102 = (v6024 >> 0x20)
  t103 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
  t104 = zext<?>(v6040)
  t105 = (v6033 ^ v6011)
  t106 = (v6048 * v6000)
  t107 = (v6055 ^ v5720)
  t108 = (v6059 - v5213)
  t109 = (v6077 - v5444)
  t110 = (v6093 - v5980)
  t111 = (v6109 + v6101)
  t112 = (v5949 + v4514)
  t113 = (v6119 + v5980)
  t114 = (v6111 * v6041)
  t115 = (v6127 + v6139)
  t116 = (v6141 + v6135)
  t117 = (v6168 | v4942)
  t118 = (v6190 - v6188)
  t119 = (v6170 * v6192)
  t120 = (v6232 + v6200)
  t121 = -(v6234)
  t122 = (v6200 + v6250)
  t123 = (v6192 - v6254)
  t124 = (v6270 - v6234)
  t125 = (v6272 - v6250)
  t126 = (v6250 + v6234)
  t127 = (v6312 - v6330)
  t128 = (v6320 + v6330)
  t129 = (v6334 * v6041)
  t130 = (v6342 + v6361)
  t131 = (v6400 - v6402)
  t132 = (v6041 | v6328)
  t133 = (v6404 * v6439)
  t134 = (v6446 + v6402)
  t135 = (v6473 * v6439)
  t136 = zext<?>(v6508)
  t137 = zext<?>(v6516)
  t138 = zext<?>(v6548)
  t139 = (v6583 >> 0x1d)
  t140 = zext<?>(v6592)
  t141 = zext<?>(v6595)
  t142 = concat(0x0, (((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6637)
  t145 = zext<?>(v6648)
  t146 = zext<?>(v6656)
  t147 = zext<?>(v6665)
  t148 = zext<?>(v6674)
  t149 = (v6666 << 0x1d)
  t150 = (v6525 >> 0x3a)
  t151 = concat(0x0, extract<7:0>(v6703))
  t152 = concat(0x0, (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6729)
  t154 = concat(extract<63:8>(v6730), ((v6743 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v6730), (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6771)
  t159 = zext<?>(v6780)
  t160 = concat(extract<63:8>(v6649), ((v6794 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, (extract<7:0>(v6703) + (((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))))
  t162 = concat(0x0, ((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6794 == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, (((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6794 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, ((((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6794 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6703)))
  t165 = concat(0x0, ((extract<7:0>(v6703) + (((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))) - ((((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6794 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6703))))
  t166 = (v6689 & v6844)
  t167 = zext<?>(v6854)
  t168 = (v6855 << 0x3a)
  t169 = (v6846 | v6857)
  t170 = (v6871 - v6864)
  t171 = (v6873 * v6439)
  t172 = (v6881 + v6864)
  t173 = (v6968 * v6976)
  t174 = (v6978 + v6960)
  t175 = (v6990 | v4899)
  t176 = (v6999 - v7001)
  t177 = (v6992 | v4819)
  t178 = concat(extract<63:8>(v7068), ((v7027 == 0) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v7068), (((v7027 == 0) ? 0x1 : 0x0) & 0x76))
  t180 = (v7121 | v7123)
  t181 = zext<?>(v7133)
  t182 = (v7125 | v7134)
  t183 = (v7143 * v7003)
  t184 = (v7152 + v7001)
  t185 = (v7177 - v7175)
  t186 = (v7197 * v7205)
  t187 = (v7205 * v7179)
  t188 = -(v7175)
  t189 = (v7175 + v7211)
  t190 = (v7217 - v7211)
  t191 = (v7179 - v7211)
  t192 = (v7225 + v7251)
  t193 = (v7249 - v7251)
  t194 = (v7263 * v7275)
  t195 = (v7282 + v7255)
  t196 = (v7307 - v7305)
  t197 = (v7351 + v7343)
  t198 = (v7353 * v6976)
  t199 = (v7371 + v7379)
  t200 = -(v7207)
  t201 = (v7445 + v7437)
  t202 = (v7437 - v7455)
  t203 = (v7467 + v7459)
  t204 = (v7469 + 0x4011)
  t205 = (v7497 + v7489)
  t206 = (v7489 - v7507)
  t207 = (v7519 + v7511)
  t208 = (v7521 * v6976)
  t209 = (v7533 + v7207)
  t210 = (v7541 + v7455)
  t211 = (v7557 + v7507)
  t212 = (v7565 + v7529)
  t213 = (v7581 + v7573)
  t214 = (v7583 + v7031)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v3571)
  t300 = extract<55:48>(v3571)
  t301 = extract<47:40>(v3571)
  t302 = extract<39:32>(v3571)
  t303 = extract<31:24>(v3571)
  t304 = extract<23:16>(v3571)
  t305 = extract<15:8>(v3571)
  t306 = extract<63:56>(v4527)
  t307 = extract<55:48>(v4527)
  t308 = extract<47:40>(v4527)
  t309 = extract<39:32>(v4527)
  t310 = extract<31:24>(v4527)
  t311 = extract<23:16>(v4527)
  t312 = extract<15:8>(v4527)
  t313 = extract<63:56>(v4540)
  t314 = extract<55:48>(v4540)
  t315 = extract<47:40>(v4540)
  t316 = extract<39:32>(v4540)
  t317 = extract<31:24>(v4540)
  t318 = extract<23:16>(v4540)
  t319 = extract<15:8>(v4540)
  t320 = extract<63:56>(v4553)
  t321 = extract<55:48>(v4553)
  t322 = extract<47:40>(v4553)
  t323 = extract<39:32>(v4553)
  t324 = extract<31:24>(v4553)
  t325 = extract<23:16>(v4553)
  t326 = extract<15:8>(v4553)
  t327 = extract<63:56>(v4566)
  t328 = extract<55:48>(v4566)
  t329 = extract<47:40>(v4566)
  t330 = extract<39:32>(v4566)
  t331 = extract<31:24>(v4566)
  t332 = extract<23:16>(v4566)
  t333 = extract<15:8>(v4566)
  t334 = extract<63:56>(v4579)
  t335 = extract<55:48>(v4579)
  t336 = extract<47:40>(v4579)
  t337 = extract<39:32>(v4579)
  t338 = extract<31:24>(v4579)
  t339 = extract<23:16>(v4579)
  t340 = extract<15:8>(v4579)
  t341 = extract<63:56>(v4592)
  t342 = extract<55:48>(v4592)
  t343 = extract<47:40>(v4592)
  t344 = extract<39:32>(v4592)
  t345 = extract<31:24>(v4592)
  t346 = extract<23:16>(v4592)
  t347 = extract<15:8>(v4592)
  t348 = extract<63:56>(v4607)
  t349 = extract<55:48>(v4607)
  t350 = extract<47:40>(v4607)
  t351 = extract<39:32>(v4607)
  t352 = extract<31:24>(v4607)
  t353 = extract<23:16>(v4607)
  t354 = extract<15:8>(v4607)
  t355 = extract<63:56>(v4819)
  t356 = extract<55:48>(v4819)
  t357 = extract<47:40>(v4819)
  t358 = extract<39:32>(v4819)
  t359 = extract<31:24>(v4819)
  t360 = extract<23:16>(v4819)
  t361 = extract<15:8>(v4819)
  t362 = extract<63:56>(v4899)
  t363 = extract<55:48>(v4899)
  t364 = extract<47:40>(v4899)
  t365 = extract<39:32>(v4899)
  t366 = extract<31:24>(v4899)
  t367 = extract<23:16>(v4899)
  t368 = extract<15:8>(v4899)
  t369 = extract<63:56>(v4750)
  t370 = extract<55:48>(v4750)
  t371 = extract<47:40>(v4750)
  t372 = extract<39:32>(v4750)
  t373 = extract<31:24>(v4750)
  t374 = extract<23:16>(v4750)
  t375 = extract<15:8>(v4750)
  t376 = extract<63:56>(v5078)
  t377 = extract<55:48>(v5078)
  t378 = extract<47:40>(v5078)
  t379 = extract<39:32>(v5078)
  t380 = extract<31:24>(v5078)
  t381 = extract<23:16>(v5078)
  t382 = extract<15:8>(v5078)
  t383 = (0x1 & ((v4981 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v5100)
  t385 = (extract<31:0>(v5098) & v5101)
  t386 = extract<63:56>(v5105)
  t387 = extract<55:48>(v5105)
  t388 = extract<47:40>(v5105)
  t389 = extract<39:32>(v5105)
  t390 = extract<31:24>(v5104)
  t391 = extract<23:16>(v5104)
  t392 = extract<15:8>(v5104)
  t393 = (extract<31:0>(v5998) & 0x1)
  t394 = extract<63:56>(v6059)
  t395 = extract<55:48>(v6059)
  t396 = extract<47:40>(v6059)
  t397 = extract<39:32>(v6059)
  t398 = extract<31:24>(v6059)
  t399 = extract<23:16>(v6059)
  t400 = extract<15:8>(v6059)
  t401 = extract<63:56>(v6149)
  t402 = extract<55:48>(v6149)
  t403 = extract<47:40>(v6149)
  t404 = extract<39:32>(v6149)
  t405 = extract<31:24>(v6149)
  t406 = extract<23:16>(v6149)
  t407 = extract<15:8>(v6149)
  t408 = extract<63:56>(v6170)
  t409 = extract<55:48>(v6170)
  t410 = extract<47:40>(v6170)
  t411 = extract<39:32>(v6170)
  t412 = extract<31:24>(v6170)
  t413 = extract<23:16>(v6170)
  t414 = extract<15:8>(v6170)
  t415 = extract<63:56>(v6041)
  t416 = extract<55:48>(v6041)
  t417 = extract<47:40>(v6041)
  t418 = extract<39:32>(v6041)
  t419 = extract<31:24>(v6040)
  t420 = extract<23:16>(v6040)
  t421 = extract<15:8>(v6040)
  t422 = extract<63:56>(v6412)
  t423 = extract<55:48>(v6412)
  t424 = extract<47:40>(v6412)
  t425 = extract<39:32>(v6412)
  t426 = extract<31:24>(v6412)
  t427 = extract<23:16>(v6412)
  t428 = extract<15:8>(v6412)
  t429 = extract<63:56>(v6450)
  t430 = extract<55:48>(v6450)
  t431 = extract<47:40>(v6450)
  t432 = extract<39:32>(v6450)
  t433 = extract<31:24>(v6450)
  t434 = extract<23:16>(v6450)
  t435 = extract<15:8>(v6450)
  t436 = extract<63:56>(v6485)
  t437 = extract<55:48>(v6485)
  t438 = extract<47:40>(v6485)
  t439 = extract<39:32>(v6485)
  t440 = extract<31:24>(v6485)
  t441 = extract<23:16>(v6485)
  t442 = extract<15:8>(v6485)
  t443 = extract<31:0>(v5663)
  t444 = (v6516 & 0x1fffffff)
  t445 = extract<31:0>(v6585)
  t446 = -(v6548)
  t447 = (v6592 + extract<31:0>(v6618))
  t448 = (v6637 & 0x1fffffff)
  t449 = (v6637 - v6595)
  t450 = (v6656 - extract<31:0>(v6635))
  t451 = (0x1fffffff & v6665)
  t452 = -(v6648)
  t453 = (extract<31:0>(v6585) + extract<31:0>(v6618))
  t454 = (v6729 & 0x1fffffff)
  t455 = (v6674 - v6648)
  t456 = (v6595 + extract<31:0>(v6635))
  t457 = -(v6771)
  t458 = (v6780 & 0x1fffffff)
  t459 = ((extract<7:0>(v6703) + (((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))) - ((((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6794 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6703)))
  t460 = zext<?>(v6853)
  t461 = extract<63:56>(v7031)
  t462 = extract<55:48>(v7031)
  t463 = extract<47:40>(v7031)
  t464 = extract<39:32>(v7031)
  t465 = extract<31:24>(v7031)
  t466 = extract<23:16>(v7031)
  t467 = extract<15:8>(v7031)
  t468 = extract<63:56>(v6365)
  t469 = extract<55:48>(v6365)
  t470 = extract<47:40>(v6365)
  t471 = extract<39:32>(v6365)
  t472 = extract<31:24>(v6365)
  t473 = extract<23:16>(v6365)
  t474 = extract<15:8>(v6365)
  t475 = extract<63:56>(v7055)
  t476 = extract<55:48>(v7055)
  t477 = extract<47:40>(v7055)
  t478 = extract<39:32>(v7055)
  t479 = extract<31:24>(v7055)
  t480 = extract<23:16>(v7055)
  t481 = extract<15:8>(v7055)
  t482 = extract<63:56>(v7068)
  t483 = extract<55:48>(v7068)
  t484 = extract<47:40>(v7068)
  t485 = extract<39:32>(v7068)
  t486 = extract<31:24>(v7068)
  t487 = extract<23:16>(v7068)
  t488 = extract<15:8>(v7068)
  t489 = extract<63:56>(v6893)
  t490 = extract<55:48>(v6893)
  t491 = extract<47:40>(v6893)
  t492 = extract<39:32>(v6893)
  t493 = extract<31:24>(v6893)
  t494 = extract<23:16>(v6893)
  t495 = extract<15:8>(v6893)
  t496 = extract<63:56>(v6982)
  t497 = extract<55:48>(v6982)
  t498 = extract<47:40>(v6982)
  t499 = extract<39:32>(v6982)
  t500 = extract<31:24>(v6982)
  t501 = extract<23:16>(v6982)
  t502 = extract<15:8>(v6982)
  t503 = (((v7027 == 0) ? 0x1 : 0x0) & 0x76)
  t504 = zext<?>(v7132)
  t505 = extract<63:56>(v7156)
  t506 = extract<55:48>(v7156)
  t507 = extract<47:40>(v7156)
  t508 = extract<39:32>(v7156)
  t509 = extract<31:24>(v7156)
  t510 = extract<23:16>(v7156)
  t511 = extract<15:8>(v7156)
  t512 = extract<63:56>(v7286)
  t513 = extract<55:48>(v7286)
  t514 = extract<47:40>(v7286)
  t515 = extract<39:32>(v7286)
  t516 = extract<31:24>(v7286)
  t517 = extract<23:16>(v7286)
  t518 = extract<15:8>(v7286)
  t519 = extract<63:56>(v7383)
  t520 = extract<55:48>(v7383)
  t521 = extract<47:40>(v7383)
  t522 = extract<39:32>(v7383)
  t523 = extract<31:24>(v7383)
  t524 = extract<23:16>(v7383)
  t525 = extract<15:8>(v7383)
  t526 = extract<7:0>(v7659)
  t527 = (0x2 * extract<7:0>(v7659))
  t528 = (0x3 * extract<7:0>(v7659))
  t529 = (0x4 * extract<7:0>(v7659))
  t530 = (0x5 * extract<7:0>(v7659))
  t531 = (0x6 * extract<7:0>(v7659))
  t532 = (0x7 * extract<7:0>(v7659))
  t533 = (0x8 * extract<7:0>(v7659))
  t534 = (0x9 * extract<7:0>(v7659))
  t535 = (0xa * extract<7:0>(v7659))
  t536 = (0xb * extract<7:0>(v7659))
  t537 = (0xc * extract<7:0>(v7659))
  t538 = (0xd * extract<7:0>(v7659))
  t539 = (0xe * extract<7:0>(v7659))
  t540 = (0xf * extract<7:0>(v7659))
  t541 = (0x10 * extract<7:0>(v7659))
  t542 = (0x11 * extract<7:0>(v7659))
  t543 = (0x12 * extract<7:0>(v7659))
  t544 = (0x13 * extract<7:0>(v7659))
  t545 = (0x14 * extract<7:0>(v7659))
  t546 = (0x15 * extract<7:0>(v7659))
  t547 = (0x16 * extract<7:0>(v7659))
  t548 = (0x17 * extract<7:0>(v7659))
  t549 = (0x18 * extract<7:0>(v7659))
  t550 = (0x19 * extract<7:0>(v7659))
  t551 = (0x1a * extract<7:0>(v7659))
  t552 = (0x1b * extract<7:0>(v7659))
  t553 = (0x1c * extract<7:0>(v7659))
  t554 = (0x1d * extract<7:0>(v7659))
  t555 = (0x1e * extract<7:0>(v7659))
  t556 = (0x1f * extract<7:0>(v7659))
  t557 = (0x20 * extract<7:0>(v7659))
  t558 = (0x21 * extract<7:0>(v7659))
  t559 = (0x22 * extract<7:0>(v7659))
  t560 = (0x23 * extract<7:0>(v7659))
  t561 = (0x24 * extract<7:0>(v7659))
  t562 = (0x25 * extract<7:0>(v7659))
  t563 = (0x26 * extract<7:0>(v7659))
  t564 = (0x27 * extract<7:0>(v7659))
  t565 = (0x28 * extract<7:0>(v7659))
  t566 = (0x29 * extract<7:0>(v7659))
  t567 = (0x2a * extract<7:0>(v7659))
  t568 = (0x2b * extract<7:0>(v7659))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b4d2b9: mov rax, qword ptr [r12]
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

    // 0x1414696cc: imul rdi, rdx
    rdi = v3467;

    // 0x1414696f7: mov rcx, rax
    rcx = v3443;

    // 0x1414696fd: imul rcx, rdx
    rcx = v3544;

    // 0x141469705: imul rdi, rdx
    rdi = v3534;

    // 0x141469709: xor r10, qword ptr [r12 + 0xf8]
    r10 = t3;

    // 0x141469750: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14146976b: imul r9, rdi
    r9 = v3678;

    // 0x141469793: imul rdx, r14
    rdx = v3717;

    // 0x1414697bd: mov r8, rbx
    r8 = v3356;

    // 0x1414697c4: imul rdi, rbx
    rdi = v3767;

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

    // 0x1414698db: imul rcx, r8
    rcx = v4130;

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

    // 0x141469ad9: mov rsi, rax
    rsi = v4684;

    // 0x141469aed: mov r10, rcx
    r10 = v4605;

    // 0x141469af0: mov r8, rcx
    r8 = v4605;

    // 0x141469af3: xor r8, rdx
    r8 = t4;

    // 0x141469af6: imul r8, rdx
    r8 = t5;

    // 0x141469afa: mov rcx, r8
    rcx = v4717;

    // 0x141469afd: shr rcx, 0x3c
    rcx = t6;

    // 0x141469b01: mov rax, r8
    rax = v4717;

    // 0x141469b04: shr rax, 0x20
    rax = t7;

    // 0x141469b08: shr rax, cl
    rax = t8;

    // 0x141469b15: mov r15, r10
    r15 = v4706;

    // 0x141469b18: mov r13, r10
    r13 = v4706;

    // 0x141469b1b: xor r15, r11
    r15 = t9;

    // 0x141469b1e: imul r15, r11
    r15 = t10;

    // 0x141469b22: mov rcx, r15
    rcx = v4759;

    // 0x141469b25: shr rcx, 0x3c
    rcx = t11;

    // 0x141469b29: mov r10, r15
    r10 = v4759;

    // 0x141469b2c: shr r10, 0x20
    r10 = t12;

    // 0x141469b30: shr r10, cl
    r10 = t13;

    // 0x141469b33: xor rax, r8
    rax = t14;

    // 0x141469b36: imul rax, rdx
    rax = t15;

    // 0x141469b3a: xor r10, r15
    r10 = t16;

    // 0x141469b3d: imul r10, r11
    r10 = t17;

    // 0x141469b41: xor rax, r10
    rax = t18;

    // 0x141469b4e: xor rcx, rax
    rcx = t19;

    // 0x141469b51: mov r15, rcx
    r15 = v4819;

    // 0x141469b65: mov rdx, r13
    rdx = v4750;

    // 0x141469b68: xor rdx, rax
    rdx = t20;

    // 0x141469b6b: imul rdx, rax
    rdx = t21;

    // 0x141469b6f: mov rcx, rdx
    rcx = v4850;

    // 0x141469b72: shr rcx, 0x3c
    rcx = t22;

    // 0x141469b76: mov r8, rdx
    r8 = v4850;

    // 0x141469b79: shr r8, 0x20
    r8 = t23;

    // 0x141469b7d: shr r8, cl
    r8 = t24;

    // 0x141469b80: xor r8, rdx
    r8 = t25;

    // 0x141469b83: imul r8, rax
    r8 = t26;

    // 0x141469b87: xor r8, r10
    r8 = t27;

    // 0x141469b94: xor rcx, r8
    rcx = t28;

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
    rax = t29;

    // 0x141469bd9: sete al
    rax = t30;

    // 0x141469be6: mov r8, r13
    r8 = v4750;

    // 0x141469bf0: xor r8, rdx
    r8 = t31;

    // 0x141469bf3: imul r8, rdx
    r8 = t32;

    // 0x141469bf7: mov rcx, r8
    rcx = v5007;

    // 0x141469bfa: shr rcx, 0x3c
    rcx = t33;

    // 0x141469bfe: mov r15, r8
    r15 = v5007;

    // 0x141469c01: shr r15, 0x20
    r15 = t34;

    // 0x141469c05: shr r15, cl
    r15 = t35;

    // 0x141469c16: xor r15, r8
    r15 = t36;

    // 0x141469c19: imul r15, rdx
    r15 = t37;

    // 0x141469c1d: mov rcx, rsi
    rcx = v4940;

    // 0x141469c20: and cl, al
    rcx = t38;

    // 0x141469c22: xor r15, r10
    r15 = t39;

    // 0x141469c2f: xor rax, r15
    rax = t40;

    // 0x141469c3e: sete dl
    rdx = t41;

    // 0x141469c41: movzx eax, cl
    rax = t42;

    // 0x141469c44: and edx, eax
    rdx = t43;

    // 0x141469c46: mov rsi, rdx
    rsi = v5105;

    // 0x141469c57: mov rdx, r13
    rdx = v4750;

    // 0x141469c5a: xor rdx, rax
    rdx = t44;

    // 0x141469c5d: imul rdx, rax
    rdx = t45;

    // 0x141469c61: mov rcx, rdx
    rcx = v5136;

    // 0x141469c64: shr rcx, 0x3c
    rcx = t46;

    // 0x141469c68: mov r8, rdx
    r8 = v5136;

    // 0x141469c6b: shr r8, 0x20
    r8 = t47;

    // 0x141469c6f: shr r8, cl
    r8 = t48;

    // 0x141469c72: xor r8, rdx
    r8 = t49;

    // 0x141469c75: imul r8, rax
    r8 = t50;

    // 0x141469c79: xor r8, r10
    r8 = t51;

    // 0x141469c7c: add r11, rbx
    r11 = v4970;

    // 0x141469c7f: sub r8, r11
    r8 = t52;

    // 0x141469c8c: add r14, r8
    r14 = t53;

    // 0x141469c8f: imul r14, rsi
    r14 = t54;

    // 0x141469c93: add r14, r11
    r14 = t55;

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
    r12 = t56;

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
    rax = t57;

    // 0x141469dfc: sub rax, r12
    rax = t58;

    // 0x141469e09: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4566;

    // 0x141469e10: mov r8, r15
    r8 = v5663;

    // 0x141469e13: xor r8, rdx
    r8 = t59;

    // 0x141469e16: imul r8, rdx
    r8 = t60;

    // 0x141469e1a: mov rcx, r8
    rcx = v5674;

    // 0x141469e1d: shr rcx, 0x3c
    rcx = t61;

    // 0x141469e21: mov r10, r8
    r10 = v5674;

    // 0x141469e24: shr r10, 0x20
    r10 = t62;

    // 0x141469e28: shr r10, cl
    r10 = t63;

    // 0x141469e35: add rbx, rax
    rbx = t64;

    // 0x141469e38: xor r10, r8
    r10 = t65;

    // 0x141469e3b: imul r10, rdx
    r10 = t66;

    // 0x141469e49: mov r8, r15
    r8 = v5663;

    // 0x141469e4c: xor r8, rdx
    r8 = t67;

    // 0x141469e4f: imul r8, rdx
    r8 = t68;

    // 0x141469e53: mov rcx, r8
    rcx = v5735;

    // 0x141469e56: shr rcx, 0x3c
    rcx = t69;

    // 0x141469e5a: mov rax, r8
    rax = v5735;

    // 0x141469e5d: shr rax, 0x20
    rax = t70;

    // 0x141469e61: shr rax, cl
    rax = t71;

    // 0x141469e64: xor rax, r8
    rax = t72;

    // 0x141469e67: imul rax, rdx
    rax = t73;

    // 0x141469e6b: xor rax, r10
    rax = t74;

    // 0x141469e78: mov r8, r15
    r8 = v5663;

    // 0x141469e7b: xor r8, rdx
    r8 = t75;

    // 0x141469e7e: imul r8, rdx
    r8 = t76;

    // 0x141469e82: mov rcx, r8
    rcx = v5793;

    // 0x141469e85: shr rcx, 0x3c
    rcx = t77;

    // 0x141469e89: mov r9, r8
    r9 = v5793;

    // 0x141469e8c: shr r9, 0x20
    r9 = t78;

    // 0x141469e90: shr r9, cl
    r9 = t79;

    // 0x141469e9d: xor rcx, rax
    rcx = t80;

    // 0x141469ea0: xor r9, r8
    r9 = t81;

    // 0x141469ea3: imul r9, rdx
    r9 = t82;

    // 0x141469ea7: xor r9, r10
    r9 = t83;

    // 0x141469eb4: xor rdx, r9
    rdx = t84;

    // 0x141469eb7: or rdx, rcx
    rdx = t85;

    // 0x141469ec4: mov r8, r15
    r8 = v5663;

    // 0x141469ec7: xor r8, rax
    r8 = t86;

    // 0x141469eca: imul r8, rax
    r8 = t87;

    // 0x141469ece: mov rcx, r8
    rcx = v5876;

    // 0x141469ed1: shr rcx, 0x3c
    rcx = t88;

    // 0x141469ed5: mov r9, r8
    r9 = v5876;

    // 0x141469ed8: shr r9, 0x20
    r9 = t89;

    // 0x141469edc: shr r9, cl
    r9 = t90;

    // 0x141469edf: xor r9, r8
    r9 = t91;

    // 0x141469ee2: imul r9, rax
    r9 = t92;

    // 0x141469ee6: xor r9, r10
    r9 = t93;

    // 0x141469ef3: xor rcx, r9
    rcx = t94;

    // 0x141469efa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3356;

    // 0x141469f04: lea rsi, [r12 + rbx]
    rsi = v5444;

    // 0x141469f08: add rsi, r14
    rsi = t95;

    // 0x141469f15: sub r9, rsi
    r9 = t96;

    // 0x141469f20: imul r9, rax
    r9 = v5959;

    // 0x141469f26: or rcx, rdx
    rcx = t97;

    // 0x141469f29: sete dil
    rdi = t98;

    // 0x141469f37: mov rax, r15
    rax = v5663;

    // 0x141469f3a: xor rax, rdx
    rax = t99;

    // 0x141469f3d: imul rax, rdx
    rax = t100;

    // 0x141469f41: mov rcx, rax
    rcx = v6011;

    // 0x141469f44: shr rcx, 0x3c
    rcx = t101;

    // 0x141469f48: mov r8, rax
    r8 = v6011;

    // 0x141469f4b: shr r8, 0x20
    r8 = t102;

    // 0x141469f4f: shr r8, cl
    r8 = t103;

    // 0x141469f52: and edi, r11d
    rdi = t104;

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
    r8 = v6085;

    // 0x141469f6c: sub r8, r9
    r8 = t110;

    // 0x141469f79: add rdx, r8
    rdx = t111;

    // 0x141469f7c: add rsi, qword ptr [rbp - 0x70]
    rsi = t112;

    // 0x141469f80: add rsi, r9
    rsi = t113;

    // 0x141469f83: imul rdx, rdi
    rdx = t114;

    // 0x141469f91: add rsi, rax
    rsi = t115;

    // 0x141469f94: add rsi, rdx
    rsi = t116;

    // 0x141469f9e: mov rax, qword ptr [rbp - 0x10]
    rax = v5105;

    // 0x141469fa2: or rax, qword ptr [rbp - 0xa8]
    rax = t117;

    // 0x141469fad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3571;

    // 0x141469fb1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4527;

    // 0x141469fb8: sub rsi, rdx
    rsi = t118;

    // 0x141469fbb: imul rax, rsi
    rax = t119;

    // 0x141469fc7: mov r10, qword ptr [rbp - 0x88]
    r10 = v5223;

    // 0x141469fce: mov r14, r10
    r14 = v6219;

    // 0x141469fd7: mov rcx, rdx
    rcx = v6188;

    // 0x141469fda: add rcx, rax
    rcx = t120;

    // 0x141469fdd: sub r14, rcx
    r14 = t121;

    // 0x141469fe0: imul r14, qword ptr [rbp - 0x20]
    r14 = v6242;

    // 0x141469fe5: add rax, r14
    rax = t122;

    // 0x141469fe8: sub rsi, rax
    rsi = t123;

    // 0x141469feb: mov rax, qword ptr [rbp - 0x68]
    rax = v4592;

    // 0x141469fef: sub rax, rcx
    rax = t124;

    // 0x141469ff2: sub rax, r14
    rax = t125;

    // 0x141469ff5: add r14, rcx
    r14 = t126;

    // 0x141469ff8: mov rcx, rsi
    rcx = v6262;

    // 0x141469ffb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5596;

    // 0x14146a003: sub rax, rcx
    rax = v6280;

    // 0x14146a006: sub rsi, rcx
    rsi = v6262;

    // 0x14146a009: add r14, rcx
    r14 = v6288;

    // 0x14146a00c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5967;

    // 0x14146a010: imul rax, r8
    rax = v6304;

    // 0x14146a014: sub rsi, rax
    rsi = t127;

    // 0x14146a017: add r14, rax
    r14 = t128;

    // 0x14146a01e: imul rsi, rdi
    rsi = t129;

    // 0x14146a022: add r14, rsi
    r14 = t130;

    // 0x14146a032: or r9, qword ptr [rbp - 0x40]
    r9 = v3396;

    // 0x14146a036: mov rax, qword ptr [rbp - 0x48]
    rax = v4540;

    // 0x14146a03a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4750;

    // 0x14146a041: sub rax, rcx
    rax = t131;

    // 0x14146a044: or rdi, r8
    rdi = t132;

    // 0x14146a04b: mov r13, rdi
    r13 = v6412;

    // 0x14146a04e: or r13, r9
    r13 = v6430;

    // 0x14146a051: or r13, rdx
    r13 = v6432;

    // 0x14146a054: imul rax, r13
    rax = t133;

    // 0x14146a058: add rax, rcx
    rax = t134;

    // 0x14146a05f: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x14146a063: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4637;

    // 0x14146a06a: sub rax, rcx
    rax = v6469;

    // 0x14146a06d: imul rax, r13
    rax = t135;

    // 0x14146a071: add rax, rcx
    rax = v6481;

    // 0x14146a078: mov rsi, r10
    rsi = v6219;

    // 0x14146a07d: or eax, r15d
    rax = t136;

    // 0x14146a080: add r10d, r15d
    r10 = t137;

    // 0x14146a083: mov r12, r15
    r12 = v5663;

    // 0x14146a086: mov edi, r10d
    rdi = t137;

    // 0x14146a095: and edi, ecx
    rdi = t138;

    // 0x14146a09a: mov r11, rsi
    r11 = v6504;

    // 0x14146a0ad: mov rcx, r12
    rcx = v6525;

    // 0x14146a0b0: shr rcx, 0x1d
    rcx = t139;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    rbx = t140;

    // 0x14146a0b8: or r11d, ecx
    r11 = t141;

    // 0x14146a0bf: seta dl
    rdx = t142;

    // 0x14146a0c7: seta al
    rax = t143;

    // 0x14146a0ca: add ebx, edx
    rbx = t144;

    // 0x14146a0cc: mov edi, ebx
    rdi = t144;

    // 0x14146a0ce: and edi, r8d
    rdi = t145;

    // 0x14146a0d1: sub ebx, r11d
    rbx = t146;

    // 0x14146a0d4: sub ebx, eax
    rbx = t147;

    // 0x14146a0d6: and r8d, ebx
    r8 = t148;

    // 0x14146a0d9: shl rbx, 0x1d
    rbx = t149;

    // 0x14146a0dd: or r10, rbx
    r10 = v6682;

    // 0x14146a0e4: shr r12, 0x3a
    r12 = t150;

    // 0x14146a0ea: or bl, r12b
    rbx = t151;

    // 0x14146a0f0: seta r15b
    r15 = t152;

    // 0x14146a0f4: add ecx, edx
    rcx = t153;

    // 0x14146a0fc: sete cl
    rcx = t154;

    // 0x14146a0ff: and dl, cl
    rdx = t155;

    // 0x14146a101: or dl, r15b
    rdx = t156;

    // 0x14146a107: seta cl
    rcx = t157;

    // 0x14146a10a: add r11d, eax
    r11 = t158;

    // 0x14146a10d: neg r11d
    r11 = t159;

    // 0x14146a117: sete dil
    rdi = t160;

    // 0x14146a11b: add sil, r12b
    rsi = t151;

    // 0x14146a11e: add sil, dl
    rsi = t161;

    // 0x14146a121: and al, dil
    rax = t162;

    // 0x14146a124: or al, cl
    rax = t163;

    // 0x14146a126: add al, bl
    rax = t164;

    // 0x14146a128: sub sil, al
    rsi = t165;

    // 0x14146a135: and r10, rax
    r10 = t166;

    // 0x14146a138: movzx eax, sil
    rax = t167;

    // 0x14146a13c: shl rax, 0x3a
    rax = t168;

    // 0x14146a140: or r10, rax
    r10 = t169;

    // 0x14146a143: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4579;

    // 0x14146a14a: sub r8, r10
    r8 = t170;

    // 0x14146a14d: imul r8, r13
    r8 = t171;

    // 0x14146a151: add r8, r10
    r8 = t172;

    // 0x14146a154: mov r11, r8
    r11 = v6885;

    // 0x14146a157: mov r8, qword ptr [rbp - 0x58]
    r8 = v5596;

    // 0x14146a15b: or r9, r8
    r9 = v6895;

    // 0x14146a15e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2807;

    // 0x14146a162: mov rax, qword ptr [rbp - 0x28]
    rax = v3319;

    // 0x14146a16d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4084;

    // 0x14146a177: add rax, r9
    rax = v6906;

    // 0x14146a17a: sub rdx, r9
    rdx = v6922;

    // 0x14146a17d: sub rcx, r9
    rcx = v6908;

    // 0x14146a180: mov r12, qword ptr [rbp - 0x18]
    r12 = v5967;

    // 0x14146a184: imul rdx, r12
    rdx = v6938;

    // 0x14146a18e: mov r13, qword ptr [rbp - 0x80]
    r13 = v6041;

    // 0x14146a192: imul rcx, r13
    rcx = t173;

    // 0x14146a196: add rcx, rax
    rcx = t174;

    // 0x14146a199: mov rax, qword ptr [rbp - 0xd0]
    rax = v5078;

    // 0x14146a1a0: or rax, qword ptr [rbp - 0xd8]
    rax = t175;

    // 0x14146a1a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4592;

    // 0x14146a1ab: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4620;

    // 0x14146a1b2: sub rsi, rdi
    rsi = t176;

    // 0x14146a1b8: mov r9, qword ptr [rbp - 0x38]
    r9 = v6373;

    // 0x14146a1bf: or rax, qword ptr [rbp - 0xe0]
    rax = t177;

    // 0x14146a1c6: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x14146a1cd: mov r15, qword ptr [rbp - 0x90]
    r15 = v6149;

    // 0x14146a1db: mov rax, qword ptr [rbp - 0x48]
    rax = v6450;

    // 0x14146a1e3: mov rax, qword ptr [rbp - 0x50]
    rax = v6485;

    // 0x14146a1f9: setne al
    rax = t178;

    // 0x14146a1fc: or al, dl
    rax = t178;

    // 0x14146a1fe: and al, r9b
    rax = t179;

    // 0x14146a201: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6412;

    // 0x14146a205: mov rcx, rbx
    rcx = v7119;

    // 0x14146a208: mov r11, qword ptr [rbp - 0x20]
    r11 = v5431;

    // 0x14146a20c: or rcx, r11
    rcx = t180;

    // 0x14146a20f: movzx eax, al
    rax = t181;

    // 0x14146a212: or rcx, rax
    rcx = t182;

    // 0x14146a215: or rcx, r8
    rcx = v7136;

    // 0x14146a218: mov r14, r8
    r14 = v6895;

    // 0x14146a21b: imul rcx, rsi
    rcx = t183;

    // 0x14146a21f: add rcx, rdi
    rcx = t184;

    // 0x14146a229: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4553;

    // 0x14146a230: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4607;

    // 0x14146a237: sub rdi, rsi
    rdi = t185;

    // 0x14146a244: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4684;

    // 0x14146a259: add rax, rdx
    rax = v7195;

    // 0x14146a25c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6170;

    // 0x14146a260: imul rax, rcx
    rax = t186;

    // 0x14146a264: imul rcx, rdi
    rcx = t187;

    // 0x14146a268: mov r8, qword ptr [rbp - 0x118]
    r8 = v4667;

    // 0x14146a26f: sub r8, rsi
    r8 = t188;

    // 0x14146a272: add rsi, rcx
    rsi = t189;

    // 0x14146a275: sub r8, rcx
    r8 = t190;

    // 0x14146a278: sub rdi, rcx
    rdi = t191;

    // 0x14146a27b: mov rcx, rdi
    rcx = v7241;

    // 0x14146a27e: imul r8, r11
    r8 = v7233;

    // 0x14146a282: add rsi, r8
    rsi = t192;

    // 0x14146a285: sub rcx, r8
    rcx = t193;

    // 0x14146a288: mov rdi, r14
    rdi = v7150;

    // 0x14146a28b: mov r8, rbx
    r8 = v7119;

    // 0x14146a28e: or r8, r14
    r8 = v7273;

    // 0x14146a291: imul rcx, r8
    rcx = t194;

    // 0x14146a295: add rcx, rsi
    rcx = t195;

    // 0x14146a29f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4402;

    // 0x14146a2a6: mov r14, qword ptr [rbp - 0x30]
    r14 = v6059;

    // 0x14146a2aa: sub r14, rcx
    r14 = t196;

    // 0x14146a2ad: mov r8, qword ptr [rbp - 0x70]
    r8 = v4514;

    // 0x14146a2c5: mov rbx, rdi
    rbx = v7271;

    // 0x14146a2c8: sub r14, rsi
    r14 = v7309;

    // 0x14146a2d5: add rdi, r14
    rdi = t197;

    // 0x14146a2d8: add rsi, rcx
    rsi = v7319;

    // 0x14146a2e8: imul rdi, r13
    rdi = t198;

    // 0x14146a2ec: add rcx, rdi
    rcx = t199;

    // 0x14146a31f: sub rdx, rax
    rdx = t200;

    // 0x14146a32c: add rsi, rdx
    rsi = t201;

    // 0x14146a32f: imul rsi, r11
    rsi = v7447;

    // 0x14146a333: sub rdx, rsi
    rdx = t202;

    // 0x14146a340: add rdi, rdx
    rdi = t203;

    // 0x14146a343: add rdi, 0x4011
    rdi = t204;

    // 0x14146a34e: sub rdx, rdi
    rdx = v7459;

    // 0x14146a35b: add r8, rdx
    r8 = t205;

    // 0x14146a35e: imul r8, r12
    r8 = v7499;

    // 0x14146a362: sub rdx, r8
    rdx = t206;

    // 0x14146a36f: add r9, rdx
    r9 = t207;

    // 0x14146a372: imul r9, r13
    r9 = t208;

    // 0x14146a376: add rcx, qword ptr [rbp - 0x78]
    rcx = v3441;

    // 0x14146a37a: add rcx, rax
    rcx = t209;

    // 0x14146a37d: add rcx, rsi
    rcx = t210;

    // 0x14146a380: add rcx, rdi
    rcx = v7549;

    // 0x14146a383: add rcx, r8
    rcx = t211;

    // 0x14146a386: add rcx, r9
    rcx = t212;

    // 0x14146a393: add rax, rcx
    rax = t213;

    // 0x14146a396: add rax, r15
    rax = t214;

    // 0x14146a399: mov r12, r10
    r12 = v7029;

    // 0x14146a3a3: pop rbp
    rbp = v2057;

    // 0x1403a209c: mov rsp, r12
    rsp = v7599;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6365;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7055;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7068;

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
    r9 = v6893;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6982;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7156;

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
    rdx = v7286;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a20ac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x140485daa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b4d2ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b4d2d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b4d2ed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1414694d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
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
    *(bytes<0>*)<sym> = 0xd3204b8bc0fa712;

    // 0x141469652: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f6e4e1369b03ffa;

    // 0x141469667: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f6e4e1369b03ff9;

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
    *(uint8_t*)0x7fff001fedff = t299;
    *(uint8_t*)0x7fff001fedfe = t300;
    *(uint8_t*)0x7fff001fedfd = t301;
    *(uint8_t*)0x7fff001fedfc = t302;
    *(uint8_t*)0x7fff001fedfb = t303;
    *(uint8_t*)0x7fff001fedfa = t304;
    *(uint8_t*)0x7fff001fedf9 = t305;
    *(uint64_t*)0x7fff001fedf8 = v3571;

    // 0x141469732: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x86e1d737870b2a31;

    // 0x141469735: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141469745: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x86e1d737870b2a32;

    // 0x14146974c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3645;

    // 0x14146978f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3377;

    // 0x1414697c0: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x1414697d5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xd7;
    *(uint8_t*)0x7fff001fed9e = 0x7c;
    *(uint8_t*)0x7fff001fed9d = 0x11;
    *(uint8_t*)0x7fff001fed9c = 0x45;
    *(uint8_t*)0x7fff001fed9b = 0xbb;
    *(uint8_t*)0x7fff001fed9a = 0x64;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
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
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v4527;

    // 0x141469a31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t313;
    *(uint8_t*)0x7fff001fedee = t314;
    *(uint8_t*)0x7fff001feded = t315;
    *(uint8_t*)0x7fff001fedec = t316;
    *(uint8_t*)0x7fff001fedeb = t317;
    *(uint8_t*)0x7fff001fedea = t318;
    *(uint8_t*)0x7fff001fede9 = t319;
    *(uint64_t*)0x7fff001fede8 = v4540;

    // 0x141469a3a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t320;
    *(uint8_t*)0x7fff001fed26 = t321;
    *(uint8_t*)0x7fff001fed25 = t322;
    *(uint8_t*)0x7fff001fed24 = t323;
    *(uint8_t*)0x7fff001fed23 = t324;
    *(uint8_t*)0x7fff001fed22 = t325;
    *(uint8_t*)0x7fff001fed21 = t326;
    *(uint64_t*)0x7fff001fed20 = v4553;

    // 0x141469a49: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t327;
    *(uint8_t*)0x7fff001fed96 = t328;
    *(uint8_t*)0x7fff001fed95 = t329;
    *(uint8_t*)0x7fff001fed94 = t330;
    *(uint8_t*)0x7fff001fed93 = t331;
    *(uint8_t*)0x7fff001fed92 = t332;
    *(uint8_t*)0x7fff001fed91 = t333;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x141469a58: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t334;
    *(uint8_t*)0x7fff001fed4e = t335;
    *(uint8_t*)0x7fff001fed4d = t336;
    *(uint8_t*)0x7fff001fed4c = t337;
    *(uint8_t*)0x7fff001fed4b = t338;
    *(uint8_t*)0x7fff001fed4a = t339;
    *(uint8_t*)0x7fff001fed49 = t340;
    *(uint64_t*)0x7fff001fed48 = v4579;

    // 0x141469a67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v4592;

    // 0x141469a7b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t348;
    *(uint8_t*)0x7fff001fed2e = t349;
    *(uint8_t*)0x7fff001fed2d = t350;
    *(uint8_t*)0x7fff001fed2c = t351;
    *(uint8_t*)0x7fff001fed2b = t352;
    *(uint8_t*)0x7fff001fed2a = t353;
    *(uint8_t*)0x7fff001fed29 = t354;
    *(uint64_t*)0x7fff001fed28 = v4607;

    // 0x141469a8a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xeb;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0xf5;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x25;
    *(uint8_t*)0x7fff001fed39 = 0x79;
    *(uint64_t*)0x7fff001fed38 = v4620;

    // 0x141469a9d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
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
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v4819;

    // 0x141469b97: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t362;
    *(uint8_t*)0x7fff001fed5e = t363;
    *(uint8_t*)0x7fff001fed5d = t364;
    *(uint8_t*)0x7fff001fed5c = t365;
    *(uint8_t*)0x7fff001fed5b = t366;
    *(uint8_t*)0x7fff001fed5a = t367;
    *(uint8_t*)0x7fff001fed59 = t368;
    *(uint64_t*)0x7fff001fed58 = v4899;

    // 0x141469bad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x76;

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
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v4750;

    // 0x141469c12: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4152;

    // 0x141469c32: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t376;
    *(uint8_t*)0x7fff001fed66 = t377;
    *(uint8_t*)0x7fff001fed65 = t378;
    *(uint8_t*)0x7fff001fed64 = t379;
    *(uint8_t*)0x7fff001fed63 = t380;
    *(uint8_t*)0x7fff001fed62 = t381;
    *(uint8_t*)0x7fff001fed61 = t382;
    *(uint64_t*)0x7fff001fed60 = v5078;

    // 0x141469c41: movzx eax, cl
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x141469c44: and edx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x141469c49: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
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

    // 0x141469f52: and edi, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x141469f5f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v6059;

    // 0x141469f97: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v6149;

    // 0x141469fa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v6170;

    // 0x14146a01a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t415;
    *(uint8_t*)0x7fff001fedb6 = t416;
    *(uint8_t*)0x7fff001fedb5 = t417;
    *(uint8_t*)0x7fff001fedb4 = t418;
    *(uint8_t*)0x7fff001fedb3 = t419;
    *(uint8_t*)0x7fff001fedb2 = t420;
    *(uint8_t*)0x7fff001fedb1 = t421;
    *(uint64_t*)0x7fff001fedb0 = v6041;

    // 0x14146a02a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6373;

    // 0x14146a047: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v6412;

    // 0x14146a05b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t429;
    *(uint8_t*)0x7fff001fedee = t430;
    *(uint8_t*)0x7fff001feded = t431;
    *(uint8_t*)0x7fff001fedec = t432;
    *(uint8_t*)0x7fff001fedeb = t433;
    *(uint8_t*)0x7fff001fedea = t434;
    *(uint8_t*)0x7fff001fede9 = t435;
    *(uint64_t*)0x7fff001fede8 = v6450;

    // 0x14146a074: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v6485;

    // 0x14146a07d: or eax, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x14146a080: add r10d, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x14146a095: and edi, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    *(bytes<0>*)<sym> = t445;

    // 0x14146a0b8: or r11d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x14146a0bd: cmp eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14146a0c4: cmp r10d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14146a0ca: add ebx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x14146a0ce: and edi, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x14146a0d1: sub ebx, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x14146a0d4: sub ebx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14146a0d6: and r8d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x14146a0ed: cmp r15d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x14146a0f4: add ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x14146a0f6: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t454;

    // 0x14146a104: cmp r8d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x14146a10a: add r11d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x14146a10d: neg r11d
    *(bytes<0>*)<sym> = t457;

    // 0x14146a110: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t458;

    // 0x14146a138: movzx eax, sil
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x14146a1d4: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t461;
    *(uint8_t*)0x7fff001fee46 = t462;
    *(uint8_t*)0x7fff001fee45 = t463;
    *(uint8_t*)0x7fff001fee44 = t464;
    *(uint8_t*)0x7fff001fee43 = t465;
    *(uint8_t*)0x7fff001fee42 = t466;
    *(uint8_t*)0x7fff001fee41 = t467;
    *(uint64_t*)0x7fff001fee40 = v7031;

    // 0x14146a1d7: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v6365;

    // 0x14146a1df: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t475;
    *(uint8_t*)0x7fff001fee76 = t476;
    *(uint8_t*)0x7fff001fee75 = t477;
    *(uint8_t*)0x7fff001fee74 = t478;
    *(uint8_t*)0x7fff001fee73 = t479;
    *(uint8_t*)0x7fff001fee72 = t480;
    *(uint8_t*)0x7fff001fee71 = t481;
    *(uint64_t*)0x7fff001fee70 = v7055;

    // 0x14146a1e7: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t482;
    *(uint8_t*)0x7fff001fee8e = t483;
    *(uint8_t*)0x7fff001fee8d = t484;
    *(uint8_t*)0x7fff001fee8c = t485;
    *(uint8_t*)0x7fff001fee8b = t486;
    *(uint8_t*)0x7fff001fee8a = t487;
    *(uint8_t*)0x7fff001fee89 = t488;
    *(uint64_t*)0x7fff001fee88 = v7068;

    // 0x14146a1eb: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t489;
    *(uint8_t*)0x7fff001fef2e = t490;
    *(uint8_t*)0x7fff001fef2d = t491;
    *(uint8_t*)0x7fff001fef2c = t492;
    *(uint8_t*)0x7fff001fef2b = t493;
    *(uint8_t*)0x7fff001fef2a = t494;
    *(uint8_t*)0x7fff001fef29 = t495;
    *(uint64_t*)0x7fff001fef28 = v6893;

    // 0x14146a1f2: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v6982;

    // 0x14146a20f: movzx eax, al
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x14146a222: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t505;
    *(uint8_t*)0x7fff001fef46 = t506;
    *(uint8_t*)0x7fff001fef45 = t507;
    *(uint8_t*)0x7fff001fef44 = t508;
    *(uint8_t*)0x7fff001fef43 = t509;
    *(uint8_t*)0x7fff001fef42 = t510;
    *(uint8_t*)0x7fff001fef41 = t511;
    *(uint64_t*)0x7fff001fef40 = v7156;

    // 0x14146a298: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v7286;

    // 0x14146a2ef: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v7383;

    // 0x14146a30a: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x8e;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0xec;
    *(uint8_t*)0x7fff001fefe4 = 0xd5;
    *(uint8_t*)0x7fff001fefe3 = 0x85;
    *(uint8_t*)0x7fff001fefe2 = 0x25;
    *(uint8_t*)0x7fff001fefe1 = 0x16;
    *(uint64_t*)0x7fff001fefe0 = v7412;

    // 0x1403a209f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1403a20a4;

    // 0x1403a20ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1403a20b0;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
```
