# Devirtualized pseudocode — chain bdll_180408a81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408a81` |
| seed | `0xe43e8862541e1431` |
| insns_emulated | `4000` |
| expected_insns | `8914` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf78b6ba4f057e3d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1589 |
| raw mem_writes | 6207 |
| stmts after lifting | 3465 |
| constant-only writes before fold | 1666 |
| constant-only writes after fold  | 1666 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 940 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4a683c29a622392f
   rdx = 0x9a1d9d8a49bf0094
   r12 = 0x513c22f85a018e8d
   r13 = 0x7a323f321b9af7e4
   rsp = 0x7fff001fef78
   rip = 0xf78b6ba4f057e3d4
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2844)
    t2 = (v2921 - v2850)
    t3 = (v2937 + v2929)
    t4 = (v2850 + v2844)
    t5 = (v2964 + v2960)
    t6 = (v3121 - v2844)
    t7 = (v3123 - v3103)
    t8 = (v3190 + v3142)
    t9 = zext<?>(v3803)
   t10 = zext<?>(v3806)
   t11 = zext<?>(v3823)
   t12 = zext<?>(v3826)
   t13 = (v3834 >> 0x1d)
   t14 = zext<?>(v3856)
   t15 = zext<?>(v3872)
   t16 = concat(0x0, ((v3896 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3904)
   t18 = (v3907 << 0x1d)
   t19 = (v3827 | v3909)
   t20 = (v3923 >> 0x3a)
   t21 = concat(extract<63:8>(v3905), ((v3948 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((v3896 == 1) ? 0x1 : 0x0) & ((v3948 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, ((((v3896 == 1) ? 0x1 : 0x0) & ((v3948 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3925)))
   t24 = zext<?>(v3968)
   t25 = (v3969 << 0x3a)
   t26 = (v3916 & v3978)
   t27 = (v3980 - v3987)
   t28 = (v3989 + v3971)
   t29 = (v4435 + v3192)
   t30 = (v4439 - v3797)
   t31 = (v3103 + v4455)
   t32 = (v4457 + v3797)
   t33 = (v4465 + v4473)
   t34 = zext<?>(v5247)
   t35 = zext<?>(v5258)
   t36 = zext<?>(v5278)
   t37 = zext<?>(v5281)
   t38 = (v5282 << 0x1d)
   t39 = (v5259 | v5292)
   t40 = zext<?>(v5306)
   t41 = zext<?>(v5326)
   t42 = concat(extract<63:8>(v5327), (extract<7:0>(v5324) + zext<?>(v5318)))
   t43 = zext<?>(v5338)
   t44 = (v5339 << 0x3a)
   t45 = (v5299 & v5348)
   t46 = (v5350 - v4930)
   t47 = (v5357 + v5341)
   t48 = (v5375 + v4936)
   t49 = (v5379 - v5222)
   t50 = zext<?>(v5415)
   t51 = zext<?>(v5420)
   t52 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5445)
   t54 = (v5450 << 0x1d)
   t55 = (v5421 | v5452)
   t56 = concat(extract<63:8>(v5446), ((v5471 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v5437 == 1) ? 0x1 : 0x0) & ((v5471 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((((v5437 == 1) ? 0x1 : 0x0) & ((v5471 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5482)))
   t59 = zext<?>(v5493)
   t60 = (v5494 << 0x3a)
   t61 = (v5459 & v5503)
   t62 = (v5505 - v5512)
   t63 = (v5514 + v5496)
   t64 = (v5530 + v5405)
   t65 = (v5562 - v5544)
   t66 = (v5572 + v5564)
   t67 = zext<?>(v5625)
   t68 = zext<?>(v5630)
   t69 = zext<?>(v5646)
   t70 = zext<?>(v5649)
   t71 = (v5650 << 0x1d)
   t72 = (v5631 | v5660)
   t73 = zext<?>(v5674)
   t74 = zext<?>(v5694)
   t75 = concat(extract<63:8>(v5695), (extract<7:0>(v5692) + zext<?>(v5686)))
   t76 = zext<?>(v5706)
   t77 = (v5707 << 0x3a)
   t78 = (v5667 & v5716)
   t79 = (v5718 | v5709)
   t80 = (v5732 - v5512)
   t81 = zext<?>(v5755)
   t82 = zext<?>(v5758)
   t83 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5783)
   t85 = (v5786 << 0x1d)
   t86 = (v5759 | v5788)
   t87 = concat(extract<63:8>(v5784), ((v5807 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((v5775 == 1) ? 0x1 : 0x0) & ((v5807 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((((v5775 == 1) ? 0x1 : 0x0) & ((v5807 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5692)))
   t90 = zext<?>(v5827)
   t91 = (v5828 << 0x3a)
   t92 = (v5795 & v5716)
   t93 = (v5837 | v5830)
   t94 = (v5844 - v5725)
   t95 = zext<?>(v5861)
   t96 = zext<?>(v5866)
   t97 = zext<?>(v5895)
   t98 = zext<?>(v5906)
   t99 = (v5914 >> 0x1d)
  t100 = zext<?>(v5923)
  t101 = zext<?>(v5937)
  t102 = zext<?>(v6014)
  t103 = (v6015 << 0x1d)
  t104 = (v5907 | v6019)
  t105 = zext<?>(v6043)
  t106 = (v6051 >> 0x3a)
  t107 = concat(extract<63:8>(v6019), 0x1)
  t108 = concat(extract<63:8>(v6044), 0x0)
  t109 = concat(0x0, extract<7:0>(v6060))
  t110 = zext<?>(v6165)
  t111 = (v6166 << 0x3a)
  t112 = (v6026 & v6175)
  t113 = (v6177 | v6168)
  t114 = (v6193 ^ v6191)
  t115 = (v6195 * v6191)
  t116 = (v6206 >> 0x3c)
  t117 = (v6215 >> 0x20)
  t118 = (v6217 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
  t119 = (v6224 ^ v6202)
  t120 = (v6231 * v6191)
  t121 = (v6246 ^ v6244)
  t122 = (v6248 * v6244)
  t123 = (v6259 >> 0x3c)
  t124 = (v6268 >> 0x20)
  t125 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
  t126 = (v6277 ^ v6255)
  t127 = (v6284 * v6244)
  t128 = (v6291 ^ v6242)
  t129 = concat(0x0, ((v6326 == 0) ? 0x1 : 0x0))
  t130 = concat(0x0, ((v6326 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6339)
  t132 = (v6351 ^ v6349)
  t133 = (v6353 * v6349)
  t134 = (v6364 >> 0x3c)
  t135 = (v6373 >> 0x20)
  t136 = (v6375 >> (zext<64>(extract<7:0>(v6366)) & 0x3f))
  t137 = (v6382 ^ v6360)
  t138 = (v6389 * v6349)
  t139 = (v6396 ^ v6302)
  t140 = concat(0x0, ((v6440 == 0) ? 0x1 : 0x0))
  t141 = concat(0x0, ((v6440 == 1) ? 0x1 : 0x0))
  t142 = (v6472 ^ v6470)
  t143 = (v6474 * v6470)
  t144 = (v6485 >> 0x3c)
  t145 = (v6494 >> 0x20)
  t146 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
  t147 = (v6503 ^ v6481)
  t148 = (v6510 * v6470)
  t149 = zext<?>(v6521)
  t150 = concat(extract<63:8>(v6522), (((v6440 == 1) ? 0x1 : 0x0) & ((v6326 == 1) ? 0x1 : 0x0)))
  t151 = (v6517 ^ v6302)
  t152 = concat(0x0, ((v6553 == 0) ? 0x1 : 0x0))
  t153 = concat(0x0, ((v6553 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6576)
  t155 = zext<?>(v6579)
  t156 = (v5851 * v6580)
  t157 = (v6587 + v5734)
  t158 = (v6616 - v6618)
  t159 = (v6620 + v6612)
  t160 = (v6638 + v6636)
  t161 = (v6640 + v6618)
  t162 = (v6648 + v6658)
  t163 = zext<?>(v6681)
  t164 = zext<?>(v6686)
  t165 = concat(0x0, ((v6703 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6713)
  t167 = (v6722 << 0x1d)
  t168 = (v6687 | v6724)
  t169 = concat(extract<63:8>(v6714), ((v6743 == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (((v6703 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)))
  t171 = concat(0x0, ((((v6703 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6143)))
  t172 = zext<?>(v6763)
  t173 = (v6764 << 0x3a)
  t174 = (v6731 & v6175)
  t175 = (v6775 | v6766)
  t176 = (v6789 - v6782)
  t177 = (v6782 - v6799)
  t178 = (v6791 * v6838)
  t179 = (v6845 + v6801)
  t180 = zext<?>(v6872)
  t181 = zext<?>(v6879)
  t182 = zext<?>(v6899)
  t183 = zext<?>(v6902)
  t184 = (v6903 << 0x1d)
  t185 = (v6880 | v6913)
  t186 = zext<?>(v6927)
  t187 = zext<?>(v6947)
  t188 = concat(extract<63:8>(v6948), (extract<7:0>(v6945) + zext<?>(v6939)))
  t189 = zext<?>(v6959)
  t190 = (v6960 << 0x3a)
  t191 = (v6920 & v6773)
  t192 = (v6969 | v6962)
  t193 = (v6994 - v6799)
  t194 = (v7006 - v6976)
  t195 = (v7008 * v6838)
  t196 = (v7016 + v6996)
  t197 = (v7030 - v6799)
  t198 = (v7004 - v5859)
  t199 = (v7040 * v6838)
  t200 = (v7048 + v7032)
  t201 = zext<?>(v7094)
  t202 = zext<?>(v7099)
  t203 = zext<?>(v7115)
  t204 = zext<?>(v7118)
  t205 = (v7119 << 0x1d)
  t206 = (v7100 | v7129)
  t207 = zext<?>(v7143)
  t208 = zext<?>(v7161)
  t209 = concat(extract<63:8>(v7162), (extract<7:0>(v6945) + zext<?>(v7155)))
  t210 = zext<?>(v7173)
  t211 = (v7174 << 0x3a)
  t212 = (v7136 & v7183)
  t213 = (v7185 | v7176)
  t214 = (v7199 - v7192)
  t215 = (v7201 * v6838)
  t216 = (v7192 - v7213)
  t217 = (v7209 + v7215)
  t218 = zext<?>(v7248)
  t219 = zext<?>(v7251)
  t220 = zext<?>(v7271)
  t221 = (v7272 << 0x1d)
  t222 = (v7267 | v7282)
  t223 = zext<?>(v7296)
  t224 = concat(extract<63:8>(v7342), (extract<7:0>(v7342) + zext<?>(v7306)))
  t225 = zext<?>(v7359)
  t226 = (v7360 << 0x3a)
  t227 = (v7289 & v7183)
  t228 = (v7376 | v7362)
  t229 = (v6184 ^ v7913)
  t230 = (v7915 * v7913)
  t231 = (v7926 >> 0x3c)
  t232 = (v7935 >> 0x20)
  t233 = (v7937 >> (zext<64>(extract<7:0>(v7928)) & 0x3f))
  t234 = (v7944 ^ v7922)
  t235 = (v7951 * v7913)
  t236 = (v7958 ^ v6302)
  t237 = (v8043 + v8018)
  t238 = zext<?>(v8097)
  t239 = (v8047 - v7993)
  t240 = (v8120 - v8116)
  t241 = (v8140 ^ v8136)
  t242 = (v8142 * v8136)
  t243 = (v8153 >> 0x3c)
  t244 = (v8162 >> 0x20)
  t245 = (v8164 >> (zext<64>(extract<7:0>(v8155)) & 0x3f))
  t246 = (v8178 + v8128)
  t247 = (v8171 ^ v8149)
  t248 = (v8188 * v8136)
  t249 = (v8201 ^ v8199)
  t250 = (v8203 * v8199)
  t251 = (v8214 >> 0x3c)
  t252 = (v8223 >> 0x20)
  t253 = (v8225 >> (zext<64>(extract<7:0>(v8216)) & 0x3f))
  t254 = (v8232 ^ v8210)
  t255 = (v8239 * v8199)
  t256 = (v8180 * v8098)
  t257 = (v8195 ^ v8246)
  t258 = concat(0x0, ((v8276 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8280)
  t260 = (v8292 ^ v8290)
  t261 = (v8294 * v8290)
  t262 = (v8305 >> 0x3c)
  t263 = (v8314 >> 0x20)
  t264 = (v8316 >> (zext<64>(extract<7:0>(v8307)) & 0x3f))
  t265 = (v8323 ^ v8301)
  t266 = (v8330 * v8290)
  t267 = zext<?>(v8343)
  t268 = (v8337 ^ v8246)
  t269 = concat(0x0, ((v8373 == 1) ? 0x1 : 0x0))
  t270 = (v8392 ^ v8390)
  t271 = (v8394 * v8390)
  t272 = (v8405 >> 0x3c)
  t273 = (v8414 >> 0x20)
  t274 = (v8416 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t275 = (v8423 ^ v8401)
  t276 = (v8430 * v8390)
  t277 = (v8437 ^ v8246)
  t278 = concat(0x0, ((v8456 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v8469)
  t280 = zext<?>(v8472)
  t281 = zext<?>(v8480)
  t282 = (v8138 ^ v8501)
  t283 = (v8503 * v8501)
  t284 = (v8514 >> 0x3c)
  t285 = (v8523 >> 0x20)
  t286 = (v8525 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t287 = (v8532 ^ v8510)
  t288 = (v8539 * v8501)
  t289 = (v8546 ^ v8246)
  t290 = (v8568 - v7905)
  t291 = (v8570 - v7551)
  t292 = (v8589 - v7993)
  t293 = (v8597 - v8116)
  t294 = (v8605 - v8250)
  t295 = (v8621 + v8613)
  t296 = (v8668 + v8250)
  t297 = (v8684 + v8676)
  t298 = (v8623 * v8488)
  t299 = (v8686 + v8694)
  t300 = (v9322 - v9350)
  t301 = (v9302 - v9350)
  t302 = (v9362 * v9378)
  t303 = (v9354 + v9380)
  t304 = (v9392 - v9380)
  t305 = (v9394 * v9402)
  t306 = (v9404 + v9384)
  t307 = zext<?>(v9467)
  t308 = zext<?>(v9478)
  t309 = zext<?>(v9496)
  t310 = zext<?>(v9505)
  t311 = (v9497 << 0x1d)
  t312 = (v9479 | v9513)
  t313 = concat(extract<63:8>(v9535), (extract<7:0>(v9535) + zext<?>(v9529)))
  t314 = (v9520 & v9545)
  t315 = zext<?>(v9555)
  t316 = (v9556 << 0x3a)
  t317 = (v9567 + v9558)
  t318 = (v9575 - v9461)
  t319 = (v9583 * v9378)
  t320 = (v9601 + v9609)
  t321 = -(v9609)
  t322 = (v9623 * v9402)
  t323 = (v9631 + v9615)
  t324 = (v9815 * v9817)
  t325 = (v9819 - v9766)
  t326 = (v9817 + v9856)
  t327 = (v9872 - v9896)
  t328 = (v9900 + v9926)
  t329 = (v9916 - v9926)
  t330 = (v9908 - v9926)
  t331 = (v9938 * v9613)
  t332 = (v9930 + v9954)
  t333 = (v9946 - v9954)
  t334 = (v9966 * v9402)
  t335 = (v9976 + v9958)
  t336 = (v10008 | v9402)
  t337 = (v10037 | v10010)
  t338 = (v10051 * v10044)
  t339 = (v10057 + v10053)
  t340 = (v10059 * v2980)
  t341 = zext<?>(v10089)
  t342 = zext<?>(v10097)
  t343 = zext<?>(v10107)
  t344 = (v10134 * v10119)
  t345 = (v10284 * v10286)
  t346 = (v10288 + v10292)
  t347 = (v10318 - v10326)
  t348 = (v10276 - v10326)
  t349 = (v10338 * v10354)
  t350 = (v10330 + v10356)
  t351 = (v10346 - v10356)
  t352 = (v10368 * v10376)
  t353 = (v10378 + v10360)
  t354 = (v10401 * v10044)
  t355 = (v10407 + v10403)
  t356 = (v10409 * v3006)
  t357 = (v10445 * v10286)
  t358 = (v10451 | v10354)
  t359 = (v10458 * v10294)
  t360 = (v10465 + v10447)
  t361 = -(v10496)
  t362 = (v10512 - v10508)
  t363 = (v10520 * v10354)
  t364 = (v10528 + v10508)
  t365 = (v10496 + v10532)
  t366 = -(v10532)
  t367 = (v10548 * v10376)
  t368 = (v10556 + v10540)
  t369 = (v10709 | v10506)
  t370 = zext<?>(v10771)
  t371 = zext<?>(v10781)
  t372 = zext<?>(v10784)
  t373 = zext<?>(v10792)
  t374 = zext<?>(v10861)
  t375 = zext<?>(v10871)
  t376 = zext<?>(v10879)
  t377 = (v10880 | v10829)
  t378 = (v11013 * v10376)
  t379 = (v11023 + v11031)
  t380 = (v11070 + v8550)
  t381 = (v11078 - v11086)
  t382 = (v11098 + v11090)
  t383 = (v11100 * v10376)
  t384 = (v11124 + v11132)
  t385 = (v11375 * v8098)
  t386 = (v11365 - v11383)
  t387 = (v11395 + v11387)
  t388 = (v11397 * v10376)
  t389 = (v11425 + v11383)
  t390 = (v11433 + v11405)
  t391 = (v11449 + v11441)
  t392 = (v11451 + v8698)
  t393 = (v11509 * v11679)
  t394 = (v11685 >> 0x20)
  t395 = (v11694 >> 0x3c)
  t396 = (v11687 >> (zext<64>(extract<7:0>(v11696)) & 0x3f))
  t397 = (v11703 ^ v11681)
  t398 = (v11712 * v11679)
  t399 = (v11719 ^ v11675)
  t400 = (v11752 * v11723)
  t401 = (v11758 ^ v11754)
  t402 = extract<63:0>(bvsdiv(0x0, sext<?>(v11760)))
  t403 = extract<63:0>(bvsmod(0x0, sext<?>(v11760)))
  t404 = (v11775 * v11723)
  t405 = (v11781 ^ v11777)
  t406 = (v11806 >> (zext<64>(extract<7:0>(v11783)) & 0x3f))
  t407 = (v11773 + v11783)
  t408 = (v11823 * v11723)
  t409 = (v11829 ^ v11825)
  t410 = (v11838 - v11808)
  t411 = (v11808 + v11803)
  t412 = (((v11858 | v11862) == 1) ? v11815 : v11848)
  t413 = (((~(v11879) & ~(v11883)) == 1) ? v11831 : v11875)
  t414 = (v11898 * v11760)
  t415 = (v11904 * v11723)
  t416 = (v11910 ^ v11675)
  t417 = (v11912 ^ v11906)
  t418 = (v11926 * v11723)
  t419 = (v11932 - v11928)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2050)
  t428 = extract<55:48>(v2050)
  t429 = extract<47:40>(v2050)
  t430 = extract<39:32>(v2050)
  t431 = extract<31:24>(v2050)
  t432 = extract<23:16>(v2050)
  t433 = extract<15:8>(v2050)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2247)
  t477 = extract<55:48>(v2247)
  t478 = extract<47:40>(v2247)
  t479 = extract<39:32>(v2247)
  t480 = extract<31:24>(v2247)
  t481 = extract<23:16>(v2247)
  t482 = extract<15:8>(v2247)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2805)
  t505 = extract<55:48>(v2805)
  t506 = extract<47:40>(v2805)
  t507 = extract<39:32>(v2805)
  t508 = extract<31:24>(v2805)
  t509 = extract<23:16>(v2805)
  t510 = extract<15:8>(v2805)
  t511 = extract<63:56>(v2831)
  t512 = extract<55:48>(v2831)
  t513 = extract<47:40>(v2831)
  t514 = extract<39:32>(v2831)
  t515 = extract<31:24>(v2831)
  t516 = extract<23:16>(v2831)
  t517 = extract<15:8>(v2831)
  t518 = extract<63:56>(v2947)
  t519 = extract<55:48>(v2947)
  t520 = extract<47:40>(v2947)
  t521 = extract<39:32>(v2947)
  t522 = extract<31:24>(v2947)
  t523 = extract<23:16>(v2947)
  t524 = extract<15:8>(v2947)
  t525 = extract<63:56>(v2980)
  t526 = extract<55:48>(v2980)
  t527 = extract<47:40>(v2980)
  t528 = extract<39:32>(v2980)
  t529 = extract<31:24>(v2980)
  t530 = extract<23:16>(v2980)
  t531 = extract<15:8>(v2980)
  t532 = extract<63:56>(v2993)
  t533 = extract<55:48>(v2993)
  t534 = extract<47:40>(v2993)
  t535 = extract<39:32>(v2993)
  t536 = extract<31:24>(v2993)
  t537 = extract<23:16>(v2993)
  t538 = extract<15:8>(v2993)
  t539 = extract<63:56>(v3006)
  t540 = extract<55:48>(v3006)
  t541 = extract<47:40>(v3006)
  t542 = extract<39:32>(v3006)
  t543 = extract<31:24>(v3006)
  t544 = extract<23:16>(v3006)
  t545 = extract<15:8>(v3006)
  t546 = extract<63:56>(v3032)
  t547 = extract<55:48>(v3032)
  t548 = extract<47:40>(v3032)
  t549 = extract<39:32>(v3032)
  t550 = extract<31:24>(v3032)
  t551 = extract<23:16>(v3032)
  t552 = extract<15:8>(v3032)
  t553 = extract<63:56>(v3045)
  t554 = extract<55:48>(v3045)
  t555 = extract<47:40>(v3045)
  t556 = extract<39:32>(v3045)
  t557 = extract<31:24>(v3045)
  t558 = extract<23:16>(v3045)
  t559 = extract<15:8>(v3045)
  t560 = extract<63:56>(v3123)
  t561 = extract<55:48>(v3123)
  t562 = extract<47:40>(v3123)
  t563 = extract<39:32>(v3123)
  t564 = extract<31:24>(v3123)
  t565 = extract<23:16>(v3123)
  t566 = extract<15:8>(v3123)
  t567 = extract<63:56>(v3192)
  t568 = extract<55:48>(v3192)
  t569 = extract<47:40>(v3192)
  t570 = extract<39:32>(v3192)
  t571 = extract<31:24>(v3192)
  t572 = extract<23:16>(v3192)
  t573 = extract<15:8>(v3192)
  t574 = extract<31:0>(v2844)
  t575 = (v3803 & 0x1fffffff)
  t576 = extract<31:24>(v3806)
  t577 = extract<23:16>(v3806)
  t578 = extract<15:8>(v3806)
  t579 = extract<7:0>(v3806)
  t580 = extract<31:0>((v2844 + v3821))
  t581 = (v3823 & 0x1fffffff)
  t582 = extract<63:56>(v2844)
  t583 = extract<55:48>(v2844)
  t584 = extract<47:40>(v2844)
  t585 = extract<39:32>(v2844)
  t586 = extract<31:24>(v2844)
  t587 = extract<23:16>(v2844)
  t588 = extract<15:8>(v2844)
  t589 = extract<31:0>(v3849)
  t590 = extract<63:56>(v3849)
  t591 = extract<55:48>(v3849)
  t592 = extract<47:40>(v3849)
  t593 = extract<39:32>(v3849)
  t594 = extract<31:24>(v3849)
  t595 = extract<23:16>(v3849)
  t596 = extract<15:8>(v3849)
  t597 = (v3856 & 0x1fffffff)
  t598 = extract<31:24>(v3872)
  t599 = extract<23:16>(v3872)
  t600 = extract<15:8>(v3872)
  t601 = extract<7:0>(v3872)
  t602 = (v3826 - 0x258)
  t603 = extract<31:0>((v3902 + v3859))
  t604 = extract<63:56>(v3925)
  t605 = extract<55:48>(v3925)
  t606 = extract<47:40>(v3925)
  t607 = extract<39:32>(v3925)
  t608 = extract<31:24>(v3925)
  t609 = extract<23:16>(v3925)
  t610 = extract<15:8>(v3925)
  t611 = (v3904 & 0x1fffffff)
  t612 = ((((v3896 == 1) ? 0x1 : 0x0) & ((v3948 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3925))
  t613 = zext<?>(v3967)
  t614 = (extract<31:0>(v4455) + 0x188)
  t615 = (v5247 & 0x1fffffff)
  t616 = (v5258 - v3806)
  t617 = extract<31:0>(v5276)
  t618 = (v5278 + zext<?>(v5270))
  t619 = (v5281 & 0x1fffffff)
  t620 = (v5306 - v3872)
  t621 = extract<31:0>(v5324)
  t622 = (extract<7:0>(v5324) + zext<?>(v5318))
  t623 = zext<?>(v5337)
  t624 = extract<31:0>((v5245 + v5413))
  t625 = (v5415 & 0x1fffffff)
  t626 = (v5420 - 0x2e4)
  t627 = extract<31:0>((v5443 + v5276))
  t628 = (v5445 & 0x1fffffff)
  t629 = ((((v5437 == 1) ? 0x1 : 0x0) & ((v5471 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5482))
  t630 = zext<?>(v5492)
  t631 = extract<63:56>(v5574)
  t632 = extract<55:48>(v5574)
  t633 = extract<47:40>(v5574)
  t634 = extract<39:32>(v5574)
  t635 = extract<31:24>(v5574)
  t636 = extract<23:16>(v5574)
  t637 = extract<15:8>(v5574)
  t638 = extract<63:56>(v5593)
  t639 = extract<55:48>(v5593)
  t640 = extract<47:40>(v5593)
  t641 = extract<39:32>(v5593)
  t642 = extract<31:24>(v5593)
  t643 = extract<23:16>(v5593)
  t644 = extract<15:8>(v5593)
  t645 = extract<63:56>(v5608)
  t646 = extract<55:48>(v5608)
  t647 = extract<47:40>(v5608)
  t648 = extract<39:32>(v5608)
  t649 = extract<31:24>(v5608)
  t650 = extract<23:16>(v5608)
  t651 = extract<15:8>(v5608)
  t652 = extract<31:0>((0x130 + v5623))
  t653 = (v5625 & 0x1fffffff)
  t654 = (v5630 - v3806)
  t655 = extract<31:0>(v5448)
  t656 = (v5646 + zext<?>(v5640))
  t657 = (v5649 & 0x1fffffff)
  t658 = (v5674 - v3872)
  t659 = extract<31:0>(v5692)
  t660 = (extract<7:0>(v5692) + zext<?>(v5686))
  t661 = zext<?>(v5705)
  t662 = extract<63:56>(v5734)
  t663 = extract<55:48>(v5734)
  t664 = extract<47:40>(v5734)
  t665 = extract<39:32>(v5734)
  t666 = extract<31:24>(v5734)
  t667 = extract<23:16>(v5734)
  t668 = extract<15:8>(v5734)
  t669 = extract<31:0>((v5623 + v5753))
  t670 = (v5755 & 0x1fffffff)
  t671 = (v5758 - 0x110)
  t672 = extract<31:0>((v5781 + v5448))
  t673 = (v5783 & 0x1fffffff)
  t674 = ((((v5775 == 1) ? 0x1 : 0x0) & ((v5807 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5692))
  t675 = zext<?>(v5826)
  t676 = extract<31:0>(v5859)
  t677 = (v5861 & 0x1fffffff)
  t678 = extract<31:24>(v5866)
  t679 = extract<23:16>(v5866)
  t680 = extract<15:8>(v5866)
  t681 = (v5895 & 0x1fffffff)
  t682 = extract<31:0>(v5916)
  t683 = extract<63:56>(v5916)
  t684 = extract<55:48>(v5916)
  t685 = extract<47:40>(v5916)
  t686 = extract<39:32>(v5916)
  t687 = extract<31:24>(v5916)
  t688 = extract<23:16>(v5916)
  t689 = extract<15:8>(v5916)
  t690 = (v5923 & 0x1fffffff)
  t691 = extract<31:24>(v5937)
  t692 = extract<23:16>(v5937)
  t693 = extract<15:8>(v5937)
  t694 = (v6014 & 0x1fffffff)
  t695 = extract<63:56>(v6053)
  t696 = extract<55:48>(v6053)
  t697 = extract<47:40>(v6053)
  t698 = extract<39:32>(v6053)
  t699 = extract<31:24>(v6053)
  t700 = extract<23:16>(v6053)
  t701 = extract<15:8>(v6053)
  t702 = extract<7:0>(v6060)
  t703 = zext<?>(v6164)
  t704 = (v6295 - v6304)
  t705 = ((v6326 == 0) ? 0x1 : 0x0)
  t706 = extract<31:0>(v6328)
  t707 = extract<31:0>(v6337)
  t708 = ((v6326 == 1) ? 0x1 : 0x0)
  t709 = extract<63:56>(v6302)
  t710 = extract<55:48>(v6302)
  t711 = extract<47:40>(v6302)
  t712 = extract<39:32>(v6302)
  t713 = extract<31:24>(v6302)
  t714 = extract<23:16>(v6302)
  t715 = extract<15:8>(v6302)
  t716 = (v6400 - v6418)
  t717 = extract<31:0>(v6457)
  t718 = (v6531 - v6538)
  t719 = ((v6553 == 0) ? 0x1 : 0x0)
  t720 = extract<31:0>(v6555)
  t721 = ((v6553 == 1) ? 0x1 : 0x0)
  t722 = extract<31:0>(v6566)
  t723 = (((v6440 == 1) ? 0x1 : 0x0) & ((v6326 == 1) ? 0x1 : 0x0))
  t724 = zext<?>(v6575)
  t725 = (v6576 & extract<31:0>(v6566))
  t726 = extract<63:56>(v6580)
  t727 = extract<55:48>(v6580)
  t728 = extract<47:40>(v6580)
  t729 = extract<39:32>(v6580)
  t730 = extract<31:24>(v6579)
  t731 = extract<23:16>(v6579)
  t732 = extract<15:8>(v6579)
  t733 = extract<63:56>(v6662)
  t734 = extract<55:48>(v6662)
  t735 = extract<47:40>(v6662)
  t736 = extract<39:32>(v6662)
  t737 = extract<31:24>(v6662)
  t738 = extract<23:16>(v6662)
  t739 = extract<15:8>(v6662)
  t740 = extract<31:0>((0x10 + v5859))
  t741 = (v6681 & 0x1fffffff)
  t742 = (v6686 - 0x10)
  t743 = (extract<31:0>(v6711) + extract<31:0>(v6709))
  t744 = (v6713 & 0x1fffffff)
  t745 = ((((v6703 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6143))
  t746 = zext<?>(v6762)
  t747 = extract<63:56>(v6857)
  t748 = extract<55:48>(v6857)
  t749 = extract<47:40>(v6857)
  t750 = extract<39:32>(v6857)
  t751 = extract<31:24>(v6857)
  t752 = extract<23:16>(v6857)
  t753 = extract<15:8>(v6857)
  t754 = extract<31:0>((0x120 + v6636))
  t755 = (v6872 & 0x1fffffff)
  t756 = (v6879 - v3806)
  t757 = extract<31:0>(v6897)
  t758 = (v6899 + zext<?>(v6891))
  t759 = (v6902 & 0x1fffffff)
  t760 = (v6927 - v3872)
  t761 = extract<31:0>(v6945)
  t762 = (extract<7:0>(v6945) + zext<?>(v6939))
  t763 = zext<?>(v6958)
  t764 = extract<63:56>(v6976)
  t765 = extract<55:48>(v6976)
  t766 = extract<47:40>(v6976)
  t767 = extract<39:32>(v6976)
  t768 = extract<31:24>(v6976)
  t769 = extract<23:16>(v6976)
  t770 = extract<15:8>(v6976)
  t771 = extract<63:56>(v7062)
  t772 = extract<55:48>(v7062)
  t773 = extract<47:40>(v7062)
  t774 = extract<39:32>(v7062)
  t775 = extract<31:24>(v7062)
  t776 = extract<23:16>(v7062)
  t777 = extract<15:8>(v7062)
  t778 = extract<63:56>(v7077)
  t779 = extract<55:48>(v7077)
  t780 = extract<47:40>(v7077)
  t781 = extract<39:32>(v7077)
  t782 = extract<31:24>(v7077)
  t783 = extract<23:16>(v7077)
  t784 = extract<15:8>(v7077)
  t785 = extract<31:0>((0x250 + v6875))
  t786 = (v7094 & 0x1fffffff)
  t787 = (v7099 - v3806)
  t788 = (v7115 + zext<?>(v7109))
  t789 = (v7118 & 0x1fffffff)
  t790 = (v7143 - v3872)
  t791 = (extract<7:0>(v6945) + zext<?>(v7155))
  t792 = zext<?>(v7172)
  t793 = extract<63:56>(v7231)
  t794 = extract<55:48>(v7231)
  t795 = extract<47:40>(v7231)
  t796 = extract<39:32>(v7231)
  t797 = extract<31:24>(v7231)
  t798 = extract<23:16>(v7231)
  t799 = extract<15:8>(v7231)
  t800 = extract<31:0>((0x18 + v5859))
  t801 = (v7248 & 0x1fffffff)
  t802 = (v7251 - v5866)
  t803 = (extract<31:0>(v7269) + zext<?>(v7261))
  t804 = (v7271 & 0x1fffffff)
  t805 = (v7296 - v5937)
  t806 = (extract<7:0>(v7342) + zext<?>(v7306))
  t807 = zext<?>(v7358)
  t808 = extract<63:56>(v7420)
  t809 = extract<55:48>(v7420)
  t810 = extract<47:40>(v7420)
  t811 = extract<39:32>(v7420)
  t812 = extract<31:24>(v7420)
  t813 = extract<23:16>(v7420)
  t814 = extract<15:8>(v7420)
  t815 = (0x1 & v6579)
  t816 = extract<63:56>(v8098)
  t817 = extract<55:48>(v8098)
  t818 = extract<47:40>(v8098)
  t819 = extract<39:32>(v8098)
  t820 = extract<31:24>(v8097)
  t821 = extract<23:16>(v8097)
  t822 = extract<15:8>(v8097)
  t823 = (v8254 - v8261)
  t824 = extract<31:0>(v8278)
  t825 = ((v8276 == 1) ? 0x1 : 0x0)
  t826 = (v8280 & 0x1)
  t827 = (v8351 - v8358)
  t828 = (v8441 - v8448)
  t829 = ((v8456 == 1) ? 0x1 : 0x0)
  t830 = extract<31:0>(v8460)
  t831 = extract<31:0>(v8377)
  t832 = (v8469 & extract<31:0>(v8460))
  t833 = (v8472 & v8343)
  t834 = extract<63:56>(v8481)
  t835 = extract<55:48>(v8481)
  t836 = extract<47:40>(v8481)
  t837 = extract<39:32>(v8481)
  t838 = extract<31:24>(v8480)
  t839 = extract<23:16>(v8480)
  t840 = extract<15:8>(v8480)
  t841 = extract<63:56>(v8550)
  t842 = extract<55:48>(v8550)
  t843 = extract<47:40>(v8550)
  t844 = extract<39:32>(v8550)
  t845 = extract<31:24>(v8550)
  t846 = extract<23:16>(v8550)
  t847 = extract<15:8>(v8550)
  t848 = extract<63:56>(v8698)
  t849 = extract<55:48>(v8698)
  t850 = extract<47:40>(v8698)
  t851 = extract<39:32>(v8698)
  t852 = extract<31:24>(v8698)
  t853 = extract<23:16>(v8698)
  t854 = extract<15:8>(v8698)
  t855 = extract<63:56>(v9204)
  t856 = extract<55:48>(v9204)
  t857 = extract<47:40>(v9204)
  t858 = extract<39:32>(v9204)
  t859 = extract<31:24>(v9204)
  t860 = extract<23:16>(v9204)
  t861 = extract<15:8>(v9204)
  t862 = (extract<31:0>(v9465) + 0x248)
  t863 = (v9467 & 0x1fffffff)
  t864 = (v9478 - v3806)
  t865 = (extract<31:0>(v9494) + zext<?>(v9488))
  t866 = (0x1fffffff & v9496)
  t867 = (v9505 - v3872)
  t868 = (extract<7:0>(v9535) + zext<?>(v9529))
  t869 = zext<?>(v9554)
  t870 = extract<63:56>(v9705)
  t871 = extract<55:48>(v9705)
  t872 = extract<47:40>(v9705)
  t873 = extract<39:32>(v9705)
  t874 = extract<31:24>(v9705)
  t875 = extract<23:16>(v9705)
  t876 = extract<15:8>(v9705)
  t877 = extract<63:56>(v9408)
  t878 = extract<55:48>(v9408)
  t879 = extract<47:40>(v9408)
  t880 = extract<39:32>(v9408)
  t881 = extract<31:24>(v9408)
  t882 = extract<23:16>(v9408)
  t883 = extract<15:8>(v9408)
  t884 = extract<63:56>(v9635)
  t885 = extract<55:48>(v9635)
  t886 = extract<47:40>(v9635)
  t887 = extract<39:32>(v9635)
  t888 = extract<31:24>(v9635)
  t889 = extract<23:16>(v9635)
  t890 = extract<15:8>(v9635)
  t891 = extract<63:56>(v9980)
  t892 = extract<55:48>(v9980)
  t893 = extract<47:40>(v9980)
  t894 = extract<39:32>(v9980)
  t895 = extract<31:24>(v9980)
  t896 = extract<23:16>(v9980)
  t897 = extract<15:8>(v9980)
  t898 = extract<63:56>(v10010)
  t899 = extract<55:48>(v10010)
  t900 = extract<47:40>(v10010)
  t901 = extract<39:32>(v10010)
  t902 = extract<31:24>(v10010)
  t903 = extract<23:16>(v10010)
  t904 = extract<15:8>(v10010)
  t905 = (extract<31:0>(v10087) | extract<31:0>(v6555))
  t906 = (v10089 | v10097)
  t907 = extract<63:56>(v10162)
  t908 = extract<55:48>(v10162)
  t909 = extract<47:40>(v10162)
  t910 = extract<39:32>(v10162)
  t911 = extract<31:24>(v10162)
  t912 = extract<23:16>(v10162)
  t913 = extract<15:8>(v10162)
  t914 = extract<63:56>(v10067)
  t915 = extract<55:48>(v10067)
  t916 = extract<47:40>(v10067)
  t917 = extract<39:32>(v10067)
  t918 = extract<31:24>(v10067)
  t919 = extract<23:16>(v10067)
  t920 = extract<15:8>(v10067)
  t921 = extract<63:56>(v10382)
  t922 = extract<55:48>(v10382)
  t923 = extract<47:40>(v10382)
  t924 = extract<39:32>(v10382)
  t925 = extract<31:24>(v10382)
  t926 = extract<23:16>(v10382)
  t927 = extract<15:8>(v10382)
  t928 = extract<63:56>(v10417)
  t929 = extract<55:48>(v10417)
  t930 = extract<47:40>(v10417)
  t931 = extract<39:32>(v10417)
  t932 = extract<31:24>(v10417)
  t933 = extract<23:16>(v10417)
  t934 = extract<15:8>(v10417)
  t935 = extract<63:56>(v10432)
  t936 = extract<55:48>(v10432)
  t937 = extract<47:40>(v10432)
  t938 = extract<39:32>(v10432)
  t939 = extract<31:24>(v10432)
  t940 = extract<23:16>(v10432)
  t941 = extract<15:8>(v10432)
  t942 = extract<63:56>(v10469)
  t943 = extract<55:48>(v10469)
  t944 = extract<47:40>(v10469)
  t945 = extract<39:32>(v10469)
  t946 = extract<31:24>(v10469)
  t947 = extract<23:16>(v10469)
  t948 = extract<15:8>(v10469)
  t949 = extract<63:56>(v10560)
  t950 = extract<55:48>(v10560)
  t951 = extract<47:40>(v10560)
  t952 = extract<39:32>(v10560)
  t953 = extract<31:24>(v10560)
  t954 = extract<23:16>(v10560)
  t955 = extract<15:8>(v10560)
  t956 = (extract<31:0>(v10769) & extract<31:0>(v8278))
  t957 = (v10781 & 0x1)
  t958 = (v10771 & v10784)
  t959 = (0x1 & extract<31:0>(v6566))
  t960 = (extract<31:0>(v10869) & extract<31:0>(v6337))
  t961 = (v10871 & v10861)
  t962 = extract<63:56>(v11035)
  t963 = extract<55:48>(v11035)
  t964 = extract<47:40>(v11035)
  t965 = extract<39:32>(v11035)
  t966 = extract<31:24>(v11035)
  t967 = extract<23:16>(v11035)
  t968 = extract<15:8>(v11035)
  t969 = extract<63:56>(v11136)
  t970 = extract<55:48>(v11136)
  t971 = extract<47:40>(v11136)
  t972 = extract<39:32>(v11136)
  t973 = extract<31:24>(v11136)
  t974 = extract<23:16>(v11136)
  t975 = extract<15:8>(v11136)
  t976 = extract<63:56>(v11515)
  t977 = extract<55:48>(v11515)
  t978 = extract<47:40>(v11515)
  t979 = extract<39:32>(v11515)
  t980 = extract<31:24>(v11515)
  t981 = extract<23:16>(v11515)
  t982 = extract<15:8>(v11515)
  t983 = extract<63:56>(v11519)
  t984 = extract<55:48>(v11519)
  t985 = extract<47:40>(v11519)
  t986 = extract<39:32>(v11519)
  t987 = extract<31:24>(v11519)
  t988 = extract<23:16>(v11519)
  t989 = extract<15:8>(v11519)
  t990 = extract<63:56>(v11539)
  t991 = extract<55:48>(v11539)
  t992 = extract<47:40>(v11539)
  t993 = extract<39:32>(v11539)
  t994 = extract<31:24>(v11539)
  t995 = extract<23:16>(v11539)
  t996 = extract<15:8>(v11539)
  t997 = extract<63:56>(v11529)
  t998 = extract<55:48>(v11529)
  t999 = extract<47:40>(v11529)
  t1000 = extract<39:32>(v11529)
  t1001 = extract<31:24>(v11529)
  t1002 = extract<23:16>(v11529)
  t1003 = extract<15:8>(v11529)
  t1004 = extract<63:56>(v11535)
  t1005 = extract<55:48>(v11535)
  t1006 = extract<47:40>(v11535)
  t1007 = extract<39:32>(v11535)
  t1008 = extract<31:24>(v11535)
  t1009 = extract<23:16>(v11535)
  t1010 = extract<15:8>(v11535)
  t1011 = extract<63:56>(v11493)
  t1012 = extract<55:48>(v11493)
  t1013 = extract<47:40>(v11493)
  t1014 = extract<39:32>(v11493)
  t1015 = extract<31:24>(v11493)
  t1016 = extract<23:16>(v11493)
  t1017 = extract<15:8>(v11493)
  t1018 = extract<63:56>(v11549)
  t1019 = extract<55:48>(v11549)
  t1020 = extract<47:40>(v11549)
  t1021 = extract<39:32>(v11549)
  t1022 = extract<31:24>(v11549)
  t1023 = extract<23:16>(v11549)
  t1024 = extract<15:8>(v11549)
  t1025 = extract<63:56>(v11527)
  t1026 = extract<55:48>(v11527)
  t1027 = extract<47:40>(v11527)
  t1028 = extract<39:32>(v11527)
  t1029 = extract<31:24>(v11527)
  t1030 = extract<23:16>(v11527)
  t1031 = extract<15:8>(v11527)
  t1032 = (v11848 - v11815)
  t1033 = extract<63:56>(v11815)
  t1034 = extract<55:48>(v11815)
  t1035 = extract<47:40>(v11815)
  t1036 = extract<39:32>(v11815)
  t1037 = extract<31:24>(v11815)
  t1038 = extract<23:16>(v11815)
  t1039 = extract<15:8>(v11815)
  t1040 = (v11803 - v11840)
  t1041 = extract<63:56>(v11499)
  t1042 = extract<55:48>(v11499)
  t1043 = extract<47:40>(v11499)
  t1044 = extract<39:32>(v11499)
  t1045 = extract<31:24>(v11499)
  t1046 = extract<23:16>(v11499)
  t1047 = extract<15:8>(v11499)
  t1048 = extract<7:0>(v11928)
  t1049 = (0x2 * extract<7:0>(v11928))
  t1050 = (0x3 * extract<7:0>(v11928))
  t1051 = (0x4 * extract<7:0>(v11928))
  t1052 = (0x5 * extract<7:0>(v11928))
  t1053 = (0x6 * extract<7:0>(v11928))
  t1054 = (0x7 * extract<7:0>(v11928))
  t1055 = (0x8 * extract<7:0>(v11928))
  t1056 = (0x9 * extract<7:0>(v11928))
  t1057 = (0xa * extract<7:0>(v11928))
  t1058 = (0xb * extract<7:0>(v11928))
  t1059 = (0xc * extract<7:0>(v11928))
  t1060 = (0xd * extract<7:0>(v11928))
  t1061 = (0xe * extract<7:0>(v11928))
  t1062 = (0xf * extract<7:0>(v11928))
  t1063 = (0x10 * extract<7:0>(v11928))
  t1064 = (0x11 * extract<7:0>(v11928))
  t1065 = (0x12 * extract<7:0>(v11928))
  t1066 = (0x13 * extract<7:0>(v11928))
  t1067 = (0x14 * extract<7:0>(v11928))
  t1068 = (0x15 * extract<7:0>(v11928))
  t1069 = (0x16 * extract<7:0>(v11928))
  t1070 = (0x17 * extract<7:0>(v11928))
  t1071 = (0x18 * extract<7:0>(v11928))
  t1072 = (0x19 * extract<7:0>(v11928))
  t1073 = (0x1a * extract<7:0>(v11928))
  t1074 = (0x1b * extract<7:0>(v11928))
  t1075 = (0x1c * extract<7:0>(v11928))
  t1076 = (0x1d * extract<7:0>(v11928))
  t1077 = (0x1e * extract<7:0>(v11928))
  t1078 = (0x1f * extract<7:0>(v11928))
  t1079 = (0x20 * extract<7:0>(v11928))
  t1080 = (0x21 * extract<7:0>(v11928))
  t1081 = (0x22 * extract<7:0>(v11928))
  t1082 = (0x23 * extract<7:0>(v11928))
  t1083 = (0x24 * extract<7:0>(v11928))
  t1084 = (0x25 * extract<7:0>(v11928))
  t1085 = (0x26 * extract<7:0>(v11928))
  t1086 = (0x27 * extract<7:0>(v11928))
  t1087 = (0x28 * extract<7:0>(v11928))
  t1088 = (0x29 * extract<7:0>(v11928))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180058c13: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18042f9f1: mov rbp, rsp
    rbp = v2770;

    // 0x18042f9fb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18042fa06: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18042fa12: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18042fa1e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18042fa2a: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x18042fa32: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18042fa72: mov rdi, rdx
    rdi = v2904;

    // 0x18042fa80: sub rcx, r15
    rcx = t1;

    // 0x18042fa83: sub rcx, rax
    rcx = t2;

    // 0x18042fa90: add rdx, rcx
    rdx = t3;

    // 0x18042fa93: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18042faa2: imul rdx, rdi
    rdx = v2939;

    // 0x18042faa6: add rax, r15
    rax = t4;

    // 0x18042faa9: add rax, rdx
    rax = t5;

    // 0x18042faac: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18042fabb: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18042faca: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18042fae8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18042faf7: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18042fb06: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18042fb5c: sub rdx, r15
    rdx = t6;

    // 0x18042fb63: sub rdx, rdi
    rdx = t7;

    // 0x18042fb70: mov r10, rax
    r10 = v3099;

    // 0x18042fb73: xor r10, r8
    r10 = v3150;

    // 0x18042fb7a: mov rcx, r10
    rcx = v3161;

    // 0x18042fb81: mov rsi, r10
    rsi = v3161;

    // 0x18042fb95: add r9, rdx
    r9 = t8;

    // 0x18042fbad: mov r10, rax
    r10 = v3099;

    // 0x18042fbb0: xor r10, r8
    r10 = v3222;

    // 0x18042fbb7: mov rcx, r10
    rcx = v3233;

    // 0x18042fbbe: mov rdx, r10
    rdx = v3233;

    // 0x18042fbc5: shr rdx, cl
    rdx = v3248;

    // 0x18042fbdc: mov r10, rax
    r10 = v3099;

    // 0x18042fbdf: xor r10, r8
    r10 = v3280;

    // 0x18042fbe6: mov rcx, r10
    rcx = v3291;

    // 0x18042fbed: mov r11, r10
    r11 = v3291;

    // 0x18042fc28: mov r10, rax
    r10 = v3099;

    // 0x18042fc2b: xor r10, r8
    r10 = v3363;

    // 0x18042fc32: mov rcx, r10
    rcx = v3374;

    // 0x18042fc39: mov r11, r10
    r11 = v3374;

    // 0x18042fc60: mov rdx, rax
    rdx = v3099;

    // 0x18042fc67: mov r14, rdx
    r14 = v3441;

    // 0x18042fc71: mov r8, rax
    r8 = v3099;

    // 0x18042fd15: mov r10, rax
    r10 = v3099;

    // 0x18042fd49: imul r10, r9
    r10 = v3192;

    // 0x18042fd52: mov eax, r15d
    rax = t9;

    // 0x18042fd55: and eax, esi
    rax = t10;

    // 0x18042fd5f: lea r11d, [r15 + rcx]
    r11 = t11;

    // 0x18042fd63: and r11d, esi
    r11 = t12;

    // 0x18042fd66: mov r14, r15
    r14 = v2844;

    // 0x18042fd69: mov r9, r15
    r9 = v2844;

    // 0x18042fd70: shr r14, 0x1d
    r14 = t13;

    // 0x18042fd74: mov eax, r14d
    rax = t14;

    // 0x18042fd77: mov r15, r14
    r15 = v3849;

    // 0x18042fd7e: and eax, esi
    rax = t15;

    // 0x18042fd89: setb r14b
    r14 = t16;

    // 0x18042fd8d: lea ecx, [r14 + r15]
    rcx = t17;

    // 0x18042fd91: mov r15, rcx
    r15 = v3905;

    // 0x18042fd94: shl r15, 0x1d
    r15 = t18;

    // 0x18042fd98: or r11, r15
    r11 = t19;

    // 0x18042fd9b: mov rax, r9
    rax = v3836;

    // 0x18042fd9e: shr rax, 0x3a
    rax = t20;

    // 0x18042fdaf: sete cl
    rcx = t21;

    // 0x18042fdb2: and r14b, cl
    r14 = t22;

    // 0x18042fdb5: add r14b, al
    r14 = t23;

    // 0x18042fdb8: movzx ecx, r14b
    rcx = t24;

    // 0x18042fdbc: shl rcx, 0x3a
    rcx = t25;

    // 0x18042fdca: and r11, rax
    r11 = t26;

    // 0x18042fdd4: sub r11, rax
    r11 = t27;

    // 0x18042fdd7: add r11, rcx
    r11 = t28;

    // 0x18042fdf2: mov r12, rsi
    r12 = v4005;

    // 0x18042fdf5: xor r12, r15
    r12 = v4007;

    // 0x18042fdfc: mov rcx, r12
    rcx = v4029;

    // 0x18042fe03: mov r14, r12
    r14 = v4029;

    // 0x18042fe17: mov rax, rsi
    rax = v4005;

    // 0x18042fe1a: xor rax, r13
    rax = v4058;

    // 0x18042fe21: mov rcx, rax
    rcx = v4069;

    // 0x18042fe28: mov r9, rax
    r9 = v4069;

    // 0x18042fe43: mov r13, r9
    r13 = v4116;

    // 0x18042fe79: mov r9, rsi
    r9 = v4005;

    // 0x18042fe80: mov r14, rsi
    r14 = v4005;

    // 0x18042fe83: xor r14, rax
    r14 = v4177;

    // 0x18042fe8a: mov rcx, r14
    rcx = v4201;

    // 0x18042fe91: mov r15, r14
    r15 = v4201;

    // 0x18042fea5: mov rsi, r13
    rsi = v4127;

    // 0x18042fedf: mov r14, r9
    r14 = v4179;

    // 0x18042fee2: xor r14, rax
    r14 = v4309;

    // 0x18042fee9: mov rcx, r14
    rcx = v4320;

    // 0x18042fef0: mov r15, r14
    r15 = v4320;

    // 0x18042ff38: imul r11, r9
    r11 = v3997;

    // 0x18042ff3c: add r11, qword ptr [rbp - 0x40]
    r11 = t29;

    // 0x18042ff40: sub r11, r10
    r11 = t30;

    // 0x18042ff43: mov r12, qword ptr [rbp - 0x28]
    r12 = v2844;

    // 0x18042ff47: add rdi, r12
    rdi = t31;

    // 0x18042ff4a: add rdi, r10
    rdi = t32;

    // 0x18042ff4d: imul r11, qword ptr [rbp - 0x58]
    r11 = v4447;

    // 0x18042ff52: add rdi, r11
    rdi = t33;

    // 0x18042ff74: mov rdi, rcx
    rdi = v4487;

    // 0x18042ff77: mov r10, rcx
    r10 = v4487;

    // 0x18042ff97: mov r9, rdi
    r9 = v4554;

    // 0x18042ffa1: mov r9, r10
    r9 = v4504;

    // 0x18042ffea: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3099;

    // 0x18042fff1: mov rax, rdi
    rax = v4669;

    // 0x18042fff4: xor rax, r10
    rax = v4667;

    // 0x18042fffb: mov rcx, rax
    rcx = v4680;

    // 0x180430002: mov r9, rax
    r9 = v4680;

    // 0x180430019: mov r14, rdi
    r14 = v4669;

    // 0x18043001c: mov r11, rdi
    r11 = v4669;

    // 0x18043001f: xor r14, rax
    r14 = v4716;

    // 0x180430026: mov rcx, r14
    rcx = v4729;

    // 0x18043002d: mov rdi, r14
    rdi = v4729;

    // 0x18043004f: mov r10, r11
    r10 = v4720;

    // 0x180430052: xor r10, rax
    r10 = v4780;

    // 0x180430059: mov rcx, r10
    rcx = v4791;

    // 0x180430060: mov r14, r10
    r14 = v4791;

    // 0x18043009b: mov r10, r11
    r10 = v4720;

    // 0x18043009e: xor r10, rax
    r10 = v4863;

    // 0x1804300a5: mov rcx, r10
    rcx = v4874;

    // 0x1804300ac: mov r14, r10
    r14 = v4874;

    // 0x1804300d4: mov rcx, r15
    rcx = v4930;

    // 0x1804300d7: mov r10, rsi
    r10 = v4660;

    // 0x180430124: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3463;

    // 0x180430176: mov r11, qword ptr [rbp - 0x88]
    r11 = v3784;

    // 0x18043017d: mov rdx, r11
    rdx = v5211;

    // 0x180430183: imul rdx, rcx
    rdx = v4936;

    // 0x18043018e: mov rbx, r12
    rbx = v4455;

    // 0x180430191: add r12d, 0x188
    r12 = t34;

    // 0x18043019e: and r12d, r9d
    r12 = t35;

    // 0x1804301a1: mov r13d, dword ptr [rbp - 0x18]
    r13 = t10;

    // 0x1804301a8: mov r8, qword ptr [rbp - 0x38]
    r8 = v3849;

    // 0x1804301ac: mov eax, r8d
    rax = t36;

    // 0x1804301af: adc eax, 0
    rax = t37;

    // 0x1804301b2: mov esi, eax
    rsi = t37;

    // 0x1804301b4: shl rax, 0x1d
    rax = t38;

    // 0x1804301b8: or r12, rax
    r12 = t39;

    // 0x1804301bb: and esi, r9d
    rsi = t40;

    // 0x1804301be: mov r14d, dword ptr [rbp - 0x14]
    r14 = t15;

    // 0x1804301c5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3925;

    // 0x1804301cc: mov eax, edi
    rax = t41;

    // 0x1804301ce: adc al, 0
    rax = t42;

    // 0x1804301d0: movzx eax, al
    rax = t43;

    // 0x1804301d3: shl rax, 0x3a
    rax = t44;

    // 0x1804301e1: and r12, rsi
    r12 = t45;

    // 0x1804301e4: sub r12, r15
    r12 = t46;

    // 0x1804301e7: add r12, rax
    r12 = t47;

    // 0x1804301ea: mov r9, qword ptr [rbp - 0x30]
    r9 = v4417;

    // 0x1804301ee: imul r12, r9
    r12 = v5365;

    // 0x1804301f2: add r12, rcx
    r12 = t48;

    // 0x1804301f5: sub r12, rdx
    r12 = t49;

    // 0x1804301f8: mov r10, qword ptr [rbp - 0x58]
    r10 = v2904;

    // 0x1804301fc: imul r12, r10
    r12 = v5387;

    // 0x180430200: mov rcx, r15
    rcx = v4930;

    // 0x180430212: lea r15d, [rbx + rax]
    r15 = t50;

    // 0x18043021b: and r15d, edx
    r15 = t51;

    // 0x180430223: setb dl
    rdx = t52;

    // 0x180430226: lea eax, [rdx + r8]
    rax = t53;

    // 0x18043022a: mov rbx, r8
    rbx = v5276;

    // 0x18043022d: mov rsi, rax
    rsi = v5446;

    // 0x180430230: shl rsi, 0x1d
    rsi = t54;

    // 0x180430234: or r15, rsi
    r15 = t55;

    // 0x18043023c: sete al
    rax = t56;

    // 0x18043023f: and dl, al
    rdx = t57;

    // 0x180430241: mov r8, rdi
    r8 = v5324;

    // 0x180430244: add dl, r8b
    rdx = t58;

    // 0x180430247: movzx eax, dl
    rax = t59;

    // 0x18043024a: shl rax, 0x3a
    rax = t60;

    // 0x180430258: and r15, rdx
    r15 = t61;

    // 0x180430262: sub r15, rdi
    r15 = t62;

    // 0x180430265: add r15, rax
    r15 = t63;

    // 0x180430268: imul r15, r9
    r15 = v5522;

    // 0x18043026c: add r15, rcx
    r15 = t64;

    // 0x180430284: mov rax, qword ptr [rbp - 0x48]
    rax = v3123;

    // 0x180430288: sub rax, rcx
    rax = t65;

    // 0x180430295: add rcx, rax
    rcx = t66;

    // 0x18043029f: imul r15, r10
    r15 = v5534;

    // 0x1804302aa: imul r11, rcx
    r11 = v5574;

    // 0x1804302b5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2844;

    // 0x1804302b9: lea ecx, [rsi + 0x130]
    rcx = t67;

    // 0x1804302c5: and ecx, r9d
    rcx = t68;

    // 0x1804302cb: mov eax, ebx
    rax = t69;

    // 0x1804302cd: adc eax, 0
    rax = t70;

    // 0x1804302d0: mov edx, eax
    rdx = t70;

    // 0x1804302d2: shl rax, 0x1d
    rax = t71;

    // 0x1804302d6: or rcx, rax
    rcx = t72;

    // 0x1804302d9: and edx, r9d
    rdx = t73;

    // 0x1804302e5: mov rdx, r8
    rdx = v5482;

    // 0x1804302e8: mov eax, edx
    rax = t74;

    // 0x1804302ea: adc al, 0
    rax = t75;

    // 0x1804302ec: movzx eax, al
    rax = t76;

    // 0x1804302ef: shl rax, 0x3a
    rax = t77;

    // 0x1804302fd: and rcx, r9
    rcx = t78;

    // 0x180430300: or rcx, rax
    rcx = t79;

    // 0x180430303: mov rax, rcx
    rax = v5725;

    // 0x180430306: sub rax, rdi
    rax = t80;

    // 0x180430315: lea r8d, [rsi + rax]
    r8 = t81;

    // 0x180430319: and r8d, r10d
    r8 = t82;

    // 0x180430321: setb dil
    rdi = t83;

    // 0x180430325: lea eax, [rdi + rbx]
    rax = t84;

    // 0x180430328: mov r10, rax
    r10 = v5784;

    // 0x18043032b: shl r10, 0x1d
    r10 = t85;

    // 0x18043032f: or r8, r10
    r8 = t86;

    // 0x180430337: sete al
    rax = t87;

    // 0x18043033a: and dil, al
    rdi = t88;

    // 0x18043033d: add dil, dl
    rdi = t89;

    // 0x180430340: movzx eax, dil
    rax = t90;

    // 0x180430344: shl rax, 0x3a
    rax = t91;

    // 0x180430348: and r8, r9
    r8 = t92;

    // 0x18043034b: or r8, rax
    r8 = t93;

    // 0x18043034e: sub r8, rcx
    r8 = t94;

    // 0x180430351: mov r11, qword ptr [rbp - 0x128]
    r11 = v3032;

    // 0x180430358: mov eax, r11d
    rax = t95;

    // 0x180430360: and eax, edx
    rax = t96;

    // 0x180430362: mov r10d, eax
    r10 = t96;

    // 0x180430368: mov r9, qword ptr [rbp - 0x40]
    r9 = v4487;

    // 0x180430371: mov r15d, r11d
    r15 = t97;

    // 0x180430374: sub r15d, r9d
    r15 = t97;

    // 0x180430377: and r15d, edx
    r15 = t98;

    // 0x18043037a: mov rdi, r11
    rdi = v5859;

    // 0x18043037d: shr rdi, 0x1d
    rdi = t99;

    // 0x180430381: mov ecx, edi
    rcx = t100;

    // 0x180430387: and ecx, edx
    rcx = t101;

    // 0x180430389: mov ebx, ecx
    rbx = t101;

    // 0x180430391: mov r14, r9
    r14 = v5883;

    // 0x1804303b4: lea r13d, [rdx + rdi]
    r13 = t102;

    // 0x1804303b8: mov esi, r13d
    rsi = t102;

    // 0x1804303bb: shl r13, 0x1d
    r13 = t103;

    // 0x1804303bf: or r15, r13
    r15 = t104;

    // 0x1804303ca: and esi, eax
    rsi = t105;

    // 0x1804303cc: mov rax, r11
    rax = v5859;

    // 0x1804303cf: shr rax, 0x3a
    rax = t106;

    // 0x1804303d3: mov rdi, rax
    rdi = v6053;

    // 0x1804303e5: sete r13b
    r13 = t107;

    // 0x1804303f1: seta sil
    rsi = t108;

    // 0x180430406: add cl, dil
    rcx = t109;

    // 0x180430409: mov r9, rax
    r9 = v6053;

    // 0x180430413: sub cl, r10b
    rcx = t109;

    // 0x180430416: movzx eax, cl
    rax = t110;

    // 0x180430419: shl rax, 0x3a
    rax = t111;

    // 0x180430427: and r15, rbx
    r15 = t112;

    // 0x18043042a: or r15, rax
    r15 = t113;

    // 0x180430437: mov rdx, r15
    rdx = v6184;

    // 0x18043043a: xor rdx, rax
    rdx = t114;

    // 0x18043043d: imul rdx, rax
    rdx = t115;

    // 0x180430441: mov rcx, rdx
    rcx = v6202;

    // 0x180430444: shr rcx, 0x3c
    rcx = t116;

    // 0x180430448: mov rsi, rdx
    rsi = v6202;

    // 0x18043044b: shr rsi, 0x20
    rsi = t117;

    // 0x18043044f: shr rsi, cl
    rsi = t118;

    // 0x180430452: xor rsi, rdx
    rsi = t119;

    // 0x180430455: imul rsi, rax
    rsi = t120;

    // 0x180430459: mov rdi, rsi
    rdi = v6238;

    // 0x180430466: mov rdx, r15
    rdx = v6184;

    // 0x180430469: xor rdx, rax
    rdx = t121;

    // 0x18043046c: imul rdx, rax
    rdx = t122;

    // 0x180430470: mov rcx, rdx
    rcx = v6255;

    // 0x180430473: shr rcx, 0x3c
    rcx = t123;

    // 0x180430477: mov rsi, rdx
    rsi = v6255;

    // 0x18043047a: shr rsi, 0x20
    rsi = t124;

    // 0x18043047e: shr rsi, cl
    rsi = t125;

    // 0x180430481: xor rsi, rdx
    rsi = t126;

    // 0x180430484: imul rsi, rax
    rsi = t127;

    // 0x180430488: xor rsi, rdi
    rsi = t128;

    // 0x18043048b: mov r10, rdi
    r10 = v6242;

    // 0x18043049f: setne dl
    rdx = t129;

    // 0x1804304a8: sete cl
    rcx = t130;

    // 0x1804304ab: mov edi, ecx
    rdi = t131;

    // 0x1804304bd: mov rdx, r15
    rdx = v6184;

    // 0x1804304c0: xor rdx, rax
    rdx = t132;

    // 0x1804304c3: imul rdx, rax
    rdx = t133;

    // 0x1804304c7: mov rcx, rdx
    rcx = v6360;

    // 0x1804304ca: shr rcx, 0x3c
    rcx = t134;

    // 0x1804304ce: mov rsi, rdx
    rsi = v6360;

    // 0x1804304d1: shr rsi, 0x20
    rsi = t135;

    // 0x1804304d5: shr rsi, cl
    rsi = t136;

    // 0x1804304d8: xor rsi, rdx
    rsi = t137;

    // 0x1804304db: imul rsi, rax
    rsi = t138;

    // 0x1804304df: xor rsi, r10
    rsi = t139;

    // 0x1804304f7: setne dl
    rdx = t140;

    // 0x1804304fe: sete cl
    rcx = t141;

    // 0x180430501: mov r14, rcx
    r14 = v6455;

    // 0x180430515: mov rdx, r15
    rdx = v6184;

    // 0x180430518: xor rdx, rax
    rdx = t142;

    // 0x18043051b: imul rdx, rax
    rdx = t143;

    // 0x18043051f: mov rcx, rdx
    rcx = v6481;

    // 0x180430522: shr rcx, 0x3c
    rcx = t144;

    // 0x180430526: mov rsi, rdx
    rsi = v6481;

    // 0x180430529: shr rsi, 0x20
    rsi = t145;

    // 0x18043052d: shr rsi, cl
    rsi = t146;

    // 0x180430530: xor rsi, rdx
    rsi = t147;

    // 0x180430533: imul rsi, rax
    rsi = t148;

    // 0x180430537: mov eax, r14d
    rax = t149;

    // 0x18043053a: and al, dil
    rax = t150;

    // 0x18043053d: xor rsi, r10
    rsi = t151;

    // 0x18043054f: setne dl
    rdx = t152;

    // 0x18043055d: sete cl
    rcx = t153;

    // 0x180430566: movzx eax, al
    rax = t154;

    // 0x180430569: and eax, ecx
    rax = t155;

    // 0x18043056b: imul r8, rax
    r8 = t156;

    // 0x18043056f: mov r14, rax
    r14 = v6580;

    // 0x180430579: add r8, qword ptr [rbp - 0x98]
    r8 = t157;

    // 0x180430580: imul r8, qword ptr [rbp - 0x30]
    r8 = v6604;

    // 0x180430585: mov rax, qword ptr [rbp - 0xa8]
    rax = v5574;

    // 0x18043058c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5608;

    // 0x180430593: sub rax, rcx
    rax = t158;

    // 0x180430596: add rax, r8
    rax = t159;

    // 0x180430599: mov r8, qword ptr [rbp - 0x28]
    r8 = v2844;

    // 0x18043059d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5544;

    // 0x1804305a1: add rdx, r8
    rdx = t160;

    // 0x1804305a4: add rdx, rcx
    rdx = t161;

    // 0x1804305a7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2904;

    // 0x1804305ab: imul rax, rdi
    rax = v6628;

    // 0x1804305af: add rdx, rax
    rdx = t162;

    // 0x1804305b6: lea ecx, [r11 + 0x10]
    rcx = t163;

    // 0x1804305bf: and ecx, eax
    rcx = t164;

    // 0x1804305c6: setb al
    rax = t165;

    // 0x1804305c9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5916;

    // 0x1804305cd: add edx, eax
    rdx = t166;

    // 0x1804305cf: mov rsi, rdx
    rsi = v6714;

    // 0x1804305d2: shl rsi, 0x1d
    rsi = t167;

    // 0x1804305d6: or rcx, rsi
    rcx = t168;

    // 0x1804305df: sete dl
    rdx = t169;

    // 0x1804305e2: and al, dl
    rax = t170;

    // 0x1804305e4: add al, r9b
    rax = t171;

    // 0x1804305e7: movzx eax, al
    rax = t172;

    // 0x1804305ea: shl rax, 0x3a
    rax = t173;

    // 0x1804305ee: mov r10, rbx
    r10 = v6175;

    // 0x1804305f1: and rcx, rbx
    rcx = t174;

    // 0x1804305f4: or rcx, rax
    rcx = t175;

    // 0x1804305fe: sub rdx, rcx
    rdx = t176;

    // 0x180430608: sub rcx, r13
    rcx = t177;

    // 0x18043060b: mov rax, qword ptr [rbp - 0x148]
    rax = v4393;

    // 0x180430622: or rax, qword ptr [rbp - 0xe0]
    rax = v4285;

    // 0x180430629: or rax, r14
    rax = v6591;

    // 0x18043062c: imul rdx, rax
    rdx = t178;

    // 0x180430630: add rdx, rcx
    rdx = t179;

    // 0x180430633: imul rdx, rdi
    rdx = v6849;

    // 0x18043063e: lea r14d, [r8 + 0x120]
    r14 = t180;

    // 0x180430645: mov rbx, r8
    rbx = v6636;

    // 0x18043064d: and r14d, edi
    r14 = t181;

    // 0x180430650: mov esi, dword ptr [rbp - 0x18]
    rsi = t10;

    // 0x180430656: mov r8, qword ptr [rbp - 0x38]
    r8 = v3849;

    // 0x18043065a: mov ecx, r8d
    rcx = t182;

    // 0x18043065d: adc ecx, 0
    rcx = t183;

    // 0x180430660: mov edx, ecx
    rdx = t183;

    // 0x180430662: shl rcx, 0x1d
    rcx = t184;

    // 0x180430666: or r14, rcx
    r14 = t185;

    // 0x180430669: and edx, edi
    rdx = t186;

    // 0x18043066b: mov edi, dword ptr [rbp - 0x14]
    rdi = t15;

    // 0x180430670: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3925;

    // 0x180430677: mov ecx, r9d
    rcx = t187;

    // 0x18043067a: adc cl, 0
    rcx = t188;

    // 0x18043067d: movzx ecx, cl
    rcx = t189;

    // 0x180430680: shl rcx, 0x3a
    rcx = t190;

    // 0x180430684: and r14, r10
    r14 = t191;

    // 0x180430687: or r14, rcx
    r14 = t192;

    // 0x180430691: mov rcx, r14
    rcx = v6976;

    // 0x180430694: sub rcx, r13
    rcx = t193;

    // 0x18043069e: mov rdx, r10
    rdx = v7004;

    // 0x1804306a1: sub rdx, r14
    rdx = t194;

    // 0x1804306a4: imul rdx, rax
    rdx = t195;

    // 0x1804306a8: add rdx, rcx
    rdx = t196;

    // 0x1804306ab: mov r14, rdx
    r14 = v7020;

    // 0x1804306ae: mov rcx, r11
    rcx = v5859;

    // 0x1804306b1: sub rcx, r13
    rcx = t197;

    // 0x1804306b4: sub r10, r11
    r10 = t198;

    // 0x1804306b7: imul r10, rax
    r10 = t199;

    // 0x1804306bb: add r10, rcx
    r10 = t200;

    // 0x1804306be: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2904;

    // 0x1804306c2: imul r14, rcx
    r14 = v7028;

    // 0x1804306cd: imul r10, rcx
    r10 = v7052;

    // 0x1804306d8: mov r14, rcx
    r14 = v7060;

    // 0x1804306db: lea ecx, [rbx + 0x250]
    rcx = t201;

    // 0x1804306e7: and ecx, r10d
    rcx = t202;

    // 0x1804306ec: mov edx, r8d
    rdx = t203;

    // 0x1804306ef: adc edx, 0
    rdx = t204;

    // 0x1804306f2: mov esi, edx
    rsi = t204;

    // 0x1804306f4: shl rdx, 0x1d
    rdx = t205;

    // 0x1804306f8: or rcx, rdx
    rcx = t206;

    // 0x1804306fb: and esi, r10d
    rsi = t207;

    // 0x180430706: mov edx, r9d
    rdx = t208;

    // 0x180430709: adc dl, 0
    rdx = t209;

    // 0x18043070c: movzx edx, dl
    rdx = t210;

    // 0x18043070f: shl rdx, 0x3a
    rdx = t211;

    // 0x18043071d: and rcx, rsi
    rcx = t212;

    // 0x180430720: or rcx, rdx
    rcx = t213;

    // 0x18043072a: sub rdi, rcx
    rdi = t214;

    // 0x18043072d: imul rdi, rax
    rdi = t215;

    // 0x180430738: sub rcx, rdx
    rcx = t216;

    // 0x18043073b: add rdi, rcx
    rdi = t217;

    // 0x18043073e: imul rdi, r14
    rdi = v7223;

    // 0x180430742: mov rbx, r14
    rbx = v7092;

    // 0x18043074c: lea eax, [r11 + 0x18]
    rax = t218;

    // 0x180430750: and eax, r8d
    rax = t219;

    // 0x180430756: mov rcx, rax
    rcx = v7252;

    // 0x180430759: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5916;

    // 0x18043075d: adc edi, 0
    rdi = t220;

    // 0x180430760: mov eax, edi
    rax = t220;

    // 0x180430762: shl rdi, 0x1d
    rdi = t221;

    // 0x180430766: or rcx, rdi
    rcx = t222;

    // 0x180430769: and eax, r8d
    rax = t223;

    // 0x180430772: mov rax, qword ptr [rbp - 0x80]
    rax = v5226;

    // 0x18043077e: mov rax, qword ptr [rbp - 0xc0]
    rax = v5593;

    // 0x18043078f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6053;

    // 0x180430796: adc dl, 0
    rdx = t224;

    // 0x1804307a3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6662;

    // 0x1804307ab: movzx eax, dl
    rax = t225;

    // 0x1804307ae: shl rax, 0x3a
    rax = t226;

    // 0x1804307b2: and rcx, rsi
    rcx = t227;

    // 0x1804307b5: mov r8, rcx
    r8 = v7369;

    // 0x1804307c2: mov rsi, rdi
    rsi = v7356;

    // 0x1804307c5: mov r10, rdi
    r10 = v7356;

    // 0x1804307c8: xor rsi, rdx
    rsi = v7378;

    // 0x1804307cf: mov rcx, rsi
    rcx = v7391;

    // 0x1804307d6: mov r13, rsi
    r13 = v7391;

    // 0x1804307e0: or r8, rax
    r8 = t228;

    // 0x1804307f8: mov rsi, rdi
    rsi = v7356;

    // 0x1804307fb: xor rsi, rdx
    rsi = v7449;

    // 0x180430802: mov rcx, rsi
    rcx = v7460;

    // 0x180430809: mov rax, rsi
    rax = v7460;

    // 0x180430820: mov r8, rdi
    r8 = v7356;

    // 0x180430823: xor r8, rsi
    r8 = v7496;

    // 0x18043082a: mov rcx, r8
    rcx = v7507;

    // 0x180430831: mov r9, r8
    r9 = v7507;

    // 0x180430880: mov r9, rdi
    r9 = v7356;

    // 0x180430883: xor r9, r8
    r9 = v7604;

    // 0x18043088a: mov rcx, r9
    rcx = v7626;

    // 0x180430891: mov r12, r9
    r12 = v7626;

    // 0x1804308b2: mov rdi, rcx
    rdi = v7675;

    // 0x1804308c6: mov r9, r10
    r9 = v7382;

    // 0x1804308c9: xor r9, r8
    r9 = v7695;

    // 0x1804308d0: mov rcx, r9
    rcx = v7706;

    // 0x1804308d7: mov r12, r9
    r12 = v7706;

    // 0x180430915: imul rsi, rax
    rsi = v7560;

    // 0x18043092a: imul rdi, qword ptr [rbp - 0x88]
    rdi = v7817;

    // 0x18043093f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4005;

    // 0x180430943: xor rdx, r12
    rdx = v7837;

    // 0x18043094a: mov rcx, rdx
    rcx = v7848;

    // 0x180430951: mov r8, rdx
    r8 = v7848;

    // 0x180430980: xor r15, rsi
    r15 = t229;

    // 0x180430983: imul r15, rsi
    r15 = t230;

    // 0x180430987: mov rcx, r15
    rcx = v7922;

    // 0x18043098a: shr rcx, 0x3c
    rcx = t231;

    // 0x18043098e: mov rax, r15
    rax = v7922;

    // 0x180430991: shr rax, 0x20
    rax = t232;

    // 0x180430995: shr rax, cl
    rax = t233;

    // 0x180430998: xor rax, r15
    rax = t234;

    // 0x18043099b: imul rax, rsi
    rax = t235;

    // 0x18043099f: xor rax, qword ptr [rbp - 0x60]
    rax = t236;

    // 0x1804309a3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2846;

    // 0x1804309ad: mov r15, rbx
    r15 = v7235;

    // 0x1804309b7: imul r14, rcx
    r14 = v7879;

    // 0x1804309bb: mov rsi, r8
    rsi = v7898;

    // 0x1804309da: add rax, rsi
    rax = t237;

    // 0x1804309dd: mov rcx, rsi
    rcx = v8018;

    // 0x1804309f0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4417;

    // 0x1804309fd: and ebx, dword ptr [rbp - 0xa0]
    rbx = t238;

    // 0x180430a07: imul r9, rcx
    r9 = v8067;

    // 0x180430a0b: sub rax, r14
    rax = t239;

    // 0x180430a0e: sub rax, r9
    rax = t240;

    // 0x180430a1b: mov r8, r11
    r8 = v5859;

    // 0x180430a1e: mov rdx, r11
    rdx = v5859;

    // 0x180430a21: xor rdx, r12
    rdx = t241;

    // 0x180430a24: imul rdx, r12
    rdx = t242;

    // 0x180430a28: mov rcx, rdx
    rcx = v8149;

    // 0x180430a2b: shr rcx, 0x3c
    rcx = t243;

    // 0x180430a2f: mov r10, rdx
    r10 = v8149;

    // 0x180430a32: shr r10, 0x20
    r10 = t244;

    // 0x180430a36: shr r10, cl
    r10 = t245;

    // 0x180430a43: add r11, rax
    r11 = t246;

    // 0x180430a46: xor r10, rdx
    r10 = t247;

    // 0x180430a49: imul r10, r12
    r10 = t248;

    // 0x180430a57: mov r12, r8
    r12 = v8138;

    // 0x180430a5a: xor r12, rax
    r12 = t249;

    // 0x180430a5d: imul r12, rax
    r12 = t250;

    // 0x180430a61: mov rcx, r12
    rcx = v8210;

    // 0x180430a64: shr rcx, 0x3c
    rcx = t251;

    // 0x180430a68: mov rdx, r12
    rdx = v8210;

    // 0x180430a6b: shr rdx, 0x20
    rdx = t252;

    // 0x180430a6f: shr rdx, cl
    rdx = t253;

    // 0x180430a72: xor rdx, r12
    rdx = t254;

    // 0x180430a75: imul rdx, rax
    rdx = t255;

    // 0x180430a79: imul r11, rbx
    r11 = t256;

    // 0x180430a7d: xor r10, rdx
    r10 = t257;

    // 0x180430a8f: sete al
    rax = t258;

    // 0x180430a92: mov esi, eax
    rsi = t259;

    // 0x180430aa4: mov r12, r8
    r12 = v8138;

    // 0x180430aa7: xor r12, rax
    r12 = t260;

    // 0x180430aaa: imul r12, rax
    r12 = t261;

    // 0x180430aae: mov rcx, r12
    rcx = v8301;

    // 0x180430ab1: shr rcx, 0x3c
    rcx = t262;

    // 0x180430ab5: mov r10, r12
    r10 = v8301;

    // 0x180430ab8: shr r10, 0x20
    r10 = t263;

    // 0x180430abc: shr r10, cl
    r10 = t264;

    // 0x180430abf: xor r10, r12
    r10 = t265;

    // 0x180430ac2: imul r10, rax
    r10 = t266;

    // 0x180430ac6: mov r12d, esi
    r12 = t259;

    // 0x180430ac9: and r12d, r15d
    r12 = t267;

    // 0x180430acc: xor r10, rdx
    r10 = t268;

    // 0x180430ade: sete al
    rax = t269;

    // 0x180430ae1: mov rbx, rax
    rbx = v8375;

    // 0x180430af5: mov rax, r8
    rax = v8138;

    // 0x180430af8: xor rax, rsi
    rax = t270;

    // 0x180430afb: imul rax, rsi
    rax = t271;

    // 0x180430aff: mov rcx, rax
    rcx = v8401;

    // 0x180430b02: shr rcx, 0x3c
    rcx = t272;

    // 0x180430b06: mov r10, rax
    r10 = v8401;

    // 0x180430b09: shr r10, 0x20
    r10 = t273;

    // 0x180430b0d: shr r10, cl
    r10 = t274;

    // 0x180430b10: xor r10, rax
    r10 = t275;

    // 0x180430b13: imul r10, rsi
    r10 = t276;

    // 0x180430b17: xor r10, rdx
    r10 = t277;

    // 0x180430b2c: sete cl
    rcx = t278;

    // 0x180430b35: mov eax, ebx
    rax = t279;

    // 0x180430b37: and eax, ecx
    rax = t280;

    // 0x180430b39: and eax, r12d
    rax = t281;

    // 0x180430b3c: mov rbx, rax
    rbx = v8481;

    // 0x180430b4d: xor r8, rax
    r8 = t282;

    // 0x180430b50: imul r8, rax
    r8 = t283;

    // 0x180430b54: mov rcx, r8
    rcx = v8510;

    // 0x180430b57: shr rcx, 0x3c
    rcx = t284;

    // 0x180430b5b: mov r10, r8
    r10 = v8510;

    // 0x180430b5e: shr r10, 0x20
    r10 = t285;

    // 0x180430b62: shr r10, cl
    r10 = t286;

    // 0x180430b65: xor r10, r8
    r10 = t287;

    // 0x180430b68: imul r10, rax
    r10 = t288;

    // 0x180430b6c: xor r10, rdx
    r10 = t289;

    // 0x180430b76: mov rax, r10
    rax = v8550;

    // 0x180430b79: sub rax, rdi
    rax = t290;

    // 0x180430b83: sub rax, r13
    rax = t291;

    // 0x180430b86: sub rax, r14
    rax = t292;

    // 0x180430b89: sub rax, r9
    rax = t293;

    // 0x180430b8c: sub rax, r11
    rax = t294;

    // 0x180430b99: add rcx, rax
    rcx = t295;

    // 0x180430b9c: mov rax, qword ptr [rbp - 0x160]
    rax = v2792;

    // 0x180430bb6: add rdi, r11
    rdi = t296;

    // 0x180430bc3: add rax, rdi
    rax = t297;

    // 0x180430bc6: imul rcx, rbx
    rcx = t298;

    // 0x180430bca: add rax, rcx
    rax = t299;

    // 0x180430bd6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7314;

    // 0x180430c0e: mov rsi, r8
    rsi = v8810;

    // 0x180430c15: or rax, rsi
    rax = v8820;

    // 0x180430c5a: or rax, rsi
    rax = v8925;

    // 0x180430c5f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7755;

    // 0x180430c70: mov r14, qword ptr [rbp - 0x10]
    r14 = v7591;

    // 0x180430c77: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v2805;

    // 0x180430c7e: sub r15, rax
    r15 = v8975;

    // 0x180430c81: mov rdx, r15
    rdx = v8977;

    // 0x180430c88: add rax, rdx
    rax = v8987;

    // 0x180430c8b: mov r8, qword ptr [rbp - 0x40]
    r8 = v4487;

    // 0x180430cbf: mov rdi, r9
    rdi = v9086;

    // 0x180430cc6: or rsi, rdi
    rsi = v9096;

    // 0x180430cc9: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v4517;

    // 0x180430cf3: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v6857;

    // 0x180430cfa: mov rbx, qword ptr [rbp - 0x188]
    rbx = v7356;

    // 0x180430d05: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v7062;

    // 0x180430d12: mov r11, qword ptr [rbp - 0x198]
    r11 = v7077;

    // 0x180430d23: mov r11, qword ptr [rbp - 0x80]
    r11 = v7420;

    // 0x180430d27: mov r13, qword ptr [rbp - 0x190]
    r13 = v7231;

    // 0x180430d4d: sub rsi, rax
    rsi = v9265;

    // 0x180430d50: add rsi, rdi
    rsi = v9258;

    // 0x180430d53: mov r8, qword ptr [rbp - 0x50]
    r8 = v5198;

    // 0x180430d5b: add rdx, rsi
    rdx = v9290;

    // 0x180430d5e: sub r15, rdx
    r15 = v8977;

    // 0x180430d61: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v6976;

    // 0x180430d68: sub rdi, rax
    rdi = v9310;

    // 0x180430d6f: sub rdi, rsi
    rdi = v9312;

    // 0x180430d72: mov r11, qword ptr [rbp - 0x30]
    r11 = v8077;

    // 0x180430d76: mov r10, r11
    r10 = v9330;

    // 0x180430d7d: or r10, qword ptr [rbp - 0x88]
    r10 = v9334;

    // 0x180430d84: mov rdx, r15
    rdx = v9302;

    // 0x180430d87: imul rdx, r10
    rdx = v9348;

    // 0x180430d8b: add rcx, rdx
    rcx = v9350;

    // 0x180430d8e: sub rdi, rdx
    rdi = t300;

    // 0x180430d91: sub r15, rdx
    r15 = t301;

    // 0x180430d94: mov r12, qword ptr [rbp - 0x20]
    r12 = v8098;

    // 0x180430d98: imul rdi, r12
    rdi = t302;

    // 0x180430d9c: add rcx, rdi
    rcx = t303;

    // 0x180430d9f: mov rax, r15
    rax = v9370;

    // 0x180430da2: sub rax, rdi
    rax = t304;

    // 0x180430da5: mov r13, qword ptr [rbp - 0x60]
    r13 = v8481;

    // 0x180430da9: imul rax, r13
    rax = t305;

    // 0x180430dad: add rax, rcx
    rax = t306;

    // 0x180430db0: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v2831;

    // 0x180430db7: mov r9, rbx
    r9 = v9164;

    // 0x180430dba: sub rdi, rbx
    rdi = v9416;

    // 0x180430dc0: mov rbx, r8
    rbx = v9288;

    // 0x180430dcf: or rcx, r10
    rcx = v9341;

    // 0x180430dd2: imul rcx, rdi
    rcx = v9420;

    // 0x180430dd6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2844;

    // 0x180430dda: add edx, 0x248
    rdx = t307;

    // 0x180430de6: and edx, r8d
    rdx = t308;

    // 0x180430dec: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3849;

    // 0x180430df0: adc esi, 0
    rsi = t309;

    // 0x180430df3: and r8d, esi
    r8 = t310;

    // 0x180430df6: shl rsi, 0x1d
    rsi = t311;

    // 0x180430dfa: or rdx, rsi
    rdx = t312;

    // 0x180430e01: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3925;

    // 0x180430e08: adc sil, 0
    rsi = t313;

    // 0x180430e16: and rdx, r8
    rdx = t314;

    // 0x180430e19: movzx esi, sil
    rsi = t315;

    // 0x180430e1d: shl rsi, 0x3a
    rsi = t316;

    // 0x180430e21: mov r8, r9
    r8 = v9418;

    // 0x180430e24: sub rdx, r9
    rdx = v9547;

    // 0x180430e27: add rdx, rsi
    rdx = t317;

    // 0x180430e2a: sub rdx, rcx
    rdx = t318;

    // 0x180430e2d: mov rsi, rdi
    rsi = v9420;

    // 0x180430e33: add rcx, r9
    rcx = v9461;

    // 0x180430e36: imul rdx, r12
    rdx = t319;

    // 0x180430e3a: mov r15, r12
    r15 = v9378;

    // 0x180430e3d: add rcx, rdx
    rcx = t320;

    // 0x180430e40: sub rsi, rdx
    rsi = t321;

    // 0x180430e43: imul rsi, r13
    rsi = t322;

    // 0x180430e47: add rsi, rcx
    rsi = t323;

    // 0x180430e4a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3099;

    // 0x180430e64: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3463;

    // 0x180430e74: or r9, rcx
    r9 = v9649;

    // 0x180430e7d: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x180430e84: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8698;

    // 0x180430e96: mov rax, qword ptr [rbp - 0x130]
    rax = v3441;

    // 0x180430eb1: or r9, rax
    r9 = v9759;

    // 0x180430eb4: mov rax, qword ptr [rbp - 0x1c8]
    rax = v5074;

    // 0x180430ebf: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v5052;

    // 0x180430ec6: or rdi, rax
    rdi = v9782;

    // 0x180430ecc: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5110;

    // 0x180430ed7: add rdi, rax
    rdi = v9791;

    // 0x180430ee4: mov rax, qword ptr [rbp - 0x200]
    rax = v2947;

    // 0x180430eeb: imul rcx, rax
    rcx = t324;

    // 0x180430eef: mov rsi, r9
    rsi = v9766;

    // 0x180430ef9: sub rcx, r9
    rcx = t325;

    // 0x180430f00: sub rsi, rcx
    rsi = v9825;

    // 0x180430f06: add rax, rsi
    rax = t326;

    // 0x180430f09: add rsi, r8
    rsi = v9856;

    // 0x180430f0c: add rcx, r9
    rcx = v9766;

    // 0x180430f0f: imul rdi, rbx
    rdi = v9864;

    // 0x180430f16: sub rax, rdi
    rax = t327;

    // 0x180430f1c: mov rdi, rax
    rdi = v9908;

    // 0x180430f1f: imul rdi, r10
    rdi = v9924;

    // 0x180430f23: add rcx, rdi
    rcx = t328;

    // 0x180430f26: sub rsi, rdi
    rsi = t329;

    // 0x180430f29: sub rax, rdi
    rax = t330;

    // 0x180430f2c: imul rsi, r15
    rsi = t331;

    // 0x180430f30: add rcx, rsi
    rcx = t332;

    // 0x180430f33: sub rax, rsi
    rax = t333;

    // 0x180430f36: mov rsi, r13
    rsi = v9402;

    // 0x180430f39: imul rax, r13
    rax = t334;

    // 0x180430f3d: add rax, rcx
    rax = t335;

    // 0x180430f4f: mov rax, r15
    rax = v9613;

    // 0x180430f52: or rax, r13
    rax = t336;

    // 0x180430f59: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2874;

    // 0x180430f60: or rdi, rdx
    rdi = v10028;

    // 0x180430f63: or rdi, r11
    rdi = v9330;

    // 0x180430f66: or rdi, rax
    rdi = t337;

    // 0x180430f73: imul rcx, rdi
    rcx = t338;

    // 0x180430f81: add r15, rcx
    r15 = t339;

    // 0x180430f84: imul r15, qword ptr [rbp - 0x208]
    r15 = t340;

    // 0x180430f8c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4285;

    // 0x180430f93: or r14, rdx
    r14 = v10028;

    // 0x180430f96: or r14, qword ptr [rbp - 0xb0]
    r14 = v6818;

    // 0x180430f9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6442;

    // 0x180430fa1: or edx, dword ptr [rbp - 0xec]
    rdx = t341;

    // 0x180430fa7: mov eax, dword ptr [rbp - 0xf0]
    rax = t342;

    // 0x180430fad: or eax, r14d
    rax = t342;

    // 0x180430fb0: or edx, eax
    rdx = t343;

    // 0x180430fb2: mov rax, qword ptr [rbp - 0x210]
    rax = v3019;

    // 0x180430fb9: mov r8, qword ptr [rbp - 0x68]
    r8 = v7314;

    // 0x180430fbd: sub rax, r8
    rax = v10115;

    // 0x180430fc3: or edx, esi
    rdx = t281;

    // 0x180430fc5: imul rdx, rax
    rdx = t344;

    // 0x180430fc9: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2846;

    // 0x180430fd6: add rdx, r8
    rdx = v10141;

    // 0x180430fea: mov rax, qword ptr [rbp - 0x218]
    rax = v2993;

    // 0x180430ff1: sub rax, r8
    rax = v10201;

    // 0x180430ffe: mov r13, qword ptr [rbp - 0x140]
    r13 = v3058;

    // 0x18043100c: mov r11, qword ptr [rbp - 0x10]
    r11 = v8968;

    // 0x180431018: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4487;

    // 0x18043101f: add r8, r11
    r8 = v10233;

    // 0x180431022: sub rbx, r8
    rbx = v10239;

    // 0x180431025: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5198;

    // 0x18043102d: add r11, rbx
    r11 = v10264;

    // 0x180431030: sub rax, r11
    rax = v10203;

    // 0x18043103d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7420;

    // 0x180431041: imul rcx, rdx
    rcx = t345;

    // 0x180431045: mov r11, qword ptr [rbp - 0x128]
    r11 = v3032;

    // 0x18043104c: add rcx, r11
    rcx = t346;

    // 0x18043104f: sub r11, r8
    r11 = v10292;

    // 0x180431052: add r8, rbx
    r8 = v10264;

    // 0x180431055: sub r11, rbx
    r11 = v10302;

    // 0x180431058: imul r10, rax
    r10 = v10276;

    // 0x18043105c: add r8, r10
    r8 = v10326;

    // 0x18043105f: sub r11, r10
    r11 = t347;

    // 0x180431062: sub rax, r10
    rax = t348;

    // 0x180431065: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8098;

    // 0x180431069: imul r11, rbx
    r11 = t349;

    // 0x18043106d: add r8, r11
    r8 = t350;

    // 0x180431070: sub rax, r11
    rax = t351;

    // 0x180431073: mov r11, qword ptr [rbp - 0x60]
    r11 = v8481;

    // 0x180431077: imul rax, r11
    rax = t352;

    // 0x18043107b: add rax, r8
    rax = t353;

    // 0x180431090: imul rax, rdi
    rax = t354;

    // 0x18043109e: add rdi, rax
    rdi = t355;

    // 0x1804310a1: imul rdi, qword ptr [rbp - 0x220]
    rdi = t356;

    // 0x1804310b1: mov rax, qword ptr [rbp - 0x48]
    rax = v10162;

    // 0x1804310c7: imul rax, rdx
    rax = t357;

    // 0x1804310cb: or r14, r11
    r14 = v10376;

    // 0x1804310ce: or r14, rbx
    r14 = t358;

    // 0x1804310d1: imul r14, rcx
    r14 = t359;

    // 0x1804310d5: add r14, rax
    r14 = t360;

    // 0x1804310ea: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7329;

    // 0x1804310f5: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3045;

    // 0x1804310fc: sub rax, rcx
    rax = t361;

    // 0x1804310ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8077;

    // 0x180431103: imul rax, rdx
    rax = v10498;

    // 0x180431107: sub rdi, rcx
    rdi = t361;

    // 0x18043110a: sub rdi, rax
    rdi = t362;

    // 0x18043110d: imul rdi, rbx
    rdi = t363;

    // 0x180431111: add rdi, rax
    rdi = t364;

    // 0x180431114: add rcx, rdi
    rcx = t365;

    // 0x180431117: neg rdi
    rdi = t366;

    // 0x18043111a: imul rdi, r11
    rdi = t367;

    // 0x18043111e: add rdi, rcx
    rdi = t368;

    // 0x180431129: add r9, r15
    r9 = v9766;

    // 0x18043112c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9825;

    // 0x180431130: sub rcx, r15
    rcx = v10587;

    // 0x180431133: mov rax, qword ptr [rbp - 0xd8]
    rax = v3099;

    // 0x18043113a: add rax, rcx
    rax = v10589;

    // 0x18043113d: mov r8, rcx
    r8 = v10589;

    // 0x180431140: imul rax, rsi
    rax = v10599;

    // 0x180431144: mov rdi, rax
    rdi = v10609;

    // 0x180431155: lea rax, [r8 + r13]
    rax = v10607;

    // 0x180431159: add rcx, r8
    rcx = v10607;

    // 0x180431165: mov rdi, rax
    rdi = v10639;

    // 0x180431168: mov r8, qword ptr [rbp - 0x88]
    r8 = v3784;

    // 0x180431173: add r9, rdi
    r9 = v10659;

    // 0x180431176: sub rcx, rdi
    rcx = v10647;

    // 0x180431179: sub rax, rdi
    rax = v10639;

    // 0x18043117c: mov r14, qword ptr [rbp - 0x78]
    r14 = v7975;

    // 0x180431184: add r9, rcx
    r9 = v10689;

    // 0x180431187: sub rax, rcx
    rax = v10679;

    // 0x18043118a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10010;

    // 0x18043118e: or rcx, rdx
    rcx = t369;

    // 0x180431191: mov r15, rdx
    r15 = v10506;

    // 0x180431198: add rax, r9
    rax = v10693;

    // 0x1804311ad: mov rdx, qword ptr [rbp - 0x230]
    rdx = v3084;

    // 0x1804311b4: sub rdx, rcx
    rdx = v10747;

    // 0x1804311bc: mov rdi, qword ptr [rbp - 0x238]
    rdi = v3071;

    // 0x1804311c3: sbb rdi, rsi
    rdi = v10759;

    // 0x1804311c6: mov rax, qword ptr [rbp - 0x1b8]
    rax = v8375;

    // 0x1804311cd: and eax, dword ptr [rbp - 0xe8]
    rax = t370;

    // 0x1804311d3: mov r10, qword ptr [rbp - 0x58]
    r10 = v2904;

    // 0x1804311d7: mov ebx, dword ptr [rbp - 0xe4]
    rbx = t371;

    // 0x1804311dd: and ebx, r10d
    rbx = t372;

    // 0x1804311e0: and eax, ebx
    rax = t373;

    // 0x1804311e2: mov r9, rax
    r9 = v10793;

    // 0x1804311e5: mov rax, qword ptr [rbp - 0x148]
    rax = v4393;

    // 0x1804311ec: or rax, qword ptr [rbp - 0x158]
    rax = v2874;

    // 0x1804311f3: or rax, r9
    rax = v10800;

    // 0x1804311f6: mov r9, rax
    r9 = v10811;

    // 0x1804311f9: mov rax, qword ptr [rbp - 0x150]
    rax = v4153;

    // 0x180431200: or rax, qword ptr [rbp - 0xe0]
    rax = v4285;

    // 0x180431207: or rax, r9
    rax = v10818;

    // 0x180431224: and r9d, dword ptr [rbp - 0xf4]
    r9 = t374;

    // 0x18043122b: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v6455;

    // 0x180431232: and r10d, dword ptr [rbp - 0xf8]
    r10 = t375;

    // 0x180431239: and r10d, r9d
    r10 = t376;

    // 0x18043123c: or r10, rax
    r10 = t377;

    // 0x18043123f: mov rax, r10
    rax = v10887;

    // 0x180431249: add r10, rdx
    r10 = v10901;

    // 0x18043124c: add rax, rcx
    rax = v10745;

    // 0x18043126c: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2792;

    // 0x180431276: imul rax, r8
    rax = v10955;

    // 0x180431287: imul rcx, r14
    rcx = v10969;

    // 0x18043129b: imul rax, r15
    rax = v10991;

    // 0x1804312bc: imul rcx, r11
    rcx = t378;

    // 0x1804312c0: add rdx, rcx
    rdx = t379;

    // 0x1804312d5: imul rax, r14
    rax = v11054;

    // 0x1804312e9: add rax, qword ptr [rbp - 0x90]
    rax = t380;

    // 0x1804312f0: imul rcx, r15
    rcx = v11062;

    // 0x1804312f4: sub rax, rcx
    rax = t381;

    // 0x180431301: add rdx, rax
    rdx = t382;

    // 0x18043130e: imul rax, r14
    rax = v11108;

    // 0x180431322: imul rdx, r11
    rdx = t383;

    // 0x180431326: add rax, rdx
    rax = t384;

    // 0x18043133b: imul rax, r14
    rax = v11155;

    // 0x180431356: imul rax, r14
    rax = v11171;

    // 0x180431367: imul rcx, r15
    rcx = v11163;

    // 0x180431387: imul rax, r14
    rax = v11212;

    // 0x18043138b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7999;

    // 0x1804313b6: imul rcx, r15
    rcx = v11236;

    // 0x1804313cf: mov rax, qword ptr [rbp - 0xc0]
    rax = v7796;

    // 0x1804313d6: imul rcx, rax
    rcx = v11285;

    // 0x1804313eb: imul rdx, rax
    rdx = v11301;

    // 0x1804313fc: imul rax, r8
    rax = v11309;

    // 0x180431410: imul rsi, r14
    rsi = v11331;

    // 0x180431424: imul rdi, r15
    rdi = v11353;

    // 0x180431438: imul r8, qword ptr [rbp - 0x20]
    r8 = t385;

    // 0x18043143d: sub rdx, r8
    rdx = t386;

    // 0x18043144a: add r9, rdx
    r9 = t387;

    // 0x18043144d: imul r9, r11
    r9 = t388;

    // 0x18043145a: add rax, r8
    rax = t389;

    // 0x18043145d: add rax, r9
    rax = t390;

    // 0x18043146a: add rcx, rax
    rcx = t391;

    // 0x18043146d: add rcx, qword ptr [rbp - 0x70]
    rcx = t392;

    // 0x180431478: pop rbp
    rbp = v2057;

    // 0x1803fb22c: mov rsp, r12
    rsp = v9703;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9408;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9635;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9980;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10067;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10382;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10417;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10432;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10469;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10560;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10724;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1802074be: mov rdi, rdx
    rdi = v11509;

    // 0x1802074c1: mov rsi, rcx
    rsi = v11507;

    // 0x1802074ce: imul rdx, rax
    rdx = t393;

    // 0x1802074d2: mov rbp, rdx
    rbp = v11681;

    // 0x1802074d5: shr rbp, 0x20
    rbp = t394;

    // 0x1802074d9: mov rcx, rdx
    rcx = v11681;

    // 0x1802074dc: shr rcx, 0x3c
    rcx = t395;

    // 0x1802074e0: shr rbp, cl
    rbp = t396;

    // 0x1802074e3: mov r14, r9
    r14 = v11521;

    // 0x1802074e6: xor rbp, rdx
    rbp = t397;

    // 0x1802074e9: imul rbp, rax
    rbp = t398;

    // 0x1802074ed: xor rbp, rdi
    rbp = t399;

    // 0x1802074f0: mov r9, qword ptr [rsi]
    r9 = 0x0;

    // 0x1802074f7: mov rbx, r14
    rbx = v11710;

    // 0x1802074fa: sub rbx, r9
    rbx = v11734;

    // 0x1802074fd: sub rax, r9
    rax = v11732;

    // 0x18020750a: imul rcx, rbp
    rcx = t400;

    // 0x180207518: xor r12, rcx
    r12 = t401;

    // 0x18020751d: idiv r12
    rax = t402;
    rdx = t403;

    // 0x180207520: mov r10, rax
    r10 = v11770;

    // 0x18020752d: imul rax, rbp
    rax = t404;

    // 0x18020753b: xor rcx, rax
    rcx = t405;

    // 0x180207542: sub rax, r9
    rax = v11790;

    // 0x180207547: idiv r12
    rax = t402;
    rdx = t403;

    // 0x18020754a: mov r13, rax
    r13 = v11803;

    // 0x18020754d: shr r13, cl
    r13 = t406;

    // 0x180207550: add r10, rcx
    r10 = t407;

    // 0x18020755d: imul rcx, rbp
    rcx = t408;

    // 0x18020756b: xor rdx, rcx
    rdx = t409;

    // 0x18020756e: mov rcx, rdx
    rcx = v11831;

    // 0x180207571: sub rcx, r13
    rcx = t410;

    // 0x180207574: add r13, rax
    r13 = t411;

    // 0x18020757f: cmovbe r13, r10
    r13 = t412;

    // 0x180207586: cmova r13, rdx
    r13 = t413;

    // 0x18020758f: mov rdx, r13
    rdx = v11885;

    // 0x180207592: imul rdx, r12
    rdx = t414;

    // 0x1802075a0: imul rax, rbp
    rax = t415;

    // 0x1802075ae: xor rcx, rdi
    rcx = t416;

    // 0x1802075b1: xor rcx, rax
    rcx = t417;

    // 0x1802075be: imul rax, rbp
    rax = t418;

    // 0x1802075c9: sub r8, rax
    r8 = t419;

    // 0x1802075cc: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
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
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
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
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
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
    *(uint8_t*)0x7fff001feeff = t462;
    *(uint8_t*)0x7fff001feefe = t463;
    *(uint8_t*)0x7fff001feefd = t464;
    *(uint8_t*)0x7fff001feefc = t465;
    *(uint8_t*)0x7fff001feefb = t466;
    *(uint8_t*)0x7fff001feefa = t467;
    *(uint8_t*)0x7fff001feef9 = t468;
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
    *(uint8_t*)0x7fff001fef0f = t469;
    *(uint8_t*)0x7fff001fef0e = t470;
    *(uint8_t*)0x7fff001fef0d = t471;
    *(uint8_t*)0x7fff001fef0c = t472;
    *(uint8_t*)0x7fff001fef0b = t473;
    *(uint8_t*)0x7fff001fef0a = t474;
    *(uint8_t*)0x7fff001fef09 = t475;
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
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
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
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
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
    *(uint8_t*)0x7fff001fef7f = t490;
    *(uint8_t*)0x7fff001fef7e = t491;
    *(uint8_t*)0x7fff001fef7d = t492;
    *(uint8_t*)0x7fff001fef7c = t493;
    *(uint8_t*)0x7fff001fef7b = t494;
    *(uint8_t*)0x7fff001fef7a = t495;
    *(uint8_t*)0x7fff001fef79 = t496;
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
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180408a98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180058c24: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180058c35: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18042f9f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18042f9ff: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xbc;
    *(uint8_t*)0x7fff001fecd6 = 0x7c;
    *(uint8_t*)0x7fff001fecd5 = 0xf9;
    *(uint8_t*)0x7fff001fecd4 = 0xf2;
    *(uint8_t*)0x7fff001fecd3 = 0x9b;
    *(uint8_t*)0x7fff001fecd2 = 0xb7;
    *(uint8_t*)0x7fff001fecd1 = 0xf3;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x18042fa0b: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t504;
    *(uint8_t*)0x7fff001fec46 = t505;
    *(uint8_t*)0x7fff001fec45 = t506;
    *(uint8_t*)0x7fff001fec44 = t507;
    *(uint8_t*)0x7fff001fec43 = t508;
    *(uint8_t*)0x7fff001fec42 = t509;
    *(uint8_t*)0x7fff001fec41 = t510;
    *(uint64_t*)0x7fff001fec40 = v2805;

    // 0x18042fa17: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint8_t*)0x7fff001febf3 = 0x7f;
    *(uint8_t*)0x7fff001febf2 = 0xff;
    *(uint8_t*)0x7fff001febf1 = 0xb6;
    *(uint64_t*)0x7fff001febf0 = v2818;

    // 0x18042fa23: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t511;
    *(uint8_t*)0x7fff001fec3e = t512;
    *(uint8_t*)0x7fff001fec3d = t513;
    *(uint8_t*)0x7fff001fec3c = t514;
    *(uint8_t*)0x7fff001fec3b = t515;
    *(uint8_t*)0x7fff001fec3a = t516;
    *(uint8_t*)0x7fff001fec39 = t517;
    *(uint64_t*)0x7fff001fec38 = v2831;

    // 0x18042fa53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa62c6bfea32f6e93;

    // 0x18042fa59: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2874;

    // 0x18042fa6c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa62c6bfea32f6e94;

    // 0x18042fa75: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2904;

    // 0x18042fa9b: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t518;
    *(uint8_t*)0x7fff001fec36 = t519;
    *(uint8_t*)0x7fff001fec35 = t520;
    *(uint8_t*)0x7fff001fec34 = t521;
    *(uint8_t*)0x7fff001fec33 = t522;
    *(uint8_t*)0x7fff001fec32 = t523;
    *(uint8_t*)0x7fff001fec31 = t524;
    *(uint64_t*)0x7fff001fec30 = v2947;

    // 0x18042fab4: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t525;
    *(uint8_t*)0x7fff001fec2e = t526;
    *(uint8_t*)0x7fff001fec2d = t527;
    *(uint8_t*)0x7fff001fec2c = t528;
    *(uint8_t*)0x7fff001fec2b = t529;
    *(uint8_t*)0x7fff001fec2a = t530;
    *(uint8_t*)0x7fff001fec29 = t531;
    *(uint64_t*)0x7fff001fec28 = v2980;

    // 0x18042fac3: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t532;
    *(uint8_t*)0x7fff001fec1e = t533;
    *(uint8_t*)0x7fff001fec1d = t534;
    *(uint8_t*)0x7fff001fec1c = t535;
    *(uint8_t*)0x7fff001fec1b = t536;
    *(uint8_t*)0x7fff001fec1a = t537;
    *(uint8_t*)0x7fff001fec19 = t538;
    *(uint64_t*)0x7fff001fec18 = v2993;

    // 0x18042fad2: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t539;
    *(uint8_t*)0x7fff001fec16 = t540;
    *(uint8_t*)0x7fff001fec15 = t541;
    *(uint8_t*)0x7fff001fec14 = t542;
    *(uint8_t*)0x7fff001fec13 = t543;
    *(uint8_t*)0x7fff001fec12 = t544;
    *(uint8_t*)0x7fff001fec11 = t545;
    *(uint64_t*)0x7fff001fec10 = v3006;

    // 0x18042fae1: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x60;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v3019;

    // 0x18042faf0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t546;
    *(uint8_t*)0x7fff001fed0e = t547;
    *(uint8_t*)0x7fff001fed0d = t548;
    *(uint8_t*)0x7fff001fed0c = t549;
    *(uint8_t*)0x7fff001fed0b = t550;
    *(uint8_t*)0x7fff001fed0a = t551;
    *(uint8_t*)0x7fff001fed09 = t552;
    *(uint64_t*)0x7fff001fed08 = v3032;

    // 0x18042faff: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t553;
    *(uint8_t*)0x7fff001fec0e = t554;
    *(uint8_t*)0x7fff001fec0d = t555;
    *(uint8_t*)0x7fff001fec0c = t556;
    *(uint8_t*)0x7fff001fec0b = t557;
    *(uint8_t*)0x7fff001fec0a = t558;
    *(uint8_t*)0x7fff001fec09 = t559;
    *(uint64_t*)0x7fff001fec08 = v3045;

    // 0x18042fb0e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3058;

    // 0x18042fb1d: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3071;

    // 0x18042fb2c: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3084;

    // 0x18042fb4e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xe8;
    *(uint8_t*)0x7fff001fed66 = 0xb6;
    *(uint8_t*)0x7fff001fed65 = 0x9;
    *(uint8_t*)0x7fff001fed64 = 0x2;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0x59;
    *(uint8_t*)0x7fff001fed61 = 0x4b;
    *(uint64_t*)0x7fff001fed60 = v2846;

    // 0x18042fb5f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v3123;

    // 0x18042fb98: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t567;
    *(uint8_t*)0x7fff001fedf6 = t568;
    *(uint8_t*)0x7fff001fedf5 = t569;
    *(uint8_t*)0x7fff001fedf4 = t570;
    *(uint8_t*)0x7fff001fedf3 = t571;
    *(uint8_t*)0x7fff001fedf2 = t572;
    *(uint8_t*)0x7fff001fedf1 = t573;
    *(uint64_t*)0x7fff001fedf0 = v3192;

    // 0x18042fc6a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3441;

    // 0x18042fc80: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3463;

    // 0x18042fc89: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18042fc93: mov dword ptr [rbp - 0xfc], esi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x18042fca2: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18042fcdb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3099;

    // 0x18042fceb: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042fcfc: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042fd32: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x18042fd42: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3784;

    // 0x18042fd52: mov eax, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x18042fd55: and eax, esi
    *(bytes<0>*)<sym> = t575;

    // 0x18042fd57: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint8_t*)0x7fff001fee18 = t579;
    *(uint32_t*)0x7fff001fee18 = v3806;

    // 0x18042fd5f: lea r11d, [r15 + rcx]
    *(bytes<0>*)<sym> = t580;

    // 0x18042fd63: and r11d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x18042fd6c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x18042fd74: mov eax, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x18042fd7a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v3849;

    // 0x18042fd7e: and eax, esi
    *(bytes<0>*)<sym> = t597;

    // 0x18042fd80: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint32_t*)0x7fff001fee1c = v3872;

    // 0x18042fd86: cmp r11d, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x18042fd8d: lea ecx, [r14 + r15]
    *(bytes<0>*)<sym> = t603;

    // 0x18042fda2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t604;
    *(uint8_t*)0x7fff001fed6e = t605;
    *(uint8_t*)0x7fff001fed6d = t606;
    *(uint8_t*)0x7fff001fed6c = t607;
    *(uint8_t*)0x7fff001fed6b = t608;
    *(uint8_t*)0x7fff001fed6a = t609;
    *(uint8_t*)0x7fff001fed69 = t610;
    *(uint64_t*)0x7fff001fed68 = v3925;

    // 0x18042fda9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t611;

    // 0x18042fdb8: movzx ecx, r14b
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x18042fdeb: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x18042fe55: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042fe5c: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4153;

    // 0x18042fe69: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x18042fe7c: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4005;

    // 0x18042fea8: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4127;

    // 0x18042febb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042fec2: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4285;

    // 0x18042fecf: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x18042ff16: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ff1c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4393;

    // 0x18042ff2b: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x18042ff34: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4417;

    // 0x18042ff7a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4487;

    // 0x18042ff82: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4517;

    // 0x18042ff8b: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ffab: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ffbb: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804300f3: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xfff;

    // 0x180430103: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043011a: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5052;

    // 0x18043012f: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5074;

    // 0x180430138: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043014b: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5110;

    // 0x180430172: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5198;

    // 0x18043018a: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5226;

    // 0x180430191: add r12d, 0x188
    *(bytes<0>*)<sym> = t614;

    // 0x18043019e: and r12d, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x1804301a5: cmp r12d, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x1804301ac: mov eax, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x1804301af: adc eax, 0
    *(bytes<0>*)<sym> = t618;

    // 0x1804301bb: and esi, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x1804301c2: cmp esi, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x1804301cc: mov eax, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1804301d0: movzx eax, al
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x180430212: lea r15d, [rbx + rax]
    *(bytes<0>*)<sym> = t624;

    // 0x18043021b: and r15d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x180430220: cmp r15d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x180430226: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t627;

    // 0x180430237: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t628;

    // 0x180430247: movzx eax, dl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x180430280: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5544;

    // 0x180430298: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t631;
    *(uint8_t*)0x7fff001fed8e = t632;
    *(uint8_t*)0x7fff001fed8d = t633;
    *(uint8_t*)0x7fff001fed8c = t634;
    *(uint8_t*)0x7fff001fed8b = t635;
    *(uint8_t*)0x7fff001fed8a = t636;
    *(uint8_t*)0x7fff001fed89 = t637;
    *(uint64_t*)0x7fff001fed88 = v5574;

    // 0x1804302a3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t638;
    *(uint8_t*)0x7fff001fed76 = t639;
    *(uint8_t*)0x7fff001fed75 = t640;
    *(uint8_t*)0x7fff001fed74 = t641;
    *(uint8_t*)0x7fff001fed73 = t642;
    *(uint8_t*)0x7fff001fed72 = t643;
    *(uint8_t*)0x7fff001fed71 = t644;
    *(uint64_t*)0x7fff001fed70 = v5593;

    // 0x1804302ae: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t645;
    *(uint8_t*)0x7fff001fed86 = t646;
    *(uint8_t*)0x7fff001fed85 = t647;
    *(uint8_t*)0x7fff001fed84 = t648;
    *(uint8_t*)0x7fff001fed83 = t649;
    *(uint8_t*)0x7fff001fed82 = t650;
    *(uint8_t*)0x7fff001fed81 = t651;
    *(uint64_t*)0x7fff001fed80 = v5608;

    // 0x1804302b9: lea ecx, [rsi + 0x130]
    *(bytes<0>*)<sym> = t652;

    // 0x1804302c5: and ecx, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x1804302c8: cmp ecx, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x1804302cb: mov eax, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x1804302cd: adc eax, 0
    *(bytes<0>*)<sym> = t656;

    // 0x1804302d9: and edx, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x1804302e2: cmp edx, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x1804302e8: mov eax, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1804302ec: movzx eax, al
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x180430309: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t662;
    *(uint8_t*)0x7fff001fed9e = t663;
    *(uint8_t*)0x7fff001fed9d = t664;
    *(uint8_t*)0x7fff001fed9c = t665;
    *(uint8_t*)0x7fff001fed9b = t666;
    *(uint8_t*)0x7fff001fed9a = t667;
    *(uint8_t*)0x7fff001fed99 = t668;
    *(uint64_t*)0x7fff001fed98 = v5734;

    // 0x180430315: lea r8d, [rsi + rax]
    *(bytes<0>*)<sym> = t669;

    // 0x180430319: and r8d, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x18043031e: cmp r8d, eax
    *(bytes<0>*)<sym> = t671;

    // 0x180430325: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t672;

    // 0x180430332: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t673;

    // 0x180430340: movzx eax, dil
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x180430358: mov eax, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x180430360: and eax, edx
    *(bytes<0>*)<sym> = t677;

    // 0x180430365: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t678;
    *(uint8_t*)0x7fff001fedca = t679;
    *(uint8_t*)0x7fff001fedc9 = t680;
    *(uint32_t*)0x7fff001fedc8 = v5866;

    // 0x180430371: mov r15d, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x180430377: and r15d, edx
    *(bytes<0>*)<sym> = t681;

    // 0x180430381: mov ecx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180430383: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t683;
    *(uint8_t*)0x7fff001fee16 = t684;
    *(uint8_t*)0x7fff001fee15 = t685;
    *(uint8_t*)0x7fff001fee14 = t686;
    *(uint8_t*)0x7fff001fee13 = t687;
    *(uint8_t*)0x7fff001fee12 = t688;
    *(uint8_t*)0x7fff001fee11 = t689;
    *(uint64_t*)0x7fff001fee10 = v5916;

    // 0x180430387: and ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x18043038b: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = t691;
    *(uint8_t*)0x7fff001fed7a = t692;
    *(uint8_t*)0x7fff001fed79 = t693;
    *(uint32_t*)0x7fff001fed78 = v5937;

    // 0x18043039a: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804303a3: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804303b4: lea r13d, [rdx + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x1804303ca: and esi, eax
    *(bytes<0>*)<sym> = t694;

    // 0x1804303da: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804303ef: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804303f5: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043040c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t695;
    *(uint8_t*)0x7fff001feda6 = t696;
    *(uint8_t*)0x7fff001feda5 = t697;
    *(uint8_t*)0x7fff001feda4 = t698;
    *(uint8_t*)0x7fff001feda3 = t699;
    *(uint8_t*)0x7fff001feda2 = t700;
    *(uint8_t*)0x7fff001feda1 = t701;
    *(uint64_t*)0x7fff001feda0 = v6053;

    // 0x180430416: movzx eax, cl
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x18043049c: cmp rsi, rax
    *(bytes<0>*)<sym> = t704;

    // 0x1804304a2: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = t705;
    *(uint32_t*)0x7fff001fed40 = t706;

    // 0x1804304ab: mov edi, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x1804304ad: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = t708;
    *(uint32_t*)0x7fff001fed38 = t707;

    // 0x1804304e2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t709;
    *(uint8_t*)0x7fff001fedd6 = t710;
    *(uint8_t*)0x7fff001fedd5 = t711;
    *(uint8_t*)0x7fff001fedd4 = t712;
    *(uint8_t*)0x7fff001fedd3 = t713;
    *(uint8_t*)0x7fff001fedd2 = t714;
    *(uint8_t*)0x7fff001fedd1 = t715;
    *(uint64_t*)0x7fff001fedd0 = v6302;

    // 0x1804304f4: cmp rsi, rax
    *(bytes<0>*)<sym> = t716;

    // 0x1804304fa: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6442;

    // 0x180430504: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6455;

    // 0x180430537: mov eax, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x18043054c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t718;

    // 0x180430552: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t719;
    *(uint32_t*)0x7fff001fed44 = t720;

    // 0x180430560: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t721;
    *(uint32_t*)0x7fff001fed3c = t722;

    // 0x180430566: movzx eax, al
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x180430569: and eax, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x180430572: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t726;
    *(uint8_t*)0x7fff001fed96 = t727;
    *(uint8_t*)0x7fff001fed95 = t728;
    *(uint8_t*)0x7fff001fed94 = t729;
    *(uint8_t*)0x7fff001fed93 = t730;
    *(uint8_t*)0x7fff001fed92 = t731;
    *(uint8_t*)0x7fff001fed91 = t732;
    *(uint64_t*)0x7fff001fed90 = v6580;

    // 0x1804305b2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t733;
    *(uint8_t*)0x7fff001fee26 = t734;
    *(uint8_t*)0x7fff001fee25 = t735;
    *(uint8_t*)0x7fff001fee24 = t736;
    *(uint8_t*)0x7fff001fee23 = t737;
    *(uint8_t*)0x7fff001fee22 = t738;
    *(uint8_t*)0x7fff001fee21 = t739;
    *(uint64_t*)0x7fff001fee20 = v6662;

    // 0x1804305b6: lea ecx, [r11 + 0x10]
    *(bytes<0>*)<sym> = t740;

    // 0x1804305bf: and ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x1804305c3: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t742;

    // 0x1804305cd: add edx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1804305d9: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t744;

    // 0x1804305e7: movzx eax, al
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x18043061b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6818;

    // 0x180430637: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t747;
    *(uint8_t*)0x7fff001fec8e = t748;
    *(uint8_t*)0x7fff001fec8d = t749;
    *(uint8_t*)0x7fff001fec8c = t750;
    *(uint8_t*)0x7fff001fec8b = t751;
    *(uint8_t*)0x7fff001fec8a = t752;
    *(uint8_t*)0x7fff001fec89 = t753;
    *(uint64_t*)0x7fff001fec88 = v6857;

    // 0x18043063e: lea r14d, [r8 + 0x120]
    *(bytes<0>*)<sym> = t754;

    // 0x18043064d: and r14d, edi
    *(bytes<0>*)<sym> = t755;

    // 0x180430653: cmp r14d, esi
    *(bytes<0>*)<sym> = t756;

    // 0x18043065a: mov ecx, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x18043065d: adc ecx, 0
    *(bytes<0>*)<sym> = t758;

    // 0x180430669: and edx, edi
    *(bytes<0>*)<sym> = t759;

    // 0x18043066e: cmp edx, edi
    *(bytes<0>*)<sym> = t760;

    // 0x180430677: mov ecx, r9d
    *(bytes<0>*)<sym> = t761;

    // 0x18043067d: movzx ecx, cl
    *(bytes<0>*)<sym> = t762;
    *(bytes<0>*)<sym> = t763;

    // 0x18043068a: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = t764;
    *(uint8_t*)0x7fff001fec86 = t765;
    *(uint8_t*)0x7fff001fec85 = t766;
    *(uint8_t*)0x7fff001fec84 = t767;
    *(uint8_t*)0x7fff001fec83 = t768;
    *(uint8_t*)0x7fff001fec82 = t769;
    *(uint8_t*)0x7fff001fec81 = t770;
    *(uint64_t*)0x7fff001fec80 = v6976;

    // 0x1804306c6: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = t771;
    *(uint8_t*)0x7fff001fec96 = t772;
    *(uint8_t*)0x7fff001fec95 = t773;
    *(uint8_t*)0x7fff001fec94 = t774;
    *(uint8_t*)0x7fff001fec93 = t775;
    *(uint8_t*)0x7fff001fec92 = t776;
    *(uint8_t*)0x7fff001fec91 = t777;
    *(uint64_t*)0x7fff001fec90 = v7062;

    // 0x1804306d1: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t778;
    *(uint8_t*)0x7fff001fec9e = t779;
    *(uint8_t*)0x7fff001fec9d = t780;
    *(uint8_t*)0x7fff001fec9c = t781;
    *(uint8_t*)0x7fff001fec9b = t782;
    *(uint8_t*)0x7fff001fec9a = t783;
    *(uint8_t*)0x7fff001fec99 = t784;
    *(uint64_t*)0x7fff001fec98 = v7077;

    // 0x1804306db: lea ecx, [rbx + 0x250]
    *(bytes<0>*)<sym> = t785;

    // 0x1804306e7: and ecx, r10d
    *(bytes<0>*)<sym> = t786;

    // 0x1804306ea: cmp ecx, esi
    *(bytes<0>*)<sym> = t787;

    // 0x1804306ec: mov edx, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x1804306ef: adc edx, 0
    *(bytes<0>*)<sym> = t788;

    // 0x1804306fb: and esi, r10d
    *(bytes<0>*)<sym> = t789;

    // 0x180430704: cmp esi, edi
    *(bytes<0>*)<sym> = t790;

    // 0x180430706: mov edx, r9d
    *(bytes<0>*)<sym> = t761;

    // 0x18043070c: movzx edx, dl
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x180430745: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t793;
    *(uint8_t*)0x7fff001feca6 = t794;
    *(uint8_t*)0x7fff001feca5 = t795;
    *(uint8_t*)0x7fff001feca4 = t796;
    *(uint8_t*)0x7fff001feca3 = t797;
    *(uint8_t*)0x7fff001feca2 = t798;
    *(uint8_t*)0x7fff001feca1 = t799;
    *(uint64_t*)0x7fff001feca0 = v7231;

    // 0x18043074c: lea eax, [r11 + 0x18]
    *(bytes<0>*)<sym> = t800;

    // 0x180430750: and eax, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x180430753: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t802;

    // 0x18043075d: adc edi, 0
    *(bytes<0>*)<sym> = t803;

    // 0x180430769: and eax, r8d
    *(bytes<0>*)<sym> = t804;

    // 0x18043076c: cmp eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t805;

    // 0x18043077a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7314;

    // 0x180430788: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7329;

    // 0x1804307ab: movzx eax, dl
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x1804307e3: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t808;
    *(uint8_t*)0x7fff001fedb6 = t809;
    *(uint8_t*)0x7fff001fedb5 = t810;
    *(uint8_t*)0x7fff001fedb4 = t811;
    *(uint8_t*)0x7fff001fedb3 = t812;
    *(uint8_t*)0x7fff001fedb2 = t813;
    *(uint8_t*)0x7fff001fedb1 = t814;
    *(uint64_t*)0x7fff001fedb0 = v7420;

    // 0x18043086b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7591;

    // 0x180430879: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7356;

    // 0x1804308b5: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xb5;
    *(uint8_t*)0x7fff001fecb6 = 0xc1;
    *(uint8_t*)0x7fff001fecb5 = 0x85;
    *(uint8_t*)0x7fff001fecb4 = 0x36;
    *(uint8_t*)0x7fff001fecb3 = 0xe4;
    *(uint8_t*)0x7fff001fecb2 = 0xc7;
    *(uint8_t*)0x7fff001fecb1 = 0x5;
    *(uint64_t*)0x7fff001fecb0 = v7675;

    // 0x1804308f8: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x1f;
    *(uint8_t*)0x7fff001fecbe = 0x89;
    *(uint8_t*)0x7fff001fecbd = 0xfa;
    *(uint8_t*)0x7fff001fecbc = 0x89;
    *(uint8_t*)0x7fff001fecbb = 0xde;
    *(uint8_t*)0x7fff001fecba = 0x13;
    *(uint8_t*)0x7fff001fecb9 = 0x1b;
    *(uint64_t*)0x7fff001fecb8 = v7755;

    // 0x18043090e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7796;

    // 0x1804309b3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7975;

    // 0x1804309c1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0xb1;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0x1e;
    *(uint8_t*)0x7fff001fed8b = 0xc6;
    *(uint8_t*)0x7fff001fed8a = 0x48;
    *(uint8_t*)0x7fff001fed89 = 0xd9;
    *(uint64_t*)0x7fff001fed88 = v7999;

    // 0x1804309f7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8077;

    // 0x1804309fd: and ebx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t815;

    // 0x180430a03: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t816;
    *(uint8_t*)0x7fff001fee16 = t817;
    *(uint8_t*)0x7fff001fee15 = t818;
    *(uint8_t*)0x7fff001fee14 = t819;
    *(uint8_t*)0x7fff001fee13 = t820;
    *(uint8_t*)0x7fff001fee12 = t821;
    *(uint8_t*)0x7fff001fee11 = t822;
    *(uint64_t*)0x7fff001fee10 = v8098;

    // 0x180430a8c: cmp r10, rcx
    *(bytes<0>*)<sym> = t823;

    // 0x180430a92: mov esi, eax
    *(bytes<0>*)<sym> = t824;

    // 0x180430a94: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t825;
    *(uint32_t*)0x7fff001fed48 = t824;

    // 0x180430ac9: and r12d, r15d
    *(bytes<0>*)<sym> = t826;

    // 0x180430adb: cmp r10, rcx
    *(bytes<0>*)<sym> = t827;

    // 0x180430ae4: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8375;

    // 0x180430b24: cmp r10, rax
    *(bytes<0>*)<sym> = t828;

    // 0x180430b2f: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t829;
    *(uint32_t*)0x7fff001fed4c = t830;

    // 0x180430b35: mov eax, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x180430b37: and eax, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x180430b39: and eax, r12d
    *(bytes<0>*)<sym> = t833;

    // 0x180430b3f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t834;
    *(uint8_t*)0x7fff001fedd6 = t835;
    *(uint8_t*)0x7fff001fedd5 = t836;
    *(uint8_t*)0x7fff001fedd4 = t837;
    *(uint8_t*)0x7fff001fedd3 = t838;
    *(uint8_t*)0x7fff001fedd2 = t839;
    *(uint8_t*)0x7fff001fedd1 = t840;
    *(uint64_t*)0x7fff001fedd0 = v8481;

    // 0x180430b6f: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t841;
    *(uint8_t*)0x7fff001feda6 = t842;
    *(uint8_t*)0x7fff001feda5 = t843;
    *(uint8_t*)0x7fff001feda4 = t844;
    *(uint8_t*)0x7fff001feda3 = t845;
    *(uint8_t*)0x7fff001feda2 = t846;
    *(uint8_t*)0x7fff001feda1 = t847;
    *(uint64_t*)0x7fff001feda0 = v8550;

    // 0x180430b7c: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x3;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint8_t*)0x7fff001fed9b = 0x6d;
    *(uint8_t*)0x7fff001fed9a = 0x8a;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v7551;

    // 0x180430ba6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xc0;
    *(uint8_t*)0x7fff001fed96 = 0x34;
    *(uint8_t*)0x7fff001fed95 = 0x6d;
    *(uint8_t*)0x7fff001fed94 = 0xe2;
    *(uint8_t*)0x7fff001fed93 = 0x9;
    *(uint8_t*)0x7fff001fed92 = 0x42;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v8633;

    // 0x180430bcd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t848;
    *(uint8_t*)0x7fff001fedc6 = t849;
    *(uint8_t*)0x7fff001fedc5 = t850;
    *(uint8_t*)0x7fff001fedc4 = t851;
    *(uint8_t*)0x7fff001fedc3 = t852;
    *(uint8_t*)0x7fff001fedc2 = t853;
    *(uint8_t*)0x7fff001fedc1 = t854;
    *(uint64_t*)0x7fff001fedc0 = v8698;

    // 0x180430bfb: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180430c03: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180430c2f: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180430cac: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180430cb4: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180430ce9: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180430d01: mov qword ptr [r11 + r9], rbx
    *(uint64_t*)0x7fff001fed10 = v9164;

    // 0x180430d19: movdqu xmmword ptr [r11 + r9], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x180430d2e: mov qword ptr [r13 + r9], r11
    *(uint8_t*)0x7fff001fed17 = t855;
    *(uint8_t*)0x7fff001fed16 = t856;
    *(uint8_t*)0x7fff001fed15 = t857;
    *(uint8_t*)0x7fff001fed14 = t858;
    *(uint8_t*)0x7fff001fed13 = t859;
    *(uint8_t*)0x7fff001fed12 = t860;
    *(uint8_t*)0x7fff001fed11 = t861;
    *(uint64_t*)0x7fff001fed10 = v9204;

    // 0x180430dc8: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8968;

    // 0x180430dda: add edx, 0x248
    *(bytes<0>*)<sym> = t862;

    // 0x180430de6: and edx, r8d
    *(bytes<0>*)<sym> = t863;

    // 0x180430de9: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t864;

    // 0x180430df0: adc esi, 0
    *(bytes<0>*)<sym> = t865;

    // 0x180430df3: and r8d, esi
    *(bytes<0>*)<sym> = t866;

    // 0x180430dfd: cmp r8d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t867;

    // 0x180430e19: movzx esi, sil
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x180430e5d: cmp r9d, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180430e77: cmp edi, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180430e88: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t870;
    *(uint8_t*)0x7fff001fee46 = t871;
    *(uint8_t*)0x7fff001fee45 = t872;
    *(uint8_t*)0x7fff001fee44 = t873;
    *(uint8_t*)0x7fff001fee43 = t874;
    *(uint8_t*)0x7fff001fee42 = t875;
    *(uint8_t*)0x7fff001fee41 = t876;
    *(uint64_t*)0x7fff001fee40 = v9705;

    // 0x180430e8c: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t877;
    *(uint8_t*)0x7fff001fee7e = t878;
    *(uint8_t*)0x7fff001fee7d = t879;
    *(uint8_t*)0x7fff001fee7c = t880;
    *(uint8_t*)0x7fff001fee7b = t881;
    *(uint8_t*)0x7fff001fee7a = t882;
    *(uint8_t*)0x7fff001fee79 = t883;
    *(uint64_t*)0x7fff001fee78 = v9408;

    // 0x180430e91: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t884;
    *(uint8_t*)0x7fff001feebe = t885;
    *(uint8_t*)0x7fff001feebd = t886;
    *(uint8_t*)0x7fff001feebc = t887;
    *(uint8_t*)0x7fff001feebb = t888;
    *(uint8_t*)0x7fff001feeba = t889;
    *(uint8_t*)0x7fff001feeb9 = t890;
    *(uint64_t*)0x7fff001feeb8 = v9635;

    // 0x180430ef5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v9825;

    // 0x180430f40: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t891;
    *(uint8_t*)0x7fff001feec6 = t892;
    *(uint8_t*)0x7fff001feec5 = t893;
    *(uint8_t*)0x7fff001feec4 = t894;
    *(uint8_t*)0x7fff001feec3 = t895;
    *(uint8_t*)0x7fff001feec2 = t896;
    *(uint8_t*)0x7fff001feec1 = t897;
    *(uint64_t*)0x7fff001feec0 = v9980;

    // 0x180430f55: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t898;
    *(uint8_t*)0x7fff001fedfe = t899;
    *(uint8_t*)0x7fff001fedfd = t900;
    *(uint8_t*)0x7fff001fedfc = t901;
    *(uint8_t*)0x7fff001fedfb = t902;
    *(uint8_t*)0x7fff001fedfa = t903;
    *(uint8_t*)0x7fff001fedf9 = t904;
    *(uint64_t*)0x7fff001fedf8 = v10010;

    // 0x180430fa1: or edx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t905;

    // 0x180430fa7: mov eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t706;

    // 0x180430fb0: or edx, eax
    *(bytes<0>*)<sym> = t906;

    // 0x180430fd9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t907;
    *(uint8_t*)0x7fff001fedee = t908;
    *(uint8_t*)0x7fff001feded = t909;
    *(uint8_t*)0x7fff001fedec = t910;
    *(uint8_t*)0x7fff001fedeb = t911;
    *(uint8_t*)0x7fff001fedea = t912;
    *(uint8_t*)0x7fff001fede9 = t913;
    *(uint64_t*)0x7fff001fede8 = v10162;

    // 0x180430fe2: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t914;
    *(uint8_t*)0x7fff001feee6 = t915;
    *(uint8_t*)0x7fff001feee5 = t916;
    *(uint8_t*)0x7fff001feee4 = t917;
    *(uint8_t*)0x7fff001feee3 = t918;
    *(uint8_t*)0x7fff001feee2 = t919;
    *(uint8_t*)0x7fff001feee1 = t920;
    *(uint64_t*)0x7fff001feee0 = v10067;

    // 0x18043107e: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t921;
    *(uint8_t*)0x7fff001fef0e = t922;
    *(uint8_t*)0x7fff001fef0d = t923;
    *(uint8_t*)0x7fff001fef0c = t924;
    *(uint8_t*)0x7fff001fef0b = t925;
    *(uint8_t*)0x7fff001fef0a = t926;
    *(uint8_t*)0x7fff001fef09 = t927;
    *(uint64_t*)0x7fff001fef08 = v10382;

    // 0x1804310a9: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t928;
    *(uint8_t*)0x7fff001fef36 = t929;
    *(uint8_t*)0x7fff001fef35 = t930;
    *(uint8_t*)0x7fff001fef34 = t931;
    *(uint8_t*)0x7fff001fef33 = t932;
    *(uint8_t*)0x7fff001fef32 = t933;
    *(uint8_t*)0x7fff001fef31 = t934;
    *(uint64_t*)0x7fff001fef30 = v10417;

    // 0x1804310b5: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t935;
    *(uint8_t*)0x7fff001fef3e = t936;
    *(uint8_t*)0x7fff001fef3d = t937;
    *(uint8_t*)0x7fff001fef3c = t938;
    *(uint8_t*)0x7fff001fef3b = t939;
    *(uint8_t*)0x7fff001fef3a = t940;
    *(uint8_t*)0x7fff001fef39 = t941;
    *(uint64_t*)0x7fff001fef38 = v10432;

    // 0x1804310d8: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t942;
    *(uint8_t*)0x7fff001fef66 = t943;
    *(uint8_t*)0x7fff001fef65 = t944;
    *(uint8_t*)0x7fff001fef64 = t945;
    *(uint8_t*)0x7fff001fef63 = t946;
    *(uint8_t*)0x7fff001fef62 = t947;
    *(uint8_t*)0x7fff001fef61 = t948;
    *(uint64_t*)0x7fff001fef60 = v10469;

    // 0x180431121: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t949;
    *(uint8_t*)0x7fff001fef7e = t950;
    *(uint8_t*)0x7fff001fef7d = t951;
    *(uint8_t*)0x7fff001fef7c = t952;
    *(uint8_t*)0x7fff001fef7b = t953;
    *(uint8_t*)0x7fff001fef7a = t954;
    *(uint8_t*)0x7fff001fef79 = t955;
    *(uint64_t*)0x7fff001fef78 = v10560;

    // 0x18043119b: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10724;

    // 0x1804311cd: and eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t956;

    // 0x1804311d7: mov ebx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t830;

    // 0x1804311dd: and ebx, r10d
    *(bytes<0>*)<sym> = t957;

    // 0x1804311e0: and eax, ebx
    *(bytes<0>*)<sym> = t958;

    // 0x180431224: and r9d, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t959;

    // 0x180431232: and r10d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t960;

    // 0x180431239: and r10d, r9d
    *(bytes<0>*)<sym> = t961;

    // 0x180431252: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10913;

    // 0x18043125a: mov qword ptr [r12 + 0x188], r10
    *(uint64_t*)0x7fff001fefc8 = v10921;

    // 0x1804312c3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t962;
    *(uint8_t*)0x7fff001fefde = t963;
    *(uint8_t*)0x7fff001fefdd = t964;
    *(uint8_t*)0x7fff001fefdc = t965;
    *(uint8_t*)0x7fff001fefdb = t966;
    *(uint8_t*)0x7fff001fefda = t967;
    *(uint8_t*)0x7fff001fefd9 = t968;
    *(uint64_t*)0x7fff001fefd8 = v11035;

    // 0x180431329: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t969;
    *(uint8_t*)0x7fff001fefe6 = t970;
    *(uint8_t*)0x7fff001fefe5 = t971;
    *(uint8_t*)0x7fff001fefe4 = t972;
    *(uint8_t*)0x7fff001fefe3 = t973;
    *(uint8_t*)0x7fff001fefe2 = t974;
    *(uint8_t*)0x7fff001fefe1 = t975;
    *(uint64_t*)0x7fff001fefe0 = v11136;

    // 0x18043136e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11191;

    // 0x1804313bd: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v11266;

    // 0x1803fb22f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb234;

    // 0x1803fb23c: call 0x1802074ae
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x1803fb241;

    // 0x1802074ae: push r15
    *(uint8_t*)0x7fff001feff7 = t976;
    *(uint8_t*)0x7fff001feff6 = t977;
    *(uint8_t*)0x7fff001feff5 = t978;
    *(uint8_t*)0x7fff001feff4 = t979;
    *(uint8_t*)0x7fff001feff3 = t980;
    *(uint8_t*)0x7fff001feff2 = t981;
    *(uint8_t*)0x7fff001feff1 = t982;
    *(uint64_t*)0x7fff001feff0 = v11515;

    // 0x1802074b0: push r14
    *(uint8_t*)0x7fff001fefef = t983;
    *(uint8_t*)0x7fff001fefee = t984;
    *(uint8_t*)0x7fff001fefed = t985;
    *(uint8_t*)0x7fff001fefec = t986;
    *(uint8_t*)0x7fff001fefeb = t987;
    *(uint8_t*)0x7fff001fefea = t988;
    *(uint8_t*)0x7fff001fefe9 = t989;
    *(uint64_t*)0x7fff001fefe8 = v11519;

    // 0x1802074b2: push r13
    *(uint8_t*)0x7fff001fefe7 = t990;
    *(uint8_t*)0x7fff001fefe6 = t991;
    *(uint8_t*)0x7fff001fefe5 = t992;
    *(uint8_t*)0x7fff001fefe4 = t993;
    *(uint8_t*)0x7fff001fefe3 = t994;
    *(uint8_t*)0x7fff001fefe2 = t995;
    *(uint8_t*)0x7fff001fefe1 = t996;
    *(uint64_t*)0x7fff001fefe0 = v11539;

    // 0x1802074b4: push r12
    *(uint8_t*)0x7fff001fefdf = t997;
    *(uint8_t*)0x7fff001fefde = t998;
    *(uint8_t*)0x7fff001fefdd = t999;
    *(uint8_t*)0x7fff001fefdc = t1000;
    *(uint8_t*)0x7fff001fefdb = t1001;
    *(uint8_t*)0x7fff001fefda = t1002;
    *(uint8_t*)0x7fff001fefd9 = t1003;
    *(uint64_t*)0x7fff001fefd8 = v11529;

    // 0x1802074b6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1004;
    *(uint8_t*)0x7fff001fefd6 = t1005;
    *(uint8_t*)0x7fff001fefd5 = t1006;
    *(uint8_t*)0x7fff001fefd4 = t1007;
    *(uint8_t*)0x7fff001fefd3 = t1008;
    *(uint8_t*)0x7fff001fefd2 = t1009;
    *(uint8_t*)0x7fff001fefd1 = t1010;
    *(uint64_t*)0x7fff001fefd0 = v11535;

    // 0x1802074b7: push rdi
    *(uint8_t*)0x7fff001fefcf = t1011;
    *(uint8_t*)0x7fff001fefce = t1012;
    *(uint8_t*)0x7fff001fefcd = t1013;
    *(uint8_t*)0x7fff001fefcc = t1014;
    *(uint8_t*)0x7fff001fefcb = t1015;
    *(uint8_t*)0x7fff001fefca = t1016;
    *(uint8_t*)0x7fff001fefc9 = t1017;
    *(uint64_t*)0x7fff001fefc8 = v11493;

    // 0x1802074b8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1018;
    *(uint8_t*)0x7fff001fefc6 = t1019;
    *(uint8_t*)0x7fff001fefc5 = t1020;
    *(uint8_t*)0x7fff001fefc4 = t1021;
    *(uint8_t*)0x7fff001fefc3 = t1022;
    *(uint8_t*)0x7fff001fefc2 = t1023;
    *(uint8_t*)0x7fff001fefc1 = t1024;
    *(uint64_t*)0x7fff001fefc0 = v11549;

    // 0x1802074b9: push rbx
    *(uint8_t*)0x7fff001fefbf = t1025;
    *(uint8_t*)0x7fff001fefbe = t1026;
    *(uint8_t*)0x7fff001fefbd = t1027;
    *(uint8_t*)0x7fff001fefbc = t1028;
    *(uint8_t*)0x7fff001fefbb = t1029;
    *(uint8_t*)0x7fff001fefba = t1030;
    *(uint8_t*)0x7fff001fefb9 = t1031;
    *(uint64_t*)0x7fff001fefb8 = v11527;

    // 0x18020751b: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180207545: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180207577: cmp r13, r10
    *(bytes<0>*)<sym> = t1032;

    // 0x18020757a: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fefb7 = t1033;
    *(uint8_t*)0x7fff001fefb6 = t1034;
    *(uint8_t*)0x7fff001fefb5 = t1035;
    *(uint8_t*)0x7fff001fefb4 = t1036;
    *(uint8_t*)0x7fff001fefb3 = t1037;
    *(uint8_t*)0x7fff001fefb2 = t1038;
    *(uint8_t*)0x7fff001fefb1 = t1039;
    *(uint64_t*)0x7fff001fefb0 = v11815;

    // 0x180207583: cmp rax, rcx
    *(bytes<0>*)<sym> = t1040;

    // 0x18020758a: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fefaf = t1041;
    *(uint8_t*)0x7fff001fefae = t1042;
    *(uint8_t*)0x7fff001fefad = t1043;
    *(uint8_t*)0x7fff001fefac = t1044;
    *(uint8_t*)0x7fff001fefab = t1045;
    *(uint8_t*)0x7fff001fefaa = t1046;
    *(uint8_t*)0x7fff001fefa9 = t1047;
    *(uint64_t*)0x7fff001fefa8 = v11499;

    // 0x1802075cc: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x20;
    *(uint8_t*)0x7fff001fef79 = 0x75;
    *(uint64_t*)0x7fff001fef78 = 0x1802075cf;

    // 0xf78b6ba4f057d298: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0xf78b6ba4f057d29a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0xf78b6ba4f057d29c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0xf78b6ba4f057d29e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0xf78b6ba4f057d2a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0xf78b6ba4f057d2a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0xf78b6ba4f057d2a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0xf78b6ba4f057d2a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0xf78b6ba4f057d2a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0xf78b6ba4f057d2aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0xf78b6ba4f057d2ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0xf78b6ba4f057d2ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xf78b6ba4f057d2b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xf78b6ba4f057d2b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0xf78b6ba4f057d2b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0xf78b6ba4f057d2b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0xf78b6ba4f057d2b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0xf78b6ba4f057d2ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0xf78b6ba4f057d2bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0xf78b6ba4f057d2be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0xf78b6ba4f057d2c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0xf78b6ba4f057d2c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0xf78b6ba4f057d2c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0xf78b6ba4f057d2c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0xf78b6ba4f057d2c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xf78b6ba4f057d2ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xf78b6ba4f057d2cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xf78b6ba4f057d2ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xf78b6ba4f057d2d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xf78b6ba4f057d2d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xf78b6ba4f057d2d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xf78b6ba4f057d2d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xf78b6ba4f057d2d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xf78b6ba4f057d2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xf78b6ba4f057d2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xf78b6ba4f057d2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xf78b6ba4f057d2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xf78b6ba4f057d2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xf78b6ba4f057d2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xf78b6ba4f057d2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xf78b6ba4f057d2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;
```
