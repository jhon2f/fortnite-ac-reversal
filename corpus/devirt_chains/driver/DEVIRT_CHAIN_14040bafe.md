# Devirtualized pseudocode — chain driver_14040bafe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bafe` |
| seed | `0x3c2560201dbdb850` |
| insns_emulated | `3212` |
| expected_insns | `1417` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140437f65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2823 |
| raw mem_writes | 3227 |
| stmts after lifting | 6050 |
| constant-only writes before fold | 3979 |
| constant-only writes after fold  | 3979 |
| byte-stores coalesced | 339 |
| stmts killed by DCE | 2819 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff190
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3071 + v3340)
    t2 = (v4885 - v4904)
    t3 = (v7292 ^ v7288)
    t4 = (v7294 * v7288)
    t5 = (v7305 >> 0x3c)
    t6 = (v7314 >> 0x20)
    t7 = (v7316 >> (zext<64>(extract<7:0>(v7307)) & 0x3f))
    t8 = (v7332 ^ v7330)
    t9 = (v7334 * v7330)
   t10 = (v7345 >> 0x3c)
   t11 = (v7354 >> 0x20)
   t12 = (v7356 >> (zext<64>(extract<7:0>(v7347)) & 0x3f))
   t13 = (v7323 ^ v7301)
   t14 = (v7370 * v7288)
   t15 = (v7363 ^ v7341)
   t16 = (v7381 * v7330)
   t17 = (v7377 ^ v7388)
   t18 = (v7443 ^ v7441)
   t19 = (v7445 * v7441)
   t20 = (v7456 >> 0x3c)
   t21 = (v7465 >> 0x20)
   t22 = (v7467 >> (zext<64>(extract<7:0>(v7458)) & 0x3f))
   t23 = (v7474 ^ v7452)
   t24 = (v7498 * v7441)
   t25 = (v7505 ^ v7388)
   t26 = concat(0x53636f000316d7, ((v7524 == 1) ? 0x1 : 0x0))
   t27 = (v7534 ^ v7532)
   t28 = (v7536 * v7532)
   t29 = (v7547 >> 0x3c)
   t30 = (v7556 >> 0x20)
   t31 = (v7558 >> (zext<64>(extract<7:0>(v7549)) & 0x3f))
   t32 = (v7565 ^ v7543)
   t33 = (v7572 * v7532)
   t34 = (v7579 ^ v7388)
   t35 = concat(0x0, ((v7598 == 1) ? 0x1 : 0x0))
   t36 = (v7625 ^ v7623)
   t37 = (v7627 * v7623)
   t38 = (v7638 >> 0x3c)
   t39 = (v7647 >> 0x20)
   t40 = (v7649 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
   t41 = (v7656 ^ v7634)
   t42 = (v7680 * v7623)
   t43 = (v7687 ^ v7388)
   t44 = (v7709 - v6568)
   t45 = (v7711 - v6699)
   t46 = (v7719 - v6837)
   t47 = (v7751 + v7743)
   t48 = zext<?>(v7793)
   t49 = concat(extract<63:8>(v7794), (((v7524 == 1) ? 0x1 : 0x0) & ((v7435 == 1) ? 0x1 : 0x0)))
   t50 = concat(extract<63:8>(v7794), ((((v7524 == 1) ? 0x1 : 0x0) & ((v7435 == 1) ? 0x1 : 0x0)) & ((v7598 == 1) ? 0x1 : 0x0)))
   t51 = zext<?>(v7811)
   t52 = (v7875 + v7290)
   t53 = (v7877 + v7867)
   t54 = zext<?>(v7893)
   t55 = zext<?>(v7896)
   t56 = zext<?>(v7904)
   t57 = zext<?>(v7913)
   t58 = (0x45e43135 + v7914)
   t59 = (v7918 - v7905)
   t60 = (v7966 - v7948)
   t61 = (v7948 + v7978)
   t62 = (v7885 - v7991)
   t63 = concat(0x0, (((~(v8027) & ~(v8031)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v8043)
   t65 = (v7920 & v8052)
   t66 = (v8061 + v8054)
   t67 = (v8044 << 0x2a)
   t68 = (v8071 + v8079)
   t69 = (v8086 - v7948)
   t70 = (v8094 - v7978)
   t71 = (v8110 + v7991)
   t72 = (v8102 - v8003)
   t73 = (v8128 - v8003)
   t74 = (v8112 + v8003)
   t75 = (v8193 + v8195)
   t76 = (v8218 ^ v2995)
   t77 = (v8235 + v8226)
   t78 = (v8243 - v8270)
   t79 = (v8260 - v8270)
   t80 = (v8270 + v8282)
   t81 = (v8286 - v8282)
   t82 = (v8197 - v8294)
   t83 = (v8302 - v8322)
   t84 = (v8334 + v8326)
   t85 = (v8344 + v8294)
   t86 = (v8320 - v8322)
   t87 = (v8346 + v8322)
   t88 = (v8426 - v8069)
   t89 = (v8428 - v8419)
   t90 = (v8446 + v8444)
   t91 = (v8466 + v8501)
   t92 = (v9048 - v2833)
   t93 = (v9050 - v4855)
   t94 = (v9066 + v9058)
   t95 = (v9078 - v9076)
   t96 = (v9092 + v4885)
   t97 = (v9088 + v9076)
   t98 = concat(0x0, ((v7524 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((v7524 == 1) ? 0x1 : 0x0) & ((v7598 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, ((((v7524 == 1) ? 0x1 : 0x0) & ((v7598 == 1) ? 0x1 : 0x0)) & ((v7435 == 1) ? 0x1 : 0x0)))
  t101 = zext<?>(v9184)
  t102 = (v9351 - v9349)
  t103 = (v9349 + v9363)
  t104 = -(v9367)
  t105 = (v9363 + v9385)
  t106 = (v9353 - v9389)
  t107 = (v9407 & v9405)
  t108 = (v9409 + v9409)
  t109 = (v9405 + v9076)
  t110 = (v9424 - v9416)
  t111 = (v9442 & v9444)
  t112 = (v9432 & v9444)
  t113 = (v9434 & v9444)
  t114 = (v9492 >> 0x2a)
  t115 = (v9490 >> 0x29)
  t116 = zext<?>(v9508)
  t117 = concat(0x0, (((~(v9525) & ~(v9529)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v9533)
  t119 = zext<?>(v9651)
  t120 = zext<?>(v9660)
  t121 = zext<?>(v9669)
  t122 = (v9670 << 0x2a)
  t123 = (v9678 | v9460)
  t124 = (v9685 >> 0xc)
  t125 = (v9692 - v9367)
  t126 = (v9710 - v9469)
  t127 = (v9718 - v9385)
  t128 = (v9385 + v9367)
  t129 = (v9397 - v9469)
  t130 = (v9734 + v9469)
  t131 = (v9903 - v9833)
  t132 = (v9931 + v9929)
  t133 = (v10526 * v11440)
  t134 = concat(extract<63:8>(v11448), 0x0)
  t135 = (v12400 ^ v12396)
  t136 = (v12402 * v12396)
  t137 = (v12413 >> 0x3c)
  t138 = (v12422 >> 0x20)
  t139 = (v12424 >> (zext<64>(extract<7:0>(v12415)) & 0x3f))
  t140 = (v12440 ^ v12438)
  t141 = (v12444 * v12438)
  t142 = (v12455 >> 0x3c)
  t143 = (v12464 >> 0x20)
  t144 = (v12466 >> (zext<64>(extract<7:0>(v12457)) & 0x3f))
  t145 = (v12431 ^ v12409)
  t146 = (v12480 * v12396)
  t147 = (v12473 ^ v12451)
  t148 = (v12491 * v12438)
  t149 = (v12498 ^ v12487)
  t150 = concat(0x9d2eb4023535ec, ((v12581 == 1) ? 0x1 : 0x0))
  t151 = (v12591 ^ v12589)
  t152 = (v12593 * v12589)
  t153 = (v12604 >> 0x3c)
  t154 = (v12613 >> 0x20)
  t155 = (v12615 >> (zext<64>(extract<7:0>(v12606)) & 0x3f))
  t156 = (v12622 ^ v12600)
  t157 = (v12629 * v12589)
  t158 = (v12636 ^ v12487)
  t159 = concat(0x0, ((v12662 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v12666)
  t161 = (v12678 ^ v12676)
  t162 = (v12680 * v12676)
  t163 = (v12691 >> 0x3c)
  t164 = (v12700 >> 0x20)
  t165 = (v12702 >> (zext<64>(extract<7:0>(v12693)) & 0x3f))
  t166 = (v12709 ^ v12687)
  t167 = (v12716 * v12676)
  t168 = concat(0x9d2eb4023535ec, (((v12581 == 1) ? 0x1 : 0x0) & ((v12662 == 1) ? 0x1 : 0x0)))
  t169 = (v12723 ^ v12487)
  t170 = concat(0x0, ((v12763 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v12767)
  t172 = (v12779 ^ v12777)
  t173 = (v12781 * v12777)
  t174 = (v12792 >> 0x3c)
  t175 = (v12801 >> 0x20)
  t176 = (v12803 >> (zext<64>(extract<7:0>(v12794)) & 0x3f))
  t177 = (v12810 ^ v12788)
  t178 = (v12817 * v12777)
  t179 = (v12824 ^ v12487)
  t180 = (v12846 - v12388)
  t181 = (v12915 + v12856)
  t182 = (v13453 - v13455)
  t183 = (v13511 ^ v10591)
  t184 = (v13520 - v13455)
  t185 = (v13507 + v13455)
  t186 = (v13522 - v13507)
  t187 = (v13457 - v13507)
  t188 = (v13630 - v13623)
  t189 = (v13640 + v13632)
  t190 = (v13690 + v13684)
  t191 = (v13717 * v13719)
  t192 = (v13727 * v13719)
  t193 = (v13721 + v13749)
  t194 = (v13734 - v13749)
  t195 = (v13834 - v10835)
  t196 = (v13836 + v13844)
  t197 = (v13886 - v13902)
  t198 = zext<?>(v13971)
  t199 = concat(extract<63:8>(v13972), (((v12763 == 1) ? 0x1 : 0x0) & ((v12581 == 1) ? 0x1 : 0x0)))
  t200 = concat(extract<63:8>(v13972), 0x0)
  t201 = zext<?>(v13992)
  t202 = (v14502 - v14494)
  t203 = (v14504 + v14512)
  t204 = (v14528 - v14494)
  t205 = (v14530 - v14524)
  t206 = (v14538 + v14512)
  t207 = (v14514 - v14524)
  t208 = (v14524 + v14494)
  t209 = (v14594 + v14586)
  t210 = (v14768 + v12828)
  t211 = (v14806 + v14798)
  t212 = zext<?>(v15112)
  t213 = zext<?>(v15263)
  t214 = zext<?>(v15324)
  t215 = zext<?>(v15355)
  t216 = zext<?>(v15386)
  t217 = zext<?>(v15657)
  t218 = zext<?>(v15718)
  t219 = zext<?>(v15809)
  t220 = (v18719 - v18721)
  t221 = (v18737 * v18721)
  t222 = (v18757 - v18721)
  t223 = (v18891 * v18893)
  t224 = (v18907 * v18905)
  t225 = (v18909 + v18895)
  t226 = (v18901 * v18889)
  t227 = (v18925 * v18893)
  t228 = (v18893 * v18905)
  t229 = (v18937 + v18921)
  t230 = (v18931 + v18921)
  t231 = (v19131 - v19133)
  t232 = (v19174 - v19133)
  t233 = (v19176 - v19170)
  t234 = (v19432 + v19170)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2805)
  t320 = extract<55:48>(v2805)
  t321 = extract<47:40>(v2805)
  t322 = extract<39:32>(v2805)
  t323 = extract<31:24>(v2805)
  t324 = extract<23:16>(v2805)
  t325 = extract<15:8>(v2805)
  t326 = extract<63:56>(v2818)
  t327 = extract<55:48>(v2818)
  t328 = extract<47:40>(v2818)
  t329 = extract<39:32>(v2818)
  t330 = extract<31:24>(v2818)
  t331 = extract<23:16>(v2818)
  t332 = extract<15:8>(v2818)
  t333 = extract<63:56>(v2967)
  t334 = extract<55:48>(v2967)
  t335 = extract<47:40>(v2967)
  t336 = extract<39:32>(v2967)
  t337 = extract<31:24>(v2967)
  t338 = extract<23:16>(v2967)
  t339 = extract<15:8>(v2967)
  t340 = extract<63:56>(v2982)
  t341 = extract<55:48>(v2982)
  t342 = extract<47:40>(v2982)
  t343 = extract<39:32>(v2982)
  t344 = extract<31:24>(v2982)
  t345 = extract<23:16>(v2982)
  t346 = extract<15:8>(v2982)
  t347 = extract<63:56>(v2995)
  t348 = extract<55:48>(v2995)
  t349 = extract<47:40>(v2995)
  t350 = extract<39:32>(v2995)
  t351 = extract<31:24>(v2995)
  t352 = extract<23:16>(v2995)
  t353 = extract<15:8>(v2995)
  t354 = extract<63:56>(v3008)
  t355 = extract<55:48>(v3008)
  t356 = extract<47:40>(v3008)
  t357 = extract<39:32>(v3008)
  t358 = extract<31:24>(v3008)
  t359 = extract<23:16>(v3008)
  t360 = extract<15:8>(v3008)
  t361 = extract<63:56>(v3047)
  t362 = extract<55:48>(v3047)
  t363 = extract<47:40>(v3047)
  t364 = extract<39:32>(v3047)
  t365 = extract<31:24>(v3047)
  t366 = extract<23:16>(v3047)
  t367 = extract<15:8>(v3047)
  t368 = extract<63:56>(v2831)
  t369 = extract<55:48>(v2831)
  t370 = extract<47:40>(v2831)
  t371 = extract<39:32>(v2831)
  t372 = extract<31:24>(v2831)
  t373 = extract<23:16>(v2831)
  t374 = extract<15:8>(v2831)
  t375 = extract<63:56>(v3359)
  t376 = extract<55:48>(v3359)
  t377 = extract<47:40>(v3359)
  t378 = extract<39:32>(v3359)
  t379 = extract<31:24>(v3359)
  t380 = extract<23:16>(v3359)
  t381 = extract<15:8>(v3359)
  t382 = extract<63:56>(v3693)
  t383 = extract<55:48>(v3693)
  t384 = extract<47:40>(v3693)
  t385 = extract<39:32>(v3693)
  t386 = extract<31:24>(v3693)
  t387 = extract<23:16>(v3693)
  t388 = extract<15:8>(v3693)
  t389 = extract<63:56>(v4920)
  t390 = extract<55:48>(v4920)
  t391 = extract<47:40>(v4920)
  t392 = extract<39:32>(v4920)
  t393 = extract<31:24>(v4920)
  t394 = extract<23:16>(v4920)
  t395 = extract<15:8>(v4920)
  t396 = extract<63:56>(v7021)
  t397 = extract<55:48>(v7021)
  t398 = extract<47:40>(v7021)
  t399 = extract<39:32>(v7021)
  t400 = extract<31:24>(v7021)
  t401 = extract<23:16>(v7021)
  t402 = extract<15:8>(v7021)
  t403 = (v7420 - v7427)
  t404 = (v7509 - v7516)
  t405 = ((v7524 == 1) ? 0x1 : 0x0)
  t406 = (v7583 - v7590)
  t407 = ((v7598 == 1) ? 0x1 : 0x0)
  t408 = extract<63:56>(v7691)
  t409 = extract<55:48>(v7691)
  t410 = extract<47:40>(v7691)
  t411 = extract<39:32>(v7691)
  t412 = extract<31:24>(v7691)
  t413 = extract<23:16>(v7691)
  t414 = extract<15:8>(v7691)
  t415 = extract<31:0>(v7526)
  t416 = ((((v7524 == 1) ? 0x1 : 0x0) & ((v7435 == 1) ? 0x1 : 0x0)) & ((v7598 == 1) ? 0x1 : 0x0))
  t417 = zext<?>(v7810)
  t418 = extract<31:0>(v7290)
  t419 = (v7893 & 0x45e43135)
  t420 = (v7896 + v7896)
  t421 = (v7914 - v7916)
  t422 = (v7916 - v7920)
  t423 = (extract<31:0>(v8033) - zext<?>(v8037))
  t424 = extract<63:56>(v8174)
  t425 = extract<55:48>(v8174)
  t426 = extract<47:40>(v8174)
  t427 = extract<39:32>(v8174)
  t428 = extract<31:24>(v8174)
  t429 = extract<23:16>(v8174)
  t430 = extract<15:8>(v8174)
  t431 = extract<63:56>(v8398)
  t432 = extract<55:48>(v8398)
  t433 = extract<47:40>(v8398)
  t434 = extract<39:32>(v8398)
  t435 = extract<31:24>(v8398)
  t436 = extract<23:16>(v8398)
  t437 = extract<15:8>(v8398)
  t438 = extract<63:56>(v8505)
  t439 = extract<55:48>(v8505)
  t440 = extract<47:40>(v8505)
  t441 = extract<39:32>(v8505)
  t442 = extract<31:24>(v8505)
  t443 = extract<23:16>(v8505)
  t444 = extract<15:8>(v8505)
  t445 = extract<63:56>(v9104)
  t446 = extract<55:48>(v9104)
  t447 = extract<47:40>(v9104)
  t448 = extract<39:32>(v9104)
  t449 = extract<31:24>(v9104)
  t450 = extract<23:16>(v9104)
  t451 = extract<15:8>(v9104)
  t452 = ((((v7524 == 1) ? 0x1 : 0x0) & ((v7598 == 1) ? 0x1 : 0x0)) & ((v7435 == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v9183)
  t454 = (extract<31:0>(v9501) & 0x11c9e)
  t455 = (v9460 - v9453)
  t456 = (extract<31:0>(v9531) | v9508)
  t457 = (v9453 - v9446)
  t458 = extract<63:56>(v9564)
  t459 = extract<55:48>(v9564)
  t460 = extract<47:40>(v9564)
  t461 = extract<39:32>(v9564)
  t462 = extract<31:24>(v9564)
  t463 = extract<23:16>(v9564)
  t464 = extract<15:8>(v9564)
  t465 = extract<63:56>(v9577)
  t466 = extract<55:48>(v9577)
  t467 = extract<47:40>(v9577)
  t468 = extract<39:32>(v9577)
  t469 = extract<31:24>(v9577)
  t470 = extract<23:16>(v9577)
  t471 = extract<15:8>(v9577)
  t472 = extract<63:56>(v9590)
  t473 = extract<55:48>(v9590)
  t474 = extract<47:40>(v9590)
  t475 = extract<39:32>(v9590)
  t476 = extract<31:24>(v9590)
  t477 = extract<23:16>(v9590)
  t478 = extract<15:8>(v9590)
  t479 = extract<63:56>(v9614)
  t480 = extract<55:48>(v9614)
  t481 = extract<47:40>(v9614)
  t482 = extract<39:32>(v9614)
  t483 = extract<31:24>(v9614)
  t484 = extract<23:16>(v9614)
  t485 = extract<15:8>(v9614)
  t486 = extract<63:56>(v9096)
  t487 = extract<55:48>(v9096)
  t488 = extract<47:40>(v9096)
  t489 = extract<39:32>(v9096)
  t490 = extract<31:24>(v9096)
  t491 = extract<23:16>(v9096)
  t492 = extract<15:8>(v9096)
  t493 = (extract<31:0>(v9494) + zext<?>(v9543))
  t494 = (v9651 - v9533)
  t495 = (v9660 + 0x208e4f)
  t496 = extract<63:56>(v9786)
  t497 = extract<55:48>(v9786)
  t498 = extract<47:40>(v9786)
  t499 = extract<39:32>(v9786)
  t500 = extract<31:24>(v9786)
  t501 = extract<23:16>(v9786)
  t502 = extract<15:8>(v9786)
  t503 = extract<63:56>(v10220)
  t504 = extract<55:48>(v10220)
  t505 = extract<47:40>(v10220)
  t506 = extract<39:32>(v10220)
  t507 = extract<31:24>(v10220)
  t508 = extract<23:16>(v10220)
  t509 = extract<15:8>(v10220)
  t510 = extract<63:56>(v10500)
  t511 = extract<55:48>(v10500)
  t512 = extract<47:40>(v10500)
  t513 = extract<39:32>(v10500)
  t514 = extract<31:24>(v10500)
  t515 = extract<23:16>(v10500)
  t516 = extract<15:8>(v10500)
  t517 = extract<63:56>(v10513)
  t518 = extract<55:48>(v10513)
  t519 = extract<47:40>(v10513)
  t520 = extract<39:32>(v10513)
  t521 = extract<31:24>(v10513)
  t522 = extract<23:16>(v10513)
  t523 = extract<15:8>(v10513)
  t524 = extract<63:56>(v10526)
  t525 = extract<55:48>(v10526)
  t526 = extract<47:40>(v10526)
  t527 = extract<39:32>(v10526)
  t528 = extract<31:24>(v10526)
  t529 = extract<23:16>(v10526)
  t530 = extract<15:8>(v10526)
  t531 = extract<63:56>(v10539)
  t532 = extract<55:48>(v10539)
  t533 = extract<47:40>(v10539)
  t534 = extract<39:32>(v10539)
  t535 = extract<31:24>(v10539)
  t536 = extract<23:16>(v10539)
  t537 = extract<15:8>(v10539)
  t538 = extract<63:56>(v10578)
  t539 = extract<55:48>(v10578)
  t540 = extract<47:40>(v10578)
  t541 = extract<39:32>(v10578)
  t542 = extract<31:24>(v10578)
  t543 = extract<23:16>(v10578)
  t544 = extract<15:8>(v10578)
  t545 = extract<63:56>(v10591)
  t546 = extract<55:48>(v10591)
  t547 = extract<47:40>(v10591)
  t548 = extract<39:32>(v10591)
  t549 = extract<31:24>(v10591)
  t550 = extract<23:16>(v10591)
  t551 = extract<15:8>(v10591)
  t552 = extract<63:56>(v10604)
  t553 = extract<55:48>(v10604)
  t554 = extract<47:40>(v10604)
  t555 = extract<39:32>(v10604)
  t556 = extract<31:24>(v10604)
  t557 = extract<23:16>(v10604)
  t558 = extract<15:8>(v10604)
  t559 = extract<63:56>(v10643)
  t560 = extract<55:48>(v10643)
  t561 = extract<47:40>(v10643)
  t562 = extract<39:32>(v10643)
  t563 = extract<31:24>(v10643)
  t564 = extract<23:16>(v10643)
  t565 = extract<15:8>(v10643)
  t566 = extract<63:56>(v11448)
  t567 = extract<55:48>(v11448)
  t568 = extract<47:40>(v11448)
  t569 = extract<39:32>(v11448)
  t570 = extract<31:24>(v11448)
  t571 = extract<23:16>(v11448)
  t572 = extract<15:8>(v11448)
  t573 = (v12566 - v12573)
  t574 = ((v12581 == 1) ? 0x1 : 0x0)
  t575 = (v12640 - v12647)
  t576 = extract<31:0>(v12664)
  t577 = (v12741 - v12748)
  t578 = extract<31:0>(v12765)
  t579 = ((v12763 == 1) ? 0x1 : 0x0)
  t580 = extract<63:56>(v12828)
  t581 = extract<55:48>(v12828)
  t582 = extract<47:40>(v12828)
  t583 = extract<39:32>(v12828)
  t584 = extract<31:24>(v12828)
  t585 = extract<23:16>(v12828)
  t586 = extract<15:8>(v12828)
  t587 = extract<63:56>(v13587)
  t588 = extract<55:48>(v13587)
  t589 = extract<47:40>(v13587)
  t590 = extract<39:32>(v13587)
  t591 = extract<31:24>(v13587)
  t592 = extract<23:16>(v13587)
  t593 = extract<15:8>(v13587)
  t594 = extract<63:56>(v13698)
  t595 = extract<55:48>(v13698)
  t596 = extract<47:40>(v13698)
  t597 = extract<39:32>(v13698)
  t598 = extract<31:24>(v13698)
  t599 = extract<23:16>(v13698)
  t600 = extract<15:8>(v13698)
  t601 = extract<63:56>(v13813)
  t602 = extract<55:48>(v13813)
  t603 = extract<47:40>(v13813)
  t604 = extract<39:32>(v13813)
  t605 = extract<31:24>(v13813)
  t606 = extract<23:16>(v13813)
  t607 = extract<15:8>(v13813)
  t608 = extract<63:56>(v14604)
  t609 = extract<55:48>(v14604)
  t610 = extract<47:40>(v14604)
  t611 = extract<39:32>(v14604)
  t612 = extract<31:24>(v14604)
  t613 = extract<23:16>(v14604)
  t614 = extract<15:8>(v14604)
  t615 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14613, v14614, v14615, v14616, v14617, v14618, v14619, v14620)
  t616 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t617 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t618 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v14245, v14246, v14247, v14248, v14249, v14250, v14251, v14252)
  t619 = concat(v9593, v9594, v9595, v9596, v9597, v9598, v9599, v9600, v14198, v14199, v14200, v14201, v14202, v14203, v14204, v14205)
  t620 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v13822, v13823, v13824, v13825, v13826, v13827, v13828, v13829)
  t621 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13707, v13708, v13709, v13710, v13711, v13712, v13713, v13714)
  t622 = concat(v13609, v13610, v13611, v13612, v13613, v13614, v13615, v13616, v13598, v13599, v13600, v13601, v13602, v13603, v13604, v13605)
  t623 = extract<63:56>(v15022)
  t624 = extract<55:48>(v15022)
  t625 = extract<47:40>(v15022)
  t626 = extract<39:32>(v15022)
  t627 = extract<31:24>(v15022)
  t628 = extract<23:16>(v15022)
  t629 = extract<15:8>(v15022)
  t630 = extract<63:56>(v17236)
  t631 = extract<55:48>(v17236)
  t632 = extract<47:40>(v17236)
  t633 = extract<39:32>(v17236)
  t634 = extract<31:24>(v17236)
  t635 = extract<23:16>(v17236)
  t636 = extract<15:8>(v17236)
  t637 = extract<63:56>(v17249)
  t638 = extract<55:48>(v17249)
  t639 = extract<47:40>(v17249)
  t640 = extract<39:32>(v17249)
  t641 = extract<31:24>(v17249)
  t642 = extract<23:16>(v17249)
  t643 = extract<15:8>(v17249)
  t644 = extract<63:56>(v17262)
  t645 = extract<55:48>(v17262)
  t646 = extract<47:40>(v17262)
  t647 = extract<39:32>(v17262)
  t648 = extract<31:24>(v17262)
  t649 = extract<23:16>(v17262)
  t650 = extract<15:8>(v17262)
  t651 = extract<63:56>(v17301)
  t652 = extract<55:48>(v17301)
  t653 = extract<47:40>(v17301)
  t654 = extract<39:32>(v17301)
  t655 = extract<31:24>(v17301)
  t656 = extract<23:16>(v17301)
  t657 = extract<15:8>(v17301)
  t658 = extract<63:56>(v17314)
  t659 = extract<55:48>(v17314)
  t660 = extract<47:40>(v17314)
  t661 = extract<39:32>(v17314)
  t662 = extract<31:24>(v17314)
  t663 = extract<23:16>(v17314)
  t664 = extract<15:8>(v17314)
  t665 = extract<63:56>(v18855)
  t666 = extract<55:48>(v18855)
  t667 = extract<47:40>(v18855)
  t668 = extract<39:32>(v18855)
  t669 = extract<31:24>(v18855)
  t670 = extract<23:16>(v18855)
  t671 = extract<15:8>(v18855)
  t672 = extract<63:56>(v18987)
  t673 = extract<55:48>(v18987)
  t674 = extract<47:40>(v18987)
  t675 = extract<39:32>(v18987)
  t676 = extract<31:24>(v18987)
  t677 = extract<23:16>(v18987)
  t678 = extract<15:8>(v18987)
  t679 = extract<63:56>(v19135)
  t680 = extract<55:48>(v19135)
  t681 = extract<47:40>(v19135)
  t682 = extract<39:32>(v19135)
  t683 = extract<31:24>(v19135)
  t684 = extract<23:16>(v19135)
  t685 = extract<15:8>(v19135)
  t686 = extract<63:56>(v19472)
  t687 = extract<55:48>(v19472)
  t688 = extract<47:40>(v19472)
  t689 = extract<39:32>(v19472)
  t690 = extract<31:24>(v19472)
  t691 = extract<23:16>(v19472)
  t692 = extract<15:8>(v19472)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141012ad3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ddbcb5: mov rbp, rsp
    rbp = v2770;

    // 0x141ddbcbf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ddbcca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ddbcd6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141ddbce2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ddbcea: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ddbcf2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141ddbd36: mov rcx, rsi
    rcx = v2833;

    // 0x141ddbd39: mov rbx, rsi
    rbx = v2833;

    // 0x141ddbd56: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141ddbd8a: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141ddbd99: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141ddbda1: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141ddbdad: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141ddbdb9: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ddbde6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141ddbdfc: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141ddbe69: mov rdi, r14
    rdi = v2980;

    // 0x141ddbe6c: xor rdi, rdx
    rdi = v3185;

    // 0x141ddbe73: mov rcx, rdi
    rcx = v3196;

    // 0x141ddbe7a: mov r11, rdi
    r11 = v3196;

    // 0x141ddbea2: mov rdx, r14
    rdx = v2980;

    // 0x141ddbea5: xor rdx, rax
    rdx = v3246;

    // 0x141ddbeac: mov rcx, rdx
    rcx = v3257;

    // 0x141ddbeb3: mov rdi, rdx
    rdi = v3257;

    // 0x141ddbec4: mov rcx, rdi
    rcx = v3293;

    // 0x141ddbed8: mov rax, rbx
    rax = v2883;

    // 0x141ddbeec: add r9, rax
    r9 = t1;

    // 0x141ddbf26: mov rax, rcx
    rax = v3297;

    // 0x141ddbf49: mov rdx, r14
    rdx = v2980;

    // 0x141ddbf50: mov r11, r14
    r11 = v2980;

    // 0x141ddbf53: xor r11, r9
    r11 = v3447;

    // 0x141ddbf5a: mov rcx, r11
    rcx = v3471;

    // 0x141ddbf61: mov r14, r11
    r14 = v3471;

    // 0x141ddbf9e: xor rdx, rsi
    rdx = v3555;

    // 0x141ddbfa5: mov rcx, rdx
    rcx = v3564;

    // 0x141ddbfac: mov r14, rdx
    r14 = v3564;

    // 0x141ddbfeb: imul rcx, r9
    rcx = v3650;

    // 0x141ddbfef: mov r11, r9
    r11 = v3643;

    // 0x141ddc01f: mov r9, qword ptr [rbp - 0x130]
    r9 = v3008;

    // 0x141ddc02a: mov rsi, rdx
    rsi = v3691;

    // 0x141ddc02d: mov r14, rdx
    r14 = v3691;

    // 0x141ddc030: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2922;

    // 0x141ddc054: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2833;

    // 0x141ddc05b: mov r9, r10
    r9 = v3764;

    // 0x141ddc067: imul rdi, rax
    rdi = v3739;

    // 0x141ddc081: mov rdx, r13
    rdx = v2868;

    // 0x141ddc08c: add rcx, rsi
    rcx = v3822;

    // 0x141ddc08f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2995;

    // 0x141ddc093: mov r13, qword ptr [rbp - 0x60]
    r13 = v2980;

    // 0x141ddc097: sub rsi, r13
    rsi = v3855;

    // 0x141ddc09e: add rsi, r13
    rsi = v3857;

    // 0x141ddc0b9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3301;

    // 0x141ddc0c0: mov rdx, rcx
    rdx = v3896;

    // 0x141ddc0d3: mov rdi, rcx
    rdi = v3916;

    // 0x141ddc0e4: mov rsi, rdx
    rsi = v3904;

    // 0x141ddc0f1: imul rdx, r11
    rdx = v3960;

    // 0x141ddc0f5: mov rcx, r14
    rcx = v3708;

    // 0x141ddc0fb: mov r8, r10
    r8 = v3764;

    // 0x141ddc104: mov r14, rax
    r14 = v3689;

    // 0x141ddc107: imul rsi, rax
    rsi = v3992;

    // 0x141ddc130: imul rdi, r11
    rdi = v4052;

    // 0x141ddc140: imul rsi, rax
    rsi = v4066;

    // 0x141ddc17d: mov rax, qword ptr [rbp - 0x38]
    rax = v3393;

    // 0x141ddc185: imul rdi, r11
    rdi = v4149;

    // 0x141ddc189: mov r9, qword ptr [rbp - 0x20]
    r9 = v3712;

    // 0x141ddc199: imul rsi, r14
    rsi = v4165;

    // 0x141ddc1cc: imul rdi, r11
    rdi = v4224;

    // 0x141ddc1dc: imul rsi, r14
    rsi = v4238;

    // 0x141ddc20f: imul rdi, r11
    rdi = v4314;

    // 0x141ddc21f: imul rsi, r14
    rsi = v4328;

    // 0x141ddc253: imul rax, r11
    rax = v4387;

    // 0x141ddc260: imul rdx, r14
    rdx = v4401;

    // 0x141ddc28a: mov r10, qword ptr [rbp - 0x80]
    r10 = v2868;

    // 0x141ddc292: add rax, r9
    rax = v4464;

    // 0x141ddc2ad: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2941;

    // 0x141ddc2c0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2954;

    // 0x141ddc2cf: add rsi, rax
    rsi = v4499;

    // 0x141ddc30b: mov rdi, rbx
    rdi = v3710;

    // 0x141ddc358: imul r10, r11
    r10 = v4690;

    // 0x141ddc384: imul r9, r14
    r9 = v4756;

    // 0x141ddc3da: mov r10, r8
    r10 = v3982;

    // 0x141ddc3e7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2982;

    // 0x141ddc3eb: sub rax, rdx
    rax = t2;

    // 0x141ddc3ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2868;

    // 0x141ddc3f6: add rax, rdx
    rax = v4904;

    // 0x141ddc41e: imul rax, r11
    rax = v4958;

    // 0x141ddc428: imul rdi, r14
    rdi = v4972;

    // 0x141ddc456: mov r12, rsi
    r12 = v4914;

    // 0x141ddc459: add rax, r8
    rax = v5035;

    // 0x141ddc477: mov rax, qword ptr [rbp - 0x60]
    rax = v2980;

    // 0x141ddc47b: mov r9, rax
    r9 = v5079;

    // 0x141ddc47e: xor r9, r8
    r9 = v5077;

    // 0x141ddc485: mov rcx, r9
    rcx = v5090;

    // 0x141ddc48c: mov r14, r9
    r14 = v5090;

    // 0x141ddc4b4: mov r8, rax
    r8 = v5079;

    // 0x141ddc4b7: mov r9, rax
    r9 = v5079;

    // 0x141ddc4ba: xor r8, rdi
    r8 = v5140;

    // 0x141ddc4c1: mov rcx, r8
    rcx = v5153;

    // 0x141ddc4c8: mov r11, r8
    r11 = v5153;

    // 0x141ddc543: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3321;

    // 0x141ddc56f: add rsi, rcx
    rsi = v5360;

    // 0x141ddc593: mov r13, qword ptr [rbp - 0x38]
    r13 = v3393;

    // 0x141ddc5bf: xor r9, r8
    r9 = v5460;

    // 0x141ddc5c6: mov rcx, r9
    rcx = v5469;

    // 0x141ddc5cd: mov r14, r9
    r14 = v5469;

    // 0x141ddc603: xor rax, r8
    rax = v5542;

    // 0x141ddc60a: mov rcx, rax
    rcx = v5551;

    // 0x141ddc611: mov r14, rax
    r14 = v5551;

    // 0x141ddc64a: mov rax, r13
    rax = v5419;

    // 0x141ddc64d: imul rax, rcx
    rax = v5650;

    // 0x141ddc651: mov r8, rcx
    r8 = v5643;

    // 0x141ddc66b: mov r9, qword ptr [rbp - 0x88]
    r9 = v2922;

    // 0x141ddc678: add rsi, rdi
    rsi = v5702;

    // 0x141ddc68f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3939;

    // 0x141ddc696: mov rcx, rsi
    rcx = v5738;

    // 0x141ddc6c6: mov r13, qword ptr [rbp - 0x78]
    r13 = v3656;

    // 0x141ddc6ca: imul rdx, r13
    rdx = v5752;

    // 0x141ddc6d1: imul rdi, r8
    rdi = v5779;

    // 0x141ddc6e8: mov r8, qword ptr [rbp - 0x120]
    r8 = v4000;

    // 0x141ddc703: sub rcx, rax
    rcx = v5846;

    // 0x141ddc716: add rdx, rax
    rdx = v5872;

    // 0x141ddc71d: add rdx, rdi
    rdx = v5880;

    // 0x141ddc755: imul rdi, r8
    rdi = v5950;

    // 0x141ddc759: mov r10, r8
    r10 = v5831;

    // 0x141ddc793: add rcx, r8
    rcx = v6017;

    // 0x141ddc7a7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2980;

    // 0x141ddc7ab: mov r14, rdx
    r14 = v6050;

    // 0x141ddc7ae: xor r14, rdi
    r14 = v6048;

    // 0x141ddc7b5: mov rcx, r14
    rcx = v6061;

    // 0x141ddc7bc: mov rax, r14
    rax = v6061;

    // 0x141ddc7d0: mov r15, rdx
    r15 = v6050;

    // 0x141ddc7d3: xor r15, r8
    r15 = v6090;

    // 0x141ddc7da: mov rcx, r15
    rcx = v6101;

    // 0x141ddc7e1: mov r9, r15
    r9 = v6101;

    // 0x141ddc803: mov r14, rdx
    r14 = v6050;

    // 0x141ddc806: xor r14, r8
    r14 = v6152;

    // 0x141ddc80d: mov rcx, r14
    rcx = v6163;

    // 0x141ddc814: mov rdi, r14
    rdi = v6163;

    // 0x141ddc832: mov r14, rdx
    r14 = v6050;

    // 0x141ddc835: xor r14, r8
    r14 = v6210;

    // 0x141ddc83c: mov rcx, r14
    rcx = v6221;

    // 0x141ddc843: mov r15, r14
    r15 = v6221;

    // 0x141ddc8a9: mov r8, rdx
    r8 = v6050;

    // 0x141ddc8ac: xor r8, rdi
    r8 = v6336;

    // 0x141ddc8b3: mov rcx, r8
    rcx = v6347;

    // 0x141ddc8ba: mov r12, r8
    r12 = v6347;

    // 0x141ddc8ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4478;

    // 0x141ddc900: mov rsi, rdx
    rsi = v6050;

    // 0x141ddc903: xor rsi, rax
    rsi = v6436;

    // 0x141ddc90a: mov rcx, rsi
    rcx = v6447;

    // 0x141ddc911: mov r8, rsi
    r8 = v6447;

    // 0x141ddc91b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4602;

    // 0x141ddc929: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5252;

    // 0x141ddc951: mov rax, r8
    rax = v6522;

    // 0x141ddc954: sub rax, r14
    rax = v6544;

    // 0x141ddc964: imul r9, r13
    r9 = v6556;

    // 0x141ddc968: add r9, r14
    r9 = v6564;

    // 0x141ddc975: mov rsi, rdx
    rsi = v6050;

    // 0x141ddc978: xor rsi, rax
    rsi = v6576;

    // 0x141ddc97f: mov rcx, rsi
    rcx = v6587;

    // 0x141ddc986: mov rdi, rsi
    rdi = v6587;

    // 0x141ddc9a1: mov rax, qword ptr [rbp - 0x58]
    rax = v2835;

    // 0x141ddc9a5: mov r8, r10
    r8 = v5962;

    // 0x141ddc9bc: imul rcx, rax
    rcx = v6669;

    // 0x141ddc9c0: mov rsi, rdi
    rsi = v6627;

    // 0x141ddc9c9: mov r13, rcx
    r13 = v6677;

    // 0x141ddc9d6: mov r10, rdx
    r10 = v6050;

    // 0x141ddc9d9: xor r10, rdi
    r10 = v6701;

    // 0x141ddc9e0: mov rcx, r10
    rcx = v6712;

    // 0x141ddc9e7: mov rax, r10
    rax = v6712;

    // 0x141ddca0f: mov rdi, rdx
    rdi = v6050;

    // 0x141ddca12: mov r11, rdx
    r11 = v6050;

    // 0x141ddca15: xor rdi, rsi
    rdi = v6762;

    // 0x141ddca1c: mov rcx, rdi
    rcx = v6775;

    // 0x141ddca23: mov r10, rdi
    r10 = v6775;

    // 0x141ddca2a: shr r10, cl
    r10 = v6790;

    // 0x141ddca34: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5643;

    // 0x141ddca3f: mov r14, r8
    r14 = v6647;

    // 0x141ddca42: imul r12, rdx
    r12 = v6743;

    // 0x141ddca6e: mov rdi, r11
    rdi = v6766;

    // 0x141ddca71: xor rdi, rsi
    rdi = v6876;

    // 0x141ddca78: mov rcx, rdi
    rcx = v6887;

    // 0x141ddca7f: mov r10, rdi
    r10 = v6887;

    // 0x141ddca89: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5223;

    // 0x141ddca90: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5267;

    // 0x141ddcaca: mov rdi, r11
    rdi = v6766;

    // 0x141ddcacd: mov rbx, r11
    rbx = v6766;

    // 0x141ddcad0: xor rdi, rsi
    rdi = v6977;

    // 0x141ddcad7: mov rcx, rdi
    rcx = v6990;

    // 0x141ddcade: mov r10, rdi
    r10 = v6990;

    // 0x141ddcae8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4834;

    // 0x141ddcaec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4920;

    // 0x141ddcaf0: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5282;

    // 0x141ddcb34: mov rdi, rbx
    rdi = v6981;

    // 0x141ddcb37: xor rdi, rsi
    rdi = v7098;

    // 0x141ddcb3e: mov rcx, rdi
    rcx = v7109;

    // 0x141ddcb45: mov r8, rdi
    r8 = v7109;

    // 0x141ddcb60: mov rax, r8
    rax = v7149;

    // 0x141ddcb9d: add rax, r9
    rax = v6568;

    // 0x141ddcba0: add rax, r15
    rax = v7262;

    // 0x141ddcbba: mov r11, qword ptr [rbp - 0x128]
    r11 = v2805;

    // 0x141ddcbc1: mov rdx, r11
    rdx = v7290;

    // 0x141ddcbc4: xor rdx, r14
    rdx = t3;

    // 0x141ddcbc7: imul rdx, r14
    rdx = t4;

    // 0x141ddcbcb: mov rcx, rdx
    rcx = v7301;

    // 0x141ddcbce: shr rcx, 0x3c
    rcx = t5;

    // 0x141ddcbd2: mov rax, rdx
    rax = v7301;

    // 0x141ddcbd5: shr rax, 0x20
    rax = t6;

    // 0x141ddcbd9: shr rax, cl
    rax = t7;

    // 0x141ddcbe6: mov rsi, r11
    rsi = v7290;

    // 0x141ddcbe9: xor rsi, r10
    rsi = t8;

    // 0x141ddcbec: imul rsi, r10
    rsi = t9;

    // 0x141ddcbf0: mov rcx, rsi
    rcx = v7341;

    // 0x141ddcbf3: shr rcx, 0x3c
    rcx = t10;

    // 0x141ddcbf7: mov rdi, rsi
    rdi = v7341;

    // 0x141ddcbfa: shr rdi, 0x20
    rdi = t11;

    // 0x141ddcbfe: shr rdi, cl
    rdi = t12;

    // 0x141ddcc01: xor rax, rdx
    rax = t13;

    // 0x141ddcc04: imul rax, r14
    rax = t14;

    // 0x141ddcc08: xor rdi, rsi
    rdi = t15;

    // 0x141ddcc0b: imul rdi, r10
    rdi = t16;

    // 0x141ddcc0f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2835;

    // 0x141ddcc13: mov r10, qword ptr [rbp - 0x80]
    r10 = v2868;

    // 0x141ddcc25: xor rax, rdi
    rax = t17;

    // 0x141ddcc43: mov rdx, r11
    rdx = v7290;

    // 0x141ddcc46: xor rdx, rax
    rdx = t18;

    // 0x141ddcc49: imul rdx, rax
    rdx = t19;

    // 0x141ddcc4d: mov rcx, rdx
    rcx = v7452;

    // 0x141ddcc50: shr rcx, 0x3c
    rcx = t20;

    // 0x141ddcc54: mov rsi, rdx
    rsi = v7452;

    // 0x141ddcc57: shr rsi, 0x20
    rsi = t21;

    // 0x141ddcc5b: shr rsi, cl
    rsi = t22;

    // 0x141ddcc68: mov r14, qword ptr [rbp - 0x30]
    r14 = v5049;

    // 0x141ddcc6c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5379;

    // 0x141ddcc77: xor rsi, rdx
    rsi = t23;

    // 0x141ddcc7a: imul rsi, rax
    rsi = t24;

    // 0x141ddcc7e: xor rsi, rdi
    rsi = t25;

    // 0x141ddcc8e: sete r14b
    r14 = t26;

    // 0x141ddcca0: mov rdx, r11
    rdx = v7290;

    // 0x141ddcca3: xor rdx, rax
    rdx = t27;

    // 0x141ddcca6: imul rdx, rax
    rdx = t28;

    // 0x141ddccaa: mov rcx, rdx
    rcx = v7543;

    // 0x141ddccad: shr rcx, 0x3c
    rcx = t29;

    // 0x141ddccb1: mov rsi, rdx
    rsi = v7543;

    // 0x141ddccb4: shr rsi, 0x20
    rsi = t30;

    // 0x141ddccb8: shr rsi, cl
    rsi = t31;

    // 0x141ddccbb: xor rsi, rdx
    rsi = t32;

    // 0x141ddccbe: imul rsi, rax
    rsi = t33;

    // 0x141ddccc2: xor rsi, rdi
    rsi = t34;

    // 0x141ddccdc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5710;

    // 0x141ddcced: sete bl
    rbx = t35;

    // 0x141ddccfd: mov rdx, r11
    rdx = v7290;

    // 0x141ddcd00: xor rdx, rax
    rdx = t36;

    // 0x141ddcd03: imul rdx, rax
    rdx = t37;

    // 0x141ddcd07: mov rcx, rdx
    rcx = v7634;

    // 0x141ddcd0a: shr rcx, 0x3c
    rcx = t38;

    // 0x141ddcd0e: mov rsi, rdx
    rsi = v7634;

    // 0x141ddcd11: shr rsi, 0x20
    rsi = t39;

    // 0x141ddcd15: shr rsi, cl
    rsi = t40;

    // 0x141ddcd22: mov r12, qword ptr [rbp - 0x90]
    r12 = v5892;

    // 0x141ddcd29: mov r13, qword ptr [rbp - 0x168]
    r13 = v6029;

    // 0x141ddcd34: xor rsi, rdx
    rsi = t41;

    // 0x141ddcd37: imul rsi, rax
    rsi = t42;

    // 0x141ddcd3b: xor rsi, rdi
    rsi = t43;

    // 0x141ddcd45: mov rax, rsi
    rax = v7691;

    // 0x141ddcd48: sub rax, r9
    rax = t44;

    // 0x141ddcd4b: sub rax, qword ptr [rbp - 0x158]
    rax = t45;

    // 0x141ddcd52: sub rax, qword ptr [rbp - 0x160]
    rax = t46;

    // 0x141ddcd59: sub rax, r15
    rax = v7727;

    // 0x141ddcd5c: sub rax, r8
    rax = v7735;

    // 0x141ddcd69: add rcx, rax
    rcx = t47;

    // 0x141ddcd73: add r9, qword ptr [rbp - 0x28]
    r9 = v7761;

    // 0x141ddcd77: add r9, r15
    r9 = v7769;

    // 0x141ddcd7a: add r9, r8
    r9 = v7777;

    // 0x141ddcd7d: mov eax, r14d
    rax = t48;

    // 0x141ddcd80: and al, byte ptr [rbp - 0x70]
    rax = t49;

    // 0x141ddcd83: and al, bl
    rax = t50;

    // 0x141ddcd85: movzx eax, al
    rax = t51;

    // 0x141ddcda0: add r9, rcx
    r9 = v7838;

    // 0x141ddcda7: mov rax, qword ptr [rbp - 0x40]
    rax = v3321;

    // 0x141ddcdbc: add r14, r11
    r14 = t52;

    // 0x141ddcdbf: add r14, rax
    r14 = t53;

    // 0x141ddcdc2: mov eax, r11d
    rax = t54;

    // 0x141ddcdc5: and eax, 0x45e43135
    rax = t55;

    // 0x141ddcdca: add eax, eax
    rax = t56;

    // 0x141ddcdcc: mov r9d, r11d
    r9 = t57;

    // 0x141ddcdcf: lea rbx, [r9 + 0x45e43135]
    rbx = t58;

    // 0x141ddcdd6: mov rdi, rbx
    rdi = v7916;

    // 0x141ddcdd9: sub rdi, rax
    rdi = t59;

    // 0x141ddcddc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3656;

    // 0x141ddcde0: or rsi, qword ptr [rbp - 0x18]
    rsi = v7928;

    // 0x141ddcde8: imul rsi, r14
    rsi = v7885;

    // 0x141ddcdec: mov r12, qword ptr [rbp - 0x60]
    r12 = v2980;

    // 0x141ddcdf0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2833;

    // 0x141ddcdfa: mov r10, qword ptr [rbp - 0x170]
    r10 = v4671;

    // 0x141ddce05: sub r8, rsi
    r8 = t60;

    // 0x141ddce08: mov r15, qword ptr [rbp - 0x10]
    r15 = v6649;

    // 0x141ddce0c: imul r8, r15
    r8 = v7968;

    // 0x141ddce10: mov r13, qword ptr [rbp - 0x20]
    r13 = v6817;

    // 0x141ddce14: or r13, qword ptr [rbp - 0x38]
    r13 = v7982;

    // 0x141ddce18: lea r11, [rsi + r8]
    r11 = t61;

    // 0x141ddce1c: sub r14, r11
    r14 = t62;

    // 0x141ddce1f: mov rcx, r14
    rcx = v7993;

    // 0x141ddce22: imul rcx, r13
    rcx = v8001;

    // 0x141ddce32: seta al
    rax = t63;

    // 0x141ddce38: sbb eax, 0
    rax = t64;

    // 0x141ddce45: and rdi, r9
    rdi = t65;

    // 0x141ddce4b: mov rbx, rdx
    rbx = v7954;

    // 0x141ddce4e: add r10, rdi
    r10 = t66;

    // 0x141ddce51: shl rax, 0x2a
    rax = t67;

    // 0x141ddce55: add r10, rax
    r10 = t68;

    // 0x141ddce58: sub r10, rsi
    r10 = t69;

    // 0x141ddce5b: sub r10, r8
    r10 = t70;

    // 0x141ddce5e: mov rax, qword ptr [rbp - 0xf8]
    rax = v4807;

    // 0x141ddce65: add rax, r11
    rax = t71;

    // 0x141ddce68: sub r10, rcx
    r10 = t72;

    // 0x141ddce6b: mov rdx, r14
    rdx = v7993;

    // 0x141ddce6e: sub rdx, rcx
    rdx = t73;

    // 0x141ddce71: add rax, rcx
    rax = t74;

    // 0x141ddce74: mov r8, qword ptr [rbp - 0x48]
    r8 = v7403;

    // 0x141ddce7c: sub rdx, r10
    rdx = v8130;

    // 0x141ddce7f: add rax, r10
    rax = v8138;

    // 0x141ddce82: mov r10, qword ptr [rbp - 0x28]
    r10 = v7814;

    // 0x141ddce8a: add rax, rdx
    rax = v8160;

    // 0x141ddce94: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3359;

    // 0x141ddcea5: add rsi, rax
    rsi = t75;

    // 0x141ddceb2: mov r9, qword ptr [rbp - 0x58]
    r9 = v2835;

    // 0x141ddcec6: xor rcx, qword ptr [rbp - 0x68]
    rcx = t76;

    // 0x141ddceca: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3904;

    // 0x141ddced4: add rdx, rcx
    rdx = t77;

    // 0x141ddceeb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7930;

    // 0x141ddceef: imul rcx, rsi
    rcx = v8197;

    // 0x141ddcef3: sub rdx, rcx
    rdx = t78;

    // 0x141ddcef6: imul rdx, r15
    rdx = v8274;

    // 0x141ddcefa: sub rax, rcx
    rax = t79;

    // 0x141ddcefd: add rcx, rdx
    rcx = t80;

    // 0x141ddcf00: sub rax, rdx
    rax = t81;

    // 0x141ddcf03: sub rsi, rcx
    rsi = t82;

    // 0x141ddcf06: mov rdx, rsi
    rdx = v8310;

    // 0x141ddcf09: mov rdi, rsi
    rdi = v8310;

    // 0x141ddcf0c: imul rdx, r13
    rdx = v8318;

    // 0x141ddcf10: sub rax, rdx
    rax = t83;

    // 0x141ddcf1d: add rsi, rax
    rsi = t84;

    // 0x141ddcf20: mov rax, qword ptr [rbp - 0x50]
    rax = v3916;

    // 0x141ddcf24: add rax, rcx
    rax = t85;

    // 0x141ddcf27: sub rdi, rdx
    rdi = t86;

    // 0x141ddcf2a: add rax, rdx
    rax = t87;

    // 0x141ddcf31: mov rcx, rdi
    rcx = v8354;

    // 0x141ddcf34: sub rcx, rsi
    rcx = v8374;

    // 0x141ddcf37: add rax, rsi
    rax = v8362;

    // 0x141ddcf3a: mov r15, r10
    r15 = v8168;

    // 0x141ddcf41: add rax, rcx
    rax = v8384;

    // 0x141ddcf55: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v2967;

    // 0x141ddcf5c: sub rcx, rbx
    rcx = t88;

    // 0x141ddcf5f: sub rcx, rax
    rcx = t89;

    // 0x141ddcf62: mov rdx, rcx
    rdx = v8436;

    // 0x141ddcf6f: add rcx, rdx
    rcx = t90;

    // 0x141ddcf93: or rdx, r10
    rdx = v8487;

    // 0x141ddcf96: imul rcx, rdx
    rcx = v8448;

    // 0x141ddcf9a: add rsi, rcx
    rsi = t91;

    // 0x141ddcfae: mov r10, qword ptr [rbp - 0x60]
    r10 = v2980;

    // 0x141ddcfb2: mov r8, r10
    r8 = v8526;

    // 0x141ddcfb5: xor r8, rsi
    r8 = v8524;

    // 0x141ddcfbc: mov rcx, r8
    rcx = v8537;

    // 0x141ddcfc3: mov rdi, r8
    rdi = v8537;

    // 0x141ddcfca: shr rdi, cl
    rdi = v8552;

    // 0x141ddcfd7: mov r9, r10
    r9 = v8526;

    // 0x141ddcfda: xor r9, rax
    r9 = v8566;

    // 0x141ddcfe1: mov rcx, r9
    rcx = v8577;

    // 0x141ddcfe8: mov rbx, r9
    rbx = v8577;

    // 0x141ddd01a: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5319;

    // 0x141ddd047: mov rax, rdi
    rax = v8646;

    // 0x141ddd04a: sub rax, rcx
    rax = v8684;

    // 0x141ddd050: imul r14, qword ptr [rbp - 0x78]
    r14 = v8694;

    // 0x141ddd055: add r14, rcx
    r14 = v8702;

    // 0x141ddd05b: mov r11, qword ptr [rbp - 0x188]
    r11 = v5299;

    // 0x141ddd07c: mov rbx, r10
    rbx = v8526;

    // 0x141ddd07f: mov r9, r10
    r9 = v8526;

    // 0x141ddd082: xor r9, rax
    r9 = v8742;

    // 0x141ddd089: mov rcx, r9
    rcx = v8755;

    // 0x141ddd090: mov r8, r9
    r8 = v8755;

    // 0x141ddd0a7: xor rbx, r9
    rbx = v8791;

    // 0x141ddd0ae: mov rcx, rbx
    rcx = v8800;

    // 0x141ddd0b5: mov r10, rbx
    r10 = v8800;

    // 0x141ddd0e4: mov rax, r13
    rax = v8734;

    // 0x141ddd0ec: sub rdi, rax
    rdi = v8872;

    // 0x141ddd0fc: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5195;

    // 0x141ddd10e: sub rdi, rax
    rdi = v8914;

    // 0x141ddd111: add rax, rcx
    rax = v8922;

    // 0x141ddd114: sub rdi, rcx
    rdi = v8926;

    // 0x141ddd117: sub r13, rax
    r13 = v8734;

    // 0x141ddd11a: mov rcx, r13
    rcx = v8950;

    // 0x141ddd122: sub rdi, rcx
    rdi = v8942;

    // 0x141ddd125: mov r8, rdi
    r8 = v8964;

    // 0x141ddd13c: add r14, rax
    r14 = v8934;

    // 0x141ddd13f: sub r13, rcx
    r13 = v8950;

    // 0x141ddd142: add r14, rcx
    r14 = v8960;

    // 0x141ddd14a: sub r13, rdi
    r13 = v9000;

    // 0x141ddd14d: add r14, rdi
    r14 = v9016;

    // 0x141ddd154: add r14, r13
    r14 = v9036;

    // 0x141ddd157: mov rax, qword ptr [rbp - 0x130]
    rax = v3008;

    // 0x141ddd15e: sub rax, qword ptr [rbp - 0xf0]
    rax = t92;

    // 0x141ddd165: sub rax, qword ptr [rbp - 0x1a8]
    rax = t93;

    // 0x141ddd176: add r13, rax
    r13 = t94;

    // 0x141ddd179: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2805;

    // 0x141ddd180: mov rax, qword ptr [rbp - 0x68]
    rax = v2995;

    // 0x141ddd184: sub rax, rbx
    rax = t95;

    // 0x141ddd187: imul rax, rdx
    rax = v9080;

    // 0x141ddd18b: imul r13, rdx
    r13 = v9068;

    // 0x141ddd18f: add r13, qword ptr [rbp - 0x1b0]
    r13 = t96;

    // 0x141ddd196: add rax, rbx
    rax = t97;

    // 0x141ddd19d: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3034;

    // 0x141ddd1a4: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v4499;

    // 0x141ddd1ae: mov r15, qword ptr [rbp - 0x100]
    r15 = v3021;

    // 0x141ddd1b5: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v4522;

    // 0x141ddd1d3: mov cl, byte ptr [rbp - 2]
    rcx = t98;

    // 0x141ddd1d6: and cl, byte ptr [rbp - 1]
    rcx = t99;

    // 0x141ddd1d9: and cl, byte ptr [rbp - 0x70]
    rcx = t100;

    // 0x141ddd1dc: movzx edi, cl
    rdi = t101;

    // 0x141ddd1df: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2868;

    // 0x141ddd1e5: mov r8, qword ptr [rbp - 0x120]
    r8 = v4000;

    // 0x141ddd237: mul rdi
    rax = v9127;

    // 0x141ddd23a: mov r12, rax
    r12 = v9301;

    // 0x141ddd23d: mov rax, r15
    rax = v9139;

    // 0x141ddd240: imul rax, rdi
    rax = v9308;

    // 0x141ddd244: add rax, rdx
    rax = v9310;

    // 0x141ddd254: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v2818;

    // 0x141ddd25b: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v3047;

    // 0x141ddd262: sub r15, r10
    r15 = t102;

    // 0x141ddd265: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7930;

    // 0x141ddd269: imul rcx, r15
    rcx = v9353;

    // 0x141ddd26d: add r10, rcx
    r10 = t103;

    // 0x141ddd270: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7604;

    // 0x141ddd277: sub rsi, r10
    rsi = t104;

    // 0x141ddd27a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9377;

    // 0x141ddd27f: add rcx, rsi
    rcx = t105;

    // 0x141ddd282: sub r15, rcx
    r15 = t106;

    // 0x141ddd28f: mov rdi, rbx
    rdi = v9076;

    // 0x141ddd292: and rdi, rdx
    rdi = t107;

    // 0x141ddd295: add rdi, rdi
    rdi = t108;

    // 0x141ddd298: add rdx, rbx
    rdx = t109;

    // 0x141ddd29b: mov r8, rdx
    r8 = v9424;

    // 0x141ddd29e: sub rdx, rdi
    rdx = t110;

    // 0x141ddd2a1: mov r9, rbx
    r9 = v9076;

    // 0x141ddd2ae: and r9, rax
    r9 = t111;

    // 0x141ddd2b1: and r8, rax
    r8 = t112;

    // 0x141ddd2b4: and rdx, rax
    rdx = t113;

    // 0x141ddd2b7: mov rax, qword ptr [rbp - 0xc8]
    rax = v7984;

    // 0x141ddd2be: imul rax, r15
    rax = v9397;

    // 0x141ddd2c2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2835;

    // 0x141ddd2cc: mov r11, rbx
    r11 = v9076;

    // 0x141ddd2cf: mov rdi, rbx
    rdi = v9076;

    // 0x141ddd2d2: shr rdi, 0x2a
    rdi = t114;

    // 0x141ddd2d6: shr r11, 0x29
    r11 = t115;

    // 0x141ddd2da: and r11d, 0x11c9e
    r11 = t116;

    // 0x141ddd2e6: seta bl
    rbx = t117;

    // 0x141ddd2e9: or ebx, r11d
    rbx = t118;

    // 0x141ddd2ef: mov r11, qword ptr [rbp - 0x180]
    r11 = v2673;

    // 0x141ddd2f6: mov r8, qword ptr [rbp - 0x30]
    r8 = v7846;

    // 0x141ddd2fd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8174;

    // 0x141ddd308: mov r8, qword ptr [rbp - 0x50]
    r8 = v8398;

    // 0x141ddd310: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8505;

    // 0x141ddd325: mov r8, qword ptr [rbp - 0x68]
    r8 = v9104;

    // 0x141ddd337: mov r8, qword ptr [rbp - 0x100]
    r8 = v9330;

    // 0x141ddd345: adc edi, 0
    rdi = t119;

    // 0x141ddd348: sub edi, ebx
    rdi = t120;

    // 0x141ddd34a: add edi, 0x208e4f
    rdi = t121;

    // 0x141ddd350: shl rdi, 0x2a
    rdi = t122;

    // 0x141ddd354: or rdi, rdx
    rdi = t123;

    // 0x141ddd357: shr rdi, cl
    rdi = t124;

    // 0x141ddd361: sub rdi, r10
    rdi = t125;

    // 0x141ddd364: sub rdi, rax
    rdi = t126;

    // 0x141ddd367: sub rdi, rsi
    rdi = t127;

    // 0x141ddd36a: add rsi, r10
    rsi = t128;

    // 0x141ddd36d: sub r15, rax
    r15 = t129;

    // 0x141ddd370: add rsi, rax
    rsi = t130;

    // 0x141ddd373: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7403;

    // 0x141ddd37b: sub r15, rdi
    r15 = v9742;

    // 0x141ddd37e: add rsi, rdi
    rsi = v9750;

    // 0x141ddd381: mov r14, qword ptr [rbp - 0x28]
    r14 = v7814;

    // 0x141ddd389: add rsi, r15
    rsi = v9772;

    // 0x141ddd393: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6286;

    // 0x141ddd39a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6522;

    // 0x141ddd3b1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3656;

    // 0x141ddd3b5: imul rax, rdi
    rax = v9819;

    // 0x141ddd3bc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6627;

    // 0x141ddd3d3: mov r8, qword ptr [rbp - 0x20]
    r8 = v6817;

    // 0x141ddd3db: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7149;

    // 0x141ddd3e5: sub rdx, rcx
    rdx = v9869;

    // 0x141ddd3e8: mov rsi, rdx
    rsi = v9877;

    // 0x141ddd3f8: mov r9, qword ptr [rbp - 0x38]
    r9 = v7227;

    // 0x141ddd400: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7691;

    // 0x141ddd407: sub rsi, rax
    rsi = t131;

    // 0x141ddd40a: sub rsi, rcx
    rsi = v9905;

    // 0x141ddd40d: sub rsi, rdx
    rsi = v9913;

    // 0x141ddd410: mov r10, rsi
    r10 = v9921;

    // 0x141ddd41d: add rsi, r10
    rsi = t132;

    // 0x141ddd427: add rax, rcx
    rax = v9941;

    // 0x141ddd42a: add rax, rdx
    rax = v9949;

    // 0x141ddd43e: add rcx, rsi
    rcx = v9967;

    // 0x141ddd452: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6493;

    // 0x141ddd472: lea rdx, [rsi + rcx]
    rdx = v10012;

    // 0x141ddd476: imul rdx, rdi
    rdx = v10014;

    // 0x141ddd48a: imul rdi, qword ptr [rbp - 0x10]
    rdi = v10030;

    // 0x141ddd495: imul rcx, r8
    rcx = v10050;

    // 0x141ddd4b4: sub rsi, r8
    rsi = v10062;

    // 0x141ddd4c8: sub rsi, r9
    rsi = v10092;

    // 0x141ddd4dc: add rax, qword ptr [rbp - 0x88]
    rax = v2922;

    // 0x141ddd4ec: add rax, r8
    rax = v10160;

    // 0x141ddd4ef: add rax, r9
    rax = v10168;

    // 0x141ddd4f2: add rax, r10
    rax = v10176;

    // 0x141ddd506: mov r12, r11
    r12 = v9549;

    // 0x141ddd510: pop rbp
    rbp = v2057;

    // 0x14293a5c7: mov rbp, rsp
    rbp = v10225;

    // 0x14293a5d1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14293a5d9: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14293a5e1: mov r14, qword ptr [r12 + 0x198]
    r14 = v9979;

    // 0x14293a61c: mov rdx, r13
    rdx = v10247;

    // 0x14293a642: imul r8, rsi
    r8 = v10334;

    // 0x14293a661: mov rdi, rax
    rdi = v10365;

    // 0x14293a667: mov r9, rdi
    r9 = v10369;

    // 0x14293a683: mov r9, qword ptr [r12 + 0xf0]
    r9 = v9040;

    // 0x14293a68f: add rcx, r10
    rcx = v10413;

    // 0x14293a69f: mov r10, r9
    r10 = v10421;

    // 0x14293a6a6: sub r8, r9
    r8 = v10437;

    // 0x14293a6ba: add r9, r10
    r9 = v10444;

    // 0x14293a6bd: mov r8, qword ptr [r12]
    r8 = v9551;

    // 0x14293a6c8: mov r8, qword ptr [r12 + 8]
    r8 = v9564;

    // 0x14293a6d1: mov r8, qword ptr [r12 + 0x30]
    r8 = v9577;

    // 0x14293a6da: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14293a6e6: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14293a713: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14293a71f: mov r8, qword ptr [r12 + 0x150]
    r8 = v9614;

    // 0x14293a72e: mov r8, qword ptr [r12 + 0x158]
    r8 = v9096;

    // 0x14293a73d: mov r8, qword ptr [r12 + 0x160]
    r8 = v9322;

    // 0x14293a74c: mov r8, qword ptr [r12 + 0x168]
    r8 = v9638;

    // 0x14293a75b: mov r8, qword ptr [r12 + 0x170]
    r8 = v9786;

    // 0x14293a7a5: imul r8, rsi
    r8 = v10705;

    // 0x14293a7d4: add rdx, rcx
    rdx = v10762;

    // 0x14293a817: imul rcx, rsi
    rcx = v10854;

    // 0x14293a841: mov rdx, rax
    rdx = v10806;

    // 0x14293a854: imul rdi, rsi
    rdi = v10927;

    // 0x14293a887: mov rdx, rax
    rdx = v10806;

    // 0x14293a89a: imul rdi, rsi
    rdi = v11002;

    // 0x14293a8b2: mov r9, r8
    r9 = v11031;

    // 0x14293a8e6: add rcx, r8
    rcx = v11078;

    // 0x14293a927: add rdi, r8
    rdi = v11155;

    // 0x14293a945: mov rcx, rax
    rcx = v10806;

    // 0x14293a967: add rdx, rdi
    rdx = v11232;

    // 0x14293a98c: mov rdi, rax
    rdi = v10806;

    // 0x14293a9a6: add rdx, r8
    rdx = v11296;

    // 0x14293a9cb: mov rdi, rax
    rdi = v10806;

    // 0x14293a9e5: add rdx, r8
    rdx = v11360;

    // 0x14293aa03: mov rdi, rax
    rdi = v10806;

    // 0x14293aa24: add rdx, r8
    rdx = v11413;

    // 0x14293aa31: imul r10, rdi
    r10 = t133;

    // 0x14293aa3f: add r10, qword ptr [rdi + rdx]
    r10 = v11442;

    // 0x14293aa6e: add rdi, rdx
    rdi = v11498;

    // 0x14293aa7f: mov r11, qword ptr [rbp - 0x60]
    r11 = v10421;

    // 0x14293aa83: mov rdx, r11
    rdx = v11527;

    // 0x14293aa86: xor rdx, rax
    rdx = v11525;

    // 0x14293aa8d: mov rcx, rdx
    rcx = v11538;

    // 0x14293aa94: mov rdi, rdx
    rdi = v11538;

    // 0x14293aaa1: mov r9, rdi
    r9 = v11567;

    // 0x14293aaae: mov r8, r11
    r8 = v11527;

    // 0x14293aab1: xor r8, rdi
    r8 = v11576;

    // 0x14293aab8: mov rcx, r8
    rcx = v11587;

    // 0x14293aabf: mov rdx, r8
    rdx = v11587;

    // 0x14293aade: mov rdi, r11
    rdi = v11527;

    // 0x14293aae1: xor rdi, rax
    rdi = v11631;

    // 0x14293aae8: mov rcx, rdi
    rcx = v11642;

    // 0x14293aaef: mov r8, rdi
    r8 = v11642;

    // 0x14293ab27: sete r10b
    r10 = t134;

    // 0x14293ab39: mov r8, r11
    r8 = v11527;

    // 0x14293ab3c: xor r8, rdi
    r8 = v11733;

    // 0x14293ab43: mov rcx, r8
    rcx = v11744;

    // 0x14293ab4a: mov r9, r8
    r9 = v11744;

    // 0x14293ab7d: mov r8, r11
    r8 = v11527;

    // 0x14293ab80: xor r8, rdi
    r8 = v11807;

    // 0x14293ab87: mov rcx, r8
    rcx = v11818;

    // 0x14293ab8e: mov r9, r8
    r9 = v11818;

    // 0x14293abcb: mov r9, rbx
    r9 = v11378;

    // 0x14293abce: xor r9, rdi
    r9 = v11902;

    // 0x14293abd5: mov rcx, r9
    rcx = v11913;

    // 0x14293abdc: mov r8, r9
    r8 = v11913;

    // 0x14293abf7: mov r10, rbx
    r10 = v11378;

    // 0x14293abfa: mov r13, rbx
    r13 = v11378;

    // 0x14293abfd: xor r10, r9
    r10 = v11953;

    // 0x14293ac04: mov rcx, r10
    rcx = v11966;

    // 0x14293ac0b: mov rdi, r10
    rdi = v11966;

    // 0x14293ac3c: sub rdx, rax
    rdx = v12039;

    // 0x14293ac46: imul rdx, rcx
    rdx = v12041;

    // 0x14293ac68: mov r10, rbx
    r10 = v11378;

    // 0x14293ac6b: xor r10, r8
    r10 = v12086;

    // 0x14293ac72: mov rcx, r10
    rcx = v12097;

    // 0x14293ac79: mov rbx, r10
    rbx = v12097;

    // 0x14293acb8: mov r8, r13
    r8 = v11957;

    // 0x14293acbb: xor r8, rsi
    r8 = v12173;

    // 0x14293acc2: mov rcx, r8
    rcx = v12195;

    // 0x14293acc9: mov r9, r8
    r9 = v12195;

    // 0x14293acf0: mov r10, rsi
    r10 = v12259;

    // 0x14293ad01: mov r8, r13
    r8 = v11957;

    // 0x14293ad04: xor r8, rsi
    r8 = v12267;

    // 0x14293ad0b: mov rcx, r8
    rcx = v12278;

    // 0x14293ad12: mov r9, r8
    r9 = v12278;

    // 0x14293ad37: add rdx, rax
    rdx = v12062;

    // 0x14293ad3a: mov rax, r9
    rax = v12338;

    // 0x14293ad51: add r13, rdx
    r13 = v12356;

    // 0x14293ad5e: mov r9, qword ptr [rbp - 0x90]
    r9 = v10643;

    // 0x14293ad65: mov rsi, r9
    rsi = v12398;

    // 0x14293ad68: xor rsi, rdx
    rsi = t135;

    // 0x14293ad6b: imul rsi, rdx
    rsi = t136;

    // 0x14293ad6f: mov rcx, rsi
    rcx = v12409;

    // 0x14293ad72: shr rcx, 0x3c
    rcx = t137;

    // 0x14293ad76: mov rax, rsi
    rax = v12409;

    // 0x14293ad79: shr rax, 0x20
    rax = t138;

    // 0x14293ad7d: shr rax, cl
    rax = t139;

    // 0x14293ad8a: mov r8, r9
    r8 = v12398;

    // 0x14293ad8d: mov r10, r9
    r10 = v12398;

    // 0x14293ad90: xor r8, rdi
    r8 = t140;

    // 0x14293ad93: imul r8, rdi
    r8 = t141;

    // 0x14293ad97: mov rcx, r8
    rcx = v12451;

    // 0x14293ad9a: shr rcx, 0x3c
    rcx = t142;

    // 0x14293ad9e: mov r9, r8
    r9 = v12451;

    // 0x14293ada1: shr r9, 0x20
    r9 = t143;

    // 0x14293ada5: shr r9, cl
    r9 = t144;

    // 0x14293ada8: xor rax, rsi
    rax = t145;

    // 0x14293adab: imul rax, rdx
    rax = t146;

    // 0x14293adaf: xor r9, r8
    r9 = t147;

    // 0x14293adb2: imul r9, rdi
    r9 = t148;

    // 0x14293adc6: mov r8, qword ptr [rbp - 0x88]
    r8 = v10363;

    // 0x14293ade8: mov r15, rdx
    r15 = v12560;

    // 0x14293adeb: xor r9, rax
    r9 = t149;

    // 0x14293adfb: sete bl
    rbx = t150;

    // 0x14293ae0b: mov rsi, r10
    rsi = v12442;

    // 0x14293ae0e: xor rsi, rdx
    rsi = t151;

    // 0x14293ae11: imul rsi, rdx
    rsi = t152;

    // 0x14293ae15: mov rcx, rsi
    rcx = v12600;

    // 0x14293ae18: shr rcx, 0x3c
    rcx = t153;

    // 0x14293ae1c: mov rdi, rsi
    rdi = v12600;

    // 0x14293ae1f: shr rdi, 0x20
    rdi = t154;

    // 0x14293ae23: shr rdi, cl
    rdi = t155;

    // 0x14293ae26: xor rdi, rsi
    rdi = t156;

    // 0x14293ae29: imul rdi, rdx
    rdi = t157;

    // 0x14293ae2d: xor rdi, rax
    rdi = t158;

    // 0x14293ae3f: sete dl
    rdx = t159;

    // 0x14293ae42: mov r14d, edx
    r14 = t160;

    // 0x14293ae52: mov rsi, r10
    rsi = v12442;

    // 0x14293ae55: xor rsi, rdx
    rsi = t161;

    // 0x14293ae58: imul rsi, rdx
    rsi = t162;

    // 0x14293ae5c: mov rcx, rsi
    rcx = v12687;

    // 0x14293ae5f: shr rcx, 0x3c
    rcx = t163;

    // 0x14293ae63: mov rdi, rsi
    rdi = v12687;

    // 0x14293ae66: shr rdi, 0x20
    rdi = t164;

    // 0x14293ae6a: shr rdi, cl
    rdi = t165;

    // 0x14293ae6d: xor rdi, rsi
    rdi = t166;

    // 0x14293ae70: imul rdi, rdx
    rdi = t167;

    // 0x14293ae74: and bl, r14b
    rbx = t168;

    // 0x14293ae7a: xor rdi, rax
    rdi = t169;

    // 0x14293ae8c: sete dl
    rdx = t170;

    // 0x14293ae8f: mov r8d, edx
    r8 = t171;

    // 0x14293ae9f: mov rdi, r10
    rdi = v12442;

    // 0x14293aea2: xor rdi, rsi
    rdi = t172;

    // 0x14293aea5: imul rdi, rsi
    rdi = t173;

    // 0x14293aea9: mov rcx, rdi
    rcx = v12788;

    // 0x14293aeac: shr rcx, 0x3c
    rcx = t174;

    // 0x14293aeb0: mov rdx, rdi
    rdx = v12788;

    // 0x14293aeb3: shr rdx, 0x20
    rdx = t175;

    // 0x14293aeb7: shr rdx, cl
    rdx = t176;

    // 0x14293aeba: xor rdx, rdi
    rdx = t177;

    // 0x14293aebd: imul rdx, rsi
    rdx = t178;

    // 0x14293aec1: xor rdx, rax
    rdx = t179;

    // 0x14293aecb: mov rax, rdx
    rax = v12828;

    // 0x14293aece: sub rax, r13
    rax = t180;

    // 0x14293aed1: sub rax, r15
    rax = v12848;

    // 0x14293aee2: mov r10, r11
    r10 = v11527;

    // 0x14293aee5: xor r10, rsi
    r10 = v12875;

    // 0x14293aeec: mov rcx, r10
    rcx = v12886;

    // 0x14293aef3: mov r9, r10
    r9 = v12886;

    // 0x14293af07: add r14, rax
    r14 = t181;

    // 0x14293af1b: mov r10, r11
    r10 = v11527;

    // 0x14293af1e: mov rdx, r11
    rdx = v11527;

    // 0x14293af21: xor r10, rax
    r10 = v12936;

    // 0x14293af28: mov rcx, r10
    rcx = v12949;

    // 0x14293af2f: mov rsi, r10
    rsi = v12949;

    // 0x14293af4e: mov rax, qword ptr [rbp - 0x68]
    rax = v10251;

    // 0x14293af54: mov rax, qword ptr [rbp - 0x98]
    rax = v11033;

    // 0x14293af61: add rdi, r13
    rdi = v12388;

    // 0x14293af9e: mov r10, rdx
    r10 = v12940;

    // 0x14293afa1: xor r10, r9
    r10 = v13086;

    // 0x14293afa8: mov rcx, r10
    rcx = v13097;

    // 0x14293afaf: mov rbx, r10
    rbx = v13097;

    // 0x14293afde: mov r9, r8
    r9 = v13172;

    // 0x14293aff2: mov r8, rdx
    r8 = v12940;

    // 0x14293aff5: xor r8, r10
    r8 = v13187;

    // 0x14293affc: mov rcx, r8
    rcx = v13198;

    // 0x14293b003: mov rbx, r8
    rbx = v13198;

    // 0x14293b03b: xor rdx, rbx
    rdx = v13278;

    // 0x14293b042: mov rcx, rdx
    rcx = v13287;

    // 0x14293b049: mov rax, rdx
    rax = v13287;

    // 0x14293b05d: mov r8, qword ptr [rbp - 0x28]
    r8 = v11506;

    // 0x14293b079: sub rax, qword ptr [rbp - 0x20]
    rax = v13351;

    // 0x14293b07d: sub rax, r14
    rax = v13359;

    // 0x14293b080: sub rax, r11
    rax = v13367;

    // 0x14293b097: add rdi, r11
    rdi = v13393;

    // 0x14293b0b2: add rax, rcx
    rax = v13411;

    // 0x14293b0b5: mov r13, rax
    r13 = v13432;

    // 0x14293b0bc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10500;

    // 0x14293b0c0: mov r8, qword ptr [rbp - 0x30]
    r8 = v10578;

    // 0x14293b0c4: sub rdi, r8
    rdi = t182;

    // 0x14293b0c7: mov r14, qword ptr [rbp - 0x70]
    r14 = v12547;

    // 0x14293b0cb: mov rax, r14
    rax = v13465;

    // 0x14293b0ce: or rax, qword ptr [rbp - 0x18]
    rax = v12049;

    // 0x14293b0d2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12991;

    // 0x14293b0d6: or rax, rbx
    rax = v13469;

    // 0x14293b0d9: mov rdx, rax
    rdx = v13478;

    // 0x14293b0dc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12309;

    // 0x14293b0e0: or rdx, rcx
    rdx = v13485;

    // 0x14293b0e7: imul rdx, rdi
    rdx = v13457;

    // 0x14293b0eb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10604;

    // 0x14293b0f2: xor r11, qword ptr [rbp - 0xb0]
    r11 = t183;

    // 0x14293b0f9: mov rsi, r11
    rsi = v13513;

    // 0x14293b0fc: sub rsi, r8
    rsi = t184;

    // 0x14293b0ff: lea r10, [rdx + r8]
    r10 = t185;

    // 0x14293b103: sub rsi, rdx
    rsi = t186;

    // 0x14293b106: sub rdi, rdx
    rdi = t187;

    // 0x14293b109: mov r8, qword ptr [rbp - 0x58]
    r8 = v13046;

    // 0x14293b111: add r10, rsi
    r10 = v13530;

    // 0x14293b114: mov rdx, rdi
    rdx = v13540;

    // 0x14293b117: sub rdx, rsi
    rdx = v13562;

    // 0x14293b122: add rdx, r10
    rdx = v13554;

    // 0x14293b125: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10210;

    // 0x14293b13d: mov r10, qword ptr [rbp - 0x68]
    r10 = v10251;

    // 0x14293b144: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10513;

    // 0x14293b148: sub rdi, rdx
    rdi = t188;

    // 0x14293b155: add rsi, rdi
    rsi = t189;

    // 0x14293b158: or r15, r8
    r15 = v13548;

    // 0x14293b15b: or rax, r15
    rax = v13478;

    // 0x14293b15e: mov r13, r15
    r13 = v13650;

    // 0x14293b165: or rax, rcx
    rax = v13657;

    // 0x14293b168: imul rax, rsi
    rax = v13642;

    // 0x14293b179: add rsi, rax
    rsi = t190;

    // 0x14293b18a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10526;

    // 0x14293b191: imul rax, rdx
    rax = t191;

    // 0x14293b1a2: imul r8, rdx
    r8 = t192;

    // 0x14293b1a6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12049;

    // 0x14293b1aa: or rdx, rcx
    rdx = v13738;

    // 0x14293b1ad: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11448;

    // 0x14293b1b4: imul rsi, rdx
    rsi = v13747;

    // 0x14293b1b8: mov r15, rdx
    r15 = v13740;

    // 0x14293b1bf: add rax, rsi
    rax = t193;

    // 0x14293b1c2: sub r8, rsi
    r8 = t194;

    // 0x14293b1c5: or r14, rbx
    r14 = v13476;

    // 0x14293b1cc: mov rsi, r13
    rsi = v13664;

    // 0x14293b1cf: or rsi, r14
    rsi = v13782;

    // 0x14293b1d6: add r8, rax
    r8 = v13766;

    // 0x14293b1dd: mov r14, r9
    r14 = v13595;

    // 0x14293b1e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v10539;

    // 0x14293b1e7: sub rax, qword ptr [rbp - 0x118]
    rax = t195;

    // 0x14293b1f8: add rax, rdx
    rax = t196;

    // 0x14293b1fb: mov rdi, qword ptr [rbp - 0x120]
    rdi = v10816;

    // 0x14293b209: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12008;

    // 0x14293b214: sub rdi, rdx
    rdi = v13856;

    // 0x14293b217: add rdi, qword ptr [rbp - 0xe0]
    rdi = v13870;

    // 0x14293b21e: sub rax, rdx
    rax = v13846;

    // 0x14293b221: add rdx, qword ptr [rbp - 0x128]
    rdx = v10868;

    // 0x14293b228: imul rdi, r15
    rdi = v13878;

    // 0x14293b22c: sub rax, rdi
    rax = t197;

    // 0x14293b236: add rdx, rax
    rdx = v13922;

    // 0x14293b24a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v10565;

    // 0x14293b251: sub rdi, r13
    rdi = v13949;

    // 0x14293b259: mov r8, qword ptr [rbp - 0x148]
    r8 = v10552;

    // 0x14293b260: sbb r8, rcx
    r8 = v13961;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    rax = t198;

    // 0x14293b266: and al, byte ptr [rbp - 2]
    rax = t199;

    // 0x14293b269: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10363;

    // 0x14293b270: and al, dl
    rax = t200;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    rbx = t201;

    // 0x14293b27c: mov r15, r10
    r15 = v13621;

    // 0x14293b288: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11033;

    // 0x14293b296: mov r12, qword ptr [rbp - 0xd0]
    r12 = v13172;

    // 0x14293b2e9: add rdx, r8
    rdx = v14153;

    // 0x14293b2ec: add rax, r13
    rax = v13947;

    // 0x14293b306: or rsi, rax
    rsi = v14215;

    // 0x14293b321: add r8, rdx
    r8 = v14230;

    // 0x14293b330: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10591;

    // 0x14293b337: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11250;

    // 0x14293b33e: sub r8, rdx
    r8 = v14255;

    // 0x14293b341: mov r9, qword ptr [rbp - 0x30]
    r9 = v13782;

    // 0x14293b345: or rax, r9
    rax = v14267;

    // 0x14293b34c: sub r11, rdx
    r11 = v13513;

    // 0x14293b34f: add rdx, rax
    rdx = v14276;

    // 0x14293b352: sub r11, rax
    r11 = v14280;

    // 0x14293b355: sub r8, rax
    r8 = v14259;

    // 0x14293b358: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13046;

    // 0x14293b360: add rdx, r11
    rdx = v14314;

    // 0x14293b363: mov rax, r8
    rax = v14304;

    // 0x14293b366: sub rax, r11
    rax = v14326;

    // 0x14293b369: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13421;

    // 0x14293b371: add rax, rdx
    rax = v14318;

    // 0x14293b37b: mov rax, qword ptr [rbp - 0xb8]
    rax = v10604;

    // 0x14293b382: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11314;

    // 0x14293b389: sub rax, rcx
    rax = v14361;

    // 0x14293b390: add rax, rcx
    rax = v14363;

    // 0x14293b393: mov r8, rax
    r8 = v14377;

    // 0x14293b396: mov r11, qword ptr [rbp - 0x158]
    r11 = v10617;

    // 0x14293b39d: mov rax, r11
    rax = v14387;

    // 0x14293b3bf: mov r10, qword ptr [rbp - 0x160]
    r10 = v10630;

    // 0x14293b3ce: add rsi, rdx
    rsi = v14404;

    // 0x14293b3d1: add rsi, rcx
    rsi = v14397;

    // 0x14293b3d4: add rax, r11
    rax = v14387;

    // 0x14293b3fc: mov r8, qword ptr [rbp - 0x150]
    r8 = v10249;

    // 0x14293b406: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10643;

    // 0x14293b40d: sub rsi, rax
    rsi = t202;

    // 0x14293b41a: add rsi, rcx
    rsi = t203;

    // 0x14293b41d: mov r10, qword ptr [rbp - 0x38]
    r10 = v13489;

    // 0x14293b421: imul r10, rsi
    r10 = v14514;

    // 0x14293b425: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10539;

    // 0x14293b42c: sub rdx, rax
    rdx = t204;

    // 0x14293b42f: sub rdx, r10
    rdx = t205;

    // 0x14293b432: add rdx, rcx
    rdx = t206;

    // 0x14293b439: sub rsi, r10
    rsi = t207;

    // 0x14293b43c: sub rsi, rdx
    rsi = v14558;

    // 0x14293b443: add r10, rax
    r10 = t208;

    // 0x14293b446: add r10, rdx
    r10 = v14578;

    // 0x14293b453: add rax, r10
    rax = t209;

    // 0x14293b456: add rax, rsi
    rax = v14596;

    // 0x14293b460: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10487;

    // 0x14293b467: mov rax, qword ptr [rbp - 0x110]
    rax = v11682;

    // 0x14293b471: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13320;

    // 0x14293b47b: mov rdi, rax
    rdi = v14627;

    // 0x14293b48b: mov r10, qword ptr [rbp - 0x18]
    r10 = v13740;

    // 0x14293b48f: imul rax, r10
    rax = v14649;

    // 0x14293b4c7: add rcx, rdx
    rcx = v14716;

    // 0x14293b4e1: mov rdx, rsi
    rdx = v14748;

    // 0x14293b506: add rdx, qword ptr [rbp - 0xe8]
    rdx = t210;

    // 0x14293b50d: sub rdx, rsi
    rdx = v14790;

    // 0x14293b51a: add rdi, rdx
    rdi = t211;

    // 0x14293b522: add rsi, rax
    rsi = v14741;

    // 0x14293b532: add rax, rdi
    rax = v14830;

    // 0x14293b552: add rcx, rax
    rcx = v14760;

    // 0x14293b566: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12008;

    // 0x14293b589: add rdx, rcx
    rdx = v14904;

    // 0x14293b58c: imul rdx, r10
    rdx = v14906;

    // 0x14293b5a4: sub rcx, rsi
    rcx = v14918;

    // 0x14293b5b9: add rax, r8
    rax = v14492;

    // 0x14293b5bf: add rax, rsi
    rax = v14970;

    // 0x14293b5c2: add rax, rdi
    rax = v14978;

    // 0x14293b5d6: mov r12, r14
    r12 = v13832;

    // 0x14293b5e0: pop rbp
    rbp = v10220;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14838;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14871;

    // 0x14038d65a: mov rsp, r12
    rsp = v15012;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;

    // 0x14038d691: mov r12, rsp
    r12 = v15832;

    // 0x1419d37e4: mov rbp, rsp
    rbp = v15924;

    // 0x1419d3802: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v15885;

    // 0x1419d3886: mov rsi, r13
    rsi = v15959;

    // 0x1419d3889: xor rsi, r8
    rsi = v16089;

    // 0x1419d3890: mov rcx, rsi
    rcx = v16100;

    // 0x1419d3897: mov rdi, rsi
    rdi = v16100;

    // 0x1419d38ae: mov r10, r13
    r10 = v15959;

    // 0x1419d38b1: xor r10, r9
    r10 = v16136;

    // 0x1419d38b8: mov rcx, r10
    rcx = v16147;

    // 0x1419d38bf: mov rax, r10
    rax = v16147;

    // 0x1419d38d7: mov rsi, rax
    rsi = v16187;

    // 0x1419d38fe: mov r8, r13
    r8 = v15959;

    // 0x1419d3901: xor r8, rdi
    r8 = v16240;

    // 0x1419d3908: mov rcx, r8
    rcx = v16251;

    // 0x1419d390f: mov r9, r8
    r9 = v16251;

    // 0x1419d3951: mov r8, r13
    r8 = v15959;

    // 0x1419d3954: xor r8, rdi
    r8 = v16349;

    // 0x1419d395b: mov rcx, r8
    rcx = v16360;

    // 0x1419d3962: mov r9, r8
    r9 = v16360;

    // 0x1419d39a9: mov r9, rax
    r9 = v16457;

    // 0x1419d39ac: xor r9, r8
    r9 = v16459;

    // 0x1419d39b3: mov rcx, r9
    rcx = v16470;

    // 0x1419d39ba: mov rdi, r9
    rdi = v16470;

    // 0x1419d39ce: mov r11, rax
    r11 = v16457;

    // 0x1419d39d1: xor r11, r10
    r11 = v16499;

    // 0x1419d39d8: mov rcx, r11
    rcx = v16510;

    // 0x1419d39df: mov r14, r11
    r14 = v16510;

    // 0x1419d3a15: mov r9, rax
    r9 = v16457;

    // 0x1419d3a18: xor r9, rdi
    r9 = v16577;

    // 0x1419d3a1f: mov rcx, r9
    rcx = v16599;

    // 0x1419d3a26: mov r10, r9
    r10 = v16599;

    // 0x1419d3a68: xor rax, r9
    rax = v16686;

    // 0x1419d3a6f: mov rcx, rax
    rcx = v16695;

    // 0x1419d3a76: mov r11, rax
    r11 = v16695;

    // 0x1419d3aab: mov rax, r9
    rax = v16765;

    // 0x1419d3abf: mov r9, r13
    r9 = v15959;

    // 0x1419d3ac2: xor r9, r8
    r9 = v16785;

    // 0x1419d3ac9: mov rcx, r9
    rcx = v16796;

    // 0x1419d3ad0: mov r11, r9
    r11 = v16796;

    // 0x1419d3ae4: mov r14, r13
    r14 = v15959;

    // 0x1419d3ae7: xor r14, r10
    r14 = v16825;

    // 0x1419d3aee: mov rcx, r14
    rcx = v16836;

    // 0x1419d3af9: mov r12, r14
    r12 = v16836;

    // 0x1419d3b2b: mov r10, r13
    r10 = v15959;

    // 0x1419d3b2e: xor r10, r8
    r10 = v16914;

    // 0x1419d3b35: mov rcx, r10
    rcx = v16925;

    // 0x1419d3b3c: mov r14, r10
    r14 = v16925;

    // 0x1419d3b60: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15980;

    // 0x1419d3b7b: mov r14, r13
    r14 = v15959;

    // 0x1419d3b7e: xor r14, r10
    r14 = v17001;

    // 0x1419d3b85: mov rcx, r14
    rcx = v17012;

    // 0x1419d3b8c: mov r12, r14
    r12 = v17012;

    // 0x1419d3bd0: mov rdi, rcx
    rdi = v17100;

    // 0x1419d3bd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v16076;

    // 0x1419d3bd7: or rdi, r9
    rdi = v17115;

    // 0x1419d3bec: or rcx, qword ptr [rbp - 0x18]
    rcx = v16444;

    // 0x1419d3bf4: or rcx, qword ptr [rbp - 0x20]
    rcx = v17155;

    // 0x1419d3bf8: or rcx, r10
    rcx = v17162;

    // 0x1419d3bfb: or rdi, rax
    rdi = v17117;

    // 0x1419d3c0b: imul rcx, rdi
    rcx = v17190;

    // 0x1419d3c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15841;

    // 0x1419d3c2f: mov rdi, qword ptr [rcx]
    rdi = v15864;

    // 0x1419d3c39: mov rax, qword ptr [rcx + 8]
    rax = v13587;

    // 0x1419d3c44: mov rax, qword ptr [rcx + 0x30]
    rax = v13698;

    // 0x1419d3c4f: mov rax, qword ptr [rcx + 0x50]
    rax = v13813;

    // 0x1419d3c73: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1419d3c7e: mov rax, qword ptr [rcx + 0x170]
    rax = v14604;

    // 0x1419d3ca8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15946;

    // 0x1419d3cac: mov rdx, rdi
    rdx = v17360;

    // 0x1419d3cfb: mov r10, rdi
    r10 = v17360;

    // 0x1419d3d2b: imul rdi, rdx
    rdi = v17472;

    // 0x1419d3d59: add rcx, r8
    rcx = v17557;

    // 0x1419d3d66: mov r9, rbx
    r9 = v15961;

    // 0x1419d3d9d: add rdi, r8
    rdi = v17629;

    // 0x1419d3db8: mov r8, r13
    r8 = v15959;

    // 0x1419d3dbb: xor r8, rdi
    r8 = v17658;

    // 0x1419d3dc2: mov rcx, r8
    rcx = v17669;

    // 0x1419d3dc9: mov rdx, r8
    rdx = v17669;

    // 0x1419d3de0: mov r14, r13
    r14 = v15959;

    // 0x1419d3de3: xor r14, rbx
    r14 = v17705;

    // 0x1419d3dea: mov rcx, r14
    rcx = v17716;

    // 0x1419d3df1: mov r8, r14
    r8 = v17716;

    // 0x1419d3e13: mov r14, r13
    r14 = v15959;

    // 0x1419d3e16: xor r14, rbx
    r14 = v17767;

    // 0x1419d3e1d: mov rcx, r14
    rcx = v17778;

    // 0x1419d3e24: mov r12, r14
    r12 = v17778;

    // 0x1419d3e5c: mov r14, r13
    r14 = v15959;

    // 0x1419d3e5f: xor r14, rbx
    r14 = v17844;

    // 0x1419d3e66: mov rcx, r14
    rcx = v17855;

    // 0x1419d3e6d: mov r12, r14
    r12 = v17855;

    // 0x1419d3ea0: mov r14, r13
    r14 = v15959;

    // 0x1419d3ea3: xor r14, r8
    r14 = v17927;

    // 0x1419d3eaa: mov rcx, r14
    rcx = v17938;

    // 0x1419d3eb1: mov r12, r14
    r12 = v17938;

    // 0x1419d3ef0: sub rdi, rdx
    rdi = v18035;

    // 0x1419d3efe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16318;

    // 0x1419d3f11: mov r10, qword ptr [rbp - 0x40]
    r10 = v16431;

    // 0x1419d3f26: mov r8, r13
    r8 = v15959;

    // 0x1419d3f29: xor r8, rax
    r8 = v18097;

    // 0x1419d3f30: mov rcx, r8
    rcx = v18108;

    // 0x1419d3f37: mov rsi, r8
    rsi = v18108;

    // 0x1419d3f53: add rdi, rdx
    rdi = v18011;

    // 0x1419d3f56: mov rax, rsi
    rax = v18148;

    // 0x1419d3f59: sub rax, rdi
    rax = v18174;

    // 0x1419d3f6d: add rsi, rdi
    rsi = v18166;

    // 0x1419d3f91: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16457;

    // 0x1419d3f95: xor rcx, rdx
    rcx = v18228;

    // 0x1419d3fa6: xor rdx, rdi
    rdx = v18256;

    // 0x1419d3fad: mov rcx, rdx
    rcx = v18265;

    // 0x1419d3fb4: mov rax, rdx
    rax = v18265;

    // 0x1419d3fd6: sub rdx, rsi
    rdx = v18312;

    // 0x1419d3fd9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v17100;

    // 0x1419d3fe4: mov rdi, rax
    rdi = v18305;

    // 0x1419d3fe7: sub rdi, rsi
    rdi = v18328;

    // 0x1419d3fea: sub rdi, rdx
    rdi = v18330;

    // 0x1419d3ff7: mov r12, r13
    r12 = v15959;

    // 0x1419d3ffa: mov r14, r13
    r14 = v15959;

    // 0x1419d3ffd: xor r14, r8
    r14 = v18346;

    // 0x1419d4004: mov rcx, r14
    rcx = v18359;

    // 0x1419d400b: mov r15, r14
    r15 = v18359;

    // 0x1419d402c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v16765;

    // 0x1419d403b: add rdi, rsi
    rdi = v18198;

    // 0x1419d403e: sub r15, rsi
    r15 = v18409;

    // 0x1419d4041: sub r15, rdx
    r15 = v18432;

    // 0x1419d4044: sub r15, rcx
    r15 = v18440;

    // 0x1419d4051: sub rcx, rdi
    rcx = v18456;

    // 0x1419d4054: mov r11, qword ptr [rbp - 0xc8]
    r11 = v17135;

    // 0x1419d405f: sub r15, rcx
    r15 = v18448;

    // 0x1419d406f: add rdi, qword ptr [rbp - 0x88]
    rdi = v17223;

    // 0x1419d4076: add rdi, rcx
    rdi = v18490;

    // 0x1419d4086: mov rbx, qword ptr [rbp - 0x68]
    rbx = v17082;

    // 0x1419d408e: add r13, rdx
    r13 = v18508;

    // 0x1419d4095: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16227;

    // 0x1419d409d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v17117;

    // 0x1419d40a8: or r14, rcx
    r14 = v18552;

    // 0x1419d40b8: sub rcx, r12
    rcx = v18568;

    // 0x1419d40d6: mov rdx, qword ptr [rbp - 8]
    rdx = v18148;

    // 0x1419d40e8: sub rax, rdi
    rax = v18631;

    // 0x1419d40f8: or r14, r8
    r14 = v18559;

    // 0x1419d410d: sub rdi, r15
    rdi = v18670;

    // 0x1419d4120: or r8, r10
    r8 = v18322;

    // 0x1419d4123: mov rax, qword ptr [rbp - 0x80]
    rax = v17301;

    // 0x1419d4127: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17236;

    // 0x1419d412e: sub rax, rsi
    rax = t220;

    // 0x1419d4131: mov r10, qword ptr [rbp - 0x30]
    r10 = v18017;

    // 0x1419d4143: imul rdx, rsi
    rdx = t221;

    // 0x1419d4147: sub rdx, rax
    rdx = v18739;

    // 0x1419d414a: mov r12, qword ptr [rbp - 0x40]
    r12 = v18079;

    // 0x1419d4152: mov rcx, qword ptr [rbp - 0x108]
    rcx = v16012;

    // 0x1419d4159: sub rcx, rsi
    rcx = t222;

    // 0x1419d415c: sub rcx, rax
    rcx = v18759;

    // 0x1419d415f: add rax, rdx
    rax = v18753;

    // 0x1419d4162: sub rcx, rdx
    rcx = v18767;

    // 0x1419d4165: lea rdx, [rax + rsi]
    rdx = v18721;

    // 0x1419d416c: mov rsi, rax
    rsi = v18793;

    // 0x1419d4173: add rdx, rsi
    rdx = v18791;

    // 0x1419d4176: sub rcx, rsi
    rcx = v18783;

    // 0x1419d4179: sub rax, rsi
    rax = v18793;

    // 0x1419d4180: add rdx, rcx
    rdx = v18807;

    // 0x1419d4183: sub rax, rcx
    rax = v18823;

    // 0x1419d418a: add rax, rdx
    rax = v18835;

    // 0x1419d418d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15841;

    // 0x1419d4198: mov r13, rcx
    r13 = v18863;

    // 0x1419d41a9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v17249;

    // 0x1419d41b0: imul rdx, r9
    rdx = t223;

    // 0x1419d41b4: mov rcx, r14
    rcx = v18657;

    // 0x1419d41b7: imul rcx, r9
    rcx = v18893;

    // 0x1419d41c5: mov r14, rcx
    r14 = v18901;

    // 0x1419d41c8: imul r14, rsi
    r14 = t224;

    // 0x1419d41cc: add r14, rdx
    r14 = t225;

    // 0x1419d41cf: imul rcx, rax
    rcx = t226;

    // 0x1419d41d7: imul rax, r9
    rax = t227;

    // 0x1419d41db: imul r9, rsi
    r9 = t228;

    // 0x1419d41df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17275;

    // 0x1419d41e3: add rax, rsi
    rax = v18927;

    // 0x1419d41e6: add rax, rcx
    rax = t229;

    // 0x1419d41e9: add r9, rcx
    r9 = t230;

    // 0x1419d41f0: mov rcx, r11
    rcx = v18466;

    // 0x1419d41f3: add r14, rax
    r14 = v18913;

    // 0x1419d41f6: sub r9, rax
    r9 = v18953;

    // 0x1419d41fd: add r9, r14
    r9 = v18967;

    // 0x1419d4204: mov r11, qword ptr [rbp - 0x60]
    r11 = v18348;

    // 0x1419d420b: mov r9, rsi
    r9 = v18935;

    // 0x1419d420e: sub rdx, rsi
    rdx = v19008;

    // 0x1419d4211: mov rsi, r10
    rsi = v18731;

    // 0x1419d4226: sub rax, rdx
    rax = v19028;

    // 0x1419d422d: add rax, rdx
    rax = v19022;

    // 0x1419d4230: mov rdx, qword ptr [rbp - 0x90]
    rdx = v17579;

    // 0x1419d4241: or r10, qword ptr [rbp - 0x70]
    r10 = v16076;

    // 0x1419d424f: mov rdx, rsi
    rdx = v19020;

    // 0x1419d4256: mov r14, rsi
    r14 = v19020;

    // 0x1419d4267: mov rsi, rdx
    rsi = v19084;

    // 0x1419d426a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17409;

    // 0x1419d426e: sub rdx, r11
    rdx = v19090;

    // 0x1419d4271: sub rdx, r15
    rdx = v19092;

    // 0x1419d4274: sub rdx, rdi
    rdx = v19100;

    // 0x1419d427f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17314;

    // 0x1419d4283: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18238;

    // 0x1419d4287: sub rdx, rbx
    rdx = t231;

    // 0x1419d428e: mov r15, r12
    r15 = v18751;

    // 0x1419d4291: or r10, r12
    r10 = v19065;

    // 0x1419d4294: or r10, r8
    r10 = v19156;

    // 0x1419d4297: imul r10, rdx
    r10 = v19135;

    // 0x1419d429b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v17262;

    // 0x1419d42a2: sub r12, rbx
    r12 = t232;

    // 0x1419d42a5: sub r12, r10
    r12 = t233;

    // 0x1419d42b6: add r11, rsi
    r11 = v19196;

    // 0x1419d42bd: sub rsi, r11
    rsi = v19088;

    // 0x1419d42ca: add r13, rsi
    r13 = v19218;

    // 0x1419d42d1: sub rsi, r13
    rsi = v19210;

    // 0x1419d42de: add rdx, rsi
    rdx = v19240;

    // 0x1419d42e5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v17082;

    // 0x1419d42e9: or rcx, rbx
    rcx = v19254;

    // 0x1419d42ec: or rcx, r8
    rcx = v18712;

    // 0x1419d42ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v17275;

    // 0x1419d42f3: add r8, rax
    r8 = v19044;

    // 0x1419d42fd: add rax, r8
    rax = v19272;

    // 0x1419d4300: mov r8, qword ptr [rbp - 0x48]
    r8 = v15841;

    // 0x1419d430b: add rdi, qword ptr [rbp - 0x18]
    rdi = v18664;

    // 0x1419d430f: add rdi, qword ptr [rbp - 0x50]
    rdi = v19116;

    // 0x1419d4313: mov rax, qword ptr [rbp - 0x60]
    rax = v18348;

    // 0x1419d4317: add rax, rdi
    rax = v19321;

    // 0x1419d4321: add rdi, rax
    rdi = v19331;

    // 0x1419d432b: or r14, r15
    r14 = v19154;

    // 0x1419d432e: or r14, rcx
    r14 = v19263;

    // 0x1419d4331: mov rax, qword ptr [rbp - 0x80]
    rax = v17301;

    // 0x1419d4335: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v17327;

    // 0x1419d433c: sub rax, rcx
    rax = v19384;

    // 0x1419d4343: add r14, rcx
    r14 = v19386;

    // 0x1419d434d: mov rax, qword ptr [rbp - 0x100]
    rax = v17208;

    // 0x1419d435b: mov rax, qword ptr [rbp - 0x10]
    rax = v18238;

    // 0x1419d435f: add rax, r10
    rax = t234;

    // 0x1419d4362: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19135;

    // 0x1419d4369: add rax, r12
    rax = v19434;

    // 0x1419d436c: sub rcx, r12
    rcx = v19444;

    // 0x1419d4373: add rcx, rax
    rcx = v19452;

    // 0x1419d437d: mov rax, qword ptr [rbp - 8]
    rax = v18148;

    // 0x1419d4388: add rax, qword ptr [rbp - 0x28]
    rax = v19493;

    // 0x1419d438c: mov rcx, rax
    rcx = v19501;

    // 0x1419d439c: add rax, qword ptr [rbp - 0x20]
    rax = v19513;

    // 0x1419d43a7: mov r12, r8
    r12 = v19300;

    // 0x1419d43aa: sub rsi, rdx
    rsi = v19232;

    // 0x1419d43b7: add rax, rsi
    rax = v19550;

    // 0x1419d43be: add r9, qword ptr [rbp - 0xe8]
    r9 = v17288;

    // 0x1419d43c5: add r9, r11
    r9 = v19564;

    // 0x1419d43c8: add r9, r13
    r9 = v19572;

    // 0x1419d43cb: add r9, rdx
    r9 = v19580;

    // 0x1419d43ce: add r9, rax
    r9 = v19588;

    // 0x1419d43e9: pop rbp
    rbp = v15022;

    // 0x140437f55: mov rsp, r12
    rsp = v19540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18855;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18987;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13813;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19292;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9590;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19351;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19400;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19419;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19472;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437f65: ret
    rsp = 0x7fff001ff190;

    // 0x14040bb06: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14040bb0b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14040bb15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141012ae4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141012af5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ddbcb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ddbcc3: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x141ddbccf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t319;
    *(uint8_t*)0x7fff001fed0e = t320;
    *(uint8_t*)0x7fff001fed0d = t321;
    *(uint8_t*)0x7fff001fed0c = t322;
    *(uint8_t*)0x7fff001fed0b = t323;
    *(uint8_t*)0x7fff001fed0a = t324;
    *(uint8_t*)0x7fff001fed09 = t325;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x141ddbcdb: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t326;
    *(uint8_t*)0x7fff001fec4e = t327;
    *(uint8_t*)0x7fff001fec4d = t328;
    *(uint8_t*)0x7fff001fec4c = t329;
    *(uint8_t*)0x7fff001fec4b = t330;
    *(uint8_t*)0x7fff001fec4a = t331;
    *(uint8_t*)0x7fff001fec49 = t332;
    *(uint64_t*)0x7fff001fec48 = v2818;

    // 0x141ddbd04: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd00f25c1f609017b;

    // 0x141ddbd1b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd00f25c1f609017c;

    // 0x141ddbd3c: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x141ddbd5e: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2922;

    // 0x141ddbd7a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x141ddbd86: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x141ddbd92: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t333;
    *(uint8_t*)0x7fff001fec5e = t334;
    *(uint8_t*)0x7fff001fec5d = t335;
    *(uint8_t*)0x7fff001fec5c = t336;
    *(uint8_t*)0x7fff001fec5b = t337;
    *(uint8_t*)0x7fff001fec5a = t338;
    *(uint8_t*)0x7fff001fec59 = t339;
    *(uint64_t*)0x7fff001fec58 = v2967;

    // 0x141ddbda9: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v2982;

    // 0x141ddbdb5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t347;
    *(uint8_t*)0x7fff001fedce = t348;
    *(uint8_t*)0x7fff001fedcd = t349;
    *(uint8_t*)0x7fff001fedcc = t350;
    *(uint8_t*)0x7fff001fedcb = t351;
    *(uint8_t*)0x7fff001fedca = t352;
    *(uint8_t*)0x7fff001fedc9 = t353;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x141ddbdc1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t354;
    *(uint8_t*)0x7fff001fed06 = t355;
    *(uint8_t*)0x7fff001fed05 = t356;
    *(uint8_t*)0x7fff001fed04 = t357;
    *(uint8_t*)0x7fff001fed03 = t358;
    *(uint8_t*)0x7fff001fed02 = t359;
    *(uint8_t*)0x7fff001fed01 = t360;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x141ddbdd0: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3021;

    // 0x141ddbddf: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3034;

    // 0x141ddbdee: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x141ddbdf5: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t361;
    *(uint8_t*)0x7fff001fec46 = t362;
    *(uint8_t*)0x7fff001fec45 = t363;
    *(uint8_t*)0x7fff001fec44 = t364;
    *(uint8_t*)0x7fff001fec43 = t365;
    *(uint8_t*)0x7fff001fec42 = t366;
    *(uint8_t*)0x7fff001fec41 = t367;
    *(uint64_t*)0x7fff001fec40 = v3047;

    // 0x141ddbe01: mov qword ptr [rsi + r11], r10
    *(uint8_t*)0x7fff001fece7 = t340;
    *(uint8_t*)0x7fff001fece6 = t341;
    *(uint8_t*)0x7fff001fece5 = t342;
    *(uint8_t*)0x7fff001fece4 = t343;
    *(uint8_t*)0x7fff001fece3 = t344;
    *(uint8_t*)0x7fff001fece2 = t345;
    *(uint8_t*)0x7fff001fece1 = t346;
    *(uint64_t*)0x7fff001fece0 = v2982;

    // 0x141ddbe26: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fece7 = t326;
    *(uint8_t*)0x7fff001fece6 = t327;
    *(uint8_t*)0x7fff001fece5 = t328;
    *(uint8_t*)0x7fff001fece4 = t329;
    *(uint8_t*)0x7fff001fece3 = t330;
    *(uint8_t*)0x7fff001fece2 = t331;
    *(uint8_t*)0x7fff001fece1 = t332;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x141ddbe4b: mov qword ptr [rsi + r11], rax
    *(uint8_t*)0x7fff001fece7 = t368;
    *(uint8_t*)0x7fff001fece6 = t369;
    *(uint8_t*)0x7fff001fece5 = t370;
    *(uint8_t*)0x7fff001fece4 = t371;
    *(uint8_t*)0x7fff001fece3 = t372;
    *(uint8_t*)0x7fff001fece2 = t373;
    *(uint8_t*)0x7fff001fece1 = t374;
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x141ddbed4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3301;

    // 0x141ddbede: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3321;

    // 0x141ddbee5: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x15;
    *(uint8_t*)0x7fff001fec66 = 0x29;
    *(uint8_t*)0x7fff001fec65 = 0xdc;
    *(uint8_t*)0x7fff001fec64 = 0xb7;
    *(uint8_t*)0x7fff001fec63 = 0xc4;
    *(uint8_t*)0x7fff001fec62 = 0xb9;
    *(uint8_t*)0x7fff001fec61 = 0x3d;
    *(uint64_t*)0x7fff001fec60 = v3340;

    // 0x141ddbeef: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t375;
    *(uint8_t*)0x7fff001fec6e = t376;
    *(uint8_t*)0x7fff001fec6d = t377;
    *(uint8_t*)0x7fff001fec6c = t378;
    *(uint8_t*)0x7fff001fec6b = t379;
    *(uint8_t*)0x7fff001fec6a = t380;
    *(uint8_t*)0x7fff001fec69 = t381;
    *(uint64_t*)0x7fff001fec68 = v3359;

    // 0x141ddbf15: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3393;

    // 0x141ddbf36: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddbf4c: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2980;

    // 0x141ddbf75: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3422;

    // 0x141ddbf86: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddbf8d: mov dword ptr [rbp - 0x114], r9d
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x141ddbfcf: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddbfda: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x141ddbffc: cmp r15, r9
    *(bytes<0>*)<sym> = 0x147fece3c6f9fbb7;

    // 0x141ddc012: cmp r15, r9
    *(bytes<0>*)<sym> = 0x147fece3c6f9fbb8;

    // 0x141ddc026: mov qword ptr [r10 + rdx], r9
    *(uint8_t*)0x7fff001fece7 = t382;
    *(uint8_t*)0x7fff001fece6 = t383;
    *(uint8_t*)0x7fff001fece5 = t384;
    *(uint8_t*)0x7fff001fece4 = t385;
    *(uint8_t*)0x7fff001fece3 = t386;
    *(uint8_t*)0x7fff001fece2 = t387;
    *(uint8_t*)0x7fff001fece1 = t388;
    *(uint64_t*)0x7fff001fece0 = v3693;

    // 0x141ddc03a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3712;

    // 0x141ddc084: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2868;

    // 0x141ddc0ab: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fece0 = v3871;

    // 0x141ddc0d6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3916;

    // 0x141ddc0e7: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x4b;
    *(uint8_t*)0x7fff001fec96 = 0xd2;
    *(uint8_t*)0x7fff001fec95 = 0x41;
    *(uint8_t*)0x7fff001fec94 = 0x55;
    *(uint8_t*)0x7fff001fec93 = 0x3;
    *(uint8_t*)0x7fff001fec92 = 0xa6;
    *(uint8_t*)0x7fff001fec91 = 0xeb;
    *(uint64_t*)0x7fff001fec90 = v3904;

    // 0x141ddc160: mov dword ptr [rdi + rdx], esi
    *(uint32_t*)0x7fff001fece0 = 0xd0fc1fd7;

    // 0x141ddc295: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4478;

    // 0x141ddc2a6: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xd0;
    *(uint8_t*)0x7fff001fec72 = 0xfc;
    *(uint8_t*)0x7fff001fec71 = 0x1f;
    *(uint64_t*)0x7fff001fec70 = v4499;

    // 0x141ddc2b9: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4522;

    // 0x141ddc2d2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4553;

    // 0x141ddc2d9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4572;

    // 0x141ddc2f7: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4602;

    // 0x141ddc342: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v3939;

    // 0x141ddc34d: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4671;

    // 0x141ddc354: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3656;

    // 0x141ddc369: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4662;

    // 0x141ddc37d: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v4000;

    // 0x141ddc3a8: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4807;

    // 0x141ddc3b5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4834;

    // 0x141ddc3c6: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x3;
    *(uint8_t*)0x7fff001fec8e = 0xc9;
    *(uint8_t*)0x7fff001fec8d = 0x98;
    *(uint8_t*)0x7fff001fec8c = 0x24;
    *(uint8_t*)0x7fff001fec8b = 0x4c;
    *(uint8_t*)0x7fff001fec8a = 0xd;
    *(uint8_t*)0x7fff001fec89 = 0x96;
    *(uint64_t*)0x7fff001fec88 = v4855;

    // 0x141ddc3e0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xbd;
    *(uint8_t*)0x7fff001fec86 = 0x11;
    *(uint8_t*)0x7fff001fec85 = 0xec;
    *(uint8_t*)0x7fff001fec84 = 0x7b;
    *(uint8_t*)0x7fff001fec83 = 0xc3;
    *(uint8_t*)0x7fff001fec82 = 0xf9;
    *(uint8_t*)0x7fff001fec81 = 0xcb;
    *(uint64_t*)0x7fff001fec80 = v4885;

    // 0x141ddc3f9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t389;
    *(uint8_t*)0x7fff001fee0e = t390;
    *(uint8_t*)0x7fff001fee0d = t391;
    *(uint8_t*)0x7fff001fee0c = t392;
    *(uint8_t*)0x7fff001fee0b = t393;
    *(uint8_t*)0x7fff001fee0a = t394;
    *(uint8_t*)0x7fff001fee09 = t395;
    *(uint64_t*)0x7fff001fee08 = v4920;

    // 0x141ddc45c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5049;

    // 0x141ddc4e6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x60;
    *(uint8_t*)0x7fff001feca6 = 0xa1;
    *(uint8_t*)0x7fff001feca5 = 0xf9;
    *(uint8_t*)0x7fff001feca4 = 0x3f;
    *(uint8_t*)0x7fff001feca3 = 0x96;
    *(uint8_t*)0x7fff001feca2 = 0x7e;
    *(uint8_t*)0x7fff001feca1 = 0x90;
    *(uint64_t*)0x7fff001feca0 = v5195;

    // 0x141ddc4fd: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5223;

    // 0x141ddc512: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5252;

    // 0x141ddc51d: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5267;

    // 0x141ddc528: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v5282;

    // 0x141ddc53c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x7a;
    *(uint8_t*)0x7fff001fecae = 0x23;
    *(uint8_t*)0x7fff001fecad = 0x33;
    *(uint8_t*)0x7fff001fecac = 0xb2;
    *(uint8_t*)0x7fff001fecab = 0x3d;
    *(uint8_t*)0x7fff001fecaa = 0x2;
    *(uint8_t*)0x7fff001feca9 = 0x8c;
    *(uint64_t*)0x7fff001feca8 = v5299;

    // 0x141ddc54a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x85;
    *(uint8_t*)0x7fff001fecbe = 0xdc;
    *(uint8_t*)0x7fff001fecbd = 0x4c;
    *(uint8_t*)0x7fff001fecbc = 0x4e;
    *(uint8_t*)0x7fff001fecbb = 0xc2;
    *(uint8_t*)0x7fff001fecba = 0xdd;
    *(uint8_t*)0x7fff001fecb9 = 0x83;
    *(uint64_t*)0x7fff001fecb8 = v5319;

    // 0x141ddc568: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xd3;
    *(uint8_t*)0x7fff001fec9e = 0xd2;
    *(uint8_t*)0x7fff001fec9d = 0x3f;
    *(uint8_t*)0x7fff001fec9c = 0x4c;
    *(uint8_t*)0x7fff001fec9b = 0x4;
    *(uint8_t*)0x7fff001fec9a = 0x38;
    *(uint8_t*)0x7fff001fec99 = 0x9c;
    *(uint64_t*)0x7fff001fec98 = v5360;

    // 0x141ddc572: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5379;

    // 0x141ddc5a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddc5af: mov dword ptr [rbp - 0x108], ebx
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x141ddc5ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddc5f3: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x141ddc635: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddc63b: mov dword ptr [rbp - 0x104], eax
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x141ddc654: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5643;

    // 0x141ddc67b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5710;

    // 0x141ddc720: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5892;

    // 0x141ddc741: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141ddc796: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v6029;

    // 0x141ddc874: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v6286;

    // 0x141ddc8d5: movups xmmword ptr [rcx + rsi], xmm1
    *(uint128_t*)0x7fff001fece0 = 0xd0fc1fd7;

    // 0x141ddc8ef: cmp r12, rax
    *(bytes<0>*)<sym> = 0xde27a2209600efd5;

    // 0x141ddc930: mov qword ptr [r9 + rbx], rcx
    *(uint64_t*)0x7fff001fece0 = v6476;

    // 0x141ddc937: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6493;

    // 0x141ddc946: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v6522;

    // 0x141ddc99a: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v6627;

    // 0x141ddc9ab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6649;

    // 0x141ddca3b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6817;

    // 0x141ddca55: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bd3f27391130851;

    // 0x141ddca5e: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141ddca97: mov qword ptr [rdx + rbx], rcx
    *(uint64_t*)0x7fff001fece0 = v6916;

    // 0x141ddcab1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd79ac1ede9901c;

    // 0x141ddcaba: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141ddcaf7: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v7021;

    // 0x141ddcb1a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xedde7481db5656b6;

    // 0x141ddcb24: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141ddcb59: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v7149;

    // 0x141ddcb66: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v6699;

    // 0x141ddcb70: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v6837;

    // 0x141ddcb8d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7227;

    // 0x141ddcb99: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7249;

    // 0x141ddcc1d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7403;

    // 0x141ddcc32: cmp rax, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x141ddcc73: mov qword ptr [rcx + r14], r12
    *(uint64_t*)0x7fff001fece0 = v7485;

    // 0x141ddcc8b: cmp rsi, rax
    *(bytes<0>*)<sym> = t404;

    // 0x141ddcc92: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t405;
    *(uint8_t*)0x7fff001fee2e = t405;

    // 0x141ddcccf: cmp rsi, rax
    *(bytes<0>*)<sym> = t406;

    // 0x141ddcce6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7604;

    // 0x141ddccf0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t407;
    *(uint8_t*)0x7fff001fee2f = t407;

    // 0x141ddcd30: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x5;
    *(uint8_t*)0x7fff001fec31 = 0xdc;
    *(uint64_t*)0x7fff001fec30 = v7667;

    // 0x141ddcd3e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t408;
    *(uint8_t*)0x7fff001fed8e = t409;
    *(uint8_t*)0x7fff001fed8d = t410;
    *(uint8_t*)0x7fff001fed8c = t411;
    *(uint8_t*)0x7fff001fed8b = t412;
    *(uint8_t*)0x7fff001fed8a = t413;
    *(uint8_t*)0x7fff001fed89 = t414;
    *(uint64_t*)0x7fff001fed88 = v7691;

    // 0x141ddcd7d: mov eax, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x141ddcd85: movzx eax, al
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x141ddcd8b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7814;

    // 0x141ddcda3: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7846;

    // 0x141ddcdc2: mov eax, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x141ddcdc5: and eax, 0x45e43135
    *(bytes<0>*)<sym> = t419;

    // 0x141ddcdca: add eax, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141ddcdcc: mov r9d, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x141ddcde4: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7930;

    // 0x141ddce26: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v7984;

    // 0x141ddce2f: cmp r9, rbx
    *(bytes<0>*)<sym> = t421;

    // 0x141ddce35: cmp rbx, rdi
    *(bytes<0>*)<sym> = t422;

    // 0x141ddce38: sbb eax, 0
    *(bytes<0>*)<sym> = t423;

    // 0x141ddce8d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t424;
    *(uint8_t*)0x7fff001fed3e = t425;
    *(uint8_t*)0x7fff001fed3d = t426;
    *(uint8_t*)0x7fff001fed3c = t427;
    *(uint8_t*)0x7fff001fed3b = t428;
    *(uint8_t*)0x7fff001fed3a = t429;
    *(uint8_t*)0x7fff001fed39 = t430;
    *(uint64_t*)0x7fff001fed38 = v8174;

    // 0x141ddcf44: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t431;
    *(uint8_t*)0x7fff001fede6 = t432;
    *(uint8_t*)0x7fff001fede5 = t433;
    *(uint8_t*)0x7fff001fede4 = t434;
    *(uint8_t*)0x7fff001fede3 = t435;
    *(uint8_t*)0x7fff001fede2 = t436;
    *(uint8_t*)0x7fff001fede1 = t437;
    *(uint64_t*)0x7fff001fede0 = v8398;

    // 0x141ddcf9d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t438;
    *(uint8_t*)0x7fff001fed4e = t439;
    *(uint8_t*)0x7fff001fed4d = t440;
    *(uint8_t*)0x7fff001fed4c = t441;
    *(uint8_t*)0x7fff001fed4b = t442;
    *(uint8_t*)0x7fff001fed4a = t443;
    *(uint8_t*)0x7fff001fed49 = t444;
    *(uint64_t*)0x7fff001fed48 = v8505;

    // 0x141ddd199: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t445;
    *(uint8_t*)0x7fff001fedce = t446;
    *(uint8_t*)0x7fff001fedcd = t447;
    *(uint8_t*)0x7fff001fedcc = t448;
    *(uint8_t*)0x7fff001fedcb = t449;
    *(uint8_t*)0x7fff001fedca = t450;
    *(uint8_t*)0x7fff001fedc9 = t451;
    *(uint64_t*)0x7fff001fedc8 = v9104;

    // 0x141ddd1dc: movzx edi, cl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x141ddd24d: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9330;

    // 0x141ddd2da: and r11d, 0x11c9e
    *(bytes<0>*)<sym> = t454;

    // 0x141ddd2e3: cmp rdx, r8
    *(bytes<0>*)<sym> = t455;

    // 0x141ddd2e9: or ebx, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x141ddd2ec: cmp r8, r9
    *(bytes<0>*)<sym> = t457;

    // 0x141ddd2fa: mov qword ptr [r11], r8
    *(uint64_t*)0x7fff001fee40 = v9551;

    // 0x141ddd304: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v9564;

    // 0x141ddd30c: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v9577;

    // 0x141ddd317: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v9590;

    // 0x141ddd31e: mov qword ptr [r11 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v9040;

    // 0x141ddd329: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v9614;

    // 0x141ddd330: mov qword ptr [r11 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
    *(uint64_t*)0x7fff001fef98 = v9096;

    // 0x141ddd33e: mov qword ptr [r11 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v9638;

    // 0x141ddd345: adc edi, 0
    *(bytes<0>*)<sym> = t493;

    // 0x141ddd348: sub edi, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x141ddd34a: add edi, 0x208e4f
    *(bytes<0>*)<sym> = t495;

    // 0x141ddd35a: mov qword ptr [r11 + 0x160], r12
    *(uint64_t*)0x7fff001fefa0 = v9322;

    // 0x141ddd38c: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v9786;

    // 0x141ddd441: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9979;

    // 0x14293a5c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v10220;

    // 0x14293a600: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8021;

    // 0x14293a606: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14293a615: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8022;

    // 0x14293a653: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd82f7ed26c86f03a;

    // 0x14293a6a2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10421;

    // 0x14293a6c1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdf;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x26;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x3e;
    *(uint64_t*)0x7fff001fed70 = v10487;

    // 0x14293a6cd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t510;
    *(uint8_t*)0x7fff001fedfe = t511;
    *(uint8_t*)0x7fff001fedfd = t512;
    *(uint8_t*)0x7fff001fedfc = t513;
    *(uint8_t*)0x7fff001fedfb = t514;
    *(uint8_t*)0x7fff001fedfa = t515;
    *(uint8_t*)0x7fff001fedf9 = t516;
    *(uint64_t*)0x7fff001fedf8 = v10500;

    // 0x14293a6d6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v10513;

    // 0x14293a6df: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t524;
    *(uint8_t*)0x7fff001fed46 = t525;
    *(uint8_t*)0x7fff001fed45 = t526;
    *(uint8_t*)0x7fff001fed44 = t527;
    *(uint8_t*)0x7fff001fed43 = t528;
    *(uint8_t*)0x7fff001fed42 = t529;
    *(uint8_t*)0x7fff001fed41 = t530;
    *(uint64_t*)0x7fff001fed40 = v10526;

    // 0x14293a6ee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t531;
    *(uint8_t*)0x7fff001fed8e = t532;
    *(uint8_t*)0x7fff001fed8d = t533;
    *(uint8_t*)0x7fff001fed8c = t534;
    *(uint8_t*)0x7fff001fed8b = t535;
    *(uint8_t*)0x7fff001fed8a = t536;
    *(uint8_t*)0x7fff001fed89 = t537;
    *(uint64_t*)0x7fff001fed88 = v10539;

    // 0x14293a6fd: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10552;

    // 0x14293a70c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10565;

    // 0x14293a71b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v10578;

    // 0x14293a727: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t545;
    *(uint8_t*)0x7fff001fed86 = t546;
    *(uint8_t*)0x7fff001fed85 = t547;
    *(uint8_t*)0x7fff001fed84 = t548;
    *(uint8_t*)0x7fff001fed83 = t549;
    *(uint8_t*)0x7fff001fed82 = t550;
    *(uint8_t*)0x7fff001fed81 = t551;
    *(uint64_t*)0x7fff001fed80 = v10591;

    // 0x14293a736: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t552;
    *(uint8_t*)0x7fff001fed7e = t553;
    *(uint8_t*)0x7fff001fed7d = t554;
    *(uint8_t*)0x7fff001fed7c = t555;
    *(uint8_t*)0x7fff001fed7b = t556;
    *(uint8_t*)0x7fff001fed7a = t557;
    *(uint8_t*)0x7fff001fed79 = t558;
    *(uint64_t*)0x7fff001fed78 = v10604;

    // 0x14293a745: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10617;

    // 0x14293a754: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10630;

    // 0x14293a763: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t559;
    *(uint8_t*)0x7fff001feda6 = t560;
    *(uint8_t*)0x7fff001feda5 = t561;
    *(uint8_t*)0x7fff001feda4 = t562;
    *(uint8_t*)0x7fff001feda3 = t563;
    *(uint8_t*)0x7fff001feda2 = t564;
    *(uint8_t*)0x7fff001feda1 = t565;
    *(uint64_t*)0x7fff001feda0 = v10643;

    // 0x14293a774: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001ff148 = v10479;

    // 0x14293a7bf: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v10249;

    // 0x14293a7cd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10363;

    // 0x14293a803: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xfb;
    *(uint8_t*)0x7fff001fed16 = 0xc3;
    *(uint8_t*)0x7fff001fed15 = 0xf3;
    *(uint8_t*)0x7fff001fed14 = 0xbf;
    *(uint8_t*)0x7fff001fed13 = 0x5d;
    *(uint8_t*)0x7fff001fed12 = 0x85;
    *(uint8_t*)0x7fff001fed11 = 0x8d;
    *(uint64_t*)0x7fff001fed10 = v10816;

    // 0x14293a80d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x30;
    *(uint8_t*)0x7fff001fed1e = 0xd5;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0xb5;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0xb2;
    *(uint64_t*)0x7fff001fed18 = v10835;

    // 0x14293a828: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0xa2;
    *(uint8_t*)0x7fff001fed0a = 0x9a;
    *(uint8_t*)0x7fff001fed09 = 0x62;
    *(uint64_t*)0x7fff001fed08 = v10868;

    // 0x14293a82f: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14293a877: mov dword ptr [rdi + rcx], edx
    *(uint32_t*)0x7fff001fecc0 = 0x84e07db5;

    // 0x14293a8ab: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa24405c5dfdd118a;

    // 0x14293a8df: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11033;

    // 0x14293a934: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xf4;
    *(uint8_t*)0x7fff001fecc6 = 0x44;
    *(uint8_t*)0x7fff001fecc5 = 0x4;
    *(uint8_t*)0x7fff001fecc4 = 0xbd;
    *(uint8_t*)0x7fff001fecc3 = 0xd5;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0x39;
    *(uint64_t*)0x7fff001fecc0 = v11167;

    // 0x14293a978: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11250;

    // 0x14293a9b7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11314;

    // 0x14293aa1d: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v10247;

    // 0x14293aa43: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t566;
    *(uint8_t*)0x7fff001fed3e = t567;
    *(uint8_t*)0x7fff001fed3d = t568;
    *(uint8_t*)0x7fff001fed3c = t569;
    *(uint8_t*)0x7fff001fed3b = t570;
    *(uint8_t*)0x7fff001fed3a = t571;
    *(uint8_t*)0x7fff001fed39 = t572;
    *(uint64_t*)0x7fff001fed38 = v11448;

    // 0x14293aa71: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v11506;

    // 0x14293ab03: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xa8;
    *(uint8_t*)0x7fff001fed26 = 0x39;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0x91;
    *(uint8_t*)0x7fff001fed21 = 0x99;
    *(uint64_t*)0x7fff001fed20 = v11682;

    // 0x14293ab24: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2acb34896b4fd056;

    // 0x14293ab68: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9aa1ff458ed51043;

    // 0x14293ab6f: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14293abb4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe00f20f201914ce1;

    // 0x14293abbe: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14293ac22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12008;

    // 0x14293ac42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12049;

    // 0x14293ac5a: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14293ac9a: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14293acb1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11957;

    // 0x14293ace9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f7a8c5557d51d6a;

    // 0x14293acf3: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14293ad22: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12309;

    // 0x14293ad30: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xf8;
    *(uint8_t*)0x7fff001fed2e = 0xeb;
    *(uint8_t*)0x7fff001fed2d = 0xc4;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0x6a;
    *(uint8_t*)0x7fff001fed2a = 0x93;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v12338;

    // 0x14293adb6: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0xfc;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0xaa;
    *(uint8_t*)0x7fff001fedcb = 0xe8;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v10251;

    // 0x14293adc0: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x58;

    // 0x14293ade0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12547;

    // 0x14293adf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x14293adfe: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t574;
    *(uint8_t*)0x7fff001fee2e = t574;

    // 0x14293ae3c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x14293ae42: mov r14d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x14293ae45: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t576;

    // 0x14293ae89: cmp rdi, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x14293ae8f: mov r8d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x14293ae92: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t579;
    *(uint32_t*)0x7fff001fedec = t578;

    // 0x14293aec4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t580;
    *(uint8_t*)0x7fff001fed4e = t581;
    *(uint8_t*)0x7fff001fed4d = t582;
    *(uint8_t*)0x7fff001fed4c = t583;
    *(uint8_t*)0x7fff001fed4b = t584;
    *(uint8_t*)0x7fff001fed4a = t585;
    *(uint8_t*)0x7fff001fed49 = t586;
    *(uint64_t*)0x7fff001fed48 = v12828;

    // 0x14293aed4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v12564;

    // 0x14293af46: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12991;

    // 0x14293af74: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13046;

    // 0x14293af89: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd520bd14bc5ba66c;

    // 0x14293af90: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14293afcd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v10210;

    // 0x14293afd7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15f09ba0f28553de;

    // 0x14293afe1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13172;

    // 0x14293b02a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9f122dd48ecb1413;

    // 0x14293b065: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13320;

    // 0x14293b0b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x3d;
    *(uint8_t*)0x7fff001fee0e = 0x77;
    *(uint8_t*)0x7fff001fee0d = 0xb5;
    *(uint8_t*)0x7fff001fee0c = 0x97;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0x1c;
    *(uint64_t*)0x7fff001fee08 = v13432;

    // 0x14293b0e3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13489;

    // 0x14293b11a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13421;

    // 0x14293b12c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x77;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v13440;

    // 0x14293b12f: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v13587;

    // 0x14293b161: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13650;

    // 0x14293b17c: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
    *(uint64_t*)0x7fff001fee70 = v13698;

    // 0x14293b1bb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13740;

    // 0x14293b1c8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13782;

    // 0x14293b1d9: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t601;
    *(uint8_t*)0x7fff001fee96 = t602;
    *(uint8_t*)0x7fff001fee95 = t603;
    *(uint8_t*)0x7fff001fee94 = t604;
    *(uint8_t*)0x7fff001fee93 = t605;
    *(uint8_t*)0x7fff001fee92 = t606;
    *(uint8_t*)0x7fff001fee91 = t607;
    *(uint64_t*)0x7fff001fee90 = v13813;

    // 0x14293b239: mov qword ptr [r9 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v13926;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t578;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t576;

    // 0x14293b2f2: mov qword ptr [r14 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v14170;

    // 0x14293b2f9: mov qword ptr [r14 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v14178;

    // 0x14293b329: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v14240;

    // 0x14293b374: mov qword ptr [r14 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14342;

    // 0x14293b3da: mov qword ptr [r14 + 0x158], r8
    *(uint64_t*)0x7fff001fef98 = v14385;

    // 0x14293b3e1: mov qword ptr [r14 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v14434;

    // 0x14293b3e8: mov qword ptr [r14 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v14442;

    // 0x14293b459: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v14604;

    // 0x14293b4ca: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14720;

    // 0x14293b535: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14838;

    // 0x14293b555: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14871;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15026;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t615;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2644;
    *(uint8_t*)0x7fff001ff146 = v2645;
    *(uint8_t*)0x7fff001ff145 = v2646;
    *(uint8_t*)0x7fff001ff144 = v2647;
    *(uint8_t*)0x7fff001ff143 = v2648;
    *(uint8_t*)0x7fff001ff142 = v2649;
    *(uint8_t*)0x7fff001ff141 = v2650;
    *(uint8_t*)0x7fff001ff140 = v2651;
    *(uint8_t*)0x7fff001ff13f = v14613;
    *(uint8_t*)0x7fff001ff13e = v14614;
    *(uint8_t*)0x7fff001ff13d = v14615;
    *(uint8_t*)0x7fff001ff13c = v14616;
    *(uint8_t*)0x7fff001ff13b = v14617;
    *(uint8_t*)0x7fff001ff13a = v14618;
    *(uint8_t*)0x7fff001ff139 = v14619;
    *(uint128_t*)0x7fff001ff138 = v15112;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t616;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2535;
    *(uint8_t*)0x7fff001ff0f6 = v2536;
    *(uint8_t*)0x7fff001ff0f5 = v2537;
    *(uint8_t*)0x7fff001ff0f4 = v2538;
    *(uint8_t*)0x7fff001ff0f3 = v2539;
    *(uint8_t*)0x7fff001ff0f2 = v2540;
    *(uint8_t*)0x7fff001ff0f1 = v2541;
    *(uint8_t*)0x7fff001ff0f0 = v2542;
    *(uint8_t*)0x7fff001ff0ef = v2524;
    *(uint8_t*)0x7fff001ff0ee = v2525;
    *(uint8_t*)0x7fff001ff0ed = v2526;
    *(uint8_t*)0x7fff001ff0ec = v2527;
    *(uint8_t*)0x7fff001ff0eb = v2528;
    *(uint8_t*)0x7fff001ff0ea = v2529;
    *(uint8_t*)0x7fff001ff0e9 = v2530;
    *(uint128_t*)0x7fff001ff0e8 = v15263;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t617;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v2494;
    *(uint8_t*)0x7fff001ff0d6 = v2495;
    *(uint8_t*)0x7fff001ff0d5 = v2496;
    *(uint8_t*)0x7fff001ff0d4 = v2497;
    *(uint8_t*)0x7fff001ff0d3 = v2498;
    *(uint8_t*)0x7fff001ff0d2 = v2499;
    *(uint8_t*)0x7fff001ff0d1 = v2500;
    *(uint8_t*)0x7fff001ff0d0 = v2501;
    *(uint8_t*)0x7fff001ff0cf = v2483;
    *(uint8_t*)0x7fff001ff0ce = v2484;
    *(uint8_t*)0x7fff001ff0cd = v2485;
    *(uint8_t*)0x7fff001ff0cc = v2486;
    *(uint8_t*)0x7fff001ff0cb = v2487;
    *(uint8_t*)0x7fff001ff0ca = v2488;
    *(uint8_t*)0x7fff001ff0c9 = v2489;
    *(uint128_t*)0x7fff001ff0c8 = v15324;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t618;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v2472;
    *(uint8_t*)0x7fff001ff0c6 = v2473;
    *(uint8_t*)0x7fff001ff0c5 = v2474;
    *(uint8_t*)0x7fff001ff0c4 = v2475;
    *(uint8_t*)0x7fff001ff0c3 = v2476;
    *(uint8_t*)0x7fff001ff0c2 = v2477;
    *(uint8_t*)0x7fff001ff0c1 = v2478;
    *(uint8_t*)0x7fff001ff0c0 = v2479;
    *(uint8_t*)0x7fff001ff0bf = v14245;
    *(uint8_t*)0x7fff001ff0be = v14246;
    *(uint8_t*)0x7fff001ff0bd = v14247;
    *(uint8_t*)0x7fff001ff0bc = v14248;
    *(uint8_t*)0x7fff001ff0bb = v14249;
    *(uint8_t*)0x7fff001ff0ba = v14250;
    *(uint8_t*)0x7fff001ff0b9 = v14251;
    *(uint128_t*)0x7fff001ff0b8 = v15355;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t619;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v9593;
    *(uint8_t*)0x7fff001ff0b6 = v9594;
    *(uint8_t*)0x7fff001ff0b5 = v9595;
    *(uint8_t*)0x7fff001ff0b4 = v9596;
    *(uint8_t*)0x7fff001ff0b3 = v9597;
    *(uint8_t*)0x7fff001ff0b2 = v9598;
    *(uint8_t*)0x7fff001ff0b1 = v9599;
    *(uint8_t*)0x7fff001ff0b0 = v9600;
    *(uint8_t*)0x7fff001ff0af = v14198;
    *(uint8_t*)0x7fff001ff0ae = v14199;
    *(uint8_t*)0x7fff001ff0ad = v14200;
    *(uint8_t*)0x7fff001ff0ac = v14201;
    *(uint8_t*)0x7fff001ff0ab = v14202;
    *(uint8_t*)0x7fff001ff0aa = v14203;
    *(uint8_t*)0x7fff001ff0a9 = v14204;
    *(uint128_t*)0x7fff001ff0a8 = v15386;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x1;
    *(uint8_t*)0x7fff001ff08b = 0x40;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x3d;
    *(uint128_t*)0x7fff001ff088 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x7f;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x1f;
    *(uint8_t*)0x7fff001ff071 = 0xf0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x2;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t620;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2184;
    *(uint8_t*)0x7fff001ff026 = v2185;
    *(uint8_t*)0x7fff001ff025 = v2186;
    *(uint8_t*)0x7fff001ff024 = v2187;
    *(uint8_t*)0x7fff001ff023 = v2188;
    *(uint8_t*)0x7fff001ff022 = v2189;
    *(uint8_t*)0x7fff001ff021 = v2190;
    *(uint8_t*)0x7fff001ff020 = v2191;
    *(uint8_t*)0x7fff001ff01f = v13822;
    *(uint8_t*)0x7fff001ff01e = v13823;
    *(uint8_t*)0x7fff001ff01d = v13824;
    *(uint8_t*)0x7fff001ff01c = v13825;
    *(uint8_t*)0x7fff001ff01b = v13826;
    *(uint8_t*)0x7fff001ff01a = v13827;
    *(uint8_t*)0x7fff001ff019 = v13828;
    *(uint128_t*)0x7fff001ff018 = v15657;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x60;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x4;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2143;
    *(uint8_t*)0x7fff001ff006 = v2144;
    *(uint8_t*)0x7fff001ff005 = v2145;
    *(uint8_t*)0x7fff001ff004 = v2146;
    *(uint8_t*)0x7fff001ff003 = v2147;
    *(uint8_t*)0x7fff001ff002 = v2148;
    *(uint8_t*)0x7fff001ff001 = v2149;
    *(uint8_t*)0x7fff001ff000 = v2150;
    *(uint8_t*)0x7fff001fefff = v13707;
    *(uint8_t*)0x7fff001feffe = v13708;
    *(uint8_t*)0x7fff001feffd = v13709;
    *(uint8_t*)0x7fff001feffc = v13710;
    *(uint8_t*)0x7fff001feffb = v13711;
    *(uint8_t*)0x7fff001feffa = v13712;
    *(uint8_t*)0x7fff001feff9 = v13713;
    *(uint128_t*)0x7fff001feff8 = v15718;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v13609;
    *(uint8_t*)0x7fff001fefd6 = v13610;
    *(uint8_t*)0x7fff001fefd5 = v13611;
    *(uint8_t*)0x7fff001fefd4 = v13612;
    *(uint8_t*)0x7fff001fefd3 = v13613;
    *(uint8_t*)0x7fff001fefd2 = v13614;
    *(uint8_t*)0x7fff001fefd1 = v13615;
    *(uint8_t*)0x7fff001fefcf = v13598;
    *(uint8_t*)0x7fff001fefce = v13599;
    *(uint8_t*)0x7fff001fefcd = v13600;
    *(uint8_t*)0x7fff001fefcc = v13601;
    *(uint8_t*)0x7fff001fefcb = v13602;
    *(uint8_t*)0x7fff001fefca = v13603;
    *(uint8_t*)0x7fff001fefc9 = v13604;
    *(uint128_t*)0x7fff001fefc8 = v15809;

    // 0x14016b893: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefc8 = v15864;

    // 0x14016b8a4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff16f = 0x13;
    *(uint8_t*)0x7fff001ff16e = 0xbd;
    *(uint8_t*)0x7fff001ff16d = 0x99;
    *(uint8_t*)0x7fff001ff16c = 0xc2;
    *(uint8_t*)0x7fff001ff16b = 0xd9;
    *(uint8_t*)0x7fff001ff16a = 0x27;
    *(uint8_t*)0x7fff001ff169 = 0x6b;
    *(uint64_t*)0x7fff001ff168 = v15885;

    // 0x1419d37e3: push rbp
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v15022;

    // 0x1419d37f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fef80 = v15946;

    // 0x1419d3816: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7bc8af9895827aaa;

    // 0x1419d381c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v15980;

    // 0x1419d3840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001feeaf = 0x6e;
    *(uint8_t*)0x7fff001feeae = 0xe3;
    *(uint8_t*)0x7fff001feead = 0x4;
    *(uint8_t*)0x7fff001feeac = 0xb1;
    *(uint8_t*)0x7fff001feeab = 0x7d;
    *(uint8_t*)0x7fff001feeaa = 0x39;
    *(uint8_t*)0x7fff001feea9 = 0x55;
    *(uint64_t*)0x7fff001feea8 = v16012;

    // 0x1419d385f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd4624ab7fa0b8776;

    // 0x1419d3872: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec1;

    // 0x1419d3878: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v16076;

    // 0x1419d38e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fefa0 = v16209;

    // 0x1419d38f0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fef88 = v16227;

    // 0x1419d3923: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fef17 = 0x13;
    *(uint8_t*)0x7fff001fef16 = 0xc4;
    *(uint8_t*)0x7fff001fef15 = 0xb6;
    *(uint8_t*)0x7fff001fef14 = 0xac;
    *(uint8_t*)0x7fff001fef13 = 0x84;
    *(uint8_t*)0x7fff001fef12 = 0x6e;
    *(uint8_t*)0x7fff001fef11 = 0x86;
    *(uint64_t*)0x7fff001fef10 = v16198;

    // 0x1419d3939: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fef0f = 0xe9;
    *(uint8_t*)0x7fff001fef0e = 0x1d;
    *(uint8_t*)0x7fff001fef0d = 0xb9;
    *(uint8_t*)0x7fff001fef0c = 0x7c;
    *(uint8_t*)0x7fff001fef0b = 0xe5;
    *(uint8_t*)0x7fff001fef0a = 0x8d;
    *(uint8_t*)0x7fff001fef09 = 0xac;
    *(uint64_t*)0x7fff001fef08 = v16318;

    // 0x1419d3943: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fef90 = v16336;

    // 0x1419d3985: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7964bc1bc6bbd0e4;

    // 0x1419d398b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fef70 = v16431;

    // 0x1419d3993: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fef98 = v16444;

    // 0x1419d3a11: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fef78 = v16457;

    // 0x1419d3a3a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001feed7 = 0x9c;
    *(uint8_t*)0x7fff001feed6 = 0xbd;
    *(uint8_t*)0x7fff001feed5 = 0xa2;
    *(uint8_t*)0x7fff001feed4 = 0x34;
    *(uint8_t*)0x7fff001feed3 = 0x8d;
    *(uint8_t*)0x7fff001feed2 = 0xeb;
    *(uint8_t*)0x7fff001feed1 = 0x96;
    *(uint64_t*)0x7fff001feed0 = v16557;

    // 0x1419d3a97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9262dc50523e8d8e;

    // 0x1419d3aae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v16765;

    // 0x1419d3af5: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x7f;
    *(uint8_t*)0x7fff001fef6c = 0xff;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x1f;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = v15841;

    // 0x1419d3bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa6d834e02bafe37;

    // 0x1419d3bc1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17082;

    // 0x1419d3bc9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17100;

    // 0x1419d3bda: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v17117;

    // 0x1419d3be5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v17135;

    // 0x1419d3c28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v17208;

    // 0x1419d3c32: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fef2f = 0xbb;
    *(uint8_t*)0x7fff001fef2e = 0xe5;
    *(uint8_t*)0x7fff001fef2d = 0x9;
    *(uint8_t*)0x7fff001fef2c = 0x2c;
    *(uint8_t*)0x7fff001fef2b = 0xf4;
    *(uint8_t*)0x7fff001fef2a = 0xec;
    *(uint8_t*)0x7fff001fef29 = 0xbb;
    *(uint64_t*)0x7fff001fef28 = v17223;

    // 0x1419d3c3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001feedf = t630;
    *(uint8_t*)0x7fff001feede = t631;
    *(uint8_t*)0x7fff001feedd = t632;
    *(uint8_t*)0x7fff001feedc = t633;
    *(uint8_t*)0x7fff001feedb = t634;
    *(uint8_t*)0x7fff001feeda = t635;
    *(uint8_t*)0x7fff001feed9 = t636;
    *(uint64_t*)0x7fff001feed8 = v17236;

    // 0x1419d3c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef07 = t637;
    *(uint8_t*)0x7fff001fef06 = t638;
    *(uint8_t*)0x7fff001fef05 = t639;
    *(uint8_t*)0x7fff001fef04 = t640;
    *(uint8_t*)0x7fff001fef03 = t641;
    *(uint8_t*)0x7fff001fef02 = t642;
    *(uint8_t*)0x7fff001fef01 = t643;
    *(uint64_t*)0x7fff001fef00 = v17249;

    // 0x1419d3c53: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feec7 = t644;
    *(uint8_t*)0x7fff001feec6 = t645;
    *(uint8_t*)0x7fff001feec5 = t646;
    *(uint8_t*)0x7fff001feec4 = t647;
    *(uint8_t*)0x7fff001feec3 = t648;
    *(uint8_t*)0x7fff001feec2 = t649;
    *(uint8_t*)0x7fff001feec1 = t650;
    *(uint64_t*)0x7fff001feec0 = v17262;

    // 0x1419d3c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17275;

    // 0x1419d3c6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x3d;
    *(uint64_t*)0x7fff001feec8 = v17288;

    // 0x1419d3c7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fef37 = t651;
    *(uint8_t*)0x7fff001fef36 = t652;
    *(uint8_t*)0x7fff001fef35 = t653;
    *(uint8_t*)0x7fff001fef34 = t654;
    *(uint8_t*)0x7fff001fef33 = t655;
    *(uint8_t*)0x7fff001fef32 = t656;
    *(uint8_t*)0x7fff001fef31 = t657;
    *(uint64_t*)0x7fff001fef30 = v17301;

    // 0x1419d3c85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef5f = t658;
    *(uint8_t*)0x7fff001fef5e = t659;
    *(uint8_t*)0x7fff001fef5d = t660;
    *(uint8_t*)0x7fff001fef5c = t661;
    *(uint8_t*)0x7fff001fef5b = t662;
    *(uint8_t*)0x7fff001fef5a = t663;
    *(uint8_t*)0x7fff001fef59 = t664;
    *(uint64_t*)0x7fff001fef58 = v17314;

    // 0x1419d3c90: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v17327;

    // 0x1419d3c97: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001feea7 = t651;
    *(uint8_t*)0x7fff001feea6 = t652;
    *(uint8_t*)0x7fff001feea5 = t653;
    *(uint8_t*)0x7fff001feea4 = t654;
    *(uint8_t*)0x7fff001feea3 = t655;
    *(uint8_t*)0x7fff001feea2 = t656;
    *(uint8_t*)0x7fff001feea1 = t657;
    *(uint64_t*)0x7fff001feea0 = v17301;

    // 0x1419d3cdf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fef60 = v17409;

    // 0x1419d3ce7: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001feea0 = v17409;

    // 0x1419d3d1a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec2;

    // 0x1419d3daa: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001feea7 = 0x19;
    *(uint8_t*)0x7fff001feea6 = 0x7a;
    *(uint8_t*)0x7fff001feea5 = 0xa1;
    *(uint8_t*)0x7fff001feea4 = 0x81;
    *(uint8_t*)0x7fff001feea3 = 0x24;
    *(uint8_t*)0x7fff001feea2 = 0xb9;
    *(uint8_t*)0x7fff001feea1 = 0xb2;
    *(uint64_t*)0x7fff001feea0 = v17637;

    // 0x1419d3ed1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2430fba96394995f;

    // 0x1419d3ee2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v18017;

    // 0x1419d3f18: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v18079;

    // 0x1419d3f4f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fefaf = 0x5;
    *(uint8_t*)0x7fff001fefae = 0x4;
    *(uint8_t*)0x7fff001fefad = 0x82;
    *(uint8_t*)0x7fff001fefac = 0x6c;
    *(uint8_t*)0x7fff001fefab = 0x9c;
    *(uint8_t*)0x7fff001fefaa = 0x53;
    *(uint8_t*)0x7fff001fefa9 = 0x28;
    *(uint64_t*)0x7fff001fefa8 = v18148;

    // 0x1419d3f7a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fef27 = 0x13;
    *(uint8_t*)0x7fff001fef26 = 0xbd;
    *(uint8_t*)0x7fff001fef25 = 0x99;
    *(uint8_t*)0x7fff001fef24 = 0xc2;
    *(uint8_t*)0x7fff001fef23 = 0xd9;
    *(uint8_t*)0x7fff001fef22 = 0x27;
    *(uint8_t*)0x7fff001fef21 = 0x6b;
    *(uint64_t*)0x7fff001fef20 = v17579;

    // 0x1419d3f98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0x76;
    *(uint8_t*)0x7fff001fefa5 = 0xba;
    *(uint8_t*)0x7fff001fefa4 = 0xe7;
    *(uint8_t*)0x7fff001fefa3 = 0x75;
    *(uint8_t*)0x7fff001fefa2 = 0x3;
    *(uint8_t*)0x7fff001fefa1 = 0x5c;
    *(uint64_t*)0x7fff001fefa0 = v18238;

    // 0x1419d4091: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fef7f = 0xb2;
    *(uint8_t*)0x7fff001fef7e = 0x60;
    *(uint8_t*)0x7fff001fef7d = 0x83;
    *(uint8_t*)0x7fff001fef7c = 0xb;
    *(uint8_t*)0x7fff001fef7b = 0x7a;
    *(uint8_t*)0x7fff001fef7a = 0xe8;
    *(uint8_t*)0x7fff001fef79 = 0x8;
    *(uint64_t*)0x7fff001fef78 = v18522;

    // 0x1419d40bb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v18348;

    // 0x1419d40e1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v18616;

    // 0x1419d4110: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v18664;

    // 0x1419d411c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v18697;

    // 0x1419d4191: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fefcf = 0xb2;
    *(uint8_t*)0x7fff001fefce = 0x60;
    *(uint8_t*)0x7fff001fefcd = 0x83;
    *(uint8_t*)0x7fff001fefcc = 0xb;
    *(uint8_t*)0x7fff001fefcb = 0x7a;
    *(uint8_t*)0x7fff001fefca = 0xe8;
    *(uint8_t*)0x7fff001fefc9 = 0x8;
    *(uint64_t*)0x7fff001fefc8 = v18522;

    // 0x1419d4194: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fefd7 = t665;
    *(uint8_t*)0x7fff001fefd6 = t666;
    *(uint8_t*)0x7fff001fefd5 = t667;
    *(uint8_t*)0x7fff001fefd4 = t668;
    *(uint8_t*)0x7fff001fefd3 = t669;
    *(uint8_t*)0x7fff001fefd2 = t670;
    *(uint8_t*)0x7fff001fefd1 = t671;
    *(uint64_t*)0x7fff001fefd0 = v18855;

    // 0x1419d4200: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fefff = t672;
    *(uint8_t*)0x7fff001feffe = t673;
    *(uint8_t*)0x7fff001feffd = t674;
    *(uint8_t*)0x7fff001feffc = t675;
    *(uint8_t*)0x7fff001feffb = t676;
    *(uint8_t*)0x7fff001feffa = t677;
    *(uint8_t*)0x7fff001feff9 = t678;
    *(uint64_t*)0x7fff001feff8 = v18987;

    // 0x1419d427b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v19116;

    // 0x1419d428a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fef5f = t679;
    *(uint8_t*)0x7fff001fef5e = t680;
    *(uint8_t*)0x7fff001fef5d = t681;
    *(uint8_t*)0x7fff001fef5c = t682;
    *(uint8_t*)0x7fff001fef5b = t683;
    *(uint8_t*)0x7fff001fef5a = t684;
    *(uint8_t*)0x7fff001fef59 = t685;
    *(uint64_t*)0x7fff001fef58 = v19135;

    // 0x1419d4304: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v19292;

    // 0x1419d4324: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v19351;

    // 0x1419d4346: mov qword ptr [r8 + 0x100], r14
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v19400;

    // 0x1419d4354: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v19419;

    // 0x1419d4376: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001ff13f = t686;
    *(uint8_t*)0x7fff001ff13e = t687;
    *(uint8_t*)0x7fff001ff13d = t688;
    *(uint8_t*)0x7fff001ff13c = t689;
    *(uint8_t*)0x7fff001ff13b = t690;
    *(uint8_t*)0x7fff001ff13a = t691;
    *(uint8_t*)0x7fff001ff139 = t692;
    *(uint64_t*)0x7fff001ff138 = v19472;

    // 0x1419d43a0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001ff167 = 0x87;
    *(uint8_t*)0x7fff001ff166 = 0xe5;
    *(uint8_t*)0x7fff001ff165 = 0x37;
    *(uint8_t*)0x7fff001ff164 = 0xeb;
    *(uint8_t*)0x7fff001ff163 = 0x31;
    *(uint8_t*)0x7fff001ff162 = 0xa4;
    *(uint8_t*)0x7fff001ff161 = 0xa2;
    *(uint64_t*)0x7fff001ff160 = v19521;

    // 0x140437f58: call 0x14038d18e
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x1;
    *(uint8_t*)0x7fff001fefc3 = 0x40;
    *(uint8_t*)0x7fff001fefc2 = 0x43;
    *(uint8_t*)0x7fff001fefc1 = 0x7f;
    *(uint64_t*)0x7fff001fefc0 = 0x140437f5d;
```
