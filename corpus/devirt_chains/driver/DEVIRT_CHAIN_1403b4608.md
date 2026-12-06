# Devirtualized pseudocode — chain driver_1403b4608

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b4608` |
| seed | `0xa72c89fdfec3632f` |
| insns_emulated | `4000` |
| expected_insns | `1256` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1165 |
| raw mem_writes | 6896 |
| stmts after lifting | 8061 |
| constant-only writes before fold | 6788 |
| constant-only writes after fold  | 6788 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 6121 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14f6
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2794)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v4855 ^ v4851)
    t4 = (v4857 * v4851)
    t5 = (v4868 >> 0x3c)
    t6 = (v4877 >> 0x20)
    t7 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
    t8 = (v4886 ^ v4864)
    t9 = (v4902 ^ v4900)
   t10 = (v4906 * v4900)
   t11 = (v4917 >> 0x3c)
   t12 = (v4926 >> 0x20)
   t13 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t14 = (v4893 * v4851)
   t15 = (v4935 ^ v4913)
   t16 = (v4946 * v4900)
   t17 = (v4959 ^ v4957)
   t18 = (v4961 * v4957)
   t19 = (v4972 >> 0x3c)
   t20 = (v4981 >> 0x20)
   t21 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t22 = (v4990 ^ v4968)
   t23 = (v4997 * v4957)
   t24 = (v5004 ^ v4942)
   t25 = (v5015 ^ v5008)
   t26 = (v5026 ^ v5024)
   t27 = (v5030 * v5024)
   t28 = (v5041 >> 0x3c)
   t29 = (v5050 >> 0x20)
   t30 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t31 = (v5059 ^ v5037)
   t32 = (v5066 * v5024)
   t33 = (v5073 ^ v4942)
   t34 = (v5084 ^ v5077)
   t35 = (v4953 ^ v4942)
   t36 = (v5128 + v5110)
   t37 = (v5086 | v5017)
   t38 = concat(0x0, ((v5150 == 1) ? 0x1 : 0x0))
   t39 = (v5028 ^ v5175)
   t40 = (v5177 * v5175)
   t41 = (v5188 >> 0x3c)
   t42 = (v5197 >> 0x20)
   t43 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t44 = (v5206 ^ v5184)
   t45 = (v5231 * v5175)
   t46 = (v5238 ^ v4942)
   t47 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
   t48 = (v5289 ^ v5285)
   t49 = (v5291 * v5285)
   t50 = (v5302 >> 0x3c)
   t51 = (v5311 >> 0x20)
   t52 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t53 = zext<?>(v5331)
   t54 = (v5320 ^ v5298)
   t55 = (v5350 * v5285)
   t56 = (v5363 ^ v5361)
   t57 = (v5365 * v5361)
   t58 = (v5376 >> 0x3c)
   t59 = (v5385 >> 0x20)
   t60 = (v5387 >> (zext<64>(extract<7:0>(v5378)) & 0x3f))
   t61 = (v5394 ^ v5372)
   t62 = (v5401 * v5361)
   t63 = (v5408 ^ v5357)
   t64 = (v5421 ^ v5419)
   t65 = (v5425 * v5419)
   t66 = (v5436 >> 0x3c)
   t67 = (v5445 >> 0x20)
   t68 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t69 = (v5461 ^ v5412)
   t70 = (v5454 ^ v5432)
   t71 = (v5483 * v5419)
   t72 = (v5490 ^ v5357)
   t73 = (v5503 ^ v5501)
   t74 = (v5507 * v5501)
   t75 = (v5518 >> 0x3c)
   t76 = (v5527 >> 0x20)
   t77 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
   t78 = (v5543 ^ v5494)
   t79 = (v5536 ^ v5514)
   t80 = (v5565 * v5501)
   t81 = (v5572 ^ v5357)
   t82 = (v5583 ^ v5576)
   t83 = (v5130 * v5332)
   t84 = (v5644 - v5605)
   t85 = (v5658 | v5470)
   t86 = (v5660 | v5592)
   t87 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
   t88 = (v5687 ^ v5685)
   t89 = (v5689 * v5685)
   t90 = (v5700 >> 0x3c)
   t91 = (v5709 >> 0x20)
   t92 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
   t93 = (v5718 ^ v5696)
   t94 = (v5743 * v5685)
   t95 = (v5750 ^ v5357)
   t96 = (v5780 - v5772)
   t97 = (v5790 + v5782)
   t98 = -(v5938)
   t99 = (v5948 - v5804)
  t100 = (v6312 + v6302)
  t101 = (v6372 ^ v6368)
  t102 = (v6374 * v6368)
  t103 = (v6385 >> 0x3c)
  t104 = (v6394 >> 0x20)
  t105 = (v6396 >> (zext<64>(extract<7:0>(v6387)) & 0x3f))
  t106 = (v6410 + v6360)
  t107 = (v6403 ^ v6381)
  t108 = (v6420 * v6368)
  t109 = (v6433 ^ v6431)
  t110 = (v6435 * v6431)
  t111 = (v6446 >> 0x3c)
  t112 = (v6455 >> 0x20)
  t113 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t114 = (v6464 ^ v6442)
  t115 = (v6471 * v6431)
  t116 = (v6478 ^ v6427)
  t117 = (v6489 ^ v6482)
  t118 = (v6500 ^ v6498)
  t119 = (v6504 * v6498)
  t120 = (v6515 >> 0x3c)
  t121 = (v6524 >> 0x20)
  t122 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
  t123 = (v6533 ^ v6511)
  t124 = (v6540 * v6498)
  t125 = (v6547 ^ v6427)
  t126 = (v6558 ^ v6551)
  t127 = (v6560 | v6491)
  t128 = concat(0x0, ((v6600 == 1) ? 0x1 : 0x0))
  t129 = (v6606 ^ v6604)
  t130 = (v6608 * v6604)
  t131 = (v6619 >> 0x3c)
  t132 = (v6628 >> 0x20)
  t133 = (v6630 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t134 = (v6637 ^ v6615)
  t135 = (v6644 * v6604)
  t136 = (v6651 ^ v6427)
  t137 = concat(0x0, ((v6684 == 1) ? 0x1 : 0x0))
  t138 = (v6502 ^ v6745)
  t139 = (v6747 * v6745)
  t140 = (v6758 >> 0x3c)
  t141 = (v6767 >> 0x20)
  t142 = (v6769 >> (zext<64>(extract<7:0>(v6760)) & 0x3f))
  t143 = (v6776 ^ v6754)
  t144 = (v6800 * v6745)
  t145 = (v6807 ^ v6427)
  t146 = (v6811 - v5804)
  t147 = (v6861 + v6853)
  t148 = (v5804 + v2989)
  t149 = (v6912 + v6904)
  t150 = (v6969 - v6962)
  t151 = (v6979 + v6971)
  t152 = (v6981 * v7050)
  t153 = (v6991 + v7057)
  t154 = (v7102 - v7095)
  t155 = (v7112 + v7104)
  t156 = (v7114 * v7061)
  t157 = (v7124 + v7132)
  t158 = (v7307 - v7309)
  t159 = (v7366 + v7309)
  t160 = (v7391 >> 0x1a)
  t161 = zext<?>(v7402)
  t162 = zext<?>(v7405)
  t163 = zext<?>(v7413)
  t164 = zext<?>(v7421)
  t165 = zext<?>(v7424)
  t166 = zext<?>(v7432)
  t167 = zext<?>(v7440)
  t168 = zext<?>(v7448)
  t169 = zext<?>(v7451)
  t170 = zext<?>(v7461)
  t171 = zext<?>(v7472)
  t172 = zext<?>(v7480)
  t173 = (v7462 << 0x1a)
  t174 = zext<?>(v7495)
  t175 = zext<?>(v7498)
  t176 = (v7499 | v7488)
  t177 = (v7513 >> 0x1a)
  t178 = zext<?>(v7522)
  t179 = zext<?>(v7530)
  t180 = zext<?>(v7533)
  t181 = zext<?>(v7541)
  t182 = zext<?>(v7549)
  t183 = (v7557 >> 0x34)
  t184 = zext<?>(v7574)
  t185 = zext<?>(v7583)
  t186 = zext<?>(v7586)
  t187 = concat(extract<63:16>(v7587), (extract<15:0>(v7586) + zext<?>(v7596)))
  t188 = concat(extract<63:16>(v7559), (extract<15:0>(v7559) + zext<?>(v7612)))
  t189 = zext<?>(v7626)
  t190 = zext<?>(v7635)
  t191 = (v7644 & v7506)
  t192 = (v7636 << 0x34)
  t193 = (v7646 | v7653)
  t194 = (v7667 * v7660)
  t195 = (v7669 - v7673)
  t196 = (v7660 - v7689)
  t197 = (v7727 - v7711)
  t198 = (v7389 - v7161)
  t199 = (v7873 * v7050)
  t200 = (v7881 + v7161)
  t201 = zext<?>(v7964)
  t202 = (v8065 - v8067)
  t203 = (v8077 + v8067)
  t204 = (v7962 - v8100)
  t205 = (v8110 + v8100)
  t206 = (v8135 - v8139)
  t207 = (v8149 + v8141)
  t208 = (v8163 - v8139)
  t209 = (v8195 - v8193)
  t210 = (v8256 - v8258)
  t211 = (v8268 + v8258)
  t212 = (v8355 | v5463)
  t213 = (v8357 | v5545)
  t214 = concat(0x7fff001fee, ((v8389 == 0) ? 0x1 : 0x0))
  t215 = concat(0x7fff001fee, (((v8389 == 0) ? 0x1 : 0x0) | 0x1))
  t216 = concat(0x7fff001fee, ((((v8389 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b))
  t217 = zext<?>(v8592)
  t218 = (v8309 * v8602)
  t219 = (v8602 * v8297)
  t220 = extract<127:64>((zext<?>(v8602) * 0x499b09fec1126193))
  t221 = (v8614 + v8609)
  t222 = (v8613 + v8293)
  t223 = (v8618 + zext<?>(v8628))
  t224 = (v8664 - v8666)
  t225 = (v8668 * v7050)
  t226 = (v8676 + v8666)
  t227 = (v8717 + v8701)
  t228 = (v8737 + v8735)
  t229 = (v8874 - v8882)
  t230 = (v8892 + v8884)
  t231 = (v8908 - v8882)
  t232 = (v8928 + v8920)
  t233 = (v8910 + v6811)
  t234 = (v8966 + v8958)
  t235 = (v8980 + v8701)
  t236 = (v9008 + v9006)
  t237 = (v9090 * v9092)
  t238 = (v9098 * v9092)
  t239 = (v9104 + v9100)
  t240 = (v9126 + v9118)
  t241 = (v9148 + v9140)
  t242 = (v9170 + v9162)
  t243 = (v9094 + v9059)
  t244 = (v9224 + v9216)
  t245 = (v9226 + v6939)
  t246 = zext<?>(v9324)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v3002)
  t332 = extract<55:48>(v3002)
  t333 = extract<47:40>(v3002)
  t334 = extract<39:32>(v3002)
  t335 = extract<31:24>(v3002)
  t336 = extract<23:16>(v3002)
  t337 = extract<15:8>(v3002)
  t338 = extract<63:56>(v3015)
  t339 = extract<55:48>(v3015)
  t340 = extract<47:40>(v3015)
  t341 = extract<39:32>(v3015)
  t342 = extract<31:24>(v3015)
  t343 = extract<23:16>(v3015)
  t344 = extract<15:8>(v3015)
  t345 = extract<63:56>(v3041)
  t346 = extract<55:48>(v3041)
  t347 = extract<47:40>(v3041)
  t348 = extract<39:32>(v3041)
  t349 = extract<31:24>(v3041)
  t350 = extract<23:16>(v3041)
  t351 = extract<15:8>(v3041)
  t352 = extract<63:56>(v3054)
  t353 = extract<55:48>(v3054)
  t354 = extract<47:40>(v3054)
  t355 = extract<39:32>(v3054)
  t356 = extract<31:24>(v3054)
  t357 = extract<23:16>(v3054)
  t358 = extract<15:8>(v3054)
  t359 = extract<63:56>(v3080)
  t360 = extract<55:48>(v3080)
  t361 = extract<47:40>(v3080)
  t362 = extract<39:32>(v3080)
  t363 = extract<31:24>(v3080)
  t364 = extract<23:16>(v3080)
  t365 = extract<15:8>(v3080)
  t366 = extract<63:56>(v3106)
  t367 = extract<55:48>(v3106)
  t368 = extract<47:40>(v3106)
  t369 = extract<39:32>(v3106)
  t370 = extract<31:24>(v3106)
  t371 = extract<23:16>(v3106)
  t372 = extract<15:8>(v3106)
  t373 = extract<63:56>(v3119)
  t374 = extract<55:48>(v3119)
  t375 = extract<47:40>(v3119)
  t376 = extract<39:32>(v3119)
  t377 = extract<31:24>(v3119)
  t378 = extract<23:16>(v3119)
  t379 = extract<15:8>(v3119)
  t380 = extract<63:56>(v3132)
  t381 = extract<55:48>(v3132)
  t382 = extract<47:40>(v3132)
  t383 = extract<39:32>(v3132)
  t384 = extract<31:24>(v3132)
  t385 = extract<23:16>(v3132)
  t386 = extract<15:8>(v3132)
  t387 = extract<63:56>(v3145)
  t388 = extract<55:48>(v3145)
  t389 = extract<47:40>(v3145)
  t390 = extract<39:32>(v3145)
  t391 = extract<31:24>(v3145)
  t392 = extract<23:16>(v3145)
  t393 = extract<15:8>(v3145)
  t394 = extract<63:56>(v3184)
  t395 = extract<55:48>(v3184)
  t396 = extract<47:40>(v3184)
  t397 = extract<39:32>(v3184)
  t398 = extract<31:24>(v3184)
  t399 = extract<23:16>(v3184)
  t400 = extract<15:8>(v3184)
  t401 = extract<63:56>(v2794)
  t402 = extract<55:48>(v2794)
  t403 = extract<47:40>(v2794)
  t404 = extract<39:32>(v2794)
  t405 = extract<31:24>(v2794)
  t406 = extract<23:16>(v2794)
  t407 = extract<15:8>(v2794)
  t408 = extract<63:56>(v3573)
  t409 = extract<55:48>(v3573)
  t410 = extract<47:40>(v3573)
  t411 = extract<39:32>(v3573)
  t412 = extract<31:24>(v3573)
  t413 = extract<23:16>(v3573)
  t414 = extract<15:8>(v3573)
  t415 = extract<63:56>(v3637)
  t416 = extract<55:48>(v3637)
  t417 = extract<47:40>(v3637)
  t418 = extract<39:32>(v3637)
  t419 = extract<31:24>(v3637)
  t420 = extract<23:16>(v3637)
  t421 = extract<15:8>(v3637)
  t422 = extract<63:56>(v3701)
  t423 = extract<55:48>(v3701)
  t424 = extract<47:40>(v3701)
  t425 = extract<39:32>(v3701)
  t426 = extract<31:24>(v3701)
  t427 = extract<23:16>(v3701)
  t428 = extract<15:8>(v3701)
  t429 = extract<63:56>(v3765)
  t430 = extract<55:48>(v3765)
  t431 = extract<47:40>(v3765)
  t432 = extract<39:32>(v3765)
  t433 = extract<31:24>(v3765)
  t434 = extract<23:16>(v3765)
  t435 = extract<15:8>(v3765)
  t436 = extract<63:56>(v5110)
  t437 = extract<55:48>(v5110)
  t438 = extract<47:40>(v5110)
  t439 = extract<39:32>(v5110)
  t440 = extract<31:24>(v5110)
  t441 = extract<23:16>(v5110)
  t442 = extract<15:8>(v5110)
  t443 = (v5242 - v5249)
  t444 = (extract<31:0>(v5283) & extract<31:0>(v5173))
  t445 = extract<63:56>(v5332)
  t446 = extract<55:48>(v5332)
  t447 = extract<47:40>(v5332)
  t448 = extract<39:32>(v5332)
  t449 = extract<31:24>(v5331)
  t450 = extract<23:16>(v5331)
  t451 = extract<15:8>(v5331)
  t452 = extract<63:56>(v5463)
  t453 = extract<55:48>(v5463)
  t454 = extract<47:40>(v5463)
  t455 = extract<39:32>(v5463)
  t456 = extract<31:24>(v5463)
  t457 = extract<23:16>(v5463)
  t458 = extract<15:8>(v5463)
  t459 = extract<63:56>(v5545)
  t460 = extract<55:48>(v5545)
  t461 = extract<47:40>(v5545)
  t462 = extract<39:32>(v5545)
  t463 = extract<31:24>(v5545)
  t464 = extract<23:16>(v5545)
  t465 = extract<15:8>(v5545)
  t466 = extract<63:56>(v5585)
  t467 = extract<55:48>(v5585)
  t468 = extract<47:40>(v5585)
  t469 = extract<39:32>(v5585)
  t470 = extract<31:24>(v5585)
  t471 = extract<23:16>(v5585)
  t472 = extract<15:8>(v5585)
  t473 = extract<63:56>(v5754)
  t474 = extract<55:48>(v5754)
  t475 = extract<47:40>(v5754)
  t476 = extract<39:32>(v5754)
  t477 = extract<31:24>(v5754)
  t478 = extract<23:16>(v5754)
  t479 = extract<15:8>(v5754)
  t480 = (v6662 - v6669)
  t481 = extract<63:56>(v6811)
  t482 = extract<55:48>(v6811)
  t483 = extract<47:40>(v6811)
  t484 = extract<39:32>(v6811)
  t485 = extract<31:24>(v6811)
  t486 = extract<23:16>(v6811)
  t487 = extract<15:8>(v6811)
  t488 = extract<63:56>(v6939)
  t489 = extract<55:48>(v6939)
  t490 = extract<47:40>(v6939)
  t491 = extract<39:32>(v6939)
  t492 = extract<31:24>(v6939)
  t493 = extract<23:16>(v6939)
  t494 = extract<15:8>(v6939)
  t495 = extract<63:56>(v7050)
  t496 = extract<55:48>(v7050)
  t497 = extract<47:40>(v7050)
  t498 = extract<39:32>(v7050)
  t499 = extract<63:56>(v7074)
  t500 = extract<55:48>(v7074)
  t501 = extract<47:40>(v7074)
  t502 = extract<39:32>(v7074)
  t503 = extract<31:24>(v7074)
  t504 = extract<23:16>(v7074)
  t505 = extract<15:8>(v7074)
  t506 = extract<63:56>(v7136)
  t507 = extract<55:48>(v7136)
  t508 = extract<47:40>(v7136)
  t509 = extract<39:32>(v7136)
  t510 = extract<31:24>(v7136)
  t511 = extract<23:16>(v7136)
  t512 = extract<15:8>(v7136)
  t513 = extract<63:56>(v7370)
  t514 = extract<55:48>(v7370)
  t515 = extract<47:40>(v7370)
  t516 = extract<39:32>(v7370)
  t517 = extract<31:24>(v7370)
  t518 = extract<23:16>(v7370)
  t519 = extract<15:8>(v7370)
  t520 = extract<31:0>(v7400)
  t521 = (v7402 & 0x1fff)
  t522 = (v7405 << 0x5)
  t523 = (v7421 << 0x5)
  t524 = (v7424 & 0x3fc0000)
  t525 = (v7432 | v7413)
  t526 = extract<31:0>((v7441 + v7393))
  t527 = (extract<31:0>(v7393) & v7440)
  t528 = (v7448 - v7451)
  t529 = (v7448 & 0x3ffffff)
  t530 = (0x3ffffff & v7461)
  t531 = extract<31:0>(v7389)
  t532 = (v7495 & 0x3ffffff)
  t533 = (extract<31:0>(v7515) << 0x5)
  t534 = (v7530 >> 0x15)
  t535 = (v7533 & 0x1f)
  t536 = (v7541 | v7522)
  t537 = (v7440 - v7413)
  t538 = (v7549 + zext<?>(v7568))
  t539 = extract<31:0>(v7559)
  t540 = (v7583 & v7574)
  t541 = (v7472 - v7480)
  t542 = (v7472 - v7440)
  t543 = (extract<31:0>(v7618) + v7574)
  t544 = (v7626 - extract<31:0>(v7602))
  t545 = extract<63:56>(v7885)
  t546 = extract<55:48>(v7885)
  t547 = extract<47:40>(v7885)
  t548 = extract<39:32>(v7885)
  t549 = extract<31:24>(v7885)
  t550 = extract<23:16>(v7885)
  t551 = extract<15:8>(v7885)
  t552 = (extract<31:0>(v7962) * 0xb924d18b)
  t553 = extract<63:56>(v8081)
  t554 = extract<55:48>(v8081)
  t555 = extract<47:40>(v8081)
  t556 = extract<39:32>(v8081)
  t557 = extract<31:24>(v8081)
  t558 = extract<23:16>(v8081)
  t559 = extract<15:8>(v8081)
  t560 = extract<63:56>(v8114)
  t561 = extract<55:48>(v8114)
  t562 = extract<47:40>(v8114)
  t563 = extract<39:32>(v8114)
  t564 = extract<31:24>(v8114)
  t565 = extract<23:16>(v8114)
  t566 = extract<15:8>(v8114)
  t567 = extract<63:56>(v8237)
  t568 = extract<55:48>(v8237)
  t569 = extract<47:40>(v8237)
  t570 = extract<39:32>(v8237)
  t571 = extract<31:24>(v8237)
  t572 = extract<23:16>(v8237)
  t573 = extract<15:8>(v8237)
  t574 = extract<63:56>(v8272)
  t575 = extract<55:48>(v8272)
  t576 = extract<47:40>(v8272)
  t577 = extract<39:32>(v8272)
  t578 = extract<31:24>(v8272)
  t579 = extract<23:16>(v8272)
  t580 = extract<15:8>(v8272)
  t581 = extract<63:56>(v8399)
  t582 = extract<55:48>(v8399)
  t583 = extract<47:40>(v8399)
  t584 = extract<39:32>(v8399)
  t585 = extract<31:24>(v8399)
  t586 = extract<23:16>(v8399)
  t587 = extract<15:8>(v8399)
  t588 = extract<63:56>(v8412)
  t589 = extract<55:48>(v8412)
  t590 = extract<47:40>(v8412)
  t591 = extract<39:32>(v8412)
  t592 = extract<31:24>(v8412)
  t593 = extract<23:16>(v8412)
  t594 = extract<15:8>(v8412)
  t595 = extract<63:56>(v8425)
  t596 = extract<55:48>(v8425)
  t597 = extract<47:40>(v8425)
  t598 = extract<39:32>(v8425)
  t599 = extract<31:24>(v8425)
  t600 = extract<23:16>(v8425)
  t601 = extract<15:8>(v8425)
  t602 = extract<63:56>(v8451)
  t603 = extract<55:48>(v8451)
  t604 = extract<47:40>(v8451)
  t605 = extract<39:32>(v8451)
  t606 = extract<31:24>(v8451)
  t607 = extract<23:16>(v8451)
  t608 = extract<15:8>(v8451)
  t609 = extract<63:56>(v7771)
  t610 = extract<55:48>(v7771)
  t611 = extract<47:40>(v7771)
  t612 = extract<39:32>(v7771)
  t613 = extract<31:24>(v7771)
  t614 = extract<23:16>(v7771)
  t615 = extract<15:8>(v7771)
  t616 = extract<63:56>(v8486)
  t617 = extract<55:48>(v8486)
  t618 = extract<47:40>(v8486)
  t619 = extract<39:32>(v8486)
  t620 = extract<31:24>(v8486)
  t621 = extract<23:16>(v8486)
  t622 = extract<15:8>(v8486)
  t623 = extract<63:56>(v8512)
  t624 = extract<55:48>(v8512)
  t625 = extract<47:40>(v8512)
  t626 = extract<39:32>(v8512)
  t627 = extract<31:24>(v8512)
  t628 = extract<23:16>(v8512)
  t629 = extract<15:8>(v8512)
  t630 = extract<63:56>(v8525)
  t631 = extract<55:48>(v8525)
  t632 = extract<47:40>(v8525)
  t633 = extract<39:32>(v8525)
  t634 = extract<31:24>(v8525)
  t635 = extract<23:16>(v8525)
  t636 = extract<15:8>(v8525)
  t637 = extract<63:56>(v8538)
  t638 = extract<55:48>(v8538)
  t639 = extract<47:40>(v8538)
  t640 = extract<39:32>(v8538)
  t641 = extract<31:24>(v8538)
  t642 = extract<23:16>(v8538)
  t643 = extract<15:8>(v8538)
  t644 = extract<63:56>(v8551)
  t645 = extract<55:48>(v8551)
  t646 = extract<47:40>(v8551)
  t647 = extract<39:32>(v8551)
  t648 = extract<31:24>(v8551)
  t649 = extract<23:16>(v8551)
  t650 = extract<15:8>(v8551)
  t651 = ((((v8389 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b)
  t652 = zext<?>(v8591)
  t653 = extract<63:56>(v8626)
  t654 = extract<55:48>(v8626)
  t655 = extract<47:40>(v8626)
  t656 = extract<39:32>(v8626)
  t657 = extract<31:24>(v8626)
  t658 = extract<23:16>(v8626)
  t659 = extract<15:8>(v8626)
  t660 = extract<63:56>(v8634)
  t661 = extract<55:48>(v8634)
  t662 = extract<47:40>(v8634)
  t663 = extract<39:32>(v8634)
  t664 = extract<31:24>(v8634)
  t665 = extract<23:16>(v8634)
  t666 = extract<15:8>(v8634)
  t667 = extract<63:56>(v8680)
  t668 = extract<55:48>(v8680)
  t669 = extract<47:40>(v8680)
  t670 = extract<39:32>(v8680)
  t671 = extract<31:24>(v8680)
  t672 = extract<23:16>(v8680)
  t673 = extract<15:8>(v8680)
  t674 = extract<63:56>(v9018)
  t675 = extract<55:48>(v9018)
  t676 = extract<47:40>(v9018)
  t677 = extract<39:32>(v9018)
  t678 = extract<31:24>(v9018)
  t679 = extract<23:16>(v9018)
  t680 = extract<15:8>(v9018)
  t681 = concat(v8654, v8655, v8656, v8657, v8658, v8659, v8660, v8661, v8643, v8644, v8645, v8646, v8647, v8648, v8649, v8650)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427337bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f1f435: mov rbp, rsp
    rbp = v2770;

    // 0x141f1f43f: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141f1f447: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141f1f456: mov rdx, rax
    rdx = v2796;

    // 0x141f1f459: mov r9, rax
    r9 = v2796;

    // 0x141f1f45c: sub rdx, rdi
    rdx = t1;

    // 0x141f1f45f: mov r10, r12
    r10 = v2673;

    // 0x141f1f462: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141f1f477: setb bl
    rbx = t2;

    // 0x141f1f4c9: mov rax, rsi
    rax = v2904;

    // 0x141f1f4d3: mov rcx, r9
    rcx = v2800;

    // 0x141f1f4d9: mov rsi, rcx
    rsi = v2921;

    // 0x141f1f4ec: or bl, al
    rbx = t2;

    // 0x141f1f4f2: imul r9, r11
    r9 = v2941;

    // 0x141f1f503: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x141f1f50d: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x141f1f515: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x141f1f528: mov rsi, qword ptr [r10 + 0x50]
    rsi = v2054;

    // 0x141f1f533: mov r14, qword ptr [r10 + 0x88]
    r14 = v2058;

    // 0x141f1f541: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x141f1f54f: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x141f1f55d: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x141f1f56b: mov rax, qword ptr [r10 + 0xf8]
    rax = v2053;

    // 0x141f1f579: mov r9, qword ptr [r10 + 0x120]
    r9 = v2057;

    // 0x141f1f584: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x141f1f592: mov r13, qword ptr [r10 + 0x158]
    r13 = v2059;

    // 0x141f1f5b9: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x141f1f5e6: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f5f9: imul r8, r11
    r8 = v3233;

    // 0x141f1f61e: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f631: imul r8, r11
    r8 = v3295;

    // 0x141f1f656: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f669: imul r8, r11
    r8 = v3357;

    // 0x141f1f68e: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f6a1: imul r8, r11
    r8 = v3419;

    // 0x141f1f6c6: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f6d9: imul r8, r11
    r8 = v3481;

    // 0x141f1f6fe: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f711: imul r8, r11
    r8 = v3543;

    // 0x141f1f725: mov rax, qword ptr [rbp - 0x40]
    rax = v3119;

    // 0x141f1f73a: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f74d: imul r8, r11
    r8 = v3607;

    // 0x141f1f761: mov rax, qword ptr [rbp - 0xc0]
    rax = v3132;

    // 0x141f1f779: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f78c: imul r8, r11
    r8 = v3671;

    // 0x141f1f7a0: mov rax, qword ptr [rbp - 0x30]
    rax = v3015;

    // 0x141f1f7b5: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f7c8: imul r8, r11
    r8 = v3735;

    // 0x141f1f7dc: mov rax, qword ptr [rbp - 0x18]
    rax = v3002;

    // 0x141f1f7f1: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f82e: imul r8, r11
    r8 = v3799;

    // 0x141f1f836: mov rsi, rax
    rsi = v3817;

    // 0x141f1f84d: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3067;

    // 0x141f1f854: mov rdi, rbx
    rdi = v3881;

    // 0x141f1f87a: mov r13, qword ptr [rbp - 0x10]
    r13 = v2847;

    // 0x141f1f882: add rdx, r8
    rdx = v3903;

    // 0x141f1f8a2: mov r14, qword ptr [rbp - 0x88]
    r14 = v2904;

    // 0x141f1f8c6: mov rdi, rcx
    rdi = v2921;

    // 0x141f1f8cc: sub rdi, r8
    rdi = v4007;

    // 0x141f1f8df: add rdx, r8
    rdx = v4033;

    // 0x141f1f8e6: add rdx, r10
    rdx = v4041;

    // 0x141f1f8e9: mov rdi, rsi
    rdi = v3859;

    // 0x141f1f8ec: sub rdi, r9
    rdi = v4061;

    // 0x141f1f900: sub r8, r9
    r8 = v4077;

    // 0x141f1f903: add r9, rdi
    r9 = v4071;

    // 0x141f1f906: sub r8, rdi
    r8 = v4084;

    // 0x141f1f91a: add rdi, r9
    rdi = v4092;

    // 0x141f1f952: imul rdi, r11
    rdi = v4172;

    // 0x141f1f975: mov rdx, rcx
    rdx = v2921;

    // 0x141f1f9ac: mov rdx, rcx
    rdx = v2921;

    // 0x141f1f9bf: imul rdi, r11
    rdi = v4275;

    // 0x141f1f9c6: mov rax, r15
    rax = v2792;

    // 0x141f1f9d9: mov r8, rcx
    r8 = v2921;

    // 0x141f1f9ec: imul r9, r11
    r9 = v4217;

    // 0x141f1f9f0: imul rdi, r11
    rdi = v4326;

    // 0x141f1fa15: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fa35: imul rsi, r8
    rsi = v4392;

    // 0x141f1fa4c: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fa5f: imul r10, r8
    r10 = v4452;

    // 0x141f1fa76: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fa89: imul r10, r8
    r10 = v4501;

    // 0x141f1faa4: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fab7: imul r10, r8
    r10 = v4561;

    // 0x141f1fad2: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fae5: imul r10, r8
    r10 = v4621;

    // 0x141f1fb00: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fb13: imul r10, r8
    r10 = v4681;

    // 0x141f1fb2e: mov rdx, rcx
    rdx = v2921;

    // 0x141f1fb41: imul r10, r8
    r10 = v4741;

    // 0x141f1fb48: mov rsi, rax
    rsi = v4295;

    // 0x141f1fb76: imul rdx, r8
    rdx = v4812;

    // 0x141f1fb91: mov rax, qword ptr [rbp - 0x38]
    rax = v3145;

    // 0x141f1fb95: mov r10, rax
    r10 = v4853;

    // 0x141f1fb98: xor r10, rdx
    r10 = t3;

    // 0x141f1fb9b: imul r10, rdx
    r10 = t4;

    // 0x141f1fb9f: mov rcx, r10
    rcx = v4864;

    // 0x141f1fba2: shr rcx, 0x3c
    rcx = t5;

    // 0x141f1fba6: mov r8, r10
    r8 = v4864;

    // 0x141f1fba9: shr r8, 0x20
    r8 = t6;

    // 0x141f1fbad: shr r8, cl
    r8 = t7;

    // 0x141f1fbb0: xor r8, r10
    r8 = t8;

    // 0x141f1fbbd: mov r11, rax
    r11 = v4853;

    // 0x141f1fbc0: mov rbx, rax
    rbx = v4853;

    // 0x141f1fbc3: xor r11, r10
    r11 = t9;

    // 0x141f1fbc6: imul r11, r10
    r11 = t10;

    // 0x141f1fbca: mov rcx, r11
    rcx = v4913;

    // 0x141f1fbcd: shr rcx, 0x3c
    rcx = t11;

    // 0x141f1fbd1: mov rax, r11
    rax = v4913;

    // 0x141f1fbd4: shr rax, 0x20
    rax = t12;

    // 0x141f1fbd8: shr rax, cl
    rax = t13;

    // 0x141f1fbdb: imul r8, rdx
    r8 = t14;

    // 0x141f1fbdf: xor rax, r11
    rax = t15;

    // 0x141f1fbe2: imul rax, r10
    rax = t16;

    // 0x141f1fbf0: mov r10, rbx
    r10 = v4904;

    // 0x141f1fbf3: xor r10, rdx
    r10 = t17;

    // 0x141f1fbf6: imul r10, rdx
    r10 = t18;

    // 0x141f1fbfa: mov rcx, r10
    rcx = v4968;

    // 0x141f1fbfd: shr rcx, 0x3c
    rcx = t19;

    // 0x141f1fc01: mov r11, r10
    r11 = v4968;

    // 0x141f1fc04: shr r11, 0x20
    r11 = t20;

    // 0x141f1fc08: shr r11, cl
    r11 = t21;

    // 0x141f1fc0b: xor r11, r10
    r11 = t22;

    // 0x141f1fc0e: imul r11, rdx
    r11 = t23;

    // 0x141f1fc12: xor r11, r8
    r11 = t24;

    // 0x141f1fc1f: xor r10, r11
    r10 = t25;

    // 0x141f1fc2c: mov r11, rbx
    r11 = v4904;

    // 0x141f1fc2f: mov rdx, rbx
    rdx = v4904;

    // 0x141f1fc32: xor r11, rsi
    r11 = t26;

    // 0x141f1fc35: imul r11, rsi
    r11 = t27;

    // 0x141f1fc39: mov rcx, r11
    rcx = v5037;

    // 0x141f1fc3c: shr rcx, 0x3c
    rcx = t28;

    // 0x141f1fc40: mov rbx, r11
    rbx = v5037;

    // 0x141f1fc43: shr rbx, 0x20
    rbx = t29;

    // 0x141f1fc47: shr rbx, cl
    rbx = t30;

    // 0x141f1fc4a: xor rbx, r11
    rbx = t31;

    // 0x141f1fc4d: imul rbx, rsi
    rbx = t32;

    // 0x141f1fc51: xor rbx, r8
    rbx = t33;

    // 0x141f1fc5e: xor rcx, rbx
    rcx = t34;

    // 0x141f1fc72: xor rax, r8
    rax = t35;

    // 0x141f1fc86: add rbx, rax
    rbx = t36;

    // 0x141f1fc8b: or rcx, r10
    rcx = t37;

    // 0x141f1fc8e: mov rax, qword ptr [rbp - 0xf0]
    rax = v4235;

    // 0x141f1fc9b: sete sil
    rsi = t38;

    // 0x141f1fca9: xor rdx, r9
    rdx = t39;

    // 0x141f1fcac: imul rdx, r9
    rdx = t40;

    // 0x141f1fcb0: mov rcx, rdx
    rcx = v5184;

    // 0x141f1fcb3: shr rcx, 0x3c
    rcx = t41;

    // 0x141f1fcb7: mov r10, rdx
    r10 = v5184;

    // 0x141f1fcba: shr r10, 0x20
    r10 = t42;

    // 0x141f1fcbe: shr r10, cl
    r10 = t43;

    // 0x141f1fccf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4352;

    // 0x141f1fcd7: xor r10, rdx
    r10 = t44;

    // 0x141f1fcda: imul r10, r9
    r10 = t45;

    // 0x141f1fcde: xor r10, r8
    r10 = t46;

    // 0x141f1fd05: sete cl
    rcx = t47;

    // 0x141f1fd08: mov r10, rcx
    r10 = v5281;

    // 0x141f1fd15: mov r9, qword ptr [rbp - 0x18]
    r9 = v3002;

    // 0x141f1fd19: mov r8, r9
    r8 = v5287;

    // 0x141f1fd1c: xor r8, rdi
    r8 = t48;

    // 0x141f1fd1f: imul r8, rdi
    r8 = t49;

    // 0x141f1fd23: mov rcx, r8
    rcx = v5298;

    // 0x141f1fd26: shr rcx, 0x3c
    rcx = t50;

    // 0x141f1fd2a: mov rax, r8
    rax = v5298;

    // 0x141f1fd2d: shr rax, 0x20
    rax = t51;

    // 0x141f1fd31: shr rax, cl
    rax = t52;

    // 0x141f1fd42: and r10d, esi
    r10 = t53;

    // 0x141f1fd4c: xor rax, r8
    rax = t54;

    // 0x141f1fd4f: imul rax, rdi
    rax = t55;

    // 0x141f1fd5d: mov rdi, r9
    rdi = v5287;

    // 0x141f1fd60: xor rdi, rdx
    rdi = t56;

    // 0x141f1fd63: imul rdi, rdx
    rdi = t57;

    // 0x141f1fd67: mov rcx, rdi
    rcx = v5372;

    // 0x141f1fd6a: shr rcx, 0x3c
    rcx = t58;

    // 0x141f1fd6e: mov rsi, rdi
    rsi = v5372;

    // 0x141f1fd71: shr rsi, 0x20
    rsi = t59;

    // 0x141f1fd75: shr rsi, cl
    rsi = t60;

    // 0x141f1fd78: xor rsi, rdi
    rsi = t61;

    // 0x141f1fd7b: imul rsi, rdx
    rsi = t62;

    // 0x141f1fd7f: xor rsi, rax
    rsi = t63;

    // 0x141f1fd8c: mov r8, r9
    r8 = v5287;

    // 0x141f1fd8f: mov r11, r9
    r11 = v5287;

    // 0x141f1fd92: xor r8, rdi
    r8 = t64;

    // 0x141f1fd95: imul r8, rdi
    r8 = t65;

    // 0x141f1fd99: mov rcx, r8
    rcx = v5432;

    // 0x141f1fd9c: shr rcx, 0x3c
    rcx = t66;

    // 0x141f1fda0: mov rdx, r8
    rdx = v5432;

    // 0x141f1fda3: shr rdx, 0x20
    rdx = t67;

    // 0x141f1fda7: shr rdx, cl
    rdx = t68;

    // 0x141f1fdb4: xor rcx, rsi
    rcx = t69;

    // 0x141f1fdb7: mov r9, rcx
    r9 = v5463;

    // 0x141f1fdc1: xor rdx, r8
    rdx = t70;

    // 0x141f1fdc4: imul rdx, rdi
    rdx = t71;

    // 0x141f1fdc8: xor rdx, rax
    rdx = t72;

    // 0x141f1fdd5: mov rdi, r11
    rdi = v5423;

    // 0x141f1fdd8: mov r14, r11
    r14 = v5423;

    // 0x141f1fddb: xor rdi, rsi
    rdi = t73;

    // 0x141f1fdde: imul rdi, rsi
    rdi = t74;

    // 0x141f1fde2: mov rcx, rdi
    rcx = v5514;

    // 0x141f1fde5: shr rcx, 0x3c
    rcx = t75;

    // 0x141f1fde9: mov r8, rdi
    r8 = v5514;

    // 0x141f1fdec: shr r8, 0x20
    r8 = t76;

    // 0x141f1fdf0: shr r8, cl
    r8 = t77;

    // 0x141f1fdfd: xor rcx, rdx
    rcx = t78;

    // 0x141f1fe00: mov r11, rcx
    r11 = v5545;

    // 0x141f1fe0a: xor r8, rdi
    r8 = t79;

    // 0x141f1fe0d: imul r8, rsi
    r8 = t80;

    // 0x141f1fe11: xor r8, rax
    r8 = t81;

    // 0x141f1fe1e: xor rcx, r8
    rcx = t82;

    // 0x141f1fe21: mov rdi, rcx
    rdi = v5585;

    // 0x141f1fe2b: imul rbx, r10
    rbx = t83;

    // 0x141f1fe3b: mov r10, qword ptr [rbp - 0x10]
    r10 = v2847;

    // 0x141f1fe50: sub rdx, rbx
    rdx = t84;

    // 0x141f1fe57: mov rcx, r11
    rcx = v5552;

    // 0x141f1fe5a: or rcx, r9
    rcx = t85;

    // 0x141f1fe5f: or rcx, rdi
    rcx = t86;

    // 0x141f1fe62: sete sil
    rsi = t87;

    // 0x141f1fe66: mov r8, rsi
    r8 = v5681;

    // 0x141f1fe73: mov rdi, r14
    rdi = v5505;

    // 0x141f1fe76: xor rdi, rsi
    rdi = t88;

    // 0x141f1fe79: imul rdi, rsi
    rdi = t89;

    // 0x141f1fe7d: mov rcx, rdi
    rcx = v5696;

    // 0x141f1fe80: shr rcx, 0x3c
    rcx = t90;

    // 0x141f1fe84: mov r9, rdi
    r9 = v5696;

    // 0x141f1fe87: shr r9, 0x20
    r9 = t91;

    // 0x141f1fe8b: shr r9, cl
    r9 = t92;

    // 0x141f1fe95: xor r9, rdi
    r9 = t93;

    // 0x141f1fe98: imul r9, rsi
    r9 = t94;

    // 0x141f1fe9c: xor r9, rax
    r9 = t95;

    // 0x141f1fea6: add rdx, rbx
    rdx = v5605;

    // 0x141f1fea9: mov rax, r9
    rax = v5754;

    // 0x141f1feac: sub rax, rdx
    rax = t96;

    // 0x141f1feb9: add r14, rax
    r14 = t97;

    // 0x141f1fec0: add r14, rdx
    r14 = v5772;

    // 0x141f1fecd: mov rax, r15
    rax = v5329;

    // 0x141f1fed7: mov rcx, rax
    rcx = v5823;

    // 0x141f1fede: mov rdx, rax
    rdx = v5823;

    // 0x141f1fef5: mov r8, r15
    r8 = v5329;

    // 0x141f1feff: mov rcx, r8
    rcx = v5870;

    // 0x141f1ff06: mov rax, r8
    rax = v5870;

    // 0x141f1ff1b: mov r11, qword ptr [rbp - 0x88]
    r11 = v2904;

    // 0x141f1ff28: mov r13, r12
    r13 = v2812;

    // 0x141f1ff2f: mov rsi, r14
    rsi = v5804;

    // 0x141f1ff32: neg rsi
    rsi = t98;

    // 0x141f1ff3f: sub r12, r14
    r12 = t99;

    // 0x141f1ff69: mov rbx, rcx
    rbx = v6009;

    // 0x141f1ff7d: mov rdi, r15
    rdi = v5329;

    // 0x141f1ff87: mov rcx, rdi
    rcx = v6035;

    // 0x141f1ff8e: mov r9, rdi
    r9 = v6035;

    // 0x141f1ffc8: mov rdi, r15
    rdi = v5329;

    // 0x141f1ffd9: mov rcx, rdi
    rcx = v6130;

    // 0x141f1ffe0: mov r10, rdi
    r10 = v6130;

    // 0x141f20028: mov r10, r15
    r10 = v5329;

    // 0x141f20032: mov rcx, r10
    rcx = v6242;

    // 0x141f20039: mov r11, r10
    r11 = v6242;

    // 0x141f20054: mov rax, rsi
    rax = v5940;

    // 0x141f20057: sub rax, r12
    rax = v6300;

    // 0x141f20067: add rbx, rax
    rbx = t100;

    // 0x141f20078: sub rsi, r12
    rsi = v5940;

    // 0x141f2007b: sub rsi, rbx
    rsi = v6352;

    // 0x141f20088: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3184;

    // 0x141f2008f: mov r10, r11
    r10 = v6370;

    // 0x141f20092: xor r10, rax
    r10 = t101;

    // 0x141f20095: imul r10, rax
    r10 = t102;

    // 0x141f20099: mov rcx, r10
    rcx = v6381;

    // 0x141f2009c: shr rcx, 0x3c
    rcx = t103;

    // 0x141f200a0: mov rdx, r10
    rdx = v6381;

    // 0x141f200a3: shr rdx, 0x20
    rdx = t104;

    // 0x141f200a7: shr rdx, cl
    rdx = t105;

    // 0x141f200b4: add r9, rsi
    r9 = t106;

    // 0x141f200b7: xor rdx, r10
    rdx = t107;

    // 0x141f200ba: imul rdx, rax
    rdx = t108;

    // 0x141f200c8: mov rsi, r11
    rsi = v6370;

    // 0x141f200cb: xor rsi, rax
    rsi = t109;

    // 0x141f200ce: imul rsi, rax
    rsi = t110;

    // 0x141f200d2: mov rcx, rsi
    rcx = v6442;

    // 0x141f200d5: shr rcx, 0x3c
    rcx = t111;

    // 0x141f200d9: mov r10, rsi
    r10 = v6442;

    // 0x141f200dc: shr r10, 0x20
    r10 = t112;

    // 0x141f200e0: shr r10, cl
    r10 = t113;

    // 0x141f200e3: xor r10, rsi
    r10 = t114;

    // 0x141f200e6: imul r10, rax
    r10 = t115;

    // 0x141f200ea: xor r10, rdx
    r10 = t116;

    // 0x141f200f7: xor rax, r10
    rax = t117;

    // 0x141f20104: mov r10, r11
    r10 = v6370;

    // 0x141f20107: mov r15, r11
    r15 = v6370;

    // 0x141f2010a: xor r10, rsi
    r10 = t118;

    // 0x141f2010d: imul r10, rsi
    r10 = t119;

    // 0x141f20111: mov rcx, r10
    rcx = v6511;

    // 0x141f20114: shr rcx, 0x3c
    rcx = t120;

    // 0x141f20118: mov r11, r10
    r11 = v6511;

    // 0x141f2011b: shr r11, 0x20
    r11 = t121;

    // 0x141f2011f: shr r11, cl
    r11 = t122;

    // 0x141f20122: xor r11, r10
    r11 = t123;

    // 0x141f20125: imul r11, rsi
    r11 = t124;

    // 0x141f20129: xor r11, rdx
    r11 = t125;

    // 0x141f20136: xor rcx, r11
    rcx = t126;

    // 0x141f2013c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3992;

    // 0x141f20155: or rcx, rax
    rcx = t127;

    // 0x141f20158: sete r8b
    r8 = t128;

    // 0x141f20166: mov r10, r15
    r10 = v6502;

    // 0x141f20169: xor r10, rsi
    r10 = t129;

    // 0x141f2016c: imul r10, rsi
    r10 = t130;

    // 0x141f20170: mov rcx, r10
    rcx = v6615;

    // 0x141f20173: shr rcx, 0x3c
    rcx = t131;

    // 0x141f20177: mov r11, r10
    r11 = v6615;

    // 0x141f2017a: shr r11, 0x20
    r11 = t132;

    // 0x141f2017e: shr r11, cl
    r11 = t133;

    // 0x141f20181: xor r11, r10
    r11 = t134;

    // 0x141f20184: imul r11, rsi
    r11 = t135;

    // 0x141f2018b: xor r11, rdx
    r11 = t136;

    // 0x141f201a7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4521;

    // 0x141f201c0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4581;

    // 0x141f201d9: mov r10, qword ptr [rbp - 0x58]
    r10 = v4641;

    // 0x141f201eb: mov r11, qword ptr [rbp - 0x48]
    r11 = v4701;

    // 0x141f201f7: sete dil
    rdi = t137;

    // 0x141f20205: xor r15, r11
    r15 = t138;

    // 0x141f20208: imul r15, r11
    r15 = t139;

    // 0x141f2020c: mov rcx, r15
    rcx = v6754;

    // 0x141f2020f: shr rcx, 0x3c
    rcx = t140;

    // 0x141f20213: mov rax, r15
    rax = v6754;

    // 0x141f20216: shr rax, 0x20
    rax = t141;

    // 0x141f2021a: shr rax, cl
    rax = t142;

    // 0x141f20227: mov r13, qword ptr [rbp - 0x50]
    r13 = v4774;

    // 0x141f20236: xor rax, r15
    rax = t143;

    // 0x141f20239: imul rax, r11
    rax = t144;

    // 0x141f2023d: xor rax, rdx
    rax = t145;

    // 0x141f20244: sub rax, r14
    rax = t146;

    // 0x141f20247: sub rax, r12
    rax = v6829;

    // 0x141f2024a: sub rax, r9
    rax = v6837;

    // 0x141f2024d: sub rax, rbx
    rax = v6845;

    // 0x141f2025a: add rcx, rax
    rcx = t147;

    // 0x141f20263: add r14, qword ptr [rbp - 0x100]
    r14 = t148;

    // 0x141f2026a: add r14, r12
    r14 = v6880;

    // 0x141f2026d: add r14, rbx
    r14 = v6888;

    // 0x141f20270: add r14, r9
    r14 = v6896;

    // 0x141f2027d: add rax, r14
    rax = t149;

    // 0x141f20284: mov r8, rdi
    r8 = v6873;

    // 0x141f2028b: add rax, rcx
    rax = v6914;

    // 0x141f2029c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2812;

    // 0x141f202a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3002;

    // 0x141f202a7: sub rdx, rcx
    rdx = t150;

    // 0x141f202b4: add rax, rdx
    rax = t151;

    // 0x141f202c4: mov rcx, r8
    rcx = v6926;

    // 0x141f202c7: or rcx, qword ptr [rbp - 0xd8]
    rcx = v6578;

    // 0x141f202ce: mov r13, rcx
    r13 = v7001;

    // 0x141f202d1: mov r11, rcx
    r11 = v7001;

    // 0x141f202d4: mov r12, qword ptr [rbp - 0x10]
    r12 = v5958;

    // 0x141f202d8: or r13, r12
    r13 = v7012;

    // 0x141f202db: mov r9, qword ptr [rbp - 0x78]
    r9 = v5626;

    // 0x141f202df: mov rcx, r9
    rcx = v7021;

    // 0x141f202e2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5725;

    // 0x141f202e6: or rcx, rbx
    rcx = v7025;

    // 0x141f202e9: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5332;

    // 0x141f202f0: or rcx, r13
    rcx = v7034;

    // 0x141f202f3: mov r8, qword ptr [rbp - 0x80]
    r8 = v6330;

    // 0x141f202f7: or rcx, r8
    rcx = v7041;

    // 0x141f202fa: imul rax, rcx
    rax = t152;

    // 0x141f202fe: mov r14, rcx
    r14 = v7050;

    // 0x141f20305: add rdx, rax
    rdx = t153;

    // 0x141f20319: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3015;

    // 0x141f2031d: sub rcx, rax
    rcx = t154;

    // 0x141f2032a: add rdx, rcx
    rdx = t155;

    // 0x141f2033a: imul rdx, r14
    rdx = t156;

    // 0x141f2033e: add rcx, rdx
    rcx = t157;

    // 0x141f20357: mov r10, qword ptr [rbp - 0x188]
    r10 = v3028;

    // 0x141f20372: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4352;

    // 0x141f20379: sub rcx, rdx
    rcx = v7187;

    // 0x141f20380: add rcx, rdx
    rcx = v7181;

    // 0x141f20383: or r12, r8
    r12 = v7048;

    // 0x141f20386: lea rax, [rcx + r10]
    rax = v7161;

    // 0x141f20391: mov rbx, r12
    rbx = v7215;

    // 0x141f20398: add rax, rsi
    rax = v7222;

    // 0x141f2039b: add rsi, rcx
    rsi = v7207;

    // 0x141f203a1: mov r8, r11
    r8 = v7010;

    // 0x141f203a8: add rsi, rax
    rsi = v7249;

    // 0x141f203af: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6202;

    // 0x141f203bd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3041;

    // 0x141f203c4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6787;

    // 0x141f203cb: sub rdi, rsi
    rdi = t158;

    // 0x141f203e8: or r11, r8
    r11 = v7353;

    // 0x141f203eb: mov r12, r8
    r12 = v7273;

    // 0x141f203ee: mov rax, rdi
    rax = v7311;

    // 0x141f203f1: imul rax, r11
    rax = v7364;

    // 0x141f203f5: add rax, rsi
    rax = t159;

    // 0x141f203ff: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3080;

    // 0x141f20406: mov rax, r14
    rax = v7389;

    // 0x141f20409: shr rax, 0x1a
    rax = t160;

    // 0x141f2040d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3184;

    // 0x141f20414: mov edi, esi
    rdi = t161;

    // 0x141f20416: and edi, 0x1fff
    rdi = t162;

    // 0x141f2041c: shl edi, 5
    rdi = t163;

    // 0x141f2041f: mov edx, esi
    rdx = t164;

    // 0x141f20421: shl edx, 5
    rdx = t165;

    // 0x141f20424: and edx, 0x3fc0000
    rdx = t166;

    // 0x141f2042a: or edx, edi
    rdx = t167;

    // 0x141f2042c: lea r15d, [rdx + rax]
    r15 = t168;

    // 0x141f20430: and eax, edx
    rax = t169;

    // 0x141f20432: mov r9d, r15d
    r9 = t168;

    // 0x141f20435: sub r15d, eax
    r15 = t170;

    // 0x141f2043d: and r9d, ecx
    r9 = t171;

    // 0x141f20440: and ecx, r15d
    rcx = t172;

    // 0x141f20443: shl r15, 0x1a
    r15 = t173;

    // 0x141f20447: mov r8d, r14d
    r8 = t174;

    // 0x141f2044a: and r8d, 0x3ffffff
    r8 = t175;

    // 0x141f20451: or r8, r15
    r8 = t176;

    // 0x141f20454: mov r15, rsi
    r15 = v7400;

    // 0x141f20457: shr r15, 0x1a
    r15 = t177;

    // 0x141f2045b: shl r15d, 5
    r15 = t178;

    // 0x141f2045f: mov eax, esi
    rax = t179;

    // 0x141f20461: shr eax, 0x15
    rax = t180;

    // 0x141f20464: and eax, 0x1f
    rax = t181;

    // 0x141f20467: or eax, r15d
    rax = t182;

    // 0x141f2046a: mov r15, r14
    r15 = v7389;

    // 0x141f2046d: shr r15, 0x34
    r15 = t183;

    // 0x141f20473: adc eax, 0
    rax = t184;

    // 0x141f20476: mov edi, r15d
    rdi = t185;

    // 0x141f20479: and edi, eax
    rdi = t186;

    // 0x141f2047e: adc di, 0
    rdi = t187;

    // 0x141f20485: adc r15w, 0
    r15 = t188;

    // 0x141f2048a: add r15d, eax
    r15 = t189;

    // 0x141f2048d: sub r15d, edi
    r15 = t190;

    // 0x141f2049a: and r9, r8
    r9 = t191;

    // 0x141f2049d: shl r15, 0x34
    r15 = t192;

    // 0x141f204a1: or r9, r15
    r9 = t193;

    // 0x141f204ae: imul rax, r9
    rax = t194;

    // 0x141f204b2: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3054;

    // 0x141f204b9: sub rax, rcx
    rax = t195;

    // 0x141f204bc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5626;

    // 0x141f204c4: add rcx, rax
    rcx = v7673;

    // 0x141f204c7: sub r9, rcx
    r9 = t196;

    // 0x141f204ca: mov r8, qword ptr [rbp - 0x70]
    r8 = v5725;

    // 0x141f204d2: add rcx, r9
    rcx = v7689;

    // 0x141f204d5: add r9, rax
    r9 = v7685;

    // 0x141f204d8: mov rax, qword ptr [rbp - 0x118]
    rax = v6707;

    // 0x141f204df: sub rax, rcx
    rax = t197;

    // 0x141f204e6: add rcx, rax
    rcx = v7711;

    // 0x141f204e9: add r9, rax
    r9 = v7737;

    // 0x141f204ef: mov r15, r12
    r15 = v7362;

    // 0x141f204f6: add r9, rcx
    r9 = v7741;

    // 0x141f20503: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4295;

    // 0x141f20529: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2812;

    // 0x141f20530: sub rax, rcx
    rax = v7805;

    // 0x141f20540: mov r12, r8
    r12 = v7705;

    // 0x141f20547: add rsi, rcx
    rsi = v7797;

    // 0x141f2054a: or r13, qword ptr [rbp - 0x80]
    r13 = v6330;

    // 0x141f2054e: lea rax, [rsi + rdx]
    rax = v7781;

    // 0x141f20559: add rsi, rax
    rsi = v7851;

    // 0x141f2055c: sub r14, r10
    r14 = t198;

    // 0x141f2055f: imul r14, qword ptr [rbp - 0x18]
    r14 = t199;

    // 0x141f20564: add r14, r10
    r14 = t200;

    // 0x141f2057c: mov r14, rdx
    r14 = v7781;

    // 0x141f2057f: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3093;

    // 0x141f20586: sub rax, rdx
    rax = v7906;

    // 0x141f2059a: mov r13, rdi
    r13 = v7683;

    // 0x141f2059d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3817;

    // 0x141f205a4: sub r8, rdx
    r8 = v7938;

    // 0x141f205ab: sub r8, rcx
    r8 = v7940;

    // 0x141f205b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3119;

    // 0x141f205b6: imul edx, r10d, 0xb924d18b
    rdx = t201;

    // 0x141f205bd: sub rdx, rax
    rdx = v7965;

    // 0x141f205c0: add rax, r8
    rax = v7958;

    // 0x141f205c3: sub rdx, r8
    rdx = v7969;

    // 0x141f205c6: add r8, rcx
    r8 = v7932;

    // 0x141f205c9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7215;

    // 0x141f205d1: add rax, rdx
    rax = v8003;

    // 0x141f205d4: add r8, rdx
    r8 = v8003;

    // 0x141f205e5: add r8, rax
    r8 = v8007;

    // 0x141f205ef: mov rax, qword ptr [rbp - 0xc8]
    rax = v3106;

    // 0x141f205f6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6730;

    // 0x141f205fa: sub rax, rcx
    rax = t202;

    // 0x141f205fd: imul rax, r11
    rax = v8069;

    // 0x141f20601: add rax, rcx
    rax = t203;

    // 0x141f2060b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5329;

    // 0x141f20612: sub r10, rcx
    r10 = t204;

    // 0x141f20615: imul r10, r11
    r10 = v8102;

    // 0x141f20619: add r10, rcx
    r10 = t205;

    // 0x141f2062e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3132;

    // 0x141f20635: sub rax, r8
    rax = t206;

    // 0x141f20642: add rcx, rax
    rcx = t207;

    // 0x141f20649: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4235;

    // 0x141f20650: sub rdx, r8
    rdx = t208;

    // 0x141f20653: sub rdx, rcx
    rdx = v8165;

    // 0x141f2065a: add rdx, rcx
    rdx = v8159;

    // 0x141f2065d: lea rax, [rdx + r8]
    rax = v8139;

    // 0x141f20661: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5268;

    // 0x141f20668: sub rcx, rax
    rcx = t209;

    // 0x141f2066f: add rax, rcx
    rax = v8193;

    // 0x141f20672: add rcx, rdx
    rcx = v8185;

    // 0x141f2067c: add rcx, rax
    rcx = v8209;

    // 0x141f20686: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3145;

    // 0x141f2068a: mov rax, qword ptr [rbp - 0x138]
    rax = v6690;

    // 0x141f20691: sub rcx, rax
    rcx = t210;

    // 0x141f20694: imul rcx, r11
    rcx = v8260;

    // 0x141f20698: add rcx, rax
    rcx = t211;

    // 0x141f206a9: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3171;

    // 0x141f206b8: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3158;

    // 0x141f206cb: mov rax, qword ptr [rbp - 0x88]
    rax = v2904;

    // 0x141f206d2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3992;

    // 0x141f206e0: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6009;

    // 0x141f206e9: mov r13, qword ptr [rbp - 0x158]
    r13 = v5585;

    // 0x141f206f0: or r13, qword ptr [rbp - 0x160]
    r13 = t212;

    // 0x141f20704: or r13, qword ptr [rbp - 0x168]
    r13 = t213;

    // 0x141f20715: mov r13, qword ptr [rbp - 0x178]
    r13 = v4832;

    // 0x141f20720: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2810;

    // 0x141f20727: mov r12, qword ptr [rbp - 0x20]
    r12 = v6939;

    // 0x141f2072e: mov r12, qword ptr [rbp - 0x50]
    r12 = v7074;

    // 0x141f20736: mov r12, qword ptr [rbp - 0x30]
    r12 = v7136;

    // 0x141f2073e: mov r10, qword ptr [rbp - 0x28]
    r10 = v7279;

    // 0x141f20746: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7370;

    // 0x141f2075f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7885;

    // 0x141f2076d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8046;

    // 0x141f2077b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8081;

    // 0x141f20789: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8114;

    // 0x141f20794: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8237;

    // 0x141f207a2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8272;

    // 0x141f207ad: mov r9, rcx
    r9 = v8397;

    // 0x141f207b0: setne cl
    rcx = t214;

    // 0x141f207b3: or cl, bl
    rcx = t215;

    // 0x141f207b5: and cl, dl
    rcx = t216;

    // 0x141f207b7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6873;

    // 0x141f207bb: or rax, rbx
    rax = v8582;

    // 0x141f207be: movzx ecx, cl
    rcx = t217;

    // 0x141f207c1: or rax, rcx
    rax = v8593;

    // 0x141f207c4: or rax, rdi
    rax = v8595;

    // 0x141f207c7: imul r8, rax
    r8 = t218;

    // 0x141f207cb: mul r15
    rax = t219;
    rdx = t220;

    // 0x141f207ce: add rdx, r8
    rdx = t221;

    // 0x141f207d1: add rax, r14
    rax = t222;

    // 0x141f207d4: adc rdx, r11
    rdx = t223;

    // 0x141f207e5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3184;

    // 0x141f207ec: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3132;

    // 0x141f207f3: sub rax, rcx
    rax = t224;

    // 0x141f207f6: imul rax, qword ptr [rbp - 0x18]
    rax = t225;

    // 0x141f207fb: add rax, rcx
    rax = t226;

    // 0x141f2080f: mov r8, qword ptr [rbp - 0x100]
    r8 = v2989;

    // 0x141f20819: mov r15, qword ptr [rbp - 0x78]
    r15 = v5626;

    // 0x141f20821: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5754;

    // 0x141f20828: add rcx, r8
    rcx = t227;

    // 0x141f2082b: sub rcx, rax
    rcx = v8719;

    // 0x141f2082e: mov rdx, rcx
    rdx = v8727;

    // 0x141f2083b: add rcx, rdx
    rcx = t228;

    // 0x141f2083e: mov r14, qword ptr [rbp - 0x70]
    r14 = v5725;

    // 0x141f20846: add rcx, rax
    rcx = v8713;

    // 0x141f20849: sub r13, rcx
    r13 = v8395;

    // 0x141f20859: mov r11, qword ptr [rbp - 0x10]
    r11 = v7215;

    // 0x141f2086b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2812;

    // 0x141f20872: sub rdx, rcx
    rdx = v8789;

    // 0x141f20875: sub rdx, rax
    rdx = v8796;

    // 0x141f20885: add rax, rcx
    rax = v8753;

    // 0x141f20892: add rcx, rax
    rcx = v8830;

    // 0x141f20895: mov r12, qword ptr [rbp - 0x108]
    r12 = v7765;

    // 0x141f208a0: add rcx, rsi
    rcx = v8832;

    // 0x141f208ba: mov r10, qword ptr [rbp - 0x180]
    r10 = v5110;

    // 0x141f208c1: sub rax, r10
    rax = t229;

    // 0x141f208ce: add rcx, rax
    rcx = t230;

    // 0x141f208d5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3067;

    // 0x141f208dc: mov rax, rdi
    rax = v8906;

    // 0x141f208df: sub rax, r10
    rax = t231;

    // 0x141f208e2: mov rdx, rax
    rdx = v8910;

    // 0x141f208e5: sub rdx, rcx
    rdx = v8918;

    // 0x141f208f2: add rsi, rdx
    rsi = t232;

    // 0x141f208fd: add rax, qword ptr [rbp - 0x60]
    rax = t233;

    // 0x141f20901: sub rax, rcx
    rax = v8942;

    // 0x141f20904: sub rax, rsi
    rax = v8950;

    // 0x141f20911: add rdx, rax
    rdx = t234;

    // 0x141f20918: mov rax, r10
    rax = v8882;

    // 0x141f2091b: add rax, r8
    rax = t235;

    // 0x141f2091e: add rax, rcx
    rax = v8982;

    // 0x141f20921: add rax, rsi
    rax = v8990;

    // 0x141f20924: mov rcx, rax
    rcx = v8998;

    // 0x141f20931: add rax, rcx
    rax = t236;

    // 0x141f20934: add rax, rdx
    rax = v9010;

    // 0x141f20957: mov r10, rdi
    r10 = v8906;

    // 0x141f20967: add rcx, rax
    rcx = v9063;

    // 0x141f2097b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5332;

    // 0x141f20982: imul rax, rcx
    rax = t237;

    // 0x141f20990: imul rdx, rcx
    rdx = t238;

    // 0x141f2099e: add rcx, rdx
    rcx = t239;

    // 0x141f209a5: sub rdx, rcx
    rdx = v9100;

    // 0x141f209b2: add rsi, rdx
    rsi = t240;

    // 0x141f209b9: sub rdx, rsi
    rdx = v9118;

    // 0x141f209c6: add rdi, rdx
    rdi = t241;

    // 0x141f209cd: sub rdx, rdi
    rdx = v9140;

    // 0x141f209da: add r8, rdx
    r8 = t242;

    // 0x141f209e1: add rax, r10
    rax = t243;

    // 0x141f209e4: add rax, rcx
    rax = v9184;

    // 0x141f209e7: add rax, rsi
    rax = v9192;

    // 0x141f209ea: add rax, rdi
    rax = v9200;

    // 0x141f209ed: add rax, r8
    rax = v9208;

    // 0x141f209fa: add rcx, rax
    rcx = t244;

    // 0x141f209fd: add rcx, qword ptr [rbp - 0x20]
    rcx = t245;

    // 0x141f20a01: mov r12, r9
    r12 = v8564;

    // 0x141f20a0b: pop rbp
    rbp = v2057;

    // 0x1403bfa5c: mov rsp, r12
    rsp = v9242;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8425;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8438;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8451;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7771;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8499;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8512;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8525;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8538;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8551;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t246;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8680;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bfa6c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x1403b461f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427337ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427337df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f1f434: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f1f474: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdd360fea19ce39af;

    // 0x141f1f47a: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141f1f489: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdd360fea19ce39b0;

    // 0x141f1f490: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x141f1f4af: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb7c20ac0a6fce3f;

    // 0x141f1f4b2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141f1f4c2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb7c20ac0a6fce40;

    // 0x141f1f4cc: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2904;

    // 0x141f1f4fc: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2810;

    // 0x141f1f506: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x2b;
    *(uint8_t*)0x7fff001fed36 = 0xb;
    *(uint8_t*)0x7fff001fed35 = 0xa8;
    *(uint8_t*)0x7fff001fed34 = 0x74;
    *(uint8_t*)0x7fff001fed33 = 0x93;
    *(uint8_t*)0x7fff001fed32 = 0x6f;
    *(uint8_t*)0x7fff001fed31 = 0x37;
    *(uint64_t*)0x7fff001fed30 = v2989;

    // 0x141f1f511: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t331;
    *(uint8_t*)0x7fff001fee1e = t332;
    *(uint8_t*)0x7fff001fee1d = t333;
    *(uint8_t*)0x7fff001fee1c = t334;
    *(uint8_t*)0x7fff001fee1b = t335;
    *(uint8_t*)0x7fff001fee1a = t336;
    *(uint8_t*)0x7fff001fee19 = t337;
    *(uint64_t*)0x7fff001fee18 = v3002;

    // 0x141f1f519: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t338;
    *(uint8_t*)0x7fff001fee06 = t339;
    *(uint8_t*)0x7fff001fee05 = t340;
    *(uint8_t*)0x7fff001fee04 = t341;
    *(uint8_t*)0x7fff001fee03 = t342;
    *(uint8_t*)0x7fff001fee02 = t343;
    *(uint8_t*)0x7fff001fee01 = t344;
    *(uint64_t*)0x7fff001fee00 = v3015;

    // 0x141f1f521: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3028;

    // 0x141f1f52c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t345;
    *(uint8_t*)0x7fff001fed86 = t346;
    *(uint8_t*)0x7fff001fed85 = t347;
    *(uint8_t*)0x7fff001fed84 = t348;
    *(uint8_t*)0x7fff001fed83 = t349;
    *(uint8_t*)0x7fff001fed82 = t350;
    *(uint8_t*)0x7fff001fed81 = t351;
    *(uint64_t*)0x7fff001fed80 = v3041;

    // 0x141f1f53a: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = t352;
    *(uint8_t*)0x7fff001feca6 = t353;
    *(uint8_t*)0x7fff001feca5 = t354;
    *(uint8_t*)0x7fff001feca4 = t355;
    *(uint8_t*)0x7fff001feca3 = t356;
    *(uint8_t*)0x7fff001feca2 = t357;
    *(uint8_t*)0x7fff001feca1 = t358;
    *(uint64_t*)0x7fff001feca0 = v3054;

    // 0x141f1f548: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3067;

    // 0x141f1f556: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t359;
    *(uint8_t*)0x7fff001fed7e = t360;
    *(uint8_t*)0x7fff001fed7d = t361;
    *(uint8_t*)0x7fff001fed7c = t362;
    *(uint8_t*)0x7fff001fed7b = t363;
    *(uint8_t*)0x7fff001fed7a = t364;
    *(uint8_t*)0x7fff001fed79 = t365;
    *(uint64_t*)0x7fff001fed78 = v3080;

    // 0x141f1f564: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3093;

    // 0x141f1f572: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t366;
    *(uint8_t*)0x7fff001fed6e = t367;
    *(uint8_t*)0x7fff001fed6d = t368;
    *(uint8_t*)0x7fff001fed6c = t369;
    *(uint8_t*)0x7fff001fed6b = t370;
    *(uint8_t*)0x7fff001fed6a = t371;
    *(uint8_t*)0x7fff001fed69 = t372;
    *(uint64_t*)0x7fff001fed68 = v3106;

    // 0x141f1f580: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v3119;

    // 0x141f1f58b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t380;
    *(uint8_t*)0x7fff001fed76 = t381;
    *(uint8_t*)0x7fff001fed75 = t382;
    *(uint8_t*)0x7fff001fed74 = t383;
    *(uint8_t*)0x7fff001fed73 = t384;
    *(uint8_t*)0x7fff001fed72 = t385;
    *(uint8_t*)0x7fff001fed71 = t386;
    *(uint64_t*)0x7fff001fed70 = v3132;

    // 0x141f1f599: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t387;
    *(uint8_t*)0x7fff001fedfe = t388;
    *(uint8_t*)0x7fff001fedfd = t389;
    *(uint8_t*)0x7fff001fedfc = t390;
    *(uint8_t*)0x7fff001fedfb = t391;
    *(uint8_t*)0x7fff001fedfa = t392;
    *(uint8_t*)0x7fff001fedf9 = t393;
    *(uint64_t*)0x7fff001fedf8 = v3145;

    // 0x141f1f5a4: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3158;

    // 0x141f1f5b2: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3171;

    // 0x141f1f5c0: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t394;
    *(uint8_t*)0x7fff001fed96 = t395;
    *(uint8_t*)0x7fff001fed95 = t396;
    *(uint8_t*)0x7fff001fed94 = t397;
    *(uint8_t*)0x7fff001fed93 = t398;
    *(uint8_t*)0x7fff001fed92 = t399;
    *(uint8_t*)0x7fff001fed91 = t400;
    *(uint64_t*)0x7fff001fed90 = v3184;

    // 0x141f1f5d5: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001fec77 = t401;
    *(uint8_t*)0x7fff001fec76 = t402;
    *(uint8_t*)0x7fff001fec75 = t403;
    *(uint8_t*)0x7fff001fec74 = t404;
    *(uint8_t*)0x7fff001fec73 = t405;
    *(uint8_t*)0x7fff001fec72 = t406;
    *(uint8_t*)0x7fff001fec71 = t407;
    *(uint64_t*)0x7fff001fec70 = v2794;

    // 0x141f1f60d: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fec77 = t345;
    *(uint8_t*)0x7fff001fec76 = t346;
    *(uint8_t*)0x7fff001fec75 = t347;
    *(uint8_t*)0x7fff001fec74 = t348;
    *(uint8_t*)0x7fff001fec73 = t349;
    *(uint8_t*)0x7fff001fec72 = t350;
    *(uint8_t*)0x7fff001fec71 = t351;
    *(uint64_t*)0x7fff001fec70 = v3041;

    // 0x141f1f645: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec77 = t366;
    *(uint8_t*)0x7fff001fec76 = t367;
    *(uint8_t*)0x7fff001fec75 = t368;
    *(uint8_t*)0x7fff001fec74 = t369;
    *(uint8_t*)0x7fff001fec73 = t370;
    *(uint8_t*)0x7fff001fec72 = t371;
    *(uint8_t*)0x7fff001fec71 = t372;
    *(uint64_t*)0x7fff001fec70 = v3106;

    // 0x141f1f67d: mov qword ptr [rdi + rdx], rbx
    *(uint64_t*)0x7fff001fec70 = v3028;

    // 0x141f1f6b5: mov qword ptr [rdi + rdx], r14
    *(uint8_t*)0x7fff001fec77 = t352;
    *(uint8_t*)0x7fff001fec76 = t353;
    *(uint8_t*)0x7fff001fec75 = t354;
    *(uint8_t*)0x7fff001fec74 = t355;
    *(uint8_t*)0x7fff001fec73 = t356;
    *(uint8_t*)0x7fff001fec72 = t357;
    *(uint8_t*)0x7fff001fec71 = t358;
    *(uint64_t*)0x7fff001fec70 = v3054;

    // 0x141f1f6ed: mov qword ptr [rdi + rdx], r13
    *(uint8_t*)0x7fff001fec77 = t387;
    *(uint8_t*)0x7fff001fec76 = t388;
    *(uint8_t*)0x7fff001fec75 = t389;
    *(uint8_t*)0x7fff001fec74 = t390;
    *(uint8_t*)0x7fff001fec73 = t391;
    *(uint8_t*)0x7fff001fec72 = t392;
    *(uint8_t*)0x7fff001fec71 = t393;
    *(uint64_t*)0x7fff001fec70 = v3145;

    // 0x141f1f729: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec77 = t408;
    *(uint8_t*)0x7fff001fec76 = t409;
    *(uint8_t*)0x7fff001fec75 = t410;
    *(uint8_t*)0x7fff001fec74 = t411;
    *(uint8_t*)0x7fff001fec73 = t412;
    *(uint8_t*)0x7fff001fec72 = t413;
    *(uint8_t*)0x7fff001fec71 = t414;
    *(uint64_t*)0x7fff001fec70 = v3573;

    // 0x141f1f768: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec77 = t415;
    *(uint8_t*)0x7fff001fec76 = t416;
    *(uint8_t*)0x7fff001fec75 = t417;
    *(uint8_t*)0x7fff001fec74 = t418;
    *(uint8_t*)0x7fff001fec73 = t419;
    *(uint8_t*)0x7fff001fec72 = t420;
    *(uint8_t*)0x7fff001fec71 = t421;
    *(uint64_t*)0x7fff001fec70 = v3637;

    // 0x141f1f7a4: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec77 = t422;
    *(uint8_t*)0x7fff001fec76 = t423;
    *(uint8_t*)0x7fff001fec75 = t424;
    *(uint8_t*)0x7fff001fec74 = t425;
    *(uint8_t*)0x7fff001fec73 = t426;
    *(uint8_t*)0x7fff001fec72 = t427;
    *(uint8_t*)0x7fff001fec71 = t428;
    *(uint64_t*)0x7fff001fec70 = v3701;

    // 0x141f1f7e0: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec77 = t429;
    *(uint8_t*)0x7fff001fec76 = t430;
    *(uint8_t*)0x7fff001fec75 = t431;
    *(uint8_t*)0x7fff001fec74 = t432;
    *(uint8_t*)0x7fff001fec73 = t433;
    *(uint8_t*)0x7fff001fec72 = t434;
    *(uint8_t*)0x7fff001fec71 = t435;
    *(uint64_t*)0x7fff001fec70 = v3765;

    // 0x141f1f832: mov qword ptr [r8 + rax], rdi
    *(uint64_t*)0x7fff001fec70 = v3836;

    // 0x141f1f839: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3817;

    // 0x141f1f8b9: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8d57b110c5d6bfda;

    // 0x141f1f8bf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3992;

    // 0x141f1f927: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4122;

    // 0x141f1f998: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb7;
    *(uint8_t*)0x7fff001fed46 = 0x5b;
    *(uint8_t*)0x7fff001fed45 = 0x79;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xcf;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v4235;

    // 0x141f1fa04: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4352;

    // 0x141f1fa93: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4521;

    // 0x141f1fac1: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4581;

    // 0x141f1faef: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4641;

    // 0x141f1fb1d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4701;

    // 0x141f1fb4b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4295;

    // 0x141f1fb55: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4774;

    // 0x141f1fb80: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xc4;
    *(uint8_t*)0x7fff001fecbe = 0xd6;
    *(uint8_t*)0x7fff001fecbd = 0xb;
    *(uint8_t*)0x7fff001fecbc = 0xc5;
    *(uint8_t*)0x7fff001fecbb = 0xee;
    *(uint8_t*)0x7fff001fecba = 0xdb;
    *(uint8_t*)0x7fff001fecb9 = 0x5d;
    *(uint64_t*)0x7fff001fecb8 = v4832;

    // 0x141f1fc75: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t436;
    *(uint8_t*)0x7fff001fecb6 = t437;
    *(uint8_t*)0x7fff001fecb5 = t438;
    *(uint8_t*)0x7fff001fecb4 = t439;
    *(uint8_t*)0x7fff001fecb3 = t440;
    *(uint8_t*)0x7fff001fecb2 = t441;
    *(uint8_t*)0x7fff001fecb1 = t442;
    *(uint64_t*)0x7fff001fecb0 = v5110;

    // 0x141f1fc95: movdqu xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0xb6;
    *(uint8_t*)0x7fff001fec76 = 0x64;
    *(uint8_t*)0x7fff001fec75 = 0xf6;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint128_t*)0x7fff001fec70 = 0xb664f6013eed9e6d;

    // 0x141f1fcd3: mov dword ptr [rdi + rcx], r11d
    *(uint8_t*)0x7fff001fec73 = 0x30;
    *(uint8_t*)0x7fff001fec72 = 0x40;
    *(uint8_t*)0x7fff001fec71 = 0x49;
    *(uint32_t*)0x7fff001fec70 = 0x30404982;

    // 0x141f1fced: cmp r10, rax
    *(bytes<0>*)<sym> = t443;

    // 0x141f1fcfe: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5268;

    // 0x141f1fd42: and r10d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x141f1fd45: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t445;
    *(uint8_t*)0x7fff001fed4e = t446;
    *(uint8_t*)0x7fff001fed4d = t447;
    *(uint8_t*)0x7fff001fed4c = t448;
    *(uint8_t*)0x7fff001fed4b = t449;
    *(uint8_t*)0x7fff001fed4a = t450;
    *(uint8_t*)0x7fff001fed49 = t451;
    *(uint64_t*)0x7fff001fed48 = v5332;

    // 0x141f1fdba: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t452;
    *(uint8_t*)0x7fff001fecd6 = t453;
    *(uint8_t*)0x7fff001fecd5 = t454;
    *(uint8_t*)0x7fff001fecd4 = t455;
    *(uint8_t*)0x7fff001fecd3 = t456;
    *(uint8_t*)0x7fff001fecd2 = t457;
    *(uint8_t*)0x7fff001fecd1 = t458;
    *(uint64_t*)0x7fff001fecd0 = v5463;

    // 0x141f1fe03: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t459;
    *(uint8_t*)0x7fff001fecce = t460;
    *(uint8_t*)0x7fff001feccd = t461;
    *(uint8_t*)0x7fff001feccc = t462;
    *(uint8_t*)0x7fff001feccb = t463;
    *(uint8_t*)0x7fff001fecca = t464;
    *(uint8_t*)0x7fff001fecc9 = t465;
    *(uint64_t*)0x7fff001fecc8 = v5545;

    // 0x141f1fe24: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t466;
    *(uint8_t*)0x7fff001fecde = t467;
    *(uint8_t*)0x7fff001fecdd = t468;
    *(uint8_t*)0x7fff001fecdc = t469;
    *(uint8_t*)0x7fff001fecdb = t470;
    *(uint8_t*)0x7fff001fecda = t471;
    *(uint8_t*)0x7fff001fecd9 = t472;
    *(uint64_t*)0x7fff001fecd8 = v5585;

    // 0x141f1fe35: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x141f1fe42: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5626;

    // 0x141f1fe91: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5725;

    // 0x141f1fe9f: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t473;
    *(uint8_t*)0x7fff001fecc6 = t474;
    *(uint8_t*)0x7fff001fecc5 = t475;
    *(uint8_t*)0x7fff001fecc4 = t476;
    *(uint8_t*)0x7fff001fecc3 = t477;
    *(uint8_t*)0x7fff001fecc2 = t478;
    *(uint8_t*)0x7fff001fecc1 = t479;
    *(uint64_t*)0x7fff001fecc0 = v5754;

    // 0x141f1ff2b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0x79;
    *(uint8_t*)0x7fff001fedcd = 0x53;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0xe7;
    *(uint8_t*)0x7fff001fedca = 0x87;
    *(uint8_t*)0x7fff001fedc9 = 0x52;
    *(uint64_t*)0x7fff001fedc8 = v2812;

    // 0x141f1ff45: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5958;

    // 0x141f1ff5f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x34;
    *(uint8_t*)0x7fff001fed06 = 0xd5;
    *(uint8_t*)0x7fff001fed05 = 0xbe;
    *(uint8_t*)0x7fff001fed04 = 0x58;
    *(uint8_t*)0x7fff001fed03 = 0x64;
    *(uint8_t*)0x7fff001fed02 = 0xe1;
    *(uint8_t*)0x7fff001fed01 = 0x46;
    *(uint64_t*)0x7fff001fed00 = v5991;

    // 0x141f1ff6c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6009;

    // 0x141f1ffaf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xe8;
    *(uint8_t*)0x7fff001fed0e = 0x1e;
    *(uint8_t*)0x7fff001fed0d = 0xb9;
    *(uint8_t*)0x7fff001fed0c = 0xd7;
    *(uint8_t*)0x7fff001fed0b = 0x71;
    *(uint8_t*)0x7fff001fed0a = 0x67;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v6084;

    // 0x141f1ffba: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141f1ffcb: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0xb6;
    *(uint8_t*)0x7fff001fecf6 = 0x64;
    *(uint8_t*)0x7fff001fecf5 = 0xf6;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x30;
    *(uint8_t*)0x7fff001fecf2 = 0x40;
    *(uint8_t*)0x7fff001fecf1 = 0x49;
    *(uint64_t*)0x7fff001fecf0 = v5329;

    // 0x141f2000b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x4;
    *(uint8_t*)0x7fff001fed16 = 0xa9;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0x27;
    *(uint8_t*)0x7fff001fed13 = 0xbc;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xa4;
    *(uint64_t*)0x7fff001fed10 = v6202;

    // 0x141f20018: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141f2004d: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x30;
    *(uint8_t*)0x7fff001fece6 = 0x3c;
    *(uint8_t*)0x7fff001fece5 = 0xd3;
    *(uint8_t*)0x7fff001fece4 = 0xe7;
    *(uint8_t*)0x7fff001fece3 = 0x1e;
    *(uint8_t*)0x7fff001fece2 = 0xca;
    *(uint8_t*)0x7fff001fece1 = 0xc5;
    *(uint64_t*)0x7fff001fece0 = v6282;

    // 0x141f20070: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6330;

    // 0x141f2014a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6578;

    // 0x141f2019a: cmp r11, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141f201af: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xb6;
    *(uint8_t*)0x7fff001fecfe = 0x64;
    *(uint8_t*)0x7fff001fecfd = 0xf6;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x30;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x49;
    *(uint64_t*)0x7fff001fecf8 = v6690;

    // 0x141f201c8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb6;
    *(uint8_t*)0x7fff001fed1e = 0x64;
    *(uint8_t*)0x7fff001fed1d = 0xf6;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x30;
    *(uint8_t*)0x7fff001fed1a = 0x40;
    *(uint8_t*)0x7fff001fed19 = 0x49;
    *(uint64_t*)0x7fff001fed18 = v6707;

    // 0x141f201f3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xb6;
    *(uint8_t*)0x7fff001fedee = 0x64;
    *(uint8_t*)0x7fff001feded = 0xf6;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x30;
    *(uint8_t*)0x7fff001fedea = 0x40;
    *(uint8_t*)0x7fff001fede9 = 0x49;
    *(uint64_t*)0x7fff001fede8 = v6730;

    // 0x141f2022f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xb6;
    *(uint8_t*)0x7fff001fed26 = 0x64;
    *(uint8_t*)0x7fff001fed25 = 0xf6;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x30;
    *(uint8_t*)0x7fff001fed22 = 0x40;
    *(uint8_t*)0x7fff001fed21 = 0x49;
    *(uint64_t*)0x7fff001fed20 = v6787;

    // 0x141f20240: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t481;
    *(uint8_t*)0x7fff001fedd6 = t482;
    *(uint8_t*)0x7fff001fedd5 = t483;
    *(uint8_t*)0x7fff001fedd4 = t484;
    *(uint8_t*)0x7fff001fedd3 = t485;
    *(uint8_t*)0x7fff001fedd2 = t486;
    *(uint8_t*)0x7fff001fedd1 = t487;
    *(uint64_t*)0x7fff001fedd0 = v6811;

    // 0x141f20287: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6873;

    // 0x141f2028e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v6939;

    // 0x141f20301: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t495;
    *(uint8_t*)0x7fff001fee1e = t496;
    *(uint8_t*)0x7fff001fee1d = t497;
    *(uint8_t*)0x7fff001fee1c = t498;
    *(uint8_t*)0x7fff001fee1b = t449;
    *(uint8_t*)0x7fff001fee1a = t450;
    *(uint8_t*)0x7fff001fee19 = t451;
    *(uint64_t*)0x7fff001fee18 = v7050;

    // 0x141f20308: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t499;
    *(uint8_t*)0x7fff001fede6 = t500;
    *(uint8_t*)0x7fff001fede5 = t501;
    *(uint8_t*)0x7fff001fede4 = t502;
    *(uint8_t*)0x7fff001fede3 = t503;
    *(uint8_t*)0x7fff001fede2 = t504;
    *(uint8_t*)0x7fff001fede1 = t505;
    *(uint64_t*)0x7fff001fede0 = v7074;

    // 0x141f20341: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t506;
    *(uint8_t*)0x7fff001fee06 = t507;
    *(uint8_t*)0x7fff001fee05 = t508;
    *(uint8_t*)0x7fff001fee04 = t509;
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint64_t*)0x7fff001fee00 = v7136;

    // 0x141f20394: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7215;

    // 0x141f203ab: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v7279;

    // 0x141f203f8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t517;
    *(uint8_t*)0x7fff001fed82 = t518;
    *(uint8_t*)0x7fff001fed81 = t519;
    *(uint64_t*)0x7fff001fed80 = v7370;

    // 0x141f20414: mov edi, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141f20416: and edi, 0x1fff
    *(bytes<0>*)<sym> = t521;

    // 0x141f2041c: shl edi, 5
    *(bytes<0>*)<sym> = t522;

    // 0x141f2041f: mov edx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141f20421: shl edx, 5
    *(bytes<0>*)<sym> = t523;

    // 0x141f20424: and edx, 0x3fc0000
    *(bytes<0>*)<sym> = t524;

    // 0x141f2042a: or edx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x141f2042c: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t526;

    // 0x141f20430: and eax, edx
    *(bytes<0>*)<sym> = t527;

    // 0x141f20435: sub r15d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141f2043d: and r9d, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x141f20440: and ecx, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x141f20447: mov r8d, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x141f2044a: and r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t532;

    // 0x141f2045b: shl r15d, 5
    *(bytes<0>*)<sym> = t533;

    // 0x141f2045f: mov eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141f20461: shr eax, 0x15
    *(bytes<0>*)<sym> = t534;

    // 0x141f20464: and eax, 0x1f
    *(bytes<0>*)<sym> = t535;

    // 0x141f20467: or eax, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x141f20471: cmp edx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x141f20473: adc eax, 0
    *(bytes<0>*)<sym> = t538;

    // 0x141f20476: mov edi, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x141f20479: and edi, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141f2047b: cmp r9d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x141f20482: cmp r9d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141f2048a: add r15d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x141f2048d: sub r15d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x141f20567: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t545;
    *(uint8_t*)0x7fff001fed7e = t546;
    *(uint8_t*)0x7fff001fed7d = t547;
    *(uint8_t*)0x7fff001fed7c = t548;
    *(uint8_t*)0x7fff001fed7b = t549;
    *(uint8_t*)0x7fff001fed7a = t550;
    *(uint8_t*)0x7fff001fed79 = t551;
    *(uint64_t*)0x7fff001fed78 = v7885;

    // 0x141f205b6: imul edx, r10d, 0xb924d18b
    *(bytes<0>*)<sym> = t552;

    // 0x141f205de: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7765;

    // 0x141f205e8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8046;

    // 0x141f20604: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v8081;

    // 0x141f2061c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t560;
    *(uint8_t*)0x7fff001fedf6 = t561;
    *(uint8_t*)0x7fff001fedf5 = t562;
    *(uint8_t*)0x7fff001fedf4 = t563;
    *(uint8_t*)0x7fff001fedf3 = t564;
    *(uint8_t*)0x7fff001fedf2 = t565;
    *(uint8_t*)0x7fff001fedf1 = t566;
    *(uint64_t*)0x7fff001fedf0 = v8114;

    // 0x141f2067f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t567;
    *(uint8_t*)0x7fff001fed9e = t568;
    *(uint8_t*)0x7fff001fed9d = t569;
    *(uint8_t*)0x7fff001fed9c = t570;
    *(uint8_t*)0x7fff001fed9b = t571;
    *(uint8_t*)0x7fff001fed9a = t572;
    *(uint8_t*)0x7fff001fed99 = t573;
    *(uint64_t*)0x7fff001fed98 = v8237;

    // 0x141f2069b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v8272;

    // 0x141f2072b: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t581;
    *(uint8_t*)0x7fff001fee46 = t582;
    *(uint8_t*)0x7fff001fee45 = t583;
    *(uint8_t*)0x7fff001fee44 = t584;
    *(uint8_t*)0x7fff001fee43 = t585;
    *(uint8_t*)0x7fff001fee42 = t586;
    *(uint8_t*)0x7fff001fee41 = t587;
    *(uint64_t*)0x7fff001fee40 = v8399;

    // 0x141f20732: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t588;
    *(uint8_t*)0x7fff001fee4e = t589;
    *(uint8_t*)0x7fff001fee4d = t590;
    *(uint8_t*)0x7fff001fee4c = t591;
    *(uint8_t*)0x7fff001fee4b = t592;
    *(uint8_t*)0x7fff001fee4a = t593;
    *(uint8_t*)0x7fff001fee49 = t594;
    *(uint64_t*)0x7fff001fee48 = v8412;

    // 0x141f2073a: mov qword ptr [rcx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t595;
    *(uint8_t*)0x7fff001fee76 = t596;
    *(uint8_t*)0x7fff001fee75 = t597;
    *(uint8_t*)0x7fff001fee74 = t598;
    *(uint8_t*)0x7fff001fee73 = t599;
    *(uint8_t*)0x7fff001fee72 = t600;
    *(uint8_t*)0x7fff001fee71 = t601;
    *(uint64_t*)0x7fff001fee70 = v8425;

    // 0x141f20742: mov qword ptr [rcx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8438;

    // 0x141f2074d: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t602;
    *(uint8_t*)0x7fff001fee96 = t603;
    *(uint8_t*)0x7fff001fee95 = t604;
    *(uint8_t*)0x7fff001fee94 = t605;
    *(uint8_t*)0x7fff001fee93 = t606;
    *(uint8_t*)0x7fff001fee92 = t607;
    *(uint8_t*)0x7fff001fee91 = t608;
    *(uint64_t*)0x7fff001fee90 = v8451;

    // 0x141f20751: mov qword ptr [rcx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t609;
    *(uint8_t*)0x7fff001feece = t610;
    *(uint8_t*)0x7fff001feecd = t611;
    *(uint8_t*)0x7fff001feecc = t612;
    *(uint8_t*)0x7fff001feecb = t613;
    *(uint8_t*)0x7fff001feeca = t614;
    *(uint8_t*)0x7fff001feec9 = t615;
    *(uint64_t*)0x7fff001feec8 = v7771;

    // 0x141f20758: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7865;

    // 0x141f20766: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t616;
    *(uint8_t*)0x7fff001fef2e = t617;
    *(uint8_t*)0x7fff001fef2d = t618;
    *(uint8_t*)0x7fff001fef2c = t619;
    *(uint8_t*)0x7fff001fef2b = t620;
    *(uint8_t*)0x7fff001fef2a = t621;
    *(uint8_t*)0x7fff001fef29 = t622;
    *(uint64_t*)0x7fff001fef28 = v8486;

    // 0x141f20774: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8499;

    // 0x141f20782: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t623;
    *(uint8_t*)0x7fff001fef3e = t624;
    *(uint8_t*)0x7fff001fef3d = t625;
    *(uint8_t*)0x7fff001fef3c = t626;
    *(uint8_t*)0x7fff001fef3b = t627;
    *(uint8_t*)0x7fff001fef3a = t628;
    *(uint8_t*)0x7fff001fef39 = t629;
    *(uint64_t*)0x7fff001fef38 = v8512;

    // 0x141f2078d: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t630;
    *(uint8_t*)0x7fff001fef66 = t631;
    *(uint8_t*)0x7fff001fef65 = t632;
    *(uint8_t*)0x7fff001fef64 = t633;
    *(uint8_t*)0x7fff001fef63 = t634;
    *(uint8_t*)0x7fff001fef62 = t635;
    *(uint8_t*)0x7fff001fef61 = t636;
    *(uint64_t*)0x7fff001fef60 = v8525;

    // 0x141f2079b: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t637;
    *(uint8_t*)0x7fff001fef96 = t638;
    *(uint8_t*)0x7fff001fef95 = t639;
    *(uint8_t*)0x7fff001fef94 = t640;
    *(uint8_t*)0x7fff001fef93 = t641;
    *(uint8_t*)0x7fff001fef92 = t642;
    *(uint8_t*)0x7fff001fef91 = t643;
    *(uint64_t*)0x7fff001fef90 = v8538;

    // 0x141f207a6: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t644;
    *(uint8_t*)0x7fff001fef9e = t645;
    *(uint8_t*)0x7fff001fef9d = t646;
    *(uint8_t*)0x7fff001fef9c = t647;
    *(uint8_t*)0x7fff001fef9b = t648;
    *(uint8_t*)0x7fff001fef9a = t649;
    *(uint8_t*)0x7fff001fef99 = t650;
    *(uint64_t*)0x7fff001fef98 = v8551;

    // 0x141f207be: movzx ecx, cl
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x141f207d7: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t653;
    *(uint8_t*)0x7fff001fefa6 = t654;
    *(uint8_t*)0x7fff001fefa5 = t655;
    *(uint8_t*)0x7fff001fefa4 = t656;
    *(uint8_t*)0x7fff001fefa3 = t657;
    *(uint8_t*)0x7fff001fefa2 = t658;
    *(uint8_t*)0x7fff001fefa1 = t659;
    *(uint64_t*)0x7fff001fefa0 = v8626;

    // 0x141f207de: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t660;
    *(uint8_t*)0x7fff001fefae = t661;
    *(uint8_t*)0x7fff001fefad = t662;
    *(uint8_t*)0x7fff001fefac = t663;
    *(uint8_t*)0x7fff001fefab = t664;
    *(uint8_t*)0x7fff001fefaa = t665;
    *(uint8_t*)0x7fff001fefa9 = t666;
    *(uint64_t*)0x7fff001fefa8 = v8634;

    // 0x141f207fe: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v8680;

    // 0x141f208a3: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x83;
    *(uint8_t*)0x7fff001fefde = 0x9d;
    *(uint8_t*)0x7fff001fefdd = 0xf9;
    *(uint8_t*)0x7fff001fefdc = 0x75;
    *(uint8_t*)0x7fff001fefdb = 0xd7;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v8846;

    // 0x141f20937: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v9018;

    // 0x141f2096a: mov qword ptr [r9 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0xd1;
    *(uint64_t*)0x7fff001fefe8 = v9071;

    // 0x1403bfa5f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x1403bfa64;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t681;

    // 0x1403bfa6c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x1403bfa70;

    // 0x14f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
