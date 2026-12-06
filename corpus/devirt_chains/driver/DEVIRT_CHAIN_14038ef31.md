# Devirtualized pseudocode — chain driver_14038ef31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038ef31` |
| seed | `0xa99468e65656f6fa` |
| insns_emulated | `4782` |
| expected_insns | `2294` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2199 |
| raw mem_writes | 6523 |
| stmts after lifting | 4024 |
| constant-only writes before fold | 2090 |
| constant-only writes after fold  | 2090 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1524 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x7fff001ff078
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258be
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3328)
    t2 = (v3352 >> 0x1a)
    t3 = zext<?>(v3388)
    t4 = zext<?>(v3398)
    t5 = (v3419 >> 0x1b)
    t6 = concat(0x0, (((~(v3455) & ~(v3459)) == 1) ? 0x1 : 0x0))
    t7 = (v3514 >> 0x36)
    t8 = zext<?>(v3523)
    t9 = (v3532 >> 0x35)
   t10 = zext<?>(v3581)
   t11 = zext<?>(v3594)
   t12 = zext<?>(v3616)
   t13 = (v3595 << 0x1b)
   t14 = zext<?>(v3640)
   t15 = zext<?>(v3649)
   t16 = concat(0x0, (((~(v3666) & ~(v3670)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3674)
   t18 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3693)
   t20 = zext<?>(v3701)
   t21 = zext<?>(v3709)
   t22 = (v3773 + v3633)
   t23 = (v3777 << 0x36)
   t24 = (v3775 & v3786)
   t25 = (v3788 | v3779)
   t26 = (v3806 - v3795)
   t27 = (v3834 + v3813)
   t28 = (v3855 * v3865)
   t29 = zext<?>(v3884)
   t30 = zext<?>(v3887)
   t31 = (v3895 >> 0x1b)
   t32 = concat(0x0, (((~(v3913) & ~(v3917)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3921)
   t34 = zext<?>(v3930)
   t35 = zext<?>(v3939)
   t36 = zext<?>(v3948)
   t37 = zext<?>(v3957)
   t38 = zext<?>(v3966)
   t39 = (v3958 << 0x1b)
   t40 = (v3888 | v3974)
   t41 = (v3878 >> 0x36)
   t42 = concat(0x0, (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4012)
   t44 = concat(0x0, ((v4033 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4037)
   t46 = zext<?>(v4045)
   t47 = zext<?>(v4053)
   t48 = zext<?>(v4062)
   t49 = (v3981 & v4071)
   t50 = (v4063 << 0x36)
   t51 = (v4073 | v4080)
   t52 = (v4096 ^ v4094)
   t53 = (v4098 * v4094)
   t54 = (v4109 >> 0x3c)
   t55 = (v4118 >> 0x20)
   t56 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t57 = (v4127 ^ v4105)
   t58 = (v4134 * v4094)
   t59 = (v4147 ^ v4145)
   t60 = (v4149 * v4145)
   t61 = (v4160 >> 0x3c)
   t62 = (v4169 >> 0x20)
   t63 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t64 = (v4178 ^ v4156)
   t65 = (v4185 * v4145)
   t66 = (v4192 ^ v4141)
   t67 = (v4205 ^ v4203)
   t68 = (v4207 * v4203)
   t69 = (v4218 >> 0x3c)
   t70 = (v4227 >> 0x20)
   t71 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t72 = (v4243 ^ v4196)
   t73 = (v4236 ^ v4214)
   t74 = (v4252 * v4203)
   t75 = (v4259 ^ v4141)
   t76 = (v4270 ^ v4263)
   t77 = (v4272 | v4245)
   t78 = concat(0x0, ((v4291 == 1) ? 0x1 : 0x0))
   t79 = (v4087 ^ v4295)
   t80 = (v4297 * v4295)
   t81 = (v4308 >> 0x3c)
   t82 = (v4317 >> 0x20)
   t83 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t84 = (v4326 ^ v4304)
   t85 = (v4333 * v4295)
   t86 = (v4340 ^ v4141)
   t87 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4365)
   t89 = (v4366 * v3836)
   t90 = (v4390 * v4388)
   t91 = (v4388 * v4373)
   t92 = (v4396 + v4392)
   t93 = (v4410 + v4400)
   t94 = (v4943 >> 0x21)
   t95 = (v4992 & v4990)
   t96 = (v5863 ^ v5861)
   t97 = (v5865 * v5861)
   t98 = (v5876 >> 0x3c)
   t99 = (v5885 >> 0x20)
  t100 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
  t101 = (v5903 ^ v5901)
  t102 = (v5905 * v5901)
  t103 = (v5916 >> 0x3c)
  t104 = (v5925 >> 0x20)
  t105 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
  t106 = (v5894 ^ v5872)
  t107 = (v5941 * v5861)
  t108 = (v5934 ^ v5912)
  t109 = (v5952 * v5901)
  t110 = (v5948 ^ v5959)
  t111 = (v5970 ^ v5963)
  t112 = (v5981 ^ v5979)
  t113 = (v5983 * v5979)
  t114 = (v5994 >> 0x3c)
  t115 = (v6003 >> 0x20)
  t116 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
  t117 = (v6012 ^ v5990)
  t118 = (v6019 * v5979)
  t119 = (v6026 ^ v5959)
  t120 = (v6037 ^ v6030)
  t121 = (v6048 ^ v6046)
  t122 = (v6050 * v6046)
  t123 = (v6061 >> 0x3c)
  t124 = (v6070 >> 0x20)
  t125 = (v6072 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
  t126 = (v6039 | v5972)
  t127 = (v6079 ^ v6057)
  t128 = (v6093 * v6046)
  t129 = (v6100 ^ v5959)
  t130 = (v6111 ^ v6104)
  t131 = (v6113 | v6086)
  t132 = concat(0x0, ((v6182 == 1) ? 0x1 : 0x0))
  t133 = (v4483 ^ v6188)
  t134 = (v6190 * v6188)
  t135 = (v6201 >> 0x3c)
  t136 = (v6210 >> 0x20)
  t137 = (v6212 >> (zext<64>(extract<7:0>(v6203)) & 0x3f))
  t138 = zext<?>(v6226)
  t139 = (v6219 ^ v6197)
  t140 = (v6245 * v6188)
  t141 = (v6252 ^ v5959)
  t142 = (v6256 - v6263)
  t143 = (v6279 + v6271)
  t144 = (v6281 * v6227)
  t145 = (v6289 + v6263)
  t146 = (v6321 - v6293)
  t147 = -(v6361)
  t148 = (v6389 ^ v6385)
  t149 = (v6391 * v6385)
  t150 = (v6402 >> 0x3c)
  t151 = (v6411 >> 0x20)
  t152 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
  t153 = (v6427 + v6377)
  t154 = (v6420 ^ v6398)
  t155 = (v6437 * v6385)
  t156 = (v6450 ^ v6448)
  t157 = (v6452 * v6448)
  t158 = (v6463 >> 0x3c)
  t159 = (v6472 >> 0x20)
  t160 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
  t161 = (v6481 ^ v6459)
  t162 = (v6488 * v6448)
  t163 = (v6495 ^ v6444)
  t164 = (v6508 ^ v6506)
  t165 = (v6510 * v6506)
  t166 = (v6521 >> 0x3c)
  t167 = (v6530 >> 0x20)
  t168 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
  t169 = (v6546 ^ v6499)
  t170 = (v6539 ^ v6517)
  t171 = (v6555 * v6506)
  t172 = (v6562 ^ v6444)
  t173 = (v6573 ^ v6566)
  t174 = (v6575 | v6548)
  t175 = (v6591 ^ v6589)
  t176 = (v6593 * v6589)
  t177 = (v6604 >> 0x3c)
  t178 = (v6613 >> 0x20)
  t179 = (v6615 >> (zext<64>(extract<7:0>(v6606)) & 0x3f))
  t180 = (v6622 ^ v6600)
  t181 = (v6629 * v6589)
  t182 = (v6636 ^ v6444)
  t183 = (v6647 ^ v6640)
  t184 = (v6649 | v6582)
  t185 = concat(0x0, ((v6689 == 1) ? 0x1 : 0x0))
  t186 = (v6704 ^ v6702)
  t187 = (v6706 * v6702)
  t188 = (v6717 >> 0x3c)
  t189 = (v6726 >> 0x20)
  t190 = (v6728 >> (zext<64>(extract<7:0>(v6719)) & 0x3f))
  t191 = (v6735 ^ v6713)
  t192 = (v6742 * v6702)
  t193 = (v6749 ^ v6444)
  t194 = (v6771 - v6293)
  t195 = (v6805 + v6797)
  t196 = (v6293 + v4431)
  t197 = (v6847 + v6839)
  t198 = (v6882 * v6884)
  t199 = (v6890 | v6892)
  t200 = (v6901 * v6884)
  t201 = (v6909 * v6907)
  t202 = (v6911 + v6886)
  t203 = (v6903 * v6880)
  t204 = (v6927 * v6884)
  t205 = (v6961 + v6923)
  t206 = (v6999 * v6907)
  t207 = (v6929 + v6387)
  t208 = (v7005 + v6991)
  t209 = (v7001 + v6991)
  t210 = (v7119 - v7121)
  t211 = (v7205 + v7121)
  t212 = (v7265 * v7230)
  t213 = (v7286 + v7272)
  t214 = (v7302 * v7312)
  t215 = (v7391 + v7383)
  t216 = (v7376 * v7393)
  t217 = (v7383 - v7401)
  t218 = (v7413 + v7405)
  t219 = (v7439 - v7401)
  t220 = (v7431 + v7401)
  t221 = concat(extract<63:8>(v7736), 0x0)
  t222 = (v8072 * v8079)
  t223 = (v8085 - v8081)
  t224 = (v8079 - v8081)
  t225 = (v8132 + v3795)
  t226 = (v8142 * v8134)
  t227 = (v8144 + v8116)
  t228 = (v8192 - v8185)
  t229 = (v8202 + v8194)
  t230 = (v8214 + v8222)
  t231 = (v8254 - v8247)
  t232 = (v8264 + v8256)
  t233 = (v8276 + v8284)
  t234 = (v8432 * v6227)
  t235 = (v8426 - v8440)
  t236 = (v8452 + v8444)
  t237 = concat(extract<63:8>(v8466), 0x1)
  t238 = zext<?>(v8505)
  t239 = (v8526 - v8510)
  t240 = (v8528 - v8522)
  t241 = (v8546 + v8544)
  t242 = (v8613 + v8605)
  t243 = (v8635 + v8627)
  t244 = (v8649 + v8440)
  t245 = (v8697 + v8689)
  t246 = (v8699 + v6861)
  t247 = (v10141 ^ v10139)
  t248 = (v10145 * v10139)
  t249 = (v10156 >> 0x3c)
  t250 = (v10165 >> 0x20)
  t251 = (v10167 >> (zext<64>(extract<7:0>(v10158)) & 0x3f))
  t252 = (v10183 ^ v10181)
  t253 = (v10187 * v10181)
  t254 = (v10198 >> 0x3c)
  t255 = (v10207 >> 0x20)
  t256 = (v10209 >> (zext<64>(extract<7:0>(v10200)) & 0x3f))
  t257 = (v10174 ^ v10152)
  t258 = (v10223 * v10139)
  t259 = (v10216 ^ v10194)
  t260 = (v10234 * v10181)
  t261 = (v10241 ^ v10230)
  t262 = (v10252 ^ v10245)
  t263 = (v10274 ^ v10261)
  t264 = (v10276 * v10261)
  t265 = (v10287 >> 0x3c)
  t266 = (v10296 >> 0x20)
  t267 = (v10298 >> (zext<64>(extract<7:0>(v10289)) & 0x3f))
  t268 = (v10305 ^ v10283)
  t269 = (v10312 * v10261)
  t270 = (v10319 ^ v10230)
  t271 = (v10330 ^ v10323)
  t272 = (v10332 | v10254)
  t273 = concat(0x0, ((v10415 == 1) ? 0x1 : 0x0))
  t274 = (v10421 ^ v10419)
  t275 = (v10423 * v10419)
  t276 = (v10434 >> 0x3c)
  t277 = (v10443 >> 0x20)
  t278 = (v10445 >> (zext<64>(extract<7:0>(v10436)) & 0x3f))
  t279 = (v10452 ^ v10430)
  t280 = (v10459 * v10419)
  t281 = (v10466 ^ v10230)
  t282 = concat(0x0, ((v10492 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v10496)
  t284 = (v10497 | v10960)
  t285 = (v12221 ^ v12217)
  t286 = (v12223 * v12217)
  t287 = (v12234 >> 0x3c)
  t288 = (v12243 >> 0x20)
  t289 = (v12245 >> (zext<64>(extract<7:0>(v12236)) & 0x3f))
  t290 = (v12252 ^ v12230)
  t291 = (v12269 * v12217)
  t292 = (v12282 ^ v12280)
  t293 = (v12284 * v12280)
  t294 = (v12295 >> 0x3c)
  t295 = (v12304 >> 0x20)
  t296 = (v12306 >> (zext<64>(extract<7:0>(v12297)) & 0x3f))
  t297 = (v12313 ^ v12291)
  t298 = (v12320 * v12280)
  t299 = (v12276 ^ v12327)
  t300 = (v12340 ^ v12338)
  t301 = (v12342 * v12338)
  t302 = (v12353 >> 0x3c)
  t303 = (v12362 >> 0x20)
  t304 = (v12364 >> (zext<64>(extract<7:0>(v12355)) & 0x3f))
  t305 = (v12378 ^ v12331)
  t306 = (v12371 ^ v12349)
  t307 = (v12387 * v12338)
  t308 = (v12394 ^ v12327)
  t309 = (v12405 ^ v12398)
  t310 = (v12407 | v12380)
  t311 = (v12423 ^ v12421)
  t312 = (v12425 * v12421)
  t313 = (v12436 >> 0x3c)
  t314 = (v12445 >> 0x20)
  t315 = (v12447 >> (zext<64>(extract<7:0>(v12438)) & 0x3f))
  t316 = (v12454 ^ v12432)
  t317 = (v12461 * v12421)
  t318 = (v12468 ^ v12327)
  t319 = (v12479 ^ v12472)
  t320 = (v12481 | v12414)
  t321 = concat(0x0, ((v12530 == 1) ? 0x1 : 0x0))
  t322 = (v12665 ^ v12663)
  t323 = (v12667 * v12663)
  t324 = (v12678 >> 0x3c)
  t325 = (v12687 >> 0x20)
  t326 = (v12689 >> (zext<64>(extract<7:0>(v12680)) & 0x3f))
  t327 = zext<?>(v12718)
  t328 = (v12696 ^ v12674)
  t329 = (v12737 * v12663)
  t330 = (v12744 ^ v12327)
  t331 = (v12787 - v12205)
  t332 = (v12789 - v12514)
  t333 = (v12805 + v12797)
  t334 = (v12205 + v12017)
  t335 = (v12815 + v12514)
  t336 = (v12831 + v12823)
  t337 = (v12807 * v12719)
  t338 = (v12833 + v12841)
  t339 = (v12994 & 0xffffffffffffff00)
  t340 = (v13003 | v12996)
  t341 = (v13012 * v13005)
  t342 = (v13033 | v12996)
  t343 = (v13035 * v13055)
  t344 = (v13057 + v13014)
  t345 = (v13197 | v13042)
  t346 = (v13199 * v13055)
  t347 = (v13206 + v13210)
  t348 = (v13354 | v13356)
  t349 = (v13358 * v13365)
  t350 = (v13367 + v13210)
  t351 = (v13005 * v13365)
  t352 = (v13555 | v13356)
  t353 = (v13557 * v13564)
  t354 = (v13566 + v13210)
  t355 = (v13732 | v13356)
  t356 = (v13734 * v13741)
  t357 = (v13743 + v13210)
  t358 = (v12534 + v13210)
  t359 = (v13915 + v13941)
  t360 = (v13931 - v13941)
  t361 = (v13963 | v13965)
  t362 = (v13953 * v13967)
  t363 = (v13974 + v13945)
  t364 = (v14014 - v14012)
  t365 = (v14016 * v13967)
  t366 = (v14024 + v14012)
  t367 = (v14047 * v14049)
  t368 = (v14051 * v13967)
  t369 = (v14055 + v14049)
  t370 = (v14078 * v14080)
  t371 = (v14082 * v13967)
  t372 = (v14086 + v14080)
  t373 = -(v14205)
  t374 = (v14215 * v13967)
  t375 = (v14223 + v14205)
  t376 = (v14267 * v13967)
  t377 = (v14298 * v14300)
  t378 = (v14302 * v13967)
  t379 = (v14306 + v14300)
  t380 = -(v14329)
  t381 = (v14333 * v13967)
  t382 = (v14341 + v14329)
  t383 = (v12779 - v14374)
  t384 = (v14386 + v14378)
  t385 = (v14374 + v12017)
  t386 = (v14404 + v14396)
  t387 = (v14388 * v13961)
  t388 = (v14406 + v14414)
  t389 = (v14477 * v13961)
  t390 = (v14497 + v14485)
  t391 = (v14513 + v14505)
  t392 = (v14515 + v13988)
  t393 = (v14697 * v14695)
  t394 = (v14703 >> 0x20)
  t395 = (v14712 >> 0x3c)
  t396 = (v14705 >> (zext<64>(extract<7:0>(v14714)) & 0x3f))
  t397 = (v14721 ^ v14699)
  t398 = (v14730 * v14695)
  t399 = (v14737 ^ v14691)
  t400 = (v14693 << 0x30)
  t401 = (v14748 | v14587)
  t402 = (v14762 * v14741)
  t403 = -(v14764)
  t404 = (v14780 * v14741)
  t405 = (v14786 ^ v14691)
  t406 = (v14788 ^ v14782)
  t407 = (v14802 * v14741)
  t408 = (v14808 - v14804)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<31:0>(v3307)
  t494 = extract<63:56>(v3333)
  t495 = extract<55:48>(v3333)
  t496 = extract<47:40>(v3333)
  t497 = extract<39:32>(v3333)
  t498 = extract<31:24>(v3307)
  t499 = extract<23:16>(v3307)
  t500 = extract<15:8>(v3307)
  t501 = (v3328 & 0x7ffffff)
  t502 = extract<63:56>(v3399)
  t503 = extract<55:48>(v3399)
  t504 = extract<47:40>(v3399)
  t505 = extract<39:32>(v3399)
  t506 = extract<31:24>(v3398)
  t507 = extract<23:16>(v3398)
  t508 = extract<15:8>(v3398)
  t509 = -(v3388)
  t510 = extract<63:56>(v3307)
  t511 = extract<55:48>(v3307)
  t512 = extract<47:40>(v3307)
  t513 = extract<39:32>(v3307)
  t514 = extract<31:0>(v3516)
  t515 = extract<31:0>(v3421)
  t516 = (v3581 + extract<31:0>(v3461))
  t517 = (v3594 & 0x7ffffff)
  t518 = extract<31:24>(v3616)
  t519 = extract<23:16>(v3616)
  t520 = extract<15:8>(v3616)
  t521 = (v3640 & 0x7ffffff)
  t522 = -(v3649)
  t523 = extract<31:0>((v3461 + v3421))
  t524 = (v3674 & 0x7ffffff)
  t525 = (extract<31:0>(v3691) & extract<31:0>(v3461))
  t526 = (v3693 | extract<31:0>(v3672))
  t527 = (v3701 + v3523)
  t528 = extract<63:56>(v3795)
  t529 = extract<55:48>(v3795)
  t530 = extract<47:40>(v3795)
  t531 = extract<39:32>(v3795)
  t532 = extract<31:24>(v3795)
  t533 = extract<23:16>(v3795)
  t534 = extract<15:8>(v3795)
  t535 = extract<63:56>(v3865)
  t536 = extract<55:48>(v3865)
  t537 = extract<47:40>(v3865)
  t538 = extract<39:32>(v3865)
  t539 = extract<31:24>(v3865)
  t540 = extract<23:16>(v3865)
  t541 = extract<15:8>(v3865)
  t542 = extract<31:0>((v3878 + v3882))
  t543 = (v3884 & 0x7ffffff)
  t544 = (v3398 - v3887)
  t545 = extract<31:0>(v3461)
  t546 = (v3930 + extract<31:0>(v3897))
  t547 = (v3939 + extract<31:0>(v3919))
  t548 = (v3948 + v3921)
  t549 = (0x7ffffff & v3957)
  t550 = (v3616 - v3966)
  t551 = (extract<31:0>(v3897) + extract<31:0>(v3919))
  t552 = (v4012 & 0x7ffffff)
  t553 = (extract<31:0>(v4035) & extract<31:0>(v3919))
  t554 = (v4037 | extract<31:0>(v4010))
  t555 = (v4045 + extract<31:0>(v3988))
  t556 = (v4053 + v3709)
  t557 = (v4344 - v4351)
  t558 = (extract<31:0>(v4363) & extract<31:0>(v4293))
  t559 = extract<63:56>(v4373)
  t560 = extract<55:48>(v4373)
  t561 = extract<47:40>(v4373)
  t562 = extract<39:32>(v4373)
  t563 = extract<31:24>(v4373)
  t564 = extract<23:16>(v4373)
  t565 = extract<15:8>(v4373)
  t566 = extract<63:56>(v4412)
  t567 = extract<55:48>(v4412)
  t568 = extract<47:40>(v4412)
  t569 = extract<39:32>(v4412)
  t570 = extract<31:24>(v4412)
  t571 = extract<23:16>(v4412)
  t572 = extract<15:8>(v4412)
  t573 = extract<63:56>(v4444)
  t574 = extract<55:48>(v4444)
  t575 = extract<47:40>(v4444)
  t576 = extract<39:32>(v4444)
  t577 = extract<31:24>(v4444)
  t578 = extract<23:16>(v4444)
  t579 = extract<15:8>(v4444)
  t580 = extract<63:56>(v4457)
  t581 = extract<55:48>(v4457)
  t582 = extract<47:40>(v4457)
  t583 = extract<39:32>(v4457)
  t584 = extract<31:24>(v4457)
  t585 = extract<23:16>(v4457)
  t586 = extract<15:8>(v4457)
  t587 = extract<63:56>(v4470)
  t588 = extract<55:48>(v4470)
  t589 = extract<47:40>(v4470)
  t590 = extract<39:32>(v4470)
  t591 = extract<31:24>(v4470)
  t592 = extract<23:16>(v4470)
  t593 = extract<15:8>(v4470)
  t594 = extract<63:56>(v4485)
  t595 = extract<55:48>(v4485)
  t596 = extract<47:40>(v4485)
  t597 = extract<39:32>(v4485)
  t598 = extract<31:24>(v4485)
  t599 = extract<23:16>(v4485)
  t600 = extract<15:8>(v4485)
  t601 = extract<63:56>(v4498)
  t602 = extract<55:48>(v4498)
  t603 = extract<47:40>(v4498)
  t604 = extract<39:32>(v4498)
  t605 = extract<31:24>(v4498)
  t606 = extract<23:16>(v4498)
  t607 = extract<15:8>(v4498)
  t608 = extract<63:56>(v4511)
  t609 = extract<55:48>(v4511)
  t610 = extract<47:40>(v4511)
  t611 = extract<39:32>(v4511)
  t612 = extract<31:24>(v4511)
  t613 = extract<23:16>(v4511)
  t614 = extract<15:8>(v4511)
  t615 = extract<63:56>(v4528)
  t616 = extract<55:48>(v4528)
  t617 = extract<47:40>(v4528)
  t618 = extract<39:32>(v4528)
  t619 = extract<31:24>(v4528)
  t620 = extract<23:16>(v4528)
  t621 = extract<15:8>(v4528)
  t622 = (extract<31:0>(v6186) & 0x1)
  t623 = extract<63:56>(v6227)
  t624 = extract<55:48>(v6227)
  t625 = extract<47:40>(v6227)
  t626 = extract<39:32>(v6227)
  t627 = extract<31:24>(v6226)
  t628 = extract<23:16>(v6226)
  t629 = extract<15:8>(v6226)
  t630 = extract<63:56>(v6753)
  t631 = extract<55:48>(v6753)
  t632 = extract<47:40>(v6753)
  t633 = extract<39:32>(v6753)
  t634 = extract<31:24>(v6753)
  t635 = extract<23:16>(v6753)
  t636 = extract<15:8>(v6753)
  t637 = extract<63:56>(v6861)
  t638 = extract<55:48>(v6861)
  t639 = extract<47:40>(v6861)
  t640 = extract<39:32>(v6861)
  t641 = extract<31:24>(v6861)
  t642 = extract<23:16>(v6861)
  t643 = extract<15:8>(v6861)
  t644 = extract<63:56>(v7096)
  t645 = extract<55:48>(v7096)
  t646 = extract<47:40>(v7096)
  t647 = extract<39:32>(v7096)
  t648 = extract<31:24>(v7096)
  t649 = extract<23:16>(v7096)
  t650 = extract<15:8>(v7096)
  t651 = extract<63:56>(v7209)
  t652 = extract<55:48>(v7209)
  t653 = extract<47:40>(v7209)
  t654 = extract<39:32>(v7209)
  t655 = extract<31:24>(v7209)
  t656 = extract<23:16>(v7209)
  t657 = extract<15:8>(v7209)
  t658 = extract<63:56>(v7710)
  t659 = extract<55:48>(v7710)
  t660 = extract<47:40>(v7710)
  t661 = extract<39:32>(v7710)
  t662 = extract<31:24>(v7710)
  t663 = extract<23:16>(v7710)
  t664 = extract<15:8>(v7710)
  t665 = extract<63:56>(v7723)
  t666 = extract<55:48>(v7723)
  t667 = extract<47:40>(v7723)
  t668 = extract<39:32>(v7723)
  t669 = extract<31:24>(v7723)
  t670 = extract<23:16>(v7723)
  t671 = extract<15:8>(v7723)
  t672 = extract<63:56>(v7736)
  t673 = extract<55:48>(v7736)
  t674 = extract<47:40>(v7736)
  t675 = extract<39:32>(v7736)
  t676 = extract<31:24>(v7736)
  t677 = extract<23:16>(v7736)
  t678 = extract<15:8>(v7736)
  t679 = extract<63:56>(v7294)
  t680 = extract<55:48>(v7294)
  t681 = extract<47:40>(v7294)
  t682 = extract<39:32>(v7294)
  t683 = extract<31:24>(v7294)
  t684 = extract<23:16>(v7294)
  t685 = extract<15:8>(v7294)
  t686 = extract<63:56>(v7481)
  t687 = extract<55:48>(v7481)
  t688 = extract<47:40>(v7481)
  t689 = extract<39:32>(v7481)
  t690 = extract<31:24>(v7481)
  t691 = extract<23:16>(v7481)
  t692 = extract<15:8>(v7481)
  t693 = extract<63:56>(v7840)
  t694 = extract<55:48>(v7840)
  t695 = extract<47:40>(v7840)
  t696 = extract<39:32>(v7840)
  t697 = extract<31:24>(v7840)
  t698 = extract<23:16>(v7840)
  t699 = extract<15:8>(v7840)
  t700 = extract<63:56>(v8164)
  t701 = extract<55:48>(v8164)
  t702 = extract<47:40>(v8164)
  t703 = extract<39:32>(v8164)
  t704 = extract<31:24>(v8164)
  t705 = extract<23:16>(v8164)
  t706 = extract<15:8>(v8164)
  t707 = extract<63:56>(v8226)
  t708 = extract<55:48>(v8226)
  t709 = extract<47:40>(v8226)
  t710 = extract<39:32>(v8226)
  t711 = extract<31:24>(v8226)
  t712 = extract<23:16>(v8226)
  t713 = extract<15:8>(v8226)
  t714 = extract<63:56>(v8288)
  t715 = extract<55:48>(v8288)
  t716 = extract<47:40>(v8288)
  t717 = extract<39:32>(v8288)
  t718 = extract<31:24>(v8288)
  t719 = extract<23:16>(v8288)
  t720 = extract<15:8>(v8288)
  t721 = extract<63:56>(v8323)
  t722 = extract<55:48>(v8323)
  t723 = extract<47:40>(v8323)
  t724 = extract<39:32>(v8323)
  t725 = extract<31:24>(v8323)
  t726 = extract<23:16>(v8323)
  t727 = extract<15:8>(v8323)
  t728 = extract<31:0>(v8498)
  t729 = extract<63:56>(v8725)
  t730 = extract<55:48>(v8725)
  t731 = extract<47:40>(v8725)
  t732 = extract<39:32>(v8725)
  t733 = extract<31:24>(v8725)
  t734 = extract<23:16>(v8725)
  t735 = extract<15:8>(v8725)
  t736 = extract<63:56>(v10185)
  t737 = extract<55:48>(v10185)
  t738 = extract<47:40>(v10185)
  t739 = extract<39:32>(v10185)
  t740 = extract<31:24>(v10185)
  t741 = extract<23:16>(v10185)
  t742 = extract<15:8>(v10185)
  t743 = extract<63:56>(v10341)
  t744 = extract<55:48>(v10341)
  t745 = extract<47:40>(v10341)
  t746 = extract<39:32>(v10341)
  t747 = extract<31:24>(v10341)
  t748 = extract<23:16>(v10341)
  t749 = extract<15:8>(v10341)
  t750 = (v10470 - v10477)
  t751 = (extract<31:0>(v10494) & extract<31:0>(v10417))
  t752 = extract<63:56>(v11188)
  t753 = extract<55:48>(v11188)
  t754 = extract<47:40>(v11188)
  t755 = extract<39:32>(v11188)
  t756 = extract<31:24>(v11188)
  t757 = extract<23:16>(v11188)
  t758 = extract<15:8>(v11188)
  t759 = extract<63:56>(v12017)
  t760 = extract<55:48>(v12017)
  t761 = extract<47:40>(v12017)
  t762 = extract<39:32>(v12017)
  t763 = extract<31:24>(v12017)
  t764 = extract<23:16>(v12017)
  t765 = extract<15:8>(v12017)
  t766 = extract<63:56>(v12536)
  t767 = extract<55:48>(v12536)
  t768 = extract<47:40>(v12536)
  t769 = extract<39:32>(v12536)
  t770 = extract<31:24>(v12536)
  t771 = extract<23:16>(v12536)
  t772 = extract<15:8>(v12536)
  t773 = extract<63:56>(v12549)
  t774 = extract<55:48>(v12549)
  t775 = extract<47:40>(v12549)
  t776 = extract<39:32>(v12549)
  t777 = extract<31:24>(v12549)
  t778 = extract<23:16>(v12549)
  t779 = extract<15:8>(v12549)
  t780 = extract<63:56>(v12562)
  t781 = extract<55:48>(v12562)
  t782 = extract<47:40>(v12562)
  t783 = extract<39:32>(v12562)
  t784 = extract<31:24>(v12562)
  t785 = extract<23:16>(v12562)
  t786 = extract<15:8>(v12562)
  t787 = extract<63:56>(v12575)
  t788 = extract<55:48>(v12575)
  t789 = extract<47:40>(v12575)
  t790 = extract<39:32>(v12575)
  t791 = extract<31:24>(v12575)
  t792 = extract<23:16>(v12575)
  t793 = extract<15:8>(v12575)
  t794 = extract<63:56>(v12588)
  t795 = extract<55:48>(v12588)
  t796 = extract<47:40>(v12588)
  t797 = extract<39:32>(v12588)
  t798 = extract<31:24>(v12588)
  t799 = extract<23:16>(v12588)
  t800 = extract<15:8>(v12588)
  t801 = extract<63:56>(v12601)
  t802 = extract<55:48>(v12601)
  t803 = extract<47:40>(v12601)
  t804 = extract<39:32>(v12601)
  t805 = extract<31:24>(v12601)
  t806 = extract<23:16>(v12601)
  t807 = extract<15:8>(v12601)
  t808 = extract<63:56>(v12614)
  t809 = extract<55:48>(v12614)
  t810 = extract<47:40>(v12614)
  t811 = extract<39:32>(v12614)
  t812 = extract<31:24>(v12614)
  t813 = extract<23:16>(v12614)
  t814 = extract<15:8>(v12614)
  t815 = (extract<31:0>(v12661) & 0x1)
  t816 = extract<63:56>(v12719)
  t817 = extract<55:48>(v12719)
  t818 = extract<47:40>(v12719)
  t819 = extract<39:32>(v12719)
  t820 = extract<31:24>(v12718)
  t821 = extract<23:16>(v12718)
  t822 = extract<15:8>(v12718)
  t823 = extract<63:56>(v12845)
  t824 = extract<55:48>(v12845)
  t825 = extract<47:40>(v12845)
  t826 = extract<39:32>(v12845)
  t827 = extract<31:24>(v12845)
  t828 = extract<23:16>(v12845)
  t829 = extract<15:8>(v12845)
  t830 = extract<63:56>(v12996)
  t831 = extract<55:48>(v12996)
  t832 = extract<47:40>(v12996)
  t833 = extract<39:32>(v12996)
  t834 = extract<31:24>(v12996)
  t835 = extract<23:16>(v12996)
  t836 = extract<15:8>(v12996)
  t837 = extract<63:56>(v13988)
  t838 = extract<55:48>(v13988)
  t839 = extract<47:40>(v13988)
  t840 = extract<39:32>(v13988)
  t841 = extract<31:24>(v13988)
  t842 = extract<23:16>(v13988)
  t843 = extract<15:8>(v13988)
  t844 = extract<63:56>(v13978)
  t845 = extract<55:48>(v13978)
  t846 = extract<47:40>(v13978)
  t847 = extract<39:32>(v13978)
  t848 = extract<31:24>(v13978)
  t849 = extract<23:16>(v13978)
  t850 = extract<15:8>(v13978)
  t851 = extract<63:56>(v14028)
  t852 = extract<55:48>(v14028)
  t853 = extract<47:40>(v14028)
  t854 = extract<39:32>(v14028)
  t855 = extract<31:24>(v14028)
  t856 = extract<23:16>(v14028)
  t857 = extract<15:8>(v14028)
  t858 = extract<63:56>(v14059)
  t859 = extract<55:48>(v14059)
  t860 = extract<47:40>(v14059)
  t861 = extract<39:32>(v14059)
  t862 = extract<31:24>(v14059)
  t863 = extract<23:16>(v14059)
  t864 = extract<15:8>(v14059)
  t865 = extract<63:56>(v14090)
  t866 = extract<55:48>(v14090)
  t867 = extract<47:40>(v14090)
  t868 = extract<39:32>(v14090)
  t869 = extract<31:24>(v14090)
  t870 = extract<23:16>(v14090)
  t871 = extract<15:8>(v14090)
  t872 = extract<63:56>(v14227)
  t873 = extract<55:48>(v14227)
  t874 = extract<47:40>(v14227)
  t875 = extract<39:32>(v14227)
  t876 = extract<31:24>(v14227)
  t877 = extract<23:16>(v14227)
  t878 = extract<15:8>(v14227)
  t879 = extract<63:56>(v14279)
  t880 = extract<55:48>(v14279)
  t881 = extract<47:40>(v14279)
  t882 = extract<39:32>(v14279)
  t883 = extract<31:24>(v14279)
  t884 = extract<23:16>(v14279)
  t885 = extract<15:8>(v14279)
  t886 = extract<63:56>(v14310)
  t887 = extract<55:48>(v14310)
  t888 = extract<47:40>(v14310)
  t889 = extract<39:32>(v14310)
  t890 = extract<31:24>(v14310)
  t891 = extract<23:16>(v14310)
  t892 = extract<15:8>(v14310)
  t893 = extract<63:56>(v14345)
  t894 = extract<55:48>(v14345)
  t895 = extract<47:40>(v14345)
  t896 = extract<39:32>(v14345)
  t897 = extract<31:24>(v14345)
  t898 = extract<23:16>(v14345)
  t899 = extract<15:8>(v14345)
  t900 = extract<63:56>(v14418)
  t901 = extract<55:48>(v14418)
  t902 = extract<47:40>(v14418)
  t903 = extract<39:32>(v14418)
  t904 = extract<31:24>(v14418)
  t905 = extract<23:16>(v14418)
  t906 = extract<15:8>(v14418)
  t907 = extract<63:56>(v14569)
  t908 = extract<55:48>(v14569)
  t909 = extract<47:40>(v14569)
  t910 = extract<39:32>(v14569)
  t911 = extract<31:24>(v14569)
  t912 = extract<23:16>(v14569)
  t913 = extract<15:8>(v14569)
  t914 = extract<63:56>(v14577)
  t915 = extract<55:48>(v14577)
  t916 = extract<47:40>(v14577)
  t917 = extract<39:32>(v14577)
  t918 = extract<31:24>(v14577)
  t919 = extract<23:16>(v14577)
  t920 = extract<15:8>(v14577)
  t921 = extract<63:56>(v14609)
  t922 = extract<55:48>(v14609)
  t923 = extract<47:40>(v14609)
  t924 = extract<39:32>(v14609)
  t925 = extract<31:24>(v14609)
  t926 = extract<23:16>(v14609)
  t927 = extract<15:8>(v14609)
  t928 = extract<63:56>(v14607)
  t929 = extract<55:48>(v14607)
  t930 = extract<47:40>(v14607)
  t931 = extract<39:32>(v14607)
  t932 = extract<31:24>(v14607)
  t933 = extract<23:16>(v14607)
  t934 = extract<15:8>(v14607)
  t935 = extract<7:0>(v14755)
  t936 = (0x2 * extract<7:0>(v14755))
  t937 = (0x3 * extract<7:0>(v14755))
  t938 = (0x4 * extract<7:0>(v14755))
  t939 = (0x5 * extract<7:0>(v14755))
  t940 = (0x6 * extract<7:0>(v14755))
  t941 = (0x7 * extract<7:0>(v14755))
  t942 = (0x8 * extract<7:0>(v14755))
  t943 = (0x9 * extract<7:0>(v14755))
  t944 = (0xa * extract<7:0>(v14755))
  t945 = (0xb * extract<7:0>(v14755))
  t946 = (0xc * extract<7:0>(v14755))
  t947 = (0xd * extract<7:0>(v14755))
  t948 = (0xe * extract<7:0>(v14755))
  t949 = (0xf * extract<7:0>(v14755))
  t950 = (0x10 * extract<7:0>(v14755))
  t951 = (0x11 * extract<7:0>(v14755))
  t952 = (0x12 * extract<7:0>(v14755))
  t953 = (0x13 * extract<7:0>(v14755))
  t954 = (0x14 * extract<7:0>(v14755))
  t955 = (0x15 * extract<7:0>(v14755))
  t956 = (0x16 * extract<7:0>(v14755))
  t957 = (0x17 * extract<7:0>(v14755))
  t958 = (0x18 * extract<7:0>(v14755))
  t959 = (0x19 * extract<7:0>(v14755))
  t960 = (0x1a * extract<7:0>(v14755))
  t961 = (0x1b * extract<7:0>(v14755))
  t962 = (0x1c * extract<7:0>(v14755))
  t963 = (0x1d * extract<7:0>(v14755))
  t964 = (0x1e * extract<7:0>(v14755))
  t965 = (0x1f * extract<7:0>(v14755))
  t966 = (0x20 * extract<7:0>(v14755))
  t967 = (0x21 * extract<7:0>(v14755))
  t968 = (0x22 * extract<7:0>(v14755))
  t969 = (0x23 * extract<7:0>(v14755))
  t970 = (0x24 * extract<7:0>(v14755))
  t971 = (0x25 * extract<7:0>(v14755))
  t972 = (0x26 * extract<7:0>(v14755))
  t973 = (0x27 * extract<7:0>(v14755))
  t974 = (0x28 * extract<7:0>(v14755))
  t975 = (0x29 * extract<7:0>(v14755))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400577e4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14100aa0a: mov rbp, rsp
    rbp = v2770;

    // 0x14100aa14: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14100aa1c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14100aa24: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14100aa3b: mov r8, rcx
    r8 = v2794;

    // 0x14100aa41: mov rdx, rax
    rdx = v2811;

    // 0x14100aa4b: mov rcx, r11
    rcx = v2820;

    // 0x14100aa69: mov rbx, rdx
    rbx = v2818;

    // 0x14100aa83: mov rdi, rsi
    rdi = v2895;

    // 0x14100aac3: mov r15, rdx
    r15 = v2981;

    // 0x14100aac6: mov r10, rdx
    r10 = v2981;

    // 0x14100aad3: sub rax, rcx
    rax = v3006;

    // 0x14100aad9: mov r15, r9
    r15 = v2792;

    // 0x14100aae3: add r14, rcx
    r14 = v3022;

    // 0x14100aae6: mov rcx, rsi
    rcx = v2968;

    // 0x14100aae9: or rcx, rdi
    rcx = v3051;

    // 0x14100aaec: imul rax, rcx
    rax = v3014;

    // 0x14100ab04: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14100ab35: sub rdi, rax
    rdi = v3148;

    // 0x14100ab38: imul rdi, rcx
    rdi = v3156;

    // 0x14100ab3f: add rsi, rax
    rsi = v3168;

    // 0x14100ab42: mov r9, r8
    r9 = v2809;

    // 0x14100ab4c: mov rcx, r8
    rcx = v2809;

    // 0x14100ab5d: mov rax, rcx
    rax = v3199;

    // 0x14100ab63: mov r8, rax
    r8 = v3210;

    // 0x14100aba9: mov rsi, rdx
    rsi = v3285;

    // 0x14100abac: add rax, r8
    rax = v3215;

    // 0x14100abb1: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14100abb9: mov r11, r12
    r11 = v2673;

    // 0x14100abc2: lea edi, [rax + rdx]
    rdi = t1;

    // 0x14100abc5: mov ebx, edi
    rbx = t1;

    // 0x14100abc7: sub edi, ecx
    rdi = t1;

    // 0x14100abcd: mov rcx, rdx
    rcx = v3307;

    // 0x14100abd0: shr rcx, 0x1a
    rcx = t2;

    // 0x14100abd4: mov r10, rax
    r10 = v3291;

    // 0x14100abe9: and ebx, r9d
    rbx = t3;

    // 0x14100abec: mov r8d, edi
    r8 = t1;

    // 0x14100abef: and r8d, r9d
    r8 = t4;

    // 0x14100abf2: mov r13, r8
    r13 = v3399;

    // 0x14100abf9: mov r12, rdx
    r12 = v3307;

    // 0x14100abfc: shr r12, 0x1b
    r12 = t5;

    // 0x14100ac00: mov r8, rax
    r8 = v3291;

    // 0x14100ac12: seta r15b
    r15 = t6;

    // 0x14100ac20: mov rcx, rax
    rcx = v3291;

    // 0x14100ac33: mov rcx, rdx
    rcx = v3307;

    // 0x14100ac36: shr rcx, 0x36
    rcx = t7;

    // 0x14100ac3a: add esi, ecx
    rsi = t8;

    // 0x14100ac3c: mov rcx, rdx
    rcx = v3307;

    // 0x14100ac3f: shr rcx, 0x35
    rcx = t9;

    // 0x14100ac49: sub esi, ecx
    rsi = t8;

    // 0x14100ac53: lea eax, [r8 + r12]
    rax = t10;

    // 0x14100ac57: mov r13d, eax
    r13 = t10;

    // 0x14100ac5a: sub r13d, r10d
    r13 = t10;

    // 0x14100ac5d: add r13d, r15d
    r13 = t11;

    // 0x14100ac64: mov ecx, r13d
    rcx = t11;

    // 0x14100ac67: and ecx, r9d
    rcx = t12;

    // 0x14100ac6a: mov r11d, ecx
    r11 = t12;

    // 0x14100ac70: shl r13, 0x1b
    r13 = t13;

    // 0x14100ac74: add eax, r15d
    rax = t14;

    // 0x14100ac77: and eax, r9d
    rax = t15;

    // 0x14100ac7e: seta cl
    rcx = t16;

    // 0x14100ac81: lea edx, [r15 + r12]
    rdx = t17;

    // 0x14100ac8d: sete dil
    rdi = t18;

    // 0x14100ac91: and edi, r15d
    rdi = t19;

    // 0x14100ac94: or edi, ecx
    rdi = t20;

    // 0x14100ac96: add edi, esi
    rdi = t21;

    // 0x14100acb0: sub edi, eax
    rdi = t21;

    // 0x14100acb2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3399;

    // 0x14100acb6: lea rcx, [r11 + r13]
    rcx = t22;

    // 0x14100acba: mov rax, rdi
    rax = v3765;

    // 0x14100acbd: shl rax, 0x36
    rax = t23;

    // 0x14100accb: and rcx, rdx
    rcx = t24;

    // 0x14100acce: or rcx, rax
    rcx = t25;

    // 0x14100acdb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2796;

    // 0x14100ace2: sub rax, rcx
    rax = t26;

    // 0x14100ace5: mov rbx, rcx
    rbx = v3795;

    // 0x14100acf9: add r13, rax
    r13 = t27;

    // 0x14100ad16: mov rax, qword ptr [rbp - 0x78]
    rax = v3309;

    // 0x14100ad1a: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x14100ad28: imul rsi, rax
    rsi = t28;

    // 0x14100ad2c: mov rax, qword ptr [rbp - 0x38]
    rax = v3333;

    // 0x14100ad30: lea edx, [rsi + rax]
    rdx = t29;

    // 0x14100ad33: and edx, r9d
    rdx = t30;

    // 0x14100ad36: mov rcx, rsi
    rcx = v3878;

    // 0x14100ad39: shr rcx, 0x1b
    rcx = t31;

    // 0x14100ad43: seta r14b
    r14 = t32;

    // 0x14100ad47: sub r12d, r10d
    r12 = t33;

    // 0x14100ad4a: add r8d, r15d
    r8 = t34;

    // 0x14100ad4d: add r8d, ecx
    r8 = t35;

    // 0x14100ad50: add r8d, r14d
    r8 = t36;

    // 0x14100ad53: add r8d, r12d
    r8 = t37;

    // 0x14100ad56: and r9d, r8d
    r9 = t38;

    // 0x14100ad59: shl r8, 0x1b
    r8 = t39;

    // 0x14100ad5d: or rdx, r8
    rdx = t40;

    // 0x14100ad60: shr rsi, 0x36
    rsi = t41;

    // 0x14100ad6a: seta al
    rax = t42;

    // 0x14100ad6d: add ecx, r14d
    rcx = t43;

    // 0x14100ad79: sete r8b
    r8 = t44;

    // 0x14100ad7d: and r8d, r14d
    r8 = t45;

    // 0x14100ad80: or r8d, eax
    r8 = t46;

    // 0x14100ad83: add r8d, esi
    r8 = t47;

    // 0x14100ad86: add r8d, edi
    r8 = t48;

    // 0x14100ad93: and rdx, rax
    rdx = t49;

    // 0x14100ad96: shl r8, 0x36
    r8 = t50;

    // 0x14100ad9a: or rdx, r8
    rdx = t51;

    // 0x14100ada7: mov rdi, rdx
    rdi = v4087;

    // 0x14100adaa: xor rdi, rsi
    rdi = t52;

    // 0x14100adad: imul rdi, rsi
    rdi = t53;

    // 0x14100adb1: mov rcx, rdi
    rcx = v4105;

    // 0x14100adb4: shr rcx, 0x3c
    rcx = t54;

    // 0x14100adb8: mov rax, rdi
    rax = v4105;

    // 0x14100adbb: shr rax, 0x20
    rax = t55;

    // 0x14100adbf: shr rax, cl
    rax = t56;

    // 0x14100adc2: xor rax, rdi
    rax = t57;

    // 0x14100adc5: imul rax, rsi
    rax = t58;

    // 0x14100add3: mov r8, rdx
    r8 = v4087;

    // 0x14100add6: xor r8, rdi
    r8 = t59;

    // 0x14100add9: imul r8, rdi
    r8 = t60;

    // 0x14100addd: mov rcx, r8
    rcx = v4156;

    // 0x14100ade0: shr rcx, 0x3c
    rcx = t61;

    // 0x14100ade4: mov rsi, r8
    rsi = v4156;

    // 0x14100ade7: shr rsi, 0x20
    rsi = t62;

    // 0x14100adeb: shr rsi, cl
    rsi = t63;

    // 0x14100adee: xor rsi, r8
    rsi = t64;

    // 0x14100adf1: imul rsi, rdi
    rsi = t65;

    // 0x14100adf5: xor rsi, rax
    rsi = t66;

    // 0x14100ae02: mov r8, rdx
    r8 = v4087;

    // 0x14100ae05: xor r8, rdi
    r8 = t67;

    // 0x14100ae08: imul r8, rdi
    r8 = t68;

    // 0x14100ae0c: mov rcx, r8
    rcx = v4214;

    // 0x14100ae0f: shr rcx, 0x3c
    rcx = t69;

    // 0x14100ae13: mov r9, r8
    r9 = v4214;

    // 0x14100ae16: shr r9, 0x20
    r9 = t70;

    // 0x14100ae1a: shr r9, cl
    r9 = t71;

    // 0x14100ae27: xor rcx, rsi
    rcx = t72;

    // 0x14100ae2a: xor r9, r8
    r9 = t73;

    // 0x14100ae2d: imul r9, rdi
    r9 = t74;

    // 0x14100ae31: xor r9, rax
    r9 = t75;

    // 0x14100ae3e: xor rdi, r9
    rdi = t76;

    // 0x14100ae43: or rdi, rcx
    rdi = t77;

    // 0x14100ae46: sete sil
    rsi = t78;

    // 0x14100ae54: xor rdx, rdi
    rdx = t79;

    // 0x14100ae57: imul rdx, rdi
    rdx = t80;

    // 0x14100ae5b: mov rcx, rdx
    rcx = v4304;

    // 0x14100ae5e: shr rcx, 0x3c
    rcx = t81;

    // 0x14100ae62: mov r8, rdx
    r8 = v4304;

    // 0x14100ae65: shr r8, 0x20
    r8 = t82;

    // 0x14100ae69: shr r8, cl
    r8 = t83;

    // 0x14100ae6c: xor r8, rdx
    r8 = t84;

    // 0x14100ae6f: imul r8, rdi
    r8 = t85;

    // 0x14100ae73: xor r8, rax
    r8 = t86;

    // 0x14100ae88: sete cl
    rcx = t87;

    // 0x14100ae8b: and ecx, esi
    rcx = t88;

    // 0x14100ae8d: imul rcx, r13
    rcx = t89;

    // 0x14100aea2: mov rax, rbx
    rax = v3821;

    // 0x14100aea5: imul rax, rdx
    rax = t90;

    // 0x14100aea9: imul rdx, rcx
    rdx = t91;

    // 0x14100aead: add rdx, rax
    rdx = t92;

    // 0x14100aeb0: mov rax, qword ptr [rbp - 0x78]
    rax = v3309;

    // 0x14100aeb4: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14100aebb: add rcx, rdx
    rcx = t93;

    // 0x14100aec5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14100aecc: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14100aed4: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14100aedc: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14100aee7: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x14100aeee: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14100aefc: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14100af0a: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14100af22: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3064;

    // 0x14100af26: add rdx, qword ptr [rax + rcx]
    rdx = v4400;

    // 0x14100af3b: mov r14, qword ptr [rbp - 0x70]
    r14 = v2796;

    // 0x14100af6a: mov r8, rdx
    r8 = v4605;

    // 0x14100af71: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2987;

    // 0x14100af92: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3105;

    // 0x14100afa6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3092;

    // 0x14100afad: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14100afba: mov r9, qword ptr [rbp - 0x10]
    r9 = v2818;

    // 0x14100afc5: add rdi, rsi
    rdi = v4695;

    // 0x14100afc8: mov rdx, rax
    rdx = v4632;

    // 0x14100afcb: imul rdx, r8
    rdx = v4711;

    // 0x14100afe8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2927;

    // 0x14100aff0: sub rax, rsi
    rax = v4735;

    // 0x14100aff3: add r11, rsi
    r11 = v4751;

    // 0x14100aff6: mov r8, qword ptr [rbp - 0x28]
    r8 = v2895;

    // 0x14100affe: add r11, rax
    r11 = v4773;

    // 0x14100b00e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2824;

    // 0x14100b022: mov rsi, rcx
    rsi = v4671;

    // 0x14100b043: add rdi, rdx
    rdi = v4846;

    // 0x14100b05a: add rcx, rdi
    rcx = v4826;

    // 0x14100b064: sub rax, rdi
    rax = v4875;

    // 0x14100b074: mov rsi, rcx
    rsi = v4916;

    // 0x14100b077: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2809;

    // 0x14100b07e: mov rax, rcx
    rax = v4926;

    // 0x14100b085: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3307;

    // 0x14100b090: mov rdi, rdx
    rdi = v4937;

    // 0x14100b093: mov r9, rdx
    r9 = v4937;

    // 0x14100b096: shr rdi, 0x21
    rdi = t94;

    // 0x14100b09e: add rdi, rax
    rdi = v4939;

    // 0x14100b0c3: mov rax, r9
    rax = v4945;

    // 0x14100b0c6: and rax, rdx
    rax = t95;

    // 0x14100b0cf: mov r8, rdi
    r8 = v4958;

    // 0x14100b0da: add r8, rax
    r8 = v5008;

    // 0x14100b10c: mov r15, r8
    r15 = v5029;

    // 0x14100b113: mov r10, r8
    r10 = v5029;

    // 0x14100b186: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3217;

    // 0x14100b1d1: or rdi, rax
    rdi = v5365;

    // 0x14100b1e2: mov rax, rdi
    rax = v5381;

    // 0x14100b202: mov r13, qword ptr [rbp - 0x28]
    r13 = v2895;

    // 0x14100b20a: add rax, rcx
    rax = v5429;

    // 0x14100b21e: mov rdx, r8
    rdx = v5313;

    // 0x14100b221: xor rdx, rax
    rdx = v5462;

    // 0x14100b228: mov rcx, rdx
    rcx = v5473;

    // 0x14100b22f: mov rsi, rdx
    rsi = v5473;

    // 0x14100b23c: mov r9, rsi
    r9 = v5502;

    // 0x14100b249: mov rdi, r8
    rdi = v5313;

    // 0x14100b24c: xor rdi, rsi
    rdi = v5511;

    // 0x14100b253: mov rcx, rdi
    rcx = v5522;

    // 0x14100b25a: mov rdx, rdi
    rdx = v5522;

    // 0x14100b279: mov rsi, r8
    rsi = v5313;

    // 0x14100b27c: mov r10, r8
    r10 = v5313;

    // 0x14100b27f: xor rsi, rax
    rsi = v5566;

    // 0x14100b286: mov rcx, rsi
    rcx = v5579;

    // 0x14100b28d: mov r8, rsi
    r8 = v5579;

    // 0x14100b2d3: mov r8, r10
    r8 = v5570;

    // 0x14100b2da: xor r8, rsi
    r8 = v5667;

    // 0x14100b2e1: mov rcx, r8
    rcx = v5689;

    // 0x14100b2e8: mov r9, r8
    r9 = v5689;

    // 0x14100b320: mov r8, r10
    r8 = v5570;

    // 0x14100b323: xor r8, rdi
    r8 = v5765;

    // 0x14100b32a: mov rcx, r8
    rcx = v5776;

    // 0x14100b331: mov r9, r8
    r9 = v5776;

    // 0x14100b360: mov r11, rcx
    r11 = v5841;

    // 0x14100b374: mov r8, rbx
    r8 = v4483;

    // 0x14100b377: xor r8, rsi
    r8 = t96;

    // 0x14100b37a: imul r8, rsi
    r8 = t97;

    // 0x14100b37e: mov rcx, r8
    rcx = v5872;

    // 0x14100b381: shr rcx, 0x3c
    rcx = t98;

    // 0x14100b385: mov rdi, r8
    rdi = v5872;

    // 0x14100b388: shr rdi, 0x20
    rdi = t99;

    // 0x14100b38c: shr rdi, cl
    rdi = t100;

    // 0x14100b399: mov r10, rbx
    r10 = v4483;

    // 0x14100b39c: xor r10, r9
    r10 = t101;

    // 0x14100b39f: imul r10, r9
    r10 = t102;

    // 0x14100b3a3: mov rcx, r10
    rcx = v5912;

    // 0x14100b3a6: shr rcx, 0x3c
    rcx = t103;

    // 0x14100b3aa: mov rdx, r10
    rdx = v5912;

    // 0x14100b3ad: shr rdx, 0x20
    rdx = t104;

    // 0x14100b3b1: shr rdx, cl
    rdx = t105;

    // 0x14100b3b4: xor rdi, r8
    rdi = t106;

    // 0x14100b3b7: imul rdi, rsi
    rdi = t107;

    // 0x14100b3bb: xor rdx, r10
    rdx = t108;

    // 0x14100b3be: imul rdx, r9
    rdx = t109;

    // 0x14100b3c2: xor rdi, rdx
    rdi = t110;

    // 0x14100b3cf: xor rsi, rdi
    rsi = t111;

    // 0x14100b3dc: mov r8, rbx
    r8 = v4483;

    // 0x14100b3df: xor r8, rdi
    r8 = t112;

    // 0x14100b3e2: imul r8, rdi
    r8 = t113;

    // 0x14100b3e6: mov rcx, r8
    rcx = v5990;

    // 0x14100b3e9: shr rcx, 0x3c
    rcx = t114;

    // 0x14100b3ed: mov r9, r8
    r9 = v5990;

    // 0x14100b3f0: shr r9, 0x20
    r9 = t115;

    // 0x14100b3f4: shr r9, cl
    r9 = t116;

    // 0x14100b3f7: xor r9, r8
    r9 = t117;

    // 0x14100b3fa: imul r9, rdi
    r9 = t118;

    // 0x14100b3fe: xor r9, rdx
    r9 = t119;

    // 0x14100b40b: xor rdi, r9
    rdi = t120;

    // 0x14100b418: mov r9, rbx
    r9 = v4483;

    // 0x14100b41b: xor r9, r8
    r9 = t121;

    // 0x14100b41e: imul r9, r8
    r9 = t122;

    // 0x14100b422: mov rcx, r9
    rcx = v6057;

    // 0x14100b425: shr rcx, 0x3c
    rcx = t123;

    // 0x14100b429: mov r10, r9
    r10 = v6057;

    // 0x14100b42c: shr r10, 0x20
    r10 = t124;

    // 0x14100b430: shr r10, cl
    r10 = t125;

    // 0x14100b433: or rdi, rsi
    rdi = t126;

    // 0x14100b436: xor r10, r9
    r10 = t127;

    // 0x14100b439: imul r10, r8
    r10 = t128;

    // 0x14100b43d: xor r10, rdx
    r10 = t129;

    // 0x14100b44a: xor rcx, r10
    rcx = t130;

    // 0x14100b451: mov r15, qword ptr [rbp - 0x70]
    r15 = v2796;

    // 0x14100b458: mov r10, qword ptr [rbp - 0x40]
    r10 = v4605;

    // 0x14100b46d: sub rsi, rax
    rsi = v6148;

    // 0x14100b477: imul rsi, r8
    rsi = v6158;

    // 0x14100b47e: or rcx, rdi
    rcx = t131;

    // 0x14100b481: sete r8b
    r8 = t132;

    // 0x14100b485: mov r9, r8
    r9 = v6184;

    // 0x14100b492: xor rbx, rdi
    rbx = t133;

    // 0x14100b495: imul rbx, rdi
    rbx = t134;

    // 0x14100b499: mov rcx, rbx
    rcx = v6197;

    // 0x14100b49c: shr rcx, 0x3c
    rcx = t135;

    // 0x14100b4a0: mov r8, rbx
    r8 = v6197;

    // 0x14100b4a3: shr r8, 0x20
    r8 = t136;

    // 0x14100b4a7: shr r8, cl
    r8 = t137;

    // 0x14100b4aa: and r9d, r10d
    r9 = t138;

    // 0x14100b4b1: xor r8, rbx
    r8 = t139;

    // 0x14100b4b4: imul r8, rdi
    r8 = t140;

    // 0x14100b4b8: xor r8, rdx
    r8 = t141;

    // 0x14100b4bb: add rsi, rax
    rsi = v6166;

    // 0x14100b4be: sub r8, rsi
    r8 = t142;

    // 0x14100b4cb: add rdx, r8
    rdx = t143;

    // 0x14100b4ce: imul rdx, r9
    rdx = t144;

    // 0x14100b4d2: add rdx, rsi
    rdx = t145;

    // 0x14100b4d8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2927;

    // 0x14100b4df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x14100b4f0: sub r10, rdx
    r10 = t146;

    // 0x14100b508: lea rsi, [rdx + r10]
    rsi = v6293;

    // 0x14100b50c: neg rsi
    rsi = t147;

    // 0x14100b50f: mov r11, rsi
    r11 = v6363;

    // 0x14100b516: sub rsi, r11
    rsi = v6363;

    // 0x14100b523: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4470;

    // 0x14100b52a: mov r8, r12
    r8 = v6387;

    // 0x14100b52d: xor r8, rdi
    r8 = t148;

    // 0x14100b530: imul r8, rdi
    r8 = t149;

    // 0x14100b534: mov rcx, r8
    rcx = v6398;

    // 0x14100b537: shr rcx, 0x3c
    rcx = t150;

    // 0x14100b53b: mov r14, r8
    r14 = v6398;

    // 0x14100b53e: shr r14, 0x20
    r14 = t151;

    // 0x14100b542: shr r14, cl
    r14 = t152;

    // 0x14100b54f: add rax, rsi
    rax = t153;

    // 0x14100b552: xor r14, r8
    r14 = t154;

    // 0x14100b555: imul r14, rdi
    r14 = t155;

    // 0x14100b563: mov r8, r12
    r8 = v6387;

    // 0x14100b566: xor r8, rdi
    r8 = t156;

    // 0x14100b569: imul r8, rdi
    r8 = t157;

    // 0x14100b56d: mov rcx, r8
    rcx = v6459;

    // 0x14100b570: shr rcx, 0x3c
    rcx = t158;

    // 0x14100b574: mov rsi, r8
    rsi = v6459;

    // 0x14100b577: shr rsi, 0x20
    rsi = t159;

    // 0x14100b57b: shr rsi, cl
    rsi = t160;

    // 0x14100b57e: xor rsi, r8
    rsi = t161;

    // 0x14100b581: imul rsi, rdi
    rsi = t162;

    // 0x14100b585: xor rsi, r14
    rsi = t163;

    // 0x14100b592: mov r8, r12
    r8 = v6387;

    // 0x14100b595: xor r8, rdi
    r8 = t164;

    // 0x14100b598: imul r8, rdi
    r8 = t165;

    // 0x14100b59c: mov rcx, r8
    rcx = v6517;

    // 0x14100b59f: shr rcx, 0x3c
    rcx = t166;

    // 0x14100b5a3: mov r9, r8
    r9 = v6517;

    // 0x14100b5a6: shr r9, 0x20
    r9 = t167;

    // 0x14100b5aa: shr r9, cl
    r9 = t168;

    // 0x14100b5b7: xor rcx, rsi
    rcx = t169;

    // 0x14100b5ba: xor r9, r8
    r9 = t170;

    // 0x14100b5bd: imul r9, rdi
    r9 = t171;

    // 0x14100b5c1: xor r9, r14
    r9 = t172;

    // 0x14100b5ce: xor rsi, r9
    rsi = t173;

    // 0x14100b5d1: or rsi, rcx
    rsi = t174;

    // 0x14100b5de: mov r8, r12
    r8 = v6387;

    // 0x14100b5e1: xor r8, rdi
    r8 = t175;

    // 0x14100b5e4: imul r8, rdi
    r8 = t176;

    // 0x14100b5e8: mov rcx, r8
    rcx = v6600;

    // 0x14100b5eb: shr rcx, 0x3c
    rcx = t177;

    // 0x14100b5ef: mov r9, r8
    r9 = v6600;

    // 0x14100b5f2: shr r9, 0x20
    r9 = t178;

    // 0x14100b5f6: shr r9, cl
    r9 = t179;

    // 0x14100b5f9: xor r9, r8
    r9 = t180;

    // 0x14100b5fc: imul r9, rdi
    r9 = t181;

    // 0x14100b600: xor r9, r14
    r9 = t182;

    // 0x14100b60d: xor rcx, r9
    rcx = t183;

    // 0x14100b610: mov rdi, r13
    rdi = v5437;

    // 0x14100b624: or rcx, rsi
    rcx = t184;

    // 0x14100b62d: sete r13b
    r13 = t185;

    // 0x14100b63e: mov rdi, r12
    rdi = v6387;

    // 0x14100b641: xor rdi, rsi
    rdi = t186;

    // 0x14100b644: imul rdi, rsi
    rdi = t187;

    // 0x14100b648: mov rcx, rdi
    rcx = v6713;

    // 0x14100b64b: shr rcx, 0x3c
    rcx = t188;

    // 0x14100b64f: mov r8, rdi
    r8 = v6713;

    // 0x14100b652: shr r8, 0x20
    r8 = t189;

    // 0x14100b656: shr r8, cl
    r8 = t190;

    // 0x14100b659: xor r8, rdi
    r8 = t191;

    // 0x14100b65c: imul r8, rsi
    r8 = t192;

    // 0x14100b660: xor r8, r14
    r8 = t193;

    // 0x14100b66a: mov rcx, r8
    rcx = v6753;

    // 0x14100b66d: sub rcx, rdx
    rcx = t194;

    // 0x14100b670: sub rcx, r10
    rcx = v6773;

    // 0x14100b673: sub rcx, r11
    rcx = v6781;

    // 0x14100b676: sub rcx, rax
    rcx = v6789;

    // 0x14100b683: add rsi, rcx
    rsi = t195;

    // 0x14100b686: add rdx, qword ptr [rbp - 0x68]
    rdx = t196;

    // 0x14100b68a: add rdx, r10
    rdx = v6815;

    // 0x14100b68d: add rdx, r11
    rdx = v6823;

    // 0x14100b690: add rdx, rax
    rdx = v6831;

    // 0x14100b69d: add rax, rdx
    rax = t197;

    // 0x14100b6a4: add rax, rsi
    rax = v6849;

    // 0x14100b6b9: mov r9, qword ptr [rbp - 0x30]
    r9 = v4444;

    // 0x14100b6bd: imul rsi, r9
    rsi = t198;

    // 0x14100b6c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v6227;

    // 0x14100b6c5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6130;

    // 0x14100b6c9: or r11, rbx
    r11 = t199;

    // 0x14100b6cc: mov rdx, r11
    rdx = v6894;

    // 0x14100b6cf: imul rdx, r9
    rdx = t200;

    // 0x14100b6dd: mov rax, rdx
    rax = v6903;

    // 0x14100b6e0: imul rax, r10
    rax = t201;

    // 0x14100b6e4: add rax, rsi
    rax = t202;

    // 0x14100b6e7: imul rdx, rcx
    rdx = t203;

    // 0x14100b6ef: imul rdi, r9
    rdi = t204;

    // 0x14100b6f3: mov r8, r15
    r8 = v6124;

    // 0x14100b6ff: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5298;

    // 0x14100b706: add rsi, rdi
    rsi = v6929;

    // 0x14100b709: add rsi, rdx
    rsi = t205;

    // 0x14100b70c: mov r14, qword ptr [rbp - 0x10]
    r14 = v6331;

    // 0x14100b714: add rax, rsi
    rax = v6915;

    // 0x14100b717: sub rdx, rsi
    rdx = v6923;

    // 0x14100b71a: mov rcx, r9
    rcx = v6884;

    // 0x14100b71d: imul rcx, r10
    rcx = t206;

    // 0x14100b721: add rdi, r12
    rdi = t207;

    // 0x14100b724: add rdi, rdx
    rdi = t208;

    // 0x14100b727: add rcx, rdx
    rcx = t209;

    // 0x14100b72a: mov r10, qword ptr [rbp - 0x90]
    r10 = v6348;

    // 0x14100b735: add rax, rdx
    rax = v6983;

    // 0x14100b738: sub rdi, rdx
    rdi = v7013;

    // 0x14100b73b: sub rcx, rdx
    rcx = v7021;

    // 0x14100b73e: mov r15, qword ptr [rbp - 0x18]
    r15 = v6667;

    // 0x14100b746: add rax, rdi
    rax = v7035;

    // 0x14100b749: sub rcx, rdi
    rcx = v7051;

    // 0x14100b754: add rcx, rax
    rcx = v7065;

    // 0x14100b760: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4457;

    // 0x14100b764: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4498;

    // 0x14100b76b: sub rdx, rsi
    rdx = t210;

    // 0x14100b77b: or r13, r15
    r13 = v7059;

    // 0x14100b785: mov rax, r13
    rax = v7151;

    // 0x14100b788: or rax, rcx
    rax = v7133;

    // 0x14100b78b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2968;

    // 0x14100b78f: or rcx, r10
    rcx = v7178;

    // 0x14100b792: or rcx, rax
    rcx = v7180;

    // 0x14100b799: imul rdx, rcx
    rdx = v7123;

    // 0x14100b79d: add rdx, rsi
    rdx = t211;

    // 0x14100b7b5: mov r12, r10
    r12 = v7029;

    // 0x14100b7b8: or r12, qword ptr [rbp - 0x60]
    r12 = v4575;

    // 0x14100b7bc: mov rdx, r14
    rdx = v6977;

    // 0x14100b7bf: or rdx, r12
    rdx = v7240;

    // 0x14100b7c2: mov r9, qword ptr [rbp - 0x20]
    r9 = v6227;

    // 0x14100b7c6: or rdx, r9
    rdx = v7256;

    // 0x14100b7c9: or rdx, rax
    rdx = v7258;

    // 0x14100b7cc: imul rdx, rcx
    rdx = t212;

    // 0x14100b7da: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x14100b7f2: add r15, rdx
    r15 = t213;

    // 0x14100b7ff: mov rax, qword ptr [rbp - 0x50]
    rax = v5570;

    // 0x14100b803: mov rcx, rax
    rcx = v7304;

    // 0x14100b80a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4470;

    // 0x14100b811: imul r8, r13
    r8 = t214;

    // 0x14100b823: add r8, rdx
    r8 = v7314;

    // 0x14100b83c: mov rax, rsi
    rax = v7278;

    // 0x14100b84c: sub rdx, r8
    rdx = v7320;

    // 0x14100b84f: add rsi, rdx
    rsi = v7346;

    // 0x14100b852: imul rsi, rbx
    rsi = v7362;

    // 0x14100b856: mov rdi, r9
    rdi = v7256;

    // 0x14100b859: or rdi, r14
    rdi = v7374;

    // 0x14100b85f: mov r9, r13
    r9 = v7312;

    // 0x14100b862: add r9, rdx
    r9 = t215;

    // 0x14100b865: imul rdi, r9
    rdi = t216;

    // 0x14100b869: sub rdx, rdi
    rdx = t217;

    // 0x14100b876: add rbx, rdx
    rbx = t218;

    // 0x14100b879: add r8, rcx
    r8 = v7308;

    // 0x14100b87c: add r8, rsi
    r8 = v7370;

    // 0x14100b87f: mov rcx, r9
    rcx = v7393;

    // 0x14100b882: sub rcx, rdi
    rcx = t219;

    // 0x14100b885: add r8, rdi
    r8 = t220;

    // 0x14100b88c: sub rcx, rbx
    rcx = v7441;

    // 0x14100b88f: add r8, rbx
    r8 = v7449;

    // 0x14100b89a: add r8, rcx
    r8 = v7469;

    // 0x14100b8b0: add rbx, rax
    rbx = v7342;

    // 0x14100b8b9: mov r10, qword ptr [rbp - 0x58]
    r10 = v5298;

    // 0x14100b8c3: mov rdi, r10
    rdi = v7509;

    // 0x14100b8e0: mov rax, qword ptr [rbp - 0xf8]
    rax = v4887;

    // 0x14100b8e7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4966;

    // 0x14100b8ee: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5443;

    // 0x14100b90f: or r10, rax
    r10 = v7603;

    // 0x14100b936: mov r9, qword ptr [rbp - 0x78]
    r9 = v3309;

    // 0x14100b93a: mov rax, qword ptr [rbp - 0x28]
    rax = v6861;

    // 0x14100b941: mov rax, qword ptr [rbp - 0x30]
    rax = v7096;

    // 0x14100b949: mov rax, qword ptr [rbp - 0x38]
    rax = v7209;

    // 0x14100b960: seta al
    rax = t221;

    // 0x14100b97b: or rax, rcx
    rax = v7810;

    // 0x14100b97e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4485;

    // 0x14100b985: sub rcx, rax
    rcx = v7824;

    // 0x14100b988: mov r13, qword ptr [rbp - 0x80]
    r13 = v7187;

    // 0x14100b98c: imul rcx, r13
    rcx = v7826;

    // 0x14100b990: add rcx, rax
    rcx = v7836;

    // 0x14100b9a8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2809;

    // 0x14100b9c1: mov rax, r11
    rax = v7869;

    // 0x14100b9c8: add rax, rdx
    rax = v7865;

    // 0x14100b9d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v2796;

    // 0x14100b9e8: add rdi, rdx
    rdi = v7897;

    // 0x14100b9fc: add rcx, r11
    rcx = v7920;

    // 0x14100b9ff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6331;

    // 0x14100ba07: sub r11, rcx
    r11 = v7889;

    // 0x14100ba0a: add rdx, r11
    rdx = v7946;

    // 0x14100ba0d: add r8, r11
    r8 = v7946;

    // 0x14100ba10: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6348;

    // 0x14100ba1b: sub rdx, r11
    rdx = v7954;

    // 0x14100ba1e: add rdx, qword ptr [rbp - 0xe0]
    rdx = v5381;

    // 0x14100ba25: add rcx, rax
    rcx = v7881;

    // 0x14100ba28: sub r8, r11
    r8 = v7962;

    // 0x14100ba2b: add rcx, r11
    rcx = v7972;

    // 0x14100ba33: sub r8, rdx
    r8 = v8000;

    // 0x14100ba36: add rcx, rdx
    rcx = v8016;

    // 0x14100ba39: mov r15, qword ptr [rbp - 0x40]
    r15 = v6695;

    // 0x14100ba41: add rcx, r8
    rcx = v8038;

    // 0x14100ba4b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4575;

    // 0x14100ba4f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7133;

    // 0x14100ba56: or rdx, r10
    rdx = v8063;

    // 0x14100ba59: or rdx, qword ptr [rbp - 0x20]
    rdx = v6227;

    // 0x14100ba5d: mov rax, qword ptr [rbp - 0x118]
    rax = v4412;

    // 0x14100ba64: imul rdx, rax
    rdx = t222;

    // 0x14100ba68: mov r8, qword ptr [rbp - 0x110]
    r8 = v4528;

    // 0x14100ba6f: sub r8, rdx
    r8 = t223;

    // 0x14100ba76: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7151;

    // 0x14100ba7d: or rsi, rbx
    rsi = v7970;

    // 0x14100ba80: sub rax, rdx
    rax = t224;

    // 0x14100ba83: mov rdi, rdx
    rdi = v8081;

    // 0x14100ba86: sub rax, r8
    rax = v8108;

    // 0x14100ba8d: mov rcx, rax
    rcx = v8126;

    // 0x14100ba90: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4373;

    // 0x14100ba97: add rdx, qword ptr [rbp - 0x128]
    rdx = t225;

    // 0x14100baa8: imul rax, rdx
    rax = t226;

    // 0x14100baac: add rax, rdi
    rax = t227;

    // 0x14100baaf: add rax, r8
    rax = v8148;

    // 0x14100bab2: add rax, rcx
    rax = v8156;

    // 0x14100bac9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3307;

    // 0x14100bad0: sub rdx, rax
    rdx = t228;

    // 0x14100badd: add rcx, rdx
    rcx = t229;

    // 0x14100baed: imul rcx, r13
    rcx = v8204;

    // 0x14100baf1: add rdx, rcx
    rdx = t230;

    // 0x14100bb08: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3865;

    // 0x14100bb0f: sub rdx, rax
    rdx = t231;

    // 0x14100bb1c: add rcx, rdx
    rcx = t232;

    // 0x14100bb2c: imul rcx, r13
    rcx = v8266;

    // 0x14100bb30: add rdx, rcx
    rdx = t233;

    // 0x14100bb3a: mov rax, qword ptr [rbp - 0x130]
    rax = v4511;

    // 0x14100bb41: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5570;

    // 0x14100bb45: sub rax, rcx
    rax = v8307;

    // 0x14100bb48: imul rax, r13
    rax = v8311;

    // 0x14100bb4c: add rax, rcx
    rax = v8319;

    // 0x14100bb56: or r12, r10
    r12 = v8063;

    // 0x14100bb63: mov r10, qword ptr [rbp - 0x68]
    r10 = v4431;

    // 0x14100bb6e: add r12, r10
    r12 = v8351;

    // 0x14100bb8f: add rcx, rax
    rcx = v8385;

    // 0x14100bba3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6130;

    // 0x14100bba7: imul rax, rdi
    rax = v8416;

    // 0x14100bbb5: imul rdi, rcx
    rdi = v8424;

    // 0x14100bbc6: imul rcx, qword ptr [rbp - 0x20]
    rcx = t234;

    // 0x14100bbcb: sub rdi, rcx
    rdi = t235;

    // 0x14100bbd8: add rdx, rdi
    rdx = t236;

    // 0x14100bbe0: sub rdi, rdx
    rdi = v8444;

    // 0x14100bbe3: mov rsi, rdi
    rsi = v8466;

    // 0x14100bbe6: mov r14, rdi
    r14 = v8466;

    // 0x14100bbf0: mov dil, byte ptr [rbp - 1]
    rdi = t237;

    // 0x14100bbf4: or dil, byte ptr [rbp - 2]
    rdi = t237;

    // 0x14100bbf8: or dil, bl
    rdi = t237;

    // 0x14100bbfb: mov ebx, edi
    rbx = t238;

    // 0x14100bc07: mov r11, qword ptr [rbp - 0x100]
    r11 = v5619;

    // 0x14100bc15: imul r8, rdi
    r8 = v8512;

    // 0x14100bc19: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6753;

    // 0x14100bc20: sub rdi, r11
    rdi = t239;

    // 0x14100bc23: sub rdi, r8
    rdi = t240;

    // 0x14100bc26: mov rbx, rdi
    rbx = v8536;

    // 0x14100bc33: add rdi, rbx
    rdi = t241;

    // 0x14100bc4d: add r8, rdi
    r8 = v8574;

    // 0x14100bc57: sub r14, rsi
    r14 = v8476;

    // 0x14100bc64: add rdi, r14
    rdi = t242;

    // 0x14100bc6c: sub r14, rdi
    r14 = v8605;

    // 0x14100bc79: add r8, r14
    r8 = t243;

    // 0x14100bc87: add rax, rcx
    rax = t244;

    // 0x14100bc8a: add rax, rdx
    rax = v8657;

    // 0x14100bc8d: add rax, rsi
    rax = v8665;

    // 0x14100bc90: add rax, rdi
    rax = v8673;

    // 0x14100bc93: add rax, r8
    rax = v8681;

    // 0x14100bca0: add rcx, rax
    rcx = t245;

    // 0x14100bca3: add rcx, qword ptr [rbp - 0x28]
    rcx = t246;

    // 0x14100bca7: mov r12, r9
    r12 = v7708;

    // 0x14100bcb1: pop rbp
    rbp = v2057;

    // 0x140f2c3ea: mov rbp, rsp
    rbp = v8730;

    // 0x140f2c3f8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f2c404: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8042;

    // 0x140f2c410: mov r13, qword ptr [r12 + 0x198]
    r13 = v8397;

    // 0x140f2c43d: mov r12, rdx
    r12 = v8763;

    // 0x140f2c453: mov rax, rdx
    rax = v8841;

    // 0x140f2c462: mov rsi, rcx
    rsi = v8851;

    // 0x140f2c465: mov rbx, rcx
    rbx = v8851;

    // 0x140f2c468: xor rsi, rdx
    rsi = v8853;

    // 0x140f2c46f: mov rcx, rsi
    rcx = v8866;

    // 0x140f2c476: mov rdi, rsi
    rdi = v8866;

    // 0x140f2c48d: mov r10, rbx
    r10 = v8857;

    // 0x140f2c490: xor r10, r9
    r10 = v8902;

    // 0x140f2c497: mov rcx, r10
    rcx = v8913;

    // 0x140f2c49e: mov rsi, r10
    rsi = v8913;

    // 0x140f2c4c0: mov r10, rbx
    r10 = v8857;

    // 0x140f2c4c3: xor r10, r9
    r10 = v8964;

    // 0x140f2c4ca: mov rcx, r10
    rcx = v8975;

    // 0x140f2c4d1: mov r11, r10
    r11 = v8975;

    // 0x140f2c509: mov r10, rbx
    r10 = v8857;

    // 0x140f2c50c: xor r10, rdi
    r10 = v9041;

    // 0x140f2c513: mov rcx, r10
    rcx = v9052;

    // 0x140f2c51a: mov r11, r10
    r11 = v9052;

    // 0x140f2c53b: imul rax, r15
    rax = v8849;

    // 0x140f2c556: mov r10, rbx
    r10 = v8857;

    // 0x140f2c559: xor r10, r9
    r10 = v9139;

    // 0x140f2c560: mov rcx, r10
    rcx = v9150;

    // 0x140f2c567: mov r11, r10
    r11 = v9150;

    // 0x140f2c592: mov r14, rcx
    r14 = v9211;

    // 0x140f2c5a6: mov r10, rbx
    r10 = v8857;

    // 0x140f2c5a9: xor r10, r9
    r10 = v9231;

    // 0x140f2c5b0: mov rcx, r10
    rcx = v9242;

    // 0x140f2c5b7: mov rdi, r10
    rdi = v9242;

    // 0x140f2c5cb: mov rax, rbx
    rax = v8857;

    // 0x140f2c5ce: xor rbx, r11
    rbx = v9271;

    // 0x140f2c5d5: mov rcx, rbx
    rcx = v9282;

    // 0x140f2c5dc: mov rsi, rbx
    rsi = v9282;

    // 0x140f2c60e: mov r10, rax
    r10 = v9273;

    // 0x140f2c611: xor r10, rdi
    r10 = v9349;

    // 0x140f2c618: mov rcx, r10
    rcx = v9360;

    // 0x140f2c61f: mov r11, r10
    r11 = v9360;

    // 0x140f2c657: mov r10, rax
    r10 = v9273;

    // 0x140f2c65a: mov r8, rax
    r8 = v9273;

    // 0x140f2c65d: xor r10, r9
    r10 = v9436;

    // 0x140f2c664: mov rcx, r10
    rcx = v9449;

    // 0x140f2c66b: mov r11, r10
    r11 = v9449;

    // 0x140f2c69b: mov r10, r8
    r10 = v9440;

    // 0x140f2c69e: xor r10, r9
    r10 = v9515;

    // 0x140f2c6a5: mov rcx, r10
    rcx = v9526;

    // 0x140f2c6ac: mov r11, r10
    r11 = v9526;

    // 0x140f2c6c9: sub r11, rdx
    r11 = v9584;

    // 0x140f2c6e3: mov r11, r8
    r11 = v9440;

    // 0x140f2c6e6: xor r11, r10
    r11 = v9609;

    // 0x140f2c6ed: mov rcx, r11
    rcx = v9620;

    // 0x140f2c6f4: mov r9, r11
    r9 = v9620;

    // 0x140f2c708: mov r14, r8
    r14 = v9440;

    // 0x140f2c70b: xor r14, rbx
    r14 = v9649;

    // 0x140f2c712: mov rcx, r14
    rcx = v9660;

    // 0x140f2c719: mov rdi, r14
    rdi = v9660;

    // 0x140f2c74b: mov r11, r8
    r11 = v9440;

    // 0x140f2c74e: xor r11, r9
    r11 = v9727;

    // 0x140f2c755: mov rcx, r11
    rcx = v9738;

    // 0x140f2c75c: mov rbx, r11
    rbx = v9738;

    // 0x140f2c793: mov r10, r8
    r10 = v9440;

    // 0x140f2c79a: xor r10, r9
    r10 = v9814;

    // 0x140f2c7a1: mov rcx, r10
    rcx = v9836;

    // 0x140f2c7a8: mov r11, r10
    r11 = v9836;

    // 0x140f2c7d8: mov r10, r8
    r10 = v9440;

    // 0x140f2c7db: xor r10, r9
    r10 = v9902;

    // 0x140f2c7e2: mov rcx, r10
    rcx = v9913;

    // 0x140f2c7e9: mov r11, r10
    r11 = v9913;

    // 0x140f2c806: add rsi, rdx
    rsi = v9416;

    // 0x140f2c809: sub r11, rsi
    r11 = v9971;

    // 0x140f2c81d: add r8, rsi
    r8 = v9978;

    // 0x140f2c83d: mov rbx, rax
    rbx = v10035;

    // 0x140f2c851: mov r12, qword ptr [rbp - 0x40]
    r12 = v8715;

    // 0x140f2c855: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7499;

    // 0x140f2c874: mov r10, rax
    r10 = v10089;

    // 0x140f2c899: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140f2c8ab: mov rsi, rax
    rsi = v10137;

    // 0x140f2c8ae: mov r11, rax
    r11 = v10137;

    // 0x140f2c8b1: xor rsi, rdx
    rsi = t247;

    // 0x140f2c8b4: imul rsi, rdx
    rsi = t248;

    // 0x140f2c8b8: mov rcx, rsi
    rcx = v10152;

    // 0x140f2c8bb: shr rcx, 0x3c
    rcx = t249;

    // 0x140f2c8bf: mov rax, rsi
    rax = v10152;

    // 0x140f2c8c2: shr rax, 0x20
    rax = t250;

    // 0x140f2c8c6: shr rax, cl
    rax = t251;

    // 0x140f2c8d3: mov r9, r11
    r9 = v10143;

    // 0x140f2c8d6: mov r14, r11
    r14 = v10143;

    // 0x140f2c8d9: xor r9, rdi
    r9 = t252;

    // 0x140f2c8dc: imul r9, rdi
    r9 = t253;

    // 0x140f2c8e0: mov rcx, r9
    rcx = v10194;

    // 0x140f2c8e3: shr rcx, 0x3c
    rcx = t254;

    // 0x140f2c8e7: mov r11, r9
    r11 = v10194;

    // 0x140f2c8ea: shr r11, 0x20
    r11 = t255;

    // 0x140f2c8ee: shr r11, cl
    r11 = t256;

    // 0x140f2c8f1: xor rax, rsi
    rax = t257;

    // 0x140f2c8f4: imul rax, rdx
    rax = t258;

    // 0x140f2c8f8: xor r11, r9
    r11 = t259;

    // 0x140f2c8fb: imul r11, rdi
    r11 = t260;

    // 0x140f2c8ff: xor r11, rax
    r11 = t261;

    // 0x140f2c90c: xor rsi, r11
    rsi = t262;

    // 0x140f2c920: mov rdi, r14
    rdi = v10185;

    // 0x140f2c923: xor rdi, rdx
    rdi = t263;

    // 0x140f2c926: imul rdi, rdx
    rdi = t264;

    // 0x140f2c92a: mov rcx, rdi
    rcx = v10283;

    // 0x140f2c92d: shr rcx, 0x3c
    rcx = t265;

    // 0x140f2c931: mov r9, rdi
    r9 = v10283;

    // 0x140f2c934: shr r9, 0x20
    r9 = t266;

    // 0x140f2c938: shr r9, cl
    r9 = t267;

    // 0x140f2c93b: xor r9, rdi
    r9 = t268;

    // 0x140f2c93e: imul r9, rdx
    r9 = t269;

    // 0x140f2c942: xor r9, rax
    r9 = t270;

    // 0x140f2c94f: xor rcx, r9
    rcx = t271;

    // 0x140f2c952: mov rdx, qword ptr [r12]
    rdx = v7710;

    // 0x140f2c956: add rdx, r8
    rdx = v10339;

    // 0x140f2c959: mov r13, r8
    r13 = v10008;

    // 0x140f2c967: imul rbx, r15
    rbx = v10043;

    // 0x140f2c96f: imul r10, r15
    r10 = v10097;

    // 0x140f2c979: or rcx, rsi
    rcx = t272;

    // 0x140f2c97c: sete dl
    rdx = t273;

    // 0x140f2c989: mov rdi, r14
    rdi = v10185;

    // 0x140f2c98c: xor rdi, rsi
    rdi = t274;

    // 0x140f2c98f: imul rdi, rsi
    rdi = t275;

    // 0x140f2c993: mov rcx, rdi
    rcx = v10430;

    // 0x140f2c996: shr rcx, 0x3c
    rcx = t276;

    // 0x140f2c99a: mov r9, rdi
    r9 = v10430;

    // 0x140f2c99d: shr r9, 0x20
    r9 = t277;

    // 0x140f2c9a1: shr r9, cl
    r9 = t278;

    // 0x140f2c9a4: xor r9, rdi
    r9 = t279;

    // 0x140f2c9a7: imul r9, rsi
    r9 = t280;

    // 0x140f2c9ab: xor r9, rax
    r9 = t281;

    // 0x140f2c9be: sete r12b
    r12 = t282;

    // 0x140f2c9c2: and r12d, edx
    r12 = t283;

    // 0x140f2c9ca: mov r15, qword ptr [rbp - 0x58]
    r15 = v8776;

    // 0x140f2ca1c: mov r8, qword ptr [rbp - 8]
    r8 = v9440;

    // 0x140f2ca20: mov r11, r8
    r11 = v10626;

    // 0x140f2ca23: xor r11, r9
    r11 = v10624;

    // 0x140f2ca2a: mov rcx, r11
    rcx = v10637;

    // 0x140f2ca31: mov rdi, r11
    rdi = v10637;

    // 0x140f2ca4f: mov r11, r8
    r11 = v10626;

    // 0x140f2ca52: xor r11, r9
    r11 = v10684;

    // 0x140f2ca59: mov rcx, r11
    rcx = v10695;

    // 0x140f2ca60: mov rsi, r11
    rsi = v10695;

    // 0x140f2ca8b: mov r11, r8
    r11 = v10626;

    // 0x140f2ca8e: xor r11, rdi
    r11 = v10751;

    // 0x140f2ca95: mov rcx, r11
    rcx = v10762;

    // 0x140f2ca9c: mov r14, r11
    r14 = v10762;

    // 0x140f2cad0: mov r11, r8
    r11 = v10626;

    // 0x140f2cad3: xor r11, r9
    r11 = v10834;

    // 0x140f2cada: mov rcx, r11
    rcx = v10845;

    // 0x140f2cae1: mov r14, r11
    r14 = v10845;

    // 0x140f2cb14: mov r11, r8
    r11 = v10626;

    // 0x140f2cb17: xor r11, r9
    r11 = v10918;

    // 0x140f2cb1e: mov rcx, r11
    rcx = v10929;

    // 0x140f2cb25: mov rdi, r11
    rdi = v10929;

    // 0x140f2cb32: or rsi, rcx
    rsi = v10958;

    // 0x140f2cb46: mov rbx, r8
    rbx = v10626;

    // 0x140f2cb49: mov r15, r8
    r15 = v10626;

    // 0x140f2cb4c: xor rbx, r11
    rbx = v10978;

    // 0x140f2cb53: mov rcx, rbx
    rcx = v10991;

    // 0x140f2cb5a: mov r9, rbx
    r9 = v10991;

    // 0x140f2cb78: mov rbx, r8
    rbx = v10626;

    // 0x140f2cb7b: xor rbx, r11
    rbx = v11038;

    // 0x140f2cb82: mov rcx, rbx
    rcx = v11049;

    // 0x140f2cb89: mov r14, rbx
    r14 = v11049;

    // 0x140f2cbc4: mov rbx, r8
    rbx = v10626;

    // 0x140f2cbc7: xor rbx, r11
    rbx = v11121;

    // 0x140f2cbce: mov rcx, rbx
    rcx = v11132;

    // 0x140f2cbd5: mov r14, rbx
    r14 = v11132;

    // 0x140f2cbf6: or r12, rsi
    r12 = t284;

    // 0x140f2cc00: mov rdx, r13
    rdx = v10349;

    // 0x140f2cc20: mov rbx, r8
    rbx = v10626;

    // 0x140f2cc23: xor rbx, r11
    rbx = v11247;

    // 0x140f2cc2a: mov rcx, rbx
    rcx = v11258;

    // 0x140f2cc31: mov r9, rbx
    r9 = v11258;

    // 0x140f2cc45: sub r9, r13
    r9 = v11298;

    // 0x140f2cc4c: sub r9, rdx
    r9 = v11305;

    // 0x140f2cc59: mov r14, r8
    r14 = v10626;

    // 0x140f2cc5c: xor r14, rdi
    r14 = v11332;

    // 0x140f2cc63: mov rcx, r14
    rcx = v11343;

    // 0x140f2cc6a: mov r11, r14
    r11 = v11343;

    // 0x140f2cc92: mov r14, r15
    r14 = v10982;

    // 0x140f2cc95: mov rbx, r15
    rbx = v10982;

    // 0x140f2cc98: xor r14, r9
    r14 = v11393;

    // 0x140f2cc9f: mov rcx, r14
    rcx = v11406;

    // 0x140f2cca6: mov rdi, r14
    rdi = v11406;

    // 0x140f2ccd1: xor r15, r14
    r15 = v11462;

    // 0x140f2ccd8: mov rcx, r15
    rcx = v11471;

    // 0x140f2ccdf: mov r11, r15
    r11 = v11471;

    // 0x140f2ccfd: mov r15, rbx
    r15 = v11397;

    // 0x140f2cd00: xor r15, r14
    r15 = v11518;

    // 0x140f2cd07: mov rcx, r15
    rcx = v11529;

    // 0x140f2cd0e: mov r12, r15
    r12 = v11529;

    // 0x140f2cd54: mov r12, r8
    r12 = v11619;

    // 0x140f2cd5b: mov r8, qword ptr [rbp - 0x10]
    r8 = v10341;

    // 0x140f2cd5f: add r8, r9
    r8 = v11649;

    // 0x140f2cd6f: mov r15, rax
    r15 = v11670;

    // 0x140f2cd83: mov r11, rbx
    r11 = v11397;

    // 0x140f2cd86: xor r11, rsi
    r11 = v11690;

    // 0x140f2cd8d: mov rcx, r11
    rcx = v11701;

    // 0x140f2cd94: mov r14, r11
    r14 = v11701;

    // 0x140f2cda8: sub r14, r13
    r14 = v11741;

    // 0x140f2cdab: sub r14, rdx
    r14 = v11748;

    // 0x140f2cdae: sub r14, r12
    r14 = v11756;

    // 0x140f2cddb: mov r14, rbx
    r14 = v11397;

    // 0x140f2cdde: xor r14, r11
    r14 = v11814;

    // 0x140f2cde5: mov rcx, r14
    rcx = v11825;

    // 0x140f2cdec: mov rdi, r14
    rdi = v11825;

    // 0x140f2ce0d: mov r11, rbx
    r11 = v11397;

    // 0x140f2ce10: xor r11, rdx
    r11 = v11879;

    // 0x140f2ce17: mov rcx, r11
    rcx = v11890;

    // 0x140f2ce1e: mov rax, r11
    rax = v11890;

    // 0x140f2ce3c: mov r11, rbx
    r11 = v11397;

    // 0x140f2ce3f: xor r11, rdx
    r11 = v11937;

    // 0x140f2ce46: mov rcx, r11
    rcx = v11948;

    // 0x140f2ce4d: mov r14, r11
    r14 = v11948;

    // 0x140f2ce7f: add r8, r12
    r8 = v11651;

    // 0x140f2ce98: mov r11, rbx
    r11 = v11397;

    // 0x140f2ce9b: xor r11, rdx
    r11 = v12052;

    // 0x140f2cea2: mov rcx, r11
    rcx = v12063;

    // 0x140f2cea9: mov r14, r11
    r14 = v12063;

    // 0x140f2ced5: or rdx, rax
    rdx = v12136;

    // 0x140f2cedc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11208;

    // 0x140f2cee0: sub rcx, r9
    rcx = v12156;

    // 0x140f2cee3: sub rcx, r12
    rcx = v12158;

    // 0x140f2cef0: add rax, rcx
    rax = v12174;

    // 0x140f2cef9: mov rsi, rcx
    rsi = v12166;

    // 0x140f2cf00: imul rax, rdx
    rax = v12184;

    // 0x140f2cf11: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10185;

    // 0x140f2cf18: mov r11, r10
    r11 = v12219;

    // 0x140f2cf1b: xor r11, r9
    r11 = t285;

    // 0x140f2cf1e: imul r11, r9
    r11 = t286;

    // 0x140f2cf22: mov rcx, r11
    rcx = v12230;

    // 0x140f2cf25: shr rcx, 0x3c
    rcx = t287;

    // 0x140f2cf29: mov rdi, r11
    rdi = v12230;

    // 0x140f2cf2c: shr rdi, 0x20
    rdi = t288;

    // 0x140f2cf30: shr rdi, cl
    rdi = t289;

    // 0x140f2cf40: xor rdi, r11
    rdi = t290;

    // 0x140f2cf43: imul rdi, r9
    rdi = t291;

    // 0x140f2cf51: mov r11, r10
    r11 = v12219;

    // 0x140f2cf54: xor r11, r9
    r11 = t292;

    // 0x140f2cf57: imul r11, r9
    r11 = t293;

    // 0x140f2cf5b: mov rcx, r11
    rcx = v12291;

    // 0x140f2cf5e: shr rcx, 0x3c
    rcx = t294;

    // 0x140f2cf62: mov rsi, r11
    rsi = v12291;

    // 0x140f2cf65: shr rsi, 0x20
    rsi = t295;

    // 0x140f2cf69: shr rsi, cl
    rsi = t296;

    // 0x140f2cf6c: xor rsi, r11
    rsi = t297;

    // 0x140f2cf6f: imul rsi, r9
    rsi = t298;

    // 0x140f2cf73: xor rdi, rsi
    rdi = t299;

    // 0x140f2cf80: mov r11, r10
    r11 = v12219;

    // 0x140f2cf83: xor r11, r9
    r11 = t300;

    // 0x140f2cf86: imul r11, r9
    r11 = t301;

    // 0x140f2cf8a: mov rcx, r11
    rcx = v12349;

    // 0x140f2cf8d: shr rcx, 0x3c
    rcx = t302;

    // 0x140f2cf91: mov r14, r11
    r14 = v12349;

    // 0x140f2cf94: shr r14, 0x20
    r14 = t303;

    // 0x140f2cf98: shr r14, cl
    r14 = t304;

    // 0x140f2cfa5: xor rcx, rdi
    rcx = t305;

    // 0x140f2cfa8: xor r14, r11
    r14 = t306;

    // 0x140f2cfab: imul r14, r9
    r14 = t307;

    // 0x140f2cfaf: xor r14, rsi
    r14 = t308;

    // 0x140f2cfbc: xor rdi, r14
    rdi = t309;

    // 0x140f2cfbf: or rdi, rcx
    rdi = t310;

    // 0x140f2cfcc: mov r11, r10
    r11 = v12219;

    // 0x140f2cfcf: xor r11, r9
    r11 = t311;

    // 0x140f2cfd2: imul r11, r9
    r11 = t312;

    // 0x140f2cfd6: mov rcx, r11
    rcx = v12432;

    // 0x140f2cfd9: shr rcx, 0x3c
    rcx = t313;

    // 0x140f2cfdd: mov r14, r11
    r14 = v12432;

    // 0x140f2cfe0: shr r14, 0x20
    r14 = t314;

    // 0x140f2cfe4: shr r14, cl
    r14 = t315;

    // 0x140f2cfe7: xor r14, r11
    r14 = t316;

    // 0x140f2cfea: imul r14, r9
    r14 = t317;

    // 0x140f2cfee: xor r14, rsi
    r14 = t318;

    // 0x140f2cffb: xor rcx, r14
    rcx = t319;

    // 0x140f2cffe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8808;

    // 0x140f2d008: mov r13, qword ptr [rbp - 0x50]
    r13 = v8789;

    // 0x140f2d01a: imul rbx, r8
    rbx = v12261;

    // 0x140f2d021: or rcx, rdi
    rcx = t320;

    // 0x140f2d024: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8715;

    // 0x140f2d028: mov r15, qword ptr [rcx + 8]
    r15 = v7723;

    // 0x140f2d02c: mov rdi, qword ptr [rcx + 0x30]
    rdi = v7736;

    // 0x140f2d037: mov rdi, qword ptr [rcx + 0x48]
    rdi = v7294;

    // 0x140f2d042: mov rdi, qword ptr [rcx + 0x50]
    rdi = v7481;

    // 0x140f2d04d: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v7840;

    // 0x140f2d05b: mov rdi, qword ptr [rcx + 0x100]
    rdi = v8164;

    // 0x140f2d069: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140f2d077: mov rdi, qword ptr [rcx + 0x170]
    rdi = v8323;

    // 0x140f2d089: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9108;

    // 0x140f2d098: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10373;

    // 0x140f2d0a4: sete r11b
    r11 = t321;

    // 0x140f2d0a8: mov rdi, r11
    rdi = v12659;

    // 0x140f2d0b5: mov r11, r10
    r11 = v12219;

    // 0x140f2d0b8: xor r11, r8
    r11 = t322;

    // 0x140f2d0bb: imul r11, r8
    r11 = t323;

    // 0x140f2d0bf: mov rcx, r11
    rcx = v12674;

    // 0x140f2d0c2: shr rcx, 0x3c
    rcx = t324;

    // 0x140f2d0c6: mov r14, r11
    r14 = v12674;

    // 0x140f2d0c9: shr r14, 0x20
    r14 = t325;

    // 0x140f2d0cd: shr r14, cl
    r14 = t326;

    // 0x140f2d0d0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10118;

    // 0x140f2d0d4: mov r10, qword ptr [rbp - 0x28]
    r10 = v10388;

    // 0x140f2d0dc: and edi, edx
    rdi = t327;

    // 0x140f2d0e2: xor r14, r11
    r14 = t328;

    // 0x140f2d0e5: imul r14, r8
    r14 = t329;

    // 0x140f2d0e9: xor r14, rsi
    r14 = t330;

    // 0x140f2d0ec: sub r14, qword ptr [rbp - 0x78]
    r14 = v12748;

    // 0x140f2d0f0: sub r14, qword ptr [rbp - 0x80]
    r14 = v12755;

    // 0x140f2d0f4: sub r14, qword ptr [rbp - 0x70]
    r14 = v12763;

    // 0x140f2d0f8: sub r14, r12
    r14 = v12771;

    // 0x140f2d0fb: mov rcx, r14
    rcx = v12779;

    // 0x140f2d0fe: sub rcx, rax
    rcx = t331;

    // 0x140f2d101: sub rcx, rbx
    rcx = t332;

    // 0x140f2d10e: add rsi, rcx
    rsi = t333;

    // 0x140f2d111: add rax, qword ptr [rbp - 0x10]
    rax = t334;

    // 0x140f2d115: add rax, rbx
    rax = t335;

    // 0x140f2d122: add rcx, rax
    rcx = t336;

    // 0x140f2d125: imul rsi, rdi
    rsi = t337;

    // 0x140f2d129: add rcx, rsi
    rcx = t338;

    // 0x140f2d13a: mov r12, qword ptr [rbp - 8]
    r12 = v9440;

    // 0x140f2d13e: mov rsi, r12
    rsi = v12866;

    // 0x140f2d141: xor rsi, rax
    rsi = v12864;

    // 0x140f2d148: mov rcx, rsi
    rcx = v12877;

    // 0x140f2d14f: mov rdi, rsi
    rdi = v12877;

    // 0x140f2d163: mov r10, r12
    r10 = v12866;

    // 0x140f2d166: mov r9, r12
    r9 = v12866;

    // 0x140f2d169: xor r10, rdx
    r10 = v12906;

    // 0x140f2d170: mov rcx, r10
    rcx = v12919;

    // 0x140f2d177: mov rbx, r10
    rbx = v12919;

    // 0x140f2d196: mov rcx, r15
    rcx = v12534;

    // 0x140f2d199: and rcx, 0xffffffffffffff00
    rcx = t339;

    // 0x140f2d1a4: or r13, rcx
    r13 = t340;

    // 0x140f2d1b1: imul r12, r13
    r12 = t341;

    // 0x140f2d1bf: or r10, rcx
    r10 = t342;

    // 0x140f2d1c2: mov r8, rcx
    r8 = v12996;

    // 0x140f2d1d3: imul r10, rbx
    r10 = t343;

    // 0x140f2d1e1: mov rdx, r9
    rdx = v12910;

    // 0x140f2d1e4: xor rdx, rax
    rdx = v13061;

    // 0x140f2d1eb: mov rcx, rdx
    rcx = v13072;

    // 0x140f2d1f2: mov rsi, rdx
    rsi = v13072;

    // 0x140f2d1fc: add r10, r12
    r10 = t344;

    // 0x140f2d216: mov rsi, r9
    rsi = v12910;

    // 0x140f2d219: xor rsi, rdx
    rsi = v13124;

    // 0x140f2d220: mov rcx, rsi
    rcx = v13135;

    // 0x140f2d227: mov rdi, rsi
    rdi = v13135;

    // 0x140f2d242: or r11, r8
    r11 = t345;

    // 0x140f2d245: imul r11, rbx
    r11 = t346;

    // 0x140f2d249: sub r12, r10
    r12 = v13014;

    // 0x140f2d24c: add r11, r12
    r11 = t347;

    // 0x140f2d261: mov r8, r9
    r8 = v12910;

    // 0x140f2d264: mov rdx, r9
    rdx = v12910;

    // 0x140f2d267: xor rdx, rdi
    rdx = v13230;

    // 0x140f2d26e: mov rcx, rdx
    rcx = v13243;

    // 0x140f2d275: mov rsi, rdx
    rsi = v13243;

    // 0x140f2d28b: xor r8, rsi
    r8 = v13279;

    // 0x140f2d292: mov rcx, r8
    rcx = v13288;

    // 0x140f2d299: mov rax, r8
    rax = v13288;

    // 0x140f2d2bb: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12996;

    // 0x140f2d2bf: or r9, rbx
    r9 = t348;

    // 0x140f2d2cc: imul r9, rax
    r9 = t349;

    // 0x140f2d2d0: add r9, r12
    r9 = t350;

    // 0x140f2d2d3: sub r9, r11
    r9 = v13371;

    // 0x140f2d2de: imul r13, rax
    r13 = t351;

    // 0x140f2d2e2: add r10, r11
    r10 = v13226;

    // 0x140f2d2e5: add r10, r9
    r10 = v13387;

    // 0x140f2d2e8: add r13, r10
    r13 = v13391;

    // 0x140f2d300: mov r8, qword ptr [rbp - 8]
    r8 = v9440;

    // 0x140f2d304: mov rdx, r8
    rdx = v13433;

    // 0x140f2d307: xor rdx, rsi
    rdx = v13431;

    // 0x140f2d30e: mov rcx, rdx
    rcx = v13444;

    // 0x140f2d315: mov rdi, rdx
    rdi = v13444;

    // 0x140f2d32b: xor r8, rdi
    r8 = v13480;

    // 0x140f2d332: mov rcx, r8
    rcx = v13489;

    // 0x140f2d339: mov rax, r8
    rax = v13489;

    // 0x140f2d35b: or rax, rbx
    rax = t352;

    // 0x140f2d368: imul rax, rcx
    rax = t353;

    // 0x140f2d36c: add rax, r12
    rax = t354;

    // 0x140f2d36f: sub rax, r11
    rax = v13570;

    // 0x140f2d372: sub rax, r9
    rax = v13578;

    // 0x140f2d37f: mov r8, qword ptr [rbp - 8]
    r8 = v9440;

    // 0x140f2d383: mov rsi, r8
    rsi = v13596;

    // 0x140f2d386: xor rsi, rdx
    rsi = v13594;

    // 0x140f2d38d: mov rcx, rsi
    rcx = v13607;

    // 0x140f2d394: mov rdi, rsi
    rdi = v13607;

    // 0x140f2d39e: sub rax, r10
    rax = v13586;

    // 0x140f2d3b8: mov rdi, r8
    rdi = v13596;

    // 0x140f2d3bb: xor rdi, rsi
    rdi = v13659;

    // 0x140f2d3c2: mov rcx, rdi
    rcx = v13670;

    // 0x140f2d3c5: mov r8, rdi
    r8 = v13670;

    // 0x140f2d3e8: or r8, rbx
    r8 = t355;

    // 0x140f2d3f5: imul r8, rcx
    r8 = t356;

    // 0x140f2d3f9: add r8, r12
    r8 = t357;

    // 0x140f2d3fc: sub r8, r11
    r8 = v13747;

    // 0x140f2d3ff: sub r8, r9
    r8 = v13755;

    // 0x140f2d402: sub r8, r10
    r8 = v13763;

    // 0x140f2d405: sub r8, rax
    r8 = v13771;

    // 0x140f2d408: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8789;

    // 0x140f2d412: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12631;

    // 0x140f2d419: mov rdx, rsi
    rdx = v13804;

    // 0x140f2d427: add r15, r12
    r15 = t358;

    // 0x140f2d42a: add rdx, r12
    rdx = v13210;

    // 0x140f2d42d: sub r15, r11
    r15 = v13819;

    // 0x140f2d430: sub rdx, r11
    rdx = v13827;

    // 0x140f2d433: sub r15, r9
    r15 = v13835;

    // 0x140f2d436: sub rdx, r9
    rdx = v13843;

    // 0x140f2d439: add r13, r10
    r13 = v13411;

    // 0x140f2d43c: sub r15, r10
    r15 = v13851;

    // 0x140f2d43f: sub rdx, r10
    rdx = v13859;

    // 0x140f2d442: add r13, rax
    r13 = v13867;

    // 0x140f2d445: sub r15, rax
    r15 = v13875;

    // 0x140f2d448: sub rdx, rax
    rdx = v13883;

    // 0x140f2d44b: add r13, r8
    r13 = v13891;

    // 0x140f2d44e: sub r15, r8
    r15 = v13899;

    // 0x140f2d451: sub rdx, r8
    rdx = v13907;

    // 0x140f2d454: mov r10, qword ptr [rbp - 0x18]
    r10 = v12138;

    // 0x140f2d458: imul r15, r10
    r15 = v13923;

    // 0x140f2d45c: add r13, r15
    r13 = t359;

    // 0x140f2d45f: sub rdx, r15
    rdx = t360;

    // 0x140f2d462: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12719;

    // 0x140f2d466: mov rax, rbx
    rax = v13961;

    // 0x140f2d469: mov r11, qword ptr [rbp - 0x98]
    r11 = v12501;

    // 0x140f2d470: or rax, r11
    rax = t361;

    // 0x140f2d473: imul rdx, rax
    rdx = t362;

    // 0x140f2d477: add rdx, r13
    rdx = t363;

    // 0x140f2d47a: mov r12, qword ptr [rbp - 0x40]
    r12 = v8715;

    // 0x140f2d47e: mov r13, qword ptr [rbp - 0x30]
    r13 = v12845;

    // 0x140f2d48b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12536;

    // 0x140f2d492: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12601;

    // 0x140f2d499: sub rdx, rcx
    rdx = t364;

    // 0x140f2d49c: imul rdx, rax
    rdx = t365;

    // 0x140f2d4a0: add rdx, rcx
    rdx = t366;

    // 0x140f2d4b2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12549;

    // 0x140f2d4b9: imul rcx, rdx
    rcx = t367;

    // 0x140f2d4bd: imul rcx, rax
    rcx = t368;

    // 0x140f2d4c1: add rcx, rdx
    rcx = t369;

    // 0x140f2d4d3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12562;

    // 0x140f2d4da: imul rcx, rdx
    rcx = t370;

    // 0x140f2d4de: imul rcx, rax
    rcx = t371;

    // 0x140f2d4e2: add rcx, rdx
    rcx = t372;

    // 0x140f2d4ea: mov r15, rsi
    r15 = v13804;

    // 0x140f2d4ed: mov rcx, rsi
    rcx = v13804;

    // 0x140f2d50b: and rdi, r8
    rdi = v14133;

    // 0x140f2d52b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12575;

    // 0x140f2d532: sub r15, rcx
    r15 = t373;

    // 0x140f2d535: add r15, r9
    r15 = v14207;

    // 0x140f2d538: imul r15, rax
    r15 = t374;

    // 0x140f2d53c: add r15, rcx
    r15 = t375;

    // 0x140f2d555: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8776;

    // 0x140f2d559: sub rcx, rsi
    rcx = v14248;

    // 0x140f2d569: imul rdx, rax
    rdx = t376;

    // 0x140f2d56d: add rdx, rsi
    rdx = v14275;

    // 0x140f2d582: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12588;

    // 0x140f2d589: imul rcx, rdx
    rcx = t377;

    // 0x140f2d58d: imul rcx, rax
    rcx = t378;

    // 0x140f2d591: add rcx, rdx
    rcx = t379;

    // 0x140f2d59c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12614;

    // 0x140f2d5a3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12646;

    // 0x140f2d5a7: sub rdx, rcx
    rdx = t380;

    // 0x140f2d5aa: imul rdx, rax
    rdx = t381;

    // 0x140f2d5ae: add rdx, rcx
    rdx = t382;

    // 0x140f2d5c3: add rax, qword ptr [rbp - 0x48]
    rax = v14364;

    // 0x140f2d5c7: imul rax, r10
    rax = v14366;

    // 0x140f2d5cb: sub r14, rax
    r14 = t383;

    // 0x140f2d5d8: add rcx, r14
    rcx = t384;

    // 0x140f2d5db: add rax, qword ptr [rbp - 0x10]
    rax = t385;

    // 0x140f2d5e9: add rdx, rax
    rdx = t386;

    // 0x140f2d5ec: imul rcx, rbx
    rcx = t387;

    // 0x140f2d5f0: add rdx, rcx
    rdx = t388;

    // 0x140f2d605: mov rdx, r10
    rdx = v13939;

    // 0x140f2d608: imul rax, r10
    rax = v14437;

    // 0x140f2d616: imul rdx, rcx
    rdx = v14445;

    // 0x140f2d627: imul rcx, r11
    rcx = v14453;

    // 0x140f2d62e: mov rsi, rdx
    rsi = v14465;

    // 0x140f2d63e: imul rdx, rbx
    rdx = t389;

    // 0x140f2d649: add rax, rdx
    rax = t390;

    // 0x140f2d656: add rcx, rax
    rcx = t391;

    // 0x140f2d659: add rcx, r13
    rcx = t392;

    // 0x140f2d663: pop rbp
    rbp = v8725;

    // 0x1403a4b1a: mov rsp, r12
    rsp = v13986;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13978;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14028;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14059;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14090;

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
    r9 = v14227;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14279;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14310;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8226;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8288;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14345;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14563;

    // 0x14014ff7b: mov rax, rcx
    rax = v14557;

    // 0x14014ff88: mov r10, rsi
    r10 = v14691;

    // 0x14014ff8b: imul r10, r8
    r10 = t393;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14699;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t394;

    // 0x14014ff96: mov rcx, r10
    rcx = v14699;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t395;

    // 0x14014ff9d: shr rbx, cl
    rbx = t396;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14613;

    // 0x14014ffa3: xor rbx, r10
    rbx = t397;

    // 0x14014ffa6: imul rbx, r8
    rbx = t398;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t399;

    // 0x14014ffad: shl rax, 0x30
    rax = t400;

    // 0x14014ffb1: or rax, r9
    rax = t401;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t402;

    // 0x14014ffc9: neg rcx
    rcx = t403;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t404;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t405;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t406;

    // 0x14014fff8: imul rdx, rbx
    rdx = t407;

    // 0x140150003: sub r9, rdx
    r9 = t408;

    // 0x140150006: mov rdx, rax
    rdx = v14755;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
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
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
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
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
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
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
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
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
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

    // 0x14038ef48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400577f5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140057806: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14100aa09: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100aa51: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x14100aa6c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14100aa7c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xbf035afbf2a307f4;

    // 0x14100aa86: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x14100aa96: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe75422b88297913e;

    // 0x14100aa9d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x14100aaad: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe75422b88297913d;

    // 0x14100aab0: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x14100aab8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2968;

    // 0x14100aacc: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x14100aadc: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14100aaf3: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3064;

    // 0x14100ab0c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3092;

    // 0x14100ab16: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x14100ab45: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2809;

    // 0x14100ab69: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x14100ab88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x5b;
    *(uint8_t*)0x7fff001fecfe = 0xa9;
    *(uint8_t*)0x7fff001fecfd = 0x65;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x34;
    *(uint64_t*)0x7fff001fecf8 = v3254;

    // 0x14100abc2: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t493;

    // 0x14100abc9: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x14100abe9: and ebx, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x14100abef: and r8d, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x14100abf5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t502;
    *(uint8_t*)0x7fff001fee06 = t503;
    *(uint8_t*)0x7fff001fee05 = t504;
    *(uint8_t*)0x7fff001fee04 = t505;
    *(uint8_t*)0x7fff001fee03 = t506;
    *(uint8_t*)0x7fff001fee02 = t507;
    *(uint8_t*)0x7fff001fee01 = t508;
    *(uint64_t*)0x7fff001fee00 = v3399;

    // 0x14100ac10: cmp ecx, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x14100ac19: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100ac2c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t510;
    *(uint8_t*)0x7fff001fed7e = t511;
    *(uint8_t*)0x7fff001fed7d = t512;
    *(uint8_t*)0x7fff001fed7c = t513;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v3307;

    // 0x14100ac3a: add esi, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x14100ac53: lea eax, [r8 + r12]
    *(bytes<0>*)<sym> = t515;

    // 0x14100ac5d: add r13d, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x14100ac60: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3309;

    // 0x14100ac67: and ecx, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x14100ac6d: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t518;
    *(uint8_t*)0x7fff001fedca = t519;
    *(uint8_t*)0x7fff001fedc9 = t520;
    *(uint32_t*)0x7fff001fedc8 = v3616;

    // 0x14100ac74: add eax, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x14100ac77: and eax, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14100ac7c: cmp edi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x14100ac81: lea edx, [r15 + r12]
    *(bytes<0>*)<sym> = t523;

    // 0x14100ac87: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t524;

    // 0x14100ac91: and edi, r15d
    *(bytes<0>*)<sym> = t525;

    // 0x14100ac94: or edi, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x14100ac96: add edi, esi
    *(bytes<0>*)<sym> = t527;

    // 0x14100ac9a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100aca2: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100ace8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t528;
    *(uint8_t*)0x7fff001fed0e = t529;
    *(uint8_t*)0x7fff001fed0d = t530;
    *(uint8_t*)0x7fff001fed0c = t531;
    *(uint8_t*)0x7fff001fed0b = t532;
    *(uint8_t*)0x7fff001fed0a = t533;
    *(uint8_t*)0x7fff001fed09 = t534;
    *(uint64_t*)0x7fff001fed08 = v3795;

    // 0x14100ad21: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t535;
    *(uint8_t*)0x7fff001fecf6 = t536;
    *(uint8_t*)0x7fff001fecf5 = t537;
    *(uint8_t*)0x7fff001fecf4 = t538;
    *(uint8_t*)0x7fff001fecf3 = t539;
    *(uint8_t*)0x7fff001fecf2 = t540;
    *(uint8_t*)0x7fff001fecf1 = t541;
    *(uint64_t*)0x7fff001fecf0 = v3865;

    // 0x14100ad30: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t542;

    // 0x14100ad33: and edx, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x14100ad40: cmp r11d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x14100ad47: sub r12d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x14100ad4a: add r8d, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x14100ad4d: add r8d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14100ad50: add r8d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x14100ad53: add r8d, r12d
    *(bytes<0>*)<sym> = t548;

    // 0x14100ad56: and r9d, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x14100ad66: cmp dword ptr [rbp - 0x68], r9d
    *(bytes<0>*)<sym> = t550;

    // 0x14100ad6d: add ecx, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x14100ad73: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t552;

    // 0x14100ad7d: and r8d, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x14100ad80: or r8d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x14100ad83: add r8d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x14100ad86: add r8d, edi
    *(bytes<0>*)<sym> = t556;

    // 0x14100ae80: cmp r8, rax
    *(bytes<0>*)<sym> = t557;

    // 0x14100ae8b: and ecx, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14100ae91: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t559;
    *(uint8_t*)0x7fff001fed16 = t560;
    *(uint8_t*)0x7fff001fed15 = t561;
    *(uint8_t*)0x7fff001fed14 = t562;
    *(uint8_t*)0x7fff001fed13 = t563;
    *(uint8_t*)0x7fff001fed12 = t564;
    *(uint8_t*)0x7fff001fed11 = t565;
    *(uint64_t*)0x7fff001fed10 = v4373;

    // 0x14100aebe: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t566;
    *(uint8_t*)0x7fff001fed1e = t567;
    *(uint8_t*)0x7fff001fed1d = t568;
    *(uint8_t*)0x7fff001fed1c = t569;
    *(uint8_t*)0x7fff001fed1b = t570;
    *(uint8_t*)0x7fff001fed1a = t571;
    *(uint8_t*)0x7fff001fed19 = t572;
    *(uint64_t*)0x7fff001fed18 = v4412;

    // 0x14100aec8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0x8a;
    *(uint8_t*)0x7fff001fedcd = 0xf6;
    *(uint8_t*)0x7fff001fedcc = 0x1e;
    *(uint8_t*)0x7fff001fedcb = 0x3a;
    *(uint8_t*)0x7fff001fedca = 0xf9;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v4431;

    // 0x14100aed0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v4444;

    // 0x14100aed8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t580;
    *(uint8_t*)0x7fff001fedfe = t581;
    *(uint8_t*)0x7fff001fedfd = t582;
    *(uint8_t*)0x7fff001fedfc = t583;
    *(uint8_t*)0x7fff001fedfb = t584;
    *(uint8_t*)0x7fff001fedfa = t585;
    *(uint8_t*)0x7fff001fedf9 = t586;
    *(uint64_t*)0x7fff001fedf8 = v4457;

    // 0x14100aee0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t587;
    *(uint8_t*)0x7fff001fed96 = t588;
    *(uint8_t*)0x7fff001fed95 = t589;
    *(uint8_t*)0x7fff001fed94 = t590;
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint64_t*)0x7fff001fed90 = v4470;

    // 0x14100aef5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t594;
    *(uint8_t*)0x7fff001fed2e = t595;
    *(uint8_t*)0x7fff001fed2d = t596;
    *(uint8_t*)0x7fff001fed2c = t597;
    *(uint8_t*)0x7fff001fed2b = t598;
    *(uint8_t*)0x7fff001fed2a = t599;
    *(uint8_t*)0x7fff001fed29 = t600;
    *(uint64_t*)0x7fff001fed28 = v4485;

    // 0x14100af03: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t601;
    *(uint8_t*)0x7fff001fed4e = t602;
    *(uint8_t*)0x7fff001fed4d = t603;
    *(uint8_t*)0x7fff001fed4c = t604;
    *(uint8_t*)0x7fff001fed4b = t605;
    *(uint8_t*)0x7fff001fed4a = t606;
    *(uint8_t*)0x7fff001fed49 = t607;
    *(uint64_t*)0x7fff001fed48 = v4498;

    // 0x14100af11: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t608;
    *(uint8_t*)0x7fff001fed06 = t609;
    *(uint8_t*)0x7fff001fed05 = t610;
    *(uint8_t*)0x7fff001fed04 = t611;
    *(uint8_t*)0x7fff001fed03 = t612;
    *(uint8_t*)0x7fff001fed02 = t613;
    *(uint8_t*)0x7fff001fed01 = t614;
    *(uint64_t*)0x7fff001fed00 = v4511;

    // 0x14100af2a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t615;
    *(uint8_t*)0x7fff001fed26 = t616;
    *(uint8_t*)0x7fff001fed25 = t617;
    *(uint8_t*)0x7fff001fed24 = t618;
    *(uint8_t*)0x7fff001fed23 = t619;
    *(uint8_t*)0x7fff001fed22 = t620;
    *(uint8_t*)0x7fff001fed21 = t621;
    *(uint64_t*)0x7fff001fed20 = v4528;

    // 0x14100af4e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2a9b67d703347bed;

    // 0x14100af54: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4575;

    // 0x14100af64: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2a9b67d703347bee;

    // 0x14100af6d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4605;

    // 0x14100b05d: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4887;

    // 0x14100b0a5: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4966;

    // 0x14100b123: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b12c: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b160: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b166: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b179: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b18e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5298;

    // 0x14100b1a9: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b1d4: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5381;

    // 0x14100b20d: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5443;

    // 0x14100b2a1: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v5619;

    // 0x14100b2d6: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5570;

    // 0x14100b34f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9139d0d099112865;

    // 0x14100b363: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5841;

    // 0x14100b45f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6130;

    // 0x14100b4aa: and r9d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x14100b4ad: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t623;
    *(uint8_t*)0x7fff001fee16 = t624;
    *(uint8_t*)0x7fff001fee15 = t625;
    *(uint8_t*)0x7fff001fee14 = t626;
    *(uint8_t*)0x7fff001fee13 = t627;
    *(uint8_t*)0x7fff001fee12 = t628;
    *(uint8_t*)0x7fff001fee11 = t629;
    *(uint64_t*)0x7fff001fee10 = v6227;

    // 0x14100b4f6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6331;

    // 0x14100b501: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6348;

    // 0x14100b61c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6667;

    // 0x14100b663: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v6753;

    // 0x14100b6a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t637;
    *(uint8_t*)0x7fff001fee0e = t638;
    *(uint8_t*)0x7fff001fee0d = t639;
    *(uint8_t*)0x7fff001fee0c = t640;
    *(uint8_t*)0x7fff001fee0b = t641;
    *(uint8_t*)0x7fff001fee0a = t642;
    *(uint8_t*)0x7fff001fee09 = t643;
    *(uint64_t*)0x7fff001fee08 = v6861;

    // 0x14100b74c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6695;

    // 0x14100b757: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t644;
    *(uint8_t*)0x7fff001fee06 = t645;
    *(uint8_t*)0x7fff001fee05 = t646;
    *(uint8_t*)0x7fff001fee04 = t647;
    *(uint8_t*)0x7fff001fee03 = t648;
    *(uint8_t*)0x7fff001fee02 = t649;
    *(uint8_t*)0x7fff001fee01 = t650;
    *(uint64_t*)0x7fff001fee00 = v7096;

    // 0x14100b774: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v7133;

    // 0x14100b77e: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7151;

    // 0x14100b795: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7187;

    // 0x14100b7a0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t651;
    *(uint8_t*)0x7fff001fedfe = t652;
    *(uint8_t*)0x7fff001fedfd = t653;
    *(uint8_t*)0x7fff001fedfc = t654;
    *(uint8_t*)0x7fff001fedfb = t655;
    *(uint8_t*)0x7fff001fedfa = t656;
    *(uint8_t*)0x7fff001fedf9 = t657;
    *(uint64_t*)0x7fff001fedf8 = v7209;

    // 0x14100b8d3: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b8db: cmp esi, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14100b8f5: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fecef = 0x45;
    *(uint8_t*)0x7fff001fecee = 0x59;
    *(uint8_t*)0x7fff001feced = 0x6e;
    *(uint8_t*)0x7fff001fecec = 0x5b;
    *(uint8_t*)0x7fff001feceb = 0x8;
    *(uint8_t*)0x7fff001fecea = 0x67;
    *(uint8_t*)0x7fff001fece9 = 0x7e;
    *(uint64_t*)0x7fff001fece8 = v7576;

    // 0x14100b917: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b92c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b934: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14100b93e: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v7710;

    // 0x14100b945: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v7723;

    // 0x14100b94d: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v7736;

    // 0x14100b951: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t679;
    *(uint8_t*)0x7fff001fee8e = t680;
    *(uint8_t*)0x7fff001fee8d = t681;
    *(uint8_t*)0x7fff001fee8c = t682;
    *(uint8_t*)0x7fff001fee8b = t683;
    *(uint8_t*)0x7fff001fee8a = t684;
    *(uint8_t*)0x7fff001fee89 = t685;
    *(uint64_t*)0x7fff001fee88 = v7294;

    // 0x14100b955: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t686;
    *(uint8_t*)0x7fff001fee96 = t687;
    *(uint8_t*)0x7fff001fee95 = t688;
    *(uint8_t*)0x7fff001fee94 = t689;
    *(uint8_t*)0x7fff001fee93 = t690;
    *(uint8_t*)0x7fff001fee92 = t691;
    *(uint8_t*)0x7fff001fee91 = t692;
    *(uint64_t*)0x7fff001fee90 = v7481;

    // 0x14100b959: mov qword ptr [r9 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7499;

    // 0x14100b993: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t693;
    *(uint8_t*)0x7fff001fef2e = t694;
    *(uint8_t*)0x7fff001fef2d = t695;
    *(uint8_t*)0x7fff001fef2c = t696;
    *(uint8_t*)0x7fff001fef2b = t697;
    *(uint8_t*)0x7fff001fef2a = t698;
    *(uint8_t*)0x7fff001fef29 = t699;
    *(uint64_t*)0x7fff001fef28 = v7840;

    // 0x14100ba44: mov qword ptr [r9 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8042;

    // 0x14100bab5: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t700;
    *(uint8_t*)0x7fff001fef46 = t701;
    *(uint8_t*)0x7fff001fef45 = t702;
    *(uint8_t*)0x7fff001fef44 = t703;
    *(uint8_t*)0x7fff001fef43 = t704;
    *(uint8_t*)0x7fff001fef42 = t705;
    *(uint8_t*)0x7fff001fef41 = t706;
    *(uint64_t*)0x7fff001fef40 = v8164;

    // 0x14100baf4: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t707;
    *(uint8_t*)0x7fff001fef66 = t708;
    *(uint8_t*)0x7fff001fef65 = t709;
    *(uint8_t*)0x7fff001fef64 = t710;
    *(uint8_t*)0x7fff001fef63 = t711;
    *(uint8_t*)0x7fff001fef62 = t712;
    *(uint8_t*)0x7fff001fef61 = t713;
    *(uint64_t*)0x7fff001fef60 = v8226;

    // 0x14100bb33: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t714;
    *(uint8_t*)0x7fff001fef96 = t715;
    *(uint8_t*)0x7fff001fef95 = t716;
    *(uint8_t*)0x7fff001fef94 = t717;
    *(uint8_t*)0x7fff001fef93 = t718;
    *(uint8_t*)0x7fff001fef92 = t719;
    *(uint8_t*)0x7fff001fef91 = t720;
    *(uint64_t*)0x7fff001fef90 = v8288;

    // 0x14100bb4f: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v8323;

    // 0x14100bb92: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8397;

    // 0x14100bbfb: mov ebx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x14100bc50: mov qword ptr [r9 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v8586;

    // 0x140f2c3e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t729;
    *(uint8_t*)0x7fff001fee36 = t730;
    *(uint8_t*)0x7fff001fee35 = t731;
    *(uint8_t*)0x7fff001fee34 = t732;
    *(uint8_t*)0x7fff001fee33 = t733;
    *(uint8_t*)0x7fff001fee32 = t734;
    *(uint8_t*)0x7fff001fee31 = t735;
    *(uint64_t*)0x7fff001fee30 = v8725;

    // 0x140f2c3f4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v8715;

    // 0x140f2c400: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v8763;

    // 0x140f2c40c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8776;

    // 0x140f2c425: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3b05c2be149de;

    // 0x140f2c53f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9108;

    // 0x140f2c585: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46c58805649d4e98;

    // 0x140f2c595: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9211;

    // 0x140f2c68b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5441087b9831f333;

    // 0x140f2c6b8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9555;

    // 0x140f2c796: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9440;

    // 0x140f2c7c8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xedc5a3a334e62849;

    // 0x140f2c7f5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9942;

    // 0x140f2c84d: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x9e;
    *(uint8_t*)0x7fff001fede6 = 0xc1;
    *(uint8_t*)0x7fff001fede5 = 0x23;
    *(uint8_t*)0x7fff001fede4 = 0x12;
    *(uint8_t*)0x7fff001fede3 = 0x75;
    *(uint8_t*)0x7fff001fede2 = 0xa2;
    *(uint8_t*)0x7fff001fede1 = 0x57;
    *(uint64_t*)0x7fff001fede0 = v8789;

    // 0x140f2c895: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10118;

    // 0x140f2c919: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t736;
    *(uint8_t*)0x7fff001fed66 = t737;
    *(uint8_t*)0x7fff001fed65 = t738;
    *(uint8_t*)0x7fff001fed64 = t739;
    *(uint8_t*)0x7fff001fed63 = t740;
    *(uint8_t*)0x7fff001fed62 = t741;
    *(uint8_t*)0x7fff001fed61 = t742;
    *(uint64_t*)0x7fff001fed60 = v10185;

    // 0x140f2c95c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t743;
    *(uint8_t*)0x7fff001fee26 = t744;
    *(uint8_t*)0x7fff001fee25 = t745;
    *(uint8_t*)0x7fff001fee24 = t746;
    *(uint8_t*)0x7fff001fee23 = t747;
    *(uint8_t*)0x7fff001fee22 = t748;
    *(uint8_t*)0x7fff001fee21 = t749;
    *(uint64_t*)0x7fff001fee20 = v10341;

    // 0x140f2c960: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8808;

    // 0x140f2c96b: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v10373;

    // 0x140f2c973: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v10388;

    // 0x140f2c9bb: cmp r9, rax
    *(bytes<0>*)<sym> = t750;

    // 0x140f2c9c2: and r12d, edx
    *(bytes<0>*)<sym> = t751;

    // 0x140f2c9eb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x1fa7a4;

    // 0x140f2c9f5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1f9a0d;

    // 0x140f2ca08: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140f2cb01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x296b31538f91b631;

    // 0x140f2cbf9: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t752;
    *(uint8_t*)0x7fff001fed46 = t753;
    *(uint8_t*)0x7fff001fed45 = t754;
    *(uint8_t*)0x7fff001fed44 = t755;
    *(uint8_t*)0x7fff001fed43 = t756;
    *(uint8_t*)0x7fff001fed42 = t757;
    *(uint8_t*)0x7fff001fed41 = t758;
    *(uint64_t*)0x7fff001fed40 = v11188;

    // 0x140f2cc06: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v11208;

    // 0x140f2cc48: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10349;

    // 0x140f2cd41: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11601;

    // 0x140f2cd4c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11227;

    // 0x140f2cd57: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11619;

    // 0x140f2cd72: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11670;

    // 0x140f2ce82: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t759;
    *(uint8_t*)0x7fff001fee26 = t760;
    *(uint8_t*)0x7fff001fee25 = t761;
    *(uint8_t*)0x7fff001fee24 = t762;
    *(uint8_t*)0x7fff001fee23 = t763;
    *(uint8_t*)0x7fff001fee22 = t764;
    *(uint8_t*)0x7fff001fee21 = t765;
    *(uint64_t*)0x7fff001fee20 = v12017;

    // 0x140f2cec9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xac5f4156066e2872;

    // 0x140f2ced8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12138;

    // 0x140f2cefc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12166;

    // 0x140f2d013: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12501;

    // 0x140f2d030: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t766;
    *(uint8_t*)0x7fff001fed96 = t767;
    *(uint8_t*)0x7fff001fed95 = t768;
    *(uint8_t*)0x7fff001fed94 = t769;
    *(uint8_t*)0x7fff001fed93 = t770;
    *(uint8_t*)0x7fff001fed92 = t771;
    *(uint8_t*)0x7fff001fed91 = t772;
    *(uint64_t*)0x7fff001fed90 = v12536;

    // 0x140f2d03b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t773;
    *(uint8_t*)0x7fff001fed8e = t774;
    *(uint8_t*)0x7fff001fed8d = t775;
    *(uint8_t*)0x7fff001fed8c = t776;
    *(uint8_t*)0x7fff001fed8b = t777;
    *(uint8_t*)0x7fff001fed8a = t778;
    *(uint8_t*)0x7fff001fed89 = t779;
    *(uint64_t*)0x7fff001fed88 = v12549;

    // 0x140f2d046: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t780;
    *(uint8_t*)0x7fff001fed86 = t781;
    *(uint8_t*)0x7fff001fed85 = t782;
    *(uint8_t*)0x7fff001fed84 = t783;
    *(uint8_t*)0x7fff001fed83 = t784;
    *(uint8_t*)0x7fff001fed82 = t785;
    *(uint8_t*)0x7fff001fed81 = t786;
    *(uint64_t*)0x7fff001fed80 = v12562;

    // 0x140f2d054: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t787;
    *(uint8_t*)0x7fff001fed7e = t788;
    *(uint8_t*)0x7fff001fed7d = t789;
    *(uint8_t*)0x7fff001fed7c = t790;
    *(uint8_t*)0x7fff001fed7b = t791;
    *(uint8_t*)0x7fff001fed7a = t792;
    *(uint8_t*)0x7fff001fed79 = t793;
    *(uint64_t*)0x7fff001fed78 = v12575;

    // 0x140f2d062: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t794;
    *(uint8_t*)0x7fff001fed76 = t795;
    *(uint8_t*)0x7fff001fed75 = t796;
    *(uint8_t*)0x7fff001fed74 = t797;
    *(uint8_t*)0x7fff001fed73 = t798;
    *(uint8_t*)0x7fff001fed72 = t799;
    *(uint8_t*)0x7fff001fed71 = t800;
    *(uint64_t*)0x7fff001fed70 = v12588;

    // 0x140f2d070: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t801;
    *(uint8_t*)0x7fff001feda6 = t802;
    *(uint8_t*)0x7fff001feda5 = t803;
    *(uint8_t*)0x7fff001feda4 = t804;
    *(uint8_t*)0x7fff001feda3 = t805;
    *(uint8_t*)0x7fff001feda2 = t806;
    *(uint8_t*)0x7fff001feda1 = t807;
    *(uint64_t*)0x7fff001feda0 = v12601;

    // 0x140f2d07e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t808;
    *(uint8_t*)0x7fff001fed6e = t809;
    *(uint8_t*)0x7fff001fed6d = t810;
    *(uint8_t*)0x7fff001fed6c = t811;
    *(uint8_t*)0x7fff001fed6b = t812;
    *(uint8_t*)0x7fff001fed6a = t813;
    *(uint8_t*)0x7fff001fed69 = t814;
    *(uint64_t*)0x7fff001fed68 = v12614;

    // 0x140f2d091: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12631;

    // 0x140f2d0a0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12646;

    // 0x140f2d0d8: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12703;

    // 0x140f2d0dc: and edi, edx
    *(bytes<0>*)<sym> = t815;

    // 0x140f2d0de: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t816;
    *(uint8_t*)0x7fff001fee0e = t817;
    *(uint8_t*)0x7fff001fee0d = t818;
    *(uint8_t*)0x7fff001fee0c = t819;
    *(uint8_t*)0x7fff001fee0b = t820;
    *(uint8_t*)0x7fff001fee0a = t821;
    *(uint8_t*)0x7fff001fee09 = t822;
    *(uint64_t*)0x7fff001fee08 = v12719;

    // 0x140f2d12c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t823;
    *(uint8_t*)0x7fff001fee06 = t824;
    *(uint8_t*)0x7fff001fee05 = t825;
    *(uint8_t*)0x7fff001fee04 = t826;
    *(uint8_t*)0x7fff001fee03 = t827;
    *(uint8_t*)0x7fff001fee02 = t828;
    *(uint8_t*)0x7fff001fee01 = t829;
    *(uint64_t*)0x7fff001fee00 = v12845;

    // 0x140f2d1c5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t830;
    *(uint8_t*)0x7fff001fee16 = t831;
    *(uint8_t*)0x7fff001fee15 = t832;
    *(uint8_t*)0x7fff001fee14 = t833;
    *(uint8_t*)0x7fff001fee13 = t834;
    *(uint8_t*)0x7fff001fee12 = t835;
    *(uint8_t*)0x7fff001fee11 = t836;
    *(uint64_t*)0x7fff001fee10 = v12996;

    // 0x140f2d482: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v13988;

    // 0x140f2d486: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v13978;

    // 0x140f2d4a3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t851;
    *(uint8_t*)0x7fff001fee76 = t852;
    *(uint8_t*)0x7fff001fee75 = t853;
    *(uint8_t*)0x7fff001fee74 = t854;
    *(uint8_t*)0x7fff001fee73 = t855;
    *(uint8_t*)0x7fff001fee72 = t856;
    *(uint8_t*)0x7fff001fee71 = t857;
    *(uint64_t*)0x7fff001fee70 = v14028;

    // 0x140f2d4c4: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t858;
    *(uint8_t*)0x7fff001fee8e = t859;
    *(uint8_t*)0x7fff001fee8d = t860;
    *(uint8_t*)0x7fff001fee8c = t861;
    *(uint8_t*)0x7fff001fee8b = t862;
    *(uint8_t*)0x7fff001fee8a = t863;
    *(uint8_t*)0x7fff001fee89 = t864;
    *(uint64_t*)0x7fff001fee88 = v14059;

    // 0x140f2d4e5: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t865;
    *(uint8_t*)0x7fff001fee96 = t866;
    *(uint8_t*)0x7fff001fee95 = t867;
    *(uint8_t*)0x7fff001fee94 = t868;
    *(uint8_t*)0x7fff001fee93 = t869;
    *(uint8_t*)0x7fff001fee92 = t870;
    *(uint8_t*)0x7fff001fee91 = t871;
    *(uint64_t*)0x7fff001fee90 = v14090;

    // 0x140f2d511: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2d51e: cmp rdi, r15
    *(bytes<0>*)<sym> = v14135;

    // 0x140f2d53f: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t872;
    *(uint8_t*)0x7fff001fef2e = t873;
    *(uint8_t*)0x7fff001fef2d = t874;
    *(uint8_t*)0x7fff001fef2c = t875;
    *(uint8_t*)0x7fff001fef2b = t876;
    *(uint8_t*)0x7fff001fef2a = t877;
    *(uint8_t*)0x7fff001fef29 = t878;
    *(uint64_t*)0x7fff001fef28 = v14227;

    // 0x140f2d570: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v14279;

    // 0x140f2d594: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t886;
    *(uint8_t*)0x7fff001fef46 = t887;
    *(uint8_t*)0x7fff001fef45 = t888;
    *(uint8_t*)0x7fff001fef44 = t889;
    *(uint8_t*)0x7fff001fef43 = t890;
    *(uint8_t*)0x7fff001fef42 = t891;
    *(uint8_t*)0x7fff001fef41 = t892;
    *(uint64_t*)0x7fff001fef40 = v14310;

    // 0x140f2d5b1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t893;
    *(uint8_t*)0x7fff001fefb6 = t894;
    *(uint8_t*)0x7fff001fefb5 = t895;
    *(uint8_t*)0x7fff001fefb4 = t896;
    *(uint8_t*)0x7fff001fefb3 = t897;
    *(uint8_t*)0x7fff001fefb2 = t898;
    *(uint8_t*)0x7fff001fefb1 = t899;
    *(uint64_t*)0x7fff001fefb0 = v14345;

    // 0x140f2d5f3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t900;
    *(uint8_t*)0x7fff001fefde = t901;
    *(uint8_t*)0x7fff001fefdd = t902;
    *(uint8_t*)0x7fff001fefdc = t903;
    *(uint8_t*)0x7fff001fefdb = t904;
    *(uint8_t*)0x7fff001fefda = t905;
    *(uint8_t*)0x7fff001fefd9 = t906;
    *(uint64_t*)0x7fff001fefd8 = v14418;

    // 0x1403a4b1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4b22;

    // 0x1403a4b2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4b2e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t907;
    *(uint8_t*)0x7fff001feff6 = t908;
    *(uint8_t*)0x7fff001feff5 = t909;
    *(uint8_t*)0x7fff001feff4 = t910;
    *(uint8_t*)0x7fff001feff3 = t911;
    *(uint8_t*)0x7fff001feff2 = t912;
    *(uint8_t*)0x7fff001feff1 = t913;
    *(uint64_t*)0x7fff001feff0 = v14569;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t914;
    *(uint8_t*)0x7fff001fefee = t915;
    *(uint8_t*)0x7fff001fefed = t916;
    *(uint8_t*)0x7fff001fefec = t917;
    *(uint8_t*)0x7fff001fefeb = t918;
    *(uint8_t*)0x7fff001fefea = t919;
    *(uint8_t*)0x7fff001fefe9 = t920;
    *(uint64_t*)0x7fff001fefe8 = v14577;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v14609;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint8_t*)0x7fff001fefdb = t932;
    *(uint8_t*)0x7fff001fefda = t933;
    *(uint8_t*)0x7fff001fefd9 = t934;
    *(uint64_t*)0x7fff001fefd8 = v14607;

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
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;
```
