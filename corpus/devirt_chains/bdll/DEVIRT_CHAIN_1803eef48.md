# Devirtualized pseudocode — chain bdll_1803eef48

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eef48` |
| seed | `0xe4f8a44f9937da21` |
| insns_emulated | `4000` |
| expected_insns | `1539` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74da40538c6e90a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1552 |
| raw mem_writes | 6226 |
| stmts after lifting | 3292 |
| constant-only writes before fold | 1303 |
| constant-only writes after fold  | 1303 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x74da40538c6e7ece
   rcx = 0x0
   rdx = 0x0
   r12 = 0xde8b11268ba7c89a
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0x74da40538c6e90a6
```

## CSE common sub-expressions

```
    t1 = (v4124 - v4078)
    t2 = (v4134 + v4126)
    t3 = (v4146 + v4154)
    t4 = (v4177 ^ v3031)
    t5 = (v4179 - v4197)
    t6 = (v4207 + v4197)
    t7 = zext<?>(v4238)
    t8 = (v4239 - v4236)
    t9 = (v4254 + v4236)
   t10 = (v4328 - v4236)
   t11 = zext<?>(v4584)
   t12 = zext<?>(v4587)
   t13 = zext<?>(v4595)
   t14 = zext<?>(v4600)
   t15 = zext<?>(v4608)
   t16 = zext<?>(v4617)
   t17 = zext<?>(v4620)
   t18 = zext<?>(v4631)
   t19 = concat(extract<63:8>(v4582), 0x0)
   t20 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((~(v4728) & ~(v4732)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4736)
   t23 = zext<?>(v4739)
   t24 = (v4748 << 0x17)
   t25 = (v4632 | v4750)
   t26 = zext<?>(v4764)
   t27 = zext<?>(v4779)
   t28 = zext<?>(v4782)
   t29 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4793)
   t31 = concat(0x0, (((~(v4810) & ~(v4814)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4838)
   t33 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4849)
   t35 = zext<?>(v4857)
   t36 = zext<?>(v4865)
   t37 = (v4874 & v4757)
   t38 = (v4866 << 0x2e)
   t39 = (v4876 + v4892)
   t40 = (v4911 + v4883)
   t41 = (v4942 + v4892)
   t42 = (v4944 - v4927)
   t43 = (v4927 + v4055)
   t44 = (v4964 + v4960)
   t45 = (v4995 ^ v4991)
   t46 = (v4997 * v4991)
   t47 = (v5008 >> 0x3c)
   t48 = (v5017 >> 0x20)
   t49 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t50 = (v5026 ^ v5004)
   t51 = (v5042 ^ v5040)
   t52 = (v5044 * v5040)
   t53 = (v5055 >> 0x3c)
   t54 = (v5064 >> 0x20)
   t55 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t56 = (v5033 * v4991)
   t57 = (v5073 ^ v5051)
   t58 = (v5084 * v5040)
   t59 = (v5080 ^ v5091)
   t60 = (v5104 ^ v5102)
   t61 = (v5106 * v5102)
   t62 = (v5117 >> 0x3c)
   t63 = (v5126 >> 0x20)
   t64 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t65 = (v5142 ^ v5095)
   t66 = (v5135 ^ v5113)
   t67 = (v5151 * v5102)
   t68 = (v5158 ^ v5091)
   t69 = (v5169 ^ v5162)
   t70 = (v5171 | v5144)
   t71 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t72 = (v5227 ^ v5225)
   t73 = (v5231 * v5225)
   t74 = (v5242 >> 0x3c)
   t75 = (v5251 >> 0x20)
   t76 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t77 = (v5260 ^ v5238)
   t78 = (v5299 * v5225)
   t79 = (v5306 ^ v5091)
   t80 = concat(0x0, ((v5325 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5331)
   t82 = (v5201 * v5332)
   t83 = (v5358 - v5339)
   t84 = (v5376 + v5339)
   t85 = (v5384 + v5392)
   t86 = (v5460 ^ v5456)
   t87 = (v5462 * v5456)
   t88 = (v5473 >> 0x3c)
   t89 = (v5482 >> 0x20)
   t90 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t91 = (v5491 ^ v5469)
   t92 = (v5517 * v5456)
   t93 = (v5532 ^ v5530)
   t94 = (v5536 * v5530)
   t95 = (v5547 >> 0x3c)
   t96 = (v5556 >> 0x20)
   t97 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t98 = (v5565 ^ v5543)
   t99 = (v5581 ^ v5579)
  t100 = (v5583 * v5579)
  t101 = (v5594 >> 0x3c)
  t102 = (v5603 >> 0x20)
  t103 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t104 = (v5572 * v5530)
  t105 = (v5612 ^ v5590)
  t106 = (v5623 * v5579)
  t107 = (v5630 ^ v5619)
  t108 = (v5643 ^ v5641)
  t109 = (v5645 * v5641)
  t110 = (v5656 >> 0x3c)
  t111 = (v5665 >> 0x20)
  t112 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t113 = (v5681 ^ v5634)
  t114 = (v5674 ^ v5652)
  t115 = (v5690 * v5641)
  t116 = (v5697 ^ v5619)
  t117 = (v5708 ^ v5701)
  t118 = (v5528 ^ v5619)
  t119 = (v5759 + v5741)
  t120 = (v5710 | v5683)
  t121 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t122 = (v5787 ^ v5785)
  t123 = (v5789 * v5785)
  t124 = (v5800 >> 0x3c)
  t125 = (v5809 >> 0x20)
  t126 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t127 = (v5818 ^ v5796)
  t128 = (v5838 * v5785)
  t129 = (v5845 ^ v5619)
  t130 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t131 = (v5877 ^ v5875)
  t132 = (v5879 * v5875)
  t133 = (v5890 >> 0x3c)
  t134 = (v5899 >> 0x20)
  t135 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t136 = zext<?>(v5915)
  t137 = (v5908 ^ v5886)
  t138 = (v5934 * v5875)
  t139 = (v5941 ^ v5091)
  t140 = (v5761 * v5916)
  t141 = (v5967 - v5963)
  t142 = (v5977 + v5969)
  t143 = (v5979 * v5343)
  t144 = (v5987 + v5963)
  t145 = (v6234 - v5991)
  t146 = (v6453 - v5991)
  t147 = (v6460 - v6261)
  t148 = (v6478 + v6470)
  t149 = (v6581 - v5991)
  t150 = (v6583 - v6468)
  t151 = (v6611 ^ v6607)
  t152 = (v6613 * v6607)
  t153 = (v6624 >> 0x3c)
  t154 = (v6633 >> 0x20)
  t155 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t156 = (v6649 + v6599)
  t157 = (v6642 ^ v6620)
  t158 = (v6659 * v6607)
  t159 = (v6672 ^ v6670)
  t160 = (v6676 * v6670)
  t161 = (v6687 >> 0x3c)
  t162 = (v6696 >> 0x20)
  t163 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
  t164 = (v6705 ^ v6683)
  t165 = (v6712 * v6670)
  t166 = (v6666 ^ v6719)
  t167 = (v6732 ^ v6730)
  t168 = (v6734 * v6730)
  t169 = (v6745 >> 0x3c)
  t170 = (v6754 >> 0x20)
  t171 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t172 = (v6770 ^ v6723)
  t173 = (v6763 ^ v6741)
  t174 = (v6779 * v6730)
  t175 = (v6786 ^ v6719)
  t176 = (v6797 ^ v6790)
  t177 = (v6821 + v5991)
  t178 = (v6876 - v6868)
  t179 = (v6799 | v6772)
  t180 = concat(extract<63:8>(v6914), ((v6919 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6914), (((v6919 == 1) ? 0x1 : 0x0) & 0x1))
  t182 = (v6932 ^ v6930)
  t183 = (v6934 * v6930)
  t184 = (v6945 >> 0x3c)
  t185 = (v6954 >> 0x20)
  t186 = (v6956 >> (zext<64>(extract<7:0>(v6947)) & 0x3f))
  t187 = (v6963 ^ v6941)
  t188 = (v6970 * v6930)
  t189 = (v6977 ^ v6719)
  t190 = concat(0x0, ((v6996 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7003)
  t192 = zext<?>(v7006)
  t193 = (v7027 ^ v7025)
  t194 = (v7029 * v7025)
  t195 = (v7040 >> 0x3c)
  t196 = (v7049 >> 0x20)
  t197 = (v7051 >> (zext<64>(extract<7:0>(v7042)) & 0x3f))
  t198 = (v7058 ^ v7036)
  t199 = (v7065 * v7025)
  t200 = (v7072 ^ v6719)
  t201 = (v7094 - v5991)
  t202 = (v7096 - v6836)
  t203 = (v7120 - v7130)
  t204 = (v7140 + v7132)
  t205 = (v7142 * v7007)
  t206 = (v7130 + v7150)
  t207 = (v6868 + v7154)
  t208 = (v7175 - v7167)
  t209 = (v7189 ^ v7185)
  t210 = (v7191 * v7185)
  t211 = (v7202 >> 0x3c)
  t212 = (v7211 >> 0x20)
  t213 = (v7213 >> (zext<64>(extract<7:0>(v7204)) & 0x3f))
  t214 = (v7229 ^ v7227)
  t215 = (v7231 * v7227)
  t216 = (v7242 >> 0x3c)
  t217 = (v7251 >> 0x20)
  t218 = (v7253 >> (zext<64>(extract<7:0>(v7244)) & 0x3f))
  t219 = (v7220 ^ v7198)
  t220 = (v7267 * v7185)
  t221 = (v7260 ^ v7238)
  t222 = (v7278 * v7227)
  t223 = (v7274 ^ v7285)
  t224 = (v7296 ^ v7289)
  t225 = (v7307 ^ v7305)
  t226 = (v7309 * v7305)
  t227 = (v7320 >> 0x3c)
  t228 = (v7329 >> 0x20)
  t229 = (v7331 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t230 = (v7338 ^ v7316)
  t231 = (v7345 * v7305)
  t232 = (v7352 ^ v7285)
  t233 = (v7363 ^ v7356)
  t234 = (v7374 ^ v7372)
  t235 = (v7376 * v7372)
  t236 = (v7387 >> 0x3c)
  t237 = (v7396 >> 0x20)
  t238 = (v7398 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t239 = (v7365 | v7298)
  t240 = (v7405 ^ v7383)
  t241 = (v7419 * v7372)
  t242 = (v7426 ^ v7285)
  t243 = (v7437 ^ v7430)
  t244 = (v7439 | v7412)
  t245 = concat(0x0, ((v7479 == 1) ? 0x1 : 0x0))
  t246 = (v7502 ^ v7500)
  t247 = (v7504 * v7500)
  t248 = (v7515 >> 0x3c)
  t249 = (v7524 >> 0x20)
  t250 = (v7526 >> (zext<64>(extract<7:0>(v7517)) & 0x3f))
  t251 = (v7533 ^ v7511)
  t252 = (v7540 * v7500)
  t253 = (v7547 ^ v7285)
  t254 = (v7569 - v7571)
  t255 = (v7573 - v6468)
  t256 = (v7597 - v7130)
  t257 = (v7605 - v7150)
  t258 = (v7629 + v7621)
  t259 = (v7639 + v2792)
  t260 = (v7641 + v6821)
  t261 = (v7657 + v7154)
  t262 = zext<?>(v7717)
  t263 = zext<?>(v7720)
  t264 = (v7728 >> 0xa)
  t265 = (v7737 & v7730)
  t266 = zext<?>(v7746)
  t267 = zext<?>(v7754)
  t268 = (v7755 | v7747)
  t269 = (v7739 | v7762)
  t270 = (v7762 << 0x28)
  t271 = zext<?>(v7783)
  t272 = zext<?>(v7786)
  t273 = (v7787 << 0x1e)
  t274 = (v7794 | v7776)
  t275 = (v7808 & v7801)
  t276 = (v7485 + v7801)
  t277 = (v7801 & v7485)
  t278 = (v7817 - v7819)
  t279 = (v7826 & v7836)
  t280 = (v7485 >> 0x29)
  t281 = (v7769 >> 0x1)
  t282 = zext<?>(v7859)
  t283 = zext<?>(v7862)
  t284 = zext<?>(v7878)
  t285 = (v7828 & v7836)
  t286 = zext<?>(v7902)
  t287 = (v7903 << 0x29)
  t288 = (v7924 | v7887)
  t289 = (v7938 | v5332)
  t290 = (v7949 - v7931)
  t291 = (v7959 * v7940)
  t292 = (v7947 >> 0x6)
  t293 = (v7995 - v7931)
  t294 = (v7997 - v7963)
  t295 = (v7961 - v7963)
  t296 = (v7963 + v7931)
  t297 = (v8021 + v8038)
  t298 = (v8013 - v8038)
  t299 = (v8060 | v6886)
  t300 = (v8052 * v8124)
  t301 = (v8142 + v8044)
  t302 = (v8224 + v8216)
  t303 = (v8234 * v7967)
  t304 = (v8253 + v8216)
  t305 = (v8255 - v8249)
  t306 = (v8178 ^ v8294)
  t307 = (v8197 & v8296)
  t308 = (v8296 >> 0x2a)
  t309 = (v8226 - v8249)
  t310 = (v8317 - v8275)
  t311 = (v8310 + v8216)
  t312 = (v8333 - v8249)
  t313 = (v8249 + v8207)
  t314 = (v8365 - v8275)
  t315 = (v8349 + v8275)
  t316 = (v8389 - v8407)
  t317 = (v8397 + v8407)
  t318 = (v8427 + v8419)
  t319 = (v8411 * v8441)
  t320 = (v8429 + v8459)
  t321 = (v8482 - v7931)
  t322 = (v8492 * v8236)
  t323 = (v7931 + v8494)
  t324 = -(v8498)
  t325 = (v8494 + v8529)
  t326 = (v8484 - v8533)
  t327 = (v8561 - v8498)
  t328 = (v8568 - v8529)
  t329 = (v8592 + v8584)
  t330 = (v8498 + v8529)
  t331 = (v8606 + v8608)
  t332 = (v8541 - v8608)
  t333 = (v8637 ^ v8294)
  t334 = (v8645 - v8498)
  t335 = (v8652 - v8529)
  t336 = (v8668 - v8602)
  t337 = (v8684 * v8439)
  t338 = (v8610 + v8688)
  t339 = (v8676 - v8688)
  t340 = (v8618 - v8688)
  t341 = (v8784 + v8763)
  t342 = (v8794 * v7967)
  t343 = zext<?>(v8801)
  t344 = (v8802 + v8763)
  t345 = (v8804 - v8796)
  t346 = (v8786 - v8796)
  t347 = (v8826 - v8822)
  t348 = (v8303 + v8812)
  t349 = (v8846 - v8796)
  t350 = (v8873 - v8822)
  t351 = (v8893 - v8889)
  t352 = (v8909 + v8812)
  t353 = (v8911 - v8796)
  t354 = (v8921 - v8822)
  t355 = (v8796 + v8939)
  t356 = (v8947 + v8822)
  t357 = (v8971 * v8686)
  t358 = (v8929 - v8973)
  t359 = (v8977 - v8889)
  t360 = (v8963 + v8889)
  t361 = (v8901 - v8973)
  t362 = (v8993 + v8973)
  t363 = concat(extract<63:8>(v8973), 0x0)
  t364 = (0x5ce92 + (v9090 + v9092))
  t365 = concat(extract<63:8>(v9041), 0x1)
  t366 = concat(extract<63:8>(v9041), 0x0)
  t367 = (v9190 * v9066)
  t368 = (v9222 - v9220)
  t369 = (v9232 * v9224)
  t370 = (v9224 - v9234)
  t371 = (v9234 + v9220)
  t372 = (v9254 - v9246)
  t373 = (v9246 + v9266)
  t374 = (v9238 - v9266)
  t375 = (v9278 * v9188)
  t376 = (v9292 ^ v9290)
  t377 = (v9294 * v9290)
  t378 = (v9305 >> 0x3c)
  t379 = (v9314 >> 0x20)
  t380 = (v9316 >> (zext<64>(extract<7:0>(v9307)) & 0x3f))
  t381 = (v9286 + v9270)
  t382 = (v9323 ^ v9301)
  t383 = (v9349 * v9290)
  t384 = (v9362 ^ v9360)
  t385 = (v9364 * v9360)
  t386 = (v9375 >> 0x3c)
  t387 = (v9384 >> 0x20)
  t388 = (v9386 >> (zext<64>(extract<7:0>(v9377)) & 0x3f))
  t389 = (v9393 ^ v9371)
  t390 = (v9400 * v9360)
  t391 = (v9407 ^ v9356)
  t392 = (v9418 ^ v9411)
  t393 = (v9427 + v9420)
  t394 = (v9437 & v9439)
  t395 = (v9429 + v9448)
  t396 = (v9450 & v9439)
  t397 = (v9459 * v9448)
  t398 = (v9465 * v9461)
  t399 = (v9461 * v9471)
  t400 = (v9473 + v9448)
  t401 = (v9485 - v9448)
  t402 = (v9429 >> 0x29)
  t403 = zext<?>(v9519)
  t404 = (v9520 << 0x29)
  t405 = (v9528 | v9452)
  t406 = (v9542 * v9535)
  t407 = (v9544 + v9487)
  t408 = (v9548 * v9556)
  t409 = (v9477 + v9558)
  t410 = (v9467 - v9558)
  t411 = (v9562 + v9586)
  t412 = (v9578 + v9570)
  t413 = (v9598 - v9586)
  t414 = (v9570 - v9586)
  t415 = (v9636 * v8102)
  t416 = (v9644 + v9628)
  t417 = (v9669 | v9671)
  t418 = (v9673 | v8062)
  t419 = (v9712 - v9710)
  t420 = (v9703 * v9714)
  t421 = (v9756 >> 0x28)
  t422 = (v9722 + v9710)
  t423 = (v9765 - v9758)
  t424 = (v9730 - v9758)
  t425 = (v9810 + v9802)
  t426 = (v9828 + v9830)
  t427 = (v9820 - v9830)
  t428 = (v9842 * v8441)
  t429 = (v9850 + v9834)
  t430 = (v9875 - v9873)
  t431 = (v9887 * v9877)
  t432 = (v9873 + v9889)
  t433 = (v9877 - v9889)
  t434 = (v9758 - v9893)
  t435 = (v9893 + v9919)
  t436 = (v9901 - v9919)
  t437 = (v9931 * v9939)
  t438 = (v9941 + v9923)
  t439 = (v9975 + v4179)
  t440 = (v9989 * v9979)
  t441 = (v9981 - v9993)
  t442 = (v9979 - v9993)
  t443 = (v10009 - v10005)
  t444 = (v10017 * v9939)
  t445 = (v9993 + v4055)
  t446 = (v10029 + v10005)
  t447 = (v10037 + v10025)
  t448 = (v10064 ^ v9411)
  t449 = (v10077 * v10073)
  t450 = (v10066 * v10073)
  t451 = (v10079 + v10087)
  t452 = (v10097 * v10089)
  t453 = (v10103 + v10099)
  t454 = (v10083 - v10105)
  t455 = (v10123 + v10113)
  t456 = (v10075 - v10121)
  t457 = (v10125 * v9556)
  t458 = (v10133 - v10141)
  t459 = (v10145 + v10153)
  t460 = (v10165 - v10099)
  t461 = (v10099 + v10141)
  t462 = (v10173 - v10141)
  t463 = (v10191 * v9991)
  t464 = (v10197 + v10193)
  t465 = (v10089 - v10181)
  t466 = (v10217 - v10213)
  t467 = (v10183 - v10213)
  t468 = (v8939 + v10181)
  t469 = (v10155 - v10247)
  t470 = (v10263 + v10247)
  t471 = (v10287 * v10271)
  t472 = (v10255 - v10289)
  t473 = (v10271 - v10289)
  t474 = (v10279 + v10289)
  t475 = (v10368 + v7076)
  t476 = (v10376 * v10384)
  t477 = (v10390 - v10386)
  t478 = (v10400 + v10386)
  t479 = (v10435 - v10433)
  t480 = (v10445 + v10437)
  t481 = (v10447 * v9556)
  t482 = (v10455 + v10433)
  t483 = (v10467 - v10459)
  t484 = (v10477 + v10469)
  t485 = (v10491 - v10459)
  t486 = (v10511 + v10509)
  t487 = (v10459 + v10366)
  t488 = (v10537 + v10529)
  t489 = (v10193 - v10209)
  t490 = (v10572 + v10570)
  t491 = (v10594 + v10586)
  t492 = (v10586 - v10604)
  t493 = (v10616 + v10608)
  t494 = (v10618 * v10384)
  t495 = (v10608 - v10626)
  t496 = (v10640 + v10630)
  t497 = (v10654 * v10570)
  t498 = (v10660 + v10570)
  t499 = (v10656 + v2920)
  t500 = (v10680 + v10209)
  t501 = (v10696 + v10604)
  t502 = (v10704 + v10638)
  t503 = (v10736 + v10728)
  t504 = (v10738 + v9094)
  t505 = zext<?>(v10973)
  t506 = (v10971 << 0x2a)
  t507 = (v10978 | v10798)
  t508 = (v10994 * v10992)
  t509 = (v11000 >> 0x20)
  t510 = (v11009 >> 0x3c)
  t511 = (v11002 >> (zext<64>(extract<7:0>(v11011)) & 0x3f))
  t512 = (v11018 ^ v10996)
  t513 = (v11025 * v10992)
  t514 = (v11032 ^ v10985)
  t515 = zext<?>(v11043)
  t516 = zext<?>(v11046)
  t517 = zext<?>(v11054)
  t518 = zext<?>(v11063)
  t519 = concat(extract<63:8>(v11064), (extract<7:0>(v11063) ^ 0x57))
  t520 = zext<?>(v11081)
  t521 = zext<?>(v11100)
  t522 = zext<?>(v11105)
  t523 = zext<?>(v11113)
  t524 = zext<?>(v11118)
  t525 = zext<?>(v11126)
  t526 = zext<?>(v11136)
  t527 = zext<?>(v11144)
  t528 = concat(extract<63:8>(v11145), (extract<7:0>(v11144) ^ 0xf4))
  t529 = zext<?>(v11158)
  t530 = zext<?>(v11166)
  t531 = zext<?>(v11171)
  t532 = zext<?>(v11179)
  t533 = zext<?>(v11184)
  t534 = zext<?>(v11196)
  t535 = zext<?>(v11204)
  t536 = zext<?>(v11212)
  t537 = zext<?>(v11220)
  t538 = zext<?>(v11225)
  t539 = zext<?>(v11233)
  t540 = zext<?>(v11241)
  t541 = zext<?>(v11249)
  t542 = zext<?>(v11254)
  t543 = zext<?>(v11262)
  t544 = zext<?>(v11270)
  t545 = concat(extract<63:8>(v11271), ~(extract<7:0>(v11270)))
  t546 = zext<?>(v11279)
  t547 = zext<?>(v11294)
  t548 = zext<?>(v11302)
  t549 = concat(extract<63:8>(v11303), (extract<7:0>(v11302) ^ 0xd2))
  t550 = zext<?>(v11314)
  t551 = zext<?>(v11322)
  t552 = zext<?>(v11330)
  t553 = zext<?>(v11338)
  t554 = zext<?>(v11343)
  t555 = zext<?>(v11366)
  t556 = zext<?>(v11371)
  t557 = zext<?>(v11387)
  t558 = zext<?>(v11392)
  t559 = zext<?>(v11401)
  t560 = (v11416 * v11036)
  t561 = -(v11418)
  t562 = (v11434 * v11036)
  t563 = -(v11436)
  t564 = (v11414 * v11036)
  t565 = -(v11469)
  t566 = (v11481 * v11036)
  t567 = (v11487 ^ v10985)
  t568 = (v11489 ^ v11483)
  t569 = (v11412 * v11036)
  t570 = (v11507 - v11503)
  t571 = extract<63:56>(v2059)
  t572 = extract<55:48>(v2059)
  t573 = extract<47:40>(v2059)
  t574 = extract<39:32>(v2059)
  t575 = extract<31:24>(v2059)
  t576 = extract<23:16>(v2059)
  t577 = extract<15:8>(v2059)
  t578 = extract<63:56>(v2050)
  t579 = extract<55:48>(v2050)
  t580 = extract<47:40>(v2050)
  t581 = extract<39:32>(v2050)
  t582 = extract<31:24>(v2050)
  t583 = extract<23:16>(v2050)
  t584 = extract<15:8>(v2050)
  t585 = extract<63:56>(v2056)
  t586 = extract<55:48>(v2056)
  t587 = extract<47:40>(v2056)
  t588 = extract<39:32>(v2056)
  t589 = extract<31:24>(v2056)
  t590 = extract<23:16>(v2056)
  t591 = extract<15:8>(v2056)
  t592 = extract<63:56>(v2048)
  t593 = extract<55:48>(v2048)
  t594 = extract<47:40>(v2048)
  t595 = extract<39:32>(v2048)
  t596 = extract<31:24>(v2048)
  t597 = extract<23:16>(v2048)
  t598 = extract<15:8>(v2048)
  t599 = extract<63:56>(v2049)
  t600 = extract<55:48>(v2049)
  t601 = extract<47:40>(v2049)
  t602 = extract<39:32>(v2049)
  t603 = extract<31:24>(v2049)
  t604 = extract<23:16>(v2049)
  t605 = extract<15:8>(v2049)
  t606 = extract<63:56>(v2055)
  t607 = extract<55:48>(v2055)
  t608 = extract<47:40>(v2055)
  t609 = extract<39:32>(v2055)
  t610 = extract<31:24>(v2055)
  t611 = extract<23:16>(v2055)
  t612 = extract<15:8>(v2055)
  t613 = extract<63:56>(v2054)
  t614 = extract<55:48>(v2054)
  t615 = extract<47:40>(v2054)
  t616 = extract<39:32>(v2054)
  t617 = extract<31:24>(v2054)
  t618 = extract<23:16>(v2054)
  t619 = extract<15:8>(v2054)
  t620 = extract<63:56>(v2051)
  t621 = extract<55:48>(v2051)
  t622 = extract<47:40>(v2051)
  t623 = extract<39:32>(v2051)
  t624 = extract<31:24>(v2051)
  t625 = extract<23:16>(v2051)
  t626 = extract<15:8>(v2051)
  t627 = extract<63:56>(v2247)
  t628 = extract<55:48>(v2247)
  t629 = extract<47:40>(v2247)
  t630 = extract<39:32>(v2247)
  t631 = extract<31:24>(v2247)
  t632 = extract<23:16>(v2247)
  t633 = extract<15:8>(v2247)
  t634 = extract<63:56>(v2058)
  t635 = extract<55:48>(v2058)
  t636 = extract<47:40>(v2058)
  t637 = extract<39:32>(v2058)
  t638 = extract<31:24>(v2058)
  t639 = extract<23:16>(v2058)
  t640 = extract<15:8>(v2058)
  t641 = extract<63:56>(v2053)
  t642 = extract<55:48>(v2053)
  t643 = extract<47:40>(v2053)
  t644 = extract<39:32>(v2053)
  t645 = extract<31:24>(v2053)
  t646 = extract<23:16>(v2053)
  t647 = extract<15:8>(v2053)
  t648 = extract<63:56>(v2057)
  t649 = extract<55:48>(v2057)
  t650 = extract<47:40>(v2057)
  t651 = extract<39:32>(v2057)
  t652 = extract<31:24>(v2057)
  t653 = extract<23:16>(v2057)
  t654 = extract<15:8>(v2057)
  t655 = extract<63:56>(v2805)
  t656 = extract<55:48>(v2805)
  t657 = extract<47:40>(v2805)
  t658 = extract<39:32>(v2805)
  t659 = extract<31:24>(v2805)
  t660 = extract<23:16>(v2805)
  t661 = extract<15:8>(v2805)
  t662 = extract<63:56>(v2818)
  t663 = extract<55:48>(v2818)
  t664 = extract<47:40>(v2818)
  t665 = extract<39:32>(v2818)
  t666 = extract<31:24>(v2818)
  t667 = extract<23:16>(v2818)
  t668 = extract<15:8>(v2818)
  t669 = extract<63:56>(v2953)
  t670 = extract<55:48>(v2953)
  t671 = extract<47:40>(v2953)
  t672 = extract<39:32>(v2953)
  t673 = extract<31:24>(v2953)
  t674 = extract<23:16>(v2953)
  t675 = extract<15:8>(v2953)
  t676 = extract<63:56>(v2966)
  t677 = extract<55:48>(v2966)
  t678 = extract<47:40>(v2966)
  t679 = extract<39:32>(v2966)
  t680 = extract<31:24>(v2966)
  t681 = extract<23:16>(v2966)
  t682 = extract<15:8>(v2966)
  t683 = extract<63:56>(v2979)
  t684 = extract<55:48>(v2979)
  t685 = extract<47:40>(v2979)
  t686 = extract<39:32>(v2979)
  t687 = extract<31:24>(v2979)
  t688 = extract<23:16>(v2979)
  t689 = extract<15:8>(v2979)
  t690 = extract<63:56>(v2992)
  t691 = extract<55:48>(v2992)
  t692 = extract<47:40>(v2992)
  t693 = extract<39:32>(v2992)
  t694 = extract<31:24>(v2992)
  t695 = extract<23:16>(v2992)
  t696 = extract<15:8>(v2992)
  t697 = extract<63:56>(v3005)
  t698 = extract<55:48>(v3005)
  t699 = extract<47:40>(v3005)
  t700 = extract<39:32>(v3005)
  t701 = extract<31:24>(v3005)
  t702 = extract<23:16>(v3005)
  t703 = extract<15:8>(v3005)
  t704 = extract<63:56>(v3018)
  t705 = extract<55:48>(v3018)
  t706 = extract<47:40>(v3018)
  t707 = extract<39:32>(v3018)
  t708 = extract<31:24>(v3018)
  t709 = extract<23:16>(v3018)
  t710 = extract<15:8>(v3018)
  t711 = extract<63:56>(v3031)
  t712 = extract<55:48>(v3031)
  t713 = extract<47:40>(v3031)
  t714 = extract<39:32>(v3031)
  t715 = extract<31:24>(v3031)
  t716 = extract<23:16>(v3031)
  t717 = extract<15:8>(v3031)
  t718 = extract<63:56>(v3046)
  t719 = extract<55:48>(v3046)
  t720 = extract<47:40>(v3046)
  t721 = extract<39:32>(v3046)
  t722 = extract<31:24>(v3046)
  t723 = extract<23:16>(v3046)
  t724 = extract<15:8>(v3046)
  t725 = extract<63:56>(v4106)
  t726 = extract<55:48>(v4106)
  t727 = extract<47:40>(v4106)
  t728 = extract<39:32>(v4106)
  t729 = extract<31:24>(v4106)
  t730 = extract<23:16>(v4106)
  t731 = extract<15:8>(v4106)
  t732 = extract<63:56>(v4158)
  t733 = extract<55:48>(v4158)
  t734 = extract<47:40>(v4158)
  t735 = extract<39:32>(v4158)
  t736 = extract<31:24>(v4158)
  t737 = extract<23:16>(v4158)
  t738 = extract<15:8>(v4158)
  t739 = extract<63:56>(v4179)
  t740 = extract<55:48>(v4179)
  t741 = extract<47:40>(v4179)
  t742 = extract<39:32>(v4179)
  t743 = extract<31:24>(v4179)
  t744 = extract<23:16>(v4179)
  t745 = extract<15:8>(v4179)
  t746 = (0x35d1abef & extract<31:0>(v4236))
  t747 = extract<31:0>(v4582)
  t748 = (v4584 | 0x3fffff)
  t749 = extract<31:0>((v4582 + v4580))
  t750 = (v4595 & 0x7fffff)
  t751 = -(v4587)
  t752 = extract<31:0>((v4582 + v4609))
  t753 = (v4617 + 0x3fffff)
  t754 = (v4620 & 0x7fffff)
  t755 = (v4600 - 0x3fffff)
  t756 = (v4631 - v4600)
  t757 = extract<31:0>(v4717)
  t758 = (v4736 - extract<31:0>(v4734))
  t759 = (extract<31:0>(v4629) >> 0x17)
  t760 = (v4779 + v4764)
  t761 = (extract<31:0>(v4791) & extract<31:0>(v4717))
  t762 = (v4739 - v4782)
  t763 = extract<63:56>(v4211)
  t764 = extract<55:48>(v4211)
  t765 = extract<47:40>(v4211)
  t766 = extract<39:32>(v4211)
  t767 = extract<31:24>(v4211)
  t768 = extract<23:16>(v4211)
  t769 = extract<15:8>(v4211)
  t770 = (v4764 + extract<31:0>(v4734))
  t771 = (extract<31:0>(v4847) & extract<31:0>(v4734))
  t772 = (v4849 | extract<31:0>(v4816))
  t773 = (v4793 - v4857)
  t774 = extract<63:56>(v4972)
  t775 = extract<55:48>(v4972)
  t776 = extract<47:40>(v4972)
  t777 = extract<39:32>(v4972)
  t778 = extract<31:24>(v4972)
  t779 = extract<23:16>(v4972)
  t780 = extract<15:8>(v4972)
  t781 = extract<63:56>(v4258)
  t782 = extract<55:48>(v4258)
  t783 = extract<47:40>(v4258)
  t784 = extract<39:32>(v4258)
  t785 = extract<31:24>(v4258)
  t786 = extract<23:16>(v4258)
  t787 = extract<15:8>(v4258)
  t788 = extract<63:56>(v5282)
  t789 = extract<55:48>(v5282)
  t790 = extract<47:40>(v5282)
  t791 = extract<39:32>(v5282)
  t792 = extract<31:24>(v5282)
  t793 = extract<23:16>(v5282)
  t794 = extract<15:8>(v5282)
  t795 = (v5310 - v5317)
  t796 = (extract<31:0>(v5329) & extract<31:0>(v5223))
  t797 = extract<63:56>(v5332)
  t798 = extract<55:48>(v5332)
  t799 = extract<47:40>(v5332)
  t800 = extract<39:32>(v5332)
  t801 = extract<31:24>(v5331)
  t802 = extract<23:16>(v5331)
  t803 = extract<15:8>(v5331)
  t804 = extract<63:56>(v5396)
  t805 = extract<55:48>(v5396)
  t806 = extract<47:40>(v5396)
  t807 = extract<39:32>(v5396)
  t808 = extract<31:24>(v5396)
  t809 = extract<23:16>(v5396)
  t810 = extract<15:8>(v5396)
  t811 = extract<63:56>(v5741)
  t812 = extract<55:48>(v5741)
  t813 = extract<47:40>(v5741)
  t814 = extract<39:32>(v5741)
  t815 = extract<31:24>(v5741)
  t816 = extract<23:16>(v5741)
  t817 = extract<15:8>(v5741)
  t818 = (v5849 - v5856)
  t819 = (extract<31:0>(v5873) & extract<31:0>(v5783))
  t820 = extract<63:56>(v5916)
  t821 = extract<55:48>(v5916)
  t822 = extract<47:40>(v5916)
  t823 = extract<39:32>(v5916)
  t824 = extract<31:24>(v5915)
  t825 = extract<23:16>(v5915)
  t826 = extract<15:8>(v5915)
  t827 = extract<63:56>(v5945)
  t828 = extract<55:48>(v5945)
  t829 = extract<47:40>(v5945)
  t830 = extract<39:32>(v5945)
  t831 = extract<31:24>(v5945)
  t832 = extract<23:16>(v5945)
  t833 = extract<15:8>(v5945)
  t834 = extract<63:56>(v6318)
  t835 = extract<55:48>(v6318)
  t836 = extract<47:40>(v6318)
  t837 = extract<39:32>(v6318)
  t838 = extract<31:24>(v6318)
  t839 = extract<23:16>(v6318)
  t840 = extract<15:8>(v6318)
  t841 = extract<63:56>(v6821)
  t842 = extract<55:48>(v6821)
  t843 = extract<47:40>(v6821)
  t844 = extract<39:32>(v6821)
  t845 = extract<31:24>(v6821)
  t846 = extract<23:16>(v6821)
  t847 = extract<15:8>(v6821)
  t848 = extract<63:56>(v6468)
  t849 = extract<55:48>(v6468)
  t850 = extract<47:40>(v6468)
  t851 = extract<39:32>(v6468)
  t852 = extract<31:24>(v6468)
  t853 = extract<23:16>(v6468)
  t854 = extract<15:8>(v6468)
  t855 = extract<63:56>(v5991)
  t856 = extract<55:48>(v5991)
  t857 = extract<47:40>(v5991)
  t858 = extract<39:32>(v5991)
  t859 = extract<31:24>(v5991)
  t860 = extract<23:16>(v5991)
  t861 = extract<15:8>(v5991)
  t862 = extract<63:56>(v6899)
  t863 = extract<55:48>(v6899)
  t864 = extract<47:40>(v6899)
  t865 = extract<39:32>(v6899)
  t866 = extract<31:24>(v6899)
  t867 = extract<23:16>(v6899)
  t868 = extract<15:8>(v6899)
  t869 = (v6981 - v6988)
  t870 = (((v6919 == 1) ? 0x1 : 0x0) & 0x1)
  t871 = zext<?>(v7002)
  t872 = (extract<31:0>(v7000) & v7003)
  t873 = extract<63:56>(v7007)
  t874 = extract<55:48>(v7007)
  t875 = extract<47:40>(v7007)
  t876 = extract<39:32>(v7007)
  t877 = extract<31:24>(v7006)
  t878 = extract<23:16>(v7006)
  t879 = extract<15:8>(v7006)
  t880 = extract<63:56>(v7076)
  t881 = extract<55:48>(v7076)
  t882 = extract<47:40>(v7076)
  t883 = extract<39:32>(v7076)
  t884 = extract<31:24>(v7076)
  t885 = extract<23:16>(v7076)
  t886 = extract<15:8>(v7076)
  t887 = extract<63:56>(v7154)
  t888 = extract<55:48>(v7154)
  t889 = extract<47:40>(v7154)
  t890 = extract<39:32>(v7154)
  t891 = extract<31:24>(v7154)
  t892 = extract<23:16>(v7154)
  t893 = extract<15:8>(v7154)
  t894 = extract<63:56>(v7551)
  t895 = extract<55:48>(v7551)
  t896 = extract<47:40>(v7551)
  t897 = extract<39:32>(v7551)
  t898 = extract<31:24>(v7551)
  t899 = extract<23:16>(v7551)
  t900 = extract<15:8>(v7551)
  t901 = extract<63:56>(v7696)
  t902 = extract<55:48>(v7696)
  t903 = extract<47:40>(v7696)
  t904 = extract<39:32>(v7696)
  t905 = extract<31:24>(v7696)
  t906 = extract<23:16>(v7696)
  t907 = extract<15:8>(v7696)
  t908 = extract<31:0>(v7715)
  t909 = (v7717 & 0xffc00)
  t910 = (extract<31:0>(v7730) & 0x3ffffc00)
  t911 = (v7720 >> 0xa)
  t912 = (v7783 & 0x3ff)
  t913 = extract<31:0>(v7845)
  t914 = (v7859 & extract<31:0>(v7852))
  t915 = (v7838 - v7810)
  t916 = ((extract<31:0>(v7845) + extract<31:0>(v7852)) + zext<?>(v7872))
  t917 = (v7838 - v7887)
  t918 = (v7878 - (v7862 + zext<?>(v7896)))
  t919 = extract<63:56>(v8062)
  t920 = extract<55:48>(v8062)
  t921 = extract<47:40>(v8062)
  t922 = extract<39:32>(v8062)
  t923 = extract<31:24>(v8062)
  t924 = extract<23:16>(v8062)
  t925 = extract<15:8>(v8062)
  t926 = extract<63:56>(v8102)
  t927 = extract<55:48>(v8102)
  t928 = extract<47:40>(v8102)
  t929 = extract<39:32>(v8102)
  t930 = extract<31:24>(v8102)
  t931 = extract<23:16>(v8102)
  t932 = extract<15:8>(v8102)
  t933 = extract<63:56>(v8124)
  t934 = extract<55:48>(v8124)
  t935 = extract<47:40>(v8124)
  t936 = extract<39:32>(v8124)
  t937 = extract<31:24>(v8124)
  t938 = extract<23:16>(v8124)
  t939 = extract<15:8>(v8124)
  t940 = extract<63:56>(v8146)
  t941 = extract<55:48>(v8146)
  t942 = extract<47:40>(v8146)
  t943 = extract<39:32>(v8146)
  t944 = extract<31:24>(v8146)
  t945 = extract<23:16>(v8146)
  t946 = extract<15:8>(v8146)
  t947 = extract<63:56>(v7967)
  t948 = extract<55:48>(v7967)
  t949 = extract<47:40>(v7967)
  t950 = extract<39:32>(v7967)
  t951 = extract<31:24>(v7967)
  t952 = extract<23:16>(v7967)
  t953 = extract<15:8>(v7967)
  t954 = extract<63:56>(v8441)
  t955 = extract<55:48>(v8441)
  t956 = extract<47:40>(v8441)
  t957 = extract<39:32>(v8441)
  t958 = extract<63:56>(v8463)
  t959 = extract<55:48>(v8463)
  t960 = extract<47:40>(v8463)
  t961 = extract<39:32>(v8463)
  t962 = extract<31:24>(v8463)
  t963 = extract<23:16>(v8463)
  t964 = extract<15:8>(v8463)
  t965 = extract<15:0>(v2992)
  t966 = zext<?>(v8800)
  t967 = extract<63:56>(v9094)
  t968 = extract<55:48>(v9094)
  t969 = extract<47:40>(v9094)
  t970 = extract<39:32>(v9094)
  t971 = extract<31:24>(v9094)
  t972 = extract<23:16>(v9094)
  t973 = extract<15:8>(v9094)
  t974 = extract<63:56>(v9120)
  t975 = extract<55:48>(v9120)
  t976 = extract<47:40>(v9120)
  t977 = extract<39:32>(v9120)
  t978 = extract<31:24>(v9120)
  t979 = extract<23:16>(v9120)
  t980 = extract<15:8>(v9120)
  t981 = extract<63:56>(v9133)
  t982 = extract<55:48>(v9133)
  t983 = extract<47:40>(v9133)
  t984 = extract<39:32>(v9133)
  t985 = extract<31:24>(v9133)
  t986 = extract<23:16>(v9133)
  t987 = extract<15:8>(v9133)
  t988 = extract<63:56>(v8744)
  t989 = extract<55:48>(v8744)
  t990 = extract<47:40>(v8744)
  t991 = extract<39:32>(v8744)
  t992 = extract<31:24>(v8744)
  t993 = extract<23:16>(v8744)
  t994 = extract<15:8>(v8744)
  t995 = extract<63:56>(v9041)
  t996 = extract<55:48>(v9041)
  t997 = extract<47:40>(v9041)
  t998 = extract<39:32>(v9041)
  t999 = extract<31:24>(v9041)
  t1000 = extract<23:16>(v9041)
  t1001 = extract<15:8>(v9041)
  t1002 = extract<63:56>(v9201)
  t1003 = extract<55:48>(v9201)
  t1004 = extract<47:40>(v9201)
  t1005 = extract<39:32>(v9201)
  t1006 = extract<31:24>(v9201)
  t1007 = extract<23:16>(v9201)
  t1008 = extract<15:8>(v9201)
  t1009 = extract<63:56>(v9330)
  t1010 = extract<55:48>(v9330)
  t1011 = extract<47:40>(v9330)
  t1012 = extract<39:32>(v9330)
  t1013 = extract<31:24>(v9330)
  t1014 = extract<23:16>(v9330)
  t1015 = extract<15:8>(v9330)
  t1016 = (v9452 - v9441)
  t1017 = ((extract<31:0>(v9504) + 0x3f) + zext<?>(v9513))
  t1018 = extract<63:56>(v9648)
  t1019 = extract<55:48>(v9648)
  t1020 = extract<47:40>(v9648)
  t1021 = extract<39:32>(v9648)
  t1022 = extract<31:24>(v9648)
  t1023 = extract<23:16>(v9648)
  t1024 = extract<15:8>(v9648)
  t1025 = extract<63:56>(v9854)
  t1026 = extract<55:48>(v9854)
  t1027 = extract<47:40>(v9854)
  t1028 = extract<39:32>(v9854)
  t1029 = extract<31:24>(v9854)
  t1030 = extract<23:16>(v9854)
  t1031 = extract<15:8>(v9854)
  t1032 = extract<63:56>(v9945)
  t1033 = extract<55:48>(v9945)
  t1034 = extract<47:40>(v9945)
  t1035 = extract<39:32>(v9945)
  t1036 = extract<31:24>(v9945)
  t1037 = extract<23:16>(v9945)
  t1038 = extract<15:8>(v9945)
  t1039 = extract<63:56>(v9767)
  t1040 = extract<55:48>(v9767)
  t1041 = extract<47:40>(v9767)
  t1042 = extract<39:32>(v9767)
  t1043 = extract<31:24>(v9767)
  t1044 = extract<23:16>(v9767)
  t1045 = extract<15:8>(v9767)
  t1046 = extract<63:56>(v10045)
  t1047 = extract<55:48>(v10045)
  t1048 = extract<47:40>(v10045)
  t1049 = extract<39:32>(v10045)
  t1050 = extract<31:24>(v10045)
  t1051 = extract<23:16>(v10045)
  t1052 = extract<15:8>(v10045)
  t1053 = extract<63:56>(v10345)
  t1054 = extract<55:48>(v10345)
  t1055 = extract<47:40>(v10345)
  t1056 = extract<39:32>(v10345)
  t1057 = extract<31:24>(v10345)
  t1058 = extract<23:16>(v10345)
  t1059 = extract<15:8>(v10345)
  t1060 = extract<63:56>(v10414)
  t1061 = extract<55:48>(v10414)
  t1062 = extract<47:40>(v10414)
  t1063 = extract<39:32>(v10414)
  t1064 = extract<31:24>(v10414)
  t1065 = extract<23:16>(v10414)
  t1066 = extract<15:8>(v10414)
  t1067 = extract<63:56>(v10551)
  t1068 = extract<55:48>(v10551)
  t1069 = extract<47:40>(v10551)
  t1070 = extract<39:32>(v10551)
  t1071 = extract<31:24>(v10551)
  t1072 = extract<23:16>(v10551)
  t1073 = extract<15:8>(v10551)
  t1074 = extract<63:56>(v10804)
  t1075 = extract<55:48>(v10804)
  t1076 = extract<47:40>(v10804)
  t1077 = extract<39:32>(v10804)
  t1078 = extract<31:24>(v10804)
  t1079 = extract<23:16>(v10804)
  t1080 = extract<15:8>(v10804)
  t1081 = extract<63:56>(v10808)
  t1082 = extract<55:48>(v10808)
  t1083 = extract<47:40>(v10808)
  t1084 = extract<39:32>(v10808)
  t1085 = extract<31:24>(v10808)
  t1086 = extract<23:16>(v10808)
  t1087 = extract<15:8>(v10808)
  t1088 = extract<63:56>(v10828)
  t1089 = extract<55:48>(v10828)
  t1090 = extract<47:40>(v10828)
  t1091 = extract<39:32>(v10828)
  t1092 = extract<31:24>(v10828)
  t1093 = extract<23:16>(v10828)
  t1094 = extract<15:8>(v10828)
  t1095 = extract<63:56>(v10824)
  t1096 = extract<55:48>(v10824)
  t1097 = extract<47:40>(v10824)
  t1098 = extract<39:32>(v10824)
  t1099 = extract<31:24>(v10824)
  t1100 = extract<23:16>(v10824)
  t1101 = extract<15:8>(v10824)
  t1102 = extract<63:56>(v10782)
  t1103 = extract<55:48>(v10782)
  t1104 = extract<47:40>(v10782)
  t1105 = extract<39:32>(v10782)
  t1106 = extract<31:24>(v10782)
  t1107 = extract<23:16>(v10782)
  t1108 = extract<15:8>(v10782)
  t1109 = extract<63:56>(v10838)
  t1110 = extract<55:48>(v10838)
  t1111 = extract<47:40>(v10838)
  t1112 = extract<39:32>(v10838)
  t1113 = extract<31:24>(v10838)
  t1114 = extract<23:16>(v10838)
  t1115 = extract<15:8>(v10838)
  t1116 = extract<63:56>(v10816)
  t1117 = extract<55:48>(v10816)
  t1118 = extract<47:40>(v10816)
  t1119 = extract<39:32>(v10816)
  t1120 = extract<31:24>(v10816)
  t1121 = extract<23:16>(v10816)
  t1122 = extract<15:8>(v10816)
  t1123 = extract<31:24>(v10810)
  t1124 = extract<23:16>(v10810)
  t1125 = extract<15:8>(v10810)
  t1126 = extract<7:0>(v10810)
  t1127 = extract<31:0>(v10810)
  t1128 = extract<31:0>(v10796)
  t1129 = extract<31:0>(v11036)
  t1130 = (v11043 << 0x5)
  t1131 = (v11046 - extract<31:0>(v11036))
  t1132 = (v11054 - extract<31:0>(v11036))
  t1133 = (v10973 >> (zext<32>((extract<7:0>(v11063) ^ 0x57)) & 0x1f))
  t1134 = (extract<31:0>(v11036) * 0x14781104)
  t1135 = (v11100 ^ 0x4142be84)
  t1136 = (extract<31:0>(v11036) * 0x2f3e9400)
  t1137 = (v11113 ^ 0xe4feb404)
  t1138 = (v11118 & v11081)
  t1139 = (v11081 & v11105)
  t1140 = (extract<31:0>(v11036) * 0xffffffbe)
  t1141 = (v10973 >> (zext<32>((extract<7:0>(v11144) ^ 0xf4)) & 0x1f))
  t1142 = (extract<31:0>(v11036) * 0xaf7c6fc3)
  t1143 = (v11166 ^ 0x157fa9f3)
  t1144 = (extract<31:0>(v11036) * 0x124bd7cd)
  t1145 = (v11179 ^ 0x78204004)
  t1146 = (v10973 >> (zext<32>(extract<7:0>(v11184)) & 0x1f))
  t1147 = (v11171 & v11158)
  t1148 = (v11204 | v11136)
  t1149 = (extract<31:0>(v11036) * 0x136707fe)
  t1150 = (v11220 ^ 0x4da8ed2e)
  t1151 = (v11225 & v11196)
  t1152 = (v11126 | v11233)
  t1153 = (extract<31:0>(v11036) * 0xbf1f52f6)
  t1154 = (v11249 ^ 0x43951ce6)
  t1155 = (v11254 & v10973)
  t1156 = (extract<31:0>(v11036) * 0x6d)
  t1157 = (v11262 >> (zext<32>(~(extract<7:0>(v11270))) & 0x1f))
  t1158 = extract<31:24>(v11279)
  t1159 = extract<23:16>(v11279)
  t1160 = extract<15:8>(v11279)
  t1161 = (v11241 | v11212)
  t1162 = (extract<31:0>(v11036) * 0x7c)
  t1163 = (v11262 >> (zext<32>((extract<7:0>(v11302) ^ 0xd2)) & 0x1f))
  t1164 = (v11314 | v11294)
  t1165 = (v11322 ^ v11105)
  t1166 = (extract<31:0>(v11036) * 0x52a6c610)
  t1167 = (v11338 ^ 0xb4584c90)
  t1168 = extract<31:24>(v10796)
  t1169 = extract<23:16>(v10796)
  t1170 = extract<15:8>(v10796)
  t1171 = (v10973 & v11343)
  t1172 = (extract<31:0>(v11036) * 0xaa75403a)
  t1173 = (v11366 ^ 0x431f71ca)
  t1174 = (0x120089 & v11371)
  t1175 = (extract<31:0>(v11036) * 0x89f94019)
  t1176 = (v11387 ^ 0xd01cd741)
  t1177 = (v11330 | v11392)
  t1178 = extract<63:56>(v11452)
  t1179 = extract<55:48>(v11452)
  t1180 = extract<47:40>(v11452)
  t1181 = extract<39:32>(v11452)
  t1182 = extract<31:24>(v11452)
  t1183 = extract<23:16>(v11452)
  t1184 = extract<15:8>(v11452)
  t1185 = extract<63:56>(v11503)
  t1186 = extract<55:48>(v11503)
  t1187 = extract<47:40>(v11503)
  t1188 = extract<39:32>(v11503)
  t1189 = extract<31:24>(v11503)
  t1190 = extract<23:16>(v11503)
  t1191 = extract<15:8>(v11503)
  t1192 = extract<7:0>(v11520)
  t1193 = (0x2 * extract<7:0>(v11520))
  t1194 = (0x3 * extract<7:0>(v11520))
  t1195 = (0x4 * extract<7:0>(v11520))
  t1196 = (0x5 * extract<7:0>(v11520))
  t1197 = (0x6 * extract<7:0>(v11520))
  t1198 = (0x7 * extract<7:0>(v11520))
  t1199 = (0x8 * extract<7:0>(v11520))
  t1200 = (0x9 * extract<7:0>(v11520))
  t1201 = (0xa * extract<7:0>(v11520))
  t1202 = (0xb * extract<7:0>(v11520))
  t1203 = (0xc * extract<7:0>(v11520))
  t1204 = (0xd * extract<7:0>(v11520))
  t1205 = (0xe * extract<7:0>(v11520))
  t1206 = (0xf * extract<7:0>(v11520))
  t1207 = (0x10 * extract<7:0>(v11520))
  t1208 = (0x11 * extract<7:0>(v11520))
  t1209 = (0x12 * extract<7:0>(v11520))
  t1210 = (0x13 * extract<7:0>(v11520))
  t1211 = (0x14 * extract<7:0>(v11520))
  t1212 = (0x15 * extract<7:0>(v11520))
  t1213 = (0x16 * extract<7:0>(v11520))
  t1214 = (0x17 * extract<7:0>(v11520))
  t1215 = (0x18 * extract<7:0>(v11520))
  t1216 = (0x19 * extract<7:0>(v11520))
  t1217 = (0x1a * extract<7:0>(v11520))
  t1218 = (0x1b * extract<7:0>(v11520))
  t1219 = (0x1c * extract<7:0>(v11520))
  t1220 = (0x1d * extract<7:0>(v11520))
  t1221 = (0x1e * extract<7:0>(v11520))
  t1222 = (0x1f * extract<7:0>(v11520))
  t1223 = (0x20 * extract<7:0>(v11520))
  t1224 = (0x21 * extract<7:0>(v11520))
  t1225 = (0x22 * extract<7:0>(v11520))
  t1226 = (0x23 * extract<7:0>(v11520))
  t1227 = (0x24 * extract<7:0>(v11520))
  t1228 = (0x25 * extract<7:0>(v11520))
  t1229 = (0x26 * extract<7:0>(v11520))
  t1230 = (0x27 * extract<7:0>(v11520))
  t1231 = (0x28 * extract<7:0>(v11520))
  t1232 = (0x29 * extract<7:0>(v11520))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18004fdb3: mov rax, qword ptr [r12]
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
    rdi = v4104;

    // 0x18041b9bd: mov rcx, rdi
    rcx = v4106;

    // 0x18041b9c0: sub rcx, rdx
    rcx = t1;

    // 0x18041b9cd: add r8, rcx
    r8 = t2;

    // 0x18041b9dd: imul r8, r14
    r8 = v4136;

    // 0x18041b9e1: add rcx, r8
    rcx = t3;

    // 0x18041b9eb: mov r9, rax
    r9 = v3794;

    // 0x18041b9ee: xor r9, qword ptr [rbp - 0xf0]
    r9 = t4;

    // 0x18041b9fc: mov rax, qword ptr [rbp - 0x110]
    rax = v3046;

    // 0x18041ba03: sub r9, rax
    r9 = t5;

    // 0x18041ba06: imul r9, r14
    r9 = v4199;

    // 0x18041ba0a: add r9, rax
    r9 = t6;

    // 0x18041ba0d: mov rdx, r11
    rdx = v4087;

    // 0x18041ba1e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3018;

    // 0x18041ba25: and r11d, eax
    r11 = t7;

    // 0x18041ba28: sub r11, rax
    r11 = t8;

    // 0x18041ba2b: imul r11, r14
    r11 = v4246;

    // 0x18041ba2f: add r11, rax
    r11 = t9;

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
    rbx = t10;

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

    // 0x18041bb27: add rax, rdx
    rax = v4547;

    // 0x18041bb33: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x18041bb37: mov ecx, edx
    rcx = t11;

    // 0x18041bb39: or ecx, eax
    rcx = t12;

    // 0x18041bb3b: lea esi, [rdx + rax]
    rsi = t13;

    // 0x18041bb44: and esi, r8d
    rsi = t14;

    // 0x18041bb47: neg ecx
    rcx = t15;

    // 0x18041bb49: lea edi, [rdx + rcx]
    rdi = t16;

    // 0x18041bb4c: add edi, 0x3fffff
    rdi = t17;

    // 0x18041bb52: mov rcx, rdx
    rcx = v4582;

    // 0x18041bb55: and edi, r8d
    rdi = t18;

    // 0x18041bb58: mov dl, byte ptr [rbp - 0x40]
    rdx = t19;

    // 0x18041bb5b: or dl, r14b
    rdx = t19;

    // 0x18041bb73: mov rbx, r13
    rbx = v4465;

    // 0x18041bb8c: setb dl
    rdx = t20;

    // 0x18041bb94: seta r8b
    r8 = t21;

    // 0x18041bb98: mov esi, edx
    rsi = t22;

    // 0x18041bb9a: sub esi, r8d
    rsi = t23;

    // 0x18041bb9d: mov rax, rsi
    rax = v4740;

    // 0x18041bba0: shl rax, 0x17
    rax = t24;

    // 0x18041bba4: or rdi, rax
    rdi = t25;

    // 0x18041bba7: shr ecx, 0x17
    rcx = t26;

    // 0x18041bbac: mov r14d, edx
    r14 = t27;

    // 0x18041bbaf: add r14d, ecx
    r14 = t28;

    // 0x18041bbb2: sete al
    rax = t29;

    // 0x18041bbb5: and eax, edx
    rax = t30;

    // 0x18041bbbc: seta dl
    rdx = t31;

    // 0x18041bbcf: add ecx, r8d
    rcx = t32;

    // 0x18041bbd2: sete sil
    rsi = t33;

    // 0x18041bbd6: and esi, r8d
    rsi = t34;

    // 0x18041bbd9: or esi, edx
    rsi = t35;

    // 0x18041bbdb: sub eax, esi
    rax = t36;

    // 0x18041bbe7: and rcx, rdi
    rcx = t37;

    // 0x18041bbea: shl rax, 0x2e
    rax = t38;

    // 0x18041bbee: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4026;

    // 0x18041bbff: add rcx, r13
    rcx = t39;

    // 0x18041bc02: add rcx, rax
    rcx = t40;

    // 0x18041bc05: imul rcx, r10
    rcx = v4919;

    // 0x18041bc10: mov rax, qword ptr [rbp - 0x78]
    rax = v2992;

    // 0x18041bc14: add rax, r13
    rax = t41;

    // 0x18041bc17: sub rax, rcx
    rax = t42;

    // 0x18041bc1a: imul rax, qword ptr [rbp - 0x10]
    rax = v4952;

    // 0x18041bc1f: add rcx, qword ptr [rbp - 0x108]
    rcx = t43;

    // 0x18041bc26: add rcx, rax
    rcx = t44;

    // 0x18041bc37: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2818;

    // 0x18041bc3e: mov rsi, r14
    rsi = v4993;

    // 0x18041bc41: xor rsi, rdx
    rsi = t45;

    // 0x18041bc44: imul rsi, rdx
    rsi = t46;

    // 0x18041bc48: mov rcx, rsi
    rcx = v5004;

    // 0x18041bc4b: shr rcx, 0x3c
    rcx = t47;

    // 0x18041bc4f: mov rax, rsi
    rax = v5004;

    // 0x18041bc52: shr rax, 0x20
    rax = t48;

    // 0x18041bc56: shr rax, cl
    rax = t49;

    // 0x18041bc59: xor rax, rsi
    rax = t50;

    // 0x18041bc66: mov r9, r14
    r9 = v4993;

    // 0x18041bc69: xor r9, rdi
    r9 = t51;

    // 0x18041bc6c: imul r9, rdi
    r9 = t52;

    // 0x18041bc70: mov rcx, r9
    rcx = v5051;

    // 0x18041bc73: shr rcx, 0x3c
    rcx = t53;

    // 0x18041bc77: mov r15, r9
    r15 = v5051;

    // 0x18041bc7a: shr r15, 0x20
    r15 = t54;

    // 0x18041bc7e: shr r15, cl
    r15 = t55;

    // 0x18041bc81: imul rax, rdx
    rax = t56;

    // 0x18041bc85: xor r15, r9
    r15 = t57;

    // 0x18041bc88: imul r15, rdi
    r15 = t58;

    // 0x18041bc8c: xor rax, r15
    rax = t59;

    // 0x18041bc99: mov rdi, r14
    rdi = v4993;

    // 0x18041bc9c: xor rdi, rdx
    rdi = t60;

    // 0x18041bc9f: imul rdi, rdx
    rdi = t61;

    // 0x18041bca3: mov rcx, rdi
    rcx = v5113;

    // 0x18041bca6: shr rcx, 0x3c
    rcx = t62;

    // 0x18041bcaa: mov r9, rdi
    r9 = v5113;

    // 0x18041bcad: shr r9, 0x20
    r9 = t63;

    // 0x18041bcb1: shr r9, cl
    r9 = t64;

    // 0x18041bcbe: xor rcx, rax
    rcx = t65;

    // 0x18041bcc1: xor r9, rdi
    r9 = t66;

    // 0x18041bcc4: imul r9, rdx
    r9 = t67;

    // 0x18041bcc8: xor r9, r15
    r9 = t68;

    // 0x18041bcd5: xor rdi, r9
    rdi = t69;

    // 0x18041bce2: mov r12, rbx
    r12 = v4678;

    // 0x18041bcf5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3267;

    // 0x18041bcfe: or rdi, rcx
    rdi = t70;

    // 0x18041bd01: sete dl
    rdx = t71;

    // 0x18041bd0e: mov r9, r14
    r9 = v4993;

    // 0x18041bd11: mov r13, r14
    r13 = v4993;

    // 0x18041bd14: xor r9, rdi
    r9 = t72;

    // 0x18041bd17: imul r9, rdi
    r9 = t73;

    // 0x18041bd1b: mov rcx, r9
    rcx = v5238;

    // 0x18041bd1e: shr rcx, 0x3c
    rcx = t74;

    // 0x18041bd22: mov r14, r9
    r14 = v5238;

    // 0x18041bd25: shr r14, 0x20
    r14 = t75;

    // 0x18041bd29: shr r14, cl
    r14 = t76;

    // 0x18041bd36: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3924;

    // 0x18041bd3e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4158;

    // 0x18041bd45: mov r11, qword ptr [rbp - 0x38]
    r11 = v4294;

    // 0x18041bd49: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4309;

    // 0x18041bd51: xor r14, r9
    r14 = t77;

    // 0x18041bd54: imul r14, rdi
    r14 = t78;

    // 0x18041bd58: xor r14, r15
    r14 = t79;

    // 0x18041bd6d: sete cl
    rcx = t80;

    // 0x18041bd70: and ecx, edx
    rcx = t81;

    // 0x18041bd72: imul r8, rcx
    r8 = t82;

    // 0x18041bd76: mov r14, rcx
    r14 = v5332;

    // 0x18041bd80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x18041bd87: sub rax, r8
    rax = t83;

    // 0x18041bd8a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2831;

    // 0x18041bd94: add rsi, r8
    rsi = t84;

    // 0x18041bd97: imul rax, r10
    rax = v5366;

    // 0x18041bd9b: add rsi, rax
    rsi = t85;

    // 0x18041bdca: mov r11, rdx
    r11 = v5446;

    // 0x18041bdd7: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2953;

    // 0x18041bdde: mov rdi, r9
    rdi = v5458;

    // 0x18041bde1: xor rdi, rdx
    rdi = t86;

    // 0x18041bde4: imul rdi, rdx
    rdi = t87;

    // 0x18041bde8: mov rcx, rdi
    rcx = v5469;

    // 0x18041bdeb: shr rcx, 0x3c
    rcx = t88;

    // 0x18041bdef: mov r10, rdi
    r10 = v5469;

    // 0x18041bdf2: shr r10, 0x20
    r10 = t89;

    // 0x18041bdf6: shr r10, cl
    r10 = t90;

    // 0x18041bdf9: add r11, rax
    r11 = v5454;

    // 0x18041be00: xor r10, rdi
    r10 = t91;

    // 0x18041be03: imul r10, rdx
    r10 = t92;

    // 0x18041be07: mov r11, r10
    r11 = v5524;

    // 0x18041be14: mov rdi, r9
    rdi = v5458;

    // 0x18041be17: mov rbx, r9
    rbx = v5458;

    // 0x18041be1a: xor rdi, rax
    rdi = t93;

    // 0x18041be1d: imul rdi, rax
    rdi = t94;

    // 0x18041be21: mov rcx, rdi
    rcx = v5543;

    // 0x18041be24: shr rcx, 0x3c
    rcx = t95;

    // 0x18041be28: mov rdx, rdi
    rdx = v5543;

    // 0x18041be2b: shr rdx, 0x20
    rdx = t96;

    // 0x18041be2f: shr rdx, cl
    rdx = t97;

    // 0x18041be32: xor rdx, rdi
    rdx = t98;

    // 0x18041be3f: mov r10, rbx
    r10 = v5534;

    // 0x18041be42: xor r10, r9
    r10 = t99;

    // 0x18041be45: imul r10, r9
    r10 = t100;

    // 0x18041be49: mov rcx, r10
    rcx = v5590;

    // 0x18041be4c: shr rcx, 0x3c
    rcx = t101;

    // 0x18041be50: mov rdi, r10
    rdi = v5590;

    // 0x18041be53: shr rdi, 0x20
    rdi = t102;

    // 0x18041be57: shr rdi, cl
    rdi = t103;

    // 0x18041be5a: imul rdx, rax
    rdx = t104;

    // 0x18041be5e: xor rdi, r10
    rdi = t105;

    // 0x18041be61: imul rdi, r9
    rdi = t106;

    // 0x18041be65: xor rdi, rdx
    rdi = t107;

    // 0x18041be72: mov r9, rbx
    r9 = v5534;

    // 0x18041be75: xor r9, rax
    r9 = t108;

    // 0x18041be78: imul r9, rax
    r9 = t109;

    // 0x18041be7c: mov rcx, r9
    rcx = v5652;

    // 0x18041be7f: shr rcx, 0x3c
    rcx = t110;

    // 0x18041be83: mov r10, r9
    r10 = v5652;

    // 0x18041be86: shr r10, 0x20
    r10 = t111;

    // 0x18041be8a: shr r10, cl
    r10 = t112;

    // 0x18041be97: xor rcx, rdi
    rcx = t113;

    // 0x18041be9a: xor r10, r9
    r10 = t114;

    // 0x18041be9d: imul r10, rax
    r10 = t115;

    // 0x18041bea1: xor r10, rdx
    r10 = t116;

    // 0x18041beae: xor r9, r10
    r9 = t117;

    // 0x18041bec4: xor r11, rdx
    r11 = t118;

    // 0x18041bed8: add rdi, r11
    rdi = t119;

    // 0x18041bedd: or r9, rcx
    r9 = t120;

    // 0x18041bee0: sete al
    rax = t121;

    // 0x18041beed: mov r10, rbx
    r10 = v5534;

    // 0x18041bef0: xor r10, r9
    r10 = t122;

    // 0x18041bef3: imul r10, r9
    r10 = t123;

    // 0x18041bef7: mov rcx, r10
    rcx = v5796;

    // 0x18041befa: shr rcx, 0x3c
    rcx = t124;

    // 0x18041befe: mov r11, r10
    r11 = v5796;

    // 0x18041bf01: shr r11, 0x20
    r11 = t125;

    // 0x18041bf05: shr r11, cl
    r11 = t126;

    // 0x18041bf08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3018;

    // 0x18041bf0f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4661;

    // 0x18041bf1c: xor r11, r10
    r11 = t127;

    // 0x18041bf1f: imul r11, r9
    r11 = t128;

    // 0x18041bf23: xor r11, rdx
    r11 = t129;

    // 0x18041bf35: sete bl
    rbx = t130;

    // 0x18041bf42: mov r9, r13
    r9 = v5229;

    // 0x18041bf45: xor r9, rdx
    r9 = t131;

    // 0x18041bf48: imul r9, rdx
    r9 = t132;

    // 0x18041bf4c: mov rcx, r9
    rcx = v5886;

    // 0x18041bf4f: shr rcx, 0x3c
    rcx = t133;

    // 0x18041bf53: mov r10, r9
    r10 = v5886;

    // 0x18041bf56: shr r10, 0x20
    r10 = t134;

    // 0x18041bf5a: shr r10, cl
    r10 = t135;

    // 0x18041bf5d: and ebx, eax
    rbx = t136;

    // 0x18041bf63: xor r10, r9
    r10 = t137;

    // 0x18041bf66: imul r10, rdx
    r10 = t138;

    // 0x18041bf6a: xor r10, r15
    r10 = t139;

    // 0x18041bf74: imul rdi, rbx
    rdi = t140;

    // 0x18041bf78: mov rax, r10
    rax = v5945;

    // 0x18041bf7b: sub rax, rdi
    rax = t141;

    // 0x18041bf88: add r13, rax
    r13 = t142;

    // 0x18041bf8b: imul r13, r14
    r13 = t143;

    // 0x18041bf8f: add r13, rdi
    r13 = t144;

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
    rdi = t145;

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
    r10 = t146;

    // 0x18041c127: mov r15, r14
    r15 = v6261;

    // 0x18041c12a: sub r10, r14
    r10 = t147;

    // 0x18041c137: add r8, r10
    r8 = t148;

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
    rax = t149;

    // 0x18041c186: sub rax, r15
    rax = t150;

    // 0x18041c189: sub rax, r8
    rax = v6591;

    // 0x18041c196: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x18041c19a: mov r10, rdi
    r10 = v6609;

    // 0x18041c19d: xor r10, rsi
    r10 = t151;

    // 0x18041c1a0: imul r10, rsi
    r10 = t152;

    // 0x18041c1a4: mov rcx, r10
    rcx = v6620;

    // 0x18041c1a7: shr rcx, 0x3c
    rcx = t153;

    // 0x18041c1ab: mov rdx, r10
    rdx = v6620;

    // 0x18041c1ae: shr rdx, 0x20
    rdx = t154;

    // 0x18041c1b2: shr rdx, cl
    rdx = t155;

    // 0x18041c1bf: add rbx, rax
    rbx = t156;

    // 0x18041c1c2: xor rdx, r10
    rdx = t157;

    // 0x18041c1c5: imul rdx, rsi
    rdx = t158;

    // 0x18041c1d3: mov r10, rdi
    r10 = v6609;

    // 0x18041c1d6: mov r9, rdi
    r9 = v6609;

    // 0x18041c1d9: xor r10, rsi
    r10 = t159;

    // 0x18041c1dc: imul r10, rsi
    r10 = t160;

    // 0x18041c1e0: mov rcx, r10
    rcx = v6683;

    // 0x18041c1e3: shr rcx, 0x3c
    rcx = t161;

    // 0x18041c1e7: mov rax, r10
    rax = v6683;

    // 0x18041c1ea: shr rax, 0x20
    rax = t162;

    // 0x18041c1ee: shr rax, cl
    rax = t163;

    // 0x18041c1f1: xor rax, r10
    rax = t164;

    // 0x18041c1f4: imul rax, rsi
    rax = t165;

    // 0x18041c1f8: xor rdx, rax
    rdx = t166;

    // 0x18041c205: mov r10, rdi
    r10 = v6609;

    // 0x18041c208: xor r10, rsi
    r10 = t167;

    // 0x18041c20b: imul r10, rsi
    r10 = t168;

    // 0x18041c20f: mov rcx, r10
    rcx = v6741;

    // 0x18041c212: shr rcx, 0x3c
    rcx = t169;

    // 0x18041c216: mov r11, r10
    r11 = v6741;

    // 0x18041c219: shr r11, 0x20
    r11 = t170;

    // 0x18041c21d: shr r11, cl
    r11 = t171;

    // 0x18041c22a: xor rcx, rdx
    rcx = t172;

    // 0x18041c22d: xor r11, r10
    r11 = t173;

    // 0x18041c230: imul r11, rsi
    r11 = t174;

    // 0x18041c234: xor r11, rax
    r11 = t175;

    // 0x18041c241: xor r10, r11
    r10 = t176;

    // 0x18041c24b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3708;

    // 0x18041c252: lea rdx, [r15 + r8]
    rdx = v6468;

    // 0x18041c256: mov r14, r8
    r14 = v6577;

    // 0x18041c260: mov r8, r15
    r8 = v6468;

    // 0x18041c26a: add rdx, r13
    rdx = t177;

    // 0x18041c271: add rdx, rbx
    rdx = v6849;

    // 0x18041c27e: sub r15, rdx
    r15 = t178;

    // 0x18041c289: imul r15, rsi
    r15 = v6878;

    // 0x18041c294: or r10, rcx
    r10 = t179;

    // 0x18041c297: sete r10b
    r10 = t180;

    // 0x18041c29b: and r10b, dil
    r10 = t181;

    // 0x18041c2a8: mov r15, r9
    r15 = v6674;

    // 0x18041c2ab: xor r15, r11
    r15 = t182;

    // 0x18041c2ae: imul r15, r11
    r15 = t183;

    // 0x18041c2b2: mov rcx, r15
    rcx = v6941;

    // 0x18041c2b5: shr rcx, 0x3c
    rcx = t184;

    // 0x18041c2b9: mov r12, r15
    r12 = v6941;

    // 0x18041c2bc: shr r12, 0x20
    r12 = t185;

    // 0x18041c2c0: shr r12, cl
    r12 = t186;

    // 0x18041c2c3: xor r12, r15
    r12 = t187;

    // 0x18041c2c6: imul r12, r11
    r12 = t188;

    // 0x18041c2ca: xor r12, rax
    r12 = t189;

    // 0x18041c2df: sete sil
    rsi = t190;

    // 0x18041c2e3: movzx ecx, r10b
    rcx = t191;

    // 0x18041c2e7: and esi, ecx
    rsi = t192;

    // 0x18041c2f7: mov r11, r9
    r11 = v6674;

    // 0x18041c2fa: xor r11, r10
    r11 = t193;

    // 0x18041c2fd: imul r11, r10
    r11 = t194;

    // 0x18041c301: mov rcx, r11
    rcx = v7036;

    // 0x18041c304: shr rcx, 0x3c
    rcx = t195;

    // 0x18041c308: mov rdi, r11
    rdi = v7036;

    // 0x18041c30b: shr rdi, 0x20
    rdi = t196;

    // 0x18041c30f: shr rdi, cl
    rdi = t197;

    // 0x18041c312: xor rdi, r11
    rdi = t198;

    // 0x18041c315: imul rdi, r10
    rdi = t199;

    // 0x18041c319: xor rdi, rax
    rdi = t200;

    // 0x18041c323: mov rax, rdi
    rax = v7076;

    // 0x18041c326: sub rax, r13
    rax = t201;

    // 0x18041c329: sub rax, r8
    rax = t202;

    // 0x18041c32c: sub rax, r14
    rax = v7104;

    // 0x18041c32f: sub rax, rbx
    rax = v7112;

    // 0x18041c332: mov r8, rbx
    r8 = v6806;

    // 0x18041c335: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6899;

    // 0x18041c33c: sub rax, rbx
    rax = t203;

    // 0x18041c349: add r13, rax
    r13 = t204;

    // 0x18041c34c: imul r13, rsi
    r13 = t205;

    // 0x18041c350: lea rax, [rbx + r13]
    rax = t206;

    // 0x18041c358: add rdx, rax
    rdx = t207;

    // 0x18041c365: sub r12, rdx
    r12 = t208;

    // 0x18041c372: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x18041c376: mov r11, r15
    r11 = v7187;

    // 0x18041c379: xor r11, rdi
    r11 = t209;

    // 0x18041c37c: imul r11, rdi
    r11 = t210;

    // 0x18041c380: mov rcx, r11
    rcx = v7198;

    // 0x18041c383: shr rcx, 0x3c
    rcx = t211;

    // 0x18041c387: mov r10, r11
    r10 = v7198;

    // 0x18041c38a: shr r10, 0x20
    r10 = t212;

    // 0x18041c38e: shr r10, cl
    r10 = t213;

    // 0x18041c39b: mov rax, r15
    rax = v7187;

    // 0x18041c39e: xor rax, rsi
    rax = t214;

    // 0x18041c3a1: imul rax, rsi
    rax = t215;

    // 0x18041c3a5: mov rcx, rax
    rcx = v7238;

    // 0x18041c3a8: shr rcx, 0x3c
    rcx = t216;

    // 0x18041c3ac: mov rdx, rax
    rdx = v7238;

    // 0x18041c3af: shr rdx, 0x20
    rdx = t217;

    // 0x18041c3b3: shr rdx, cl
    rdx = t218;

    // 0x18041c3b6: xor r10, r11
    r10 = t219;

    // 0x18041c3b9: imul r10, rdi
    r10 = t220;

    // 0x18041c3bd: xor rdx, rax
    rdx = t221;

    // 0x18041c3c0: imul rdx, rsi
    rdx = t222;

    // 0x18041c3c4: xor r10, rdx
    r10 = t223;

    // 0x18041c3d1: xor rax, r10
    rax = t224;

    // 0x18041c3de: mov rdi, r15
    rdi = v7187;

    // 0x18041c3e1: xor rdi, rsi
    rdi = t225;

    // 0x18041c3e4: imul rdi, rsi
    rdi = t226;

    // 0x18041c3e8: mov rcx, rdi
    rcx = v7316;

    // 0x18041c3eb: shr rcx, 0x3c
    rcx = t227;

    // 0x18041c3ef: mov r11, rdi
    r11 = v7316;

    // 0x18041c3f2: shr r11, 0x20
    r11 = t228;

    // 0x18041c3f6: shr r11, cl
    r11 = t229;

    // 0x18041c3f9: xor r11, rdi
    r11 = t230;

    // 0x18041c3fc: imul r11, rsi
    r11 = t231;

    // 0x18041c400: xor r11, rdx
    r11 = t232;

    // 0x18041c40d: xor r10, r11
    r10 = t233;

    // 0x18041c41a: mov rdi, r15
    rdi = v7187;

    // 0x18041c41d: xor rdi, rsi
    rdi = t234;

    // 0x18041c420: imul rdi, rsi
    rdi = t235;

    // 0x18041c424: mov rcx, rdi
    rcx = v7383;

    // 0x18041c427: shr rcx, 0x3c
    rcx = t236;

    // 0x18041c42b: mov r11, rdi
    r11 = v7383;

    // 0x18041c42e: shr r11, 0x20
    r11 = t237;

    // 0x18041c432: shr r11, cl
    r11 = t238;

    // 0x18041c435: or r10, rax
    r10 = t239;

    // 0x18041c438: xor r11, rdi
    r11 = t240;

    // 0x18041c43b: imul r11, rsi
    r11 = t241;

    // 0x18041c43f: xor r11, rdx
    r11 = t242;

    // 0x18041c44c: xor rax, r11
    rax = t243;

    // 0x18041c44f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5180;

    // 0x18041c453: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4357;

    // 0x18041c465: or rax, r10
    rax = t244;

    // 0x18041c472: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5396;

    // 0x18041c476: mov r10, qword ptr [rax + rcx]
    r10 = v5282;

    // 0x18041c47f: sete al
    rax = t245;

    // 0x18041c484: mov r9, rax
    r9 = v7491;

    // 0x18041c491: mov rsi, r15
    rsi = v7187;

    // 0x18041c494: xor rsi, rax
    rsi = t246;

    // 0x18041c497: imul rsi, rax
    rsi = t247;

    // 0x18041c49b: mov rcx, rsi
    rcx = v7511;

    // 0x18041c49e: shr rcx, 0x3c
    rcx = t248;

    // 0x18041c4a2: mov rdi, rsi
    rdi = v7511;

    // 0x18041c4a5: shr rdi, 0x20
    rdi = t249;

    // 0x18041c4a9: shr rdi, cl
    rdi = t250;

    // 0x18041c4ac: xor rdi, rsi
    rdi = t251;

    // 0x18041c4af: imul rdi, rax
    rdi = t252;

    // 0x18041c4b3: xor rdi, rdx
    rdi = t253;

    // 0x18041c4bd: mov rax, rdi
    rax = v7551;

    // 0x18041c4c0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5991;

    // 0x18041c4c4: sub rax, rdx
    rax = t254;

    // 0x18041c4c7: sub rax, qword ptr [rbp - 0xa0]
    rax = t255;

    // 0x18041c4ce: sub rax, r14
    rax = v7581;

    // 0x18041c4d1: sub rax, r8
    rax = v7589;

    // 0x18041c4d4: sub rax, rbx
    rax = t256;

    // 0x18041c4d7: sub rax, r13
    rax = t257;

    // 0x18041c4da: sub rax, r12
    rax = v7613;

    // 0x18041c4e7: add rcx, rax
    rcx = t258;

    // 0x18041c4ea: mov rax, rdx
    rax = v7571;

    // 0x18041c4ed: add rax, qword ptr [rbp - 0x118]
    rax = t259;

    // 0x18041c4f4: add rax, qword ptr [rbp - 0xa8]
    rax = t260;

    // 0x18041c4fb: add rax, r8
    rax = v7649;

    // 0x18041c4fe: add rax, qword ptr [rbp - 0x10]
    rax = t261;

    // 0x18041c502: add rax, r12
    rax = v7665;

    // 0x18041c50d: add rax, rcx
    rax = v7673;

    // 0x18041c514: mov r14, qword ptr [rbp - 0x100]
    r14 = v2966;

    // 0x18041c51b: mov ecx, r14d
    rcx = t262;

    // 0x18041c51e: and ecx, 0xffc00
    rcx = t263;

    // 0x18041c524: mov rdx, r14
    rdx = v7715;

    // 0x18041c527: shr rdx, 0xa
    rdx = t264;

    // 0x18041c535: and rax, rdx
    rax = t265;

    // 0x18041c538: and edx, 0x3ffffc00
    rdx = t266;

    // 0x18041c53e: shr ecx, 0xa
    rcx = t267;

    // 0x18041c541: or rcx, rdx
    rcx = t268;

    // 0x18041c544: or rax, rcx
    rax = t269;

    // 0x18041c547: shl rcx, 0x28
    rcx = t270;

    // 0x18041c54b: mov edx, r14d
    rdx = t271;

    // 0x18041c54e: and edx, 0x3ff
    rdx = t272;

    // 0x18041c554: shl rdx, 0x1e
    rdx = t273;

    // 0x18041c558: or rdx, rcx
    rdx = t274;

    // 0x18041c565: and rsi, rdx
    rsi = t275;

    // 0x18041c568: lea rcx, [r10 + rdx]
    rcx = t276;

    // 0x18041c56c: and rdx, r10
    rdx = t277;

    // 0x18041c56f: mov rdi, rcx
    rdi = v7817;

    // 0x18041c572: sub rcx, rdx
    rcx = t278;

    // 0x18041c57f: and rdi, r8
    rdi = t279;

    // 0x18041c582: shr r10, 0x29
    r10 = t280;

    // 0x18041c586: shr rax, 1
    rax = t281;

    // 0x18041c589: mov edx, r10d
    rdx = t282;

    // 0x18041c58c: and edx, eax
    rdx = t283;

    // 0x18041c591: adc r10d, eax
    r10 = t284;

    // 0x18041c594: and rcx, r8
    rcx = t285;

    // 0x18041c59a: sbb r10d, edx
    r10 = t286;

    // 0x18041c5a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5498;

    // 0x18041c5b4: shl r10, 0x29
    r10 = t287;

    // 0x18041c5b8: or r10, rcx
    r10 = t288;

    // 0x18041c5bb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041c5bf: or rcx, qword ptr [rbp - 0x88]
    rcx = t289;

    // 0x18041c5c6: mov r11, r15
    r11 = v7187;

    // 0x18041c5c9: mov rdx, r15
    rdx = v7187;

    // 0x18041c5cc: sub rdx, r10
    rdx = t290;

    // 0x18041c5cf: mov rax, rdx
    rax = v7951;

    // 0x18041c5d2: mov r8, rdx
    r8 = v7951;

    // 0x18041c5d5: imul rax, rcx
    rax = t291;

    // 0x18041c5d9: mov r15, rcx
    r15 = v7940;

    // 0x18041c5dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5180;

    // 0x18041c5e8: shr r11, cl
    r11 = t292;

    // 0x18041c5eb: mov rcx, r11
    rcx = v7988;

    // 0x18041c5ee: sub rcx, r10
    rcx = t293;

    // 0x18041c5f1: sub rcx, rax
    rcx = t294;

    // 0x18041c5f4: sub r8, rax
    r8 = t295;

    // 0x18041c5f7: add rax, r10
    rax = t296;

    // 0x18041c5fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6382;

    // 0x18041c5fe: or rsi, qword ptr [rbp - 0x40]
    rsi = v6244;

    // 0x18041c602: imul rcx, rsi
    rcx = v8005;

    // 0x18041c606: mov r12, rsi
    r12 = v8031;

    // 0x18041c609: add rax, rcx
    rax = t297;

    // 0x18041c60c: sub r8, rcx
    r8 = t298;

    // 0x18041c60f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7007;

    // 0x18041c613: or rcx, qword ptr [rbp - 0x18]
    rcx = t299;

    // 0x18041c61b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7457;

    // 0x18041c61f: or rsi, r9
    rsi = v7498;

    // 0x18041c626: mov rdi, rcx
    rdi = v8062;

    // 0x18041c629: or rdi, rsi
    rdi = v8100;

    // 0x18041c633: mov r13, qword ptr [rbp - 0x70]
    r13 = v6490;

    // 0x18041c637: mov rcx, r13
    rcx = v8120;

    // 0x18041c63a: or rcx, rdi
    rcx = v8102;

    // 0x18041c641: imul r8, rcx
    r8 = t300;

    // 0x18041c645: add r8, rax
    r8 = t301;

    // 0x18041c65c: mov rdi, rdx
    rdi = v7969;

    // 0x18041c6a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x18041c6a7: add rax, rsi
    rax = t302;

    // 0x18041c6aa: mov r8, rax
    r8 = v8226;

    // 0x18041c6ad: mov r9, r15
    r9 = v7967;

    // 0x18041c6b4: imul r8, r15
    r8 = t303;

    // 0x18041c6b8: mov rcx, r11
    rcx = v7988;

    // 0x18041c6bb: add rcx, rsi
    rcx = t304;

    // 0x18041c6be: sub rcx, r8
    rcx = t305;

    // 0x18041c6c1: imul rcx, r12
    rcx = v8263;

    // 0x18041c6c5: mov r15, rcx
    r15 = v8271;

    // 0x18041c6d0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3031;

    // 0x18041c6d7: xor r14, r11
    r14 = t306;

    // 0x18041c6da: and rbx, r14
    rbx = t307;

    // 0x18041c6dd: shr r14, cl
    r14 = t308;

    // 0x18041c6e0: sub rax, r8
    rax = t309;

    // 0x18041c6e3: sub rax, r15
    rax = t310;

    // 0x18041c6e6: add r14, rsi
    r14 = t311;

    // 0x18041c6e9: sub r14, r8
    r14 = t312;

    // 0x18041c6ec: add r8, rdx
    r8 = t313;

    // 0x18041c6ef: mov rdx, r13
    rdx = v8120;

    // 0x18041c6f2: mov rcx, r13
    rcx = v8120;

    // 0x18041c6f9: sub r14, rcx
    r14 = v8341;

    // 0x18041c6fc: sub r14, r15
    r14 = t314;

    // 0x18041c6ff: add r8, r15
    r8 = t315;

    // 0x18041c702: sub rax, rcx
    rax = v8325;

    // 0x18041c705: add r8, rcx
    r8 = v8381;

    // 0x18041c708: mov r13, qword ptr [rbp - 0x18]
    r13 = v6886;

    // 0x18041c70c: imul r14, r13
    r14 = v8373;

    // 0x18041c710: sub rax, r14
    rax = t316;

    // 0x18041c713: add r8, r14
    r8 = t317;

    // 0x18041c720: add rsi, r8
    rsi = t318;

    // 0x18041c723: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8082;

    // 0x18041c727: mov r14, qword ptr [rbp - 0x60]
    r14 = v7007;

    // 0x18041c72b: or rcx, r14
    rcx = v8439;

    // 0x18041c735: imul rax, rcx
    rax = t319;

    // 0x18041c739: add rsi, rax
    rsi = t320;

    // 0x18041c743: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2953;

    // 0x18041c74a: sub r15, r10
    r15 = t321;

    // 0x18041c74d: mov rax, r15
    rax = v8484;

    // 0x18041c750: imul rax, r9
    rax = t322;

    // 0x18041c754: add r10, rax
    r10 = t323;

    // 0x18041c757: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3355;

    // 0x18041c75e: sub rcx, r10
    rcx = t324;

    // 0x18041c761: mov r9, r12
    r9 = v8042;

    // 0x18041c76b: imul rcx, r12
    rcx = v8508;

    // 0x18041c76f: add rax, rcx
    rax = t325;

    // 0x18041c772: sub r15, rax
    r15 = t326;

    // 0x18041c775: mov rax, r15
    rax = v8541;

    // 0x18041c77c: mov r12, rdx
    r12 = v8357;

    // 0x18041c789: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5180;

    // 0x18041c790: sub rdx, r10
    rdx = t327;

    // 0x18041c793: sub rdx, rcx
    rdx = t328;

    // 0x18041c796: sub rdx, rax
    rdx = v8576;

    // 0x18041c7a3: add rdi, rdx
    rdi = t329;

    // 0x18041c7a6: imul rdi, r13
    rdi = v8594;

    // 0x18041c7aa: lea rdx, [r10 + rcx]
    rdx = t330;

    // 0x18041c7ae: lea r8, [rax + rdi]
    r8 = v8602;

    // 0x18041c7b2: add rdx, r8
    rdx = t331;

    // 0x18041c7b5: sub r15, r8
    r15 = t332;

    // 0x18041c7d2: xor r13, r11
    r13 = t333;

    // 0x18041c7d5: sub r13, r10
    r13 = t334;

    // 0x18041c7d8: sub r13, rcx
    r13 = t335;

    // 0x18041c7db: sub r13, rax
    r13 = v8660;

    // 0x18041c7de: sub r13, rdi
    r13 = t336;

    // 0x18041c7e1: mov rax, r15
    rax = v8618;

    // 0x18041c7e4: mov r11, r14
    r11 = v8439;

    // 0x18041c7e7: imul rax, r14
    rax = t337;

    // 0x18041c7eb: add rdx, rax
    rdx = t338;

    // 0x18041c7ee: sub r13, rax
    r13 = t339;

    // 0x18041c7f1: sub r15, rax
    r15 = t340;

    // 0x18041c7f4: mov r8, qword ptr [rbp - 0x58]
    r8 = v7457;

    // 0x18041c7fc: add rdx, r13
    rdx = v8692;

    // 0x18041c7ff: sub r15, r13
    r15 = v8708;

    // 0x18041c802: mov r14, qword ptr [rbp - 0x38]
    r14 = v7498;

    // 0x18041c80a: add r15, rdx
    r15 = v8722;

    // 0x18041c827: mov rsi, rcx
    rsi = v8754;

    // 0x18041c831: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2966;

    // 0x18041c838: add rdi, rax
    rdi = t341;

    // 0x18041c83b: mov rcx, rdi
    rcx = v8786;

    // 0x18041c83e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t342;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    r10 = t343;

    // 0x18041c848: add r10, rax
    r10 = t344;

    // 0x18041c84b: mov r13, rax
    r13 = v8763;

    // 0x18041c84e: sub r10, rcx
    r10 = t345;

    // 0x18041c851: imul r10, r9
    r10 = v8814;

    // 0x18041c855: sub rdi, rcx
    rdi = t346;

    // 0x18041c858: sub rdi, r10
    rdi = t347;

    // 0x18041c85f: add rbx, r13
    rbx = t348;

    // 0x18041c869: sub rbx, rcx
    rbx = t349;

    // 0x18041c86c: sub rbx, r12
    rbx = v8865;

    // 0x18041c86f: sub rbx, r10
    rbx = t350;

    // 0x18041c872: imul rbx, qword ptr [rbp - 0x18]
    rbx = v8881;

    // 0x18041c877: sub rdi, r12
    rdi = v8834;

    // 0x18041c87a: sub rdi, rbx
    rdi = t351;

    // 0x18041c87d: mov r9, qword ptr [rbp - 0x188]
    r9 = v2979;

    // 0x18041c884: lea rax, [r9 + r13]
    rax = t352;

    // 0x18041c888: sub rax, rcx
    rax = t353;

    // 0x18041c88b: sub rax, r12
    rax = v8913;

    // 0x18041c88e: sub rax, r10
    rax = t354;

    // 0x18041c89e: add rcx, r13
    rcx = t355;

    // 0x18041c8a1: add rcx, r10
    rcx = t356;

    // 0x18041c8a4: add rcx, r12
    rcx = v8955;

    // 0x18041c8a7: mov rdx, rdi
    rdx = v8901;

    // 0x18041c8aa: imul rdx, r11
    rdx = t357;

    // 0x18041c8ae: sub rax, rdx
    rax = t358;

    // 0x18041c8b1: sub rax, rbx
    rax = t359;

    // 0x18041c8b4: add rcx, rbx
    rcx = t360;

    // 0x18041c8b7: sub rdi, rdx
    rdi = t361;

    // 0x18041c8ba: add rcx, rdx
    rcx = t362;

    // 0x18041c8c1: sub rdi, rax
    rdi = v9001;

    // 0x18041c8c4: add rcx, rax
    rcx = v9009;

    // 0x18041c8cb: add rcx, rdi
    rcx = v9029;

    // 0x18041c8ce: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6358;

    // 0x18041c8dc: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041c8e2: mov rdi, r9
    rdi = v8909;

    // 0x18041c8e5: mov r8, qword ptr [rbp - 0x90]
    r8 = v3355;

    // 0x18041c8ec: sub rdi, r8
    rdi = v9062;

    // 0x18041c8ef: mov dl, byte ptr [rbp - 1]
    rdx = t363;

    // 0x18041c905: mov r9, qword ptr [rbp - 0x20]
    r9 = v7696;

    // 0x18041c909: lea rsi, [rsi + r9 + 0x5ce92]
    rsi = t364;

    // 0x18041c915: mov r14, qword ptr [rbp - 0x178]
    r14 = v2673;

    // 0x18041c91f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8146;

    // 0x18041c92a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8463;

    // 0x18041c940: setne cl
    rcx = t365;

    // 0x18041c943: or cl, dl
    rcx = t365;

    // 0x18041c945: and cl, al
    rcx = t366;

    // 0x18041c94b: mov rax, r15
    rax = v9184;

    // 0x18041c94e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8124;

    // 0x18041c952: or rax, rdx
    rax = v9188;

    // 0x18041c955: imul rax, rdi
    rax = t367;

    // 0x18041c959: add rax, r8
    rax = v9197;

    // 0x18041c963: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2818;

    // 0x18041c96a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2992;

    // 0x18041c96e: sub r8, rdi
    r8 = t368;

    // 0x18041c971: mov rax, qword ptr [rbp - 0x10]
    rax = v7967;

    // 0x18041c975: imul rax, r8
    rax = t369;

    // 0x18041c979: sub r8, rax
    r8 = t370;

    // 0x18041c97c: add rax, rdi
    rax = t371;

    // 0x18041c97f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4106;

    // 0x18041c986: sub rcx, rax
    rcx = t372;

    // 0x18041c989: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8042;

    // 0x18041c990: imul rcx, rbx
    rcx = v9256;

    // 0x18041c994: add rax, rcx
    rax = t373;

    // 0x18041c997: sub r8, rcx
    r8 = t374;

    // 0x18041c99a: imul r8, rdx
    r8 = t375;

    // 0x18041c9a8: mov r9, rdi
    r9 = v9220;

    // 0x18041c9ab: xor r9, rsi
    r9 = t376;

    // 0x18041c9ae: imul r9, rsi
    r9 = t377;

    // 0x18041c9b2: mov rcx, r9
    rcx = v9301;

    // 0x18041c9b5: shr rcx, 0x3c
    rcx = t378;

    // 0x18041c9b9: mov rdx, r9
    rdx = v9301;

    // 0x18041c9bc: shr rdx, 0x20
    rdx = t379;

    // 0x18041c9c0: shr rdx, cl
    rdx = t380;

    // 0x18041c9c3: add r8, rax
    r8 = t381;

    // 0x18041c9cd: xor rdx, r9
    rdx = t382;

    // 0x18041c9d0: imul rdx, rsi
    rdx = t383;

    // 0x18041c9de: mov rsi, rdi
    rsi = v9220;

    // 0x18041c9e1: xor rsi, rax
    rsi = t384;

    // 0x18041c9e4: imul rsi, rax
    rsi = t385;

    // 0x18041c9e8: mov rcx, rsi
    rcx = v9371;

    // 0x18041c9eb: shr rcx, 0x3c
    rcx = t386;

    // 0x18041c9ef: mov r12, rsi
    r12 = v9371;

    // 0x18041c9f2: shr r12, 0x20
    r12 = t387;

    // 0x18041c9f6: shr r12, cl
    r12 = t388;

    // 0x18041c9f9: xor r12, rsi
    r12 = t389;

    // 0x18041c9fc: imul r12, rax
    r12 = t390;

    // 0x18041ca00: xor r12, rdx
    r12 = t391;

    // 0x18041ca0d: xor rax, r12
    rax = t392;

    // 0x18041ca1a: add rsi, rax
    rsi = t393;

    // 0x18041ca1d: mov r9, rsi
    r9 = v9429;

    // 0x18041ca2a: and r9, rax
    r9 = t394;

    // 0x18041ca2d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2831;

    // 0x18041ca34: lea r10, [rsi + r8]
    r10 = t395;

    // 0x18041ca38: and r10, rax
    r10 = t396;

    // 0x18041ca3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5916;

    // 0x18041ca3f: imul rcx, r8
    rcx = t397;

    // 0x18041ca4d: imul rax, rcx
    rax = t398;

    // 0x18041ca5b: imul rcx, r11
    rcx = t399;

    // 0x18041ca5f: add rcx, r8
    rcx = t400;

    // 0x18041ca62: mov rdi, rax
    rdi = v9467;

    // 0x18041ca65: sub rdi, r8
    rdi = t401;

    // 0x18041ca68: mov rdx, r8
    rdx = v9448;

    // 0x18041ca6f: shr rsi, 0x29
    rsi = t402;

    // 0x18041ca76: adc esi, edx
    rsi = t403;

    // 0x18041ca78: shl rsi, 0x29
    rsi = t404;

    // 0x18041ca7c: or rsi, r10
    rsi = t405;

    // 0x18041ca83: imul rdx, rsi
    rdx = t406;

    // 0x18041ca87: add rdx, rdi
    rdx = t407;

    // 0x18041ca8a: mov r9, qword ptr [rbp - 0x88]
    r9 = v5332;

    // 0x18041ca91: imul rdx, r9
    rdx = t408;

    // 0x18041ca95: add rcx, rdx
    rcx = t409;

    // 0x18041ca98: sub rax, rdx
    rax = t410;

    // 0x18041ca9f: mov rdx, rbx
    rdx = v9264;

    // 0x18041caa2: mov r11, rbx
    r11 = v9264;

    // 0x18041caa5: imul rdx, rax
    rdx = v9570;

    // 0x18041caa9: add rcx, rdx
    rcx = t411;

    // 0x18041caac: add r8, rax
    r8 = t412;

    // 0x18041caaf: sub r8, rdx
    r8 = t413;

    // 0x18041cab2: sub rax, rdx
    rax = t414;

    // 0x18041cab5: mov r10, qword ptr [rbp - 0x70]
    r10 = v6490;

    // 0x18041cabd: add rcx, r8
    rcx = v9590;

    // 0x18041cac0: sub rax, r8
    rax = v9614;

    // 0x18041cac3: imul rax, qword ptr [rbp - 0xb0]
    rax = t415;

    // 0x18041cacb: add rax, rcx
    rax = t416;

    // 0x18041cace: mov rbx, r14
    rbx = v9107;

    // 0x18041cad8: mov rax, qword ptr [rbp - 0x40]
    rax = v6244;

    // 0x18041cadc: mov r14, qword ptr [rbp - 0x10]
    r14 = v7967;

    // 0x18041cae0: or rax, r14
    rax = t417;

    // 0x18041cae3: or rax, qword ptr [rbp - 0x50]
    rax = t418;

    // 0x18041cae7: mov r8, qword ptr [rbp - 0x48]
    r8 = v8082;

    // 0x18041caeb: or r8, r10
    r8 = v9622;

    // 0x18041caee: or r8, rax
    r8 = v9680;

    // 0x18041caf1: or r8, qword ptr [rbp - 0x80]
    r8 = v9696;

    // 0x18041caf5: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3005;

    // 0x18041cafc: mov rax, qword ptr [rbp - 0xf0]
    rax = v3031;

    // 0x18041cb03: sub rax, rsi
    rax = t419;

    // 0x18041cb06: imul r8, rax
    r8 = t420;

    // 0x18041cb14: mov rax, qword ptr [rbp - 0x68]
    rax = v5180;

    // 0x18041cb23: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3018;

    // 0x18041cb2a: mov rax, rdi
    rax = v9754;

    // 0x18041cb2d: shr rax, cl
    rax = t421;

    // 0x18041cb30: mov rcx, rsi
    rcx = v9710;

    // 0x18041cb33: add r8, rsi
    r8 = t422;

    // 0x18041cb36: sub rcx, rax
    rcx = t423;

    // 0x18041cb39: or r15, r10
    r15 = v9622;

    // 0x18041cb40: sub rdx, rax
    rdx = t424;

    // 0x18041cb43: sub rdx, r15
    rdx = v9794;

    // 0x18041cb50: add rsi, rdx
    rsi = t425;

    // 0x18041cb53: sub rcx, r15
    rcx = v9775;

    // 0x18041cb56: lea rdx, [r15 + rax]
    rdx = v9758;

    // 0x18041cb5a: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9812;

    // 0x18041cb5f: add rdx, rsi
    rdx = t426;

    // 0x18041cb62: sub rcx, rsi
    rcx = t427;

    // 0x18041cb65: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t428;

    // 0x18041cb6d: add rcx, rdx
    rcx = t429;

    // 0x18041cb77: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2953;

    // 0x18041cb7e: mov rsi, rdi
    rsi = v9754;

    // 0x18041cb81: sub rsi, rdx
    rsi = t430;

    // 0x18041cb84: mov rdi, r14
    rdi = v9671;

    // 0x18041cb87: mov rcx, r14
    rcx = v9671;

    // 0x18041cb8a: imul rcx, rsi
    rcx = t431;

    // 0x18041cb8e: add rdx, rcx
    rdx = t432;

    // 0x18041cb91: sub rsi, rcx
    rsi = t433;

    // 0x18041cb94: sub rax, rdx
    rax = t434;

    // 0x18041cb97: mov r14, r11
    r14 = v9584;

    // 0x18041cb9a: imul rax, r11
    rax = v9909;

    // 0x18041cb9e: add rdx, rax
    rdx = t435;

    // 0x18041cba1: sub rsi, rax
    rsi = t436;

    // 0x18041cba4: mov r10, qword ptr [rbp - 0x30]
    r10 = v8124;

    // 0x18041cba8: imul rsi, r10
    rsi = t437;

    // 0x18041cbac: add rsi, rdx
    rsi = t438;

    // 0x18041cbbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4892;

    // 0x18041cbc4: mov r11, qword ptr [rbp - 0x90]
    r11 = v3355;

    // 0x18041cbcb: lea rax, [rdx + r11]
    rax = v9975;

    // 0x18041cbcf: add rdx, qword ptr [rbp - 0x180]
    rdx = t439;

    // 0x18041cbd6: mov rcx, rdi
    rcx = v9885;

    // 0x18041cbd9: mov r15, rdi
    r15 = v9885;

    // 0x18041cbdc: imul rcx, rax
    rcx = t440;

    // 0x18041cbe0: sub rdx, rcx
    rdx = t441;

    // 0x18041cbe3: imul rdx, r14
    rdx = v9997;

    // 0x18041cbe7: sub rax, rcx
    rax = t442;

    // 0x18041cbea: sub rax, rdx
    rax = t443;

    // 0x18041cbed: imul rax, r10
    rax = t444;

    // 0x18041cbf1: add rcx, qword ptr [rbp - 0x108]
    rcx = t445;

    // 0x18041cbf8: add rcx, rdx
    rcx = t446;

    // 0x18041cbfb: add rcx, rax
    rcx = t447;

    // 0x18041cc0f: xor rax, r12
    rax = t448;

    // 0x18041cc1c: mov r8, qword ptr [rbp - 0x110]
    r8 = v3046;

    // 0x18041cc23: mov rcx, r8
    rcx = v10075;

    // 0x18041cc26: imul rcx, rdx
    rcx = t449;

    // 0x18041cc2a: imul rax, rdx
    rax = t450;

    // 0x18041cc2e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8812;

    // 0x18041cc35: add rcx, r10
    rcx = t451;

    // 0x18041cc38: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5916;

    // 0x18041cc3c: imul rdi, rcx
    rdi = t452;

    // 0x18041cc40: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8754;

    // 0x18041cc47: add rdx, rdi
    rdx = t453;

    // 0x18041cc4a: sub rax, rdx
    rax = t454;

    // 0x18041cc4d: mov rsi, rdx
    rsi = v10105;

    // 0x18041cc5a: add rdx, rax
    rdx = t455;

    // 0x18041cc5d: sub r8, rsi
    r8 = t456;

    // 0x18041cc60: imul rdx, r9
    rdx = t457;

    // 0x18041cc64: sub r8, rdx
    r8 = t458;

    // 0x18041cc71: add r8, rax
    r8 = t459;

    // 0x18041cc77: add rsi, r10
    rsi = v10087;

    // 0x18041cc7a: sub rsi, rdi
    rsi = t460;

    // 0x18041cc7d: lea rax, [rdi + rdx]
    rax = t461;

    // 0x18041cc81: sub rsi, rdx
    rsi = t462;

    // 0x18041cc8e: imul rdi, r15
    rdi = t463;

    // 0x18041cc9c: add r10, rdi
    r10 = t464;

    // 0x18041cc9f: mov rdx, r14
    rdx = v9917;

    // 0x18041cca2: imul r10, r14
    r10 = v10199;

    // 0x18041cca6: imul rdx, r8
    rdx = v10155;

    // 0x18041ccaa: sub rcx, rax
    rcx = t465;

    // 0x18041ccad: sub rcx, rdx
    rcx = t466;

    // 0x18041ccb0: mov r12, qword ptr [rbp - 0x70]
    r12 = v6490;

    // 0x18041ccb8: sub rsi, rdx
    rsi = t467;

    // 0x18041ccbb: add rdx, rcx
    rdx = v10213;

    // 0x18041ccbe: sub rsi, rcx
    rsi = v10239;

    // 0x18041ccc1: add r13, rax
    r13 = t468;

    // 0x18041ccc4: sub r8, rdx
    r8 = t469;

    // 0x18041ccc7: add r13, rdx
    r13 = t470;

    // 0x18041ccca: mov rax, qword ptr [rbp - 0x50]
    rax = v8062;

    // 0x18041ccce: imul rax, r8
    rax = t471;

    // 0x18041ccd2: sub rsi, rax
    rsi = t472;

    // 0x18041ccd5: sub r8, rax
    r8 = t473;

    // 0x18041ccd8: add r13, rax
    r13 = t474;

    // 0x18041ccdb: mov r11, qword ptr [rbp - 0x58]
    r11 = v7457;

    // 0x18041cce3: sub r8, rsi
    r8 = v10301;

    // 0x18041cce6: add r13, rsi
    r13 = v10309;

    // 0x18041cce9: mov r14, qword ptr [rbp - 0x38]
    r14 = v7498;

    // 0x18041ccf1: add r13, r8
    r13 = v10331;

    // 0x18041cd05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2792;

    // 0x18041cd0f: add rax, qword ptr [rbp - 0x168]
    rax = t475;

    // 0x18041cd16: mov r8, qword ptr [rbp - 0x60]
    r8 = v7007;

    // 0x18041cd1a: imul rax, r8
    rax = t476;

    // 0x18041cd28: sub rcx, rax
    rcx = t477;

    // 0x18041cd35: add rdx, rax
    rdx = t478;

    // 0x18041cd3c: add rdx, rcx
    rdx = v10402;

    // 0x18041cd46: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5741;

    // 0x18041cd4d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5945;

    // 0x18041cd54: sub rdx, rcx
    rdx = t479;

    // 0x18041cd61: add rax, rdx
    rax = t480;

    // 0x18041cd64: imul rax, r9
    rax = t481;

    // 0x18041cd68: add rax, rcx
    rax = t482;

    // 0x18041cd6b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6559;

    // 0x18041cd72: sub rdx, rax
    rdx = t483;

    // 0x18041cd7f: add rcx, rdx
    rcx = t484;

    // 0x18041cd86: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7551;

    // 0x18041cd8d: sub rdx, rax
    rdx = t485;

    // 0x18041cd90: sub rdx, rcx
    rdx = v10493;

    // 0x18041cd93: mov r9, rdx
    r9 = v10501;

    // 0x18041cda0: add rdx, r9
    rdx = t486;

    // 0x18041cda3: add rax, rsi
    rax = t487;

    // 0x18041cda6: add rax, rcx
    rax = v10521;

    // 0x18041cdb3: add rcx, rax
    rcx = t488;

    // 0x18041cdba: add rcx, rdx
    rcx = v10539;

    // 0x18041cdce: sub rdi, r10
    rdi = t489;

    // 0x18041cdd1: lea rax, [rdi + rdx]
    rax = t490;

    // 0x18041cdd9: sub rdi, rax
    rdi = v10572;

    // 0x18041cde6: add rcx, rdi
    rcx = t491;

    // 0x18041cde9: imul rcx, qword ptr [rbp - 0x18]
    rcx = v10596;

    // 0x18041cdee: sub rdi, rcx
    rdi = t492;

    // 0x18041cdfb: add rsi, rdi
    rsi = t493;

    // 0x18041cdfe: imul rsi, r8
    rsi = t494;

    // 0x18041ce02: sub rdi, rsi
    rdi = t495;

    // 0x18041ce05: mov r9, rsi
    r9 = v10626;

    // 0x18041ce12: add rsi, rdi
    rsi = t496;

    // 0x18041ce19: mov r8, qword ptr [rbp - 0x10]
    r8 = v7967;

    // 0x18041ce1d: imul r8, rdx
    r8 = t497;

    // 0x18041ce21: sub rdi, rsi
    rdi = v10630;

    // 0x18041ce24: add rdi, rdx
    rdi = t498;

    // 0x18041ce2b: add r8, qword ptr [rbp - 0x120]
    r8 = t499;

    // 0x18041ce32: add r8, r10
    r8 = t500;

    // 0x18041ce35: add r8, rax
    r8 = v10688;

    // 0x18041ce38: add r8, rcx
    r8 = t501;

    // 0x18041ce3b: add r8, r9
    r8 = t502;

    // 0x18041ce3e: add r8, rsi
    r8 = v10712;

    // 0x18041ce41: add r8, rdi
    r8 = v10720;

    // 0x18041ce4e: add rax, r8
    rax = t503;

    // 0x18041ce51: add rax, qword ptr [rbp - 0x20]
    rax = t504;

    // 0x18041ce55: mov r12, rbx
    r12 = v9656;

    // 0x18041ce5f: pop rbp
    rbp = v2057;

    // 0x1803df2fe: mov rsp, r12
    rsp = v10754;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9120;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9133;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8744;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9041;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9201;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9330;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9854;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9945;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9767;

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
    rax = v10045;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10345;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019c84d: mov r12, r8
    r12 = v10788;

    // 0x18019c850: mov edi, ecx
    rdi = t505;

    // 0x18019c859: shl r12, 0x2a
    r12 = t506;

    // 0x18019c85d: or r12, rdx
    r12 = t507;

    // 0x18019c86a: mov rdx, r12
    rdx = v10985;

    // 0x18019c86d: imul rdx, rax
    rdx = t508;

    // 0x18019c871: mov rsi, rdx
    rsi = v10996;

    // 0x18019c874: shr rsi, 0x20
    rsi = t509;

    // 0x18019c878: mov rcx, rdx
    rcx = v10996;

    // 0x18019c87b: shr rcx, 0x3c
    rcx = t510;

    // 0x18019c87f: shr rsi, cl
    rsi = t511;

    // 0x18019c882: xor rsi, rdx
    rsi = t512;

    // 0x18019c885: imul rsi, rax
    rsi = t513;

    // 0x18019c889: xor rsi, r12
    rsi = t514;

    // 0x18019c88c: mov ecx, esi
    rcx = t515;

    // 0x18019c88e: shl ecx, 5
    rcx = t516;

    // 0x18019c891: sub ecx, esi
    rcx = t517;

    // 0x18019c893: sub ecx, esi
    rcx = t518;

    // 0x18019c895: xor cl, 0x57
    rcx = t519;

    // 0x18019c898: mov eax, edi
    rax = t505;

    // 0x18019c89a: shr eax, cl
    rax = t520;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    rdx = t521;

    // 0x18019c8ab: xor edx, 0x4142be84
    rdx = t522;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    r8 = t523;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    r8 = t524;

    // 0x18019c8bf: and r8d, eax
    r8 = t525;

    // 0x18019c8c2: mov r9d, eax
    r9 = t520;

    // 0x18019c8c5: and r9d, edx
    r9 = t526;

    // 0x18019c8c8: imul ecx, esi, -0x42
    rcx = t527;

    // 0x18019c8cb: xor cl, 0xf4
    rcx = t528;

    // 0x18019c8ce: mov r10d, edi
    r10 = t505;

    // 0x18019c8d1: shr r10d, cl
    r10 = t529;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    r11 = t530;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    r11 = t531;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    rax = t532;

    // 0x18019c8e8: xor eax, 0x78204004
    rax = t533;

    // 0x18019c8ed: mov ebx, edi
    rbx = t505;

    // 0x18019c8ef: mov ecx, eax
    rcx = t533;

    // 0x18019c8f1: shr ebx, cl
    rbx = t534;

    // 0x18019c8f3: and r11d, r10d
    r11 = t535;

    // 0x18019c8f6: or r11d, r9d
    r11 = t536;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    rcx = t537;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    rcx = t538;

    // 0x18019c905: and ecx, ebx
    rcx = t539;

    // 0x18019c907: or r8d, ecx
    r8 = t540;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    r14 = t541;

    // 0x18019c911: xor r14d, 0x43951ce6
    r14 = t542;

    // 0x18019c918: and r14d, edi
    r14 = t543;

    // 0x18019c91b: imul ecx, esi, 0x6d
    rcx = t544;

    // 0x18019c91e: not cl
    rcx = t545;

    // 0x18019c920: mov r9d, r14d
    r9 = t543;

    // 0x18019c923: shr r9d, cl
    r9 = t546;

    // 0x18019c92b: or r8d, r11d
    r8 = t547;

    // 0x18019c92e: imul ecx, esi, 0x7c
    rcx = t548;

    // 0x18019c931: xor cl, 0xd2
    rcx = t549;

    // 0x18019c934: shr r14d, cl
    r14 = t550;

    // 0x18019c937: or r14d, r8d
    r14 = t551;

    // 0x18019c93a: xor r14d, edx
    r14 = t552;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    rcx = t553;

    // 0x18019c943: xor ecx, 0xb4584c90
    rcx = t554;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    rcx = t555;

    // 0x18019c957: xor ecx, 0x431f71ca
    rcx = t556;

    // 0x18019c961: imul eax, esi, 0x89f94019
    rax = t557;

    // 0x18019c967: xor eax, 0xd01cd741
    rax = t558;

    // 0x18019c979: or r14d, eax
    r14 = t559;

    // 0x18019c9ae: movabs rdi, 0xcf33f9fb56559535
    rdi = 0xcf33f9fb56559535;

    // 0x18019c9d6: imul rax, rsi
    rax = t560;

    // 0x18019c9e1: neg rax
    rax = t561;

    // 0x18019c9e4: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019c9f2: imul rax, rsi
    rax = t562;

    // 0x18019c9fd: neg rax
    rax = t563;

    // 0x18019ca00: mov rbp, qword ptr [rdx + rax]
    rbp = 0x0;

    // 0x18019ca04: imul r9, rsi
    r9 = t564;

    // 0x18019ca14: mov rdx, r9
    rdx = v11452;

    // 0x18019ca17: neg rdx
    rdx = t565;

    // 0x18019ca1a: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x18019ca28: imul rax, rsi
    rax = t566;

    // 0x18019ca36: xor r15, r12
    r15 = t567;

    // 0x18019ca39: xor r15, rax
    r15 = t568;

    // 0x18019ca3c: imul r8, rsi
    r8 = t569;

    // 0x18019ca4c: sub rax, r8
    rax = t570;

    // 0x18019ca4f: mov r8, r15
    r8 = v11496;

    // 0x18019ca52: call rax
    rsp = 0x7fff001fef08;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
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
    *(uint8_t*)0x7fff001fee7f = t578;
    *(uint8_t*)0x7fff001fee7e = t579;
    *(uint8_t*)0x7fff001fee7d = t580;
    *(uint8_t*)0x7fff001fee7c = t581;
    *(uint8_t*)0x7fff001fee7b = t582;
    *(uint8_t*)0x7fff001fee7a = t583;
    *(uint8_t*)0x7fff001fee79 = t584;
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
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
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
    *(uint8_t*)0x7fff001feebf = t592;
    *(uint8_t*)0x7fff001feebe = t593;
    *(uint8_t*)0x7fff001feebd = t594;
    *(uint8_t*)0x7fff001feebc = t595;
    *(uint8_t*)0x7fff001feebb = t596;
    *(uint8_t*)0x7fff001feeba = t597;
    *(uint8_t*)0x7fff001feeb9 = t598;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t599;
    *(uint8_t*)0x7fff001feec6 = t600;
    *(uint8_t*)0x7fff001feec5 = t601;
    *(uint8_t*)0x7fff001feec4 = t602;
    *(uint8_t*)0x7fff001feec3 = t603;
    *(uint8_t*)0x7fff001feec2 = t604;
    *(uint8_t*)0x7fff001feec1 = t605;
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
    *(uint8_t*)0x7fff001feee7 = t606;
    *(uint8_t*)0x7fff001feee6 = t607;
    *(uint8_t*)0x7fff001feee5 = t608;
    *(uint8_t*)0x7fff001feee4 = t609;
    *(uint8_t*)0x7fff001feee3 = t610;
    *(uint8_t*)0x7fff001feee2 = t611;
    *(uint8_t*)0x7fff001feee1 = t612;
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
    *(uint8_t*)0x7fff001feeff = t613;
    *(uint8_t*)0x7fff001feefe = t614;
    *(uint8_t*)0x7fff001feefd = t615;
    *(uint8_t*)0x7fff001feefc = t616;
    *(uint8_t*)0x7fff001feefb = t617;
    *(uint8_t*)0x7fff001feefa = t618;
    *(uint8_t*)0x7fff001feef9 = t619;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t620;
    *(uint8_t*)0x7fff001fef0e = t621;
    *(uint8_t*)0x7fff001fef0d = t622;
    *(uint8_t*)0x7fff001fef0c = t623;
    *(uint8_t*)0x7fff001fef0b = t624;
    *(uint8_t*)0x7fff001fef0a = t625;
    *(uint8_t*)0x7fff001fef09 = t626;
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
    *(uint8_t*)0x7fff001fef37 = t627;
    *(uint8_t*)0x7fff001fef36 = t628;
    *(uint8_t*)0x7fff001fef35 = t629;
    *(uint8_t*)0x7fff001fef34 = t630;
    *(uint8_t*)0x7fff001fef33 = t631;
    *(uint8_t*)0x7fff001fef32 = t632;
    *(uint8_t*)0x7fff001fef31 = t633;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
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
    *(uint8_t*)0x7fff001fef7f = t641;
    *(uint8_t*)0x7fff001fef7e = t642;
    *(uint8_t*)0x7fff001fef7d = t643;
    *(uint8_t*)0x7fff001fef7c = t644;
    *(uint8_t*)0x7fff001fef7b = t645;
    *(uint8_t*)0x7fff001fef7a = t646;
    *(uint8_t*)0x7fff001fef79 = t647;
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
    *(uint8_t*)0x7fff001fefbf = t648;
    *(uint8_t*)0x7fff001fefbe = t649;
    *(uint8_t*)0x7fff001fefbd = t650;
    *(uint8_t*)0x7fff001fefbc = t651;
    *(uint8_t*)0x7fff001fefbb = t652;
    *(uint8_t*)0x7fff001fefba = t653;
    *(uint8_t*)0x7fff001fefb9 = t654;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eef5f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18004fdc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18004fdd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18041b4fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t648;
    *(uint8_t*)0x7fff001fee36 = t649;
    *(uint8_t*)0x7fff001fee35 = t650;
    *(uint8_t*)0x7fff001fee34 = t651;
    *(uint8_t*)0x7fff001fee33 = t652;
    *(uint8_t*)0x7fff001fee32 = t653;
    *(uint8_t*)0x7fff001fee31 = t654;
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
    *(uint8_t*)0x7fff001fedef = t655;
    *(uint8_t*)0x7fff001fedee = t656;
    *(uint8_t*)0x7fff001feded = t657;
    *(uint8_t*)0x7fff001fedec = t658;
    *(uint8_t*)0x7fff001fedeb = t659;
    *(uint8_t*)0x7fff001fedea = t660;
    *(uint8_t*)0x7fff001fede9 = t661;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18041b520: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t662;
    *(uint8_t*)0x7fff001fed66 = t663;
    *(uint8_t*)0x7fff001fed65 = t664;
    *(uint8_t*)0x7fff001fed64 = t665;
    *(uint8_t*)0x7fff001fed63 = t666;
    *(uint8_t*)0x7fff001fed62 = t667;
    *(uint8_t*)0x7fff001fed61 = t668;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x18041b54e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x50a1c90f9f4b3dd1;

    // 0x18041b551: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18041b562: cmp r9, rax
    *(bytes<0>*)<sym> = 0x50a1c90f9f4b3dd2;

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
    *(uint8_t*)0x7fff001fed57 = t669;
    *(uint8_t*)0x7fff001fed56 = t670;
    *(uint8_t*)0x7fff001fed55 = t671;
    *(uint8_t*)0x7fff001fed54 = t672;
    *(uint8_t*)0x7fff001fed53 = t673;
    *(uint8_t*)0x7fff001fed52 = t674;
    *(uint8_t*)0x7fff001fed51 = t675;
    *(uint64_t*)0x7fff001fed50 = v2953;

    // 0x18041b5b7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t676;
    *(uint8_t*)0x7fff001fed36 = t677;
    *(uint8_t*)0x7fff001fed35 = t678;
    *(uint8_t*)0x7fff001fed34 = t679;
    *(uint8_t*)0x7fff001fed33 = t680;
    *(uint8_t*)0x7fff001fed32 = t681;
    *(uint8_t*)0x7fff001fed31 = t682;
    *(uint64_t*)0x7fff001fed30 = v2966;

    // 0x18041b5c6: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t683;
    *(uint8_t*)0x7fff001fecae = t684;
    *(uint8_t*)0x7fff001fecad = t685;
    *(uint8_t*)0x7fff001fecac = t686;
    *(uint8_t*)0x7fff001fecab = t687;
    *(uint8_t*)0x7fff001fecaa = t688;
    *(uint8_t*)0x7fff001feca9 = t689;
    *(uint64_t*)0x7fff001feca8 = v2979;

    // 0x18041b5d5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t690;
    *(uint8_t*)0x7fff001fedbe = t691;
    *(uint8_t*)0x7fff001fedbd = t692;
    *(uint8_t*)0x7fff001fedbc = t693;
    *(uint8_t*)0x7fff001fedbb = t694;
    *(uint8_t*)0x7fff001fedba = t695;
    *(uint8_t*)0x7fff001fedb9 = t696;
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x18041b5e1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t697;
    *(uint8_t*)0x7fff001feca6 = t698;
    *(uint8_t*)0x7fff001feca5 = t699;
    *(uint8_t*)0x7fff001feca4 = t700;
    *(uint8_t*)0x7fff001feca3 = t701;
    *(uint8_t*)0x7fff001feca2 = t702;
    *(uint8_t*)0x7fff001feca1 = t703;
    *(uint64_t*)0x7fff001feca0 = v3005;

    // 0x18041b5f0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t704;
    *(uint8_t*)0x7fff001fed3e = t705;
    *(uint8_t*)0x7fff001fed3d = t706;
    *(uint8_t*)0x7fff001fed3c = t707;
    *(uint8_t*)0x7fff001fed3b = t708;
    *(uint8_t*)0x7fff001fed3a = t709;
    *(uint8_t*)0x7fff001fed39 = t710;
    *(uint64_t*)0x7fff001fed38 = v3018;

    // 0x18041b5ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t711;
    *(uint8_t*)0x7fff001fed46 = t712;
    *(uint8_t*)0x7fff001fed45 = t713;
    *(uint8_t*)0x7fff001fed44 = t714;
    *(uint8_t*)0x7fff001fed43 = t715;
    *(uint8_t*)0x7fff001fed42 = t716;
    *(uint8_t*)0x7fff001fed41 = t717;
    *(uint64_t*)0x7fff001fed40 = v3031;

    // 0x18041b616: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t718;
    *(uint8_t*)0x7fff001fed26 = t719;
    *(uint8_t*)0x7fff001fed25 = t720;
    *(uint8_t*)0x7fff001fed24 = t721;
    *(uint8_t*)0x7fff001fed23 = t722;
    *(uint8_t*)0x7fff001fed22 = t723;
    *(uint8_t*)0x7fff001fed21 = t724;
    *(uint64_t*)0x7fff001fed20 = v3046;

    // 0x18041b627: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed0f = t683;
    *(uint8_t*)0x7fff001fed0e = t684;
    *(uint8_t*)0x7fff001fed0d = t685;
    *(uint8_t*)0x7fff001fed0c = t686;
    *(uint8_t*)0x7fff001fed0b = t687;
    *(uint8_t*)0x7fff001fed0a = t688;
    *(uint8_t*)0x7fff001fed09 = t689;
    *(uint64_t*)0x7fff001fed08 = v2979;

    // 0x18041b65f: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed0f = t690;
    *(uint8_t*)0x7fff001fed0e = t691;
    *(uint8_t*)0x7fff001fed0d = t692;
    *(uint8_t*)0x7fff001fed0c = t693;
    *(uint8_t*)0x7fff001fed0b = t694;
    *(uint8_t*)0x7fff001fed0a = t695;
    *(uint8_t*)0x7fff001fed09 = t696;
    *(uint64_t*)0x7fff001fed08 = v2992;

    // 0x18041b697: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed0f = t711;
    *(uint8_t*)0x7fff001fed0e = t712;
    *(uint8_t*)0x7fff001fed0d = t713;
    *(uint8_t*)0x7fff001fed0c = t714;
    *(uint8_t*)0x7fff001fed0b = t715;
    *(uint8_t*)0x7fff001fed0a = t716;
    *(uint8_t*)0x7fff001fed09 = t717;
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
    *(uint8_t*)0x7fff001fed0f = t655;
    *(uint8_t*)0x7fff001fed0e = t656;
    *(uint8_t*)0x7fff001fed0d = t657;
    *(uint8_t*)0x7fff001fed0c = t658;
    *(uint8_t*)0x7fff001fed0b = t659;
    *(uint8_t*)0x7fff001fed0a = t660;
    *(uint8_t*)0x7fff001fed09 = t661;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18041b80d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x54ccd67411a47021;

    // 0x18041b842: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xeb5097f9d9d8511;

    // 0x18041b855: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xeb5097f9d9d8512;

    // 0x18041b889: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3708;

    // 0x18041b919: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3924;

    // 0x18041b961: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3663;

    // 0x18041b975: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4026;

    // 0x18041b98f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xa1;
    *(uint8_t*)0x7fff001fed2e = 0xc7;
    *(uint8_t*)0x7fff001fed2d = 0xa0;
    *(uint8_t*)0x7fff001fed2c = 0x5;
    *(uint8_t*)0x7fff001fed2b = 0xf1;
    *(uint8_t*)0x7fff001fed2a = 0x1b;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v4055;

    // 0x18041b9b6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t725;
    *(uint8_t*)0x7fff001fecc6 = t726;
    *(uint8_t*)0x7fff001fecc5 = t727;
    *(uint8_t*)0x7fff001fecc4 = t728;
    *(uint8_t*)0x7fff001fecc3 = t729;
    *(uint8_t*)0x7fff001fecc2 = t730;
    *(uint8_t*)0x7fff001fecc1 = t731;
    *(uint64_t*)0x7fff001fecc0 = v4106;

    // 0x18041b9e4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t732;
    *(uint8_t*)0x7fff001fedae = t733;
    *(uint8_t*)0x7fff001fedad = t734;
    *(uint8_t*)0x7fff001fedac = t735;
    *(uint8_t*)0x7fff001fedab = t736;
    *(uint8_t*)0x7fff001fedaa = t737;
    *(uint8_t*)0x7fff001feda9 = t738;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x18041b9f5: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t739;
    *(uint8_t*)0x7fff001fecb6 = t740;
    *(uint8_t*)0x7fff001fecb5 = t741;
    *(uint8_t*)0x7fff001fecb4 = t742;
    *(uint8_t*)0x7fff001fecb3 = t743;
    *(uint8_t*)0x7fff001fecb2 = t744;
    *(uint8_t*)0x7fff001fecb1 = t745;
    *(uint64_t*)0x7fff001fecb0 = v4179;

    // 0x18041ba25: and r11d, eax
    *(bytes<0>*)<sym> = t746;

    // 0x18041ba4e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4294;

    // 0x18041ba55: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4309;

    // 0x18041ba6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf8634635fdb98828;

    // 0x18041ba78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4357;

    // 0x18041bb2a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4561;

    // 0x18041bb37: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x18041bb39: or ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x18041bb3b: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t749;

    // 0x18041bb44: and esi, r8d
    *(bytes<0>*)<sym> = t750;

    // 0x18041bb47: neg ecx
    *(bytes<0>*)<sym> = t751;

    // 0x18041bb49: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x18041bb4c: add edi, 0x3fffff
    *(bytes<0>*)<sym> = t753;

    // 0x18041bb55: and edi, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x18041bb61: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4648;

    // 0x18041bb6c: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4661;

    // 0x18041bb82: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x6;

    // 0x18041bb8a: cmp esi, eax
    *(bytes<0>*)<sym> = t755;

    // 0x18041bb92: cmp edi, esi
    *(bytes<0>*)<sym> = t756;

    // 0x18041bb98: mov esi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x18041bb9a: sub esi, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x18041bba7: shr ecx, 0x17
    *(bytes<0>*)<sym> = t759;

    // 0x18041bbac: mov r14d, edx
    *(bytes<0>*)<sym> = t757;

    // 0x18041bbaf: add r14d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x18041bbb5: and eax, edx
    *(bytes<0>*)<sym> = t761;

    // 0x18041bbb9: cmp esi, r14d
    *(bytes<0>*)<sym> = t762;

    // 0x18041bbc9: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001fed0f = t763;
    *(uint8_t*)0x7fff001fed0e = t764;
    *(uint8_t*)0x7fff001fed0d = t765;
    *(uint8_t*)0x7fff001fed0c = t766;
    *(uint8_t*)0x7fff001fed0b = t767;
    *(uint8_t*)0x7fff001fed0a = t768;
    *(uint8_t*)0x7fff001fed09 = t769;
    *(uint64_t*)0x7fff001fed08 = v4211;

    // 0x18041bbcf: add ecx, r8d
    *(bytes<0>*)<sym> = t770;

    // 0x18041bbd6: and esi, r8d
    *(bytes<0>*)<sym> = t771;

    // 0x18041bbd9: or esi, edx
    *(bytes<0>*)<sym> = t772;

    // 0x18041bbdb: sub eax, esi
    *(bytes<0>*)<sym> = t773;

    // 0x18041bbf8: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x5e;
    *(uint8_t*)0x7fff001fed4e = 0x38;
    *(uint8_t*)0x7fff001fed4d = 0x5f;
    *(uint8_t*)0x7fff001fed4c = 0xfa;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x75;
    *(uint64_t*)0x7fff001fed48 = v4892;

    // 0x18041bc09: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4272;

    // 0x18041bc29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t774;
    *(uint8_t*)0x7fff001fedb6 = t775;
    *(uint8_t*)0x7fff001fedb5 = t776;
    *(uint8_t*)0x7fff001fedb4 = t777;
    *(uint8_t*)0x7fff001fedb3 = t778;
    *(uint8_t*)0x7fff001fedb2 = t779;
    *(uint8_t*)0x7fff001fedb1 = t780;
    *(uint64_t*)0x7fff001fedb0 = v4972;

    // 0x18041bd3a: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001fed0f = t781;
    *(uint8_t*)0x7fff001fed0e = t782;
    *(uint8_t*)0x7fff001fed0d = t783;
    *(uint8_t*)0x7fff001fed0c = t784;
    *(uint8_t*)0x7fff001fed0b = t785;
    *(uint8_t*)0x7fff001fed0a = t786;
    *(uint8_t*)0x7fff001fed09 = t787;
    *(uint64_t*)0x7fff001fed08 = v4258;

    // 0x18041bd4d: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001fed0f = t788;
    *(uint8_t*)0x7fff001fed0e = t789;
    *(uint8_t*)0x7fff001fed0d = t790;
    *(uint8_t*)0x7fff001fed0c = t791;
    *(uint8_t*)0x7fff001fed0b = t792;
    *(uint8_t*)0x7fff001fed0a = t793;
    *(uint8_t*)0x7fff001fed09 = t794;
    *(uint64_t*)0x7fff001fed08 = v5282;

    // 0x18041bd65: cmp r14, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x18041bd70: and ecx, edx
    *(bytes<0>*)<sym> = t796;

    // 0x18041bd79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t797;
    *(uint8_t*)0x7fff001fedae = t798;
    *(uint8_t*)0x7fff001fedad = t799;
    *(uint8_t*)0x7fff001fedac = t800;
    *(uint8_t*)0x7fff001fedab = t801;
    *(uint8_t*)0x7fff001fedaa = t802;
    *(uint8_t*)0x7fff001feda9 = t803;
    *(uint64_t*)0x7fff001feda8 = v5332;

    // 0x18041bd9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t804;
    *(uint8_t*)0x7fff001fedfe = t805;
    *(uint8_t*)0x7fff001fedfd = t806;
    *(uint8_t*)0x7fff001fedfc = t807;
    *(uint8_t*)0x7fff001fedfb = t808;
    *(uint8_t*)0x7fff001fedfa = t809;
    *(uint8_t*)0x7fff001fedf9 = t810;
    *(uint64_t*)0x7fff001fedf8 = v5396;

    // 0x18041bdfc: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5498;

    // 0x18041bebe: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x120089;

    // 0x18041bec7: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t811;
    *(uint8_t*)0x7fff001fed6e = t812;
    *(uint8_t*)0x7fff001fed6d = t813;
    *(uint8_t*)0x7fff001fed6c = t814;
    *(uint8_t*)0x7fff001fed6b = t815;
    *(uint8_t*)0x7fff001fed6a = t816;
    *(uint8_t*)0x7fff001fed69 = t817;
    *(uint64_t*)0x7fff001fed68 = v5741;

    // 0x18041bf19: mov dword ptr [rsi + rcx], ebx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x6;
    *(uint32_t*)0x0 = 0x6;

    // 0x18041bf32: cmp r11, rcx
    *(bytes<0>*)<sym> = t818;

    // 0x18041bf5d: and ebx, eax
    *(bytes<0>*)<sym> = t819;

    // 0x18041bf5f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x18041bf6d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t827;
    *(uint8_t*)0x7fff001fed76 = t828;
    *(uint8_t*)0x7fff001fed75 = t829;
    *(uint8_t*)0x7fff001fed74 = t830;
    *(uint8_t*)0x7fff001fed73 = t831;
    *(uint8_t*)0x7fff001fed72 = t832;
    *(uint8_t*)0x7fff001fed71 = t833;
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
    *(uint8_t*)0x7fff001fedcf = 0x88;
    *(uint8_t*)0x7fff001fedce = 0x59;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0xcf;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0x23;
    *(uint8_t*)0x7fff001fedc9 = 0x28;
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
    *(uint8_t*)0x7fff001ff02f = t834;
    *(uint8_t*)0x7fff001ff02e = t835;
    *(uint8_t*)0x7fff001ff02d = t836;
    *(uint8_t*)0x7fff001ff02c = t837;
    *(uint8_t*)0x7fff001ff02b = t838;
    *(uint8_t*)0x7fff001ff02a = t839;
    *(uint8_t*)0x7fff001ff029 = t840;
    *(uint64_t*)0x7fff001ff028 = v6318;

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
    *(uint8_t*)0x7fff001fed8f = t841;
    *(uint8_t*)0x7fff001fed8e = t842;
    *(uint8_t*)0x7fff001fed8d = t843;
    *(uint8_t*)0x7fff001fed8c = t844;
    *(uint8_t*)0x7fff001fed8b = t845;
    *(uint8_t*)0x7fff001fed8a = t846;
    *(uint8_t*)0x7fff001fed89 = t847;
    *(uint64_t*)0x7fff001fed88 = v6821;

    // 0x18041c263: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t848;
    *(uint8_t*)0x7fff001fed96 = t849;
    *(uint8_t*)0x7fff001fed95 = t850;
    *(uint8_t*)0x7fff001fed94 = t851;
    *(uint8_t*)0x7fff001fed93 = t852;
    *(uint8_t*)0x7fff001fed92 = t853;
    *(uint8_t*)0x7fff001fed91 = t854;
    *(uint64_t*)0x7fff001fed90 = v6468;

    // 0x18041c26d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t855;
    *(uint8_t*)0x7fff001fee16 = t856;
    *(uint8_t*)0x7fff001fee15 = t857;
    *(uint8_t*)0x7fff001fee14 = t858;
    *(uint8_t*)0x7fff001fee13 = t859;
    *(uint8_t*)0x7fff001fee12 = t860;
    *(uint8_t*)0x7fff001fee11 = t861;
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
    *(uint8_t*)0x7fff001fed9f = t862;
    *(uint8_t*)0x7fff001fed9e = t863;
    *(uint8_t*)0x7fff001fed9d = t864;
    *(uint8_t*)0x7fff001fed9c = t865;
    *(uint8_t*)0x7fff001fed9b = t866;
    *(uint8_t*)0x7fff001fed9a = t867;
    *(uint8_t*)0x7fff001fed99 = t868;
    *(uint64_t*)0x7fff001fed98 = v6899;

    // 0x18041c2d7: cmp r12, rcx
    *(bytes<0>*)<sym> = t869;

    // 0x18041c2e3: movzx ecx, r10b
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x18041c2e7: and esi, ecx
    *(bytes<0>*)<sym> = t872;

    // 0x18041c2e9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t873;
    *(uint8_t*)0x7fff001fedd6 = t874;
    *(uint8_t*)0x7fff001fedd5 = t875;
    *(uint8_t*)0x7fff001fedd4 = t876;
    *(uint8_t*)0x7fff001fedd3 = t877;
    *(uint8_t*)0x7fff001fedd2 = t878;
    *(uint8_t*)0x7fff001fedd1 = t879;
    *(uint64_t*)0x7fff001fedd0 = v7007;

    // 0x18041c31c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t880;
    *(uint8_t*)0x7fff001fecce = t881;
    *(uint8_t*)0x7fff001feccd = t882;
    *(uint8_t*)0x7fff001feccc = t883;
    *(uint8_t*)0x7fff001feccb = t884;
    *(uint8_t*)0x7fff001fecca = t885;
    *(uint8_t*)0x7fff001fecc9 = t886;
    *(uint64_t*)0x7fff001fecc8 = v7076;

    // 0x18041c354: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t887;
    *(uint8_t*)0x7fff001fee26 = t888;
    *(uint8_t*)0x7fff001fee25 = t889;
    *(uint8_t*)0x7fff001fee24 = t890;
    *(uint8_t*)0x7fff001fee23 = t891;
    *(uint8_t*)0x7fff001fee22 = t892;
    *(uint8_t*)0x7fff001fee21 = t893;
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

    // 0x18041c4b6: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t894;
    *(uint8_t*)0x7fff001fecd6 = t895;
    *(uint8_t*)0x7fff001fecd5 = t896;
    *(uint8_t*)0x7fff001fecd4 = t897;
    *(uint8_t*)0x7fff001fecd3 = t898;
    *(uint8_t*)0x7fff001fecd2 = t899;
    *(uint8_t*)0x7fff001fecd1 = t900;
    *(uint64_t*)0x7fff001fecd0 = v7551;

    // 0x18041c509: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7498;

    // 0x18041c510: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t901;
    *(uint8_t*)0x7fff001fee16 = t902;
    *(uint8_t*)0x7fff001fee15 = t903;
    *(uint8_t*)0x7fff001fee14 = t904;
    *(uint8_t*)0x7fff001fee13 = t905;
    *(uint8_t*)0x7fff001fee12 = t906;
    *(uint8_t*)0x7fff001fee11 = t907;
    *(uint64_t*)0x7fff001fee10 = v7696;

    // 0x18041c51b: mov ecx, r14d
    *(bytes<0>*)<sym> = t908;

    // 0x18041c51e: and ecx, 0xffc00
    *(bytes<0>*)<sym> = t909;

    // 0x18041c538: and edx, 0x3ffffc00
    *(bytes<0>*)<sym> = t910;

    // 0x18041c53e: shr ecx, 0xa
    *(bytes<0>*)<sym> = t911;

    // 0x18041c54b: mov edx, r14d
    *(bytes<0>*)<sym> = t908;

    // 0x18041c54e: and edx, 0x3ff
    *(bytes<0>*)<sym> = t912;

    // 0x18041c589: mov edx, r10d
    *(bytes<0>*)<sym> = t913;

    // 0x18041c58c: and edx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x18041c58e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t915;

    // 0x18041c591: adc r10d, eax
    *(bytes<0>*)<sym> = t916;

    // 0x18041c597: cmp rdi, rcx
    *(bytes<0>*)<sym> = t917;

    // 0x18041c59a: sbb r10d, edx
    *(bytes<0>*)<sym> = t918;

    // 0x18041c5b1: mov dword ptr [rax + rdx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x12;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x89;
    *(uint32_t*)0x7fff001ff020 = 0x120089;

    // 0x18041c617: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t919;
    *(uint8_t*)0x7fff001fede6 = t920;
    *(uint8_t*)0x7fff001fede5 = t921;
    *(uint8_t*)0x7fff001fede4 = t922;
    *(uint8_t*)0x7fff001fede3 = t923;
    *(uint8_t*)0x7fff001fede2 = t924;
    *(uint8_t*)0x7fff001fede1 = t925;
    *(uint64_t*)0x7fff001fede0 = v8062;

    // 0x18041c622: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8082;

    // 0x18041c62c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t926;
    *(uint8_t*)0x7fff001fed86 = t927;
    *(uint8_t*)0x7fff001fed85 = t928;
    *(uint8_t*)0x7fff001fed84 = t929;
    *(uint8_t*)0x7fff001fed83 = t930;
    *(uint8_t*)0x7fff001fed82 = t931;
    *(uint8_t*)0x7fff001fed81 = t932;
    *(uint64_t*)0x7fff001fed80 = v8102;

    // 0x18041c63d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t933;
    *(uint8_t*)0x7fff001fee06 = t934;
    *(uint8_t*)0x7fff001fee05 = t935;
    *(uint8_t*)0x7fff001fee04 = t936;
    *(uint8_t*)0x7fff001fee03 = t937;
    *(uint8_t*)0x7fff001fee02 = t938;
    *(uint8_t*)0x7fff001fee01 = t939;
    *(uint64_t*)0x7fff001fee00 = v8124;

    // 0x18041c648: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t940;
    *(uint8_t*)0x7fff001fecf6 = t941;
    *(uint8_t*)0x7fff001fecf5 = t942;
    *(uint8_t*)0x7fff001fecf4 = t943;
    *(uint8_t*)0x7fff001fecf3 = t944;
    *(uint8_t*)0x7fff001fecf2 = t945;
    *(uint8_t*)0x7fff001fecf1 = t946;
    *(uint64_t*)0x7fff001fecf0 = v8146;

    // 0x18041c6b0: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t947;
    *(uint8_t*)0x7fff001fee26 = t948;
    *(uint8_t*)0x7fff001fee25 = t949;
    *(uint8_t*)0x7fff001fee24 = t950;
    *(uint8_t*)0x7fff001fee23 = t951;
    *(uint8_t*)0x7fff001fee22 = t952;
    *(uint8_t*)0x7fff001fee21 = t953;
    *(uint64_t*)0x7fff001fee20 = v7967;

    // 0x18041c72e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t954;
    *(uint8_t*)0x7fff001fed8e = t955;
    *(uint8_t*)0x7fff001fed8d = t956;
    *(uint8_t*)0x7fff001fed8c = t957;
    *(uint8_t*)0x7fff001fed8b = t877;
    *(uint8_t*)0x7fff001fed8a = t878;
    *(uint8_t*)0x7fff001fed89 = t879;
    *(uint64_t*)0x7fff001fed88 = v8441;

    // 0x18041c73c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t958;
    *(uint8_t*)0x7fff001fecfe = t959;
    *(uint8_t*)0x7fff001fecfd = t960;
    *(uint8_t*)0x7fff001fecfc = t961;
    *(uint8_t*)0x7fff001fecfb = t962;
    *(uint8_t*)0x7fff001fecfa = t963;
    *(uint8_t*)0x7fff001fecf9 = t964;
    *(uint64_t*)0x7fff001fecf8 = v8463;

    // 0x18041c764: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8042;

    // 0x18041c82a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0x2e;
    *(uint8_t*)0x7fff001fed9d = 0x98;
    *(uint8_t*)0x7fff001fed9c = 0x9;
    *(uint8_t*)0x7fff001fed9b = 0xbe;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0x4e;
    *(uint64_t*)0x7fff001fed98 = v8754;

    // 0x18041c843: movzx r10d, word ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x18041c862: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0xe3;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x28;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x54;
    *(uint64_t*)0x7fff001fed90 = v8812;

    // 0x18041c911: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t967;
    *(uint8_t*)0x7fff001fee16 = t968;
    *(uint8_t*)0x7fff001fee15 = t969;
    *(uint8_t*)0x7fff001fee14 = t970;
    *(uint8_t*)0x7fff001fee13 = t971;
    *(uint8_t*)0x7fff001fee12 = t972;
    *(uint8_t*)0x7fff001fee11 = t973;
    *(uint64_t*)0x7fff001fee10 = v9094;

    // 0x18041c91c: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t967;
    *(uint8_t*)0x7fff001fee46 = t968;
    *(uint8_t*)0x7fff001fee45 = t969;
    *(uint8_t*)0x7fff001fee44 = t970;
    *(uint8_t*)0x7fff001fee43 = t971;
    *(uint8_t*)0x7fff001fee42 = t972;
    *(uint8_t*)0x7fff001fee41 = t973;
    *(uint64_t*)0x7fff001fee40 = v9094;

    // 0x18041c926: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t974;
    *(uint8_t*)0x7fff001fee4e = t975;
    *(uint8_t*)0x7fff001fee4d = t976;
    *(uint8_t*)0x7fff001fee4c = t977;
    *(uint8_t*)0x7fff001fee4b = t978;
    *(uint8_t*)0x7fff001fee4a = t979;
    *(uint8_t*)0x7fff001fee49 = t980;
    *(uint64_t*)0x7fff001fee48 = v9120;

    // 0x18041c931: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t981;
    *(uint8_t*)0x7fff001fee7e = t982;
    *(uint8_t*)0x7fff001fee7d = t983;
    *(uint8_t*)0x7fff001fee7c = t984;
    *(uint8_t*)0x7fff001fee7b = t985;
    *(uint8_t*)0x7fff001fee7a = t986;
    *(uint8_t*)0x7fff001fee79 = t987;
    *(uint64_t*)0x7fff001fee78 = v9133;

    // 0x18041c935: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t988;
    *(uint8_t*)0x7fff001feebe = t989;
    *(uint8_t*)0x7fff001feebd = t990;
    *(uint8_t*)0x7fff001feebc = t991;
    *(uint8_t*)0x7fff001feebb = t992;
    *(uint8_t*)0x7fff001feeba = t993;
    *(uint8_t*)0x7fff001feeb9 = t994;
    *(uint64_t*)0x7fff001feeb8 = v8744;

    // 0x18041c939: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t995;
    *(uint8_t*)0x7fff001feec6 = t996;
    *(uint8_t*)0x7fff001feec5 = t997;
    *(uint8_t*)0x7fff001feec4 = t998;
    *(uint8_t*)0x7fff001feec3 = t999;
    *(uint8_t*)0x7fff001feec2 = t1000;
    *(uint8_t*)0x7fff001feec1 = t1001;
    *(uint64_t*)0x7fff001feec0 = v9041;

    // 0x18041c95c: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1002;
    *(uint8_t*)0x7fff001feee6 = t1003;
    *(uint8_t*)0x7fff001feee5 = t1004;
    *(uint8_t*)0x7fff001feee4 = t1005;
    *(uint8_t*)0x7fff001feee3 = t1006;
    *(uint8_t*)0x7fff001feee2 = t1007;
    *(uint8_t*)0x7fff001feee1 = t1008;
    *(uint64_t*)0x7fff001feee0 = v9201;

    // 0x18041c9c6: mov qword ptr [r14 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t1009;
    *(uint8_t*)0x7fff001feefe = t1010;
    *(uint8_t*)0x7fff001feefd = t1011;
    *(uint8_t*)0x7fff001feefc = t1012;
    *(uint8_t*)0x7fff001feefb = t1013;
    *(uint8_t*)0x7fff001feefa = t1014;
    *(uint8_t*)0x7fff001feef9 = t1015;
    *(uint64_t*)0x7fff001feef8 = v9330;

    // 0x18041ca73: cmp r10, r9
    *(bytes<0>*)<sym> = t1016;

    // 0x18041ca76: adc esi, edx
    *(bytes<0>*)<sym> = t1017;

    // 0x18041cad1: mov qword ptr [r14 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t1018;
    *(uint8_t*)0x7fff001fef06 = t1019;
    *(uint8_t*)0x7fff001fef05 = t1020;
    *(uint8_t*)0x7fff001fef04 = t1021;
    *(uint8_t*)0x7fff001fef03 = t1022;
    *(uint8_t*)0x7fff001fef02 = t1023;
    *(uint8_t*)0x7fff001fef01 = t1024;
    *(uint64_t*)0x7fff001fef00 = v9648;

    // 0x18041cb70: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1025;
    *(uint8_t*)0x7fff001fef0e = t1026;
    *(uint8_t*)0x7fff001fef0d = t1027;
    *(uint8_t*)0x7fff001fef0c = t1028;
    *(uint8_t*)0x7fff001fef0b = t1029;
    *(uint8_t*)0x7fff001fef0a = t1030;
    *(uint8_t*)0x7fff001fef09 = t1031;
    *(uint64_t*)0x7fff001fef08 = v9854;

    // 0x18041cbaf: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1032;
    *(uint8_t*)0x7fff001fef36 = t1033;
    *(uint8_t*)0x7fff001fef35 = t1034;
    *(uint8_t*)0x7fff001fef34 = t1035;
    *(uint8_t*)0x7fff001fef33 = t1036;
    *(uint8_t*)0x7fff001fef32 = t1037;
    *(uint8_t*)0x7fff001fef31 = t1038;
    *(uint64_t*)0x7fff001fef30 = v9945;

    // 0x18041cbb6: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1039;
    *(uint8_t*)0x7fff001fef66 = t1040;
    *(uint8_t*)0x7fff001fef65 = t1041;
    *(uint8_t*)0x7fff001fef64 = t1042;
    *(uint8_t*)0x7fff001fef63 = t1043;
    *(uint8_t*)0x7fff001fef62 = t1044;
    *(uint8_t*)0x7fff001fef61 = t1045;
    *(uint64_t*)0x7fff001fef60 = v9767;

    // 0x18041cbfe: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1046;
    *(uint8_t*)0x7fff001fefb6 = t1047;
    *(uint8_t*)0x7fff001fefb5 = t1048;
    *(uint8_t*)0x7fff001fefb4 = t1049;
    *(uint8_t*)0x7fff001fefb3 = t1050;
    *(uint8_t*)0x7fff001fefb2 = t1051;
    *(uint8_t*)0x7fff001fefb1 = t1052;
    *(uint64_t*)0x7fff001fefb0 = v10045;

    // 0x18041ccf4: mov qword ptr [rbx + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t1053;
    *(uint8_t*)0x7fff001fefbe = t1054;
    *(uint8_t*)0x7fff001fefbd = t1055;
    *(uint8_t*)0x7fff001fefbc = t1056;
    *(uint8_t*)0x7fff001fefbb = t1057;
    *(uint8_t*)0x7fff001fefba = t1058;
    *(uint8_t*)0x7fff001fefb9 = t1059;
    *(uint64_t*)0x7fff001fefb8 = v10345;

    // 0x18041cd3f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1060;
    *(uint8_t*)0x7fff001fefde = t1061;
    *(uint8_t*)0x7fff001fefdd = t1062;
    *(uint8_t*)0x7fff001fefdc = t1063;
    *(uint8_t*)0x7fff001fefdb = t1064;
    *(uint8_t*)0x7fff001fefda = t1065;
    *(uint8_t*)0x7fff001fefd9 = t1066;
    *(uint64_t*)0x7fff001fefd8 = v10414;

    // 0x18041cdbd: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1067;
    *(uint8_t*)0x7fff001fefe6 = t1068;
    *(uint8_t*)0x7fff001fefe5 = t1069;
    *(uint8_t*)0x7fff001fefe4 = t1070;
    *(uint8_t*)0x7fff001fefe3 = t1071;
    *(uint8_t*)0x7fff001fefe2 = t1072;
    *(uint8_t*)0x7fff001fefe1 = t1073;
    *(uint64_t*)0x7fff001fefe0 = v10551;

    // 0x1803df301: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803df306;

    // 0x1803df30e: call 0x18019c835
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803df313;

    // 0x18019c835: push r15
    *(uint8_t*)0x7fff001feff7 = t1074;
    *(uint8_t*)0x7fff001feff6 = t1075;
    *(uint8_t*)0x7fff001feff5 = t1076;
    *(uint8_t*)0x7fff001feff4 = t1077;
    *(uint8_t*)0x7fff001feff3 = t1078;
    *(uint8_t*)0x7fff001feff2 = t1079;
    *(uint8_t*)0x7fff001feff1 = t1080;
    *(uint64_t*)0x7fff001feff0 = v10804;

    // 0x18019c837: push r14
    *(uint8_t*)0x7fff001fefef = t1081;
    *(uint8_t*)0x7fff001fefee = t1082;
    *(uint8_t*)0x7fff001fefed = t1083;
    *(uint8_t*)0x7fff001fefec = t1084;
    *(uint8_t*)0x7fff001fefeb = t1085;
    *(uint8_t*)0x7fff001fefea = t1086;
    *(uint8_t*)0x7fff001fefe9 = t1087;
    *(uint64_t*)0x7fff001fefe8 = v10808;

    // 0x18019c839: push r13
    *(uint8_t*)0x7fff001fefe7 = t1088;
    *(uint8_t*)0x7fff001fefe6 = t1089;
    *(uint8_t*)0x7fff001fefe5 = t1090;
    *(uint8_t*)0x7fff001fefe4 = t1091;
    *(uint8_t*)0x7fff001fefe3 = t1092;
    *(uint8_t*)0x7fff001fefe2 = t1093;
    *(uint8_t*)0x7fff001fefe1 = t1094;
    *(uint64_t*)0x7fff001fefe0 = v10828;

    // 0x18019c83b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10818;

    // 0x18019c83d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1095;
    *(uint8_t*)0x7fff001fefd6 = t1096;
    *(uint8_t*)0x7fff001fefd5 = t1097;
    *(uint8_t*)0x7fff001fefd4 = t1098;
    *(uint8_t*)0x7fff001fefd3 = t1099;
    *(uint8_t*)0x7fff001fefd2 = t1100;
    *(uint8_t*)0x7fff001fefd1 = t1101;
    *(uint64_t*)0x7fff001fefd0 = v10824;

    // 0x18019c83e: push rdi
    *(uint8_t*)0x7fff001fefcf = t1102;
    *(uint8_t*)0x7fff001fefce = t1103;
    *(uint8_t*)0x7fff001fefcd = t1104;
    *(uint8_t*)0x7fff001fefcc = t1105;
    *(uint8_t*)0x7fff001fefcb = t1106;
    *(uint8_t*)0x7fff001fefca = t1107;
    *(uint8_t*)0x7fff001fefc9 = t1108;
    *(uint64_t*)0x7fff001fefc8 = v10782;

    // 0x18019c83f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1109;
    *(uint8_t*)0x7fff001fefc6 = t1110;
    *(uint8_t*)0x7fff001fefc5 = t1111;
    *(uint8_t*)0x7fff001fefc4 = t1112;
    *(uint8_t*)0x7fff001fefc3 = t1113;
    *(uint8_t*)0x7fff001fefc2 = t1114;
    *(uint8_t*)0x7fff001fefc1 = t1115;
    *(uint64_t*)0x7fff001fefc0 = v10838;

    // 0x18019c840: push rbx
    *(uint8_t*)0x7fff001fefbf = t1116;
    *(uint8_t*)0x7fff001fefbe = t1117;
    *(uint8_t*)0x7fff001fefbd = t1118;
    *(uint8_t*)0x7fff001fefbc = t1119;
    *(uint8_t*)0x7fff001fefbb = t1120;
    *(uint8_t*)0x7fff001fefba = t1121;
    *(uint8_t*)0x7fff001fefb9 = t1122;
    *(uint64_t*)0x7fff001fefb8 = v10816;

    // 0x18019c848: mov dword ptr [rsp + 0x34], r9d
    *(uint8_t*)0x7fff001fef47 = t1123;
    *(uint8_t*)0x7fff001fef46 = t1124;
    *(uint8_t*)0x7fff001fef45 = t1125;
    *(uint8_t*)0x7fff001fef44 = t1126;
    *(uint32_t*)0x7fff001fef44 = t1127;

    // 0x18019c850: mov edi, ecx
    *(bytes<0>*)<sym> = t1128;

    // 0x18019c88c: mov ecx, esi
    *(bytes<0>*)<sym> = t1129;

    // 0x18019c88e: shl ecx, 5
    *(bytes<0>*)<sym> = t1130;

    // 0x18019c891: sub ecx, esi
    *(bytes<0>*)<sym> = t1131;

    // 0x18019c893: sub ecx, esi
    *(bytes<0>*)<sym> = t1132;

    // 0x18019c89a: shr eax, cl
    *(bytes<0>*)<sym> = t1133;

    // 0x18019c89c: mov qword ptr [rsp + 0x50], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    *(bytes<0>*)<sym> = t1134;

    // 0x18019c8ab: xor edx, 0x4142be84
    *(bytes<0>*)<sym> = t1135;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    *(bytes<0>*)<sym> = t1136;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    *(bytes<0>*)<sym> = t1137;

    // 0x18019c8bf: and r8d, eax
    *(bytes<0>*)<sym> = t1138;

    // 0x18019c8c5: and r9d, edx
    *(bytes<0>*)<sym> = t1139;

    // 0x18019c8c8: imul ecx, esi, -0x42
    *(bytes<0>*)<sym> = t1140;

    // 0x18019c8d1: shr r10d, cl
    *(bytes<0>*)<sym> = t1141;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    *(bytes<0>*)<sym> = t1142;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    *(bytes<0>*)<sym> = t1143;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    *(bytes<0>*)<sym> = t1144;

    // 0x18019c8e8: xor eax, 0x78204004
    *(bytes<0>*)<sym> = t1145;

    // 0x18019c8f1: shr ebx, cl
    *(bytes<0>*)<sym> = t1146;

    // 0x18019c8f3: and r11d, r10d
    *(bytes<0>*)<sym> = t1147;

    // 0x18019c8f6: or r11d, r9d
    *(bytes<0>*)<sym> = t1148;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    *(bytes<0>*)<sym> = t1149;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    *(bytes<0>*)<sym> = t1150;

    // 0x18019c905: and ecx, ebx
    *(bytes<0>*)<sym> = t1151;

    // 0x18019c907: or r8d, ecx
    *(bytes<0>*)<sym> = t1152;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    *(bytes<0>*)<sym> = t1153;

    // 0x18019c911: xor r14d, 0x43951ce6
    *(bytes<0>*)<sym> = t1154;

    // 0x18019c918: and r14d, edi
    *(bytes<0>*)<sym> = t1155;

    // 0x18019c91b: imul ecx, esi, 0x6d
    *(bytes<0>*)<sym> = t1156;

    // 0x18019c923: shr r9d, cl
    *(bytes<0>*)<sym> = t1157;

    // 0x18019c926: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef3b = t1158;
    *(uint8_t*)0x7fff001fef3a = t1159;
    *(uint8_t*)0x7fff001fef39 = t1160;
    *(uint32_t*)0x7fff001fef38 = v11279;

    // 0x18019c92b: or r8d, r11d
    *(bytes<0>*)<sym> = t1161;

    // 0x18019c92e: imul ecx, esi, 0x7c
    *(bytes<0>*)<sym> = t1162;

    // 0x18019c934: shr r14d, cl
    *(bytes<0>*)<sym> = t1163;

    // 0x18019c937: or r14d, r8d
    *(bytes<0>*)<sym> = t1164;

    // 0x18019c93a: xor r14d, edx
    *(bytes<0>*)<sym> = t1165;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    *(bytes<0>*)<sym> = t1166;

    // 0x18019c943: xor ecx, 0xb4584c90
    *(bytes<0>*)<sym> = t1167;

    // 0x18019c949: mov dword ptr [rsp + 0x30], edi
    *(uint8_t*)0x7fff001fef43 = t1168;
    *(uint8_t*)0x7fff001fef42 = t1169;
    *(uint8_t*)0x7fff001fef41 = t1170;
    *(uint32_t*)0x7fff001fef40 = v10973;

    // 0x18019c94d: test edi, ecx
    *(bytes<0>*)<sym> = t1171;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    *(bytes<0>*)<sym> = t1172;

    // 0x18019c957: xor ecx, 0x431f71ca
    *(bytes<0>*)<sym> = t1173;

    // 0x18019c95d: test ebp, ecx
    *(bytes<0>*)<sym> = t1174;

    // 0x18019c961: imul eax, esi, 0x89f94019
    *(bytes<0>*)<sym> = t1175;

    // 0x18019c967: xor eax, 0xd01cd741
    *(bytes<0>*)<sym> = t1176;

    // 0x18019c979: or r14d, eax
    *(bytes<0>*)<sym> = t1177;

    // 0x18019ca0f: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t1178;
    *(uint8_t*)0x7fff001fef4e = t1179;
    *(uint8_t*)0x7fff001fef4d = t1180;
    *(uint8_t*)0x7fff001fef4c = t1181;
    *(uint8_t*)0x7fff001fef4b = t1182;
    *(uint8_t*)0x7fff001fef4a = t1183;
    *(uint8_t*)0x7fff001fef49 = t1184;
    *(uint64_t*)0x7fff001fef48 = v11452;

    // 0x18019ca47: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef57 = t1185;
    *(uint8_t*)0x7fff001fef56 = t1186;
    *(uint8_t*)0x7fff001fef55 = t1187;
    *(uint8_t*)0x7fff001fef54 = t1188;
    *(uint8_t*)0x7fff001fef53 = t1189;
    *(uint8_t*)0x7fff001fef52 = t1190;
    *(uint8_t*)0x7fff001fef51 = t1191;
    *(uint64_t*)0x7fff001fef50 = v11503;

    // 0x18019ca52: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0xca;
    *(uint64_t*)0x7fff001fef08 = 0x18019ca54;

    // 0x74da40538c6e7ece: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1192;
    *(uint8_t*)0x74da40538c6e7ece = t1192;

    // 0x74da40538c6e7ed0: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1193;
    *(uint8_t*)0x74da40538c6e7ece = t1193;

    // 0x74da40538c6e7ed2: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1194;
    *(uint8_t*)0x74da40538c6e7ece = t1194;

    // 0x74da40538c6e7ed4: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1195;
    *(uint8_t*)0x74da40538c6e7ece = t1195;

    // 0x74da40538c6e7ed6: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1196;
    *(uint8_t*)0x74da40538c6e7ece = t1196;

    // 0x74da40538c6e7ed8: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1197;
    *(uint8_t*)0x74da40538c6e7ece = t1197;

    // 0x74da40538c6e7eda: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1198;
    *(uint8_t*)0x74da40538c6e7ece = t1198;

    // 0x74da40538c6e7edc: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1199;
    *(uint8_t*)0x74da40538c6e7ece = t1199;

    // 0x74da40538c6e7ede: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1200;
    *(uint8_t*)0x74da40538c6e7ece = t1200;

    // 0x74da40538c6e7ee0: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1201;
    *(uint8_t*)0x74da40538c6e7ece = t1201;

    // 0x74da40538c6e7ee2: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1202;
    *(uint8_t*)0x74da40538c6e7ece = t1202;

    // 0x74da40538c6e7ee4: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1203;
    *(uint8_t*)0x74da40538c6e7ece = t1203;

    // 0x74da40538c6e7ee6: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1204;
    *(uint8_t*)0x74da40538c6e7ece = t1204;

    // 0x74da40538c6e7ee8: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1205;
    *(uint8_t*)0x74da40538c6e7ece = t1205;

    // 0x74da40538c6e7eea: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1206;
    *(uint8_t*)0x74da40538c6e7ece = t1206;

    // 0x74da40538c6e7eec: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1207;
    *(uint8_t*)0x74da40538c6e7ece = t1207;

    // 0x74da40538c6e7eee: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1208;
    *(uint8_t*)0x74da40538c6e7ece = t1208;

    // 0x74da40538c6e7ef0: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1209;
    *(uint8_t*)0x74da40538c6e7ece = t1209;

    // 0x74da40538c6e7ef2: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1210;
    *(uint8_t*)0x74da40538c6e7ece = t1210;

    // 0x74da40538c6e7ef4: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1211;
    *(uint8_t*)0x74da40538c6e7ece = t1211;

    // 0x74da40538c6e7ef6: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1212;
    *(uint8_t*)0x74da40538c6e7ece = t1212;

    // 0x74da40538c6e7ef8: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1213;
    *(uint8_t*)0x74da40538c6e7ece = t1213;

    // 0x74da40538c6e7efa: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1214;
    *(uint8_t*)0x74da40538c6e7ece = t1214;

    // 0x74da40538c6e7efc: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1215;
    *(uint8_t*)0x74da40538c6e7ece = t1215;

    // 0x74da40538c6e7efe: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1216;
    *(uint8_t*)0x74da40538c6e7ece = t1216;

    // 0x74da40538c6e7f00: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1217;
    *(uint8_t*)0x74da40538c6e7ece = t1217;

    // 0x74da40538c6e7f02: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1218;
    *(uint8_t*)0x74da40538c6e7ece = t1218;

    // 0x74da40538c6e7f04: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1219;
    *(uint8_t*)0x74da40538c6e7ece = t1219;

    // 0x74da40538c6e7f06: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1220;
    *(uint8_t*)0x74da40538c6e7ece = t1220;

    // 0x74da40538c6e7f08: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1221;
    *(uint8_t*)0x74da40538c6e7ece = t1221;

    // 0x74da40538c6e7f0a: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1222;
    *(uint8_t*)0x74da40538c6e7ece = t1222;

    // 0x74da40538c6e7f0c: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1223;
    *(uint8_t*)0x74da40538c6e7ece = t1223;

    // 0x74da40538c6e7f0e: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1224;
    *(uint8_t*)0x74da40538c6e7ece = t1224;

    // 0x74da40538c6e7f10: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1225;
    *(uint8_t*)0x74da40538c6e7ece = t1225;

    // 0x74da40538c6e7f12: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1226;
    *(uint8_t*)0x74da40538c6e7ece = t1226;

    // 0x74da40538c6e7f14: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1227;
    *(uint8_t*)0x74da40538c6e7ece = t1227;

    // 0x74da40538c6e7f16: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1228;
    *(uint8_t*)0x74da40538c6e7ece = t1228;

    // 0x74da40538c6e7f18: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1229;
    *(uint8_t*)0x74da40538c6e7ece = t1229;

    // 0x74da40538c6e7f1a: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1230;
    *(uint8_t*)0x74da40538c6e7ece = t1230;

    // 0x74da40538c6e7f1c: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1231;
    *(uint8_t*)0x74da40538c6e7ece = t1231;

    // 0x74da40538c6e7f1e: add byte ptr [rax], al
    *(uint8_t*)0x74da40538c6e7ece = t1232;
    *(uint8_t*)0x74da40538c6e7ece = t1232;
```
