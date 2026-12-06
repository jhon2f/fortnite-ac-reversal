# Devirtualized pseudocode — chain bdll_1803e4daf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4daf` |
| seed | `0x81f636db965c149c` |
| insns_emulated | `4000` |
| expected_insns | `1539` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd52e281c64463a5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1492 |
| raw mem_writes | 6258 |
| stmts after lifting | 3120 |
| constant-only writes before fold | 1243 |
| constant-only writes after fold  | 1243 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 714 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb53fd7a8160b8dd8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcd52e281c64463a7
```

## CSE common sub-expressions

```
    t1 = (v4104 >> 0x18)
    t2 = (v4124 - v4078)
    t3 = (v4134 + v4126)
    t4 = (v4146 + v4154)
    t5 = (v4177 ^ v3031)
    t6 = (v4179 - v4197)
    t7 = (v4207 + v4197)
    t8 = zext<?>(v4238)
    t9 = (v4239 - v4236)
   t10 = (v4254 + v4236)
   t11 = (v4328 - v4236)
   t12 = zext<?>(v4584)
   t13 = zext<?>(v4587)
   t14 = zext<?>(v4595)
   t15 = zext<?>(v4600)
   t16 = zext<?>(v4608)
   t17 = zext<?>(v4617)
   t18 = zext<?>(v4620)
   t19 = zext<?>(v4631)
   t20 = concat(extract<63:8>(v4582), 0x0)
   t21 = concat(extract<63:8>(v4582), 0x1)
   t22 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, (((~(v4728) & ~(v4732)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4736)
   t25 = zext<?>(v4739)
   t26 = (v4748 << 0x17)
   t27 = (v4632 | v4750)
   t28 = zext<?>(v4764)
   t29 = zext<?>(v4779)
   t30 = zext<?>(v4782)
   t31 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4793)
   t33 = concat(0x0, (((~(v4810) & ~(v4814)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4838)
   t35 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4849)
   t37 = zext<?>(v4857)
   t38 = zext<?>(v4865)
   t39 = (v4874 & v4757)
   t40 = (v4866 << 0x2e)
   t41 = (v4876 + v4892)
   t42 = (v4911 + v4883)
   t43 = (v4942 + v4892)
   t44 = (v4944 - v4927)
   t45 = (v4927 + v4055)
   t46 = (v4964 + v4960)
   t47 = (v4995 ^ v4991)
   t48 = (v4997 * v4991)
   t49 = (v5008 >> 0x3c)
   t50 = (v5017 >> 0x20)
   t51 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t52 = (v5026 ^ v5004)
   t53 = (v5042 ^ v5040)
   t54 = (v5044 * v5040)
   t55 = (v5055 >> 0x3c)
   t56 = (v5064 >> 0x20)
   t57 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t58 = (v5033 * v4991)
   t59 = (v5073 ^ v5051)
   t60 = (v5084 * v5040)
   t61 = (v5080 ^ v5091)
   t62 = (v5104 ^ v5102)
   t63 = (v5106 * v5102)
   t64 = (v5117 >> 0x3c)
   t65 = (v5126 >> 0x20)
   t66 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t67 = (v5142 ^ v5095)
   t68 = (v5135 ^ v5113)
   t69 = (v5151 * v5102)
   t70 = (v5158 ^ v5091)
   t71 = (v5169 ^ v5162)
   t72 = (v5171 | v5144)
   t73 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t74 = (v5227 ^ v5225)
   t75 = (v5231 * v5225)
   t76 = (v5242 >> 0x3c)
   t77 = (v5251 >> 0x20)
   t78 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t79 = (v5260 ^ v5238)
   t80 = (v5299 * v5225)
   t81 = (v5306 ^ v5091)
   t82 = concat(0x0, ((v5325 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5331)
   t84 = (v5201 * v5332)
   t85 = (v5358 - v5339)
   t86 = (v5376 + v5339)
   t87 = (v5384 + v5392)
   t88 = (v5460 ^ v5456)
   t89 = (v5462 * v5456)
   t90 = (v5473 >> 0x3c)
   t91 = (v5482 >> 0x20)
   t92 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t93 = (v5491 ^ v5469)
   t94 = (v5517 * v5456)
   t95 = (v5532 ^ v5530)
   t96 = (v5536 * v5530)
   t97 = (v5547 >> 0x3c)
   t98 = (v5556 >> 0x20)
   t99 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
  t100 = (v5565 ^ v5543)
  t101 = (v5581 ^ v5579)
  t102 = (v5583 * v5579)
  t103 = (v5594 >> 0x3c)
  t104 = (v5603 >> 0x20)
  t105 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t106 = (v5572 * v5530)
  t107 = (v5612 ^ v5590)
  t108 = (v5623 * v5579)
  t109 = (v5630 ^ v5619)
  t110 = (v5643 ^ v5641)
  t111 = (v5645 * v5641)
  t112 = (v5656 >> 0x3c)
  t113 = (v5665 >> 0x20)
  t114 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t115 = (v5681 ^ v5634)
  t116 = (v5674 ^ v5652)
  t117 = (v5690 * v5641)
  t118 = (v5697 ^ v5619)
  t119 = (v5708 ^ v5701)
  t120 = (v5528 ^ v5619)
  t121 = (v5759 + v5741)
  t122 = (v5710 | v5683)
  t123 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t124 = (v5787 ^ v5785)
  t125 = (v5789 * v5785)
  t126 = (v5800 >> 0x3c)
  t127 = (v5809 >> 0x20)
  t128 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t129 = (v5818 ^ v5796)
  t130 = (v5838 * v5785)
  t131 = (v5845 ^ v5619)
  t132 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t133 = (v5877 ^ v5875)
  t134 = (v5879 * v5875)
  t135 = (v5890 >> 0x3c)
  t136 = (v5899 >> 0x20)
  t137 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t138 = zext<?>(v5915)
  t139 = (v5908 ^ v5886)
  t140 = (v5934 * v5875)
  t141 = (v5941 ^ v5091)
  t142 = (v5761 * v5916)
  t143 = (v5967 - v5963)
  t144 = (v5977 + v5969)
  t145 = (v5979 * v5343)
  t146 = (v5987 + v5963)
  t147 = (v6234 - v5991)
  t148 = (v6453 - v5991)
  t149 = (v6460 - v6261)
  t150 = (v6478 + v6470)
  t151 = (v6581 - v5991)
  t152 = (v6583 - v6468)
  t153 = (v6611 ^ v6607)
  t154 = (v6613 * v6607)
  t155 = (v6624 >> 0x3c)
  t156 = (v6633 >> 0x20)
  t157 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t158 = (v6649 + v6599)
  t159 = (v6642 ^ v6620)
  t160 = (v6659 * v6607)
  t161 = (v6672 ^ v6670)
  t162 = (v6676 * v6670)
  t163 = (v6687 >> 0x3c)
  t164 = (v6696 >> 0x20)
  t165 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
  t166 = (v6705 ^ v6683)
  t167 = (v6712 * v6670)
  t168 = (v6666 ^ v6719)
  t169 = (v6732 ^ v6730)
  t170 = (v6734 * v6730)
  t171 = (v6745 >> 0x3c)
  t172 = (v6754 >> 0x20)
  t173 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t174 = (v6770 ^ v6723)
  t175 = (v6763 ^ v6741)
  t176 = (v6779 * v6730)
  t177 = (v6786 ^ v6719)
  t178 = (v6797 ^ v6790)
  t179 = (v6821 + v5991)
  t180 = (v6876 - v6868)
  t181 = (v6799 | v6772)
  t182 = concat(extract<63:8>(v6914), ((v6919 == 1) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v6914), (((v6919 == 1) ? 0x1 : 0x0) & 0x1))
  t184 = (v6932 ^ v6930)
  t185 = (v6934 * v6930)
  t186 = (v6945 >> 0x3c)
  t187 = (v6954 >> 0x20)
  t188 = (v6956 >> (zext<64>(extract<7:0>(v6947)) & 0x3f))
  t189 = (v6963 ^ v6941)
  t190 = (v6970 * v6930)
  t191 = (v6977 ^ v6719)
  t192 = concat(0x0, ((v6996 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7003)
  t194 = zext<?>(v7006)
  t195 = (v7027 ^ v7025)
  t196 = (v7029 * v7025)
  t197 = (v7040 >> 0x3c)
  t198 = (v7049 >> 0x20)
  t199 = (v7051 >> (zext<64>(extract<7:0>(v7042)) & 0x3f))
  t200 = (v7058 ^ v7036)
  t201 = (v7065 * v7025)
  t202 = (v7072 ^ v6719)
  t203 = (v7094 - v5991)
  t204 = (v7096 - v6836)
  t205 = (v7120 - v7130)
  t206 = (v7140 + v7132)
  t207 = (v7142 * v7007)
  t208 = (v7130 + v7150)
  t209 = (v6868 + v7154)
  t210 = (v7175 - v7167)
  t211 = (v7189 ^ v7185)
  t212 = (v7191 * v7185)
  t213 = (v7202 >> 0x3c)
  t214 = (v7211 >> 0x20)
  t215 = (v7213 >> (zext<64>(extract<7:0>(v7204)) & 0x3f))
  t216 = (v7229 ^ v7227)
  t217 = (v7231 * v7227)
  t218 = (v7242 >> 0x3c)
  t219 = (v7251 >> 0x20)
  t220 = (v7253 >> (zext<64>(extract<7:0>(v7244)) & 0x3f))
  t221 = (v7220 ^ v7198)
  t222 = (v7267 * v7185)
  t223 = (v7260 ^ v7238)
  t224 = (v7278 * v7227)
  t225 = (v7274 ^ v7285)
  t226 = (v7296 ^ v7289)
  t227 = (v7307 ^ v7305)
  t228 = (v7309 * v7305)
  t229 = (v7320 >> 0x3c)
  t230 = (v7329 >> 0x20)
  t231 = (v7331 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t232 = (v7338 ^ v7316)
  t233 = (v7345 * v7305)
  t234 = (v7352 ^ v7285)
  t235 = (v7363 ^ v7356)
  t236 = (v7374 ^ v7372)
  t237 = (v7376 * v7372)
  t238 = (v7387 >> 0x3c)
  t239 = (v7396 >> 0x20)
  t240 = (v7398 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t241 = (v7365 | v7298)
  t242 = (v7405 ^ v7383)
  t243 = (v7419 * v7372)
  t244 = (v7426 ^ v7285)
  t245 = (v7437 ^ v7430)
  t246 = (v7439 | v7412)
  t247 = concat(0x0, ((v7479 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7491)
  t249 = (v7503 ^ v7501)
  t250 = (v7505 * v7501)
  t251 = (v7516 >> 0x3c)
  t252 = (v7525 >> 0x20)
  t253 = (v7527 >> (zext<64>(extract<7:0>(v7518)) & 0x3f))
  t254 = (v7534 ^ v7512)
  t255 = (v7541 * v7501)
  t256 = (v7548 ^ v7285)
  t257 = (v7570 - v7572)
  t258 = (v7574 - v6468)
  t259 = (v7598 - v7130)
  t260 = (v7606 - v7150)
  t261 = (v7614 - v7470)
  t262 = (v7630 + v7622)
  t263 = (v7640 + v2792)
  t264 = (v7642 + v6821)
  t265 = (v7658 + v7154)
  t266 = (v7666 + v7470)
  t267 = (v7632 * v7499)
  t268 = (v7674 + v7682)
  t269 = zext<?>(v7718)
  t270 = zext<?>(v7721)
  t271 = (v7729 >> 0xa)
  t272 = (v7738 & v7731)
  t273 = zext<?>(v7747)
  t274 = zext<?>(v7755)
  t275 = (v7756 | v7748)
  t276 = (v7740 | v7763)
  t277 = (v7763 << 0x28)
  t278 = zext<?>(v7784)
  t279 = zext<?>(v7787)
  t280 = (v7788 << 0x1e)
  t281 = (v7795 | v7777)
  t282 = (v7809 & v7802)
  t283 = (v7485 + v7802)
  t284 = (v7802 & v7485)
  t285 = (v7818 - v7820)
  t286 = (v7827 & v7837)
  t287 = (v7485 >> 0x29)
  t288 = (v7770 >> 0x1)
  t289 = zext<?>(v7860)
  t290 = zext<?>(v7863)
  t291 = zext<?>(v7879)
  t292 = (v7829 & v7837)
  t293 = zext<?>(v7903)
  t294 = (v7904 << 0x29)
  t295 = (v7925 | v7888)
  t296 = (v7939 | v5332)
  t297 = (v7950 - v7932)
  t298 = (v7960 * v7941)
  t299 = (v7948 >> 0x1e)
  t300 = (v7996 - v7932)
  t301 = (v7998 - v7964)
  t302 = (v7962 - v7964)
  t303 = (v7964 + v7932)
  t304 = (v8022 + v8039)
  t305 = (v8014 - v8039)
  t306 = (v8061 | v6886)
  t307 = (v8081 | v7499)
  t308 = (v8101 | v8083)
  t309 = (v8053 * v8125)
  t310 = (v8143 + v8045)
  t311 = (v8225 + v8217)
  t312 = (v8235 * v7968)
  t313 = (v8254 + v8217)
  t314 = (v8256 - v8250)
  t315 = (v8179 ^ v8295)
  t316 = (v8198 & v8297)
  t317 = (v8297 >> 0x12)
  t318 = (v8227 - v8250)
  t319 = (v8318 - v8276)
  t320 = (v8311 + v8217)
  t321 = (v8334 - v8250)
  t322 = (v8250 + v8208)
  t323 = (v8366 - v8276)
  t324 = (v8350 + v8276)
  t325 = (v8390 - v8408)
  t326 = (v8398 + v8408)
  t327 = (v8428 + v8420)
  t328 = (v8438 | v8440)
  t329 = (v8412 * v8442)
  t330 = (v8430 + v8460)
  t331 = (v8483 - v7932)
  t332 = (v8493 * v8237)
  t333 = (v7932 + v8495)
  t334 = -(v8499)
  t335 = (v8495 + v8530)
  t336 = (v8485 - v8534)
  t337 = (v8562 - v8499)
  t338 = (v8569 - v8530)
  t339 = (v8593 + v8585)
  t340 = (v8499 + v8530)
  t341 = (v8607 + v8609)
  t342 = (v8542 - v8609)
  t343 = (v8638 ^ v8295)
  t344 = (v8646 - v8499)
  t345 = (v8653 - v8530)
  t346 = (v8669 - v8603)
  t347 = (v8685 * v8440)
  t348 = (v8611 + v8689)
  t349 = (v8677 - v8689)
  t350 = (v8619 - v8689)
  t351 = (v8693 + v8719)
  t352 = (v8709 - v8719)
  t353 = (v8731 * v8739)
  t354 = (v8741 + v8723)
  t355 = (v8785 + v8764)
  t356 = (v8795 * v7968)
  t357 = zext<?>(v8802)
  t358 = (v8803 + v8764)
  t359 = (v8805 - v8797)
  t360 = (v8787 - v8797)
  t361 = (v8827 - v8823)
  t362 = (v8304 + v8813)
  t363 = (v8847 - v8797)
  t364 = (v8874 - v8823)
  t365 = (v8894 - v8890)
  t366 = (v8910 + v8813)
  t367 = (v8912 - v8797)
  t368 = (v8922 - v8823)
  t369 = (v8797 + v8940)
  t370 = (v8948 + v8823)
  t371 = (v8972 * v8687)
  t372 = (v8930 - v8974)
  t373 = (v8978 - v8890)
  t374 = (v8964 + v8890)
  t375 = (v8902 - v8974)
  t376 = (v8994 + v8974)
  t377 = (v9002 - v9018)
  t378 = (v9010 + v9018)
  t379 = (v9022 * v8739)
  t380 = (v9030 + v9038)
  t381 = concat(extract<63:8>(v8974), 0x0)
  t382 = (0x5ce92 + (v9091 + v9093))
  t383 = concat(extract<63:8>(v9042), 0x1)
  t384 = concat(extract<63:8>(v9042), 0x0)
  t385 = (v9191 * v9067)
  t386 = (v9223 - v9221)
  t387 = (v9233 * v9225)
  t388 = (v9225 - v9235)
  t389 = (v9235 + v9221)
  t390 = (v9255 - v9247)
  t391 = (v9247 + v9267)
  t392 = (v9239 - v9267)
  t393 = (v9279 * v9189)
  t394 = (v9293 ^ v9291)
  t395 = (v9295 * v9291)
  t396 = (v9306 >> 0x3c)
  t397 = (v9315 >> 0x20)
  t398 = (v9317 >> (zext<64>(extract<7:0>(v9308)) & 0x3f))
  t399 = (v9287 + v9271)
  t400 = (v9324 ^ v9302)
  t401 = (v9350 * v9291)
  t402 = (v9363 ^ v9361)
  t403 = (v9365 * v9361)
  t404 = (v9376 >> 0x3c)
  t405 = (v9385 >> 0x20)
  t406 = (v9387 >> (zext<64>(extract<7:0>(v9378)) & 0x3f))
  t407 = (v9394 ^ v9372)
  t408 = (v9401 * v9361)
  t409 = (v9408 ^ v9357)
  t410 = (v9419 ^ v9412)
  t411 = (v9428 + v9421)
  t412 = (v9438 & v9440)
  t413 = (v9430 + v9449)
  t414 = (v9451 & v9440)
  t415 = (v9460 * v9449)
  t416 = (v9466 * v9462)
  t417 = (v9462 * v9472)
  t418 = (v9474 + v9449)
  t419 = (v9486 - v9449)
  t420 = (v9430 >> 0x29)
  t421 = zext<?>(v9520)
  t422 = (v9521 << 0x29)
  t423 = (v9529 | v9453)
  t424 = (v9543 * v9536)
  t425 = (v9545 + v9488)
  t426 = (v9549 * v9557)
  t427 = (v9478 + v9559)
  t428 = (v9468 - v9559)
  t429 = (v9563 + v9587)
  t430 = (v9579 + v9571)
  t431 = (v9599 - v9587)
  t432 = (v9571 - v9587)
  t433 = (v9637 * v8103)
  t434 = (v9645 + v9629)
  t435 = (v9670 | v9672)
  t436 = (v9674 | v8063)
  t437 = (v9690 | v9681)
  t438 = (v9713 - v9711)
  t439 = (v9704 * v9715)
  t440 = (v9723 + v9711)
  t441 = (v9766 - v9759)
  t442 = (v9731 - v9759)
  t443 = (v9811 + v9803)
  t444 = (v9829 + v9831)
  t445 = (v9821 - v9831)
  t446 = (v9843 * v8442)
  t447 = (v9851 + v9835)
  t448 = (v9876 - v9874)
  t449 = (v9888 * v9878)
  t450 = (v9874 + v9890)
  t451 = (v9878 - v9890)
  t452 = (v9759 - v9894)
  t453 = (v9894 + v9920)
  t454 = (v9902 - v9920)
  t455 = (v9932 * v9940)
  t456 = (v9942 + v9924)
  t457 = (v9976 + v4179)
  t458 = (v9990 * v9980)
  t459 = (v9982 - v9994)
  t460 = (v9980 - v9994)
  t461 = (v10010 - v10006)
  t462 = (v10018 * v9940)
  t463 = (v9994 + v4055)
  t464 = (v10030 + v10006)
  t465 = (v10038 + v10026)
  t466 = (v10065 ^ v9412)
  t467 = (v10078 * v10074)
  t468 = (v10067 * v10074)
  t469 = (v10080 + v10088)
  t470 = (v10098 * v10090)
  t471 = (v10104 + v10100)
  t472 = (v10084 - v10106)
  t473 = (v10124 + v10114)
  t474 = (v10076 - v10122)
  t475 = (v10126 * v9557)
  t476 = (v10134 - v10142)
  t477 = (v10146 + v10154)
  t478 = (v10166 - v10100)
  t479 = (v10100 + v10142)
  t480 = (v10174 - v10142)
  t481 = (v10192 * v9992)
  t482 = (v10198 + v10194)
  t483 = (v10090 - v10182)
  t484 = (v10218 - v10214)
  t485 = (v10184 - v10214)
  t486 = (v8940 + v10182)
  t487 = (v10156 - v10248)
  t488 = (v10264 + v10248)
  t489 = (v10288 * v10272)
  t490 = (v10256 - v10290)
  t491 = (v10272 - v10290)
  t492 = (v10280 + v10290)
  t493 = (v10302 - v10320)
  t494 = (v10310 + v10320)
  t495 = (v10324 * v10340)
  t496 = (v10332 + v10342)
  t497 = (v10369 + v7076)
  t498 = (v10377 * v10385)
  t499 = (v10391 - v10387)
  t500 = (v10401 + v10387)
  t501 = (v10393 * v10340)
  t502 = (v10403 + v10411)
  t503 = (v10436 - v10434)
  t504 = (v10446 + v10438)
  t505 = (v10448 * v9557)
  t506 = (v10456 + v10434)
  t507 = (v10468 - v10460)
  t508 = (v10478 + v10470)
  t509 = (v10492 - v10460)
  t510 = (v10512 + v10510)
  t511 = (v10460 + v10367)
  t512 = (v10538 + v10530)
  t513 = (v10514 * v10340)
  t514 = (v10540 + v10548)
  t515 = (v10194 - v10210)
  t516 = (v10573 + v10571)
  t517 = (v10595 + v10587)
  t518 = (v10587 - v10605)
  t519 = (v10617 + v10609)
  t520 = (v10619 * v10385)
  t521 = (v10609 - v10627)
  t522 = (v10641 + v10631)
  t523 = (v10655 * v10571)
  t524 = (v10631 - v10651)
  t525 = (v10661 + v10571)
  t526 = (v10669 * v10340)
  t527 = (v10657 + v2920)
  t528 = (v10681 + v10210)
  t529 = (v10697 + v10605)
  t530 = (v10705 + v10639)
  t531 = (v10713 + v10651)
  t532 = (v10721 + v10677)
  t533 = (v10737 + v10729)
  t534 = (v10739 + v9095)
  t535 = (v10933 * v10931)
  t536 = (v10939 >> 0x20)
  t537 = (v10948 >> 0x3c)
  t538 = (v10941 >> (zext<64>(extract<7:0>(v10950)) & 0x3f))
  t539 = (v10957 ^ v10935)
  t540 = (v10966 * v10931)
  t541 = (v10973 ^ v10929)
  t542 = (v10984 * v10977)
  t543 = -(v10986)
  t544 = (v11002 * v10977)
  t545 = -(v11004)
  t546 = (v11020 * v10977)
  t547 = -(v11022)
  t548 = (v11038 * v10977)
  t549 = (v11044 ^ v10929)
  t550 = (v11046 ^ v11040)
  t551 = (v11060 * v10977)
  t552 = (v11066 - v11062)
  t553 = extract<63:56>(v2059)
  t554 = extract<55:48>(v2059)
  t555 = extract<47:40>(v2059)
  t556 = extract<39:32>(v2059)
  t557 = extract<31:24>(v2059)
  t558 = extract<23:16>(v2059)
  t559 = extract<15:8>(v2059)
  t560 = extract<63:56>(v2050)
  t561 = extract<55:48>(v2050)
  t562 = extract<47:40>(v2050)
  t563 = extract<39:32>(v2050)
  t564 = extract<31:24>(v2050)
  t565 = extract<23:16>(v2050)
  t566 = extract<15:8>(v2050)
  t567 = extract<63:56>(v2056)
  t568 = extract<55:48>(v2056)
  t569 = extract<47:40>(v2056)
  t570 = extract<39:32>(v2056)
  t571 = extract<31:24>(v2056)
  t572 = extract<23:16>(v2056)
  t573 = extract<15:8>(v2056)
  t574 = extract<63:56>(v2048)
  t575 = extract<55:48>(v2048)
  t576 = extract<47:40>(v2048)
  t577 = extract<39:32>(v2048)
  t578 = extract<31:24>(v2048)
  t579 = extract<23:16>(v2048)
  t580 = extract<15:8>(v2048)
  t581 = extract<63:56>(v2049)
  t582 = extract<55:48>(v2049)
  t583 = extract<47:40>(v2049)
  t584 = extract<39:32>(v2049)
  t585 = extract<31:24>(v2049)
  t586 = extract<23:16>(v2049)
  t587 = extract<15:8>(v2049)
  t588 = extract<63:56>(v2055)
  t589 = extract<55:48>(v2055)
  t590 = extract<47:40>(v2055)
  t591 = extract<39:32>(v2055)
  t592 = extract<31:24>(v2055)
  t593 = extract<23:16>(v2055)
  t594 = extract<15:8>(v2055)
  t595 = extract<63:56>(v2054)
  t596 = extract<55:48>(v2054)
  t597 = extract<47:40>(v2054)
  t598 = extract<39:32>(v2054)
  t599 = extract<31:24>(v2054)
  t600 = extract<23:16>(v2054)
  t601 = extract<15:8>(v2054)
  t602 = extract<63:56>(v2051)
  t603 = extract<55:48>(v2051)
  t604 = extract<47:40>(v2051)
  t605 = extract<39:32>(v2051)
  t606 = extract<31:24>(v2051)
  t607 = extract<23:16>(v2051)
  t608 = extract<15:8>(v2051)
  t609 = extract<63:56>(v2247)
  t610 = extract<55:48>(v2247)
  t611 = extract<47:40>(v2247)
  t612 = extract<39:32>(v2247)
  t613 = extract<31:24>(v2247)
  t614 = extract<23:16>(v2247)
  t615 = extract<15:8>(v2247)
  t616 = extract<63:56>(v2058)
  t617 = extract<55:48>(v2058)
  t618 = extract<47:40>(v2058)
  t619 = extract<39:32>(v2058)
  t620 = extract<31:24>(v2058)
  t621 = extract<23:16>(v2058)
  t622 = extract<15:8>(v2058)
  t623 = extract<63:56>(v2053)
  t624 = extract<55:48>(v2053)
  t625 = extract<47:40>(v2053)
  t626 = extract<39:32>(v2053)
  t627 = extract<31:24>(v2053)
  t628 = extract<23:16>(v2053)
  t629 = extract<15:8>(v2053)
  t630 = extract<63:56>(v2057)
  t631 = extract<55:48>(v2057)
  t632 = extract<47:40>(v2057)
  t633 = extract<39:32>(v2057)
  t634 = extract<31:24>(v2057)
  t635 = extract<23:16>(v2057)
  t636 = extract<15:8>(v2057)
  t637 = extract<63:56>(v2805)
  t638 = extract<55:48>(v2805)
  t639 = extract<47:40>(v2805)
  t640 = extract<39:32>(v2805)
  t641 = extract<31:24>(v2805)
  t642 = extract<23:16>(v2805)
  t643 = extract<15:8>(v2805)
  t644 = extract<63:56>(v2818)
  t645 = extract<55:48>(v2818)
  t646 = extract<47:40>(v2818)
  t647 = extract<39:32>(v2818)
  t648 = extract<31:24>(v2818)
  t649 = extract<23:16>(v2818)
  t650 = extract<15:8>(v2818)
  t651 = extract<63:56>(v2953)
  t652 = extract<55:48>(v2953)
  t653 = extract<47:40>(v2953)
  t654 = extract<39:32>(v2953)
  t655 = extract<31:24>(v2953)
  t656 = extract<23:16>(v2953)
  t657 = extract<15:8>(v2953)
  t658 = extract<63:56>(v2966)
  t659 = extract<55:48>(v2966)
  t660 = extract<47:40>(v2966)
  t661 = extract<39:32>(v2966)
  t662 = extract<31:24>(v2966)
  t663 = extract<23:16>(v2966)
  t664 = extract<15:8>(v2966)
  t665 = extract<63:56>(v2979)
  t666 = extract<55:48>(v2979)
  t667 = extract<47:40>(v2979)
  t668 = extract<39:32>(v2979)
  t669 = extract<31:24>(v2979)
  t670 = extract<23:16>(v2979)
  t671 = extract<15:8>(v2979)
  t672 = extract<63:56>(v2992)
  t673 = extract<55:48>(v2992)
  t674 = extract<47:40>(v2992)
  t675 = extract<39:32>(v2992)
  t676 = extract<31:24>(v2992)
  t677 = extract<23:16>(v2992)
  t678 = extract<15:8>(v2992)
  t679 = extract<63:56>(v3005)
  t680 = extract<55:48>(v3005)
  t681 = extract<47:40>(v3005)
  t682 = extract<39:32>(v3005)
  t683 = extract<31:24>(v3005)
  t684 = extract<23:16>(v3005)
  t685 = extract<15:8>(v3005)
  t686 = extract<63:56>(v3018)
  t687 = extract<55:48>(v3018)
  t688 = extract<47:40>(v3018)
  t689 = extract<39:32>(v3018)
  t690 = extract<31:24>(v3018)
  t691 = extract<23:16>(v3018)
  t692 = extract<15:8>(v3018)
  t693 = extract<63:56>(v3031)
  t694 = extract<55:48>(v3031)
  t695 = extract<47:40>(v3031)
  t696 = extract<39:32>(v3031)
  t697 = extract<31:24>(v3031)
  t698 = extract<23:16>(v3031)
  t699 = extract<15:8>(v3031)
  t700 = extract<63:56>(v3046)
  t701 = extract<55:48>(v3046)
  t702 = extract<47:40>(v3046)
  t703 = extract<39:32>(v3046)
  t704 = extract<31:24>(v3046)
  t705 = extract<23:16>(v3046)
  t706 = extract<15:8>(v3046)
  t707 = extract<63:56>(v4106)
  t708 = extract<55:48>(v4106)
  t709 = extract<47:40>(v4106)
  t710 = extract<39:32>(v4106)
  t711 = extract<31:24>(v4106)
  t712 = extract<23:16>(v4106)
  t713 = extract<15:8>(v4106)
  t714 = extract<63:56>(v4158)
  t715 = extract<55:48>(v4158)
  t716 = extract<47:40>(v4158)
  t717 = extract<39:32>(v4158)
  t718 = extract<31:24>(v4158)
  t719 = extract<23:16>(v4158)
  t720 = extract<15:8>(v4158)
  t721 = extract<63:56>(v4179)
  t722 = extract<55:48>(v4179)
  t723 = extract<47:40>(v4179)
  t724 = extract<39:32>(v4179)
  t725 = extract<31:24>(v4179)
  t726 = extract<23:16>(v4179)
  t727 = extract<15:8>(v4179)
  t728 = (0x6db30457 & extract<31:0>(v4236))
  t729 = extract<31:0>(v4582)
  t730 = (v4584 | 0x3fffff)
  t731 = extract<31:0>((v4582 + v4580))
  t732 = (v4595 & 0x7fffff)
  t733 = -(v4587)
  t734 = extract<31:0>((v4582 + v4609))
  t735 = (v4617 + 0x3fffff)
  t736 = (v4620 & 0x7fffff)
  t737 = extract<63:56>(v4661)
  t738 = extract<55:48>(v4661)
  t739 = extract<47:40>(v4661)
  t740 = extract<39:32>(v4661)
  t741 = extract<31:24>(v4661)
  t742 = extract<23:16>(v4661)
  t743 = extract<15:8>(v4661)
  t744 = (v4600 - 0x3fffff)
  t745 = (v4631 - v4600)
  t746 = extract<31:0>(v4717)
  t747 = (v4736 - extract<31:0>(v4734))
  t748 = (extract<31:0>(v4629) >> 0x17)
  t749 = (v4779 + v4764)
  t750 = (extract<31:0>(v4791) & extract<31:0>(v4717))
  t751 = (v4739 - v4782)
  t752 = extract<63:56>(v4211)
  t753 = extract<55:48>(v4211)
  t754 = extract<47:40>(v4211)
  t755 = extract<39:32>(v4211)
  t756 = extract<31:24>(v4211)
  t757 = extract<23:16>(v4211)
  t758 = extract<15:8>(v4211)
  t759 = (v4764 + extract<31:0>(v4734))
  t760 = (extract<31:0>(v4847) & extract<31:0>(v4734))
  t761 = (v4849 | extract<31:0>(v4816))
  t762 = (v4793 - v4857)
  t763 = extract<63:56>(v4972)
  t764 = extract<55:48>(v4972)
  t765 = extract<47:40>(v4972)
  t766 = extract<39:32>(v4972)
  t767 = extract<31:24>(v4972)
  t768 = extract<23:16>(v4972)
  t769 = extract<15:8>(v4972)
  t770 = extract<63:56>(v4258)
  t771 = extract<55:48>(v4258)
  t772 = extract<47:40>(v4258)
  t773 = extract<39:32>(v4258)
  t774 = extract<31:24>(v4258)
  t775 = extract<23:16>(v4258)
  t776 = extract<15:8>(v4258)
  t777 = extract<63:56>(v5282)
  t778 = extract<55:48>(v5282)
  t779 = extract<47:40>(v5282)
  t780 = extract<39:32>(v5282)
  t781 = extract<31:24>(v5282)
  t782 = extract<23:16>(v5282)
  t783 = extract<15:8>(v5282)
  t784 = (v5310 - v5317)
  t785 = (extract<31:0>(v5329) & extract<31:0>(v5223))
  t786 = extract<63:56>(v5332)
  t787 = extract<55:48>(v5332)
  t788 = extract<47:40>(v5332)
  t789 = extract<39:32>(v5332)
  t790 = extract<31:24>(v5331)
  t791 = extract<23:16>(v5331)
  t792 = extract<15:8>(v5331)
  t793 = extract<63:56>(v5396)
  t794 = extract<55:48>(v5396)
  t795 = extract<47:40>(v5396)
  t796 = extract<39:32>(v5396)
  t797 = extract<31:24>(v5396)
  t798 = extract<23:16>(v5396)
  t799 = extract<15:8>(v5396)
  t800 = extract<63:56>(v5741)
  t801 = extract<55:48>(v5741)
  t802 = extract<47:40>(v5741)
  t803 = extract<39:32>(v5741)
  t804 = extract<31:24>(v5741)
  t805 = extract<23:16>(v5741)
  t806 = extract<15:8>(v5741)
  t807 = (v5849 - v5856)
  t808 = (extract<31:0>(v5873) & extract<31:0>(v5783))
  t809 = extract<63:56>(v5916)
  t810 = extract<55:48>(v5916)
  t811 = extract<47:40>(v5916)
  t812 = extract<39:32>(v5916)
  t813 = extract<31:24>(v5915)
  t814 = extract<23:16>(v5915)
  t815 = extract<15:8>(v5915)
  t816 = extract<63:56>(v5945)
  t817 = extract<55:48>(v5945)
  t818 = extract<47:40>(v5945)
  t819 = extract<39:32>(v5945)
  t820 = extract<31:24>(v5945)
  t821 = extract<23:16>(v5945)
  t822 = extract<15:8>(v5945)
  t823 = extract<63:56>(v6318)
  t824 = extract<55:48>(v6318)
  t825 = extract<47:40>(v6318)
  t826 = extract<39:32>(v6318)
  t827 = extract<31:24>(v6318)
  t828 = extract<23:16>(v6318)
  t829 = extract<15:8>(v6318)
  t830 = extract<63:56>(v6821)
  t831 = extract<55:48>(v6821)
  t832 = extract<47:40>(v6821)
  t833 = extract<39:32>(v6821)
  t834 = extract<31:24>(v6821)
  t835 = extract<23:16>(v6821)
  t836 = extract<15:8>(v6821)
  t837 = extract<63:56>(v6468)
  t838 = extract<55:48>(v6468)
  t839 = extract<47:40>(v6468)
  t840 = extract<39:32>(v6468)
  t841 = extract<31:24>(v6468)
  t842 = extract<23:16>(v6468)
  t843 = extract<15:8>(v6468)
  t844 = extract<63:56>(v5991)
  t845 = extract<55:48>(v5991)
  t846 = extract<47:40>(v5991)
  t847 = extract<39:32>(v5991)
  t848 = extract<31:24>(v5991)
  t849 = extract<23:16>(v5991)
  t850 = extract<15:8>(v5991)
  t851 = extract<63:56>(v6899)
  t852 = extract<55:48>(v6899)
  t853 = extract<47:40>(v6899)
  t854 = extract<39:32>(v6899)
  t855 = extract<31:24>(v6899)
  t856 = extract<23:16>(v6899)
  t857 = extract<15:8>(v6899)
  t858 = (v6981 - v6988)
  t859 = (((v6919 == 1) ? 0x1 : 0x0) & 0x1)
  t860 = zext<?>(v7002)
  t861 = (extract<31:0>(v7000) & v7003)
  t862 = extract<63:56>(v7007)
  t863 = extract<55:48>(v7007)
  t864 = extract<47:40>(v7007)
  t865 = extract<39:32>(v7007)
  t866 = extract<31:24>(v7006)
  t867 = extract<23:16>(v7006)
  t868 = extract<15:8>(v7006)
  t869 = extract<63:56>(v7076)
  t870 = extract<55:48>(v7076)
  t871 = extract<47:40>(v7076)
  t872 = extract<39:32>(v7076)
  t873 = extract<31:24>(v7076)
  t874 = extract<23:16>(v7076)
  t875 = extract<15:8>(v7076)
  t876 = extract<63:56>(v7154)
  t877 = extract<55:48>(v7154)
  t878 = extract<47:40>(v7154)
  t879 = extract<39:32>(v7154)
  t880 = extract<31:24>(v7154)
  t881 = extract<23:16>(v7154)
  t882 = extract<15:8>(v7154)
  t883 = (extract<31:0>(v7489) & 0x1)
  t884 = extract<63:56>(v7552)
  t885 = extract<55:48>(v7552)
  t886 = extract<47:40>(v7552)
  t887 = extract<39:32>(v7552)
  t888 = extract<31:24>(v7552)
  t889 = extract<23:16>(v7552)
  t890 = extract<15:8>(v7552)
  t891 = extract<63:56>(v7499)
  t892 = extract<55:48>(v7499)
  t893 = extract<47:40>(v7499)
  t894 = extract<39:32>(v7499)
  t895 = extract<31:24>(v7491)
  t896 = extract<23:16>(v7491)
  t897 = extract<15:8>(v7491)
  t898 = extract<63:56>(v7697)
  t899 = extract<55:48>(v7697)
  t900 = extract<47:40>(v7697)
  t901 = extract<39:32>(v7697)
  t902 = extract<31:24>(v7697)
  t903 = extract<23:16>(v7697)
  t904 = extract<15:8>(v7697)
  t905 = extract<31:0>(v7716)
  t906 = (v7718 & 0xffc00)
  t907 = (extract<31:0>(v7731) & 0x3ffffc00)
  t908 = (v7721 >> 0xa)
  t909 = (v7784 & 0x3ff)
  t910 = extract<31:0>(v7846)
  t911 = (v7860 & extract<31:0>(v7853))
  t912 = (v7839 - v7811)
  t913 = ((extract<31:0>(v7846) + extract<31:0>(v7853)) + zext<?>(v7873))
  t914 = (v7839 - v7888)
  t915 = (v7879 - (v7863 + zext<?>(v7897)))
  t916 = extract<63:56>(v8063)
  t917 = extract<55:48>(v8063)
  t918 = extract<47:40>(v8063)
  t919 = extract<39:32>(v8063)
  t920 = extract<31:24>(v8063)
  t921 = extract<23:16>(v8063)
  t922 = extract<15:8>(v8063)
  t923 = extract<63:56>(v8083)
  t924 = extract<55:48>(v8083)
  t925 = extract<47:40>(v8083)
  t926 = extract<39:32>(v8083)
  t927 = extract<31:24>(v8083)
  t928 = extract<23:16>(v8083)
  t929 = extract<15:8>(v8083)
  t930 = extract<63:56>(v8103)
  t931 = extract<55:48>(v8103)
  t932 = extract<47:40>(v8103)
  t933 = extract<39:32>(v8103)
  t934 = extract<31:24>(v8103)
  t935 = extract<23:16>(v8103)
  t936 = extract<15:8>(v8103)
  t937 = extract<63:56>(v8125)
  t938 = extract<55:48>(v8125)
  t939 = extract<47:40>(v8125)
  t940 = extract<39:32>(v8125)
  t941 = extract<31:24>(v8125)
  t942 = extract<23:16>(v8125)
  t943 = extract<15:8>(v8125)
  t944 = extract<63:56>(v8147)
  t945 = extract<55:48>(v8147)
  t946 = extract<47:40>(v8147)
  t947 = extract<39:32>(v8147)
  t948 = extract<31:24>(v8147)
  t949 = extract<23:16>(v8147)
  t950 = extract<15:8>(v8147)
  t951 = extract<63:56>(v7968)
  t952 = extract<55:48>(v7968)
  t953 = extract<47:40>(v7968)
  t954 = extract<39:32>(v7968)
  t955 = extract<31:24>(v7968)
  t956 = extract<23:16>(v7968)
  t957 = extract<15:8>(v7968)
  t958 = extract<63:56>(v8442)
  t959 = extract<55:48>(v8442)
  t960 = extract<47:40>(v8442)
  t961 = extract<39:32>(v8442)
  t962 = extract<31:24>(v8442)
  t963 = extract<23:16>(v8442)
  t964 = extract<15:8>(v8442)
  t965 = extract<63:56>(v8464)
  t966 = extract<55:48>(v8464)
  t967 = extract<47:40>(v8464)
  t968 = extract<39:32>(v8464)
  t969 = extract<31:24>(v8464)
  t970 = extract<23:16>(v8464)
  t971 = extract<15:8>(v8464)
  t972 = extract<15:0>(v2992)
  t973 = zext<?>(v8801)
  t974 = extract<63:56>(v9095)
  t975 = extract<55:48>(v9095)
  t976 = extract<47:40>(v9095)
  t977 = extract<39:32>(v9095)
  t978 = extract<31:24>(v9095)
  t979 = extract<23:16>(v9095)
  t980 = extract<15:8>(v9095)
  t981 = extract<63:56>(v9121)
  t982 = extract<55:48>(v9121)
  t983 = extract<47:40>(v9121)
  t984 = extract<39:32>(v9121)
  t985 = extract<31:24>(v9121)
  t986 = extract<23:16>(v9121)
  t987 = extract<15:8>(v9121)
  t988 = extract<63:56>(v9134)
  t989 = extract<55:48>(v9134)
  t990 = extract<47:40>(v9134)
  t991 = extract<39:32>(v9134)
  t992 = extract<31:24>(v9134)
  t993 = extract<23:16>(v9134)
  t994 = extract<15:8>(v9134)
  t995 = extract<63:56>(v8745)
  t996 = extract<55:48>(v8745)
  t997 = extract<47:40>(v8745)
  t998 = extract<39:32>(v8745)
  t999 = extract<31:24>(v8745)
  t1000 = extract<23:16>(v8745)
  t1001 = extract<15:8>(v8745)
  t1002 = extract<63:56>(v9042)
  t1003 = extract<55:48>(v9042)
  t1004 = extract<47:40>(v9042)
  t1005 = extract<39:32>(v9042)
  t1006 = extract<31:24>(v9042)
  t1007 = extract<23:16>(v9042)
  t1008 = extract<15:8>(v9042)
  t1009 = extract<63:56>(v9202)
  t1010 = extract<55:48>(v9202)
  t1011 = extract<47:40>(v9202)
  t1012 = extract<39:32>(v9202)
  t1013 = extract<31:24>(v9202)
  t1014 = extract<23:16>(v9202)
  t1015 = extract<15:8>(v9202)
  t1016 = extract<63:56>(v9331)
  t1017 = extract<55:48>(v9331)
  t1018 = extract<47:40>(v9331)
  t1019 = extract<39:32>(v9331)
  t1020 = extract<31:24>(v9331)
  t1021 = extract<23:16>(v9331)
  t1022 = extract<15:8>(v9331)
  t1023 = (v9453 - v9442)
  t1024 = ((extract<31:0>(v9505) + 0x3f) + zext<?>(v9514))
  t1025 = extract<63:56>(v9649)
  t1026 = extract<55:48>(v9649)
  t1027 = extract<47:40>(v9649)
  t1028 = extract<39:32>(v9649)
  t1029 = extract<31:24>(v9649)
  t1030 = extract<23:16>(v9649)
  t1031 = extract<15:8>(v9649)
  t1032 = extract<63:56>(v9855)
  t1033 = extract<55:48>(v9855)
  t1034 = extract<47:40>(v9855)
  t1035 = extract<39:32>(v9855)
  t1036 = extract<31:24>(v9855)
  t1037 = extract<23:16>(v9855)
  t1038 = extract<15:8>(v9855)
  t1039 = extract<63:56>(v9946)
  t1040 = extract<55:48>(v9946)
  t1041 = extract<47:40>(v9946)
  t1042 = extract<39:32>(v9946)
  t1043 = extract<31:24>(v9946)
  t1044 = extract<23:16>(v9946)
  t1045 = extract<15:8>(v9946)
  t1046 = extract<63:56>(v9768)
  t1047 = extract<55:48>(v9768)
  t1048 = extract<47:40>(v9768)
  t1049 = extract<39:32>(v9768)
  t1050 = extract<31:24>(v9768)
  t1051 = extract<23:16>(v9768)
  t1052 = extract<15:8>(v9768)
  t1053 = extract<63:56>(v10046)
  t1054 = extract<55:48>(v10046)
  t1055 = extract<47:40>(v10046)
  t1056 = extract<39:32>(v10046)
  t1057 = extract<31:24>(v10046)
  t1058 = extract<23:16>(v10046)
  t1059 = extract<15:8>(v10046)
  t1060 = extract<63:56>(v10346)
  t1061 = extract<55:48>(v10346)
  t1062 = extract<47:40>(v10346)
  t1063 = extract<39:32>(v10346)
  t1064 = extract<31:24>(v10346)
  t1065 = extract<23:16>(v10346)
  t1066 = extract<15:8>(v10346)
  t1067 = extract<63:56>(v10415)
  t1068 = extract<55:48>(v10415)
  t1069 = extract<47:40>(v10415)
  t1070 = extract<39:32>(v10415)
  t1071 = extract<31:24>(v10415)
  t1072 = extract<23:16>(v10415)
  t1073 = extract<15:8>(v10415)
  t1074 = extract<63:56>(v10552)
  t1075 = extract<55:48>(v10552)
  t1076 = extract<47:40>(v10552)
  t1077 = extract<39:32>(v10552)
  t1078 = extract<31:24>(v10552)
  t1079 = extract<23:16>(v10552)
  t1080 = extract<15:8>(v10552)
  t1081 = extract<63:56>(v10809)
  t1082 = extract<55:48>(v10809)
  t1083 = extract<47:40>(v10809)
  t1084 = extract<39:32>(v10809)
  t1085 = extract<31:24>(v10809)
  t1086 = extract<23:16>(v10809)
  t1087 = extract<15:8>(v10809)
  t1088 = extract<63:56>(v10825)
  t1089 = extract<55:48>(v10825)
  t1090 = extract<47:40>(v10825)
  t1091 = extract<39:32>(v10825)
  t1092 = extract<31:24>(v10825)
  t1093 = extract<23:16>(v10825)
  t1094 = extract<15:8>(v10825)
  t1095 = extract<63:56>(v10783)
  t1096 = extract<55:48>(v10783)
  t1097 = extract<47:40>(v10783)
  t1098 = extract<39:32>(v10783)
  t1099 = extract<31:24>(v10783)
  t1100 = extract<23:16>(v10783)
  t1101 = extract<15:8>(v10783)
  t1102 = extract<63:56>(v10839)
  t1103 = extract<55:48>(v10839)
  t1104 = extract<47:40>(v10839)
  t1105 = extract<39:32>(v10839)
  t1106 = extract<31:24>(v10839)
  t1107 = extract<23:16>(v10839)
  t1108 = extract<15:8>(v10839)
  t1109 = extract<63:56>(v10817)
  t1110 = extract<55:48>(v10817)
  t1111 = extract<47:40>(v10817)
  t1112 = extract<39:32>(v10817)
  t1113 = extract<31:24>(v10817)
  t1114 = extract<23:16>(v10817)
  t1115 = extract<15:8>(v10817)
  t1116 = extract<7:0>(v11062)
  t1117 = (0x2 * extract<7:0>(v11062))
  t1118 = (0x3 * extract<7:0>(v11062))
  t1119 = (0x4 * extract<7:0>(v11062))
  t1120 = (0x5 * extract<7:0>(v11062))
  t1121 = (0x6 * extract<7:0>(v11062))
  t1122 = (0x7 * extract<7:0>(v11062))
  t1123 = (0x8 * extract<7:0>(v11062))
  t1124 = (0x9 * extract<7:0>(v11062))
  t1125 = (0xa * extract<7:0>(v11062))
  t1126 = (0xb * extract<7:0>(v11062))
  t1127 = (0xc * extract<7:0>(v11062))
  t1128 = (0xd * extract<7:0>(v11062))
  t1129 = (0xe * extract<7:0>(v11062))
  t1130 = (0xf * extract<7:0>(v11062))
  t1131 = (0x10 * extract<7:0>(v11062))
  t1132 = (0x11 * extract<7:0>(v11062))
  t1133 = (0x12 * extract<7:0>(v11062))
  t1134 = (0x13 * extract<7:0>(v11062))
  t1135 = (0x14 * extract<7:0>(v11062))
  t1136 = (0x15 * extract<7:0>(v11062))
  t1137 = (0x16 * extract<7:0>(v11062))
  t1138 = (0x17 * extract<7:0>(v11062))
  t1139 = (0x18 * extract<7:0>(v11062))
  t1140 = (0x19 * extract<7:0>(v11062))
  t1141 = (0x1a * extract<7:0>(v11062))
  t1142 = (0x1b * extract<7:0>(v11062))
  t1143 = (0x1c * extract<7:0>(v11062))
  t1144 = (0x1d * extract<7:0>(v11062))
  t1145 = (0x1e * extract<7:0>(v11062))
  t1146 = (0x1f * extract<7:0>(v11062))
  t1147 = (0x20 * extract<7:0>(v11062))
  t1148 = (0x21 * extract<7:0>(v11062))
  t1149 = (0x22 * extract<7:0>(v11062))
  t1150 = (0x23 * extract<7:0>(v11062))
  t1151 = (0x24 * extract<7:0>(v11062))
  t1152 = (0x25 * extract<7:0>(v11062))
  t1153 = (0x26 * extract<7:0>(v11062))
  t1154 = (0x27 * extract<7:0>(v11062))
  t1155 = (0x28 * extract<7:0>(v11062))
  t1156 = (0x29 * extract<7:0>(v11062))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815e6905: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18041b4fd: mov rbp, rsp
    rbp = v2770;

    // 0x18041b507: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18041b512: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x18041b51b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18041b527: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18041b52f: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18041b573: mov rdx, rax
    rdx = v2879;

    // 0x18041b576: mov r11, rax
    r11 = v2879;

    // 0x18041b58d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18041b599: imul rsi, r14
    rsi = v2912;

    // 0x18041b5a3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18041b5af: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18041b5be: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18041b5cd: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18041b5d9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18041b5e8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18041b5f7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18041b606: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18041b60e: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18041b638: mov rdx, r11
    rdx = v2889;

    // 0x18041b64b: imul rsi, r14
    rsi = v3093;

    // 0x18041b670: mov rdx, r11
    rdx = v2889;

    // 0x18041b683: imul rsi, r14
    rsi = v3155;

    // 0x18041b6a8: mov rcx, r11
    rcx = v2889;

    // 0x18041b6bb: imul rdx, r14
    rdx = v3217;

    // 0x18041b701: mov rax, r10
    rax = v3044;

    // 0x18041b704: xor r10, rdi
    r10 = v3304;

    // 0x18041b70b: mov rcx, r10
    rcx = v3315;

    // 0x18041b712: mov rsi, r10
    rsi = v3315;

    // 0x18041b729: mov rbx, rax
    rbx = v3306;

    // 0x18041b72c: mov r15, rax
    r15 = v3306;

    // 0x18041b72f: xor rbx, r10
    rbx = v3351;

    // 0x18041b736: mov rcx, rbx
    rcx = v3364;

    // 0x18041b73d: mov rax, rbx
    rax = v3364;

    // 0x18041b75f: mov r10, r15
    r10 = v3355;

    // 0x18041b769: xor r10, rdi
    r10 = v3415;

    // 0x18041b770: mov rcx, r10
    rcx = v3437;

    // 0x18041b777: mov rbx, r10
    rbx = v3437;

    // 0x18041b7d0: mov rbx, r15
    rbx = v3355;

    // 0x18041b7d3: xor rbx, r10
    rbx = v3549;

    // 0x18041b7da: mov rcx, rbx
    rcx = v3560;

    // 0x18041b7e1: mov r15, rbx
    r15 = v3560;

    // 0x18041b82e: mov rsi, rax
    rsi = v3634;

    // 0x18041b831: add rcx, r11
    rcx = v3651;

    // 0x18041b834: imul rcx, r14
    rcx = v3665;

    // 0x18041b85b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2879;

    // 0x18041b85f: mov rdx, rbx
    rdx = v3710;

    // 0x18041b875: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2831;

    // 0x18041b882: imul rdi, rax
    rdi = v3732;

    // 0x18041b886: mov r13, rax
    r13 = v3708;

    // 0x18041b8b7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3267;

    // 0x18041b8bb: mov rdx, rdi
    rdx = v3811;

    // 0x18041b8ef: add rdx, r8
    rdx = v3852;

    // 0x18041b8f2: imul rdx, r14
    rdx = v3864;

    // 0x18041b8f6: mov rcx, rbx
    rcx = v3710;

    // 0x18041b912: imul r8, r13
    r8 = v3896;

    // 0x18041b92a: mov rdx, rdi
    rdx = v3811;

    // 0x18041b95e: mov r13, rsi
    r13 = v3663;

    // 0x18041b965: add r10, r8
    r10 = v3991;

    // 0x18041b98c: mov rsi, rcx
    rsi = v4055;

    // 0x18041b9a6: mov r11, r9
    r11 = v2833;

    // 0x18041b9af: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x18041b9b3: shr rdi, cl
    rdi = t1;

    // 0x18041b9bd: mov rcx, rdi
    rcx = v4106;

    // 0x18041b9c0: sub rcx, rdx
    rcx = t2;

    // 0x18041b9cd: add r8, rcx
    r8 = t3;

    // 0x18041b9dd: imul r8, r14
    r8 = v4136;

    // 0x18041b9e1: add rcx, r8
    rcx = t4;

    // 0x18041b9eb: mov r9, rax
    r9 = v3794;

    // 0x18041b9ee: xor r9, qword ptr [rbp - 0xf0]
    r9 = t5;

    // 0x18041b9fc: mov rax, qword ptr [rbp - 0x110]
    rax = v3046;

    // 0x18041ba03: sub r9, rax
    r9 = t6;

    // 0x18041ba06: imul r9, r14
    r9 = v4199;

    // 0x18041ba0a: add r9, rax
    r9 = t7;

    // 0x18041ba0d: mov rdx, r11
    rdx = v4087;

    // 0x18041ba1e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3018;

    // 0x18041ba25: and r11d, eax
    r11 = t8;

    // 0x18041ba28: sub r11, rax
    r11 = t9;

    // 0x18041ba2b: imul r11, r14
    r11 = v4246;

    // 0x18041ba2f: add r11, rax
    r11 = t10;

    // 0x18041ba32: mov rcx, r10
    rcx = v4016;

    // 0x18041ba35: imul rcx, r14
    rcx = v4266;

    // 0x18041ba39: mov r10, r14
    r10 = v2875;

    // 0x18041ba3c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x18041ba46: mov r14, qword ptr [rbp - 0x10]
    r14 = v3708;

    // 0x18041ba4a: imul rdi, r14
    rdi = v4284;

    // 0x18041ba60: sub rbx, rax
    rbx = t11;

    // 0x18041ba72: mov rdi, rdx
    rdi = v4219;

    // 0x18041ba89: mov r8, qword ptr [rbp - 0x18]
    r8 = v3267;

    // 0x18041bab1: mov rsi, r15
    rsi = v3740;

    // 0x18041bacb: add rax, rdx
    rax = v4436;

    // 0x18041badb: mov r13, rdi
    r13 = v4355;

    // 0x18041bae1: imul rax, r10
    rax = v4448;

    // 0x18041baf5: imul rcx, r14
    rcx = v4489;

    // 0x18041bb09: mov rsi, rdx
    rsi = v4519;

    // 0x18041bb1f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4357;

    // 0x18041bb23: imul rdx, r14
    rdx = v4531;

    // 0x18041bb33: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x18041bb37: mov ecx, edx
    rcx = t12;

    // 0x18041bb39: or ecx, eax
    rcx = t13;

    // 0x18041bb3b: lea esi, [rdx + rax]
    rsi = t14;

    // 0x18041bb44: and esi, r8d
    rsi = t15;

    // 0x18041bb47: neg ecx
    rcx = t16;

    // 0x18041bb49: lea edi, [rdx + rcx]
    rdi = t17;

    // 0x18041bb4c: add edi, 0x3fffff
    rdi = t18;

    // 0x18041bb52: mov rcx, rdx
    rcx = v4582;

    // 0x18041bb55: and edi, r8d
    rdi = t19;

    // 0x18041bb58: mov dl, byte ptr [rbp - 0x40]
    rdx = t20;

    // 0x18041bb5b: or dl, r14b
    rdx = t21;

    // 0x18041bb68: imul rbx, rdx
    rbx = v4330;

    // 0x18041bb73: mov rbx, r13
    rbx = v4465;

    // 0x18041bb8c: setb dl
    rdx = t22;

    // 0x18041bb94: seta r8b
    r8 = t23;

    // 0x18041bb98: mov esi, edx
    rsi = t24;

    // 0x18041bb9a: sub esi, r8d
    rsi = t25;

    // 0x18041bb9d: mov rax, rsi
    rax = v4740;

    // 0x18041bba0: shl rax, 0x17
    rax = t26;

    // 0x18041bba4: or rdi, rax
    rdi = t27;

    // 0x18041bba7: shr ecx, 0x17
    rcx = t28;

    // 0x18041bbac: mov r14d, edx
    r14 = t29;

    // 0x18041bbaf: add r14d, ecx
    r14 = t30;

    // 0x18041bbb2: sete al
    rax = t31;

    // 0x18041bbb5: and eax, edx
    rax = t32;

    // 0x18041bbbc: seta dl
    rdx = t33;

    // 0x18041bbcf: add ecx, r8d
    rcx = t34;

    // 0x18041bbd2: sete sil
    rsi = t35;

    // 0x18041bbd6: and esi, r8d
    rsi = t36;

    // 0x18041bbd9: or esi, edx
    rsi = t37;

    // 0x18041bbdb: sub eax, esi
    rax = t38;

    // 0x18041bbe7: and rcx, rdi
    rcx = t39;

    // 0x18041bbea: shl rax, 0x2e
    rax = t40;

    // 0x18041bbee: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4026;

    // 0x18041bbff: add rcx, r13
    rcx = t41;

    // 0x18041bc02: add rcx, rax
    rcx = t42;

    // 0x18041bc05: imul rcx, r10
    rcx = v4919;

    // 0x18041bc10: mov rax, qword ptr [rbp - 0x78]
    rax = v2992;

    // 0x18041bc14: add rax, r13
    rax = t43;

    // 0x18041bc17: sub rax, rcx
    rax = t44;

    // 0x18041bc1a: imul rax, qword ptr [rbp - 0x10]
    rax = v4952;

    // 0x18041bc1f: add rcx, qword ptr [rbp - 0x108]
    rcx = t45;

    // 0x18041bc26: add rcx, rax
    rcx = t46;

    // 0x18041bc37: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2818;

    // 0x18041bc3e: mov rsi, r14
    rsi = v4993;

    // 0x18041bc41: xor rsi, rdx
    rsi = t47;

    // 0x18041bc44: imul rsi, rdx
    rsi = t48;

    // 0x18041bc48: mov rcx, rsi
    rcx = v5004;

    // 0x18041bc4b: shr rcx, 0x3c
    rcx = t49;

    // 0x18041bc4f: mov rax, rsi
    rax = v5004;

    // 0x18041bc52: shr rax, 0x20
    rax = t50;

    // 0x18041bc56: shr rax, cl
    rax = t51;

    // 0x18041bc59: xor rax, rsi
    rax = t52;

    // 0x18041bc66: mov r9, r14
    r9 = v4993;

    // 0x18041bc69: xor r9, rdi
    r9 = t53;

    // 0x18041bc6c: imul r9, rdi
    r9 = t54;

    // 0x18041bc70: mov rcx, r9
    rcx = v5051;

    // 0x18041bc73: shr rcx, 0x3c
    rcx = t55;

    // 0x18041bc77: mov r15, r9
    r15 = v5051;

    // 0x18041bc7a: shr r15, 0x20
    r15 = t56;

    // 0x18041bc7e: shr r15, cl
    r15 = t57;

    // 0x18041bc81: imul rax, rdx
    rax = t58;

    // 0x18041bc85: xor r15, r9
    r15 = t59;

    // 0x18041bc88: imul r15, rdi
    r15 = t60;

    // 0x18041bc8c: xor rax, r15
    rax = t61;

    // 0x18041bc99: mov rdi, r14
    rdi = v4993;

    // 0x18041bc9c: xor rdi, rdx
    rdi = t62;

    // 0x18041bc9f: imul rdi, rdx
    rdi = t63;

    // 0x18041bca3: mov rcx, rdi
    rcx = v5113;

    // 0x18041bca6: shr rcx, 0x3c
    rcx = t64;

    // 0x18041bcaa: mov r9, rdi
    r9 = v5113;

    // 0x18041bcad: shr r9, 0x20
    r9 = t65;

    // 0x18041bcb1: shr r9, cl
    r9 = t66;

    // 0x18041bcbe: xor rcx, rax
    rcx = t67;

    // 0x18041bcc1: xor r9, rdi
    r9 = t68;

    // 0x18041bcc4: imul r9, rdx
    r9 = t69;

    // 0x18041bcc8: xor r9, r15
    r9 = t70;

    // 0x18041bcd5: xor rdi, r9
    rdi = t71;

    // 0x18041bce2: mov r12, rbx
    r12 = v4678;

    // 0x18041bcf5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3267;

    // 0x18041bcfe: or rdi, rcx
    rdi = t72;

    // 0x18041bd01: sete dl
    rdx = t73;

    // 0x18041bd0e: mov r9, r14
    r9 = v4993;

    // 0x18041bd11: mov r13, r14
    r13 = v4993;

    // 0x18041bd14: xor r9, rdi
    r9 = t74;

    // 0x18041bd17: imul r9, rdi
    r9 = t75;

    // 0x18041bd1b: mov rcx, r9
    rcx = v5238;

    // 0x18041bd1e: shr rcx, 0x3c
    rcx = t76;

    // 0x18041bd22: mov r14, r9
    r14 = v5238;

    // 0x18041bd25: shr r14, 0x20
    r14 = t77;

    // 0x18041bd29: shr r14, cl
    r14 = t78;

    // 0x18041bd36: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3924;

    // 0x18041bd3e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4158;

    // 0x18041bd45: mov r11, qword ptr [rbp - 0x38]
    r11 = v4294;

    // 0x18041bd49: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4309;

    // 0x18041bd51: xor r14, r9
    r14 = t79;

    // 0x18041bd54: imul r14, rdi
    r14 = t80;

    // 0x18041bd58: xor r14, r15
    r14 = t81;

    // 0x18041bd6d: sete cl
    rcx = t82;

    // 0x18041bd70: and ecx, edx
    rcx = t83;

    // 0x18041bd72: imul r8, rcx
    r8 = t84;

    // 0x18041bd76: mov r14, rcx
    r14 = v5332;

    // 0x18041bd80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x18041bd87: sub rax, r8
    rax = t85;

    // 0x18041bd8a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2831;

    // 0x18041bd94: add rsi, r8
    rsi = t86;

    // 0x18041bd97: imul rax, r10
    rax = v5366;

    // 0x18041bd9b: add rsi, rax
    rsi = t87;

    // 0x18041bdbf: imul rax, qword ptr [rbp - 0xc8]
    rax = v5434;

    // 0x18041bdca: mov r11, rdx
    r11 = v5446;

    // 0x18041bdd7: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2953;

    // 0x18041bdde: mov rdi, r9
    rdi = v5458;

    // 0x18041bde1: xor rdi, rdx
    rdi = t88;

    // 0x18041bde4: imul rdi, rdx
    rdi = t89;

    // 0x18041bde8: mov rcx, rdi
    rcx = v5469;

    // 0x18041bdeb: shr rcx, 0x3c
    rcx = t90;

    // 0x18041bdef: mov r10, rdi
    r10 = v5469;

    // 0x18041bdf2: shr r10, 0x20
    r10 = t91;

    // 0x18041bdf6: shr r10, cl
    r10 = t92;

    // 0x18041be00: xor r10, rdi
    r10 = t93;

    // 0x18041be03: imul r10, rdx
    r10 = t94;

    // 0x18041be07: mov r11, r10
    r11 = v5524;

    // 0x18041be14: mov rdi, r9
    rdi = v5458;

    // 0x18041be17: mov rbx, r9
    rbx = v5458;

    // 0x18041be1a: xor rdi, rax
    rdi = t95;

    // 0x18041be1d: imul rdi, rax
    rdi = t96;

    // 0x18041be21: mov rcx, rdi
    rcx = v5543;

    // 0x18041be24: shr rcx, 0x3c
    rcx = t97;

    // 0x18041be28: mov rdx, rdi
    rdx = v5543;

    // 0x18041be2b: shr rdx, 0x20
    rdx = t98;

    // 0x18041be2f: shr rdx, cl
    rdx = t99;

    // 0x18041be32: xor rdx, rdi
    rdx = t100;

    // 0x18041be3f: mov r10, rbx
    r10 = v5534;

    // 0x18041be42: xor r10, r9
    r10 = t101;

    // 0x18041be45: imul r10, r9
    r10 = t102;

    // 0x18041be49: mov rcx, r10
    rcx = v5590;

    // 0x18041be4c: shr rcx, 0x3c
    rcx = t103;

    // 0x18041be50: mov rdi, r10
    rdi = v5590;

    // 0x18041be53: shr rdi, 0x20
    rdi = t104;

    // 0x18041be57: shr rdi, cl
    rdi = t105;

    // 0x18041be5a: imul rdx, rax
    rdx = t106;

    // 0x18041be5e: xor rdi, r10
    rdi = t107;

    // 0x18041be61: imul rdi, r9
    rdi = t108;

    // 0x18041be65: xor rdi, rdx
    rdi = t109;

    // 0x18041be72: mov r9, rbx
    r9 = v5534;

    // 0x18041be75: xor r9, rax
    r9 = t110;

    // 0x18041be78: imul r9, rax
    r9 = t111;

    // 0x18041be7c: mov rcx, r9
    rcx = v5652;

    // 0x18041be7f: shr rcx, 0x3c
    rcx = t112;

    // 0x18041be83: mov r10, r9
    r10 = v5652;

    // 0x18041be86: shr r10, 0x20
    r10 = t113;

    // 0x18041be8a: shr r10, cl
    r10 = t114;

    // 0x18041be97: xor rcx, rdi
    rcx = t115;

    // 0x18041be9a: xor r10, r9
    r10 = t116;

    // 0x18041be9d: imul r10, rax
    r10 = t117;

    // 0x18041bea1: xor r10, rdx
    r10 = t118;

    // 0x18041beae: xor r9, r10
    r9 = t119;

    // 0x18041bec4: xor r11, rdx
    r11 = t120;

    // 0x18041bed8: add rdi, r11
    rdi = t121;

    // 0x18041bedd: or r9, rcx
    r9 = t122;

    // 0x18041bee0: sete al
    rax = t123;

    // 0x18041beed: mov r10, rbx
    r10 = v5534;

    // 0x18041bef0: xor r10, r9
    r10 = t124;

    // 0x18041bef3: imul r10, r9
    r10 = t125;

    // 0x18041bef7: mov rcx, r10
    rcx = v5796;

    // 0x18041befa: shr rcx, 0x3c
    rcx = t126;

    // 0x18041befe: mov r11, r10
    r11 = v5796;

    // 0x18041bf01: shr r11, 0x20
    r11 = t127;

    // 0x18041bf05: shr r11, cl
    r11 = t128;

    // 0x18041bf08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3018;

    // 0x18041bf0f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4661;

    // 0x18041bf1c: xor r11, r10
    r11 = t129;

    // 0x18041bf1f: imul r11, r9
    r11 = t130;

    // 0x18041bf23: xor r11, rdx
    r11 = t131;

    // 0x18041bf35: sete bl
    rbx = t132;

    // 0x18041bf42: mov r9, r13
    r9 = v5229;

    // 0x18041bf45: xor r9, rdx
    r9 = t133;

    // 0x18041bf48: imul r9, rdx
    r9 = t134;

    // 0x18041bf4c: mov rcx, r9
    rcx = v5886;

    // 0x18041bf4f: shr rcx, 0x3c
    rcx = t135;

    // 0x18041bf53: mov r10, r9
    r10 = v5886;

    // 0x18041bf56: shr r10, 0x20
    r10 = t136;

    // 0x18041bf5a: shr r10, cl
    r10 = t137;

    // 0x18041bf5d: and ebx, eax
    rbx = t138;

    // 0x18041bf63: xor r10, r9
    r10 = t139;

    // 0x18041bf66: imul r10, rdx
    r10 = t140;

    // 0x18041bf6a: xor r10, r15
    r10 = t141;

    // 0x18041bf74: imul rdi, rbx
    rdi = t142;

    // 0x18041bf78: mov rax, r10
    rax = v5945;

    // 0x18041bf7b: sub rax, rdi
    rax = t143;

    // 0x18041bf88: add r13, rax
    r13 = t144;

    // 0x18041bf8b: imul r13, r14
    r13 = t145;

    // 0x18041bf8f: add r13, rdi
    r13 = t146;

    // 0x18041bf9c: mov r11, qword ptr [rbp - 0x90]
    r11 = v3355;

    // 0x18041bfa3: mov rax, r11
    rax = v6001;

    // 0x18041bfa6: xor rax, rsi
    rax = v5999;

    // 0x18041bfad: mov rcx, rax
    rcx = v6012;

    // 0x18041bfb4: mov rdx, rax
    rdx = v6012;

    // 0x18041bfcb: mov r10, r11
    r10 = v6001;

    // 0x18041bfce: mov r9, r11
    r9 = v6001;

    // 0x18041bfd1: xor r10, rdi
    r10 = v6048;

    // 0x18041bfd8: mov rcx, r10
    rcx = v6061;

    // 0x18041bfdf: mov rax, r10
    rax = v6061;

    // 0x18041c001: mov rdi, r11
    rdi = v6001;

    // 0x18041c004: xor rdi, rsi
    rdi = v6112;

    // 0x18041c00b: mov rcx, rdi
    rcx = v6123;

    // 0x18041c012: mov r10, rdi
    r10 = v6123;

    // 0x18041c029: mov rdx, rcx
    rdx = v6154;

    // 0x18041c051: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4272;

    // 0x18041c06b: sub rdi, r13
    rdi = t147;

    // 0x18041c075: imul rdi, rcx
    rdi = v6236;

    // 0x18041c079: mov r14, rdi
    r14 = v6257;

    // 0x18041c07c: mov rcx, rdx
    rcx = v6161;

    // 0x18041c08f: mov r10, r11
    r10 = v6001;

    // 0x18041c092: xor r10, rsi
    r10 = v6274;

    // 0x18041c099: mov rcx, r10
    rcx = v6285;

    // 0x18041c0a0: mov r11, r10
    r11 = v6285;

    // 0x18041c0b4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4561;

    // 0x18041c0b8: mov r15, qword ptr [rbp - 0x80]
    r15 = v4972;

    // 0x18041c0ee: mov rdi, rsi
    rdi = v6382;

    // 0x18041c0ff: mov rsi, r9
    rsi = v6052;

    // 0x18041c102: xor rsi, rdx
    rsi = v6402;

    // 0x18041c109: mov rcx, rsi
    rcx = v6413;

    // 0x18041c110: mov r10, rsi
    r10 = v6413;

    // 0x18041c124: sub r10, r13
    r10 = t148;

    // 0x18041c127: mov r15, r14
    r15 = v6261;

    // 0x18041c12a: sub r10, r14
    r10 = t149;

    // 0x18041c137: add r8, r10
    r8 = t150;

    // 0x18041c13a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3663;

    // 0x18041c14f: mov rdx, r9
    rdx = v6052;

    // 0x18041c152: xor rdx, rax
    rdx = v6508;

    // 0x18041c159: mov rcx, rdx
    rcx = v6519;

    // 0x18041c160: mov rsi, rdx
    rsi = v6519;

    // 0x18041c180: mov rax, rsi
    rax = v6559;

    // 0x18041c183: sub rax, r13
    rax = t151;

    // 0x18041c186: sub rax, r15
    rax = t152;

    // 0x18041c189: sub rax, r8
    rax = v6591;

    // 0x18041c196: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x18041c19a: mov r10, rdi
    r10 = v6609;

    // 0x18041c19d: xor r10, rsi
    r10 = t153;

    // 0x18041c1a0: imul r10, rsi
    r10 = t154;

    // 0x18041c1a4: mov rcx, r10
    rcx = v6620;

    // 0x18041c1a7: shr rcx, 0x3c
    rcx = t155;

    // 0x18041c1ab: mov rdx, r10
    rdx = v6620;

    // 0x18041c1ae: shr rdx, 0x20
    rdx = t156;

    // 0x18041c1b2: shr rdx, cl
    rdx = t157;

    // 0x18041c1bf: add rbx, rax
    rbx = t158;

    // 0x18041c1c2: xor rdx, r10
    rdx = t159;

    // 0x18041c1c5: imul rdx, rsi
    rdx = t160;

    // 0x18041c1d3: mov r10, rdi
    r10 = v6609;

    // 0x18041c1d6: mov r9, rdi
    r9 = v6609;

    // 0x18041c1d9: xor r10, rsi
    r10 = t161;

    // 0x18041c1dc: imul r10, rsi
    r10 = t162;

    // 0x18041c1e0: mov rcx, r10
    rcx = v6683;

    // 0x18041c1e3: shr rcx, 0x3c
    rcx = t163;

    // 0x18041c1e7: mov rax, r10
    rax = v6683;

    // 0x18041c1ea: shr rax, 0x20
    rax = t164;

    // 0x18041c1ee: shr rax, cl
    rax = t165;

    // 0x18041c1f1: xor rax, r10
    rax = t166;

    // 0x18041c1f4: imul rax, rsi
    rax = t167;

    // 0x18041c1f8: xor rdx, rax
    rdx = t168;

    // 0x18041c205: mov r10, rdi
    r10 = v6609;

    // 0x18041c208: xor r10, rsi
    r10 = t169;

    // 0x18041c20b: imul r10, rsi
    r10 = t170;

    // 0x18041c20f: mov rcx, r10
    rcx = v6741;

    // 0x18041c212: shr rcx, 0x3c
    rcx = t171;

    // 0x18041c216: mov r11, r10
    r11 = v6741;

    // 0x18041c219: shr r11, 0x20
    r11 = t172;

    // 0x18041c21d: shr r11, cl
    r11 = t173;

    // 0x18041c22a: xor rcx, rdx
    rcx = t174;

    // 0x18041c22d: xor r11, r10
    r11 = t175;

    // 0x18041c230: imul r11, rsi
    r11 = t176;

    // 0x18041c234: xor r11, rax
    r11 = t177;

    // 0x18041c241: xor r10, r11
    r10 = t178;

    // 0x18041c24b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3708;

    // 0x18041c252: lea rdx, [r15 + r8]
    rdx = v6468;

    // 0x18041c256: mov r14, r8
    r14 = v6577;

    // 0x18041c260: mov r8, r15
    r8 = v6468;

    // 0x18041c26a: add rdx, r13
    rdx = t179;

    // 0x18041c271: add rdx, rbx
    rdx = v6849;

    // 0x18041c27e: sub r15, rdx
    r15 = t180;

    // 0x18041c289: imul r15, rsi
    r15 = v6878;

    // 0x18041c294: or r10, rcx
    r10 = t181;

    // 0x18041c297: sete r10b
    r10 = t182;

    // 0x18041c29b: and r10b, dil
    r10 = t183;

    // 0x18041c2a8: mov r15, r9
    r15 = v6674;

    // 0x18041c2ab: xor r15, r11
    r15 = t184;

    // 0x18041c2ae: imul r15, r11
    r15 = t185;

    // 0x18041c2b2: mov rcx, r15
    rcx = v6941;

    // 0x18041c2b5: shr rcx, 0x3c
    rcx = t186;

    // 0x18041c2b9: mov r12, r15
    r12 = v6941;

    // 0x18041c2bc: shr r12, 0x20
    r12 = t187;

    // 0x18041c2c0: shr r12, cl
    r12 = t188;

    // 0x18041c2c3: xor r12, r15
    r12 = t189;

    // 0x18041c2c6: imul r12, r11
    r12 = t190;

    // 0x18041c2ca: xor r12, rax
    r12 = t191;

    // 0x18041c2df: sete sil
    rsi = t192;

    // 0x18041c2e3: movzx ecx, r10b
    rcx = t193;

    // 0x18041c2e7: and esi, ecx
    rsi = t194;

    // 0x18041c2f7: mov r11, r9
    r11 = v6674;

    // 0x18041c2fa: xor r11, r10
    r11 = t195;

    // 0x18041c2fd: imul r11, r10
    r11 = t196;

    // 0x18041c301: mov rcx, r11
    rcx = v7036;

    // 0x18041c304: shr rcx, 0x3c
    rcx = t197;

    // 0x18041c308: mov rdi, r11
    rdi = v7036;

    // 0x18041c30b: shr rdi, 0x20
    rdi = t198;

    // 0x18041c30f: shr rdi, cl
    rdi = t199;

    // 0x18041c312: xor rdi, r11
    rdi = t200;

    // 0x18041c315: imul rdi, r10
    rdi = t201;

    // 0x18041c319: xor rdi, rax
    rdi = t202;

    // 0x18041c323: mov rax, rdi
    rax = v7076;

    // 0x18041c326: sub rax, r13
    rax = t203;

    // 0x18041c329: sub rax, r8
    rax = t204;

    // 0x18041c32c: sub rax, r14
    rax = v7104;

    // 0x18041c32f: sub rax, rbx
    rax = v7112;

    // 0x18041c332: mov r8, rbx
    r8 = v6806;

    // 0x18041c335: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6899;

    // 0x18041c33c: sub rax, rbx
    rax = t205;

    // 0x18041c349: add r13, rax
    r13 = t206;

    // 0x18041c34c: imul r13, rsi
    r13 = t207;

    // 0x18041c350: lea rax, [rbx + r13]
    rax = t208;

    // 0x18041c358: add rdx, rax
    rdx = t209;

    // 0x18041c365: sub r12, rdx
    r12 = t210;

    // 0x18041c372: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x18041c376: mov r11, r15
    r11 = v7187;

    // 0x18041c379: xor r11, rdi
    r11 = t211;

    // 0x18041c37c: imul r11, rdi
    r11 = t212;

    // 0x18041c380: mov rcx, r11
    rcx = v7198;

    // 0x18041c383: shr rcx, 0x3c
    rcx = t213;

    // 0x18041c387: mov r10, r11
    r10 = v7198;

    // 0x18041c38a: shr r10, 0x20
    r10 = t214;

    // 0x18041c38e: shr r10, cl
    r10 = t215;

    // 0x18041c39b: mov rax, r15
    rax = v7187;

    // 0x18041c39e: xor rax, rsi
    rax = t216;

    // 0x18041c3a1: imul rax, rsi
    rax = t217;

    // 0x18041c3a5: mov rcx, rax
    rcx = v7238;

    // 0x18041c3a8: shr rcx, 0x3c
    rcx = t218;

    // 0x18041c3ac: mov rdx, rax
    rdx = v7238;

    // 0x18041c3af: shr rdx, 0x20
    rdx = t219;

    // 0x18041c3b3: shr rdx, cl
    rdx = t220;

    // 0x18041c3b6: xor r10, r11
    r10 = t221;

    // 0x18041c3b9: imul r10, rdi
    r10 = t222;

    // 0x18041c3bd: xor rdx, rax
    rdx = t223;

    // 0x18041c3c0: imul rdx, rsi
    rdx = t224;

    // 0x18041c3c4: xor r10, rdx
    r10 = t225;

    // 0x18041c3d1: xor rax, r10
    rax = t226;

    // 0x18041c3de: mov rdi, r15
    rdi = v7187;

    // 0x18041c3e1: xor rdi, rsi
    rdi = t227;

    // 0x18041c3e4: imul rdi, rsi
    rdi = t228;

    // 0x18041c3e8: mov rcx, rdi
    rcx = v7316;

    // 0x18041c3eb: shr rcx, 0x3c
    rcx = t229;

    // 0x18041c3ef: mov r11, rdi
    r11 = v7316;

    // 0x18041c3f2: shr r11, 0x20
    r11 = t230;

    // 0x18041c3f6: shr r11, cl
    r11 = t231;

    // 0x18041c3f9: xor r11, rdi
    r11 = t232;

    // 0x18041c3fc: imul r11, rsi
    r11 = t233;

    // 0x18041c400: xor r11, rdx
    r11 = t234;

    // 0x18041c40d: xor r10, r11
    r10 = t235;

    // 0x18041c41a: mov rdi, r15
    rdi = v7187;

    // 0x18041c41d: xor rdi, rsi
    rdi = t236;

    // 0x18041c420: imul rdi, rsi
    rdi = t237;

    // 0x18041c424: mov rcx, rdi
    rcx = v7383;

    // 0x18041c427: shr rcx, 0x3c
    rcx = t238;

    // 0x18041c42b: mov r11, rdi
    r11 = v7383;

    // 0x18041c42e: shr r11, 0x20
    r11 = t239;

    // 0x18041c432: shr r11, cl
    r11 = t240;

    // 0x18041c435: or r10, rax
    r10 = t241;

    // 0x18041c438: xor r11, rdi
    r11 = t242;

    // 0x18041c43b: imul r11, rsi
    r11 = t243;

    // 0x18041c43f: xor r11, rdx
    r11 = t244;

    // 0x18041c44c: xor rax, r11
    rax = t245;

    // 0x18041c44f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5180;

    // 0x18041c453: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4357;

    // 0x18041c461: imul r12, rcx
    r12 = v7177;

    // 0x18041c465: or rax, r10
    rax = t246;

    // 0x18041c472: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5396;

    // 0x18041c476: mov r10, qword ptr [rax + rcx]
    r10 = v6318;

    // 0x18041c47f: sete al
    rax = t247;

    // 0x18041c482: and eax, esi
    rax = t248;

    // 0x18041c484: mov r9, rax
    r9 = v7492;

    // 0x18041c491: mov rsi, r15
    rsi = v7187;

    // 0x18041c494: xor rsi, rax
    rsi = t249;

    // 0x18041c497: imul rsi, rax
    rsi = t250;

    // 0x18041c49b: mov rcx, rsi
    rcx = v7512;

    // 0x18041c49e: shr rcx, 0x3c
    rcx = t251;

    // 0x18041c4a2: mov rdi, rsi
    rdi = v7512;

    // 0x18041c4a5: shr rdi, 0x20
    rdi = t252;

    // 0x18041c4a9: shr rdi, cl
    rdi = t253;

    // 0x18041c4ac: xor rdi, rsi
    rdi = t254;

    // 0x18041c4af: imul rdi, rax
    rdi = t255;

    // 0x18041c4b3: xor rdi, rdx
    rdi = t256;

    // 0x18041c4bd: mov rax, rdi
    rax = v7552;

    // 0x18041c4c0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5991;

    // 0x18041c4c4: sub rax, rdx
    rax = t257;

    // 0x18041c4c7: sub rax, qword ptr [rbp - 0xa0]
    rax = t258;

    // 0x18041c4ce: sub rax, r14
    rax = v7582;

    // 0x18041c4d1: sub rax, r8
    rax = v7590;

    // 0x18041c4d4: sub rax, rbx
    rax = t259;

    // 0x18041c4d7: sub rax, r13
    rax = t260;

    // 0x18041c4da: sub rax, r12
    rax = t261;

    // 0x18041c4e7: add rcx, rax
    rcx = t262;

    // 0x18041c4ea: mov rax, rdx
    rax = v7572;

    // 0x18041c4ed: add rax, qword ptr [rbp - 0x118]
    rax = t263;

    // 0x18041c4f4: add rax, qword ptr [rbp - 0xa8]
    rax = t264;

    // 0x18041c4fb: add rax, r8
    rax = v7650;

    // 0x18041c4fe: add rax, qword ptr [rbp - 0x10]
    rax = t265;

    // 0x18041c502: add rax, r12
    rax = t266;

    // 0x18041c505: imul rcx, r9
    rcx = t267;

    // 0x18041c50d: add rax, rcx
    rax = t268;

    // 0x18041c514: mov r14, qword ptr [rbp - 0x100]
    r14 = v2966;

    // 0x18041c51b: mov ecx, r14d
    rcx = t269;

    // 0x18041c51e: and ecx, 0xffc00
    rcx = t270;

    // 0x18041c524: mov rdx, r14
    rdx = v7716;

    // 0x18041c527: shr rdx, 0xa
    rdx = t271;

    // 0x18041c535: and rax, rdx
    rax = t272;

    // 0x18041c538: and edx, 0x3ffffc00
    rdx = t273;

    // 0x18041c53e: shr ecx, 0xa
    rcx = t274;

    // 0x18041c541: or rcx, rdx
    rcx = t275;

    // 0x18041c544: or rax, rcx
    rax = t276;

    // 0x18041c547: shl rcx, 0x28
    rcx = t277;

    // 0x18041c54b: mov edx, r14d
    rdx = t278;

    // 0x18041c54e: and edx, 0x3ff
    rdx = t279;

    // 0x18041c554: shl rdx, 0x1e
    rdx = t280;

    // 0x18041c558: or rdx, rcx
    rdx = t281;

    // 0x18041c565: and rsi, rdx
    rsi = t282;

    // 0x18041c568: lea rcx, [r10 + rdx]
    rcx = t283;

    // 0x18041c56c: and rdx, r10
    rdx = t284;

    // 0x18041c56f: mov rdi, rcx
    rdi = v7818;

    // 0x18041c572: sub rcx, rdx
    rcx = t285;

    // 0x18041c57f: and rdi, r8
    rdi = t286;

    // 0x18041c582: shr r10, 0x29
    r10 = t287;

    // 0x18041c586: shr rax, 1
    rax = t288;

    // 0x18041c589: mov edx, r10d
    rdx = t289;

    // 0x18041c58c: and edx, eax
    rdx = t290;

    // 0x18041c591: adc r10d, eax
    r10 = t291;

    // 0x18041c594: and rcx, r8
    rcx = t292;

    // 0x18041c59a: sbb r10d, edx
    r10 = t293;

    // 0x18041c5a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5498;

    // 0x18041c5b4: shl r10, 0x29
    r10 = t294;

    // 0x18041c5b8: or r10, rcx
    r10 = t295;

    // 0x18041c5bb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041c5bf: or rcx, qword ptr [rbp - 0x88]
    rcx = t296;

    // 0x18041c5c6: mov r11, r15
    r11 = v7187;

    // 0x18041c5c9: mov rdx, r15
    rdx = v7187;

    // 0x18041c5cc: sub rdx, r10
    rdx = t297;

    // 0x18041c5cf: mov rax, rdx
    rax = v7952;

    // 0x18041c5d2: mov r8, rdx
    r8 = v7952;

    // 0x18041c5d5: imul rax, rcx
    rax = t298;

    // 0x18041c5d9: mov r15, rcx
    r15 = v7941;

    // 0x18041c5dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5180;

    // 0x18041c5e8: shr r11, cl
    r11 = t299;

    // 0x18041c5eb: mov rcx, r11
    rcx = v7989;

    // 0x18041c5ee: sub rcx, r10
    rcx = t300;

    // 0x18041c5f1: sub rcx, rax
    rcx = t301;

    // 0x18041c5f4: sub r8, rax
    r8 = t302;

    // 0x18041c5f7: add rax, r10
    rax = t303;

    // 0x18041c5fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6382;

    // 0x18041c5fe: or rsi, qword ptr [rbp - 0x40]
    rsi = v6244;

    // 0x18041c602: imul rcx, rsi
    rcx = v8006;

    // 0x18041c606: mov r12, rsi
    r12 = v8032;

    // 0x18041c609: add rax, rcx
    rax = t304;

    // 0x18041c60c: sub r8, rcx
    r8 = t305;

    // 0x18041c60f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7007;

    // 0x18041c613: or rcx, qword ptr [rbp - 0x18]
    rcx = t306;

    // 0x18041c61b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7457;

    // 0x18041c61f: or rsi, r9
    rsi = t307;

    // 0x18041c626: mov rdi, rcx
    rdi = v8063;

    // 0x18041c629: or rdi, rsi
    rdi = t308;

    // 0x18041c633: mov r13, qword ptr [rbp - 0x70]
    r13 = v6490;

    // 0x18041c637: mov rcx, r13
    rcx = v8121;

    // 0x18041c63a: or rcx, rdi
    rcx = v8103;

    // 0x18041c641: imul r8, rcx
    r8 = t309;

    // 0x18041c645: add r8, rax
    r8 = t310;

    // 0x18041c65c: mov rdi, rdx
    rdi = v7970;

    // 0x18041c6a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x18041c6a7: add rax, rsi
    rax = t311;

    // 0x18041c6aa: mov r8, rax
    r8 = v8227;

    // 0x18041c6ad: mov r9, r15
    r9 = v7968;

    // 0x18041c6b4: imul r8, r15
    r8 = t312;

    // 0x18041c6b8: mov rcx, r11
    rcx = v7989;

    // 0x18041c6bb: add rcx, rsi
    rcx = t313;

    // 0x18041c6be: sub rcx, r8
    rcx = t314;

    // 0x18041c6c1: imul rcx, r12
    rcx = v8264;

    // 0x18041c6c5: mov r15, rcx
    r15 = v8272;

    // 0x18041c6d0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3031;

    // 0x18041c6d7: xor r14, r11
    r14 = t315;

    // 0x18041c6da: and rbx, r14
    rbx = t316;

    // 0x18041c6dd: shr r14, cl
    r14 = t317;

    // 0x18041c6e0: sub rax, r8
    rax = t318;

    // 0x18041c6e3: sub rax, r15
    rax = t319;

    // 0x18041c6e6: add r14, rsi
    r14 = t320;

    // 0x18041c6e9: sub r14, r8
    r14 = t321;

    // 0x18041c6ec: add r8, rdx
    r8 = t322;

    // 0x18041c6ef: mov rdx, r13
    rdx = v8121;

    // 0x18041c6f2: mov rcx, r13
    rcx = v8121;

    // 0x18041c6f9: sub r14, rcx
    r14 = v8342;

    // 0x18041c6fc: sub r14, r15
    r14 = t323;

    // 0x18041c6ff: add r8, r15
    r8 = t324;

    // 0x18041c702: sub rax, rcx
    rax = v8326;

    // 0x18041c705: add r8, rcx
    r8 = v8382;

    // 0x18041c708: mov r13, qword ptr [rbp - 0x18]
    r13 = v6886;

    // 0x18041c70c: imul r14, r13
    r14 = v8374;

    // 0x18041c710: sub rax, r14
    rax = t325;

    // 0x18041c713: add r8, r14
    r8 = t326;

    // 0x18041c720: add rsi, r8
    rsi = t327;

    // 0x18041c723: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8083;

    // 0x18041c727: mov r14, qword ptr [rbp - 0x60]
    r14 = v7007;

    // 0x18041c72b: or rcx, r14
    rcx = t328;

    // 0x18041c735: imul rax, rcx
    rax = t329;

    // 0x18041c739: add rsi, rax
    rsi = t330;

    // 0x18041c743: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2953;

    // 0x18041c74a: sub r15, r10
    r15 = t331;

    // 0x18041c74d: mov rax, r15
    rax = v8485;

    // 0x18041c750: imul rax, r9
    rax = t332;

    // 0x18041c754: add r10, rax
    r10 = t333;

    // 0x18041c757: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3355;

    // 0x18041c75e: sub rcx, r10
    rcx = t334;

    // 0x18041c761: mov r9, r12
    r9 = v8043;

    // 0x18041c76b: imul rcx, r12
    rcx = v8509;

    // 0x18041c76f: add rax, rcx
    rax = t335;

    // 0x18041c772: sub r15, rax
    r15 = t336;

    // 0x18041c775: mov rax, r15
    rax = v8542;

    // 0x18041c77c: mov r12, rdx
    r12 = v8358;

    // 0x18041c789: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5180;

    // 0x18041c790: sub rdx, r10
    rdx = t337;

    // 0x18041c793: sub rdx, rcx
    rdx = t338;

    // 0x18041c796: sub rdx, rax
    rdx = v8577;

    // 0x18041c7a3: add rdi, rdx
    rdi = t339;

    // 0x18041c7a6: imul rdi, r13
    rdi = v8595;

    // 0x18041c7aa: lea rdx, [r10 + rcx]
    rdx = t340;

    // 0x18041c7ae: lea r8, [rax + rdi]
    r8 = v8603;

    // 0x18041c7b2: add rdx, r8
    rdx = t341;

    // 0x18041c7b5: sub r15, r8
    r15 = t342;

    // 0x18041c7d2: xor r13, r11
    r13 = t343;

    // 0x18041c7d5: sub r13, r10
    r13 = t344;

    // 0x18041c7d8: sub r13, rcx
    r13 = t345;

    // 0x18041c7db: sub r13, rax
    r13 = v8661;

    // 0x18041c7de: sub r13, rdi
    r13 = t346;

    // 0x18041c7e1: mov rax, r15
    rax = v8619;

    // 0x18041c7e4: mov r11, r14
    r11 = v8440;

    // 0x18041c7e7: imul rax, r14
    rax = t347;

    // 0x18041c7eb: add rdx, rax
    rdx = t348;

    // 0x18041c7ee: sub r13, rax
    r13 = t349;

    // 0x18041c7f1: sub r15, rax
    r15 = t350;

    // 0x18041c7f4: mov r8, qword ptr [rbp - 0x58]
    r8 = v7457;

    // 0x18041c7f8: imul r13, r8
    r13 = v8701;

    // 0x18041c7fc: add rdx, r13
    rdx = t351;

    // 0x18041c7ff: sub r15, r13
    r15 = t352;

    // 0x18041c802: mov r14, qword ptr [rbp - 0x38]
    r14 = v7499;

    // 0x18041c806: imul r15, r14
    r15 = t353;

    // 0x18041c80a: add r15, rdx
    r15 = t354;

    // 0x18041c827: mov rsi, rcx
    rsi = v8755;

    // 0x18041c831: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2966;

    // 0x18041c838: add rdi, rax
    rdi = t355;

    // 0x18041c83b: mov rcx, rdi
    rcx = v8787;

    // 0x18041c83e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t356;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    r10 = t357;

    // 0x18041c848: add r10, rax
    r10 = t358;

    // 0x18041c84b: mov r13, rax
    r13 = v8764;

    // 0x18041c84e: sub r10, rcx
    r10 = t359;

    // 0x18041c851: imul r10, r9
    r10 = v8815;

    // 0x18041c855: sub rdi, rcx
    rdi = t360;

    // 0x18041c858: sub rdi, r10
    rdi = t361;

    // 0x18041c85f: add rbx, r13
    rbx = t362;

    // 0x18041c869: sub rbx, rcx
    rbx = t363;

    // 0x18041c86c: sub rbx, r12
    rbx = v8866;

    // 0x18041c86f: sub rbx, r10
    rbx = t364;

    // 0x18041c872: imul rbx, qword ptr [rbp - 0x18]
    rbx = v8882;

    // 0x18041c877: sub rdi, r12
    rdi = v8835;

    // 0x18041c87a: sub rdi, rbx
    rdi = t365;

    // 0x18041c87d: mov r9, qword ptr [rbp - 0x188]
    r9 = v2979;

    // 0x18041c884: lea rax, [r9 + r13]
    rax = t366;

    // 0x18041c888: sub rax, rcx
    rax = t367;

    // 0x18041c88b: sub rax, r12
    rax = v8914;

    // 0x18041c88e: sub rax, r10
    rax = t368;

    // 0x18041c89e: add rcx, r13
    rcx = t369;

    // 0x18041c8a1: add rcx, r10
    rcx = t370;

    // 0x18041c8a4: add rcx, r12
    rcx = v8956;

    // 0x18041c8a7: mov rdx, rdi
    rdx = v8902;

    // 0x18041c8aa: imul rdx, r11
    rdx = t371;

    // 0x18041c8ae: sub rax, rdx
    rax = t372;

    // 0x18041c8b1: sub rax, rbx
    rax = t373;

    // 0x18041c8b4: add rcx, rbx
    rcx = t374;

    // 0x18041c8b7: sub rdi, rdx
    rdi = t375;

    // 0x18041c8ba: add rcx, rdx
    rcx = t376;

    // 0x18041c8bd: imul rax, r8
    rax = v8986;

    // 0x18041c8c1: sub rdi, rax
    rdi = t377;

    // 0x18041c8c4: add rcx, rax
    rcx = t378;

    // 0x18041c8c7: imul rdi, r14
    rdi = t379;

    // 0x18041c8cb: add rcx, rdi
    rcx = t380;

    // 0x18041c8ce: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6358;

    // 0x18041c8dc: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041c8e2: mov rdi, r9
    rdi = v8910;

    // 0x18041c8e5: mov r8, qword ptr [rbp - 0x90]
    r8 = v3355;

    // 0x18041c8ec: sub rdi, r8
    rdi = v9063;

    // 0x18041c8ef: mov dl, byte ptr [rbp - 1]
    rdx = t381;

    // 0x18041c905: mov r9, qword ptr [rbp - 0x20]
    r9 = v7697;

    // 0x18041c909: lea rsi, [rsi + r9 + 0x5ce92]
    rsi = t382;

    // 0x18041c915: mov r14, qword ptr [rbp - 0x178]
    r14 = v2673;

    // 0x18041c91f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8147;

    // 0x18041c92a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8464;

    // 0x18041c940: setne cl
    rcx = t383;

    // 0x18041c943: or cl, dl
    rcx = t383;

    // 0x18041c945: and cl, al
    rcx = t384;

    // 0x18041c94b: mov rax, r15
    rax = v9185;

    // 0x18041c94e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8125;

    // 0x18041c952: or rax, rdx
    rax = v9189;

    // 0x18041c955: imul rax, rdi
    rax = t385;

    // 0x18041c959: add rax, r8
    rax = v9198;

    // 0x18041c963: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2818;

    // 0x18041c96a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2992;

    // 0x18041c96e: sub r8, rdi
    r8 = t386;

    // 0x18041c971: mov rax, qword ptr [rbp - 0x10]
    rax = v7968;

    // 0x18041c975: imul rax, r8
    rax = t387;

    // 0x18041c979: sub r8, rax
    r8 = t388;

    // 0x18041c97c: add rax, rdi
    rax = t389;

    // 0x18041c97f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4106;

    // 0x18041c986: sub rcx, rax
    rcx = t390;

    // 0x18041c989: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8043;

    // 0x18041c990: imul rcx, rbx
    rcx = v9257;

    // 0x18041c994: add rax, rcx
    rax = t391;

    // 0x18041c997: sub r8, rcx
    r8 = t392;

    // 0x18041c99a: imul r8, rdx
    r8 = t393;

    // 0x18041c9a8: mov r9, rdi
    r9 = v9221;

    // 0x18041c9ab: xor r9, rsi
    r9 = t394;

    // 0x18041c9ae: imul r9, rsi
    r9 = t395;

    // 0x18041c9b2: mov rcx, r9
    rcx = v9302;

    // 0x18041c9b5: shr rcx, 0x3c
    rcx = t396;

    // 0x18041c9b9: mov rdx, r9
    rdx = v9302;

    // 0x18041c9bc: shr rdx, 0x20
    rdx = t397;

    // 0x18041c9c0: shr rdx, cl
    rdx = t398;

    // 0x18041c9c3: add r8, rax
    r8 = t399;

    // 0x18041c9cd: xor rdx, r9
    rdx = t400;

    // 0x18041c9d0: imul rdx, rsi
    rdx = t401;

    // 0x18041c9de: mov rsi, rdi
    rsi = v9221;

    // 0x18041c9e1: xor rsi, rax
    rsi = t402;

    // 0x18041c9e4: imul rsi, rax
    rsi = t403;

    // 0x18041c9e8: mov rcx, rsi
    rcx = v9372;

    // 0x18041c9eb: shr rcx, 0x3c
    rcx = t404;

    // 0x18041c9ef: mov r12, rsi
    r12 = v9372;

    // 0x18041c9f2: shr r12, 0x20
    r12 = t405;

    // 0x18041c9f6: shr r12, cl
    r12 = t406;

    // 0x18041c9f9: xor r12, rsi
    r12 = t407;

    // 0x18041c9fc: imul r12, rax
    r12 = t408;

    // 0x18041ca00: xor r12, rdx
    r12 = t409;

    // 0x18041ca0d: xor rax, r12
    rax = t410;

    // 0x18041ca1a: add rsi, rax
    rsi = t411;

    // 0x18041ca1d: mov r9, rsi
    r9 = v9430;

    // 0x18041ca2a: and r9, rax
    r9 = t412;

    // 0x18041ca2d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2831;

    // 0x18041ca34: lea r10, [rsi + r8]
    r10 = t413;

    // 0x18041ca38: and r10, rax
    r10 = t414;

    // 0x18041ca3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041ca3f: imul rcx, r8
    rcx = t415;

    // 0x18041ca4d: imul rax, rcx
    rax = t416;

    // 0x18041ca5b: imul rcx, r11
    rcx = t417;

    // 0x18041ca5f: add rcx, r8
    rcx = t418;

    // 0x18041ca62: mov rdi, rax
    rdi = v9468;

    // 0x18041ca65: sub rdi, r8
    rdi = t419;

    // 0x18041ca68: mov rdx, r8
    rdx = v9449;

    // 0x18041ca6f: shr rsi, 0x29
    rsi = t420;

    // 0x18041ca76: adc esi, edx
    rsi = t421;

    // 0x18041ca78: shl rsi, 0x29
    rsi = t422;

    // 0x18041ca7c: or rsi, r10
    rsi = t423;

    // 0x18041ca83: imul rdx, rsi
    rdx = t424;

    // 0x18041ca87: add rdx, rdi
    rdx = t425;

    // 0x18041ca8a: mov r9, qword ptr [rbp - 0x88]
    r9 = v5332;

    // 0x18041ca91: imul rdx, r9
    rdx = t426;

    // 0x18041ca95: add rcx, rdx
    rcx = t427;

    // 0x18041ca98: sub rax, rdx
    rax = t428;

    // 0x18041ca9f: mov rdx, rbx
    rdx = v9265;

    // 0x18041caa2: mov r11, rbx
    r11 = v9265;

    // 0x18041caa5: imul rdx, rax
    rdx = v9571;

    // 0x18041caa9: add rcx, rdx
    rcx = t429;

    // 0x18041caac: add r8, rax
    r8 = t430;

    // 0x18041caaf: sub r8, rdx
    r8 = t431;

    // 0x18041cab2: sub rax, rdx
    rax = t432;

    // 0x18041cab5: mov r10, qword ptr [rbp - 0x70]
    r10 = v6490;

    // 0x18041cabd: add rcx, r8
    rcx = v9591;

    // 0x18041cac0: sub rax, r8
    rax = v9615;

    // 0x18041cac3: imul rax, qword ptr [rbp - 0xb0]
    rax = t433;

    // 0x18041cacb: add rax, rcx
    rax = t434;

    // 0x18041cace: mov rbx, r14
    rbx = v9108;

    // 0x18041cad8: mov rax, qword ptr [rbp - 0x40]
    rax = v6244;

    // 0x18041cadc: mov r14, qword ptr [rbp - 0x10]
    r14 = v7968;

    // 0x18041cae0: or rax, r14
    rax = t435;

    // 0x18041cae3: or rax, qword ptr [rbp - 0x50]
    rax = t436;

    // 0x18041cae7: mov r8, qword ptr [rbp - 0x48]
    r8 = v8083;

    // 0x18041caeb: or r8, r10
    r8 = v9688;

    // 0x18041caee: or r8, rax
    r8 = t437;

    // 0x18041caf1: or r8, qword ptr [rbp - 0x80]
    r8 = v9697;

    // 0x18041caf5: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3005;

    // 0x18041cafc: mov rax, qword ptr [rbp - 0xf0]
    rax = v3031;

    // 0x18041cb03: sub rax, rsi
    rax = t438;

    // 0x18041cb06: imul r8, rax
    r8 = t439;

    // 0x18041cb14: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041cb23: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3018;

    // 0x18041cb2a: mov rax, rdi
    rax = v9755;

    // 0x18041cb2d: shr rax, cl
    rax = v9757;

    // 0x18041cb30: mov rcx, rsi
    rcx = v9711;

    // 0x18041cb33: add r8, rsi
    r8 = t440;

    // 0x18041cb36: sub rcx, rax
    rcx = t441;

    // 0x18041cb39: or r15, r10
    r15 = v9623;

    // 0x18041cb40: sub rdx, rax
    rdx = t442;

    // 0x18041cb43: sub rdx, r15
    rdx = v9795;

    // 0x18041cb50: add rsi, rdx
    rsi = t443;

    // 0x18041cb53: sub rcx, r15
    rcx = v9776;

    // 0x18041cb56: lea rdx, [r15 + rax]
    rdx = v9759;

    // 0x18041cb5a: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9813;

    // 0x18041cb5f: add rdx, rsi
    rdx = t444;

    // 0x18041cb62: sub rcx, rsi
    rcx = t445;

    // 0x18041cb65: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t446;

    // 0x18041cb6d: add rcx, rdx
    rcx = t447;

    // 0x18041cb77: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2953;

    // 0x18041cb7e: mov rsi, rdi
    rsi = v9755;

    // 0x18041cb81: sub rsi, rdx
    rsi = t448;

    // 0x18041cb84: mov rdi, r14
    rdi = v9672;

    // 0x18041cb87: mov rcx, r14
    rcx = v9672;

    // 0x18041cb8a: imul rcx, rsi
    rcx = t449;

    // 0x18041cb8e: add rdx, rcx
    rdx = t450;

    // 0x18041cb91: sub rsi, rcx
    rsi = t451;

    // 0x18041cb94: sub rax, rdx
    rax = t452;

    // 0x18041cb97: mov r14, r11
    r14 = v9585;

    // 0x18041cb9a: imul rax, r11
    rax = v9910;

    // 0x18041cb9e: add rdx, rax
    rdx = t453;

    // 0x18041cba1: sub rsi, rax
    rsi = t454;

    // 0x18041cba4: mov r10, qword ptr [rbp - 0x30]
    r10 = v8125;

    // 0x18041cba8: imul rsi, r10
    rsi = t455;

    // 0x18041cbac: add rsi, rdx
    rsi = t456;

    // 0x18041cbbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4892;

    // 0x18041cbc4: mov r11, qword ptr [rbp - 0x90]
    r11 = v3355;

    // 0x18041cbcb: lea rax, [rdx + r11]
    rax = v9976;

    // 0x18041cbcf: add rdx, qword ptr [rbp - 0x180]
    rdx = t457;

    // 0x18041cbd6: mov rcx, rdi
    rcx = v9886;

    // 0x18041cbd9: mov r15, rdi
    r15 = v9886;

    // 0x18041cbdc: imul rcx, rax
    rcx = t458;

    // 0x18041cbe0: sub rdx, rcx
    rdx = t459;

    // 0x18041cbe3: imul rdx, r14
    rdx = v9998;

    // 0x18041cbe7: sub rax, rcx
    rax = t460;

    // 0x18041cbea: sub rax, rdx
    rax = t461;

    // 0x18041cbed: imul rax, r10
    rax = t462;

    // 0x18041cbf1: add rcx, qword ptr [rbp - 0x108]
    rcx = t463;

    // 0x18041cbf8: add rcx, rdx
    rcx = t464;

    // 0x18041cbfb: add rcx, rax
    rcx = t465;

    // 0x18041cc0f: xor rax, r12
    rax = t466;

    // 0x18041cc1c: mov r8, qword ptr [rbp - 0x110]
    r8 = v3046;

    // 0x18041cc23: mov rcx, r8
    rcx = v10076;

    // 0x18041cc26: imul rcx, rdx
    rcx = t467;

    // 0x18041cc2a: imul rax, rdx
    rax = t468;

    // 0x18041cc2e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8813;

    // 0x18041cc35: add rcx, r10
    rcx = t469;

    // 0x18041cc38: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5916;

    // 0x18041cc3c: imul rdi, rcx
    rdi = t470;

    // 0x18041cc40: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8755;

    // 0x18041cc47: add rdx, rdi
    rdx = t471;

    // 0x18041cc4a: sub rax, rdx
    rax = t472;

    // 0x18041cc4d: mov rsi, rdx
    rsi = v10106;

    // 0x18041cc5a: add rdx, rax
    rdx = t473;

    // 0x18041cc5d: sub r8, rsi
    r8 = t474;

    // 0x18041cc60: imul rdx, r9
    rdx = t475;

    // 0x18041cc64: sub r8, rdx
    r8 = t476;

    // 0x18041cc71: add r8, rax
    r8 = t477;

    // 0x18041cc77: add rsi, r10
    rsi = v10088;

    // 0x18041cc7a: sub rsi, rdi
    rsi = t478;

    // 0x18041cc7d: lea rax, [rdi + rdx]
    rax = t479;

    // 0x18041cc81: sub rsi, rdx
    rsi = t480;

    // 0x18041cc8e: imul rdi, r15
    rdi = t481;

    // 0x18041cc9c: add r10, rdi
    r10 = t482;

    // 0x18041cc9f: mov rdx, r14
    rdx = v9918;

    // 0x18041cca2: imul r10, r14
    r10 = v10200;

    // 0x18041cca6: imul rdx, r8
    rdx = v10156;

    // 0x18041ccaa: sub rcx, rax
    rcx = t483;

    // 0x18041ccad: sub rcx, rdx
    rcx = t484;

    // 0x18041ccb0: mov r12, qword ptr [rbp - 0x70]
    r12 = v6490;

    // 0x18041ccb8: sub rsi, rdx
    rsi = t485;

    // 0x18041ccbb: add rdx, rcx
    rdx = v10214;

    // 0x18041ccbe: sub rsi, rcx
    rsi = v10240;

    // 0x18041ccc1: add r13, rax
    r13 = t486;

    // 0x18041ccc4: sub r8, rdx
    r8 = t487;

    // 0x18041ccc7: add r13, rdx
    r13 = t488;

    // 0x18041ccca: mov rax, qword ptr [rbp - 0x50]
    rax = v8063;

    // 0x18041ccce: imul rax, r8
    rax = t489;

    // 0x18041ccd2: sub rsi, rax
    rsi = t490;

    // 0x18041ccd5: sub r8, rax
    r8 = t491;

    // 0x18041ccd8: add r13, rax
    r13 = t492;

    // 0x18041ccdb: mov r11, qword ptr [rbp - 0x58]
    r11 = v7457;

    // 0x18041ccdf: imul rsi, r11
    rsi = v10294;

    // 0x18041cce3: sub r8, rsi
    r8 = t493;

    // 0x18041cce6: add r13, rsi
    r13 = t494;

    // 0x18041cce9: mov r14, qword ptr [rbp - 0x38]
    r14 = v7499;

    // 0x18041cced: imul r8, r14
    r8 = t495;

    // 0x18041ccf1: add r13, r8
    r13 = t496;

    // 0x18041cd05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2792;

    // 0x18041cd0f: add rax, qword ptr [rbp - 0x168]
    rax = t497;

    // 0x18041cd16: mov r8, qword ptr [rbp - 0x60]
    r8 = v7007;

    // 0x18041cd1a: imul rax, r8
    rax = t498;

    // 0x18041cd28: sub rcx, rax
    rcx = t499;

    // 0x18041cd35: add rdx, rax
    rdx = t500;

    // 0x18041cd38: imul rcx, r14
    rcx = t501;

    // 0x18041cd3c: add rdx, rcx
    rdx = t502;

    // 0x18041cd46: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5741;

    // 0x18041cd4d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5945;

    // 0x18041cd54: sub rdx, rcx
    rdx = t503;

    // 0x18041cd61: add rax, rdx
    rax = t504;

    // 0x18041cd64: imul rax, r9
    rax = t505;

    // 0x18041cd68: add rax, rcx
    rax = t506;

    // 0x18041cd6b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6559;

    // 0x18041cd72: sub rdx, rax
    rdx = t507;

    // 0x18041cd7f: add rcx, rdx
    rcx = t508;

    // 0x18041cd86: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7552;

    // 0x18041cd8d: sub rdx, rax
    rdx = t509;

    // 0x18041cd90: sub rdx, rcx
    rdx = v10494;

    // 0x18041cd93: mov r9, rdx
    r9 = v10502;

    // 0x18041cda0: add rdx, r9
    rdx = t510;

    // 0x18041cda3: add rax, rsi
    rax = t511;

    // 0x18041cda6: add rax, rcx
    rax = v10522;

    // 0x18041cdb3: add rcx, rax
    rcx = t512;

    // 0x18041cdb6: imul rdx, r14
    rdx = t513;

    // 0x18041cdba: add rcx, rdx
    rcx = t514;

    // 0x18041cdce: sub rdi, r10
    rdi = t515;

    // 0x18041cdd1: lea rax, [rdi + rdx]
    rax = t516;

    // 0x18041cdd9: sub rdi, rax
    rdi = v10573;

    // 0x18041cde6: add rcx, rdi
    rcx = t517;

    // 0x18041cde9: imul rcx, qword ptr [rbp - 0x18]
    rcx = v10597;

    // 0x18041cdee: sub rdi, rcx
    rdi = t518;

    // 0x18041cdfb: add rsi, rdi
    rsi = t519;

    // 0x18041cdfe: imul rsi, r8
    rsi = t520;

    // 0x18041ce02: sub rdi, rsi
    rdi = t521;

    // 0x18041ce05: mov r9, rsi
    r9 = v10627;

    // 0x18041ce12: add rsi, rdi
    rsi = t522;

    // 0x18041ce15: imul rsi, r11
    rsi = v10643;

    // 0x18041ce19: mov r8, qword ptr [rbp - 0x10]
    r8 = v7968;

    // 0x18041ce1d: imul r8, rdx
    r8 = t523;

    // 0x18041ce21: sub rdi, rsi
    rdi = t524;

    // 0x18041ce24: add rdi, rdx
    rdi = t525;

    // 0x18041ce27: imul rdi, r14
    rdi = t526;

    // 0x18041ce2b: add r8, qword ptr [rbp - 0x120]
    r8 = t527;

    // 0x18041ce32: add r8, r10
    r8 = t528;

    // 0x18041ce35: add r8, rax
    r8 = v10689;

    // 0x18041ce38: add r8, rcx
    r8 = t529;

    // 0x18041ce3b: add r8, r9
    r8 = t530;

    // 0x18041ce3e: add r8, rsi
    r8 = t531;

    // 0x18041ce41: add r8, rdi
    r8 = t532;

    // 0x18041ce4e: add rax, r8
    rax = t533;

    // 0x18041ce51: add rax, qword ptr [rbp - 0x20]
    rax = t534;

    // 0x18041ce55: mov r12, rbx
    r12 = v9657;

    // 0x18041ce5f: pop rbp
    rbp = v2057;

    // 0x1803a40a4: mov rsp, r12
    rsp = v10755;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9121;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9134;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8745;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9042;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9202;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9331;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9855;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9946;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9768;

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
    rax = v10046;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10346;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v10797;

    // 0x18019f210: mov r8, rcx
    r8 = v10797;

    // 0x18019f213: imul r8, rax
    r8 = t535;

    // 0x18019f217: mov r14, r8
    r14 = v10935;

    // 0x18019f21a: shr r14, 0x20
    r14 = t536;

    // 0x18019f21e: mov rcx, r8
    rcx = v10935;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t537;

    // 0x18019f225: shr r14, cl
    r14 = t538;

    // 0x18019f228: mov rsi, rdx
    rsi = v10799;

    // 0x18019f22b: xor r14, r8
    r14 = t539;

    // 0x18019f22e: imul r14, rax
    r14 = t540;

    // 0x18019f232: xor r14, rdi
    r14 = t541;

    // 0x18019f23f: imul rax, r14
    rax = t542;

    // 0x18019f24a: neg rax
    rax = t543;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t544;

    // 0x18019f266: neg rax
    rax = t545;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t546;

    // 0x18019f282: neg rax
    rax = t547;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t548;

    // 0x18019f2a1: xor r8, rdi
    r8 = t549;

    // 0x18019f2a4: xor r8, rax
    r8 = t550;

    // 0x18019f2b1: imul rax, r14
    rax = t551;

    // 0x18019f2bc: sub r9, rax
    r9 = t552;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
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
    *(uint8_t*)0x7fff001fee7f = t560;
    *(uint8_t*)0x7fff001fee7e = t561;
    *(uint8_t*)0x7fff001fee7d = t562;
    *(uint8_t*)0x7fff001fee7c = t563;
    *(uint8_t*)0x7fff001fee7b = t564;
    *(uint8_t*)0x7fff001fee7a = t565;
    *(uint8_t*)0x7fff001fee79 = t566;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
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
    *(uint8_t*)0x7fff001feebf = t574;
    *(uint8_t*)0x7fff001feebe = t575;
    *(uint8_t*)0x7fff001feebd = t576;
    *(uint8_t*)0x7fff001feebc = t577;
    *(uint8_t*)0x7fff001feebb = t578;
    *(uint8_t*)0x7fff001feeba = t579;
    *(uint8_t*)0x7fff001feeb9 = t580;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t581;
    *(uint8_t*)0x7fff001feec6 = t582;
    *(uint8_t*)0x7fff001feec5 = t583;
    *(uint8_t*)0x7fff001feec4 = t584;
    *(uint8_t*)0x7fff001feec3 = t585;
    *(uint8_t*)0x7fff001feec2 = t586;
    *(uint8_t*)0x7fff001feec1 = t587;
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
    *(uint8_t*)0x7fff001feee7 = t588;
    *(uint8_t*)0x7fff001feee6 = t589;
    *(uint8_t*)0x7fff001feee5 = t590;
    *(uint8_t*)0x7fff001feee4 = t591;
    *(uint8_t*)0x7fff001feee3 = t592;
    *(uint8_t*)0x7fff001feee2 = t593;
    *(uint8_t*)0x7fff001feee1 = t594;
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
    *(uint8_t*)0x7fff001feeff = t595;
    *(uint8_t*)0x7fff001feefe = t596;
    *(uint8_t*)0x7fff001feefd = t597;
    *(uint8_t*)0x7fff001feefc = t598;
    *(uint8_t*)0x7fff001feefb = t599;
    *(uint8_t*)0x7fff001feefa = t600;
    *(uint8_t*)0x7fff001feef9 = t601;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t602;
    *(uint8_t*)0x7fff001fef0e = t603;
    *(uint8_t*)0x7fff001fef0d = t604;
    *(uint8_t*)0x7fff001fef0c = t605;
    *(uint8_t*)0x7fff001fef0b = t606;
    *(uint8_t*)0x7fff001fef0a = t607;
    *(uint8_t*)0x7fff001fef09 = t608;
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
    *(uint8_t*)0x7fff001fef37 = t609;
    *(uint8_t*)0x7fff001fef36 = t610;
    *(uint8_t*)0x7fff001fef35 = t611;
    *(uint8_t*)0x7fff001fef34 = t612;
    *(uint8_t*)0x7fff001fef33 = t613;
    *(uint8_t*)0x7fff001fef32 = t614;
    *(uint8_t*)0x7fff001fef31 = t615;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t616;
    *(uint8_t*)0x7fff001fef66 = t617;
    *(uint8_t*)0x7fff001fef65 = t618;
    *(uint8_t*)0x7fff001fef64 = t619;
    *(uint8_t*)0x7fff001fef63 = t620;
    *(uint8_t*)0x7fff001fef62 = t621;
    *(uint8_t*)0x7fff001fef61 = t622;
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
    *(uint8_t*)0x7fff001fef7f = t623;
    *(uint8_t*)0x7fff001fef7e = t624;
    *(uint8_t*)0x7fff001fef7d = t625;
    *(uint8_t*)0x7fff001fef7c = t626;
    *(uint8_t*)0x7fff001fef7b = t627;
    *(uint8_t*)0x7fff001fef7a = t628;
    *(uint8_t*)0x7fff001fef79 = t629;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t630;
    *(uint8_t*)0x7fff001fefbe = t631;
    *(uint8_t*)0x7fff001fefbd = t632;
    *(uint8_t*)0x7fff001fefbc = t633;
    *(uint8_t*)0x7fff001fefbb = t634;
    *(uint8_t*)0x7fff001fefba = t635;
    *(uint8_t*)0x7fff001fefb9 = t636;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e4dc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815e6916: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815e6927: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18041b4fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t630;
    *(uint8_t*)0x7fff001fee36 = t631;
    *(uint8_t*)0x7fff001fee35 = t632;
    *(uint8_t*)0x7fff001fee34 = t633;
    *(uint8_t*)0x7fff001fee33 = t634;
    *(uint8_t*)0x7fff001fee32 = t635;
    *(uint8_t*)0x7fff001fee31 = t636;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18041b50b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x47;
    *(uint8_t*)0x7fff001fed1e = 0xd3;
    *(uint8_t*)0x7fff001fed1d = 0xb4;
    *(uint8_t*)0x7fff001fed1c = 0x8e;
    *(uint8_t*)0x7fff001fed1b = 0xb0;
    *(uint8_t*)0x7fff001fed1a = 0x3d;
    *(uint8_t*)0x7fff001fed19 = 0x4d;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x18041b517: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t637;
    *(uint8_t*)0x7fff001fedee = t638;
    *(uint8_t*)0x7fff001feded = t639;
    *(uint8_t*)0x7fff001fedec = t640;
    *(uint8_t*)0x7fff001fedeb = t641;
    *(uint8_t*)0x7fff001fedea = t642;
    *(uint8_t*)0x7fff001fede9 = t643;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18041b520: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t644;
    *(uint8_t*)0x7fff001fed66 = t645;
    *(uint8_t*)0x7fff001fed65 = t646;
    *(uint8_t*)0x7fff001fed64 = t647;
    *(uint8_t*)0x7fff001fed63 = t648;
    *(uint8_t*)0x7fff001fed62 = t649;
    *(uint8_t*)0x7fff001fed61 = t650;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x18041b54e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa9176214872885e9;

    // 0x18041b551: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18041b562: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa9176214872885ea;

    // 0x18041b579: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x18041b592: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2920;

    // 0x18041b5a8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t651;
    *(uint8_t*)0x7fff001fed56 = t652;
    *(uint8_t*)0x7fff001fed55 = t653;
    *(uint8_t*)0x7fff001fed54 = t654;
    *(uint8_t*)0x7fff001fed53 = t655;
    *(uint8_t*)0x7fff001fed52 = t656;
    *(uint8_t*)0x7fff001fed51 = t657;
    *(uint64_t*)0x7fff001fed50 = v2953;

    // 0x18041b5b7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t658;
    *(uint8_t*)0x7fff001fed36 = t659;
    *(uint8_t*)0x7fff001fed35 = t660;
    *(uint8_t*)0x7fff001fed34 = t661;
    *(uint8_t*)0x7fff001fed33 = t662;
    *(uint8_t*)0x7fff001fed32 = t663;
    *(uint8_t*)0x7fff001fed31 = t664;
    *(uint64_t*)0x7fff001fed30 = v2966;

    // 0x18041b5c6: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t665;
    *(uint8_t*)0x7fff001fecae = t666;
    *(uint8_t*)0x7fff001fecad = t667;
    *(uint8_t*)0x7fff001fecac = t668;
    *(uint8_t*)0x7fff001fecab = t669;
    *(uint8_t*)0x7fff001fecaa = t670;
    *(uint8_t*)0x7fff001feca9 = t671;
    *(uint64_t*)0x7fff001feca8 = v2979;

    // 0x18041b5d5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t672;
    *(uint8_t*)0x7fff001fedbe = t673;
    *(uint8_t*)0x7fff001fedbd = t674;
    *(uint8_t*)0x7fff001fedbc = t675;
    *(uint8_t*)0x7fff001fedbb = t676;
    *(uint8_t*)0x7fff001fedba = t677;
    *(uint8_t*)0x7fff001fedb9 = t678;
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x18041b5e1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t679;
    *(uint8_t*)0x7fff001feca6 = t680;
    *(uint8_t*)0x7fff001feca5 = t681;
    *(uint8_t*)0x7fff001feca4 = t682;
    *(uint8_t*)0x7fff001feca3 = t683;
    *(uint8_t*)0x7fff001feca2 = t684;
    *(uint8_t*)0x7fff001feca1 = t685;
    *(uint64_t*)0x7fff001feca0 = v3005;

    // 0x18041b5f0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t686;
    *(uint8_t*)0x7fff001fed3e = t687;
    *(uint8_t*)0x7fff001fed3d = t688;
    *(uint8_t*)0x7fff001fed3c = t689;
    *(uint8_t*)0x7fff001fed3b = t690;
    *(uint8_t*)0x7fff001fed3a = t691;
    *(uint8_t*)0x7fff001fed39 = t692;
    *(uint64_t*)0x7fff001fed38 = v3018;

    // 0x18041b5ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t693;
    *(uint8_t*)0x7fff001fed46 = t694;
    *(uint8_t*)0x7fff001fed45 = t695;
    *(uint8_t*)0x7fff001fed44 = t696;
    *(uint8_t*)0x7fff001fed43 = t697;
    *(uint8_t*)0x7fff001fed42 = t698;
    *(uint8_t*)0x7fff001fed41 = t699;
    *(uint64_t*)0x7fff001fed40 = v3031;

    // 0x18041b616: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t700;
    *(uint8_t*)0x7fff001fed26 = t701;
    *(uint8_t*)0x7fff001fed25 = t702;
    *(uint8_t*)0x7fff001fed24 = t703;
    *(uint8_t*)0x7fff001fed23 = t704;
    *(uint8_t*)0x7fff001fed22 = t705;
    *(uint8_t*)0x7fff001fed21 = t706;
    *(uint64_t*)0x7fff001fed20 = v3046;

    // 0x18041b627: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed0f = t665;
    *(uint8_t*)0x7fff001fed0e = t666;
    *(uint8_t*)0x7fff001fed0d = t667;
    *(uint8_t*)0x7fff001fed0c = t668;
    *(uint8_t*)0x7fff001fed0b = t669;
    *(uint8_t*)0x7fff001fed0a = t670;
    *(uint8_t*)0x7fff001fed09 = t671;
    *(uint64_t*)0x7fff001fed08 = v2979;

    // 0x18041b65f: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed0f = t672;
    *(uint8_t*)0x7fff001fed0e = t673;
    *(uint8_t*)0x7fff001fed0d = t674;
    *(uint8_t*)0x7fff001fed0c = t675;
    *(uint8_t*)0x7fff001fed0b = t676;
    *(uint8_t*)0x7fff001fed0a = t677;
    *(uint8_t*)0x7fff001fed09 = t678;
    *(uint64_t*)0x7fff001fed08 = v2992;

    // 0x18041b697: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed0f = t693;
    *(uint8_t*)0x7fff001fed0e = t694;
    *(uint8_t*)0x7fff001fed0d = t695;
    *(uint8_t*)0x7fff001fed0c = t696;
    *(uint8_t*)0x7fff001fed0b = t697;
    *(uint8_t*)0x7fff001fed0a = t698;
    *(uint8_t*)0x7fff001fed09 = t699;
    *(uint64_t*)0x7fff001fed08 = v3031;

    // 0x18041b6bf: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x18041b6e3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3267;

    // 0x18041b762: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3355;

    // 0x18041b795: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3404;

    // 0x18041b7a9: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x18041b7f5: mov qword ptr [rcx + r8], r13
    *(uint8_t*)0x7fff001fed0f = t637;
    *(uint8_t*)0x7fff001fed0e = t638;
    *(uint8_t*)0x7fff001fed0d = t639;
    *(uint8_t*)0x7fff001fed0c = t640;
    *(uint8_t*)0x7fff001fed0b = t641;
    *(uint8_t*)0x7fff001fed0a = t642;
    *(uint8_t*)0x7fff001fed09 = t643;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18041b80d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x54ccd67411a47021;

    // 0x18041b842: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x672aa284857acd29;

    // 0x18041b855: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x672aa284857acd2a;

    // 0x18041b889: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3708;

    // 0x18041b919: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3924;

    // 0x18041b961: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3663;

    // 0x18041b975: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4026;

    // 0x18041b98f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb9;
    *(uint8_t*)0x7fff001fed2e = 0x5a;
    *(uint8_t*)0x7fff001fed2d = 0x19;
    *(uint8_t*)0x7fff001fed2c = 0x1f;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0xf8;
    *(uint8_t*)0x7fff001fed29 = 0x62;
    *(uint64_t*)0x7fff001fed28 = v4055;

    // 0x18041b9b6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t707;
    *(uint8_t*)0x7fff001fecc6 = t708;
    *(uint8_t*)0x7fff001fecc5 = t709;
    *(uint8_t*)0x7fff001fecc4 = t710;
    *(uint8_t*)0x7fff001fecc3 = t711;
    *(uint8_t*)0x7fff001fecc2 = t712;
    *(uint8_t*)0x7fff001fecc1 = t713;
    *(uint64_t*)0x7fff001fecc0 = v4106;

    // 0x18041b9e4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t714;
    *(uint8_t*)0x7fff001fedae = t715;
    *(uint8_t*)0x7fff001fedad = t716;
    *(uint8_t*)0x7fff001fedac = t717;
    *(uint8_t*)0x7fff001fedab = t718;
    *(uint8_t*)0x7fff001fedaa = t719;
    *(uint8_t*)0x7fff001feda9 = t720;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x18041b9f5: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t721;
    *(uint8_t*)0x7fff001fecb6 = t722;
    *(uint8_t*)0x7fff001fecb5 = t723;
    *(uint8_t*)0x7fff001fecb4 = t724;
    *(uint8_t*)0x7fff001fecb3 = t725;
    *(uint8_t*)0x7fff001fecb2 = t726;
    *(uint8_t*)0x7fff001fecb1 = t727;
    *(uint64_t*)0x7fff001fecb0 = v4179;

    // 0x18041ba25: and r11d, eax
    *(bytes<0>*)<sym> = t728;

    // 0x18041ba4e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4294;

    // 0x18041ba55: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4309;

    // 0x18041ba6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x50d8df3ae596d040;

    // 0x18041ba78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4357;

    // 0x18041bb2a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4561;

    // 0x18041bb37: mov ecx, edx
    *(bytes<0>*)<sym> = t729;

    // 0x18041bb39: or ecx, eax
    *(bytes<0>*)<sym> = t730;

    // 0x18041bb3b: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t731;

    // 0x18041bb44: and esi, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x18041bb47: neg ecx
    *(bytes<0>*)<sym> = t733;

    // 0x18041bb49: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t734;

    // 0x18041bb4c: add edi, 0x3fffff
    *(bytes<0>*)<sym> = t735;

    // 0x18041bb55: and edi, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x18041bb61: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4648;

    // 0x18041bb6c: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t737;
    *(uint8_t*)0x7fff001fedf6 = t738;
    *(uint8_t*)0x7fff001fedf5 = t739;
    *(uint8_t*)0x7fff001fedf4 = t740;
    *(uint8_t*)0x7fff001fedf3 = t741;
    *(uint8_t*)0x7fff001fedf2 = t742;
    *(uint8_t*)0x7fff001fedf1 = t743;
    *(uint64_t*)0x7fff001fedf0 = v4661;

    // 0x18041bb82: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0xe7e2b86e;

    // 0x18041bb8a: cmp esi, eax
    *(bytes<0>*)<sym> = t744;

    // 0x18041bb92: cmp edi, esi
    *(bytes<0>*)<sym> = t745;

    // 0x18041bb98: mov esi, edx
    *(bytes<0>*)<sym> = t746;

    // 0x18041bb9a: sub esi, r8d
    *(bytes<0>*)<sym> = t747;

    // 0x18041bba7: shr ecx, 0x17
    *(bytes<0>*)<sym> = t748;

    // 0x18041bbac: mov r14d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x18041bbaf: add r14d, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x18041bbb5: and eax, edx
    *(bytes<0>*)<sym> = t750;

    // 0x18041bbb9: cmp esi, r14d
    *(bytes<0>*)<sym> = t751;

    // 0x18041bbc9: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001fed0f = t752;
    *(uint8_t*)0x7fff001fed0e = t753;
    *(uint8_t*)0x7fff001fed0d = t754;
    *(uint8_t*)0x7fff001fed0c = t755;
    *(uint8_t*)0x7fff001fed0b = t756;
    *(uint8_t*)0x7fff001fed0a = t757;
    *(uint8_t*)0x7fff001fed09 = t758;
    *(uint64_t*)0x7fff001fed08 = v4211;

    // 0x18041bbcf: add ecx, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x18041bbd6: and esi, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x18041bbd9: or esi, edx
    *(bytes<0>*)<sym> = t761;

    // 0x18041bbdb: sub eax, esi
    *(bytes<0>*)<sym> = t762;

    // 0x18041bbf8: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0xa5;
    *(uint8_t*)0x7fff001fed4d = 0xe6;
    *(uint8_t*)0x7fff001fed4c = 0xe0;
    *(uint8_t*)0x7fff001fed4b = 0xd7;
    *(uint8_t*)0x7fff001fed4a = 0x7;
    *(uint8_t*)0x7fff001fed49 = 0x9d;
    *(uint64_t*)0x7fff001fed48 = v4892;

    // 0x18041bc09: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4272;

    // 0x18041bc29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t763;
    *(uint8_t*)0x7fff001fedb6 = t764;
    *(uint8_t*)0x7fff001fedb5 = t765;
    *(uint8_t*)0x7fff001fedb4 = t766;
    *(uint8_t*)0x7fff001fedb3 = t767;
    *(uint8_t*)0x7fff001fedb2 = t768;
    *(uint8_t*)0x7fff001fedb1 = t769;
    *(uint64_t*)0x7fff001fedb0 = v4972;

    // 0x18041bd3a: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001fed0f = t770;
    *(uint8_t*)0x7fff001fed0e = t771;
    *(uint8_t*)0x7fff001fed0d = t772;
    *(uint8_t*)0x7fff001fed0c = t773;
    *(uint8_t*)0x7fff001fed0b = t774;
    *(uint8_t*)0x7fff001fed0a = t775;
    *(uint8_t*)0x7fff001fed09 = t776;
    *(uint64_t*)0x7fff001fed08 = v4258;

    // 0x18041bd4d: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001fed0f = t777;
    *(uint8_t*)0x7fff001fed0e = t778;
    *(uint8_t*)0x7fff001fed0d = t779;
    *(uint8_t*)0x7fff001fed0c = t780;
    *(uint8_t*)0x7fff001fed0b = t781;
    *(uint8_t*)0x7fff001fed0a = t782;
    *(uint8_t*)0x7fff001fed09 = t783;
    *(uint64_t*)0x7fff001fed08 = v5282;

    // 0x18041bd65: cmp r14, rcx
    *(bytes<0>*)<sym> = t784;

    // 0x18041bd70: and ecx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x18041bd79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t786;
    *(uint8_t*)0x7fff001fedae = t787;
    *(uint8_t*)0x7fff001fedad = t788;
    *(uint8_t*)0x7fff001fedac = t789;
    *(uint8_t*)0x7fff001fedab = t790;
    *(uint8_t*)0x7fff001fedaa = t791;
    *(uint8_t*)0x7fff001feda9 = t792;
    *(uint64_t*)0x7fff001feda8 = v5332;

    // 0x18041bd9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t793;
    *(uint8_t*)0x7fff001fedfe = t794;
    *(uint8_t*)0x7fff001fedfd = t795;
    *(uint8_t*)0x7fff001fedfc = t796;
    *(uint8_t*)0x7fff001fedfb = t797;
    *(uint8_t*)0x7fff001fedfa = t798;
    *(uint8_t*)0x7fff001fedf9 = t799;
    *(uint64_t*)0x7fff001fedf8 = v5396;

    // 0x18041bdfc: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5498;

    // 0x18041bebe: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0xd8315831;

    // 0x18041bec7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t800;
    *(uint8_t*)0x7fff001fed6e = t801;
    *(uint8_t*)0x7fff001fed6d = t802;
    *(uint8_t*)0x7fff001fed6c = t803;
    *(uint8_t*)0x7fff001fed6b = t804;
    *(uint8_t*)0x7fff001fed6a = t805;
    *(uint8_t*)0x7fff001fed69 = t806;
    *(uint64_t*)0x7fff001fed68 = v5741;

    // 0x18041bf32: cmp r11, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x18041bf5d: and ebx, eax
    *(bytes<0>*)<sym> = t808;

    // 0x18041bf5f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t809;
    *(uint8_t*)0x7fff001fee0e = t810;
    *(uint8_t*)0x7fff001fee0d = t811;
    *(uint8_t*)0x7fff001fee0c = t812;
    *(uint8_t*)0x7fff001fee0b = t813;
    *(uint8_t*)0x7fff001fee0a = t814;
    *(uint8_t*)0x7fff001fee09 = t815;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x18041bf6d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t816;
    *(uint8_t*)0x7fff001fed76 = t817;
    *(uint8_t*)0x7fff001fed75 = t818;
    *(uint8_t*)0x7fff001fed74 = t819;
    *(uint8_t*)0x7fff001fed73 = t820;
    *(uint8_t*)0x7fff001fed72 = t821;
    *(uint8_t*)0x7fff001fed71 = t822;
    *(uint64_t*)0x7fff001fed70 = v5945;

    // 0x18041c02c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x48;
    *(uint8_t*)0x7fff001fecde = 0x40;
    *(uint8_t*)0x7fff001fecdd = 0x79;
    *(uint8_t*)0x7fff001fecdc = 0x71;
    *(uint8_t*)0x7fff001fecdb = 0xa7;
    *(uint8_t*)0x7fff001fecda = 0xef;
    *(uint8_t*)0x7fff001fecd9 = 0x9c;
    *(uint64_t*)0x7fff001fecd8 = v6154;

    // 0x18041c04a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x91;
    *(uint8_t*)0x7fff001fece6 = 0xa7;
    *(uint8_t*)0x7fff001fece5 = 0xf4;
    *(uint8_t*)0x7fff001fece4 = 0x4b;
    *(uint8_t*)0x7fff001fece3 = 0xfb;
    *(uint8_t*)0x7fff001fece2 = 0x58;
    *(uint8_t*)0x7fff001fece1 = 0xb0;
    *(uint64_t*)0x7fff001fece0 = v6194;

    // 0x18041c05a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xe0;
    *(uint8_t*)0x7fff001fedce = 0xcf;
    *(uint8_t*)0x7fff001fedcd = 0x1e;
    *(uint8_t*)0x7fff001fedcc = 0xd4;
    *(uint8_t*)0x7fff001fedcb = 0x57;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x70;
    *(uint64_t*)0x7fff001fedc8 = v5180;

    // 0x18041c071: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6244;

    // 0x18041c0bc: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001fed0f = t823;
    *(uint8_t*)0x7fff001fed0e = t824;
    *(uint8_t*)0x7fff001fed0d = t825;
    *(uint8_t*)0x7fff001fed0c = t826;
    *(uint8_t*)0x7fff001fed0b = t827;
    *(uint8_t*)0x7fff001fed0a = t828;
    *(uint8_t*)0x7fff001fed09 = t829;
    *(uint64_t*)0x7fff001fed08 = v6318;

    // 0x18041c0d9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x69;
    *(uint8_t*)0x7fff001fecee = 0x34;
    *(uint8_t*)0x7fff001feced = 0x57;
    *(uint8_t*)0x7fff001fecec = 0xfb;
    *(uint8_t*)0x7fff001feceb = 0x80;
    *(uint8_t*)0x7fff001fecea = 0x4;
    *(uint8_t*)0x7fff001fece9 = 0x61;
    *(uint64_t*)0x7fff001fece8 = v6358;

    // 0x18041c0f1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6382;

    // 0x18041c141: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6490;

    // 0x18041c175: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xbd;
    *(uint8_t*)0x7fff001fed7e = 0xe6;
    *(uint8_t*)0x7fff001fed7d = 0x41;
    *(uint8_t*)0x7fff001fed7c = 0x53;
    *(uint8_t*)0x7fff001fed7b = 0xab;
    *(uint8_t*)0x7fff001fed7a = 0x69;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v6559;

    // 0x18041c259: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t830;
    *(uint8_t*)0x7fff001fed8e = t831;
    *(uint8_t*)0x7fff001fed8d = t832;
    *(uint8_t*)0x7fff001fed8c = t833;
    *(uint8_t*)0x7fff001fed8b = t834;
    *(uint8_t*)0x7fff001fed8a = t835;
    *(uint8_t*)0x7fff001fed89 = t836;
    *(uint64_t*)0x7fff001fed88 = v6821;

    // 0x18041c263: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t837;
    *(uint8_t*)0x7fff001fed96 = t838;
    *(uint8_t*)0x7fff001fed95 = t839;
    *(uint8_t*)0x7fff001fed94 = t840;
    *(uint8_t*)0x7fff001fed93 = t841;
    *(uint8_t*)0x7fff001fed92 = t842;
    *(uint8_t*)0x7fff001fed91 = t843;
    *(uint64_t*)0x7fff001fed90 = v6468;

    // 0x18041c26d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t844;
    *(uint8_t*)0x7fff001fee16 = t845;
    *(uint8_t*)0x7fff001fee15 = t846;
    *(uint8_t*)0x7fff001fee14 = t847;
    *(uint8_t*)0x7fff001fee13 = t848;
    *(uint8_t*)0x7fff001fee12 = t849;
    *(uint8_t*)0x7fff001fee11 = t850;
    *(uint64_t*)0x7fff001fee10 = v5991;

    // 0x18041c285: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6886;

    // 0x18041c28d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t851;
    *(uint8_t*)0x7fff001fed9e = t852;
    *(uint8_t*)0x7fff001fed9d = t853;
    *(uint8_t*)0x7fff001fed9c = t854;
    *(uint8_t*)0x7fff001fed9b = t855;
    *(uint8_t*)0x7fff001fed9a = t856;
    *(uint8_t*)0x7fff001fed99 = t857;
    *(uint64_t*)0x7fff001fed98 = v6899;

    // 0x18041c2d7: cmp r12, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x18041c2e3: movzx ecx, r10b
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x18041c2e7: and esi, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x18041c2e9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t862;
    *(uint8_t*)0x7fff001fedd6 = t863;
    *(uint8_t*)0x7fff001fedd5 = t864;
    *(uint8_t*)0x7fff001fedd4 = t865;
    *(uint8_t*)0x7fff001fedd3 = t866;
    *(uint8_t*)0x7fff001fedd2 = t867;
    *(uint8_t*)0x7fff001fedd1 = t868;
    *(uint64_t*)0x7fff001fedd0 = v7007;

    // 0x18041c31c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t869;
    *(uint8_t*)0x7fff001fecce = t870;
    *(uint8_t*)0x7fff001feccd = t871;
    *(uint8_t*)0x7fff001feccc = t872;
    *(uint8_t*)0x7fff001feccb = t873;
    *(uint8_t*)0x7fff001fecca = t874;
    *(uint8_t*)0x7fff001fecc9 = t875;
    *(uint64_t*)0x7fff001fecc8 = v7076;

    // 0x18041c354: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t876;
    *(uint8_t*)0x7fff001fee26 = t877;
    *(uint8_t*)0x7fff001fee25 = t878;
    *(uint8_t*)0x7fff001fee24 = t879;
    *(uint8_t*)0x7fff001fee23 = t880;
    *(uint8_t*)0x7fff001fee22 = t881;
    *(uint8_t*)0x7fff001fee21 = t882;
    *(uint64_t*)0x7fff001fee20 = v7154;

    // 0x18041c45d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7457;

    // 0x18041c482: and eax, esi
    *(bytes<0>*)<sym> = t883;

    // 0x18041c4b6: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t884;
    *(uint8_t*)0x7fff001fecd6 = t885;
    *(uint8_t*)0x7fff001fecd5 = t886;
    *(uint8_t*)0x7fff001fecd4 = t887;
    *(uint8_t*)0x7fff001fecd3 = t888;
    *(uint8_t*)0x7fff001fecd2 = t889;
    *(uint8_t*)0x7fff001fecd1 = t890;
    *(uint64_t*)0x7fff001fecd0 = v7552;

    // 0x18041c509: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t891;
    *(uint8_t*)0x7fff001fedfe = t892;
    *(uint8_t*)0x7fff001fedfd = t893;
    *(uint8_t*)0x7fff001fedfc = t894;
    *(uint8_t*)0x7fff001fedfb = t895;
    *(uint8_t*)0x7fff001fedfa = t896;
    *(uint8_t*)0x7fff001fedf9 = t897;
    *(uint64_t*)0x7fff001fedf8 = v7499;

    // 0x18041c510: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t898;
    *(uint8_t*)0x7fff001fee16 = t899;
    *(uint8_t*)0x7fff001fee15 = t900;
    *(uint8_t*)0x7fff001fee14 = t901;
    *(uint8_t*)0x7fff001fee13 = t902;
    *(uint8_t*)0x7fff001fee12 = t903;
    *(uint8_t*)0x7fff001fee11 = t904;
    *(uint64_t*)0x7fff001fee10 = v7697;

    // 0x18041c51b: mov ecx, r14d
    *(bytes<0>*)<sym> = t905;

    // 0x18041c51e: and ecx, 0xffc00
    *(bytes<0>*)<sym> = t906;

    // 0x18041c538: and edx, 0x3ffffc00
    *(bytes<0>*)<sym> = t907;

    // 0x18041c53e: shr ecx, 0xa
    *(bytes<0>*)<sym> = t908;

    // 0x18041c54b: mov edx, r14d
    *(bytes<0>*)<sym> = t905;

    // 0x18041c54e: and edx, 0x3ff
    *(bytes<0>*)<sym> = t909;

    // 0x18041c589: mov edx, r10d
    *(bytes<0>*)<sym> = t910;

    // 0x18041c58c: and edx, eax
    *(bytes<0>*)<sym> = t911;

    // 0x18041c58e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t912;

    // 0x18041c591: adc r10d, eax
    *(bytes<0>*)<sym> = t913;

    // 0x18041c597: cmp rdi, rcx
    *(bytes<0>*)<sym> = t914;

    // 0x18041c59a: sbb r10d, edx
    *(bytes<0>*)<sym> = t915;

    // 0x18041c5b1: mov dword ptr [rax + rdx], esi
    *(uint8_t*)0x7fff001fed0b = 0xd8;
    *(uint8_t*)0x7fff001fed0a = 0x31;
    *(uint8_t*)0x7fff001fed09 = 0x58;
    *(uint32_t*)0x7fff001fed08 = 0xd8315831;

    // 0x18041c617: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t916;
    *(uint8_t*)0x7fff001fede6 = t917;
    *(uint8_t*)0x7fff001fede5 = t918;
    *(uint8_t*)0x7fff001fede4 = t919;
    *(uint8_t*)0x7fff001fede3 = t920;
    *(uint8_t*)0x7fff001fede2 = t921;
    *(uint8_t*)0x7fff001fede1 = t922;
    *(uint64_t*)0x7fff001fede0 = v8063;

    // 0x18041c622: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t923;
    *(uint8_t*)0x7fff001fedee = t924;
    *(uint8_t*)0x7fff001feded = t925;
    *(uint8_t*)0x7fff001fedec = t926;
    *(uint8_t*)0x7fff001fedeb = t927;
    *(uint8_t*)0x7fff001fedea = t928;
    *(uint8_t*)0x7fff001fede9 = t929;
    *(uint64_t*)0x7fff001fede8 = v8083;

    // 0x18041c62c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t930;
    *(uint8_t*)0x7fff001fed86 = t931;
    *(uint8_t*)0x7fff001fed85 = t932;
    *(uint8_t*)0x7fff001fed84 = t933;
    *(uint8_t*)0x7fff001fed83 = t934;
    *(uint8_t*)0x7fff001fed82 = t935;
    *(uint8_t*)0x7fff001fed81 = t936;
    *(uint64_t*)0x7fff001fed80 = v8103;

    // 0x18041c63d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t937;
    *(uint8_t*)0x7fff001fee06 = t938;
    *(uint8_t*)0x7fff001fee05 = t939;
    *(uint8_t*)0x7fff001fee04 = t940;
    *(uint8_t*)0x7fff001fee03 = t941;
    *(uint8_t*)0x7fff001fee02 = t942;
    *(uint8_t*)0x7fff001fee01 = t943;
    *(uint64_t*)0x7fff001fee00 = v8125;

    // 0x18041c648: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t944;
    *(uint8_t*)0x7fff001fecf6 = t945;
    *(uint8_t*)0x7fff001fecf5 = t946;
    *(uint8_t*)0x7fff001fecf4 = t947;
    *(uint8_t*)0x7fff001fecf3 = t948;
    *(uint8_t*)0x7fff001fecf2 = t949;
    *(uint8_t*)0x7fff001fecf1 = t950;
    *(uint64_t*)0x7fff001fecf0 = v8147;

    // 0x18041c6b0: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t951;
    *(uint8_t*)0x7fff001fee26 = t952;
    *(uint8_t*)0x7fff001fee25 = t953;
    *(uint8_t*)0x7fff001fee24 = t954;
    *(uint8_t*)0x7fff001fee23 = t955;
    *(uint8_t*)0x7fff001fee22 = t956;
    *(uint8_t*)0x7fff001fee21 = t957;
    *(uint64_t*)0x7fff001fee20 = v7968;

    // 0x18041c72e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t958;
    *(uint8_t*)0x7fff001fed8e = t959;
    *(uint8_t*)0x7fff001fed8d = t960;
    *(uint8_t*)0x7fff001fed8c = t961;
    *(uint8_t*)0x7fff001fed8b = t962;
    *(uint8_t*)0x7fff001fed8a = t963;
    *(uint8_t*)0x7fff001fed89 = t964;
    *(uint64_t*)0x7fff001fed88 = v8442;

    // 0x18041c73c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t965;
    *(uint8_t*)0x7fff001fecfe = t966;
    *(uint8_t*)0x7fff001fecfd = t967;
    *(uint8_t*)0x7fff001fecfc = t968;
    *(uint8_t*)0x7fff001fecfb = t969;
    *(uint8_t*)0x7fff001fecfa = t970;
    *(uint8_t*)0x7fff001fecf9 = t971;
    *(uint64_t*)0x7fff001fecf8 = v8464;

    // 0x18041c764: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8043;

    // 0x18041c82a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x37;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x86;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0x16;
    *(uint64_t*)0x7fff001fed98 = v8755;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x18041c862: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xc5;
    *(uint8_t*)0x7fff001fed96 = 0x59;
    *(uint8_t*)0x7fff001fed95 = 0xf5;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0xa8;
    *(uint8_t*)0x7fff001fed91 = 0x8c;
    *(uint64_t*)0x7fff001fed90 = v8813;

    // 0x18041c911: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t974;
    *(uint8_t*)0x7fff001fee16 = t975;
    *(uint8_t*)0x7fff001fee15 = t976;
    *(uint8_t*)0x7fff001fee14 = t977;
    *(uint8_t*)0x7fff001fee13 = t978;
    *(uint8_t*)0x7fff001fee12 = t979;
    *(uint8_t*)0x7fff001fee11 = t980;
    *(uint64_t*)0x7fff001fee10 = v9095;

    // 0x18041c91c: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t974;
    *(uint8_t*)0x7fff001fee46 = t975;
    *(uint8_t*)0x7fff001fee45 = t976;
    *(uint8_t*)0x7fff001fee44 = t977;
    *(uint8_t*)0x7fff001fee43 = t978;
    *(uint8_t*)0x7fff001fee42 = t979;
    *(uint8_t*)0x7fff001fee41 = t980;
    *(uint64_t*)0x7fff001fee40 = v9095;

    // 0x18041c926: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t981;
    *(uint8_t*)0x7fff001fee4e = t982;
    *(uint8_t*)0x7fff001fee4d = t983;
    *(uint8_t*)0x7fff001fee4c = t984;
    *(uint8_t*)0x7fff001fee4b = t985;
    *(uint8_t*)0x7fff001fee4a = t986;
    *(uint8_t*)0x7fff001fee49 = t987;
    *(uint64_t*)0x7fff001fee48 = v9121;

    // 0x18041c931: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t988;
    *(uint8_t*)0x7fff001fee7e = t989;
    *(uint8_t*)0x7fff001fee7d = t990;
    *(uint8_t*)0x7fff001fee7c = t991;
    *(uint8_t*)0x7fff001fee7b = t992;
    *(uint8_t*)0x7fff001fee7a = t993;
    *(uint8_t*)0x7fff001fee79 = t994;
    *(uint64_t*)0x7fff001fee78 = v9134;

    // 0x18041c935: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t995;
    *(uint8_t*)0x7fff001feebe = t996;
    *(uint8_t*)0x7fff001feebd = t997;
    *(uint8_t*)0x7fff001feebc = t998;
    *(uint8_t*)0x7fff001feebb = t999;
    *(uint8_t*)0x7fff001feeba = t1000;
    *(uint8_t*)0x7fff001feeb9 = t1001;
    *(uint64_t*)0x7fff001feeb8 = v8745;

    // 0x18041c939: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1002;
    *(uint8_t*)0x7fff001feec6 = t1003;
    *(uint8_t*)0x7fff001feec5 = t1004;
    *(uint8_t*)0x7fff001feec4 = t1005;
    *(uint8_t*)0x7fff001feec3 = t1006;
    *(uint8_t*)0x7fff001feec2 = t1007;
    *(uint8_t*)0x7fff001feec1 = t1008;
    *(uint64_t*)0x7fff001feec0 = v9042;

    // 0x18041c95c: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1009;
    *(uint8_t*)0x7fff001feee6 = t1010;
    *(uint8_t*)0x7fff001feee5 = t1011;
    *(uint8_t*)0x7fff001feee4 = t1012;
    *(uint8_t*)0x7fff001feee3 = t1013;
    *(uint8_t*)0x7fff001feee2 = t1014;
    *(uint8_t*)0x7fff001feee1 = t1015;
    *(uint64_t*)0x7fff001feee0 = v9202;

    // 0x18041c9c6: mov qword ptr [r14 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t1016;
    *(uint8_t*)0x7fff001feefe = t1017;
    *(uint8_t*)0x7fff001feefd = t1018;
    *(uint8_t*)0x7fff001feefc = t1019;
    *(uint8_t*)0x7fff001feefb = t1020;
    *(uint8_t*)0x7fff001feefa = t1021;
    *(uint8_t*)0x7fff001feef9 = t1022;
    *(uint64_t*)0x7fff001feef8 = v9331;

    // 0x18041ca73: cmp r10, r9
    *(bytes<0>*)<sym> = t1023;

    // 0x18041ca76: adc esi, edx
    *(bytes<0>*)<sym> = t1024;

    // 0x18041cad1: mov qword ptr [r14 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t1025;
    *(uint8_t*)0x7fff001fef06 = t1026;
    *(uint8_t*)0x7fff001fef05 = t1027;
    *(uint8_t*)0x7fff001fef04 = t1028;
    *(uint8_t*)0x7fff001fef03 = t1029;
    *(uint8_t*)0x7fff001fef02 = t1030;
    *(uint8_t*)0x7fff001fef01 = t1031;
    *(uint64_t*)0x7fff001fef00 = v9649;

    // 0x18041cb70: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1032;
    *(uint8_t*)0x7fff001fef0e = t1033;
    *(uint8_t*)0x7fff001fef0d = t1034;
    *(uint8_t*)0x7fff001fef0c = t1035;
    *(uint8_t*)0x7fff001fef0b = t1036;
    *(uint8_t*)0x7fff001fef0a = t1037;
    *(uint8_t*)0x7fff001fef09 = t1038;
    *(uint64_t*)0x7fff001fef08 = v9855;

    // 0x18041cbaf: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1039;
    *(uint8_t*)0x7fff001fef36 = t1040;
    *(uint8_t*)0x7fff001fef35 = t1041;
    *(uint8_t*)0x7fff001fef34 = t1042;
    *(uint8_t*)0x7fff001fef33 = t1043;
    *(uint8_t*)0x7fff001fef32 = t1044;
    *(uint8_t*)0x7fff001fef31 = t1045;
    *(uint64_t*)0x7fff001fef30 = v9946;

    // 0x18041cbb6: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1046;
    *(uint8_t*)0x7fff001fef66 = t1047;
    *(uint8_t*)0x7fff001fef65 = t1048;
    *(uint8_t*)0x7fff001fef64 = t1049;
    *(uint8_t*)0x7fff001fef63 = t1050;
    *(uint8_t*)0x7fff001fef62 = t1051;
    *(uint8_t*)0x7fff001fef61 = t1052;
    *(uint64_t*)0x7fff001fef60 = v9768;

    // 0x18041cbfe: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1053;
    *(uint8_t*)0x7fff001fefb6 = t1054;
    *(uint8_t*)0x7fff001fefb5 = t1055;
    *(uint8_t*)0x7fff001fefb4 = t1056;
    *(uint8_t*)0x7fff001fefb3 = t1057;
    *(uint8_t*)0x7fff001fefb2 = t1058;
    *(uint8_t*)0x7fff001fefb1 = t1059;
    *(uint64_t*)0x7fff001fefb0 = v10046;

    // 0x18041ccf4: mov qword ptr [rbx + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t1060;
    *(uint8_t*)0x7fff001fefbe = t1061;
    *(uint8_t*)0x7fff001fefbd = t1062;
    *(uint8_t*)0x7fff001fefbc = t1063;
    *(uint8_t*)0x7fff001fefbb = t1064;
    *(uint8_t*)0x7fff001fefba = t1065;
    *(uint8_t*)0x7fff001fefb9 = t1066;
    *(uint64_t*)0x7fff001fefb8 = v10346;

    // 0x18041cd3f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1067;
    *(uint8_t*)0x7fff001fefde = t1068;
    *(uint8_t*)0x7fff001fefdd = t1069;
    *(uint8_t*)0x7fff001fefdc = t1070;
    *(uint8_t*)0x7fff001fefdb = t1071;
    *(uint8_t*)0x7fff001fefda = t1072;
    *(uint8_t*)0x7fff001fefd9 = t1073;
    *(uint64_t*)0x7fff001fefd8 = v10415;

    // 0x18041cdbd: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1074;
    *(uint8_t*)0x7fff001fefe6 = t1075;
    *(uint8_t*)0x7fff001fefe5 = t1076;
    *(uint8_t*)0x7fff001fefe4 = t1077;
    *(uint8_t*)0x7fff001fefe3 = t1078;
    *(uint8_t*)0x7fff001fefe2 = t1079;
    *(uint8_t*)0x7fff001fefe1 = t1080;
    *(uint64_t*)0x7fff001fefe0 = v10552;

    // 0x1803a40a7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803a40ac;

    // 0x1803a40b4: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803a40b9;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t1081;
    *(uint8_t*)0x7fff001feff6 = t1082;
    *(uint8_t*)0x7fff001feff5 = t1083;
    *(uint8_t*)0x7fff001feff4 = t1084;
    *(uint8_t*)0x7fff001feff3 = t1085;
    *(uint8_t*)0x7fff001feff2 = t1086;
    *(uint8_t*)0x7fff001feff1 = t1087;
    *(uint64_t*)0x7fff001feff0 = v10809;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t1088;
    *(uint8_t*)0x7fff001fefee = t1089;
    *(uint8_t*)0x7fff001fefed = t1090;
    *(uint8_t*)0x7fff001fefec = t1091;
    *(uint8_t*)0x7fff001fefeb = t1092;
    *(uint8_t*)0x7fff001fefea = t1093;
    *(uint8_t*)0x7fff001fefe9 = t1094;
    *(uint64_t*)0x7fff001fefe8 = v10825;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1095;
    *(uint8_t*)0x7fff001fefe6 = t1096;
    *(uint8_t*)0x7fff001fefe5 = t1097;
    *(uint8_t*)0x7fff001fefe4 = t1098;
    *(uint8_t*)0x7fff001fefe3 = t1099;
    *(uint8_t*)0x7fff001fefe2 = t1100;
    *(uint8_t*)0x7fff001fefe1 = t1101;
    *(uint64_t*)0x7fff001fefe0 = v10783;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t1102;
    *(uint8_t*)0x7fff001fefde = t1103;
    *(uint8_t*)0x7fff001fefdd = t1104;
    *(uint8_t*)0x7fff001fefdc = t1105;
    *(uint8_t*)0x7fff001fefdb = t1106;
    *(uint8_t*)0x7fff001fefda = t1107;
    *(uint8_t*)0x7fff001fefd9 = t1108;
    *(uint64_t*)0x7fff001fefd8 = v10839;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1109;
    *(uint8_t*)0x7fff001fefd6 = t1110;
    *(uint8_t*)0x7fff001fefd5 = t1111;
    *(uint8_t*)0x7fff001fefd4 = t1112;
    *(uint8_t*)0x7fff001fefd3 = t1113;
    *(uint8_t*)0x7fff001fefd2 = t1114;
    *(uint8_t*)0x7fff001fefd1 = t1115;
    *(uint64_t*)0x7fff001fefd0 = v10817;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0xcd52e281c644513f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1116;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1116;

    // 0xcd52e281c6445141: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1117;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1117;

    // 0xcd52e281c6445143: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1118;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1118;

    // 0xcd52e281c6445145: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1119;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1119;

    // 0xcd52e281c6445147: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1120;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1120;

    // 0xcd52e281c6445149: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1121;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1121;

    // 0xcd52e281c644514b: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1122;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1122;

    // 0xcd52e281c644514d: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1123;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1123;

    // 0xcd52e281c644514f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1124;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1124;

    // 0xcd52e281c6445151: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1125;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1125;

    // 0xcd52e281c6445153: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1126;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1126;

    // 0xcd52e281c6445155: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1127;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1127;

    // 0xcd52e281c6445157: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1128;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1128;

    // 0xcd52e281c6445159: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1129;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1129;

    // 0xcd52e281c644515b: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1130;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1130;

    // 0xcd52e281c644515d: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1131;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1131;

    // 0xcd52e281c644515f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1132;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1132;

    // 0xcd52e281c6445161: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1133;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1133;

    // 0xcd52e281c6445163: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1134;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1134;

    // 0xcd52e281c6445165: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1135;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1135;

    // 0xcd52e281c6445167: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1136;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1136;

    // 0xcd52e281c6445169: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1137;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1137;

    // 0xcd52e281c644516b: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1138;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1138;

    // 0xcd52e281c644516d: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1139;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1139;

    // 0xcd52e281c644516f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1140;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1140;

    // 0xcd52e281c6445171: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1141;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1141;

    // 0xcd52e281c6445173: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1142;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1142;

    // 0xcd52e281c6445175: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1143;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1143;

    // 0xcd52e281c6445177: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1144;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1144;

    // 0xcd52e281c6445179: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1145;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1145;

    // 0xcd52e281c644517b: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1146;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1146;

    // 0xcd52e281c644517d: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1147;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1147;

    // 0xcd52e281c644517f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1148;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1148;

    // 0xcd52e281c6445181: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1149;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1149;

    // 0xcd52e281c6445183: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1150;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1150;

    // 0xcd52e281c6445185: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1151;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1151;

    // 0xcd52e281c6445187: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1152;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1152;

    // 0xcd52e281c6445189: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1153;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1153;

    // 0xcd52e281c644518b: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1154;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1154;

    // 0xcd52e281c644518d: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1155;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1155;

    // 0xcd52e281c644518f: add byte ptr [rax], al
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1156;
    *(uint8_t*)0xb53fd7a8160b8dd8 = t1156;
```
