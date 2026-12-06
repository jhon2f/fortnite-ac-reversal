# Devirtualized pseudocode — chain bdll_18040b2a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040b2a8` |
| seed | `0xa906d552f75c497a` |
| insns_emulated | `4000` |
| expected_insns | `1632` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfebfde31737ec06c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2684 |
| raw mem_writes | 4900 |
| stmts after lifting | 7584 |
| constant-only writes before fold | 5217 |
| constant-only writes after fold  | 5217 |
| byte-stores coalesced | 283 |
| stmts killed by DCE | 4518 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xc95caafe40ff0a90
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xfebfde31737ec06e
```

## CSE common sub-expressions

```
    t1 = (v3813 ^ v3811)
    t2 = (v3817 * v3811)
    t3 = (v3828 >> 0x3c)
    t4 = (v3854 >> 0x20)
    t5 = zext<?>(v3865)
    t6 = (v3858 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
    t7 = (v3868 ^ v3824)
    t8 = (v3883 * v3811)
    t9 = (v3896 ^ v3894)
   t10 = (v3898 * v3894)
   t11 = (v3909 >> 0x3c)
   t12 = (v3918 >> 0x20)
   t13 = zext<?>(v3929)
   t14 = (v3922 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t15 = (v3932 ^ v3905)
   t16 = (v3939 * v3894)
   t17 = (v3946 ^ v3890)
   t18 = (v3957 ^ v3950)
   t19 = (v3968 ^ v3966)
   t20 = (v3970 * v3966)
   t21 = (v3981 >> 0x3c)
   t22 = (v3990 >> 0x20)
   t23 = zext<?>(v4001)
   t24 = (v3994 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t25 = (v4004 ^ v3977)
   t26 = (v4011 * v3966)
   t27 = (v4018 ^ v3890)
   t28 = (v4029 ^ v4022)
   t29 = (v4031 | v3959)
   t30 = concat(extract<63:8>(v4022), ((v4103 == 1) ? 0x1 : 0x0))
   t31 = (v4109 ^ v4107)
   t32 = (v4124 * v4107)
   t33 = (v4135 >> 0x3c)
   t34 = (v4144 >> 0x20)
   t35 = zext<?>(v4155)
   t36 = (v4148 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t37 = (v4158 ^ v4131)
   t38 = (v4165 * v4107)
   t39 = concat(0x0, (0x1 & ((v4103 == 1) ? 0x1 : 0x0)))
   t40 = (v4172 ^ v3890)
   t41 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4205)
   t43 = zext<?>(v4208)
   t44 = (v4231 ^ v4229)
   t45 = (v4233 * v4229)
   t46 = (v4244 >> 0x3c)
   t47 = (v4253 >> 0x20)
   t48 = zext<?>(v4264)
   t49 = (v4257 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t50 = (v4267 ^ v4240)
   t51 = (v4274 * v4229)
   t52 = (v4281 ^ v3890)
   t53 = (v4285 - v3875)
   t54 = (v4292 - v4085)
   t55 = (v4308 + v4300)
   t56 = (v4310 * v4216)
   t57 = (v4353 ^ v4351)
   t58 = (v4355 * v4351)
   t59 = (v4366 >> 0x3c)
   t60 = (v4403 >> 0x36)
   t61 = zext<?>(v4414)
   t62 = (v4407 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t63 = (v4426 ^ v4424)
   t64 = (v4428 * v4424)
   t65 = (v4439 >> 0x3c)
   t66 = (v4448 >> 0x36)
   t67 = zext<?>(v4459)
   t68 = (v4452 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
   t69 = (v4417 ^ v4362)
   t70 = (v4469 * v4351)
   t71 = (v4462 ^ v4435)
   t72 = (v4480 * v4424)
   t73 = (v4476 ^ v4487)
   t74 = (v4500 ^ v4498)
   t75 = (v4513 * v4498)
   t76 = (v4524 >> 0x3c)
   t77 = (v4533 >> 0x36)
   t78 = zext<?>(v4548)
   t79 = (v4541 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t80 = (v4558 ^ v4491)
   t81 = (v4551 ^ v4520)
   t82 = (v4567 * v4498)
   t83 = (v4574 ^ v4487)
   t84 = (v4585 ^ v4578)
   t85 = (v4605 + v4318)
   t86 = (v4607 + v3875)
   t87 = (v4617 - v4609)
   t88 = (v4587 | v4560)
   t89 = concat(extract<63:8>(v4578), ((v4649 == 1) ? 0x1 : 0x0))
   t90 = (v4349 ^ v4653)
   t91 = (v4655 * v4653)
   t92 = (v4666 >> 0x3c)
   t93 = (v4675 >> 0x36)
   t94 = zext<?>(v4686)
   t95 = (v4679 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t96 = (v4689 ^ v4662)
   t97 = (v4696 * v4653)
   t98 = concat(extract<63:8>(v4578), 0x0)
   t99 = (v4703 ^ v4487)
  t100 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
  t101 = (v4849 ^ v4847)
  t102 = (v4851 * v4847)
  t103 = (v4862 >> 0x3c)
  t104 = (v4871 >> 0x36)
  t105 = zext<?>(v4882)
  t106 = (v4875 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
  t107 = (v4885 ^ v4858)
  t108 = (v4892 * v4847)
  t109 = (v4899 ^ v4487)
  t110 = (v4903 - v3875)
  t111 = (v4910 - v4081)
  t112 = (v4918 - v4318)
  t113 = (v4942 + v4934)
  t114 = (v4609 + v4733)
  t115 = (v4968 + v4960)
  t116 = (v4804 + v4982)
  t117 = zext<?>(v5051)
  t118 = zext<?>(v5054)
  t119 = (v5062 >> 0x19)
  t120 = concat(0x0, ((v5083 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5087)
  t122 = (v5096 << 0x19)
  t123 = (v5055 | v5098)
  t124 = (v5049 >> 0x32)
  t125 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5135)
  t127 = zext<?>(v5143)
  t128 = (v5152 & v5105)
  t129 = (v5144 << 0x32)
  t130 = (v5154 | v5161)
  t131 = (v4746 - v5168)
  t132 = (v4763 - v5191)
  t133 = (v5175 - v5213)
  t134 = -(v5191)
  t135 = (v5233 - v5209)
  t136 = (v5209 + v5191)
  t137 = (v5259 | v4209)
  t138 = (v5273 * v5266)
  t139 = (v5241 - v5275)
  t140 = (v5221 - v5275)
  t141 = (v5249 + v5275)
  t142 = (v5352 - v5399)
  t143 = (v5426 ^ v5434)
  t144 = (v5443 - v5395)
  t145 = (v5467 * v5266)
  t146 = (v5451 - v5469)
  t147 = (v5407 - v5469)
  t148 = (v5459 + v5469)
  t149 = (v5603 - v5434)
  t150 = -(v5663)
  t151 = (v5605 - v5687)
  t152 = (v5703 - v5663)
  t153 = (v5663 + v5683)
  t154 = (v5705 - v5683)
  t155 = (v5266 * v5695)
  t156 = (v5713 + v5729)
  t157 = (v5721 - v5729)
  t158 = (v5695 - v5729)
  t159 = (v5914 * v5922)
  t160 = (v5906 - v5924)
  t161 = (v5936 + v5928)
  t162 = (v5991 | v5984)
  t163 = (v5813 ^ v6005)
  t164 = (v6014 - v6007)
  t165 = (v5998 * v6016)
  t166 = (v6024 + v6007)
  t167 = (v6079 * v6072)
  t168 = (v6085 + v6081)
  t169 = (v6087 * v6005)
  t170 = (v6175 + v6167)
  t171 = (v6205 + v5924)
  t172 = (v6237 + v6229)
  t173 = (v6239 + v4990)
  t174 = (v6716 + v6484)
  t175 = (v6771 * v6758)
  t176 = (v7948 ^ v7946)
  t177 = (v7950 * v7946)
  t178 = (v7961 >> 0x3c)
  t179 = (v7987 >> 0x2e)
  t180 = zext<?>(v7998)
  t181 = (v7991 >> (zext<64>(extract<7:0>(v7963)) & 0x3f))
  t182 = (v8001 ^ v7957)
  t183 = (v8028 * v7946)
  t184 = (v8041 ^ v8039)
  t185 = (v8043 * v8039)
  t186 = (v8054 >> 0x3c)
  t187 = (v8063 >> 0x2e)
  t188 = zext<?>(v8074)
  t189 = (v8067 >> (zext<64>(extract<7:0>(v8056)) & 0x3f))
  t190 = (v8077 ^ v8050)
  t191 = (v8084 * v8039)
  t192 = (v8091 ^ v8035)
  t193 = (v8102 ^ v8095)
  t194 = (v8113 ^ v8111)
  t195 = (v8115 * v8111)
  t196 = (v8126 >> 0x3c)
  t197 = (v8135 >> 0x2e)
  t198 = zext<?>(v8146)
  t199 = (v8139 >> (zext<64>(extract<7:0>(v8128)) & 0x3f))
  t200 = (v8149 ^ v8122)
  t201 = (v8156 * v8111)
  t202 = (v8163 ^ v8035)
  t203 = (v8174 ^ v8167)
  t204 = (v8176 | v8104)
  t205 = concat(extract<63:8>(v8104), ((v8237 == 1) ? 0x1 : 0x0))
  t206 = (v8243 ^ v8241)
  t207 = (v8256 * v8241)
  t208 = (v8267 >> 0x3c)
  t209 = (v8276 >> 0x2e)
  t210 = zext<?>(v8287)
  t211 = (v8280 >> (zext<64>(extract<7:0>(v8269)) & 0x3f))
  t212 = (v8290 ^ v8263)
  t213 = (v8314 * v8241)
  t214 = concat(extract<63:8>(v8104), 0x0)
  t215 = (v8321 ^ v8035)
  t216 = concat(0x0, ((v8354 == 1) ? 0x1 : 0x0))
  t217 = (v7634 ^ v8358)
  t218 = (v8360 * v8358)
  t219 = (v8371 >> 0x3c)
  t220 = (v8380 >> 0x2e)
  t221 = zext<?>(v8391)
  t222 = (v8384 >> (zext<64>(extract<7:0>(v8373)) & 0x3f))
  t223 = (v8394 ^ v8367)
  t224 = (v8421 * v8358)
  t225 = (v8428 ^ v8035)
  t226 = (v8455 + v8447)
  t227 = (v8469 ^ v8465)
  t228 = (v8471 * v8465)
  t229 = (v8482 >> 0x3c)
  t230 = (v8510 >> 0x3a)
  t231 = zext<?>(v8521)
  t232 = (v8514 >> (zext<64>(extract<7:0>(v8484)) & 0x3f))
  t233 = (v8524 ^ v8478)
  t234 = (v8531 * v8465)
  t235 = (v8544 ^ v8542)
  t236 = (v8548 * v8542)
  t237 = (v8559 >> 0x3c)
  t238 = (v8568 >> 0x3a)
  t239 = zext<?>(v8579)
  t240 = (v8572 >> (zext<64>(extract<7:0>(v8561)) & 0x3f))
  t241 = (v8582 ^ v8555)
  t242 = (v8589 * v8542)
  t243 = (v8596 ^ v8538)
  t244 = (v8607 ^ v8600)
  t245 = (v8618 ^ v8616)
  t246 = (v8622 * v8616)
  t247 = (v8633 >> 0x3c)
  t248 = (v8642 >> 0x3a)
  t249 = zext<?>(v8653)
  t250 = (v8646 >> (zext<64>(extract<7:0>(v8635)) & 0x3f))
  t251 = (v8656 ^ v8629)
  t252 = (v8663 * v8616)
  t253 = (v8670 ^ v8538)
  t254 = (v8681 ^ v8674)
  t255 = (v8683 | v8609)
  t256 = concat(0xcd951db6e4a5ae, ((v8749 == 1) ? 0x1 : 0x0))
  t257 = (v8762 ^ v8760)
  t258 = (v8766 * v8760)
  t259 = (v8777 >> 0x3c)
  t260 = (v8786 >> 0x3a)
  t261 = zext<?>(v8797)
  t262 = (v8790 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t263 = (v8800 ^ v8773)
  t264 = (v8807 * v8760)
  t265 = (v8814 ^ v8538)
  t266 = concat(0x0, ((v8833 == 1) ? 0x1 : 0x0))
  t267 = (v8852 ^ v8850)
  t268 = (v8854 * v8850)
  t269 = (v8865 >> 0x3c)
  t270 = (v8874 >> 0x3a)
  t271 = zext<?>(v8885)
  t272 = (v8878 >> (zext<64>(extract<7:0>(v8867)) & 0x3f))
  t273 = (v8888 ^ v8861)
  t274 = (v8895 * v8850)
  t275 = (v8902 ^ v8538)
  t276 = (v8945 + v8937)
  t277 = (v8971 + v8963)
  t278 = (v9025 & v9027)
  t279 = zext<?>(v9036)
  t280 = (v9049 - v9037)
  t281 = (v9072 + v9064)
  t282 = zext<?>(v9201)
  t283 = zext<?>(v9204)
  t284 = zext<?>(v9221)
  t285 = zext<?>(v9243)
  t286 = zext<?>(v9248)
  t287 = zext<?>(v9256)
  t288 = zext<?>(v9265)
  t289 = zext<?>(v9274)
  t290 = zext<?>(v9283)
  t291 = (v9291 >> 0x18)
  t292 = (v9300 >> 0x17)
  t293 = zext<?>(v9311)
  t294 = concat(0x0, ((v9328 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((~(v9345) & ~(v9349)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v9353)
  t297 = zext<?>(v9356)
  t298 = zext<?>(v9367)
  t299 = zext<?>(v9375)
  t300 = zext<?>(v9384)
  t301 = zext<?>(v9393)
  t302 = (v9385 << 0x18)
  t303 = (v9284 | v9401)
  t304 = zext<?>(v9415)
  t305 = (v9420 >> 0x30)
  t306 = (v9418 >> 0x2f)
  t307 = zext<?>(v9436)
  t308 = concat(0x0, ((v9456 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v9460)
  t310 = concat(0x0, ((v9477 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v9485)
  t312 = concat(0x0, (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v9534)
  t314 = zext<?>(v9543)
  t315 = concat(0x0, ((v9564 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v9568)
  t317 = zext<?>(v9576)
  t318 = zext<?>(v9584)
  t319 = zext<?>(v9593)
  t320 = zext<?>(v9602)
  t321 = (v9611 & v9408)
  t322 = zext<?>(v9620)
  t323 = (v9621 << 0x30)
  t324 = (v9613 | v9629)
  t325 = (v9713 * v9715)
  t326 = (v9686 + v9715)
  t327 = (v9717 + v9686)
  t328 = (v9705 ^ v9742)
  t329 = (v9744 + v9686)
  t330 = (v9759 * v9761)
  t331 = (v9761 - v9037)
  t332 = (v9828 - v9805)
  t333 = (v9849 + v9815)
  t334 = (v9865 - v9805)
  t335 = (v9900 + v9892)
  t336 = (v10143 * v9742)
  t337 = (v10145 + v10149)
  t338 = (v10157 + v10172)
  t339 = (v10172 + v9742)
  t340 = (v10224 - v10226)
  t341 = (v10431 - v10226)
  t342 = (v10482 * v7701)
  t343 = (v10484 + v10145)
  t344 = (v10688 - v10695)
  t345 = (v10705 + v10697)
  t346 = (v10740 + v10738)
  t347 = (v10744 - v10742)
  t348 = (v10790 + v10782)
  t349 = (v10846 + v10740)
  t350 = (v10917 + v8998)
  t351 = (v11125 * v11123)
  t352 = (v11131 >> 0x20)
  t353 = (v11140 >> 0x3c)
  t354 = (v11133 >> (zext<64>(extract<7:0>(v11142)) & 0x3f))
  t355 = (v11149 ^ v11127)
  t356 = (v11158 * v11123)
  t357 = (v11165 ^ v11119)
  t358 = zext<?>(v11183)
  t359 = concat(extract<63:8>(v11184), (extract<7:0>(v11183) ^ 0x42))
  t360 = (v12139 ^ v12137)
  t361 = (v12141 * v12137)
  t362 = (v12152 >> 0x3c)
  t363 = (v12161 >> 0x20)
  t364 = zext<?>(v12172)
  t365 = (v12165 >> (zext<64>(extract<7:0>(v12154)) & 0x3f))
  t366 = (v12175 ^ v12148)
  t367 = (v12182 * v12137)
  t368 = (v12197 ^ v12195)
  t369 = (v12201 * v12195)
  t370 = (v12212 >> 0x3c)
  t371 = (v12221 >> 0x20)
  t372 = zext<?>(v12232)
  t373 = (v12225 >> (zext<64>(extract<7:0>(v12214)) & 0x3f))
  t374 = (v12235 ^ v12208)
  t375 = (v12242 * v12195)
  t376 = (v12249 ^ v12193)
  t377 = (v12260 ^ v12253)
  t378 = (v12284 ^ v12282)
  t379 = (v12297 * v12282)
  t380 = (v12308 >> 0x3c)
  t381 = (v12317 >> 0x20)
  t382 = zext<?>(v12328)
  t383 = (v12321 >> (zext<64>(extract<7:0>(v12310)) & 0x3f))
  t384 = (v12331 ^ v12304)
  t385 = (v12338 * v12282)
  t386 = (v12345 ^ v12193)
  t387 = (v12367 ^ v12349)
  t388 = (v12369 | v12269)
  t389 = concat(0x0, ((v12399 == 1) ? 0x1 : 0x0))
  t390 = (v12405 ^ v12403)
  t391 = (v12407 * v12403)
  t392 = (v12418 >> 0x3c)
  t393 = (v12427 >> 0x20)
  t394 = zext<?>(v12438)
  t395 = (v12431 >> (zext<64>(extract<7:0>(v12420)) & 0x3f))
  t396 = (v12441 ^ v12414)
  t397 = (v12448 * v12403)
  t398 = (v12455 ^ v12193)
  t399 = (v12466 ^ v12459)
  t400 = concat(0x0, ((v12473 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v12490)
  t402 = (v12509 * v12491)
  t403 = (v12511 + v11448)
  t404 = (v13213 * v12599)
  t405 = (v13220 - v12636)
  t406 = (v13631 ^ v13629)
  t407 = (v13633 * v13629)
  t408 = (v13644 >> 0x3c)
  t409 = (v13653 >> 0x20)
  t410 = zext<?>(v13664)
  t411 = (v13657 >> (zext<64>(extract<7:0>(v13646)) & 0x3f))
  t412 = (v13667 ^ v13640)
  t413 = (v13697 * v13629)
  t414 = (v13704 ^ v12193)
  t415 = (v13757 + v13708)
  t416 = (v13759 * v12491)
  t417 = (v13778 - v13785)
  t418 = (v13797 + v13789)
  t419 = (v13807 + v13785)
  t420 = (v14048 - v13859)
  t421 = (v14268 - v13859)
  t422 = (v14299 + v14278)
  t423 = (v14721 - v13859)
  t424 = (v14747 + v14739)
  t425 = (v15181 - v13859)
  t426 = (v15219 + v15211)
  t427 = (v15293 - v13859)
  t428 = (v15344 + v15336)
  t429 = (v13859 + v12534)
  t430 = -(v15772)
  t431 = (v16004 | v12262)
  t432 = (v16006 | v12369)
  t433 = (0x207d2 + (v16020 + v15411))
  t434 = concat(0x0, ((v16018 == 0) ? 0x1 : 0x0))
  t435 = (v16094 >> 0x25)
  t436 = (0x2 + v16092)
  t437 = (v16103 & v15867)
  t438 = zext<?>(v16120)
  t439 = zext<?>(v16123)
  t440 = (v16124 << 0x25)
  t441 = (v16132 | v16105)
  t442 = (v16092 + v16274)
  t443 = (v16293 & v16284)
  t444 = (v16310 * v16308)
  t445 = (v16312 - v16316)
  t446 = zext<?>(v16355)
  t447 = (v16356 << 0x25)
  t448 = (v16364 | v16301)
  t449 = (v16308 * v16371)
  t450 = (v16390 - v15962)
  t451 = (v16530 * v16532)
  t452 = (v16532 | v13072)
  t453 = (v16538 * v16522)
  t454 = (v16185 * v16557)
  t455 = (v16371 * v16557)
  t456 = (v16559 - v16606)
  t457 = (v16606 * v16622)
  t458 = (v16563 - v16620)
  t459 = -(v16549)
  t460 = -(v16725)
  t461 = (v16821 - v16823)
  t462 = (v16825 - v16814)
  t463 = (v16843 + v16841)
  t464 = (v17134 + v16534)
  t465 = (v16534 - v17144)
  t466 = (v17156 + v17148)
  t467 = (v17180 + v17170)
  t468 = (v17202 + v17194)
  t469 = (v17144 + v12515)
  t470 = (v17248 + v17240)
  t471 = (v17250 + v16022)
  t472 = extract<63:56>(v2059)
  t473 = extract<55:48>(v2059)
  t474 = extract<47:40>(v2059)
  t475 = extract<39:32>(v2059)
  t476 = extract<31:24>(v2059)
  t477 = extract<23:16>(v2059)
  t478 = extract<15:8>(v2059)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2048)
  t494 = extract<55:48>(v2048)
  t495 = extract<47:40>(v2048)
  t496 = extract<39:32>(v2048)
  t497 = extract<31:24>(v2048)
  t498 = extract<23:16>(v2048)
  t499 = extract<15:8>(v2048)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2054)
  t515 = extract<55:48>(v2054)
  t516 = extract<47:40>(v2054)
  t517 = extract<39:32>(v2054)
  t518 = extract<31:24>(v2054)
  t519 = extract<23:16>(v2054)
  t520 = extract<15:8>(v2054)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2247)
  t529 = extract<55:48>(v2247)
  t530 = extract<47:40>(v2247)
  t531 = extract<39:32>(v2247)
  t532 = extract<31:24>(v2247)
  t533 = extract<23:16>(v2247)
  t534 = extract<15:8>(v2247)
  t535 = extract<63:56>(v2058)
  t536 = extract<55:48>(v2058)
  t537 = extract<47:40>(v2058)
  t538 = extract<39:32>(v2058)
  t539 = extract<31:24>(v2058)
  t540 = extract<23:16>(v2058)
  t541 = extract<15:8>(v2058)
  t542 = extract<63:56>(v2053)
  t543 = extract<55:48>(v2053)
  t544 = extract<47:40>(v2053)
  t545 = extract<39:32>(v2053)
  t546 = extract<31:24>(v2053)
  t547 = extract<23:16>(v2053)
  t548 = extract<15:8>(v2053)
  t549 = extract<63:56>(v2057)
  t550 = extract<55:48>(v2057)
  t551 = extract<47:40>(v2057)
  t552 = extract<39:32>(v2057)
  t553 = extract<31:24>(v2057)
  t554 = extract<23:16>(v2057)
  t555 = extract<15:8>(v2057)
  t556 = extract<31:0>(v3830)
  t557 = extract<31:0>(v3911)
  t558 = extract<31:0>(v3983)
  t559 = extract<63:56>(v3815)
  t560 = extract<55:48>(v3815)
  t561 = extract<47:40>(v3815)
  t562 = extract<39:32>(v3815)
  t563 = extract<31:24>(v3815)
  t564 = extract<23:16>(v3815)
  t565 = extract<15:8>(v3815)
  t566 = extract<31:0>(v4137)
  t567 = (v4183 - v4190)
  t568 = (0x1 & ((v4103 == 1) ? 0x1 : 0x0))
  t569 = zext<?>(v4204)
  t570 = (extract<31:0>(v4202) & v4205)
  t571 = extract<63:56>(v4209)
  t572 = extract<55:48>(v4209)
  t573 = extract<47:40>(v4209)
  t574 = extract<39:32>(v4209)
  t575 = extract<31:24>(v4208)
  t576 = extract<23:16>(v4208)
  t577 = extract<15:8>(v4208)
  t578 = extract<31:0>(v4246)
  t579 = extract<63:56>(v4318)
  t580 = extract<55:48>(v4318)
  t581 = extract<47:40>(v4318)
  t582 = extract<39:32>(v4318)
  t583 = extract<31:24>(v4318)
  t584 = extract<23:16>(v4318)
  t585 = extract<15:8>(v4318)
  t586 = extract<31:0>(v4368)
  t587 = extract<31:0>(v4441)
  t588 = extract<63:56>(v4349)
  t589 = extract<55:48>(v4349)
  t590 = extract<47:40>(v4349)
  t591 = extract<39:32>(v4349)
  t592 = extract<31:24>(v4349)
  t593 = extract<23:16>(v4349)
  t594 = extract<15:8>(v4349)
  t595 = extract<31:0>(v4526)
  t596 = extract<31:0>(v4668)
  t597 = (v4714 - v4721)
  t598 = extract<63:56>(v4750)
  t599 = extract<55:48>(v4750)
  t600 = extract<47:40>(v4750)
  t601 = extract<39:32>(v4750)
  t602 = extract<31:24>(v4750)
  t603 = extract<23:16>(v4750)
  t604 = extract<15:8>(v4750)
  t605 = extract<63:56>(v4765)
  t606 = extract<55:48>(v4765)
  t607 = extract<47:40>(v4765)
  t608 = extract<39:32>(v4765)
  t609 = extract<31:24>(v4765)
  t610 = extract<23:16>(v4765)
  t611 = extract<15:8>(v4765)
  t612 = extract<63:56>(v4778)
  t613 = extract<55:48>(v4778)
  t614 = extract<47:40>(v4778)
  t615 = extract<39:32>(v4778)
  t616 = extract<31:24>(v4778)
  t617 = extract<23:16>(v4778)
  t618 = extract<15:8>(v4778)
  t619 = extract<63:56>(v4791)
  t620 = extract<55:48>(v4791)
  t621 = extract<47:40>(v4791)
  t622 = extract<39:32>(v4791)
  t623 = extract<31:24>(v4791)
  t624 = extract<23:16>(v4791)
  t625 = extract<15:8>(v4791)
  t626 = extract<31:0>(v4864)
  t627 = extract<63:56>(v4990)
  t628 = extract<55:48>(v4990)
  t629 = extract<47:40>(v4990)
  t630 = extract<39:32>(v4990)
  t631 = extract<31:24>(v4990)
  t632 = extract<23:16>(v4990)
  t633 = extract<15:8>(v4990)
  t634 = extract<63:56>(v4982)
  t635 = extract<55:48>(v4982)
  t636 = extract<47:40>(v4982)
  t637 = extract<39:32>(v4982)
  t638 = extract<31:24>(v4982)
  t639 = extract<23:16>(v4982)
  t640 = extract<15:8>(v4982)
  t641 = extract<31:0>((0x1 + v5049))
  t642 = (v5051 & 0x1ffffff)
  t643 = (extract<31:0>(v5064) + extract<31:0>(v5085))
  t644 = (v5087 & 0x1ffffff)
  t645 = (extract<31:0>(v5133) & extract<31:0>(v5085))
  t646 = (v5135 + extract<31:0>(v5112))
  t647 = extract<63:56>(v5331)
  t648 = extract<55:48>(v5331)
  t649 = extract<47:40>(v5331)
  t650 = extract<39:32>(v5331)
  t651 = extract<31:24>(v5331)
  t652 = extract<23:16>(v5331)
  t653 = extract<15:8>(v5331)
  t654 = extract<63:56>(v5521)
  t655 = extract<55:48>(v5521)
  t656 = extract<47:40>(v5521)
  t657 = extract<39:32>(v5521)
  t658 = extract<31:24>(v5521)
  t659 = extract<23:16>(v5521)
  t660 = extract<15:8>(v5521)
  t661 = extract<63:56>(v5783)
  t662 = extract<55:48>(v5783)
  t663 = extract<47:40>(v5783)
  t664 = extract<39:32>(v5783)
  t665 = extract<31:24>(v5783)
  t666 = extract<23:16>(v5783)
  t667 = extract<15:8>(v5783)
  t668 = extract<63:56>(v6028)
  t669 = extract<55:48>(v6028)
  t670 = extract<47:40>(v6028)
  t671 = extract<39:32>(v6028)
  t672 = extract<31:24>(v6028)
  t673 = extract<23:16>(v6028)
  t674 = extract<15:8>(v6028)
  t675 = extract<63:56>(v6095)
  t676 = extract<55:48>(v6095)
  t677 = extract<47:40>(v6095)
  t678 = extract<39:32>(v6095)
  t679 = extract<31:24>(v6095)
  t680 = extract<23:16>(v6095)
  t681 = extract<15:8>(v6095)
  t682 = extract<63:56>(v6265)
  t683 = extract<55:48>(v6265)
  t684 = extract<47:40>(v6265)
  t685 = extract<39:32>(v6265)
  t686 = extract<31:24>(v6265)
  t687 = extract<23:16>(v6265)
  t688 = extract<15:8>(v6265)
  t689 = extract<63:56>(v6718)
  t690 = extract<55:48>(v6718)
  t691 = extract<47:40>(v6718)
  t692 = extract<39:32>(v6718)
  t693 = extract<31:24>(v6718)
  t694 = extract<23:16>(v6718)
  t695 = extract<15:8>(v6718)
  t696 = extract<63:56>(v6758)
  t697 = extract<55:48>(v6758)
  t698 = extract<47:40>(v6758)
  t699 = extract<39:32>(v6758)
  t700 = extract<31:24>(v6758)
  t701 = extract<23:16>(v6758)
  t702 = extract<15:8>(v6758)
  t703 = extract<63:56>(v6773)
  t704 = extract<55:48>(v6773)
  t705 = extract<47:40>(v6773)
  t706 = extract<39:32>(v6773)
  t707 = extract<31:24>(v6773)
  t708 = extract<23:16>(v6773)
  t709 = extract<15:8>(v6773)
  t710 = extract<63:56>(v7621)
  t711 = extract<55:48>(v7621)
  t712 = extract<47:40>(v7621)
  t713 = extract<39:32>(v7621)
  t714 = extract<31:24>(v7621)
  t715 = extract<23:16>(v7621)
  t716 = extract<15:8>(v7621)
  t717 = extract<63:56>(v7636)
  t718 = extract<55:48>(v7636)
  t719 = extract<47:40>(v7636)
  t720 = extract<39:32>(v7636)
  t721 = extract<31:24>(v7636)
  t722 = extract<23:16>(v7636)
  t723 = extract<15:8>(v7636)
  t724 = extract<63:56>(v7662)
  t725 = extract<55:48>(v7662)
  t726 = extract<47:40>(v7662)
  t727 = extract<39:32>(v7662)
  t728 = extract<31:24>(v7662)
  t729 = extract<23:16>(v7662)
  t730 = extract<15:8>(v7662)
  t731 = extract<63:56>(v7675)
  t732 = extract<55:48>(v7675)
  t733 = extract<47:40>(v7675)
  t734 = extract<39:32>(v7675)
  t735 = extract<31:24>(v7675)
  t736 = extract<23:16>(v7675)
  t737 = extract<15:8>(v7675)
  t738 = extract<63:56>(v7688)
  t739 = extract<55:48>(v7688)
  t740 = extract<47:40>(v7688)
  t741 = extract<39:32>(v7688)
  t742 = extract<31:24>(v7688)
  t743 = extract<23:16>(v7688)
  t744 = extract<15:8>(v7688)
  t745 = extract<63:56>(v7701)
  t746 = extract<55:48>(v7701)
  t747 = extract<47:40>(v7701)
  t748 = extract<39:32>(v7701)
  t749 = extract<31:24>(v7701)
  t750 = extract<23:16>(v7701)
  t751 = extract<15:8>(v7701)
  t752 = extract<63:56>(v7714)
  t753 = extract<55:48>(v7714)
  t754 = extract<47:40>(v7714)
  t755 = extract<39:32>(v7714)
  t756 = extract<31:24>(v7714)
  t757 = extract<23:16>(v7714)
  t758 = extract<15:8>(v7714)
  t759 = extract<31:0>(v7963)
  t760 = extract<31:0>(v8056)
  t761 = extract<31:0>(v8128)
  t762 = extract<63:56>(v7634)
  t763 = extract<55:48>(v7634)
  t764 = extract<47:40>(v7634)
  t765 = extract<39:32>(v7634)
  t766 = extract<31:24>(v7634)
  t767 = extract<23:16>(v7634)
  t768 = extract<15:8>(v7634)
  t769 = extract<31:0>(v8269)
  t770 = extract<63:56>(v8299)
  t771 = extract<55:48>(v8299)
  t772 = extract<47:40>(v8299)
  t773 = extract<39:32>(v8299)
  t774 = extract<31:24>(v8299)
  t775 = extract<23:16>(v8299)
  t776 = extract<15:8>(v8299)
  t777 = (v8332 - v8339)
  t778 = extract<31:0>(v8373)
  t779 = extract<31:0>(v8484)
  t780 = extract<31:0>(v8561)
  t781 = extract<31:0>(v8635)
  t782 = extract<31:0>(v8779)
  t783 = (v8818 - v8825)
  t784 = extract<31:0>(v8867)
  t785 = extract<63:56>(v8998)
  t786 = extract<55:48>(v8998)
  t787 = extract<47:40>(v8998)
  t788 = extract<39:32>(v8998)
  t789 = extract<31:24>(v8998)
  t790 = extract<23:16>(v8998)
  t791 = extract<15:8>(v8998)
  t792 = extract<31:0>(v9027)
  t793 = extract<31:0>(v9199)
  t794 = (v9201 & 0x5f4a5e)
  t795 = extract<31:0>((v9205 * 0x2))
  t796 = extract<31:0>((0xffffffffffdf4a5e + v9199))
  t797 = (v9243 & 0xffffff)
  t798 = -(v9221)
  t799 = (v9256 + extract<31:0>(v9199))
  t800 = (v9265 + 0xffdf4a5e)
  t801 = (v9274 & 0xffffff)
  t802 = (extract<31:0>(v9304) & 0xff984f67)
  t803 = (v9248 - 0xdf4a5e)
  t804 = (v9283 - v9248)
  t805 = extract<31:0>((v9334 + v9293))
  t806 = (v9353 + 0xffcc27b3)
  t807 = (v9356 & 0xffffff)
  t808 = (v9356 - v9311)
  t809 = (v9375 - extract<31:0>(v9351))
  t810 = (0xffffff & v9384)
  t811 = (extract<31:0>(v9429) & 0x18c9f)
  t812 = (v9415 & 0xffffff)
  t813 = (extract<31:0>(v9458) & extract<31:0>(v9334))
  t814 = (v9367 - 0xcc27b3)
  t815 = (extract<31:0>(v9483) | v9460)
  t816 = (v9393 - v9367)
  t817 = extract<63:56>(v9006)
  t818 = extract<55:48>(v9006)
  t819 = extract<47:40>(v9006)
  t820 = extract<39:32>(v9006)
  t821 = extract<31:24>(v9006)
  t822 = extract<23:16>(v9006)
  t823 = extract<15:8>(v9006)
  t824 = extract<63:56>(v9187)
  t825 = extract<55:48>(v9187)
  t826 = extract<47:40>(v9187)
  t827 = extract<39:32>(v9187)
  t828 = extract<31:24>(v9027)
  t829 = extract<23:16>(v9027)
  t830 = extract<15:8>(v9027)
  t831 = (v9311 + extract<31:0>(v9351))
  t832 = -(v9534)
  t833 = (v9543 & 0xffffff)
  t834 = (extract<31:0>(v9566) & extract<31:0>(v9351))
  t835 = (v9568 | extract<31:0>(v9532))
  t836 = (v9576 + v9436)
  t837 = (v9485 + extract<31:0>(v9422))
  t838 = (v9593 - v9584)
  t839 = (v9602 + 0xffffc64f)
  t840 = extract<63:56>(v9636)
  t841 = extract<55:48>(v9636)
  t842 = extract<47:40>(v9636)
  t843 = extract<39:32>(v9636)
  t844 = extract<31:24>(v9636)
  t845 = extract<23:16>(v9636)
  t846 = extract<15:8>(v9636)
  t847 = extract<63:56>(v9721)
  t848 = extract<55:48>(v9721)
  t849 = extract<47:40>(v9721)
  t850 = extract<39:32>(v9721)
  t851 = extract<31:24>(v9721)
  t852 = extract<23:16>(v9721)
  t853 = extract<15:8>(v9721)
  t854 = extract<63:56>(v9767)
  t855 = extract<55:48>(v9767)
  t856 = extract<47:40>(v9767)
  t857 = extract<39:32>(v9767)
  t858 = extract<31:24>(v9767)
  t859 = extract<23:16>(v9767)
  t860 = extract<15:8>(v9767)
  t861 = extract<63:56>(v9805)
  t862 = extract<55:48>(v9805)
  t863 = extract<47:40>(v9805)
  t864 = extract<39:32>(v9805)
  t865 = extract<63:56>(v10159)
  t866 = extract<55:48>(v10159)
  t867 = extract<47:40>(v10159)
  t868 = extract<39:32>(v10159)
  t869 = extract<31:24>(v10159)
  t870 = extract<23:16>(v10159)
  t871 = extract<15:8>(v10159)
  t872 = extract<63:56>(v10240)
  t873 = extract<55:48>(v10240)
  t874 = extract<47:40>(v10240)
  t875 = extract<39:32>(v10240)
  t876 = extract<31:24>(v10240)
  t877 = extract<23:16>(v10240)
  t878 = extract<15:8>(v10240)
  t879 = extract<63:56>(v10412)
  t880 = extract<55:48>(v10412)
  t881 = extract<47:40>(v10412)
  t882 = extract<39:32>(v10412)
  t883 = extract<63:56>(v10445)
  t884 = extract<55:48>(v10445)
  t885 = extract<47:40>(v10445)
  t886 = extract<39:32>(v10445)
  t887 = extract<31:24>(v10445)
  t888 = extract<23:16>(v10445)
  t889 = extract<15:8>(v10445)
  t890 = extract<63:56>(v10640)
  t891 = extract<55:48>(v10640)
  t892 = extract<47:40>(v10640)
  t893 = extract<39:32>(v10640)
  t894 = extract<31:24>(v10640)
  t895 = extract<23:16>(v10640)
  t896 = extract<15:8>(v10640)
  t897 = extract<63:56>(v10719)
  t898 = extract<55:48>(v10719)
  t899 = extract<47:40>(v10719)
  t900 = extract<39:32>(v10719)
  t901 = extract<31:24>(v10719)
  t902 = extract<23:16>(v10719)
  t903 = extract<15:8>(v10719)
  t904 = extract<63:56>(v10800)
  t905 = extract<55:48>(v10800)
  t906 = extract<47:40>(v10800)
  t907 = extract<39:32>(v10800)
  t908 = extract<31:24>(v10800)
  t909 = extract<23:16>(v10800)
  t910 = extract<15:8>(v10800)
  t911 = extract<63:56>(v10856)
  t912 = extract<55:48>(v10856)
  t913 = extract<47:40>(v10856)
  t914 = extract<39:32>(v10856)
  t915 = extract<31:24>(v10856)
  t916 = extract<23:16>(v10856)
  t917 = extract<15:8>(v10856)
  t918 = extract<63:56>(v10981)
  t919 = extract<55:48>(v10981)
  t920 = extract<47:40>(v10981)
  t921 = extract<39:32>(v10981)
  t922 = extract<31:24>(v10981)
  t923 = extract<23:16>(v10981)
  t924 = extract<15:8>(v10981)
  t925 = extract<63:56>(v10985)
  t926 = extract<55:48>(v10985)
  t927 = extract<47:40>(v10985)
  t928 = extract<39:32>(v10985)
  t929 = extract<31:24>(v10985)
  t930 = extract<23:16>(v10985)
  t931 = extract<15:8>(v10985)
  t932 = extract<63:56>(v11001)
  t933 = extract<55:48>(v11001)
  t934 = extract<47:40>(v11001)
  t935 = extract<39:32>(v11001)
  t936 = extract<31:24>(v11001)
  t937 = extract<23:16>(v11001)
  t938 = extract<15:8>(v11001)
  t939 = extract<63:56>(v10959)
  t940 = extract<55:48>(v10959)
  t941 = extract<47:40>(v10959)
  t942 = extract<39:32>(v10959)
  t943 = extract<63:56>(v10993)
  t944 = extract<55:48>(v10993)
  t945 = extract<47:40>(v10993)
  t946 = extract<39:32>(v10993)
  t947 = extract<31:24>(v10993)
  t948 = extract<23:16>(v10993)
  t949 = extract<15:8>(v10993)
  t950 = (extract<31:0>(v11169) * 0x5f)
  t951 = extract<63:56>(v11257)
  t952 = extract<55:48>(v11257)
  t953 = extract<47:40>(v11257)
  t954 = extract<39:32>(v11257)
  t955 = extract<63:56>(v11169)
  t956 = extract<55:48>(v11169)
  t957 = extract<47:40>(v11169)
  t958 = extract<39:32>(v11169)
  t959 = extract<31:24>(v11169)
  t960 = extract<23:16>(v11169)
  t961 = extract<15:8>(v11169)
  t962 = extract<63:56>(v11337)
  t963 = extract<55:48>(v11337)
  t964 = extract<47:40>(v11337)
  t965 = extract<39:32>(v11337)
  t966 = extract<31:24>(v11337)
  t967 = extract<23:16>(v11337)
  t968 = extract<15:8>(v11337)
  t969 = extract<63:56>(v11254)
  t970 = extract<55:48>(v11254)
  t971 = extract<47:40>(v11254)
  t972 = extract<39:32>(v11254)
  t973 = extract<31:24>(v11254)
  t974 = extract<23:16>(v11254)
  t975 = extract<15:8>(v11254)
  t976 = extract<63:56>(v11269)
  t977 = extract<55:48>(v11269)
  t978 = extract<47:40>(v11269)
  t979 = extract<39:32>(v11269)
  t980 = extract<31:24>(v11269)
  t981 = extract<23:16>(v11269)
  t982 = extract<15:8>(v11269)
  t983 = extract<63:56>(v11266)
  t984 = extract<55:48>(v11266)
  t985 = extract<47:40>(v11266)
  t986 = extract<39:32>(v11266)
  t987 = extract<31:24>(v11266)
  t988 = extract<23:16>(v11266)
  t989 = extract<15:8>(v11266)
  t990 = extract<63:56>(v11464)
  t991 = extract<55:48>(v11464)
  t992 = extract<47:40>(v11464)
  t993 = extract<39:32>(v11464)
  t994 = extract<31:24>(v11464)
  t995 = extract<23:16>(v11464)
  t996 = extract<15:8>(v11464)
  t997 = extract<63:56>(v11127)
  t998 = extract<55:48>(v11127)
  t999 = extract<47:40>(v11127)
  t1000 = extract<39:32>(v11127)
  t1001 = extract<31:24>(v11127)
  t1002 = extract<23:16>(v11127)
  t1003 = extract<15:8>(v11127)
  t1004 = extract<63:56>(v11461)
  t1005 = extract<55:48>(v11461)
  t1006 = extract<47:40>(v11461)
  t1007 = extract<39:32>(v11461)
  t1008 = extract<31:24>(v11461)
  t1009 = extract<23:16>(v11461)
  t1010 = extract<15:8>(v11461)
  t1011 = extract<63:56>(v11260)
  t1012 = extract<55:48>(v11260)
  t1013 = extract<47:40>(v11260)
  t1014 = extract<39:32>(v11260)
  t1015 = extract<31:24>(v11260)
  t1016 = extract<23:16>(v11260)
  t1017 = extract<15:8>(v11260)
  t1018 = extract<63:56>(v11625)
  t1019 = extract<55:48>(v11625)
  t1020 = extract<47:40>(v11625)
  t1021 = extract<39:32>(v11625)
  t1022 = extract<31:24>(v11625)
  t1023 = extract<23:16>(v11625)
  t1024 = extract<15:8>(v11625)
  t1025 = extract<63:56>(v11015)
  t1026 = extract<55:48>(v11015)
  t1027 = extract<47:40>(v11015)
  t1028 = extract<39:32>(v11015)
  t1029 = extract<31:24>(v11015)
  t1030 = extract<23:16>(v11015)
  t1031 = extract<15:8>(v11015)
  t1032 = extract<63:56>(v11156)
  t1033 = extract<55:48>(v11156)
  t1034 = extract<47:40>(v11156)
  t1035 = extract<39:32>(v11156)
  t1036 = extract<31:24>(v11156)
  t1037 = extract<23:16>(v11156)
  t1038 = extract<15:8>(v11156)
  t1039 = extract<31:0>(v12154)
  t1040 = extract<31:0>(v12214)
  t1041 = extract<63:56>(v12262)
  t1042 = extract<55:48>(v12262)
  t1043 = extract<47:40>(v12262)
  t1044 = extract<39:32>(v12262)
  t1045 = extract<31:24>(v12262)
  t1046 = extract<23:16>(v12262)
  t1047 = extract<15:8>(v12262)
  t1048 = extract<63:56>(v12199)
  t1049 = extract<55:48>(v12199)
  t1050 = extract<47:40>(v12199)
  t1051 = extract<39:32>(v12199)
  t1052 = extract<31:0>(v12310)
  t1053 = extract<63:56>(v12193)
  t1054 = extract<55:48>(v12193)
  t1055 = extract<47:40>(v12193)
  t1056 = extract<39:32>(v12193)
  t1057 = extract<31:24>(v12193)
  t1058 = extract<23:16>(v12193)
  t1059 = extract<15:8>(v12193)
  t1060 = extract<63:56>(v12369)
  t1061 = extract<55:48>(v12369)
  t1062 = extract<47:40>(v12369)
  t1063 = extract<39:32>(v12369)
  t1064 = extract<31:24>(v12369)
  t1065 = extract<23:16>(v12369)
  t1066 = extract<15:8>(v12369)
  t1067 = extract<31:0>(v12420)
  t1068 = extract<63:56>(v12468)
  t1069 = extract<55:48>(v12468)
  t1070 = extract<47:40>(v12468)
  t1071 = extract<39:32>(v12468)
  t1072 = extract<31:24>(v12468)
  t1073 = extract<23:16>(v12468)
  t1074 = extract<15:8>(v12468)
  t1075 = (extract<31:0>(v12488) & extract<31:0>(v12401))
  t1076 = extract<63:56>(v12491)
  t1077 = extract<55:48>(v12491)
  t1078 = extract<47:40>(v12491)
  t1079 = extract<39:32>(v12491)
  t1080 = extract<31:24>(v12490)
  t1081 = extract<23:16>(v12490)
  t1082 = extract<15:8>(v12490)
  t1083 = extract<63:56>(v12515)
  t1084 = extract<55:48>(v12515)
  t1085 = extract<47:40>(v12515)
  t1086 = extract<39:32>(v12515)
  t1087 = extract<31:24>(v12515)
  t1088 = extract<23:16>(v12515)
  t1089 = extract<15:8>(v12515)
  t1090 = extract<63:56>(v12586)
  t1091 = extract<55:48>(v12586)
  t1092 = extract<47:40>(v12586)
  t1093 = extract<39:32>(v12586)
  t1094 = extract<31:24>(v12586)
  t1095 = extract<23:16>(v12586)
  t1096 = extract<15:8>(v12586)
  t1097 = extract<63:56>(v12599)
  t1098 = extract<55:48>(v12599)
  t1099 = extract<47:40>(v12599)
  t1100 = extract<39:32>(v12599)
  t1101 = extract<31:24>(v12599)
  t1102 = extract<23:16>(v12599)
  t1103 = extract<15:8>(v12599)
  t1104 = extract<63:56>(v13132)
  t1105 = extract<55:48>(v13132)
  t1106 = extract<47:40>(v13132)
  t1107 = extract<39:32>(v13132)
  t1108 = extract<63:56>(v13198)
  t1109 = extract<55:48>(v13198)
  t1110 = extract<47:40>(v13198)
  t1111 = extract<39:32>(v13198)
  t1112 = extract<31:24>(v13198)
  t1113 = extract<23:16>(v13198)
  t1114 = extract<15:8>(v13198)
  t1115 = extract<63:56>(v13220)
  t1116 = extract<55:48>(v13220)
  t1117 = extract<47:40>(v13220)
  t1118 = extract<39:32>(v13220)
  t1119 = extract<31:24>(v13220)
  t1120 = extract<23:16>(v13220)
  t1121 = extract<15:8>(v13220)
  t1122 = extract<31:0>(v13646)
  t1123 = extract<63:56>(v16022)
  t1124 = extract<55:48>(v16022)
  t1125 = extract<47:40>(v16022)
  t1126 = extract<39:32>(v16022)
  t1127 = extract<31:24>(v16022)
  t1128 = extract<23:16>(v16022)
  t1129 = extract<15:8>(v16022)
  t1130 = extract<63:56>(v15813)
  t1131 = extract<55:48>(v15813)
  t1132 = extract<47:40>(v15813)
  t1133 = extract<39:32>(v15813)
  t1134 = (v16105 - 0x2)
  t1135 = extract<31:0>(v16096)
  t1136 = (v16120 + zext<?>(v16114))
  t1137 = (v16301 - v16286)
  t1138 = ((0x1523160 + extract<31:0>(v16096)) + zext<?>(v16349))
  t1139 = extract<63:56>(v16791)
  t1140 = extract<55:48>(v16791)
  t1141 = extract<47:40>(v16791)
  t1142 = extract<39:32>(v16791)
  t1143 = extract<31:24>(v16791)
  t1144 = extract<23:16>(v16791)
  t1145 = extract<15:8>(v16791)
  t1146 = extract<63:56>(v16948)
  t1147 = extract<55:48>(v16948)
  t1148 = extract<47:40>(v16948)
  t1149 = extract<39:32>(v16948)
  t1150 = extract<31:24>(v16948)
  t1151 = extract<23:16>(v16948)
  t1152 = extract<15:8>(v16948)
  t1153 = extract<63:56>(v17314)
  t1154 = extract<55:48>(v17314)
  t1155 = extract<47:40>(v17314)
  t1156 = extract<39:32>(v17314)
  t1157 = extract<31:24>(v17314)
  t1158 = extract<23:16>(v17314)
  t1159 = extract<15:8>(v17314)
  t1160 = extract<63:56>(v17318)
  t1161 = extract<55:48>(v17318)
  t1162 = extract<47:40>(v17318)
  t1163 = extract<39:32>(v17318)
  t1164 = extract<31:24>(v17318)
  t1165 = extract<23:16>(v17318)
  t1166 = extract<15:8>(v17318)
  t1167 = extract<63:56>(v17292)
  t1168 = extract<55:48>(v17292)
  t1169 = extract<47:40>(v17292)
  t1170 = extract<39:32>(v17292)
  t1171 = extract<63:56>(v17326)
  t1172 = extract<55:48>(v17326)
  t1173 = extract<47:40>(v17326)
  t1174 = extract<39:32>(v17326)
  t1175 = extract<31:24>(v17326)
  t1176 = extract<23:16>(v17326)
  t1177 = extract<15:8>(v17326)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18135f20d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dda21c: mov rbp, rsp
    rbp = v2770;

    // 0x180dda226: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180dda22e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180dda236: mov r8, r12
    r8 = v2673;

    // 0x180dda26a: mov r12, rdx
    r12 = v2794;

    // 0x180dda28f: imul rdx, rsi
    rdx = v2873;

    // 0x180dda2a4: mov r10, rdi
    r10 = v2792;

    // 0x180dda2a7: mov r13, rdi
    r13 = v2792;

    // 0x180dda2aa: xor r10, r8
    r10 = v2904;

    // 0x180dda2b1: mov rdx, r10
    rdx = v2917;

    // 0x180dda2bf: mov r9, r10
    r9 = v2917;

    // 0x180dda2d9: mov rbx, rdi
    rbx = v2792;

    // 0x180dda2dc: xor rbx, r10
    rbx = v2974;

    // 0x180dda2e3: mov rdx, rbx
    rdx = v2985;

    // 0x180dda2ea: mov r11, rbx
    r11 = v2985;

    // 0x180dda319: mov r14, rdi
    r14 = v2792;

    // 0x180dda31c: xor r14, rbx
    r14 = v3042;

    // 0x180dda323: mov rdx, r14
    rdx = v3053;

    // 0x180dda32a: mov r10, r14
    r10 = v3053;

    // 0x180dda34e: mov rbx, rdi
    rbx = v2792;

    // 0x180dda351: xor rbx, r11
    rbx = v3112;

    // 0x180dda358: mov rdx, rbx
    rdx = v3123;

    // 0x180dda35f: mov r14, rbx
    r14 = v3123;

    // 0x180dda3a2: mov r11, rdi
    r11 = v2792;

    // 0x180dda3a5: xor r11, r10
    r11 = v3208;

    // 0x180dda3ac: mov rdx, r11
    rdx = v3219;

    // 0x180dda3b3: mov r14, r11
    r14 = v3219;

    // 0x180dda3e1: mov rdi, rax
    rdi = v3284;

    // 0x180dda3f5: mov r10, r13
    r10 = v2908;

    // 0x180dda3f8: xor r10, r11
    r10 = v3304;

    // 0x180dda3ff: mov rdx, r10
    rdx = v3315;

    // 0x180dda40d: mov r9, r10
    r9 = v3315;

    // 0x180dda417: shr r9, cl
    r9 = v3349;

    // 0x180dda427: mov r14, r13
    r14 = v2908;

    // 0x180dda42a: xor r14, rbx
    r14 = v3372;

    // 0x180dda431: mov rdx, r14
    rdx = v3383;

    // 0x180dda438: mov r10, r14
    r10 = v3383;

    // 0x180dda45d: mov rbx, r13
    rbx = v2908;

    // 0x180dda460: xor rbx, r11
    rbx = v3438;

    // 0x180dda467: mov rdx, rbx
    rdx = v3449;

    // 0x180dda46e: mov r14, rbx
    r14 = v3449;

    // 0x180dda4b9: sub r9, r8
    r9 = v3544;

    // 0x180dda4bc: imul r9, rdi
    r9 = v3546;

    // 0x180dda4d7: mov r11, r13
    r11 = v2908;

    // 0x180dda4da: xor r11, rsi
    r11 = v3574;

    // 0x180dda4e1: mov rdx, r11
    rdx = v3596;

    // 0x180dda4e8: mov r14, r11
    r14 = v3596;

    // 0x180dda519: mov rbx, rdx
    rbx = v3663;

    // 0x180dda52a: mov r11, r13
    r11 = v2908;

    // 0x180dda52d: xor r11, rsi
    r11 = v3683;

    // 0x180dda534: mov rdx, r11
    rdx = v3694;

    // 0x180dda53b: mov rdi, r11
    rdi = v3694;

    // 0x180dda559: add r9, r8
    r9 = v3554;

    // 0x180dda55c: mov rax, rdi
    rax = v3738;

    // 0x180dda582: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x180dda586: mov rax, qword ptr [rax + 0x120]
    rax = v2058;

    // 0x180dda59b: mov r11, rax
    r11 = v3807;

    // 0x180dda59e: mov rdi, rax
    rdi = v3807;

    // 0x180dda5a1: xor r11, r10
    r11 = t1;

    // 0x180dda5a4: imul r11, r10
    r11 = t2;

    // 0x180dda5a8: mov rdx, r11
    rdx = v3824;

    // 0x180dda5ab: shr rdx, 0x3c
    rdx = t3;

    // 0x180dda5b6: mov r8, r11
    r8 = v3824;

    // 0x180dda5bb: shr r8, cl
    r8 = t4;

    // 0x180dda5be: mov ecx, edx
    rcx = t5;

    // 0x180dda5c0: shr r8, cl
    r8 = t6;

    // 0x180dda5c3: add r14, r9
    r14 = v3756;

    // 0x180dda5c6: xor r8, r11
    r8 = t7;

    // 0x180dda5c9: imul r8, r10
    r8 = t8;

    // 0x180dda5d7: mov r10, rdi
    r10 = v3815;

    // 0x180dda5da: xor r10, r9
    r10 = t9;

    // 0x180dda5dd: imul r10, r9
    r10 = t10;

    // 0x180dda5e1: mov rdx, r10
    rdx = v3905;

    // 0x180dda5e4: shr rdx, 0x3c
    rdx = t11;

    // 0x180dda5e8: mov r11, r10
    r11 = v3905;

    // 0x180dda5ed: shr r11, cl
    r11 = t12;

    // 0x180dda5f0: mov ecx, edx
    rcx = t13;

    // 0x180dda5f2: shr r11, cl
    r11 = t14;

    // 0x180dda5f5: xor r11, r10
    r11 = t15;

    // 0x180dda5f8: imul r11, r9
    r11 = t16;

    // 0x180dda5fc: xor r11, r8
    r11 = t17;

    // 0x180dda609: xor r9, r11
    r9 = t18;

    // 0x180dda616: mov r11, rdi
    r11 = v3815;

    // 0x180dda619: xor r11, r10
    r11 = t19;

    // 0x180dda61c: imul r11, r10
    r11 = t20;

    // 0x180dda620: mov rdx, r11
    rdx = v3977;

    // 0x180dda623: shr rdx, 0x3c
    rdx = t21;

    // 0x180dda627: mov rbx, r11
    rbx = v3977;

    // 0x180dda62c: shr rbx, cl
    rbx = t22;

    // 0x180dda62f: mov ecx, edx
    rcx = t23;

    // 0x180dda631: shr rbx, cl
    rbx = t24;

    // 0x180dda634: xor rbx, r11
    rbx = t25;

    // 0x180dda637: imul rbx, r10
    rbx = t26;

    // 0x180dda63b: xor rbx, r8
    rbx = t27;

    // 0x180dda648: xor rcx, rbx
    rcx = t28;

    // 0x180dda668: imul r10, rdx
    r10 = v4062;

    // 0x180dda66c: mov r13, r10
    r13 = v4081;

    // 0x180dda673: or rcx, r9
    rcx = t29;

    // 0x180dda676: sete bl
    rbx = t30;

    // 0x180dda683: mov r10, rdi
    r10 = v3815;

    // 0x180dda686: mov r15, rdi
    r15 = v3815;

    // 0x180dda690: xor r10, r9
    r10 = t31;

    // 0x180dda693: imul r10, r9
    r10 = t32;

    // 0x180dda697: mov rdx, r10
    rdx = v4131;

    // 0x180dda69a: shr rdx, 0x3c
    rdx = t33;

    // 0x180dda69e: mov r11, r10
    r11 = v4131;

    // 0x180dda6a3: shr r11, cl
    r11 = t34;

    // 0x180dda6a6: mov ecx, edx
    rcx = t35;

    // 0x180dda6a8: shr r11, cl
    r11 = t36;

    // 0x180dda6ab: xor r11, r10
    r11 = t37;

    // 0x180dda6ae: imul r11, r9
    r11 = t38;

    // 0x180dda6b2: and sil, bl
    rsi = t39;

    // 0x180dda6b5: xor r11, r8
    r11 = t40;

    // 0x180dda6ca: sete dl
    rdx = t41;

    // 0x180dda6cd: movzx ecx, sil
    rcx = t42;

    // 0x180dda6d1: and edx, ecx
    rdx = t43;

    // 0x180dda6d3: mov rdi, rdx
    rdi = v4209;

    // 0x180dda6e4: mov r9, r15
    r9 = v4111;

    // 0x180dda6e7: xor r9, rsi
    r9 = t44;

    // 0x180dda6ea: imul r9, rsi
    r9 = t45;

    // 0x180dda6ee: mov rdx, r9
    rdx = v4240;

    // 0x180dda6f1: shr rdx, 0x3c
    rdx = t46;

    // 0x180dda6f5: mov r10, r9
    r10 = v4240;

    // 0x180dda6fa: shr r10, cl
    r10 = t47;

    // 0x180dda6fd: mov ecx, edx
    rcx = t48;

    // 0x180dda6ff: shr r10, cl
    r10 = t49;

    // 0x180dda702: xor r10, r9
    r10 = t50;

    // 0x180dda705: imul r10, rsi
    r10 = t51;

    // 0x180dda709: xor r10, r8
    r10 = t52;

    // 0x180dda70c: sub r10, r14
    r10 = t53;

    // 0x180dda70f: sub r10, r13
    r10 = t54;

    // 0x180dda71c: add r13, r10
    r13 = t55;

    // 0x180dda71f: imul r13, rdi
    r13 = t56;

    // 0x180dda738: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x180dda73c: mov r11, qword ptr [rbx + 8]
    r11 = v2059;

    // 0x180dda74a: mov r9, r11
    r9 = v4349;

    // 0x180dda74d: xor r9, r8
    r9 = t57;

    // 0x180dda750: imul r9, r8
    r9 = t58;

    // 0x180dda754: mov rdx, r9
    rdx = v4362;

    // 0x180dda757: shr rdx, 0x3c
    rdx = t59;

    // 0x180dda76a: mov rsi, r9
    rsi = v4362;

    // 0x180dda76f: shr rsi, cl
    rsi = t60;

    // 0x180dda772: mov ecx, edx
    rcx = t61;

    // 0x180dda774: shr rsi, cl
    rsi = t62;

    // 0x180dda781: mov r15, r11
    r15 = v4349;

    // 0x180dda784: xor r15, r10
    r15 = t63;

    // 0x180dda787: imul r15, r10
    r15 = t64;

    // 0x180dda78b: mov rdx, r15
    rdx = v4435;

    // 0x180dda78e: shr rdx, 0x3c
    rdx = t65;

    // 0x180dda792: mov r14, r15
    r14 = v4435;

    // 0x180dda797: shr r14, cl
    r14 = t66;

    // 0x180dda79a: mov ecx, edx
    rcx = t67;

    // 0x180dda79c: shr r14, cl
    r14 = t68;

    // 0x180dda79f: xor rsi, r9
    rsi = t69;

    // 0x180dda7a2: imul rsi, r8
    rsi = t70;

    // 0x180dda7a6: xor r14, r15
    r14 = t71;

    // 0x180dda7a9: imul r14, r10
    r14 = t72;

    // 0x180dda7ad: xor rsi, r14
    rsi = t73;

    // 0x180dda7ba: mov r9, r11
    r9 = v4349;

    // 0x180dda7c1: xor r9, r8
    r9 = t74;

    // 0x180dda7c4: imul r9, r8
    r9 = t75;

    // 0x180dda7c8: mov rdx, r9
    rdx = v4520;

    // 0x180dda7cb: shr rdx, 0x3c
    rdx = t76;

    // 0x180dda7cf: mov r10, r9
    r10 = v4520;

    // 0x180dda7d8: shr r10, cl
    r10 = t77;

    // 0x180dda7db: mov ecx, edx
    rcx = t78;

    // 0x180dda7dd: shr r10, cl
    r10 = t79;

    // 0x180dda7ea: xor rcx, rsi
    rcx = t80;

    // 0x180dda7ed: xor r10, r9
    r10 = t81;

    // 0x180dda7f0: imul r10, r8
    r10 = t82;

    // 0x180dda7f4: xor r10, r14
    r10 = t83;

    // 0x180dda801: xor rdx, r10
    rdx = t84;

    // 0x180dda80d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4081;

    // 0x180dda811: lea r12, [r8 + r13]
    r12 = t85;

    // 0x180dda815: add r12, qword ptr [rbp - 0x18]
    r12 = t86;

    // 0x180dda823: sub r15, r12
    r15 = t87;

    // 0x180dda835: or rdx, rcx
    rdx = t88;

    // 0x180dda838: sete r10b
    r10 = t89;

    // 0x180dda846: xor r11, rsi
    r11 = t90;

    // 0x180dda849: imul r11, rsi
    r11 = t91;

    // 0x180dda84d: mov rdx, r11
    rdx = v4662;

    // 0x180dda850: shr rdx, 0x3c
    rdx = t92;

    // 0x180dda854: mov r9, r11
    r9 = v4662;

    // 0x180dda859: shr r9, cl
    r9 = t93;

    // 0x180dda85c: mov ecx, edx
    rcx = t94;

    // 0x180dda85e: shr r9, cl
    r9 = t95;

    // 0x180dda861: xor r9, r11
    r9 = t96;

    // 0x180dda864: imul r9, rsi
    r9 = t97;

    // 0x180dda868: and r10b, al
    r10 = t98;

    // 0x180dda86b: xor r9, r14
    r9 = t99;

    // 0x180dda87b: mov r8, rbx
    r8 = v4347;

    // 0x180dda87e: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x180dda885: mov r13, qword ptr [rbx + 0x38]
    r13 = v2050;

    // 0x180dda889: mov r9, qword ptr [rbx + 0x78]
    r9 = v2048;

    // 0x180dda88d: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x180dda89b: mov rbx, qword ptr [rbx + 0xb8]
    rbx = v2054;

    // 0x180dda8a2: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x180dda8b0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x180dda8be: mov rcx, qword ptr [r8 + 0x138]
    rcx = v2053;

    // 0x180dda8c9: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180dda8d7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2885;

    // 0x180dda8db: mov r11, qword ptr [rbp - 0x60]
    r11 = v2908;

    // 0x180dda8e8: sete dil
    rdi = t100;

    // 0x180dda900: mov rax, qword ptr [rbp - 0x70]
    rax = v4349;

    // 0x180dda904: xor rax, r10
    rax = t101;

    // 0x180dda907: imul rax, r10
    rax = t102;

    // 0x180dda90b: mov rdx, rax
    rdx = v4858;

    // 0x180dda90e: shr rdx, 0x3c
    rdx = t103;

    // 0x180dda912: mov r11, rax
    r11 = v4858;

    // 0x180dda918: shr r11, cl
    r11 = t104;

    // 0x180dda91b: mov ecx, edx
    rcx = t105;

    // 0x180dda91d: shr r11, cl
    r11 = t106;

    // 0x180dda920: xor r11, rax
    r11 = t107;

    // 0x180dda923: imul r11, r10
    r11 = t108;

    // 0x180dda927: xor r11, r14
    r11 = t109;

    // 0x180dda92a: sub r11, qword ptr [rbp - 0x18]
    r11 = t110;

    // 0x180dda92e: sub r11, qword ptr [rbp - 0x10]
    r11 = t111;

    // 0x180dda932: sub r11, qword ptr [rbp - 0x80]
    r11 = t112;

    // 0x180dda936: sub r11, r15
    r11 = v4926;

    // 0x180dda943: add rax, r11
    rax = t113;

    // 0x180dda946: add r12, qword ptr [rbp - 0x20]
    r12 = t114;

    // 0x180dda94a: add r12, r15
    r12 = v4952;

    // 0x180dda957: add rcx, r12
    rcx = t115;

    // 0x180dda95e: add rcx, rax
    rcx = v4970;

    // 0x180dda961: add rsi, rcx
    rsi = t116;

    // 0x180dda972: mov r14, qword ptr [rbp - 0x48]
    r14 = v2849;

    // 0x180dda988: mov rax, qword ptr [rbp - 0x98]
    rax = v3815;

    // 0x180dda98f: lea r10d, [rax + 1]
    r10 = t117;

    // 0x180dda993: and r10d, 0x1ffffff
    r10 = t118;

    // 0x180dda99a: mov rdx, rax
    rdx = v5049;

    // 0x180dda99d: shr rdx, 0x19
    rdx = t119;

    // 0x180dda9a6: sete dil
    rdi = t120;

    // 0x180dda9aa: add edx, edi
    rdx = t121;

    // 0x180dda9ac: mov r11, rdx
    r11 = v5088;

    // 0x180dda9af: shl r11, 0x19
    r11 = t122;

    // 0x180dda9b3: or r10, r11
    r10 = t123;

    // 0x180dda9b6: shr rax, 0x32
    rax = t124;

    // 0x180dda9c3: sete r11b
    r11 = t125;

    // 0x180dda9c7: and r11d, edi
    r11 = t126;

    // 0x180dda9ca: add r11d, eax
    r11 = t127;

    // 0x180dda9d7: and rdx, r10
    rdx = t128;

    // 0x180dda9da: shl r11, 0x32
    r11 = t129;

    // 0x180dda9de: or rdx, r11
    rdx = t130;

    // 0x180dda9e1: sub r13, rdx
    r13 = t131;

    // 0x180dda9e4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3284;

    // 0x180dda9eb: mov rdi, r12
    rdi = v5183;

    // 0x180dda9f2: add rdx, rdi
    rdx = v5168;

    // 0x180dda9f5: sub rbx, rdx
    rbx = t132;

    // 0x180dda9f8: mov rax, qword ptr [rbp - 0x28]
    rax = v3511;

    // 0x180dda9fc: imul rbx, rax
    rbx = v5199;

    // 0x180ddaa00: add rdi, rbx
    rdi = v5209;

    // 0x180ddaa03: sub r13, rdi
    r13 = t133;

    // 0x180ddaa06: mov r15, qword ptr [rbp - 0x60]
    r15 = v2908;

    // 0x180ddaa0a: mov rdi, r15
    rdi = v5229;

    // 0x180ddaa0d: sub rdi, rdx
    rdi = t134;

    // 0x180ddaa10: sub rdi, rbx
    rdi = t135;

    // 0x180ddaa13: add rbx, rdx
    rbx = t136;

    // 0x180ddaa16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3663;

    // 0x180ddaa1a: or rdx, qword ptr [rbp - 0x40]
    rdx = v4047;

    // 0x180ddaa1e: or rdx, qword ptr [rbp - 0x68]
    rdx = t137;

    // 0x180ddaa22: mov r10, r13
    r10 = v5221;

    // 0x180ddaa25: imul r10, rdx
    r10 = t138;

    // 0x180ddaa29: sub rdi, r10
    rdi = t139;

    // 0x180ddaa2c: sub r13, r10
    r13 = t140;

    // 0x180ddaa2f: add rbx, r10
    rbx = t141;

    // 0x180ddaa32: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4627;

    // 0x180ddaa3d: sub r13, rdi
    r13 = v5287;

    // 0x180ddaa40: add rbx, rdi
    rbx = v5295;

    // 0x180ddaa43: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4829;

    // 0x180ddaa4b: add rbx, r13
    rbx = v5317;

    // 0x180ddaa4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2673;

    // 0x180ddaa56: sub r9, r15
    r9 = v4748;

    // 0x180ddaa59: mov rdi, r12
    rdi = v5183;

    // 0x180ddaa71: sub rbx, r11
    rbx = v5368;

    // 0x180ddaa81: imul r10, rax
    r10 = v5387;

    // 0x180ddaa85: add rdi, r10
    rdi = v5395;

    // 0x180ddaa88: sub r9, rdi
    r9 = t142;

    // 0x180ddaaa5: mov rax, qword ptr [rbp - 0x50]
    rax = v4791;

    // 0x180ddaaa9: xor rbx, rax
    rbx = t143;

    // 0x180ddaaac: sub rbx, r11
    rbx = v5436;

    // 0x180ddaaaf: sub rbx, r10
    rbx = t144;

    // 0x180ddaab2: add r10, r11
    r10 = v5395;

    // 0x180ddaab5: mov rdi, r9
    rdi = v5407;

    // 0x180ddaab8: imul rdi, rdx
    rdi = t145;

    // 0x180ddaabc: sub rbx, rdi
    rbx = t146;

    // 0x180ddaabf: sub r9, rdi
    r9 = t147;

    // 0x180ddaac2: add r10, rdi
    r10 = t148;

    // 0x180ddaac9: sub r9, rbx
    r9 = v5481;

    // 0x180ddaacc: add r10, rbx
    r10 = v5489;

    // 0x180ddaad3: add r10, r9
    r10 = v5509;

    // 0x180ddaadb: mov rbx, r15
    rbx = v5229;

    // 0x180ddaae4: mov r11, r15
    r11 = v5229;

    // 0x180ddaaff: mov r15, rbx
    r15 = v5567;

    // 0x180ddab09: mov r11, r15
    r11 = v5574;

    // 0x180ddab16: mov rbx, r11
    rbx = v5594;

    // 0x180ddab19: mov r8, qword ptr [rbp - 0x88]
    r8 = v4750;

    // 0x180ddab20: sub r8, rax
    r8 = t149;

    // 0x180ddab23: mov r11, r12
    r11 = v5183;

    // 0x180ddab3f: lea r9, [r11 + rax]
    r9 = v5434;

    // 0x180ddab43: sub rdi, r9
    rdi = t150;

    // 0x180ddab46: add rdi, rbx
    rdi = v5665;

    // 0x180ddab49: mov r10, qword ptr [rbp - 0x28]
    r10 = v3511;

    // 0x180ddab4d: imul rdi, r10
    rdi = v5673;

    // 0x180ddab51: add r11, rdi
    r11 = v5683;

    // 0x180ddab54: sub r8, r11
    r8 = t151;

    // 0x180ddab57: mov rax, qword ptr [rbp - 0xa0]
    rax = v4778;

    // 0x180ddab5e: sub rax, r9
    rax = t152;

    // 0x180ddab61: add r9, rdi
    r9 = t153;

    // 0x180ddab64: sub rax, rdi
    rax = t154;

    // 0x180ddab67: imul rdx, r8
    rdx = t155;

    // 0x180ddab6b: add r9, rdx
    r9 = t156;

    // 0x180ddab6e: sub rax, rdx
    rax = t157;

    // 0x180ddab71: sub r8, rdx
    r8 = t158;

    // 0x180ddab78: add r9, rax
    r9 = v5733;

    // 0x180ddab7b: sub r8, rax
    r8 = v5749;

    // 0x180ddab82: mov rdi, rsi
    rdi = v5325;

    // 0x180ddab85: add r8, r9
    r8 = v5761;

    // 0x180ddabc2: add rsi, r8
    rsi = v5827;

    // 0x180ddabc5: imul rsi, r10
    rsi = v5829;

    // 0x180ddabeb: mov r15, qword ptr [rbp - 0x58]
    r15 = v3663;

    // 0x180ddabf3: sub r8, r12
    r8 = v5858;

    // 0x180ddac03: mov rax, qword ptr [rbp - 0x40]
    rax = v4047;

    // 0x180ddac07: imul r11, rax
    r11 = v5892;

    // 0x180ddac11: mov r13, qword ptr [rbp - 0x68]
    r13 = v4209;

    // 0x180ddac15: imul r9, r13
    r9 = t159;

    // 0x180ddac19: sub r8, r9
    r8 = t160;

    // 0x180ddac26: add rbx, r8
    rbx = t161;

    // 0x180ddac40: or rcx, rax
    rcx = v5900;

    // 0x180ddac43: or rcx, rdi
    rcx = v5977;

    // 0x180ddac46: or r15, r13
    r15 = v5922;

    // 0x180ddac49: or r15, rcx
    r15 = t162;

    // 0x180ddac4c: mov r10, qword ptr [rbp - 0x50]
    r10 = v4791;

    // 0x180ddac50: xor rdx, r10
    rdx = t163;

    // 0x180ddac53: mov rax, qword ptr [rbp - 0xa8]
    rax = v4765;

    // 0x180ddac5a: sub rax, rdx
    rax = t164;

    // 0x180ddac5d: imul r15, rax
    r15 = t165;

    // 0x180ddac61: add r15, rdx
    r15 = t166;

    // 0x180ddac64: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x180ddac7a: or rax, rdi
    rax = v5781;

    // 0x180ddac7d: or rax, r13
    rax = v5922;

    // 0x180ddac8a: imul rcx, rax
    rcx = t167;

    // 0x180ddac98: add rax, rcx
    rax = t168;

    // 0x180ddac9b: imul rax, r10
    rax = t169;

    // 0x180ddac9f: mov r14, rdx
    r14 = v6036;

    // 0x180ddacb3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3738;

    // 0x180ddacbd: imul rax, qword ptr [rbp - 0x40]
    rax = v6116;

    // 0x180ddacc6: mov rdx, rcx
    rdx = v6128;

    // 0x180ddace0: sub r8, rbx
    r8 = v5928;

    // 0x180ddaced: add rax, r8
    rax = t170;

    // 0x180ddacf4: add rsi, qword ptr [rbp - 0x28]
    rsi = v5837;

    // 0x180ddacf8: add rsi, r12
    rsi = v6189;

    // 0x180ddacfe: add rsi, r9
    rsi = t171;

    // 0x180ddad01: add rsi, rbx
    rsi = v6213;

    // 0x180ddad04: add rsi, rax
    rsi = v6221;

    // 0x180ddad11: add rax, rsi
    rax = t172;

    // 0x180ddad14: add rax, qword ptr [rbp - 0x18]
    rax = t173;

    // 0x180ddad18: mov r12, r14
    r12 = v6099;

    // 0x180ddad22: pop rbp
    rbp = v2057;

    // 0x1804ec50a: mov rbp, rsp
    rbp = v6270;

    // 0x1804ec514: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1804ec51c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6148;

    // 0x1804ec545: mov rax, rdx
    rax = v6292;

    // 0x1804ec54b: mov r8, rax
    r8 = v6326;

    // 0x1804ec559: mov rax, rcx
    rax = v6347;

    // 0x1804ec55c: mov r10, rcx
    r10 = v6347;

    // 0x1804ec562: mov rdi, rdx
    rdi = v6292;

    // 0x1804ec565: mov rcx, rax
    rcx = v6353;

    // 0x1804ec57f: add r9, rdx
    r9 = v6387;

    // 0x1804ec5bb: mov rcx, r8
    rcx = v6334;

    // 0x1804ec5ce: mov r8, rdx
    r8 = v6476;

    // 0x1804ec5e2: mov rcx, rax
    rcx = v6353;

    // 0x1804ec5fc: add r9, rdx
    r9 = v6530;

    // 0x1804ec62e: mov rcx, rax
    rcx = v6353;

    // 0x1804ec648: add r9, rdx
    r9 = v6620;

    // 0x1804ec67a: add rdx, rcx
    rdx = v6678;

    // 0x1804ec681: mov rax, qword ptr [r12 + 0xc8]
    rax = v6028;

    // 0x1804ec689: add rax, r8
    rax = t174;

    // 0x1804ec69c: mov rax, qword ptr [r12 + 0x138]
    rax = v6095;

    // 0x1804ec6b5: imul rcx, rax
    rcx = t175;

    // 0x1804ec6e3: mov rcx, rsi
    rcx = v6294;

    // 0x1804ec6e6: mov rsi, rdi
    rsi = v6361;

    // 0x1804ec6ef: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1804ec701: mov r10, r11
    r10 = v6847;

    // 0x1804ec704: xor r10, rdi
    r10 = v6849;

    // 0x1804ec70b: mov rdx, r10
    rdx = v6860;

    // 0x1804ec714: mov r13, rcx
    r13 = v6827;

    // 0x1804ec71b: mov r8, r10
    r8 = v6860;

    // 0x1804ec746: mov r10, r11
    r10 = v6847;

    // 0x1804ec749: xor r10, rdi
    r10 = v6933;

    // 0x1804ec750: mov rdx, r10
    rdx = v6944;

    // 0x1804ec757: mov rsi, r10
    rsi = v6944;

    // 0x1804ec775: mov r10, r11
    r10 = v6847;

    // 0x1804ec778: xor r10, rdi
    r10 = v6988;

    // 0x1804ec77f: mov rdx, r10
    rdx = v6999;

    // 0x1804ec786: mov rbx, r10
    rbx = v6999;

    // 0x1804ec7b4: mov rbx, r11
    rbx = v6847;

    // 0x1804ec7b7: xor rbx, rdi
    rbx = v7059;

    // 0x1804ec7be: mov rdx, rbx
    rdx = v7070;

    // 0x1804ec7c5: mov r15, rbx
    r15 = v7070;

    // 0x1804ec81b: mov r10, r11
    r10 = v6847;

    // 0x1804ec81e: xor r10, rdi
    r10 = v7189;

    // 0x1804ec825: mov rdx, r10
    rdx = v7200;

    // 0x1804ec82c: mov r9, r12
    r9 = v6255;

    // 0x1804ec82f: mov r12, r10
    r12 = v7200;

    // 0x1804ec858: mov r8, rcx
    r8 = v7270;

    // 0x1804ec865: mov rdi, r11
    rdi = v6847;

    // 0x1804ec868: xor rdi, rsi
    rdi = v7274;

    // 0x1804ec86f: mov rdx, rdi
    rdx = v7285;

    // 0x1804ec881: mov r10, rdi
    r10 = v7285;

    // 0x1804ec8a9: mov rdi, r11
    rdi = v6847;

    // 0x1804ec8ac: xor rdi, rsi
    rdi = v7375;

    // 0x1804ec8b3: mov rdx, rdi
    rdx = v7386;

    // 0x1804ec8ba: mov rbx, rdi
    rbx = v7386;

    // 0x1804ec8e8: mov rbx, r11
    rbx = v6847;

    // 0x1804ec8eb: xor rbx, rdi
    rbx = v7446;

    // 0x1804ec8f2: mov rdx, rbx
    rdx = v7457;

    // 0x1804ec8f9: mov r12, rbx
    r12 = v7457;

    // 0x1804ec935: sub rbx, r15
    rbx = v7541;

    // 0x1804ec94d: mov rsi, r11
    rsi = v6847;

    // 0x1804ec950: xor rsi, rdi
    rsi = v7564;

    // 0x1804ec957: mov r12, rsi
    r12 = v7575;

    // 0x1804ec95e: mov rdx, rsi
    rdx = v7575;

    // 0x1804ec96c: mov rcx, r9
    rcx = v7213;

    // 0x1804ec976: mov r12, qword ptr [r9]
    r12 = v4982;

    // 0x1804ec980: mov r13, qword ptr [r9 + 8]
    r13 = v2059;

    // 0x1804ec984: mov r12, qword ptr [r9 + 0x38]
    r12 = v5331;

    // 0x1804ec98f: mov r12, qword ptr [r9 + 0x50]
    r12 = v2234;

    // 0x1804ec997: mov r9, qword ptr [r9 + 0x78]
    r9 = v5521;

    // 0x1804ec99f: mov r12, qword ptr [rcx + 0x80]
    r12 = v5783;

    // 0x1804ec9aa: mov r12, qword ptr [rcx + 0xa0]
    r12 = v2055;

    // 0x1804ec9b8: mov r9, qword ptr [rcx + 0x120]
    r9 = v2058;

    // 0x1804ec9c6: mov rcx, qword ptr [rcx + 0x178]
    rcx = v2057;

    // 0x1804ec9de: mov r9, qword ptr [rbp - 0x20]
    r9 = v6395;

    // 0x1804ec9e2: mov r12, qword ptr [rbp - 0x88]
    r12 = v6425;

    // 0x1804eca0d: mov rdi, rsi
    rdi = v7786;

    // 0x1804eca1a: xor r11, rsi
    r11 = v7790;

    // 0x1804eca21: mov rdx, r11
    rdx = v7799;

    // 0x1804eca28: mov r8, r11
    r8 = v7799;

    // 0x1804eca50: add rbx, r15
    rbx = v7517;

    // 0x1804eca53: mov rax, r8
    rax = v7863;

    // 0x1804eca56: sub rax, rbx
    rax = v7889;

    // 0x1804eca6a: mov r9, rcx
    r9 = v7909;

    // 0x1804eca77: mov r12, qword ptr [rbp - 0x40]
    r12 = v6875;

    // 0x1804eca8c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6538;

    // 0x1804eca90: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6568;

    // 0x1804ecaa2: mov rdi, r13
    rdi = v7634;

    // 0x1804ecaa5: xor rdi, rsi
    rdi = t176;

    // 0x1804ecaa8: imul rdi, rsi
    rdi = t177;

    // 0x1804ecaac: mov rdx, rdi
    rdx = v7957;

    // 0x1804ecaaf: shr rdx, 0x3c
    rdx = t178;

    // 0x1804ecaba: mov r10, rdi
    r10 = v7957;

    // 0x1804ecabf: shr r10, cl
    r10 = t179;

    // 0x1804ecac2: mov ecx, edx
    rcx = t180;

    // 0x1804ecac4: shr r10, cl
    r10 = t181;

    // 0x1804ecad1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6628;

    // 0x1804ecadd: add r9, rbx
    r9 = v7881;

    // 0x1804ecae0: mov r14, r9
    r14 = v8018;

    // 0x1804ecae3: xor r10, rdi
    r10 = t182;

    // 0x1804ecae6: imul r10, rsi
    r10 = t183;

    // 0x1804ecaf4: mov rdi, r13
    rdi = v7634;

    // 0x1804ecaf7: xor rdi, rsi
    rdi = t184;

    // 0x1804ecafa: imul rdi, rsi
    rdi = t185;

    // 0x1804ecafe: mov rdx, rdi
    rdx = v8050;

    // 0x1804ecb01: shr rdx, 0x3c
    rdx = t186;

    // 0x1804ecb05: mov r8, rdi
    r8 = v8050;

    // 0x1804ecb0a: shr r8, cl
    r8 = t187;

    // 0x1804ecb0d: mov ecx, edx
    rcx = t188;

    // 0x1804ecb0f: shr r8, cl
    r8 = t189;

    // 0x1804ecb12: xor r8, rdi
    r8 = t190;

    // 0x1804ecb15: imul r8, rsi
    r8 = t191;

    // 0x1804ecb19: xor r8, r10
    r8 = t192;

    // 0x1804ecb26: xor rbx, r8
    rbx = t193;

    // 0x1804ecb33: mov rdi, r13
    rdi = v7634;

    // 0x1804ecb36: xor rdi, rsi
    rdi = t194;

    // 0x1804ecb39: imul rdi, rsi
    rdi = t195;

    // 0x1804ecb3d: mov rdx, rdi
    rdx = v8122;

    // 0x1804ecb40: shr rdx, 0x3c
    rdx = t196;

    // 0x1804ecb44: mov r8, rdi
    r8 = v8122;

    // 0x1804ecb49: shr r8, cl
    r8 = t197;

    // 0x1804ecb4c: mov ecx, edx
    rcx = t198;

    // 0x1804ecb4e: shr r8, cl
    r8 = t199;

    // 0x1804ecb51: xor r8, rdi
    r8 = t200;

    // 0x1804ecb54: imul r8, rsi
    r8 = t201;

    // 0x1804ecb58: xor r8, r10
    r8 = t202;

    // 0x1804ecb65: xor rcx, r8
    rcx = t203;

    // 0x1804ecb78: mov r8, r14
    r8 = v8026;

    // 0x1804ecb7f: sub r9, r14
    r9 = v8192;

    // 0x1804ecb8d: or rcx, rbx
    rcx = t204;

    // 0x1804ecb90: sete bl
    rbx = t205;

    // 0x1804ecb9d: mov rdi, r13
    rdi = v7634;

    // 0x1804ecba4: xor rdi, rsi
    rdi = t206;

    // 0x1804ecba7: imul rdi, rsi
    rdi = t207;

    // 0x1804ecbab: mov rdx, rdi
    rdx = v8263;

    // 0x1804ecbae: shr rdx, 0x3c
    rdx = t208;

    // 0x1804ecbb2: mov r14, rdi
    r14 = v8263;

    // 0x1804ecbb7: shr r14, cl
    r14 = t209;

    // 0x1804ecbba: mov ecx, edx
    rcx = t210;

    // 0x1804ecbbc: shr r14, cl
    r14 = t211;

    // 0x1804ecbc9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6773;

    // 0x1804ecbd0: mov r15, qword ptr [rbp - 0x18]
    r15 = v6697;

    // 0x1804ecbd8: xor r14, rdi
    r14 = t212;

    // 0x1804ecbdb: imul r14, rsi
    r14 = t213;

    // 0x1804ecbdf: and bl, r11b
    rbx = t214;

    // 0x1804ecbe2: xor r14, r10
    r14 = t215;

    // 0x1804ecbf5: sete r12b
    r12 = t216;

    // 0x1804ecc03: xor r13, rsi
    r13 = t217;

    // 0x1804ecc06: imul r13, rsi
    r13 = t218;

    // 0x1804ecc0a: mov rdx, r13
    rdx = v8367;

    // 0x1804ecc0d: shr rdx, 0x3c
    rdx = t219;

    // 0x1804ecc11: mov r11, r13
    r11 = v8367;

    // 0x1804ecc16: shr r11, cl
    r11 = t220;

    // 0x1804ecc19: mov ecx, edx
    rcx = t221;

    // 0x1804ecc1b: shr r11, cl
    r11 = t222;

    // 0x1804ecc28: xor r11, r13
    r11 = t223;

    // 0x1804ecc2b: imul r11, rsi
    r11 = t224;

    // 0x1804ecc2f: xor r11, r10
    r11 = t225;

    // 0x1804ecc32: sub r11, r8
    r11 = v8432;

    // 0x1804ecc35: sub r11, r9
    r11 = v8439;

    // 0x1804ecc42: add r8, r11
    r8 = t226;

    // 0x1804ecc4f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7714;

    // 0x1804ecc56: mov r11, rbx
    r11 = v8467;

    // 0x1804ecc59: xor r11, rsi
    r11 = t227;

    // 0x1804ecc5c: imul r11, rsi
    r11 = t228;

    // 0x1804ecc60: mov rdx, r11
    rdx = v8478;

    // 0x1804ecc63: shr rdx, 0x3c
    rdx = t229;

    // 0x1804ecc67: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6875;

    // 0x1804ecc71: mov r10, r11
    r10 = v8478;

    // 0x1804ecc76: shr r10, cl
    r10 = t230;

    // 0x1804ecc79: mov ecx, edx
    rcx = t231;

    // 0x1804ecc7b: shr r10, cl
    r10 = t232;

    // 0x1804ecc7e: xor r10, r11
    r10 = t233;

    // 0x1804ecc81: imul r10, rsi
    r10 = t234;

    // 0x1804ecc8f: mov r11, rbx
    r11 = v8467;

    // 0x1804ecc92: mov r15, rbx
    r15 = v8467;

    // 0x1804ecc95: xor r11, rsi
    r11 = t235;

    // 0x1804ecc98: imul r11, rsi
    r11 = t236;

    // 0x1804ecc9c: mov rdx, r11
    rdx = v8555;

    // 0x1804ecc9f: shr rdx, 0x3c
    rdx = t237;

    // 0x1804ecca3: mov rbx, r11
    rbx = v8555;

    // 0x1804ecca8: shr rbx, cl
    rbx = t238;

    // 0x1804eccab: mov ecx, edx
    rcx = t239;

    // 0x1804eccad: shr rbx, cl
    rbx = t240;

    // 0x1804eccb0: xor rbx, r11
    rbx = t241;

    // 0x1804eccb3: imul rbx, rsi
    rbx = t242;

    // 0x1804eccb7: xor rbx, r10
    rbx = t243;

    // 0x1804eccc4: xor r14, rbx
    r14 = t244;

    // 0x1804eccd1: mov r11, r15
    r11 = v8546;

    // 0x1804eccd4: mov r13, r15
    r13 = v8546;

    // 0x1804eccd7: xor r11, rsi
    r11 = t245;

    // 0x1804eccda: imul r11, rsi
    r11 = t246;

    // 0x1804eccde: mov rdx, r11
    rdx = v8629;

    // 0x1804ecce1: shr rdx, 0x3c
    rdx = t247;

    // 0x1804ecce5: mov rbx, r11
    rbx = v8629;

    // 0x1804eccea: shr rbx, cl
    rbx = t248;

    // 0x1804ecced: mov ecx, edx
    rcx = t249;

    // 0x1804eccef: shr rbx, cl
    rbx = t250;

    // 0x1804eccf2: xor rbx, r11
    rbx = t251;

    // 0x1804eccf5: imul rbx, rsi
    rbx = t252;

    // 0x1804eccf9: xor rbx, r10
    rbx = t253;

    // 0x1804ecd06: xor rcx, rbx
    rcx = t254;

    // 0x1804ecd0f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6805;

    // 0x1804ecd1a: mov rdi, qword ptr [rbp - 8]
    rdi = v8026;

    // 0x1804ecd1e: add r11, rdi
    r11 = v8707;

    // 0x1804ecd2b: sub rbx, r11
    rbx = v8717;

    // 0x1804ecd39: or rcx, r14
    rcx = t255;

    // 0x1804ecd3c: sete sil
    rsi = t256;

    // 0x1804ecd4d: mov r15, r13
    r15 = v8620;

    // 0x1804ecd50: mov r12, r13
    r12 = v8620;

    // 0x1804ecd53: xor r15, r14
    r15 = t257;

    // 0x1804ecd56: imul r15, r14
    r15 = t258;

    // 0x1804ecd5a: mov rdx, r15
    rdx = v8773;

    // 0x1804ecd5d: shr rdx, 0x3c
    rdx = t259;

    // 0x1804ecd61: mov r13, r15
    r13 = v8773;

    // 0x1804ecd66: shr r13, cl
    r13 = t260;

    // 0x1804ecd69: mov ecx, edx
    rcx = t261;

    // 0x1804ecd6b: shr r13, cl
    r13 = t262;

    // 0x1804ecd6e: xor r13, r15
    r13 = t263;

    // 0x1804ecd71: imul r13, r14
    r13 = t264;

    // 0x1804ecd75: xor r13, r10
    r13 = t265;

    // 0x1804ecd8a: sete dl
    rdx = t266;

    // 0x1804ecd93: mov r13, rdx
    r13 = v8841;

    // 0x1804ecda0: mov r14, r12
    r14 = v8764;

    // 0x1804ecda3: xor r14, rsi
    r14 = t267;

    // 0x1804ecda6: imul r14, rsi
    r14 = t268;

    // 0x1804ecdaa: mov rdx, r14
    rdx = v8861;

    // 0x1804ecdad: shr rdx, 0x3c
    rdx = t269;

    // 0x1804ecdb1: mov r15, r14
    r15 = v8861;

    // 0x1804ecdb6: shr r15, cl
    r15 = t270;

    // 0x1804ecdb9: mov ecx, edx
    rcx = t271;

    // 0x1804ecdbb: shr r15, cl
    r15 = t272;

    // 0x1804ecdbe: xor r15, r14
    r15 = t273;

    // 0x1804ecdc1: imul r15, rsi
    r15 = t274;

    // 0x1804ecdc5: xor r15, r10
    r15 = t275;

    // 0x1804ecdc8: sub r15, rdi
    r15 = v8906;

    // 0x1804ecdcb: sub r15, r9
    r15 = v8913;

    // 0x1804ecdce: sub r15, r8
    r15 = v8921;

    // 0x1804ecdd1: sub r15, rbx
    r15 = v8929;

    // 0x1804ecdde: add rax, r15
    rax = t276;

    // 0x1804ecde1: add r11, qword ptr [rbp - 0xb8]
    r11 = v7621;

    // 0x1804ecde8: add r11, rbx
    r11 = v8955;

    // 0x1804ecdf5: add rcx, r11
    rcx = t277;

    // 0x1804ecdf8: mov rdi, r13
    rdi = v8848;

    // 0x1804ece03: add rcx, rax
    rcx = v8973;

    // 0x1804ece06: mov r12, rcx
    r12 = v8998;

    // 0x1804ece17: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7130;

    // 0x1804ece29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7634;

    // 0x1804ece2d: and rax, rcx
    rax = t278;

    // 0x1804ece30: mov r15d, ecx
    r15 = t279;

    // 0x1804ece33: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7346;

    // 0x1804ece48: mov r13, qword ptr [rbp - 0x40]
    r13 = v6875;

    // 0x1804ece4f: sub rdx, r15
    rdx = t280;

    // 0x1804ece52: sub rdx, rcx
    rdx = v9056;

    // 0x1804ece5f: add rsi, rdx
    rsi = t281;

    // 0x1804ece62: sub rax, rcx
    rax = v9029;

    // 0x1804ece65: add rcx, r15
    rcx = v9037;

    // 0x1804ece68: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7834;

    // 0x1804ece6c: or rdx, qword ptr [rbp - 0x38]
    rdx = v7523;

    // 0x1804ece78: add rcx, rsi
    rcx = v9090;

    // 0x1804ece7b: sub rax, rsi
    rax = v9082;

    // 0x1804ece7e: or rdi, qword ptr [rbp - 0x30]
    rdi = v8403;

    // 0x1804ece86: mov rdx, rdi
    rdx = v9138;

    // 0x1804ece89: or rdx, qword ptr [rbp - 0x18]
    rdx = v8727;

    // 0x1804ece91: or rdx, qword ptr [rbp - 0x28]
    rdx = v8215;

    // 0x1804ece99: add rax, rcx
    rax = v9122;

    // 0x1804ecea1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7701;

    // 0x1804ecea8: mov edx, edi
    rdx = t282;

    // 0x1804eceaa: and edx, 0x5f4a5e
    rdx = t283;

    // 0x1804eceb6: lea ecx, [rcx + rdx*2]
    rcx = t284;

    // 0x1804eceb9: add r8, qword ptr [rbp - 0x48]
    r8 = v6476;

    // 0x1804ecec1: lea ebx, [rdi - 0x20b5a2]
    rbx = t285;

    // 0x1804ececc: and ebx, edx
    rbx = t286;

    // 0x1804ecece: neg ecx
    rcx = t287;

    // 0x1804eced0: add ecx, edi
    rcx = t288;

    // 0x1804eced2: add ecx, 0xffdf4a5e
    rcx = t289;

    // 0x1804eced8: and ecx, edx
    rcx = t290;

    // 0x1804eceda: mov r9, rdi
    r9 = v9199;

    // 0x1804ecedd: shr r9, 0x18
    r9 = t291;

    // 0x1804ecee1: mov rsi, rdi
    rsi = v9199;

    // 0x1804ecee4: mov r14, rdi
    r14 = v9199;

    // 0x1804ecee7: shr rsi, 0x17
    rsi = t292;

    // 0x1804eceeb: and esi, 0xff984f67
    rsi = t293;

    // 0x1804ecefa: setb r8b
    r8 = t294;

    // 0x1804ecf02: seta dil
    rdi = t295;

    // 0x1804ecf06: lea r10d, [r8 + r9]
    r10 = t296;

    // 0x1804ecf0a: add r10d, 0xffcc27b3
    r10 = t297;

    // 0x1804ecf11: mov ebx, r10d
    rbx = t297;

    // 0x1804ecf14: and ebx, edx
    rbx = t298;

    // 0x1804ecf16: sub r10d, esi
    r10 = t299;

    // 0x1804ecf19: sub r10d, edi
    r10 = t300;

    // 0x1804ecf1c: and edx, r10d
    rdx = t301;

    // 0x1804ecf1f: shl r10, 0x18
    r10 = t302;

    // 0x1804ecf23: or rcx, r10
    rcx = t303;

    // 0x1804ecf26: lea r11d, [r8 + r9]
    r11 = t304;

    // 0x1804ecf2a: mov r10, r14
    r10 = v9302;

    // 0x1804ecf2d: mov r9, r14
    r9 = v9302;

    // 0x1804ecf30: shr r9, 0x30
    r9 = t305;

    // 0x1804ecf34: shr r10, 0x2f
    r10 = t306;

    // 0x1804ecf38: and r10d, 0x18c9f
    r10 = t307;

    // 0x1804ecf49: sete r14b
    r14 = t308;

    // 0x1804ecf4d: and r14d, r8d
    r14 = t309;

    // 0x1804ecf59: setb r8b
    r8 = t310;

    // 0x1804ecf5d: or r8d, r14d
    r8 = t311;

    // 0x1804ecf65: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7213;

    // 0x1804ecf73: seta r11b
    r11 = t312;

    // 0x1804ecf77: add esi, edi
    rsi = t313;

    // 0x1804ecf79: neg esi
    rsi = t314;

    // 0x1804ecf83: sete al
    rax = t315;

    // 0x1804ecf86: and eax, edi
    rax = t316;

    // 0x1804ecf88: or eax, r11d
    rax = t317;

    // 0x1804ecf8b: add eax, r10d
    rax = t318;

    // 0x1804ecf8e: add r8d, r9d
    r8 = t319;

    // 0x1804ecf91: sub r8d, eax
    r8 = t320;

    // 0x1804ecf9e: and rax, rcx
    rax = t321;

    // 0x1804ecfa1: add r8d, 0xffffc64f
    r8 = t322;

    // 0x1804ecfa8: shl r8, 0x30
    r8 = t323;

    // 0x1804ecfac: or rax, r8
    rax = t324;

    // 0x1804ecfca: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6326;

    // 0x1804ed002: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7662;

    // 0x1804ed006: imul r8, rcx
    r8 = t325;

    // 0x1804ed00a: lea r12, [rax + rcx]
    r12 = t326;

    // 0x1804ed015: add r8, rax
    r8 = t327;

    // 0x1804ed018: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6758;

    // 0x1804ed01f: xor rbx, rsi
    rbx = t328;

    // 0x1804ed022: add rbx, rax
    rbx = t329;

    // 0x1804ed02f: mov rax, qword ptr [rbp - 0x70]
    rax = v7675;

    // 0x1804ed033: imul r9, rax
    r9 = t330;

    // 0x1804ed037: sub rax, r15
    rax = t331;

    // 0x1804ed03e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7346;

    // 0x1804ed045: mov rcx, rdx
    rcx = v9786;

    // 0x1804ed050: add r15, rcx
    r15 = v9037;

    // 0x1804ed06e: mov rax, qword ptr [rbp - 0x78]
    rax = v7649;

    // 0x1804ed072: add r14, rax
    r14 = v9828;

    // 0x1804ed07c: sub rax, r15
    rax = t332;

    // 0x1804ed07f: add rax, rcx
    rax = t333;

    // 0x1804ed082: mov rcx, r9
    rcx = v9763;

    // 0x1804ed085: sub rcx, r15
    rcx = t334;

    // 0x1804ed088: mov r9, qword ptr [rbp - 0x10]
    r9 = v9100;

    // 0x1804ed097: sub rax, rcx
    rax = v9857;

    // 0x1804ed0a4: add r11, rax
    r11 = t335;

    // 0x1804ed0a7: mov r15, rdx
    r15 = v9786;

    // 0x1804ed0aa: mov r10, rdx
    r10 = v9786;

    // 0x1804ed0b1: sub r8, r10
    r8 = v9734;

    // 0x1804ed0bf: sub rbx, r10
    rbx = v9751;

    // 0x1804ed0c2: sub rbx, r8
    rbx = v9941;

    // 0x1804ed0c5: mov r8, qword ptr [rbp - 0x28]
    r8 = v8215;

    // 0x1804ed0f0: add rax, rdi
    rax = v9984;

    // 0x1804ed0fb: sub rdi, rax
    rdi = v9980;

    // 0x1804ed108: add rax, rdi
    rax = v10017;

    // 0x1804ed113: sub rdi, rax
    rdi = v10009;

    // 0x1804ed120: add rax, rdi
    rax = v10050;

    // 0x1804ed123: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8403;

    // 0x1804ed132: or rdx, r8
    rdx = v9957;

    // 0x1804ed135: or r8, qword ptr [rbp - 0x18]
    r8 = v8727;

    // 0x1804ed139: or r8, qword ptr [rbp - 0x38]
    r8 = v7523;

    // 0x1804ed13d: or r8, qword ptr [rbp - 0x20]
    r8 = v7834;

    // 0x1804ed141: or r8, qword ptr [rbp - 0x50]
    r8 = v9138;

    // 0x1804ed145: or rdx, r9
    rdx = v9875;

    // 0x1804ed148: or rdx, r15
    rdx = v9910;

    // 0x1804ed14b: mov rax, qword ptr [rbp - 0x98]
    rax = v6718;

    // 0x1804ed167: imul r12, rsi
    r12 = t336;

    // 0x1804ed16b: mov rax, qword ptr [rbp - 0x90]
    rax = v7701;

    // 0x1804ed172: lea r9, [r12 + rax]
    r9 = t337;

    // 0x1804ed17a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6773;

    // 0x1804ed181: lea rax, [rdx + rbx]
    rax = v10157;

    // 0x1804ed189: mov rax, qword ptr [rbp - 0x48]
    rax = v6476;

    // 0x1804ed18d: add rbx, rax
    rbx = t338;

    // 0x1804ed190: add rax, rsi
    rax = t339;

    // 0x1804ed197: sub rax, rbx
    rax = v10182;

    // 0x1804ed1a2: or r8, r15
    r8 = v9910;

    // 0x1804ed1a5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7636;

    // 0x1804ed1ac: mov r13, qword ptr [rbp - 0x100]
    r13 = v9636;

    // 0x1804ed1b3: sub rcx, r13
    rcx = t340;

    // 0x1804ed1ba: add rcx, r13
    rcx = v10226;

    // 0x1804ed1bd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7213;

    // 0x1804ed1c8: mov rax, qword ptr [rbp - 0xe0]
    rax = v9721;

    // 0x1804ed1cf: sub rax, r10
    rax = v10261;

    // 0x1804ed1d2: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9656;

    // 0x1804ed1e0: add rsi, r10
    rsi = v10273;

    // 0x1804ed1e3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9926;

    // 0x1804ed1ea: sub rax, rcx
    rax = v10263;

    // 0x1804ed1ed: add rsi, rcx
    rsi = v10281;

    // 0x1804ed1f0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9959;

    // 0x1804ed1f7: sub rax, rcx
    rax = v10291;

    // 0x1804ed1fa: add rsi, rcx
    rsi = v10299;

    // 0x1804ed1fd: mov rcx, rsi
    rcx = v10317;

    // 0x1804ed20d: mov rcx, qword ptr [rbp - 8]
    rcx = v9158;

    // 0x1804ed215: add rsi, rax
    rsi = v10329;

    // 0x1804ed21c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9805;

    // 0x1804ed223: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9877;

    // 0x1804ed22a: add rsi, r10
    rsi = v10362;

    // 0x1804ed22d: add r10, qword ptr [rbp - 0x70]
    r10 = v9790;

    // 0x1804ed231: mov rax, qword ptr [rbp - 0x80]
    rax = v9767;

    // 0x1804ed235: sub rax, r10
    rax = v10382;

    // 0x1804ed238: add rsi, r11
    rsi = v10366;

    // 0x1804ed23b: sub rax, r11
    rax = v10384;

    // 0x1804ed242: add rax, rsi
    rax = v10392;

    // 0x1804ed24c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7688;

    // 0x1804ed253: sub rsi, r13
    rsi = t341;

    // 0x1804ed25a: add rsi, r13
    rsi = v10226;

    // 0x1804ed286: imul r8, qword ptr [rbp - 0x90]
    r8 = t342;

    // 0x1804ed28e: add r8, r12
    r8 = t343;

    // 0x1804ed291: sub r8, rdx
    r8 = v10488;

    // 0x1804ed294: sub r9, rdx
    r9 = v10151;

    // 0x1804ed297: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10062;

    // 0x1804ed29e: sub rdi, r13
    rdi = v10042;

    // 0x1804ed2ab: add rax, rdi
    rax = v10522;

    // 0x1804ed2ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v8727;

    // 0x1804ed2b6: sub rdi, rax
    rdi = v10514;

    // 0x1804ed2c3: add r10, rdi
    r10 = v10546;

    // 0x1804ed2ca: sub r9, r8
    r9 = v10504;

    // 0x1804ed2cd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8848;

    // 0x1804ed2d9: or rcx, r11
    rcx = v10532;

    // 0x1804ed2dc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10128;

    // 0x1804ed2e3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9224;

    // 0x1804ed2e7: sub rdi, rdx
    rdi = v10587;

    // 0x1804ed2ee: add rdx, rsi
    rdx = v10474;

    // 0x1804ed2f1: add rdx, rdi
    rdx = v10601;

    // 0x1804ed2f4: mov r12, r15
    r12 = v10248;

    // 0x1804ed2fe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10159;

    // 0x1804ed302: add rdx, r8
    rdx = v10630;

    // 0x1804ed305: add r9, rdx
    r9 = v10632;

    // 0x1804ed30f: add rbx, rsi
    rbx = v10474;

    // 0x1804ed312: add rbx, qword ptr [rbp - 0x48]
    rbx = v10659;

    // 0x1804ed32b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7714;

    // 0x1804ed332: sub rdx, rdi
    rdx = t344;

    // 0x1804ed33f: add rsi, rdx
    rsi = t345;

    // 0x1804ed346: add rsi, rdi
    rsi = v10695;

    // 0x1804ed350: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7145;

    // 0x1804ed357: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7621;

    // 0x1804ed35e: lea rcx, [r8 + rsi]
    rcx = t346;

    // 0x1804ed36c: sub rdx, rcx
    rdx = t347;

    // 0x1804ed374: add rsi, rdx
    rsi = v10738;

    // 0x1804ed377: mov rdi, rsi
    rdi = v10758;

    // 0x1804ed38b: add rdx, rcx
    rdx = v10742;

    // 0x1804ed398: add rcx, rdx
    rcx = t348;

    // 0x1804ed39b: add rcx, rsi
    rcx = v10792;

    // 0x1804ed3d6: add rdx, r8
    rdx = t349;

    // 0x1804ed3d9: add rdx, rcx
    rdx = v10848;

    // 0x1804ed3e3: add r14, qword ptr [rbp - 0x78]
    r14 = v9830;

    // 0x1804ed3e7: add r14, qword ptr [rbp - 0x68]
    r14 = v10875;

    // 0x1804ed3eb: add r14, r13
    r14 = v10883;

    // 0x1804ed3ee: add r14, rax
    r14 = v10891;

    // 0x1804ed3f1: add r14, r10
    r14 = v10899;

    // 0x1804ed401: add rax, qword ptr [rbp - 0x110]
    rax = t350;

    // 0x1804ed40f: pop rbp
    rbp = v6265;

    // 0x1803c6782: mov rsp, r12
    rsp = v10617;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9187;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10240;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10343;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10412;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10445;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10609;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10640;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10667;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10719;

    // 0x1801dc595: mov rsi, r9
    rsi = v10987;

    // 0x1801dc598: mov rdi, r8
    rdi = v10965;

    // 0x1801dc59b: mov rbx, rcx
    rbx = v10973;

    // 0x1801dc5a8: mov r9, rdi
    r9 = v11119;

    // 0x1801dc5ab: imul r9, r8
    r9 = t351;

    // 0x1801dc5af: mov rax, r9
    rax = v11127;

    // 0x1801dc5b2: shr rax, 0x20
    rax = t352;

    // 0x1801dc5b6: mov rcx, r9
    rcx = v11127;

    // 0x1801dc5b9: shr rcx, 0x3c
    rcx = t353;

    // 0x1801dc5bd: shr rax, cl
    rax = t354;

    // 0x1801dc5c0: mov r10, qword ptr [rsp + 0x80]
    r10 = v8299;

    // 0x1801dc5c8: xor rax, r9
    rax = t355;

    // 0x1801dc5cb: imul rax, r8
    rax = t356;

    // 0x1801dc5cf: xor rax, rdi
    rax = t357;

    // 0x1801dc5d6: imul ecx, eax, 0x5f
    rcx = t358;

    // 0x1801dc5d9: xor cl, 0x42
    rcx = t359;

    // 0x1801dc65d: pop rbx
    rbx = v10993;

    // 0x1801dc65e: pop rdi
    rdi = v10959;

    // 0x1801dc65f: pop rsi
    rsi = v11001;

    // 0x1801dc660: pop r12
    r12 = v10995;

    // 0x1801dc662: pop r14
    r14 = v10985;

    // 0x1801dc664: pop r15
    r15 = v10981;

    // 0x180390143: pop rax
    rax = v11169;

    // 0x18039025e: pop rbx
    rbx = v11254;

    // 0x18039025f: pop rax
    rax = v11337;

    // 0x1803901b4: pop rax
    rax = v11464;

    // 0x1801d3da7: mov rax, qword ptr [r12]
    rax = v11891;

    // 0x1805ef327: mov rbp, rsp
    rbp = v11984;

    // 0x1805ef331: mov r10, qword ptr [r12 + 8]
    r10 = v11257;

    // 0x1805ef336: mov r14, qword ptr [r12 + 0x198]
    r14 = v11945;

    // 0x1805ef36f: mov rdi, rsi
    rdi = v12050;

    // 0x1805ef372: mov rcx, qword ptr [r12 + 0x138]
    rcx = v11005;

    // 0x1805ef39c: mov r15, rdi
    r15 = v12052;

    // 0x1805ef3a3: add rsi, rax
    rsi = v12067;

    // 0x1805ef3bb: mov r9, r10
    r9 = v12006;

    // 0x1805ef3be: xor r9, r8
    r9 = t360;

    // 0x1805ef3c1: imul r9, r8
    r9 = t361;

    // 0x1805ef3c5: mov rax, r9
    rax = v12148;

    // 0x1805ef3c8: shr rax, 0x3c
    rax = t362;

    // 0x1805ef3cc: mov rdx, r9
    rdx = v12148;

    // 0x1805ef3d2: shr rdx, cl
    rdx = t363;

    // 0x1805ef3d5: mov ecx, eax
    rcx = t364;

    // 0x1805ef3d7: shr rdx, cl
    rdx = t365;

    // 0x1805ef3da: xor rdx, r9
    rdx = t366;

    // 0x1805ef3dd: imul rdx, r8
    rdx = t367;

    // 0x1805ef3e1: mov rdi, rdx
    rdi = v12189;

    // 0x1805ef3ee: mov r9, r10
    r9 = v12006;

    // 0x1805ef3f1: mov rdx, r10
    rdx = v12006;

    // 0x1805ef3f4: xor r9, r8
    r9 = t368;

    // 0x1805ef3f7: imul r9, r8
    r9 = t369;

    // 0x1805ef3fb: mov rax, r9
    rax = v12208;

    // 0x1805ef3fe: shr rax, 0x3c
    rax = t370;

    // 0x1805ef402: mov r10, r9
    r10 = v12208;

    // 0x1805ef408: shr r10, cl
    r10 = t371;

    // 0x1805ef40b: mov ecx, eax
    rcx = t372;

    // 0x1805ef40d: shr r10, cl
    r10 = t373;

    // 0x1805ef410: xor r10, r9
    r10 = t374;

    // 0x1805ef413: imul r10, r8
    r10 = t375;

    // 0x1805ef417: xor r10, rdi
    r10 = t376;

    // 0x1805ef424: xor rax, r10
    rax = t377;

    // 0x1805ef427: mov r11, rax
    r11 = v12262;

    // 0x1805ef43b: mov r9, rdx
    r9 = v12199;

    // 0x1805ef442: xor r9, r8
    r9 = t378;

    // 0x1805ef445: imul r9, r8
    r9 = t379;

    // 0x1805ef449: mov rax, r9
    rax = v12304;

    // 0x1805ef44c: shr rax, 0x3c
    rax = t380;

    // 0x1805ef450: mov r10, r9
    r10 = v12304;

    // 0x1805ef456: shr r10, cl
    r10 = t381;

    // 0x1805ef459: mov ecx, eax
    rcx = t382;

    // 0x1805ef45b: shr r10, cl
    r10 = t383;

    // 0x1805ef45e: xor r10, r9
    r10 = t384;

    // 0x1805ef461: imul r10, r8
    r10 = t385;

    // 0x1805ef465: xor r10, rdi
    r10 = t386;

    // 0x1805ef476: xor rax, r10
    rax = t387;

    // 0x1805ef482: or rax, r11
    rax = t388;

    // 0x1805ef485: sete bl
    rbx = t389;

    // 0x1805ef492: mov r9, rdx
    r9 = v12199;

    // 0x1805ef495: xor r9, r8
    r9 = t390;

    // 0x1805ef498: imul r9, r8
    r9 = t391;

    // 0x1805ef49c: mov rax, r9
    rax = v12414;

    // 0x1805ef49f: shr rax, 0x3c
    rax = t392;

    // 0x1805ef4a3: mov r10, r9
    r10 = v12414;

    // 0x1805ef4a9: shr r10, cl
    r10 = t393;

    // 0x1805ef4ac: mov ecx, eax
    rcx = t394;

    // 0x1805ef4ae: shr r10, cl
    r10 = t395;

    // 0x1805ef4b1: xor r10, r9
    r10 = t396;

    // 0x1805ef4b4: imul r10, r8
    r10 = t397;

    // 0x1805ef4b8: xor r10, rdi
    r10 = t398;

    // 0x1805ef4c5: xor rax, r10
    rax = t399;

    // 0x1805ef4d4: sete cl
    rcx = t400;

    // 0x1805ef4d7: and ecx, ebx
    rcx = t401;

    // 0x1805ef4ea: imul rax, rcx
    rax = t402;

    // 0x1805ef4ee: add rax, qword ptr [r12 + 0x50]
    rax = t403;

    // 0x1805ef4fa: mov rax, qword ptr [r12]
    rax = v11924;

    // 0x1805ef505: mov rax, qword ptr [r12 + 0x78]
    rax = v11202;

    // 0x1805ef50e: mov rax, qword ptr [r12 + 0x80]
    rax = v11195;

    // 0x1805ef51d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v11612;

    // 0x1805ef52c: mov rax, qword ptr [r12 + 0x120]
    rax = v11260;

    // 0x1805ef53b: mov rax, qword ptr [r12 + 0x170]
    rax = v11625;

    // 0x1805ef551: mov r11, qword ptr [rax + rsi]
    r11 = v11217;

    // 0x1805ef56a: mov rcx, rdi
    rcx = v12636;

    // 0x1805ef587: add rax, rsi
    rax = v12670;

    // 0x1805ef5a3: mov rsi, r8
    rsi = v12573;

    // 0x1805ef5d0: mov rbx, r11
    rbx = v12614;

    // 0x1805ef5d3: xor rbx, r10
    rbx = v12740;

    // 0x1805ef5da: mov rax, rbx
    rax = v12751;

    // 0x1805ef5e1: mov r14, rbx
    r14 = v12751;

    // 0x1805ef600: mov rbx, r11
    rbx = v12614;

    // 0x1805ef603: xor rbx, r10
    rbx = v12795;

    // 0x1805ef60a: mov rax, rbx
    rax = v12806;

    // 0x1805ef611: mov r15, rbx
    r15 = v12806;

    // 0x1805ef647: mov rbx, r11
    rbx = v12614;

    // 0x1805ef64a: xor rbx, r10
    rbx = v12877;

    // 0x1805ef651: mov rax, rbx
    rax = v12888;

    // 0x1805ef658: mov r15, rbx
    r15 = v12888;

    // 0x1805ef686: or rax, rdx
    rax = v12859;

    // 0x1805ef696: mov r15, r11
    r15 = v12614;

    // 0x1805ef699: xor r15, r10
    r15 = v12975;

    // 0x1805ef6a0: mov rax, r15
    rax = v12986;

    // 0x1805ef6ab: mov r12, r15
    r12 = v12986;

    // 0x1805ef6e1: imul r8, rax
    r8 = v12732;

    // 0x1805ef6e5: mov rbx, rax
    rbx = v13072;

    // 0x1805ef6ec: mov rax, rdi
    rax = v12636;

    // 0x1805ef6ef: mov r15, r9
    r15 = v12701;

    // 0x1805ef6f5: mov rcx, rax
    rcx = v13100;

    // 0x1805ef6fe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12052;

    // 0x1805ef706: mov r9, qword ptr [rbp - 0x18]
    r9 = v12199;

    // 0x1805ef718: mov r10, qword ptr [rbp - 0x38]
    r10 = v12008;

    // 0x1805ef72f: imul rsi, rbx
    rsi = v13166;

    // 0x1805ef73d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12586;

    // 0x1805ef755: imul rax, qword ptr [rbp - 0x40]
    rax = t404;

    // 0x1805ef761: sub rax, rdi
    rax = t405;

    // 0x1805ef777: mov r8, r12
    r8 = v13247;

    // 0x1805ef77a: xor r8, rax
    r8 = v13249;

    // 0x1805ef781: mov rsi, r8
    rsi = v13260;

    // 0x1805ef793: mov r10, r8
    r10 = v13260;

    // 0x1805ef7a7: mov rbx, r10
    rbx = v13317;

    // 0x1805ef7b4: mov r8, r12
    r8 = v13247;

    // 0x1805ef7b7: xor r8, rax
    r8 = v13323;

    // 0x1805ef7be: mov rsi, r8
    rsi = v13334;

    // 0x1805ef7c5: mov r10, r8
    r10 = v13334;

    // 0x1805ef7dc: mov rdx, rbx
    rdx = v13321;

    // 0x1805ef7f6: mov r10, r12
    r10 = v13247;

    // 0x1805ef7f9: xor r10, r8
    r10 = v13396;

    // 0x1805ef800: mov rsi, r10
    rsi = v13407;

    // 0x1805ef807: mov rbx, r10
    rbx = v13407;

    // 0x1805ef865: mov r8, r12
    r8 = v13247;

    // 0x1805ef868: xor r8, rax
    r8 = v13533;

    // 0x1805ef86f: mov rsi, r8
    rsi = v13544;

    // 0x1805ef876: mov r10, r8
    r10 = v13544;

    // 0x1805ef8a4: mov rdx, rax
    rdx = v13609;

    // 0x1805ef8b5: mov r10, qword ptr [rbp - 0x18]
    r10 = v12199;

    // 0x1805ef8b9: xor r10, rax
    r10 = t406;

    // 0x1805ef8bc: imul r10, rax
    r10 = t407;

    // 0x1805ef8c0: mov rsi, r10
    rsi = v13640;

    // 0x1805ef8c3: shr rsi, 0x3c
    rsi = t408;

    // 0x1805ef8c7: mov r8, r10
    r8 = v13640;

    // 0x1805ef8cd: shr r8, cl
    r8 = t409;

    // 0x1805ef8d0: mov ecx, esi
    rcx = t410;

    // 0x1805ef8d2: shr r8, cl
    r8 = t411;

    // 0x1805ef8d9: add r9, r15
    r9 = v13509;

    // 0x1805ef8e0: xor r8, r10
    r8 = t412;

    // 0x1805ef8e3: imul r8, rax
    r8 = t413;

    // 0x1805ef8e7: xor r8, qword ptr [rbp - 0x28]
    r8 = t414;

    // 0x1805ef8f5: xor r11, rax
    r11 = v13715;

    // 0x1805ef8fc: mov rsi, r11
    rsi = v13724;

    // 0x1805ef903: mov rdi, r11
    rdi = v13724;

    // 0x1805ef91b: add rsi, r8
    rsi = t415;

    // 0x1805ef928: imul rsi, qword ptr [rbp - 0x98]
    rsi = t416;

    // 0x1805ef930: sub rdi, rsi
    rdi = t417;

    // 0x1805ef93d: add r15, rdi
    r15 = t418;

    // 0x1805ef940: imul r15, qword ptr [rbp - 0x68]
    r15 = v13799;

    // 0x1805ef94f: mov r13, r12
    r13 = v13247;

    // 0x1805ef952: mov rax, r12
    rax = v13247;

    // 0x1805ef955: xor rax, r8
    rax = v13811;

    // 0x1805ef95c: mov rdx, rax
    rdx = v13824;

    // 0x1805ef963: mov rdi, rax
    rdi = v13824;

    // 0x1805ef975: add r15, rsi
    r15 = t419;

    // 0x1805ef982: mov r10, r12
    r10 = v13247;

    // 0x1805ef985: xor r10, r9
    r10 = v13867;

    // 0x1805ef98c: mov rdx, r10
    rdx = v13878;

    // 0x1805ef993: mov rsi, r10
    rsi = v13878;

    // 0x1805ef9bc: mov r8, r12
    r8 = v13247;

    // 0x1805ef9bf: xor r8, rax
    r8 = v13940;

    // 0x1805ef9c6: mov rdx, r8
    rdx = v13951;

    // 0x1805ef9cd: mov r9, r8
    r9 = v13951;

    // 0x1805ef9ff: mov r12, qword ptr [rbp - 0x48]
    r12 = v12052;

    // 0x1805efa03: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13678;

    // 0x1805efa1f: sub rdi, r15
    rdi = t420;

    // 0x1805efa2d: mov r11, rdi
    r11 = v14071;

    // 0x1805efa40: mov r8, r13
    r8 = v13813;

    // 0x1805efa43: xor r8, rdi
    r8 = v14086;

    // 0x1805efa4a: mov rdx, r8
    rdx = v14097;

    // 0x1805efa51: mov r9, r8
    r9 = v14097;

    // 0x1805efa5c: shr r9, cl
    r9 = v14114;

    // 0x1805efa69: mov rbx, r12
    rbx = v14020;

    // 0x1805efa89: mov r10, rcx
    r10 = v14173;

    // 0x1805efa9d: mov rdi, r13
    rdi = v13813;

    // 0x1805efaa0: xor rdi, rax
    rdi = v14193;

    // 0x1805efaa7: mov rdx, rdi
    rdx = v14204;

    // 0x1805efaae: mov r8, rdi
    r8 = v14204;

    // 0x1805efad0: mov rax, r8
    rax = v14250;

    // 0x1805efad3: sub rax, r15
    rax = t421;

    // 0x1805efad6: sub rax, r11
    rax = v14270;

    // 0x1805efad9: mov r14, r11
    r14 = v14075;

    // 0x1805efaed: add rcx, rax
    rcx = t422;

    // 0x1805efaf0: mov r11, rcx
    r11 = v14301;

    // 0x1805efafd: mov rdi, r13
    rdi = v13813;

    // 0x1805efb00: xor rdi, rax
    rdi = v14311;

    // 0x1805efb07: mov rdx, rdi
    rdx = v14322;

    // 0x1805efb0e: mov rsi, rdi
    rsi = v14322;

    // 0x1805efb2d: mov rdi, r13
    rdi = v13813;

    // 0x1805efb30: xor rdi, rax
    rdi = v14366;

    // 0x1805efb37: mov rdx, rdi
    rdx = v14377;

    // 0x1805efb3e: mov r8, rdi
    r8 = v14377;

    // 0x1805efb6d: mov r8, r13
    r8 = v13813;

    // 0x1805efb70: xor r8, rdi
    r8 = v14437;

    // 0x1805efb77: mov rdx, r8
    rdx = v14448;

    // 0x1805efb7e: mov r9, r8
    r9 = v14448;

    // 0x1805efbbe: mov r8, r13
    r8 = v13813;

    // 0x1805efbc5: xor r8, rdi
    r8 = v14532;

    // 0x1805efbcc: mov rdx, r8
    rdx = v14554;

    // 0x1805efbd3: mov r9, r8
    r9 = v14554;

    // 0x1805efc07: mov r9, rcx
    r9 = v14628;

    // 0x1805efc18: mov rdi, r13
    rdi = v13813;

    // 0x1805efc1b: xor rdi, rax
    rdi = v14648;

    // 0x1805efc22: mov rdx, rdi
    rdx = v14659;

    // 0x1805efc29: mov r8, rdi
    r8 = v14659;

    // 0x1805efc48: mov rax, r8
    rax = v14703;

    // 0x1805efc4b: sub rax, r15
    rax = t423;

    // 0x1805efc4e: sub rax, r14
    rax = v14723;

    // 0x1805efc51: sub rax, r11
    rax = v14731;

    // 0x1805efc5e: add rbx, rax
    rbx = t424;

    // 0x1805efc81: mov rdi, r8
    rdi = v14761;

    // 0x1805efc84: xor rdi, rsi
    rdi = v14765;

    // 0x1805efc8b: mov rdx, rdi
    rdx = v14776;

    // 0x1805efc92: mov rax, rdi
    rax = v14776;

    // 0x1805efcb1: mov rdi, r8
    rdi = v14761;

    // 0x1805efcb4: xor rdi, rsi
    rdi = v14820;

    // 0x1805efcbb: mov rdx, rdi
    rdx = v14831;

    // 0x1805efcc2: mov r13, rdi
    r13 = v14831;

    // 0x1805efce7: mov rsi, rcx
    rsi = v14884;

    // 0x1805efcfb: mov rdi, r8
    rdi = v14761;

    // 0x1805efcfe: xor rdi, rax
    rdi = v14904;

    // 0x1805efd05: mov rdx, rdi
    rdx = v14915;

    // 0x1805efd0c: mov r10, rdi
    r10 = v14915;

    // 0x1805efd3c: mov rax, rsi
    rax = v14891;

    // 0x1805efd50: mov rdx, r8
    rdx = v14761;

    // 0x1805efd53: xor rdx, rax
    rdx = v15001;

    // 0x1805efd5a: mov rsi, rdx
    rsi = v15012;

    // 0x1805efd61: mov r10, rdx
    r10 = v15012;

    // 0x1805efd6c: shr r10, cl
    r10 = v15029;

    // 0x1805efd76: mov r11, qword ptr [rbp - 0x48]
    r11 = v12052;

    // 0x1805efd9e: xor r8, rsi
    r8 = v15090;

    // 0x1805efda5: mov rdx, r8
    rdx = v15099;

    // 0x1805efdac: mov r14, r8
    r14 = v15099;

    // 0x1805efdd9: mov rcx, r14
    rcx = v15163;

    // 0x1805efddc: sub rcx, r15
    rcx = t425;

    // 0x1805efddf: mov r8, qword ptr [rbp - 0xc0]
    r8 = v14075;

    // 0x1805efde6: sub rcx, r8
    rcx = v15183;

    // 0x1805efde9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v14508;

    // 0x1805efdf0: sub rcx, rsi
    rcx = v15193;

    // 0x1805efdf3: sub rcx, rbx
    rcx = v15203;

    // 0x1805efe00: add r14, rcx
    r14 = t426;

    // 0x1805efe03: mov r13, qword ptr [rbp - 0x30]
    r13 = v13609;

    // 0x1805efe14: mov rdi, qword ptr [rbp - 0x58]
    rdi = v13813;

    // 0x1805efe18: xor rdi, r11
    rdi = v15238;

    // 0x1805efe1f: mov rdx, rdi
    rdx = v15249;

    // 0x1805efe26: mov r10, rdi
    r10 = v15249;

    // 0x1805efe46: sub r10, r15
    r10 = t427;

    // 0x1805efe49: sub r10, r8
    r10 = v15304;

    // 0x1805efe4c: sub r10, rsi
    r10 = v15312;

    // 0x1805efe4f: sub r10, rbx
    r10 = v15320;

    // 0x1805efe52: sub r10, r14
    r10 = v15328;

    // 0x1805efe5f: add rcx, r10
    rcx = t428;

    // 0x1805efe62: add r15, qword ptr [rbp - 0xa0]
    r15 = t429;

    // 0x1805efe69: add r15, r8
    r15 = v15354;

    // 0x1805efe6c: add r15, rsi
    r15 = v15362;

    // 0x1805efe6f: add r15, rbx
    r15 = v15370;

    // 0x1805efe72: add r15, r14
    r15 = v15378;

    // 0x1805efe79: mov r14, r13
    r14 = v15231;

    // 0x1805efe80: add r15, rcx
    r15 = v15386;

    // 0x1805efe92: add rsi, qword ptr [rbp - 0x18]
    rsi = v12199;

    // 0x1805efea8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14024;

    // 0x1805efebe: mov r8, rdi
    r8 = v15451;

    // 0x1805efec1: xor r8, rax
    r8 = v15455;

    // 0x1805efec8: mov rdx, r8
    rdx = v15466;

    // 0x1805efecf: mov r9, r8
    r9 = v15466;

    // 0x1805efeea: mov rbx, rdi
    rbx = v15451;

    // 0x1805efeed: xor rbx, r10
    rbx = v15506;

    // 0x1805efef4: mov rdx, rbx
    rdx = v15517;

    // 0x1805efefb: mov r8, rbx
    r8 = v15517;

    // 0x1805eff24: mov r10, rdi
    r10 = v15451;

    // 0x1805eff27: xor r10, rax
    r10 = v15574;

    // 0x1805eff2e: mov rdx, r10
    rdx = v15585;

    // 0x1805eff35: mov rbx, r10
    rbx = v15585;

    // 0x1805eff7d: xor rdi, r9
    rdi = v15677;

    // 0x1805eff84: mov rdx, rdi
    rdx = v15686;

    // 0x1805eff8b: mov r10, rdi
    r10 = v15686;

    // 0x1805effbb: or rax, rdx
    rax = v15763;

    // 0x1805effbe: imul rax, rsi
    rax = v15425;

    // 0x1805effca: mov rcx, rsi
    rcx = v15776;

    // 0x1805effcd: sub rcx, rax
    rcx = t430;

    // 0x1805effd0: add rax, qword ptr [rbp - 0x78]
    rax = v15772;

    // 0x1805effd8: add rcx, rax
    rcx = v15801;

    // 0x1805effdb: mov rax, qword ptr [rbp - 0x38]
    rax = v12008;

    // 0x1805effeb: mov r8, qword ptr [rbp - 0x80]
    r8 = v12688;

    // 0x1805f0006: add rax, r8
    rax = v15847;

    // 0x1805f0009: mov rdi, rax
    rdi = v15849;

    // 0x1805f000c: sub rax, rdx
    rax = v15849;

    // 0x1805f0019: mov rdx, r8
    rdx = v15827;

    // 0x1805f0022: mov rsi, r8
    rsi = v15827;

    // 0x1805f0050: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13050;

    // 0x1805f0057: or rdx, qword ptr [rbp - 0x108]
    rdx = v12859;

    // 0x1805f005e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12547;

    // 0x1805f0067: or rdx, qword ptr [rbp - 0x110]
    rdx = v12941;

    // 0x1805f0071: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12468;

    // 0x1805f0078: or rdx, qword ptr [rbp - 0x120]
    rdx = t431;

    // 0x1805f007f: or rdx, qword ptr [rbp - 0x128]
    rdx = t432;

    // 0x1805f0090: lea r8, [rdx + r15 + 0x207d2]
    r8 = t433;

    // 0x1805f009c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11887;

    // 0x1805f00ad: setne r14b
    r14 = t434;

    // 0x1805f00b8: or r14, qword ptr [rbp - 0x28]
    r14 = v14058;

    // 0x1805f00c0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v13220;

    // 0x1805f00c7: mov r12, r10
    r12 = v16092;

    // 0x1805f00ca: shr r12, 0x25
    r12 = t435;

    // 0x1805f00ce: lea rbx, [r10 + 2]
    rbx = t436;

    // 0x1805f00d2: and rbx, r9
    rbx = t437;

    // 0x1805f00d9: mov r15d, r12d
    r15 = t438;

    // 0x1805f00dc: adc r15d, 0
    r15 = t439;

    // 0x1805f00e0: shl r15, 0x25
    r15 = t440;

    // 0x1805f00ee: mov r8, qword ptr [rbp - 0x58]
    r8 = v13813;

    // 0x1805f00f2: mov rax, r8
    rax = v16141;

    // 0x1805f00f5: xor rax, r11
    rax = v16139;

    // 0x1805f00fc: mov rdi, rax
    rdi = v16152;

    // 0x1805f0103: mov rdx, rax
    rdx = v16152;

    // 0x1805f0111: or r15, rbx
    r15 = t441;

    // 0x1805f011e: xor r8, rbx
    r8 = v16192;

    // 0x1805f0125: mov r9, r8
    r9 = v16201;

    // 0x1805f012c: mov rdi, r8
    rdi = v16201;

    // 0x1805f0166: mov r8, rbx
    r8 = v16274;

    // 0x1805f0176: add r10, rbx
    r10 = t442;

    // 0x1805f0179: and r10, rax
    r10 = t443;

    // 0x1805f0186: mov rdi, r15
    rdi = v16185;

    // 0x1805f0189: imul rdi, rdx
    rdi = t444;

    // 0x1805f018d: lea rcx, [r14 + rsi]
    rcx = v15962;

    // 0x1805f0191: sub rdi, rcx
    rdi = t445;

    // 0x1805f0194: mov r13, qword ptr [rbp - 0xd8]
    r13 = v14173;

    // 0x1805f019f: add rcx, rdi
    rcx = v16316;

    // 0x1805f01a9: adc ebx, r12d
    rbx = t446;

    // 0x1805f01ac: shl rbx, 0x25
    rbx = t447;

    // 0x1805f01b0: or rbx, r10
    rbx = t448;

    // 0x1805f01b3: add rdi, r14
    rdi = v16088;

    // 0x1805f01b6: imul rdx, rbx
    rdx = t449;

    // 0x1805f01ba: sub rdx, rdi
    rdx = v16386;

    // 0x1805f01bd: sub rdx, rsi
    rdx = t450;

    // 0x1805f01c0: mov rax, qword ptr [rbp - 0x78]
    rax = v13484;

    // 0x1805f01c7: sub rax, rdi
    rax = v16408;

    // 0x1805f01cf: add rcx, rdx
    rcx = v16332;

    // 0x1805f01d2: sub rax, rdx
    rax = v16416;

    // 0x1805f01d5: mov rdx, rax
    rdx = v16436;

    // 0x1805f01d8: add rax, qword ptr [rbp - 0x10]
    rax = v16436;

    // 0x1805f01dc: mov r11, qword ptr [rbp - 0xc8]
    r11 = v15134;

    // 0x1805f01e7: add rcx, rdx
    rcx = v16428;

    // 0x1805f01ea: sub rax, rdx
    rax = v16446;

    // 0x1805f01f2: add rax, rcx
    rax = v16460;

    // 0x1805f01f5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11887;

    // 0x1805f020b: mov r9, qword ptr [rbp - 0x88]
    r9 = v12560;

    // 0x1805f0212: sub rdx, r9
    rdx = v16503;

    // 0x1805f022c: mov r12, qword ptr [rbp - 0x98]
    r12 = v12491;

    // 0x1805f0233: imul rdx, r12
    rdx = t451;

    // 0x1805f0237: or r12, qword ptr [rbp - 0x68]
    r12 = t452;

    // 0x1805f023b: imul r12, rcx
    r12 = t453;

    // 0x1805f023f: lea r14, [r12 + r9]
    r14 = v16545;

    // 0x1805f025b: imul r15, rcx
    r15 = t454;

    // 0x1805f025f: imul rbx, rcx
    rbx = t455;

    // 0x1805f026d: mov rax, qword ptr [rbp - 0x28]
    rax = v14058;

    // 0x1805f027f: add rsi, r10
    rsi = v16575;

    // 0x1805f0289: mov rcx, r13
    rcx = v16326;

    // 0x1805f0290: or rcx, rax
    rcx = v16569;

    // 0x1805f0293: mov r8, qword ptr [rbp - 0x40]
    r8 = v12599;

    // 0x1805f0297: sub r15, r8
    r15 = t456;

    // 0x1805f029e: lea r13, [r15 + r8]
    r13 = v16606;

    // 0x1805f02ac: imul r8, rdi
    r8 = t457;

    // 0x1805f02b0: sub r8, r15
    r8 = v16624;

    // 0x1805f02b3: mov rax, qword ptr [rbp - 0x30]
    rax = v15231;

    // 0x1805f02b7: mov rdi, rax
    rdi = v16636;

    // 0x1805f02ba: or rdi, r11
    rdi = v16454;

    // 0x1805f02bd: sub rbx, r13
    rbx = t458;

    // 0x1805f02c0: mov r15, qword ptr [rbp - 0x50]
    r15 = v14628;

    // 0x1805f02c8: sub r8, rbx
    r8 = v16628;

    // 0x1805f02d3: or rdi, r15
    rdi = v16655;

    // 0x1805f02d6: or rdi, rcx
    rdi = v16599;

    // 0x1805f02d9: or rcx, r15
    rcx = v16655;

    // 0x1805f02e6: mov r15, qword ptr [rbp - 0x58]
    r15 = v13813;

    // 0x1805f02ee: sub r8, r14
    r8 = t459;

    // 0x1805f02f5: add r12, r8
    r12 = v16545;

    // 0x1805f02f8: sub r9, r12
    r9 = t460;

    // 0x1805f02fb: mov r12, r11
    r12 = v16454;

    // 0x1805f0302: sub r15, r14
    r15 = t459;

    // 0x1805f0305: sub r15, r9
    r15 = v16747;

    // 0x1805f0308: sub r15, r8
    r15 = v16755;

    // 0x1805f030b: add r8, r14
    r8 = v16549;

    // 0x1805f030e: add r8, r9
    r8 = v16771;

    // 0x1805f0315: add r8, r15
    r8 = v16779;

    // 0x1805f0318: mov r11, qword ptr [rbp - 0x60]
    r11 = v11887;

    // 0x1805f0331: mov r9, qword ptr [rbp - 0x90]
    r9 = v12586;

    // 0x1805f0338: mov r15, qword ptr [rbp - 0x130]
    r15 = v12573;

    // 0x1805f033f: sub r9, r15
    r9 = t461;

    // 0x1805f0342: sub r9, r8
    r9 = t462;

    // 0x1805f0345: mov r14, r9
    r14 = v16833;

    // 0x1805f0352: add r9, r14
    r9 = t463;

    // 0x1805f0355: mov rax, qword ptr [rbp - 0x18]
    rax = v16063;

    // 0x1805f0359: or rax, rdi
    rax = v16691;

    // 0x1805f0370: add r9, rax
    r9 = v16876;

    // 0x1805f037a: mov r8, qword ptr [rbp - 0x140]
    r8 = v12054;

    // 0x1805f0381: mov rax, qword ptr [rbp - 0x80]
    rax = v12688;

    // 0x1805f0385: sub r8, rax
    r8 = v16903;

    // 0x1805f038c: add r8, rax
    r8 = v16905;

    // 0x1805f0396: add r13, rbx
    r13 = v16620;

    // 0x1805f0399: mov rax, qword ptr [rbp - 0x40]
    rax = v16669;

    // 0x1805f039d: add rax, r13
    rax = v16938;

    // 0x1805f03c7: sub r10, rsi
    r10 = v16571;

    // 0x1805f03ca: add rdi, r10
    rdi = v16975;

    // 0x1805f03d2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v12534;

    // 0x1805f03d9: sub r10, rdi
    r10 = v16983;

    // 0x1805f03ec: add rax, r9
    rax = v17003;

    // 0x1805f03ef: add rax, rsi
    rax = v17031;

    // 0x1805f03f2: add rax, rdi
    rax = v17039;

    // 0x1805f0402: mov rdi, r12
    rdi = v16741;

    // 0x1805f0409: add rsi, r8
    rsi = v17057;

    // 0x1805f040c: mov r12, r11
    r12 = v16799;

    // 0x1805f044c: add rax, rdx
    rax = t464;

    // 0x1805f044f: imul rax, qword ptr [rbp - 0x68]
    rax = v17136;

    // 0x1805f0454: sub rdx, rax
    rdx = t465;

    // 0x1805f0461: add rsi, rdx
    rsi = t466;

    // 0x1805f0468: sub rdx, rsi
    rdx = v17148;

    // 0x1805f046b: mov r8, rsi
    r8 = v17166;

    // 0x1805f0478: add rcx, rdx
    rcx = t467;

    // 0x1805f047f: sub rdx, rcx
    rdx = v17170;

    // 0x1805f048c: add rsi, rdx
    rsi = t468;

    // 0x1805f0494: add rax, qword ptr [rbp - 0x138]
    rax = t469;

    // 0x1805f049b: add rax, r8
    rax = v17216;

    // 0x1805f049e: add rax, rcx
    rax = v17224;

    // 0x1805f04a1: add rax, rsi
    rax = v17232;

    // 0x1805f04ae: add rcx, rax
    rcx = t470;

    // 0x1805f04b1: add rcx, qword ptr [rbp - 0x20]
    rcx = t471;

    // 0x1805f04bc: pop rbp
    rbp = v11015;

    // 0x18039f34c: mov rsp, r12
    rsp = v17079;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15813;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11204;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16480;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16791;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10977;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11269;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11266;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11127;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11461;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11263;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16884;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v16919;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16948;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11015;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11156;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17308;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17306;

    // 0x180185aad: mov rdx, rcx
    rdx = v17306;

    // 0x180185ab4: mov r15, rdx
    r15 = v17458;

    // 0x180185abb: mov rcx, rdx
    rcx = v17458;

    // 0x180185acc: xor r15, rbx
    r15 = 0xc900a072f669ebf0;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b5a: xor r8, rax
    r8 = 0x9f08f70b9d856639;

    // 0x180185b67: imul rax, r15
    rax = 0xc95caafe40ff0a90;

    // 0x180185b72: sub r9, rax
    r9 = 0xfebfde31737eb84a;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t479;
    *(uint8_t*)0x7fff001fee7e = t480;
    *(uint8_t*)0x7fff001fee7d = t481;
    *(uint8_t*)0x7fff001fee7c = t482;
    *(uint8_t*)0x7fff001fee7b = t483;
    *(uint8_t*)0x7fff001fee7a = t484;
    *(uint8_t*)0x7fff001fee79 = t485;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t493;
    *(uint8_t*)0x7fff001feebe = t494;
    *(uint8_t*)0x7fff001feebd = t495;
    *(uint8_t*)0x7fff001feebc = t496;
    *(uint8_t*)0x7fff001feebb = t497;
    *(uint8_t*)0x7fff001feeba = t498;
    *(uint8_t*)0x7fff001feeb9 = t499;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t500;
    *(uint8_t*)0x7fff001feec6 = t501;
    *(uint8_t*)0x7fff001feec5 = t502;
    *(uint8_t*)0x7fff001feec4 = t503;
    *(uint8_t*)0x7fff001feec3 = t504;
    *(uint8_t*)0x7fff001feec2 = t505;
    *(uint8_t*)0x7fff001feec1 = t506;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t507;
    *(uint8_t*)0x7fff001feee6 = t508;
    *(uint8_t*)0x7fff001feee5 = t509;
    *(uint8_t*)0x7fff001feee4 = t510;
    *(uint8_t*)0x7fff001feee3 = t511;
    *(uint8_t*)0x7fff001feee2 = t512;
    *(uint8_t*)0x7fff001feee1 = t513;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t514;
    *(uint8_t*)0x7fff001feefe = t515;
    *(uint8_t*)0x7fff001feefd = t516;
    *(uint8_t*)0x7fff001feefc = t517;
    *(uint8_t*)0x7fff001feefb = t518;
    *(uint8_t*)0x7fff001feefa = t519;
    *(uint8_t*)0x7fff001feef9 = t520;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t521;
    *(uint8_t*)0x7fff001fef0e = t522;
    *(uint8_t*)0x7fff001fef0d = t523;
    *(uint8_t*)0x7fff001fef0c = t524;
    *(uint8_t*)0x7fff001fef0b = t525;
    *(uint8_t*)0x7fff001fef0a = t526;
    *(uint8_t*)0x7fff001fef09 = t527;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t528;
    *(uint8_t*)0x7fff001fef36 = t529;
    *(uint8_t*)0x7fff001fef35 = t530;
    *(uint8_t*)0x7fff001fef34 = t531;
    *(uint8_t*)0x7fff001fef33 = t532;
    *(uint8_t*)0x7fff001fef32 = t533;
    *(uint8_t*)0x7fff001fef31 = t534;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t535;
    *(uint8_t*)0x7fff001fef66 = t536;
    *(uint8_t*)0x7fff001fef65 = t537;
    *(uint8_t*)0x7fff001fef64 = t538;
    *(uint8_t*)0x7fff001fef63 = t539;
    *(uint8_t*)0x7fff001fef62 = t540;
    *(uint8_t*)0x7fff001fef61 = t541;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t542;
    *(uint8_t*)0x7fff001fef7e = t543;
    *(uint8_t*)0x7fff001fef7d = t544;
    *(uint8_t*)0x7fff001fef7c = t545;
    *(uint8_t*)0x7fff001fef7b = t546;
    *(uint8_t*)0x7fff001fef7a = t547;
    *(uint8_t*)0x7fff001fef79 = t548;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t549;
    *(uint8_t*)0x7fff001fefbe = t550;
    *(uint8_t*)0x7fff001fefbd = t551;
    *(uint8_t*)0x7fff001fefbc = t552;
    *(uint8_t*)0x7fff001fefbb = t553;
    *(uint8_t*)0x7fff001fefba = t554;
    *(uint8_t*)0x7fff001fefb9 = t555;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18040b2bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18135f21e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18135f22f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dda21b: push rbp
    *(uint8_t*)0x7fff001fee37 = t549;
    *(uint8_t*)0x7fff001fee36 = t550;
    *(uint8_t*)0x7fff001fee35 = t551;
    *(uint8_t*)0x7fff001fee34 = t552;
    *(uint8_t*)0x7fff001fee33 = t553;
    *(uint8_t*)0x7fff001fee32 = t554;
    *(uint8_t*)0x7fff001fee31 = t555;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dda239: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180dda254: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4de3e51d0ddfaec1;

    // 0x180dda267: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4de3e51d0ddfaec2;

    // 0x180dda296: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2885;

    // 0x180dda3d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9e90ea9d98dbe888;

    // 0x180dda3e4: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3284;

    // 0x180dda497: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3511;

    // 0x180dda4d3: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2908;

    // 0x180dda509: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d3326528dc7f219;

    // 0x180dda51c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3663;

    // 0x180dda552: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3738;

    // 0x180dda57f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1c4a4e622e547636;

    // 0x180dda5be: mov ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x180dda5f0: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x180dda62f: mov ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x180dda653: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4047;

    // 0x180dda664: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3875;

    // 0x180dda66f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4081;

    // 0x180dda689: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v3815;

    // 0x180dda6a6: mov ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x180dda6c2: cmp r11, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x180dda6cd: movzx ecx, sil
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x180dda6d1: and edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x180dda6d6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t571;
    *(uint8_t*)0x7fff001fedce = t572;
    *(uint8_t*)0x7fff001fedcd = t573;
    *(uint8_t*)0x7fff001fedcc = t574;
    *(uint8_t*)0x7fff001fedcb = t575;
    *(uint8_t*)0x7fff001fedca = t576;
    *(uint8_t*)0x7fff001fedc9 = t577;
    *(uint64_t*)0x7fff001fedc8 = v4209;

    // 0x180dda6fd: mov ecx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x180dda723: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t579;
    *(uint8_t*)0x7fff001fedb6 = t580;
    *(uint8_t*)0x7fff001fedb5 = t581;
    *(uint8_t*)0x7fff001fedb4 = t582;
    *(uint8_t*)0x7fff001fedb3 = t583;
    *(uint8_t*)0x7fff001fedb2 = t584;
    *(uint8_t*)0x7fff001fedb1 = t585;
    *(uint64_t*)0x7fff001fedb0 = v4318;

    // 0x180dda731: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf88953d7759be1e6;

    // 0x180dda75e: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2849;

    // 0x180dda772: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x180dda79a: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x180dda7bd: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t588;
    *(uint8_t*)0x7fff001fedc6 = t589;
    *(uint8_t*)0x7fff001fedc5 = t590;
    *(uint8_t*)0x7fff001fedc4 = t591;
    *(uint8_t*)0x7fff001fedc3 = t592;
    *(uint8_t*)0x7fff001fedc2 = t593;
    *(uint8_t*)0x7fff001fedc1 = t594;
    *(uint64_t*)0x7fff001fedc0 = v4349;

    // 0x180dda7db: mov ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x180dda82a: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4627;

    // 0x180dda85c: mov ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x180dda878: cmp r9, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x180dda881: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4733;

    // 0x180dda894: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t598;
    *(uint8_t*)0x7fff001fedae = t599;
    *(uint8_t*)0x7fff001fedad = t600;
    *(uint8_t*)0x7fff001fedac = t601;
    *(uint8_t*)0x7fff001fedab = t602;
    *(uint8_t*)0x7fff001fedaa = t603;
    *(uint8_t*)0x7fff001feda9 = t604;
    *(uint64_t*)0x7fff001feda8 = v4750;

    // 0x180dda8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t605;
    *(uint8_t*)0x7fff001fed8e = t606;
    *(uint8_t*)0x7fff001fed8d = t607;
    *(uint8_t*)0x7fff001fed8c = t608;
    *(uint8_t*)0x7fff001fed8b = t609;
    *(uint8_t*)0x7fff001fed8a = t610;
    *(uint8_t*)0x7fff001fed89 = t611;
    *(uint64_t*)0x7fff001fed88 = v4765;

    // 0x180dda8b7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t612;
    *(uint8_t*)0x7fff001fed96 = t613;
    *(uint8_t*)0x7fff001fed95 = t614;
    *(uint8_t*)0x7fff001fed94 = t615;
    *(uint8_t*)0x7fff001fed93 = t616;
    *(uint8_t*)0x7fff001fed92 = t617;
    *(uint8_t*)0x7fff001fed91 = t618;
    *(uint64_t*)0x7fff001fed90 = v4778;

    // 0x180dda8c5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t619;
    *(uint8_t*)0x7fff001fede6 = t620;
    *(uint8_t*)0x7fff001fede5 = t621;
    *(uint8_t*)0x7fff001fede4 = t622;
    *(uint8_t*)0x7fff001fede3 = t623;
    *(uint8_t*)0x7fff001fede2 = t624;
    *(uint8_t*)0x7fff001fede1 = t625;
    *(uint64_t*)0x7fff001fede0 = v4791;

    // 0x180dda8df: mov qword ptr [rcx + rdx], r11
    *(uint64_t*)0x7fff001fed70 = v4810;

    // 0x180dda8f2: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4829;

    // 0x180dda91b: mov ecx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x180dda964: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v4990;

    // 0x180dda976: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1c4a4e622e547635;

    // 0x180dda979: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t634;
    *(uint8_t*)0x7fff001fee46 = t635;
    *(uint8_t*)0x7fff001fee45 = t636;
    *(uint8_t*)0x7fff001fee44 = t637;
    *(uint8_t*)0x7fff001fee43 = t638;
    *(uint8_t*)0x7fff001fee42 = t639;
    *(uint8_t*)0x7fff001fee41 = t640;
    *(uint64_t*)0x7fff001fee40 = v4982;

    // 0x180dda98f: lea r10d, [rax + 1]
    *(bytes<0>*)<sym> = t641;

    // 0x180dda993: and r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t642;

    // 0x180dda9a3: test r10d, r10d
    *(bytes<0>*)<sym> = v5054;

    // 0x180dda9aa: add edx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x180dda9bd: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t644;

    // 0x180dda9c7: and r11d, edi
    *(bytes<0>*)<sym> = t645;

    // 0x180dda9ca: add r11d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x180ddaa52: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t647;
    *(uint8_t*)0x7fff001fee7e = t648;
    *(uint8_t*)0x7fff001fee7d = t649;
    *(uint8_t*)0x7fff001fee7c = t650;
    *(uint8_t*)0x7fff001fee7b = t651;
    *(uint8_t*)0x7fff001fee7a = t652;
    *(uint8_t*)0x7fff001fee79 = t653;
    *(uint64_t*)0x7fff001fee78 = v5331;

    // 0x180ddab31: cmp rdi, r9
    *(bytes<0>*)<sym> = v5627;

    // 0x180ddab37: mov qword ptr [r13 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t654;
    *(uint8_t*)0x7fff001feebe = t655;
    *(uint8_t*)0x7fff001feebd = t656;
    *(uint8_t*)0x7fff001feebc = t657;
    *(uint8_t*)0x7fff001feebb = t658;
    *(uint8_t*)0x7fff001feeba = t659;
    *(uint8_t*)0x7fff001feeb9 = t660;
    *(uint64_t*)0x7fff001feeb8 = v5521;

    // 0x180ddab88: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t661;
    *(uint8_t*)0x7fff001feec6 = t662;
    *(uint8_t*)0x7fff001feec5 = t663;
    *(uint8_t*)0x7fff001feec4 = t664;
    *(uint8_t*)0x7fff001feec3 = t665;
    *(uint8_t*)0x7fff001feec2 = t666;
    *(uint8_t*)0x7fff001feec1 = t667;
    *(uint64_t*)0x7fff001feec0 = v5783;

    // 0x180ddabd7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5843;

    // 0x180ddac68: mov qword ptr [rdx + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t668;
    *(uint8_t*)0x7fff001fef0e = t669;
    *(uint8_t*)0x7fff001fef0d = t670;
    *(uint8_t*)0x7fff001fef0c = t671;
    *(uint8_t*)0x7fff001fef0b = t672;
    *(uint8_t*)0x7fff001fef0a = t673;
    *(uint8_t*)0x7fff001fef09 = t674;
    *(uint64_t*)0x7fff001fef08 = v6028;

    // 0x180ddaca2: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t675;
    *(uint8_t*)0x7fff001fef7e = t676;
    *(uint8_t*)0x7fff001fef7d = t677;
    *(uint8_t*)0x7fff001fef7c = t678;
    *(uint8_t*)0x7fff001fef7b = t679;
    *(uint8_t*)0x7fff001fef7a = t680;
    *(uint8_t*)0x7fff001fef79 = t681;
    *(uint64_t*)0x7fff001fef78 = v6095;

    // 0x180ddacd9: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6148;

    // 0x1804ec509: push rbp
    *(uint8_t*)0x7fff001fee37 = t682;
    *(uint8_t*)0x7fff001fee36 = t683;
    *(uint8_t*)0x7fff001fee35 = t684;
    *(uint8_t*)0x7fff001fee34 = t685;
    *(uint8_t*)0x7fff001fee33 = t686;
    *(uint8_t*)0x7fff001fee32 = t687;
    *(uint8_t*)0x7fff001fee31 = t688;
    *(uint64_t*)0x7fff001fee30 = v6265;

    // 0x1804ec53e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc7363d6b2b356f1c;

    // 0x1804ec54e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6326;

    // 0x1804ec582: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6395;

    // 0x1804ec5a0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6425;

    // 0x1804ec5b4: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v6446;

    // 0x1804ec5d1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6476;

    // 0x1804ec5ff: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6538;

    // 0x1804ec61d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6568;

    // 0x1804ec64b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6628;

    // 0x1804ec673: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v6361;

    // 0x1804ec67d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6697;

    // 0x1804ec68c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t689;
    *(uint8_t*)0x7fff001fed9e = t690;
    *(uint8_t*)0x7fff001fed9d = t691;
    *(uint8_t*)0x7fff001fed9c = t692;
    *(uint8_t*)0x7fff001fed9b = t693;
    *(uint8_t*)0x7fff001fed9a = t694;
    *(uint8_t*)0x7fff001fed99 = t695;
    *(uint64_t*)0x7fff001fed98 = v6718;

    // 0x1804ec6a4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t696;
    *(uint8_t*)0x7fff001fed1e = t697;
    *(uint8_t*)0x7fff001fed1d = t698;
    *(uint8_t*)0x7fff001fed1c = t699;
    *(uint8_t*)0x7fff001fed1b = t700;
    *(uint8_t*)0x7fff001fed1a = t701;
    *(uint8_t*)0x7fff001fed19 = t702;
    *(uint64_t*)0x7fff001fed18 = v6758;

    // 0x1804ec6b9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t703;
    *(uint8_t*)0x7fff001fed6e = t704;
    *(uint8_t*)0x7fff001fed6d = t705;
    *(uint8_t*)0x7fff001fed6c = t706;
    *(uint8_t*)0x7fff001fed6b = t707;
    *(uint8_t*)0x7fff001fed6a = t708;
    *(uint8_t*)0x7fff001fed69 = t709;
    *(uint64_t*)0x7fff001fed68 = v6773;

    // 0x1804ec6cc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5e116b5579ef7740;

    // 0x1804ec6d2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6805;

    // 0x1804ec7ee: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v7130;

    // 0x1804ec7f5: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v7145;

    // 0x1804ec852: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd01bd786472a1be;

    // 0x1804ec876: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6875;

    // 0x1804ec891: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7346;

    // 0x1804ec927: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7523;

    // 0x1804ec96f: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7213;

    // 0x1804ec979: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t710;
    *(uint8_t*)0x7fff001fed7e = t711;
    *(uint8_t*)0x7fff001fed7d = t712;
    *(uint8_t*)0x7fff001fed7c = t713;
    *(uint8_t*)0x7fff001fed7b = t714;
    *(uint8_t*)0x7fff001fed7a = t715;
    *(uint8_t*)0x7fff001fed79 = t716;
    *(uint64_t*)0x7fff001fed78 = v7621;

    // 0x1804ec988: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t717;
    *(uint8_t*)0x7fff001fed16 = t718;
    *(uint8_t*)0x7fff001fed15 = t719;
    *(uint8_t*)0x7fff001fed14 = t720;
    *(uint8_t*)0x7fff001fed13 = t721;
    *(uint8_t*)0x7fff001fed12 = t722;
    *(uint8_t*)0x7fff001fed11 = t723;
    *(uint64_t*)0x7fff001fed10 = v7636;

    // 0x1804ec993: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v7649;

    // 0x1804ec99b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint64_t*)0x7fff001fedc8 = v7662;

    // 0x1804ec9a6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t731;
    *(uint8_t*)0x7fff001fedc6 = t732;
    *(uint8_t*)0x7fff001fedc5 = t733;
    *(uint8_t*)0x7fff001fedc4 = t734;
    *(uint8_t*)0x7fff001fedc3 = t735;
    *(uint8_t*)0x7fff001fedc2 = t736;
    *(uint8_t*)0x7fff001fedc1 = t737;
    *(uint64_t*)0x7fff001fedc0 = v7675;

    // 0x1804ec9b1: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t738;
    *(uint8_t*)0x7fff001fed0e = t739;
    *(uint8_t*)0x7fff001fed0d = t740;
    *(uint8_t*)0x7fff001fed0c = t741;
    *(uint8_t*)0x7fff001fed0b = t742;
    *(uint8_t*)0x7fff001fed0a = t743;
    *(uint8_t*)0x7fff001fed09 = t744;
    *(uint64_t*)0x7fff001fed08 = v7688;

    // 0x1804ec9bf: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t745;
    *(uint8_t*)0x7fff001feda6 = t746;
    *(uint8_t*)0x7fff001feda5 = t747;
    *(uint8_t*)0x7fff001feda4 = t748;
    *(uint8_t*)0x7fff001feda3 = t749;
    *(uint8_t*)0x7fff001feda2 = t750;
    *(uint8_t*)0x7fff001feda1 = t751;
    *(uint64_t*)0x7fff001feda0 = v7701;

    // 0x1804ec9cd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t752;
    *(uint8_t*)0x7fff001fed86 = t753;
    *(uint8_t*)0x7fff001fed85 = t754;
    *(uint8_t*)0x7fff001fed84 = t755;
    *(uint8_t*)0x7fff001fed83 = t756;
    *(uint8_t*)0x7fff001fed82 = t757;
    *(uint8_t*)0x7fff001fed81 = t758;
    *(uint64_t*)0x7fff001fed80 = v7714;

    // 0x1804ec9e9: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v7731;

    // 0x1804eca06: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x12ad9721d0e2a49e;

    // 0x1804eca3b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7834;

    // 0x1804eca49: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7863;

    // 0x1804eca7b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9ec33a4993eb3aae;

    // 0x1804eca94: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v7933;

    // 0x1804ecac2: mov ecx, edx
    *(bytes<0>*)<sym> = t759;

    // 0x1804ecad9: mov byte ptr [rcx + rdx], r8b
    *(uint8_t*)0x7fff001ff050 = 0x0;

    // 0x1804ecb0d: mov ecx, edx
    *(bytes<0>*)<sym> = t760;

    // 0x1804ecb4c: mov ecx, edx
    *(bytes<0>*)<sym> = t761;

    // 0x1804ecb7b: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v8026;

    // 0x1804ecb85: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8215;

    // 0x1804ecba0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t762;
    *(uint8_t*)0x7fff001fede6 = t763;
    *(uint8_t*)0x7fff001fede5 = t764;
    *(uint8_t*)0x7fff001fede4 = t765;
    *(uint8_t*)0x7fff001fede3 = t766;
    *(uint8_t*)0x7fff001fede2 = t767;
    *(uint8_t*)0x7fff001fede1 = t768;
    *(uint64_t*)0x7fff001fede0 = v7634;

    // 0x1804ecbba: mov ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x1804ecbd4: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff027 = t770;
    *(uint8_t*)0x7fff001ff026 = t771;
    *(uint8_t*)0x7fff001ff025 = t772;
    *(uint8_t*)0x7fff001ff024 = t773;
    *(uint8_t*)0x7fff001ff023 = t774;
    *(uint8_t*)0x7fff001ff022 = t775;
    *(uint8_t*)0x7fff001ff021 = t776;
    *(uint64_t*)0x7fff001ff020 = v8299;

    // 0x1804ecbf2: cmp r14, rcx
    *(bytes<0>*)<sym> = t777;

    // 0x1804ecc19: mov ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x1804ecc24: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v8403;

    // 0x1804ecc79: mov ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x1804eccab: mov ecx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x1804ecced: mov ecx, edx
    *(bytes<0>*)<sym> = t781;

    // 0x1804ecd31: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8727;

    // 0x1804ecd69: mov ecx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x1804ecd82: cmp r13, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x1804ecdb9: mov ecx, edx
    *(bytes<0>*)<sym> = t784;

    // 0x1804ecdfb: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v8848;

    // 0x1804ece09: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t785;
    *(uint8_t*)0x7fff001fed26 = t786;
    *(uint8_t*)0x7fff001fed25 = t787;
    *(uint8_t*)0x7fff001fed24 = t788;
    *(uint8_t*)0x7fff001fed23 = t789;
    *(uint8_t*)0x7fff001fed22 = t790;
    *(uint8_t*)0x7fff001fed21 = t791;
    *(uint64_t*)0x7fff001fed20 = v8998;

    // 0x1804ece30: mov r15d, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x1804ece70: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9100;

    // 0x1804ece82: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9138;

    // 0x1804ece8d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9158;

    // 0x1804ecea8: mov edx, edi
    *(bytes<0>*)<sym> = t793;

    // 0x1804eceaa: and edx, 0x5f4a5e
    *(bytes<0>*)<sym> = t794;

    // 0x1804eceb6: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t795;

    // 0x1804ecebd: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v9224;

    // 0x1804ecec1: lea ebx, [rdi - 0x20b5a2]
    *(bytes<0>*)<sym> = t796;

    // 0x1804ececc: and ebx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x1804ecece: neg ecx
    *(bytes<0>*)<sym> = t798;

    // 0x1804eced0: add ecx, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1804eced2: add ecx, 0xffdf4a5e
    *(bytes<0>*)<sym> = t800;

    // 0x1804eced8: and ecx, edx
    *(bytes<0>*)<sym> = t801;

    // 0x1804eceeb: and esi, 0xff984f67
    *(bytes<0>*)<sym> = t802;

    // 0x1804ecef4: cmp ebx, 0xdf4a5e
    *(bytes<0>*)<sym> = t803;

    // 0x1804ecf00: cmp ecx, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x1804ecf06: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t805;

    // 0x1804ecf0a: add r10d, 0xffcc27b3
    *(bytes<0>*)<sym> = t806;

    // 0x1804ecf14: and ebx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x1804ecf16: sub r10d, esi
    *(bytes<0>*)<sym> = t808;

    // 0x1804ecf19: sub r10d, edi
    *(bytes<0>*)<sym> = t809;

    // 0x1804ecf1c: and edx, r10d
    *(bytes<0>*)<sym> = t810;

    // 0x1804ecf26: lea r11d, [r8 + r9]
    *(bytes<0>*)<sym> = t805;

    // 0x1804ecf38: and r10d, 0x18c9f
    *(bytes<0>*)<sym> = t811;

    // 0x1804ecf42: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t812;

    // 0x1804ecf4d: and r14d, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x1804ecf53: cmp ebx, 0xcc27b3
    *(bytes<0>*)<sym> = t814;

    // 0x1804ecf5d: or r8d, r14d
    *(bytes<0>*)<sym> = t815;

    // 0x1804ecf63: cmp edx, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x1804ecf6c: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t817;
    *(uint8_t*)0x7fff001fee46 = t818;
    *(uint8_t*)0x7fff001fee45 = t819;
    *(uint8_t*)0x7fff001fee44 = t820;
    *(uint8_t*)0x7fff001fee43 = t821;
    *(uint8_t*)0x7fff001fee42 = t822;
    *(uint8_t*)0x7fff001fee41 = t823;
    *(uint64_t*)0x7fff001fee40 = v9006;

    // 0x1804ecf6f: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t824;
    *(uint8_t*)0x7fff001fee4e = t825;
    *(uint8_t*)0x7fff001fee4d = t826;
    *(uint8_t*)0x7fff001fee4c = t827;
    *(uint8_t*)0x7fff001fee4b = t828;
    *(uint8_t*)0x7fff001fee4a = t829;
    *(uint8_t*)0x7fff001fee49 = t830;
    *(uint64_t*)0x7fff001fee48 = v9187;

    // 0x1804ecf77: add esi, edi
    *(bytes<0>*)<sym> = t831;

    // 0x1804ecf79: neg esi
    *(bytes<0>*)<sym> = t832;

    // 0x1804ecf7d: test esi, 0xffffff
    *(bytes<0>*)<sym> = t833;

    // 0x1804ecf86: and eax, edi
    *(bytes<0>*)<sym> = t834;

    // 0x1804ecf88: or eax, r11d
    *(bytes<0>*)<sym> = t835;

    // 0x1804ecf8b: add eax, r10d
    *(bytes<0>*)<sym> = t836;

    // 0x1804ecf8e: add r8d, r9d
    *(bytes<0>*)<sym> = t837;

    // 0x1804ecf91: sub r8d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1804ecfa1: add r8d, 0xffffc64f
    *(bytes<0>*)<sym> = t839;

    // 0x1804ecfaf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t840;
    *(uint8_t*)0x7fff001fed36 = t841;
    *(uint8_t*)0x7fff001fed35 = t842;
    *(uint8_t*)0x7fff001fed34 = t843;
    *(uint8_t*)0x7fff001fed33 = t844;
    *(uint8_t*)0x7fff001fed32 = t845;
    *(uint8_t*)0x7fff001fed31 = t846;
    *(uint64_t*)0x7fff001fed30 = v9636;

    // 0x1804ecfc3: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v9656;

    // 0x1804ed00e: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t847;
    *(uint8_t*)0x7fff001fed56 = t848;
    *(uint8_t*)0x7fff001fed55 = t849;
    *(uint8_t*)0x7fff001fed54 = t850;
    *(uint8_t*)0x7fff001fed53 = t851;
    *(uint8_t*)0x7fff001fed52 = t852;
    *(uint8_t*)0x7fff001fed51 = t853;
    *(uint64_t*)0x7fff001fed50 = v9721;

    // 0x1804ed03a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t854;
    *(uint8_t*)0x7fff001fedb6 = t855;
    *(uint8_t*)0x7fff001fedb5 = t856;
    *(uint8_t*)0x7fff001fedb4 = t857;
    *(uint8_t*)0x7fff001fedb3 = t858;
    *(uint8_t*)0x7fff001fedb2 = t859;
    *(uint8_t*)0x7fff001fedb1 = t860;
    *(uint64_t*)0x7fff001fedb0 = v9767;

    // 0x1804ed04c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9790;

    // 0x1804ed075: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t861;
    *(uint8_t*)0x7fff001fed3e = t862;
    *(uint8_t*)0x7fff001fed3d = t863;
    *(uint8_t*)0x7fff001fed3c = t864;
    *(uint8_t*)0x7fff001fed3b = t828;
    *(uint8_t*)0x7fff001fed3a = t829;
    *(uint8_t*)0x7fff001fed39 = t830;
    *(uint64_t*)0x7fff001fed38 = v9805;

    // 0x1804ed090: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v9877;

    // 0x1804ed0b8: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v9926;

    // 0x1804ed0cd: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v9959;

    // 0x1804ed0f7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9994;

    // 0x1804ed10f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10027;

    // 0x1804ed12b: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10062;

    // 0x1804ed156: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10128;

    // 0x1804ed185: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t865;
    *(uint8_t*)0x7fff001fedfe = t866;
    *(uint8_t*)0x7fff001fedfd = t867;
    *(uint8_t*)0x7fff001fedfc = t868;
    *(uint8_t*)0x7fff001fedfb = t869;
    *(uint8_t*)0x7fff001fedfa = t870;
    *(uint8_t*)0x7fff001fedf9 = t871;
    *(uint64_t*)0x7fff001fedf8 = v10159;

    // 0x1804ed19e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10202;

    // 0x1804ed1c4: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t872;
    *(uint8_t*)0x7fff001fee7e = t873;
    *(uint8_t*)0x7fff001fee7d = t874;
    *(uint8_t*)0x7fff001fee7c = t875;
    *(uint8_t*)0x7fff001fee7b = t876;
    *(uint8_t*)0x7fff001fee7a = t877;
    *(uint8_t*)0x7fff001fee79 = t878;
    *(uint64_t*)0x7fff001fee78 = v10240;

    // 0x1804ed218: mov qword ptr [r15 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v10343;

    // 0x1804ed245: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t879;
    *(uint8_t*)0x7fff001feec6 = t880;
    *(uint8_t*)0x7fff001feec5 = t881;
    *(uint8_t*)0x7fff001feec4 = t882;
    *(uint8_t*)0x7fff001feec3 = t828;
    *(uint8_t*)0x7fff001feec2 = t829;
    *(uint8_t*)0x7fff001feec1 = t830;
    *(uint64_t*)0x7fff001feec0 = v10412;

    // 0x1804ed25d: mov qword ptr [r15 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t883;
    *(uint8_t*)0x7fff001feee6 = t884;
    *(uint8_t*)0x7fff001feee5 = t885;
    *(uint8_t*)0x7fff001feee4 = t886;
    *(uint8_t*)0x7fff001feee3 = t887;
    *(uint8_t*)0x7fff001feee2 = t888;
    *(uint8_t*)0x7fff001feee1 = t889;
    *(uint64_t*)0x7fff001feee0 = v10445;

    // 0x1804ed2f7: mov qword ptr [r15 + 0xc8], rdx
    *(uint64_t*)0x7fff001fef08 = v10609;

    // 0x1804ed308: mov qword ptr [r15 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t890;
    *(uint8_t*)0x7fff001fef66 = t891;
    *(uint8_t*)0x7fff001fef65 = t892;
    *(uint8_t*)0x7fff001fef64 = t893;
    *(uint8_t*)0x7fff001fef63 = t894;
    *(uint8_t*)0x7fff001fef62 = t895;
    *(uint8_t*)0x7fff001fef61 = t896;
    *(uint64_t*)0x7fff001fef60 = v10640;

    // 0x1804ed316: mov qword ptr [r15 + 0x138], rbx
    *(uint64_t*)0x7fff001fef78 = v10667;

    // 0x1804ed349: mov qword ptr [r15 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t897;
    *(uint8_t*)0x7fff001fefbe = t898;
    *(uint8_t*)0x7fff001fefbd = t899;
    *(uint8_t*)0x7fff001fefbc = t900;
    *(uint8_t*)0x7fff001fefbb = t901;
    *(uint8_t*)0x7fff001fefba = t902;
    *(uint8_t*)0x7fff001fefb9 = t903;
    *(uint64_t*)0x7fff001fefb8 = v10719;

    // 0x1804ed39e: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t904;
    *(uint8_t*)0x7fff001fefde = t905;
    *(uint8_t*)0x7fff001fefdd = t906;
    *(uint8_t*)0x7fff001fefdc = t907;
    *(uint8_t*)0x7fff001fefdb = t908;
    *(uint8_t*)0x7fff001fefda = t909;
    *(uint8_t*)0x7fff001fefd9 = t910;
    *(uint64_t*)0x7fff001fefd8 = v10800;

    // 0x1804ed3af: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10819;

    // 0x1804ed3dc: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t911;
    *(uint8_t*)0x7fff001fefee = t912;
    *(uint8_t*)0x7fff001fefed = t913;
    *(uint8_t*)0x7fff001fefec = t914;
    *(uint8_t*)0x7fff001fefeb = t915;
    *(uint8_t*)0x7fff001fefea = t916;
    *(uint8_t*)0x7fff001fefe9 = t917;
    *(uint64_t*)0x7fff001fefe8 = v10856;

    // 0x1801dc588: push r15
    *(uint8_t*)0x7fff001feff7 = t918;
    *(uint8_t*)0x7fff001feff6 = t919;
    *(uint8_t*)0x7fff001feff5 = t920;
    *(uint8_t*)0x7fff001feff4 = t921;
    *(uint8_t*)0x7fff001feff3 = t922;
    *(uint8_t*)0x7fff001feff2 = t923;
    *(uint8_t*)0x7fff001feff1 = t924;
    *(uint64_t*)0x7fff001feff0 = v10981;

    // 0x1801dc58a: push r14
    *(uint8_t*)0x7fff001fefef = t925;
    *(uint8_t*)0x7fff001fefee = t926;
    *(uint8_t*)0x7fff001fefed = t927;
    *(uint8_t*)0x7fff001fefec = t928;
    *(uint8_t*)0x7fff001fefeb = t929;
    *(uint8_t*)0x7fff001fefea = t930;
    *(uint8_t*)0x7fff001fefe9 = t931;
    *(uint64_t*)0x7fff001fefe8 = v10985;

    // 0x1801dc58c: push r12
    *(uint64_t*)0x7fff001fefe0 = v10995;

    // 0x1801dc58e: push rsi
    *(uint8_t*)0x7fff001fefdf = t932;
    *(uint8_t*)0x7fff001fefde = t933;
    *(uint8_t*)0x7fff001fefdd = t934;
    *(uint8_t*)0x7fff001fefdc = t935;
    *(uint8_t*)0x7fff001fefdb = t936;
    *(uint8_t*)0x7fff001fefda = t937;
    *(uint8_t*)0x7fff001fefd9 = t938;
    *(uint64_t*)0x7fff001fefd8 = v11001;

    // 0x1801dc58f: push rdi
    *(uint8_t*)0x7fff001fefd7 = t939;
    *(uint8_t*)0x7fff001fefd6 = t940;
    *(uint8_t*)0x7fff001fefd5 = t941;
    *(uint8_t*)0x7fff001fefd4 = t942;
    *(uint8_t*)0x7fff001fefd3 = t828;
    *(uint8_t*)0x7fff001fefd2 = t829;
    *(uint8_t*)0x7fff001fefd1 = t830;
    *(uint64_t*)0x7fff001fefd0 = v10959;

    // 0x1801dc590: push rbx
    *(uint8_t*)0x7fff001fefcf = t943;
    *(uint8_t*)0x7fff001fefce = t944;
    *(uint8_t*)0x7fff001fefcd = t945;
    *(uint8_t*)0x7fff001fefcc = t946;
    *(uint8_t*)0x7fff001fefcb = t947;
    *(uint8_t*)0x7fff001fefca = t948;
    *(uint8_t*)0x7fff001fefc9 = t949;
    *(uint64_t*)0x7fff001fefc8 = v10993;

    // 0x1801dc5d6: imul ecx, eax, 0x5f
    *(bytes<0>*)<sym> = t950;

    // 0x1801dc5ec: cmp r14, rcx
    *(bytes<0>*)<sym> = v11206;

    // 0x1801dc652: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v11202;

    // 0x1801dc655: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v11217;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t951;
    *(uint8_t*)0x7fff001fee4e = t952;
    *(uint8_t*)0x7fff001fee4d = t953;
    *(uint8_t*)0x7fff001fee4c = t954;
    *(uint8_t*)0x7fff001fee4b = t828;
    *(uint8_t*)0x7fff001fee4a = t829;
    *(uint8_t*)0x7fff001fee49 = t830;
    *(uint64_t*)0x7fff001fee48 = v11257;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t955;
    *(uint8_t*)0x7fff001fee36 = t956;
    *(uint8_t*)0x7fff001fee35 = t957;
    *(uint8_t*)0x7fff001fee34 = t958;
    *(uint8_t*)0x7fff001fee33 = t959;
    *(uint8_t*)0x7fff001fee32 = t960;
    *(uint8_t*)0x7fff001fee31 = t961;
    *(uint64_t*)0x7fff001fee30 = v11169;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v11323;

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
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11204;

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
    *(uint8_t*)0x7fff001fee2f = t962;
    *(uint8_t*)0x7fff001fee2e = t963;
    *(uint8_t*)0x7fff001fee2d = t964;
    *(uint8_t*)0x7fff001fee2c = t965;
    *(uint8_t*)0x7fff001fee2b = t966;
    *(uint8_t*)0x7fff001fee2a = t967;
    *(uint8_t*)0x7fff001fee29 = t968;
    *(uint64_t*)0x7fff001fee28 = v11337;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t969;
    *(uint8_t*)0x7fff001fee26 = t970;
    *(uint8_t*)0x7fff001fee25 = t971;
    *(uint8_t*)0x7fff001fee24 = t972;
    *(uint8_t*)0x7fff001fee23 = t973;
    *(uint8_t*)0x7fff001fee22 = t974;
    *(uint8_t*)0x7fff001fee21 = t975;
    *(uint64_t*)0x7fff001fee20 = v11254;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v11448;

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
    *(uint64_t*)0x7fff001feeb8 = v11202;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v11195;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10977;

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
    *(uint8_t*)0x7fff001feee7 = t976;
    *(uint8_t*)0x7fff001feee6 = t977;
    *(uint8_t*)0x7fff001feee5 = t978;
    *(uint8_t*)0x7fff001feee4 = t979;
    *(uint8_t*)0x7fff001feee3 = t980;
    *(uint8_t*)0x7fff001feee2 = t981;
    *(uint8_t*)0x7fff001feee1 = t982;
    *(uint64_t*)0x7fff001feee0 = v11269;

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
    *(uint8_t*)0x7fff001feeff = t983;
    *(uint8_t*)0x7fff001feefe = t984;
    *(uint8_t*)0x7fff001feefd = t985;
    *(uint8_t*)0x7fff001feefc = t986;
    *(uint8_t*)0x7fff001feefb = t987;
    *(uint8_t*)0x7fff001feefa = t988;
    *(uint8_t*)0x7fff001feef9 = t989;
    *(uint64_t*)0x7fff001feef8 = v11266;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t990;
    *(uint8_t*)0x7fff001fee36 = t991;
    *(uint8_t*)0x7fff001fee35 = t992;
    *(uint8_t*)0x7fff001fee34 = t993;
    *(uint8_t*)0x7fff001fee33 = t994;
    *(uint8_t*)0x7fff001fee32 = t995;
    *(uint8_t*)0x7fff001fee31 = t996;
    *(uint64_t*)0x7fff001fee30 = v11464;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11612;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t997;
    *(uint8_t*)0x7fff001fef0e = t998;
    *(uint8_t*)0x7fff001fef0d = t999;
    *(uint8_t*)0x7fff001fef0c = t1000;
    *(uint8_t*)0x7fff001fef0b = t1001;
    *(uint8_t*)0x7fff001fef0a = t1002;
    *(uint8_t*)0x7fff001fef09 = t1003;
    *(uint64_t*)0x7fff001fef08 = v11127;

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
    *(uint8_t*)0x7fff001fef37 = t1004;
    *(uint8_t*)0x7fff001fef36 = t1005;
    *(uint8_t*)0x7fff001fef35 = t1006;
    *(uint8_t*)0x7fff001fef34 = t1007;
    *(uint8_t*)0x7fff001fef33 = t1008;
    *(uint8_t*)0x7fff001fef32 = t1009;
    *(uint8_t*)0x7fff001fef31 = t1010;
    *(uint64_t*)0x7fff001fef30 = v11461;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11263;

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
    *(uint8_t*)0x7fff001fef67 = t1011;
    *(uint8_t*)0x7fff001fef66 = t1012;
    *(uint8_t*)0x7fff001fef65 = t1013;
    *(uint8_t*)0x7fff001fef64 = t1014;
    *(uint8_t*)0x7fff001fef63 = t1015;
    *(uint8_t*)0x7fff001fef62 = t1016;
    *(uint8_t*)0x7fff001fef61 = t1017;
    *(uint64_t*)0x7fff001fef60 = v11260;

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
    *(uint64_t*)0x7fff001fef78 = v11005;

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
    *(uint8_t*)0x7fff001fefb7 = t1018;
    *(uint8_t*)0x7fff001fefb6 = t1019;
    *(uint8_t*)0x7fff001fefb5 = t1020;
    *(uint8_t*)0x7fff001fefb4 = t1021;
    *(uint8_t*)0x7fff001fefb3 = t1022;
    *(uint8_t*)0x7fff001fefb2 = t1023;
    *(uint8_t*)0x7fff001fefb1 = t1024;
    *(uint64_t*)0x7fff001fefb0 = v11625;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1025;
    *(uint8_t*)0x7fff001fefbe = t1026;
    *(uint8_t*)0x7fff001fefbd = t1027;
    *(uint8_t*)0x7fff001fefbc = t1028;
    *(uint8_t*)0x7fff001fefbb = t1029;
    *(uint8_t*)0x7fff001fefba = t1030;
    *(uint8_t*)0x7fff001fefb9 = t1031;
    *(uint64_t*)0x7fff001fefb8 = v11015;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t1032;
    *(uint8_t*)0x7fff001fefd6 = t1033;
    *(uint8_t*)0x7fff001fefd5 = t1034;
    *(uint8_t*)0x7fff001fefd4 = t1035;
    *(uint8_t*)0x7fff001fefd3 = t1036;
    *(uint8_t*)0x7fff001fefd2 = t1037;
    *(uint8_t*)0x7fff001fefd1 = t1038;
    *(uint64_t*)0x7fff001fefd0 = v11156;

    // 0x1803c67ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11891;

    // 0x1801d3db8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11924;

    // 0x1801d3dc9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11945;

    // 0x1805ef326: push rbp
    *(uint8_t*)0x7fff001fee37 = t1025;
    *(uint8_t*)0x7fff001fee36 = t1026;
    *(uint8_t*)0x7fff001fee35 = t1027;
    *(uint8_t*)0x7fff001fee34 = t1028;
    *(uint8_t*)0x7fff001fee33 = t1029;
    *(uint8_t*)0x7fff001fee32 = t1030;
    *(uint8_t*)0x7fff001fee31 = t1031;
    *(uint64_t*)0x7fff001fee30 = v11015;

    // 0x1805ef355: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5f8e25b2c0cfd2f;

    // 0x1805ef358: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805ef368: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5f8e25b2c0cfd30;

    // 0x1805ef37a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf1;
    *(uint64_t*)0x7fff001fecf0 = v12054;

    // 0x1805ef39f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12052;

    // 0x1805ef3d5: mov ecx, eax
    *(bytes<0>*)<sym> = t1039;

    // 0x1805ef40b: mov ecx, eax
    *(bytes<0>*)<sym> = t1040;

    // 0x1805ef42a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1041;
    *(uint8_t*)0x7fff001fed16 = t1042;
    *(uint8_t*)0x7fff001fed15 = t1043;
    *(uint8_t*)0x7fff001fed14 = t1044;
    *(uint8_t*)0x7fff001fed13 = t1045;
    *(uint8_t*)0x7fff001fed12 = t1046;
    *(uint8_t*)0x7fff001fed11 = t1047;
    *(uint64_t*)0x7fff001fed10 = v12262;

    // 0x1805ef43e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t1048;
    *(uint8_t*)0x7fff001fee1e = t1049;
    *(uint8_t*)0x7fff001fee1d = t1050;
    *(uint8_t*)0x7fff001fee1c = t1051;
    *(uint8_t*)0x7fff001fee1b = t828;
    *(uint8_t*)0x7fff001fee1a = t829;
    *(uint8_t*)0x7fff001fee19 = t830;
    *(uint64_t*)0x7fff001fee18 = v12199;

    // 0x1805ef459: mov ecx, eax
    *(bytes<0>*)<sym> = t1052;

    // 0x1805ef468: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t1053;
    *(uint8_t*)0x7fff001fee0e = t1054;
    *(uint8_t*)0x7fff001fee0d = t1055;
    *(uint8_t*)0x7fff001fee0c = t1056;
    *(uint8_t*)0x7fff001fee0b = t1057;
    *(uint8_t*)0x7fff001fee0a = t1058;
    *(uint8_t*)0x7fff001fee09 = t1059;
    *(uint64_t*)0x7fff001fee08 = v12193;

    // 0x1805ef479: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t1060;
    *(uint8_t*)0x7fff001fed0e = t1061;
    *(uint8_t*)0x7fff001fed0d = t1062;
    *(uint8_t*)0x7fff001fed0c = t1063;
    *(uint8_t*)0x7fff001fed0b = t1064;
    *(uint8_t*)0x7fff001fed0a = t1065;
    *(uint8_t*)0x7fff001fed09 = t1066;
    *(uint64_t*)0x7fff001fed08 = v12369;

    // 0x1805ef4ac: mov ecx, eax
    *(bytes<0>*)<sym> = t1067;

    // 0x1805ef4c8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1068;
    *(uint8_t*)0x7fff001fed1e = t1069;
    *(uint8_t*)0x7fff001fed1d = t1070;
    *(uint8_t*)0x7fff001fed1c = t1071;
    *(uint8_t*)0x7fff001fed1b = t1072;
    *(uint8_t*)0x7fff001fed1a = t1073;
    *(uint8_t*)0x7fff001fed19 = t1074;
    *(uint64_t*)0x7fff001fed18 = v12468;

    // 0x1805ef4d7: and ecx, ebx
    *(bytes<0>*)<sym> = t1075;

    // 0x1805ef4d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1076;
    *(uint8_t*)0x7fff001fed9e = t1077;
    *(uint8_t*)0x7fff001fed9d = t1078;
    *(uint8_t*)0x7fff001fed9c = t1079;
    *(uint8_t*)0x7fff001fed9b = t1080;
    *(uint8_t*)0x7fff001fed9a = t1081;
    *(uint8_t*)0x7fff001fed99 = t1082;
    *(uint64_t*)0x7fff001fed98 = v12491;

    // 0x1805ef4f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1083;
    *(uint8_t*)0x7fff001fecfe = t1084;
    *(uint8_t*)0x7fff001fecfd = t1085;
    *(uint8_t*)0x7fff001fecfc = t1086;
    *(uint8_t*)0x7fff001fecfb = t1087;
    *(uint8_t*)0x7fff001fecfa = t1088;
    *(uint8_t*)0x7fff001fecf9 = t1089;
    *(uint64_t*)0x7fff001fecf8 = v12515;

    // 0x1805ef4fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x29;
    *(uint8_t*)0x7fff001fed96 = 0x79;
    *(uint8_t*)0x7fff001fed95 = 0xa4;
    *(uint8_t*)0x7fff001fed94 = 0x17;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x44;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v12534;

    // 0x1805ef50a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12547;

    // 0x1805ef516: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12560;

    // 0x1805ef525: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v12573;

    // 0x1805ef534: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1090;
    *(uint8_t*)0x7fff001feda6 = t1091;
    *(uint8_t*)0x7fff001feda5 = t1092;
    *(uint8_t*)0x7fff001feda4 = t1093;
    *(uint8_t*)0x7fff001feda3 = t1094;
    *(uint8_t*)0x7fff001feda2 = t1095;
    *(uint8_t*)0x7fff001feda1 = t1096;
    *(uint64_t*)0x7fff001feda0 = v12586;

    // 0x1805ef543: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1097;
    *(uint8_t*)0x7fff001fedf6 = t1098;
    *(uint8_t*)0x7fff001fedf5 = t1099;
    *(uint8_t*)0x7fff001fedf4 = t1100;
    *(uint8_t*)0x7fff001fedf3 = t1101;
    *(uint8_t*)0x7fff001fedf2 = t1102;
    *(uint8_t*)0x7fff001fedf1 = t1103;
    *(uint64_t*)0x7fff001fedf0 = v12599;

    // 0x1805ef55f: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x79;
    *(uint8_t*)0x7fff001fedfe = 0xef;
    *(uint8_t*)0x7fff001fedfd = 0xcd;
    *(uint8_t*)0x7fff001fedfc = 0x45;
    *(uint8_t*)0x7fff001fedfb = 0x2c;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xb4;
    *(uint64_t*)0x7fff001fedf8 = v12008;

    // 0x1805ef598: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12688;

    // 0x1805ef636: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12859;

    // 0x1805ef67d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12941;

    // 0x1805ef6a7: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v11887;

    // 0x1805ef6d0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13050;

    // 0x1805ef6e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13072;

    // 0x1805ef70a: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff08f = t1104;
    *(uint8_t*)0x7fff001ff08e = t1105;
    *(uint8_t*)0x7fff001ff08d = t1106;
    *(uint8_t*)0x7fff001ff08c = t1107;
    *(uint8_t*)0x7fff001ff08b = t828;
    *(uint8_t*)0x7fff001ff08a = t829;
    *(uint8_t*)0x7fff001ff089 = t830;
    *(uint64_t*)0x7fff001ff088 = v13132;

    // 0x1805ef744: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff077 = t1108;
    *(uint8_t*)0x7fff001ff076 = t1109;
    *(uint8_t*)0x7fff001ff075 = t1110;
    *(uint8_t*)0x7fff001ff074 = t1111;
    *(uint8_t*)0x7fff001ff073 = t1112;
    *(uint8_t*)0x7fff001ff072 = t1113;
    *(uint8_t*)0x7fff001ff071 = t1114;
    *(uint64_t*)0x7fff001ff070 = v13198;

    // 0x1805ef75a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1115;
    *(uint8_t*)0x7fff001fed3e = t1116;
    *(uint8_t*)0x7fff001fed3d = t1117;
    *(uint8_t*)0x7fff001fed3c = t1118;
    *(uint8_t*)0x7fff001fed3b = t1119;
    *(uint8_t*)0x7fff001fed3a = t1120;
    *(uint8_t*)0x7fff001fed39 = t1121;
    *(uint64_t*)0x7fff001fed38 = v13220;

    // 0x1805ef80c: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x1805ef822: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xd3;
    *(uint8_t*)0x7fff001fed66 = 0x3f;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x1f;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x69;
    *(uint8_t*)0x7fff001fed61 = 0xe2;
    *(uint64_t*)0x7fff001fed60 = v13385;

    // 0x1805ef845: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13484;

    // 0x1805ef897: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6569b21fdfb42fa;

    // 0x1805ef8a7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13609;

    // 0x1805ef8d0: mov ecx, esi
    *(bytes<0>*)<sym> = t1122;

    // 0x1805ef8dc: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v13678;

    // 0x1805efa0b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14024;

    // 0x1805efa25: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14058;

    // 0x1805efa79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c301815559510fa;

    // 0x1805efa8c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14173;

    // 0x1805efac9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0xdc;
    *(uint8_t*)0x7fff001fed44 = 0x8;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xb9;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v14250;

    // 0x1805efadc: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14075;

    // 0x1805efba7: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14508;

    // 0x1805efbc1: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13813;

    // 0x1805efbf7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x57d10f56aab842d2;

    // 0x1805efc0a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14628;

    // 0x1805efc41: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0x46;
    *(uint8_t*)0x7fff001fed4c = 0xa0;
    *(uint8_t*)0x7fff001fed4b = 0x7a;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0x4d;
    *(uint64_t*)0x7fff001fed48 = v14703;

    // 0x1805efcea: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x49;
    *(uint8_t*)0x7fff001fed86 = 0x24;
    *(uint8_t*)0x7fff001fed85 = 0x91;
    *(uint8_t*)0x7fff001fed84 = 0x12;
    *(uint8_t*)0x7fff001fed83 = 0x8d;
    *(uint8_t*)0x7fff001fed82 = 0x7e;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v14884;

    // 0x1805efd31: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0xf3;
    *(uint8_t*)0x7fff001fed8d = 0xa6;
    *(uint8_t*)0x7fff001fed8c = 0x93;
    *(uint8_t*)0x7fff001fed8b = 0x64;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v14968;

    // 0x1805efdc1: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15134;

    // 0x1805efdd2: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xd0;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0xd1;
    *(uint8_t*)0x7fff001fed54 = 0x3e;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0xd;
    *(uint8_t*)0x7fff001fed51 = 0x8b;
    *(uint64_t*)0x7fff001fed50 = v15163;

    // 0x1805efe7c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15231;

    // 0x1805effaf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4aa678b50a50ad2c;

    // 0x1805effc6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15776;

    // 0x1805f0034: cmp rdi, rdx
    *(bytes<0>*)<sym> = v15878;

    // 0x1805f003d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f0098: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t1123;
    *(uint8_t*)0x7fff001fee16 = t1124;
    *(uint8_t*)0x7fff001fee15 = t1125;
    *(uint8_t*)0x7fff001fee14 = t1126;
    *(uint8_t*)0x7fff001fee13 = t1127;
    *(uint8_t*)0x7fff001fee12 = t1128;
    *(uint8_t*)0x7fff001fee11 = t1129;
    *(uint64_t*)0x7fff001fee10 = v16022;

    // 0x1805f00a0: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t1123;
    *(uint8_t*)0x7fff001fee46 = t1124;
    *(uint8_t*)0x7fff001fee45 = t1125;
    *(uint8_t*)0x7fff001fee44 = t1126;
    *(uint8_t*)0x7fff001fee43 = t1127;
    *(uint8_t*)0x7fff001fee42 = t1128;
    *(uint8_t*)0x7fff001fee41 = t1129;
    *(uint64_t*)0x7fff001fee40 = v16022;

    // 0x1805f00a3: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1130;
    *(uint8_t*)0x7fff001fee4e = t1131;
    *(uint8_t*)0x7fff001fee4d = t1132;
    *(uint8_t*)0x7fff001fee4c = t1133;
    *(uint8_t*)0x7fff001fee4b = t828;
    *(uint8_t*)0x7fff001fee4a = t829;
    *(uint8_t*)0x7fff001fee49 = t830;
    *(uint64_t*)0x7fff001fee48 = v15813;

    // 0x1805f00b4: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16063;

    // 0x1805f00d5: cmp rbx, 2
    *(bytes<0>*)<sym> = t1134;

    // 0x1805f00d9: mov r15d, r12d
    *(bytes<0>*)<sym> = t1135;

    // 0x1805f00dc: adc r15d, 0
    *(bytes<0>*)<sym> = t1136;

    // 0x1805f01a6: cmp r10, r8
    *(bytes<0>*)<sym> = t1137;

    // 0x1805f01a9: adc ebx, r12d
    *(bytes<0>*)<sym> = t1138;

    // 0x1805f01f9: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0xea;
    *(uint8_t*)0x7fff001feebe = 0xe5;
    *(uint8_t*)0x7fff001feebd = 0xb;
    *(uint8_t*)0x7fff001feebc = 0xb2;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x37;
    *(uint8_t*)0x7fff001feeb9 = 0x90;
    *(uint64_t*)0x7fff001feeb8 = v16480;

    // 0x1805f02cf: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16669;

    // 0x1805f031c: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t1139;
    *(uint8_t*)0x7fff001feec6 = t1140;
    *(uint8_t*)0x7fff001feec5 = t1141;
    *(uint8_t*)0x7fff001feec4 = t1142;
    *(uint8_t*)0x7fff001feec3 = t1143;
    *(uint8_t*)0x7fff001feec2 = t1144;
    *(uint8_t*)0x7fff001feec1 = t1145;
    *(uint64_t*)0x7fff001feec0 = v16791;

    // 0x1805f0373: mov qword ptr [r11 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v16884;

    // 0x1805f038f: mov qword ptr [r11 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v16919;

    // 0x1805f03a0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1146;
    *(uint8_t*)0x7fff001fefb6 = t1147;
    *(uint8_t*)0x7fff001fefb5 = t1148;
    *(uint8_t*)0x7fff001fefb4 = t1149;
    *(uint8_t*)0x7fff001fefb3 = t1150;
    *(uint8_t*)0x7fff001fefb2 = t1151;
    *(uint8_t*)0x7fff001fefb1 = t1152;
    *(uint64_t*)0x7fff001fefb0 = v16948;

    // 0x1805f040f: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v17071;

    // 0x1805f0420: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v17092;

    // 0x1805f043b: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v17115;

    // 0x18039f34f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x18039f354;

    // 0x18039f35c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x18039f361;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t1153;
    *(uint8_t*)0x7fff001feff6 = t1154;
    *(uint8_t*)0x7fff001feff5 = t1155;
    *(uint8_t*)0x7fff001feff4 = t1156;
    *(uint8_t*)0x7fff001feff3 = t1157;
    *(uint8_t*)0x7fff001feff2 = t1158;
    *(uint8_t*)0x7fff001feff1 = t1159;
    *(uint64_t*)0x7fff001feff0 = v17314;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t1160;
    *(uint8_t*)0x7fff001fefee = t1161;
    *(uint8_t*)0x7fff001fefed = t1162;
    *(uint8_t*)0x7fff001fefec = t1163;
    *(uint8_t*)0x7fff001fefeb = t1164;
    *(uint8_t*)0x7fff001fefea = t1165;
    *(uint8_t*)0x7fff001fefe9 = t1166;
    *(uint64_t*)0x7fff001fefe8 = v17318;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17328;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v17334;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1167;
    *(uint8_t*)0x7fff001fefd6 = t1168;
    *(uint8_t*)0x7fff001fefd5 = t1169;
    *(uint8_t*)0x7fff001fefd4 = t1170;
    *(uint8_t*)0x7fff001fefd3 = t828;
    *(uint8_t*)0x7fff001fefd2 = t829;
    *(uint8_t*)0x7fff001fefd1 = t830;
    *(uint64_t*)0x7fff001fefd0 = v17292;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t1171;
    *(uint8_t*)0x7fff001fefce = t1172;
    *(uint8_t*)0x7fff001fefcd = t1173;
    *(uint8_t*)0x7fff001fefcc = t1174;
    *(uint8_t*)0x7fff001fefcb = t1175;
    *(uint8_t*)0x7fff001fefca = t1176;
    *(uint8_t*)0x7fff001fefc9 = t1177;
    *(uint64_t*)0x7fff001fefc8 = v17326;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xfebfde31737ec06c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = 0x20;
```
