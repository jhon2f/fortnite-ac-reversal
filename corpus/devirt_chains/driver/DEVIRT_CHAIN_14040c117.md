# Devirtualized pseudocode — chain driver_14040c117

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c117` |
| seed | `0xee4017bd8cd391df` |
| insns_emulated | `4000` |
| expected_insns | `1804` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25674` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1727 |
| raw mem_writes | 5737 |
| stmts after lifting | 3350 |
| constant-only writes before fold | 1513 |
| constant-only writes after fold  | 1513 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1050 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25676
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3931 ^ v3927)
    t3 = (v3933 * v3927)
    t4 = (v3944 >> 0x3c)
    t5 = (v3953 >> 0x20)
    t6 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
    t7 = (v3962 ^ v3940)
    t8 = (v3979 * v3927)
    t9 = (v3992 ^ v3990)
   t10 = (v3996 * v3990)
   t11 = (v4007 >> 0x3c)
   t12 = (v4016 >> 0x20)
   t13 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t14 = (v4034 ^ v4032)
   t15 = (v4036 * v4032)
   t16 = (v4047 >> 0x3c)
   t17 = (v4056 >> 0x20)
   t18 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t19 = (v4025 ^ v4003)
   t20 = (v4072 * v3990)
   t21 = (v4065 ^ v4043)
   t22 = (v4083 * v4032)
   t23 = (v4090 ^ v3986)
   t24 = (v4101 ^ v4094)
   t25 = (v4112 ^ v4110)
   t26 = (v4114 * v4110)
   t27 = (v4125 >> 0x3c)
   t28 = (v4134 >> 0x20)
   t29 = (v4136 >> (zext<64>(extract<7:0>(v4127)) & 0x3f))
   t30 = (v4143 ^ v4121)
   t31 = (v4150 * v4110)
   t32 = (v4157 ^ v3986)
   t33 = (v4168 ^ v4161)
   t34 = (v4079 ^ v3986)
   t35 = (v4220 + v4202)
   t36 = (v4170 | v4103)
   t37 = concat(0x0, ((v4242 == 1) ? 0x1 : 0x0))
   t38 = (v4248 ^ v4246)
   t39 = (v4250 * v4246)
   t40 = (v4261 >> 0x3c)
   t41 = (v4270 >> 0x20)
   t42 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t43 = (v4279 ^ v4257)
   t44 = (v4286 * v4246)
   t45 = (v4293 ^ v3986)
   t46 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4367)
   t48 = (v4222 * v4375)
   t49 = (v4561 - v4533)
   t50 = (v4785 - v4777)
   t51 = (v4795 + v4787)
   t52 = (v4809 ^ v4805)
   t53 = (v4811 * v4805)
   t54 = (v4822 >> 0x3c)
   t55 = (v4831 >> 0x20)
   t56 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t57 = (v4840 ^ v4818)
   t58 = (v4861 * v4805)
   t59 = (v4874 ^ v4872)
   t60 = (v4876 * v4872)
   t61 = (v4887 >> 0x3c)
   t62 = (v4896 >> 0x20)
   t63 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t64 = (v4905 ^ v4883)
   t65 = (v4912 * v4872)
   t66 = (v4868 ^ v4919)
   t67 = (v4932 ^ v4930)
   t68 = (v4934 * v4930)
   t69 = (v4945 >> 0x3c)
   t70 = (v4954 >> 0x20)
   t71 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t72 = (v4970 ^ v4923)
   t73 = (v4963 ^ v4941)
   t74 = (v4979 * v4930)
   t75 = (v4986 ^ v4919)
   t76 = (v4997 ^ v4990)
   t77 = concat(extract<63:8>(v4851), 0x0)
   t78 = (v5041 - v4859)
   t79 = (v4999 | v4972)
   t80 = concat(0x0, ((v5075 == 1) ? 0x1 : 0x0))
   t81 = (v5092 ^ v5090)
   t82 = (v5094 * v5090)
   t83 = (v5105 >> 0x3c)
   t84 = (v5114 >> 0x20)
   t85 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t86 = (v5123 ^ v5101)
   t87 = (v5130 * v5090)
   t88 = (v5137 ^ v4919)
   t89 = (v5155 ^ v5148)
   t90 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
   t91 = (v5188 ^ v5186)
   t92 = (v5190 * v5186)
   t93 = (v5201 >> 0x3c)
   t94 = (v5210 >> 0x20)
   t95 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t96 = (v5219 ^ v5197)
   t97 = (v5248 * v5186)
   t98 = (v5255 ^ v4919)
   t99 = (v5277 - v5043)
  t100 = (v5310 ^ v5308)
  t101 = (v5312 * v5308)
  t102 = (v5323 >> 0x3c)
  t103 = (v5332 >> 0x20)
  t104 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t105 = (v5348 + v5300)
  t106 = (v5341 ^ v5319)
  t107 = (v5358 * v5308)
  t108 = (v5371 ^ v5369)
  t109 = (v5373 * v5369)
  t110 = (v5384 >> 0x3c)
  t111 = (v5393 >> 0x20)
  t112 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t113 = (v5402 ^ v5380)
  t114 = (v5409 * v5369)
  t115 = (v5416 ^ v5365)
  t116 = (v5429 ^ v5427)
  t117 = (v5431 * v5427)
  t118 = (v5442 >> 0x3c)
  t119 = (v5451 >> 0x20)
  t120 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t121 = (v5467 ^ v5420)
  t122 = (v5460 ^ v5438)
  t123 = (v5476 * v5427)
  t124 = (v5483 ^ v5365)
  t125 = (v5494 ^ v5487)
  t126 = (v5528 - v5520)
  t127 = (v5496 | v5469)
  t128 = concat(extract<63:8>(v5555), ((v5560 == 1) ? 0x1 : 0x0))
  t129 = (v5583 ^ v5581)
  t130 = (v5585 * v5581)
  t131 = (v5596 >> 0x3c)
  t132 = (v5605 >> 0x20)
  t133 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t134 = concat(extract<63:8>(v5555), 0x0)
  t135 = (v5614 ^ v5592)
  t136 = (v5645 * v5581)
  t137 = (v5652 ^ v5365)
  t138 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
  t139 = (v4807 ^ v5682)
  t140 = (v5684 * v5682)
  t141 = (v5695 >> 0x3c)
  t142 = (v5704 >> 0x20)
  t143 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t144 = (v5713 ^ v5691)
  t145 = (v5729 * v5682)
  t146 = (v5736 ^ v5365)
  t147 = (v5740 - v5043)
  t148 = (v5779 + v5771)
  t149 = (v5520 + v2792)
  t150 = (v5828 - v5830)
  t151 = (v5832 + v5821)
  t152 = (v5848 + v5840)
  t153 = (v5880 * v5830)
  t154 = -(v5886)
  t155 = (v6082 + v6059)
  t156 = (v6169 | v5070)
  t157 = concat(0x0, ((v6176 == 0) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v6176 == 0) ? 0x1 : 0x0) | 0x1))
  t159 = concat(0x0, ((((v6176 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7))
  t160 = zext<?>(v6195)
  t161 = (v6205 * v6198)
  t162 = (v6211 + v6207)
  t163 = (v6213 * v2844)
  t164 = (0x863b6 + (v6245 + v5809))
  t165 = concat(extract<63:8>(v6124), 0x1)
  t166 = (v6643 * v6637)
  t167 = (v6645 + v6629)
  t168 = (v6637 * v6625)
  t169 = (v6661 + v6657)
  t170 = (v6673 * v6675)
  t171 = (v6675 + v6665)
  t172 = (v6677 + v6665)
  t173 = (v6839 + v4202)
  t174 = (v6841 * v6635)
  t175 = (v6853 + v6849)
  t176 = (v6857 - v6855)
  t177 = (v6881 - v6873)
  t178 = (v6895 - v6873)
  t179 = (v6913 + v6905)
  t180 = (v6943 + v6935)
  t181 = (v6245 * v6635)
  t182 = (v7005 * v6635)
  t183 = (v7011 + v7007)
  t184 = (v7033 + v7025)
  t185 = (v7055 + v7047)
  t186 = (v7077 + v7069)
  t187 = (v7001 + v2883)
  t188 = (v7131 + v7123)
  t189 = (v7133 + v6247)
  t190 = (v7190 ^ v7188)
  t191 = (v7201 - v7186)
  t192 = (v7213 - v7192)
  t193 = (v7223 + v7215)
  t194 = concat(0x0, ((v7237 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v7279) & ~(v7283)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x4f051addec3816, ((v7293 == 1) ? 0x1 : 0x0))
  t198 = concat(0x4f051addec3816, (((v7293 == 1) ? 0x1 : 0x0) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v7313)
  t200 = (v7314 * v7225)
  t201 = (v7192 + v7186)
  t202 = (v7320 + v7316)
  t203 = (v7347 ^ v7188)
  t204 = (v7367 - v7349)
  t205 = (v7388 ^ v7188)
  t206 = (v7205 - v7390)
  t207 = (v7407 + v7397)
  t208 = (v7417 + v7369)
  t209 = concat(0x0, (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7471)
  t211 = concat(extract<63:8>(v7472), (((v7237 == 1) ? 0x1 : 0x0) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v7482)
  t213 = (v7483 * v7409)
  t214 = (v7405 + v7186)
  t215 = (v7489 + v7485)
  t216 = (v7516 ^ v7188)
  t217 = (v7525 + v7518)
  t218 = (v7567 ^ v7188)
  t219 = (v7569 + v7559)
  t220 = (v7584 + v7576)
  t221 = (v7594 ^ v7188)
  t222 = (v7603 + v7596)
  t223 = (v7586 * v7287)
  t224 = (v7619 ^ v7188)
  t225 = (v7621 + v7559)
  t226 = (v7636 ^ v7188)
  t227 = (v7638 + v7559)
  t228 = (v7653 ^ v7188)
  t229 = (v7655 + v7559)
  t230 = (v7559 - v7615)
  t231 = (v7605 + v7670)
  t232 = (v7686 ^ v7188)
  t233 = (v7688 + v7670)
  t234 = (v7615 + v7203)
  t235 = (v7678 * v7266)
  t236 = (v7703 + v7711)
  t237 = (v7695 - v7711)
  t238 = (v7731 + v7723)
  t239 = (v7752 + v7628)
  t240 = (v7754 * v7613)
  t241 = (v7645 - v7762)
  t242 = (v7774 + v7766)
  t243 = (v7662 - v7762)
  t244 = (v7762 + v7203)
  t245 = (v7776 * v7266)
  t246 = (v7792 + v7802)
  t247 = (v7784 - v7802)
  t248 = (v7833 + v7825)
  t249 = (v7854 ^ v7188)
  t250 = (v7863 ^ v7188)
  t251 = (v7865 - v7856)
  t252 = (v7880 + v7872)
  t253 = (v7882 * v7613)
  t254 = (v7901 + v7856)
  t255 = (v7913 ^ v7188)
  t256 = (v7915 - v7905)
  t257 = (v7930 ^ v7188)
  t258 = (v7932 - v7905)
  t259 = (v7905 + v7186)
  t260 = (v7186 - v7800)
  t261 = (v7963 ^ v7188)
  t262 = (v7965 + v7955)
  t263 = (v7980 + v7972)
  t264 = (v7982 * v7613)
  t265 = (v7800 + v7990)
  t266 = (v7955 - v7990)
  t267 = (v8010 ^ v7188)
  t268 = (v8019 + v8012)
  t269 = (v8021 + v8002)
  t270 = (v8037 ^ v7188)
  t271 = (v8039 + v8002)
  t272 = (v8029 * v7266)
  t273 = (v7994 + v8065)
  t274 = (v8046 - v8065)
  t275 = (v8096 + v8088)
  t276 = (v8108 + v7922)
  t277 = (v8110 * v7266)
  t278 = (v7939 - v8118)
  t279 = (v8130 + v8122)
  t280 = (v7947 + v8118)
  t281 = (v8132 * v7469)
  t282 = (v8140 + v8148)
  t283 = (v8261 * v7469)
  t284 = (v8278 * v7469)
  t285 = (v8106 * v7469)
  t286 = (v8751 ^ v7188)
  t287 = (v8760 + v8753)
  t288 = (v8762 + v8772)
  t289 = (v8793 * v7613)
  t290 = (v8805 ^ v7188)
  t291 = (v8807 + v8772)
  t292 = (v8814 - v8801)
  t293 = (v8830 + v8822)
  t294 = (v8840 ^ v7188)
  t295 = (v8842 + v8772)
  t296 = (v8849 - v8801)
  t297 = (v8801 + v8780)
  t298 = (v8832 * v7266)
  t299 = (v8865 + v8873)
  t300 = (v8857 - v8873)
  t301 = (v8893 + v8885)
  t302 = (v8895 * v7469)
  t303 = (v8903 + v8877)
  t304 = (v8917 ^ v8915)
  t305 = (v8919 * v8915)
  t306 = (v8930 >> 0x3c)
  t307 = (v8939 >> 0x20)
  t308 = (v8941 >> (zext<64>(extract<7:0>(v8932)) & 0x3f))
  t309 = (v8948 ^ v8926)
  t310 = (v8964 ^ v8962)
  t311 = (v8966 * v8962)
  t312 = (v8977 >> 0x3c)
  t313 = (v8986 >> 0x20)
  t314 = (v8988 >> (zext<64>(extract<7:0>(v8979)) & 0x3f))
  t315 = (v8955 * v8915)
  t316 = (v8995 ^ v8973)
  t317 = (v9006 * v8962)
  t318 = (v9013 ^ v9002)
  t319 = (v9026 ^ v9024)
  t320 = (v9028 * v9024)
  t321 = (v9039 >> 0x3c)
  t322 = (v9048 >> 0x20)
  t323 = (v9050 >> (zext<64>(extract<7:0>(v9041)) & 0x3f))
  t324 = (v9064 + v9017)
  t325 = (v9057 ^ v9035)
  t326 = (v9074 * v9024)
  t327 = (v9081 ^ v9002)
  t328 = (v9092 ^ v9085)
  t329 = (v9103 ^ v9101)
  t330 = (v9105 * v9101)
  t331 = (v9116 >> 0x3c)
  t332 = (v9125 >> 0x20)
  t333 = (v9127 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t334 = (v9134 ^ v9112)
  t335 = (v9141 * v9101)
  t336 = (v9148 ^ v9002)
  t337 = (v9159 ^ v9152)
  t338 = (v9161 | v9094)
  t339 = concat(0x0, ((v9180 == 1) ? 0x1 : 0x0))
  t340 = (v9186 ^ v9184)
  t341 = (v9188 * v9184)
  t342 = (v9199 >> 0x3c)
  t343 = (v9208 >> 0x20)
  t344 = (v9210 >> (zext<64>(extract<7:0>(v9201)) & 0x3f))
  t345 = (v9217 ^ v9195)
  t346 = (v9241 * v9184)
  t347 = (v9248 ^ v9002)
  t348 = concat(0x0, ((v9274 == 1) ? 0x1 : 0x0))
  t349 = (v9309 ^ v9307)
  t350 = (v9311 * v9307)
  t351 = (v9322 >> 0x3c)
  t352 = (v9331 >> 0x20)
  t353 = (v9333 >> (zext<64>(extract<7:0>(v9324)) & 0x3f))
  t354 = zext<?>(v9360)
  t355 = (v9340 ^ v9318)
  t356 = (v9379 * v9307)
  t357 = (v9392 ^ v9390)
  t358 = (v9394 * v9390)
  t359 = (v9405 >> 0x3c)
  t360 = (v9414 >> 0x20)
  t361 = (v9416 >> (zext<64>(extract<7:0>(v9407)) & 0x3f))
  t362 = (v9423 ^ v9401)
  t363 = (v9430 * v9390)
  t364 = (v9437 ^ v9386)
  t365 = (v9450 ^ v9448)
  t366 = (v9452 * v9448)
  t367 = (v9463 >> 0x3c)
  t368 = (v9472 >> 0x20)
  t369 = (v9474 >> (zext<64>(extract<7:0>(v9465)) & 0x3f))
  t370 = (v9488 ^ v9441)
  t371 = (v9481 ^ v9459)
  t372 = (v9497 * v9448)
  t373 = (v9504 ^ v9386)
  t374 = (v9515 ^ v9508)
  t375 = (v9066 * v9361)
  t376 = zext<?>(v9528)
  t377 = concat(extract<63:8>(v9529), (extract<7:0>(v7188) ^ 0x1))
  t378 = zext<?>(v9542)
  t379 = zext<?>(v9547)
  t380 = (v9566 - v9524)
  t381 = (v9568 * v9548)
  t382 = (v9517 | v9490)
  t383 = concat(extract<63:8>(v9580), ((v9585 == 1) ? 0x1 : 0x0))
  t384 = (v9591 ^ v9589)
  t385 = (v9593 * v9589)
  t386 = (v9604 >> 0x3c)
  t387 = (v9613 >> 0x20)
  t388 = (v9615 >> (zext<64>(extract<7:0>(v9606)) & 0x3f))
  t389 = (v9622 ^ v9600)
  t390 = (v9629 * v9589)
  t391 = concat(0x0, ((((~(v7279) & ~(v7283)) == 1) ? 0x1 : 0x0) & ((v9585 == 1) ? 0x1 : 0x0)))
  t392 = (v9636 ^ v9386)
  t393 = concat(0x0, ((v9671 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v9678)
  t395 = (v8627 ^ v9681)
  t396 = (v9683 * v9681)
  t397 = (v9694 >> 0x3c)
  t398 = (v9703 >> 0x20)
  t399 = (v9705 >> (zext<64>(extract<7:0>(v9696)) & 0x3f))
  t400 = zext<?>(v9719)
  t401 = (v9712 ^ v9690)
  t402 = (v9738 * v9681)
  t403 = (v9745 ^ v9386)
  t404 = (v9576 + v9524)
  t405 = (v9775 - v9767)
  t406 = (v9785 + v9777)
  t407 = (v9787 * v9720)
  t408 = (v9795 + v9767)
  t409 = zext<?>(v9996)
  t410 = concat(extract<63:8>(v9997), ((((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7188)))
  t411 = (v10019 - v9799)
  t412 = zext<?>(v10030)
  t413 = (v10021 * v10031)
  t414 = (v10214 - v9799)
  t415 = (v10221 - v10048)
  t416 = (v10248 + v10229)
  t417 = zext<?>(v10451)
  t418 = concat(extract<63:8>(v10452), ((((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10006)))
  t419 = (v10461 + v9799)
  t420 = (v10471 - v10463)
  t421 = zext<?>(v10482)
  t422 = (v10473 * v10483)
  t423 = concat(0xe91cced65dc4a2, ((v7442 == 1) ? 0x1 : 0x0))
  t424 = concat(0x0, (extract<7:0>(v7188) ^ 0x1))
  t425 = concat(0xe91cced65dc4a2, (((v7442 == 1) ? 0x1 : 0x0) | (extract<7:0>(v7188) ^ 0x1)))
  t426 = concat(0x0, (((v7237 == 1) ? 0x1 : 0x0) | (extract<7:0>(v7188) ^ 0x1)))
  t427 = concat(0x0, ((extract<7:0>(v7188) ^ 0x1) | ((v7293 == 1) ? 0x1 : 0x0)))
  t428 = zext<?>(v10627)
  t429 = zext<?>(v10632)
  t430 = zext<?>(v10641)
  t431 = zext<?>(v10644)
  t432 = zext<?>(v10662)
  t433 = zext<?>(v10689)
  t434 = zext<?>(v10692)
  t435 = (v10654 * v10700)
  t436 = (v10799 - v9799)
  t437 = (v10801 - v10048)
  t438 = (v10817 - v10496)
  t439 = (v10833 + v10825)
  t440 = (v10463 + v8601)
  t441 = (v10843 + v10496)
  t442 = zext<?>(v10861)
  t443 = concat(extract<63:8>(v10862), (extract<7:0>(v10859) ^ 0xa2))
  t444 = concat(extract<63:8>(v10862), ((extract<7:0>(v10859) ^ 0xa2) + 0x4f))
  t445 = zext<?>(v10912)
  t446 = concat(extract<63:8>(v10913), (extract<7:0>(v10859) ^ 0x6e))
  t447 = concat(extract<63:8>(v10913), ((extract<7:0>(v10859) ^ 0x6e) + 0x93))
  t448 = zext<?>(v10947)
  t449 = concat(extract<63:8>(v10948), (extract<7:0>(v10859) ^ 0xf0))
  t450 = concat(extract<63:8>(v10948), ((extract<7:0>(v10859) ^ 0xf0) + 0xb1))
  t451 = (v10982 * v10984)
  t452 = (v10904 - v10986)
  t453 = (v10990 * v9548)
  t454 = (v10939 - v10986)
  t455 = (v10974 - v10986)
  t456 = (v10986 + v10998)
  t457 = (v11002 - v10998)
  t458 = (v11010 - v10998)
  t459 = (v10984 - v11018)
  t460 = (v11050 * v10630)
  t461 = (v11026 - v11052)
  t462 = (v11056 * v10031)
  t463 = (v11034 - v11052)
  t464 = (v11052 + v11064)
  t465 = (v11068 - v11064)
  t466 = (v11092 + v11018)
  t467 = (v11042 - v11076)
  t468 = (v11094 + v11076)
  t469 = (v11122 * v11146)
  t470 = (v11130 - v11148)
  t471 = (v11138 + v11148)
  t472 = (v11170 + v11168)
  t473 = (v11194 + v10894)
  t474 = (v11196 + 0xfffffffffff18820)
  t475 = (v10681 * v11321)
  t476 = -(v11329)
  t477 = (v11451 - v11329)
  t478 = (v11443 * v11146)
  t479 = (v11441 + v11463)
  t480 = (v11453 - v11463)
  t481 = (v11522 * v11524)
  t482 = (v11512 + v11526)
  t483 = (v11538 ^ v11540)
  t484 = (v11542 - v11530)
  t485 = (v11557 + v11549)
  t486 = (v11559 * v9548)
  t487 = (v11526 + v11567)
  t488 = (v11514 - v11571)
  t489 = (v11587 * v9720)
  t490 = (v11593 ^ v11540)
  t491 = (v11595 - v11530)
  t492 = (v11602 - v11567)
  t493 = (v11610 - v11589)
  t494 = (v11626 + v11618)
  t495 = (v11628 * v11636)
  t496 = (v11530 + v11567)
  t497 = (v11589 + v11638)
  t498 = (v11642 + v11644)
  t499 = (v11579 - v11644)
  t500 = (v11662 ^ v11540)
  t501 = (v11664 - v11530)
  t502 = (v11671 - v11567)
  t503 = (v11679 - v11589)
  t504 = (v11687 - v11638)
  t505 = (v11719 + v11711)
  t506 = (v11721 * v11461)
  t507 = (v11729 + v11747)
  t508 = (v11739 - v11747)
  t509 = (v10792 - v11790)
  t510 = (v11800 + v11792)
  t511 = (v11810 * v11524)
  t512 = (v11816 + v11812)
  t513 = (v11818 * v9548)
  t514 = (v11812 - v11826)
  t515 = (v11830 + v11838)
  t516 = (v11840 * v9720)
  t517 = (v11830 - v11842)
  t518 = (v11854 + v11846)
  t519 = (v11856 * v11636)
  t520 = (v11846 - v11864)
  t521 = (v11876 + v11868)
  t522 = (v11898 + v11890)
  t523 = (v11900 * v11461)
  t524 = (v11890 - v11908)
  t525 = (v11912 + v11838)
  t526 = (v11943 * v11945)
  t527 = (v11947 * v11936)
  t528 = (v11951 + v11945)
  t529 = (v11980 * v10700)
  t530 = (v12011 + v8601)
  t531 = (v12021 + v12013)
  t532 = (v12050 * v11524)
  t533 = (v12052 + v7546)
  t534 = (v12056 + v11826)
  t535 = (v12064 + v11842)
  t536 = (v12072 + v11864)
  t537 = (v12088 + v11908)
  t538 = (v12112 + v12104)
  t539 = (v12114 + v11204)
  t540 = (v12296 * v12294)
  t541 = (v12302 >> 0x20)
  t542 = (v12311 >> 0x3c)
  t543 = (v12304 >> (zext<64>(extract<7:0>(v12313)) & 0x3f))
  t544 = (v12320 ^ v12298)
  t545 = (v12329 * v12294)
  t546 = (v12336 ^ v12290)
  t547 = (v12292 << 0x30)
  t548 = (v12347 | v12186)
  t549 = (v12361 * v12340)
  t550 = -(v12363)
  t551 = (v12379 * v12340)
  t552 = (v12385 ^ v12290)
  t553 = (v12387 ^ v12381)
  t554 = (v12401 * v12340)
  t555 = (v12407 - v12403)
  t556 = extract<63:56>(v2048)
  t557 = extract<55:48>(v2048)
  t558 = extract<47:40>(v2048)
  t559 = extract<39:32>(v2048)
  t560 = extract<31:24>(v2048)
  t561 = extract<23:16>(v2048)
  t562 = extract<15:8>(v2048)
  t563 = extract<63:56>(v2050)
  t564 = extract<55:48>(v2050)
  t565 = extract<47:40>(v2050)
  t566 = extract<39:32>(v2050)
  t567 = extract<31:24>(v2050)
  t568 = extract<23:16>(v2050)
  t569 = extract<15:8>(v2050)
  t570 = extract<63:56>(v2054)
  t571 = extract<55:48>(v2054)
  t572 = extract<47:40>(v2054)
  t573 = extract<39:32>(v2054)
  t574 = extract<31:24>(v2054)
  t575 = extract<23:16>(v2054)
  t576 = extract<15:8>(v2054)
  t577 = extract<63:56>(v2058)
  t578 = extract<55:48>(v2058)
  t579 = extract<47:40>(v2058)
  t580 = extract<39:32>(v2058)
  t581 = extract<31:24>(v2058)
  t582 = extract<23:16>(v2058)
  t583 = extract<15:8>(v2058)
  t584 = extract<63:56>(v2056)
  t585 = extract<55:48>(v2056)
  t586 = extract<47:40>(v2056)
  t587 = extract<39:32>(v2056)
  t588 = extract<31:24>(v2056)
  t589 = extract<23:16>(v2056)
  t590 = extract<15:8>(v2056)
  t591 = extract<63:56>(v2051)
  t592 = extract<55:48>(v2051)
  t593 = extract<47:40>(v2051)
  t594 = extract<39:32>(v2051)
  t595 = extract<31:24>(v2051)
  t596 = extract<23:16>(v2051)
  t597 = extract<15:8>(v2051)
  t598 = extract<63:56>(v2053)
  t599 = extract<55:48>(v2053)
  t600 = extract<47:40>(v2053)
  t601 = extract<39:32>(v2053)
  t602 = extract<31:24>(v2053)
  t603 = extract<23:16>(v2053)
  t604 = extract<15:8>(v2053)
  t605 = extract<63:56>(v2055)
  t606 = extract<55:48>(v2055)
  t607 = extract<47:40>(v2055)
  t608 = extract<39:32>(v2055)
  t609 = extract<31:24>(v2055)
  t610 = extract<23:16>(v2055)
  t611 = extract<15:8>(v2055)
  t612 = extract<63:56>(v2057)
  t613 = extract<55:48>(v2057)
  t614 = extract<47:40>(v2057)
  t615 = extract<39:32>(v2057)
  t616 = extract<31:24>(v2057)
  t617 = extract<23:16>(v2057)
  t618 = extract<15:8>(v2057)
  t619 = extract<63:56>(v2403)
  t620 = extract<55:48>(v2403)
  t621 = extract<47:40>(v2403)
  t622 = extract<39:32>(v2403)
  t623 = extract<31:24>(v2403)
  t624 = extract<23:16>(v2403)
  t625 = extract<15:8>(v2403)
  t626 = extract<63:56>(v2059)
  t627 = extract<55:48>(v2059)
  t628 = extract<47:40>(v2059)
  t629 = extract<39:32>(v2059)
  t630 = extract<31:24>(v2059)
  t631 = extract<23:16>(v2059)
  t632 = extract<15:8>(v2059)
  t633 = extract<63:56>(v2049)
  t634 = extract<55:48>(v2049)
  t635 = extract<47:40>(v2049)
  t636 = extract<39:32>(v2049)
  t637 = extract<31:24>(v2049)
  t638 = extract<23:16>(v2049)
  t639 = extract<15:8>(v2049)
  t640 = extract<63:56>(v2805)
  t641 = extract<55:48>(v2805)
  t642 = extract<47:40>(v2805)
  t643 = extract<39:32>(v2805)
  t644 = extract<31:24>(v2805)
  t645 = extract<23:16>(v2805)
  t646 = extract<15:8>(v2805)
  t647 = extract<63:56>(v2831)
  t648 = extract<55:48>(v2831)
  t649 = extract<47:40>(v2831)
  t650 = extract<39:32>(v2831)
  t651 = extract<31:24>(v2831)
  t652 = extract<23:16>(v2831)
  t653 = extract<15:8>(v2831)
  t654 = extract<63:56>(v2943)
  t655 = extract<55:48>(v2943)
  t656 = extract<47:40>(v2943)
  t657 = extract<39:32>(v2943)
  t658 = extract<31:24>(v2943)
  t659 = extract<23:16>(v2943)
  t660 = extract<15:8>(v2943)
  t661 = extract<63:56>(v2956)
  t662 = extract<55:48>(v2956)
  t663 = extract<47:40>(v2956)
  t664 = extract<39:32>(v2956)
  t665 = extract<31:24>(v2956)
  t666 = extract<23:16>(v2956)
  t667 = extract<15:8>(v2956)
  t668 = extract<63:56>(v4202)
  t669 = extract<55:48>(v4202)
  t670 = extract<47:40>(v4202)
  t671 = extract<39:32>(v4202)
  t672 = extract<31:24>(v4202)
  t673 = extract<23:16>(v4202)
  t674 = extract<15:8>(v4202)
  t675 = (v4297 - v4304)
  t676 = (extract<31:0>(v4323) & extract<31:0>(v4244))
  t677 = extract<63:56>(v4368)
  t678 = extract<55:48>(v4368)
  t679 = extract<47:40>(v4368)
  t680 = extract<39:32>(v4368)
  t681 = extract<31:24>(v4367)
  t682 = extract<23:16>(v4367)
  t683 = extract<15:8>(v4367)
  t684 = extract<63:56>(v5070)
  t685 = extract<55:48>(v5070)
  t686 = extract<47:40>(v5070)
  t687 = extract<39:32>(v5070)
  t688 = extract<31:24>(v5070)
  t689 = extract<23:16>(v5070)
  t690 = extract<15:8>(v5070)
  t691 = extract<63:56>(v5164)
  t692 = extract<55:48>(v5164)
  t693 = extract<47:40>(v5164)
  t694 = extract<39:32>(v5164)
  t695 = extract<31:24>(v5164)
  t696 = extract<23:16>(v5164)
  t697 = extract<15:8>(v5164)
  t698 = extract<63:56>(v5259)
  t699 = extract<55:48>(v5259)
  t700 = extract<47:40>(v5259)
  t701 = extract<39:32>(v5259)
  t702 = extract<31:24>(v5259)
  t703 = extract<23:16>(v5259)
  t704 = extract<15:8>(v5259)
  t705 = extract<63:56>(v5043)
  t706 = extract<55:48>(v5043)
  t707 = extract<47:40>(v5043)
  t708 = extract<39:32>(v5043)
  t709 = extract<31:24>(v5043)
  t710 = extract<23:16>(v5043)
  t711 = extract<15:8>(v5043)
  t712 = (v5656 - v5663)
  t713 = ((((v6176 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7)
  t714 = zext<?>(v6194)
  t715 = extract<63:56>(v6247)
  t716 = extract<55:48>(v6247)
  t717 = extract<47:40>(v6247)
  t718 = extract<39:32>(v6247)
  t719 = extract<31:24>(v6247)
  t720 = extract<23:16>(v6247)
  t721 = extract<15:8>(v6247)
  t722 = extract<63:56>(v6124)
  t723 = extract<55:48>(v6124)
  t724 = extract<47:40>(v6124)
  t725 = extract<39:32>(v6124)
  t726 = extract<31:24>(v6124)
  t727 = extract<23:16>(v6124)
  t728 = extract<15:8>(v6124)
  t729 = extract<63:56>(v6221)
  t730 = extract<55:48>(v6221)
  t731 = extract<47:40>(v6221)
  t732 = extract<39:32>(v6221)
  t733 = extract<31:24>(v6221)
  t734 = extract<23:16>(v6221)
  t735 = extract<15:8>(v6221)
  t736 = extract<63:56>(v6753)
  t737 = extract<55:48>(v6753)
  t738 = extract<47:40>(v6753)
  t739 = extract<39:32>(v6753)
  t740 = extract<31:24>(v6753)
  t741 = extract<23:16>(v6753)
  t742 = extract<15:8>(v6753)
  t743 = extract<63:56>(v6820)
  t744 = extract<55:48>(v6820)
  t745 = extract<47:40>(v6820)
  t746 = extract<39:32>(v6820)
  t747 = extract<31:24>(v6820)
  t748 = extract<23:16>(v6820)
  t749 = extract<15:8>(v6820)
  t750 = extract<63:56>(v6953)
  t751 = extract<55:48>(v6953)
  t752 = extract<47:40>(v6953)
  t753 = extract<39:32>(v6953)
  t754 = extract<31:24>(v6953)
  t755 = extract<23:16>(v6953)
  t756 = extract<15:8>(v6953)
  t757 = extract<63:56>(v7159)
  t758 = extract<55:48>(v7159)
  t759 = extract<47:40>(v7159)
  t760 = extract<39:32>(v7159)
  t761 = extract<31:24>(v7159)
  t762 = extract<23:16>(v7159)
  t763 = extract<15:8>(v7159)
  t764 = (v7188 - v7233)
  t765 = ((v7237 == 1) ? 0x1 : 0x0)
  t766 = (v7188 - v7249)
  t767 = (v7188 - v7268)
  t768 = (v7188 - v7289)
  t769 = ((v7293 == 1) ? 0x1 : 0x0)
  t770 = (((v7293 == 1) ? 0x1 : 0x0) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0))
  t771 = zext<?>(v7312)
  t772 = extract<63:56>(v7328)
  t773 = extract<55:48>(v7328)
  t774 = extract<47:40>(v7328)
  t775 = extract<39:32>(v7328)
  t776 = extract<31:24>(v7328)
  t777 = extract<23:16>(v7328)
  t778 = extract<15:8>(v7328)
  t779 = extract<63:56>(v7349)
  t780 = extract<55:48>(v7349)
  t781 = extract<47:40>(v7349)
  t782 = extract<39:32>(v7349)
  t783 = extract<31:24>(v7349)
  t784 = extract<23:16>(v7349)
  t785 = extract<15:8>(v7349)
  t786 = extract<63:56>(v7369)
  t787 = extract<55:48>(v7369)
  t788 = extract<47:40>(v7369)
  t789 = extract<39:32>(v7369)
  t790 = extract<31:24>(v7369)
  t791 = extract<23:16>(v7369)
  t792 = extract<15:8>(v7369)
  t793 = extract<63:56>(v7419)
  t794 = extract<55:48>(v7419)
  t795 = extract<47:40>(v7419)
  t796 = extract<39:32>(v7419)
  t797 = extract<31:24>(v7419)
  t798 = extract<23:16>(v7419)
  t799 = extract<15:8>(v7419)
  t800 = (v7188 - v7438)
  t801 = ((v7442 == 1) ? 0x1 : 0x0)
  t802 = (v7188 - v7452)
  t803 = extract<31:0>(v7243)
  t804 = (((v7237 == 1) ? 0x1 : 0x0) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))
  t805 = zext<?>(v7481)
  t806 = extract<63:56>(v7497)
  t807 = extract<55:48>(v7497)
  t808 = extract<47:40>(v7497)
  t809 = extract<39:32>(v7497)
  t810 = extract<31:24>(v7497)
  t811 = extract<23:16>(v7497)
  t812 = extract<15:8>(v7497)
  t813 = extract<63:56>(v7527)
  t814 = extract<55:48>(v7527)
  t815 = extract<47:40>(v7527)
  t816 = extract<39:32>(v7527)
  t817 = extract<31:24>(v7527)
  t818 = extract<23:16>(v7527)
  t819 = extract<15:8>(v7527)
  t820 = extract<63:56>(v7733)
  t821 = extract<55:48>(v7733)
  t822 = extract<47:40>(v7733)
  t823 = extract<39:32>(v7733)
  t824 = extract<31:24>(v7733)
  t825 = extract<23:16>(v7733)
  t826 = extract<15:8>(v7733)
  t827 = extract<63:56>(v7806)
  t828 = extract<55:48>(v7806)
  t829 = extract<47:40>(v7806)
  t830 = extract<39:32>(v7806)
  t831 = extract<31:24>(v7806)
  t832 = extract<23:16>(v7806)
  t833 = extract<15:8>(v7806)
  t834 = extract<63:56>(v7835)
  t835 = extract<55:48>(v7835)
  t836 = extract<47:40>(v7835)
  t837 = extract<39:32>(v7835)
  t838 = extract<31:24>(v7835)
  t839 = extract<23:16>(v7835)
  t840 = extract<15:8>(v7835)
  t841 = extract<63:56>(v8069)
  t842 = extract<55:48>(v8069)
  t843 = extract<47:40>(v8069)
  t844 = extract<39:32>(v8069)
  t845 = extract<31:24>(v8069)
  t846 = extract<23:16>(v8069)
  t847 = extract<15:8>(v8069)
  t848 = extract<63:56>(v8263)
  t849 = extract<55:48>(v8263)
  t850 = extract<47:40>(v8263)
  t851 = extract<39:32>(v8263)
  t852 = extract<31:24>(v8263)
  t853 = extract<23:16>(v8263)
  t854 = extract<15:8>(v8263)
  t855 = extract<63:56>(v8280)
  t856 = extract<55:48>(v8280)
  t857 = extract<47:40>(v8280)
  t858 = extract<39:32>(v8280)
  t859 = extract<31:24>(v8280)
  t860 = extract<23:16>(v8280)
  t861 = extract<15:8>(v8280)
  t862 = extract<63:56>(v8295)
  t863 = extract<55:48>(v8295)
  t864 = extract<47:40>(v8295)
  t865 = extract<39:32>(v8295)
  t866 = extract<31:24>(v8295)
  t867 = extract<23:16>(v8295)
  t868 = extract<15:8>(v8295)
  t869 = extract<63:56>(v8601)
  t870 = extract<55:48>(v8601)
  t871 = extract<47:40>(v8601)
  t872 = extract<39:32>(v8601)
  t873 = extract<31:24>(v8601)
  t874 = extract<23:16>(v8601)
  t875 = extract<15:8>(v8601)
  t876 = extract<63:56>(v8614)
  t877 = extract<55:48>(v8614)
  t878 = extract<47:40>(v8614)
  t879 = extract<39:32>(v8614)
  t880 = extract<31:24>(v8614)
  t881 = extract<23:16>(v8614)
  t882 = extract<15:8>(v8614)
  t883 = extract<63:56>(v8629)
  t884 = extract<55:48>(v8629)
  t885 = extract<47:40>(v8629)
  t886 = extract<39:32>(v8629)
  t887 = extract<31:24>(v8629)
  t888 = extract<23:16>(v8629)
  t889 = extract<15:8>(v8629)
  t890 = extract<63:56>(v8642)
  t891 = extract<55:48>(v8642)
  t892 = extract<47:40>(v8642)
  t893 = extract<39:32>(v8642)
  t894 = extract<31:24>(v8642)
  t895 = extract<23:16>(v8642)
  t896 = extract<15:8>(v8642)
  t897 = extract<63:56>(v8655)
  t898 = extract<55:48>(v8655)
  t899 = extract<47:40>(v8655)
  t900 = extract<39:32>(v8655)
  t901 = extract<31:24>(v8655)
  t902 = extract<23:16>(v8655)
  t903 = extract<15:8>(v8655)
  t904 = extract<31:24>(v8627)
  t905 = extract<23:16>(v8627)
  t906 = extract<15:8>(v8627)
  t907 = extract<31:0>(v8627)
  t908 = extract<63:56>(v9228)
  t909 = extract<55:48>(v9228)
  t910 = extract<47:40>(v9228)
  t911 = extract<39:32>(v9228)
  t912 = extract<31:24>(v9228)
  t913 = extract<23:16>(v9228)
  t914 = extract<15:8>(v9228)
  t915 = (v9252 - v9259)
  t916 = extract<63:56>(v8907)
  t917 = extract<55:48>(v8907)
  t918 = extract<47:40>(v8907)
  t919 = extract<39:32>(v8907)
  t920 = extract<31:24>(v8907)
  t921 = extract<23:16>(v8907)
  t922 = extract<15:8>(v8907)
  t923 = (extract<31:0>(v9305) & extract<31:0>(v9182))
  t924 = extract<63:56>(v9361)
  t925 = extract<55:48>(v9361)
  t926 = extract<47:40>(v9361)
  t927 = extract<39:32>(v9361)
  t928 = extract<31:24>(v9360)
  t929 = extract<23:16>(v9360)
  t930 = extract<15:8>(v9360)
  t931 = extract<31:0>(v7188)
  t932 = (v9542 & extract<31:0>(v9545))
  t933 = extract<63:56>(v9548)
  t934 = extract<55:48>(v9548)
  t935 = extract<47:40>(v9548)
  t936 = extract<39:32>(v9548)
  t937 = extract<31:24>(v9547)
  t938 = extract<23:16>(v9547)
  t939 = extract<15:8>(v9547)
  t940 = (v9649 - v9656)
  t941 = ((((~(v7279) & ~(v7283)) == 1) ? 0x1 : 0x0) & ((v9585 == 1) ? 0x1 : 0x0))
  t942 = zext<?>(v9677)
  t943 = (extract<31:0>(v9675) & v9678)
  t944 = extract<63:56>(v9720)
  t945 = extract<55:48>(v9720)
  t946 = extract<47:40>(v9720)
  t947 = extract<39:32>(v9720)
  t948 = extract<31:24>(v9719)
  t949 = extract<23:16>(v9719)
  t950 = extract<15:8>(v9719)
  t951 = extract<63:56>(v9749)
  t952 = extract<55:48>(v9749)
  t953 = extract<47:40>(v9749)
  t954 = extract<39:32>(v9749)
  t955 = extract<31:24>(v9749)
  t956 = extract<23:16>(v9749)
  t957 = extract<15:8>(v9749)
  t958 = extract<31:0>(v9994)
  t959 = extract<63:56>(v7188)
  t960 = extract<55:48>(v7188)
  t961 = extract<47:40>(v7188)
  t962 = extract<39:32>(v7188)
  t963 = extract<31:24>(v7188)
  t964 = extract<23:16>(v7188)
  t965 = extract<15:8>(v7188)
  t966 = ((((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7188))
  t967 = zext<?>(v10029)
  t968 = extract<63:56>(v10031)
  t969 = extract<55:48>(v10031)
  t970 = extract<47:40>(v10031)
  t971 = extract<39:32>(v10031)
  t972 = extract<31:24>(v10030)
  t973 = extract<23:16>(v10030)
  t974 = extract<15:8>(v10030)
  t975 = extract<63:56>(v10048)
  t976 = extract<55:48>(v10048)
  t977 = extract<47:40>(v10048)
  t978 = extract<39:32>(v10048)
  t979 = extract<31:24>(v10048)
  t980 = extract<23:16>(v10048)
  t981 = extract<15:8>(v10048)
  t982 = extract<31:0>(v10449)
  t983 = ((((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10006))
  t984 = zext<?>(v10481)
  t985 = extract<63:56>(v10483)
  t986 = extract<55:48>(v10483)
  t987 = extract<47:40>(v10483)
  t988 = extract<39:32>(v10483)
  t989 = extract<31:24>(v10482)
  t990 = extract<23:16>(v10482)
  t991 = extract<15:8>(v10482)
  t992 = ((extract<7:0>(v7188) ^ 0x1) | ((v7293 == 1) ? 0x1 : 0x0))
  t993 = zext<?>(v10626)
  t994 = (v10627 | v9719)
  t995 = (((v7237 == 1) ? 0x1 : 0x0) | (extract<7:0>(v7188) ^ 0x1))
  t996 = zext<?>(v10640)
  t997 = (v10641 & v10632)
  t998 = (v10644 & 0x1)
  t999 = (((v7442 == 1) ? 0x1 : 0x0) | (extract<7:0>(v7188) ^ 0x1))
  t1000 = zext<?>(v10688)
  t1001 = (v10689 & v10662)
  t1002 = extract<63:56>(v10700)
  t1003 = extract<55:48>(v10700)
  t1004 = extract<47:40>(v10700)
  t1005 = extract<39:32>(v10700)
  t1006 = extract<31:24>(v10692)
  t1007 = extract<23:16>(v10692)
  t1008 = extract<15:8>(v10692)
  t1009 = extract<63:56>(v10724)
  t1010 = extract<55:48>(v10724)
  t1011 = extract<47:40>(v10724)
  t1012 = extract<39:32>(v10724)
  t1013 = extract<31:24>(v10724)
  t1014 = extract<23:16>(v10724)
  t1015 = extract<15:8>(v10724)
  t1016 = extract<31:0>(v10859)
  t1017 = extract<63:56>(v11204)
  t1018 = extract<55:48>(v11204)
  t1019 = extract<47:40>(v11204)
  t1020 = extract<39:32>(v11204)
  t1021 = extract<31:24>(v11204)
  t1022 = extract<23:16>(v11204)
  t1023 = extract<15:8>(v11204)
  t1024 = extract<63:56>(v11186)
  t1025 = extract<55:48>(v11186)
  t1026 = extract<47:40>(v11186)
  t1027 = extract<39:32>(v11186)
  t1028 = extract<31:24>(v11186)
  t1029 = extract<23:16>(v11186)
  t1030 = extract<15:8>(v11186)
  t1031 = extract<63:56>(v11247)
  t1032 = extract<55:48>(v11247)
  t1033 = extract<47:40>(v11247)
  t1034 = extract<39:32>(v11247)
  t1035 = extract<31:24>(v11247)
  t1036 = extract<23:16>(v11247)
  t1037 = extract<15:8>(v11247)
  t1038 = extract<63:56>(v11489)
  t1039 = extract<55:48>(v11489)
  t1040 = extract<47:40>(v11489)
  t1041 = extract<39:32>(v11489)
  t1042 = extract<31:24>(v11489)
  t1043 = extract<23:16>(v11489)
  t1044 = extract<15:8>(v11489)
  t1045 = extract<63:56>(v11771)
  t1046 = extract<55:48>(v11771)
  t1047 = extract<47:40>(v11771)
  t1048 = extract<39:32>(v11771)
  t1049 = extract<31:24>(v11771)
  t1050 = extract<23:16>(v11771)
  t1051 = extract<15:8>(v11771)
  t1052 = extract<63:56>(v11955)
  t1053 = extract<55:48>(v11955)
  t1054 = extract<47:40>(v11955)
  t1055 = extract<39:32>(v11955)
  t1056 = extract<31:24>(v11955)
  t1057 = extract<23:16>(v11955)
  t1058 = extract<15:8>(v11955)
  t1059 = extract<63:56>(v11992)
  t1060 = extract<55:48>(v11992)
  t1061 = extract<47:40>(v11992)
  t1062 = extract<39:32>(v11992)
  t1063 = extract<31:24>(v11992)
  t1064 = extract<23:16>(v11992)
  t1065 = extract<15:8>(v11992)
  t1066 = extract<63:56>(v12031)
  t1067 = extract<55:48>(v12031)
  t1068 = extract<47:40>(v12031)
  t1069 = extract<39:32>(v12031)
  t1070 = extract<31:24>(v12031)
  t1071 = extract<23:16>(v12031)
  t1072 = extract<15:8>(v12031)
  t1073 = extract<63:56>(v12168)
  t1074 = extract<55:48>(v12168)
  t1075 = extract<47:40>(v12168)
  t1076 = extract<39:32>(v12168)
  t1077 = extract<31:24>(v12168)
  t1078 = extract<23:16>(v12168)
  t1079 = extract<15:8>(v12168)
  t1080 = extract<63:56>(v12176)
  t1081 = extract<55:48>(v12176)
  t1082 = extract<47:40>(v12176)
  t1083 = extract<39:32>(v12176)
  t1084 = extract<31:24>(v12176)
  t1085 = extract<23:16>(v12176)
  t1086 = extract<15:8>(v12176)
  t1087 = extract<63:56>(v12208)
  t1088 = extract<55:48>(v12208)
  t1089 = extract<47:40>(v12208)
  t1090 = extract<39:32>(v12208)
  t1091 = extract<31:24>(v12208)
  t1092 = extract<23:16>(v12208)
  t1093 = extract<15:8>(v12208)
  t1094 = extract<63:56>(v12206)
  t1095 = extract<55:48>(v12206)
  t1096 = extract<47:40>(v12206)
  t1097 = extract<39:32>(v12206)
  t1098 = extract<31:24>(v12206)
  t1099 = extract<23:16>(v12206)
  t1100 = extract<15:8>(v12206)
  t1101 = extract<7:0>(v12354)
  t1102 = (0x2 * extract<7:0>(v12354))
  t1103 = (0x3 * extract<7:0>(v12354))
  t1104 = (0x4 * extract<7:0>(v12354))
  t1105 = (0x5 * extract<7:0>(v12354))
  t1106 = (0x6 * extract<7:0>(v12354))
  t1107 = (0x7 * extract<7:0>(v12354))
  t1108 = (0x8 * extract<7:0>(v12354))
  t1109 = (0x9 * extract<7:0>(v12354))
  t1110 = (0xa * extract<7:0>(v12354))
  t1111 = (0xb * extract<7:0>(v12354))
  t1112 = (0xc * extract<7:0>(v12354))
  t1113 = (0xd * extract<7:0>(v12354))
  t1114 = (0xe * extract<7:0>(v12354))
  t1115 = (0xf * extract<7:0>(v12354))
  t1116 = (0x10 * extract<7:0>(v12354))
  t1117 = (0x11 * extract<7:0>(v12354))
  t1118 = (0x12 * extract<7:0>(v12354))
  t1119 = (0x13 * extract<7:0>(v12354))
  t1120 = (0x14 * extract<7:0>(v12354))
  t1121 = (0x15 * extract<7:0>(v12354))
  t1122 = (0x16 * extract<7:0>(v12354))
  t1123 = (0x17 * extract<7:0>(v12354))
  t1124 = (0x18 * extract<7:0>(v12354))
  t1125 = (0x19 * extract<7:0>(v12354))
  t1126 = (0x1a * extract<7:0>(v12354))
  t1127 = (0x1b * extract<7:0>(v12354))
  t1128 = (0x1c * extract<7:0>(v12354))
  t1129 = (0x1d * extract<7:0>(v12354))
  t1130 = (0x1e * extract<7:0>(v12354))
  t1131 = (0x1f * extract<7:0>(v12354))
  t1132 = (0x20 * extract<7:0>(v12354))
  t1133 = (0x21 * extract<7:0>(v12354))
  t1134 = (0x22 * extract<7:0>(v12354))
  t1135 = (0x23 * extract<7:0>(v12354))
  t1136 = (0x24 * extract<7:0>(v12354))
  t1137 = (0x25 * extract<7:0>(v12354))
  t1138 = (0x26 * extract<7:0>(v12354))
  t1139 = (0x27 * extract<7:0>(v12354))
  t1140 = (0x28 * extract<7:0>(v12354))
  t1141 = (0x29 * extract<7:0>(v12354))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14119ef3a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413bb7e3: mov rbp, rsp
    rbp = v2770;

    // 0x1413bb7ed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413bb7f5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413bb807: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413bb813: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413bb81b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413bb846: mov rsi, rcx
    rsi = v2879;

    // 0x1413bb849: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413bb869: mov rdx, r9
    rdx = v2844;

    // 0x1413bb87f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1413bb88b: mov r10, rsi
    r10 = v2881;

    // 0x1413bb88e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1413bb89d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1413bb8c7: mov rdx, rax
    rdx = v2991;

    // 0x1413bb8f8: seta bl
    rbx = t1;

    // 0x1413bb92c: imul rcx, rdx
    rcx = v3011;

    // 0x1413bb965: add r11, rdi
    r11 = v3158;

    // 0x1413bb989: imul rcx, rdx
    rcx = v3219;

    // 0x1413bb9b7: add rsi, rdx
    rsi = v3274;

    // 0x1413bb9ca: mov rcx, r14
    rcx = v2935;

    // 0x1413bb9e9: mov rax, r13
    rax = v3356;

    // 0x1413bb9f7: mov rcx, rdx
    rcx = v3369;

    // 0x1413bb9fe: add rcx, rsi
    rcx = v3341;

    // 0x1413bba08: mov r12, rcx
    r12 = v3382;

    // 0x1413bba0b: add rcx, rax
    rcx = v3362;

    // 0x1413bba49: mov r8, rcx
    r8 = v3403;

    // 0x1413bba8f: mov r14, qword ptr [rbp - 0x50]
    r14 = v2935;

    // 0x1413bbaa8: mov rax, r14
    rax = v3614;

    // 0x1413bbabc: mov rax, rsi
    rax = v3420;

    // 0x1413bbb3d: mov r11, rcx
    r11 = v3882;

    // 0x1413bbb51: mov r12, qword ptr [rbp - 0x80]
    r12 = v2831;

    // 0x1413bbb55: mov rsi, r12
    rsi = v3929;

    // 0x1413bbb58: xor rsi, rdx
    rsi = t2;

    // 0x1413bbb5b: imul rsi, rdx
    rsi = t3;

    // 0x1413bbb5f: mov rcx, rsi
    rcx = v3940;

    // 0x1413bbb62: shr rcx, 0x3c
    rcx = t4;

    // 0x1413bbb66: mov rdi, rsi
    rdi = v3940;

    // 0x1413bbb69: shr rdi, 0x20
    rdi = t5;

    // 0x1413bbb6d: shr rdi, cl
    rdi = t6;

    // 0x1413bbb7d: xor rdi, rsi
    rdi = t7;

    // 0x1413bbb80: imul rdi, rdx
    rdi = t8;

    // 0x1413bbb8e: mov rdx, r12
    rdx = v3929;

    // 0x1413bbb91: mov r14, r12
    r14 = v3929;

    // 0x1413bbb94: xor rdx, rax
    rdx = t9;

    // 0x1413bbb97: imul rdx, rax
    rdx = t10;

    // 0x1413bbb9b: mov rcx, rdx
    rcx = v4003;

    // 0x1413bbb9e: shr rcx, 0x3c
    rcx = t11;

    // 0x1413bbba2: mov r10, rdx
    r10 = v4003;

    // 0x1413bbba5: shr r10, 0x20
    r10 = t12;

    // 0x1413bbba9: shr r10, cl
    r10 = t13;

    // 0x1413bbbb6: mov r8, r12
    r8 = v3929;

    // 0x1413bbbb9: xor r8, rsi
    r8 = t14;

    // 0x1413bbbbc: imul r8, rsi
    r8 = t15;

    // 0x1413bbbc0: mov rcx, r8
    rcx = v4043;

    // 0x1413bbbc3: shr rcx, 0x3c
    rcx = t16;

    // 0x1413bbbc7: mov r9, r8
    r9 = v4043;

    // 0x1413bbbca: shr r9, 0x20
    r9 = t17;

    // 0x1413bbbce: shr r9, cl
    r9 = t18;

    // 0x1413bbbd1: xor r10, rdx
    r10 = t19;

    // 0x1413bbbd4: imul r10, rax
    r10 = t20;

    // 0x1413bbbd8: xor r9, r8
    r9 = t21;

    // 0x1413bbbdb: imul r9, rsi
    r9 = t22;

    // 0x1413bbbdf: xor r9, rdi
    r9 = t23;

    // 0x1413bbbec: xor rdx, r9
    rdx = t24;

    // 0x1413bbbf9: mov rsi, r12
    rsi = v3929;

    // 0x1413bbbfc: xor rsi, rax
    rsi = t25;

    // 0x1413bbbff: imul rsi, rax
    rsi = t26;

    // 0x1413bbc03: mov rcx, rsi
    rcx = v4121;

    // 0x1413bbc06: shr rcx, 0x3c
    rcx = t27;

    // 0x1413bbc0a: mov r8, rsi
    r8 = v4121;

    // 0x1413bbc0d: shr r8, 0x20
    r8 = t28;

    // 0x1413bbc11: shr r8, cl
    r8 = t29;

    // 0x1413bbc14: xor r8, rsi
    r8 = t30;

    // 0x1413bbc17: imul r8, rax
    r8 = t31;

    // 0x1413bbc1b: xor r8, rdi
    r8 = t32;

    // 0x1413bbc28: xor rcx, r8
    rcx = t33;

    // 0x1413bbc2b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2941;

    // 0x1413bbc33: add rbx, r11
    rbx = v3914;

    // 0x1413bbc3d: xor r10, rdi
    r10 = t34;

    // 0x1413bbc51: add rsi, r10
    rsi = t35;

    // 0x1413bbc56: or rcx, rdx
    rcx = t36;

    // 0x1413bbc59: sete al
    rax = t37;

    // 0x1413bbc66: mov r8, r14
    r8 = v3994;

    // 0x1413bbc69: xor r8, rdx
    r8 = t38;

    // 0x1413bbc6c: imul r8, rdx
    r8 = t39;

    // 0x1413bbc70: mov rcx, r8
    rcx = v4257;

    // 0x1413bbc73: shr rcx, 0x3c
    rcx = t40;

    // 0x1413bbc77: mov r9, r8
    r9 = v4257;

    // 0x1413bbc7a: shr r9, 0x20
    r9 = t41;

    // 0x1413bbc7e: shr r9, cl
    r9 = t42;

    // 0x1413bbc81: xor r9, r8
    r9 = t43;

    // 0x1413bbc84: imul r9, rdx
    r9 = t44;

    // 0x1413bbc88: xor r9, rdi
    r9 = t45;

    // 0x1413bbc9a: sete dl
    rdx = t46;

    // 0x1413bbc9d: mov r9, rdx
    r9 = v4321;

    // 0x1413bbcaa: mov r11, qword ptr [rbp - 0x18]
    r11 = v2818;

    // 0x1413bbcae: mov r8, r11
    r8 = v4327;

    // 0x1413bbcb8: mov rcx, r8
    rcx = v4338;

    // 0x1413bbcbf: mov rdi, r8
    rdi = v4338;

    // 0x1413bbcc6: shr rdi, cl
    rdi = v4353;

    // 0x1413bbcc9: and r9d, eax
    r9 = t47;

    // 0x1413bbccc: mov r10, r9
    r10 = v4368;

    // 0x1413bbce7: mov r8, r11
    r8 = v4327;

    // 0x1413bbcf1: mov rcx, r8
    rcx = v4410;

    // 0x1413bbcf8: mov rax, r8
    rax = v4410;

    // 0x1413bbd16: mov r8, r11
    r8 = v4327;

    // 0x1413bbd20: mov rcx, r8
    rcx = v4468;

    // 0x1413bbd27: mov r9, r8
    r9 = v4468;

    // 0x1413bbd55: imul rsi, r10
    rsi = t48;

    // 0x1413bbd72: sub r8, rsi
    r8 = t49;

    // 0x1413bbd90: mov r9, r11
    r9 = v4327;

    // 0x1413bbd9a: mov rcx, r9
    rcx = v4606;

    // 0x1413bbda1: mov r10, r9
    r10 = v4606;

    // 0x1413bbdda: mov r9, rcx
    r9 = v4688;

    // 0x1413bbdeb: mov r10, r11
    r10 = v4327;

    // 0x1413bbdf5: mov rcx, r10
    rcx = v4719;

    // 0x1413bbdfc: mov rdx, r10
    rdx = v4719;

    // 0x1413bbe17: add r8, rsi
    r8 = v4533;

    // 0x1413bbe1a: mov rax, rdx
    rax = v4759;

    // 0x1413bbe1d: sub rax, r8
    rax = t50;

    // 0x1413bbe2a: add rdi, rax
    rdi = t51;

    // 0x1413bbe37: mov rbx, r14
    rbx = v3994;

    // 0x1413bbe3a: mov rsi, r14
    rsi = v3994;

    // 0x1413bbe3d: xor rsi, rax
    rsi = t52;

    // 0x1413bbe40: imul rsi, rax
    rsi = t53;

    // 0x1413bbe44: mov rcx, rsi
    rcx = v4818;

    // 0x1413bbe47: shr rcx, 0x3c
    rcx = t54;

    // 0x1413bbe4b: mov rdx, rsi
    rdx = v4818;

    // 0x1413bbe4e: shr rdx, 0x20
    rdx = t55;

    // 0x1413bbe52: shr rdx, cl
    rdx = t56;

    // 0x1413bbe59: add rdi, r8
    rdi = v4777;

    // 0x1413bbe5c: mov r10, rdi
    r10 = v4851;

    // 0x1413bbe5f: xor rdx, rsi
    rdx = t57;

    // 0x1413bbe62: imul rdx, rax
    rdx = t58;

    // 0x1413bbe70: mov r8, r14
    r8 = v3994;

    // 0x1413bbe73: xor r8, rsi
    r8 = t59;

    // 0x1413bbe76: imul r8, rsi
    r8 = t60;

    // 0x1413bbe7a: mov rcx, r8
    rcx = v4883;

    // 0x1413bbe7d: shr rcx, 0x3c
    rcx = t61;

    // 0x1413bbe81: mov rax, r8
    rax = v4883;

    // 0x1413bbe84: shr rax, 0x20
    rax = t62;

    // 0x1413bbe88: shr rax, cl
    rax = t63;

    // 0x1413bbe8b: xor rax, r8
    rax = t64;

    // 0x1413bbe8e: imul rax, rsi
    rax = t65;

    // 0x1413bbe92: xor rdx, rax
    rdx = t66;

    // 0x1413bbe9f: mov r8, r14
    r8 = v3994;

    // 0x1413bbea2: xor r8, rsi
    r8 = t67;

    // 0x1413bbea5: imul r8, rsi
    r8 = t68;

    // 0x1413bbea9: mov rcx, r8
    rcx = v4941;

    // 0x1413bbeac: shr rcx, 0x3c
    rcx = t69;

    // 0x1413bbeb0: mov r9, r8
    r9 = v4941;

    // 0x1413bbeb3: shr r9, 0x20
    r9 = t70;

    // 0x1413bbeb7: shr r9, cl
    r9 = t71;

    // 0x1413bbec4: xor rcx, rdx
    rcx = t72;

    // 0x1413bbec7: xor r9, r8
    r9 = t73;

    // 0x1413bbeca: imul r9, rsi
    r9 = t74;

    // 0x1413bbece: xor r9, rax
    r9 = t75;

    // 0x1413bbedb: xor rsi, r9
    rsi = t76;

    // 0x1413bbeee: mov dil, byte ptr [rbp - 0x10]
    rdi = t77;

    // 0x1413bbeff: mov r11, r10
    r11 = v4859;

    // 0x1413bbf02: sub r8, r10
    r8 = t78;

    // 0x1413bbf10: or rsi, rcx
    rsi = t79;

    // 0x1413bbf1a: sete dl
    rdx = t80;

    // 0x1413bbf27: mov r9, r14
    r9 = v3994;

    // 0x1413bbf2a: xor r9, rsi
    r9 = t81;

    // 0x1413bbf2d: imul r9, rsi
    r9 = t82;

    // 0x1413bbf31: mov rcx, r9
    rcx = v5101;

    // 0x1413bbf34: shr rcx, 0x3c
    rcx = t83;

    // 0x1413bbf38: mov r10, r9
    r10 = v5101;

    // 0x1413bbf3b: shr r10, 0x20
    r10 = t84;

    // 0x1413bbf3f: shr r10, cl
    r10 = t85;

    // 0x1413bbf42: xor r10, r9
    r10 = t86;

    // 0x1413bbf45: imul r10, rsi
    r10 = t87;

    // 0x1413bbf4c: xor r10, rax
    r10 = t88;

    // 0x1413bbf5b: xor rsi, r10
    rsi = t89;

    // 0x1413bbf65: sete cl
    rcx = t90;

    // 0x1413bbf68: mov rdi, rcx
    rdi = v5182;

    // 0x1413bbf75: mov r10, r14
    r10 = v3994;

    // 0x1413bbf78: xor r10, rsi
    r10 = t91;

    // 0x1413bbf7b: imul r10, rsi
    r10 = t92;

    // 0x1413bbf7f: mov rcx, r10
    rcx = v5197;

    // 0x1413bbf82: shr rcx, 0x3c
    rcx = t93;

    // 0x1413bbf86: mov r9, r10
    r9 = v5197;

    // 0x1413bbf89: shr r9, 0x20
    r9 = t94;

    // 0x1413bbf8d: shr r9, cl
    r9 = t95;

    // 0x1413bbf95: mov rdx, rdi
    rdx = v5228;

    // 0x1413bbf9c: xor r9, r10
    r9 = t96;

    // 0x1413bbf9f: imul r9, rsi
    r9 = t97;

    // 0x1413bbfa3: xor r9, rax
    r9 = t98;

    // 0x1413bbfad: mov rax, r9
    rax = v5259;

    // 0x1413bbfb0: sub rax, r11
    rax = t99;

    // 0x1413bbfb3: mov r14, r11
    r14 = v5043;

    // 0x1413bbfba: sub rax, r8
    rax = v5279;

    // 0x1413bbfc7: mov r10, rbx
    r10 = v4807;

    // 0x1413bbfca: xor r10, rsi
    r10 = t100;

    // 0x1413bbfcd: imul r10, rsi
    r10 = t101;

    // 0x1413bbfd1: mov rcx, r10
    rcx = v5319;

    // 0x1413bbfd4: shr rcx, 0x3c
    rcx = t102;

    // 0x1413bbfd8: mov r13, r10
    r13 = v5319;

    // 0x1413bbfdb: shr r13, 0x20
    r13 = t103;

    // 0x1413bbfdf: shr r13, cl
    r13 = t104;

    // 0x1413bbfec: add rdi, rax
    rdi = t105;

    // 0x1413bbfef: xor r13, r10
    r13 = t106;

    // 0x1413bbff2: imul r13, rsi
    r13 = t107;

    // 0x1413bc000: mov r10, rbx
    r10 = v4807;

    // 0x1413bc003: xor r10, rsi
    r10 = t108;

    // 0x1413bc006: imul r10, rsi
    r10 = t109;

    // 0x1413bc00a: mov rcx, r10
    rcx = v5380;

    // 0x1413bc00d: shr rcx, 0x3c
    rcx = t110;

    // 0x1413bc011: mov rax, r10
    rax = v5380;

    // 0x1413bc014: shr rax, 0x20
    rax = t111;

    // 0x1413bc018: shr rax, cl
    rax = t112;

    // 0x1413bc01b: xor rax, r10
    rax = t113;

    // 0x1413bc01e: imul rax, rsi
    rax = t114;

    // 0x1413bc022: xor rax, r13
    rax = t115;

    // 0x1413bc02f: mov r10, rbx
    r10 = v4807;

    // 0x1413bc032: xor r10, rsi
    r10 = t116;

    // 0x1413bc035: imul r10, rsi
    r10 = t117;

    // 0x1413bc039: mov rcx, r10
    rcx = v5438;

    // 0x1413bc03c: shr rcx, 0x3c
    rcx = t118;

    // 0x1413bc040: mov r11, r10
    r11 = v5438;

    // 0x1413bc043: shr r11, 0x20
    r11 = t119;

    // 0x1413bc047: shr r11, cl
    r11 = t120;

    // 0x1413bc054: xor rcx, rax
    rcx = t121;

    // 0x1413bc057: xor r11, r10
    r11 = t122;

    // 0x1413bc05a: imul r11, rsi
    r11 = t123;

    // 0x1413bc05e: xor r11, r13
    r11 = t124;

    // 0x1413bc06b: xor r10, r11
    r10 = t125;

    // 0x1413bc072: mov rsi, r12
    rsi = v4177;

    // 0x1413bc07f: add r9, r14
    r9 = v5287;

    // 0x1413bc08c: sub rdx, r9
    rdx = t126;

    // 0x1413bc09b: or r10, rcx
    r10 = t127;

    // 0x1413bc0a8: mov rax, qword ptr [rbp - 0x30]
    rax = v3181;

    // 0x1413bc0b4: sete r10b
    r10 = t128;

    // 0x1413bc0c2: mov rax, rbx
    rax = v4807;

    // 0x1413bc0c5: xor rax, r11
    rax = t129;

    // 0x1413bc0c8: imul rax, r11
    rax = t130;

    // 0x1413bc0cc: mov rcx, rax
    rcx = v5592;

    // 0x1413bc0cf: shr rcx, 0x3c
    rcx = t131;

    // 0x1413bc0d3: mov r15, rax
    r15 = v5592;

    // 0x1413bc0d6: shr r15, 0x20
    r15 = t132;

    // 0x1413bc0da: shr r15, cl
    r15 = t133;

    // 0x1413bc0e7: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3286;

    // 0x1413bc0ee: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4183;

    // 0x1413bc0f9: and r10b, sil
    r10 = t134;

    // 0x1413bc0fc: xor r15, rax
    r15 = t135;

    // 0x1413bc0ff: imul r15, r11
    r15 = t136;

    // 0x1413bc103: xor r15, r13
    r15 = t137;

    // 0x1413bc116: sete r11b
    r11 = t138;

    // 0x1413bc124: xor rbx, rsi
    rbx = t139;

    // 0x1413bc127: imul rbx, rsi
    rbx = t140;

    // 0x1413bc12b: mov rcx, rbx
    rcx = v5691;

    // 0x1413bc12e: shr rcx, 0x3c
    rcx = t141;

    // 0x1413bc132: mov r15, rbx
    r15 = v5691;

    // 0x1413bc135: shr r15, 0x20
    r15 = t142;

    // 0x1413bc139: shr r15, cl
    r15 = t143;

    // 0x1413bc143: xor r15, rbx
    r15 = t144;

    // 0x1413bc146: imul r15, rsi
    r15 = t145;

    // 0x1413bc14a: xor r15, r13
    r15 = t146;

    // 0x1413bc14d: sub r15, qword ptr [rbp - 0x60]
    r15 = t147;

    // 0x1413bc151: sub r15, r8
    r15 = v5747;

    // 0x1413bc154: sub r15, rdi
    r15 = v5755;

    // 0x1413bc157: sub r15, rdx
    r15 = v5763;

    // 0x1413bc164: add rax, r15
    rax = t148;

    // 0x1413bc167: add r9, qword ptr [rbp - 0x58]
    r9 = t149;

    // 0x1413bc16b: add r9, rdx
    r9 = v5789;

    // 0x1413bc172: add r9, rax
    r9 = v5797;

    // 0x1413bc17f: mov r14, qword ptr [rbp - 0x68]
    r14 = v2846;

    // 0x1413bc186: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2883;

    // 0x1413bc18a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1413bc18e: sub rcx, rdi
    rcx = t150;

    // 0x1413bc191: add rcx, rax
    rcx = t151;

    // 0x1413bc19e: add rdx, rcx
    rdx = t152;

    // 0x1413bc1a1: mov r15, qword ptr [rbp - 0x20]
    r15 = v4688;

    // 0x1413bc1a5: or r15, qword ptr [rbp - 0x28]
    r15 = v4548;

    // 0x1413bc1ad: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5228;

    // 0x1413bc1b1: or rsi, qword ptr [rbp - 0x18]
    rsi = v5053;

    // 0x1413bc1bf: imul rax, rdi
    rax = t153;

    // 0x1413bc1c3: mov rcx, rdi
    rcx = v5830;

    // 0x1413bc1c6: sub rax, rdx
    rax = v5882;

    // 0x1413bc1cd: mov r12, rsi
    r12 = v5873;

    // 0x1413bc1d0: add rax, rdx
    rax = v5867;

    // 0x1413bc1dd: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2969;

    // 0x1413bc1e4: mov rdi, rbx
    rdi = v5912;

    // 0x1413bc1ea: add rdi, rdi
    rdi = v5916;

    // 0x1413bc1ed: add rdx, rbx
    rdx = v5910;

    // 0x1413bc1f0: mov r8, rdx
    r8 = v5931;

    // 0x1413bc1f3: sub rdx, rdi
    rdx = v5931;

    // 0x1413bc200: mov r10, rbx
    r10 = v5912;

    // 0x1413bc20c: mov rdi, rbx
    rdi = v5912;

    // 0x1413bc21d: mov r13, rbx
    r13 = v5990;

    // 0x1413bc233: lea r8, [rax + rcx]
    r8 = v5886;

    // 0x1413bc23a: mov r10, rax
    r10 = v6049;

    // 0x1413bc23d: sub r10, rcx
    r10 = t154;

    // 0x1413bc24d: add rdi, r10
    rdi = t155;

    // 0x1413bc250: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5538;

    // 0x1413bc258: add r8, rdi
    r8 = v6047;

    // 0x1413bc25b: sub rax, rdi
    rax = v6049;

    // 0x1413bc262: add rax, r8
    rax = v6104;

    // 0x1413bc265: mov rdx, r11
    rdx = v5722;

    // 0x1413bc268: or rdx, rcx
    rdx = v6098;

    // 0x1413bc26b: mov r10, rdx
    r10 = v6134;

    // 0x1413bc272: mov rdi, rcx
    rdi = v6098;

    // 0x1413bc280: mov r8, qword ptr [rbp - 0x88]
    r8 = v5164;

    // 0x1413bc287: or r8, qword ptr [rbp - 0x90]
    r8 = t156;

    // 0x1413bc28e: setne bl
    rbx = t157;

    // 0x1413bc291: or bl, cl
    rbx = t158;

    // 0x1413bc293: and bl, dl
    rbx = t159;

    // 0x1413bc295: movzx edx, bl
    rdx = t160;

    // 0x1413bc298: or rdx, r10
    rdx = v6196;

    // 0x1413bc2a5: imul r8, rdx
    r8 = t161;

    // 0x1413bc2b3: add rbx, r8
    rbx = t162;

    // 0x1413bc2b6: imul rbx, qword ptr [rbp - 0xf0]
    rbx = t163;

    // 0x1413bc2c7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4664;

    // 0x1413bc2df: lea rsi, [r10 + r9 + 0x863b6]
    rsi = t164;

    // 0x1413bc2eb: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1413bc300: setne al
    rax = t165;

    // 0x1413bc310: or al, cl
    rax = t165;

    // 0x1413bc312: and al, r8b
    rax = t165;

    // 0x1413bc318: mov r14, r12
    r14 = v5900;

    // 0x1413bc31b: or rcx, r12
    rcx = v6320;

    // 0x1413bc31e: mov rax, qword ptr [rbp - 0x50]
    rax = v2935;

    // 0x1413bc322: mov r8, rax
    r8 = v6331;

    // 0x1413bc325: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3882;

    // 0x1413bc32f: mov rbx, r8
    rbx = v6337;

    // 0x1413bc332: imul rbx, rcx
    rbx = v6345;

    // 0x1413bc354: add rsi, r13
    rsi = v6377;

    // 0x1413bc357: sub r8, r13
    r8 = v6383;

    // 0x1413bc35e: add r8, rsi
    r8 = v6391;

    // 0x1413bc3d4: or r8, rax
    r8 = v6616;

    // 0x1413bc3e5: imul r12, r8
    r12 = v6627;

    // 0x1413bc3e9: mov r13, r8
    r13 = v6618;

    // 0x1413bc3ec: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4368;

    // 0x1413bc3f3: imul r13, r9
    r13 = v6635;

    // 0x1413bc405: imul rsi, r13
    rsi = t166;

    // 0x1413bc409: add rsi, r12
    rsi = t167;

    // 0x1413bc40c: imul r8, rax
    r8 = v6641;

    // 0x1413bc410: imul r13, rbx
    r13 = t168;

    // 0x1413bc414: add r13, r8
    r13 = t169;

    // 0x1413bc421: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2943;

    // 0x1413bc428: imul rax, r8
    rax = t170;

    // 0x1413bc42c: add r8, r13
    r8 = t171;

    // 0x1413bc42f: add rax, r13
    rax = t172;

    // 0x1413bc436: add rsi, r15
    rsi = v6649;

    // 0x1413bc439: sub rax, r15
    rax = v6689;

    // 0x1413bc43c: sub r8, r15
    r8 = v6681;

    // 0x1413bc443: mov r15, r14
    r15 = v6322;

    // 0x1413bc446: add rsi, rax
    rsi = v6701;

    // 0x1413bc449: sub r8, rax
    r8 = v6717;

    // 0x1413bc44c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6134;

    // 0x1413bc454: add r8, rsi
    r8 = v6731;

    // 0x1413bc46f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2956;

    // 0x1413bc476: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5566;

    // 0x1413bc47a: sub rcx, rsi
    rcx = v6804;

    // 0x1413bc47d: imul rax, rcx
    rax = v6808;

    // 0x1413bc481: add rax, rsi
    rax = v6816;

    // 0x1413bc495: add rax, qword ptr [rbp - 0xd8]
    rax = t173;

    // 0x1413bc49c: imul rax, r9
    rax = t174;

    // 0x1413bc4a0: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x1413bc4a4: lea rcx, [r11 + rax]
    rcx = t175;

    // 0x1413bc4b2: sub rsi, rcx
    rsi = t176;

    // 0x1413bc4b5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4688;

    // 0x1413bc4bd: add rax, rsi
    rax = v6849;

    // 0x1413bc4ca: sub r8, rax
    r8 = t177;

    // 0x1413bc4d2: mov r14, qword ptr [rbp - 0x98]
    r14 = v5259;

    // 0x1413bc4d9: sub r14, rax
    r14 = t178;

    // 0x1413bc4dc: sub r14, r8
    r14 = v6897;

    // 0x1413bc4e9: add rax, r14
    rax = t179;

    // 0x1413bc4f1: add rsi, rcx
    rsi = v6855;

    // 0x1413bc4f4: add rsi, r8
    rsi = v6927;

    // 0x1413bc501: add rcx, rsi
    rcx = t180;

    // 0x1413bc504: add rcx, rax
    rcx = v6945;

    // 0x1413bc529: imul r10, r9
    r10 = t181;

    // 0x1413bc537: imul rcx, r9
    rcx = t182;

    // 0x1413bc545: add rax, rcx
    rax = t183;

    // 0x1413bc54d: sub rcx, rax
    rcx = v7007;

    // 0x1413bc55a: add rsi, rcx
    rsi = t184;

    // 0x1413bc561: sub rcx, rsi
    rcx = v7025;

    // 0x1413bc56e: add r8, rcx
    r8 = t185;

    // 0x1413bc575: sub rcx, r8
    rcx = v7047;

    // 0x1413bc582: add r9, rcx
    r9 = t186;

    // 0x1413bc589: add r10, qword ptr [rbp - 0x48]
    r10 = t187;

    // 0x1413bc58d: add r10, rax
    r10 = v7091;

    // 0x1413bc590: add r10, rsi
    r10 = v7099;

    // 0x1413bc593: add r10, r8
    r10 = v7107;

    // 0x1413bc596: add r10, r9
    r10 = v7115;

    // 0x1413bc5a3: add rax, r10
    rax = t188;

    // 0x1413bc5a6: add rax, qword ptr [rbp - 0x40]
    rax = t189;

    // 0x1413bc5aa: mov r12, rdx
    r12 = v6260;

    // 0x1413bc5b4: pop rbp
    rbp = v2057;

    // 0x14280d2d3: mov rbp, rsp
    rbp = v7164;

    // 0x14280d2dd: mov rax, qword ptr [r12 + 0xa8]
    rax = v6221;

    // 0x14280d2e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v6953;

    // 0x14280d2f7: xor r8, r15
    r8 = t190;

    // 0x14280d301: mov rcx, rdx
    rcx = v7199;

    // 0x14280d304: mov r11, rdx
    r11 = v7199;

    // 0x14280d307: sub rcx, rax
    rcx = t191;

    // 0x14280d30a: mov rdx, rcx
    rdx = v7205;

    // 0x14280d30d: sub rdx, r8
    rdx = t192;

    // 0x14280d31a: add rsi, rdx
    rsi = t193;

    // 0x14280d32a: setb bl
    rbx = t194;

    // 0x14280d340: seta r14b
    r14 = t195;

    // 0x14280d353: seta dil
    rdi = t196;

    // 0x14280d357: mov r9, rdi
    r9 = v7285;

    // 0x14280d367: setb dl
    rdx = t197;

    // 0x14280d36d: or dl, r14b
    rdx = t198;

    // 0x14280d370: movzx edx, dl
    rdx = t199;

    // 0x14280d373: imul rdx, rsi
    rdx = t200;

    // 0x14280d377: add r8, rax
    r8 = t201;

    // 0x14280d37a: add r8, rdx
    r8 = t202;

    // 0x14280d38b: xor rdx, r15
    rdx = t203;

    // 0x14280d39f: sub rsi, rdx
    rsi = t204;

    // 0x14280d3b3: xor rdx, r15
    rdx = t205;

    // 0x14280d3b6: sub rcx, rdx
    rcx = t206;

    // 0x14280d3b9: mov rdi, rdx
    rdi = v7390;

    // 0x14280d3c6: add rdx, rcx
    rdx = t207;

    // 0x14280d3c9: mov rcx, qword ptr [r12 + 8]
    rcx = v6124;

    // 0x14280d3ce: add rcx, rsi
    rcx = t208;

    // 0x14280d3f9: seta r10b
    r10 = t209;

    // 0x14280d3fd: mov ecx, ebx
    rcx = t210;

    // 0x14280d3ff: or cl, r10b
    rcx = t211;

    // 0x14280d402: movzx ecx, cl
    rcx = t212;

    // 0x14280d405: imul rcx, rdx
    rcx = t213;

    // 0x14280d409: add rdi, rax
    rdi = t214;

    // 0x14280d40c: add rdi, rcx
    rdi = t215;

    // 0x14280d41d: xor rcx, r15
    rcx = t216;

    // 0x14280d42a: add rdx, rcx
    rdx = t217;

    // 0x14280d431: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14280d44d: xor rdx, r15
    rdx = t218;

    // 0x14280d450: add rdx, rcx
    rdx = t219;

    // 0x14280d45d: add r13, rdx
    r13 = t220;

    // 0x14280d46a: xor rsi, r15
    rsi = t221;

    // 0x14280d477: add rdx, rsi
    rdx = t222;

    // 0x14280d47a: mov rbx, r9
    rbx = v7287;

    // 0x14280d47d: imul r13, r9
    r13 = t223;

    // 0x14280d48b: xor rsi, r15
    rsi = t224;

    // 0x14280d48e: add rsi, rcx
    rsi = t225;

    // 0x14280d49b: xor rdi, r15
    rdi = t226;

    // 0x14280d49e: add rdi, rcx
    rdi = t227;

    // 0x14280d4ab: xor r8, r15
    r8 = t228;

    // 0x14280d4ae: add r8, rcx
    r8 = t229;

    // 0x14280d4b1: sub rcx, r13
    rcx = t230;

    // 0x14280d4b4: add rdx, rcx
    rdx = t231;

    // 0x14280d4c1: xor r9, r15
    r9 = t232;

    // 0x14280d4c4: add r9, rcx
    r9 = t233;

    // 0x14280d4c7: add r13, r11
    r13 = t234;

    // 0x14280d4ca: imul rdx, r14
    rdx = t235;

    // 0x14280d4ce: add r13, rdx
    r13 = t236;

    // 0x14280d4d1: sub r9, rdx
    r9 = t237;

    // 0x14280d4de: add rcx, r9
    rcx = t238;

    // 0x14280d4ef: add rcx, rsi
    rcx = t239;

    // 0x14280d4f2: imul rcx, rbx
    rcx = t240;

    // 0x14280d4f6: sub rdi, rcx
    rdi = t241;

    // 0x14280d503: add rdx, rdi
    rdx = t242;

    // 0x14280d506: sub r8, rcx
    r8 = t243;

    // 0x14280d509: add rcx, r11
    rcx = t244;

    // 0x14280d50c: mov r9, r11
    r9 = v7203;

    // 0x14280d50f: imul rdx, r14
    rdx = t245;

    // 0x14280d513: add rcx, rdx
    rcx = t246;

    // 0x14280d51a: sub r8, rdx
    r8 = t247;

    // 0x14280d527: add rcx, r8
    rcx = t248;

    // 0x14280d538: xor rcx, r15
    rcx = t249;

    // 0x14280d545: xor rdx, r15
    rdx = t250;

    // 0x14280d548: sub rdx, rcx
    rdx = t251;

    // 0x14280d555: add r11, rdx
    r11 = t252;

    // 0x14280d55c: imul r11, rbx
    r11 = t253;

    // 0x14280d560: add r11, rcx
    r11 = t254;

    // 0x14280d56d: xor rcx, r15
    rcx = t255;

    // 0x14280d570: sub rcx, r11
    rcx = t256;

    // 0x14280d57d: xor rdx, r15
    rdx = t257;

    // 0x14280d580: sub rdx, r11
    rdx = t258;

    // 0x14280d583: add r11, rax
    r11 = t259;

    // 0x14280d586: sub rax, r9
    rax = t260;

    // 0x14280d593: xor rsi, r15
    rsi = t261;

    // 0x14280d596: add rsi, rax
    rsi = t262;

    // 0x14280d5a3: add rdi, rsi
    rdi = t263;

    // 0x14280d5a6: imul rdi, rbx
    rdi = t264;

    // 0x14280d5aa: add r9, rdi
    r9 = t265;

    // 0x14280d5ad: sub rax, rdi
    rax = t266;

    // 0x14280d5ba: xor rsi, r15
    rsi = t267;

    // 0x14280d5c7: add rdi, rsi
    rdi = t268;

    // 0x14280d5ca: add rdi, rax
    rdi = t269;

    // 0x14280d5d7: xor rsi, r15
    rsi = t270;

    // 0x14280d5da: add rsi, rax
    rsi = t271;

    // 0x14280d5e1: imul rdi, r14
    rdi = t272;

    // 0x14280d5e5: add r9, rdi
    r9 = t273;

    // 0x14280d5ec: sub rsi, rdi
    rsi = t274;

    // 0x14280d5f9: add rax, rsi
    rax = t275;

    // 0x14280d5fc: mov r9, rax
    r9 = v8098;

    // 0x14280d609: add rax, rcx
    rax = t276;

    // 0x14280d60c: imul rax, r14
    rax = t277;

    // 0x14280d610: sub rdx, rax
    rdx = t278;

    // 0x14280d61d: add rcx, rdx
    rcx = t279;

    // 0x14280d620: add r11, rax
    r11 = t280;

    // 0x14280d623: imul rcx, r10
    rcx = t281;

    // 0x14280d627: add r11, rcx
    r11 = t282;

    // 0x14280d62a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6411;

    // 0x14280d632: mov rsi, r8
    rsi = v8160;

    // 0x14280d643: mov rax, rsi
    rax = v8164;

    // 0x14280d649: mov rdi, rax
    rdi = v8175;

    // 0x14280d67e: mov rsi, rax
    rsi = v8233;

    // 0x14280d681: mov r8, rdx
    r8 = v8234;

    // 0x14280d68b: mov rax, qword ptr [rbp - 0x18]
    rax = v7733;

    // 0x14280d68f: imul rax, r10
    rax = t283;

    // 0x14280d697: mov rax, qword ptr [rbp - 0x10]
    rax = v7835;

    // 0x14280d69b: imul rax, r10
    rax = t284;

    // 0x14280d6a3: imul r9, r10
    r9 = t285;

    // 0x14280d6ab: add rsi, rdi
    rsi = v8180;

    // 0x14280d6c5: mov r14, r12
    r14 = v7149;

    // 0x14280d6de: mov rdx, rsi
    rdx = v8310;

    // 0x14280d6eb: mov rcx, rsi
    rcx = v8310;

    // 0x14280d721: mov rax, rsi
    rax = v8310;

    // 0x14280d752: mov r8, qword ptr [r14]
    r8 = v6247;

    // 0x14280d759: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x14280d761: mov r10, qword ptr [r14 + 0x88]
    r10 = v2058;

    // 0x14280d768: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x14280d776: mov r8, qword ptr [r14 + 0x158]
    r8 = v6753;

    // 0x14280d784: mov r8, qword ptr [r14 + 0x170]
    r8 = v6820;

    // 0x14280d79c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7328;

    // 0x14280d7d4: xor rcx, r15
    rcx = t286;

    // 0x14280d7e1: add rax, rcx
    rax = t287;

    // 0x14280d7e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7546;

    // 0x14280d7ee: mov rdi, rdx
    rdi = v8744;

    // 0x14280d7f5: add rax, rcx
    rax = t288;

    // 0x14280d7f8: imul rax, qword ptr [rbp - 0x20]
    rax = t289;

    // 0x14280d807: xor rdx, r15
    rdx = t290;

    // 0x14280d80a: add rdx, rcx
    rdx = t291;

    // 0x14280d80d: sub rdx, rax
    rdx = t292;

    // 0x14280d81a: add rsi, rdx
    rsi = t293;

    // 0x14280d827: xor rdx, r15
    rdx = t294;

    // 0x14280d82a: add rdx, rcx
    rdx = t295;

    // 0x14280d82d: sub rdx, rax
    rdx = t296;

    // 0x14280d830: add rax, rdi
    rax = t297;

    // 0x14280d833: imul rsi, qword ptr [rbp - 0x28]
    rsi = t298;

    // 0x14280d838: add rax, rsi
    rax = t299;

    // 0x14280d83b: sub rdx, rsi
    rdx = t300;

    // 0x14280d848: add rsi, rdx
    rsi = t301;

    // 0x14280d84b: imul rsi, qword ptr [rbp - 0x38]
    rsi = t302;

    // 0x14280d850: add rsi, rax
    rsi = t303;

    // 0x14280d85d: mov rdx, r10
    rdx = v8627;

    // 0x14280d860: xor rdx, rax
    rdx = t304;

    // 0x14280d863: imul rdx, rax
    rdx = t305;

    // 0x14280d867: mov rcx, rdx
    rcx = v8926;

    // 0x14280d86a: shr rcx, 0x3c
    rcx = t306;

    // 0x14280d86e: mov r9, rdx
    r9 = v8926;

    // 0x14280d871: shr r9, 0x20
    r9 = t307;

    // 0x14280d875: shr r9, cl
    r9 = t308;

    // 0x14280d878: xor r9, rdx
    r9 = t309;

    // 0x14280d885: mov r8, r10
    r8 = v8627;

    // 0x14280d888: xor r8, rdi
    r8 = t310;

    // 0x14280d88b: imul r8, rdi
    r8 = t311;

    // 0x14280d88f: mov rcx, r8
    rcx = v8973;

    // 0x14280d892: shr rcx, 0x3c
    rcx = t312;

    // 0x14280d896: mov rdx, r8
    rdx = v8973;

    // 0x14280d899: shr rdx, 0x20
    rdx = t313;

    // 0x14280d89d: shr rdx, cl
    rdx = t314;

    // 0x14280d8a0: imul r9, rax
    r9 = t315;

    // 0x14280d8a4: xor rdx, r8
    rdx = t316;

    // 0x14280d8a7: imul rdx, rdi
    rdx = t317;

    // 0x14280d8ab: xor rdx, r9
    rdx = t318;

    // 0x14280d8b8: mov r8, r10
    r8 = v8627;

    // 0x14280d8bb: xor r8, rdi
    r8 = t319;

    // 0x14280d8be: imul r8, rdi
    r8 = t320;

    // 0x14280d8c2: mov rcx, r8
    rcx = v9035;

    // 0x14280d8c5: shr rcx, 0x3c
    rcx = t321;

    // 0x14280d8c9: mov rbx, r8
    rbx = v9035;

    // 0x14280d8cc: shr rbx, 0x20
    rbx = t322;

    // 0x14280d8d0: shr rbx, cl
    rbx = t323;

    // 0x14280d8dd: add rax, rdx
    rax = t324;

    // 0x14280d8e0: xor rbx, r8
    rbx = t325;

    // 0x14280d8e3: imul rbx, rdi
    rbx = t326;

    // 0x14280d8e7: xor rbx, r9
    rbx = t327;

    // 0x14280d8f4: xor rdx, rbx
    rdx = t328;

    // 0x14280d901: mov r8, r10
    r8 = v8627;

    // 0x14280d904: xor r8, rdi
    r8 = t329;

    // 0x14280d907: imul r8, rdi
    r8 = t330;

    // 0x14280d90b: mov rcx, r8
    rcx = v9112;

    // 0x14280d90e: shr rcx, 0x3c
    rcx = t331;

    // 0x14280d912: mov rbx, r8
    rbx = v9112;

    // 0x14280d915: shr rbx, 0x20
    rbx = t332;

    // 0x14280d919: shr rbx, cl
    rbx = t333;

    // 0x14280d91c: xor rbx, r8
    rbx = t334;

    // 0x14280d91f: imul rbx, rdi
    rbx = t335;

    // 0x14280d923: xor rbx, r9
    rbx = t336;

    // 0x14280d930: xor rcx, rbx
    rcx = t337;

    // 0x14280d936: or rcx, rdx
    rcx = t338;

    // 0x14280d939: sete r12b
    r12 = t339;

    // 0x14280d947: mov rdi, r10
    rdi = v8627;

    // 0x14280d94a: xor rdi, rdx
    rdi = t340;

    // 0x14280d94d: imul rdi, rdx
    rdi = t341;

    // 0x14280d951: mov rcx, rdi
    rcx = v9195;

    // 0x14280d954: shr rcx, 0x3c
    rcx = t342;

    // 0x14280d958: mov r8, rdi
    r8 = v9195;

    // 0x14280d95b: shr r8, 0x20
    r8 = t343;

    // 0x14280d95f: shr r8, cl
    r8 = t344;

    // 0x14280d96c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7497;

    // 0x14280d970: mov r14, qword ptr [rbp - 0x58]
    r14 = v7527;

    // 0x14280d978: xor r8, rdi
    r8 = t345;

    // 0x14280d97b: imul r8, rdx
    r8 = t346;

    // 0x14280d97f: xor r8, r9
    r8 = t347;

    // 0x14280d991: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8263;

    // 0x14280d999: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7806;

    // 0x14280d99d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8280;

    // 0x14280d9a5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8069;

    // 0x14280d9a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8295;

    // 0x14280d9b5: sete dl
    rdx = t348;

    // 0x14280d9b8: mov r9, rdx
    r9 = v9303;

    // 0x14280d9c5: mov rdi, r10
    rdi = v8627;

    // 0x14280d9c8: xor rdi, rdx
    rdi = t349;

    // 0x14280d9cb: imul rdi, rdx
    rdi = t350;

    // 0x14280d9cf: mov rcx, rdi
    rcx = v9318;

    // 0x14280d9d2: shr rcx, 0x3c
    rcx = t351;

    // 0x14280d9d6: mov r8, rdi
    r8 = v9318;

    // 0x14280d9d9: shr r8, 0x20
    r8 = t352;

    // 0x14280d9dd: shr r8, cl
    r8 = t353;

    // 0x14280d9ee: and r9d, r12d
    r9 = t354;

    // 0x14280d9f5: xor r8, rdi
    r8 = t355;

    // 0x14280d9f8: imul r8, rdx
    r8 = t356;

    // 0x14280da06: mov rdi, r10
    rdi = v8627;

    // 0x14280da09: xor rdi, rsi
    rdi = t357;

    // 0x14280da0c: imul rdi, rsi
    rdi = t358;

    // 0x14280da10: mov rcx, rdi
    rcx = v9401;

    // 0x14280da13: shr rcx, 0x3c
    rcx = t359;

    // 0x14280da17: mov rdx, rdi
    rdx = v9401;

    // 0x14280da1a: shr rdx, 0x20
    rdx = t360;

    // 0x14280da1e: shr rdx, cl
    rdx = t361;

    // 0x14280da21: xor rdx, rdi
    rdx = t362;

    // 0x14280da24: imul rdx, rsi
    rdx = t363;

    // 0x14280da28: xor rdx, r8
    rdx = t364;

    // 0x14280da35: mov rdi, r10
    rdi = v8627;

    // 0x14280da38: xor rdi, rsi
    rdi = t365;

    // 0x14280da3b: imul rdi, rsi
    rdi = t366;

    // 0x14280da3f: mov rcx, rdi
    rcx = v9459;

    // 0x14280da42: shr rcx, 0x3c
    rcx = t367;

    // 0x14280da46: mov r11, rdi
    r11 = v9459;

    // 0x14280da49: shr r11, 0x20
    r11 = t368;

    // 0x14280da4d: shr r11, cl
    r11 = t369;

    // 0x14280da5a: xor rcx, rdx
    rcx = t370;

    // 0x14280da5d: xor r11, rdi
    r11 = t371;

    // 0x14280da60: imul r11, rsi
    r11 = t372;

    // 0x14280da64: xor r11, r8
    r11 = t373;

    // 0x14280da71: xor rdx, r11
    rdx = t374;

    // 0x14280da74: imul rax, r9
    rax = t375;

    // 0x14280da78: mov ebx, r15d
    rbx = t376;

    // 0x14280da7b: xor bl, 1
    rbx = t377;

    // 0x14280da81: mov edi, r15d
    rdi = t378;

    // 0x14280da84: mov r9, qword ptr [rbp - 0x20]
    r9 = v7613;

    // 0x14280da88: and edi, r9d
    rdi = t379;

    // 0x14280da99: sub rsi, rax
    rsi = t380;

    // 0x14280da9c: imul rsi, rdi
    rsi = t381;

    // 0x14280daa0: or rdx, rcx
    rdx = t382;

    // 0x14280daa3: sete dl
    rdx = t383;

    // 0x14280dab0: mov r11, r10
    r11 = v8627;

    // 0x14280dab3: xor r11, rdi
    r11 = t384;

    // 0x14280dab6: imul r11, rdi
    r11 = t385;

    // 0x14280daba: mov rcx, r11
    rcx = v9600;

    // 0x14280dabd: shr rcx, 0x3c
    rcx = t386;

    // 0x14280dac1: mov rbx, r11
    rbx = v9600;

    // 0x14280dac4: shr rbx, 0x20
    rbx = t387;

    // 0x14280dac8: shr rbx, cl
    rbx = t388;

    // 0x14280dacb: xor rbx, r11
    rbx = t389;

    // 0x14280dace: imul rbx, rdi
    rbx = t390;

    // 0x14280dad2: mov rdi, r9
    rdi = v9545;

    // 0x14280dad5: and dil, dl
    rdi = t391;

    // 0x14280dad8: xor rbx, r8
    rbx = t392;

    // 0x14280daea: sete dl
    rdx = t393;

    // 0x14280daed: mov r11, rdx
    r11 = v9673;

    // 0x14280daf0: movzx edx, dil
    rdx = t394;

    // 0x14280dafe: xor r10, rdi
    r10 = t395;

    // 0x14280db01: imul r10, rdi
    r10 = t396;

    // 0x14280db05: mov rcx, r10
    rcx = v9690;

    // 0x14280db08: shr rcx, 0x3c
    rcx = t397;

    // 0x14280db0c: mov r9, r10
    r9 = v9690;

    // 0x14280db0f: shr r9, 0x20
    r9 = t398;

    // 0x14280db13: shr r9, cl
    r9 = t399;

    // 0x14280db16: and r11d, edx
    r11 = t400;

    // 0x14280db1d: xor r9, r10
    r9 = t401;

    // 0x14280db20: imul r9, rdi
    r9 = t402;

    // 0x14280db24: xor r9, r8
    r9 = t403;

    // 0x14280db2b: add rsi, rax
    rsi = t404;

    // 0x14280db2e: mov rax, r9
    rax = v9749;

    // 0x14280db31: sub rax, rsi
    rax = t405;

    // 0x14280db3e: add r10, rax
    r10 = t406;

    // 0x14280db41: imul r10, r11
    r10 = t407;

    // 0x14280db45: add r10, rsi
    r10 = t408;

    // 0x14280db52: mov r9, r14
    r9 = v9284;

    // 0x14280db55: mov rax, r14
    rax = v9284;

    // 0x14280db58: xor rax, rsi
    rax = v9807;

    // 0x14280db5f: mov rcx, rax
    rcx = v9820;

    // 0x14280db66: mov rdx, rax
    rdx = v9820;

    // 0x14280db7d: mov r8, r14
    r8 = v9284;

    // 0x14280db80: xor r8, rdi
    r8 = v9856;

    // 0x14280db87: mov rcx, r8
    rcx = v9867;

    // 0x14280db8e: mov rax, r8
    rax = v9867;

    // 0x14280dbb0: mov rdi, r14
    rdi = v9284;

    // 0x14280dbb3: xor rdi, rsi
    rdi = v9918;

    // 0x14280dbba: mov rcx, rdi
    rcx = v9929;

    // 0x14280dbc1: mov r8, rdi
    r8 = v9929;

    // 0x14280dbef: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7266;

    // 0x14280dbf3: mov ebx, edi
    rbx = t409;

    // 0x14280dbf5: and bl, r15b
    rbx = t410;

    // 0x14280dbf8: mov r14, r15
    r14 = v7188;

    // 0x14280dc09: sub r8, r10
    r8 = t411;

    // 0x14280dc0c: movzx esi, bl
    rsi = t412;

    // 0x14280dc13: imul r8, rsi
    r8 = t413;

    // 0x14280dc17: mov rbx, r8
    rbx = v10044;

    // 0x14280dc31: mov rdi, r9
    rdi = v9809;

    // 0x14280dc34: xor rdi, rsi
    rdi = v10066;

    // 0x14280dc3b: mov rcx, rdi
    rcx = v10088;

    // 0x14280dc42: mov r8, rdi
    r8 = v10088;

    // 0x14280dc74: mov rdi, r9
    rdi = v9809;

    // 0x14280dc77: xor rdi, rsi
    rdi = v10154;

    // 0x14280dc7e: mov rcx, rdi
    rcx = v10165;

    // 0x14280dc85: mov r8, rdi
    r8 = v10165;

    // 0x14280dc9f: sub r8, r10
    r8 = t414;

    // 0x14280dca2: sub r8, rbx
    r8 = t415;

    // 0x14280dcb6: add r12, r8
    r12 = t416;

    // 0x14280dcc3: mov r9, qword ptr [rbp - 0x40]
    r9 = v9290;

    // 0x14280dcc7: mov rdi, r9
    rdi = v10260;

    // 0x14280dcca: xor rdi, rax
    rdi = v10258;

    // 0x14280dcd1: mov rcx, rdi
    rcx = v10271;

    // 0x14280dcd8: mov rdx, rdi
    rdx = v10271;

    // 0x14280dcdf: shr rdx, cl
    rdx = v10286;

    // 0x14280dcec: mov r15, r9
    r15 = v10260;

    // 0x14280dcef: xor r15, r8
    r15 = v10300;

    // 0x14280dcf6: mov rcx, r15
    rcx = v10311;

    // 0x14280dcfd: mov rsi, r15
    rsi = v10311;

    // 0x14280dd2f: mov rdi, r9
    rdi = v10260;

    // 0x14280dd32: xor rdi, rdx
    rdi = v10378;

    // 0x14280dd39: mov rcx, rdi
    rcx = v10389;

    // 0x14280dd40: mov r8, rdi
    r8 = v10389;

    // 0x14280dd65: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7469;

    // 0x14280dd69: mov edx, edi
    rdx = t417;

    // 0x14280dd6b: and dl, r14b
    rdx = t418;

    // 0x14280dd6e: lea r14, [rbx + r12]
    r14 = v10048;

    // 0x14280dd72: add r14, r10
    r14 = t419;

    // 0x14280dd7f: sub r8, r14
    r8 = t420;

    // 0x14280dd82: movzx edx, dl
    rdx = t421;

    // 0x14280dd8c: imul r8, rdx
    r8 = t422;

    // 0x14280dda3: mov rbx, r9
    rbx = v10260;

    // 0x14280dda6: xor rbx, rdx
    rbx = v10516;

    // 0x14280ddad: mov rcx, rbx
    rcx = v10527;

    // 0x14280ddb4: mov r15, rbx
    r15 = v10527;

    // 0x14280dde2: mov rbx, rcx
    rbx = v10590;

    // 0x14280dde5: mov dl, byte ptr [rbp - 2]
    rdx = t423;

    // 0x14280dde8: mov cl, byte ptr [rbp - 0x48]
    rcx = t424;

    // 0x14280ddeb: or dl, cl
    rdx = t425;

    // 0x14280dded: mov al, byte ptr [rbp - 1]
    rax = t194;

    // 0x14280ddf0: or al, cl
    rax = t426;

    // 0x14280ddf2: or cl, byte ptr [rbp - 3]
    rcx = t427;

    // 0x14280ddf5: movzx ecx, cl
    rcx = t428;

    // 0x14280ddf8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9720;

    // 0x14280ddfc: or ecx, edi
    rcx = t429;

    // 0x14280ddfe: movzx eax, al
    rax = t430;

    // 0x14280de01: and eax, ecx
    rax = t431;

    // 0x14280de03: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8614;

    // 0x14280de07: sub rcx, r9
    rcx = v10652;

    // 0x14280de0a: and eax, 1
    rax = t432;

    // 0x14280de14: or eax, r11d
    rax = t432;

    // 0x14280de17: movzx edx, dl
    rdx = t433;

    // 0x14280de1a: and edx, eax
    rdx = t434;

    // 0x14280de1c: or edx, ebx
    rdx = t434;

    // 0x14280de22: imul rcx, rdx
    rcx = t435;

    // 0x14280de26: mov r15, r9
    r15 = v10260;

    // 0x14280de29: add rcx, r9
    rcx = v10718;

    // 0x14280de3a: xor r15, rdx
    r15 = v10743;

    // 0x14280de41: mov rcx, r15
    rcx = v10752;

    // 0x14280de48: mov r9, r15
    r9 = v10752;

    // 0x14280de5c: mov rcx, r9
    rcx = v10792;

    // 0x14280de5f: sub rcx, r10
    rcx = t436;

    // 0x14280de62: sub rcx, qword ptr [rbp - 0x98]
    rcx = t437;

    // 0x14280de69: sub rcx, r12
    rcx = v10809;

    // 0x14280de6c: sub rcx, r8
    rcx = t438;

    // 0x14280de79: add rdx, rcx
    rdx = t439;

    // 0x14280de7c: add r14, qword ptr [rbp - 0x80]
    r14 = t440;

    // 0x14280de80: add r14, r8
    r14 = t441;

    // 0x14280de83: mov r15, qword ptr [rbp - 0x70]
    r15 = v7188;

    // 0x14280de87: mov ecx, r15d
    rcx = t442;

    // 0x14280de8a: xor cl, 0xa2
    rcx = t443;

    // 0x14280de8d: add cl, 0x4f
    rcx = t444;

    // 0x14280de90: mov r8, r13
    r8 = v9278;

    // 0x14280de9a: mov r12, rbx
    r12 = v10597;

    // 0x14280de9d: add r14, rdx
    r14 = v10851;

    // 0x14280dea0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7369;

    // 0x14280dea7: add r8, r10
    r8 = v10902;

    // 0x14280deaa: mov ecx, r15d
    rcx = t445;

    // 0x14280dead: xor cl, 0x6e
    rcx = t446;

    // 0x14280deb0: add cl, 0x93
    rcx = t447;

    // 0x14280deb3: mov rdx, r13
    rdx = v9278;

    // 0x14280deb9: add rdx, r10
    rdx = v10902;

    // 0x14280debc: mov ecx, r15d
    rcx = t448;

    // 0x14280debf: xor cl, 0xf0
    rcx = t449;

    // 0x14280dec2: add cl, 0xb1
    rcx = t450;

    // 0x14280dec5: mov rsi, r13
    rsi = v9278;

    // 0x14280decb: add rsi, r10
    rsi = v10902;

    // 0x14280dece: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9361;

    // 0x14280ded2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7419;

    // 0x14280ded9: imul rcx, r10
    rcx = t451;

    // 0x14280dedd: sub r8, rcx
    r8 = t452;

    // 0x14280dee0: imul r8, qword ptr [rbp - 0x18]
    r8 = t453;

    // 0x14280dee5: sub rdx, rcx
    rdx = t454;

    // 0x14280dee8: sub rsi, rcx
    rsi = t455;

    // 0x14280deeb: add rcx, r8
    rcx = t456;

    // 0x14280deee: sub rdx, r8
    rdx = t457;

    // 0x14280def1: sub rsi, r8
    rsi = t458;

    // 0x14280def4: sub r10, rcx
    r10 = t459;

    // 0x14280def7: mov r8, r10
    r8 = v11042;

    // 0x14280defa: imul r8, rdi
    r8 = t460;

    // 0x14280defe: sub rdx, r8
    rdx = t461;

    // 0x14280df01: imul rdx, qword ptr [rbp - 0x20]
    rdx = t462;

    // 0x14280df06: sub rsi, r8
    rsi = t463;

    // 0x14280df09: add r8, rdx
    r8 = t464;

    // 0x14280df0c: sub rsi, rdx
    rsi = t465;

    // 0x14280df0f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7349;

    // 0x14280df16: add rdx, rcx
    rdx = t466;

    // 0x14280df19: sub r10, r8
    r10 = t467;

    // 0x14280df1c: add rdx, r8
    rdx = t468;

    // 0x14280df23: sub rsi, r11
    rsi = v11084;

    // 0x14280df26: sub r10, r11
    r10 = v11102;

    // 0x14280df29: add rdx, r11
    rdx = v11110;

    // 0x14280df2c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10483;

    // 0x14280df33: imul rsi, rbx
    rsi = t469;

    // 0x14280df37: sub r10, rsi
    r10 = t470;

    // 0x14280df3a: add rdx, rsi
    rdx = t471;

    // 0x14280df3d: mov rcx, rdx
    rcx = v11160;

    // 0x14280df4a: add rdx, rcx
    rdx = t472;

    // 0x14280df51: mov rsi, r12
    rsi = v10892;

    // 0x14280df54: add rdx, r10
    rdx = v11172;

    // 0x14280df61: add rcx, r14
    rcx = t473;

    // 0x14280df64: add rcx, -0xe77e0
    rcx = t474;

    // 0x14280df6f: mov r12, qword ptr [rbp - 0x78]
    r12 = v8354;

    // 0x14280df7c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10724;

    // 0x14280df85: mov rdx, r13
    rdx = v9278;

    // 0x14280dfad: or rdi, rdx
    rdi = v11296;

    // 0x14280dfb0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8629;

    // 0x14280dfb7: sub rcx, rdi
    rcx = v11319;

    // 0x14280dfba: imul rax, rcx
    rax = t475;

    // 0x14280dfbe: mov rdx, r13
    rdx = v9278;

    // 0x14280dfda: and r10, r11
    r10 = v11353;

    // 0x14280dffb: sub r13, rdi
    r13 = v11387;

    // 0x14280dffe: add r13, r15
    r13 = v11418;

    // 0x14280e001: lea rdx, [rax + rdi]
    rdx = v11329;

    // 0x14280e005: sub r13, rax
    r13 = t476;

    // 0x14280e008: mov rdi, rcx
    rdi = v11321;

    // 0x14280e00b: sub rdi, rax
    rdi = t477;

    // 0x14280e00e: mov rcx, rbx
    rcx = v11146;

    // 0x14280e011: imul r13, rbx
    r13 = t478;

    // 0x14280e015: add rdx, r13
    rdx = t479;

    // 0x14280e018: sub rdi, r13
    rdi = t480;

    // 0x14280e01b: mov rbx, rsi
    rbx = v11184;

    // 0x14280e022: add rdi, rdx
    rdi = v11467;

    // 0x14280e025: mov rsi, r12
    rsi = v11223;

    // 0x14280e030: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8160;

    // 0x14280e037: mov r14, qword ptr [rbp - 0x60]
    r14 = v8744;

    // 0x14280e03e: mov rdx, r11
    rdx = v11514;

    // 0x14280e041: mov r15, qword ptr [rbp - 0x30]
    r15 = v9361;

    // 0x14280e045: imul rdx, r15
    rdx = t481;

    // 0x14280e049: add r14, rdx
    r14 = t482;

    // 0x14280e056: mov r13, qword ptr [rbp - 0x70]
    r13 = v7188;

    // 0x14280e05a: xor rdi, r13
    rdi = t483;

    // 0x14280e05d: sub rdi, r14
    rdi = t484;

    // 0x14280e06a: add rax, rdi
    rax = t485;

    // 0x14280e06d: imul rax, qword ptr [rbp - 0x18]
    rax = t486;

    // 0x14280e072: add rdx, rax
    rdx = t487;

    // 0x14280e075: sub r11, rdx
    r11 = t488;

    // 0x14280e078: mov r8, r11
    r8 = v11579;

    // 0x14280e07b: imul r8, qword ptr [rbp - 0x10]
    r8 = t489;

    // 0x14280e08a: xor rdx, r13
    rdx = t490;

    // 0x14280e08d: sub rdx, r14
    rdx = t491;

    // 0x14280e090: sub rdx, rax
    rdx = t492;

    // 0x14280e093: sub rdx, r8
    rdx = t493;

    // 0x14280e0a0: add r10, rdx
    r10 = t494;

    // 0x14280e0a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v10031;

    // 0x14280e0a7: imul r10, r12
    r10 = t495;

    // 0x14280e0ab: lea rdi, [r14 + rax]
    rdi = t496;

    // 0x14280e0af: lea rdx, [r8 + r10]
    rdx = t497;

    // 0x14280e0b3: add rdi, rdx
    rdi = t498;

    // 0x14280e0b6: sub r11, rdx
    r11 = t499;

    // 0x14280e0c3: xor rdx, r13
    rdx = t500;

    // 0x14280e0c6: sub rdx, r14
    rdx = t501;

    // 0x14280e0c9: sub rdx, rax
    rdx = t502;

    // 0x14280e0cc: sub rdx, r8
    rdx = t503;

    // 0x14280e0cf: sub rdx, r10
    rdx = t504;

    // 0x14280e0d2: mov rax, r11
    rax = v11654;

    // 0x14280e0d5: mov r14, qword ptr [rbp - 0x90]
    r14 = v10196;

    // 0x14280e0e0: sub rdx, rax
    rdx = v11695;

    // 0x14280e0ed: add r8, rdx
    r8 = t505;

    // 0x14280e0f0: add rdi, rax
    rdi = v11646;

    // 0x14280e0f3: mov rdx, r11
    rdx = v11654;

    // 0x14280e0f6: sub rdx, rax
    rdx = v11737;

    // 0x14280e0f9: imul r8, rcx
    r8 = t506;

    // 0x14280e0fd: add rdi, r8
    rdi = t507;

    // 0x14280e100: sub rdx, r8
    rdx = t508;

    // 0x14280e107: add rdx, rdi
    rdx = v11751;

    // 0x14280e111: mov r13, qword ptr [rbp - 0x58]
    r13 = v9749;

    // 0x14280e115: sub r9, r13
    r9 = t509;

    // 0x14280e122: add rdi, r9
    rdi = t510;

    // 0x14280e12f: imul rax, r15
    rax = t511;

    // 0x14280e13d: add rdx, rax
    rdx = t512;

    // 0x14280e140: imul rdx, qword ptr [rbp - 0x18]
    rdx = t513;

    // 0x14280e145: sub rax, rdx
    rax = t514;

    // 0x14280e152: lea r8, [rax + rsi]
    r8 = t515;

    // 0x14280e156: imul r8, qword ptr [rbp - 0x10]
    r8 = t516;

    // 0x14280e15b: sub rax, r8
    rax = t517;

    // 0x14280e168: add r9, rax
    r9 = t518;

    // 0x14280e16b: imul r9, r12
    r9 = t519;

    // 0x14280e16f: sub rax, r9
    rax = t520;

    // 0x14280e17c: add r10, rax
    r10 = t521;

    // 0x14280e183: sub rax, r10
    rax = v11868;

    // 0x14280e190: add r11, rax
    r11 = t522;

    // 0x14280e193: imul r11, rcx
    r11 = t523;

    // 0x14280e197: sub rax, r11
    rax = t524;

    // 0x14280e19a: add rax, rsi
    rax = t525;

    // 0x14280e1a5: or rbx, rcx
    rbx = v11461;

    // 0x14280e1b2: mov r14, qword ptr [rbp - 0xb8]
    r14 = v8642;

    // 0x14280e1b9: imul rsi, r14
    rsi = t526;

    // 0x14280e1bd: imul rsi, rbx
    rsi = t527;

    // 0x14280e1c1: add rsi, r14
    rsi = t528;

    // 0x14280e1c4: mov r12, qword ptr [rbp - 0x78]
    r12 = v8354;

    // 0x14280e1d0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8655;

    // 0x14280e1d7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9809;

    // 0x14280e1db: sub rsi, rcx
    rsi = v11976;

    // 0x14280e1de: imul rsi, qword ptr [rbp - 0x38]
    rsi = t529;

    // 0x14280e1e3: add rsi, rcx
    rsi = v11988;

    // 0x14280e1ee: mov rcx, r13
    rcx = v11790;

    // 0x14280e1f1: add rcx, qword ptr [rbp - 0x80]
    rcx = t530;

    // 0x14280e1ff: add rsi, rcx
    rsi = t531;

    // 0x14280e202: add rsi, rdi
    rsi = v12023;

    // 0x14280e217: imul rsi, r15
    rsi = t532;

    // 0x14280e21b: add rsi, qword ptr [rbp - 0x88]
    rsi = t533;

    // 0x14280e222: add rsi, rdx
    rsi = t534;

    // 0x14280e225: add rsi, r8
    rsi = t535;

    // 0x14280e228: add rsi, r9
    rsi = t536;

    // 0x14280e22b: add rsi, r10
    rsi = v12080;

    // 0x14280e22e: add rsi, r11
    rsi = t537;

    // 0x14280e231: add rsi, rax
    rsi = v12096;

    // 0x14280e23e: add rax, rsi
    rax = t538;

    // 0x14280e241: add rax, qword ptr [rbp - 0x28]
    rax = t539;

    // 0x14280e24c: pop rbp
    rbp = v7159;

    // 0x1403b8921: mov rsp, r12
    rsp = v11963;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11186;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11247;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v11489;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11771;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11955;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11992;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12162;

    // 0x14014ff7b: mov rax, rcx
    rax = v12156;

    // 0x14014ff88: mov r10, rsi
    r10 = v12290;

    // 0x14014ff8b: imul r10, r8
    r10 = t540;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12298;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t541;

    // 0x14014ff96: mov rcx, r10
    rcx = v12298;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t542;

    // 0x14014ff9d: shr rbx, cl
    rbx = t543;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12212;

    // 0x14014ffa3: xor rbx, r10
    rbx = t544;

    // 0x14014ffa6: imul rbx, r8
    rbx = t545;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t546;

    // 0x14014ffad: shl rax, 0x30
    rax = t547;

    // 0x14014ffb1: or rax, r9
    rax = t548;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t549;

    // 0x14014ffc9: neg rcx
    rcx = t550;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t551;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t552;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t553;

    // 0x14014fff8: imul rdx, rbx
    rdx = t554;

    // 0x140150003: sub r9, rdx
    r9 = t555;

    // 0x140150006: mov rdx, rax
    rdx = v12354;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t556;
    *(uint8_t*)0x7fff001fee4e = t557;
    *(uint8_t*)0x7fff001fee4d = t558;
    *(uint8_t*)0x7fff001fee4c = t559;
    *(uint8_t*)0x7fff001fee4b = t560;
    *(uint8_t*)0x7fff001fee4a = t561;
    *(uint8_t*)0x7fff001fee49 = t562;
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
    *(uint8_t*)0x7fff001fee77 = t563;
    *(uint8_t*)0x7fff001fee76 = t564;
    *(uint8_t*)0x7fff001fee75 = t565;
    *(uint8_t*)0x7fff001fee74 = t566;
    *(uint8_t*)0x7fff001fee73 = t567;
    *(uint8_t*)0x7fff001fee72 = t568;
    *(uint8_t*)0x7fff001fee71 = t569;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t570;
    *(uint8_t*)0x7fff001fee96 = t571;
    *(uint8_t*)0x7fff001fee95 = t572;
    *(uint8_t*)0x7fff001fee94 = t573;
    *(uint8_t*)0x7fff001fee93 = t574;
    *(uint8_t*)0x7fff001fee92 = t575;
    *(uint8_t*)0x7fff001fee91 = t576;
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
    *(uint8_t*)0x7fff001feecf = t577;
    *(uint8_t*)0x7fff001feece = t578;
    *(uint8_t*)0x7fff001feecd = t579;
    *(uint8_t*)0x7fff001feecc = t580;
    *(uint8_t*)0x7fff001feecb = t581;
    *(uint8_t*)0x7fff001feeca = t582;
    *(uint8_t*)0x7fff001feec9 = t583;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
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
    *(uint8_t*)0x7fff001fef2f = t591;
    *(uint8_t*)0x7fff001fef2e = t592;
    *(uint8_t*)0x7fff001fef2d = t593;
    *(uint8_t*)0x7fff001fef2c = t594;
    *(uint8_t*)0x7fff001fef2b = t595;
    *(uint8_t*)0x7fff001fef2a = t596;
    *(uint8_t*)0x7fff001fef29 = t597;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t598;
    *(uint8_t*)0x7fff001fef3e = t599;
    *(uint8_t*)0x7fff001fef3d = t600;
    *(uint8_t*)0x7fff001fef3c = t601;
    *(uint8_t*)0x7fff001fef3b = t602;
    *(uint8_t*)0x7fff001fef3a = t603;
    *(uint8_t*)0x7fff001fef39 = t604;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t605;
    *(uint8_t*)0x7fff001fef46 = t606;
    *(uint8_t*)0x7fff001fef45 = t607;
    *(uint8_t*)0x7fff001fef44 = t608;
    *(uint8_t*)0x7fff001fef43 = t609;
    *(uint8_t*)0x7fff001fef42 = t610;
    *(uint8_t*)0x7fff001fef41 = t611;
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
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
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
    *(uint8_t*)0x7fff001fef97 = t619;
    *(uint8_t*)0x7fff001fef96 = t620;
    *(uint8_t*)0x7fff001fef95 = t621;
    *(uint8_t*)0x7fff001fef94 = t622;
    *(uint8_t*)0x7fff001fef93 = t623;
    *(uint8_t*)0x7fff001fef92 = t624;
    *(uint8_t*)0x7fff001fef91 = t625;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t626;
    *(uint8_t*)0x7fff001fef9e = t627;
    *(uint8_t*)0x7fff001fef9d = t628;
    *(uint8_t*)0x7fff001fef9c = t629;
    *(uint8_t*)0x7fff001fef9b = t630;
    *(uint8_t*)0x7fff001fef9a = t631;
    *(uint8_t*)0x7fff001fef99 = t632;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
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

    // 0x14040c12e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14119ef4b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14119ef5c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413bb7e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t612;
    *(uint8_t*)0x7fff001fee36 = t613;
    *(uint8_t*)0x7fff001fee35 = t614;
    *(uint8_t*)0x7fff001fee34 = t615;
    *(uint8_t*)0x7fff001fee33 = t616;
    *(uint8_t*)0x7fff001fee32 = t617;
    *(uint8_t*)0x7fff001fee31 = t618;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413bb7f1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1413bb7fa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t640;
    *(uint8_t*)0x7fff001fedfe = t641;
    *(uint8_t*)0x7fff001fedfd = t642;
    *(uint8_t*)0x7fff001fedfc = t643;
    *(uint8_t*)0x7fff001fedfb = t644;
    *(uint8_t*)0x7fff001fedfa = t645;
    *(uint8_t*)0x7fff001fedf9 = t646;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1413bb803: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1413bb80f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t647;
    *(uint8_t*)0x7fff001fedb6 = t648;
    *(uint8_t*)0x7fff001fedb5 = t649;
    *(uint8_t*)0x7fff001fedb4 = t650;
    *(uint8_t*)0x7fff001fedb3 = t651;
    *(uint8_t*)0x7fff001fedb2 = t652;
    *(uint8_t*)0x7fff001fedb1 = t653;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1413bb82d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x94221f9da51b7dbd;

    // 0x1413bb840: cmp r15, rax
    *(bytes<0>*)<sym> = 0x94221f9da51b7dbe;

    // 0x1413bb851: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2883;

    // 0x1413bb896: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t654;
    *(uint8_t*)0x7fff001fed3e = t655;
    *(uint8_t*)0x7fff001fed3d = t656;
    *(uint8_t*)0x7fff001fed3c = t657;
    *(uint8_t*)0x7fff001fed3b = t658;
    *(uint8_t*)0x7fff001fed3a = t659;
    *(uint8_t*)0x7fff001fed39 = t660;
    *(uint64_t*)0x7fff001fed38 = v2943;

    // 0x1413bb8a5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t661;
    *(uint8_t*)0x7fff001fed36 = t662;
    *(uint8_t*)0x7fff001fed35 = t663;
    *(uint8_t*)0x7fff001fed34 = t664;
    *(uint8_t*)0x7fff001fed33 = t665;
    *(uint8_t*)0x7fff001fed32 = t666;
    *(uint8_t*)0x7fff001fed31 = t667;
    *(uint64_t*)0x7fff001fed30 = v2956;

    // 0x1413bb8b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2969;

    // 0x1413bb8e4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdab80d7f99910fdd;

    // 0x1413bb8f5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdab80d7f99910fde;

    // 0x1413bb90a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfb5e8ddf5c2431c6;

    // 0x1413bb911: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1413bb91e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfb5e8ddf5c2431c5;

    // 0x1413bb950: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1413bb95d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2941;

    // 0x1413bb968: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3181;

    // 0x1413bb9ba: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3286;

    // 0x1413bb9c6: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2935;

    // 0x1413bb9de: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3341;

    // 0x1413bba01: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1413bba62: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bba69: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x121b7e;

    // 0x1413bbac5: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v3341;

    // 0x1413bbacc: cmp rsi, r12
    *(bytes<0>*)<sym> = v3420;

    // 0x1413bbaea: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bbaf6: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bbb08: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x116d8a;

    // 0x1413bbb40: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3882;

    // 0x1413bbc36: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4183;

    // 0x1413bbc40: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t668;
    *(uint8_t*)0x7fff001fed5e = t669;
    *(uint8_t*)0x7fff001fed5d = t670;
    *(uint8_t*)0x7fff001fed5c = t671;
    *(uint8_t*)0x7fff001fed5b = t672;
    *(uint8_t*)0x7fff001fed5a = t673;
    *(uint8_t*)0x7fff001fed59 = t674;
    *(uint64_t*)0x7fff001fed58 = v4202;

    // 0x1413bbc97: cmp r9, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x1413bbcc9: and r9d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1413bbccf: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t677;
    *(uint8_t*)0x7fff001fed7e = t678;
    *(uint8_t*)0x7fff001fed7d = t679;
    *(uint8_t*)0x7fff001fed7c = t680;
    *(uint8_t*)0x7fff001fed7b = t681;
    *(uint8_t*)0x7fff001fed7a = t682;
    *(uint8_t*)0x7fff001fed79 = t683;
    *(uint64_t*)0x7fff001fed78 = v4368;

    // 0x1413bbd64: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4548;

    // 0x1413bbd7c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4575;

    // 0x1413bbdc6: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4664;

    // 0x1413bbddd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4688;

    // 0x1413bbe10: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4759;

    // 0x1413bbeea: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x1413bbf08: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5053;

    // 0x1413bbf13: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t684;
    *(uint8_t*)0x7fff001feda6 = t685;
    *(uint8_t*)0x7fff001feda5 = t686;
    *(uint8_t*)0x7fff001feda4 = t687;
    *(uint8_t*)0x7fff001feda3 = t688;
    *(uint8_t*)0x7fff001feda2 = t689;
    *(uint8_t*)0x7fff001feda1 = t690;
    *(uint64_t*)0x7fff001feda0 = v5070;

    // 0x1413bbf5e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t695;
    *(uint8_t*)0x7fff001fedaa = t696;
    *(uint8_t*)0x7fff001feda9 = t697;
    *(uint64_t*)0x7fff001feda8 = v5164;

    // 0x1413bbf98: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5228;

    // 0x1413bbfa6: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t698;
    *(uint8_t*)0x7fff001fed9e = t699;
    *(uint8_t*)0x7fff001fed9d = t700;
    *(uint8_t*)0x7fff001fed9c = t701;
    *(uint8_t*)0x7fff001fed9b = t702;
    *(uint8_t*)0x7fff001fed9a = t703;
    *(uint8_t*)0x7fff001fed99 = t704;
    *(uint64_t*)0x7fff001fed98 = v5259;

    // 0x1413bbfb6: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t705;
    *(uint8_t*)0x7fff001fedd6 = t706;
    *(uint8_t*)0x7fff001fedd5 = t707;
    *(uint8_t*)0x7fff001fedd4 = t708;
    *(uint8_t*)0x7fff001fedd3 = t709;
    *(uint8_t*)0x7fff001fedd2 = t710;
    *(uint8_t*)0x7fff001fedd1 = t711;
    *(uint64_t*)0x7fff001fedd0 = v5043;

    // 0x1413bc093: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5538;

    // 0x1413bc0b0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5566;

    // 0x1413bc0f5: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001fed2f = 0x46;
    *(uint8_t*)0x7fff001fed2e = 0x50;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0x5b;
    *(uint8_t*)0x7fff001fed2b = 0x62;
    *(uint8_t*)0x7fff001fed2a = 0x92;
    *(uint8_t*)0x7fff001fed29 = 0x1b;
    *(uint64_t*)0x7fff001fed28 = v5625;

    // 0x1413bc113: cmp r15, rax
    *(bytes<0>*)<sym> = t712;

    // 0x1413bc222: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc22b: cmp r8, r10
    *(bytes<0>*)<sym> = v5960;

    // 0x1413bc26e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6134;

    // 0x1413bc295: movzx edx, bl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1413bc2e7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t715;
    *(uint8_t*)0x7fff001fedf6 = t716;
    *(uint8_t*)0x7fff001fedf5 = t717;
    *(uint8_t*)0x7fff001fedf4 = t718;
    *(uint8_t*)0x7fff001fedf3 = t719;
    *(uint8_t*)0x7fff001fedf2 = t720;
    *(uint8_t*)0x7fff001fedf1 = t721;
    *(uint64_t*)0x7fff001fedf0 = v6247;

    // 0x1413bc2f2: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t715;
    *(uint8_t*)0x7fff001fee46 = t716;
    *(uint8_t*)0x7fff001fee45 = t717;
    *(uint8_t*)0x7fff001fee44 = t718;
    *(uint8_t*)0x7fff001fee43 = t719;
    *(uint8_t*)0x7fff001fee42 = t720;
    *(uint8_t*)0x7fff001fee41 = t721;
    *(uint64_t*)0x7fff001fee40 = v6247;

    // 0x1413bc2f5: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t722;
    *(uint8_t*)0x7fff001fee4e = t723;
    *(uint8_t*)0x7fff001fee4d = t724;
    *(uint8_t*)0x7fff001fee4c = t725;
    *(uint8_t*)0x7fff001fee4b = t726;
    *(uint8_t*)0x7fff001fee4a = t727;
    *(uint8_t*)0x7fff001fee49 = t728;
    *(uint64_t*)0x7fff001fee48 = v6124;

    // 0x1413bc2f9: mov qword ptr [rdx + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t729;
    *(uint8_t*)0x7fff001feeee = t730;
    *(uint8_t*)0x7fff001feeed = t731;
    *(uint8_t*)0x7fff001feeec = t732;
    *(uint8_t*)0x7fff001feeeb = t733;
    *(uint8_t*)0x7fff001feeea = t734;
    *(uint8_t*)0x7fff001feee9 = t735;
    *(uint64_t*)0x7fff001feee8 = v6221;

    // 0x1413bc361: mov qword ptr [rdx + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6411;

    // 0x1413bc382: cmp r12b, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc393: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc3b9: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc457: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t736;
    *(uint8_t*)0x7fff001fef9e = t737;
    *(uint8_t*)0x7fff001fef9d = t738;
    *(uint8_t*)0x7fff001fef9c = t739;
    *(uint8_t*)0x7fff001fef9b = t740;
    *(uint8_t*)0x7fff001fef9a = t741;
    *(uint8_t*)0x7fff001fef99 = t742;
    *(uint64_t*)0x7fff001fef98 = v6753;

    // 0x1413bc484: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t743;
    *(uint8_t*)0x7fff001fefb6 = t744;
    *(uint8_t*)0x7fff001fefb5 = t745;
    *(uint8_t*)0x7fff001fefb4 = t746;
    *(uint8_t*)0x7fff001fefb3 = t747;
    *(uint8_t*)0x7fff001fefb2 = t748;
    *(uint8_t*)0x7fff001fefb1 = t749;
    *(uint64_t*)0x7fff001fefb0 = v6820;

    // 0x1413bc507: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t750;
    *(uint8_t*)0x7fff001fefde = t751;
    *(uint8_t*)0x7fff001fefdd = t752;
    *(uint8_t*)0x7fff001fefdc = t753;
    *(uint8_t*)0x7fff001fefdb = t754;
    *(uint8_t*)0x7fff001fefda = t755;
    *(uint8_t*)0x7fff001fefd9 = t756;
    *(uint64_t*)0x7fff001fefd8 = v6953;

    // 0x1413bc522: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6982;

    // 0x14280d2d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t757;
    *(uint8_t*)0x7fff001fee36 = t758;
    *(uint8_t*)0x7fff001fee35 = t759;
    *(uint8_t*)0x7fff001fee34 = t760;
    *(uint8_t*)0x7fff001fee33 = t761;
    *(uint8_t*)0x7fff001fee32 = t762;
    *(uint8_t*)0x7fff001fee31 = t763;
    *(uint64_t*)0x7fff001fee30 = v7159;

    // 0x14280d327: cmp r15, rdx
    *(bytes<0>*)<sym> = t764;

    // 0x14280d32d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t765;
    *(uint8_t*)0x7fff001fee2f = t765;

    // 0x14280d33d: cmp r15, rdx
    *(bytes<0>*)<sym> = t766;

    // 0x14280d350: cmp r15, rdx
    *(bytes<0>*)<sym> = t767;

    // 0x14280d364: cmp r15, rdx
    *(bytes<0>*)<sym> = t768;

    // 0x14280d36a: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t769;
    *(uint8_t*)0x7fff001fee2d = t769;

    // 0x14280d370: movzx edx, dl
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x14280d37d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t772;
    *(uint8_t*)0x7fff001fedd6 = t773;
    *(uint8_t*)0x7fff001fedd5 = t774;
    *(uint8_t*)0x7fff001fedd4 = t775;
    *(uint8_t*)0x7fff001fedd3 = t776;
    *(uint8_t*)0x7fff001fedd2 = t777;
    *(uint8_t*)0x7fff001fedd1 = t778;
    *(uint64_t*)0x7fff001fedd0 = v7328;

    // 0x14280d38e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t779;
    *(uint8_t*)0x7fff001fed5e = t780;
    *(uint8_t*)0x7fff001fed5d = t781;
    *(uint8_t*)0x7fff001fed5c = t782;
    *(uint8_t*)0x7fff001fed5b = t783;
    *(uint8_t*)0x7fff001fed5a = t784;
    *(uint8_t*)0x7fff001fed59 = t785;
    *(uint64_t*)0x7fff001fed58 = v7349;

    // 0x14280d3a2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t786;
    *(uint8_t*)0x7fff001fed6e = t787;
    *(uint8_t*)0x7fff001fed6d = t788;
    *(uint8_t*)0x7fff001fed6c = t789;
    *(uint8_t*)0x7fff001fed6b = t790;
    *(uint8_t*)0x7fff001fed6a = t791;
    *(uint8_t*)0x7fff001fed69 = t792;
    *(uint64_t*)0x7fff001fed68 = v7369;

    // 0x14280d3d1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t793;
    *(uint8_t*)0x7fff001fed66 = t794;
    *(uint8_t*)0x7fff001fed65 = t795;
    *(uint8_t*)0x7fff001fed64 = t796;
    *(uint8_t*)0x7fff001fed63 = t797;
    *(uint8_t*)0x7fff001fed62 = t798;
    *(uint8_t*)0x7fff001fed61 = t799;
    *(uint64_t*)0x7fff001fed60 = v7419;

    // 0x14280d3e2: cmp r15, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x14280d3e5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t801;
    *(uint8_t*)0x7fff001fee2e = t801;

    // 0x14280d3f6: cmp r15, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x14280d3fd: mov ecx, ebx
    *(bytes<0>*)<sym> = t803;

    // 0x14280d402: movzx ecx, cl
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x14280d40f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t806;
    *(uint8_t*)0x7fff001fee06 = t807;
    *(uint8_t*)0x7fff001fee05 = t808;
    *(uint8_t*)0x7fff001fee04 = t809;
    *(uint8_t*)0x7fff001fee03 = t810;
    *(uint8_t*)0x7fff001fee02 = t811;
    *(uint8_t*)0x7fff001fee01 = t812;
    *(uint64_t*)0x7fff001fee00 = v7497;

    // 0x14280d42d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t813;
    *(uint8_t*)0x7fff001fedde = t814;
    *(uint8_t*)0x7fff001feddd = t815;
    *(uint8_t*)0x7fff001feddc = t816;
    *(uint8_t*)0x7fff001feddb = t817;
    *(uint8_t*)0x7fff001fedda = t818;
    *(uint8_t*)0x7fff001fedd9 = t819;
    *(uint64_t*)0x7fff001fedd8 = v7527;

    // 0x14280d439: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7546;

    // 0x14280d4e1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t820;
    *(uint8_t*)0x7fff001fee1e = t821;
    *(uint8_t*)0x7fff001fee1d = t822;
    *(uint8_t*)0x7fff001fee1c = t823;
    *(uint8_t*)0x7fff001fee1b = t824;
    *(uint8_t*)0x7fff001fee1a = t825;
    *(uint8_t*)0x7fff001fee19 = t826;
    *(uint64_t*)0x7fff001fee18 = v7733;

    // 0x14280d516: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t827;
    *(uint8_t*)0x7fff001fede6 = t828;
    *(uint8_t*)0x7fff001fede5 = t829;
    *(uint8_t*)0x7fff001fede4 = t830;
    *(uint8_t*)0x7fff001fede3 = t831;
    *(uint8_t*)0x7fff001fede2 = t832;
    *(uint8_t*)0x7fff001fede1 = t833;
    *(uint64_t*)0x7fff001fede0 = v7806;

    // 0x14280d52a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t834;
    *(uint8_t*)0x7fff001fee26 = t835;
    *(uint8_t*)0x7fff001fee25 = t836;
    *(uint8_t*)0x7fff001fee24 = t837;
    *(uint8_t*)0x7fff001fee23 = t838;
    *(uint8_t*)0x7fff001fee22 = t839;
    *(uint8_t*)0x7fff001fee21 = t840;
    *(uint64_t*)0x7fff001fee20 = v7835;

    // 0x14280d558: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7613;

    // 0x14280d5dd: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7266;

    // 0x14280d5e8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t841;
    *(uint8_t*)0x7fff001fedee = t842;
    *(uint8_t*)0x7fff001feded = t843;
    *(uint8_t*)0x7fff001fedec = t844;
    *(uint8_t*)0x7fff001fedeb = t845;
    *(uint8_t*)0x7fff001fedea = t846;
    *(uint8_t*)0x7fff001fede9 = t847;
    *(uint64_t*)0x7fff001fede8 = v8069;

    // 0x14280d65e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8160;

    // 0x14280d687: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7469;

    // 0x14280d693: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t848;
    *(uint8_t*)0x7fff001fee1e = t849;
    *(uint8_t*)0x7fff001fee1d = t850;
    *(uint8_t*)0x7fff001fee1c = t851;
    *(uint8_t*)0x7fff001fee1b = t852;
    *(uint8_t*)0x7fff001fee1a = t853;
    *(uint8_t*)0x7fff001fee19 = t854;
    *(uint64_t*)0x7fff001fee18 = v8263;

    // 0x14280d69f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t855;
    *(uint8_t*)0x7fff001fee26 = t856;
    *(uint8_t*)0x7fff001fee25 = t857;
    *(uint8_t*)0x7fff001fee24 = t858;
    *(uint8_t*)0x7fff001fee23 = t859;
    *(uint8_t*)0x7fff001fee22 = t860;
    *(uint8_t*)0x7fff001fee21 = t861;
    *(uint64_t*)0x7fff001fee20 = v8280;

    // 0x14280d6a7: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t862;
    *(uint8_t*)0x7fff001fedf6 = t863;
    *(uint8_t*)0x7fff001fedf5 = t864;
    *(uint8_t*)0x7fff001fedf4 = t865;
    *(uint8_t*)0x7fff001fedf3 = t866;
    *(uint8_t*)0x7fff001fedf2 = t867;
    *(uint8_t*)0x7fff001fedf1 = t868;
    *(uint64_t*)0x7fff001fedf0 = v8295;

    // 0x14280d6fa: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d701: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x3fec4445;

    // 0x14280d73d: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d749: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d74e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v8354;

    // 0x14280d755: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t869;
    *(uint8_t*)0x7fff001fedb6 = t870;
    *(uint8_t*)0x7fff001fedb5 = t871;
    *(uint8_t*)0x7fff001fedb4 = t872;
    *(uint8_t*)0x7fff001fedb3 = t873;
    *(uint8_t*)0x7fff001fedb2 = t874;
    *(uint8_t*)0x7fff001fedb1 = t875;
    *(uint64_t*)0x7fff001fedb0 = v8601;

    // 0x14280d75d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t876;
    *(uint8_t*)0x7fff001fedce = t877;
    *(uint8_t*)0x7fff001fedcd = t878;
    *(uint8_t*)0x7fff001fedcc = t879;
    *(uint8_t*)0x7fff001fedcb = t880;
    *(uint8_t*)0x7fff001fedca = t881;
    *(uint8_t*)0x7fff001fedc9 = t882;
    *(uint64_t*)0x7fff001fedc8 = v8614;

    // 0x14280d76f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t883;
    *(uint8_t*)0x7fff001fed8e = t884;
    *(uint8_t*)0x7fff001fed8d = t885;
    *(uint8_t*)0x7fff001fed8c = t886;
    *(uint8_t*)0x7fff001fed8b = t887;
    *(uint8_t*)0x7fff001fed8a = t888;
    *(uint8_t*)0x7fff001fed89 = t889;
    *(uint64_t*)0x7fff001fed88 = v8629;

    // 0x14280d77d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t890;
    *(uint8_t*)0x7fff001fed7e = t891;
    *(uint8_t*)0x7fff001fed7d = t892;
    *(uint8_t*)0x7fff001fed7c = t893;
    *(uint8_t*)0x7fff001fed7b = t894;
    *(uint8_t*)0x7fff001fed7a = t895;
    *(uint8_t*)0x7fff001fed79 = t896;
    *(uint64_t*)0x7fff001fed78 = v8642;

    // 0x14280d78b: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t897;
    *(uint8_t*)0x7fff001fed76 = t898;
    *(uint8_t*)0x7fff001fed75 = t899;
    *(uint8_t*)0x7fff001fed74 = t900;
    *(uint8_t*)0x7fff001fed73 = t901;
    *(uint8_t*)0x7fff001fed72 = t902;
    *(uint8_t*)0x7fff001fed71 = t903;
    *(uint64_t*)0x7fff001fed70 = v8655;

    // 0x14280d7a0: mov dword ptr [r8 + rbx], r10d
    *(uint8_t*)0x7fff001fed53 = t904;
    *(uint8_t*)0x7fff001fed52 = t905;
    *(uint8_t*)0x7fff001fed51 = t906;
    *(uint32_t*)0x7fff001fed50 = t907;

    // 0x14280d7aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x3cbd618c;

    // 0x14280d7f1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x2f;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0xec;
    *(uint8_t*)0x7fff001fedd1 = 0x44;
    *(uint64_t*)0x7fff001fedd0 = v8744;

    // 0x14280d974: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001fed57 = t908;
    *(uint8_t*)0x7fff001fed56 = t909;
    *(uint8_t*)0x7fff001fed55 = t910;
    *(uint8_t*)0x7fff001fed54 = t911;
    *(uint8_t*)0x7fff001fed53 = t912;
    *(uint8_t*)0x7fff001fed52 = t913;
    *(uint8_t*)0x7fff001fed51 = t914;
    *(uint64_t*)0x7fff001fed50 = v9228;

    // 0x14280d98e: cmp r8, rcx
    *(bytes<0>*)<sym> = t915;

    // 0x14280d9b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9290;

    // 0x14280d9ea: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001ff00f = t916;
    *(uint8_t*)0x7fff001ff00e = t917;
    *(uint8_t*)0x7fff001ff00d = t918;
    *(uint8_t*)0x7fff001ff00c = t919;
    *(uint8_t*)0x7fff001ff00b = t920;
    *(uint8_t*)0x7fff001ff00a = t921;
    *(uint8_t*)0x7fff001ff009 = t922;
    *(uint64_t*)0x7fff001ff008 = v8907;

    // 0x14280d9ee: and r9d, r12d
    *(bytes<0>*)<sym> = t923;

    // 0x14280d9f1: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t924;
    *(uint8_t*)0x7fff001fee06 = t925;
    *(uint8_t*)0x7fff001fee05 = t926;
    *(uint8_t*)0x7fff001fee04 = t927;
    *(uint8_t*)0x7fff001fee03 = t928;
    *(uint8_t*)0x7fff001fee02 = t929;
    *(uint8_t*)0x7fff001fee01 = t930;
    *(uint64_t*)0x7fff001fee00 = v9361;

    // 0x14280da78: mov ebx, r15d
    *(bytes<0>*)<sym> = t931;

    // 0x14280da81: mov edi, r15d
    *(bytes<0>*)<sym> = t931;

    // 0x14280da88: and edi, r9d
    *(bytes<0>*)<sym> = t932;

    // 0x14280da8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t933;
    *(uint8_t*)0x7fff001fee1e = t934;
    *(uint8_t*)0x7fff001fee1d = t935;
    *(uint8_t*)0x7fff001fee1c = t936;
    *(uint8_t*)0x7fff001fee1b = t937;
    *(uint8_t*)0x7fff001fee1a = t938;
    *(uint8_t*)0x7fff001fee19 = t939;
    *(uint64_t*)0x7fff001fee18 = v9548;

    // 0x14280dae7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t940;

    // 0x14280daf0: movzx edx, dil
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x14280db16: and r11d, edx
    *(bytes<0>*)<sym> = t943;

    // 0x14280db19: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t944;
    *(uint8_t*)0x7fff001fee26 = t945;
    *(uint8_t*)0x7fff001fee25 = t946;
    *(uint8_t*)0x7fff001fee24 = t947;
    *(uint8_t*)0x7fff001fee23 = t948;
    *(uint8_t*)0x7fff001fee22 = t949;
    *(uint8_t*)0x7fff001fee21 = t950;
    *(uint64_t*)0x7fff001fee20 = v9720;

    // 0x14280db27: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t951;
    *(uint8_t*)0x7fff001fedde = t952;
    *(uint8_t*)0x7fff001feddd = t953;
    *(uint8_t*)0x7fff001feddc = t954;
    *(uint8_t*)0x7fff001feddb = t955;
    *(uint8_t*)0x7fff001fedda = t956;
    *(uint8_t*)0x7fff001fedd9 = t957;
    *(uint64_t*)0x7fff001fedd8 = v9749;

    // 0x14280dbf3: mov ebx, edi
    *(bytes<0>*)<sym> = t958;

    // 0x14280dbfb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t959;
    *(uint8_t*)0x7fff001fedc6 = t960;
    *(uint8_t*)0x7fff001fedc5 = t961;
    *(uint8_t*)0x7fff001fedc4 = t962;
    *(uint8_t*)0x7fff001fedc3 = t963;
    *(uint8_t*)0x7fff001fedc2 = t964;
    *(uint8_t*)0x7fff001fedc1 = t965;
    *(uint64_t*)0x7fff001fedc0 = v7188;

    // 0x14280dc0c: movzx esi, bl
    *(bytes<0>*)<sym> = t966;
    *(bytes<0>*)<sym> = t967;

    // 0x14280dc0f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t968;
    *(uint8_t*)0x7fff001fee16 = t969;
    *(uint8_t*)0x7fff001fee15 = t970;
    *(uint8_t*)0x7fff001fee14 = t971;
    *(uint8_t*)0x7fff001fee13 = t972;
    *(uint8_t*)0x7fff001fee12 = t973;
    *(uint8_t*)0x7fff001fee11 = t974;
    *(uint64_t*)0x7fff001fee10 = v10031;

    // 0x14280dc2d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9809;

    // 0x14280dc63: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7968aaedf07782;

    // 0x14280dca5: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t975;
    *(uint8_t*)0x7fff001fed9e = t976;
    *(uint8_t*)0x7fff001fed9d = t977;
    *(uint8_t*)0x7fff001fed9c = t978;
    *(uint8_t*)0x7fff001fed9b = t979;
    *(uint8_t*)0x7fff001fed9a = t980;
    *(uint8_t*)0x7fff001fed99 = t981;
    *(uint64_t*)0x7fff001fed98 = v10048;

    // 0x14280dd69: mov edx, edi
    *(bytes<0>*)<sym> = t982;

    // 0x14280dd82: movzx edx, dl
    *(bytes<0>*)<sym> = t983;
    *(bytes<0>*)<sym> = t984;

    // 0x14280dd85: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t985;
    *(uint8_t*)0x7fff001fed96 = t986;
    *(uint8_t*)0x7fff001fed95 = t987;
    *(uint8_t*)0x7fff001fed94 = t988;
    *(uint8_t*)0x7fff001fed93 = t989;
    *(uint8_t*)0x7fff001fed92 = t990;
    *(uint8_t*)0x7fff001fed91 = t991;
    *(uint64_t*)0x7fff001fed90 = v10483;

    // 0x14280ddd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e6a6a1958aac66f;

    // 0x14280ddf5: movzx ecx, cl
    *(bytes<0>*)<sym> = t992;
    *(bytes<0>*)<sym> = t993;

    // 0x14280ddfc: or ecx, edi
    *(bytes<0>*)<sym> = t994;

    // 0x14280ddfe: movzx eax, al
    *(bytes<0>*)<sym> = t995;
    *(bytes<0>*)<sym> = t996;

    // 0x14280de01: and eax, ecx
    *(bytes<0>*)<sym> = t997;

    // 0x14280de0a: and eax, 1
    *(bytes<0>*)<sym> = t998;

    // 0x14280de0d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10196;

    // 0x14280de17: movzx edx, dl
    *(bytes<0>*)<sym> = t999;
    *(bytes<0>*)<sym> = t1000;

    // 0x14280de1a: and edx, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x14280de1e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1002;
    *(uint8_t*)0x7fff001fedfe = t1003;
    *(uint8_t*)0x7fff001fedfd = t1004;
    *(uint8_t*)0x7fff001fedfc = t1005;
    *(uint8_t*)0x7fff001fedfb = t1006;
    *(uint8_t*)0x7fff001fedfa = t1007;
    *(uint8_t*)0x7fff001fedf9 = t1008;
    *(uint64_t*)0x7fff001fedf8 = v10700;

    // 0x14280de2c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t1009;
    *(uint8_t*)0x7fff001fedce = t1010;
    *(uint8_t*)0x7fff001fedcd = t1011;
    *(uint8_t*)0x7fff001fedcc = t1012;
    *(uint8_t*)0x7fff001fedcb = t1013;
    *(uint8_t*)0x7fff001fedca = t1014;
    *(uint8_t*)0x7fff001fedc9 = t1015;
    *(uint64_t*)0x7fff001fedc8 = v10724;

    // 0x14280de87: mov ecx, r15d
    *(bytes<0>*)<sym> = t1016;

    // 0x14280deaa: mov ecx, r15d
    *(bytes<0>*)<sym> = t1016;

    // 0x14280debc: mov ecx, r15d
    *(bytes<0>*)<sym> = t1016;

    // 0x14280df6b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1017;
    *(uint8_t*)0x7fff001fee0e = t1018;
    *(uint8_t*)0x7fff001fee0d = t1019;
    *(uint8_t*)0x7fff001fee0c = t1020;
    *(uint8_t*)0x7fff001fee0b = t1021;
    *(uint8_t*)0x7fff001fee0a = t1022;
    *(uint8_t*)0x7fff001fee09 = t1023;
    *(uint64_t*)0x7fff001fee08 = v11204;

    // 0x14280df73: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t1017;
    *(uint8_t*)0x7fff001fee46 = t1018;
    *(uint8_t*)0x7fff001fee45 = t1019;
    *(uint8_t*)0x7fff001fee44 = t1020;
    *(uint8_t*)0x7fff001fee43 = t1021;
    *(uint8_t*)0x7fff001fee42 = t1022;
    *(uint8_t*)0x7fff001fee41 = t1023;
    *(uint64_t*)0x7fff001fee40 = v11204;

    // 0x14280df77: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1024;
    *(uint8_t*)0x7fff001fee4e = t1025;
    *(uint8_t*)0x7fff001fee4d = t1026;
    *(uint8_t*)0x7fff001fee4c = t1027;
    *(uint8_t*)0x7fff001fee4b = t1028;
    *(uint8_t*)0x7fff001fee4a = t1029;
    *(uint8_t*)0x7fff001fee49 = t1030;
    *(uint64_t*)0x7fff001fee48 = v11186;

    // 0x14280df80: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1031;
    *(uint8_t*)0x7fff001fee76 = t1032;
    *(uint8_t*)0x7fff001fee75 = t1033;
    *(uint8_t*)0x7fff001fee74 = t1034;
    *(uint8_t*)0x7fff001fee73 = t1035;
    *(uint8_t*)0x7fff001fee72 = t1036;
    *(uint8_t*)0x7fff001fee71 = t1037;
    *(uint64_t*)0x7fff001fee70 = v11247;

    // 0x14280dfe0: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280dfed: cmp r10, r13
    *(bytes<0>*)<sym> = v11355;

    // 0x14280e028: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t1038;
    *(uint8_t*)0x7fff001fef2e = t1039;
    *(uint8_t*)0x7fff001fef2d = t1040;
    *(uint8_t*)0x7fff001fef2c = t1041;
    *(uint8_t*)0x7fff001fef2b = t1042;
    *(uint8_t*)0x7fff001fef2a = t1043;
    *(uint8_t*)0x7fff001fef29 = t1044;
    *(uint64_t*)0x7fff001fef28 = v11489;

    // 0x14280e10a: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1045;
    *(uint8_t*)0x7fff001fef36 = t1046;
    *(uint8_t*)0x7fff001fef35 = t1047;
    *(uint8_t*)0x7fff001fef34 = t1048;
    *(uint8_t*)0x7fff001fef33 = t1049;
    *(uint8_t*)0x7fff001fef32 = t1050;
    *(uint8_t*)0x7fff001fef31 = t1051;
    *(uint64_t*)0x7fff001fef30 = v11771;

    // 0x14280e1c8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1052;
    *(uint8_t*)0x7fff001fef9e = t1053;
    *(uint8_t*)0x7fff001fef9d = t1054;
    *(uint8_t*)0x7fff001fef9c = t1055;
    *(uint8_t*)0x7fff001fef9b = t1056;
    *(uint8_t*)0x7fff001fef9a = t1057;
    *(uint8_t*)0x7fff001fef99 = t1058;
    *(uint64_t*)0x7fff001fef98 = v11955;

    // 0x14280e1e6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1059;
    *(uint8_t*)0x7fff001fefb6 = t1060;
    *(uint8_t*)0x7fff001fefb5 = t1061;
    *(uint8_t*)0x7fff001fefb4 = t1062;
    *(uint8_t*)0x7fff001fefb3 = t1063;
    *(uint8_t*)0x7fff001fefb2 = t1064;
    *(uint8_t*)0x7fff001fefb1 = t1065;
    *(uint64_t*)0x7fff001fefb0 = v11992;

    // 0x14280e205: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1066;
    *(uint8_t*)0x7fff001fefde = t1067;
    *(uint8_t*)0x7fff001fefdd = t1068;
    *(uint8_t*)0x7fff001fefdc = t1069;
    *(uint8_t*)0x7fff001fefdb = t1070;
    *(uint8_t*)0x7fff001fefda = t1071;
    *(uint8_t*)0x7fff001fefd9 = t1072;
    *(uint64_t*)0x7fff001fefd8 = v12031;

    // 0x1403b8924: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1403b8929;

    // 0x1403b8931: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1403b8935;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1073;
    *(uint8_t*)0x7fff001feff6 = t1074;
    *(uint8_t*)0x7fff001feff5 = t1075;
    *(uint8_t*)0x7fff001feff4 = t1076;
    *(uint8_t*)0x7fff001feff3 = t1077;
    *(uint8_t*)0x7fff001feff2 = t1078;
    *(uint8_t*)0x7fff001feff1 = t1079;
    *(uint64_t*)0x7fff001feff0 = v12168;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1080;
    *(uint8_t*)0x7fff001fefee = t1081;
    *(uint8_t*)0x7fff001fefed = t1082;
    *(uint8_t*)0x7fff001fefec = t1083;
    *(uint8_t*)0x7fff001fefeb = t1084;
    *(uint8_t*)0x7fff001fefea = t1085;
    *(uint8_t*)0x7fff001fefe9 = t1086;
    *(uint64_t*)0x7fff001fefe8 = v12176;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1087;
    *(uint8_t*)0x7fff001fefe6 = t1088;
    *(uint8_t*)0x7fff001fefe5 = t1089;
    *(uint8_t*)0x7fff001fefe4 = t1090;
    *(uint8_t*)0x7fff001fefe3 = t1091;
    *(uint8_t*)0x7fff001fefe2 = t1092;
    *(uint8_t*)0x7fff001fefe1 = t1093;
    *(uint64_t*)0x7fff001fefe0 = v12208;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1094;
    *(uint8_t*)0x7fff001fefde = t1095;
    *(uint8_t*)0x7fff001fefdd = t1096;
    *(uint8_t*)0x7fff001fefdc = t1097;
    *(uint8_t*)0x7fff001fefdb = t1098;
    *(uint8_t*)0x7fff001fefda = t1099;
    *(uint8_t*)0x7fff001fefd9 = t1100;
    *(uint64_t*)0x7fff001fefd8 = v12206;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;
```
