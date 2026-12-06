# Devirtualized pseudocode — chain driver_1404168b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404168b3` |
| seed | `0x7f03f2fe20762fae` |
| insns_emulated | `3800` |
| expected_insns | `1150` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa838a025b5ff8f49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 6584 |
| stmts after lifting | 2558 |
| constant-only writes before fold | 1305 |
| constant-only writes after fold  | 1305 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 727 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xa838a025b5ff7b11
   rcx = 0x14020d9cb
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa838a025b5ff8f4b
```

## CSE common sub-expressions

```
    t1 = (v3500 * v3498)
    t2 = (v3502 + v2948)
    t3 = (v5525 ^ v5521)
    t4 = (v5527 * v5521)
    t5 = (v5538 >> 0x3c)
    t6 = (v5547 >> 0x20)
    t7 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
    t8 = (v5556 ^ v5534)
    t9 = (v5571 * v5521)
   t10 = (v5584 ^ v5582)
   t11 = (v5586 * v5582)
   t12 = (v5597 >> 0x3c)
   t13 = (v5606 >> 0x20)
   t14 = (v5608 >> (zext<64>(extract<7:0>(v5599)) & 0x3f))
   t15 = (v5615 ^ v5593)
   t16 = (v5622 * v5582)
   t17 = (v5578 ^ v5629)
   t18 = (v5640 ^ v5633)
   t19 = (v5651 ^ v5649)
   t20 = (v5655 * v5649)
   t21 = (v5666 >> 0x3c)
   t22 = (v5675 >> 0x20)
   t23 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t24 = (v5684 ^ v5662)
   t25 = (v5691 * v5649)
   t26 = (v5698 ^ v5629)
   t27 = (v5709 ^ v5702)
   t28 = (v5711 | v5642)
   t29 = concat(0x0, ((v5790 == 1) ? 0x1 : 0x0))
   t30 = (v5796 ^ v5794)
   t31 = (v5798 * v5794)
   t32 = (v5809 >> 0x3c)
   t33 = (v5818 >> 0x20)
   t34 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
   t35 = (v5827 ^ v5805)
   t36 = (v5834 * v5794)
   t37 = (v5841 ^ v5629)
   t38 = concat(0x0, ((v5867 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5871)
   t40 = zext<?>(v5886)
   t41 = (v5909 * v5887)
   t42 = (v5905 + v5917)
   t43 = (v5933 ^ v5929)
   t44 = (v5935 * v5929)
   t45 = (v5946 >> 0x3c)
   t46 = (v5955 >> 0x20)
   t47 = (v5957 >> (zext<64>(extract<7:0>(v5948)) & 0x3f))
   t48 = (v5971 - v5921)
   t49 = (v5964 ^ v5942)
   t50 = (v5981 * v5929)
   t51 = (v5994 ^ v5992)
   t52 = (v5996 * v5992)
   t53 = (v6007 >> 0x3c)
   t54 = (v6016 >> 0x20)
   t55 = (v6018 >> (zext<64>(extract<7:0>(v6009)) & 0x3f))
   t56 = (v6025 ^ v6003)
   t57 = (v6032 * v5992)
   t58 = (v5988 ^ v6039)
   t59 = (v6050 ^ v6043)
   t60 = (v6061 ^ v6059)
   t61 = (v6063 * v6059)
   t62 = (v6074 >> 0x3c)
   t63 = (v6083 >> 0x20)
   t64 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t65 = (v6092 ^ v6070)
   t66 = (v6099 * v6059)
   t67 = (v6106 ^ v6039)
   t68 = (v6119 ^ v6117)
   t69 = (v6121 * v6117)
   t70 = (v6132 >> 0x3c)
   t71 = (v6141 >> 0x20)
   t72 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
   t73 = (v6157 ^ v6110)
   t74 = (v6159 | v6052)
   t75 = (v6150 ^ v6128)
   t76 = (v6173 * v6117)
   t77 = (v6180 ^ v6039)
   t78 = (v6191 ^ v6184)
   t79 = (v6193 | v6166)
   t80 = concat(0x0, ((v6244 == 1) ? 0x1 : 0x0))
   t81 = (v6258 ^ v6256)
   t82 = (v6260 * v6256)
   t83 = (v6271 >> 0x3c)
   t84 = (v6280 >> 0x20)
   t85 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t86 = zext<?>(v6296)
   t87 = (v6289 ^ v6267)
   t88 = (v6304 * v6256)
   t89 = (v6311 ^ v6039)
   t90 = (v6315 - v5563)
   t91 = (v6333 - v6341)
   t92 = (v6343 - v5917)
   t93 = (v6351 - v6215)
   t94 = (v6367 + v6359)
   t95 = (v6385 + v5917)
   t96 = (v6393 + v6215)
   t97 = (v6409 + v6401)
   t98 = (v6369 * v6297)
   t99 = (v6411 + v6419)
  t100 = (v6483 * v6485)
  t101 = (v6487 - v6476)
  t102 = (v6523 + v6476)
  t103 = (v6546 - v6527)
  t104 = (v6548 + v6537)
  t105 = (v6564 * v6485)
  t106 = (v6485 - v6527)
  t107 = (v6566 - v6527)
  t108 = (v6584 - v6580)
  t109 = (v6592 * v6600)
  t110 = (v6556 - v6580)
  t111 = (v6606 - v6602)
  t112 = (v6622 + v6614)
  t113 = (v6580 + v6527)
  t114 = (v6632 + v6602)
  t115 = (v6423 | v6219)
  t116 = (v6624 * v6648)
  t117 = (v6640 + v6655)
  t118 = (v6695 - v6693)
  t119 = (v6725 | v6600)
  t120 = (v6734 | v6707)
  t121 = (v6697 * v6743)
  t122 = (v6761 + v6693)
  t123 = concat(extract<63:8>(v6693), 0x0)
  t124 = (v6727 | v6578)
  t125 = (v6861 * v6854)
  t126 = (v6863 + v6784)
  t127 = (v5931 - v6886)
  t128 = (v6888 * v6854)
  t129 = (v6896 + v6886)
  t130 = zext<?>(v6934)
  t131 = zext<?>(v6942)
  t132 = zext<?>(v6947)
  t133 = (v6956 - v6250)
  t134 = (v6958 * v6854)
  t135 = (v6966 + v6250)
  t136 = zext<?>(v6980)
  t137 = zext<?>(v6983)
  t138 = zext<?>(v6991)
  t139 = zext<?>(v6999)
  t140 = (v6932 >> 0x1b)
  t141 = zext<?>(v7014)
  t142 = zext<?>(v7017)
  t143 = zext<?>(v7034)
  t144 = zext<?>(v7037)
  t145 = concat(0x0, (((~(v7054) & ~(v7058)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v7071) & ~(v7075)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7096)
  t148 = zext<?>(v7107)
  t149 = zext<?>(v7115)
  t150 = zext<?>(v7124)
  t151 = zext<?>(v7133)
  t152 = (v7125 << 0x1b)
  t153 = (v7000 | v7141)
  t154 = (v7162 >> 0x36)
  t155 = zext<?>(v7173)
  t156 = concat(0x0, (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7198)
  t158 = concat(0x0, ((v7219 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v7223)
  t160 = zext<?>(v7231)
  t161 = concat(0x0, (((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7334)
  t163 = zext<?>(v7343)
  t164 = concat(0x0, ((v7364 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7368)
  t166 = zext<?>(v7376)
  t167 = zext<?>(v7384)
  t168 = zext<?>(v7393)
  t169 = zext<?>(v7402)
  t170 = zext<?>(v7411)
  t171 = (v7420 & v7148)
  t172 = (v7412 << 0x36)
  t173 = (v7422 | v7429)
  t174 = (v7452 * v7454)
  t175 = (v7454 - v7436)
  t176 = (v7456 - v7436)
  t177 = (v7472 - v7468)
  t178 = (v7460 - v7468)
  t179 = (v7468 + v7436)
  t180 = (v7480 * v5887)
  t181 = (v7496 + v7504)
  t182 = (v7488 - v7504)
  t183 = (v7516 * v6648)
  t184 = (v7524 + v7508)
  t185 = zext<?>(v7576)
  t186 = -(v7591)
  t187 = (v7633 + v4582)
  t188 = (v7649 - v7436)
  t189 = (v7659 + v7436)
  t190 = (v7673 - v7665)
  t191 = (v7728 - v7665)
  t192 = (v7735 - v7709)
  t193 = (v7751 + v7743)
  t194 = (v7772 * v3103)
  t195 = (v7774 - v7778)
  t196 = (v7788 + v7778)
  t197 = (v7967 * v7574)
  t198 = (v7974 - v7941)
  t199 = (v8005 * v7574)
  t200 = (v8007 - v7941)
  t201 = (v8011 - v8001)
  t202 = (v8019 * v8027)
  t203 = (v8033 * v8027)
  t204 = (v7931 * v8027)
  t205 = (v8097 * v8027)
  t206 = (v8027 | v7999)
  t207 = (v8116 * v8109)
  t208 = (v8122 + v8118)
  t209 = (v7641 - v8118)
  t210 = (v8132 * v8140)
  t211 = (v8142 + v8124)
  t212 = (v8167 * v3038)
  t213 = (v8169 + v7941)
  t214 = (v8173 + v8001)
  t215 = (v7989 - v8001)
  t216 = (v8181 + v8029)
  t217 = (v8189 - v8029)
  t218 = (v8205 * v8140)
  t219 = (v8213 + v8197)
  t220 = (v8238 * v6743)
  t221 = (v8244 + v8240)
  t222 = (v8246 * v3051)
  t223 = (v8269 - v8271)
  t224 = (v8273 * v8281)
  t225 = (v8283 + v8271)
  t226 = (v8306 - v8308)
  t227 = (v8310 * v8281)
  t228 = (v8318 + v8308)
  t229 = (v8341 + v8343)
  t230 = (v8353 - v8343)
  t231 = (v8345 + v8363)
  t232 = (v8355 - v8363)
  t233 = (v8373 * v8140)
  t234 = (v8381 + v8365)
  t235 = (v8404 - v7792)
  t236 = (v8406 * v8109)
  t237 = (v8418 - v7792)
  t238 = (v8420 - v8414)
  t239 = (v8428 * v8140)
  t240 = (v8414 + v7792)
  t241 = (v8440 + v8436)
  t242 = (v6315 - v7866)
  t243 = (v8467 - v7917)
  t244 = (v8469 - v8477)
  t245 = (v8489 + v8487)
  t246 = (v8507 + v8477)
  t247 = (v8523 + v8515)
  t248 = (v8491 * v8533)
  t249 = (v8525 + v8535)
  t250 = (v8087 - v8105)
  t251 = (v8687 + v8679)
  t252 = (v8679 - v8697)
  t253 = (v8709 + v8701)
  t254 = (v8711 * v8533)
  t255 = (v8739 + v8105)
  t256 = (v8747 + v8697)
  t257 = (v8755 + v6436)
  t258 = (v8771 + v8719)
  t259 = (v8773 + v8763)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2956)
  t345 = extract<55:48>(v2956)
  t346 = extract<47:40>(v2956)
  t347 = extract<39:32>(v2956)
  t348 = extract<31:24>(v2956)
  t349 = extract<23:16>(v2956)
  t350 = extract<15:8>(v2956)
  t351 = extract<63:56>(v2969)
  t352 = extract<55:48>(v2969)
  t353 = extract<47:40>(v2969)
  t354 = extract<39:32>(v2969)
  t355 = extract<31:24>(v2969)
  t356 = extract<23:16>(v2969)
  t357 = extract<15:8>(v2969)
  t358 = extract<63:56>(v2995)
  t359 = extract<55:48>(v2995)
  t360 = extract<47:40>(v2995)
  t361 = extract<39:32>(v2995)
  t362 = extract<31:24>(v2995)
  t363 = extract<23:16>(v2995)
  t364 = extract<15:8>(v2995)
  t365 = extract<63:56>(v3008)
  t366 = extract<55:48>(v3008)
  t367 = extract<47:40>(v3008)
  t368 = extract<39:32>(v3008)
  t369 = extract<31:24>(v3008)
  t370 = extract<23:16>(v3008)
  t371 = extract<15:8>(v3008)
  t372 = extract<63:56>(v3023)
  t373 = extract<55:48>(v3023)
  t374 = extract<47:40>(v3023)
  t375 = extract<39:32>(v3023)
  t376 = extract<31:24>(v3023)
  t377 = extract<23:16>(v3023)
  t378 = extract<15:8>(v3023)
  t379 = extract<63:56>(v3038)
  t380 = extract<55:48>(v3038)
  t381 = extract<47:40>(v3038)
  t382 = extract<39:32>(v3038)
  t383 = extract<31:24>(v3038)
  t384 = extract<23:16>(v3038)
  t385 = extract<15:8>(v3038)
  t386 = extract<63:56>(v3051)
  t387 = extract<55:48>(v3051)
  t388 = extract<47:40>(v3051)
  t389 = extract<39:32>(v3051)
  t390 = extract<31:24>(v3051)
  t391 = extract<23:16>(v3051)
  t392 = extract<15:8>(v3051)
  t393 = extract<63:56>(v3064)
  t394 = extract<55:48>(v3064)
  t395 = extract<47:40>(v3064)
  t396 = extract<39:32>(v3064)
  t397 = extract<31:24>(v3064)
  t398 = extract<23:16>(v3064)
  t399 = extract<15:8>(v3064)
  t400 = extract<63:56>(v3077)
  t401 = extract<55:48>(v3077)
  t402 = extract<47:40>(v3077)
  t403 = extract<39:32>(v3077)
  t404 = extract<31:24>(v3077)
  t405 = extract<23:16>(v3077)
  t406 = extract<15:8>(v3077)
  t407 = extract<63:56>(v3090)
  t408 = extract<55:48>(v3090)
  t409 = extract<47:40>(v3090)
  t410 = extract<39:32>(v3090)
  t411 = extract<31:24>(v3090)
  t412 = extract<23:16>(v3090)
  t413 = extract<15:8>(v3090)
  t414 = extract<63:56>(v3103)
  t415 = extract<55:48>(v3103)
  t416 = extract<47:40>(v3103)
  t417 = extract<39:32>(v3103)
  t418 = extract<31:24>(v3103)
  t419 = extract<23:16>(v3103)
  t420 = extract<15:8>(v3103)
  t421 = extract<63:56>(v3508)
  t422 = extract<55:48>(v3508)
  t423 = extract<47:40>(v3508)
  t424 = extract<39:32>(v3508)
  t425 = extract<31:24>(v3508)
  t426 = extract<23:16>(v3508)
  t427 = extract<15:8>(v3508)
  t428 = (v5845 - v5852)
  t429 = (extract<31:0>(v5869) & extract<31:0>(v5792))
  t430 = (v5871 & 0x1)
  t431 = extract<63:56>(v5887)
  t432 = extract<55:48>(v5887)
  t433 = extract<47:40>(v5887)
  t434 = extract<39:32>(v5887)
  t435 = extract<31:24>(v5886)
  t436 = extract<23:16>(v5886)
  t437 = extract<15:8>(v5886)
  t438 = (extract<31:0>(v6254) & 0x1)
  t439 = extract<63:56>(v6315)
  t440 = extract<55:48>(v6315)
  t441 = extract<47:40>(v6315)
  t442 = extract<39:32>(v6315)
  t443 = extract<31:24>(v6315)
  t444 = extract<23:16>(v6315)
  t445 = extract<15:8>(v6315)
  t446 = extract<63:56>(v6297)
  t447 = extract<55:48>(v6297)
  t448 = extract<47:40>(v6297)
  t449 = extract<39:32>(v6297)
  t450 = extract<31:24>(v6296)
  t451 = extract<23:16>(v6296)
  t452 = extract<15:8>(v6296)
  t453 = extract<63:56>(v6436)
  t454 = extract<55:48>(v6436)
  t455 = extract<47:40>(v6436)
  t456 = extract<39:32>(v6436)
  t457 = extract<31:24>(v6436)
  t458 = extract<23:16>(v6436)
  t459 = extract<15:8>(v6436)
  t460 = extract<63:56>(v6648)
  t461 = extract<55:48>(v6648)
  t462 = extract<47:40>(v6648)
  t463 = extract<39:32>(v6648)
  t464 = extract<31:24>(v6648)
  t465 = extract<23:16>(v6648)
  t466 = extract<15:8>(v6648)
  t467 = extract<63:56>(v6743)
  t468 = extract<55:48>(v6743)
  t469 = extract<47:40>(v6743)
  t470 = extract<39:32>(v6743)
  t471 = extract<31:24>(v6743)
  t472 = extract<23:16>(v6743)
  t473 = extract<15:8>(v6743)
  t474 = extract<63:56>(v6765)
  t475 = extract<55:48>(v6765)
  t476 = extract<47:40>(v6765)
  t477 = extract<39:32>(v6765)
  t478 = extract<31:24>(v6765)
  t479 = extract<23:16>(v6765)
  t480 = extract<15:8>(v6765)
  t481 = extract<63:56>(v6867)
  t482 = extract<55:48>(v6867)
  t483 = extract<47:40>(v6867)
  t484 = extract<39:32>(v6867)
  t485 = extract<31:24>(v6867)
  t486 = extract<23:16>(v6867)
  t487 = extract<15:8>(v6867)
  t488 = extract<63:56>(v6854)
  t489 = extract<55:48>(v6854)
  t490 = extract<47:40>(v6854)
  t491 = extract<39:32>(v6854)
  t492 = extract<31:24>(v6854)
  t493 = extract<23:16>(v6854)
  t494 = extract<15:8>(v6854)
  t495 = extract<63:56>(v6911)
  t496 = extract<55:48>(v6911)
  t497 = extract<47:40>(v6911)
  t498 = extract<39:32>(v6911)
  t499 = extract<31:24>(v6911)
  t500 = extract<23:16>(v6911)
  t501 = extract<15:8>(v6911)
  t502 = (0x31af7fb6 | extract<31:0>(v6932))
  t503 = extract<31:0>((v6250 + v6932))
  t504 = (v6942 - v6934)
  t505 = extract<31:0>(v6932)
  t506 = (v6980 & 0x7ffffff)
  t507 = (v6942 & 0x7ffffff)
  t508 = (v6947 & 0x7ffffff)
  t509 = extract<31:0>(v7007)
  t510 = (v7014 & 0x7ffffff)
  t511 = extract<31:0>((v7027 + v7007))
  t512 = (extract<31:0>(v7007) | 0x168b62e6)
  t513 = (v6983 - v6991)
  t514 = (v6999 - v6991)
  t515 = (v7034 + extract<31:0>(v7060))
  t516 = (v7096 & 0x7ffffff)
  t517 = (v7096 - v7037)
  t518 = (v7115 - extract<31:0>(v7077))
  t519 = (0x7ffffff & v7124)
  t520 = (0x1e2 | extract<31:0>(v7164))
  t521 = (v7017 - v7107)
  t522 = (0x168b62e6 + extract<31:0>(v7060))
  t523 = (v7198 & 0x7ffffff)
  t524 = (extract<31:0>(v7221) & extract<31:0>(v7060))
  t525 = (v7223 | extract<31:0>(v7196))
  t526 = (v7133 - v7107)
  t527 = extract<63:56>(v7256)
  t528 = extract<55:48>(v7256)
  t529 = extract<47:40>(v7256)
  t530 = extract<39:32>(v7256)
  t531 = extract<31:24>(v7256)
  t532 = extract<23:16>(v7256)
  t533 = extract<15:8>(v7256)
  t534 = extract<63:56>(v6672)
  t535 = extract<55:48>(v6672)
  t536 = extract<47:40>(v6672)
  t537 = extract<39:32>(v6672)
  t538 = extract<31:24>(v6672)
  t539 = extract<23:16>(v6672)
  t540 = extract<15:8>(v6672)
  t541 = extract<63:56>(v7280)
  t542 = extract<55:48>(v7280)
  t543 = extract<47:40>(v7280)
  t544 = extract<39:32>(v7280)
  t545 = extract<31:24>(v7280)
  t546 = extract<23:16>(v7280)
  t547 = extract<15:8>(v7280)
  t548 = extract<63:56>(v7293)
  t549 = extract<55:48>(v7293)
  t550 = extract<47:40>(v7293)
  t551 = extract<39:32>(v7293)
  t552 = extract<31:24>(v7293)
  t553 = extract<23:16>(v7293)
  t554 = extract<15:8>(v7293)
  t555 = extract<63:56>(v6970)
  t556 = extract<55:48>(v6970)
  t557 = extract<47:40>(v6970)
  t558 = extract<39:32>(v6970)
  t559 = extract<31:24>(v6970)
  t560 = extract<23:16>(v6970)
  t561 = extract<15:8>(v6970)
  t562 = extract<63:56>(v7317)
  t563 = extract<55:48>(v7317)
  t564 = extract<47:40>(v7317)
  t565 = extract<39:32>(v7317)
  t566 = extract<31:24>(v7317)
  t567 = extract<23:16>(v7317)
  t568 = extract<15:8>(v7317)
  t569 = (v7037 + extract<31:0>(v7077))
  t570 = -(v7334)
  t571 = (v7343 & 0x7ffffff)
  t572 = (extract<31:0>(v7366) & extract<31:0>(v7077))
  t573 = (v7368 | extract<31:0>(v7332))
  t574 = (v7376 + v7173)
  t575 = (0x1e2 + extract<31:0>(v7164))
  t576 = (v7393 + v7231)
  t577 = (v7402 - v7384)
  t578 = extract<63:56>(v7528)
  t579 = extract<55:48>(v7528)
  t580 = extract<47:40>(v7528)
  t581 = extract<39:32>(v7528)
  t582 = extract<31:24>(v7528)
  t583 = extract<23:16>(v7528)
  t584 = extract<15:8>(v7528)
  t585 = (extract<31:0>(v7574) * 0xe923e673)
  t586 = extract<63:56>(v7595)
  t587 = extract<55:48>(v7595)
  t588 = extract<47:40>(v7595)
  t589 = extract<39:32>(v7595)
  t590 = extract<31:24>(v7576)
  t591 = extract<23:16>(v7576)
  t592 = extract<15:8>(v7576)
  t593 = extract<63:56>(v7614)
  t594 = extract<55:48>(v7614)
  t595 = extract<47:40>(v7614)
  t596 = extract<39:32>(v7614)
  t597 = extract<31:24>(v7614)
  t598 = extract<23:16>(v7614)
  t599 = extract<15:8>(v7614)
  t600 = extract<63:56>(v7675)
  t601 = extract<55:48>(v7675)
  t602 = extract<47:40>(v7675)
  t603 = extract<39:32>(v7675)
  t604 = extract<31:24>(v7675)
  t605 = extract<23:16>(v7675)
  t606 = extract<15:8>(v7675)
  t607 = extract<63:56>(v7665)
  t608 = extract<55:48>(v7665)
  t609 = extract<47:40>(v7665)
  t610 = extract<39:32>(v7665)
  t611 = extract<31:24>(v7665)
  t612 = extract<23:16>(v7665)
  t613 = extract<15:8>(v7665)
  t614 = extract<63:56>(v7709)
  t615 = extract<55:48>(v7709)
  t616 = extract<47:40>(v7709)
  t617 = extract<39:32>(v7709)
  t618 = extract<31:24>(v7709)
  t619 = extract<23:16>(v7709)
  t620 = extract<15:8>(v7709)
  t621 = extract<63:56>(v7753)
  t622 = extract<55:48>(v7753)
  t623 = extract<47:40>(v7753)
  t624 = extract<39:32>(v7753)
  t625 = extract<31:24>(v7753)
  t626 = extract<23:16>(v7753)
  t627 = extract<15:8>(v7753)
  t628 = extract<63:56>((v6315 - v7866))
  t629 = extract<55:48>((v6315 - v7866))
  t630 = extract<47:40>((v6315 - v7866))
  t631 = extract<39:32>((v6315 - v7866))
  t632 = extract<31:24>((v6315 - v7866))
  t633 = extract<23:16>((v6315 - v7866))
  t634 = extract<15:8>((v6315 - v7866))
  t635 = extract<63:56>(v7941)
  t636 = extract<55:48>(v7941)
  t637 = extract<47:40>(v7941)
  t638 = extract<39:32>(v7941)
  t639 = extract<31:24>(v7941)
  t640 = extract<23:16>(v7941)
  t641 = extract<15:8>(v7941)
  t642 = extract<63:56>(v8035)
  t643 = extract<55:48>(v8035)
  t644 = extract<47:40>(v8035)
  t645 = extract<39:32>(v8035)
  t646 = extract<31:24>(v8035)
  t647 = extract<23:16>(v8035)
  t648 = extract<15:8>(v8035)
  t649 = extract<63:56>(v8050)
  t650 = extract<55:48>(v8050)
  t651 = extract<47:40>(v8050)
  t652 = extract<39:32>(v8050)
  t653 = extract<31:24>(v8050)
  t654 = extract<23:16>(v8050)
  t655 = extract<15:8>(v8050)
  t656 = extract<63:56>(v8146)
  t657 = extract<55:48>(v8146)
  t658 = extract<47:40>(v8146)
  t659 = extract<39:32>(v8146)
  t660 = extract<31:24>(v8146)
  t661 = extract<23:16>(v8146)
  t662 = extract<15:8>(v8146)
  t663 = extract<63:56>(v8217)
  t664 = extract<55:48>(v8217)
  t665 = extract<47:40>(v8217)
  t666 = extract<39:32>(v8217)
  t667 = extract<31:24>(v8217)
  t668 = extract<23:16>(v8217)
  t669 = extract<15:8>(v8217)
  t670 = extract<63:56>(v8254)
  t671 = extract<55:48>(v8254)
  t672 = extract<47:40>(v8254)
  t673 = extract<39:32>(v8254)
  t674 = extract<31:24>(v8254)
  t675 = extract<23:16>(v8254)
  t676 = extract<15:8>(v8254)
  t677 = extract<63:56>(v8287)
  t678 = extract<55:48>(v8287)
  t679 = extract<47:40>(v8287)
  t680 = extract<39:32>(v8287)
  t681 = extract<31:24>(v8287)
  t682 = extract<23:16>(v8287)
  t683 = extract<15:8>(v8287)
  t684 = extract<63:56>(v8322)
  t685 = extract<55:48>(v8322)
  t686 = extract<47:40>(v8322)
  t687 = extract<39:32>(v8322)
  t688 = extract<31:24>(v8322)
  t689 = extract<23:16>(v8322)
  t690 = extract<15:8>(v8322)
  t691 = extract<63:56>(v8385)
  t692 = extract<55:48>(v8385)
  t693 = extract<47:40>(v8385)
  t694 = extract<39:32>(v8385)
  t695 = extract<31:24>(v8385)
  t696 = extract<23:16>(v8385)
  t697 = extract<15:8>(v8385)
  t698 = extract<63:56>(v8448)
  t699 = extract<55:48>(v8448)
  t700 = extract<47:40>(v8448)
  t701 = extract<39:32>(v8448)
  t702 = extract<31:24>(v8448)
  t703 = extract<23:16>(v8448)
  t704 = extract<15:8>(v8448)
  t705 = extract<63:56>(v8539)
  t706 = extract<55:48>(v8539)
  t707 = extract<47:40>(v8539)
  t708 = extract<39:32>(v8539)
  t709 = extract<31:24>(v8539)
  t710 = extract<23:16>(v8539)
  t711 = extract<15:8>(v8539)
  t712 = extract<7:0>(v8849)
  t713 = (0x2 * extract<7:0>(v8849))
  t714 = (0x3 * extract<7:0>(v8849))
  t715 = (0x4 * extract<7:0>(v8849))
  t716 = (0x5 * extract<7:0>(v8849))
  t717 = (0x6 * extract<7:0>(v8849))
  t718 = (0x7 * extract<7:0>(v8849))
  t719 = (0x8 * extract<7:0>(v8849))
  t720 = (0x9 * extract<7:0>(v8849))
  t721 = (0xa * extract<7:0>(v8849))
  t722 = (0xb * extract<7:0>(v8849))
  t723 = (0xc * extract<7:0>(v8849))
  t724 = (0xd * extract<7:0>(v8849))
  t725 = (0xe * extract<7:0>(v8849))
  t726 = (0xf * extract<7:0>(v8849))
  t727 = (0x10 * extract<7:0>(v8849))
  t728 = (0x11 * extract<7:0>(v8849))
  t729 = (0x12 * extract<7:0>(v8849))
  t730 = (0x13 * extract<7:0>(v8849))
  t731 = (0x14 * extract<7:0>(v8849))
  t732 = (0x15 * extract<7:0>(v8849))
  t733 = (0x16 * extract<7:0>(v8849))
  t734 = (0x17 * extract<7:0>(v8849))
  t735 = (0x18 * extract<7:0>(v8849))
  t736 = (0x19 * extract<7:0>(v8849))
  t737 = (0x1a * extract<7:0>(v8849))
  t738 = (0x1b * extract<7:0>(v8849))
  t739 = (0x1c * extract<7:0>(v8849))
  t740 = (0x1d * extract<7:0>(v8849))
  t741 = (0x1e * extract<7:0>(v8849))
  t742 = (0x1f * extract<7:0>(v8849))
  t743 = (0x20 * extract<7:0>(v8849))
  t744 = (0x21 * extract<7:0>(v8849))
  t745 = (0x22 * extract<7:0>(v8849))
  t746 = (0x23 * extract<7:0>(v8849))
  t747 = (0x24 * extract<7:0>(v8849))
  t748 = (0x25 * extract<7:0>(v8849))
  t749 = (0x26 * extract<7:0>(v8849))
  t750 = (0x27 * extract<7:0>(v8849))
  t751 = (0x28 * extract<7:0>(v8849))
  t752 = (0x29 * extract<7:0>(v8849))
  t753 = (0x2a * extract<7:0>(v8849))
  t754 = (0x2b * extract<7:0>(v8849))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142904664: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb4f4d: mov rbp, rsp
    rbp = v2770;

    // 0x140bb4f57: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bb4f62: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140bb4f9d: mov r13, rdi
    r13 = v2852;

    // 0x140bb4fa0: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bb4fc1: mov r15, rsi
    r15 = v2833;

    // 0x140bb4fce: mov rcx, rsi
    rcx = v2885;

    // 0x140bb4fd4: mov rdi, rcx
    rdi = v2889;

    // 0x140bb4fe7: imul r8, rax
    r8 = v2909;

    // 0x140bb500b: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140bb5014: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140bb5026: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140bb5032: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140bb503e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140bb5046: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140bb5055: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140bb505d: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x140bb506c: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140bb507b: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140bb508a: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140bb5099: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140bb50a5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140bb50cf: mov rdi, rcx
    rdi = v2889;

    // 0x140bb50e2: imul r8, rax
    r8 = v3150;

    // 0x140bb50f6: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb510e: mov rdi, rcx
    rdi = v2889;

    // 0x140bb5121: imul r8, rax
    r8 = v3214;

    // 0x140bb5135: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb514d: mov rdi, rcx
    rdi = v2889;

    // 0x140bb5160: imul r8, rax
    r8 = v3278;

    // 0x140bb5174: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb518c: mov rdi, rcx
    rdi = v2889;

    // 0x140bb519f: imul r8, rax
    r8 = v3342;

    // 0x140bb51b3: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb51cb: mov rdi, rcx
    rdi = v2889;

    // 0x140bb51de: imul r8, rax
    r8 = v3406;

    // 0x140bb51f2: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb520a: mov rdi, rcx
    rdi = v2889;

    // 0x140bb521d: imul r8, rax
    r8 = v3470;

    // 0x140bb5231: mov rdi, r11
    rdi = v3038;

    // 0x140bb5234: imul rdi, rax
    rdi = t1;

    // 0x140bb5242: add rdi, qword ptr [rax + rdx]
    rdi = t2;

    // 0x140bb525a: mov rax, rbx
    rax = v2856;

    // 0x140bb5287: imul rdi, r13
    rdi = v3584;

    // 0x140bb528e: mov rdx, rsi
    rdx = v3596;

    // 0x140bb52b5: imul r8, r15
    r8 = v3624;

    // 0x140bb52f1: imul rax, r13
    rax = v3729;

    // 0x140bb530e: imul rdx, r15
    rdx = v3770;

    // 0x140bb5336: imul rax, r13
    rax = v3836;

    // 0x140bb534c: mov rdi, rdx
    rdi = v3865;

    // 0x140bb5380: imul rdx, rdi
    rdx = v3918;

    // 0x140bb5393: mov r13, r14
    r13 = v3036;

    // 0x140bb539a: mov r9, r14
    r9 = v3036;

    // 0x140bb53d2: add r14, rax
    r14 = v4045;

    // 0x140bb53e3: mov rdx, r12
    rdx = v4079;

    // 0x140bb53ea: add rdx, r14
    rdx = v4060;

    // 0x140bb5427: mov r8, r10
    r8 = v4109;

    // 0x140bb5499: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4023;

    // 0x140bb54a1: mov r13, qword ptr [rbp - 0x58]
    r13 = v3036;

    // 0x140bb54a5: mov rax, r13
    rax = v4381;

    // 0x140bb54b7: mov r8, r10
    r8 = v4109;

    // 0x140bb5522: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4005;

    // 0x140bb552d: mov rax, rcx
    rax = v4582;

    // 0x140bb554d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4622;

    // 0x140bb5566: mov r8, qword ptr [rbp - 8]
    r8 = v2982;

    // 0x140bb556a: mov rsi, r8
    rsi = v4665;

    // 0x140bb5574: mov rcx, rsi
    rcx = v4676;

    // 0x140bb557b: mov rdx, rsi
    rdx = v4676;

    // 0x140bb5592: mov rdi, r8
    rdi = v4665;

    // 0x140bb5595: mov r10, r8
    r10 = v4665;

    // 0x140bb559f: mov rcx, rdi
    rcx = v4725;

    // 0x140bb55a6: mov r8, rdi
    r8 = v4725;

    // 0x140bb55bb: mov r9, r8
    r9 = v4765;

    // 0x140bb55c8: mov rsi, r10
    rsi = v4716;

    // 0x140bb55d2: mov rcx, rsi
    rcx = v4782;

    // 0x140bb55d9: mov r8, rsi
    r8 = v4782;

    // 0x140bb5604: mov rsi, r10
    rsi = v4716;

    // 0x140bb560e: mov rcx, rsi
    rcx = v4849;

    // 0x140bb5615: mov r8, rsi
    r8 = v4849;

    // 0x140bb565f: mov r8, r10
    r8 = v4716;

    // 0x140bb5669: mov rcx, r8
    rcx = v4960;

    // 0x140bb5670: mov r9, r8
    r9 = v4960;

    // 0x140bb569b: mov r11, rcx
    r11 = v5021;

    // 0x140bb56ac: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3180;

    // 0x140bb56b3: mov rdx, r10
    rdx = v5043;

    // 0x140bb56bd: mov rcx, rdx
    rcx = v5054;

    // 0x140bb56c4: mov r8, rdx
    r8 = v5054;

    // 0x140bb56db: mov r9, r10
    r9 = v5043;

    // 0x140bb56e5: mov rcx, r9
    rcx = v5101;

    // 0x140bb56ec: mov rdx, r9
    rdx = v5101;

    // 0x140bb570e: mov rdi, r10
    rdi = v5043;

    // 0x140bb5711: mov rbx, r10
    rbx = v5043;

    // 0x140bb571b: mov rcx, rdi
    rcx = v5165;

    // 0x140bb5722: mov r9, rdi
    r9 = v5165;

    // 0x140bb5739: mov rdx, rcx
    rdx = v5196;

    // 0x140bb5762: mov r12, qword ptr [rbp - 0x98]
    r12 = v2805;

    // 0x140bb576c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2854;

    // 0x140bb5781: sub r10, rsi
    r10 = v5282;

    // 0x140bb5784: imul r10, rax
    r10 = v5284;

    // 0x140bb5788: mov rax, rdx
    rax = v5203;

    // 0x140bb579b: mov rdi, rbx
    rdi = v5156;

    // 0x140bb57a5: mov rcx, rdi
    rcx = v5318;

    // 0x140bb57ac: mov r9, rdi
    r9 = v5318;

    // 0x140bb57bd: mov rdx, r11
    rdx = v5262;

    // 0x140bb57e6: mov rdx, rcx
    rdx = v5400;

    // 0x140bb57f7: mov rdi, rbx
    rdi = v5156;

    // 0x140bb5801: mov rcx, rdi
    rcx = v5431;

    // 0x140bb5808: mov r11, rdi
    r11 = v5431;

    // 0x140bb5823: add r10, rsi
    r10 = v5292;

    // 0x140bb5826: mov rax, r11
    rax = v5471;

    // 0x140bb5847: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2995;

    // 0x140bb584e: mov rdi, r9
    rdi = v5523;

    // 0x140bb5851: xor rdi, rax
    rdi = t3;

    // 0x140bb5854: imul rdi, rax
    rdi = t4;

    // 0x140bb5858: mov rcx, rdi
    rcx = v5534;

    // 0x140bb585b: shr rcx, 0x3c
    rcx = t5;

    // 0x140bb585f: mov rsi, rdi
    rsi = v5534;

    // 0x140bb5862: shr rsi, 0x20
    rsi = t6;

    // 0x140bb5866: shr rsi, cl
    rsi = t7;

    // 0x140bb5869: add r15, r10
    r15 = v5489;

    // 0x140bb586c: xor rsi, rdi
    rsi = t8;

    // 0x140bb586f: imul rsi, rax
    rsi = t9;

    // 0x140bb587d: mov r8, r9
    r8 = v5523;

    // 0x140bb5880: xor r8, rdi
    r8 = t10;

    // 0x140bb5883: imul r8, rdi
    r8 = t11;

    // 0x140bb5887: mov rcx, r8
    rcx = v5593;

    // 0x140bb588a: shr rcx, 0x3c
    rcx = t12;

    // 0x140bb588e: mov rax, r8
    rax = v5593;

    // 0x140bb5891: shr rax, 0x20
    rax = t13;

    // 0x140bb5895: shr rax, cl
    rax = t14;

    // 0x140bb5898: xor rax, r8
    rax = t15;

    // 0x140bb589b: imul rax, rdi
    rax = t16;

    // 0x140bb589f: xor rsi, rax
    rsi = t17;

    // 0x140bb58ac: xor rdi, rsi
    rdi = t18;

    // 0x140bb58b9: mov r8, r9
    r8 = v5523;

    // 0x140bb58bc: mov r10, r9
    r10 = v5523;

    // 0x140bb58bf: xor r8, rsi
    r8 = t19;

    // 0x140bb58c2: imul r8, rsi
    r8 = t20;

    // 0x140bb58c6: mov rcx, r8
    rcx = v5662;

    // 0x140bb58c9: shr rcx, 0x3c
    rcx = t21;

    // 0x140bb58cd: mov r9, r8
    r9 = v5662;

    // 0x140bb58d0: shr r9, 0x20
    r9 = t22;

    // 0x140bb58d4: shr r9, cl
    r9 = t23;

    // 0x140bb58d7: xor r9, r8
    r9 = t24;

    // 0x140bb58da: imul r9, rsi
    r9 = t25;

    // 0x140bb58de: xor r9, rax
    r9 = t26;

    // 0x140bb58eb: xor rcx, r9
    rcx = t27;

    // 0x140bb58f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2881;

    // 0x140bb590b: imul r8, rsi
    r8 = v5731;

    // 0x140bb590f: mov r9, r8
    r9 = v5752;

    // 0x140bb591e: or rcx, rdi
    rcx = t28;

    // 0x140bb5921: sete bl
    rbx = t29;

    // 0x140bb592e: mov r8, r10
    r8 = v5653;

    // 0x140bb5931: xor r8, rdi
    r8 = t30;

    // 0x140bb5934: imul r8, rdi
    r8 = t31;

    // 0x140bb5938: mov rcx, r8
    rcx = v5805;

    // 0x140bb593b: shr rcx, 0x3c
    rcx = t32;

    // 0x140bb593f: mov r10, r8
    r10 = v5805;

    // 0x140bb5942: shr r10, 0x20
    r10 = t33;

    // 0x140bb5946: shr r10, cl
    r10 = t34;

    // 0x140bb5949: xor r10, r8
    r10 = t35;

    // 0x140bb594c: imul r10, rdi
    r10 = t36;

    // 0x140bb5950: xor r10, rax
    r10 = t37;

    // 0x140bb5962: sete cl
    rcx = t38;

    // 0x140bb5965: and ecx, ebx
    rcx = t39;

    // 0x140bb5967: or ecx, esi
    rcx = t39;

    // 0x140bb5969: and ecx, edx
    rcx = t40;

    // 0x140bb5980: imul rbx, rcx
    rbx = t41;

    // 0x140bb5984: add rax, rbx
    rax = t42;

    // 0x140bb5991: mov r13, qword ptr [rbp - 0x38]
    r13 = v3008;

    // 0x140bb5995: mov r10, r13
    r10 = v5931;

    // 0x140bb5998: xor r10, r8
    r10 = t43;

    // 0x140bb599b: imul r10, r8
    r10 = t44;

    // 0x140bb599f: mov rcx, r10
    rcx = v5942;

    // 0x140bb59a2: shr rcx, 0x3c
    rcx = t45;

    // 0x140bb59a6: mov rdi, r10
    rdi = v5942;

    // 0x140bb59a9: shr rdi, 0x20
    rdi = t46;

    // 0x140bb59ad: shr rdi, cl
    rdi = t47;

    // 0x140bb59ba: sub r9, rax
    r9 = t48;

    // 0x140bb59bd: xor rdi, r10
    rdi = t49;

    // 0x140bb59c0: imul rdi, r8
    rdi = t50;

    // 0x140bb59ce: mov r10, r13
    r10 = v5931;

    // 0x140bb59d1: xor r10, rax
    r10 = t51;

    // 0x140bb59d4: imul r10, rax
    r10 = t52;

    // 0x140bb59d8: mov rcx, r10
    rcx = v6003;

    // 0x140bb59db: shr rcx, 0x3c
    rcx = t53;

    // 0x140bb59df: mov r8, r10
    r8 = v6003;

    // 0x140bb59e2: shr r8, 0x20
    r8 = t54;

    // 0x140bb59e6: shr r8, cl
    r8 = t55;

    // 0x140bb59e9: xor r8, r10
    r8 = t56;

    // 0x140bb59ec: imul r8, rax
    r8 = t57;

    // 0x140bb59f0: xor rdi, r8
    rdi = t58;

    // 0x140bb59fd: xor rax, rdi
    rax = t59;

    // 0x140bb5a0a: mov r11, r13
    r11 = v5931;

    // 0x140bb5a0d: xor r11, r10
    r11 = t60;

    // 0x140bb5a10: imul r11, r10
    r11 = t61;

    // 0x140bb5a14: mov rcx, r11
    rcx = v6070;

    // 0x140bb5a17: shr rcx, 0x3c
    rcx = t62;

    // 0x140bb5a1b: mov rdi, r11
    rdi = v6070;

    // 0x140bb5a1e: shr rdi, 0x20
    rdi = t63;

    // 0x140bb5a22: shr rdi, cl
    rdi = t64;

    // 0x140bb5a25: xor rdi, r11
    rdi = t65;

    // 0x140bb5a28: imul rdi, r10
    rdi = t66;

    // 0x140bb5a2c: xor rdi, r8
    rdi = t67;

    // 0x140bb5a39: mov r11, r13
    r11 = v5931;

    // 0x140bb5a3c: xor r11, r10
    r11 = t68;

    // 0x140bb5a3f: imul r11, r10
    r11 = t69;

    // 0x140bb5a43: mov rcx, r11
    rcx = v6128;

    // 0x140bb5a46: shr rcx, 0x3c
    rcx = t70;

    // 0x140bb5a4a: mov r14, r11
    r14 = v6128;

    // 0x140bb5a4d: shr r14, 0x20
    r14 = t71;

    // 0x140bb5a51: shr r14, cl
    r14 = t72;

    // 0x140bb5a5e: xor rcx, rdi
    rcx = t73;

    // 0x140bb5a61: or rcx, rax
    rcx = t74;

    // 0x140bb5a64: xor r14, r11
    r14 = t75;

    // 0x140bb5a67: imul r14, r10
    r14 = t76;

    // 0x140bb5a6b: xor r14, r8
    r14 = t77;

    // 0x140bb5a78: xor rax, r14
    rax = t78;

    // 0x140bb5a7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3865;

    // 0x140bb5a81: mov r10, r12
    r10 = v5258;

    // 0x140bb5a8b: imul r9, rdi
    r9 = v5973;

    // 0x140bb5a8f: mov r14, rdi
    r14 = v6213;

    // 0x140bb5a9b: or rax, rcx
    rax = t79;

    // 0x140bb5aa8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3674;

    // 0x140bb5aac: mov r12, qword ptr [rax + rcx]
    r12 = v2948;

    // 0x140bb5ab0: sete dil
    rdi = t80;

    // 0x140bb5ab4: mov r11, rdi
    r11 = v6252;

    // 0x140bb5ac1: mov rax, r13
    rax = v5931;

    // 0x140bb5ac4: xor rax, rsi
    rax = t81;

    // 0x140bb5ac7: imul rax, rsi
    rax = t82;

    // 0x140bb5acb: mov rcx, rax
    rcx = v6267;

    // 0x140bb5ace: shr rcx, 0x3c
    rcx = t83;

    // 0x140bb5ad2: mov rdi, rax
    rdi = v6267;

    // 0x140bb5ad5: shr rdi, 0x20
    rdi = t84;

    // 0x140bb5ad9: shr rdi, cl
    rdi = t85;

    // 0x140bb5adc: and r11d, edx
    r11 = t86;

    // 0x140bb5adf: xor rdi, rax
    rdi = t87;

    // 0x140bb5ae2: imul rdi, rsi
    rdi = t88;

    // 0x140bb5ae6: xor rdi, r8
    rdi = t89;

    // 0x140bb5aed: sub rdi, r15
    rdi = t90;

    // 0x140bb5af0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5752;

    // 0x140bb5af4: sub rdi, rdx
    rdi = t91;

    // 0x140bb5af7: sub rdi, rbx
    rdi = t92;

    // 0x140bb5afa: sub rdi, r9
    rdi = t93;

    // 0x140bb5b07: add rcx, rdi
    rcx = t94;

    // 0x140bb5b14: add r15, rbx
    r15 = t95;

    // 0x140bb5b17: add r15, r9
    r15 = t96;

    // 0x140bb5b24: add rax, r15
    rax = t97;

    // 0x140bb5b27: imul rcx, r11
    rcx = t98;

    // 0x140bb5b2b: mov rdx, r11
    rdx = v6297;

    // 0x140bb5b35: add rax, rcx
    rax = t99;

    // 0x140bb5b3c: mov rdi, r10
    rdi = v6204;

    // 0x140bb5b47: mov rax, r12
    rax = v6250;

    // 0x140bb5b57: mov r10, qword ptr [rbp - 0x50]
    r10 = v2956;

    // 0x140bb5b5b: imul rsi, r10
    rsi = t100;

    // 0x140bb5b5f: sub rsi, rax
    rsi = t101;

    // 0x140bb5b62: mov r9, qword ptr [rbp - 0x30]
    r9 = v5400;

    // 0x140bb5b66: mov rcx, r9
    rcx = v6499;

    // 0x140bb5b69: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5264;

    // 0x140bb5b6d: or rcx, rbx
    rcx = v6503;

    // 0x140bb5b74: imul rsi, rcx
    rsi = v6491;

    // 0x140bb5b78: add rsi, rax
    rsi = t102;

    // 0x140bb5b88: mov rcx, rdi
    rcx = v6455;

    // 0x140bb5b8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3021;

    // 0x140bb5b92: sub rdi, rsi
    rdi = t103;

    // 0x140bb5b95: add rdi, rax
    rdi = t104;

    // 0x140bb5ba2: imul rax, r10
    rax = t105;

    // 0x140bb5ba6: sub r10, rsi
    r10 = t106;

    // 0x140bb5ba9: mov r15, qword ptr [rbp - 0x20]
    r15 = v5739;

    // 0x140bb5bad: imul r10, r15
    r10 = v6570;

    // 0x140bb5bb1: sub rax, rsi
    rax = t107;

    // 0x140bb5bb4: sub rax, r10
    rax = t108;

    // 0x140bb5bb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v5887;

    // 0x140bb5bbb: imul rax, r11
    rax = t109;

    // 0x140bb5bbf: sub rdi, r10
    rdi = t110;

    // 0x140bb5bc2: sub rdi, rax
    rdi = t111;

    // 0x140bb5bcf: add r8, rdi
    r8 = t112;

    // 0x140bb5bd2: add r10, rsi
    r10 = t113;

    // 0x140bb5bd5: add r10, rax
    r10 = t114;

    // 0x140bb5bd8: or rdx, r14
    rdx = t115;

    // 0x140bb5bdb: imul r8, rdx
    r8 = t116;

    // 0x140bb5bdf: mov rdi, rdx
    rdi = v6648;

    // 0x140bb5be6: add r10, r8
    r10 = t117;

    // 0x140bb5be9: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5376;

    // 0x140bb5bf8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3077;

    // 0x140bb5bff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2969;

    // 0x140bb5c03: sub rsi, rcx
    rsi = t118;

    // 0x140bb5c06: mov rdx, rbx
    rdx = v6503;

    // 0x140bb5c10: mov rbx, rdi
    rbx = v6659;

    // 0x140bb5c13: or rbx, r11
    rbx = t119;

    // 0x140bb5c16: mov rdi, rbx
    rdi = v6727;

    // 0x140bb5c19: or rdi, rdx
    rdi = t120;

    // 0x140bb5c1c: or rdi, r9
    rdi = v6736;

    // 0x140bb5c23: imul rsi, rdi
    rsi = t121;

    // 0x140bb5c27: add rsi, rcx
    rsi = t122;

    // 0x140bb5c2e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3436;

    // 0x140bb5c35: mov r9, qword ptr [rbp - 8]
    r9 = v2982;

    // 0x140bb5c3c: mov cl, byte ptr [rbp - 0x88]
    rcx = t123;

    // 0x140bb5c55: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3798;

    // 0x140bb5c59: mov rdx, qword ptr [rdx + rdi]
    rdx = v2948;

    // 0x140bb5c68: or rbx, r15
    rbx = t124;

    // 0x140bb5c6e: or rbx, rax
    rbx = v6845;

    // 0x140bb5c71: mov rax, r9
    rax = v6788;

    // 0x140bb5c74: imul rax, rbx
    rax = t125;

    // 0x140bb5c78: add rax, rsi
    rax = t126;

    // 0x140bb5c7f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3372;

    // 0x140bb5c86: sub r13, rcx
    r13 = t127;

    // 0x140bb5c89: imul r13, rbx
    r13 = t128;

    // 0x140bb5c94: add r13, rcx
    r13 = t129;

    // 0x140bb5c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3090;

    // 0x140bb5ca2: or esi, r8d
    rsi = t130;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    rdx = t131;

    // 0x140bb5ca9: mov eax, edx
    rax = t131;

    // 0x140bb5cab: sub edx, esi
    rdx = t132;

    // 0x140bb5cad: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2995;

    // 0x140bb5cb4: sub rsi, r12
    rsi = t133;

    // 0x140bb5cb7: imul rsi, rbx
    rsi = t134;

    // 0x140bb5cbb: add rsi, r12
    rsi = t135;

    // 0x140bb5cc4: mov r11d, r8d
    r11 = t136;

    // 0x140bb5cc7: and r11d, r9d
    r11 = t137;

    // 0x140bb5cca: and eax, r9d
    rax = t138;

    // 0x140bb5ccd: and edx, r9d
    rdx = t139;

    // 0x140bb5cd0: shr r8, 0x1b
    r8 = t140;

    // 0x140bb5cd4: mov ebx, r8d
    rbx = t141;

    // 0x140bb5cd7: and ebx, r9d
    rbx = t142;

    // 0x140bb5cda: mov r14, r12
    r14 = v6250;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    rdi = t143;

    // 0x140bb5ce5: or r8d, r14d
    r8 = t144;

    // 0x140bb5cee: seta r15b
    r15 = t145;

    // 0x140bb5cf7: seta r11b
    r11 = t146;

    // 0x140bb5d05: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3946;

    // 0x140bb5d0c: mov r13, qword ptr [rbp - 0x110]
    r13 = v4644;

    // 0x140bb5d17: add edi, r15d
    rdi = t147;

    // 0x140bb5d1a: mov ecx, edi
    rcx = t147;

    // 0x140bb5d1c: and ecx, r9d
    rcx = t148;

    // 0x140bb5d1f: sub edi, r8d
    rdi = t149;

    // 0x140bb5d22: sub edi, r11d
    rdi = t150;

    // 0x140bb5d25: and r9d, edi
    r9 = t151;

    // 0x140bb5d28: shl rdi, 0x1b
    rdi = t152;

    // 0x140bb5d2c: or rdx, rdi
    rdx = t153;

    // 0x140bb5d33: mov r13, qword ptr [rbp - 0x48]
    r13 = v3090;

    // 0x140bb5d37: shr r13, 0x36
    r13 = t154;

    // 0x140bb5d3e: or edi, r13d
    rdi = t155;

    // 0x140bb5d45: seta al
    rax = t156;

    // 0x140bb5d48: add r14d, r15d
    r14 = t157;

    // 0x140bb5d54: sete bl
    rbx = t158;

    // 0x140bb5d57: and ebx, r15d
    rbx = t159;

    // 0x140bb5d5a: or ebx, eax
    rbx = t160;

    // 0x140bb5d61: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x140bb5d68: mov r9, qword ptr [rbp - 0x18]
    r9 = v6436;

    // 0x140bb5d73: mov r9, qword ptr [rbp - 0x40]
    r9 = v6765;

    // 0x140bb5d7b: mov r9, qword ptr [rbp - 8]
    r9 = v6867;

    // 0x140bb5d87: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6911;

    // 0x140bb5d92: mov r9, rcx
    r9 = v7254;

    // 0x140bb5d95: seta al
    rax = t161;

    // 0x140bb5d98: add r8d, r11d
    r8 = t162;

    // 0x140bb5d9b: neg r8d
    r8 = t163;

    // 0x140bb5da7: sete cl
    rcx = t164;

    // 0x140bb5daa: and ecx, r11d
    rcx = t165;

    // 0x140bb5dad: or ecx, eax
    rcx = t166;

    // 0x140bb5daf: add ecx, edi
    rcx = t167;

    // 0x140bb5db1: add r12d, r13d
    r12 = t168;

    // 0x140bb5db4: add r12d, ebx
    r12 = t169;

    // 0x140bb5db7: sub r12d, ecx
    r12 = t170;

    // 0x140bb5dc4: and rcx, rdx
    rcx = t171;

    // 0x140bb5dc7: shl r12, 0x36
    r12 = t172;

    // 0x140bb5dcb: or rcx, r12
    rcx = t173;

    // 0x140bb5dce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6707;

    // 0x140bb5dd2: or rsi, qword ptr [rbp - 0x30]
    rsi = v7443;

    // 0x140bb5de0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3023;

    // 0x140bb5de7: imul rax, rdx
    rax = t174;

    // 0x140bb5deb: sub rdx, rcx
    rdx = t175;

    // 0x140bb5dee: imul rsi, rdx
    rsi = v7460;

    // 0x140bb5df2: sub rax, rcx
    rax = t176;

    // 0x140bb5df5: sub rax, rsi
    rax = t177;

    // 0x140bb5df8: sub rdx, rsi
    rdx = t178;

    // 0x140bb5dfb: add rsi, rcx
    rsi = t179;

    // 0x140bb5dfe: imul rax, qword ptr [rbp - 0x28]
    rax = t180;

    // 0x140bb5e03: add rsi, rax
    rsi = t181;

    // 0x140bb5e06: sub rdx, rax
    rdx = t182;

    // 0x140bb5e09: imul rdx, qword ptr [rbp - 0x50]
    rdx = t183;

    // 0x140bb5e0e: add rdx, rsi
    rdx = t184;

    // 0x140bb5e22: mov rax, qword ptr [rbp - 0x58]
    rax = v3036;

    // 0x140bb5e34: mov r11, rax
    r11 = v7549;

    // 0x140bb5e42: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3038;

    // 0x140bb5e49: imul eax, r9d, 0xe923e673
    rax = t185;

    // 0x140bb5e50: add rax, r11
    rax = v7577;

    // 0x140bb5e53: mov r14, qword ptr [rbp - 0x70]
    r14 = v6505;

    // 0x140bb5e57: imul rax, r14
    rax = v7581;

    // 0x140bb5e5b: add rdx, rax
    rdx = v7591;

    // 0x140bb5e62: sub rsi, rax
    rsi = t186;

    // 0x140bb5e69: sub r11, rax
    r11 = t186;

    // 0x140bb5e6c: add r11, qword ptr [rbp - 0x118]
    r11 = t187;

    // 0x140bb5e73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3308;

    // 0x140bb5e7a: sub rdx, rcx
    rdx = t188;

    // 0x140bb5e7d: imul rdx, r14
    rdx = v7651;

    // 0x140bb5e81: mov rsi, r14
    rsi = v7589;

    // 0x140bb5e84: add rdx, rcx
    rdx = t189;

    // 0x140bb5e87: mov rax, qword ptr [rbp - 0x48]
    rax = v3090;

    // 0x140bb5e8b: sub rax, rdx
    rax = t190;

    // 0x140bb5e99: mov rcx, rax
    rcx = v7675;

    // 0x140bb5e9c: mov r12, qword ptr [rbp - 0x20]
    r12 = v5739;

    // 0x140bb5ea0: imul rcx, r12
    rcx = v7705;

    // 0x140bb5eb2: mov r8, qword ptr [rbp - 0x98]
    r8 = v2805;

    // 0x140bb5ebc: sub rax, rdx
    rax = t191;

    // 0x140bb5ebf: sub rax, rcx
    rax = t192;

    // 0x140bb5ecc: add rcx, rax
    rcx = t193;

    // 0x140bb5edd: imul rbx, qword ptr [rbp - 0xe8]
    rbx = t194;

    // 0x140bb5ee5: mov rax, qword ptr [rbp - 0x80]
    rax = v6816;

    // 0x140bb5ee9: sub rbx, rax
    rbx = t195;

    // 0x140bb5eec: imul rbx, r14
    rbx = v7780;

    // 0x140bb5ef0: add rbx, rax
    rbx = t196;

    // 0x140bb5ef3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x140bb5efa: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4905;

    // 0x140bb5f3a: imul rdi, rsi
    rdi = v7827;

    // 0x140bb5f48: mov rax, rdx
    rax = v7891;

    // 0x140bb5f51: imul r14, r12
    r14 = v7909;

    // 0x140bb5f65: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3508;

    // 0x140bb5f6c: imul r10, rsi
    r10 = v7939;

    // 0x140bb5f89: add r13, r8
    r13 = v7951;

    // 0x140bb5f8c: imul r13, rsi
    r13 = v7953;

    // 0x140bb5f9d: imul rcx, r9
    rcx = t197;

    // 0x140bb5fa8: sub rcx, r10
    rcx = t198;

    // 0x140bb5fab: mov rsi, rcx
    rsi = v7989;

    // 0x140bb5fae: mov rdx, r12
    rdx = v7707;

    // 0x140bb5fb1: imul rsi, r12
    rsi = v7997;

    // 0x140bb5fbf: imul rax, r9
    rax = t199;

    // 0x140bb5fc3: sub rax, r10
    rax = t200;

    // 0x140bb5fc6: sub rax, rsi
    rax = t201;

    // 0x140bb5fc9: mov r10, qword ptr [rbp - 0x28]
    r10 = v5887;

    // 0x140bb5fcd: imul rax, r10
    rax = t202;

    // 0x140bb5fd1: mov r9, qword ptr [rbp - 8]
    r9 = v7753;

    // 0x140bb5fd5: imul r9, r10
    r9 = t203;

    // 0x140bb5fdd: imul r15, r10
    r15 = t204;

    // 0x140bb5ff8: imul r12, rdx
    r12 = v8075;

    // 0x140bb600c: imul r9, r10
    r9 = t205;

    // 0x140bb6010: or r10, rdx
    r10 = t206;

    // 0x140bb6013: mov r15, qword ptr [rbp - 0x58]
    r15 = v7614;

    // 0x140bb6017: imul r15, r10
    r15 = t207;

    // 0x140bb601b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7595;

    // 0x140bb601f: add rdx, r15
    rdx = t208;

    // 0x140bb6022: sub r11, r15
    r11 = t209;

    // 0x140bb6025: mov r15, qword ptr [rbp - 0x50]
    r15 = v6648;

    // 0x140bb6029: imul r11, r15
    r11 = t210;

    // 0x140bb602d: add r11, rdx
    r11 = t211;

    // 0x140bb6030: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2673;

    // 0x140bb6048: imul r11, qword ptr [rbp - 0xe0]
    r11 = t212;

    // 0x140bb6050: add r11, qword ptr [rbp - 0xb8]
    r11 = t213;

    // 0x140bb6057: add r11, rsi
    r11 = t214;

    // 0x140bb605a: sub rcx, rsi
    rcx = t215;

    // 0x140bb605d: add r11, rax
    r11 = t216;

    // 0x140bb6060: sub rcx, rax
    rcx = t217;

    // 0x140bb6063: imul rcx, r15
    rcx = t218;

    // 0x140bb6067: add rcx, r11
    rcx = t219;

    // 0x140bb606a: mov r11, rdx
    r11 = v8154;

    // 0x140bb607e: imul rax, qword ptr [rbp - 0x78]
    rax = t220;

    // 0x140bb608d: add rdx, rax
    rdx = t221;

    // 0x140bb6090: imul rdx, qword ptr [rbp - 0x158]
    rdx = t222;

    // 0x140bb609f: mov rax, qword ptr [rbp - 0x160]
    rax = v3064;

    // 0x140bb60a6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3244;

    // 0x140bb60ad: sub rax, rdx
    rax = t223;

    // 0x140bb60b0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6854;

    // 0x140bb60b7: imul rax, rcx
    rax = t224;

    // 0x140bb60bb: add rax, rdx
    rax = t225;

    // 0x140bb60c5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3077;

    // 0x140bb60cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3180;

    // 0x140bb60d3: sub rax, rdx
    rax = t226;

    // 0x140bb60d6: imul rax, rcx
    rax = t227;

    // 0x140bb60da: add rax, rdx
    rax = t228;

    // 0x140bb60e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7665;

    // 0x140bb60eb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7709;

    // 0x140bb60ef: add rcx, rdx
    rcx = t229;

    // 0x140bb60f2: mov rax, qword ptr [rbp - 0x48]
    rax = v7675;

    // 0x140bb60f6: sub rax, rdx
    rax = t230;

    // 0x140bb60f9: mov rdx, qword ptr [rbp - 8]
    rdx = v8035;

    // 0x140bb60fd: add rcx, rdx
    rcx = t231;

    // 0x140bb6100: sub rax, rdx
    rax = t232;

    // 0x140bb6103: imul rax, r15
    rax = t233;

    // 0x140bb6107: add rax, rcx
    rax = t234;

    // 0x140bb6111: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3103;

    // 0x140bb6118: sub rdx, rbx
    rdx = t235;

    // 0x140bb611b: imul rdx, r10
    rdx = t236;

    // 0x140bb611f: mov rax, qword ptr [rbp - 0xa8]
    rax = v2995;

    // 0x140bb6126: sub rax, rbx
    rax = t237;

    // 0x140bb6129: sub rax, rdx
    rax = t238;

    // 0x140bb612c: imul rax, r15
    rax = t239;

    // 0x140bb6130: add rdx, rbx
    rdx = t240;

    // 0x140bb6133: add rdx, rax
    rdx = t241;

    // 0x140bb613d: mov rax, qword ptr [rbp - 0x60]
    rax = t242;

    // 0x140bb6141: sub rax, r14
    rax = t243;

    // 0x140bb6144: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8050;

    // 0x140bb614b: sub rax, rdx
    rax = t244;

    // 0x140bb614e: mov rcx, rax
    rcx = v8479;

    // 0x140bb615b: add rax, rcx
    rax = t245;

    // 0x140bb6165: add rdi, rdx
    rdi = t246;

    // 0x140bb6172: add rdx, rdi
    rdx = t247;

    // 0x140bb6175: mov r10, qword ptr [rbp - 0x100]
    r10 = v6297;

    // 0x140bb617c: imul rax, r10
    rax = t248;

    // 0x140bb6180: add rdx, rax
    rdx = t249;

    // 0x140bb619b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x140bb61a2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3021;

    // 0x140bb61c9: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8599;

    // 0x140bb61fb: add rdx, rax
    rdx = v8581;

    // 0x140bb6214: sub r8, r9
    r8 = t250;

    // 0x140bb6221: add rdx, r8
    rdx = t251;

    // 0x140bb6224: imul rdx, qword ptr [rbp - 0x108]
    rdx = v8689;

    // 0x140bb622c: sub r8, rdx
    r8 = t252;

    // 0x140bb6239: add rsi, r8
    rsi = t253;

    // 0x140bb623c: imul rsi, r10
    rsi = t254;

    // 0x140bb6240: add rax, rcx
    rax = v8569;

    // 0x140bb6249: add rax, r9
    rax = t255;

    // 0x140bb624c: add rax, rdx
    rax = t256;

    // 0x140bb624f: add rax, qword ptr [rbp - 0x18]
    rax = t257;

    // 0x140bb625d: add rcx, rsi
    rcx = t258;

    // 0x140bb6260: add rcx, rax
    rcx = t259;

    // 0x140bb6263: mov r12, r11
    r12 = v8225;

    // 0x140bb626d: pop rbp
    rbp = v2057;

    // 0x1403b3ee6: mov rsp, r12
    rsp = v8789;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6672;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7280;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7293;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6970;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7317;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7528;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8146;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8217;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8254;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8287;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8322;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8385;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8448;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b3ef6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x1404168ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142904675: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142904686: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb4f4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb4f5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x3b;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x13;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140bb4f83: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67a0a58744e62638;

    // 0x140bb4f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa82b199f9825f19e;

    // 0x140bb4fb2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa82b199f9825f19d;

    // 0x140bb5010: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = v2956;

    // 0x140bb5019: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x140bb5022: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2982;

    // 0x140bb502b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v2995;

    // 0x140bb503a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x140bb504e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v3023;

    // 0x140bb5065: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t379;
    *(uint8_t*)0x7fff001fed56 = t380;
    *(uint8_t*)0x7fff001fed55 = t381;
    *(uint8_t*)0x7fff001fed54 = t382;
    *(uint8_t*)0x7fff001fed53 = t383;
    *(uint8_t*)0x7fff001fed52 = t384;
    *(uint8_t*)0x7fff001fed51 = t385;
    *(uint64_t*)0x7fff001fed50 = v3038;

    // 0x140bb5074: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t386;
    *(uint8_t*)0x7fff001fecde = t387;
    *(uint8_t*)0x7fff001fecdd = t388;
    *(uint8_t*)0x7fff001fecdc = t389;
    *(uint8_t*)0x7fff001fecdb = t390;
    *(uint8_t*)0x7fff001fecda = t391;
    *(uint8_t*)0x7fff001fecd9 = t392;
    *(uint64_t*)0x7fff001fecd8 = v3051;

    // 0x140bb5083: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t393;
    *(uint8_t*)0x7fff001fecd6 = t394;
    *(uint8_t*)0x7fff001fecd5 = t395;
    *(uint8_t*)0x7fff001fecd4 = t396;
    *(uint8_t*)0x7fff001fecd3 = t397;
    *(uint8_t*)0x7fff001fecd2 = t398;
    *(uint8_t*)0x7fff001fecd1 = t399;
    *(uint64_t*)0x7fff001fecd0 = v3064;

    // 0x140bb5092: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t400;
    *(uint8_t*)0x7fff001fed5e = t401;
    *(uint8_t*)0x7fff001fed5d = t402;
    *(uint8_t*)0x7fff001fed5c = t403;
    *(uint8_t*)0x7fff001fed5b = t404;
    *(uint8_t*)0x7fff001fed5a = t405;
    *(uint8_t*)0x7fff001fed59 = t406;
    *(uint64_t*)0x7fff001fed58 = v3077;

    // 0x140bb50a1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x140bb50ad: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t420;
    *(uint64_t*)0x7fff001fed48 = v3103;

    // 0x140bb50be: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001feccf = 0x78;
    *(uint8_t*)0x7fff001fecce = 0xb4;
    *(uint8_t*)0x7fff001feccd = 0x5b;
    *(uint8_t*)0x7fff001feccc = 0x17;
    *(uint8_t*)0x7fff001feccb = 0x31;
    *(uint8_t*)0x7fff001fecca = 0xaf;
    *(uint8_t*)0x7fff001fecc9 = 0x7f;
    *(uint64_t*)0x7fff001fecc8 = v2948;

    // 0x140bb50fa: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x78;
    *(uint8_t*)0x7fff001fed6e = 0xb4;
    *(uint8_t*)0x7fff001fed6d = 0x5b;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0x31;
    *(uint8_t*)0x7fff001fed6a = 0xaf;
    *(uint8_t*)0x7fff001fed69 = 0x7f;
    *(uint64_t*)0x7fff001fed68 = v3180;

    // 0x140bb5139: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x78;
    *(uint8_t*)0x7fff001fece6 = 0xb4;
    *(uint8_t*)0x7fff001fece5 = 0x5b;
    *(uint8_t*)0x7fff001fece4 = 0x17;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0xaf;
    *(uint8_t*)0x7fff001fece1 = 0x7f;
    *(uint64_t*)0x7fff001fece0 = v3244;

    // 0x140bb5178: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3308;

    // 0x140bb51b7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x78;
    *(uint8_t*)0x7fff001fecf6 = 0xb4;
    *(uint8_t*)0x7fff001fecf5 = 0x5b;
    *(uint8_t*)0x7fff001fecf4 = 0x17;
    *(uint8_t*)0x7fff001fecf3 = 0x31;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x7f;
    *(uint64_t*)0x7fff001fecf0 = v3372;

    // 0x140bb51f6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x78;
    *(uint8_t*)0x7fff001fecfe = 0xb4;
    *(uint8_t*)0x7fff001fecfd = 0x5b;
    *(uint8_t*)0x7fff001fecfc = 0x17;
    *(uint8_t*)0x7fff001fecfb = 0x31;
    *(uint8_t*)0x7fff001fecfa = 0xaf;
    *(uint8_t*)0x7fff001fecf9 = 0x7f;
    *(uint64_t*)0x7fff001fecf8 = v3436;

    // 0x140bb5246: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v3508;

    // 0x140bb525d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2856;

    // 0x140bb52a7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x140bb52b1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x140bb52bc: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3674;

    // 0x140bb52ed: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x140bb5315: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3798;

    // 0x140bb5346: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x95e9fbb0d2180ae;

    // 0x140bb534f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3865;

    // 0x140bb5360: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xe2;
    *(uint8_t*)0x7fff001fed9e = 0xbc;
    *(uint8_t*)0x7fff001fed9d = 0xce;
    *(uint8_t*)0x7fff001fed9c = 0x94;
    *(uint8_t*)0x7fff001fed9b = 0x8e;
    *(uint8_t*)0x7fff001fed9a = 0xfc;
    *(uint8_t*)0x7fff001fed99 = 0x56;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x140bb5387: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x3;
    *(uint8_t*)0x7fff001fed0a = 0x9b;
    *(uint8_t*)0x7fff001fed09 = 0x70;
    *(uint64_t*)0x7fff001fed08 = v3946;

    // 0x140bb5396: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x140bb53b4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4005;

    // 0x140bb53bf: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4023;

    // 0x140bb53ce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4045;

    // 0x140bb53d5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140bb543a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5441: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5467: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb547a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54c0: cmp qword ptr [rbp - 0x20], r14
    *(bytes<0>*)<sym> = v4045;

    // 0x140bb54c7: cmp r10, r14
    *(bytes<0>*)<sym> = v4109;

    // 0x140bb54dc: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54e9: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb551b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa8;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0xa0;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0xb5;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0x7b;
    *(uint64_t*)0x7fff001fed18 = v4582;

    // 0x140bb5555: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xa8;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0xa0;
    *(uint8_t*)0x7fff001fed24 = 0x25;
    *(uint8_t*)0x7fff001fed23 = 0xb5;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v4644;

    // 0x140bb5639: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf9;
    *(uint8_t*)0x7fff001fed16 = 0x51;
    *(uint8_t*)0x7fff001fed15 = 0x54;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0xb2;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x91;
    *(uint64_t*)0x7fff001fed10 = v4905;

    // 0x140bb568e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ae9eba5405c6545;

    // 0x140bb569e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5021;

    // 0x140bb573c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5196;

    // 0x140bb5757: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x85;
    *(uint8_t*)0x7fff001fed3e = 0x31;
    *(uint8_t*)0x7fff001fed3d = 0xc9;
    *(uint8_t*)0x7fff001fed3c = 0x26;
    *(uint8_t*)0x7fff001fed3b = 0x83;
    *(uint8_t*)0x7fff001fed3a = 0xb3;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v5236;

    // 0x140bb5773: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x140bb57d2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0x12;
    *(uint8_t*)0x7fff001fed45 = 0xcc;
    *(uint8_t*)0x7fff001fed44 = 0xb6;
    *(uint8_t*)0x7fff001fed43 = 0x91;
    *(uint8_t*)0x7fff001fed42 = 0xa3;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v5376;

    // 0x140bb57e9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5400;

    // 0x140bb581c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x9a;
    *(uint8_t*)0x7fff001fed06 = 0xea;
    *(uint8_t*)0x7fff001fed05 = 0x50;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0xeb;
    *(uint8_t*)0x7fff001fed02 = 0x44;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v5471;

    // 0x140bb5907: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5739;

    // 0x140bb5912: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5752;

    // 0x140bb595f: cmp r10, rax
    *(bytes<0>*)<sym> = t428;

    // 0x140bb5965: and ecx, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x140bb5969: and ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x140bb596b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v5887;

    // 0x140bb5a92: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6213;

    // 0x140bb5adc: and r11d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140bb5ae9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t439;
    *(uint8_t*)0x7fff001fedd6 = t440;
    *(uint8_t*)0x7fff001fedd5 = t441;
    *(uint8_t*)0x7fff001fedd4 = t442;
    *(uint8_t*)0x7fff001fedd3 = t443;
    *(uint8_t*)0x7fff001fedd2 = t444;
    *(uint8_t*)0x7fff001fedd1 = t445;
    *(uint64_t*)0x7fff001fedd0 = v6315;

    // 0x140bb5b2e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t446;
    *(uint8_t*)0x7fff001fed36 = t447;
    *(uint8_t*)0x7fff001fed35 = t448;
    *(uint8_t*)0x7fff001fed34 = t449;
    *(uint8_t*)0x7fff001fed33 = t450;
    *(uint8_t*)0x7fff001fed32 = t451;
    *(uint8_t*)0x7fff001fed31 = t452;
    *(uint64_t*)0x7fff001fed30 = v6297;

    // 0x140bb5b38: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v6436;

    // 0x140bb5b70: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6505;

    // 0x140bb5be2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t460;
    *(uint8_t*)0x7fff001fede6 = t461;
    *(uint8_t*)0x7fff001fede5 = t462;
    *(uint8_t*)0x7fff001fede4 = t463;
    *(uint8_t*)0x7fff001fede3 = t464;
    *(uint8_t*)0x7fff001fede2 = t465;
    *(uint8_t*)0x7fff001fede1 = t466;
    *(uint64_t*)0x7fff001fede0 = v6648;

    // 0x140bb5c0c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6707;

    // 0x140bb5c1f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v6743;

    // 0x140bb5c2a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v6765;

    // 0x140bb5c5d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x78;
    *(uint8_t*)0x7fff001fedb6 = 0xb4;
    *(uint8_t*)0x7fff001fedb5 = 0x5b;
    *(uint8_t*)0x7fff001fedb4 = 0x17;
    *(uint8_t*)0x7fff001fedb3 = 0x31;
    *(uint8_t*)0x7fff001fedb2 = 0xaf;
    *(uint8_t*)0x7fff001fedb1 = 0x7f;
    *(uint64_t*)0x7fff001fedb0 = v6816;

    // 0x140bb5c7b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t481;
    *(uint8_t*)0x7fff001fee2e = t482;
    *(uint8_t*)0x7fff001fee2d = t483;
    *(uint8_t*)0x7fff001fee2c = t484;
    *(uint8_t*)0x7fff001fee2b = t485;
    *(uint8_t*)0x7fff001fee2a = t486;
    *(uint8_t*)0x7fff001fee29 = t487;
    *(uint64_t*)0x7fff001fee28 = v6867;

    // 0x140bb5c8d: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t488;
    *(uint8_t*)0x7fff001fedae = t489;
    *(uint8_t*)0x7fff001fedad = t490;
    *(uint8_t*)0x7fff001fedac = t491;
    *(uint8_t*)0x7fff001fedab = t492;
    *(uint8_t*)0x7fff001fedaa = t493;
    *(uint8_t*)0x7fff001feda9 = t494;
    *(uint64_t*)0x7fff001feda8 = v6854;

    // 0x140bb5c97: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v6911;

    // 0x140bb5ca2: or esi, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    *(bytes<0>*)<sym> = t503;

    // 0x140bb5cab: sub edx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x140bb5cc4: mov r11d, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x140bb5cc7: and r11d, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x140bb5cca: and eax, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x140bb5ccd: and edx, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x140bb5cd4: mov ebx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140bb5cd7: and ebx, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    *(bytes<0>*)<sym> = t511;

    // 0x140bb5ce5: or r8d, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x140bb5ceb: cmp r11d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x140bb5cf5: cmp edx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140bb5d13: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0xa8;
    *(uint8_t*)0x7fff001ff00e = 0x38;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0x25;
    *(uint8_t*)0x7fff001ff00b = 0xb5;
    *(uint8_t*)0x7fff001ff00a = 0xff;
    *(uint8_t*)0x7fff001ff009 = 0x7b;
    *(uint64_t*)0x7fff001ff008 = v7083;

    // 0x140bb5d17: add edi, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x140bb5d1c: and ecx, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140bb5d1f: sub edi, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x140bb5d22: sub edi, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x140bb5d25: and r9d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x140bb5d3e: or edi, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x140bb5d43: cmp ebx, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x140bb5d48: add r14d, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x140bb5d4d: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t523;

    // 0x140bb5d57: and ebx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x140bb5d5a: or ebx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x140bb5d5e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140bb5d6c: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v7256;

    // 0x140bb5d6f: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v6672;

    // 0x140bb5d77: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v7280;

    // 0x140bb5d7f: mov qword ptr [rcx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t548;
    *(uint8_t*)0x7fff001fee8e = t549;
    *(uint8_t*)0x7fff001fee8d = t550;
    *(uint8_t*)0x7fff001fee8c = t551;
    *(uint8_t*)0x7fff001fee8b = t552;
    *(uint8_t*)0x7fff001fee8a = t553;
    *(uint8_t*)0x7fff001fee89 = t554;
    *(uint64_t*)0x7fff001fee88 = v7293;

    // 0x140bb5d83: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t555;
    *(uint8_t*)0x7fff001fee96 = t556;
    *(uint8_t*)0x7fff001fee95 = t557;
    *(uint8_t*)0x7fff001fee94 = t558;
    *(uint8_t*)0x7fff001fee93 = t559;
    *(uint8_t*)0x7fff001fee92 = t560;
    *(uint8_t*)0x7fff001fee91 = t561;
    *(uint64_t*)0x7fff001fee90 = v6970;

    // 0x140bb5d8b: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t562;
    *(uint8_t*)0x7fff001feece = t563;
    *(uint8_t*)0x7fff001feecd = t564;
    *(uint8_t*)0x7fff001feecc = t565;
    *(uint8_t*)0x7fff001feecb = t566;
    *(uint8_t*)0x7fff001feeca = t567;
    *(uint8_t*)0x7fff001feec9 = t568;
    *(uint64_t*)0x7fff001feec8 = v7317;

    // 0x140bb5d98: add r8d, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x140bb5d9b: neg r8d
    *(bytes<0>*)<sym> = t570;

    // 0x140bb5da0: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x140bb5daa: and ecx, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x140bb5dad: or ecx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x140bb5daf: add ecx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x140bb5db1: add r12d, r13d
    *(bytes<0>*)<sym> = t575;

    // 0x140bb5db4: add r12d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x140bb5db7: sub r12d, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x140bb5e11: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t578;
    *(uint8_t*)0x7fff001fef2e = t579;
    *(uint8_t*)0x7fff001fef2d = t580;
    *(uint8_t*)0x7fff001fef2c = t581;
    *(uint8_t*)0x7fff001fef2b = t582;
    *(uint8_t*)0x7fff001fef2a = t583;
    *(uint8_t*)0x7fff001fef29 = t584;
    *(uint64_t*)0x7fff001fef28 = v7528;

    // 0x140bb5e49: imul eax, r9d, 0xe923e673
    *(bytes<0>*)<sym> = t585;

    // 0x140bb5e5e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t586;
    *(uint8_t*)0x7fff001fedf6 = t587;
    *(uint8_t*)0x7fff001fedf5 = t588;
    *(uint8_t*)0x7fff001fedf4 = t589;
    *(uint8_t*)0x7fff001fedf3 = t590;
    *(uint8_t*)0x7fff001fedf2 = t591;
    *(uint8_t*)0x7fff001fedf1 = t592;
    *(uint64_t*)0x7fff001fedf0 = v7595;

    // 0x140bb5e65: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t593;
    *(uint8_t*)0x7fff001fedde = t594;
    *(uint8_t*)0x7fff001feddd = t595;
    *(uint8_t*)0x7fff001feddc = t596;
    *(uint8_t*)0x7fff001feddb = t597;
    *(uint8_t*)0x7fff001fedda = t598;
    *(uint8_t*)0x7fff001fedd9 = t599;
    *(uint64_t*)0x7fff001fedd8 = v7614;

    // 0x140bb5e8e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t600;
    *(uint8_t*)0x7fff001fedee = t601;
    *(uint8_t*)0x7fff001feded = t602;
    *(uint8_t*)0x7fff001fedec = t603;
    *(uint8_t*)0x7fff001fedeb = t604;
    *(uint8_t*)0x7fff001fedea = t605;
    *(uint8_t*)0x7fff001fede9 = t606;
    *(uint64_t*)0x7fff001fede8 = v7675;

    // 0x140bb5e92: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t607;
    *(uint8_t*)0x7fff001fed86 = t608;
    *(uint8_t*)0x7fff001fed85 = t609;
    *(uint8_t*)0x7fff001fed84 = t610;
    *(uint8_t*)0x7fff001fed83 = t611;
    *(uint8_t*)0x7fff001fed82 = t612;
    *(uint8_t*)0x7fff001fed81 = t613;
    *(uint64_t*)0x7fff001fed80 = v7665;

    // 0x140bb5ea4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t614;
    *(uint8_t*)0x7fff001fedfe = t615;
    *(uint8_t*)0x7fff001fedfd = t616;
    *(uint8_t*)0x7fff001fedfc = t617;
    *(uint8_t*)0x7fff001fedfb = t618;
    *(uint8_t*)0x7fff001fedfa = t619;
    *(uint8_t*)0x7fff001fedf9 = t620;
    *(uint64_t*)0x7fff001fedf8 = v7709;

    // 0x140bb5ecf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t621;
    *(uint8_t*)0x7fff001fee2e = t622;
    *(uint8_t*)0x7fff001fee2d = t623;
    *(uint8_t*)0x7fff001fee2c = t624;
    *(uint8_t*)0x7fff001fee2b = t625;
    *(uint8_t*)0x7fff001fee2a = t626;
    *(uint8_t*)0x7fff001fee29 = t627;
    *(uint64_t*)0x7fff001fee28 = v7753;

    // 0x140bb5f05: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0x6;
    *(uint8_t*)0x7fff001fee23 = 0xed;
    *(uint8_t*)0x7fff001fee22 = 0x42;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v7804;

    // 0x140bb5f41: sub qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t628;
    *(uint8_t*)0x7fff001fedd6 = t629;
    *(uint8_t*)0x7fff001fedd5 = t630;
    *(uint8_t*)0x7fff001fedd4 = t631;
    *(uint8_t*)0x7fff001fedd3 = t632;
    *(uint8_t*)0x7fff001fedd2 = t633;
    *(uint8_t*)0x7fff001fedd1 = t634;
    *(uint64_t*)0x7fff001fedd0 = t242;

    // 0x140bb5fa1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t635;
    *(uint8_t*)0x7fff001fed7e = t636;
    *(uint8_t*)0x7fff001fed7d = t637;
    *(uint8_t*)0x7fff001fed7c = t638;
    *(uint8_t*)0x7fff001fed7b = t639;
    *(uint8_t*)0x7fff001fed7a = t640;
    *(uint8_t*)0x7fff001fed79 = t641;
    *(uint64_t*)0x7fff001fed78 = v7941;

    // 0x140bb5fd9: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v8035;

    // 0x140bb5fe1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t649;
    *(uint8_t*)0x7fff001feda6 = t650;
    *(uint8_t*)0x7fff001feda5 = t651;
    *(uint8_t*)0x7fff001feda4 = t652;
    *(uint8_t*)0x7fff001feda3 = t653;
    *(uint8_t*)0x7fff001feda2 = t654;
    *(uint8_t*)0x7fff001feda1 = t655;
    *(uint64_t*)0x7fff001feda0 = v8050;

    // 0x140bb6037: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t656;
    *(uint8_t*)0x7fff001fef36 = t657;
    *(uint8_t*)0x7fff001fef35 = t658;
    *(uint8_t*)0x7fff001fef34 = t659;
    *(uint8_t*)0x7fff001fef33 = t660;
    *(uint8_t*)0x7fff001fef32 = t661;
    *(uint8_t*)0x7fff001fef31 = t662;
    *(uint64_t*)0x7fff001fef30 = v8146;

    // 0x140bb606d: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t663;
    *(uint8_t*)0x7fff001fef3e = t664;
    *(uint8_t*)0x7fff001fef3d = t665;
    *(uint8_t*)0x7fff001fef3c = t666;
    *(uint8_t*)0x7fff001fef3b = t667;
    *(uint8_t*)0x7fff001fef3a = t668;
    *(uint8_t*)0x7fff001fef39 = t669;
    *(uint64_t*)0x7fff001fef38 = v8217;

    // 0x140bb6098: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t670;
    *(uint8_t*)0x7fff001fef46 = t671;
    *(uint8_t*)0x7fff001fef45 = t672;
    *(uint8_t*)0x7fff001fef44 = t673;
    *(uint8_t*)0x7fff001fef43 = t674;
    *(uint8_t*)0x7fff001fef42 = t675;
    *(uint8_t*)0x7fff001fef41 = t676;
    *(uint64_t*)0x7fff001fef40 = v8254;

    // 0x140bb60be: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t677;
    *(uint8_t*)0x7fff001fef66 = t678;
    *(uint8_t*)0x7fff001fef65 = t679;
    *(uint8_t*)0x7fff001fef64 = t680;
    *(uint8_t*)0x7fff001fef63 = t681;
    *(uint8_t*)0x7fff001fef62 = t682;
    *(uint8_t*)0x7fff001fef61 = t683;
    *(uint64_t*)0x7fff001fef60 = v8287;

    // 0x140bb60dd: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t684;
    *(uint8_t*)0x7fff001fef96 = t685;
    *(uint8_t*)0x7fff001fef95 = t686;
    *(uint8_t*)0x7fff001fef94 = t687;
    *(uint8_t*)0x7fff001fef93 = t688;
    *(uint8_t*)0x7fff001fef92 = t689;
    *(uint8_t*)0x7fff001fef91 = t690;
    *(uint64_t*)0x7fff001fef90 = v8322;

    // 0x140bb610a: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t691;
    *(uint8_t*)0x7fff001fef9e = t692;
    *(uint8_t*)0x7fff001fef9d = t693;
    *(uint8_t*)0x7fff001fef9c = t694;
    *(uint8_t*)0x7fff001fef9b = t695;
    *(uint8_t*)0x7fff001fef9a = t696;
    *(uint8_t*)0x7fff001fef99 = t697;
    *(uint64_t*)0x7fff001fef98 = v8385;

    // 0x140bb6136: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v8448;

    // 0x140bb6183: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x140bb61de: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xe7;
    *(uint64_t*)0x7fff001fefe0 = v8621;

    // 0x140bb61fe: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0xfe;
    *(uint64_t*)0x7fff001fefe8 = v8654;

    // 0x1403b3ee9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403b3eee;

    // 0x1403b3ef6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3efa;

    // 0xa838a025b5ff7b11: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t712;
    *(uint8_t*)0xa838a025b5ff7b11 = t712;

    // 0xa838a025b5ff7b13: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t713;
    *(uint8_t*)0xa838a025b5ff7b11 = t713;

    // 0xa838a025b5ff7b15: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t714;
    *(uint8_t*)0xa838a025b5ff7b11 = t714;

    // 0xa838a025b5ff7b17: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t715;
    *(uint8_t*)0xa838a025b5ff7b11 = t715;

    // 0xa838a025b5ff7b19: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t716;
    *(uint8_t*)0xa838a025b5ff7b11 = t716;

    // 0xa838a025b5ff7b1b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t717;
    *(uint8_t*)0xa838a025b5ff7b11 = t717;

    // 0xa838a025b5ff7b1d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t718;
    *(uint8_t*)0xa838a025b5ff7b11 = t718;

    // 0xa838a025b5ff7b1f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t719;
    *(uint8_t*)0xa838a025b5ff7b11 = t719;

    // 0xa838a025b5ff7b21: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t720;
    *(uint8_t*)0xa838a025b5ff7b11 = t720;

    // 0xa838a025b5ff7b23: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t721;
    *(uint8_t*)0xa838a025b5ff7b11 = t721;

    // 0xa838a025b5ff7b25: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t722;
    *(uint8_t*)0xa838a025b5ff7b11 = t722;

    // 0xa838a025b5ff7b27: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t723;
    *(uint8_t*)0xa838a025b5ff7b11 = t723;

    // 0xa838a025b5ff7b29: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t724;
    *(uint8_t*)0xa838a025b5ff7b11 = t724;

    // 0xa838a025b5ff7b2b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t725;
    *(uint8_t*)0xa838a025b5ff7b11 = t725;

    // 0xa838a025b5ff7b2d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t726;
    *(uint8_t*)0xa838a025b5ff7b11 = t726;

    // 0xa838a025b5ff7b2f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t727;
    *(uint8_t*)0xa838a025b5ff7b11 = t727;

    // 0xa838a025b5ff7b31: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t728;
    *(uint8_t*)0xa838a025b5ff7b11 = t728;

    // 0xa838a025b5ff7b33: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t729;
    *(uint8_t*)0xa838a025b5ff7b11 = t729;

    // 0xa838a025b5ff7b35: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t730;
    *(uint8_t*)0xa838a025b5ff7b11 = t730;

    // 0xa838a025b5ff7b37: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t731;
    *(uint8_t*)0xa838a025b5ff7b11 = t731;

    // 0xa838a025b5ff7b39: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t732;
    *(uint8_t*)0xa838a025b5ff7b11 = t732;

    // 0xa838a025b5ff7b3b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t733;
    *(uint8_t*)0xa838a025b5ff7b11 = t733;

    // 0xa838a025b5ff7b3d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t734;
    *(uint8_t*)0xa838a025b5ff7b11 = t734;

    // 0xa838a025b5ff7b3f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t735;
    *(uint8_t*)0xa838a025b5ff7b11 = t735;

    // 0xa838a025b5ff7b41: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t736;
    *(uint8_t*)0xa838a025b5ff7b11 = t736;

    // 0xa838a025b5ff7b43: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t737;
    *(uint8_t*)0xa838a025b5ff7b11 = t737;

    // 0xa838a025b5ff7b45: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t738;
    *(uint8_t*)0xa838a025b5ff7b11 = t738;

    // 0xa838a025b5ff7b47: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t739;
    *(uint8_t*)0xa838a025b5ff7b11 = t739;

    // 0xa838a025b5ff7b49: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t740;
    *(uint8_t*)0xa838a025b5ff7b11 = t740;

    // 0xa838a025b5ff7b4b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t741;
    *(uint8_t*)0xa838a025b5ff7b11 = t741;

    // 0xa838a025b5ff7b4d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t742;
    *(uint8_t*)0xa838a025b5ff7b11 = t742;

    // 0xa838a025b5ff7b4f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t743;
    *(uint8_t*)0xa838a025b5ff7b11 = t743;

    // 0xa838a025b5ff7b51: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t744;
    *(uint8_t*)0xa838a025b5ff7b11 = t744;

    // 0xa838a025b5ff7b53: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t745;
    *(uint8_t*)0xa838a025b5ff7b11 = t745;

    // 0xa838a025b5ff7b55: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t746;
    *(uint8_t*)0xa838a025b5ff7b11 = t746;

    // 0xa838a025b5ff7b57: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t747;
    *(uint8_t*)0xa838a025b5ff7b11 = t747;

    // 0xa838a025b5ff7b59: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t748;
    *(uint8_t*)0xa838a025b5ff7b11 = t748;

    // 0xa838a025b5ff7b5b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t749;
    *(uint8_t*)0xa838a025b5ff7b11 = t749;

    // 0xa838a025b5ff7b5d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t750;
    *(uint8_t*)0xa838a025b5ff7b11 = t750;

    // 0xa838a025b5ff7b5f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t751;
    *(uint8_t*)0xa838a025b5ff7b11 = t751;

    // 0xa838a025b5ff7b61: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t752;
    *(uint8_t*)0xa838a025b5ff7b11 = t752;

    // 0xa838a025b5ff7b63: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t753;
    *(uint8_t*)0xa838a025b5ff7b11 = t753;

    // 0xa838a025b5ff7b65: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t754;
    *(uint8_t*)0xa838a025b5ff7b11 = t754;
```
