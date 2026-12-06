# Devirtualized pseudocode — chain driver_140435fcf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435fcf` |
| seed | `0xdafdc113de1fddd8` |
| insns_emulated | `4000` |
| expected_insns | `834` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141ccd2d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3117 |
| raw mem_writes | 7046 |
| stmts after lifting | 10163 |
| constant-only writes before fold | 7207 |
| constant-only writes after fold  | 7207 |
| byte-stores coalesced | 741 |
| stmts killed by DCE | 5888 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xf0727b9d7ad23aae
   rcx = 0x8ea9845e01e725b6
   rdx = 0x26c6d633edcee2b5
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb60
   rip = 0x141ccd2db
```

## CSE common sub-expressions

```
    t1 = (v3246 - v2833)
    t2 = (v3259 - v2841)
    t3 = (v3269 + v3276)
    t4 = (v3300 + v3292)
    t5 = (v3360 + v3147)
    t6 = -(v3367)
    t7 = (v3369 + v2821)
    t8 = (v3377 + 0xffffffffffffff18)
    t9 = (v3393 + v3385)
   t10 = (v3360 + v3276)
   t11 = (v3447 - v3310)
   t12 = (v3463 + v3455)
   t13 = (v3483 + v3310)
   t14 = (v3491 + v3501)
   t15 = (v4131 ^ v4129)
   t16 = (v4133 * v4129)
   t17 = (v4144 >> 0x3c)
   t18 = (v4153 >> 0x20)
   t19 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t20 = (v4162 ^ v4140)
   t21 = (v4178 ^ v4176)
   t22 = (v4180 * v4176)
   t23 = (v4191 >> 0x3c)
   t24 = (v4200 >> 0x20)
   t25 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t26 = (v4169 * v4129)
   t27 = (v4209 ^ v4187)
   t28 = (v4220 * v4176)
   t29 = (v4233 ^ v4231)
   t30 = (v4235 * v4231)
   t31 = (v4246 >> 0x3c)
   t32 = (v4255 >> 0x20)
   t33 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
   t34 = (v4264 ^ v4242)
   t35 = (v4271 * v4231)
   t36 = (v4278 ^ v4216)
   t37 = (v4289 ^ v4282)
   t38 = (v4300 ^ v4298)
   t39 = (v4302 * v4298)
   t40 = (v4313 >> 0x3c)
   t41 = (v4322 >> 0x20)
   t42 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t43 = (v4331 ^ v4309)
   t44 = (v4338 * v4298)
   t45 = (v4345 ^ v4216)
   t46 = (v4356 ^ v4349)
   t47 = (v4227 ^ v4216)
   t48 = (v4383 + v4365)
   t49 = (v4358 | v4291)
   t50 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t51 = (v4521 ^ v4519)
   t52 = (v4523 * v4519)
   t53 = (v4534 >> 0x3c)
   t54 = (v4543 >> 0x20)
   t55 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t56 = (v4552 ^ v4530)
   t57 = (v4572 * v4519)
   t58 = (v4579 ^ v4216)
   t59 = concat(0x0, ((v4605 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4649)
   t61 = (v4385 * v4650)
   t62 = (v4701 - v4697)
   t63 = (v4711 + v4703)
   t64 = (v4735 ^ v4733)
   t65 = (v4737 * v4733)
   t66 = (v4748 >> 0x3c)
   t67 = (v4757 >> 0x20)
   t68 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
   t69 = (v4766 ^ v4744)
   t70 = (v4782 ^ v4780)
   t71 = (v4784 * v4780)
   t72 = (v4795 >> 0x3c)
   t73 = (v4804 >> 0x20)
   t74 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t75 = (v4773 * v4733)
   t76 = (v4813 ^ v4791)
   t77 = (v4824 * v4780)
   t78 = (v4831 ^ v4820)
   t79 = (v4844 ^ v4842)
   t80 = (v4846 * v4842)
   t81 = (v4857 >> 0x3c)
   t82 = (v4866 >> 0x20)
   t83 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
   t84 = (v4882 ^ v4835)
   t85 = (v4875 ^ v4853)
   t86 = (v4891 * v4842)
   t87 = (v4898 ^ v4820)
   t88 = (v4909 ^ v4902)
   t89 = (v4911 | v4884)
   t90 = (v4927 ^ v4925)
   t91 = (v4929 * v4925)
   t92 = (v4940 >> 0x3c)
   t93 = (v4949 >> 0x20)
   t94 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
   t95 = (v4958 ^ v4936)
   t96 = (v4965 * v4925)
   t97 = (v4972 ^ v4820)
   t98 = (v4983 ^ v4976)
   t99 = (v5016 - v4725)
  t100 = (v4985 | v4918)
  t101 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
  t102 = (v4127 ^ v5046)
  t103 = (v5048 * v5046)
  t104 = (v5059 >> 0x3c)
  t105 = (v5068 >> 0x20)
  t106 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t107 = zext<?>(v5084)
  t108 = (v5077 ^ v5055)
  t109 = (v5103 * v5046)
  t110 = (v5110 ^ v4820)
  t111 = (v5132 - v4725)
  t112 = (v5134 - v5026)
  t113 = (v5150 + v5142)
  t114 = (v5152 * v5085)
  t115 = (v5026 + v5160)
  t116 = (v5175 + v4725)
  t117 = (v5196 - v5188)
  t118 = (v5188 + v5219)
  t119 = (v5233 ^ v5231)
  t120 = (v5235 * v5231)
  t121 = (v5246 >> 0x3c)
  t122 = (v5255 >> 0x20)
  t123 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
  t124 = (v5271 - v5223)
  t125 = (v5264 ^ v5242)
  t126 = (v5281 * v5231)
  t127 = (v5294 ^ v5292)
  t128 = (v5296 * v5292)
  t129 = (v5307 >> 0x3c)
  t130 = (v5316 >> 0x20)
  t131 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
  t132 = (v5325 ^ v5303)
  t133 = (v5332 * v5292)
  t134 = (v5288 ^ v5339)
  t135 = (v5350 ^ v5343)
  t136 = (v5361 ^ v5359)
  t137 = (v5363 * v5359)
  t138 = (v5374 >> 0x3c)
  t139 = (v5383 >> 0x20)
  t140 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t141 = (v5392 ^ v5370)
  t142 = (v5399 * v5359)
  t143 = (v5406 ^ v5339)
  t144 = (v5417 ^ v5410)
  t145 = (v5419 | v5352)
  t146 = concat(extract<63:8>(v5352), ((v5459 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v5352), (((v5459 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v5472 ^ v5470)
  t149 = (v5474 * v5470)
  t150 = (v5485 >> 0x3c)
  t151 = (v5494 >> 0x20)
  t152 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t153 = (v5503 ^ v5481)
  t154 = (v5510 * v5470)
  t155 = (v5517 ^ v5339)
  t156 = concat(0x0, ((v5536 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5543)
  t158 = zext<?>(v5546)
  t159 = (v4472 ^ v5554)
  t160 = (v5556 * v5554)
  t161 = (v5567 >> 0x3c)
  t162 = (v5576 >> 0x20)
  t163 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
  t164 = (v5585 ^ v5563)
  t165 = (v5592 * v5554)
  t166 = (v5599 ^ v5339)
  t167 = (v5603 - v4725)
  t168 = (v5610 - v5026)
  t169 = (v5618 - v5160)
  t170 = (v5626 - v5219)
  t171 = (v5650 + v5642)
  t172 = (v4725 + v4407)
  t173 = (v5660 + v5175)
  t174 = (v5668 + v5219)
  t175 = (v5692 + v5684)
  t176 = (v5652 * v5547)
  t177 = (v5694 + v5732)
  t178 = (v5755 - v5725)
  t179 = (v5778 * v5757)
  t180 = (v5784 | v4998)
  t181 = (v5786 | v5804)
  t182 = (v5815 - v5780)
  t183 = (v5823 * v5806)
  t184 = (v5725 + v5780)
  t185 = (v5843 - v5780)
  t186 = (v5835 + v5831)
  t187 = (v5845 - v5831)
  t188 = (v5861 * v5873)
  t189 = (v5891 + v5853)
  t190 = (v5938 - v5929)
  t191 = (v5948 + v5940)
  t192 = (v5960 | v5804)
  t193 = (v5967 | v5976)
  t194 = (v5987 | v5978)
  t195 = (v5950 * v5994)
  t196 = (v6003 + v6011)
  t197 = (v6135 - v6128)
  t198 = (v6137 * v5994)
  t199 = (v6145 + v6128)
  t200 = (v6223 * v6197)
  t201 = (v6207 - v6225)
  t202 = (v6229 * v5976)
  t203 = (v6215 - v6225)
  t204 = (v6225 + v6237)
  t205 = (v6241 - v6237)
  t206 = (v6197 - v6249)
  t207 = (v6172 + v6249)
  t208 = (v6257 - v6283)
  t209 = (v6265 - v6283)
  t210 = (v6273 + v6283)
  t211 = (v6331 + v6323)
  t212 = (v6315 * v5547)
  t213 = (v6333 + v6341)
  t214 = (v6386 | v5547)
  t215 = (v6388 * v3808)
  t216 = (v5771 * v6445)
  t217 = (v6465 - v6457)
  t218 = (v6433 + v6467)
  t219 = (v6475 * v5976)
  t220 = (v6489 - v6457)
  t221 = (v6496 - v6483)
  t222 = (v6512 + v6504)
  t223 = (v6453 + v6483)
  t224 = (v6530 - v6522)
  t225 = (v6532 - v6540)
  t226 = (v6546 * v5873)
  t227 = (v6483 + v6457)
  t228 = (v6558 + v6540)
  t229 = (v6566 + v6554)
  t230 = (v6635 + v6607)
  t231 = (v6637 + v6633)
  t232 = (v6667 + v6659)
  t233 = (v6669 * v6693)
  t234 = (v6677 + v6695)
  t235 = (v6685 - v6695)
  t236 = (v6715 + v6707)
  t237 = (v6597 + v4365)
  t238 = (v6769 * v6771)
  t239 = (v6777 * v6771)
  t240 = (v6783 + v6779)
  t241 = (v6805 + v6797)
  t242 = (v6797 - v6815)
  t243 = (v6827 + v6819)
  t244 = (v6829 * v6693)
  t245 = (v6819 - v6837)
  t246 = (v6841 + v6849)
  t247 = (v6841 - v6853)
  t248 = (v6865 + v6857)
  t249 = (v6879 + v6849)
  t250 = (v6887 * v6395)
  t251 = (v6773 + v6633)
  t252 = (v6907 + v6815)
  t253 = (v6915 + v6837)
  t254 = (v6923 + v6853)
  t255 = (v6939 + v6895)
  t256 = (v6955 + v6947)
  t257 = (v6957 + v5736)
  t258 = zext<?>(v7781)
  t259 = zext<?>(v7858)
  t260 = zext<?>(v7935)
  t261 = zext<?>(v8088)
  t262 = zext<?>(v8317)
  t263 = zext<?>(v8356)
  t264 = zext<?>(v8433)
  t265 = zext<?>(v8548)
  t266 = zext<?>(v8587)
  t267 = zext<?>(v8626)
  t268 = (v20600 ^ v10292)
  t269 = (v20888 ^ v10292)
  t270 = (v22430 ^ v22428)
  t271 = (v22432 * v22428)
  t272 = (v22443 >> 0x3c)
  t273 = (v22463 >> 0x20)
  t274 = (v22465 >> (zext<64>(extract<7:0>(v22445)) & 0x3f))
  t275 = (v22472 ^ v22439)
  t276 = (v22312 ^ v22486)
  t277 = (v22490 * v22486)
  t278 = (v22501 >> 0x3c)
  t279 = (v22510 >> 0x20)
  t280 = (v22512 >> (zext<64>(extract<7:0>(v22503)) & 0x3f))
  t281 = (v22479 * v22428)
  t282 = (v22519 ^ v22497)
  t283 = (v22530 * v22486)
  t284 = (v22543 ^ v22541)
  t285 = (v22547 * v22541)
  t286 = (v22558 >> 0x3c)
  t287 = (v22567 >> 0x20)
  t288 = (v22569 >> (zext<64>(extract<7:0>(v22560)) & 0x3f))
  t289 = (v22576 ^ v22554)
  t290 = (v22583 * v22541)
  t291 = (v22590 ^ v22537)
  t292 = (v22601 ^ v22594)
  t293 = (v22612 ^ v22610)
  t294 = (v22614 * v22610)
  t295 = (v22625 >> 0x3c)
  t296 = (v22634 >> 0x20)
  t297 = (v22636 >> (zext<64>(extract<7:0>(v22627)) & 0x3f))
  t298 = (v22643 ^ v22621)
  t299 = (v22650 * v22610)
  t300 = (v22657 ^ v22537)
  t301 = (v22668 ^ v22661)
  t302 = (v22526 ^ v22537)
  t303 = (v22695 + v22677)
  t304 = (v22670 | v22603)
  t305 = concat(0x0, ((v22717 == 1) ? 0x1 : 0x0))
  t306 = (v22723 ^ v22721)
  t307 = (v22727 * v22721)
  t308 = (v22738 >> 0x3c)
  t309 = (v22747 >> 0x20)
  t310 = (v22749 >> (zext<64>(extract<7:0>(v22740)) & 0x3f))
  t311 = (v22756 ^ v22734)
  t312 = (v22763 * v22721)
  t313 = (v22770 ^ v22537)
  t314 = concat(0x0, ((v22789 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v22795)
  t316 = (v22818 ^ v22816)
  t317 = (v22820 * v22816)
  t318 = (v22831 >> 0x3c)
  t319 = (v22840 >> 0x20)
  t320 = (v22842 >> (zext<64>(extract<7:0>(v22833)) & 0x3f))
  t321 = (v22849 ^ v22827)
  t322 = (v22865 ^ v22863)
  t323 = (v22867 * v22863)
  t324 = (v22878 >> 0x3c)
  t325 = (v22887 >> 0x20)
  t326 = (v22889 >> (zext<64>(extract<7:0>(v22880)) & 0x3f))
  t327 = (v22856 * v22816)
  t328 = (v22896 ^ v22874)
  t329 = (v22907 * v22863)
  t330 = (v22903 ^ v22914)
  t331 = (v22927 ^ v22925)
  t332 = (v22929 * v22925)
  t333 = (v22940 >> 0x3c)
  t334 = (v22949 >> 0x20)
  t335 = (v22951 >> (zext<64>(extract<7:0>(v22942)) & 0x3f))
  t336 = (v22965 ^ v22918)
  t337 = (v22958 ^ v22936)
  t338 = (v22974 * v22925)
  t339 = (v22981 ^ v22914)
  t340 = (v22992 ^ v22985)
  t341 = (v22697 * v22803)
  t342 = (v23025 - v23001)
  t343 = (v22994 | v22967)
  t344 = concat(extract<63:8>(v23039), ((v23044 == 1) ? 0x1 : 0x0))
  t345 = (v23050 ^ v23048)
  t346 = (v23063 * v23048)
  t347 = (v23074 >> 0x3c)
  t348 = (v23083 >> 0x20)
  t349 = (v23085 >> (zext<64>(extract<7:0>(v23076)) & 0x3f))
  t350 = (v23092 ^ v23070)
  t351 = (v23099 * v23048)
  t352 = concat(0x0, (0x1 & ((v23044 == 1) ? 0x1 : 0x0)))
  t353 = (v23106 ^ v22914)
  t354 = concat(0x0, ((v23139 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v23146)
  t356 = (v23151 ^ v23149)
  t357 = (v23153 * v23149)
  t358 = (v23164 >> 0x3c)
  t359 = (v23173 >> 0x20)
  t360 = (v23175 >> (zext<64>(extract<7:0>(v23166)) & 0x3f))
  t361 = zext<?>(v23189)
  t362 = (v23182 ^ v23160)
  t363 = (v23208 * v23149)
  t364 = (v23215 ^ v22914)
  t365 = (v23035 + v23001)
  t366 = (v23219 - v23226)
  t367 = (v23242 + v23234)
  t368 = (v23256 ^ v23252)
  t369 = (v23258 * v23252)
  t370 = (v23269 >> 0x3c)
  t371 = (v23278 >> 0x20)
  t372 = (v23280 >> (zext<64>(extract<7:0>(v23271)) & 0x3f))
  t373 = (v23244 * v23190)
  t374 = (v23294 + v23226)
  t375 = (v23287 ^ v23265)
  t376 = (v23306 * v23252)
  t377 = (v23319 ^ v23317)
  t378 = (v23321 * v23317)
  t379 = (v23332 >> 0x3c)
  t380 = (v23341 >> 0x20)
  t381 = (v23343 >> (zext<64>(extract<7:0>(v23334)) & 0x3f))
  t382 = (v23350 ^ v23328)
  t383 = (v23357 * v23317)
  t384 = (v23364 ^ v23313)
  t385 = (v23377 ^ v23375)
  t386 = (v23379 * v23375)
  t387 = (v23390 >> 0x3c)
  t388 = (v23399 >> 0x20)
  t389 = (v23401 >> (zext<64>(extract<7:0>(v23392)) & 0x3f))
  t390 = (v23415 ^ v23368)
  t391 = (v23408 ^ v23386)
  t392 = (v23424 * v23375)
  t393 = (v23431 ^ v23313)
  t394 = (v23442 ^ v23435)
  t395 = (v23486 - v23298)
  t396 = (v23444 | v23417)
  t397 = concat(0x0, ((v23518 == 1) ? 0x1 : 0x0))
  t398 = (v23537 ^ v23533)
  t399 = (v23539 * v23533)
  t400 = (v23550 >> 0x3c)
  t401 = (v23559 >> 0x20)
  t402 = (v23561 >> (zext<64>(extract<7:0>(v23552)) & 0x3f))
  t403 = concat(0x0, (((v23518 == 1) ? 0x1 : 0x0) & 0x1))
  t404 = (v23568 ^ v23546)
  t405 = (v23582 * v23533)
  t406 = (v23589 ^ v23313)
  t407 = (v23600 ^ v23593)
  t408 = concat(0x0, ((v23614 == 1) ? 0x1 : 0x0))
  t409 = (v23633 ^ v23631)
  t410 = (v23635 * v23631)
  t411 = (v23646 >> 0x3c)
  t412 = (v23655 >> 0x20)
  t413 = (v23657 >> (zext<64>(extract<7:0>(v23648)) & 0x3f))
  t414 = zext<?>(v23672)
  t415 = zext<?>(v23675)
  t416 = (v23664 ^ v23642)
  t417 = (v23694 * v23631)
  t418 = (v23701 ^ v23313)
  t419 = (v23705 - v23298)
  t420 = (v23712 - v23509)
  t421 = (v23770 + v23720)
  t422 = (v23772 * v23676)
  t423 = (v23509 + v23925)
  t424 = (v23940 + v23298)
  t425 = (v23950 - v23942)
  t426 = extract<63:56>(v2048)
  t427 = extract<55:48>(v2048)
  t428 = extract<47:40>(v2048)
  t429 = extract<39:32>(v2048)
  t430 = extract<31:24>(v2048)
  t431 = extract<23:16>(v2048)
  t432 = extract<15:8>(v2048)
  t433 = extract<63:56>(v2050)
  t434 = extract<55:48>(v2050)
  t435 = extract<47:40>(v2050)
  t436 = extract<39:32>(v2050)
  t437 = extract<31:24>(v2050)
  t438 = extract<23:16>(v2050)
  t439 = extract<15:8>(v2050)
  t440 = extract<63:56>(v2054)
  t441 = extract<55:48>(v2054)
  t442 = extract<47:40>(v2054)
  t443 = extract<39:32>(v2054)
  t444 = extract<31:24>(v2054)
  t445 = extract<23:16>(v2054)
  t446 = extract<15:8>(v2054)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2056)
  t455 = extract<55:48>(v2056)
  t456 = extract<47:40>(v2056)
  t457 = extract<39:32>(v2056)
  t458 = extract<31:24>(v2056)
  t459 = extract<23:16>(v2056)
  t460 = extract<15:8>(v2056)
  t461 = extract<63:56>(v2051)
  t462 = extract<55:48>(v2051)
  t463 = extract<47:40>(v2051)
  t464 = extract<39:32>(v2051)
  t465 = extract<31:24>(v2051)
  t466 = extract<23:16>(v2051)
  t467 = extract<15:8>(v2051)
  t468 = extract<63:56>(v2053)
  t469 = extract<55:48>(v2053)
  t470 = extract<47:40>(v2053)
  t471 = extract<39:32>(v2053)
  t472 = extract<31:24>(v2053)
  t473 = extract<23:16>(v2053)
  t474 = extract<15:8>(v2053)
  t475 = extract<63:56>(v2055)
  t476 = extract<55:48>(v2055)
  t477 = extract<47:40>(v2055)
  t478 = extract<39:32>(v2055)
  t479 = extract<31:24>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2403)
  t489 = extract<55:48>(v2403)
  t490 = extract<47:40>(v2403)
  t491 = extract<39:32>(v2403)
  t492 = extract<31:24>(v2403)
  t493 = extract<23:16>(v2403)
  t494 = extract<15:8>(v2403)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2049)
  t503 = extract<55:48>(v2049)
  t504 = extract<47:40>(v2049)
  t505 = extract<39:32>(v2049)
  t506 = extract<31:24>(v2049)
  t507 = extract<23:16>(v2049)
  t508 = extract<15:8>(v2049)
  t509 = extract<63:56>(v3147)
  t510 = extract<55:48>(v3147)
  t511 = extract<47:40>(v3147)
  t512 = extract<39:32>(v3147)
  t513 = extract<31:24>(v3147)
  t514 = extract<23:16>(v3147)
  t515 = extract<15:8>(v3147)
  t516 = extract<63:56>(v3505)
  t517 = extract<55:48>(v3505)
  t518 = extract<47:40>(v3505)
  t519 = extract<39:32>(v3505)
  t520 = extract<31:24>(v3505)
  t521 = extract<23:16>(v3505)
  t522 = extract<15:8>(v3505)
  t523 = extract<63:56>(v3808)
  t524 = extract<55:48>(v3808)
  t525 = extract<47:40>(v3808)
  t526 = extract<39:32>(v3808)
  t527 = extract<31:24>(v3808)
  t528 = extract<23:16>(v3808)
  t529 = extract<15:8>(v3808)
  t530 = extract<63:56>(v4365)
  t531 = extract<55:48>(v4365)
  t532 = extract<47:40>(v4365)
  t533 = extract<39:32>(v4365)
  t534 = extract<31:24>(v4365)
  t535 = extract<23:16>(v4365)
  t536 = extract<15:8>(v4365)
  t537 = extract<63:56>(v4420)
  t538 = extract<55:48>(v4420)
  t539 = extract<47:40>(v4420)
  t540 = extract<39:32>(v4420)
  t541 = extract<31:24>(v4420)
  t542 = extract<23:16>(v4420)
  t543 = extract<15:8>(v4420)
  t544 = extract<63:56>(v4433)
  t545 = extract<55:48>(v4433)
  t546 = extract<47:40>(v4433)
  t547 = extract<39:32>(v4433)
  t548 = extract<31:24>(v4433)
  t549 = extract<23:16>(v4433)
  t550 = extract<15:8>(v4433)
  t551 = extract<63:56>(v4446)
  t552 = extract<55:48>(v4446)
  t553 = extract<47:40>(v4446)
  t554 = extract<39:32>(v4446)
  t555 = extract<31:24>(v4446)
  t556 = extract<23:16>(v4446)
  t557 = extract<15:8>(v4446)
  t558 = extract<63:56>(v4474)
  t559 = extract<55:48>(v4474)
  t560 = extract<47:40>(v4474)
  t561 = extract<39:32>(v4474)
  t562 = extract<31:24>(v4474)
  t563 = extract<23:16>(v4474)
  t564 = extract<15:8>(v4474)
  t565 = (v4583 - v4590)
  t566 = (extract<31:0>(v4607) & extract<31:0>(v4517))
  t567 = extract<63:56>(v4650)
  t568 = extract<55:48>(v4650)
  t569 = extract<47:40>(v4650)
  t570 = extract<39:32>(v4650)
  t571 = extract<31:24>(v4649)
  t572 = extract<23:16>(v4649)
  t573 = extract<15:8>(v4649)
  t574 = (extract<31:0>(v5044) & 0x1)
  t575 = extract<63:56>(v5085)
  t576 = extract<55:48>(v5085)
  t577 = extract<47:40>(v5085)
  t578 = extract<39:32>(v5085)
  t579 = extract<31:24>(v5084)
  t580 = extract<23:16>(v5084)
  t581 = extract<15:8>(v5084)
  t582 = extract<63:56>(v5114)
  t583 = extract<55:48>(v5114)
  t584 = extract<47:40>(v5114)
  t585 = extract<39:32>(v5114)
  t586 = extract<31:24>(v5114)
  t587 = extract<23:16>(v5114)
  t588 = extract<15:8>(v5114)
  t589 = extract<63:56>(v5175)
  t590 = extract<55:48>(v5175)
  t591 = extract<47:40>(v5175)
  t592 = extract<39:32>(v5175)
  t593 = extract<31:24>(v5175)
  t594 = extract<23:16>(v5175)
  t595 = extract<15:8>(v5175)
  t596 = (v5521 - v5528)
  t597 = (((v5459 == 1) ? 0x1 : 0x0) & 0x1)
  t598 = zext<?>(v5542)
  t599 = (extract<31:0>(v5540) & v5543)
  t600 = extract<63:56>(v5736)
  t601 = extract<55:48>(v5736)
  t602 = extract<47:40>(v5736)
  t603 = extract<39:32>(v5736)
  t604 = extract<31:24>(v5736)
  t605 = extract<23:16>(v5736)
  t606 = extract<15:8>(v5736)
  t607 = extract<63:56>(v5786)
  t608 = extract<55:48>(v5786)
  t609 = extract<47:40>(v5786)
  t610 = extract<39:32>(v5786)
  t611 = extract<31:24>(v5786)
  t612 = extract<23:16>(v5786)
  t613 = extract<15:8>(v5786)
  t614 = extract<63:56>(v5873)
  t615 = extract<55:48>(v5873)
  t616 = extract<47:40>(v5873)
  t617 = extract<39:32>(v5873)
  t618 = extract<31:24>(v5546)
  t619 = extract<23:16>(v5546)
  t620 = extract<15:8>(v5546)
  t621 = extract<63:56>(v5895)
  t622 = extract<55:48>(v5895)
  t623 = extract<47:40>(v5895)
  t624 = extract<39:32>(v5895)
  t625 = extract<31:24>(v5895)
  t626 = extract<23:16>(v5895)
  t627 = extract<15:8>(v5895)
  t628 = extract<63:56>(v6015)
  t629 = extract<55:48>(v6015)
  t630 = extract<47:40>(v6015)
  t631 = extract<39:32>(v6015)
  t632 = extract<31:24>(v6015)
  t633 = extract<23:16>(v6015)
  t634 = extract<15:8>(v6015)
  t635 = extract<63:56>(v6149)
  t636 = extract<55:48>(v6149)
  t637 = extract<47:40>(v6149)
  t638 = extract<39:32>(v6149)
  t639 = extract<31:24>(v6149)
  t640 = extract<23:16>(v6149)
  t641 = extract<15:8>(v6149)
  t642 = extract<63:56>(v6345)
  t643 = extract<55:48>(v6345)
  t644 = extract<47:40>(v6345)
  t645 = extract<39:32>(v6345)
  t646 = extract<31:24>(v6345)
  t647 = extract<23:16>(v6345)
  t648 = extract<15:8>(v6345)
  t649 = extract<63:56>(v6401)
  t650 = extract<55:48>(v6401)
  t651 = extract<47:40>(v6401)
  t652 = extract<39:32>(v6401)
  t653 = extract<31:24>(v6401)
  t654 = extract<23:16>(v6401)
  t655 = extract<15:8>(v6401)
  t656 = extract<63:56>(v6574)
  t657 = extract<55:48>(v6574)
  t658 = extract<47:40>(v6574)
  t659 = extract<39:32>(v6574)
  t660 = extract<31:24>(v6574)
  t661 = extract<23:16>(v6574)
  t662 = extract<15:8>(v6574)
  t663 = extract<63:56>(v6731)
  t664 = extract<55:48>(v6731)
  t665 = extract<47:40>(v6731)
  t666 = extract<39:32>(v6731)
  t667 = extract<31:24>(v6731)
  t668 = extract<23:16>(v6731)
  t669 = extract<15:8>(v6731)
  t670 = extract<63:56>(v6750)
  t671 = extract<55:48>(v6750)
  t672 = extract<47:40>(v6750)
  t673 = extract<39:32>(v6750)
  t674 = extract<31:24>(v6750)
  t675 = extract<23:16>(v6750)
  t676 = extract<15:8>(v6750)
  t677 = extract<63:56>(v7001)
  t678 = extract<55:48>(v7001)
  t679 = extract<47:40>(v7001)
  t680 = extract<39:32>(v7001)
  t681 = extract<31:24>(v7001)
  t682 = extract<23:16>(v7001)
  t683 = extract<15:8>(v7001)
  t684 = extract<63:56>(v7007)
  t685 = extract<55:48>(v7007)
  t686 = extract<47:40>(v7007)
  t687 = extract<39:32>(v7007)
  t688 = extract<31:24>(v7007)
  t689 = extract<23:16>(v7007)
  t690 = extract<15:8>(v7007)
  t691 = extract<63:56>(v7013)
  t692 = extract<55:48>(v7013)
  t693 = extract<47:40>(v7013)
  t694 = extract<39:32>(v7013)
  t695 = extract<31:24>(v7013)
  t696 = extract<23:16>(v7013)
  t697 = extract<15:8>(v7013)
  t698 = extract<63:56>(v7021)
  t699 = extract<55:48>(v7021)
  t700 = extract<47:40>(v7021)
  t701 = extract<39:32>(v7021)
  t702 = extract<31:24>(v7021)
  t703 = extract<23:16>(v7021)
  t704 = extract<15:8>(v7021)
  t705 = extract<63:56>(v7033)
  t706 = extract<55:48>(v7033)
  t707 = extract<47:40>(v7033)
  t708 = extract<39:32>(v7033)
  t709 = extract<31:24>(v7033)
  t710 = extract<23:16>(v7033)
  t711 = extract<15:8>(v7033)
  t712 = extract<63:56>(v7301)
  t713 = extract<55:48>(v7301)
  t714 = extract<47:40>(v7301)
  t715 = extract<39:32>(v7301)
  t716 = extract<31:24>(v7301)
  t717 = extract<23:16>(v7301)
  t718 = extract<15:8>(v7301)
  t719 = extract<63:56>(v7348)
  t720 = extract<55:48>(v7348)
  t721 = extract<47:40>(v7348)
  t722 = extract<39:32>(v7348)
  t723 = extract<31:24>(v7348)
  t724 = extract<23:16>(v7348)
  t725 = extract<15:8>(v7348)
  t726 = extract<63:56>(v7051)
  t727 = extract<55:48>(v7051)
  t728 = extract<47:40>(v7051)
  t729 = extract<39:32>(v7051)
  t730 = extract<31:24>(v7051)
  t731 = extract<23:16>(v7051)
  t732 = extract<15:8>(v7051)
  t733 = extract<63:56>(v7031)
  t734 = extract<55:48>(v7031)
  t735 = extract<47:40>(v7031)
  t736 = extract<39:32>(v7031)
  t737 = extract<31:24>(v7031)
  t738 = extract<23:16>(v7031)
  t739 = extract<15:8>(v7031)
  t740 = extract<63:56>(v7426)
  t741 = extract<55:48>(v7426)
  t742 = extract<47:40>(v7426)
  t743 = extract<39:32>(v7426)
  t744 = extract<31:24>(v7426)
  t745 = extract<23:16>(v7426)
  t746 = extract<15:8>(v7426)
  t747 = extract<63:56>(v7035)
  t748 = extract<55:48>(v7035)
  t749 = extract<47:40>(v7035)
  t750 = extract<39:32>(v7035)
  t751 = extract<31:24>(v7035)
  t752 = extract<23:16>(v7035)
  t753 = extract<15:8>(v7035)
  t754 = extract<63:56>(v7037)
  t755 = extract<55:48>(v7037)
  t756 = extract<47:40>(v7037)
  t757 = extract<39:32>(v7037)
  t758 = extract<31:24>(v7037)
  t759 = extract<23:16>(v7037)
  t760 = extract<15:8>(v7037)
  t761 = extract<63:56>(v7043)
  t762 = extract<55:48>(v7043)
  t763 = extract<47:40>(v7043)
  t764 = extract<39:32>(v7043)
  t765 = extract<31:24>(v7043)
  t766 = extract<23:16>(v7043)
  t767 = extract<15:8>(v7043)
  t768 = extract<63:56>(v7423)
  t769 = extract<55:48>(v7423)
  t770 = extract<47:40>(v7423)
  t771 = extract<39:32>(v7423)
  t772 = extract<31:24>(v7423)
  t773 = extract<23:16>(v7423)
  t774 = extract<15:8>(v7423)
  t775 = extract<63:56>(v7053)
  t776 = extract<55:48>(v7053)
  t777 = extract<47:40>(v7053)
  t778 = extract<39:32>(v7053)
  t779 = extract<31:24>(v7053)
  t780 = extract<23:16>(v7053)
  t781 = extract<15:8>(v7053)
  t782 = extract<63:56>(v7057)
  t783 = extract<55:48>(v7057)
  t784 = extract<47:40>(v7057)
  t785 = extract<39:32>(v7057)
  t786 = extract<31:24>(v7057)
  t787 = extract<23:16>(v7057)
  t788 = extract<15:8>(v7057)
  t789 = concat(v7114, v7115, v7116, v7117, v7118, v7119, v7120, v7121, v7095, v7096, v7097, v7098, v7099, v7100, v7101, v7102)
  t790 = concat(v7144, v7145, v7146, v7147, v7148, v7149, v7150, v7151, v7125, v7126, v7127, v7128, v7129, v7130, v7131, v7132)
  t791 = concat(v7185, v7186, v7187, v7188, v7189, v7190, v7191, v7192, v7174, v7175, v7176, v7177, v7178, v7179, v7180, v7181)
  t792 = concat(v7291, v7292, v7293, v7294, v7295, v7296, v7297, v7298, v7253, v7254, v7255, v7256, v7257, v7258, v7259, v7260)
  t793 = concat(v7481, v7482, v7483, v7484, v7485, v7486, v7487, v7488, v7470, v7471, v7472, v7473, v7474, v7475, v7476, v7477)
  t794 = concat(v7503, v7504, v7505, v7506, v7507, v7508, v7509, v7510, v7492, v7493, v7494, v7495, v7496, v7497, v7498, v7499)
  t795 = concat(v7544, v7545, v7546, v7547, v7548, v7549, v7550, v7551, v7525, v7526, v7527, v7528, v7529, v7530, v7531, v7532)
  t796 = concat(v7604, v7605, v7606, v7607, v7608, v7609, v7610, v7611, v7585, v7586, v7587, v7588, v7589, v7590, v7591, v7592)
  t797 = concat(v7634, v7635, v7636, v7637, v7638, v7639, v7640, v7641, v7615, v7616, v7617, v7618, v7619, v7620, v7621, v7622)
  t798 = concat(v7645, v7646, v7647, v7648, v7649, v7650, v7651, v7652, v7626, v7627, v7628, v7629, v7630, v7631, v7632, v7633)
  t799 = extract<63:56>(v8794)
  t800 = extract<55:48>(v8794)
  t801 = extract<47:40>(v8794)
  t802 = extract<39:32>(v8794)
  t803 = extract<31:24>(v8794)
  t804 = extract<23:16>(v8794)
  t805 = extract<15:8>(v8794)
  t806 = extract<63:56>(v8815)
  t807 = extract<55:48>(v8815)
  t808 = extract<47:40>(v8815)
  t809 = extract<39:32>(v8815)
  t810 = extract<31:24>(v8815)
  t811 = extract<23:16>(v8815)
  t812 = extract<15:8>(v8815)
  t813 = extract<63:56>(v8854)
  t814 = extract<55:48>(v8854)
  t815 = extract<47:40>(v8854)
  t816 = extract<39:32>(v8854)
  t817 = extract<31:24>(v8854)
  t818 = extract<23:16>(v8854)
  t819 = extract<15:8>(v8854)
  t820 = extract<63:56>(v8809)
  t821 = extract<55:48>(v8809)
  t822 = extract<47:40>(v8809)
  t823 = extract<39:32>(v8809)
  t824 = extract<31:24>(v8809)
  t825 = extract<23:16>(v8809)
  t826 = extract<15:8>(v8809)
  t827 = extract<63:56>(v8786)
  t828 = extract<55:48>(v8786)
  t829 = extract<47:40>(v8786)
  t830 = extract<39:32>(v8786)
  t831 = extract<31:24>(v8786)
  t832 = extract<23:16>(v8786)
  t833 = extract<15:8>(v8786)
  t834 = extract<63:56>(v8807)
  t835 = extract<55:48>(v8807)
  t836 = extract<47:40>(v8807)
  t837 = extract<39:32>(v8807)
  t838 = extract<31:24>(v8807)
  t839 = extract<23:16>(v8807)
  t840 = extract<15:8>(v8807)
  t841 = extract<63:56>(v8788)
  t842 = extract<55:48>(v8788)
  t843 = extract<47:40>(v8788)
  t844 = extract<39:32>(v8788)
  t845 = extract<31:24>(v8788)
  t846 = extract<23:16>(v8788)
  t847 = extract<15:8>(v8788)
  t848 = extract<63:56>(v8811)
  t849 = extract<55:48>(v8811)
  t850 = extract<47:40>(v8811)
  t851 = extract<39:32>(v8811)
  t852 = extract<31:24>(v8811)
  t853 = extract<23:16>(v8811)
  t854 = extract<15:8>(v8811)
  t855 = extract<63:56>(v8813)
  t856 = extract<55:48>(v8813)
  t857 = extract<47:40>(v8813)
  t858 = extract<39:32>(v8813)
  t859 = extract<31:24>(v8813)
  t860 = extract<23:16>(v8813)
  t861 = extract<15:8>(v8813)
  t862 = extract<63:56>(v9091)
  t863 = extract<55:48>(v9091)
  t864 = extract<47:40>(v9091)
  t865 = extract<39:32>(v9091)
  t866 = extract<31:24>(v9091)
  t867 = extract<23:16>(v9091)
  t868 = extract<15:8>(v9091)
  t869 = extract<63:56>(v9173)
  t870 = extract<55:48>(v9173)
  t871 = extract<47:40>(v9173)
  t872 = extract<39:32>(v9173)
  t873 = extract<31:24>(v9173)
  t874 = extract<23:16>(v9173)
  t875 = extract<15:8>(v9173)
  t876 = extract<63:56>(v9226)
  t877 = extract<55:48>(v9226)
  t878 = extract<47:40>(v9226)
  t879 = extract<39:32>(v9226)
  t880 = extract<31:24>(v9226)
  t881 = extract<23:16>(v9226)
  t882 = extract<15:8>(v9226)
  t883 = extract<63:56>(v9300)
  t884 = extract<55:48>(v9300)
  t885 = extract<47:40>(v9300)
  t886 = extract<39:32>(v9300)
  t887 = extract<31:24>(v9300)
  t888 = extract<23:16>(v9300)
  t889 = extract<15:8>(v9300)
  t890 = extract<63:56>(v9304)
  t891 = extract<55:48>(v9304)
  t892 = extract<47:40>(v9304)
  t893 = extract<39:32>(v9304)
  t894 = extract<31:24>(v9304)
  t895 = extract<23:16>(v9304)
  t896 = extract<15:8>(v9304)
  t897 = extract<63:56>(v9306)
  t898 = extract<55:48>(v9306)
  t899 = extract<47:40>(v9306)
  t900 = extract<39:32>(v9306)
  t901 = extract<31:24>(v9306)
  t902 = extract<23:16>(v9306)
  t903 = extract<15:8>(v9306)
  t904 = extract<63:56>(v9425)
  t905 = extract<55:48>(v9425)
  t906 = extract<47:40>(v9425)
  t907 = extract<39:32>(v9425)
  t908 = extract<31:24>(v9425)
  t909 = extract<23:16>(v9425)
  t910 = extract<15:8>(v9425)
  t911 = extract<63:56>(v9499)
  t912 = extract<55:48>(v9499)
  t913 = extract<47:40>(v9499)
  t914 = extract<39:32>(v9499)
  t915 = extract<31:24>(v9499)
  t916 = extract<23:16>(v9499)
  t917 = extract<15:8>(v9499)
  t918 = extract<63:56>(v9503)
  t919 = extract<55:48>(v9503)
  t920 = extract<47:40>(v9503)
  t921 = extract<39:32>(v9503)
  t922 = extract<31:24>(v9503)
  t923 = extract<23:16>(v9503)
  t924 = extract<15:8>(v9503)
  t925 = extract<63:56>(v9505)
  t926 = extract<55:48>(v9505)
  t927 = extract<47:40>(v9505)
  t928 = extract<39:32>(v9505)
  t929 = extract<31:24>(v9505)
  t930 = extract<23:16>(v9505)
  t931 = extract<15:8>(v9505)
  t932 = extract<63:56>(v9624)
  t933 = extract<55:48>(v9624)
  t934 = extract<47:40>(v9624)
  t935 = extract<39:32>(v9624)
  t936 = extract<31:24>(v9624)
  t937 = extract<23:16>(v9624)
  t938 = extract<15:8>(v9624)
  t939 = extract<63:56>(v9698)
  t940 = extract<55:48>(v9698)
  t941 = extract<47:40>(v9698)
  t942 = extract<39:32>(v9698)
  t943 = extract<31:24>(v9698)
  t944 = extract<23:16>(v9698)
  t945 = extract<15:8>(v9698)
  t946 = extract<63:56>(v9702)
  t947 = extract<55:48>(v9702)
  t948 = extract<47:40>(v9702)
  t949 = extract<39:32>(v9702)
  t950 = extract<31:24>(v9702)
  t951 = extract<23:16>(v9702)
  t952 = extract<15:8>(v9702)
  t953 = extract<63:56>(v9704)
  t954 = extract<55:48>(v9704)
  t955 = extract<47:40>(v9704)
  t956 = extract<39:32>(v9704)
  t957 = extract<31:24>(v9704)
  t958 = extract<23:16>(v9704)
  t959 = extract<15:8>(v9704)
  t960 = extract<63:56>(v9823)
  t961 = extract<55:48>(v9823)
  t962 = extract<47:40>(v9823)
  t963 = extract<39:32>(v9823)
  t964 = extract<31:24>(v9823)
  t965 = extract<23:16>(v9823)
  t966 = extract<15:8>(v9823)
  t967 = extract<63:56>(v9897)
  t968 = extract<55:48>(v9897)
  t969 = extract<47:40>(v9897)
  t970 = extract<39:32>(v9897)
  t971 = extract<31:24>(v9897)
  t972 = extract<23:16>(v9897)
  t973 = extract<15:8>(v9897)
  t974 = extract<63:56>(v9901)
  t975 = extract<55:48>(v9901)
  t976 = extract<47:40>(v9901)
  t977 = extract<39:32>(v9901)
  t978 = extract<31:24>(v9901)
  t979 = extract<23:16>(v9901)
  t980 = extract<15:8>(v9901)
  t981 = extract<63:56>(v9903)
  t982 = extract<55:48>(v9903)
  t983 = extract<47:40>(v9903)
  t984 = extract<39:32>(v9903)
  t985 = extract<31:24>(v9903)
  t986 = extract<23:16>(v9903)
  t987 = extract<15:8>(v9903)
  t988 = extract<63:56>(v10022)
  t989 = extract<55:48>(v10022)
  t990 = extract<47:40>(v10022)
  t991 = extract<39:32>(v10022)
  t992 = extract<31:24>(v10022)
  t993 = extract<23:16>(v10022)
  t994 = extract<15:8>(v10022)
  t995 = extract<63:56>(v10260)
  t996 = extract<55:48>(v10260)
  t997 = extract<47:40>(v10260)
  t998 = extract<39:32>(v10260)
  t999 = extract<31:24>(v10260)
  t1000 = extract<23:16>(v10260)
  t1001 = extract<15:8>(v10260)
  t1002 = extract<63:56>(v10274)
  t1003 = extract<55:48>(v10274)
  t1004 = extract<47:40>(v10274)
  t1005 = extract<39:32>(v10274)
  t1006 = extract<31:24>(v10274)
  t1007 = extract<23:16>(v10274)
  t1008 = extract<15:8>(v10274)
  t1009 = extract<63:56>(v10276)
  t1010 = extract<55:48>(v10276)
  t1011 = extract<47:40>(v10276)
  t1012 = extract<39:32>(v10276)
  t1013 = extract<31:24>(v10276)
  t1014 = extract<23:16>(v10276)
  t1015 = extract<15:8>(v10276)
  t1016 = extract<63:56>(v10292)
  t1017 = extract<55:48>(v10292)
  t1018 = extract<47:40>(v10292)
  t1019 = extract<39:32>(v10292)
  t1020 = extract<31:24>(v10292)
  t1021 = extract<23:16>(v10292)
  t1022 = extract<15:8>(v10292)
  t1023 = extract<63:56>(v20627)
  t1024 = extract<55:48>(v20627)
  t1025 = extract<47:40>(v20627)
  t1026 = extract<39:32>(v20627)
  t1027 = extract<31:24>(v20627)
  t1028 = extract<23:16>(v20627)
  t1029 = extract<15:8>(v20627)
  t1030 = extract<63:56>(v20997)
  t1031 = extract<55:48>(v20997)
  t1032 = extract<47:40>(v20997)
  t1033 = extract<39:32>(v20997)
  t1034 = extract<31:24>(v20997)
  t1035 = extract<23:16>(v20997)
  t1036 = extract<15:8>(v20997)
  t1037 = extract<63:56>(v20927)
  t1038 = extract<55:48>(v20927)
  t1039 = extract<47:40>(v20927)
  t1040 = extract<39:32>(v20927)
  t1041 = extract<31:24>(v20927)
  t1042 = extract<23:16>(v20927)
  t1043 = extract<15:8>(v20927)
  t1044 = extract<63:56>(v21161)
  t1045 = extract<55:48>(v21161)
  t1046 = extract<47:40>(v21161)
  t1047 = extract<39:32>(v21161)
  t1048 = extract<31:24>(v21161)
  t1049 = extract<23:16>(v21161)
  t1050 = extract<15:8>(v21161)
  t1051 = extract<63:56>(v21173)
  t1052 = extract<55:48>(v21173)
  t1053 = extract<47:40>(v21173)
  t1054 = extract<39:32>(v21173)
  t1055 = extract<31:24>(v21173)
  t1056 = extract<23:16>(v21173)
  t1057 = extract<15:8>(v21173)
  t1058 = extract<63:56>(v21181)
  t1059 = extract<55:48>(v21181)
  t1060 = extract<47:40>(v21181)
  t1061 = extract<39:32>(v21181)
  t1062 = extract<31:24>(v21181)
  t1063 = extract<23:16>(v21181)
  t1064 = extract<15:8>(v21181)
  t1065 = extract<63:56>(v21195)
  t1066 = extract<55:48>(v21195)
  t1067 = extract<47:40>(v21195)
  t1068 = extract<39:32>(v21195)
  t1069 = extract<31:24>(v21195)
  t1070 = extract<23:16>(v21195)
  t1071 = extract<15:8>(v21195)
  t1072 = extract<63:56>(v21213)
  t1073 = extract<55:48>(v21213)
  t1074 = extract<47:40>(v21213)
  t1075 = extract<39:32>(v21213)
  t1076 = extract<31:24>(v21213)
  t1077 = extract<23:16>(v21213)
  t1078 = extract<15:8>(v21213)
  t1079 = extract<63:56>(v22273)
  t1080 = extract<55:48>(v22273)
  t1081 = extract<47:40>(v22273)
  t1082 = extract<39:32>(v22273)
  t1083 = extract<31:24>(v22273)
  t1084 = extract<23:16>(v22273)
  t1085 = extract<15:8>(v22273)
  t1086 = extract<63:56>(v22299)
  t1087 = extract<55:48>(v22299)
  t1088 = extract<47:40>(v22299)
  t1089 = extract<39:32>(v22299)
  t1090 = extract<31:24>(v22299)
  t1091 = extract<23:16>(v22299)
  t1092 = extract<15:8>(v22299)
  t1093 = extract<63:56>(v22677)
  t1094 = extract<55:48>(v22677)
  t1095 = extract<47:40>(v22677)
  t1096 = extract<39:32>(v22677)
  t1097 = extract<31:24>(v22677)
  t1098 = extract<23:16>(v22677)
  t1099 = extract<15:8>(v22677)
  t1100 = (v22774 - v22781)
  t1101 = (extract<31:0>(v22793) & extract<31:0>(v22719))
  t1102 = extract<63:56>(v22796)
  t1103 = extract<55:48>(v22796)
  t1104 = extract<47:40>(v22796)
  t1105 = extract<39:32>(v22796)
  t1106 = extract<31:24>(v22795)
  t1107 = extract<23:16>(v22795)
  t1108 = extract<15:8>(v22795)
  t1109 = extract<63:56>(v22725)
  t1110 = extract<55:48>(v22725)
  t1111 = extract<47:40>(v22725)
  t1112 = extract<39:32>(v22725)
  t1113 = extract<31:24>(v22725)
  t1114 = extract<23:16>(v22725)
  t1115 = extract<15:8>(v22725)
  t1116 = (v23117 - v23124)
  t1117 = (0x1 & ((v23044 == 1) ? 0x1 : 0x0))
  t1118 = zext<?>(v23145)
  t1119 = (extract<31:0>(v23143) & v23146)
  t1120 = extract<63:56>(v23190)
  t1121 = extract<55:48>(v23190)
  t1122 = extract<47:40>(v23190)
  t1123 = extract<39:32>(v23190)
  t1124 = extract<31:24>(v23189)
  t1125 = extract<23:16>(v23189)
  t1126 = extract<15:8>(v23189)
  t1127 = extract<63:56>(v23513)
  t1128 = extract<55:48>(v23513)
  t1129 = extract<47:40>(v23513)
  t1130 = extract<39:32>(v23513)
  t1131 = extract<31:24>(v23513)
  t1132 = extract<23:16>(v23513)
  t1133 = extract<15:8>(v23513)
  t1134 = extract<63:56>(v23609)
  t1135 = extract<55:48>(v23609)
  t1136 = extract<47:40>(v23609)
  t1137 = extract<39:32>(v23609)
  t1138 = extract<31:24>(v23609)
  t1139 = extract<23:16>(v23609)
  t1140 = extract<15:8>(v23609)
  t1141 = (((v23518 == 1) ? 0x1 : 0x0) & 0x1)
  t1142 = zext<?>(v23671)
  t1143 = (extract<31:0>(v23629) & v23672)
  t1144 = extract<63:56>(v23676)
  t1145 = extract<55:48>(v23676)
  t1146 = extract<47:40>(v23676)
  t1147 = extract<39:32>(v23676)
  t1148 = extract<31:24>(v23675)
  t1149 = extract<23:16>(v23675)
  t1150 = extract<15:8>(v23675)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a76f86: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a07045: mov rbp, rsp
    rbp = v2809;

    // 0x142a0704f: mov r15, r12
    r15 = v2673;

    // 0x142a07052: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142a0705a: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x142a07062: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x142a0707e: mov rdi, r12
    rdi = v2848;

    // 0x142a0709b: mov r9, rsi
    r9 = v2835;

    // 0x142a0709e: mov r10, rsi
    r10 = v2835;

    // 0x142a070a8: mov rcx, r9
    rcx = v2883;

    // 0x142a070af: mov rsi, r9
    rsi = v2883;

    // 0x142a070cd: mov r9, r10
    r9 = v2874;

    // 0x142a070d7: mov rcx, r9
    rcx = v2942;

    // 0x142a070de: mov r8, r9
    r8 = v2942;

    // 0x142a07109: mov r9, r10
    r9 = v2874;

    // 0x142a0710c: mov r13, r10
    r13 = v2874;

    // 0x142a0711a: mov rcx, r9
    rcx = v3022;

    // 0x142a07121: mov r10, r9
    r10 = v3022;

    // 0x142a07128: shr r10, cl
    r10 = v3037;

    // 0x142a07135: mov rax, r8
    rax = v2978;

    // 0x142a0715c: mov r9, r13
    r9 = v3002;

    // 0x142a07166: mov rcx, r9
    rcx = v3118;

    // 0x142a0716d: mov r10, r9
    r10 = v3118;

    // 0x142a07177: mov r8, qword ptr [r15 + 0x120]
    r8 = v2057;

    // 0x142a071ba: mov rax, rsi
    rax = v3220;

    // 0x142a071c8: mov rsi, r8
    rsi = v3147;

    // 0x142a071cf: sub rsi, r11
    rsi = t1;

    // 0x142a071df: sub rsi, rbx
    rsi = t2;

    // 0x142a071e2: add rdi, rsi
    rdi = t3;

    // 0x142a071e5: sub rdi, rdx
    rdi = v3284;

    // 0x142a071f2: add rcx, rdi
    rcx = t4;

    // 0x142a071f5: imul rcx, rax
    rcx = v3302;

    // 0x142a0722d: lea r9, [rdi + r8]
    r9 = t5;

    // 0x142a07231: neg r9
    r9 = t6;

    // 0x142a07234: add r9, rbp
    r9 = t7;

    // 0x142a07237: add r9, -0xe8
    r9 = t8;

    // 0x142a07248: add r10, r9
    r10 = t9;

    // 0x142a0724b: add rdi, rsi
    rdi = t10;

    // 0x142a0724e: mov r9, r15
    r9 = v2831;

    // 0x142a07251: mov r13, qword ptr [r15 + 0xf0]
    r13 = v2406;

    // 0x142a07266: add rdi, r10
    rdi = v3403;

    // 0x142a07269: sub rdi, rdx
    rdi = v3439;

    // 0x142a0726c: sub rdi, rcx
    rdi = t11;

    // 0x142a07279: add rsi, rdi
    rsi = t12;

    // 0x142a0727c: mov rdi, rbx
    rdi = v2841;

    // 0x142a07282: add rdi, rdx
    rdi = v3475;

    // 0x142a07285: add rdi, rcx
    rdi = t13;

    // 0x142a07288: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3345;

    // 0x142a0728c: imul rsi, rbx
    rsi = v3465;

    // 0x142a07290: add rdi, rsi
    rdi = t14;

    // 0x142a072a4: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x142a072ae: mov rsi, r12
    rsi = v3535;

    // 0x142a072d3: lea r10, [r8 + rdx]
    r10 = v3526;

    // 0x142a0730b: add rdi, r11
    rdi = v3623;

    // 0x142a0730e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3220;

    // 0x142a07312: imul rsi, r15
    rsi = v3588;

    // 0x142a07329: add r8, rdx
    r8 = v3667;

    // 0x142a0732f: imul rax, rbx
    rax = v3659;

    // 0x142a07336: mov rsi, r13
    rsi = v3413;

    // 0x142a07347: mov rax, rsi
    rax = v3705;

    // 0x142a0734d: mov rcx, rax
    rcx = v3716;

    // 0x142a0739c: mov r12, r9
    r12 = v3411;

    // 0x142a0739f: add rsi, qword ptr [r9 + 0x150]
    rsi = v2403;

    // 0x142a073be: add rax, rcx
    rax = v3721;

    // 0x142a073cd: mov r11, rax
    r11 = v3847;

    // 0x142a073d3: add r11, r11
    r11 = v3867;

    // 0x142a073d6: lea rcx, [rax + rdi]
    rcx = v3863;

    // 0x142a073da: mov r10, rcx
    r10 = v3882;

    // 0x142a073dd: sub rcx, r11
    rcx = v3882;

    // 0x142a073e3: mov r9, rax
    r9 = v3847;

    // 0x142a07428: mov rcx, r9
    rcx = v4010;

    // 0x142a0742f: mov rax, qword ptr [rbp - 0x70]
    rax = v2833;

    // 0x142a07456: imul rdx, r15
    rdx = v4050;

    // 0x142a0747a: imul rsi, rbx
    rsi = v4089;

    // 0x142a07481: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142a07490: mov r10, r9
    r10 = v4127;

    // 0x142a07493: xor r10, rsi
    r10 = t15;

    // 0x142a07496: imul r10, rsi
    r10 = t16;

    // 0x142a0749a: mov rcx, r10
    rcx = v4140;

    // 0x142a0749d: shr rcx, 0x3c
    rcx = t17;

    // 0x142a074a1: mov rdx, r10
    rdx = v4140;

    // 0x142a074a4: shr rdx, 0x20
    rdx = t18;

    // 0x142a074a8: shr rdx, cl
    rdx = t19;

    // 0x142a074ab: xor rdx, r10
    rdx = t20;

    // 0x142a074b8: mov r11, r9
    r11 = v4127;

    // 0x142a074bb: xor r11, r10
    r11 = t21;

    // 0x142a074be: imul r11, r10
    r11 = t22;

    // 0x142a074c2: mov rcx, r11
    rcx = v4187;

    // 0x142a074c5: shr rcx, 0x3c
    rcx = t23;

    // 0x142a074c9: mov rdi, r11
    rdi = v4187;

    // 0x142a074cc: shr rdi, 0x20
    rdi = t24;

    // 0x142a074d0: shr rdi, cl
    rdi = t25;

    // 0x142a074d3: imul rdx, rsi
    rdx = t26;

    // 0x142a074d7: xor rdi, r11
    rdi = t27;

    // 0x142a074da: imul rdi, r10
    rdi = t28;

    // 0x142a074e8: mov r10, r9
    r10 = v4127;

    // 0x142a074eb: xor r10, rsi
    r10 = t29;

    // 0x142a074ee: imul r10, rsi
    r10 = t30;

    // 0x142a074f2: mov rcx, r10
    rcx = v4242;

    // 0x142a074f5: shr rcx, 0x3c
    rcx = t31;

    // 0x142a074f9: mov r11, r10
    r11 = v4242;

    // 0x142a074fc: shr r11, 0x20
    r11 = t32;

    // 0x142a07500: shr r11, cl
    r11 = t33;

    // 0x142a07503: xor r11, r10
    r11 = t34;

    // 0x142a07506: imul r11, rsi
    r11 = t35;

    // 0x142a0750a: xor r11, rdx
    r11 = t36;

    // 0x142a07517: xor r10, r11
    r10 = t37;

    // 0x142a07524: mov r11, r9
    r11 = v4127;

    // 0x142a07527: xor r11, rsi
    r11 = t38;

    // 0x142a0752a: imul r11, rsi
    r11 = t39;

    // 0x142a0752e: mov rcx, r11
    rcx = v4309;

    // 0x142a07531: shr rcx, 0x3c
    rcx = t40;

    // 0x142a07535: mov r14, r11
    r14 = v4309;

    // 0x142a07538: shr r14, 0x20
    r14 = t41;

    // 0x142a0753c: shr r14, cl
    r14 = t42;

    // 0x142a0753f: xor r14, r11
    r14 = t43;

    // 0x142a07542: imul r14, rsi
    r14 = t44;

    // 0x142a07546: xor r14, rdx
    r14 = t45;

    // 0x142a07553: xor rcx, r14
    rcx = t46;

    // 0x142a07556: xor rdi, rdx
    rdi = t47;

    // 0x142a0756a: add r14, rdi
    r14 = t48;

    // 0x142a0756f: or rcx, r10
    rcx = t49;

    // 0x142a07572: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a0757a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a07583: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a0758f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a0759e: mov rcx, r12
    rcx = v3806;

    // 0x142a075a8: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x142a075b0: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142a075be: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x142a075d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3505;

    // 0x142a075df: sete sil
    rsi = t50;

    // 0x142a075ed: mov rdi, r9
    rdi = v4127;

    // 0x142a075f0: xor rdi, r10
    rdi = t51;

    // 0x142a075f3: imul rdi, r10
    rdi = t52;

    // 0x142a075f7: mov rcx, rdi
    rcx = v4530;

    // 0x142a075fa: shr rcx, 0x3c
    rcx = t53;

    // 0x142a075fe: mov rbx, rdi
    rbx = v4530;

    // 0x142a07601: shr rbx, 0x20
    rbx = t54;

    // 0x142a07605: shr rbx, cl
    rbx = t55;

    // 0x142a07616: xor rbx, rdi
    rbx = t56;

    // 0x142a07619: imul rbx, r10
    rbx = t57;

    // 0x142a0761d: xor rbx, rdx
    rbx = t58;

    // 0x142a0762f: sete dl
    rdx = t59;

    // 0x142a0763c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2874;

    // 0x142a07647: mov rcx, r8
    rcx = v4620;

    // 0x142a0764e: mov rdi, r8
    rdi = v4620;

    // 0x142a07658: and edx, esi
    rdx = t60;

    // 0x142a07670: imul r14, rdx
    r14 = t61;

    // 0x142a07674: mov rax, rdi
    rax = v4679;

    // 0x142a07677: sub rax, r14
    rax = t62;

    // 0x142a07684: add rsi, rax
    rsi = t63;

    // 0x142a0768c: add rsi, r14
    rsi = v4697;

    // 0x142a07699: mov rdi, r9
    rdi = v4127;

    // 0x142a0769c: xor rdi, rax
    rdi = t64;

    // 0x142a0769f: imul rdi, rax
    rdi = t65;

    // 0x142a076a3: mov rcx, rdi
    rcx = v4744;

    // 0x142a076a6: shr rcx, 0x3c
    rcx = t66;

    // 0x142a076aa: mov rdx, rdi
    rdx = v4744;

    // 0x142a076ad: shr rdx, 0x20
    rdx = t67;

    // 0x142a076b1: shr rdx, cl
    rdx = t68;

    // 0x142a076b4: xor rdx, rdi
    rdx = t69;

    // 0x142a076c1: mov r10, r9
    r10 = v4127;

    // 0x142a076c4: xor r10, rdi
    r10 = t70;

    // 0x142a076c7: imul r10, rdi
    r10 = t71;

    // 0x142a076cb: mov rcx, r10
    rcx = v4791;

    // 0x142a076ce: shr rcx, 0x3c
    rcx = t72;

    // 0x142a076d2: mov r8, r10
    r8 = v4791;

    // 0x142a076d5: shr r8, 0x20
    r8 = t73;

    // 0x142a076d9: shr r8, cl
    r8 = t74;

    // 0x142a076dc: imul rdx, rax
    rdx = t75;

    // 0x142a076e0: xor r8, r10
    r8 = t76;

    // 0x142a076e3: imul r8, rdi
    r8 = t77;

    // 0x142a076e7: xor r8, rdx
    r8 = t78;

    // 0x142a076f4: mov rdi, r9
    rdi = v4127;

    // 0x142a076f7: xor rdi, rax
    rdi = t79;

    // 0x142a076fa: imul rdi, rax
    rdi = t80;

    // 0x142a076fe: mov rcx, rdi
    rcx = v4853;

    // 0x142a07701: shr rcx, 0x3c
    rcx = t81;

    // 0x142a07705: mov r10, rdi
    r10 = v4853;

    // 0x142a07708: shr r10, 0x20
    r10 = t82;

    // 0x142a0770c: shr r10, cl
    r10 = t83;

    // 0x142a07719: xor rcx, r8
    rcx = t84;

    // 0x142a0771c: xor r10, rdi
    r10 = t85;

    // 0x142a0771f: imul r10, rax
    r10 = t86;

    // 0x142a07723: xor r10, rdx
    r10 = t87;

    // 0x142a07730: xor rax, r10
    rax = t88;

    // 0x142a07733: or rax, rcx
    rax = t89;

    // 0x142a07740: mov r8, r9
    r8 = v4127;

    // 0x142a07743: xor r8, rdi
    r8 = t90;

    // 0x142a07746: imul r8, rdi
    r8 = t91;

    // 0x142a0774a: mov rcx, r8
    rcx = v4936;

    // 0x142a0774d: shr rcx, 0x3c
    rcx = t92;

    // 0x142a07751: mov r10, r8
    r10 = v4936;

    // 0x142a07754: shr r10, 0x20
    r10 = t93;

    // 0x142a07758: shr r10, cl
    r10 = t94;

    // 0x142a0775b: xor r10, r8
    r10 = t95;

    // 0x142a0775e: imul r10, rdi
    r10 = t96;

    // 0x142a07762: xor r10, rdx
    r10 = t97;

    // 0x142a0776f: xor rcx, r10
    rcx = t98;

    // 0x142a07772: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2837;

    // 0x142a07779: mov r11, r15
    r11 = v3643;

    // 0x142a0778d: sub rbx, rsi
    rbx = t99;

    // 0x142a07790: imul rbx, r8
    rbx = v5018;

    // 0x142a07797: or rcx, rax
    rcx = t100;

    // 0x142a0779a: sete r8b
    r8 = t101;

    // 0x142a077a8: xor r9, rax
    r9 = t102;

    // 0x142a077ab: imul r9, rax
    r9 = t103;

    // 0x142a077af: mov rcx, r9
    rcx = v5055;

    // 0x142a077b2: shr rcx, 0x3c
    rcx = t104;

    // 0x142a077b6: mov r10, r9
    r10 = v5055;

    // 0x142a077b9: shr r10, 0x20
    r10 = t105;

    // 0x142a077bd: shr r10, cl
    r10 = t106;

    // 0x142a077c0: and r8d, r11d
    r8 = t107;

    // 0x142a077c7: xor r10, r9
    r10 = t108;

    // 0x142a077ca: imul r10, rax
    r10 = t109;

    // 0x142a077ce: xor r10, rdx
    r10 = t110;

    // 0x142a077d8: mov rax, r10
    rax = v5114;

    // 0x142a077db: sub rax, rsi
    rax = t111;

    // 0x142a077de: sub rax, rbx
    rax = t112;

    // 0x142a077eb: add r9, rax
    r9 = t113;

    // 0x142a077ee: imul r9, r8
    r9 = t114;

    // 0x142a077f4: mov r10, qword ptr [rbp - 0x18]
    r10 = v3345;

    // 0x142a077fb: lea rax, [rbx + r9]
    rax = t115;

    // 0x142a07803: add rax, rsi
    rax = t116;

    // 0x142a07810: sub r8, rax
    r8 = t117;

    // 0x142a0781d: imul r8, rcx
    r8 = v5198;

    // 0x142a07821: add rax, r8
    rax = t118;

    // 0x142a0782e: mov r11, r12
    r11 = v4472;

    // 0x142a07831: xor r11, rdx
    r11 = t119;

    // 0x142a07834: imul r11, rdx
    r11 = t120;

    // 0x142a07838: mov rcx, r11
    rcx = v5242;

    // 0x142a0783b: shr rcx, 0x3c
    rcx = t121;

    // 0x142a0783f: mov r14, r11
    r14 = v5242;

    // 0x142a07842: shr r14, 0x20
    r14 = t122;

    // 0x142a07846: shr r14, cl
    r14 = t123;

    // 0x142a07853: sub rdi, rax
    rdi = t124;

    // 0x142a07856: xor r14, r11
    r14 = t125;

    // 0x142a07859: imul r14, rdx
    r14 = t126;

    // 0x142a07867: mov r11, r12
    r11 = v4472;

    // 0x142a0786a: xor r11, rdx
    r11 = t127;

    // 0x142a0786d: imul r11, rdx
    r11 = t128;

    // 0x142a07871: mov rcx, r11
    rcx = v5303;

    // 0x142a07874: shr rcx, 0x3c
    rcx = t129;

    // 0x142a07878: mov rax, r11
    rax = v5303;

    // 0x142a0787b: shr rax, 0x20
    rax = t130;

    // 0x142a0787f: shr rax, cl
    rax = t131;

    // 0x142a07882: xor rax, r11
    rax = t132;

    // 0x142a07885: imul rax, rdx
    rax = t133;

    // 0x142a07889: xor r14, rax
    r14 = t134;

    // 0x142a07896: xor rdx, r14
    rdx = t135;

    // 0x142a078a3: mov r15, r12
    r15 = v4472;

    // 0x142a078a6: xor r15, r11
    r15 = t136;

    // 0x142a078a9: imul r15, r11
    r15 = t137;

    // 0x142a078ad: mov rcx, r15
    rcx = v5370;

    // 0x142a078b0: shr rcx, 0x3c
    rcx = t138;

    // 0x142a078b4: mov r14, r15
    r14 = v5370;

    // 0x142a078b7: shr r14, 0x20
    r14 = t139;

    // 0x142a078bb: shr r14, cl
    r14 = t140;

    // 0x142a078be: xor r14, r15
    r14 = t141;

    // 0x142a078c1: imul r14, r11
    r14 = t142;

    // 0x142a078c5: xor r14, rax
    r14 = t143;

    // 0x142a078d2: xor rcx, r14
    rcx = t144;

    // 0x142a078d5: mov r14, r10
    r14 = v5166;

    // 0x142a078eb: or rcx, rdx
    rcx = t145;

    // 0x142a078ee: sete dl
    rdx = t146;

    // 0x142a078f1: and dl, r14b
    rdx = t147;

    // 0x142a078fe: mov r14, r12
    r14 = v4472;

    // 0x142a07901: xor r14, r11
    r14 = t148;

    // 0x142a07904: imul r14, r11
    r14 = t149;

    // 0x142a07908: mov rcx, r14
    rcx = v5481;

    // 0x142a0790b: shr rcx, 0x3c
    rcx = t150;

    // 0x142a0790f: mov r15, r14
    r15 = v5481;

    // 0x142a07912: shr r15, 0x20
    r15 = t151;

    // 0x142a07916: shr r15, cl
    r15 = t152;

    // 0x142a07919: xor r15, r14
    r15 = t153;

    // 0x142a0791c: imul r15, r11
    r15 = t154;

    // 0x142a07920: xor r15, rax
    r15 = t155;

    // 0x142a07936: sete r10b
    r10 = t156;

    // 0x142a0793a: movzx ecx, dl
    rcx = t157;

    // 0x142a0793d: and r10d, ecx
    r10 = t158;

    // 0x142a0794a: xor r12, rdx
    r12 = t159;

    // 0x142a0794d: imul r12, rdx
    r12 = t160;

    // 0x142a07951: mov rcx, r12
    rcx = v5563;

    // 0x142a07954: shr rcx, 0x3c
    rcx = t161;

    // 0x142a07958: mov r11, r12
    r11 = v5563;

    // 0x142a0795b: shr r11, 0x20
    r11 = t162;

    // 0x142a0795f: shr r11, cl
    r11 = t163;

    // 0x142a07962: xor r11, r12
    r11 = t164;

    // 0x142a07965: imul r11, rdx
    r11 = t165;

    // 0x142a07969: xor r11, rax
    r11 = t166;

    // 0x142a0796c: sub r11, rsi
    r11 = t167;

    // 0x142a0796f: sub r11, rbx
    r11 = t168;

    // 0x142a07972: sub r11, r9
    r11 = t169;

    // 0x142a07975: sub r11, r8
    r11 = t170;

    // 0x142a07978: sub r11, rdi
    r11 = v5634;

    // 0x142a07985: add rax, r11
    rax = t171;

    // 0x142a07988: add rsi, qword ptr [rbp - 0x68]
    rsi = t172;

    // 0x142a0798c: add rsi, qword ptr [rbp - 0x40]
    rsi = t173;

    // 0x142a07990: add rsi, r8
    rsi = t174;

    // 0x142a07993: add rsi, rdi
    rsi = v5676;

    // 0x142a079a0: add rbx, rsi
    rbx = t175;

    // 0x142a079a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v2837;

    // 0x142a079b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4487;

    // 0x142a079b4: mov rdx, r14
    rdx = v5721;

    // 0x142a079ba: imul rax, r10
    rax = t176;

    // 0x142a079be: add rbx, rax
    rbx = t177;

    // 0x142a079c5: mov rax, qword ptr [rbp - 0x48]
    rax = v4420;

    // 0x142a079c9: sub rax, rdx
    rax = t178;

    // 0x142a079cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3181;

    // 0x142a079d0: mov r13, r11
    r13 = v5765;

    // 0x142a079d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v4650;

    // 0x142a079d7: or r13, r15
    r13 = v5769;

    // 0x142a079da: mov rcx, r13
    rcx = v5771;

    // 0x142a079dd: imul rcx, rax
    rcx = t179;

    // 0x142a079e1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5085;

    // 0x142a079e5: or rsi, qword ptr [rbp - 0x28]
    rsi = t180;

    // 0x142a079ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v5206;

    // 0x142a079f4: or rsi, r12
    rsi = t181;

    // 0x142a079f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v4504;

    // 0x142a079fe: sub r8, rcx
    r8 = t182;

    // 0x142a07a01: imul r8, rsi
    r8 = t183;

    // 0x142a07a05: add rdx, rcx
    rdx = t184;

    // 0x142a07a08: mov rsi, rax
    rsi = v5757;

    // 0x142a07a0b: sub rsi, rcx
    rsi = t185;

    // 0x142a07a0e: add rdx, r8
    rdx = t186;

    // 0x142a07a11: sub rsi, r8
    rsi = t187;

    // 0x142a07a14: mov rcx, r10
    rcx = v5547;

    // 0x142a07a17: mov rax, qword ptr [rbp - 0x10]
    rax = v5437;

    // 0x142a07a1b: or rcx, rax
    rcx = v5869;

    // 0x142a07a22: imul rsi, rcx
    rsi = t188;

    // 0x142a07a26: add rsi, rdx
    rsi = t189;

    // 0x142a07a29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3806;

    // 0x142a07a44: mov rcx, r9
    rcx = v5702;

    // 0x142a07a47: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4433;

    // 0x142a07a4e: sub rdx, rsi
    rdx = t190;

    // 0x142a07a5b: add r8, rdx
    r8 = t191;

    // 0x142a07a5e: mov r9, r15
    r9 = v5769;

    // 0x142a07a61: or r9, rax
    r9 = v5958;

    // 0x142a07a64: or r9, r12
    r9 = t192;

    // 0x142a07a67: mov rax, r12
    rax = v5804;

    // 0x142a07a6a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5786;

    // 0x142a07a6e: or r9, rbx
    r9 = t193;

    // 0x142a07a71: mov rdx, r10
    rdx = v5547;

    // 0x142a07a74: or rdx, r11
    rdx = v5985;

    // 0x142a07a77: or rdx, r9
    rdx = t194;

    // 0x142a07a87: imul r8, rdx
    r8 = t195;

    // 0x142a07a8b: add r9, r8
    r9 = t196;

    // 0x142a07a92: mov rsi, r14
    rsi = v5721;

    // 0x142a07ad6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4446;

    // 0x142a07add: sub rsi, r12
    rsi = t197;

    // 0x142a07ae0: imul rsi, rdx
    rsi = t198;

    // 0x142a07ae4: add rsi, r12
    rsi = t199;

    // 0x142a07af8: mov r11, rcx
    r11 = v5936;

    // 0x142a07b15: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3413;

    // 0x142a07b20: add rsi, r9
    rsi = v6181;

    // 0x142a07b23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4010;

    // 0x142a07b2a: add r8, r9
    r8 = v6181;

    // 0x142a07b2d: mov r9, r13
    r9 = v5771;

    // 0x142a07b30: imul r9, rsi
    r9 = t200;

    // 0x142a07b34: sub rcx, r9
    rcx = t201;

    // 0x142a07b37: imul rcx, rbx
    rcx = t202;

    // 0x142a07b3b: sub r8, r9
    r8 = t203;

    // 0x142a07b3e: add r9, rcx
    r9 = t204;

    // 0x142a07b41: sub r8, rcx
    r8 = t205;

    // 0x142a07b44: sub rsi, r9
    rsi = t206;

    // 0x142a07b47: add rdx, r9
    rdx = t207;

    // 0x142a07b4a: mov r9, rsi
    r9 = v6265;

    // 0x142a07b4d: imul r9, rax
    r9 = v6281;

    // 0x142a07b51: sub r8, r9
    r8 = t208;

    // 0x142a07b54: sub rsi, r9
    rsi = t209;

    // 0x142a07b57: add rdx, r9
    rdx = t210;

    // 0x142a07b5f: sub rsi, r8
    rsi = v6295;

    // 0x142a07b62: add rdx, r8
    rdx = v6303;

    // 0x142a07b6f: add r8, rdx
    r8 = t211;

    // 0x142a07b72: imul rsi, r10
    rsi = t212;

    // 0x142a07b76: add r8, rsi
    r8 = t213;

    // 0x142a07b92: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3417;

    // 0x142a07ba2: or rsi, r10
    rsi = t214;

    // 0x142a07ba5: mov r15, r10
    r15 = v5547;

    // 0x142a07ba8: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t215;

    // 0x142a07bb0: add rsi, rdx
    rsi = v6397;

    // 0x142a07bc4: mov r8, r11
    r8 = v6170;

    // 0x142a07bd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v4504;

    // 0x142a07bdb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4474;

    // 0x142a07be2: sub r11, r9
    r11 = v6443;

    // 0x142a07be5: imul r13, r11
    r13 = t216;

    // 0x142a07be9: add r9, r13
    r9 = v6453;

    // 0x142a07bec: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3147;

    // 0x142a07bf3: sub rsi, r9
    rsi = t217;

    // 0x142a07bf6: add rdx, rsi
    rdx = t218;

    // 0x142a07bf9: imul rdx, rbx
    rdx = t219;

    // 0x142a07c0a: sub rsi, r9
    rsi = t220;

    // 0x142a07c0d: sub rsi, rdx
    rsi = t221;

    // 0x142a07c1a: add r8, rsi
    r8 = t222;

    // 0x142a07c1d: add r13, rdx
    r13 = t223;

    // 0x142a07c20: mov rsi, r11
    rsi = v6445;

    // 0x142a07c23: sub rsi, r13
    rsi = t224;

    // 0x142a07c26: imul r8, rax
    r8 = v6514;

    // 0x142a07c2a: mov r11, rax
    r11 = v5974;

    // 0x142a07c2d: sub rsi, r8
    rsi = t225;

    // 0x142a07c30: imul rsi, qword ptr [rbp - 0x48]
    rsi = t226;

    // 0x142a07c35: add rdx, r9
    rdx = t227;

    // 0x142a07c38: add rdx, r8
    rdx = t228;

    // 0x142a07c3b: add rdx, rsi
    rdx = t229;

    // 0x142a07c4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4407;

    // 0x142a07c56: mov r9, qword ptr [rbp - 0x60]
    r9 = v4487;

    // 0x142a07c71: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2833;

    // 0x142a07c75: mov r10, qword ptr [rbp - 0x90]
    r10 = v5114;

    // 0x142a07c7c: add r10, rcx
    r10 = t230;

    // 0x142a07c7f: add r10, rbx
    r10 = t231;

    // 0x142a07c82: mov r8, qword ptr [rbp - 0x38]
    r8 = v3181;

    // 0x142a07c8a: sub r10, rdx
    r10 = v6645;

    // 0x142a07c97: add rsi, r10
    rsi = t232;

    // 0x142a07c9a: add r9, rdx
    r9 = v6605;

    // 0x142a07c9d: sub rcx, rdx
    rcx = v6607;

    // 0x142a07ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5085;

    // 0x142a07ca4: imul rsi, r10
    rsi = t233;

    // 0x142a07ca8: add r9, rsi
    r9 = t234;

    // 0x142a07cab: sub rcx, rsi
    rcx = t235;

    // 0x142a07cb8: add rdx, rcx
    rdx = t236;

    // 0x142a07cbb: mov r14, qword ptr [rbp - 0x10]
    r14 = v5437;

    // 0x142a07cc3: add rdx, r9
    rdx = v6699;

    // 0x142a07ccd: add rax, qword ptr [rbp - 0xc0]
    rax = t237;

    // 0x142a07ce5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4650;

    // 0x142a07ce9: imul rax, rdx
    rax = t238;

    // 0x142a07cf7: imul rcx, rdx
    rcx = t239;

    // 0x142a07d05: add rdx, rcx
    rdx = t240;

    // 0x142a07d0c: sub rcx, rdx
    rcx = v6779;

    // 0x142a07d19: add rsi, rcx
    rsi = t241;

    // 0x142a07d1c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6807;

    // 0x142a07d21: sub rcx, rsi
    rcx = t242;

    // 0x142a07d2e: add r8, rcx
    r8 = t243;

    // 0x142a07d31: imul r8, r10
    r8 = t244;

    // 0x142a07d35: sub rcx, r8
    rcx = t245;

    // 0x142a07d42: lea r10, [rcx + r9]
    r10 = t246;

    // 0x142a07d46: imul r10, r11
    r10 = v6851;

    // 0x142a07d4a: sub rcx, r10
    rcx = t247;

    // 0x142a07d57: add r11, rcx
    r11 = t248;

    // 0x142a07d5e: sub rcx, r11
    rcx = v6857;

    // 0x142a07d61: add rcx, r9
    rcx = t249;

    // 0x142a07d64: imul rcx, r15
    rcx = t250;

    // 0x142a07d68: add rax, rbx
    rax = t251;

    // 0x142a07d6b: add rax, rdx
    rax = v6899;

    // 0x142a07d6e: add rax, rsi
    rax = t252;

    // 0x142a07d71: add rax, r8
    rax = t253;

    // 0x142a07d74: add rax, r10
    rax = t254;

    // 0x142a07d77: add rax, r11
    rax = v6931;

    // 0x142a07d7a: add rax, rcx
    rax = t255;

    // 0x142a07d87: add rcx, rax
    rcx = t256;

    // 0x142a07d8a: add rcx, qword ptr [rbp - 0x18]
    rcx = t257;

    // 0x142a07d8e: mov r12, rdi
    r12 = v5903;

    // 0x142a07d98: pop rbp
    rbp = v2057;

    // 0x1403933ef: mov rsp, r12
    rsp = v6973;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5895;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6015;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6149;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6345;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6401;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6574;

    // 0x14038d2f8: pop rax
    rax = v7033;

    // 0x14038d313: pop rax
    rax = v7301;

    // 0x14038d3d5: pop rbx
    rbx = v7051;

    // 0x14038d3d6: pop rax
    rax = v7348;

    // 0x140133c72: mov rax, qword ptr [r12 + 0xb8]
    rax = v7410;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7726;

    // 0x14038efcd: mov rsp, r12
    rsp = v7693;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t258;
    zmm0 = t259;
    zmm0 = t260;
    zmm0 = t261;
    zmm0 = t262;
    zmm0 = t263;
    zmm0 = t264;
    zmm0 = t265;
    zmm0 = t266;
    zmm0 = t267;

    // 0x14038f004: mov r12, rsp
    r12 = v7766;

    // 0x141a8f617: mov rbp, rsp
    rbp = v8760;

    // 0x141a8f61e: mov r9, qword ptr [r12]
    r9 = v7001;

    // 0x141a8f627: mov r15, qword ptr [r12 + 0x48]
    r15 = v7013;

    // 0x141a8f62c: mov rbx, qword ptr [r12 + 0x80]
    rbx = v7021;

    // 0x141a8f644: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7426;

    // 0x141a8f650: mov r13, qword ptr [r12 + 0xf0]
    r13 = v7035;

    // 0x141a8f658: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7037;

    // 0x141a8f660: mov rdx, qword ptr [r12 + 0x118]
    rdx = v7043;

    // 0x141a8f668: mov r8, qword ptr [r12 + 0x148]
    r8 = v7423;

    // 0x141a8f670: mov rdi, qword ptr [r12 + 0x150]
    rdi = v7053;

    // 0x141a8f694: mov rsi, qword ptr [r12 + 0x168]
    rsi = v7057;

    // 0x141a8f71c: mov rsi, rdi
    rsi = v9027;

    // 0x141a8f71f: cmove rsi, r10
    rsi = v8979;

    // 0x141a8f729: cmovne rdx, rdi
    rdx = v8981;

    // 0x141a8f733: mov rdx, rdi
    rdx = v9027;

    // 0x141a8f736: cmove rdx, r13
    rdx = v8983;

    // 0x141a8f73d: cmovne rcx, rdi
    rcx = v8985;

    // 0x141a8f744: cmove rbx, r9
    rbx = v8782;

    // 0x141a8f748: cmove r9, r14
    r9 = v8995;

    // 0x141a8f765: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8794;

    // 0x141a8f769: cmove rdx, rcx
    rdx = v9128;

    // 0x141a8f784: cmove r8, r13
    r8 = v8983;

    // 0x141a8f790: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8854;

    // 0x141a8f794: cmovne rdx, qword ptr [rbp - 0x10]
    rdx = v9171;

    // 0x141a8f799: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8841;

    // 0x141a8f79d: cmove rcx, r14
    rcx = v8995;

    // 0x141a8f7a9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8828;

    // 0x141a8f7ad: cmove rdx, r14
    rdx = v8995;

    // 0x141a8f7c1: cmovne rax, qword ptr [rbp - 8]
    rax = v9012;

    // 0x141a8f7ca: pop rbp
    rbp = v7043;

    // 0x141b7a941: mov rbp, rsp
    rbp = v9231;

    // 0x141b7a945: mov rdx, qword ptr [r12]
    rdx = v9093;

    // 0x141b7a949: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v8987;

    // 0x141b7a96b: cmove rax, rsi
    rax = v9263;

    // 0x141b7a97d: cmove r8, r9
    r8 = v9294;

    // 0x141b7a987: cmovne r9, qword ptr [r12 + 0x28]
    r9 = v7007;

    // 0x141b7a98d: mov r10, qword ptr [r12 + 0x48]
    r10 = v7013;

    // 0x141b7a992: cmove r10, rsi
    r10 = v9302;

    // 0x141b7a996: cmovne rsi, qword ptr [r12 + 0x168]
    rsi = v7057;

    // 0x141b7a9bb: mov r14, qword ptr [rdi + 0xb0]
    r14 = v8997;

    // 0x141b7a9cf: mov rdi, qword ptr [rdi + 0x50]
    rdi = v8979;

    // 0x141b7aa03: pop rbp
    rbp = v9226;

    // 0x141b7a941: mov rbp, rsp
    rbp = v9430;

    // 0x141b7a945: mov rdx, qword ptr [r12]
    rdx = v9309;

    // 0x141b7a949: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v8987;

    // 0x141b7a96b: cmove rax, rsi
    rax = v9462;

    // 0x141b7a97d: cmove r8, r9
    r8 = v9493;

    // 0x141b7a987: cmovne r9, qword ptr [r12 + 0x28]
    r9 = v9300;

    // 0x141b7a98d: mov r10, qword ptr [r12 + 0x48]
    r10 = v9304;

    // 0x141b7a992: cmove r10, rsi
    r10 = v9501;

    // 0x141b7a996: cmovne rsi, qword ptr [r12 + 0x168]
    rsi = v9306;

    // 0x141b7a9bb: mov r14, qword ptr [rdi + 0xb0]
    r14 = v8997;

    // 0x141b7a9cf: mov rdi, qword ptr [rdi + 0x50]
    rdi = v8979;

    // 0x141b7aa03: pop rbp
    rbp = v9425;

    // 0x141b7a941: mov rbp, rsp
    rbp = v9629;

    // 0x141b7a945: mov rdx, qword ptr [r12]
    rdx = v9508;

    // 0x141b7a949: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v8987;

    // 0x141b7a96b: cmove rax, rsi
    rax = v9661;

    // 0x141b7a97d: cmove r8, r9
    r8 = v9692;

    // 0x141b7a987: cmovne r9, qword ptr [r12 + 0x28]
    r9 = v9499;

    // 0x141b7a98d: mov r10, qword ptr [r12 + 0x48]
    r10 = v9503;

    // 0x141b7a992: cmove r10, rsi
    r10 = v9700;

    // 0x141b7a996: cmovne rsi, qword ptr [r12 + 0x168]
    rsi = v9505;

    // 0x141b7a9bb: mov r14, qword ptr [rdi + 0xb0]
    r14 = v8997;

    // 0x141b7a9cf: mov rdi, qword ptr [rdi + 0x50]
    rdi = v8979;

    // 0x141b7aa03: pop rbp
    rbp = v9624;

    // 0x141b7a941: mov rbp, rsp
    rbp = v9828;

    // 0x141b7a945: mov rdx, qword ptr [r12]
    rdx = v9707;

    // 0x141b7a949: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v8987;

    // 0x141b7a96b: cmove rax, rsi
    rax = v9860;

    // 0x141b7a97d: cmove r8, r9
    r8 = v9891;

    // 0x141b7a987: cmovne r9, qword ptr [r12 + 0x28]
    r9 = v9698;

    // 0x141b7a98d: mov r10, qword ptr [r12 + 0x48]
    r10 = v9702;

    // 0x141b7a992: cmove r10, rsi
    r10 = v9899;

    // 0x141b7a996: cmovne rsi, qword ptr [r12 + 0x168]
    rsi = v9704;

    // 0x141b7a9bb: mov r14, qword ptr [rdi + 0xb0]
    r14 = v8997;

    // 0x141b7a9cf: mov rdi, qword ptr [rdi + 0x50]
    rdi = v8979;

    // 0x141b7aa03: pop rbp
    rbp = v9823;

    // 0x141b7a941: mov rbp, rsp
    rbp = v10027;

    // 0x141b7a945: mov rdx, qword ptr [r12]
    rdx = v9906;

    // 0x141b7a949: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v8987;

    // 0x141b7a96b: cmove rax, rsi
    rax = v10061;

    // 0x141b7a97d: cmove r8, r9
    r8 = v10073;

    // 0x141b7a987: cmovne r9, qword ptr [r12 + 0x28]
    r9 = v10094;

    // 0x141b7a98d: mov r10, qword ptr [r12 + 0x48]
    r10 = v9901;

    // 0x141b7a992: cmove r10, rsi
    r10 = v10075;

    // 0x141b7a996: cmovne rsi, qword ptr [r12 + 0x168]
    rsi = v10075;

    // 0x141b7a9a1: mov r11, qword ptr [r12 + 0x148]
    r11 = v9158;

    // 0x141b7a9bb: mov r14, qword ptr [rdi + 0xb0]
    r14 = v8997;

    // 0x141b7a9cf: mov rdi, qword ptr [rdi + 0x50]
    rdi = v8979;

    // 0x141b7aa03: pop rbp
    rbp = v10022;

    // 0x140397a4d: mov rsp, r12
    rsp = v8741;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10105;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10096;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10100;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9091;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v7031;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10114;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7035;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7037;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9145;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9158;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9173;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10102;

    // 0x14027c200: mov rax, rcx
    rax = v10240;

    // 0x14038d2f8: pop rax
    rax = v10318;

    // 0x14038d313: pop rax
    rax = v10918;

    // 0x14038d3d5: pop rbx
    rbx = v10290;

    // 0x14038d3d6: pop rax
    rax = v10965;

    // 0x141e4b11e: mov rax, qword ptr [r12 + 0xa0]
    rax = v10952;

    // 0x141e4b126: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v11027;

    // 0x141e4b12e: mov rdx, qword ptr [r12 + 0x148]
    rdx = v11040;

    // 0x1401574ae: mov rbp, rsp
    rbp = v11392;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v10252;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11336;

    // 0x1401574c8: cmovne rax, rdx
    rax = v11420;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v11436;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v11440;

    // 0x140157513: cmovne r9, r8
    r9 = v11502;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v11535;

    // 0x140157537: cmovne r14, r11
    r14 = v11535;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v10282;

    // 0x1401574ae: mov rbp, rsp
    rbp = v11647;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v11450;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11432;

    // 0x1401574c8: cmovne rax, rdx
    rax = v11675;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v11691;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v11695;

    // 0x140157513: cmovne r9, r8
    r9 = v11757;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v11790;

    // 0x140157537: cmovne r14, r11
    r14 = v11790;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v11642;

    // 0x1401574ae: mov rbp, rsp
    rbp = v11902;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v11705;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11687;

    // 0x1401574c8: cmovne rax, rdx
    rax = v11930;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v11946;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v11950;

    // 0x140157513: cmovne r9, r8
    r9 = v12012;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v12045;

    // 0x140157537: cmovne r14, r11
    r14 = v12045;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v11897;

    // 0x1401574ae: mov rbp, rsp
    rbp = v12157;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v11960;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11942;

    // 0x1401574c8: cmovne rax, rdx
    rax = v12185;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v12201;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v12205;

    // 0x140157513: cmovne r9, r8
    r9 = v12267;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v12300;

    // 0x140157537: cmovne r14, r11
    r14 = v12300;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v12152;

    // 0x1401574ae: mov rbp, rsp
    rbp = v12412;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12215;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12197;

    // 0x1401574c8: cmovne rax, rdx
    rax = v12440;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v12456;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v12460;

    // 0x140157513: cmovne r9, r8
    r9 = v12522;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v12555;

    // 0x140157537: cmovne r14, r11
    r14 = v12555;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v12407;

    // 0x1401574ae: mov rbp, rsp
    rbp = v12667;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12470;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12452;

    // 0x1401574c8: cmovne rax, rdx
    rax = v12695;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v12711;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v12715;

    // 0x140157513: cmovne r9, r8
    r9 = v12777;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v12810;

    // 0x140157537: cmovne r14, r11
    r14 = v12810;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v12662;

    // 0x1401574ae: mov rbp, rsp
    rbp = v12922;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12725;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12707;

    // 0x1401574c8: cmovne rax, rdx
    rax = v12950;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v12966;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v12970;

    // 0x140157513: cmovne r9, r8
    r9 = v13032;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v13065;

    // 0x140157537: cmovne r14, r11
    r14 = v13065;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v12917;

    // 0x1401574ae: mov rbp, rsp
    rbp = v13177;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12980;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12962;

    // 0x1401574c8: cmovne rax, rdx
    rax = v13205;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v13221;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v13225;

    // 0x140157513: cmovne r9, r8
    r9 = v13287;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v13320;

    // 0x140157537: cmovne r14, r11
    r14 = v13320;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v13172;

    // 0x1401574ae: mov rbp, rsp
    rbp = v13432;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v13235;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v13217;

    // 0x1401574c8: cmovne rax, rdx
    rax = v13460;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v13476;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v13480;

    // 0x140157513: cmovne r9, r8
    r9 = v13542;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v13575;

    // 0x140157537: cmovne r14, r11
    r14 = v13575;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v13427;

    // 0x1401574ae: mov rbp, rsp
    rbp = v13687;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v13490;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v13472;

    // 0x1401574c8: cmovne rax, rdx
    rax = v13715;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v13731;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v13735;

    // 0x140157513: cmovne r9, r8
    r9 = v13797;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v13830;

    // 0x140157537: cmovne r14, r11
    r14 = v13830;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v13682;

    // 0x1401574ae: mov rbp, rsp
    rbp = v13942;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v13745;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v13727;

    // 0x1401574c8: cmovne rax, rdx
    rax = v13970;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v13986;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v13990;

    // 0x140157513: cmovne r9, r8
    r9 = v14052;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v14085;

    // 0x140157537: cmovne r14, r11
    r14 = v14085;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v13937;

    // 0x1401574ae: mov rbp, rsp
    rbp = v14197;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14000;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v13982;

    // 0x1401574c8: cmovne rax, rdx
    rax = v14225;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v14241;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v14245;

    // 0x140157513: cmovne r9, r8
    r9 = v14307;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v14340;

    // 0x140157537: cmovne r14, r11
    r14 = v14340;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v14192;

    // 0x1401574ae: mov rbp, rsp
    rbp = v14452;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14255;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v14237;

    // 0x1401574c8: cmovne rax, rdx
    rax = v14480;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v14496;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v14500;

    // 0x140157513: cmovne r9, r8
    r9 = v14562;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v14595;

    // 0x140157537: cmovne r14, r11
    r14 = v14595;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v14447;

    // 0x1401574ae: mov rbp, rsp
    rbp = v14707;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14510;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v14492;

    // 0x1401574c8: cmovne rax, rdx
    rax = v14735;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v14751;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v14755;

    // 0x140157513: cmovne r9, r8
    r9 = v14817;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v14850;

    // 0x140157537: cmovne r14, r11
    r14 = v14850;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v14702;

    // 0x1401574ae: mov rbp, rsp
    rbp = v14962;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14765;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v14747;

    // 0x1401574c8: cmovne rax, rdx
    rax = v14990;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v15006;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v15010;

    // 0x140157513: cmovne r9, r8
    r9 = v15072;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v15105;

    // 0x140157537: cmovne r14, r11
    r14 = v15105;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v14957;

    // 0x1401574ae: mov rbp, rsp
    rbp = v15217;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15020;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15002;

    // 0x1401574c8: cmovne rax, rdx
    rax = v15245;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v15261;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v15265;

    // 0x140157513: cmovne r9, r8
    r9 = v15327;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v15360;

    // 0x140157537: cmovne r14, r11
    r14 = v15360;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v15212;

    // 0x1401574ae: mov rbp, rsp
    rbp = v15472;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15275;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15257;

    // 0x1401574c8: cmovne rax, rdx
    rax = v15500;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v15516;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v15520;

    // 0x140157513: cmovne r9, r8
    r9 = v15582;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v15615;

    // 0x140157537: cmovne r14, r11
    r14 = v15615;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v15467;

    // 0x1401574ae: mov rbp, rsp
    rbp = v15727;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15530;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15512;

    // 0x1401574c8: cmovne rax, rdx
    rax = v15755;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v15771;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v15775;

    // 0x140157513: cmovne r9, r8
    r9 = v15837;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v15870;

    // 0x140157537: cmovne r14, r11
    r14 = v15870;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v15722;

    // 0x1401574ae: mov rbp, rsp
    rbp = v15982;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15785;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15767;

    // 0x1401574c8: cmovne rax, rdx
    rax = v16010;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v16026;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v16030;

    // 0x140157513: cmovne r9, r8
    r9 = v16092;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v16125;

    // 0x140157537: cmovne r14, r11
    r14 = v16125;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v15977;

    // 0x1401574ae: mov rbp, rsp
    rbp = v16237;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v16040;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v16022;

    // 0x1401574c8: cmovne rax, rdx
    rax = v16265;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v16281;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v16285;

    // 0x140157513: cmovne r9, r8
    r9 = v16347;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v16380;

    // 0x140157537: cmovne r14, r11
    r14 = v16380;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v16232;

    // 0x1401574ae: mov rbp, rsp
    rbp = v16492;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v16295;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v16277;

    // 0x1401574c8: cmovne rax, rdx
    rax = v16520;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v16536;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v16540;

    // 0x140157513: cmovne r9, r8
    r9 = v16602;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v16635;

    // 0x140157537: cmovne r14, r11
    r14 = v16635;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v16487;

    // 0x1401574ae: mov rbp, rsp
    rbp = v16747;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v16550;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v16532;

    // 0x1401574c8: cmovne rax, rdx
    rax = v16775;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v16791;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v16795;

    // 0x140157513: cmovne r9, r8
    r9 = v16857;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v16890;

    // 0x140157537: cmovne r14, r11
    r14 = v16890;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v16742;

    // 0x1401574ae: mov rbp, rsp
    rbp = v17002;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v16805;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v16787;

    // 0x1401574c8: cmovne rax, rdx
    rax = v17030;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v17046;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v17050;

    // 0x140157513: cmovne r9, r8
    r9 = v17112;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v17145;

    // 0x140157537: cmovne r14, r11
    r14 = v17145;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v16997;

    // 0x1401574ae: mov rbp, rsp
    rbp = v17257;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17060;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17042;

    // 0x1401574c8: cmovne rax, rdx
    rax = v17285;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v17301;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v17305;

    // 0x140157513: cmovne r9, r8
    r9 = v17367;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v17400;

    // 0x140157537: cmovne r14, r11
    r14 = v17400;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v17252;

    // 0x1401574ae: mov rbp, rsp
    rbp = v17512;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17315;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17297;

    // 0x1401574c8: cmovne rax, rdx
    rax = v17540;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v17556;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v17560;

    // 0x140157513: cmovne r9, r8
    r9 = v17622;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v17655;

    // 0x140157537: cmovne r14, r11
    r14 = v17655;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v17507;

    // 0x1401574ae: mov rbp, rsp
    rbp = v17767;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17570;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17552;

    // 0x1401574c8: cmovne rax, rdx
    rax = v17795;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v17811;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v17815;

    // 0x140157513: cmovne r9, r8
    r9 = v17877;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v17910;

    // 0x140157537: cmovne r14, r11
    r14 = v17910;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v17762;

    // 0x1401574ae: mov rbp, rsp
    rbp = v18022;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v17825;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17807;

    // 0x1401574c8: cmovne rax, rdx
    rax = v18050;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v18066;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v18070;

    // 0x140157513: cmovne r9, r8
    r9 = v18132;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v18165;

    // 0x140157537: cmovne r14, r11
    r14 = v18165;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v18017;

    // 0x1401574ae: mov rbp, rsp
    rbp = v18277;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v18080;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v18062;

    // 0x1401574c8: cmovne rax, rdx
    rax = v18305;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v18321;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v18325;

    // 0x140157513: cmovne r9, r8
    r9 = v18387;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v18420;

    // 0x140157537: cmovne r14, r11
    r14 = v18420;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v18272;

    // 0x1401574ae: mov rbp, rsp
    rbp = v18532;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v18335;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v18317;

    // 0x1401574c8: cmovne rax, rdx
    rax = v18560;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v18576;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v18580;

    // 0x140157513: cmovne r9, r8
    r9 = v18642;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v18675;

    // 0x140157537: cmovne r14, r11
    r14 = v18675;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v18527;

    // 0x1401574ae: mov rbp, rsp
    rbp = v18787;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v18590;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v18572;

    // 0x1401574c8: cmovne rax, rdx
    rax = v18815;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v18831;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v18835;

    // 0x140157513: cmovne r9, r8
    r9 = v18897;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v18930;

    // 0x140157537: cmovne r14, r11
    r14 = v18930;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v18782;

    // 0x1401574ae: mov rbp, rsp
    rbp = v19042;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v18845;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v18827;

    // 0x1401574c8: cmovne rax, rdx
    rax = v19070;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v19086;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v19090;

    // 0x140157513: cmovne r9, r8
    r9 = v19152;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v19185;

    // 0x140157537: cmovne r14, r11
    r14 = v19185;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v19037;

    // 0x1401574ae: mov rbp, rsp
    rbp = v19297;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v19100;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v19082;

    // 0x1401574c8: cmovne rax, rdx
    rax = v19325;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v19341;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v19345;

    // 0x140157513: cmovne r9, r8
    r9 = v19407;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v19440;

    // 0x140157537: cmovne r14, r11
    r14 = v19440;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v19292;

    // 0x1401574ae: mov rbp, rsp
    rbp = v19552;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v19355;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v19337;

    // 0x1401574c8: cmovne rax, rdx
    rax = v19580;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v19596;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v19600;

    // 0x140157513: cmovne r9, r8
    r9 = v19662;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v19695;

    // 0x140157537: cmovne r14, r11
    r14 = v19695;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v19547;

    // 0x1401574ae: mov rbp, rsp
    rbp = v19807;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v19610;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v19592;

    // 0x1401574c8: cmovne rax, rdx
    rax = v19835;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v19851;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v19855;

    // 0x140157513: cmovne r9, r8
    r9 = v19917;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v19950;

    // 0x140157537: cmovne r14, r11
    r14 = v19950;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v19802;

    // 0x1401574ae: mov rbp, rsp
    rbp = v20062;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v19865;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v19847;

    // 0x1401574c8: cmovne rax, rdx
    rax = v20090;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v20106;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v20110;

    // 0x140157513: cmovne r9, r8
    r9 = v20172;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v20205;

    // 0x140157537: cmovne r14, r11
    r14 = v20205;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v20057;

    // 0x1401574ae: mov rbp, rsp
    rbp = v20317;

    // 0x1401574b2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v20120;

    // 0x1401574b7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v20102;

    // 0x1401574c8: cmovne rax, rdx
    rax = v20355;

    // 0x1401574d6: cmove rsi, rdi
    rsi = v20359;

    // 0x1401574e2: cmove rdi, rcx
    rdi = v20343;

    // 0x140157513: cmovne r9, r8
    r9 = v20431;

    // 0x140157517: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10952;

    // 0x14015752b: cmovne r10, r11
    r10 = v20450;

    // 0x140157537: cmovne r14, r11
    r14 = v20464;

    // 0x140157543: mov r11, qword ptr [r12 + 0x148]
    r11 = v11040;

    // 0x14015754b: mov r15, qword ptr [r8 + 0x50]
    r15 = v11336;

    // 0x140157553: mov r8, qword ptr [r8 + 0x38]
    r8 = v11334;

    // 0x140157576: pop rbp
    rbp = v20312;

    // 0x14125c5c5: mov rbp, rsp
    rbp = v20572;

    // 0x14125c5cc: mov rdi, qword ptr [r12]
    rdi = v20446;

    // 0x14125c5d0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v10952;

    // 0x14125c5d8: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11027;

    // 0x14125c5ea: xor r11, qword ptr [r12 + 0x150]
    r11 = t268;

    // 0x14125c604: mov r9, qword ptr [r12 + 0xe0]
    r9 = v10421;

    // 0x14125c60c: cmove r9, rcx
    r9 = v20621;

    // 0x14125c617: cmovne rcx, qword ptr [r12 + 0xf8]
    rcx = v10276;

    // 0x14125c627: mov r10, qword ptr [r12 + 0x148]
    r10 = v11040;

    // 0x14125c62f: cmove r10, r8
    r10 = v20631;

    // 0x14125c633: mov rbx, qword ptr [r12 + 0x48]
    rbx = v20375;

    // 0x14125c638: cmovne r8, qword ptr [r12 + 0x168]
    r8 = v10417;

    // 0x14125c641: cmove rbx, r11
    rbx = v20635;

    // 0x14125c645: cmovne rax, r14
    rax = v20625;

    // 0x14125c64d: mov r14, qword ptr [r12 + 0xe8]
    r14 = v20357;

    // 0x14125c655: mov r15, qword ptr [rsi + 0x40]
    r15 = v20345;

    // 0x14125c664: mov rax, qword ptr [rsi + 0x48]
    rax = v20484;

    // 0x14125c668: mov r13, rax
    r13 = v20667;

    // 0x14125c679: cmovne r13, qword ptr [r12 + 0x28]
    r13 = v10573;

    // 0x14125c68f: cmove rax, r11
    rax = v20707;

    // 0x14125c69f: cmove rdi, rsi
    rdi = v20727;

    // 0x14125c6e7: mov rax, qword ptr [rbp - 8]
    rax = v20641;

    // 0x14125c6ef: pop rbp
    rbp = v20567;

    // 0x14125c5c5: mov rbp, rsp
    rbp = v20860;

    // 0x14125c5cc: mov rdi, qword ptr [r12]
    rdi = v20709;

    // 0x14125c5d0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v10952;

    // 0x14125c5d8: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v11027;

    // 0x14125c5ea: xor r11, qword ptr [r12 + 0x150]
    r11 = t269;

    // 0x14125c604: mov r9, qword ptr [r12 + 0xe0]
    r9 = v20623;

    // 0x14125c60c: cmove r9, rcx
    r9 = v20897;

    // 0x14125c617: cmovne rcx, qword ptr [r12 + 0xf8]
    rcx = v20897;

    // 0x14125c627: mov r10, qword ptr [r12 + 0x148]
    r10 = v20633;

    // 0x14125c62f: cmove r10, r8
    r10 = v20899;

    // 0x14125c633: mov rbx, qword ptr [r12 + 0x48]
    rbx = v20639;

    // 0x14125c638: cmovne r8, qword ptr [r12 + 0x168]
    r8 = v20899;

    // 0x14125c641: cmove rbx, r11
    rbx = v20890;

    // 0x14125c645: cmovne rax, r14
    rax = v20917;

    // 0x14125c64d: mov r14, qword ptr [r12 + 0xe8]
    r14 = v20794;

    // 0x14125c655: mov r15, qword ptr [rsi + 0x40]
    r15 = v20345;

    // 0x14125c664: mov rax, qword ptr [rsi + 0x48]
    rax = v20484;

    // 0x14125c668: mov r13, rax
    r13 = v20955;

    // 0x14125c679: cmovne r13, qword ptr [r12 + 0x28]
    r13 = v20966;

    // 0x14125c68f: cmove rax, r11
    rax = v20890;

    // 0x14125c69f: cmove rdi, rsi
    rdi = v20999;

    // 0x14125c6e7: mov rax, qword ptr [rbp - 8]
    rax = v20929;

    // 0x14125c6ef: pop rbp
    rbp = v20855;

    // 0x1403e2457: mov rsp, r12
    rsp = v11310;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v20997;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v20981;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v10250;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v20927;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10260;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v20911;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v21082;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10274;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v20915;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = v10278;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10282;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = v10284;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v20921;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10292;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v20925;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v21193;

    // 0x14038d0c9: pop rax
    rax = v21461;

    // 0x14038d18b: pop rbx
    rbx = v21211;

    // 0x14038d18c: pop rax
    rax = v21508;

    // 0x142aa24aa: mov rax, qword ptr [r12]
    rax = v21857;

    // 0x141cccbde: mov rbp, rsp
    rbp = v21950;

    // 0x141cccbe1: sub rsp, 0xd0
    rsp = 0x7fff001feb60;

    // 0x141cccbe8: mov r11, qword ptr [r12 + 0x48]
    r11 = v21171;

    // 0x141cccbed: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v21495;

    // 0x141cccbf5: mov r14, qword ptr [r12 + 0x198]
    r14 = v21911;

    // 0x141cccc31: mov rcx, rsi
    rcx = v22027;

    // 0x141cccc3e: imul rcx, r8
    rcx = v22031;

    // 0x141cccc69: mov rdi, rdx
    rdi = v22092;

    // 0x141cccc6c: imul rdi, r8
    rdi = v22100;

    // 0x141ccccb4: imul r10, rsi
    r10 = v22166;

    // 0x141ccccdf: mov rdi, qword ptr [r12]
    rdi = v21890;

    // 0x141cccce7: imul rdx, r15
    rdx = v22232;

    // 0x141ccccee: mov rdx, qword ptr [r12 + 8]
    rdx = v21161;

    // 0x141ccccf7: mov rdx, qword ptr [r12 + 0x30]
    rdx = v21167;

    // 0x141cccd03: mov rdx, qword ptr [r12 + 0x50]
    rdx = v21173;

    // 0x141cccd0c: mov r10, qword ptr [r12 + 0x88]
    r10 = v21181;

    // 0x141cccd14: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v21570;

    // 0x141cccd23: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v21586;

    // 0x141cccd32: mov rdx, qword ptr [r12 + 0x100]
    rdx = v21197;

    // 0x141cccd41: mov rdx, qword ptr [r12 + 0x170]
    rdx = v21217;

    // 0x141cccd61: sub rdx, rcx
    rdx = v22377;

    // 0x141cccd71: imul r9, rsi
    r9 = v22395;

    // 0x141cccd75: add r9, rcx
    r9 = v22403;

    // 0x141cccd90: mov rax, r10
    rax = v22312;

    // 0x141cccd93: xor rax, rdx
    rax = t270;

    // 0x141cccd96: imul rax, rdx
    rax = t271;

    // 0x141cccd9a: mov rcx, rax
    rcx = v22439;

    // 0x141cccd9d: shr rcx, 0x3c
    rcx = t272;

    // 0x141cccda8: mov rdi, rax
    rdi = v22439;

    // 0x141cccdab: shr rdi, 0x20
    rdi = t273;

    // 0x141cccdaf: shr rdi, cl
    rdi = t274;

    // 0x141cccdb2: xor rdi, rax
    rdi = t275;

    // 0x141cccdbf: mov r11, r10
    r11 = v22312;

    // 0x141cccdc2: xor r10, r9
    r10 = t276;

    // 0x141cccdc5: imul r10, r9
    r10 = t277;

    // 0x141cccdc9: mov rcx, r10
    rcx = v22497;

    // 0x141cccdcc: shr rcx, 0x3c
    rcx = t278;

    // 0x141cccdd0: mov rax, r10
    rax = v22497;

    // 0x141cccdd3: shr rax, 0x20
    rax = t279;

    // 0x141cccdd7: shr rax, cl
    rax = t280;

    // 0x141cccdda: imul rdi, rdx
    rdi = t281;

    // 0x141cccdde: xor rax, r10
    rax = t282;

    // 0x141cccde1: imul rax, r9
    rax = t283;

    // 0x141cccdef: mov r9, r11
    r9 = v22488;

    // 0x141cccdf2: mov rbx, r11
    rbx = v22488;

    // 0x141cccdf5: xor r9, rdx
    r9 = t284;

    // 0x141cccdf8: imul r9, rdx
    r9 = t285;

    // 0x141cccdfc: mov rcx, r9
    rcx = v22554;

    // 0x141cccdff: shr rcx, 0x3c
    rcx = t286;

    // 0x141ccce03: mov r11, r9
    r11 = v22554;

    // 0x141ccce06: shr r11, 0x20
    r11 = t287;

    // 0x141ccce0a: shr r11, cl
    r11 = t288;

    // 0x141ccce0d: xor r11, r9
    r11 = t289;

    // 0x141ccce10: imul r11, rdx
    r11 = t290;

    // 0x141ccce14: xor r11, rax
    r11 = t291;

    // 0x141ccce21: xor r10, r11
    r10 = t292;

    // 0x141ccce2e: mov r9, rbx
    r9 = v22545;

    // 0x141ccce31: xor r9, rdx
    r9 = t293;

    // 0x141ccce34: imul r9, rdx
    r9 = t294;

    // 0x141ccce38: mov rcx, r9
    rcx = v22621;

    // 0x141ccce3b: shr rcx, 0x3c
    rcx = t295;

    // 0x141ccce3f: mov r11, r9
    r11 = v22621;

    // 0x141ccce42: shr r11, 0x20
    r11 = t296;

    // 0x141ccce46: shr r11, cl
    r11 = t297;

    // 0x141ccce49: xor r11, r9
    r11 = t298;

    // 0x141ccce4c: imul r11, rdx
    r11 = t299;

    // 0x141ccce50: xor r11, rax
    r11 = t300;

    // 0x141ccce5d: xor rcx, r11
    rcx = t301;

    // 0x141ccce60: xor rdi, rax
    rdi = t302;

    // 0x141ccce74: add r9, rdi
    r9 = t303;

    // 0x141ccce79: or rcx, r10
    rcx = t304;

    // 0x141ccce7c: sete dl
    rdx = t305;

    // 0x141ccce89: mov r11, rbx
    r11 = v22545;

    // 0x141ccce8c: mov r15, rbx
    r15 = v22545;

    // 0x141ccce8f: xor r11, r10
    r11 = t306;

    // 0x141ccce92: imul r11, r10
    r11 = t307;

    // 0x141ccce96: mov rcx, r11
    rcx = v22734;

    // 0x141ccce99: shr rcx, 0x3c
    rcx = t308;

    // 0x141ccce9d: mov rbx, r11
    rbx = v22734;

    // 0x141cccea0: shr rbx, 0x20
    rbx = t309;

    // 0x141cccea4: shr rbx, cl
    rbx = t310;

    // 0x141cccea7: xor rbx, r11
    rbx = t311;

    // 0x141ccceaa: imul rbx, r10
    rbx = t312;

    // 0x141ccceae: xor rbx, rax
    rbx = t313;

    // 0x141cccec3: sete al
    rax = t314;

    // 0x141cccec6: and eax, edx
    rax = t315;

    // 0x141cccec8: mov rdi, rax
    rdi = v22796;

    // 0x141ccced9: mov rax, r15
    rax = v22725;

    // 0x141cccedc: xor rax, r10
    rax = t316;

    // 0x141cccedf: imul rax, r10
    rax = t317;

    // 0x141cccee3: mov rcx, rax
    rcx = v22827;

    // 0x141cccee6: shr rcx, 0x3c
    rcx = t318;

    // 0x141ccceea: mov rdx, rax
    rdx = v22827;

    // 0x141ccceed: shr rdx, 0x20
    rdx = t319;

    // 0x141cccef1: shr rdx, cl
    rdx = t320;

    // 0x141cccef4: xor rdx, rax
    rdx = t321;

    // 0x141cccf01: mov rbx, r15
    rbx = v22725;

    // 0x141cccf04: xor rbx, r11
    rbx = t322;

    // 0x141cccf07: imul rbx, r11
    rbx = t323;

    // 0x141cccf0b: mov rcx, rbx
    rcx = v22874;

    // 0x141cccf0e: shr rcx, 0x3c
    rcx = t324;

    // 0x141cccf12: mov rax, rbx
    rax = v22874;

    // 0x141cccf15: shr rax, 0x20
    rax = t325;

    // 0x141cccf19: shr rax, cl
    rax = t326;

    // 0x141cccf1c: imul rdx, r10
    rdx = t327;

    // 0x141cccf20: xor rax, rbx
    rax = t328;

    // 0x141cccf23: imul rax, r11
    rax = t329;

    // 0x141cccf27: xor rdx, rax
    rdx = t330;

    // 0x141cccf34: mov r11, r15
    r11 = v22725;

    // 0x141cccf37: xor r11, r10
    r11 = t331;

    // 0x141cccf3a: imul r11, r10
    r11 = t332;

    // 0x141cccf3e: mov rcx, r11
    rcx = v22936;

    // 0x141cccf41: shr rcx, 0x3c
    rcx = t333;

    // 0x141cccf45: mov rbx, r11
    rbx = v22936;

    // 0x141cccf48: shr rbx, 0x20
    rbx = t334;

    // 0x141cccf4c: shr rbx, cl
    rbx = t335;

    // 0x141cccf59: xor rcx, rdx
    rcx = t336;

    // 0x141cccf5c: xor rbx, r11
    rbx = t337;

    // 0x141cccf5f: imul rbx, r10
    rbx = t338;

    // 0x141cccf63: xor rbx, rax
    rbx = t339;

    // 0x141cccf70: xor rdx, rbx
    rdx = t340;

    // 0x141cccf73: imul r9, rdi
    r9 = t341;

    // 0x141cccf8b: sub r11, r9
    r11 = t342;

    // 0x141cccf8e: imul r11, rdi
    r11 = v23027;

    // 0x141cccf92: or rdx, rcx
    rdx = t343;

    // 0x141cccf95: sete dl
    rdx = t344;

    // 0x141cccfa2: mov rbx, r15
    rbx = v22725;

    // 0x141cccfa9: xor rbx, r10
    rbx = t345;

    // 0x141cccfac: imul rbx, r10
    rbx = t346;

    // 0x141cccfb0: mov rcx, rbx
    rcx = v23070;

    // 0x141cccfb3: shr rcx, 0x3c
    rcx = t347;

    // 0x141cccfb7: mov r13, rbx
    r13 = v23070;

    // 0x141cccfba: shr r13, 0x20
    r13 = t348;

    // 0x141cccfbe: shr r13, cl
    r13 = t349;

    // 0x141cccfc1: xor r13, rbx
    r13 = t350;

    // 0x141cccfc4: imul r13, r10
    r13 = t351;

    // 0x141cccfc8: and r8b, dl
    r8 = t352;

    // 0x141cccfcb: xor r13, rax
    r13 = t353;

    // 0x141cccfdd: sete dl
    rdx = t354;

    // 0x141cccfe0: mov rdi, rdx
    rdi = v23141;

    // 0x141cccfe3: movzx edx, r8b
    rdx = t355;

    // 0x141cccff1: mov r10, r15
    r10 = v22725;

    // 0x141cccff4: xor r10, r8
    r10 = t356;

    // 0x141cccff7: imul r10, r8
    r10 = t357;

    // 0x141cccffb: mov rcx, r10
    rcx = v23160;

    // 0x141cccffe: shr rcx, 0x3c
    rcx = t358;

    // 0x141ccd002: mov rbx, r10
    rbx = v23160;

    // 0x141ccd005: shr rbx, 0x20
    rbx = t359;

    // 0x141ccd009: shr rbx, cl
    rbx = t360;

    // 0x141ccd00c: and edi, edx
    rdi = t361;

    // 0x141ccd012: xor rbx, r10
    rbx = t362;

    // 0x141ccd015: imul rbx, r8
    rbx = t363;

    // 0x141ccd019: xor rbx, rax
    rbx = t364;

    // 0x141ccd01c: add r11, r9
    r11 = t365;

    // 0x141ccd01f: sub rbx, r11
    rbx = t366;

    // 0x141ccd02c: add r15, rbx
    r15 = t367;

    // 0x141ccd039: mov r9, qword ptr [rbp - 0x20]
    r9 = v22299;

    // 0x141ccd03d: mov rdx, r9
    rdx = v23254;

    // 0x141ccd040: xor rdx, rax
    rdx = t368;

    // 0x141ccd043: imul rdx, rax
    rdx = t369;

    // 0x141ccd047: mov rcx, rdx
    rcx = v23265;

    // 0x141ccd04a: shr rcx, 0x3c
    rcx = t370;

    // 0x141ccd04e: mov r10, rdx
    r10 = v23265;

    // 0x141ccd051: shr r10, 0x20
    r10 = t371;

    // 0x141ccd055: shr r10, cl
    r10 = t372;

    // 0x141ccd058: imul r15, rdi
    r15 = t373;

    // 0x141ccd05c: add r15, r11
    r15 = t374;

    // 0x141ccd05f: xor r10, rdx
    r10 = t375;

    // 0x141ccd062: imul r10, rax
    r10 = t376;

    // 0x141ccd070: mov r8, r9
    r8 = v23254;

    // 0x141ccd073: xor r8, rdx
    r8 = t377;

    // 0x141ccd076: imul r8, rdx
    r8 = t378;

    // 0x141ccd07a: mov rcx, r8
    rcx = v23328;

    // 0x141ccd07d: shr rcx, 0x3c
    rcx = t379;

    // 0x141ccd081: mov rax, r8
    rax = v23328;

    // 0x141ccd084: shr rax, 0x20
    rax = t380;

    // 0x141ccd088: shr rax, cl
    rax = t381;

    // 0x141ccd08b: xor rax, r8
    rax = t382;

    // 0x141ccd08e: imul rax, rdx
    rax = t383;

    // 0x141ccd092: xor rax, r10
    rax = t384;

    // 0x141ccd09f: mov r8, r9
    r8 = v23254;

    // 0x141ccd0a2: xor r8, rdx
    r8 = t385;

    // 0x141ccd0a5: imul r8, rdx
    r8 = t386;

    // 0x141ccd0a9: mov rcx, r8
    rcx = v23386;

    // 0x141ccd0ac: shr rcx, 0x3c
    rcx = t387;

    // 0x141ccd0b0: mov r11, r8
    r11 = v23386;

    // 0x141ccd0b3: shr r11, 0x20
    r11 = t388;

    // 0x141ccd0b7: shr r11, cl
    r11 = t389;

    // 0x141ccd0c4: xor rcx, rax
    rcx = t390;

    // 0x141ccd0c7: xor r11, r8
    r11 = t391;

    // 0x141ccd0ca: imul r11, rdx
    r11 = t392;

    // 0x141ccd0ce: xor r11, r10
    r11 = t393;

    // 0x141ccd0db: xor rdx, r11
    rdx = t394;

    // 0x141ccd0e9: mov r12, r14
    r12 = v21976;

    // 0x141ccd0fd: sub r8, r15
    r8 = t395;

    // 0x141ccd107: imul r8, rax
    r8 = v23488;

    // 0x141ccd10b: or rdx, rcx
    rdx = t396;

    // 0x141ccd112: sete al
    rax = t397;

    // 0x141ccd11f: mov r14, r9
    r14 = v23254;

    // 0x141ccd122: mov r11, r9
    r11 = v23254;

    // 0x141ccd125: xor r11, rdx
    r11 = t398;

    // 0x141ccd128: imul r11, rdx
    r11 = t399;

    // 0x141ccd12c: mov rcx, r11
    rcx = v23546;

    // 0x141ccd12f: shr rcx, 0x3c
    rcx = t400;

    // 0x141ccd133: mov rbx, r11
    rbx = v23546;

    // 0x141ccd136: shr rbx, 0x20
    rbx = t401;

    // 0x141ccd13a: shr rbx, cl
    rbx = t402;

    // 0x141ccd13d: and al, sil
    rax = t403;

    // 0x141ccd140: xor rbx, r11
    rbx = t404;

    // 0x141ccd143: imul rbx, rdx
    rbx = t405;

    // 0x141ccd147: xor rbx, r10
    rbx = t406;

    // 0x141ccd156: xor rdx, rbx
    rdx = t407;

    // 0x141ccd15d: sete cl
    rcx = t408;

    // 0x141ccd160: mov r9, rcx
    r9 = v23627;

    // 0x141ccd16d: mov r11, r14
    r11 = v23535;

    // 0x141ccd170: xor r11, rsi
    r11 = t409;

    // 0x141ccd173: imul r11, rsi
    r11 = t410;

    // 0x141ccd177: mov rcx, r11
    rcx = v23642;

    // 0x141ccd17a: shr rcx, 0x3c
    rcx = t411;

    // 0x141ccd17e: mov rdx, r11
    rdx = v23642;

    // 0x141ccd181: shr rdx, 0x20
    rdx = t412;

    // 0x141ccd185: shr rdx, cl
    rdx = t413;

    // 0x141ccd188: movzx eax, al
    rax = t414;

    // 0x141ccd18b: and r9d, eax
    r9 = t415;

    // 0x141ccd192: xor rdx, r11
    rdx = t416;

    // 0x141ccd195: imul rdx, rsi
    rdx = t417;

    // 0x141ccd199: xor rdx, r10
    rdx = t418;

    // 0x141ccd19c: sub rdx, r15
    rdx = t419;

    // 0x141ccd19f: sub rdx, r8
    rdx = t420;

    // 0x141ccd1ac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v22353;

    // 0x141ccd1b0: mov r10, rdi
    r10 = v23730;

    // 0x141ccd1ba: mov rcx, r10
    rcx = v23741;

    // 0x141ccd1c1: mov rax, r10
    rax = v23741;

    // 0x141ccd1d5: add r13, rdx
    r13 = t421;

    // 0x141ccd1db: imul rax, rsi
    rax = 0xf0727b9d7ad23aae;

    // 0x141ccd1e9: mov rsi, rdi
    rsi = v23730;

    // 0x141ccd1f3: mov rcx, rsi
    rcx = v23802;

    // 0x141ccd1fa: mov r10, rsi
    r10 = v23802;

    // 0x141ccd225: mov r10, rdi
    r10 = v23730;

    // 0x141ccd22f: mov rcx, r10
    rcx = v23869;

    // 0x141ccd236: mov r11, r10
    r11 = v23869;

    // 0x141ccd257: imul r13, r9
    r13 = t422;

    // 0x141ccd25e: mov r9, qword ptr [rbp - 0x80]
    r9 = v22195;

    // 0x141ccd265: lea r10, [r8 + r13]
    r10 = t423;

    // 0x141ccd269: add r10, r15
    r10 = t424;

    // 0x141ccd276: sub rdx, r10
    rdx = t425;

    // 0x141ccd281: imul rdx, r11
    rdx = v23952;

    // 0x141ccd28b: movabs rsi, 0x169292598b52d6d5
    rsi = 0x169292598b52d6d5;

    // 0x141ccd295: mov r14, rdi
    r14 = v23730;

    // 0x141ccd29b: imul r14, rsi
    r14 = 0x69b2f980d1db3779;

    // 0x141ccd29f: mov rcx, r14
    rcx = v23997;

    // 0x141ccd2a6: mov r11, r14
    r11 = v23997;

    // 0x141ccd2b0: and bl, r9b
    rbx = 0x98b3d100;

    // 0x141ccd2bd: movabs rcx, 0x8ea9845e01e725b6
    rcx = 0x8ea9845e01e725b6;

    // 0x141ccd2cd: sete r12b
    r12 = 0x0;

    // 0x141ccd2d1: movabs r11, 0x235d8b15ddc746e7
    r11 = 0x235d8b15ddc746e7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t495;
    *(uint8_t*)0x7fff001fef9e = t496;
    *(uint8_t*)0x7fff001fef9d = t497;
    *(uint8_t*)0x7fff001fef9c = t498;
    *(uint8_t*)0x7fff001fef9b = t499;
    *(uint8_t*)0x7fff001fef9a = t500;
    *(uint8_t*)0x7fff001fef99 = t501;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140435fe6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a76f97: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a76fa5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a76fb7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a76fc9: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141a76fde: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142a07044: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a0710f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x142a07138: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2978;

    // 0x142a07192: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x57be70d36a77c774;

    // 0x142a0719f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3181;

    // 0x142a071b3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x54af69fb726f32a8;

    // 0x142a071bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3220;

    // 0x142a071c1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v3147;

    // 0x142a071cb: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x142a07203: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x26e49ee334b6a41d;

    // 0x142a07216: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x26e49ee334b6a41e;

    // 0x142a0721c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3345;

    // 0x142a07262: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3417;

    // 0x142a07293: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t516;
    *(uint8_t*)0x7fff001fee06 = t517;
    *(uint8_t*)0x7fff001fee05 = t518;
    *(uint8_t*)0x7fff001fee04 = t519;
    *(uint8_t*)0x7fff001fee03 = t520;
    *(uint8_t*)0x7fff001fee02 = t521;
    *(uint8_t*)0x7fff001fee01 = t522;
    *(uint64_t*)0x7fff001fee00 = v3505;

    // 0x142a0736e: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v3413;

    // 0x142a07387: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3787;

    // 0x142a073a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t523;
    *(uint8_t*)0x7fff001fed5e = t524;
    *(uint8_t*)0x7fff001fed5d = t525;
    *(uint8_t*)0x7fff001fed5c = t526;
    *(uint8_t*)0x7fff001fed5b = t527;
    *(uint8_t*)0x7fff001fed5a = t528;
    *(uint8_t*)0x7fff001fed59 = t529;
    *(uint64_t*)0x7fff001fed58 = v3808;

    // 0x142a073b7: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2837;

    // 0x142a07408: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07410: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0742b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4010;

    // 0x142a07559: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t530;
    *(uint8_t*)0x7fff001fed76 = t531;
    *(uint8_t*)0x7fff001fed75 = t532;
    *(uint8_t*)0x7fff001fed74 = t533;
    *(uint8_t*)0x7fff001fed73 = t534;
    *(uint8_t*)0x7fff001fed72 = t535;
    *(uint8_t*)0x7fff001fed71 = t536;
    *(uint64_t*)0x7fff001fed70 = v4365;

    // 0x142a07576: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4407;

    // 0x142a0757f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t537;
    *(uint8_t*)0x7fff001fedee = t538;
    *(uint8_t*)0x7fff001feded = t539;
    *(uint8_t*)0x7fff001fedec = t540;
    *(uint8_t*)0x7fff001fedeb = t541;
    *(uint8_t*)0x7fff001fedea = t542;
    *(uint8_t*)0x7fff001fede9 = t543;
    *(uint64_t*)0x7fff001fede8 = v4420;

    // 0x142a07588: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t544;
    *(uint8_t*)0x7fff001fed96 = t545;
    *(uint8_t*)0x7fff001fed95 = t546;
    *(uint8_t*)0x7fff001fed94 = t547;
    *(uint8_t*)0x7fff001fed93 = t548;
    *(uint8_t*)0x7fff001fed92 = t549;
    *(uint8_t*)0x7fff001fed91 = t550;
    *(uint64_t*)0x7fff001fed90 = v4433;

    // 0x142a07597: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t551;
    *(uint8_t*)0x7fff001fed8e = t552;
    *(uint8_t*)0x7fff001fed8d = t553;
    *(uint8_t*)0x7fff001fed8c = t554;
    *(uint8_t*)0x7fff001fed8b = t555;
    *(uint8_t*)0x7fff001fed8a = t556;
    *(uint8_t*)0x7fff001fed89 = t557;
    *(uint64_t*)0x7fff001fed88 = v4446;

    // 0x142a075a1: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v3806;

    // 0x142a075b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t558;
    *(uint8_t*)0x7fff001fed86 = t559;
    *(uint8_t*)0x7fff001fed85 = t560;
    *(uint8_t*)0x7fff001fed84 = t561;
    *(uint8_t*)0x7fff001fed83 = t562;
    *(uint8_t*)0x7fff001fed82 = t563;
    *(uint8_t*)0x7fff001fed81 = t564;
    *(uint64_t*)0x7fff001fed80 = v4474;

    // 0x142a075c5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4487;

    // 0x142a075db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4504;

    // 0x142a07612: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0xf5;
    *(uint64_t*)0x7fff001ff008 = v4119;

    // 0x142a0762c: cmp rbx, rax
    *(bytes<0>*)<sym> = t565;

    // 0x142a07658: and edx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x142a0765a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t567;
    *(uint8_t*)0x7fff001fedde = t568;
    *(uint8_t*)0x7fff001feddd = t569;
    *(uint8_t*)0x7fff001feddc = t570;
    *(uint8_t*)0x7fff001feddb = t571;
    *(uint8_t*)0x7fff001fedda = t572;
    *(uint8_t*)0x7fff001fedd9 = t573;
    *(uint64_t*)0x7fff001fedd8 = v4650;

    // 0x142a07669: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4679;

    // 0x142a0777f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4998;

    // 0x142a077c0: and r8d, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x142a077c3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t575;
    *(uint8_t*)0x7fff001fee16 = t576;
    *(uint8_t*)0x7fff001fee15 = t577;
    *(uint8_t*)0x7fff001fee14 = t578;
    *(uint8_t*)0x7fff001fee13 = t579;
    *(uint8_t*)0x7fff001fee12 = t580;
    *(uint8_t*)0x7fff001fee11 = t581;
    *(uint64_t*)0x7fff001fee10 = v5085;

    // 0x142a077d1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t582;
    *(uint8_t*)0x7fff001feda6 = t583;
    *(uint8_t*)0x7fff001feda5 = t584;
    *(uint8_t*)0x7fff001feda4 = t585;
    *(uint8_t*)0x7fff001feda3 = t586;
    *(uint8_t*)0x7fff001feda2 = t587;
    *(uint8_t*)0x7fff001feda1 = t588;
    *(uint64_t*)0x7fff001feda0 = v5114;

    // 0x142a077ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t589;
    *(uint8_t*)0x7fff001fedf6 = t590;
    *(uint8_t*)0x7fff001fedf5 = t591;
    *(uint8_t*)0x7fff001fedf4 = t592;
    *(uint8_t*)0x7fff001fedf3 = t593;
    *(uint8_t*)0x7fff001fedf2 = t594;
    *(uint8_t*)0x7fff001fedf1 = t595;
    *(uint64_t*)0x7fff001fedf0 = v5175;

    // 0x142a07816: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5206;

    // 0x142a078e3: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5437;

    // 0x142a0792d: cmp r15, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x142a0793a: movzx ecx, dl
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x142a0793d: and r10d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x142a079c1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v5736;

    // 0x142a079e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t607;
    *(uint8_t*)0x7fff001fedf6 = t608;
    *(uint8_t*)0x7fff001fedf5 = t609;
    *(uint8_t*)0x7fff001fedf4 = t610;
    *(uint8_t*)0x7fff001fedf3 = t611;
    *(uint8_t*)0x7fff001fedf2 = t612;
    *(uint8_t*)0x7fff001fedf1 = t613;
    *(uint64_t*)0x7fff001fedf0 = v5786;

    // 0x142a07a1e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t614;
    *(uint8_t*)0x7fff001fedee = t615;
    *(uint8_t*)0x7fff001feded = t616;
    *(uint8_t*)0x7fff001fedec = t617;
    *(uint8_t*)0x7fff001fedeb = t618;
    *(uint8_t*)0x7fff001fedea = t619;
    *(uint8_t*)0x7fff001fede9 = t620;
    *(uint64_t*)0x7fff001fede8 = v5873;

    // 0x142a07a30: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v5736;

    // 0x142a07a33: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v5895;

    // 0x142a07a8e: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t628;
    *(uint8_t*)0x7fff001fee76 = t629;
    *(uint8_t*)0x7fff001fee75 = t630;
    *(uint8_t*)0x7fff001fee74 = t631;
    *(uint8_t*)0x7fff001fee73 = t632;
    *(uint8_t*)0x7fff001fee72 = t633;
    *(uint8_t*)0x7fff001fee71 = t634;
    *(uint64_t*)0x7fff001fee70 = v6015;

    // 0x142a07ab9: cmp r11, r15
    *(bytes<0>*)<sym> = 0xffffffd4080a160b;

    // 0x142a07ac6: cmp r11, r15
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142a07ae7: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t635;
    *(uint8_t*)0x7fff001fef2e = t636;
    *(uint8_t*)0x7fff001fef2d = t637;
    *(uint8_t*)0x7fff001fef2c = t638;
    *(uint8_t*)0x7fff001fef2b = t639;
    *(uint8_t*)0x7fff001fef2a = t640;
    *(uint8_t*)0x7fff001fef29 = t641;
    *(uint64_t*)0x7fff001fef28 = v6149;

    // 0x142a07b79: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t642;
    *(uint8_t*)0x7fff001fef36 = t643;
    *(uint8_t*)0x7fff001fef35 = t644;
    *(uint8_t*)0x7fff001fef34 = t645;
    *(uint8_t*)0x7fff001fef33 = t646;
    *(uint8_t*)0x7fff001fef32 = t647;
    *(uint8_t*)0x7fff001fef31 = t648;
    *(uint64_t*)0x7fff001fef30 = v6345;

    // 0x142a07bb3: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t649;
    *(uint8_t*)0x7fff001fef96 = t650;
    *(uint8_t*)0x7fff001fef95 = t651;
    *(uint8_t*)0x7fff001fef94 = t652;
    *(uint8_t*)0x7fff001fef93 = t653;
    *(uint8_t*)0x7fff001fef92 = t654;
    *(uint8_t*)0x7fff001fef91 = t655;
    *(uint64_t*)0x7fff001fef90 = v6401;

    // 0x142a07c3e: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v6574;

    // 0x142a07cc6: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v6731;

    // 0x142a07cd4: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t670;
    *(uint8_t*)0x7fff001feff6 = t671;
    *(uint8_t*)0x7fff001feff5 = t672;
    *(uint8_t*)0x7fff001feff4 = t673;
    *(uint8_t*)0x7fff001feff3 = t674;
    *(uint8_t*)0x7fff001feff2 = t675;
    *(uint8_t*)0x7fff001feff1 = t676;
    *(uint64_t*)0x7fff001feff0 = v6750;

    // 0x1403933ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x140393403;

    // 0x1403be292: call 0x14038d2b0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3b;
    *(uint8_t*)0x7fff001fee31 = 0xe2;
    *(uint64_t*)0x7fff001fee30 = 0x1403be297;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t677;
    *(uint8_t*)0x7fff001fee3e = t678;
    *(uint8_t*)0x7fff001fee3d = t679;
    *(uint8_t*)0x7fff001fee3c = t680;
    *(uint8_t*)0x7fff001fee3b = t681;
    *(uint8_t*)0x7fff001fee3a = t682;
    *(uint8_t*)0x7fff001fee39 = t683;
    *(uint64_t*)0x7fff001fee38 = v7001;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t684;
    *(uint8_t*)0x7fff001fee66 = t685;
    *(uint8_t*)0x7fff001fee65 = t686;
    *(uint8_t*)0x7fff001fee64 = t687;
    *(uint8_t*)0x7fff001fee63 = t688;
    *(uint8_t*)0x7fff001fee62 = t689;
    *(uint8_t*)0x7fff001fee61 = t690;
    *(uint64_t*)0x7fff001fee60 = v7007;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x60;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x4;
    *(uint64_t*)0x7fff001fee78 = v7011;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t691;
    *(uint8_t*)0x7fff001fee86 = t692;
    *(uint8_t*)0x7fff001fee85 = t693;
    *(uint8_t*)0x7fff001fee84 = t694;
    *(uint8_t*)0x7fff001fee83 = t695;
    *(uint8_t*)0x7fff001fee82 = t696;
    *(uint8_t*)0x7fff001fee81 = t697;
    *(uint64_t*)0x7fff001fee80 = v7013;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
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

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t698;
    *(uint8_t*)0x7fff001feebe = t699;
    *(uint8_t*)0x7fff001feebd = t700;
    *(uint8_t*)0x7fff001feebc = t701;
    *(uint8_t*)0x7fff001feebb = t702;
    *(uint8_t*)0x7fff001feeba = t703;
    *(uint8_t*)0x7fff001feeb9 = t704;
    *(uint64_t*)0x7fff001feeb8 = v7021;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t705;
    *(uint8_t*)0x7fff001fee2e = t706;
    *(uint8_t*)0x7fff001fee2d = t707;
    *(uint8_t*)0x7fff001fee2c = t708;
    *(uint8_t*)0x7fff001fee2b = t709;
    *(uint8_t*)0x7fff001fee2a = t710;
    *(uint8_t*)0x7fff001fee29 = t711;
    *(uint64_t*)0x7fff001fee28 = v7033;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7287;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t712;
    *(uint8_t*)0x7fff001fee2e = t713;
    *(uint8_t*)0x7fff001fee2d = t714;
    *(uint8_t*)0x7fff001fee2c = t715;
    *(uint8_t*)0x7fff001fee2b = t716;
    *(uint8_t*)0x7fff001fee2a = t717;
    *(uint8_t*)0x7fff001fee29 = t718;
    *(uint64_t*)0x7fff001fee28 = v7301;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7335;

    // 0x14038d31c: call 0x14038d3bb
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd3;
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t719;
    *(uint8_t*)0x7fff001fee26 = t720;
    *(uint8_t*)0x7fff001fee25 = t721;
    *(uint8_t*)0x7fff001fee24 = t722;
    *(uint8_t*)0x7fff001fee23 = t723;
    *(uint8_t*)0x7fff001fee22 = t724;
    *(uint8_t*)0x7fff001fee21 = t725;
    *(uint64_t*)0x7fff001fee20 = v7348;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t726;
    *(uint8_t*)0x7fff001fee1e = t727;
    *(uint8_t*)0x7fff001fee1d = t728;
    *(uint8_t*)0x7fff001fee1c = t729;
    *(uint8_t*)0x7fff001fee1b = t730;
    *(uint8_t*)0x7fff001fee1a = t731;
    *(uint8_t*)0x7fff001fee19 = t732;
    *(uint64_t*)0x7fff001fee18 = v7051;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7410;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t733;
    *(uint8_t*)0x7fff001fef1e = t734;
    *(uint8_t*)0x7fff001fef1d = t735;
    *(uint8_t*)0x7fff001fef1c = t736;
    *(uint8_t*)0x7fff001fef1b = t737;
    *(uint8_t*)0x7fff001fef1a = t738;
    *(uint8_t*)0x7fff001fef19 = t739;
    *(uint64_t*)0x7fff001fef18 = v7031;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t740;
    *(uint8_t*)0x7fff001fef26 = t741;
    *(uint8_t*)0x7fff001fef25 = t742;
    *(uint8_t*)0x7fff001fef24 = t743;
    *(uint8_t*)0x7fff001fef23 = t744;
    *(uint8_t*)0x7fff001fef22 = t745;
    *(uint8_t*)0x7fff001fef21 = t746;
    *(uint64_t*)0x7fff001fef20 = v7426;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t747;
    *(uint8_t*)0x7fff001fef2e = t748;
    *(uint8_t*)0x7fff001fef2d = t749;
    *(uint8_t*)0x7fff001fef2c = t750;
    *(uint8_t*)0x7fff001fef2b = t751;
    *(uint8_t*)0x7fff001fef2a = t752;
    *(uint8_t*)0x7fff001fef29 = t753;
    *(uint64_t*)0x7fff001fef28 = v7035;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t754;
    *(uint8_t*)0x7fff001fef36 = t755;
    *(uint8_t*)0x7fff001fef35 = t756;
    *(uint8_t*)0x7fff001fef34 = t757;
    *(uint8_t*)0x7fff001fef33 = t758;
    *(uint8_t*)0x7fff001fef32 = t759;
    *(uint8_t*)0x7fff001fef31 = t760;
    *(uint64_t*)0x7fff001fef30 = v7037;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7039;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t761;
    *(uint8_t*)0x7fff001fef56 = t762;
    *(uint8_t*)0x7fff001fef55 = t763;
    *(uint8_t*)0x7fff001fef54 = t764;
    *(uint8_t*)0x7fff001fef53 = t765;
    *(uint8_t*)0x7fff001fef52 = t766;
    *(uint8_t*)0x7fff001fef51 = t767;
    *(uint64_t*)0x7fff001fef50 = v7043;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v7045;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t768;
    *(uint8_t*)0x7fff001fef86 = t769;
    *(uint8_t*)0x7fff001fef85 = t770;
    *(uint8_t*)0x7fff001fef84 = t771;
    *(uint8_t*)0x7fff001fef83 = t772;
    *(uint8_t*)0x7fff001fef82 = t773;
    *(uint8_t*)0x7fff001fef81 = t774;
    *(uint64_t*)0x7fff001fef80 = v7423;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t775;
    *(uint8_t*)0x7fff001fef8e = t776;
    *(uint8_t*)0x7fff001fef8d = t777;
    *(uint8_t*)0x7fff001fef8c = t778;
    *(uint8_t*)0x7fff001fef8b = t779;
    *(uint8_t*)0x7fff001fef8a = t780;
    *(uint8_t*)0x7fff001fef89 = t781;
    *(uint64_t*)0x7fff001fef88 = v7053;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t782;
    *(uint8_t*)0x7fff001fefa6 = t783;
    *(uint8_t*)0x7fff001fefa5 = t784;
    *(uint8_t*)0x7fff001fefa4 = t785;
    *(uint8_t*)0x7fff001fefa3 = t786;
    *(uint8_t*)0x7fff001fefa2 = t787;
    *(uint8_t*)0x7fff001fefa1 = t788;
    *(uint64_t*)0x7fff001fefa0 = v7057;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x140133c8d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7726;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7748;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t789;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = v7114;
    *(uint8_t*)0x7fff001fec5e = v7115;
    *(uint8_t*)0x7fff001fec5d = v7116;
    *(uint8_t*)0x7fff001fec5c = v7117;
    *(uint8_t*)0x7fff001fec5b = v7118;
    *(uint8_t*)0x7fff001fec5a = v7119;
    *(uint8_t*)0x7fff001fec59 = v7120;
    *(uint8_t*)0x7fff001fec57 = v7095;
    *(uint8_t*)0x7fff001fec56 = v7096;
    *(uint8_t*)0x7fff001fec55 = v7097;
    *(uint8_t*)0x7fff001fec54 = v7098;
    *(uint8_t*)0x7fff001fec53 = v7099;
    *(uint8_t*)0x7fff001fec52 = v7100;
    *(uint8_t*)0x7fff001fec51 = v7101;
    *(uint128_t*)0x7fff001fec50 = v7781;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t790;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = v7144;
    *(uint8_t*)0x7fff001fec7e = v7145;
    *(uint8_t*)0x7fff001fec7d = v7146;
    *(uint8_t*)0x7fff001fec7c = v7147;
    *(uint8_t*)0x7fff001fec7b = v7148;
    *(uint8_t*)0x7fff001fec7a = v7149;
    *(uint8_t*)0x7fff001fec79 = v7150;
    *(uint8_t*)0x7fff001fec77 = v7125;
    *(uint8_t*)0x7fff001fec76 = v7126;
    *(uint8_t*)0x7fff001fec75 = v7127;
    *(uint8_t*)0x7fff001fec74 = v7128;
    *(uint8_t*)0x7fff001fec73 = v7129;
    *(uint8_t*)0x7fff001fec72 = v7130;
    *(uint8_t*)0x7fff001fec71 = v7131;
    *(uint128_t*)0x7fff001fec70 = v7858;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t791;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = v7185;
    *(uint8_t*)0x7fff001fec9e = v7186;
    *(uint8_t*)0x7fff001fec9d = v7187;
    *(uint8_t*)0x7fff001fec9c = v7188;
    *(uint8_t*)0x7fff001fec9b = v7189;
    *(uint8_t*)0x7fff001fec9a = v7190;
    *(uint8_t*)0x7fff001fec99 = v7191;
    *(uint8_t*)0x7fff001fec97 = v7174;
    *(uint8_t*)0x7fff001fec96 = v7175;
    *(uint8_t*)0x7fff001fec95 = v7176;
    *(uint8_t*)0x7fff001fec94 = v7177;
    *(uint8_t*)0x7fff001fec93 = v7178;
    *(uint8_t*)0x7fff001fec92 = v7179;
    *(uint8_t*)0x7fff001fec91 = v7180;
    *(uint128_t*)0x7fff001fec90 = v7935;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t792;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = v7291;
    *(uint8_t*)0x7fff001fecde = v7292;
    *(uint8_t*)0x7fff001fecdd = v7293;
    *(uint8_t*)0x7fff001fecdc = v7294;
    *(uint8_t*)0x7fff001fecdb = v7295;
    *(uint8_t*)0x7fff001fecda = v7296;
    *(uint8_t*)0x7fff001fecd9 = v7297;
    *(uint8_t*)0x7fff001fecd7 = v7253;
    *(uint8_t*)0x7fff001fecd6 = v7254;
    *(uint8_t*)0x7fff001fecd5 = v7255;
    *(uint8_t*)0x7fff001fecd4 = v7256;
    *(uint8_t*)0x7fff001fecd3 = v7257;
    *(uint8_t*)0x7fff001fecd2 = v7258;
    *(uint8_t*)0x7fff001fecd1 = v7259;
    *(uint128_t*)0x7fff001fecd0 = v8088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed00 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t793;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v7481;
    *(uint8_t*)0x7fff001fed3e = v7482;
    *(uint8_t*)0x7fff001fed3d = v7483;
    *(uint8_t*)0x7fff001fed3c = v7484;
    *(uint8_t*)0x7fff001fed3b = v7485;
    *(uint8_t*)0x7fff001fed3a = v7486;
    *(uint8_t*)0x7fff001fed39 = v7487;
    *(uint8_t*)0x7fff001fed37 = v7470;
    *(uint8_t*)0x7fff001fed36 = v7471;
    *(uint8_t*)0x7fff001fed35 = v7472;
    *(uint8_t*)0x7fff001fed34 = v7473;
    *(uint8_t*)0x7fff001fed33 = v7474;
    *(uint8_t*)0x7fff001fed32 = v7475;
    *(uint8_t*)0x7fff001fed31 = v7476;
    *(uint128_t*)0x7fff001fed30 = v8317;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t794;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v7503;
    *(uint8_t*)0x7fff001fed4e = v7504;
    *(uint8_t*)0x7fff001fed4d = v7505;
    *(uint8_t*)0x7fff001fed4c = v7506;
    *(uint8_t*)0x7fff001fed4b = v7507;
    *(uint8_t*)0x7fff001fed4a = v7508;
    *(uint8_t*)0x7fff001fed49 = v7509;
    *(uint8_t*)0x7fff001fed47 = v7492;
    *(uint8_t*)0x7fff001fed46 = v7493;
    *(uint8_t*)0x7fff001fed45 = v7494;
    *(uint8_t*)0x7fff001fed44 = v7495;
    *(uint8_t*)0x7fff001fed43 = v7496;
    *(uint8_t*)0x7fff001fed42 = v7497;
    *(uint8_t*)0x7fff001fed41 = v7498;
    *(uint128_t*)0x7fff001fed40 = v8356;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t795;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v7544;
    *(uint8_t*)0x7fff001fed6e = v7545;
    *(uint8_t*)0x7fff001fed6d = v7546;
    *(uint8_t*)0x7fff001fed6c = v7547;
    *(uint8_t*)0x7fff001fed6b = v7548;
    *(uint8_t*)0x7fff001fed6a = v7549;
    *(uint8_t*)0x7fff001fed69 = v7550;
    *(uint8_t*)0x7fff001fed67 = v7525;
    *(uint8_t*)0x7fff001fed66 = v7526;
    *(uint8_t*)0x7fff001fed65 = v7527;
    *(uint8_t*)0x7fff001fed64 = v7528;
    *(uint8_t*)0x7fff001fed63 = v7529;
    *(uint8_t*)0x7fff001fed62 = v7530;
    *(uint8_t*)0x7fff001fed61 = v7531;
    *(uint128_t*)0x7fff001fed60 = v8433;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t796;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v7604;
    *(uint8_t*)0x7fff001fed9e = v7605;
    *(uint8_t*)0x7fff001fed9d = v7606;
    *(uint8_t*)0x7fff001fed9c = v7607;
    *(uint8_t*)0x7fff001fed9b = v7608;
    *(uint8_t*)0x7fff001fed9a = v7609;
    *(uint8_t*)0x7fff001fed99 = v7610;
    *(uint8_t*)0x7fff001fed97 = v7585;
    *(uint8_t*)0x7fff001fed96 = v7586;
    *(uint8_t*)0x7fff001fed95 = v7587;
    *(uint8_t*)0x7fff001fed94 = v7588;
    *(uint8_t*)0x7fff001fed93 = v7589;
    *(uint8_t*)0x7fff001fed92 = v7590;
    *(uint8_t*)0x7fff001fed91 = v7591;
    *(uint128_t*)0x7fff001fed90 = v8548;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v7634;
    *(uint8_t*)0x7fff001fedae = v7635;
    *(uint8_t*)0x7fff001fedad = v7636;
    *(uint8_t*)0x7fff001fedac = v7637;
    *(uint8_t*)0x7fff001fedab = v7638;
    *(uint8_t*)0x7fff001fedaa = v7639;
    *(uint8_t*)0x7fff001feda9 = v7640;
    *(uint8_t*)0x7fff001feda7 = v7615;
    *(uint8_t*)0x7fff001feda6 = v7616;
    *(uint8_t*)0x7fff001feda5 = v7617;
    *(uint8_t*)0x7fff001feda4 = v7618;
    *(uint8_t*)0x7fff001feda3 = v7619;
    *(uint8_t*)0x7fff001feda2 = v7620;
    *(uint8_t*)0x7fff001feda1 = v7621;
    *(uint128_t*)0x7fff001feda0 = v8587;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t798;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v7645;
    *(uint8_t*)0x7fff001fedbe = v7646;
    *(uint8_t*)0x7fff001fedbd = v7647;
    *(uint8_t*)0x7fff001fedbc = v7648;
    *(uint8_t*)0x7fff001fedbb = v7649;
    *(uint8_t*)0x7fff001fedba = v7650;
    *(uint8_t*)0x7fff001fedb9 = v7651;
    *(uint8_t*)0x7fff001fedb7 = v7626;
    *(uint8_t*)0x7fff001fedb6 = v7627;
    *(uint8_t*)0x7fff001fedb5 = v7628;
    *(uint8_t*)0x7fff001fedb4 = v7629;
    *(uint8_t*)0x7fff001fedb3 = v7630;
    *(uint8_t*)0x7fff001fedb2 = v7631;
    *(uint8_t*)0x7fff001fedb1 = v7632;
    *(uint128_t*)0x7fff001fedb0 = v8626;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8f616: push rbp
    *(uint8_t*)0x7fff001fec47 = t761;
    *(uint8_t*)0x7fff001fec46 = t762;
    *(uint8_t*)0x7fff001fec45 = t763;
    *(uint8_t*)0x7fff001fec44 = t764;
    *(uint8_t*)0x7fff001fec43 = t765;
    *(uint8_t*)0x7fff001fec42 = t766;
    *(uint8_t*)0x7fff001fec41 = t767;
    *(uint64_t*)0x7fff001fec40 = v7043;

    // 0x141a8f64c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fec2f = t799;
    *(uint8_t*)0x7fff001fec2e = t800;
    *(uint8_t*)0x7fff001fec2d = t801;
    *(uint8_t*)0x7fff001fec2c = t802;
    *(uint8_t*)0x7fff001fec2b = t803;
    *(uint8_t*)0x7fff001fec2a = t804;
    *(uint8_t*)0x7fff001fec29 = t805;
    *(uint64_t*)0x7fff001fec28 = v8794;

    // 0x141a8f678: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fec37 = t806;
    *(uint8_t*)0x7fff001fec36 = t807;
    *(uint8_t*)0x7fff001fec35 = t808;
    *(uint8_t*)0x7fff001fec34 = t809;
    *(uint8_t*)0x7fff001fec33 = t810;
    *(uint8_t*)0x7fff001fec32 = t811;
    *(uint8_t*)0x7fff001fec31 = t812;
    *(uint64_t*)0x7fff001fec30 = v8815;

    // 0x141a8f684: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fec10 = v8828;

    // 0x141a8f690: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fec18 = v8841;

    // 0x141a8f69c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fec27 = t813;
    *(uint8_t*)0x7fff001fec26 = t814;
    *(uint8_t*)0x7fff001fec25 = t815;
    *(uint8_t*)0x7fff001fec24 = t816;
    *(uint8_t*)0x7fff001fec23 = t817;
    *(uint8_t*)0x7fff001fec22 = t818;
    *(uint8_t*)0x7fff001fec21 = t819;
    *(uint64_t*)0x7fff001fec20 = v8854;

    // 0x141a8f6a0: mov qword ptr [r11 - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t820;
    *(uint8_t*)0x7fff001feff6 = t821;
    *(uint8_t*)0x7fff001feff5 = t822;
    *(uint8_t*)0x7fff001feff4 = t823;
    *(uint8_t*)0x7fff001feff3 = t824;
    *(uint8_t*)0x7fff001feff2 = t825;
    *(uint8_t*)0x7fff001feff1 = t826;
    *(uint64_t*)0x7fff001feff0 = v8809;

    // 0x141a8f6a4: mov qword ptr [r11 - 0x10], r15
    *(uint8_t*)0x7fff001fefef = t827;
    *(uint8_t*)0x7fff001fefee = t828;
    *(uint8_t*)0x7fff001fefed = t829;
    *(uint8_t*)0x7fff001fefec = t830;
    *(uint8_t*)0x7fff001fefeb = t831;
    *(uint8_t*)0x7fff001fefea = t832;
    *(uint8_t*)0x7fff001fefe9 = t833;
    *(uint64_t*)0x7fff001fefe8 = v8786;

    // 0x141a8f6a8: mov qword ptr [r11 - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t834;
    *(uint8_t*)0x7fff001fefe6 = t835;
    *(uint8_t*)0x7fff001fefe5 = t836;
    *(uint8_t*)0x7fff001fefe4 = t837;
    *(uint8_t*)0x7fff001fefe3 = t838;
    *(uint8_t*)0x7fff001fefe2 = t839;
    *(uint8_t*)0x7fff001fefe1 = t840;
    *(uint64_t*)0x7fff001fefe0 = v8807;

    // 0x141a8f6ac: mov qword ptr [r11 - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8784;

    // 0x141a8f6b0: mov qword ptr [r11 - 0x28], rbx
    *(uint8_t*)0x7fff001fefd7 = t841;
    *(uint8_t*)0x7fff001fefd6 = t842;
    *(uint8_t*)0x7fff001fefd5 = t843;
    *(uint8_t*)0x7fff001fefd4 = t844;
    *(uint8_t*)0x7fff001fefd3 = t845;
    *(uint8_t*)0x7fff001fefd2 = t846;
    *(uint8_t*)0x7fff001fefd1 = t847;
    *(uint64_t*)0x7fff001fefd0 = v8788;

    // 0x141a8f6b4: mov qword ptr [r11 - 0x30], rdi
    *(uint8_t*)0x7fff001fefcf = t806;
    *(uint8_t*)0x7fff001fefce = t807;
    *(uint8_t*)0x7fff001fefcd = t808;
    *(uint8_t*)0x7fff001fefcc = t809;
    *(uint8_t*)0x7fff001fefcb = t810;
    *(uint8_t*)0x7fff001fefca = t811;
    *(uint8_t*)0x7fff001fefc9 = t812;
    *(uint64_t*)0x7fff001fefc8 = v8815;

    // 0x141a8f6b8: mov qword ptr [r11 - 0x38], rdx
    *(uint8_t*)0x7fff001fefc7 = t848;
    *(uint8_t*)0x7fff001fefc6 = t849;
    *(uint8_t*)0x7fff001fefc5 = t850;
    *(uint8_t*)0x7fff001fefc4 = t851;
    *(uint8_t*)0x7fff001fefc3 = t852;
    *(uint8_t*)0x7fff001fefc2 = t853;
    *(uint8_t*)0x7fff001fefc1 = t854;
    *(uint64_t*)0x7fff001fefc0 = v8811;

    // 0x141a8f6bc: mov qword ptr [r11 - 0x40], r8
    *(uint8_t*)0x7fff001fefbf = t855;
    *(uint8_t*)0x7fff001fefbe = t856;
    *(uint8_t*)0x7fff001fefbd = t857;
    *(uint8_t*)0x7fff001fefbc = t858;
    *(uint8_t*)0x7fff001fefbb = t859;
    *(uint8_t*)0x7fff001fefba = t860;
    *(uint8_t*)0x7fff001fefb9 = t861;
    *(uint64_t*)0x7fff001fefb8 = v8813;

    // 0x141a8f6c4: mov qword ptr [r11 - 0x48], 0xeac0e9a
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0xe;
    *(uint64_t*)0x7fff001fefb0 = 0xeac0e9a;

    // 0x141a8f6cc: mov qword ptr [rax + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8955;

    // 0x141a8f70b: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fec38 = v8999;

    // 0x141a8f715: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8f726: movups xmmword ptr [rsi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x141a8f73a: mov qword ptr [rdx], r15
    *(uint64_t*)0x7fff001feec0 = v8997;

    // 0x141a8f741: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee60 = v8979;

    // 0x141a8f74c: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v9093;

    // 0x141a8f750: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fecd7 = t862;
    *(uint8_t*)0x7fff001fecd6 = t863;
    *(uint8_t*)0x7fff001fecd5 = t864;
    *(uint8_t*)0x7fff001fecd4 = t865;
    *(uint8_t*)0x7fff001fecd3 = t866;
    *(uint8_t*)0x7fff001fecd2 = t867;
    *(uint8_t*)0x7fff001fecd1 = t868;
    *(uint64_t*)0x7fff001fecd0 = v9091;

    // 0x141a8f758: mov qword ptr [r12 + 0xa0], r11
    *(uint64_t*)0x7fff001fecf0 = v8987;

    // 0x141a8f76d: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fed38 = v9132;

    // 0x141a8f77c: mov qword ptr [r12 + 0x118], rcx
    *(uint64_t*)0x7fff001fed68 = v9145;

    // 0x141a8f788: mov qword ptr [r12 + 0x148], r8
    *(uint64_t*)0x7fff001fed98 = v9158;

    // 0x141a8f7a1: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001feda7 = t869;
    *(uint8_t*)0x7fff001feda6 = t870;
    *(uint8_t*)0x7fff001feda5 = t871;
    *(uint8_t*)0x7fff001feda4 = t872;
    *(uint8_t*)0x7fff001feda3 = t873;
    *(uint8_t*)0x7fff001feda2 = t874;
    *(uint8_t*)0x7fff001feda1 = t875;
    *(uint64_t*)0x7fff001feda0 = v9173;

    // 0x141a8f7b1: mov qword ptr [r12 + 0x160], rdx
    *(uint64_t*)0x7fff001fedb0 = v9192;

    // 0x141a8f7b9: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001feda8 = v9177;

    // 0x141b7a940: push rbp
    *(uint8_t*)0x7fff001fec47 = t876;
    *(uint8_t*)0x7fff001fec46 = t877;
    *(uint8_t*)0x7fff001fec45 = t878;
    *(uint8_t*)0x7fff001fec44 = t879;
    *(uint8_t*)0x7fff001fec43 = t880;
    *(uint8_t*)0x7fff001fec42 = t881;
    *(uint8_t*)0x7fff001fec41 = t882;
    *(uint64_t*)0x7fff001fec40 = v9226;

    // 0x141b7a944: push rax
    *(uint64_t*)0x7fff001fec38 = v9216;

    // 0x141b7a967: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x141b7a975: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x141b7a9d3: mov dword ptr [rdi + rdx*4], r14d
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x6e;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint32_t*)0x7fff001fee90 = 0x6e0049;

    // 0x141b7a9de: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fec38 = v9343;

    // 0x141b7a9e1: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fec50 = v9309;

    // 0x141b7a9e5: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fec7f = t883;
    *(uint8_t*)0x7fff001fec7e = t884;
    *(uint8_t*)0x7fff001fec7d = t885;
    *(uint8_t*)0x7fff001fec7c = t886;
    *(uint8_t*)0x7fff001fec7b = t887;
    *(uint8_t*)0x7fff001fec7a = t888;
    *(uint8_t*)0x7fff001fec79 = t889;
    *(uint64_t*)0x7fff001fec78 = v9300;

    // 0x141b7a9ea: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fec9f = t890;
    *(uint8_t*)0x7fff001fec9e = t891;
    *(uint8_t*)0x7fff001fec9d = t892;
    *(uint8_t*)0x7fff001fec9c = t893;
    *(uint8_t*)0x7fff001fec9b = t894;
    *(uint8_t*)0x7fff001fec9a = t895;
    *(uint8_t*)0x7fff001fec99 = t896;
    *(uint64_t*)0x7fff001fec98 = v9304;

    // 0x141b7a9ef: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fed38 = v9317;

    // 0x141b7a9f7: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fedbf = t897;
    *(uint8_t*)0x7fff001fedbe = t898;
    *(uint8_t*)0x7fff001fedbd = t899;
    *(uint8_t*)0x7fff001fedbc = t900;
    *(uint8_t*)0x7fff001fedbb = t901;
    *(uint8_t*)0x7fff001fedba = t902;
    *(uint8_t*)0x7fff001fedb9 = t903;
    *(uint64_t*)0x7fff001fedb8 = v9306;

    // 0x141b7a940: push rbp
    *(uint8_t*)0x7fff001fec47 = t904;
    *(uint8_t*)0x7fff001fec46 = t905;
    *(uint8_t*)0x7fff001fec45 = t906;
    *(uint8_t*)0x7fff001fec44 = t907;
    *(uint8_t*)0x7fff001fec43 = t908;
    *(uint8_t*)0x7fff001fec42 = t909;
    *(uint8_t*)0x7fff001fec41 = t910;
    *(uint64_t*)0x7fff001fec40 = v9425;

    // 0x141b7a944: push rax
    *(uint64_t*)0x7fff001fec38 = v9275;

    // 0x141b7a967: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x141b7a975: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x141b7a9d3: mov dword ptr [rdi + rdx*4], r14d
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x74;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x73;
    *(uint32_t*)0x7fff001fee94 = 0x740073;

    // 0x141b7a9de: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fec38 = v9542;

    // 0x141b7a9e1: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fec50 = v9508;

    // 0x141b7a9e5: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fec7f = t911;
    *(uint8_t*)0x7fff001fec7e = t912;
    *(uint8_t*)0x7fff001fec7d = t913;
    *(uint8_t*)0x7fff001fec7c = t914;
    *(uint8_t*)0x7fff001fec7b = t915;
    *(uint8_t*)0x7fff001fec7a = t916;
    *(uint8_t*)0x7fff001fec79 = t917;
    *(uint64_t*)0x7fff001fec78 = v9499;

    // 0x141b7a9ea: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fec9f = t918;
    *(uint8_t*)0x7fff001fec9e = t919;
    *(uint8_t*)0x7fff001fec9d = t920;
    *(uint8_t*)0x7fff001fec9c = t921;
    *(uint8_t*)0x7fff001fec9b = t922;
    *(uint8_t*)0x7fff001fec9a = t923;
    *(uint8_t*)0x7fff001fec99 = t924;
    *(uint64_t*)0x7fff001fec98 = v9503;

    // 0x141b7a9ef: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fed38 = v9516;

    // 0x141b7a9f7: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fedbf = t925;
    *(uint8_t*)0x7fff001fedbe = t926;
    *(uint8_t*)0x7fff001fedbd = t927;
    *(uint8_t*)0x7fff001fedbc = t928;
    *(uint8_t*)0x7fff001fedbb = t929;
    *(uint8_t*)0x7fff001fedba = t930;
    *(uint8_t*)0x7fff001fedb9 = t931;
    *(uint64_t*)0x7fff001fedb8 = v9505;

    // 0x141b7a940: push rbp
    *(uint8_t*)0x7fff001fec47 = t932;
    *(uint8_t*)0x7fff001fec46 = t933;
    *(uint8_t*)0x7fff001fec45 = t934;
    *(uint8_t*)0x7fff001fec44 = t935;
    *(uint8_t*)0x7fff001fec43 = t936;
    *(uint8_t*)0x7fff001fec42 = t937;
    *(uint8_t*)0x7fff001fec41 = t938;
    *(uint64_t*)0x7fff001fec40 = v9624;

    // 0x141b7a944: push rax
    *(uint64_t*)0x7fff001fec38 = v9474;

    // 0x141b7a967: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x141b7a975: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x141b7a9d3: mov dword ptr [rdi + rdx*4], r14d
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x6e;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint32_t*)0x7fff001fee98 = 0x6e0061;

    // 0x141b7a9de: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fec38 = v9741;

    // 0x141b7a9e1: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fec50 = v9707;

    // 0x141b7a9e5: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fec7f = t939;
    *(uint8_t*)0x7fff001fec7e = t940;
    *(uint8_t*)0x7fff001fec7d = t941;
    *(uint8_t*)0x7fff001fec7c = t942;
    *(uint8_t*)0x7fff001fec7b = t943;
    *(uint8_t*)0x7fff001fec7a = t944;
    *(uint8_t*)0x7fff001fec79 = t945;
    *(uint64_t*)0x7fff001fec78 = v9698;

    // 0x141b7a9ea: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fec9f = t946;
    *(uint8_t*)0x7fff001fec9e = t947;
    *(uint8_t*)0x7fff001fec9d = t948;
    *(uint8_t*)0x7fff001fec9c = t949;
    *(uint8_t*)0x7fff001fec9b = t950;
    *(uint8_t*)0x7fff001fec9a = t951;
    *(uint8_t*)0x7fff001fec99 = t952;
    *(uint64_t*)0x7fff001fec98 = v9702;

    // 0x141b7a9ef: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fed38 = v9715;

    // 0x141b7a9f7: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fedbf = t953;
    *(uint8_t*)0x7fff001fedbe = t954;
    *(uint8_t*)0x7fff001fedbd = t955;
    *(uint8_t*)0x7fff001fedbc = t956;
    *(uint8_t*)0x7fff001fedbb = t957;
    *(uint8_t*)0x7fff001fedba = t958;
    *(uint8_t*)0x7fff001fedb9 = t959;
    *(uint64_t*)0x7fff001fedb8 = v9704;

    // 0x141b7a940: push rbp
    *(uint8_t*)0x7fff001fec47 = t960;
    *(uint8_t*)0x7fff001fec46 = t961;
    *(uint8_t*)0x7fff001fec45 = t962;
    *(uint8_t*)0x7fff001fec44 = t963;
    *(uint8_t*)0x7fff001fec43 = t964;
    *(uint8_t*)0x7fff001fec42 = t965;
    *(uint8_t*)0x7fff001fec41 = t966;
    *(uint64_t*)0x7fff001fec40 = v9823;

    // 0x141b7a944: push rax
    *(uint64_t*)0x7fff001fec38 = v9673;

    // 0x141b7a967: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141b7a975: cmp rdx, 4
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141b7a9d3: mov dword ptr [rdi + rdx*4], r14d
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x65;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x63;
    *(uint32_t*)0x7fff001fee9c = 0x650063;

    // 0x141b7a9de: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fec38 = v9940;

    // 0x141b7a9e1: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fec50 = v9906;

    // 0x141b7a9e5: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fec7f = t967;
    *(uint8_t*)0x7fff001fec7e = t968;
    *(uint8_t*)0x7fff001fec7d = t969;
    *(uint8_t*)0x7fff001fec7c = t970;
    *(uint8_t*)0x7fff001fec7b = t971;
    *(uint8_t*)0x7fff001fec7a = t972;
    *(uint8_t*)0x7fff001fec79 = t973;
    *(uint64_t*)0x7fff001fec78 = v9897;

    // 0x141b7a9ea: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fec9f = t974;
    *(uint8_t*)0x7fff001fec9e = t975;
    *(uint8_t*)0x7fff001fec9d = t976;
    *(uint8_t*)0x7fff001fec9c = t977;
    *(uint8_t*)0x7fff001fec9b = t978;
    *(uint8_t*)0x7fff001fec9a = t979;
    *(uint8_t*)0x7fff001fec99 = t980;
    *(uint64_t*)0x7fff001fec98 = v9901;

    // 0x141b7a9ef: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fed38 = v9914;

    // 0x141b7a9f7: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fedbf = t981;
    *(uint8_t*)0x7fff001fedbe = t982;
    *(uint8_t*)0x7fff001fedbd = t983;
    *(uint8_t*)0x7fff001fedbc = t984;
    *(uint8_t*)0x7fff001fedbb = t985;
    *(uint8_t*)0x7fff001fedba = t986;
    *(uint8_t*)0x7fff001fedb9 = t987;
    *(uint64_t*)0x7fff001fedb8 = v9903;

    // 0x141b7a940: push rbp
    *(uint8_t*)0x7fff001fec47 = t988;
    *(uint8_t*)0x7fff001fec46 = t989;
    *(uint8_t*)0x7fff001fec45 = t990;
    *(uint8_t*)0x7fff001fec44 = t991;
    *(uint8_t*)0x7fff001fec43 = t992;
    *(uint8_t*)0x7fff001fec42 = t993;
    *(uint8_t*)0x7fff001fec41 = t994;
    *(uint64_t*)0x7fff001fec40 = v10022;

    // 0x141b7a944: push rax
    *(uint64_t*)0x7fff001fec38 = v9872;

    // 0x141b7a967: cmp rdx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b7a975: cmp rdx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b7a9d3: mov dword ptr [rdi + rdx*4], r14d
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x73;
    *(uint32_t*)0x7fff001feea0 = 0x73;

    // 0x141b7a9de: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fee18 = v10140;

    // 0x141b7a9e1: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fec50 = v10105;

    // 0x141b7a9e5: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fec78 = v10096;

    // 0x141b7a9ea: mov qword ptr [r12 + 0x48], r10
    *(uint64_t*)0x7fff001fec98 = v10100;

    // 0x141b7a9ef: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fed38 = v10114;

    // 0x141b7a9f7: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fedb8 = v10102;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x52;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd72;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x42;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint128_t*)0x7fff001fef42 = 0x0;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fec50 = v10565;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fec78 = v10573;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fec90 = v10250;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fec98 = v10252;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fecd7 = t995;
    *(uint8_t*)0x7fff001fecd6 = t996;
    *(uint8_t*)0x7fff001fecd5 = t997;
    *(uint8_t*)0x7fff001fecd4 = t998;
    *(uint8_t*)0x7fff001fecd3 = t999;
    *(uint8_t*)0x7fff001fecd2 = t1000;
    *(uint8_t*)0x7fff001fecd1 = t1001;
    *(uint64_t*)0x7fff001fecd0 = v10260;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fec40 = v10318;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fecd8 = v10904;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fec40 = v10918;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fecf0 = v10952;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fec38 = v10965;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fec30 = v10290;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fed08 = v11027;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fed30 = v10421;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fed38 = v11043;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fed47 = t1002;
    *(uint8_t*)0x7fff001fed46 = t1003;
    *(uint8_t*)0x7fff001fed45 = t1004;
    *(uint8_t*)0x7fff001fed44 = t1005;
    *(uint8_t*)0x7fff001fed43 = t1006;
    *(uint8_t*)0x7fff001fed42 = t1007;
    *(uint8_t*)0x7fff001fed41 = t1008;
    *(uint64_t*)0x7fff001fed40 = v10274;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fed4f = t1009;
    *(uint8_t*)0x7fff001fed4e = t1010;
    *(uint8_t*)0x7fff001fed4d = t1011;
    *(uint8_t*)0x7fff001fed4c = t1012;
    *(uint8_t*)0x7fff001fed4b = t1013;
    *(uint8_t*)0x7fff001fed4a = t1014;
    *(uint8_t*)0x7fff001fed49 = t1015;
    *(uint64_t*)0x7fff001fed48 = v10276;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fed50 = v10278;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint64_t*)0x7fff001fed68 = v10282;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fed70 = v10284;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint64_t*)0x7fff001fed98 = v11040;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feda7 = t1016;
    *(uint8_t*)0x7fff001feda6 = t1017;
    *(uint8_t*)0x7fff001feda5 = t1018;
    *(uint8_t*)0x7fff001feda4 = t1019;
    *(uint8_t*)0x7fff001feda3 = t1020;
    *(uint8_t*)0x7fff001feda2 = t1021;
    *(uint8_t*)0x7fff001feda1 = t1022;
    *(uint64_t*)0x7fff001feda0 = v10292;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fedb8 = v10417;

    // 0x141e4b13d: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x1;
    *(uint8_t*)0x7fff001fee63 = 0x40;
    *(uint8_t*)0x7fff001fee62 = 0x31;
    *(uint8_t*)0x7fff001fee61 = 0x1e;
    *(uint64_t*)0x7fff001fee60 = v11336;

    // 0x141e4b141: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v11334;

    // 0x141e4b14d: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fed38 = v11336;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v10282;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v11330;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x52;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint32_t*)0x7fff001feec0 = 0x52005c;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v11420;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v11559;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v11521;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v11450;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v11432;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v11642;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v11432;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x67;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x65;
    *(uint32_t*)0x7fff001feec4 = 0x670065;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v11675;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v11814;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v11776;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v11705;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v11687;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v11897;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v11687;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x73;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint32_t*)0x7fff001feec8 = 0x730069;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v11930;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v12069;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v12031;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v11960;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v11942;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v12152;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v11942;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x72;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x74;
    *(uint32_t*)0x7fff001feecc = 0x720074;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v12185;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v12324;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v12286;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v12215;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v12197;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v12407;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v12197;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x5c;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint32_t*)0x7fff001feed0 = 0x5c0079;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v12440;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v12579;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v12541;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v12470;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v12452;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v12662;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v12452;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x61;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x4d;
    *(uint32_t*)0x7fff001feed4 = 0x61004d;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v12695;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v12834;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v12796;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v12725;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v12707;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v12917;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v12707;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x68;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint32_t*)0x7fff001feed8 = 0x680063;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v12950;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v13089;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v13051;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v12980;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v12962;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v13172;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v12962;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x6e;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x69;
    *(uint32_t*)0x7fff001feedc = 0x6e0069;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v13205;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v13344;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v13306;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v13235;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v13217;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v13427;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v13217;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x5c;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint32_t*)0x7fff001feee0 = 0x5c0065;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v13460;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v13599;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v13561;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v13490;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v13472;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v13682;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v13472;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x59;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x53;
    *(uint32_t*)0x7fff001feee4 = 0x590053;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v13715;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v13854;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v13816;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v13745;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v13727;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v13937;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v13727;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x54;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint32_t*)0x7fff001feee8 = 0x540053;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v13970;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v14109;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v14071;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v14000;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v13982;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v14192;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v13982;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x4d;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x45;
    *(uint32_t*)0x7fff001feeec = 0x4d0045;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v14225;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v14364;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v14326;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v14255;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v14237;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v14447;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v14237;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x43;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint32_t*)0x7fff001feef0 = 0x43005c;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v14480;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v14619;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v14581;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v14510;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v14492;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v14702;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v14492;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x72;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x75;
    *(uint32_t*)0x7fff001feef4 = 0x720075;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v14735;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v14874;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v14836;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v14765;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v14747;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v14957;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v14747;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x65;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint32_t*)0x7fff001feef8 = 0x650072;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v14990;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v15129;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v15091;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v15020;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v15002;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v15212;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v15002;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x74;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x6e;
    *(uint32_t*)0x7fff001feefc = 0x74006e;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v15245;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v15384;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v15346;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v15275;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v15257;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v15467;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v15257;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x6f;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint32_t*)0x7fff001fef00 = 0x6f0043;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v15500;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v15639;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v15601;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v15530;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v15512;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v15722;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v15512;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x74;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x6e;
    *(uint32_t*)0x7fff001fef04 = 0x74006e;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v15755;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v15894;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v15856;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v15785;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v15767;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v15977;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v15767;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x6f;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint32_t*)0x7fff001fef08 = 0x6f0072;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v16010;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v16149;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v16111;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v16040;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v16022;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v16232;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v16022;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x53;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x6c;
    *(uint32_t*)0x7fff001fef0c = 0x53006c;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v16265;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v16404;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v16366;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v16295;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v16277;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v16487;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v16277;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x74;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint32_t*)0x7fff001fef10 = 0x740065;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v16520;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v16659;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v16621;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v16550;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v16532;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v16742;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v16532;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x53;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x5c;
    *(uint32_t*)0x7fff001fef14 = 0x53005c;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v16775;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v16914;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v16876;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v16805;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v16787;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v16997;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v16787;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x72;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint32_t*)0x7fff001fef18 = 0x720065;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v17030;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v17169;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v17131;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v17060;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v17042;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v17252;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v17042;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x69;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x76;
    *(uint32_t*)0x7fff001fef1c = 0x690076;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v17285;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v17424;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v17386;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v17315;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v17297;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v17507;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v17297;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x65;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint32_t*)0x7fff001fef20 = 0x650063;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v17540;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v17679;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v17641;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v17570;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v17552;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v17762;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v17552;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x5c;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x73;
    *(uint32_t*)0x7fff001fef24 = 0x5c0073;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v17795;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v17934;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v17896;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v17825;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v17807;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v18017;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v17807;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x61;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint32_t*)0x7fff001fef28 = 0x610045;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v18050;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v18189;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v18151;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v18080;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v18062;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v18272;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v18062;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x79;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x73;
    *(uint32_t*)0x7fff001fef2c = 0x790073;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v18305;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v18444;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v18406;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v18335;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v18317;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v18527;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v18317;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint32_t*)0x7fff001fef30 = 0x6e0041;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v18560;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v18699;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v18661;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v18590;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v18572;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v18782;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v18572;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x69;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x74;
    *(uint32_t*)0x7fff001fef34 = 0x690074;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v18815;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v18954;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v18916;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v18845;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v18827;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v19037;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v18827;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x68;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint32_t*)0x7fff001fef38 = 0x680043;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v19070;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v19209;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v19171;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v19100;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v19082;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v19292;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v19082;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x61;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x65;
    *(uint32_t*)0x7fff001fef3c = 0x610065;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v19325;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v19464;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v19426;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v19355;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v19337;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v19547;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v19337;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint32_t*)0x7fff001fef40 = 0x5f0074;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v19580;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v19719;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v19681;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v19610;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v19592;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v19802;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v19592;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x4f;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x45;
    *(uint32_t*)0x7fff001fef44 = 0x4f0045;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v19835;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v19974;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v19936;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v19865;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v19847;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v20057;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v19847;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x53;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint32_t*)0x7fff001fef48 = 0x530053;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fec38 = v20090;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fec38 = v20229;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v20191;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v20120;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v20102;

    // 0x1401574ad: push rbp
    *(uint64_t*)0x7fff001fec40 = v20312;

    // 0x1401574b1: push rax
    *(uint64_t*)0x7fff001fec38 = v20102;

    // 0x1401574bf: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401574de: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015750f: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0x0;

    // 0x140157523: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0x0;

    // 0x140157533: cmp rcx, 0x23
    *(bytes<0>*)<sym> = 0x0;

    // 0x140157557: mov dword ptr [r8 + rcx*4], ebx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x73;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x79;
    *(uint32_t*)0x7fff001fef4c = 0x730079;

    // 0x14015755b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x31;
    *(uint8_t*)0x7fff001fee51 = 0x1e;
    *(uint64_t*)0x7fff001fee50 = v20345;

    // 0x14015755e: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v20484;

    // 0x140157561: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec50 = v20446;

    // 0x140157565: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fec98 = v20375;

    // 0x14015756a: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v20357;

    // 0x14125c5c4: push rbp
    *(uint64_t*)0x7fff001fec40 = v20567;

    // 0x14125c600: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14125c649: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fec38 = v20641;

    // 0x14125c675: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14125c687: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14125c697: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14125c6aa: mov qword ptr [rdi], rdx
    *(uint64_t*)0x7fff001fec30 = v20731;

    // 0x14125c6ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fec50 = v20709;

    // 0x14125c6b1: mov qword ptr [r12 + 0x28], r13
    *(uint64_t*)0x7fff001fec78 = v20693;

    // 0x14125c6b6: mov qword ptr [r12 + 0x48], rbx
    *(uint64_t*)0x7fff001fec98 = v20639;

    // 0x14125c6bb: mov qword ptr [r12 + 0xe0], r9
    *(uint64_t*)0x7fff001fed30 = v20623;

    // 0x14125c6c7: mov qword ptr [r12 + 0xe8], r14
    *(uint64_t*)0x7fff001fed38 = v20794;

    // 0x14125c6cf: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fed4f = t1023;
    *(uint8_t*)0x7fff001fed4e = t1024;
    *(uint8_t*)0x7fff001fed4d = t1025;
    *(uint8_t*)0x7fff001fed4c = t1026;
    *(uint8_t*)0x7fff001fed4b = t1027;
    *(uint8_t*)0x7fff001fed4a = t1028;
    *(uint8_t*)0x7fff001fed49 = t1029;
    *(uint64_t*)0x7fff001fed48 = v20627;

    // 0x14125c6d7: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001fed98 = v20633;

    // 0x14125c6df: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fedb8 = v20637;

    // 0x14125c5c4: push rbp
    *(uint64_t*)0x7fff001fec40 = v20855;

    // 0x14125c600: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125c649: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fec38 = v20929;

    // 0x14125c675: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125c67f: mov byte ptr [rdi + rax + 0x90], r15b
    *(uint8_t*)0x7fff001fef51 = 0x0;

    // 0x14125c687: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125c697: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125c6aa: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x1d;
    *(uint8_t*)0x7fff001fee19 = 0xcd;
    *(uint64_t*)0x7fff001fee18 = v21019;

    // 0x14125c6ad: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fec57 = t1030;
    *(uint8_t*)0x7fff001fec56 = t1031;
    *(uint8_t*)0x7fff001fec55 = t1032;
    *(uint8_t*)0x7fff001fec54 = t1033;
    *(uint8_t*)0x7fff001fec53 = t1034;
    *(uint8_t*)0x7fff001fec52 = t1035;
    *(uint8_t*)0x7fff001fec51 = t1036;
    *(uint64_t*)0x7fff001fec50 = v20997;

    // 0x14125c6b1: mov qword ptr [r12 + 0x28], r13
    *(uint64_t*)0x7fff001fec78 = v20981;

    // 0x14125c6b6: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fec9f = t1037;
    *(uint8_t*)0x7fff001fec9e = t1038;
    *(uint8_t*)0x7fff001fec9d = t1039;
    *(uint8_t*)0x7fff001fec9c = t1040;
    *(uint8_t*)0x7fff001fec9b = t1041;
    *(uint8_t*)0x7fff001fec9a = t1042;
    *(uint8_t*)0x7fff001fec99 = t1043;
    *(uint64_t*)0x7fff001fec98 = v20927;

    // 0x14125c6bb: mov qword ptr [r12 + 0xe0], r9
    *(uint64_t*)0x7fff001fed30 = v20911;

    // 0x14125c6c7: mov qword ptr [r12 + 0xe8], r14
    *(uint64_t*)0x7fff001fed38 = v21082;

    // 0x14125c6cf: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fed48 = v20915;

    // 0x14125c6d7: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001fed98 = v20921;

    // 0x14125c6df: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fedb8 = v20925;

    // 0x1403e2467: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x3e;
    *(uint8_t*)0x7fff001fee09 = 0x24;
    *(uint64_t*)0x7fff001fee08 = 0x1403e246b;

    // 0x140496745: call 0x14038d063
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x49;
    *(uint8_t*)0x7fff001fec41 = 0x67;
    *(uint64_t*)0x7fff001fec40 = 0x14049674a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fec57 = t1044;
    *(uint8_t*)0x7fff001fec56 = t1045;
    *(uint8_t*)0x7fff001fec55 = t1046;
    *(uint8_t*)0x7fff001fec54 = t1047;
    *(uint8_t*)0x7fff001fec53 = t1048;
    *(uint8_t*)0x7fff001fec52 = t1049;
    *(uint8_t*)0x7fff001fec51 = t1050;
    *(uint64_t*)0x7fff001fec50 = v21161;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint128_t*)0x7fff001fec58 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint128_t*)0x7fff001fec68 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v21167;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v21171;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fec9f = t1051;
    *(uint8_t*)0x7fff001fec9e = t1052;
    *(uint8_t*)0x7fff001fec9d = t1053;
    *(uint8_t*)0x7fff001fec9c = t1054;
    *(uint8_t*)0x7fff001fec9b = t1055;
    *(uint8_t*)0x7fff001fec9a = t1056;
    *(uint8_t*)0x7fff001fec99 = t1057;
    *(uint64_t*)0x7fff001fec98 = v21173;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fecd7 = t1058;
    *(uint8_t*)0x7fff001fecd6 = t1059;
    *(uint8_t*)0x7fff001fecd5 = t1060;
    *(uint8_t*)0x7fff001fecd4 = t1061;
    *(uint8_t*)0x7fff001fecd3 = t1062;
    *(uint8_t*)0x7fff001fecd2 = t1063;
    *(uint8_t*)0x7fff001fecd1 = t1064;
    *(uint64_t*)0x7fff001fecd0 = v21181;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fec38 = v21193;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21447;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fec38 = v21461;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v21495;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint128_t*)0x7fff001fecf8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x38;
    *(uint8_t*)0x7fff001fec39 = 0xd0;
    *(uint64_t*)0x7fff001fec38 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fec30 = v21508;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v21211;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v21570;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v21191;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0xac;
    *(uint64_t*)0x7fff001fed38 = v21586;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fed47 = t1065;
    *(uint8_t*)0x7fff001fed46 = t1066;
    *(uint8_t*)0x7fff001fed45 = t1067;
    *(uint8_t*)0x7fff001fed44 = t1068;
    *(uint8_t*)0x7fff001fed43 = t1069;
    *(uint8_t*)0x7fff001fed42 = t1070;
    *(uint8_t*)0x7fff001fed41 = t1071;
    *(uint64_t*)0x7fff001fed40 = v21195;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v21197;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v21199;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint128_t*)0x7fff001fed58 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xc0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v21203;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21205;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v21583;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001feda7 = t1072;
    *(uint8_t*)0x7fff001feda6 = t1073;
    *(uint8_t*)0x7fff001feda5 = t1074;
    *(uint8_t*)0x7fff001feda4 = t1075;
    *(uint8_t*)0x7fff001feda3 = t1076;
    *(uint8_t*)0x7fff001feda2 = t1077;
    *(uint8_t*)0x7fff001feda1 = t1078;
    *(uint64_t*)0x7fff001feda0 = v21213;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v21217;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x140496754: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fec48 = v21857;

    // 0x142aa24bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fec4f = 0xe7;
    *(uint8_t*)0x7fff001fec4e = 0x47;
    *(uint8_t*)0x7fff001fec4d = 0xf3;
    *(uint8_t*)0x7fff001fec4c = 0x3b;
    *(uint8_t*)0x7fff001fec4b = 0x65;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0x7e;
    *(uint64_t*)0x7fff001fec48 = v21890;

    // 0x142aa24cc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe6;
    *(uint8_t*)0x7fff001fede6 = 0x2f;
    *(uint8_t*)0x7fff001fede5 = 0xa0;
    *(uint8_t*)0x7fff001fede4 = 0x49;
    *(uint8_t*)0x7fff001fede3 = 0x98;
    *(uint8_t*)0x7fff001fede2 = 0xb3;
    *(uint8_t*)0x7fff001fede1 = 0xd1;
    *(uint64_t*)0x7fff001fede0 = v21911;

    // 0x141cccbdd: push rbp
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xc0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x7;
    *(uint64_t*)0x7fff001fec30 = v21203;

    // 0x141cccc09: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8859bc71df0eb8dd;

    // 0x141cccc0f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v21995;

    // 0x141cccc23: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8859bc71df0eb8de;

    // 0x141cccc37: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x60;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x4;
    *(uint64_t*)0x7fff001feb80 = v21972;

    // 0x141cccc52: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xee;
    *(uint64_t*)0x7fff001feb78 = v21974;

    // 0x141cccc7a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x800917baea31d0c1;

    // 0x141cccc7d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fec2e = 0x0;

    // 0x141cccc8d: cmp r14, r9
    *(bytes<0>*)<sym> = 0x800917baea31d0c2;

    // 0x141ccccc5: cmp r14, r9
    *(bytes<0>*)<sym> = 0x2a6e8b8792bfaaa2;

    // 0x141cccccc: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22195;

    // 0x141cccce3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001febe7 = 0xe7;
    *(uint8_t*)0x7fff001febe6 = 0x47;
    *(uint8_t*)0x7fff001febe5 = 0xf3;
    *(uint8_t*)0x7fff001febe4 = 0x3b;
    *(uint8_t*)0x7fff001febe3 = 0x65;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0x7e;
    *(uint64_t*)0x7fff001febe0 = v22248;

    // 0x141ccccf3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fec27 = t1079;
    *(uint8_t*)0x7fff001fec26 = t1080;
    *(uint8_t*)0x7fff001fec25 = t1081;
    *(uint8_t*)0x7fff001fec24 = t1082;
    *(uint8_t*)0x7fff001fec23 = t1083;
    *(uint8_t*)0x7fff001fec22 = t1084;
    *(uint8_t*)0x7fff001fec21 = t1085;
    *(uint64_t*)0x7fff001fec20 = v22273;

    // 0x141ccccfc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x7f;
    *(uint8_t*)0x7fff001feb8c = 0xff;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x1f;
    *(uint8_t*)0x7fff001feb89 = 0xee;
    *(uint64_t*)0x7fff001feb88 = v22286;

    // 0x141cccd08: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fec17 = t1086;
    *(uint8_t*)0x7fff001fec16 = t1087;
    *(uint8_t*)0x7fff001fec15 = t1088;
    *(uint8_t*)0x7fff001fec14 = t1089;
    *(uint8_t*)0x7fff001fec13 = t1090;
    *(uint8_t*)0x7fff001fec12 = t1091;
    *(uint8_t*)0x7fff001fec11 = t1092;
    *(uint64_t*)0x7fff001fec10 = v22299;

    // 0x141cccd1c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x1;
    *(uint8_t*)0x7fff001feb73 = 0x40;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x3d;
    *(uint64_t*)0x7fff001feb70 = v22314;

    // 0x141cccd2b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0xac;
    *(uint64_t*)0x7fff001feb98 = v22327;

    // 0x141cccd3a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x7f;
    *(uint8_t*)0x7fff001feba4 = 0xff;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x1f;
    *(uint8_t*)0x7fff001feba1 = 0xee;
    *(uint64_t*)0x7fff001feba0 = v22340;

    // 0x141cccd49: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v22353;

    // 0x141cccd82: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001feb67 = 0x78;
    *(uint8_t*)0x7fff001feb66 = 0x7e;
    *(uint8_t*)0x7fff001feb65 = 0x23;
    *(uint8_t*)0x7fff001feb64 = 0xc7;
    *(uint8_t*)0x7fff001feb63 = 0xb2;
    *(uint8_t*)0x7fff001feb62 = 0xc4;
    *(uint8_t*)0x7fff001feb61 = 0x66;
    *(uint64_t*)0x7fff001feb60 = v22407;

    // 0x141cccda1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x7f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xec;
    *(uint64_t*)0x7fff001feb90 = v21853;

    // 0x141ccce63: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001febaf = t1093;
    *(uint8_t*)0x7fff001febae = t1094;
    *(uint8_t*)0x7fff001febad = t1095;
    *(uint8_t*)0x7fff001febac = t1096;
    *(uint8_t*)0x7fff001febab = t1097;
    *(uint8_t*)0x7fff001febaa = t1098;
    *(uint8_t*)0x7fff001feba9 = t1099;
    *(uint64_t*)0x7fff001feba8 = v22677;

    // 0x141cccebb: cmp rbx, rax
    *(bytes<0>*)<sym> = t1100;

    // 0x141cccec6: and eax, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x141cccecb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001febef = t1102;
    *(uint8_t*)0x7fff001febee = t1103;
    *(uint8_t*)0x7fff001febed = t1104;
    *(uint8_t*)0x7fff001febec = t1105;
    *(uint8_t*)0x7fff001febeb = t1106;
    *(uint8_t*)0x7fff001febea = t1107;
    *(uint8_t*)0x7fff001febe9 = t1108;
    *(uint64_t*)0x7fff001febe8 = v22796;

    // 0x141cccf7d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v23007;

    // 0x141cccfa5: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001febcf = t1109;
    *(uint8_t*)0x7fff001febce = t1110;
    *(uint8_t*)0x7fff001febcd = t1111;
    *(uint8_t*)0x7fff001febcc = t1112;
    *(uint8_t*)0x7fff001febcb = t1113;
    *(uint8_t*)0x7fff001febca = t1114;
    *(uint8_t*)0x7fff001febc9 = t1115;
    *(uint64_t*)0x7fff001febc8 = v22725;

    // 0x141cccfda: cmp r13, rcx
    *(bytes<0>*)<sym> = t1116;

    // 0x141cccfe3: movzx edx, r8b
    *(bytes<0>*)<sym> = t1117;
    *(bytes<0>*)<sym> = t1118;

    // 0x141ccd00c: and edi, edx
    *(bytes<0>*)<sym> = t1119;

    // 0x141ccd00e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fec07 = t1120;
    *(uint8_t*)0x7fff001fec06 = t1121;
    *(uint8_t*)0x7fff001fec05 = t1122;
    *(uint8_t*)0x7fff001fec04 = t1123;
    *(uint8_t*)0x7fff001fec03 = t1124;
    *(uint8_t*)0x7fff001fec02 = t1125;
    *(uint8_t*)0x7fff001fec01 = t1126;
    *(uint64_t*)0x7fff001fec00 = v23190;

    // 0x141ccd0e3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fec2f = 0x5a;

    // 0x141ccd0ec: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001febd7 = 0xe6;
    *(uint8_t*)0x7fff001febd6 = 0x2f;
    *(uint8_t*)0x7fff001febd5 = 0xa0;
    *(uint8_t*)0x7fff001febd4 = 0x49;
    *(uint8_t*)0x7fff001febd3 = 0x98;
    *(uint8_t*)0x7fff001febd2 = 0xb3;
    *(uint8_t*)0x7fff001febd1 = 0xd1;
    *(uint64_t*)0x7fff001febd0 = v21976;

    // 0x141ccd103: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v23496;

    // 0x141ccd10e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001febbf = t1127;
    *(uint8_t*)0x7fff001febbe = t1128;
    *(uint8_t*)0x7fff001febbd = t1129;
    *(uint8_t*)0x7fff001febbc = t1130;
    *(uint8_t*)0x7fff001febbb = t1131;
    *(uint8_t*)0x7fff001febba = t1132;
    *(uint8_t*)0x7fff001febb9 = t1133;
    *(uint64_t*)0x7fff001febb8 = v23513;

    // 0x141ccd159: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001febc7 = t1134;
    *(uint8_t*)0x7fff001febc6 = t1135;
    *(uint8_t*)0x7fff001febc5 = t1136;
    *(uint8_t*)0x7fff001febc4 = t1137;
    *(uint8_t*)0x7fff001febc3 = t1138;
    *(uint8_t*)0x7fff001febc2 = t1139;
    *(uint8_t*)0x7fff001febc1 = t1140;
    *(uint64_t*)0x7fff001febc0 = v23609;

    // 0x141ccd188: movzx eax, al
    *(bytes<0>*)<sym> = t1141;
    *(bytes<0>*)<sym> = t1142;

    // 0x141ccd18b: and r9d, eax
    *(bytes<0>*)<sym> = t1143;

    // 0x141ccd18e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fec1f = t1144;
    *(uint8_t*)0x7fff001fec1e = t1145;
    *(uint8_t*)0x7fff001fec1d = t1146;
    *(uint8_t*)0x7fff001fec1c = t1147;
    *(uint8_t*)0x7fff001fec1b = t1148;
    *(uint8_t*)0x7fff001fec1a = t1149;
    *(uint8_t*)0x7fff001fec19 = t1150;
    *(uint64_t*)0x7fff001fec18 = v23676;

    // 0x141ccd27d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v23960;

    // 0x141ccd2ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe63ff807154fb2f;
```
