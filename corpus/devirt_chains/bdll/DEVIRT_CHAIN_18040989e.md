# Devirtualized pseudocode — chain bdll_18040989e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040989e` |
| seed | `0x4aefa943ed4982eb` |
| insns_emulated | `4000` |
| expected_insns | `2260` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44e9da344ff8a494` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1912 |
| raw mem_writes | 5662 |
| stmts after lifting | 3928 |
| constant-only writes before fold | 2052 |
| constant-only writes after fold  | 2052 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1524 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0x44e9da344ff89606
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44e9da344ff8a496
```

## CSE common sub-expressions

```
    t1 = (v3741 - v3743)
    t2 = (v3734 + v3745)
    t3 = (v3761 + v3753)
    t4 = (v5845 ^ v5841)
    t5 = (v5847 * v5841)
    t6 = (v5858 >> 0x3c)
    t7 = (v5867 >> 0x20)
    t8 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
    t9 = (v5885 ^ v5883)
   t10 = (v5887 * v5883)
   t11 = (v5898 >> 0x3c)
   t12 = (v5907 >> 0x20)
   t13 = (v5909 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
   t14 = (v5876 ^ v5854)
   t15 = (v5923 * v5841)
   t16 = (v5916 ^ v5894)
   t17 = (v5934 * v5883)
   t18 = (v5930 ^ v5941)
   t19 = (v5952 ^ v5945)
   t20 = (v5963 ^ v5961)
   t21 = (v5965 * v5961)
   t22 = (v5976 >> 0x3c)
   t23 = (v5985 >> 0x20)
   t24 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
   t25 = (v5994 ^ v5972)
   t26 = (v6001 * v5961)
   t27 = (v6008 ^ v5941)
   t28 = (v6019 ^ v6012)
   t29 = (v6030 ^ v6028)
   t30 = (v6032 * v6028)
   t31 = (v6043 >> 0x3c)
   t32 = (v6052 >> 0x20)
   t33 = (v6054 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
   t34 = (v6021 | v5954)
   t35 = (v6061 ^ v6039)
   t36 = (v6075 * v6028)
   t37 = (v6082 ^ v5941)
   t38 = (v6093 ^ v6086)
   t39 = (v6095 | v6068)
   t40 = concat(0x0, ((v6175 == 1) ? 0x1 : 0x0))
   t41 = (v5843 ^ v6213)
   t42 = (v6215 * v6213)
   t43 = (v6226 >> 0x3c)
   t44 = (v6235 >> 0x20)
   t45 = (v6239 >> (zext<64>(extract<7:0>(v6228)) & 0x3f))
   t46 = (v6246 ^ v6237)
   t47 = (v6262 * v6213)
   t48 = (v6269 ^ v5941)
   t49 = (v6280 - v4953)
   t50 = (v6282 - v5411)
   t51 = (v6290 - v5622)
   t52 = (v6322 + v6314)
   t53 = zext<?>(v6403)
   t54 = zext<?>(v6406)
   t55 = zext<?>(v6414)
   t56 = zext<?>(v6417)
   t57 = (v6425 >> 0x19)
   t58 = zext<?>(v6436)
   t59 = zext<?>(v6439)
   t60 = zext<?>(v6455)
   t61 = zext<?>(v6471)
   t62 = (v6456 << 0x19)
   t63 = (v6418 | v6479)
   t64 = (v6427 >> 0x32)
   t65 = concat(extract<63:16>(v6493), (extract<15:0>(v6493) + zext<?>(v6502)))
   t66 = (v6516 & v6486)
   t67 = zext<?>(v6526)
   t68 = (v6527 << 0x32)
   t69 = (v6518 | v6529)
   t70 = (v6545 - v6536)
   t71 = (v6560 + v6552)
   t72 = (v6570 - v6536)
   t73 = (v6644 - v6536)
   t74 = (v6646 - v6640)
   t75 = (v6673 + v6536)
   t76 = (v6536 + v6640)
   t77 = (v6662 + v6685)
   t78 = (v6715 + v3338)
   t79 = (v6717 + v6711)
   t80 = (v6835 + v6829)
   t81 = zext<?>(v6929)
   t82 = zext<?>(v6932)
   t83 = (v6941 * v6933)
   t84 = -(v6963)
   t85 = zext<?>(v7107)
   t86 = zext<?>(v7110)
   t87 = zext<?>(v7125)
   t88 = zext<?>(v7128)
   t89 = zext<?>(v7137)
   t90 = zext<?>(v7170)
   t91 = concat(0x0, (extract<15:0>(v7170) + zext<?>(v7187)))
   t92 = zext<?>(v7201)
   t93 = zext<?>(v7209)
   t94 = (v7217 * v7210)
   t95 = (v7219 + v7028)
   t96 = (v7028 + v6933)
   t97 = (v6273 - v7265)
   t98 = (v7356 - v7285)
   t99 = (v7364 - v7321)
  t100 = (v7394 + v7386)
  t101 = (v7231 - v7442)
  t102 = (v7559 - v6967)
  t103 = (v7569 + v7442)
  t104 = (v7561 - v7442)
  t105 = zext<?>(v7856)
  t106 = zext<?>(v7859)
  t107 = zext<?>(v7867)
  t108 = zext<?>(v7870)
  t109 = (v7878 >> 0x1e)
  t110 = zext<?>(v7887)
  t111 = zext<?>(v7890)
  t112 = zext<?>(v7906)
  t113 = zext<?>(v7917)
  t114 = (v7907 << 0x1e)
  t115 = (v7871 | v7925)
  t116 = (v7939 >> 0x3c)
  t117 = concat(extract<63:8>(v7941), (extract<7:0>(v7941) + zext<?>(v7950)))
  t118 = zext<?>(v7965)
  t119 = (v7966 << 0x3c)
  t120 = (v7932 & v7975)
  t121 = (v7977 - v7831)
  t122 = (v7984 + v7968)
  t123 = (v8000 + v7831)
  t124 = (v8052 - v8000)
  t125 = (v8054 + v7784)
  t126 = (v8050 + v8064)
  t127 = (v8119 >> 0x21)
  t128 = (0x8 + v7784)
  t129 = (v8128 & v8132)
  t130 = zext<?>(v8149)
  t131 = (v8150 << 0x21)
  t132 = (v8158 + v8134)
  t133 = (v8165 + v8054)
  t134 = (v8173 - v8064)
  t135 = (v8204 ^ v8202)
  t136 = (v8208 * v8202)
  t137 = (v8219 >> 0x3c)
  t138 = (v8228 >> 0x20)
  t139 = (v8230 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t140 = (v8246 ^ v8244)
  t141 = (v8248 * v8244)
  t142 = (v8259 >> 0x3c)
  t143 = (v8268 >> 0x20)
  t144 = (v8270 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t145 = (v8237 ^ v8215)
  t146 = (v8284 * v8202)
  t147 = (v8277 ^ v8255)
  t148 = (v8295 * v8244)
  t149 = (v8302 ^ v8291)
  t150 = (v8313 ^ v8306)
  t151 = (v8335 ^ v8322)
  t152 = (v8337 * v8322)
  t153 = (v8348 >> 0x3c)
  t154 = (v8357 >> 0x20)
  t155 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t156 = (v8366 ^ v8344)
  t157 = (v8373 * v8322)
  t158 = (v8380 ^ v8291)
  t159 = (v8402 ^ v8395)
  t160 = (v8404 | v8315)
  t161 = concat(0x0, ((v8427 == 1) ? 0x1 : 0x0))
  t162 = (v8433 ^ v8431)
  t163 = (v8435 * v8431)
  t164 = (v8446 >> 0x3c)
  t165 = (v8455 >> 0x20)
  t166 = (v8457 >> (zext<64>(extract<7:0>(v8448)) & 0x3f))
  t167 = (v8464 ^ v8442)
  t168 = (v8471 * v8431)
  t169 = (v8478 ^ v8291)
  t170 = concat(0x0, ((v8504 == 1) ? 0x1 : 0x0))
  t171 = (v8512 ^ v8510)
  t172 = (v8514 * v8510)
  t173 = (v8525 >> 0x3c)
  t174 = (v8534 >> 0x20)
  t175 = (v8536 >> (zext<64>(extract<7:0>(v8527)) & 0x3f))
  t176 = zext<?>(v8550)
  t177 = (v8543 ^ v8521)
  t178 = (v8569 * v8510)
  t179 = (v8582 ^ v8580)
  t180 = (v8584 * v8580)
  t181 = (v8595 >> 0x3c)
  t182 = (v8604 >> 0x20)
  t183 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
  t184 = (v8613 ^ v8591)
  t185 = (v8620 * v8580)
  t186 = (v8627 ^ v8576)
  t187 = (v8640 ^ v8638)
  t188 = (v8653 * v8638)
  t189 = (v8664 >> 0x3c)
  t190 = (v8673 >> 0x20)
  t191 = (v8675 >> (zext<64>(extract<7:0>(v8666)) & 0x3f))
  t192 = (v8689 ^ v8631)
  t193 = (v8682 ^ v8660)
  t194 = (v8698 * v8638)
  t195 = (v8705 ^ v8576)
  t196 = (v8727 ^ v8709)
  t197 = (v8729 | v8691)
  t198 = (v8745 ^ v8743)
  t199 = (v8747 * v8743)
  t200 = (v8758 >> 0x3c)
  t201 = (v8767 >> 0x20)
  t202 = (v8769 >> (zext<64>(extract<7:0>(v8760)) & 0x3f))
  t203 = (v8776 ^ v8754)
  t204 = (v8783 * v8743)
  t205 = (v8790 ^ v8576)
  t206 = (v8801 ^ v8794)
  t207 = (v8803 | v8736)
  t208 = concat(0x0, ((v8855 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v9074)
  t210 = concat(extract<63:8>(v9075), 0x0)
  t211 = (v9226 ^ v9224)
  t212 = (v9230 * v9224)
  t213 = (v9241 >> 0x3c)
  t214 = (v9250 >> 0x20)
  t215 = (v9252 >> (zext<64>(extract<7:0>(v9243)) & 0x3f))
  t216 = (v9259 ^ v9237)
  t217 = (v9286 * v9224)
  t218 = (v9299 ^ v9297)
  t219 = (v9301 * v9297)
  t220 = (v9312 >> 0x3c)
  t221 = (v9321 >> 0x20)
  t222 = (v9323 >> (zext<64>(extract<7:0>(v9314)) & 0x3f))
  t223 = (v9330 ^ v9308)
  t224 = (v9337 * v9297)
  t225 = (v9293 ^ v9344)
  t226 = (v9357 ^ v9355)
  t227 = (v9370 * v9355)
  t228 = (v9381 >> 0x3c)
  t229 = (v9390 >> 0x20)
  t230 = (v9392 >> (zext<64>(extract<7:0>(v9383)) & 0x3f))
  t231 = (v9406 ^ v9348)
  t232 = (v9399 ^ v9377)
  t233 = (v9415 * v9355)
  t234 = (v9422 ^ v9344)
  t235 = (v9433 ^ v9426)
  t236 = (v9435 | v9408)
  t237 = (v9451 ^ v9449)
  t238 = (v9453 * v9449)
  t239 = (v9464 >> 0x3c)
  t240 = (v9473 >> 0x20)
  t241 = (v9475 >> (zext<64>(extract<7:0>(v9466)) & 0x3f))
  t242 = (v9482 ^ v9460)
  t243 = (v9489 * v9449)
  t244 = (v9496 ^ v9344)
  t245 = (v9507 ^ v9500)
  t246 = (v9509 | v9442)
  t247 = concat(0x0, ((v9532 == 1) ? 0x1 : 0x0))
  t248 = (v9611 | v9613)
  t249 = (v9635 | v9075)
  t250 = (v9642 | v9578)
  t251 = (v9667 * v9649)
  t252 = (v9673 + v9669)
  t253 = concat(extract<63:8>(v9669), 0x36)
  t254 = (v9675 * 0x600000000400)
  t255 = (v9787 * v7607)
  t256 = (v9810 * v9613)
  t257 = (v9812 + v2234)
  t258 = (v10269 ^ v10267)
  t259 = (v10271 * v10267)
  t260 = (v10282 >> 0x3c)
  t261 = (v10291 >> 0x20)
  t262 = (v10293 >> (zext<64>(extract<7:0>(v10284)) & 0x3f))
  t263 = (v10300 ^ v10278)
  t264 = (v10320 * v10267)
  t265 = (v10327 ^ v8291)
  t266 = (v10351 ^ v10349)
  t267 = (v10353 * v10349)
  t268 = (v10364 >> 0x3c)
  t269 = (v10373 >> 0x20)
  t270 = (v10375 >> (zext<64>(extract<7:0>(v10366)) & 0x3f))
  t271 = (v10382 ^ v10360)
  t272 = (v10389 * v10349)
  t273 = (v10396 ^ v8576)
  t274 = (v10418 + v10331)
  t275 = (v10420 * v9816)
  t276 = (v10432 - v10428)
  t277 = (v10442 + v10428)
  t278 = (v10454 - v10446)
  t279 = (v10464 + v10456)
  t280 = (v10466 * v10474)
  t281 = (v10476 + v10446)
  t282 = (v10546 - v10480)
  t283 = (v10539 - v10480)
  t284 = (v10560 - v10556)
  t285 = (v10580 ^ v10576)
  t286 = (v10582 * v10576)
  t287 = (v10593 >> 0x3c)
  t288 = (v10602 >> 0x20)
  t289 = (v10604 >> (zext<64>(extract<7:0>(v10595)) & 0x3f))
  t290 = (v10618 + v10568)
  t291 = (v10611 ^ v10589)
  t292 = (v10628 * v10576)
  t293 = (v10635 ^ v9344)
  t294 = (v10652 + v10480)
  t295 = (v10639 - v10480)
  t296 = (v10662 - v10556)
  t297 = (v10686 - v10654)
  t298 = (v10708 + v10700)
  t299 = (v10654 + v9837)
  t300 = (v10734 + v10726)
  t301 = (v10778 - v10771)
  t302 = (v10788 + v10780)
  t303 = concat(extract<63:8>(v10780), 0x0)
  t304 = concat(extract<63:8>(v10568), 0x36)
  t305 = concat(extract<63:8>(v10589), ((v8855 == 0) ? 0x1 : 0x0))
  t306 = concat(0x0, (0x36 & ((v8855 == 0) ? 0x1 : 0x0)))
  t307 = zext<?>(v10830)
  t308 = (v10840 | v9578)
  t309 = (v10790 * v10847)
  t310 = (v10867 + v10875)
  t311 = (v10898 - v10578)
  t312 = (v11007 - v10578)
  t313 = (v11058 - v11056)
  t314 = (v11086 | v11068)
  t315 = (v11088 * v11060)
  t316 = (v11095 + v11056)
  t317 = (v11476 - v11099)
  t318 = (v11514 + v11507)
  t319 = (v11586 * v9649)
  t320 = (v11592 + v11588)
  t321 = (v11604 - v11606)
  t322 = (v11608 * v10847)
  t323 = (v11616 + v11606)
  t324 = zext<?>(v11660)
  t325 = (v11682 >> 0x1d)
  t326 = (v11698 - v11643)
  t327 = (v11602 * v11731)
  t328 = (v11731 & v11748)
  t329 = zext<?>(v11757)
  t330 = zext<?>(v11762)
  t331 = zext<?>(v11770)
  t332 = zext<?>(v11778)
  t333 = (v11786 >> 0x1e)
  t334 = zext<?>(v11806)
  t335 = zext<?>(v11809)
  t336 = (v11869 << 0x1e)
  t337 = (v11779 | v11879)
  t338 = (v11643 >> 0x3b)
  t339 = zext<?>(v11920)
  t340 = zext<?>(v11928)
  t341 = (v11902 >> 0x3c)
  t342 = concat(extract<63:8>(v11810), (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0))
  t343 = concat(0x0, (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0))
  t344 = concat(0x0, extract<7:0>(v11936))
  t345 = concat(0x0, (extract<7:0>(v11936) + (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0)))
  t346 = zext<?>(v12075)
  t347 = (v12076 << 0x3c)
  t348 = (v11886 & v12085)
  t349 = (v12087 | v12078)
  t350 = (v12101 & v12103)
  t351 = (v12112 >> 0x1f)
  t352 = (v12114 & v12103)
  t353 = (v12094 >> 0x1f)
  t354 = (v12128 & v12103)
  t355 = (v12142 * v11750)
  t356 = (v12172 * v12121)
  t357 = (v12178 << 0x1f)
  t358 = (v12187 * v12144)
  t359 = (v12193 << 0x1f)
  t360 = (v12195 + v12157)
  t361 = (v12202 + v12180)
  t362 = concat(0x0, ((extract<7:0>(v11936) + (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0)) & 0xc))
  t363 = (v12210 & v12227)
  t364 = (v12247 & v12227)
  t365 = zext<?>(v12267)
  t366 = zext<?>(v12272)
  t367 = zext<?>(v12282)
  t368 = zext<?>(v12285)
  t369 = (v12293 >> 0x1e)
  t370 = (v12212 >> 0x1e)
  t371 = zext<?>(v12309)
  t372 = zext<?>(v12312)
  t373 = concat(0x0, (((~(v12331) & ~(v12335)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v12339)
  t375 = zext<?>(v12348)
  t376 = zext<?>(v12357)
  t377 = (v12349 << 0x1e)
  t378 = (v12286 | v12365)
  t379 = (v12280 >> 0x3c)
  t380 = concat(extract<63:8>(v12358), (((~(v12388) & ~(v12392)) == 1) ? 0x1 : 0x0))
  t381 = concat(extract<63:8>(v12365), ((v12401 == 1) ? 0x1 : 0x0))
  t382 = concat(0x0, (((extract<7:0>(v11936) + (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0)) & 0xc) >> 0x2))
  t383 = zext<?>(v12413)
  t384 = zext<?>(v12418)
  t385 = zext<?>(v12423)
  t386 = (v12428 >> 0x3e)
  t387 = zext<?>(v12437)
  t388 = zext<?>(v12442)
  t389 = zext<?>(v12451)
  t390 = (v12174 >> 0x1f)
  t391 = zext<?>(v12467)
  t392 = (v12189 >> 0x1f)
  t393 = zext<?>(v12483)
  t394 = concat(0x0, ((((~(v12331) & ~(v12335)) == 1) ? 0x1 : 0x0) & ((v12401 == 1) ? 0x1 : 0x0)))
  t395 = concat(0x0, (((((~(v12331) & ~(v12335)) == 1) ? 0x1 : 0x0) & ((v12401 == 1) ? 0x1 : 0x0)) | (((~(v12388) & ~(v12392)) == 1) ? 0x1 : 0x0)))
  t396 = (v12508 >> 0x3c)
  t397 = concat(0x0, (((~(v12528) & ~(v12532)) == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v12536)
  t399 = concat(0x0, (((~(v12554) & ~(v12558)) == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v12562)
  t401 = concat(extract<63:8>(v12510), (extract<7:0>(v12510) + extract<7:0>(v12379)))
  t402 = concat(extract<63:8>(v12563), (extract<7:0>(v12562) << 0x2))
  t403 = concat(extract<63:8>(v12510), ((extract<7:0>(v12510) + extract<7:0>(v12379)) + (extract<7:0>(v12562) << 0x2)))
  t404 = concat(extract<63:8>(v12510), (((extract<7:0>(v12510) + extract<7:0>(v12379)) + (extract<7:0>(v12562) << 0x2)) + (((((~(v12331) & ~(v12335)) == 1) ? 0x1 : 0x0) & ((v12401 == 1) ? 0x1 : 0x0)) | (((~(v12388) & ~(v12392)) == 1) ? 0x1 : 0x0))))
  t405 = (v12372 & v12602)
  t406 = zext<?>(v12612)
  t407 = (v12613 << 0x3c)
  t408 = (v12604 | v12615)
  t409 = -(v12622)
  t410 = (v12680 * v12672)
  t411 = (v12622 + v12682)
  t412 = (v13214 - v12705)
  t413 = (v13245 + v13238)
  t414 = (v13265 + v13261)
  t415 = (v12672 - v13267)
  t416 = (v13294 - v12705)
  t417 = (v13296 + v13287)
  t418 = (v12705 + v13261)
  t419 = (v13304 - v13261)
  t420 = (v13374 + v10331)
  t421 = (v13376 * v13384)
  t422 = (v13390 - v13386)
  t423 = (v13400 + v13392)
  t424 = (v13386 + v9837)
  t425 = (v13418 + v13410)
  t426 = (v13402 * v13428)
  t427 = (v13420 + v13430)
  t428 = (v13453 * v13384)
  t429 = (v13459 + v13455)
  t430 = (v13455 - v13469)
  t431 = (v13481 + v13473)
  t432 = (v13483 * v13428)
  t433 = (v13473 - v13491)
  t434 = (v13503 + v13495)
  t435 = (v13495 - v13513)
  t436 = (v13525 + v13517)
  t437 = (v13547 + v13539)
  t438 = (v13469 + v9818)
  t439 = (v13561 + v13491)
  t440 = (v13569 + v13513)
  t441 = (v13601 + v13593)
  t442 = (v13603 + v13085)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v3286)
  t528 = extract<55:48>(v3286)
  t529 = extract<47:40>(v3286)
  t530 = extract<39:32>(v3286)
  t531 = extract<31:24>(v3286)
  t532 = extract<23:16>(v3286)
  t533 = extract<15:8>(v3286)
  t534 = extract<63:56>(v3299)
  t535 = extract<55:48>(v3299)
  t536 = extract<47:40>(v3299)
  t537 = extract<39:32>(v3299)
  t538 = extract<31:24>(v3299)
  t539 = extract<23:16>(v3299)
  t540 = extract<15:8>(v3299)
  t541 = extract<63:56>(v3312)
  t542 = extract<55:48>(v3312)
  t543 = extract<47:40>(v3312)
  t544 = extract<39:32>(v3312)
  t545 = extract<31:24>(v3312)
  t546 = extract<23:16>(v3312)
  t547 = extract<15:8>(v3312)
  t548 = extract<63:56>(v3325)
  t549 = extract<55:48>(v3325)
  t550 = extract<47:40>(v3325)
  t551 = extract<39:32>(v3325)
  t552 = extract<31:24>(v3325)
  t553 = extract<23:16>(v3325)
  t554 = extract<15:8>(v3325)
  t555 = extract<63:56>(v3338)
  t556 = extract<55:48>(v3338)
  t557 = extract<47:40>(v3338)
  t558 = extract<39:32>(v3338)
  t559 = extract<31:24>(v3338)
  t560 = extract<23:16>(v3338)
  t561 = extract<15:8>(v3338)
  t562 = extract<63:56>(v3351)
  t563 = extract<55:48>(v3351)
  t564 = extract<47:40>(v3351)
  t565 = extract<39:32>(v3351)
  t566 = extract<31:24>(v3351)
  t567 = extract<23:16>(v3351)
  t568 = extract<15:8>(v3351)
  t569 = extract<31:0>(v6401)
  t570 = (v6403 & 0x1ffffff)
  t571 = extract<31:0>((0x4 + v6401))
  t572 = (v6414 & 0x1ffffff)
  t573 = extract<31:0>(v6429)
  t574 = (v6436 & 0x1ffffff)
  t575 = (v6417 - v6406)
  t576 = (extract<31:0>(v6429) + zext<?>(v6449))
  t577 = (0x1ffffff & v6455)
  t578 = (v6471 - v6439)
  t579 = (extract<15:0>(v6493) + zext<?>(v6502))
  t580 = zext<?>(v6525)
  t581 = extract<63:56>(v6677)
  t582 = extract<55:48>(v6677)
  t583 = extract<47:40>(v6677)
  t584 = extract<39:32>(v6677)
  t585 = extract<31:24>(v6677)
  t586 = extract<23:16>(v6677)
  t587 = extract<15:8>(v6677)
  t588 = extract<63:56>(v6693)
  t589 = extract<55:48>(v6693)
  t590 = extract<47:40>(v6693)
  t591 = extract<39:32>(v6693)
  t592 = extract<31:24>(v6693)
  t593 = extract<23:16>(v6693)
  t594 = extract<15:8>(v6693)
  t595 = extract<63:56>(v6843)
  t596 = extract<55:48>(v6843)
  t597 = extract<47:40>(v6843)
  t598 = extract<39:32>(v6843)
  t599 = extract<31:24>(v6843)
  t600 = extract<23:16>(v6843)
  t601 = extract<15:8>(v6843)
  t602 = extract<63:56>(v6903)
  t603 = extract<55:48>(v6903)
  t604 = extract<47:40>(v6903)
  t605 = extract<39:32>(v6903)
  t606 = extract<31:24>(v6903)
  t607 = extract<23:16>(v6903)
  t608 = extract<15:8>(v6903)
  t609 = extract<31:0>((v6901 + v6922))
  t610 = (v6929 + 0x9571e315)
  t611 = extract<63:56>(v6967)
  t612 = extract<55:48>(v6967)
  t613 = extract<47:40>(v6967)
  t614 = extract<39:32>(v6967)
  t615 = extract<31:24>(v6967)
  t616 = extract<23:16>(v6967)
  t617 = extract<15:8>(v6967)
  t618 = extract<31:0>(v7105)
  t619 = (v7107 & 0x1ffff)
  t620 = extract<31:0>((v7118 + v6901))
  t621 = (v7125 + 0xf8ec7123)
  t622 = (v7128 & 0x1ffff)
  t623 = (extract<31:0>(v7105) >> 0x11)
  t624 = (v7137 - v7110)
  t625 = (extract<31:0>(v7193) << 0x11)
  t626 = (v7201 | v7137)
  t627 = extract<63:56>(v7607)
  t628 = extract<55:48>(v7607)
  t629 = extract<47:40>(v7607)
  t630 = extract<39:32>(v7607)
  t631 = extract<31:24>(v7607)
  t632 = extract<23:16>(v7607)
  t633 = extract<15:8>(v7607)
  t634 = extract<63:56>(v7757)
  t635 = extract<55:48>(v7757)
  t636 = extract<47:40>(v7757)
  t637 = extract<39:32>(v7757)
  t638 = extract<31:24>(v7757)
  t639 = extract<23:16>(v7757)
  t640 = extract<15:8>(v7757)
  t641 = extract<31:0>(v7784)
  t642 = (v7856 & 0x3fffffff)
  t643 = extract<31:0>((0x8 + v7784))
  t644 = (v7867 & 0x3fffffff)
  t645 = extract<31:0>(v7880)
  t646 = (v7887 & 0x3fffffff)
  t647 = (v7870 - v7859)
  t648 = (extract<31:0>(v7880) + zext<?>(v7900))
  t649 = (v7906 & 0x3fffffff)
  t650 = (v7917 - v7890)
  t651 = (extract<7:0>(v7941) + zext<?>(v7950))
  t652 = zext<?>(v7964)
  t653 = extract<63:56>(v8068)
  t654 = extract<55:48>(v8068)
  t655 = extract<47:40>(v8068)
  t656 = extract<39:32>(v8068)
  t657 = extract<31:24>(v8068)
  t658 = extract<23:16>(v8068)
  t659 = extract<15:8>(v8068)
  t660 = (v8134 - 0x8)
  t661 = (extract<31:0>(v8121) + zext<?>(v8143))
  t662 = extract<63:56>(v8206)
  t663 = extract<55:48>(v8206)
  t664 = extract<47:40>(v8206)
  t665 = extract<39:32>(v8206)
  t666 = extract<31:24>(v8206)
  t667 = extract<23:16>(v8206)
  t668 = extract<15:8>(v8206)
  t669 = extract<63:56>(v8291)
  t670 = extract<55:48>(v8291)
  t671 = extract<47:40>(v8291)
  t672 = extract<39:32>(v8291)
  t673 = extract<31:24>(v8291)
  t674 = extract<23:16>(v8291)
  t675 = extract<15:8>(v8291)
  t676 = (v8482 - v8489)
  t677 = (extract<31:0>(v8508) & extract<31:0>(v8429))
  t678 = extract<63:56>(v8551)
  t679 = extract<55:48>(v8551)
  t680 = extract<47:40>(v8551)
  t681 = extract<39:32>(v8551)
  t682 = extract<31:24>(v8550)
  t683 = extract<23:16>(v8550)
  t684 = extract<15:8>(v8550)
  t685 = extract<63:56>(v8130)
  t686 = extract<55:48>(v8130)
  t687 = extract<47:40>(v8130)
  t688 = extract<39:32>(v8130)
  t689 = extract<31:24>(v8130)
  t690 = extract<23:16>(v8130)
  t691 = extract<15:8>(v8130)
  t692 = extract<63:56>(v8576)
  t693 = extract<55:48>(v8576)
  t694 = extract<47:40>(v8576)
  t695 = extract<39:32>(v8576)
  t696 = extract<31:24>(v8576)
  t697 = extract<23:16>(v8576)
  t698 = extract<15:8>(v8576)
  t699 = (extract<31:0>(v8859) & 0x1)
  t700 = extract<63:56>(v9075)
  t701 = extract<55:48>(v9075)
  t702 = extract<47:40>(v9075)
  t703 = extract<39:32>(v9075)
  t704 = extract<31:24>(v9074)
  t705 = extract<23:16>(v9074)
  t706 = extract<15:8>(v9074)
  t707 = extract<63:56>(v9228)
  t708 = extract<55:48>(v9228)
  t709 = extract<47:40>(v9228)
  t710 = extract<39:32>(v9228)
  t711 = extract<31:24>(v9228)
  t712 = extract<23:16>(v9228)
  t713 = extract<15:8>(v9228)
  t714 = extract<63:56>(v9649)
  t715 = extract<55:48>(v9649)
  t716 = extract<47:40>(v9649)
  t717 = extract<39:32>(v9649)
  t718 = extract<31:24>(v9649)
  t719 = extract<23:16>(v9649)
  t720 = extract<15:8>(v9649)
  t721 = extract<63:56>(v9723)
  t722 = extract<55:48>(v9723)
  t723 = extract<47:40>(v9723)
  t724 = extract<39:32>(v9723)
  t725 = extract<31:24>(v9723)
  t726 = extract<23:16>(v9723)
  t727 = extract<15:8>(v9723)
  t728 = extract<63:56>(v9795)
  t729 = extract<55:48>(v9795)
  t730 = extract<47:40>(v9795)
  t731 = extract<39:32>(v9795)
  t732 = extract<31:24>(v9795)
  t733 = extract<23:16>(v9795)
  t734 = extract<15:8>(v9795)
  t735 = extract<63:56>(v9818)
  t736 = extract<55:48>(v9818)
  t737 = extract<47:40>(v9818)
  t738 = extract<39:32>(v9818)
  t739 = extract<31:24>(v9818)
  t740 = extract<23:16>(v9818)
  t741 = extract<15:8>(v9818)
  t742 = extract<63:56>(v9850)
  t743 = extract<55:48>(v9850)
  t744 = extract<47:40>(v9850)
  t745 = extract<39:32>(v9850)
  t746 = extract<31:24>(v9850)
  t747 = extract<23:16>(v9850)
  t748 = extract<15:8>(v9850)
  t749 = extract<63:56>(v9863)
  t750 = extract<55:48>(v9863)
  t751 = extract<47:40>(v9863)
  t752 = extract<39:32>(v9863)
  t753 = extract<31:24>(v9863)
  t754 = extract<23:16>(v9863)
  t755 = extract<15:8>(v9863)
  t756 = extract<63:56>(v9876)
  t757 = extract<55:48>(v9876)
  t758 = extract<47:40>(v9876)
  t759 = extract<39:32>(v9876)
  t760 = extract<31:24>(v9876)
  t761 = extract<23:16>(v9876)
  t762 = extract<15:8>(v9876)
  t763 = extract<63:56>(v9902)
  t764 = extract<55:48>(v9902)
  t765 = extract<47:40>(v9902)
  t766 = extract<39:32>(v9902)
  t767 = extract<31:24>(v9902)
  t768 = extract<23:16>(v9902)
  t769 = extract<15:8>(v9902)
  t770 = extract<63:56>(v9915)
  t771 = extract<55:48>(v9915)
  t772 = extract<47:40>(v9915)
  t773 = extract<39:32>(v9915)
  t774 = extract<31:24>(v9915)
  t775 = extract<23:16>(v9915)
  t776 = extract<15:8>(v9915)
  t777 = extract<63:56>(v9928)
  t778 = extract<55:48>(v9928)
  t779 = extract<47:40>(v9928)
  t780 = extract<39:32>(v9928)
  t781 = extract<31:24>(v9928)
  t782 = extract<23:16>(v9928)
  t783 = extract<15:8>(v9928)
  t784 = extract<63:56>(v10331)
  t785 = extract<55:48>(v10331)
  t786 = extract<47:40>(v10331)
  t787 = extract<39:32>(v10331)
  t788 = extract<31:24>(v10331)
  t789 = extract<23:16>(v10331)
  t790 = extract<15:8>(v10331)
  t791 = extract<63:56>(v10400)
  t792 = extract<55:48>(v10400)
  t793 = extract<47:40>(v10400)
  t794 = extract<39:32>(v10400)
  t795 = extract<31:24>(v10400)
  t796 = extract<23:16>(v10400)
  t797 = extract<15:8>(v10400)
  t798 = extract<63:56>(v10750)
  t799 = extract<55:48>(v10750)
  t800 = extract<47:40>(v10750)
  t801 = extract<39:32>(v10750)
  t802 = extract<31:24>(v10750)
  t803 = extract<23:16>(v10750)
  t804 = extract<15:8>(v10750)
  t805 = (0x36 & ((v8855 == 0) ? 0x1 : 0x0))
  t806 = zext<?>(v10829)
  t807 = extract<63:56>(v10847)
  t808 = extract<55:48>(v10847)
  t809 = extract<47:40>(v10847)
  t810 = extract<39:32>(v10847)
  t811 = extract<31:24>(v10847)
  t812 = extract<23:16>(v10847)
  t813 = extract<15:8>(v10847)
  t814 = extract<63:56>(v10879)
  t815 = extract<55:48>(v10879)
  t816 = extract<47:40>(v10879)
  t817 = extract<39:32>(v10879)
  t818 = extract<31:24>(v10879)
  t819 = extract<23:16>(v10879)
  t820 = extract<15:8>(v10879)
  t821 = extract<63:56>(v11037)
  t822 = extract<55:48>(v11037)
  t823 = extract<47:40>(v11037)
  t824 = extract<39:32>(v11037)
  t825 = extract<31:24>(v11037)
  t826 = extract<23:16>(v11037)
  t827 = extract<15:8>(v11037)
  t828 = extract<63:56>(v11068)
  t829 = extract<55:48>(v11068)
  t830 = extract<47:40>(v11068)
  t831 = extract<39:32>(v11068)
  t832 = extract<63:56>(v11536)
  t833 = extract<55:48>(v11536)
  t834 = extract<47:40>(v11536)
  t835 = extract<39:32>(v11536)
  t836 = extract<31:24>(v11536)
  t837 = extract<23:16>(v11536)
  t838 = extract<15:8>(v11536)
  t839 = extract<63:56>(v11620)
  t840 = extract<55:48>(v11620)
  t841 = extract<47:40>(v11620)
  t842 = extract<39:32>(v11620)
  t843 = extract<31:24>(v11620)
  t844 = extract<23:16>(v11620)
  t845 = extract<15:8>(v11620)
  t846 = extract<31:0>(v11643)
  t847 = extract<63:56>(v11712)
  t848 = extract<55:48>(v11712)
  t849 = extract<47:40>(v11712)
  t850 = extract<39:32>(v11712)
  t851 = extract<31:24>(v11712)
  t852 = extract<23:16>(v11712)
  t853 = extract<15:8>(v11712)
  t854 = extract<63:56>(v11733)
  t855 = extract<55:48>(v11733)
  t856 = extract<47:40>(v11733)
  t857 = extract<39:32>(v11733)
  t858 = extract<31:24>(v11733)
  t859 = extract<23:16>(v11733)
  t860 = extract<15:8>(v11733)
  t861 = (v11757 & 0x3fffffff)
  t862 = (v11660 & 0x3fffffff)
  t863 = extract<31:0>(v11788)
  t864 = (extract<31:0>(v11788) & 0x3fffffff)
  t865 = (v11806 & 0x3fffffff)
  t866 = (v11809 - v11920)
  t867 = (extract<7:0>(v11936) + (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0))
  t868 = zext<?>(v12074)
  t869 = extract<63:56>(v11750)
  t870 = extract<55:48>(v11750)
  t871 = extract<47:40>(v11750)
  t872 = extract<39:32>(v11750)
  t873 = extract<31:24>(v11750)
  t874 = extract<23:16>(v11750)
  t875 = extract<15:8>(v11750)
  t876 = extract<63:56>(v12157)
  t877 = extract<55:48>(v12157)
  t878 = extract<47:40>(v12157)
  t879 = extract<39:32>(v12157)
  t880 = extract<31:24>(v12157)
  t881 = extract<23:16>(v12157)
  t882 = extract<15:8>(v12157)
  t883 = extract<63:56>(v12229)
  t884 = extract<55:48>(v12229)
  t885 = extract<47:40>(v12229)
  t886 = extract<39:32>(v12229)
  t887 = extract<31:24>(v12229)
  t888 = extract<23:16>(v12229)
  t889 = extract<15:8>(v12229)
  t890 = extract<63:56>(v12249)
  t891 = extract<55:48>(v12249)
  t892 = extract<47:40>(v12249)
  t893 = extract<39:32>(v12249)
  t894 = extract<31:24>(v12249)
  t895 = extract<23:16>(v12249)
  t896 = extract<15:8>(v12249)
  t897 = extract<31:0>(v12212)
  t898 = (v12267 & 0x3fffffff)
  t899 = extract<31:0>((v12280 + v12212))
  t900 = (v12282 & 0x3fffffff)
  t901 = extract<31:0>(v12302)
  t902 = (v12309 & 0x3fffffff)
  t903 = (v12272 - v12285)
  t904 = (extract<31:0>(v12295) + extract<31:0>(v12337))
  t905 = (extract<31:0>(v12302) + v12339)
  t906 = (0x3fffffff & v12348)
  t907 = (v12312 - v12357)
  t908 = (v12339 & 0x3fffffff)
  t909 = (((extract<7:0>(v11936) + (((~(v11954) & ~(v11958)) == 1) ? 0x1 : 0x0)) & 0xc) >> 0x2)
  t910 = zext<?>(v12412)
  t911 = (extract<31:0>(v12416) * v12413)
  t912 = (extract<31:0>(v12121) * extract<31:0>(v12135))
  t913 = (extract<31:0>(v12430) * extract<31:0>(v12105))
  t914 = (v12437 + v12418)
  t915 = (v12442 + v12423)
  t916 = (extract<31:0>(v12460) + v12451)
  t917 = (extract<31:0>(v12476) + v12467)
  t918 = (v12157 - v12524)
  t919 = (extract<31:0>(v12534) + v12483)
  t920 = (v12524 - v12506)
  t921 = (extract<31:0>(v12560) + v12536)
  t922 = (((extract<7:0>(v12510) + extract<7:0>(v12379)) + (extract<7:0>(v12562) << 0x2)) + (((((~(v12331) & ~(v12335)) == 1) ? 0x1 : 0x0) & ((v12401 == 1) ? 0x1 : 0x0)) | (((~(v12388) & ~(v12392)) == 1) ? 0x1 : 0x0)))
  t923 = zext<?>(v12611)
  t924 = extract<63:56>(v12682)
  t925 = extract<55:48>(v12682)
  t926 = extract<47:40>(v12682)
  t927 = extract<39:32>(v12682)
  t928 = extract<31:24>(v12682)
  t929 = extract<23:16>(v12682)
  t930 = extract<15:8>(v12682)
  t931 = extract<63:56>(v13085)
  t932 = extract<55:48>(v13085)
  t933 = extract<47:40>(v13085)
  t934 = extract<39:32>(v13085)
  t935 = extract<31:24>(v13085)
  t936 = extract<23:16>(v13085)
  t937 = extract<15:8>(v13085)
  t938 = extract<63:56>(v13098)
  t939 = extract<55:48>(v13098)
  t940 = extract<47:40>(v13098)
  t941 = extract<39:32>(v13098)
  t942 = extract<31:24>(v13098)
  t943 = extract<23:16>(v13098)
  t944 = extract<15:8>(v13098)
  t945 = extract<63:56>(v13111)
  t946 = extract<55:48>(v13111)
  t947 = extract<47:40>(v13111)
  t948 = extract<39:32>(v13111)
  t949 = extract<31:24>(v13111)
  t950 = extract<23:16>(v13111)
  t951 = extract<15:8>(v13111)
  t952 = extract<63:56>(v13124)
  t953 = extract<55:48>(v13124)
  t954 = extract<47:40>(v13124)
  t955 = extract<39:32>(v13124)
  t956 = extract<31:24>(v13124)
  t957 = extract<23:16>(v13124)
  t958 = extract<15:8>(v13124)
  t959 = extract<63:56>(v13150)
  t960 = extract<55:48>(v13150)
  t961 = extract<47:40>(v13150)
  t962 = extract<39:32>(v13150)
  t963 = extract<31:24>(v13150)
  t964 = extract<23:16>(v13150)
  t965 = extract<15:8>(v13150)
  t966 = extract<63:56>(v13163)
  t967 = extract<55:48>(v13163)
  t968 = extract<47:40>(v13163)
  t969 = extract<39:32>(v13163)
  t970 = extract<31:24>(v13163)
  t971 = extract<23:16>(v13163)
  t972 = extract<15:8>(v13163)
  t973 = extract<63:56>(v13176)
  t974 = extract<55:48>(v13176)
  t975 = extract<47:40>(v13176)
  t976 = extract<39:32>(v13176)
  t977 = extract<31:24>(v13176)
  t978 = extract<23:16>(v13176)
  t979 = extract<15:8>(v13176)
  t980 = extract<63:56>(v13189)
  t981 = extract<55:48>(v13189)
  t982 = extract<47:40>(v13189)
  t983 = extract<39:32>(v13189)
  t984 = extract<31:24>(v13189)
  t985 = extract<23:16>(v13189)
  t986 = extract<15:8>(v13189)
  t987 = extract<63:56>(v13342)
  t988 = extract<55:48>(v13342)
  t989 = extract<47:40>(v13342)
  t990 = extract<39:32>(v13342)
  t991 = extract<31:24>(v13342)
  t992 = extract<23:16>(v13342)
  t993 = extract<15:8>(v13342)
  t994 = extract<63:56>(v13361)
  t995 = extract<55:48>(v13361)
  t996 = extract<47:40>(v13361)
  t997 = extract<39:32>(v13361)
  t998 = extract<31:24>(v13361)
  t999 = extract<23:16>(v13361)
  t1000 = extract<15:8>(v13361)
  t1001 = extract<63:56>(v13434)
  t1002 = extract<55:48>(v13434)
  t1003 = extract<47:40>(v13434)
  t1004 = extract<39:32>(v13434)
  t1005 = extract<31:24>(v13434)
  t1006 = extract<23:16>(v13434)
  t1007 = extract<15:8>(v13434)
  t1008 = extract<7:0>(v13701)
  t1009 = (0x2 * extract<7:0>(v13701))
  t1010 = (0x3 * extract<7:0>(v13701))
  t1011 = (0x4 * extract<7:0>(v13701))
  t1012 = (0x5 * extract<7:0>(v13701))
  t1013 = (0x6 * extract<7:0>(v13701))
  t1014 = (0x7 * extract<7:0>(v13701))
  t1015 = (0x8 * extract<7:0>(v13701))
  t1016 = (0x9 * extract<7:0>(v13701))
  t1017 = (0xa * extract<7:0>(v13701))
  t1018 = (0xb * extract<7:0>(v13701))
  t1019 = (0xc * extract<7:0>(v13701))
  t1020 = (0xd * extract<7:0>(v13701))
  t1021 = (0xe * extract<7:0>(v13701))
  t1022 = (0xf * extract<7:0>(v13701))
  t1023 = (0x10 * extract<7:0>(v13701))
  t1024 = (0x11 * extract<7:0>(v13701))
  t1025 = (0x12 * extract<7:0>(v13701))
  t1026 = (0x13 * extract<7:0>(v13701))
  t1027 = (0x14 * extract<7:0>(v13701))
  t1028 = (0x15 * extract<7:0>(v13701))
  t1029 = (0x16 * extract<7:0>(v13701))
  t1030 = (0x17 * extract<7:0>(v13701))
  t1031 = (0x18 * extract<7:0>(v13701))
  t1032 = (0x19 * extract<7:0>(v13701))
  t1033 = (0x1a * extract<7:0>(v13701))
  t1034 = (0x1b * extract<7:0>(v13701))
  t1035 = (0x1c * extract<7:0>(v13701))
  t1036 = (0x1d * extract<7:0>(v13701))
  t1037 = (0x1e * extract<7:0>(v13701))
  t1038 = (0x1f * extract<7:0>(v13701))
  t1039 = (0x20 * extract<7:0>(v13701))
  t1040 = (0x21 * extract<7:0>(v13701))
  t1041 = (0x22 * extract<7:0>(v13701))
  t1042 = (0x23 * extract<7:0>(v13701))
  t1043 = (0x24 * extract<7:0>(v13701))
  t1044 = (0x25 * extract<7:0>(v13701))
  t1045 = (0x26 * extract<7:0>(v13701))
  t1046 = (0x27 * extract<7:0>(v13701))
  t1047 = (0x28 * extract<7:0>(v13701))
  t1048 = (0x29 * extract<7:0>(v13701))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a228d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ae35c9: mov rbp, rsp
    rbp = v2770;

    // 0x180ae35d3: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180ae35df: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ae35fa: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ae3643: mov r14, rax
    r14 = v2885;

    // 0x180ae3646: xor r14, r9
    r14 = v2887;

    // 0x180ae364d: mov rcx, r14
    rcx = v2898;

    // 0x180ae3654: mov rdi, r14
    rdi = v2898;

    // 0x180ae367c: mov r14, rax
    r14 = v2885;

    // 0x180ae367f: xor r14, r8
    r14 = v2948;

    // 0x180ae3686: mov rcx, r14
    rcx = v2959;

    // 0x180ae368d: mov r9, r14
    r9 = v2959;

    // 0x180ae36ab: mov r14, rax
    r14 = v2885;

    // 0x180ae36b2: xor r14, r8
    r14 = v3006;

    // 0x180ae36b9: mov rcx, r14
    rcx = v3028;

    // 0x180ae36c0: mov r15, r14
    r15 = v3028;

    // 0x180ae36d7: mov r13, rcx
    r13 = v3059;

    // 0x180ae370b: or rcx, r13
    rcx = v3066;

    // 0x180ae371c: xor rax, r8
    rax = v3146;

    // 0x180ae3723: mov rcx, rax
    rcx = v3155;

    // 0x180ae372a: mov r15, rax
    r15 = v3155;

    // 0x180ae3772: imul rcx, r8
    rcx = v3235;

    // 0x180ae3776: mov r15, r8
    r15 = v3226;

    // 0x180ae3789: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180ae3794: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180ae37a0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ae37ac: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180ae37bb: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ae37ca: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ae37d6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180ae388e: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180ae38a6: imul rdi, r15
    rdi = v3561;

    // 0x180ae38be: mov rcx, r13
    rcx = v3364;

    // 0x180ae38d1: imul r8, r15
    r8 = v3615;

    // 0x180ae38d5: mov r13, r15
    r13 = v3584;

    // 0x180ae3906: add rdi, r12
    rdi = v3691;

    // 0x180ae3925: mov r8, qword ptr [rbp - 0x48]
    r8 = v3338;

    // 0x180ae392d: sub r8, r12
    r8 = t1;

    // 0x180ae3930: add rdi, r8
    rdi = t2;

    // 0x180ae393d: add r14, rdi
    r14 = t3;

    // 0x180ae3962: mov r15, rsi
    r15 = v2824;

    // 0x180ae39f5: imul rdx, qword ptr [rbp - 0x50]
    rdx = v3965;

    // 0x180ae3a00: imul rsi, r13
    rsi = v3985;

    // 0x180ae3a2e: add rdx, rdi
    rdx = v4048;

    // 0x180ae3a3e: mov rsi, rax
    rsi = v3541;

    // 0x180ae3b19: mov r10, rax
    r10 = v4305;

    // 0x180ae3b26: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2885;

    // 0x180ae3b2a: xor rsi, rax
    rsi = v4315;

    // 0x180ae3b31: mov rcx, rsi
    rcx = v4326;

    // 0x180ae3b38: mov rdi, rsi
    rdi = v4326;

    // 0x180ae3b4c: mov r8, rdi
    r8 = v4366;

    // 0x180ae3b60: mov r15, qword ptr [rbp - 0x78]
    r15 = v2826;

    // 0x180ae3b64: mov rax, r15
    rax = v4388;

    // 0x180ae3b67: xor rax, rdi
    rax = v4386;

    // 0x180ae3b6e: mov rcx, rax
    rcx = v4399;

    // 0x180ae3b75: mov rsi, rax
    rsi = v4399;

    // 0x180ae3b8c: mov r14, r15
    r14 = v4388;

    // 0x180ae3b8f: xor r14, r9
    r14 = v4435;

    // 0x180ae3b96: mov rcx, r14
    rcx = v4446;

    // 0x180ae3b9d: mov rax, r14
    rax = v4446;

    // 0x180ae3bbf: mov r9, r15
    r9 = v4388;

    // 0x180ae3bc2: xor r9, rdi
    r9 = v4497;

    // 0x180ae3bc9: mov rcx, r9
    rcx = v4508;

    // 0x180ae3bd0: mov r14, r9
    r14 = v4508;

    // 0x180ae3bfe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3226;

    // 0x180ae3c02: mov r11, qword ptr [rbp - 8]
    r11 = v4099;

    // 0x180ae3c06: imul r11, rsi
    r11 = v4575;

    // 0x180ae3c1f: imul r14, qword ptr [rbp - 0x18]
    r14 = v4604;

    // 0x180ae3c24: mov r11, qword ptr [rbp - 0x40]
    r11 = v3808;

    // 0x180ae3c28: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4137;

    // 0x180ae3c55: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4267;

    // 0x180ae3c79: imul rdi, rsi
    rdi = v4714;

    // 0x180ae3c90: mov r10, r15
    r10 = v4388;

    // 0x180ae3c93: xor r10, r9
    r10 = v4742;

    // 0x180ae3c9a: mov rcx, r10
    rcx = v4753;

    // 0x180ae3ca1: mov r13, r10
    r13 = v4753;

    // 0x180ae3cc9: mov r11, r8
    r11 = v4817;

    // 0x180ae3cd6: mov r10, r15
    r10 = v4388;

    // 0x180ae3cd9: xor r10, r9
    r10 = v4821;

    // 0x180ae3ce0: mov rcx, r10
    rcx = v4832;

    // 0x180ae3ce7: mov r8, r10
    r8 = v4832;

    // 0x180ae3d1a: mov rcx, r8
    rcx = v4911;

    // 0x180ae3d31: add r8, rdi
    r8 = v4722;

    // 0x180ae3d3e: mov rax, qword ptr [rbp - 0x30]
    rax = v2885;

    // 0x180ae3d42: mov rdx, rax
    rdx = v4963;

    // 0x180ae3d45: xor rdx, rdi
    rdx = v4961;

    // 0x180ae3d4c: mov rcx, rdx
    rcx = v4974;

    // 0x180ae3d53: mov rsi, rdx
    rsi = v4974;

    // 0x180ae3d6a: mov r10, rax
    r10 = v4963;

    // 0x180ae3d6d: mov r11, rax
    r11 = v4963;

    // 0x180ae3d70: xor r10, r9
    r10 = v5010;

    // 0x180ae3d77: mov rcx, r10
    rcx = v5023;

    // 0x180ae3d7e: mov rdx, r10
    rdx = v5023;

    // 0x180ae3da0: mov r9, rax
    r9 = v4963;

    // 0x180ae3da3: xor r9, rdi
    r9 = v5074;

    // 0x180ae3daa: mov rcx, r9
    rcx = v5085;

    // 0x180ae3db1: mov r10, r9
    r10 = v5085;

    // 0x180ae3ddf: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x180ae3de3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3584;

    // 0x180ae3dfd: mov r15, r13
    r15 = v5174;

    // 0x180ae3e00: imul r15, rax
    r15 = v5182;

    // 0x180ae3e04: or rdi, rcx
    rdi = v5116;

    // 0x180ae3e0e: mov rcx, qword ptr [rbp - 8]
    rcx = v4577;

    // 0x180ae3e24: mov rax, r11
    rax = v5014;

    // 0x180ae3e27: xor rax, r10
    rax = v5203;

    // 0x180ae3e2e: mov rcx, rax
    rcx = v5214;

    // 0x180ae3e35: mov r12, rax
    r12 = v5214;

    // 0x180ae3e4e: mov r9, qword ptr [rbp - 0x38]
    r9 = v3859;

    // 0x180ae3e52: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4620;

    // 0x180ae3e90: mov rdi, r11
    rdi = v5014;

    // 0x180ae3e93: xor rdi, rax
    rdi = v5332;

    // 0x180ae3e9a: mov rcx, rdi
    rcx = v5343;

    // 0x180ae3ea1: mov rsi, rdi
    rsi = v5343;

    // 0x180ae3ebc: mov rax, rsi
    rax = v5383;

    // 0x180ae3ec2: mov r11, r15
    r11 = v5184;

    // 0x180ae3ed5: mov rsi, rcx
    rsi = v5423;

    // 0x180ae3ee2: mov r15, qword ptr [rbp - 0x78]
    r15 = v2826;

    // 0x180ae3ee6: mov r14, r15
    r14 = v5435;

    // 0x180ae3ee9: xor r14, r9
    r14 = v5433;

    // 0x180ae3ef0: mov rcx, r14
    rcx = v5446;

    // 0x180ae3ef7: mov rdx, r14
    rdx = v5446;

    // 0x180ae3f0b: mov r10, r15
    r10 = v5435;

    // 0x180ae3f0e: xor r10, rax
    r10 = v5475;

    // 0x180ae3f15: mov rcx, r10
    rcx = v5486;

    // 0x180ae3f1c: mov r12, r10
    r12 = v5486;

    // 0x180ae3f4e: mov r10, r15
    r10 = v5435;

    // 0x180ae3f51: xor r10, r9
    r10 = v5553;

    // 0x180ae3f58: mov rcx, r10
    rcx = v5564;

    // 0x180ae3f5f: mov r14, r10
    r14 = v5564;

    // 0x180ae3f80: mov r12, rsi
    r12 = v5431;

    // 0x180ae3f83: imul r12, rbx
    r12 = v5620;

    // 0x180ae3f9a: mov r10, r15
    r10 = v5435;

    // 0x180ae3f9d: xor r10, r9
    r10 = v5642;

    // 0x180ae3fa4: mov rcx, r10
    rcx = v5653;

    // 0x180ae3fab: mov r14, r10
    r14 = v5653;

    // 0x180ae3fd9: mov rbx, rcx
    rbx = v5716;

    // 0x180ae3fea: mov rsi, r15
    rsi = v5435;

    // 0x180ae3fed: xor rsi, rax
    rsi = v5736;

    // 0x180ae3ff4: mov rcx, rsi
    rcx = v5747;

    // 0x180ae3ffb: mov r9, rsi
    r9 = v5747;

    // 0x180ae4012: mov rdx, r11
    rdx = v5411;

    // 0x180ae4039: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3286;

    // 0x180ae4040: mov r15, rsi
    r15 = v5843;

    // 0x180ae4043: xor r15, r9
    r15 = t4;

    // 0x180ae4046: imul r15, r9
    r15 = t5;

    // 0x180ae404a: mov rcx, r15
    rcx = v5854;

    // 0x180ae404d: shr rcx, 0x3c
    rcx = t6;

    // 0x180ae4051: mov r14, r15
    r14 = v5854;

    // 0x180ae4054: shr r14, 0x20
    r14 = t7;

    // 0x180ae4058: shr r14, cl
    r14 = t8;

    // 0x180ae4065: mov r11, rsi
    r11 = v5843;

    // 0x180ae4068: xor r11, rax
    r11 = t9;

    // 0x180ae406b: imul r11, rax
    r11 = t10;

    // 0x180ae406f: mov rcx, r11
    rcx = v5894;

    // 0x180ae4072: shr rcx, 0x3c
    rcx = t11;

    // 0x180ae4076: mov r10, r11
    r10 = v5894;

    // 0x180ae4079: shr r10, 0x20
    r10 = t12;

    // 0x180ae407d: shr r10, cl
    r10 = t13;

    // 0x180ae4080: xor r14, r15
    r14 = t14;

    // 0x180ae4083: imul r14, r9
    r14 = t15;

    // 0x180ae4087: xor r10, r11
    r10 = t16;

    // 0x180ae408a: imul r10, rax
    r10 = t17;

    // 0x180ae408e: xor r14, r10
    r14 = t18;

    // 0x180ae409b: xor r9, r14
    r9 = t19;

    // 0x180ae40a8: mov r11, rsi
    r11 = v5843;

    // 0x180ae40ab: xor r11, rax
    r11 = t20;

    // 0x180ae40ae: imul r11, rax
    r11 = t21;

    // 0x180ae40b2: mov rcx, r11
    rcx = v5972;

    // 0x180ae40b5: shr rcx, 0x3c
    rcx = t22;

    // 0x180ae40b9: mov r15, r11
    r15 = v5972;

    // 0x180ae40bc: shr r15, 0x20
    r15 = t23;

    // 0x180ae40c0: shr r15, cl
    r15 = t24;

    // 0x180ae40c3: xor r15, r11
    r15 = t25;

    // 0x180ae40c6: imul r15, rax
    r15 = t26;

    // 0x180ae40ca: xor r15, r10
    r15 = t27;

    // 0x180ae40d7: xor r14, r15
    r14 = t28;

    // 0x180ae40e4: mov r11, rsi
    r11 = v5843;

    // 0x180ae40e7: xor r11, rax
    r11 = t29;

    // 0x180ae40ea: imul r11, rax
    r11 = t30;

    // 0x180ae40ee: mov rcx, r11
    rcx = v6039;

    // 0x180ae40f1: shr rcx, 0x3c
    rcx = t31;

    // 0x180ae40f5: mov r15, r11
    r15 = v6039;

    // 0x180ae40f8: shr r15, 0x20
    r15 = t32;

    // 0x180ae40fc: shr r15, cl
    r15 = t33;

    // 0x180ae40ff: or r14, r9
    r14 = t34;

    // 0x180ae4102: xor r15, r11
    r15 = t35;

    // 0x180ae4105: imul r15, rax
    r15 = t36;

    // 0x180ae4109: xor r15, r10
    r15 = t37;

    // 0x180ae4116: xor rax, r15
    rax = t38;

    // 0x180ae411d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3808;

    // 0x180ae4131: sub r13, rdi
    r13 = v6130;

    // 0x180ae4141: or rax, r14
    rax = t39;

    // 0x180ae414c: mov rax, qword ptr [rbp - 0xc8]
    rax = v4635;

    // 0x180ae4158: mov rax, qword ptr [rbp - 0xc0]
    rax = v4650;

    // 0x180ae4164: mov rax, qword ptr [rbp - 0xb8]
    rax = v4665;

    // 0x180ae4170: mov rax, qword ptr [rbp - 0x20]
    rax = v4682;

    // 0x180ae4179: sete cl
    rcx = t40;

    // 0x180ae417c: mov rax, rcx
    rax = v6209;

    // 0x180ae4189: xor rsi, rdx
    rsi = t41;

    // 0x180ae418c: imul rsi, rdx
    rsi = t42;

    // 0x180ae4190: mov rcx, rsi
    rcx = v6222;

    // 0x180ae4193: shr rcx, 0x3c
    rcx = t43;

    // 0x180ae4197: mov r15, rsi
    r15 = v6222;

    // 0x180ae419a: mov r11, rsi
    r11 = v6222;

    // 0x180ae419d: shr r15, 0x20
    r15 = t44;

    // 0x180ae41a1: shr r15, cl
    r15 = t45;

    // 0x180ae41a6: mov rsi, rax
    rsi = v6253;

    // 0x180ae41a9: xor r15, r11
    r15 = t46;

    // 0x180ae41ac: imul r15, rdx
    r15 = t47;

    // 0x180ae41b0: xor r15, r10
    r15 = t48;

    // 0x180ae41b3: mov rax, r15
    rax = v6273;

    // 0x180ae41b6: sub rax, r8
    rax = t49;

    // 0x180ae41b9: sub rax, qword ptr [rbp - 0xa8]
    rax = t50;

    // 0x180ae41c0: sub rax, r12
    rax = t51;

    // 0x180ae41c3: sub rax, rdi
    rax = v6298;

    // 0x180ae41c6: sub rax, r13
    rax = v6306;

    // 0x180ae41d3: add rcx, rax
    rcx = t52;

    // 0x180ae41e1: add r8, rdi
    r8 = v6340;

    // 0x180ae41e4: add r8, r13
    r8 = v6348;

    // 0x180ae41f8: mov r10, rsi
    r10 = v6260;

    // 0x180ae41fb: add rax, rcx
    rax = v6366;

    // 0x180ae4207: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3325;

    // 0x180ae420e: mov edx, edi
    rdx = t53;

    // 0x180ae4210: and edx, eax
    rdx = t54;

    // 0x180ae4212: lea ecx, [rdi + 4]
    rcx = t55;

    // 0x180ae4215: and ecx, eax
    rcx = t56;

    // 0x180ae4217: mov rsi, rdi
    rsi = v6401;

    // 0x180ae421a: mov r8, rdi
    r8 = v6401;

    // 0x180ae421d: shr rsi, 0x19
    rsi = t57;

    // 0x180ae4221: mov edi, esi
    rdi = t58;

    // 0x180ae4223: and edi, eax
    rdi = t59;

    // 0x180ae4227: adc esi, 0
    rsi = t60;

    // 0x180ae422a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4697;

    // 0x180ae4236: and eax, esi
    rax = t61;

    // 0x180ae4238: shl rsi, 0x19
    rsi = t62;

    // 0x180ae423c: or rcx, rsi
    rcx = t63;

    // 0x180ae423f: shr r8, 0x32
    r8 = t64;

    // 0x180ae4245: adc r8w, 0
    r8 = t65;

    // 0x180ae4254: and rax, rcx
    rax = t66;

    // 0x180ae4257: movzx ecx, r8w
    rcx = t67;

    // 0x180ae425b: shl rcx, 0x32
    rcx = t68;

    // 0x180ae425f: or rax, rcx
    rax = t69;

    // 0x180ae4270: sub rcx, rax
    rcx = t70;

    // 0x180ae427d: add rdx, rcx
    rdx = t71;

    // 0x180ae4280: mov r9, qword ptr [rbp - 0x110]
    r9 = v3299;

    // 0x180ae4287: sub r9, rax
    r9 = t72;

    // 0x180ae428a: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5154;

    // 0x180ae4291: mov rcx, r12
    rcx = v6580;

    // 0x180ae4294: or rcx, qword ptr [rbp - 0x18]
    rcx = v6582;

    // 0x180ae4298: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4882;

    // 0x180ae429f: or rcx, rbx
    rcx = v6584;

    // 0x180ae42a2: mov rsi, rcx
    rsi = v6593;

    // 0x180ae42a5: or rsi, r10
    rsi = v6600;

    // 0x180ae42ac: mov r14, qword ptr [rbp - 0x38]
    r14 = v5716;

    // 0x180ae42b0: or rsi, r14
    rsi = v6602;

    // 0x180ae42b3: mov r11, qword ptr [rbp - 0x10]
    r11 = v5314;

    // 0x180ae42ba: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3226;

    // 0x180ae42be: imul rdx, rdi
    rdx = v6562;

    // 0x180ae42c2: mov r8, qword ptr [rbp - 0x118]
    r8 = v3312;

    // 0x180ae42c9: sub r8, rax
    r8 = t73;

    // 0x180ae42cc: sub r8, rdx
    r8 = t74;

    // 0x180ae42cf: imul r8, rsi
    r8 = v6654;

    // 0x180ae42d6: imul rsi, r9
    rsi = v6572;

    // 0x180ae42da: add rsi, rax
    rsi = t75;

    // 0x180ae42dd: add rax, rdx
    rax = t76;

    // 0x180ae42e0: add r8, rax
    r8 = t77;

    // 0x180ae42ed: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180ae430d: add rdx, qword ptr [rbp - 0x48]
    rdx = t78;

    // 0x180ae4311: add rdx, rdi
    rdx = t79;

    // 0x180ae4317: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3204;

    // 0x180ae431e: or rdi, qword ptr [rbp - 0x130]
    rdi = v3059;

    // 0x180ae4325: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x180ae432c: mov r9, qword ptr [rbp - 0x20]
    r9 = v6380;

    // 0x180ae433e: mov r8, rdi
    r8 = v6749;

    // 0x180ae4345: mov rsi, r13
    rsi = v6788;

    // 0x180ae4348: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3117;

    // 0x180ae434f: or rsi, rdi
    rsi = v6792;

    // 0x180ae4352: or rsi, r10
    rsi = v6378;

    // 0x180ae4355: or rcx, r14
    rcx = v6593;

    // 0x180ae4358: or rcx, rsi
    rcx = v6808;

    // 0x180ae435e: imul rcx, rdx
    rcx = v6725;

    // 0x180ae436f: add rdx, rcx
    rdx = t80;

    // 0x180ae4383: mov rax, qword ptr [rbp - 0xd0]
    rax = v5243;

    // 0x180ae43a0: or r13, rbx
    r13 = v6591;

    // 0x180ae43a3: or r13, rdi
    r13 = v6792;

    // 0x180ae43a6: mov r14, qword ptr [rbp - 0x128]
    r14 = v3351;

    // 0x180ae43ad: lea rax, [r11 + r14]
    rax = v6901;

    // 0x180ae43b9: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x180ae43c2: lea edi, [r14 + rax]
    rdi = t81;

    // 0x180ae43c6: add edi, 0x9571e315
    rdi = t82;

    // 0x180ae43d6: imul rdx, rdi
    rdx = t83;

    // 0x180ae43da: sub r11, r13
    r11 = v6883;

    // 0x180ae43dd: add rdx, r11
    rdx = v6943;

    // 0x180ae43e0: imul rdx, r12
    rdx = v6955;

    // 0x180ae43e4: add r13, rdx
    r13 = v6963;

    // 0x180ae43f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2885;

    // 0x180ae43f9: mov rsi, r10
    rsi = v6988;

    // 0x180ae43fc: xor rsi, rax
    rsi = v6986;

    // 0x180ae4403: mov rcx, rsi
    rcx = v6999;

    // 0x180ae440a: mov r8, rsi
    r8 = v6999;

    // 0x180ae4414: sub r11, rdx
    r11 = t84;

    // 0x180ae4421: xor r10, rdx
    r10 = v7036;

    // 0x180ae4428: mov rcx, r10
    rcx = v7045;

    // 0x180ae442f: mov r9, r10
    r9 = v7045;

    // 0x180ae444d: mov r8, r14
    r8 = v6901;

    // 0x180ae4450: mov ecx, r8d
    rcx = t85;

    // 0x180ae4453: and ecx, eax
    rcx = t86;

    // 0x180ae445b: lea esi, [rdx + r14]
    rsi = t87;

    // 0x180ae445f: add esi, 0xf8ec7123
    rsi = t88;

    // 0x180ae4465: and esi, eax
    rsi = t89;

    // 0x180ae4471: shr r8d, 0x11
    r8 = t90;

    // 0x180ae447a: adc dx, r8w
    rdx = t91;

    // 0x180ae447e: shl edx, 0x11
    rdx = t92;

    // 0x180ae4481: or edx, esi
    rdx = t93;

    // 0x180ae448d: imul r14, rdx
    r14 = t94;

    // 0x180ae4491: add r14, r11
    r14 = t95;

    // 0x180ae4494: add r11, rdi
    r11 = t96;

    // 0x180ae4497: mov rax, qword ptr [rbp - 0x100]
    rax = v4366;

    // 0x180ae449e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4911;

    // 0x180ae44b9: add rdi, rax
    rdi = v7239;

    // 0x180ae44c9: mov rsi, r12
    rsi = v6580;

    // 0x180ae44cc: imul rax, r12
    rax = v7275;

    // 0x180ae44d0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5383;

    // 0x180ae44dd: mov rdx, rcx
    rdx = v7299;

    // 0x180ae44ed: mov r8, qword ptr [rbp - 0x10]
    r8 = v5314;

    // 0x180ae44f1: imul rcx, r8
    rcx = v7311;

    // 0x180ae450d: sub r15, rdi
    r15 = t97;

    // 0x180ae4510: sub r15, rax
    r15 = t98;

    // 0x180ae4513: sub r15, rcx
    r15 = t99;

    // 0x180ae4516: mov r9, qword ptr [rbp - 0x18]
    r9 = v6146;

    // 0x180ae451e: sub r15, r12
    r15 = v7372;

    // 0x180ae452b: add r13, r15
    r13 = t100;

    // 0x180ae4538: imul rax, qword ptr [rbp - 0x50]
    rax = v7404;

    // 0x180ae454e: sub rax, r15
    rax = v7406;

    // 0x180ae455f: imul rbx, rsi
    rbx = v7434;

    // 0x180ae4563: mov rcx, r8
    rcx = v7319;

    // 0x180ae4566: imul r14, r8
    r14 = v7223;

    // 0x180ae457a: imul r8, rcx
    r8 = v7456;

    // 0x180ae457e: sub r11, r14
    r11 = t101;

    // 0x180ae4581: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5716;

    // 0x180ae459d: sub rax, rdx
    rax = v7482;

    // 0x180ae45a7: sub rax, r10
    rax = v7504;

    // 0x180ae45b7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6378;

    // 0x180ae45c3: or rcx, r9
    rcx = v7380;

    // 0x180ae45c6: mov rax, qword ptr [rbp - 0x48]
    rax = v6903;

    // 0x180ae45ca: sub rax, qword ptr [rbp - 0x28]
    rax = t102;

    // 0x180ae45ce: mov r9, qword ptr [rbp - 8]
    r9 = v6967;

    // 0x180ae45d2: add r9, r14
    r9 = t103;

    // 0x180ae45d5: sub rax, r14
    rax = t104;

    // 0x180ae45d8: add r9, r11
    r9 = v7571;

    // 0x180ae45db: sub rax, r11
    rax = v7579;

    // 0x180ae45e2: add rax, r9
    rax = v7587;

    // 0x180ae45e5: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x180ae45fe: add rdi, r12
    rdi = v7636;

    // 0x180ae460e: add rax, r13
    rax = v7654;

    // 0x180ae4618: mov r12, r9
    r12 = v7615;

    // 0x180ae461b: add r15, qword ptr [rbp - 0x140]
    r15 = v3254;

    // 0x180ae4628: add r15, rdx
    r15 = v7699;

    // 0x180ae462b: add r15, r10
    r15 = v7707;

    // 0x180ae462e: add r15, rsi
    r15 = v7715;

    // 0x180ae4649: pop rbp
    rbp = v2057;

    // 0x180fa2bbc: mov rbp, rsp
    rbp = v7762;

    // 0x180fa2bc6: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180fa2bcb: mov rax, r12
    rax = v7681;

    // 0x180fa2bce: mov r12, qword ptr [r12 + 0x198]
    r12 = v7662;

    // 0x180fa2bd6: mov r13, rax
    r13 = v7786;

    // 0x180fa2bff: mov r8, rcx
    r8 = v7823;

    // 0x180fa2c09: mov rax, rcx
    rax = v7827;

    // 0x180fa2c0c: mov r9, rcx
    r9 = v7827;

    // 0x180fa2c12: mov rdi, rax
    rdi = v7833;

    // 0x180fa2c22: mov ecx, r11d
    rcx = t105;

    // 0x180fa2c25: and ecx, r10d
    rcx = t106;

    // 0x180fa2c28: lea eax, [r11 + 8]
    rax = t107;

    // 0x180fa2c2c: and eax, r10d
    rax = t108;

    // 0x180fa2c2f: mov rdx, r11
    rdx = v7784;

    // 0x180fa2c32: shr rdx, 0x1e
    rdx = t109;

    // 0x180fa2c36: mov esi, edx
    rsi = t110;

    // 0x180fa2c38: and esi, r10d
    rsi = t111;

    // 0x180fa2c3d: adc edx, 0
    rdx = t112;

    // 0x180fa2c40: mov ecx, edx
    rcx = t112;

    // 0x180fa2c42: and ecx, r10d
    rcx = t113;

    // 0x180fa2c45: shl rdx, 0x1e
    rdx = t114;

    // 0x180fa2c49: or rax, rdx
    rax = t115;

    // 0x180fa2c4c: mov rdx, r11
    rdx = v7784;

    // 0x180fa2c4f: shr rdx, 0x3c
    rdx = t116;

    // 0x180fa2c55: adc dl, 0
    rdx = t117;

    // 0x180fa2c58: movzx ecx, dl
    rcx = t118;

    // 0x180fa2c5b: shl rcx, 0x3c
    rcx = t119;

    // 0x180fa2c69: and rax, rdx
    rax = t120;

    // 0x180fa2c6c: sub rax, r9
    rax = t121;

    // 0x180fa2c6f: add rax, rcx
    rax = t122;

    // 0x180fa2c72: imul rax, r8
    rax = v7992;

    // 0x180fa2c76: mov r14, r8
    r14 = v7825;

    // 0x180fa2ca0: lea rsi, [rax + r9]
    rsi = t123;

    // 0x180fa2ca4: mov rcx, rdi
    rcx = v7841;

    // 0x180fa2ca7: sub rcx, rax
    rcx = t124;

    // 0x180fa2caa: lea rax, [rcx + r11]
    rax = t125;

    // 0x180fa2cae: imul rax, rdx
    rax = v8062;

    // 0x180fa2cb2: add rsi, rax
    rsi = t126;

    // 0x180fa2ccc: mov r15, rsi
    r15 = v8104;

    // 0x180fa2cd3: mov rbx, r11
    rbx = v7784;

    // 0x180fa2cd6: shr rbx, 0x21
    rbx = t127;

    // 0x180fa2cda: lea rdx, [r11 + 8]
    rdx = t128;

    // 0x180fa2cde: mov r8, r11
    r8 = v7784;

    // 0x180fa2ceb: and rdx, rsi
    rdx = t129;

    // 0x180fa2cf2: adc ebx, 0
    rbx = t130;

    // 0x180fa2cf5: shl rbx, 0x21
    rbx = t131;

    // 0x180fa2cf9: add rbx, rdx
    rbx = t132;

    // 0x180fa2cfc: add rbx, rcx
    rbx = t133;

    // 0x180fa2cff: sub rbx, rax
    rbx = t134;

    // 0x180fa2d02: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180fa2d1a: mov rdx, rcx
    rdx = v8189;

    // 0x180fa2d1d: mov r9, rcx
    r9 = v8189;

    // 0x180fa2d20: xor rdx, rax
    rdx = t135;

    // 0x180fa2d23: imul rdx, rax
    rdx = t136;

    // 0x180fa2d27: mov rcx, rdx
    rcx = v8215;

    // 0x180fa2d2a: shr rcx, 0x3c
    rcx = t137;

    // 0x180fa2d2e: mov r10, rdx
    r10 = v8215;

    // 0x180fa2d31: shr r10, 0x20
    r10 = t138;

    // 0x180fa2d35: shr r10, cl
    r10 = t139;

    // 0x180fa2d42: mov rdi, r9
    rdi = v8206;

    // 0x180fa2d45: xor rdi, rsi
    rdi = t140;

    // 0x180fa2d48: imul rdi, rsi
    rdi = t141;

    // 0x180fa2d4c: mov rcx, rdi
    rcx = v8255;

    // 0x180fa2d4f: shr rcx, 0x3c
    rcx = t142;

    // 0x180fa2d53: mov r11, rdi
    r11 = v8255;

    // 0x180fa2d56: shr r11, 0x20
    r11 = t143;

    // 0x180fa2d5a: shr r11, cl
    r11 = t144;

    // 0x180fa2d5d: xor r10, rdx
    r10 = t145;

    // 0x180fa2d60: imul r10, rax
    r10 = t146;

    // 0x180fa2d64: xor r11, rdi
    r11 = t147;

    // 0x180fa2d67: imul r11, rsi
    r11 = t148;

    // 0x180fa2d6b: xor r11, r10
    r11 = t149;

    // 0x180fa2d78: xor rdx, r11
    rdx = t150;

    // 0x180fa2d89: mov rsi, r9
    rsi = v8206;

    // 0x180fa2d8c: xor rsi, rax
    rsi = t151;

    // 0x180fa2d8f: imul rsi, rax
    rsi = t152;

    // 0x180fa2d93: mov rcx, rsi
    rcx = v8344;

    // 0x180fa2d96: shr rcx, 0x3c
    rcx = t153;

    // 0x180fa2d9a: mov rdi, rsi
    rdi = v8344;

    // 0x180fa2d9d: shr rdi, 0x20
    rdi = t154;

    // 0x180fa2da1: shr rdi, cl
    rdi = t155;

    // 0x180fa2da4: xor rdi, rsi
    rdi = t156;

    // 0x180fa2da7: imul rdi, rax
    rdi = t157;

    // 0x180fa2db2: xor rdi, r10
    rdi = t158;

    // 0x180fa2dbf: xor rcx, rdi
    rcx = t159;

    // 0x180fa2dc8: or rcx, rdx
    rcx = t160;

    // 0x180fa2dcb: sete al
    rax = t161;

    // 0x180fa2dd8: mov rsi, r9
    rsi = v8206;

    // 0x180fa2ddb: xor rsi, rdx
    rsi = t162;

    // 0x180fa2dde: imul rsi, rdx
    rsi = t163;

    // 0x180fa2de2: mov rcx, rsi
    rcx = v8442;

    // 0x180fa2de5: shr rcx, 0x3c
    rcx = t164;

    // 0x180fa2de9: mov rdi, rsi
    rdi = v8442;

    // 0x180fa2dec: shr rdi, 0x20
    rdi = t165;

    // 0x180fa2df0: shr rdi, cl
    rdi = t166;

    // 0x180fa2df3: xor rdi, rsi
    rdi = t167;

    // 0x180fa2df6: imul rdi, rdx
    rdi = t168;

    // 0x180fa2dfa: xor rdi, r10
    rdi = t169;

    // 0x180fa2e0c: sete dl
    rdx = t170;

    // 0x180fa2e0f: mov rdi, rdx
    rdi = v8506;

    // 0x180fa2e1c: mov rsi, r8
    rsi = v8130;

    // 0x180fa2e1f: xor rsi, rdx
    rsi = t171;

    // 0x180fa2e22: imul rsi, rdx
    rsi = t172;

    // 0x180fa2e26: mov rcx, rsi
    rcx = v8521;

    // 0x180fa2e29: shr rcx, 0x3c
    rcx = t173;

    // 0x180fa2e2d: mov r9, rsi
    r9 = v8521;

    // 0x180fa2e30: shr r9, 0x20
    r9 = t174;

    // 0x180fa2e34: shr r9, cl
    r9 = t175;

    // 0x180fa2e37: and edi, eax
    rdi = t176;

    // 0x180fa2e40: xor r9, rsi
    r9 = t177;

    // 0x180fa2e43: imul r9, rdx
    r9 = t178;

    // 0x180fa2e51: mov rsi, r8
    rsi = v8130;

    // 0x180fa2e54: xor rsi, rdx
    rsi = t179;

    // 0x180fa2e57: imul rsi, rdx
    rsi = t180;

    // 0x180fa2e5b: mov rcx, rsi
    rcx = v8591;

    // 0x180fa2e5e: shr rcx, 0x3c
    rcx = t181;

    // 0x180fa2e62: mov rax, rsi
    rax = v8591;

    // 0x180fa2e65: shr rax, 0x20
    rax = t182;

    // 0x180fa2e69: shr rax, cl
    rax = t183;

    // 0x180fa2e6c: xor rax, rsi
    rax = t184;

    // 0x180fa2e6f: imul rax, rdx
    rax = t185;

    // 0x180fa2e73: xor rax, r9
    rax = t186;

    // 0x180fa2e80: mov rsi, r8
    rsi = v8130;

    // 0x180fa2e87: xor rsi, rdx
    rsi = t187;

    // 0x180fa2e8a: imul rsi, rdx
    rsi = t188;

    // 0x180fa2e8e: mov rcx, rsi
    rcx = v8660;

    // 0x180fa2e91: shr rcx, 0x3c
    rcx = t189;

    // 0x180fa2e95: mov r11, rsi
    r11 = v8660;

    // 0x180fa2e98: shr r11, 0x20
    r11 = t190;

    // 0x180fa2e9c: shr r11, cl
    r11 = t191;

    // 0x180fa2ea9: xor rcx, rax
    rcx = t192;

    // 0x180fa2eac: xor r11, rsi
    r11 = t193;

    // 0x180fa2eaf: imul r11, rdx
    r11 = t194;

    // 0x180fa2eb3: xor r11, r9
    r11 = t195;

    // 0x180fa2ec4: xor rax, r11
    rax = t196;

    // 0x180fa2ec7: or rax, rcx
    rax = t197;

    // 0x180fa2ed4: mov rsi, r8
    rsi = v8130;

    // 0x180fa2ed7: xor rsi, rdx
    rsi = t198;

    // 0x180fa2eda: imul rsi, rdx
    rsi = t199;

    // 0x180fa2ede: mov rcx, rsi
    rcx = v8754;

    // 0x180fa2ee1: shr rcx, 0x3c
    rcx = t200;

    // 0x180fa2ee5: mov r11, rsi
    r11 = v8754;

    // 0x180fa2ee8: shr r11, 0x20
    r11 = t201;

    // 0x180fa2eec: shr r11, cl
    r11 = t202;

    // 0x180fa2eef: xor r11, rsi
    r11 = t203;

    // 0x180fa2ef2: imul r11, rdx
    r11 = t204;

    // 0x180fa2ef6: xor r11, r9
    r11 = t205;

    // 0x180fa2f03: xor rcx, r11
    rcx = t206;

    // 0x180fa2f09: mov r8, r14
    r8 = v8004;

    // 0x180fa2f1f: or rcx, rax
    rcx = t207;

    // 0x180fa2f22: sete dl
    rdx = t208;

    // 0x180fa2f25: mov r10, rdx
    r10 = v8857;

    // 0x180fa2f2f: mov r15, qword ptr [r13 + 0x170]
    r15 = v2411;

    // 0x180fa2f40: mov rsi, r15
    rsi = v8865;

    // 0x180fa2f43: xor rsi, rdx
    rsi = v8867;

    // 0x180fa2f4a: mov rcx, rsi
    rcx = v8878;

    // 0x180fa2f51: mov rax, rsi
    rax = v8878;

    // 0x180fa2f68: mov r11, r15
    r11 = v8865;

    // 0x180fa2f6b: xor r11, rsi
    r11 = v8914;

    // 0x180fa2f72: mov rcx, r11
    rcx = v8925;

    // 0x180fa2f79: mov r13, r11
    r13 = v8925;

    // 0x180fa2f80: shr r13, cl
    r13 = v8940;

    // 0x180fa2f9b: mov rsi, r15
    rsi = v8865;

    // 0x180fa2fa5: xor rsi, rdx
    rsi = v8976;

    // 0x180fa2fac: mov rcx, rsi
    rcx = v8998;

    // 0x180fa2fb3: mov r14, rsi
    r14 = v8998;

    // 0x180fa2fba: shr r14, cl
    r14 = v9013;

    // 0x180fa2fe5: and r10d, r8d
    r10 = t209;

    // 0x180fa2ffe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8037;

    // 0x180fa3005: mov rax, rcx
    rax = v9029;

    // 0x180fa300b: sete r10b
    r10 = t210;

    // 0x180fa3019: xor r15, rax
    r15 = v9139;

    // 0x180fa3020: mov rcx, r15
    rcx = v9148;

    // 0x180fa3027: mov r12, r15
    r12 = v9148;

    // 0x180fa3038: and r10b, dl
    r10 = t210;

    // 0x180fa3052: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7790;

    // 0x180fa3059: mov rcx, qword ptr [rcx + 0xa0]
    rcx = v6693;

    // 0x180fa306a: mov r15, rcx
    r15 = v9222;

    // 0x180fa306d: mov rdi, rcx
    rdi = v9222;

    // 0x180fa3070: xor r15, r12
    r15 = t211;

    // 0x180fa3073: imul r15, r12
    r15 = t212;

    // 0x180fa3077: mov rcx, r15
    rcx = v9237;

    // 0x180fa307a: shr rcx, 0x3c
    rcx = t213;

    // 0x180fa307e: mov rdx, r15
    rdx = v9237;

    // 0x180fa3081: shr rdx, 0x20
    rdx = t214;

    // 0x180fa3085: shr rdx, cl
    rdx = t215;

    // 0x180fa3096: xor rdx, r15
    rdx = t216;

    // 0x180fa3099: imul rdx, r12
    rdx = t217;

    // 0x180fa30a7: mov r12, rdi
    r12 = v9228;

    // 0x180fa30aa: xor r12, r15
    r12 = t218;

    // 0x180fa30ad: imul r12, r15
    r12 = t219;

    // 0x180fa30b1: mov rcx, r12
    rcx = v9308;

    // 0x180fa30b4: shr rcx, 0x3c
    rcx = t220;

    // 0x180fa30b8: mov r11, r12
    r11 = v9308;

    // 0x180fa30bb: shr r11, 0x20
    r11 = t221;

    // 0x180fa30bf: shr r11, cl
    r11 = t222;

    // 0x180fa30c2: xor r11, r12
    r11 = t223;

    // 0x180fa30c5: imul r11, r15
    r11 = t224;

    // 0x180fa30c9: xor rdx, r11
    rdx = t225;

    // 0x180fa30d6: mov rax, rdi
    rax = v9228;

    // 0x180fa30dd: xor rax, r15
    rax = t226;

    // 0x180fa30e0: imul rax, r15
    rax = t227;

    // 0x180fa30e4: mov rcx, rax
    rcx = v9377;

    // 0x180fa30e7: shr rcx, 0x3c
    rcx = t228;

    // 0x180fa30eb: mov r12, rax
    r12 = v9377;

    // 0x180fa30ee: shr r12, 0x20
    r12 = t229;

    // 0x180fa30f2: shr r12, cl
    r12 = t230;

    // 0x180fa30ff: xor rcx, rdx
    rcx = t231;

    // 0x180fa3102: xor r12, rax
    r12 = t232;

    // 0x180fa3105: imul r12, r15
    r12 = t233;

    // 0x180fa3109: xor r12, r11
    r12 = t234;

    // 0x180fa3116: xor r15, r12
    r15 = t235;

    // 0x180fa3119: or r15, rcx
    r15 = t236;

    // 0x180fa3126: mov rdx, rdi
    rdx = v9228;

    // 0x180fa3129: xor rdx, rax
    rdx = t237;

    // 0x180fa312c: imul rdx, rax
    rdx = t238;

    // 0x180fa3130: mov rcx, rdx
    rcx = v9460;

    // 0x180fa3133: shr rcx, 0x3c
    rcx = t239;

    // 0x180fa3137: mov r12, rdx
    r12 = v9460;

    // 0x180fa313a: shr r12, 0x20
    r12 = t240;

    // 0x180fa313e: shr r12, cl
    r12 = t241;

    // 0x180fa3141: xor r12, rdx
    r12 = t242;

    // 0x180fa3144: imul r12, rax
    r12 = t243;

    // 0x180fa3148: xor r12, r11
    r12 = t244;

    // 0x180fa3155: xor rax, r12
    rax = t245;

    // 0x180fa3158: mov rdx, qword ptr [rbp - 8]
    rdx = v8104;

    // 0x180fa3161: or rax, r15
    rax = t246;

    // 0x180fa3169: sete al
    rax = t247;

    // 0x180fa3179: or r8, rdi
    r8 = v9545;

    // 0x180fa3186: or r8, rcx
    r8 = v9558;

    // 0x180fa318d: mov rdx, rcx
    rdx = v9576;

    // 0x180fa3197: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8825;

    // 0x180fa319e: mov rdi, r12
    rdi = v9609;

    // 0x180fa31a1: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8551;

    // 0x180fa31a8: or rdi, r14
    rdi = t248;

    // 0x180fa31ab: mov rcx, rax
    rcx = v9538;

    // 0x180fa31b5: or rdi, rax
    rdi = v9615;

    // 0x180fa31b8: or rdi, qword ptr [rbp - 0xb8]
    rdi = t249;

    // 0x180fa31bf: or rdi, r8
    rdi = t250;

    // 0x180fa31d3: imul rax, rdi
    rax = t251;

    // 0x180fa31e1: add rdi, rax
    rdi = t252;

    // 0x180fa31e7: mov al, byte ptr [rbp - 0x18]
    rax = t253;

    // 0x180fa31ee: or al, r9b
    rax = t253;

    // 0x180fa31f1: mov r8, rcx
    r8 = v9622;

    // 0x180fa31f4: or r8, rdx
    r8 = v9596;

    // 0x180fa31fe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7790;

    // 0x180fa3205: imul rdi, qword ptr [r10 + 0xf8]
    rdi = t254;

    // 0x180fa322c: or rcx, r8
    rcx = v9703;

    // 0x180fa3247: add rsi, rdx
    rsi = v9785;

    // 0x180fa324a: imul rsi, qword ptr [r10 + 0x178]
    rsi = t255;

    // 0x180fa3263: imul rdx, r14
    rdx = t256;

    // 0x180fa3267: mov r9, r14
    r9 = v9613;

    // 0x180fa326a: add rdx, qword ptr [r10 + 0x50]
    rdx = t257;

    // 0x180fa3275: mov rdx, qword ptr [r10]
    rdx = v6751;

    // 0x180fa327c: mov rax, qword ptr [r10 + 0x38]
    rax = v2050;

    // 0x180fa3287: mov rax, qword ptr [r10 + 0x78]
    rax = v6677;

    // 0x180fa328f: mov rax, qword ptr [r10 + 0x80]
    rax = v2049;

    // 0x180fa329a: mov rax, qword ptr [r10 + 0xc0]
    rax = v2398;

    // 0x180fa32a5: mov rax, qword ptr [r10 + 0xf0]
    rax = v6843;

    // 0x180fa32b0: mov rax, qword ptr [r10 + 0x120]
    rax = v2058;

    // 0x180fa32bb: mov rcx, qword ptr [r10 + 0x138]
    rcx = v2053;

    // 0x180fa32c9: mov rax, qword ptr [rbp - 0x78]
    rax = v8068;

    // 0x180fa32e3: mov rsi, rcx
    rsi = v9943;

    // 0x180fa32fb: or rsi, rdi
    rsi = v9960;

    // 0x180fa3300: mov rdi, rcx
    rdi = v9943;

    // 0x180fa332d: add rsi, rdx
    rsi = v10069;

    // 0x180fa3330: imul rsi, qword ptr [rbp - 0x110]
    rsi = v10077;

    // 0x180fa3343: mov rdx, rcx
    rdx = v9943;

    // 0x180fa3356: mov r14, rdx
    r14 = v10132;

    // 0x180fa335d: or r14, r8
    r14 = v10099;

    // 0x180fa3360: mov r8, rcx
    r8 = v9943;

    // 0x180fa338b: add r14, rdx
    r14 = v10200;

    // 0x180fa338e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7833;

    // 0x180fa33a0: add rdx, rcx
    rdx = v10217;

    // 0x180fa33a3: add rax, r14
    rax = v10089;

    // 0x180fa33a6: sub rdx, r14
    rdx = v10237;

    // 0x180fa33ae: mov r8, rdx
    r8 = v10261;

    // 0x180fa33bb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8206;

    // 0x180fa33bf: xor rsi, rdx
    rsi = t258;

    // 0x180fa33c2: imul rsi, rdx
    rsi = t259;

    // 0x180fa33c6: mov rcx, rsi
    rcx = v10278;

    // 0x180fa33c9: shr rcx, 0x3c
    rcx = t260;

    // 0x180fa33cd: mov rdi, rsi
    rdi = v10278;

    // 0x180fa33d0: shr rdi, 0x20
    rdi = t261;

    // 0x180fa33d4: shr rdi, cl
    rdi = t262;

    // 0x180fa33df: xor rdi, rsi
    rdi = t263;

    // 0x180fa33e2: imul rdi, rdx
    rdi = t264;

    // 0x180fa33e6: xor rdi, qword ptr [rbp - 0x98]
    rdi = t265;

    // 0x180fa33fb: mov rax, qword ptr [rbp - 0x70]
    rax = v8130;

    // 0x180fa33ff: xor rax, rdx
    rax = t266;

    // 0x180fa3402: imul rax, rdx
    rax = t267;

    // 0x180fa3406: mov rcx, rax
    rcx = v10360;

    // 0x180fa3409: shr rcx, 0x3c
    rcx = t268;

    // 0x180fa340d: mov rsi, rax
    rsi = v10360;

    // 0x180fa3410: shr rsi, 0x20
    rsi = t269;

    // 0x180fa3414: shr rsi, cl
    rsi = t270;

    // 0x180fa3417: xor rsi, rax
    rsi = t271;

    // 0x180fa341a: imul rsi, rdx
    rsi = t272;

    // 0x180fa341e: xor rsi, qword ptr [rbp - 0x68]
    rsi = t273;

    // 0x180fa3433: add rcx, rdi
    rcx = t274;

    // 0x180fa3436: imul rcx, r9
    rcx = t275;

    // 0x180fa3444: sub rdx, rcx
    rdx = t276;

    // 0x180fa3447: imul rdx, r12
    rdx = v10434;

    // 0x180fa344b: add rdx, rcx
    rdx = t277;

    // 0x180fa344e: mov rcx, rsi
    rcx = v10400;

    // 0x180fa3451: sub rcx, rdx
    rcx = t278;

    // 0x180fa345e: add rsi, rcx
    rsi = t279;

    // 0x180fa3461: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9075;

    // 0x180fa3468: imul rsi, r14
    rsi = t280;

    // 0x180fa346c: add rsi, rdx
    rsi = t281;

    // 0x180fa3479: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8865;

    // 0x180fa3480: xor rdi, rdx
    rdi = v10488;

    // 0x180fa3487: mov rcx, rdi
    rcx = v10499;

    // 0x180fa348e: mov r8, rdi
    r8 = v10499;

    // 0x180fa34ac: sub rdi, rsi
    rdi = t282;

    // 0x180fa34af: imul rdi, qword ptr [rbp - 0xe0]
    rdi = v10548;

    // 0x180fa34b7: sub r8, rsi
    r8 = t283;

    // 0x180fa34ba: sub r8, rdi
    r8 = t284;

    // 0x180fa34c7: mov r10, qword ptr [rbp - 0x30]
    r10 = v9228;

    // 0x180fa34cb: mov rbx, r10
    rbx = v10578;

    // 0x180fa34ce: xor rbx, rdx
    rbx = t285;

    // 0x180fa34d1: imul rbx, rdx
    rbx = t286;

    // 0x180fa34d5: mov rcx, rbx
    rcx = v10589;

    // 0x180fa34d8: shr rcx, 0x3c
    rcx = t287;

    // 0x180fa34dc: mov r9, rbx
    r9 = v10589;

    // 0x180fa34df: shr r9, 0x20
    r9 = t288;

    // 0x180fa34e3: shr r9, cl
    r9 = t289;

    // 0x180fa34f0: add rcx, r8
    rcx = t290;

    // 0x180fa34f3: xor r9, rbx
    r9 = t291;

    // 0x180fa34f6: imul r9, rdx
    r9 = t292;

    // 0x180fa34fa: xor r9, r11
    r9 = t293;

    // 0x180fa34fd: mov rax, qword ptr [rbp - 0xc8]
    rax = v9268;

    // 0x180fa3508: lea rdx, [rdi + rcx]
    rdx = v10556;

    // 0x180fa350c: add rdx, rsi
    rdx = t294;

    // 0x180fa350f: sub r9, rsi
    r9 = t295;

    // 0x180fa3512: sub r9, rdi
    r9 = t296;

    // 0x180fa3515: sub r9, rcx
    r9 = v10670;

    // 0x180fa3522: sub rcx, rdx
    rcx = t297;

    // 0x180fa352d: sub r9, rcx
    r9 = v10678;

    // 0x180fa353a: add rsi, r9
    rsi = t298;

    // 0x180fa353d: add rdx, qword ptr [rbp - 0x50]
    rdx = t299;

    // 0x180fa3541: add rdx, rcx
    rdx = v10718;

    // 0x180fa354e: add rcx, rdx
    rcx = t300;

    // 0x180fa3551: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9538;

    // 0x180fa355c: add rcx, rsi
    rcx = v10736;

    // 0x180fa3574: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9850;

    // 0x180fa357b: sub rcx, rdx
    rcx = t301;

    // 0x180fa3588: add rsi, rcx
    rsi = t302;

    // 0x180fa358b: mov cl, byte ptr [rbp - 0xa0]
    rcx = t303;

    // 0x180fa3591: mov r8b, byte ptr [rbp - 0x18]
    r8 = t304;

    // 0x180fa3595: or r8b, cl
    r8 = t304;

    // 0x180fa3598: mov bl, byte ptr [rbp - 0x90]
    rbx = t305;

    // 0x180fa359e: or bl, cl
    rbx = t305;

    // 0x180fa35a7: and cl, bl
    rcx = t306;

    // 0x180fa35a9: movzx ecx, cl
    rcx = t307;

    // 0x180fa35af: or rcx, rdi
    rcx = v10831;

    // 0x180fa35b2: or rcx, qword ptr [rbp - 0x20]
    rcx = t308;

    // 0x180fa35c7: imul rsi, rcx
    rsi = t309;

    // 0x180fa35cb: add rdi, rsi
    rdi = t310;

    // 0x180fa35d5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9863;

    // 0x180fa35d9: sub rdx, r10
    rdx = t311;

    // 0x180fa35f9: mov rdx, rax
    rdx = v10935;

    // 0x180fa3628: mov rdx, rax
    rdx = v10989;

    // 0x180fa362b: sub rdx, r10
    rdx = t312;

    // 0x180fa362e: sub rdx, r15
    rdx = v11009;

    // 0x180fa3639: add rdx, r15
    rdx = v10915;

    // 0x180fa363c: add rdx, r10
    rdx = v10578;

    // 0x180fa3646: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8206;

    // 0x180fa364a: mov rax, qword ptr [rbp - 0x60]
    rax = v9876;

    // 0x180fa364e: sub rax, rdx
    rax = t313;

    // 0x180fa3651: or r8, r14
    r8 = v10474;

    // 0x180fa3658: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9558;

    // 0x180fa365f: or rcx, r8
    rcx = t314;

    // 0x180fa3662: imul rcx, rax
    rcx = t315;

    // 0x180fa3666: add rcx, rdx
    rcx = t316;

    // 0x180fa366e: mov r14, qword ptr [rbp - 8]
    r14 = v10307;

    // 0x180fa3672: mov r9, r14
    r9 = v11109;

    // 0x180fa3686: mov rdi, r8
    rdi = v11134;

    // 0x180fa3694: add rdi, r13
    rdi = v11147;

    // 0x180fa369e: mov rsi, rbx
    rsi = v11159;

    // 0x180fa36a5: add rsi, rdi
    rsi = v11151;

    // 0x180fa36c2: add rax, rsi
    rax = v11196;

    // 0x180fa36cf: lea r12, [rsi + rdx]
    r12 = v11206;

    // 0x180fa36d3: mov r11, r12
    r11 = v11208;

    // 0x180fa36e0: mov r15, rax
    r15 = v11198;

    // 0x180fa371b: mov r14, qword ptr [rbp - 8]
    r14 = v10307;

    // 0x180fa371f: mov r9, r14
    r9 = v11308;

    // 0x180fa3733: mov rdx, r10
    rdx = v11189;

    // 0x180fa374b: mov r9, rdx
    r9 = v11341;

    // 0x180fa3755: mov rdx, r11
    rdx = v11239;

    // 0x180fa3791: sub rax, rcx
    rax = t317;

    // 0x180fa3794: add rax, rdi
    rax = t318;

    // 0x180fa3797: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9703;

    // 0x180fa37a2: add rax, rcx
    rax = v11099;

    // 0x180fa37b3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9889;

    // 0x180fa37bf: add rax, rcx
    rax = v11557;

    // 0x180fa37d0: imul rax, qword ptr [rbp - 0x88]
    rax = t319;

    // 0x180fa37e2: add rcx, rax
    rcx = t320;

    // 0x180fa37e5: mov r8, rcx
    r8 = v11594;

    // 0x180fa37e8: mov rax, qword ptr [rbp - 0xd0]
    rax = v9928;

    // 0x180fa37ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9228;

    // 0x180fa37f3: sub rax, rcx
    rax = t321;

    // 0x180fa37f6: imul rax, qword ptr [rbp - 0x20]
    rax = t322;

    // 0x180fa37fb: add rax, rcx
    rax = t323;

    // 0x180fa3802: mov rcx, r14
    rcx = v11308;

    // 0x180fa3807: mov r11, qword ptr [rbp - 0x80]
    r11 = v9902;

    // 0x180fa3810: lea r15d, [r14 + r11]
    r15 = t324;

    // 0x180fa3814: mov edx, r15d
    rdx = t324;

    // 0x180fa3817: sub r15d, eax
    r15 = t324;

    // 0x180fa381a: mov rax, r14
    rax = v11308;

    // 0x180fa3821: mov rsi, r11
    rsi = v11643;

    // 0x180fa3824: shr rsi, 0x1d
    rsi = t325;

    // 0x180fa382a: mov rax, qword ptr [rbp - 0x10]
    rax = v10989;

    // 0x180fa382e: sub rax, r11
    rax = t326;

    // 0x180fa3835: add rax, r11
    rax = v11643;

    // 0x180fa383c: mov rax, qword ptr [rbp - 0x28]
    rax = v9915;

    // 0x180fa3840: imul r8, rax
    r8 = t327;

    // 0x180fa3850: and rax, rcx
    rax = t328;

    // 0x180fa3853: mov ebx, r11d
    rbx = t329;

    // 0x180fa385b: and ebx, ecx
    rbx = t330;

    // 0x180fa385d: and edx, ecx
    rdx = t331;

    // 0x180fa385f: and r15d, ecx
    r15 = t332;

    // 0x180fa3862: mov r9, r11
    r9 = v11643;

    // 0x180fa3865: shr r9, 0x1e
    r9 = t333;

    // 0x180fa3869: mov r8, r14
    r8 = v11308;

    // 0x180fa386c: mov r12, r14
    r12 = v11308;

    // 0x180fa3873: lea r14d, [r8 + r9]
    r14 = t334;

    // 0x180fa3877: and r9d, ecx
    r9 = t335;

    // 0x180fa388a: add r14d, edi
    r14 = t334;

    // 0x180fa388d: mov r10d, r14d
    r10 = t334;

    // 0x180fa3890: sub r14d, esi
    r14 = t334;

    // 0x180fa3893: sub r14d, ebx
    r14 = t334;

    // 0x180fa3896: mov ecx, r14d
    rcx = t334;

    // 0x180fa3899: shl r14, 0x1e
    r14 = t336;

    // 0x180fa389d: or r15, r14
    r15 = t337;

    // 0x180fa38a0: mov rdx, r12
    rdx = v11797;

    // 0x180fa38a7: mov r14, r11
    r14 = v11643;

    // 0x180fa38aa: shr r11, 0x3b
    r11 = t338;

    // 0x180fa38b6: and r10d, edx
    r10 = t339;

    // 0x180fa38b9: and ecx, edx
    rcx = t340;

    // 0x180fa38bb: shr r14, 0x3c
    r14 = t341;

    // 0x180fa38bf: mov rdx, r12
    rdx = v11797;

    // 0x180fa38c9: seta r9b
    r9 = t342;

    // 0x180fa38de: or dil, r9b
    rdi = t343;

    // 0x180fa38ff: add dl, r14b
    rdx = t344;

    // 0x180fa3902: add dl, dil
    rdx = t345;

    // 0x180fa3905: sub dl, bl
    rdx = t345;

    // 0x180fa3907: movzx esi, dl
    rsi = t346;

    // 0x180fa390a: shl rsi, 0x3c
    rsi = t347;

    // 0x180fa3918: and r15, rcx
    r15 = t348;

    // 0x180fa391b: or r15, rsi
    r15 = t349;

    // 0x180fa391e: mov r13, r15
    r13 = v12094;

    // 0x180fa3926: and r13, rcx
    r13 = t350;

    // 0x180fa3929: mov r10, qword ptr [rbp - 0x28]
    r10 = v9915;

    // 0x180fa392d: shr r10, 0x1f
    r10 = t351;

    // 0x180fa3931: and r10, rcx
    r10 = t352;

    // 0x180fa3934: shr r15, 0x1f
    r15 = t353;

    // 0x180fa3938: and r15, rcx
    r15 = t354;

    // 0x180fa393b: mov rsi, r13
    rsi = v12105;

    // 0x180fa393e: mov rcx, rax
    rcx = v11750;

    // 0x180fa3945: imul rsi, rax
    rsi = t355;

    // 0x180fa394d: mov r12, r13
    r12 = v12105;

    // 0x180fa3950: imul r12, r10
    r12 = t356;

    // 0x180fa3954: mov rax, r12
    rax = v12174;

    // 0x180fa3957: shl rax, 0x1f
    rax = t357;

    // 0x180fa395b: mov r11, r15
    r11 = v12135;

    // 0x180fa395e: imul r11, rcx
    r11 = t358;

    // 0x180fa3962: mov rbx, r11
    rbx = v12189;

    // 0x180fa3965: shl rbx, 0x1f
    rbx = t359;

    // 0x180fa3969: add rbx, rsi
    rbx = t360;

    // 0x180fa396c: mov rcx, rbx
    rcx = v12202;

    // 0x180fa396f: add rbx, rax
    rbx = t361;

    // 0x180fa3972: and dl, 0xc
    rdx = t362;

    // 0x180fa397f: and rcx, rax
    rcx = t363;

    // 0x180fa3986: mov rcx, rbx
    rcx = v12212;

    // 0x180fa3989: and rcx, rax
    rcx = t364;

    // 0x180fa3990: mov ecx, ebx
    rcx = t365;

    // 0x180fa3998: and ecx, r9d
    rcx = t366;

    // 0x180fa399b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9928;

    // 0x180fa39a2: lea r14d, [r8 + rbx]
    r14 = t367;

    // 0x180fa39a6: and r14d, r9d
    r14 = t368;

    // 0x180fa39a9: mov rax, r8
    rax = v12280;

    // 0x180fa39ac: shr rax, 0x1e
    rax = t369;

    // 0x180fa39b0: shr rbx, 0x1e
    rbx = t370;

    // 0x180fa39b4: mov edi, ebx
    rdi = t371;

    // 0x180fa39b6: and edi, r9d
    rdi = t372;

    // 0x180fa39c4: seta r9b
    r9 = t373;

    // 0x180fa39c8: add eax, r9d
    rax = t374;

    // 0x180fa39cb: add ebx, eax
    rbx = t375;

    // 0x180fa39cd: and esi, ebx
    rsi = t376;

    // 0x180fa39cf: shl rbx, 0x1e
    rbx = t377;

    // 0x180fa39d3: or r14, rbx
    r14 = t378;

    // 0x180fa39d6: shr r8, 0x3c
    r8 = t379;

    // 0x180fa39dc: seta sil
    rsi = t380;

    // 0x180fa39e5: sete bl
    rbx = t381;

    // 0x180fa39e8: shr dl, 2
    rdx = t382;

    // 0x180fa39eb: movzx eax, dl
    rax = t383;

    // 0x180fa39ee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11750;

    // 0x180fa39f2: imul ecx, eax
    rcx = t384;

    // 0x180fa39f5: imul r10d, r15d
    r10 = t385;

    // 0x180fa39f9: mov rax, qword ptr [rbp - 0x28]
    rax = v9915;

    // 0x180fa39fd: shr rax, 0x3e
    rax = t386;

    // 0x180fa3a01: imul eax, r13d
    rax = t387;

    // 0x180fa3a05: add eax, ecx
    rax = t388;

    // 0x180fa3a07: add eax, r10d
    rax = t389;

    // 0x180fa3a0a: shr r12, 0x1f
    r12 = t390;

    // 0x180fa3a0e: add r12d, eax
    r12 = t391;

    // 0x180fa3a11: shr r11, 0x1f
    r11 = t392;

    // 0x180fa3a15: add r11d, r12d
    r11 = t393;

    // 0x180fa3a18: and r9b, bl
    r9 = t394;

    // 0x180fa3a1b: or r9b, sil
    r9 = t395;

    // 0x180fa3a1e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12249;

    // 0x180fa3a22: mov rax, rdi
    rax = v12506;

    // 0x180fa3a25: shr rax, 0x3c
    rax = t396;

    // 0x180fa3a2b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12229;

    // 0x180fa3a33: seta cl
    rcx = t397;

    // 0x180fa3a36: add ecx, r11d
    rcx = t398;

    // 0x180fa3a3e: seta dl
    rdx = t399;

    // 0x180fa3a41: add edx, ecx
    rdx = t400;

    // 0x180fa3a43: add al, r8b
    rax = t401;

    // 0x180fa3a46: shl dl, 2
    rdx = t402;

    // 0x180fa3a49: add al, dl
    rax = t403;

    // 0x180fa3a4b: add al, r9b
    rax = t404;

    // 0x180fa3a58: and r14, rcx
    r14 = t405;

    // 0x180fa3a5b: movzx eax, al
    rax = t406;

    // 0x180fa3a5e: shl rax, 0x3c
    rax = t407;

    // 0x180fa3a62: or r14, rax
    r14 = t408;

    // 0x180fa3a6f: mov rax, qword ptr [rbp - 8]
    rax = v10307;

    // 0x180fa3a84: mov rsi, rax
    rsi = v12640;

    // 0x180fa3a8a: mov rdi, rax
    rdi = v12651;

    // 0x180fa3a91: add rsi, rdx
    rsi = v12652;

    // 0x180fa3a94: mov r12, qword ptr [rbp - 0xf8]
    r12 = v8865;

    // 0x180fa3a9b: sub r12, r14
    r12 = t409;

    // 0x180fa3a9e: mov rax, qword ptr [rbp - 0x18]
    rax = v11068;

    // 0x180fa3aa2: imul rax, r12
    rax = t410;

    // 0x180fa3aaa: add r14, rax
    r14 = t411;

    // 0x180fa3aad: mov r11, r14
    r11 = v12697;

    // 0x180fa3aba: mov rax, rcx
    rax = v12633;

    // 0x180fa3ac0: add rax, rdi
    rax = v12656;

    // 0x180fa3afc: mov r15, rax
    r15 = v12716;

    // 0x180fa3ba6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11268;

    // 0x180fa3baa: mov r8, qword ptr [rbp - 0x70]
    r8 = v11390;

    // 0x180fa3bb6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7790;

    // 0x180fa3bbd: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10750;

    // 0x180fa3bc7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10879;

    // 0x180fa3bd2: mov r8, qword ptr [rbp - 0x90]
    r8 = v11037;

    // 0x180fa3bdd: mov r8, qword ptr [rbp - 0x68]
    r8 = v11536;

    // 0x180fa3be8: mov r8, qword ptr [rbp - 0x40]
    r8 = v11567;

    // 0x180fa3bf3: mov r8, qword ptr [rbp - 0x10]
    r8 = v11712;

    // 0x180fa3bfe: mov r8, qword ptr [rbp - 0x120]
    r8 = v9723;

    // 0x180fa3c0c: mov r8, qword ptr [rbp - 0x88]
    r8 = v11733;

    // 0x180fa3c1a: mov r8, qword ptr [rbp - 0x30]
    r8 = v11620;

    // 0x180fa3c46: sub rcx, r11
    rcx = t412;

    // 0x180fa3c49: add rcx, rax
    rcx = t413;

    // 0x180fa3c4c: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v13253;

    // 0x180fa3c54: mov rax, qword ptr [rbp - 0x18]
    rax = v12682;

    // 0x180fa3c58: add rax, rcx
    rax = t414;

    // 0x180fa3c5b: sub r12, rax
    r12 = t415;

    // 0x180fa3c6a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11239;

    // 0x180fa3c6e: sub rdx, r11
    rdx = t416;

    // 0x180fa3c71: add rdx, rdi
    rdx = t417;

    // 0x180fa3c74: lea rax, [r11 + rcx]
    rax = t418;

    // 0x180fa3c78: sub rdx, rcx
    rdx = t419;

    // 0x180fa3c7b: add rax, r12
    rax = v13312;

    // 0x180fa3c7e: sub rdx, r12
    rdx = v13314;

    // 0x180fa3c89: add rdx, rax
    rdx = v13322;

    // 0x180fa3c93: mov rax, qword ptr [rbp - 0x128]
    rax = v9795;

    // 0x180fa3cab: add rax, qword ptr [rbp - 0x38]
    rax = t420;

    // 0x180fa3caf: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8551;

    // 0x180fa3cb6: imul rax, rsi
    rax = t421;

    // 0x180fa3cba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10400;

    // 0x180fa3cc1: sub rdx, rax
    rdx = t422;

    // 0x180fa3cce: add rcx, rdx
    rcx = t423;

    // 0x180fa3cd1: add rax, qword ptr [rbp - 0x50]
    rax = t424;

    // 0x180fa3cdf: add rdx, rax
    rdx = t425;

    // 0x180fa3ce2: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9075;

    // 0x180fa3ce9: imul rcx, rdi
    rcx = t426;

    // 0x180fa3ced: add rdx, rcx
    rdx = t427;

    // 0x180fa3d01: imul rcx, rsi
    rcx = t428;

    // 0x180fa3d0f: add rax, rcx
    rax = t429;

    // 0x180fa3d12: imul rax, qword ptr [rbp - 0xf0]
    rax = v13461;

    // 0x180fa3d1a: sub rcx, rax
    rcx = t430;

    // 0x180fa3d27: add rdx, rcx
    rdx = t431;

    // 0x180fa3d2a: imul rdx, rdi
    rdx = t432;

    // 0x180fa3d2e: sub rcx, rdx
    rcx = t433;

    // 0x180fa3d3b: add rsi, rcx
    rsi = t434;

    // 0x180fa3d3e: imul rsi, qword ptr [rbp - 0x108]
    rsi = v13505;

    // 0x180fa3d46: sub rcx, rsi
    rcx = t435;

    // 0x180fa3d53: add rdi, rcx
    rdi = t436;

    // 0x180fa3d5e: sub rcx, rdi
    rcx = v13517;

    // 0x180fa3d6b: add r8, rcx
    r8 = t437;

    // 0x180fa3d76: add rax, qword ptr [rbp - 0x130]
    rax = t438;

    // 0x180fa3d7d: add rax, rdx
    rax = t439;

    // 0x180fa3d80: add rax, rsi
    rax = t440;

    // 0x180fa3d83: add rax, rdi
    rax = v13577;

    // 0x180fa3d86: add rax, r8
    rax = v13585;

    // 0x180fa3d93: add rcx, rax
    rcx = t441;

    // 0x180fa3d96: add rcx, rbx
    rcx = t442;

    // 0x180fa3d99: mov r12, r10
    r12 = v13083;

    // 0x180fa3da3: pop rbp
    rbp = v7757;

    // 0x1803c8898: mov rsp, r12
    rsp = v13619;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13098;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13111;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13124;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6693;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13150;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13163;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13176;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13189;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13342;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13361;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c88a8: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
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
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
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
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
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
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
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
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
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

    // 0x1804098b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a229e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a22af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ae35c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ae35db: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180ae35f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb018abcf52aec3a2;

    // 0x180ae3602: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2826;

    // 0x180ae36ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2885;

    // 0x180ae36da: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3059;

    // 0x180ae3702: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x180ae374b: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3204;

    // 0x180ae3779: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3226;

    // 0x180ae3782: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x1e;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0x4e;
    *(uint8_t*)0x7fff001fecf4 = 0x61;
    *(uint8_t*)0x7fff001fecf3 = 0x1c;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0x64;
    *(uint64_t*)0x7fff001fecf0 = v3254;

    // 0x180ae378d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3273;

    // 0x180ae3799: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t527;
    *(uint8_t*)0x7fff001fed3e = t528;
    *(uint8_t*)0x7fff001fed3d = t529;
    *(uint8_t*)0x7fff001fed3c = t530;
    *(uint8_t*)0x7fff001fed3b = t531;
    *(uint8_t*)0x7fff001fed3a = t532;
    *(uint8_t*)0x7fff001fed39 = t533;
    *(uint64_t*)0x7fff001fed38 = v3286;

    // 0x180ae37a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t534;
    *(uint8_t*)0x7fff001fed26 = t535;
    *(uint8_t*)0x7fff001fed25 = t536;
    *(uint8_t*)0x7fff001fed24 = t537;
    *(uint8_t*)0x7fff001fed23 = t538;
    *(uint8_t*)0x7fff001fed22 = t539;
    *(uint8_t*)0x7fff001fed21 = t540;
    *(uint64_t*)0x7fff001fed20 = v3299;

    // 0x180ae37b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t541;
    *(uint8_t*)0x7fff001fed1e = t542;
    *(uint8_t*)0x7fff001fed1d = t543;
    *(uint8_t*)0x7fff001fed1c = t544;
    *(uint8_t*)0x7fff001fed1b = t545;
    *(uint8_t*)0x7fff001fed1a = t546;
    *(uint8_t*)0x7fff001fed19 = t547;
    *(uint64_t*)0x7fff001fed18 = v3312;

    // 0x180ae37c3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v3325;

    // 0x180ae37d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t555;
    *(uint8_t*)0x7fff001fedee = t556;
    *(uint8_t*)0x7fff001feded = t557;
    *(uint8_t*)0x7fff001fedec = t558;
    *(uint8_t*)0x7fff001fedeb = t559;
    *(uint8_t*)0x7fff001fedea = t560;
    *(uint8_t*)0x7fff001fede9 = t561;
    *(uint64_t*)0x7fff001fede8 = v3338;

    // 0x180ae37de: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t562;
    *(uint8_t*)0x7fff001fed0e = t563;
    *(uint8_t*)0x7fff001fed0d = t564;
    *(uint8_t*)0x7fff001fed0c = t565;
    *(uint8_t*)0x7fff001fed0b = t566;
    *(uint8_t*)0x7fff001fed0a = t567;
    *(uint8_t*)0x7fff001fed09 = t568;
    *(uint64_t*)0x7fff001fed08 = v3351;

    // 0x180ae37e9: mov qword ptr [rdx + r13], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae384e: mov qword ptr [rdx + r13], rdi
    *(uint64_t*)0x7fff001fedc0 = v3465;

    // 0x180ae3862: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180ae38b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5633a670a6e416da;

    // 0x180ae38c1: mov qword ptr [r12 + r13], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae38d8: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3584;

    // 0x180ae3955: mov dword ptr [rbp - 0x54], r15d
    *(uint32_t*)0x7fff001feddc = 0x2eda7ef8;

    // 0x180ae3965: mov qword ptr [r8 + r12], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae39a0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3859;

    // 0x180ae39a8: mov qword ptr [r8 + r12], rsi
    *(uint64_t*)0x7fff001fedc0 = v3859;

    // 0x180ae39cd: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3808;

    // 0x180ae39d1: mov qword ptr [r8 + r12], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae3a5b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4099;

    // 0x180ae3a7c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4137;

    // 0x180ae3a8d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x180ae3af8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4267;

    // 0x180ae3b4f: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4366;

    // 0x180ae3c0a: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4577;

    // 0x180ae3c30: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4620;

    // 0x180ae3c38: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v4635;

    // 0x180ae3c43: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v4650;

    // 0x180ae3c4e: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v4665;

    // 0x180ae3c5d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4682;

    // 0x180ae3c65: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v4697;

    // 0x180ae3cc2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdb6ad29a6873d340;

    // 0x180ae3cfb: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x180ae3d02: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4882;

    // 0x180ae3d13: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4911;

    // 0x180ae3de9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5154;

    // 0x180ae3e43: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5243;

    // 0x180ae3e56: mov qword ptr [rbx + rcx], r9
    *(uint64_t*)0x7fff001fedc0 = v5258;

    // 0x180ae3e71: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae3e82: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5314;

    // 0x180ae3eb5: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5383;

    // 0x180ae3fc9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6a77791db1346ea3;

    // 0x180ae3fdc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5716;

    // 0x180ae4015: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v5411;

    // 0x180ae412a: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6117;

    // 0x180ae4137: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6146;

    // 0x180ae41fe: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6380;

    // 0x180ae420e: mov edx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x180ae4210: and edx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x180ae4212: lea ecx, [rdi + 4]
    *(bytes<0>*)<sym> = t571;

    // 0x180ae4215: and ecx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x180ae4221: mov edi, esi
    *(bytes<0>*)<sym> = t573;

    // 0x180ae4223: and edi, eax
    *(bytes<0>*)<sym> = t574;

    // 0x180ae4225: cmp ecx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x180ae4227: adc esi, 0
    *(bytes<0>*)<sym> = t576;

    // 0x180ae4231: mov word ptr [rdx + r9], r14w
    *(uint16_t*)0x7fff001fedc0 = 0x7ef8;

    // 0x180ae4236: and eax, esi
    *(bytes<0>*)<sym> = t577;

    // 0x180ae4243: cmp eax, edi
    *(bytes<0>*)<sym> = t578;

    // 0x180ae4257: movzx ecx, r8w
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x180ae42a8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6378;

    // 0x180ae4330: mov qword ptr [rdi], r9
    *(uint64_t*)0x7fff001fee40 = v6751;

    // 0x180ae4333: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t581;
    *(uint8_t*)0x7fff001feebe = t582;
    *(uint8_t*)0x7fff001feebd = t583;
    *(uint8_t*)0x7fff001feebc = t584;
    *(uint8_t*)0x7fff001feebb = t585;
    *(uint8_t*)0x7fff001feeba = t586;
    *(uint8_t*)0x7fff001feeb9 = t587;
    *(uint64_t*)0x7fff001feeb8 = v6677;

    // 0x180ae4337: mov qword ptr [rdi + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t588;
    *(uint8_t*)0x7fff001feee6 = t589;
    *(uint8_t*)0x7fff001feee5 = t590;
    *(uint8_t*)0x7fff001feee4 = t591;
    *(uint8_t*)0x7fff001feee3 = t592;
    *(uint8_t*)0x7fff001feee2 = t593;
    *(uint8_t*)0x7fff001feee1 = t594;
    *(uint64_t*)0x7fff001feee0 = v6693;

    // 0x180ae4372: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v6843;

    // 0x180ae438e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6866;

    // 0x180ae43b1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v6903;

    // 0x180ae43c2: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t609;

    // 0x180ae43c6: add edi, 0x9571e315
    *(bytes<0>*)<sym> = t610;

    // 0x180ae43e7: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t611;
    *(uint8_t*)0x7fff001fee0e = t612;
    *(uint8_t*)0x7fff001fee0d = t613;
    *(uint8_t*)0x7fff001fee0c = t614;
    *(uint8_t*)0x7fff001fee0b = t615;
    *(uint8_t*)0x7fff001fee0a = t616;
    *(uint8_t*)0x7fff001fee09 = t617;
    *(uint64_t*)0x7fff001fee08 = v6967;

    // 0x180ae4450: mov ecx, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x180ae4453: and ecx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x180ae445b: lea esi, [rdx + r14]
    *(bytes<0>*)<sym> = t620;

    // 0x180ae445f: add esi, 0xf8ec7123
    *(bytes<0>*)<sym> = t621;

    // 0x180ae4465: and esi, eax
    *(bytes<0>*)<sym> = t622;

    // 0x180ae4467: add qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t611;
    *(uint8_t*)0x7fff001fee2e = t612;
    *(uint8_t*)0x7fff001fee2d = t613;
    *(uint8_t*)0x7fff001fee2c = t614;
    *(uint8_t*)0x7fff001fee2b = t615;
    *(uint8_t*)0x7fff001fee2a = t616;
    *(uint8_t*)0x7fff001fee29 = t617;
    *(uint64_t*)0x7fff001fee28 = v6967;

    // 0x180ae4471: shr r8d, 0x11
    *(bytes<0>*)<sym> = t623;

    // 0x180ae4478: cmp esi, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x180ae447e: shl edx, 0x11
    *(bytes<0>*)<sym> = t625;

    // 0x180ae4481: or edx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x180ae44f9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7325;

    // 0x180ae45ec: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t627;
    *(uint8_t*)0x7fff001fefbe = t628;
    *(uint8_t*)0x7fff001fefbd = t629;
    *(uint8_t*)0x7fff001fefbc = t630;
    *(uint8_t*)0x7fff001fefbb = t631;
    *(uint8_t*)0x7fff001fefba = t632;
    *(uint8_t*)0x7fff001fefb9 = t633;
    *(uint64_t*)0x7fff001fefb8 = v7607;

    // 0x180ae4611: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7662;

    // 0x180fa2bbb: push rbp
    *(uint8_t*)0x7fff001fee37 = t634;
    *(uint8_t*)0x7fff001fee36 = t635;
    *(uint8_t*)0x7fff001fee35 = t636;
    *(uint8_t*)0x7fff001fee34 = t637;
    *(uint8_t*)0x7fff001fee33 = t638;
    *(uint8_t*)0x7fff001fee32 = t639;
    *(uint8_t*)0x7fff001fee31 = t640;
    *(uint64_t*)0x7fff001fee30 = v7757;

    // 0x180fa2be3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7afdd5ef21cb3195;

    // 0x180fa2bf9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7afdd5ef21cb3196;

    // 0x180fa2c15: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7833;

    // 0x180fa2c22: mov ecx, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x180fa2c25: and ecx, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x180fa2c28: lea eax, [r11 + 8]
    *(bytes<0>*)<sym> = t643;

    // 0x180fa2c2c: and eax, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x180fa2c36: mov esi, edx
    *(bytes<0>*)<sym> = t645;

    // 0x180fa2c38: and esi, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x180fa2c3b: cmp eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x180fa2c3d: adc edx, 0
    *(bytes<0>*)<sym> = t648;

    // 0x180fa2c42: and ecx, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x180fa2c53: cmp ecx, esi
    *(bytes<0>*)<sym> = t650;

    // 0x180fa2c58: movzx ecx, dl
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x180fa2c83: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1de686f8b0f25575;

    // 0x180fa2c96: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1de686f8b0f25576;

    // 0x180fa2c9c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8037;

    // 0x180fa2cb5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t653;
    *(uint8_t*)0x7fff001fedbe = t654;
    *(uint8_t*)0x7fff001fedbd = t655;
    *(uint8_t*)0x7fff001fedbc = t656;
    *(uint8_t*)0x7fff001fedbb = t657;
    *(uint8_t*)0x7fff001fedba = t658;
    *(uint8_t*)0x7fff001fedb9 = t659;
    *(uint64_t*)0x7fff001fedb8 = v8068;

    // 0x180fa2cc5: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xee1f0271b4d16898;

    // 0x180fa2ccf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8104;

    // 0x180fa2cee: cmp rdx, 8
    *(bytes<0>*)<sym> = t660;

    // 0x180fa2cf2: adc ebx, 0
    *(bytes<0>*)<sym> = t661;

    // 0x180fa2d09: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7790;

    // 0x180fa2d85: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t662;
    *(uint8_t*)0x7fff001fedee = t663;
    *(uint8_t*)0x7fff001feded = t664;
    *(uint8_t*)0x7fff001fedec = t665;
    *(uint8_t*)0x7fff001fedeb = t666;
    *(uint8_t*)0x7fff001fedea = t667;
    *(uint8_t*)0x7fff001fede9 = t668;
    *(uint64_t*)0x7fff001fede8 = v8206;

    // 0x180fa2dab: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t669;
    *(uint8_t*)0x7fff001fed9e = t670;
    *(uint8_t*)0x7fff001fed9d = t671;
    *(uint8_t*)0x7fff001fed9c = t672;
    *(uint8_t*)0x7fff001fed9b = t673;
    *(uint8_t*)0x7fff001fed9a = t674;
    *(uint8_t*)0x7fff001fed99 = t675;
    *(uint64_t*)0x7fff001fed98 = v8291;

    // 0x180fa2e09: cmp rdi, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x180fa2e37: and edi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x180fa2e39: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t678;
    *(uint8_t*)0x7fff001fed4e = t679;
    *(uint8_t*)0x7fff001fed4d = t680;
    *(uint8_t*)0x7fff001fed4c = t681;
    *(uint8_t*)0x7fff001fed4b = t682;
    *(uint8_t*)0x7fff001fed4a = t683;
    *(uint8_t*)0x7fff001fed49 = t684;
    *(uint64_t*)0x7fff001fed48 = v8551;

    // 0x180fa2e83: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v8130;

    // 0x180fa2eb6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v8576;

    // 0x180fa2f0c: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8004;

    // 0x180fa2f16: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8825;

    // 0x180fa2f9e: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8865;

    // 0x180fa2fca: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9029;

    // 0x180fa2fe5: and r10d, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x180fa2fe8: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t700;
    *(uint8_t*)0x7fff001fed7e = t701;
    *(uint8_t*)0x7fff001fed7d = t702;
    *(uint8_t*)0x7fff001fed7c = t703;
    *(uint8_t*)0x7fff001fed7b = t704;
    *(uint8_t*)0x7fff001fed7a = t705;
    *(uint8_t*)0x7fff001fed79 = t706;
    *(uint64_t*)0x7fff001fed78 = v9075;

    // 0x180fa2fef: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7788;

    // 0x180fa308f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9268;

    // 0x180fa30d9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t707;
    *(uint8_t*)0x7fff001fee06 = t708;
    *(uint8_t*)0x7fff001fee05 = t709;
    *(uint8_t*)0x7fff001fee04 = t710;
    *(uint8_t*)0x7fff001fee03 = t711;
    *(uint8_t*)0x7fff001fee02 = t712;
    *(uint8_t*)0x7fff001fee01 = t713;
    *(uint64_t*)0x7fff001fee00 = v9228;

    // 0x180fa3172: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9545;

    // 0x180fa317c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9558;

    // 0x180fa3189: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9578;

    // 0x180fa3190: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9576;

    // 0x180fa31ae: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9538;

    // 0x180fa31c2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t714;
    *(uint8_t*)0x7fff001fedae = t715;
    *(uint8_t*)0x7fff001fedad = t716;
    *(uint8_t*)0x7fff001fedac = t717;
    *(uint8_t*)0x7fff001fedab = t718;
    *(uint8_t*)0x7fff001fedaa = t719;
    *(uint8_t*)0x7fff001feda9 = t720;
    *(uint64_t*)0x7fff001feda8 = v9649;

    // 0x180fa31f7: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9703;

    // 0x180fa320d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t721;
    *(uint8_t*)0x7fff001fed16 = t722;
    *(uint8_t*)0x7fff001fed15 = t723;
    *(uint8_t*)0x7fff001fed14 = t724;
    *(uint8_t*)0x7fff001fed13 = t725;
    *(uint8_t*)0x7fff001fed12 = t726;
    *(uint8_t*)0x7fff001fed11 = t727;
    *(uint64_t*)0x7fff001fed10 = v9723;

    // 0x180fa3252: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t728;
    *(uint8_t*)0x7fff001fed0e = t729;
    *(uint8_t*)0x7fff001fed0d = t730;
    *(uint8_t*)0x7fff001fed0c = t731;
    *(uint8_t*)0x7fff001fed0b = t732;
    *(uint8_t*)0x7fff001fed0a = t733;
    *(uint8_t*)0x7fff001fed09 = t734;
    *(uint64_t*)0x7fff001fed08 = v9795;

    // 0x180fa326e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t735;
    *(uint8_t*)0x7fff001fed06 = t736;
    *(uint8_t*)0x7fff001fed05 = t737;
    *(uint8_t*)0x7fff001fed04 = t738;
    *(uint8_t*)0x7fff001fed03 = t739;
    *(uint8_t*)0x7fff001fed02 = t740;
    *(uint8_t*)0x7fff001fed01 = t741;
    *(uint64_t*)0x7fff001fed00 = v9818;

    // 0x180fa3278: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0x2d;
    *(uint8_t*)0x7fff001fede5 = 0x7b;
    *(uint8_t*)0x7fff001fede4 = 0xdb;
    *(uint8_t*)0x7fff001fede3 = 0x95;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v9837;

    // 0x180fa3280: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t742;
    *(uint8_t*)0x7fff001fed1e = t743;
    *(uint8_t*)0x7fff001fed1d = t744;
    *(uint8_t*)0x7fff001fed1c = t745;
    *(uint8_t*)0x7fff001fed1b = t746;
    *(uint8_t*)0x7fff001fed1a = t747;
    *(uint8_t*)0x7fff001fed19 = t748;
    *(uint64_t*)0x7fff001fed18 = v9850;

    // 0x180fa328b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t749;
    *(uint8_t*)0x7fff001fedde = t750;
    *(uint8_t*)0x7fff001feddd = t751;
    *(uint8_t*)0x7fff001feddc = t752;
    *(uint8_t*)0x7fff001feddb = t753;
    *(uint8_t*)0x7fff001fedda = t754;
    *(uint8_t*)0x7fff001fedd9 = t755;
    *(uint64_t*)0x7fff001fedd8 = v9863;

    // 0x180fa3296: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t756;
    *(uint8_t*)0x7fff001fedd6 = t757;
    *(uint8_t*)0x7fff001fedd5 = t758;
    *(uint8_t*)0x7fff001fedd4 = t759;
    *(uint8_t*)0x7fff001fedd3 = t760;
    *(uint8_t*)0x7fff001fedd2 = t761;
    *(uint8_t*)0x7fff001fedd1 = t762;
    *(uint64_t*)0x7fff001fedd0 = v9876;

    // 0x180fa32a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9889;

    // 0x180fa32ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t763;
    *(uint8_t*)0x7fff001fedb6 = t764;
    *(uint8_t*)0x7fff001fedb5 = t765;
    *(uint8_t*)0x7fff001fedb4 = t766;
    *(uint8_t*)0x7fff001fedb3 = t767;
    *(uint8_t*)0x7fff001fedb2 = t768;
    *(uint8_t*)0x7fff001fedb1 = t769;
    *(uint64_t*)0x7fff001fedb0 = v9902;

    // 0x180fa32b7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t770;
    *(uint8_t*)0x7fff001fee0e = t771;
    *(uint8_t*)0x7fff001fee0d = t772;
    *(uint8_t*)0x7fff001fee0c = t773;
    *(uint8_t*)0x7fff001fee0b = t774;
    *(uint8_t*)0x7fff001fee0a = t775;
    *(uint8_t*)0x7fff001fee09 = t776;
    *(uint64_t*)0x7fff001fee08 = v9915;

    // 0x180fa32c2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t777;
    *(uint8_t*)0x7fff001fed66 = t778;
    *(uint8_t*)0x7fff001fed65 = t779;
    *(uint8_t*)0x7fff001fed64 = t780;
    *(uint8_t*)0x7fff001fed63 = t781;
    *(uint8_t*)0x7fff001fed62 = t782;
    *(uint8_t*)0x7fff001fed61 = t783;
    *(uint64_t*)0x7fff001fed60 = v9928;

    // 0x180fa32f0: cmp edi, edx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180fa3307: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa334c: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3367: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa33db: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10307;

    // 0x180fa33ed: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t784;
    *(uint8_t*)0x7fff001fedfe = t785;
    *(uint8_t*)0x7fff001fedfd = t786;
    *(uint8_t*)0x7fff001fedfc = t787;
    *(uint8_t*)0x7fff001fedfb = t788;
    *(uint8_t*)0x7fff001fedfa = t789;
    *(uint8_t*)0x7fff001fedf9 = t790;
    *(uint64_t*)0x7fff001fedf8 = v10331;

    // 0x180fa3422: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t791;
    *(uint8_t*)0x7fff001fed8e = t792;
    *(uint8_t*)0x7fff001fed8d = t793;
    *(uint8_t*)0x7fff001fed8c = t794;
    *(uint8_t*)0x7fff001fed8b = t795;
    *(uint8_t*)0x7fff001fed8a = t796;
    *(uint8_t*)0x7fff001fed89 = t797;
    *(uint64_t*)0x7fff001fed88 = v10400;

    // 0x180fa355f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t798;
    *(uint8_t*)0x7fff001fed9e = t799;
    *(uint8_t*)0x7fff001fed9d = t800;
    *(uint8_t*)0x7fff001fed9c = t801;
    *(uint8_t*)0x7fff001fed9b = t802;
    *(uint8_t*)0x7fff001fed9a = t803;
    *(uint8_t*)0x7fff001fed99 = t804;
    *(uint64_t*)0x7fff001fed98 = v10750;

    // 0x180fa35a9: movzx ecx, cl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x180fa35b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t807;
    *(uint8_t*)0x7fff001fee16 = t808;
    *(uint8_t*)0x7fff001fee15 = t809;
    *(uint8_t*)0x7fff001fee14 = t810;
    *(uint8_t*)0x7fff001fee13 = t811;
    *(uint8_t*)0x7fff001fee12 = t812;
    *(uint8_t*)0x7fff001fee11 = t813;
    *(uint64_t*)0x7fff001fee10 = v10847;

    // 0x180fa35ce: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t814;
    *(uint8_t*)0x7fff001fed96 = t815;
    *(uint8_t*)0x7fff001fed95 = t816;
    *(uint8_t*)0x7fff001fed94 = t817;
    *(uint8_t*)0x7fff001fed93 = t818;
    *(uint8_t*)0x7fff001fed92 = t819;
    *(uint8_t*)0x7fff001fed91 = t820;
    *(uint64_t*)0x7fff001fed90 = v10879;

    // 0x180fa3617: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf0;

    // 0x180fa3624: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10989;

    // 0x180fa363f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t821;
    *(uint8_t*)0x7fff001feda6 = t822;
    *(uint8_t*)0x7fff001feda5 = t823;
    *(uint8_t*)0x7fff001feda4 = t824;
    *(uint8_t*)0x7fff001feda3 = t825;
    *(uint8_t*)0x7fff001feda2 = t826;
    *(uint8_t*)0x7fff001feda1 = t827;
    *(uint64_t*)0x7fff001feda0 = v11037;

    // 0x180fa3654: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t828;
    *(uint8_t*)0x7fff001fee1e = t829;
    *(uint8_t*)0x7fff001fee1d = t830;
    *(uint8_t*)0x7fff001fee1c = t831;
    *(uint8_t*)0x7fff001fee1b = t704;
    *(uint8_t*)0x7fff001fee1a = t705;
    *(uint8_t*)0x7fff001fee19 = t706;
    *(uint64_t*)0x7fff001fee18 = v11068;

    // 0x180fa36f8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa373c: cmp r13, rdi
    *(bytes<0>*)<sym> = v11147;

    // 0x180fa3742: cmp r10, rdi
    *(bytes<0>*)<sym> = v11189;

    // 0x180fa3751: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0x18;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v11239;

    // 0x180fa375c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11268;

    // 0x180fa3764: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11390;

    // 0x180fa3777: cmp r15, r11
    *(bytes<0>*)<sym> = 0xffffffffe2bc353e;

    // 0x180fa3782: cmp r15, rax
    *(bytes<0>*)<sym> = 0x14430603c;

    // 0x180fa37a5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t832;
    *(uint8_t*)0x7fff001fedce = t833;
    *(uint8_t*)0x7fff001fedcd = t834;
    *(uint8_t*)0x7fff001fedcc = t835;
    *(uint8_t*)0x7fff001fedcb = t836;
    *(uint8_t*)0x7fff001fedca = t837;
    *(uint8_t*)0x7fff001fedc9 = t838;
    *(uint64_t*)0x7fff001fedc8 = v11536;

    // 0x180fa37c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v11567;

    // 0x180fa37fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t839;
    *(uint8_t*)0x7fff001fee06 = t840;
    *(uint8_t*)0x7fff001fee05 = t841;
    *(uint8_t*)0x7fff001fee04 = t842;
    *(uint8_t*)0x7fff001fee03 = t843;
    *(uint8_t*)0x7fff001fee02 = t844;
    *(uint8_t*)0x7fff001fee01 = t845;
    *(uint64_t*)0x7fff001fee00 = v11620;

    // 0x180fa3810: lea r15d, [r14 + r11]
    *(bytes<0>*)<sym> = t846;

    // 0x180fa3838: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t847;
    *(uint8_t*)0x7fff001fee26 = t848;
    *(uint8_t*)0x7fff001fee25 = t849;
    *(uint8_t*)0x7fff001fee24 = t850;
    *(uint8_t*)0x7fff001fee23 = t851;
    *(uint8_t*)0x7fff001fee22 = t852;
    *(uint8_t*)0x7fff001fee21 = t853;
    *(uint64_t*)0x7fff001fee20 = v11712;

    // 0x180fa3844: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t854;
    *(uint8_t*)0x7fff001fedae = t855;
    *(uint8_t*)0x7fff001fedad = t856;
    *(uint8_t*)0x7fff001fedac = t857;
    *(uint8_t*)0x7fff001fedab = t858;
    *(uint8_t*)0x7fff001fedaa = t859;
    *(uint8_t*)0x7fff001feda9 = t860;
    *(uint64_t*)0x7fff001feda8 = v11733;

    // 0x180fa3853: mov ebx, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x180fa385b: and ebx, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x180fa385d: and edx, ecx
    *(bytes<0>*)<sym> = t862;

    // 0x180fa385f: and r15d, ecx
    *(bytes<0>*)<sym> = t862;

    // 0x180fa3873: lea r14d, [r8 + r9]
    *(bytes<0>*)<sym> = t863;

    // 0x180fa3877: and r9d, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x180fa387c: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3884: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38b6: and r10d, edx
    *(bytes<0>*)<sym> = t865;

    // 0x180fa38b9: and ecx, edx
    *(bytes<0>*)<sym> = t865;

    // 0x180fa38c6: cmp r9d, r10d
    *(bytes<0>*)<sym> = t866;

    // 0x180fa38d0: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38e1: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa38ec: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fa3907: movzx esi, dl
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x180fa3941: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t869;
    *(uint8_t*)0x7fff001fedde = t870;
    *(uint8_t*)0x7fff001feddd = t871;
    *(uint8_t*)0x7fff001feddc = t872;
    *(uint8_t*)0x7fff001feddb = t873;
    *(uint8_t*)0x7fff001fedda = t874;
    *(uint8_t*)0x7fff001fedd9 = t875;
    *(uint64_t*)0x7fff001fedd8 = v11750;

    // 0x180fa3949: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t876;
    *(uint8_t*)0x7fff001fedb6 = t877;
    *(uint8_t*)0x7fff001fedb5 = t878;
    *(uint8_t*)0x7fff001fedb4 = t879;
    *(uint8_t*)0x7fff001fedb3 = t880;
    *(uint8_t*)0x7fff001fedb2 = t881;
    *(uint8_t*)0x7fff001fedb1 = t882;
    *(uint64_t*)0x7fff001fedb0 = v12157;

    // 0x180fa3982: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t883;
    *(uint8_t*)0x7fff001fee16 = t884;
    *(uint8_t*)0x7fff001fee15 = t885;
    *(uint8_t*)0x7fff001fee14 = t886;
    *(uint8_t*)0x7fff001fee13 = t887;
    *(uint8_t*)0x7fff001fee12 = t888;
    *(uint8_t*)0x7fff001fee11 = t889;
    *(uint64_t*)0x7fff001fee10 = v12229;

    // 0x180fa398c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t890;
    *(uint8_t*)0x7fff001fedd6 = t891;
    *(uint8_t*)0x7fff001fedd5 = t892;
    *(uint8_t*)0x7fff001fedd4 = t893;
    *(uint8_t*)0x7fff001fedd3 = t894;
    *(uint8_t*)0x7fff001fedd2 = t895;
    *(uint8_t*)0x7fff001fedd1 = t896;
    *(uint64_t*)0x7fff001fedd0 = v12249;

    // 0x180fa3990: mov ecx, ebx
    *(bytes<0>*)<sym> = t897;

    // 0x180fa3998: and ecx, r9d
    *(bytes<0>*)<sym> = t898;

    // 0x180fa39a2: lea r14d, [r8 + rbx]
    *(bytes<0>*)<sym> = t899;

    // 0x180fa39a6: and r14d, r9d
    *(bytes<0>*)<sym> = t900;

    // 0x180fa39b4: mov edi, ebx
    *(bytes<0>*)<sym> = t901;

    // 0x180fa39b6: and edi, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x180fa39c1: cmp ecx, r14d
    *(bytes<0>*)<sym> = t903;

    // 0x180fa39c8: add eax, r9d
    *(bytes<0>*)<sym> = t904;

    // 0x180fa39cb: add ebx, eax
    *(bytes<0>*)<sym> = t905;

    // 0x180fa39cd: and esi, ebx
    *(bytes<0>*)<sym> = t906;

    // 0x180fa39da: cmp edi, esi
    *(bytes<0>*)<sym> = t907;

    // 0x180fa39e0: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t908;

    // 0x180fa39eb: movzx eax, dl
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x180fa39f2: imul ecx, eax
    *(bytes<0>*)<sym> = t911;

    // 0x180fa39f5: imul r10d, r15d
    *(bytes<0>*)<sym> = t912;

    // 0x180fa3a01: imul eax, r13d
    *(bytes<0>*)<sym> = t913;

    // 0x180fa3a05: add eax, ecx
    *(bytes<0>*)<sym> = t914;

    // 0x180fa3a07: add eax, r10d
    *(bytes<0>*)<sym> = t915;

    // 0x180fa3a0e: add r12d, eax
    *(bytes<0>*)<sym> = t916;

    // 0x180fa3a15: add r11d, r12d
    *(bytes<0>*)<sym> = t917;

    // 0x180fa3a2f: cmp qword ptr [rbp - 0x80], rsi
    *(bytes<0>*)<sym> = t918;

    // 0x180fa3a36: add ecx, r11d
    *(bytes<0>*)<sym> = t919;

    // 0x180fa3a3b: cmp rsi, rdi
    *(bytes<0>*)<sym> = t920;

    // 0x180fa3a41: add edx, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x180fa3a5b: movzx eax, al
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x180fa3aa6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t924;
    *(uint8_t*)0x7fff001fee1e = t925;
    *(uint8_t*)0x7fff001fee1d = t926;
    *(uint8_t*)0x7fff001fee1c = t927;
    *(uint8_t*)0x7fff001fee1b = t928;
    *(uint8_t*)0x7fff001fee1a = t929;
    *(uint8_t*)0x7fff001fee19 = t930;
    *(uint64_t*)0x7fff001fee18 = v12682;

    // 0x180fa3b10: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x507842bf;

    // 0x180fa3b17: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x507842bf;

    // 0x180fa3b3f: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xdfff7e8e;

    // 0x180fa3b6a: cmp r14d, 0x40a34fbb
    *(bytes<0>*)<sym> = 0xc970fbd3;

    // 0x180fa3b75: cmp r10d, 0x368f042d
    *(bytes<0>*)<sym> = 0xc970fbd3;

    // 0x180fa3b97: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xffbf68da;

    // 0x180fa3ba4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x4970fbd3;

    // 0x180fa3bc4: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t931;
    *(uint8_t*)0x7fff001fee46 = t932;
    *(uint8_t*)0x7fff001fee45 = t933;
    *(uint8_t*)0x7fff001fee44 = t934;
    *(uint8_t*)0x7fff001fee43 = t935;
    *(uint8_t*)0x7fff001fee42 = t936;
    *(uint8_t*)0x7fff001fee41 = t937;
    *(uint64_t*)0x7fff001fee40 = v13085;

    // 0x180fa3bce: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t938;
    *(uint8_t*)0x7fff001fee7e = t939;
    *(uint8_t*)0x7fff001fee7d = t940;
    *(uint8_t*)0x7fff001fee7c = t941;
    *(uint8_t*)0x7fff001fee7b = t942;
    *(uint8_t*)0x7fff001fee7a = t943;
    *(uint8_t*)0x7fff001fee79 = t944;
    *(uint64_t*)0x7fff001fee78 = v13098;

    // 0x180fa3bd9: mov qword ptr [r10 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t945;
    *(uint8_t*)0x7fff001feebe = t946;
    *(uint8_t*)0x7fff001feebd = t947;
    *(uint8_t*)0x7fff001feebc = t948;
    *(uint8_t*)0x7fff001feebb = t949;
    *(uint8_t*)0x7fff001feeba = t950;
    *(uint8_t*)0x7fff001feeb9 = t951;
    *(uint64_t*)0x7fff001feeb8 = v13111;

    // 0x180fa3be1: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t952;
    *(uint8_t*)0x7fff001feec6 = t953;
    *(uint8_t*)0x7fff001feec5 = t954;
    *(uint8_t*)0x7fff001feec4 = t955;
    *(uint8_t*)0x7fff001feec3 = t956;
    *(uint8_t*)0x7fff001feec2 = t957;
    *(uint8_t*)0x7fff001feec1 = t958;
    *(uint64_t*)0x7fff001feec0 = v13124;

    // 0x180fa3bec: mov qword ptr [r10 + 0xc0], r8
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v13137;

    // 0x180fa3bf7: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t959;
    *(uint8_t*)0x7fff001fef36 = t960;
    *(uint8_t*)0x7fff001fef35 = t961;
    *(uint8_t*)0x7fff001fef34 = t962;
    *(uint8_t*)0x7fff001fef33 = t963;
    *(uint8_t*)0x7fff001fef32 = t964;
    *(uint8_t*)0x7fff001fef31 = t965;
    *(uint64_t*)0x7fff001fef30 = v13150;

    // 0x180fa3c05: mov qword ptr [r10 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t966;
    *(uint8_t*)0x7fff001fef3e = t967;
    *(uint8_t*)0x7fff001fef3d = t968;
    *(uint8_t*)0x7fff001fef3c = t969;
    *(uint8_t*)0x7fff001fef3b = t970;
    *(uint8_t*)0x7fff001fef3a = t971;
    *(uint8_t*)0x7fff001fef39 = t972;
    *(uint64_t*)0x7fff001fef38 = v13163;

    // 0x180fa3c13: mov qword ptr [r10 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t973;
    *(uint8_t*)0x7fff001fef66 = t974;
    *(uint8_t*)0x7fff001fef65 = t975;
    *(uint8_t*)0x7fff001fef64 = t976;
    *(uint8_t*)0x7fff001fef63 = t977;
    *(uint8_t*)0x7fff001fef62 = t978;
    *(uint8_t*)0x7fff001fef61 = t979;
    *(uint64_t*)0x7fff001fef60 = v13176;

    // 0x180fa3c1e: mov qword ptr [r10 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t980;
    *(uint8_t*)0x7fff001fef7e = t981;
    *(uint8_t*)0x7fff001fef7d = t982;
    *(uint8_t*)0x7fff001fef7c = t983;
    *(uint8_t*)0x7fff001fef7b = t984;
    *(uint8_t*)0x7fff001fef7a = t985;
    *(uint8_t*)0x7fff001fef79 = t986;
    *(uint64_t*)0x7fff001fef78 = v13189;

    // 0x180fa3c8c: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t987;
    *(uint8_t*)0x7fff001fefb6 = t988;
    *(uint8_t*)0x7fff001fefb5 = t989;
    *(uint8_t*)0x7fff001fefb4 = t990;
    *(uint8_t*)0x7fff001fefb3 = t991;
    *(uint8_t*)0x7fff001fefb2 = t992;
    *(uint8_t*)0x7fff001fefb1 = t993;
    *(uint64_t*)0x7fff001fefb0 = v13342;

    // 0x180fa3c9a: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t994;
    *(uint8_t*)0x7fff001fefbe = t995;
    *(uint8_t*)0x7fff001fefbd = t996;
    *(uint8_t*)0x7fff001fefbc = t997;
    *(uint8_t*)0x7fff001fefbb = t998;
    *(uint8_t*)0x7fff001fefba = t999;
    *(uint8_t*)0x7fff001fefb9 = t1000;
    *(uint64_t*)0x7fff001fefb8 = v13361;

    // 0x180fa3cf0: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1001;
    *(uint8_t*)0x7fff001fefde = t1002;
    *(uint8_t*)0x7fff001fefdd = t1003;
    *(uint8_t*)0x7fff001fefdc = t1004;
    *(uint8_t*)0x7fff001fefdb = t1005;
    *(uint8_t*)0x7fff001fefda = t1006;
    *(uint8_t*)0x7fff001fefd9 = t1007;
    *(uint64_t*)0x7fff001fefd8 = v13434;

    // 0x1803c889b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1803c88a0;

    // 0x1803c88a8: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1803c88aa;

    // 0x44e9da344ff89606: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1008;
    *(uint8_t*)0x44e9da344ff89606 = t1008;

    // 0x44e9da344ff89608: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1009;
    *(uint8_t*)0x44e9da344ff89606 = t1009;

    // 0x44e9da344ff8960a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1010;
    *(uint8_t*)0x44e9da344ff89606 = t1010;

    // 0x44e9da344ff8960c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1011;
    *(uint8_t*)0x44e9da344ff89606 = t1011;

    // 0x44e9da344ff8960e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1012;
    *(uint8_t*)0x44e9da344ff89606 = t1012;

    // 0x44e9da344ff89610: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1013;
    *(uint8_t*)0x44e9da344ff89606 = t1013;

    // 0x44e9da344ff89612: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1014;
    *(uint8_t*)0x44e9da344ff89606 = t1014;

    // 0x44e9da344ff89614: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1015;
    *(uint8_t*)0x44e9da344ff89606 = t1015;

    // 0x44e9da344ff89616: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1016;
    *(uint8_t*)0x44e9da344ff89606 = t1016;

    // 0x44e9da344ff89618: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1017;
    *(uint8_t*)0x44e9da344ff89606 = t1017;

    // 0x44e9da344ff8961a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1018;
    *(uint8_t*)0x44e9da344ff89606 = t1018;

    // 0x44e9da344ff8961c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1019;
    *(uint8_t*)0x44e9da344ff89606 = t1019;

    // 0x44e9da344ff8961e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1020;
    *(uint8_t*)0x44e9da344ff89606 = t1020;

    // 0x44e9da344ff89620: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1021;
    *(uint8_t*)0x44e9da344ff89606 = t1021;

    // 0x44e9da344ff89622: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1022;
    *(uint8_t*)0x44e9da344ff89606 = t1022;

    // 0x44e9da344ff89624: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1023;
    *(uint8_t*)0x44e9da344ff89606 = t1023;

    // 0x44e9da344ff89626: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1024;
    *(uint8_t*)0x44e9da344ff89606 = t1024;

    // 0x44e9da344ff89628: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1025;
    *(uint8_t*)0x44e9da344ff89606 = t1025;

    // 0x44e9da344ff8962a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1026;
    *(uint8_t*)0x44e9da344ff89606 = t1026;

    // 0x44e9da344ff8962c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1027;
    *(uint8_t*)0x44e9da344ff89606 = t1027;

    // 0x44e9da344ff8962e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1028;
    *(uint8_t*)0x44e9da344ff89606 = t1028;

    // 0x44e9da344ff89630: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1029;
    *(uint8_t*)0x44e9da344ff89606 = t1029;

    // 0x44e9da344ff89632: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1030;
    *(uint8_t*)0x44e9da344ff89606 = t1030;

    // 0x44e9da344ff89634: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1031;
    *(uint8_t*)0x44e9da344ff89606 = t1031;

    // 0x44e9da344ff89636: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1032;
    *(uint8_t*)0x44e9da344ff89606 = t1032;

    // 0x44e9da344ff89638: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1033;
    *(uint8_t*)0x44e9da344ff89606 = t1033;

    // 0x44e9da344ff8963a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1034;
    *(uint8_t*)0x44e9da344ff89606 = t1034;

    // 0x44e9da344ff8963c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1035;
    *(uint8_t*)0x44e9da344ff89606 = t1035;

    // 0x44e9da344ff8963e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1036;
    *(uint8_t*)0x44e9da344ff89606 = t1036;

    // 0x44e9da344ff89640: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1037;
    *(uint8_t*)0x44e9da344ff89606 = t1037;

    // 0x44e9da344ff89642: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1038;
    *(uint8_t*)0x44e9da344ff89606 = t1038;

    // 0x44e9da344ff89644: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1039;
    *(uint8_t*)0x44e9da344ff89606 = t1039;

    // 0x44e9da344ff89646: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1040;
    *(uint8_t*)0x44e9da344ff89606 = t1040;

    // 0x44e9da344ff89648: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1041;
    *(uint8_t*)0x44e9da344ff89606 = t1041;

    // 0x44e9da344ff8964a: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1042;
    *(uint8_t*)0x44e9da344ff89606 = t1042;

    // 0x44e9da344ff8964c: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1043;
    *(uint8_t*)0x44e9da344ff89606 = t1043;

    // 0x44e9da344ff8964e: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1044;
    *(uint8_t*)0x44e9da344ff89606 = t1044;

    // 0x44e9da344ff89650: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1045;
    *(uint8_t*)0x44e9da344ff89606 = t1045;

    // 0x44e9da344ff89652: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1046;
    *(uint8_t*)0x44e9da344ff89606 = t1046;

    // 0x44e9da344ff89654: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1047;
    *(uint8_t*)0x44e9da344ff89606 = t1047;

    // 0x44e9da344ff89656: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = t1048;
    *(uint8_t*)0x44e9da344ff89606 = t1048;
```
