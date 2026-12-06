# Devirtualized pseudocode — chain driver_1404991af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404991af` |
| seed | `0xcb808e38434d3b71` |
| insns_emulated | `4000` |
| expected_insns | `1284` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1186 |
| raw mem_writes | 6776 |
| stmts after lifting | 2738 |
| constant-only writes before fold | 1304 |
| constant-only writes after fold  | 1304 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 830 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14be
```

## CSE common sub-expressions

```
    t1 = (v3456 - v3449)
    t2 = (v3466 + v3458)
    t3 = (v3478 + v3488)
    t4 = (v4985 & v4970)
    t5 = (v4983 >> 0x1a)
    t6 = (v5008 & v4970)
    t7 = zext<?>(v5103)
    t8 = zext<?>(v5153)
    t9 = zext<?>(v5156)
   t10 = zext<?>(v5164)
   t11 = zext<?>(v5172)
   t12 = (v5180 >> 0x1b)
   t13 = zext<?>(v5189)
   t14 = zext<?>(v5194)
   t15 = zext<?>(v5228)
   t16 = (v5282 >> 0x34)
   t17 = (v5447 >> 0x1a)
   t18 = (v5483 << 0x1b)
   t19 = (v5173 | v5493)
   t20 = (v5507 >> 0x35)
   t21 = zext<?>(v5534)
   t22 = zext<?>(v5550)
   t23 = (v5558 >> 0x36)
   t24 = concat(v3898, v3899, v3900, v3901, v5598, v5599, v5600, v5601)
   t25 = zext<?>(v5733)
   t26 = (v5758 & v5500)
   t27 = (v5750 << 0x36)
   t28 = (v5760 | v5767)
   t29 = (v5802 - v5794)
   t30 = (v5812 + v5804)
   t31 = (v5824 + v5832)
   t32 = (v5863 ^ v5859)
   t33 = (v5865 * v5859)
   t34 = (v5876 >> 0x3c)
   t35 = (v5885 >> 0x20)
   t36 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t37 = (v5894 ^ v5872)
   t38 = (v5910 ^ v5908)
   t39 = (v5912 * v5908)
   t40 = (v5923 >> 0x3c)
   t41 = (v5932 >> 0x20)
   t42 = (v5934 >> (zext<64>(extract<7:0>(v5925)) & 0x3f))
   t43 = (v5901 * v5859)
   t44 = (v5941 ^ v5919)
   t45 = (v5952 * v5908)
   t46 = (v5959 ^ v5948)
   t47 = (v5972 ^ v5970)
   t48 = (v5976 * v5970)
   t49 = (v5987 >> 0x3c)
   t50 = (v5996 >> 0x20)
   t51 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
   t52 = (v6012 + v5963)
   t53 = (v6005 ^ v5983)
   t54 = (v6022 * v5970)
   t55 = (v6029 ^ v5948)
   t56 = (v6040 ^ v6033)
   t57 = (v6051 ^ v6049)
   t58 = (v6053 * v6049)
   t59 = (v6064 >> 0x3c)
   t60 = (v6073 >> 0x20)
   t61 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
   t62 = (v6082 ^ v6060)
   t63 = (v6089 * v6049)
   t64 = (v6096 ^ v5948)
   t65 = (v6107 ^ v6100)
   t66 = (v6109 | v6042)
   t67 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
   t68 = (v6134 ^ v6132)
   t69 = (v6136 * v6132)
   t70 = (v6147 >> 0x3c)
   t71 = (v6156 >> 0x20)
   t72 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
   t73 = (v6165 ^ v6143)
   t74 = (v6172 * v6132)
   t75 = (v6179 ^ v5948)
   t76 = concat(0x0, ((v6198 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v6204)
   t78 = (v6205 * v6014)
   t79 = (v6505 - v6216)
   t80 = (v6507 + 0x5ca1d)
   t81 = (v6560 ^ v6556)
   t82 = (v6562 * v6556)
   t83 = (v6573 >> 0x3c)
   t84 = (v6582 >> 0x20)
   t85 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
   t86 = (v6591 ^ v6569)
   t87 = (v6620 * v6556)
   t88 = (v6633 ^ v6631)
   t89 = (v6637 * v6631)
   t90 = (v6648 >> 0x3c)
   t91 = (v6657 >> 0x20)
   t92 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
   t93 = (v6666 ^ v6644)
   t94 = (v6673 * v6631)
   t95 = (v6680 ^ v6627)
   t96 = (v6693 ^ v6691)
   t97 = (v6695 * v6691)
   t98 = (v6706 >> 0x3c)
   t99 = (v6715 >> 0x20)
  t100 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t101 = (v6731 ^ v6684)
  t102 = (v6724 ^ v6702)
  t103 = (v6740 * v6691)
  t104 = (v6747 ^ v6627)
  t105 = (v6758 ^ v6751)
  t106 = (v6536 + v6515)
  t107 = (v6775 - v6767)
  t108 = (v6767 + v6785)
  t109 = (v6817 - v6802)
  t110 = (v6760 | v6733)
  t111 = concat(0x51dba0, ((v6849 == 1) ? 0x1 : 0x0))
  t112 = concat(0x51dba0, (((v6849 == 1) ? 0x1 : 0x0) & 0x1))
  t113 = (v6864 ^ v6860)
  t114 = (v6866 * v6860)
  t115 = (v6877 >> 0x3c)
  t116 = (v6886 >> 0x20)
  t117 = (v6888 >> (zext<64>(extract<7:0>(v6879)) & 0x3f))
  t118 = (v6895 ^ v6873)
  t119 = (v6902 * v6860)
  t120 = (v6909 ^ v6627)
  t121 = concat(0x0, ((v6935 == 1) ? 0x1 : 0x0))
  t122 = (v6941 ^ v6939)
  t123 = (v6943 * v6939)
  t124 = (v6954 >> 0x3c)
  t125 = (v6963 >> 0x20)
  t126 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t127 = zext<?>(v6980)
  t128 = zext<?>(v6983)
  t129 = (v6972 ^ v6950)
  t130 = (v7002 * v6939)
  t131 = (v7009 ^ v6627)
  t132 = (v7031 - v6767)
  t133 = (v7033 - v6804)
  t134 = (v7041 - v6840)
  t135 = (v7057 + v7049)
  t136 = (v7059 * v6984)
  t137 = (v6840 + v7067)
  t138 = (v7084 - v7071)
  t139 = (v7086 - v6802)
  t140 = (v7106 ^ v7102)
  t141 = (v7108 * v7102)
  t142 = (v7119 >> 0x3c)
  t143 = (v7128 >> 0x20)
  t144 = (v7130 >> (zext<64>(extract<7:0>(v7121)) & 0x3f))
  t145 = (v7137 ^ v7115)
  t146 = (v7153 ^ v7151)
  t147 = (v7155 * v7151)
  t148 = (v7166 >> 0x3c)
  t149 = (v7175 >> 0x20)
  t150 = (v7177 >> (zext<64>(extract<7:0>(v7168)) & 0x3f))
  t151 = (v7144 * v7102)
  t152 = (v7184 ^ v7162)
  t153 = (v7195 * v7151)
  t154 = (v7202 ^ v7191)
  t155 = (v7215 ^ v7213)
  t156 = (v7217 * v7213)
  t157 = (v7228 >> 0x3c)
  t158 = (v7237 >> 0x20)
  t159 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t160 = (v7253 ^ v7206)
  t161 = (v7246 ^ v7224)
  t162 = (v7262 * v7213)
  t163 = (v7269 ^ v7191)
  t164 = (v7280 ^ v7273)
  t165 = (v7282 | v7255)
  t166 = (v7298 ^ v7296)
  t167 = (v7300 * v7296)
  t168 = (v7311 >> 0x3c)
  t169 = (v7320 >> 0x20)
  t170 = (v7322 >> (zext<64>(extract<7:0>(v7313)) & 0x3f))
  t171 = (v7329 ^ v7307)
  t172 = (v7336 * v7296)
  t173 = (v7343 ^ v7191)
  t174 = (v7354 ^ v7347)
  t175 = (v7356 | v7289)
  t176 = concat(0x0, ((v7405 == 1) ? 0x1 : 0x0))
  t177 = (v7104 ^ v7409)
  t178 = (v7411 * v7409)
  t179 = (v7422 >> 0x3c)
  t180 = (v7431 >> 0x20)
  t181 = (v7433 >> (zext<64>(extract<7:0>(v7424)) & 0x3f))
  t182 = zext<?>(v7447)
  t183 = (v7440 ^ v7418)
  t184 = (v7455 * v7409)
  t185 = (v7462 ^ v7191)
  t186 = (v7466 - v6767)
  t187 = (v7473 - v6785)
  t188 = (v7481 - v6840)
  t189 = (v7489 - v7067)
  t190 = (v7497 - v7389)
  t191 = (v7513 + v7505)
  t192 = (v6802 + v2984)
  t193 = (v7523 + v7071)
  t194 = (v7531 + v7389)
  t195 = (v7547 + v7539)
  t196 = (v7515 * v7448)
  t197 = (v7549 + v7557)
  t198 = (v7597 & 0xffffffffffff0000)
  t199 = (v7608 | v7601)
  t200 = (v7649 >> 0x32)
  t201 = (v7599 - v7651)
  t202 = (v7675 | v6827)
  t203 = (v7691 | v7693)
  t204 = (v7695 * v7658)
  t205 = (v7610 - v7651)
  t206 = (v7702 + v7651)
  t207 = (v7706 - v7702)
  t208 = (v7658 - v7702)
  t209 = (v7714 + v7734)
  t210 = (v7724 - v7734)
  t211 = (v7746 * v7448)
  t212 = (v7765 + v7738)
  t213 = (v7777 - v7779)
  t214 = (v7732 | v7448)
  t215 = (v7684 | v7789)
  t216 = (v7796 | v7693)
  t217 = (v7781 * v7803)
  t218 = (v7810 + v7779)
  t219 = (v7833 - v7835)
  t220 = (v7789 | v7677)
  t221 = (v7874 | v7693)
  t222 = (v7883 | v7896)
  t223 = (v7837 * v7898)
  t224 = (v7905 + v7835)
  t225 = (v7919 - v7926)
  t226 = (v7936 + v7928)
  t227 = (v7950 - v7926)
  t228 = (v7952 - v7946)
  t229 = (v7960 * v7876)
  t230 = (v7968 + v7946)
  t231 = (v7972 + v7926)
  t232 = (v8008 * v7898)
  t233 = (v8012 + v3723)
  t234 = (v8035 >> 0x26)
  t235 = zext<?>(v8046)
  t236 = zext<?>(v8049)
  t237 = zext<?>(v8057)
  t238 = zext<?>(v8066)
  t239 = (v8075 - v7647)
  t240 = (v8079 * v7898)
  t241 = (v8087 + v7647)
  t242 = (v8067 << 0x26)
  t243 = (v8077 & v8117)
  t244 = (v8119 | v8110)
  t245 = (v8133 - v8126)
  t246 = (v8135 * v7803)
  t247 = (v8143 + v8126)
  t248 = zext<?>(v8175)
  t249 = (v8168 - v8176)
  t250 = (v8188 + v8180)
  t251 = (v8198 + v8176)
  t252 = -(v8202)
  t253 = (v7677 | v7693)
  t254 = (v8220 * v8212)
  t255 = (v8202 + v8227)
  t256 = (v8212 - v8227)
  t257 = (v8247 - v8231)
  t258 = (v8231 + v8257)
  t259 = (v8239 - v8257)
  t260 = (v8269 * v7448)
  t261 = (v8277 + v8261)
  t262 = (v8300 - v8302)
  t263 = (v8304 * v7898)
  t264 = (v8312 + v8302)
  t265 = (v8335 - v8337)
  t266 = (v8339 * v7898)
  t267 = (v8347 + v8337)
  t268 = (v8718 - v8820)
  t269 = (v8822 + v8813)
  t270 = (v8840 + v8820)
  t271 = (v8852 * v8854)
  t272 = (v8856 - v8844)
  t273 = (v8854 - v8844)
  t274 = (v8874 - v8870)
  t275 = (v8882 * v7845)
  t276 = (v8870 + v8844)
  t277 = (v8894 + v8890)
  t278 = (v8925 - v8932)
  t279 = (v8942 + v8934)
  t280 = (v8958 - v8932)
  t281 = (v8960 - v8952)
  t282 = (v8968 * v7876)
  t283 = (v8976 + v8952)
  t284 = (v8980 + v8932)
  t285 = (v9007 - v9009)
  t286 = (v9011 * v7803)
  t287 = (v9019 + v9009)
  t288 = (v9042 - v9009)
  t289 = (v9058 - v9009)
  t290 = (v9009 + v9052)
  t291 = (v9065 - v9052)
  t292 = (v9089 + v9081)
  t293 = (v9091 * v9099)
  t294 = (v9101 + v9073)
  t295 = (v9179 + v7013)
  t296 = (v9201 - v9197)
  t297 = (v9217 + v9209)
  t298 = (v9219 * v6984)
  t299 = (v9249 + v9227)
  t300 = (v9163 + v6216)
  t301 = (v9333 * v9099)
  t302 = (v9323 - v9341)
  t303 = (v9353 + v9345)
  t304 = (v9345 - v9363)
  t305 = (v9377 + v9375)
  t306 = (v9379 * v7448)
  t307 = (v9399 + v9341)
  t308 = (v9407 + v9363)
  t309 = (v9415 + v9387)
  t310 = (v9431 + v9423)
  t311 = (v9433 + v7561)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2997)
  t397 = extract<55:48>(v2997)
  t398 = extract<47:40>(v2997)
  t399 = extract<39:32>(v2997)
  t400 = extract<31:24>(v2997)
  t401 = extract<23:16>(v2997)
  t402 = extract<15:8>(v2997)
  t403 = extract<63:56>(v3010)
  t404 = extract<55:48>(v3010)
  t405 = extract<47:40>(v3010)
  t406 = extract<39:32>(v3010)
  t407 = extract<31:24>(v3010)
  t408 = extract<23:16>(v3010)
  t409 = extract<15:8>(v3010)
  t410 = extract<63:56>(v3023)
  t411 = extract<55:48>(v3023)
  t412 = extract<47:40>(v3023)
  t413 = extract<39:32>(v3023)
  t414 = extract<31:24>(v3023)
  t415 = extract<23:16>(v3023)
  t416 = extract<15:8>(v3023)
  t417 = extract<63:56>(v3036)
  t418 = extract<55:48>(v3036)
  t419 = extract<47:40>(v3036)
  t420 = extract<39:32>(v3036)
  t421 = extract<31:24>(v3036)
  t422 = extract<23:16>(v3036)
  t423 = extract<15:8>(v3036)
  t424 = extract<63:56>(v3064)
  t425 = extract<55:48>(v3064)
  t426 = extract<47:40>(v3064)
  t427 = extract<39:32>(v3064)
  t428 = extract<31:24>(v3064)
  t429 = extract<23:16>(v3064)
  t430 = extract<15:8>(v3064)
  t431 = extract<63:56>(v3090)
  t432 = extract<55:48>(v3090)
  t433 = extract<47:40>(v3090)
  t434 = extract<39:32>(v3090)
  t435 = extract<31:24>(v3090)
  t436 = extract<23:16>(v3090)
  t437 = extract<15:8>(v3090)
  t438 = extract<63:56>(v3103)
  t439 = extract<55:48>(v3103)
  t440 = extract<47:40>(v3103)
  t441 = extract<39:32>(v3103)
  t442 = extract<31:24>(v3103)
  t443 = extract<23:16>(v3103)
  t444 = extract<15:8>(v3103)
  t445 = extract<63:56>(v3116)
  t446 = extract<55:48>(v3116)
  t447 = extract<47:40>(v3116)
  t448 = extract<39:32>(v3116)
  t449 = extract<31:24>(v3116)
  t450 = extract<23:16>(v3116)
  t451 = extract<15:8>(v3116)
  t452 = extract<63:56>(v3129)
  t453 = extract<55:48>(v3129)
  t454 = extract<47:40>(v3129)
  t455 = extract<39:32>(v3129)
  t456 = extract<31:24>(v3129)
  t457 = extract<23:16>(v3129)
  t458 = extract<15:8>(v3129)
  t459 = extract<63:56>(v3144)
  t460 = extract<55:48>(v3144)
  t461 = extract<47:40>(v3144)
  t462 = extract<39:32>(v3144)
  t463 = extract<31:24>(v3144)
  t464 = extract<23:16>(v3144)
  t465 = extract<15:8>(v3144)
  t466 = extract<63:56>(v3142)
  t467 = extract<55:48>(v3142)
  t468 = extract<47:40>(v3142)
  t469 = extract<39:32>(v3142)
  t470 = extract<31:24>(v3142)
  t471 = extract<23:16>(v3142)
  t472 = extract<15:8>(v3142)
  t473 = extract<63:56>(v3492)
  t474 = extract<55:48>(v3492)
  t475 = extract<47:40>(v3492)
  t476 = extract<39:32>(v3492)
  t477 = extract<31:24>(v3492)
  t478 = extract<23:16>(v3492)
  t479 = extract<15:8>(v3492)
  t480 = extract<63:56>(v4398)
  t481 = extract<55:48>(v4398)
  t482 = extract<47:40>(v4398)
  t483 = extract<39:32>(v4398)
  t484 = extract<31:24>(v4398)
  t485 = extract<23:16>(v4398)
  t486 = extract<15:8>(v4398)
  t487 = extract<63:56>(v4415)
  t488 = extract<55:48>(v4415)
  t489 = extract<47:40>(v4415)
  t490 = extract<39:32>(v4415)
  t491 = extract<31:24>(v4415)
  t492 = extract<23:16>(v4415)
  t493 = extract<15:8>(v4415)
  t494 = extract<63:56>(v4432)
  t495 = extract<55:48>(v4432)
  t496 = extract<47:40>(v4432)
  t497 = extract<39:32>(v4432)
  t498 = extract<31:24>(v4432)
  t499 = extract<23:16>(v4432)
  t500 = extract<15:8>(v4432)
  t501 = extract<63:56>(v4447)
  t502 = extract<55:48>(v4447)
  t503 = extract<47:40>(v4447)
  t504 = extract<39:32>(v4447)
  t505 = extract<31:24>(v4447)
  t506 = extract<23:16>(v4447)
  t507 = extract<15:8>(v4447)
  t508 = extract<63:56>(v4462)
  t509 = extract<55:48>(v4462)
  t510 = extract<47:40>(v4462)
  t511 = extract<39:32>(v4462)
  t512 = extract<31:24>(v4462)
  t513 = extract<23:16>(v4462)
  t514 = extract<15:8>(v4462)
  t515 = extract<31:0>(v5101)
  t516 = (v5153 & 0x7ffffff)
  t517 = (v5103 & 0x7ffffff)
  t518 = extract<31:0>(v5182)
  t519 = (v5189 & 0x7ffffff)
  t520 = extract<31:24>(v5194)
  t521 = extract<23:16>(v5194)
  t522 = extract<15:8>(v5194)
  t523 = extract<63:56>(v5265)
  t524 = extract<55:48>(v5265)
  t525 = extract<47:40>(v5265)
  t526 = extract<39:32>(v5265)
  t527 = extract<31:24>(v5265)
  t528 = extract<23:16>(v5265)
  t529 = extract<15:8>(v5265)
  t530 = (v5228 & 0x7ffffff)
  t531 = extract<31:0>(v5560)
  t532 = extract<63:56>(v5774)
  t533 = extract<55:48>(v5774)
  t534 = extract<47:40>(v5774)
  t535 = extract<39:32>(v5774)
  t536 = extract<31:24>(v5774)
  t537 = extract<23:16>(v5774)
  t538 = extract<15:8>(v5774)
  t539 = extract<63:56>(v5836)
  t540 = extract<55:48>(v5836)
  t541 = extract<47:40>(v5836)
  t542 = extract<39:32>(v5836)
  t543 = extract<31:24>(v5836)
  t544 = extract<23:16>(v5836)
  t545 = extract<15:8>(v5836)
  t546 = (v6183 - v6190)
  t547 = (extract<31:0>(v6202) & extract<31:0>(v6130))
  t548 = extract<63:56>(v6216)
  t549 = extract<55:48>(v6216)
  t550 = extract<47:40>(v6216)
  t551 = extract<39:32>(v6216)
  t552 = extract<31:24>(v6216)
  t553 = extract<23:16>(v6216)
  t554 = extract<15:8>(v6216)
  t555 = extract<63:56>(v6785)
  t556 = extract<55:48>(v6785)
  t557 = extract<47:40>(v6785)
  t558 = extract<39:32>(v6785)
  t559 = extract<31:24>(v6785)
  t560 = extract<23:16>(v6785)
  t561 = extract<15:8>(v6785)
  t562 = (v6913 - v6920)
  t563 = (((v6849 == 1) ? 0x1 : 0x0) & 0x1)
  t564 = zext<?>(v6979)
  t565 = (extract<31:0>(v6937) & v6980)
  t566 = extract<63:56>(v6984)
  t567 = extract<55:48>(v6984)
  t568 = extract<47:40>(v6984)
  t569 = extract<39:32>(v6984)
  t570 = extract<31:24>(v6983)
  t571 = extract<23:16>(v6983)
  t572 = extract<15:8>(v6983)
  t573 = extract<63:56>(v7013)
  t574 = extract<55:48>(v7013)
  t575 = extract<47:40>(v7013)
  t576 = extract<39:32>(v7013)
  t577 = extract<31:24>(v7013)
  t578 = extract<23:16>(v7013)
  t579 = extract<15:8>(v7013)
  t580 = extract<63:56>(v7071)
  t581 = extract<55:48>(v7071)
  t582 = extract<47:40>(v7071)
  t583 = extract<39:32>(v7071)
  t584 = extract<31:24>(v7071)
  t585 = extract<23:16>(v7071)
  t586 = extract<15:8>(v7071)
  t587 = (extract<31:0>(v7407) & 0x1)
  t588 = extract<63:56>(v7561)
  t589 = extract<55:48>(v7561)
  t590 = extract<47:40>(v7561)
  t591 = extract<39:32>(v7561)
  t592 = extract<31:24>(v7561)
  t593 = extract<23:16>(v7561)
  t594 = extract<15:8>(v7561)
  t595 = extract<63:56>(v7448)
  t596 = extract<55:48>(v7448)
  t597 = extract<47:40>(v7448)
  t598 = extract<39:32>(v7448)
  t599 = extract<31:24>(v7447)
  t600 = extract<23:16>(v7447)
  t601 = extract<15:8>(v7447)
  t602 = extract<63:56>(v7814)
  t603 = extract<55:48>(v7814)
  t604 = extract<47:40>(v7814)
  t605 = extract<39:32>(v7814)
  t606 = extract<31:24>(v7814)
  t607 = extract<23:16>(v7814)
  t608 = extract<15:8>(v7814)
  t609 = extract<63:56>(v7845)
  t610 = extract<55:48>(v7845)
  t611 = extract<47:40>(v7845)
  t612 = extract<39:32>(v7845)
  t613 = extract<31:24>(v7845)
  t614 = extract<23:16>(v7845)
  t615 = extract<15:8>(v7845)
  t616 = extract<63:56>(v7677)
  t617 = extract<55:48>(v7677)
  t618 = extract<47:40>(v7677)
  t619 = extract<39:32>(v7677)
  t620 = extract<31:24>(v7677)
  t621 = extract<23:16>(v7677)
  t622 = extract<15:8>(v7677)
  t623 = extract<63:56>(v7876)
  t624 = extract<55:48>(v7876)
  t625 = extract<47:40>(v7876)
  t626 = extract<39:32>(v7876)
  t627 = extract<31:24>(v7876)
  t628 = extract<23:16>(v7876)
  t629 = extract<15:8>(v7876)
  t630 = extract<63:56>(v7980)
  t631 = extract<55:48>(v7980)
  t632 = extract<47:40>(v7980)
  t633 = extract<39:32>(v7980)
  t634 = extract<31:24>(v7980)
  t635 = extract<23:16>(v7980)
  t636 = extract<15:8>(v7980)
  t637 = extract<63:56>(v8016)
  t638 = extract<55:48>(v8016)
  t639 = extract<47:40>(v8016)
  t640 = extract<39:32>(v8016)
  t641 = extract<31:24>(v8016)
  t642 = extract<23:16>(v8016)
  t643 = extract<15:8>(v8016)
  t644 = extract<31:0>(v8037)
  t645 = (v8046 | 0x3ff)
  t646 = (extract<31:0>(v8037) - v8049)
  t647 = (v8057 + 0x3ff)
  t648 = extract<63:56>(v8091)
  t649 = extract<55:48>(v8091)
  t650 = extract<47:40>(v8091)
  t651 = extract<39:32>(v8091)
  t652 = extract<31:24>(v8091)
  t653 = extract<23:16>(v8091)
  t654 = extract<15:8>(v8091)
  t655 = extract<63:56>(v8147)
  t656 = extract<55:48>(v8147)
  t657 = extract<47:40>(v8147)
  t658 = extract<39:32>(v8147)
  t659 = extract<31:24>(v8147)
  t660 = extract<23:16>(v8147)
  t661 = extract<15:8>(v8147)
  t662 = (extract<31:0>(v3129) * 0x415f087f)
  t663 = extract<63:56>(v8281)
  t664 = extract<55:48>(v8281)
  t665 = extract<47:40>(v8281)
  t666 = extract<39:32>(v8281)
  t667 = extract<31:24>(v8281)
  t668 = extract<23:16>(v8281)
  t669 = extract<15:8>(v8281)
  t670 = extract<63:56>(v8316)
  t671 = extract<55:48>(v8316)
  t672 = extract<47:40>(v8316)
  t673 = extract<39:32>(v8316)
  t674 = extract<31:24>(v8316)
  t675 = extract<23:16>(v8316)
  t676 = extract<15:8>(v8316)
  t677 = extract<63:56>(v8351)
  t678 = extract<55:48>(v8351)
  t679 = extract<47:40>(v8351)
  t680 = extract<39:32>(v8351)
  t681 = extract<31:24>(v8351)
  t682 = extract<23:16>(v8351)
  t683 = extract<15:8>(v8351)
  t684 = extract<63:56>(v8529)
  t685 = extract<55:48>(v8529)
  t686 = extract<47:40>(v8529)
  t687 = extract<39:32>(v8529)
  t688 = extract<31:24>(v8529)
  t689 = extract<23:16>(v8529)
  t690 = extract<15:8>(v8529)
  t691 = extract<63:56>(v7769)
  t692 = extract<55:48>(v7769)
  t693 = extract<47:40>(v7769)
  t694 = extract<39:32>(v7769)
  t695 = extract<31:24>(v7769)
  t696 = extract<23:16>(v7769)
  t697 = extract<15:8>(v7769)
  t698 = extract<63:56>(v8553)
  t699 = extract<55:48>(v8553)
  t700 = extract<47:40>(v8553)
  t701 = extract<39:32>(v8553)
  t702 = extract<31:24>(v8553)
  t703 = extract<23:16>(v8553)
  t704 = extract<15:8>(v8553)
  t705 = extract<63:56>(v7909)
  t706 = extract<55:48>(v7909)
  t707 = extract<47:40>(v7909)
  t708 = extract<39:32>(v7909)
  t709 = extract<31:24>(v7909)
  t710 = extract<23:16>(v7909)
  t711 = extract<15:8>(v7909)
  t712 = extract<63:56>(v8577)
  t713 = extract<55:48>(v8577)
  t714 = extract<47:40>(v8577)
  t715 = extract<39:32>(v8577)
  t716 = extract<31:24>(v8577)
  t717 = extract<23:16>(v8577)
  t718 = extract<15:8>(v8577)
  t719 = extract<63:56>(v8590)
  t720 = extract<55:48>(v8590)
  t721 = extract<47:40>(v8590)
  t722 = extract<39:32>(v8590)
  t723 = extract<31:24>(v8590)
  t724 = extract<23:16>(v8590)
  t725 = extract<15:8>(v8590)
  t726 = extract<63:56>(v8603)
  t727 = extract<55:48>(v8603)
  t728 = extract<47:40>(v8603)
  t729 = extract<39:32>(v8603)
  t730 = extract<31:24>(v8603)
  t731 = extract<23:16>(v8603)
  t732 = extract<15:8>(v8603)
  t733 = extract<63:56>(v8616)
  t734 = extract<55:48>(v8616)
  t735 = extract<47:40>(v8616)
  t736 = extract<39:32>(v8616)
  t737 = extract<31:24>(v8616)
  t738 = extract<23:16>(v8616)
  t739 = extract<15:8>(v8616)
  t740 = extract<63:56>(v8629)
  t741 = extract<55:48>(v8629)
  t742 = extract<47:40>(v8629)
  t743 = extract<39:32>(v8629)
  t744 = extract<31:24>(v8629)
  t745 = extract<23:16>(v8629)
  t746 = extract<15:8>(v8629)
  t747 = extract<63:56>(v8642)
  t748 = extract<55:48>(v8642)
  t749 = extract<47:40>(v8642)
  t750 = extract<39:32>(v8642)
  t751 = extract<31:24>(v8642)
  t752 = extract<23:16>(v8642)
  t753 = extract<15:8>(v8642)
  t754 = extract<63:56>(v8663)
  t755 = extract<55:48>(v8663)
  t756 = extract<47:40>(v8663)
  t757 = extract<39:32>(v8663)
  t758 = extract<31:24>(v8663)
  t759 = extract<23:16>(v8663)
  t760 = extract<15:8>(v8663)
  t761 = extract<63:56>(v8902)
  t762 = extract<55:48>(v8902)
  t763 = extract<47:40>(v8902)
  t764 = extract<39:32>(v8902)
  t765 = extract<31:24>(v8902)
  t766 = extract<23:16>(v8902)
  t767 = extract<15:8>(v8902)
  t768 = extract<63:56>(v8988)
  t769 = extract<55:48>(v8988)
  t770 = extract<47:40>(v8988)
  t771 = extract<39:32>(v8988)
  t772 = extract<31:24>(v8988)
  t773 = extract<23:16>(v8988)
  t774 = extract<15:8>(v8988)
  t775 = extract<63:56>(v9023)
  t776 = extract<55:48>(v9023)
  t777 = extract<47:40>(v9023)
  t778 = extract<39:32>(v9023)
  t779 = extract<31:24>(v9023)
  t780 = extract<23:16>(v9023)
  t781 = extract<15:8>(v9023)
  t782 = extract<63:56>(v9105)
  t783 = extract<55:48>(v9105)
  t784 = extract<47:40>(v9105)
  t785 = extract<39:32>(v9105)
  t786 = extract<31:24>(v9105)
  t787 = extract<23:16>(v9105)
  t788 = extract<15:8>(v9105)
  t789 = extract<63:56>(v9257)
  t790 = extract<55:48>(v9257)
  t791 = extract<47:40>(v9257)
  t792 = extract<39:32>(v9257)
  t793 = extract<31:24>(v9257)
  t794 = extract<23:16>(v9257)
  t795 = extract<15:8>(v9257)
  t796 = extract<63:56>(v9276)
  t797 = extract<55:48>(v9276)
  t798 = extract<47:40>(v9276)
  t799 = extract<39:32>(v9276)
  t800 = extract<31:24>(v9276)
  t801 = extract<23:16>(v9276)
  t802 = extract<15:8>(v9276)
  t803 = extract<7:0>(v9509)
  t804 = (0x2 * extract<7:0>(v9509))
  t805 = (0x3 * extract<7:0>(v9509))
  t806 = (0x4 * extract<7:0>(v9509))
  t807 = (0x5 * extract<7:0>(v9509))
  t808 = (0x6 * extract<7:0>(v9509))
  t809 = (0x7 * extract<7:0>(v9509))
  t810 = (0x8 * extract<7:0>(v9509))
  t811 = (0x9 * extract<7:0>(v9509))
  t812 = (0xa * extract<7:0>(v9509))
  t813 = (0xb * extract<7:0>(v9509))
  t814 = (0xc * extract<7:0>(v9509))
  t815 = (0xd * extract<7:0>(v9509))
  t816 = (0xe * extract<7:0>(v9509))
  t817 = (0xf * extract<7:0>(v9509))
  t818 = (0x10 * extract<7:0>(v9509))
  t819 = (0x11 * extract<7:0>(v9509))
  t820 = (0x12 * extract<7:0>(v9509))
  t821 = (0x13 * extract<7:0>(v9509))
  t822 = (0x14 * extract<7:0>(v9509))
  t823 = (0x15 * extract<7:0>(v9509))
  t824 = (0x16 * extract<7:0>(v9509))
  t825 = (0x17 * extract<7:0>(v9509))
  t826 = (0x18 * extract<7:0>(v9509))
  t827 = (0x19 * extract<7:0>(v9509))
  t828 = (0x1a * extract<7:0>(v9509))
  t829 = (0x1b * extract<7:0>(v9509))
  t830 = (0x1c * extract<7:0>(v9509))
  t831 = (0x1d * extract<7:0>(v9509))
  t832 = (0x1e * extract<7:0>(v9509))
  t833 = (0x1f * extract<7:0>(v9509))
  t834 = (0x20 * extract<7:0>(v9509))
  t835 = (0x21 * extract<7:0>(v9509))
  t836 = (0x22 * extract<7:0>(v9509))
  t837 = (0x23 * extract<7:0>(v9509))
  t838 = (0x24 * extract<7:0>(v9509))
  t839 = (0x25 * extract<7:0>(v9509))
  t840 = (0x26 * extract<7:0>(v9509))
  t841 = (0x27 * extract<7:0>(v9509))
  t842 = (0x28 * extract<7:0>(v9509))
  t843 = (0x29 * extract<7:0>(v9509))
  t844 = (0x2a * extract<7:0>(v9509))
  t845 = (0x2b * extract<7:0>(v9509))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14163d0e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407a4b9a: mov rbp, rsp
    rbp = v2770;

    // 0x1407a4ba9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1407a4bbb: mov r11, rbx
    r11 = v2792;

    // 0x1407a4bc5: mov rsi, rbx
    rsi = v2792;

    // 0x1407a4bd5: mov rdi, rsi
    rdi = v2811;

    // 0x1407a4c3a: mov rdx, r14
    rdx = v2955;

    // 0x1407a4c40: imul rdx, rsi
    rdx = v2959;

    // 0x1407a4c44: mov rax, rsi
    rax = v2953;

    // 0x1407a4c4b: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1407a4c56: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1407a4c62: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1407a4c6e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1407a4c77: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1407a4c83: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1407a4c8b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1407a4c97: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1407a4ca6: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1407a4cb2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1407a4cbe: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1407a4ccd: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1407a4cdc: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1407a4ceb: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1407a4cf3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1407a4d13: mov rdx, r14
    rdx = v2955;

    // 0x1407a4d2d: imul rsi, rax
    rsi = v3204;

    // 0x1407a4d45: mov r13, r10
    r13 = v3142;

    // 0x1407a4d71: mov r10, rdx
    r10 = v3280;

    // 0x1407a4db9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2906;

    // 0x1407a4dbd: imul rdx, rdi
    rdx = v3365;

    // 0x1407a4ddc: imul rsi, r15
    rsi = v3411;

    // 0x1407a4df0: mov rax, r13
    rax = v3245;

    // 0x1407a4df3: sub rax, rdx
    rax = t1;

    // 0x1407a4e00: add rsi, rax
    rsi = t2;

    // 0x1407a4e10: mov r15, rdi
    r15 = v3373;

    // 0x1407a4e13: imul rsi, rdi
    rsi = v3468;

    // 0x1407a4e17: add rax, rsi
    rax = t3;

    // 0x1407a4e27: mov rdx, r11
    rdx = v3390;

    // 0x1407a4e3a: imul rsi, r15
    rsi = v3521;

    // 0x1407a4e55: mov rdx, r11
    rdx = v3390;

    // 0x1407a4e68: imul rsi, r15
    rsi = v3581;

    // 0x1407a4e86: mov rdx, r11
    rdx = v3390;

    // 0x1407a4e99: imul rsi, r15
    rsi = v3641;

    // 0x1407a4eb7: mov rdx, r11
    rdx = v3390;

    // 0x1407a4eca: imul rsi, r15
    rsi = v3701;

    // 0x1407a4ece: mov r13, r15
    r13 = v3486;

    // 0x1407a4ed4: mov r15, r10
    r15 = v3284;

    // 0x1407a4ee7: mov rdx, r11
    rdx = v3390;

    // 0x1407a4efa: imul rsi, r13
    rsi = v3754;

    // 0x1407a4f15: mov rdx, r11
    rdx = v3390;

    // 0x1407a4f28: imul rsi, r13
    rsi = v3814;

    // 0x1407a4f55: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2811;

    // 0x1407a4f7f: mov rsi, qword ptr [rbp - 8]
    rsi = v2953;

    // 0x1407a4f83: imul r14, rsi
    r14 = v3933;

    // 0x1407a4fe1: mov r15, r13
    r15 = v4056;

    // 0x1407a4fe4: xor r15, r14
    r15 = v4058;

    // 0x1407a4feb: mov rcx, r15
    rcx = v4069;

    // 0x1407a4ff2: mov rdx, r15
    rdx = v4069;

    // 0x1407a5006: mov r11, r13
    r11 = v4056;

    // 0x1407a5009: xor r11, rdi
    r11 = v4098;

    // 0x1407a5010: mov rcx, r11
    rcx = v4109;

    // 0x1407a5017: mov rax, r11
    rax = v4109;

    // 0x1407a5049: mov rdi, r13
    rdi = v4056;

    // 0x1407a504c: xor rdi, rdx
    rdi = v4176;

    // 0x1407a5053: mov rcx, rdi
    rcx = v4187;

    // 0x1407a505a: mov r14, rdi
    r14 = v4187;

    // 0x1407a5086: imul rdx, rsi
    rdx = v4245;

    // 0x1407a50b3: mov r14, qword ptr [rbp - 0x18]
    r14 = v3077;

    // 0x1407a50c0: or rcx, r11
    rcx = v4169;

    // 0x1407a50d0: xor r13, rdi
    r13 = v4328;

    // 0x1407a50d7: mov rcx, r13
    rcx = v4337;

    // 0x1407a50de: mov r11, r13
    r11 = v4337;

    // 0x1407a5109: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3541;

    // 0x1407a510d: mov rax, qword ptr [rax + rcx]
    rax = v3492;

    // 0x1407a5122: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3601;

    // 0x1407a5129: mov rax, qword ptr [rax + rcx]
    rax = v3492;

    // 0x1407a513e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3661;

    // 0x1407a5145: mov rax, qword ptr [rax + rcx]
    rax = v3492;

    // 0x1407a515a: mov rax, qword ptr [rax + r12]
    rax = v3492;

    // 0x1407a516f: mov rax, qword ptr [rax + r10]
    rax = v3492;

    // 0x1407a5187: mov rcx, rax
    rcx = v4486;

    // 0x1407a518a: mov r15, qword ptr [rbp - 0x40]
    r15 = v3288;

    // 0x1407a51a5: imul rbx, rcx
    rbx = v4048;

    // 0x1407a51a9: mov r10, rcx
    r10 = v4493;

    // 0x1407a51af: mov r8, qword ptr [rbp - 0x10]
    r8 = v2906;

    // 0x1407a51b3: imul rax, r8
    rax = v4537;

    // 0x1407a51b7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3390;

    // 0x1407a51bb: mov rcx, rbx
    rcx = v4551;

    // 0x1407a51d1: mov r11, qword ptr [rbp - 0x70]
    r11 = v3723;

    // 0x1407a51db: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2887;

    // 0x1407a51df: imul rdx, rdi
    rdx = v4573;

    // 0x1407a51f7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4019;

    // 0x1407a522f: imul rcx, r10
    rcx = v4645;

    // 0x1407a5236: imul rdx, r8
    rdx = v4703;

    // 0x1407a523a: mov rax, rbx
    rax = v4551;

    // 0x1407a5243: mov rcx, rax
    rcx = v4725;

    // 0x1407a5259: imul rax, rdi
    rax = v4737;

    // 0x1407a5293: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3049;

    // 0x1407a529d: imul r8, r10
    r8 = v4834;

    // 0x1407a52a4: imul rax, qword ptr [rbp - 8]
    rax = v4846;

    // 0x1407a52e9: imul rdx, rdi
    rdx = v4923;

    // 0x1407a52f9: mov rdx, r14
    rdx = v4301;

    // 0x1407a52fc: mov rdi, r14
    rdi = v4301;

    // 0x1407a5302: mov r11, qword ptr [rbp - 0x60]
    r11 = v3090;

    // 0x1407a5306: mov r14, r11
    r14 = v4983;

    // 0x1407a5309: and r14, rax
    r14 = t4;

    // 0x1407a5313: shr r11, 0x1a
    r11 = t5;

    // 0x1407a5317: and r11, rax
    r11 = t6;

    // 0x1407a531a: mov rax, r14
    rax = v4987;

    // 0x1407a5328: mov r12, r14
    r12 = v4987;

    // 0x1407a532f: mov r10, r12
    r10 = v5041;

    // 0x1407a5336: add r10, rax
    r10 = v5024;

    // 0x1407a5339: mov r9, r11
    r9 = v5015;

    // 0x1407a5340: mov r8, r9
    r8 = v5064;

    // 0x1407a5347: add r8, r10
    r8 = v5054;

    // 0x1407a535a: mov r13, qword ptr [rbp - 0x58]
    r13 = v3036;

    // 0x1407a535e: lea ebx, [r8 + r13]
    rbx = t7;

    // 0x1407a5368: mov ecx, ebx
    rcx = t7;

    // 0x1407a536a: sub ebx, r8d
    rbx = t7;

    // 0x1407a5388: mov eax, r13d
    rax = t8;

    // 0x1407a538b: and eax, r8d
    rax = t9;

    // 0x1407a538e: and ecx, r8d
    rcx = t10;

    // 0x1407a5391: and ebx, r8d
    rbx = t11;

    // 0x1407a5394: mov r8, r13
    r8 = v5101;

    // 0x1407a5397: shr r8, 0x1b
    r8 = t12;

    // 0x1407a539b: mov r13d, r8d
    r13 = t13;

    // 0x1407a53a4: and r13d, r15d
    r13 = t14;

    // 0x1407a53be: add r8d, eax
    r8 = t15;

    // 0x1407a53d8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3834;

    // 0x1407a53df: mov rax, qword ptr [rax + rcx]
    rax = v3492;

    // 0x1407a53ee: mov rax, qword ptr [rbp - 0x60]
    rax = v3090;

    // 0x1407a53f2: shr rax, 0x34
    rax = t16;

    // 0x1407a53f9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3077;

    // 0x1407a5405: mov rdx, rsi
    rdx = v5094;

    // 0x1407a5421: mov r14, qword ptr [rbp - 0x88]
    r14 = v3116;

    // 0x1407a5428: mov r15, qword ptr [rbp - 0x68]
    r15 = v3915;

    // 0x1407a542c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3943;

    // 0x1407a545b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3036;

    // 0x1407a545f: mov rax, r9
    rax = v5445;

    // 0x1407a5462: shr rax, 0x1a
    rax = t17;

    // 0x1407a5472: mov eax, r8d
    rax = t15;

    // 0x1407a5475: sub eax, esi
    rax = t15;

    // 0x1407a5477: add eax, edx
    rax = t15;

    // 0x1407a5479: mov r10d, eax
    r10 = t15;

    // 0x1407a547c: shl rax, 0x1b
    rax = t18;

    // 0x1407a5480: or rbx, rax
    rbx = t19;

    // 0x1407a5483: mov rcx, r9
    rcx = v5445;

    // 0x1407a5486: shr rcx, 0x35
    rcx = t20;

    // 0x1407a5495: and r10d, edi
    r10 = t21;

    // 0x1407a5498: add r8d, edx
    r8 = t15;

    // 0x1407a549b: and r8d, edi
    r8 = t22;

    // 0x1407a549e: mov rdi, r9
    rdi = v5445;

    // 0x1407a54a1: shr rdi, 0x36
    rdi = t23;

    // 0x1407a54b6: mov r11, qword ptr [rbp - 0x50]
    r11 = v3990;

    // 0x1407a54ba: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4253;

    // 0x1407a54f8: mov r9, qword ptr [rbp - 0x40]
    r9 = v4605;

    // 0x1407a54fc: mov r8, qword ptr [r8 + r9]
    r8 = t24;

    // 0x1407a550e: mov r9, qword ptr [rbp - 0x38]
    r9 = v4765;

    // 0x1407a5512: mov r8, qword ptr [r8 + r9]
    r8 = t24;

    // 0x1407a5536: add eax, edi
    rax = t25;

    // 0x1407a5538: add eax, r11d
    rax = t25;

    // 0x1407a553b: sub eax, r8d
    rax = t25;

    // 0x1407a5548: and rcx, rbx
    rcx = t26;

    // 0x1407a554b: shl rax, 0x36
    rax = t27;

    // 0x1407a554f: or rcx, rax
    rcx = t28;

    // 0x1407a5559: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5133;

    // 0x1407a5561: mov rax, rcx
    rax = v5774;

    // 0x1407a5564: sub rax, rdx
    rax = t29;

    // 0x1407a5571: add rcx, rax
    rcx = t30;

    // 0x1407a5581: imul rcx, qword ptr [rbp - 8]
    rcx = v5814;

    // 0x1407a5586: add rax, rcx
    rax = t31;

    // 0x1407a5593: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4951;

    // 0x1407a55a5: mov r9, qword ptr [rbp - 0x100]
    r9 = v3142;

    // 0x1407a55ac: mov rsi, r9
    rsi = v5861;

    // 0x1407a55af: xor rsi, rdx
    rsi = t32;

    // 0x1407a55b2: imul rsi, rdx
    rsi = t33;

    // 0x1407a55b6: mov rcx, rsi
    rcx = v5872;

    // 0x1407a55b9: shr rcx, 0x3c
    rcx = t34;

    // 0x1407a55bd: mov rax, rsi
    rax = v5872;

    // 0x1407a55c0: shr rax, 0x20
    rax = t35;

    // 0x1407a55c4: shr rax, cl
    rax = t36;

    // 0x1407a55c7: xor rax, rsi
    rax = t37;

    // 0x1407a55d4: mov r8, r9
    r8 = v5861;

    // 0x1407a55d7: xor r8, rdi
    r8 = t38;

    // 0x1407a55da: imul r8, rdi
    r8 = t39;

    // 0x1407a55de: mov rcx, r8
    rcx = v5919;

    // 0x1407a55e1: shr rcx, 0x3c
    rcx = t40;

    // 0x1407a55e5: mov rsi, r8
    rsi = v5919;

    // 0x1407a55e8: shr rsi, 0x20
    rsi = t41;

    // 0x1407a55ec: shr rsi, cl
    rsi = t42;

    // 0x1407a55ef: imul rax, rdx
    rax = t43;

    // 0x1407a55f3: xor rsi, r8
    rsi = t44;

    // 0x1407a55f6: imul rsi, rdi
    rsi = t45;

    // 0x1407a55fa: xor rsi, rax
    rsi = t46;

    // 0x1407a5607: mov r8, r9
    r8 = v5861;

    // 0x1407a560a: mov r10, r9
    r10 = v5861;

    // 0x1407a560d: xor r8, rdi
    r8 = t47;

    // 0x1407a5610: imul r8, rdi
    r8 = t48;

    // 0x1407a5614: mov rcx, r8
    rcx = v5983;

    // 0x1407a5617: shr rcx, 0x3c
    rcx = t49;

    // 0x1407a561b: mov r9, r8
    r9 = v5983;

    // 0x1407a561e: shr r9, 0x20
    r9 = t50;

    // 0x1407a5622: shr r9, cl
    r9 = t51;

    // 0x1407a562f: add rdx, rsi
    rdx = t52;

    // 0x1407a5632: xor r9, r8
    r9 = t53;

    // 0x1407a5635: imul r9, rdi
    r9 = t54;

    // 0x1407a5639: xor r9, rax
    r9 = t55;

    // 0x1407a5646: xor rdi, r9
    rdi = t56;

    // 0x1407a5653: mov r8, r10
    r8 = v5974;

    // 0x1407a5656: xor r8, rsi
    r8 = t57;

    // 0x1407a5659: imul r8, rsi
    r8 = t58;

    // 0x1407a565d: mov rcx, r8
    rcx = v6060;

    // 0x1407a5660: shr rcx, 0x3c
    rcx = t59;

    // 0x1407a5664: mov r9, r8
    r9 = v6060;

    // 0x1407a5667: shr r9, 0x20
    r9 = t60;

    // 0x1407a566b: shr r9, cl
    r9 = t61;

    // 0x1407a566e: xor r9, r8
    r9 = t62;

    // 0x1407a5671: imul r9, rsi
    r9 = t63;

    // 0x1407a5675: xor r9, rax
    r9 = t64;

    // 0x1407a5682: xor rcx, r9
    rcx = t65;

    // 0x1407a5687: or rcx, rdi
    rcx = t66;

    // 0x1407a568a: sete sil
    rsi = t67;

    // 0x1407a5698: mov r8, r10
    r8 = v5974;

    // 0x1407a569b: xor r8, rdi
    r8 = t68;

    // 0x1407a569e: imul r8, rdi
    r8 = t69;

    // 0x1407a56a2: mov rcx, r8
    rcx = v6143;

    // 0x1407a56a5: shr rcx, 0x3c
    rcx = t70;

    // 0x1407a56a9: mov r9, r8
    r9 = v6143;

    // 0x1407a56ac: shr r9, 0x20
    r9 = t71;

    // 0x1407a56b0: shr r9, cl
    r9 = t72;

    // 0x1407a56b3: xor r9, r8
    r9 = t73;

    // 0x1407a56b6: imul r9, rdi
    r9 = t74;

    // 0x1407a56ba: xor r9, rax
    r9 = t75;

    // 0x1407a56cf: sete al
    rax = t76;

    // 0x1407a56d2: and eax, esi
    rax = t77;

    // 0x1407a56d4: imul rax, rdx
    rax = t78;

    // 0x1407a56d8: mov r10, rax
    r10 = v6212;

    // 0x1407a56e5: mov rax, qword ptr [rbp - 0x18]
    rax = v3077;

    // 0x1407a56e9: mov rdi, rax
    rdi = v6220;

    // 0x1407a56ec: xor rdi, rdx
    rdi = v6218;

    // 0x1407a56f3: mov rcx, rdi
    rcx = v6231;

    // 0x1407a56fa: mov rsi, rdi
    rsi = v6231;

    // 0x1407a570e: mov r9, rax
    r9 = v6220;

    // 0x1407a5711: mov r11, rax
    r11 = v6220;

    // 0x1407a5714: xor r9, r8
    r9 = v6260;

    // 0x1407a571b: mov rcx, r9
    rcx = v6273;

    // 0x1407a5722: mov rax, r9
    rax = v6273;

    // 0x1407a5754: mov rdi, r11
    rdi = v6264;

    // 0x1407a5757: xor rdi, rsi
    rdi = v6340;

    // 0x1407a575e: mov rcx, rdi
    rcx = v6351;

    // 0x1407a5765: mov r8, rdi
    r8 = v6351;

    // 0x1407a5790: mov r8, r11
    r8 = v6264;

    // 0x1407a5793: xor r8, rdi
    r8 = v6407;

    // 0x1407a579a: mov rcx, r8
    rcx = v6418;

    // 0x1407a57a1: mov r9, r8
    r9 = v6418;

    // 0x1407a57c5: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2794;

    // 0x1407a57ce: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2906;

    // 0x1407a57e2: sub r11, r10
    r11 = t79;

    // 0x1407a57e5: mov r14, r10
    r14 = v6216;

    // 0x1407a57ef: add r11, 0x5ca1d
    r11 = t80;

    // 0x1407a57f6: imul r11, rax
    r11 = v6528;

    // 0x1407a580c: mov rax, qword ptr [rbp - 0x110]
    rax = v3144;

    // 0x1407a5813: mov r8, rax
    r8 = v6558;

    // 0x1407a5816: xor r8, rdi
    r8 = t81;

    // 0x1407a5819: imul r8, rdi
    r8 = t82;

    // 0x1407a581d: mov rcx, r8
    rcx = v6569;

    // 0x1407a5820: shr rcx, 0x3c
    rcx = t83;

    // 0x1407a5824: mov rsi, r8
    rsi = v6569;

    // 0x1407a5827: shr rsi, 0x20
    rsi = t84;

    // 0x1407a582b: shr rsi, cl
    rsi = t85;

    // 0x1407a5834: mov rdx, rcx
    rdx = v6600;

    // 0x1407a583b: xor rsi, r8
    rsi = t86;

    // 0x1407a583e: imul rsi, rdi
    rsi = t87;

    // 0x1407a584c: mov r9, rax
    r9 = v6558;

    // 0x1407a584f: mov r15, rax
    r15 = v6558;

    // 0x1407a5852: xor r9, r8
    r9 = t88;

    // 0x1407a5855: imul r9, r8
    r9 = t89;

    // 0x1407a5859: mov rcx, r9
    rcx = v6644;

    // 0x1407a585c: shr rcx, 0x3c
    rcx = t90;

    // 0x1407a5860: mov rdi, r9
    rdi = v6644;

    // 0x1407a5863: shr rdi, 0x20
    rdi = t91;

    // 0x1407a5867: shr rdi, cl
    rdi = t92;

    // 0x1407a586a: xor rdi, r9
    rdi = t93;

    // 0x1407a586d: imul rdi, r8
    rdi = t94;

    // 0x1407a5871: xor rdi, rsi
    rdi = t95;

    // 0x1407a587e: mov r9, rax
    r9 = v6558;

    // 0x1407a5881: xor r9, r8
    r9 = t96;

    // 0x1407a5884: imul r9, r8
    r9 = t97;

    // 0x1407a5888: mov rcx, r9
    rcx = v6702;

    // 0x1407a588b: shr rcx, 0x3c
    rcx = t98;

    // 0x1407a588f: mov r10, r9
    r10 = v6702;

    // 0x1407a5892: shr r10, 0x20
    r10 = t99;

    // 0x1407a5896: shr r10, cl
    r10 = t100;

    // 0x1407a58a3: xor rcx, rdi
    rcx = t101;

    // 0x1407a58a6: xor r10, r9
    r10 = t102;

    // 0x1407a58a9: imul r10, r8
    r10 = t103;

    // 0x1407a58ad: xor r10, rsi
    r10 = t104;

    // 0x1407a58ba: xor r8, r10
    r8 = t105;

    // 0x1407a58bd: add r11, r14
    r11 = t106;

    // 0x1407a58ca: sub r10, r11
    r10 = t107;

    // 0x1407a58cd: imul r10, rdx
    r10 = v6777;

    // 0x1407a58d4: mov rdi, rbx
    rdi = v6481;

    // 0x1407a58d7: mov rax, qword ptr [rbp - 0x48]
    rax = v2887;

    // 0x1407a58de: lea rbx, [r11 + r10]
    rbx = t108;

    // 0x1407a58e2: mov r12, r10
    r12 = v6785;

    // 0x1407a58f6: sub r14, rbx
    r14 = t109;

    // 0x1407a5901: imul r14, rdx
    r14 = v6819;

    // 0x1407a5905: or r8, rcx
    r8 = t110;

    // 0x1407a5908: sete r9b
    r9 = t111;

    // 0x1407a590c: and r9b, al
    r9 = t112;

    // 0x1407a5919: mov rdx, r15
    rdx = v6635;

    // 0x1407a591c: mov r10, r15
    r10 = v6635;

    // 0x1407a591f: xor r10, r8
    r10 = t113;

    // 0x1407a5922: imul r10, r8
    r10 = t114;

    // 0x1407a5926: mov rcx, r10
    rcx = v6873;

    // 0x1407a5929: shr rcx, 0x3c
    rcx = t115;

    // 0x1407a592d: mov r15, r10
    r15 = v6873;

    // 0x1407a5930: shr r15, 0x20
    r15 = t116;

    // 0x1407a5934: shr r15, cl
    r15 = t117;

    // 0x1407a5937: xor r15, r10
    r15 = t118;

    // 0x1407a593a: imul r15, r8
    r15 = t119;

    // 0x1407a593e: xor r15, rsi
    r15 = t120;

    // 0x1407a5950: sete al
    rax = t121;

    // 0x1407a595d: mov r15, rdx
    r15 = v6862;

    // 0x1407a5960: xor r15, r8
    r15 = t122;

    // 0x1407a5963: imul r15, r8
    r15 = t123;

    // 0x1407a5967: mov rcx, r15
    rcx = v6950;

    // 0x1407a596a: shr rcx, 0x3c
    rcx = t124;

    // 0x1407a596e: mov rdx, r15
    rdx = v6950;

    // 0x1407a5971: shr rdx, 0x20
    rdx = t125;

    // 0x1407a5975: shr rdx, cl
    rdx = t126;

    // 0x1407a5978: movzx ecx, r9b
    rcx = t127;

    // 0x1407a597c: and eax, ecx
    rax = t128;

    // 0x1407a5982: xor rdx, r15
    rdx = t129;

    // 0x1407a5985: imul rdx, r8
    rdx = t130;

    // 0x1407a5989: xor rdx, rsi
    rdx = t131;

    // 0x1407a5990: mov rcx, rdx
    rcx = v7013;

    // 0x1407a5993: sub rcx, r11
    rcx = t132;

    // 0x1407a5996: sub rcx, r12
    rcx = t133;

    // 0x1407a5999: sub rcx, r14
    rcx = t134;

    // 0x1407a59a6: add r12, rcx
    r12 = t135;

    // 0x1407a59a9: imul r12, rax
    r12 = t136;

    // 0x1407a59ad: lea rax, [r14 + r12]
    rax = t137;

    // 0x1407a59bf: sub r15, rax
    r15 = t138;

    // 0x1407a59c2: sub r15, rbx
    r15 = t139;

    // 0x1407a59cf: mov r10, qword ptr [rbp - 0x78]
    r10 = v3023;

    // 0x1407a59d3: mov r8, r10
    r8 = v7104;

    // 0x1407a59d6: xor r8, rsi
    r8 = t140;

    // 0x1407a59d9: imul r8, rsi
    r8 = t141;

    // 0x1407a59dd: mov rcx, r8
    rcx = v7115;

    // 0x1407a59e0: shr rcx, 0x3c
    rcx = t142;

    // 0x1407a59e4: mov r13, r8
    r13 = v7115;

    // 0x1407a59e7: shr r13, 0x20
    r13 = t143;

    // 0x1407a59eb: shr r13, cl
    r13 = t144;

    // 0x1407a59ee: xor r13, r8
    r13 = t145;

    // 0x1407a59fb: mov rax, r10
    rax = v7104;

    // 0x1407a59fe: xor rax, rdx
    rax = t146;

    // 0x1407a5a01: imul rax, rdx
    rax = t147;

    // 0x1407a5a05: mov rcx, rax
    rcx = v7162;

    // 0x1407a5a08: shr rcx, 0x3c
    rcx = t148;

    // 0x1407a5a0c: mov r8, rax
    r8 = v7162;

    // 0x1407a5a0f: shr r8, 0x20
    r8 = t149;

    // 0x1407a5a13: shr r8, cl
    r8 = t150;

    // 0x1407a5a16: imul r13, rsi
    r13 = t151;

    // 0x1407a5a1a: xor r8, rax
    r8 = t152;

    // 0x1407a5a1d: imul r8, rdx
    r8 = t153;

    // 0x1407a5a21: xor r8, r13
    r8 = t154;

    // 0x1407a5a2e: mov rsi, r10
    rsi = v7104;

    // 0x1407a5a31: xor rsi, rax
    rsi = t155;

    // 0x1407a5a34: imul rsi, rax
    rsi = t156;

    // 0x1407a5a38: mov rcx, rsi
    rcx = v7224;

    // 0x1407a5a3b: shr rcx, 0x3c
    rcx = t157;

    // 0x1407a5a3f: mov rdx, rsi
    rdx = v7224;

    // 0x1407a5a42: shr rdx, 0x20
    rdx = t158;

    // 0x1407a5a46: shr rdx, cl
    rdx = t159;

    // 0x1407a5a53: xor rcx, r8
    rcx = t160;

    // 0x1407a5a56: xor rdx, rsi
    rdx = t161;

    // 0x1407a5a59: imul rdx, rax
    rdx = t162;

    // 0x1407a5a5d: xor rdx, r13
    rdx = t163;

    // 0x1407a5a6a: xor rsi, rdx
    rsi = t164;

    // 0x1407a5a6d: or rsi, rcx
    rsi = t165;

    // 0x1407a5a7a: mov rdx, r10
    rdx = v7104;

    // 0x1407a5a7d: xor rdx, rax
    rdx = t166;

    // 0x1407a5a80: imul rdx, rax
    rdx = t167;

    // 0x1407a5a84: mov rcx, rdx
    rcx = v7307;

    // 0x1407a5a87: shr rcx, 0x3c
    rcx = t168;

    // 0x1407a5a8b: mov r8, rdx
    r8 = v7307;

    // 0x1407a5a8e: shr r8, 0x20
    r8 = t169;

    // 0x1407a5a92: shr r8, cl
    r8 = t170;

    // 0x1407a5a95: xor r8, rdx
    r8 = t171;

    // 0x1407a5a98: imul r8, rax
    r8 = t172;

    // 0x1407a5a9c: xor r8, r13
    r8 = t173;

    // 0x1407a5aa9: xor rax, r8
    rax = t174;

    // 0x1407a5aac: mov r8, qword ptr [rbp - 8]
    r8 = v4875;

    // 0x1407a5ab3: mov r9, rdi
    r9 = v6791;

    // 0x1407a5ac0: imul r15, rcx
    r15 = v7094;

    // 0x1407a5ac6: or rax, rsi
    rax = t175;

    // 0x1407a5ac9: sete dil
    rdi = t176;

    // 0x1407a5ad7: xor r10, rax
    r10 = t177;

    // 0x1407a5ada: imul r10, rax
    r10 = t178;

    // 0x1407a5ade: mov rcx, r10
    rcx = v7418;

    // 0x1407a5ae1: shr rcx, 0x3c
    rcx = t179;

    // 0x1407a5ae5: mov rsi, r10
    rsi = v7418;

    // 0x1407a5ae8: shr rsi, 0x20
    rsi = t180;

    // 0x1407a5aec: shr rsi, cl
    rsi = t181;

    // 0x1407a5aef: and edi, r8d
    rdi = t182;

    // 0x1407a5af2: xor rsi, r10
    rsi = t183;

    // 0x1407a5af5: imul rsi, rax
    rsi = t184;

    // 0x1407a5af9: xor rsi, r13
    rsi = t185;

    // 0x1407a5afc: sub rsi, r11
    rsi = t186;

    // 0x1407a5aff: sub rsi, qword ptr [rbp - 0x90]
    rsi = t187;

    // 0x1407a5b06: sub rsi, r14
    rsi = t188;

    // 0x1407a5b09: sub rsi, r12
    rsi = t189;

    // 0x1407a5b0c: sub rsi, r15
    rsi = t190;

    // 0x1407a5b19: add rax, rsi
    rax = t191;

    // 0x1407a5b1c: add rbx, qword ptr [rbp - 0x130]
    rbx = t192;

    // 0x1407a5b23: add rbx, qword ptr [rbp - 0x30]
    rbx = t193;

    // 0x1407a5b27: add rbx, r15
    rbx = t194;

    // 0x1407a5b34: add rcx, rbx
    rcx = t195;

    // 0x1407a5b37: imul rax, rdi
    rax = t196;

    // 0x1407a5b3b: add rcx, rax
    rcx = t197;

    // 0x1407a5b4f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2997;

    // 0x1407a5b56: mov r13, rcx
    r13 = v7597;

    // 0x1407a5b59: and rcx, 0xffffffffffff0000
    rcx = t198;

    // 0x1407a5b63: or rax, rcx
    rax = t199;

    // 0x1407a5b74: mov r12, r9
    r12 = v7367;

    // 0x1407a5b7d: mov r10, qword ptr [rbp - 0x40]
    r10 = v5663;

    // 0x1407a5b81: mov rsi, r10
    rsi = v7647;

    // 0x1407a5b84: shr rsi, cl
    rsi = t200;

    // 0x1407a5b87: sub r13, rsi
    r13 = t201;

    // 0x1407a5b90: mov r14, qword ptr [rbp - 0x48]
    r14 = v6984;

    // 0x1407a5b94: or r14, qword ptr [rbp - 0x50]
    r14 = t202;

    // 0x1407a5b98: or rbx, r14
    rbx = v7677;

    // 0x1407a5b9b: mov rcx, rbx
    rcx = v7684;

    // 0x1407a5b9e: mov r11, qword ptr [rbp - 0x68]
    r11 = v6600;

    // 0x1407a5ba2: or rcx, r11
    rcx = t203;

    // 0x1407a5ba5: imul rcx, r13
    rcx = t204;

    // 0x1407a5ba9: sub rax, rsi
    rax = t205;

    // 0x1407a5bac: lea rdx, [rcx + rsi]
    rdx = t206;

    // 0x1407a5bb0: sub rax, rcx
    rax = t207;

    // 0x1407a5bb3: sub r13, rcx
    r13 = t208;

    // 0x1407a5bb6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7376;

    // 0x1407a5bba: imul rax, rsi
    rax = v7716;

    // 0x1407a5bbe: add rdx, rax
    rdx = t209;

    // 0x1407a5bc1: sub r13, rax
    r13 = t210;

    // 0x1407a5bc8: imul r13, rdi
    r13 = t211;

    // 0x1407a5bcc: add r13, rdx
    r13 = t212;

    // 0x1407a5bcf: mov rax, qword ptr [rbp - 0xe8]
    rax = v3010;

    // 0x1407a5bd6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3103;

    // 0x1407a5bdd: sub rax, rcx
    rax = t213;

    // 0x1407a5be0: or rsi, rdi
    rsi = t214;

    // 0x1407a5be3: or rbx, rsi
    rbx = t215;

    // 0x1407a5be6: or rbx, r11
    rbx = t216;

    // 0x1407a5be9: imul rax, rbx
    rax = t217;

    // 0x1407a5bed: add rax, rcx
    rax = t218;

    // 0x1407a5bf7: mov r15, qword ptr [rbp - 0x118]
    r15 = v2792;

    // 0x1407a5bfe: mov rax, qword ptr [rbp - 0x140]
    rax = v4462;

    // 0x1407a5c05: sub r15, rax
    r15 = t219;

    // 0x1407a5c08: or rsi, r14
    rsi = t220;

    // 0x1407a5c19: mov rdi, rsi
    rdi = v7845;

    // 0x1407a5c1c: or rdi, r11
    rdi = t221;

    // 0x1407a5c1f: mov r9, rdi
    r9 = v7876;

    // 0x1407a5c29: mov r8, qword ptr [rbp - 0x28]
    r8 = v6487;

    // 0x1407a5c2d: or r9, r8
    r9 = t222;

    // 0x1407a5c30: imul r15, r9
    r15 = t223;

    // 0x1407a5c34: add r15, rax
    r15 = t224;

    // 0x1407a5c44: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4447;

    // 0x1407a5c4b: sub rax, rsi
    rax = t225;

    // 0x1407a5c58: add rcx, rax
    rcx = t226;

    // 0x1407a5c5b: imul rcx, r8
    rcx = v7938;

    // 0x1407a5c5f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3036;

    // 0x1407a5c63: sub rdx, rsi
    rdx = t227;

    // 0x1407a5c66: sub rdx, rcx
    rdx = t228;

    // 0x1407a5c69: imul rdx, rdi
    rdx = t229;

    // 0x1407a5c6d: add rdx, rcx
    rdx = t230;

    // 0x1407a5c70: add rdx, rsi
    rdx = t231;

    // 0x1407a5c8c: imul rax, r9
    rax = t232;

    // 0x1407a5c90: add rax, qword ptr [rbp - 0x70]
    rax = t233;

    // 0x1407a5c98: mov rax, r10
    rax = v7647;

    // 0x1407a5c9b: shr rax, 0x26
    rax = t234;

    // 0x1407a5ca4: mov edx, eax
    rdx = t235;

    // 0x1407a5ca6: or edx, ecx
    rdx = t236;

    // 0x1407a5ca8: sub eax, edx
    rax = t237;

    // 0x1407a5caa: add eax, ecx
    rax = t238;

    // 0x1407a5cac: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3023;

    // 0x1407a5cb0: mov rdx, r10
    rdx = v7647;

    // 0x1407a5cb3: sub rcx, r10
    rcx = t239;

    // 0x1407a5cb6: imul rcx, r9
    rcx = t240;

    // 0x1407a5cba: add rcx, r10
    rcx = t241;

    // 0x1407a5cc1: shl rax, 0x26
    rax = t242;

    // 0x1407a5ccf: and rdx, r10
    rdx = t243;

    // 0x1407a5cd2: or rdx, rax
    rdx = t244;

    // 0x1407a5cd5: mov rax, qword ptr [rbp - 0xf0]
    rax = v3064;

    // 0x1407a5cdc: sub rax, rdx
    rax = t245;

    // 0x1407a5cdf: imul rax, rbx
    rax = t246;

    // 0x1407a5ce3: add rax, rdx
    rax = t247;

    // 0x1407a5cfa: imul edx, dword ptr [rbp - 0x128], 0x415f087f
    rdx = t248;

    // 0x1407a5d04: sub rcx, rdx
    rcx = t249;

    // 0x1407a5d11: add rax, rcx
    rax = t250;

    // 0x1407a5d14: imul rax, r8
    rax = v8190;

    // 0x1407a5d18: add rax, rdx
    rax = t251;

    // 0x1407a5d1b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3077;

    // 0x1407a5d1f: sub rdx, rax
    rdx = t252;

    // 0x1407a5d22: or r14, r11
    r14 = t253;

    // 0x1407a5d25: imul r14, rdx
    r14 = t254;

    // 0x1407a5d29: add rax, r14
    rax = t255;

    // 0x1407a5d2c: sub rdx, r14
    rdx = t256;

    // 0x1407a5d2f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5774;

    // 0x1407a5d36: sub rcx, rax
    rcx = t257;

    // 0x1407a5d39: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8249;

    // 0x1407a5d3e: add rax, rcx
    rax = t258;

    // 0x1407a5d41: sub rdx, rcx
    rdx = t259;

    // 0x1407a5d44: imul rdx, qword ptr [rbp - 0x20]
    rdx = t260;

    // 0x1407a5d49: add rdx, rax
    rdx = t261;

    // 0x1407a5d50: mov rax, qword ptr [rbp - 0x60]
    rax = v3090;

    // 0x1407a5d54: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5265;

    // 0x1407a5d5b: sub rax, rcx
    rax = t262;

    // 0x1407a5d5e: imul rax, r9
    rax = t263;

    // 0x1407a5d62: add rax, rcx
    rax = t264;

    // 0x1407a5d69: mov rax, qword ptr [rbp - 0x88]
    rax = v3116;

    // 0x1407a5d70: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4415;

    // 0x1407a5d77: sub rax, rcx
    rax = t265;

    // 0x1407a5d7a: imul rax, r9
    rax = t266;

    // 0x1407a5d7e: add rax, rcx
    rax = t267;

    // 0x1407a5d9f: mov r11, qword ptr [rbp - 0x80]
    r11 = v3051;

    // 0x1407a5da9: mov rax, r12
    rax = v8391;

    // 0x1407a5dac: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x1407a5dbd: mov rsi, rcx
    rsi = v8418;

    // 0x1407a5dc7: mov rdx, r12
    rdx = v8391;

    // 0x1407a5dca: mov r14, r12
    r14 = v8391;

    // 0x1407a5dd4: mov r12, r11
    r12 = v8381;

    // 0x1407a5de0: mov r9, rcx
    r9 = v8422;

    // 0x1407a5de6: mov rax, r9
    rax = v8480;

    // 0x1407a5dfe: mov r8, qword ptr [rbp - 0x158]
    r8 = v2673;

    // 0x1407a5e05: mov rdx, qword ptr [rbp - 8]
    rdx = v7561;

    // 0x1407a5e10: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7814;

    // 0x1407a5e1f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8091;

    // 0x1407a5e27: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7980;

    // 0x1407a5e32: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8016;

    // 0x1407a5e3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8147;

    // 0x1407a5e4b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8281;

    // 0x1407a5e56: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8316;

    // 0x1407a5e64: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8351;

    // 0x1407a5e99: mov rdx, r11
    rdx = v8381;

    // 0x1407a5e9c: mov r13, r11
    r13 = v8381;

    // 0x1407a5ec3: mov rax, qword ptr [rbp - 0x150]
    rax = v4398;

    // 0x1407a5eca: sub r14, rax
    r14 = t268;

    // 0x1407a5ecd: add r14, rcx
    r14 = t269;

    // 0x1407a5ed0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6487;

    // 0x1407a5ed4: imul r14, rdx
    r14 = v8830;

    // 0x1407a5ed8: add r14, rax
    r14 = t270;

    // 0x1407a5ee5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3129;

    // 0x1407a5eec: imul rax, rcx
    rax = t271;

    // 0x1407a5ef0: sub rax, r14
    rax = t272;

    // 0x1407a5ef3: mov r11, qword ptr [rbp - 0x68]
    r11 = v6600;

    // 0x1407a5ef7: imul rax, r11
    rax = v8860;

    // 0x1407a5efb: sub rcx, r14
    rcx = t273;

    // 0x1407a5efe: sub rcx, rax
    rcx = t274;

    // 0x1407a5f01: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t275;

    // 0x1407a5f09: add rax, r14
    rax = t276;

    // 0x1407a5f0c: add rax, rcx
    rax = t277;

    // 0x1407a5f20: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2794;

    // 0x1407a5f2a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4432;

    // 0x1407a5f31: sub rax, rsi
    rax = t278;

    // 0x1407a5f3e: add rcx, rax
    rcx = t279;

    // 0x1407a5f41: imul rcx, rdx
    rcx = v8944;

    // 0x1407a5f45: mov r14, rdx
    r14 = v8838;

    // 0x1407a5f48: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3142;

    // 0x1407a5f4f: sub rdx, rsi
    rdx = t280;

    // 0x1407a5f52: sub rdx, rcx
    rdx = t281;

    // 0x1407a5f55: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t282;

    // 0x1407a5f5d: add rdx, rcx
    rdx = t283;

    // 0x1407a5f60: add rdx, rsi
    rdx = t284;

    // 0x1407a5f6a: mov rax, qword ptr [rbp - 0x110]
    rax = v3144;

    // 0x1407a5f71: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5680;

    // 0x1407a5f78: sub rax, rdx
    rax = t285;

    // 0x1407a5f7b: imul rax, rbx
    rax = t286;

    // 0x1407a5f7f: add rax, rdx
    rax = t287;

    // 0x1407a5f93: sub rax, rdx
    rax = t288;

    // 0x1407a5f96: imul rax, r11
    rax = v9044;

    // 0x1407a5fa7: sub rcx, rdx
    rcx = t289;

    // 0x1407a5faa: add rdx, rax
    rdx = t290;

    // 0x1407a5fad: sub rcx, rax
    rcx = t291;

    // 0x1407a5fba: add rax, rcx
    rax = t292;

    // 0x1407a5fbd: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7677;

    // 0x1407a5fc4: imul rax, r10
    rax = t293;

    // 0x1407a5fc8: add rax, rdx
    rax = t294;

    // 0x1407a5fdf: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2984;

    // 0x1407a5fed: mov rdx, rcx
    rdx = v9137;

    // 0x1407a5ffd: imul rcx, r11
    rcx = v9149;

    // 0x1407a6021: imul rsi, qword ptr [rbp - 0x50]
    rsi = v9189;

    // 0x1407a6026: add r9, qword ptr [rbp - 0x38]
    r9 = t295;

    // 0x1407a602a: sub r9, rsi
    r9 = t296;

    // 0x1407a6037: add rdi, r9
    rdi = t297;

    // 0x1407a603a: imul rdi, qword ptr [rbp - 0x48]
    rdi = t298;

    // 0x1407a6052: add rax, rdi
    rax = t299;

    // 0x1407a605c: add rdx, qword ptr [rbp - 0x98]
    rdx = t300;

    // 0x1407a6074: mov rdi, r14
    rdi = v8956;

    // 0x1407a6077: imul rax, r14
    rax = v9295;

    // 0x1407a6085: imul rdi, rcx
    rdi = v9303;

    // 0x1407a6096: imul rcx, r11
    rcx = v9311;

    // 0x1407a60aa: imul rdx, r10
    rdx = t301;

    // 0x1407a60ae: sub rdi, rdx
    rdi = t302;

    // 0x1407a60bb: add rsi, rdi
    rsi = t303;

    // 0x1407a60be: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9355;

    // 0x1407a60c3: sub rdi, rsi
    rdi = t304;

    // 0x1407a60c6: mov r9, rdi
    r9 = v9367;

    // 0x1407a60d3: add rdi, r9
    rdi = t305;

    // 0x1407a60d6: imul rdi, qword ptr [rbp - 0x20]
    rdi = t306;

    // 0x1407a60e1: add rax, rdx
    rax = t307;

    // 0x1407a60e4: add rax, rsi
    rax = t308;

    // 0x1407a60e7: add rax, rdi
    rax = t309;

    // 0x1407a60f4: add rcx, rax
    rcx = t310;

    // 0x1407a60f7: add rcx, qword ptr [rbp - 8]
    rcx = t311;

    // 0x1407a60fb: mov r12, r8
    r12 = v8527;

    // 0x1407a6105: pop rbp
    rbp = v2057;

    // 0x1403fb3ee: mov rsp, r12
    rsp = v9449;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7769;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8553;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7909;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8577;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8590;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8616;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8629;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8642;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8663;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8902;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8988;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9023;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fb3fe: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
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
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1404991c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14163d0f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14163d10a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407a4b99: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407a4bcf: cmp rdx, 4
    *(bytes<0>*)<sym> = 0x400;

    // 0x1407a4bd8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v2811;

    // 0x1407a4bf6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb21d669d09082570;

    // 0x1407a4c09: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd917900e2048b1d2;

    // 0x1407a4c0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x1407a4c1d: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd917900e2048b1d1;

    // 0x1407a4c2c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2887;

    // 0x1407a4c47: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2953;

    // 0x1407a4c4f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xa4;
    *(uint8_t*)0x7fff001fed06 = 0x2a;
    *(uint8_t*)0x7fff001fed05 = 0x3d;
    *(uint8_t*)0x7fff001fed04 = 0xa1;
    *(uint8_t*)0x7fff001fed03 = 0xb9;
    *(uint8_t*)0x7fff001fed02 = 0x23;
    *(uint8_t*)0x7fff001fed01 = 0x44;
    *(uint64_t*)0x7fff001fed00 = v2984;

    // 0x1407a4c5b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t396;
    *(uint8_t*)0x7fff001fed6e = t397;
    *(uint8_t*)0x7fff001fed6d = t398;
    *(uint8_t*)0x7fff001fed6c = t399;
    *(uint8_t*)0x7fff001fed6b = t400;
    *(uint8_t*)0x7fff001fed6a = t401;
    *(uint8_t*)0x7fff001fed69 = t402;
    *(uint64_t*)0x7fff001fed68 = v2997;

    // 0x1407a4c67: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v3010;

    // 0x1407a4c73: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t410;
    *(uint8_t*)0x7fff001fedbe = t411;
    *(uint8_t*)0x7fff001fedbd = t412;
    *(uint8_t*)0x7fff001fedbc = t413;
    *(uint8_t*)0x7fff001fedbb = t414;
    *(uint8_t*)0x7fff001fedba = t415;
    *(uint8_t*)0x7fff001fedb9 = t416;
    *(uint64_t*)0x7fff001fedb8 = v3023;

    // 0x1407a4c7f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t417;
    *(uint8_t*)0x7fff001fedde = t418;
    *(uint8_t*)0x7fff001feddd = t419;
    *(uint8_t*)0x7fff001feddc = t420;
    *(uint8_t*)0x7fff001feddb = t421;
    *(uint8_t*)0x7fff001fedda = t422;
    *(uint8_t*)0x7fff001fedd9 = t423;
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x1407a4c93: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3051;

    // 0x1407a4c9f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t424;
    *(uint8_t*)0x7fff001fed46 = t425;
    *(uint8_t*)0x7fff001fed45 = t426;
    *(uint8_t*)0x7fff001fed44 = t427;
    *(uint8_t*)0x7fff001fed43 = t428;
    *(uint8_t*)0x7fff001fed42 = t429;
    *(uint8_t*)0x7fff001fed41 = t430;
    *(uint64_t*)0x7fff001fed40 = v3064;

    // 0x1407a4cae: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x1407a4cba: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v3090;

    // 0x1407a4cc6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x1407a4cd5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t445;
    *(uint8_t*)0x7fff001fedae = t446;
    *(uint8_t*)0x7fff001fedad = t447;
    *(uint8_t*)0x7fff001fedac = t448;
    *(uint8_t*)0x7fff001fedab = t449;
    *(uint8_t*)0x7fff001fedaa = t450;
    *(uint8_t*)0x7fff001feda9 = t451;
    *(uint64_t*)0x7fff001feda8 = v3116;

    // 0x1407a4ce4: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t452;
    *(uint8_t*)0x7fff001fed0e = t453;
    *(uint8_t*)0x7fff001fed0d = t454;
    *(uint8_t*)0x7fff001fed0c = t455;
    *(uint8_t*)0x7fff001fed0b = t456;
    *(uint8_t*)0x7fff001fed0a = t457;
    *(uint8_t*)0x7fff001fed09 = t458;
    *(uint64_t*)0x7fff001fed08 = v3129;

    // 0x1407a4cfb: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t459;
    *(uint8_t*)0x7fff001fed26 = t460;
    *(uint8_t*)0x7fff001fed25 = t461;
    *(uint8_t*)0x7fff001fed24 = t462;
    *(uint8_t*)0x7fff001fed23 = t463;
    *(uint8_t*)0x7fff001fed22 = t464;
    *(uint8_t*)0x7fff001fed21 = t465;
    *(uint64_t*)0x7fff001fed20 = v3144;

    // 0x1407a4d19: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3175;

    // 0x1407a4d41: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001feccf = t466;
    *(uint8_t*)0x7fff001fecce = t467;
    *(uint8_t*)0x7fff001feccd = t468;
    *(uint8_t*)0x7fff001feccc = t469;
    *(uint8_t*)0x7fff001feccb = t470;
    *(uint8_t*)0x7fff001fecca = t471;
    *(uint8_t*)0x7fff001fecc9 = t472;
    *(uint64_t*)0x7fff001fecc8 = v3142;

    // 0x1407a4d48: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t466;
    *(uint8_t*)0x7fff001fed36 = t467;
    *(uint8_t*)0x7fff001fed35 = t468;
    *(uint8_t*)0x7fff001fed34 = t469;
    *(uint8_t*)0x7fff001fed33 = t470;
    *(uint8_t*)0x7fff001fed32 = t471;
    *(uint8_t*)0x7fff001fed31 = t472;
    *(uint64_t*)0x7fff001fed30 = v3142;

    // 0x1407a4d66: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3049;

    // 0x1407a4d82: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3288;

    // 0x1407a4d97: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x8;

    // 0x1407a4dc1: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1407a4dcf: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3390;

    // 0x1407a4e44: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3541;

    // 0x1407a4e72: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3601;

    // 0x1407a4ea3: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3661;

    // 0x1407a4f01: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3723;

    // 0x1407a4f32: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3834;

    // 0x1407a4f39: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1407a4f51: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x1407a4f6d: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001feccf = t473;
    *(uint8_t*)0x7fff001fecce = t474;
    *(uint8_t*)0x7fff001feccd = t475;
    *(uint8_t*)0x7fff001feccc = t476;
    *(uint8_t*)0x7fff001feccb = t477;
    *(uint8_t*)0x7fff001fecca = t478;
    *(uint8_t*)0x7fff001fecc9 = t479;
    *(uint64_t*)0x7fff001fecc8 = v3492;

    // 0x1407a4f78: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3915;

    // 0x1407a4f87: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v3943;

    // 0x1407a4f95: cmp rax, 0x11
    *(bytes<0>*)<sym> = 0x400;

    // 0x1407a4fa3: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3990;

    // 0x1407a4fbf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4019;

    // 0x1407a508a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4253;

    // 0x1407a50a0: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0xc46287c4;

    // 0x1407a50fc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a5111: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t480;
    *(uint8_t*)0x7fff001fece6 = t481;
    *(uint8_t*)0x7fff001fece5 = t482;
    *(uint8_t*)0x7fff001fece4 = t483;
    *(uint8_t*)0x7fff001fece3 = t484;
    *(uint8_t*)0x7fff001fece2 = t485;
    *(uint8_t*)0x7fff001fece1 = t486;
    *(uint64_t*)0x7fff001fece0 = v4398;

    // 0x1407a512d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t487;
    *(uint8_t*)0x7fff001fecee = t488;
    *(uint8_t*)0x7fff001feced = t489;
    *(uint8_t*)0x7fff001fecec = t490;
    *(uint8_t*)0x7fff001feceb = t491;
    *(uint8_t*)0x7fff001fecea = t492;
    *(uint8_t*)0x7fff001fece9 = t493;
    *(uint64_t*)0x7fff001fece8 = v4415;

    // 0x1407a5149: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t494;
    *(uint8_t*)0x7fff001fed76 = t495;
    *(uint8_t*)0x7fff001fed75 = t496;
    *(uint8_t*)0x7fff001fed74 = t497;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v4432;

    // 0x1407a515e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t501;
    *(uint8_t*)0x7fff001fed7e = t502;
    *(uint8_t*)0x7fff001fed7d = t503;
    *(uint8_t*)0x7fff001fed7c = t504;
    *(uint8_t*)0x7fff001fed7b = t505;
    *(uint8_t*)0x7fff001fed7a = t506;
    *(uint8_t*)0x7fff001fed79 = t507;
    *(uint64_t*)0x7fff001fed78 = v4447;

    // 0x1407a5173: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t508;
    *(uint8_t*)0x7fff001fecf6 = t509;
    *(uint8_t*)0x7fff001fecf5 = t510;
    *(uint8_t*)0x7fff001fecf4 = t511;
    *(uint8_t*)0x7fff001fecf3 = t512;
    *(uint8_t*)0x7fff001fecf2 = t513;
    *(uint8_t*)0x7fff001fecf1 = t514;
    *(uint64_t*)0x7fff001fecf0 = v4462;

    // 0x1407a51e6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4605;

    // 0x1407a522b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4535;

    // 0x1407a5260: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4765;

    // 0x1407a526e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xf9;
    *(uint8_t*)0x7fff001fed56 = 0x9b;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x8c;
    *(uint8_t*)0x7fff001fed53 = 0x51;
    *(uint8_t*)0x7fff001fed52 = 0xdb;
    *(uint8_t*)0x7fff001fed51 = 0xa0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x1407a52b5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x755ad6eea3858318;

    // 0x1407a52bc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4875;

    // 0x1407a52f0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4951;

    // 0x1407a5321: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5024;

    // 0x1407a535e: lea ebx, [r8 + r13]
    *(bytes<0>*)<sym> = t515;

    // 0x1407a537e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5133;

    // 0x1407a5388: mov eax, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x1407a538b: and eax, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1407a538e: and ecx, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x1407a5391: and ebx, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x1407a539b: mov r13d, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x1407a53a4: and r13d, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x1407a53a7: mov dword ptr [rbp - 0x90], r13d
    *(uint8_t*)0x7fff001feda3 = t520;
    *(uint8_t*)0x7fff001feda2 = t521;
    *(uint8_t*)0x7fff001feda1 = t522;
    *(uint32_t*)0x7fff001feda0 = v5194;

    // 0x1407a53ae: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a53b8: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1407a53be: add r8d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1407a53c3: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a53c8: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1407a53e3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t523;
    *(uint8_t*)0x7fff001fed8e = t524;
    *(uint8_t*)0x7fff001fed8d = t525;
    *(uint8_t*)0x7fff001fed8c = t526;
    *(uint8_t*)0x7fff001fed8b = t527;
    *(uint8_t*)0x7fff001fed8a = t528;
    *(uint8_t*)0x7fff001fed89 = t529;
    *(uint64_t*)0x7fff001fed88 = v5265;

    // 0x1407a5416: cmp qword ptr [rbp - 0x138], r10
    *(bytes<0>*)<sym> = v5024;

    // 0x1407a5443: cmp rsi, r10
    *(bytes<0>*)<sym> = v5094;

    // 0x1407a5495: and r10d, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1407a549b: and r8d, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1407a54ab: cmp dword ptr [rbp - 0x90], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a54c8: mov dword ptr [r14 + r11], r15d
    *(uint8_t*)0x7fff001feccb = 0xc4;
    *(uint8_t*)0x7fff001fecca = 0x62;
    *(uint8_t*)0x7fff001fecc9 = 0x87;
    *(uint32_t*)0x7fff001fecc8 = 0xc46287c4;

    // 0x1407a54d9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a54eb: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a5500: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = v3898;
    *(uint8_t*)0x7fff001fedf6 = v3899;
    *(uint8_t*)0x7fff001fedf5 = v3900;
    *(uint8_t*)0x7fff001fedf4 = v3901;
    *(uint8_t*)0x7fff001fedf3 = v5598;
    *(uint8_t*)0x7fff001fedf2 = v5599;
    *(uint8_t*)0x7fff001fedf1 = v5600;
    *(uint64_t*)0x7fff001fedf0 = v5663;

    // 0x1407a5516: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = v3898;
    *(uint8_t*)0x7fff001fed86 = v3899;
    *(uint8_t*)0x7fff001fed85 = v3900;
    *(uint8_t*)0x7fff001fed84 = v3901;
    *(uint8_t*)0x7fff001fed83 = v5598;
    *(uint8_t*)0x7fff001fed82 = v5599;
    *(uint8_t*)0x7fff001fed81 = v5600;
    *(uint64_t*)0x7fff001fed80 = v5680;

    // 0x1407a5523: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a5536: add eax, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1407a5552: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v5774;

    // 0x1407a5597: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t539;
    *(uint8_t*)0x7fff001ff00e = t540;
    *(uint8_t*)0x7fff001ff00d = t541;
    *(uint8_t*)0x7fff001ff00c = t542;
    *(uint8_t*)0x7fff001ff00b = t543;
    *(uint8_t*)0x7fff001ff00a = t544;
    *(uint8_t*)0x7fff001ff009 = t545;
    *(uint64_t*)0x7fff001ff008 = v5836;

    // 0x1407a56c7: cmp r9, rax
    *(bytes<0>*)<sym> = t546;

    // 0x1407a56d2: and eax, esi
    *(bytes<0>*)<sym> = t547;

    // 0x1407a57d4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6487;

    // 0x1407a57e8: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t548;
    *(uint8_t*)0x7fff001fed9e = t549;
    *(uint8_t*)0x7fff001fed9d = t550;
    *(uint8_t*)0x7fff001fed9c = t551;
    *(uint8_t*)0x7fff001fed9b = t552;
    *(uint8_t*)0x7fff001fed9a = t553;
    *(uint8_t*)0x7fff001fed99 = t554;
    *(uint64_t*)0x7fff001fed98 = v6216;

    // 0x1407a5837: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6600;

    // 0x1407a58e5: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v6785;

    // 0x1407a58fd: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6827;

    // 0x1407a594d: cmp r15, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x1407a5978: movzx ecx, r9b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1407a597c: and eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1407a597e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v6984;

    // 0x1407a598c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v7013;

    // 0x1407a59b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t580;
    *(uint8_t*)0x7fff001fee06 = t581;
    *(uint8_t*)0x7fff001fee05 = t582;
    *(uint8_t*)0x7fff001fee04 = t583;
    *(uint8_t*)0x7fff001fee03 = t584;
    *(uint8_t*)0x7fff001fee02 = t585;
    *(uint8_t*)0x7fff001fee01 = t586;
    *(uint64_t*)0x7fff001fee00 = v7071;

    // 0x1407a5abc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7376;

    // 0x1407a5aef: and edi, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1407a5b3e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t588;
    *(uint8_t*)0x7fff001fee2e = t589;
    *(uint8_t*)0x7fff001fee2d = t590;
    *(uint8_t*)0x7fff001fee2c = t591;
    *(uint8_t*)0x7fff001fee2b = t592;
    *(uint8_t*)0x7fff001fee2a = t593;
    *(uint8_t*)0x7fff001fee29 = t594;
    *(uint64_t*)0x7fff001fee28 = v7561;

    // 0x1407a5bc4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t595;
    *(uint8_t*)0x7fff001fee16 = t596;
    *(uint8_t*)0x7fff001fee15 = t597;
    *(uint8_t*)0x7fff001fee14 = t598;
    *(uint8_t*)0x7fff001fee13 = t599;
    *(uint8_t*)0x7fff001fee12 = t600;
    *(uint8_t*)0x7fff001fee11 = t601;
    *(uint64_t*)0x7fff001fee10 = v7448;

    // 0x1407a5bf0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t602;
    *(uint8_t*)0x7fff001fed4e = t603;
    *(uint8_t*)0x7fff001fed4d = t604;
    *(uint8_t*)0x7fff001fed4c = t605;
    *(uint8_t*)0x7fff001fed4b = t606;
    *(uint8_t*)0x7fff001fed4a = t607;
    *(uint8_t*)0x7fff001fed49 = t608;
    *(uint64_t*)0x7fff001fed48 = v7814;

    // 0x1407a5c0b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t609;
    *(uint8_t*)0x7fff001fed5e = t610;
    *(uint8_t*)0x7fff001fed5d = t611;
    *(uint8_t*)0x7fff001fed5c = t612;
    *(uint8_t*)0x7fff001fed5b = t613;
    *(uint8_t*)0x7fff001fed5a = t614;
    *(uint8_t*)0x7fff001fed59 = t615;
    *(uint64_t*)0x7fff001fed58 = v7845;

    // 0x1407a5c12: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t616;
    *(uint8_t*)0x7fff001fed6e = t617;
    *(uint8_t*)0x7fff001fed6d = t618;
    *(uint8_t*)0x7fff001fed6c = t619;
    *(uint8_t*)0x7fff001fed6b = t620;
    *(uint8_t*)0x7fff001fed6a = t621;
    *(uint8_t*)0x7fff001fed69 = t622;
    *(uint64_t*)0x7fff001fed68 = v7677;

    // 0x1407a5c22: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t623;
    *(uint8_t*)0x7fff001fed66 = t624;
    *(uint8_t*)0x7fff001fed65 = t625;
    *(uint8_t*)0x7fff001fed64 = t626;
    *(uint8_t*)0x7fff001fed63 = t627;
    *(uint8_t*)0x7fff001fed62 = t628;
    *(uint8_t*)0x7fff001fed61 = t629;
    *(uint64_t*)0x7fff001fed60 = v7876;

    // 0x1407a5c73: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t630;
    *(uint8_t*)0x7fff001fedde = t631;
    *(uint8_t*)0x7fff001feddd = t632;
    *(uint8_t*)0x7fff001feddc = t633;
    *(uint8_t*)0x7fff001feddb = t634;
    *(uint8_t*)0x7fff001fedda = t635;
    *(uint8_t*)0x7fff001fedd9 = t636;
    *(uint64_t*)0x7fff001fedd8 = v7980;

    // 0x1407a5c94: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t637;
    *(uint8_t*)0x7fff001fedc6 = t638;
    *(uint8_t*)0x7fff001fedc5 = t639;
    *(uint8_t*)0x7fff001fedc4 = t640;
    *(uint8_t*)0x7fff001fedc3 = t641;
    *(uint8_t*)0x7fff001fedc2 = t642;
    *(uint8_t*)0x7fff001fedc1 = t643;
    *(uint64_t*)0x7fff001fedc0 = v8016;

    // 0x1407a5ca4: mov edx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x1407a5ca6: or edx, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1407a5ca8: sub eax, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1407a5caa: add eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x1407a5cbd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v8091;

    // 0x1407a5ce6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t655;
    *(uint8_t*)0x7fff001fed46 = t656;
    *(uint8_t*)0x7fff001fed45 = t657;
    *(uint8_t*)0x7fff001fed44 = t658;
    *(uint8_t*)0x7fff001fed43 = t659;
    *(uint8_t*)0x7fff001fed42 = t660;
    *(uint8_t*)0x7fff001fed41 = t661;
    *(uint64_t*)0x7fff001fed40 = v8147;

    // 0x1407a5cfa: imul edx, dword ptr [rbp - 0x128], 0x415f087f
    *(bytes<0>*)<sym> = t662;

    // 0x1407a5d4c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t663;
    *(uint8_t*)0x7fff001fee1e = t664;
    *(uint8_t*)0x7fff001fee1d = t665;
    *(uint8_t*)0x7fff001fee1c = t666;
    *(uint8_t*)0x7fff001fee1b = t667;
    *(uint8_t*)0x7fff001fee1a = t668;
    *(uint8_t*)0x7fff001fee19 = t669;
    *(uint64_t*)0x7fff001fee18 = v8281;

    // 0x1407a5d65: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t670;
    *(uint8_t*)0x7fff001fedd6 = t671;
    *(uint8_t*)0x7fff001fedd5 = t672;
    *(uint8_t*)0x7fff001fedd4 = t673;
    *(uint8_t*)0x7fff001fedd3 = t674;
    *(uint8_t*)0x7fff001fedd2 = t675;
    *(uint8_t*)0x7fff001fedd1 = t676;
    *(uint64_t*)0x7fff001fedd0 = v8316;

    // 0x1407a5d81: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v8351;

    // 0x1407a5df1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1407a5dfb: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407a5e09: mov qword ptr [r8], rdx
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v8529;

    // 0x1407a5e0c: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v7769;

    // 0x1407a5e17: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v8553;

    // 0x1407a5e1b: mov qword ptr [r8 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t705;
    *(uint8_t*)0x7fff001fee8e = t706;
    *(uint8_t*)0x7fff001fee8d = t707;
    *(uint8_t*)0x7fff001fee8c = t708;
    *(uint8_t*)0x7fff001fee8b = t709;
    *(uint8_t*)0x7fff001fee8a = t710;
    *(uint8_t*)0x7fff001fee89 = t711;
    *(uint64_t*)0x7fff001fee88 = v7909;

    // 0x1407a5e23: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t712;
    *(uint8_t*)0x7fff001fee96 = t713;
    *(uint8_t*)0x7fff001fee95 = t714;
    *(uint8_t*)0x7fff001fee94 = t715;
    *(uint8_t*)0x7fff001fee93 = t716;
    *(uint8_t*)0x7fff001fee92 = t717;
    *(uint8_t*)0x7fff001fee91 = t718;
    *(uint64_t*)0x7fff001fee90 = v8577;

    // 0x1407a5e2b: mov qword ptr [r8 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t719;
    *(uint8_t*)0x7fff001feece = t720;
    *(uint8_t*)0x7fff001feecd = t721;
    *(uint8_t*)0x7fff001feecc = t722;
    *(uint8_t*)0x7fff001feecb = t723;
    *(uint8_t*)0x7fff001feeca = t724;
    *(uint8_t*)0x7fff001feec9 = t725;
    *(uint64_t*)0x7fff001feec8 = v8590;

    // 0x1407a5e36: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t726;
    *(uint8_t*)0x7fff001feeee = t727;
    *(uint8_t*)0x7fff001feeed = t728;
    *(uint8_t*)0x7fff001feeec = t729;
    *(uint8_t*)0x7fff001feeeb = t730;
    *(uint8_t*)0x7fff001feeea = t731;
    *(uint8_t*)0x7fff001feee9 = t732;
    *(uint64_t*)0x7fff001feee8 = v8603;

    // 0x1407a5e44: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t733;
    *(uint8_t*)0x7fff001fef2e = t734;
    *(uint8_t*)0x7fff001fef2d = t735;
    *(uint8_t*)0x7fff001fef2c = t736;
    *(uint8_t*)0x7fff001fef2b = t737;
    *(uint8_t*)0x7fff001fef2a = t738;
    *(uint8_t*)0x7fff001fef29 = t739;
    *(uint64_t*)0x7fff001fef28 = v8616;

    // 0x1407a5e4f: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t740;
    *(uint8_t*)0x7fff001fef36 = t741;
    *(uint8_t*)0x7fff001fef35 = t742;
    *(uint8_t*)0x7fff001fef34 = t743;
    *(uint8_t*)0x7fff001fef33 = t744;
    *(uint8_t*)0x7fff001fef32 = t745;
    *(uint8_t*)0x7fff001fef31 = t746;
    *(uint64_t*)0x7fff001fef30 = v8629;

    // 0x1407a5e5a: mov qword ptr [r8 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t747;
    *(uint8_t*)0x7fff001fef3e = t748;
    *(uint8_t*)0x7fff001fef3d = t749;
    *(uint8_t*)0x7fff001fef3c = t750;
    *(uint8_t*)0x7fff001fef3b = t751;
    *(uint8_t*)0x7fff001fef3a = t752;
    *(uint8_t*)0x7fff001fef39 = t753;
    *(uint64_t*)0x7fff001fef38 = v8642;

    // 0x1407a5e6b: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t754;
    *(uint8_t*)0x7fff001fef66 = t755;
    *(uint8_t*)0x7fff001fef65 = t756;
    *(uint8_t*)0x7fff001fef64 = t757;
    *(uint8_t*)0x7fff001fef63 = t758;
    *(uint8_t*)0x7fff001fef62 = t759;
    *(uint8_t*)0x7fff001fef61 = t760;
    *(uint64_t*)0x7fff001fef60 = v8663;

    // 0x1407a5eac: cmp r12, rax
    *(bytes<0>*)<sym> = 0xffffffeaab395761;

    // 0x1407a5eb8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xffffffffffffc23d;

    // 0x1407a5f0f: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t761;
    *(uint8_t*)0x7fff001fef96 = t762;
    *(uint8_t*)0x7fff001fef95 = t763;
    *(uint8_t*)0x7fff001fef94 = t764;
    *(uint8_t*)0x7fff001fef93 = t765;
    *(uint8_t*)0x7fff001fef92 = t766;
    *(uint8_t*)0x7fff001fef91 = t767;
    *(uint64_t*)0x7fff001fef90 = v8902;

    // 0x1407a5f63: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t768;
    *(uint8_t*)0x7fff001fef9e = t769;
    *(uint8_t*)0x7fff001fef9d = t770;
    *(uint8_t*)0x7fff001fef9c = t771;
    *(uint8_t*)0x7fff001fef9b = t772;
    *(uint8_t*)0x7fff001fef9a = t773;
    *(uint8_t*)0x7fff001fef99 = t774;
    *(uint64_t*)0x7fff001fef98 = v8988;

    // 0x1407a5f82: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t775;
    *(uint8_t*)0x7fff001fefb6 = t776;
    *(uint8_t*)0x7fff001fefb5 = t777;
    *(uint8_t*)0x7fff001fefb4 = t778;
    *(uint8_t*)0x7fff001fefb3 = t779;
    *(uint8_t*)0x7fff001fefb2 = t780;
    *(uint8_t*)0x7fff001fefb1 = t781;
    *(uint64_t*)0x7fff001fefb0 = v9023;

    // 0x1407a5fcb: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t782;
    *(uint8_t*)0x7fff001fefde = t783;
    *(uint8_t*)0x7fff001fefdd = t784;
    *(uint8_t*)0x7fff001fefdc = t785;
    *(uint8_t*)0x7fff001fefdb = t786;
    *(uint8_t*)0x7fff001fefda = t787;
    *(uint8_t*)0x7fff001fefd9 = t788;
    *(uint64_t*)0x7fff001fefd8 = v9105;

    // 0x1407a6055: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t789;
    *(uint8_t*)0x7fff001fefe6 = t790;
    *(uint8_t*)0x7fff001fefe5 = t791;
    *(uint8_t*)0x7fff001fefe4 = t792;
    *(uint8_t*)0x7fff001fefe3 = t793;
    *(uint8_t*)0x7fff001fefe2 = t794;
    *(uint8_t*)0x7fff001fefe1 = t795;
    *(uint64_t*)0x7fff001fefe0 = v9257;

    // 0x1407a6063: mov qword ptr [r8 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t796;
    *(uint8_t*)0x7fff001fefee = t797;
    *(uint8_t*)0x7fff001fefed = t798;
    *(uint8_t*)0x7fff001fefec = t799;
    *(uint8_t*)0x7fff001fefeb = t800;
    *(uint8_t*)0x7fff001fefea = t801;
    *(uint8_t*)0x7fff001fefe9 = t802;
    *(uint64_t*)0x7fff001fefe8 = v9276;

    // 0x1403fb3f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb3f6;

    // 0x1403fb3fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb402;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;
```
