# Devirtualized pseudocode — chain driver_1403a0f95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0f95` |
| seed | `0x5785d8c19bf1beb7` |
| insns_emulated | `3565` |
| expected_insns | `1163` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25810` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 5951 |
| stmts after lifting | 2560 |
| constant-only writes before fold | 1494 |
| constant-only writes after fold  | 1494 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 770 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25812
```

## CSE common sub-expressions

```
    t1 = (v2970 - v2792)
    t2 = (v2983 + v2910)
    t3 = zext<?>(v3144)
    t4 = zext<?>(v3784)
    t5 = concat(extract<63:8>(v3785), (extract<7:0>(v3782) >> 0x3))
    t6 = concat(extract<63:8>(v3785), ((extract<7:0>(v3782) >> 0x3) ^ 0xd6))
    t7 = concat(extract<63:8>(v3785), ~(((extract<7:0>(v3782) >> 0x3) ^ 0xd6)))
    t8 = concat(0x0, (0x1 & ~(((extract<7:0>(v3782) >> 0x3) ^ 0xd6))))
    t9 = concat(0x0, ((0x1 & ~(((extract<7:0>(v3782) >> 0x3) ^ 0xd6))) ^ 0xd6))
   t10 = concat(0x0, (((0x1 & ~(((extract<7:0>(v3782) >> 0x3) ^ 0xd6))) ^ 0xd6) ^ 0x1))
   t11 = zext<?>(v4286)
   t12 = zext<?>(v4300)
   t13 = (v4301 * v3559)
   t14 = (v4332 + v4308)
   t15 = (v5362 ^ v5358)
   t16 = (v5364 * v5358)
   t17 = (v5375 >> 0x3c)
   t18 = (v5384 >> 0x20)
   t19 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t20 = (v5393 ^ v5371)
   t21 = (v5418 * v5358)
   t22 = (v5431 ^ v5429)
   t23 = (v5433 * v5429)
   t24 = (v5444 >> 0x3c)
   t25 = (v5453 >> 0x20)
   t26 = (v5455 >> (zext<64>(extract<7:0>(v5446)) & 0x3f))
   t27 = (v5462 ^ v5440)
   t28 = (v5469 * v5429)
   t29 = (v5476 ^ v5425)
   t30 = (v5489 ^ v5487)
   t31 = (v5491 * v5487)
   t32 = (v5502 >> 0x3c)
   t33 = (v5511 >> 0x20)
   t34 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
   t35 = (v5527 ^ v5480)
   t36 = (v5520 ^ v5498)
   t37 = (v5536 * v5487)
   t38 = (v5543 ^ v5425)
   t39 = (v5554 ^ v5547)
   t40 = (v5556 | v5529)
   t41 = (v5572 ^ v5570)
   t42 = (v5574 * v5570)
   t43 = (v5585 >> 0x3c)
   t44 = (v5594 >> 0x20)
   t45 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t46 = (v5603 ^ v5581)
   t47 = (v5610 * v5570)
   t48 = (v5617 ^ v5425)
   t49 = (v5628 ^ v5621)
   t50 = (v5630 | v5563)
   t51 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t52 = (v5712 ^ v5710)
   t53 = (v5714 * v5710)
   t54 = (v5725 >> 0x3c)
   t55 = (v5734 >> 0x20)
   t56 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
   t57 = (v5743 ^ v5721)
   t58 = (v5750 * v5710)
   t59 = (v5757 ^ v5425)
   t60 = (v5652 + v5761)
   t61 = (v5789 + v5781)
   t62 = (v5803 ^ v5799)
   t63 = (v5805 * v5799)
   t64 = (v5816 >> 0x3c)
   t65 = (v5825 >> 0x20)
   t66 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t67 = (v5834 ^ v5812)
   t68 = (v5850 ^ v5848)
   t69 = (v5852 * v5848)
   t70 = (v5863 >> 0x3c)
   t71 = (v5872 >> 0x20)
   t72 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
   t73 = (v5841 * v5799)
   t74 = (v5881 ^ v5859)
   t75 = (v5892 * v5848)
   t76 = (v5888 ^ v5899)
   t77 = (v5912 ^ v5910)
   t78 = (v5914 * v5910)
   t79 = (v5925 >> 0x3c)
   t80 = (v5934 >> 0x20)
   t81 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
   t82 = (v5950 ^ v5903)
   t83 = (v5943 ^ v5921)
   t84 = (v5959 * v5910)
   t85 = (v5966 ^ v5899)
   t86 = (v5977 ^ v5970)
   t87 = (v5979 | v5952)
   t88 = (v5801 ^ v5993)
   t89 = (v5995 * v5993)
   t90 = (v6006 >> 0x3c)
   t91 = (v6015 >> 0x20)
   t92 = (v6017 >> (zext<64>(extract<7:0>(v6008)) & 0x3f))
   t93 = (v6024 ^ v6002)
   t94 = (v6031 * v5993)
   t95 = (v6038 ^ v5899)
   t96 = (v6049 ^ v6042)
   t97 = (v6051 | v5986)
   t98 = concat(extract<63:8>(v6123), ((v6128 == 0) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v6123), 0x0)
  t100 = concat(extract<63:8>(v6230), 0x0)
  t101 = zext<?>(v6573)
  t102 = (v6632 * v6582)
  t103 = (v6582 * v6650)
  t104 = (v6634 - v6646)
  t105 = (v6656 + v6664)
  t106 = (v6664 * v6650)
  t107 = (v6646 + v6652)
  t108 = (v6672 + v6656)
  t109 = (v6746 ^ v6754)
  t110 = (v6656 + v6756)
  t111 = (v6966 + v2983)
  t112 = zext<?>(v7005)
  t113 = zext<?>(v7013)
  t114 = zext<?>(v7024)
  t115 = zext<?>(v7035)
  t116 = zext<?>(v7038)
  t117 = zext<?>(v7046)
  t118 = zext<?>(v7054)
  t119 = (v7062 >> 0x1e)
  t120 = zext<?>(v7073)
  t121 = zext<?>(v7076)
  t122 = zext<?>(v7093)
  t123 = zext<?>(v7096)
  t124 = concat(0x0, (((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v7138)
  t127 = zext<?>(v7149)
  t128 = zext<?>(v7158)
  t129 = (v7159 << 0x1e)
  t130 = (v7055 | v7169)
  t131 = zext<?>(v7185)
  t132 = zext<?>(v7193)
  t133 = (v7210 >> 0x3c)
  t134 = concat(0x0, extract<7:0>(v7212))
  t135 = concat(extract<63:8>(v7077), (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7255)
  t137 = zext<?>(v7264)
  t138 = concat(extract<63:8>(v7265), ((v7280 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7280 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, (((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7280 == 1) ? 0x1 : 0x0)) | (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v7265), (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7325)
  t143 = zext<?>(v7334)
  t144 = zext<?>(v7343)
  t145 = zext<?>(v7354)
  t146 = concat(extract<63:8>(v7355), ((v7368 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (extract<7:0>(v7212) + (((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7280 == 1) ? 0x1 : 0x0)) | (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))))
  t148 = concat(0x0, ((((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7212)))
  t151 = concat(0x0, ((extract<7:0>(v7212) + (((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7280 == 1) ? 0x1 : 0x0)) | (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))) - ((((((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7212))))
  t152 = (v7420 & v7176)
  t153 = zext<?>(v7430)
  t154 = (v7431 << 0x3c)
  t155 = (v7422 | v7433)
  t156 = zext<?>(v7532)
  t157 = zext<?>(v7546)
  t158 = zext<?>(v7555)
  t159 = zext<?>(v7606)
  t160 = (v7760 - v7440)
  t161 = zext<?>(v7786)
  t162 = zext<?>(v7970)
  t163 = zext<?>(v7978)
  t164 = zext<?>(v7985)
  t165 = zext<?>(v7994)
  t166 = (v8003 - v7995)
  t167 = (v8036 - v7440)
  t168 = (v8050 - v7440)
  t169 = (v8212 * v8214)
  t170 = (v8220 + v8216)
  t171 = zext<?>(v8280)
  t172 = zext<?>(v8288)
  t173 = zext<?>(v8301)
  t174 = (v8310 * v8312)
  t175 = (v8314 + v8234)
  t176 = (v8216 - v8234)
  t177 = (v8312 * v8302)
  t178 = (v8334 + v8326)
  t179 = (v8326 + v8302)
  t180 = (v8487 + v5761)
  t181 = (v8804 << 0x30)
  t182 = (v8859 | v8698)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2970)
  t268 = extract<55:48>(v2970)
  t269 = extract<47:40>(v2970)
  t270 = extract<39:32>(v2970)
  t271 = extract<31:24>(v2970)
  t272 = extract<23:16>(v2970)
  t273 = extract<15:8>(v2970)
  t274 = extract<63:56>(v2983)
  t275 = extract<55:48>(v2983)
  t276 = extract<47:40>(v2983)
  t277 = extract<39:32>(v2983)
  t278 = extract<31:24>(v2983)
  t279 = extract<23:16>(v2983)
  t280 = extract<15:8>(v2983)
  t281 = extract<63:56>(v3064)
  t282 = extract<55:48>(v3064)
  t283 = extract<47:40>(v3064)
  t284 = extract<39:32>(v3064)
  t285 = extract<31:24>(v3064)
  t286 = extract<23:16>(v3064)
  t287 = extract<15:8>(v3064)
  t288 = extract<63:56>(v3077)
  t289 = extract<55:48>(v3077)
  t290 = extract<47:40>(v3077)
  t291 = extract<39:32>(v3077)
  t292 = extract<31:24>(v3077)
  t293 = extract<23:16>(v3077)
  t294 = extract<15:8>(v3077)
  t295 = extract<63:56>(v3090)
  t296 = extract<55:48>(v3090)
  t297 = extract<47:40>(v3090)
  t298 = extract<39:32>(v3090)
  t299 = extract<31:24>(v3090)
  t300 = extract<23:16>(v3090)
  t301 = extract<15:8>(v3090)
  t302 = extract<63:56>(v3105)
  t303 = extract<55:48>(v3105)
  t304 = extract<47:40>(v3105)
  t305 = extract<39:32>(v3105)
  t306 = extract<31:24>(v3105)
  t307 = extract<23:16>(v3105)
  t308 = extract<15:8>(v3105)
  t309 = extract<63:56>(v3131)
  t310 = extract<55:48>(v3131)
  t311 = extract<47:40>(v3131)
  t312 = extract<39:32>(v3131)
  t313 = extract<31:24>(v3131)
  t314 = extract<23:16>(v3131)
  t315 = extract<15:8>(v3131)
  t316 = extract<31:0>(v2057)
  t317 = extract<63:56>(v3145)
  t318 = extract<55:48>(v3145)
  t319 = extract<47:40>(v3145)
  t320 = extract<39:32>(v3145)
  t321 = extract<63:56>(v3158)
  t322 = extract<55:48>(v3158)
  t323 = extract<47:40>(v3158)
  t324 = extract<39:32>(v3158)
  t325 = extract<31:24>(v3158)
  t326 = extract<23:16>(v3158)
  t327 = extract<15:8>(v3158)
  t328 = extract<63:56>(v3171)
  t329 = extract<55:48>(v3171)
  t330 = extract<47:40>(v3171)
  t331 = extract<39:32>(v3171)
  t332 = extract<31:24>(v3171)
  t333 = extract<23:16>(v3171)
  t334 = extract<15:8>(v3171)
  t335 = extract<63:56>(v3184)
  t336 = extract<55:48>(v3184)
  t337 = extract<47:40>(v3184)
  t338 = extract<39:32>(v3184)
  t339 = extract<31:24>(v3184)
  t340 = extract<23:16>(v3184)
  t341 = extract<15:8>(v3184)
  t342 = extract<31:0>(v3782)
  t343 = (((0x1 & ~(((extract<7:0>(v3782) >> 0x3) ^ 0xd6))) ^ 0xd6) ^ 0x1)
  t344 = zext<?>(v4285)
  t345 = extract<63:56>(v4287)
  t346 = extract<55:48>(v4287)
  t347 = extract<47:40>(v4287)
  t348 = extract<39:32>(v4287)
  t349 = extract<31:24>(v4286)
  t350 = extract<23:16>(v4286)
  t351 = extract<15:8>(v4286)
  t352 = (v4286 & 0x1)
  t353 = extract<63:56>(v5761)
  t354 = extract<55:48>(v5761)
  t355 = extract<47:40>(v5761)
  t356 = extract<39:32>(v5761)
  t357 = extract<31:24>(v5761)
  t358 = extract<23:16>(v5761)
  t359 = extract<15:8>(v5761)
  t360 = extract<31:0>(v3171)
  t361 = extract<63:56>(v6574)
  t362 = extract<55:48>(v6574)
  t363 = extract<47:40>(v6574)
  t364 = extract<39:32>(v6574)
  t365 = extract<63:56>(v6756)
  t366 = extract<55:48>(v6756)
  t367 = extract<47:40>(v6756)
  t368 = extract<39:32>(v6756)
  t369 = extract<31:24>(v6756)
  t370 = extract<23:16>(v6756)
  t371 = extract<15:8>(v6756)
  t372 = extract<31:0>(v7003)
  t373 = extract<31:0>(v6754)
  t374 = (v7013 - v7005)
  t375 = (v7035 & 0x3fffffff)
  t376 = (v7013 & 0x3fffffff)
  t377 = (v7024 & 0x3fffffff)
  t378 = extract<31:0>(v7066)
  t379 = (v7073 & 0x3fffffff)
  t380 = (v7038 - v7046)
  t381 = (v7054 - v7046)
  t382 = (v7093 + extract<31:0>(v7119))
  t383 = (v7138 - v7096)
  t384 = (v7149 - extract<31:0>(v7136))
  t385 = (v7138 & 0x3fffffff)
  t386 = (v7158 & 0x3fffffff)
  t387 = (v7076 - v7185)
  t388 = (0x23cef261 + extract<31:0>(v7119))
  t389 = (v7255 & 0x3fffffff)
  t390 = (v7264 - 0x23cef261)
  t391 = (v7193 - v7185)
  t392 = (0xdc310d9f + v7096)
  t393 = (v7325 + extract<31:0>(v7136))
  t394 = -(v7334)
  t395 = (v7343 & 0x3fffffff)
  t396 = (v7354 - 0x23cef261)
  t397 = ((extract<7:0>(v7212) + (((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7280 == 1) ? 0x1 : 0x0)) | (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))) - ((((((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7300) & ~(v7304)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7212)))
  t398 = zext<?>(v7429)
  t399 = extract<31:0>((v7530 + v7523))
  t400 = extract<63:56>(v7533)
  t401 = extract<55:48>(v7533)
  t402 = extract<47:40>(v7533)
  t403 = extract<39:32>(v7533)
  t404 = extract<31:24>((v7530 + v7523))
  t405 = extract<23:16>((v7530 + v7523))
  t406 = extract<15:8>((v7530 + v7523))
  t407 = (0x21d91731 + v3144)
  t408 = (v7546 + 0xde26e8d1)
  t409 = (v3144 - v7555)
  t410 = (extract<31:0>(v7784) >> 0x1f)
  t411 = extract<63:56>(v6835)
  t412 = extract<55:48>(v6835)
  t413 = extract<47:40>(v6835)
  t414 = extract<39:32>(v6835)
  t415 = extract<31:24>(v6835)
  t416 = extract<23:16>(v6835)
  t417 = extract<15:8>(v6835)
  t418 = extract<63:56>(v7776)
  t419 = extract<55:48>(v7776)
  t420 = extract<47:40>(v7776)
  t421 = extract<39:32>(v7776)
  t422 = extract<31:24>(v7776)
  t423 = extract<23:16>(v7776)
  t424 = extract<15:8>(v7776)
  t425 = (0x1 | v7786)
  t426 = (v7970 * v7606)
  t427 = (v7532 + v7978)
  t428 = (v7985 + 0xde26e8d1)
  t429 = extract<63:56>(v8017)
  t430 = extract<55:48>(v8017)
  t431 = extract<47:40>(v8017)
  t432 = extract<39:32>(v8017)
  t433 = extract<31:24>(v7994)
  t434 = extract<23:16>(v7994)
  t435 = extract<15:8>(v7994)
  t436 = extract<63:56>(v8080)
  t437 = extract<55:48>(v8080)
  t438 = extract<47:40>(v8080)
  t439 = extract<39:32>(v8080)
  t440 = extract<31:24>(v8080)
  t441 = extract<23:16>(v8080)
  t442 = extract<15:8>(v8080)
  t443 = (0xc56a5424 | extract<31:0>(v8278))
  t444 = (extract<31:0>(v8278) - v8280)
  t445 = (v8288 + v8280)
  t446 = extract<63:56>(v8382)
  t447 = extract<55:48>(v8382)
  t448 = extract<47:40>(v8382)
  t449 = extract<39:32>(v8382)
  t450 = extract<31:24>(v8382)
  t451 = extract<23:16>(v8382)
  t452 = extract<15:8>(v8382)
  t453 = extract<63:56>(v8680)
  t454 = extract<55:48>(v8680)
  t455 = extract<47:40>(v8680)
  t456 = extract<39:32>(v8680)
  t457 = extract<31:24>(v8680)
  t458 = extract<23:16>(v8680)
  t459 = extract<15:8>(v8680)
  t460 = extract<63:56>(v8720)
  t461 = extract<55:48>(v8720)
  t462 = extract<47:40>(v8720)
  t463 = extract<39:32>(v8720)
  t464 = extract<31:24>(v8720)
  t465 = extract<23:16>(v8720)
  t466 = extract<15:8>(v8720)
  t467 = extract<63:56>(v8718)
  t468 = extract<55:48>(v8718)
  t469 = extract<47:40>(v8718)
  t470 = extract<39:32>(v8718)
  t471 = extract<31:24>(v8718)
  t472 = extract<23:16>(v8718)
  t473 = extract<15:8>(v8718)
  t474 = extract<7:0>(v8866)
  t475 = (0x2 * extract<7:0>(v8866))
  t476 = (0x3 * extract<7:0>(v8866))
  t477 = (0x4 * extract<7:0>(v8866))
  t478 = (0x5 * extract<7:0>(v8866))
  t479 = (0x6 * extract<7:0>(v8866))
  t480 = (0x7 * extract<7:0>(v8866))
  t481 = (0x8 * extract<7:0>(v8866))
  t482 = (0x9 * extract<7:0>(v8866))
  t483 = (0xa * extract<7:0>(v8866))
  t484 = (0xb * extract<7:0>(v8866))
  t485 = (0xc * extract<7:0>(v8866))
  t486 = (0xd * extract<7:0>(v8866))
  t487 = (0xe * extract<7:0>(v8866))
  t488 = (0xf * extract<7:0>(v8866))
  t489 = (0x10 * extract<7:0>(v8866))
  t490 = (0x11 * extract<7:0>(v8866))
  t491 = (0x12 * extract<7:0>(v8866))
  t492 = (0x13 * extract<7:0>(v8866))
  t493 = (0x14 * extract<7:0>(v8866))
  t494 = (0x15 * extract<7:0>(v8866))
  t495 = (0x16 * extract<7:0>(v8866))
  t496 = (0x17 * extract<7:0>(v8866))
  t497 = (0x18 * extract<7:0>(v8866))
  t498 = (0x19 * extract<7:0>(v8866))
  t499 = (0x1a * extract<7:0>(v8866))
  t500 = (0x1b * extract<7:0>(v8866))
  t501 = (0x1c * extract<7:0>(v8866))
  t502 = (0x1d * extract<7:0>(v8866))
  t503 = (0x1e * extract<7:0>(v8866))
  t504 = (0x1f * extract<7:0>(v8866))
  t505 = (0x20 * extract<7:0>(v8866))
  t506 = (0x21 * extract<7:0>(v8866))
  t507 = (0x22 * extract<7:0>(v8866))
  t508 = (0x23 * extract<7:0>(v8866))
  t509 = (0x24 * extract<7:0>(v8866))
  t510 = (0x25 * extract<7:0>(v8866))
  t511 = (0x26 * extract<7:0>(v8866))
  t512 = (0x27 * extract<7:0>(v8866))
  t513 = (0x28 * extract<7:0>(v8866))
  t514 = (0x29 * extract<7:0>(v8866))
  t515 = (0x2a * extract<7:0>(v8866))
  t516 = (0x2b * extract<7:0>(v8866))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020cc7b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423a5816: mov rbp, rsp
    rbp = v2770;

    // 0x1423a5820: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1423a5828: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1423a5888: mov r8, rcx
    r8 = v2886;

    // 0x1423a589f: mov r9, rdi
    r9 = v2900;

    // 0x1423a58d0: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1423a58df: sub rsi, r15
    rsi = t1;

    // 0x1423a58e9: add rsi, r9
    rsi = t2;

    // 0x1423a58ec: sub rsi, rdx
    rsi = v3002;

    // 0x1423a5907: add rdx, r9
    rdx = v3024;

    // 0x1423a590a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1423a5915: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1423a591e: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1423a5927: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1423a5930: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1423a5938: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1423a5947: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1423a5953: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1423a5962: mov r9d, dword ptr [r12 + 0x120]
    r9 = t3;

    // 0x1423a5971: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x1423a5980: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1423a598f: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1423a59bc: mov r10, r9
    r10 = v3210;

    // 0x1423a59ea: mov r9, rdi
    r9 = v3103;

    // 0x1423a59f0: mov rdx, rcx
    rdx = v3271;

    // 0x1423a5a11: add rbx, rdi
    rbx = v3303;

    // 0x1423a5a3c: add r14, rdx
    r14 = v3372;

    // 0x1423a5a4c: mov rcx, r8
    rcx = v2890;

    // 0x1423a5a6d: add rdi, rdx
    rdi = v3432;

    // 0x1423a5ac6: mov rcx, r15
    rcx = v2792;

    // 0x1423a5aea: mov r15, rsi
    r15 = v3197;

    // 0x1423a5aed: xor r15, rdx
    r15 = v3578;

    // 0x1423a5af4: mov rcx, r15
    rcx = v3589;

    // 0x1423a5afb: mov rax, r15
    rax = v3589;

    // 0x1423a5b02: shr rax, cl
    rax = v3604;

    // 0x1423a5b16: mov r13, rsi
    r13 = v3197;

    // 0x1423a5b19: xor r13, r12
    r13 = v3629;

    // 0x1423a5b20: mov rcx, r13
    rcx = v3640;

    // 0x1423a5b27: mov r10, r13
    r10 = v3640;

    // 0x1423a5b59: mov rdx, rsi
    rdx = v3197;

    // 0x1423a5b63: xor rdx, rax
    rdx = v3707;

    // 0x1423a5b6a: mov rcx, rdx
    rcx = v3729;

    // 0x1423a5b71: mov r15, rdx
    r15 = v3729;

    // 0x1423a5b8b: mov rax, qword ptr [rbp - 0x90]
    rax = v3131;

    // 0x1423a5b92: mov ebx, eax
    rbx = t4;

    // 0x1423a5b94: shr bl, 3
    rbx = t5;

    // 0x1423a5b97: xor bl, cl
    rbx = t6;

    // 0x1423a5bbf: mov r15, rsi
    r15 = v3197;

    // 0x1423a5bc2: xor r15, rax
    r15 = v3834;

    // 0x1423a5bc9: mov rcx, r15
    rcx = v3845;

    // 0x1423a5bd0: mov r12, r15
    r12 = v3845;

    // 0x1423a5bf3: or rax, r13
    rax = v3700;

    // 0x1423a5c0e: mov r15, rdx
    r15 = v3924;

    // 0x1423a5c11: xor r15, r10
    r15 = v3926;

    // 0x1423a5c18: mov rcx, r15
    rcx = v3937;

    // 0x1423a5c1f: mov rax, r15
    rax = v3937;

    // 0x1423a5c3a: mov r12, rdx
    r12 = v3924;

    // 0x1423a5c3d: xor r12, r15
    r12 = v3977;

    // 0x1423a5c44: mov rcx, r12
    rcx = v3988;

    // 0x1423a5c4b: mov r10, r12
    r10 = v3988;

    // 0x1423a5c76: mov r13, rdx
    r13 = v3924;

    // 0x1423a5c79: xor r13, rax
    r13 = v4044;

    // 0x1423a5c80: mov rcx, r13
    rcx = v4055;

    // 0x1423a5c87: mov r15, r13
    r15 = v4055;

    // 0x1423a5cc4: xor rdx, r15
    rdx = v4141;

    // 0x1423a5ccb: mov rcx, rdx
    rcx = v4150;

    // 0x1423a5cd2: mov r13, rdx
    r13 = v4150;

    // 0x1423a5cf5: or rcx, r12
    rcx = v4037;

    // 0x1423a5cf8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3241;

    // 0x1423a5cff: mov r10, qword ptr [rbp - 0x80]
    r10 = v3470;

    // 0x1423a5d03: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3501;

    // 0x1423a5d1b: not bl
    rbx = t7;

    // 0x1423a5d1d: and cl, bl
    rcx = t8;

    // 0x1423a5d1f: xor cl, byte ptr [rbp - 0x18]
    rcx = t9;

    // 0x1423a5d22: xor cl, 1
    rcx = t10;

    // 0x1423a5d25: movzx eax, cl
    rax = t11;

    // 0x1423a5d2c: and eax, 1
    rax = t12;

    // 0x1423a5d2f: imul rax, qword ptr [rbp - 0x48]
    rax = t13;

    // 0x1423a5d3e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x1423a5d48: sub r9, r8
    r9 = v4324;

    // 0x1423a5d4b: add r9, rax
    r9 = t14;

    // 0x1423a5d4e: mov rdi, r9
    rdi = v4340;

    // 0x1423a5d51: mov rax, r10
    rax = v4222;

    // 0x1423a5d57: add rax, r8
    rax = v4352;

    // 0x1423a5d78: mov r15, r11
    r15 = v2794;

    // 0x1423a5d9f: mov r10, rcx
    r10 = v4427;

    // 0x1423a5dac: mov rsi, qword ptr [rbp - 8]
    rsi = v3118;

    // 0x1423a5db0: mov r9, rsi
    r9 = v4439;

    // 0x1423a5db3: xor r9, r8
    r9 = v4437;

    // 0x1423a5dba: mov rcx, r9
    rcx = v4450;

    // 0x1423a5dc1: mov rax, r9
    rax = v4450;

    // 0x1423a5dcb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2957;

    // 0x1423a5dd3: add r10, rdx
    r10 = v4435;

    // 0x1423a5dee: mov r8, rsi
    r8 = v4439;

    // 0x1423a5df1: xor r8, rdx
    r8 = v4515;

    // 0x1423a5df8: mov rcx, r8
    rcx = v4526;

    // 0x1423a5dff: mov r10, r8
    r10 = v4526;

    // 0x1423a5e1d: mov r11, rsi
    r11 = v4439;

    // 0x1423a5e20: xor r11, r9
    r11 = v4573;

    // 0x1423a5e27: mov rcx, r11
    rcx = v4584;

    // 0x1423a5e2e: mov rdx, r11
    rdx = v4584;

    // 0x1423a5e59: mov r10, rsi
    r10 = v4439;

    // 0x1423a5e5c: xor r10, r9
    r10 = v4641;

    // 0x1423a5e63: mov rcx, r10
    rcx = v4652;

    // 0x1423a5e6a: mov r11, r10
    r11 = v4652;

    // 0x1423a5eb5: mov r10, rsi
    r10 = v4439;

    // 0x1423a5eb8: xor r10, r9
    r10 = v4748;

    // 0x1423a5ebf: mov rcx, r10
    rcx = v4759;

    // 0x1423a5ec6: mov r11, r10
    r11 = v4759;

    // 0x1423a5ef1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3322;

    // 0x1423a5f1c: mov r11, rax
    r11 = v4848;

    // 0x1423a5f29: mov rdi, r10
    rdi = v4835;

    // 0x1423a5f2c: xor rdi, rsi
    rdi = v4854;

    // 0x1423a5f33: mov rcx, rdi
    rcx = v4865;

    // 0x1423a5f3a: mov rdx, rdi
    rdx = v4865;

    // 0x1423a5f4e: mov r9, r10
    r9 = v4835;

    // 0x1423a5f51: xor r9, r8
    r9 = v4894;

    // 0x1423a5f58: mov rcx, r9
    rcx = v4905;

    // 0x1423a5f5f: mov rax, r9
    rax = v4905;

    // 0x1423a5f87: mov r8, rcx
    r8 = v4965;

    // 0x1423a5f9b: mov rsi, r10
    rsi = v4835;

    // 0x1423a5f9e: xor rsi, rdx
    rsi = v4985;

    // 0x1423a5fa5: mov rcx, rsi
    rcx = v4996;

    // 0x1423a5fac: mov rdi, rsi
    rdi = v4996;

    // 0x1423a5fcd: mov rdi, rcx
    rdi = v5045;

    // 0x1423a5fda: mov r12, r15
    r12 = v4397;

    // 0x1423a5ff3: mov rcx, r11
    rcx = v4852;

    // 0x1423a5ff9: mov r9, rcx
    r9 = v5115;

    // 0x1423a600d: sub rdx, r11
    rdx = v5136;

    // 0x1423a6010: imul rdx, rsi
    rdx = v5138;

    // 0x1423a6014: mov rcx, r8
    rcx = v4972;

    // 0x1423a6027: mov rdi, r10
    rdi = v4835;

    // 0x1423a6031: xor rdi, rsi
    rdi = v5161;

    // 0x1423a6038: mov rcx, rdi
    rcx = v5183;

    // 0x1423a603f: mov r8, rdi
    r8 = v5183;

    // 0x1423a606f: mov r11, rcx
    r11 = v5264;

    // 0x1423a607c: mov r8, r10
    r8 = v4835;

    // 0x1423a607f: xor r8, rsi
    r8 = v5268;

    // 0x1423a6086: mov rcx, r8
    rcx = v5279;

    // 0x1423a608d: mov rdi, r8
    rdi = v5279;

    // 0x1423a609e: mov r15, r11
    r15 = v5310;

    // 0x1423a60af: mov rsi, r9
    rsi = v5123;

    // 0x1423a60bf: mov r14, qword ptr [rbp - 0x70]
    r14 = v3077;

    // 0x1423a60c3: mov r10, r14
    r10 = v5360;

    // 0x1423a60c6: xor r10, r9
    r10 = t15;

    // 0x1423a60c9: imul r10, r9
    r10 = t16;

    // 0x1423a60cd: mov rcx, r10
    rcx = v5371;

    // 0x1423a60d0: shr rcx, 0x3c
    rcx = t17;

    // 0x1423a60d4: mov rax, r10
    rax = v5371;

    // 0x1423a60d7: shr rax, 0x20
    rax = t18;

    // 0x1423a60db: shr rax, cl
    rax = t19;

    // 0x1423a60ee: xor rax, r10
    rax = t20;

    // 0x1423a60f1: imul rax, r9
    rax = t21;

    // 0x1423a60ff: mov r10, r14
    r10 = v5360;

    // 0x1423a6102: xor r10, r9
    r10 = t22;

    // 0x1423a6105: imul r10, r9
    r10 = t23;

    // 0x1423a6109: mov rcx, r10
    rcx = v5440;

    // 0x1423a610c: shr rcx, 0x3c
    rcx = t24;

    // 0x1423a6110: mov rdi, r10
    rdi = v5440;

    // 0x1423a6113: shr rdi, 0x20
    rdi = t25;

    // 0x1423a6117: shr rdi, cl
    rdi = t26;

    // 0x1423a611a: xor rdi, r10
    rdi = t27;

    // 0x1423a611d: imul rdi, r9
    rdi = t28;

    // 0x1423a6121: xor rdi, rax
    rdi = t29;

    // 0x1423a612e: mov r10, r14
    r10 = v5360;

    // 0x1423a6131: xor r10, r9
    r10 = t30;

    // 0x1423a6134: imul r10, r9
    r10 = t31;

    // 0x1423a6138: mov rcx, r10
    rcx = v5498;

    // 0x1423a613b: shr rcx, 0x3c
    rcx = t32;

    // 0x1423a613f: mov r11, r10
    r11 = v5498;

    // 0x1423a6142: shr r11, 0x20
    r11 = t33;

    // 0x1423a6146: shr r11, cl
    r11 = t34;

    // 0x1423a6153: xor rcx, rdi
    rcx = t35;

    // 0x1423a6156: xor r11, r10
    r11 = t36;

    // 0x1423a6159: imul r11, r9
    r11 = t37;

    // 0x1423a615d: xor r11, rax
    r11 = t38;

    // 0x1423a616a: xor r9, r11
    r9 = t39;

    // 0x1423a616d: or r9, rcx
    r9 = t40;

    // 0x1423a617a: mov r10, r14
    r10 = v5360;

    // 0x1423a617d: xor r10, rdi
    r10 = t41;

    // 0x1423a6180: imul r10, rdi
    r10 = t42;

    // 0x1423a6184: mov rcx, r10
    rcx = v5581;

    // 0x1423a6187: shr rcx, 0x3c
    rcx = t43;

    // 0x1423a618b: mov r11, r10
    r11 = v5581;

    // 0x1423a618e: shr r11, 0x20
    r11 = t44;

    // 0x1423a6192: shr r11, cl
    r11 = t45;

    // 0x1423a6195: xor r11, r10
    r11 = t46;

    // 0x1423a6198: imul r11, rdi
    r11 = t47;

    // 0x1423a619c: xor r11, rax
    r11 = t48;

    // 0x1423a61a9: xor rcx, r11
    rcx = t49;

    // 0x1423a61b3: mov r13, qword ptr [rbp - 0x78]
    r13 = v2822;

    // 0x1423a61ba: sub rsi, rbx
    rsi = v5350;

    // 0x1423a61d9: or rcx, r9
    rcx = t50;

    // 0x1423a61dc: sete r10b
    r10 = t51;

    // 0x1423a61ed: mov r10, r14
    r10 = v5360;

    // 0x1423a61f0: xor r10, r9
    r10 = t52;

    // 0x1423a61f3: imul r10, r9
    r10 = t53;

    // 0x1423a61f7: mov rcx, r10
    rcx = v5721;

    // 0x1423a61fa: shr rcx, 0x3c
    rcx = t54;

    // 0x1423a61fe: mov rdi, r10
    rdi = v5721;

    // 0x1423a6201: shr rdi, 0x20
    rdi = t55;

    // 0x1423a6205: shr rdi, cl
    rdi = t56;

    // 0x1423a6208: xor rdi, r10
    rdi = t57;

    // 0x1423a620b: imul rdi, r9
    rdi = t58;

    // 0x1423a620f: xor rdi, rax
    rdi = t59;

    // 0x1423a6219: lea rcx, [rsi + rdi]
    rcx = t60;

    // 0x1423a621d: sub rcx, r8
    rcx = v5779;

    // 0x1423a622a: add rax, rcx
    rax = t61;

    // 0x1423a6237: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3090;

    // 0x1423a623b: mov r9, rdi
    r9 = v5801;

    // 0x1423a623e: xor r9, r10
    r9 = t62;

    // 0x1423a6241: imul r9, r10
    r9 = t63;

    // 0x1423a6245: mov rcx, r9
    rcx = v5812;

    // 0x1423a6248: shr rcx, 0x3c
    rcx = t64;

    // 0x1423a624c: mov r11, r9
    r11 = v5812;

    // 0x1423a624f: shr r11, 0x20
    r11 = t65;

    // 0x1423a6253: shr r11, cl
    r11 = t66;

    // 0x1423a6256: xor r11, r9
    r11 = t67;

    // 0x1423a6263: mov r12, rdi
    r12 = v5801;

    // 0x1423a6266: xor r12, r15
    r12 = t68;

    // 0x1423a6269: imul r12, r15
    r12 = t69;

    // 0x1423a626d: mov rcx, r12
    rcx = v5859;

    // 0x1423a6270: shr rcx, 0x3c
    rcx = t70;

    // 0x1423a6274: mov r9, r12
    r9 = v5859;

    // 0x1423a6277: shr r9, 0x20
    r9 = t71;

    // 0x1423a627b: shr r9, cl
    r9 = t72;

    // 0x1423a627e: imul r11, r10
    r11 = t73;

    // 0x1423a6282: xor r9, r12
    r9 = t74;

    // 0x1423a6285: imul r9, r15
    r9 = t75;

    // 0x1423a6289: xor r11, r9
    r11 = t76;

    // 0x1423a6296: mov r15, rdi
    r15 = v5801;

    // 0x1423a6299: xor r15, r10
    r15 = t77;

    // 0x1423a629c: imul r15, r10
    r15 = t78;

    // 0x1423a62a0: mov rcx, r15
    rcx = v5921;

    // 0x1423a62a3: shr rcx, 0x3c
    rcx = t79;

    // 0x1423a62a7: mov r12, r15
    r12 = v5921;

    // 0x1423a62aa: shr r12, 0x20
    r12 = t80;

    // 0x1423a62ae: shr r12, cl
    r12 = t81;

    // 0x1423a62bb: xor rcx, r11
    rcx = t82;

    // 0x1423a62be: xor r12, r15
    r12 = t83;

    // 0x1423a62c1: imul r12, r10
    r12 = t84;

    // 0x1423a62c5: xor r12, r9
    r12 = t85;

    // 0x1423a62d2: xor r10, r12
    r10 = t86;

    // 0x1423a62d5: or r10, rcx
    r10 = t87;

    // 0x1423a62e2: xor rdi, r11
    rdi = t88;

    // 0x1423a62e5: imul rdi, r11
    rdi = t89;

    // 0x1423a62e9: mov rcx, rdi
    rcx = v6002;

    // 0x1423a62ec: shr rcx, 0x3c
    rcx = t90;

    // 0x1423a62f0: mov r15, rdi
    r15 = v6002;

    // 0x1423a62f3: shr r15, 0x20
    r15 = t91;

    // 0x1423a62f7: shr r15, cl
    r15 = t92;

    // 0x1423a62fa: xor r15, rdi
    r15 = t93;

    // 0x1423a62fd: imul r15, r11
    r15 = t94;

    // 0x1423a6301: xor r15, r9
    r15 = t95;

    // 0x1423a630e: xor r9, r15
    r9 = t96;

    // 0x1423a6311: mov r15, r13
    r15 = v5703;

    // 0x1423a631c: mov r13, qword ptr [rbp - 0x58]
    r13 = v4397;

    // 0x1423a6323: mov r11, qword ptr [rbp - 0x10]
    r11 = v2957;

    // 0x1423a632a: sub rsi, r8
    rsi = v5652;

    // 0x1423a632d: sub rsi, rax
    rsi = v6088;

    // 0x1423a6337: mov rcx, rsi
    rcx = v6096;

    // 0x1423a633e: or r9, r10
    r9 = t97;

    // 0x1423a6341: setne r9b
    r9 = t98;

    // 0x1423a6345: and r9b, r11b
    r9 = t99;

    // 0x1423a6348: sub rsi, rcx
    rsi = v6096;

    // 0x1423a6358: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3051;

    // 0x1423a635f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4852;

    // 0x1423a6363: add rsi, rdi
    rsi = v6157;

    // 0x1423a6370: add rdx, rbx
    rdx = v6180;

    // 0x1423a6373: add rdx, r8
    rdx = v6188;

    // 0x1423a6376: add rdx, rax
    rdx = v6196;

    // 0x1423a6379: add rdx, rcx
    rdx = v6204;

    // 0x1423a6389: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4287;

    // 0x1423a638d: and cl, r9b
    rcx = t100;

    // 0x1423a6397: mov r11, rcx
    r11 = v6239;

    // 0x1423a639a: add rax, r10
    rax = v6222;

    // 0x1423a63ae: mov rdx, rax
    rdx = v6266;

    // 0x1423a63b1: xor rdx, rdi
    rdx = v6268;

    // 0x1423a63b8: mov rcx, rdx
    rcx = v6279;

    // 0x1423a63bf: mov rsi, rdx
    rsi = v6279;

    // 0x1423a63d6: mov r9, rax
    r9 = v6266;

    // 0x1423a63d9: xor r9, r8
    r9 = v6315;

    // 0x1423a63e0: mov rcx, r9
    rcx = v6326;

    // 0x1423a63e7: mov rdx, r9
    rdx = v6326;

    // 0x1423a6409: mov r8, rax
    r8 = v6266;

    // 0x1423a640c: xor r8, rdi
    r8 = v6377;

    // 0x1423a6413: mov rcx, r8
    rcx = v6388;

    // 0x1423a641a: mov r9, r8
    r9 = v6388;

    // 0x1423a646a: xor rax, r8
    rax = v6486;

    // 0x1423a6471: mov rcx, rax
    rcx = v6495;

    // 0x1423a6478: mov r9, rax
    r9 = v6495;

    // 0x1423a64a3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3440;

    // 0x1423a64b8: add eax, dword ptr [rbp - 0xd0]
    rax = t101;

    // 0x1423a64be: mov rdx, rax
    rdx = v6574;

    // 0x1423a64ce: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4820;

    // 0x1423a64d5: mov r12, r9
    r12 = v6612;

    // 0x1423a64db: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5310;

    // 0x1423a64df: or rcx, qword ptr [rbp - 0x50]
    rcx = v5089;

    // 0x1423a64ed: imul rax, rdx
    rax = t102;

    // 0x1423a64f1: add r12, rax
    r12 = v6634;

    // 0x1423a64f4: imul r12, rcx
    r12 = v6638;

    // 0x1423a6502: imul rdx, rsi
    rdx = t103;

    // 0x1423a6506: sub rax, r12
    rax = t104;

    // 0x1423a6509: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3064;

    // 0x1423a650d: lea rcx, [rax + rdi]
    rcx = t105;

    // 0x1423a6511: imul rdi, rsi
    rdi = t106;

    // 0x1423a6515: mov rsi, rdi
    rsi = v6668;

    // 0x1423a6518: add r12, rdx
    r12 = t107;

    // 0x1423a651b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5670;

    // 0x1423a651f: or rdx, r15
    rdx = v6058;

    // 0x1423a6526: mov r10, rdx
    r10 = v6684;

    // 0x1423a652d: add rsi, rax
    rsi = t108;

    // 0x1423a6530: sub rsi, rcx
    rsi = v6708;

    // 0x1423a6554: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3158;

    // 0x1423a655b: xor rdi, rdx
    rdi = t109;

    // 0x1423a6562: add rax, rdi
    rax = t110;

    // 0x1423a6565: sub rax, rcx
    rax = v6774;

    // 0x1423a6568: add r12, rcx
    r12 = v6674;

    // 0x1423a656b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6104;

    // 0x1423a6573: sub rax, rsi
    rax = v6782;

    // 0x1423a6576: add r12, rsi
    r12 = v6790;

    // 0x1423a6581: add r12, rax
    r12 = v6812;

    // 0x1423a6584: mov rax, qword ptr [rbp - 0xe0]
    rax = v5246;

    // 0x1423a6592: sub r14, r8
    r14 = v5360;

    // 0x1423a65ae: or r10, rdi
    r10 = v6798;

    // 0x1423a65b4: or r10, rax
    r10 = v6901;

    // 0x1423a65bb: mov rcx, r11
    rcx = v6245;

    // 0x1423a65be: or rcx, r10
    rcx = v6903;

    // 0x1423a65c5: mov rax, r14
    rax = v6852;

    // 0x1423a65cc: add rax, r8
    rax = v6556;

    // 0x1423a65d3: mov rax, qword ptr [rbp - 0x88]
    rax = v3210;

    // 0x1423a65da: add rax, qword ptr [rbp - 0x138]
    rax = t111;

    // 0x1423a65e5: add rax, qword ptr [rbp - 0xb8]
    rax = v3241;

    // 0x1423a65f3: mov r15, r9
    r15 = v6612;

    // 0x1423a65f9: mov rcx, rdx
    rcx = v6754;

    // 0x1423a65fc: or eax, ecx
    rax = t112;

    // 0x1423a65fe: add r9d, edx
    r9 = t113;

    // 0x1423a6601: mov r8d, r9d
    r8 = t113;

    // 0x1423a6604: sub r9d, eax
    r9 = t114;

    // 0x1423a660c: mov eax, ecx
    rax = t115;

    // 0x1423a660e: and eax, edx
    rax = t116;

    // 0x1423a6610: and r8d, edx
    r8 = t117;

    // 0x1423a6613: and r9d, edx
    r9 = t118;

    // 0x1423a6616: mov rsi, rcx
    rsi = v7003;

    // 0x1423a6619: mov r14, rcx
    r14 = v7003;

    // 0x1423a661c: shr rsi, 0x1e
    rsi = t119;

    // 0x1423a6620: mov r11d, esi
    r11 = t120;

    // 0x1423a6623: and r11d, edx
    r11 = t121;

    // 0x1423a6626: mov rbx, r15
    rbx = v6999;

    // 0x1423a662d: lea edi, [rbx + rsi]
    rdi = t122;

    // 0x1423a6630: or esi, ebx
    rsi = t123;

    // 0x1423a6637: seta dl
    rdx = t124;

    // 0x1423a663f: seta cl
    rcx = t125;

    // 0x1423a6642: add edi, edx
    rdi = t126;

    // 0x1423a6644: mov r8d, edi
    r8 = t126;

    // 0x1423a6647: sub edi, esi
    rdi = t127;

    // 0x1423a6649: sub edi, ecx
    rdi = t128;

    // 0x1423a664b: mov r10d, edi
    r10 = t128;

    // 0x1423a664e: shl rdi, 0x1e
    rdi = t129;

    // 0x1423a6652: or r9, rdi
    r9 = t130;

    // 0x1423a665a: and r8d, eax
    r8 = t131;

    // 0x1423a665d: and r10d, eax
    r10 = t132;

    // 0x1423a666a: mov rdi, r14
    rdi = v7064;

    // 0x1423a666d: shr rdi, 0x3c
    rdi = t133;

    // 0x1423a6674: or r14b, dil
    r14 = t134;

    // 0x1423a667a: seta r11b
    r11 = t135;

    // 0x1423a667e: mov rax, qword ptr [rbp - 0x58]
    rax = v4397;

    // 0x1423a6689: add ebx, edx
    rbx = t136;

    // 0x1423a668b: and ebx, r13d
    rbx = t137;

    // 0x1423a6697: sete bl
    rbx = t138;

    // 0x1423a669a: and dl, bl
    rdx = t139;

    // 0x1423a669c: or dl, r11b
    rdx = t140;

    // 0x1423a66a2: seta bl
    rbx = t141;

    // 0x1423a66a5: mov r8, qword ptr [rbp - 0x80]
    r8 = v4360;

    // 0x1423a66a9: mov r10, qword ptr [rbp - 0x118]
    r10 = v4485;

    // 0x1423a66b0: mov r11, qword ptr [rbp - 0x108]
    r11 = v4717;

    // 0x1423a66bb: add eax, esi
    rax = t142;

    // 0x1423a66bd: add eax, ecx
    rax = t143;

    // 0x1423a66bf: neg eax
    rax = t144;

    // 0x1423a66c6: and eax, esi
    rax = t145;

    // 0x1423a66cb: sete al
    rax = t146;

    // 0x1423a66ce: add r15b, dil
    r15 = t134;

    // 0x1423a66d1: add r15b, dl
    r15 = t147;

    // 0x1423a66d4: and cl, al
    rcx = t148;

    // 0x1423a66d6: or cl, bl
    rcx = t149;

    // 0x1423a66d8: add cl, r14b
    rcx = t150;

    // 0x1423a66db: sub r15b, cl
    r15 = t151;

    // 0x1423a66de: mov rsi, r15
    rsi = v7410;

    // 0x1423a66eb: and r15, r9
    r15 = t152;

    // 0x1423a66ee: movzx eax, sil
    rax = t153;

    // 0x1423a66f2: shl rax, 0x3c
    rax = t154;

    // 0x1423a66f6: or r15, rax
    r15 = t155;

    // 0x1423a66f9: mov r10, qword ptr [rbp - 0x158]
    r10 = v2900;

    // 0x1423a6707: add r10, qword ptr [rbp - 8]
    r10 = v7449;

    // 0x1423a670b: mov rax, qword ptr [rbp - 0xd8]
    rax = v6726;

    // 0x1423a671e: sub rax, r10
    rax = v7467;

    // 0x1423a6721: mov rcx, rax
    rcx = v7479;

    // 0x1423a6731: add r10, qword ptr [rbp - 0x160]
    r10 = v3024;

    // 0x1423a6738: mov r13, qword ptr [rbp - 0x28]
    r13 = v6245;

    // 0x1423a6740: add r10, rax
    r10 = v7499;

    // 0x1423a6743: mov rax, qword ptr [rbp - 0x58]
    rax = v4397;

    // 0x1423a674c: mov r11, qword ptr [rbp - 0x168]
    r11 = v3145;

    // 0x1423a6753: lea ecx, [r11 + rax]
    rcx = t156;

    // 0x1423a675b: add eax, r11d
    rax = t157;

    // 0x1423a675e: add eax, 0xde26e8d1
    rax = t158;

    // 0x1423a676d: mov r14, qword ptr [rbp - 0x130]
    r14 = v3197;

    // 0x1423a6774: mov rdi, r14
    rdi = v7566;

    // 0x1423a6777: xor rdi, rsi
    rdi = v7564;

    // 0x1423a677e: mov rcx, rdi
    rcx = v7577;

    // 0x1423a6785: mov rdx, rdi
    rdx = v7577;

    // 0x1423a678f: sub r11d, eax
    r11 = t159;

    // 0x1423a67a3: mov rdi, r14
    rdi = v7566;

    // 0x1423a67a6: xor rdi, rsi
    rdi = v7626;

    // 0x1423a67ad: mov rcx, rdi
    rcx = v7637;

    // 0x1423a67b4: mov rax, rdi
    rax = v7637;

    // 0x1423a67df: mov rdi, r14
    rdi = v7566;

    // 0x1423a67e2: xor rdi, rdx
    rdi = v7693;

    // 0x1423a67e9: mov rcx, rdi
    rcx = v7704;

    // 0x1423a67f0: mov r9, rdi
    r9 = v7704;

    // 0x1423a6811: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3105;

    // 0x1423a6818: sub rbx, r15
    rbx = t160;

    // 0x1423a681b: mov r8, qword ptr [rbp - 0x30]
    r8 = v6923;

    // 0x1423a6823: add rbx, r15
    rbx = v7440;

    // 0x1423a6826: mov r9, qword ptr [rbp - 0x178]
    r9 = v2970;

    // 0x1423a682d: shr r9d, 0x1f
    r9 = t161;

    // 0x1423a6833: or rcx, rsi
    rcx = v7686;

    // 0x1423a6843: mov rdi, r14
    rdi = v7566;

    // 0x1423a6846: xor rdi, rsi
    rdi = v7810;

    // 0x1423a684d: mov rcx, rdi
    rcx = v7821;

    // 0x1423a6850: mov r14, rdi
    r14 = v7821;

    // 0x1423a6877: mov rax, qword ptr [rbp - 0x148]
    rax = v2673;

    // 0x1423a687e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6247;

    // 0x1423a6889: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6947;

    // 0x1423a6891: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6980;

    // 0x1423a68ad: mov r12, rax
    r12 = v7885;

    // 0x1423a68b5: or ecx, r9d
    rcx = t162;

    // 0x1423a68b8: imul ecx, r11d
    rcx = t163;

    // 0x1423a68bc: mov rax, qword ptr [rbp - 8]
    rax = v7533;

    // 0x1423a68c0: add eax, ecx
    rax = t164;

    // 0x1423a68c2: add eax, 0xde26e8d1
    rax = t165;

    // 0x1423a68c7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3131;

    // 0x1423a68ce: sub rcx, rax
    rcx = t166;

    // 0x1423a68d5: add rcx, rax
    rcx = v7995;

    // 0x1423a68e0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3158;

    // 0x1423a68e7: sub rdx, r15
    rdx = t167;

    // 0x1423a68ef: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6756;

    // 0x1423a68f3: sub rcx, r15
    rcx = t168;

    // 0x1423a68f6: sub rcx, rdx
    rcx = v8052;

    // 0x1423a68fd: add rcx, rdx
    rcx = v8046;

    // 0x1423a6900: add rcx, r15
    rcx = v7440;

    // 0x1423a6915: mov r11, qword ptr [rbp - 0x58]
    r11 = v4397;

    // 0x1423a691c: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3051;

    // 0x1423a6926: sub rcx, qword ptr [rbp - 0x48]
    rcx = v8112;

    // 0x1423a6937: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6684;

    // 0x1423a6950: mov r15, qword ptr [rbp - 0x50]
    r15 = v5089;

    // 0x1423a6954: imul r14, r15
    r14 = v8146;

    // 0x1423a6965: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5310;

    // 0x1423a696d: sub r14, r9
    r14 = v8156;

    // 0x1423a6981: or rsi, r15
    rsi = v8154;

    // 0x1423a6984: or rsi, rdi
    rsi = v8198;

    // 0x1423a6991: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6574;

    // 0x1423a6995: imul rdi, rcx
    rdi = t169;

    // 0x1423a6999: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3171;

    // 0x1423a69a0: add r8, rdi
    r8 = t170;

    // 0x1423a69a3: imul r8, rsi
    r8 = v8222;

    // 0x1423a69a7: mov r10, r8
    r10 = v8230;

    // 0x1423a69b6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4128;

    // 0x1423a69d4: mov r8, qword ptr [rbp - 0x90]
    r8 = v3131;

    // 0x1423a69db: or esi, r8d
    rsi = t171;

    // 0x1423a69de: sub r8d, esi
    r8 = t172;

    // 0x1423a69e1: imul ebx, r8d
    rbx = t172;

    // 0x1423a69e5: add ebx, esi
    rbx = t173;

    // 0x1423a69e7: mov rsi, rcx
    rsi = v8214;

    // 0x1423a69f4: imul rsi, r8
    rsi = t174;

    // 0x1423a69f8: add rsi, r10
    rsi = t175;

    // 0x1423a69fb: sub rdi, r10
    rdi = t176;

    // 0x1423a69fe: imul r8, rbx
    r8 = t177;

    // 0x1423a6a02: add r8, rdi
    r8 = t178;

    // 0x1423a6a05: add rdi, rbx
    rdi = t179;

    // 0x1423a6a08: mov r10, qword ptr [rbp - 0x38]
    r10 = v6104;

    // 0x1423a6a10: add rsi, r8
    rsi = v8318;

    // 0x1423a6a13: sub rdi, r8
    rdi = v8346;

    // 0x1423a6a16: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6245;

    // 0x1423a6a1e: add rdi, rsi
    rdi = v8360;

    // 0x1423a6a29: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3184;

    // 0x1423a6a30: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4835;

    // 0x1423a6a37: sub rsi, rdi
    rsi = v8401;

    // 0x1423a6a3f: add rsi, rdi
    rsi = v8403;

    // 0x1423a6a4a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5115;

    // 0x1423a6a51: sub rdi, rax
    rdi = v8436;

    // 0x1423a6a54: add rax, qword ptr [rbp - 0x100]
    rax = v6161;

    // 0x1423a6a6c: add rsi, rdi
    rsi = v8456;

    // 0x1423a6a81: add rax, qword ptr [rbp - 0x110]
    rax = t180;

    // 0x1423a6a8d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3269;

    // 0x1423a6aa4: add rsi, rax
    rsi = v8513;

    // 0x1423a6ab9: imul rax, r15
    rax = v8540;

    // 0x1423a6abd: sub r14, rdx
    r14 = v8176;

    // 0x1423a6ac0: mov rsi, r10
    rsi = v8354;

    // 0x1423a6ac7: sub r14, rsi
    r14 = v8546;

    // 0x1423a6aca: mov rdi, rsi
    rdi = v8556;

    // 0x1423a6ae1: add rax, r9
    rax = v8584;

    // 0x1423a6ae4: add rax, rdx
    rax = v8592;

    // 0x1423a6ae7: add rax, rdi
    rax = v8600;

    // 0x1423a6aea: add rax, rsi
    rax = v8608;

    // 0x1423a6b05: pop rbp
    rbp = v2057;

    // 0x140399edf: mov rsp, r12
    rsp = v7959;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6835;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7911;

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
    rsi = v7924;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7776;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7513;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8017;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v8080;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8382;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8417;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8674;

    // 0x14014ff7b: mov rax, rcx
    rax = v8668;

    // 0x14014ff88: mov r10, rsi
    r10 = v8802;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8810;

    // 0x14014ff96: mov rcx, r10
    rcx = v8810;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8724;

    // 0x14014ffa3: xor rbx, r10
    rbx = v8832;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v8848;

    // 0x14014ffad: shl rax, 0x30
    rax = t181;

    // 0x14014ffb1: or rax, r9
    rax = t182;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v8897;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v8899;

    // 0x140150003: sub r9, rdx
    r9 = v8919;

    // 0x140150006: mov rdx, rax
    rdx = v8866;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x1403a0fac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020cc8c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020cc9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423a5815: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423a5849: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf3643740b632f3fc;

    // 0x1423a584f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x1423a585f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8ef57e3aa17e3c8;

    // 0x1423a5866: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1423a5873: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8ef57e3aa17e3c7;

    // 0x1423a58a2: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v2900;

    // 0x1423a58ba: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xbc7b924014c56e88;

    // 0x1423a58c1: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x42;
    *(uint8_t*)0x7fff001fece6 = 0x36;
    *(uint8_t*)0x7fff001fece5 = 0x25;
    *(uint8_t*)0x7fff001fece4 = 0x5d;
    *(uint8_t*)0x7fff001fece3 = 0xad;
    *(uint8_t*)0x7fff001fece2 = 0x24;
    *(uint8_t*)0x7fff001fece1 = 0x75;
    *(uint64_t*)0x7fff001fece0 = v2944;

    // 0x1423a58cc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2957;

    // 0x1423a58d8: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t267;
    *(uint8_t*)0x7fff001fecbe = t268;
    *(uint8_t*)0x7fff001fecbd = t269;
    *(uint8_t*)0x7fff001fecbc = t270;
    *(uint8_t*)0x7fff001fecbb = t271;
    *(uint8_t*)0x7fff001fecba = t272;
    *(uint8_t*)0x7fff001fecb9 = t273;
    *(uint64_t*)0x7fff001fecb8 = v2970;

    // 0x1423a58e2: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t274;
    *(uint8_t*)0x7fff001fecfe = t275;
    *(uint8_t*)0x7fff001fecfd = t276;
    *(uint8_t*)0x7fff001fecfc = t277;
    *(uint8_t*)0x7fff001fecfb = t278;
    *(uint8_t*)0x7fff001fecfa = t279;
    *(uint8_t*)0x7fff001fecf9 = t280;
    *(uint64_t*)0x7fff001fecf8 = v2983;

    // 0x1423a5900: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v3024;

    // 0x1423a590e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x51;
    *(uint8_t*)0x7fff001fed76 = 0x6a;
    *(uint8_t*)0x7fff001fed75 = 0x3f;
    *(uint8_t*)0x7fff001fed74 = 0x28;
    *(uint8_t*)0x7fff001fed73 = 0x17;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0x29;
    *(uint64_t*)0x7fff001fed70 = v3051;

    // 0x1423a591a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v3064;

    // 0x1423a5923: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t288;
    *(uint8_t*)0x7fff001fedc6 = t289;
    *(uint8_t*)0x7fff001fedc5 = t290;
    *(uint8_t*)0x7fff001fedc4 = t291;
    *(uint8_t*)0x7fff001fedc3 = t292;
    *(uint8_t*)0x7fff001fedc2 = t293;
    *(uint8_t*)0x7fff001fedc1 = t294;
    *(uint64_t*)0x7fff001fedc0 = v3077;

    // 0x1423a592c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t295;
    *(uint8_t*)0x7fff001fedfe = t296;
    *(uint8_t*)0x7fff001fedfd = t297;
    *(uint8_t*)0x7fff001fedfc = t298;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x1423a5940: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t302;
    *(uint8_t*)0x7fff001fecc6 = t303;
    *(uint8_t*)0x7fff001fecc5 = t304;
    *(uint8_t*)0x7fff001fecc4 = t305;
    *(uint8_t*)0x7fff001fecc3 = t306;
    *(uint8_t*)0x7fff001fecc2 = t307;
    *(uint8_t*)0x7fff001fecc1 = t308;
    *(uint64_t*)0x7fff001fecc0 = v3105;

    // 0x1423a594f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3118;

    // 0x1423a595b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t309;
    *(uint8_t*)0x7fff001feda6 = t310;
    *(uint8_t*)0x7fff001feda5 = t311;
    *(uint8_t*)0x7fff001feda4 = t312;
    *(uint8_t*)0x7fff001feda3 = t313;
    *(uint8_t*)0x7fff001feda2 = t314;
    *(uint8_t*)0x7fff001feda1 = t315;
    *(uint64_t*)0x7fff001feda0 = v3131;

    // 0x1423a5962: mov r9d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t316;

    // 0x1423a596a: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t317;
    *(uint8_t*)0x7fff001fecce = t318;
    *(uint8_t*)0x7fff001feccd = t319;
    *(uint8_t*)0x7fff001feccc = t320;
    *(uint8_t*)0x7fff001feccb = t243;
    *(uint8_t*)0x7fff001fecca = t244;
    *(uint8_t*)0x7fff001fecc9 = t245;
    *(uint64_t*)0x7fff001fecc8 = v3145;

    // 0x1423a5979: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t321;
    *(uint8_t*)0x7fff001fed86 = t322;
    *(uint8_t*)0x7fff001fed85 = t323;
    *(uint8_t*)0x7fff001fed84 = t324;
    *(uint8_t*)0x7fff001fed83 = t325;
    *(uint8_t*)0x7fff001fed82 = t326;
    *(uint8_t*)0x7fff001fed81 = t327;
    *(uint64_t*)0x7fff001fed80 = v3158;

    // 0x1423a5988: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t328;
    *(uint8_t*)0x7fff001fed66 = t329;
    *(uint8_t*)0x7fff001fed65 = t330;
    *(uint8_t*)0x7fff001fed64 = t331;
    *(uint8_t*)0x7fff001fed63 = t332;
    *(uint8_t*)0x7fff001fed62 = t333;
    *(uint8_t*)0x7fff001fed61 = t334;
    *(uint64_t*)0x7fff001fed60 = v3171;

    // 0x1423a5997: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t335;
    *(uint8_t*)0x7fff001fecb6 = t336;
    *(uint8_t*)0x7fff001fecb5 = t337;
    *(uint8_t*)0x7fff001fecb4 = t338;
    *(uint8_t*)0x7fff001fecb3 = t339;
    *(uint8_t*)0x7fff001fecb2 = t340;
    *(uint8_t*)0x7fff001fecb1 = t341;
    *(uint64_t*)0x7fff001fecb0 = v3184;

    // 0x1423a59bf: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3210;

    // 0x1423a59d6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3241;

    // 0x1423a5a0a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3269;

    // 0x1423a5a14: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3322;

    // 0x1423a5a63: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1423a5a70: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3440;

    // 0x1423a5a8e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3470;

    // 0x1423a5aa7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3501;

    // 0x1423a5adc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3559;

    // 0x1423a5b05: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1423a5b5c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3197;

    // 0x1423a5b92: mov ebx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x1423a5ba8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a5baf: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1423a5bfa: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1423a5cac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a5cb3: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4128;

    // 0x1423a5d07: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v4222;

    // 0x1423a5d0e: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x1423a5d25: movzx eax, cl
    *(bytes<0>*)<sym> = t343;
    *(bytes<0>*)<sym> = t344;

    // 0x1423a5d28: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t345;
    *(uint8_t*)0x7fff001fee0e = t346;
    *(uint8_t*)0x7fff001fee0d = t347;
    *(uint8_t*)0x7fff001fee0c = t348;
    *(uint8_t*)0x7fff001fee0b = t349;
    *(uint8_t*)0x7fff001fee0a = t350;
    *(uint8_t*)0x7fff001fee09 = t351;
    *(uint64_t*)0x7fff001fee08 = v4287;

    // 0x1423a5d2c: and eax, 1
    *(bytes<0>*)<sym> = t352;

    // 0x1423a5d5a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v4360;

    // 0x1423a5dd6: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v4485;

    // 0x1423a5e9c: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4717;

    // 0x1423a5ee4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1e3234f2fcf664dd;

    // 0x1423a5ef9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4820;

    // 0x1423a5f8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd2;
    *(uint8_t*)0x7fff001fed46 = 0xcc;
    *(uint8_t*)0x7fff001fed45 = 0xef;
    *(uint8_t*)0x7fff001fed44 = 0x1e;
    *(uint8_t*)0x7fff001fed43 = 0x23;
    *(uint8_t*)0x7fff001fed42 = 0x35;
    *(uint8_t*)0x7fff001fed41 = 0x14;
    *(uint64_t*)0x7fff001fed40 = v4965;

    // 0x1423a5fd0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xa5;
    *(uint8_t*)0x7fff001fed4e = 0x4e;
    *(uint8_t*)0x7fff001fed4d = 0x81;
    *(uint8_t*)0x7fff001fed4c = 0x7b;
    *(uint8_t*)0x7fff001fed4b = 0xf2;
    *(uint8_t*)0x7fff001fed4a = 0xdd;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v5045;

    // 0x1423a5fdd: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0xfa;
    *(uint8_t*)0x7fff001feddd = 0x8f;
    *(uint8_t*)0x7fff001feddc = 0xdd;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v4397;

    // 0x1423a5feb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5089;

    // 0x1423a5fef: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4852;

    // 0x1423a5ffc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5115;

    // 0x1423a602a: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4835;

    // 0x1423a6065: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x78;
    *(uint8_t*)0x7fff001fed56 = 0x8a;
    *(uint8_t*)0x7fff001fed55 = 0x55;
    *(uint8_t*)0x7fff001fed54 = 0xee;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x92;
    *(uint8_t*)0x7fff001fed51 = 0x74;
    *(uint64_t*)0x7fff001fed50 = v5246;

    // 0x1423a60a1: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5310;

    // 0x1423a61ce: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5670;

    // 0x1423a6212: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t353;
    *(uint8_t*)0x7fff001fed26 = t354;
    *(uint8_t*)0x7fff001fed25 = t355;
    *(uint8_t*)0x7fff001fed24 = t356;
    *(uint8_t*)0x7fff001fed23 = t357;
    *(uint8_t*)0x7fff001fed22 = t358;
    *(uint8_t*)0x7fff001fed21 = t359;
    *(uint64_t*)0x7fff001fed20 = v5761;

    // 0x1423a6314: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5703;

    // 0x1423a6333: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6104;

    // 0x1423a6366: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x51;
    *(uint8_t*)0x7fff001fed36 = 0x6a;
    *(uint8_t*)0x7fff001fed35 = 0x3f;
    *(uint8_t*)0x7fff001fed34 = 0x28;
    *(uint8_t*)0x7fff001fed33 = 0x17;
    *(uint8_t*)0x7fff001fed32 = 0xaa;
    *(uint8_t*)0x7fff001fed31 = 0x29;
    *(uint64_t*)0x7fff001fed30 = v6161;

    // 0x1423a639d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x2f;
    *(uint8_t*)0x7fff001fee26 = 0x58;
    *(uint8_t*)0x7fff001fee25 = 0xc2;
    *(uint8_t*)0x7fff001fee24 = 0x77;
    *(uint8_t*)0x7fff001fee23 = 0x4f;
    *(uint8_t*)0x7fff001fee22 = 0x5c;
    *(uint8_t*)0x7fff001fee21 = 0x49;
    *(uint64_t*)0x7fff001fee20 = v6247;

    // 0x1423a6496: cmp r9, rax
    *(bytes<0>*)<sym> = 0x943c57f23a79feab;

    // 0x1423a64b8: add eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t360;

    // 0x1423a64c1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t332;
    *(uint8_t*)0x7fff001fedd2 = t333;
    *(uint8_t*)0x7fff001fedd1 = t334;
    *(uint64_t*)0x7fff001fedd0 = v6574;

    // 0x1423a6529: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6684;

    // 0x1423a6540: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x79;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x3e;
    *(uint8_t*)0x7fff001fed5c = 0xea;
    *(uint8_t*)0x7fff001fed5b = 0x2b;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0xbc;
    *(uint64_t*)0x7fff001fed58 = v6726;

    // 0x1423a655e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t365;
    *(uint8_t*)0x7fff001fedce = t366;
    *(uint8_t*)0x7fff001fedcd = t367;
    *(uint8_t*)0x7fff001fedcc = t368;
    *(uint8_t*)0x7fff001fedcb = t369;
    *(uint8_t*)0x7fff001fedca = t370;
    *(uint8_t*)0x7fff001fedc9 = t371;
    *(uint64_t*)0x7fff001fedc8 = v6756;

    // 0x1423a6579: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6245;

    // 0x1423a65b7: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6903;

    // 0x1423a65c1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6923;

    // 0x1423a65cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6947;

    // 0x1423a65ec: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v6980;

    // 0x1423a65fc: or eax, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1423a65fe: add r9d, edx
    *(bytes<0>*)<sym> = t373;

    // 0x1423a6604: sub r9d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1423a660c: mov eax, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1423a660e: and eax, edx
    *(bytes<0>*)<sym> = t375;

    // 0x1423a6610: and r8d, edx
    *(bytes<0>*)<sym> = t376;

    // 0x1423a6613: and r9d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1423a6620: mov r11d, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1423a6623: and r11d, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1423a662d: lea edi, [rbx + rsi]
    *(bytes<0>*)<sym> = t378;

    // 0x1423a6630: or esi, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1423a6634: cmp eax, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x1423a663c: cmp r9d, r8d
    *(bytes<0>*)<sym> = t381;

    // 0x1423a6642: add edi, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1423a6647: sub edi, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1423a6649: sub edi, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1423a665a: and r8d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x1423a665d: and r10d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1423a6677: cmp r11d, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x1423a6689: add ebx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1423a668b: and ebx, r13d
    *(bytes<0>*)<sym> = t389;

    // 0x1423a6694: cmp ebx, r13d
    *(bytes<0>*)<sym> = t390;

    // 0x1423a669f: cmp r10d, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x1423a66b7: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7310;

    // 0x1423a66bb: add eax, esi
    *(bytes<0>*)<sym> = t392;

    // 0x1423a66bd: add eax, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1423a66bf: neg eax
    *(bytes<0>*)<sym> = t394;

    // 0x1423a66c6: and eax, esi
    *(bytes<0>*)<sym> = t395;

    // 0x1423a66c8: cmp eax, r13d
    *(bytes<0>*)<sym> = t396;

    // 0x1423a66ee: movzx eax, sil
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x1423a6753: lea ecx, [r11 + rax]
    *(bytes<0>*)<sym> = t399;

    // 0x1423a6757: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2d = t402;
    *(uint8_t*)0x7fff001fee2c = t403;
    *(uint8_t*)0x7fff001fee2b = t404;
    *(uint8_t*)0x7fff001fee2a = t405;
    *(uint8_t*)0x7fff001fee29 = t406;
    *(uint64_t*)0x7fff001fee28 = v7533;

    // 0x1423a675b: add eax, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x1423a675e: add eax, 0xde26e8d1
    *(bytes<0>*)<sym> = t408;

    // 0x1423a678f: sub r11d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x1423a682d: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t410;

    // 0x1423a6874: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a6882: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0x58;
    *(uint8_t*)0x7fff001fee45 = 0xc2;
    *(uint8_t*)0x7fff001fee44 = 0x77;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x5c;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v7887;

    // 0x1423a6885: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v6835;

    // 0x1423a688d: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7911;

    // 0x1423a6898: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v7924;

    // 0x1423a689f: mov qword ptr [rax + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v7776;

    // 0x1423a68a6: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v7513;

    // 0x1423a68b5: or ecx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x1423a68b8: imul ecx, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x1423a68c0: add eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1423a68c2: add eax, 0xde26e8d1
    *(bytes<0>*)<sym> = t428;

    // 0x1423a68d8: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v8017;

    // 0x1423a6903: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v8080;

    // 0x1423a69db: or esi, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x1423a69de: sub r8d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x1423a69e5: add ebx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x1423a6a21: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
    *(uint64_t*)0x7fff001fef98 = v8382;

    // 0x1423a6a42: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8417;

    // 0x1423a6a6f: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8468;

    // 0x1423a6aa7: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8521;

    // 0x140399ee2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140399ee7;

    // 0x140399eef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140399ef3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t453;
    *(uint8_t*)0x7fff001feff6 = t454;
    *(uint8_t*)0x7fff001feff5 = t455;
    *(uint8_t*)0x7fff001feff4 = t456;
    *(uint8_t*)0x7fff001feff3 = t457;
    *(uint8_t*)0x7fff001feff2 = t458;
    *(uint8_t*)0x7fff001feff1 = t459;
    *(uint64_t*)0x7fff001feff0 = v8680;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v8688;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v8720;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t467;
    *(uint8_t*)0x7fff001fefde = t468;
    *(uint8_t*)0x7fff001fefdd = t469;
    *(uint8_t*)0x7fff001fefdc = t470;
    *(uint8_t*)0x7fff001fefdb = t471;
    *(uint8_t*)0x7fff001fefda = t472;
    *(uint8_t*)0x7fff001fefd9 = t473;
    *(uint64_t*)0x7fff001fefd8 = v8718;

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
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;
```
