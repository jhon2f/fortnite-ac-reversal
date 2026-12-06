# Devirtualized pseudocode — chain bdll_1803f1b7a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1b7a` |
| seed | `0xe15b59e946eb4486` |
| insns_emulated | `4000` |
| expected_insns | `1320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1812d7ce8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2887 |
| raw mem_writes | 11061 |
| stmts after lifting | 13948 |
| constant-only writes before fold | 11800 |
| constant-only writes after fold  | 11800 |
| byte-stores coalesced | 879 |
| stmts killed by DCE | 4956 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.31 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fd6d8
   rcx = 0xd452224ec3589665
   rdx = 0x0
   r12 = 0x3fdc42c8a0e78d0
   r13 = 0x0
   rsp = 0x7fff001fd6d8
   rip = 0x1812d7ced
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3000), 0x1)
    t2 = (v3905 ^ v3901)
    t3 = (v3907 * v3901)
    t4 = (v3918 >> 0x3c)
    t5 = (v3927 >> 0x20)
    t6 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
    t7 = (v3936 ^ v3914)
    t8 = (v3952 ^ v3950)
    t9 = (v3954 * v3950)
   t10 = (v3965 >> 0x3c)
   t11 = (v3974 >> 0x20)
   t12 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t13 = (v3943 * v3901)
   t14 = (v3983 ^ v3961)
   t15 = (v3994 * v3950)
   t16 = (v4001 ^ v3990)
   t17 = (v4014 ^ v4012)
   t18 = (v4016 * v4012)
   t19 = (v4027 >> 0x3c)
   t20 = (v4036 >> 0x20)
   t21 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t22 = (v4052 ^ v4005)
   t23 = (v4045 ^ v4023)
   t24 = (v4061 * v4012)
   t25 = (v4068 ^ v3990)
   t26 = (v4079 ^ v4072)
   t27 = -(v4090)
   t28 = (v4111 - v4088)
   t29 = (v4081 | v4054)
   t30 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
   t31 = (v3903 ^ v4155)
   t32 = (v4157 * v4155)
   t33 = (v4168 >> 0x3c)
   t34 = (v4177 >> 0x20)
   t35 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t36 = (v4186 ^ v4164)
   t37 = (v4208 * v4155)
   t38 = (v4215 ^ v3990)
   t39 = (v4226 ^ v4219)
   t40 = concat(0x0, ((v4240 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4255)
   t42 = (v4269 ^ v4265)
   t43 = (v4271 * v4265)
   t44 = (v4282 >> 0x3c)
   t45 = (v4291 >> 0x20)
   t46 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t47 = (v4300 ^ v4278)
   t48 = (v4322 * v4265)
   t49 = (v4335 ^ v4333)
   t50 = (v4337 * v4333)
   t51 = (v4348 >> 0x3c)
   t52 = (v4357 >> 0x20)
   t53 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t54 = (v4366 ^ v4344)
   t55 = (v4373 * v4333)
   t56 = (v4329 ^ v4380)
   t57 = (v4393 ^ v4391)
   t58 = (v4397 * v4391)
   t59 = (v4408 >> 0x3c)
   t60 = (v4417 >> 0x20)
   t61 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t62 = (v4433 ^ v4384)
   t63 = (v4426 ^ v4404)
   t64 = (v4442 * v4391)
   t65 = (v4449 ^ v4380)
   t66 = (v4460 ^ v4453)
   t67 = zext<?>(v4469)
   t68 = zext<?>(v4472)
   t69 = (v4462 | v4435)
   t70 = concat(0x0, ((v4492 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4507)
   t72 = (v4519 ^ v4517)
   t73 = (v4521 * v4517)
   t74 = (v4532 >> 0x3c)
   t75 = (v4541 >> 0x20)
   t76 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t77 = (v4550 ^ v4528)
   t78 = (v4572 * v4517)
   t79 = (v4579 ^ v4380)
   t80 = (v4590 ^ v4583)
   t81 = concat(0x0, ((v4597 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4623)
   t83 = zext<?>(v4631)
   t84 = (v4113 * v4632)
   t85 = (v4643 - v4639)
   t86 = (v4664 + v4645)
   t87 = (v4645 + v4680)
   t88 = (v4672 - v4692)
   t89 = (v4704 + v4696)
   t90 = (v4716 - v4718)
   t91 = (v4720 - v4639)
   t92 = (v4739 - v4692)
   t93 = (v4639 + v4718)
   t94 = (v4755 + v4692)
   t95 = (v4803 >> 0x22)
   t96 = (0x8 + v4763)
   t97 = (v4812 & v4814)
   t98 = zext<?>(v4831)
   t99 = (v4832 << 0x22)
  t100 = (v4840 | v4816)
  t101 = (v4854 - v4847)
  t102 = (v4875 * v4856)
  t103 = (v4877 + v4847)
  t104 = (v3509 - v4881)
  t105 = (v4898 + v4891)
  t106 = (v4914 - v4881)
  t107 = (v4906 - v4928)
  t108 = (v4942 + v4934)
  t109 = (v4954 + v4932)
  t110 = (v4961 - v4928)
  t111 = (v4989 + v4981)
  t112 = (v4928 + v4881)
  t113 = (v5434 * v4856)
  t114 = (v5445 - v4847)
  t115 = (v5441 + v4847)
  t116 = (v5447 - v5441)
  t117 = (v5542 ^ v5538)
  t118 = (v5544 * v5538)
  t119 = (v5555 >> 0x3c)
  t120 = (v5564 >> 0x20)
  t121 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
  t122 = (v5573 ^ v5551)
  t123 = (v5599 * v5538)
  t124 = (v5612 ^ v5610)
  t125 = (v5614 * v5610)
  t126 = (v5625 >> 0x3c)
  t127 = (v5634 >> 0x20)
  t128 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t129 = (v5643 ^ v5621)
  t130 = (v5650 * v5610)
  t131 = (v5657 ^ v5606)
  t132 = (v5668 ^ v5661)
  t133 = (v5679 ^ v5677)
  t134 = (v5681 * v5677)
  t135 = (v5692 >> 0x3c)
  t136 = (v5701 >> 0x20)
  t137 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t138 = (v5710 ^ v5688)
  t139 = (v5717 * v5677)
  t140 = (v5724 ^ v5606)
  t141 = (v5737 ^ v5735)
  t142 = (v5739 * v5735)
  t143 = (v5750 >> 0x3c)
  t144 = (v5759 >> 0x20)
  t145 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
  t146 = (v5775 ^ v5728)
  t147 = (v5777 | v5670)
  t148 = (v5768 ^ v5746)
  t149 = (v5791 * v5735)
  t150 = (v5798 ^ v5606)
  t151 = (v5809 ^ v5802)
  t152 = (v5857 * v5844)
  t153 = (v5900 * v4632)
  t154 = (v5906 + v5902)
  t155 = (v5811 | v5784)
  t156 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5948)
  t158 = (v5971 ^ v5969)
  t159 = (v5973 * v5969)
  t160 = (v5984 >> 0x3c)
  t161 = (v5993 >> 0x20)
  t162 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t163 = (v6002 ^ v5980)
  t164 = (v6016 * v5969)
  t165 = (v6060 ^ v5606)
  t166 = (v5902 - v5920)
  t167 = (v6235 + v6064)
  t168 = (v6237 + v6227)
  t169 = (v6245 * v5956)
  t170 = (v6227 - v6253)
  t171 = (v6276 + v6268)
  t172 = (v6497 + v6487)
  t173 = (v6521 ^ v6517)
  t174 = (v6523 * v6517)
  t175 = (v6534 >> 0x3c)
  t176 = (v6543 >> 0x20)
  t177 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t178 = (v6552 ^ v6530)
  t179 = (v6577 * v6517)
  t180 = (v6590 ^ v6588)
  t181 = (v6592 * v6588)
  t182 = (v6603 >> 0x3c)
  t183 = (v6612 >> 0x20)
  t184 = (v6614 >> (zext<64>(extract<7:0>(v6605)) & 0x3f))
  t185 = (v6621 ^ v6599)
  t186 = (v6628 * v6588)
  t187 = (v6584 ^ v6635)
  t188 = (v6648 ^ v6646)
  t189 = (v6650 * v6646)
  t190 = (v6661 >> 0x3c)
  t191 = (v6670 >> 0x20)
  t192 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t193 = (v6686 ^ v6639)
  t194 = (v6679 ^ v6657)
  t195 = (v6695 * v6646)
  t196 = (v6702 ^ v6635)
  t197 = (v6713 ^ v6706)
  t198 = (v6715 | v6688)
  t199 = (v6731 ^ v6729)
  t200 = (v6733 * v6729)
  t201 = (v6744 >> 0x3c)
  t202 = (v6753 >> 0x20)
  t203 = (v6755 >> (zext<64>(extract<7:0>(v6746)) & 0x3f))
  t204 = (v6762 ^ v6740)
  t205 = (v6769 * v6729)
  t206 = (v6776 ^ v6635)
  t207 = (v6787 ^ v6780)
  t208 = (v6569 + v6809)
  t209 = (v6789 | v6722)
  t210 = concat(0x0, ((v6841 == 1) ? 0x1 : 0x0))
  t211 = (v6862 + v5859)
  t212 = (v6880 ^ v6878)
  t213 = (v6882 * v6878)
  t214 = (v6893 >> 0x3c)
  t215 = (v6902 >> 0x20)
  t216 = (v6904 >> (zext<64>(extract<7:0>(v6895)) & 0x3f))
  t217 = (v6911 ^ v6889)
  t218 = (v6918 * v6878)
  t219 = (v6925 ^ v6635)
  t220 = (v6268 + v6929)
  t221 = (v6979 + v6971)
  t222 = (v6870 + v5916)
  t223 = (v6989 + v6253)
  t224 = (v6519 - v7065)
  t225 = (v7077 | v7079)
  t226 = (v7081 | v7088)
  t227 = (v7097 * v7067)
  t228 = (v7067 - v7099)
  t229 = (v7099 + v7065)
  t230 = (v7132 - v7111)
  t231 = concat(0x0, ((v5938 == 0) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v5938 == 0) ? 0x1 : 0x0) & 0x9c))
  t233 = zext<?>(v7229)
  t234 = zext<?>(v7239)
  t235 = concat(extract<63:8>(v7240), (((v4240 == 1) ? 0x1 : 0x0) & v4152))
  t236 = zext<?>(v7249)
  t237 = concat(extract<63:8>(v7250), (((v4597 == 1) ? 0x1 : 0x0) & v4514))
  t238 = zext<?>(v7259)
  t239 = concat(extract<63:8>(v7260), ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514)))
  t240 = concat(extract<63:8>(v7250), ((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)))
  t241 = zext<?>(v7277)
  t242 = zext<?>(v7280)
  t243 = concat(extract<63:8>(v7281), (((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514))))
  t244 = (v7291 - v7293)
  t245 = (v7295 * v7305)
  t246 = (v7312 + v7293)
  t247 = concat(extract<63:8>(v7305), (((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v7305), ((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) - zext<?>(v7349)))
  t249 = concat(extract<63:8>(v7305), (((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) - zext<?>(v7349)) << 0x5))
  t250 = concat(extract<63:8>(v7281), ((((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514))) & 0x1f))
  t251 = concat(extract<63:8>(v7281), (((((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514))) & 0x1f) | (((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) - zext<?>(v7349)) << 0x5)))
  t252 = (v7388 & v7384)
  t253 = zext<?>(v7398)
  t254 = (v7399 | v7390)
  t255 = (v7401 * v7408)
  t256 = (v7410 - v7386)
  t257 = (v7414 * v7088)
  t258 = (v7386 + v7422)
  t259 = -(v7426)
  t260 = (v7422 + v7440)
  t261 = -(v7450)
  t262 = (v7460 - v7386)
  t263 = (v7476 * v7386)
  t264 = (v7478 - v7450)
  t265 = (v7490 * v7386)
  t266 = (v7497 - v7450)
  t267 = (v7509 + v7426)
  t268 = (v7468 * v7079)
  t269 = (v7482 - v7521)
  t270 = (v7501 - v7521)
  t271 = (v7511 + v7521)
  t272 = (v7594 - v7596)
  t273 = (v7598 * v7316)
  t274 = (v7606 + v7596)
  t275 = (v7629 - v7592)
  t276 = (v7639 * v7631)
  t277 = (v7592 + v7641)
  t278 = (v7631 - v7641)
  t279 = (v7663 - v7645)
  t280 = (v7747 | v4487)
  t281 = concat(0x0, ((v7754 == 0) ? 0x1 : 0x0))
  t282 = (v7765 | v4128)
  t283 = concat(0x0, ((v7772 == 0) ? 0x1 : 0x0))
  t284 = zext<?>(v7776)
  t285 = zext<?>(v7786)
  t286 = (v7787 * v7732)
  t287 = (v7730 - v7794)
  t288 = (v7794 + v7720)
  t289 = (v7820 * v7519)
  t290 = (v7804 - v7824)
  t291 = (v7812 + v7824)
  t292 = (v7800 + v7828)
  t293 = (v7872 + v7864)
  t294 = (v7905 - v7907)
  t295 = (v7909 * v7316)
  t296 = (v7917 + v7907)
  t297 = (v7907 - v7386)
  t298 = (v7948 * v7940)
  t299 = (v7954 - v7386)
  t300 = (v7950 + v7386)
  t301 = (v7956 - v7950)
  t302 = (v7940 - v7950)
  t303 = (v7090 * v8036)
  t304 = (v8042 - v8038)
  t305 = (v8044 + v4559)
  t306 = (v8060 + v8038)
  t307 = (v8036 - v8038)
  t308 = (v8155 * v4632)
  t309 = (v8163 + v7661)
  t310 = -(v8167)
  t311 = (v8187 + v8167)
  t312 = -(v8191)
  t313 = (v8219 * v7822)
  t314 = (v8191 + v8221)
  t315 = -(v8236)
  t316 = (v8211 - v9014)
  t317 = (v9010 - v8256)
  t318 = (v9085 + v6064)
  t319 = (v9087 * v9095)
  t320 = (v9101 + v9097)
  t321 = -(v9103)
  t322 = (v9115 + v9107)
  t323 = (v9139 - v9131)
  t324 = -(v9131)
  t325 = (v9169 + v9161)
  t326 = (v9199 + v9191)
  t327 = (v9317 * v9325)
  t328 = (v9331 + v9327)
  t329 = (v9327 - v9341)
  t330 = (v9345 + v9353)
  t331 = (v9355 * v9095)
  t332 = (v9345 - v9357)
  t333 = (v9369 + v9361)
  t334 = (v9325 * v9353)
  t335 = (v9387 + v9353)
  t336 = (v9383 + v9272)
  t337 = (v9407 + v9341)
  t338 = (v9415 + v9357)
  t339 = (v9447 + v9439)
  t340 = (v9449 + v8858)
  t341 = zext<?>(v18392)
  t342 = zext<?>(v18410)
  t343 = (v18393 + v18411)
  t344 = zext<?>(v18436)
  t345 = (v18413 + v18437)
  t346 = (v18439 + v18447)
  t347 = (v18449 * 0x1c)
  t348 = zext<?>(v18643)
  t349 = ((v20486 == 1) ? v20475 : v20482)
  t350 = ((v20965 == 1) ? v20954 : v20961)
  t351 = zext<?>(v25322)
  t352 = zext<?>(v27551)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2050)
  t361 = extract<55:48>(v2050)
  t362 = extract<47:40>(v2050)
  t363 = extract<39:32>(v2050)
  t364 = extract<31:24>(v2050)
  t365 = extract<23:16>(v2050)
  t366 = extract<15:8>(v2050)
  t367 = extract<63:56>(v2056)
  t368 = extract<55:48>(v2056)
  t369 = extract<47:40>(v2056)
  t370 = extract<39:32>(v2056)
  t371 = extract<31:24>(v2056)
  t372 = extract<23:16>(v2056)
  t373 = extract<15:8>(v2056)
  t374 = extract<63:56>(v2048)
  t375 = extract<55:48>(v2048)
  t376 = extract<47:40>(v2048)
  t377 = extract<39:32>(v2048)
  t378 = extract<31:24>(v2048)
  t379 = extract<23:16>(v2048)
  t380 = extract<15:8>(v2048)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2055)
  t389 = extract<55:48>(v2055)
  t390 = extract<47:40>(v2055)
  t391 = extract<39:32>(v2055)
  t392 = extract<31:24>(v2055)
  t393 = extract<23:16>(v2055)
  t394 = extract<15:8>(v2055)
  t395 = extract<63:56>(v2054)
  t396 = extract<55:48>(v2054)
  t397 = extract<47:40>(v2054)
  t398 = extract<39:32>(v2054)
  t399 = extract<31:24>(v2054)
  t400 = extract<23:16>(v2054)
  t401 = extract<15:8>(v2054)
  t402 = extract<63:56>(v2051)
  t403 = extract<55:48>(v2051)
  t404 = extract<47:40>(v2051)
  t405 = extract<39:32>(v2051)
  t406 = extract<31:24>(v2051)
  t407 = extract<23:16>(v2051)
  t408 = extract<15:8>(v2051)
  t409 = extract<63:56>(v2247)
  t410 = extract<55:48>(v2247)
  t411 = extract<47:40>(v2247)
  t412 = extract<39:32>(v2247)
  t413 = extract<31:24>(v2247)
  t414 = extract<23:16>(v2247)
  t415 = extract<15:8>(v2247)
  t416 = extract<63:56>(v2058)
  t417 = extract<55:48>(v2058)
  t418 = extract<47:40>(v2058)
  t419 = extract<39:32>(v2058)
  t420 = extract<31:24>(v2058)
  t421 = extract<23:16>(v2058)
  t422 = extract<15:8>(v2058)
  t423 = extract<63:56>(v2053)
  t424 = extract<55:48>(v2053)
  t425 = extract<47:40>(v2053)
  t426 = extract<39:32>(v2053)
  t427 = extract<31:24>(v2053)
  t428 = extract<23:16>(v2053)
  t429 = extract<15:8>(v2053)
  t430 = extract<63:56>(v2057)
  t431 = extract<55:48>(v2057)
  t432 = extract<47:40>(v2057)
  t433 = extract<39:32>(v2057)
  t434 = extract<31:24>(v2057)
  t435 = extract<23:16>(v2057)
  t436 = extract<15:8>(v2057)
  t437 = extract<63:56>(v2805)
  t438 = extract<55:48>(v2805)
  t439 = extract<47:40>(v2805)
  t440 = extract<39:32>(v2805)
  t441 = extract<31:24>(v2805)
  t442 = extract<23:16>(v2805)
  t443 = extract<15:8>(v2805)
  t444 = extract<63:56>(v2818)
  t445 = extract<55:48>(v2818)
  t446 = extract<47:40>(v2818)
  t447 = extract<39:32>(v2818)
  t448 = extract<31:24>(v2818)
  t449 = extract<23:16>(v2818)
  t450 = extract<15:8>(v2818)
  t451 = extract<63:56>(v2961)
  t452 = extract<55:48>(v2961)
  t453 = extract<47:40>(v2961)
  t454 = extract<39:32>(v2961)
  t455 = extract<31:24>(v2961)
  t456 = extract<23:16>(v2961)
  t457 = extract<15:8>(v2961)
  t458 = extract<63:56>(v2974)
  t459 = extract<55:48>(v2974)
  t460 = extract<47:40>(v2974)
  t461 = extract<39:32>(v2974)
  t462 = extract<31:24>(v2974)
  t463 = extract<23:16>(v2974)
  t464 = extract<15:8>(v2974)
  t465 = extract<63:56>(v2987)
  t466 = extract<55:48>(v2987)
  t467 = extract<47:40>(v2987)
  t468 = extract<39:32>(v2987)
  t469 = extract<31:24>(v2987)
  t470 = extract<23:16>(v2987)
  t471 = extract<15:8>(v2987)
  t472 = extract<63:56>(v3000)
  t473 = extract<55:48>(v3000)
  t474 = extract<47:40>(v3000)
  t475 = extract<39:32>(v3000)
  t476 = extract<31:24>(v3000)
  t477 = extract<23:16>(v3000)
  t478 = extract<15:8>(v3000)
  t479 = extract<63:56>(v3013)
  t480 = extract<55:48>(v3013)
  t481 = extract<47:40>(v3013)
  t482 = extract<39:32>(v3013)
  t483 = extract<31:24>(v3013)
  t484 = extract<23:16>(v3013)
  t485 = extract<15:8>(v3013)
  t486 = extract<63:56>(v3026)
  t487 = extract<55:48>(v3026)
  t488 = extract<47:40>(v3026)
  t489 = extract<39:32>(v3026)
  t490 = extract<31:24>(v3026)
  t491 = extract<23:16>(v3026)
  t492 = extract<15:8>(v3026)
  t493 = extract<63:56>(v3039)
  t494 = extract<55:48>(v3039)
  t495 = extract<47:40>(v3039)
  t496 = extract<39:32>(v3039)
  t497 = extract<31:24>(v3039)
  t498 = extract<23:16>(v3039)
  t499 = extract<15:8>(v3039)
  t500 = extract<63:56>(v4092)
  t501 = extract<55:48>(v4092)
  t502 = extract<47:40>(v4092)
  t503 = extract<39:32>(v4092)
  t504 = extract<31:24>(v4092)
  t505 = extract<23:16>(v4092)
  t506 = extract<15:8>(v4092)
  t507 = extract<63:56>(v4128)
  t508 = extract<55:48>(v4128)
  t509 = extract<47:40>(v4128)
  t510 = extract<39:32>(v4128)
  t511 = extract<31:24>(v4128)
  t512 = extract<23:16>(v4128)
  t513 = extract<15:8>(v4128)
  t514 = extract<31:0>(v4146)
  t515 = extract<63:56>(v4235)
  t516 = extract<55:48>(v4235)
  t517 = extract<47:40>(v4235)
  t518 = extract<39:32>(v4235)
  t519 = extract<31:24>(v4235)
  t520 = extract<23:16>(v4235)
  t521 = extract<15:8>(v4235)
  t522 = extract<31:0>(v4253)
  t523 = (v4469 & v4255)
  t524 = extract<63:56>(v4487)
  t525 = extract<55:48>(v4487)
  t526 = extract<47:40>(v4487)
  t527 = extract<39:32>(v4487)
  t528 = extract<31:24>(v4487)
  t529 = extract<23:16>(v4487)
  t530 = extract<15:8>(v4487)
  t531 = extract<31:0>(v4505)
  t532 = ((v4492 == 1) ? 0x1 : 0x0)
  t533 = extract<63:56>(v4592)
  t534 = extract<55:48>(v4592)
  t535 = extract<47:40>(v4592)
  t536 = extract<39:32>(v4592)
  t537 = extract<31:24>(v4592)
  t538 = extract<23:16>(v4592)
  t539 = extract<15:8>(v4592)
  t540 = ((v4597 == 1) ? 0x1 : 0x0)
  t541 = extract<31:0>(v4612)
  t542 = (v4507 & extract<31:0>(v4612))
  t543 = (v4623 | v4472)
  t544 = extract<63:56>(v4720)
  t545 = extract<55:48>(v4720)
  t546 = extract<47:40>(v4720)
  t547 = extract<39:32>(v4720)
  t548 = extract<31:24>(v4720)
  t549 = extract<23:16>(v4720)
  t550 = extract<15:8>(v4720)
  t551 = (v4816 - 0x8)
  t552 = (extract<31:0>(v4805) + zext<?>(v4825))
  t553 = extract<63:56>(v4856)
  t554 = extract<55:48>(v4856)
  t555 = extract<47:40>(v4856)
  t556 = extract<39:32>(v4856)
  t557 = extract<31:24>(v4856)
  t558 = extract<23:16>(v4856)
  t559 = extract<15:8>(v4856)
  t560 = extract<63:56>(v4632)
  t561 = extract<55:48>(v4632)
  t562 = extract<47:40>(v4632)
  t563 = extract<39:32>(v4632)
  t564 = extract<31:24>(v4631)
  t565 = extract<23:16>(v4631)
  t566 = extract<15:8>(v4631)
  t567 = extract<63:56>(v5859)
  t568 = extract<55:48>(v5859)
  t569 = extract<47:40>(v5859)
  t570 = extract<39:32>(v5859)
  t571 = extract<31:24>(v5859)
  t572 = extract<23:16>(v5859)
  t573 = extract<15:8>(v5859)
  t574 = extract<63:56>(v5916)
  t575 = extract<55:48>(v5916)
  t576 = extract<47:40>(v5916)
  t577 = extract<39:32>(v5916)
  t578 = extract<31:24>(v5916)
  t579 = extract<23:16>(v5916)
  t580 = extract<15:8>(v5916)
  t581 = ((v5938 == 0) ? 0x1 : 0x0)
  t582 = (extract<31:0>(v5942) & 0x1)
  t583 = extract<63:56>(v5949)
  t584 = extract<55:48>(v5949)
  t585 = extract<47:40>(v5949)
  t586 = extract<39:32>(v5949)
  t587 = extract<31:24>(v5948)
  t588 = extract<23:16>(v5948)
  t589 = extract<15:8>(v5948)
  t590 = extract<63:56>(v6064)
  t591 = extract<55:48>(v6064)
  t592 = extract<47:40>(v6064)
  t593 = extract<39:32>(v6064)
  t594 = extract<31:24>(v6064)
  t595 = extract<23:16>(v6064)
  t596 = extract<15:8>(v6064)
  t597 = extract<63:56>(v6929)
  t598 = extract<55:48>(v6929)
  t599 = extract<47:40>(v6929)
  t600 = extract<39:32>(v6929)
  t601 = extract<31:24>(v6929)
  t602 = extract<23:16>(v6929)
  t603 = extract<15:8>(v6929)
  t604 = extract<63:56>(v7046)
  t605 = extract<55:48>(v7046)
  t606 = extract<47:40>(v7046)
  t607 = extract<39:32>(v7046)
  t608 = extract<31:24>(v7046)
  t609 = extract<23:16>(v7046)
  t610 = extract<15:8>(v7046)
  t611 = extract<63:56>(v7173)
  t612 = extract<55:48>(v7173)
  t613 = extract<47:40>(v7173)
  t614 = extract<39:32>(v7173)
  t615 = extract<31:24>(v7173)
  t616 = extract<23:16>(v7173)
  t617 = extract<15:8>(v7173)
  t618 = (((v5938 == 0) ? 0x1 : 0x0) & 0x9c)
  t619 = zext<?>(v7228)
  t620 = extract<31:0>(v7242)
  t621 = extract<31:0>(v7269)
  t622 = extract<63:56>(v7318)
  t623 = extract<55:48>(v7318)
  t624 = extract<47:40>(v7318)
  t625 = extract<39:32>(v7318)
  t626 = extract<31:24>(v7318)
  t627 = extract<23:16>(v7318)
  t628 = extract<15:8>(v7318)
  t629 = ((((v4240 == 1) ? 0x1 : 0x0) & v4152) - ((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)))
  t630 = (((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - (((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514))))
  t631 = (((((((v4597 == 1) ? 0x1 : 0x0) & v4514) + (((v4240 == 1) ? 0x1 : 0x0) & v4152)) - ((((v4240 == 1) ? 0x1 : 0x0) & v4152) & (((v4597 == 1) ? 0x1 : 0x0) & v4514))) & 0x1f) | (((((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0) - zext<?>(v7349)) << 0x5))
  t632 = zext<?>(v7397)
  t633 = extract<63:56>(v7573)
  t634 = extract<55:48>(v7573)
  t635 = extract<47:40>(v7573)
  t636 = extract<39:32>(v7573)
  t637 = extract<31:24>(v7573)
  t638 = extract<23:16>(v7573)
  t639 = extract<15:8>(v7573)
  t640 = extract<63:56>(v7610)
  t641 = extract<55:48>(v7610)
  t642 = extract<47:40>(v7610)
  t643 = extract<39:32>(v7610)
  t644 = extract<31:24>(v7610)
  t645 = extract<23:16>(v7610)
  t646 = extract<15:8>(v7610)
  t647 = extract<63:56>(v7697)
  t648 = extract<55:48>(v7697)
  t649 = extract<47:40>(v7697)
  t650 = extract<39:32>(v7697)
  t651 = extract<31:24>(v7697)
  t652 = extract<23:16>(v7697)
  t653 = extract<15:8>(v7697)
  t654 = (extract<31:0>(v7756) & extract<31:0>(v7774))
  t655 = (v7776 | 0x1)
  t656 = extract<63:56>(v7886)
  t657 = extract<55:48>(v7886)
  t658 = extract<47:40>(v7886)
  t659 = extract<39:32>(v7886)
  t660 = extract<31:24>(v7886)
  t661 = extract<23:16>(v7886)
  t662 = extract<15:8>(v7886)
  t663 = extract<63:56>(v7921)
  t664 = extract<55:48>(v7921)
  t665 = extract<47:40>(v7921)
  t666 = extract<39:32>(v7921)
  t667 = extract<31:24>(v7921)
  t668 = extract<23:16>(v7921)
  t669 = extract<15:8>(v7921)
  t670 = extract<63:56>(v8017)
  t671 = extract<55:48>(v8017)
  t672 = extract<47:40>(v8017)
  t673 = extract<39:32>(v8017)
  t674 = extract<31:24>(v8017)
  t675 = extract<23:16>(v8017)
  t676 = extract<15:8>(v8017)
  t677 = extract<63:56>(v8115)
  t678 = extract<55:48>(v8115)
  t679 = extract<47:40>(v8115)
  t680 = extract<39:32>(v8115)
  t681 = extract<31:24>(v8115)
  t682 = extract<23:16>(v8115)
  t683 = extract<15:8>(v8115)
  t684 = extract<63:56>(v8221)
  t685 = extract<55:48>(v8221)
  t686 = extract<47:40>(v8221)
  t687 = extract<39:32>(v8221)
  t688 = extract<31:24>(v8221)
  t689 = extract<23:16>(v8221)
  t690 = extract<15:8>(v8221)
  t691 = extract<63:56>(v8858)
  t692 = extract<55:48>(v8858)
  t693 = extract<47:40>(v8858)
  t694 = extract<39:32>(v8858)
  t695 = extract<31:24>(v8858)
  t696 = extract<23:16>(v8858)
  t697 = extract<15:8>(v8858)
  t698 = extract<63:56>(v8871)
  t699 = extract<55:48>(v8871)
  t700 = extract<47:40>(v8871)
  t701 = extract<39:32>(v8871)
  t702 = extract<31:24>(v8871)
  t703 = extract<23:16>(v8871)
  t704 = extract<15:8>(v8871)
  t705 = extract<63:56>(v8884)
  t706 = extract<55:48>(v8884)
  t707 = extract<47:40>(v8884)
  t708 = extract<39:32>(v8884)
  t709 = extract<31:24>(v8884)
  t710 = extract<23:16>(v8884)
  t711 = extract<15:8>(v8884)
  t712 = extract<63:56>(v8897)
  t713 = extract<55:48>(v8897)
  t714 = extract<47:40>(v8897)
  t715 = extract<39:32>(v8897)
  t716 = extract<31:24>(v8897)
  t717 = extract<23:16>(v8897)
  t718 = extract<15:8>(v8897)
  t719 = extract<63:56>(v8910)
  t720 = extract<55:48>(v8910)
  t721 = extract<47:40>(v8910)
  t722 = extract<39:32>(v8910)
  t723 = extract<31:24>(v8910)
  t724 = extract<23:16>(v8910)
  t725 = extract<15:8>(v8910)
  t726 = extract<63:56>(v8923)
  t727 = extract<55:48>(v8923)
  t728 = extract<47:40>(v8923)
  t729 = extract<39:32>(v8923)
  t730 = extract<31:24>(v8923)
  t731 = extract<23:16>(v8923)
  t732 = extract<15:8>(v8923)
  t733 = extract<63:56>(v8936)
  t734 = extract<55:48>(v8936)
  t735 = extract<47:40>(v8936)
  t736 = extract<39:32>(v8936)
  t737 = extract<31:24>(v8936)
  t738 = extract<23:16>(v8936)
  t739 = extract<15:8>(v8936)
  t740 = extract<63:56>(v8949)
  t741 = extract<55:48>(v8949)
  t742 = extract<47:40>(v8949)
  t743 = extract<39:32>(v8949)
  t744 = extract<31:24>(v8949)
  t745 = extract<23:16>(v8949)
  t746 = extract<15:8>(v8949)
  t747 = extract<63:56>(v8962)
  t748 = extract<55:48>(v8962)
  t749 = extract<47:40>(v8962)
  t750 = extract<39:32>(v8962)
  t751 = extract<31:24>(v8962)
  t752 = extract<23:16>(v8962)
  t753 = extract<15:8>(v8962)
  t754 = extract<63:56>(v8975)
  t755 = extract<55:48>(v8975)
  t756 = extract<47:40>(v8975)
  t757 = extract<39:32>(v8975)
  t758 = extract<31:24>(v8975)
  t759 = extract<23:16>(v8975)
  t760 = extract<15:8>(v8975)
  t761 = extract<63:56>(v9066)
  t762 = extract<55:48>(v9066)
  t763 = extract<47:40>(v9066)
  t764 = extract<39:32>(v9066)
  t765 = extract<31:24>(v9066)
  t766 = extract<23:16>(v9066)
  t767 = extract<15:8>(v9066)
  t768 = extract<63:56>(v9209)
  t769 = extract<55:48>(v9209)
  t770 = extract<47:40>(v9209)
  t771 = extract<39:32>(v9209)
  t772 = extract<31:24>(v9209)
  t773 = extract<23:16>(v9209)
  t774 = extract<15:8>(v9209)
  t775 = extract<63:56>(v9549)
  t776 = extract<55:48>(v9549)
  t777 = extract<47:40>(v9549)
  t778 = extract<39:32>(v9549)
  t779 = extract<31:24>(v9549)
  t780 = extract<23:16>(v9549)
  t781 = extract<15:8>(v9549)
  t782 = extract<63:56>(v9527)
  t783 = extract<55:48>(v9527)
  t784 = extract<47:40>(v9527)
  t785 = extract<39:32>(v9527)
  t786 = extract<31:24>(v9527)
  t787 = extract<23:16>(v9527)
  t788 = extract<15:8>(v9527)
  t789 = extract<63:56>(v9535)
  t790 = extract<55:48>(v9535)
  t791 = extract<47:40>(v9535)
  t792 = extract<39:32>(v9535)
  t793 = extract<31:24>(v9535)
  t794 = extract<23:16>(v9535)
  t795 = extract<15:8>(v9535)
  t796 = extract<63:56>(v9493)
  t797 = extract<55:48>(v9493)
  t798 = extract<47:40>(v9493)
  t799 = extract<39:32>(v9493)
  t800 = extract<31:24>(v9493)
  t801 = extract<23:16>(v9493)
  t802 = extract<15:8>(v9493)
  t803 = extract<63:56>(v9539)
  t804 = extract<55:48>(v9539)
  t805 = extract<47:40>(v9539)
  t806 = extract<39:32>(v9539)
  t807 = extract<31:24>(v9539)
  t808 = extract<23:16>(v9539)
  t809 = extract<15:8>(v9539)
  t810 = extract<63:56>(v9519)
  t811 = extract<55:48>(v9519)
  t812 = extract<47:40>(v9519)
  t813 = extract<39:32>(v9519)
  t814 = extract<31:24>(v9519)
  t815 = extract<23:16>(v9519)
  t816 = extract<15:8>(v9519)
  t817 = extract<63:56>(v9515)
  t818 = extract<55:48>(v9515)
  t819 = extract<47:40>(v9515)
  t820 = extract<39:32>(v9515)
  t821 = extract<31:24>(v9515)
  t822 = extract<23:16>(v9515)
  t823 = extract<15:8>(v9515)
  t824 = extract<63:56>(v9789)
  t825 = extract<55:48>(v9789)
  t826 = extract<47:40>(v9789)
  t827 = extract<39:32>(v9789)
  t828 = extract<31:24>(v9789)
  t829 = extract<23:16>(v9789)
  t830 = extract<15:8>(v9789)
  t831 = extract<63:56>(v9820)
  t832 = extract<55:48>(v9820)
  t833 = extract<47:40>(v9820)
  t834 = extract<39:32>(v9820)
  t835 = extract<31:24>(v9820)
  t836 = extract<23:16>(v9820)
  t837 = extract<15:8>(v9820)
  t838 = (v18302 - 0xffffffffffffffff)
  t839 = (v18344 - 0x4000)
  t840 = (((v18386 | v18390) == 1) ? 0x17 : 0x0)
  t841 = (v18344 - 0x40000)
  t842 = (((v18404 | v18408) == 1) ? 0x17 : 0x0)
  t843 = (v18344 - 0x20000)
  t844 = (((v18430 | v18434) == 1) ? 0x17 : 0x0)
  t845 = extract<63:56>(v18302)
  t846 = extract<55:48>(v18302)
  t847 = extract<47:40>(v18302)
  t848 = extract<39:32>(v18302)
  t849 = extract<31:24>(v18302)
  t850 = extract<23:16>(v18302)
  t851 = extract<15:8>(v18302)
  t852 = (v18527 - 0x40000000)
  t853 = extract<31:0>(v18527)
  t854 = (v18643 - 0x40)
  t855 = (v18527 - 0xffffffffffffffff)
  t856 = extract<63:56>(v18907)
  t857 = extract<55:48>(v18907)
  t858 = extract<47:40>(v18907)
  t859 = extract<39:32>(v18907)
  t860 = extract<31:24>(v18907)
  t861 = extract<23:16>(v18907)
  t862 = extract<15:8>(v18907)
  t863 = extract<63:56>(v18911)
  t864 = extract<55:48>(v18911)
  t865 = extract<47:40>(v18911)
  t866 = extract<39:32>(v18911)
  t867 = extract<31:24>(v18911)
  t868 = extract<23:16>(v18911)
  t869 = extract<15:8>(v18911)
  t870 = extract<63:56>(v19803)
  t871 = extract<55:48>(v19803)
  t872 = extract<47:40>(v19803)
  t873 = extract<39:32>(v19803)
  t874 = extract<31:24>(v19803)
  t875 = extract<23:16>(v19803)
  t876 = extract<15:8>(v19803)
  t877 = extract<63:56>(v19775)
  t878 = extract<55:48>(v19775)
  t879 = extract<47:40>(v19775)
  t880 = extract<39:32>(v19775)
  t881 = extract<31:24>(v19775)
  t882 = extract<23:16>(v19775)
  t883 = extract<15:8>(v19775)
  t884 = extract<63:56>(v9787)
  t885 = extract<55:48>(v9787)
  t886 = extract<47:40>(v9787)
  t887 = extract<39:32>(v9787)
  t888 = extract<31:24>(v9787)
  t889 = extract<23:16>(v9787)
  t890 = extract<15:8>(v9787)
  t891 = extract<63:56>(v9785)
  t892 = extract<55:48>(v9785)
  t893 = extract<47:40>(v9785)
  t894 = extract<39:32>(v9785)
  t895 = extract<31:24>(v9785)
  t896 = extract<23:16>(v9785)
  t897 = extract<15:8>(v9785)
  t898 = extract<63:56>(v19973)
  t899 = extract<55:48>(v19973)
  t900 = extract<47:40>(v19973)
  t901 = extract<39:32>(v19973)
  t902 = extract<31:24>(v19973)
  t903 = extract<23:16>(v19973)
  t904 = extract<15:8>(v19973)
  t905 = extract<63:56>(v19971)
  t906 = extract<55:48>(v19971)
  t907 = extract<47:40>(v19971)
  t908 = extract<39:32>(v19971)
  t909 = extract<31:24>(v19971)
  t910 = extract<23:16>(v19971)
  t911 = extract<15:8>(v19971)
  t912 = extract<63:56>(v19975)
  t913 = extract<55:48>(v19975)
  t914 = extract<47:40>(v19975)
  t915 = extract<39:32>(v19975)
  t916 = extract<31:24>(v19975)
  t917 = extract<23:16>(v19975)
  t918 = extract<15:8>(v19975)
  t919 = extract<63:56>(v19984)
  t920 = extract<55:48>(v19984)
  t921 = extract<47:40>(v19984)
  t922 = extract<39:32>(v19984)
  t923 = extract<31:24>(v19984)
  t924 = extract<23:16>(v19984)
  t925 = extract<15:8>(v19984)
  t926 = (v20475 - v20143)
  t927 = (v20492 - 0x1)
  t928 = extract<63:56>(v20143)
  t929 = extract<55:48>(v20143)
  t930 = extract<47:40>(v20143)
  t931 = extract<39:32>(v20143)
  t932 = extract<31:24>(v20143)
  t933 = extract<23:16>(v20143)
  t934 = extract<15:8>(v20143)
  t935 = (v20954 - v20942)
  t936 = (v20975 - v20944)
  t937 = concat(v22333, v22334, v22335, v22336, v22337, v22338, v22339, v22340, v24130, v24131, v24132, v24133, v24134, v24135, v24136, v24137)
  t938 = extract<63:56>(v24411)
  t939 = extract<55:48>(v24411)
  t940 = extract<47:40>(v24411)
  t941 = extract<39:32>(v24411)
  t942 = extract<31:24>(v24411)
  t943 = extract<23:16>(v24411)
  t944 = extract<15:8>(v24411)
  t945 = concat(v25326, v25327, v25328, v25329, v25330, v25331, v25332, v25333, v27180, v27181, v27182, v27183, v27184, v27185, v27186, v27187)
  t946 = extract<63:56>(v27461)
  t947 = extract<55:48>(v27461)
  t948 = extract<47:40>(v27461)
  t949 = extract<39:32>(v27461)
  t950 = extract<31:24>(v27461)
  t951 = extract<23:16>(v27461)
  t952 = extract<15:8>(v27461)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c202ac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807723e2: mov rbp, rsp
    rbp = v2770;

    // 0x1807723ec: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807723f7: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180772403: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18077240c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180772414: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18077244c: mov r8, rax
    r8 = v2875;

    // 0x18077244f: mov rdx, r12
    rdx = v2673;

    // 0x180772459: mov rax, rsi
    rax = v2881;

    // 0x18077245c: mov r12, rsi
    r12 = v2881;

    // 0x180772462: mov rsi, rax
    rsi = v2887;

    // 0x180772465: mov r13, rax
    r13 = v2887;

    // 0x180772478: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x180772483: imul rdi, r8
    rdi = v2909;

    // 0x180772494: mov rsi, qword ptr [rdx + 0x78]
    rsi = v2048;

    // 0x18077249f: mov rsi, qword ptr [rdx + 0x80]
    rsi = v2049;

    // 0x1807724ad: mov r9, qword ptr [rdx + 0xa0]
    r9 = v2055;

    // 0x1807724bb: mov rbx, qword ptr [rdx + 0xb8]
    rbx = v2054;

    // 0x1807724c9: mov rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x1807724d4: mov r10, qword ptr [rdx + 0xf0]
    r10 = v2247;

    // 0x1807724e2: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2058;

    // 0x1807724ed: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2411;

    // 0x180772516: mov rdi, r13
    rdi = v2897;

    // 0x180772529: imul r9, r8
    r9 = v3099;

    // 0x18077254e: mov rdi, r13
    rdi = v2897;

    // 0x180772561: imul r9, r8
    r9 = v3161;

    // 0x180772568: mov rdx, r11
    rdx = v2831;

    // 0x180772589: mov rdi, r13
    rdi = v2897;

    // 0x18077259c: imul r9, r8
    r9 = v3225;

    // 0x1807725c1: mov rdi, r13
    rdi = v2897;

    // 0x1807725d8: imul r9, r8
    r9 = v3298;

    // 0x1807725fe: mov rsi, r14
    rsi = v2833;

    // 0x180772604: mov rdi, r13
    rdi = v2897;

    // 0x180772631: imul r10, r8
    r10 = v3373;

    // 0x180772659: mov rdi, r12
    rdi = v2885;

    // 0x18077266c: mov r10, r8
    r10 = v2877;

    // 0x18077266f: imul r10, r14
    r10 = v3462;

    // 0x180772680: setb bl
    rbx = t1;

    // 0x1807726b0: mov r8, rsi
    r8 = v3352;

    // 0x1807726b3: mov r13, rdi
    r13 = v3509;

    // 0x1807726d0: mov rsi, rax
    rsi = v3505;

    // 0x1807726ef: sub r14, r15
    r14 = v3596;

    // 0x1807726f2: add r10, r15
    r10 = v3604;

    // 0x1807726fd: add r10, r14
    r10 = v3620;

    // 0x180772728: add rcx, r9
    rcx = v3414;

    // 0x180772757: mov r9, rcx
    r9 = v3737;

    // 0x18077276a: or bl, al
    rbx = t1;

    // 0x180772770: imul r10, r9
    r10 = v3757;

    // 0x18077278b: mov r10, rcx
    r10 = v3737;

    // 0x18077279e: imul r11, r9
    r11 = v3826;

    // 0x1807727c5: imul r11, r9
    r11 = v3873;

    // 0x1807727d9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2961;

    // 0x1807727e0: mov r11, rsi
    r11 = v3903;

    // 0x1807727e3: xor r11, r9
    r11 = t2;

    // 0x1807727e6: imul r11, r9
    r11 = t3;

    // 0x1807727ea: mov rcx, r11
    rcx = v3914;

    // 0x1807727ed: shr rcx, 0x3c
    rcx = t4;

    // 0x1807727f1: mov r15, r11
    r15 = v3914;

    // 0x1807727f4: shr r15, 0x20
    r15 = t5;

    // 0x1807727f8: shr r15, cl
    r15 = t6;

    // 0x1807727fb: xor r15, r11
    r15 = t7;

    // 0x180772808: mov rax, rsi
    rax = v3903;

    // 0x18077280b: xor rax, r13
    rax = t8;

    // 0x18077280e: imul rax, r13
    rax = t9;

    // 0x180772812: mov rcx, rax
    rcx = v3961;

    // 0x180772815: shr rcx, 0x3c
    rcx = t10;

    // 0x180772819: mov r11, rax
    r11 = v3961;

    // 0x18077281c: shr r11, 0x20
    r11 = t11;

    // 0x180772820: shr r11, cl
    r11 = t12;

    // 0x180772823: imul r15, r9
    r15 = t13;

    // 0x180772827: xor r11, rax
    r11 = t14;

    // 0x18077282a: imul r11, r13
    r11 = t15;

    // 0x18077282e: xor r11, r15
    r11 = t16;

    // 0x18077283b: mov r9, rsi
    r9 = v3903;

    // 0x18077283e: xor r9, rax
    r9 = t17;

    // 0x180772841: imul r9, rax
    r9 = t18;

    // 0x180772845: mov rcx, r9
    rcx = v4023;

    // 0x180772848: shr rcx, 0x3c
    rcx = t19;

    // 0x18077284c: mov r13, r9
    r13 = v4023;

    // 0x18077284f: shr r13, 0x20
    r13 = t20;

    // 0x180772853: shr r13, cl
    r13 = t21;

    // 0x180772860: xor rcx, r11
    rcx = t22;

    // 0x180772863: xor r13, r9
    r13 = t23;

    // 0x180772866: imul r13, rax
    r13 = t24;

    // 0x18077286a: xor r13, r15
    r13 = t25;

    // 0x180772877: xor rdx, r13
    rdx = t26;

    // 0x18077287a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2818;

    // 0x18077287e: mov rax, r8
    rax = v4088;

    // 0x180772881: neg rax
    rax = t27;

    // 0x180772892: sub r11, r8
    r11 = t28;

    // 0x180772898: or rdx, rcx
    rdx = t29;

    // 0x1807728a2: sete r8b
    r8 = t30;

    // 0x1807728b4: xor rsi, rdx
    rsi = t31;

    // 0x1807728b7: imul rsi, rdx
    rsi = t32;

    // 0x1807728bb: mov rcx, rsi
    rcx = v4164;

    // 0x1807728be: shr rcx, 0x3c
    rcx = t33;

    // 0x1807728c2: mov r13, rsi
    r13 = v4164;

    // 0x1807728c5: shr r13, 0x20
    r13 = t34;

    // 0x1807728c9: shr r13, cl
    r13 = t35;

    // 0x1807728d6: mov rcx, qword ptr [rcx + r14]
    rcx = v3701;

    // 0x1807728e1: xor r13, rsi
    r13 = t36;

    // 0x1807728e4: imul r13, rdx
    r13 = t37;

    // 0x1807728e8: xor r13, r15
    r13 = t38;

    // 0x1807728f7: xor rax, r13
    rax = t39;

    // 0x180772901: sete cl
    rcx = t40;

    // 0x180772904: mov r13d, ecx
    r13 = t41;

    // 0x180772917: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2974;

    // 0x18077291e: mov rdx, r15
    rdx = v4267;

    // 0x180772921: xor rdx, rax
    rdx = t42;

    // 0x180772924: imul rdx, rax
    rdx = t43;

    // 0x180772928: mov rcx, rdx
    rcx = v4278;

    // 0x18077292b: shr rcx, 0x3c
    rcx = t44;

    // 0x18077292f: mov r14, rdx
    r14 = v4278;

    // 0x180772932: shr r14, 0x20
    r14 = t45;

    // 0x180772936: shr r14, cl
    r14 = t46;

    // 0x180772943: mov rcx, qword ptr [rcx + rbx]
    rcx = v3701;

    // 0x18077294b: xor r14, rdx
    r14 = t47;

    // 0x18077294e: imul r14, rax
    r14 = t48;

    // 0x18077295c: mov rdx, r15
    rdx = v4267;

    // 0x18077295f: xor rdx, rax
    rdx = t49;

    // 0x180772962: imul rdx, rax
    rdx = t50;

    // 0x180772966: mov rcx, rdx
    rcx = v4344;

    // 0x180772969: shr rcx, 0x3c
    rcx = t51;

    // 0x18077296d: mov rbx, rdx
    rbx = v4344;

    // 0x180772970: shr rbx, 0x20
    rbx = t52;

    // 0x180772974: shr rbx, cl
    rbx = t53;

    // 0x180772977: xor rbx, rdx
    rbx = t54;

    // 0x18077297a: imul rbx, rax
    rbx = t55;

    // 0x18077297e: xor r14, rbx
    r14 = t56;

    // 0x18077298b: mov rdx, r15
    rdx = v4267;

    // 0x18077298e: mov rsi, r15
    rsi = v4267;

    // 0x180772991: xor rdx, rax
    rdx = t57;

    // 0x180772994: imul rdx, rax
    rdx = t58;

    // 0x180772998: mov rcx, rdx
    rcx = v4404;

    // 0x18077299b: shr rcx, 0x3c
    rcx = t59;

    // 0x18077299f: mov r15, rdx
    r15 = v4404;

    // 0x1807729a2: shr r15, 0x20
    r15 = t60;

    // 0x1807729a6: shr r15, cl
    r15 = t61;

    // 0x1807729b3: xor rcx, r14
    rcx = t62;

    // 0x1807729b6: xor r15, rdx
    r15 = t63;

    // 0x1807729b9: imul r15, rax
    r15 = t64;

    // 0x1807729bd: xor r15, rbx
    r15 = t65;

    // 0x1807729ca: xor rax, r15
    rax = t66;

    // 0x1807729cd: mov r14d, r8d
    r14 = t67;

    // 0x1807729d0: and r14d, r13d
    r14 = t68;

    // 0x1807729d5: or rax, rcx
    rax = t69;

    // 0x1807729df: sete dl
    rdx = t70;

    // 0x1807729e2: mov r8d, edx
    r8 = t71;

    // 0x1807729f5: mov rdx, rsi
    rdx = v4395;

    // 0x1807729f8: xor rdx, rax
    rdx = t72;

    // 0x1807729fb: imul rdx, rax
    rdx = t73;

    // 0x1807729ff: mov rcx, rdx
    rcx = v4528;

    // 0x180772a02: shr rcx, 0x3c
    rcx = t74;

    // 0x180772a06: mov r15, rdx
    r15 = v4528;

    // 0x180772a09: shr r15, 0x20
    r15 = t75;

    // 0x180772a0d: shr r15, cl
    r15 = t76;

    // 0x180772a1a: mov rcx, qword ptr [rcx + r10]
    rcx = v3701;

    // 0x180772a25: xor r15, rdx
    r15 = t77;

    // 0x180772a28: imul r15, rax
    r15 = t78;

    // 0x180772a2c: xor r15, rbx
    r15 = t79;

    // 0x180772a39: xor rax, r15
    rax = t80;

    // 0x180772a48: sete cl
    rcx = t81;

    // 0x180772a51: mov r12d, r8d
    r12 = t71;

    // 0x180772a54: and r12d, ecx
    r12 = t82;

    // 0x180772a57: or r12d, r14d
    r12 = t83;

    // 0x180772a5a: imul r11, r12
    r11 = t84;

    // 0x180772a5e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4092;

    // 0x180772a65: sub rax, r11
    rax = t85;

    // 0x180772a72: mov r9, qword ptr [rbp - 0x28]
    r9 = v3522;

    // 0x180772a7c: add rcx, rax
    rcx = t86;

    // 0x180772a86: add rax, rdx
    rax = t87;

    // 0x180772a89: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2877;

    // 0x180772a8d: imul rax, rsi
    rax = v4682;

    // 0x180772a91: sub rcx, rax
    rcx = t88;

    // 0x180772a9e: add rdx, rcx
    rdx = t89;

    // 0x180772aa1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3039;

    // 0x180772aa5: mov r10, rbx
    r10 = v4714;

    // 0x180772aa8: mov r8, qword ptr [rbp - 0x10]
    r8 = v2818;

    // 0x180772aac: sub r10, r8
    r10 = t90;

    // 0x180772ab6: sub r10, r11
    r10 = t91;

    // 0x180772ab9: sub r10, rax
    r10 = t92;

    // 0x180772abc: add r11, r8
    r11 = t93;

    // 0x180772abf: mov rcx, r8
    rcx = v4718;

    // 0x180772ac2: add r11, rax
    r11 = t94;

    // 0x180772ac5: mov r13, qword ptr [rbp - 0x18]
    r13 = v3505;

    // 0x180772acd: sub r10, rdx
    r10 = v4747;

    // 0x180772ad0: add r11, rdx
    r11 = v4765;

    // 0x180772ad3: mov r8, qword ptr [rbp - 0x40]
    r8 = v3594;

    // 0x180772adb: mov r15, qword ptr [r10 + r11]
    r15 = v3701;

    // 0x180772adf: mov r10, rcx
    r10 = v4763;

    // 0x180772ae2: shr r10, 0x22
    r10 = t95;

    // 0x180772ae6: lea rax, [rcx + 8]
    rax = t96;

    // 0x180772af4: and rax, rcx
    rax = t97;

    // 0x180772afb: adc r10d, 0
    r10 = t98;

    // 0x180772aff: shl r10, 0x22
    r10 = t99;

    // 0x180772b03: or r10, rax
    r10 = t100;

    // 0x180772b0d: sub rax, r10
    rax = t101;

    // 0x180772b14: mov r11, r12
    r11 = v4632;

    // 0x180772b17: imul r11, rax
    r11 = t102;

    // 0x180772b1b: add r11, r10
    r11 = t103;

    // 0x180772b2b: sub rdi, r11
    rdi = t104;

    // 0x180772b2e: add rdi, rax
    rdi = t105;

    // 0x180772b31: mov rax, rbx
    rax = v4714;

    // 0x180772b34: sub rax, r11
    rax = t106;

    // 0x180772b37: mov rbx, rsi
    rbx = v4690;

    // 0x180772b3a: mov r14, rsi
    r14 = v4690;

    // 0x180772b3d: imul rbx, rax
    rbx = v4916;

    // 0x180772b41: mov rsi, rax
    rsi = v4916;

    // 0x180772b44: sub rdi, rbx
    rdi = t107;

    // 0x180772b51: add rax, rdi
    rax = t108;

    // 0x180772b61: add rdx, rsi
    rdx = t109;

    // 0x180772b68: sub rdx, rbx
    rdx = t110;

    // 0x180772b6b: sub rdx, rax
    rdx = v4973;

    // 0x180772b78: add rsi, rdx
    rsi = t111;

    // 0x180772b7b: add rbx, r11
    rbx = t112;

    // 0x180772b7e: add rbx, rax
    rbx = v4999;

    // 0x180772b89: mov rax, rsi
    rax = v5019;

    // 0x180772b92: mov rdx, r15
    rdx = v4801;

    // 0x180772b95: sub rdx, rsi
    rdx = v5038;

    // 0x180772b98: mov r9, rsi
    r9 = v5019;

    // 0x180772ba2: mov rsi, r15
    rsi = v4801;

    // 0x180772bb0: mov rcx, r9
    rcx = v5048;

    // 0x180772bd7: mov rdx, rsi
    rdx = v5144;

    // 0x180772be1: mov rcx, rdx
    rcx = v5162;

    // 0x180772be8: mov rdi, rdx
    rdi = v5162;

    // 0x180772c03: mov rdx, rsi
    rdx = v5144;

    // 0x180772c0d: mov rcx, rdx
    rcx = v5213;

    // 0x180772c14: mov r11, rdx
    r11 = v5213;

    // 0x180772c3f: mov r11, rsi
    r11 = v5144;

    // 0x180772c49: mov rcx, r11
    rcx = v5280;

    // 0x180772c50: mov rbx, r11
    rbx = v5280;

    // 0x180772c8a: mov rcx, rsi
    rcx = v5361;

    // 0x180772c91: mov rdx, rsi
    rdx = v5361;

    // 0x180772cb9: or ecx, r12d
    rcx = t83;

    // 0x180772cbc: imul rcx, qword ptr [rbp - 0x30]
    rcx = t113;

    // 0x180772cc8: sub rdx, r10
    rdx = t114;

    // 0x180772ccb: lea rax, [rcx + r10]
    rax = t115;

    // 0x180772ccf: sub rdx, rcx
    rdx = t116;

    // 0x180772cd2: imul rdx, r14
    rdx = v5457;

    // 0x180772ce4: mov r11, qword ptr [rbp - 0x28]
    r11 = v3522;

    // 0x180772ceb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2897;

    // 0x180772cf2: mov rcx, rax
    rcx = v5484;

    // 0x180772d13: mov r8, rcx
    r8 = v5528;

    // 0x180772d20: mov r13, qword ptr [rbp - 0x98]
    r13 = v2805;

    // 0x180772d27: mov rdx, r13
    rdx = v5540;

    // 0x180772d2a: xor rdx, rax
    rdx = t117;

    // 0x180772d2d: imul rdx, rax
    rdx = t118;

    // 0x180772d31: mov rcx, rdx
    rcx = v5551;

    // 0x180772d34: shr rcx, 0x3c
    rcx = t119;

    // 0x180772d38: mov rsi, rdx
    rsi = v5551;

    // 0x180772d3b: shr rsi, 0x20
    rsi = t120;

    // 0x180772d3f: shr rsi, cl
    rsi = t121;

    // 0x180772d42: add r8, rdi
    r8 = v5536;

    // 0x180772d4c: xor rsi, rdx
    rsi = t122;

    // 0x180772d4f: imul rsi, rax
    rsi = t123;

    // 0x180772d5d: mov rdx, r13
    rdx = v5540;

    // 0x180772d60: xor rdx, rax
    rdx = t124;

    // 0x180772d63: imul rdx, rax
    rdx = t125;

    // 0x180772d67: mov rcx, rdx
    rcx = v5621;

    // 0x180772d6a: shr rcx, 0x3c
    rcx = t126;

    // 0x180772d6e: mov rdi, rdx
    rdi = v5621;

    // 0x180772d71: shr rdi, 0x20
    rdi = t127;

    // 0x180772d75: shr rdi, cl
    rdi = t128;

    // 0x180772d78: xor rdi, rdx
    rdi = t129;

    // 0x180772d7b: imul rdi, rax
    rdi = t130;

    // 0x180772d7f: xor rdi, rsi
    rdi = t131;

    // 0x180772d8c: xor rdx, rdi
    rdx = t132;

    // 0x180772d99: mov r9, r13
    r9 = v5540;

    // 0x180772d9c: xor r9, rax
    r9 = t133;

    // 0x180772d9f: imul r9, rax
    r9 = t134;

    // 0x180772da3: mov rcx, r9
    rcx = v5688;

    // 0x180772da6: shr rcx, 0x3c
    rcx = t135;

    // 0x180772daa: mov rdi, r9
    rdi = v5688;

    // 0x180772dad: shr rdi, 0x20
    rdi = t136;

    // 0x180772db1: shr rdi, cl
    rdi = t137;

    // 0x180772db4: xor rdi, r9
    rdi = t138;

    // 0x180772db7: imul rdi, rax
    rdi = t139;

    // 0x180772dbb: xor rdi, rsi
    rdi = t140;

    // 0x180772dc8: mov r9, r13
    r9 = v5540;

    // 0x180772dcb: xor r9, rax
    r9 = t141;

    // 0x180772dce: imul r9, rax
    r9 = t142;

    // 0x180772dd2: mov rcx, r9
    rcx = v5746;

    // 0x180772dd5: shr rcx, 0x3c
    rcx = t143;

    // 0x180772dd9: mov r10, r9
    r10 = v5746;

    // 0x180772ddc: shr r10, 0x20
    r10 = t144;

    // 0x180772de0: shr r10, cl
    r10 = t145;

    // 0x180772ded: xor rcx, rdi
    rcx = t146;

    // 0x180772df0: or rcx, rdx
    rcx = t147;

    // 0x180772df3: xor r10, r9
    r10 = t148;

    // 0x180772df6: imul r10, rax
    r10 = t149;

    // 0x180772dfa: xor r10, rsi
    r10 = t150;

    // 0x180772e07: xor rax, r10
    rax = t151;

    // 0x180772e0a: mov r8, r11
    r8 = v5482;

    // 0x180772e33: mov rdi, r12
    rdi = v4632;

    // 0x180772e36: imul rdi, rdx
    rdi = t152;

    // 0x180772e41: mov rbx, r11
    rbx = v5482;

    // 0x180772e5f: imul r11, r12
    r11 = t153;

    // 0x180772e6d: add rdx, r11
    rdx = t154;

    // 0x180772e70: imul rdx, rdi
    rdx = v5908;

    // 0x180772e74: mov r9, rdx
    r9 = v5916;

    // 0x180772e7b: or rax, rcx
    rax = t155;

    // 0x180772e83: sete al
    rax = t156;

    // 0x180772e8a: and eax, r14d
    rax = t157;

    // 0x180772e8d: mov r14, rax
    r14 = v5949;

    // 0x180772e9e: mov rdi, r13
    rdi = v5540;

    // 0x180772ea1: xor rdi, rax
    rdi = t158;

    // 0x180772ea4: imul rdi, rax
    rdi = t159;

    // 0x180772ea8: mov rcx, rdi
    rcx = v5980;

    // 0x180772eab: shr rcx, 0x3c
    rcx = t160;

    // 0x180772eaf: mov rdx, rdi
    rdx = v5980;

    // 0x180772eb2: shr rdx, 0x20
    rdx = t161;

    // 0x180772eb6: shr rdx, cl
    rdx = t162;

    // 0x180772eb9: xor rdx, rdi
    rdx = t163;

    // 0x180772ebc: mov r15, rdx
    r15 = v6009;

    // 0x180772ec9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4559;

    // 0x180772ed0: mov r10, rdx
    r10 = v6020;

    // 0x180772eda: mov rcx, r10
    rcx = v6031;

    // 0x180772ee1: mov rdi, r10
    rdi = v6031;

    // 0x180772eeb: imul r15, rax
    r15 = t164;

    // 0x180772eef: xor r15, rsi
    r15 = t165;

    // 0x180772f0a: mov rsi, rdx
    rsi = v6020;

    // 0x180772f14: mov rcx, rsi
    rcx = v6104;

    // 0x180772f1b: mov r8, rsi
    r8 = v6104;

    // 0x180772f39: mov rsi, rdx
    rsi = v6020;

    // 0x180772f43: mov rcx, rsi
    rcx = v6162;

    // 0x180772f4a: mov r10, rsi
    r10 = v6162;

    // 0x180772f78: sub r11, r9
    r11 = t166;

    // 0x180772f85: add r9, r15
    r9 = t167;

    // 0x180772f88: add r9, r11
    r9 = t168;

    // 0x180772f8b: imul r9, r14
    r9 = t169;

    // 0x180772f91: mov rax, qword ptr [rbp - 0x18]
    rax = v3505;

    // 0x180772f98: sub r11, r9
    r11 = t170;

    // 0x180772fa5: add rbx, r11
    rbx = t171;

    // 0x180772fc8: mov r15, rdx
    r15 = v6020;

    // 0x180772fd2: mov rcx, r15
    rcx = v6323;

    // 0x180772fd9: mov r12, r15
    r12 = v6323;

    // 0x18077300c: mov r15, rdx
    r15 = v6020;

    // 0x180773016: mov rcx, r15
    rcx = v6407;

    // 0x18077301d: mov rsi, r15
    rsi = v6407;

    // 0x180773042: mov rcx, r11
    rcx = v6268;

    // 0x180773045: sub rcx, rbx
    rcx = v6485;

    // 0x180773055: add r15, rcx
    r15 = t172;

    // 0x180773066: mov r14, r13
    r14 = v5540;

    // 0x180773069: mov r10, r13
    r10 = v5540;

    // 0x18077306c: xor r10, r8
    r10 = t173;

    // 0x18077306f: imul r10, r8
    r10 = t174;

    // 0x180773073: mov rcx, r10
    rcx = v6530;

    // 0x180773076: shr rcx, 0x3c
    rcx = t175;

    // 0x18077307a: mov rdi, r10
    rdi = v6530;

    // 0x18077307d: shr rdi, 0x20
    rdi = t176;

    // 0x180773081: shr rdi, cl
    rdi = t177;

    // 0x180773084: mov r12, r11
    r12 = v6268;

    // 0x180773087: sub r12, rbx
    r12 = v6559;

    // 0x18077308a: sub r12, r15
    r12 = v6561;

    // 0x18077308d: xor rdi, r10
    rdi = t178;

    // 0x180773090: imul rdi, r8
    rdi = t179;

    // 0x18077309e: mov r10, r13
    r10 = v5540;

    // 0x1807730a1: xor r10, r8
    r10 = t180;

    // 0x1807730a4: imul r10, r8
    r10 = t181;

    // 0x1807730a8: mov rcx, r10
    rcx = v6599;

    // 0x1807730ab: shr rcx, 0x3c
    rcx = t182;

    // 0x1807730af: mov r13, r10
    r13 = v6599;

    // 0x1807730b2: shr r13, 0x20
    r13 = t183;

    // 0x1807730b6: shr r13, cl
    r13 = t184;

    // 0x1807730b9: xor r13, r10
    r13 = t185;

    // 0x1807730bc: imul r13, r8
    r13 = t186;

    // 0x1807730c0: xor rdi, r13
    rdi = t187;

    // 0x1807730cd: mov rax, r14
    rax = v6519;

    // 0x1807730d0: xor rax, r8
    rax = t188;

    // 0x1807730d3: imul rax, r8
    rax = t189;

    // 0x1807730d7: mov rcx, rax
    rcx = v6657;

    // 0x1807730da: shr rcx, 0x3c
    rcx = t190;

    // 0x1807730de: mov r10, rax
    r10 = v6657;

    // 0x1807730e1: shr r10, 0x20
    r10 = t191;

    // 0x1807730e5: shr r10, cl
    r10 = t192;

    // 0x1807730f2: xor rcx, rdi
    rcx = t193;

    // 0x1807730f5: xor r10, rax
    r10 = t194;

    // 0x1807730f8: imul r10, r8
    r10 = t195;

    // 0x1807730fc: xor r10, r13
    r10 = t196;

    // 0x180773109: xor rdi, r10
    rdi = t197;

    // 0x18077310c: or rdi, rcx
    rdi = t198;

    // 0x180773119: mov r8, r14
    r8 = v6519;

    // 0x18077311c: xor r8, rax
    r8 = t199;

    // 0x18077311f: imul r8, rax
    r8 = t200;

    // 0x180773123: mov rcx, r8
    rcx = v6740;

    // 0x180773126: shr rcx, 0x3c
    rcx = t201;

    // 0x18077312a: mov r10, r8
    r10 = v6740;

    // 0x18077312d: shr r10, 0x20
    r10 = t202;

    // 0x180773131: shr r10, cl
    r10 = t203;

    // 0x180773134: xor r10, r8
    r10 = t204;

    // 0x180773137: imul r10, rax
    r10 = t205;

    // 0x18077313b: xor r10, r13
    r10 = t206;

    // 0x180773148: xor rax, r10
    rax = t207;

    // 0x18077314b: mov r8, qword ptr [rbp - 0x40]
    r8 = v3594;

    // 0x180773152: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3522;

    // 0x180773163: add r12, r10
    r12 = t208;

    // 0x180773171: or rax, rdi
    rax = t209;

    // 0x180773179: sete al
    rax = t210;

    // 0x18077317f: mov r10, rax
    r10 = v6847;

    // 0x180773182: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x18077319e: add r8, qword ptr [rbp - 0x70]
    r8 = t211;

    // 0x1807731ac: mov rax, r14
    rax = v6519;

    // 0x1807731af: xor rax, rdx
    rax = t212;

    // 0x1807731b2: imul rax, rdx
    rax = t213;

    // 0x1807731b6: mov rcx, rax
    rcx = v6889;

    // 0x1807731b9: shr rcx, 0x3c
    rcx = t214;

    // 0x1807731bd: mov rdi, rax
    rdi = v6889;

    // 0x1807731c0: shr rdi, 0x20
    rdi = t215;

    // 0x1807731c4: shr rdi, cl
    rdi = t216;

    // 0x1807731c7: xor rdi, rax
    rdi = t217;

    // 0x1807731ca: imul rdi, rdx
    rdi = t218;

    // 0x1807731ce: xor rdi, r13
    rdi = t219;

    // 0x1807731d5: add r11, rdi
    r11 = t220;

    // 0x1807731d8: sub r11, rbx
    r11 = v6947;

    // 0x1807731db: sub r11, r12
    r11 = v6955;

    // 0x1807731de: sub r11, r15
    r11 = v6963;

    // 0x1807731eb: add rax, r11
    rax = t221;

    // 0x1807731ee: add r8, qword ptr [rbp - 0x68]
    r8 = t222;

    // 0x1807731f2: add r8, r9
    r8 = t223;

    // 0x1807731f5: add r8, rbx
    r8 = v6997;

    // 0x1807731f8: add r8, r15
    r8 = v7005;

    // 0x1807731fb: add r8, r12
    r8 = v7013;

    // 0x1807731fe: mov r15, r10
    r15 = v6854;

    // 0x18077320c: add r8, rax
    r8 = v7021;

    // 0x180773213: mov r9, qword ptr [rbp - 0x60]
    r9 = v3013;

    // 0x180773217: sub r14, r9
    r14 = t224;

    // 0x18077321a: mov r8, qword ptr [rbp - 0x20]
    r8 = v5878;

    // 0x18077321e: mov rcx, r8
    rcx = v7075;

    // 0x180773221: mov r13, qword ptr [rbp - 0x30]
    r13 = v5949;

    // 0x180773225: or rcx, r13
    rcx = t225;

    // 0x180773228: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4632;

    // 0x18077322f: or rcx, rdi
    rcx = t226;

    // 0x180773232: mov rax, rcx
    rax = v7090;

    // 0x180773235: imul rax, r14
    rax = t227;

    // 0x180773239: sub r14, rax
    r14 = t228;

    // 0x18077323c: add rax, r9
    rax = t229;

    // 0x18077323f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6438;

    // 0x180773243: mov r11, r10
    r11 = v7119;

    // 0x180773246: mov r12, qword ptr [rbp - 0x100]
    r12 = v6286;

    // 0x18077324d: or r11, r12
    r11 = v7123;

    // 0x180773250: mov r9, qword ptr [rbp - 0x80]
    r9 = v4309;

    // 0x180773254: sub r9, rax
    r9 = t230;

    // 0x18077325b: add rax, r9
    rax = v7111;

    // 0x18077325e: sub r14, r9
    r14 = v7103;

    // 0x180773261: or r15, qword ptr [rbp - 0x18]
    r15 = v6819;

    // 0x180773269: add r14, rax
    r14 = v7146;

    // 0x18077327c: mov bl, byte ptr [rbp - 1]
    rbx = t231;

    // 0x18077327f: or bl, dl
    rbx = t231;

    // 0x180773281: and bl, al
    rbx = t232;

    // 0x180773283: or r12, r15
    r12 = v7162;

    // 0x180773286: movzx eax, bl
    rax = t233;

    // 0x180773289: or r12, rax
    r12 = v7230;

    // 0x18077328c: mov edx, dword ptr [rbp - 0xc0]
    rdx = t234;

    // 0x180773292: and dl, byte ptr [rbp - 0x78]
    rdx = t235;

    // 0x180773295: mov esi, dword ptr [rbp - 0xb4]
    rsi = t236;

    // 0x18077329b: and sil, byte ptr [rbp - 0xb8]
    rsi = t237;

    // 0x1807732a2: mov eax, edx
    rax = t238;

    // 0x1807732a4: and al, sil
    rax = t239;

    // 0x1807732a7: add sil, dl
    rsi = t240;

    // 0x1807732aa: mov r9d, edx
    r9 = t241;

    // 0x1807732ad: mov edx, esi
    rdx = t242;

    // 0x1807732af: sub dl, al
    rdx = t243;

    // 0x1807732b1: mov r14, qword ptr [rbp - 0x10]
    r14 = v2818;

    // 0x1807732b5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3000;

    // 0x1807732bc: sub r14, rbx
    r14 = t244;

    // 0x1807732bf: mov rax, r12
    rax = v7232;

    // 0x1807732c2: or rax, r10
    rax = v7303;

    // 0x1807732c5: imul r14, rax
    r14 = t245;

    // 0x1807732c9: mov r12, rax
    r12 = v7305;

    // 0x1807732cc: add r14, rbx
    r14 = t246;

    // 0x1807732d6: seta al
    rax = t247;

    // 0x1807732dc: sbb al, 0
    rax = t248;

    // 0x1807732de: shl al, 5
    rax = t249;

    // 0x1807732e1: and dl, 0x1f
    rdx = t250;

    // 0x1807732e4: or dl, al
    rdx = t251;

    // 0x1807732ed: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2961;

    // 0x1807732f4: mov rax, r10
    rax = v7386;

    // 0x1807732f7: and rax, rsi
    rax = t252;

    // 0x1807732fa: movzx edx, dl
    rdx = t253;

    // 0x1807732fd: or rdx, rax
    rdx = t254;

    // 0x18077330a: imul rdx, rax
    rdx = t255;

    // 0x18077330e: sub rdx, r10
    rdx = t256;

    // 0x180773311: imul rdx, rdi
    rdx = t257;

    // 0x180773315: lea rdi, [r10 + rdx]
    rdi = t258;

    // 0x180773319: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5019;

    // 0x18077331d: mov r9, rsi
    r9 = v7428;

    // 0x180773320: sub r9, rdi
    r9 = t259;

    // 0x180773323: imul r9, r8
    r9 = v7432;

    // 0x180773327: mov r8, rsi
    r8 = v7428;

    // 0x18077332e: add rdx, r9
    rdx = t260;

    // 0x180773331: mov rsi, r9
    rsi = v7440;

    // 0x180773334: sub r8, rdx
    r8 = t261;

    // 0x180773337: sub r8, r10
    r8 = t262;

    // 0x180773344: imul r9, r10
    r9 = t263;

    // 0x180773348: sub r9, rdx
    r9 = t264;

    // 0x18077334e: imul rax, r10
    rax = t265;

    // 0x180773352: sub rax, rdx
    rax = t266;

    // 0x180773355: mov rdx, rsi
    rdx = v7458;

    // 0x180773358: add rdx, rdi
    rdx = t267;

    // 0x18077335b: mov rsi, r13
    rsi = v7079;

    // 0x18077335e: imul r8, r13
    r8 = t268;

    // 0x180773362: sub r9, r8
    r9 = t269;

    // 0x180773365: sub rax, r8
    rax = t270;

    // 0x180773368: add rdx, r8
    rdx = t271;

    // 0x18077336f: sub rax, r9
    rax = v7533;

    // 0x180773372: add rdx, r9
    rdx = v7541;

    // 0x180773379: add rdx, rax
    rdx = v7561;

    // 0x180773380: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2974;

    // 0x180773387: mov rdx, rdi
    rdx = v7592;

    // 0x18077338a: mov rax, qword ptr [rbp - 0x88]
    rax = v2987;

    // 0x180773391: sub rdx, rax
    rdx = t272;

    // 0x180773394: imul rdx, r12
    rdx = t273;

    // 0x180773398: add rdx, rax
    rdx = t274;

    // 0x1807733a2: mov rdx, rbx
    rdx = v7293;

    // 0x1807733a5: sub rdx, rdi
    rdx = t275;

    // 0x1807733a8: mov rax, rcx
    rax = v7090;

    // 0x1807733ab: imul rax, rdx
    rax = t276;

    // 0x1807733af: add rdi, rax
    rdi = t277;

    // 0x1807733b2: sub rdx, rax
    rdx = t278;

    // 0x1807733b5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4801;

    // 0x1807733bc: mov rax, r13
    rax = v7661;

    // 0x1807733bf: sub rax, rdi
    rax = t279;

    // 0x1807733c6: add rdi, rax
    rdi = v7645;

    // 0x1807733c9: sub rdx, rax
    rdx = v7653;

    // 0x1807733d0: add rdx, rdi
    rdx = v7677;

    // 0x1807733e4: mov r9, qword ptr [rbp - 0x50]
    r9 = v3181;

    // 0x180773409: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4592;

    // 0x180773410: or rbx, qword ptr [rbp - 0x130]
    rbx = t280;

    // 0x180773417: setne dl
    rdx = t281;

    // 0x18077341c: mov r14, qword ptr [rbp - 0x138]
    r14 = v4235;

    // 0x180773423: or r14, qword ptr [rbp - 0x140]
    r14 = t282;

    // 0x18077342a: setne bl
    rbx = t283;

    // 0x18077342d: and edx, ebx
    rdx = t284;

    // 0x18077342f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5878;

    // 0x180773433: or edx, ebx
    rdx = t285;

    // 0x180773435: imul rdx, r8
    rdx = t286;

    // 0x180773447: sub rax, rdx
    rax = t287;

    // 0x18077344a: add rdx, rdi
    rdx = t288;

    // 0x18077344d: mov rdi, rax
    rdi = v7804;

    // 0x180773450: mov r9, rsi
    r9 = v7519;

    // 0x180773453: imul rdi, rsi
    rdi = t289;

    // 0x180773457: sub rax, rdi
    rax = t290;

    // 0x18077345a: add rdx, rdi
    rdx = t291;

    // 0x18077345d: add r8, rax
    r8 = t292;

    // 0x180773464: sub rax, r8
    rax = v7828;

    // 0x180773467: add rdx, r8
    rdx = v7836;

    // 0x180773474: add rsi, rdx
    rsi = t293;

    // 0x18077347b: add rsi, rax
    rsi = v7874;

    // 0x180773482: mov rax, qword ptr [rbp - 0x60]
    rax = v3013;

    // 0x180773486: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3026;

    // 0x18077348d: sub rax, rdi
    rax = t294;

    // 0x180773490: imul rax, r12
    rax = t295;

    // 0x180773494: add rax, rdi
    rax = t296;

    // 0x18077349b: sub rdi, r10
    rdi = t297;

    // 0x18077349e: mov rax, rcx
    rax = v7090;

    // 0x1807734a1: imul rax, rdi
    rax = t298;

    // 0x1807734a5: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4195;

    // 0x1807734ac: sub rsi, r10
    rsi = t299;

    // 0x1807734af: lea rdx, [rax + r10]
    rdx = t300;

    // 0x1807734b3: sub rsi, rax
    rsi = t301;

    // 0x1807734b6: sub rdi, rax
    rdi = t302;

    // 0x1807734bd: add rdx, rsi
    rdx = v7964;

    // 0x1807734c0: sub rdi, rsi
    rdi = v7974;

    // 0x1807734cb: add rdi, rdx
    rdi = v7986;

    // 0x1807734d5: mov rax, qword ptr [rbp - 0xa0]
    rax = v4720;

    // 0x1807734dc: imul rcx, rax
    rcx = t303;

    // 0x1807734e0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4092;

    // 0x1807734e7: sub rdx, rcx
    rdx = t304;

    // 0x1807734ea: add rdx, qword ptr [rbp - 0xc8]
    rdx = t305;

    // 0x1807734f1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2818;

    // 0x1807734f5: add rsi, rcx
    rsi = t306;

    // 0x1807734f8: sub rax, rcx
    rax = t307;

    // 0x1807734ff: mov rdi, r11
    rdi = v7125;

    // 0x180773506: add rsi, rdx
    rsi = v8062;

    // 0x180773509: sub rax, rdx
    rax = v8070;

    // 0x180773510: add rax, rsi
    rax = v8095;

    // 0x180773528: mov r15, r13
    r15 = v7661;

    // 0x18077353b: imul rcx, qword ptr [rbp - 0x90]
    rcx = t308;

    // 0x180773543: add rcx, r13
    rcx = t309;

    // 0x180773546: mov r13, qword ptr [rbp - 0x150]
    r13 = v3052;

    // 0x18077354d: mov r11, r13
    r11 = v8175;

    // 0x180773550: sub r11, rcx
    r11 = t310;

    // 0x180773553: imul r11, rbx
    r11 = v8179;

    // 0x180773557: add r11, rcx
    r11 = t311;

    // 0x180773576: sub r13, r11
    r13 = t312;

    // 0x180773579: mov rax, r13
    rax = v8211;

    // 0x18077357c: imul rax, r9
    rax = t313;

    // 0x180773584: add r11, rax
    r11 = t314;

    // 0x180773587: sub r12, r11
    r12 = t315;

    // 0x18077358e: add r11, r12
    r11 = v8236;

    // 0x18077359f: mov rax, qword ptr [rbp - 0x48]
    rax = v5019;

    // 0x1807735ad: mov rdi, r15
    rdi = v8143;

    // 0x1807735b8: mov rdx, rax
    rdx = v8277;

    // 0x1807735eb: mov r8, r15
    r8 = v8143;

    // 0x1807735f2: mov rdi, rax
    rdi = v8277;

    // 0x1807735f5: mov r15, rax
    r15 = v8277;

    // 0x18077364d: mov rdi, rax
    rdi = v8565;

    // 0x180773657: mov rcx, rdi
    rcx = v8583;

    // 0x18077365e: mov rdx, rdi
    rdx = v8583;

    // 0x180773672: mov r8, qword ptr [rbp - 0x120]
    r8 = v5580;

    // 0x180773694: mov rdi, rax
    rdi = v8565;

    // 0x18077369e: mov rcx, rdi
    rcx = v8647;

    // 0x1807736a5: mov r8, rdi
    r8 = v8647;

    // 0x1807736d0: mov r8, rax
    r8 = v8565;

    // 0x1807736da: mov rcx, r8
    rcx = v8714;

    // 0x1807736e1: mov r9, r8
    r9 = v8714;

    // 0x180773713: mov rcx, rax
    rcx = v8779;

    // 0x18077371a: mov r9, rax
    r9 = v8779;

    // 0x180773743: mov r14, qword ptr [rbp - 0x160]
    r14 = v2879;

    // 0x18077374a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7046;

    // 0x180773751: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7173;

    // 0x18077375c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7318;

    // 0x180773764: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7573;

    // 0x18077376c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7610;

    // 0x18077377a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7697;

    // 0x180773788: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7886;

    // 0x180773793: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7921;

    // 0x18077379e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8017;

    // 0x1807737ac: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8115;

    // 0x1807737c4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4801;

    // 0x1807737df: add r12, qword ptr [rbp - 0x10]
    r12 = v8221;

    // 0x1807737e3: sub r13, r12
    r13 = t316;

    // 0x1807737e6: sub rax, r11
    rax = t317;

    // 0x1807737e9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6819;

    // 0x1807737f1: add r11, rax
    r11 = v8256;

    // 0x1807737f4: sub r13, rax
    r13 = v9022;

    // 0x1807737f7: mov r9, qword ptr [rbp - 0x108]
    r9 = v6854;

    // 0x180773802: add r13, r11
    r13 = v9044;

    // 0x180773816: add rax, qword ptr [rbp - 0x118]
    rax = t318;

    // 0x18077381d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5949;

    // 0x180773821: imul rax, r10
    rax = t319;

    // 0x180773825: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x18077382c: lea rcx, [r8 + rax]
    rcx = t320;

    // 0x180773830: mov rdi, r15
    rdi = v8430;

    // 0x180773833: sub rdi, rcx
    rdi = t321;

    // 0x180773840: add rdx, rdi
    rdx = t322;

    // 0x180773843: mov r11, qword ptr [rbp - 0x68]
    r11 = v7125;

    // 0x18077384b: add rax, rdx
    rax = v9097;

    // 0x18077384e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6929;

    // 0x180773852: sub rdi, rax
    rdi = t323;

    // 0x180773855: neg rax
    rax = t324;

    // 0x18077385c: sub rdi, rax
    rdi = v9141;

    // 0x180773869: add rsi, rdi
    rsi = t325;

    // 0x180773870: add rdx, rcx
    rdx = v9103;

    // 0x180773873: add rdx, rax
    rdx = v9183;

    // 0x180773880: add rax, rdx
    rax = t326;

    // 0x180773883: add rax, rsi
    rax = v9201;

    // 0x1807738c5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2917;

    // 0x1807738cc: mov rdx, r8
    rdx = v9101;

    // 0x1807738df: add rcx, rax
    rcx = v9286;

    // 0x1807738fb: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4632;

    // 0x180773902: imul r8, rsi
    r8 = t327;

    // 0x180773910: add rax, r8
    rax = t328;

    // 0x180773913: imul rax, qword ptr [rbp - 0x20]
    rax = v9333;

    // 0x180773918: sub r8, rax
    r8 = t329;

    // 0x180773925: lea rcx, [r8 + r9]
    rcx = t330;

    // 0x180773929: imul rcx, r10
    rcx = t331;

    // 0x18077392d: sub r8, rcx
    r8 = t332;

    // 0x18077393a: add rdx, r8
    rdx = t333;

    // 0x180773941: imul rsi, r9
    rsi = t334;

    // 0x180773945: sub r8, rdx
    r8 = v9361;

    // 0x180773948: add r8, r9
    r8 = t335;

    // 0x180773950: add rsi, rdi
    rsi = t336;

    // 0x180773953: add rsi, rax
    rsi = t337;

    // 0x180773956: add rsi, rcx
    rsi = t338;

    // 0x180773959: add rsi, rdx
    rsi = v9423;

    // 0x18077395c: add rsi, r8
    rsi = v9431;

    // 0x180773969: add rax, rsi
    rax = t339;

    // 0x18077396c: add rax, rbx
    rax = t340;

    // 0x18077396f: mov r12, r14
    r12 = v8856;

    // 0x180773979: pop rbp
    rbp = v2057;

    // 0x1803f06f7: mov rsp, r12
    rsp = v9465;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8871;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8884;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8897;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8910;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8923;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8949;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8962;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8975;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9066;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18022b50d: xor r11, r11
    r11 = v9511;

    // 0x18022b518: cmovb r10, r11
    r10 = v9722;

    // 0x18022b540: mov r10, qword ptr [rsp]
    r10 = v9553;

    // 0x18022b544: mov r11, qword ptr [rsp + 8]
    r11 = v9511;

    // 0x180233993: mov r15, r8
    r15 = v9499;

    // 0x180233996: mov r14, rdx
    r14 = v9509;

    // 0x180233999: mov rsi, rcx
    rsi = v9507;

    // 0x1802339ae: mov rdi, r9
    rdi = v9521;

    // 0x1802925d0: mov rax, rcx
    rax = v9818;

    // 0x1802925d3: mov r9, rcx
    r9 = v9818;

    // 0x180292896: mov r9, rcx
    r9 = v9818;

    // 0x180292906: mov r11, r9
    r11 = v11003;

    // 0x1802925d0: mov rax, rcx
    rax = v11191;

    // 0x1802925d3: mov r9, rcx
    r9 = v11191;

    // 0x180292896: mov r9, rcx
    r9 = v11191;

    // 0x180292906: mov r11, r9
    r11 = v17155;

    // 0x180233cc6: mov rbx, rcx
    rbx = v17584;

    // 0x180233d93: pop rbx
    rbx = v17510;

    // 0x1802925d0: mov rax, rcx
    rax = v17668;

    // 0x1802925d3: mov r9, rcx
    r9 = v17668;

    // 0x180292896: mov r9, rcx
    r9 = v17668;

    // 0x180292906: mov r11, r9
    r11 = v18054;

    // 0x180233ae2: mov r8, rdi
    r8 = v9820;

    // 0x180234b1b: mov rbp, r9
    rbp = v18224;

    // 0x180234b1e: mov rbx, r8
    rbx = v18231;

    // 0x180234b21: mov rsi, rcx
    rsi = v18213;

    // 0x180234b24: mov r11, r9
    r11 = v18224;

    // 0x180234b43: add r9, rbx
    r9 = v18302;

    // 0x180234b88: cmovbe ecx, r10d
    rcx = t341;

    // 0x180234b95: cmovbe eax, r10d
    rax = t342;

    // 0x180234b99: add rcx, rax
    rcx = t343;

    // 0x180234ba5: cmovbe eax, r10d
    rax = t344;

    // 0x180234ba9: add rcx, rax
    rcx = t345;

    // 0x180234baf: add rcx, rax
    rcx = t346;

    // 0x180234bb2: imul rax, rcx, 0x1c
    rax = t347;

    // 0x180234c05: mov r9, rbp
    r9 = v18300;

    // 0x180234c0d: mov r8, rbx
    r8 = v18302;

    // 0x18023498f: mov r10, rdx
    r10 = v18495;

    // 0x18023499d: mov rbx, rcx
    rbx = v18497;

    // 0x1802349d0: lea eax, [r8 + r9]
    rax = t348;

    // 0x180234ada: mov rsi, qword ptr [rsp + 0x10]
    rsi = v18304;

    // 0x180234ae5: mov rdi, qword ptr [rsp + 0x18]
    rdi = v18298;

    // 0x180234af5: mov rax, rbx
    rax = v18605;

    // 0x180234af8: mov rbx, qword ptr [rsp + 8]
    rbx = v18302;

    // 0x180234c24: mov rbx, qword ptr [r11 + 0x10]
    rbx = v18211;

    // 0x180234c28: mov rbp, qword ptr [r11 + 0x18]
    rbp = v9667;

    // 0x180234c42: mov rax, rsi
    rax = v18807;

    // 0x180234c45: mov rsi, qword ptr [r11 + 0x20]
    rsi = v9789;

    // 0x180234c49: mov rsp, r11
    rsp = v18856;

    // 0x180234c4c: pop rdi
    rdi = v9820;

    // 0x180234862: mov rdi, rdx
    rdi = v18923;

    // 0x18023486d: mov rbx, rcx
    rbx = v18973;

    // 0x1802925d0: mov rax, rcx
    rax = v18973;

    // 0x1802925d3: mov r9, rcx
    r9 = v18973;

    // 0x180292896: mov r9, rcx
    r9 = v18973;

    // 0x180292906: mov r11, r9
    r11 = v19410;

    // 0x1802348d2: mov r8, rdi
    r8 = v19101;

    // 0x18023492c: cmove rax, rcx
    rax = v19733;

    // 0x18023495a: mov rsi, qword ptr [rsp + 0x40]
    rsi = v18907;

    // 0x18023496a: mov rbx, qword ptr [rsp + 0x38]
    rbx = v18975;

    // 0x180234973: pop rdi
    rdi = v18911;

    // 0x180233b4a: mov r9, r15
    r9 = v9785;

    // 0x180233b5b: mov r8, r14
    r8 = v9787;

    // 0x180233b63: mov rdx, rsi
    rdx = v19775;

    // 0x1802345de: mov rdi, qword ptr [rsp + 0xb0]
    rdi = v17376;

    // 0x1802345e9: mov rsi, qword ptr [rsp + 0xa0]
    rsi = v19803;

    // 0x1802345f1: mov rbp, r9
    rbp = v19810;

    // 0x1802345f4: mov r14, r8
    r14 = v19836;

    // 0x1802345fc: mov r15, rdx
    r15 = v19849;

    // 0x180234604: mov rdx, qword ptr [rsp + 0xb8]
    rdx = v19808;

    // 0x18023460c: mov r9, rdi
    r9 = v19962;

    // 0x18023460f: mov r8, rsi
    r8 = v19971;

    // 0x180234612: mov rbx, rcx
    rbx = v19823;

    // 0x1802353c3: mov r13, r9
    r13 = v19995;

    // 0x1802353c6: mov rbp, r8
    rbp = v19997;

    // 0x1802353d4: mov rbx, rcx
    rbx = v19823;

    // 0x18023547b: mov rax, rbp
    rax = v20143;

    // 0x180235481: cmovb rax, rdx
    rax = t349;

    // 0x1802354a7: cmovae r14, r8
    r14 = v20503;

    // 0x1802354ca: mov rax, r14
    rax = v20516;

    // 0x1802354d0: mov r12, rax
    r12 = v20547;

    // 0x180235578: mov rdx, r14
    rdx = v20516;

    // 0x180280c43: mov rax, rdx
    rax = v20605;

    // 0x1802355a1: sub rdx, qword ptr [rbx + 0xcb0]
    rdx = v20671;

    // 0x180235600: mov rdx, qword ptr [rsp + 0xe0]
    rdx = v20457;

    // 0x180235611: mov rax, qword ptr [rsp + 0xd8]
    rax = v20563;

    // 0x18023562e: mov rax, qword ptr [rsp + 0xd0]
    rax = v20563;

    // 0x180234c6c: mov rdi, qword ptr [rsp + 0xa0]
    rdi = v20143;

    // 0x180234c7c: mov r14, rcx
    r14 = v20796;

    // 0x180234c87: mov rax, rdi
    rax = v20942;

    // 0x180234c90: mov r12, rdx
    r12 = v20772;

    // 0x180234c93: cmovb rax, r11
    rax = t350;

    // 0x180234ca8: mov rax, qword ptr [rsp + 0xb0]
    rax = v20756;

    // 0x180234cbc: cmovne rcx, rax
    rcx = v20989;

    // 0x180234cc3: cmovb rdi, rcx
    rdi = v20986;

    // 0x180234ce7: mov rax, rdi
    rax = v21012;

    // 0x180234d03: add r13, rax
    r13 = v21066;

    // 0x180234d20: mov r8, r10
    r8 = v20944;

    // 0x180234d33: mov rax, r10
    rax = v20944;

    // 0x180234d4f: shl r10, cl
    r10 = v20944;

    // 0x180234d54: cmove r10, rbx
    r10 = v21045;

    // 0x180234d6d: mov rdx, rbx
    rdx = v21045;

    // 0x180234d75: lea rcx, [r10 + rax]
    rcx = v21120;

    // 0x180234d97: cmovl rax, rbx
    rax = v21045;

    // 0x180234d9b: add rax, rdx
    rax = v21165;

    // 0x180280c16: shl r10, cl
    r10 = v21253;

    // 0x180280c29: shl r11, cl
    r11 = v21249;

    // 0x180280c32: cmove rax, r11
    rax = v21283;

    // 0x180234db6: mov rdx, rdi
    rdx = v21012;

    // 0x180234dc0: mov r14, rax
    r14 = v21321;

    // 0x180280c43: mov rax, rdx
    rax = v21329;

    // 0x180234dec: mov rcx, rbx
    rcx = v21045;

    // 0x180234e33: add rax, qword ptr [rsp + 0x98]
    rax = v21429;

    // 0x180234e3b: add rax, qword ptr [rsp + 0x90]
    rax = v21431;

    // 0x180234e46: mov rsi, qword ptr [rsp + 0x78]
    rsi = v20563;

    // 0x180234e4e: add rax, r14
    rax = v21457;

    // 0x180234e51: add rax, rbx
    rax = v21465;

    // 0x180234e54: mov rbx, qword ptr [rsp + 0x70]
    rbx = v20166;

    // 0x180234e59: add rax, rcx
    rax = v21473;

    // 0x180234e60: pop r15
    r15 = v19984;

    // 0x180234e62: pop r14
    r14 = v20516;

    // 0x180234e64: pop r13
    r13 = v20744;

    // 0x180234e66: pop r12
    r12 = v20550;

    // 0x180234e68: pop rdi
    rdi = v20145;

    // 0x180235640: mov r15, rax
    r15 = v21483;

    // 0x180235669: sub r8, rdx
    r8 = v21552;

    // 0x18023566c: sub rcx, qword ptr [rdi + 0x18]
    rcx = v21554;

    // 0x1802356a8: xorps xmm1, xmm1
    zmm1 = 0x0;

    // 0x1802356ab: movups xmm2, xmmword ptr [rbx + 0x380]
    zmm2 = 0x0;

    // 0x18023571e: mov rcx, r15
    rcx = v21516;

    // 0x180390143: pop rax
    rax = v21722;

    // 0x18039025e: pop rbx
    rbx = v21481;

    // 0x18039025f: pop rax
    rax = v21823;

    // 0x1803901b4: pop rax
    rax = v21950;

    // 0x1801da69c: mov rax, qword ptr [r12]
    rax = v22377;

    // 0x1812d79f8: mov rbp, rsp
    rbp = v22470;

    // 0x1812d79ff: mov r15, qword ptr [r12 + 0x80]
    r15 = v21548;

    // 0x1812d7a07: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v22098;

    // 0x1812d7a13: mov rcx, qword ptr [r12 + 0x198]
    rcx = v22431;

    // 0x1812d7a2e: mov rbx, rsi
    rbx = v22526;

    // 0x1812d7a42: mov rsi, rcx
    rsi = v22507;

    // 0x1812d7a49: mov rcx, rdx
    rcx = v22494;

    // 0x1812d7a6c: mov rax, rsi
    rax = v22550;

    // 0x1812d7a8a: mov rdi, r15
    rdi = v22492;

    // 0x1812d7a8d: xor rdi, rsi
    rdi = v22614;

    // 0x1812d7a94: mov rcx, rdi
    rcx = v22625;

    // 0x1812d7a9b: mov rdx, rdi
    rdx = v22625;

    // 0x1812d7ab2: mov r9, r15
    r9 = v22492;

    // 0x1812d7ab5: xor r9, r8
    r9 = v22661;

    // 0x1812d7abc: mov rcx, r9
    rcx = v22672;

    // 0x1812d7ac3: mov rdi, r9
    rdi = v22672;

    // 0x1812d7ae5: mov r9, r15
    r9 = v22492;

    // 0x1812d7ae8: xor r9, r8
    r9 = v22723;

    // 0x1812d7aef: mov rcx, r9
    rcx = v22734;

    // 0x1812d7af6: mov r10, r9
    r10 = v22734;

    // 0x1812d7b2e: mov r9, r15
    r9 = v22492;

    // 0x1812d7b31: xor r9, r8
    r9 = v22800;

    // 0x1812d7b38: mov rcx, r9
    rcx = v22811;

    // 0x1812d7b3f: mov r10, r9
    r10 = v22811;

    // 0x1812d7b78: mov r9, r15
    r9 = v22492;

    // 0x1812d7b7b: xor r9, rdi
    r9 = v22887;

    // 0x1812d7b82: mov rcx, r9
    rcx = v22898;

    // 0x1812d7b89: mov r10, r9
    r10 = v22898;

    // 0x1812d7bc3: mov rbx, rax
    rbx = v22591;

    // 0x1812d7bda: mov r10, r15
    r10 = v22492;

    // 0x1812d7bdd: xor r10, rsi
    r10 = v23007;

    // 0x1812d7be4: mov rcx, r10
    rcx = v23018;

    // 0x1812d7beb: mov r8, r10
    r8 = v23018;

    // 0x1812d7bff: mov r14, r15
    r14 = v22492;

    // 0x1812d7c02: xor r14, r9
    r14 = v23047;

    // 0x1812d7c09: mov rcx, r14
    rcx = v23058;

    // 0x1812d7c10: mov rax, r12
    rax = v22373;

    // 0x1812d7c13: mov r12, r14
    r12 = v23058;

    // 0x1812d7c45: mov r10, r15
    r10 = v22492;

    // 0x1812d7c48: xor r10, r9
    r10 = v23127;

    // 0x1812d7c4f: mov rcx, r10
    rcx = v23138;

    // 0x1812d7c56: mov r14, r10
    r14 = v23138;

    // 0x1812d7c8b: sub r14, rdi
    r14 = v23214;

    // 0x1812d7c8e: imul r14, r9
    r14 = v23216;

    // 0x1812d7ca3: mov rbx, r15
    rbx = v22492;

    // 0x1812d7ca6: xor rbx, r9
    rbx = v23237;

    // 0x1812d7cad: mov rcx, rbx
    rcx = v23248;

    // 0x1812d7cb4: mov r11, rbx
    r11 = v23248;

    // 0x1812d7cc2: mov rcx, qword ptr [rax]
    rcx = v22410;

    // 0x1812d7cc9: mov rcx, qword ptr [rax + 0x50]
    rcx = v21934;

    // 0x1812d7cd1: mov r10, qword ptr [rax + 0x78]
    r10 = v21745;

    // 0x1812d7cd5: mov rcx, qword ptr [rax + 0x170]
    rcx = v22111;

    // 0x1812d7ce4: mov rcx, qword ptr [rbp - 8]
    rcx = v22595;

    // 0x1812d7d1e: mov rdx, r15
    rdx = v22492;

    // 0x1812d7d21: xor rdx, rax
    rdx = v23397;

    // 0x1812d7d28: mov rcx, rdx
    rcx = v23408;

    // 0x1812d7d2f: mov r13, rdx
    r13 = v23408;

    // 0x1812d7d43: add r14, rdi
    r14 = v23224;

    // 0x1812d7d46: mov rax, r13
    rax = v23448;

    // 0x1812d7d6a: sub rbx, r8
    rbx = v23489;

    // 0x1812d7d77: mov r9, r15
    r9 = v22492;

    // 0x1812d7d7a: xor r9, rdi
    r9 = v23505;

    // 0x1812d7d81: mov rcx, r9
    rcx = v23516;

    // 0x1812d7d88: mov rax, r9
    rax = v23516;

    // 0x1812d7d9c: mov rdx, r15
    rdx = v22492;

    // 0x1812d7d9f: xor rdx, r11
    rdx = v23545;

    // 0x1812d7da6: mov rcx, rdx
    rcx = v23556;

    // 0x1812d7dad: mov rsi, rdx
    rsi = v23556;

    // 0x1812d7ddf: mov rdi, r15
    rdi = v22492;

    // 0x1812d7de6: xor rdi, rax
    rdi = v23623;

    // 0x1812d7ded: mov rcx, rdi
    rcx = v23645;

    // 0x1812d7df4: mov r9, rdi
    r9 = v23645;

    // 0x1812d7e15: mov r11, qword ptr [rbp - 0x10]
    r11 = v22591;

    // 0x1812d7e1c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v22526;

    // 0x1812d7e41: xor r15, rdx
    r15 = v23747;

    // 0x1812d7e48: mov rcx, r15
    rcx = v23756;

    // 0x1812d7e4f: mov r9, r15
    r9 = v23756;

    // 0x1812d7e97: mov r15, rdx
    r15 = v23824;

    // 0x1812d7e9a: or r15, qword ptr [rbp - 8]
    r15 = v23714;

    // 0x1812d7ea2: add rax, r10
    rax = v23314;

    // 0x1812d7ea5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v22492;

    // 0x1812d7ea9: sub r10, rdi
    r10 = v23314;

    // 0x1812d7eb0: add r10, rdi
    r10 = v23879;

    // 0x1812d7ebd: xor rdi, r11
    rdi = v23901;

    // 0x1812d7ec4: mov rcx, rdi
    rcx = v23910;

    // 0x1812d7ecb: mov r9, rdi
    r9 = v23910;

    // 0x1812d7edf: mov rcx, r9
    rcx = v23950;

    // 0x1812d7ee5: sub rcx, r8
    rcx = v23959;

    // 0x1812d7ee8: sub rcx, rbx
    rcx = v23967;

    // 0x1812d7ef8: mov r11, qword ptr [rbp - 0x20]
    r11 = v23288;

    // 0x1812d7eff: add r14, r8
    r14 = v23995;

    // 0x1812d7f02: add r14, rbx
    r14 = v24003;

    // 0x1812d7f16: add rcx, rsi
    rcx = v24021;

    // 0x1812d7f19: mov r8, qword ptr [rbp - 0x28]
    r8 = v23071;

    // 0x1812d7f35: mov rdi, qword ptr [rbp - 0x10]
    rdi = v22591;

    // 0x1812d7f3c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v22494;

    // 0x1812d7f40: mov r10, qword ptr [rbp - 0x30]
    r10 = v23316;

    // 0x1812d7f44: sub rsi, r10
    rsi = v24087;

    // 0x1812d7f5b: add rax, r10
    rax = v24089;

    // 0x1812d7fa0: add rsi, rdi
    rsi = v24178;

    // 0x1812d7fc0: sub rsi, rax
    rsi = v24223;

    // 0x1812d7fc8: sub r9, rax
    r9 = v23950;

    // 0x1812d7fcb: sub r9, rsi
    r9 = v24237;

    // 0x1812d7fdf: mov r9, qword ptr [rbp - 0x40]
    r9 = v23301;

    // 0x1812d7fe3: mov rdx, r11
    rdx = v23993;

    // 0x1812d7fe9: add rdx, rax
    rdx = v24271;

    // 0x1812d7fec: add rdx, rsi
    rdx = v24279;

    // 0x1812d7ffc: add rax, rdi
    rax = v24297;

    // 0x1812d8006: or r12, qword ptr [rbp - 0x48]
    r12 = v23196;

    // 0x1812d8014: imul rax, r12
    rax = v24331;

    // 0x1812d8029: imul rdx, r12
    rdx = v24339;

    // 0x1812d802d: mov rsi, rdx
    rsi = v24347;

    // 0x1812d8044: add rax, rdx
    rax = v24367;

    // 0x1812d8057: mov r12, r8
    r12 = v24041;

    // 0x1812d805e: pop rbp
    rbp = v20143;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v24190;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v24305;

    // 0x18039059f: mov rsp, r12
    rsp = v24401;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t351;

    // 0x1803905d6: mov r12, rsp
    r12 = v24433;

    // 0x1812d79f8: mov rbp, rsp
    rbp = v25520;

    // 0x1812d7a13: mov rcx, qword ptr [r12 + 0x198]
    rcx = v25481;

    // 0x1812d7a2e: mov rbx, rsi
    rbx = v25576;

    // 0x1812d7a42: mov rsi, rcx
    rsi = v25557;

    // 0x1812d7a49: mov rcx, rdx
    rcx = v25544;

    // 0x1812d7a6c: mov rax, rsi
    rax = v25600;

    // 0x1812d7a8a: mov rdi, r15
    rdi = v25542;

    // 0x1812d7a8d: xor rdi, rsi
    rdi = v25664;

    // 0x1812d7a94: mov rcx, rdi
    rcx = v25675;

    // 0x1812d7a9b: mov rdx, rdi
    rdx = v25675;

    // 0x1812d7ab2: mov r9, r15
    r9 = v25542;

    // 0x1812d7ab5: xor r9, r8
    r9 = v25711;

    // 0x1812d7abc: mov rcx, r9
    rcx = v25722;

    // 0x1812d7ac3: mov rdi, r9
    rdi = v25722;

    // 0x1812d7ae5: mov r9, r15
    r9 = v25542;

    // 0x1812d7ae8: xor r9, r8
    r9 = v25773;

    // 0x1812d7aef: mov rcx, r9
    rcx = v25784;

    // 0x1812d7af6: mov r10, r9
    r10 = v25784;

    // 0x1812d7b2e: mov r9, r15
    r9 = v25542;

    // 0x1812d7b31: xor r9, r8
    r9 = v25850;

    // 0x1812d7b38: mov rcx, r9
    rcx = v25861;

    // 0x1812d7b3f: mov r10, r9
    r10 = v25861;

    // 0x1812d7b4c: imul r13, rbx
    r13 = v25624;

    // 0x1812d7b78: mov r9, r15
    r9 = v25542;

    // 0x1812d7b7b: xor r9, rdi
    r9 = v25937;

    // 0x1812d7b82: mov rcx, r9
    rcx = v25948;

    // 0x1812d7b89: mov r10, r9
    r10 = v25948;

    // 0x1812d7bc3: mov rbx, rax
    rbx = v25641;

    // 0x1812d7bda: mov r10, r15
    r10 = v25542;

    // 0x1812d7bdd: xor r10, rsi
    r10 = v26057;

    // 0x1812d7be4: mov rcx, r10
    rcx = v26068;

    // 0x1812d7beb: mov r8, r10
    r8 = v26068;

    // 0x1812d7bff: mov r14, r15
    r14 = v25542;

    // 0x1812d7c02: xor r14, r9
    r14 = v26097;

    // 0x1812d7c09: mov rcx, r14
    rcx = v26108;

    // 0x1812d7c10: mov rax, r12
    rax = v25437;

    // 0x1812d7c13: mov r12, r14
    r12 = v26108;

    // 0x1812d7c45: mov r10, r15
    r10 = v25542;

    // 0x1812d7c48: xor r10, r9
    r10 = v26177;

    // 0x1812d7c4f: mov rcx, r10
    rcx = v26188;

    // 0x1812d7c56: mov r14, r10
    r14 = v26188;

    // 0x1812d7c8b: sub r14, rdi
    r14 = v26264;

    // 0x1812d7c8e: imul r14, r9
    r14 = v26266;

    // 0x1812d7ca3: mov rbx, r15
    rbx = v25542;

    // 0x1812d7ca6: xor rbx, r9
    rbx = v26287;

    // 0x1812d7cad: mov rcx, rbx
    rcx = v26298;

    // 0x1812d7cb4: mov r11, rbx
    r11 = v26298;

    // 0x1812d7cc2: mov rcx, qword ptr [rax]
    rcx = v25460;

    // 0x1812d7ce4: mov rcx, qword ptr [rbp - 8]
    rcx = v25645;

    // 0x1812d7d1e: mov rdx, r15
    rdx = v25542;

    // 0x1812d7d21: xor rdx, rax
    rdx = v26447;

    // 0x1812d7d28: mov rcx, rdx
    rcx = v26458;

    // 0x1812d7d2f: mov r13, rdx
    r13 = v26458;

    // 0x1812d7d43: add r14, rdi
    r14 = v26274;

    // 0x1812d7d46: mov rax, r13
    rax = v26498;

    // 0x1812d7d6a: sub rbx, r8
    rbx = v26539;

    // 0x1812d7d77: mov r9, r15
    r9 = v25542;

    // 0x1812d7d7a: xor r9, rdi
    r9 = v26555;

    // 0x1812d7d81: mov rcx, r9
    rcx = v26566;

    // 0x1812d7d88: mov rax, r9
    rax = v26566;

    // 0x1812d7d9c: mov rdx, r15
    rdx = v25542;

    // 0x1812d7d9f: xor rdx, r11
    rdx = v26595;

    // 0x1812d7da6: mov rcx, rdx
    rcx = v26606;

    // 0x1812d7dad: mov rsi, rdx
    rsi = v26606;

    // 0x1812d7ddf: mov rdi, r15
    rdi = v25542;

    // 0x1812d7de6: xor rdi, rax
    rdi = v26673;

    // 0x1812d7ded: mov rcx, rdi
    rcx = v26695;

    // 0x1812d7df4: mov r9, rdi
    r9 = v26695;

    // 0x1812d7e15: mov r11, qword ptr [rbp - 0x10]
    r11 = v25641;

    // 0x1812d7e1c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v25576;

    // 0x1812d7e2a: imul rbx, rcx
    rbx = v26547;

    // 0x1812d7e41: xor r15, rdx
    r15 = v26797;

    // 0x1812d7e48: mov rcx, r15
    rcx = v26806;

    // 0x1812d7e4f: mov r9, r15
    r9 = v26806;

    // 0x1812d7e97: mov r15, rdx
    r15 = v26874;

    // 0x1812d7e9a: or r15, qword ptr [rbp - 8]
    r15 = v26764;

    // 0x1812d7e9e: imul rax, r15
    rax = v26900;

    // 0x1812d7ea5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v25542;

    // 0x1812d7ea9: sub r10, rdi
    r10 = v26364;

    // 0x1812d7eac: imul r10, r15
    r10 = v26931;

    // 0x1812d7eb0: add r10, rdi
    r10 = v26939;

    // 0x1812d7ebd: xor rdi, r11
    rdi = v26951;

    // 0x1812d7ec4: mov rcx, rdi
    rcx = v26960;

    // 0x1812d7ecb: mov r9, rdi
    r9 = v26960;

    // 0x1812d7edf: mov rcx, r9
    rcx = v27000;

    // 0x1812d7ee5: sub rcx, r8
    rcx = v27009;

    // 0x1812d7ef8: mov r11, qword ptr [rbp - 0x20]
    r11 = v26338;

    // 0x1812d7eff: add r14, r8
    r14 = v27045;

    // 0x1812d7f16: add rcx, rsi
    rcx = v27071;

    // 0x1812d7f19: mov r8, qword ptr [rbp - 0x28]
    r8 = v26121;

    // 0x1812d7f35: mov rdi, qword ptr [rbp - 0x10]
    rdi = v25641;

    // 0x1812d7f3c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v25544;

    // 0x1812d7f40: mov r10, qword ptr [rbp - 0x30]
    r10 = v26366;

    // 0x1812d7f44: sub rsi, r10
    rsi = v27137;

    // 0x1812d7f57: imul rax, r15
    rax = v27159;

    // 0x1812d7f5b: add rax, r10
    rax = v27167;

    // 0x1812d7f9c: imul rdi, r15
    rdi = v27218;

    // 0x1812d7fc0: sub rsi, rax
    rsi = v27273;

    // 0x1812d7fc3: imul rsi, qword ptr [rbp - 8]
    rsi = v27275;

    // 0x1812d7fc8: sub r9, rax
    r9 = v27000;

    // 0x1812d7fdf: mov r9, qword ptr [rbp - 0x40]
    r9 = v26351;

    // 0x1812d7fe3: mov rdx, r11
    rdx = v27043;

    // 0x1812d7fe9: add rdx, rax
    rdx = v27321;

    // 0x1812d7ffc: add rax, rdi
    rax = v27347;

    // 0x1812d8006: or r12, qword ptr [rbp - 0x48]
    r12 = v26246;

    // 0x1812d8014: imul rax, r12
    rax = v27381;

    // 0x1812d8029: imul rdx, r12
    rdx = v27389;

    // 0x1812d802d: mov rsi, rdx
    rsi = v27397;

    // 0x1812d803d: imul rdx, r15
    rdx = v27405;

    // 0x1812d8057: mov r12, r8
    r12 = v27091;

    // 0x1812d805e: pop rbp
    rbp = v24411;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v27240;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v27355;

    // 0x18039059f: mov rsp, r12
    rsp = v27451;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t352;
    zmm0 = 0x7fff001fddc0ea15eb457057c0c5;

    // 0x1803905d6: mov r12, rsp
    r12 = v28264;

    // 0x1812d79f8: mov rbp, rsp
    rbp = v28356;

    // 0x1812d79fb: sub rsp, 0x58
    rsp = 0x7fff001fd6d8;

    // 0x1812d79ff: mov r15, qword ptr [r12 + 0x80]
    r15 = 0x5279;

    // 0x1812d7a13: mov rcx, qword ptr [r12 + 0x198]
    rcx = v28317;

    // 0x1812d7a2e: mov rbx, rsi
    rbx = v28412;

    // 0x1812d7a42: mov rsi, rcx
    rsi = v28393;

    // 0x1812d7a49: mov rcx, rdx
    rcx = v28380;

    // 0x1812d7a6c: mov rax, rsi
    rax = v28436;

    // 0x1812d7a8a: mov rdi, r15
    rdi = v28378;

    // 0x1812d7a94: mov rcx, rdi
    rcx = v28511;

    // 0x1812d7a9b: mov rdx, rdi
    rdx = v28511;

    // 0x1812d7ab2: mov r9, r15
    r9 = v28378;

    // 0x1812d7abc: mov rcx, r9
    rcx = v28558;

    // 0x1812d7ac3: mov rdi, r9
    rdi = v28558;

    // 0x1812d7ae5: mov r9, r15
    r9 = v28378;

    // 0x1812d7aef: mov rcx, r9
    rcx = v28620;

    // 0x1812d7af6: mov r10, r9
    r10 = v28620;

    // 0x1812d7b2e: mov r9, r15
    r9 = v28378;

    // 0x1812d7b38: mov rcx, r9
    rcx = v28697;

    // 0x1812d7b3f: mov r10, r9
    r10 = v28697;

    // 0x1812d7b46: shr r10, cl
    r10 = v28712;

    // 0x1812d7b4c: imul r13, rbx
    r13 = 0x0;

    // 0x1812d7b78: mov r9, r15
    r9 = v28378;

    // 0x1812d7b82: mov rcx, r9
    rcx = v28784;

    // 0x1812d7b89: mov r10, r9
    r10 = v28784;

    // 0x1812d7bb3: imul rdi, rsi
    rdi = 0x0;

    // 0x1812d7bc3: mov rbx, rax
    rbx = v28477;

    // 0x1812d7bcd: seta dl
    rdx = 0x0;

    // 0x1812d7bda: mov r10, r15
    r10 = v28378;

    // 0x1812d7be4: mov rcx, r10
    rcx = v28904;

    // 0x1812d7beb: mov r8, r10
    r8 = v28904;

    // 0x1812d7bff: mov r14, r15
    r14 = v28378;

    // 0x1812d7c09: mov rcx, r14
    rcx = v28944;

    // 0x1812d7c10: mov rax, r12
    rax = v28273;

    // 0x1812d7c13: mov r12, r14
    r12 = v28944;

    // 0x1812d7c20: imul r8, rsi
    r8 = 0xa4b674adf78be38e;

    // 0x1812d7c2b: xor r12, r8
    r12 = 0x3fdc42c8a0e78d0;

    // 0x1812d7c45: mov r10, r15
    r10 = v28378;

    // 0x1812d7c4f: mov rcx, r10
    rcx = v29024;

    // 0x1812d7c56: mov r14, r10
    r14 = v29024;

    // 0x1812d7c8b: sub r14, rdi
    r14 = v29100;

    // 0x1812d7c8e: imul r14, r9
    r14 = 0x0;

    // 0x1812d7c95: sete sil
    rsi = 0x9eea520030b81100;

    // 0x1812d7c99: movabs r9, 0xdbb8d5319bae372d
    r9 = 0xdbb8d5319bae372d;

    // 0x1812d7ca3: mov rbx, r15
    rbx = v28378;

    // 0x1812d7ca9: imul rbx, r9
    rbx = 0xdd55d3219084dbc4;

    // 0x1812d7cad: mov rcx, rbx
    rcx = v29134;

    // 0x1812d7cb4: mov r11, rbx
    r11 = v29134;

    // 0x1812d7cbb: shr r11, cl
    r11 = 0x6eaae;

    // 0x1812d7cc2: mov rcx, qword ptr [rax]
    rcx = v28296;

    // 0x1812d7cd1: mov r10, qword ptr [rax + 0x78]
    r10 = 0x92d4c4a5ae0a7946;

    // 0x1812d7ce0: lea rax, [rbp - 0x58]
    rax = 0x7fff001fd6d8;

    // 0x1812d7ce4: mov rcx, qword ptr [rbp - 8]
    rcx = v28481;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t360;
    *(uint8_t*)0x7fff001fee7e = t361;
    *(uint8_t*)0x7fff001fee7d = t362;
    *(uint8_t*)0x7fff001fee7c = t363;
    *(uint8_t*)0x7fff001fee7b = t364;
    *(uint8_t*)0x7fff001fee7a = t365;
    *(uint8_t*)0x7fff001fee79 = t366;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t374;
    *(uint8_t*)0x7fff001feebe = t375;
    *(uint8_t*)0x7fff001feebd = t376;
    *(uint8_t*)0x7fff001feebc = t377;
    *(uint8_t*)0x7fff001feebb = t378;
    *(uint8_t*)0x7fff001feeba = t379;
    *(uint8_t*)0x7fff001feeb9 = t380;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t381;
    *(uint8_t*)0x7fff001feec6 = t382;
    *(uint8_t*)0x7fff001feec5 = t383;
    *(uint8_t*)0x7fff001feec4 = t384;
    *(uint8_t*)0x7fff001feec3 = t385;
    *(uint8_t*)0x7fff001feec2 = t386;
    *(uint8_t*)0x7fff001feec1 = t387;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t388;
    *(uint8_t*)0x7fff001feee6 = t389;
    *(uint8_t*)0x7fff001feee5 = t390;
    *(uint8_t*)0x7fff001feee4 = t391;
    *(uint8_t*)0x7fff001feee3 = t392;
    *(uint8_t*)0x7fff001feee2 = t393;
    *(uint8_t*)0x7fff001feee1 = t394;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t395;
    *(uint8_t*)0x7fff001feefe = t396;
    *(uint8_t*)0x7fff001feefd = t397;
    *(uint8_t*)0x7fff001feefc = t398;
    *(uint8_t*)0x7fff001feefb = t399;
    *(uint8_t*)0x7fff001feefa = t400;
    *(uint8_t*)0x7fff001feef9 = t401;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t402;
    *(uint8_t*)0x7fff001fef0e = t403;
    *(uint8_t*)0x7fff001fef0d = t404;
    *(uint8_t*)0x7fff001fef0c = t405;
    *(uint8_t*)0x7fff001fef0b = t406;
    *(uint8_t*)0x7fff001fef0a = t407;
    *(uint8_t*)0x7fff001fef09 = t408;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t409;
    *(uint8_t*)0x7fff001fef36 = t410;
    *(uint8_t*)0x7fff001fef35 = t411;
    *(uint8_t*)0x7fff001fef34 = t412;
    *(uint8_t*)0x7fff001fef33 = t413;
    *(uint8_t*)0x7fff001fef32 = t414;
    *(uint8_t*)0x7fff001fef31 = t415;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t416;
    *(uint8_t*)0x7fff001fef66 = t417;
    *(uint8_t*)0x7fff001fef65 = t418;
    *(uint8_t*)0x7fff001fef64 = t419;
    *(uint8_t*)0x7fff001fef63 = t420;
    *(uint8_t*)0x7fff001fef62 = t421;
    *(uint8_t*)0x7fff001fef61 = t422;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t423;
    *(uint8_t*)0x7fff001fef7e = t424;
    *(uint8_t*)0x7fff001fef7d = t425;
    *(uint8_t*)0x7fff001fef7c = t426;
    *(uint8_t*)0x7fff001fef7b = t427;
    *(uint8_t*)0x7fff001fef7a = t428;
    *(uint8_t*)0x7fff001fef79 = t429;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t430;
    *(uint8_t*)0x7fff001fefbe = t431;
    *(uint8_t*)0x7fff001fefbd = t432;
    *(uint8_t*)0x7fff001fefbc = t433;
    *(uint8_t*)0x7fff001fefbb = t434;
    *(uint8_t*)0x7fff001fefba = t435;
    *(uint8_t*)0x7fff001fefb9 = t436;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f1b91: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c202bd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c202ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807723e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t430;
    *(uint8_t*)0x7fff001fee36 = t431;
    *(uint8_t*)0x7fff001fee35 = t432;
    *(uint8_t*)0x7fff001fee34 = t433;
    *(uint8_t*)0x7fff001fee33 = t434;
    *(uint8_t*)0x7fff001fee32 = t435;
    *(uint8_t*)0x7fff001fee31 = t436;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807723f0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1807723fc: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t437;
    *(uint8_t*)0x7fff001fed9e = t438;
    *(uint8_t*)0x7fff001fed9d = t439;
    *(uint8_t*)0x7fff001fed9c = t440;
    *(uint8_t*)0x7fff001fed9b = t441;
    *(uint8_t*)0x7fff001fed9a = t442;
    *(uint8_t*)0x7fff001fed99 = t443;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x180772408: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x180772433: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf41160021754d7f;

    // 0x180772446: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf41160021754d80;

    // 0x18077247c: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v2917;

    // 0x18077248d: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v2879;

    // 0x180772498: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t451;
    *(uint8_t*)0x7fff001fed56 = t452;
    *(uint8_t*)0x7fff001fed55 = t453;
    *(uint8_t*)0x7fff001fed54 = t454;
    *(uint8_t*)0x7fff001fed53 = t455;
    *(uint8_t*)0x7fff001fed52 = t456;
    *(uint8_t*)0x7fff001fed51 = t457;
    *(uint64_t*)0x7fff001fed50 = v2961;

    // 0x1807724a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t458;
    *(uint8_t*)0x7fff001fed5e = t459;
    *(uint8_t*)0x7fff001fed5d = t460;
    *(uint8_t*)0x7fff001fed5c = t461;
    *(uint8_t*)0x7fff001fed5b = t462;
    *(uint8_t*)0x7fff001fed5a = t463;
    *(uint8_t*)0x7fff001fed59 = t464;
    *(uint64_t*)0x7fff001fed58 = v2974;

    // 0x1807724b4: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t465;
    *(uint8_t*)0x7fff001fedae = t466;
    *(uint8_t*)0x7fff001fedad = t467;
    *(uint8_t*)0x7fff001fedac = t468;
    *(uint8_t*)0x7fff001fedab = t469;
    *(uint8_t*)0x7fff001fedaa = t470;
    *(uint8_t*)0x7fff001feda9 = t471;
    *(uint64_t*)0x7fff001feda8 = v2987;

    // 0x1807724c2: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t472;
    *(uint8_t*)0x7fff001fed8e = t473;
    *(uint8_t*)0x7fff001fed8d = t474;
    *(uint8_t*)0x7fff001fed8c = t475;
    *(uint8_t*)0x7fff001fed8b = t476;
    *(uint8_t*)0x7fff001fed8a = t477;
    *(uint8_t*)0x7fff001fed89 = t478;
    *(uint64_t*)0x7fff001fed88 = v3000;

    // 0x1807724d0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t479;
    *(uint8_t*)0x7fff001fedd6 = t480;
    *(uint8_t*)0x7fff001fedd5 = t481;
    *(uint8_t*)0x7fff001fedd4 = t482;
    *(uint8_t*)0x7fff001fedd3 = t483;
    *(uint8_t*)0x7fff001fedd2 = t484;
    *(uint8_t*)0x7fff001fedd1 = t485;
    *(uint64_t*)0x7fff001fedd0 = v3013;

    // 0x1807724db: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v3026;

    // 0x1807724e9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t493;
    *(uint8_t*)0x7fff001fedee = t494;
    *(uint8_t*)0x7fff001feded = t495;
    *(uint8_t*)0x7fff001fedec = t496;
    *(uint8_t*)0x7fff001fedeb = t497;
    *(uint8_t*)0x7fff001fedea = t498;
    *(uint8_t*)0x7fff001fede9 = t499;
    *(uint64_t*)0x7fff001fede8 = v3039;

    // 0x1807724f4: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x180772505: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001fed3f = t465;
    *(uint8_t*)0x7fff001fed3e = t466;
    *(uint8_t*)0x7fff001fed3d = t467;
    *(uint8_t*)0x7fff001fed3c = t468;
    *(uint8_t*)0x7fff001fed3b = t469;
    *(uint8_t*)0x7fff001fed3a = t470;
    *(uint8_t*)0x7fff001fed39 = t471;
    *(uint64_t*)0x7fff001fed38 = v2987;

    // 0x18077253d: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001fed3f = t472;
    *(uint8_t*)0x7fff001fed3e = t473;
    *(uint8_t*)0x7fff001fed3d = t474;
    *(uint8_t*)0x7fff001fed3c = t475;
    *(uint8_t*)0x7fff001fed3b = t476;
    *(uint8_t*)0x7fff001fed3a = t477;
    *(uint8_t*)0x7fff001fed39 = t478;
    *(uint64_t*)0x7fff001fed38 = v3000;

    // 0x180772578: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fed3f = t493;
    *(uint8_t*)0x7fff001fed3e = t494;
    *(uint8_t*)0x7fff001fed3d = t495;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint8_t*)0x7fff001fed3b = t497;
    *(uint8_t*)0x7fff001fed3a = t498;
    *(uint8_t*)0x7fff001fed39 = t499;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x1807725b0: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001fed3f = t437;
    *(uint8_t*)0x7fff001fed3e = t438;
    *(uint8_t*)0x7fff001fed3d = t439;
    *(uint8_t*)0x7fff001fed3c = t440;
    *(uint8_t*)0x7fff001fed3b = t441;
    *(uint8_t*)0x7fff001fed3a = t442;
    *(uint8_t*)0x7fff001fed39 = t443;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1807725c4: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x1807725dc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2877;

    // 0x1807725f0: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fed3f = t486;
    *(uint8_t*)0x7fff001fed3e = t487;
    *(uint8_t*)0x7fff001fed3d = t488;
    *(uint8_t*)0x7fff001fed3c = t489;
    *(uint8_t*)0x7fff001fed3b = t490;
    *(uint8_t*)0x7fff001fed3a = t491;
    *(uint8_t*)0x7fff001fed39 = t492;
    *(uint64_t*)0x7fff001fed38 = v3026;

    // 0x180772645: mov qword ptr [r10 + r9], r11
    *(uint64_t*)0x7fff001fed38 = v3392;

    // 0x18077267d: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xff7ee60d764bdab1;

    // 0x18077268f: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xff7ee60d764bdab2;

    // 0x1807726d3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3505;

    // 0x1807726e3: cmp r8, r13
    *(bytes<0>*)<sym> = 0xa1e5c24852da7140;

    // 0x1807726f9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3594;

    // 0x18077270d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3181;

    // 0x180772735: mov qword ptr [r9 + r10], rcx
    *(uint64_t*)0x7fff001fed38 = v3701;

    // 0x180772784: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3522;

    // 0x180772884: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t500;
    *(uint8_t*)0x7fff001fed4e = t501;
    *(uint8_t*)0x7fff001fed4d = t502;
    *(uint8_t*)0x7fff001fed4c = t503;
    *(uint8_t*)0x7fff001fed4b = t504;
    *(uint8_t*)0x7fff001fed4a = t505;
    *(uint8_t*)0x7fff001fed49 = t506;
    *(uint64_t*)0x7fff001fed48 = v4092;

    // 0x18077289b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t507;
    *(uint8_t*)0x7fff001fecf6 = t508;
    *(uint8_t*)0x7fff001fecf5 = t509;
    *(uint8_t*)0x7fff001fecf4 = t510;
    *(uint8_t*)0x7fff001fecf3 = t511;
    *(uint8_t*)0x7fff001fecf2 = t512;
    *(uint8_t*)0x7fff001fecf1 = t513;
    *(uint64_t*)0x7fff001fecf0 = v4128;

    // 0x1807728a6: mov dword ptr [rbp - 0x78], r8d
    *(uint32_t*)0x7fff001fedb8 = t514;

    // 0x1807728da: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4195;

    // 0x1807728fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t515;
    *(uint8_t*)0x7fff001fecfe = t516;
    *(uint8_t*)0x7fff001fecfd = t517;
    *(uint8_t*)0x7fff001fecfc = t518;
    *(uint8_t*)0x7fff001fecfb = t519;
    *(uint8_t*)0x7fff001fecfa = t520;
    *(uint8_t*)0x7fff001fecf9 = t521;
    *(uint64_t*)0x7fff001fecf8 = v4235;

    // 0x180772904: mov r13d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x180772907: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = t522;

    // 0x180772947: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4309;

    // 0x1807729cd: mov r14d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1807729d0: and r14d, r13d
    *(bytes<0>*)<sym> = t523;

    // 0x1807729d8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t524;
    *(uint8_t*)0x7fff001fed06 = t525;
    *(uint8_t*)0x7fff001fed05 = t526;
    *(uint8_t*)0x7fff001fed04 = t527;
    *(uint8_t*)0x7fff001fed03 = t528;
    *(uint8_t*)0x7fff001fed02 = t529;
    *(uint8_t*)0x7fff001fed01 = t530;
    *(uint64_t*)0x7fff001fed00 = v4487;

    // 0x1807729e2: mov r8d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1807729e5: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed78 = t532;
    *(uint32_t*)0x7fff001fed78 = t531;

    // 0x180772a1e: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4559;

    // 0x180772a3c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t533;
    *(uint8_t*)0x7fff001fed0e = t534;
    *(uint8_t*)0x7fff001fed0d = t535;
    *(uint8_t*)0x7fff001fed0c = t536;
    *(uint8_t*)0x7fff001fed0b = t537;
    *(uint8_t*)0x7fff001fed0a = t538;
    *(uint8_t*)0x7fff001fed09 = t539;
    *(uint64_t*)0x7fff001fed08 = v4592;

    // 0x180772a4b: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7c = t540;
    *(uint32_t*)0x7fff001fed7c = t541;

    // 0x180772a54: and r12d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x180772a57: or r12d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x180772aaf: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t544;
    *(uint8_t*)0x7fff001fed96 = t545;
    *(uint8_t*)0x7fff001fed95 = t546;
    *(uint8_t*)0x7fff001fed94 = t547;
    *(uint8_t*)0x7fff001fed93 = t548;
    *(uint8_t*)0x7fff001fed92 = t549;
    *(uint8_t*)0x7fff001fed91 = t550;
    *(uint64_t*)0x7fff001fed90 = v4720;

    // 0x180772af7: cmp rax, 8
    *(bytes<0>*)<sym> = t551;

    // 0x180772afb: adc r10d, 0
    *(bytes<0>*)<sym> = t552;

    // 0x180772b10: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t553;
    *(uint8_t*)0x7fff001fee06 = t554;
    *(uint8_t*)0x7fff001fee05 = t555;
    *(uint8_t*)0x7fff001fee04 = t556;
    *(uint8_t*)0x7fff001fee03 = t557;
    *(uint8_t*)0x7fff001fee02 = t558;
    *(uint8_t*)0x7fff001fee01 = t559;
    *(uint64_t*)0x7fff001fee00 = v4856;

    // 0x180772b9b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5019;

    // 0x180772ba5: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v4801;

    // 0x180772bb7: cmp rdx, rax
    *(bytes<0>*)<sym> = v5061;

    // 0x180772bbd: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180772cb1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb12732fa4a2d82b2;

    // 0x180772cd6: mov qword ptr [rdx + rax], r15
    *(uint64_t*)0x7fff001fed38 = v4801;

    // 0x180772d45: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v5580;

    // 0x180772e1c: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0x3;

    // 0x180772e2c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v4632;

    // 0x180772e3a: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t567;
    *(uint8_t*)0x7fff001fedc6 = t568;
    *(uint8_t*)0x7fff001fedc5 = t569;
    *(uint8_t*)0x7fff001fedc4 = t570;
    *(uint8_t*)0x7fff001fedc3 = t571;
    *(uint8_t*)0x7fff001fedc2 = t572;
    *(uint8_t*)0x7fff001fedc1 = t573;
    *(uint64_t*)0x7fff001fedc0 = v5859;

    // 0x180772e47: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5878;

    // 0x180772e77: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v5916;

    // 0x180772e86: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t581;
    *(uint8_t*)0x7fff001fee2f = t581;

    // 0x180772e8a: and eax, r14d
    *(bytes<0>*)<sym> = t582;

    // 0x180772e90: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t583;
    *(uint8_t*)0x7fff001fee06 = t584;
    *(uint8_t*)0x7fff001fee05 = t585;
    *(uint8_t*)0x7fff001fee04 = t586;
    *(uint8_t*)0x7fff001fee03 = t587;
    *(uint8_t*)0x7fff001fee02 = t588;
    *(uint8_t*)0x7fff001fee01 = t589;
    *(uint64_t*)0x7fff001fee00 = v5949;

    // 0x180772ef2: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t590;
    *(uint8_t*)0x7fff001fed1e = t591;
    *(uint8_t*)0x7fff001fed1d = t592;
    *(uint8_t*)0x7fff001fed1c = t593;
    *(uint8_t*)0x7fff001fed1b = t594;
    *(uint8_t*)0x7fff001fed1a = t595;
    *(uint8_t*)0x7fff001fed19 = t596;
    *(uint64_t*)0x7fff001fed18 = v6064;

    // 0x180772fac: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v6286;

    // 0x180772ffc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x828f8f3ebb8936ac;

    // 0x18077302d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6438;

    // 0x18077303b: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6467;

    // 0x180773169: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6819;

    // 0x1807731d1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t597;
    *(uint8_t*)0x7fff001fedf6 = t598;
    *(uint8_t*)0x7fff001fedf5 = t599;
    *(uint8_t*)0x7fff001fedf4 = t600;
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint64_t*)0x7fff001fedf0 = v6929;

    // 0x180773201: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v6854;

    // 0x18077320f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t604;
    *(uint8_t*)0x7fff001fedc6 = t605;
    *(uint8_t*)0x7fff001fedc5 = t606;
    *(uint8_t*)0x7fff001fedc4 = t607;
    *(uint8_t*)0x7fff001fedc3 = t608;
    *(uint8_t*)0x7fff001fedc2 = t609;
    *(uint8_t*)0x7fff001fedc1 = t610;
    *(uint64_t*)0x7fff001fedc0 = v7046;

    // 0x18077326c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t611;
    *(uint8_t*)0x7fff001fed9e = t612;
    *(uint8_t*)0x7fff001fed9d = t613;
    *(uint8_t*)0x7fff001fed9c = t614;
    *(uint8_t*)0x7fff001fed9b = t615;
    *(uint8_t*)0x7fff001fed9a = t616;
    *(uint8_t*)0x7fff001fed99 = t617;
    *(uint64_t*)0x7fff001fed98 = v7173;

    // 0x180773286: movzx eax, bl
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x18077328c: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t522;

    // 0x180773295: mov esi, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t541;

    // 0x1807732a2: mov eax, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1807732aa: mov r9d, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1807732ad: mov edx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1807732cf: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t622;
    *(uint8_t*)0x7fff001fedde = t623;
    *(uint8_t*)0x7fff001feddd = t624;
    *(uint8_t*)0x7fff001feddc = t625;
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint64_t*)0x7fff001fedd8 = v7318;

    // 0x1807732d3: cmp r9b, sil
    *(bytes<0>*)<sym> = t629;

    // 0x1807732d9: cmp sil, dl
    *(bytes<0>*)<sym> = t630;

    // 0x1807732fa: movzx edx, dl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x18077337c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t633;
    *(uint8_t*)0x7fff001fedbe = t634;
    *(uint8_t*)0x7fff001fedbd = t635;
    *(uint8_t*)0x7fff001fedbc = t636;
    *(uint8_t*)0x7fff001fedbb = t637;
    *(uint8_t*)0x7fff001fedba = t638;
    *(uint8_t*)0x7fff001fedb9 = t639;
    *(uint64_t*)0x7fff001fedb8 = v7573;

    // 0x18077339b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v7610;

    // 0x1807733d3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t647;
    *(uint8_t*)0x7fff001fed8e = t648;
    *(uint8_t*)0x7fff001fed8d = t649;
    *(uint8_t*)0x7fff001fed8c = t650;
    *(uint8_t*)0x7fff001fed8b = t651;
    *(uint8_t*)0x7fff001fed8a = t652;
    *(uint8_t*)0x7fff001fed89 = t653;
    *(uint64_t*)0x7fff001fed88 = v7697;

    // 0x18077342d: and edx, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x180773433: or edx, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x18077347e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v7886;

    // 0x180773497: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t663;
    *(uint8_t*)0x7fff001fedd6 = t664;
    *(uint8_t*)0x7fff001fedd5 = t665;
    *(uint8_t*)0x7fff001fedd4 = t666;
    *(uint8_t*)0x7fff001fedd3 = t667;
    *(uint8_t*)0x7fff001fedd2 = t668;
    *(uint8_t*)0x7fff001fedd1 = t669;
    *(uint64_t*)0x7fff001fedd0 = v7921;

    // 0x1807734c7: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v7162;

    // 0x1807734ce: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t670;
    *(uint8_t*)0x7fff001fed86 = t671;
    *(uint8_t*)0x7fff001fed85 = t672;
    *(uint8_t*)0x7fff001fed84 = t673;
    *(uint8_t*)0x7fff001fed83 = t674;
    *(uint8_t*)0x7fff001fed82 = t675;
    *(uint8_t*)0x7fff001fed81 = t676;
    *(uint64_t*)0x7fff001fed80 = v8017;

    // 0x180773502: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v7125;

    // 0x180773513: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t677;
    *(uint8_t*)0x7fff001fed96 = t678;
    *(uint8_t*)0x7fff001fed95 = t679;
    *(uint8_t*)0x7fff001fed94 = t680;
    *(uint8_t*)0x7fff001fed93 = t681;
    *(uint8_t*)0x7fff001fed92 = t682;
    *(uint8_t*)0x7fff001fed91 = t683;
    *(uint64_t*)0x7fff001fed90 = v8115;

    // 0x180773580: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t684;
    *(uint8_t*)0x7fff001fee26 = t685;
    *(uint8_t*)0x7fff001fee25 = t686;
    *(uint8_t*)0x7fff001fee24 = t687;
    *(uint8_t*)0x7fff001fee23 = t688;
    *(uint8_t*)0x7fff001fee22 = t689;
    *(uint8_t*)0x7fff001fee21 = t690;
    *(uint64_t*)0x7fff001fee20 = v8221;

    // 0x1807735c2: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807735cf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807735fe: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180773605: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180773617: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18077367f: mov dword ptr [rcx + r8], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x3;
    *(uint32_t*)0x7fff001ff020 = 0x3;

    // 0x18077374e: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t691;
    *(uint8_t*)0x7fff001fee46 = t692;
    *(uint8_t*)0x7fff001fee45 = t693;
    *(uint8_t*)0x7fff001fee44 = t694;
    *(uint8_t*)0x7fff001fee43 = t695;
    *(uint8_t*)0x7fff001fee42 = t696;
    *(uint8_t*)0x7fff001fee41 = t697;
    *(uint64_t*)0x7fff001fee40 = v8858;

    // 0x180773758: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t698;
    *(uint8_t*)0x7fff001fee4e = t699;
    *(uint8_t*)0x7fff001fee4d = t700;
    *(uint8_t*)0x7fff001fee4c = t701;
    *(uint8_t*)0x7fff001fee4b = t702;
    *(uint8_t*)0x7fff001fee4a = t703;
    *(uint8_t*)0x7fff001fee49 = t704;
    *(uint64_t*)0x7fff001fee48 = v8871;

    // 0x180773760: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t705;
    *(uint8_t*)0x7fff001fee7e = t706;
    *(uint8_t*)0x7fff001fee7d = t707;
    *(uint8_t*)0x7fff001fee7c = t708;
    *(uint8_t*)0x7fff001fee7b = t709;
    *(uint8_t*)0x7fff001fee7a = t710;
    *(uint8_t*)0x7fff001fee79 = t711;
    *(uint64_t*)0x7fff001fee78 = v8884;

    // 0x180773768: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t712;
    *(uint8_t*)0x7fff001feebe = t713;
    *(uint8_t*)0x7fff001feebd = t714;
    *(uint8_t*)0x7fff001feebc = t715;
    *(uint8_t*)0x7fff001feebb = t716;
    *(uint8_t*)0x7fff001feeba = t717;
    *(uint8_t*)0x7fff001feeb9 = t718;
    *(uint64_t*)0x7fff001feeb8 = v8897;

    // 0x180773773: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t719;
    *(uint8_t*)0x7fff001feec6 = t720;
    *(uint8_t*)0x7fff001feec5 = t721;
    *(uint8_t*)0x7fff001feec4 = t722;
    *(uint8_t*)0x7fff001feec3 = t723;
    *(uint8_t*)0x7fff001feec2 = t724;
    *(uint8_t*)0x7fff001feec1 = t725;
    *(uint64_t*)0x7fff001feec0 = v8910;

    // 0x180773781: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t726;
    *(uint8_t*)0x7fff001feefe = t727;
    *(uint8_t*)0x7fff001feefd = t728;
    *(uint8_t*)0x7fff001feefc = t729;
    *(uint8_t*)0x7fff001feefb = t730;
    *(uint8_t*)0x7fff001feefa = t731;
    *(uint8_t*)0x7fff001feef9 = t732;
    *(uint64_t*)0x7fff001feef8 = v8923;

    // 0x18077378c: mov qword ptr [r14 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t733;
    *(uint8_t*)0x7fff001fef06 = t734;
    *(uint8_t*)0x7fff001fef05 = t735;
    *(uint8_t*)0x7fff001fef04 = t736;
    *(uint8_t*)0x7fff001fef03 = t737;
    *(uint8_t*)0x7fff001fef02 = t738;
    *(uint8_t*)0x7fff001fef01 = t739;
    *(uint64_t*)0x7fff001fef00 = v8936;

    // 0x180773797: mov qword ptr [r14 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t740;
    *(uint8_t*)0x7fff001fef0e = t741;
    *(uint8_t*)0x7fff001fef0d = t742;
    *(uint8_t*)0x7fff001fef0c = t743;
    *(uint8_t*)0x7fff001fef0b = t744;
    *(uint8_t*)0x7fff001fef0a = t745;
    *(uint8_t*)0x7fff001fef09 = t746;
    *(uint64_t*)0x7fff001fef08 = v8949;

    // 0x1807737a5: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t747;
    *(uint8_t*)0x7fff001fef36 = t748;
    *(uint8_t*)0x7fff001fef35 = t749;
    *(uint8_t*)0x7fff001fef34 = t750;
    *(uint8_t*)0x7fff001fef33 = t751;
    *(uint8_t*)0x7fff001fef32 = t752;
    *(uint8_t*)0x7fff001fef31 = t753;
    *(uint64_t*)0x7fff001fef30 = v8962;

    // 0x1807737b3: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t754;
    *(uint8_t*)0x7fff001fef66 = t755;
    *(uint8_t*)0x7fff001fef65 = t756;
    *(uint8_t*)0x7fff001fef64 = t757;
    *(uint8_t*)0x7fff001fef63 = t758;
    *(uint8_t*)0x7fff001fef62 = t759;
    *(uint8_t*)0x7fff001fef61 = t760;
    *(uint64_t*)0x7fff001fef60 = v8975;

    // 0x180773805: mov qword ptr [r14 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t761;
    *(uint8_t*)0x7fff001fefb6 = t762;
    *(uint8_t*)0x7fff001fefb5 = t763;
    *(uint8_t*)0x7fff001fefb4 = t764;
    *(uint8_t*)0x7fff001fefb3 = t765;
    *(uint8_t*)0x7fff001fefb2 = t766;
    *(uint8_t*)0x7fff001fefb1 = t767;
    *(uint64_t*)0x7fff001fefb0 = v9066;

    // 0x180773886: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t768;
    *(uint8_t*)0x7fff001fefde = t769;
    *(uint8_t*)0x7fff001fefdd = t770;
    *(uint8_t*)0x7fff001fefdc = t771;
    *(uint8_t*)0x7fff001fefdb = t772;
    *(uint8_t*)0x7fff001fefda = t773;
    *(uint8_t*)0x7fff001fefd9 = t774;
    *(uint64_t*)0x7fff001fefd8 = v9209;

    // 0x1807738a8: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9239;

    // 0x1807738e2: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9294;

    // 0x1803f06fa: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803f06ff;

    // 0x1803f0707: call 0x180233960
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803f070c;

    // 0x180233960: push rbp
    *(uint8_t*)0x7fff001feff7 = t775;
    *(uint8_t*)0x7fff001feff6 = t776;
    *(uint8_t*)0x7fff001feff5 = t777;
    *(uint8_t*)0x7fff001feff4 = t778;
    *(uint8_t*)0x7fff001feff3 = t779;
    *(uint8_t*)0x7fff001feff2 = t780;
    *(uint8_t*)0x7fff001feff1 = t781;
    *(uint64_t*)0x7fff001feff0 = v9549;

    // 0x180233962: push rbx
    *(uint8_t*)0x7fff001fefef = t782;
    *(uint8_t*)0x7fff001fefee = t783;
    *(uint8_t*)0x7fff001fefed = t784;
    *(uint8_t*)0x7fff001fefec = t785;
    *(uint8_t*)0x7fff001fefeb = t786;
    *(uint8_t*)0x7fff001fefea = t787;
    *(uint8_t*)0x7fff001fefe9 = t788;
    *(uint64_t*)0x7fff001fefe8 = v9527;

    // 0x180233963: push rsi
    *(uint8_t*)0x7fff001fefe7 = t789;
    *(uint8_t*)0x7fff001fefe6 = t790;
    *(uint8_t*)0x7fff001fefe5 = t791;
    *(uint8_t*)0x7fff001fefe4 = t792;
    *(uint8_t*)0x7fff001fefe3 = t793;
    *(uint8_t*)0x7fff001fefe2 = t794;
    *(uint8_t*)0x7fff001fefe1 = t795;
    *(uint64_t*)0x7fff001fefe0 = v9535;

    // 0x180233964: push rdi
    *(uint8_t*)0x7fff001fefdf = t796;
    *(uint8_t*)0x7fff001fefde = t797;
    *(uint8_t*)0x7fff001fefdd = t798;
    *(uint8_t*)0x7fff001fefdc = t799;
    *(uint8_t*)0x7fff001fefdb = t800;
    *(uint8_t*)0x7fff001fefda = t801;
    *(uint8_t*)0x7fff001fefd9 = t802;
    *(uint64_t*)0x7fff001fefd8 = v9493;

    // 0x180233965: push r12
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v9529;

    // 0x180233967: push r13
    *(uint8_t*)0x7fff001fefcf = t803;
    *(uint8_t*)0x7fff001fefce = t804;
    *(uint8_t*)0x7fff001fefcd = t805;
    *(uint8_t*)0x7fff001fefcc = t806;
    *(uint8_t*)0x7fff001fefcb = t807;
    *(uint8_t*)0x7fff001fefca = t808;
    *(uint8_t*)0x7fff001fefc9 = t809;
    *(uint64_t*)0x7fff001fefc8 = v9539;

    // 0x180233969: push r14
    *(uint8_t*)0x7fff001fefc7 = t810;
    *(uint8_t*)0x7fff001fefc6 = t811;
    *(uint8_t*)0x7fff001fefc5 = t812;
    *(uint8_t*)0x7fff001fefc4 = t813;
    *(uint8_t*)0x7fff001fefc3 = t814;
    *(uint8_t*)0x7fff001fefc2 = t815;
    *(uint8_t*)0x7fff001fefc1 = t816;
    *(uint64_t*)0x7fff001fefc0 = v9519;

    // 0x18023396b: push r15
    *(uint8_t*)0x7fff001fefbf = t817;
    *(uint8_t*)0x7fff001fefbe = t818;
    *(uint8_t*)0x7fff001fefbd = t819;
    *(uint8_t*)0x7fff001fefbc = t820;
    *(uint8_t*)0x7fff001fefbb = t821;
    *(uint8_t*)0x7fff001fefba = t822;
    *(uint8_t*)0x7fff001fefb9 = t823;
    *(uint64_t*)0x7fff001fefb8 = v9515;

    // 0x18023397a: call 0x18022b500
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0x23;
    *(uint8_t*)0x7fff001fefb1 = 0x39;
    *(uint64_t*)0x7fff001fefb0 = 0x18023397f;

    // 0x18022b504: mov qword ptr [rsp], r10
    *(uint64_t*)0x7fff001fefa0 = v9553;

    // 0x18022b508: mov qword ptr [rsp + 8], r11
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9511;

    // 0x18022b525: cmp r10, r11
    *(bytes<0>*)<sym> = v9730;

    // 0x18023398c: mov qword ptr [rbp + 0x1440], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x54;
    *(uint8_t*)0x7fff001fefa4 = 0x66;
    *(uint8_t*)0x7fff001fefa3 = 0x2d;
    *(uint8_t*)0x7fff001fefa2 = 0xc0;
    *(uint8_t*)0x7fff001fefa1 = 0x78;
    *(uint64_t*)0x7fff001fefa0 = v9767;

    // 0x1802339a0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fdb07 = 0x0;
    *(uint8_t*)0x7fff001fdb06 = 0x0;
    *(uint8_t*)0x7fff001fdb05 = 0x0;
    *(uint8_t*)0x7fff001fdb04 = 0x0;
    *(uint8_t*)0x7fff001fdb03 = 0x0;
    *(uint8_t*)0x7fff001fdb02 = 0x0;
    *(uint8_t*)0x7fff001fdb01 = 0x0;
    *(uint64_t*)0x7fff001fdb00 = v9791;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x365;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x354;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff80374;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x2f0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x270;
    *(bytes<0>*)<sym> = 0x1f0;
    *(bytes<0>*)<sym> = 0x170;
    *(bytes<0>*)<sym> = 0xf0;
    *(bytes<0>*)<sym> = 0x70;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fddbf = 0x0;
    *(uint8_t*)0x7fff001fddbe = 0x0;
    *(uint8_t*)0x7fff001fddbd = 0x0;
    *(uint8_t*)0x7fff001fddbc = 0x0;
    *(uint8_t*)0x7fff001fddbb = 0x0;
    *(uint8_t*)0x7fff001fddba = 0x0;
    *(uint8_t*)0x7fff001fddb9 = 0x0;
    *(uint8_t*)0x7fff001fddb8 = 0x0;
    *(uint8_t*)0x7fff001fddb7 = 0x0;
    *(uint8_t*)0x7fff001fddb6 = 0x0;
    *(uint8_t*)0x7fff001fddb5 = 0x0;
    *(uint8_t*)0x7fff001fddb4 = 0x0;
    *(uint8_t*)0x7fff001fddb3 = 0x0;
    *(uint8_t*)0x7fff001fddb2 = 0x0;
    *(uint8_t*)0x7fff001fddb1 = 0x0;
    *(uint128_t*)0x7fff001fddb0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fde0f = 0x0;
    *(uint8_t*)0x7fff001fde0e = 0x0;
    *(uint8_t*)0x7fff001fde0d = 0x0;
    *(uint8_t*)0x7fff001fde0c = 0x0;
    *(uint8_t*)0x7fff001fde0b = 0x0;
    *(uint8_t*)0x7fff001fde0a = 0x0;
    *(uint8_t*)0x7fff001fde09 = 0x0;
    *(uint8_t*)0x7fff001fde08 = 0x0;
    *(uint128_t*)0x7fff001fde00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0x7fff001fde1f = 0x0;
    *(uint8_t*)0x7fff001fde1e = 0x0;
    *(uint8_t*)0x7fff001fde1d = 0x0;
    *(uint8_t*)0x7fff001fde1c = 0x0;
    *(uint8_t*)0x7fff001fde1b = 0x0;
    *(uint8_t*)0x7fff001fde1a = 0x0;
    *(uint8_t*)0x7fff001fde19 = 0x0;
    *(uint8_t*)0x7fff001fde18 = 0x0;
    *(uint8_t*)0x7fff001fde17 = 0x0;
    *(uint8_t*)0x7fff001fde16 = 0x0;
    *(uint8_t*)0x7fff001fde15 = 0x0;
    *(uint8_t*)0x7fff001fde14 = 0x0;
    *(uint8_t*)0x7fff001fde13 = 0x0;
    *(uint8_t*)0x7fff001fde12 = 0x0;
    *(uint8_t*)0x7fff001fde11 = 0x0;
    *(uint128_t*)0x7fff001fde10 = 0x0;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
    *(uint8_t*)0x7fff001fde2f = 0x0;
    *(uint8_t*)0x7fff001fde2e = 0x0;
    *(uint8_t*)0x7fff001fde2d = 0x0;
    *(uint8_t*)0x7fff001fde2c = 0x0;
    *(uint8_t*)0x7fff001fde2b = 0x0;
    *(uint8_t*)0x7fff001fde2a = 0x0;
    *(uint8_t*)0x7fff001fde29 = 0x0;
    *(uint8_t*)0x7fff001fde28 = 0x0;
    *(uint8_t*)0x7fff001fde27 = 0x0;
    *(uint8_t*)0x7fff001fde26 = 0x0;
    *(uint8_t*)0x7fff001fde25 = 0x0;
    *(uint8_t*)0x7fff001fde24 = 0x0;
    *(uint8_t*)0x7fff001fde23 = 0x0;
    *(uint8_t*)0x7fff001fde22 = 0x0;
    *(uint8_t*)0x7fff001fde21 = 0x0;
    *(uint128_t*)0x7fff001fde20 = 0x0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x7fff001fde3f = 0x0;
    *(uint8_t*)0x7fff001fde3e = 0x0;
    *(uint8_t*)0x7fff001fde3d = 0x0;
    *(uint8_t*)0x7fff001fde3c = 0x0;
    *(uint8_t*)0x7fff001fde3b = 0x0;
    *(uint8_t*)0x7fff001fde3a = 0x0;
    *(uint8_t*)0x7fff001fde39 = 0x0;
    *(uint8_t*)0x7fff001fde38 = 0x0;
    *(uint8_t*)0x7fff001fde37 = 0x0;
    *(uint8_t*)0x7fff001fde36 = 0x0;
    *(uint8_t*)0x7fff001fde35 = 0x0;
    *(uint8_t*)0x7fff001fde34 = 0x0;
    *(uint8_t*)0x7fff001fde33 = 0x0;
    *(uint8_t*)0x7fff001fde32 = 0x0;
    *(uint8_t*)0x7fff001fde31 = 0x0;
    *(uint128_t*)0x7fff001fde30 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x7fff001fde4f = 0x0;
    *(uint8_t*)0x7fff001fde4e = 0x0;
    *(uint8_t*)0x7fff001fde4d = 0x0;
    *(uint8_t*)0x7fff001fde4c = 0x0;
    *(uint8_t*)0x7fff001fde4b = 0x0;
    *(uint8_t*)0x7fff001fde4a = 0x0;
    *(uint8_t*)0x7fff001fde49 = 0x0;
    *(uint8_t*)0x7fff001fde48 = 0x0;
    *(uint8_t*)0x7fff001fde47 = 0x0;
    *(uint8_t*)0x7fff001fde46 = 0x0;
    *(uint8_t*)0x7fff001fde45 = 0x0;
    *(uint8_t*)0x7fff001fde44 = 0x0;
    *(uint8_t*)0x7fff001fde43 = 0x0;
    *(uint8_t*)0x7fff001fde42 = 0x0;
    *(uint8_t*)0x7fff001fde41 = 0x0;
    *(uint128_t*)0x7fff001fde40 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001fde5f = 0x0;
    *(uint8_t*)0x7fff001fde5e = 0x0;
    *(uint8_t*)0x7fff001fde5d = 0x0;
    *(uint8_t*)0x7fff001fde5c = 0x0;
    *(uint8_t*)0x7fff001fde5b = 0x0;
    *(uint8_t*)0x7fff001fde5a = 0x0;
    *(uint8_t*)0x7fff001fde59 = 0x0;
    *(uint8_t*)0x7fff001fde58 = 0x0;
    *(uint8_t*)0x7fff001fde57 = 0x0;
    *(uint8_t*)0x7fff001fde56 = 0x0;
    *(uint8_t*)0x7fff001fde55 = 0x0;
    *(uint8_t*)0x7fff001fde54 = 0x0;
    *(uint8_t*)0x7fff001fde53 = 0x0;
    *(uint8_t*)0x7fff001fde52 = 0x0;
    *(uint8_t*)0x7fff001fde51 = 0x0;
    *(uint128_t*)0x7fff001fde50 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001fde6f = 0x0;
    *(uint8_t*)0x7fff001fde6e = 0x0;
    *(uint8_t*)0x7fff001fde6d = 0x0;
    *(uint8_t*)0x7fff001fde6c = 0x0;
    *(uint8_t*)0x7fff001fde6b = 0x0;
    *(uint8_t*)0x7fff001fde6a = 0x0;
    *(uint8_t*)0x7fff001fde69 = 0x0;
    *(uint8_t*)0x7fff001fde68 = 0x0;
    *(uint8_t*)0x7fff001fde67 = 0x0;
    *(uint8_t*)0x7fff001fde66 = 0x0;
    *(uint8_t*)0x7fff001fde65 = 0x0;
    *(uint8_t*)0x7fff001fde64 = 0x0;
    *(uint8_t*)0x7fff001fde63 = 0x0;
    *(uint8_t*)0x7fff001fde62 = 0x0;
    *(uint8_t*)0x7fff001fde61 = 0x0;
    *(uint128_t*)0x7fff001fde60 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001fde7f = 0x0;
    *(uint8_t*)0x7fff001fde7e = 0x0;
    *(uint8_t*)0x7fff001fde7d = 0x0;
    *(uint8_t*)0x7fff001fde7c = 0x0;
    *(uint8_t*)0x7fff001fde7b = 0x0;
    *(uint8_t*)0x7fff001fde7a = 0x0;
    *(uint8_t*)0x7fff001fde79 = 0x0;
    *(uint8_t*)0x7fff001fde78 = 0x0;
    *(uint8_t*)0x7fff001fde77 = 0x0;
    *(uint8_t*)0x7fff001fde76 = 0x0;
    *(uint8_t*)0x7fff001fde75 = 0x0;
    *(uint8_t*)0x7fff001fde74 = 0x0;
    *(uint8_t*)0x7fff001fde73 = 0x0;
    *(uint8_t*)0x7fff001fde72 = 0x0;
    *(uint8_t*)0x7fff001fde71 = 0x0;
    *(uint128_t*)0x7fff001fde70 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001fdb0f = 0x0;
    *(uint8_t*)0x7fff001fdb0e = 0x0;
    *(uint8_t*)0x7fff001fdb0d = 0x0;
    *(uint128_t*)0x7fff001fdb0c = 0x0;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x10f1;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x10e0;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff81100;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x1078;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fdeaf = 0x0;
    *(uint8_t*)0x7fff001fdeae = 0x0;
    *(uint8_t*)0x7fff001fdead = 0x0;
    *(uint8_t*)0x7fff001fdeac = 0x0;
    *(uint8_t*)0x7fff001fdeab = 0x0;
    *(uint8_t*)0x7fff001fdeaa = 0x0;
    *(uint8_t*)0x7fff001fdea9 = 0x0;
    *(uint8_t*)0x7fff001fdea8 = 0x0;
    *(uint128_t*)0x7fff001fdea0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fdebf = 0x0;
    *(uint8_t*)0x7fff001fdebe = 0x0;
    *(uint8_t*)0x7fff001fdebd = 0x0;
    *(uint8_t*)0x7fff001fdebc = 0x0;
    *(uint8_t*)0x7fff001fdebb = 0x0;
    *(uint8_t*)0x7fff001fdeba = 0x0;
    *(uint8_t*)0x7fff001fdeb9 = 0x0;
    *(uint8_t*)0x7fff001fdeb8 = 0x0;
    *(uint8_t*)0x7fff001fdeb7 = 0x0;
    *(uint8_t*)0x7fff001fdeb6 = 0x0;
    *(uint8_t*)0x7fff001fdeb5 = 0x0;
    *(uint8_t*)0x7fff001fdeb4 = 0x0;
    *(uint8_t*)0x7fff001fdeb3 = 0x0;
    *(uint8_t*)0x7fff001fdeb2 = 0x0;
    *(uint8_t*)0x7fff001fdeb1 = 0x0;
    *(uint128_t*)0x7fff001fdeb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdecf = 0x0;
    *(uint8_t*)0x7fff001fdece = 0x0;
    *(uint8_t*)0x7fff001fdecd = 0x0;
    *(uint8_t*)0x7fff001fdecc = 0x0;
    *(uint8_t*)0x7fff001fdec7 = 0x0;
    *(uint8_t*)0x7fff001fdec6 = 0x0;
    *(uint8_t*)0x7fff001fdec5 = 0x0;
    *(uint8_t*)0x7fff001fdec4 = 0x0;
    *(uint8_t*)0x7fff001fdec3 = 0x0;
    *(uint8_t*)0x7fff001fdec2 = 0x0;
    *(uint8_t*)0x7fff001fdec1 = 0x0;
    *(uint128_t*)0x7fff001fdec0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fdedf = 0x0;
    *(uint8_t*)0x7fff001fdede = 0x0;
    *(uint8_t*)0x7fff001fdedd = 0x0;
    *(uint8_t*)0x7fff001fdedc = 0x0;
    *(uint8_t*)0x7fff001fdedb = 0x0;
    *(uint8_t*)0x7fff001fdeda = 0x0;
    *(uint8_t*)0x7fff001fded9 = 0x0;
    *(uint8_t*)0x7fff001fded8 = 0x0;
    *(uint8_t*)0x7fff001fded7 = 0x0;
    *(uint8_t*)0x7fff001fded6 = 0x0;
    *(uint8_t*)0x7fff001fded5 = 0x0;
    *(uint8_t*)0x7fff001fded4 = 0x0;
    *(uint8_t*)0x7fff001fded3 = 0x0;
    *(uint8_t*)0x7fff001fded2 = 0x0;
    *(uint8_t*)0x7fff001fded1 = 0x0;
    *(uint128_t*)0x7fff001fded0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fdeef = 0x0;
    *(uint8_t*)0x7fff001fdeee = 0x0;
    *(uint8_t*)0x7fff001fdeed = 0x0;
    *(uint8_t*)0x7fff001fdeec = 0x0;
    *(uint8_t*)0x7fff001fdeeb = 0x0;
    *(uint8_t*)0x7fff001fdeea = 0x0;
    *(uint8_t*)0x7fff001fdee9 = 0x0;
    *(uint8_t*)0x7fff001fdee8 = 0x0;
    *(uint8_t*)0x7fff001fdee7 = 0x0;
    *(uint8_t*)0x7fff001fdee6 = 0x0;
    *(uint8_t*)0x7fff001fdee5 = 0x0;
    *(uint8_t*)0x7fff001fdee4 = 0x0;
    *(uint8_t*)0x7fff001fdee3 = 0x0;
    *(uint8_t*)0x7fff001fdee2 = 0x0;
    *(uint8_t*)0x7fff001fdee1 = 0x0;
    *(uint128_t*)0x7fff001fdee0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fdeff = 0x0;
    *(uint8_t*)0x7fff001fdefe = 0x0;
    *(uint8_t*)0x7fff001fdefd = 0x0;
    *(uint8_t*)0x7fff001fdefc = 0x0;
    *(uint8_t*)0x7fff001fdefb = 0x0;
    *(uint8_t*)0x7fff001fdefa = 0x0;
    *(uint8_t*)0x7fff001fdef9 = 0x0;
    *(uint8_t*)0x7fff001fdef8 = 0x0;
    *(uint8_t*)0x7fff001fdef7 = 0x0;
    *(uint8_t*)0x7fff001fdef6 = 0x0;
    *(uint8_t*)0x7fff001fdef5 = 0x0;
    *(uint8_t*)0x7fff001fdef4 = 0x0;
    *(uint8_t*)0x7fff001fdef3 = 0x0;
    *(uint8_t*)0x7fff001fdef2 = 0x0;
    *(uint8_t*)0x7fff001fdef1 = 0x0;
    *(uint128_t*)0x7fff001fdef0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fdf0f = 0x0;
    *(uint8_t*)0x7fff001fdf0e = 0x0;
    *(uint8_t*)0x7fff001fdf0d = 0x0;
    *(uint8_t*)0x7fff001fdf0c = 0x0;
    *(uint8_t*)0x7fff001fdf0b = 0x0;
    *(uint8_t*)0x7fff001fdf0a = 0x0;
    *(uint8_t*)0x7fff001fdf09 = 0x0;
    *(uint8_t*)0x7fff001fdf08 = 0x0;
    *(uint8_t*)0x7fff001fdf07 = 0x0;
    *(uint8_t*)0x7fff001fdf06 = 0x0;
    *(uint8_t*)0x7fff001fdf05 = 0x0;
    *(uint8_t*)0x7fff001fdf04 = 0x0;
    *(uint8_t*)0x7fff001fdf03 = 0x0;
    *(uint8_t*)0x7fff001fdf02 = 0x0;
    *(uint8_t*)0x7fff001fdf01 = 0x0;
    *(uint128_t*)0x7fff001fdf00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fdf1f = 0x0;
    *(uint8_t*)0x7fff001fdf1e = 0x0;
    *(uint8_t*)0x7fff001fdf1d = 0x0;
    *(uint8_t*)0x7fff001fdf1c = 0x0;
    *(uint8_t*)0x7fff001fdf1b = 0x0;
    *(uint8_t*)0x7fff001fdf1a = 0x0;
    *(uint8_t*)0x7fff001fdf19 = 0x0;
    *(uint8_t*)0x7fff001fdf18 = 0x0;
    *(uint8_t*)0x7fff001fdf17 = 0x0;
    *(uint8_t*)0x7fff001fdf16 = 0x0;
    *(uint8_t*)0x7fff001fdf15 = 0x0;
    *(uint8_t*)0x7fff001fdf14 = 0x0;
    *(uint8_t*)0x7fff001fdf13 = 0x0;
    *(uint8_t*)0x7fff001fdf12 = 0x0;
    *(uint8_t*)0x7fff001fdf11 = 0x0;
    *(uint128_t*)0x7fff001fdf10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xff8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fdf2f = 0x0;
    *(uint8_t*)0x7fff001fdf2e = 0x0;
    *(uint8_t*)0x7fff001fdf2d = 0x0;
    *(uint8_t*)0x7fff001fdf2c = 0x0;
    *(uint8_t*)0x7fff001fdf2b = 0x0;
    *(uint8_t*)0x7fff001fdf2a = 0x0;
    *(uint8_t*)0x7fff001fdf29 = 0x0;
    *(uint8_t*)0x7fff001fdf28 = 0x0;
    *(uint8_t*)0x7fff001fdf27 = 0x0;
    *(uint8_t*)0x7fff001fdf26 = 0x0;
    *(uint8_t*)0x7fff001fdf25 = 0x0;
    *(uint8_t*)0x7fff001fdf24 = 0x0;
    *(uint8_t*)0x7fff001fdf23 = 0x0;
    *(uint8_t*)0x7fff001fdf22 = 0x0;
    *(uint8_t*)0x7fff001fdf21 = 0x0;
    *(uint128_t*)0x7fff001fdf20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fdf3f = 0x0;
    *(uint8_t*)0x7fff001fdf3e = 0x0;
    *(uint8_t*)0x7fff001fdf3d = 0x0;
    *(uint8_t*)0x7fff001fdf3c = 0x0;
    *(uint8_t*)0x7fff001fdf3b = 0x0;
    *(uint8_t*)0x7fff001fdf3a = 0x0;
    *(uint8_t*)0x7fff001fdf39 = 0x0;
    *(uint8_t*)0x7fff001fdf38 = 0x0;
    *(uint8_t*)0x7fff001fdf37 = 0x0;
    *(uint8_t*)0x7fff001fdf36 = 0x0;
    *(uint8_t*)0x7fff001fdf35 = 0x0;
    *(uint8_t*)0x7fff001fdf34 = 0x0;
    *(uint8_t*)0x7fff001fdf33 = 0x0;
    *(uint8_t*)0x7fff001fdf32 = 0x0;
    *(uint8_t*)0x7fff001fdf31 = 0x0;
    *(uint128_t*)0x7fff001fdf30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdf4f = 0x0;
    *(uint8_t*)0x7fff001fdf4e = 0x0;
    *(uint8_t*)0x7fff001fdf4d = 0x0;
    *(uint8_t*)0x7fff001fdf4c = 0x0;
    *(uint8_t*)0x7fff001fdf4b = 0x0;
    *(uint8_t*)0x7fff001fdf4a = 0x0;
    *(uint8_t*)0x7fff001fdf49 = 0x0;
    *(uint8_t*)0x7fff001fdf48 = 0x0;
    *(uint8_t*)0x7fff001fdf47 = 0x0;
    *(uint8_t*)0x7fff001fdf46 = 0x0;
    *(uint8_t*)0x7fff001fdf45 = 0x0;
    *(uint8_t*)0x7fff001fdf44 = 0x0;
    *(uint8_t*)0x7fff001fdf43 = 0x0;
    *(uint8_t*)0x7fff001fdf42 = 0x0;
    *(uint8_t*)0x7fff001fdf41 = 0x0;
    *(uint128_t*)0x7fff001fdf40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fdf5f = 0x0;
    *(uint8_t*)0x7fff001fdf5e = 0x0;
    *(uint8_t*)0x7fff001fdf5d = 0x0;
    *(uint8_t*)0x7fff001fdf5c = 0x0;
    *(uint8_t*)0x7fff001fdf5b = 0x0;
    *(uint8_t*)0x7fff001fdf5a = 0x0;
    *(uint8_t*)0x7fff001fdf59 = 0x0;
    *(uint8_t*)0x7fff001fdf58 = 0x0;
    *(uint8_t*)0x7fff001fdf57 = 0x0;
    *(uint8_t*)0x7fff001fdf56 = 0x0;
    *(uint8_t*)0x7fff001fdf55 = 0x0;
    *(uint8_t*)0x7fff001fdf54 = 0x0;
    *(uint8_t*)0x7fff001fdf53 = 0x0;
    *(uint8_t*)0x7fff001fdf52 = 0x0;
    *(uint8_t*)0x7fff001fdf51 = 0x0;
    *(uint128_t*)0x7fff001fdf50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fdf6f = 0x0;
    *(uint8_t*)0x7fff001fdf6e = 0x0;
    *(uint8_t*)0x7fff001fdf6d = 0x0;
    *(uint8_t*)0x7fff001fdf6c = 0x0;
    *(uint8_t*)0x7fff001fdf6b = 0x0;
    *(uint8_t*)0x7fff001fdf6a = 0x0;
    *(uint8_t*)0x7fff001fdf69 = 0x0;
    *(uint8_t*)0x7fff001fdf68 = 0x0;
    *(uint8_t*)0x7fff001fdf67 = 0x0;
    *(uint8_t*)0x7fff001fdf66 = 0x0;
    *(uint8_t*)0x7fff001fdf65 = 0x0;
    *(uint8_t*)0x7fff001fdf64 = 0x0;
    *(uint8_t*)0x7fff001fdf63 = 0x0;
    *(uint8_t*)0x7fff001fdf62 = 0x0;
    *(uint8_t*)0x7fff001fdf61 = 0x0;
    *(uint128_t*)0x7fff001fdf60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fdf7f = 0x0;
    *(uint8_t*)0x7fff001fdf7e = 0x0;
    *(uint8_t*)0x7fff001fdf7d = 0x0;
    *(uint8_t*)0x7fff001fdf7c = 0x0;
    *(uint8_t*)0x7fff001fdf7b = 0x0;
    *(uint8_t*)0x7fff001fdf7a = 0x0;
    *(uint8_t*)0x7fff001fdf79 = 0x0;
    *(uint8_t*)0x7fff001fdf78 = 0x0;
    *(uint8_t*)0x7fff001fdf77 = 0x0;
    *(uint8_t*)0x7fff001fdf76 = 0x0;
    *(uint8_t*)0x7fff001fdf75 = 0x0;
    *(uint8_t*)0x7fff001fdf74 = 0x0;
    *(uint8_t*)0x7fff001fdf73 = 0x0;
    *(uint8_t*)0x7fff001fdf72 = 0x0;
    *(uint8_t*)0x7fff001fdf71 = 0x0;
    *(uint128_t*)0x7fff001fdf70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fdf8f = 0x0;
    *(uint8_t*)0x7fff001fdf8e = 0x0;
    *(uint8_t*)0x7fff001fdf8d = 0x0;
    *(uint8_t*)0x7fff001fdf8c = 0x0;
    *(uint8_t*)0x7fff001fdf8b = 0x0;
    *(uint8_t*)0x7fff001fdf8a = 0x0;
    *(uint8_t*)0x7fff001fdf89 = 0x0;
    *(uint8_t*)0x7fff001fdf88 = 0x0;
    *(uint8_t*)0x7fff001fdf87 = 0x0;
    *(uint8_t*)0x7fff001fdf86 = 0x0;
    *(uint8_t*)0x7fff001fdf85 = 0x0;
    *(uint8_t*)0x7fff001fdf84 = 0x0;
    *(uint8_t*)0x7fff001fdf83 = 0x0;
    *(uint8_t*)0x7fff001fdf82 = 0x0;
    *(uint8_t*)0x7fff001fdf81 = 0x0;
    *(uint128_t*)0x7fff001fdf80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fdf9f = 0x0;
    *(uint8_t*)0x7fff001fdf9e = 0x0;
    *(uint8_t*)0x7fff001fdf9d = 0x0;
    *(uint8_t*)0x7fff001fdf9c = 0x0;
    *(uint8_t*)0x7fff001fdf9b = 0x0;
    *(uint8_t*)0x7fff001fdf9a = 0x0;
    *(uint8_t*)0x7fff001fdf99 = 0x0;
    *(uint8_t*)0x7fff001fdf98 = 0x0;
    *(uint8_t*)0x7fff001fdf97 = 0x0;
    *(uint8_t*)0x7fff001fdf96 = 0x0;
    *(uint8_t*)0x7fff001fdf95 = 0x0;
    *(uint8_t*)0x7fff001fdf94 = 0x0;
    *(uint8_t*)0x7fff001fdf93 = 0x0;
    *(uint8_t*)0x7fff001fdf92 = 0x0;
    *(uint8_t*)0x7fff001fdf91 = 0x0;
    *(uint128_t*)0x7fff001fdf90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xf78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fdfaf = 0x0;
    *(uint8_t*)0x7fff001fdfae = 0x0;
    *(uint8_t*)0x7fff001fdfad = 0x0;
    *(uint8_t*)0x7fff001fdfac = 0x0;
    *(uint8_t*)0x7fff001fdfab = 0x0;
    *(uint8_t*)0x7fff001fdfaa = 0x0;
    *(uint8_t*)0x7fff001fdfa9 = 0x0;
    *(uint8_t*)0x7fff001fdfa8 = 0x0;
    *(uint8_t*)0x7fff001fdfa7 = 0x0;
    *(uint8_t*)0x7fff001fdfa6 = 0x0;
    *(uint8_t*)0x7fff001fdfa5 = 0x0;
    *(uint8_t*)0x7fff001fdfa4 = 0x0;
    *(uint8_t*)0x7fff001fdfa3 = 0x0;
    *(uint8_t*)0x7fff001fdfa2 = 0x0;
    *(uint8_t*)0x7fff001fdfa1 = 0x0;
    *(uint128_t*)0x7fff001fdfa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fdfbf = 0x0;
    *(uint8_t*)0x7fff001fdfbe = 0x0;
    *(uint8_t*)0x7fff001fdfbd = 0x0;
    *(uint8_t*)0x7fff001fdfbc = 0x0;
    *(uint8_t*)0x7fff001fdfbb = 0x0;
    *(uint8_t*)0x7fff001fdfba = 0x0;
    *(uint8_t*)0x7fff001fdfb9 = 0x0;
    *(uint8_t*)0x7fff001fdfb8 = 0x0;
    *(uint8_t*)0x7fff001fdfb7 = 0x0;
    *(uint8_t*)0x7fff001fdfb6 = 0x0;
    *(uint8_t*)0x7fff001fdfb5 = 0x0;
    *(uint8_t*)0x7fff001fdfb4 = 0x0;
    *(uint8_t*)0x7fff001fdfb3 = 0x0;
    *(uint8_t*)0x7fff001fdfb2 = 0x0;
    *(uint8_t*)0x7fff001fdfb1 = 0x0;
    *(uint128_t*)0x7fff001fdfb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdfcf = 0x0;
    *(uint8_t*)0x7fff001fdfce = 0x0;
    *(uint8_t*)0x7fff001fdfcd = 0x0;
    *(uint8_t*)0x7fff001fdfcc = 0x0;
    *(uint8_t*)0x7fff001fdfcb = 0x0;
    *(uint8_t*)0x7fff001fdfca = 0x0;
    *(uint8_t*)0x7fff001fdfc9 = 0x0;
    *(uint8_t*)0x7fff001fdfc8 = 0x0;
    *(uint8_t*)0x7fff001fdfc7 = 0x0;
    *(uint8_t*)0x7fff001fdfc6 = 0x0;
    *(uint8_t*)0x7fff001fdfc5 = 0x0;
    *(uint8_t*)0x7fff001fdfc4 = 0x0;
    *(uint8_t*)0x7fff001fdfc3 = 0x0;
    *(uint8_t*)0x7fff001fdfc2 = 0x0;
    *(uint8_t*)0x7fff001fdfc1 = 0x0;
    *(uint128_t*)0x7fff001fdfc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fdfdf = 0x0;
    *(uint8_t*)0x7fff001fdfde = 0x0;
    *(uint8_t*)0x7fff001fdfdd = 0x0;
    *(uint8_t*)0x7fff001fdfdc = 0x0;
    *(uint8_t*)0x7fff001fdfdb = 0x0;
    *(uint8_t*)0x7fff001fdfda = 0x0;
    *(uint8_t*)0x7fff001fdfd9 = 0x0;
    *(uint8_t*)0x7fff001fdfd8 = 0x0;
    *(uint8_t*)0x7fff001fdfd7 = 0x0;
    *(uint8_t*)0x7fff001fdfd6 = 0x0;
    *(uint8_t*)0x7fff001fdfd5 = 0x0;
    *(uint8_t*)0x7fff001fdfd4 = 0x0;
    *(uint8_t*)0x7fff001fdfd3 = 0x0;
    *(uint8_t*)0x7fff001fdfd2 = 0x0;
    *(uint8_t*)0x7fff001fdfd1 = 0x0;
    *(uint128_t*)0x7fff001fdfd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fdfef = 0x0;
    *(uint8_t*)0x7fff001fdfee = 0x0;
    *(uint8_t*)0x7fff001fdfed = 0x0;
    *(uint8_t*)0x7fff001fdfec = 0x0;
    *(uint8_t*)0x7fff001fdfeb = 0x0;
    *(uint8_t*)0x7fff001fdfea = 0x0;
    *(uint8_t*)0x7fff001fdfe9 = 0x0;
    *(uint8_t*)0x7fff001fdfe8 = 0x0;
    *(uint8_t*)0x7fff001fdfe7 = 0x0;
    *(uint8_t*)0x7fff001fdfe6 = 0x0;
    *(uint8_t*)0x7fff001fdfe5 = 0x0;
    *(uint8_t*)0x7fff001fdfe4 = 0x0;
    *(uint8_t*)0x7fff001fdfe3 = 0x0;
    *(uint8_t*)0x7fff001fdfe2 = 0x0;
    *(uint8_t*)0x7fff001fdfe1 = 0x0;
    *(uint128_t*)0x7fff001fdfe0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fdfff = 0x0;
    *(uint8_t*)0x7fff001fdffe = 0x0;
    *(uint8_t*)0x7fff001fdffd = 0x0;
    *(uint8_t*)0x7fff001fdffc = 0x0;
    *(uint8_t*)0x7fff001fdffb = 0x0;
    *(uint8_t*)0x7fff001fdffa = 0x0;
    *(uint8_t*)0x7fff001fdff9 = 0x0;
    *(uint8_t*)0x7fff001fdff8 = 0x0;
    *(uint8_t*)0x7fff001fdff7 = 0x0;
    *(uint8_t*)0x7fff001fdff6 = 0x0;
    *(uint8_t*)0x7fff001fdff5 = 0x0;
    *(uint8_t*)0x7fff001fdff4 = 0x0;
    *(uint8_t*)0x7fff001fdff3 = 0x0;
    *(uint8_t*)0x7fff001fdff2 = 0x0;
    *(uint8_t*)0x7fff001fdff1 = 0x0;
    *(uint128_t*)0x7fff001fdff0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe00f = 0x0;
    *(uint8_t*)0x7fff001fe00e = 0x0;
    *(uint8_t*)0x7fff001fe00d = 0x0;
    *(uint8_t*)0x7fff001fe00c = 0x0;
    *(uint8_t*)0x7fff001fe00b = 0x0;
    *(uint8_t*)0x7fff001fe00a = 0x0;
    *(uint8_t*)0x7fff001fe009 = 0x0;
    *(uint8_t*)0x7fff001fe008 = 0x0;
    *(uint8_t*)0x7fff001fe007 = 0x0;
    *(uint8_t*)0x7fff001fe006 = 0x0;
    *(uint8_t*)0x7fff001fe005 = 0x0;
    *(uint8_t*)0x7fff001fe004 = 0x0;
    *(uint8_t*)0x7fff001fe003 = 0x0;
    *(uint8_t*)0x7fff001fe002 = 0x0;
    *(uint8_t*)0x7fff001fe001 = 0x0;
    *(uint128_t*)0x7fff001fe000 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe01f = 0x0;
    *(uint8_t*)0x7fff001fe01e = 0x0;
    *(uint8_t*)0x7fff001fe01d = 0x0;
    *(uint8_t*)0x7fff001fe01c = 0x0;
    *(uint8_t*)0x7fff001fe01b = 0x0;
    *(uint8_t*)0x7fff001fe01a = 0x0;
    *(uint8_t*)0x7fff001fe019 = 0x0;
    *(uint8_t*)0x7fff001fe018 = 0x0;
    *(uint8_t*)0x7fff001fe017 = 0x0;
    *(uint8_t*)0x7fff001fe016 = 0x0;
    *(uint8_t*)0x7fff001fe015 = 0x0;
    *(uint8_t*)0x7fff001fe014 = 0x0;
    *(uint8_t*)0x7fff001fe013 = 0x0;
    *(uint8_t*)0x7fff001fe012 = 0x0;
    *(uint8_t*)0x7fff001fe011 = 0x0;
    *(uint128_t*)0x7fff001fe010 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xef8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe02f = 0x0;
    *(uint8_t*)0x7fff001fe02e = 0x0;
    *(uint8_t*)0x7fff001fe02d = 0x0;
    *(uint8_t*)0x7fff001fe02c = 0x0;
    *(uint8_t*)0x7fff001fe02b = 0x0;
    *(uint8_t*)0x7fff001fe02a = 0x0;
    *(uint8_t*)0x7fff001fe029 = 0x0;
    *(uint8_t*)0x7fff001fe028 = 0x0;
    *(uint8_t*)0x7fff001fe027 = 0x0;
    *(uint8_t*)0x7fff001fe026 = 0x0;
    *(uint8_t*)0x7fff001fe025 = 0x0;
    *(uint8_t*)0x7fff001fe024 = 0x0;
    *(uint8_t*)0x7fff001fe023 = 0x0;
    *(uint8_t*)0x7fff001fe022 = 0x0;
    *(uint8_t*)0x7fff001fe021 = 0x0;
    *(uint128_t*)0x7fff001fe020 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe03f = 0x0;
    *(uint8_t*)0x7fff001fe03e = 0x0;
    *(uint8_t*)0x7fff001fe03d = 0x0;
    *(uint8_t*)0x7fff001fe03c = 0x0;
    *(uint8_t*)0x7fff001fe03b = 0x0;
    *(uint8_t*)0x7fff001fe03a = 0x0;
    *(uint8_t*)0x7fff001fe039 = 0x0;
    *(uint8_t*)0x7fff001fe038 = 0x0;
    *(uint8_t*)0x7fff001fe037 = 0x0;
    *(uint8_t*)0x7fff001fe036 = 0x0;
    *(uint8_t*)0x7fff001fe035 = 0x0;
    *(uint8_t*)0x7fff001fe034 = 0x0;
    *(uint8_t*)0x7fff001fe033 = 0x0;
    *(uint8_t*)0x7fff001fe032 = 0x0;
    *(uint8_t*)0x7fff001fe031 = 0x0;
    *(uint128_t*)0x7fff001fe030 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe04f = 0x0;
    *(uint8_t*)0x7fff001fe04e = 0x0;
    *(uint8_t*)0x7fff001fe04d = 0x0;
    *(uint8_t*)0x7fff001fe04c = 0x0;
    *(uint8_t*)0x7fff001fe04b = 0x0;
    *(uint8_t*)0x7fff001fe04a = 0x0;
    *(uint8_t*)0x7fff001fe049 = 0x0;
    *(uint8_t*)0x7fff001fe048 = 0x0;
    *(uint8_t*)0x7fff001fe047 = 0x0;
    *(uint8_t*)0x7fff001fe046 = 0x0;
    *(uint8_t*)0x7fff001fe045 = 0x0;
    *(uint8_t*)0x7fff001fe044 = 0x0;
    *(uint8_t*)0x7fff001fe043 = 0x0;
    *(uint8_t*)0x7fff001fe042 = 0x0;
    *(uint8_t*)0x7fff001fe041 = 0x0;
    *(uint128_t*)0x7fff001fe040 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe05f = 0x0;
    *(uint8_t*)0x7fff001fe05e = 0x0;
    *(uint8_t*)0x7fff001fe05d = 0x0;
    *(uint8_t*)0x7fff001fe05c = 0x0;
    *(uint8_t*)0x7fff001fe05b = 0x0;
    *(uint8_t*)0x7fff001fe05a = 0x0;
    *(uint8_t*)0x7fff001fe059 = 0x0;
    *(uint8_t*)0x7fff001fe058 = 0x0;
    *(uint8_t*)0x7fff001fe057 = 0x0;
    *(uint8_t*)0x7fff001fe056 = 0x0;
    *(uint8_t*)0x7fff001fe055 = 0x0;
    *(uint8_t*)0x7fff001fe054 = 0x0;
    *(uint8_t*)0x7fff001fe053 = 0x0;
    *(uint8_t*)0x7fff001fe052 = 0x0;
    *(uint8_t*)0x7fff001fe051 = 0x0;
    *(uint128_t*)0x7fff001fe050 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe06f = 0x0;
    *(uint8_t*)0x7fff001fe06e = 0x0;
    *(uint8_t*)0x7fff001fe06d = 0x0;
    *(uint8_t*)0x7fff001fe06c = 0x0;
    *(uint8_t*)0x7fff001fe06b = 0x0;
    *(uint8_t*)0x7fff001fe06a = 0x0;
    *(uint8_t*)0x7fff001fe069 = 0x0;
    *(uint8_t*)0x7fff001fe068 = 0x0;
    *(uint8_t*)0x7fff001fe067 = 0x0;
    *(uint8_t*)0x7fff001fe066 = 0x0;
    *(uint8_t*)0x7fff001fe065 = 0x0;
    *(uint8_t*)0x7fff001fe064 = 0x0;
    *(uint8_t*)0x7fff001fe063 = 0x0;
    *(uint8_t*)0x7fff001fe062 = 0x0;
    *(uint8_t*)0x7fff001fe061 = 0x0;
    *(uint128_t*)0x7fff001fe060 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe07f = 0x0;
    *(uint8_t*)0x7fff001fe07e = 0x0;
    *(uint8_t*)0x7fff001fe07d = 0x0;
    *(uint8_t*)0x7fff001fe07c = 0x0;
    *(uint8_t*)0x7fff001fe07b = 0x0;
    *(uint8_t*)0x7fff001fe07a = 0x0;
    *(uint8_t*)0x7fff001fe079 = 0x0;
    *(uint8_t*)0x7fff001fe078 = 0x0;
    *(uint8_t*)0x7fff001fe077 = 0x0;
    *(uint8_t*)0x7fff001fe076 = 0x0;
    *(uint8_t*)0x7fff001fe075 = 0x0;
    *(uint8_t*)0x7fff001fe074 = 0x0;
    *(uint8_t*)0x7fff001fe073 = 0x0;
    *(uint8_t*)0x7fff001fe072 = 0x0;
    *(uint8_t*)0x7fff001fe071 = 0x0;
    *(uint128_t*)0x7fff001fe070 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe08f = 0x0;
    *(uint8_t*)0x7fff001fe08e = 0x0;
    *(uint8_t*)0x7fff001fe08d = 0x0;
    *(uint8_t*)0x7fff001fe08c = 0x0;
    *(uint8_t*)0x7fff001fe08b = 0x0;
    *(uint8_t*)0x7fff001fe08a = 0x0;
    *(uint8_t*)0x7fff001fe089 = 0x0;
    *(uint8_t*)0x7fff001fe088 = 0x0;
    *(uint8_t*)0x7fff001fe087 = 0x0;
    *(uint8_t*)0x7fff001fe086 = 0x0;
    *(uint8_t*)0x7fff001fe085 = 0x0;
    *(uint8_t*)0x7fff001fe084 = 0x0;
    *(uint8_t*)0x7fff001fe083 = 0x0;
    *(uint8_t*)0x7fff001fe082 = 0x0;
    *(uint8_t*)0x7fff001fe081 = 0x0;
    *(uint128_t*)0x7fff001fe080 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe09f = 0x0;
    *(uint8_t*)0x7fff001fe09e = 0x0;
    *(uint8_t*)0x7fff001fe09d = 0x0;
    *(uint8_t*)0x7fff001fe09c = 0x0;
    *(uint8_t*)0x7fff001fe09b = 0x0;
    *(uint8_t*)0x7fff001fe09a = 0x0;
    *(uint8_t*)0x7fff001fe099 = 0x0;
    *(uint8_t*)0x7fff001fe098 = 0x0;
    *(uint8_t*)0x7fff001fe097 = 0x0;
    *(uint8_t*)0x7fff001fe096 = 0x0;
    *(uint8_t*)0x7fff001fe095 = 0x0;
    *(uint8_t*)0x7fff001fe094 = 0x0;
    *(uint8_t*)0x7fff001fe093 = 0x0;
    *(uint8_t*)0x7fff001fe092 = 0x0;
    *(uint8_t*)0x7fff001fe091 = 0x0;
    *(uint128_t*)0x7fff001fe090 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xe78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe0af = 0x0;
    *(uint8_t*)0x7fff001fe0ae = 0x0;
    *(uint8_t*)0x7fff001fe0ad = 0x0;
    *(uint8_t*)0x7fff001fe0ac = 0x0;
    *(uint8_t*)0x7fff001fe0ab = 0x0;
    *(uint8_t*)0x7fff001fe0aa = 0x0;
    *(uint8_t*)0x7fff001fe0a9 = 0x0;
    *(uint8_t*)0x7fff001fe0a8 = 0x0;
    *(uint8_t*)0x7fff001fe0a7 = 0x0;
    *(uint8_t*)0x7fff001fe0a6 = 0x0;
    *(uint8_t*)0x7fff001fe0a5 = 0x0;
    *(uint8_t*)0x7fff001fe0a4 = 0x0;
    *(uint8_t*)0x7fff001fe0a3 = 0x0;
    *(uint8_t*)0x7fff001fe0a2 = 0x0;
    *(uint8_t*)0x7fff001fe0a1 = 0x0;
    *(uint128_t*)0x7fff001fe0a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe0bf = 0x0;
    *(uint8_t*)0x7fff001fe0be = 0x0;
    *(uint8_t*)0x7fff001fe0bd = 0x0;
    *(uint8_t*)0x7fff001fe0bc = 0x0;
    *(uint8_t*)0x7fff001fe0bb = 0x0;
    *(uint8_t*)0x7fff001fe0ba = 0x0;
    *(uint8_t*)0x7fff001fe0b9 = 0x0;
    *(uint8_t*)0x7fff001fe0b8 = 0x0;
    *(uint8_t*)0x7fff001fe0b7 = 0x0;
    *(uint8_t*)0x7fff001fe0b6 = 0x0;
    *(uint8_t*)0x7fff001fe0b5 = 0x0;
    *(uint8_t*)0x7fff001fe0b4 = 0x0;
    *(uint8_t*)0x7fff001fe0b3 = 0x0;
    *(uint8_t*)0x7fff001fe0b2 = 0x0;
    *(uint8_t*)0x7fff001fe0b1 = 0x0;
    *(uint128_t*)0x7fff001fe0b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe0cf = 0x0;
    *(uint8_t*)0x7fff001fe0ce = 0x0;
    *(uint8_t*)0x7fff001fe0cd = 0x0;
    *(uint8_t*)0x7fff001fe0cc = 0x0;
    *(uint8_t*)0x7fff001fe0cb = 0x0;
    *(uint8_t*)0x7fff001fe0ca = 0x0;
    *(uint8_t*)0x7fff001fe0c9 = 0x0;
    *(uint8_t*)0x7fff001fe0c8 = 0x0;
    *(uint8_t*)0x7fff001fe0c7 = 0x0;
    *(uint8_t*)0x7fff001fe0c6 = 0x0;
    *(uint8_t*)0x7fff001fe0c5 = 0x0;
    *(uint8_t*)0x7fff001fe0c4 = 0x0;
    *(uint8_t*)0x7fff001fe0c3 = 0x0;
    *(uint8_t*)0x7fff001fe0c2 = 0x0;
    *(uint8_t*)0x7fff001fe0c1 = 0x0;
    *(uint128_t*)0x7fff001fe0c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe0df = 0x0;
    *(uint8_t*)0x7fff001fe0de = 0x0;
    *(uint8_t*)0x7fff001fe0dd = 0x0;
    *(uint8_t*)0x7fff001fe0dc = 0x0;
    *(uint8_t*)0x7fff001fe0db = 0x0;
    *(uint8_t*)0x7fff001fe0da = 0x0;
    *(uint8_t*)0x7fff001fe0d9 = 0x0;
    *(uint8_t*)0x7fff001fe0d8 = 0x0;
    *(uint8_t*)0x7fff001fe0d7 = 0x0;
    *(uint8_t*)0x7fff001fe0d6 = 0x0;
    *(uint8_t*)0x7fff001fe0d5 = 0x0;
    *(uint8_t*)0x7fff001fe0d4 = 0x0;
    *(uint8_t*)0x7fff001fe0d3 = 0x0;
    *(uint8_t*)0x7fff001fe0d2 = 0x0;
    *(uint8_t*)0x7fff001fe0d1 = 0x0;
    *(uint128_t*)0x7fff001fe0d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe0ef = 0x0;
    *(uint8_t*)0x7fff001fe0ee = 0x0;
    *(uint8_t*)0x7fff001fe0ed = 0x0;
    *(uint8_t*)0x7fff001fe0ec = 0x0;
    *(uint8_t*)0x7fff001fe0eb = 0x0;
    *(uint8_t*)0x7fff001fe0ea = 0x0;
    *(uint8_t*)0x7fff001fe0e9 = 0x0;
    *(uint8_t*)0x7fff001fe0e8 = 0x0;
    *(uint8_t*)0x7fff001fe0e7 = 0x0;
    *(uint8_t*)0x7fff001fe0e6 = 0x0;
    *(uint8_t*)0x7fff001fe0e5 = 0x0;
    *(uint8_t*)0x7fff001fe0e4 = 0x0;
    *(uint8_t*)0x7fff001fe0e3 = 0x0;
    *(uint8_t*)0x7fff001fe0e2 = 0x0;
    *(uint8_t*)0x7fff001fe0e1 = 0x0;
    *(uint128_t*)0x7fff001fe0e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe0ff = 0x0;
    *(uint8_t*)0x7fff001fe0fe = 0x0;
    *(uint8_t*)0x7fff001fe0fd = 0x0;
    *(uint8_t*)0x7fff001fe0fc = 0x0;
    *(uint8_t*)0x7fff001fe0fb = 0x0;
    *(uint8_t*)0x7fff001fe0fa = 0x0;
    *(uint8_t*)0x7fff001fe0f9 = 0x0;
    *(uint8_t*)0x7fff001fe0f8 = 0x0;
    *(uint8_t*)0x7fff001fe0f7 = 0x0;
    *(uint8_t*)0x7fff001fe0f6 = 0x0;
    *(uint8_t*)0x7fff001fe0f5 = 0x0;
    *(uint8_t*)0x7fff001fe0f4 = 0x0;
    *(uint8_t*)0x7fff001fe0f3 = 0x0;
    *(uint8_t*)0x7fff001fe0f2 = 0x0;
    *(uint8_t*)0x7fff001fe0f1 = 0x0;
    *(uint128_t*)0x7fff001fe0f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe10f = 0x0;
    *(uint8_t*)0x7fff001fe10e = 0x0;
    *(uint8_t*)0x7fff001fe10d = 0x0;
    *(uint8_t*)0x7fff001fe10c = 0x0;
    *(uint8_t*)0x7fff001fe10b = 0x0;
    *(uint8_t*)0x7fff001fe10a = 0x0;
    *(uint8_t*)0x7fff001fe109 = 0x0;
    *(uint8_t*)0x7fff001fe108 = 0x0;
    *(uint8_t*)0x7fff001fe107 = 0x0;
    *(uint8_t*)0x7fff001fe106 = 0x0;
    *(uint8_t*)0x7fff001fe105 = 0x0;
    *(uint8_t*)0x7fff001fe104 = 0x0;
    *(uint8_t*)0x7fff001fe103 = 0x0;
    *(uint8_t*)0x7fff001fe102 = 0x0;
    *(uint8_t*)0x7fff001fe101 = 0x0;
    *(uint128_t*)0x7fff001fe100 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe11f = 0x0;
    *(uint8_t*)0x7fff001fe11e = 0x0;
    *(uint8_t*)0x7fff001fe11d = 0x0;
    *(uint8_t*)0x7fff001fe11c = 0x0;
    *(uint8_t*)0x7fff001fe11b = 0x0;
    *(uint8_t*)0x7fff001fe11a = 0x0;
    *(uint8_t*)0x7fff001fe119 = 0x0;
    *(uint8_t*)0x7fff001fe118 = 0x0;
    *(uint8_t*)0x7fff001fe117 = 0x0;
    *(uint8_t*)0x7fff001fe116 = 0x0;
    *(uint8_t*)0x7fff001fe115 = 0x0;
    *(uint8_t*)0x7fff001fe114 = 0x0;
    *(uint8_t*)0x7fff001fe113 = 0x0;
    *(uint8_t*)0x7fff001fe112 = 0x0;
    *(uint8_t*)0x7fff001fe111 = 0x0;
    *(uint128_t*)0x7fff001fe110 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xdf8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe12f = 0x0;
    *(uint8_t*)0x7fff001fe12e = 0x0;
    *(uint8_t*)0x7fff001fe12d = 0x0;
    *(uint8_t*)0x7fff001fe12c = 0x0;
    *(uint8_t*)0x7fff001fe12b = 0x0;
    *(uint8_t*)0x7fff001fe12a = 0x0;
    *(uint8_t*)0x7fff001fe129 = 0x0;
    *(uint8_t*)0x7fff001fe128 = 0x0;
    *(uint8_t*)0x7fff001fe127 = 0x0;
    *(uint8_t*)0x7fff001fe126 = 0x0;
    *(uint8_t*)0x7fff001fe125 = 0x0;
    *(uint8_t*)0x7fff001fe124 = 0x0;
    *(uint8_t*)0x7fff001fe123 = 0x0;
    *(uint8_t*)0x7fff001fe122 = 0x0;
    *(uint8_t*)0x7fff001fe121 = 0x0;
    *(uint128_t*)0x7fff001fe120 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe13f = 0x0;
    *(uint8_t*)0x7fff001fe13e = 0x0;
    *(uint8_t*)0x7fff001fe13d = 0x0;
    *(uint8_t*)0x7fff001fe13c = 0x0;
    *(uint8_t*)0x7fff001fe13b = 0x0;
    *(uint8_t*)0x7fff001fe13a = 0x0;
    *(uint8_t*)0x7fff001fe139 = 0x0;
    *(uint8_t*)0x7fff001fe138 = 0x0;
    *(uint8_t*)0x7fff001fe137 = 0x0;
    *(uint8_t*)0x7fff001fe136 = 0x0;
    *(uint8_t*)0x7fff001fe135 = 0x0;
    *(uint8_t*)0x7fff001fe134 = 0x0;
    *(uint8_t*)0x7fff001fe133 = 0x0;
    *(uint8_t*)0x7fff001fe132 = 0x0;
    *(uint8_t*)0x7fff001fe131 = 0x0;
    *(uint128_t*)0x7fff001fe130 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe14f = 0x0;
    *(uint8_t*)0x7fff001fe14e = 0x0;
    *(uint8_t*)0x7fff001fe14d = 0x0;
    *(uint8_t*)0x7fff001fe14c = 0x0;
    *(uint8_t*)0x7fff001fe14b = 0x0;
    *(uint8_t*)0x7fff001fe14a = 0x0;
    *(uint8_t*)0x7fff001fe149 = 0x0;
    *(uint8_t*)0x7fff001fe148 = 0x0;
    *(uint8_t*)0x7fff001fe147 = 0x0;
    *(uint8_t*)0x7fff001fe146 = 0x0;
    *(uint8_t*)0x7fff001fe145 = 0x0;
    *(uint8_t*)0x7fff001fe144 = 0x0;
    *(uint8_t*)0x7fff001fe143 = 0x0;
    *(uint8_t*)0x7fff001fe142 = 0x0;
    *(uint8_t*)0x7fff001fe141 = 0x0;
    *(uint128_t*)0x7fff001fe140 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe15f = 0x0;
    *(uint8_t*)0x7fff001fe15e = 0x0;
    *(uint8_t*)0x7fff001fe15d = 0x0;
    *(uint8_t*)0x7fff001fe15c = 0x0;
    *(uint8_t*)0x7fff001fe15b = 0x0;
    *(uint8_t*)0x7fff001fe15a = 0x0;
    *(uint8_t*)0x7fff001fe159 = 0x0;
    *(uint8_t*)0x7fff001fe158 = 0x0;
    *(uint8_t*)0x7fff001fe157 = 0x0;
    *(uint8_t*)0x7fff001fe156 = 0x0;
    *(uint8_t*)0x7fff001fe155 = 0x0;
    *(uint8_t*)0x7fff001fe154 = 0x0;
    *(uint8_t*)0x7fff001fe153 = 0x0;
    *(uint8_t*)0x7fff001fe152 = 0x0;
    *(uint8_t*)0x7fff001fe151 = 0x0;
    *(uint128_t*)0x7fff001fe150 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe16f = 0x0;
    *(uint8_t*)0x7fff001fe16e = 0x0;
    *(uint8_t*)0x7fff001fe16d = 0x0;
    *(uint8_t*)0x7fff001fe16c = 0x0;
    *(uint8_t*)0x7fff001fe16b = 0x0;
    *(uint8_t*)0x7fff001fe16a = 0x0;
    *(uint8_t*)0x7fff001fe169 = 0x0;
    *(uint8_t*)0x7fff001fe168 = 0x0;
    *(uint8_t*)0x7fff001fe167 = 0x0;
    *(uint8_t*)0x7fff001fe166 = 0x0;
    *(uint8_t*)0x7fff001fe165 = 0x0;
    *(uint8_t*)0x7fff001fe164 = 0x0;
    *(uint8_t*)0x7fff001fe163 = 0x0;
    *(uint8_t*)0x7fff001fe162 = 0x0;
    *(uint8_t*)0x7fff001fe161 = 0x0;
    *(uint128_t*)0x7fff001fe160 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe17f = 0x0;
    *(uint8_t*)0x7fff001fe17e = 0x0;
    *(uint8_t*)0x7fff001fe17d = 0x0;
    *(uint8_t*)0x7fff001fe17c = 0x0;
    *(uint8_t*)0x7fff001fe17b = 0x0;
    *(uint8_t*)0x7fff001fe17a = 0x0;
    *(uint8_t*)0x7fff001fe179 = 0x0;
    *(uint8_t*)0x7fff001fe178 = 0x0;
    *(uint8_t*)0x7fff001fe177 = 0x0;
    *(uint8_t*)0x7fff001fe176 = 0x0;
    *(uint8_t*)0x7fff001fe175 = 0x0;
    *(uint8_t*)0x7fff001fe174 = 0x0;
    *(uint8_t*)0x7fff001fe173 = 0x0;
    *(uint8_t*)0x7fff001fe172 = 0x0;
    *(uint8_t*)0x7fff001fe171 = 0x0;
    *(uint128_t*)0x7fff001fe170 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe18f = 0x0;
    *(uint8_t*)0x7fff001fe18e = 0x0;
    *(uint8_t*)0x7fff001fe18d = 0x0;
    *(uint8_t*)0x7fff001fe18c = 0x0;
    *(uint8_t*)0x7fff001fe18b = 0x0;
    *(uint8_t*)0x7fff001fe18a = 0x0;
    *(uint8_t*)0x7fff001fe189 = 0x0;
    *(uint8_t*)0x7fff001fe188 = 0x0;
    *(uint8_t*)0x7fff001fe187 = 0x0;
    *(uint8_t*)0x7fff001fe186 = 0x0;
    *(uint8_t*)0x7fff001fe185 = 0x0;
    *(uint8_t*)0x7fff001fe184 = 0x0;
    *(uint8_t*)0x7fff001fe183 = 0x0;
    *(uint8_t*)0x7fff001fe182 = 0x0;
    *(uint8_t*)0x7fff001fe181 = 0x0;
    *(uint128_t*)0x7fff001fe180 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe19f = 0x0;
    *(uint8_t*)0x7fff001fe19e = 0x0;
    *(uint8_t*)0x7fff001fe19d = 0x0;
    *(uint8_t*)0x7fff001fe19c = 0x0;
    *(uint8_t*)0x7fff001fe19b = 0x0;
    *(uint8_t*)0x7fff001fe19a = 0x0;
    *(uint8_t*)0x7fff001fe199 = 0x0;
    *(uint8_t*)0x7fff001fe198 = 0x0;
    *(uint8_t*)0x7fff001fe197 = 0x0;
    *(uint8_t*)0x7fff001fe196 = 0x0;
    *(uint8_t*)0x7fff001fe195 = 0x0;
    *(uint8_t*)0x7fff001fe194 = 0x0;
    *(uint8_t*)0x7fff001fe193 = 0x0;
    *(uint8_t*)0x7fff001fe192 = 0x0;
    *(uint8_t*)0x7fff001fe191 = 0x0;
    *(uint128_t*)0x7fff001fe190 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xd78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe1af = 0x0;
    *(uint8_t*)0x7fff001fe1ae = 0x0;
    *(uint8_t*)0x7fff001fe1ad = 0x0;
    *(uint8_t*)0x7fff001fe1ac = 0x0;
    *(uint8_t*)0x7fff001fe1ab = 0x0;
    *(uint8_t*)0x7fff001fe1aa = 0x0;
    *(uint8_t*)0x7fff001fe1a9 = 0x0;
    *(uint8_t*)0x7fff001fe1a8 = 0x0;
    *(uint8_t*)0x7fff001fe1a7 = 0x0;
    *(uint8_t*)0x7fff001fe1a6 = 0x0;
    *(uint8_t*)0x7fff001fe1a5 = 0x0;
    *(uint8_t*)0x7fff001fe1a4 = 0x0;
    *(uint8_t*)0x7fff001fe1a3 = 0x0;
    *(uint8_t*)0x7fff001fe1a2 = 0x0;
    *(uint8_t*)0x7fff001fe1a1 = 0x0;
    *(uint128_t*)0x7fff001fe1a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe1bf = 0x0;
    *(uint8_t*)0x7fff001fe1be = 0x0;
    *(uint8_t*)0x7fff001fe1bd = 0x0;
    *(uint8_t*)0x7fff001fe1bc = 0x0;
    *(uint8_t*)0x7fff001fe1bb = 0x0;
    *(uint8_t*)0x7fff001fe1ba = 0x0;
    *(uint8_t*)0x7fff001fe1b9 = 0x0;
    *(uint8_t*)0x7fff001fe1b8 = 0x0;
    *(uint8_t*)0x7fff001fe1b7 = 0x0;
    *(uint8_t*)0x7fff001fe1b6 = 0x0;
    *(uint8_t*)0x7fff001fe1b5 = 0x0;
    *(uint8_t*)0x7fff001fe1b4 = 0x0;
    *(uint8_t*)0x7fff001fe1b3 = 0x0;
    *(uint8_t*)0x7fff001fe1b2 = 0x0;
    *(uint8_t*)0x7fff001fe1b1 = 0x0;
    *(uint128_t*)0x7fff001fe1b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe1cf = 0x0;
    *(uint8_t*)0x7fff001fe1ce = 0x0;
    *(uint8_t*)0x7fff001fe1cd = 0x0;
    *(uint8_t*)0x7fff001fe1cc = 0x0;
    *(uint8_t*)0x7fff001fe1cb = 0x0;
    *(uint8_t*)0x7fff001fe1ca = 0x0;
    *(uint8_t*)0x7fff001fe1c9 = 0x0;
    *(uint8_t*)0x7fff001fe1c8 = 0x0;
    *(uint8_t*)0x7fff001fe1c7 = 0x0;
    *(uint8_t*)0x7fff001fe1c6 = 0x0;
    *(uint8_t*)0x7fff001fe1c5 = 0x0;
    *(uint8_t*)0x7fff001fe1c4 = 0x0;
    *(uint8_t*)0x7fff001fe1c3 = 0x0;
    *(uint8_t*)0x7fff001fe1c2 = 0x0;
    *(uint8_t*)0x7fff001fe1c1 = 0x0;
    *(uint128_t*)0x7fff001fe1c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe1df = 0x0;
    *(uint8_t*)0x7fff001fe1de = 0x0;
    *(uint8_t*)0x7fff001fe1dd = 0x0;
    *(uint8_t*)0x7fff001fe1dc = 0x0;
    *(uint8_t*)0x7fff001fe1db = 0x0;
    *(uint8_t*)0x7fff001fe1da = 0x0;
    *(uint8_t*)0x7fff001fe1d9 = 0x0;
    *(uint8_t*)0x7fff001fe1d8 = 0x0;
    *(uint8_t*)0x7fff001fe1d7 = 0x0;
    *(uint8_t*)0x7fff001fe1d6 = 0x0;
    *(uint8_t*)0x7fff001fe1d5 = 0x0;
    *(uint8_t*)0x7fff001fe1d4 = 0x0;
    *(uint8_t*)0x7fff001fe1d3 = 0x0;
    *(uint8_t*)0x7fff001fe1d2 = 0x0;
    *(uint8_t*)0x7fff001fe1d1 = 0x0;
    *(uint128_t*)0x7fff001fe1d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe1ef = 0x0;
    *(uint8_t*)0x7fff001fe1ee = 0x0;
    *(uint8_t*)0x7fff001fe1ed = 0x0;
    *(uint8_t*)0x7fff001fe1ec = 0x0;
    *(uint8_t*)0x7fff001fe1eb = 0x0;
    *(uint8_t*)0x7fff001fe1ea = 0x0;
    *(uint8_t*)0x7fff001fe1e9 = 0x0;
    *(uint8_t*)0x7fff001fe1e8 = 0x0;
    *(uint8_t*)0x7fff001fe1e7 = 0x0;
    *(uint8_t*)0x7fff001fe1e6 = 0x0;
    *(uint8_t*)0x7fff001fe1e5 = 0x0;
    *(uint8_t*)0x7fff001fe1e4 = 0x0;
    *(uint8_t*)0x7fff001fe1e3 = 0x0;
    *(uint8_t*)0x7fff001fe1e2 = 0x0;
    *(uint8_t*)0x7fff001fe1e1 = 0x0;
    *(uint128_t*)0x7fff001fe1e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe1ff = 0x0;
    *(uint8_t*)0x7fff001fe1fe = 0x0;
    *(uint8_t*)0x7fff001fe1fd = 0x0;
    *(uint8_t*)0x7fff001fe1fc = 0x0;
    *(uint8_t*)0x7fff001fe1fb = 0x0;
    *(uint8_t*)0x7fff001fe1fa = 0x0;
    *(uint8_t*)0x7fff001fe1f9 = 0x0;
    *(uint8_t*)0x7fff001fe1f8 = 0x0;
    *(uint8_t*)0x7fff001fe1f7 = 0x0;
    *(uint8_t*)0x7fff001fe1f6 = 0x0;
    *(uint8_t*)0x7fff001fe1f5 = 0x0;
    *(uint8_t*)0x7fff001fe1f4 = 0x0;
    *(uint8_t*)0x7fff001fe1f3 = 0x0;
    *(uint8_t*)0x7fff001fe1f2 = 0x0;
    *(uint8_t*)0x7fff001fe1f1 = 0x0;
    *(uint128_t*)0x7fff001fe1f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe20f = 0x0;
    *(uint8_t*)0x7fff001fe20e = 0x0;
    *(uint8_t*)0x7fff001fe20d = 0x0;
    *(uint8_t*)0x7fff001fe20c = 0x0;
    *(uint8_t*)0x7fff001fe20b = 0x0;
    *(uint8_t*)0x7fff001fe20a = 0x0;
    *(uint8_t*)0x7fff001fe209 = 0x0;
    *(uint8_t*)0x7fff001fe208 = 0x0;
    *(uint8_t*)0x7fff001fe207 = 0x0;
    *(uint8_t*)0x7fff001fe206 = 0x0;
    *(uint8_t*)0x7fff001fe205 = 0x0;
    *(uint8_t*)0x7fff001fe204 = 0x0;
    *(uint8_t*)0x7fff001fe203 = 0x0;
    *(uint8_t*)0x7fff001fe202 = 0x0;
    *(uint8_t*)0x7fff001fe201 = 0x0;
    *(uint128_t*)0x7fff001fe200 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe21f = 0x0;
    *(uint8_t*)0x7fff001fe21e = 0x0;
    *(uint8_t*)0x7fff001fe21d = 0x0;
    *(uint8_t*)0x7fff001fe21c = 0x0;
    *(uint8_t*)0x7fff001fe21b = 0x0;
    *(uint8_t*)0x7fff001fe21a = 0x0;
    *(uint8_t*)0x7fff001fe219 = 0x0;
    *(uint8_t*)0x7fff001fe218 = 0x0;
    *(uint8_t*)0x7fff001fe217 = 0x0;
    *(uint8_t*)0x7fff001fe216 = 0x0;
    *(uint8_t*)0x7fff001fe215 = 0x0;
    *(uint8_t*)0x7fff001fe214 = 0x0;
    *(uint8_t*)0x7fff001fe213 = 0x0;
    *(uint8_t*)0x7fff001fe212 = 0x0;
    *(uint8_t*)0x7fff001fe211 = 0x0;
    *(uint128_t*)0x7fff001fe210 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xcf8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe22f = 0x0;
    *(uint8_t*)0x7fff001fe22e = 0x0;
    *(uint8_t*)0x7fff001fe22d = 0x0;
    *(uint8_t*)0x7fff001fe22c = 0x0;
    *(uint8_t*)0x7fff001fe22b = 0x0;
    *(uint8_t*)0x7fff001fe22a = 0x0;
    *(uint8_t*)0x7fff001fe229 = 0x0;
    *(uint8_t*)0x7fff001fe228 = 0x0;
    *(uint8_t*)0x7fff001fe227 = 0x0;
    *(uint8_t*)0x7fff001fe226 = 0x0;
    *(uint8_t*)0x7fff001fe225 = 0x0;
    *(uint8_t*)0x7fff001fe224 = 0x0;
    *(uint8_t*)0x7fff001fe223 = 0x0;
    *(uint8_t*)0x7fff001fe222 = 0x0;
    *(uint8_t*)0x7fff001fe221 = 0x0;
    *(uint128_t*)0x7fff001fe220 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe23f = 0x0;
    *(uint8_t*)0x7fff001fe23e = 0x0;
    *(uint8_t*)0x7fff001fe23d = 0x0;
    *(uint8_t*)0x7fff001fe23c = 0x0;
    *(uint8_t*)0x7fff001fe23b = 0x0;
    *(uint8_t*)0x7fff001fe23a = 0x0;
    *(uint8_t*)0x7fff001fe239 = 0x0;
    *(uint8_t*)0x7fff001fe238 = 0x0;
    *(uint8_t*)0x7fff001fe237 = 0x0;
    *(uint8_t*)0x7fff001fe236 = 0x0;
    *(uint8_t*)0x7fff001fe235 = 0x0;
    *(uint8_t*)0x7fff001fe234 = 0x0;
    *(uint8_t*)0x7fff001fe233 = 0x0;
    *(uint8_t*)0x7fff001fe232 = 0x0;
    *(uint8_t*)0x7fff001fe231 = 0x0;
    *(uint128_t*)0x7fff001fe230 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe24f = 0x0;
    *(uint8_t*)0x7fff001fe24e = 0x0;
    *(uint8_t*)0x7fff001fe24d = 0x0;
    *(uint8_t*)0x7fff001fe24c = 0x0;
    *(uint8_t*)0x7fff001fe24b = 0x0;
    *(uint8_t*)0x7fff001fe24a = 0x0;
    *(uint8_t*)0x7fff001fe249 = 0x0;
    *(uint8_t*)0x7fff001fe248 = 0x0;
    *(uint8_t*)0x7fff001fe247 = 0x0;
    *(uint8_t*)0x7fff001fe246 = 0x0;
    *(uint8_t*)0x7fff001fe245 = 0x0;
    *(uint8_t*)0x7fff001fe244 = 0x0;
    *(uint8_t*)0x7fff001fe243 = 0x0;
    *(uint8_t*)0x7fff001fe242 = 0x0;
    *(uint8_t*)0x7fff001fe241 = 0x0;
    *(uint128_t*)0x7fff001fe240 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe25f = 0x0;
    *(uint8_t*)0x7fff001fe25e = 0x0;
    *(uint8_t*)0x7fff001fe25d = 0x0;
    *(uint8_t*)0x7fff001fe25c = 0x0;
    *(uint8_t*)0x7fff001fe25b = 0x0;
    *(uint8_t*)0x7fff001fe25a = 0x0;
    *(uint8_t*)0x7fff001fe259 = 0x0;
    *(uint8_t*)0x7fff001fe258 = 0x0;
    *(uint8_t*)0x7fff001fe257 = 0x0;
    *(uint8_t*)0x7fff001fe256 = 0x0;
    *(uint8_t*)0x7fff001fe255 = 0x0;
    *(uint8_t*)0x7fff001fe254 = 0x0;
    *(uint8_t*)0x7fff001fe253 = 0x0;
    *(uint8_t*)0x7fff001fe252 = 0x0;
    *(uint8_t*)0x7fff001fe251 = 0x0;
    *(uint128_t*)0x7fff001fe250 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe26f = 0x0;
    *(uint8_t*)0x7fff001fe26e = 0x0;
    *(uint8_t*)0x7fff001fe26d = 0x0;
    *(uint8_t*)0x7fff001fe26c = 0x0;
    *(uint8_t*)0x7fff001fe26b = 0x0;
    *(uint8_t*)0x7fff001fe26a = 0x0;
    *(uint8_t*)0x7fff001fe269 = 0x0;
    *(uint8_t*)0x7fff001fe268 = 0x0;
    *(uint8_t*)0x7fff001fe267 = 0x0;
    *(uint8_t*)0x7fff001fe266 = 0x0;
    *(uint8_t*)0x7fff001fe265 = 0x0;
    *(uint8_t*)0x7fff001fe264 = 0x0;
    *(uint8_t*)0x7fff001fe263 = 0x0;
    *(uint8_t*)0x7fff001fe262 = 0x0;
    *(uint8_t*)0x7fff001fe261 = 0x0;
    *(uint128_t*)0x7fff001fe260 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe27f = 0x0;
    *(uint8_t*)0x7fff001fe27e = 0x0;
    *(uint8_t*)0x7fff001fe27d = 0x0;
    *(uint8_t*)0x7fff001fe27c = 0x0;
    *(uint8_t*)0x7fff001fe27b = 0x0;
    *(uint8_t*)0x7fff001fe27a = 0x0;
    *(uint8_t*)0x7fff001fe279 = 0x0;
    *(uint8_t*)0x7fff001fe278 = 0x0;
    *(uint8_t*)0x7fff001fe277 = 0x0;
    *(uint8_t*)0x7fff001fe276 = 0x0;
    *(uint8_t*)0x7fff001fe275 = 0x0;
    *(uint8_t*)0x7fff001fe274 = 0x0;
    *(uint8_t*)0x7fff001fe273 = 0x0;
    *(uint8_t*)0x7fff001fe272 = 0x0;
    *(uint8_t*)0x7fff001fe271 = 0x0;
    *(uint128_t*)0x7fff001fe270 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe28f = 0x0;
    *(uint8_t*)0x7fff001fe28e = 0x0;
    *(uint8_t*)0x7fff001fe28d = 0x0;
    *(uint8_t*)0x7fff001fe28c = 0x0;
    *(uint8_t*)0x7fff001fe28b = 0x0;
    *(uint8_t*)0x7fff001fe28a = 0x0;
    *(uint8_t*)0x7fff001fe289 = 0x0;
    *(uint8_t*)0x7fff001fe288 = 0x0;
    *(uint8_t*)0x7fff001fe287 = 0x0;
    *(uint8_t*)0x7fff001fe286 = 0x0;
    *(uint8_t*)0x7fff001fe285 = 0x0;
    *(uint8_t*)0x7fff001fe284 = 0x0;
    *(uint8_t*)0x7fff001fe283 = 0x0;
    *(uint8_t*)0x7fff001fe282 = 0x0;
    *(uint8_t*)0x7fff001fe281 = 0x0;
    *(uint128_t*)0x7fff001fe280 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe29f = 0x0;
    *(uint8_t*)0x7fff001fe29e = 0x0;
    *(uint8_t*)0x7fff001fe29d = 0x0;
    *(uint8_t*)0x7fff001fe29c = 0x0;
    *(uint8_t*)0x7fff001fe29b = 0x0;
    *(uint8_t*)0x7fff001fe29a = 0x0;
    *(uint8_t*)0x7fff001fe299 = 0x0;
    *(uint8_t*)0x7fff001fe298 = 0x0;
    *(uint8_t*)0x7fff001fe297 = 0x0;
    *(uint8_t*)0x7fff001fe296 = 0x0;
    *(uint8_t*)0x7fff001fe295 = 0x0;
    *(uint8_t*)0x7fff001fe294 = 0x0;
    *(uint8_t*)0x7fff001fe293 = 0x0;
    *(uint8_t*)0x7fff001fe292 = 0x0;
    *(uint8_t*)0x7fff001fe291 = 0x0;
    *(uint128_t*)0x7fff001fe290 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xc78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe2af = 0x0;
    *(uint8_t*)0x7fff001fe2ae = 0x0;
    *(uint8_t*)0x7fff001fe2ad = 0x0;
    *(uint8_t*)0x7fff001fe2ac = 0x0;
    *(uint8_t*)0x7fff001fe2ab = 0x0;
    *(uint8_t*)0x7fff001fe2aa = 0x0;
    *(uint8_t*)0x7fff001fe2a9 = 0x0;
    *(uint8_t*)0x7fff001fe2a8 = 0x0;
    *(uint8_t*)0x7fff001fe2a7 = 0x0;
    *(uint8_t*)0x7fff001fe2a6 = 0x0;
    *(uint8_t*)0x7fff001fe2a5 = 0x0;
    *(uint8_t*)0x7fff001fe2a4 = 0x0;
    *(uint8_t*)0x7fff001fe2a3 = 0x0;
    *(uint8_t*)0x7fff001fe2a2 = 0x0;
    *(uint8_t*)0x7fff001fe2a1 = 0x0;
    *(uint128_t*)0x7fff001fe2a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe2bf = 0x0;
    *(uint8_t*)0x7fff001fe2be = 0x0;
    *(uint8_t*)0x7fff001fe2bd = 0x0;
    *(uint8_t*)0x7fff001fe2bc = 0x0;
    *(uint8_t*)0x7fff001fe2bb = 0x0;
    *(uint8_t*)0x7fff001fe2ba = 0x0;
    *(uint8_t*)0x7fff001fe2b9 = 0x0;
    *(uint8_t*)0x7fff001fe2b8 = 0x0;
    *(uint8_t*)0x7fff001fe2b7 = 0x0;
    *(uint8_t*)0x7fff001fe2b6 = 0x0;
    *(uint8_t*)0x7fff001fe2b5 = 0x0;
    *(uint8_t*)0x7fff001fe2b4 = 0x0;
    *(uint8_t*)0x7fff001fe2b3 = 0x0;
    *(uint8_t*)0x7fff001fe2b2 = 0x0;
    *(uint8_t*)0x7fff001fe2b1 = 0x0;
    *(uint128_t*)0x7fff001fe2b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe2cf = 0x0;
    *(uint8_t*)0x7fff001fe2ce = 0x0;
    *(uint8_t*)0x7fff001fe2cd = 0x0;
    *(uint8_t*)0x7fff001fe2cc = 0x0;
    *(uint8_t*)0x7fff001fe2cb = 0x0;
    *(uint8_t*)0x7fff001fe2ca = 0x0;
    *(uint8_t*)0x7fff001fe2c9 = 0x0;
    *(uint8_t*)0x7fff001fe2c8 = 0x0;
    *(uint8_t*)0x7fff001fe2c7 = 0x0;
    *(uint8_t*)0x7fff001fe2c6 = 0x0;
    *(uint8_t*)0x7fff001fe2c5 = 0x0;
    *(uint8_t*)0x7fff001fe2c4 = 0x0;
    *(uint8_t*)0x7fff001fe2c3 = 0x0;
    *(uint8_t*)0x7fff001fe2c2 = 0x0;
    *(uint8_t*)0x7fff001fe2c1 = 0x0;
    *(uint128_t*)0x7fff001fe2c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe2df = 0x0;
    *(uint8_t*)0x7fff001fe2de = 0x0;
    *(uint8_t*)0x7fff001fe2dd = 0x0;
    *(uint8_t*)0x7fff001fe2dc = 0x0;
    *(uint8_t*)0x7fff001fe2db = 0x0;
    *(uint8_t*)0x7fff001fe2da = 0x0;
    *(uint8_t*)0x7fff001fe2d9 = 0x0;
    *(uint8_t*)0x7fff001fe2d8 = 0x0;
    *(uint8_t*)0x7fff001fe2d7 = 0x0;
    *(uint8_t*)0x7fff001fe2d6 = 0x0;
    *(uint8_t*)0x7fff001fe2d5 = 0x0;
    *(uint8_t*)0x7fff001fe2d4 = 0x0;
    *(uint8_t*)0x7fff001fe2d3 = 0x0;
    *(uint8_t*)0x7fff001fe2d2 = 0x0;
    *(uint8_t*)0x7fff001fe2d1 = 0x0;
    *(uint128_t*)0x7fff001fe2d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe2ef = 0x0;
    *(uint8_t*)0x7fff001fe2ee = 0x0;
    *(uint8_t*)0x7fff001fe2ed = 0x0;
    *(uint8_t*)0x7fff001fe2ec = 0x0;
    *(uint8_t*)0x7fff001fe2eb = 0x0;
    *(uint8_t*)0x7fff001fe2ea = 0x0;
    *(uint8_t*)0x7fff001fe2e9 = 0x0;
    *(uint8_t*)0x7fff001fe2e8 = 0x0;
    *(uint8_t*)0x7fff001fe2e7 = 0x0;
    *(uint8_t*)0x7fff001fe2e6 = 0x0;
    *(uint8_t*)0x7fff001fe2e5 = 0x0;
    *(uint8_t*)0x7fff001fe2e4 = 0x0;
    *(uint8_t*)0x7fff001fe2e3 = 0x0;
    *(uint8_t*)0x7fff001fe2e2 = 0x0;
    *(uint8_t*)0x7fff001fe2e1 = 0x0;
    *(uint128_t*)0x7fff001fe2e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe2ff = 0x0;
    *(uint8_t*)0x7fff001fe2fe = 0x0;
    *(uint8_t*)0x7fff001fe2fd = 0x0;
    *(uint8_t*)0x7fff001fe2fc = 0x0;
    *(uint8_t*)0x7fff001fe2fb = 0x0;
    *(uint8_t*)0x7fff001fe2fa = 0x0;
    *(uint8_t*)0x7fff001fe2f9 = 0x0;
    *(uint8_t*)0x7fff001fe2f8 = 0x0;
    *(uint8_t*)0x7fff001fe2f7 = 0x0;
    *(uint8_t*)0x7fff001fe2f6 = 0x0;
    *(uint8_t*)0x7fff001fe2f5 = 0x0;
    *(uint8_t*)0x7fff001fe2f4 = 0x0;
    *(uint8_t*)0x7fff001fe2f3 = 0x0;
    *(uint8_t*)0x7fff001fe2f2 = 0x0;
    *(uint8_t*)0x7fff001fe2f1 = 0x0;
    *(uint128_t*)0x7fff001fe2f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe30f = 0x0;
    *(uint8_t*)0x7fff001fe30e = 0x0;
    *(uint8_t*)0x7fff001fe30d = 0x0;
    *(uint8_t*)0x7fff001fe30c = 0x0;
    *(uint8_t*)0x7fff001fe30b = 0x0;
    *(uint8_t*)0x7fff001fe30a = 0x0;
    *(uint8_t*)0x7fff001fe309 = 0x0;
    *(uint8_t*)0x7fff001fe308 = 0x0;
    *(uint8_t*)0x7fff001fe307 = 0x0;
    *(uint8_t*)0x7fff001fe306 = 0x0;
    *(uint8_t*)0x7fff001fe305 = 0x0;
    *(uint8_t*)0x7fff001fe304 = 0x0;
    *(uint8_t*)0x7fff001fe303 = 0x0;
    *(uint8_t*)0x7fff001fe302 = 0x0;
    *(uint8_t*)0x7fff001fe301 = 0x0;
    *(uint128_t*)0x7fff001fe300 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe31f = 0x0;
    *(uint8_t*)0x7fff001fe31e = 0x0;
    *(uint8_t*)0x7fff001fe31d = 0x0;
    *(uint8_t*)0x7fff001fe31c = 0x0;
    *(uint8_t*)0x7fff001fe31b = 0x0;
    *(uint8_t*)0x7fff001fe31a = 0x0;
    *(uint8_t*)0x7fff001fe319 = 0x0;
    *(uint8_t*)0x7fff001fe318 = 0x0;
    *(uint8_t*)0x7fff001fe317 = 0x0;
    *(uint8_t*)0x7fff001fe316 = 0x0;
    *(uint8_t*)0x7fff001fe315 = 0x0;
    *(uint8_t*)0x7fff001fe314 = 0x0;
    *(uint8_t*)0x7fff001fe313 = 0x0;
    *(uint8_t*)0x7fff001fe312 = 0x0;
    *(uint8_t*)0x7fff001fe311 = 0x0;
    *(uint128_t*)0x7fff001fe310 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xbf8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe32f = 0x0;
    *(uint8_t*)0x7fff001fe32e = 0x0;
    *(uint8_t*)0x7fff001fe32d = 0x0;
    *(uint8_t*)0x7fff001fe32c = 0x0;
    *(uint8_t*)0x7fff001fe32b = 0x0;
    *(uint8_t*)0x7fff001fe32a = 0x0;
    *(uint8_t*)0x7fff001fe329 = 0x0;
    *(uint8_t*)0x7fff001fe328 = 0x0;
    *(uint8_t*)0x7fff001fe327 = 0x0;
    *(uint8_t*)0x7fff001fe326 = 0x0;
    *(uint8_t*)0x7fff001fe325 = 0x0;
    *(uint8_t*)0x7fff001fe324 = 0x0;
    *(uint8_t*)0x7fff001fe323 = 0x0;
    *(uint8_t*)0x7fff001fe322 = 0x0;
    *(uint8_t*)0x7fff001fe321 = 0x0;
    *(uint128_t*)0x7fff001fe320 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe33f = 0x0;
    *(uint8_t*)0x7fff001fe33e = 0x0;
    *(uint8_t*)0x7fff001fe33d = 0x0;
    *(uint8_t*)0x7fff001fe33c = 0x0;
    *(uint8_t*)0x7fff001fe33b = 0x0;
    *(uint8_t*)0x7fff001fe33a = 0x0;
    *(uint8_t*)0x7fff001fe339 = 0x0;
    *(uint8_t*)0x7fff001fe338 = 0x0;
    *(uint8_t*)0x7fff001fe337 = 0x0;
    *(uint8_t*)0x7fff001fe336 = 0x0;
    *(uint8_t*)0x7fff001fe335 = 0x0;
    *(uint8_t*)0x7fff001fe334 = 0x0;
    *(uint8_t*)0x7fff001fe333 = 0x0;
    *(uint8_t*)0x7fff001fe332 = 0x0;
    *(uint8_t*)0x7fff001fe331 = 0x0;
    *(uint128_t*)0x7fff001fe330 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe34f = 0x0;
    *(uint8_t*)0x7fff001fe34e = 0x0;
    *(uint8_t*)0x7fff001fe34d = 0x0;
    *(uint8_t*)0x7fff001fe34c = 0x0;
    *(uint8_t*)0x7fff001fe34b = 0x0;
    *(uint8_t*)0x7fff001fe34a = 0x0;
    *(uint8_t*)0x7fff001fe349 = 0x0;
    *(uint8_t*)0x7fff001fe348 = 0x0;
    *(uint8_t*)0x7fff001fe347 = 0x0;
    *(uint8_t*)0x7fff001fe346 = 0x0;
    *(uint8_t*)0x7fff001fe345 = 0x0;
    *(uint8_t*)0x7fff001fe344 = 0x0;
    *(uint8_t*)0x7fff001fe343 = 0x0;
    *(uint8_t*)0x7fff001fe342 = 0x0;
    *(uint8_t*)0x7fff001fe341 = 0x0;
    *(uint128_t*)0x7fff001fe340 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe35f = 0x0;
    *(uint8_t*)0x7fff001fe35e = 0x0;
    *(uint8_t*)0x7fff001fe35d = 0x0;
    *(uint8_t*)0x7fff001fe35c = 0x0;
    *(uint8_t*)0x7fff001fe35b = 0x0;
    *(uint8_t*)0x7fff001fe35a = 0x0;
    *(uint8_t*)0x7fff001fe359 = 0x0;
    *(uint8_t*)0x7fff001fe358 = 0x0;
    *(uint8_t*)0x7fff001fe357 = 0x0;
    *(uint8_t*)0x7fff001fe356 = 0x0;
    *(uint8_t*)0x7fff001fe355 = 0x0;
    *(uint8_t*)0x7fff001fe354 = 0x0;
    *(uint8_t*)0x7fff001fe353 = 0x0;
    *(uint8_t*)0x7fff001fe352 = 0x0;
    *(uint8_t*)0x7fff001fe351 = 0x0;
    *(uint128_t*)0x7fff001fe350 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe36f = 0x0;
    *(uint8_t*)0x7fff001fe36e = 0x0;
    *(uint8_t*)0x7fff001fe36d = 0x0;
    *(uint8_t*)0x7fff001fe36c = 0x0;
    *(uint8_t*)0x7fff001fe36b = 0x0;
    *(uint8_t*)0x7fff001fe36a = 0x0;
    *(uint8_t*)0x7fff001fe369 = 0x0;
    *(uint8_t*)0x7fff001fe368 = 0x0;
    *(uint8_t*)0x7fff001fe367 = 0x0;
    *(uint8_t*)0x7fff001fe366 = 0x0;
    *(uint8_t*)0x7fff001fe365 = 0x0;
    *(uint8_t*)0x7fff001fe364 = 0x0;
    *(uint8_t*)0x7fff001fe363 = 0x0;
    *(uint8_t*)0x7fff001fe362 = 0x0;
    *(uint8_t*)0x7fff001fe361 = 0x0;
    *(uint128_t*)0x7fff001fe360 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe37f = 0x0;
    *(uint8_t*)0x7fff001fe37e = 0x0;
    *(uint8_t*)0x7fff001fe37d = 0x0;
    *(uint8_t*)0x7fff001fe37c = 0x0;
    *(uint8_t*)0x7fff001fe37b = 0x0;
    *(uint8_t*)0x7fff001fe37a = 0x0;
    *(uint8_t*)0x7fff001fe379 = 0x0;
    *(uint8_t*)0x7fff001fe378 = 0x0;
    *(uint8_t*)0x7fff001fe377 = 0x0;
    *(uint8_t*)0x7fff001fe376 = 0x0;
    *(uint8_t*)0x7fff001fe375 = 0x0;
    *(uint8_t*)0x7fff001fe374 = 0x0;
    *(uint8_t*)0x7fff001fe373 = 0x0;
    *(uint8_t*)0x7fff001fe372 = 0x0;
    *(uint8_t*)0x7fff001fe371 = 0x0;
    *(uint128_t*)0x7fff001fe370 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe38f = 0x0;
    *(uint8_t*)0x7fff001fe38e = 0x0;
    *(uint8_t*)0x7fff001fe38d = 0x0;
    *(uint8_t*)0x7fff001fe38c = 0x0;
    *(uint8_t*)0x7fff001fe38b = 0x0;
    *(uint8_t*)0x7fff001fe38a = 0x0;
    *(uint8_t*)0x7fff001fe389 = 0x0;
    *(uint8_t*)0x7fff001fe388 = 0x0;
    *(uint8_t*)0x7fff001fe387 = 0x0;
    *(uint8_t*)0x7fff001fe386 = 0x0;
    *(uint8_t*)0x7fff001fe385 = 0x0;
    *(uint8_t*)0x7fff001fe384 = 0x0;
    *(uint8_t*)0x7fff001fe383 = 0x0;
    *(uint8_t*)0x7fff001fe382 = 0x0;
    *(uint8_t*)0x7fff001fe381 = 0x0;
    *(uint128_t*)0x7fff001fe380 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe39f = 0x0;
    *(uint8_t*)0x7fff001fe39e = 0x0;
    *(uint8_t*)0x7fff001fe39d = 0x0;
    *(uint8_t*)0x7fff001fe39c = 0x0;
    *(uint8_t*)0x7fff001fe39b = 0x0;
    *(uint8_t*)0x7fff001fe39a = 0x0;
    *(uint8_t*)0x7fff001fe399 = 0x0;
    *(uint8_t*)0x7fff001fe398 = 0x0;
    *(uint8_t*)0x7fff001fe397 = 0x0;
    *(uint8_t*)0x7fff001fe396 = 0x0;
    *(uint8_t*)0x7fff001fe395 = 0x0;
    *(uint8_t*)0x7fff001fe394 = 0x0;
    *(uint8_t*)0x7fff001fe393 = 0x0;
    *(uint8_t*)0x7fff001fe392 = 0x0;
    *(uint8_t*)0x7fff001fe391 = 0x0;
    *(uint128_t*)0x7fff001fe390 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xb78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe3af = 0x0;
    *(uint8_t*)0x7fff001fe3ae = 0x0;
    *(uint8_t*)0x7fff001fe3ad = 0x0;
    *(uint8_t*)0x7fff001fe3ac = 0x0;
    *(uint8_t*)0x7fff001fe3ab = 0x0;
    *(uint8_t*)0x7fff001fe3aa = 0x0;
    *(uint8_t*)0x7fff001fe3a9 = 0x0;
    *(uint8_t*)0x7fff001fe3a8 = 0x0;
    *(uint8_t*)0x7fff001fe3a7 = 0x0;
    *(uint8_t*)0x7fff001fe3a6 = 0x0;
    *(uint8_t*)0x7fff001fe3a5 = 0x0;
    *(uint8_t*)0x7fff001fe3a4 = 0x0;
    *(uint8_t*)0x7fff001fe3a3 = 0x0;
    *(uint8_t*)0x7fff001fe3a2 = 0x0;
    *(uint8_t*)0x7fff001fe3a1 = 0x0;
    *(uint128_t*)0x7fff001fe3a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe3bf = 0x0;
    *(uint8_t*)0x7fff001fe3be = 0x0;
    *(uint8_t*)0x7fff001fe3bd = 0x0;
    *(uint8_t*)0x7fff001fe3bc = 0x0;
    *(uint8_t*)0x7fff001fe3bb = 0x0;
    *(uint8_t*)0x7fff001fe3ba = 0x0;
    *(uint8_t*)0x7fff001fe3b9 = 0x0;
    *(uint8_t*)0x7fff001fe3b8 = 0x0;
    *(uint8_t*)0x7fff001fe3b7 = 0x0;
    *(uint8_t*)0x7fff001fe3b6 = 0x0;
    *(uint8_t*)0x7fff001fe3b5 = 0x0;
    *(uint8_t*)0x7fff001fe3b4 = 0x0;
    *(uint8_t*)0x7fff001fe3b3 = 0x0;
    *(uint8_t*)0x7fff001fe3b2 = 0x0;
    *(uint8_t*)0x7fff001fe3b1 = 0x0;
    *(uint128_t*)0x7fff001fe3b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe3cf = 0x0;
    *(uint8_t*)0x7fff001fe3ce = 0x0;
    *(uint8_t*)0x7fff001fe3cd = 0x0;
    *(uint8_t*)0x7fff001fe3cc = 0x0;
    *(uint8_t*)0x7fff001fe3cb = 0x0;
    *(uint8_t*)0x7fff001fe3ca = 0x0;
    *(uint8_t*)0x7fff001fe3c9 = 0x0;
    *(uint8_t*)0x7fff001fe3c8 = 0x0;
    *(uint8_t*)0x7fff001fe3c7 = 0x0;
    *(uint8_t*)0x7fff001fe3c6 = 0x0;
    *(uint8_t*)0x7fff001fe3c5 = 0x0;
    *(uint8_t*)0x7fff001fe3c4 = 0x0;
    *(uint8_t*)0x7fff001fe3c3 = 0x0;
    *(uint8_t*)0x7fff001fe3c2 = 0x0;
    *(uint8_t*)0x7fff001fe3c1 = 0x0;
    *(uint128_t*)0x7fff001fe3c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe3df = 0x0;
    *(uint8_t*)0x7fff001fe3de = 0x0;
    *(uint8_t*)0x7fff001fe3dd = 0x0;
    *(uint8_t*)0x7fff001fe3dc = 0x0;
    *(uint8_t*)0x7fff001fe3db = 0x0;
    *(uint8_t*)0x7fff001fe3da = 0x0;
    *(uint8_t*)0x7fff001fe3d9 = 0x0;
    *(uint8_t*)0x7fff001fe3d8 = 0x0;
    *(uint8_t*)0x7fff001fe3d7 = 0x0;
    *(uint8_t*)0x7fff001fe3d6 = 0x0;
    *(uint8_t*)0x7fff001fe3d5 = 0x0;
    *(uint8_t*)0x7fff001fe3d4 = 0x0;
    *(uint8_t*)0x7fff001fe3d3 = 0x0;
    *(uint8_t*)0x7fff001fe3d2 = 0x0;
    *(uint8_t*)0x7fff001fe3d1 = 0x0;
    *(uint128_t*)0x7fff001fe3d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe3ef = 0x0;
    *(uint8_t*)0x7fff001fe3ee = 0x0;
    *(uint8_t*)0x7fff001fe3ed = 0x0;
    *(uint8_t*)0x7fff001fe3ec = 0x0;
    *(uint8_t*)0x7fff001fe3eb = 0x0;
    *(uint8_t*)0x7fff001fe3ea = 0x0;
    *(uint8_t*)0x7fff001fe3e9 = 0x0;
    *(uint8_t*)0x7fff001fe3e8 = 0x0;
    *(uint8_t*)0x7fff001fe3e7 = 0x0;
    *(uint8_t*)0x7fff001fe3e6 = 0x0;
    *(uint8_t*)0x7fff001fe3e5 = 0x0;
    *(uint8_t*)0x7fff001fe3e4 = 0x0;
    *(uint8_t*)0x7fff001fe3e3 = 0x0;
    *(uint8_t*)0x7fff001fe3e2 = 0x0;
    *(uint8_t*)0x7fff001fe3e1 = 0x0;
    *(uint128_t*)0x7fff001fe3e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe3ff = 0x0;
    *(uint8_t*)0x7fff001fe3fe = 0x0;
    *(uint8_t*)0x7fff001fe3fd = 0x0;
    *(uint8_t*)0x7fff001fe3fc = 0x0;
    *(uint8_t*)0x7fff001fe3fb = 0x0;
    *(uint8_t*)0x7fff001fe3fa = 0x0;
    *(uint8_t*)0x7fff001fe3f9 = 0x0;
    *(uint8_t*)0x7fff001fe3f8 = 0x0;
    *(uint8_t*)0x7fff001fe3f7 = 0x0;
    *(uint8_t*)0x7fff001fe3f6 = 0x0;
    *(uint8_t*)0x7fff001fe3f5 = 0x0;
    *(uint8_t*)0x7fff001fe3f4 = 0x0;
    *(uint8_t*)0x7fff001fe3f3 = 0x0;
    *(uint8_t*)0x7fff001fe3f2 = 0x0;
    *(uint8_t*)0x7fff001fe3f1 = 0x0;
    *(uint128_t*)0x7fff001fe3f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe40f = 0x0;
    *(uint8_t*)0x7fff001fe40e = 0x0;
    *(uint8_t*)0x7fff001fe40d = 0x0;
    *(uint8_t*)0x7fff001fe40c = 0x0;
    *(uint8_t*)0x7fff001fe40b = 0x0;
    *(uint8_t*)0x7fff001fe40a = 0x0;
    *(uint8_t*)0x7fff001fe409 = 0x0;
    *(uint8_t*)0x7fff001fe408 = 0x0;
    *(uint8_t*)0x7fff001fe407 = 0x0;
    *(uint8_t*)0x7fff001fe406 = 0x0;
    *(uint8_t*)0x7fff001fe405 = 0x0;
    *(uint8_t*)0x7fff001fe404 = 0x0;
    *(uint8_t*)0x7fff001fe403 = 0x0;
    *(uint8_t*)0x7fff001fe402 = 0x0;
    *(uint8_t*)0x7fff001fe401 = 0x0;
    *(uint128_t*)0x7fff001fe400 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe41f = 0x0;
    *(uint8_t*)0x7fff001fe41e = 0x0;
    *(uint8_t*)0x7fff001fe41d = 0x0;
    *(uint8_t*)0x7fff001fe41c = 0x0;
    *(uint8_t*)0x7fff001fe41b = 0x0;
    *(uint8_t*)0x7fff001fe41a = 0x0;
    *(uint8_t*)0x7fff001fe419 = 0x0;
    *(uint8_t*)0x7fff001fe418 = 0x0;
    *(uint8_t*)0x7fff001fe417 = 0x0;
    *(uint8_t*)0x7fff001fe416 = 0x0;
    *(uint8_t*)0x7fff001fe415 = 0x0;
    *(uint8_t*)0x7fff001fe414 = 0x0;
    *(uint8_t*)0x7fff001fe413 = 0x0;
    *(uint8_t*)0x7fff001fe412 = 0x0;
    *(uint8_t*)0x7fff001fe411 = 0x0;
    *(uint128_t*)0x7fff001fe410 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xaf8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe42f = 0x0;
    *(uint8_t*)0x7fff001fe42e = 0x0;
    *(uint8_t*)0x7fff001fe42d = 0x0;
    *(uint8_t*)0x7fff001fe42c = 0x0;
    *(uint8_t*)0x7fff001fe42b = 0x0;
    *(uint8_t*)0x7fff001fe42a = 0x0;
    *(uint8_t*)0x7fff001fe429 = 0x0;
    *(uint8_t*)0x7fff001fe428 = 0x0;
    *(uint8_t*)0x7fff001fe427 = 0x0;
    *(uint8_t*)0x7fff001fe426 = 0x0;
    *(uint8_t*)0x7fff001fe425 = 0x0;
    *(uint8_t*)0x7fff001fe424 = 0x0;
    *(uint8_t*)0x7fff001fe423 = 0x0;
    *(uint8_t*)0x7fff001fe422 = 0x0;
    *(uint8_t*)0x7fff001fe421 = 0x0;
    *(uint128_t*)0x7fff001fe420 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe43f = 0x0;
    *(uint8_t*)0x7fff001fe43e = 0x0;
    *(uint8_t*)0x7fff001fe43d = 0x0;
    *(uint8_t*)0x7fff001fe43c = 0x0;
    *(uint8_t*)0x7fff001fe43b = 0x0;
    *(uint8_t*)0x7fff001fe43a = 0x0;
    *(uint8_t*)0x7fff001fe439 = 0x0;
    *(uint8_t*)0x7fff001fe438 = 0x0;
    *(uint8_t*)0x7fff001fe437 = 0x0;
    *(uint8_t*)0x7fff001fe436 = 0x0;
    *(uint8_t*)0x7fff001fe435 = 0x0;
    *(uint8_t*)0x7fff001fe434 = 0x0;
    *(uint8_t*)0x7fff001fe433 = 0x0;
    *(uint8_t*)0x7fff001fe432 = 0x0;
    *(uint8_t*)0x7fff001fe431 = 0x0;
    *(uint128_t*)0x7fff001fe430 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe44f = 0x0;
    *(uint8_t*)0x7fff001fe44e = 0x0;
    *(uint8_t*)0x7fff001fe44d = 0x0;
    *(uint8_t*)0x7fff001fe44c = 0x0;
    *(uint8_t*)0x7fff001fe44b = 0x0;
    *(uint8_t*)0x7fff001fe44a = 0x0;
    *(uint8_t*)0x7fff001fe449 = 0x0;
    *(uint8_t*)0x7fff001fe448 = 0x0;
    *(uint8_t*)0x7fff001fe447 = 0x0;
    *(uint8_t*)0x7fff001fe446 = 0x0;
    *(uint8_t*)0x7fff001fe445 = 0x0;
    *(uint8_t*)0x7fff001fe444 = 0x0;
    *(uint8_t*)0x7fff001fe443 = 0x0;
    *(uint8_t*)0x7fff001fe442 = 0x0;
    *(uint8_t*)0x7fff001fe441 = 0x0;
    *(uint128_t*)0x7fff001fe440 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe45f = 0x0;
    *(uint8_t*)0x7fff001fe45e = 0x0;
    *(uint8_t*)0x7fff001fe45d = 0x0;
    *(uint8_t*)0x7fff001fe45c = 0x0;
    *(uint8_t*)0x7fff001fe45b = 0x0;
    *(uint8_t*)0x7fff001fe45a = 0x0;
    *(uint8_t*)0x7fff001fe459 = 0x0;
    *(uint8_t*)0x7fff001fe458 = 0x0;
    *(uint8_t*)0x7fff001fe457 = 0x0;
    *(uint8_t*)0x7fff001fe456 = 0x0;
    *(uint8_t*)0x7fff001fe455 = 0x0;
    *(uint8_t*)0x7fff001fe454 = 0x0;
    *(uint8_t*)0x7fff001fe453 = 0x0;
    *(uint8_t*)0x7fff001fe452 = 0x0;
    *(uint8_t*)0x7fff001fe451 = 0x0;
    *(uint128_t*)0x7fff001fe450 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe46f = 0x0;
    *(uint8_t*)0x7fff001fe46e = 0x0;
    *(uint8_t*)0x7fff001fe46d = 0x0;
    *(uint8_t*)0x7fff001fe46c = 0x0;
    *(uint8_t*)0x7fff001fe46b = 0x0;
    *(uint8_t*)0x7fff001fe46a = 0x0;
    *(uint8_t*)0x7fff001fe469 = 0x0;
    *(uint8_t*)0x7fff001fe468 = 0x0;
    *(uint8_t*)0x7fff001fe467 = 0x0;
    *(uint8_t*)0x7fff001fe466 = 0x0;
    *(uint8_t*)0x7fff001fe465 = 0x0;
    *(uint8_t*)0x7fff001fe464 = 0x0;
    *(uint8_t*)0x7fff001fe463 = 0x0;
    *(uint8_t*)0x7fff001fe462 = 0x0;
    *(uint8_t*)0x7fff001fe461 = 0x0;
    *(uint128_t*)0x7fff001fe460 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe47f = 0x0;
    *(uint8_t*)0x7fff001fe47e = 0x0;
    *(uint8_t*)0x7fff001fe47d = 0x0;
    *(uint8_t*)0x7fff001fe47c = 0x0;
    *(uint8_t*)0x7fff001fe47b = 0x0;
    *(uint8_t*)0x7fff001fe47a = 0x0;
    *(uint8_t*)0x7fff001fe479 = 0x0;
    *(uint8_t*)0x7fff001fe478 = 0x0;
    *(uint8_t*)0x7fff001fe477 = 0x0;
    *(uint8_t*)0x7fff001fe476 = 0x0;
    *(uint8_t*)0x7fff001fe475 = 0x0;
    *(uint8_t*)0x7fff001fe474 = 0x0;
    *(uint8_t*)0x7fff001fe473 = 0x0;
    *(uint8_t*)0x7fff001fe472 = 0x0;
    *(uint8_t*)0x7fff001fe471 = 0x0;
    *(uint128_t*)0x7fff001fe470 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe48f = 0x0;
    *(uint8_t*)0x7fff001fe48e = 0x0;
    *(uint8_t*)0x7fff001fe48d = 0x0;
    *(uint8_t*)0x7fff001fe48c = 0x0;
    *(uint8_t*)0x7fff001fe48b = 0x0;
    *(uint8_t*)0x7fff001fe48a = 0x0;
    *(uint8_t*)0x7fff001fe489 = 0x0;
    *(uint8_t*)0x7fff001fe488 = 0x0;
    *(uint8_t*)0x7fff001fe487 = 0x0;
    *(uint8_t*)0x7fff001fe486 = 0x0;
    *(uint8_t*)0x7fff001fe485 = 0x0;
    *(uint8_t*)0x7fff001fe484 = 0x0;
    *(uint8_t*)0x7fff001fe483 = 0x0;
    *(uint8_t*)0x7fff001fe482 = 0x0;
    *(uint8_t*)0x7fff001fe481 = 0x0;
    *(uint128_t*)0x7fff001fe480 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe49f = 0x0;
    *(uint8_t*)0x7fff001fe49e = 0x0;
    *(uint8_t*)0x7fff001fe49d = 0x0;
    *(uint8_t*)0x7fff001fe49c = 0x0;
    *(uint8_t*)0x7fff001fe49b = 0x0;
    *(uint8_t*)0x7fff001fe49a = 0x0;
    *(uint8_t*)0x7fff001fe499 = 0x0;
    *(uint8_t*)0x7fff001fe498 = 0x0;
    *(uint8_t*)0x7fff001fe497 = 0x0;
    *(uint8_t*)0x7fff001fe496 = 0x0;
    *(uint8_t*)0x7fff001fe495 = 0x0;
    *(uint8_t*)0x7fff001fe494 = 0x0;
    *(uint8_t*)0x7fff001fe493 = 0x0;
    *(uint8_t*)0x7fff001fe492 = 0x0;
    *(uint8_t*)0x7fff001fe491 = 0x0;
    *(uint128_t*)0x7fff001fe490 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xa78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe4af = 0x0;
    *(uint8_t*)0x7fff001fe4ae = 0x0;
    *(uint8_t*)0x7fff001fe4ad = 0x0;
    *(uint8_t*)0x7fff001fe4ac = 0x0;
    *(uint8_t*)0x7fff001fe4ab = 0x0;
    *(uint8_t*)0x7fff001fe4aa = 0x0;
    *(uint8_t*)0x7fff001fe4a9 = 0x0;
    *(uint8_t*)0x7fff001fe4a8 = 0x0;
    *(uint8_t*)0x7fff001fe4a7 = 0x0;
    *(uint8_t*)0x7fff001fe4a6 = 0x0;
    *(uint8_t*)0x7fff001fe4a5 = 0x0;
    *(uint8_t*)0x7fff001fe4a4 = 0x0;
    *(uint8_t*)0x7fff001fe4a3 = 0x0;
    *(uint8_t*)0x7fff001fe4a2 = 0x0;
    *(uint8_t*)0x7fff001fe4a1 = 0x0;
    *(uint128_t*)0x7fff001fe4a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe4bf = 0x0;
    *(uint8_t*)0x7fff001fe4be = 0x0;
    *(uint8_t*)0x7fff001fe4bd = 0x0;
    *(uint8_t*)0x7fff001fe4bc = 0x0;
    *(uint8_t*)0x7fff001fe4bb = 0x0;
    *(uint8_t*)0x7fff001fe4ba = 0x0;
    *(uint8_t*)0x7fff001fe4b9 = 0x0;
    *(uint8_t*)0x7fff001fe4b8 = 0x0;
    *(uint8_t*)0x7fff001fe4b7 = 0x0;
    *(uint8_t*)0x7fff001fe4b6 = 0x0;
    *(uint8_t*)0x7fff001fe4b5 = 0x0;
    *(uint8_t*)0x7fff001fe4b4 = 0x0;
    *(uint8_t*)0x7fff001fe4b3 = 0x0;
    *(uint8_t*)0x7fff001fe4b2 = 0x0;
    *(uint8_t*)0x7fff001fe4b1 = 0x0;
    *(uint128_t*)0x7fff001fe4b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe4cf = 0x0;
    *(uint8_t*)0x7fff001fe4ce = 0x0;
    *(uint8_t*)0x7fff001fe4cd = 0x0;
    *(uint8_t*)0x7fff001fe4cc = 0x0;
    *(uint8_t*)0x7fff001fe4cb = 0x0;
    *(uint8_t*)0x7fff001fe4ca = 0x0;
    *(uint8_t*)0x7fff001fe4c9 = 0x0;
    *(uint8_t*)0x7fff001fe4c8 = 0x0;
    *(uint8_t*)0x7fff001fe4c7 = 0x0;
    *(uint8_t*)0x7fff001fe4c6 = 0x0;
    *(uint8_t*)0x7fff001fe4c5 = 0x0;
    *(uint8_t*)0x7fff001fe4c4 = 0x0;
    *(uint8_t*)0x7fff001fe4c3 = 0x0;
    *(uint8_t*)0x7fff001fe4c2 = 0x0;
    *(uint8_t*)0x7fff001fe4c1 = 0x0;
    *(uint128_t*)0x7fff001fe4c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe4df = 0x0;
    *(uint8_t*)0x7fff001fe4de = 0x0;
    *(uint8_t*)0x7fff001fe4dd = 0x0;
    *(uint8_t*)0x7fff001fe4dc = 0x0;
    *(uint8_t*)0x7fff001fe4db = 0x0;
    *(uint8_t*)0x7fff001fe4da = 0x0;
    *(uint8_t*)0x7fff001fe4d9 = 0x0;
    *(uint8_t*)0x7fff001fe4d8 = 0x0;
    *(uint8_t*)0x7fff001fe4d7 = 0x0;
    *(uint8_t*)0x7fff001fe4d6 = 0x0;
    *(uint8_t*)0x7fff001fe4d5 = 0x0;
    *(uint8_t*)0x7fff001fe4d4 = 0x0;
    *(uint8_t*)0x7fff001fe4d3 = 0x0;
    *(uint8_t*)0x7fff001fe4d2 = 0x0;
    *(uint8_t*)0x7fff001fe4d1 = 0x0;
    *(uint128_t*)0x7fff001fe4d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe4ef = 0x0;
    *(uint8_t*)0x7fff001fe4ee = 0x0;
    *(uint8_t*)0x7fff001fe4ed = 0x0;
    *(uint8_t*)0x7fff001fe4ec = 0x0;
    *(uint8_t*)0x7fff001fe4eb = 0x0;
    *(uint8_t*)0x7fff001fe4ea = 0x0;
    *(uint8_t*)0x7fff001fe4e9 = 0x0;
    *(uint8_t*)0x7fff001fe4e8 = 0x0;
    *(uint8_t*)0x7fff001fe4e7 = 0x0;
    *(uint8_t*)0x7fff001fe4e6 = 0x0;
    *(uint8_t*)0x7fff001fe4e5 = 0x0;
    *(uint8_t*)0x7fff001fe4e4 = 0x0;
    *(uint8_t*)0x7fff001fe4e3 = 0x0;
    *(uint8_t*)0x7fff001fe4e2 = 0x0;
    *(uint8_t*)0x7fff001fe4e1 = 0x0;
    *(uint128_t*)0x7fff001fe4e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe4ff = 0x0;
    *(uint8_t*)0x7fff001fe4fe = 0x0;
    *(uint8_t*)0x7fff001fe4fd = 0x0;
    *(uint8_t*)0x7fff001fe4fc = 0x0;
    *(uint8_t*)0x7fff001fe4fb = 0x0;
    *(uint8_t*)0x7fff001fe4fa = 0x0;
    *(uint8_t*)0x7fff001fe4f9 = 0x0;
    *(uint8_t*)0x7fff001fe4f8 = 0x0;
    *(uint8_t*)0x7fff001fe4f7 = 0x0;
    *(uint8_t*)0x7fff001fe4f6 = 0x0;
    *(uint8_t*)0x7fff001fe4f5 = 0x0;
    *(uint8_t*)0x7fff001fe4f4 = 0x0;
    *(uint8_t*)0x7fff001fe4f3 = 0x0;
    *(uint8_t*)0x7fff001fe4f2 = 0x0;
    *(uint8_t*)0x7fff001fe4f1 = 0x0;
    *(uint128_t*)0x7fff001fe4f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe50f = 0x0;
    *(uint8_t*)0x7fff001fe50e = 0x0;
    *(uint8_t*)0x7fff001fe50d = 0x0;
    *(uint8_t*)0x7fff001fe50c = 0x0;
    *(uint8_t*)0x7fff001fe50b = 0x0;
    *(uint8_t*)0x7fff001fe50a = 0x0;
    *(uint8_t*)0x7fff001fe509 = 0x0;
    *(uint8_t*)0x7fff001fe508 = 0x0;
    *(uint8_t*)0x7fff001fe507 = 0x0;
    *(uint8_t*)0x7fff001fe506 = 0x0;
    *(uint8_t*)0x7fff001fe505 = 0x0;
    *(uint8_t*)0x7fff001fe504 = 0x0;
    *(uint8_t*)0x7fff001fe503 = 0x0;
    *(uint8_t*)0x7fff001fe502 = 0x0;
    *(uint8_t*)0x7fff001fe501 = 0x0;
    *(uint128_t*)0x7fff001fe500 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe51f = 0x0;
    *(uint8_t*)0x7fff001fe51e = 0x0;
    *(uint8_t*)0x7fff001fe51d = 0x0;
    *(uint8_t*)0x7fff001fe51c = 0x0;
    *(uint8_t*)0x7fff001fe51b = 0x0;
    *(uint8_t*)0x7fff001fe51a = 0x0;
    *(uint8_t*)0x7fff001fe519 = 0x0;
    *(uint8_t*)0x7fff001fe518 = 0x0;
    *(uint8_t*)0x7fff001fe517 = 0x0;
    *(uint8_t*)0x7fff001fe516 = 0x0;
    *(uint8_t*)0x7fff001fe515 = 0x0;
    *(uint8_t*)0x7fff001fe514 = 0x0;
    *(uint8_t*)0x7fff001fe513 = 0x0;
    *(uint8_t*)0x7fff001fe512 = 0x0;
    *(uint8_t*)0x7fff001fe511 = 0x0;
    *(uint128_t*)0x7fff001fe510 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe52f = 0x0;
    *(uint8_t*)0x7fff001fe52e = 0x0;
    *(uint8_t*)0x7fff001fe52d = 0x0;
    *(uint8_t*)0x7fff001fe52c = 0x0;
    *(uint8_t*)0x7fff001fe52b = 0x0;
    *(uint8_t*)0x7fff001fe52a = 0x0;
    *(uint8_t*)0x7fff001fe529 = 0x0;
    *(uint8_t*)0x7fff001fe528 = 0x0;
    *(uint8_t*)0x7fff001fe527 = 0x0;
    *(uint8_t*)0x7fff001fe526 = 0x0;
    *(uint8_t*)0x7fff001fe525 = 0x0;
    *(uint8_t*)0x7fff001fe524 = 0x0;
    *(uint8_t*)0x7fff001fe523 = 0x0;
    *(uint8_t*)0x7fff001fe522 = 0x0;
    *(uint8_t*)0x7fff001fe521 = 0x0;
    *(uint128_t*)0x7fff001fe520 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe53f = 0x0;
    *(uint8_t*)0x7fff001fe53e = 0x0;
    *(uint8_t*)0x7fff001fe53d = 0x0;
    *(uint8_t*)0x7fff001fe53c = 0x0;
    *(uint8_t*)0x7fff001fe53b = 0x0;
    *(uint8_t*)0x7fff001fe53a = 0x0;
    *(uint8_t*)0x7fff001fe539 = 0x0;
    *(uint8_t*)0x7fff001fe538 = 0x0;
    *(uint8_t*)0x7fff001fe537 = 0x0;
    *(uint8_t*)0x7fff001fe536 = 0x0;
    *(uint8_t*)0x7fff001fe535 = 0x0;
    *(uint8_t*)0x7fff001fe534 = 0x0;
    *(uint8_t*)0x7fff001fe533 = 0x0;
    *(uint8_t*)0x7fff001fe532 = 0x0;
    *(uint8_t*)0x7fff001fe531 = 0x0;
    *(uint128_t*)0x7fff001fe530 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe54f = 0x0;
    *(uint8_t*)0x7fff001fe54e = 0x0;
    *(uint8_t*)0x7fff001fe54d = 0x0;
    *(uint8_t*)0x7fff001fe54c = 0x0;
    *(uint8_t*)0x7fff001fe54b = 0x0;
    *(uint8_t*)0x7fff001fe54a = 0x0;
    *(uint8_t*)0x7fff001fe549 = 0x0;
    *(uint8_t*)0x7fff001fe548 = 0x0;
    *(uint8_t*)0x7fff001fe547 = 0x0;
    *(uint8_t*)0x7fff001fe546 = 0x0;
    *(uint8_t*)0x7fff001fe545 = 0x0;
    *(uint8_t*)0x7fff001fe544 = 0x0;
    *(uint8_t*)0x7fff001fe543 = 0x0;
    *(uint8_t*)0x7fff001fe542 = 0x0;
    *(uint8_t*)0x7fff001fe541 = 0x0;
    *(uint128_t*)0x7fff001fe540 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe55f = 0x0;
    *(uint8_t*)0x7fff001fe55e = 0x0;
    *(uint8_t*)0x7fff001fe55d = 0x0;
    *(uint8_t*)0x7fff001fe55c = 0x0;
    *(uint8_t*)0x7fff001fe55b = 0x0;
    *(uint8_t*)0x7fff001fe55a = 0x0;
    *(uint8_t*)0x7fff001fe559 = 0x0;
    *(uint8_t*)0x7fff001fe558 = 0x0;
    *(uint8_t*)0x7fff001fe557 = 0x0;
    *(uint8_t*)0x7fff001fe556 = 0x0;
    *(uint8_t*)0x7fff001fe555 = 0x0;
    *(uint8_t*)0x7fff001fe554 = 0x0;
    *(uint8_t*)0x7fff001fe553 = 0x0;
    *(uint8_t*)0x7fff001fe552 = 0x0;
    *(uint8_t*)0x7fff001fe551 = 0x0;
    *(uint128_t*)0x7fff001fe550 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe56f = 0x0;
    *(uint8_t*)0x7fff001fe56e = 0x0;
    *(uint8_t*)0x7fff001fe56d = 0x0;
    *(uint8_t*)0x7fff001fe56c = 0x0;
    *(uint8_t*)0x7fff001fe56b = 0x0;
    *(uint8_t*)0x7fff001fe56a = 0x0;
    *(uint8_t*)0x7fff001fe569 = 0x0;
    *(uint8_t*)0x7fff001fe568 = 0x0;
    *(uint8_t*)0x7fff001fe567 = 0x0;
    *(uint8_t*)0x7fff001fe566 = 0x0;
    *(uint8_t*)0x7fff001fe565 = 0x0;
    *(uint8_t*)0x7fff001fe564 = 0x0;
    *(uint8_t*)0x7fff001fe563 = 0x0;
    *(uint8_t*)0x7fff001fe562 = 0x0;
    *(uint8_t*)0x7fff001fe561 = 0x0;
    *(uint128_t*)0x7fff001fe560 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe57f = 0x0;
    *(uint8_t*)0x7fff001fe57e = 0x0;
    *(uint8_t*)0x7fff001fe57d = 0x0;
    *(uint8_t*)0x7fff001fe57c = 0x0;
    *(uint8_t*)0x7fff001fe57b = 0x0;
    *(uint8_t*)0x7fff001fe57a = 0x0;
    *(uint8_t*)0x7fff001fe579 = 0x0;
    *(uint8_t*)0x7fff001fe578 = 0x0;
    *(uint8_t*)0x7fff001fe577 = 0x0;
    *(uint8_t*)0x7fff001fe576 = 0x0;
    *(uint8_t*)0x7fff001fe575 = 0x0;
    *(uint8_t*)0x7fff001fe574 = 0x0;
    *(uint8_t*)0x7fff001fe573 = 0x0;
    *(uint8_t*)0x7fff001fe572 = 0x0;
    *(uint8_t*)0x7fff001fe571 = 0x0;
    *(uint128_t*)0x7fff001fe570 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe58f = 0x0;
    *(uint8_t*)0x7fff001fe58e = 0x0;
    *(uint8_t*)0x7fff001fe58d = 0x0;
    *(uint8_t*)0x7fff001fe58c = 0x0;
    *(uint8_t*)0x7fff001fe58b = 0x0;
    *(uint8_t*)0x7fff001fe58a = 0x0;
    *(uint8_t*)0x7fff001fe589 = 0x0;
    *(uint8_t*)0x7fff001fe588 = 0x0;
    *(uint8_t*)0x7fff001fe587 = 0x0;
    *(uint8_t*)0x7fff001fe586 = 0x0;
    *(uint8_t*)0x7fff001fe585 = 0x0;
    *(uint8_t*)0x7fff001fe584 = 0x0;
    *(uint8_t*)0x7fff001fe583 = 0x0;
    *(uint8_t*)0x7fff001fe582 = 0x0;
    *(uint8_t*)0x7fff001fe581 = 0x0;
    *(uint128_t*)0x7fff001fe580 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe59f = 0x0;
    *(uint8_t*)0x7fff001fe59e = 0x0;
    *(uint8_t*)0x7fff001fe59d = 0x0;
    *(uint8_t*)0x7fff001fe59c = 0x0;
    *(uint8_t*)0x7fff001fe59b = 0x0;
    *(uint8_t*)0x7fff001fe59a = 0x0;
    *(uint8_t*)0x7fff001fe599 = 0x0;
    *(uint8_t*)0x7fff001fe598 = 0x0;
    *(uint8_t*)0x7fff001fe597 = 0x0;
    *(uint8_t*)0x7fff001fe596 = 0x0;
    *(uint8_t*)0x7fff001fe595 = 0x0;
    *(uint8_t*)0x7fff001fe594 = 0x0;
    *(uint8_t*)0x7fff001fe593 = 0x0;
    *(uint8_t*)0x7fff001fe592 = 0x0;
    *(uint8_t*)0x7fff001fe591 = 0x0;
    *(uint128_t*)0x7fff001fe590 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x978;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe5af = 0x0;
    *(uint8_t*)0x7fff001fe5ae = 0x0;
    *(uint8_t*)0x7fff001fe5ad = 0x0;
    *(uint8_t*)0x7fff001fe5ac = 0x0;
    *(uint8_t*)0x7fff001fe5ab = 0x0;
    *(uint8_t*)0x7fff001fe5aa = 0x0;
    *(uint8_t*)0x7fff001fe5a9 = 0x0;
    *(uint8_t*)0x7fff001fe5a8 = 0x0;
    *(uint8_t*)0x7fff001fe5a7 = 0x0;
    *(uint8_t*)0x7fff001fe5a6 = 0x0;
    *(uint8_t*)0x7fff001fe5a5 = 0x0;
    *(uint8_t*)0x7fff001fe5a4 = 0x0;
    *(uint8_t*)0x7fff001fe5a3 = 0x0;
    *(uint8_t*)0x7fff001fe5a2 = 0x0;
    *(uint8_t*)0x7fff001fe5a1 = 0x0;
    *(uint128_t*)0x7fff001fe5a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe5bf = 0x0;
    *(uint8_t*)0x7fff001fe5be = 0x0;
    *(uint8_t*)0x7fff001fe5bd = 0x0;
    *(uint8_t*)0x7fff001fe5bc = 0x0;
    *(uint8_t*)0x7fff001fe5bb = 0x0;
    *(uint8_t*)0x7fff001fe5ba = 0x0;
    *(uint8_t*)0x7fff001fe5b9 = 0x0;
    *(uint8_t*)0x7fff001fe5b8 = 0x0;
    *(uint8_t*)0x7fff001fe5b7 = 0x0;
    *(uint8_t*)0x7fff001fe5b6 = 0x0;
    *(uint8_t*)0x7fff001fe5b5 = 0x0;
    *(uint8_t*)0x7fff001fe5b4 = 0x0;
    *(uint8_t*)0x7fff001fe5b3 = 0x0;
    *(uint8_t*)0x7fff001fe5b2 = 0x0;
    *(uint8_t*)0x7fff001fe5b1 = 0x0;
    *(uint128_t*)0x7fff001fe5b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe5cf = 0x0;
    *(uint8_t*)0x7fff001fe5ce = 0x0;
    *(uint8_t*)0x7fff001fe5cd = 0x0;
    *(uint8_t*)0x7fff001fe5cc = 0x0;
    *(uint8_t*)0x7fff001fe5cb = 0x0;
    *(uint8_t*)0x7fff001fe5ca = 0x0;
    *(uint8_t*)0x7fff001fe5c9 = 0x0;
    *(uint8_t*)0x7fff001fe5c8 = 0x0;
    *(uint8_t*)0x7fff001fe5c7 = 0x0;
    *(uint8_t*)0x7fff001fe5c6 = 0x0;
    *(uint8_t*)0x7fff001fe5c5 = 0x0;
    *(uint8_t*)0x7fff001fe5c4 = 0x0;
    *(uint8_t*)0x7fff001fe5c3 = 0x0;
    *(uint8_t*)0x7fff001fe5c2 = 0x0;
    *(uint8_t*)0x7fff001fe5c1 = 0x0;
    *(uint128_t*)0x7fff001fe5c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe5df = 0x0;
    *(uint8_t*)0x7fff001fe5de = 0x0;
    *(uint8_t*)0x7fff001fe5dd = 0x0;
    *(uint8_t*)0x7fff001fe5dc = 0x0;
    *(uint8_t*)0x7fff001fe5db = 0x0;
    *(uint8_t*)0x7fff001fe5da = 0x0;
    *(uint8_t*)0x7fff001fe5d9 = 0x0;
    *(uint8_t*)0x7fff001fe5d8 = 0x0;
    *(uint8_t*)0x7fff001fe5d7 = 0x0;
    *(uint8_t*)0x7fff001fe5d6 = 0x0;
    *(uint8_t*)0x7fff001fe5d5 = 0x0;
    *(uint8_t*)0x7fff001fe5d4 = 0x0;
    *(uint8_t*)0x7fff001fe5d3 = 0x0;
    *(uint8_t*)0x7fff001fe5d2 = 0x0;
    *(uint8_t*)0x7fff001fe5d1 = 0x0;
    *(uint128_t*)0x7fff001fe5d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe5ef = 0x0;
    *(uint8_t*)0x7fff001fe5ee = 0x0;
    *(uint8_t*)0x7fff001fe5ed = 0x0;
    *(uint8_t*)0x7fff001fe5ec = 0x0;
    *(uint8_t*)0x7fff001fe5eb = 0x0;
    *(uint8_t*)0x7fff001fe5ea = 0x0;
    *(uint8_t*)0x7fff001fe5e9 = 0x0;
    *(uint8_t*)0x7fff001fe5e8 = 0x0;
    *(uint8_t*)0x7fff001fe5e7 = 0x0;
    *(uint8_t*)0x7fff001fe5e6 = 0x0;
    *(uint8_t*)0x7fff001fe5e5 = 0x0;
    *(uint8_t*)0x7fff001fe5e4 = 0x0;
    *(uint8_t*)0x7fff001fe5e3 = 0x0;
    *(uint8_t*)0x7fff001fe5e2 = 0x0;
    *(uint8_t*)0x7fff001fe5e1 = 0x0;
    *(uint128_t*)0x7fff001fe5e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe5ff = 0x0;
    *(uint8_t*)0x7fff001fe5fe = 0x0;
    *(uint8_t*)0x7fff001fe5fd = 0x0;
    *(uint8_t*)0x7fff001fe5fc = 0x0;
    *(uint8_t*)0x7fff001fe5fb = 0x0;
    *(uint8_t*)0x7fff001fe5fa = 0x0;
    *(uint8_t*)0x7fff001fe5f9 = 0x0;
    *(uint8_t*)0x7fff001fe5f8 = 0x0;
    *(uint8_t*)0x7fff001fe5f7 = 0x0;
    *(uint8_t*)0x7fff001fe5f6 = 0x0;
    *(uint8_t*)0x7fff001fe5f5 = 0x0;
    *(uint8_t*)0x7fff001fe5f4 = 0x0;
    *(uint8_t*)0x7fff001fe5f3 = 0x0;
    *(uint8_t*)0x7fff001fe5f2 = 0x0;
    *(uint8_t*)0x7fff001fe5f1 = 0x0;
    *(uint128_t*)0x7fff001fe5f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe60f = 0x0;
    *(uint8_t*)0x7fff001fe60e = 0x0;
    *(uint8_t*)0x7fff001fe60d = 0x0;
    *(uint8_t*)0x7fff001fe60c = 0x0;
    *(uint8_t*)0x7fff001fe60b = 0x0;
    *(uint8_t*)0x7fff001fe60a = 0x0;
    *(uint8_t*)0x7fff001fe609 = 0x0;
    *(uint8_t*)0x7fff001fe608 = 0x0;
    *(uint8_t*)0x7fff001fe607 = 0x0;
    *(uint8_t*)0x7fff001fe606 = 0x0;
    *(uint8_t*)0x7fff001fe605 = 0x0;
    *(uint8_t*)0x7fff001fe604 = 0x0;
    *(uint8_t*)0x7fff001fe603 = 0x0;
    *(uint8_t*)0x7fff001fe602 = 0x0;
    *(uint8_t*)0x7fff001fe601 = 0x0;
    *(uint128_t*)0x7fff001fe600 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe61f = 0x0;
    *(uint8_t*)0x7fff001fe61e = 0x0;
    *(uint8_t*)0x7fff001fe61d = 0x0;
    *(uint8_t*)0x7fff001fe61c = 0x0;
    *(uint8_t*)0x7fff001fe61b = 0x0;
    *(uint8_t*)0x7fff001fe61a = 0x0;
    *(uint8_t*)0x7fff001fe619 = 0x0;
    *(uint8_t*)0x7fff001fe618 = 0x0;
    *(uint8_t*)0x7fff001fe617 = 0x0;
    *(uint8_t*)0x7fff001fe616 = 0x0;
    *(uint8_t*)0x7fff001fe615 = 0x0;
    *(uint8_t*)0x7fff001fe614 = 0x0;
    *(uint8_t*)0x7fff001fe613 = 0x0;
    *(uint8_t*)0x7fff001fe612 = 0x0;
    *(uint8_t*)0x7fff001fe611 = 0x0;
    *(uint128_t*)0x7fff001fe610 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x8f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe62f = 0x0;
    *(uint8_t*)0x7fff001fe62e = 0x0;
    *(uint8_t*)0x7fff001fe62d = 0x0;
    *(uint8_t*)0x7fff001fe62c = 0x0;
    *(uint8_t*)0x7fff001fe62b = 0x0;
    *(uint8_t*)0x7fff001fe62a = 0x0;
    *(uint8_t*)0x7fff001fe629 = 0x0;
    *(uint8_t*)0x7fff001fe628 = 0x0;
    *(uint8_t*)0x7fff001fe627 = 0x0;
    *(uint8_t*)0x7fff001fe626 = 0x0;
    *(uint8_t*)0x7fff001fe625 = 0x0;
    *(uint8_t*)0x7fff001fe624 = 0x0;
    *(uint8_t*)0x7fff001fe623 = 0x0;
    *(uint8_t*)0x7fff001fe622 = 0x0;
    *(uint8_t*)0x7fff001fe621 = 0x0;
    *(uint128_t*)0x7fff001fe620 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe63f = 0x0;
    *(uint8_t*)0x7fff001fe63e = 0x0;
    *(uint8_t*)0x7fff001fe63d = 0x0;
    *(uint8_t*)0x7fff001fe63c = 0x0;
    *(uint8_t*)0x7fff001fe63b = 0x0;
    *(uint8_t*)0x7fff001fe63a = 0x0;
    *(uint8_t*)0x7fff001fe639 = 0x0;
    *(uint8_t*)0x7fff001fe638 = 0x0;
    *(uint8_t*)0x7fff001fe637 = 0x0;
    *(uint8_t*)0x7fff001fe636 = 0x0;
    *(uint8_t*)0x7fff001fe635 = 0x0;
    *(uint8_t*)0x7fff001fe634 = 0x0;
    *(uint8_t*)0x7fff001fe633 = 0x0;
    *(uint8_t*)0x7fff001fe632 = 0x0;
    *(uint8_t*)0x7fff001fe631 = 0x0;
    *(uint128_t*)0x7fff001fe630 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe64f = 0x0;
    *(uint8_t*)0x7fff001fe64e = 0x0;
    *(uint8_t*)0x7fff001fe64d = 0x0;
    *(uint8_t*)0x7fff001fe64c = 0x0;
    *(uint8_t*)0x7fff001fe64b = 0x0;
    *(uint8_t*)0x7fff001fe64a = 0x0;
    *(uint8_t*)0x7fff001fe649 = 0x0;
    *(uint8_t*)0x7fff001fe648 = 0x0;
    *(uint8_t*)0x7fff001fe647 = 0x0;
    *(uint8_t*)0x7fff001fe646 = 0x0;
    *(uint8_t*)0x7fff001fe645 = 0x0;
    *(uint8_t*)0x7fff001fe644 = 0x0;
    *(uint8_t*)0x7fff001fe643 = 0x0;
    *(uint8_t*)0x7fff001fe642 = 0x0;
    *(uint8_t*)0x7fff001fe641 = 0x0;
    *(uint128_t*)0x7fff001fe640 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe65f = 0x0;
    *(uint8_t*)0x7fff001fe65e = 0x0;
    *(uint8_t*)0x7fff001fe65d = 0x0;
    *(uint8_t*)0x7fff001fe65c = 0x0;
    *(uint8_t*)0x7fff001fe65b = 0x0;
    *(uint8_t*)0x7fff001fe65a = 0x0;
    *(uint8_t*)0x7fff001fe659 = 0x0;
    *(uint8_t*)0x7fff001fe658 = 0x0;
    *(uint8_t*)0x7fff001fe657 = 0x0;
    *(uint8_t*)0x7fff001fe656 = 0x0;
    *(uint8_t*)0x7fff001fe655 = 0x0;
    *(uint8_t*)0x7fff001fe654 = 0x0;
    *(uint8_t*)0x7fff001fe653 = 0x0;
    *(uint8_t*)0x7fff001fe652 = 0x0;
    *(uint8_t*)0x7fff001fe651 = 0x0;
    *(uint128_t*)0x7fff001fe650 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe66f = 0x0;
    *(uint8_t*)0x7fff001fe66e = 0x0;
    *(uint8_t*)0x7fff001fe66d = 0x0;
    *(uint8_t*)0x7fff001fe66c = 0x0;
    *(uint8_t*)0x7fff001fe66b = 0x0;
    *(uint8_t*)0x7fff001fe66a = 0x0;
    *(uint8_t*)0x7fff001fe669 = 0x0;
    *(uint8_t*)0x7fff001fe668 = 0x0;
    *(uint8_t*)0x7fff001fe667 = 0x0;
    *(uint8_t*)0x7fff001fe666 = 0x0;
    *(uint8_t*)0x7fff001fe665 = 0x0;
    *(uint8_t*)0x7fff001fe664 = 0x0;
    *(uint8_t*)0x7fff001fe663 = 0x0;
    *(uint8_t*)0x7fff001fe662 = 0x0;
    *(uint8_t*)0x7fff001fe661 = 0x0;
    *(uint128_t*)0x7fff001fe660 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe67f = 0x0;
    *(uint8_t*)0x7fff001fe67e = 0x0;
    *(uint8_t*)0x7fff001fe67d = 0x0;
    *(uint8_t*)0x7fff001fe67c = 0x0;
    *(uint8_t*)0x7fff001fe67b = 0x0;
    *(uint8_t*)0x7fff001fe67a = 0x0;
    *(uint8_t*)0x7fff001fe679 = 0x0;
    *(uint8_t*)0x7fff001fe678 = 0x0;
    *(uint8_t*)0x7fff001fe677 = 0x0;
    *(uint8_t*)0x7fff001fe676 = 0x0;
    *(uint8_t*)0x7fff001fe675 = 0x0;
    *(uint8_t*)0x7fff001fe674 = 0x0;
    *(uint8_t*)0x7fff001fe673 = 0x0;
    *(uint8_t*)0x7fff001fe672 = 0x0;
    *(uint8_t*)0x7fff001fe671 = 0x0;
    *(uint128_t*)0x7fff001fe670 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe68f = 0x0;
    *(uint8_t*)0x7fff001fe68e = 0x0;
    *(uint8_t*)0x7fff001fe68d = 0x0;
    *(uint8_t*)0x7fff001fe68c = 0x0;
    *(uint8_t*)0x7fff001fe68b = 0x0;
    *(uint8_t*)0x7fff001fe68a = 0x0;
    *(uint8_t*)0x7fff001fe689 = 0x0;
    *(uint8_t*)0x7fff001fe688 = 0x0;
    *(uint8_t*)0x7fff001fe687 = 0x0;
    *(uint8_t*)0x7fff001fe686 = 0x0;
    *(uint8_t*)0x7fff001fe685 = 0x0;
    *(uint8_t*)0x7fff001fe684 = 0x0;
    *(uint8_t*)0x7fff001fe683 = 0x0;
    *(uint8_t*)0x7fff001fe682 = 0x0;
    *(uint8_t*)0x7fff001fe681 = 0x0;
    *(uint128_t*)0x7fff001fe680 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe69f = 0x0;
    *(uint8_t*)0x7fff001fe69e = 0x0;
    *(uint8_t*)0x7fff001fe69d = 0x0;
    *(uint8_t*)0x7fff001fe69c = 0x0;
    *(uint8_t*)0x7fff001fe69b = 0x0;
    *(uint8_t*)0x7fff001fe69a = 0x0;
    *(uint8_t*)0x7fff001fe699 = 0x0;
    *(uint8_t*)0x7fff001fe698 = 0x0;
    *(uint8_t*)0x7fff001fe697 = 0x0;
    *(uint8_t*)0x7fff001fe696 = 0x0;
    *(uint8_t*)0x7fff001fe695 = 0x0;
    *(uint8_t*)0x7fff001fe694 = 0x0;
    *(uint8_t*)0x7fff001fe693 = 0x0;
    *(uint8_t*)0x7fff001fe692 = 0x0;
    *(uint8_t*)0x7fff001fe691 = 0x0;
    *(uint128_t*)0x7fff001fe690 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x878;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe6af = 0x0;
    *(uint8_t*)0x7fff001fe6ae = 0x0;
    *(uint8_t*)0x7fff001fe6ad = 0x0;
    *(uint8_t*)0x7fff001fe6ac = 0x0;
    *(uint8_t*)0x7fff001fe6ab = 0x0;
    *(uint8_t*)0x7fff001fe6aa = 0x0;
    *(uint8_t*)0x7fff001fe6a9 = 0x0;
    *(uint8_t*)0x7fff001fe6a8 = 0x0;
    *(uint8_t*)0x7fff001fe6a7 = 0x0;
    *(uint8_t*)0x7fff001fe6a6 = 0x0;
    *(uint8_t*)0x7fff001fe6a5 = 0x0;
    *(uint8_t*)0x7fff001fe6a4 = 0x0;
    *(uint8_t*)0x7fff001fe6a3 = 0x0;
    *(uint8_t*)0x7fff001fe6a2 = 0x0;
    *(uint8_t*)0x7fff001fe6a1 = 0x0;
    *(uint128_t*)0x7fff001fe6a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe6bf = 0x0;
    *(uint8_t*)0x7fff001fe6be = 0x0;
    *(uint8_t*)0x7fff001fe6bd = 0x0;
    *(uint8_t*)0x7fff001fe6bc = 0x0;
    *(uint8_t*)0x7fff001fe6bb = 0x0;
    *(uint8_t*)0x7fff001fe6ba = 0x0;
    *(uint8_t*)0x7fff001fe6b9 = 0x0;
    *(uint8_t*)0x7fff001fe6b8 = 0x0;
    *(uint8_t*)0x7fff001fe6b7 = 0x0;
    *(uint8_t*)0x7fff001fe6b6 = 0x0;
    *(uint8_t*)0x7fff001fe6b5 = 0x0;
    *(uint8_t*)0x7fff001fe6b4 = 0x0;
    *(uint8_t*)0x7fff001fe6b3 = 0x0;
    *(uint8_t*)0x7fff001fe6b2 = 0x0;
    *(uint8_t*)0x7fff001fe6b1 = 0x0;
    *(uint128_t*)0x7fff001fe6b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe6cf = 0x0;
    *(uint8_t*)0x7fff001fe6ce = 0x0;
    *(uint8_t*)0x7fff001fe6cd = 0x0;
    *(uint8_t*)0x7fff001fe6cc = 0x0;
    *(uint8_t*)0x7fff001fe6cb = 0x0;
    *(uint8_t*)0x7fff001fe6ca = 0x0;
    *(uint8_t*)0x7fff001fe6c9 = 0x0;
    *(uint8_t*)0x7fff001fe6c8 = 0x0;
    *(uint8_t*)0x7fff001fe6c7 = 0x0;
    *(uint8_t*)0x7fff001fe6c6 = 0x0;
    *(uint8_t*)0x7fff001fe6c5 = 0x0;
    *(uint8_t*)0x7fff001fe6c4 = 0x0;
    *(uint8_t*)0x7fff001fe6c3 = 0x0;
    *(uint8_t*)0x7fff001fe6c2 = 0x0;
    *(uint8_t*)0x7fff001fe6c1 = 0x0;
    *(uint128_t*)0x7fff001fe6c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe6df = 0x0;
    *(uint8_t*)0x7fff001fe6de = 0x0;
    *(uint8_t*)0x7fff001fe6dd = 0x0;
    *(uint8_t*)0x7fff001fe6dc = 0x0;
    *(uint8_t*)0x7fff001fe6db = 0x0;
    *(uint8_t*)0x7fff001fe6da = 0x0;
    *(uint8_t*)0x7fff001fe6d9 = 0x0;
    *(uint8_t*)0x7fff001fe6d8 = 0x0;
    *(uint8_t*)0x7fff001fe6d7 = 0x0;
    *(uint8_t*)0x7fff001fe6d6 = 0x0;
    *(uint8_t*)0x7fff001fe6d5 = 0x0;
    *(uint8_t*)0x7fff001fe6d4 = 0x0;
    *(uint8_t*)0x7fff001fe6d3 = 0x0;
    *(uint8_t*)0x7fff001fe6d2 = 0x0;
    *(uint8_t*)0x7fff001fe6d1 = 0x0;
    *(uint128_t*)0x7fff001fe6d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe6ef = 0x0;
    *(uint8_t*)0x7fff001fe6ee = 0x0;
    *(uint8_t*)0x7fff001fe6ed = 0x0;
    *(uint8_t*)0x7fff001fe6ec = 0x0;
    *(uint8_t*)0x7fff001fe6eb = 0x0;
    *(uint8_t*)0x7fff001fe6ea = 0x0;
    *(uint8_t*)0x7fff001fe6e9 = 0x0;
    *(uint8_t*)0x7fff001fe6e8 = 0x0;
    *(uint8_t*)0x7fff001fe6e7 = 0x0;
    *(uint8_t*)0x7fff001fe6e6 = 0x0;
    *(uint8_t*)0x7fff001fe6e5 = 0x0;
    *(uint8_t*)0x7fff001fe6e4 = 0x0;
    *(uint8_t*)0x7fff001fe6e3 = 0x0;
    *(uint8_t*)0x7fff001fe6e2 = 0x0;
    *(uint8_t*)0x7fff001fe6e1 = 0x0;
    *(uint128_t*)0x7fff001fe6e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe6ff = 0x0;
    *(uint8_t*)0x7fff001fe6fe = 0x0;
    *(uint8_t*)0x7fff001fe6fd = 0x0;
    *(uint8_t*)0x7fff001fe6fc = 0x0;
    *(uint8_t*)0x7fff001fe6fb = 0x0;
    *(uint8_t*)0x7fff001fe6fa = 0x0;
    *(uint8_t*)0x7fff001fe6f9 = 0x0;
    *(uint8_t*)0x7fff001fe6f8 = 0x0;
    *(uint8_t*)0x7fff001fe6f7 = 0x0;
    *(uint8_t*)0x7fff001fe6f6 = 0x0;
    *(uint8_t*)0x7fff001fe6f5 = 0x0;
    *(uint8_t*)0x7fff001fe6f4 = 0x0;
    *(uint8_t*)0x7fff001fe6f3 = 0x0;
    *(uint8_t*)0x7fff001fe6f2 = 0x0;
    *(uint8_t*)0x7fff001fe6f1 = 0x0;
    *(uint128_t*)0x7fff001fe6f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe70f = 0x0;
    *(uint8_t*)0x7fff001fe70e = 0x0;
    *(uint8_t*)0x7fff001fe70d = 0x0;
    *(uint8_t*)0x7fff001fe70c = 0x0;
    *(uint8_t*)0x7fff001fe70b = 0x0;
    *(uint8_t*)0x7fff001fe70a = 0x0;
    *(uint8_t*)0x7fff001fe709 = 0x0;
    *(uint8_t*)0x7fff001fe708 = 0x0;
    *(uint8_t*)0x7fff001fe707 = 0x0;
    *(uint8_t*)0x7fff001fe706 = 0x0;
    *(uint8_t*)0x7fff001fe705 = 0x0;
    *(uint8_t*)0x7fff001fe704 = 0x0;
    *(uint8_t*)0x7fff001fe703 = 0x0;
    *(uint8_t*)0x7fff001fe702 = 0x0;
    *(uint8_t*)0x7fff001fe701 = 0x0;
    *(uint128_t*)0x7fff001fe700 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe71f = 0x0;
    *(uint8_t*)0x7fff001fe71e = 0x0;
    *(uint8_t*)0x7fff001fe71d = 0x0;
    *(uint8_t*)0x7fff001fe71c = 0x0;
    *(uint8_t*)0x7fff001fe71b = 0x0;
    *(uint8_t*)0x7fff001fe71a = 0x0;
    *(uint8_t*)0x7fff001fe719 = 0x0;
    *(uint8_t*)0x7fff001fe718 = 0x0;
    *(uint8_t*)0x7fff001fe717 = 0x0;
    *(uint8_t*)0x7fff001fe716 = 0x0;
    *(uint8_t*)0x7fff001fe715 = 0x0;
    *(uint8_t*)0x7fff001fe714 = 0x0;
    *(uint8_t*)0x7fff001fe713 = 0x0;
    *(uint8_t*)0x7fff001fe712 = 0x0;
    *(uint8_t*)0x7fff001fe711 = 0x0;
    *(uint128_t*)0x7fff001fe710 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x7f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x0;
    *(uint8_t*)0x7fff001fe72b = 0x0;
    *(uint8_t*)0x7fff001fe72a = 0x0;
    *(uint8_t*)0x7fff001fe729 = 0x0;
    *(uint8_t*)0x7fff001fe728 = 0x0;
    *(uint8_t*)0x7fff001fe727 = 0x0;
    *(uint8_t*)0x7fff001fe726 = 0x0;
    *(uint8_t*)0x7fff001fe725 = 0x0;
    *(uint8_t*)0x7fff001fe724 = 0x0;
    *(uint8_t*)0x7fff001fe723 = 0x0;
    *(uint8_t*)0x7fff001fe722 = 0x0;
    *(uint8_t*)0x7fff001fe721 = 0x0;
    *(uint128_t*)0x7fff001fe720 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x0;
    *(uint8_t*)0x7fff001fe73b = 0x0;
    *(uint8_t*)0x7fff001fe73a = 0x0;
    *(uint8_t*)0x7fff001fe739 = 0x0;
    *(uint8_t*)0x7fff001fe738 = 0x0;
    *(uint8_t*)0x7fff001fe737 = 0x0;
    *(uint8_t*)0x7fff001fe736 = 0x0;
    *(uint8_t*)0x7fff001fe735 = 0x0;
    *(uint8_t*)0x7fff001fe734 = 0x0;
    *(uint8_t*)0x7fff001fe733 = 0x0;
    *(uint8_t*)0x7fff001fe732 = 0x0;
    *(uint8_t*)0x7fff001fe731 = 0x0;
    *(uint128_t*)0x7fff001fe730 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint8_t*)0x7fff001fe748 = 0x0;
    *(uint8_t*)0x7fff001fe747 = 0x0;
    *(uint8_t*)0x7fff001fe746 = 0x0;
    *(uint8_t*)0x7fff001fe745 = 0x0;
    *(uint8_t*)0x7fff001fe744 = 0x0;
    *(uint8_t*)0x7fff001fe743 = 0x0;
    *(uint8_t*)0x7fff001fe742 = 0x0;
    *(uint8_t*)0x7fff001fe741 = 0x0;
    *(uint128_t*)0x7fff001fe740 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x0;
    *(uint8_t*)0x7fff001fe75b = 0x0;
    *(uint8_t*)0x7fff001fe75a = 0x0;
    *(uint8_t*)0x7fff001fe759 = 0x0;
    *(uint8_t*)0x7fff001fe758 = 0x0;
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x0;
    *(uint8_t*)0x7fff001fe754 = 0x0;
    *(uint8_t*)0x7fff001fe753 = 0x0;
    *(uint8_t*)0x7fff001fe752 = 0x0;
    *(uint8_t*)0x7fff001fe751 = 0x0;
    *(uint128_t*)0x7fff001fe750 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint8_t*)0x7fff001fe768 = 0x0;
    *(uint8_t*)0x7fff001fe767 = 0x0;
    *(uint8_t*)0x7fff001fe766 = 0x0;
    *(uint8_t*)0x7fff001fe765 = 0x0;
    *(uint8_t*)0x7fff001fe764 = 0x0;
    *(uint8_t*)0x7fff001fe763 = 0x0;
    *(uint8_t*)0x7fff001fe762 = 0x0;
    *(uint8_t*)0x7fff001fe761 = 0x0;
    *(uint128_t*)0x7fff001fe760 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x0;
    *(uint8_t*)0x7fff001fe77b = 0x0;
    *(uint8_t*)0x7fff001fe77a = 0x0;
    *(uint8_t*)0x7fff001fe779 = 0x0;
    *(uint8_t*)0x7fff001fe778 = 0x0;
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint128_t*)0x7fff001fe770 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint8_t*)0x7fff001fe788 = 0x0;
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x0;
    *(uint8_t*)0x7fff001fe784 = 0x0;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x0;
    *(uint8_t*)0x7fff001fe781 = 0x0;
    *(uint128_t*)0x7fff001fe780 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe79f = 0x0;
    *(uint8_t*)0x7fff001fe79e = 0x0;
    *(uint8_t*)0x7fff001fe79d = 0x0;
    *(uint8_t*)0x7fff001fe79c = 0x0;
    *(uint8_t*)0x7fff001fe79b = 0x0;
    *(uint8_t*)0x7fff001fe79a = 0x0;
    *(uint8_t*)0x7fff001fe799 = 0x0;
    *(uint8_t*)0x7fff001fe798 = 0x0;
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint128_t*)0x7fff001fe790 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x778;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint8_t*)0x7fff001fe7a8 = 0x0;
    *(uint8_t*)0x7fff001fe7a7 = 0x0;
    *(uint8_t*)0x7fff001fe7a6 = 0x0;
    *(uint8_t*)0x7fff001fe7a5 = 0x0;
    *(uint8_t*)0x7fff001fe7a4 = 0x0;
    *(uint8_t*)0x7fff001fe7a3 = 0x0;
    *(uint8_t*)0x7fff001fe7a2 = 0x0;
    *(uint8_t*)0x7fff001fe7a1 = 0x0;
    *(uint128_t*)0x7fff001fe7a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x0;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x0;
    *(uint8_t*)0x7fff001fe7b9 = 0x0;
    *(uint8_t*)0x7fff001fe7b8 = 0x0;
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint128_t*)0x7fff001fe7b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint8_t*)0x7fff001fe7c8 = 0x0;
    *(uint8_t*)0x7fff001fe7c7 = 0x0;
    *(uint8_t*)0x7fff001fe7c6 = 0x0;
    *(uint8_t*)0x7fff001fe7c5 = 0x0;
    *(uint8_t*)0x7fff001fe7c4 = 0x0;
    *(uint8_t*)0x7fff001fe7c3 = 0x0;
    *(uint8_t*)0x7fff001fe7c2 = 0x0;
    *(uint8_t*)0x7fff001fe7c1 = 0x0;
    *(uint128_t*)0x7fff001fe7c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint8_t*)0x7fff001fe7d8 = 0x0;
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint128_t*)0x7fff001fe7d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint8_t*)0x7fff001fe7e8 = 0x0;
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint128_t*)0x7fff001fe7e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint8_t*)0x7fff001fe7f8 = 0x0;
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint128_t*)0x7fff001fe7f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint8_t*)0x7fff001fe808 = 0x0;
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint128_t*)0x7fff001fe800 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint8_t*)0x7fff001fe818 = 0x0;
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint128_t*)0x7fff001fe810 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x6f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint8_t*)0x7fff001fe828 = 0x0;
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint128_t*)0x7fff001fe820 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint8_t*)0x7fff001fe838 = 0x0;
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint128_t*)0x7fff001fe830 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint8_t*)0x7fff001fe848 = 0x0;
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint128_t*)0x7fff001fe840 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint8_t*)0x7fff001fe858 = 0x0;
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint128_t*)0x7fff001fe850 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint8_t*)0x7fff001fe868 = 0x0;
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint128_t*)0x7fff001fe860 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint8_t*)0x7fff001fe878 = 0x0;
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint128_t*)0x7fff001fe870 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint8_t*)0x7fff001fe888 = 0x0;
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint128_t*)0x7fff001fe880 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint8_t*)0x7fff001fe898 = 0x0;
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint128_t*)0x7fff001fe890 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x678;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint8_t*)0x7fff001fe8a8 = 0x0;
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint128_t*)0x7fff001fe8a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint8_t*)0x7fff001fe8b8 = 0x0;
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint128_t*)0x7fff001fe8b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint8_t*)0x7fff001fe8c8 = 0x0;
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint128_t*)0x7fff001fe8c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint8_t*)0x7fff001fe8d8 = 0x0;
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint128_t*)0x7fff001fe8d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint8_t*)0x7fff001fe8e8 = 0x0;
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint128_t*)0x7fff001fe8e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint8_t*)0x7fff001fe8f8 = 0x0;
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint128_t*)0x7fff001fe8f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint8_t*)0x7fff001fe908 = 0x0;
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint128_t*)0x7fff001fe900 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint8_t*)0x7fff001fe918 = 0x0;
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint128_t*)0x7fff001fe910 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x5f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint8_t*)0x7fff001fe928 = 0x0;
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint128_t*)0x7fff001fe920 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint8_t*)0x7fff001fe938 = 0x0;
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint128_t*)0x7fff001fe930 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint8_t*)0x7fff001fe948 = 0x0;
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint128_t*)0x7fff001fe940 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint8_t*)0x7fff001fe958 = 0x0;
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint128_t*)0x7fff001fe950 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint128_t*)0x7fff001fe960 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint128_t*)0x7fff001fe970 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint128_t*)0x7fff001fe980 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint128_t*)0x7fff001fe990 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x578;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fe9a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint8_t*)0x7fff001fe9b8 = 0x0;
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint128_t*)0x7fff001fe9b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint8_t*)0x7fff001fe9c8 = 0x0;
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint128_t*)0x7fff001fe9c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint8_t*)0x7fff001fe9d8 = 0x0;
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint128_t*)0x7fff001fe9d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint8_t*)0x7fff001fe9e8 = 0x0;
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint128_t*)0x7fff001fe9e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint8_t*)0x7fff001fe9f8 = 0x0;
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint128_t*)0x7fff001fe9f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint8_t*)0x7fff001fea08 = 0x0;
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint128_t*)0x7fff001fea00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint8_t*)0x7fff001fea18 = 0x0;
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint128_t*)0x7fff001fea10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x4f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint8_t*)0x7fff001fea28 = 0x0;
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint128_t*)0x7fff001fea20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint8_t*)0x7fff001fea38 = 0x0;
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint128_t*)0x7fff001fea30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint8_t*)0x7fff001fea48 = 0x0;
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint128_t*)0x7fff001fea40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint8_t*)0x7fff001fea58 = 0x0;
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint128_t*)0x7fff001fea50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint8_t*)0x7fff001fea68 = 0x0;
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint128_t*)0x7fff001fea60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint128_t*)0x7fff001fea70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint128_t*)0x7fff001fea80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint8_t*)0x7fff001fea98 = 0x0;
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint128_t*)0x7fff001fea90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x478;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint8_t*)0x7fff001feaa8 = 0x0;
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint128_t*)0x7fff001feaa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint128_t*)0x7fff001feab0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint128_t*)0x7fff001feac0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint128_t*)0x7fff001fead0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint128_t*)0x7fff001feae0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint128_t*)0x7fff001feaf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint128_t*)0x7fff001feb00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint128_t*)0x7fff001feb10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x3f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint128_t*)0x7fff001feb20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint128_t*)0x7fff001feb30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint128_t*)0x7fff001feb40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint128_t*)0x7fff001feb50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint128_t*)0x7fff001feb60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint128_t*)0x7fff001feb70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint128_t*)0x7fff001feb80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint128_t*)0x7fff001feb90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x378;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint128_t*)0x7fff001feba0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint128_t*)0x7fff001febb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint128_t*)0x7fff001febc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint128_t*)0x7fff001febd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint128_t*)0x7fff001febe0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint128_t*)0x7fff001febf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint128_t*)0x7fff001fec00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint128_t*)0x7fff001fec10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x2f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x278;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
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

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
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

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x1f8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x178;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xf8;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x78;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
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

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x18029291b: movdqu xmmword ptr [rcx + r9 - 0x80], xmm0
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

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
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

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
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

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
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

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001fdea7 = 0x0;
    *(uint8_t*)0x7fff001fdea6 = 0x0;
    *(uint8_t*)0x7fff001fdea5 = 0x0;
    *(uint8_t*)0x7fff001fdea4 = 0x0;
    *(uint8_t*)0x7fff001fdea3 = 0x0;
    *(uint8_t*)0x7fff001fdea2 = 0x0;
    *(uint8_t*)0x7fff001fdea1 = 0x0;
    *(uint8_t*)0x7fff001fde9f = 0x0;
    *(uint8_t*)0x7fff001fde9e = 0x0;
    *(uint8_t*)0x7fff001fde9d = 0x0;
    *(uint8_t*)0x7fff001fde9c = 0x0;
    *(uint8_t*)0x7fff001fde9b = 0x0;
    *(uint8_t*)0x7fff001fde9a = 0x0;
    *(uint8_t*)0x7fff001fde99 = 0x0;
    *(uint128_t*)0x7fff001fde98 = 0x0;

    // 0x1802339da: movaps xmmword ptr [rbp + 0x320], xmm0
    *(uint8_t*)0x7fff001fde8f = 0x0;
    *(uint8_t*)0x7fff001fde8e = 0x0;
    *(uint8_t*)0x7fff001fde8d = 0x0;
    *(uint8_t*)0x7fff001fde8c = 0x0;
    *(uint8_t*)0x7fff001fde8b = 0x0;
    *(uint8_t*)0x7fff001fde8a = 0x0;
    *(uint8_t*)0x7fff001fde89 = 0x0;
    *(uint8_t*)0x7fff001fde88 = 0x0;
    *(uint8_t*)0x7fff001fde87 = 0x0;
    *(uint8_t*)0x7fff001fde86 = 0x0;
    *(uint8_t*)0x7fff001fde85 = 0x0;
    *(uint8_t*)0x7fff001fde84 = 0x0;
    *(uint8_t*)0x7fff001fde83 = 0x0;
    *(uint8_t*)0x7fff001fde82 = 0x0;
    *(uint8_t*)0x7fff001fde81 = 0x0;
    *(uint128_t*)0x7fff001fde80 = 0x0;

    // 0x1802339ec: movsd qword ptr [rbp + 0x330], xmm0
    *(uint8_t*)0x7fff001fde97 = 0x0;
    *(uint8_t*)0x7fff001fde96 = 0x0;
    *(uint8_t*)0x7fff001fde95 = 0x0;
    *(uint8_t*)0x7fff001fde94 = 0x0;
    *(uint8_t*)0x7fff001fde93 = 0x0;
    *(uint8_t*)0x7fff001fde92 = 0x0;
    *(uint8_t*)0x7fff001fde91 = 0x0;
    *(uint64_t*)0x7fff001fde90 = 0x0;

    // 0x180233a03: cmp eax, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x180233a15: mov dword ptr [rsp + 0x44], ebx
    *(uint32_t*)0x7fff001fdaa4 = 0x2100800;

    // 0x180233a21: cmp r9d, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x180233a33: mov dword ptr [rsp + 0x40], eax
    *(uint32_t*)0x7fff001fdaa0 = 0x7;

    // 0x180233a37: mov dword ptr [rsp + 0x48], ecx
    *(uint32_t*)0x7fff001fdaa8 = 0x340;

    // 0x180233a3b: mov dword ptr [rsp + 0x4c], edx
    *(uint32_t*)0x7fff001fdaac = 0x0;

    // 0x180233a49: cmp r8d, 0x108
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x180233a59: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001fdb0b = 0x0;
    *(uint8_t*)0x7fff001fdb0a = 0x0;
    *(uint8_t*)0x7fff001fdb09 = 0x0;
    *(uint8_t*)0x7fff001fdb08 = 0x0;
    *(uint32_t*)0x7fff001fdb08 = 0x0;

    // 0x180233a5c: cmp dword ptr [rbp + 0xdd8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180233a6c: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180233cc0: push rbx
    *(uint64_t*)0x7fff001fda50 = v17510;

    // 0x180233cc9: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180233a85: mov qword ptr [rbp + 0xe30], r12
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v17376;

    // 0x180233a94: mov qword ptr [rbp + 0xe28], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v17661;

    // 0x180233aa1: mov qword ptr [rbp + 0xe48], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v17661;

    // 0x180233aa8: movups xmmword ptr [rbp + 0xe08], xmm0
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint128_t*)0x7fff001fe968 = 0x0;

    // 0x180233aaf: movups xmmword ptr [rbp + 0xe18], xmm0
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint128_t*)0x7fff001fe978 = 0x0;

    // 0x180233ab6: movups xmmword ptr [rbp + 0xe38], xmm0
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint128_t*)0x7fff001fe998 = 0x0;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xd1;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0xc0;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff800e0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x50;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fdb2f = 0x0;
    *(uint8_t*)0x7fff001fdb2e = 0x0;
    *(uint8_t*)0x7fff001fdb2d = 0x0;
    *(uint8_t*)0x7fff001fdb2c = 0x0;
    *(uint8_t*)0x7fff001fdb2b = 0x0;
    *(uint8_t*)0x7fff001fdb2a = 0x0;
    *(uint8_t*)0x7fff001fdb29 = 0x0;
    *(uint8_t*)0x7fff001fdb28 = 0x0;
    *(uint8_t*)0x7fff001fdb27 = 0x0;
    *(uint8_t*)0x7fff001fdb26 = 0x0;
    *(uint8_t*)0x7fff001fdb25 = 0x0;
    *(uint8_t*)0x7fff001fdb24 = 0x0;
    *(uint8_t*)0x7fff001fdb23 = 0x0;
    *(uint8_t*)0x7fff001fdb22 = 0x0;
    *(uint8_t*)0x7fff001fdb21 = 0x0;
    *(uint128_t*)0x7fff001fdb20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fdb3b = 0x0;
    *(uint8_t*)0x7fff001fdb3a = 0x0;
    *(uint8_t*)0x7fff001fdb39 = 0x0;
    *(uint8_t*)0x7fff001fdb38 = 0x0;
    *(uint8_t*)0x7fff001fdb37 = 0x0;
    *(uint8_t*)0x7fff001fdb36 = 0x0;
    *(uint8_t*)0x7fff001fdb35 = 0x0;
    *(uint8_t*)0x7fff001fdb34 = 0x0;
    *(uint128_t*)0x7fff001fdb30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdb4f = 0x0;
    *(uint8_t*)0x7fff001fdb4e = 0x0;
    *(uint8_t*)0x7fff001fdb4d = 0x0;
    *(uint8_t*)0x7fff001fdb4c = 0x0;
    *(uint8_t*)0x7fff001fdb4b = 0x0;
    *(uint8_t*)0x7fff001fdb4a = 0x0;
    *(uint8_t*)0x7fff001fdb49 = 0x0;
    *(uint8_t*)0x7fff001fdb48 = 0x0;
    *(uint8_t*)0x7fff001fdb47 = 0x0;
    *(uint8_t*)0x7fff001fdb46 = 0x0;
    *(uint8_t*)0x7fff001fdb45 = 0x0;
    *(uint8_t*)0x7fff001fdb44 = 0x0;
    *(uint8_t*)0x7fff001fdb43 = 0x0;
    *(uint8_t*)0x7fff001fdb42 = 0x0;
    *(uint8_t*)0x7fff001fdb41 = 0x0;
    *(uint128_t*)0x7fff001fdb40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fdb5f = 0x0;
    *(uint8_t*)0x7fff001fdb5e = 0x0;
    *(uint8_t*)0x7fff001fdb5d = 0x0;
    *(uint8_t*)0x7fff001fdb5c = 0x0;
    *(uint8_t*)0x7fff001fdb5b = 0x0;
    *(uint8_t*)0x7fff001fdb5a = 0x0;
    *(uint8_t*)0x7fff001fdb59 = 0x0;
    *(uint8_t*)0x7fff001fdb58 = 0x0;
    *(uint8_t*)0x7fff001fdb57 = 0x0;
    *(uint8_t*)0x7fff001fdb56 = 0x0;
    *(uint8_t*)0x7fff001fdb55 = 0x0;
    *(uint8_t*)0x7fff001fdb54 = 0x0;
    *(uint8_t*)0x7fff001fdb53 = 0x0;
    *(uint8_t*)0x7fff001fdb52 = 0x0;
    *(uint8_t*)0x7fff001fdb51 = 0x0;
    *(uint128_t*)0x7fff001fdb50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fdb6f = 0x0;
    *(uint8_t*)0x7fff001fdb6e = 0x0;
    *(uint8_t*)0x7fff001fdb6d = 0x0;
    *(uint8_t*)0x7fff001fdb6c = 0x0;
    *(uint8_t*)0x7fff001fdb6b = 0x0;
    *(uint8_t*)0x7fff001fdb6a = 0x0;
    *(uint8_t*)0x7fff001fdb69 = 0x0;
    *(uint8_t*)0x7fff001fdb68 = 0x0;
    *(uint8_t*)0x7fff001fdb67 = 0x0;
    *(uint8_t*)0x7fff001fdb66 = 0x0;
    *(uint8_t*)0x7fff001fdb65 = 0x0;
    *(uint8_t*)0x7fff001fdb64 = 0x0;
    *(uint8_t*)0x7fff001fdb63 = 0x0;
    *(uint8_t*)0x7fff001fdb62 = 0x0;
    *(uint8_t*)0x7fff001fdb61 = 0x0;
    *(uint128_t*)0x7fff001fdb60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fdb7f = 0x0;
    *(uint8_t*)0x7fff001fdb7e = 0x0;
    *(uint8_t*)0x7fff001fdb7d = 0x0;
    *(uint8_t*)0x7fff001fdb7c = 0x0;
    *(uint8_t*)0x7fff001fdb7b = 0x0;
    *(uint8_t*)0x7fff001fdb7a = 0x0;
    *(uint8_t*)0x7fff001fdb79 = 0x0;
    *(uint8_t*)0x7fff001fdb78 = 0x0;
    *(uint8_t*)0x7fff001fdb77 = 0x0;
    *(uint8_t*)0x7fff001fdb76 = 0x0;
    *(uint8_t*)0x7fff001fdb75 = 0x0;
    *(uint8_t*)0x7fff001fdb74 = 0x0;
    *(uint8_t*)0x7fff001fdb73 = 0x0;
    *(uint8_t*)0x7fff001fdb72 = 0x0;
    *(uint8_t*)0x7fff001fdb71 = 0x0;
    *(uint128_t*)0x7fff001fdb70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fdb8f = 0x0;
    *(uint8_t*)0x7fff001fdb8e = 0x0;
    *(uint8_t*)0x7fff001fdb8d = 0x0;
    *(uint8_t*)0x7fff001fdb8c = 0x0;
    *(uint8_t*)0x7fff001fdb8b = 0x0;
    *(uint8_t*)0x7fff001fdb8a = 0x0;
    *(uint8_t*)0x7fff001fdb89 = 0x0;
    *(uint8_t*)0x7fff001fdb88 = 0x0;
    *(uint8_t*)0x7fff001fdb87 = 0x0;
    *(uint8_t*)0x7fff001fdb86 = 0x0;
    *(uint8_t*)0x7fff001fdb85 = 0x0;
    *(uint8_t*)0x7fff001fdb84 = 0x0;
    *(uint8_t*)0x7fff001fdb83 = 0x0;
    *(uint8_t*)0x7fff001fdb82 = 0x0;
    *(uint8_t*)0x7fff001fdb81 = 0x0;
    *(uint128_t*)0x7fff001fdb80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fdb9f = 0x0;
    *(uint8_t*)0x7fff001fdb9e = 0x0;
    *(uint8_t*)0x7fff001fdb9d = 0x0;
    *(uint8_t*)0x7fff001fdb9c = 0x0;
    *(uint8_t*)0x7fff001fdb9b = 0x0;
    *(uint8_t*)0x7fff001fdb9a = 0x0;
    *(uint8_t*)0x7fff001fdb99 = 0x0;
    *(uint8_t*)0x7fff001fdb98 = 0x0;
    *(uint8_t*)0x7fff001fdb97 = 0x0;
    *(uint8_t*)0x7fff001fdb96 = 0x0;
    *(uint8_t*)0x7fff001fdb95 = 0x0;
    *(uint8_t*)0x7fff001fdb94 = 0x0;
    *(uint8_t*)0x7fff001fdb93 = 0x0;
    *(uint8_t*)0x7fff001fdb92 = 0x0;
    *(uint8_t*)0x7fff001fdb91 = 0x0;
    *(uint128_t*)0x7fff001fdb90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x7fff001fdbaf = 0x0;
    *(uint8_t*)0x7fff001fdbae = 0x0;
    *(uint8_t*)0x7fff001fdbad = 0x0;
    *(uint8_t*)0x7fff001fdbac = 0x0;
    *(uint8_t*)0x7fff001fdbab = 0x0;
    *(uint8_t*)0x7fff001fdbaa = 0x0;
    *(uint8_t*)0x7fff001fdba9 = 0x0;
    *(uint8_t*)0x7fff001fdba8 = 0x0;
    *(uint8_t*)0x7fff001fdba7 = 0x0;
    *(uint8_t*)0x7fff001fdba6 = 0x0;
    *(uint8_t*)0x7fff001fdba5 = 0x0;
    *(uint8_t*)0x7fff001fdba4 = 0x0;
    *(uint8_t*)0x7fff001fdba3 = 0x0;
    *(uint8_t*)0x7fff001fdba2 = 0x0;
    *(uint8_t*)0x7fff001fdba1 = 0x0;
    *(uint128_t*)0x7fff001fdba0 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x7fff001fdbbf = 0x0;
    *(uint8_t*)0x7fff001fdbbe = 0x0;
    *(uint8_t*)0x7fff001fdbbd = 0x0;
    *(uint8_t*)0x7fff001fdbbc = 0x0;
    *(uint8_t*)0x7fff001fdbbb = 0x0;
    *(uint8_t*)0x7fff001fdbba = 0x0;
    *(uint8_t*)0x7fff001fdbb9 = 0x0;
    *(uint8_t*)0x7fff001fdbb8 = 0x0;
    *(uint8_t*)0x7fff001fdbb7 = 0x0;
    *(uint8_t*)0x7fff001fdbb6 = 0x0;
    *(uint8_t*)0x7fff001fdbb5 = 0x0;
    *(uint8_t*)0x7fff001fdbb4 = 0x0;
    *(uint8_t*)0x7fff001fdbb3 = 0x0;
    *(uint8_t*)0x7fff001fdbb2 = 0x0;
    *(uint8_t*)0x7fff001fdbb1 = 0x0;
    *(uint128_t*)0x7fff001fdbb0 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001fdbcf = 0x0;
    *(uint8_t*)0x7fff001fdbce = 0x0;
    *(uint8_t*)0x7fff001fdbcd = 0x0;
    *(uint8_t*)0x7fff001fdbcc = 0x0;
    *(uint8_t*)0x7fff001fdbcb = 0x0;
    *(uint8_t*)0x7fff001fdbca = 0x0;
    *(uint8_t*)0x7fff001fdbc9 = 0x0;
    *(uint8_t*)0x7fff001fdbc8 = 0x0;
    *(uint8_t*)0x7fff001fdbc7 = 0x0;
    *(uint8_t*)0x7fff001fdbc6 = 0x0;
    *(uint8_t*)0x7fff001fdbc5 = 0x0;
    *(uint8_t*)0x7fff001fdbc4 = 0x0;
    *(uint8_t*)0x7fff001fdbc3 = 0x0;
    *(uint8_t*)0x7fff001fdbc2 = 0x0;
    *(uint8_t*)0x7fff001fdbc1 = 0x0;
    *(uint128_t*)0x7fff001fdbc0 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001fdbdf = 0x0;
    *(uint8_t*)0x7fff001fdbde = 0x0;
    *(uint8_t*)0x7fff001fdbdd = 0x0;
    *(uint8_t*)0x7fff001fdbdc = 0x0;
    *(uint8_t*)0x7fff001fdbdb = 0x0;
    *(uint8_t*)0x7fff001fdbda = 0x0;
    *(uint8_t*)0x7fff001fdbd9 = 0x0;
    *(uint8_t*)0x7fff001fdbd8 = 0x0;
    *(uint8_t*)0x7fff001fdbd7 = 0x0;
    *(uint8_t*)0x7fff001fdbd6 = 0x0;
    *(uint8_t*)0x7fff001fdbd5 = 0x0;
    *(uint8_t*)0x7fff001fdbd4 = 0x0;
    *(uint8_t*)0x7fff001fdbd3 = 0x0;
    *(uint8_t*)0x7fff001fdbd2 = 0x0;
    *(uint8_t*)0x7fff001fdbd1 = 0x0;
    *(uint128_t*)0x7fff001fdbd0 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001fdbef = 0x0;
    *(uint8_t*)0x7fff001fdbee = 0x0;
    *(uint8_t*)0x7fff001fdbed = 0x0;
    *(uint8_t*)0x7fff001fdbec = 0x0;
    *(uint8_t*)0x7fff001fdbeb = 0x0;
    *(uint8_t*)0x7fff001fdbea = 0x0;
    *(uint8_t*)0x7fff001fdbe9 = 0x0;
    *(uint8_t*)0x7fff001fdbe8 = 0x0;
    *(uint8_t*)0x7fff001fdbe7 = 0x0;
    *(uint8_t*)0x7fff001fdbe6 = 0x0;
    *(uint8_t*)0x7fff001fdbe5 = 0x0;
    *(uint8_t*)0x7fff001fdbe4 = 0x0;
    *(uint8_t*)0x7fff001fdbe3 = 0x0;
    *(uint8_t*)0x7fff001fdbe2 = 0x0;
    *(uint8_t*)0x7fff001fdbe1 = 0x0;
    *(uint128_t*)0x7fff001fdbe0 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001fdb1f = 0x0;
    *(uint8_t*)0x7fff001fdb1e = 0x0;
    *(uint8_t*)0x7fff001fdb1d = 0x0;
    *(uint8_t*)0x7fff001fdb1c = 0x0;
    *(uint8_t*)0x7fff001fdb1b = 0x0;
    *(uint8_t*)0x7fff001fdb1a = 0x0;
    *(uint8_t*)0x7fff001fdb19 = 0x0;
    *(uint8_t*)0x7fff001fdb18 = 0x0;
    *(uint8_t*)0x7fff001fdb17 = 0x0;
    *(uint8_t*)0x7fff001fdb16 = 0x0;
    *(uint8_t*)0x7fff001fdb15 = 0x0;
    *(uint8_t*)0x7fff001fdb14 = 0x0;
    *(uint8_t*)0x7fff001fdb13 = 0x0;
    *(uint8_t*)0x7fff001fdb12 = 0x0;
    *(uint8_t*)0x7fff001fdb11 = 0x0;
    *(uint128_t*)0x7fff001fdb10 = 0x0;

    // 0x180233ac2: mov dword ptr [rbp - 0x24], r13d
    *(uint8_t*)0x7fff001fdb3f = 0x0;
    *(uint8_t*)0x7fff001fdb3e = 0x0;
    *(uint8_t*)0x7fff001fdb3d = 0x0;
    *(uint8_t*)0x7fff001fdb3c = 0x3;
    *(uint32_t*)0x7fff001fdb3c = 0x3;

    // 0x180233ac6: mov dword ptr [rbp - 0x30], 1
    *(uint8_t*)0x7fff001fdb33 = 0x0;
    *(uint8_t*)0x7fff001fdb32 = 0x0;
    *(uint8_t*)0x7fff001fdb31 = 0x0;
    *(uint32_t*)0x7fff001fdb30 = 0x1;

    // 0x180233ada: mov dword ptr [rsp + 0x20], r12d
    *(uint32_t*)0x7fff001fda80 = 0x0;

    // 0x180234b00: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001fda60 = v18211;

    // 0x180234b05: mov qword ptr [rsp + 0x10], rbp
    *(uint64_t*)0x7fff001fda68 = v9667;

    // 0x180234b0a: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fda77 = t824;
    *(uint8_t*)0x7fff001fda76 = t825;
    *(uint8_t*)0x7fff001fda75 = t826;
    *(uint8_t*)0x7fff001fda74 = t827;
    *(uint8_t*)0x7fff001fda73 = t828;
    *(uint8_t*)0x7fff001fda72 = t829;
    *(uint8_t*)0x7fff001fda71 = t830;
    *(uint64_t*)0x7fff001fda70 = v9789;

    // 0x180234b0f: push rdi
    *(uint8_t*)0x7fff001fda57 = t831;
    *(uint8_t*)0x7fff001fda56 = t832;
    *(uint8_t*)0x7fff001fda55 = t833;
    *(uint8_t*)0x7fff001fda54 = t834;
    *(uint8_t*)0x7fff001fda53 = t835;
    *(uint8_t*)0x7fff001fda52 = t836;
    *(uint8_t*)0x7fff001fda51 = t837;
    *(uint64_t*)0x7fff001fda50 = v9820;

    // 0x180234b27: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180234b2f: cmp rbx, -1
    *(bytes<0>*)<sym> = t838;

    // 0x180234b54: cmp rbx, -1
    *(bytes<0>*)<sym> = t838;

    // 0x180234b46: test edx, edx
    *(bytes<0>*)<sym> = 0x3;

    // 0x180234b73: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffffed;

    // 0x180234b81: cmp r9, 0x4000
    *(bytes<0>*)<sym> = t839;

    // 0x180234b88: cmovbe ecx, r10d
    *(bytes<0>*)<sym> = t840;

    // 0x180234b8e: cmp r9, 0x40000
    *(bytes<0>*)<sym> = t841;

    // 0x180234b95: cmovbe eax, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x180234b9e: cmp r9, 0x20000
    *(bytes<0>*)<sym> = t843;

    // 0x180234ba5: cmovbe eax, r10d
    *(bytes<0>*)<sym> = t844;

    // 0x180234bd1: test edx, edx
    *(bytes<0>*)<sym> = 0x3;

    // 0x180234bef: mov dword ptr [rsp + 0x48], ecx
    *(uint32_t*)0x7fff001fda28 = 0x2;

    // 0x180234c08: movaps xmmword ptr [rsp + 0x30], xmm1
    *(uint8_t*)0x7fff001fda1f = 0x0;
    *(uint8_t*)0x7fff001fda1e = 0x0;
    *(uint8_t*)0x7fff001fda1d = 0x0;
    *(uint8_t*)0x7fff001fda1c = 0x2;
    *(uint128_t*)0x7fff001fda10 = 0x20000000f0000000e0000000e;

    // 0x180234c10: movsd qword ptr [rsp + 0x40], xmm0
    *(uint8_t*)0x7fff001fda27 = 0x0;
    *(uint8_t*)0x7fff001fda26 = 0x0;
    *(uint8_t*)0x7fff001fda25 = 0x0;
    *(uint8_t*)0x7fff001fda24 = 0x0;
    *(uint8_t*)0x7fff001fda23 = 0x0;
    *(uint8_t*)0x7fff001fda22 = 0x0;
    *(uint8_t*)0x7fff001fda21 = 0x0;
    *(uint64_t*)0x7fff001fda20 = 0x4;

    // 0x180234980: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fd9e7 = t845;
    *(uint8_t*)0x7fff001fd9e6 = t846;
    *(uint8_t*)0x7fff001fd9e5 = t847;
    *(uint8_t*)0x7fff001fd9e4 = t848;
    *(uint8_t*)0x7fff001fd9e3 = t849;
    *(uint8_t*)0x7fff001fd9e2 = t850;
    *(uint8_t*)0x7fff001fd9e1 = t851;
    *(uint64_t*)0x7fff001fd9e0 = v18302;

    // 0x180234985: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fd9e8 = v18304;

    // 0x18023498a: mov qword ptr [rsp + 0x18], rdi
    *(uint64_t*)0x7fff001fd9f0 = v18298;

    // 0x1802349a4: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1802349be: cmp r8, 0x40000000
    *(bytes<0>*)<sym> = t852;

    // 0x1802349c7: cmp r9, 0x40000000
    *(bytes<0>*)<sym> = 0xffffffffc0000000;

    // 0x1802349d0: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t853;

    // 0x1802349d4: cmp eax, 0x40
    *(bytes<0>*)<sym> = t854;

    // 0x1802349e7: cmp dword ptr [r10], ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1802349ef: cmp r8, -1
    *(bytes<0>*)<sym> = t855;

    // 0x1802349f8: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234a2a: cmp dword ptr [r10 + 0x18], 6
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180234a3c: cmp dword ptr [r10 + 8], edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180234a42: mov dword ptr [r10 + 8], edx
    *(uint8_t*)0x7fff001fda1b = 0x0;
    *(uint8_t*)0x7fff001fda1a = 0x0;
    *(uint8_t*)0x7fff001fda19 = 0x0;
    *(uint8_t*)0x7fff001fda18 = 0x7;
    *(uint32_t*)0x7fff001fda18 = 0x7;

    // 0x180234a46: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180234a4d: mov dword ptr [r10 + 4], eax
    *(uint8_t*)0x7fff001fda17 = 0x0;
    *(uint8_t*)0x7fff001fda16 = 0x0;
    *(uint8_t*)0x7fff001fda15 = 0x0;
    *(uint8_t*)0x7fff001fda14 = 0x6;
    *(uint32_t*)0x7fff001fda14 = 0x6;

    // 0x180234a51: cmp dword ptr [r10], 0xa
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180234a57: mov dword ptr [r10], 0xa
    *(uint8_t*)0x7fff001fda13 = 0x0;
    *(uint8_t*)0x7fff001fda12 = 0x0;
    *(uint8_t*)0x7fff001fda11 = 0x0;
    *(uint32_t*)0x7fff001fda10 = 0xa;

    // 0x180234a5e: cmp dword ptr [rsp + 0x28], 2
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180234a90: cmp dword ptr [rsp + 0x30], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234aa1: cmp eax, 2
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180234aea: movups xmmword ptr [rbx], xmm0
    *(uint8_t*)0x7fff001fda3f = 0x0;
    *(uint8_t*)0x7fff001fda3e = 0x0;
    *(uint8_t*)0x7fff001fda3d = 0x0;
    *(uint8_t*)0x7fff001fda3c = 0x2;
    *(uint8_t*)0x7fff001fda3b = 0x0;
    *(uint8_t*)0x7fff001fda3a = 0x0;
    *(uint8_t*)0x7fff001fda39 = 0x0;
    *(uint8_t*)0x7fff001fda38 = 0x7;
    *(uint8_t*)0x7fff001fda37 = 0x0;
    *(uint8_t*)0x7fff001fda36 = 0x0;
    *(uint8_t*)0x7fff001fda35 = 0x0;
    *(uint8_t*)0x7fff001fda34 = 0x6;
    *(uint8_t*)0x7fff001fda33 = 0x0;
    *(uint8_t*)0x7fff001fda32 = 0x0;
    *(uint8_t*)0x7fff001fda31 = 0x0;
    *(uint128_t*)0x7fff001fda30 = 0x200000007000000060000000a;

    // 0x180234af2: mov dword ptr [rbx + 0x18], eax
    *(uint32_t*)0x7fff001fda48 = 0x2;

    // 0x180234c3a: movsd qword ptr [rsi + 0x10], xmm1
    *(uint64_t*)0x7fff001fdab0 = 0x4;

    // 0x180234c3f: mov dword ptr [rsi + 0x18], eax
    *(uint32_t*)0x7fff001fdab8 = 0x2;

    // 0x180233af1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fdaf7 = 0x0;
    *(uint8_t*)0x7fff001fdaf6 = 0x0;
    *(uint8_t*)0x7fff001fdaf5 = 0x0;
    *(uint8_t*)0x7fff001fdaf4 = 0x0;
    *(uint8_t*)0x7fff001fdaf3 = 0x0;
    *(uint8_t*)0x7fff001fdaf2 = 0x0;
    *(uint8_t*)0x7fff001fdaf1 = 0x0;
    *(uint64_t*)0x7fff001fdaf0 = v18916;

    // 0x180233af8: movups xmmword ptr [rbp - 0x80], xmm2
    *(uint8_t*)0x7fff001fdae7 = 0x0;
    *(uint8_t*)0x7fff001fdae6 = 0x0;
    *(uint8_t*)0x7fff001fdae5 = 0x0;
    *(uint8_t*)0x7fff001fdae4 = 0x0;
    *(uint8_t*)0x7fff001fdae3 = 0x0;
    *(uint8_t*)0x7fff001fdae2 = 0x0;
    *(uint8_t*)0x7fff001fdae1 = 0x0;
    *(uint128_t*)0x7fff001fdae0 = 0x0;

    // 0x180233afc: mov dword ptr [rbp - 0x74], 1
    *(uint8_t*)0x7fff001fdaef = 0x0;
    *(uint8_t*)0x7fff001fdaee = 0x0;
    *(uint8_t*)0x7fff001fdaed = 0x0;
    *(uint8_t*)0x7fff001fdaec = 0x1;
    *(uint32_t*)0x7fff001fdaec = 0x1;

    // 0x180233b03: test ebx, ebx
    *(bytes<0>*)<sym> = 0x3;

    // 0x180233b1e: movups xmmword ptr [rsp + 0x40], xmm0
    *(uint8_t*)0x7fff001fdaaf = 0x0;
    *(uint8_t*)0x7fff001fdaae = 0x0;
    *(uint8_t*)0x7fff001fdaad = 0x0;
    *(uint8_t*)0x7fff001fdaac = 0x2;
    *(uint8_t*)0x7fff001fdaab = 0x0;
    *(uint8_t*)0x7fff001fdaaa = 0x0;
    *(uint8_t*)0x7fff001fdaa9 = 0x0;
    *(uint8_t*)0x7fff001fdaa8 = 0x7;
    *(uint8_t*)0x7fff001fdaa7 = 0x0;
    *(uint8_t*)0x7fff001fdaa6 = 0x0;
    *(uint8_t*)0x7fff001fdaa5 = 0x0;
    *(uint8_t*)0x7fff001fdaa4 = 0x6;
    *(uint8_t*)0x7fff001fdaa3 = 0x0;
    *(uint8_t*)0x7fff001fdaa2 = 0x0;
    *(uint8_t*)0x7fff001fdaa1 = 0x0;
    *(uint128_t*)0x7fff001fdaa0 = 0x200000007000000060000000a;

    // 0x180233b23: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fdaeb = 0x0;
    *(uint8_t*)0x7fff001fdaea = 0x0;
    *(uint8_t*)0x7fff001fdae9 = 0x0;
    *(uint8_t*)0x7fff001fdae8 = 0x2;
    *(uint32_t*)0x7fff001fdae8 = 0x2;

    // 0x180233b2e: movups xmmword ptr [rsp + 0x50], xmm0
    *(uint8_t*)0x7fff001fdabf = 0x0;
    *(uint8_t*)0x7fff001fdabe = 0x0;
    *(uint8_t*)0x7fff001fdabd = 0x0;
    *(uint8_t*)0x7fff001fdabc = 0x1;
    *(uint8_t*)0x7fff001fdabb = 0x0;
    *(uint8_t*)0x7fff001fdaba = 0x0;
    *(uint8_t*)0x7fff001fdab9 = 0x0;
    *(uint8_t*)0x7fff001fdab8 = 0x2;
    *(uint8_t*)0x7fff001fdab7 = 0x0;
    *(uint8_t*)0x7fff001fdab6 = 0x0;
    *(uint8_t*)0x7fff001fdab5 = 0x0;
    *(uint8_t*)0x7fff001fdab4 = 0x0;
    *(uint8_t*)0x7fff001fdab3 = 0x0;
    *(uint8_t*)0x7fff001fdab2 = 0x0;
    *(uint8_t*)0x7fff001fdab1 = 0x0;
    *(uint128_t*)0x7fff001fdab0 = 0x1000000020000000000000004;

    // 0x180233b38: movsd qword ptr [rsp + 0x60], xmm0
    *(uint8_t*)0x7fff001fdac7 = 0x0;
    *(uint8_t*)0x7fff001fdac6 = 0x0;
    *(uint8_t*)0x7fff001fdac5 = 0x0;
    *(uint8_t*)0x7fff001fdac4 = 0x0;
    *(uint8_t*)0x7fff001fdac3 = 0x0;
    *(uint8_t*)0x7fff001fdac2 = 0x0;
    *(uint8_t*)0x7fff001fdac1 = 0x0;
    *(uint64_t*)0x7fff001fdac0 = 0x0;

    // 0x180234850: mov qword ptr [rsp + 0x10], rbx
    *(uint64_t*)0x7fff001fda68 = v18975;

    // 0x180234855: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fda77 = t856;
    *(uint8_t*)0x7fff001fda76 = t857;
    *(uint8_t*)0x7fff001fda75 = t858;
    *(uint8_t*)0x7fff001fda74 = t859;
    *(uint8_t*)0x7fff001fda73 = t860;
    *(uint8_t*)0x7fff001fda72 = t861;
    *(uint8_t*)0x7fff001fda71 = t862;
    *(uint64_t*)0x7fff001fda70 = v18907;

    // 0x18023485a: push rdi
    *(uint8_t*)0x7fff001fda57 = t863;
    *(uint8_t*)0x7fff001fda56 = t864;
    *(uint8_t*)0x7fff001fda55 = t865;
    *(uint8_t*)0x7fff001fda54 = t866;
    *(uint8_t*)0x7fff001fda53 = t867;
    *(uint8_t*)0x7fff001fda52 = t868;
    *(uint8_t*)0x7fff001fda51 = t869;
    *(uint64_t*)0x7fff001fda50 = v18911;

    // 0x180234870: call 0x1802925d0
    *(uint8_t*)0x7fff001fda2f = 0x0;
    *(uint8_t*)0x7fff001fda2e = 0x0;
    *(uint8_t*)0x7fff001fda2d = 0x0;
    *(uint8_t*)0x7fff001fda2c = 0x1;
    *(uint8_t*)0x7fff001fda2b = 0x80;
    *(uint8_t*)0x7fff001fda2a = 0x23;
    *(uint8_t*)0x7fff001fda29 = 0x48;
    *(uint64_t*)0x7fff001fda28 = 0x180234875;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xd1;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0xc0;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff800e0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x50;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fdce0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint128_t*)0x7fff001fdcf0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdd0f = 0x0;
    *(uint8_t*)0x7fff001fdd0e = 0x0;
    *(uint8_t*)0x7fff001fdd0d = 0x0;
    *(uint8_t*)0x7fff001fdd0c = 0x0;
    *(uint8_t*)0x7fff001fdd0b = 0x0;
    *(uint8_t*)0x7fff001fdd0a = 0x0;
    *(uint8_t*)0x7fff001fdd09 = 0x0;
    *(uint8_t*)0x7fff001fdd08 = 0x0;
    *(uint8_t*)0x7fff001fdd07 = 0x0;
    *(uint8_t*)0x7fff001fdd06 = 0x0;
    *(uint8_t*)0x7fff001fdd05 = 0x0;
    *(uint8_t*)0x7fff001fdd04 = 0x0;
    *(uint8_t*)0x7fff001fdd03 = 0x0;
    *(uint8_t*)0x7fff001fdd02 = 0x0;
    *(uint8_t*)0x7fff001fdd01 = 0x0;
    *(uint128_t*)0x7fff001fdd00 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fdd1f = 0x0;
    *(uint8_t*)0x7fff001fdd1e = 0x0;
    *(uint8_t*)0x7fff001fdd1d = 0x0;
    *(uint8_t*)0x7fff001fdd1c = 0x0;
    *(uint8_t*)0x7fff001fdd1b = 0x0;
    *(uint8_t*)0x7fff001fdd1a = 0x0;
    *(uint8_t*)0x7fff001fdd19 = 0x0;
    *(uint8_t*)0x7fff001fdd18 = 0x0;
    *(uint8_t*)0x7fff001fdd17 = 0x0;
    *(uint8_t*)0x7fff001fdd16 = 0x0;
    *(uint8_t*)0x7fff001fdd15 = 0x0;
    *(uint8_t*)0x7fff001fdd14 = 0x0;
    *(uint8_t*)0x7fff001fdd13 = 0x0;
    *(uint8_t*)0x7fff001fdd12 = 0x0;
    *(uint8_t*)0x7fff001fdd11 = 0x0;
    *(uint128_t*)0x7fff001fdd10 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fdd2f = 0x0;
    *(uint8_t*)0x7fff001fdd2e = 0x0;
    *(uint8_t*)0x7fff001fdd2d = 0x0;
    *(uint8_t*)0x7fff001fdd2c = 0x0;
    *(uint8_t*)0x7fff001fdd2b = 0x0;
    *(uint8_t*)0x7fff001fdd2a = 0x0;
    *(uint8_t*)0x7fff001fdd29 = 0x0;
    *(uint8_t*)0x7fff001fdd28 = 0x0;
    *(uint8_t*)0x7fff001fdd27 = 0x0;
    *(uint8_t*)0x7fff001fdd26 = 0x0;
    *(uint8_t*)0x7fff001fdd25 = 0x0;
    *(uint8_t*)0x7fff001fdd24 = 0x0;
    *(uint8_t*)0x7fff001fdd23 = 0x0;
    *(uint8_t*)0x7fff001fdd22 = 0x0;
    *(uint8_t*)0x7fff001fdd21 = 0x0;
    *(uint128_t*)0x7fff001fdd20 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fdd3f = 0x0;
    *(uint8_t*)0x7fff001fdd3e = 0x0;
    *(uint8_t*)0x7fff001fdd3d = 0x0;
    *(uint8_t*)0x7fff001fdd3c = 0x0;
    *(uint8_t*)0x7fff001fdd3b = 0x0;
    *(uint8_t*)0x7fff001fdd3a = 0x0;
    *(uint8_t*)0x7fff001fdd39 = 0x0;
    *(uint8_t*)0x7fff001fdd38 = 0x0;
    *(uint8_t*)0x7fff001fdd37 = 0x0;
    *(uint8_t*)0x7fff001fdd36 = 0x0;
    *(uint8_t*)0x7fff001fdd35 = 0x0;
    *(uint8_t*)0x7fff001fdd34 = 0x0;
    *(uint128_t*)0x7fff001fdd30 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fdd4f = 0x0;
    *(uint8_t*)0x7fff001fdd4e = 0x0;
    *(uint8_t*)0x7fff001fdd4d = 0x0;
    *(uint8_t*)0x7fff001fdd4c = 0x0;
    *(uint8_t*)0x7fff001fdd4b = 0x0;
    *(uint8_t*)0x7fff001fdd4a = 0x0;
    *(uint8_t*)0x7fff001fdd49 = 0x0;
    *(uint8_t*)0x7fff001fdd48 = 0x0;
    *(uint8_t*)0x7fff001fdd47 = 0x0;
    *(uint8_t*)0x7fff001fdd46 = 0x0;
    *(uint8_t*)0x7fff001fdd45 = 0x0;
    *(uint8_t*)0x7fff001fdd44 = 0x0;
    *(uint8_t*)0x7fff001fdd43 = 0x0;
    *(uint8_t*)0x7fff001fdd42 = 0x0;
    *(uint8_t*)0x7fff001fdd41 = 0x0;
    *(uint128_t*)0x7fff001fdd40 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fdd5b = 0x0;
    *(uint8_t*)0x7fff001fdd5a = 0x0;
    *(uint8_t*)0x7fff001fdd59 = 0x0;
    *(uint8_t*)0x7fff001fdd58 = 0x0;
    *(uint8_t*)0x7fff001fdd57 = 0x0;
    *(uint8_t*)0x7fff001fdd56 = 0x0;
    *(uint8_t*)0x7fff001fdd55 = 0x0;
    *(uint8_t*)0x7fff001fdd54 = 0x0;
    *(uint8_t*)0x7fff001fdd53 = 0x0;
    *(uint8_t*)0x7fff001fdd52 = 0x0;
    *(uint8_t*)0x7fff001fdd51 = 0x0;
    *(uint128_t*)0x7fff001fdd50 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x7fff001fdd67 = 0x0;
    *(uint8_t*)0x7fff001fdd66 = 0x0;
    *(uint8_t*)0x7fff001fdd65 = 0x0;
    *(uint8_t*)0x7fff001fdd64 = 0x0;
    *(uint8_t*)0x7fff001fdd63 = 0x0;
    *(uint8_t*)0x7fff001fdd62 = 0x0;
    *(uint8_t*)0x7fff001fdd61 = 0x0;
    *(uint128_t*)0x7fff001fdd60 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x7fff001fdd7f = 0x0;
    *(uint8_t*)0x7fff001fdd7e = 0x0;
    *(uint8_t*)0x7fff001fdd7d = 0x0;
    *(uint8_t*)0x7fff001fdd7c = 0x0;
    *(uint8_t*)0x7fff001fdd7b = 0x0;
    *(uint8_t*)0x7fff001fdd7a = 0x0;
    *(uint8_t*)0x7fff001fdd79 = 0x0;
    *(uint8_t*)0x7fff001fdd78 = 0x0;
    *(uint8_t*)0x7fff001fdd77 = 0x0;
    *(uint8_t*)0x7fff001fdd76 = 0x0;
    *(uint8_t*)0x7fff001fdd75 = 0x0;
    *(uint8_t*)0x7fff001fdd74 = 0x0;
    *(uint128_t*)0x7fff001fdd70 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001fdd8f = 0x0;
    *(uint8_t*)0x7fff001fdd8e = 0x0;
    *(uint8_t*)0x7fff001fdd8d = 0x0;
    *(uint8_t*)0x7fff001fdd8c = 0x0;
    *(uint8_t*)0x7fff001fdd8b = 0x0;
    *(uint8_t*)0x7fff001fdd8a = 0x0;
    *(uint8_t*)0x7fff001fdd89 = 0x0;
    *(uint8_t*)0x7fff001fdd88 = 0x0;
    *(uint8_t*)0x7fff001fdd87 = 0x0;
    *(uint8_t*)0x7fff001fdd86 = 0x0;
    *(uint8_t*)0x7fff001fdd85 = 0x0;
    *(uint8_t*)0x7fff001fdd84 = 0x0;
    *(uint8_t*)0x7fff001fdd83 = 0x0;
    *(uint8_t*)0x7fff001fdd82 = 0x0;
    *(uint8_t*)0x7fff001fdd81 = 0x0;
    *(uint128_t*)0x7fff001fdd80 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001fdd9f = 0x0;
    *(uint8_t*)0x7fff001fdd9e = 0x0;
    *(uint8_t*)0x7fff001fdd9d = 0x0;
    *(uint8_t*)0x7fff001fdd9c = 0x0;
    *(uint8_t*)0x7fff001fdd9b = 0x0;
    *(uint8_t*)0x7fff001fdd9a = 0x0;
    *(uint8_t*)0x7fff001fdd99 = 0x0;
    *(uint8_t*)0x7fff001fdd98 = 0x0;
    *(uint8_t*)0x7fff001fdd97 = 0x0;
    *(uint8_t*)0x7fff001fdd96 = 0x0;
    *(uint8_t*)0x7fff001fdd95 = 0x0;
    *(uint8_t*)0x7fff001fdd94 = 0x0;
    *(uint8_t*)0x7fff001fdd93 = 0x0;
    *(uint8_t*)0x7fff001fdd92 = 0x0;
    *(uint8_t*)0x7fff001fdd91 = 0x0;
    *(uint128_t*)0x7fff001fdd90 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001fddaf = 0x0;
    *(uint8_t*)0x7fff001fddae = 0x0;
    *(uint8_t*)0x7fff001fddad = 0x0;
    *(uint8_t*)0x7fff001fddac = 0x0;
    *(uint8_t*)0x7fff001fdda7 = 0x0;
    *(uint8_t*)0x7fff001fdda6 = 0x0;
    *(uint8_t*)0x7fff001fdda5 = 0x0;
    *(uint8_t*)0x7fff001fdda4 = 0x0;
    *(uint8_t*)0x7fff001fdda3 = 0x0;
    *(uint8_t*)0x7fff001fdda2 = 0x0;
    *(uint8_t*)0x7fff001fdda1 = 0x0;
    *(uint128_t*)0x7fff001fdda0 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001fdcd3 = 0x0;
    *(uint8_t*)0x7fff001fdcd2 = 0x0;
    *(uint8_t*)0x7fff001fdcd1 = 0x0;
    *(uint128_t*)0x7fff001fdcd0 = 0x0;

    // 0x180234880: movups xmmword ptr [rbx + 4], xmm0
    *(uint8_t*)0x7fff001fdce3 = 0x0;
    *(uint8_t*)0x7fff001fdce2 = 0x0;
    *(uint8_t*)0x7fff001fdce1 = 0x0;
    *(uint8_t*)0x7fff001fdcdf = 0x0;
    *(uint8_t*)0x7fff001fdcde = 0x0;
    *(uint8_t*)0x7fff001fdcdd = 0x0;
    *(uint8_t*)0x7fff001fdcdc = 0x7;
    *(uint8_t*)0x7fff001fdcdb = 0x0;
    *(uint8_t*)0x7fff001fdcda = 0x0;
    *(uint8_t*)0x7fff001fdcd9 = 0x0;
    *(uint8_t*)0x7fff001fdcd8 = 0x6;
    *(uint8_t*)0x7fff001fdcd7 = 0x0;
    *(uint8_t*)0x7fff001fdcd6 = 0x0;
    *(uint8_t*)0x7fff001fdcd5 = 0x0;
    *(uint128_t*)0x7fff001fdcd4 = 0x200000007000000060000000a;

    // 0x180234889: movsd qword ptr [rbx + 0x14], xmm1
    *(uint8_t*)0x7fff001fdceb = 0x0;
    *(uint8_t*)0x7fff001fdcea = 0x0;
    *(uint8_t*)0x7fff001fdce9 = 0x0;
    *(uint8_t*)0x7fff001fdce8 = 0x0;
    *(uint8_t*)0x7fff001fdce7 = 0x0;
    *(uint8_t*)0x7fff001fdce6 = 0x0;
    *(uint8_t*)0x7fff001fdce5 = 0x0;
    *(uint64_t*)0x7fff001fdce4 = 0x4;

    // 0x180234891: mov dword ptr [rbx + 0x1c], eax
    *(uint8_t*)0x7fff001fdcef = 0x0;
    *(uint8_t*)0x7fff001fdcee = 0x0;
    *(uint8_t*)0x7fff001fdced = 0x0;
    *(uint8_t*)0x7fff001fdcec = 0x2;
    *(uint32_t*)0x7fff001fdcec = 0x2;

    // 0x180234899: movsd qword ptr [rbx + 0x20], xmm0
    *(uint8_t*)0x7fff001fdcf7 = 0x0;
    *(uint8_t*)0x7fff001fdcf6 = 0x0;
    *(uint8_t*)0x7fff001fdcf5 = 0x0;
    *(uint8_t*)0x7fff001fdcf4 = 0x0;
    *(uint8_t*)0x7fff001fdcf3 = 0x0;
    *(uint8_t*)0x7fff001fdcf2 = 0x0;
    *(uint8_t*)0x7fff001fdcf1 = 0x0;
    *(uint64_t*)0x7fff001fdcf0 = 0x1;

    // 0x1802348a1: mov dword ptr [rbx + 0x28], eax
    *(uint8_t*)0x7fff001fdcfb = 0x0;
    *(uint8_t*)0x7fff001fdcfa = 0x0;
    *(uint8_t*)0x7fff001fdcf9 = 0x0;
    *(uint8_t*)0x7fff001fdcf8 = 0x0;
    *(uint32_t*)0x7fff001fdcf8 = 0x0;

    // 0x1802348a4: mov dword ptr [rbx + 0x2c], esi
    *(uint8_t*)0x7fff001fdcff = 0x0;
    *(uint8_t*)0x7fff001fdcfe = 0x0;
    *(uint8_t*)0x7fff001fdcfd = 0x0;
    *(uint8_t*)0x7fff001fdcfc = 0x3;
    *(uint32_t*)0x7fff001fdcfc = 0x3;

    // 0x1802348a7: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802348b1: cmp eax, 2
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1802348cc: mov dword ptr [rbx + 0xa0], ecx
    *(uint8_t*)0x7fff001fdd73 = 0x0;
    *(uint8_t*)0x7fff001fdd72 = 0x0;
    *(uint8_t*)0x7fff001fdd71 = 0x0;
    *(uint32_t*)0x7fff001fdd70 = 0x2;

    // 0x1802348df: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802348e3: cmp dword ptr [r9], 7
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x1802348f8: mov dword ptr [rbx + 0x8c], eax
    *(uint8_t*)0x7fff001fdd5f = 0x0;
    *(uint8_t*)0x7fff001fdd5e = 0x0;
    *(uint8_t*)0x7fff001fdd5d = 0x0;
    *(uint8_t*)0x7fff001fdd5c = 0x2;
    *(uint32_t*)0x7fff001fdd5c = 0x2;

    // 0x180234901: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234905: cmp dword ptr [r9], 7
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x18023491a: mov dword ptr [rbx + 0x60], eax
    *(uint8_t*)0x7fff001fdd33 = 0x0;
    *(uint8_t*)0x7fff001fdd32 = 0x0;
    *(uint8_t*)0x7fff001fdd31 = 0x0;
    *(uint32_t*)0x7fff001fdd30 = 0x2;

    // 0x180234929: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234930: mov qword ptr [rbx + 0x98], rax
    *(uint8_t*)0x7fff001fdd6f = 0x0;
    *(uint8_t*)0x7fff001fdd6e = 0x0;
    *(uint8_t*)0x7fff001fdd6d = 0x0;
    *(uint8_t*)0x7fff001fdd6c = 0x0;
    *(uint8_t*)0x7fff001fdd6b = 0x0;
    *(uint8_t*)0x7fff001fdd6a = 0x2;
    *(uint8_t*)0x7fff001fdd69 = 0x0;
    *(uint64_t*)0x7fff001fdd68 = v19744;

    // 0x18023493d: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234957: cmp esi, 0xa
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x180234964: mov dword ptr [rbx + 0xd8], edx
    *(uint8_t*)0x7fff001fddab = 0x0;
    *(uint8_t*)0x7fff001fddaa = 0x0;
    *(uint8_t*)0x7fff001fdda9 = 0x0;
    *(uint8_t*)0x7fff001fdda8 = 0x2;
    *(uint32_t*)0x7fff001fdda8 = 0x2;

    // 0x180233b4d: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fda9f = 0x0;
    *(uint8_t*)0x7fff001fda9e = 0x0;
    *(uint8_t*)0x7fff001fda9d = 0x7f;
    *(uint8_t*)0x7fff001fda9c = 0xff;
    *(uint8_t*)0x7fff001fda9b = 0x0;
    *(uint8_t*)0x7fff001fda9a = 0x1f;
    *(uint8_t*)0x7fff001fda99 = 0xdc;
    *(uint64_t*)0x7fff001fda98 = v19808;

    // 0x180233b56: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001fda97 = 0x0;
    *(uint8_t*)0x7fff001fda96 = 0x0;
    *(uint8_t*)0x7fff001fda95 = 0x0;
    *(uint8_t*)0x7fff001fda94 = 0x0;
    *(uint8_t*)0x7fff001fda93 = 0x0;
    *(uint8_t*)0x7fff001fda92 = 0x0;
    *(uint8_t*)0x7fff001fda91 = 0x0;
    *(uint64_t*)0x7fff001fda90 = v17376;

    // 0x180233b5e: mov qword ptr [rsp + 0x28], r12
    *(uint8_t*)0x7fff001fda8f = 0x0;
    *(uint8_t*)0x7fff001fda8e = 0x0;
    *(uint8_t*)0x7fff001fda8d = 0x0;
    *(uint8_t*)0x7fff001fda8c = 0x0;
    *(uint8_t*)0x7fff001fda8b = 0x0;
    *(uint8_t*)0x7fff001fda8a = 0x0;
    *(uint8_t*)0x7fff001fda89 = 0x0;
    *(uint64_t*)0x7fff001fda88 = v17376;

    // 0x180233b66: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fda87 = t870;
    *(uint8_t*)0x7fff001fda86 = t871;
    *(uint8_t*)0x7fff001fda85 = t872;
    *(uint8_t*)0x7fff001fda84 = t873;
    *(uint8_t*)0x7fff001fda83 = t874;
    *(uint8_t*)0x7fff001fda82 = t875;
    *(uint8_t*)0x7fff001fda81 = t876;
    *(uint64_t*)0x7fff001fda80 = v19803;

    // 0x180233b6b: call 0x1802345c0
    *(uint8_t*)0x7fff001fda5f = 0x0;
    *(uint8_t*)0x7fff001fda5e = 0x0;
    *(uint8_t*)0x7fff001fda5d = 0x0;
    *(uint8_t*)0x7fff001fda5c = 0x1;
    *(uint8_t*)0x7fff001fda5b = 0x80;
    *(uint8_t*)0x7fff001fda5a = 0x23;
    *(uint8_t*)0x7fff001fda59 = 0x3b;
    *(uint64_t*)0x7fff001fda58 = 0x180233b70;

    // 0x1802345c0: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fda67 = 0x0;
    *(uint8_t*)0x7fff001fda66 = 0x0;
    *(uint8_t*)0x7fff001fda65 = 0x0;
    *(uint8_t*)0x7fff001fda64 = 0x0;
    *(uint8_t*)0x7fff001fda63 = 0x0;
    *(uint8_t*)0x7fff001fda62 = 0x0;
    *(uint8_t*)0x7fff001fda61 = 0x0;
    *(uint64_t*)0x7fff001fda60 = v19793;

    // 0x1802345c5: mov qword ptr [rsp + 0x10], rbp
    *(uint8_t*)0x7fff001fda6f = 0x0;
    *(uint8_t*)0x7fff001fda6e = 0x0;
    *(uint8_t*)0x7fff001fda6d = 0x7f;
    *(uint8_t*)0x7fff001fda6c = 0xff;
    *(uint8_t*)0x7fff001fda6b = 0x0;
    *(uint8_t*)0x7fff001fda6a = 0x1f;
    *(uint8_t*)0x7fff001fda69 = 0xdb;
    *(uint64_t*)0x7fff001fda68 = v18860;

    // 0x1802345ca: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fda77 = t877;
    *(uint8_t*)0x7fff001fda76 = t878;
    *(uint8_t*)0x7fff001fda75 = t879;
    *(uint8_t*)0x7fff001fda74 = t880;
    *(uint8_t*)0x7fff001fda73 = t881;
    *(uint8_t*)0x7fff001fda72 = t882;
    *(uint8_t*)0x7fff001fda71 = t883;
    *(uint64_t*)0x7fff001fda70 = v19775;

    // 0x1802345cf: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fda7f = t870;
    *(uint8_t*)0x7fff001fda7e = t871;
    *(uint8_t*)0x7fff001fda7d = t872;
    *(uint8_t*)0x7fff001fda7c = t873;
    *(uint8_t*)0x7fff001fda7b = t874;
    *(uint8_t*)0x7fff001fda7a = t875;
    *(uint8_t*)0x7fff001fda79 = t876;
    *(uint64_t*)0x7fff001fda78 = v19803;

    // 0x1802345d4: push r12
    *(uint8_t*)0x7fff001fda57 = 0x0;
    *(uint8_t*)0x7fff001fda56 = 0x0;
    *(uint8_t*)0x7fff001fda55 = 0x0;
    *(uint8_t*)0x7fff001fda54 = 0x0;
    *(uint8_t*)0x7fff001fda53 = 0x0;
    *(uint8_t*)0x7fff001fda52 = 0x0;
    *(uint8_t*)0x7fff001fda51 = 0x0;
    *(uint64_t*)0x7fff001fda50 = v17376;

    // 0x1802345d6: push r14
    *(uint8_t*)0x7fff001fda4f = t884;
    *(uint8_t*)0x7fff001fda4e = t885;
    *(uint8_t*)0x7fff001fda4d = t886;
    *(uint8_t*)0x7fff001fda4c = t887;
    *(uint8_t*)0x7fff001fda4b = t888;
    *(uint8_t*)0x7fff001fda4a = t889;
    *(uint8_t*)0x7fff001fda49 = t890;
    *(uint64_t*)0x7fff001fda48 = v9787;

    // 0x1802345d8: push r15
    *(uint8_t*)0x7fff001fda47 = t891;
    *(uint8_t*)0x7fff001fda46 = t892;
    *(uint8_t*)0x7fff001fda45 = t893;
    *(uint8_t*)0x7fff001fda44 = t894;
    *(uint8_t*)0x7fff001fda43 = t895;
    *(uint8_t*)0x7fff001fda42 = t896;
    *(uint8_t*)0x7fff001fda41 = t897;
    *(uint64_t*)0x7fff001fda40 = v9785;

    // 0x1802345f7: mov dword ptr [rsp + 0x28], r12d
    *(uint8_t*)0x7fff001fda0b = 0x0;
    *(uint8_t*)0x7fff001fda0a = 0x0;
    *(uint8_t*)0x7fff001fda09 = 0x0;
    *(uint8_t*)0x7fff001fda08 = 0x0;
    *(uint32_t*)0x7fff001fda08 = 0x0;

    // 0x1802345ff: mov dword ptr [rsp + 0x20], r12d
    *(uint8_t*)0x7fff001fda03 = 0x0;
    *(uint8_t*)0x7fff001fda02 = 0x0;
    *(uint8_t*)0x7fff001fda01 = 0x0;
    *(uint8_t*)0x7fff001fda00 = 0x0;
    *(uint32_t*)0x7fff001fda00 = 0x0;

    // 0x180234615: call 0x180235390
    *(uint8_t*)0x7fff001fd9df = 0x0;
    *(uint8_t*)0x7fff001fd9de = 0x0;
    *(uint8_t*)0x7fff001fd9dd = 0x0;
    *(uint8_t*)0x7fff001fd9dc = 0x1;
    *(uint8_t*)0x7fff001fd9db = 0x80;
    *(uint8_t*)0x7fff001fd9da = 0x23;
    *(uint8_t*)0x7fff001fd9d9 = 0x46;
    *(uint64_t*)0x7fff001fd9d8 = 0x18023461a;

    // 0x180235390: mov qword ptr [rsp + 0x20], r9
    *(uint64_t*)0x7fff001fd9f8 = v19995;

    // 0x180235395: push rbx
    *(uint8_t*)0x7fff001fd9d7 = 0x0;
    *(uint8_t*)0x7fff001fd9d6 = 0x0;
    *(uint8_t*)0x7fff001fd9d5 = 0x7f;
    *(uint8_t*)0x7fff001fd9d4 = 0xff;
    *(uint8_t*)0x7fff001fd9d3 = 0x0;
    *(uint8_t*)0x7fff001fd9d2 = 0x1f;
    *(uint8_t*)0x7fff001fd9d1 = 0xdb;
    *(uint64_t*)0x7fff001fd9d0 = v19999;

    // 0x180235396: push rbp
    *(uint8_t*)0x7fff001fd9cf = t898;
    *(uint8_t*)0x7fff001fd9ce = t899;
    *(uint8_t*)0x7fff001fd9cd = t900;
    *(uint8_t*)0x7fff001fd9cc = t901;
    *(uint8_t*)0x7fff001fd9cb = t902;
    *(uint8_t*)0x7fff001fd9ca = t903;
    *(uint8_t*)0x7fff001fd9c9 = t904;
    *(uint64_t*)0x7fff001fd9c8 = v19973;

    // 0x180235397: push rsi
    *(uint8_t*)0x7fff001fd9c7 = t905;
    *(uint8_t*)0x7fff001fd9c6 = t906;
    *(uint8_t*)0x7fff001fd9c5 = t907;
    *(uint8_t*)0x7fff001fd9c4 = t908;
    *(uint8_t*)0x7fff001fd9c3 = t909;
    *(uint8_t*)0x7fff001fd9c2 = t910;
    *(uint8_t*)0x7fff001fd9c1 = t911;
    *(uint64_t*)0x7fff001fd9c0 = v19971;

    // 0x180235398: push rdi
    *(uint8_t*)0x7fff001fd9bf = 0x0;
    *(uint8_t*)0x7fff001fd9be = 0x0;
    *(uint8_t*)0x7fff001fd9bd = 0x0;
    *(uint8_t*)0x7fff001fd9bc = 0x0;
    *(uint8_t*)0x7fff001fd9bb = 0x0;
    *(uint8_t*)0x7fff001fd9ba = 0x0;
    *(uint8_t*)0x7fff001fd9b9 = 0x0;
    *(uint64_t*)0x7fff001fd9b8 = v19962;

    // 0x180235399: push r12
    *(uint8_t*)0x7fff001fd9b7 = 0x0;
    *(uint8_t*)0x7fff001fd9b6 = 0x0;
    *(uint8_t*)0x7fff001fd9b5 = 0x0;
    *(uint8_t*)0x7fff001fd9b4 = 0x0;
    *(uint8_t*)0x7fff001fd9b3 = 0x0;
    *(uint8_t*)0x7fff001fd9b2 = 0x0;
    *(uint8_t*)0x7fff001fd9b1 = 0x0;
    *(uint64_t*)0x7fff001fd9b0 = v19964;

    // 0x18023539b: push r13
    *(uint8_t*)0x7fff001fd9af = 0x0;
    *(uint8_t*)0x7fff001fd9ae = 0x0;
    *(uint8_t*)0x7fff001fd9ad = 0x0;
    *(uint8_t*)0x7fff001fd9ac = 0x0;
    *(uint8_t*)0x7fff001fd9ab = 0x0;
    *(uint8_t*)0x7fff001fd9aa = 0x0;
    *(uint8_t*)0x7fff001fd9a9 = 0x0;
    *(uint64_t*)0x7fff001fd9a8 = v17554;

    // 0x18023539d: push r14
    *(uint8_t*)0x7fff001fd9a7 = t912;
    *(uint8_t*)0x7fff001fd9a6 = t913;
    *(uint8_t*)0x7fff001fd9a5 = t914;
    *(uint8_t*)0x7fff001fd9a4 = t915;
    *(uint8_t*)0x7fff001fd9a3 = t916;
    *(uint8_t*)0x7fff001fd9a2 = t917;
    *(uint8_t*)0x7fff001fd9a1 = t918;
    *(uint64_t*)0x7fff001fd9a0 = v19975;

    // 0x18023539f: push r15
    *(uint8_t*)0x7fff001fd99f = t919;
    *(uint8_t*)0x7fff001fd99e = t920;
    *(uint8_t*)0x7fff001fd99d = t921;
    *(uint8_t*)0x7fff001fd99c = t922;
    *(uint8_t*)0x7fff001fd99b = t923;
    *(uint8_t*)0x7fff001fd99a = t924;
    *(uint8_t*)0x7fff001fd999 = t925;
    *(uint64_t*)0x7fff001fd998 = v19984;

    // 0x1802353a8: mov dword ptr [rcx + 0x3c8], 1
    *(uint8_t*)0x7fff001fdecb = 0x0;
    *(uint8_t*)0x7fff001fdeca = 0x0;
    *(uint8_t*)0x7fff001fdec9 = 0x0;
    *(uint8_t*)0x7fff001fdec8 = 0x1;
    *(uint32_t*)0x7fff001fdec8 = 0x1;

    // 0x1802353d0: movups xmmword ptr [r10], xmm0
    *(uint8_t*)0x7fff001fdbff = 0x0;
    *(uint8_t*)0x7fff001fdbfe = 0x0;
    *(uint8_t*)0x7fff001fdbfd = 0x0;
    *(uint8_t*)0x7fff001fdbfc = 0x7;
    *(uint8_t*)0x7fff001fdbfb = 0x0;
    *(uint8_t*)0x7fff001fdbfa = 0x0;
    *(uint8_t*)0x7fff001fdbf9 = 0x0;
    *(uint8_t*)0x7fff001fdbf8 = 0x6;
    *(uint8_t*)0x7fff001fdbf7 = 0x0;
    *(uint8_t*)0x7fff001fdbf6 = 0x0;
    *(uint8_t*)0x7fff001fdbf5 = 0x0;
    *(uint8_t*)0x7fff001fdbf4 = 0xa;
    *(uint8_t*)0x7fff001fdbf3 = 0x0;
    *(uint8_t*)0x7fff001fdbf2 = 0x0;
    *(uint8_t*)0x7fff001fdbf1 = 0x0;
    *(uint128_t*)0x7fff001fdbf0 = 0x7000000060000000a00000000;

    // 0x1802353db: movups xmmword ptr [r10 + 0x10], xmm1
    *(uint8_t*)0x7fff001fdc0f = 0x0;
    *(uint8_t*)0x7fff001fdc0e = 0x0;
    *(uint8_t*)0x7fff001fdc0d = 0x0;
    *(uint8_t*)0x7fff001fdc0c = 0x2;
    *(uint8_t*)0x7fff001fdc0b = 0x0;
    *(uint8_t*)0x7fff001fdc0a = 0x0;
    *(uint8_t*)0x7fff001fdc09 = 0x0;
    *(uint8_t*)0x7fff001fdc08 = 0x0;
    *(uint8_t*)0x7fff001fdc07 = 0x0;
    *(uint8_t*)0x7fff001fdc06 = 0x0;
    *(uint8_t*)0x7fff001fdc05 = 0x0;
    *(uint8_t*)0x7fff001fdc04 = 0x4;
    *(uint8_t*)0x7fff001fdc03 = 0x0;
    *(uint8_t*)0x7fff001fdc02 = 0x0;
    *(uint8_t*)0x7fff001fdc01 = 0x0;
    *(uint128_t*)0x7fff001fdc00 = 0x2000000000000000400000002;

    // 0x1802353e4: movups xmmword ptr [r10 + 0x20], xmm0
    *(uint8_t*)0x7fff001fdc1f = 0x0;
    *(uint8_t*)0x7fff001fdc1e = 0x0;
    *(uint8_t*)0x7fff001fdc1d = 0x0;
    *(uint8_t*)0x7fff001fdc1c = 0x3;
    *(uint8_t*)0x7fff001fdc1b = 0x0;
    *(uint8_t*)0x7fff001fdc1a = 0x0;
    *(uint8_t*)0x7fff001fdc19 = 0x0;
    *(uint8_t*)0x7fff001fdc18 = 0x0;
    *(uint8_t*)0x7fff001fdc17 = 0x0;
    *(uint8_t*)0x7fff001fdc16 = 0x0;
    *(uint8_t*)0x7fff001fdc15 = 0x0;
    *(uint8_t*)0x7fff001fdc14 = 0x0;
    *(uint8_t*)0x7fff001fdc13 = 0x0;
    *(uint8_t*)0x7fff001fdc12 = 0x0;
    *(uint8_t*)0x7fff001fdc11 = 0x0;
    *(uint128_t*)0x7fff001fdc10 = 0x3000000000000000000000001;

    // 0x1802353ed: movups xmmword ptr [r10 + 0x30], xmm1
    *(uint8_t*)0x7fff001fdc2f = 0x0;
    *(uint8_t*)0x7fff001fdc2e = 0x0;
    *(uint8_t*)0x7fff001fdc2d = 0x0;
    *(uint8_t*)0x7fff001fdc2c = 0x0;
    *(uint8_t*)0x7fff001fdc2b = 0x0;
    *(uint8_t*)0x7fff001fdc2a = 0x0;
    *(uint8_t*)0x7fff001fdc29 = 0x0;
    *(uint8_t*)0x7fff001fdc28 = 0x0;
    *(uint8_t*)0x7fff001fdc27 = 0x0;
    *(uint8_t*)0x7fff001fdc26 = 0x0;
    *(uint8_t*)0x7fff001fdc25 = 0x0;
    *(uint8_t*)0x7fff001fdc24 = 0x0;
    *(uint8_t*)0x7fff001fdc23 = 0x0;
    *(uint8_t*)0x7fff001fdc22 = 0x0;
    *(uint8_t*)0x7fff001fdc21 = 0x0;
    *(uint128_t*)0x7fff001fdc20 = 0x0;

    // 0x1802353f6: movups xmmword ptr [r10 + 0x40], xmm0
    *(uint8_t*)0x7fff001fdc3f = 0x0;
    *(uint8_t*)0x7fff001fdc3e = 0x0;
    *(uint8_t*)0x7fff001fdc3d = 0x0;
    *(uint8_t*)0x7fff001fdc3c = 0x0;
    *(uint8_t*)0x7fff001fdc3b = 0x0;
    *(uint8_t*)0x7fff001fdc3a = 0x0;
    *(uint8_t*)0x7fff001fdc39 = 0x0;
    *(uint8_t*)0x7fff001fdc38 = 0x0;
    *(uint8_t*)0x7fff001fdc37 = 0x0;
    *(uint8_t*)0x7fff001fdc36 = 0x0;
    *(uint8_t*)0x7fff001fdc35 = 0x0;
    *(uint8_t*)0x7fff001fdc34 = 0x0;
    *(uint8_t*)0x7fff001fdc33 = 0x0;
    *(uint8_t*)0x7fff001fdc32 = 0x0;
    *(uint8_t*)0x7fff001fdc31 = 0x0;
    *(uint128_t*)0x7fff001fdc30 = 0x0;

    // 0x1802353ff: movups xmmword ptr [r10 + 0x50], xmm1
    *(uint8_t*)0x7fff001fdc4f = 0x0;
    *(uint8_t*)0x7fff001fdc4e = 0x0;
    *(uint8_t*)0x7fff001fdc4d = 0x0;
    *(uint8_t*)0x7fff001fdc4c = 0x0;
    *(uint8_t*)0x7fff001fdc4b = 0x0;
    *(uint8_t*)0x7fff001fdc4a = 0x0;
    *(uint8_t*)0x7fff001fdc49 = 0x0;
    *(uint8_t*)0x7fff001fdc48 = 0x0;
    *(uint8_t*)0x7fff001fdc47 = 0x0;
    *(uint8_t*)0x7fff001fdc46 = 0x0;
    *(uint8_t*)0x7fff001fdc45 = 0x0;
    *(uint8_t*)0x7fff001fdc44 = 0x0;
    *(uint8_t*)0x7fff001fdc43 = 0x0;
    *(uint8_t*)0x7fff001fdc42 = 0x0;
    *(uint8_t*)0x7fff001fdc41 = 0x0;
    *(uint128_t*)0x7fff001fdc40 = 0x0;

    // 0x180235408: movups xmmword ptr [r10 + 0x60], xmm0
    *(uint8_t*)0x7fff001fdc5f = 0x0;
    *(uint8_t*)0x7fff001fdc5e = 0x0;
    *(uint8_t*)0x7fff001fdc5d = 0x0;
    *(uint8_t*)0x7fff001fdc5c = 0x0;
    *(uint8_t*)0x7fff001fdc5b = 0x0;
    *(uint8_t*)0x7fff001fdc5a = 0x0;
    *(uint8_t*)0x7fff001fdc59 = 0x0;
    *(uint8_t*)0x7fff001fdc58 = 0x0;
    *(uint8_t*)0x7fff001fdc57 = 0x0;
    *(uint8_t*)0x7fff001fdc56 = 0x0;
    *(uint8_t*)0x7fff001fdc55 = 0x0;
    *(uint8_t*)0x7fff001fdc54 = 0x0;
    *(uint8_t*)0x7fff001fdc53 = 0x0;
    *(uint8_t*)0x7fff001fdc52 = 0x0;
    *(uint8_t*)0x7fff001fdc51 = 0x0;
    *(uint128_t*)0x7fff001fdc50 = 0x2;

    // 0x180235415: movups xmmword ptr [rax - 0x10], xmm0
    *(uint8_t*)0x7fff001fdc6f = 0x0;
    *(uint8_t*)0x7fff001fdc6e = 0x0;
    *(uint8_t*)0x7fff001fdc6d = 0x0;
    *(uint8_t*)0x7fff001fdc6c = 0x0;
    *(uint8_t*)0x7fff001fdc6b = 0x0;
    *(uint8_t*)0x7fff001fdc6a = 0x0;
    *(uint8_t*)0x7fff001fdc69 = 0x0;
    *(uint8_t*)0x7fff001fdc68 = 0x0;
    *(uint8_t*)0x7fff001fdc67 = 0x0;
    *(uint8_t*)0x7fff001fdc66 = 0x0;
    *(uint8_t*)0x7fff001fdc65 = 0x0;
    *(uint8_t*)0x7fff001fdc64 = 0x0;
    *(uint8_t*)0x7fff001fdc63 = 0x0;
    *(uint8_t*)0x7fff001fdc62 = 0x0;
    *(uint8_t*)0x7fff001fdc61 = 0x0;
    *(uint128_t*)0x7fff001fdc60 = 0x0;

    // 0x18023541c: movups xmmword ptr [rax], xmm1
    *(uint8_t*)0x7fff001fdc7f = 0x0;
    *(uint8_t*)0x7fff001fdc7e = 0x0;
    *(uint8_t*)0x7fff001fdc7d = 0x0;
    *(uint8_t*)0x7fff001fdc7c = 0x2;
    *(uint8_t*)0x7fff001fdc7b = 0x0;
    *(uint8_t*)0x7fff001fdc7a = 0x0;
    *(uint8_t*)0x7fff001fdc79 = 0x0;
    *(uint8_t*)0x7fff001fdc78 = 0x0;
    *(uint8_t*)0x7fff001fdc77 = 0x0;
    *(uint8_t*)0x7fff001fdc76 = 0x0;
    *(uint8_t*)0x7fff001fdc75 = 0x0;
    *(uint8_t*)0x7fff001fdc74 = 0x0;
    *(uint8_t*)0x7fff001fdc73 = 0x0;
    *(uint8_t*)0x7fff001fdc72 = 0x0;
    *(uint8_t*)0x7fff001fdc71 = 0x0;
    *(uint128_t*)0x7fff001fdc70 = 0x2000000000000000000000000;

    // 0x180235423: movups xmmword ptr [rax + 0x10], xmm0
    *(uint8_t*)0x7fff001fdc8f = 0x0;
    *(uint8_t*)0x7fff001fdc8e = 0x0;
    *(uint8_t*)0x7fff001fdc8d = 0x0;
    *(uint8_t*)0x7fff001fdc8c = 0x0;
    *(uint8_t*)0x7fff001fdc8b = 0x0;
    *(uint8_t*)0x7fff001fdc8a = 0x2;
    *(uint8_t*)0x7fff001fdc89 = 0x0;
    *(uint8_t*)0x7fff001fdc88 = 0x0;
    *(uint8_t*)0x7fff001fdc87 = 0x0;
    *(uint8_t*)0x7fff001fdc86 = 0x0;
    *(uint8_t*)0x7fff001fdc85 = 0x0;
    *(uint8_t*)0x7fff001fdc84 = 0x0;
    *(uint8_t*)0x7fff001fdc83 = 0x0;
    *(uint8_t*)0x7fff001fdc82 = 0x0;
    *(uint8_t*)0x7fff001fdc81 = 0x0;
    *(uint128_t*)0x7fff001fdc80 = 0x200000000000000000000;

    // 0x18023542b: movups xmmword ptr [rax + 0x20], xmm1
    *(uint8_t*)0x7fff001fdc9f = 0x0;
    *(uint8_t*)0x7fff001fdc9e = 0x0;
    *(uint8_t*)0x7fff001fdc9d = 0x0;
    *(uint8_t*)0x7fff001fdc9c = 0x0;
    *(uint8_t*)0x7fff001fdc9b = 0x0;
    *(uint8_t*)0x7fff001fdc9a = 0x0;
    *(uint8_t*)0x7fff001fdc99 = 0x0;
    *(uint8_t*)0x7fff001fdc98 = 0x0;
    *(uint8_t*)0x7fff001fdc97 = 0x0;
    *(uint8_t*)0x7fff001fdc96 = 0x0;
    *(uint8_t*)0x7fff001fdc95 = 0x0;
    *(uint8_t*)0x7fff001fdc94 = 0x0;
    *(uint8_t*)0x7fff001fdc93 = 0x0;
    *(uint8_t*)0x7fff001fdc92 = 0x0;
    *(uint8_t*)0x7fff001fdc91 = 0x0;
    *(uint128_t*)0x7fff001fdc90 = 0x2;

    // 0x180235433: movups xmmword ptr [rax + 0x30], xmm0
    *(uint8_t*)0x7fff001fdcaf = 0x0;
    *(uint8_t*)0x7fff001fdcae = 0x0;
    *(uint8_t*)0x7fff001fdcad = 0x0;
    *(uint8_t*)0x7fff001fdcac = 0x0;
    *(uint8_t*)0x7fff001fdcab = 0x0;
    *(uint8_t*)0x7fff001fdcaa = 0x0;
    *(uint8_t*)0x7fff001fdca9 = 0x0;
    *(uint8_t*)0x7fff001fdca8 = 0x0;
    *(uint8_t*)0x7fff001fdca7 = 0x0;
    *(uint8_t*)0x7fff001fdca6 = 0x0;
    *(uint8_t*)0x7fff001fdca5 = 0x0;
    *(uint8_t*)0x7fff001fdca4 = 0x0;
    *(uint8_t*)0x7fff001fdca3 = 0x0;
    *(uint8_t*)0x7fff001fdca2 = 0x0;
    *(uint8_t*)0x7fff001fdca1 = 0x0;
    *(uint128_t*)0x7fff001fdca0 = 0x0;

    // 0x18023543b: movups xmmword ptr [rax + 0x40], xmm1
    *(uint8_t*)0x7fff001fdcbf = 0x0;
    *(uint8_t*)0x7fff001fdcbe = 0x0;
    *(uint8_t*)0x7fff001fdcbd = 0x0;
    *(uint8_t*)0x7fff001fdcbc = 0x0;
    *(uint8_t*)0x7fff001fdcbb = 0x0;
    *(uint8_t*)0x7fff001fdcba = 0x0;
    *(uint8_t*)0x7fff001fdcb9 = 0x0;
    *(uint8_t*)0x7fff001fdcb8 = 0x0;
    *(uint8_t*)0x7fff001fdcb7 = 0x0;
    *(uint8_t*)0x7fff001fdcb6 = 0x0;
    *(uint8_t*)0x7fff001fdcb5 = 0x0;
    *(uint8_t*)0x7fff001fdcb4 = 0x0;
    *(uint8_t*)0x7fff001fdcb3 = 0x0;
    *(uint8_t*)0x7fff001fdcb2 = 0x0;
    *(uint8_t*)0x7fff001fdcb1 = 0x0;
    *(uint128_t*)0x7fff001fdcb0 = 0x0;

    // 0x180235443: movups xmmword ptr [rax + 0x50], xmm0
    *(uint8_t*)0x7fff001fdccf = 0x0;
    *(uint8_t*)0x7fff001fdcce = 0x0;
    *(uint8_t*)0x7fff001fdccd = 0x0;
    *(uint8_t*)0x7fff001fdccc = 0x0;
    *(uint8_t*)0x7fff001fdccb = 0x0;
    *(uint8_t*)0x7fff001fdcca = 0x0;
    *(uint8_t*)0x7fff001fdcc9 = 0x0;
    *(uint8_t*)0x7fff001fdcc8 = 0x2;
    *(uint8_t*)0x7fff001fdcc7 = 0x0;
    *(uint8_t*)0x7fff001fdcc6 = 0x0;
    *(uint8_t*)0x7fff001fdcc5 = 0x0;
    *(uint8_t*)0x7fff001fdcc4 = 0x0;
    *(uint8_t*)0x7fff001fdcc3 = 0x0;
    *(uint8_t*)0x7fff001fdcc2 = 0x0;
    *(uint8_t*)0x7fff001fdcc1 = 0x0;
    *(uint128_t*)0x7fff001fdcc0 = 0x20000000000000000;

    // 0x180235447: cmp dword ptr [r10 + 0x60], 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x180235450: mov qword ptr [rsp + 0xe0], rax
    *(uint8_t*)0x7fff001fd9f7 = 0x0;
    *(uint8_t*)0x7fff001fd9f6 = 0x0;
    *(uint8_t*)0x7fff001fd9f5 = 0x7f;
    *(uint8_t*)0x7fff001fd9f4 = 0xff;
    *(uint8_t*)0x7fff001fd9f3 = 0x0;
    *(uint8_t*)0x7fff001fd9f2 = 0x1f;
    *(uint8_t*)0x7fff001fd9f1 = 0xdc;
    *(uint64_t*)0x7fff001fd9f0 = v20457;

    // 0x18023547e: cmp rdx, rbp
    *(bytes<0>*)<sym> = t926;

    // 0x180235485: cmp rax, 1
    *(bytes<0>*)<sym> = t927;

    // 0x1802354a4: cmp r14, r8
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x1802354ab: cmp dword ptr [rbx + 0x104], 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x1802354b4: cmp qword ptr [rbx + 0x1c0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802354da: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180235538: mov qword ptr [rsp + 0xd8], rsi
    *(uint8_t*)0x7fff001fd9ef = 0x0;
    *(uint8_t*)0x7fff001fd9ee = 0x0;
    *(uint8_t*)0x7fff001fd9ed = 0x0;
    *(uint8_t*)0x7fff001fd9ec = 0x0;
    *(uint8_t*)0x7fff001fd9eb = 0x0;
    *(uint8_t*)0x7fff001fd9ea = 0x0;
    *(uint8_t*)0x7fff001fd9e9 = 0x0;
    *(uint64_t*)0x7fff001fd9e8 = v20563;

    // 0x180235540: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180235564: mov qword ptr [rsp + 0xd0], rsi
    *(uint8_t*)0x7fff001fd9e7 = 0x0;
    *(uint8_t*)0x7fff001fd9e6 = 0x0;
    *(uint8_t*)0x7fff001fd9e5 = 0x0;
    *(uint8_t*)0x7fff001fd9e4 = 0x0;
    *(uint8_t*)0x7fff001fd9e3 = 0x0;
    *(uint8_t*)0x7fff001fd9e2 = 0x0;
    *(uint8_t*)0x7fff001fd9e1 = 0x0;
    *(uint64_t*)0x7fff001fd9e0 = v20563;

    // 0x180235583: movaps xmmword ptr [rsp + 0x50], xmm0
    *(uint8_t*)0x7fff001fd96f = 0x0;
    *(uint8_t*)0x7fff001fd96e = 0x0;
    *(uint8_t*)0x7fff001fd96d = 0x0;
    *(uint8_t*)0x7fff001fd96c = 0x0;
    *(uint8_t*)0x7fff001fd96b = 0x0;
    *(uint8_t*)0x7fff001fd96a = 0x0;
    *(uint8_t*)0x7fff001fd969 = 0x0;
    *(uint8_t*)0x7fff001fd968 = 0x0;
    *(uint8_t*)0x7fff001fd967 = 0x0;
    *(uint8_t*)0x7fff001fd966 = 0x0;
    *(uint8_t*)0x7fff001fd965 = 0x0;
    *(uint8_t*)0x7fff001fd964 = 0x0;
    *(uint8_t*)0x7fff001fd963 = 0x0;
    *(uint8_t*)0x7fff001fd962 = 0x0;
    *(uint8_t*)0x7fff001fd961 = 0x0;
    *(uint128_t*)0x7fff001fd960 = 0x2;

    // 0x180280c40: cmp dword ptr [rcx], 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1802355a8: mov qword ptr [rsp + 0xe8], rax
    *(uint8_t*)0x7fff001fd9ff = 0x0;
    *(uint8_t*)0x7fff001fd9fe = 0x0;
    *(uint8_t*)0x7fff001fd9fd = 0x0;
    *(uint8_t*)0x7fff001fd9fc = 0x0;
    *(uint8_t*)0x7fff001fd9fb = 0x0;
    *(uint8_t*)0x7fff001fd9fa = 0x0;
    *(uint8_t*)0x7fff001fd9f9 = 0x0;
    *(uint64_t*)0x7fff001fd9f8 = v20662;

    // 0x1802355b5: movaps xmmword ptr [rsp + 0x60], xmm0
    *(uint8_t*)0x7fff001fd97f = 0x0;
    *(uint8_t*)0x7fff001fd97e = 0x0;
    *(uint8_t*)0x7fff001fd97d = 0x0;
    *(uint8_t*)0x7fff001fd97c = 0x0;
    *(uint8_t*)0x7fff001fd97b = 0x0;
    *(uint8_t*)0x7fff001fd97a = 0x0;
    *(uint8_t*)0x7fff001fd979 = 0x0;
    *(uint8_t*)0x7fff001fd978 = 0x0;
    *(uint128_t*)0x7fff001fd970 = 0x0;

    // 0x1802355ba: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xffffffff26400000;

    // 0x1802355bf: cmp r13, 0x253fffff
    *(bytes<0>*)<sym> = 0xffffffffdac00001;

    // 0x1802355c8: cmp dword ptr [rbx + 0x3cc], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802355da: cmp qword ptr [rbx + 0x1c0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802355f8: cmp qword ptr [rbx + 0x3a0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180235608: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fd957 = 0x0;
    *(uint8_t*)0x7fff001fd956 = 0x0;
    *(uint8_t*)0x7fff001fd955 = 0x0;
    *(uint8_t*)0x7fff001fd954 = 0x0;
    *(uint8_t*)0x7fff001fd953 = 0x0;
    *(uint8_t*)0x7fff001fd952 = 0x2;
    *(uint8_t*)0x7fff001fd951 = 0x0;
    *(uint64_t*)0x7fff001fd950 = v20756;

    // 0x180235619: mov dword ptr [rsp + 0x38], ecx
    *(uint8_t*)0x7fff001fd94b = 0x0;
    *(uint8_t*)0x7fff001fd94a = 0x0;
    *(uint8_t*)0x7fff001fd949 = 0x0;
    *(uint8_t*)0x7fff001fd948 = 0x0;
    *(uint32_t*)0x7fff001fd948 = 0x0;

    // 0x180235624: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fd947 = t928;
    *(uint8_t*)0x7fff001fd946 = t929;
    *(uint8_t*)0x7fff001fd945 = t930;
    *(uint8_t*)0x7fff001fd944 = t931;
    *(uint8_t*)0x7fff001fd943 = t932;
    *(uint8_t*)0x7fff001fd942 = t933;
    *(uint8_t*)0x7fff001fd941 = t934;
    *(uint64_t*)0x7fff001fd940 = v20143;

    // 0x180235629: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fd93f = 0x0;
    *(uint8_t*)0x7fff001fd93e = 0x0;
    *(uint8_t*)0x7fff001fd93d = 0x0;
    *(uint8_t*)0x7fff001fd93c = 0x0;
    *(uint8_t*)0x7fff001fd93b = 0x0;
    *(uint8_t*)0x7fff001fd93a = 0x0;
    *(uint8_t*)0x7fff001fd939 = 0x0;
    *(uint64_t*)0x7fff001fd938 = v20787;

    // 0x180235636: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fd937 = 0x0;
    *(uint8_t*)0x7fff001fd936 = 0x0;
    *(uint8_t*)0x7fff001fd935 = 0x0;
    *(uint8_t*)0x7fff001fd934 = 0x0;
    *(uint8_t*)0x7fff001fd933 = 0x0;
    *(uint8_t*)0x7fff001fd932 = 0x0;
    *(uint8_t*)0x7fff001fd931 = 0x0;
    *(uint64_t*)0x7fff001fd930 = v20820;

    // 0x180234c50: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fd917 = 0x0;
    *(uint8_t*)0x7fff001fd916 = 0x0;
    *(uint8_t*)0x7fff001fd915 = 0x7f;
    *(uint8_t*)0x7fff001fd914 = 0xff;
    *(uint8_t*)0x7fff001fd913 = 0x0;
    *(uint8_t*)0x7fff001fd912 = 0x1f;
    *(uint8_t*)0x7fff001fd911 = 0xdb;
    *(uint64_t*)0x7fff001fd910 = v20166;

    // 0x180234c55: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fd91f = 0x0;
    *(uint8_t*)0x7fff001fd91e = 0x0;
    *(uint8_t*)0x7fff001fd91d = 0x0;
    *(uint8_t*)0x7fff001fd91c = 0x0;
    *(uint8_t*)0x7fff001fd91b = 0x0;
    *(uint8_t*)0x7fff001fd91a = 0x0;
    *(uint8_t*)0x7fff001fd919 = 0x0;
    *(uint64_t*)0x7fff001fd918 = v20563;

    // 0x180234c5a: mov dword ptr [rsp + 0x18], r8d
    *(uint8_t*)0x7fff001fd923 = 0x0;
    *(uint8_t*)0x7fff001fd922 = 0x0;
    *(uint8_t*)0x7fff001fd921 = 0x0;
    *(uint8_t*)0x7fff001fd920 = 0x0;
    *(uint32_t*)0x7fff001fd920 = 0x0;

    // 0x180234c5f: push rdi
    *(uint64_t*)0x7fff001fd900 = v20145;

    // 0x180234c60: push r12
    *(uint8_t*)0x7fff001fd8ff = 0x0;
    *(uint8_t*)0x7fff001fd8fe = 0x0;
    *(uint8_t*)0x7fff001fd8fd = 0x0;
    *(uint8_t*)0x7fff001fd8fc = 0x0;
    *(uint8_t*)0x7fff001fd8fb = 0x0;
    *(uint8_t*)0x7fff001fd8fa = 0x0;
    *(uint8_t*)0x7fff001fd8f9 = 0x0;
    *(uint64_t*)0x7fff001fd8f8 = v20550;

    // 0x180234c62: push r13
    *(uint8_t*)0x7fff001fd8f7 = 0x0;
    *(uint8_t*)0x7fff001fd8f6 = 0x0;
    *(uint8_t*)0x7fff001fd8f5 = 0x0;
    *(uint8_t*)0x7fff001fd8f4 = 0x0;
    *(uint8_t*)0x7fff001fd8f3 = 0x0;
    *(uint8_t*)0x7fff001fd8f2 = 0x0;
    *(uint8_t*)0x7fff001fd8f1 = 0x0;
    *(uint64_t*)0x7fff001fd8f0 = v20744;

    // 0x180234c64: push r14
    *(uint64_t*)0x7fff001fd8e8 = v20516;

    // 0x180234c66: push r15
    *(uint8_t*)0x7fff001fd8e7 = t919;
    *(uint8_t*)0x7fff001fd8e6 = t920;
    *(uint8_t*)0x7fff001fd8e5 = t921;
    *(uint8_t*)0x7fff001fd8e4 = t922;
    *(uint8_t*)0x7fff001fd8e3 = t923;
    *(uint8_t*)0x7fff001fd8e2 = t924;
    *(uint8_t*)0x7fff001fd8e1 = t925;
    *(uint64_t*)0x7fff001fd8e0 = v19984;

    // 0x180234c8a: cmp r11, rdi
    *(bytes<0>*)<sym> = t935;

    // 0x180234c97: cmp rax, r10
    *(bytes<0>*)<sym> = t936;

    // 0x180234cb9: test rax, rax
    *(bytes<0>*)<sym> = v20989;

    // 0x180234cc0: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x180234cc7: cmp r11d, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234ccd: cmp dword ptr [rsp + 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234d09: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234d12: cmp edx, 2
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180234d39: cmp r11d, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234d52: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234d58: cmp edx, 2
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180234d88: cmp r9d, 7
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x180280c1d: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180280c2f: cmp edx, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234dc3: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint128_t*)0x7fff001fd8c0 = 0x2;

    // 0x180234dce: call 0x180280c40
    *(uint64_t*)0x7fff001fd898 = 0x180234dd3;

    // 0x180280c40: cmp dword ptr [rcx], 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234dd3: cmp dword ptr [r12], 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x180234def: cmp dword ptr [rsp + 0xa8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180234e1e: cmp dword ptr [rsp + 0x80], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180235643: cmp rax, -0x78
    *(bytes<0>*)<sym> = 0x52f1;

    // 0x18023564d: cmp qword ptr [rbx + 0x3a0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180235657: inc dword ptr [rdi + 0x3c]
    *(uint32_t*)0x7fff001fddfc = 0x1;

    // 0x180235670: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffffffff0895;

    // 0x180235685: cmp r8, r15
    *(bytes<0>*)<sym> = 0xffffffffffffad87;

    // 0x180235692: cmp qword ptr [rbx + 0x3a0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802356c0: movups xmmword ptr [rdi], xmm1
    *(uint8_t*)0x7fff001fddcf = 0x0;
    *(uint8_t*)0x7fff001fddce = 0x0;
    *(uint8_t*)0x7fff001fddcd = 0x0;
    *(uint8_t*)0x7fff001fddcc = 0x0;
    *(uint8_t*)0x7fff001fddcb = 0x0;
    *(uint8_t*)0x7fff001fddca = 0x0;
    *(uint8_t*)0x7fff001fddc9 = 0x0;
    *(uint8_t*)0x7fff001fddc8 = 0x0;
    *(uint8_t*)0x7fff001fddc7 = 0x0;
    *(uint8_t*)0x7fff001fddc6 = 0x0;
    *(uint8_t*)0x7fff001fddc5 = 0x0;
    *(uint8_t*)0x7fff001fddc4 = 0x0;
    *(uint8_t*)0x7fff001fddc3 = 0x0;
    *(uint8_t*)0x7fff001fddc2 = 0x0;
    *(uint8_t*)0x7fff001fddc1 = 0x0;
    *(uint128_t*)0x7fff001fddc0 = 0x0;

    // 0x1802356c3: movups xmmword ptr [rdi + 0x10], xmm1
    *(uint8_t*)0x7fff001fdddf = 0x0;
    *(uint8_t*)0x7fff001fddde = 0x0;
    *(uint8_t*)0x7fff001fdddd = 0x0;
    *(uint8_t*)0x7fff001fdddc = 0x0;
    *(uint8_t*)0x7fff001fdddb = 0x0;
    *(uint8_t*)0x7fff001fddda = 0x0;
    *(uint8_t*)0x7fff001fddd9 = 0x0;
    *(uint8_t*)0x7fff001fddd8 = 0x0;
    *(uint8_t*)0x7fff001fddd7 = 0x0;
    *(uint8_t*)0x7fff001fddd6 = 0x0;
    *(uint8_t*)0x7fff001fddd5 = 0x0;
    *(uint8_t*)0x7fff001fddd4 = 0x0;
    *(uint8_t*)0x7fff001fddd3 = 0x0;
    *(uint8_t*)0x7fff001fddd2 = 0x0;
    *(uint8_t*)0x7fff001fddd1 = 0x0;
    *(uint128_t*)0x7fff001fddd0 = 0x0;

    // 0x1802356c7: movups xmmword ptr [rdi + 0x20], xmm1
    *(uint8_t*)0x7fff001fddef = 0x0;
    *(uint8_t*)0x7fff001fddee = 0x0;
    *(uint8_t*)0x7fff001fdded = 0x0;
    *(uint8_t*)0x7fff001fddec = 0x0;
    *(uint8_t*)0x7fff001fddeb = 0x0;
    *(uint8_t*)0x7fff001fddea = 0x0;
    *(uint8_t*)0x7fff001fdde9 = 0x0;
    *(uint8_t*)0x7fff001fdde8 = 0x0;
    *(uint8_t*)0x7fff001fdde7 = 0x0;
    *(uint8_t*)0x7fff001fdde6 = 0x0;
    *(uint8_t*)0x7fff001fdde5 = 0x0;
    *(uint8_t*)0x7fff001fdde4 = 0x0;
    *(uint8_t*)0x7fff001fdde3 = 0x0;
    *(uint8_t*)0x7fff001fdde2 = 0x0;
    *(uint8_t*)0x7fff001fdde1 = 0x0;
    *(uint128_t*)0x7fff001fdde0 = 0x0;

    // 0x1802356cb: movups xmmword ptr [rdi + 0x30], xmm1
    *(uint8_t*)0x7fff001fddff = 0x0;
    *(uint8_t*)0x7fff001fddfe = 0x0;
    *(uint8_t*)0x7fff001fddfd = 0x0;
    *(uint8_t*)0x7fff001fddfc = 0x0;
    *(uint8_t*)0x7fff001fddfb = 0x0;
    *(uint8_t*)0x7fff001fddfa = 0x0;
    *(uint8_t*)0x7fff001fddf9 = 0x0;
    *(uint8_t*)0x7fff001fddf8 = 0x0;
    *(uint8_t*)0x7fff001fddf7 = 0x0;
    *(uint8_t*)0x7fff001fddf6 = 0x0;
    *(uint8_t*)0x7fff001fddf5 = 0x0;
    *(uint8_t*)0x7fff001fddf4 = 0x0;
    *(uint8_t*)0x7fff001fddf3 = 0x0;
    *(uint8_t*)0x7fff001fddf2 = 0x0;
    *(uint8_t*)0x7fff001fddf1 = 0x0;
    *(uint128_t*)0x7fff001fddf0 = 0x0;

    // 0x1802356cf: mov qword ptr [rdi + 0x40], rax
    *(uint8_t*)0x7fff001fde07 = 0x0;
    *(uint8_t*)0x7fff001fde06 = 0x0;
    *(uint8_t*)0x7fff001fde05 = 0x0;
    *(uint8_t*)0x7fff001fde04 = 0x0;
    *(uint8_t*)0x7fff001fde03 = 0x0;
    *(uint8_t*)0x7fff001fde02 = 0x0;
    *(uint8_t*)0x7fff001fde01 = 0x0;
    *(uint64_t*)0x7fff001fde00 = v21607;

    // 0x1802356d3: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180235707: movsd qword ptr [rsp + 0x60], xmm0
    *(uint8_t*)0x7fff001fd977 = 0x0;
    *(uint8_t*)0x7fff001fd976 = 0x0;
    *(uint8_t*)0x7fff001fd975 = 0x0;
    *(uint8_t*)0x7fff001fd974 = 0x0;
    *(uint8_t*)0x7fff001fd973 = 0x0;
    *(uint8_t*)0x7fff001fd972 = 0x0;
    *(uint8_t*)0x7fff001fd971 = 0x0;
    *(uint64_t*)0x7fff001fd970 = 0x0;

    // 0x18023570d: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180235721: call 0x180229d9c
    *(uint8_t*)0x7fff001fd90f = 0x0;
    *(uint8_t*)0x7fff001fd90e = 0x0;
    *(uint8_t*)0x7fff001fd90d = 0x0;
    *(uint8_t*)0x7fff001fd90c = 0x1;
    *(uint8_t*)0x7fff001fd90b = 0x80;
    *(uint8_t*)0x7fff001fd90a = 0x23;
    *(uint8_t*)0x7fff001fd909 = 0x57;
    *(uint64_t*)0x7fff001fd908 = 0x180235726;

    // 0x1803a7732: call 0x180390136
    *(uint64_t*)0x7fff001fd740 = 0x1803a7737;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fd750 = v21511;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fd738 = v21722;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fd758 = v21809;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fd760 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fd770 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fd780 = v21556;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fd730 = v21823;

    // 0x180390248: push rbx
    *(uint64_t*)0x7fff001fd728 = v21481;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fd798 = v21934;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fd7a0 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001fd7b0 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fd7c0 = v21745;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001fd7c8 = v21548;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001fd7d0 = v21305;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint64_t*)0x7fff001fd7e8 = v21516;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001fd7f0 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint64_t*)0x7fff001fd800 = v21502;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fd738 = v21950;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fd808 = v22098;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fd810 = v21281;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint64_t*)0x7fff001fd838 = v21947;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fd840 = v21508;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint64_t*)0x7fff001fd868 = v21455;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fd870 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint64_t*)0x7fff001fd880 = v21614;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fd8b8 = v22111;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fd8c7 = t928;
    *(uint8_t*)0x7fff001fd8c6 = t929;
    *(uint8_t*)0x7fff001fd8c5 = t930;
    *(uint8_t*)0x7fff001fd8c4 = t931;
    *(uint8_t*)0x7fff001fd8c3 = t932;
    *(uint8_t*)0x7fff001fd8c2 = t933;
    *(uint8_t*)0x7fff001fd8c1 = t934;
    *(uint64_t*)0x7fff001fd8c0 = v20143;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fd8d8 = v21266;

    // 0x1803a7741: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fd748 = v22377;

    // 0x1801da6ad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fd748 = v22410;

    // 0x1801da6be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fd8e0 = v22431;

    // 0x1812d79f7: push rbp
    *(uint8_t*)0x7fff001fd737 = t928;
    *(uint8_t*)0x7fff001fd736 = t929;
    *(uint8_t*)0x7fff001fd735 = t930;
    *(uint8_t*)0x7fff001fd734 = t931;
    *(uint8_t*)0x7fff001fd733 = t932;
    *(uint8_t*)0x7fff001fd732 = t933;
    *(uint8_t*)0x7fff001fd731 = t934;
    *(uint64_t*)0x7fff001fd730 = v20143;

    // 0x1812d7a0f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fd6e0 = v22494;

    // 0x1812d7a27: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf24ce198364dd84c;

    // 0x1812d7a31: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fd6f8 = v22526;

    // 0x1812d7a7c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fd728 = v22595;

    // 0x1812d7ba9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe6f8f19651477460;

    // 0x1812d7bc6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fd720 = v22591;

    // 0x1812d7bca: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc3879ca8c309a22;

    // 0x1812d7c7d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fd6e8 = v23196;

    // 0x1812d7cbe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fd708 = v23071;

    // 0x1812d7cc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fd710 = v23288;

    // 0x1812d7ccd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fd6f0 = v23301;

    // 0x1812d7cdc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fd700 = v23316;

    // 0x1812d7ce8: mov qword ptr [r13 + rax], rcx
    *(uint64_t*)0x7fff001fd6d8 = v23331;

    // 0x1812d7d07: cmp r11, rax
    *(bytes<0>*)<sym> = 0x776e0c3b03ca8852;

    // 0x1812d7de2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fd718 = v22492;

    // 0x1812d7e26: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fd728 = v23714;

    // 0x1812d7e6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbdeb8bab099ef40e;

    // 0x1812d7f1d: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fd748 = v24033;

    // 0x1812d7f20: mov qword ptr [r8 + 0x78], rax
    *(uint64_t*)0x7fff001fd7c0 = v23871;

    // 0x1812d7f24: mov qword ptr [r8 + 0x80], r10
    *(uint64_t*)0x7fff001fd7c8 = v23893;

    // 0x1812d7f5e: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fd8b8 = v24121;

    // 0x1812d7fa3: mov qword ptr [r8 + 0x198], rsi
    *(uint64_t*)0x7fff001fd8e0 = v24190;

    // 0x1812d7fff: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fd8ef = 0x0;
    *(uint8_t*)0x7fff001fd8ee = 0x0;
    *(uint8_t*)0x7fff001fd8ed = 0x0;
    *(uint8_t*)0x7fff001fd8ec = 0x1;
    *(uint8_t*)0x7fff001fd8eb = 0x80;
    *(uint8_t*)0x7fff001fd8ea = 0x3a;
    *(uint8_t*)0x7fff001fd8e9 = 0xe6;
    *(uint64_t*)0x7fff001fd8e8 = v24305;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v24415;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fd747 = 0x0;
    *(uint8_t*)0x7fff001fd746 = 0x0;
    *(uint8_t*)0x7fff001fd745 = 0x7f;
    *(uint8_t*)0x7fff001fd744 = 0xff;
    *(uint8_t*)0x7fff001fd743 = 0x0;
    *(uint8_t*)0x7fff001fd742 = 0x1f;
    *(uint8_t*)0x7fff001fd741 = 0xdd;
    *(uint128_t*)0x7fff001fd738 = 0x7fff001fddc09e9bde3170be6d54;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;
    *(bytes<0>*)<sym> = 0xffffffffffffff60;
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t937;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fd8b7 = v22333;
    *(uint8_t*)0x7fff001fd8b6 = v22334;
    *(uint8_t*)0x7fff001fd8b5 = v22335;
    *(uint8_t*)0x7fff001fd8b4 = v22336;
    *(uint8_t*)0x7fff001fd8b3 = v22337;
    *(uint8_t*)0x7fff001fd8b2 = v22338;
    *(uint8_t*)0x7fff001fd8b1 = v22339;
    *(uint8_t*)0x7fff001fd8b0 = v22340;
    *(uint8_t*)0x7fff001fd8af = v24130;
    *(uint8_t*)0x7fff001fd8ae = v24131;
    *(uint8_t*)0x7fff001fd8ad = v24132;
    *(uint8_t*)0x7fff001fd8ac = v24133;
    *(uint8_t*)0x7fff001fd8ab = v24134;
    *(uint8_t*)0x7fff001fd8aa = v24135;
    *(uint8_t*)0x7fff001fd8a9 = v24136;
    *(uint128_t*)0x7fff001fd8a8 = v25322;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x180860660: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fd738 = v25460;

    // 0x180860671: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fd8d0 = v25481;

    // 0x1812d79f7: push rbp
    *(uint8_t*)0x7fff001fd727 = t938;
    *(uint8_t*)0x7fff001fd726 = t939;
    *(uint8_t*)0x7fff001fd725 = t940;
    *(uint8_t*)0x7fff001fd724 = t941;
    *(uint8_t*)0x7fff001fd723 = t942;
    *(uint8_t*)0x7fff001fd722 = t943;
    *(uint8_t*)0x7fff001fd721 = t944;
    *(uint64_t*)0x7fff001fd720 = v24411;

    // 0x1812d7a0f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fd6d7 = 0x0;
    *(uint8_t*)0x7fff001fd6d6 = 0x0;
    *(uint8_t*)0x7fff001fd6d5 = 0x7f;
    *(uint8_t*)0x7fff001fd6d4 = 0xff;
    *(uint8_t*)0x7fff001fd6d3 = 0x0;
    *(uint8_t*)0x7fff001fd6d2 = 0x1f;
    *(uint8_t*)0x7fff001fd6d1 = 0xd9;
    *(uint64_t*)0x7fff001fd6d0 = v25544;

    // 0x1812d7a27: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x315449611359914;

    // 0x1812d7a31: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fd6e8 = v25576;

    // 0x1812d7a7c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fd718 = v25645;

    // 0x1812d7ba9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe6f8f19651477460;

    // 0x1812d7bc6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fd710 = v25641;

    // 0x1812d7bca: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1d00dcc867185aea;

    // 0x1812d7c7d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fd6d8 = v26246;

    // 0x1812d7cbe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fd6f8 = v26121;

    // 0x1812d7cc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fd700 = v26338;

    // 0x1812d7ccd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fd6e0 = v26351;

    // 0x1812d7cdc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fd6f0 = v26366;

    // 0x1812d7ce8: mov qword ptr [r13 + rax], rcx
    *(uint8_t*)0x7fff001fd907 = 0x0;
    *(uint8_t*)0x7fff001fd906 = 0x0;
    *(uint8_t*)0x7fff001fd905 = 0x0;
    *(uint8_t*)0x7fff001fd904 = 0x0;
    *(uint8_t*)0x7fff001fd903 = 0xe;
    *(uint8_t*)0x7fff001fd902 = 0xac;
    *(uint8_t*)0x7fff001fd901 = 0x9d;
    *(uint64_t*)0x7fff001fd900 = v26381;

    // 0x1812d7d07: cmp r11, rax
    *(bytes<0>*)<sym> = 0x776e0c3b03ca8852;

    // 0x1812d7de2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fd708 = v25542;

    // 0x1812d7e26: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fd71f = 0x0;
    *(uint8_t*)0x7fff001fd71e = 0x0;
    *(uint8_t*)0x7fff001fd71d = 0x0;
    *(uint8_t*)0x7fff001fd71c = 0x0;
    *(uint8_t*)0x7fff001fd71b = 0x0;
    *(uint8_t*)0x7fff001fd71a = 0x0;
    *(uint8_t*)0x7fff001fd719 = 0x0;
    *(uint64_t*)0x7fff001fd718 = v26764;

    // 0x1812d7e6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbdeb8bab099ef40e;

    // 0x1812d7f1d: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fd73f = 0xea;
    *(uint8_t*)0x7fff001fd73e = 0x15;
    *(uint8_t*)0x7fff001fd73d = 0xeb;
    *(uint8_t*)0x7fff001fd73c = 0x45;
    *(uint8_t*)0x7fff001fd73b = 0x70;
    *(uint8_t*)0x7fff001fd73a = 0x57;
    *(uint8_t*)0x7fff001fd739 = 0xc0;
    *(uint64_t*)0x7fff001fd738 = v27083;

    // 0x1812d7f20: mov qword ptr [r8 + 0x78], rax
    *(uint64_t*)0x7fff001fd7b0 = v26921;

    // 0x1812d7f24: mov qword ptr [r8 + 0x80], r10
    *(uint64_t*)0x7fff001fd7b8 = v26943;

    // 0x1812d7f5e: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fd8a8 = v27171;

    // 0x1812d7fa3: mov qword ptr [r8 + 0x198], rsi
    *(uint64_t*)0x7fff001fd8d0 = v27240;

    // 0x1812d7fff: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fd8d8 = v27355;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v27465;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fd8df = 0x0;
    *(uint8_t*)0x7fff001fd8de = 0x0;
    *(uint8_t*)0x7fff001fd8dd = 0x0;
    *(uint8_t*)0x7fff001fd8dc = 0x0;
    *(uint8_t*)0x7fff001fd8db = 0x0;
    *(uint8_t*)0x7fff001fd8da = 0x0;
    *(uint8_t*)0x7fff001fd8d9 = 0x0;
    *(uint128_t*)0x7fff001fd8d8 = 0x100000000000000008;
    *(uint8_t*)0x7fff001fd8d7 = 0x0;
    *(uint8_t*)0x7fff001fd8d6 = 0x0;
    *(uint8_t*)0x7fff001fd8d5 = 0x0;
    *(uint8_t*)0x7fff001fd8d4 = 0x0;
    *(uint8_t*)0x7fff001fd8d3 = 0x0;
    *(uint8_t*)0x7fff001fd8d2 = 0x0;
    *(uint8_t*)0x7fff001fd8d1 = 0x0;
    *(uint8_t*)0x7fff001fd8cf = 0x0;
    *(uint8_t*)0x7fff001fd8ce = 0x0;
    *(uint8_t*)0x7fff001fd8cd = 0x0;
    *(uint8_t*)0x7fff001fd8cc = 0x0;
    *(uint8_t*)0x7fff001fd8cb = 0x0;
    *(uint8_t*)0x7fff001fd8ca = 0x0;
    *(uint8_t*)0x7fff001fd8c9 = 0x0;
    *(uint128_t*)0x7fff001fd8c8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t945;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fd8c7 = v25326;
    *(uint8_t*)0x7fff001fd8c6 = v25327;
    *(uint8_t*)0x7fff001fd8c5 = v25328;
    *(uint8_t*)0x7fff001fd8c4 = v25329;
    *(uint8_t*)0x7fff001fd8c3 = v25330;
    *(uint8_t*)0x7fff001fd8c2 = v25331;
    *(uint8_t*)0x7fff001fd8c1 = v25332;
    *(uint8_t*)0x7fff001fd8bf = v27180;
    *(uint8_t*)0x7fff001fd8be = v27181;
    *(uint8_t*)0x7fff001fd8bd = v27182;
    *(uint8_t*)0x7fff001fd8bc = v27183;
    *(uint8_t*)0x7fff001fd8bb = v27184;
    *(uint8_t*)0x7fff001fd8ba = v27185;
    *(uint8_t*)0x7fff001fd8b9 = v27186;
    *(uint128_t*)0x7fff001fd8b8 = v27551;
    *(uint8_t*)0x7fff001fd8b7 = 0x0;
    *(uint8_t*)0x7fff001fd8b6 = 0x0;
    *(uint8_t*)0x7fff001fd8b5 = 0x0;
    *(uint8_t*)0x7fff001fd8b4 = 0x0;
    *(uint8_t*)0x7fff001fd8b3 = 0x0;
    *(uint8_t*)0x7fff001fd8b2 = 0x0;
    *(uint8_t*)0x7fff001fd8b1 = 0x0;
    *(uint8_t*)0x7fff001fd8b0 = 0x0;
    *(uint8_t*)0x7fff001fd8af = 0x0;
    *(uint8_t*)0x7fff001fd8ae = 0x0;
    *(uint8_t*)0x7fff001fd8ad = 0x0;
    *(uint8_t*)0x7fff001fd8ac = 0x0;
    *(uint8_t*)0x7fff001fd8ab = 0x0;
    *(uint8_t*)0x7fff001fd8aa = 0x0;
    *(uint8_t*)0x7fff001fd8a9 = 0x0;
    *(uint128_t*)0x7fff001fd8a8 = 0x0;
    *(uint8_t*)0x7fff001fd8a7 = 0x0;
    *(uint8_t*)0x7fff001fd8a6 = 0x0;
    *(uint8_t*)0x7fff001fd8a5 = 0x0;
    *(uint8_t*)0x7fff001fd8a4 = 0x0;
    *(uint8_t*)0x7fff001fd8a3 = 0x0;
    *(uint8_t*)0x7fff001fd8a2 = 0x0;
    *(uint8_t*)0x7fff001fd8a1 = 0x0;
    *(uint8_t*)0x7fff001fd8a0 = 0x0;
    *(uint8_t*)0x7fff001fd89f = 0x0;
    *(uint8_t*)0x7fff001fd89e = 0x0;
    *(uint8_t*)0x7fff001fd89d = 0x0;
    *(uint8_t*)0x7fff001fd89c = 0x0;
    *(uint8_t*)0x7fff001fd89b = 0x0;
    *(uint8_t*)0x7fff001fd89a = 0x0;
    *(uint8_t*)0x7fff001fd899 = 0x0;
    *(uint128_t*)0x7fff001fd898 = 0x0;
    *(uint8_t*)0x7fff001fd897 = 0x0;
    *(uint8_t*)0x7fff001fd896 = 0x0;
    *(uint8_t*)0x7fff001fd895 = 0x0;
    *(uint8_t*)0x7fff001fd894 = 0x0;
    *(uint8_t*)0x7fff001fd893 = 0x0;
    *(uint8_t*)0x7fff001fd892 = 0x0;
    *(uint8_t*)0x7fff001fd891 = 0x0;
    *(uint8_t*)0x7fff001fd890 = 0x0;
    *(uint8_t*)0x7fff001fd88f = 0x0;
    *(uint8_t*)0x7fff001fd88e = 0x0;
    *(uint8_t*)0x7fff001fd88d = 0x0;
    *(uint8_t*)0x7fff001fd88c = 0x0;
    *(uint8_t*)0x7fff001fd88b = 0x0;
    *(uint8_t*)0x7fff001fd88a = 0x0;
    *(uint8_t*)0x7fff001fd889 = 0x0;
    *(uint128_t*)0x7fff001fd888 = 0x0;
    *(uint8_t*)0x7fff001fd887 = 0x0;
    *(uint8_t*)0x7fff001fd886 = 0x0;
    *(uint8_t*)0x7fff001fd885 = 0x0;
    *(uint8_t*)0x7fff001fd884 = 0x0;
    *(uint8_t*)0x7fff001fd883 = 0x0;
    *(uint8_t*)0x7fff001fd882 = 0x0;
    *(uint8_t*)0x7fff001fd881 = 0x0;
    *(uint8_t*)0x7fff001fd87f = 0x0;
    *(uint8_t*)0x7fff001fd87e = 0x0;
    *(uint8_t*)0x7fff001fd87d = 0x0;
    *(uint8_t*)0x7fff001fd87c = 0x0;
    *(uint8_t*)0x7fff001fd87b = 0x0;
    *(uint8_t*)0x7fff001fd87a = 0x0;
    *(uint8_t*)0x7fff001fd879 = 0x0;
    *(uint128_t*)0x7fff001fd878 = 0x10000000000000000;
    *(uint8_t*)0x7fff001fd877 = 0x0;
    *(uint8_t*)0x7fff001fd876 = 0x0;
    *(uint8_t*)0x7fff001fd875 = 0x0;
    *(uint8_t*)0x7fff001fd874 = 0x0;
    *(uint8_t*)0x7fff001fd873 = 0x0;
    *(uint8_t*)0x7fff001fd872 = 0x0;
    *(uint8_t*)0x7fff001fd871 = 0x0;
    *(uint8_t*)0x7fff001fd86f = 0x0;
    *(uint8_t*)0x7fff001fd86e = 0x0;
    *(uint8_t*)0x7fff001fd86d = 0x0;
    *(uint8_t*)0x7fff001fd86c = 0x0;
    *(uint8_t*)0x7fff001fd86b = 0x0;
    *(uint8_t*)0x7fff001fd86a = 0x0;
    *(uint8_t*)0x7fff001fd869 = 0x0;
    *(uint128_t*)0x7fff001fd868 = 0x0;
    *(uint8_t*)0x7fff001fd867 = 0x0;
    *(uint8_t*)0x7fff001fd866 = 0x0;
    *(uint8_t*)0x7fff001fd865 = 0x0;
    *(uint8_t*)0x7fff001fd864 = 0x0;
    *(uint8_t*)0x7fff001fd863 = 0x0;
    *(uint8_t*)0x7fff001fd862 = 0x0;
    *(uint8_t*)0x7fff001fd861 = 0x0;
    *(uint8_t*)0x7fff001fd860 = 0x0;
    *(uint8_t*)0x7fff001fd85f = 0x0;
    *(uint8_t*)0x7fff001fd85e = 0x0;
    *(uint8_t*)0x7fff001fd85d = 0x0;
    *(uint8_t*)0x7fff001fd85c = 0x0;
    *(uint8_t*)0x7fff001fd85b = 0x0;
    *(uint8_t*)0x7fff001fd85a = 0x0;
    *(uint8_t*)0x7fff001fd859 = 0x0;
    *(uint128_t*)0x7fff001fd858 = 0x0;
    *(uint8_t*)0x7fff001fd857 = 0x0;
    *(uint8_t*)0x7fff001fd856 = 0x0;
    *(uint8_t*)0x7fff001fd855 = 0x0;
    *(uint8_t*)0x7fff001fd854 = 0x0;
    *(uint8_t*)0x7fff001fd853 = 0x0;
    *(uint8_t*)0x7fff001fd852 = 0x0;
    *(uint8_t*)0x7fff001fd851 = 0x0;
    *(uint8_t*)0x7fff001fd850 = 0x0;
    *(uint8_t*)0x7fff001fd84f = 0x0;
    *(uint8_t*)0x7fff001fd84e = 0x0;
    *(uint8_t*)0x7fff001fd84d = 0x0;
    *(uint8_t*)0x7fff001fd84c = 0x0;
    *(uint8_t*)0x7fff001fd84b = 0x0;
    *(uint8_t*)0x7fff001fd84a = 0x0;
    *(uint8_t*)0x7fff001fd849 = 0x0;
    *(uint128_t*)0x7fff001fd848 = 0x0;
    *(uint8_t*)0x7fff001fd847 = 0x0;
    *(uint8_t*)0x7fff001fd846 = 0x0;
    *(uint8_t*)0x7fff001fd845 = 0x0;
    *(uint8_t*)0x7fff001fd844 = 0x0;
    *(uint8_t*)0x7fff001fd843 = 0x0;
    *(uint8_t*)0x7fff001fd842 = 0x0;
    *(uint8_t*)0x7fff001fd841 = 0x0;
    *(uint8_t*)0x7fff001fd83f = 0x0;
    *(uint8_t*)0x7fff001fd83e = 0x0;
    *(uint8_t*)0x7fff001fd83d = 0x7f;
    *(uint8_t*)0x7fff001fd83c = 0xff;
    *(uint8_t*)0x7fff001fd83b = 0x0;
    *(uint8_t*)0x7fff001fd83a = 0x1f;
    *(uint8_t*)0x7fff001fd839 = 0xdb;
    *(uint128_t*)0x7fff001fd838 = 0x7fff001fdb00;
    *(uint8_t*)0x7fff001fd837 = 0x0;
    *(uint8_t*)0x7fff001fd836 = 0x0;
    *(uint8_t*)0x7fff001fd835 = 0x0;
    *(uint8_t*)0x7fff001fd834 = 0x0;
    *(uint8_t*)0x7fff001fd833 = 0x0;
    *(uint8_t*)0x7fff001fd832 = 0x0;
    *(uint8_t*)0x7fff001fd831 = 0x0;
    *(uint8_t*)0x7fff001fd830 = 0x0;
    *(uint8_t*)0x7fff001fd82f = 0x0;
    *(uint8_t*)0x7fff001fd82e = 0x0;
    *(uint8_t*)0x7fff001fd82d = 0x0;
    *(uint8_t*)0x7fff001fd82c = 0x0;
    *(uint8_t*)0x7fff001fd82b = 0x0;
    *(uint8_t*)0x7fff001fd82a = 0x0;
    *(uint8_t*)0x7fff001fd829 = 0x0;
    *(uint128_t*)0x7fff001fd828 = 0x0;
    *(uint8_t*)0x7fff001fd827 = 0x0;
    *(uint8_t*)0x7fff001fd826 = 0x0;
    *(uint8_t*)0x7fff001fd825 = 0x0;
    *(uint8_t*)0x7fff001fd824 = 0x0;
    *(uint8_t*)0x7fff001fd823 = 0x0;
    *(uint8_t*)0x7fff001fd822 = 0x0;
    *(uint8_t*)0x7fff001fd821 = 0x0;
    *(uint8_t*)0x7fff001fd820 = 0x0;
    *(uint8_t*)0x7fff001fd81f = 0x0;
    *(uint8_t*)0x7fff001fd81e = 0x0;
    *(uint8_t*)0x7fff001fd81d = 0x0;
    *(uint8_t*)0x7fff001fd81c = 0x0;
    *(uint8_t*)0x7fff001fd81b = 0x0;
    *(uint8_t*)0x7fff001fd81a = 0x0;
    *(uint8_t*)0x7fff001fd819 = 0x0;
    *(uint128_t*)0x7fff001fd818 = 0x0;
    *(uint8_t*)0x7fff001fd817 = 0x0;
    *(uint8_t*)0x7fff001fd816 = 0x0;
    *(uint8_t*)0x7fff001fd815 = 0x0;
    *(uint8_t*)0x7fff001fd814 = 0x0;
    *(uint8_t*)0x7fff001fd813 = 0x0;
    *(uint8_t*)0x7fff001fd812 = 0x0;
    *(uint8_t*)0x7fff001fd811 = 0x0;
    *(uint8_t*)0x7fff001fd80f = 0x0;
    *(uint8_t*)0x7fff001fd80e = 0x0;
    *(uint8_t*)0x7fff001fd80d = 0x7f;
    *(uint8_t*)0x7fff001fd80c = 0xff;
    *(uint8_t*)0x7fff001fd80b = 0x0;
    *(uint8_t*)0x7fff001fd80a = 0x1f;
    *(uint8_t*)0x7fff001fd809 = 0xd9;
    *(uint128_t*)0x7fff001fd808 = 0x7fff001fd908;
    *(uint8_t*)0x7fff001fd807 = 0x0;
    *(uint8_t*)0x7fff001fd806 = 0x0;
    *(uint8_t*)0x7fff001fd805 = 0x0;
    *(uint8_t*)0x7fff001fd804 = 0x0;
    *(uint8_t*)0x7fff001fd803 = 0x0;
    *(uint8_t*)0x7fff001fd802 = 0x0;
    *(uint8_t*)0x7fff001fd801 = 0x0;
    *(uint8_t*)0x7fff001fd7ff = 0x0;
    *(uint8_t*)0x7fff001fd7fe = 0x0;
    *(uint8_t*)0x7fff001fd7fd = 0x0;
    *(uint8_t*)0x7fff001fd7fc = 0x0;
    *(uint8_t*)0x7fff001fd7fb = 0x0;
    *(uint8_t*)0x7fff001fd7fa = 0x0;
    *(uint8_t*)0x7fff001fd7f9 = 0x0;
    *(uint128_t*)0x7fff001fd7f8 = 0x10000000000000000;
    *(uint8_t*)0x7fff001fd7f7 = 0x0;
    *(uint8_t*)0x7fff001fd7f6 = 0x0;
    *(uint8_t*)0x7fff001fd7f5 = 0x0;
    *(uint8_t*)0x7fff001fd7f4 = 0x0;
    *(uint8_t*)0x7fff001fd7f3 = 0x0;
    *(uint8_t*)0x7fff001fd7f2 = 0x0;
    *(uint8_t*)0x7fff001fd7f1 = 0x0;
    *(uint8_t*)0x7fff001fd7ef = 0x0;
    *(uint8_t*)0x7fff001fd7ee = 0x0;
    *(uint8_t*)0x7fff001fd7ed = 0x0;
    *(uint8_t*)0x7fff001fd7ec = 0x0;
    *(uint8_t*)0x7fff001fd7eb = 0x0;
    *(uint8_t*)0x7fff001fd7ea = 0x0;
    *(uint8_t*)0x7fff001fd7e9 = 0x52;
    *(uint128_t*)0x7fff001fd7e8 = 0x5279;
    *(uint8_t*)0x7fff001fd7e7 = 0x0;
    *(uint8_t*)0x7fff001fd7e6 = 0x0;
    *(uint8_t*)0x7fff001fd7e5 = 0x0;
    *(uint8_t*)0x7fff001fd7e4 = 0x0;
    *(uint8_t*)0x7fff001fd7e3 = 0x0;
    *(uint8_t*)0x7fff001fd7e2 = 0x0;
    *(uint8_t*)0x7fff001fd7e1 = 0x0;
    *(uint8_t*)0x7fff001fd7e0 = 0x0;
    *(uint8_t*)0x7fff001fd7df = 0x0;
    *(uint8_t*)0x7fff001fd7de = 0x0;
    *(uint8_t*)0x7fff001fd7dd = 0x0;
    *(uint8_t*)0x7fff001fd7dc = 0x0;
    *(uint8_t*)0x7fff001fd7db = 0x0;
    *(uint8_t*)0x7fff001fd7da = 0x0;
    *(uint8_t*)0x7fff001fd7d9 = 0x0;
    *(uint128_t*)0x7fff001fd7d8 = 0x0;
    *(uint8_t*)0x7fff001fd7d7 = 0x0;
    *(uint8_t*)0x7fff001fd7d6 = 0x0;
    *(uint8_t*)0x7fff001fd7d5 = 0x0;
    *(uint8_t*)0x7fff001fd7d4 = 0x0;
    *(uint8_t*)0x7fff001fd7d3 = 0x0;
    *(uint8_t*)0x7fff001fd7d2 = 0x0;
    *(uint8_t*)0x7fff001fd7d1 = 0x0;
    *(uint8_t*)0x7fff001fd7cf = 0x0;
    *(uint8_t*)0x7fff001fd7ce = 0x0;
    *(uint8_t*)0x7fff001fd7cd = 0x0;
    *(uint8_t*)0x7fff001fd7cc = 0x0;
    *(uint8_t*)0x7fff001fd7cb = 0x0;
    *(uint8_t*)0x7fff001fd7ca = 0x0;
    *(uint8_t*)0x7fff001fd7c9 = 0x52;
    *(uint128_t*)0x7fff001fd7c8 = 0x90000000000005279;
    *(uint8_t*)0x7fff001fd7c7 = 0x92;
    *(uint8_t*)0x7fff001fd7c6 = 0xd4;
    *(uint8_t*)0x7fff001fd7c5 = 0xc4;
    *(uint8_t*)0x7fff001fd7c4 = 0xa5;
    *(uint8_t*)0x7fff001fd7c3 = 0xae;
    *(uint8_t*)0x7fff001fd7c2 = 0xa;
    *(uint8_t*)0x7fff001fd7c1 = 0x79;
    *(uint8_t*)0x7fff001fd7bf = 0x0;
    *(uint8_t*)0x7fff001fd7be = 0x0;
    *(uint8_t*)0x7fff001fd7bd = 0x0;
    *(uint8_t*)0x7fff001fd7bc = 0x0;
    *(uint8_t*)0x7fff001fd7bb = 0x0;
    *(uint8_t*)0x7fff001fd7ba = 0x0;
    *(uint8_t*)0x7fff001fd7b9 = 0x0;
    *(uint128_t*)0x7fff001fd7b8 = 0x92d4c4a5ae0a79460000000000000000;
    *(uint8_t*)0x7fff001fd7b7 = 0x0;
    *(uint8_t*)0x7fff001fd7b6 = 0x0;
    *(uint8_t*)0x7fff001fd7b5 = 0x0;
    *(uint8_t*)0x7fff001fd7b4 = 0x0;
    *(uint8_t*)0x7fff001fd7b3 = 0x0;
    *(uint8_t*)0x7fff001fd7b2 = 0x0;
    *(uint8_t*)0x7fff001fd7b1 = 0x0;
    *(uint8_t*)0x7fff001fd7af = 0x0;
    *(uint8_t*)0x7fff001fd7ae = 0x0;
    *(uint8_t*)0x7fff001fd7ad = 0x0;
    *(uint8_t*)0x7fff001fd7ac = 0x0;
    *(uint8_t*)0x7fff001fd7ab = 0x0;
    *(uint8_t*)0x7fff001fd7aa = 0x0;
    *(uint8_t*)0x7fff001fd7a9 = 0x0;
    *(uint128_t*)0x7fff001fd7a8 = 0x0;
    *(uint8_t*)0x7fff001fd7a7 = 0x0;
    *(uint8_t*)0x7fff001fd7a6 = 0x0;
    *(uint8_t*)0x7fff001fd7a5 = 0x0;
    *(uint8_t*)0x7fff001fd7a4 = 0x0;
    *(uint8_t*)0x7fff001fd7a3 = 0x0;
    *(uint8_t*)0x7fff001fd7a2 = 0x0;
    *(uint8_t*)0x7fff001fd7a1 = 0x0;
    *(uint8_t*)0x7fff001fd79f = 0x0;
    *(uint8_t*)0x7fff001fd79e = 0x0;
    *(uint8_t*)0x7fff001fd79d = 0x0;
    *(uint8_t*)0x7fff001fd79c = 0x1;
    *(uint8_t*)0x7fff001fd79b = 0x7f;
    *(uint8_t*)0x7fff001fd79a = 0xff;
    *(uint8_t*)0x7fff001fd799 = 0xb6;
    *(uint128_t*)0x7fff001fd798 = 0x17fffb669;
    *(uint8_t*)0x7fff001fd797 = 0x0;
    *(uint8_t*)0x7fff001fd796 = 0x0;
    *(uint8_t*)0x7fff001fd795 = 0x0;
    *(uint8_t*)0x7fff001fd794 = 0x0;
    *(uint8_t*)0x7fff001fd793 = 0x0;
    *(uint8_t*)0x7fff001fd792 = 0x0;
    *(uint8_t*)0x7fff001fd791 = 0x0;
    *(uint8_t*)0x7fff001fd790 = 0x0;
    *(uint8_t*)0x7fff001fd78f = 0x0;
    *(uint8_t*)0x7fff001fd78e = 0x0;
    *(uint8_t*)0x7fff001fd78d = 0x0;
    *(uint8_t*)0x7fff001fd78c = 0x0;
    *(uint8_t*)0x7fff001fd78b = 0x0;
    *(uint8_t*)0x7fff001fd78a = 0x0;
    *(uint8_t*)0x7fff001fd789 = 0x0;
    *(uint128_t*)0x7fff001fd788 = 0x0;
    *(uint8_t*)0x7fff001fd787 = 0x0;
    *(uint8_t*)0x7fff001fd786 = 0x0;
    *(uint8_t*)0x7fff001fd785 = 0x0;
    *(uint8_t*)0x7fff001fd784 = 0x0;
    *(uint8_t*)0x7fff001fd783 = 0x0;
    *(uint8_t*)0x7fff001fd782 = 0x0;
    *(uint8_t*)0x7fff001fd781 = 0x0;
    *(uint8_t*)0x7fff001fd77f = 0x0;
    *(uint8_t*)0x7fff001fd77e = 0x0;
    *(uint8_t*)0x7fff001fd77d = 0x0;
    *(uint8_t*)0x7fff001fd77c = 0x0;
    *(uint8_t*)0x7fff001fd77b = 0x0;
    *(uint8_t*)0x7fff001fd77a = 0x0;
    *(uint8_t*)0x7fff001fd779 = 0x0;
    *(uint128_t*)0x7fff001fd778 = 0x0;
    *(uint8_t*)0x7fff001fd777 = 0x0;
    *(uint8_t*)0x7fff001fd776 = 0x0;
    *(uint8_t*)0x7fff001fd775 = 0x0;
    *(uint8_t*)0x7fff001fd774 = 0x0;
    *(uint8_t*)0x7fff001fd773 = 0x0;
    *(uint8_t*)0x7fff001fd772 = 0x0;
    *(uint8_t*)0x7fff001fd771 = 0x0;
    *(uint8_t*)0x7fff001fd76f = 0x0;
    *(uint8_t*)0x7fff001fd76e = 0x0;
    *(uint8_t*)0x7fff001fd76d = 0x0;
    *(uint8_t*)0x7fff001fd76c = 0x0;
    *(uint8_t*)0x7fff001fd76b = 0x0;
    *(uint8_t*)0x7fff001fd76a = 0x0;
    *(uint8_t*)0x7fff001fd769 = 0x0;
    *(uint128_t*)0x7fff001fd768 = 0x0;
    *(uint8_t*)0x7fff001fd767 = 0x0;
    *(uint8_t*)0x7fff001fd766 = 0x0;
    *(uint8_t*)0x7fff001fd765 = 0x0;
    *(uint8_t*)0x7fff001fd764 = 0x0;
    *(uint8_t*)0x7fff001fd763 = 0x0;
    *(uint8_t*)0x7fff001fd762 = 0x0;
    *(uint8_t*)0x7fff001fd761 = 0x0;
    *(uint8_t*)0x7fff001fd75f = 0x0;
    *(uint8_t*)0x7fff001fd75e = 0x0;
    *(uint8_t*)0x7fff001fd75d = 0x0;
    *(uint8_t*)0x7fff001fd75c = 0x0;
    *(uint8_t*)0x7fff001fd75b = 0x0;
    *(uint8_t*)0x7fff001fd75a = 0x0;
    *(uint8_t*)0x7fff001fd759 = 0x0;
    *(uint128_t*)0x7fff001fd758 = 0x46;
    *(uint8_t*)0x7fff001fd757 = 0x0;
    *(uint8_t*)0x7fff001fd756 = 0x0;
    *(uint8_t*)0x7fff001fd755 = 0x7f;
    *(uint8_t*)0x7fff001fd754 = 0xff;
    *(uint8_t*)0x7fff001fd753 = 0x0;
    *(uint8_t*)0x7fff001fd752 = 0x1f;
    *(uint8_t*)0x7fff001fd751 = 0xdd;
    *(uint128_t*)0x7fff001fd748 = 0x7fff001fddc0ea15eb457057c0c5;

    // 0x18124fa22: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fd74f = 0x28;
    *(uint8_t*)0x7fff001fd74e = 0x9d;
    *(uint8_t*)0x7fff001fd74d = 0xdf;
    *(uint8_t*)0x7fff001fd74c = 0x20;
    *(uint8_t*)0x7fff001fd74b = 0x72;
    *(uint8_t*)0x7fff001fd74a = 0xf5;
    *(uint8_t*)0x7fff001fd749 = 0x98;
    *(uint64_t*)0x7fff001fd748 = v28296;

    // 0x18124fa33: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fd8e7 = 0x8a;
    *(uint8_t*)0x7fff001fd8e6 = 0xc4;
    *(uint8_t*)0x7fff001fd8e5 = 0x78;
    *(uint8_t*)0x7fff001fd8e4 = 0x31;
    *(uint8_t*)0x7fff001fd8e3 = 0x46;
    *(uint8_t*)0x7fff001fd8e2 = 0xc;
    *(uint8_t*)0x7fff001fd8e1 = 0xc4;
    *(uint64_t*)0x7fff001fd8e0 = v28317;

    // 0x1812d79f7: push rbp
    *(uint8_t*)0x7fff001fd737 = t946;
    *(uint8_t*)0x7fff001fd736 = t947;
    *(uint8_t*)0x7fff001fd735 = t948;
    *(uint8_t*)0x7fff001fd734 = t949;
    *(uint8_t*)0x7fff001fd733 = t950;
    *(uint8_t*)0x7fff001fd732 = t951;
    *(uint8_t*)0x7fff001fd731 = t952;
    *(uint64_t*)0x7fff001fd730 = v27461;

    // 0x1812d7a0f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fd6e7 = 0x0;
    *(uint8_t*)0x7fff001fd6e6 = 0x0;
    *(uint8_t*)0x7fff001fd6e5 = 0x7f;
    *(uint8_t*)0x7fff001fd6e4 = 0xff;
    *(uint8_t*)0x7fff001fd6e3 = 0x0;
    *(uint8_t*)0x7fff001fd6e2 = 0x1f;
    *(uint8_t*)0x7fff001fd6e1 = 0xd9;
    *(uint64_t*)0x7fff001fd6e0 = v28380;

    // 0x1812d7a27: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcfbf624149d190dc;

    // 0x1812d7a31: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fd6ff = 0x0;
    *(uint8_t*)0x7fff001fd6fe = 0x0;
    *(uint8_t*)0x7fff001fd6fd = 0x0;
    *(uint8_t*)0x7fff001fd6fc = 0x0;
    *(uint8_t*)0x7fff001fd6fb = 0x0;
    *(uint8_t*)0x7fff001fd6fa = 0x0;
    *(uint8_t*)0x7fff001fd6f9 = 0x0;
    *(uint64_t*)0x7fff001fd6f8 = v28412;

    // 0x1812d7a7c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fd72f = 0xd4;
    *(uint8_t*)0x7fff001fd72e = 0x52;
    *(uint8_t*)0x7fff001fd72d = 0x22;
    *(uint8_t*)0x7fff001fd72c = 0x4e;
    *(uint8_t*)0x7fff001fd72b = 0xc3;
    *(uint8_t*)0x7fff001fd72a = 0x58;
    *(uint8_t*)0x7fff001fd729 = 0x96;
    *(uint64_t*)0x7fff001fd728 = v28481;

    // 0x1812d7ba9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb019a3041a7947b0;

    // 0x1812d7bc6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fd727 = 0x8a;
    *(uint8_t*)0x7fff001fd726 = 0xc4;
    *(uint8_t*)0x7fff001fd725 = 0x78;
    *(uint8_t*)0x7fff001fd724 = 0x31;
    *(uint8_t*)0x7fff001fd723 = 0x46;
    *(uint8_t*)0x7fff001fd722 = 0xc;
    *(uint8_t*)0x7fff001fd721 = 0xc4;
    *(uint64_t*)0x7fff001fd720 = v28477;

    // 0x1812d7bca: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe9aafa739fb452b2;

    // 0x1812d7c7d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fd6ef = 0x0;
    *(uint8_t*)0x7fff001fd6ee = 0x0;
    *(uint8_t*)0x7fff001fd6ed = 0x0;
    *(uint8_t*)0x7fff001fd6ec = 0x0;
    *(uint8_t*)0x7fff001fd6eb = 0x0;
    *(uint8_t*)0x7fff001fd6ea = 0x0;
    *(uint8_t*)0x7fff001fd6e9 = 0x0;
    *(uint64_t*)0x7fff001fd6e8 = v29082;

    // 0x1812d7cbe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fd70f = 0x0;
    *(uint8_t*)0x7fff001fd70e = 0x0;
    *(uint8_t*)0x7fff001fd70d = 0x7f;
    *(uint8_t*)0x7fff001fd70c = 0xff;
    *(uint8_t*)0x7fff001fd70b = 0x0;
    *(uint8_t*)0x7fff001fd70a = 0x1f;
    *(uint8_t*)0x7fff001fd709 = 0xd7;
    *(uint64_t*)0x7fff001fd708 = v28957;

    // 0x1812d7cc5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fd717 = 0x28;
    *(uint8_t*)0x7fff001fd716 = 0x9d;
    *(uint8_t*)0x7fff001fd715 = 0xdf;
    *(uint8_t*)0x7fff001fd714 = 0x20;
    *(uint8_t*)0x7fff001fd713 = 0x72;
    *(uint8_t*)0x7fff001fd712 = 0xf5;
    *(uint8_t*)0x7fff001fd711 = 0x98;
    *(uint64_t*)0x7fff001fd710 = v29174;

    // 0x1812d7ccd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fd6f7 = 0x0;
    *(uint8_t*)0x7fff001fd6f6 = 0x0;
    *(uint8_t*)0x7fff001fd6f5 = 0x0;
    *(uint8_t*)0x7fff001fd6f4 = 0x1;
    *(uint8_t*)0x7fff001fd6f3 = 0x7f;
    *(uint8_t*)0x7fff001fd6f2 = 0xff;
    *(uint8_t*)0x7fff001fd6f1 = 0xb6;
    *(uint64_t*)0x7fff001fd6f0 = v29187;

    // 0x1812d7cdc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fd707 = 0x0;
    *(uint8_t*)0x7fff001fd706 = 0x0;
    *(uint8_t*)0x7fff001fd705 = 0x7f;
    *(uint8_t*)0x7fff001fd704 = 0xff;
    *(uint8_t*)0x7fff001fd703 = 0x0;
    *(uint8_t*)0x7fff001fd702 = 0x1f;
    *(uint8_t*)0x7fff001fd701 = 0xd8;
    *(uint64_t*)0x7fff001fd700 = v29202;

    // 0x1812d7ce8: mov qword ptr [r13 + rax], rcx
    *(uint8_t*)0x7fff001fd6df = 0xd4;
    *(uint8_t*)0x7fff001fd6de = 0x52;
    *(uint8_t*)0x7fff001fd6dd = 0x22;
    *(uint8_t*)0x7fff001fd6dc = 0x4e;
    *(uint8_t*)0x7fff001fd6db = 0xc3;
    *(uint8_t*)0x7fff001fd6da = 0x58;
    *(uint8_t*)0x7fff001fd6d9 = 0x96;
    *(uint64_t*)0x7fff001fd6d8 = v29217;
```
