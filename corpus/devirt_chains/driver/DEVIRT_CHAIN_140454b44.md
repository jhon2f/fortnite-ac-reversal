# Devirtualized pseudocode — chain driver_140454b44

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454b44` |
| seed | `0xc7c20323e72730a` |
| insns_emulated | `3657` |
| expected_insns | `1005` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa838a025b5ff8f4d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 928 |
| raw mem_writes | 6435 |
| stmts after lifting | 2267 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 485 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xa838a025b5ff7b11
   rcx = 0x1400223b7
   rdx = 0x4000000140000000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa838a025b5ff8f4f
```

## CSE common sub-expressions

```
    t1 = (v2929 ^ v2927)
    t2 = (v2931 * v2927)
    t3 = (v2942 >> 0x3c)
    t4 = (v2951 >> 0x20)
    t5 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
    t6 = (v2960 ^ v2938)
    t7 = (v2976 ^ v2974)
    t8 = (v2978 * v2974)
    t9 = (v2989 >> 0x3c)
   t10 = (v2998 >> 0x20)
   t11 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
   t12 = (v2967 * v2927)
   t13 = (v3007 ^ v2985)
   t14 = (v3018 * v2974)
   t15 = (v3025 ^ v3014)
   t16 = (v3038 ^ v3036)
   t17 = (v3053 * v3036)
   t18 = (v3064 >> 0x3c)
   t19 = (v3073 >> 0x20)
   t20 = (v3075 >> (zext<64>(extract<7:0>(v3066)) & 0x3f))
   t21 = (v3089 ^ v3029)
   t22 = (v3082 ^ v3060)
   t23 = (v3098 * v3036)
   t24 = (v3105 ^ v3014)
   t25 = (v3116 ^ v3109)
   t26 = zext<?>(v3127)
   t27 = (v3118 | v3091)
   t28 = concat(0x0, ((v3144 == 1) ? 0x1 : 0x0))
   t29 = (v3150 ^ v3148)
   t30 = (v3152 * v3148)
   t31 = (v3163 >> 0x3c)
   t32 = (v3172 >> 0x20)
   t33 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
   t34 = (v3181 ^ v3159)
   t35 = (v3315 * v3148)
   t36 = (v3322 ^ v3014)
   t37 = concat(0x0, ((v3341 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3347)
   t39 = (v3386 * v3125)
   t40 = (v3416 * v3125)
   t41 = (v3422 * v3399)
   t42 = (v3418 + v3424)
   t43 = (v3424 - v3447)
   t44 = (v3414 * v3125)
   t45 = (v3481 + v3462)
   t46 = (v3307 + v3485)
   t47 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3312)
   t48 = (0x24 + v3707)
   t49 = (v3707 >> 0x22)
   t50 = (v3709 & v3523)
   t51 = zext<?>(v3733)
   t52 = (v3734 << 0x22)
   t53 = (v3742 | v3718)
   t54 = (v3756 - v3749)
   t55 = zext<?>(v3771)
   t56 = (v3836 | 0x7)
   t57 = -(v3838)
   t58 = (v3772 + v3845)
   t59 = (v3853 + 0x7)
   t60 = (v3772 + 0x7)
   t61 = concat(0x0, ((v3880 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3896)
   t63 = (v3897 << 0x22)
   t64 = (v3855 & v3523)
   t65 = (v3912 | v3905)
   t66 = (v4779 ^ v4777)
   t67 = (v4781 * v4777)
   t68 = (v4792 >> 0x3c)
   t69 = (v4801 >> 0x20)
   t70 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
   t71 = (v4810 ^ v4788)
   t72 = (v4817 * v4777)
   t73 = (v4824 ^ v3014)
   t74 = (v4852 ^ v4848)
   t75 = (v4854 * v4848)
   t76 = (v4865 >> 0x3c)
   t77 = (v4874 >> 0x20)
   t78 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t79 = (v4883 ^ v4861)
   t80 = (v4899 ^ v4897)
   t81 = (v4901 * v4897)
   t82 = (v4912 >> 0x3c)
   t83 = (v4921 >> 0x20)
   t84 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t85 = (v4890 * v4848)
   t86 = (v4930 ^ v4908)
   t87 = (v4941 * v4897)
   t88 = (v4937 ^ v4948)
   t89 = (v4961 ^ v4959)
   t90 = (v4963 * v4959)
   t91 = (v4974 >> 0x3c)
   t92 = (v4983 >> 0x20)
   t93 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t94 = (v4999 ^ v4952)
   t95 = (v4992 ^ v4970)
   t96 = (v5008 * v4959)
   t97 = (v5015 ^ v4948)
   t98 = (v5026 ^ v5019)
   t99 = (v5028 | v5001)
  t100 = (v5044 ^ v5042)
  t101 = (v5048 * v5042)
  t102 = (v5059 >> 0x3c)
  t103 = (v5068 >> 0x20)
  t104 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t105 = (v5077 ^ v5055)
  t106 = (v5084 * v5042)
  t107 = (v5091 ^ v4948)
  t108 = (v5102 ^ v5095)
  t109 = (v5136 + v4835)
  t110 = (v5138 * v3348)
  t111 = (v5150 - v5146)
  t112 = (v5104 | v5035)
  t113 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
  t114 = (v5184 ^ v5182)
  t115 = (v5186 * v5182)
  t116 = (v5197 >> 0x3c)
  t117 = (v5206 >> 0x20)
  t118 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t119 = zext<?>(v5224)
  t120 = (v5215 ^ v5193)
  t121 = (v5243 * v5182)
  t122 = (v5250 ^ v4948)
  t123 = (v5160 + v5146)
  t124 = (v5280 - v5272)
  t125 = (v5290 + v5282)
  t126 = (v5292 * v5225)
  t127 = (v5300 + v5272)
  t128 = (v5316 ^ v5312)
  t129 = (v5318 * v5312)
  t130 = (v5329 >> 0x3c)
  t131 = (v5338 >> 0x20)
  t132 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
  t133 = (v5356 ^ v5354)
  t134 = (v5360 * v5354)
  t135 = (v5371 >> 0x3c)
  t136 = (v5380 >> 0x20)
  t137 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t138 = (v5347 ^ v5325)
  t139 = (v5396 * v5312)
  t140 = (v5389 ^ v5367)
  t141 = (v5407 * v5354)
  t142 = (v5442 - v5304)
  t143 = (v5403 ^ v5414)
  t144 = concat(extract<63:8>(v3014), ((v5484 == 1) ? 0x1 : 0x0))
  t145 = (v5496 ^ v5492)
  t146 = (v5498 * v5492)
  t147 = (v5509 >> 0x3c)
  t148 = (v5518 >> 0x20)
  t149 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t150 = (v5527 ^ v5505)
  t151 = (v5534 * v5492)
  t152 = (v5541 ^ v5414)
  t153 = concat(extract<63:8>(v5358), ((v5560 == 1) ? 0x1 : 0x0))
  t154 = (v5570 ^ v5568)
  t155 = (v5574 * v5568)
  t156 = (v5585 >> 0x3c)
  t157 = (v5594 >> 0x20)
  t158 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
  t159 = (v5603 ^ v5581)
  t160 = (v5627 * v5568)
  t161 = (v5634 ^ v5414)
  t162 = concat(0x985d6b80bbd89a, ((v5653 == 1) ? 0x1 : 0x0))
  t163 = (v5663 ^ v5661)
  t164 = (v5665 * v5661)
  t165 = (v5676 >> 0x3c)
  t166 = (v5685 >> 0x20)
  t167 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
  t168 = zext<?>(v5705)
  t169 = (v5694 ^ v5672)
  t170 = (v5708 * v5661)
  t171 = (v5715 ^ v5414)
  t172 = (v5737 - v5304)
  t173 = (v5759 ^ v5755)
  t174 = (v5761 * v5755)
  t175 = (v5772 >> 0x3c)
  t176 = (v5781 >> 0x20)
  t177 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t178 = (v5797 + v5747)
  t179 = (v5790 ^ v5768)
  t180 = (v5807 * v5755)
  t181 = (v5820 ^ v5818)
  t182 = (v5822 * v5818)
  t183 = (v5833 >> 0x3c)
  t184 = (v5842 >> 0x20)
  t185 = (v5844 >> (zext<64>(extract<7:0>(v5835)) & 0x3f))
  t186 = (v5851 ^ v5829)
  t187 = (v5858 * v5818)
  t188 = zext<?>(v5869)
  t189 = concat(extract<63:8>(v5870), (((v5560 == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v5870), ((((v5560 == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)) & ((v5653 == 1) ? 0x1 : 0x0)))
  t191 = zext<?>(v5887)
  t192 = (v5933 - v5925)
  t193 = (v5865 ^ v5814)
  t194 = (v5985 ^ v5981)
  t195 = (v5987 * v5981)
  t196 = (v5998 >> 0x3c)
  t197 = (v6007 >> 0x20)
  t198 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t199 = (v6016 ^ v5994)
  t200 = (v6059 * v5981)
  t201 = (v6066 ^ v5814)
  t202 = concat(0xfffffffffffffc, ((v6085 == 1) ? 0x1 : 0x0))
  t203 = (v6095 ^ v6093)
  t204 = (v6097 * v6093)
  t205 = (v6108 >> 0x3c)
  t206 = (v6117 >> 0x20)
  t207 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
  t208 = (v6126 ^ v6104)
  t209 = (v6148 * v6093)
  t210 = (v6155 ^ v5814)
  t211 = concat(extract<63:8>(v6104), ((v6174 == 1) ? 0x1 : 0x0))
  t212 = (v6182 * v5983)
  t213 = (v6201 * v5983)
  t214 = (v6184 ^ v6207)
  t215 = (v6209 * v6207)
  t216 = (v6220 >> 0x3c)
  t217 = (v6229 >> 0x20)
  t218 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t219 = (v6238 ^ v6216)
  t220 = (v6245 * v6207)
  t221 = (v6252 ^ v5814)
  t222 = (v6256 - v5304)
  t223 = (v6295 + v6287)
  t224 = (v5925 + v3188)
  t225 = zext<?>(v6321)
  t226 = concat(extract<63:8>(v6322), (((v6085 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v6322), ((((v6085 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)) & ((v6174 == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v6339)
  t229 = (v6313 + v6353)
  t230 = (v6403 - v6395)
  t231 = (v6405 + v6413)
  t232 = (v6456 * v6415)
  t233 = (v6478 - v6395)
  t234 = (v6480 - v6474)
  t235 = (v6488 + v6413)
  t236 = (v6415 - v6474)
  t237 = (v6474 + v6395)
  t238 = (v6549 + v6541)
  t239 = (v6626 - v6619)
  t240 = (v6636 + v6628)
  t241 = (v6648 + v6688)
  t242 = (v6711 * v3399)
  t243 = (v6713 + v6186)
  t244 = (v6203 + v3462)
  t245 = (v6725 * v6454)
  t246 = (v6752 + v6748)
  t247 = (v6717 + v6754)
  t248 = (v6795 + v3485)
  t249 = (v6811 - v6754)
  t250 = (v6803 - v6748)
  t251 = (v6829 - v6748)
  t252 = (v6950 | v3348)
  t253 = (v6952 | v6943)
  t254 = (v6966 * v6959)
  t255 = (v6972 + v6968)
  t256 = (v6974 * v3227)
  t257 = (v6997 * v6959)
  t258 = (v7003 + v6999)
  t259 = (v7005 * v6735)
  t260 = (v7050 * v6454)
  t261 = (v7058 + v7040)
  t262 = -(v7062)
  t263 = (v7082 + v3919)
  t264 = (v7130 - v7132)
  t265 = (v7142 + v7132)
  t266 = (v7154 * v6959)
  t267 = (v7160 + v7156)
  t268 = (v7162 * v2862)
  t269 = zext<?>(v7174)
  t270 = extract<63:0>(v5705)
  t271 = -(v7177)
  t272 = extract<63:0>(v7174)
  t273 = -((v7189 + zext<?>(v7183)))
  t274 = concat(extract<63:8>(v6959), ((v5560 == 1) ? 0x1 : 0x0))
  t275 = concat(extract<63:8>(v6959), (((v5560 == 1) ? 0x1 : 0x0) & ((v5653 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v6959), ((((v5560 == 1) ? 0x1 : 0x0) & ((v5653 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0)))
  t277 = zext<?>(v7229)
  t278 = concat(extract<63:8>(v7156), ((v6174 == 1) ? 0x1 : 0x0))
  t279 = concat(extract<63:8>(v7156), (((v6174 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)))
  t280 = concat(extract<63:8>(v7156), ((((v6174 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)) & ((v6085 == 1) ? 0x1 : 0x0)))
  t281 = zext<?>(v7255)
  t282 = zext<?>(v7272)
  t283 = extract<127:64>(zext<?>(v7181))
  t284 = (v7337 + v7322)
  t285 = (v7321 + v7177)
  t286 = ((v7341 + v7189) + zext<?>(v7351))
  t287 = (v7462 - v7446)
  t288 = (v7472 * v7464)
  t289 = (v7486 - v7474)
  t290 = (v7502 + v7494)
  t291 = (v7474 + v7446)
  t292 = (v7514 - v7474)
  t293 = (v7573 * v7581)
  t294 = (v7587 - v7583)
  t295 = (v7597 + v7589)
  t296 = (v7599 * v7607)
  t297 = (v7613 - v7583)
  t298 = (v7615 - v7609)
  t299 = (v7631 + v7623)
  t300 = (v7583 + v7571)
  t301 = (v7641 + v7609)
  t302 = (v7657 + v7649)
  t303 = (v7694 + v4828)
  t304 = (v7721 * v7581)
  t305 = (v7733 * v7581)
  t306 = (v7739 + v7735)
  t307 = (v7735 - v7749)
  t308 = (v7753 + v7761)
  t309 = (v7763 * v7607)
  t310 = (v7753 - v7765)
  t311 = (v7777 + v7769)
  t312 = (v7761 + v7791)
  t313 = (v7819 + v7811)
  t314 = (v7729 + v7428)
  t315 = (v7833 + v7749)
  t316 = (v7841 + v7765)
  t317 = (v7881 + v7873)
  t318 = (v7883 + v6363)
  t319 = zext<?>(v7981)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2862)
  t405 = extract<55:48>(v2862)
  t406 = extract<47:40>(v2862)
  t407 = extract<39:32>(v2862)
  t408 = extract<31:24>(v2862)
  t409 = extract<23:16>(v2862)
  t410 = extract<15:8>(v2862)
  t411 = (extract<31:0>(v3125) * 0xffffffc9)
  t412 = extract<63:56>(v3201)
  t413 = extract<55:48>(v3201)
  t414 = extract<47:40>(v3201)
  t415 = extract<39:32>(v3201)
  t416 = extract<31:24>(v3201)
  t417 = extract<23:16>(v3201)
  t418 = extract<15:8>(v3201)
  t419 = extract<63:56>(v3214)
  t420 = extract<55:48>(v3214)
  t421 = extract<47:40>(v3214)
  t422 = extract<39:32>(v3214)
  t423 = extract<31:24>(v3214)
  t424 = extract<23:16>(v3214)
  t425 = extract<15:8>(v3214)
  t426 = extract<63:56>(v3227)
  t427 = extract<55:48>(v3227)
  t428 = extract<47:40>(v3227)
  t429 = extract<39:32>(v3227)
  t430 = extract<31:24>(v3227)
  t431 = extract<23:16>(v3227)
  t432 = extract<15:8>(v3227)
  t433 = extract<63:56>(v3255)
  t434 = extract<55:48>(v3255)
  t435 = extract<47:40>(v3255)
  t436 = extract<39:32>(v3255)
  t437 = extract<31:24>(v3255)
  t438 = extract<23:16>(v3255)
  t439 = extract<15:8>(v3255)
  t440 = extract<63:56>(v3294)
  t441 = extract<55:48>(v3294)
  t442 = extract<47:40>(v3294)
  t443 = extract<39:32>(v3294)
  t444 = extract<31:24>(v3294)
  t445 = extract<23:16>(v3294)
  t446 = extract<15:8>(v3294)
  t447 = (v3326 - v3333)
  t448 = (extract<31:0>(v3345) & extract<31:0>(v3146))
  t449 = extract<63:56>(v3348)
  t450 = extract<55:48>(v3348)
  t451 = extract<47:40>(v3348)
  t452 = extract<39:32>(v3348)
  t453 = extract<31:24>(v3347)
  t454 = extract<23:16>(v3347)
  t455 = extract<15:8>(v3347)
  t456 = extract<63:56>(v3125)
  t457 = extract<55:48>(v3125)
  t458 = extract<47:40>(v3125)
  t459 = extract<39:32>(v3125)
  t460 = extract<31:24>(v3125)
  t461 = extract<23:16>(v3125)
  t462 = extract<15:8>(v3125)
  t463 = extract<63:56>(v3399)
  t464 = extract<55:48>(v3399)
  t465 = extract<47:40>(v3399)
  t466 = extract<39:32>(v3399)
  t467 = extract<31:24>(v3399)
  t468 = extract<23:16>(v3399)
  t469 = extract<15:8>(v3399)
  t470 = extract<63:56>(v3428)
  t471 = extract<55:48>(v3428)
  t472 = extract<47:40>(v3428)
  t473 = extract<39:32>(v3428)
  t474 = extract<31:24>(v3428)
  t475 = extract<23:16>(v3428)
  t476 = extract<15:8>(v3428)
  t477 = extract<63:56>(v3447)
  t478 = extract<55:48>(v3447)
  t479 = extract<47:40>(v3447)
  t480 = extract<39:32>(v3447)
  t481 = extract<31:24>(v3447)
  t482 = extract<23:16>(v3447)
  t483 = extract<15:8>(v3447)
  t484 = extract<63:56>(v3462)
  t485 = extract<55:48>(v3462)
  t486 = extract<47:40>(v3462)
  t487 = extract<39:32>(v3462)
  t488 = extract<31:24>(v3462)
  t489 = extract<23:16>(v3462)
  t490 = extract<15:8>(v3462)
  t491 = extract<63:56>(v3485)
  t492 = extract<55:48>(v3485)
  t493 = extract<47:40>(v3485)
  t494 = extract<39:32>(v3485)
  t495 = extract<31:24>(v3485)
  t496 = extract<23:16>(v3485)
  t497 = extract<15:8>(v3485)
  t498 = extract<63:56>(v3504)
  t499 = extract<55:48>(v3504)
  t500 = extract<47:40>(v3504)
  t501 = extract<39:32>(v3504)
  t502 = extract<31:24>(v3504)
  t503 = extract<23:16>(v3504)
  t504 = extract<15:8>(v3504)
  t505 = (v3718 - 0x24)
  t506 = (extract<31:0>(v3711) + zext<?>(v3727))
  t507 = concat(0x0, v3312)
  t508 = zext<?>(v3770)
  t509 = (v3863 - 0x7)
  t510 = (v3863 - v3855)
  t511 = (extract<31:0>(v3886) - zext<?>(v3890))
  t512 = extract<63:56>(v3919)
  t513 = extract<55:48>(v3919)
  t514 = extract<47:40>(v3919)
  t515 = extract<39:32>(v3919)
  t516 = extract<31:24>(v3919)
  t517 = extract<23:16>(v3919)
  t518 = extract<15:8>(v3919)
  t519 = extract<63:56>(v4828)
  t520 = extract<55:48>(v4828)
  t521 = extract<47:40>(v4828)
  t522 = extract<39:32>(v4828)
  t523 = extract<31:24>(v4828)
  t524 = extract<23:16>(v4828)
  t525 = extract<15:8>(v4828)
  t526 = (extract<31:0>(v5222) & 0x1)
  t527 = extract<63:56>(v5225)
  t528 = extract<55:48>(v5225)
  t529 = extract<47:40>(v5225)
  t530 = extract<39:32>(v5225)
  t531 = extract<31:24>(v5224)
  t532 = extract<23:16>(v5224)
  t533 = extract<15:8>(v5224)
  t534 = extract<63:56>(v5254)
  t535 = extract<55:48>(v5254)
  t536 = extract<47:40>(v5254)
  t537 = extract<39:32>(v5254)
  t538 = extract<31:24>(v5254)
  t539 = extract<23:16>(v5254)
  t540 = extract<15:8>(v5254)
  t541 = (v5469 - v5476)
  t542 = ((v5484 == 1) ? 0x1 : 0x0)
  t543 = (v5545 - v5552)
  t544 = ((v5560 == 1) ? 0x1 : 0x0)
  t545 = extract<63:56>(v5612)
  t546 = extract<55:48>(v5612)
  t547 = extract<47:40>(v5612)
  t548 = extract<39:32>(v5612)
  t549 = extract<31:24>(v5612)
  t550 = extract<23:16>(v5612)
  t551 = extract<15:8>(v5612)
  t552 = (v5638 - v5645)
  t553 = ((v5653 == 1) ? 0x1 : 0x0)
  t554 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v5617, v5618, v5619, v5620, v5621, v5622, v5623, v5624)
  t555 = extract<63:56>(v5719)
  t556 = extract<55:48>(v5719)
  t557 = extract<47:40>(v5719)
  t558 = extract<39:32>(v5719)
  t559 = extract<31:24>(v5719)
  t560 = extract<23:16>(v5719)
  t561 = extract<15:8>(v5719)
  t562 = extract<31:0>(v5562)
  t563 = ((((v5560 == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)) & ((v5653 == 1) ? 0x1 : 0x0))
  t564 = zext<?>(v5886)
  t565 = (v5960 - v5967)
  t566 = (v6070 - v6077)
  t567 = (v6159 - v6166)
  t568 = extract<63:56>(v6186)
  t569 = extract<55:48>(v6186)
  t570 = extract<47:40>(v6186)
  t571 = extract<39:32>(v6186)
  t572 = extract<31:24>(v6186)
  t573 = extract<23:16>(v6186)
  t574 = extract<15:8>(v6186)
  t575 = extract<31:0>(v6087)
  t576 = ((((v6085 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)) & ((v6174 == 1) ? 0x1 : 0x0))
  t577 = zext<?>(v6338)
  t578 = extract<63:56>(v6363)
  t579 = extract<55:48>(v6363)
  t580 = extract<47:40>(v6363)
  t581 = extract<39:32>(v6363)
  t582 = extract<31:24>(v6363)
  t583 = extract<23:16>(v6363)
  t584 = extract<15:8>(v6363)
  t585 = extract<63:56>(v6456)
  t586 = extract<55:48>(v6456)
  t587 = extract<47:40>(v6456)
  t588 = extract<39:32>(v6456)
  t589 = extract<63:56>(v6371)
  t590 = extract<55:48>(v6371)
  t591 = extract<47:40>(v6371)
  t592 = extract<39:32>(v6371)
  t593 = extract<31:24>(v6371)
  t594 = extract<23:16>(v6371)
  t595 = extract<15:8>(v6371)
  t596 = extract<63:56>(v6585)
  t597 = extract<55:48>(v6585)
  t598 = extract<47:40>(v6585)
  t599 = extract<39:32>(v6585)
  t600 = extract<31:24>(v6585)
  t601 = extract<23:16>(v6585)
  t602 = extract<15:8>(v6585)
  t603 = extract<63:56>(v6692)
  t604 = extract<55:48>(v6692)
  t605 = extract<47:40>(v6692)
  t606 = extract<39:32>(v6692)
  t607 = extract<31:24>(v6692)
  t608 = extract<23:16>(v6692)
  t609 = extract<15:8>(v6692)
  t610 = extract<63:56>(v6904)
  t611 = extract<55:48>(v6904)
  t612 = extract<47:40>(v6904)
  t613 = extract<39:32>(v6904)
  t614 = extract<31:24>(v6904)
  t615 = extract<23:16>(v6904)
  t616 = extract<15:8>(v6904)
  t617 = extract<63:56>(v6982)
  t618 = extract<55:48>(v6982)
  t619 = extract<47:40>(v6982)
  t620 = extract<39:32>(v6982)
  t621 = extract<31:24>(v6982)
  t622 = extract<23:16>(v6982)
  t623 = extract<15:8>(v6982)
  t624 = extract<63:56>(v7013)
  t625 = extract<55:48>(v7013)
  t626 = extract<47:40>(v7013)
  t627 = extract<39:32>(v7013)
  t628 = extract<31:24>(v7013)
  t629 = extract<23:16>(v7013)
  t630 = extract<15:8>(v7013)
  t631 = concat(extract<31:0>((v5705 >> 0x60)), extract<31:0>((v5705 >> 0x40)), extract<31:0>((v5705 >> 0x60)), extract<31:0>((v5705 >> 0x40)))
  t632 = extract<63:56>(v7122)
  t633 = extract<55:48>(v7122)
  t634 = extract<47:40>(v7122)
  t635 = extract<39:32>(v7122)
  t636 = extract<31:24>(v7122)
  t637 = extract<23:16>(v7122)
  t638 = extract<15:8>(v7122)
  t639 = ((((v5560 == 1) ? 0x1 : 0x0) & ((v5653 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0))
  t640 = zext<?>(v7228)
  t641 = extract<31:0>(v7248)
  t642 = ((((v6174 == 1) ? 0x1 : 0x0) & ((v5975 == 1) ? 0x1 : 0x0)) & ((v6085 == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v7271)
  t644 = extract<63:56>(v7146)
  t645 = extract<55:48>(v7146)
  t646 = extract<47:40>(v7146)
  t647 = extract<39:32>(v7146)
  t648 = extract<31:24>(v7146)
  t649 = extract<23:16>(v7146)
  t650 = extract<15:8>(v7146)
  t651 = extract<63:56>(v7170)
  t652 = extract<55:48>(v7170)
  t653 = extract<47:40>(v7170)
  t654 = extract<39:32>(v7170)
  t655 = extract<31:24>(v7170)
  t656 = extract<23:16>(v7170)
  t657 = extract<15:8>(v7170)
  t658 = extract<63:56>(v7349)
  t659 = extract<55:48>(v7349)
  t660 = extract<47:40>(v7349)
  t661 = extract<39:32>(v7349)
  t662 = extract<31:24>(v7349)
  t663 = extract<23:16>(v7349)
  t664 = extract<15:8>(v7349)
  t665 = extract<63:56>(v7357)
  t666 = extract<55:48>(v7357)
  t667 = extract<47:40>(v7357)
  t668 = extract<39:32>(v7357)
  t669 = extract<31:24>(v7357)
  t670 = extract<23:16>(v7357)
  t671 = extract<15:8>(v7357)
  t672 = extract<63:56>(v7550)
  t673 = extract<55:48>(v7550)
  t674 = extract<47:40>(v7550)
  t675 = extract<39:32>(v7550)
  t676 = extract<31:24>(v7550)
  t677 = extract<23:16>(v7550)
  t678 = extract<15:8>(v7550)
  t679 = extract<63:56>(v7673)
  t680 = extract<55:48>(v7673)
  t681 = extract<47:40>(v7673)
  t682 = extract<39:32>(v7673)
  t683 = extract<31:24>(v7673)
  t684 = extract<23:16>(v7673)
  t685 = extract<15:8>(v7673)
  t686 = extract<63:56>(v7702)
  t687 = extract<55:48>(v7702)
  t688 = extract<47:40>(v7702)
  t689 = extract<39:32>(v7702)
  t690 = extract<31:24>(v7702)
  t691 = extract<23:16>(v7702)
  t692 = extract<15:8>(v7702)
  t693 = concat(v7388, v7389, v7390, v7391, v7392, v7393, v7394, v7395, v7377, v7378, v7379, v7380, v7381, v7382, v7383, v7384)
  t694 = extract<7:0>(v7959)
  t695 = (0x2 * extract<7:0>(v7959))
  t696 = (0x3 * extract<7:0>(v7959))
  t697 = (0x4 * extract<7:0>(v7959))
  t698 = (0x5 * extract<7:0>(v7959))
  t699 = (0x6 * extract<7:0>(v7959))
  t700 = (0x7 * extract<7:0>(v7959))
  t701 = (0x8 * extract<7:0>(v7959))
  t702 = (0x9 * extract<7:0>(v7959))
  t703 = (0xa * extract<7:0>(v7959))
  t704 = (0xb * extract<7:0>(v7959))
  t705 = (0xc * extract<7:0>(v7959))
  t706 = (0xd * extract<7:0>(v7959))
  t707 = (0xe * extract<7:0>(v7959))
  t708 = (0xf * extract<7:0>(v7959))
  t709 = (0x10 * extract<7:0>(v7959))
  t710 = (0x11 * extract<7:0>(v7959))
  t711 = (0x12 * extract<7:0>(v7959))
  t712 = (0x13 * extract<7:0>(v7959))
  t713 = (0x14 * extract<7:0>(v7959))
  t714 = (0x15 * extract<7:0>(v7959))
  t715 = (0x16 * extract<7:0>(v7959))
  t716 = (0x17 * extract<7:0>(v7959))
  t717 = (0x18 * extract<7:0>(v7959))
  t718 = (0x19 * extract<7:0>(v7959))
  t719 = (0x1a * extract<7:0>(v7959))
  t720 = (0x1b * extract<7:0>(v7959))
  t721 = (0x1c * extract<7:0>(v7959))
  t722 = (0x1d * extract<7:0>(v7959))
  t723 = (0x1e * extract<7:0>(v7959))
  t724 = (0x1f * extract<7:0>(v7959))
  t725 = (0x20 * extract<7:0>(v7959))
  t726 = (0x21 * extract<7:0>(v7959))
  t727 = (0x22 * extract<7:0>(v7959))
  t728 = (0x23 * extract<7:0>(v7959))
  t729 = (0x24 * extract<7:0>(v7959))
  t730 = (0x25 * extract<7:0>(v7959))
  t731 = (0x26 * extract<7:0>(v7959))
  t732 = (0x27 * extract<7:0>(v7959))
  t733 = (0x28 * extract<7:0>(v7959))
  t734 = (0x29 * extract<7:0>(v7959))
  t735 = (0x2a * extract<7:0>(v7959))
  t736 = (0x2b * extract<7:0>(v7959))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b179be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424c2d5c: mov rbp, rsp
    rbp = v2783;

    // 0x1424c2d66: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1424c2d6e: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1424c2dab: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1424c2dba: mov rax, rsi
    rax = v2805;

    // 0x1424c2dc4: mov rcx, r9
    rcx = v2879;

    // 0x1424c2dd7: imul rsi, rdi
    rsi = v2899;

    // 0x1424c2deb: mov r8, rbx
    r8 = v2862;

    // 0x1424c2dee: xor r8, rsi
    r8 = t1;

    // 0x1424c2df1: imul r8, rsi
    r8 = t2;

    // 0x1424c2df5: mov rcx, r8
    rcx = v2938;

    // 0x1424c2df8: shr rcx, 0x3c
    rcx = t3;

    // 0x1424c2dfc: mov r13, r8
    r13 = v2938;

    // 0x1424c2dff: shr r13, 0x20
    r13 = t4;

    // 0x1424c2e03: shr r13, cl
    r13 = t5;

    // 0x1424c2e06: xor r13, r8
    r13 = t6;

    // 0x1424c2e13: mov r11, rbx
    r11 = v2862;

    // 0x1424c2e16: xor r11, r10
    r11 = t7;

    // 0x1424c2e19: imul r11, r10
    r11 = t8;

    // 0x1424c2e1d: mov rcx, r11
    rcx = v2985;

    // 0x1424c2e20: shr rcx, 0x3c
    rcx = t9;

    // 0x1424c2e24: mov r8, r11
    r8 = v2985;

    // 0x1424c2e27: shr r8, 0x20
    r8 = t10;

    // 0x1424c2e2b: shr r8, cl
    r8 = t11;

    // 0x1424c2e2e: imul r13, rsi
    r13 = t12;

    // 0x1424c2e32: xor r8, r11
    r8 = t13;

    // 0x1424c2e35: imul r8, r10
    r8 = t14;

    // 0x1424c2e39: xor r8, r13
    r8 = t15;

    // 0x1424c2e46: mov r10, rbx
    r10 = v2862;

    // 0x1424c2e49: mov rax, rbx
    rax = v2862;

    // 0x1424c2e53: xor r10, rsi
    r10 = t16;

    // 0x1424c2e56: imul r10, rsi
    r10 = t17;

    // 0x1424c2e5a: mov rcx, r10
    rcx = v3060;

    // 0x1424c2e5d: shr rcx, 0x3c
    rcx = t18;

    // 0x1424c2e61: mov r11, r10
    r11 = v3060;

    // 0x1424c2e64: shr r11, 0x20
    r11 = t19;

    // 0x1424c2e68: shr r11, cl
    r11 = t20;

    // 0x1424c2e75: xor rcx, r8
    rcx = t21;

    // 0x1424c2e78: xor r11, r10
    r11 = t22;

    // 0x1424c2e7b: imul r11, rsi
    r11 = t23;

    // 0x1424c2e7f: xor r11, r13
    r11 = t24;

    // 0x1424c2e8c: xor r8, r11
    r8 = t25;

    // 0x1424c2e8f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1424c2e94: imul ebx, edi, -0x37
    rbx = t26;

    // 0x1424c2e99: or r8, rcx
    r8 = t27;

    // 0x1424c2e9c: sete sil
    rsi = t28;

    // 0x1424c2eaa: mov r11, rax
    r11 = v3040;

    // 0x1424c2ead: xor r11, r10
    r11 = t29;

    // 0x1424c2eb0: imul r11, r10
    r11 = t30;

    // 0x1424c2eb4: mov rcx, r11
    rcx = v3159;

    // 0x1424c2eb7: shr rcx, 0x3c
    rcx = t31;

    // 0x1424c2ebb: mov r14, r11
    r14 = v3159;

    // 0x1424c2ebe: shr r14, 0x20
    r14 = t32;

    // 0x1424c2ec2: shr r14, cl
    r14 = t33;

    // 0x1424c2ec5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1424c2ed0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424c2ed9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424c2ee5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1424c2ef4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1424c2efc: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424c2f0b: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1424c2f38: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1424c2f47: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1424c2f5c: xor r14, r11
    r14 = t34;

    // 0x1424c2f5f: imul r14, r10
    r14 = t35;

    // 0x1424c2f63: xor r14, r13
    r14 = t36;

    // 0x1424c2f78: sete dl
    rdx = t37;

    // 0x1424c2f7b: and edx, esi
    rdx = t38;

    // 0x1424c2f91: mov r10, rdx
    r10 = v3348;

    // 0x1424c2f98: imul r10, rdi
    r10 = t39;

    // 0x1424c2fb1: imul rdx, rdi
    rdx = t40;

    // 0x1424c2fbf: imul r11, r10
    r11 = t41;

    // 0x1424c2fc3: add rdx, r11
    rdx = t42;

    // 0x1424c2fcd: imul rdx, rcx
    rdx = v3428;

    // 0x1424c2fd8: sub r11, rdx
    r11 = t43;

    // 0x1424c2fe2: imul rsi, rdi
    rsi = t44;

    // 0x1424c2fe6: add rsi, r11
    rsi = t45;

    // 0x1424c2ff0: add rax, rsi
    rax = t46;

    // 0x1424c3004: mov r14, r8
    r14 = v3240;

    // 0x1424c3014: mov rax, r8
    rax = v3240;

    // 0x1424c3017: mov r11, r8
    r11 = v3240;

    // 0x1424c3023: mov rdi, rax
    rdi = v3547;

    // 0x1424c303d: mov rcx, r15
    rcx = v2807;

    // 0x1424c3047: mov r10, r8
    r10 = v3607;

    // 0x1424c307f: mov rdx, r8
    rdx = v3669;

    // 0x1424c3082: or rdx, r10
    rdx = v3682;

    // 0x1424c308c: mov r8, rax
    r8 = v3691;

    // 0x1424c3092: imul r8, rdx
    r8 = v3695;

    // 0x1424c3096: mov rsi, qword ptr [r8 + rsi]
    rsi = t47;

    // 0x1424c309a: lea r8, [rsi + 0x24]
    r8 = t48;

    // 0x1424c309e: shr rsi, 0x22
    rsi = t49;

    // 0x1424c30a2: and r8, rbx
    r8 = t50;

    // 0x1424c30a9: adc esi, 0
    rsi = t51;

    // 0x1424c30ac: shl rsi, 0x22
    rsi = t52;

    // 0x1424c30b0: or rsi, r8
    rsi = t53;

    // 0x1424c30b3: mov r8, rax
    r8 = v3691;

    // 0x1424c30b6: sub r8, rsi
    r8 = t54;

    // 0x1424c30b9: imul r8, rdx
    r8 = v3758;

    // 0x1424c30bd: movzx esi, word ptr [r8 + rsi]
    rsi = t55;

    // 0x1424c30cf: mov r8, r9
    r8 = v2879;

    // 0x1424c30e2: imul r10, rdx
    r10 = v3795;

    // 0x1424c30e6: mov r15, qword ptr [rbp - 0x40]
    r15 = v2805;

    // 0x1424c30f4: mov r8, rsi
    r8 = v3772;

    // 0x1424c30f7: or r8, 7
    r8 = t56;

    // 0x1424c30fb: neg r8
    r8 = t57;

    // 0x1424c30fe: lea rax, [rsi + r8]
    rax = t58;

    // 0x1424c3102: add rax, 7
    rax = t59;

    // 0x1424c3106: add rsi, 7
    rsi = t60;

    // 0x1424c3111: setb r8b
    r8 = t61;

    // 0x1424c3118: sbb r8d, 0
    r8 = t62;

    // 0x1424c311c: shl r8, 0x22
    r8 = t63;

    // 0x1424c3120: and rax, rbx
    rax = t64;

    // 0x1424c3123: or rax, r8
    rax = t65;

    // 0x1424c314a: imul rsi, rdx
    rsi = v3956;

    // 0x1424c317d: mov rax, r8
    rax = v4047;

    // 0x1424c3183: imul rax, rdx
    rax = v4051;

    // 0x1424c31ad: mov rax, r8
    rax = v4047;

    // 0x1424c31b3: imul rax, rdx
    rax = v4139;

    // 0x1424c31d3: mov rdx, r11
    rdx = v3545;

    // 0x1424c31fa: imul rax, qword ptr [rbp - 0x10]
    rax = v4213;

    // 0x1424c3227: add r12, rax
    r12 = v4245;

    // 0x1424c322f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3242;

    // 0x1424c3236: mov r11, rcx
    r11 = v4332;

    // 0x1424c323c: mov rdx, rcx
    rdx = v4332;

    // 0x1424c323f: mov r9, rcx
    r9 = v4332;

    // 0x1424c3250: mov rcx, r10
    rcx = v4361;

    // 0x1424c325e: mov rax, rbx
    rax = v4374;

    // 0x1424c326c: add rax, r15
    rax = v4387;

    // 0x1424c326f: mov rsi, rax
    rsi = v4391;

    // 0x1424c3272: add rax, rcx
    rax = v4367;

    // 0x1424c328f: mov rdi, rax
    rdi = v4401;

    // 0x1424c3295: add rdi, rdi
    rdi = v4429;

    // 0x1424c3298: add rax, r8
    rax = v4425;

    // 0x1424c329b: mov r14, rax
    r14 = v4444;

    // 0x1424c329e: sub rax, rdi
    rax = v4444;

    // 0x1424c32e8: mov rdx, r9
    rdx = v4345;

    // 0x1424c32fe: mov r9, rcx
    r9 = v4418;

    // 0x1424c3349: mov r15, qword ptr [rbp - 0x30]
    r15 = v3597;

    // 0x1424c3357: mov r10, r9
    r10 = v4720;

    // 0x1424c3378: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2862;

    // 0x1424c337f: xor rdx, rax
    rdx = t66;

    // 0x1424c3382: imul rdx, rax
    rdx = t67;

    // 0x1424c3386: mov rcx, rdx
    rcx = v4788;

    // 0x1424c3389: shr rcx, 0x3c
    rcx = t68;

    // 0x1424c338d: mov rsi, rdx
    rsi = v4788;

    // 0x1424c3390: shr rsi, 0x20
    rsi = t69;

    // 0x1424c3394: shr rsi, cl
    rsi = t70;

    // 0x1424c3397: xor rsi, rdx
    rsi = t71;

    // 0x1424c339a: imul rsi, rax
    rsi = t72;

    // 0x1424c339e: xor rsi, r13
    rsi = t73;

    // 0x1424c33a1: mov r11, rsi
    r11 = v4828;

    // 0x1424c33b5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3227;

    // 0x1424c33bc: mov rax, r8
    rax = v4850;

    // 0x1424c33bf: xor rax, rsi
    rax = t74;

    // 0x1424c33c2: imul rax, rsi
    rax = t75;

    // 0x1424c33c6: mov rcx, rax
    rcx = v4861;

    // 0x1424c33c9: shr rcx, 0x3c
    rcx = t76;

    // 0x1424c33cd: mov rdx, rax
    rdx = v4861;

    // 0x1424c33d0: shr rdx, 0x20
    rdx = t77;

    // 0x1424c33d4: shr rdx, cl
    rdx = t78;

    // 0x1424c33d7: xor rdx, rax
    rdx = t79;

    // 0x1424c33e4: mov r9, r8
    r9 = v4850;

    // 0x1424c33e7: xor r9, rdi
    r9 = t80;

    // 0x1424c33ea: imul r9, rdi
    r9 = t81;

    // 0x1424c33ee: mov rcx, r9
    rcx = v4908;

    // 0x1424c33f1: shr rcx, 0x3c
    rcx = t82;

    // 0x1424c33f5: mov rax, r9
    rax = v4908;

    // 0x1424c33f8: shr rax, 0x20
    rax = t83;

    // 0x1424c33fc: shr rax, cl
    rax = t84;

    // 0x1424c33ff: imul rdx, rsi
    rdx = t85;

    // 0x1424c3403: xor rax, r9
    rax = t86;

    // 0x1424c3406: imul rax, rdi
    rax = t87;

    // 0x1424c340a: xor rdx, rax
    rdx = t88;

    // 0x1424c3417: mov rdi, r8
    rdi = v4850;

    // 0x1424c341a: xor rdi, rsi
    rdi = t89;

    // 0x1424c341d: imul rdi, rsi
    rdi = t90;

    // 0x1424c3421: mov rcx, rdi
    rcx = v4970;

    // 0x1424c3424: shr rcx, 0x3c
    rcx = t91;

    // 0x1424c3428: mov r9, rdi
    r9 = v4970;

    // 0x1424c342b: shr r9, 0x20
    r9 = t92;

    // 0x1424c342f: shr r9, cl
    r9 = t93;

    // 0x1424c343c: xor rcx, rdx
    rcx = t94;

    // 0x1424c343f: xor r9, rdi
    r9 = t95;

    // 0x1424c3442: imul r9, rsi
    r9 = t96;

    // 0x1424c3446: xor r9, rax
    r9 = t97;

    // 0x1424c3453: xor rsi, r9
    rsi = t98;

    // 0x1424c3456: or rsi, rcx
    rsi = t99;

    // 0x1424c3463: mov rdi, r8
    rdi = v4850;

    // 0x1424c3466: mov rbx, r8
    rbx = v4850;

    // 0x1424c3469: xor rdi, rdx
    rdi = t100;

    // 0x1424c346c: imul rdi, rdx
    rdi = t101;

    // 0x1424c3470: mov rcx, rdi
    rcx = v5055;

    // 0x1424c3473: shr rcx, 0x3c
    rcx = t102;

    // 0x1424c3477: mov r9, rdi
    r9 = v5055;

    // 0x1424c347a: shr r9, 0x20
    r9 = t103;

    // 0x1424c347e: shr r9, cl
    r9 = t104;

    // 0x1424c3481: xor r9, rdi
    r9 = t105;

    // 0x1424c3484: imul r9, rdx
    r9 = t106;

    // 0x1424c3488: xor r9, rax
    r9 = t107;

    // 0x1424c3495: xor rcx, r9
    rcx = t108;

    // 0x1424c3498: mov r8, qword ptr [rbp - 0x38]
    r8 = v3639;

    // 0x1424c34a0: add r14, r10
    r14 = v4754;

    // 0x1424c34b4: add rdi, r11
    rdi = t109;

    // 0x1424c34b7: imul rdi, qword ptr [rbp - 0x98]
    rdi = t110;

    // 0x1424c34c9: sub rdx, rdi
    rdx = t111;

    // 0x1424c34cc: imul rdx, qword ptr [rbp - 0x90]
    rdx = v5152;

    // 0x1424c34d7: or rcx, rsi
    rcx = t112;

    // 0x1424c34da: sete r9b
    r9 = t113;

    // 0x1424c34de: mov r11, r9
    r11 = v5178;

    // 0x1424c34eb: mov r9, rbx
    r9 = v5046;

    // 0x1424c34ee: xor r9, rsi
    r9 = t114;

    // 0x1424c34f1: imul r9, rsi
    r9 = t115;

    // 0x1424c34f5: mov rcx, r9
    rcx = v5193;

    // 0x1424c34f8: shr rcx, 0x3c
    rcx = t116;

    // 0x1424c34fc: mov rbx, r9
    rbx = v5193;

    // 0x1424c34ff: shr rbx, 0x20
    rbx = t117;

    // 0x1424c3503: shr rbx, cl
    rbx = t118;

    // 0x1424c3506: mov rcx, r11
    rcx = v5180;

    // 0x1424c3509: and ecx, dword ptr [rbp - 0x10]
    rcx = t119;

    // 0x1424c3510: xor rbx, r9
    rbx = t120;

    // 0x1424c3513: imul rbx, rsi
    rbx = t121;

    // 0x1424c3517: xor rbx, rax
    rbx = t122;

    // 0x1424c3521: add rdx, rdi
    rdx = t123;

    // 0x1424c3524: mov rax, rbx
    rax = v5254;

    // 0x1424c3527: sub rax, rdx
    rax = t124;

    // 0x1424c3534: add r11, rax
    r11 = t125;

    // 0x1424c3537: imul r11, rcx
    r11 = t126;

    // 0x1424c353b: add r11, rdx
    r11 = t127;

    // 0x1424c3548: mov rax, qword ptr [rbp - 0x18]
    rax = v3201;

    // 0x1424c354c: mov rdi, rax
    rdi = v5314;

    // 0x1424c354f: xor rdi, rsi
    rdi = t128;

    // 0x1424c3552: imul rdi, rsi
    rdi = t129;

    // 0x1424c3556: mov rcx, rdi
    rcx = v5325;

    // 0x1424c3559: shr rcx, 0x3c
    rcx = t130;

    // 0x1424c355d: mov rdx, rdi
    rdx = v5325;

    // 0x1424c3560: shr rdx, 0x20
    rdx = t131;

    // 0x1424c3564: shr rdx, cl
    rdx = t132;

    // 0x1424c3571: mov rbx, rax
    rbx = v5314;

    // 0x1424c3574: mov r10, rax
    r10 = v5314;

    // 0x1424c3577: xor rbx, r9
    rbx = t133;

    // 0x1424c357a: imul rbx, r9
    rbx = t134;

    // 0x1424c357e: mov rcx, rbx
    rcx = v5367;

    // 0x1424c3581: shr rcx, 0x3c
    rcx = t135;

    // 0x1424c3585: mov rax, rbx
    rax = v5367;

    // 0x1424c3588: shr rax, 0x20
    rax = t136;

    // 0x1424c358c: shr rax, cl
    rax = t137;

    // 0x1424c358f: xor rdx, rdi
    rdx = t138;

    // 0x1424c3592: imul rdx, rsi
    rdx = t139;

    // 0x1424c3596: xor rax, rbx
    rax = t140;

    // 0x1424c3599: imul rax, r9
    rax = t141;

    // 0x1424c359d: mov rsi, r15
    rsi = v4729;

    // 0x1424c35b8: sub rbx, r11
    rbx = t142;

    // 0x1424c35c9: xor rdx, rax
    rdx = t143;

    // 0x1424c35d9: sete r13b
    r13 = t144;

    // 0x1424c35eb: mov r8, r10
    r8 = v5358;

    // 0x1424c35ee: mov rsi, r10
    rsi = v5358;

    // 0x1424c35f1: xor rsi, rdx
    rsi = t145;

    // 0x1424c35f4: imul rsi, rdx
    rsi = t146;

    // 0x1424c35f8: mov rcx, rsi
    rcx = v5505;

    // 0x1424c35fb: shr rcx, 0x3c
    rcx = t147;

    // 0x1424c35ff: mov rdi, rsi
    rdi = v5505;

    // 0x1424c3602: shr rdi, 0x20
    rdi = t148;

    // 0x1424c3606: shr rdi, cl
    rdi = t149;

    // 0x1424c3609: xor rdi, rsi
    rdi = t150;

    // 0x1424c360c: imul rdi, rdx
    rdi = t151;

    // 0x1424c3610: xor rdi, rax
    rdi = t152;

    // 0x1424c3620: sete r10b
    r10 = t153;

    // 0x1424c3632: mov rsi, r8
    rsi = v5494;

    // 0x1424c3635: mov r14, r8
    r14 = v5494;

    // 0x1424c3638: xor rsi, rdx
    rsi = t154;

    // 0x1424c363b: imul rsi, rdx
    rsi = t155;

    // 0x1424c363f: mov rcx, rsi
    rcx = v5581;

    // 0x1424c3642: shr rcx, 0x3c
    rcx = t156;

    // 0x1424c3646: mov rdi, rsi
    rdi = v5581;

    // 0x1424c3649: shr rdi, 0x20
    rdi = t157;

    // 0x1424c364d: shr rdi, cl
    rdi = t158;

    // 0x1424c365a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3919;

    // 0x1424c3661: mov r9, qword ptr [rbp - 0x28]
    r9 = v3817;

    // 0x1424c3669: xor rdi, rsi
    rdi = t159;

    // 0x1424c366c: imul rdi, rdx
    rdi = t160;

    // 0x1424c3670: xor rdi, rax
    rdi = t161;

    // 0x1424c3680: sete r15b
    r15 = t162;

    // 0x1424c3692: mov rsi, r14
    rsi = v5572;

    // 0x1424c3695: xor rsi, rdx
    rsi = t163;

    // 0x1424c3698: imul rsi, rdx
    rsi = t164;

    // 0x1424c369c: mov rcx, rsi
    rcx = v5672;

    // 0x1424c369f: shr rcx, 0x3c
    rcx = t165;

    // 0x1424c36a3: mov rdi, rsi
    rdi = v5672;

    // 0x1424c36a6: shr rdi, 0x20
    rdi = t166;

    // 0x1424c36aa: shr rdi, cl
    rdi = t167;

    // 0x1424c36b7: mov r8, qword ptr [rbp - 0x20]
    r8 = v3976;

    // 0x1424c36bb: movdqu xmm0, xmmword ptr [rcx + r8]
    zmm0 = t168;

    // 0x1424c36c1: xor rdi, rsi
    rdi = t169;

    // 0x1424c36c4: imul rdi, rdx
    rdi = t170;

    // 0x1424c36c8: xor rdi, rax
    rdi = t171;

    // 0x1424c36d2: mov rdx, rdi
    rdx = v5719;

    // 0x1424c36d5: sub rdx, r11
    rdx = t172;

    // 0x1424c36d8: sub rdx, rbx
    rdx = v5739;

    // 0x1424c36e5: mov r14, qword ptr [rbp - 0x78]
    r14 = v3125;

    // 0x1424c36e9: mov rdi, r14
    rdi = v5757;

    // 0x1424c36ec: xor rdi, rsi
    rdi = t173;

    // 0x1424c36ef: imul rdi, rsi
    rdi = t174;

    // 0x1424c36f3: mov rcx, rdi
    rcx = v5768;

    // 0x1424c36f6: shr rcx, 0x3c
    rcx = t175;

    // 0x1424c36fa: mov r8, rdi
    r8 = v5768;

    // 0x1424c36fd: shr r8, 0x20
    r8 = t176;

    // 0x1424c3701: shr r8, cl
    r8 = t177;

    // 0x1424c370e: add r9, rdx
    r9 = t178;

    // 0x1424c3711: xor r8, rdi
    r8 = t179;

    // 0x1424c3714: imul r8, rsi
    r8 = t180;

    // 0x1424c3722: mov rsi, r14
    rsi = v5757;

    // 0x1424c3725: xor rsi, rdx
    rsi = t181;

    // 0x1424c3728: imul rsi, rdx
    rsi = t182;

    // 0x1424c372c: mov rcx, rsi
    rcx = v5829;

    // 0x1424c372f: shr rcx, 0x3c
    rcx = t183;

    // 0x1424c3733: mov rdi, rsi
    rdi = v5829;

    // 0x1424c3736: shr rdi, 0x20
    rdi = t184;

    // 0x1424c373a: shr rdi, cl
    rdi = t185;

    // 0x1424c373d: xor rdi, rsi
    rdi = t186;

    // 0x1424c3740: imul rdi, rdx
    rdi = t187;

    // 0x1424c3744: mov ecx, r10d
    rcx = t188;

    // 0x1424c3747: and cl, r13b
    rcx = t189;

    // 0x1424c374a: and cl, r15b
    rcx = t190;

    // 0x1424c374d: movzx eax, cl
    rax = t191;

    // 0x1424c375b: mov rax, qword ptr [rbp - 0x48]
    rax = v3607;

    // 0x1424c3768: add r10, r11
    r10 = v5304;

    // 0x1424c3775: sub rsi, r10
    rsi = t192;

    // 0x1424c3786: xor rdi, r8
    rdi = t193;

    // 0x1424c37a4: mov r13, r14
    r13 = v5757;

    // 0x1424c37a7: mov rax, r14
    rax = v5757;

    // 0x1424c37aa: xor rax, rdx
    rax = t194;

    // 0x1424c37ad: imul rax, rdx
    rax = t195;

    // 0x1424c37b1: mov rcx, rax
    rcx = v5994;

    // 0x1424c37b4: shr rcx, 0x3c
    rcx = t196;

    // 0x1424c37b8: mov rdi, rax
    rdi = v5994;

    // 0x1424c37bb: shr rdi, 0x20
    rdi = t197;

    // 0x1424c37bf: shr rdi, cl
    rdi = t198;

    // 0x1424c37c2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4029;

    // 0x1424c37c9: mov r14, qword ptr [rbp - 0x70]
    r14 = v4059;

    // 0x1424c37d3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4119;

    // 0x1424c37d7: mov r14, qword ptr [rbp - 0x60]
    r14 = v4147;

    // 0x1424c37e3: xor rdi, rax
    rdi = t199;

    // 0x1424c37e6: imul rdi, rdx
    rdi = t200;

    // 0x1424c37ea: xor rdi, r8
    rdi = t201;

    // 0x1424c37fa: sete r14b
    r14 = t202;

    // 0x1424c380c: mov rdx, r13
    rdx = v5983;

    // 0x1424c380f: xor rdx, rax
    rdx = t203;

    // 0x1424c3812: imul rdx, rax
    rdx = t204;

    // 0x1424c3816: mov rcx, rdx
    rcx = v6104;

    // 0x1424c3819: shr rcx, 0x3c
    rcx = t205;

    // 0x1424c381d: mov rdi, rdx
    rdi = v6104;

    // 0x1424c3820: shr rdi, 0x20
    rdi = t206;

    // 0x1424c3824: shr rdi, cl
    rdi = t207;

    // 0x1424c3827: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4480;

    // 0x1424c382b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5117;

    // 0x1424c3836: xor rdi, rdx
    rdi = t208;

    // 0x1424c3839: imul rdi, rax
    rdi = t209;

    // 0x1424c383d: xor rdi, r8
    rdi = t210;

    // 0x1424c384d: sete dl
    rdx = t211;

    // 0x1424c385d: mov rax, r13
    rax = v5983;

    // 0x1424c3860: imul rcx, r13
    rcx = t212;

    // 0x1424c3872: imul r15, r13
    r15 = t213;

    // 0x1424c3880: xor rax, rdi
    rax = t214;

    // 0x1424c3883: imul rax, rdi
    rax = t215;

    // 0x1424c3887: mov rcx, rax
    rcx = v6216;

    // 0x1424c388a: shr rcx, 0x3c
    rcx = t216;

    // 0x1424c388e: mov r12, rax
    r12 = v6216;

    // 0x1424c3891: shr r12, 0x20
    r12 = t217;

    // 0x1424c3895: shr r12, cl
    r12 = t218;

    // 0x1424c3898: xor r12, rax
    r12 = t219;

    // 0x1424c389b: imul r12, rdi
    r12 = t220;

    // 0x1424c389f: xor r12, r8
    r12 = t221;

    // 0x1424c38a2: sub r12, r11
    r12 = t222;

    // 0x1424c38a5: sub r12, rbx
    r12 = v6263;

    // 0x1424c38a8: sub r12, r9
    r12 = v6271;

    // 0x1424c38ab: sub r12, rsi
    r12 = v6279;

    // 0x1424c38b8: add rax, r12
    rax = t223;

    // 0x1424c38bb: add r10, qword ptr [rbp - 0xc8]
    r10 = t224;

    // 0x1424c38c2: add r10, rsi
    r10 = v6305;

    // 0x1424c38c5: mov ecx, r14d
    rcx = t225;

    // 0x1424c38c8: and cl, byte ptr [rbp - 0x28]
    rcx = t226;

    // 0x1424c38cb: and cl, dl
    rcx = t227;

    // 0x1424c38cd: movzx edi, cl
    rdi = t228;

    // 0x1424c38e1: add r10, r13
    r10 = t229;

    // 0x1424c38e4: add r10, rax
    r10 = v6355;

    // 0x1424c38e7: mov rdx, r10
    rdx = v6363;

    // 0x1424c38f8: mov r12, qword ptr [rbp - 0x30]
    r12 = v3597;

    // 0x1424c3903: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3201;

    // 0x1424c3907: sub rcx, rsi
    rcx = t230;

    // 0x1424c3914: add rcx, r8
    rcx = t231;

    // 0x1424c392e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5225;

    // 0x1424c3932: or r11, r10
    r11 = v6454;

    // 0x1424c3939: imul r11, rcx
    r11 = t232;

    // 0x1424c393d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2862;

    // 0x1424c3944: sub rbx, rsi
    rbx = t233;

    // 0x1424c3947: sub rbx, r11
    rbx = t234;

    // 0x1424c394a: add rbx, r8
    rbx = t235;

    // 0x1424c394d: or rdi, qword ptr [rbp - 0xe8]
    rdi = v5943;

    // 0x1424c3954: sub rcx, r11
    rcx = t236;

    // 0x1424c3957: add r11, rsi
    r11 = t237;

    // 0x1424c395a: mov rax, qword ptr [rbp - 0xf8]
    rax = v5452;

    // 0x1424c3965: sub rcx, rbx
    rcx = v6511;

    // 0x1424c3968: add r11, rbx
    r11 = v6519;

    // 0x1424c3975: add r8, r11
    r8 = t238;

    // 0x1424c3978: mov r11, rdi
    r11 = v6504;

    // 0x1424c397b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5890;

    // 0x1424c397f: or r11, rsi
    r11 = v6561;

    // 0x1424c398a: add r8, rcx
    r8 = v6551;

    // 0x1424c398d: mov r14, qword ptr [rbp - 0x118]
    r14 = v2673;

    // 0x1424c39a8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3214;

    // 0x1424c39af: sub rcx, r8
    rcx = t239;

    // 0x1424c39bc: add r11, rcx
    r11 = t240;

    // 0x1424c39d2: or rbx, qword ptr [rbp - 0xc0]
    rbx = v3669;

    // 0x1424c39d9: or rbx, rsi
    rbx = v6665;

    // 0x1424c39dc: mov r9, rsi
    r9 = v6561;

    // 0x1424c39df: or rbx, rdi
    rbx = v6672;

    // 0x1424c39e2: imul r11, rbx
    r11 = v6638;

    // 0x1424c39e6: add r12, r11
    r12 = t241;

    // 0x1424c39f7: imul r11, qword ptr [rbp - 0x140]
    r11 = t242;

    // 0x1424c39ff: add r11, qword ptr [rbp - 0x50]
    r11 = t243;

    // 0x1424c3a03: add r15, qword ptr [rbp - 0x138]
    r15 = t244;

    // 0x1424c3a0f: mov r12, qword ptr [rbp - 0x120]
    r12 = v3545;

    // 0x1424c3a27: imul r15, r10
    r15 = t245;

    // 0x1424c3a2b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3447;

    // 0x1424c3a32: add rcx, r15
    rcx = t246;

    // 0x1424c3a35: add r11, rcx
    r11 = t247;

    // 0x1424c3a3b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3564;

    // 0x1424c3a4c: add rsi, qword ptr [rbp - 0x150]
    rsi = t248;

    // 0x1424c3a53: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3428;

    // 0x1424c3a5a: sub rdx, rcx
    rdx = t249;

    // 0x1424c3a5d: sub rsi, r15
    rsi = t250;

    // 0x1424c3a60: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3504;

    // 0x1424c3a67: sub rcx, r15
    rcx = t251;

    // 0x1424c3a6e: add r11, rsi
    r11 = v6762;

    // 0x1424c3a71: sub rdx, rsi
    rdx = v6813;

    // 0x1424c3a74: sub rcx, rsi
    rcx = v6831;

    // 0x1424c3a77: mov rsi, r9
    rsi = v6679;

    // 0x1424c3a7e: add r11, rdx
    r11 = v6843;

    // 0x1424c3a81: sub rcx, rdx
    rcx = v6859;

    // 0x1424c3a8c: add rcx, r11
    rcx = v6873;

    // 0x1424c3a93: mov r15, qword ptr [rbp - 0x90]
    r15 = v3368;

    // 0x1424c3a9a: mov r8, r15
    r8 = v6923;

    // 0x1424c3a9d: or r8, rax
    r8 = v6925;

    // 0x1424c3aa0: mov r9, rax
    r9 = v6527;

    // 0x1424c3aa3: or r8, rsi
    r8 = v6927;

    // 0x1424c3aa6: or r8, rdi
    r8 = v6936;

    // 0x1424c3aa9: mov rdx, r10
    rdx = v6454;

    // 0x1424c3aac: or rdx, qword ptr [rbp - 0x98]
    rdx = t252;

    // 0x1424c3ab3: or rdx, r8
    rdx = t253;

    // 0x1424c3ac0: imul r8, rdx
    r8 = t254;

    // 0x1424c3ace: add r11, r8
    r11 = t255;

    // 0x1424c3ad1: imul r11, qword ptr [rbp - 0xa0]
    r11 = t256;

    // 0x1424c3aea: imul r8, rdx
    r8 = t257;

    // 0x1424c3af8: add r11, r8
    r11 = t258;

    // 0x1424c3afb: imul r11, r12
    r11 = t259;

    // 0x1424c3b06: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3242;

    // 0x1424c3b0d: mov rax, qword ptr [rbp - 0x100]
    rax = v4720;

    // 0x1424c3b14: sub rax, rcx
    rax = v7030;

    // 0x1424c3b17: imul rax, r15
    rax = v7032;

    // 0x1424c3b2c: imul r15, r10
    r15 = t260;

    // 0x1424c3b30: add r15, rax
    r15 = t261;

    // 0x1424c3b33: lea r8, [r15 + rcx]
    r8 = v7062;

    // 0x1424c3b37: neg r15
    r15 = t262;

    // 0x1424c3b3a: mov r10, r15
    r10 = v7072;

    // 0x1424c3b3d: sub r10, rcx
    r10 = v7080;

    // 0x1424c3b40: add r10, qword ptr [rbp - 0xb8]
    r10 = t263;

    // 0x1424c3b4b: add r8, r10
    r8 = v7070;

    // 0x1424c3b4e: sub r15, r10
    r15 = v7072;

    // 0x1424c3b56: add r15, r8
    r15 = v7102;

    // 0x1424c3b59: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3255;

    // 0x1424c3b60: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4029;

    // 0x1424c3b67: sub rdi, rcx
    rdi = t264;

    // 0x1424c3b6a: imul rdi, rbx
    rdi = v7134;

    // 0x1424c3b6e: add rdi, rcx
    rdi = t265;

    // 0x1424c3b7b: imul r8, rdx
    r8 = t266;

    // 0x1424c3b89: add r10, r8
    r10 = t267;

    // 0x1424c3b8c: imul r10, qword ptr [rbp - 0x88]
    r10 = t268;

    // 0x1424c3b94: pshufd xmm1, xmm0, 0xee
    zmm1 = t269;

    // 0x1424c3b99: movq r11, xmm0
    r11 = t270;

    // 0x1424c3b9e: mov rax, qword ptr [rbp - 0x178]
    rax = v3281;

    // 0x1424c3ba5: sub rax, r11
    rax = t271;

    // 0x1424c3ba8: movq rbx, xmm1
    rbx = t272;

    // 0x1424c3bad: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3268;

    // 0x1424c3bb4: sbb rcx, rbx
    rcx = t273;

    // 0x1424c3bbe: mov dl, byte ptr [rbp - 3]
    rdx = t274;

    // 0x1424c3bc1: and dl, byte ptr [rbp - 2]
    rdx = t275;

    // 0x1424c3bc4: and dl, byte ptr [rbp - 4]
    rdx = t276;

    // 0x1424c3bc7: movzx edx, dl
    rdx = t277;

    // 0x1424c3bcd: mov r8b, byte ptr [rbp - 0x68]
    r8 = t278;

    // 0x1424c3bd1: and r8b, byte ptr [rbp - 0x28]
    r8 = t279;

    // 0x1424c3bd5: and r8b, byte ptr [rbp - 0x70]
    r8 = t280;

    // 0x1424c3bd9: mov r12d, r8d
    r12 = t281;

    // 0x1424c3bdc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3597;

    // 0x1424c3be3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3607;

    // 0x1424c3bea: movzx r12d, r12b
    r12 = t282;

    // 0x1424c3bf1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3669;

    // 0x1424c3c04: or r8, r15
    r8 = v7293;

    // 0x1424c3c07: or r8, rdx
    r8 = v7300;

    // 0x1424c3c0a: or r8, r12
    r8 = v7307;

    // 0x1424c3c0d: mul r8
    rax = v7181;
    rdx = t283;

    // 0x1424c3c17: imul r8, rcx
    r8 = v7193;

    // 0x1424c3c1b: add r8, rdx
    r8 = t284;

    // 0x1424c3c1e: add rax, r11
    rax = t285;

    // 0x1424c3c21: adc r8, rbx
    r8 = t286;

    // 0x1424c3c6a: mov r11, qword ptr [rbp - 0x40]
    r11 = v2805;

    // 0x1424c3c84: mov r10, qword ptr [rbp - 0x188]
    r10 = v3294;

    // 0x1424c3c8b: sub r10, r8
    r10 = t287;

    // 0x1424c3c8e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6456;

    // 0x1424c3c92: imul rcx, r10
    rcx = t288;

    // 0x1424c3c9c: sub rax, rcx
    rax = t289;

    // 0x1424c3ca9: add rdx, rax
    rdx = t290;

    // 0x1424c3cac: lea rax, [rcx + r8]
    rax = t291;

    // 0x1424c3cb0: mov r8, r10
    r8 = v7464;

    // 0x1424c3cb3: sub r8, rcx
    r8 = t292;

    // 0x1424c3cb6: mov r10, r9
    r10 = v6934;

    // 0x1424c3cbd: add rax, rdx
    rax = v7512;

    // 0x1424c3cc0: sub r8, rdx
    r8 = v7516;

    // 0x1424c3cc8: add r8, rax
    r8 = v7530;

    // 0x1424c3cdc: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3188;

    // 0x1424c3ce6: mov r9, qword ptr [rbp - 0x98]
    r9 = v3348;

    // 0x1424c3ced: imul rax, r9
    rax = t293;

    // 0x1424c3cf1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5254;

    // 0x1424c3cf8: sub rcx, rax
    rcx = t294;

    // 0x1424c3d05: add rdx, rcx
    rdx = t295;

    // 0x1424c3d08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5225;

    // 0x1424c3d0c: imul rdx, rdi
    rdx = t296;

    // 0x1424c3d10: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5719;

    // 0x1424c3d17: sub rcx, rax
    rcx = t297;

    // 0x1424c3d1a: sub rcx, rdx
    rcx = t298;

    // 0x1424c3d27: add rsi, rcx
    rsi = t299;

    // 0x1424c3d2a: add rax, r8
    rax = t300;

    // 0x1424c3d2d: add rax, rdx
    rax = t301;

    // 0x1424c3d3a: add rdx, rax
    rdx = t302;

    // 0x1424c3d3d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5890;

    // 0x1424c3d45: add rdx, rsi
    rdx = v7659;

    // 0x1424c3d5c: add rax, qword ptr [rbp - 0x128]
    rax = t303;

    // 0x1424c3d71: imul r13, r9
    r13 = t304;

    // 0x1424c3d7f: imul rsi, r9
    rsi = t305;

    // 0x1424c3d8d: add rax, rsi
    rax = t306;

    // 0x1424c3d90: imul rax, qword ptr [rbp - 0x90]
    rax = v7741;

    // 0x1424c3d98: sub rsi, rax
    rsi = t307;

    // 0x1424c3da5: lea r8, [rsi + rdx]
    r8 = t308;

    // 0x1424c3da9: imul r8, rdi
    r8 = t309;

    // 0x1424c3dad: sub rsi, r8
    rsi = t310;

    // 0x1424c3dba: add r9, rsi
    r9 = t311;

    // 0x1424c3dc1: sub rsi, r9
    rsi = v7769;

    // 0x1424c3dc4: add rdx, rsi
    rdx = t312;

    // 0x1424c3dcb: sub rsi, rdx
    rsi = v7791;

    // 0x1424c3dd8: add r10, rsi
    r10 = t313;

    // 0x1424c3de0: add r13, r11
    r13 = t314;

    // 0x1424c3de3: add r13, rax
    r13 = t315;

    // 0x1424c3de6: add r13, r8
    r13 = t316;

    // 0x1424c3de9: add r13, r9
    r13 = v7849;

    // 0x1424c3dec: add r13, rdx
    r13 = v7857;

    // 0x1424c3def: add r13, r10
    r13 = v7865;

    // 0x1424c3dfc: add rax, r13
    rax = t317;

    // 0x1424c3dff: add rax, qword ptr [rbp - 0x78]
    rax = t318;

    // 0x1424c3e03: mov r12, r14
    r12 = v6593;

    // 0x1424c3e0d: pop rbp
    rbp = v2057;

    // 0x140455854: mov rsp, r12
    rsp = v7899;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6585;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6692;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6904;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6982;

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
    rax = v7122;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7146;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7170;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t319;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7550;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140455864: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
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
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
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

    // 0x140454b5b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b179cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b179dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b179f2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1424c2d5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424c2d8d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48f26791e05f2e85;

    // 0x1424c2da0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48f26791e05f2e86;

    // 0x1424c2da7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x1424c2dbd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1424c2e4c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t404;
    *(uint8_t*)0x7fff001fedae = t405;
    *(uint8_t*)0x7fff001fedad = t406;
    *(uint8_t*)0x7fff001fedac = t407;
    *(uint8_t*)0x7fff001fedab = t408;
    *(uint8_t*)0x7fff001fedaa = t409;
    *(uint8_t*)0x7fff001feda9 = t410;
    *(uint64_t*)0x7fff001feda8 = v2862;

    // 0x1424c2e94: imul ebx, edi, -0x37
    *(bytes<0>*)<sym> = t411;

    // 0x1424c2ec9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xb7;
    *(uint8_t*)0x7fff001fed6e = 0x69;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x1c;
    *(uint8_t*)0x7fff001fed6b = 0x21;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0x14;
    *(uint64_t*)0x7fff001fed68 = v3188;

    // 0x1424c2ed5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v3201;

    // 0x1424c2ede: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t419;
    *(uint8_t*)0x7fff001fecce = t420;
    *(uint8_t*)0x7fff001feccd = t421;
    *(uint8_t*)0x7fff001feccc = t422;
    *(uint8_t*)0x7fff001feccb = t423;
    *(uint8_t*)0x7fff001fecca = t424;
    *(uint8_t*)0x7fff001fecc9 = t425;
    *(uint64_t*)0x7fff001fecc8 = v3214;

    // 0x1424c2eed: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v3227;

    // 0x1424c2f04: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3242;

    // 0x1424c2f13: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t433;
    *(uint8_t*)0x7fff001fecc6 = t434;
    *(uint8_t*)0x7fff001fecc5 = t435;
    *(uint8_t*)0x7fff001fecc4 = t436;
    *(uint8_t*)0x7fff001fecc3 = t437;
    *(uint8_t*)0x7fff001fecc2 = t438;
    *(uint8_t*)0x7fff001fecc1 = t439;
    *(uint64_t*)0x7fff001fecc0 = v3255;

    // 0x1424c2f22: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3268;

    // 0x1424c2f31: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3281;

    // 0x1424c2f40: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t440;
    *(uint8_t*)0x7fff001fecae = t441;
    *(uint8_t*)0x7fff001fecad = t442;
    *(uint8_t*)0x7fff001fecac = t443;
    *(uint8_t*)0x7fff001fecab = t444;
    *(uint8_t*)0x7fff001fecaa = t445;
    *(uint8_t*)0x7fff001feca9 = t446;
    *(uint64_t*)0x7fff001feca8 = v3294;

    // 0x1424c2f70: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x1424c2f7b: and edx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x1424c2f7d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v3348;

    // 0x1424c2f8a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3368;

    // 0x1424c2f94: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t456;
    *(uint8_t*)0x7fff001fedbe = t457;
    *(uint8_t*)0x7fff001fedbd = t458;
    *(uint8_t*)0x7fff001fedbc = t459;
    *(uint8_t*)0x7fff001fedbb = t460;
    *(uint8_t*)0x7fff001fedba = t461;
    *(uint8_t*)0x7fff001fedb9 = t462;
    *(uint64_t*)0x7fff001fedb8 = v3125;

    // 0x1424c2f9c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t463;
    *(uint8_t*)0x7fff001fecf6 = t464;
    *(uint8_t*)0x7fff001fecf5 = t465;
    *(uint8_t*)0x7fff001fecf4 = t466;
    *(uint8_t*)0x7fff001fecf3 = t467;
    *(uint8_t*)0x7fff001fecf2 = t468;
    *(uint8_t*)0x7fff001fecf1 = t469;
    *(uint64_t*)0x7fff001fecf0 = v3399;

    // 0x1424c2fc6: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t470;
    *(uint8_t*)0x7fff001fecde = t471;
    *(uint8_t*)0x7fff001fecdd = t472;
    *(uint8_t*)0x7fff001fecdc = t473;
    *(uint8_t*)0x7fff001fecdb = t474;
    *(uint8_t*)0x7fff001fecda = t475;
    *(uint8_t*)0x7fff001fecd9 = t476;
    *(uint64_t*)0x7fff001fecd8 = v3428;

    // 0x1424c2fd1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t477;
    *(uint8_t*)0x7fff001fecee = t478;
    *(uint8_t*)0x7fff001feced = t479;
    *(uint8_t*)0x7fff001fecec = t480;
    *(uint8_t*)0x7fff001feceb = t481;
    *(uint8_t*)0x7fff001fecea = t482;
    *(uint8_t*)0x7fff001fece9 = t483;
    *(uint64_t*)0x7fff001fece8 = v3447;

    // 0x1424c2fdb: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t484;
    *(uint8_t*)0x7fff001fecfe = t485;
    *(uint8_t*)0x7fff001fecfd = t486;
    *(uint8_t*)0x7fff001fecfc = t487;
    *(uint8_t*)0x7fff001fecfb = t488;
    *(uint8_t*)0x7fff001fecfa = t489;
    *(uint8_t*)0x7fff001fecf9 = t490;
    *(uint64_t*)0x7fff001fecf8 = v3462;

    // 0x1424c2fe9: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t491;
    *(uint8_t*)0x7fff001fece6 = t492;
    *(uint8_t*)0x7fff001fece5 = t493;
    *(uint8_t*)0x7fff001fece4 = t494;
    *(uint8_t*)0x7fff001fece3 = t495;
    *(uint8_t*)0x7fff001fece2 = t496;
    *(uint8_t*)0x7fff001fece1 = t497;
    *(uint64_t*)0x7fff001fece0 = v3485;

    // 0x1424c2ff3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t498;
    *(uint8_t*)0x7fff001fecd6 = t499;
    *(uint8_t*)0x7fff001fecd5 = t500;
    *(uint8_t*)0x7fff001fecd4 = t501;
    *(uint8_t*)0x7fff001fecd3 = t502;
    *(uint8_t*)0x7fff001fecd2 = t503;
    *(uint8_t*)0x7fff001fecd1 = t504;
    *(uint64_t*)0x7fff001fecd0 = v3504;

    // 0x1424c301e: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x9a;

    // 0x1424c3040: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc8d89d6ee3b43d16;

    // 0x1424c304a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3607;

    // 0x1424c305a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf3425a25166bff2a;

    // 0x1424c3060: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3639;

    // 0x1424c3071: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf3425a25166bff29;

    // 0x1424c3078: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3669;

    // 0x1424c30a5: cmp r8, 0x24
    *(bytes<0>*)<sym> = t505;

    // 0x1424c30a9: adc esi, 0
    *(bytes<0>*)<sym> = t506;

    // 0x1424c30bd: movzx esi, word ptr [r8 + rsi]
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x1424c30f0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x16;
    *(uint8_t*)0x7fff001fee0e = 0x3f;
    *(uint8_t*)0x7fff001fee0d = 0x8f;
    *(uint8_t*)0x7fff001fee0c = 0x61;
    *(uint8_t*)0x7fff001fee0b = 0xde;
    *(uint8_t*)0x7fff001fee0a = 0xae;
    *(uint8_t*)0x7fff001fee09 = 0xa3;
    *(uint64_t*)0x7fff001fee08 = v3817;

    // 0x1424c310d: cmp rsi, 7
    *(bytes<0>*)<sym> = t509;

    // 0x1424c3115: cmp rsi, rax
    *(bytes<0>*)<sym> = t510;

    // 0x1424c3118: sbb r8d, 0
    *(bytes<0>*)<sym> = t511;

    // 0x1424c3126: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v3919;

    // 0x1424c3154: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3976;

    // 0x1424c315f: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1424c316f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4029;

    // 0x1424c3187: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xfd;
    *(uint64_t*)0x7fff001fedc0 = v4059;

    // 0x1424c3192: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1424c3198: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x1f;
    *(uint64_t*)0x7fff001fed00 = v3564;

    // 0x1424c31a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v4119;

    // 0x1424c31b7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4147;

    // 0x1424c31c5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x98;
    *(uint8_t*)0x7fff001fee06 = 0x5d;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0x80;
    *(uint8_t*)0x7fff001fee03 = 0xbb;
    *(uint8_t*)0x7fff001fee02 = 0xd8;
    *(uint8_t*)0x7fff001fee01 = 0x9a;
    *(uint64_t*)0x7fff001fee00 = v3597;

    // 0x1424c31cc: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3545;

    // 0x1424c31f7: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0xb8e6ec15;

    // 0x1424c31ff: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1424c320d: cmp r12, r14
    *(bytes<0>*)<sym> = 0x8;

    // 0x1424c32bc: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4480;

    // 0x1424c32ca: cmp rax, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c3307: cmp r15, rsi
    *(bytes<0>*)<sym> = v4387;

    // 0x1424c330d: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4418;

    // 0x1424c3328: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c335a: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xa8;
    *(uint8_t*)0x7fff001fed36 = 0x38;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x25;
    *(uint8_t*)0x7fff001fed33 = 0xb5;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0x7b;
    *(uint64_t*)0x7fff001fed30 = v4720;

    // 0x1424c33a4: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t519;
    *(uint8_t*)0x7fff001fed0e = t520;
    *(uint8_t*)0x7fff001fed0d = t521;
    *(uint8_t*)0x7fff001fed0c = t522;
    *(uint8_t*)0x7fff001fed0b = t523;
    *(uint8_t*)0x7fff001fed0a = t524;
    *(uint8_t*)0x7fff001fed09 = t525;
    *(uint64_t*)0x7fff001fed08 = v4828;

    // 0x1424c34a3: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x38;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0x25;
    *(uint8_t*)0x7fff001fed43 = 0xb5;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v5117;

    // 0x1424c3509: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t526;

    // 0x1424c350c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
    *(uint64_t*)0x7fff001fee20 = v5225;

    // 0x1424c351a: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t534;
    *(uint8_t*)0x7fff001fed26 = t535;
    *(uint8_t*)0x7fff001fed25 = t536;
    *(uint8_t*)0x7fff001fed24 = t537;
    *(uint8_t*)0x7fff001fed23 = t538;
    *(uint8_t*)0x7fff001fed22 = t539;
    *(uint8_t*)0x7fff001fed21 = t540;
    *(uint64_t*)0x7fff001fed20 = v5254;

    // 0x1424c35a5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x1424c35be: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5452;

    // 0x1424c35d6: cmp rdx, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x1424c35dd: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t542;
    *(uint8_t*)0x7fff001fee2c = t542;

    // 0x1424c361d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x1424c3624: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t544;
    *(uint8_t*)0x7fff001fee2d = t544;

    // 0x1424c3665: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001fed57 = t545;
    *(uint8_t*)0x7fff001fed56 = t546;
    *(uint8_t*)0x7fff001fed55 = t547;
    *(uint8_t*)0x7fff001fed54 = t548;
    *(uint8_t*)0x7fff001fed53 = t549;
    *(uint8_t*)0x7fff001fed52 = t550;
    *(uint8_t*)0x7fff001fed51 = t551;
    *(uint64_t*)0x7fff001fed50 = v5612;

    // 0x1424c367d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x1424c3684: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t553;
    *(uint8_t*)0x7fff001fee2e = t553;

    // 0x1424c36bb: movdqu xmm0, xmmword ptr [rcx + r8]
    *(bytes<0>*)<sym> = t554;

    // 0x1424c36cb: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t555;
    *(uint8_t*)0x7fff001fed2e = t556;
    *(uint8_t*)0x7fff001fed2d = t557;
    *(uint8_t*)0x7fff001fed2c = t558;
    *(uint8_t*)0x7fff001fed2b = t559;
    *(uint8_t*)0x7fff001fed2a = t560;
    *(uint8_t*)0x7fff001fed29 = t561;
    *(uint64_t*)0x7fff001fed28 = v5719;

    // 0x1424c3744: mov ecx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x1424c374d: movzx eax, cl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1424c3753: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5890;

    // 0x1424c377b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5943;

    // 0x1424c3793: cmp rdi, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x1424c37cd: movdqu xmmword ptr [r14 + rcx], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = v5617;
    *(uint8_t*)0x7fff001fed56 = v5618;
    *(uint8_t*)0x7fff001fed55 = v5619;
    *(uint8_t*)0x7fff001fed54 = v5620;
    *(uint8_t*)0x7fff001fed53 = v5621;
    *(uint8_t*)0x7fff001fed52 = v5622;
    *(uint8_t*)0x7fff001fed51 = v5623;
    *(uint128_t*)0x7fff001fed50 = v5705;

    // 0x1424c37df: mov dword ptr [r14 + rcx], r15d
    *(uint8_t*)0x7fff001fed53 = 0xb8;
    *(uint8_t*)0x7fff001fed52 = 0xe6;
    *(uint8_t*)0x7fff001fed51 = 0xec;
    *(uint32_t*)0x7fff001fed50 = 0xb8e6ec15;

    // 0x1424c37f7: cmp rdi, rax
    *(bytes<0>*)<sym> = t566;

    // 0x1424c3832: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xa8;
    *(uint8_t*)0x7fff001ff00e = 0x38;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0x25;
    *(uint8_t*)0x7fff001ff00b = 0xb5;
    *(uint8_t*)0x7fff001ff00a = 0xff;
    *(uint8_t*)0x7fff001ff009 = 0x7b;
    *(uint64_t*)0x7fff001ff008 = v6135;

    // 0x1424c384a: cmp rdi, rax
    *(bytes<0>*)<sym> = t567;

    // 0x1424c3864: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t568;
    *(uint8_t*)0x7fff001fede6 = t569;
    *(uint8_t*)0x7fff001fede5 = t570;
    *(uint8_t*)0x7fff001fede4 = t571;
    *(uint8_t*)0x7fff001fede3 = t572;
    *(uint8_t*)0x7fff001fede2 = t573;
    *(uint8_t*)0x7fff001fede1 = t574;
    *(uint64_t*)0x7fff001fede0 = v6186;

    // 0x1424c38c5: mov ecx, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x1424c38cd: movzx edi, cl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x1424c38ea: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t578;
    *(uint8_t*)0x7fff001fedbe = t579;
    *(uint8_t*)0x7fff001fedbd = t580;
    *(uint8_t*)0x7fff001fedbc = t581;
    *(uint8_t*)0x7fff001fedbb = t582;
    *(uint8_t*)0x7fff001fedba = t583;
    *(uint8_t*)0x7fff001fedb9 = t584;
    *(uint64_t*)0x7fff001fedb8 = v6363;

    // 0x1424c3922: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6423;

    // 0x1424c3935: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t531;
    *(uint8_t*)0x7fff001fedd2 = t532;
    *(uint8_t*)0x7fff001fedd1 = t533;
    *(uint64_t*)0x7fff001fedd0 = v6456;

    // 0x1424c3982: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6563;

    // 0x1424c3994: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t589;
    *(uint8_t*)0x7fff001fee46 = t590;
    *(uint8_t*)0x7fff001fee45 = t591;
    *(uint8_t*)0x7fff001fee44 = t592;
    *(uint8_t*)0x7fff001fee43 = t593;
    *(uint8_t*)0x7fff001fee42 = t594;
    *(uint8_t*)0x7fff001fee41 = t595;
    *(uint64_t*)0x7fff001fee40 = v6371;

    // 0x1424c3997: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t596;
    *(uint8_t*)0x7fff001fee4e = t597;
    *(uint8_t*)0x7fff001fee4d = t598;
    *(uint8_t*)0x7fff001fee4c = t599;
    *(uint8_t*)0x7fff001fee4b = t600;
    *(uint8_t*)0x7fff001fee4a = t601;
    *(uint8_t*)0x7fff001fee49 = t602;
    *(uint64_t*)0x7fff001fee48 = v6585;

    // 0x1424c39e9: mov qword ptr [r14 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t603;
    *(uint8_t*)0x7fff001fee76 = t604;
    *(uint8_t*)0x7fff001fee75 = t605;
    *(uint8_t*)0x7fff001fee74 = t606;
    *(uint8_t*)0x7fff001fee73 = t607;
    *(uint8_t*)0x7fff001fee72 = t608;
    *(uint8_t*)0x7fff001fee71 = t609;
    *(uint64_t*)0x7fff001fee70 = v6692;

    // 0x1424c3a38: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1424c3a84: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6504;

    // 0x1424c3a8f: mov qword ptr [r14 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t610;
    *(uint8_t*)0x7fff001fee96 = t611;
    *(uint8_t*)0x7fff001fee95 = t612;
    *(uint8_t*)0x7fff001fee94 = t613;
    *(uint8_t*)0x7fff001fee93 = t614;
    *(uint8_t*)0x7fff001fee92 = t615;
    *(uint8_t*)0x7fff001fee91 = t616;
    *(uint64_t*)0x7fff001fee90 = v6904;

    // 0x1424c3ad9: mov qword ptr [r14 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t617;
    *(uint8_t*)0x7fff001feece = t618;
    *(uint8_t*)0x7fff001feecd = t619;
    *(uint8_t*)0x7fff001feecc = t620;
    *(uint8_t*)0x7fff001feecb = t621;
    *(uint8_t*)0x7fff001feeca = t622;
    *(uint8_t*)0x7fff001feec9 = t623;
    *(uint64_t*)0x7fff001feec8 = v6982;

    // 0x1424c3aff: mov qword ptr [r14 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t624;
    *(uint8_t*)0x7fff001feeee = t625;
    *(uint8_t*)0x7fff001feeed = t626;
    *(uint8_t*)0x7fff001feeec = t627;
    *(uint8_t*)0x7fff001feeeb = t628;
    *(uint8_t*)0x7fff001feeea = t629;
    *(uint8_t*)0x7fff001feee9 = t630;
    *(uint64_t*)0x7fff001feee8 = v7013;

    // 0x1424c3b94: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t631;

    // 0x1424c3bb7: mov qword ptr [r14 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t632;
    *(uint8_t*)0x7fff001fef36 = t633;
    *(uint8_t*)0x7fff001fef35 = t634;
    *(uint8_t*)0x7fff001fef34 = t635;
    *(uint8_t*)0x7fff001fef33 = t636;
    *(uint8_t*)0x7fff001fef32 = t637;
    *(uint8_t*)0x7fff001fef31 = t638;
    *(uint64_t*)0x7fff001fef30 = v7122;

    // 0x1424c3bc7: movzx edx, dl
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x1424c3bd9: mov r12d, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x1424c3bea: movzx r12d, r12b
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1424c3c10: mov qword ptr [r14 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t644;
    *(uint8_t*)0x7fff001fef96 = t645;
    *(uint8_t*)0x7fff001fef95 = t646;
    *(uint8_t*)0x7fff001fef94 = t647;
    *(uint8_t*)0x7fff001fef93 = t648;
    *(uint8_t*)0x7fff001fef92 = t649;
    *(uint8_t*)0x7fff001fef91 = t650;
    *(uint64_t*)0x7fff001fef90 = v7146;

    // 0x1424c3c24: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t651;
    *(uint8_t*)0x7fff001fef9e = t652;
    *(uint8_t*)0x7fff001fef9d = t653;
    *(uint8_t*)0x7fff001fef9c = t654;
    *(uint8_t*)0x7fff001fef9b = t655;
    *(uint8_t*)0x7fff001fef9a = t656;
    *(uint8_t*)0x7fff001fef99 = t657;
    *(uint64_t*)0x7fff001fef98 = v7170;

    // 0x1424c3c2b: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t658;
    *(uint8_t*)0x7fff001fefa6 = t659;
    *(uint8_t*)0x7fff001fefa5 = t660;
    *(uint8_t*)0x7fff001fefa4 = t661;
    *(uint8_t*)0x7fff001fefa3 = t662;
    *(uint8_t*)0x7fff001fefa2 = t663;
    *(uint8_t*)0x7fff001fefa1 = t664;
    *(uint64_t*)0x7fff001fefa0 = v7349;

    // 0x1424c3c32: mov qword ptr [r14 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t665;
    *(uint8_t*)0x7fff001fefae = t666;
    *(uint8_t*)0x7fff001fefad = t667;
    *(uint8_t*)0x7fff001fefac = t668;
    *(uint8_t*)0x7fff001fefab = t669;
    *(uint8_t*)0x7fff001fefaa = t670;
    *(uint8_t*)0x7fff001fefa9 = t671;
    *(uint64_t*)0x7fff001fefa8 = v7357;

    // 0x1424c3ccb: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v7550;

    // 0x1424c3d48: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v7673;

    // 0x1424c3d63: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t686;
    *(uint8_t*)0x7fff001fefe6 = t687;
    *(uint8_t*)0x7fff001fefe5 = t688;
    *(uint8_t*)0x7fff001fefe4 = t689;
    *(uint8_t*)0x7fff001fefe3 = t690;
    *(uint8_t*)0x7fff001fefe2 = t691;
    *(uint8_t*)0x7fff001fefe1 = t692;
    *(uint64_t*)0x7fff001fefe0 = v7702;

    // 0x140455857: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x14045585c;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t693;

    // 0x140455864: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x140455868;

    // 0xa838a025b5ff7b11: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t694;
    *(uint8_t*)0xa838a025b5ff7b11 = t694;

    // 0xa838a025b5ff7b13: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t695;
    *(uint8_t*)0xa838a025b5ff7b11 = t695;

    // 0xa838a025b5ff7b15: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t696;
    *(uint8_t*)0xa838a025b5ff7b11 = t696;

    // 0xa838a025b5ff7b17: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t697;
    *(uint8_t*)0xa838a025b5ff7b11 = t697;

    // 0xa838a025b5ff7b19: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t698;
    *(uint8_t*)0xa838a025b5ff7b11 = t698;

    // 0xa838a025b5ff7b1b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t699;
    *(uint8_t*)0xa838a025b5ff7b11 = t699;

    // 0xa838a025b5ff7b1d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t700;
    *(uint8_t*)0xa838a025b5ff7b11 = t700;

    // 0xa838a025b5ff7b1f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t701;
    *(uint8_t*)0xa838a025b5ff7b11 = t701;

    // 0xa838a025b5ff7b21: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t702;
    *(uint8_t*)0xa838a025b5ff7b11 = t702;

    // 0xa838a025b5ff7b23: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t703;
    *(uint8_t*)0xa838a025b5ff7b11 = t703;

    // 0xa838a025b5ff7b25: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t704;
    *(uint8_t*)0xa838a025b5ff7b11 = t704;

    // 0xa838a025b5ff7b27: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t705;
    *(uint8_t*)0xa838a025b5ff7b11 = t705;

    // 0xa838a025b5ff7b29: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t706;
    *(uint8_t*)0xa838a025b5ff7b11 = t706;

    // 0xa838a025b5ff7b2b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t707;
    *(uint8_t*)0xa838a025b5ff7b11 = t707;

    // 0xa838a025b5ff7b2d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t708;
    *(uint8_t*)0xa838a025b5ff7b11 = t708;

    // 0xa838a025b5ff7b2f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t709;
    *(uint8_t*)0xa838a025b5ff7b11 = t709;

    // 0xa838a025b5ff7b31: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t710;
    *(uint8_t*)0xa838a025b5ff7b11 = t710;

    // 0xa838a025b5ff7b33: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t711;
    *(uint8_t*)0xa838a025b5ff7b11 = t711;

    // 0xa838a025b5ff7b35: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t712;
    *(uint8_t*)0xa838a025b5ff7b11 = t712;

    // 0xa838a025b5ff7b37: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t713;
    *(uint8_t*)0xa838a025b5ff7b11 = t713;

    // 0xa838a025b5ff7b39: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t714;
    *(uint8_t*)0xa838a025b5ff7b11 = t714;

    // 0xa838a025b5ff7b3b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t715;
    *(uint8_t*)0xa838a025b5ff7b11 = t715;

    // 0xa838a025b5ff7b3d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t716;
    *(uint8_t*)0xa838a025b5ff7b11 = t716;

    // 0xa838a025b5ff7b3f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t717;
    *(uint8_t*)0xa838a025b5ff7b11 = t717;

    // 0xa838a025b5ff7b41: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t718;
    *(uint8_t*)0xa838a025b5ff7b11 = t718;

    // 0xa838a025b5ff7b43: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t719;
    *(uint8_t*)0xa838a025b5ff7b11 = t719;

    // 0xa838a025b5ff7b45: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t720;
    *(uint8_t*)0xa838a025b5ff7b11 = t720;

    // 0xa838a025b5ff7b47: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t721;
    *(uint8_t*)0xa838a025b5ff7b11 = t721;

    // 0xa838a025b5ff7b49: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t722;
    *(uint8_t*)0xa838a025b5ff7b11 = t722;

    // 0xa838a025b5ff7b4b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t723;
    *(uint8_t*)0xa838a025b5ff7b11 = t723;

    // 0xa838a025b5ff7b4d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t724;
    *(uint8_t*)0xa838a025b5ff7b11 = t724;

    // 0xa838a025b5ff7b4f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t725;
    *(uint8_t*)0xa838a025b5ff7b11 = t725;

    // 0xa838a025b5ff7b51: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t726;
    *(uint8_t*)0xa838a025b5ff7b11 = t726;

    // 0xa838a025b5ff7b53: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t727;
    *(uint8_t*)0xa838a025b5ff7b11 = t727;

    // 0xa838a025b5ff7b55: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t728;
    *(uint8_t*)0xa838a025b5ff7b11 = t728;

    // 0xa838a025b5ff7b57: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t729;
    *(uint8_t*)0xa838a025b5ff7b11 = t729;

    // 0xa838a025b5ff7b59: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t730;
    *(uint8_t*)0xa838a025b5ff7b11 = t730;

    // 0xa838a025b5ff7b5b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t731;
    *(uint8_t*)0xa838a025b5ff7b11 = t731;

    // 0xa838a025b5ff7b5d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t732;
    *(uint8_t*)0xa838a025b5ff7b11 = t732;

    // 0xa838a025b5ff7b5f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t733;
    *(uint8_t*)0xa838a025b5ff7b11 = t733;

    // 0xa838a025b5ff7b61: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t734;
    *(uint8_t*)0xa838a025b5ff7b11 = t734;

    // 0xa838a025b5ff7b63: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t735;
    *(uint8_t*)0xa838a025b5ff7b11 = t735;

    // 0xa838a025b5ff7b65: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t736;
    *(uint8_t*)0xa838a025b5ff7b11 = t736;
```
