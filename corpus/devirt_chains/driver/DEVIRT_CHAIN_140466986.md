# Devirtualized pseudocode — chain driver_140466986

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140466986` |
| seed | `0x1e8c71681cc4d5df` |
| insns_emulated | `1767` |
| expected_insns | `1671` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400f8723` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1597 |
| raw mem_writes | 1556 |
| stmts after lifting | 3153 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 846 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xf35ff34b19ef847a
   rcx = 0x612e3e3a
   rdx = 0x0
   r12 = 0x7fff001ff040
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x1400f8723
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2983)
    t2 = zext<?>(v2986)
    t3 = zext<?>(v2994)
    t4 = zext<?>(v3014)
    t5 = zext<?>(v3017)
    t6 = zext<?>(v3026)
    t7 = zext<?>(v3037)
    t8 = (v3058 >> 0x18)
    t9 = (v3067 >> 0x17)
   t10 = zext<?>(v3076)
   t11 = zext<?>(v3084)
   t12 = zext<?>(v3095)
   t13 = concat(0x0, ((v3112 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3120)
   t15 = zext<?>(v3131)
   t16 = concat(0x0, (((~(v3149) & ~(v3153)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3157)
   t18 = zext<?>(v3179)
   t19 = zext<?>(v3195)
   t20 = (v3210 << 0x18)
   t21 = (v3212 | v3045)
   t22 = (v3239 >> 0x30)
   t23 = (v3226 >> 0x2f)
   t24 = zext<?>(v3255)
   t25 = zext<?>(v3263)
   t26 = zext<?>(v3272)
   t27 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, ((v3309 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3313)
   t30 = zext<?>(v3321)
   t31 = concat(0x0, (((~(v3338) & ~(v3342)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3353)
   t33 = concat(0x0, ((v3359 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3363)
   t35 = zext<?>(v3371)
   t36 = zext<?>(v3379)
   t37 = zext<?>(v3388)
   t38 = zext<?>(v3397)
   t39 = zext<?>(v3406)
   t40 = (v3407 << 0x30)
   t41 = (v3219 & v3422)
   t42 = (v3424 | v3415)
   t43 = (v3431 >> 0x21)
   t44 = (v4152 ^ v4148)
   t45 = (v4154 * v4148)
   t46 = (v4165 >> 0x3c)
   t47 = (v4174 >> 0x20)
   t48 = (v4176 >> (zext<64>(extract<7:0>(v4167)) & 0x3f))
   t49 = (v4183 ^ v4161)
   t50 = (v4215 * v4148)
   t51 = (v4228 ^ v4226)
   t52 = (v4232 * v4226)
   t53 = (v4243 >> 0x3c)
   t54 = (v4252 >> 0x20)
   t55 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t56 = (v4261 ^ v4239)
   t57 = (v4268 * v4226)
   t58 = (v4222 ^ v4275)
   t59 = (v4288 ^ v4286)
   t60 = (v4290 * v4286)
   t61 = (v4301 >> 0x3c)
   t62 = (v4310 >> 0x20)
   t63 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t64 = (v4326 + v4279)
   t65 = (v4319 ^ v4297)
   t66 = (v4336 * v4286)
   t67 = (v4343 ^ v4275)
   t68 = (v4356 ^ v4354)
   t69 = (v4358 * v4354)
   t70 = (v4369 >> 0x3c)
   t71 = (v4378 >> 0x20)
   t72 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t73 = (v4394 ^ v4347)
   t74 = (v4387 ^ v4365)
   t75 = (v4403 * v4354)
   t76 = (v4410 ^ v4275)
   t77 = (v4421 ^ v4414)
   t78 = (v4423 | v4396)
   t79 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
   t80 = (v4463 ^ v4461)
   t81 = (v4465 * v4461)
   t82 = (v4476 >> 0x3c)
   t83 = (v4485 >> 0x20)
   t84 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t85 = (v4494 ^ v4472)
   t86 = (v4501 * v4461)
   t87 = (v4508 ^ v4275)
   t88 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t89 = (v4544 ^ v4542)
   t90 = (v4546 * v4542)
   t91 = (v4557 >> 0x3c)
   t92 = (v4566 >> 0x20)
   t93 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t94 = zext<?>(v4703)
   t95 = (v4575 ^ v4553)
   t96 = (v4724 * v4542)
   t97 = (v4737 ^ v4735)
   t98 = (v4739 * v4735)
   t99 = (v4750 >> 0x3c)
  t100 = (v4759 >> 0x20)
  t101 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
  t102 = (v4768 ^ v4746)
  t103 = (v4775 * v4735)
  t104 = (v4731 ^ v4782)
  t105 = (v4795 ^ v4793)
  t106 = (v4797 * v4793)
  t107 = (v4808 >> 0x3c)
  t108 = (v4817 >> 0x20)
  t109 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
  t110 = (v4833 ^ v4786)
  t111 = (v4826 ^ v4804)
  t112 = (v4842 * v4793)
  t113 = (v4849 ^ v4782)
  t114 = (v4540 ^ v4860)
  t115 = (v4862 * v4860)
  t116 = (v4873 >> 0x3c)
  t117 = (v4882 >> 0x20)
  t118 = (v4884 >> (zext<64>(extract<7:0>(v4875)) & 0x3f))
  t119 = (v4898 ^ v4853)
  t120 = (v4900 | v4835)
  t121 = (v4891 ^ v4869)
  t122 = (v4914 * v4860)
  t123 = (v4921 ^ v4782)
  t124 = (v4932 ^ v4925)
  t125 = (v4328 * v4711)
  t126 = (v4984 - v4941)
  t127 = (v4934 | v4907)
  t128 = concat(0x0, ((v5003 == 0) ? 0x1 : 0x0))
  t129 = zext<?>(v5016)
  t130 = -(v5100)
  t131 = (v5373 - v5183)
  t132 = (v5598 - v5183)
  t133 = (v5620 ^ v5616)
  t134 = (v5622 * v5616)
  t135 = (v5633 >> 0x3c)
  t136 = (v5642 >> 0x20)
  t137 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t138 = (v5658 + v5608)
  t139 = (v5651 ^ v5629)
  t140 = (v5668 * v5616)
  t141 = (v5681 ^ v5679)
  t142 = (v5683 * v5679)
  t143 = (v5694 >> 0x3c)
  t144 = (v5703 >> 0x20)
  t145 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
  t146 = (v5712 ^ v5690)
  t147 = (v5719 * v5679)
  t148 = (v5675 ^ v5726)
  t149 = (v5737 ^ v5730)
  t150 = (v5748 ^ v5746)
  t151 = (v5750 * v5746)
  t152 = (v5761 >> 0x3c)
  t153 = (v5770 >> 0x20)
  t154 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t155 = (v5779 ^ v5757)
  t156 = (v5786 * v5746)
  t157 = (v5793 ^ v5726)
  t158 = (v5806 ^ v5804)
  t159 = (v5808 * v5804)
  t160 = (v5819 >> 0x3c)
  t161 = (v5828 >> 0x20)
  t162 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
  t163 = (v5844 ^ v5797)
  t164 = (v5846 | v5739)
  t165 = (v5837 ^ v5815)
  t166 = (v5860 * v5804)
  t167 = (v5867 ^ v5726)
  t168 = (v5878 ^ v5871)
  t169 = (v5912 - v5904)
  t170 = (v5880 | v5853)
  t171 = concat(0x0, ((v5951 == 1) ? 0x1 : 0x0))
  t172 = (v5957 ^ v5955)
  t173 = (v5959 * v5955)
  t174 = (v5970 >> 0x3c)
  t175 = (v5979 >> 0x20)
  t176 = (v5981 >> (zext<64>(extract<7:0>(v5972)) & 0x3f))
  t177 = zext<?>(v5997)
  t178 = zext<?>(v6006)
  t179 = zext<?>(v6015)
  t180 = (v5988 ^ v5966)
  t181 = (v6031 * v6038)
  t182 = (v6040 ^ v5726)
  t183 = (v6044 - v5183)
  t184 = (v6094 + v6086)
  t185 = (v5904 + v4593)
  t186 = (v6120 + v6112)
  t187 = (v4606 - v6187)
  t188 = (v6196 + v6204)
  t189 = (v6187 + v6241)
  t190 = (v6247 - v6245)
  t191 = (v6177 + v6249)
  t192 = (v6273 - v6187)
  t193 = (v6281 - v6241)
  t194 = (v6319 + v6204)
  t195 = (v6351 + v6343)
  t196 = (v6391 - v6384)
  t197 = (v6393 + v6401)
  t198 = zext<?>(v6426)
  t199 = zext<?>(v6436)
  t200 = zext<?>(v6439)
  t201 = zext<?>(v6452)
  t202 = (v6440 << 0x18)
  t203 = (v6460 | v6467)
  t204 = zext<?>(v6476)
  t205 = concat(0x0, (((~(v6493) & ~(v6497)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6501)
  t207 = zext<?>(v6510)
  t208 = zext<?>(v6521)
  t209 = zext<?>(v6529)
  t210 = zext<?>(v6538)
  t211 = concat(0x0, ((v6559 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6563)
  t213 = concat(0x0, (((~(v6580) & ~(v6584)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6588)
  t215 = concat(extract<63:16>(v6589), (extract<15:0>(v6588) - zext<?>(v6598)))
  t216 = (v6469 & v6629)
  t217 = zext<?>(v6638)
  t218 = (v6639 << 0x30)
  t219 = (v6647 + v6654)
  t220 = (v6384 + v6413)
  t221 = (v6631 - v6664)
  t222 = (v6656 + v6672)
  t223 = (v6403 - v6413)
  t224 = (v6716 + v6708)
  t225 = (v6757 - v6749)
  t226 = (v6759 + v6767)
  t227 = (v6800 >> 0x1f)
  t228 = (v6809 - v6749)
  t229 = (v6811 - v6779)
  t230 = (v6819 + v6767)
  t231 = (v6769 - v6779)
  t232 = (v6779 + v6749)
  t233 = (v6871 + v6863)
  t234 = concat(extract<63:8>(v6885), 0x1)
  t235 = -(v6993)
  t236 = (v7005 + v6993)
  t237 = (v7039 & v6798)
  t238 = (v7047 - v6802)
  t239 = (v7064 + v6802)
  t240 = (v7089 - v7087)
  t241 = (v7087 + v7099)
  t242 = (v7049 - v7103)
  t243 = (v7091 - v7127)
  t244 = (v7149 - v7119)
  t245 = (v7216 + v7214)
  t246 = (v7226 + v7218)
  t247 = (v7362 * v7364)
  t248 = (v7370 * v7364)
  t249 = (v7376 + v7372)
  t250 = (v7412 + v7402)
  t251 = (v7450 + v7440)
  t252 = (v7472 + v7464)
  t253 = (v7366 + v4107)
  t254 = (v7542 + v7534)
  t255 = (v7544 + v6922)
  t256 = (v7995 ^ v7993)
  t257 = (v7997 * v7993)
  t258 = (v8008 >> 0x3c)
  t259 = (v8017 >> 0x20)
  t260 = (v8019 >> (zext<64>(extract<7:0>(v8010)) & 0x3f))
  t261 = (v8035 ^ v8033)
  t262 = (v8037 * v8033)
  t263 = (v8048 >> 0x3c)
  t264 = (v8057 >> 0x20)
  t265 = (v8059 >> (zext<64>(extract<7:0>(v8050)) & 0x3f))
  t266 = (v8026 ^ v8004)
  t267 = (v8073 * v7993)
  t268 = (v8066 ^ v8044)
  t269 = (v8084 * v8033)
  t270 = (v8080 ^ v8091)
  t271 = (v8102 + v8095)
  t272 = (v8114 ^ v8112)
  t273 = (v8116 * v8112)
  t274 = (v8127 >> 0x3c)
  t275 = (v8136 >> 0x20)
  t276 = (v8138 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t277 = (v8145 ^ v8123)
  t278 = (v8152 * v8112)
  t279 = (v8159 ^ v8091)
  t280 = (v8170 ^ v8163)
  t281 = (v8181 ^ v8179)
  t282 = (v8183 * v8179)
  t283 = (v8194 >> 0x3c)
  t284 = (v8203 >> 0x20)
  t285 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t286 = (v8212 ^ v8190)
  t287 = (v8219 * v8179)
  t288 = (v8226 ^ v8091)
  t289 = (v8237 ^ v8230)
  t290 = (v8239 | v8172)
  t291 = concat(0x0, ((v8273 == 1) ? 0x1 : 0x0))
  t292 = (v7955 ^ v8277)
  t293 = (v8279 * v8277)
  t294 = (v8290 >> 0x3c)
  t295 = (v8299 >> 0x20)
  t296 = (v8301 >> (zext<64>(extract<7:0>(v8292)) & 0x3f))
  t297 = (v8308 ^ v8286)
  t298 = (v8315 * v8277)
  t299 = (v8322 ^ v8091)
  t300 = concat(0x0, ((v8348 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v8352)
  t302 = (v8353 * v8104)
  t303 = (v8368 ^ v8366)
  t304 = (v8370 * v8366)
  t305 = (v8381 >> 0x3c)
  t306 = (v8390 >> 0x20)
  t307 = (v8392 >> (zext<64>(extract<7:0>(v8383)) & 0x3f))
  t308 = (v8408 ^ v8406)
  t309 = (v8410 * v8406)
  t310 = (v8421 >> 0x3c)
  t311 = (v8430 >> 0x20)
  t312 = (v8432 >> (zext<64>(extract<7:0>(v8423)) & 0x3f))
  t313 = (v8399 ^ v8377)
  t314 = (v8446 * v8366)
  t315 = (v8439 ^ v8417)
  t316 = (v8457 * v8406)
  t317 = (v8464 ^ v8453)
  t318 = (v8475 ^ v8468)
  t319 = (v8486 ^ v8484)
  t320 = (v8488 * v8484)
  t321 = (v8499 >> 0x3c)
  t322 = (v8508 >> 0x20)
  t323 = (v8510 >> (zext<64>(extract<7:0>(v8501)) & 0x3f))
  t324 = (v8517 ^ v8495)
  t325 = (v8524 * v8484)
  t326 = (v8531 ^ v8453)
  t327 = (v8542 ^ v8535)
  t328 = (v8553 ^ v8551)
  t329 = (v8555 * v8551)
  t330 = (v8566 >> 0x3c)
  t331 = (v8575 >> 0x20)
  t332 = (v8577 >> (zext<64>(extract<7:0>(v8568)) & 0x3f))
  t333 = (v8544 | v8477)
  t334 = (v8584 ^ v8562)
  t335 = (v8598 * v8551)
  t336 = (v8605 ^ v8453)
  t337 = (v8616 ^ v8609)
  t338 = (v8634 - v8360)
  t339 = (v8636 + 0x96a66)
  t340 = (v8618 | v8591)
  t341 = concat(0x0, ((v8674 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v8684)
  t343 = (v8707 ^ v8705)
  t344 = (v8709 * v8705)
  t345 = (v8720 >> 0x3c)
  t346 = (v8729 >> 0x20)
  t347 = (v8731 >> (zext<64>(extract<7:0>(v8722)) & 0x3f))
  t348 = (v8738 ^ v8716)
  t349 = (v8745 * v8705)
  t350 = (v8752 ^ v8453)
  t351 = (v8665 + v8360)
  t352 = (v8782 - v8774)
  t353 = (v8792 + v8784)
  t354 = (v8819 ^ v8817)
  t355 = (v8821 * v8817)
  t356 = (v8832 >> 0x3c)
  t357 = (v8841 >> 0x20)
  t358 = (v8843 >> (zext<64>(extract<7:0>(v8834)) & 0x3f))
  t359 = (v8794 * v8692)
  t360 = (v8857 + v8774)
  t361 = (v8850 ^ v8828)
  t362 = (v8869 * v8817)
  t363 = (v8882 ^ v8880)
  t364 = (v8884 * v8880)
  t365 = (v8895 >> 0x3c)
  t366 = (v8904 >> 0x20)
  t367 = (v8906 >> (zext<64>(extract<7:0>(v8897)) & 0x3f))
  t368 = (v8913 ^ v8891)
  t369 = (v8920 * v8880)
  t370 = (v8876 ^ v8927)
  t371 = (v8940 ^ v8938)
  t372 = (v8942 * v8938)
  t373 = (v8953 >> 0x3c)
  t374 = (v8962 >> 0x20)
  t375 = (v8964 >> (zext<64>(extract<7:0>(v8955)) & 0x3f))
  t376 = (v8978 ^ v8931)
  t377 = (v8971 ^ v8949)
  t378 = (v9000 * v8938)
  t379 = (v9007 ^ v8927)
  t380 = (v9018 ^ v9011)
  t381 = (v9047 - v8861)
  t382 = (v9074 | v9020)
  t383 = concat(0x0, ((v9081 == 1) ? 0x1 : 0x0))
  t384 = (v9094 ^ v9092)
  t385 = (v9096 * v9092)
  t386 = (v9107 >> 0x3c)
  t387 = (v9116 >> 0x20)
  t388 = (v9118 >> (zext<64>(extract<7:0>(v9109)) & 0x3f))
  t389 = (v9125 ^ v9103)
  t390 = (v9132 * v9092)
  t391 = (v9139 ^ v8927)
  t392 = (v9150 ^ v9143)
  t393 = concat(0x0, ((v9157 == 1) ? 0x1 : 0x0))
  t394 = (v8815 ^ v9196)
  t395 = (v9198 * v9196)
  t396 = (v9209 >> 0x3c)
  t397 = (v9218 >> 0x20)
  t398 = (v9220 >> (zext<64>(extract<7:0>(v9211)) & 0x3f))
  t399 = (v9227 ^ v9205)
  t400 = (v9234 * v9196)
  t401 = (v9241 ^ v8927)
  t402 = (v9263 - v8861)
  t403 = (v9285 ^ v9283)
  t404 = (v9287 * v9283)
  t405 = (v9298 >> 0x3c)
  t406 = (v9307 >> 0x20)
  t407 = (v9309 >> (zext<64>(extract<7:0>(v9300)) & 0x3f))
  t408 = (v9323 + v9273)
  t409 = (v9316 ^ v9294)
  t410 = (v9333 * v9283)
  t411 = (v9346 ^ v9344)
  t412 = (v9348 * v9344)
  t413 = (v9359 >> 0x3c)
  t414 = (v9368 >> 0x20)
  t415 = (v9370 >> (zext<64>(extract<7:0>(v9361)) & 0x3f))
  t416 = (v9377 ^ v9355)
  t417 = (v9384 * v9344)
  t418 = (v9391 ^ v9340)
  t419 = (v9402 ^ v9395)
  t420 = (v9413 ^ v9411)
  t421 = (v9415 * v9411)
  t422 = (v9426 >> 0x3c)
  t423 = (v9435 >> 0x20)
  t424 = (v9437 >> (zext<64>(extract<7:0>(v9428)) & 0x3f))
  t425 = (v9444 ^ v9422)
  t426 = (v9451 * v9411)
  t427 = (v9458 ^ v9340)
  t428 = (v9471 ^ v9469)
  t429 = (v9473 * v9469)
  t430 = (v9484 >> 0x3c)
  t431 = (v9493 >> 0x20)
  t432 = (v9495 >> (zext<64>(extract<7:0>(v9486)) & 0x3f))
  t433 = (v9509 ^ v9462)
  t434 = (v9511 | v9404)
  t435 = (v9502 ^ v9480)
  t436 = (v9525 * v9469)
  t437 = (v9532 ^ v9340)
  t438 = (v9543 ^ v9536)
  t439 = (v9597 - v9589)
  t440 = (v9545 | v9518)
  t441 = concat(0x0, ((v9636 == 1) ? 0x1 : 0x0))
  t442 = (v9281 ^ v9642)
  t443 = (v9644 * v9642)
  t444 = (v9655 >> 0x3c)
  t445 = (v9664 >> 0x20)
  t446 = (v9666 >> (zext<64>(extract<7:0>(v9657)) & 0x3f))
  t447 = (v9673 ^ v9651)
  t448 = (v9698 * v9642)
  t449 = (v9705 ^ v9340)
  t450 = (v9727 - v8861)
  t451 = (v9761 + v9753)
  t452 = (v9589 + v9773)
  t453 = (v9802 + v9794)
  t454 = zext<?>(v9837)
  t455 = zext<?>(v9840)
  t456 = zext<?>(v9848)
  t457 = zext<?>(v9851)
  t458 = zext<?>(v9859)
  t459 = zext<?>(v9868)
  t460 = zext<?>(v9871)
  t461 = zext<?>(v9879)
  t462 = zext<?>(v9888)
  t463 = zext<?>(v9891)
  t464 = zext<?>(v9900)
  t465 = (v9908 >> 0x16)
  t466 = zext<?>(v9917)
  t467 = zext<?>(v9920)
  t468 = (v9928 >> 0x15)
  t469 = zext<?>(v9939)
  t470 = concat(0x0, (((~(v9956) & ~(v9960)) == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v10069)
  t472 = zext<?>(v10080)
  t473 = zext<?>(v10089)
  t474 = (v10090 << 0x16)
  t475 = (v10100 | v9901)
  t476 = zext<?>(v10114)
  t477 = zext<?>(v10122)
  t478 = (v10143 >> 0x2c)
  t479 = (v10130 >> 0x2b)
  t480 = zext<?>(v10159)
  t481 = zext<?>(v10167)
  t482 = zext<?>(v10176)
  t483 = concat(0x0, ((v10197 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v10201)
  t485 = concat(0x0, (((~(v10218) & ~(v10222)) == 1) ? 0x1 : 0x0))
  t486 = zext<?>(v10226)
  t487 = zext<?>(v10234)
  t488 = zext<?>(v10251)
  t489 = zext<?>(v10260)
  t490 = (v10269 & v10107)
  t491 = zext<?>(v10278)
  t492 = (v10279 << 0x2c)
  t493 = (v10271 | v10287)
  t494 = concat(extract<63:8>(v10123), 0x0)
  t495 = concat(extract<63:8>(v10123), 0x9c)
  t496 = (v9964 - v10294)
  t497 = (v10347 * v10321)
  t498 = (v10398 - v10294)
  t499 = (v10400 - v10349)
  t500 = (v10349 + v10294)
  t501 = (v10422 - v10420)
  t502 = (v10339 - v10448)
  t503 = (v10500 - v10381)
  t504 = (v10510 + v10502)
  t505 = (v10520 | v9020)
  t506 = concat(extract<63:8>(v10502), 0x1)
  t507 = (v10522 | v8980)
  t508 = concat(extract<63:8>(v10545), ((v10550 == 0) ? 0x1 : 0x0))
  t509 = concat(extract<63:8>(v10545), (((v10550 == 0) ? 0x1 : 0x0) | 0x1))
  t510 = concat(extract<63:8>(v10545), ((((v10550 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d))
  t511 = zext<?>(v10569)
  t512 = (v10512 * v10572)
  t513 = (v10579 + v10390)
  t514 = concat(0xc9c8a08784c9c6, ((v8674 == 0) ? 0x1 : 0x0))
  t515 = concat(0x0, (0x9c & ((v8674 == 0) ? 0x1 : 0x0)))
  t516 = zext<?>(v10625)
  t517 = (v10651 - v10653)
  t518 = (v10655 * v10572)
  t519 = (v10663 + v10653)
  t520 = (v10644 * v10696)
  t521 = (v10702 | v8652)
  t522 = (v10294 - v10031)
  t523 = (v10711 * v10704)
  t524 = (v10727 & v10723)
  t525 = (v10729 + v10729)
  t526 = (v10723 + v10725)
  t527 = (v10744 - v10736)
  t528 = (v10752 & v10762)
  t529 = (v10754 & v10762)
  t530 = (v10698 + v10780)
  t531 = (v10796 >> 0x2a)
  t532 = (v10725 >> 0x29)
  t533 = zext<?>(v10812)
  t534 = concat(0x0, (((~(v10831) & ~(v10835)) == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v10839)
  t536 = zext<?>(v10920)
  t537 = zext<?>(v10929)
  t538 = zext<?>(v10938)
  t539 = (v10939 << 0x2a)
  t540 = (v10947 | v10771)
  t541 = (v10719 + v10031)
  t542 = (v10969 - v10961)
  t543 = (v10985 - v10961)
  t544 = (v11034 - v10600)
  t545 = (v11036 + v10694)
  t546 = (v11044 * v10321)
  t547 = (v10954 - v10600)
  t548 = (v10694 - v11046)
  t549 = (v11050 + v11058)
  t550 = (v10686 + v11058)
  t551 = (v11058 + v11036)
  t552 = (v11046 + v10780)
  t553 = (v11175 - v11173)
  t554 = (v11185 + v11177)
  t555 = (v11201 - v11173)
  t556 = (v11221 + v11219)
  t557 = (v11173 + v9773)
  t558 = (v11247 + v11239)
  t559 = (v11296 * v8685)
  t560 = (v11290 - v11304)
  t561 = (v11316 + v11308)
  t562 = (v11338 + v11330)
  t563 = (v11360 + v11352)
  t564 = (v11384 + v11382)
  t565 = (v11398 + v11304)
  t566 = (v11446 + v11438)
  t567 = (v11448 + v9816)
  t568 = (v11630 * v11628)
  t569 = (v11636 >> 0x20)
  t570 = (v11645 >> 0x3c)
  t571 = (v11638 >> (zext<64>(extract<7:0>(v11647)) & 0x3f))
  t572 = (v11661 + 0x8)
  t573 = (v11632 ^ v11654)
  t574 = (v11682 * v11628)
  t575 = (v11689 ^ v11626)
  t576 = (v11700 * v11693)
  t577 = (v11706 ^ v11626)
  t578 = (v11708 ^ v11702)
  t579 = (v11722 * v11693)
  t580 = (v11728 - v11724)
  t581 = zext<?>(v11747)
  t582 = zext<?>(v11752)
  t583 = extract<63:56>(v2048)
  t584 = extract<55:48>(v2048)
  t585 = extract<47:40>(v2048)
  t586 = extract<39:32>(v2048)
  t587 = extract<31:24>(v2048)
  t588 = extract<23:16>(v2048)
  t589 = extract<15:8>(v2048)
  t590 = extract<63:56>(v2050)
  t591 = extract<55:48>(v2050)
  t592 = extract<47:40>(v2050)
  t593 = extract<39:32>(v2050)
  t594 = extract<31:24>(v2050)
  t595 = extract<23:16>(v2050)
  t596 = extract<15:8>(v2050)
  t597 = extract<63:56>(v2054)
  t598 = extract<55:48>(v2054)
  t599 = extract<47:40>(v2054)
  t600 = extract<39:32>(v2054)
  t601 = extract<31:24>(v2054)
  t602 = extract<23:16>(v2054)
  t603 = extract<15:8>(v2054)
  t604 = extract<63:56>(v2058)
  t605 = extract<55:48>(v2058)
  t606 = extract<47:40>(v2058)
  t607 = extract<39:32>(v2058)
  t608 = extract<31:24>(v2058)
  t609 = extract<23:16>(v2058)
  t610 = extract<15:8>(v2058)
  t611 = extract<63:56>(v2056)
  t612 = extract<55:48>(v2056)
  t613 = extract<47:40>(v2056)
  t614 = extract<39:32>(v2056)
  t615 = extract<31:24>(v2056)
  t616 = extract<23:16>(v2056)
  t617 = extract<15:8>(v2056)
  t618 = extract<63:56>(v2051)
  t619 = extract<55:48>(v2051)
  t620 = extract<47:40>(v2051)
  t621 = extract<39:32>(v2051)
  t622 = extract<31:24>(v2051)
  t623 = extract<23:16>(v2051)
  t624 = extract<15:8>(v2051)
  t625 = extract<63:56>(v2053)
  t626 = extract<55:48>(v2053)
  t627 = extract<47:40>(v2053)
  t628 = extract<39:32>(v2053)
  t629 = extract<31:24>(v2053)
  t630 = extract<23:16>(v2053)
  t631 = extract<15:8>(v2053)
  t632 = extract<63:56>(v2055)
  t633 = extract<55:48>(v2055)
  t634 = extract<47:40>(v2055)
  t635 = extract<39:32>(v2055)
  t636 = extract<31:24>(v2055)
  t637 = extract<23:16>(v2055)
  t638 = extract<15:8>(v2055)
  t639 = extract<63:56>(v2057)
  t640 = extract<55:48>(v2057)
  t641 = extract<47:40>(v2057)
  t642 = extract<39:32>(v2057)
  t643 = extract<31:24>(v2057)
  t644 = extract<23:16>(v2057)
  t645 = extract<15:8>(v2057)
  t646 = extract<63:56>(v2403)
  t647 = extract<55:48>(v2403)
  t648 = extract<47:40>(v2403)
  t649 = extract<39:32>(v2403)
  t650 = extract<31:24>(v2403)
  t651 = extract<23:16>(v2403)
  t652 = extract<15:8>(v2403)
  t653 = extract<63:56>(v2059)
  t654 = extract<55:48>(v2059)
  t655 = extract<47:40>(v2059)
  t656 = extract<39:32>(v2059)
  t657 = extract<31:24>(v2059)
  t658 = extract<23:16>(v2059)
  t659 = extract<15:8>(v2059)
  t660 = extract<63:56>(v2049)
  t661 = extract<55:48>(v2049)
  t662 = extract<47:40>(v2049)
  t663 = extract<39:32>(v2049)
  t664 = extract<31:24>(v2049)
  t665 = extract<23:16>(v2049)
  t666 = extract<15:8>(v2049)
  t667 = extract<31:0>(v2981)
  t668 = (v2983 & 0x658890)
  t669 = (v2986 + v2986)
  t670 = extract<63:56>(v2995)
  t671 = extract<55:48>(v2995)
  t672 = extract<47:40>(v2995)
  t673 = extract<39:32>(v2995)
  t674 = extract<31:24>(v2994)
  t675 = extract<23:16>(v2994)
  t676 = extract<15:8>(v2994)
  t677 = (v3014 - v2994)
  t678 = (v3017 + 0x658890)
  t679 = (v3026 & 0xffffff)
  t680 = extract<63:56>(v3038)
  t681 = extract<55:48>(v3038)
  t682 = extract<47:40>(v3038)
  t683 = extract<39:32>(v3038)
  t684 = extract<31:24>(v3037)
  t685 = extract<23:16>(v3037)
  t686 = extract<15:8>(v3037)
  t687 = (extract<31:0>(v3069) & 0x14e8b0)
  t688 = (extract<31:0>(v2792) + 0x658890)
  t689 = (v3084 & 0xffffff)
  t690 = (v3095 - 0x658890)
  t691 = (extract<31:0>(v3060) + extract<31:0>(v3118))
  t692 = (v3120 - v3076)
  t693 = (v3037 - v3095)
  t694 = (v3131 - extract<31:0>(v3155))
  t695 = extract<63:56>(v3158)
  t696 = extract<55:48>(v3158)
  t697 = extract<47:40>(v3158)
  t698 = extract<39:32>(v3158)
  t699 = extract<31:24>(v3157)
  t700 = extract<23:16>(v3157)
  t701 = extract<15:8>(v3157)
  t702 = extract<31:0>((v3158 + v3177))
  t703 = extract<63:56>(v3180)
  t704 = extract<55:48>(v3180)
  t705 = extract<47:40>(v3180)
  t706 = extract<39:32>(v3180)
  t707 = extract<31:24>((v3158 + v3177))
  t708 = extract<23:16>((v3158 + v3177))
  t709 = extract<15:8>((v3158 + v3177))
  t710 = (v3179 & 0xffffff)
  t711 = extract<31:24>(v3195)
  t712 = extract<23:16>(v3195)
  t713 = extract<15:8>(v3195)
  t714 = extract<7:0>(v3195)
  t715 = extract<63:56>(v3093)
  t716 = extract<55:48>(v3093)
  t717 = extract<47:40>(v3093)
  t718 = extract<39:32>(v3093)
  t719 = extract<31:24>(v3093)
  t720 = extract<23:16>(v3093)
  t721 = extract<15:8>(v3093)
  t722 = (extract<31:0>(v3248) & 0x44d3)
  t723 = (0xff8a7458 + v3120)
  t724 = (v3263 & 0xffffff)
  t725 = (v3272 - 0x8a7458)
  t726 = (v3120 & 0xffffff)
  t727 = (extract<31:0>(v3311) & extract<31:0>(v3118))
  t728 = (v3313 | extract<31:0>(v3295))
  t729 = (v3195 - v3272)
  t730 = (v3076 | extract<31:0>(v3155))
  t731 = (extract<31:0>(v3361) & extract<31:0>(v3155))
  t732 = (v3363 | extract<31:0>(v3344))
  t733 = (v3371 + v3255)
  t734 = (v3321 + extract<31:0>(v3241))
  t735 = (v3388 - v3379)
  t736 = (v3397 + 0x2269)
  t737 = extract<63:56>(v3440)
  t738 = extract<55:48>(v3440)
  t739 = extract<47:40>(v3440)
  t740 = extract<39:32>(v3440)
  t741 = extract<31:24>(v3440)
  t742 = extract<23:16>(v3440)
  t743 = extract<15:8>(v3440)
  t744 = (v4512 - v4519)
  t745 = extract<63:56>(v4608)
  t746 = extract<55:48>(v4608)
  t747 = extract<47:40>(v4608)
  t748 = extract<39:32>(v4608)
  t749 = extract<31:24>(v4608)
  t750 = extract<23:16>(v4608)
  t751 = extract<15:8>(v4608)
  t752 = extract<63:56>(v4634)
  t753 = extract<55:48>(v4634)
  t754 = extract<47:40>(v4634)
  t755 = extract<39:32>(v4634)
  t756 = extract<31:24>(v4634)
  t757 = extract<23:16>(v4634)
  t758 = extract<15:8>(v4634)
  t759 = extract<63:56>(v4647)
  t760 = extract<55:48>(v4647)
  t761 = extract<47:40>(v4647)
  t762 = extract<39:32>(v4647)
  t763 = extract<31:24>(v4647)
  t764 = extract<23:16>(v4647)
  t765 = extract<15:8>(v4647)
  t766 = extract<63:56>(v4660)
  t767 = extract<55:48>(v4660)
  t768 = extract<47:40>(v4660)
  t769 = extract<39:32>(v4660)
  t770 = extract<31:24>(v4660)
  t771 = extract<23:16>(v4660)
  t772 = extract<15:8>(v4660)
  t773 = extract<63:56>(v4673)
  t774 = extract<55:48>(v4673)
  t775 = extract<47:40>(v4673)
  t776 = extract<39:32>(v4673)
  t777 = extract<31:24>(v4673)
  t778 = extract<23:16>(v4673)
  t779 = extract<15:8>(v4673)
  t780 = extract<63:56>(v4688)
  t781 = extract<55:48>(v4688)
  t782 = extract<47:40>(v4688)
  t783 = extract<39:32>(v4688)
  t784 = extract<31:24>(v4688)
  t785 = extract<23:16>(v4688)
  t786 = extract<15:8>(v4688)
  t787 = (extract<31:0>(v4538) & extract<31:0>(v4459))
  t788 = extract<63:56>(v4704)
  t789 = extract<55:48>(v4704)
  t790 = extract<47:40>(v4704)
  t791 = extract<39:32>(v4704)
  t792 = extract<31:24>(v4703)
  t793 = extract<23:16>(v4703)
  t794 = extract<15:8>(v4703)
  t795 = (extract<31:0>(v5007) & 0x1)
  t796 = -(v2994)
  t797 = (extract<31:0>(v5618) + v5997)
  t798 = (v6006 + 0x65888f)
  t799 = extract<63:56>(v6044)
  t800 = extract<55:48>(v6044)
  t801 = extract<47:40>(v6044)
  t802 = extract<39:32>(v6044)
  t803 = extract<31:24>(v6044)
  t804 = extract<23:16>(v6044)
  t805 = extract<15:8>(v6044)
  t806 = extract<63:56>(v6147)
  t807 = extract<55:48>(v6147)
  t808 = extract<47:40>(v6147)
  t809 = extract<39:32>(v6147)
  t810 = extract<31:24>(v6147)
  t811 = extract<23:16>(v6147)
  t812 = extract<15:8>(v6147)
  t813 = (v3179 | 0x7ffff)
  t814 = extract<31:0>((0xffffffffff927457 + v6434))
  t815 = (v6436 - v6426)
  t816 = (v6439 & 0xffffff)
  t817 = (v6015 & 0xffffff)
  t818 = (v3037 - v6476)
  t819 = (v3157 + extract<31:0>(v6499))
  t820 = (v6501 + 0xff927457)
  t821 = (v6510 & 0xffffff)
  t822 = (v6426 + extract<31:0>(v6499))
  t823 = -(v6529)
  t824 = (v6538 & 0xf80001)
  t825 = (extract<31:0>(v6561) & extract<31:0>(v6499))
  t826 = (v6452 - v6521)
  t827 = (extract<31:0>(v6586) | v6563)
  t828 = (v6521 - v3195)
  t829 = -(extract<31:0>(v6604))
  t830 = extract<63:56>(v6922)
  t831 = extract<55:48>(v6922)
  t832 = extract<47:40>(v6922)
  t833 = extract<39:32>(v6922)
  t834 = extract<31:24>(v6922)
  t835 = extract<23:16>(v6922)
  t836 = extract<15:8>(v6922)
  t837 = extract<63:56>(v6374)
  t838 = extract<55:48>(v6374)
  t839 = extract<47:40>(v6374)
  t840 = extract<39:32>(v6374)
  t841 = extract<31:24>(v6374)
  t842 = extract<23:16>(v6374)
  t843 = extract<15:8>(v6374)
  t844 = extract<63:56>(v6730)
  t845 = extract<55:48>(v6730)
  t846 = extract<47:40>(v6730)
  t847 = extract<39:32>(v6730)
  t848 = extract<31:24>(v6730)
  t849 = extract<23:16>(v6730)
  t850 = extract<15:8>(v6730)
  t851 = extract<63:56>(v6885)
  t852 = extract<55:48>(v6885)
  t853 = extract<47:40>(v6885)
  t854 = extract<39:32>(v6885)
  t855 = extract<31:24>(v6885)
  t856 = extract<23:16>(v6885)
  t857 = extract<15:8>(v6885)
  t858 = extract<63:56>(v7009)
  t859 = extract<55:48>(v7009)
  t860 = extract<47:40>(v7009)
  t861 = extract<39:32>(v7009)
  t862 = extract<31:24>(v7009)
  t863 = extract<23:16>(v7009)
  t864 = extract<15:8>(v7009)
  t865 = extract<63:56>(v7068)
  t866 = extract<55:48>(v7068)
  t867 = extract<47:40>(v7068)
  t868 = extract<39:32>(v7068)
  t869 = extract<31:24>(v7068)
  t870 = extract<23:16>(v7068)
  t871 = extract<15:8>(v7068)
  t872 = extract<63:56>(v7195)
  t873 = extract<55:48>(v7195)
  t874 = extract<47:40>(v7195)
  t875 = extract<39:32>(v7195)
  t876 = extract<31:24>(v7195)
  t877 = extract<23:16>(v7195)
  t878 = extract<15:8>(v7195)
  t879 = extract<63:56>(v7568)
  t880 = extract<55:48>(v7568)
  t881 = extract<47:40>(v7568)
  t882 = extract<39:32>(v7568)
  t883 = extract<31:24>(v7568)
  t884 = extract<23:16>(v7568)
  t885 = extract<15:8>(v7568)
  t886 = (v8326 - v8333)
  t887 = (extract<31:0>(v8350) & extract<31:0>(v8275))
  t888 = ((v8674 == 0) ? 0x1 : 0x0)
  t889 = (extract<31:0>(v8678) & 0x1)
  t890 = extract<63:56>(v8685)
  t891 = extract<55:48>(v8685)
  t892 = extract<47:40>(v8685)
  t893 = extract<39:32>(v8685)
  t894 = extract<31:24>(v8684)
  t895 = extract<23:16>(v8684)
  t896 = extract<15:8>(v8684)
  t897 = extract<63:56>(v8756)
  t898 = extract<55:48>(v8756)
  t899 = extract<47:40>(v8756)
  t900 = extract<39:32>(v8756)
  t901 = extract<31:24>(v8756)
  t902 = extract<23:16>(v8756)
  t903 = extract<15:8>(v8756)
  t904 = extract<63:56>(v8980)
  t905 = extract<55:48>(v8980)
  t906 = extract<47:40>(v8980)
  t907 = extract<39:32>(v8980)
  t908 = extract<31:24>(v8980)
  t909 = extract<23:16>(v8980)
  t910 = extract<15:8>(v8980)
  t911 = extract<63:56>(v9020)
  t912 = extract<55:48>(v9020)
  t913 = extract<47:40>(v9020)
  t914 = extract<39:32>(v9020)
  t915 = extract<31:24>(v9020)
  t916 = extract<23:16>(v9020)
  t917 = extract<15:8>(v9020)
  t918 = extract<63:56>(v9152)
  t919 = extract<55:48>(v9152)
  t920 = extract<47:40>(v9152)
  t921 = extract<39:32>(v9152)
  t922 = extract<31:24>(v9152)
  t923 = extract<23:16>(v9152)
  t924 = extract<15:8>(v9152)
  t925 = extract<63:56>(v9245)
  t926 = extract<55:48>(v9245)
  t927 = extract<47:40>(v9245)
  t928 = extract<39:32>(v9245)
  t929 = extract<31:24>(v9245)
  t930 = extract<23:16>(v9245)
  t931 = extract<15:8>(v9245)
  t932 = extract<63:56>(v9709)
  t933 = extract<55:48>(v9709)
  t934 = extract<47:40>(v9709)
  t935 = extract<39:32>(v9709)
  t936 = extract<31:24>(v9709)
  t937 = extract<23:16>(v9709)
  t938 = extract<15:8>(v9709)
  t939 = extract<63:56>(v9773)
  t940 = extract<55:48>(v9773)
  t941 = extract<47:40>(v9773)
  t942 = extract<39:32>(v9773)
  t943 = extract<31:24>(v9773)
  t944 = extract<23:16>(v9773)
  t945 = extract<15:8>(v9773)
  t946 = extract<63:56>(v9816)
  t947 = extract<55:48>(v9816)
  t948 = extract<47:40>(v9816)
  t949 = extract<39:32>(v9816)
  t950 = extract<31:24>(v9816)
  t951 = extract<23:16>(v9816)
  t952 = extract<15:8>(v9816)
  t953 = extract<31:0>(v8364)
  t954 = (v9837 & 0x3fffff)
  t955 = (v9848 & 0x144918)
  t956 = (v9851 + v9851)
  t957 = extract<31:0>((0x344918 + v8364))
  t958 = (v9868 & 0x3fffff)
  t959 = -(v9859)
  t960 = extract<31:0>((v9880 + v8364))
  t961 = (v9888 + 0x344918)
  t962 = (v9891 & 0x3fffff)
  t963 = extract<31:0>(v9910)
  t964 = (v9917 & 0x3fffff)
  t965 = (extract<31:0>(v9932) & 0x33575f)
  t966 = (v9900 - v9871)
  t967 = extract<63:56>(v9966)
  t968 = extract<55:48>(v9966)
  t969 = extract<47:40>(v9966)
  t970 = extract<39:32>(v9966)
  t971 = extract<31:24>(v9966)
  t972 = extract<23:16>(v9966)
  t973 = extract<15:8>(v9966)
  t974 = extract<63:56>(v9992)
  t975 = extract<55:48>(v9992)
  t976 = extract<47:40>(v9992)
  t977 = extract<39:32>(v9992)
  t978 = extract<31:24>(v9992)
  t979 = extract<23:16>(v9992)
  t980 = extract<15:8>(v9992)
  t981 = extract<63:56>(v10005)
  t982 = extract<55:48>(v10005)
  t983 = extract<47:40>(v10005)
  t984 = extract<39:32>(v10005)
  t985 = extract<31:24>(v10005)
  t986 = extract<23:16>(v10005)
  t987 = extract<15:8>(v10005)
  t988 = extract<63:56>(v10018)
  t989 = extract<55:48>(v10018)
  t990 = extract<47:40>(v10018)
  t991 = extract<39:32>(v10018)
  t992 = extract<31:24>(v10018)
  t993 = extract<23:16>(v10018)
  t994 = extract<15:8>(v10018)
  t995 = (v9871 - v9840)
  t996 = ((extract<31:0>(v9910) + 0x39abaf) + zext<?>(v10063))
  t997 = (v10069 - v9939)
  t998 = (v10080 - extract<31:0>(v9962))
  t999 = (v10089 & 0x3fffff)
  t1000 = (v10069 & 0x3fffff)
  t1001 = extract<63:56>(v9930)
  t1002 = extract<55:48>(v9930)
  t1003 = extract<47:40>(v9930)
  t1004 = extract<39:32>(v9930)
  t1005 = extract<31:24>(v9930)
  t1006 = extract<23:16>(v9930)
  t1007 = extract<15:8>(v9930)
  t1008 = (extract<31:0>(v10152) & 0x449c3)
  t1009 = (v9939 + extract<31:0>(v9962))
  t1010 = -(v10167)
  t1011 = (v10176 & 0x3fffff)
  t1012 = (extract<31:0>(v10199) & extract<31:0>(v9962))
  t1013 = (v10114 - v10122)
  t1014 = (extract<31:0>(v10224) | v10201)
  t1015 = (v10226 + v10159)
  t1016 = (v10122 - v9920)
  t1017 = (extract<31:0>(v10145) + zext<?>(v10245))
  t1018 = (v10251 - v10234)
  t1019 = (v10260 + 0x224e1)
  t1020 = extract<63:56>(v10321)
  t1021 = extract<55:48>(v10321)
  t1022 = extract<47:40>(v10321)
  t1023 = extract<39:32>(v10321)
  t1024 = ((((v10550 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d)
  t1025 = zext<?>(v10568)
  t1026 = (0x9c & ((v8674 == 0) ? 0x1 : 0x0))
  t1027 = zext<?>(v10624)
  t1028 = extract<63:56>(v10667)
  t1029 = extract<55:48>(v10667)
  t1030 = extract<47:40>(v10667)
  t1031 = extract<39:32>(v10667)
  t1032 = extract<31:24>(v10667)
  t1033 = extract<23:16>(v10667)
  t1034 = extract<15:8>(v10667)
  t1035 = (extract<31:0>(v10805) & 0x2a2d9a)
  t1036 = (v10771 - v10764)
  t1037 = (extract<31:0>(v10837) | v10812)
  t1038 = (v10764 - v10847)
  t1039 = extract<63:56>(v10859)
  t1040 = extract<55:48>(v10859)
  t1041 = extract<47:40>(v10859)
  t1042 = extract<39:32>(v10859)
  t1043 = extract<31:24>(v10859)
  t1044 = extract<23:16>(v10859)
  t1045 = extract<15:8>(v10859)
  t1046 = extract<63:56>(v10492)
  t1047 = extract<55:48>(v10492)
  t1048 = extract<47:40>(v10492)
  t1049 = extract<39:32>(v10492)
  t1050 = extract<31:24>(v10492)
  t1051 = extract<23:16>(v10492)
  t1052 = extract<15:8>(v10492)
  t1053 = extract<63:56>(v10583)
  t1054 = extract<55:48>(v10583)
  t1055 = extract<47:40>(v10583)
  t1056 = extract<39:32>(v10583)
  t1057 = extract<31:24>(v10583)
  t1058 = extract<23:16>(v10583)
  t1059 = extract<15:8>(v10583)
  t1060 = extract<63:56>(v10788)
  t1061 = extract<55:48>(v10788)
  t1062 = extract<47:40>(v10788)
  t1063 = extract<39:32>(v10788)
  t1064 = extract<31:24>(v10788)
  t1065 = extract<23:16>(v10788)
  t1066 = extract<15:8>(v10788)
  t1067 = extract<63:56>(v10905)
  t1068 = extract<55:48>(v10905)
  t1069 = extract<47:40>(v10905)
  t1070 = extract<39:32>(v10905)
  t1071 = extract<31:24>(v10905)
  t1072 = extract<23:16>(v10905)
  t1073 = extract<15:8>(v10905)
  t1074 = (extract<31:0>(v10798) + zext<?>(v10851))
  t1075 = (v10920 - v10839)
  t1076 = (v10929 + 0x1516cd)
  t1077 = extract<63:56>(v11015)
  t1078 = extract<55:48>(v11015)
  t1079 = extract<47:40>(v11015)
  t1080 = extract<39:32>(v11015)
  t1081 = extract<31:24>(v11015)
  t1082 = extract<23:16>(v11015)
  t1083 = extract<15:8>(v11015)
  t1084 = extract<63:56>(v11154)
  t1085 = extract<55:48>(v11154)
  t1086 = extract<47:40>(v11154)
  t1087 = extract<39:32>(v11154)
  t1088 = extract<31:24>(v11154)
  t1089 = extract<23:16>(v11154)
  t1090 = extract<15:8>(v11154)
  t1091 = extract<63:56>(v11261)
  t1092 = extract<55:48>(v11261)
  t1093 = extract<47:40>(v11261)
  t1094 = extract<39:32>(v11261)
  t1095 = extract<31:24>(v11261)
  t1096 = extract<23:16>(v11261)
  t1097 = extract<15:8>(v11261)
  t1098 = extract<63:56>(v11504)
  t1099 = extract<55:48>(v11504)
  t1100 = extract<47:40>(v11504)
  t1101 = extract<39:32>(v11504)
  t1102 = extract<31:24>(v11504)
  t1103 = extract<23:16>(v11504)
  t1104 = extract<15:8>(v11504)
  t1105 = extract<63:56>(v11512)
  t1106 = extract<55:48>(v11512)
  t1107 = extract<47:40>(v11512)
  t1108 = extract<39:32>(v11512)
  t1109 = extract<31:24>(v11512)
  t1110 = extract<23:16>(v11512)
  t1111 = extract<15:8>(v11512)
  t1112 = extract<63:56>(v11544)
  t1113 = extract<55:48>(v11544)
  t1114 = extract<47:40>(v11544)
  t1115 = extract<39:32>(v11544)
  t1116 = extract<31:24>(v11544)
  t1117 = extract<23:16>(v11544)
  t1118 = extract<15:8>(v11544)
  t1119 = extract<63:56>(v11542)
  t1120 = extract<55:48>(v11542)
  t1121 = extract<47:40>(v11542)
  t1122 = extract<39:32>(v11542)
  t1123 = extract<31:24>(v11542)
  t1124 = extract<23:16>(v11542)
  t1125 = extract<15:8>(v11542)
  t1126 = -(v11665)
  t1127 = (extract<31:0>(v11693) * 0xe31258cb)
  t1128 = (v11747 ^ 0xb7ee5fdb)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14199e52a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140972032: mov rbp, rsp
    rbp = v2770;

    // 0x14097203c: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140972044: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14097204c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1409720c4: imul rsi, rcx
    rsi = v2923;

    // 0x1409720e2: mov rcx, r8
    rcx = v2792;

    // 0x1409720e5: mov edx, ecx
    rdx = t1;

    // 0x1409720e7: and edx, edi
    rdx = t2;

    // 0x1409720e9: add edx, edx
    rdx = t3;

    // 0x1409720ef: mov eax, ecx
    rax = t4;

    // 0x1409720f1: sub eax, edx
    rax = t5;

    // 0x1409720f3: add eax, edi
    rax = t6;

    // 0x1409720fb: and eax, r10d
    rax = t7;

    // 0x1409720fe: mov r9, rax
    r9 = v3038;

    // 0x140972108: mov rsi, r8
    rsi = v2792;

    // 0x14097210b: shr rsi, 0x18
    rsi = t8;

    // 0x14097210f: mov rdx, r8
    rdx = v2792;

    // 0x140972112: shr rdx, 0x17
    rdx = t9;

    // 0x140972116: and edx, 0x14e8b0
    rdx = t10;

    // 0x14097211c: add r8d, edi
    r8 = t11;

    // 0x14097211f: mov r14, rcx
    r14 = v2981;

    // 0x140972122: and r8d, r10d
    r8 = t12;

    // 0x14097212a: setb bl
    rbx = t13;

    // 0x14097212d: add esi, ebx
    rsi = t14;

    // 0x14097212f: mov eax, esi
    rax = t14;

    // 0x140972131: sub eax, edx
    rax = t15;

    // 0x140972138: seta dil
    rdi = t16;

    // 0x14097213c: sub eax, edi
    rax = t17;

    // 0x14097214b: lea r8d, [rax + r11]
    r8 = t18;

    // 0x140972156: mov ecx, r8d
    rcx = t18;

    // 0x140972159: and ecx, r10d
    rcx = t19;

    // 0x14097215f: mov rax, r8
    rax = v3180;

    // 0x140972162: shl rax, 0x18
    rax = t20;

    // 0x140972166: or rax, r9
    rax = t21;

    // 0x140972169: mov r9, r14
    r9 = v3093;

    // 0x140972170: mov r8, r14
    r8 = v3093;

    // 0x140972173: shr r8, 0x30
    r8 = t22;

    // 0x140972177: shr r9, 0x2f
    r9 = t23;

    // 0x14097217b: and r9d, 0x44d3
    r9 = t24;

    // 0x140972182: add r11d, esi
    r11 = t25;

    // 0x140972185: and r11d, r10d
    r11 = t26;

    // 0x140972192: setb r14b
    r14 = t27;

    // 0x14097219f: sete r10b
    r10 = t28;

    // 0x1409721a3: and r10d, ebx
    r10 = t29;

    // 0x1409721a6: or r10d, r14d
    r10 = t30;

    // 0x1409721ae: seta sil
    rsi = t31;

    // 0x1409721b4: or edx, edi
    rdx = t32;

    // 0x1409721b6: sete bl
    rbx = t33;

    // 0x1409721b9: and ebx, edi
    rbx = t34;

    // 0x1409721bb: or ebx, esi
    rbx = t35;

    // 0x1409721bd: add ebx, r9d
    rbx = t36;

    // 0x1409721c0: add r10d, r8d
    r10 = t37;

    // 0x1409721c3: sub r10d, ebx
    r10 = t38;

    // 0x1409721c6: add r10d, 0x2269
    r10 = t39;

    // 0x1409721cd: shl r10, 0x30
    r10 = t40;

    // 0x1409721db: and rax, rcx
    rax = t41;

    // 0x1409721de: or rax, r10
    rax = t42;

    // 0x1409721e4: shr rax, cl
    rax = t43;

    // 0x14097220e: mov rdx, rax
    rdx = v3489;

    // 0x140972222: mov r15, r13
    r15 = v2796;

    // 0x14097222c: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x140972243: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14097224f: mov rsi, r12
    rsi = v2673;

    // 0x140972260: mov r10, r12
    r10 = v3560;

    // 0x140972263: xor r10, rdi
    r10 = v3562;

    // 0x14097226a: mov rcx, r10
    rcx = v3573;

    // 0x140972271: mov rbx, r10
    rbx = v3573;

    // 0x140972288: mov r11, r12
    r11 = v3560;

    // 0x14097228b: xor r11, r10
    r11 = v3609;

    // 0x140972292: mov rcx, r11
    rcx = v3620;

    // 0x140972299: mov r14, r11
    r14 = v3620;

    // 0x1409722ce: mov r11, r12
    r11 = v3560;

    // 0x1409722d1: xor r11, r10
    r11 = v3690;

    // 0x1409722d8: mov rcx, r11
    rcx = v3701;

    // 0x1409722df: mov r14, r11
    r14 = v3701;

    // 0x140972314: mov r11, r12
    r11 = v3560;

    // 0x140972317: xor r11, rdi
    r11 = v3774;

    // 0x14097231e: mov rcx, r11
    rcx = v3785;

    // 0x140972325: mov r14, r11
    r14 = v3785;

    // 0x140972357: imul r11, r9
    r11 = v3537;

    // 0x14097235b: mov rcx, r13
    rcx = v3517;

    // 0x14097238f: sub r8, r9
    r8 = v3917;

    // 0x1409723af: add rax, r9
    rax = v3868;

    // 0x1409723b2: sub r8, r9
    r8 = v3952;

    // 0x1409723b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2854;

    // 0x1409723bd: add rax, r11
    rax = v3960;

    // 0x1409723c7: sub r8, r11
    r8 = v3968;

    // 0x1409723d7: mov rdx, rax
    rdx = v4011;

    // 0x14097241c: sub r11, r9
    r11 = v4081;

    // 0x14097242c: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x14097243d: add rcx, r9
    rcx = v4120;

    // 0x14097244d: mov rdi, rax
    rdi = v4138;

    // 0x14097245a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3093;

    // 0x14097245e: mov r14, r15
    r14 = v4150;

    // 0x140972461: xor r14, r9
    r14 = t44;

    // 0x140972464: imul r14, r9
    r14 = t45;

    // 0x140972468: mov rcx, r14
    rcx = v4161;

    // 0x14097246b: shr rcx, 0x3c
    rcx = t46;

    // 0x14097246f: mov r11, r14
    r11 = v4161;

    // 0x140972472: shr r11, 0x20
    r11 = t47;

    // 0x140972476: shr r11, cl
    r11 = t48;

    // 0x140972479: mov rax, qword ptr [rbp - 0x30]
    rax = v2824;

    // 0x140972481: add rdi, r8
    rdi = v4146;

    // 0x14097248b: xor r11, r14
    r11 = t49;

    // 0x14097248e: imul r11, r9
    r11 = t50;

    // 0x14097249c: mov r14, r15
    r14 = v4150;

    // 0x14097249f: mov rdi, r15
    rdi = v4150;

    // 0x1409724a2: xor r14, r9
    r14 = t51;

    // 0x1409724a5: imul r14, r9
    r14 = t52;

    // 0x1409724a9: mov rcx, r14
    rcx = v4239;

    // 0x1409724ac: shr rcx, 0x3c
    rcx = t53;

    // 0x1409724b0: mov r8, r14
    r8 = v4239;

    // 0x1409724b3: shr r8, 0x20
    r8 = t54;

    // 0x1409724b7: shr r8, cl
    r8 = t55;

    // 0x1409724ba: xor r8, r14
    r8 = t56;

    // 0x1409724bd: imul r8, r9
    r8 = t57;

    // 0x1409724c1: xor r11, r8
    r11 = t58;

    // 0x1409724ce: mov r13, rdi
    r13 = v4230;

    // 0x1409724d1: xor r13, r15
    r13 = t59;

    // 0x1409724d4: imul r13, r15
    r13 = t60;

    // 0x1409724d8: mov rcx, r13
    rcx = v4297;

    // 0x1409724db: shr rcx, 0x3c
    rcx = t61;

    // 0x1409724df: mov r14, r13
    r14 = v4297;

    // 0x1409724e2: shr r14, 0x20
    r14 = t62;

    // 0x1409724e6: shr r14, cl
    r14 = t63;

    // 0x1409724f3: add r9, r11
    r9 = t64;

    // 0x1409724f6: xor r14, r13
    r14 = t65;

    // 0x1409724f9: imul r14, r15
    r14 = t66;

    // 0x1409724fd: xor r14, r8
    r14 = t67;

    // 0x14097250a: mov r15, rdi
    r15 = v4230;

    // 0x14097250d: xor r15, r11
    r15 = t68;

    // 0x140972510: imul r15, r11
    r15 = t69;

    // 0x140972514: mov rcx, r15
    rcx = v4365;

    // 0x140972517: shr rcx, 0x3c
    rcx = t70;

    // 0x14097251b: mov r13, r15
    r13 = v4365;

    // 0x14097251e: shr r13, 0x20
    r13 = t71;

    // 0x140972522: shr r13, cl
    r13 = t72;

    // 0x14097252f: xor rcx, r14
    rcx = t73;

    // 0x140972532: xor r13, r15
    r13 = t74;

    // 0x140972535: imul r13, r11
    r13 = t75;

    // 0x140972539: xor r13, r8
    r13 = t76;

    // 0x140972546: xor r11, r13
    r11 = t77;

    // 0x140972557: or r11, rcx
    r11 = t78;

    // 0x14097255a: sete r14b
    r14 = t79;

    // 0x140972568: mov r15, rdi
    r15 = v4230;

    // 0x14097256b: xor r15, r11
    r15 = t80;

    // 0x14097256e: imul r15, r11
    r15 = t81;

    // 0x140972572: mov rcx, r15
    rcx = v4472;

    // 0x140972575: shr rcx, 0x3c
    rcx = t82;

    // 0x140972579: mov r13, r15
    r13 = v4472;

    // 0x14097257c: shr r13, 0x20
    r13 = t83;

    // 0x140972580: shr r13, cl
    r13 = t84;

    // 0x140972583: xor r13, r15
    r13 = t85;

    // 0x140972586: imul r13, r11
    r13 = t86;

    // 0x14097258a: xor r13, r8
    r13 = t87;

    // 0x14097259c: sete al
    rax = t88;

    // 0x14097259f: mov r8, rax
    r8 = v4536;

    // 0x1409725a2: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2054;

    // 0x1409725b0: mov r15, rdx
    r15 = v4540;

    // 0x1409725b3: xor r15, r13
    r15 = t89;

    // 0x1409725b6: imul r15, r13
    r15 = t90;

    // 0x1409725ba: mov rcx, r15
    rcx = v4553;

    // 0x1409725bd: shr rcx, 0x3c
    rcx = t91;

    // 0x1409725c1: mov rax, r15
    rax = v4553;

    // 0x1409725c4: shr rax, 0x20
    rax = t92;

    // 0x1409725c8: shr rax, cl
    rax = t93;

    // 0x1409725d2: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1409725d9: mov r11, qword ptr [rsi + 8]
    r11 = v2048;

    // 0x1409725dd: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1409725f3: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x140972601: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x14097260c: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x14097261a: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x140972632: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3440;

    // 0x140972636: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2943;

    // 0x14097263e: and r8d, r14d
    r8 = t94;

    // 0x140972641: mov rdi, r8
    rdi = v4704;

    // 0x14097264b: xor rax, r15
    rax = t95;

    // 0x14097264e: imul rax, r13
    rax = t96;

    // 0x14097265c: mov r13, rdx
    r13 = v4540;

    // 0x14097265f: xor r13, r14
    r13 = t97;

    // 0x140972662: imul r13, r14
    r13 = t98;

    // 0x140972666: mov rcx, r13
    rcx = v4746;

    // 0x140972669: shr rcx, 0x3c
    rcx = t99;

    // 0x14097266d: mov r15, r13
    r15 = v4746;

    // 0x140972670: shr r15, 0x20
    r15 = t100;

    // 0x140972674: shr r15, cl
    r15 = t101;

    // 0x140972677: xor r15, r13
    r15 = t102;

    // 0x14097267a: imul r15, r14
    r15 = t103;

    // 0x14097267e: xor rax, r15
    rax = t104;

    // 0x14097268b: mov r8, rdx
    r8 = v4540;

    // 0x14097268e: xor r8, r13
    r8 = t105;

    // 0x140972691: imul r8, r13
    r8 = t106;

    // 0x140972695: mov rcx, r8
    rcx = v4804;

    // 0x140972698: shr rcx, 0x3c
    rcx = t107;

    // 0x14097269c: mov r14, r8
    r14 = v4804;

    // 0x14097269f: shr r14, 0x20
    r14 = t108;

    // 0x1409726a3: shr r14, cl
    r14 = t109;

    // 0x1409726b0: xor rsi, rax
    rsi = t110;

    // 0x1409726b3: xor r14, r8
    r14 = t111;

    // 0x1409726b6: imul r14, r13
    r14 = t112;

    // 0x1409726ba: xor r14, r15
    r14 = t113;

    // 0x1409726c7: xor rdx, rax
    rdx = t114;

    // 0x1409726ca: imul rdx, rax
    rdx = t115;

    // 0x1409726ce: mov rcx, rdx
    rcx = v4869;

    // 0x1409726d1: shr rcx, 0x3c
    rcx = t116;

    // 0x1409726d5: mov r8, rdx
    r8 = v4869;

    // 0x1409726d8: shr r8, 0x20
    r8 = t117;

    // 0x1409726dc: shr r8, cl
    r8 = t118;

    // 0x1409726e9: xor rcx, r14
    rcx = t119;

    // 0x1409726ec: or rcx, rsi
    rcx = t120;

    // 0x1409726ef: xor r8, rdx
    r8 = t121;

    // 0x1409726f2: imul r8, rax
    r8 = t122;

    // 0x1409726f6: xor r8, r15
    r8 = t123;

    // 0x140972703: xor rax, r8
    rax = t124;

    // 0x140972706: imul r9, rdi
    r9 = t125;

    // 0x14097270a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3513;

    // 0x14097271a: mov r14, rdx
    r14 = v4945;

    // 0x14097271d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3489;

    // 0x140972734: sub r8, r9
    r8 = t126;

    // 0x14097273b: or rax, rcx
    rax = t127;

    // 0x140972743: setne al
    rax = t128;

    // 0x140972749: and eax, dword ptr [rbp - 0x28]
    rax = t129;

    // 0x14097274f: mov rdi, rax
    rdi = v5024;

    // 0x140972760: xor r12, rax
    r12 = v5044;

    // 0x140972767: mov rcx, r12
    rcx = v5053;

    // 0x14097276e: mov rdx, r12
    rdx = v5053;

    // 0x140972775: shr rdx, cl
    rdx = v5068;

    // 0x140972782: add r8, r9
    r8 = v4941;

    // 0x140972799: sub r15, r8
    r15 = t130;

    // 0x1409727a6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3545;

    // 0x1409727aa: mov rsi, r9
    rsi = v5139;

    // 0x1409727ad: xor rsi, rdx
    rsi = v5137;

    // 0x1409727b4: mov rcx, rsi
    rcx = v5150;

    // 0x1409727bb: mov rax, rsi
    rax = v5150;

    // 0x1409727c2: shr rax, cl
    rax = v5165;

    // 0x1409727c9: add r15, r8
    r15 = v5100;

    // 0x1409727dd: mov rdi, r9
    rdi = v5139;

    // 0x1409727e0: xor rdi, rsi
    rdi = v5202;

    // 0x1409727e7: mov rcx, rdi
    rcx = v5213;

    // 0x1409727ee: mov rdx, rdi
    rdx = v5213;

    // 0x14097280c: mov rdi, r9
    rdi = v5139;

    // 0x14097280f: xor rdi, rsi
    rdi = v5260;

    // 0x140972816: mov rcx, rdi
    rcx = v5271;

    // 0x14097281d: mov r8, rdi
    r8 = v5271;

    // 0x140972834: mov rdx, rcx
    rdx = v5302;

    // 0x14097285f: mov r12, r14
    r12 = v4962;

    // 0x140972862: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2854;

    // 0x140972873: sub r10, r15
    r10 = t131;

    // 0x140972881: mov rcx, rdx
    rcx = v5309;

    // 0x140972897: mov rdi, r9
    rdi = v5139;

    // 0x14097289a: xor rdi, rsi
    rdi = v5418;

    // 0x1409728a1: mov rcx, rdi
    rcx = v5429;

    // 0x1409728a8: mov r8, rdi
    r8 = v5429;

    // 0x1409728d5: mov rbx, rcx
    rbx = v5503;

    // 0x1409728e2: mov rdi, r9
    rdi = v5139;

    // 0x1409728e5: xor rdi, rsi
    rdi = v5507;

    // 0x1409728ec: mov rcx, rdi
    rcx = v5518;

    // 0x1409728f3: mov r8, rdi
    r8 = v5518;

    // 0x140972902: mov r14, rbx
    r14 = v5549;

    // 0x14097291a: mov rax, r8
    rax = v5580;

    // 0x14097291d: sub rax, r15
    rax = t132;

    // 0x140972920: sub rax, r10
    rax = v5600;

    // 0x14097292d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3093;

    // 0x140972931: mov rdi, rbx
    rdi = v5618;

    // 0x140972934: xor rdi, rsi
    rdi = t133;

    // 0x140972937: imul rdi, rsi
    rdi = t134;

    // 0x14097293b: mov rcx, rdi
    rcx = v5629;

    // 0x14097293e: shr rcx, 0x3c
    rcx = t135;

    // 0x140972942: mov rdx, rdi
    rdx = v5629;

    // 0x140972945: shr rdx, 0x20
    rdx = t136;

    // 0x140972949: shr rdx, cl
    rdx = t137;

    // 0x140972956: add r9, rax
    r9 = t138;

    // 0x140972959: xor rdx, rdi
    rdx = t139;

    // 0x14097295c: imul rdx, rsi
    rdx = t140;

    // 0x14097296a: mov rsi, rbx
    rsi = v5618;

    // 0x14097296d: xor rsi, rax
    rsi = t141;

    // 0x140972970: imul rsi, rax
    rsi = t142;

    // 0x140972974: mov rcx, rsi
    rcx = v5690;

    // 0x140972977: shr rcx, 0x3c
    rcx = t143;

    // 0x14097297b: mov r13, rsi
    r13 = v5690;

    // 0x14097297e: shr r13, 0x20
    r13 = t144;

    // 0x140972982: shr r13, cl
    r13 = t145;

    // 0x140972985: xor r13, rsi
    r13 = t146;

    // 0x140972988: imul r13, rax
    r13 = t147;

    // 0x14097298c: xor rdx, r13
    rdx = t148;

    // 0x140972999: xor rax, rdx
    rax = t149;

    // 0x1409729a6: mov rdi, rbx
    rdi = v5618;

    // 0x1409729a9: xor rdi, rsi
    rdi = t150;

    // 0x1409729ac: imul rdi, rsi
    rdi = t151;

    // 0x1409729b0: mov rcx, rdi
    rcx = v5757;

    // 0x1409729b3: shr rcx, 0x3c
    rcx = t152;

    // 0x1409729b7: mov rdx, rdi
    rdx = v5757;

    // 0x1409729ba: shr rdx, 0x20
    rdx = t153;

    // 0x1409729be: shr rdx, cl
    rdx = t154;

    // 0x1409729c1: xor rdx, rdi
    rdx = t155;

    // 0x1409729c4: imul rdx, rsi
    rdx = t156;

    // 0x1409729c8: xor rdx, r13
    rdx = t157;

    // 0x1409729d5: mov rdi, rbx
    rdi = v5618;

    // 0x1409729d8: xor rdi, rsi
    rdi = t158;

    // 0x1409729db: imul rdi, rsi
    rdi = t159;

    // 0x1409729df: mov rcx, rdi
    rcx = v5815;

    // 0x1409729e2: shr rcx, 0x3c
    rcx = t160;

    // 0x1409729e6: mov r8, rdi
    r8 = v5815;

    // 0x1409729e9: shr r8, 0x20
    r8 = t161;

    // 0x1409729ed: shr r8, cl
    r8 = t162;

    // 0x1409729fa: xor rcx, rdx
    rcx = t163;

    // 0x1409729fd: or rcx, rax
    rcx = t164;

    // 0x140972a00: xor r8, rdi
    r8 = t165;

    // 0x140972a03: imul r8, rsi
    r8 = t166;

    // 0x140972a07: xor r8, r13
    r8 = t167;

    // 0x140972a14: xor rsi, r8
    rsi = t168;

    // 0x140972a1e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2824;

    // 0x140972a29: add rax, r15
    rax = v5183;

    // 0x140972a36: sub r8, rax
    r8 = t169;

    // 0x140972a47: or rsi, rcx
    rsi = t170;

    // 0x140972a4a: sete dil
    rdi = t171;

    // 0x140972a58: mov rsi, rbx
    rsi = v5618;

    // 0x140972a5b: xor rsi, rcx
    rsi = t172;

    // 0x140972a5e: imul rsi, rcx
    rsi = t173;

    // 0x140972a62: mov rcx, rsi
    rcx = v5966;

    // 0x140972a65: shr rcx, 0x3c
    rcx = t174;

    // 0x140972a69: mov rdx, rsi
    rdx = v5966;

    // 0x140972a6c: shr rdx, 0x20
    rdx = t175;

    // 0x140972a70: shr rdx, cl
    rdx = t176;

    // 0x140972a73: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2995;

    // 0x140972a77: neg ecx
    rcx = t177;

    // 0x140972a79: add ebx, ecx
    rbx = t178;

    // 0x140972a7b: add ebx, 0x65888f
    rbx = t179;

    // 0x140972a84: xor rdx, rsi
    rdx = t180;

    // 0x140972a91: imul rdx, rcx
    rdx = t181;

    // 0x140972a95: xor rdx, r13
    rdx = t182;

    // 0x140972a9c: sub rdx, r15
    rdx = t183;

    // 0x140972a9f: sub rdx, r10
    rdx = v6062;

    // 0x140972aa2: sub rdx, r9
    rdx = v6070;

    // 0x140972aa5: sub rdx, r8
    rdx = v6078;

    // 0x140972ab2: add rsi, rdx
    rsi = t184;

    // 0x140972ab5: add rax, qword ptr [rbp - 0x78]
    rax = t185;

    // 0x140972ab9: add rax, r8
    rax = v6104;

    // 0x140972ac6: add rcx, rax
    rcx = t186;

    // 0x140972acd: mov r8, rdi
    r8 = v6024;

    // 0x140972ad4: add rcx, rsi
    rcx = v6122;

    // 0x140972b02: mov r13, r12
    r13 = v5362;

    // 0x140972b05: sub r11, rcx
    r11 = t187;

    // 0x140972b12: add r11, rdx
    r11 = t188;

    // 0x140972b25: or r14, qword ptr [rbp - 0x28]
    r14 = v6225;

    // 0x140972b29: mov r9, r14
    r9 = v6232;

    // 0x140972b2c: imul r9, r11
    r9 = v6206;

    // 0x140972b30: lea r10, [rcx + r9]
    r10 = t189;

    // 0x140972b34: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x140972b38: sub r12, r10
    r12 = t190;

    // 0x140972b3b: add rax, r12
    rax = t191;

    // 0x140972b3e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5383;

    // 0x140972b46: mov r12, qword ptr [rbp - 0x70]
    r12 = v4647;

    // 0x140972b4a: sub r12, rax
    r12 = v6271;

    // 0x140972b4d: sub r12, rcx
    r12 = t192;

    // 0x140972b50: sub r11, rax
    r11 = v6206;

    // 0x140972b56: sub r12, r9
    r12 = t193;

    // 0x140972b59: mov r15, qword ptr [rbp - 0x60]
    r15 = v5549;

    // 0x140972b61: sub r12, r11
    r12 = v6305;

    // 0x140972b64: add r12, rdx
    r12 = t194;

    // 0x140972b67: add rax, r10
    rax = v6245;

    // 0x140972b6a: add rax, r11
    rax = v6335;

    // 0x140972b77: add r9, rax
    r9 = t195;

    // 0x140972b7a: mov r10, r8
    r10 = v6134;

    // 0x140972b7d: or r10, qword ptr [rbp - 0x10]
    r10 = v5922;

    // 0x140972b85: add r9, r12
    r9 = v6353;

    // 0x140972b95: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4608;

    // 0x140972b9c: sub rsi, r8
    rsi = t196;

    // 0x140972ba9: add rsi, rax
    rsi = t197;

    // 0x140972bac: mov r11, r14
    r11 = v6232;

    // 0x140972baf: imul r11, rsi
    r11 = v6403;

    // 0x140972bb3: or r15, rdi
    r15 = v6265;

    // 0x140972bb6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3180;

    // 0x140972bbd: or edx, 0x7ffff
    rdx = t198;

    // 0x140972bc3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3158;

    // 0x140972bca: lea r13d, [rdi - 0x6d8ba9]
    r13 = t199;

    // 0x140972bd1: sub r13d, edx
    r13 = t200;

    // 0x140972bd4: mov r12d, r13d
    r12 = t200;

    // 0x140972bdc: and r12d, eax
    r12 = t201;

    // 0x140972bdf: shl r13, 0x18
    r13 = t202;

    // 0x140972be3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3038;

    // 0x140972bea: or r13, rcx
    r13 = t203;

    // 0x140972bed: and ebx, eax
    rbx = t204;

    // 0x140972bf3: seta al
    rax = t205;

    // 0x140972bf6: add edi, eax
    rdi = t206;

    // 0x140972bf8: add edi, 0xff927457
    rdi = t207;

    // 0x140972c03: and edi, ecx
    rdi = t208;

    // 0x140972c05: add edx, eax
    rdx = t209;

    // 0x140972c07: neg edx
    rdx = t210;

    // 0x140972c11: sete cl
    rcx = t211;

    // 0x140972c14: and ecx, eax
    rcx = t212;

    // 0x140972c1b: seta al
    rax = t213;

    // 0x140972c1e: or eax, ecx
    rax = t214;

    // 0x140972c23: sbb ax, 0
    rax = t215;

    // 0x140972c27: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3982;

    // 0x140972c2e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4196;

    // 0x140972c35: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4430;

    // 0x140972c4a: and r13, rcx
    r13 = t216;

    // 0x140972c4d: neg eax
    rax = t217;

    // 0x140972c4f: shl rax, 0x30
    rax = t218;

    // 0x140972c5d: add rax, rcx
    rax = t219;

    // 0x140972c60: add r8, r11
    r8 = t220;

    // 0x140972c63: sub r13, r8
    r13 = t221;

    // 0x140972c66: add rax, r13
    rax = t222;

    // 0x140972c69: sub rsi, r11
    rsi = t223;

    // 0x140972c70: sub rsi, rax
    rsi = v6688;

    // 0x140972c73: add rax, r8
    rax = v6664;

    // 0x140972c80: add rdi, rax
    rdi = t224;

    // 0x140972c87: add rdi, rsi
    rdi = v6718;

    // 0x140972c94: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3513;

    // 0x140972c9f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4634;

    // 0x140972ca6: sub rbx, rax
    rbx = t225;

    // 0x140972cb3: add rbx, rdx
    rbx = t226;

    // 0x140972cb6: mov r13, r14
    r13 = v6232;

    // 0x140972cb9: imul r13, rbx
    r13 = v6769;

    // 0x140972cc3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4660;

    // 0x140972cca: mov r11, rsi
    r11 = v6798;

    // 0x140972ccd: shr r11, cl
    r11 = t227;

    // 0x140972cd0: mov rcx, r11
    rcx = v6802;

    // 0x140972cd3: sub rcx, rax
    rcx = t228;

    // 0x140972cd6: sub rcx, r13
    rcx = t229;

    // 0x140972cd9: add rcx, rdx
    rcx = t230;

    // 0x140972ce0: sub rbx, r13
    rbx = t231;

    // 0x140972ce3: add r13, rax
    r13 = t232;

    // 0x140972ce6: sub rbx, rcx
    rbx = v6839;

    // 0x140972ce9: add r13, rcx
    r13 = v6847;

    // 0x140972cf6: add rax, r13
    rax = t233;

    // 0x140972cfd: add rax, rbx
    rax = v6873;

    // 0x140972d00: mov r8, qword ptr [rbp - 0x88]
    r8 = v5485;

    // 0x140972d1d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3558;

    // 0x140972d24: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6147;

    // 0x140972d3e: setne al
    rax = t234;

    // 0x140972d41: or al, cl
    rax = t234;

    // 0x140972d43: and al, dl
    rax = t234;

    // 0x140972d48: or rcx, r10
    rcx = v6984;

    // 0x140972d4b: mov rax, qword ptr [rbp - 0x80]
    rax = v3440;

    // 0x140972d4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3545;

    // 0x140972d53: sub rdx, rax
    rdx = t235;

    // 0x140972d56: imul rdx, rcx
    rdx = v6997;

    // 0x140972d5a: add rdx, rax
    rdx = t236;

    // 0x140972d80: mov rdx, rsi
    rdx = v6798;

    // 0x140972d83: and rax, rsi
    rax = t237;

    // 0x140972d86: sub rdx, r11
    rdx = t238;

    // 0x140972d89: imul rdx, rcx
    rdx = v7056;

    // 0x140972d8d: add rdx, r11
    rdx = t239;

    // 0x140972d98: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4647;

    // 0x140972d9c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4673;

    // 0x140972da3: sub rsi, rcx
    rsi = t240;

    // 0x140972da6: imul r14, rsi
    r14 = v7091;

    // 0x140972daa: add rcx, r14
    rcx = t241;

    // 0x140972dad: sub rax, rcx
    rax = t242;

    // 0x140972db0: mov rdx, rcx
    rdx = v7103;

    // 0x140972db3: mov r15, qword ptr [rbp - 0x20]
    r15 = v5383;

    // 0x140972dbb: add r14, rax
    r14 = v7099;

    // 0x140972dbe: sub rsi, r14
    rsi = t243;

    // 0x140972dc1: mov r8, qword ptr [rbp - 0x60]
    r8 = v5549;

    // 0x140972dc9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4621;

    // 0x140972dd0: sub rcx, rdx
    rcx = t244;

    // 0x140972dd3: sub rcx, rax
    rcx = v7151;

    // 0x140972dd6: sub rcx, rsi
    rcx = v7159;

    // 0x140972ddd: add rax, rdx
    rax = v7119;

    // 0x140972de0: add rax, rsi
    rax = v7179;

    // 0x140972de3: add rax, rcx
    rax = v7187;

    // 0x140972dee: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4593;

    // 0x140972df2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6044;

    // 0x140972df6: add rcx, rsi
    rcx = t245;

    // 0x140972e03: add rax, rcx
    rax = t246;

    // 0x140972e14: add rax, rcx
    rax = v7228;

    // 0x140972e2f: add rdx, rcx
    rdx = v7256;

    // 0x140972e32: mov r11, qword ptr [rbp - 0x18]
    r11 = v6024;

    // 0x140972e3a: add rdx, rax
    rdx = v7258;

    // 0x140972e45: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5024;

    // 0x140972e49: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5110;

    // 0x140972e54: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5580;

    // 0x140972e5b: sub rdx, rcx
    rdx = v7299;

    // 0x140972e6b: add rcx, rsi
    rcx = v7214;

    // 0x140972e6e: mov rdx, rcx
    rdx = v7319;

    // 0x140972e82: add rcx, rax
    rcx = v7331;

    // 0x140972e97: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4704;

    // 0x140972e9e: imul rax, rcx
    rax = t247;

    // 0x140972eac: imul rdx, rcx
    rdx = t248;

    // 0x140972eba: add rcx, rdx
    rcx = t249;

    // 0x140972ec5: sub rdx, rcx
    rdx = v7372;

    // 0x140972ecc: sub rdx, rdi
    rdx = v7390;

    // 0x140972ecf: mov r9, rdi
    r9 = v7398;

    // 0x140972edc: add rsi, rdx
    rsi = t250;

    // 0x140972ee3: sub rdx, rsi
    rdx = v7402;

    // 0x140972ee6: mov rdi, r8
    rdi = v7143;

    // 0x140972eed: sub rdx, rdi
    rdx = v7426;

    // 0x140972ef0: mov r10, rdi
    r10 = v7436;

    // 0x140972efd: add rdi, rdx
    rdi = t251;

    // 0x140972f05: sub rdx, rdi
    rdx = v7440;

    // 0x140972f12: add r8, rdx
    r8 = t252;

    // 0x140972f19: add rax, qword ptr [rbp - 0x120]
    rax = t253;

    // 0x140972f20: add rax, rcx
    rax = v7486;

    // 0x140972f23: add rax, r9
    rax = v7494;

    // 0x140972f26: add rax, rsi
    rax = v7502;

    // 0x140972f29: add rax, r10
    rax = v7510;

    // 0x140972f2c: add rax, rdi
    rax = v7518;

    // 0x140972f2f: add rax, r8
    rax = v7526;

    // 0x140972f3c: add rcx, rax
    rcx = t254;

    // 0x140972f3f: add rcx, rbx
    rcx = t255;

    // 0x140972f49: pop rbp
    rbp = v2057;

    // 0x142219893: mov rbp, rsp
    rbp = v7573;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7343;

    // 0x1422198c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422198fe: imul rsi, rdx
    rsi = v7672;

    // 0x142219905: mov r9, rdi
    r9 = v7684;

    // 0x14221994f: add r9, rsi
    r9 = v7692;

    // 0x14221997a: sub rdi, rsi
    rdi = v7813;

    // 0x14221998a: mov r14, rcx
    r14 = v7831;

    // 0x1422199cb: sub rsi, rdi
    rsi = v7890;

    // 0x1422199db: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1422199ed: add rcx, rdi
    rcx = v7929;

    // 0x1422199fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142219a09: mov r13, r9
    r13 = v7802;

    // 0x142219a10: add rdi, r8
    rdi = v7947;

    // 0x142219a21: mov r10, rsi
    r10 = v7955;

    // 0x142219a24: xor r10, r8
    r10 = t256;

    // 0x142219a27: imul r10, r8
    r10 = t257;

    // 0x142219a2b: mov rcx, r10
    rcx = v8004;

    // 0x142219a2e: shr rcx, 0x3c
    rcx = t258;

    // 0x142219a32: mov r9, r10
    r9 = v8004;

    // 0x142219a35: shr r9, 0x20
    r9 = t259;

    // 0x142219a39: shr r9, cl
    r9 = t260;

    // 0x142219a46: mov rbx, rsi
    rbx = v7955;

    // 0x142219a49: xor rbx, r11
    rbx = t261;

    // 0x142219a4c: imul rbx, r11
    rbx = t262;

    // 0x142219a50: mov rcx, rbx
    rcx = v8044;

    // 0x142219a53: shr rcx, 0x3c
    rcx = t263;

    // 0x142219a57: mov rdi, rbx
    rdi = v8044;

    // 0x142219a5a: shr rdi, 0x20
    rdi = t264;

    // 0x142219a5e: shr rdi, cl
    rdi = t265;

    // 0x142219a61: xor r9, r10
    r9 = t266;

    // 0x142219a64: imul r9, r8
    r9 = t267;

    // 0x142219a68: xor rdi, rbx
    rdi = t268;

    // 0x142219a6b: imul rdi, r11
    rdi = t269;

    // 0x142219a6f: xor r9, rdi
    r9 = t270;

    // 0x142219a7c: add r8, r9
    r8 = t271;

    // 0x142219a89: mov r10, rsi
    r10 = v7955;

    // 0x142219a8c: xor r10, r9
    r10 = t272;

    // 0x142219a8f: imul r10, r9
    r10 = t273;

    // 0x142219a93: mov rcx, r10
    rcx = v8123;

    // 0x142219a96: shr rcx, 0x3c
    rcx = t274;

    // 0x142219a9a: mov r11, r10
    r11 = v8123;

    // 0x142219a9d: shr r11, 0x20
    r11 = t275;

    // 0x142219aa1: shr r11, cl
    r11 = t276;

    // 0x142219aa4: xor r11, r10
    r11 = t277;

    // 0x142219aa7: imul r11, r9
    r11 = t278;

    // 0x142219aab: xor r11, rdi
    r11 = t279;

    // 0x142219ab8: xor r9, r11
    r9 = t280;

    // 0x142219ac5: mov r11, rsi
    r11 = v7955;

    // 0x142219ac8: xor r11, r10
    r11 = t281;

    // 0x142219acb: imul r11, r10
    r11 = t282;

    // 0x142219acf: mov rcx, r11
    rcx = v8190;

    // 0x142219ad2: shr rcx, 0x3c
    rcx = t283;

    // 0x142219ad6: mov rbx, r11
    rbx = v8190;

    // 0x142219ad9: shr rbx, 0x20
    rbx = t284;

    // 0x142219add: shr rbx, cl
    rbx = t285;

    // 0x142219ae0: xor rbx, r11
    rbx = t286;

    // 0x142219ae3: imul rbx, r10
    rbx = t287;

    // 0x142219ae7: xor rbx, rdi
    rbx = t288;

    // 0x142219af4: xor rcx, rbx
    rcx = t289;

    // 0x142219b04: or rcx, r9
    rcx = t290;

    // 0x142219b07: sete bl
    rbx = t291;

    // 0x142219b14: xor rsi, r9
    rsi = t292;

    // 0x142219b17: imul rsi, r9
    rsi = t293;

    // 0x142219b1b: mov rcx, rsi
    rcx = v8286;

    // 0x142219b1e: shr rcx, 0x3c
    rcx = t294;

    // 0x142219b22: mov r10, rsi
    r10 = v8286;

    // 0x142219b25: shr r10, 0x20
    r10 = t295;

    // 0x142219b29: shr r10, cl
    r10 = t296;

    // 0x142219b2c: xor r10, rsi
    r10 = t297;

    // 0x142219b2f: imul r10, r9
    r10 = t298;

    // 0x142219b33: xor r10, rdi
    r10 = t299;

    // 0x142219b45: sete sil
    rsi = t300;

    // 0x142219b49: and esi, ebx
    rsi = t301;

    // 0x142219b4b: imul rsi, r8
    rsi = t302;

    // 0x142219b4f: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142219b61: mov r9, r13
    r9 = v8364;

    // 0x142219b64: xor r9, r8
    r9 = t303;

    // 0x142219b67: imul r9, r8
    r9 = t304;

    // 0x142219b6b: mov rcx, r9
    rcx = v8377;

    // 0x142219b6e: shr rcx, 0x3c
    rcx = t305;

    // 0x142219b72: mov rdi, r9
    rdi = v8377;

    // 0x142219b75: shr rdi, 0x20
    rdi = t306;

    // 0x142219b79: shr rdi, cl
    rdi = t307;

    // 0x142219b86: mov r11, r13
    r11 = v8364;

    // 0x142219b89: xor r11, r10
    r11 = t308;

    // 0x142219b8c: imul r11, r10
    r11 = t309;

    // 0x142219b90: mov rcx, r11
    rcx = v8417;

    // 0x142219b93: shr rcx, 0x3c
    rcx = t310;

    // 0x142219b97: mov rbx, r11
    rbx = v8417;

    // 0x142219b9a: shr rbx, 0x20
    rbx = t311;

    // 0x142219b9e: shr rbx, cl
    rbx = t312;

    // 0x142219ba1: xor rdi, r9
    rdi = t313;

    // 0x142219ba4: imul rdi, r8
    rdi = t314;

    // 0x142219ba8: xor rbx, r11
    rbx = t315;

    // 0x142219bab: imul rbx, r10
    rbx = t316;

    // 0x142219baf: xor rbx, rdi
    rbx = t317;

    // 0x142219bbc: xor r8, rbx
    r8 = t318;

    // 0x142219bc9: mov r10, r13
    r10 = v8364;

    // 0x142219bcc: xor r10, r9
    r10 = t319;

    // 0x142219bcf: imul r10, r9
    r10 = t320;

    // 0x142219bd3: mov rcx, r10
    rcx = v8495;

    // 0x142219bd6: shr rcx, 0x3c
    rcx = t321;

    // 0x142219bda: mov r11, r10
    r11 = v8495;

    // 0x142219bdd: shr r11, 0x20
    r11 = t322;

    // 0x142219be1: shr r11, cl
    r11 = t323;

    // 0x142219be4: xor r11, r10
    r11 = t324;

    // 0x142219be7: imul r11, r9
    r11 = t325;

    // 0x142219beb: xor r11, rdi
    r11 = t326;

    // 0x142219bf8: xor r9, r11
    r9 = t327;

    // 0x142219c05: mov r11, r13
    r11 = v8364;

    // 0x142219c08: xor r11, r10
    r11 = t328;

    // 0x142219c0b: imul r11, r10
    r11 = t329;

    // 0x142219c0f: mov rcx, r11
    rcx = v8562;

    // 0x142219c12: shr rcx, 0x3c
    rcx = t330;

    // 0x142219c16: mov rbx, r11
    rbx = v8562;

    // 0x142219c19: shr rbx, 0x20
    rbx = t331;

    // 0x142219c1d: shr rbx, cl
    rbx = t332;

    // 0x142219c20: or r9, r8
    r9 = t333;

    // 0x142219c23: xor rbx, r11
    rbx = t334;

    // 0x142219c26: imul rbx, r10
    rbx = t335;

    // 0x142219c2a: xor rbx, rdi
    rbx = t336;

    // 0x142219c37: xor rcx, rbx
    rcx = t337;

    // 0x142219c49: sub r8, rsi
    r8 = t338;

    // 0x142219c4c: add r8, 0x96a66
    r8 = t339;

    // 0x142219c5b: imul r8, r10
    r8 = v8644;

    // 0x142219c5f: or rcx, r9
    rcx = t340;

    // 0x142219c67: sete cl
    rcx = t341;

    // 0x142219c6e: and ecx, edx
    rcx = t342;

    // 0x142219c70: mov r10, rcx
    r10 = v8685;

    // 0x142219c81: mov r9, r13
    r9 = v8364;

    // 0x142219c84: xor r9, rdx
    r9 = t343;

    // 0x142219c87: imul r9, rdx
    r9 = t344;

    // 0x142219c8b: mov rcx, r9
    rcx = v8716;

    // 0x142219c8e: shr rcx, 0x3c
    rcx = t345;

    // 0x142219c92: mov r11, r9
    r11 = v8716;

    // 0x142219c95: shr r11, 0x20
    r11 = t346;

    // 0x142219c99: shr r11, cl
    r11 = t347;

    // 0x142219c9c: xor r11, r9
    r11 = t348;

    // 0x142219c9f: imul r11, rdx
    r11 = t349;

    // 0x142219ca3: xor r11, rdi
    r11 = t350;

    // 0x142219cad: add r8, rsi
    r8 = t351;

    // 0x142219cb0: mov rcx, r11
    rcx = v8756;

    // 0x142219cb3: sub rcx, r8
    rcx = t352;

    // 0x142219cc0: add r14, rcx
    r14 = t353;

    // 0x142219cc3: mov r11, r12
    r11 = v6920;

    // 0x142219cca: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7009;

    // 0x142219cdc: mov r9, rdx
    r9 = v8815;

    // 0x142219cdf: xor r9, rsi
    r9 = t354;

    // 0x142219ce2: imul r9, rsi
    r9 = t355;

    // 0x142219ce6: mov rcx, r9
    rcx = v8828;

    // 0x142219ce9: shr rcx, 0x3c
    rcx = t356;

    // 0x142219ced: mov rdi, r9
    rdi = v8828;

    // 0x142219cf0: shr rdi, 0x20
    rdi = t357;

    // 0x142219cf4: shr rdi, cl
    rdi = t358;

    // 0x142219cf7: imul r14, r10
    r14 = t359;

    // 0x142219cfb: add r14, r8
    r14 = t360;

    // 0x142219cfe: xor rdi, r9
    rdi = t361;

    // 0x142219d01: imul rdi, rsi
    rdi = t362;

    // 0x142219d0f: mov r9, rdx
    r9 = v8815;

    // 0x142219d12: xor r9, r8
    r9 = t363;

    // 0x142219d15: imul r9, r8
    r9 = t364;

    // 0x142219d19: mov rcx, r9
    rcx = v8891;

    // 0x142219d1c: shr rcx, 0x3c
    rcx = t365;

    // 0x142219d20: mov rsi, r9
    rsi = v8891;

    // 0x142219d23: shr rsi, 0x20
    rsi = t366;

    // 0x142219d27: shr rsi, cl
    rsi = t367;

    // 0x142219d2a: xor rsi, r9
    rsi = t368;

    // 0x142219d2d: imul rsi, r8
    rsi = t369;

    // 0x142219d31: xor rdi, rsi
    rdi = t370;

    // 0x142219d3e: mov r9, rdx
    r9 = v8815;

    // 0x142219d41: xor r9, r8
    r9 = t371;

    // 0x142219d44: imul r9, r8
    r9 = t372;

    // 0x142219d48: mov rcx, r9
    rcx = v8949;

    // 0x142219d4b: shr rcx, 0x3c
    rcx = t373;

    // 0x142219d4f: mov r10, r9
    r10 = v8949;

    // 0x142219d52: shr r10, 0x20
    r10 = t374;

    // 0x142219d56: shr r10, cl
    r10 = t375;

    // 0x142219d63: xor rcx, rdi
    rcx = t376;

    // 0x142219d66: mov rdi, rcx
    rdi = v8980;

    // 0x142219d70: xor r10, r9
    r10 = t377;

    // 0x142219d73: imul r10, r8
    r10 = t378;

    // 0x142219d77: xor r10, rsi
    r10 = t379;

    // 0x142219d84: xor r8, r10
    r8 = t380;

    // 0x142219d9d: sub r12, r14
    r12 = t381;

    // 0x142219dab: mov rcx, rdi
    rcx = v8987;

    // 0x142219dae: or rcx, r8
    rcx = t382;

    // 0x142219db1: sete bl
    rbx = t383;

    // 0x142219dc0: mov rdi, rdx
    rdi = v8815;

    // 0x142219dc3: xor rdi, rax
    rdi = t384;

    // 0x142219dc6: imul rdi, rax
    rdi = t385;

    // 0x142219dca: mov rcx, rdi
    rcx = v9103;

    // 0x142219dcd: shr rcx, 0x3c
    rcx = t386;

    // 0x142219dd1: mov r8, rdi
    r8 = v9103;

    // 0x142219dd4: shr r8, 0x20
    r8 = t387;

    // 0x142219dd8: shr r8, cl
    r8 = t388;

    // 0x142219ddb: xor r8, rdi
    r8 = t389;

    // 0x142219dde: imul r8, rax
    r8 = t390;

    // 0x142219de2: xor r8, rsi
    r8 = t391;

    // 0x142219def: xor rax, r8
    rax = t392;

    // 0x142219dfe: sete cl
    rcx = t393;

    // 0x142219e06: mov rdi, rcx
    rdi = v9176;

    // 0x142219e17: xor rdx, rax
    rdx = t394;

    // 0x142219e1a: imul rdx, rax
    rdx = t395;

    // 0x142219e1e: mov rcx, rdx
    rcx = v9205;

    // 0x142219e21: shr rcx, 0x3c
    rcx = t396;

    // 0x142219e25: mov r8, rdx
    r8 = v9205;

    // 0x142219e28: shr r8, 0x20
    r8 = t397;

    // 0x142219e2c: shr r8, cl
    r8 = t398;

    // 0x142219e2f: xor r8, rdx
    r8 = t399;

    // 0x142219e32: imul r8, rax
    r8 = t400;

    // 0x142219e36: xor r8, rsi
    r8 = t401;

    // 0x142219e40: mov rdx, r8
    rdx = v9245;

    // 0x142219e43: sub rdx, r14
    rdx = t402;

    // 0x142219e46: sub rdx, r12
    rdx = v9265;

    // 0x142219e49: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x142219e57: mov r10, rax
    r10 = v9281;

    // 0x142219e5a: xor r10, rsi
    r10 = t403;

    // 0x142219e5d: imul r10, rsi
    r10 = t404;

    // 0x142219e61: mov rcx, r10
    rcx = v9294;

    // 0x142219e64: shr rcx, 0x3c
    rcx = t405;

    // 0x142219e68: mov r8, r10
    r8 = v9294;

    // 0x142219e6b: shr r8, 0x20
    r8 = t406;

    // 0x142219e6f: shr r8, cl
    r8 = t407;

    // 0x142219e7c: add r9, rdx
    r9 = t408;

    // 0x142219e7f: xor r8, r10
    r8 = t409;

    // 0x142219e82: imul r8, rsi
    r8 = t410;

    // 0x142219e90: mov rsi, rax
    rsi = v9281;

    // 0x142219e93: xor rsi, rdx
    rsi = t411;

    // 0x142219e96: imul rsi, rdx
    rsi = t412;

    // 0x142219e9a: mov rcx, rsi
    rcx = v9355;

    // 0x142219e9d: shr rcx, 0x3c
    rcx = t413;

    // 0x142219ea1: mov r10, rsi
    r10 = v9355;

    // 0x142219ea4: shr r10, 0x20
    r10 = t414;

    // 0x142219ea8: shr r10, cl
    r10 = t415;

    // 0x142219eab: xor r10, rsi
    r10 = t416;

    // 0x142219eae: imul r10, rdx
    r10 = t417;

    // 0x142219eb2: xor r10, r8
    r10 = t418;

    // 0x142219ebf: xor rdx, r10
    rdx = t419;

    // 0x142219ecc: mov r11, rax
    r11 = v9281;

    // 0x142219ecf: xor r11, r10
    r11 = t420;

    // 0x142219ed2: imul r11, r10
    r11 = t421;

    // 0x142219ed6: mov rcx, r11
    rcx = v9422;

    // 0x142219ed9: shr rcx, 0x3c
    rcx = t422;

    // 0x142219edd: mov rsi, r11
    rsi = v9422;

    // 0x142219ee0: shr rsi, 0x20
    rsi = t423;

    // 0x142219ee4: shr rsi, cl
    rsi = t424;

    // 0x142219ee7: xor rsi, r11
    rsi = t425;

    // 0x142219eea: imul rsi, r10
    rsi = t426;

    // 0x142219eee: xor rsi, r8
    rsi = t427;

    // 0x142219efb: mov r11, rax
    r11 = v9281;

    // 0x142219efe: xor r11, r10
    r11 = t428;

    // 0x142219f01: imul r11, r10
    r11 = t429;

    // 0x142219f05: mov rcx, r11
    rcx = v9480;

    // 0x142219f08: shr rcx, 0x3c
    rcx = t430;

    // 0x142219f0c: mov rbx, r11
    rbx = v9480;

    // 0x142219f0f: shr rbx, 0x20
    rbx = t431;

    // 0x142219f13: shr rbx, cl
    rbx = t432;

    // 0x142219f20: xor rcx, rsi
    rcx = t433;

    // 0x142219f23: or rcx, rdx
    rcx = t434;

    // 0x142219f26: xor rbx, r11
    rbx = t435;

    // 0x142219f29: imul rbx, r10
    rbx = t436;

    // 0x142219f2d: xor rbx, r8
    rbx = t437;

    // 0x142219f3a: xor r10, rbx
    r10 = t438;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7802;

    // 0x142219f5c: add rdx, r14
    rdx = v8861;

    // 0x142219f69: sub rsi, rdx
    rsi = t439;

    // 0x142219f7b: or r10, rcx
    r10 = t440;

    // 0x142219f7e: sete r11b
    r11 = t441;

    // 0x142219f82: mov r15, r11
    r15 = v9638;

    // 0x142219f8f: xor rax, r10
    rax = t442;

    // 0x142219f92: imul rax, r10
    rax = t443;

    // 0x142219f96: mov rcx, rax
    rcx = v9651;

    // 0x142219f99: shr rcx, 0x3c
    rcx = t444;

    // 0x142219f9d: mov r11, rax
    r11 = v9651;

    // 0x142219fa0: shr r11, 0x20
    r11 = t445;

    // 0x142219fa4: shr r11, cl
    r11 = t446;

    // 0x142219fae: xor r11, rax
    r11 = t447;

    // 0x142219fb1: imul r11, r10
    r11 = t448;

    // 0x142219fb5: xor r11, r8
    r11 = t449;

    // 0x142219fbf: mov rax, r11
    rax = v9709;

    // 0x142219fc2: sub rax, r14
    rax = t450;

    // 0x142219fc5: sub rax, r12
    rax = v9729;

    // 0x142219fc8: sub rax, r9
    rax = v9737;

    // 0x142219fcb: sub rax, rsi
    rax = v9745;

    // 0x142219fd8: add rcx, rax
    rcx = t451;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v6920;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v6922;

    // 0x142219fe9: add rdx, rax
    rdx = t452;

    // 0x142219fec: add rdx, rsi
    rdx = v9786;

    // 0x142219ff9: add rax, rdx
    rax = t453;

    // 0x14221a000: add rax, rcx
    rax = v9804;

    // 0x14221a00c: mov esi, r13d
    rsi = t454;

    // 0x14221a00f: and esi, edx
    rsi = t455;

    // 0x14221a011: mov eax, r13d
    rax = t456;

    // 0x14221a014: and eax, 0x144918
    rax = t457;

    // 0x14221a019: add eax, eax
    rax = t458;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    r12 = t459;

    // 0x14221a022: and r12d, edx
    r12 = t460;

    // 0x14221a025: neg eax
    rax = t461;

    // 0x14221a027: lea r15d, [rax + r13]
    r15 = t462;

    // 0x14221a02b: add r15d, 0x344918
    r15 = t463;

    // 0x14221a032: and r15d, edx
    r15 = t464;

    // 0x14221a035: mov rax, r13
    rax = v8364;

    // 0x14221a038: shr rax, 0x16
    rax = t465;

    // 0x14221a03c: mov ecx, eax
    rcx = t466;

    // 0x14221a03e: and ecx, edx
    rcx = t467;

    // 0x14221a040: mov rdi, r13
    rdi = v8364;

    // 0x14221a043: mov r14, r13
    r14 = v8364;

    // 0x14221a046: shr rdi, 0x15
    rdi = t468;

    // 0x14221a04a: and edi, 0x33575f
    rdi = t469;

    // 0x14221a056: seta r11b
    r11 = t470;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v6374;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v6730;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v6885;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v7195;

    // 0x14221a095: mov r9, qword ptr [r8 + 0x198]
    r9 = v7272;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v7766;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v7974;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8246;

    // 0x14221a0b6: adc eax, 0x39abaf
    rax = t471;

    // 0x14221a0bb: mov esi, eax
    rsi = t471;

    // 0x14221a0bd: sub esi, edi
    rsi = t472;

    // 0x14221a0bf: sub esi, r11d
    rsi = t473;

    // 0x14221a0c2: mov r12d, esi
    r12 = t473;

    // 0x14221a0c5: shl rsi, 0x16
    rsi = t474;

    // 0x14221a0c9: or rsi, r15
    rsi = t475;

    // 0x14221a0cc: and r12d, edx
    r12 = t476;

    // 0x14221a0cf: and eax, edx
    rax = t477;

    // 0x14221a0d1: mov r8, r14
    r8 = v9930;

    // 0x14221a0d8: mov rdx, r14
    rdx = v9930;

    // 0x14221a0db: shr rdx, 0x2c
    rdx = t478;

    // 0x14221a0df: shr r8, 0x2b
    r8 = t479;

    // 0x14221a0e3: and r8d, 0x449c3
    r8 = t480;

    // 0x14221a0ea: add edi, r11d
    rdi = t481;

    // 0x14221a0ed: neg edi
    rdi = t482;

    // 0x14221a0f8: sete r9b
    r9 = t483;

    // 0x14221a0fc: and r9d, r11d
    r9 = t484;

    // 0x14221a104: seta dil
    rdi = t485;

    // 0x14221a108: or edi, r9d
    rdi = t486;

    // 0x14221a10b: add edi, r8d
    rdi = t487;

    // 0x14221a110: adc edx, 0
    rdx = t488;

    // 0x14221a113: sub edx, edi
    rdx = t489;

    // 0x14221a11f: and r10, rsi
    r10 = t490;

    // 0x14221a122: add edx, 0x224e1
    rdx = t491;

    // 0x14221a128: shl rdx, 0x2c
    rdx = t492;

    // 0x14221a12c: or r10, rdx
    r10 = t493;

    // 0x14221a12f: mov al, byte ptr [rbp - 1]
    rax = t494;

    // 0x14221a132: or al, bl
    rax = t495;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v8685;

    // 0x14221a144: sub r13, r10
    r13 = t496;

    // 0x14221a147: mov rsi, r13
    rsi = v10339;

    // 0x14221a14a: imul rsi, rax
    rsi = t497;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v9176;

    // 0x14221a152: mov rax, r14
    rax = v10353;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v9057;

    // 0x14221a159: or rax, r12
    rax = v10357;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v7595;

    // 0x14221a181: mov r8, rcx
    r8 = v10390;

    // 0x14221a184: sub r8, r10
    r8 = t498;

    // 0x14221a187: sub r8, rsi
    r8 = t499;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t500;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v10005;

    // 0x14221a196: sub r11, r9
    r11 = t501;

    // 0x14221a199: add r9, r8
    r9 = v10420;

    // 0x14221a19c: sub r11, r8
    r11 = v10424;

    // 0x14221a19f: add r8, rsi
    r8 = v10349;

    // 0x14221a1a2: sub r13, r8
    r13 = t502;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v9607;

    // 0x14221a1ad: add r9, r11
    r9 = v10432;

    // 0x14221a1b0: sub r13, r11
    r13 = v10456;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v9680;

    // 0x14221a1bb: add r13, r9
    r13 = v10470;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9966;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t503;

    // 0x14221a1cf: add r8, rsi
    r8 = t504;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9152;

    // 0x14221a1d9: or rdx, qword ptr [rbp - 0xb8]
    rdx = t505;

    // 0x14221a1e0: or r11, rax
    r11 = v10464;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t506;

    // 0x14221a1ea: or rdx, qword ptr [rbp - 0xc0]
    rdx = t507;

    // 0x14221a1f1: setne dl
    rdx = t508;

    // 0x14221a1f4: or dl, sil
    rdx = t509;

    // 0x14221a1f7: and dl, bl
    rdx = t510;

    // 0x14221a1f9: movzx edx, dl
    rdx = t511;

    // 0x14221a1fc: or rdx, r11
    rdx = v10570;

    // 0x14221a1ff: imul r8, rdx
    r8 = t512;

    // 0x14221a203: add r8, rcx
    r8 = t513;

    // 0x14221a21a: mov cl, byte ptr [rbp - 2]
    rcx = t514;

    // 0x14221a21d: or cl, byte ptr [rbp - 1]
    rcx = t514;

    // 0x14221a220: and dil, cl
    rdi = t515;

    // 0x14221a223: movzx ecx, dil
    rcx = t516;

    // 0x14221a227: mov rax, r11
    rax = v10529;

    // 0x14221a22a: or rax, r12
    rax = v10357;

    // 0x14221a22d: or rcx, r14
    rcx = v10626;

    // 0x14221a230: or rcx, rax
    rcx = v10637;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v9992;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9979;

    // 0x14221a23e: sub rax, rdi
    rax = t517;

    // 0x14221a241: imul rax, rdx
    rax = t518;

    // 0x14221a245: add rax, rdi
    rax = t519;

    // 0x14221a25d: imul rcx, rax
    rcx = t520;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v8685;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = t521;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = t522;

    // 0x14221a26d: imul r10, rax
    r10 = t523;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v9930;

    // 0x14221a27f: mov r9, rax
    r9 = v10725;

    // 0x14221a282: and r9, rdx
    r9 = t524;

    // 0x14221a285: add r9, r9
    r9 = t525;

    // 0x14221a288: add rdx, rax
    rdx = t526;

    // 0x14221a28b: mov rsi, rdx
    rsi = v10744;

    // 0x14221a28e: sub rdx, r9
    rdx = t527;

    // 0x14221a29b: and rsi, r9
    rsi = t528;

    // 0x14221a29e: and rdx, r9
    rdx = t529;

    // 0x14221a2ae: add rcx, r9
    rcx = t530;

    // 0x14221a2b1: mov r15, rax
    r15 = v10725;

    // 0x14221a2b4: shr r15, 0x2a
    r15 = t531;

    // 0x14221a2b8: shr rax, 0x29
    rax = t532;

    // 0x14221a2bc: and eax, 0x2a2d9a
    rax = t533;

    // 0x14221a2c1: mov r12, rax
    r12 = v10813;

    // 0x14221a2c9: seta al
    rax = t534;

    // 0x14221a2cc: or eax, r12d
    rax = t535;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6920;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v9816;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10667;

    // 0x14221a2fe: mov r13, rsi
    r13 = v10857;

    // 0x14221a301: adc r15d, 0
    r15 = t536;

    // 0x14221a305: sub r15d, eax
    r15 = t537;

    // 0x14221a308: add r15d, 0x1516cd
    r15 = t538;

    // 0x14221a30f: shl r15, 0x2a
    r15 = t539;

    // 0x14221a313: or r15, rdx
    r15 = t540;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = t541;

    // 0x14221a31a: mov rax, r15
    rax = v10954;

    // 0x14221a31d: sub rax, r10
    rax = t542;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10359;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10005;

    // 0x14221a32c: sub rcx, r10
    rcx = t543;

    // 0x14221a32f: sub rcx, rax
    rcx = v10987;

    // 0x14221a336: add rax, r10
    rax = v10961;

    // 0x14221a339: add rax, rcx
    rax = v11007;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10018;

    // 0x14221a34a: sub rcx, rbx
    rcx = t544;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t545;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = t546;

    // 0x14221a356: sub r15, rbx
    r15 = t547;

    // 0x14221a359: sub r14, rax
    r14 = t548;

    // 0x14221a35c: add r15, r14
    r15 = t549;

    // 0x14221a363: add rdi, r14
    rdi = t550;

    // 0x14221a366: add r14, rcx
    r14 = t551;

    // 0x14221a369: add rax, r9
    rax = t552;

    // 0x14221a36c: sub rdi, r15
    rdi = v11078;

    // 0x14221a36f: sub r14, r15
    r14 = v11086;

    // 0x14221a372: add rax, r15
    rax = v11094;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v9607;

    // 0x14221a37d: sub r14, rdi
    r14 = v11110;

    // 0x14221a380: add rax, rdi
    rax = v11118;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v9680;

    // 0x14221a38b: add rax, r14
    rax = v11140;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8756;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9245;

    // 0x14221a3a3: sub rcx, rdx
    rcx = t553;

    // 0x14221a3b0: add rax, rcx
    rax = t554;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9176;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9709;

    // 0x14221a3c2: sub rcx, rdx
    rcx = t555;

    // 0x14221a3c5: sub rcx, rax
    rcx = v11203;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v11211;

    // 0x14221a3d5: add rcx, rsi
    rcx = t556;

    // 0x14221a3d8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t557;

    // 0x14221a3df: add rdx, rax
    rdx = v11231;

    // 0x14221a3ec: add rax, rdx
    rax = t558;

    // 0x14221a3f3: add rax, rcx
    rax = v11249;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v8652;

    // 0x14221a40b: imul rax, r8
    rax = v11280;

    // 0x14221a419: imul r8, rcx
    r8 = v11288;

    // 0x14221a42a: imul rcx, qword ptr [rbp - 0x28]
    rcx = t559;

    // 0x14221a42f: sub r8, rcx
    r8 = t560;

    // 0x14221a43c: add rdx, r8
    rdx = t561;

    // 0x14221a444: sub r8, rdx
    r8 = v11308;

    // 0x14221a451: add rsi, r8
    rsi = t562;

    // 0x14221a458: sub r8, rsi
    r8 = v11330;

    // 0x14221a465: add rdi, r8
    rdi = t563;

    // 0x14221a46c: sub r8, rdi
    r8 = v11352;

    // 0x14221a46f: mov r9, r8
    r9 = v11374;

    // 0x14221a47c: add r8, r9
    r8 = t564;

    // 0x14221a48a: add rax, rcx
    rax = t565;

    // 0x14221a48d: add rax, rdx
    rax = v11406;

    // 0x14221a490: add rax, rsi
    rax = v11414;

    // 0x14221a493: add rax, rdi
    rax = v11422;

    // 0x14221a496: add rax, r8
    rax = v11430;

    // 0x14221a4a3: add rcx, rax
    rcx = t566;

    // 0x14221a4a6: add rcx, qword ptr [rbp - 0x60]
    rcx = t567;

    // 0x14221a4aa: mov r12, r13
    r12 = v10918;

    // 0x14221a4b4: pop rbp
    rbp = v7568;

    // 0x14045660f: mov rsp, r12
    rsp = v11464;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10492;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10583;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10788;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10905;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11015;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7068;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11154;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f8670: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x1400f8674: mov rax, rcx
    rax = v11492;

    // 0x1400f8677: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400f8681: mov rbx, rcx
    rbx = v11492;

    // 0x1400f8684: imul rbx, r8
    rbx = t568;

    // 0x1400f8688: mov r9, rbx
    r9 = v11632;

    // 0x1400f868b: shr r9, 0x20
    r9 = t569;

    // 0x1400f868f: mov rcx, rbx
    rcx = v11632;

    // 0x1400f8692: shr rcx, 0x3c
    rcx = t570;

    // 0x1400f8696: shr r9, cl
    r9 = t571;

    // 0x1400f8699: mov rsi, rdx
    rsi = v11548;

    // 0x1400f869c: mov rdx, qword ptr [rdx + 8]
    rdx = 0x0;

    // 0x1400f86a0: add rsi, 8
    rsi = t572;

    // 0x1400f86a9: xor rbx, r9
    rbx = t573;

    // 0x1400f86ac: imul rbx, r8
    rbx = t574;

    // 0x1400f86b0: xor rbx, rax
    rbx = t575;

    // 0x1400f86bd: imul rcx, rbx
    rcx = t576;

    // 0x1400f86cb: xor rdi, rax
    rdi = t577;

    // 0x1400f86ce: xor rdi, rcx
    rdi = t578;

    // 0x1400f86db: imul rax, rbx
    rax = t579;

    // 0x1400f86e6: sub r14, rax
    r14 = t580;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    rcx = t581;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    rcx = t582;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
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
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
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
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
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
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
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
    *(uint8_t*)0x7fff001fef2f = t618;
    *(uint8_t*)0x7fff001fef2e = t619;
    *(uint8_t*)0x7fff001fef2d = t620;
    *(uint8_t*)0x7fff001fef2c = t621;
    *(uint8_t*)0x7fff001fef2b = t622;
    *(uint8_t*)0x7fff001fef2a = t623;
    *(uint8_t*)0x7fff001fef29 = t624;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t625;
    *(uint8_t*)0x7fff001fef3e = t626;
    *(uint8_t*)0x7fff001fef3d = t627;
    *(uint8_t*)0x7fff001fef3c = t628;
    *(uint8_t*)0x7fff001fef3b = t629;
    *(uint8_t*)0x7fff001fef3a = t630;
    *(uint8_t*)0x7fff001fef39 = t631;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t632;
    *(uint8_t*)0x7fff001fef46 = t633;
    *(uint8_t*)0x7fff001fef45 = t634;
    *(uint8_t*)0x7fff001fef44 = t635;
    *(uint8_t*)0x7fff001fef43 = t636;
    *(uint8_t*)0x7fff001fef42 = t637;
    *(uint8_t*)0x7fff001fef41 = t638;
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
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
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
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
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
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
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

    // 0x14046699d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14199e53b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14199e54c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140972031: push rbp
    *(uint8_t*)0x7fff001fee37 = t639;
    *(uint8_t*)0x7fff001fee36 = t640;
    *(uint8_t*)0x7fff001fee35 = t641;
    *(uint8_t*)0x7fff001fee34 = t642;
    *(uint8_t*)0x7fff001fee33 = t643;
    *(uint8_t*)0x7fff001fee32 = t644;
    *(uint8_t*)0x7fff001fee31 = t645;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14097206d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x71bde672d0386e8e;

    // 0x140972073: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x140972083: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbccf45fb31c9027c;

    // 0x14097208a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140972098: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbccf45fb31c9027b;

    // 0x1409720ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1409720ce: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2943;

    // 0x1409720e5: mov edx, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x1409720e7: and edx, edi
    *(bytes<0>*)<sym> = t668;

    // 0x1409720e9: add edx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x1409720eb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t670;
    *(uint8_t*)0x7fff001fedf6 = t671;
    *(uint8_t*)0x7fff001fedf5 = t672;
    *(uint8_t*)0x7fff001fedf4 = t673;
    *(uint8_t*)0x7fff001fedf3 = t674;
    *(uint8_t*)0x7fff001fedf2 = t675;
    *(uint8_t*)0x7fff001fedf1 = t676;
    *(uint64_t*)0x7fff001fedf0 = v2995;

    // 0x1409720ef: mov eax, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x1409720f1: sub eax, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1409720f3: add eax, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1409720fb: and eax, r10d
    *(bytes<0>*)<sym> = t679;

    // 0x140972101: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t680;
    *(uint8_t*)0x7fff001fed26 = t681;
    *(uint8_t*)0x7fff001fed25 = t682;
    *(uint8_t*)0x7fff001fed24 = t683;
    *(uint8_t*)0x7fff001fed23 = t684;
    *(uint8_t*)0x7fff001fed22 = t685;
    *(uint8_t*)0x7fff001fed21 = t686;
    *(uint64_t*)0x7fff001fed20 = v3038;

    // 0x140972116: and edx, 0x14e8b0
    *(bytes<0>*)<sym> = t687;

    // 0x14097211c: add r8d, edi
    *(bytes<0>*)<sym> = t688;

    // 0x140972122: and r8d, r10d
    *(bytes<0>*)<sym> = t689;

    // 0x140972127: cmp r8d, edi
    *(bytes<0>*)<sym> = t690;

    // 0x14097212d: add esi, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x140972131: sub eax, edx
    *(bytes<0>*)<sym> = t692;

    // 0x140972135: cmp r9d, r8d
    *(bytes<0>*)<sym> = t693;

    // 0x14097213c: sub eax, edi
    *(bytes<0>*)<sym> = t694;

    // 0x14097213e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t695;
    *(uint8_t*)0x7fff001fed1e = t696;
    *(uint8_t*)0x7fff001fed1d = t697;
    *(uint8_t*)0x7fff001fed1c = t698;
    *(uint8_t*)0x7fff001fed1b = t699;
    *(uint8_t*)0x7fff001fed1a = t700;
    *(uint8_t*)0x7fff001fed19 = t701;
    *(uint64_t*)0x7fff001fed18 = v3158;

    // 0x14097214b: lea r8d, [rax + r11]
    *(bytes<0>*)<sym> = t702;

    // 0x14097214f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t703;
    *(uint8_t*)0x7fff001fed2e = t704;
    *(uint8_t*)0x7fff001fed2d = t705;
    *(uint8_t*)0x7fff001fed2c = t706;
    *(uint8_t*)0x7fff001fed2b = t707;
    *(uint8_t*)0x7fff001fed2a = t708;
    *(uint8_t*)0x7fff001fed29 = t709;
    *(uint64_t*)0x7fff001fed28 = v3180;

    // 0x140972159: and ecx, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x14097215c: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = t711;
    *(uint8_t*)0x7fff001fedde = t712;
    *(uint8_t*)0x7fff001feddd = t713;
    *(uint8_t*)0x7fff001feddc = t714;
    *(uint32_t*)0x7fff001feddc = v3195;

    // 0x14097216c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t715;
    *(uint8_t*)0x7fff001fee1e = t716;
    *(uint8_t*)0x7fff001fee1d = t717;
    *(uint8_t*)0x7fff001fee1c = t718;
    *(uint8_t*)0x7fff001fee1b = t719;
    *(uint8_t*)0x7fff001fee1a = t720;
    *(uint8_t*)0x7fff001fee19 = t721;
    *(uint64_t*)0x7fff001fee18 = v3093;

    // 0x14097217b: and r9d, 0x44d3
    *(bytes<0>*)<sym> = t722;

    // 0x140972182: add r11d, esi
    *(bytes<0>*)<sym> = t723;

    // 0x140972185: and r11d, r10d
    *(bytes<0>*)<sym> = t724;

    // 0x14097218b: cmp r11d, 0x8a7458
    *(bytes<0>*)<sym> = t725;

    // 0x140972199: test esi, 0xffffff
    *(bytes<0>*)<sym> = t726;

    // 0x1409721a3: and r10d, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x1409721a6: or r10d, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x1409721ab: cmp ecx, r11d
    *(bytes<0>*)<sym> = t729;

    // 0x1409721b4: or edx, edi
    *(bytes<0>*)<sym> = t730;

    // 0x1409721b9: and ebx, edi
    *(bytes<0>*)<sym> = t731;

    // 0x1409721bb: or ebx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1409721bd: add ebx, r9d
    *(bytes<0>*)<sym> = t733;

    // 0x1409721c0: add r10d, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x1409721c3: sub r10d, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x1409721c6: add r10d, 0x2269
    *(bytes<0>*)<sym> = t736;

    // 0x1409721e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t737;
    *(uint8_t*)0x7fff001fedb6 = t738;
    *(uint8_t*)0x7fff001fedb5 = t739;
    *(uint8_t*)0x7fff001fedb4 = t740;
    *(uint8_t*)0x7fff001fedb3 = t741;
    *(uint8_t*)0x7fff001fedb2 = t742;
    *(uint8_t*)0x7fff001fedb1 = t743;
    *(uint64_t*)0x7fff001fedb0 = v3440;

    // 0x1409721f5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7d83b79506d3f89;

    // 0x140972208: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7d83b79506d3f8a;

    // 0x140972211: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3489;

    // 0x14097224b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x1409722bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140972300: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140972343: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14097234e: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1409723c0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xed;
    *(uint64_t*)0x7fff001fed30 = v3982;

    // 0x1409723f4: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3513;

    // 0x140972433: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v4107;

    // 0x140972484: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xc8;
    *(uint8_t*)0x7fff001fed46 = 0xf6;
    *(uint8_t*)0x7fff001fed45 = 0x5e;
    *(uint8_t*)0x7fff001fed44 = 0x17;
    *(uint8_t*)0x7fff001fed43 = 0xf6;
    *(uint8_t*)0x7fff001fed42 = 0x11;
    *(uint8_t*)0x7fff001fed41 = 0x68;
    *(uint64_t*)0x7fff001fed40 = v4196;

    // 0x14097254d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x140972599: cmp r13, rcx
    *(bytes<0>*)<sym> = t744;

    // 0x1409725cb: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3558;

    // 0x1409725d5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4593;

    // 0x1409725e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t745;
    *(uint8_t*)0x7fff001fed8e = t746;
    *(uint8_t*)0x7fff001fed8d = t747;
    *(uint8_t*)0x7fff001fed8c = t748;
    *(uint8_t*)0x7fff001fed8b = t749;
    *(uint8_t*)0x7fff001fed8a = t750;
    *(uint8_t*)0x7fff001fed89 = t751;
    *(uint64_t*)0x7fff001fed88 = v4608;

    // 0x1409725ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4621;

    // 0x1409725fa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t752;
    *(uint8_t*)0x7fff001fed86 = t753;
    *(uint8_t*)0x7fff001fed85 = t754;
    *(uint8_t*)0x7fff001fed84 = t755;
    *(uint8_t*)0x7fff001fed83 = t756;
    *(uint8_t*)0x7fff001fed82 = t757;
    *(uint8_t*)0x7fff001fed81 = t758;
    *(uint64_t*)0x7fff001fed80 = v4634;

    // 0x140972608: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t759;
    *(uint8_t*)0x7fff001fedc6 = t760;
    *(uint8_t*)0x7fff001fedc5 = t761;
    *(uint8_t*)0x7fff001fedc4 = t762;
    *(uint8_t*)0x7fff001fedc3 = t763;
    *(uint8_t*)0x7fff001fedc2 = t764;
    *(uint8_t*)0x7fff001fedc1 = t765;
    *(uint64_t*)0x7fff001fedc0 = v4647;

    // 0x140972613: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t766;
    *(uint8_t*)0x7fff001fed7e = t767;
    *(uint8_t*)0x7fff001fed7d = t768;
    *(uint8_t*)0x7fff001fed7c = t769;
    *(uint8_t*)0x7fff001fed7b = t770;
    *(uint8_t*)0x7fff001fed7a = t771;
    *(uint8_t*)0x7fff001fed79 = t772;
    *(uint64_t*)0x7fff001fed78 = v4660;

    // 0x140972621: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t773;
    *(uint8_t*)0x7fff001fed4e = t774;
    *(uint8_t*)0x7fff001fed4d = t775;
    *(uint8_t*)0x7fff001fed4c = t776;
    *(uint8_t*)0x7fff001fed4b = t777;
    *(uint8_t*)0x7fff001fed4a = t778;
    *(uint8_t*)0x7fff001fed49 = t779;
    *(uint64_t*)0x7fff001fed48 = v4673;

    // 0x14097263a: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed0f = t780;
    *(uint8_t*)0x7fff001fed0e = t781;
    *(uint8_t*)0x7fff001fed0d = t782;
    *(uint8_t*)0x7fff001fed0c = t783;
    *(uint8_t*)0x7fff001fed0b = t784;
    *(uint8_t*)0x7fff001fed0a = t785;
    *(uint8_t*)0x7fff001fed09 = t786;
    *(uint64_t*)0x7fff001fed08 = v4688;

    // 0x14097263e: and r8d, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x140972644: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t788;
    *(uint8_t*)0x7fff001fed5e = t789;
    *(uint8_t*)0x7fff001fed5d = t790;
    *(uint8_t*)0x7fff001fed5c = t791;
    *(uint8_t*)0x7fff001fed5b = t792;
    *(uint8_t*)0x7fff001fed5a = t793;
    *(uint8_t*)0x7fff001fed59 = t794;
    *(uint64_t*)0x7fff001fed58 = v4704;

    // 0x140972723: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4966;

    // 0x140972749: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t795;

    // 0x140972752: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5024;

    // 0x140972792: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v5110;

    // 0x140972837: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5302;

    // 0x140972855: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5342;

    // 0x140972879: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5383;

    // 0x1409728cb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5485;

    // 0x140972905: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v5549;

    // 0x140972913: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5580;

    // 0x140972a3d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5922;

    // 0x140972a77: neg ecx
    *(bytes<0>*)<sym> = t796;

    // 0x140972a79: add ebx, ecx
    *(bytes<0>*)<sym> = t797;

    // 0x140972a7b: add ebx, 0x65888f
    *(bytes<0>*)<sym> = t798;

    // 0x140972a98: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t799;
    *(uint8_t*)0x7fff001fee06 = t800;
    *(uint8_t*)0x7fff001fee05 = t801;
    *(uint8_t*)0x7fff001fee04 = t802;
    *(uint8_t*)0x7fff001fee03 = t803;
    *(uint8_t*)0x7fff001fee02 = t804;
    *(uint8_t*)0x7fff001fee01 = t805;
    *(uint64_t*)0x7fff001fee00 = v6044;

    // 0x140972ad0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6024;

    // 0x140972ad7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t806;
    *(uint8_t*)0x7fff001fedf6 = t807;
    *(uint8_t*)0x7fff001fedf5 = t808;
    *(uint8_t*)0x7fff001fedf4 = t809;
    *(uint8_t*)0x7fff001fedf3 = t810;
    *(uint8_t*)0x7fff001fedf2 = t811;
    *(uint8_t*)0x7fff001fedf1 = t812;
    *(uint64_t*)0x7fff001fedf0 = v6147;

    // 0x140972bbd: or edx, 0x7ffff
    *(bytes<0>*)<sym> = t813;

    // 0x140972bca: lea r13d, [rdi - 0x6d8ba9]
    *(bytes<0>*)<sym> = t814;

    // 0x140972bd1: sub r13d, edx
    *(bytes<0>*)<sym> = t815;

    // 0x140972bdc: and r12d, eax
    *(bytes<0>*)<sym> = t816;

    // 0x140972bed: and ebx, eax
    *(bytes<0>*)<sym> = t817;

    // 0x140972bf1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t818;

    // 0x140972bf6: add edi, eax
    *(bytes<0>*)<sym> = t819;

    // 0x140972bf8: add edi, 0xff927457
    *(bytes<0>*)<sym> = t820;

    // 0x140972c03: and edi, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x140972c05: add edx, eax
    *(bytes<0>*)<sym> = t822;

    // 0x140972c07: neg edx
    *(bytes<0>*)<sym> = t823;

    // 0x140972c0b: test edx, 0xf80001
    *(bytes<0>*)<sym> = t824;

    // 0x140972c14: and ecx, eax
    *(bytes<0>*)<sym> = t825;

    // 0x140972c18: cmp r12d, edi
    *(bytes<0>*)<sym> = t826;

    // 0x140972c1e: or eax, ecx
    *(bytes<0>*)<sym> = t827;

    // 0x140972c20: cmp edi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t828;

    // 0x140972c3c: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0xf6;
    *(uint8_t*)0x7fff001fed0d = 0x5e;
    *(uint8_t*)0x7fff001fed0c = 0x17;
    *(uint8_t*)0x7fff001fed0b = 0xf6;
    *(uint8_t*)0x7fff001fed0a = 0x11;
    *(uint8_t*)0x7fff001fed09 = 0x68;
    *(uint64_t*)0x7fff001fed08 = v6614;

    // 0x140972c4d: neg eax
    *(bytes<0>*)<sym> = t829;

    // 0x140972d28: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t830;
    *(uint8_t*)0x7fff001fee46 = t831;
    *(uint8_t*)0x7fff001fee45 = t832;
    *(uint8_t*)0x7fff001fee44 = t833;
    *(uint8_t*)0x7fff001fee43 = t834;
    *(uint8_t*)0x7fff001fee42 = t835;
    *(uint8_t*)0x7fff001fee41 = t836;
    *(uint64_t*)0x7fff001fee40 = v6922;

    // 0x140972d2c: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v6374;

    // 0x140972d31: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t844;
    *(uint8_t*)0x7fff001fee76 = t845;
    *(uint8_t*)0x7fff001fee75 = t846;
    *(uint8_t*)0x7fff001fee74 = t847;
    *(uint8_t*)0x7fff001fee73 = t848;
    *(uint8_t*)0x7fff001fee72 = t849;
    *(uint8_t*)0x7fff001fee71 = t850;
    *(uint64_t*)0x7fff001fee70 = v6730;

    // 0x140972d36: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t851;
    *(uint8_t*)0x7fff001fef2e = t852;
    *(uint8_t*)0x7fff001fef2d = t853;
    *(uint8_t*)0x7fff001fef2c = t854;
    *(uint8_t*)0x7fff001fef2b = t855;
    *(uint8_t*)0x7fff001fef2a = t856;
    *(uint8_t*)0x7fff001fef29 = t857;
    *(uint64_t*)0x7fff001fef28 = v6885;

    // 0x140972d5d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t858;
    *(uint8_t*)0x7fff001fef36 = t859;
    *(uint8_t*)0x7fff001fef35 = t860;
    *(uint8_t*)0x7fff001fef34 = t861;
    *(uint8_t*)0x7fff001fef33 = t862;
    *(uint8_t*)0x7fff001fef32 = t863;
    *(uint8_t*)0x7fff001fef31 = t864;
    *(uint64_t*)0x7fff001fef30 = v7009;

    // 0x140972d90: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t865;
    *(uint8_t*)0x7fff001fef9e = t866;
    *(uint8_t*)0x7fff001fef9d = t867;
    *(uint8_t*)0x7fff001fef9c = t868;
    *(uint8_t*)0x7fff001fef9b = t869;
    *(uint8_t*)0x7fff001fef9a = t870;
    *(uint8_t*)0x7fff001fef99 = t871;
    *(uint64_t*)0x7fff001fef98 = v7068;

    // 0x140972de6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t872;
    *(uint8_t*)0x7fff001fefb6 = t873;
    *(uint8_t*)0x7fff001fefb5 = t874;
    *(uint8_t*)0x7fff001fefb4 = t875;
    *(uint8_t*)0x7fff001fefb3 = t876;
    *(uint8_t*)0x7fff001fefb2 = t877;
    *(uint8_t*)0x7fff001fefb1 = t878;
    *(uint64_t*)0x7fff001fefb0 = v7195;

    // 0x140972e3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7272;

    // 0x140972e85: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7343;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fee37 = t879;
    *(uint8_t*)0x7fff001fee36 = t880;
    *(uint8_t*)0x7fff001fee35 = t881;
    *(uint8_t*)0x7fff001fee34 = t882;
    *(uint8_t*)0x7fff001fee33 = t883;
    *(uint8_t*)0x7fff001fee32 = t884;
    *(uint8_t*)0x7fff001fee31 = t885;
    *(uint64_t*)0x7fff001fee30 = v7568;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a43;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a44;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v7630;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca261c2628616fc5;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xca261c2628616fc6;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7766;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb3dd9af9424b44f0;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v7916;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7802;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7974;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8246;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = t886;

    // 0x142219b49: and esi, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8652;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t888;
    *(uint8_t*)0x7fff001fee2e = t888;

    // 0x142219c6e: and ecx, edx
    *(bytes<0>*)<sym> = t889;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t890;
    *(uint8_t*)0x7fff001fee0e = t891;
    *(uint8_t*)0x7fff001fee0d = t892;
    *(uint8_t*)0x7fff001fee0c = t893;
    *(uint8_t*)0x7fff001fee0b = t894;
    *(uint8_t*)0x7fff001fee0a = t895;
    *(uint8_t*)0x7fff001fee09 = t896;
    *(uint64_t*)0x7fff001fee08 = v8685;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t897;
    *(uint8_t*)0x7fff001fed5e = t898;
    *(uint8_t*)0x7fff001fed5d = t899;
    *(uint8_t*)0x7fff001fed5c = t900;
    *(uint8_t*)0x7fff001fed5b = t901;
    *(uint8_t*)0x7fff001fed5a = t902;
    *(uint8_t*)0x7fff001fed59 = t903;
    *(uint64_t*)0x7fff001fed58 = v8756;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v6920;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t904;
    *(uint8_t*)0x7fff001fed76 = t905;
    *(uint8_t*)0x7fff001fed75 = t906;
    *(uint8_t*)0x7fff001fed74 = t907;
    *(uint8_t*)0x7fff001fed73 = t908;
    *(uint8_t*)0x7fff001fed72 = t909;
    *(uint8_t*)0x7fff001fed71 = t910;
    *(uint64_t*)0x7fff001fed70 = v8980;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t911;
    *(uint8_t*)0x7fff001fed7e = t912;
    *(uint8_t*)0x7fff001fed7d = t913;
    *(uint8_t*)0x7fff001fed7c = t914;
    *(uint8_t*)0x7fff001fed7b = t915;
    *(uint8_t*)0x7fff001fed7a = t916;
    *(uint8_t*)0x7fff001fed79 = t917;
    *(uint64_t*)0x7fff001fed78 = v9020;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9057;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t918;
    *(uint8_t*)0x7fff001fed96 = t919;
    *(uint8_t*)0x7fff001fed95 = t920;
    *(uint8_t*)0x7fff001fed94 = t921;
    *(uint8_t*)0x7fff001fed93 = t922;
    *(uint8_t*)0x7fff001fed92 = t923;
    *(uint8_t*)0x7fff001fed91 = t924;
    *(uint64_t*)0x7fff001fed90 = v9152;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9176;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t925;
    *(uint8_t*)0x7fff001fed6e = t926;
    *(uint8_t*)0x7fff001fed6d = t927;
    *(uint8_t*)0x7fff001fed6c = t928;
    *(uint8_t*)0x7fff001fed6b = t929;
    *(uint8_t*)0x7fff001fed6a = t930;
    *(uint8_t*)0x7fff001fed69 = t931;
    *(uint64_t*)0x7fff001fed68 = v9245;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x78;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x80;
    *(uint8_t*)0x7fff001fedab = 0x88;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xc4;
    *(uint64_t*)0x7fff001feda8 = v7595;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9607;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9680;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t932;
    *(uint8_t*)0x7fff001fed86 = t933;
    *(uint8_t*)0x7fff001fed85 = t934;
    *(uint8_t*)0x7fff001fed84 = t935;
    *(uint8_t*)0x7fff001fed83 = t936;
    *(uint8_t*)0x7fff001fed82 = t937;
    *(uint8_t*)0x7fff001fed81 = t938;
    *(uint64_t*)0x7fff001fed80 = v9709;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t939;
    *(uint8_t*)0x7fff001fed8e = t940;
    *(uint8_t*)0x7fff001fed8d = t941;
    *(uint8_t*)0x7fff001fed8c = t942;
    *(uint8_t*)0x7fff001fed8b = t943;
    *(uint8_t*)0x7fff001fed8a = t944;
    *(uint8_t*)0x7fff001fed89 = t945;
    *(uint64_t*)0x7fff001fed88 = v9773;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t946;
    *(uint8_t*)0x7fff001fedd6 = t947;
    *(uint8_t*)0x7fff001fedd5 = t948;
    *(uint8_t*)0x7fff001fedd4 = t949;
    *(uint8_t*)0x7fff001fedd3 = t950;
    *(uint8_t*)0x7fff001fedd2 = t951;
    *(uint8_t*)0x7fff001fedd1 = t952;
    *(uint64_t*)0x7fff001fedd0 = v9816;

    // 0x14221a00c: mov esi, r13d
    *(bytes<0>*)<sym> = t953;

    // 0x14221a00f: and esi, edx
    *(bytes<0>*)<sym> = t954;

    // 0x14221a011: mov eax, r13d
    *(bytes<0>*)<sym> = t953;

    // 0x14221a014: and eax, 0x144918
    *(bytes<0>*)<sym> = t955;

    // 0x14221a019: add eax, eax
    *(bytes<0>*)<sym> = t956;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    *(bytes<0>*)<sym> = t957;

    // 0x14221a022: and r12d, edx
    *(bytes<0>*)<sym> = t958;

    // 0x14221a025: neg eax
    *(bytes<0>*)<sym> = t959;

    // 0x14221a027: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t960;

    // 0x14221a02b: add r15d, 0x344918
    *(bytes<0>*)<sym> = t961;

    // 0x14221a032: and r15d, edx
    *(bytes<0>*)<sym> = t962;

    // 0x14221a03c: mov ecx, eax
    *(bytes<0>*)<sym> = t963;

    // 0x14221a03e: and ecx, edx
    *(bytes<0>*)<sym> = t964;

    // 0x14221a04a: and edi, 0x33575f
    *(bytes<0>*)<sym> = t965;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = t966;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t967;
    *(uint8_t*)0x7fff001fedbe = t968;
    *(uint8_t*)0x7fff001fedbd = t969;
    *(uint8_t*)0x7fff001fedbc = t970;
    *(uint8_t*)0x7fff001fedbb = t971;
    *(uint8_t*)0x7fff001fedba = t972;
    *(uint8_t*)0x7fff001fedb9 = t973;
    *(uint64_t*)0x7fff001fedb8 = v9966;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v9979;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t974;
    *(uint8_t*)0x7fff001fee26 = t975;
    *(uint8_t*)0x7fff001fee25 = t976;
    *(uint8_t*)0x7fff001fee24 = t977;
    *(uint8_t*)0x7fff001fee23 = t978;
    *(uint8_t*)0x7fff001fee22 = t979;
    *(uint8_t*)0x7fff001fee21 = t980;
    *(uint64_t*)0x7fff001fee20 = v9992;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t981;
    *(uint8_t*)0x7fff001fedde = t982;
    *(uint8_t*)0x7fff001feddd = t983;
    *(uint8_t*)0x7fff001feddc = t984;
    *(uint8_t*)0x7fff001feddb = t985;
    *(uint8_t*)0x7fff001fedda = t986;
    *(uint8_t*)0x7fff001fedd9 = t987;
    *(uint64_t*)0x7fff001fedd8 = v10005;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t988;
    *(uint8_t*)0x7fff001fed9e = t989;
    *(uint8_t*)0x7fff001fed9d = t990;
    *(uint8_t*)0x7fff001fed9c = t991;
    *(uint8_t*)0x7fff001fed9b = t992;
    *(uint8_t*)0x7fff001fed9a = t993;
    *(uint8_t*)0x7fff001fed99 = t994;
    *(uint64_t*)0x7fff001fed98 = v10018;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe9;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x63;
    *(uint8_t*)0x7fff001fede3 = 0xdb;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v10031;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x86;
    *(uint64_t*)0x7fff001ff008 = v10046;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = t995;

    // 0x14221a0b6: adc eax, 0x39abaf
    *(bytes<0>*)<sym> = t996;

    // 0x14221a0bd: sub esi, edi
    *(bytes<0>*)<sym> = t997;

    // 0x14221a0bf: sub esi, r11d
    *(bytes<0>*)<sym> = t998;

    // 0x14221a0cc: and r12d, edx
    *(bytes<0>*)<sym> = t999;

    // 0x14221a0cf: and eax, edx
    *(bytes<0>*)<sym> = t1000;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t1001;
    *(uint8_t*)0x7fff001fedb6 = t1002;
    *(uint8_t*)0x7fff001fedb5 = t1003;
    *(uint8_t*)0x7fff001fedb4 = t1004;
    *(uint8_t*)0x7fff001fedb3 = t1005;
    *(uint8_t*)0x7fff001fedb2 = t1006;
    *(uint8_t*)0x7fff001fedb1 = t1007;
    *(uint64_t*)0x7fff001fedb0 = v9930;

    // 0x14221a0e3: and r8d, 0x449c3
    *(bytes<0>*)<sym> = t1008;

    // 0x14221a0ea: add edi, r11d
    *(bytes<0>*)<sym> = t1009;

    // 0x14221a0ed: neg edi
    *(bytes<0>*)<sym> = t1010;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t1011;

    // 0x14221a0fc: and r9d, r11d
    *(bytes<0>*)<sym> = t1012;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = t1013;

    // 0x14221a108: or edi, r9d
    *(bytes<0>*)<sym> = t1014;

    // 0x14221a10b: add edi, r8d
    *(bytes<0>*)<sym> = t1015;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = t1016;

    // 0x14221a110: adc edx, 0
    *(bytes<0>*)<sym> = t1017;

    // 0x14221a113: sub edx, edi
    *(bytes<0>*)<sym> = t1018;

    // 0x14221a122: add edx, 0x224e1
    *(bytes<0>*)<sym> = t1019;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1020;
    *(uint8_t*)0x7fff001fee16 = t1021;
    *(uint8_t*)0x7fff001fee15 = t1022;
    *(uint8_t*)0x7fff001fee14 = t1023;
    *(uint8_t*)0x7fff001fee13 = t894;
    *(uint8_t*)0x7fff001fee12 = t895;
    *(uint8_t*)0x7fff001fee11 = t896;
    *(uint64_t*)0x7fff001fee10 = v10321;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10359;

    // 0x14221a1f9: movzx edx, dl
    *(bytes<0>*)<sym> = t1024;
    *(bytes<0>*)<sym> = t1025;

    // 0x14221a223: movzx ecx, dil
    *(bytes<0>*)<sym> = t1026;
    *(bytes<0>*)<sym> = t1027;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1028;
    *(uint8_t*)0x7fff001fee26 = t1029;
    *(uint8_t*)0x7fff001fee25 = t1030;
    *(uint8_t*)0x7fff001fee24 = t1031;
    *(uint8_t*)0x7fff001fee23 = t1032;
    *(uint8_t*)0x7fff001fee22 = t1033;
    *(uint8_t*)0x7fff001fee21 = t1034;
    *(uint64_t*)0x7fff001fee20 = v10667;

    // 0x14221a2bc: and eax, 0x2a2d9a
    *(bytes<0>*)<sym> = t1035;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1036;

    // 0x14221a2cc: or eax, r12d
    *(bytes<0>*)<sym> = t1037;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = t1038;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t1039;
    *(uint8_t*)0x7fff001fee46 = t1040;
    *(uint8_t*)0x7fff001fee45 = t1041;
    *(uint8_t*)0x7fff001fee44 = t1042;
    *(uint8_t*)0x7fff001fee43 = t1043;
    *(uint8_t*)0x7fff001fee42 = t1044;
    *(uint8_t*)0x7fff001fee41 = t1045;
    *(uint64_t*)0x7fff001fee40 = v10859;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t1046;
    *(uint8_t*)0x7fff001fee4e = t1047;
    *(uint8_t*)0x7fff001fee4d = t1048;
    *(uint8_t*)0x7fff001fee4c = t1049;
    *(uint8_t*)0x7fff001fee4b = t1050;
    *(uint8_t*)0x7fff001fee4a = t1051;
    *(uint8_t*)0x7fff001fee49 = t1052;
    *(uint64_t*)0x7fff001fee48 = v10492;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1053;
    *(uint8_t*)0x7fff001fee76 = t1054;
    *(uint8_t*)0x7fff001fee75 = t1055;
    *(uint8_t*)0x7fff001fee74 = t1056;
    *(uint8_t*)0x7fff001fee73 = t1057;
    *(uint8_t*)0x7fff001fee72 = t1058;
    *(uint8_t*)0x7fff001fee71 = t1059;
    *(uint64_t*)0x7fff001fee70 = v10583;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t1060;
    *(uint8_t*)0x7fff001fee8e = t1061;
    *(uint8_t*)0x7fff001fee8d = t1062;
    *(uint8_t*)0x7fff001fee8c = t1063;
    *(uint8_t*)0x7fff001fee8b = t1064;
    *(uint8_t*)0x7fff001fee8a = t1065;
    *(uint8_t*)0x7fff001fee89 = t1066;
    *(uint64_t*)0x7fff001fee88 = v10788;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1067;
    *(uint8_t*)0x7fff001fef2e = t1068;
    *(uint8_t*)0x7fff001fef2d = t1069;
    *(uint8_t*)0x7fff001fef2c = t1070;
    *(uint8_t*)0x7fff001fef2b = t1071;
    *(uint8_t*)0x7fff001fef2a = t1072;
    *(uint8_t*)0x7fff001fef29 = t1073;
    *(uint64_t*)0x7fff001fef28 = v10905;

    // 0x14221a301: adc r15d, 0
    *(bytes<0>*)<sym> = t1074;

    // 0x14221a305: sub r15d, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x14221a308: add r15d, 0x1516cd
    *(bytes<0>*)<sym> = t1076;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t1077;
    *(uint8_t*)0x7fff001fef46 = t1078;
    *(uint8_t*)0x7fff001fef45 = t1079;
    *(uint8_t*)0x7fff001fef44 = t1080;
    *(uint8_t*)0x7fff001fef43 = t1081;
    *(uint8_t*)0x7fff001fef42 = t1082;
    *(uint8_t*)0x7fff001fef41 = t1083;
    *(uint64_t*)0x7fff001fef40 = v11015;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1084;
    *(uint8_t*)0x7fff001fefb6 = t1085;
    *(uint8_t*)0x7fff001fefb5 = t1086;
    *(uint8_t*)0x7fff001fefb4 = t1087;
    *(uint8_t*)0x7fff001fefb3 = t1088;
    *(uint8_t*)0x7fff001fefb2 = t1089;
    *(uint8_t*)0x7fff001fefb1 = t1090;
    *(uint64_t*)0x7fff001fefb0 = v11154;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1091;
    *(uint8_t*)0x7fff001fefde = t1092;
    *(uint8_t*)0x7fff001fefdd = t1093;
    *(uint8_t*)0x7fff001fefdc = t1094;
    *(uint8_t*)0x7fff001fefdb = t1095;
    *(uint8_t*)0x7fff001fefda = t1096;
    *(uint8_t*)0x7fff001fefd9 = t1097;
    *(uint64_t*)0x7fff001fefd8 = v11261;

    // 0x140456612: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140456617;

    // 0x14045661f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x140456623;

    // 0x1400f866b: push r14
    *(uint8_t*)0x7fff001feff7 = t1098;
    *(uint8_t*)0x7fff001feff6 = t1099;
    *(uint8_t*)0x7fff001feff5 = t1100;
    *(uint8_t*)0x7fff001feff4 = t1101;
    *(uint8_t*)0x7fff001feff3 = t1102;
    *(uint8_t*)0x7fff001feff2 = t1103;
    *(uint8_t*)0x7fff001feff1 = t1104;
    *(uint64_t*)0x7fff001feff0 = v11504;

    // 0x1400f866d: push rsi
    *(uint8_t*)0x7fff001fefef = t1105;
    *(uint8_t*)0x7fff001fefee = t1106;
    *(uint8_t*)0x7fff001fefed = t1107;
    *(uint8_t*)0x7fff001fefec = t1108;
    *(uint8_t*)0x7fff001fefeb = t1109;
    *(uint8_t*)0x7fff001fefea = t1110;
    *(uint8_t*)0x7fff001fefe9 = t1111;
    *(uint64_t*)0x7fff001fefe8 = v11512;

    // 0x1400f866e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1112;
    *(uint8_t*)0x7fff001fefe6 = t1113;
    *(uint8_t*)0x7fff001fefe5 = t1114;
    *(uint8_t*)0x7fff001fefe4 = t1115;
    *(uint8_t*)0x7fff001fefe3 = t1116;
    *(uint8_t*)0x7fff001fefe2 = t1117;
    *(uint8_t*)0x7fff001fefe1 = t1118;
    *(uint64_t*)0x7fff001fefe0 = v11544;

    // 0x1400f866f: push rbx
    *(uint8_t*)0x7fff001fefdf = t1119;
    *(uint8_t*)0x7fff001fefde = t1120;
    *(uint8_t*)0x7fff001fefdd = t1121;
    *(uint8_t*)0x7fff001fefdc = t1122;
    *(uint8_t*)0x7fff001fefdb = t1123;
    *(uint8_t*)0x7fff001fefda = t1124;
    *(uint8_t*)0x7fff001fefd9 = t1125;
    *(uint64_t*)0x7fff001fefd8 = v11542;

    // 0x1400f86a4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1126;

    // 0x1400f86e9: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = t1126;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    *(bytes<0>*)<sym> = t1127;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    *(bytes<0>*)<sym> = t1128;
```
