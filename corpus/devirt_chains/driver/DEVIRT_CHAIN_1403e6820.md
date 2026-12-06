# Devirtualized pseudocode — chain driver_1403e6820

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6820` |
| seed | `0x8f58d0dea5743167` |
| insns_emulated | `4000` |
| expected_insns | `1516` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b658` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1406 |
| raw mem_writes | 6380 |
| stmts after lifting | 3022 |
| constant-only writes before fold | 1399 |
| constant-only writes after fold  | 1399 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 796 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x140334558
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b65a
```

## CSE common sub-expressions

```
    t1 = (v3334 ^ v3332)
    t2 = (v3336 * v3332)
    t3 = (v3347 >> 0x3c)
    t4 = (v3356 >> 0x20)
    t5 = (v3358 >> (zext<64>(extract<7:0>(v3349)) & 0x3f))
    t6 = (v3385 ^ v3383)
    t7 = (v3387 * v3383)
    t8 = (v3398 >> 0x3c)
    t9 = (v3407 >> 0x20)
   t10 = (v3409 >> (zext<64>(extract<7:0>(v3400)) & 0x3f))
   t11 = (v3365 ^ v3343)
   t12 = (v3423 * v3332)
   t13 = (v3416 ^ v3394)
   t14 = (v3434 * v3383)
   t15 = (v3447 ^ v3445)
   t16 = (v3460 * v3445)
   t17 = (v3471 >> 0x3c)
   t18 = (v3480 >> 0x20)
   t19 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t20 = (v3166 ^ v3496)
   t21 = (v3498 * v3496)
   t22 = (v3509 >> 0x3c)
   t23 = (v3518 >> 0x20)
   t24 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t25 = (v3489 ^ v3467)
   t26 = (v3534 * v3445)
   t27 = (v3527 ^ v3505)
   t28 = (v3545 * v3496)
   t29 = (v3441 ^ v3430)
   t30 = (v3541 ^ v3430)
   t31 = (v3552 ^ v3430)
   t32 = concat(0x0, ((v3616 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3616 == 1) ? 0x1 : 0x0))
   t34 = (v3633 ^ v3580)
   t35 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t36 = (v3662 ^ v3573)
   t37 = concat(0x0, ((v3676 == 0) ? 0x1 : 0x0))
   t38 = (v3671 | v3642)
   t39 = concat(0x0, ((v3703 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3707)
   t41 = (v3739 * v3741)
   t42 = (v3758 * v3743)
   t43 = (v3777 * v3775)
   t44 = (v3779 + v3760)
   t45 = (v3802 + v3783)
   t46 = (v3952 * v3950)
   t47 = (v3954 + v2936)
   t48 = (v5702 ^ v5700)
   t49 = (v5704 * v5700)
   t50 = (v5715 >> 0x3c)
   t51 = (v5724 >> 0x20)
   t52 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
   t53 = (v5733 ^ v5711)
   t54 = (v5765 * v5700)
   t55 = (v5780 ^ v5776)
   t56 = (v5782 * v5776)
   t57 = (v5793 >> 0x3c)
   t58 = (v5802 >> 0x20)
   t59 = (v5804 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
   t60 = (v5772 ^ v3430)
   t61 = (v5811 ^ v5789)
   t62 = (v5838 * v5776)
   t63 = (v5851 ^ v5849)
   t64 = (v5853 * v5849)
   t65 = (v5864 >> 0x3c)
   t66 = (v5873 >> 0x20)
   t67 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
   t68 = (v5882 ^ v5860)
   t69 = (v5889 * v5849)
   t70 = (v5845 ^ v5896)
   t71 = (v5907 ^ v5900)
   t72 = (v5918 ^ v5916)
   t73 = (v5920 * v5916)
   t74 = (v5931 >> 0x3c)
   t75 = (v5940 >> 0x20)
   t76 = (v5942 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
   t77 = (v5949 ^ v5927)
   t78 = (v5956 * v5916)
   t79 = (v5963 ^ v5896)
   t80 = (v5976 ^ v5974)
   t81 = (v5978 * v5974)
   t82 = (v5989 >> 0x3c)
   t83 = (v5998 >> 0x20)
   t84 = (v6000 >> (zext<64>(extract<7:0>(v5991)) & 0x3f))
   t85 = (v6014 ^ v5967)
   t86 = (v6016 | v5909)
   t87 = (v6007 ^ v5985)
   t88 = (v6030 * v5974)
   t89 = (v6037 ^ v5896)
   t90 = (v6048 ^ v6041)
   t91 = (v6057 + v5825)
   t92 = (v6059 * v3708)
   t93 = (v6095 - v6067)
   t94 = (v6050 | v6023)
   t95 = concat(0x0, ((v6114 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6120)
   t97 = (v6143 ^ v6141)
   t98 = (v6145 * v6141)
   t99 = (v6156 >> 0x3c)
  t100 = (v6165 >> 0x20)
  t101 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
  t102 = (v6174 ^ v6152)
  t103 = (v6181 * v6141)
  t104 = (v6188 ^ v5896)
  t105 = (v6105 + v6067)
  t106 = (v6218 - v6210)
  t107 = (v6228 + v6220)
  t108 = (v6230 * v6128)
  t109 = (v6246 ^ v6242)
  t110 = (v6248 * v6242)
  t111 = (v6259 >> 0x3c)
  t112 = (v6268 >> 0x20)
  t113 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
  t114 = (v6238 + v6210)
  t115 = (v6277 ^ v6255)
  t116 = (v6292 * v6242)
  t117 = (v6305 ^ v6303)
  t118 = (v6309 * v6303)
  t119 = (v6320 >> 0x3c)
  t120 = (v6329 >> 0x20)
  t121 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t122 = (v6338 ^ v6316)
  t123 = (v6345 * v6303)
  t124 = (v6367 - v6284)
  t125 = (v6352 ^ v6299)
  t126 = concat(0x0, ((v6427 == 1) ? 0x1 : 0x0))
  t127 = (v6433 ^ v6431)
  t128 = (v6435 * v6431)
  t129 = (v6446 >> 0x3c)
  t130 = (v6455 >> 0x20)
  t131 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t132 = (v6464 ^ v6442)
  t133 = (v6471 * v6431)
  t134 = (v6478 ^ v6299)
  t135 = concat(0x0, ((v6504 == 1) ? 0x1 : 0x0))
  t136 = (v6510 ^ v6508)
  t137 = (v6514 * v6508)
  t138 = (v6525 >> 0x3c)
  t139 = (v6534 >> 0x20)
  t140 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
  t141 = (v6543 ^ v6521)
  t142 = (v6567 * v6508)
  t143 = (v6574 ^ v6299)
  t144 = concat(0x0, ((v6600 == 1) ? 0x1 : 0x0))
  t145 = (v6619 ^ v6615)
  t146 = (v6621 * v6615)
  t147 = (v6632 >> 0x3c)
  t148 = (v6641 >> 0x20)
  t149 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t150 = (v6650 ^ v6628)
  t151 = (v6674 * v6615)
  t152 = (v6687 ^ v6685)
  t153 = (v6691 * v6685)
  t154 = (v6702 >> 0x3c)
  t155 = (v6711 >> 0x20)
  t156 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t157 = (v6720 ^ v6698)
  t158 = (v6727 * v6685)
  t159 = (v6681 ^ v6734)
  t160 = (v6747 ^ v6745)
  t161 = (v6749 * v6745)
  t162 = (v6760 >> 0x3c)
  t163 = (v6769 >> 0x20)
  t164 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t165 = (v6785 ^ v6738)
  t166 = (v6778 ^ v6756)
  t167 = (v6794 * v6745)
  t168 = (v6801 ^ v6734)
  t169 = (v6812 ^ v6805)
  t170 = (v6814 | v6787)
  t171 = (v6689 ^ v6828)
  t172 = (v6830 * v6828)
  t173 = (v6841 >> 0x3c)
  t174 = (v6850 >> 0x20)
  t175 = (v6852 >> (zext<64>(extract<7:0>(v6843)) & 0x3f))
  t176 = (v6859 ^ v6837)
  t177 = (v6866 * v6828)
  t178 = (v6873 ^ v6734)
  t179 = (v6884 ^ v6877)
  t180 = (v6886 | v6821)
  t181 = concat(0x0, ((v6905 == 0) ? 0x1 : 0x0))
  t182 = (v6952 ^ v6950)
  t183 = (v6954 * v6950)
  t184 = (v6965 >> 0x3c)
  t185 = (v6974 >> 0x20)
  t186 = (v6976 >> (zext<64>(extract<7:0>(v6967)) & 0x3f))
  t187 = (v6983 ^ v6961)
  t188 = (v6990 * v6950)
  t189 = (v6997 ^ v6299)
  t190 = (v7019 - v6284)
  t191 = (v7039 * v6552)
  t192 = (v7047 ^ v7045)
  t193 = (v7049 * v7045)
  t194 = (v7060 >> 0x3c)
  t195 = (v7069 >> 0x20)
  t196 = (v7071 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t197 = (v7085 + v7031)
  t198 = (v7078 ^ v7056)
  t199 = (v7095 * v7045)
  t200 = (v7106 ^ v7108)
  t201 = (v7110 * v7108)
  t202 = (v7121 >> 0x3c)
  t203 = (v7130 >> 0x20)
  t204 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
  t205 = (v7139 ^ v7117)
  t206 = (v7146 * v7108)
  t207 = (v7182 - v7174)
  t208 = (v7102 ^ v7153)
  t209 = concat(0x0, ((v7231 == 1) ? 0x1 : 0x0))
  t210 = (v7242 ^ v7244)
  t211 = (v7246 * v7244)
  t212 = (v7257 >> 0x3c)
  t213 = (v7266 >> 0x20)
  t214 = (v7268 >> (zext<64>(extract<7:0>(v7259)) & 0x3f))
  t215 = (v7275 ^ v7253)
  t216 = (v7282 * v7244)
  t217 = (v7289 ^ v7153)
  t218 = concat(0x0, ((v7322 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7326)
  t220 = (v7336 ^ v7351)
  t221 = (v7353 * v7351)
  t222 = (v7364 >> 0x3c)
  t223 = (v7373 >> 0x20)
  t224 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t225 = (v7382 ^ v7360)
  t226 = (v7406 * v7351)
  t227 = (v7413 ^ v7153)
  t228 = concat(0x0, ((v7432 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7447)
  t230 = (v7462 ^ v7464)
  t231 = (v7466 * v7464)
  t232 = (v7477 >> 0x3c)
  t233 = (v7486 >> 0x20)
  t234 = (v7488 >> (zext<64>(extract<7:0>(v7479)) & 0x3f))
  t235 = (v7495 ^ v7473)
  t236 = (v7502 * v7464)
  t237 = (v7509 ^ v7153)
  t238 = (v7531 - v6284)
  t239 = (v7565 + v7557)
  t240 = (v7174 + v3114)
  t241 = (v7644 * v3708)
  t242 = (v7650 * v7646)
  t243 = (v7646 * v7656)
  t244 = (v7658 + v7614)
  t245 = (v7652 - v7614)
  t246 = (v7699 + v7670)
  t247 = (v7715 * v7722)
  t248 = (v7728 * v7722)
  t249 = (v7722 + v7670)
  t250 = (v7724 + v7670)
  t251 = (v7730 + v7670)
  t252 = (v7760 | v7762)
  t253 = (v7707 * v7764)
  t254 = (v7662 + v7771)
  t255 = (v7734 - v7771)
  t256 = (v7742 - v7771)
  t257 = (v7750 - v7771)
  t258 = (v7962 - v7964)
  t259 = (v7966 * v7974)
  t260 = (v7992 + v7964)
  t261 = (v8015 - v7964)
  t262 = (v8061 * v8063)
  t263 = (v8069 | v7758)
  t264 = (v8096 * v8063)
  t265 = (v8109 * v8103)
  t266 = (v8116 + v8065)
  t267 = (v8103 * v8059)
  t268 = (v8128 + v3958)
  t269 = (v8152 | v3649)
  t270 = (v8161 | v8154)
  t271 = (v8163 | v7764)
  t272 = (v8180 * v8172)
  t273 = (v8191 * v8187)
  t274 = (v8187 * v8197)
  t275 = (v8199 + v8176)
  t276 = (v8246 ^ v8242)
  t277 = (v8248 * v8242)
  t278 = (v8259 >> 0x3c)
  t279 = (v8268 >> 0x20)
  t280 = (v8270 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t281 = (v8277 ^ v8255)
  t282 = (v8244 ^ v8291)
  t283 = (v8293 * v8291)
  t284 = (v8304 >> 0x3c)
  t285 = (v8313 >> 0x20)
  t286 = (v8315 >> (zext<64>(extract<7:0>(v8306)) & 0x3f))
  t287 = (v8284 * v8242)
  t288 = (v8322 ^ v8300)
  t289 = (v8333 * v8291)
  t290 = (v8340 ^ v8329)
  t291 = (v8362 ^ v8344)
  t292 = (v8371 + v8364)
  t293 = (v8234 + v8193)
  t294 = zext<?>(v8412)
  t295 = zext<?>(v8415)
  t296 = (v8441 >> 0x19)
  t297 = concat(0x0, (((~(v8459) & ~(v8463)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v8467)
  t299 = zext<?>(v8476)
  t300 = zext<?>(v8485)
  t301 = (v8477 << 0x19)
  t302 = (v8416 | v8493)
  t303 = (v8373 >> 0x32)
  t304 = zext<?>(v8523)
  t305 = concat(0x0, (((~(v8541) & ~(v8545)) == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((v8561 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v8565)
  t308 = zext<?>(v8573)
  t309 = zext<?>(v8581)
  t310 = (v8590 & v8500)
  t311 = (v8582 << 0x32)
  t312 = (v8592 - v8172)
  t313 = (v8606 + v8599)
  t314 = (v8614 * v8622)
  t315 = (v8624 + v8628)
  t316 = (v8638 + v8628)
  t317 = zext<?>(v8696)
  t318 = zext<?>(v8704)
  t319 = zext<?>(v8711)
  t320 = zext<?>(v8731)
  t321 = zext<?>(v8739)
  t322 = (v8707 >> 0x17)
  t323 = zext<?>(v8772)
  t324 = zext<?>(v8775)
  t325 = concat(0x0, (((~(v8792) & ~(v8796)) == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, (((~(v8809) & ~(v8813)) == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v8834)
  t328 = zext<?>(v8845)
  t329 = zext<?>(v8853)
  t330 = zext<?>(v8862)
  t331 = zext<?>(v8871)
  t332 = (v8863 << 0x17)
  t333 = (v8740 | v8879)
  t334 = (v8893 >> 0x2e)
  t335 = zext<?>(v8911)
  t336 = concat(0x0, (((~(v8928) & ~(v8932)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v8936)
  t338 = concat(0x0, ((v8957 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v8961)
  t340 = zext<?>(v8969)
  t341 = (0xfffffffffffc2c92 + (v8992 + v8994))
  t342 = concat(0x0, (((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v9087)
  t344 = zext<?>(v9096)
  t345 = concat(0x0, ((v9117 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v9121)
  t347 = zext<?>(v9129)
  t348 = zext<?>(v9137)
  t349 = zext<?>(v9148)
  t350 = zext<?>(v9157)
  t351 = zext<?>(v9166)
  t352 = (v9177 & v8886)
  t353 = (v9175 << 0x2e)
  t354 = (v9179 | v9186)
  t355 = (v9200 * v9202)
  t356 = (v9208 * v9204)
  t357 = (v9204 * v9214)
  t358 = (v9210 - v9193)
  t359 = (v9228 * v9235)
  t360 = (v9241 * v9235)
  t361 = (v9220 + v9235)
  t362 = (v9237 + v9220)
  t363 = (v9243 + v9220)
  t364 = (v9216 + v9193)
  t365 = (v9247 * v8076)
  t366 = (v9265 + v9273)
  t367 = (v9249 - v9273)
  t368 = (v9257 - v9273)
  t369 = (v9424 * v6121)
  t370 = (v9432 - v9426)
  t371 = (v9408 + v9454)
  t372 = (v9416 - v9454)
  t373 = zext<?>(v9480)
  t374 = (v9472 + v9481)
  t375 = (v9483 - v9426)
  t376 = (v9552 - v9550)
  t377 = (v9585 * v3743)
  t378 = (v9591 * v9593)
  t379 = (v9587 + v9595)
  t380 = (v9609 * v9593)
  t381 = (v9616 + v3760)
  t382 = (v9620 * v7764)
  t383 = (v9632 ^ v8344)
  t384 = (v9641 * v9634)
  t385 = (v9386 + v9647)
  t386 = (v9643 + v9647)
  t387 = (v9649 - v9628)
  t388 = (v9657 - v9628)
  t389 = (v9693 + v9685)
  t390 = (v9599 + v9628)
  t391 = (v9711 - v9628)
  t392 = (v9780 | v9202)
  t393 = (v9796 - v9193)
  t394 = (v9798 * v9789)
  t395 = (v9810 - v9193)
  t396 = (v9193 + v9806)
  t397 = (v9812 - v9806)
  t398 = (v9861 - v9859)
  t399 = (v9894 - v9896)
  t400 = (v9898 * v7974)
  t401 = (v9906 + v9896)
  t402 = (v9933 + v5818)
  t403 = (v9951 + v6192)
  t404 = zext<?>(v9967)
  t405 = zext<?>(v9970)
  t406 = zext<?>(v9979)
  t407 = zext<?>(v9984)
  t408 = zext<?>(v10040)
  t409 = zext<?>(v10049)
  t410 = (v10072 + v7001)
  t411 = zext<?>(v10097)
  t412 = zext<?>(v10107)
  t413 = zext<?>(v10110)
  t414 = zext<?>(v10125)
  t415 = zext<?>(v10128)
  t416 = zext<?>(v10145)
  t417 = (v9941 >> 0x20)
  t418 = (v9959 >> 0x20)
  t419 = zext<?>(v10212)
  t420 = zext<?>(v10221)
  t421 = zext<?>(v10226)
  t422 = zext<?>(v10257)
  t423 = (v10080 >> 0x20)
  t424 = zext<?>(v10285)
  t425 = zext<?>(v10305)
  t426 = (v10484 + v7513)
  t427 = zext<?>(v10500)
  t428 = zext<?>(v10503)
  t429 = (v10492 >> 0x20)
  t430 = zext<?>(v10545)
  t431 = (v10573 * v10575)
  t432 = (v10581 + v10577)
  t433 = (v10577 - v10591)
  t434 = (v10603 + v10595)
  t435 = (v10605 * v6121)
  t436 = (v10595 - v10613)
  t437 = (v10625 + v10617)
  t438 = (v10575 * v10639)
  t439 = (v10639 + v10645)
  t440 = (v10675 + v10665)
  t441 = (v10641 + v10237)
  t442 = (v10689 + v10591)
  t443 = (v10697 + v10613)
  t444 = (v10729 + v8996)
  t445 = (v10745 + v10737)
  t446 = extract<63:56>(v2048)
  t447 = extract<55:48>(v2048)
  t448 = extract<47:40>(v2048)
  t449 = extract<39:32>(v2048)
  t450 = extract<31:24>(v2048)
  t451 = extract<23:16>(v2048)
  t452 = extract<15:8>(v2048)
  t453 = extract<63:56>(v2050)
  t454 = extract<55:48>(v2050)
  t455 = extract<47:40>(v2050)
  t456 = extract<39:32>(v2050)
  t457 = extract<31:24>(v2050)
  t458 = extract<23:16>(v2050)
  t459 = extract<15:8>(v2050)
  t460 = extract<63:56>(v2054)
  t461 = extract<55:48>(v2054)
  t462 = extract<47:40>(v2054)
  t463 = extract<39:32>(v2054)
  t464 = extract<31:24>(v2054)
  t465 = extract<23:16>(v2054)
  t466 = extract<15:8>(v2054)
  t467 = extract<63:56>(v2058)
  t468 = extract<55:48>(v2058)
  t469 = extract<47:40>(v2058)
  t470 = extract<39:32>(v2058)
  t471 = extract<31:24>(v2058)
  t472 = extract<23:16>(v2058)
  t473 = extract<15:8>(v2058)
  t474 = extract<63:56>(v2056)
  t475 = extract<55:48>(v2056)
  t476 = extract<47:40>(v2056)
  t477 = extract<39:32>(v2056)
  t478 = extract<31:24>(v2056)
  t479 = extract<23:16>(v2056)
  t480 = extract<15:8>(v2056)
  t481 = extract<63:56>(v2051)
  t482 = extract<55:48>(v2051)
  t483 = extract<47:40>(v2051)
  t484 = extract<39:32>(v2051)
  t485 = extract<31:24>(v2051)
  t486 = extract<23:16>(v2051)
  t487 = extract<15:8>(v2051)
  t488 = extract<63:56>(v2053)
  t489 = extract<55:48>(v2053)
  t490 = extract<47:40>(v2053)
  t491 = extract<39:32>(v2053)
  t492 = extract<31:24>(v2053)
  t493 = extract<23:16>(v2053)
  t494 = extract<15:8>(v2053)
  t495 = extract<63:56>(v2055)
  t496 = extract<55:48>(v2055)
  t497 = extract<47:40>(v2055)
  t498 = extract<39:32>(v2055)
  t499 = extract<31:24>(v2055)
  t500 = extract<23:16>(v2055)
  t501 = extract<15:8>(v2055)
  t502 = extract<63:56>(v2057)
  t503 = extract<55:48>(v2057)
  t504 = extract<47:40>(v2057)
  t505 = extract<39:32>(v2057)
  t506 = extract<31:24>(v2057)
  t507 = extract<23:16>(v2057)
  t508 = extract<15:8>(v2057)
  t509 = extract<63:56>(v2403)
  t510 = extract<55:48>(v2403)
  t511 = extract<47:40>(v2403)
  t512 = extract<39:32>(v2403)
  t513 = extract<31:24>(v2403)
  t514 = extract<23:16>(v2403)
  t515 = extract<15:8>(v2403)
  t516 = extract<63:56>(v2059)
  t517 = extract<55:48>(v2059)
  t518 = extract<47:40>(v2059)
  t519 = extract<39:32>(v2059)
  t520 = extract<31:24>(v2059)
  t521 = extract<23:16>(v2059)
  t522 = extract<15:8>(v2059)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v3127)
  t531 = extract<55:48>(v3127)
  t532 = extract<47:40>(v3127)
  t533 = extract<39:32>(v3127)
  t534 = extract<31:24>(v3127)
  t535 = extract<23:16>(v3127)
  t536 = extract<15:8>(v3127)
  t537 = extract<63:56>(v3140)
  t538 = extract<55:48>(v3140)
  t539 = extract<47:40>(v3140)
  t540 = extract<39:32>(v3140)
  t541 = extract<31:24>(v3140)
  t542 = extract<23:16>(v3140)
  t543 = extract<15:8>(v3140)
  t544 = extract<63:56>(v3168)
  t545 = extract<55:48>(v3168)
  t546 = extract<47:40>(v3168)
  t547 = extract<39:32>(v3168)
  t548 = extract<31:24>(v3168)
  t549 = extract<23:16>(v3168)
  t550 = extract<15:8>(v3168)
  t551 = extract<63:56>(v3194)
  t552 = extract<55:48>(v3194)
  t553 = extract<47:40>(v3194)
  t554 = extract<39:32>(v3194)
  t555 = extract<31:24>(v3194)
  t556 = extract<23:16>(v3194)
  t557 = extract<15:8>(v3194)
  t558 = extract<63:56>(v3220)
  t559 = extract<55:48>(v3220)
  t560 = extract<47:40>(v3220)
  t561 = extract<39:32>(v3220)
  t562 = extract<31:24>(v3220)
  t563 = extract<23:16>(v3220)
  t564 = extract<15:8>(v3220)
  t565 = extract<63:56>(v3233)
  t566 = extract<55:48>(v3233)
  t567 = extract<47:40>(v3233)
  t568 = extract<39:32>(v3233)
  t569 = extract<31:24>(v3233)
  t570 = extract<23:16>(v3233)
  t571 = extract<15:8>(v3233)
  t572 = extract<63:56>(v3246)
  t573 = extract<55:48>(v3246)
  t574 = extract<47:40>(v3246)
  t575 = extract<39:32>(v3246)
  t576 = extract<31:24>(v3246)
  t577 = extract<23:16>(v3246)
  t578 = extract<15:8>(v3246)
  t579 = extract<63:56>(v3259)
  t580 = extract<55:48>(v3259)
  t581 = extract<47:40>(v3259)
  t582 = extract<39:32>(v3259)
  t583 = extract<31:24>(v3259)
  t584 = extract<23:16>(v3259)
  t585 = extract<15:8>(v3259)
  t586 = extract<63:56>(v3272)
  t587 = extract<55:48>(v3272)
  t588 = extract<47:40>(v3272)
  t589 = extract<39:32>(v3272)
  t590 = extract<31:24>(v3272)
  t591 = extract<23:16>(v3272)
  t592 = extract<15:8>(v3272)
  t593 = extract<63:56>(v3285)
  t594 = extract<55:48>(v3285)
  t595 = extract<47:40>(v3285)
  t596 = extract<39:32>(v3285)
  t597 = extract<31:24>(v3285)
  t598 = extract<23:16>(v3285)
  t599 = extract<15:8>(v3285)
  t600 = extract<63:56>(v3166)
  t601 = extract<55:48>(v3166)
  t602 = extract<47:40>(v3166)
  t603 = extract<39:32>(v3166)
  t604 = extract<31:24>(v3166)
  t605 = extract<23:16>(v3166)
  t606 = extract<15:8>(v3166)
  t607 = extract<63:56>(v3430)
  t608 = extract<55:48>(v3430)
  t609 = extract<47:40>(v3430)
  t610 = extract<39:32>(v3430)
  t611 = extract<31:24>(v3430)
  t612 = extract<23:16>(v3430)
  t613 = extract<15:8>(v3430)
  t614 = (v3587 - v3594)
  t615 = (extract<31:0>(v3631) & extract<31:0>(v3705))
  t616 = extract<63:56>(v3708)
  t617 = extract<55:48>(v3708)
  t618 = extract<47:40>(v3708)
  t619 = extract<39:32>(v3708)
  t620 = extract<31:24>(v3707)
  t621 = extract<23:16>(v3707)
  t622 = extract<15:8>(v3707)
  t623 = extract<63:56>(v3743)
  t624 = extract<55:48>(v3743)
  t625 = extract<47:40>(v3743)
  t626 = extract<39:32>(v3743)
  t627 = extract<31:24>(v3743)
  t628 = extract<23:16>(v3743)
  t629 = extract<15:8>(v3743)
  t630 = extract<63:56>(v3760)
  t631 = extract<55:48>(v3760)
  t632 = extract<47:40>(v3760)
  t633 = extract<39:32>(v3760)
  t634 = extract<31:24>(v3760)
  t635 = extract<23:16>(v3760)
  t636 = extract<15:8>(v3760)
  t637 = extract<63:56>(v3783)
  t638 = extract<55:48>(v3783)
  t639 = extract<47:40>(v3783)
  t640 = extract<39:32>(v3783)
  t641 = extract<31:24>(v3783)
  t642 = extract<23:16>(v3783)
  t643 = extract<15:8>(v3783)
  t644 = extract<63:56>(v3804)
  t645 = extract<55:48>(v3804)
  t646 = extract<47:40>(v3804)
  t647 = extract<39:32>(v3804)
  t648 = extract<31:24>(v3804)
  t649 = extract<23:16>(v3804)
  t650 = extract<15:8>(v3804)
  t651 = extract<63:56>(v3958)
  t652 = extract<55:48>(v3958)
  t653 = extract<47:40>(v3958)
  t654 = extract<39:32>(v3958)
  t655 = extract<31:24>(v3958)
  t656 = extract<23:16>(v3958)
  t657 = extract<15:8>(v3958)
  t658 = extract<63:56>(v4513)
  t659 = extract<55:48>(v4513)
  t660 = extract<47:40>(v4513)
  t661 = extract<39:32>(v4513)
  t662 = extract<31:24>(v4513)
  t663 = extract<23:16>(v4513)
  t664 = extract<15:8>(v4513)
  t665 = extract<63:56>(v4577)
  t666 = extract<55:48>(v4577)
  t667 = extract<47:40>(v4577)
  t668 = extract<39:32>(v4577)
  t669 = extract<31:24>(v4577)
  t670 = extract<23:16>(v4577)
  t671 = extract<15:8>(v4577)
  t672 = extract<63:56>(v4641)
  t673 = extract<55:48>(v4641)
  t674 = extract<47:40>(v4641)
  t675 = extract<39:32>(v4641)
  t676 = extract<31:24>(v4641)
  t677 = extract<23:16>(v4641)
  t678 = extract<15:8>(v4641)
  t679 = extract<63:56>(v4769)
  t680 = extract<55:48>(v4769)
  t681 = extract<47:40>(v4769)
  t682 = extract<39:32>(v4769)
  t683 = extract<31:24>(v4769)
  t684 = extract<23:16>(v4769)
  t685 = extract<15:8>(v4769)
  t686 = extract<63:56>(v5486)
  t687 = extract<55:48>(v5486)
  t688 = extract<47:40>(v5486)
  t689 = extract<39:32>(v5486)
  t690 = extract<31:24>(v5486)
  t691 = extract<23:16>(v5486)
  t692 = extract<15:8>(v5486)
  t693 = extract<63:56>(v5818)
  t694 = extract<55:48>(v5818)
  t695 = extract<47:40>(v5818)
  t696 = extract<39:32>(v5818)
  t697 = extract<31:24>(v5818)
  t698 = extract<23:16>(v5818)
  t699 = extract<15:8>(v5818)
  t700 = (extract<31:0>(v6118) & 0x1)
  t701 = extract<63:56>(v6121)
  t702 = extract<55:48>(v6121)
  t703 = extract<47:40>(v6121)
  t704 = extract<39:32>(v6121)
  t705 = extract<31:24>(v6120)
  t706 = extract<23:16>(v6120)
  t707 = extract<15:8>(v6120)
  t708 = extract<63:56>(v6192)
  t709 = extract<55:48>(v6192)
  t710 = extract<47:40>(v6192)
  t711 = extract<39:32>(v6192)
  t712 = extract<31:24>(v6192)
  t713 = extract<23:16>(v6192)
  t714 = extract<15:8>(v6192)
  t715 = (v6405 - v6412)
  t716 = (v6482 - v6489)
  t717 = extract<63:56>(v6552)
  t718 = extract<55:48>(v6552)
  t719 = extract<47:40>(v6552)
  t720 = extract<39:32>(v6552)
  t721 = extract<31:24>(v6552)
  t722 = extract<23:16>(v6552)
  t723 = extract<15:8>(v6552)
  t724 = (v6578 - v6585)
  t725 = extract<63:56>(v6659)
  t726 = extract<55:48>(v6659)
  t727 = extract<47:40>(v6659)
  t728 = extract<39:32>(v6659)
  t729 = extract<31:24>(v6659)
  t730 = extract<23:16>(v6659)
  t731 = extract<15:8>(v6659)
  t732 = extract<63:56>(v7001)
  t733 = extract<55:48>(v7001)
  t734 = extract<47:40>(v7001)
  t735 = extract<39:32>(v7001)
  t736 = extract<31:24>(v7001)
  t737 = extract<23:16>(v7001)
  t738 = extract<15:8>(v7001)
  t739 = (v7209 - v7216)
  t740 = ((v7231 == 1) ? 0x1 : 0x0)
  t741 = extract<31:0>(v7233)
  t742 = (v7300 - v7307)
  t743 = extract<31:0>(v7324)
  t744 = ((v7322 == 1) ? 0x1 : 0x0)
  t745 = extract<63:56>(v7041)
  t746 = extract<55:48>(v7041)
  t747 = extract<47:40>(v7041)
  t748 = extract<39:32>(v7041)
  t749 = extract<31:24>(v7041)
  t750 = extract<23:16>(v7041)
  t751 = extract<15:8>(v7041)
  t752 = (v7417 - v7424)
  t753 = extract<31:0>(v7436)
  t754 = (v7326 & extract<31:0>(v7436))
  t755 = extract<63:56>(v7513)
  t756 = extract<55:48>(v7513)
  t757 = extract<47:40>(v7513)
  t758 = extract<39:32>(v7513)
  t759 = extract<31:24>(v7513)
  t760 = extract<23:16>(v7513)
  t761 = extract<15:8>(v7513)
  t762 = extract<63:56>(v7625)
  t763 = extract<55:48>(v7625)
  t764 = extract<47:40>(v7625)
  t765 = extract<39:32>(v7625)
  t766 = extract<31:24>(v7625)
  t767 = extract<23:16>(v7625)
  t768 = extract<15:8>(v7625)
  t769 = extract<63:56>(v7876)
  t770 = extract<55:48>(v7876)
  t771 = extract<47:40>(v7876)
  t772 = extract<39:32>(v7876)
  t773 = extract<31:24>(v7876)
  t774 = extract<23:16>(v7876)
  t775 = extract<15:8>(v7876)
  t776 = extract<63:56>(v7764)
  t777 = extract<55:48>(v7764)
  t778 = extract<47:40>(v7764)
  t779 = extract<39:32>(v7764)
  t780 = extract<31:24>(v7764)
  t781 = extract<23:16>(v7764)
  t782 = extract<15:8>(v7764)
  t783 = extract<63:56>(v7974)
  t784 = extract<55:48>(v7974)
  t785 = extract<47:40>(v7974)
  t786 = extract<39:32>(v7974)
  t787 = extract<31:24>(v7974)
  t788 = extract<23:16>(v7974)
  t789 = extract<15:8>(v7974)
  t790 = extract<63:56>(v7996)
  t791 = extract<55:48>(v7996)
  t792 = extract<47:40>(v7996)
  t793 = extract<39:32>(v7996)
  t794 = extract<31:24>(v7996)
  t795 = extract<23:16>(v7996)
  t796 = extract<15:8>(v7996)
  t797 = extract<63:56>(v8040)
  t798 = extract<55:48>(v8040)
  t799 = extract<47:40>(v8040)
  t800 = extract<39:32>(v8040)
  t801 = extract<31:24>(v8040)
  t802 = extract<23:16>(v8040)
  t803 = extract<15:8>(v8040)
  t804 = extract<63:56>(v8076)
  t805 = extract<55:48>(v8076)
  t806 = extract<47:40>(v8076)
  t807 = extract<39:32>(v8076)
  t808 = extract<31:24>(v8076)
  t809 = extract<23:16>(v8076)
  t810 = extract<15:8>(v8076)
  t811 = extract<63:56>(v8344)
  t812 = extract<55:48>(v8344)
  t813 = extract<47:40>(v8344)
  t814 = extract<39:32>(v8344)
  t815 = extract<31:24>(v8344)
  t816 = extract<23:16>(v8344)
  t817 = extract<15:8>(v8344)
  t818 = extract<31:0>((v8373 + v8172))
  t819 = (v8412 & 0x1ffffff)
  t820 = (0x1ff000 - v8415)
  t821 = (extract<31:0>(v8443) + extract<31:0>(v8465))
  t822 = (0x3fff80 + v8467)
  t823 = (0x1ffffff & v8476)
  t824 = extract<31:0>(v8516)
  t825 = (0x3fff80 - v8485)
  t826 = (v8467 & 0x1ffffff)
  t827 = (extract<31:0>(v8563) & extract<31:0>(v8465))
  t828 = (v8565 | extract<31:0>(v8547))
  t829 = (v8573 + v8523)
  t830 = (0x2f38aec2 | extract<31:0>(v8694))
  t831 = extract<31:0>((v8694 + v8690))
  t832 = (v8704 - v8696)
  t833 = (v8704 & 0x7fffff)
  t834 = (v8711 & 0x7fffff)
  t835 = extract<31:0>((v8756 + v8747))
  t836 = (0x623fe25e | extract<31:0>(v8747))
  t837 = (0x38aec2 - v8731)
  t838 = (v8739 - v8731)
  t839 = (v8772 + extract<31:0>(v8798))
  t840 = (v8834 & 0x7fffff)
  t841 = (v8834 - v8775)
  t842 = (v8853 - extract<31:0>(v8815))
  t843 = (0x7fffff & v8862)
  t844 = (0xfac4 | extract<31:0>(v8895))
  t845 = (0x3fe25e - v8845)
  t846 = (extract<31:0>(v8747) + extract<31:0>(v8798))
  t847 = (v8936 & 0x7fffff)
  t848 = (extract<31:0>(v8959) & extract<31:0>(v8798))
  t849 = (v8961 | extract<31:0>(v8934))
  t850 = (v8871 - v8845)
  t851 = extract<63:56>(v8996)
  t852 = extract<55:48>(v8996)
  t853 = extract<47:40>(v8996)
  t854 = extract<39:32>(v8996)
  t855 = extract<31:24>(v8996)
  t856 = extract<23:16>(v8996)
  t857 = extract<15:8>(v8996)
  t858 = extract<63:56>(v9011)
  t859 = extract<55:48>(v9011)
  t860 = extract<47:40>(v9011)
  t861 = extract<39:32>(v9011)
  t862 = extract<31:24>(v9011)
  t863 = extract<23:16>(v9011)
  t864 = extract<15:8>(v9011)
  t865 = extract<63:56>(v9024)
  t866 = extract<55:48>(v9024)
  t867 = extract<47:40>(v9024)
  t868 = extract<39:32>(v9024)
  t869 = extract<31:24>(v9024)
  t870 = extract<23:16>(v9024)
  t871 = extract<15:8>(v9024)
  t872 = extract<63:56>(v9050)
  t873 = extract<55:48>(v9050)
  t874 = extract<47:40>(v9050)
  t875 = extract<39:32>(v9050)
  t876 = extract<31:24>(v9050)
  t877 = extract<23:16>(v9050)
  t878 = extract<15:8>(v9050)
  t879 = extract<63:56>(v8144)
  t880 = extract<55:48>(v8144)
  t881 = extract<47:40>(v8144)
  t882 = extract<39:32>(v8144)
  t883 = extract<31:24>(v8144)
  t884 = extract<23:16>(v8144)
  t885 = extract<15:8>(v8144)
  t886 = extract<63:56>(v8682)
  t887 = extract<55:48>(v8682)
  t888 = extract<47:40>(v8682)
  t889 = extract<39:32>(v8682)
  t890 = extract<31:24>(v8682)
  t891 = extract<23:16>(v8682)
  t892 = extract<15:8>(v8682)
  t893 = (v8775 + extract<31:0>(v8815))
  t894 = -(v9087)
  t895 = (v9096 & 0x7fffff)
  t896 = (extract<31:0>(v9119) & extract<31:0>(v8815))
  t897 = (v9121 | extract<31:0>(v9074))
  t898 = (v9129 + v8911)
  t899 = (0xfac4 + extract<31:0>(v8895))
  t900 = (v9148 + v8969)
  t901 = (v9157 - v9137)
  t902 = extract<63:56>(v9329)
  t903 = extract<55:48>(v9329)
  t904 = extract<47:40>(v9329)
  t905 = extract<39:32>(v9329)
  t906 = extract<31:24>(v9329)
  t907 = extract<23:16>(v9329)
  t908 = extract<15:8>(v9329)
  t909 = extract<31:0>(v7041)
  t910 = extract<63:56>(v9531)
  t911 = extract<55:48>(v9531)
  t912 = extract<47:40>(v9531)
  t913 = extract<39:32>(v9531)
  t914 = extract<31:24>(v9531)
  t915 = extract<23:16>(v9531)
  t916 = extract<15:8>(v9531)
  t917 = extract<63:56>(v9566)
  t918 = extract<55:48>(v9566)
  t919 = extract<47:40>(v9566)
  t920 = extract<39:32>(v9566)
  t921 = extract<31:24>(v9566)
  t922 = extract<23:16>(v9566)
  t923 = extract<15:8>(v9566)
  t924 = extract<63:56>(v9761)
  t925 = extract<55:48>(v9761)
  t926 = extract<47:40>(v9761)
  t927 = extract<39:32>(v9761)
  t928 = extract<31:24>(v9761)
  t929 = extract<23:16>(v9761)
  t930 = extract<15:8>(v9761)
  t931 = extract<63:56>(v9840)
  t932 = extract<55:48>(v9840)
  t933 = extract<47:40>(v9840)
  t934 = extract<39:32>(v9840)
  t935 = extract<31:24>(v9840)
  t936 = extract<23:16>(v9840)
  t937 = extract<15:8>(v9840)
  t938 = extract<63:56>(v9875)
  t939 = extract<55:48>(v9875)
  t940 = extract<47:40>(v9875)
  t941 = extract<39:32>(v9875)
  t942 = extract<31:24>(v9875)
  t943 = extract<23:16>(v9875)
  t944 = extract<15:8>(v9875)
  t945 = extract<63:56>(v9910)
  t946 = extract<55:48>(v9910)
  t947 = extract<47:40>(v9910)
  t948 = extract<39:32>(v9910)
  t949 = extract<31:24>(v9910)
  t950 = extract<23:16>(v9910)
  t951 = extract<15:8>(v9910)
  t952 = extract<31:0>(v9959)
  t953 = (v9967 - extract<31:0>(v9941))
  t954 = (v9970 * v6120)
  t955 = (v9979 + extract<31:0>(v9941))
  t956 = (0x47358863 - v9984)
  t957 = (v10040 + 0xb7dcc691)
  t958 = (v10107 & extract<31:0>(v7233))
  t959 = extract<31:0>(v10080)
  t960 = (v10125 - v9984)
  t961 = (0x2f38aec2 - v9984)
  t962 = extract<31:24>(v9984)
  t963 = extract<23:16>(v9984)
  t964 = extract<15:8>(v9984)
  t965 = (extract<31:0>(v10205) - extract<31:0>(v10198))
  t966 = (v10212 * v6120)
  t967 = (v10221 + extract<31:0>(v10198))
  t968 = (0x33409460 - v10226)
  t969 = (extract<31:0>(v10278) - v10226)
  t970 = (0x3eb11ff1 - v10226)
  t971 = extract<31:24>(v10226)
  t972 = extract<23:16>(v10226)
  t973 = extract<15:8>(v10226)
  t974 = extract<7:0>(v10226)
  t975 = extract<31:0>(v10492)
  t976 = (v10500 - 0x1)
  t977 = (extract<31:0>(v10538) - 0x1)
  t978 = extract<7:0>(v10813)
  t979 = (0x2 * extract<7:0>(v10813))
  t980 = (0x3 * extract<7:0>(v10813))
  t981 = (0x4 * extract<7:0>(v10813))
  t982 = (0x5 * extract<7:0>(v10813))
  t983 = (0x6 * extract<7:0>(v10813))
  t984 = (0x7 * extract<7:0>(v10813))
  t985 = (0x8 * extract<7:0>(v10813))
  t986 = (0x9 * extract<7:0>(v10813))
  t987 = (0xa * extract<7:0>(v10813))
  t988 = (0xb * extract<7:0>(v10813))
  t989 = (0xc * extract<7:0>(v10813))
  t990 = (0xd * extract<7:0>(v10813))
  t991 = (0xe * extract<7:0>(v10813))
  t992 = (0xf * extract<7:0>(v10813))
  t993 = (0x10 * extract<7:0>(v10813))
  t994 = (0x11 * extract<7:0>(v10813))
  t995 = (0x12 * extract<7:0>(v10813))
  t996 = (0x13 * extract<7:0>(v10813))
  t997 = (0x14 * extract<7:0>(v10813))
  t998 = (0x15 * extract<7:0>(v10813))
  t999 = (0x16 * extract<7:0>(v10813))
  t1000 = (0x17 * extract<7:0>(v10813))
  t1001 = (0x18 * extract<7:0>(v10813))
  t1002 = (0x19 * extract<7:0>(v10813))
  t1003 = (0x1a * extract<7:0>(v10813))
  t1004 = (0x1b * extract<7:0>(v10813))
  t1005 = (0x1c * extract<7:0>(v10813))
  t1006 = (0x1d * extract<7:0>(v10813))
  t1007 = (0x1e * extract<7:0>(v10813))
  t1008 = (0x1f * extract<7:0>(v10813))
  t1009 = (0x20 * extract<7:0>(v10813))
  t1010 = (0x21 * extract<7:0>(v10813))
  t1011 = (0x22 * extract<7:0>(v10813))
  t1012 = (0x23 * extract<7:0>(v10813))
  t1013 = (0x24 * extract<7:0>(v10813))
  t1014 = (0x25 * extract<7:0>(v10813))
  t1015 = (0x26 * extract<7:0>(v10813))
  t1016 = (0x27 * extract<7:0>(v10813))
  t1017 = (0x28 * extract<7:0>(v10813))
  t1018 = (0x29 * extract<7:0>(v10813))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a78381: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14192bed4: mov rbp, rsp
    rbp = v2770;

    // 0x14192bede: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14192beed: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14192bf0b: mov rdi, rcx
    rdi = v2835;

    // 0x14192bf26: mov rdx, r10
    rdx = v2841;

    // 0x14192bf36: mov rax, r10
    rax = v2841;

    // 0x14192bf42: mov r9, rax
    r9 = v2867;

    // 0x14192bf59: mov rax, rdi
    rax = v2837;

    // 0x14192bfb3: mov r8, r9
    r8 = v2884;

    // 0x14192bfdf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14192bfea: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14192bff6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14192c00b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14192c010: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14192c01c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14192c028: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14192c037: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14192c046: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14192c055: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14192c061: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14192c070: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14192c07c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14192c08b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14192c0b2: mov r15, rdx
    r15 = v3166;

    // 0x14192c0b5: xor r15, rsi
    r15 = t1;

    // 0x14192c0b8: imul r15, rsi
    r15 = t2;

    // 0x14192c0bc: mov rcx, r15
    rcx = v3343;

    // 0x14192c0bf: shr rcx, 0x3c
    rcx = t3;

    // 0x14192c0c3: mov r8, r15
    r8 = v3343;

    // 0x14192c0c6: shr r8, 0x20
    r8 = t4;

    // 0x14192c0ca: shr r8, cl
    r8 = t5;

    // 0x14192c0de: mov r14, rdx
    r14 = v3166;

    // 0x14192c0e1: xor r14, r12
    r14 = t6;

    // 0x14192c0e4: imul r14, r12
    r14 = t7;

    // 0x14192c0e8: mov rcx, r14
    rcx = v3394;

    // 0x14192c0eb: shr rcx, 0x3c
    rcx = t8;

    // 0x14192c0ef: mov rdi, r14
    rdi = v3394;

    // 0x14192c0f2: shr rdi, 0x20
    rdi = t9;

    // 0x14192c0f6: shr rdi, cl
    rdi = t10;

    // 0x14192c0f9: xor r8, r15
    r8 = t11;

    // 0x14192c0fc: imul r8, rsi
    r8 = t12;

    // 0x14192c100: xor rdi, r14
    rdi = t13;

    // 0x14192c103: imul rdi, r12
    rdi = t14;

    // 0x14192c111: mov r12, rdx
    r12 = v3166;

    // 0x14192c118: xor r12, r15
    r12 = t15;

    // 0x14192c11b: imul r12, r15
    r12 = t16;

    // 0x14192c11f: mov rcx, r12
    rcx = v3467;

    // 0x14192c122: shr rcx, 0x3c
    rcx = t17;

    // 0x14192c126: mov rsi, r12
    rsi = v3467;

    // 0x14192c129: shr rsi, 0x20
    rsi = t18;

    // 0x14192c12d: shr rsi, cl
    rsi = t19;

    // 0x14192c13a: xor rdx, r14
    rdx = t20;

    // 0x14192c13d: imul rdx, r14
    rdx = t21;

    // 0x14192c141: mov rcx, rdx
    rcx = v3505;

    // 0x14192c144: shr rcx, 0x3c
    rcx = t22;

    // 0x14192c148: mov rax, rdx
    rax = v3505;

    // 0x14192c14b: shr rax, 0x20
    rax = t23;

    // 0x14192c14f: shr rax, cl
    rax = t24;

    // 0x14192c152: xor rsi, r12
    rsi = t25;

    // 0x14192c155: imul rsi, r15
    rsi = t26;

    // 0x14192c159: xor rax, rdx
    rax = t27;

    // 0x14192c15c: imul rax, r14
    rax = t28;

    // 0x14192c160: mov r12, qword ptr [rbp - 0x68]
    r12 = v2919;

    // 0x14192c16c: xor rdi, r8
    rdi = t29;

    // 0x14192c16f: xor rsi, r8
    rsi = t30;

    // 0x14192c172: xor rax, r8
    rax = t31;

    // 0x14192c187: setne dl
    rdx = t32;

    // 0x14192c191: sete r14b
    r14 = t33;

    // 0x14192c1a1: xor rax, rsi
    rax = t34;

    // 0x14192c1a4: setne cl
    rcx = t35;

    // 0x14192c1ba: xor rcx, rdi
    rcx = t36;

    // 0x14192c1bd: setne dl
    rdx = t37;

    // 0x14192c1c9: or rcx, rax
    rcx = t38;

    // 0x14192c1cc: sete dl
    rdx = t39;

    // 0x14192c1cf: and r14d, edx
    r14 = t40;

    // 0x14192c1d6: mov rax, qword ptr [rbx + r11]
    rax = v2936;

    // 0x14192c1e1: mov rcx, r14
    rcx = v3708;

    // 0x14192c1e4: mov rax, qword ptr [rbp - 0x98]
    rax = v3246;

    // 0x14192c1eb: imul rcx, rax
    rcx = t41;

    // 0x14192c200: imul rdx, rcx
    rdx = t42;

    // 0x14192c215: mov rcx, rax
    rcx = v3741;

    // 0x14192c218: imul rcx, rsi
    rcx = t43;

    // 0x14192c21c: add rcx, rdx
    rcx = t44;

    // 0x14192c226: mov rax, qword ptr [r13 + r11]
    rax = v2936;

    // 0x14192c22b: add rax, rcx
    rax = t45;

    // 0x14192c24e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2884;

    // 0x14192c262: mov rdi, r12
    rdi = v3556;

    // 0x14192c27a: mov r12, r15
    r12 = v3844;

    // 0x14192c28a: mov rax, qword ptr [r9 + r11]
    rax = v2936;

    // 0x14192c29f: mov rax, qword ptr [rbp - 0x38]
    rax = v3168;

    // 0x14192c2a3: imul rax, rdx
    rax = t46;

    // 0x14192c2a7: add rax, qword ptr [rsi + r11]
    rax = t47;

    // 0x14192c2e3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2805;

    // 0x14192c2fe: mov rbx, r11
    rbx = v2901;

    // 0x14192c301: mov r8, qword ptr [rbp - 0x50]
    r8 = v3181;

    // 0x14192c319: imul rax, r15
    rax = v4089;

    // 0x14192c353: mov rdx, r8
    rdx = v4069;

    // 0x14192c359: mov r8, qword ptr [rbp - 0x68]
    r8 = v2919;

    // 0x14192c361: add rsi, rdi
    rsi = v4186;

    // 0x14192c364: mov rax, qword ptr [rcx + r11]
    rax = v2936;

    // 0x14192c36f: mov rax, qword ptr [r14 + r11]
    rax = v2936;

    // 0x14192c384: mov rax, qword ptr [rax + rsi]
    rax = v2936;

    // 0x14192c3ad: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2805;

    // 0x14192c3c4: imul rbx, r15
    rbx = v4287;

    // 0x14192c3e6: mov r14, r8
    r14 = v4194;

    // 0x14192c3ed: add rcx, rax
    rcx = v4362;

    // 0x14192c3fa: mov r12, rdi
    r12 = v4268;

    // 0x14192c400: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2792;

    // 0x14192c40a: mov rax, r11
    rax = v4397;

    // 0x14192c442: mov rax, qword ptr [rax + rcx]
    rax = v2936;

    // 0x14192c464: imul rsi, r10
    rsi = v4417;

    // 0x14192c478: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3233;

    // 0x14192c48d: mov rcx, r11
    rcx = v4397;

    // 0x14192c4a0: imul rdx, r10
    rdx = v4547;

    // 0x14192c4b4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3166;

    // 0x14192c4c9: mov rcx, r11
    rcx = v4397;

    // 0x14192c4dc: imul rdx, r10
    rdx = v4611;

    // 0x14192c4f0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3220;

    // 0x14192c508: mov rcx, r11
    rcx = v4397;

    // 0x14192c51b: imul rdx, r10
    rdx = v4675;

    // 0x14192c52f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3153;

    // 0x14192c544: mov rcx, r11
    rcx = v4397;

    // 0x14192c557: imul rdx, r10
    rdx = v4739;

    // 0x14192c56b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3168;

    // 0x14192c580: mov rax, r11
    rax = v4397;

    // 0x14192c593: imul rcx, r10
    rcx = v4803;

    // 0x14192c5aa: mov rax, r11
    rax = v4397;

    // 0x14192c5bd: imul rcx, r10
    rcx = v4852;

    // 0x14192c5db: mov rax, r11
    rax = v4397;

    // 0x14192c5ee: imul rcx, r10
    rcx = v4912;

    // 0x14192c609: mov rax, r11
    rax = v4397;

    // 0x14192c61c: imul r15, r10
    r15 = v4972;

    // 0x14192c668: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5042;

    // 0x14192c68a: mov rax, qword ptr [rbp - 0x50]
    rax = v3181;

    // 0x14192c69e: sub r11, rcx
    r11 = v5111;

    // 0x14192c6b1: mov r10, rbx
    r10 = v4395;

    // 0x14192c6b4: add rsi, rcx
    rsi = v5137;

    // 0x14192c6bb: add rsi, rax
    rsi = v5147;

    // 0x14192c6ca: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3207;

    // 0x14192c6d1: mov r14, rcx
    r14 = v5180;

    // 0x14192c6e5: mov rsi, r11
    rsi = v5205;

    // 0x14192c6f7: add rsi, rax
    rsi = v5218;

    // 0x14192c701: mov r13, rdx
    r13 = v5241;

    // 0x14192c708: add r13, rsi
    r13 = v5233;

    // 0x14192c715: add r8, r8
    r8 = v5264;

    // 0x14192c71d: add rax, r13
    rax = v5279;

    // 0x14192c720: mov rbx, rax
    rbx = v5281;

    // 0x14192c723: sub rax, r8
    rax = v5281;

    // 0x14192c772: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3207;

    // 0x14192c79e: mov r15, r12
    r15 = v5308;

    // 0x14192c7b8: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3272;

    // 0x14192c7ff: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3181;

    // 0x14192c807: mov rcx, r15
    rcx = v5598;

    // 0x14192c820: mov r14, qword ptr [rbp - 0x10]
    r14 = v4065;

    // 0x14192c824: imul rdx, r14
    rdx = v5632;

    // 0x14192c848: mov r8, rax
    r8 = v5690;

    // 0x14192c855: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3166;

    // 0x14192c859: xor rdx, rax
    rdx = t48;

    // 0x14192c85c: imul rdx, rax
    rdx = t49;

    // 0x14192c860: mov rcx, rdx
    rcx = v5711;

    // 0x14192c863: shr rcx, 0x3c
    rcx = t50;

    // 0x14192c867: mov rdi, rdx
    rdi = v5711;

    // 0x14192c86a: shr rdi, 0x20
    rdi = t51;

    // 0x14192c86e: shr rdi, cl
    rdi = t52;

    // 0x14192c871: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4442;

    // 0x14192c87c: add r8, rsi
    r8 = v5698;

    // 0x14192c886: xor rdi, rdx
    rdi = t53;

    // 0x14192c889: imul rdi, rax
    rdi = t54;

    // 0x14192c897: mov r12, qword ptr [rbp - 0x38]
    r12 = v3168;

    // 0x14192c89b: mov rdx, r12
    rdx = v5778;

    // 0x14192c89e: xor rdx, rax
    rdx = t55;

    // 0x14192c8a1: imul rdx, rax
    rdx = t56;

    // 0x14192c8a5: mov rcx, rdx
    rcx = v5789;

    // 0x14192c8a8: shr rcx, 0x3c
    rcx = t57;

    // 0x14192c8ac: mov rsi, rdx
    rsi = v5789;

    // 0x14192c8af: shr rsi, 0x20
    rsi = t58;

    // 0x14192c8b3: shr rsi, cl
    rsi = t59;

    // 0x14192c8b6: xor rdi, qword ptr [rbp - 0x48]
    rdi = t60;

    // 0x14192c8ba: mov r11, rdi
    r11 = v5818;

    // 0x14192c8c4: xor rsi, rdx
    rsi = t61;

    // 0x14192c8c7: imul rsi, rax
    rsi = t62;

    // 0x14192c8d5: mov rdi, r12
    rdi = v5778;

    // 0x14192c8d8: xor rdi, rdx
    rdi = t63;

    // 0x14192c8db: imul rdi, rdx
    rdi = t64;

    // 0x14192c8df: mov rcx, rdi
    rcx = v5860;

    // 0x14192c8e2: shr rcx, 0x3c
    rcx = t65;

    // 0x14192c8e6: mov rax, rdi
    rax = v5860;

    // 0x14192c8e9: shr rax, 0x20
    rax = t66;

    // 0x14192c8ed: shr rax, cl
    rax = t67;

    // 0x14192c8f0: xor rax, rdi
    rax = t68;

    // 0x14192c8f3: imul rax, rdx
    rax = t69;

    // 0x14192c8f7: xor rsi, rax
    rsi = t70;

    // 0x14192c904: xor rdx, rsi
    rdx = t71;

    // 0x14192c911: mov r8, r12
    r8 = v5778;

    // 0x14192c914: xor r8, rdi
    r8 = t72;

    // 0x14192c917: imul r8, rdi
    r8 = t73;

    // 0x14192c91b: mov rcx, r8
    rcx = v5927;

    // 0x14192c91e: shr rcx, 0x3c
    rcx = t74;

    // 0x14192c922: mov rsi, r8
    rsi = v5927;

    // 0x14192c925: shr rsi, 0x20
    rsi = t75;

    // 0x14192c929: shr rsi, cl
    rsi = t76;

    // 0x14192c92c: xor rsi, r8
    rsi = t77;

    // 0x14192c92f: imul rsi, rdi
    rsi = t78;

    // 0x14192c933: xor rsi, rax
    rsi = t79;

    // 0x14192c940: mov r8, r12
    r8 = v5778;

    // 0x14192c943: xor r8, rdi
    r8 = t80;

    // 0x14192c946: imul r8, rdi
    r8 = t81;

    // 0x14192c94a: mov rcx, r8
    rcx = v5985;

    // 0x14192c94d: shr rcx, 0x3c
    rcx = t82;

    // 0x14192c951: mov r9, r8
    r9 = v5985;

    // 0x14192c954: shr r9, 0x20
    r9 = t83;

    // 0x14192c958: shr r9, cl
    r9 = t84;

    // 0x14192c965: xor rcx, rsi
    rcx = t85;

    // 0x14192c968: or rcx, rdx
    rcx = t86;

    // 0x14192c96b: xor r9, r8
    r9 = t87;

    // 0x14192c96e: imul r9, rdi
    r9 = t88;

    // 0x14192c972: xor r9, rax
    r9 = t89;

    // 0x14192c97f: xor rdi, r9
    rdi = t90;

    // 0x14192c98c: add rdx, r11
    rdx = t91;

    // 0x14192c98f: imul rdx, qword ptr [rbp - 0x60]
    rdx = t92;

    // 0x14192c994: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2805;

    // 0x14192c99b: mov r9, r14
    r9 = v5656;

    // 0x14192c9af: sub rsi, rdx
    rsi = t93;

    // 0x14192c9b2: imul rsi, r8
    rsi = v6097;

    // 0x14192c9b6: or rdi, rcx
    rdi = t94;

    // 0x14192c9be: sete cl
    rcx = t95;

    // 0x14192c9c1: and ecx, r9d
    rcx = t96;

    // 0x14192c9c4: mov r9, rcx
    r9 = v6121;

    // 0x14192c9d5: mov r8, r12
    r8 = v5778;

    // 0x14192c9d8: xor r8, rdi
    r8 = t97;

    // 0x14192c9db: imul r8, rdi
    r8 = t98;

    // 0x14192c9df: mov rcx, r8
    rcx = v6152;

    // 0x14192c9e2: shr rcx, 0x3c
    rcx = t99;

    // 0x14192c9e6: mov r11, r8
    r11 = v6152;

    // 0x14192c9e9: shr r11, 0x20
    r11 = t100;

    // 0x14192c9ed: shr r11, cl
    r11 = t101;

    // 0x14192c9f0: xor r11, r8
    r11 = t102;

    // 0x14192c9f3: imul r11, rdi
    r11 = t103;

    // 0x14192c9f7: xor r11, rax
    r11 = t104;

    // 0x14192ca01: add rsi, rdx
    rsi = t105;

    // 0x14192ca04: mov rcx, r11
    rcx = v6192;

    // 0x14192ca07: sub rcx, rsi
    rcx = t106;

    // 0x14192ca14: add r13, rcx
    r13 = t107;

    // 0x14192ca17: imul r13, r9
    r13 = t108;

    // 0x14192ca25: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3285;

    // 0x14192ca2c: mov r8, r9
    r8 = v6244;

    // 0x14192ca2f: xor r8, rdx
    r8 = t109;

    // 0x14192ca32: imul r8, rdx
    r8 = t110;

    // 0x14192ca36: mov rcx, r8
    rcx = v6255;

    // 0x14192ca39: shr rcx, 0x3c
    rcx = t111;

    // 0x14192ca3d: mov rdi, r8
    rdi = v6255;

    // 0x14192ca40: shr rdi, 0x20
    rdi = t112;

    // 0x14192ca44: shr rdi, cl
    rdi = t113;

    // 0x14192ca47: add r13, rsi
    r13 = t114;

    // 0x14192ca4a: xor rdi, r8
    rdi = t115;

    // 0x14192ca4d: imul rdi, rdx
    rdi = t116;

    // 0x14192ca5b: mov rsi, r9
    rsi = v6244;

    // 0x14192ca5e: mov rax, r9
    rax = v6244;

    // 0x14192ca61: xor rsi, rdx
    rsi = t117;

    // 0x14192ca64: imul rsi, rdx
    rsi = t118;

    // 0x14192ca68: mov rcx, rsi
    rcx = v6316;

    // 0x14192ca6b: shr rcx, 0x3c
    rcx = t119;

    // 0x14192ca6f: mov r8, rsi
    r8 = v6316;

    // 0x14192ca72: shr r8, 0x20
    r8 = t120;

    // 0x14192ca76: shr r8, cl
    r8 = t121;

    // 0x14192ca79: xor r8, rsi
    r8 = t122;

    // 0x14192ca7c: imul r8, rdx
    r8 = t123;

    // 0x14192ca83: mov r12, r10
    r12 = v5740;

    // 0x14192ca92: sub rdx, r13
    rdx = t124;

    // 0x14192caa4: xor r8, rdi
    r8 = t125;

    // 0x14192cab7: sete r9b
    r9 = t126;

    // 0x14192cac5: mov r8, rax
    r8 = v6307;

    // 0x14192cac8: xor r8, rdx
    r8 = t127;

    // 0x14192cacb: imul r8, rdx
    r8 = t128;

    // 0x14192cacf: mov rcx, r8
    rcx = v6442;

    // 0x14192cad2: shr rcx, 0x3c
    rcx = t129;

    // 0x14192cad6: mov r11, r8
    r11 = v6442;

    // 0x14192cad9: shr r11, 0x20
    r11 = t130;

    // 0x14192cadd: shr r11, cl
    r11 = t131;

    // 0x14192cae0: xor r11, r8
    r11 = t132;

    // 0x14192cae3: imul r11, rdx
    r11 = t133;

    // 0x14192cae7: xor r11, rdi
    r11 = t134;

    // 0x14192cafa: sete r10b
    r10 = t135;

    // 0x14192cb08: mov r8, rax
    r8 = v6307;

    // 0x14192cb0b: mov r15, rax
    r15 = v6307;

    // 0x14192cb0e: xor r8, rdx
    r8 = t136;

    // 0x14192cb11: imul r8, rdx
    r8 = t137;

    // 0x14192cb15: mov rcx, r8
    rcx = v6521;

    // 0x14192cb18: shr rcx, 0x3c
    rcx = t138;

    // 0x14192cb1c: mov r11, r8
    r11 = v6521;

    // 0x14192cb1f: shr r11, 0x20
    r11 = t139;

    // 0x14192cb23: shr r11, cl
    r11 = t140;

    // 0x14192cb30: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3246;

    // 0x14192cb37: mov rax, qword ptr [rbp - 0x88]
    rax = v4872;

    // 0x14192cb42: xor r11, r8
    r11 = t141;

    // 0x14192cb45: imul r11, rdx
    r11 = t142;

    // 0x14192cb49: xor r11, rdi
    r11 = t143;

    // 0x14192cb5b: sete al
    rax = t144;

    // 0x14192cb6c: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3194;

    // 0x14192cb73: mov r11, r14
    r11 = v6617;

    // 0x14192cb76: xor r11, rdx
    r11 = t145;

    // 0x14192cb79: imul r11, rdx
    r11 = t146;

    // 0x14192cb7d: mov rcx, r11
    rcx = v6628;

    // 0x14192cb80: shr rcx, 0x3c
    rcx = t147;

    // 0x14192cb84: mov r8, r11
    r8 = v6628;

    // 0x14192cb87: shr r8, 0x20
    r8 = t148;

    // 0x14192cb8b: shr r8, cl
    r8 = t149;

    // 0x14192cb98: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3259;

    // 0x14192cb9c: mov rax, qword ptr [rbp - 0x20]
    rax = v4932;

    // 0x14192cba4: xor r8, r11
    r8 = t150;

    // 0x14192cba7: imul r8, rdx
    r8 = t151;

    // 0x14192cbb5: mov rbx, r14
    rbx = v6617;

    // 0x14192cbb8: mov rax, r14
    rax = v6617;

    // 0x14192cbbb: xor rbx, r11
    rbx = t152;

    // 0x14192cbbe: imul rbx, r11
    rbx = t153;

    // 0x14192cbc2: mov rcx, rbx
    rcx = v6698;

    // 0x14192cbc5: shr rcx, 0x3c
    rcx = t154;

    // 0x14192cbc9: mov rdx, rbx
    rdx = v6698;

    // 0x14192cbcc: shr rdx, 0x20
    rdx = t155;

    // 0x14192cbd0: shr rdx, cl
    rdx = t156;

    // 0x14192cbd3: xor rdx, rbx
    rdx = t157;

    // 0x14192cbd6: imul rdx, r11
    rdx = t158;

    // 0x14192cbda: xor r8, rdx
    r8 = t159;

    // 0x14192cbe7: mov rbx, r14
    rbx = v6617;

    // 0x14192cbea: xor rbx, r11
    rbx = t160;

    // 0x14192cbed: imul rbx, r11
    rbx = t161;

    // 0x14192cbf1: mov rcx, rbx
    rcx = v6756;

    // 0x14192cbf4: shr rcx, 0x3c
    rcx = t162;

    // 0x14192cbf8: mov r14, rbx
    r14 = v6756;

    // 0x14192cbfb: shr r14, 0x20
    r14 = t163;

    // 0x14192cbff: shr r14, cl
    r14 = t164;

    // 0x14192cc0c: xor rcx, r8
    rcx = t165;

    // 0x14192cc0f: xor r14, rbx
    r14 = t166;

    // 0x14192cc12: imul r14, r11
    r14 = t167;

    // 0x14192cc16: xor r14, rdx
    r14 = t168;

    // 0x14192cc23: xor r8, r14
    r8 = t169;

    // 0x14192cc26: or r8, rcx
    r8 = t170;

    // 0x14192cc33: xor rax, r11
    rax = t171;

    // 0x14192cc36: imul rax, r11
    rax = t172;

    // 0x14192cc3a: mov rcx, rax
    rcx = v6837;

    // 0x14192cc3d: shr rcx, 0x3c
    rcx = t173;

    // 0x14192cc41: mov r14, rax
    r14 = v6837;

    // 0x14192cc44: shr r14, 0x20
    r14 = t174;

    // 0x14192cc48: shr r14, cl
    r14 = t175;

    // 0x14192cc4b: xor r14, rax
    r14 = t176;

    // 0x14192cc4e: imul r14, r11
    r14 = t177;

    // 0x14192cc52: xor r14, rdx
    r14 = t178;

    // 0x14192cc5f: xor rcx, r14
    rcx = t179;

    // 0x14192cc64: or rcx, r8
    rcx = t180;

    // 0x14192cc67: setne dl
    rdx = t181;

    // 0x14192cc73: mov r11, qword ptr [rbp - 0x10]
    r11 = v6602;

    // 0x14192cc88: mov r8, r15
    r8 = v6512;

    // 0x14192cc8b: xor r8, rdx
    r8 = t182;

    // 0x14192cc8e: imul r8, rdx
    r8 = t183;

    // 0x14192cc92: mov rcx, r8
    rcx = v6961;

    // 0x14192cc95: shr rcx, 0x3c
    rcx = t184;

    // 0x14192cc99: mov r9, r8
    r9 = v6961;

    // 0x14192cc9c: shr r9, 0x20
    r9 = t185;

    // 0x14192cca0: shr r9, cl
    r9 = t186;

    // 0x14192cca3: xor r9, r8
    r9 = t187;

    // 0x14192cca6: imul r9, rdx
    r9 = t188;

    // 0x14192ccaa: xor r9, rdi
    r9 = t189;

    // 0x14192ccb4: mov r8, r9
    r8 = v7001;

    // 0x14192ccb7: sub r8, r13
    r8 = t190;

    // 0x14192ccba: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6390;

    // 0x14192ccbe: sub r8, rbx
    r8 = v7021;

    // 0x14192cccb: imul rax, rsi
    rax = t191;

    // 0x14192ccd9: mov r10, rax
    r10 = v7041;

    // 0x14192ccdc: xor r10, r9
    r10 = t192;

    // 0x14192ccdf: imul r10, r9
    r10 = t193;

    // 0x14192cce3: mov rcx, r10
    rcx = v7056;

    // 0x14192cce6: shr rcx, 0x3c
    rcx = t194;

    // 0x14192ccea: mov rdx, r10
    rdx = v7056;

    // 0x14192cced: shr rdx, 0x20
    rdx = t195;

    // 0x14192ccf1: shr rdx, cl
    rdx = t196;

    // 0x14192ccfe: add rdi, r8
    rdi = t197;

    // 0x14192cd01: xor rdx, r10
    rdx = t198;

    // 0x14192cd04: imul rdx, r9
    rdx = t199;

    // 0x14192cd08: mov r8, rax
    r8 = v7041;

    // 0x14192cd15: xor r8, r10
    r8 = t200;

    // 0x14192cd18: imul r8, r10
    r8 = t201;

    // 0x14192cd1c: mov rcx, r8
    rcx = v7117;

    // 0x14192cd1f: shr rcx, 0x3c
    rcx = t202;

    // 0x14192cd23: mov r9, r8
    r9 = v7117;

    // 0x14192cd26: shr r9, 0x20
    r9 = t203;

    // 0x14192cd2a: shr r9, cl
    r9 = t204;

    // 0x14192cd2d: xor r9, r8
    r9 = t205;

    // 0x14192cd30: imul r9, r10
    r9 = t206;

    // 0x14192cd38: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x14192cd3c: mov r14, qword ptr [rbp - 0x68]
    r14 = v2919;

    // 0x14192cd47: add r15, r13
    r15 = v6284;

    // 0x14192cd54: sub r8, r15
    r8 = t207;

    // 0x14192cd62: xor rdx, r9
    rdx = t208;

    // 0x14192cd74: sete bl
    rbx = t209;

    // 0x14192cd7d: mov rdx, rax
    rdx = v7041;

    // 0x14192cd8a: xor rdx, r10
    rdx = t210;

    // 0x14192cd8d: imul rdx, r10
    rdx = t211;

    // 0x14192cd91: mov rcx, rdx
    rcx = v7253;

    // 0x14192cd94: shr rcx, 0x3c
    rcx = t212;

    // 0x14192cd98: mov r11, rdx
    r11 = v7253;

    // 0x14192cd9b: shr r11, 0x20
    r11 = t213;

    // 0x14192cd9f: shr r11, cl
    r11 = t214;

    // 0x14192cda2: xor r11, rdx
    r11 = t215;

    // 0x14192cda5: imul r11, r10
    r11 = t216;

    // 0x14192cdac: xor r11, r9
    r11 = t217;

    // 0x14192cdbe: sete dl
    rdx = t218;

    // 0x14192cdc1: mov r14d, edx
    r14 = t219;

    // 0x14192cdca: mov rdx, rax
    rdx = v7041;

    // 0x14192cdcd: mov rsi, rax
    rsi = v7041;

    // 0x14192cde1: xor rdx, r10
    rdx = t220;

    // 0x14192cde4: imul rdx, r10
    rdx = t221;

    // 0x14192cde8: mov rcx, rdx
    rcx = v7360;

    // 0x14192cdeb: shr rcx, 0x3c
    rcx = t222;

    // 0x14192cdef: mov r11, rdx
    r11 = v7360;

    // 0x14192cdf2: shr r11, 0x20
    r11 = t223;

    // 0x14192cdf6: shr r11, cl
    r11 = t224;

    // 0x14192ce03: mov rax, qword ptr [rbp - 0x80]
    rax = v4995;

    // 0x14192ce07: mov r12, qword ptr [rbp - 0x78]
    r12 = v5346;

    // 0x14192ce0f: xor r11, rdx
    r11 = t225;

    // 0x14192ce12: imul r11, r10
    r11 = t226;

    // 0x14192ce16: xor r11, r9
    r11 = t227;

    // 0x14192ce2b: sete cl
    rcx = t228;

    // 0x14192ce31: mov edx, r14d
    rdx = t219;

    // 0x14192ce34: and edx, ecx
    rdx = t229;

    // 0x14192ce38: mov r10, rsi
    r10 = v7338;

    // 0x14192ce45: xor r10, r11
    r10 = t230;

    // 0x14192ce48: imul r10, r11
    r10 = t231;

    // 0x14192ce4c: mov rcx, r10
    rcx = v7473;

    // 0x14192ce4f: shr rcx, 0x3c
    rcx = t232;

    // 0x14192ce53: mov rbx, r10
    rbx = v7473;

    // 0x14192ce56: shr rbx, 0x20
    rbx = t233;

    // 0x14192ce5a: shr rbx, cl
    rbx = t234;

    // 0x14192ce5d: xor rbx, r10
    rbx = t235;

    // 0x14192ce60: imul rbx, r11
    rbx = t236;

    // 0x14192ce64: xor rbx, r9
    rbx = t237;

    // 0x14192ce6b: mov rcx, rbx
    rcx = v7513;

    // 0x14192ce6e: sub rcx, r13
    rcx = t238;

    // 0x14192ce71: sub rcx, qword ptr [rbp - 0x28]
    rcx = v7533;

    // 0x14192ce75: sub rcx, rdi
    rcx = v7541;

    // 0x14192ce78: sub rcx, r8
    rcx = v7549;

    // 0x14192ce85: add rax, rcx
    rax = t239;

    // 0x14192ce88: add r15, qword ptr [rbp - 0xc0]
    r15 = t240;

    // 0x14192ce8f: add r15, r8
    r15 = v7575;

    // 0x14192ce92: mov r9, qword ptr [rbp - 0x18]
    r9 = v2805;

    // 0x14192ce9f: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4236;

    // 0x14192cea6: mov rdi, r10
    rdi = v7610;

    // 0x14192ceb0: add r15, rax
    r15 = v7583;

    // 0x14192ceba: mov rax, rdi
    rax = v7614;

    // 0x14192cebd: imul rax, qword ptr [rbp - 0x60]
    rax = t241;

    // 0x14192cecc: imul rsi, rax
    rsi = t242;

    // 0x14192ceda: imul rax, rcx
    rax = t243;

    // 0x14192cede: add rax, rdi
    rax = t244;

    // 0x14192cee1: sub rsi, rdi
    rsi = t245;

    // 0x14192cef1: mov r11, r9
    r11 = v7591;

    // 0x14192cf05: add rdi, rsi
    rdi = t246;

    // 0x14192cf0b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3127;

    // 0x14192cf12: imul rcx, r8
    rcx = t247;

    // 0x14192cf20: imul r14, r8
    r14 = t248;

    // 0x14192cf24: add r8, rsi
    r8 = t249;

    // 0x14192cf27: add rcx, rsi
    rcx = t250;

    // 0x14192cf2a: add r14, rsi
    r14 = t251;

    // 0x14192cf2d: mov r9, qword ptr [rbp - 8]
    r9 = v6121;

    // 0x14192cf31: mov rbx, r9
    rbx = v7758;

    // 0x14192cf34: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6077;

    // 0x14192cf38: or rbx, rsi
    rbx = t252;

    // 0x14192cf3b: imul rdi, rbx
    rdi = t253;

    // 0x14192cf3f: add rax, rdi
    rax = t254;

    // 0x14192cf42: sub r8, rdi
    r8 = t255;

    // 0x14192cf45: sub rcx, rdi
    rcx = t256;

    // 0x14192cf48: sub r14, rdi
    r14 = t257;

    // 0x14192cf4b: mov r12, qword ptr [rbp - 0x40]
    r12 = v6377;

    // 0x14192cf53: add rax, r8
    rax = v7775;

    // 0x14192cf56: sub rcx, r8
    rcx = v7791;

    // 0x14192cf59: sub r14, r8
    r14 = v7799;

    // 0x14192cf5c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6932;

    // 0x14192cf64: add rax, rcx
    rax = v7813;

    // 0x14192cf67: sub r14, rcx
    r14 = v7829;

    // 0x14192cf6a: mov rcx, rdx
    rcx = v7455;

    // 0x14192cf6d: mov r15, qword ptr [rbp - 0x20]
    r15 = v7192;

    // 0x14192cf71: or rcx, r15
    rcx = v7861;

    // 0x14192cf78: mov r8, rcx
    r8 = v7863;

    // 0x14192cf7b: add r14, rax
    r14 = v7843;

    // 0x14192cf85: or r15, r12
    r15 = v7807;

    // 0x14192cf88: or r15, rbx
    r15 = v7764;

    // 0x14192cf92: or r15, rdx
    r15 = v7902;

    // 0x14192cf95: mov rax, qword ptr [rbp - 0xa8]
    rax = v4208;

    // 0x14192cf9c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3153;

    // 0x14192cfa7: add rax, rcx
    rax = v7929;

    // 0x14192cfb1: mov rax, qword ptr [rbp - 0xb8]
    rax = v3140;

    // 0x14192cfb8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3166;

    // 0x14192cfbc: sub rax, rcx
    rax = t258;

    // 0x14192cfbf: or r15, r13
    r15 = v7920;

    // 0x14192cfc6: imul rax, r15
    rax = t259;

    // 0x14192cfca: add rax, rcx
    rax = t260;

    // 0x14192cfd4: mov rax, r10
    rax = v7610;

    // 0x14192cfd7: sub rax, rcx
    rax = t261;

    // 0x14192cfe2: add rax, rcx
    rax = v7964;

    // 0x14192cff7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3168;

    // 0x14192cffb: imul rcx, rdx
    rcx = t262;

    // 0x14192cfff: or rsi, r12
    rsi = v7762;

    // 0x14192d002: or rsi, r9
    rsi = t263;

    // 0x14192d009: mov r15, r13
    r15 = v7837;

    // 0x14192d00c: or r15, rsi
    r15 = v8076;

    // 0x14192d00f: imul r15, rdx
    r15 = t264;

    // 0x14192d020: imul rdx, r15
    rdx = t265;

    // 0x14192d024: add rdx, rcx
    rdx = t266;

    // 0x14192d027: imul r15, rax
    r15 = t267;

    // 0x14192d02b: add r15, qword ptr [rbp - 0x140]
    r15 = t268;

    // 0x14192d036: add r15, rdx
    r15 = v8120;

    // 0x14192d039: mov rax, qword ptr [rbp - 0x158]
    rax = v3618;

    // 0x14192d040: or rax, qword ptr [rbp - 0x150]
    rax = t269;

    // 0x14192d047: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3678;

    // 0x14192d04e: or rsi, rax
    rsi = t270;

    // 0x14192d05b: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2792;

    // 0x14192d062: mov rax, r13
    rax = v8172;

    // 0x14192d069: or rsi, rbx
    rsi = t271;

    // 0x14192d06c: imul rsi, r13
    rsi = t272;

    // 0x14192d074: imul r14, rsi
    r14 = t273;

    // 0x14192d082: imul rsi, rcx
    rsi = t274;

    // 0x14192d086: add rsi, rax
    rsi = t275;

    // 0x14192d0b4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3285;

    // 0x14192d0bb: mov r9, r10
    r9 = v8244;

    // 0x14192d0be: xor r9, rdi
    r9 = t276;

    // 0x14192d0c1: imul r9, rdi
    r9 = t277;

    // 0x14192d0c5: mov rcx, r9
    rcx = v8255;

    // 0x14192d0c8: shr rcx, 0x3c
    rcx = t278;

    // 0x14192d0cc: mov r8, r9
    r8 = v8255;

    // 0x14192d0cf: shr r8, 0x20
    r8 = t279;

    // 0x14192d0d3: shr r8, cl
    r8 = t280;

    // 0x14192d0d6: xor r8, r9
    r8 = t281;

    // 0x14192d0e3: xor r10, r9
    r10 = t282;

    // 0x14192d0e6: imul r10, r9
    r10 = t283;

    // 0x14192d0ea: mov rcx, r10
    rcx = v8300;

    // 0x14192d0ed: shr rcx, 0x3c
    rcx = t284;

    // 0x14192d0f1: mov rdx, r10
    rdx = v8300;

    // 0x14192d0f4: shr rdx, 0x20
    rdx = t285;

    // 0x14192d0f8: shr rdx, cl
    rdx = t286;

    // 0x14192d0fb: imul r8, rdi
    r8 = t287;

    // 0x14192d0ff: xor rdx, r10
    rdx = t288;

    // 0x14192d102: imul rdx, r9
    rdx = t289;

    // 0x14192d106: xor rdx, r8
    rdx = t290;

    // 0x14192d117: xor rdi, rdx
    rdi = t291;

    // 0x14192d124: add rcx, rdi
    rcx = t292;

    // 0x14192d127: add rax, r14
    rax = t293;

    // 0x14192d12e: add rsi, rax
    rsi = v8203;

    // 0x14192d13c: lea edi, [rcx + r13]
    rdi = t294;

    // 0x14192d140: and edi, ebx
    rdi = t295;

    // 0x14192d142: mov r12, r13
    r12 = v8172;

    // 0x14192d14f: mov r9, rcx
    r9 = v8373;

    // 0x14192d152: shr r9, 0x19
    r9 = t296;

    // 0x14192d15c: seta r8b
    r8 = t297;

    // 0x14192d160: add r9d, r8d
    r9 = t298;

    // 0x14192d163: add r12d, r9d
    r12 = t299;

    // 0x14192d166: and ebx, r12d
    rbx = t300;

    // 0x14192d169: shl r12, 0x19
    r12 = t301;

    // 0x14192d16d: or rdi, r12
    rdi = t302;

    // 0x14192d170: mov r11, r13
    r11 = v8172;

    // 0x14192d177: shr rcx, 0x32
    rcx = t303;

    // 0x14192d17b: add ecx, r11d
    rcx = t304;

    // 0x14192d184: seta r11b
    r11 = t305;

    // 0x14192d192: sete r10b
    r10 = t306;

    // 0x14192d196: and r10d, r8d
    r10 = t307;

    // 0x14192d199: or r10d, r11d
    r10 = t308;

    // 0x14192d19c: add r10d, ecx
    r10 = t309;

    // 0x14192d1a9: and rcx, rdi
    rcx = t310;

    // 0x14192d1ac: shl r10, 0x32
    r10 = t311;

    // 0x14192d1b0: sub rcx, r13
    rcx = t312;

    // 0x14192d1b3: add rcx, r10
    rcx = t313;

    // 0x14192d1c0: imul rcx, rdx
    rcx = t314;

    // 0x14192d1c4: sub r14, rax
    r14 = v8193;

    // 0x14192d1d5: add rcx, r14
    rcx = t315;

    // 0x14192d1d8: add rdx, r14
    rdx = t316;

    // 0x14192d1e0: add rsi, rcx
    rsi = v8393;

    // 0x14192d1e3: sub rdx, rcx
    rdx = v8650;

    // 0x14192d1eb: add rdx, rsi
    rdx = v8662;

    // 0x14192d1ee: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4236;

    // 0x14192d1f8: mov rax, qword ptr [rbp - 0x70]
    rax = v3259;

    // 0x14192d1fc: or ecx, eax
    rcx = t317;

    // 0x14192d1fe: lea r8d, [rax + r13]
    r8 = t318;

    // 0x14192d202: mov r12, rax
    r12 = v8694;

    // 0x14192d205: mov edi, r8d
    rdi = t318;

    // 0x14192d208: sub r8d, ecx
    r8 = t319;

    // 0x14192d215: and edi, ecx
    rdi = t320;

    // 0x14192d217: and r8d, ecx
    r8 = t321;

    // 0x14192d21a: shr r12, 0x17
    r12 = t322;

    // 0x14192d21e: mov rsi, r13
    rsi = v8690;

    // 0x14192d22b: lea r10d, [rsi + r12]
    r10 = t323;

    // 0x14192d22f: or esi, r12d
    rsi = t324;

    // 0x14192d237: seta r14b
    r14 = t325;

    // 0x14192d240: seta bl
    rbx = t326;

    // 0x14192d24d: mov rax, qword ptr [rbp - 0x120]
    rax = v5159;

    // 0x14192d254: mov r11, qword ptr [rbp - 0x118]
    r11 = v5746;

    // 0x14192d25f: add r10d, r14d
    r10 = t327;

    // 0x14192d262: mov edi, r10d
    rdi = t327;

    // 0x14192d265: and edi, ecx
    rdi = t328;

    // 0x14192d267: sub r10d, esi
    r10 = t329;

    // 0x14192d26a: sub r10d, ebx
    r10 = t330;

    // 0x14192d26d: and ecx, r10d
    rcx = t331;

    // 0x14192d270: shl r10, 0x17
    r10 = t332;

    // 0x14192d274: or r8, r10
    r8 = t333;

    // 0x14192d277: mov r10, qword ptr [rbp - 0x70]
    r10 = v3259;

    // 0x14192d27b: shr r10, 0x2e
    r10 = t334;

    // 0x14192d286: or r11d, r10d
    r11 = t335;

    // 0x14192d28e: seta al
    rax = t336;

    // 0x14192d291: add r12d, r14d
    r12 = t337;

    // 0x14192d29e: sete r9b
    r9 = t338;

    // 0x14192d2a2: and r9d, r14d
    r9 = t339;

    // 0x14192d2a5: or r9d, eax
    r9 = t340;

    // 0x14192d2b6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7625;

    // 0x14192d2bd: lea rdi, [rcx + rdi - 0x3d36e]
    rdi = t341;

    // 0x14192d2c5: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14192d2d0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7876;

    // 0x14192d2dc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7996;

    // 0x14192d2e8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7943;

    // 0x14192d2f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8040;

    // 0x14192d305: seta al
    rax = t342;

    // 0x14192d310: add esi, ebx
    rsi = t343;

    // 0x14192d312: neg esi
    rsi = t344;

    // 0x14192d31c: sete dl
    rdx = t345;

    // 0x14192d31f: and edx, ebx
    rdx = t346;

    // 0x14192d321: or edx, eax
    rdx = t347;

    // 0x14192d323: add edx, r11d
    rdx = t348;

    // 0x14192d326: mov rax, r13
    rax = v8902;

    // 0x14192d329: add eax, r10d
    rax = t349;

    // 0x14192d32c: add eax, r9d
    rax = t350;

    // 0x14192d32f: sub eax, edx
    rax = t351;

    // 0x14192d331: mov rcx, rax
    rcx = v9167;

    // 0x14192d33e: and rax, r8
    rax = t352;

    // 0x14192d341: shl rcx, 0x2e
    rcx = t353;

    // 0x14192d345: or rax, rcx
    rax = t354;

    // 0x14192d348: mov rdx, rax
    rdx = v9193;

    // 0x14192d34b: mov r15, qword ptr [rbp - 0x60]
    r15 = v3708;

    // 0x14192d34f: imul rdx, r15
    rdx = t355;

    // 0x14192d35d: imul rdi, rdx
    rdi = t356;

    // 0x14192d36b: imul rdx, rsi
    rdx = t357;

    // 0x14192d36f: sub rdi, rax
    rdi = t358;

    // 0x14192d375: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3194;

    // 0x14192d37c: imul rsi, rcx
    rsi = t359;

    // 0x14192d38a: imul r8, rcx
    r8 = t360;

    // 0x14192d38e: lea r9, [rdi + rcx]
    r9 = t361;

    // 0x14192d392: add rsi, rdi
    rsi = t362;

    // 0x14192d395: add r8, rdi
    r8 = t363;

    // 0x14192d398: add rdx, rax
    rdx = t364;

    // 0x14192d39b: imul r9, qword ptr [rbp - 0x30]
    r9 = t365;

    // 0x14192d3a0: add rdx, r9
    rdx = t366;

    // 0x14192d3a3: sub rsi, r9
    rsi = t367;

    // 0x14192d3a6: sub r8, r9
    r8 = t368;

    // 0x14192d3a9: mov r13, qword ptr [rbp - 0x10]
    r13 = v6932;

    // 0x14192d3b1: add rdx, rsi
    rdx = v9277;

    // 0x14192d3b4: sub r8, rsi
    r8 = v9293;

    // 0x14192d3b7: mov r14, qword ptr [rbp - 0x28]
    r14 = v7874;

    // 0x14192d3bf: add r8, rdx
    r8 = v9307;

    // 0x14192d3d4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3207;

    // 0x14192d3e9: mov rdi, rcx
    rdi = v9350;

    // 0x14192d412: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5598;

    // 0x14192d419: add rcx, rdi
    rcx = v9394;

    // 0x14192d41c: imul rcx, qword ptr [rbp - 0x48]
    rcx = v9396;

    // 0x14192d421: add rsi, rcx
    rsi = v9404;

    // 0x14192d427: mov r9, r8
    r9 = v9416;

    // 0x14192d42a: imul r9, qword ptr [rbp - 8]
    r9 = t369;

    // 0x14192d42f: lea r10, [rdx + rdi]
    r10 = v9386;

    // 0x14192d436: sub r10, r9
    r10 = t370;

    // 0x14192d439: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6377;

    // 0x14192d441: lea r11, [r9 + r10]
    r11 = v9426;

    // 0x14192d445: add rsi, r11
    rsi = t371;

    // 0x14192d448: sub r8, r11
    r8 = t372;

    // 0x14192d44e: mov r11d, dword ptr [rbp - 0x110]
    r11 = t373;

    // 0x14192d455: add rdi, r11
    rdi = t374;

    // 0x14192d458: sub rdi, r9
    rdi = t375;

    // 0x14192d45b: sub rdi, r10
    rdi = v9491;

    // 0x14192d462: add rsi, r8
    rsi = v9456;

    // 0x14192d465: sub rdi, r8
    rdi = v9499;

    // 0x14192d46c: add rdi, rsi
    rdi = v9511;

    // 0x14192d477: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3220;

    // 0x14192d47e: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4221;

    // 0x14192d485: sub rcx, rsi
    rcx = t376;

    // 0x14192d48c: add rcx, rsi
    rcx = v9550;

    // 0x14192d4a1: imul rsi, qword ptr [rbp - 0x178]
    rsi = t377;

    // 0x14192d4b3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3246;

    // 0x14192d4ba: imul rdi, rcx
    rdi = t378;

    // 0x14192d4be: add rsi, rdi
    rsi = t379;

    // 0x14192d4ce: imul r9, rcx
    r9 = t380;

    // 0x14192d4d2: add r9, qword ptr [rbp - 0x180]
    r9 = t381;

    // 0x14192d4d9: imul r9, qword ptr [rbp - 0x90]
    r9 = t382;

    // 0x14192d4eb: xor rdi, qword ptr [rbp - 0x38]
    rdi = t383;

    // 0x14192d4f9: imul r8, rdi
    r8 = t384;

    // 0x14192d4fd: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3783;

    // 0x14192d504: add rdx, rcx
    rdx = t385;

    // 0x14192d507: add r8, rcx
    r8 = t386;

    // 0x14192d50a: sub rdx, r9
    rdx = t387;

    // 0x14192d511: sub r8, r9
    r8 = t388;

    // 0x14192d514: sub r8, rdx
    r8 = v9677;

    // 0x14192d521: add rdi, r8
    rdi = t389;

    // 0x14192d524: add rsi, r9
    rsi = t390;

    // 0x14192d527: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3804;

    // 0x14192d52e: sub rcx, r9
    rcx = t391;

    // 0x14192d531: add rsi, rdx
    rsi = v9703;

    // 0x14192d534: sub rcx, rdx
    rcx = v9713;

    // 0x14192d53b: add rsi, rdi
    rsi = v9721;

    // 0x14192d53e: sub rcx, rdi
    rcx = v9729;

    // 0x14192d545: add rcx, rsi
    rcx = v9741;

    // 0x14192d550: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8076;

    // 0x14192d554: or rcx, r15
    rcx = t392;

    // 0x14192d557: or rcx, r13
    rcx = v9782;

    // 0x14192d55a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3259;

    // 0x14192d55e: sub rdx, rax
    rdx = t393;

    // 0x14192d561: imul rdx, rcx
    rdx = t394;

    // 0x14192d565: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3726;

    // 0x14192d56c: sub rsi, rax
    rsi = t395;

    // 0x14192d56f: add rax, rdx
    rax = t396;

    // 0x14192d572: sub rsi, rdx
    rsi = t397;

    // 0x14192d579: add rsi, rax
    rsi = v9820;

    // 0x14192d584: mov rax, qword ptr [rbp - 0xf8]
    rax = v3272;

    // 0x14192d58b: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3937;

    // 0x14192d592: sub rcx, rax
    rcx = t398;

    // 0x14192d599: add rcx, rax
    rcx = v9859;

    // 0x14192d5a4: mov rax, qword ptr [rbp - 0xa0]
    rax = v3285;

    // 0x14192d5ab: mov r8, qword ptr [rbp - 0x168]
    r8 = v4457;

    // 0x14192d5b2: sub rax, r8
    rax = t399;

    // 0x14192d5b5: imul rax, qword ptr [rbp - 0x20]
    rax = t400;

    // 0x14192d5ba: add rax, r8
    rax = t401;

    // 0x14192d5cf: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3114;

    // 0x14192d5d9: add rdx, qword ptr [rbp - 0x130]
    rdx = t402;

    // 0x14192d5ed: add rax, qword ptr [rbp - 0x128]
    rax = t403;

    // 0x14192d5f4: mov esi, eax
    rsi = t404;

    // 0x14192d5f6: sub esi, edx
    rsi = t405;

    // 0x14192d5f8: imul esi, dword ptr [rbp - 8]
    rsi = t406;

    // 0x14192d5fc: add esi, edx
    rsi = t407;

    // 0x14192d608: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x14192d623: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4442;

    // 0x14192d633: sub ebx, esi
    rbx = t408;

    // 0x14192d635: add ebx, 0xb7dcc691
    rbx = t409;

    // 0x14192d63f: add ebx, esi
    rbx = t407;

    // 0x14192d64e: add r10, qword ptr [rbp - 0x88]
    r10 = t410;

    // 0x14192d655: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2919;

    // 0x14192d65b: mov r11d, dword ptr [rbp - 0xc4]
    r11 = t411;

    // 0x14192d665: mov r14d, dword ptr [rbp - 0x78]
    r14 = t412;

    // 0x14192d669: and r14d, dword ptr [rbp - 0xc8]
    r14 = t413;

    // 0x14192d673: mov esi, r10d
    rsi = t414;

    // 0x14192d676: sub esi, ebx
    rsi = t415;

    // 0x14192d678: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6932;

    // 0x14192d682: sub r11d, ebx
    r11 = t416;

    // 0x14192d685: add ebx, esi
    rbx = t407;

    // 0x14192d687: sub r11d, esi
    r11 = t416;

    // 0x14192d693: add r11d, ebx
    r11 = t407;

    // 0x14192d69e: shr rdx, 0x20
    rdx = t417;

    // 0x14192d6a2: shr rax, 0x20
    rax = t418;

    // 0x14192d6a6: sub eax, edx
    rax = t419;

    // 0x14192d6a8: imul eax, dword ptr [rbp - 8]
    rax = t420;

    // 0x14192d6ac: add eax, edx
    rax = t421;

    // 0x14192d6b8: mov r11, qword ptr [rbp - 0x50]
    r11 = v3181;

    // 0x14192d6c4: sub ebx, eax
    rbx = t422;

    // 0x14192d6ca: add ebx, eax
    rbx = t421;

    // 0x14192d6cc: shr r10, 0x20
    r10 = t423;

    // 0x14192d6d0: sub r10d, ebx
    r10 = t424;

    // 0x14192d6db: sub r8d, ebx
    r8 = t425;

    // 0x14192d6de: add ebx, r10d
    rbx = t421;

    // 0x14192d6e1: sub r8d, r10d
    r8 = t425;

    // 0x14192d6e8: add r8d, ebx
    r8 = t421;

    // 0x14192d715: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3114;

    // 0x14192d768: add rsi, qword ptr [rbp - 0x80]
    rsi = t426;

    // 0x14192d76c: mov edi, esi
    rdi = t427;

    // 0x14192d76e: sub edi, edx
    rdi = t428;

    // 0x14192d782: shr rsi, 0x20
    rsi = t429;

    // 0x14192d786: sub esi, eax
    rsi = t430;

    // 0x14192d7a0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3708;

    // 0x14192d7a4: imul rdx, rdi
    rdx = t431;

    // 0x14192d7b2: add rax, rdx
    rax = t432;

    // 0x14192d7b5: imul rax, qword ptr [rbp - 0x48]
    rax = v10583;

    // 0x14192d7ba: sub rdx, rax
    rdx = t433;

    // 0x14192d7c7: add rsi, rdx
    rsi = t434;

    // 0x14192d7ca: imul rsi, qword ptr [rbp - 8]
    rsi = t435;

    // 0x14192d7cf: sub rdx, rsi
    rdx = t436;

    // 0x14192d7dc: add r8, rdx
    r8 = t437;

    // 0x14192d7ee: imul rdi, r9
    rdi = t438;

    // 0x14192d7f2: sub rdx, r8
    rdx = v10617;

    // 0x14192d7f5: add r9, rdx
    r9 = t439;

    // 0x14192d7fc: sub rdx, r9
    rdx = v10645;

    // 0x14192d7ff: mov r10, r9
    r10 = v10661;

    // 0x14192d80c: add r9, rdx
    r9 = t440;

    // 0x14192d814: add rdi, r11
    rdi = t441;

    // 0x14192d817: add rdi, rax
    rdi = t442;

    // 0x14192d81a: add rdi, rsi
    rdi = t443;

    // 0x14192d81d: add rdi, r8
    rdi = v10705;

    // 0x14192d820: add rdi, r10
    rdi = v10713;

    // 0x14192d823: add rdi, r9
    rdi = v10721;

    // 0x14192d826: add rdi, qword ptr [r12]
    rdi = t444;

    // 0x14192d834: add rax, rdi
    rax = t445;

    // 0x14192d83e: pop rbp
    rbp = v2057;

    // 0x14044348a: mov rsp, r12
    rsp = v8998;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9011;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9024;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9037;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9050;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8144;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9329;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9531;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9566;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9761;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9840;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9875;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9910;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044349a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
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
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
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
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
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
    *(uint8_t*)0x7fff001feecf = t467;
    *(uint8_t*)0x7fff001feece = t468;
    *(uint8_t*)0x7fff001feecd = t469;
    *(uint8_t*)0x7fff001feecc = t470;
    *(uint8_t*)0x7fff001feecb = t471;
    *(uint8_t*)0x7fff001feeca = t472;
    *(uint8_t*)0x7fff001feec9 = t473;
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
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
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
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t488;
    *(uint8_t*)0x7fff001fef3e = t489;
    *(uint8_t*)0x7fff001fef3d = t490;
    *(uint8_t*)0x7fff001fef3c = t491;
    *(uint8_t*)0x7fff001fef3b = t492;
    *(uint8_t*)0x7fff001fef3a = t493;
    *(uint8_t*)0x7fff001fef39 = t494;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t495;
    *(uint8_t*)0x7fff001fef46 = t496;
    *(uint8_t*)0x7fff001fef45 = t497;
    *(uint8_t*)0x7fff001fef44 = t498;
    *(uint8_t*)0x7fff001fef43 = t499;
    *(uint8_t*)0x7fff001fef42 = t500;
    *(uint8_t*)0x7fff001fef41 = t501;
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
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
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
    *(uint8_t*)0x7fff001fef97 = t509;
    *(uint8_t*)0x7fff001fef96 = t510;
    *(uint8_t*)0x7fff001fef95 = t511;
    *(uint8_t*)0x7fff001fef94 = t512;
    *(uint8_t*)0x7fff001fef93 = t513;
    *(uint8_t*)0x7fff001fef92 = t514;
    *(uint8_t*)0x7fff001fef91 = t515;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t516;
    *(uint8_t*)0x7fff001fef9e = t517;
    *(uint8_t*)0x7fff001fef9d = t518;
    *(uint8_t*)0x7fff001fef9c = t519;
    *(uint8_t*)0x7fff001fef9b = t520;
    *(uint8_t*)0x7fff001fef9a = t521;
    *(uint8_t*)0x7fff001fef99 = t522;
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
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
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

    // 0x1403e6837: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a78392: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a783a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14192bed3: push rbp
    *(uint8_t*)0x7fff001fee37 = t502;
    *(uint8_t*)0x7fff001fee36 = t503;
    *(uint8_t*)0x7fff001fee35 = t504;
    *(uint8_t*)0x7fff001fee34 = t505;
    *(uint8_t*)0x7fff001fee33 = t506;
    *(uint8_t*)0x7fff001fee32 = t507;
    *(uint8_t*)0x7fff001fee31 = t508;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14192bee6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14192bf01: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd7451f891e81723e;

    // 0x14192bf04: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x97;
    *(uint8_t*)0x7fff001fee1e = 0x7d;
    *(uint8_t*)0x7fff001fee1d = 0x57;
    *(uint8_t*)0x7fff001fee1c = 0x14;
    *(uint8_t*)0x7fff001fee1b = 0x1c;
    *(uint8_t*)0x7fff001fee1a = 0xc0;
    *(uint8_t*)0x7fff001fee19 = 0x94;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x14192bf3d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xa0;

    // 0x14192bf84: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xa8;

    // 0x14192bf9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x14192bfa9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x14192bfac: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2849;

    // 0x14192bfb6: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x14192bfd5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x14192bfe3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x2;
    *(uint8_t*)0x7fff001fed76 = 0xb5;
    *(uint8_t*)0x7fff001fed75 = 0xd2;
    *(uint8_t*)0x7fff001fed74 = 0x59;
    *(uint8_t*)0x7fff001fed73 = 0x96;
    *(uint8_t*)0x7fff001fed72 = 0x2c;
    *(uint8_t*)0x7fff001fed71 = 0xfd;
    *(uint64_t*)0x7fff001fed70 = v3114;

    // 0x14192bfef: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t530;
    *(uint8_t*)0x7fff001feda6 = t531;
    *(uint8_t*)0x7fff001feda5 = t532;
    *(uint8_t*)0x7fff001feda4 = t533;
    *(uint8_t*)0x7fff001feda3 = t534;
    *(uint8_t*)0x7fff001feda2 = t535;
    *(uint8_t*)0x7fff001feda1 = t536;
    *(uint64_t*)0x7fff001feda0 = v3127;

    // 0x14192bffb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t537;
    *(uint8_t*)0x7fff001fed7e = t538;
    *(uint8_t*)0x7fff001fed7d = t539;
    *(uint8_t*)0x7fff001fed7c = t540;
    *(uint8_t*)0x7fff001fed7b = t541;
    *(uint8_t*)0x7fff001fed7a = t542;
    *(uint8_t*)0x7fff001fed79 = t543;
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x14192c007: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3153;

    // 0x14192c018: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t544;
    *(uint8_t*)0x7fff001fedfe = t545;
    *(uint8_t*)0x7fff001fedfd = t546;
    *(uint8_t*)0x7fff001fedfc = t547;
    *(uint8_t*)0x7fff001fedfb = t548;
    *(uint8_t*)0x7fff001fedfa = t549;
    *(uint8_t*)0x7fff001fedf9 = t550;
    *(uint64_t*)0x7fff001fedf8 = v3168;

    // 0x14192c024: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3181;

    // 0x14192c030: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t551;
    *(uint8_t*)0x7fff001fed5e = t552;
    *(uint8_t*)0x7fff001fed5d = t553;
    *(uint8_t*)0x7fff001fed5c = t554;
    *(uint8_t*)0x7fff001fed5b = t555;
    *(uint8_t*)0x7fff001fed5a = t556;
    *(uint8_t*)0x7fff001fed59 = t557;
    *(uint64_t*)0x7fff001fed58 = v3194;

    // 0x14192c03f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3207;

    // 0x14192c04e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t558;
    *(uint8_t*)0x7fff001fed46 = t559;
    *(uint8_t*)0x7fff001fed45 = t560;
    *(uint8_t*)0x7fff001fed44 = t561;
    *(uint8_t*)0x7fff001fed43 = t562;
    *(uint8_t*)0x7fff001fed42 = t563;
    *(uint8_t*)0x7fff001fed41 = t564;
    *(uint64_t*)0x7fff001fed40 = v3220;

    // 0x14192c05d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint64_t*)0x7fff001fee10 = v3233;

    // 0x14192c069: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v3246;

    // 0x14192c078: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t579;
    *(uint8_t*)0x7fff001fedc6 = t580;
    *(uint8_t*)0x7fff001fedc5 = t581;
    *(uint8_t*)0x7fff001fedc4 = t582;
    *(uint8_t*)0x7fff001fedc3 = t583;
    *(uint8_t*)0x7fff001fedc2 = t584;
    *(uint8_t*)0x7fff001fedc1 = t585;
    *(uint64_t*)0x7fff001fedc0 = v3259;

    // 0x14192c084: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t586;
    *(uint8_t*)0x7fff001fed3e = t587;
    *(uint8_t*)0x7fff001fed3d = t588;
    *(uint8_t*)0x7fff001fed3c = t589;
    *(uint8_t*)0x7fff001fed3b = t590;
    *(uint8_t*)0x7fff001fed3a = t591;
    *(uint8_t*)0x7fff001fed39 = t592;
    *(uint64_t*)0x7fff001fed38 = v3272;

    // 0x14192c093: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t593;
    *(uint8_t*)0x7fff001fed96 = t594;
    *(uint8_t*)0x7fff001fed95 = t595;
    *(uint8_t*)0x7fff001fed94 = t596;
    *(uint8_t*)0x7fff001fed93 = t597;
    *(uint8_t*)0x7fff001fed92 = t598;
    *(uint8_t*)0x7fff001fed91 = t599;
    *(uint64_t*)0x7fff001fed90 = v3285;

    // 0x14192c09a: mov qword ptr [rcx + r11], rsi
    *(uint64_t*)0x7fff001fec88 = v2936;

    // 0x14192c0cd: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14192c114: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t600;
    *(uint8_t*)0x7fff001fee06 = t601;
    *(uint8_t*)0x7fff001fee05 = t602;
    *(uint8_t*)0x7fff001fee04 = t603;
    *(uint8_t*)0x7fff001fee03 = t604;
    *(uint8_t*)0x7fff001fee02 = t605;
    *(uint8_t*)0x7fff001fee01 = t606;
    *(uint64_t*)0x7fff001fee00 = v3166;

    // 0x14192c168: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t607;
    *(uint8_t*)0x7fff001fedee = t608;
    *(uint8_t*)0x7fff001feded = t609;
    *(uint8_t*)0x7fff001fedec = t610;
    *(uint8_t*)0x7fff001fedeb = t611;
    *(uint8_t*)0x7fff001fedea = t612;
    *(uint8_t*)0x7fff001fede9 = t613;
    *(uint64_t*)0x7fff001fede8 = v3430;

    // 0x14192c184: cmp rax, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x14192c18a: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3618;

    // 0x14192c1a7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3649;

    // 0x14192c1c0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3678;

    // 0x14192c1cf: and r14d, edx
    *(bytes<0>*)<sym> = t615;

    // 0x14192c1d2: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v3708;

    // 0x14192c1da: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x3e;
    *(uint8_t*)0x7fff001fec96 = 0xb1;
    *(uint8_t*)0x7fff001fec95 = 0x1f;
    *(uint8_t*)0x7fff001fec94 = 0xf1;
    *(uint8_t*)0x7fff001fec93 = 0x2f;
    *(uint8_t*)0x7fff001fec92 = 0x38;
    *(uint8_t*)0x7fff001fec91 = 0xae;
    *(uint64_t*)0x7fff001fec90 = v3726;

    // 0x14192c1ef: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t623;
    *(uint8_t*)0x7fff001fecbe = t624;
    *(uint8_t*)0x7fff001fecbd = t625;
    *(uint8_t*)0x7fff001fecbc = t626;
    *(uint8_t*)0x7fff001fecbb = t627;
    *(uint8_t*)0x7fff001fecba = t628;
    *(uint8_t*)0x7fff001fecb9 = t629;
    *(uint64_t*)0x7fff001fecb8 = v3743;

    // 0x14192c204: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t630;
    *(uint8_t*)0x7fff001fecb6 = t631;
    *(uint8_t*)0x7fff001fecb5 = t632;
    *(uint8_t*)0x7fff001fecb4 = t633;
    *(uint8_t*)0x7fff001fecb3 = t634;
    *(uint8_t*)0x7fff001fecb2 = t635;
    *(uint8_t*)0x7fff001fecb1 = t636;
    *(uint64_t*)0x7fff001fecb0 = v3760;

    // 0x14192c21f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t637;
    *(uint8_t*)0x7fff001fecae = t638;
    *(uint8_t*)0x7fff001fecad = t639;
    *(uint8_t*)0x7fff001fecac = t640;
    *(uint8_t*)0x7fff001fecab = t641;
    *(uint8_t*)0x7fff001fecaa = t642;
    *(uint8_t*)0x7fff001feca9 = t643;
    *(uint64_t*)0x7fff001feca8 = v3783;

    // 0x14192c22e: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t644;
    *(uint8_t*)0x7fff001feca6 = t645;
    *(uint8_t*)0x7fff001feca5 = t646;
    *(uint8_t*)0x7fff001feca4 = t647;
    *(uint8_t*)0x7fff001feca3 = t648;
    *(uint8_t*)0x7fff001feca2 = t649;
    *(uint8_t*)0x7fff001feca1 = t650;
    *(uint64_t*)0x7fff001feca0 = v3804;

    // 0x14192c24b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x31537d000;

    // 0x14192c273: cmp rcx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xc8;

    // 0x14192c28e: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x3e;
    *(uint8_t*)0x7fff001fec9e = 0xb1;
    *(uint8_t*)0x7fff001fec9d = 0x1f;
    *(uint8_t*)0x7fff001fec9c = 0xf1;
    *(uint8_t*)0x7fff001fec9b = 0x2f;
    *(uint8_t*)0x7fff001fec9a = 0x38;
    *(uint8_t*)0x7fff001fec99 = 0xae;
    *(uint64_t*)0x7fff001fec98 = v3937;

    // 0x14192c2ab: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t651;
    *(uint8_t*)0x7fff001fecf6 = t652;
    *(uint8_t*)0x7fff001fecf5 = t653;
    *(uint8_t*)0x7fff001fecf4 = t654;
    *(uint8_t*)0x7fff001fecf3 = t655;
    *(uint8_t*)0x7fff001fecf2 = t656;
    *(uint8_t*)0x7fff001fecf1 = t657;
    *(uint64_t*)0x7fff001fecf0 = v3958;

    // 0x14192c2c2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x31537d000;

    // 0x14192c2f7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa9706cb7c282bd8;

    // 0x14192c31d: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4065;

    // 0x14192c337: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x31537d000;

    // 0x14192c368: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4208;

    // 0x14192c373: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x3e;
    *(uint8_t*)0x7fff001fecd6 = 0xb1;
    *(uint8_t*)0x7fff001fecd5 = 0x1f;
    *(uint8_t*)0x7fff001fecd4 = 0xf1;
    *(uint8_t*)0x7fff001fecd3 = 0x2f;
    *(uint8_t*)0x7fff001fecd2 = 0x38;
    *(uint8_t*)0x7fff001fecd1 = 0xae;
    *(uint64_t*)0x7fff001fecd0 = v4221;

    // 0x14192c388: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x3e;
    *(uint8_t*)0x7fff001fed56 = 0xb1;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0xf1;
    *(uint8_t*)0x7fff001fed53 = 0x2f;
    *(uint8_t*)0x7fff001fed52 = 0x38;
    *(uint8_t*)0x7fff001fed51 = 0xae;
    *(uint64_t*)0x7fff001fed50 = v4236;

    // 0x14192c3c8: cmp r10, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xe0;

    // 0x14192c42a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfbe26159f9c8f2a2;

    // 0x14192c431: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4442;

    // 0x14192c446: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x3e;
    *(uint8_t*)0x7fff001fecce = 0xb1;
    *(uint8_t*)0x7fff001feccd = 0x1f;
    *(uint8_t*)0x7fff001feccc = 0xf1;
    *(uint8_t*)0x7fff001feccb = 0x2f;
    *(uint8_t*)0x7fff001fecca = 0x38;
    *(uint8_t*)0x7fff001fecc9 = 0xae;
    *(uint64_t*)0x7fff001fecc8 = v4457;

    // 0x14192c457: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfbe26159f9c8f2a1;

    // 0x14192c47c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fec8f = t658;
    *(uint8_t*)0x7fff001fec8e = t659;
    *(uint8_t*)0x7fff001fec8d = t660;
    *(uint8_t*)0x7fff001fec8c = t661;
    *(uint8_t*)0x7fff001fec8b = t662;
    *(uint8_t*)0x7fff001fec8a = t663;
    *(uint8_t*)0x7fff001fec89 = t664;
    *(uint64_t*)0x7fff001fec88 = v4513;

    // 0x14192c4b8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec8f = t665;
    *(uint8_t*)0x7fff001fec8e = t666;
    *(uint8_t*)0x7fff001fec8d = t667;
    *(uint8_t*)0x7fff001fec8c = t668;
    *(uint8_t*)0x7fff001fec8b = t669;
    *(uint8_t*)0x7fff001fec8a = t670;
    *(uint8_t*)0x7fff001fec89 = t671;
    *(uint64_t*)0x7fff001fec88 = v4577;

    // 0x14192c4f7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec8f = t672;
    *(uint8_t*)0x7fff001fec8e = t673;
    *(uint8_t*)0x7fff001fec8d = t674;
    *(uint8_t*)0x7fff001fec8c = t675;
    *(uint8_t*)0x7fff001fec8b = t676;
    *(uint8_t*)0x7fff001fec8a = t677;
    *(uint8_t*)0x7fff001fec89 = t678;
    *(uint64_t*)0x7fff001fec88 = v4641;

    // 0x14192c533: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec88 = v4705;

    // 0x14192c56f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec8f = t679;
    *(uint8_t*)0x7fff001fec8e = t680;
    *(uint8_t*)0x7fff001fec8d = t681;
    *(uint8_t*)0x7fff001fec8c = t682;
    *(uint8_t*)0x7fff001fec8b = t683;
    *(uint8_t*)0x7fff001fec8a = t684;
    *(uint8_t*)0x7fff001fec89 = t685;
    *(uint64_t*)0x7fff001fec88 = v4769;

    // 0x14192c5c7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4872;

    // 0x14192c5f8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4932;

    // 0x14192c63a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4995;

    // 0x14192c6be: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x4e;
    *(uint8_t*)0x7fff001fed16 = 0x83;
    *(uint8_t*)0x7fff001fed15 = 0x77;
    *(uint8_t*)0x7fff001fed14 = 0xc;
    *(uint8_t*)0x7fff001fed13 = 0xc1;
    *(uint8_t*)0x7fff001fed12 = 0x7c;
    *(uint8_t*)0x7fff001fed11 = 0x55;
    *(uint64_t*)0x7fff001fed10 = v5159;

    // 0x14192c6f3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5218;

    // 0x14192c74f: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xba;
    *(uint8_t*)0x7fff001fedbe = 0x75;
    *(uint8_t*)0x7fff001fedbd = 0x84;
    *(uint8_t*)0x7fff001fedbc = 0xb5;
    *(uint64_t*)0x7fff001fedb8 = v5346;

    // 0x14192c764: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192c7a7: cmp qword ptr [rbp - 8], rsi
    *(bytes<0>*)<sym> = v5218;

    // 0x14192c7bf: mov qword ptr [rdx + r9], r14
    *(uint8_t*)0x7fff001fec8f = t686;
    *(uint8_t*)0x7fff001fec8e = t687;
    *(uint8_t*)0x7fff001fec8d = t688;
    *(uint8_t*)0x7fff001fec8c = t689;
    *(uint8_t*)0x7fff001fec8b = t690;
    *(uint8_t*)0x7fff001fec8a = t691;
    *(uint8_t*)0x7fff001fec89 = t692;
    *(uint64_t*)0x7fff001fec88 = v5486;

    // 0x14192c7c3: cmp r12, rsi
    *(bytes<0>*)<sym> = v5308;

    // 0x14192c7e1: cmp rbx, r13
    *(bytes<0>*)<sym> = v5324;

    // 0x14192c7f8: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x51;
    *(uint8_t*)0x7fff001fecfe = 0x5a;
    *(uint8_t*)0x7fff001fecfd = 0x8;
    *(uint8_t*)0x7fff001fecfc = 0xd0;
    *(uint8_t*)0x7fff001fecfb = 0x96;
    *(uint8_t*)0x7fff001fecfa = 0x27;
    *(uint8_t*)0x7fff001fecf9 = 0xa3;
    *(uint64_t*)0x7fff001fecf8 = v5598;

    // 0x14192c87f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0x5a;
    *(uint8_t*)0x7fff001fed1d = 0x8;
    *(uint8_t*)0x7fff001fed1c = 0xd0;
    *(uint8_t*)0x7fff001fed1b = 0x96;
    *(uint8_t*)0x7fff001fed1a = 0x27;
    *(uint8_t*)0x7fff001fed19 = 0xa3;
    *(uint64_t*)0x7fff001fed18 = v5746;

    // 0x14192c8bd: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t693;
    *(uint8_t*)0x7fff001fed06 = t694;
    *(uint8_t*)0x7fff001fed05 = t695;
    *(uint8_t*)0x7fff001fed04 = t696;
    *(uint8_t*)0x7fff001fed03 = t697;
    *(uint8_t*)0x7fff001fed02 = t698;
    *(uint8_t*)0x7fff001fed01 = t699;
    *(uint64_t*)0x7fff001fed00 = v5818;

    // 0x14192c9a1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6077;

    // 0x14192c9c1: and ecx, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x14192c9c7: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t701;
    *(uint8_t*)0x7fff001fee2e = t702;
    *(uint8_t*)0x7fff001fee2d = t703;
    *(uint8_t*)0x7fff001fee2c = t704;
    *(uint8_t*)0x7fff001fee2b = t705;
    *(uint8_t*)0x7fff001fee2a = t706;
    *(uint8_t*)0x7fff001fee29 = t707;
    *(uint64_t*)0x7fff001fee28 = v6121;

    // 0x14192c9fa: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t708;
    *(uint8_t*)0x7fff001fed0e = t709;
    *(uint8_t*)0x7fff001fed0d = t710;
    *(uint8_t*)0x7fff001fed0c = t711;
    *(uint8_t*)0x7fff001fed0b = t712;
    *(uint8_t*)0x7fff001fed0a = t713;
    *(uint8_t*)0x7fff001fed09 = t714;
    *(uint64_t*)0x7fff001fed08 = v6192;

    // 0x14192ca98: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6377;

    // 0x14192caa0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6390;

    // 0x14192cab4: cmp r8, rcx
    *(bytes<0>*)<sym> = t715;

    // 0x14192caf7: cmp r11, rcx
    *(bytes<0>*)<sym> = t716;

    // 0x14192cb3e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fec8f = t717;
    *(uint8_t*)0x7fff001fec8e = t718;
    *(uint8_t*)0x7fff001fec8d = t719;
    *(uint8_t*)0x7fff001fec8c = t720;
    *(uint8_t*)0x7fff001fec8b = t721;
    *(uint8_t*)0x7fff001fec8a = t722;
    *(uint8_t*)0x7fff001fec89 = t723;
    *(uint64_t*)0x7fff001fec88 = v6552;

    // 0x14192cb58: cmp r11, rcx
    *(bytes<0>*)<sym> = t724;

    // 0x14192cb5e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6602;

    // 0x14192cba0: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fec8f = t725;
    *(uint8_t*)0x7fff001fec8e = t726;
    *(uint8_t*)0x7fff001fec8d = t727;
    *(uint8_t*)0x7fff001fec8c = t728;
    *(uint8_t*)0x7fff001fec8b = t729;
    *(uint8_t*)0x7fff001fec8a = t730;
    *(uint8_t*)0x7fff001fec89 = t731;
    *(uint64_t*)0x7fff001fec88 = v6659;

    // 0x14192cc7a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6932;

    // 0x14192ccad: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t732;
    *(uint8_t*)0x7fff001fedae = t733;
    *(uint8_t*)0x7fff001fedad = t734;
    *(uint8_t*)0x7fff001fedac = t735;
    *(uint8_t*)0x7fff001fedab = t736;
    *(uint8_t*)0x7fff001fedaa = t737;
    *(uint8_t*)0x7fff001feda9 = t738;
    *(uint64_t*)0x7fff001feda8 = v7001;

    // 0x14192cd5a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7192;

    // 0x14192cd71: cmp rdx, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x14192cd77: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t740;
    *(uint32_t*)0x7fff001fed68 = t741;

    // 0x14192cdbb: cmp r11, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x14192cdc1: mov r14d, edx
    *(bytes<0>*)<sym> = t743;

    // 0x14192cdc4: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t744;
    *(uint32_t*)0x7fff001fed6c = t743;

    // 0x14192cdd0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t745;
    *(uint8_t*)0x7fff001fed26 = t746;
    *(uint8_t*)0x7fff001fed25 = t747;
    *(uint8_t*)0x7fff001fed24 = t748;
    *(uint8_t*)0x7fff001fed23 = t749;
    *(uint8_t*)0x7fff001fed22 = t750;
    *(uint8_t*)0x7fff001fed21 = t751;
    *(uint64_t*)0x7fff001fed20 = v7041;

    // 0x14192ce0b: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fec8f = 0xf0;
    *(uint8_t*)0x7fff001fec8e = 0xe9;
    *(uint8_t*)0x7fff001fec8d = 0x16;
    *(uint8_t*)0x7fff001fec8c = 0x3e;
    *(uint8_t*)0x7fff001fec8b = 0xb;
    *(uint8_t*)0x7fff001fec8a = 0x9a;
    *(uint8_t*)0x7fff001fec89 = 0x4f;
    *(uint64_t*)0x7fff001fec88 = v7391;

    // 0x14192ce23: cmp r11, rcx
    *(bytes<0>*)<sym> = t752;

    // 0x14192ce2e: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t753;

    // 0x14192ce34: and edx, ecx
    *(bytes<0>*)<sym> = t754;

    // 0x14192ce67: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t755;
    *(uint8_t*)0x7fff001fedb6 = t756;
    *(uint8_t*)0x7fff001fedb5 = t757;
    *(uint8_t*)0x7fff001fedb4 = t758;
    *(uint8_t*)0x7fff001fedb3 = t759;
    *(uint8_t*)0x7fff001fedb2 = t760;
    *(uint8_t*)0x7fff001fedb1 = t761;
    *(uint64_t*)0x7fff001fedb0 = v7513;

    // 0x14192ceb3: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t762;
    *(uint8_t*)0x7fff001fed2e = t763;
    *(uint8_t*)0x7fff001fed2d = t764;
    *(uint8_t*)0x7fff001fed2c = t765;
    *(uint8_t*)0x7fff001fed2b = t766;
    *(uint8_t*)0x7fff001fed2a = t767;
    *(uint8_t*)0x7fff001fed29 = t768;
    *(uint64_t*)0x7fff001fed28 = v7625;

    // 0x14192cf7e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t769;
    *(uint8_t*)0x7fff001fed36 = t770;
    *(uint8_t*)0x7fff001fed35 = t771;
    *(uint8_t*)0x7fff001fed34 = t772;
    *(uint8_t*)0x7fff001fed33 = t773;
    *(uint8_t*)0x7fff001fed32 = t774;
    *(uint8_t*)0x7fff001fed31 = t775;
    *(uint64_t*)0x7fff001fed30 = v7876;

    // 0x14192cf8b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t776;
    *(uint8_t*)0x7fff001feda6 = t777;
    *(uint8_t*)0x7fff001feda5 = t778;
    *(uint8_t*)0x7fff001feda4 = t779;
    *(uint8_t*)0x7fff001feda3 = t780;
    *(uint8_t*)0x7fff001feda2 = t781;
    *(uint8_t*)0x7fff001feda1 = t782;
    *(uint64_t*)0x7fff001feda0 = v7764;

    // 0x14192cfaa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v7943;

    // 0x14192cfc2: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t783;
    *(uint8_t*)0x7fff001fee16 = t784;
    *(uint8_t*)0x7fff001fee15 = t785;
    *(uint8_t*)0x7fff001fee14 = t786;
    *(uint8_t*)0x7fff001fee13 = t787;
    *(uint8_t*)0x7fff001fee12 = t788;
    *(uint8_t*)0x7fff001fee11 = t789;
    *(uint64_t*)0x7fff001fee10 = v7974;

    // 0x14192cfcd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t790;
    *(uint8_t*)0x7fff001fed7e = t791;
    *(uint8_t*)0x7fff001fed7d = t792;
    *(uint8_t*)0x7fff001fed7c = t793;
    *(uint8_t*)0x7fff001fed7b = t794;
    *(uint8_t*)0x7fff001fed7a = t795;
    *(uint8_t*)0x7fff001fed79 = t796;
    *(uint64_t*)0x7fff001fed78 = v7996;

    // 0x14192cfde: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7874;

    // 0x14192cfe5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t797;
    *(uint8_t*)0x7fff001fedde = t798;
    *(uint8_t*)0x7fff001feddd = t799;
    *(uint8_t*)0x7fff001feddc = t800;
    *(uint8_t*)0x7fff001feddb = t801;
    *(uint8_t*)0x7fff001fedda = t802;
    *(uint8_t*)0x7fff001fedd9 = t803;
    *(uint64_t*)0x7fff001fedd8 = v8040;

    // 0x14192d005: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t804;
    *(uint8_t*)0x7fff001fee06 = t805;
    *(uint8_t*)0x7fff001fee05 = t806;
    *(uint8_t*)0x7fff001fee04 = t807;
    *(uint8_t*)0x7fff001fee03 = t808;
    *(uint8_t*)0x7fff001fee02 = t809;
    *(uint8_t*)0x7fff001fee01 = t810;
    *(uint64_t*)0x7fff001fee00 = v8076;

    // 0x14192d109: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t811;
    *(uint8_t*)0x7fff001fedfe = t812;
    *(uint8_t*)0x7fff001fedfd = t813;
    *(uint8_t*)0x7fff001fedfc = t814;
    *(uint8_t*)0x7fff001fedfb = t815;
    *(uint8_t*)0x7fff001fedfa = t816;
    *(uint8_t*)0x7fff001fedf9 = t817;
    *(uint64_t*)0x7fff001fedf8 = v8344;

    // 0x14192d13c: lea edi, [rcx + r13]
    *(bytes<0>*)<sym> = t818;

    // 0x14192d140: and edi, ebx
    *(bytes<0>*)<sym> = t819;

    // 0x14192d159: cmp r11d, edi
    *(bytes<0>*)<sym> = t820;

    // 0x14192d160: add r9d, r8d
    *(bytes<0>*)<sym> = t821;

    // 0x14192d163: add r12d, r9d
    *(bytes<0>*)<sym> = t822;

    // 0x14192d166: and ebx, r12d
    *(bytes<0>*)<sym> = t823;

    // 0x14192d17b: add ecx, r11d
    *(bytes<0>*)<sym> = t824;

    // 0x14192d181: cmp r10d, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x14192d18b: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t826;

    // 0x14192d196: and r10d, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x14192d199: or r10d, r11d
    *(bytes<0>*)<sym> = t828;

    // 0x14192d19c: add r10d, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x14192d1fc: or ecx, eax
    *(bytes<0>*)<sym> = t830;

    // 0x14192d1fe: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t831;

    // 0x14192d208: sub r8d, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x14192d215: and edi, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x14192d217: and r8d, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x14192d22b: lea r10d, [rsi + r12]
    *(bytes<0>*)<sym> = t835;

    // 0x14192d22f: or esi, r12d
    *(bytes<0>*)<sym> = t836;

    // 0x14192d235: cmp ebx, edi
    *(bytes<0>*)<sym> = t837;

    // 0x14192d23d: cmp r8d, edi
    *(bytes<0>*)<sym> = t838;

    // 0x14192d25b: mov qword ptr [rdi + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v8821;

    // 0x14192d25f: add r10d, r14d
    *(bytes<0>*)<sym> = t839;

    // 0x14192d265: and edi, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x14192d267: sub r10d, esi
    *(bytes<0>*)<sym> = t841;

    // 0x14192d26a: sub r10d, ebx
    *(bytes<0>*)<sym> = t842;

    // 0x14192d26d: and ecx, r10d
    *(bytes<0>*)<sym> = t843;

    // 0x14192d286: or r11d, r10d
    *(bytes<0>*)<sym> = t844;

    // 0x14192d28b: cmp r9d, edi
    *(bytes<0>*)<sym> = t845;

    // 0x14192d291: add r12d, r14d
    *(bytes<0>*)<sym> = t846;

    // 0x14192d297: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t847;

    // 0x14192d2a2: and r9d, r14d
    *(bytes<0>*)<sym> = t848;

    // 0x14192d2a5: or r9d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x14192d2aa: cmp ecx, edi
    *(bytes<0>*)<sym> = t850;

    // 0x14192d2cc: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t851;
    *(uint8_t*)0x7fff001fee46 = t852;
    *(uint8_t*)0x7fff001fee45 = t853;
    *(uint8_t*)0x7fff001fee44 = t854;
    *(uint8_t*)0x7fff001fee43 = t855;
    *(uint8_t*)0x7fff001fee42 = t856;
    *(uint8_t*)0x7fff001fee41 = t857;
    *(uint64_t*)0x7fff001fee40 = v8996;

    // 0x14192d2d7: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t858;
    *(uint8_t*)0x7fff001fee4e = t859;
    *(uint8_t*)0x7fff001fee4d = t860;
    *(uint8_t*)0x7fff001fee4c = t861;
    *(uint8_t*)0x7fff001fee4b = t862;
    *(uint8_t*)0x7fff001fee4a = t863;
    *(uint8_t*)0x7fff001fee49 = t864;
    *(uint64_t*)0x7fff001fee48 = v9011;

    // 0x14192d2e3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t865;
    *(uint8_t*)0x7fff001fee76 = t866;
    *(uint8_t*)0x7fff001fee75 = t867;
    *(uint8_t*)0x7fff001fee74 = t868;
    *(uint8_t*)0x7fff001fee73 = t869;
    *(uint8_t*)0x7fff001fee72 = t870;
    *(uint8_t*)0x7fff001fee71 = t871;
    *(uint64_t*)0x7fff001fee70 = v9024;

    // 0x14192d2ef: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9037;

    // 0x14192d2f8: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t872;
    *(uint8_t*)0x7fff001fee96 = t873;
    *(uint8_t*)0x7fff001fee95 = t874;
    *(uint8_t*)0x7fff001fee94 = t875;
    *(uint8_t*)0x7fff001fee93 = t876;
    *(uint8_t*)0x7fff001fee92 = t877;
    *(uint8_t*)0x7fff001fee91 = t878;
    *(uint64_t*)0x7fff001fee90 = v9050;

    // 0x14192d2fd: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t879;
    *(uint8_t*)0x7fff001feece = t880;
    *(uint8_t*)0x7fff001feecd = t881;
    *(uint8_t*)0x7fff001feecc = t882;
    *(uint8_t*)0x7fff001feecb = t883;
    *(uint8_t*)0x7fff001feeca = t884;
    *(uint8_t*)0x7fff001feec9 = t885;
    *(uint64_t*)0x7fff001feec8 = v8144;

    // 0x14192d308: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t886;
    *(uint8_t*)0x7fff001feeee = t887;
    *(uint8_t*)0x7fff001feeed = t888;
    *(uint8_t*)0x7fff001feeec = t889;
    *(uint8_t*)0x7fff001feeeb = t890;
    *(uint8_t*)0x7fff001feeea = t891;
    *(uint8_t*)0x7fff001feee9 = t892;
    *(uint64_t*)0x7fff001feee8 = v8682;

    // 0x14192d310: add esi, ebx
    *(bytes<0>*)<sym> = t893;

    // 0x14192d312: neg esi
    *(bytes<0>*)<sym> = t894;

    // 0x14192d316: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t895;

    // 0x14192d31f: and edx, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x14192d321: or edx, eax
    *(bytes<0>*)<sym> = t897;

    // 0x14192d323: add edx, r11d
    *(bytes<0>*)<sym> = t898;

    // 0x14192d329: add eax, r10d
    *(bytes<0>*)<sym> = t899;

    // 0x14192d32c: add eax, r9d
    *(bytes<0>*)<sym> = t900;

    // 0x14192d32f: sub eax, edx
    *(bytes<0>*)<sym> = t901;

    // 0x14192d3c2: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t902;
    *(uint8_t*)0x7fff001fef2e = t903;
    *(uint8_t*)0x7fff001fef2d = t904;
    *(uint8_t*)0x7fff001fef2c = t905;
    *(uint8_t*)0x7fff001fef2b = t906;
    *(uint8_t*)0x7fff001fef2a = t907;
    *(uint8_t*)0x7fff001fef29 = t908;
    *(uint64_t*)0x7fff001fef28 = v9329;

    // 0x14192d44e: mov r11d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t909;

    // 0x14192d46f: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t910;
    *(uint8_t*)0x7fff001fef36 = t911;
    *(uint8_t*)0x7fff001fef35 = t912;
    *(uint8_t*)0x7fff001fef34 = t913;
    *(uint8_t*)0x7fff001fef33 = t914;
    *(uint8_t*)0x7fff001fef32 = t915;
    *(uint8_t*)0x7fff001fef31 = t916;
    *(uint64_t*)0x7fff001fef30 = v9531;

    // 0x14192d48f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t917;
    *(uint8_t*)0x7fff001fef3e = t918;
    *(uint8_t*)0x7fff001fef3d = t919;
    *(uint8_t*)0x7fff001fef3c = t920;
    *(uint8_t*)0x7fff001fef3b = t921;
    *(uint8_t*)0x7fff001fef3a = t922;
    *(uint8_t*)0x7fff001fef39 = t923;
    *(uint64_t*)0x7fff001fef38 = v9566;

    // 0x14192d548: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t924;
    *(uint8_t*)0x7fff001fef66 = t925;
    *(uint8_t*)0x7fff001fef65 = t926;
    *(uint8_t*)0x7fff001fef64 = t927;
    *(uint8_t*)0x7fff001fef63 = t928;
    *(uint8_t*)0x7fff001fef62 = t929;
    *(uint8_t*)0x7fff001fef61 = t930;
    *(uint64_t*)0x7fff001fef60 = v9761;

    // 0x14192d57c: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t931;
    *(uint8_t*)0x7fff001fef96 = t932;
    *(uint8_t*)0x7fff001fef95 = t933;
    *(uint8_t*)0x7fff001fef94 = t934;
    *(uint8_t*)0x7fff001fef93 = t935;
    *(uint8_t*)0x7fff001fef92 = t936;
    *(uint8_t*)0x7fff001fef91 = t937;
    *(uint64_t*)0x7fff001fef90 = v9840;

    // 0x14192d59c: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t938;
    *(uint8_t*)0x7fff001fef9e = t939;
    *(uint8_t*)0x7fff001fef9d = t940;
    *(uint8_t*)0x7fff001fef9c = t941;
    *(uint8_t*)0x7fff001fef9b = t942;
    *(uint8_t*)0x7fff001fef9a = t943;
    *(uint8_t*)0x7fff001fef99 = t944;
    *(uint64_t*)0x7fff001fef98 = v9875;

    // 0x14192d5bd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t945;
    *(uint8_t*)0x7fff001fefb6 = t946;
    *(uint8_t*)0x7fff001fefb5 = t947;
    *(uint8_t*)0x7fff001fefb4 = t948;
    *(uint8_t*)0x7fff001fefb3 = t949;
    *(uint8_t*)0x7fff001fefb2 = t950;
    *(uint8_t*)0x7fff001fefb1 = t951;
    *(uint64_t*)0x7fff001fefb0 = v9910;

    // 0x14192d5f4: mov esi, eax
    *(bytes<0>*)<sym> = t952;

    // 0x14192d5f6: sub esi, edx
    *(bytes<0>*)<sym> = t953;

    // 0x14192d5f8: imul esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t954;

    // 0x14192d5fc: add esi, edx
    *(bytes<0>*)<sym> = t955;

    // 0x14192d633: sub ebx, esi
    *(bytes<0>*)<sym> = t956;

    // 0x14192d635: add ebx, 0xb7dcc691
    *(bytes<0>*)<sym> = t957;

    // 0x14192d65b: mov r11d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t743;

    // 0x14192d665: mov r14d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t753;

    // 0x14192d669: and r14d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t958;

    // 0x14192d673: mov esi, r10d
    *(bytes<0>*)<sym> = t959;

    // 0x14192d676: sub esi, ebx
    *(bytes<0>*)<sym> = t960;

    // 0x14192d682: sub r11d, ebx
    *(bytes<0>*)<sym> = t961;

    // 0x14192d696: mov dword ptr [r12 + 0x198], r11d
    *(uint8_t*)0x7fff001fefdb = t962;
    *(uint8_t*)0x7fff001fefda = t963;
    *(uint8_t*)0x7fff001fefd9 = t964;
    *(uint32_t*)0x7fff001fefd8 = v9984;

    // 0x14192d6a6: sub eax, edx
    *(bytes<0>*)<sym> = t965;

    // 0x14192d6a8: imul eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t966;

    // 0x14192d6ac: add eax, edx
    *(bytes<0>*)<sym> = t967;

    // 0x14192d6c4: sub ebx, eax
    *(bytes<0>*)<sym> = t968;

    // 0x14192d6d0: sub r10d, ebx
    *(bytes<0>*)<sym> = t969;

    // 0x14192d6db: sub r8d, ebx
    *(bytes<0>*)<sym> = t970;

    // 0x14192d6eb: mov dword ptr [r12 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = t971;
    *(uint8_t*)0x7fff001fefde = t972;
    *(uint8_t*)0x7fff001fefdd = t973;
    *(uint8_t*)0x7fff001fefdc = t974;
    *(uint32_t*)0x7fff001fefdc = v10226;

    // 0x14192d70d: mov dword ptr [r12 + 0x1a0], ebx
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0x2b;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint8_t*)0x7fff001fefe0 = 0x33;
    *(uint32_t*)0x7fff001fefe0 = 0xd12b0233;

    // 0x14192d73a: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3a;
    *(uint8_t*)0x7fff001fefe5 = 0x48;
    *(uint8_t*)0x7fff001fefe4 = 0x60;
    *(uint32_t*)0x7fff001fefe4 = 0x403a4860;

    // 0x14192d76c: mov edi, esi
    *(bytes<0>*)<sym> = t975;

    // 0x14192d76e: sub edi, edx
    *(bytes<0>*)<sym> = t976;

    // 0x14192d776: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x14192d786: sub esi, eax
    *(bytes<0>*)<sym> = t977;

    // 0x14192d78e: mov dword ptr [r12 + 0x1ac], esi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x14044348d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x140443492;

    // 0x14044349a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x14044349e;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t978;
    *(uint8_t*)0x515a08d09627a36c = t978;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t979;
    *(uint8_t*)0x515a08d09627a36c = t979;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t980;
    *(uint8_t*)0x515a08d09627a36c = t980;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t981;
    *(uint8_t*)0x515a08d09627a36c = t981;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t982;
    *(uint8_t*)0x515a08d09627a36c = t982;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t983;
    *(uint8_t*)0x515a08d09627a36c = t983;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t984;
    *(uint8_t*)0x515a08d09627a36c = t984;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t985;
    *(uint8_t*)0x515a08d09627a36c = t985;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t986;
    *(uint8_t*)0x515a08d09627a36c = t986;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t987;
    *(uint8_t*)0x515a08d09627a36c = t987;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t988;
    *(uint8_t*)0x515a08d09627a36c = t988;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t989;
    *(uint8_t*)0x515a08d09627a36c = t989;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t990;
    *(uint8_t*)0x515a08d09627a36c = t990;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t991;
    *(uint8_t*)0x515a08d09627a36c = t991;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t992;
    *(uint8_t*)0x515a08d09627a36c = t992;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t993;
    *(uint8_t*)0x515a08d09627a36c = t993;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t994;
    *(uint8_t*)0x515a08d09627a36c = t994;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t995;
    *(uint8_t*)0x515a08d09627a36c = t995;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t996;
    *(uint8_t*)0x515a08d09627a36c = t996;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t997;
    *(uint8_t*)0x515a08d09627a36c = t997;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t998;
    *(uint8_t*)0x515a08d09627a36c = t998;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t999;
    *(uint8_t*)0x515a08d09627a36c = t999;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1000;
    *(uint8_t*)0x515a08d09627a36c = t1000;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1001;
    *(uint8_t*)0x515a08d09627a36c = t1001;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1002;
    *(uint8_t*)0x515a08d09627a36c = t1002;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1003;
    *(uint8_t*)0x515a08d09627a36c = t1003;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1004;
    *(uint8_t*)0x515a08d09627a36c = t1004;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1005;
    *(uint8_t*)0x515a08d09627a36c = t1005;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1006;
    *(uint8_t*)0x515a08d09627a36c = t1006;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1007;
    *(uint8_t*)0x515a08d09627a36c = t1007;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1008;
    *(uint8_t*)0x515a08d09627a36c = t1008;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1009;
    *(uint8_t*)0x515a08d09627a36c = t1009;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1010;
    *(uint8_t*)0x515a08d09627a36c = t1010;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1011;
    *(uint8_t*)0x515a08d09627a36c = t1011;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1012;
    *(uint8_t*)0x515a08d09627a36c = t1012;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1013;
    *(uint8_t*)0x515a08d09627a36c = t1013;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1014;
    *(uint8_t*)0x515a08d09627a36c = t1014;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1015;
    *(uint8_t*)0x515a08d09627a36c = t1015;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1016;
    *(uint8_t*)0x515a08d09627a36c = t1016;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1017;
    *(uint8_t*)0x515a08d09627a36c = t1017;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t1018;
    *(uint8_t*)0x515a08d09627a36c = t1018;
```
