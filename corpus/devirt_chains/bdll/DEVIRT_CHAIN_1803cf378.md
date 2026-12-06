# Devirtualized pseudocode — chain bdll_1803cf378

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cf378` |
| seed | `0x34589fab1f6750fc` |
| insns_emulated | `4000` |
| expected_insns | `1897` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2d693c433287204f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1830 |
| raw mem_writes | 5477 |
| stmts after lifting | 3405 |
| constant-only writes before fold | 1797 |
| constant-only writes after fold  | 1797 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 1120 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.75 |

## Final register state (meta.final_regs)

```
   rax = 0x2d693c43328710c1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x2d693c4332872051
```

## CSE common sub-expressions

```
    t1 = (v2792 + v2794)
    t2 = zext<?>(v2798)
    t3 = zext<?>(v2803)
    t4 = (v2808 >> 0x23)
    t5 = (v2796 & v2841)
    t6 = zext<?>(v2858)
    t7 = (v2859 << 0x23)
    t8 = (v2880 | v2843)
    t9 = zext<?>(v2969)
   t10 = zext<?>(v2984)
   t11 = (v2806 >> 0x1a)
   t12 = zext<?>(v2999)
   t13 = zext<?>(v3013)
   t14 = concat(0x0, ((v3037 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3045)
   t16 = (v3048 << 0x1a)
   t17 = (v2985 | v3050)
   t18 = (v3064 >> 0x34)
   t19 = concat(0x0, ((v3098 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3102)
   t21 = zext<?>(v3110)
   t22 = (v3111 << 0x34)
   t23 = (v3057 & v3126)
   t24 = (v3128 - v2887)
   t25 = (v3135 + v3119)
   t26 = (v4244 & v2048)
   t27 = zext<?>(v4399)
   t28 = zext<?>(v4404)
   t29 = zext<?>(v4422)
   t30 = zext<?>(v4425)
   t31 = (v4426 << 0x1a)
   t32 = (v4405 | v4436)
   t33 = zext<?>(v4450)
   t34 = zext<?>(v4470)
   t35 = concat(extract<63:16>(v4471), (extract<15:0>(v4468) + zext<?>(v4462)))
   t36 = zext<?>(v4482)
   t37 = (v4483 << 0x34)
   t38 = (v4443 & v3897)
   t39 = (v4492 - v4499)
   t40 = (v4501 + v4485)
   t41 = zext<?>(v4523)
   t42 = zext<?>(v4526)
   t43 = concat(0x0, ((v4543 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4551)
   t45 = (v4554 << 0x1a)
   t46 = (v4527 | v4556)
   t47 = concat(0x0, ((v4582 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4586)
   t49 = zext<?>(v4594)
   t50 = (v4595 << 0x34)
   t51 = (v4563 & v3897)
   t52 = (v4610 | v4603)
   t53 = zext<?>(v4643)
   t54 = (v4656 >> 0x19)
   t55 = (v4681 - v4617)
   t56 = (v4617 - v4499)
   t57 = zext<?>(v4710)
   t58 = zext<?>(v4718)
   t59 = (v4746 >> 0x1a)
   t60 = zext<?>(v4766)
   t61 = concat(0x0, (((~(v4784) & ~(v4788)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4809)
   t63 = (v4828 << 0x1a)
   t64 = (v4719 | v4838)
   t65 = (v4852 >> 0x33)
   t66 = zext<?>(v4879)
   t67 = zext<?>(v4887)
   t68 = (v4895 >> 0x34)
   t69 = concat(0x0, (((~(v4920) & ~(v4924)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4928)
   t71 = concat(0x0, ((v4949 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4953)
   t73 = zext<?>(v4961)
   t74 = zext<?>(v5040)
   t75 = zext<?>(v5049)
   t76 = (v5058 << 0x34)
   t77 = (v5075 & v5077)
   t78 = (v5079 | v5068)
   t79 = (v5104 & v5106)
   t80 = (v5108 * 0x685e4f6)
   t81 = (v5119 << 0x1c)
   t82 = (v5086 >> 0x1c)
   t83 = (v5128 & v5106)
   t84 = (v5135 * 0xec2979d)
   t85 = (v5146 << 0x1c)
   t86 = (v5108 * 0xec2979d)
   t87 = (v5148 + v5155)
   t88 = (v5159 + v5121)
   t89 = zext<?>(v5179)
   t90 = (v5167 & v5187)
   t91 = (v5169 & v5187)
   t92 = zext<?>(v5203)
   t93 = zext<?>(v5208)
   t94 = zext<?>(v5213)
   t95 = zext<?>(v5221)
   t96 = (v5115 >> 0x1c)
   t97 = (v5142 >> 0x1c)
   t98 = concat(0x0, (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v5266) & ~(v5270)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5274)
  t101 = zext<?>(v5283)
  t102 = zext<?>(v5292)
  t103 = zext<?>(v5301)
  t104 = zext<?>(v5310)
  t105 = zext<?>(v5321)
  t106 = (v5322 << 0x38)
  t107 = (v5330 | v5196)
  t108 = (v5346 ^ v5344)
  t109 = (v5350 * v5344)
  t110 = (v5361 >> 0x3c)
  t111 = (v5370 >> 0x20)
  t112 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
  t113 = (v5388 ^ v5386)
  t114 = (v5390 * v5386)
  t115 = (v5401 >> 0x3c)
  t116 = (v5410 >> 0x20)
  t117 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t118 = (v5379 ^ v5357)
  t119 = (v5426 * v5344)
  t120 = (v5419 ^ v5397)
  t121 = (v5437 * v5386)
  t122 = (v5433 ^ v5444)
  t123 = (v5455 ^ v5448)
  t124 = (v5477 ^ v5464)
  t125 = (v5479 * v5464)
  t126 = (v5490 >> 0x3c)
  t127 = (v5499 >> 0x20)
  t128 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t129 = (v5508 ^ v5486)
  t130 = (v5515 * v5464)
  t131 = (v5522 ^ v5444)
  t132 = (v5544 ^ v5526)
  t133 = (v5546 | v5457)
  t134 = concat(0x0, ((v5565 == 1) ? 0x1 : 0x0))
  t135 = (v5571 ^ v5569)
  t136 = (v5573 * v5569)
  t137 = (v5584 >> 0x3c)
  t138 = (v5593 >> 0x20)
  t139 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
  t140 = (v5602 ^ v5580)
  t141 = (v5609 * v5569)
  t142 = (v5616 ^ v5444)
  t143 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5641)
  t145 = (v4683 * v5642)
  t146 = (v5649 + v4691)
  t147 = zext<?>(v5682)
  t148 = zext<?>(v5687)
  t149 = zext<?>(v5705)
  t150 = zext<?>(v5708)
  t151 = (v5709 << 0x1a)
  t152 = (v5688 | v5719)
  t153 = zext<?>(v5733)
  t154 = zext<?>(v5751)
  t155 = concat(extract<63:16>(v5752), (extract<15:0>(v5749) + zext<?>(v5743)))
  t156 = zext<?>(v5763)
  t157 = (v5764 << 0x34)
  t158 = (v5726 & v5077)
  t159 = (v5773 | v5766)
  t160 = (v5895 - v5780)
  t161 = (v5780 - v5787)
  t162 = (v5908 * v6354)
  t163 = (v6372 + v5916)
  t164 = zext<?>(v6390)
  t165 = zext<?>(v6395)
  t166 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6420)
  t168 = (v6423 << 0x1a)
  t169 = (v6396 | v6425)
  t170 = concat(0x0, ((v6451 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6455)
  t172 = zext<?>(v6463)
  t173 = (v6464 << 0x34)
  t174 = (v6432 & v6479)
  t175 = (v6481 | v6472)
  t176 = zext<?>(v6518)
  t177 = (v6533 >> 0x19)
  t178 = (v6558 - v6488)
  t179 = (v6488 - v6495)
  t180 = zext<?>(v6587)
  t181 = zext<?>(v6592)
  t182 = zext<?>(v6600)
  t183 = zext<?>(v6608)
  t184 = (v6627 >> 0x1a)
  t185 = zext<?>(v6638)
  t186 = zext<?>(v6641)
  t187 = concat(0x0, (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6683)
  t189 = (v6702 << 0x1a)
  t190 = (v6609 | v6712)
  t191 = (v6726 >> 0x33)
  t192 = zext<?>(v6755)
  t193 = zext<?>(v6763)
  t194 = (v6728 >> 0x34)
  t195 = concat(0x0, (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6802)
  t197 = concat(0x0, ((v6823 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6827)
  t199 = zext<?>(v6835)
  t200 = zext<?>(v6914)
  t201 = zext<?>(v6923)
  t202 = (v6932 << 0x34)
  t203 = (v6719 & v6949)
  t204 = (v6951 | v6942)
  t205 = zext<?>(v6967)
  t206 = (v6975 & v6990)
  t207 = zext<?>(v6999)
  t208 = zext<?>(v7007)
  t209 = zext<?>(v7012)
  t210 = zext<?>(v7017)
  t211 = (v6977 >> 0x1c)
  t212 = (v7026 & v6990)
  t213 = zext<?>(v7040)
  t214 = zext<?>(v7045)
  t215 = (v6992 * 0x515645a)
  t216 = (v7054 >> 0x1c)
  t217 = zext<?>(v7067)
  t218 = (v7033 * 0xe8e82a5)
  t219 = (v7076 >> 0x1c)
  t220 = zext<?>(v7089)
  t221 = (v6992 * 0xe8e82a5)
  t222 = (v7080 << 0x1c)
  t223 = (v7102 + v7098)
  t224 = (v7058 << 0x1c)
  t225 = (v7117 + v7109)
  t226 = (v7109 & v7132)
  t227 = (v7124 & v7132)
  t228 = concat(0x0, (((~(v7157) & ~(v7161)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7165)
  t230 = concat(0x0, (((~(v7183) & ~(v7187)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7191)
  t232 = (v7192 << 0x38)
  t233 = (v7200 | v7141)
  t234 = (v7216 ^ v7214)
  t235 = (v7220 * v7214)
  t236 = (v7231 >> 0x3c)
  t237 = (v7240 >> 0x20)
  t238 = (v7242 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t239 = (v7249 ^ v7227)
  t240 = (v7256 * v7214)
  t241 = (v7269 ^ v7267)
  t242 = (v7271 * v7267)
  t243 = (v7282 >> 0x3c)
  t244 = (v7291 >> 0x20)
  t245 = (v7293 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
  t246 = (v7300 ^ v7278)
  t247 = (v7307 * v7267)
  t248 = (v7263 ^ v7314)
  t249 = (v7327 ^ v7318)
  t250 = (v7338 ^ v7336)
  t251 = (v7353 * v7336)
  t252 = (v7364 >> 0x3c)
  t253 = (v7373 >> 0x20)
  t254 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t255 = (v7382 ^ v7360)
  t256 = (v7389 * v7336)
  t257 = (v7396 ^ v7325)
  t258 = (v7418 ^ v7400)
  t259 = (v7420 | v7329)
  t260 = concat(0x0, ((v7439 == 1) ? 0x1 : 0x0))
  t261 = (v7445 ^ v7443)
  t262 = (v7447 * v7443)
  t263 = (v7458 >> 0x3c)
  t264 = (v7467 >> 0x20)
  t265 = (v7469 >> (zext<64>(extract<7:0>(v7460)) & 0x3f))
  t266 = (v7476 ^ v7454)
  t267 = (v7483 * v7443)
  t268 = (v7490 ^ v7325)
  t269 = concat(0x0, ((v7509 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v7515)
  t271 = zext<?>(v7536)
  t272 = (v7555 * v7537)
  t273 = (v7557 + v6579)
  t274 = (v7579 + 0x10)
  t275 = (v7581 & v7589)
  t276 = zext<?>(v7608)
  t277 = (v7609 << 0x23)
  t278 = (v7617 | v7591)
  t279 = zext<?>(v7646)
  t280 = zext<?>(v7651)
  t281 = concat(0x0, ((v7668 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v7678)
  t283 = (v7687 << 0x1a)
  t284 = (v7652 | v7689)
  t285 = concat(0x0, ((v7715 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v7719)
  t287 = zext<?>(v7727)
  t288 = (v7728 << 0x34)
  t289 = (v7696 & v6949)
  t290 = (v7743 | v7736)
  t291 = (v7750 - v7631)
  t292 = (v8737 * (v5895 - v7750))
  t293 = (v8746 + v7830)
  t294 = (v8963 ^ v8961)
  t295 = (v8965 * v8961)
  t296 = (v8976 >> 0x3c)
  t297 = (v8985 >> 0x20)
  t298 = (v8987 >> (zext<64>(extract<7:0>(v8978)) & 0x3f))
  t299 = (v8994 ^ v8972)
  t300 = (v9011 * v8961)
  t301 = (v9018 ^ v7325)
  t302 = (v9100 + v9092)
  t303 = (v9783 ^ v9779)
  t304 = (v9785 * v9779)
  t305 = (v9796 >> 0x3c)
  t306 = (v9805 >> 0x20)
  t307 = (v9807 >> (zext<64>(extract<7:0>(v9798)) & 0x3f))
  t308 = (v9814 ^ v9792)
  t309 = (v9821 * v9779)
  t310 = (v9828 ^ v5444)
  t311 = (v9877 + v9869)
  t312 = (v9969 - v9971)
  t313 = (v9962 - v10023)
  t314 = (v10039 + v10031)
  t315 = (v10179 - v10160)
  t316 = (v9781 ^ v10191)
  t317 = (v10195 * v10191)
  t318 = (v10206 >> 0x3c)
  t319 = (v10215 >> 0x20)
  t320 = (v10217 >> (zext<64>(extract<7:0>(v10208)) & 0x3f))
  t321 = (v10231 + v10183)
  t322 = (v10193 ^ v10241)
  t323 = (v10243 * v10241)
  t324 = (v10254 >> 0x3c)
  t325 = (v10263 >> 0x20)
  t326 = (v10265 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t327 = (v10224 ^ v10202)
  t328 = (v10279 * v10191)
  t329 = (v10272 ^ v10250)
  t330 = (v10290 * v10241)
  t331 = (v10297 ^ v10286)
  t332 = (v10308 ^ v10301)
  t333 = (v10310 * v10177)
  t334 = (v10317 - v10160)
  t335 = (v10341 + v10333)
  t336 = (v11270 * v11278)
  t337 = (v11280 - v11284)
  t338 = (v11432 - v11340)
  t339 = (v11444 + v11436)
  t340 = (v11458 ^ v11454)
  t341 = (v11460 * v11454)
  t342 = (v11471 >> 0x3c)
  t343 = (v11480 >> 0x20)
  t344 = (v11482 >> (zext<64>(extract<7:0>(v11473)) & 0x3f))
  t345 = (v11489 ^ v11467)
  t346 = (v11496 * v11454)
  t347 = (v11509 ^ v11507)
  t348 = (v11511 * v11507)
  t349 = (v11522 >> 0x3c)
  t350 = (v11518 >> 0x20)
  t351 = (v11533 >> (zext<64>(extract<7:0>(v11526)) & 0x3f))
  t352 = (v11540 ^ v11524)
  t353 = (v11547 * v11507)
  t354 = (v11554 ^ v11503)
  t355 = (v11565 ^ v11558)
  t356 = (v11567 * v11278)
  t357 = (v11580 - v11340)
  t358 = (v11600 + v11592)
  t359 = (v11428 - v11340)
  t360 = (v11640 + v11632)
  t361 = (v11665 - v11340)
  t362 = (v11701 + v11693)
  t363 = (v11711 ^ v10301)
  t364 = (v11713 * v11278)
  t365 = (v11720 - v11340)
  t366 = (v11802 + v11794)
  t367 = (v11863 + v11855)
  t368 = (v11989 + v11981)
  t369 = (v12092 * v12094)
  t370 = (v12100 * v12094)
  t371 = (v12096 - v12106)
  t372 = (v12102 - v12106)
  t373 = (v12106 * v12090)
  t374 = (v12195 * v12197)
  t375 = (v12203 * v12197)
  t376 = (v12199 - v12215)
  t377 = (v12205 - v12215)
  t378 = (v12919 * v12917)
  t379 = (v12925 >> 0x20)
  t380 = (v12934 >> 0x3c)
  t381 = (v12927 >> (zext<64>(extract<7:0>(v12936)) & 0x3f))
  t382 = (v12943 ^ v12921)
  t383 = (v12950 * v12917)
  t384 = (v12957 ^ v12909)
  t385 = (v12968 * v12961)
  t386 = -(v12970)
  t387 = (v12986 * v12961)
  t388 = -(v12988)
  t389 = (v12911 * v12961)
  t390 = -(v13004)
  t391 = (v13020 * v12961)
  t392 = (v13026 ^ v12909)
  t393 = (v13028 ^ v13022)
  t394 = (v12913 * v12961)
  t395 = (v13046 - v13042)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2048)
  t418 = extract<55:48>(v2048)
  t419 = extract<47:40>(v2048)
  t420 = extract<39:32>(v2048)
  t421 = extract<31:24>(v2048)
  t422 = extract<23:16>(v2048)
  t423 = extract<15:8>(v2048)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2051)
  t446 = extract<55:48>(v2051)
  t447 = extract<47:40>(v2051)
  t448 = extract<39:32>(v2051)
  t449 = extract<31:24>(v2051)
  t450 = extract<23:16>(v2051)
  t451 = extract<15:8>(v2051)
  t452 = extract<63:56>(v2247)
  t453 = extract<55:48>(v2247)
  t454 = extract<47:40>(v2247)
  t455 = extract<39:32>(v2247)
  t456 = extract<31:24>(v2247)
  t457 = extract<23:16>(v2247)
  t458 = extract<15:8>(v2247)
  t459 = extract<63:56>(v2058)
  t460 = extract<55:48>(v2058)
  t461 = extract<47:40>(v2058)
  t462 = extract<39:32>(v2058)
  t463 = extract<31:24>(v2058)
  t464 = extract<23:16>(v2058)
  t465 = extract<15:8>(v2058)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2057)
  t474 = extract<55:48>(v2057)
  t475 = extract<47:40>(v2057)
  t476 = extract<39:32>(v2057)
  t477 = extract<31:24>(v2057)
  t478 = extract<23:16>(v2057)
  t479 = extract<15:8>(v2057)
  t480 = extract<31:0>(v2792)
  t481 = extract<31:0>((v2792 + v2801))
  t482 = extract<63:56>(v2792)
  t483 = extract<55:48>(v2792)
  t484 = extract<47:40>(v2792)
  t485 = extract<39:32>(v2792)
  t486 = extract<31:24>(v2792)
  t487 = extract<23:16>(v2792)
  t488 = extract<15:8>(v2792)
  t489 = extract<63:56>(v2823)
  t490 = extract<55:48>(v2823)
  t491 = extract<47:40>(v2823)
  t492 = extract<39:32>(v2823)
  t493 = extract<31:24>(v2823)
  t494 = extract<23:16>(v2823)
  t495 = extract<15:8>(v2823)
  t496 = (v2843 - v2794)
  t497 = (extract<31:0>(v2823) + zext<?>(v2852))
  t498 = extract<63:56>(v2887)
  t499 = extract<55:48>(v2887)
  t500 = extract<47:40>(v2887)
  t501 = extract<39:32>(v2887)
  t502 = extract<31:24>(v2887)
  t503 = extract<23:16>(v2887)
  t504 = extract<15:8>(v2887)
  t505 = (v2798 & 0x3ffffff)
  t506 = extract<31:24>(v2969)
  t507 = extract<23:16>(v2969)
  t508 = extract<15:8>(v2969)
  t509 = (v2803 & 0x3ffffff)
  t510 = extract<31:0>(v2992)
  t511 = extract<63:56>(v2992)
  t512 = extract<55:48>(v2992)
  t513 = extract<47:40>(v2992)
  t514 = extract<39:32>(v2992)
  t515 = extract<31:24>(v2992)
  t516 = extract<23:16>(v2992)
  t517 = extract<15:8>(v2992)
  t518 = (v2999 & 0x3ffffff)
  t519 = extract<31:24>(v3013)
  t520 = extract<23:16>(v3013)
  t521 = extract<15:8>(v3013)
  t522 = (v2984 - 0x2b8)
  t523 = extract<31:0>((v3043 + v2992))
  t524 = extract<63:56>(v3066)
  t525 = extract<55:48>(v3066)
  t526 = extract<47:40>(v3066)
  t527 = extract<39:32>(v3066)
  t528 = extract<31:24>(v3066)
  t529 = extract<23:16>(v3066)
  t530 = extract<15:8>(v3066)
  t531 = (v3045 & 0x3ffffff)
  t532 = (extract<31:0>(v3100) & extract<31:0>(v3043))
  t533 = (v3102 + extract<31:0>(v3073))
  t534 = extract<63:56>(v4248)
  t535 = extract<55:48>(v4248)
  t536 = extract<47:40>(v4248)
  t537 = extract<39:32>(v4248)
  t538 = extract<31:24>(v4248)
  t539 = extract<23:16>(v4248)
  t540 = extract<15:8>(v4248)
  t541 = extract<63:56>(v4304)
  t542 = extract<55:48>(v4304)
  t543 = extract<47:40>(v4304)
  t544 = extract<39:32>(v4304)
  t545 = extract<31:24>(v4304)
  t546 = extract<23:16>(v4304)
  t547 = extract<15:8>(v4304)
  t548 = extract<63:56>(v4317)
  t549 = extract<55:48>(v4317)
  t550 = extract<47:40>(v4317)
  t551 = extract<39:32>(v4317)
  t552 = extract<31:24>(v4317)
  t553 = extract<23:16>(v4317)
  t554 = extract<15:8>(v4317)
  t555 = extract<63:56>(v4330)
  t556 = extract<55:48>(v4330)
  t557 = extract<47:40>(v4330)
  t558 = extract<39:32>(v4330)
  t559 = extract<31:24>(v4330)
  t560 = extract<23:16>(v4330)
  t561 = extract<15:8>(v4330)
  t562 = extract<63:56>(v4345)
  t563 = extract<55:48>(v4345)
  t564 = extract<47:40>(v4345)
  t565 = extract<39:32>(v4345)
  t566 = extract<31:24>(v4345)
  t567 = extract<23:16>(v4345)
  t568 = extract<15:8>(v4345)
  t569 = extract<63:56>(v4371)
  t570 = extract<55:48>(v4371)
  t571 = extract<47:40>(v4371)
  t572 = extract<39:32>(v4371)
  t573 = extract<31:24>(v4371)
  t574 = extract<23:16>(v4371)
  t575 = extract<15:8>(v4371)
  t576 = extract<31:0>((0x290 + v4397))
  t577 = (v4399 & 0x3ffffff)
  t578 = (v4404 - v2969)
  t579 = extract<31:0>(v4420)
  t580 = (v4422 + zext<?>(v4414))
  t581 = (v4425 & 0x3ffffff)
  t582 = (v4450 - v3013)
  t583 = extract<31:0>(v4468)
  t584 = (extract<15:0>(v4468) + zext<?>(v4462))
  t585 = zext<?>(v4481)
  t586 = extract<31:0>((v4397 + v4521))
  t587 = (v4523 & 0x3ffffff)
  t588 = (v4526 - 0x298)
  t589 = extract<31:0>((v4549 + v4420))
  t590 = (v4551 & 0x3ffffff)
  t591 = (extract<31:0>(v4584) & extract<31:0>(v4549))
  t592 = (v4586 + extract<31:0>(v4468))
  t593 = extract<31:0>(v4343)
  t594 = (v4643 & 0x3ffffff)
  t595 = extract<63:56>(v4343)
  t596 = extract<55:48>(v4343)
  t597 = extract<47:40>(v4343)
  t598 = extract<39:32>(v4343)
  t599 = extract<31:24>(v4343)
  t600 = extract<23:16>(v4343)
  t601 = extract<15:8>(v4343)
  t602 = extract<31:0>(v4759)
  t603 = -(v4710)
  t604 = (v4766 + extract<31:0>(v4790))
  t605 = (v4809 & 0x3ffffff)
  t606 = -(v4879)
  t607 = (extract<31:0>(v4759) + extract<31:0>(v4790))
  t608 = (v4928 & 0x3ffffff)
  t609 = (extract<31:0>(v4951) & extract<31:0>(v4790))
  t610 = (v4953 | extract<31:0>(v4926))
  t611 = extract<31:0>(v4897)
  t612 = (v5040 + v4961)
  t613 = extract<63:56>(v5086)
  t614 = extract<55:48>(v5086)
  t615 = extract<47:40>(v5086)
  t616 = extract<39:32>(v5086)
  t617 = extract<31:24>(v5086)
  t618 = extract<23:16>(v5086)
  t619 = extract<15:8>(v5086)
  t620 = (v5049 & 0xff0)
  t621 = (extract<31:0>(v5135) * 0x685e4f6)
  t622 = (extract<31:0>(v5108) * 0xfffffd7)
  t623 = (v5179 >> 0x4)
  t624 = (v5213 * 0xec2979d)
  t625 = (v5155 - v5189)
  t626 = (v5189 - v5196)
  t627 = (v5221 + v5208)
  t628 = (v5274 + v5203)
  t629 = (extract<31:0>(v5226) + v5283)
  t630 = (extract<31:0>(v5233) + v5292)
  t631 = (extract<31:0>(v5255) + v5301)
  t632 = (extract<31:0>(v5319) + v5310)
  t633 = extract<63:56>(v5348)
  t634 = extract<55:48>(v5348)
  t635 = extract<47:40>(v5348)
  t636 = extract<39:32>(v5348)
  t637 = extract<31:24>(v5348)
  t638 = extract<23:16>(v5348)
  t639 = extract<15:8>(v5348)
  t640 = extract<63:56>(v5444)
  t641 = extract<55:48>(v5444)
  t642 = extract<47:40>(v5444)
  t643 = extract<39:32>(v5444)
  t644 = extract<31:24>(v5444)
  t645 = extract<23:16>(v5444)
  t646 = extract<15:8>(v5444)
  t647 = (v5620 - v5627)
  t648 = (extract<31:0>(v5639) & extract<31:0>(v5567))
  t649 = extract<63:56>(v5642)
  t650 = extract<55:48>(v5642)
  t651 = extract<47:40>(v5642)
  t652 = extract<39:32>(v5642)
  t653 = extract<31:24>(v5641)
  t654 = extract<23:16>(v5641)
  t655 = extract<15:8>(v5641)
  t656 = extract<31:0>((0x2a0 + v5680))
  t657 = (v5682 & 0x3ffffff)
  t658 = (v5687 - v2969)
  t659 = extract<31:0>(v5703)
  t660 = (v5705 + zext<?>(v5697))
  t661 = (v5708 & 0x3ffffff)
  t662 = (v5733 - v3013)
  t663 = extract<31:0>(v5749)
  t664 = (extract<15:0>(v5749) + zext<?>(v5743))
  t665 = zext<?>(v5762)
  t666 = extract<63:56>(v6354)
  t667 = extract<55:48>(v6354)
  t668 = extract<47:40>(v6354)
  t669 = extract<39:32>(v6354)
  t670 = extract<31:0>((v5680 + v6388))
  t671 = (v6390 & 0x3ffffff)
  t672 = (v6395 - 0x2a8)
  t673 = extract<31:0>((v6418 + v5703))
  t674 = (v6420 & 0x3ffffff)
  t675 = (extract<31:0>(v6453) & extract<31:0>(v6418))
  t676 = (v6455 + extract<31:0>(v5749))
  t677 = extract<31:0>(v6501)
  t678 = extract<63:56>(v6560)
  t679 = extract<55:48>(v6560)
  t680 = extract<47:40>(v6560)
  t681 = extract<39:32>(v6560)
  t682 = extract<31:24>(v6560)
  t683 = extract<23:16>(v6560)
  t684 = extract<15:8>(v6560)
  t685 = extract<31:0>(v6521)
  t686 = (v6587 & 0x3ffffff)
  t687 = (v6518 & 0x3ffffff)
  t688 = extract<31:0>(v6631)
  t689 = (extract<31:0>(v6631) & 0x3ffffff)
  t690 = (v6592 - v6600)
  t691 = (v6638 + extract<31:0>(v6664))
  t692 = (v6683 & 0x3ffffff)
  t693 = (v6641 - v6755)
  t694 = extract<31:0>(v6664)
  t695 = (v6802 & 0x3ffffff)
  t696 = (extract<31:0>(v6825) & extract<31:0>(v6664))
  t697 = (v6827 | extract<31:0>(v6800))
  t698 = extract<31:0>(v6771)
  t699 = (v6914 + v6835)
  t700 = (v6923 & 0xff0)
  t701 = extract<63:56>(v6958)
  t702 = extract<55:48>(v6958)
  t703 = extract<47:40>(v6958)
  t704 = extract<39:32>(v6958)
  t705 = extract<31:24>(v6958)
  t706 = extract<23:16>(v6958)
  t707 = extract<15:8>(v6958)
  t708 = (v6967 >> 0x4)
  t709 = (v6999 * 0xe8e82a5)
  t710 = (extract<31:0>(v6992) * 0x47)
  t711 = (v7012 + v7007)
  t712 = (extract<31:0>(v7033) * 0x515645a)
  t713 = (v7017 + v7040)
  t714 = (extract<31:0>(v7060) + v7045)
  t715 = (extract<31:0>(v7082) + v7067)
  t716 = (v7098 - v7134)
  t717 = (extract<31:0>(v7163) + v7089)
  t718 = (v7134 - v7141)
  t719 = (extract<31:0>(v7189) + v7165)
  t720 = extract<63:56>(v7218)
  t721 = extract<55:48>(v7218)
  t722 = extract<47:40>(v7218)
  t723 = extract<39:32>(v7218)
  t724 = extract<31:24>(v7218)
  t725 = extract<23:16>(v7218)
  t726 = extract<15:8>(v7218)
  t727 = extract<63:56>(v7325)
  t728 = extract<55:48>(v7325)
  t729 = extract<47:40>(v7325)
  t730 = extract<39:32>(v7325)
  t731 = extract<31:24>(v7325)
  t732 = extract<23:16>(v7325)
  t733 = extract<15:8>(v7325)
  t734 = (v7494 - v7501)
  t735 = (extract<31:0>(v7513) & extract<31:0>(v7441))
  t736 = extract<63:56>(v7516)
  t737 = extract<55:48>(v7516)
  t738 = extract<47:40>(v7516)
  t739 = extract<39:32>(v7516)
  t740 = extract<31:24>(v7515)
  t741 = extract<23:16>(v7515)
  t742 = extract<15:8>(v7515)
  t743 = (v5641 | v7515)
  t744 = extract<63:56>(v7537)
  t745 = extract<55:48>(v7537)
  t746 = extract<47:40>(v7537)
  t747 = extract<39:32>(v7537)
  t748 = extract<31:24>(v7536)
  t749 = extract<23:16>(v7536)
  t750 = extract<15:8>(v7536)
  t751 = (v7591 - 0x10)
  t752 = (extract<31:0>(v7606) + zext<?>(v7600))
  t753 = extract<63:56>(v7624)
  t754 = extract<55:48>(v7624)
  t755 = extract<47:40>(v7624)
  t756 = extract<39:32>(v7624)
  t757 = extract<31:24>(v7624)
  t758 = extract<23:16>(v7624)
  t759 = extract<15:8>(v7624)
  t760 = extract<31:0>((v7577 + v7644))
  t761 = (v7646 & 0x3ffffff)
  t762 = (v7651 - 0x2b0)
  t763 = (extract<31:0>(v7676) + extract<31:0>(v7674))
  t764 = (v7678 & 0x3ffffff)
  t765 = (extract<31:0>(v7717) & extract<31:0>(v7674))
  t766 = (v7719 + extract<31:0>(v3066))
  t767 = extract<63:56>((v5895 - v7750))
  t768 = extract<55:48>((v5895 - v7750))
  t769 = extract<47:40>((v5895 - v7750))
  t770 = extract<39:32>((v5895 - v7750))
  t771 = extract<31:24>((v5895 - v7750))
  t772 = extract<23:16>((v5895 - v7750))
  t773 = extract<15:8>((v5895 - v7750))
  t774 = (v5895 - v7750)
  t775 = extract<63:56>(v9022)
  t776 = extract<55:48>(v9022)
  t777 = extract<47:40>(v9022)
  t778 = extract<39:32>(v9022)
  t779 = extract<31:24>(v9022)
  t780 = extract<23:16>(v9022)
  t781 = extract<15:8>(v9022)
  t782 = extract<63:56>(v10363)
  t783 = extract<55:48>(v10363)
  t784 = extract<47:40>(v10363)
  t785 = extract<39:32>(v10363)
  t786 = extract<31:24>(v10363)
  t787 = extract<23:16>(v10363)
  t788 = extract<15:8>(v10363)
  t789 = extract<63:56>(v11818)
  t790 = extract<55:48>(v11818)
  t791 = extract<47:40>(v11818)
  t792 = extract<39:32>(v11818)
  t793 = extract<31:24>(v11818)
  t794 = extract<23:16>(v11818)
  t795 = extract<15:8>(v11818)
  t796 = extract<63:56>(v12176)
  t797 = extract<55:48>(v12176)
  t798 = extract<47:40>(v12176)
  t799 = extract<39:32>(v12176)
  t800 = extract<31:24>(v12176)
  t801 = extract<23:16>(v12176)
  t802 = extract<15:8>(v12176)
  t803 = extract<63:56>(v12293)
  t804 = extract<55:48>(v12293)
  t805 = extract<47:40>(v12293)
  t806 = extract<39:32>(v12293)
  t807 = extract<31:24>(v12293)
  t808 = extract<23:16>(v12293)
  t809 = extract<15:8>(v12293)
  t810 = extract<63:56>(v12738)
  t811 = extract<55:48>(v12738)
  t812 = extract<47:40>(v12738)
  t813 = extract<39:32>(v12738)
  t814 = extract<31:24>(v12738)
  t815 = extract<23:16>(v12738)
  t816 = extract<15:8>(v12738)
  t817 = extract<63:56>(v12742)
  t818 = extract<55:48>(v12742)
  t819 = extract<47:40>(v12742)
  t820 = extract<39:32>(v12742)
  t821 = extract<31:24>(v12742)
  t822 = extract<23:16>(v12742)
  t823 = extract<15:8>(v12742)
  t824 = extract<63:56>(v12762)
  t825 = extract<55:48>(v12762)
  t826 = extract<47:40>(v12762)
  t827 = extract<39:32>(v12762)
  t828 = extract<31:24>(v12762)
  t829 = extract<23:16>(v12762)
  t830 = extract<15:8>(v12762)
  t831 = extract<63:56>(v12758)
  t832 = extract<55:48>(v12758)
  t833 = extract<47:40>(v12758)
  t834 = extract<39:32>(v12758)
  t835 = extract<31:24>(v12758)
  t836 = extract<23:16>(v12758)
  t837 = extract<15:8>(v12758)
  t838 = extract<63:56>(v12716)
  t839 = extract<55:48>(v12716)
  t840 = extract<47:40>(v12716)
  t841 = extract<39:32>(v12716)
  t842 = extract<31:24>(v12716)
  t843 = extract<23:16>(v12716)
  t844 = extract<15:8>(v12716)
  t845 = extract<63:56>(v12772)
  t846 = extract<55:48>(v12772)
  t847 = extract<47:40>(v12772)
  t848 = extract<39:32>(v12772)
  t849 = extract<31:24>(v12772)
  t850 = extract<23:16>(v12772)
  t851 = extract<15:8>(v12772)
  t852 = extract<63:56>(v13042)
  t853 = extract<55:48>(v13042)
  t854 = extract<47:40>(v13042)
  t855 = extract<39:32>(v13042)
  t856 = extract<31:24>(v13042)
  t857 = extract<23:16>(v13042)
  t858 = extract<15:8>(v13042)
  t859 = extract<7:0>(v13059)
  t860 = (0x2 * extract<7:0>(v13059))
  t861 = (0x3 * extract<7:0>(v13059))
  t862 = (0x4 * extract<7:0>(v13059))
  t863 = (0x5 * extract<7:0>(v13059))
  t864 = (0x6 * extract<7:0>(v13059))
  t865 = (0x7 * extract<7:0>(v13059))
  t866 = (0x8 * extract<7:0>(v13059))
  t867 = (0x9 * extract<7:0>(v13059))
  t868 = (0xa * extract<7:0>(v13059))
  t869 = (0xb * extract<7:0>(v13059))
  t870 = (0xc * extract<7:0>(v13059))
  t871 = (0xd * extract<7:0>(v13059))
  t872 = (0xe * extract<7:0>(v13059))
  t873 = (0xf * extract<7:0>(v13059))
  t874 = (0x10 * extract<7:0>(v13059))
  t875 = (0x11 * extract<7:0>(v13059))
  t876 = (0x12 * extract<7:0>(v13059))
  t877 = (0x13 * extract<7:0>(v13059))
  t878 = (0x14 * extract<7:0>(v13059))
  t879 = (0x15 * extract<7:0>(v13059))
  t880 = (0x16 * extract<7:0>(v13059))
  t881 = (0x17 * extract<7:0>(v13059))
  t882 = (0x18 * extract<7:0>(v13059))
  t883 = (0x19 * extract<7:0>(v13059))
  t884 = (0x1a * extract<7:0>(v13059))
  t885 = (0x1b * extract<7:0>(v13059))
  t886 = (0x1c * extract<7:0>(v13059))
  t887 = (0x1d * extract<7:0>(v13059))
  t888 = (0x1e * extract<7:0>(v13059))
  t889 = (0x1f * extract<7:0>(v13059))
  t890 = (0x20 * extract<7:0>(v13059))
  t891 = (0x21 * extract<7:0>(v13059))
  t892 = (0x22 * extract<7:0>(v13059))
  t893 = (0x23 * extract<7:0>(v13059))
  t894 = (0x24 * extract<7:0>(v13059))
  t895 = (0x25 * extract<7:0>(v13059))
  t896 = (0x26 * extract<7:0>(v13059))
  t897 = (0x27 * extract<7:0>(v13059))
  t898 = (0x28 * extract<7:0>(v13059))
  t899 = (0x29 * extract<7:0>(v13059))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808ba312: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18068fac6: mov rbp, rsp
    rbp = v2770;

    // 0x18068fad0: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18068fada: lea rax, [rsi + rcx]
    rax = t1;

    // 0x18068fade: mov ebx, esi
    rbx = t2;

    // 0x18068fae5: lea r15d, [rsi + rdx]
    r15 = t3;

    // 0x18068fae9: mov rdi, rsi
    rdi = v2792;

    // 0x18068faec: mov r8, rsi
    r8 = v2792;

    // 0x18068faef: mov r9, rsi
    r9 = v2792;

    // 0x18068faf6: shr r8, 0x23
    r8 = t4;

    // 0x18068fb08: and rax, rsi
    rax = t5;

    // 0x18068fb0e: adc r8d, 0
    r8 = t6;

    // 0x18068fb12: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18068fb1e: shl r8, 0x23
    r8 = t7;

    // 0x18068fb22: or r8, rax
    r8 = t8;

    // 0x18068fb54: mov rsi, rcx
    rsi = v2952;

    // 0x18068fb60: and ebx, ecx
    rbx = t9;

    // 0x18068fb65: and r15d, ecx
    r15 = t10;

    // 0x18068fb68: shr rdi, 0x1a
    rdi = t11;

    // 0x18068fb6c: mov eax, edi
    rax = t12;

    // 0x18068fb72: and eax, ecx
    rax = t13;

    // 0x18068fb7c: setb al
    rax = t14;

    // 0x18068fb7f: lea ecx, [rax + rdi]
    rcx = t15;

    // 0x18068fb82: mov rdx, rcx
    rdx = v3046;

    // 0x18068fb85: shl rdx, 0x1a
    rdx = t16;

    // 0x18068fb89: or r15, rdx
    r15 = t17;

    // 0x18068fb8c: mov rdx, r9
    rdx = v2810;

    // 0x18068fb8f: shr rdx, 0x34
    rdx = t18;

    // 0x18068fb93: mov rdi, rdx
    rdi = v3066;

    // 0x18068fba2: sete dl
    rdx = t19;

    // 0x18068fba5: and edx, eax
    rdx = t20;

    // 0x18068fba7: add edx, edi
    rdx = t21;

    // 0x18068fba9: shl rdx, 0x34
    rdx = t22;

    // 0x18068fbb7: and r15, r9
    r15 = t23;

    // 0x18068fbba: sub r15, r8
    r15 = t24;

    // 0x18068fbbd: add r15, rdx
    r15 = t25;

    // 0x18068fbc4: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18068fbfc: mov rax, r8
    rax = v3155;

    // 0x18068fc07: mov r10, r8
    r10 = v3155;

    // 0x18068fc0a: mov r14, r8
    r14 = v3155;

    // 0x18068fc44: mov rsi, r14
    rsi = v3241;

    // 0x18068fc4b: mov rdi, r14
    rdi = v3241;

    // 0x18068fc9f: mov r8, rdx
    r8 = v3495;

    // 0x18068fcac: mov rax, r14
    rax = v3513;

    // 0x18068fcc1: mov r10, r11
    r10 = v3540;

    // 0x18068fcdd: mov r12, r10
    r12 = v3568;

    // 0x18068fcf8: mov rdi, r10
    rdi = v3589;

    // 0x18068fd0e: mov rsi, rdi
    rsi = v3617;

    // 0x18068fd7a: mov rax, rdi
    rax = v3617;

    // 0x18068fdab: mov r11, qword ptr [rbp - 0x68]
    r11 = v3155;

    // 0x18068fdaf: sub r10, r11
    r10 = v3899;

    // 0x18068fdbf: mov rdx, r11
    rdx = v3906;

    // 0x18068fdc2: xor rdx, rax
    rdx = v3924;

    // 0x18068fdc9: mov rcx, rdx
    rcx = v3935;

    // 0x18068fdd0: mov rsi, rdx
    rsi = v3935;

    // 0x18068fddd: mov r8, rsi
    r8 = v3964;

    // 0x18068fdea: mov rdi, r11
    rdi = v3906;

    // 0x18068fded: xor rdi, rsi
    rdi = v3973;

    // 0x18068fdf4: mov rcx, rdi
    rcx = v3984;

    // 0x18068fdfb: mov rdx, rdi
    rdx = v3984;

    // 0x18068fe1d: mov rsi, r11
    rsi = v3906;

    // 0x18068fe20: xor rsi, rax
    rsi = v4035;

    // 0x18068fe27: mov rcx, rsi
    rcx = v4046;

    // 0x18068fe2e: mov rdi, rsi
    rdi = v4046;

    // 0x18068fe4f: mov r9, r8
    r9 = v4013;

    // 0x18068fe66: mov r8, qword ptr [rbp - 0x20]
    r8 = v2952;

    // 0x18068fe6e: mov rsi, r11
    rsi = v3906;

    // 0x18068fe71: add r10, r11
    r10 = v3906;

    // 0x18068fe86: xor rsi, rdx
    rsi = v4156;

    // 0x18068fe8d: mov rcx, rsi
    rcx = v4165;

    // 0x18068fe94: mov rdi, rsi
    rdi = v4165;

    // 0x18068fecd: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x18068fed4: and rcx, qword ptr [rax + 0x78]
    rcx = t26;

    // 0x18068feed: add rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18068fef8: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18068ff02: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18068ff0d: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18068ff1b: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x18068ff29: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x18068ff30: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18068ff4c: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18068ff5a: mov rax, qword ptr [rbp - 0x40]
    rax = v2887;

    // 0x18068ff62: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x18068ff66: lea eax, [rsi + 0x290]
    rax = t27;

    // 0x18068ff71: and eax, ebx
    rax = t28;

    // 0x18068ff76: mov r10, qword ptr [rbp - 0x30]
    r10 = v2992;

    // 0x18068ff7a: mov ecx, r10d
    rcx = t29;

    // 0x18068ff7d: adc ecx, 0
    rcx = t30;

    // 0x18068ff80: mov edx, ecx
    rdx = t30;

    // 0x18068ff82: shl rcx, 0x1a
    rcx = t31;

    // 0x18068ff86: or rax, rcx
    rax = t32;

    // 0x18068ff89: and edx, ebx
    rdx = t33;

    // 0x18068ff94: mov r11, qword ptr [rbp - 0x38]
    r11 = v3066;

    // 0x18068ff98: mov ecx, r11d
    rcx = t34;

    // 0x18068ff9b: adc cx, 0
    rcx = t35;

    // 0x18068ff9f: movzx ecx, cx
    rcx = t36;

    // 0x18068ffa2: shl rcx, 0x34
    rcx = t37;

    // 0x18068ffa6: and rax, r12
    rax = t38;

    // 0x18068ffb0: sub rax, rbx
    rax = t39;

    // 0x18068ffb3: add rax, rcx
    rax = t40;

    // 0x18068ffbf: lea r8d, [rsi + rcx]
    r8 = t41;

    // 0x18068ffc3: and r8d, r14d
    r8 = t42;

    // 0x18068ffcb: setb dl
    rdx = t43;

    // 0x18068ffce: lea ecx, [rdx + r10]
    rcx = t44;

    // 0x18068ffd2: mov rsi, rcx
    rsi = v4552;

    // 0x18068ffd5: shl rsi, 0x1a
    rsi = t45;

    // 0x18068ffd9: or r8, rsi
    r8 = t46;

    // 0x18068ffe4: sete sil
    rsi = t47;

    // 0x18068ffe8: and esi, edx
    rsi = t48;

    // 0x18068ffea: add esi, r11d
    rsi = t49;

    // 0x18068ffed: shl rsi, 0x34
    rsi = t50;

    // 0x18068fff1: and r8, r12
    r8 = t51;

    // 0x18068fff4: or r8, rsi
    r8 = t52;

    // 0x180690001: lea r13d, [rcx + rdi]
    r13 = t53;

    // 0x180690005: mov edx, r13d
    rdx = t53;

    // 0x180690008: sub r13d, eax
    r13 = t53;

    // 0x18069000b: mov r11, rdi
    r11 = v4343;

    // 0x18069000e: shr r11, 0x19
    r11 = t54;

    // 0x180690012: mov rax, rcx
    rax = v4624;

    // 0x180690023: sub r9, r8
    r9 = t55;

    // 0x180690026: sub r8, rbx
    r8 = t56;

    // 0x180690032: and edx, esi
    rdx = t57;

    // 0x180690034: and r13d, esi
    r13 = t58;

    // 0x18069003c: mov r10, rcx
    r10 = v4624;

    // 0x180690048: mov r15, rdi
    r15 = v4343;

    // 0x180690052: shr r15, 0x1a
    r15 = t59;

    // 0x180690056: add r10d, r15d
    r10 = t60;

    // 0x18069005e: seta r14b
    r14 = t61;

    // 0x18069006a: add r10d, r14d
    r10 = t62;

    // 0x18069006d: mov r12d, r10d
    r12 = t62;

    // 0x180690070: sub r10d, r11d
    r10 = t62;

    // 0x180690073: sub r10d, eax
    r10 = t62;

    // 0x180690076: mov ebx, r10d
    rbx = t62;

    // 0x180690079: shl r10, 0x1a
    r10 = t63;

    // 0x18069007d: or r13, r10
    r13 = t64;

    // 0x180690080: mov r10, rdi
    r10 = v4343;

    // 0x180690083: shr r10, 0x33
    r10 = t65;

    // 0x180690087: mov rdx, rcx
    rdx = v4624;

    // 0x180690096: and r12d, ecx
    r12 = t66;

    // 0x180690099: and ebx, ecx
    rbx = t67;

    // 0x18069009b: mov rcx, rdi
    rcx = v4343;

    // 0x18069009e: shr rcx, 0x34
    rcx = t68;

    // 0x1806900ab: seta dil
    rdi = t69;

    // 0x1806900af: add r15d, r14d
    r15 = t70;

    // 0x1806900bb: sete sil
    rsi = t71;

    // 0x1806900bf: and esi, r14d
    rsi = t72;

    // 0x1806900c2: or esi, edi
    rsi = t73;

    // 0x1806900e6: add edx, ecx
    rdx = t74;

    // 0x1806900e8: add edx, esi
    rdx = t75;

    // 0x1806900ea: sub edx, ebx
    rdx = t75;

    // 0x1806900ec: mov esi, edx
    rsi = t75;

    // 0x1806900ee: shl rdx, 0x34
    rdx = t76;

    // 0x1806900f2: mov r11, r13
    r11 = v4845;

    // 0x1806900ff: and r11, r15
    r11 = t77;

    // 0x180690102: or r11, rdx
    r11 = t78;

    // 0x18069010c: mov rdi, r11
    rdi = v5086;

    // 0x180690114: and rdi, rax
    rdi = t79;

    // 0x180690117: imul rcx, rdi, 0x685e4f6
    rcx = t80;

    // 0x18069011e: mov r10, rcx
    r10 = v5115;

    // 0x180690121: shl r10, 0x1c
    r10 = t81;

    // 0x180690125: shr r11, 0x1c
    r11 = t82;

    // 0x180690129: and r11, rax
    r11 = t83;

    // 0x18069012c: imul rdx, r11, 0xec2979d
    rdx = t84;

    // 0x180690133: mov rax, rdx
    rax = v5142;

    // 0x180690136: shl rax, 0x1c
    rax = t85;

    // 0x18069013a: imul rbx, rdi, 0xec2979d
    rbx = t86;

    // 0x180690141: add rax, rbx
    rax = t87;

    // 0x180690144: mov r14, rax
    r14 = v5159;

    // 0x180690147: add rax, r10
    rax = t88;

    // 0x180690150: and esi, r10d
    rsi = t89;

    // 0x18069015d: and r14, r10
    r14 = t90;

    // 0x180690160: and rax, r10
    rax = t91;

    // 0x180690163: imul r10d, r11d, 0x685e4f6
    r10 = t92;

    // 0x18069016a: imul edi, edi, 0xfffffd7
    rdi = t93;

    // 0x180690170: shr esi, 4
    rsi = t94;

    // 0x180690173: imul esi, esi, 0xec2979d
    rsi = t95;

    // 0x180690179: shr rcx, 0x1c
    rcx = t96;

    // 0x18069017d: shr rdx, 0x1c
    rdx = t97;

    // 0x180690187: seta r11b
    r11 = t98;

    // 0x180690190: seta bl
    rbx = t99;

    // 0x180690193: add esi, edi
    rsi = t100;

    // 0x180690195: add esi, r10d
    rsi = t101;

    // 0x180690198: add ecx, esi
    rcx = t102;

    // 0x18069019a: add edx, ecx
    rdx = t103;

    // 0x18069019c: add r11d, edx
    r11 = t104;

    // 0x18069019f: mov rcx, rbx
    rcx = v5272;

    // 0x1806901a2: add ecx, r11d
    rcx = t105;

    // 0x1806901a5: shl rcx, 0x38
    rcx = t106;

    // 0x1806901a9: or rcx, rax
    rcx = t107;

    // 0x1806901b6: mov rsi, rcx
    rsi = v5337;

    // 0x1806901b9: mov r11, rcx
    r11 = v5337;

    // 0x1806901bc: xor rsi, rdx
    rsi = t108;

    // 0x1806901bf: imul rsi, rdx
    rsi = t109;

    // 0x1806901c3: mov rcx, rsi
    rcx = v5357;

    // 0x1806901c6: shr rcx, 0x3c
    rcx = t110;

    // 0x1806901ca: mov rax, rsi
    rax = v5357;

    // 0x1806901cd: shr rax, 0x20
    rax = t111;

    // 0x1806901d1: shr rax, cl
    rax = t112;

    // 0x1806901de: mov r10, r11
    r10 = v5348;

    // 0x1806901e1: xor r10, rdi
    r10 = t113;

    // 0x1806901e4: imul r10, rdi
    r10 = t114;

    // 0x1806901e8: mov rcx, r10
    rcx = v5397;

    // 0x1806901eb: shr rcx, 0x3c
    rcx = t115;

    // 0x1806901ef: mov rbx, r10
    rbx = v5397;

    // 0x1806901f2: shr rbx, 0x20
    rbx = t116;

    // 0x1806901f6: shr rbx, cl
    rbx = t117;

    // 0x1806901f9: xor rax, rsi
    rax = t118;

    // 0x1806901fc: imul rax, rdx
    rax = t119;

    // 0x180690200: xor rbx, r10
    rbx = t120;

    // 0x180690203: imul rbx, rdi
    rbx = t121;

    // 0x180690207: xor rax, rbx
    rax = t122;

    // 0x180690214: xor rdx, rax
    rdx = t123;

    // 0x180690228: mov rsi, r11
    rsi = v5348;

    // 0x18069022b: xor rsi, rax
    rsi = t124;

    // 0x18069022e: imul rsi, rax
    rsi = t125;

    // 0x180690232: mov rcx, rsi
    rcx = v5486;

    // 0x180690235: shr rcx, 0x3c
    rcx = t126;

    // 0x180690239: mov rdi, rsi
    rdi = v5486;

    // 0x18069023c: shr rdi, 0x20
    rdi = t127;

    // 0x180690240: shr rdi, cl
    rdi = t128;

    // 0x180690243: xor rdi, rsi
    rdi = t129;

    // 0x180690246: imul rdi, rax
    rdi = t130;

    // 0x18069024a: xor rdi, rbx
    rdi = t131;

    // 0x18069025e: xor rcx, rdi
    rcx = t132;

    // 0x180690263: or rcx, rdx
    rcx = t133;

    // 0x180690266: sete al
    rax = t134;

    // 0x180690273: mov rsi, r11
    rsi = v5348;

    // 0x180690276: xor rsi, rdx
    rsi = t135;

    // 0x180690279: imul rsi, rdx
    rsi = t136;

    // 0x18069027d: mov rcx, rsi
    rcx = v5580;

    // 0x180690280: shr rcx, 0x3c
    rcx = t137;

    // 0x180690284: mov rdi, rsi
    rdi = v5580;

    // 0x180690287: shr rdi, 0x20
    rdi = t138;

    // 0x18069028b: shr rdi, cl
    rdi = t139;

    // 0x18069028e: xor rdi, rsi
    rdi = t140;

    // 0x180690291: imul rdi, rdx
    rdi = t141;

    // 0x180690295: xor rdi, rbx
    rdi = t142;

    // 0x1806902aa: sete cl
    rcx = t143;

    // 0x1806902ad: and ecx, eax
    rcx = t144;

    // 0x1806902af: imul r9, rcx
    r9 = t145;

    // 0x1806902b3: mov r13, rcx
    r13 = v5642;

    // 0x1806902ba: add r9, r8
    r9 = t146;

    // 0x1806902bd: mov r10, qword ptr [rbp - 0x20]
    r10 = v2952;

    // 0x1806902c5: mov r11, qword ptr [rbp - 0x48]
    r11 = v2792;

    // 0x1806902c9: lea r8d, [r11 + 0x2a0]
    r8 = t147;

    // 0x1806902d5: and r8d, edx
    r8 = t148;

    // 0x1806902dc: mov r14, qword ptr [rbp - 0x30]
    r14 = v2992;

    // 0x1806902e0: mov eax, r14d
    rax = t149;

    // 0x1806902e3: adc eax, 0
    rax = t150;

    // 0x1806902e6: mov ecx, eax
    rcx = t150;

    // 0x1806902e8: shl rax, 0x1a
    rax = t151;

    // 0x1806902ec: or r8, rax
    r8 = t152;

    // 0x1806902ef: and ecx, edx
    rcx = t153;

    // 0x1806902f4: mov r12, qword ptr [rbp - 0x38]
    r12 = v3066;

    // 0x1806902f8: mov eax, r12d
    rax = t154;

    // 0x1806902fb: adc ax, 0
    rax = t155;

    // 0x1806902ff: movzx eax, ax
    rax = t156;

    // 0x180690302: shl rax, 0x34
    rax = t157;

    // 0x180690306: and r8, r15
    r8 = t158;

    // 0x180690309: or r8, rax
    r8 = t159;

    // 0x180690317: mov rax, rcx
    rax = v5789;

    // 0x180690322: mov rdx, rcx
    rdx = v5789;

    // 0x18069034d: mov rcx, rdx
    rcx = v5853;

    // 0x18069035d: mov rdi, rsi
    rdi = v5874;

    // 0x180690371: sub rdx, r8
    rdx = t160;

    // 0x180690374: sub r8, rbx
    r8 = t161;

    // 0x180690382: add rdi, rax
    rdi = v5924;

    // 0x180690389: add rcx, rdi
    rcx = v5935;

    // 0x1806903b8: or rdi, rcx
    rdi = v5967;

    // 0x1806903c5: mov rsi, rdi
    rsi = v6026;

    // 0x1806903c8: xor rsi, rax
    rsi = v6033;

    // 0x1806903cf: mov rcx, rsi
    rcx = v6044;

    // 0x1806903d6: mov r9, rsi
    r9 = v6044;

    // 0x1806903e7: mov rbx, r9
    rbx = v6080;

    // 0x1806903f4: mov rsi, rdi
    rsi = v6026;

    // 0x1806903f7: mov r9, rdi
    r9 = v6026;

    // 0x1806903fa: xor rsi, rax
    rsi = v6086;

    // 0x180690401: mov rcx, rsi
    rcx = v6099;

    // 0x180690408: mov rdi, rsi
    rdi = v6099;

    // 0x18069041c: mov r15, rbx
    r15 = v6084;

    // 0x180690436: mov rdi, r9
    rdi = v6090;

    // 0x180690439: mov rbx, r9
    rbx = v6090;

    // 0x180690443: xor rdi, rax
    rdi = v6157;

    // 0x18069044a: mov rcx, rdi
    rcx = v6181;

    // 0x180690451: mov r9, rdi
    r9 = v6181;

    // 0x180690488: mov rdi, rbx
    rdi = v6161;

    // 0x18069048b: xor rdi, rsi
    rdi = v6264;

    // 0x180690492: mov rcx, rdi
    rcx = v6275;

    // 0x180690499: mov r9, rdi
    r9 = v6275;

    // 0x1806904c8: or r13d, ecx
    r13 = t144;

    // 0x1806904cf: imul rdx, r13
    rdx = t162;

    // 0x1806904d3: add rdx, r8
    rdx = t163;

    // 0x1806904df: lea r13d, [r11 + rax]
    r13 = t164;

    // 0x1806904e8: and r13d, ecx
    r13 = t165;

    // 0x1806904f0: setb cl
    rcx = t166;

    // 0x1806904f3: lea eax, [rcx + r14]
    rax = t167;

    // 0x1806904f7: mov rsi, rax
    rsi = v6421;

    // 0x1806904fa: shl rsi, 0x1a
    rsi = t168;

    // 0x1806904fe: or r13, rsi
    r13 = t169;

    // 0x180690508: sete sil
    rsi = t170;

    // 0x18069050c: and esi, ecx
    rsi = t171;

    // 0x18069050e: add esi, r12d
    rsi = t172;

    // 0x180690511: shl rsi, 0x34
    rsi = t173;

    // 0x18069051f: and r13, rax
    r13 = t174;

    // 0x180690522: or r13, rsi
    r13 = t175;

    // 0x180690532: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4330;

    // 0x18069053d: lea edi, [rcx + rdx]
    rdi = t176;

    // 0x180690540: mov r9, rdx
    r9 = v6501;

    // 0x180690543: mov edx, edi
    rdx = t176;

    // 0x180690545: sub edi, eax
    rdi = t176;

    // 0x180690547: mov r8, r9
    r8 = v6521;

    // 0x18069054a: shr r8, 0x19
    r8 = t177;

    // 0x18069054e: mov rax, rcx
    rax = v6497;

    // 0x18069055f: sub rax, r13
    rax = t178;

    // 0x180690566: sub r13, rsi
    r13 = t179;

    // 0x180690569: mov esi, r9d
    rsi = t180;

    // 0x180690571: and esi, eax
    rsi = t181;

    // 0x180690573: and edx, eax
    rdx = t182;

    // 0x180690575: and edi, eax
    rdi = t183;

    // 0x18069057c: mov r11, rcx
    r11 = v6497;

    // 0x180690583: mov rax, r9
    rax = v6521;

    // 0x180690586: mov r10, r9
    r10 = v6521;

    // 0x180690589: shr rax, 0x1a
    rax = t184;

    // 0x18069058d: lea r9d, [r11 + rax]
    r9 = t185;

    // 0x180690591: and eax, ebx
    rax = t186;

    // 0x180690598: seta r15b
    r15 = t187;

    // 0x1806905a5: add r9d, r15d
    r9 = t188;

    // 0x1806905a8: mov esi, r9d
    rsi = t188;

    // 0x1806905ab: sub r9d, r8d
    r9 = t188;

    // 0x1806905ae: sub r9d, r14d
    r9 = t188;

    // 0x1806905b1: mov r12d, r9d
    r12 = t188;

    // 0x1806905b4: shl r9, 0x1a
    r9 = t189;

    // 0x1806905b8: or rdi, r9
    rdi = t190;

    // 0x1806905bb: mov rdx, r10
    rdx = v6629;

    // 0x1806905be: mov rbx, r10
    rbx = v6629;

    // 0x1806905c1: shr rdx, 0x33
    rdx = t191;

    // 0x1806905c5: mov r9, rcx
    r9 = v6497;

    // 0x1806905d3: and esi, ecx
    rsi = t192;

    // 0x1806905d5: and r12d, ecx
    r12 = t193;

    // 0x1806905d8: shr rbx, 0x34
    rbx = t194;

    // 0x1806905e4: seta cl
    rcx = t195;

    // 0x1806905e7: add r11d, r15d
    r11 = t196;

    // 0x1806905f3: sete al
    rax = t197;

    // 0x1806905f6: and eax, r15d
    rax = t198;

    // 0x1806905f9: or eax, ecx
    rax = t199;

    // 0x18069061d: add r9d, ebx
    r9 = t200;

    // 0x180690620: add r9d, eax
    r9 = t201;

    // 0x180690623: sub r9d, esi
    r9 = t201;

    // 0x180690626: mov ecx, r9d
    rcx = t201;

    // 0x180690629: shl r9, 0x34
    r9 = t202;

    // 0x180690637: and rdi, r10
    rdi = t203;

    // 0x18069063a: or rdi, r9
    rdi = t204;

    // 0x180690642: and ecx, eax
    rcx = t205;

    // 0x180690644: mov rax, rdi
    rax = v6958;

    // 0x180690647: mov rsi, rdi
    rsi = v6958;

    // 0x180690656: and rax, rdi
    rax = t206;

    // 0x180690659: shr ecx, 4
    rcx = t207;

    // 0x18069065c: imul ecx, ecx, 0xe8e82a5
    rcx = t208;

    // 0x180690662: imul edx, eax, 0x47
    rdx = t209;

    // 0x180690665: add edx, ecx
    rdx = t210;

    // 0x180690667: shr rsi, 0x1c
    rsi = t211;

    // 0x18069066b: and rsi, rdi
    rsi = t212;

    // 0x18069066e: imul ecx, esi, 0x515645a
    rcx = t213;

    // 0x180690674: add edx, ecx
    rdx = t214;

    // 0x180690676: imul rdi, rax, 0x515645a
    rdi = t215;

    // 0x18069067d: mov rcx, rdi
    rcx = v7054;

    // 0x180690680: shr rdi, 0x1c
    rdi = t216;

    // 0x180690684: add edi, edx
    rdi = t217;

    // 0x180690686: imul rdx, rsi, 0xe8e82a5
    rdx = t218;

    // 0x18069068d: mov rsi, rdx
    rsi = v7076;

    // 0x180690690: shr rdx, 0x1c
    rdx = t219;

    // 0x180690694: add edx, edi
    rdx = t220;

    // 0x180690696: imul rax, rax, 0xe8e82a5
    rax = t221;

    // 0x18069069d: shl rsi, 0x1c
    rsi = t222;

    // 0x1806906a1: add rsi, rax
    rsi = t223;

    // 0x1806906a4: shl rcx, 0x1c
    rcx = t224;

    // 0x1806906a8: add rcx, rsi
    rcx = t225;

    // 0x1806906b5: and rsi, rdi
    rsi = t226;

    // 0x1806906b8: and rcx, rdi
    rcx = t227;

    // 0x1806906c0: seta dil
    rdi = t228;

    // 0x1806906c4: add edi, edx
    rdi = t229;

    // 0x1806906cb: seta al
    rax = t230;

    // 0x1806906ce: add eax, edi
    rax = t231;

    // 0x1806906d0: shl rax, 0x38
    rax = t232;

    // 0x1806906d4: or rax, rcx
    rax = t233;

    // 0x1806906e1: mov rsi, rax
    rsi = v7207;

    // 0x1806906e4: mov rdi, rax
    rdi = v7207;

    // 0x1806906e7: xor rsi, rdx
    rsi = t234;

    // 0x1806906ea: imul rsi, rdx
    rsi = t235;

    // 0x1806906ee: mov rcx, rsi
    rcx = v7227;

    // 0x1806906f1: shr rcx, 0x3c
    rcx = t236;

    // 0x1806906f5: mov rax, rsi
    rax = v7227;

    // 0x1806906f8: shr rax, 0x20
    rax = t237;

    // 0x1806906fc: shr rax, cl
    rax = t238;

    // 0x1806906ff: xor rax, rsi
    rax = t239;

    // 0x180690702: imul rax, rdx
    rax = t240;

    // 0x180690710: mov rsi, rdi
    rsi = v7218;

    // 0x180690713: xor rsi, rdx
    rsi = t241;

    // 0x180690716: imul rsi, rdx
    rsi = t242;

    // 0x18069071a: mov rcx, rsi
    rcx = v7278;

    // 0x18069071d: shr rcx, 0x3c
    rcx = t243;

    // 0x180690721: mov r8, rsi
    r8 = v7278;

    // 0x180690724: shr r8, 0x20
    r8 = t244;

    // 0x180690728: shr r8, cl
    r8 = t245;

    // 0x18069072b: xor r8, rsi
    r8 = t246;

    // 0x18069072e: imul r8, rdx
    r8 = t247;

    // 0x180690732: xor rax, r8
    rax = t248;

    // 0x180690735: mov r9, r8
    r9 = v7314;

    // 0x180690742: xor rdx, rax
    rdx = t249;

    // 0x18069074f: mov rsi, rdi
    rsi = v7218;

    // 0x180690752: mov r8, rdi
    r8 = v7218;

    // 0x180690759: xor rsi, rax
    rsi = t250;

    // 0x18069075c: imul rsi, rax
    rsi = t251;

    // 0x180690760: mov rcx, rsi
    rcx = v7360;

    // 0x180690763: shr rcx, 0x3c
    rcx = t252;

    // 0x180690767: mov rdi, rsi
    rdi = v7360;

    // 0x18069076a: shr rdi, 0x20
    rdi = t253;

    // 0x18069076e: shr rdi, cl
    rdi = t254;

    // 0x180690771: xor rdi, rsi
    rdi = t255;

    // 0x180690774: imul rdi, rax
    rdi = t256;

    // 0x180690778: xor rdi, r9
    rdi = t257;

    // 0x180690789: xor rcx, rdi
    rcx = t258;

    // 0x18069078e: or rcx, rdx
    rcx = t259;

    // 0x180690791: sete al
    rax = t260;

    // 0x18069079e: mov rsi, r8
    rsi = v7340;

    // 0x1806907a1: xor rsi, rdx
    rsi = t261;

    // 0x1806907a4: imul rsi, rdx
    rsi = t262;

    // 0x1806907a8: mov rcx, rsi
    rcx = v7454;

    // 0x1806907ab: shr rcx, 0x3c
    rcx = t263;

    // 0x1806907af: mov rdi, rsi
    rdi = v7454;

    // 0x1806907b2: shr rdi, 0x20
    rdi = t264;

    // 0x1806907b6: shr rdi, cl
    rdi = t265;

    // 0x1806907b9: xor rdi, rsi
    rdi = t266;

    // 0x1806907bc: imul rdi, rdx
    rdi = t267;

    // 0x1806907c0: xor rdi, r9
    rdi = t268;

    // 0x1806907d5: sete cl
    rcx = t269;

    // 0x1806907d8: and ecx, eax
    rcx = t270;

    // 0x1806907de: mov rax, qword ptr [rbp - 0x10]
    rax = v6354;

    // 0x1806907e2: or eax, ecx
    rax = t271;

    // 0x1806907e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6560;

    // 0x1806907ec: imul rcx, rax
    rcx = t272;

    // 0x1806907f0: add rcx, r13
    rcx = t273;

    // 0x180690803: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x180690807: mov rax, rcx
    rax = v7577;

    // 0x18069080a: add rax, 0x10
    rax = t274;

    // 0x180690818: and rax, rdx
    rax = t275;

    // 0x18069081f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2823;

    // 0x180690823: adc r12d, 0
    r12 = t276;

    // 0x180690827: shl r12, 0x23
    r12 = t277;

    // 0x18069082b: or r12, rax
    r12 = t278;

    // 0x18069082e: mov rsi, r12
    rsi = v7624;

    // 0x18069083a: lea r12d, [rcx + rax]
    r12 = t279;

    // 0x180690843: and r12d, ecx
    r12 = t280;

    // 0x18069084b: setb cl
    rcx = t281;

    // 0x18069084e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2992;

    // 0x180690852: add edx, ecx
    rdx = t282;

    // 0x180690854: mov rax, rdx
    rax = v7679;

    // 0x180690857: shl rax, 0x1a
    rax = t283;

    // 0x18069085b: or r12, rax
    r12 = t284;

    // 0x180690866: sete al
    rax = t285;

    // 0x180690869: and eax, ecx
    rax = t286;

    // 0x18069086b: add eax, dword ptr [rbp - 0x38]
    rax = t287;

    // 0x18069086e: shl rax, 0x34
    rax = t288;

    // 0x180690872: and r12, r10
    r12 = t289;

    // 0x180690875: or r12, rax
    r12 = t290;

    // 0x18069087b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4358;

    // 0x180690891: mov rcx, r15
    rcx = v7575;

    // 0x180690898: mov rdx, r14
    rdx = v7759;

    // 0x1806908a5: sub r12, rsi
    r12 = t291;

    // 0x1806908b7: mov rdi, r15
    rdi = v7575;

    // 0x1806908c4: mov r9, r14
    r9 = v7759;

    // 0x1806908f3: mov rax, r14
    rax = v7759;

    // 0x1806908fa: mov rdi, r15
    rdi = v7575;

    // 0x18069096c: or r13, rdi
    r13 = v8177;

    // 0x180690973: mov rsi, r13
    rsi = v8200;

    // 0x18069097e: mov rdi, r13
    rdi = v8200;

    // 0x18069098f: mov r8, rcx
    r8 = v8245;

    // 0x1806909a7: mov rax, rdx
    rax = v8270;

    // 0x180690a01: mov rcx, r9
    rcx = v8372;

    // 0x180690a18: mov rsi, rcx
    rsi = v8431;

    // 0x180690a1b: mov rdi, rcx
    rdi = v8431;

    // 0x180690a25: mov rcx, rsi
    rcx = v8451;

    // 0x180690a2c: mov rax, rsi
    rax = v8451;

    // 0x180690a47: mov rsi, rdi
    rsi = v8442;

    // 0x180690a4a: mov r8, rdi
    r8 = v8442;

    // 0x180690a54: mov rcx, rsi
    rcx = v8504;

    // 0x180690a5b: mov rdi, rsi
    rdi = v8504;

    // 0x180690a86: mov rdi, r8
    rdi = v8495;

    // 0x180690a89: mov r9, r8
    r9 = v8495;

    // 0x180690a93: mov rcx, rdi
    rcx = v8573;

    // 0x180690a9a: mov r8, rdi
    r8 = v8573;

    // 0x180690acd: mov rdi, r9
    rdi = v8564;

    // 0x180690ade: mov rcx, rdi
    rcx = v8667;

    // 0x180690ae5: mov r8, rdi
    r8 = v8667;

    // 0x180690b10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7537;

    // 0x180690b14: or edx, ecx
    rdx = t271;

    // 0x180690b16: mov r11, rcx
    r11 = v8728;

    // 0x180690b19: imul rdx, qword ptr [rbp - 0x50]
    rdx = t292;

    // 0x180690b1e: add rdx, r12
    rdx = t293;

    // 0x180690b21: mov r8, rdx
    r8 = v8750;

    // 0x180690b2e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3155;

    // 0x180690b32: xor rsi, rdx
    rsi = v8760;

    // 0x180690b39: mov rcx, rsi
    rcx = v8771;

    // 0x180690b40: mov rdi, rsi
    rdi = v8771;

    // 0x180690b4a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2952;

    // 0x180690b52: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7624;

    // 0x180690b7f: mov rdi, r9
    rdi = v8564;

    // 0x180690b89: mov rcx, rdi
    rcx = v8849;

    // 0x180690b90: mov r8, rdi
    r8 = v8849;

    // 0x180690ba4: mov rcx, r8
    rcx = v8889;

    // 0x180690bc5: sub r8, rsi
    r8 = v8922;

    // 0x180690bd7: mov rax, rcx
    rax = v8896;

    // 0x180690bda: sub rax, r10
    rax = v8951;

    // 0x180690be7: mov r9, qword ptr [rbp - 0x58]
    r9 = v7218;

    // 0x180690beb: xor r9, rdx
    r9 = t294;

    // 0x180690bee: imul r9, rdx
    r9 = t295;

    // 0x180690bf2: mov rcx, r9
    rcx = v8972;

    // 0x180690bf5: shr rcx, 0x3c
    rcx = t296;

    // 0x180690bf9: mov r14, r9
    r14 = v8972;

    // 0x180690bfc: shr r14, 0x20
    r14 = t297;

    // 0x180690c00: shr r14, cl
    r14 = t298;

    // 0x180690c10: xor r14, r9
    r14 = t299;

    // 0x180690c13: imul r14, rdx
    r14 = t300;

    // 0x180690c17: xor r14, qword ptr [rbp - 0x80]
    r14 = t301;

    // 0x180690c26: mov rax, rcx
    rax = v9003;

    // 0x180690c38: mov rdi, rax
    rdi = v9060;

    // 0x180690c42: mov rax, r14
    rax = v9022;

    // 0x180690c45: sub rax, rcx
    rax = v9090;

    // 0x180690c52: add r9, rax
    r9 = t302;

    // 0x180690c5f: mov r11, r15
    r11 = v8808;

    // 0x180690c62: mov r14, r15
    r14 = v8808;

    // 0x180690c65: xor r14, rdx
    r14 = v9110;

    // 0x180690c6c: mov rcx, r14
    rcx = v9123;

    // 0x180690c73: mov rax, r14
    rax = v9123;

    // 0x180690c87: mov r12, r11
    r12 = v9112;

    // 0x180690c8a: xor r12, r15
    r12 = v9152;

    // 0x180690c91: mov rcx, r12
    rcx = v9163;

    // 0x180690c98: mov r13, r12
    r13 = v9163;

    // 0x180690cb0: mov rcx, qword ptr [rbp - 8]
    rcx = v7516;

    // 0x180690ce1: mov r13, r11
    r13 = v9112;

    // 0x180690ce4: mov r15, r11
    r15 = v9112;

    // 0x180690ce7: xor r15, r14
    r15 = v9274;

    // 0x180690cee: mov rcx, r15
    rcx = v9287;

    // 0x180690cf5: mov r12, r15
    r12 = v9287;

    // 0x180690d31: mov r15, r13
    r15 = v9276;

    // 0x180690d38: xor r15, r14
    r15 = v9372;

    // 0x180690d3f: mov rcx, r15
    rcx = v9394;

    // 0x180690d46: mov r12, r15
    r12 = v9394;

    // 0x180690d85: mov r12, r13
    r12 = v9276;

    // 0x180690d88: xor r12, r14
    r12 = v9487;

    // 0x180690d8f: mov rcx, r12
    rcx = v9498;

    // 0x180690d96: mov r15, r12
    r15 = v9498;

    // 0x180690da6: mov r13, r11
    r13 = v9529;

    // 0x180690dba: add rsi, rdi
    rsi = v9077;

    // 0x180690dbd: add rsi, r9
    rsi = v9234;

    // 0x180690dc0: mov rcx, r15
    rcx = v9549;

    // 0x180690dc3: sub rcx, rsi
    rcx = v9583;

    // 0x180690dc6: sub rcx, r8
    rcx = v9585;

    // 0x180690de0: mov r11, qword ptr [rbp - 0x108]
    r11 = v6090;

    // 0x180690de7: mov rsi, r11
    rsi = v9613;

    // 0x180690dea: xor rsi, rdx
    rsi = v9611;

    // 0x180690df1: mov rcx, rsi
    rcx = v9624;

    // 0x180690df8: mov r8, rsi
    r8 = v9624;

    // 0x180690e15: mov r14, r13
    r14 = v9536;

    // 0x180690e1f: mov rcx, r8
    rcx = v9664;

    // 0x180690e22: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9064;

    // 0x180690e29: sub rcx, rdx
    rcx = v9699;

    // 0x180690e2c: sub rcx, r9
    rcx = v9703;

    // 0x180690e2f: sub rcx, rax
    rcx = v9711;

    // 0x180690e3f: mov rcx, rbx
    rcx = v8800;

    // 0x180690e42: mov r15, qword ptr [rbp - 0x28]
    r15 = v6336;

    // 0x180690e4d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5642;

    // 0x180690e61: mov r12, qword ptr [rbp - 0x110]
    r12 = v5348;

    // 0x180690e68: mov rsi, r12
    rsi = v9781;

    // 0x180690e6b: xor rsi, rdi
    rsi = t303;

    // 0x180690e6e: imul rsi, rdi
    rsi = t304;

    // 0x180690e72: mov rcx, rsi
    rcx = v9792;

    // 0x180690e75: shr rcx, 0x3c
    rcx = t305;

    // 0x180690e79: mov r13, rsi
    r13 = v9792;

    // 0x180690e7c: shr r13, 0x20
    r13 = t306;

    // 0x180690e80: shr r13, cl
    r13 = t307;

    // 0x180690e83: xor r13, rsi
    r13 = t308;

    // 0x180690e86: imul r13, rdi
    r13 = t309;

    // 0x180690e8a: xor r13, qword ptr [rbp - 0x88]
    r13 = t310;

    // 0x180690e91: mov rcx, r13
    rcx = v9832;

    // 0x180690e94: sub rcx, rdx
    rcx = v9839;

    // 0x180690e9b: sub rcx, r9
    rcx = v9841;

    // 0x180690e9e: sub rcx, rax
    rcx = v9853;

    // 0x180690ea1: sub rcx, r8
    rcx = v9861;

    // 0x180690eae: add rdx, rcx
    rdx = t311;

    // 0x180690eb1: add r10, qword ptr [rbp - 0xd0]
    r10 = v4291;

    // 0x180690eb8: add r10, qword ptr [rbp - 0xe0]
    r10 = v9887;

    // 0x180690ebf: add r10, r9
    r10 = v9895;

    // 0x180690ec2: add r10, rax
    r10 = v9903;

    // 0x180690ec5: add r10, r8
    r10 = v9911;

    // 0x180690ed9: add rax, rdx
    rax = v9929;

    // 0x180690ef8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4304;

    // 0x180690eff: sub rax, rdx
    rax = t312;

    // 0x180690f02: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9040;

    // 0x180690f06: or rsi, qword ptr [rbp - 0x18]
    rsi = v8932;

    // 0x180690f0e: or rsi, qword ptr [rbp - 8]
    rsi = v9216;

    // 0x180690f1d: add rax, rdx
    rax = v9971;

    // 0x180690f20: sub rcx, rax
    rcx = t313;

    // 0x180690f2d: add rdx, rcx
    rdx = t314;

    // 0x180690f3a: mov rsi, r11
    rsi = v9613;

    // 0x180690f3d: xor rsi, r8
    rsi = v10049;

    // 0x180690f44: mov rcx, rsi
    rcx = v10060;

    // 0x180690f4b: mov r9, rsi
    r9 = v10060;

    // 0x180690f62: xor r11, rsi
    r11 = v10096;

    // 0x180690f69: mov rcx, r11
    rcx = v10105;

    // 0x180690f70: mov r15, r11
    r15 = v10105;

    // 0x180690f8c: add rdx, rax
    rdx = v10023;

    // 0x180690faa: sub rax, rdx
    rax = t315;

    // 0x180690fb7: mov rsi, r12
    rsi = v9781;

    // 0x180690fba: xor r12, r10
    r12 = t316;

    // 0x180690fbd: imul r12, r10
    r12 = t317;

    // 0x180690fc1: mov rcx, r12
    rcx = v10202;

    // 0x180690fc4: shr rcx, 0x3c
    rcx = t318;

    // 0x180690fc8: mov r11, r12
    r11 = v10202;

    // 0x180690fcb: shr r11, 0x20
    r11 = t319;

    // 0x180690fcf: shr r11, cl
    r11 = t320;

    // 0x180690fdc: add rbx, rax
    rbx = t321;

    // 0x180690fe9: xor rsi, rax
    rsi = t322;

    // 0x180690fec: imul rsi, rax
    rsi = t323;

    // 0x180690ff0: mov rcx, rsi
    rcx = v10250;

    // 0x180690ff3: shr rcx, 0x3c
    rcx = t324;

    // 0x180690ff7: mov r14, rsi
    r14 = v10250;

    // 0x180690ffa: shr r14, 0x20
    r14 = t325;

    // 0x180690ffe: shr r14, cl
    r14 = t326;

    // 0x180691001: xor r11, r12
    r11 = t327;

    // 0x180691004: imul r11, r10
    r11 = t328;

    // 0x180691008: xor r14, rsi
    r14 = t329;

    // 0x18069100b: imul r14, rax
    r14 = t330;

    // 0x18069100f: xor r14, r11
    r14 = t331;

    // 0x18069101c: xor rax, r14
    rax = t332;

    // 0x18069101f: imul rax, r8
    rax = t333;

    // 0x180691028: sub rax, rdx
    rax = t334;

    // 0x18069102b: sub rax, rbx
    rax = v10325;

    // 0x180691038: add rcx, rax
    rcx = t335;

    // 0x18069103b: add rbx, rdx
    rbx = v10160;

    // 0x180691043: add rbx, rcx
    rbx = v10351;

    // 0x180691050: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3155;

    // 0x180691054: mov r11, rdx
    r11 = v10373;

    // 0x180691057: xor r11, r8
    r11 = v10371;

    // 0x18069105e: mov rcx, r11
    rcx = v10384;

    // 0x180691065: mov r10, r11
    r10 = v10384;

    // 0x180691079: mov r12, rdx
    r12 = v10373;

    // 0x18069107c: mov rsi, rdx
    rsi = v10373;

    // 0x18069107f: xor r12, rax
    r12 = v10413;

    // 0x180691086: mov rcx, r12
    rcx = v10426;

    // 0x18069108d: mov rdx, r12
    rdx = v10426;

    // 0x1806910bf: mov r10, rsi
    r10 = v10417;

    // 0x1806910c2: xor r10, rax
    r10 = v10493;

    // 0x1806910c9: mov rcx, r10
    rcx = v10504;

    // 0x1806910d0: mov r11, r10
    r11 = v10504;

    // 0x1806910fb: mov r11, rsi
    r11 = v10417;

    // 0x1806910fe: xor r11, rax
    r11 = v10560;

    // 0x180691105: mov rcx, r11
    rcx = v10571;

    // 0x18069110c: mov r12, r11
    r12 = v10571;

    // 0x180691116: or r10, r8
    r10 = v10486;

    // 0x180691130: or r9, r10
    r9 = v10600;

    // 0x180691133: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9276;

    // 0x180691137: mov rdx, rdi
    rdx = v10641;

    // 0x180691142: mov rax, rdi
    rax = v10641;

    // 0x180691153: mov rsi, r8
    rsi = v10670;

    // 0x180691161: mov rcx, r12
    rcx = v10683;

    // 0x18069116f: add rcx, r11
    rcx = v10696;

    // 0x180691172: mov r10, rcx
    r10 = v10700;

    // 0x180691175: add rcx, rsi
    rcx = v10676;

    // 0x1806911cc: or r8, rcx
    r8 = v10727;

    // 0x1806911d9: mov rdx, r8
    rdx = v10856;

    // 0x1806911dc: xor rdx, rax
    rdx = v10863;

    // 0x1806911e3: mov rcx, rdx
    rcx = v10874;

    // 0x1806911ea: mov r12, rdx
    r12 = v10874;

    // 0x180691205: mov rdx, r8
    rdx = v10856;

    // 0x180691208: xor rdx, rax
    rdx = v10914;

    // 0x18069120f: mov rcx, rdx
    rcx = v10925;

    // 0x180691216: mov r11, rdx
    r11 = v10925;

    // 0x180691241: mov rdx, r8
    rdx = v10856;

    // 0x180691244: xor rdx, rax
    rdx = v10981;

    // 0x18069124b: mov rcx, rdx
    rcx = v10992;

    // 0x180691252: mov rsi, rdx
    rsi = v10992;

    // 0x18069127d: xor r8, rdx
    r8 = v11048;

    // 0x180691284: mov rcx, r8
    rcx = v11057;

    // 0x18069128b: mov rsi, r8
    rsi = v11057;

    // 0x1806912be: or rcx, r9
    rcx = v11120;

    // 0x1806912e6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1806912ed: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9941;

    // 0x180691306: add rax, qword ptr [rbp - 0xa0]
    rax = v4248;

    // 0x180691317: imul rax, rdx
    rax = t336;

    // 0x18069131b: mov r9, qword ptr [rbp - 0x98]
    r9 = v4371;

    // 0x180691322: sub rax, r9
    rax = t337;

    // 0x18069132f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8564;

    // 0x180691336: mov rdi, r10
    rdi = v11296;

    // 0x180691340: mov rcx, rdi
    rcx = v11307;

    // 0x180691347: mov r8, rdi
    r8 = v11307;

    // 0x180691356: add rax, r9
    rax = v11284;

    // 0x18069136a: mov rdi, r10
    rdi = v11296;

    // 0x180691374: mov rcx, rdi
    rcx = v11370;

    // 0x180691377: mov r9, rdi
    r9 = v11370;

    // 0x1806913ae: sub rcx, rax
    rcx = t338;

    // 0x1806913bb: add r8, rcx
    r8 = t339;

    // 0x1806913c8: mov r11, qword ptr [rbp - 0x58]
    r11 = v7218;

    // 0x1806913cc: mov rdi, r11
    rdi = v11456;

    // 0x1806913cf: xor rdi, rsi
    rdi = t340;

    // 0x1806913d2: imul rdi, rsi
    rdi = t341;

    // 0x1806913d6: mov rcx, rdi
    rcx = v11467;

    // 0x1806913d9: shr rcx, 0x3c
    rcx = t342;

    // 0x1806913dd: mov r9, rdi
    r9 = v11467;

    // 0x1806913e0: shr r9, 0x20
    r9 = t343;

    // 0x1806913e4: shr r9, cl
    r9 = t344;

    // 0x1806913e7: xor r9, rdi
    r9 = t345;

    // 0x1806913ea: imul r9, rsi
    r9 = t346;

    // 0x1806913f8: mov rdi, r11
    rdi = v11456;

    // 0x1806913fb: xor rdi, rsi
    rdi = t347;

    // 0x1806913fe: imul rdi, rsi
    rdi = t348;

    // 0x180691402: mov rcx, rdi
    rcx = v11518;

    // 0x180691405: mov r11, rdi
    r11 = v11518;

    // 0x180691408: shr rcx, 0x3c
    rcx = t349;

    // 0x18069140c: shr rdi, 0x20
    rdi = t350;

    // 0x180691410: shr rdi, cl
    rdi = t351;

    // 0x180691413: xor rdi, r11
    rdi = t352;

    // 0x180691416: imul rdi, rsi
    rdi = t353;

    // 0x18069141a: xor rdi, r9
    rdi = t354;

    // 0x180691427: xor rsi, rdi
    rsi = t355;

    // 0x18069142a: mov r9, qword ptr [rbp - 0x38]
    r9 = v9040;

    // 0x180691432: imul rsi, rdx
    rsi = t356;

    // 0x180691436: sub rsi, rax
    rsi = t357;

    // 0x180691439: sub rsi, r8
    rsi = v11584;

    // 0x180691446: add rcx, rsi
    rcx = t358;

    // 0x180691449: mov r12, qword ptr [rbp - 8]
    r12 = v9216;

    // 0x180691451: sub r10, rax
    r10 = t359;

    // 0x180691454: sub r10, r8
    r10 = v11616;

    // 0x180691457: sub r10, rcx
    r10 = v11624;

    // 0x180691464: add r11, r10
    r11 = t360;

    // 0x180691474: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9536;

    // 0x180691483: sub rsi, rax
    rsi = t361;

    // 0x180691486: sub rsi, r8
    rsi = v11669;

    // 0x180691489: sub rsi, rcx
    rsi = v11677;

    // 0x18069148c: sub rsi, r11
    rsi = v11685;

    // 0x180691499: add rdi, rsi
    rdi = t362;

    // 0x1806914a6: xor rsi, r14
    rsi = t363;

    // 0x1806914a9: imul rsi, rdx
    rsi = t364;

    // 0x1806914ad: sub rsi, rax
    rsi = t365;

    // 0x1806914b0: add rax, r8
    rax = v11340;

    // 0x1806914b3: sub rsi, r8
    rsi = v11724;

    // 0x1806914b6: add rax, rcx
    rax = v11732;

    // 0x1806914b9: sub rsi, rcx
    rsi = v11740;

    // 0x1806914bc: add rax, r11
    rax = v11748;

    // 0x1806914bf: sub rsi, r11
    rsi = v11756;

    // 0x1806914c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v9741;

    // 0x1806914ca: add rax, rdi
    rax = v11764;

    // 0x1806914cd: sub rsi, rdi
    rsi = v11772;

    // 0x1806914da: add rcx, rsi
    rcx = t366;

    // 0x1806914dd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9761;

    // 0x1806914e5: add rcx, rax
    rcx = v11786;

    // 0x1806914e8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x180691508: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9022;

    // 0x18069150c: sub rdx, rcx
    rdx = v11853;

    // 0x180691519: add rax, rdx
    rax = t367;

    // 0x180691520: add rax, rcx
    rax = v11849;

    // 0x180691523: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9549;

    // 0x18069152a: sub rcx, rax
    rcx = v11885;

    // 0x18069153e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9664;

    // 0x180691542: sub rcx, rax
    rcx = v11909;

    // 0x180691545: sub rcx, rdx
    rcx = v11911;

    // 0x180691548: mov rdi, rdx
    rdi = v11905;

    // 0x180691567: sub r13, rax
    r13 = v9832;

    // 0x18069156a: sub r13, rdi
    r13 = v11965;

    // 0x18069156d: sub r13, rdx
    r13 = v11973;

    // 0x18069157a: add rcx, r13
    rcx = t368;

    // 0x18069157d: mov rdi, rbx
    rdi = v11812;

    // 0x18069158b: or rdi, r8
    rdi = v11780;

    // 0x18069158e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8932;

    // 0x180691592: or rcx, rdi
    rcx = v12016;

    // 0x180691595: or rcx, r12
    rcx = v11610;

    // 0x180691598: or rcx, r9
    rcx = v11574;

    // 0x18069159b: mov r8, qword ptr [rbp - 0x138]
    r8 = v4317;

    // 0x1806915a2: mov r9, qword ptr [rbp - 0x30]
    r9 = v9276;

    // 0x1806915a6: sub r8, r9
    r8 = v12046;

    // 0x1806915a9: or rcx, r10
    rcx = v11659;

    // 0x1806915ac: mov rdx, r10
    rdx = v11659;

    // 0x1806915b3: add r8, r9
    r8 = v12048;

    // 0x1806915cb: mov r11, qword ptr [rbp - 0x118]
    r11 = v6958;

    // 0x1806915d2: imul r9, r11
    r9 = t369;

    // 0x1806915e0: imul r10, r11
    r10 = t370;

    // 0x1806915e4: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4330;

    // 0x1806915eb: sub r9, rbx
    r9 = t371;

    // 0x1806915ee: mov r14, qword ptr [rbp - 0x88]
    r14 = v10001;

    // 0x1806915f9: sub r10, rbx
    r10 = t372;

    // 0x1806915fc: lea r11, [r9 + rbx]
    r11 = v12106;

    // 0x180691600: imul rbx, r8
    rbx = t373;

    // 0x180691604: sub r10, r9
    r10 = v12122;

    // 0x180691607: sub rbx, r9
    rbx = v12132;

    // 0x18069160e: add r11, r10
    r11 = v12130;

    // 0x180691611: sub rbx, r10
    rbx = v12144;

    // 0x180691618: add rbx, r11
    rbx = v12156;

    // 0x18069162c: mov r8, qword ptr [rbp - 0x128]
    r8 = v5086;

    // 0x180691633: imul r11, r8
    r11 = t374;

    // 0x180691641: imul rbx, r8
    rbx = t375;

    // 0x180691657: mov r15, qword ptr [rbp - 0x130]
    r15 = v4343;

    // 0x18069165e: sub r11, r15
    r11 = t376;

    // 0x18069166b: lea r9, [r8 + r10]
    r9 = v12225;

    // 0x180691677: sub rbx, r15
    rbx = t377;

    // 0x18069167a: add r15, r14
    r15 = v12215;

    // 0x18069167d: sub rbx, r14
    rbx = v12237;

    // 0x180691680: sub r11, r14
    r11 = v12217;

    // 0x180691687: add r15, rbx
    r15 = v12245;

    // 0x18069168a: sub r11, rbx
    r11 = v12261;

    // 0x180691691: add r11, r15
    r11 = v12273;

    // 0x18069169b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3155;

    // 0x18069169f: mov r11, qword ptr [rbp - 0x140]
    r11 = v4345;

    // 0x1806916a6: sub r11, r13
    r11 = v12314;

    // 0x1806916ad: add r11, r13
    r11 = v12312;

    // 0x1806916c5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8200;

    // 0x1806916cd: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4358;

    // 0x1806916e0: sub r11, rbx
    r11 = v12371;

    // 0x1806916e3: mov r14, r11
    r14 = v12375;

    // 0x1806916fc: add r12, rbx
    r12 = v12357;

    // 0x1806916ff: sub r15, rbx
    r15 = v12395;

    // 0x180691702: add r12, r14
    r12 = v12403;

    // 0x180691705: sub r15, r14
    r15 = v12411;

    // 0x180691708: sub r11, r14
    r11 = v12375;

    // 0x18069170f: add r12, r15
    r12 = v12419;

    // 0x180691712: sub r11, r15
    r11 = v12435;

    // 0x180691719: add r11, r12
    r11 = v12447;

    // 0x180691723: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9350;

    // 0x18069172b: mov r11, qword ptr [rbp - 0x150]
    r11 = v2922;

    // 0x180691732: or r11, rdi
    r11 = v12495;

    // 0x180691739: or r11, rcx
    r11 = v12504;

    // 0x18069173c: mov rbx, r11
    rbx = v12511;

    // 0x180691749: imul r11, rbx
    r11 = v12520;

    // 0x180691765: add rax, qword ptr [rbp - 0xd0]
    rax = v4291;

    // 0x18069176c: add rax, qword ptr [rbp - 0x98]
    rax = v12551;

    // 0x180691773: add rax, qword ptr [rbp - 0x58]
    rax = v12559;

    // 0x180691784: add rcx, qword ptr [rbp - 0xa0]
    rcx = v12577;

    // 0x180691792: sub r8, r9
    r8 = v12211;

    // 0x18069179f: add rax, r8
    rax = v12612;

    // 0x1806917a6: sub r8, rax
    r8 = v12604;

    // 0x1806917a9: add r8, r10
    r8 = v12225;

    // 0x1806917b0: add r9, qword ptr [rbp - 0x148]
    r9 = v4272;

    // 0x1806917b7: add r9, rax
    r9 = v12646;

    // 0x1806917ba: add r9, r8
    r9 = v12654;

    // 0x1806917ce: mov r12, rsi
    r12 = v11826;

    // 0x1806917d8: pop rbp
    rbp = v2057;

    // 0x1803bcdcf: mov rsp, r12
    rsp = v12688;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10363;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11818;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12071;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12176;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12293;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12328;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12467;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v12536;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198c48: mov r14, rcx
    r14 = v12730;

    // 0x180198c5f: movabs rsi, 0xda8f4fd2bb61da
    rsi = 0xda8f4fd2bb61da;

    // 0x180198c73: mov rdx, rcx
    rdx = v12730;

    // 0x180198c76: imul rdx, rax
    rdx = t378;

    // 0x180198c7a: mov r12, rdx
    r12 = v12921;

    // 0x180198c7d: shr r12, 0x20
    r12 = t379;

    // 0x180198c81: mov rcx, rdx
    rcx = v12921;

    // 0x180198c84: shr rcx, 0x3c
    rcx = t380;

    // 0x180198c88: shr r12, cl
    r12 = t381;

    // 0x180198c8b: xor r12, rdx
    r12 = t382;

    // 0x180198c8e: imul r12, rax
    r12 = t383;

    // 0x180198c92: xor r12, r14
    r12 = t384;

    // 0x180198c9f: imul rax, r12
    rax = t385;

    // 0x180198caa: neg rax
    rax = t386;

    // 0x180198cad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180198cbb: imul rax, r12
    rax = t387;

    // 0x180198cc6: neg rax
    rax = t388;

    // 0x180198cc9: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x180198ccd: imul r13, r12
    r13 = t389;

    // 0x180198cd8: neg r13
    r13 = t390;

    // 0x180198cdb: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180198ce9: imul rax, r12
    rax = t391;

    // 0x180198cf7: xor rdi, r14
    rdi = t392;

    // 0x180198cfa: xor rdi, rax
    rdi = t393;

    // 0x180198cfd: imul r8, r12
    r8 = t394;

    // 0x180198d0d: sub rax, r8
    rax = t395;

    // 0x180198d10: mov r8, rdi
    r8 = v13035;

    // 0x180198d13: call rax
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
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
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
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
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001feebf = t417;
    *(uint8_t*)0x7fff001feebe = t418;
    *(uint8_t*)0x7fff001feebd = t419;
    *(uint8_t*)0x7fff001feebc = t420;
    *(uint8_t*)0x7fff001feebb = t421;
    *(uint8_t*)0x7fff001feeba = t422;
    *(uint8_t*)0x7fff001feeb9 = t423;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t424;
    *(uint8_t*)0x7fff001feec6 = t425;
    *(uint8_t*)0x7fff001feec5 = t426;
    *(uint8_t*)0x7fff001feec4 = t427;
    *(uint8_t*)0x7fff001feec3 = t428;
    *(uint8_t*)0x7fff001feec2 = t429;
    *(uint8_t*)0x7fff001feec1 = t430;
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
    *(uint8_t*)0x7fff001feee7 = t431;
    *(uint8_t*)0x7fff001feee6 = t432;
    *(uint8_t*)0x7fff001feee5 = t433;
    *(uint8_t*)0x7fff001feee4 = t434;
    *(uint8_t*)0x7fff001feee3 = t435;
    *(uint8_t*)0x7fff001feee2 = t436;
    *(uint8_t*)0x7fff001feee1 = t437;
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
    *(uint8_t*)0x7fff001feeff = t438;
    *(uint8_t*)0x7fff001feefe = t439;
    *(uint8_t*)0x7fff001feefd = t440;
    *(uint8_t*)0x7fff001feefc = t441;
    *(uint8_t*)0x7fff001feefb = t442;
    *(uint8_t*)0x7fff001feefa = t443;
    *(uint8_t*)0x7fff001feef9 = t444;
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
    *(uint8_t*)0x7fff001fef0f = t445;
    *(uint8_t*)0x7fff001fef0e = t446;
    *(uint8_t*)0x7fff001fef0d = t447;
    *(uint8_t*)0x7fff001fef0c = t448;
    *(uint8_t*)0x7fff001fef0b = t449;
    *(uint8_t*)0x7fff001fef0a = t450;
    *(uint8_t*)0x7fff001fef09 = t451;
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
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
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
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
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
    *(uint8_t*)0x7fff001fef7f = t466;
    *(uint8_t*)0x7fff001fef7e = t467;
    *(uint8_t*)0x7fff001fef7d = t468;
    *(uint8_t*)0x7fff001fef7c = t469;
    *(uint8_t*)0x7fff001fef7b = t470;
    *(uint8_t*)0x7fff001fef7a = t471;
    *(uint8_t*)0x7fff001fef79 = t472;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t473;
    *(uint8_t*)0x7fff001fefbe = t474;
    *(uint8_t*)0x7fff001fefbd = t475;
    *(uint8_t*)0x7fff001fefbc = t476;
    *(uint8_t*)0x7fff001fefbb = t477;
    *(uint8_t*)0x7fff001fefba = t478;
    *(uint8_t*)0x7fff001fefb9 = t479;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cf38f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808ba323: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808ba334: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18068fac5: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18068fade: mov ebx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x18068fae5: lea r15d, [rsi + rdx]
    *(bytes<0>*)<sym> = t481;

    // 0x18068faf2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t482;
    *(uint8_t*)0x7fff001fedee = t483;
    *(uint8_t*)0x7fff001feded = t484;
    *(uint8_t*)0x7fff001fedec = t485;
    *(uint8_t*)0x7fff001fedeb = t486;
    *(uint8_t*)0x7fff001fedea = t487;
    *(uint8_t*)0x7fff001fede9 = t488;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x18068fafa: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t489;
    *(uint8_t*)0x7fff001fee1e = t490;
    *(uint8_t*)0x7fff001fee1d = t491;
    *(uint8_t*)0x7fff001fee1c = t492;
    *(uint8_t*)0x7fff001fee1b = t493;
    *(uint8_t*)0x7fff001fee1a = t494;
    *(uint8_t*)0x7fff001fee19 = t495;
    *(uint64_t*)0x7fff001fee18 = v2823;

    // 0x18068fb0b: cmp rax, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x18068fb0e: adc r8d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x18068fb1a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2867;

    // 0x18068fb25: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v2887;

    // 0x18068fb35: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfea180733e9d209d;

    // 0x18068fb3b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2922;

    // 0x18068fb4e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfea180733e9d209e;

    // 0x18068fb57: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2952;

    // 0x18068fb60: and ebx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x18068fb62: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t506;
    *(uint8_t*)0x7fff001fee0a = t507;
    *(uint8_t*)0x7fff001fee09 = t508;
    *(uint32_t*)0x7fff001fee08 = v2969;

    // 0x18068fb65: and r15d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x18068fb6c: mov eax, edi
    *(bytes<0>*)<sym> = t510;

    // 0x18068fb6e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t511;
    *(uint8_t*)0x7fff001fee06 = t512;
    *(uint8_t*)0x7fff001fee05 = t513;
    *(uint8_t*)0x7fff001fee04 = t514;
    *(uint8_t*)0x7fff001fee03 = t515;
    *(uint8_t*)0x7fff001fee02 = t516;
    *(uint8_t*)0x7fff001fee01 = t517;
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x18068fb72: and eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x18068fb74: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t519;
    *(uint8_t*)0x7fff001fee2a = t520;
    *(uint8_t*)0x7fff001fee29 = t521;
    *(uint32_t*)0x7fff001fee28 = v3013;

    // 0x18068fb79: cmp r15d, edx
    *(bytes<0>*)<sym> = t522;

    // 0x18068fb7f: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t523;

    // 0x18068fb96: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v3066;

    // 0x18068fb9c: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t531;

    // 0x18068fba5: and edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x18068fba7: add edx, edi
    *(bytes<0>*)<sym> = t533;

    // 0x18068fc0d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3155;

    // 0x18068fc1e: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068fc23: cmp edi, esi
    *(bytes<0>*)<sym> = 0x3a9eede;

    // 0x18068fc64: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068fc74: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068fc7f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3457c4d;

    // 0x18068fccf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3553;

    // 0x18068fcd6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18068fd17: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfde3e61a;

    // 0x18068fd3b: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x1c8c8da;

    // 0x18068fd43: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1c8c8da;

    // 0x18068fd83: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = 0xffe3511070000000;

    // 0x18068fd8a: cmp rdi, r12
    *(bytes<0>*)<sym> = 0x4b7fe840000000;

    // 0x18068fe52: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4013;

    // 0x18068feb2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4be571ad47a312fc;

    // 0x18068febf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4226;

    // 0x18068fed8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t534;
    *(uint8_t*)0x7fff001fed96 = t535;
    *(uint8_t*)0x7fff001fed95 = t536;
    *(uint8_t*)0x7fff001fed94 = t537;
    *(uint8_t*)0x7fff001fed93 = t538;
    *(uint8_t*)0x7fff001fed92 = t539;
    *(uint8_t*)0x7fff001fed91 = t540;
    *(uint64_t*)0x7fff001fed90 = v4248;

    // 0x18068fef1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v4272;

    // 0x18068fefb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xab;
    *(uint8_t*)0x7fff001fed66 = 0xb2;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0x59;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0x5;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v4291;

    // 0x18068ff06: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t541;
    *(uint8_t*)0x7fff001fed16 = t542;
    *(uint8_t*)0x7fff001fed15 = t543;
    *(uint8_t*)0x7fff001fed14 = t544;
    *(uint8_t*)0x7fff001fed13 = t545;
    *(uint8_t*)0x7fff001fed12 = t546;
    *(uint8_t*)0x7fff001fed11 = t547;
    *(uint64_t*)0x7fff001fed10 = v4304;

    // 0x18068ff14: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t548;
    *(uint8_t*)0x7fff001fecfe = t549;
    *(uint8_t*)0x7fff001fecfd = t550;
    *(uint8_t*)0x7fff001fecfc = t551;
    *(uint8_t*)0x7fff001fecfb = t552;
    *(uint8_t*)0x7fff001fecfa = t553;
    *(uint8_t*)0x7fff001fecf9 = t554;
    *(uint64_t*)0x7fff001fecf8 = v4317;

    // 0x18068ff22: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t555;
    *(uint8_t*)0x7fff001fed76 = t556;
    *(uint8_t*)0x7fff001fed75 = t557;
    *(uint8_t*)0x7fff001fed74 = t558;
    *(uint8_t*)0x7fff001fed73 = t559;
    *(uint8_t*)0x7fff001fed72 = t560;
    *(uint8_t*)0x7fff001fed71 = t561;
    *(uint64_t*)0x7fff001fed70 = v4330;

    // 0x18068ff37: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t562;
    *(uint8_t*)0x7fff001fecf6 = t563;
    *(uint8_t*)0x7fff001fecf5 = t564;
    *(uint8_t*)0x7fff001fecf4 = t565;
    *(uint8_t*)0x7fff001fecf3 = t566;
    *(uint8_t*)0x7fff001fecf2 = t567;
    *(uint8_t*)0x7fff001fecf1 = t568;
    *(uint64_t*)0x7fff001fecf0 = v4345;

    // 0x18068ff45: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4358;

    // 0x18068ff53: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t569;
    *(uint8_t*)0x7fff001fed9e = t570;
    *(uint8_t*)0x7fff001fed9d = t571;
    *(uint8_t*)0x7fff001fed9c = t572;
    *(uint8_t*)0x7fff001fed9b = t573;
    *(uint8_t*)0x7fff001fed9a = t574;
    *(uint8_t*)0x7fff001fed99 = t575;
    *(uint64_t*)0x7fff001fed98 = v4371;

    // 0x18068ff5e: mov qword ptr [r15 + rax], r10
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint64_t*)0xc0 = v4132;

    // 0x18068ff66: lea eax, [rsi + 0x290]
    *(bytes<0>*)<sym> = t576;

    // 0x18068ff71: and eax, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x18068ff73: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t578;

    // 0x18068ff7a: mov ecx, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x18068ff7d: adc ecx, 0
    *(bytes<0>*)<sym> = t580;

    // 0x18068ff89: and edx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x18068ff91: cmp edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t582;

    // 0x18068ff98: mov ecx, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x18068ff9f: movzx ecx, cx
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x18068ffbf: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t586;

    // 0x18068ffc3: and r8d, r14d
    *(bytes<0>*)<sym> = t587;

    // 0x18068ffc8: cmp r8d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x18068ffce: lea ecx, [rdx + r10]
    *(bytes<0>*)<sym> = t589;

    // 0x18068ffde: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t590;

    // 0x18068ffe8: and esi, edx
    *(bytes<0>*)<sym> = t591;

    // 0x18068ffea: add esi, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x180690001: lea r13d, [rcx + rdi]
    *(bytes<0>*)<sym> = t593;

    // 0x180690032: and edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x180690034: and r13d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x18069004b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t595;
    *(uint8_t*)0x7fff001fed06 = t596;
    *(uint8_t*)0x7fff001fed05 = t597;
    *(uint8_t*)0x7fff001fed04 = t598;
    *(uint8_t*)0x7fff001fed03 = t599;
    *(uint8_t*)0x7fff001fed02 = t600;
    *(uint8_t*)0x7fff001fed01 = t601;
    *(uint64_t*)0x7fff001fed00 = v4343;

    // 0x180690056: add r10d, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x18069005c: cmp eax, edx
    *(bytes<0>*)<sym> = t603;

    // 0x180690064: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069006a: add r10d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x180690096: and r12d, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x180690099: and ebx, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1806900a8: cmp esi, r12d
    *(bytes<0>*)<sym> = t606;

    // 0x1806900af: add r15d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1806900b4: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t608;

    // 0x1806900bf: and esi, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1806900c2: or esi, edi
    *(bytes<0>*)<sym> = t610;

    // 0x1806900c6: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806900d5: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806900e6: add edx, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1806900e8: add edx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x180690105: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t613;
    *(uint8_t*)0x7fff001fed0e = t614;
    *(uint8_t*)0x7fff001fed0d = t615;
    *(uint8_t*)0x7fff001fed0c = t616;
    *(uint8_t*)0x7fff001fed0b = t617;
    *(uint8_t*)0x7fff001fed0a = t618;
    *(uint8_t*)0x7fff001fed09 = t619;
    *(uint64_t*)0x7fff001fed08 = v5086;

    // 0x180690150: and esi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x180690163: imul r10d, r11d, 0x685e4f6
    *(bytes<0>*)<sym> = t621;

    // 0x18069016a: imul edi, edi, 0xfffffd7
    *(bytes<0>*)<sym> = t622;

    // 0x180690170: shr esi, 4
    *(bytes<0>*)<sym> = t623;

    // 0x180690173: imul esi, esi, 0xec2979d
    *(bytes<0>*)<sym> = t624;

    // 0x180690184: cmp rbx, r14
    *(bytes<0>*)<sym> = t625;

    // 0x18069018d: cmp r14, rax
    *(bytes<0>*)<sym> = t626;

    // 0x180690193: add esi, edi
    *(bytes<0>*)<sym> = t627;

    // 0x180690195: add esi, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x180690198: add ecx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x18069019a: add edx, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x18069019c: add r11d, edx
    *(bytes<0>*)<sym> = t631;

    // 0x1806901a2: add ecx, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x180690221: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t633;
    *(uint8_t*)0x7fff001fed26 = t634;
    *(uint8_t*)0x7fff001fed25 = t635;
    *(uint8_t*)0x7fff001fed24 = t636;
    *(uint8_t*)0x7fff001fed23 = t637;
    *(uint8_t*)0x7fff001fed22 = t638;
    *(uint8_t*)0x7fff001fed21 = t639;
    *(uint64_t*)0x7fff001fed20 = v5348;

    // 0x18069024d: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v5444;

    // 0x1806902a2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x1806902ad: and ecx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1806902b6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t649;
    *(uint8_t*)0x7fff001fedf6 = t650;
    *(uint8_t*)0x7fff001fedf5 = t651;
    *(uint8_t*)0x7fff001fedf4 = t652;
    *(uint8_t*)0x7fff001fedf3 = t653;
    *(uint8_t*)0x7fff001fedf2 = t654;
    *(uint8_t*)0x7fff001fedf1 = t655;
    *(uint64_t*)0x7fff001fedf0 = v5642;

    // 0x1806902c9: lea r8d, [r11 + 0x2a0]
    *(bytes<0>*)<sym> = t656;

    // 0x1806902d5: and r8d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1806902d8: cmp r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t658;

    // 0x1806902e0: mov eax, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x1806902e3: adc eax, 0
    *(bytes<0>*)<sym> = t660;

    // 0x1806902ef: and ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1806902f1: cmp ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t662;

    // 0x1806902f8: mov eax, r12d
    *(bytes<0>*)<sym> = t663;

    // 0x1806902ff: movzx eax, ax
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x18069036d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5895;

    // 0x18069039e: cmp rax, rdi
    *(bytes<0>*)<sym> = v5924;

    // 0x1806903a6: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5960;

    // 0x18069043c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6090;

    // 0x180690465: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v6146;

    // 0x1806904b7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x340187d4b5b456b5;

    // 0x1806904c4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6336;

    // 0x1806904cb: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t666;
    *(uint8_t*)0x7fff001fee26 = t667;
    *(uint8_t*)0x7fff001fee25 = t668;
    *(uint8_t*)0x7fff001fee24 = t669;
    *(uint8_t*)0x7fff001fee23 = t653;
    *(uint8_t*)0x7fff001fee22 = t654;
    *(uint8_t*)0x7fff001fee21 = t655;
    *(uint64_t*)0x7fff001fee20 = v6354;

    // 0x1806904df: lea r13d, [r11 + rax]
    *(bytes<0>*)<sym> = t670;

    // 0x1806904e8: and r13d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x1806904ed: cmp r13d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1806904f3: lea eax, [rcx + r14]
    *(bytes<0>*)<sym> = t673;

    // 0x180690503: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t674;

    // 0x18069050c: and esi, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x18069050e: add esi, r12d
    *(bytes<0>*)<sym> = t676;

    // 0x18069053d: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t677;

    // 0x180690562: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t678;
    *(uint8_t*)0x7fff001fedbe = t679;
    *(uint8_t*)0x7fff001fedbd = t680;
    *(uint8_t*)0x7fff001fedbc = t681;
    *(uint8_t*)0x7fff001fedbb = t682;
    *(uint8_t*)0x7fff001fedba = t683;
    *(uint8_t*)0x7fff001fedb9 = t684;
    *(uint64_t*)0x7fff001fedb8 = v6560;

    // 0x180690569: mov esi, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x180690571: and esi, eax
    *(bytes<0>*)<sym> = t686;

    // 0x180690573: and edx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180690575: and edi, eax
    *(bytes<0>*)<sym> = t687;

    // 0x18069058d: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t688;

    // 0x180690591: and eax, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x180690596: cmp esi, edx
    *(bytes<0>*)<sym> = t690;

    // 0x18069059f: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806905a5: add r9d, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x1806905d3: and esi, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1806905d5: and r12d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1806905e2: cmp eax, esi
    *(bytes<0>*)<sym> = t693;

    // 0x1806905e7: add r11d, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x1806905ec: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t695;

    // 0x1806905f6: and eax, r15d
    *(bytes<0>*)<sym> = t696;

    // 0x1806905f9: or eax, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x1806905fd: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069060b: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069061d: add r9d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x180690620: add r9d, eax
    *(bytes<0>*)<sym> = t699;

    // 0x180690642: and ecx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x18069064a: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t701;
    *(uint8_t*)0x7fff001fed1e = t702;
    *(uint8_t*)0x7fff001fed1d = t703;
    *(uint8_t*)0x7fff001fed1c = t704;
    *(uint8_t*)0x7fff001fed1b = t705;
    *(uint8_t*)0x7fff001fed1a = t706;
    *(uint8_t*)0x7fff001fed19 = t707;
    *(uint64_t*)0x7fff001fed18 = v6958;

    // 0x180690659: shr ecx, 4
    *(bytes<0>*)<sym> = t708;

    // 0x18069065c: imul ecx, ecx, 0xe8e82a5
    *(bytes<0>*)<sym> = t709;

    // 0x180690662: imul edx, eax, 0x47
    *(bytes<0>*)<sym> = t710;

    // 0x180690665: add edx, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x18069066e: imul ecx, esi, 0x515645a
    *(bytes<0>*)<sym> = t712;

    // 0x180690674: add edx, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x180690684: add edi, edx
    *(bytes<0>*)<sym> = t714;

    // 0x180690694: add edx, edi
    *(bytes<0>*)<sym> = t715;

    // 0x1806906bd: cmp rax, rsi
    *(bytes<0>*)<sym> = t716;

    // 0x1806906c4: add edi, edx
    *(bytes<0>*)<sym> = t717;

    // 0x1806906c8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t718;

    // 0x1806906ce: add eax, edi
    *(bytes<0>*)<sym> = t719;

    // 0x180690755: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t720;
    *(uint8_t*)0x7fff001fedde = t721;
    *(uint8_t*)0x7fff001feddd = t722;
    *(uint8_t*)0x7fff001feddc = t723;
    *(uint8_t*)0x7fff001feddb = t724;
    *(uint8_t*)0x7fff001fedda = t725;
    *(uint8_t*)0x7fff001fedd9 = t726;
    *(uint64_t*)0x7fff001fedd8 = v7218;

    // 0x18069077b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t727;
    *(uint8_t*)0x7fff001fedb6 = t728;
    *(uint8_t*)0x7fff001fedb5 = t729;
    *(uint8_t*)0x7fff001fedb4 = t730;
    *(uint8_t*)0x7fff001fedb3 = t731;
    *(uint8_t*)0x7fff001fedb2 = t732;
    *(uint8_t*)0x7fff001fedb1 = t733;
    *(uint64_t*)0x7fff001fedb0 = v7325;

    // 0x1806907cd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t734;

    // 0x1806907d8: and ecx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x1806907da: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t736;
    *(uint8_t*)0x7fff001fee2e = t737;
    *(uint8_t*)0x7fff001fee2d = t738;
    *(uint8_t*)0x7fff001fee2c = t739;
    *(uint8_t*)0x7fff001fee2b = t740;
    *(uint8_t*)0x7fff001fee2a = t741;
    *(uint8_t*)0x7fff001fee29 = t742;
    *(uint64_t*)0x7fff001fee28 = v7516;

    // 0x1806907e2: or eax, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1806907e4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t744;
    *(uint8_t*)0x7fff001fee26 = t745;
    *(uint8_t*)0x7fff001fee25 = t746;
    *(uint8_t*)0x7fff001fee24 = t747;
    *(uint8_t*)0x7fff001fee23 = t748;
    *(uint8_t*)0x7fff001fee22 = t749;
    *(uint8_t*)0x7fff001fee21 = t750;
    *(uint64_t*)0x7fff001fee20 = v7537;

    // 0x18069081b: cmp rax, 0x10
    *(bytes<0>*)<sym> = t751;

    // 0x180690823: adc r12d, 0
    *(bytes<0>*)<sym> = t752;

    // 0x180690831: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t753;
    *(uint8_t*)0x7fff001fee1e = t754;
    *(uint8_t*)0x7fff001fee1d = t755;
    *(uint8_t*)0x7fff001fee1c = t756;
    *(uint8_t*)0x7fff001fee1b = t757;
    *(uint8_t*)0x7fff001fee1a = t758;
    *(uint8_t*)0x7fff001fee19 = t759;
    *(uint64_t*)0x7fff001fee18 = v7624;

    // 0x18069083a: lea r12d, [rcx + rax]
    *(bytes<0>*)<sym> = t760;

    // 0x180690843: and r12d, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x180690848: cmp r12d, eax
    *(bytes<0>*)<sym> = t762;

    // 0x180690852: add edx, ecx
    *(bytes<0>*)<sym> = t763;

    // 0x180690860: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t764;

    // 0x180690869: and eax, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x18069086b: add eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t766;

    // 0x1806908a1: sub qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t767;
    *(uint8_t*)0x7fff001fede6 = t768;
    *(uint8_t*)0x7fff001fede5 = t769;
    *(uint8_t*)0x7fff001fede4 = t770;
    *(uint8_t*)0x7fff001fede3 = t771;
    *(uint8_t*)0x7fff001fede2 = t772;
    *(uint8_t*)0x7fff001fede1 = t773;
    *(uint64_t*)0x7fff001fede0 = t774;

    // 0x1806908d1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1806908d9: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069090f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x18069091c: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x180690930: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069093c: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069096f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v8200;

    // 0x1806909e2: cmp r9, r8
    *(bytes<0>*)<sym> = 0xff9ba00000000000;

    // 0x1806909ec: cmp r8, rax
    *(bytes<0>*)<sym> = 0x43988000000000;

    // 0x180690ad0: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x24;
    *(uint8_t*)0x7fff001fed3e = 0x20;
    *(uint8_t*)0x7fff001fed3d = 0xc7;
    *(uint8_t*)0x7fff001fed3c = 0xaa;
    *(uint8_t*)0x7fff001fed3b = 0x61;
    *(uint8_t*)0x7fff001fed3a = 0x19;
    *(uint8_t*)0x7fff001fed39 = 0x84;
    *(uint64_t*)0x7fff001fed38 = v8564;

    // 0x180690b03: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x16194ead9b2e8578;

    // 0x180690ba7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x82;
    *(uint8_t*)0x7fff001feda6 = 0x6b;
    *(uint8_t*)0x7fff001feda5 = 0xab;
    *(uint8_t*)0x7fff001feda4 = 0xcd;
    *(uint8_t*)0x7fff001feda3 = 0x3d;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0xaf;
    *(uint64_t*)0x7fff001feda0 = v8889;

    // 0x180690bcb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8932;

    // 0x180690c1b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t775;
    *(uint8_t*)0x7fff001fedbe = t776;
    *(uint8_t*)0x7fff001fedbd = t777;
    *(uint8_t*)0x7fff001fedbc = t778;
    *(uint8_t*)0x7fff001fedbb = t779;
    *(uint8_t*)0x7fff001fedba = t780;
    *(uint8_t*)0x7fff001fedb9 = t781;
    *(uint64_t*)0x7fff001fedb8 = v9022;

    // 0x180690c22: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9040;

    // 0x180690c31: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9064;

    // 0x180690c3b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9060;

    // 0x180690cb6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9216;

    // 0x180690cd3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9261;

    // 0x180690d1d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9350;

    // 0x180690d34: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9276;

    // 0x180690d6c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa0fe546526434cde;

    // 0x180690d73: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9472;

    // 0x180690db3: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x30;
    *(uint8_t*)0x7fff001fed36 = 0xb6;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x83;
    *(uint8_t*)0x7fff001fed33 = 0x18;
    *(uint8_t*)0x7fff001fed32 = 0xc4;
    *(uint8_t*)0x7fff001fed31 = 0xda;
    *(uint64_t*)0x7fff001fed30 = v9549;

    // 0x180690e0d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x14;
    *(uint8_t*)0x7fff001fedc6 = 0xa7;
    *(uint8_t*)0x7fff001fedc5 = 0x46;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0x93;
    *(uint8_t*)0x7fff001fedc2 = 0xbd;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v9664;

    // 0x180690e18: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9536;

    // 0x180690e49: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9741;

    // 0x180690e53: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9761;

    // 0x180690edc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x5f;
    *(uint8_t*)0x7fff001fee16 = 0x5d;
    *(uint8_t*)0x7fff001fee15 = 0x9a;
    *(uint8_t*)0x7fff001fee14 = 0x7a;
    *(uint8_t*)0x7fff001fee13 = 0xad;
    *(uint8_t*)0x7fff001fee12 = 0xbc;
    *(uint8_t*)0x7fff001fee11 = 0x13;
    *(uint64_t*)0x7fff001fee10 = v9941;

    // 0x180690f0a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9983;

    // 0x180690f12: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10001;

    // 0x1806911b3: cmp r11, r10
    *(bytes<0>*)<sym> = v10696;

    // 0x1806911be: cmp r10, rcx
    *(bytes<0>*)<sym> = v10720;

    // 0x1806912b5: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806912c9: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806912d2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806912e4: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806912f1: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5f;
    *(uint8_t*)0x7fff001fee46 = 0x5d;
    *(uint8_t*)0x7fff001fee45 = 0x9a;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0x13;
    *(uint64_t*)0x7fff001fee40 = v11220;

    // 0x1806912f4: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t782;
    *(uint8_t*)0x7fff001fee7e = t783;
    *(uint8_t*)0x7fff001fee7d = t784;
    *(uint8_t*)0x7fff001fee7c = t785;
    *(uint8_t*)0x7fff001fee7b = t786;
    *(uint8_t*)0x7fff001fee7a = t787;
    *(uint8_t*)0x7fff001fee79 = t788;
    *(uint64_t*)0x7fff001fee78 = v10363;

    // 0x1806914ef: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t789;
    *(uint8_t*)0x7fff001feebe = t790;
    *(uint8_t*)0x7fff001feebd = t791;
    *(uint8_t*)0x7fff001feebc = t792;
    *(uint8_t*)0x7fff001feebb = t793;
    *(uint8_t*)0x7fff001feeba = t794;
    *(uint8_t*)0x7fff001feeb9 = t795;
    *(uint64_t*)0x7fff001feeb8 = v11818;

    // 0x18069154b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11905;

    // 0x180691563: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11950;

    // 0x180691584: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12001;

    // 0x1806915b6: mov qword ptr [rsi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12071;

    // 0x18069161b: mov qword ptr [rsi + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t796;
    *(uint8_t*)0x7fff001feee6 = t797;
    *(uint8_t*)0x7fff001feee5 = t798;
    *(uint8_t*)0x7fff001feee4 = t799;
    *(uint8_t*)0x7fff001feee3 = t800;
    *(uint8_t*)0x7fff001feee2 = t801;
    *(uint8_t*)0x7fff001feee1 = t802;
    *(uint64_t*)0x7fff001feee0 = v12176;

    // 0x180691694: mov qword ptr [rsi + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t803;
    *(uint8_t*)0x7fff001feefe = t804;
    *(uint8_t*)0x7fff001feefd = t805;
    *(uint8_t*)0x7fff001feefc = t806;
    *(uint8_t*)0x7fff001feefb = t807;
    *(uint8_t*)0x7fff001feefa = t808;
    *(uint8_t*)0x7fff001feef9 = t809;
    *(uint64_t*)0x7fff001feef8 = v12293;

    // 0x1806916b0: mov qword ptr [rsi + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12328;

    // 0x18069171c: mov qword ptr [rsi + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12467;

    // 0x18069175e: mov qword ptr [rsi + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v12536;

    // 0x18069178b: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12585;

    // 0x1803bcdd2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1803bcdd7;

    // 0x1803bcddf: call 0x180198c33
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1803bcde4;

    // 0x180198c33: push r15
    *(uint8_t*)0x7fff001feff7 = t810;
    *(uint8_t*)0x7fff001feff6 = t811;
    *(uint8_t*)0x7fff001feff5 = t812;
    *(uint8_t*)0x7fff001feff4 = t813;
    *(uint8_t*)0x7fff001feff3 = t814;
    *(uint8_t*)0x7fff001feff2 = t815;
    *(uint8_t*)0x7fff001feff1 = t816;
    *(uint64_t*)0x7fff001feff0 = v12738;

    // 0x180198c35: push r14
    *(uint8_t*)0x7fff001fefef = t817;
    *(uint8_t*)0x7fff001fefee = t818;
    *(uint8_t*)0x7fff001fefed = t819;
    *(uint8_t*)0x7fff001fefec = t820;
    *(uint8_t*)0x7fff001fefeb = t821;
    *(uint8_t*)0x7fff001fefea = t822;
    *(uint8_t*)0x7fff001fefe9 = t823;
    *(uint64_t*)0x7fff001fefe8 = v12742;

    // 0x180198c37: push r13
    *(uint8_t*)0x7fff001fefe7 = t824;
    *(uint8_t*)0x7fff001fefe6 = t825;
    *(uint8_t*)0x7fff001fefe5 = t826;
    *(uint8_t*)0x7fff001fefe4 = t827;
    *(uint8_t*)0x7fff001fefe3 = t828;
    *(uint8_t*)0x7fff001fefe2 = t829;
    *(uint8_t*)0x7fff001fefe1 = t830;
    *(uint64_t*)0x7fff001fefe0 = v12762;

    // 0x180198c39: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12752;

    // 0x180198c3b: push rsi
    *(uint8_t*)0x7fff001fefd7 = t831;
    *(uint8_t*)0x7fff001fefd6 = t832;
    *(uint8_t*)0x7fff001fefd5 = t833;
    *(uint8_t*)0x7fff001fefd4 = t834;
    *(uint8_t*)0x7fff001fefd3 = t835;
    *(uint8_t*)0x7fff001fefd2 = t836;
    *(uint8_t*)0x7fff001fefd1 = t837;
    *(uint64_t*)0x7fff001fefd0 = v12758;

    // 0x180198c3c: push rdi
    *(uint8_t*)0x7fff001fefcf = t838;
    *(uint8_t*)0x7fff001fefce = t839;
    *(uint8_t*)0x7fff001fefcd = t840;
    *(uint8_t*)0x7fff001fefcc = t841;
    *(uint8_t*)0x7fff001fefcb = t842;
    *(uint8_t*)0x7fff001fefca = t843;
    *(uint8_t*)0x7fff001fefc9 = t844;
    *(uint64_t*)0x7fff001fefc8 = v12716;

    // 0x180198c3d: push rbp
    *(uint8_t*)0x7fff001fefc7 = t845;
    *(uint8_t*)0x7fff001fefc6 = t846;
    *(uint8_t*)0x7fff001fefc5 = t847;
    *(uint8_t*)0x7fff001fefc4 = t848;
    *(uint8_t*)0x7fff001fefc3 = t849;
    *(uint8_t*)0x7fff001fefc2 = t850;
    *(uint8_t*)0x7fff001fefc1 = t851;
    *(uint64_t*)0x7fff001fefc0 = v12772;

    // 0x180198c3e: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12750;

    // 0x180198c43: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12732;

    // 0x180198d08: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t852;
    *(uint8_t*)0x7fff001fefa6 = t853;
    *(uint8_t*)0x7fff001fefa5 = t854;
    *(uint8_t*)0x7fff001fefa4 = t855;
    *(uint8_t*)0x7fff001fefa3 = t856;
    *(uint8_t*)0x7fff001fefa2 = t857;
    *(uint8_t*)0x7fff001fefa1 = t858;
    *(uint64_t*)0x7fff001fefa0 = v13042;

    // 0x180198d13: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x8d;
    *(uint64_t*)0x7fff001fef78 = 0x180198d15;

    // 0x2d693c43328710c1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t859;
    *(uint8_t*)0x2d693c43328710c1 = t859;

    // 0x2d693c43328710c3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t860;
    *(uint8_t*)0x2d693c43328710c1 = t860;

    // 0x2d693c43328710c5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t861;
    *(uint8_t*)0x2d693c43328710c1 = t861;

    // 0x2d693c43328710c7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t862;
    *(uint8_t*)0x2d693c43328710c1 = t862;

    // 0x2d693c43328710c9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t863;
    *(uint8_t*)0x2d693c43328710c1 = t863;

    // 0x2d693c43328710cb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t864;
    *(uint8_t*)0x2d693c43328710c1 = t864;

    // 0x2d693c43328710cd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t865;
    *(uint8_t*)0x2d693c43328710c1 = t865;

    // 0x2d693c43328710cf: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t866;
    *(uint8_t*)0x2d693c43328710c1 = t866;

    // 0x2d693c43328710d1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t867;
    *(uint8_t*)0x2d693c43328710c1 = t867;

    // 0x2d693c43328710d3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t868;
    *(uint8_t*)0x2d693c43328710c1 = t868;

    // 0x2d693c43328710d5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t869;
    *(uint8_t*)0x2d693c43328710c1 = t869;

    // 0x2d693c43328710d7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t870;
    *(uint8_t*)0x2d693c43328710c1 = t870;

    // 0x2d693c43328710d9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t871;
    *(uint8_t*)0x2d693c43328710c1 = t871;

    // 0x2d693c43328710db: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t872;
    *(uint8_t*)0x2d693c43328710c1 = t872;

    // 0x2d693c43328710dd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t873;
    *(uint8_t*)0x2d693c43328710c1 = t873;

    // 0x2d693c43328710df: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t874;
    *(uint8_t*)0x2d693c43328710c1 = t874;

    // 0x2d693c43328710e1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t875;
    *(uint8_t*)0x2d693c43328710c1 = t875;

    // 0x2d693c43328710e3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t876;
    *(uint8_t*)0x2d693c43328710c1 = t876;

    // 0x2d693c43328710e5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t877;
    *(uint8_t*)0x2d693c43328710c1 = t877;

    // 0x2d693c43328710e7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t878;
    *(uint8_t*)0x2d693c43328710c1 = t878;

    // 0x2d693c43328710e9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t879;
    *(uint8_t*)0x2d693c43328710c1 = t879;

    // 0x2d693c43328710eb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t880;
    *(uint8_t*)0x2d693c43328710c1 = t880;

    // 0x2d693c43328710ed: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t881;
    *(uint8_t*)0x2d693c43328710c1 = t881;

    // 0x2d693c43328710ef: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t882;
    *(uint8_t*)0x2d693c43328710c1 = t882;

    // 0x2d693c43328710f1: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t883;
    *(uint8_t*)0x2d693c43328710c1 = t883;

    // 0x2d693c43328710f3: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t884;
    *(uint8_t*)0x2d693c43328710c1 = t884;

    // 0x2d693c43328710f5: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t885;
    *(uint8_t*)0x2d693c43328710c1 = t885;

    // 0x2d693c43328710f7: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t886;
    *(uint8_t*)0x2d693c43328710c1 = t886;

    // 0x2d693c43328710f9: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t887;
    *(uint8_t*)0x2d693c43328710c1 = t887;

    // 0x2d693c43328710fb: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t888;
    *(uint8_t*)0x2d693c43328710c1 = t888;

    // 0x2d693c43328710fd: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t889;
    *(uint8_t*)0x2d693c43328710c1 = t889;

    // 0x2d693c43328710ff: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t890;
    *(uint8_t*)0x2d693c43328710c1 = t890;

    // 0x2d693c4332871101: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t891;
    *(uint8_t*)0x2d693c43328710c1 = t891;

    // 0x2d693c4332871103: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t892;
    *(uint8_t*)0x2d693c43328710c1 = t892;

    // 0x2d693c4332871105: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t893;
    *(uint8_t*)0x2d693c43328710c1 = t893;

    // 0x2d693c4332871107: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t894;
    *(uint8_t*)0x2d693c43328710c1 = t894;

    // 0x2d693c4332871109: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t895;
    *(uint8_t*)0x2d693c43328710c1 = t895;

    // 0x2d693c433287110b: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t896;
    *(uint8_t*)0x2d693c43328710c1 = t896;

    // 0x2d693c433287110d: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t897;
    *(uint8_t*)0x2d693c43328710c1 = t897;

    // 0x2d693c433287110f: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t898;
    *(uint8_t*)0x2d693c43328710c1 = t898;

    // 0x2d693c4332871111: add byte ptr [rax], al
    *(uint8_t*)0x2d693c43328710c1 = t899;
    *(uint8_t*)0x2d693c43328710c1 = t899;
```
