# Devirtualized pseudocode — chain bdll_1803d9259

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9259` |
| seed | `0x5ae2f94aaac8c575` |
| insns_emulated | `4000` |
| expected_insns | `2062` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1244` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1502 |
| raw mem_writes | 6185 |
| stmts after lifting | 7687 |
| constant-only writes before fold | 6341 |
| constant-only writes after fold  | 6341 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 5686 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe8363d085a63edf8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1246
```

## CSE common sub-expressions

```
    t1 = (v2849 + v2048)
    t2 = zext<?>(v3497)
    t3 = zext<?>(v3502)
    t4 = (v3510 >> 0x1d)
    t5 = concat(0x0, ((v3541 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3549)
    t7 = (v3558 << 0x1d)
    t8 = (v3503 | v3560)
    t9 = (v3574 >> 0x3a)
   t10 = concat(extract<63:8>(v3550), ((v3588 == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, (((v3541 == 1) ? 0x1 : 0x0) & ((v3588 == 1) ? 0x1 : 0x0)))
   t12 = concat(0x0, ((((v3541 == 1) ? 0x1 : 0x0) & ((v3588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3576)))
   t13 = zext<?>(v3608)
   t14 = (v3609 << 0x3a)
   t15 = (v3567 & v3618)
   t16 = (v3620 - v3627)
   t17 = (v3629 + v3611)
   t18 = (v3653 - v3645)
   t19 = (v3861 ^ v3859)
   t20 = (v3863 * v3859)
   t21 = (v3874 >> 0x3c)
   t22 = (v3883 >> 0x20)
   t23 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t24 = (v3892 ^ v3870)
   t25 = (v3919 ^ v3917)
   t26 = (v3921 * v3917)
   t27 = (v3932 >> 0x3c)
   t28 = (v3941 >> 0x20)
   t29 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
   t30 = (v3899 * v3859)
   t31 = (v3950 ^ v3928)
   t32 = (v3961 * v3917)
   t33 = (v3957 ^ v3968)
   t34 = (v3981 ^ v3979)
   t35 = (v3983 * v3979)
   t36 = (v3994 >> 0x3c)
   t37 = (v4003 >> 0x20)
   t38 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t39 = (v4019 + v3972)
   t40 = (v4012 ^ v3990)
   t41 = (v4029 * v3979)
   t42 = (v4036 ^ v3968)
   t43 = (v4047 ^ v4040)
   t44 = (v4058 ^ v4056)
   t45 = (v4060 * v4056)
   t46 = (v4071 >> 0x3c)
   t47 = (v4080 >> 0x20)
   t48 = (v4082 >> (zext<64>(extract<7:0>(v4073)) & 0x3f))
   t49 = (v4089 ^ v4067)
   t50 = (v4096 * v4056)
   t51 = (v4103 ^ v3968)
   t52 = (v4114 ^ v4107)
   t53 = (v4116 | v4049)
   t54 = concat(0x0, ((v4209 == 1) ? 0x1 : 0x0))
   t55 = (v3475 ^ v4213)
   t56 = (v4215 * v4213)
   t57 = (v4226 >> 0x3c)
   t58 = (v4235 >> 0x20)
   t59 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t60 = (v4244 ^ v4222)
   t61 = (v4251 * v4213)
   t62 = (v4258 ^ v3968)
   t63 = (v3645 + v4286)
   t64 = concat(0x0, ((v4284 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4332)
   t66 = (v4021 * v4333)
   t67 = (v4406 - v4380)
   t68 = (v4416 + v4380)
   t69 = (v4428 - v4420)
   t70 = (v4438 + v4430)
   t71 = (v5222 - v4420)
   t72 = (v5271 + v5256)
   t73 = (v5279 - v5287)
   t74 = (v5297 + v5289)
   t75 = (v5287 + v4420)
   t76 = -(v5319)
   t77 = (v5323 - v5307)
   t78 = (v5339 + v5331)
   t79 = (v5353 ^ v5349)
   t80 = (v5355 * v5349)
   t81 = (v5366 >> 0x3c)
   t82 = (v5375 >> 0x20)
   t83 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
   t84 = (v5393 ^ v5391)
   t85 = (v5395 * v5391)
   t86 = (v5406 >> 0x3c)
   t87 = (v5415 >> 0x20)
   t88 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t89 = (v5384 ^ v5362)
   t90 = (v5431 * v5349)
   t91 = (v5424 ^ v5402)
   t92 = (v5442 * v5391)
   t93 = (v5449 ^ v5438)
   t94 = (v5460 ^ v5453)
   t95 = (v5471 ^ v5469)
   t96 = (v5473 * v5469)
   t97 = (v5484 >> 0x3c)
   t98 = (v5493 >> 0x20)
   t99 = (v5495 >> (zext<64>(extract<7:0>(v5486)) & 0x3f))
  t100 = (v5502 ^ v5480)
  t101 = (v5509 * v5469)
  t102 = (v5516 ^ v5438)
  t103 = (v5527 ^ v5520)
  t104 = (v5538 ^ v5536)
  t105 = (v5540 * v5536)
  t106 = (v5551 >> 0x3c)
  t107 = (v5560 >> 0x20)
  t108 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
  t109 = (v5529 | v5462)
  t110 = (v5569 ^ v5547)
  t111 = (v5583 * v5536)
  t112 = (v5590 ^ v5438)
  t113 = (v5601 ^ v5594)
  t114 = (v5603 | v5576)
  t115 = concat(0x0, ((v5648 == 1) ? 0x1 : 0x0))
  t116 = (v5654 ^ v5652)
  t117 = (v5656 * v5652)
  t118 = (v5667 >> 0x3c)
  t119 = (v5676 >> 0x20)
  t120 = (v5678 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
  t121 = (v5685 ^ v5663)
  t122 = (v5724 * v5652)
  t123 = (v5731 ^ v5438)
  t124 = (v5753 - v5321)
  t125 = (v5755 - v5307)
  t126 = (v5781 + v5773)
  t127 = (v5795 ^ v5791)
  t128 = (v5797 * v5791)
  t129 = (v5808 >> 0x3c)
  t130 = (v5817 >> 0x20)
  t131 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
  t132 = (v5826 ^ v5804)
  t133 = (v5842 ^ v5840)
  t134 = (v5844 * v5840)
  t135 = (v5855 >> 0x3c)
  t136 = (v5864 >> 0x20)
  t137 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
  t138 = (v5833 * v5791)
  t139 = (v5873 ^ v5851)
  t140 = (v5884 * v5840)
  t141 = (v5891 ^ v5880)
  t142 = (v5904 ^ v5902)
  t143 = (v5906 * v5902)
  t144 = (v5917 >> 0x3c)
  t145 = (v5926 >> 0x20)
  t146 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t147 = (v5942 ^ v5895)
  t148 = (v5935 ^ v5913)
  t149 = (v5951 * v5902)
  t150 = (v5958 ^ v5880)
  t151 = (v5969 ^ v5962)
  t152 = (v5971 | v5944)
  t153 = concat(extract<63:8>(v6004), ((v6009 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v6004), 0x0)
  t155 = (v6022 ^ v6020)
  t156 = (v6024 * v6020)
  t157 = (v6035 >> 0x3c)
  t158 = (v6044 >> 0x20)
  t159 = (v6046 >> (zext<64>(extract<7:0>(v6037)) & 0x3f))
  t160 = (v6053 ^ v6031)
  t161 = (v6060 * v6020)
  t162 = (v6067 ^ v5880)
  t163 = concat(0x0, ((v6093 == 1) ? 0x1 : 0x0))
  t164 = (v6101 ^ v6099)
  t165 = (v6103 * v6099)
  t166 = (v6114 >> 0x3c)
  t167 = (v6123 >> 0x20)
  t168 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
  t169 = (v6132 ^ v6110)
  t170 = (v6148 * v6099)
  t171 = (v6155 ^ v5880)
  t172 = (v6166 - v5763)
  t173 = (v6168 - v5307)
  t174 = (v6200 + v6192)
  t175 = (v4420 + v3369)
  t176 = (v6210 + v4841)
  t177 = (v6218 + v5307)
  t178 = (v6250 + v6242)
  t179 = (v6326 + v6334)
  t180 = (v6336 - v6315)
  t181 = (v6377 * v6334)
  t182 = (v6379 + v6326)
  t183 = (v6383 - v6315)
  t184 = (v6391 - v6373)
  t185 = (v6399 + v6373)
  t186 = (v6423 + v6415)
  t187 = (v6461 - v2800)
  t188 = (v6487 + v3306)
  t189 = (v6510 - v6512)
  t190 = (v6522 + v6512)
  t191 = (v6534 - v6536)
  t192 = (v6546 + v6536)
  t193 = (v6690 + v3477)
  t194 = (v6692 + v6686)
  t195 = concat(extract<63:8>(v6031), 0xb8)
  t196 = (v7046 - v7044)
  t197 = (v7048 + v7031)
  t198 = (v7056 - v7074)
  t199 = (v7088 + v7086)
  t200 = (v6159 - v7106)
  t201 = (v7168 + v7160)
  t202 = (v7255 - v7235)
  t203 = (v7257 - v7265)
  t204 = (v7307 + v7299)
  t205 = (v7376 * v7378)
  t206 = (v7384 * v7378)
  t207 = (v7390 + v7386)
  t208 = (v7386 - v7400)
  t209 = (v7412 + v7404)
  t210 = (v7404 - v7422)
  t211 = (v7434 + v7426)
  t212 = (v7426 - v7444)
  t213 = (v7456 + v7448)
  t214 = (v7478 + v7470)
  t215 = (v7500 + v7492)
  t216 = (v7380 + v7231)
  t217 = (v7514 + v7400)
  t218 = (v7522 + v7422)
  t219 = (v7530 + v7444)
  t220 = (v7562 + v6277)
  t221 = (v7578 + v7570)
  t222 = zext<?>(v7683)
  t223 = zext<?>(v7686)
  t224 = zext<?>(v7694)
  t225 = zext<?>(v7697)
  t226 = (v7705 >> 0x16)
  t227 = zext<?>(v7714)
  t228 = zext<?>(v7717)
  t229 = zext<?>(v7733)
  t230 = zext<?>(v7742)
  t231 = (v7734 << 0x16)
  t232 = (v7698 | v7750)
  t233 = (v7764 >> 0x2c)
  t234 = zext<?>(v7781)
  t235 = (v7782 << 0x2c)
  t236 = (v7797 & v7757)
  t237 = (v7799 | v7790)
  t238 = concat(extract<63:8>(v7790), 0x0)
  t239 = (v7875 - v7806)
  t240 = (v8124 ^ v8122)
  t241 = (v8126 * v8122)
  t242 = (v8137 >> 0x3c)
  t243 = (v8146 >> 0x20)
  t244 = (v8148 >> (zext<64>(extract<7:0>(v8139)) & 0x3f))
  t245 = (v8155 ^ v8133)
  t246 = (v8181 * v8122)
  t247 = (v8194 ^ v8192)
  t248 = (v8196 * v8192)
  t249 = (v8207 >> 0x3c)
  t250 = (v8216 >> 0x20)
  t251 = (v8218 >> (zext<64>(extract<7:0>(v8209)) & 0x3f))
  t252 = (v8225 ^ v8203)
  t253 = (v8232 * v8192)
  t254 = (v8188 ^ v8239)
  t255 = (v8250 + v8243)
  t256 = (v8262 ^ v8260)
  t257 = (v8264 * v8260)
  t258 = (v8275 >> 0x3c)
  t259 = (v8284 >> 0x20)
  t260 = (v8286 >> (zext<64>(extract<7:0>(v8277)) & 0x3f))
  t261 = (v8293 ^ v8271)
  t262 = (v8300 * v8260)
  t263 = (v8307 ^ v8239)
  t264 = (v8320 ^ v8318)
  t265 = (v8322 * v8318)
  t266 = (v8333 >> 0x3c)
  t267 = (v8342 >> 0x20)
  t268 = (v8344 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t269 = (v8358 ^ v8311)
  t270 = (v8351 ^ v8329)
  t271 = (v8367 * v8318)
  t272 = (v8374 ^ v8239)
  t273 = (v8385 ^ v8378)
  t274 = (v8387 | v8360)
  t275 = concat(0x0, ((v8406 == 1) ? 0x1 : 0x0))
  t276 = (v7915 ^ v8410)
  t277 = (v8412 * v8410)
  t278 = (v8423 >> 0x3c)
  t279 = (v8432 >> 0x20)
  t280 = (v8434 >> (zext<64>(extract<7:0>(v8425)) & 0x3f))
  t281 = (v8441 ^ v8419)
  t282 = (v8448 * v8410)
  t283 = (v8455 ^ v8239)
  t284 = concat(0x0, ((v8481 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v8529)
  t286 = (v8530 * v8252)
  t287 = (v8732 - v8537)
  t288 = (v8742 + v8537)
  t289 = (v8961 - v8953)
  t290 = (v8971 + v8963)
  t291 = (v9204 - v8993)
  t292 = (v9406 - v9214)
  t293 = (v9437 + v9429)
  t294 = (v9485 ^ v9483)
  t295 = (v9487 * v9483)
  t296 = (v9498 >> 0x3c)
  t297 = (v9507 >> 0x20)
  t298 = (v9509 >> (zext<64>(extract<7:0>(v9500)) & 0x3f))
  t299 = (v9516 ^ v9494)
  t300 = (v9532 ^ v9530)
  t301 = (v9534 * v9530)
  t302 = (v9545 >> 0x3c)
  t303 = (v9554 >> 0x20)
  t304 = (v9556 >> (zext<64>(extract<7:0>(v9547)) & 0x3f))
  t305 = (v9523 * v9483)
  t306 = (v9563 ^ v9541)
  t307 = (v9574 * v9530)
  t308 = (v9581 ^ v9570)
  t309 = (v9594 ^ v9592)
  t310 = (v9596 * v9592)
  t311 = (v9607 >> 0x3c)
  t312 = (v9616 >> 0x20)
  t313 = (v9618 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
  t314 = (v9632 ^ v9585)
  t315 = (v9625 ^ v9603)
  t316 = (v9641 * v9592)
  t317 = (v9648 ^ v9570)
  t318 = (v9659 ^ v9652)
  t319 = (v9661 | v9634)
  t320 = (v9677 ^ v9675)
  t321 = (v9679 * v9675)
  t322 = (v9690 >> 0x3c)
  t323 = (v9699 >> 0x20)
  t324 = (v9701 >> (zext<64>(extract<7:0>(v9692)) & 0x3f))
  t325 = (v9708 ^ v9686)
  t326 = (v9715 * v9675)
  t327 = (v9722 ^ v9570)
  t328 = (v9733 ^ v9726)
  t329 = (v9761 - v9753)
  t330 = (v9735 | v9668)
  t331 = concat(0x0, ((v9800 == 1) ? 0x1 : 0x0))
  t332 = (v7638 ^ v9804)
  t333 = (v9806 * v9804)
  t334 = (v9817 >> 0x3c)
  t335 = (v9826 >> 0x20)
  t336 = (v9828 >> (zext<64>(extract<7:0>(v9819)) & 0x3f))
  t337 = (v9835 ^ v9813)
  t338 = (v9866 * v9804)
  t339 = (v9873 ^ v9570)
  t340 = (v9884 - v9214)
  t341 = (v9918 + v9910)
  t342 = (v9753 + v7625)
  t343 = (v9944 + v9936)
  t344 = (v10001 - v10003)
  t345 = (v10005 + v9992)
  t346 = (v10021 + v10013)
  t347 = (v10039 - v10003)
  t348 = (v10043 - v10033)
  t349 = (v10059 + v10051)
  t350 = (v10003 + v10075)
  t351 = -(v10075)
  t352 = (v10158 - v10151)
  t353 = (v10168 + v10160)
  t354 = concat(extract<63:8>(v10139), 0x1)
  t355 = concat(extract<63:8>(v10139), 0x0)
  t356 = (v10330 - v10332)
  t357 = (v10358 + v10332)
  t358 = -(v10493)
  t359 = (v10497 + v10486)
  t360 = (v10505 - v10513)
  t361 = (v10523 + v10515)
  t362 = (v9877 - v10537)
  t363 = (v10575 + v10567)
  t364 = (v10537 + v10493)
  t365 = (v10605 + v10597)
  t366 = (v10654 + v10634)
  t367 = (v10664 + v10656)
  t368 = (v10841 + v9969)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2048)
  t391 = extract<55:48>(v2048)
  t392 = extract<47:40>(v2048)
  t393 = extract<39:32>(v2048)
  t394 = extract<31:24>(v2048)
  t395 = extract<23:16>(v2048)
  t396 = extract<15:8>(v2048)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2247)
  t426 = extract<55:48>(v2247)
  t427 = extract<47:40>(v2247)
  t428 = extract<39:32>(v2247)
  t429 = extract<31:24>(v2247)
  t430 = extract<23:16>(v2247)
  t431 = extract<15:8>(v2247)
  t432 = extract<63:56>(v2058)
  t433 = extract<55:48>(v2058)
  t434 = extract<47:40>(v2058)
  t435 = extract<39:32>(v2058)
  t436 = extract<31:24>(v2058)
  t437 = extract<23:16>(v2058)
  t438 = extract<15:8>(v2058)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2057)
  t447 = extract<55:48>(v2057)
  t448 = extract<47:40>(v2057)
  t449 = extract<39:32>(v2057)
  t450 = extract<31:24>(v2057)
  t451 = extract<23:16>(v2057)
  t452 = extract<15:8>(v2057)
  t453 = extract<63:56>(v3342)
  t454 = extract<55:48>(v3342)
  t455 = extract<47:40>(v3342)
  t456 = extract<39:32>(v3342)
  t457 = extract<31:24>(v3342)
  t458 = extract<23:16>(v3342)
  t459 = extract<15:8>(v3342)
  t460 = extract<63:56>(v3384)
  t461 = extract<55:48>(v3384)
  t462 = extract<47:40>(v3384)
  t463 = extract<39:32>(v3384)
  t464 = extract<31:24>(v3384)
  t465 = extract<23:16>(v3384)
  t466 = extract<15:8>(v3384)
  t467 = extract<63:56>(v3410)
  t468 = extract<55:48>(v3410)
  t469 = extract<47:40>(v3410)
  t470 = extract<39:32>(v3410)
  t471 = extract<31:24>(v3410)
  t472 = extract<23:16>(v3410)
  t473 = extract<15:8>(v3410)
  t474 = extract<63:56>(v3423)
  t475 = extract<55:48>(v3423)
  t476 = extract<47:40>(v3423)
  t477 = extract<39:32>(v3423)
  t478 = extract<31:24>(v3423)
  t479 = extract<23:16>(v3423)
  t480 = extract<15:8>(v3423)
  t481 = extract<63:56>(v3436)
  t482 = extract<55:48>(v3436)
  t483 = extract<47:40>(v3436)
  t484 = extract<39:32>(v3436)
  t485 = extract<31:24>(v3436)
  t486 = extract<23:16>(v3436)
  t487 = extract<15:8>(v3436)
  t488 = extract<63:56>(v3449)
  t489 = extract<55:48>(v3449)
  t490 = extract<47:40>(v3449)
  t491 = extract<39:32>(v3449)
  t492 = extract<31:24>(v3449)
  t493 = extract<23:16>(v3449)
  t494 = extract<15:8>(v3449)
  t495 = extract<63:56>(v3477)
  t496 = extract<55:48>(v3477)
  t497 = extract<47:40>(v3477)
  t498 = extract<39:32>(v3477)
  t499 = extract<31:24>(v3477)
  t500 = extract<23:16>(v3477)
  t501 = extract<15:8>(v3477)
  t502 = extract<31:0>((0x58 + v3382))
  t503 = (v3497 & 0x1fffffff)
  t504 = extract<63:56>(v3382)
  t505 = extract<55:48>(v3382)
  t506 = extract<47:40>(v3382)
  t507 = extract<39:32>(v3382)
  t508 = extract<31:24>(v3382)
  t509 = extract<23:16>(v3382)
  t510 = extract<15:8>(v3382)
  t511 = (v3502 - 0x58)
  t512 = (extract<31:0>(v3525) + extract<31:0>(v3547))
  t513 = (v3549 & 0x1fffffff)
  t514 = ((((v3541 == 1) ? 0x1 : 0x0) & ((v3588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3576))
  t515 = zext<?>(v3607)
  t516 = (v4262 - v4269)
  t517 = (extract<31:0>(v4292) & extract<31:0>(v4211))
  t518 = extract<63:56>(v4333)
  t519 = extract<55:48>(v4333)
  t520 = extract<47:40>(v4333)
  t521 = extract<39:32>(v4333)
  t522 = extract<31:24>(v4332)
  t523 = extract<23:16>(v4332)
  t524 = extract<15:8>(v4332)
  t525 = extract<63:56>(v4440)
  t526 = extract<55:48>(v4440)
  t527 = extract<47:40>(v4440)
  t528 = extract<39:32>(v4440)
  t529 = extract<31:24>(v4440)
  t530 = extract<23:16>(v4440)
  t531 = extract<15:8>(v4440)
  t532 = extract<63:56>(v4841)
  t533 = extract<55:48>(v4841)
  t534 = extract<47:40>(v4841)
  t535 = extract<39:32>(v4841)
  t536 = extract<31:24>(v4841)
  t537 = extract<23:16>(v4841)
  t538 = extract<15:8>(v4841)
  t539 = extract<63:56>(v5735)
  t540 = extract<55:48>(v5735)
  t541 = extract<47:40>(v5735)
  t542 = extract<39:32>(v5735)
  t543 = extract<31:24>(v5735)
  t544 = extract<23:16>(v5735)
  t545 = extract<15:8>(v5735)
  t546 = (v6071 - v6078)
  t547 = extract<63:56>(v6277)
  t548 = extract<55:48>(v6277)
  t549 = extract<47:40>(v6277)
  t550 = extract<39:32>(v6277)
  t551 = extract<31:24>(v6277)
  t552 = extract<23:16>(v6277)
  t553 = extract<15:8>(v6277)
  t554 = extract<63:56>(v6491)
  t555 = extract<55:48>(v6491)
  t556 = extract<47:40>(v6491)
  t557 = extract<39:32>(v6491)
  t558 = extract<31:24>(v6491)
  t559 = extract<23:16>(v6491)
  t560 = extract<15:8>(v6491)
  t561 = extract<63:56>(v6903)
  t562 = extract<55:48>(v6903)
  t563 = extract<47:40>(v6903)
  t564 = extract<39:32>(v6903)
  t565 = extract<31:24>(v6903)
  t566 = extract<23:16>(v6903)
  t567 = extract<15:8>(v6903)
  t568 = extract<63:56>(v6453)
  t569 = extract<55:48>(v6453)
  t570 = extract<47:40>(v6453)
  t571 = extract<39:32>(v6453)
  t572 = extract<31:24>(v6453)
  t573 = extract<23:16>(v6453)
  t574 = extract<15:8>(v6453)
  t575 = extract<63:56>(v6927)
  t576 = extract<55:48>(v6927)
  t577 = extract<47:40>(v6927)
  t578 = extract<39:32>(v6927)
  t579 = extract<31:24>(v6927)
  t580 = extract<23:16>(v6927)
  t581 = extract<15:8>(v6927)
  t582 = extract<63:56>(v6526)
  t583 = extract<55:48>(v6526)
  t584 = extract<47:40>(v6526)
  t585 = extract<39:32>(v6526)
  t586 = extract<31:24>(v6526)
  t587 = extract<23:16>(v6526)
  t588 = extract<15:8>(v6526)
  t589 = extract<63:56>(v6592)
  t590 = extract<55:48>(v6592)
  t591 = extract<47:40>(v6592)
  t592 = extract<39:32>(v6592)
  t593 = extract<31:24>(v6592)
  t594 = extract<23:16>(v6592)
  t595 = extract<15:8>(v6592)
  t596 = extract<63:56>(v7598)
  t597 = extract<55:48>(v7598)
  t598 = extract<47:40>(v7598)
  t599 = extract<39:32>(v7598)
  t600 = extract<31:24>(v7598)
  t601 = extract<23:16>(v7598)
  t602 = extract<15:8>(v7598)
  t603 = extract<63:56>(v7625)
  t604 = extract<55:48>(v7625)
  t605 = extract<47:40>(v7625)
  t606 = extract<39:32>(v7625)
  t607 = extract<31:24>(v7625)
  t608 = extract<23:16>(v7625)
  t609 = extract<15:8>(v7625)
  t610 = extract<63:56>(v7640)
  t611 = extract<55:48>(v7640)
  t612 = extract<47:40>(v7640)
  t613 = extract<39:32>(v7640)
  t614 = extract<31:24>(v7640)
  t615 = extract<23:16>(v7640)
  t616 = extract<15:8>(v7640)
  t617 = extract<63:56>(v7666)
  t618 = extract<55:48>(v7666)
  t619 = extract<47:40>(v7666)
  t620 = extract<39:32>(v7666)
  t621 = extract<31:24>(v7666)
  t622 = extract<23:16>(v7666)
  t623 = extract<15:8>(v7666)
  t624 = extract<31:0>(v7638)
  t625 = (v7683 & 0x3fffff)
  t626 = extract<31:0>((0x50 + v7638))
  t627 = (v7694 & 0x3fffff)
  t628 = extract<31:0>(v7707)
  t629 = (v7714 & 0x3fffff)
  t630 = (v7697 - v7686)
  t631 = (extract<31:0>(v7707) + zext<?>(v7727))
  t632 = (0x3fffff & v7733)
  t633 = (v7742 - v7717)
  t634 = (extract<31:0>(v7766) + zext<?>(v7775))
  t635 = extract<63:56>(v7889)
  t636 = extract<55:48>(v7889)
  t637 = extract<47:40>(v7889)
  t638 = extract<39:32>(v7889)
  t639 = extract<31:24>(v7889)
  t640 = extract<23:16>(v7889)
  t641 = extract<15:8>(v7889)
  t642 = extract<63:56>(v7902)
  t643 = extract<55:48>(v7902)
  t644 = extract<47:40>(v7902)
  t645 = extract<39:32>(v7902)
  t646 = extract<31:24>(v7902)
  t647 = extract<23:16>(v7902)
  t648 = extract<15:8>(v7902)
  t649 = extract<63:56>(v7919)
  t650 = extract<55:48>(v7919)
  t651 = extract<47:40>(v7919)
  t652 = extract<39:32>(v7919)
  t653 = extract<31:24>(v7919)
  t654 = extract<23:16>(v7919)
  t655 = extract<15:8>(v7919)
  t656 = extract<63:56>(v7932)
  t657 = extract<55:48>(v7932)
  t658 = extract<47:40>(v7932)
  t659 = extract<39:32>(v7932)
  t660 = extract<31:24>(v7932)
  t661 = extract<23:16>(v7932)
  t662 = extract<15:8>(v7932)
  t663 = (v8459 - v8466)
  t664 = (extract<31:0>(v8485) & extract<31:0>(v8408))
  t665 = extract<63:56>(v9214)
  t666 = extract<55:48>(v9214)
  t667 = extract<47:40>(v9214)
  t668 = extract<39:32>(v9214)
  t669 = extract<31:24>(v9214)
  t670 = extract<23:16>(v9214)
  t671 = extract<15:8>(v9214)
  t672 = extract<63:56>(v9844)
  t673 = extract<55:48>(v9844)
  t674 = extract<47:40>(v9844)
  t675 = extract<39:32>(v9844)
  t676 = extract<31:24>(v9844)
  t677 = extract<23:16>(v9844)
  t678 = extract<15:8>(v9844)
  t679 = extract<63:56>(v9969)
  t680 = extract<55:48>(v9969)
  t681 = extract<47:40>(v9969)
  t682 = extract<39:32>(v9969)
  t683 = extract<31:24>(v9969)
  t684 = extract<23:16>(v9969)
  t685 = extract<15:8>(v9969)
  t686 = extract<63:56>(v10215)
  t687 = extract<55:48>(v10215)
  t688 = extract<47:40>(v10215)
  t689 = extract<39:32>(v10215)
  t690 = extract<31:24>(v10215)
  t691 = extract<23:16>(v10215)
  t692 = extract<15:8>(v10215)
  t693 = extract<63:56>(v10139)
  t694 = extract<55:48>(v10139)
  t695 = extract<47:40>(v10139)
  t696 = extract<39:32>(v10139)
  t697 = extract<31:24>(v10139)
  t698 = extract<23:16>(v10139)
  t699 = extract<15:8>(v10139)
  t700 = extract<63:56>(v10362)
  t701 = extract<55:48>(v10362)
  t702 = extract<47:40>(v10362)
  t703 = extract<39:32>(v10362)
  t704 = extract<31:24>(v10362)
  t705 = extract<23:16>(v10362)
  t706 = extract<15:8>(v10362)
  t707 = extract<63:56>(v10615)
  t708 = extract<55:48>(v10615)
  t709 = extract<47:40>(v10615)
  t710 = extract<39:32>(v10615)
  t711 = extract<31:24>(v10615)
  t712 = extract<23:16>(v10615)
  t713 = extract<15:8>(v10615)
  t714 = extract<63:56>(v10680)
  t715 = extract<55:48>(v10680)
  t716 = extract<47:40>(v10680)
  t717 = extract<39:32>(v10680)
  t718 = extract<31:24>(v10680)
  t719 = extract<23:16>(v10680)
  t720 = extract<15:8>(v10680)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810be079: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804d75b2: mov rbp, rsp
    rbp = v2770;

    // 0x1804d75bc: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1804d75cd: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1804d75f6: mov rdi, r14
    rdi = v2794;

    // 0x1804d75f9: xor rdi, rsi
    rdi = v2809;

    // 0x1804d7600: mov rcx, rdi
    rcx = v2820;

    // 0x1804d7607: mov rdx, rdi
    rdx = v2820;

    // 0x1804d7628: mov r10, r14
    r10 = v2794;

    // 0x1804d762b: xor r10, r8
    r10 = v2866;

    // 0x1804d7632: mov rcx, r10
    rcx = v2877;

    // 0x1804d7639: mov r9, r10
    r9 = v2877;

    // 0x1804d7665: mov r10, rcx
    r10 = v2940;

    // 0x1804d7679: mov rsi, r14
    rsi = v2794;

    // 0x1804d767c: xor rsi, rdx
    rsi = v2960;

    // 0x1804d7683: mov rcx, rsi
    rcx = v2971;

    // 0x1804d768a: mov r8, rsi
    r8 = v2971;

    // 0x1804d76b4: or rcx, r10
    rcx = v2947;

    // 0x1804d76c4: mov r8, r14
    r8 = v2794;

    // 0x1804d76c7: xor r8, rsi
    r8 = v3054;

    // 0x1804d76ce: mov rcx, r8
    rcx = v3065;

    // 0x1804d76d5: mov r10, r8
    r10 = v3065;

    // 0x1804d770a: imul rdi, r13
    rdi = v2908;

    // 0x1804d7724: mov rsi, rdx
    rsi = v3175;

    // 0x1804d774d: mov r8, rax
    r8 = v2796;

    // 0x1804d775c: or rcx, rsi
    rcx = v3177;

    // 0x1804d77a3: add rbx, qword ptr [r12 + 0x78]
    rbx = t1;

    // 0x1804d77b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804d77be: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1804d77c3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804d77cf: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1804d77db: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1804d77ea: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1804d77f9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1804d7808: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1804d7823: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1804d782b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1804d783e: lea edi, [r11 + 0x58]
    rdi = t2;

    // 0x1804d7847: and edi, eax
    rdi = t3;

    // 0x1804d7849: mov rsi, r11
    rsi = v3382;

    // 0x1804d784c: mov rax, r11
    rax = v3382;

    // 0x1804d7856: shr rsi, 0x1d
    rsi = t4;

    // 0x1804d7860: setb r10b
    r10 = t5;

    // 0x1804d7864: add esi, r10d
    rsi = t6;

    // 0x1804d7867: mov r11, rsi
    r11 = v3550;

    // 0x1804d786a: shl r11, 0x1d
    r11 = t7;

    // 0x1804d786e: or rdi, r11
    rdi = t8;

    // 0x1804d7871: mov r11, rax
    r11 = v3512;

    // 0x1804d7874: shr r11, 0x3a
    r11 = t9;

    // 0x1804d787e: sete sil
    rsi = t10;

    // 0x1804d7882: and r10b, sil
    r10 = t11;

    // 0x1804d7885: add r10b, r11b
    r10 = t12;

    // 0x1804d7888: movzx esi, r10b
    rsi = t13;

    // 0x1804d788c: shl rsi, 0x3a
    rsi = t14;

    // 0x1804d789a: and rdi, rax
    rdi = t15;

    // 0x1804d78a4: sub rdi, r11
    rdi = t16;

    // 0x1804d78a7: add rdi, rsi
    rdi = t17;

    // 0x1804d78aa: imul rdi, r13
    rdi = v3637;

    // 0x1804d78b2: mov r10, rax
    r10 = v3649;

    // 0x1804d78b8: sub r10, rdi
    r10 = t18;

    // 0x1804d78bf: mov rcx, r15
    rcx = v2792;

    // 0x1804d7967: mov rbx, rax
    rbx = v3849;

    // 0x1804d7974: mov r11, rdx
    r11 = v3475;

    // 0x1804d7977: xor r11, r15
    r11 = t19;

    // 0x1804d797a: imul r11, r15
    r11 = t20;

    // 0x1804d797e: mov rcx, r11
    rcx = v3870;

    // 0x1804d7981: shr rcx, 0x3c
    rcx = t21;

    // 0x1804d7985: mov rsi, r11
    rsi = v3870;

    // 0x1804d7988: shr rsi, 0x20
    rsi = t22;

    // 0x1804d798c: shr rsi, cl
    rsi = t23;

    // 0x1804d798f: xor rsi, r11
    rsi = t24;

    // 0x1804d79a3: mov r11, rdx
    r11 = v3475;

    // 0x1804d79a6: xor r11, r12
    r11 = t25;

    // 0x1804d79a9: imul r11, r12
    r11 = t26;

    // 0x1804d79ad: mov rcx, r11
    rcx = v3928;

    // 0x1804d79b0: shr rcx, 0x3c
    rcx = t27;

    // 0x1804d79b4: mov rax, r11
    rax = v3928;

    // 0x1804d79b7: shr rax, 0x20
    rax = t28;

    // 0x1804d79bb: shr rax, cl
    rax = t29;

    // 0x1804d79be: imul rsi, r15
    rsi = t30;

    // 0x1804d79c2: xor rax, r11
    rax = t31;

    // 0x1804d79c5: imul rax, r12
    rax = t32;

    // 0x1804d79c9: xor rsi, rax
    rsi = t33;

    // 0x1804d79d6: mov r8, rdx
    r8 = v3475;

    // 0x1804d79d9: xor r8, r11
    r8 = t34;

    // 0x1804d79dc: imul r8, r11
    r8 = t35;

    // 0x1804d79e0: mov rcx, r8
    rcx = v3990;

    // 0x1804d79e3: shr rcx, 0x3c
    rcx = t36;

    // 0x1804d79e7: mov r12, r8
    r12 = v3990;

    // 0x1804d79ea: shr r12, 0x20
    r12 = t37;

    // 0x1804d79ee: shr r12, cl
    r12 = t38;

    // 0x1804d79fb: add r15, rsi
    r15 = t39;

    // 0x1804d79fe: xor r12, r8
    r12 = t40;

    // 0x1804d7a01: imul r12, r11
    r12 = t41;

    // 0x1804d7a05: xor r12, rax
    r12 = t42;

    // 0x1804d7a12: xor r8, r12
    r8 = t43;

    // 0x1804d7a1f: mov r11, rdx
    r11 = v3475;

    // 0x1804d7a22: xor r11, rsi
    r11 = t44;

    // 0x1804d7a25: imul r11, rsi
    r11 = t45;

    // 0x1804d7a29: mov rcx, r11
    rcx = v4067;

    // 0x1804d7a2c: shr rcx, 0x3c
    rcx = t46;

    // 0x1804d7a30: mov r12, r11
    r12 = v4067;

    // 0x1804d7a33: shr r12, 0x20
    r12 = t47;

    // 0x1804d7a37: shr r12, cl
    r12 = t48;

    // 0x1804d7a3a: xor r12, r11
    r12 = t49;

    // 0x1804d7a3d: imul r12, rsi
    r12 = t50;

    // 0x1804d7a41: xor r12, rax
    r12 = t51;

    // 0x1804d7a4e: xor rcx, r12
    rcx = t52;

    // 0x1804d7a51: mov r13, qword ptr [rbp - 0x48]
    r13 = v3175;

    // 0x1804d7a55: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3713;

    // 0x1804d7a61: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3781;

    // 0x1804d7a78: mov r12, qword ptr [rbp - 0x30]
    r12 = v3226;

    // 0x1804d7a8a: or rcx, r8
    rcx = t53;

    // 0x1804d7a8d: sete sil
    rsi = t54;

    // 0x1804d7a9b: xor rdx, r8
    rdx = t55;

    // 0x1804d7a9e: imul rdx, r8
    rdx = t56;

    // 0x1804d7aa2: mov rcx, rdx
    rcx = v4222;

    // 0x1804d7aa5: shr rcx, 0x3c
    rcx = t57;

    // 0x1804d7aa9: mov r11, rdx
    r11 = v4222;

    // 0x1804d7aac: shr r11, 0x20
    r11 = t58;

    // 0x1804d7ab0: shr r11, cl
    r11 = t59;

    // 0x1804d7ab3: xor r11, rdx
    r11 = t60;

    // 0x1804d7ab6: imul r11, r8
    r11 = t61;

    // 0x1804d7aba: xor r11, rax
    r11 = t62;

    // 0x1804d7ad3: lea rax, [rdi + rax]
    rax = t63;

    // 0x1804d7adb: sete dl
    rdx = t64;

    // 0x1804d7ae8: xor r14, rax
    r14 = v4294;

    // 0x1804d7aef: mov rcx, r14
    rcx = v4303;

    // 0x1804d7af6: mov rdi, r14
    rdi = v4303;

    // 0x1804d7b00: and edx, esi
    rdx = t65;

    // 0x1804d7b17: imul r15, rdx
    r15 = t66;

    // 0x1804d7b36: sub r10, r15
    r10 = t67;

    // 0x1804d7b39: imul r10, rax
    r10 = v4408;

    // 0x1804d7b3d: add r10, r15
    r10 = t68;

    // 0x1804d7b40: mov rax, rdi
    rax = v4362;

    // 0x1804d7b43: sub rax, r10
    rax = t69;

    // 0x1804d7b50: add rcx, rax
    rcx = t70;

    // 0x1804d7b61: mov rdx, r8
    rdx = v4290;

    // 0x1804d7b64: xor rdx, rax
    rdx = v4459;

    // 0x1804d7b6b: mov rcx, rdx
    rcx = v4470;

    // 0x1804d7b72: mov rdi, rdx
    rdi = v4470;

    // 0x1804d7b89: mov rsi, r8
    rsi = v4290;

    // 0x1804d7b8c: mov r9, r8
    r9 = v4290;

    // 0x1804d7b8f: xor rsi, rdx
    rsi = v4506;

    // 0x1804d7b96: mov rcx, rsi
    rcx = v4519;

    // 0x1804d7b9d: mov r8, rsi
    r8 = v4519;

    // 0x1804d7bbf: mov rsi, r9
    rsi = v4510;

    // 0x1804d7bc2: mov rax, r9
    rax = v4510;

    // 0x1804d7bc5: xor rsi, rdx
    rsi = v4570;

    // 0x1804d7bcc: mov rcx, rsi
    rcx = v4583;

    // 0x1804d7bd3: mov r9, rsi
    r9 = v4583;

    // 0x1804d7c0b: mov rsi, rax
    rsi = v4574;

    // 0x1804d7c0e: xor rsi, rdx
    rsi = v4648;

    // 0x1804d7c15: mov rcx, rsi
    rcx = v4659;

    // 0x1804d7c1c: mov r9, rsi
    r9 = v4659;

    // 0x1804d7c47: mov r15, rax
    r15 = v4574;

    // 0x1804d7c4a: xor r15, r8
    r15 = v4715;

    // 0x1804d7c51: mov rcx, r15
    rcx = v4726;

    // 0x1804d7c58: mov r9, r15
    r9 = v4726;

    // 0x1804d7c6c: mov r11, rax
    r11 = v4574;

    // 0x1804d7c6f: xor r11, rdx
    r11 = v4755;

    // 0x1804d7c76: mov rcx, r11
    rcx = v4766;

    // 0x1804d7c7d: mov r14, r11
    r14 = v4766;

    // 0x1804d7c95: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3136;

    // 0x1804d7ca2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4440;

    // 0x1804d7ca6: imul rdx, rcx
    rdx = v4839;

    // 0x1804d7cd6: mov r11, rax
    r11 = v4574;

    // 0x1804d7cd9: mov r12, rax
    r12 = v4574;

    // 0x1804d7cdc: xor r11, rdx
    r11 = v4892;

    // 0x1804d7ce3: mov rcx, r11
    rcx = v4905;

    // 0x1804d7cea: mov r14, r11
    r14 = v4905;

    // 0x1804d7d23: mov r11, rax
    r11 = v4574;

    // 0x1804d7d2d: xor r11, rdx
    r11 = v4981;

    // 0x1804d7d34: mov rcx, r11
    rcx = v5003;

    // 0x1804d7d3b: mov r14, r11
    r14 = v5003;

    // 0x1804d7d89: mov rdi, rax
    rdi = v5146;

    // 0x1804d7d9d: xor r12, rax
    r12 = v5166;

    // 0x1804d7da4: mov rcx, r12
    rcx = v5175;

    // 0x1804d7dab: mov rsi, r12
    rsi = v5175;

    // 0x1804d7dbf: mov rax, rsi
    rax = v5215;

    // 0x1804d7dc9: mov r8, qword ptr [rbp - 0x30]
    r8 = v3226;

    // 0x1804d7dd9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4362;

    // 0x1804d7de4: sub rax, r10
    rax = t71;

    // 0x1804d7de7: add rax, rbx
    rax = t72;

    // 0x1804d7dea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4841;

    // 0x1804d7dee: sub rax, rcx
    rax = t73;

    // 0x1804d7dfb: add rbx, rax
    rbx = t74;

    // 0x1804d7dfe: imul rbx, rdi
    rbx = v5299;

    // 0x1804d7e02: add rcx, r10
    rcx = t75;

    // 0x1804d7e05: mov rax, rcx
    rax = v5311;

    // 0x1804d7e08: mov r12, rcx
    r12 = v5311;

    // 0x1804d7e0b: neg rax
    rax = t76;

    // 0x1804d7e0e: sub rax, rbx
    rax = t77;

    // 0x1804d7e1b: add r14, rax
    r14 = t78;

    // 0x1804d7e28: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3423;

    // 0x1804d7e2f: mov rsi, rdi
    rsi = v5351;

    // 0x1804d7e32: xor rsi, rdx
    rsi = t79;

    // 0x1804d7e35: imul rsi, rdx
    rsi = t80;

    // 0x1804d7e39: mov rcx, rsi
    rcx = v5362;

    // 0x1804d7e3c: shr rcx, 0x3c
    rcx = t81;

    // 0x1804d7e40: mov rax, rsi
    rax = v5362;

    // 0x1804d7e43: shr rax, 0x20
    rax = t82;

    // 0x1804d7e47: shr rax, cl
    rax = t83;

    // 0x1804d7e54: mov r13, rdi
    r13 = v5351;

    // 0x1804d7e57: xor r13, r9
    r13 = t84;

    // 0x1804d7e5a: imul r13, r9
    r13 = t85;

    // 0x1804d7e5e: mov rcx, r13
    rcx = v5402;

    // 0x1804d7e61: shr rcx, 0x3c
    rcx = t86;

    // 0x1804d7e65: mov r15, r13
    r15 = v5402;

    // 0x1804d7e68: shr r15, 0x20
    r15 = t87;

    // 0x1804d7e6c: shr r15, cl
    r15 = t88;

    // 0x1804d7e6f: xor rax, rsi
    rax = t89;

    // 0x1804d7e72: imul rax, rdx
    rax = t90;

    // 0x1804d7e76: xor r15, r13
    r15 = t91;

    // 0x1804d7e79: imul r15, r9
    r15 = t92;

    // 0x1804d7e7d: xor r15, rax
    r15 = t93;

    // 0x1804d7e8a: xor rdx, r15
    rdx = t94;

    // 0x1804d7e97: mov r9, rdi
    r9 = v5351;

    // 0x1804d7e9a: xor r9, rsi
    r9 = t95;

    // 0x1804d7e9d: imul r9, rsi
    r9 = t96;

    // 0x1804d7ea1: mov rcx, r9
    rcx = v5480;

    // 0x1804d7ea4: shr rcx, 0x3c
    rcx = t97;

    // 0x1804d7ea8: mov r15, r9
    r15 = v5480;

    // 0x1804d7eab: shr r15, 0x20
    r15 = t98;

    // 0x1804d7eaf: shr r15, cl
    r15 = t99;

    // 0x1804d7eb2: xor r15, r9
    r15 = t100;

    // 0x1804d7eb5: imul r15, rsi
    r15 = t101;

    // 0x1804d7eb9: xor r15, rax
    r15 = t102;

    // 0x1804d7ec6: xor rsi, r15
    rsi = t103;

    // 0x1804d7ed3: mov r15, rdi
    r15 = v5351;

    // 0x1804d7ed6: xor r15, r9
    r15 = t104;

    // 0x1804d7ed9: imul r15, r9
    r15 = t105;

    // 0x1804d7edd: mov rcx, r15
    rcx = v5547;

    // 0x1804d7ee0: shr rcx, 0x3c
    rcx = t106;

    // 0x1804d7ee4: mov r13, r15
    r13 = v5547;

    // 0x1804d7ee7: shr r13, 0x20
    r13 = t107;

    // 0x1804d7eeb: shr r13, cl
    r13 = t108;

    // 0x1804d7eee: or rsi, rdx
    rsi = t109;

    // 0x1804d7ef1: xor r13, r15
    r13 = t110;

    // 0x1804d7ef4: imul r13, r9
    r13 = t111;

    // 0x1804d7ef8: xor r13, rax
    r13 = t112;

    // 0x1804d7f05: xor rcx, r13
    rcx = t113;

    // 0x1804d7f1c: or rcx, rsi
    rcx = t114;

    // 0x1804d7f1f: sete r11b
    r11 = t115;

    // 0x1804d7f2d: mov rsi, rdi
    rsi = v5351;

    // 0x1804d7f30: xor rsi, rdx
    rsi = t116;

    // 0x1804d7f33: imul rsi, rdx
    rsi = t117;

    // 0x1804d7f37: mov rcx, rsi
    rcx = v5663;

    // 0x1804d7f3a: shr rcx, 0x3c
    rcx = t118;

    // 0x1804d7f3e: mov r9, rsi
    r9 = v5663;

    // 0x1804d7f41: shr r9, 0x20
    r9 = t119;

    // 0x1804d7f45: shr r9, cl
    r9 = t120;

    // 0x1804d7f4c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4127;

    // 0x1804d7f50: mov r8, qword ptr [rbp - 0x38]
    r8 = v3743;

    // 0x1804d7f58: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4144;

    // 0x1804d7f5c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3811;

    // 0x1804d7f67: xor r9, rsi
    r9 = t121;

    // 0x1804d7f6a: imul r9, rdx
    r9 = t122;

    // 0x1804d7f6e: xor r9, rax
    r9 = t123;

    // 0x1804d7f75: mov rax, r9
    rax = v5735;

    // 0x1804d7f78: sub rax, r12
    rax = t124;

    // 0x1804d7f7b: mov r9, r12
    r9 = v5321;

    // 0x1804d7f7e: sub rax, rbx
    rax = t125;

    // 0x1804d7f81: sub rax, r14
    rax = v5765;

    // 0x1804d7f8e: add rsi, rax
    rsi = t126;

    // 0x1804d7f9b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3449;

    // 0x1804d7f9f: mov r15, r8
    r15 = v5793;

    // 0x1804d7fa2: xor r15, rdi
    r15 = t127;

    // 0x1804d7fa5: imul r15, rdi
    r15 = t128;

    // 0x1804d7fa9: mov rcx, r15
    rcx = v5804;

    // 0x1804d7fac: shr rcx, 0x3c
    rcx = t129;

    // 0x1804d7fb0: mov rdx, r15
    rdx = v5804;

    // 0x1804d7fb3: shr rdx, 0x20
    rdx = t130;

    // 0x1804d7fb7: shr rdx, cl
    rdx = t131;

    // 0x1804d7fba: xor rdx, r15
    rdx = t132;

    // 0x1804d7fc7: mov rax, r8
    rax = v5793;

    // 0x1804d7fca: xor rax, r13
    rax = t133;

    // 0x1804d7fcd: imul rax, r13
    rax = t134;

    // 0x1804d7fd1: mov rcx, rax
    rcx = v5851;

    // 0x1804d7fd4: shr rcx, 0x3c
    rcx = t135;

    // 0x1804d7fd8: mov r15, rax
    r15 = v5851;

    // 0x1804d7fdb: shr r15, 0x20
    r15 = t136;

    // 0x1804d7fdf: shr r15, cl
    r15 = t137;

    // 0x1804d7fe2: imul rdx, rdi
    rdx = t138;

    // 0x1804d7fe6: xor r15, rax
    r15 = t139;

    // 0x1804d7fe9: imul r15, r13
    r15 = t140;

    // 0x1804d7fed: xor r15, rdx
    r15 = t141;

    // 0x1804d7ffa: mov rdi, r8
    rdi = v5793;

    // 0x1804d7ffd: xor rdi, rax
    rdi = t142;

    // 0x1804d8000: imul rdi, rax
    rdi = t143;

    // 0x1804d8004: mov rcx, rdi
    rcx = v5913;

    // 0x1804d8007: shr rcx, 0x3c
    rcx = t144;

    // 0x1804d800b: mov r13, rdi
    r13 = v5913;

    // 0x1804d800e: shr r13, 0x20
    r13 = t145;

    // 0x1804d8012: shr r13, cl
    r13 = t146;

    // 0x1804d801f: xor rcx, r15
    rcx = t147;

    // 0x1804d8022: xor r13, rdi
    r13 = t148;

    // 0x1804d8025: imul r13, rax
    r13 = t149;

    // 0x1804d8029: xor r13, rdx
    r13 = t150;

    // 0x1804d8036: xor rax, r13
    rax = t151;

    // 0x1804d8039: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3175;

    // 0x1804d8044: mov r12, r11
    r12 = v5980;

    // 0x1804d804b: or rax, rcx
    rax = t152;

    // 0x1804d804e: sete al
    rax = t153;

    // 0x1804d8051: and al, dil
    rax = t154;

    // 0x1804d805e: mov r15, r8
    r15 = v5793;

    // 0x1804d8061: xor r15, rdi
    r15 = t155;

    // 0x1804d8064: imul r15, rdi
    r15 = t156;

    // 0x1804d8068: mov rcx, r15
    rcx = v6031;

    // 0x1804d806b: shr rcx, 0x3c
    rcx = t157;

    // 0x1804d806f: mov r13, r15
    r13 = v6031;

    // 0x1804d8072: shr r13, 0x20
    r13 = t158;

    // 0x1804d8076: shr r13, cl
    r13 = t159;

    // 0x1804d8079: xor r13, r15
    r13 = t160;

    // 0x1804d807c: imul r13, rdi
    r13 = t161;

    // 0x1804d8080: xor r13, rdx
    r13 = t162;

    // 0x1804d8092: sete dil
    rdi = t163;

    // 0x1804d8096: mov r11, rdi
    r11 = v6095;

    // 0x1804d80a3: mov r13, r8
    r13 = v5793;

    // 0x1804d80a6: xor r13, rdi
    r13 = t164;

    // 0x1804d80a9: imul r13, rdi
    r13 = t165;

    // 0x1804d80ad: mov rcx, r13
    rcx = v6110;

    // 0x1804d80b0: shr rcx, 0x3c
    rcx = t166;

    // 0x1804d80b4: mov r8, r13
    r8 = v6110;

    // 0x1804d80b7: shr r8, 0x20
    r8 = t167;

    // 0x1804d80bb: shr r8, cl
    r8 = t168;

    // 0x1804d80c4: xor r8, r13
    r8 = t169;

    // 0x1804d80c7: imul r8, rdi
    r8 = t170;

    // 0x1804d80cb: xor r8, rdx
    r8 = t171;

    // 0x1804d80ce: mov rax, r8
    rax = v6159;

    // 0x1804d80d1: sub rax, r9
    rax = t172;

    // 0x1804d80d4: sub rax, rbx
    rax = t173;

    // 0x1804d80d7: sub rax, r14
    rax = v6176;

    // 0x1804d80da: sub rax, rsi
    rax = v6184;

    // 0x1804d80e7: add rcx, rax
    rcx = t174;

    // 0x1804d80ea: add r10, qword ptr [rbp - 0x88]
    r10 = t175;

    // 0x1804d80f1: add r10, qword ptr [rbp - 0x10]
    r10 = t176;

    // 0x1804d80f5: add r10, rbx
    r10 = t177;

    // 0x1804d80f8: add r10, r14
    r10 = v6226;

    // 0x1804d80fb: add r10, rsi
    r10 = v6234;

    // 0x1804d8108: add rax, r10
    rax = t178;

    // 0x1804d810f: mov r9, r11
    r9 = v6141;

    // 0x1804d8116: add rax, rcx
    rax = v6252;

    // 0x1804d811d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3226;

    // 0x1804d8125: mov rax, qword ptr [rbp - 0x80]
    rax = v3230;

    // 0x1804d8144: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2792;

    // 0x1804d814e: mov rax, qword ptr [rbp - 0xe8]
    rax = v3384;

    // 0x1804d8155: lea r10, [rdi + rax]
    r10 = t179;

    // 0x1804d8159: sub r10, rsi
    r10 = t180;

    // 0x1804d8162: or rcx, qword ptr [rbp - 0x70]
    rcx = v4821;

    // 0x1804d8166: mov rdx, rcx
    rdx = v6355;

    // 0x1804d8169: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5146;

    // 0x1804d8173: imul rdx, r10
    rdx = v6338;

    // 0x1804d8181: imul r10, rax
    r10 = t181;

    // 0x1804d8185: add r10, rdi
    r10 = t182;

    // 0x1804d8188: sub r10, rsi
    r10 = t183;

    // 0x1804d818e: sub r10, rdx
    r10 = t184;

    // 0x1804d8191: add rsi, rdx
    rsi = t185;

    // 0x1804d819e: add rdx, rsi
    rdx = t186;

    // 0x1804d81a1: mov rsi, r12
    rsi = v5991;

    // 0x1804d81a4: or rsi, qword ptr [rbp - 0x18]
    rsi = v5619;

    // 0x1804d81a8: or rsi, r9
    rsi = v6264;

    // 0x1804d81af: add rdx, r10
    rdx = v6425;

    // 0x1804d81b2: mov rax, qword ptr [rbp - 0x50]
    rax = v3342;

    // 0x1804d81b6: sub rax, qword ptr [rbp - 0x120]
    rax = t187;

    // 0x1804d81bd: or rcx, rsi
    rcx = v6355;

    // 0x1804d81c3: mov r9, rbx
    r9 = v6364;

    // 0x1804d81c6: imul rax, rcx
    rax = v6463;

    // 0x1804d81ca: add rax, qword ptr [rbp - 0x130]
    rax = t188;

    // 0x1804d81d5: mov r13, qword ptr [rbp - 0x110]
    r13 = v3410;

    // 0x1804d81dc: mov rax, qword ptr [rbp - 0xf0]
    rax = v3382;

    // 0x1804d81e3: sub r13, rax
    r13 = t189;

    // 0x1804d81e6: imul r13, rcx
    r13 = v6514;

    // 0x1804d81ea: add r13, rax
    r13 = t190;

    // 0x1804d81ed: mov rax, qword ptr [rbp - 0x128]
    rax = v3436;

    // 0x1804d81f4: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3462;

    // 0x1804d81fb: sub rax, rbx
    rax = t191;

    // 0x1804d81fe: imul rax, rcx
    rax = v6538;

    // 0x1804d820c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4574;

    // 0x1804d8213: mov r10, r14
    r10 = v6552;

    // 0x1804d8216: xor r10, rdi
    r10 = v6550;

    // 0x1804d821d: mov rcx, r10
    rcx = v6563;

    // 0x1804d8224: mov r11, r10
    r11 = v6563;

    // 0x1804d822e: add rax, rbx
    rax = t192;

    // 0x1804d8242: mov r10, r14
    r10 = v6552;

    // 0x1804d8245: xor r10, rdi
    r10 = v6611;

    // 0x1804d824c: mov rcx, r10
    rcx = v6622;

    // 0x1804d8253: mov rbx, r10
    rbx = v6622;

    // 0x1804d829a: add rcx, qword ptr [rbp - 0x138]
    rcx = t193;

    // 0x1804d82a1: add rcx, r10
    rcx = t194;

    // 0x1804d82a4: mov r10, qword ptr [rbp - 0x140]
    r10 = v3114;

    // 0x1804d82ab: or r10, qword ptr [rbp - 0x148]
    r10 = v2940;

    // 0x1804d82b2: or r10, qword ptr [rbp - 0x150]
    r10 = v3020;

    // 0x1804d82b9: or r10, qword ptr [rbp - 0xb0]
    r10 = v4961;

    // 0x1804d82c0: or r10, qword ptr [rbp - 0xa8]
    r10 = v5059;

    // 0x1804d82c7: mov r11, r10
    r11 = v6731;

    // 0x1804d82cd: or r11, qword ptr [rbp - 0xc8]
    r11 = v4872;

    // 0x1804d82dc: or rsi, qword ptr [rbp - 0x80]
    rsi = v3230;

    // 0x1804d82e0: or rsi, r10
    rsi = v6756;

    // 0x1804d82f4: add rcx, rsi
    rcx = v6777;

    // 0x1804d82f7: mov rbx, r14
    rbx = v6552;

    // 0x1804d830c: mov r10, r14
    r10 = v6552;

    // 0x1804d831f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4159;

    // 0x1804d8326: mov r15b, byte ptr [rbp - 1]
    r15 = t195;

    // 0x1804d8339: or rsi, r10
    rsi = v6814;

    // 0x1804d8343: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2673;

    // 0x1804d834a: mov r10, qword ptr [rbp - 0x10]
    r10 = v6277;

    // 0x1804d8355: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6491;

    // 0x1804d8372: mov r13, rdi
    r13 = v6901;

    // 0x1804d8386: mov r10, qword ptr [rbp - 0x88]
    r10 = v3369;

    // 0x1804d83a5: add rcx, rdx
    rcx = v7004;

    // 0x1804d83b6: mov r15, qword ptr [rbp - 0x70]
    r15 = v4821;

    // 0x1804d83ba: imul rcx, r15
    rcx = v7021;

    // 0x1804d83c2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3449;

    // 0x1804d83c6: sub rdi, rdx
    rdi = t196;

    // 0x1804d83c9: add rdi, rsi
    rdi = t197;

    // 0x1804d83d9: imul rsi, r9
    rsi = v7066;

    // 0x1804d83dd: sub rdi, rsi
    rdi = t198;

    // 0x1804d83e0: mov r11, rdi
    r11 = v7078;

    // 0x1804d83ed: add rdi, r11
    rdi = t199;

    // 0x1804d83f6: sub r8, rsi
    r8 = t200;

    // 0x1804d83f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5619;

    // 0x1804d8401: add rdx, rdi
    rdx = v7098;

    // 0x1804d8404: sub r8, rdi
    r8 = v7114;

    // 0x1804d8414: mov r12, qword ptr [rbp - 0x38]
    r12 = v5980;

    // 0x1804d841c: sub r8, rcx
    r8 = v7136;

    // 0x1804d8429: add rsi, r8
    rsi = t201;

    // 0x1804d842c: add rcx, rdx
    rcx = v7128;

    // 0x1804d843c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6141;

    // 0x1804d8444: add rdx, rsi
    rdx = v7188;

    // 0x1804d845c: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3397;

    // 0x1804d8463: mov rax, qword ptr [rbp - 0x68]
    rax = v4362;

    // 0x1804d846b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5215;

    // 0x1804d8478: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5735;

    // 0x1804d847c: sub rsi, rdx
    rsi = t202;

    // 0x1804d847f: imul rcx, r9
    rcx = v7247;

    // 0x1804d8486: sub rsi, rcx
    rsi = t203;

    // 0x1804d849a: sub rsi, rcx
    rsi = v7277;

    // 0x1804d84a7: add rdx, rsi
    rdx = t204;

    // 0x1804d84aa: mov rsi, r10
    rsi = v6992;

    // 0x1804d84b3: add rsi, rcx
    rsi = v7327;

    // 0x1804d84c7: add rcx, rdx
    rcx = v7345;

    // 0x1804d84db: mov rax, qword ptr [rbp - 0xf8]
    rax = v4333;

    // 0x1804d84e2: imul rcx, rax
    rcx = t205;

    // 0x1804d84f0: imul rsi, rax
    rsi = t206;

    // 0x1804d84fe: add rdx, rsi
    rdx = t207;

    // 0x1804d8501: imul rdx, qword ptr [rbp - 0x100]
    rdx = v7392;

    // 0x1804d8509: sub rsi, rdx
    rsi = t208;

    // 0x1804d8516: add rdi, rsi
    rdi = t209;

    // 0x1804d8519: imul rdi, r15
    rdi = v7414;

    // 0x1804d851d: sub rsi, rdi
    rsi = t210;

    // 0x1804d852a: add r8, rsi
    r8 = t211;

    // 0x1804d852d: imul r8, r9
    r8 = v7436;

    // 0x1804d8531: sub rsi, r8
    rsi = t212;

    // 0x1804d853e: add r9, rsi
    r9 = t213;

    // 0x1804d8545: sub rsi, r9
    rsi = v7448;

    // 0x1804d8552: add r10, rsi
    r10 = t214;

    // 0x1804d8559: sub rsi, r10
    rsi = v7470;

    // 0x1804d8566: add r11, rsi
    r11 = t215;

    // 0x1804d856d: add rcx, rbx
    rcx = t216;

    // 0x1804d8570: add rcx, rdx
    rcx = t217;

    // 0x1804d8573: add rcx, rdi
    rcx = t218;

    // 0x1804d8576: add rcx, r8
    rcx = t219;

    // 0x1804d8579: add rcx, r9
    rcx = v7538;

    // 0x1804d857c: add rcx, r10
    rcx = v7546;

    // 0x1804d857f: add rcx, r11
    rcx = v7554;

    // 0x1804d8582: add rcx, qword ptr [rbp - 0x10]
    rcx = t220;

    // 0x1804d8590: add rax, rcx
    rax = t221;

    // 0x1804d8593: mov r12, r13
    r12 = v6973;

    // 0x1804d859d: pop rbp
    rbp = v2057;

    // 0x1810006e9: mov rbp, rsp
    rbp = v7603;

    // 0x1810006f3: mov rax, qword ptr [r12]
    rax = v6903;

    // 0x1810006fb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181000700: mov rax, qword ptr [r12 + 0x38]
    rax = v6453;

    // 0x181000709: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181000712: mov rax, qword ptr [r12 + 0x78]
    rax = v6927;

    // 0x18100071e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7357;

    // 0x18100072b: mov edx, r15d
    rdx = t222;

    // 0x18100072e: and edx, ecx
    rdx = t223;

    // 0x181000730: lea eax, [r15 + 0x50]
    rax = t224;

    // 0x181000734: and eax, ecx
    rax = t225;

    // 0x181000736: mov rsi, r15
    rsi = v7638;

    // 0x181000739: shr rsi, 0x16
    rsi = t226;

    // 0x18100073d: mov edi, esi
    rdi = t227;

    // 0x18100073f: and edi, ecx
    rdi = t228;

    // 0x181000743: adc esi, 0
    rsi = t229;

    // 0x181000746: and ecx, esi
    rcx = t230;

    // 0x181000748: shl rsi, 0x16
    rsi = t231;

    // 0x18100074c: or rax, rsi
    rax = t232;

    // 0x18100074f: mov rdx, r15
    rdx = v7638;

    // 0x181000752: shr rdx, 0x2c
    rdx = t233;

    // 0x181000758: adc edx, 0
    rdx = t234;

    // 0x18100075b: shl rdx, 0x2c
    rdx = t235;

    // 0x181000769: and rsi, rax
    rsi = t236;

    // 0x18100076c: or rsi, rdx
    rsi = t237;

    // 0x18100077c: seta dl
    rdx = t238;

    // 0x1810007b3: mov r9, rdi
    r9 = v7873;

    // 0x1810007b6: sub r9, rsi
    r9 = t239;

    // 0x1810007bd: mov rdx, qword ptr [r12 + 0x80]
    rdx = v6526;

    // 0x1810007cc: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810007db: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810007e3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810007eb: mov r10, qword ptr [r12 + 0xc8]
    r10 = v6592;

    // 0x1810007fa: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181000806: mov r10, qword ptr [r12 + 0x138]
    r10 = v6791;

    // 0x181000815: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181000821: mov r10, qword ptr [r12 + 0x198]
    r10 = v7202;

    // 0x181000841: mov rsi, rdi
    rsi = v7873;

    // 0x181000847: mov r9, rdi
    r9 = v7997;

    // 0x181000861: add r14, r10
    r14 = v8029;

    // 0x181000885: sub rsi, r11
    rsi = v7995;

    // 0x181000888: mov r14, r11
    r14 = v7984;

    // 0x18100089d: mov r11, r9
    r11 = v8112;

    // 0x1810008aa: mov r8, rdx
    r8 = v7915;

    // 0x1810008ad: xor r8, rdi
    r8 = t240;

    // 0x1810008b0: imul r8, rdi
    r8 = t241;

    // 0x1810008b4: mov rcx, r8
    rcx = v8133;

    // 0x1810008b7: shr rcx, 0x3c
    rcx = t242;

    // 0x1810008bb: mov r9, r8
    r9 = v8133;

    // 0x1810008be: shr r9, 0x20
    r9 = t243;

    // 0x1810008c2: shr r9, cl
    r9 = t244;

    // 0x1810008c5: add r11, r10
    r11 = v8120;

    // 0x1810008cf: xor r9, r8
    r9 = t245;

    // 0x1810008d2: imul r9, rdi
    r9 = t246;

    // 0x1810008e0: mov r10, rdx
    r10 = v7915;

    // 0x1810008e3: xor r10, rdi
    r10 = t247;

    // 0x1810008e6: imul r10, rdi
    r10 = t248;

    // 0x1810008ea: mov rcx, r10
    rcx = v8203;

    // 0x1810008ed: shr rcx, 0x3c
    rcx = t249;

    // 0x1810008f1: mov r8, r10
    r8 = v8203;

    // 0x1810008f4: shr r8, 0x20
    r8 = t250;

    // 0x1810008f8: shr r8, cl
    r8 = t251;

    // 0x1810008fb: xor r8, r10
    r8 = t252;

    // 0x1810008fe: imul r8, rdi
    r8 = t253;

    // 0x181000902: xor r9, r8
    r9 = t254;

    // 0x18100090f: add rdi, r9
    rdi = t255;

    // 0x18100091c: mov r11, rdx
    r11 = v7915;

    // 0x18100091f: xor r11, r10
    r11 = t256;

    // 0x181000922: imul r11, r10
    r11 = t257;

    // 0x181000926: mov rcx, r11
    rcx = v8271;

    // 0x181000929: shr rcx, 0x3c
    rcx = t258;

    // 0x18100092d: mov r9, r11
    r9 = v8271;

    // 0x181000930: shr r9, 0x20
    r9 = t259;

    // 0x181000934: shr r9, cl
    r9 = t260;

    // 0x181000937: xor r9, r11
    r9 = t261;

    // 0x18100093a: imul r9, r10
    r9 = t262;

    // 0x18100093e: xor r9, r8
    r9 = t263;

    // 0x18100094b: mov r11, rdx
    r11 = v7915;

    // 0x18100094e: xor r11, r10
    r11 = t264;

    // 0x181000951: imul r11, r10
    r11 = t265;

    // 0x181000955: mov rcx, r11
    rcx = v8329;

    // 0x181000958: shr rcx, 0x3c
    rcx = t266;

    // 0x18100095c: mov rbx, r11
    rbx = v8329;

    // 0x18100095f: shr rbx, 0x20
    rbx = t267;

    // 0x181000963: shr rbx, cl
    rbx = t268;

    // 0x181000970: xor rcx, r9
    rcx = t269;

    // 0x181000973: xor rbx, r11
    rbx = t270;

    // 0x181000976: imul rbx, r10
    rbx = t271;

    // 0x18100097a: xor rbx, r8
    rbx = t272;

    // 0x181000987: xor r9, rbx
    r9 = t273;

    // 0x18100098c: or r9, rcx
    r9 = t274;

    // 0x18100098f: sete bl
    rbx = t275;

    // 0x18100099c: xor rdx, r9
    rdx = t276;

    // 0x18100099f: imul rdx, r9
    rdx = t277;

    // 0x1810009a3: mov rcx, rdx
    rcx = v8419;

    // 0x1810009a6: shr rcx, 0x3c
    rcx = t278;

    // 0x1810009aa: mov r10, rdx
    r10 = v8419;

    // 0x1810009ad: shr r10, 0x20
    r10 = t279;

    // 0x1810009b1: shr r10, cl
    r10 = t280;

    // 0x1810009b4: xor r10, rdx
    r10 = t281;

    // 0x1810009b7: imul r10, r9
    r10 = t282;

    // 0x1810009bb: xor r10, r8
    r10 = t283;

    // 0x1810009d1: sete dl
    rdx = t284;

    // 0x1810009de: mov r9, rcx
    r9 = v8483;

    // 0x1810009e1: mov r10, rcx
    r10 = v8483;

    // 0x1810009e4: xor r9, rsi
    r9 = v8487;

    // 0x1810009eb: mov rcx, r9
    rcx = v8500;

    // 0x1810009f2: mov r8, r9
    r8 = v8500;

    // 0x1810009f9: shr r8, cl
    r8 = v8515;

    // 0x1810009fc: and edx, ebx
    rdx = t285;

    // 0x1810009fe: imul rdx, rdi
    rdx = t286;

    // 0x181000a13: mov r9, r10
    r9 = v8491;

    // 0x181000a16: xor r9, rdi
    r9 = v8552;

    // 0x181000a1d: mov rcx, r9
    rcx = v8563;

    // 0x181000a24: mov rsi, r9
    rsi = v8563;

    // 0x181000a2b: shr rsi, cl
    rsi = v8578;

    // 0x181000a42: mov r9, r10
    r9 = v8491;

    // 0x181000a45: mov r11, r10
    r11 = v8491;

    // 0x181000a48: xor r9, rdi
    r9 = v8610;

    // 0x181000a4f: mov rcx, r9
    rcx = v8623;

    // 0x181000a56: mov r10, r9
    r10 = v8623;

    // 0x181000a6d: mov rbx, rcx
    rbx = v8654;

    // 0x181000aa8: sub r8, rdx
    r8 = t287;

    // 0x181000aab: imul r8, rcx
    r8 = v8734;

    // 0x181000aaf: mov rcx, rbx
    rcx = v8661;

    // 0x181000ac2: mov r9, r11
    r9 = v8614;

    // 0x181000acc: xor r9, rdi
    r9 = v8757;

    // 0x181000ad3: mov rcx, r9
    rcx = v8779;

    // 0x181000ada: mov r10, r9
    r10 = v8779;

    // 0x181000b06: mov r10, rcx
    r10 = v8860;

    // 0x181000b16: mov r9, r11
    r9 = v8614;

    // 0x181000b19: xor r9, rdi
    r9 = v8866;

    // 0x181000b20: mov rcx, r9
    rcx = v8877;

    // 0x181000b27: mov r11, r9
    r11 = v8877;

    // 0x181000b49: add r8, rdx
    r8 = t288;

    // 0x181000b4c: mov rax, r11
    rax = v8935;

    // 0x181000b4f: sub rax, r8
    rax = t289;

    // 0x181000b5c: add rcx, rax
    rcx = t290;

    // 0x181000b63: add rcx, r8
    rcx = v8953;

    // 0x181000b66: mov r10, rcx
    r10 = v8985;

    // 0x181000b73: mov r9, qword ptr [rbp - 0x40]
    r9 = v7958;

    // 0x181000b77: mov rax, r9
    rax = v8997;

    // 0x181000b7a: xor rax, rsi
    rax = v8995;

    // 0x181000b81: mov rcx, rax
    rcx = v9008;

    // 0x181000b88: mov rdx, rax
    rdx = v9008;

    // 0x181000b9f: mov r8, r9
    r8 = v8997;

    // 0x181000ba2: xor r8, rdi
    r8 = v9044;

    // 0x181000ba9: mov rcx, r8
    rcx = v9055;

    // 0x181000bb0: mov rax, r8
    rax = v9055;

    // 0x181000bd2: mov rdi, r9
    rdi = v8997;

    // 0x181000bd5: xor rdi, rsi
    rdi = v9106;

    // 0x181000bdc: mov rcx, rdi
    rcx = v9117;

    // 0x181000be3: mov r8, rdi
    r8 = v9117;

    // 0x181000c28: sub r12, r10
    r12 = t291;

    // 0x181000c2b: mov r11, r10
    r11 = v8993;

    // 0x181000c4a: mov rdi, r9
    rdi = v8997;

    // 0x181000c4d: xor rdi, rsi
    rdi = v9242;

    // 0x181000c54: mov rcx, rdi
    rcx = v9253;

    // 0x181000c5b: mov r8, rdi
    r8 = v9253;

    // 0x181000c84: mov r10, rsi
    r10 = v9324;

    // 0x181000c91: mov rdi, r9
    rdi = v8997;

    // 0x181000c94: xor rdi, rsi
    rdi = v9328;

    // 0x181000c9b: mov rcx, rdi
    rcx = v9339;

    // 0x181000ca2: mov r8, rdi
    r8 = v9339;

    // 0x181000cc0: mov rax, r8
    rax = v9399;

    // 0x181000cc3: sub rax, r11
    rax = t292;

    // 0x181000cc6: mov r14, r11
    r14 = v9214;

    // 0x181000ccd: sub rax, r12
    rax = v9408;

    // 0x181000cda: add r9, rax
    r9 = t293;

    // 0x181000cf1: mov rdi, r13
    rdi = v7679;

    // 0x181000d06: mov rsi, r15
    rsi = v7638;

    // 0x181000d09: xor rsi, rax
    rsi = t294;

    // 0x181000d0c: imul rsi, rax
    rsi = t295;

    // 0x181000d10: mov rcx, rsi
    rcx = v9494;

    // 0x181000d13: shr rcx, 0x3c
    rcx = t296;

    // 0x181000d17: mov rdx, rsi
    rdx = v9494;

    // 0x181000d1a: shr rdx, 0x20
    rdx = t297;

    // 0x181000d1e: shr rdx, cl
    rdx = t298;

    // 0x181000d21: xor rdx, rsi
    rdx = t299;

    // 0x181000d2e: mov r13, r15
    r13 = v7638;

    // 0x181000d31: xor r13, r10
    r13 = t300;

    // 0x181000d34: imul r13, r10
    r13 = t301;

    // 0x181000d38: mov rcx, r13
    rcx = v9541;

    // 0x181000d3b: shr rcx, 0x3c
    rcx = t302;

    // 0x181000d3f: mov rsi, r13
    rsi = v9541;

    // 0x181000d42: shr rsi, 0x20
    rsi = t303;

    // 0x181000d46: shr rsi, cl
    rsi = t304;

    // 0x181000d49: imul rdx, rax
    rdx = t305;

    // 0x181000d4d: xor rsi, r13
    rsi = t306;

    // 0x181000d50: imul rsi, r10
    rsi = t307;

    // 0x181000d54: xor rsi, rdx
    rsi = t308;

    // 0x181000d61: mov r10, r15
    r10 = v7638;

    // 0x181000d64: xor r10, rax
    r10 = t309;

    // 0x181000d67: imul r10, rax
    r10 = t310;

    // 0x181000d6b: mov rcx, r10
    rcx = v9603;

    // 0x181000d6e: shr rcx, 0x3c
    rcx = t311;

    // 0x181000d72: mov r13, r10
    r13 = v9603;

    // 0x181000d75: shr r13, 0x20
    r13 = t312;

    // 0x181000d79: shr r13, cl
    r13 = t313;

    // 0x181000d86: xor rcx, rsi
    rcx = t314;

    // 0x181000d89: xor r13, r10
    r13 = t315;

    // 0x181000d8c: imul r13, rax
    r13 = t316;

    // 0x181000d90: xor r13, rdx
    r13 = t317;

    // 0x181000d9d: xor r10, r13
    r10 = t318;

    // 0x181000da0: or r10, rcx
    r10 = t319;

    // 0x181000dad: mov rsi, r15
    rsi = v7638;

    // 0x181000db0: xor rsi, rax
    rsi = t320;

    // 0x181000db3: imul rsi, rax
    rsi = t321;

    // 0x181000db7: mov rcx, rsi
    rcx = v9686;

    // 0x181000dba: shr rcx, 0x3c
    rcx = t322;

    // 0x181000dbe: mov r13, rsi
    r13 = v9686;

    // 0x181000dc1: shr r13, 0x20
    r13 = t323;

    // 0x181000dc5: shr r13, cl
    r13 = t324;

    // 0x181000dc8: xor r13, rsi
    r13 = t325;

    // 0x181000dcb: imul r13, rax
    r13 = t326;

    // 0x181000dcf: xor r13, rdx
    r13 = t327;

    // 0x181000ddc: xor rcx, r13
    rcx = t328;

    // 0x181000de9: add rax, r14
    rax = v9416;

    // 0x181000df6: sub rsi, rax
    rsi = t329;

    // 0x181000e08: or rcx, r10
    rcx = t330;

    // 0x181000e0b: sete r13b
    r13 = t331;

    // 0x181000e19: xor r15, rdi
    r15 = t332;

    // 0x181000e1c: imul r15, rdi
    r15 = t333;

    // 0x181000e20: mov rcx, r15
    rcx = v9813;

    // 0x181000e23: shr rcx, 0x3c
    rcx = t334;

    // 0x181000e27: mov r10, r15
    r10 = v9813;

    // 0x181000e2a: shr r10, 0x20
    r10 = t335;

    // 0x181000e2e: shr r10, cl
    r10 = t336;

    // 0x181000e3b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7932;

    // 0x181000e3f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8037;

    // 0x181000e4a: xor r10, r15
    r10 = t337;

    // 0x181000e4d: imul r10, rdi
    r10 = t338;

    // 0x181000e51: xor r10, rdx
    r10 = t339;

    // 0x181000e54: mov rcx, r10
    rcx = v9877;

    // 0x181000e57: sub rcx, qword ptr [rbp - 0x60]
    rcx = t340;

    // 0x181000e5b: sub rcx, r12
    rcx = v9886;

    // 0x181000e5e: sub rcx, r9
    rcx = v9894;

    // 0x181000e61: sub rcx, rsi
    rcx = v9902;

    // 0x181000e6e: add rdx, rcx
    rdx = t341;

    // 0x181000e71: add rax, qword ptr [rbp - 0x58]
    rax = t342;

    // 0x181000e75: add rax, rsi
    rax = v9928;

    // 0x181000e82: add rcx, rax
    rcx = t343;

    // 0x181000e8d: add rcx, rdx
    rcx = v9946;

    // 0x181000e9e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7679;

    // 0x181000ea5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7653;

    // 0x181000ea9: mov rdx, rsi
    rdx = v9999;

    // 0x181000eac: mov r9, qword ptr [rbp - 0x28]
    r9 = v7640;

    // 0x181000eb0: sub rdx, r9
    rdx = t344;

    // 0x181000eb3: add rdx, rax
    rdx = t345;

    // 0x181000ec0: add rax, rdx
    rax = t346;

    // 0x181000ec3: mov r15, qword ptr [rbp - 0x78]
    r15 = v8714;

    // 0x181000ec7: imul rax, r15
    rax = v10023;

    // 0x181000ed9: sub rdx, r9
    rdx = t347;

    // 0x181000edc: sub rdx, rax
    rdx = t348;

    // 0x181000ee9: add rsi, rdx
    rsi = t349;

    // 0x181000eec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8906;

    // 0x181000ef4: add rsi, rax
    rsi = v10033;

    // 0x181000ef7: add r9, rsi
    r9 = t350;

    // 0x181000efa: or r11, qword ptr [rbp - 0x38]
    r11 = v9771;

    // 0x181000f02: mov r14, qword ptr [rbp - 0x48]
    r14 = v9216;

    // 0x181000f06: or r14, qword ptr [rbp - 0x18]
    r14 = v9370;

    // 0x181000f0a: mov rdi, r11
    rdi = v10091;

    // 0x181000f0d: or rdi, r14
    rdi = v10111;

    // 0x181000f10: neg rsi
    rsi = t351;

    // 0x181000f17: add rsi, r9
    rsi = v10083;

    // 0x181000f24: mov rax, rcx
    rax = v9990;

    // 0x181000f2a: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7666;

    // 0x181000f31: sub rbx, r11
    rbx = t352;

    // 0x181000f3e: add r9, rbx
    r9 = t353;

    // 0x181000f41: mov r12, qword ptr [rbp - 0x80]
    r12 = v8842;

    // 0x181000f66: mov rax, qword ptr [rbp - 0xb0]
    rax = v8162;

    // 0x181000f72: mov r12, qword ptr [rbp - 0x68]
    r12 = v7588;

    // 0x181000f76: mov rax, qword ptr [rbp - 0x10]
    rax = v9969;

    // 0x181000f83: setne sil
    rsi = t354;

    // 0x181000f94: or sil, cl
    rsi = t354;

    // 0x181000f97: and sil, bl
    rsi = t355;

    // 0x181000f9e: or rsi, rdi
    rsi = v10120;

    // 0x181000fa5: add rax, r9
    rax = v10243;

    // 0x181000fad: mov rax, qword ptr [rbp - 0xc0]
    rax = v7889;

    // 0x181000fb4: sub rax, r13
    rax = v10297;

    // 0x181000fbb: add rax, r13
    rax = v10211;

    // 0x181000fc6: mov rax, qword ptr [rbp - 0xc8]
    rax = v7902;

    // 0x181000fcd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7971;

    // 0x181000fd4: sub rax, r9
    rax = t356;

    // 0x181000fd7: or rdi, r15
    rdi = v10031;

    // 0x181000fda: or rdi, rdx
    rdi = v10342;

    // 0x181000fdd: mov rbx, rdx
    rbx = v10069;

    // 0x181000fe0: imul rdi, rax
    rdi = v10334;

    // 0x181000fe4: add rdi, r9
    rdi = t357;

    // 0x181000fef: mov rax, qword ptr [rbp - 0xd0]
    rax = v7919;

    // 0x181000ff6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7984;

    // 0x181000ffd: sub rax, rdi
    rax = v10381;

    // 0x181001004: add rax, rdi
    rax = v10383;

    // 0x181001027: add rdi, rax
    rdi = v10422;

    // 0x18100102a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7945;

    // 0x18100103d: mov rax, qword ptr [rbp - 0x40]
    rax = v7958;

    // 0x181001041: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8614;

    // 0x181001048: sub rax, rcx
    rax = v10449;

    // 0x18100104f: add rax, rcx
    rax = v10451;

    // 0x181001068: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7625;

    // 0x18100106c: mov rsi, r9
    rsi = v10432;

    // 0x18100106f: sub rsi, rdi
    rsi = t358;

    // 0x181001072: add rsi, rax
    rsi = t359;

    // 0x181001075: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8935;

    // 0x18100107c: sub rsi, rcx
    rsi = t360;

    // 0x181001089: add rax, rsi
    rax = t361;

    // 0x181001090: add rax, rcx
    rax = v10513;

    // 0x1810010a5: sub r10, rax
    r10 = t362;

    // 0x1810010a8: sub r10, rdx
    r10 = v10559;

    // 0x1810010b5: add rsi, r10
    rsi = t363;

    // 0x1810010bd: add rax, rdi
    rax = t364;

    // 0x1810010c0: add rax, rdx
    rax = v10589;

    // 0x1810010cd: add rdx, rax
    rdx = t365;

    // 0x1810010d0: add rdx, rsi
    rdx = v10607;

    // 0x1810010db: mov r9, qword ptr [rbp - 0x50]
    r9 = v7653;

    // 0x1810010ef: mov rsi, rdi
    rsi = v10493;

    // 0x1810010f2: add rsi, r9
    rsi = t366;

    // 0x1810010ff: add rdx, rsi
    rdx = t367;

    // 0x181001102: mov r8, qword ptr [rbp - 0x18]
    r8 = v9370;

    // 0x18100110a: add rdx, rax
    rdx = v10666;

    // 0x18100111f: imul rdx, r15
    rdx = v10699;

    // 0x181001134: imul rcx, r15
    rcx = v10707;

    // 0x181001149: sub rcx, rsi
    rcx = v10715;

    // 0x18100115e: sub rcx, rax
    rcx = v10733;

    // 0x181001172: sub rcx, rdi
    rcx = v10755;

    // 0x18100118a: add rdx, rsi
    rdx = v10799;

    // 0x18100118d: add rdx, rax
    rdx = v10807;

    // 0x181001190: add rdx, rdi
    rdx = v10815;

    // 0x181001193: add rdx, r8
    rdx = v10823;

    // 0x1810011a3: add rax, qword ptr [rbp - 0x10]
    rax = t368;

    // 0x1810011ae: pop rbp
    rbp = v7598;

    // 0x1803e68b4: mov rsp, r12
    rsp = v10213;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10139;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10278;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10311;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10362;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10397;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10434;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10465;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e68c4: call qword ptr [rax + 0x18]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee7f = t376;
    *(uint8_t*)0x7fff001fee7e = t377;
    *(uint8_t*)0x7fff001fee7d = t378;
    *(uint8_t*)0x7fff001fee7c = t379;
    *(uint8_t*)0x7fff001fee7b = t380;
    *(uint8_t*)0x7fff001fee7a = t381;
    *(uint8_t*)0x7fff001fee79 = t382;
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
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001feebf = t390;
    *(uint8_t*)0x7fff001feebe = t391;
    *(uint8_t*)0x7fff001feebd = t392;
    *(uint8_t*)0x7fff001feebc = t393;
    *(uint8_t*)0x7fff001feebb = t394;
    *(uint8_t*)0x7fff001feeba = t395;
    *(uint8_t*)0x7fff001feeb9 = t396;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t397;
    *(uint8_t*)0x7fff001feec6 = t398;
    *(uint8_t*)0x7fff001feec5 = t399;
    *(uint8_t*)0x7fff001feec4 = t400;
    *(uint8_t*)0x7fff001feec3 = t401;
    *(uint8_t*)0x7fff001feec2 = t402;
    *(uint8_t*)0x7fff001feec1 = t403;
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
    *(uint8_t*)0x7fff001feee7 = t404;
    *(uint8_t*)0x7fff001feee6 = t405;
    *(uint8_t*)0x7fff001feee5 = t406;
    *(uint8_t*)0x7fff001feee4 = t407;
    *(uint8_t*)0x7fff001feee3 = t408;
    *(uint8_t*)0x7fff001feee2 = t409;
    *(uint8_t*)0x7fff001feee1 = t410;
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
    *(uint8_t*)0x7fff001feeff = t411;
    *(uint8_t*)0x7fff001feefe = t412;
    *(uint8_t*)0x7fff001feefd = t413;
    *(uint8_t*)0x7fff001feefc = t414;
    *(uint8_t*)0x7fff001feefb = t415;
    *(uint8_t*)0x7fff001feefa = t416;
    *(uint8_t*)0x7fff001feef9 = t417;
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
    *(uint8_t*)0x7fff001fef0f = t418;
    *(uint8_t*)0x7fff001fef0e = t419;
    *(uint8_t*)0x7fff001fef0d = t420;
    *(uint8_t*)0x7fff001fef0c = t421;
    *(uint8_t*)0x7fff001fef0b = t422;
    *(uint8_t*)0x7fff001fef0a = t423;
    *(uint8_t*)0x7fff001fef09 = t424;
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
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef7f = t439;
    *(uint8_t*)0x7fff001fef7e = t440;
    *(uint8_t*)0x7fff001fef7d = t441;
    *(uint8_t*)0x7fff001fef7c = t442;
    *(uint8_t*)0x7fff001fef7b = t443;
    *(uint8_t*)0x7fff001fef7a = t444;
    *(uint8_t*)0x7fff001fef79 = t445;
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
    *(uint8_t*)0x7fff001fefbf = t446;
    *(uint8_t*)0x7fff001fefbe = t447;
    *(uint8_t*)0x7fff001fefbd = t448;
    *(uint8_t*)0x7fff001fefbc = t449;
    *(uint8_t*)0x7fff001fefbb = t450;
    *(uint8_t*)0x7fff001fefba = t451;
    *(uint8_t*)0x7fff001fefb9 = t452;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d9270: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810be08a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810be09b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804d75b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804d7668: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2940;

    // 0x1804d76ab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3020;

    // 0x1804d76f6: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3114;

    // 0x1804d770e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x1804d771e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfe8628fa159a9a6e;

    // 0x1804d7727: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3175;

    // 0x1804d7737: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x17c7ef3d8387ff4e;

    // 0x1804d773d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1804d774a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x17c7ef3d8387ff4d;

    // 0x1804d7758: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3230;

    // 0x1804d7767: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0xa6;
    *(uint8_t*)0x7fff001fed16 = 0x3a;
    *(uint8_t*)0x7fff001fed15 = 0x6a;
    *(uint8_t*)0x7fff001fed14 = 0x86;
    *(uint8_t*)0x7fff001fed13 = 0xe6;
    *(uint8_t*)0x7fff001fed12 = 0xd1;
    *(uint8_t*)0x7fff001fed11 = 0x31;
    *(uint64_t*)0x7fff001fed10 = v2800;

    // 0x1804d7785: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1804d778f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3306;

    // 0x1804d77a8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t453;
    *(uint8_t*)0x7fff001fede6 = t454;
    *(uint8_t*)0x7fff001fede5 = t455;
    *(uint8_t*)0x7fff001fede4 = t456;
    *(uint8_t*)0x7fff001fede3 = t457;
    *(uint8_t*)0x7fff001fede2 = t458;
    *(uint8_t*)0x7fff001fede1 = t459;
    *(uint64_t*)0x7fff001fede0 = v3342;

    // 0x1804d77b7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3369;

    // 0x1804d77c8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t460;
    *(uint8_t*)0x7fff001fed4e = t461;
    *(uint8_t*)0x7fff001fed4d = t462;
    *(uint8_t*)0x7fff001fed4c = t463;
    *(uint8_t*)0x7fff001fed4b = t464;
    *(uint8_t*)0x7fff001fed4a = t465;
    *(uint8_t*)0x7fff001fed49 = t466;
    *(uint64_t*)0x7fff001fed48 = v3384;

    // 0x1804d77d4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3397;

    // 0x1804d77e3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t467;
    *(uint8_t*)0x7fff001fed26 = t468;
    *(uint8_t*)0x7fff001fed25 = t469;
    *(uint8_t*)0x7fff001fed24 = t470;
    *(uint8_t*)0x7fff001fed23 = t471;
    *(uint8_t*)0x7fff001fed22 = t472;
    *(uint8_t*)0x7fff001fed21 = t473;
    *(uint64_t*)0x7fff001fed20 = v3410;

    // 0x1804d77f2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v3423;

    // 0x1804d7801: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t481;
    *(uint8_t*)0x7fff001fed0e = t482;
    *(uint8_t*)0x7fff001fed0d = t483;
    *(uint8_t*)0x7fff001fed0c = t484;
    *(uint8_t*)0x7fff001fed0b = t485;
    *(uint8_t*)0x7fff001fed0a = t486;
    *(uint8_t*)0x7fff001fed09 = t487;
    *(uint64_t*)0x7fff001fed08 = v3436;

    // 0x1804d7810: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t488;
    *(uint8_t*)0x7fff001fedbe = t489;
    *(uint8_t*)0x7fff001fedbd = t490;
    *(uint8_t*)0x7fff001fedbc = t491;
    *(uint8_t*)0x7fff001fedbb = t492;
    *(uint8_t*)0x7fff001fedba = t493;
    *(uint8_t*)0x7fff001fedb9 = t494;
    *(uint64_t*)0x7fff001fedb8 = v3449;

    // 0x1804d781c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3462;

    // 0x1804d7833: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t495;
    *(uint8_t*)0x7fff001fecfe = t496;
    *(uint8_t*)0x7fff001fecfd = t497;
    *(uint8_t*)0x7fff001fecfc = t498;
    *(uint8_t*)0x7fff001fecfb = t499;
    *(uint8_t*)0x7fff001fecfa = t500;
    *(uint8_t*)0x7fff001fecf9 = t501;
    *(uint64_t*)0x7fff001fecf8 = v3477;

    // 0x1804d783a: mov dword ptr [rsi + rdi], r10d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1804d783e: lea edi, [r11 + 0x58]
    *(bytes<0>*)<sym> = t502;

    // 0x1804d7847: and edi, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1804d784f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t504;
    *(uint8_t*)0x7fff001fed46 = t505;
    *(uint8_t*)0x7fff001fed45 = t506;
    *(uint8_t*)0x7fff001fed44 = t507;
    *(uint8_t*)0x7fff001fed43 = t508;
    *(uint8_t*)0x7fff001fed42 = t509;
    *(uint8_t*)0x7fff001fed41 = t510;
    *(uint64_t*)0x7fff001fed40 = v3382;

    // 0x1804d785d: cmp edi, 0x58
    *(bytes<0>*)<sym> = t511;

    // 0x1804d7864: add esi, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1804d7878: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t513;

    // 0x1804d7888: movzx esi, r10b
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1804d78cf: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3226;

    // 0x1804d78e6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3713;

    // 0x1804d7904: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3743;

    // 0x1804d7925: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3781;

    // 0x1804d7943: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3811;

    // 0x1804d7992: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1804d7a5d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4127;

    // 0x1804d7a69: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x1804d7a71: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4159;

    // 0x1804d7ac9: cmp r11, rax
    *(bytes<0>*)<sym> = t516;

    // 0x1804d7b00: and edx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1804d7b02: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t518;
    *(uint8_t*)0x7fff001fed3e = t519;
    *(uint8_t*)0x7fff001fed3d = t520;
    *(uint8_t*)0x7fff001fed3c = t521;
    *(uint8_t*)0x7fff001fed3b = t522;
    *(uint8_t*)0x7fff001fed3a = t523;
    *(uint8_t*)0x7fff001fed39 = t524;
    *(uint64_t*)0x7fff001fed38 = v4333;

    // 0x1804d7b13: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4362;

    // 0x1804d7b25: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4388;

    // 0x1804d7b53: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v4440;

    // 0x1804d7c9e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4821;

    // 0x1804d7caa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v4841;

    // 0x1804d7cc1: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4872;

    // 0x1804d7d0e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4961;

    // 0x1804d7d26: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4574;

    // 0x1804d7d5e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5059;

    // 0x1804d7d81: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1804d7d8c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5146;

    // 0x1804d7dc2: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5215;

    // 0x1804d7de0: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5256;

    // 0x1804d7f11: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5619;

    // 0x1804d7f54: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fedd8 = v5696;

    // 0x1804d7f63: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x1804d7f71: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t539;
    *(uint8_t*)0x7fff001fee0e = t540;
    *(uint8_t*)0x7fff001fee0d = t541;
    *(uint8_t*)0x7fff001fee0c = t542;
    *(uint8_t*)0x7fff001fee0b = t543;
    *(uint8_t*)0x7fff001fee0a = t544;
    *(uint8_t*)0x7fff001fee09 = t545;
    *(uint64_t*)0x7fff001fee08 = v5735;

    // 0x1804d8047: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5980;

    // 0x1804d808f: cmp r13, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1804d8112: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6141;

    // 0x1804d8119: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v6277;

    // 0x1804d81d1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t554;
    *(uint8_t*)0x7fff001fede6 = t555;
    *(uint8_t*)0x7fff001fede5 = t556;
    *(uint8_t*)0x7fff001fede4 = t557;
    *(uint8_t*)0x7fff001fede3 = t558;
    *(uint8_t*)0x7fff001fede2 = t559;
    *(uint8_t*)0x7fff001fede1 = t560;
    *(uint64_t*)0x7fff001fede0 = v6491;

    // 0x1804d8319: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1804d8340: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d834e: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v6903;

    // 0x1804d8351: mov qword ptr [rdi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t568;
    *(uint8_t*)0x7fff001fee7e = t569;
    *(uint8_t*)0x7fff001fee7d = t570;
    *(uint8_t*)0x7fff001fee7c = t571;
    *(uint8_t*)0x7fff001fee7b = t572;
    *(uint8_t*)0x7fff001fee7a = t573;
    *(uint8_t*)0x7fff001fee79 = t574;
    *(uint64_t*)0x7fff001fee78 = v6453;

    // 0x1804d8359: mov qword ptr [rdi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t575;
    *(uint8_t*)0x7fff001feebe = t576;
    *(uint8_t*)0x7fff001feebd = t577;
    *(uint8_t*)0x7fff001feebc = t578;
    *(uint8_t*)0x7fff001feebb = t579;
    *(uint8_t*)0x7fff001feeba = t580;
    *(uint8_t*)0x7fff001feeb9 = t581;
    *(uint64_t*)0x7fff001feeb8 = v6927;

    // 0x1804d835d: mov qword ptr [rdi + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t582;
    *(uint8_t*)0x7fff001feec6 = t583;
    *(uint8_t*)0x7fff001feec5 = t584;
    *(uint8_t*)0x7fff001feec4 = t585;
    *(uint8_t*)0x7fff001feec3 = t586;
    *(uint8_t*)0x7fff001feec2 = t587;
    *(uint8_t*)0x7fff001feec1 = t588;
    *(uint64_t*)0x7fff001feec0 = v6526;

    // 0x1804d8364: mov qword ptr [rdi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t589;
    *(uint8_t*)0x7fff001fef0e = t590;
    *(uint8_t*)0x7fff001fef0d = t591;
    *(uint8_t*)0x7fff001fef0c = t592;
    *(uint8_t*)0x7fff001fef0b = t593;
    *(uint8_t*)0x7fff001fef0a = t594;
    *(uint8_t*)0x7fff001fef09 = t595;
    *(uint64_t*)0x7fff001fef08 = v6592;

    // 0x1804d836b: mov qword ptr [rdi + 0x138], rcx
    *(uint64_t*)0x7fff001fef78 = v6791;

    // 0x1804d8447: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7202;

    // 0x1804d84ca: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7357;

    // 0x1810006e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t596;
    *(uint8_t*)0x7fff001fee36 = t597;
    *(uint8_t*)0x7fff001fee35 = t598;
    *(uint8_t*)0x7fff001fee34 = t599;
    *(uint8_t*)0x7fff001fee33 = t600;
    *(uint8_t*)0x7fff001fee32 = t601;
    *(uint8_t*)0x7fff001fee31 = t602;
    *(uint64_t*)0x7fff001fee30 = v7598;

    // 0x1810006f7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v7625;

    // 0x181000705: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t610;
    *(uint8_t*)0x7fff001fee0e = t611;
    *(uint8_t*)0x7fff001fee0d = t612;
    *(uint8_t*)0x7fff001fee0c = t613;
    *(uint8_t*)0x7fff001fee0b = t614;
    *(uint8_t*)0x7fff001fee0a = t615;
    *(uint8_t*)0x7fff001fee09 = t616;
    *(uint64_t*)0x7fff001fee08 = v7640;

    // 0x18100070e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v7653;

    // 0x181000717: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t617;
    *(uint8_t*)0x7fff001fed56 = t618;
    *(uint8_t*)0x7fff001fed55 = t619;
    *(uint8_t*)0x7fff001fed54 = t620;
    *(uint8_t*)0x7fff001fed53 = t621;
    *(uint8_t*)0x7fff001fed52 = t622;
    *(uint8_t*)0x7fff001fed51 = t623;
    *(uint64_t*)0x7fff001fed50 = v7666;

    // 0x18100072b: mov edx, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x18100072e: and edx, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x181000730: lea eax, [r15 + 0x50]
    *(bytes<0>*)<sym> = t626;

    // 0x181000734: and eax, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x18100073d: mov edi, esi
    *(bytes<0>*)<sym> = t628;

    // 0x18100073f: and edi, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x181000741: cmp eax, edx
    *(bytes<0>*)<sym> = t630;

    // 0x181000743: adc esi, 0
    *(bytes<0>*)<sym> = t631;

    // 0x181000746: and ecx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x181000756: cmp ecx, edi
    *(bytes<0>*)<sym> = t633;

    // 0x181000758: adc edx, 0
    *(bytes<0>*)<sym> = t634;

    // 0x181000779: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe736aec1e4d59bac;

    // 0x18100078e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd3f9b0fadd9a58e;

    // 0x18100079e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd3f9b0fadd9a58d;

    // 0x1810007a4: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810007c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t635;
    *(uint8_t*)0x7fff001fed76 = t636;
    *(uint8_t*)0x7fff001fed75 = t637;
    *(uint8_t*)0x7fff001fed74 = t638;
    *(uint8_t*)0x7fff001fed73 = t639;
    *(uint8_t*)0x7fff001fed72 = t640;
    *(uint8_t*)0x7fff001fed71 = t641;
    *(uint64_t*)0x7fff001fed70 = v7889;

    // 0x1810007d4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t642;
    *(uint8_t*)0x7fff001fed6e = t643;
    *(uint8_t*)0x7fff001fed6d = t644;
    *(uint8_t*)0x7fff001fed6c = t645;
    *(uint8_t*)0x7fff001fed6b = t646;
    *(uint8_t*)0x7fff001fed6a = t647;
    *(uint8_t*)0x7fff001fed69 = t648;
    *(uint64_t*)0x7fff001fed68 = v7902;

    // 0x1810007f3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t649;
    *(uint8_t*)0x7fff001fed66 = t650;
    *(uint8_t*)0x7fff001fed65 = t651;
    *(uint8_t*)0x7fff001fed64 = t652;
    *(uint8_t*)0x7fff001fed63 = t653;
    *(uint8_t*)0x7fff001fed62 = t654;
    *(uint8_t*)0x7fff001fed61 = t655;
    *(uint64_t*)0x7fff001fed60 = v7919;

    // 0x181000802: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t656;
    *(uint8_t*)0x7fff001fee26 = t657;
    *(uint8_t*)0x7fff001fee25 = t658;
    *(uint8_t*)0x7fff001fee24 = t659;
    *(uint8_t*)0x7fff001fee23 = t660;
    *(uint8_t*)0x7fff001fee22 = t661;
    *(uint8_t*)0x7fff001fee21 = t662;
    *(uint64_t*)0x7fff001fee20 = v7932;

    // 0x18100080e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7945;

    // 0x18100081d: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7958;

    // 0x181000829: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x93;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xf1;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0xf5;
    *(uint8_t*)0x7fff001fed79 = 0x30;
    *(uint64_t*)0x7fff001fed78 = v7971;

    // 0x181000864: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v8037;

    // 0x18100088b: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7984;

    // 0x1810008c8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x1f;
    *(uint8_t*)0x7fff001fed86 = 0x56;
    *(uint8_t*)0x7fff001fed85 = 0xc1;
    *(uint8_t*)0x7fff001fed84 = 0x6e;
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0xf;
    *(uint8_t*)0x7fff001fed81 = 0x43;
    *(uint64_t*)0x7fff001fed80 = v8162;

    // 0x1810009ca: cmp r10, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1810009fc: and edx, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x181000a70: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xfd;
    *(uint8_t*)0x7fff001fedae = 0x81;
    *(uint8_t*)0x7fff001fedad = 0xaf;
    *(uint8_t*)0x7fff001fedac = 0x74;
    *(uint8_t*)0x7fff001fedab = 0x35;
    *(uint8_t*)0x7fff001fedaa = 0x9b;
    *(uint8_t*)0x7fff001feda9 = 0xe2;
    *(uint64_t*)0x7fff001feda8 = v8654;

    // 0x181000a8e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x39;
    *(uint8_t*)0x7fff001feda6 = 0x99;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x5d;
    *(uint8_t*)0x7fff001feda3 = 0x2a;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0x99;
    *(uint64_t*)0x7fff001feda0 = v8694;

    // 0x181000a9a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8714;

    // 0x181000ac5: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8614;

    // 0x181000aff: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x81;
    *(uint8_t*)0x7fff001fedb6 = 0x8f;
    *(uint8_t*)0x7fff001fedb5 = 0x1e;
    *(uint8_t*)0x7fff001fedb4 = 0xd2;
    *(uint8_t*)0x7fff001fedb3 = 0x3c;
    *(uint8_t*)0x7fff001fedb2 = 0x84;
    *(uint8_t*)0x7fff001fedb1 = 0xb;
    *(uint64_t*)0x7fff001fedb0 = v8842;

    // 0x181000b34: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8906;

    // 0x181000b42: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xe6;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x1e;
    *(uint8_t*)0x7fff001fed9c = 0x2c;
    *(uint8_t*)0x7fff001fed9b = 0xb9;
    *(uint8_t*)0x7fff001fed9a = 0xb4;
    *(uint8_t*)0x7fff001fed99 = 0x6c;
    *(uint64_t*)0x7fff001fed98 = v8935;

    // 0x181000c1a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v7588;

    // 0x181000c32: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9216;

    // 0x181000c7d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81d210ab9056207b;

    // 0x181000cb2: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9370;

    // 0x181000cc9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t665;
    *(uint8_t*)0x7fff001fedd6 = t666;
    *(uint8_t*)0x7fff001fedd5 = t667;
    *(uint8_t*)0x7fff001fedd4 = t668;
    *(uint8_t*)0x7fff001fedd3 = t669;
    *(uint8_t*)0x7fff001fedd2 = t670;
    *(uint8_t*)0x7fff001fedd1 = t671;
    *(uint64_t*)0x7fff001fedd0 = v9214;

    // 0x181000cee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbb73dcbf0e6796d6;

    // 0x181000cf4: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xae;
    *(uint8_t*)0x7fff001fee06 = 0xba;
    *(uint8_t*)0x7fff001fee05 = 0x83;
    *(uint8_t*)0x7fff001fee04 = 0x3;
    *(uint8_t*)0x7fff001fee03 = 0xa;
    *(uint8_t*)0x7fff001fee02 = 0xa2;
    *(uint8_t*)0x7fff001fee01 = 0xae;
    *(uint64_t*)0x7fff001fee00 = v7679;

    // 0x181000dfd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9771;

    // 0x181000e43: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff027 = t672;
    *(uint8_t*)0x7fff001ff026 = t673;
    *(uint8_t*)0x7fff001ff025 = t674;
    *(uint8_t*)0x7fff001ff024 = t675;
    *(uint8_t*)0x7fff001ff023 = t676;
    *(uint8_t*)0x7fff001ff022 = t677;
    *(uint8_t*)0x7fff001ff021 = t678;
    *(uint64_t*)0x7fff001ff020 = v9844;

    // 0x181000e89: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9859;

    // 0x181000e90: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee26 = t680;
    *(uint8_t*)0x7fff001fee25 = t681;
    *(uint8_t*)0x7fff001fee24 = t682;
    *(uint8_t*)0x7fff001fee23 = t683;
    *(uint8_t*)0x7fff001fee22 = t684;
    *(uint8_t*)0x7fff001fee21 = t685;
    *(uint64_t*)0x7fff001fee20 = v9969;

    // 0x181000efe: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10091;

    // 0x181000f7a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v10215;

    // 0x181000f7e: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t693;
    *(uint8_t*)0x7fff001fee7e = t694;
    *(uint8_t*)0x7fff001fee7d = t695;
    *(uint8_t*)0x7fff001fee7c = t696;
    *(uint8_t*)0x7fff001fee7b = t697;
    *(uint8_t*)0x7fff001fee7a = t698;
    *(uint8_t*)0x7fff001fee79 = t699;
    *(uint64_t*)0x7fff001fee78 = v10139;

    // 0x181000fa8: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0xe8;
    *(uint8_t*)0x7fff001feebe = 0x36;
    *(uint8_t*)0x7fff001feebd = 0x3d;
    *(uint8_t*)0x7fff001feebc = 0x8;
    *(uint8_t*)0x7fff001feebb = 0x5a;
    *(uint8_t*)0x7fff001feeba = 0x63;
    *(uint8_t*)0x7fff001feeb9 = 0xed;
    *(uint64_t*)0x7fff001feeb8 = v10278;

    // 0x181000fbe: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10311;

    // 0x181000fe7: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t700;
    *(uint8_t*)0x7fff001feee6 = t701;
    *(uint8_t*)0x7fff001feee5 = t702;
    *(uint8_t*)0x7fff001feee4 = t703;
    *(uint8_t*)0x7fff001feee3 = t704;
    *(uint8_t*)0x7fff001feee2 = t705;
    *(uint8_t*)0x7fff001feee1 = t706;
    *(uint64_t*)0x7fff001feee0 = v10362;

    // 0x181001007: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10397;

    // 0x181001035: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v10434;

    // 0x181001052: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10465;

    // 0x1810010d3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v10615;

    // 0x18100110d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t714;
    *(uint8_t*)0x7fff001fefe6 = t715;
    *(uint8_t*)0x7fff001fefe5 = t716;
    *(uint8_t*)0x7fff001fefe4 = t717;
    *(uint8_t*)0x7fff001fefe3 = t718;
    *(uint8_t*)0x7fff001fefe2 = t719;
    *(uint8_t*)0x7fff001fefe1 = t720;
    *(uint64_t*)0x7fff001fefe0 = v10680;

    // 0x1803e68b7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803e68bc;

    // 0x1803e68c4: call qword ptr [rax + 0x18]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803e68c7;

    // 0x1244: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
