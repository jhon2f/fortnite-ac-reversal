# Devirtualized pseudocode — chain driver_14048d24e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d24e` |
| seed | `0x7b0772573916eaea` |
| insns_emulated | `4000` |
| expected_insns | `1772` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1674 |
| raw mem_writes | 6027 |
| stmts after lifting | 3523 |
| constant-only writes before fold | 1892 |
| constant-only writes after fold  | 1892 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1203 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.72 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256b6
```

## CSE common sub-expressions

```
    t1 = (v2855 * v2805)
    t2 = (v2896 * v2805)
    t3 = (v2898 + v2782)
    t4 = (v2902 + 0xfffffffffffffdf0)
    t5 = (v2904 - v2848)
    t6 = (v2920 + v2912)
    t7 = (v2848 + v2857)
    t8 = (v2960 + v2943)
    t9 = (v3790 & v3788)
   t10 = (v3690 + v3602)
   t11 = (v3801 & v3788)
   t12 = zext<?>(v3810)
   t13 = zext<?>(v3813)
   t14 = zext<?>(v3822)
   t15 = (v3839 >> 0x2a)
   t16 = (v3855 & v3788)
   t17 = (v3831 - v3690)
   t18 = (v3879 & v3788)
   t19 = zext<?>(v3896)
   t20 = zext<?>(v3913)
   t21 = (v3864 + 0xfffc)
   t22 = (v3930 & v3788)
   t23 = zext<?>(v3955)
   t24 = zext<?>(v3964)
   t25 = zext<?>(v3972)
   t26 = (v3602 >> 0x2a)
   t27 = zext<?>(v3995)
   t28 = (v3922 << 0x2a)
   t29 = (v4004 | v3881)
   t30 = zext<?>(v4018)
   t31 = zext<?>(v4026)
   t32 = concat(extract<63:8>(v4034), (extract<7:0>(v4026) & extract<7:0>(v3972)))
   t33 = (v4045 ^ v4043)
   t34 = (v4047 * v4043)
   t35 = (v4058 >> 0x3c)
   t36 = (v4067 >> 0x20)
   t37 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t38 = concat(extract<63:8>(v4034), ((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972)))
   t39 = (v4076 ^ v4054)
   t40 = (v4090 * v4043)
   t41 = (v4103 ^ v4101)
   t42 = (v4105 * v4101)
   t43 = (v4116 >> 0x3c)
   t44 = (v4125 >> 0x20)
   t45 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t46 = (v4134 ^ v4112)
   t47 = (v4141 * v4101)
   t48 = (v4097 ^ v4148)
   t49 = (v4159 ^ v4152)
   t50 = (v4170 ^ v4168)
   t51 = (v4172 * v4168)
   t52 = (v4183 >> 0x3c)
   t53 = (v4192 >> 0x20)
   t54 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t55 = (v4201 ^ v4179)
   t56 = (v4208 * v4168)
   t57 = (v4215 ^ v4148)
   t58 = (v4226 ^ v4219)
   t59 = (v4011 ^ v4235)
   t60 = (v4237 * v4235)
   t61 = (v4248 >> 0x3c)
   t62 = (v4257 >> 0x20)
   t63 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
   t64 = (v4228 | v4161)
   t65 = (v4266 ^ v4244)
   t66 = (v4280 * v4235)
   t67 = (v4287 ^ v4148)
   t68 = (v4298 ^ v4291)
   t69 = (v4300 | v4273)
   t70 = concat(extract<63:8>(v4034), ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))
   t71 = concat(extract<63:8>(v4307), ((v4312 == 0) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v4307), (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972)))))
   t73 = concat(extract<63:8>(v4027), (extract<7:0>(v4026) & (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))))
   t74 = concat(extract<63:8>(v4027), ((extract<7:0>(v4026) & (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))) ^ (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))))
   t75 = zext<?>(v4340)
   t76 = zext<?>(v4343)
   t77 = zext<?>(v4348)
   t78 = zext<?>(v4351)
   t79 = zext<?>(v4410)
   t80 = zext<?>(v4413)
   t81 = zext<?>(v4418)
   t82 = zext<?>(v4426)
   t83 = zext<?>(v4435)
   t84 = zext<?>(v4472)
   t85 = zext<?>(v4481)
   t86 = concat(0x0, ((v4498 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4506)
   t88 = zext<?>(v4515)
   t89 = zext<?>(v4523)
   t90 = zext<?>(v4526)
   t91 = (v5028 - v4638)
   t92 = (v5030 - v3242)
   t93 = (v5057 + v5049)
   t94 = (v5403 - v5396)
   t95 = (v5413 + v5405)
   t96 = (v7889 ^ v7885)
   t97 = (v7891 * v7885)
   t98 = (v7902 >> 0x3c)
   t99 = (v7911 >> 0x20)
  t100 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t101 = (v7920 ^ v7898)
  t102 = (v7936 ^ v7934)
  t103 = (v7938 * v7934)
  t104 = (v7949 >> 0x3c)
  t105 = (v7958 >> 0x20)
  t106 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t107 = (v7927 * v7885)
  t108 = (v7967 ^ v7945)
  t109 = (v7978 * v7934)
  t110 = (v7985 ^ v7974)
  t111 = (v7996 ^ v7989)
  t112 = (v8011 ^ v8009)
  t113 = (v8013 * v8009)
  t114 = (v8024 >> 0x3c)
  t115 = (v8033 >> 0x20)
  t116 = (v8035 >> (zext<64>(extract<7:0>(v8026)) & 0x3f))
  t117 = (v8042 ^ v8020)
  t118 = (v8049 * v8009)
  t119 = (v8056 ^ v7974)
  t120 = (v8067 ^ v8060)
  t121 = (v8069 | v7998)
  t122 = concat(0x0, ((v8092 == 1) ? 0x1 : 0x0))
  t123 = (v8098 ^ v8096)
  t124 = (v8100 * v8096)
  t125 = (v8111 >> 0x3c)
  t126 = (v8120 >> 0x20)
  t127 = (v8122 >> (zext<64>(extract<7:0>(v8113)) & 0x3f))
  t128 = (v8129 ^ v8107)
  t129 = (v8136 * v8096)
  t130 = (v8143 ^ v7974)
  t131 = concat(0x0, ((v8169 == 1) ? 0x1 : 0x0))
  t132 = (v8181 ^ v8177)
  t133 = (v8183 * v8177)
  t134 = (v8194 >> 0x3c)
  t135 = (v8203 >> 0x20)
  t136 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t137 = zext<?>(v8219)
  t138 = zext<?>(v8227)
  t139 = (v8212 ^ v8190)
  t140 = (v8246 * v8177)
  t141 = (v8259 ^ v8257)
  t142 = (v8261 * v8257)
  t143 = (v8272 >> 0x3c)
  t144 = (v8281 >> 0x20)
  t145 = (v8283 >> (zext<64>(extract<7:0>(v8274)) & 0x3f))
  t146 = (v8290 ^ v8268)
  t147 = (v8297 * v8257)
  t148 = (v7877 * v8228)
  t149 = (v8336 - v8308)
  t150 = (v8304 ^ v8253)
  t151 = (v8357 ^ v8350)
  t152 = concat(0x0, ((v8364 == 1) ? 0x1 : 0x0))
  t153 = (v8385 ^ v8383)
  t154 = (v8387 * v8383)
  t155 = (v8398 >> 0x3c)
  t156 = (v8407 >> 0x20)
  t157 = (v8409 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t158 = (v8416 ^ v8394)
  t159 = (v8423 * v8383)
  t160 = (v8430 ^ v8253)
  t161 = (v8441 ^ v8434)
  t162 = concat(0x0, ((v8455 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v8470)
  t164 = (v8484 ^ v8480)
  t165 = (v8486 * v8480)
  t166 = (v8497 >> 0x3c)
  t167 = (v8506 >> 0x20)
  t168 = (v8508 >> (zext<64>(extract<7:0>(v8499)) & 0x3f))
  t169 = (v8515 ^ v8493)
  t170 = (v8522 * v8480)
  t171 = concat(0x0, (((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, ((((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)) & 0x1))
  t173 = (v8529 ^ v8253)
  t174 = (v8554 ^ v8547)
  t175 = concat(0x0, ((v8568 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v8583)
  t177 = (v8595 ^ v8593)
  t178 = (v8597 * v8593)
  t179 = (v8608 >> 0x3c)
  t180 = (v8617 >> 0x20)
  t181 = (v8619 >> (zext<64>(extract<7:0>(v8610)) & 0x3f))
  t182 = (v8626 ^ v8604)
  t183 = (v8639 * v8593)
  t184 = (v8646 ^ v8253)
  t185 = (v8346 + v8308)
  t186 = (v8650 - v8657)
  t187 = (v8673 + v8665)
  t188 = zext<?>(v8684)
  t189 = zext<?>(v8687)
  t190 = (v8675 * v8688)
  t191 = (v8706 + v8657)
  t192 = (v8920 - v8710)
  t193 = (v9139 - v8710)
  t194 = (v9141 - v8947)
  t195 = (v9168 + v9149)
  t196 = (v9443 + v8710)
  t197 = (v9466 - v9445)
  t198 = (v9445 + v2792)
  t199 = (v9591 - v8710)
  t200 = (v9598 - v8947)
  t201 = (v9630 + v9622)
  t202 = (v9704 - v9706)
  t203 = (v9716 * v8228)
  t204 = (v9730 | v9732)
  t205 = (v9752 + v9708)
  t206 = (v9754 - v9724)
  t207 = (v9762 * v9734)
  t208 = (v9770 + v9724)
  t209 = (v9830 - v9774)
  t210 = (v9846 + v9774)
  t211 = (v9708 + v3067)
  t212 = (v9858 - v9850)
  t213 = (v9702 - v9880)
  t214 = (v9880 + v9706)
  t215 = (v9904 + v9896)
  t216 = (v9937 & v9939)
  t217 = (v9941 + v9941)
  t218 = (v9939 + v9956)
  t219 = (v9958 - v9948)
  t220 = (v9960 & v9970)
  t221 = (v9979 >> 0x2a)
  t222 = (v9939 >> 0x29)
  t223 = zext<?>(v9995)
  t224 = zext<?>(v10011)
  t225 = (v9962 & v9970)
  t226 = zext<?>(v10035)
  t227 = zext<?>(v10044)
  t228 = (v10045 << 0x2a)
  t229 = (v10053 | v10020)
  t230 = concat(extract<63:8>(v9948), ((v8169 == 0) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v9948), (((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v9948), ((((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)) | ((v8003 == 0) ? 0x1 : 0x0)))
  t233 = zext<?>(v10102)
  t234 = (v10112 - v10060)
  t235 = (v10137 | v9728)
  t236 = (v10185 * v10114)
  t237 = (v10202 - v10060)
  t238 = (v10223 - v10198)
  t239 = (v10198 + v10060)
  t240 = (v10198 + v10235)
  t241 = (v10251 - v10241)
  t242 = (v10114 - v10241)
  t243 = (v10235 + v10239)
  t244 = (v10253 - v10060)
  t245 = (v10361 * v10353)
  t246 = (v10367 - v10363)
  t247 = (v10369 + v10341)
  t248 = (v10353 - v10363)
  t249 = (v10363 + v5196)
  t250 = (v10385 - v10401)
  t251 = (v10393 + v10401)
  t252 = (v10444 - v4610)
  t253 = (v10454 + v10446)
  t254 = (v10456 * v10466)
  t255 = (v10484 + v4640)
  t256 = zext<?>(v10547)
  t257 = concat(extract<63:8>(v10548), (((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v10548), ((((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)) & 0x1))
  t259 = zext<?>(v10583)
  t260 = zext<?>(v10586)
  t261 = zext<?>(v10589)
  t262 = concat(extract<63:8>(v10584), ((v8169 == 0) ? 0x1 : 0x0))
  t263 = concat(extract<63:8>(v10584), (((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v10584), ((((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)) | ((v8074 == 0) ? 0x1 : 0x0)))
  t265 = zext<?>(v10613)
  t266 = concat(extract<63:8>(v10584), 0x0)
  t267 = zext<?>(v10635)
  t268 = zext<?>(v10661)
  t269 = (v10676 * v10531)
  t270 = extract<127:64>((zext<?>(v10676) * 0x8e7653dedd6d007e))
  t271 = (v10687 + v4724)
  t272 = ((v10692 + v4745) + zext<?>(v10702))
  t273 = zext<?>(v10826)
  t274 = zext<?>(v10834)
  t275 = (v10849 * v10178)
  t276 = zext<?>(v10902)
  t277 = (v10919 >> 0x1f)
  t278 = zext<?>(v10946)
  t279 = zext<?>(v10949)
  t280 = concat(0x0, (((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v10991)
  t283 = zext<?>(v11002)
  t284 = zext<?>(v11010)
  t285 = zext<?>(v11019)
  t286 = zext<?>(v11028)
  t287 = (v11020 << 0x1f)
  t288 = (v11057 >> 0x3e)
  t289 = concat(0x0, extract<7:0>(v11059))
  t290 = concat(0x0, (((~(v11077) & ~(v11081)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v11085)
  t292 = concat(extract<63:8>(v11086), ((v11099 == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, ((((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0) & ((v11099 == 1) ? 0x1 : 0x0)))
  t294 = concat(0x0, (((((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0) & ((v11099 == 1) ? 0x1 : 0x0)) | (((~(v11077) & ~(v11081)) == 1) ? 0x1 : 0x0)))
  t295 = concat(extract<63:8>(v11086), (((~(v11119) & ~(v11123)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v11127)
  t297 = zext<?>(v11136)
  t298 = concat(extract<63:8>(v11137), ((v11150 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, (extract<7:0>(v11059) + (((((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0) & ((v11099 == 1) ? 0x1 : 0x0)) | (((~(v11077) & ~(v11081)) == 1) ? 0x1 : 0x0))))
  t300 = concat(0x0, ((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & ((v11150 == 1) ? 0x1 : 0x0)))
  t301 = concat(0x0, (((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & ((v11150 == 1) ? 0x1 : 0x0)) | (((~(v11119) & ~(v11123)) == 1) ? 0x1 : 0x0)))
  t302 = concat(0x0, ((((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & ((v11150 == 1) ? 0x1 : 0x0)) | (((~(v11119) & ~(v11123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11059)))
  t303 = concat(0x0, ((extract<7:0>(v11059) + (((((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0) & ((v11099 == 1) ? 0x1 : 0x0)) | (((~(v11077) & ~(v11081)) == 1) ? 0x1 : 0x0))) - ((((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & ((v11150 == 1) ? 0x1 : 0x0)) | (((~(v11119) & ~(v11123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11059))))
  t304 = (v11043 & v11200)
  t305 = zext<?>(v11210)
  t306 = (v11211 << 0x3e)
  t307 = (v11202 - v10883)
  t308 = (v11220 + v11213)
  t309 = (v11246 - v10883)
  t310 = (v11253 - v11238)
  t311 = (v11269 + v11261)
  t312 = (v10883 + v11238)
  t313 = (v11238 + v10868)
  t314 = (v11295 - v11287)
  t315 = (v11356 * v9734)
  t316 = (v11376 - v11368)
  t317 = (v11390 - v11368)
  t318 = (v11368 + v11386)
  t319 = (v11392 - v11386)
  t320 = (v11386 + v11364)
  t321 = -(v11436)
  t322 = (v11466 + v11464)
  t323 = (v11468 + v6239)
  t324 = (v11484 * v11476)
  t325 = (v11490 - v11486)
  t326 = (v11492 + v11464)
  t327 = (v11476 - v11486)
  t328 = (v11512 - v11508)
  t329 = (v11534 + v11486)
  t330 = (v11542 + v11508)
  t331 = (v11566 * v11568)
  t332 = (v11570 + v10060)
  t333 = (v10824 - v11584)
  t334 = (v11599 + v11591)
  t335 = (v11601 * v11568)
  t336 = (v11615 + v11609)
  t337 = (v11631 | v8359)
  t338 = -(v11644)
  t339 = concat(extract<63:8>(v11609), 0x0)
  t340 = (v11633 | v8563)
  t341 = concat(extract<63:8>(v11623), ((v11670 == 0) ? 0x1 : 0x0))
  t342 = concat(extract<63:8>(v11623), (((v11670 == 0) ? 0x1 : 0x0) & 0x10))
  t343 = zext<?>(v11841)
  t344 = zext<?>(v11846)
  t345 = (v11847 | v11236)
  t346 = (v11854 * v11648)
  t347 = (v11867 - v11644)
  t348 = (v11874 - v11861)
  t349 = (v11890 + v11882)
  t350 = (v11914 + v11906)
  t351 = -(v11906)
  t352 = (v12031 * v11844)
  t353 = (v12037 * v11844)
  t354 = (v12043 + v12039)
  t355 = (v12039 - v12053)
  t356 = (v12065 + v12057)
  t357 = (v12067 * v8688)
  t358 = (v12057 - v12075)
  t359 = (v12087 + v12079)
  t360 = (v12079 - v12097)
  t361 = (v12109 + v12101)
  t362 = (v12131 + v12123)
  t363 = (v12153 + v12145)
  t364 = (v12033 + v3002)
  t365 = (v12167 + v12053)
  t366 = (v12175 + v12075)
  t367 = (v12183 + v12097)
  t368 = (v12223 + v12215)
  t369 = (v12225 + v11674)
  t370 = zext<?>(v12295)
  t371 = (v12408 * v12406)
  t372 = (v12414 >> 0x20)
  t373 = (v12423 >> 0x3c)
  t374 = (v12416 >> (zext<64>(extract<7:0>(v12425)) & 0x3f))
  t375 = (v12432 ^ v12410)
  t376 = (v12441 * v12406)
  t377 = (v12448 ^ v12402)
  t378 = (v12404 << 0x30)
  t379 = (v12459 | v12298)
  t380 = (v12473 * v12452)
  t381 = -(v12475)
  t382 = (v12491 * v12452)
  t383 = (v12497 ^ v12402)
  t384 = (v12499 ^ v12493)
  t385 = (v12513 * v12452)
  t386 = (v12519 - v12515)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2050)
  t395 = extract<55:48>(v2050)
  t396 = extract<47:40>(v2050)
  t397 = extract<39:32>(v2050)
  t398 = extract<31:24>(v2050)
  t399 = extract<23:16>(v2050)
  t400 = extract<15:8>(v2050)
  t401 = extract<63:56>(v2054)
  t402 = extract<55:48>(v2054)
  t403 = extract<47:40>(v2054)
  t404 = extract<39:32>(v2054)
  t405 = extract<31:24>(v2054)
  t406 = extract<23:16>(v2054)
  t407 = extract<15:8>(v2054)
  t408 = extract<63:56>(v2058)
  t409 = extract<55:48>(v2058)
  t410 = extract<47:40>(v2058)
  t411 = extract<39:32>(v2058)
  t412 = extract<31:24>(v2058)
  t413 = extract<23:16>(v2058)
  t414 = extract<15:8>(v2058)
  t415 = extract<63:56>(v2056)
  t416 = extract<55:48>(v2056)
  t417 = extract<47:40>(v2056)
  t418 = extract<39:32>(v2056)
  t419 = extract<31:24>(v2056)
  t420 = extract<23:16>(v2056)
  t421 = extract<15:8>(v2056)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2053)
  t430 = extract<55:48>(v2053)
  t431 = extract<47:40>(v2053)
  t432 = extract<39:32>(v2053)
  t433 = extract<31:24>(v2053)
  t434 = extract<23:16>(v2053)
  t435 = extract<15:8>(v2053)
  t436 = extract<63:56>(v2055)
  t437 = extract<55:48>(v2055)
  t438 = extract<47:40>(v2055)
  t439 = extract<39:32>(v2055)
  t440 = extract<31:24>(v2055)
  t441 = extract<23:16>(v2055)
  t442 = extract<15:8>(v2055)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v2403)
  t451 = extract<55:48>(v2403)
  t452 = extract<47:40>(v2403)
  t453 = extract<39:32>(v2403)
  t454 = extract<31:24>(v2403)
  t455 = extract<23:16>(v2403)
  t456 = extract<15:8>(v2403)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2805)
  t472 = extract<55:48>(v2805)
  t473 = extract<47:40>(v2805)
  t474 = extract<39:32>(v2805)
  t475 = extract<31:24>(v2805)
  t476 = extract<23:16>(v2805)
  t477 = extract<15:8>(v2805)
  t478 = extract<63:56>(v2818)
  t479 = extract<55:48>(v2818)
  t480 = extract<47:40>(v2818)
  t481 = extract<39:32>(v2818)
  t482 = extract<31:24>(v2818)
  t483 = extract<23:16>(v2818)
  t484 = extract<15:8>(v2818)
  t485 = extract<63:56>(v2930)
  t486 = extract<55:48>(v2930)
  t487 = extract<47:40>(v2930)
  t488 = extract<39:32>(v2930)
  t489 = extract<31:24>(v2930)
  t490 = extract<23:16>(v2930)
  t491 = extract<15:8>(v2930)
  t492 = extract<63:56>(v2976)
  t493 = extract<55:48>(v2976)
  t494 = extract<47:40>(v2976)
  t495 = extract<39:32>(v2976)
  t496 = extract<31:24>(v2976)
  t497 = extract<23:16>(v2976)
  t498 = extract<15:8>(v2976)
  t499 = extract<63:56>(v3041)
  t500 = extract<55:48>(v3041)
  t501 = extract<47:40>(v3041)
  t502 = extract<39:32>(v3041)
  t503 = extract<31:24>(v3041)
  t504 = extract<23:16>(v3041)
  t505 = extract<15:8>(v3041)
  t506 = extract<63:56>(v3067)
  t507 = extract<55:48>(v3067)
  t508 = extract<47:40>(v3067)
  t509 = extract<39:32>(v3067)
  t510 = extract<31:24>(v3067)
  t511 = extract<23:16>(v3067)
  t512 = extract<15:8>(v3067)
  t513 = extract<63:56>(v3080)
  t514 = extract<55:48>(v3080)
  t515 = extract<47:40>(v3080)
  t516 = extract<39:32>(v3080)
  t517 = extract<31:24>(v3080)
  t518 = extract<23:16>(v3080)
  t519 = extract<15:8>(v3080)
  t520 = extract<63:56>(v3093)
  t521 = extract<55:48>(v3093)
  t522 = extract<47:40>(v3093)
  t523 = extract<39:32>(v3093)
  t524 = extract<31:24>(v3093)
  t525 = extract<23:16>(v3093)
  t526 = extract<15:8>(v3093)
  t527 = extract<63:56>(v3106)
  t528 = extract<55:48>(v3106)
  t529 = extract<47:40>(v3106)
  t530 = extract<39:32>(v3106)
  t531 = extract<31:24>(v3106)
  t532 = extract<23:16>(v3106)
  t533 = extract<15:8>(v3106)
  t534 = extract<63:56>(v3119)
  t535 = extract<55:48>(v3119)
  t536 = extract<47:40>(v3119)
  t537 = extract<39:32>(v3119)
  t538 = extract<31:24>(v3119)
  t539 = extract<23:16>(v3119)
  t540 = extract<15:8>(v3119)
  t541 = extract<31:0>(v3799)
  t542 = (v3810 - 0xc915d78b)
  t543 = (v3813 + 0xffffd60d)
  t544 = (v3881 - v3857)
  t545 = (extract<31:0>(v3841) + zext<?>(v3890))
  t546 = (v3896 + 0xffffffff)
  t547 = (v3938 - v3881)
  t548 = (v3913 + zext<?>(v3947))
  t549 = (v3955 >> 0x15)
  t550 = (v3964 & 0x1)
  t551 = (v3803 - v3792)
  t552 = (extract<31:0>(v3980) + zext<?>(v3989))
  t553 = (v3995 >> 0x15)
  t554 = (v4018 & 0x1)
  t555 = ((extract<7:0>(v4026) & (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))) ^ (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972)))))
  t556 = zext<?>(v4339)
  t557 = (v3822 * v4340)
  t558 = extract<31:0>((v4344 + v3781))
  t559 = (v4348 + 0x29f3)
  t560 = extract<15:8>(v4351)
  t561 = extract<15:0>(v4351)
  t562 = extract<31:0>((0x4 + v3799))
  t563 = (v4410 * v4340)
  t564 = (extract<31:0>(v3799) >> 0xe)
  t565 = (v4418 + 0x3ffd)
  t566 = (v4426 * v4340)
  t567 = (v4413 + 0x3ffe)
  t568 = (v4472 & 0x3fff)
  t569 = (extract<15:0>(v4481) - 0x2)
  t570 = (extract<31:0>(v4504) + v4435)
  t571 = (v4506 << 0xe)
  t572 = extract<31:0>((v4516 + v4482))
  t573 = (v4523 + 0xffffc000)
  t574 = extract<15:8>(v4526)
  t575 = extract<15:0>(v4526)
  t576 = extract<63:56>(v5030)
  t577 = extract<55:48>(v5030)
  t578 = extract<47:40>(v5030)
  t579 = extract<39:32>(v5030)
  t580 = extract<31:24>(v5030)
  t581 = extract<23:16>(v5030)
  t582 = extract<15:8>(v5030)
  t583 = (v8147 - v8154)
  t584 = (extract<31:0>(v8171) & extract<31:0>(v8094))
  t585 = (v8219 | 0x1)
  t586 = extract<63:56>(v8228)
  t587 = extract<55:48>(v8228)
  t588 = extract<47:40>(v8228)
  t589 = extract<39:32>(v8228)
  t590 = extract<31:24>(v8227)
  t591 = extract<23:16>(v8227)
  t592 = extract<15:8>(v8227)
  t593 = extract<63:56>(v8359)
  t594 = extract<55:48>(v8359)
  t595 = extract<47:40>(v8359)
  t596 = extract<39:32>(v8359)
  t597 = extract<31:24>(v8359)
  t598 = extract<23:16>(v8359)
  t599 = extract<15:8>(v8359)
  t600 = ((v8364 == 1) ? 0x1 : 0x0)
  t601 = extract<63:56>(v8450)
  t602 = extract<55:48>(v8450)
  t603 = extract<47:40>(v8450)
  t604 = extract<39:32>(v8450)
  t605 = extract<31:24>(v8450)
  t606 = extract<23:16>(v8450)
  t607 = extract<15:8>(v8450)
  t608 = extract<31:0>(v8468)
  t609 = ((v8455 == 1) ? 0x1 : 0x0)
  t610 = extract<63:56>(v8563)
  t611 = extract<55:48>(v8563)
  t612 = extract<47:40>(v8563)
  t613 = extract<39:32>(v8563)
  t614 = extract<31:24>(v8563)
  t615 = extract<23:16>(v8563)
  t616 = extract<15:8>(v8563)
  t617 = extract<31:0>(v8581)
  t618 = ((v8568 == 1) ? 0x1 : 0x0)
  t619 = ((((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)) & 0x1)
  t620 = zext<?>(v8683)
  t621 = (v8684 & v8583)
  t622 = extract<63:56>(v8688)
  t623 = extract<55:48>(v8688)
  t624 = extract<47:40>(v8688)
  t625 = extract<39:32>(v8688)
  t626 = extract<31:24>(v8687)
  t627 = extract<23:16>(v8687)
  t628 = extract<15:8>(v8687)
  t629 = extract<63:56>(v8947)
  t630 = extract<55:48>(v8947)
  t631 = extract<47:40>(v8947)
  t632 = extract<39:32>(v8947)
  t633 = extract<31:24>(v8947)
  t634 = extract<23:16>(v8947)
  t635 = extract<15:8>(v8947)
  t636 = extract<63:56>(v9653)
  t637 = extract<55:48>(v9653)
  t638 = extract<47:40>(v9653)
  t639 = extract<39:32>(v9653)
  t640 = extract<31:24>(v9653)
  t641 = extract<23:16>(v9653)
  t642 = extract<15:8>(v9653)
  t643 = extract<63:56>(v9734)
  t644 = extract<55:48>(v9734)
  t645 = extract<47:40>(v9734)
  t646 = extract<39:32>(v9734)
  t647 = extract<31:24>(v9734)
  t648 = extract<23:16>(v9734)
  t649 = extract<15:8>(v9734)
  t650 = extract<63:56>(v9918)
  t651 = extract<55:48>(v9918)
  t652 = extract<47:40>(v9918)
  t653 = extract<39:32>(v9918)
  t654 = extract<31:24>(v9918)
  t655 = extract<23:16>(v9918)
  t656 = extract<15:8>(v9918)
  t657 = (extract<31:0>(v9988) & 0x42341)
  t658 = (v9972 - v9956)
  t659 = (extract<31:0>(v9981) + zext<?>(v10005))
  t660 = (v9972 - v10020)
  t661 = (v10011 - (v9995 + zext<?>(v10029)))
  t662 = (v10035 + 0x211a0)
  t663 = ((((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)) | ((v8003 == 0) ? 0x1 : 0x0))
  t664 = zext<?>(v10101)
  t665 = extract<63:56>(v10178)
  t666 = extract<55:48>(v10178)
  t667 = extract<47:40>(v10178)
  t668 = extract<39:32>(v10178)
  t669 = extract<31:24>(v10178)
  t670 = extract<23:16>(v10178)
  t671 = extract<15:8>(v10178)
  t672 = extract<63:56>(v10204)
  t673 = extract<55:48>(v10204)
  t674 = extract<47:40>(v10204)
  t675 = extract<39:32>(v10204)
  t676 = extract<31:24>(v10204)
  t677 = extract<23:16>(v10204)
  t678 = extract<15:8>(v10204)
  t679 = extract<63:56>(v10322)
  t680 = extract<55:48>(v10322)
  t681 = extract<47:40>(v10322)
  t682 = extract<39:32>(v10322)
  t683 = extract<31:24>(v10322)
  t684 = extract<23:16>(v10322)
  t685 = extract<15:8>(v10322)
  t686 = extract<63:56>(v10425)
  t687 = extract<55:48>(v10425)
  t688 = extract<47:40>(v10425)
  t689 = extract<39:32>(v10425)
  t690 = extract<31:24>(v10425)
  t691 = extract<23:16>(v10425)
  t692 = extract<15:8>(v10425)
  t693 = extract<63:56>(v10466)
  t694 = extract<55:48>(v10466)
  t695 = extract<47:40>(v10466)
  t696 = extract<39:32>(v10466)
  t697 = extract<31:24>(v10466)
  t698 = extract<23:16>(v10466)
  t699 = extract<15:8>(v10466)
  t700 = extract<63:56>(v10488)
  t701 = extract<55:48>(v10488)
  t702 = extract<47:40>(v10488)
  t703 = extract<39:32>(v10488)
  t704 = extract<31:24>(v10488)
  t705 = extract<23:16>(v10488)
  t706 = extract<15:8>(v10488)
  t707 = ((((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)) & 0x1)
  t708 = zext<?>(v10582)
  t709 = (v10586 & v10583)
  t710 = extract<31:0>(v10606)
  t711 = ((((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)) | ((v8074 == 0) ? 0x1 : 0x0))
  t712 = zext<?>(v10634)
  t713 = (0x1 | v10589)
  t714 = extract<63:56>(v10700)
  t715 = extract<55:48>(v10700)
  t716 = extract<47:40>(v10700)
  t717 = extract<39:32>(v10700)
  t718 = extract<31:24>(v10700)
  t719 = extract<23:16>(v10700)
  t720 = extract<15:8>(v10700)
  t721 = extract<63:56>(v10719)
  t722 = extract<55:48>(v10719)
  t723 = extract<47:40>(v10719)
  t724 = extract<39:32>(v10719)
  t725 = extract<31:24>(v10719)
  t726 = extract<23:16>(v10719)
  t727 = extract<15:8>(v10719)
  t728 = extract<31:0>(v10824)
  t729 = extract<63:56>(v10849)
  t730 = extract<55:48>(v10849)
  t731 = extract<47:40>(v10849)
  t732 = extract<39:32>(v10849)
  t733 = extract<31:24>(v10849)
  t734 = extract<23:16>(v10849)
  t735 = extract<15:8>(v10849)
  t736 = extract<63:56>(v10868)
  t737 = extract<55:48>(v10868)
  t738 = extract<47:40>(v10868)
  t739 = extract<39:32>(v10868)
  t740 = extract<31:24>(v10868)
  t741 = extract<23:16>(v10868)
  t742 = extract<15:8>(v10868)
  t743 = (v10834 & 0x7fffffff)
  t744 = extract<31:0>(v10921)
  t745 = -(v10902)
  t746 = (v10946 + extract<31:0>(v10972))
  t747 = (v10991 & 0x7fffffff)
  t748 = (v10991 - v10949)
  t749 = (v11010 - extract<31:0>(v10989))
  t750 = (0x7fffffff & v11019)
  t751 = -(v11002)
  t752 = (extract<31:0>(v10921) + extract<31:0>(v10972))
  t753 = (v11085 & 0x7fffffff)
  t754 = (v11028 - v11002)
  t755 = (v10949 + extract<31:0>(v10989))
  t756 = -(v11127)
  t757 = (v11136 & 0x7fffffff)
  t758 = ((extract<7:0>(v11059) + (((((~(v10966) & ~(v10970)) == 1) ? 0x1 : 0x0) & ((v11099 == 1) ? 0x1 : 0x0)) | (((~(v11077) & ~(v11081)) == 1) ? 0x1 : 0x0))) - ((((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & ((v11150 == 1) ? 0x1 : 0x0)) | (((~(v11119) & ~(v11123)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11059)))
  t759 = zext<?>(v11209)
  t760 = extract<63:56>(v11333)
  t761 = extract<55:48>(v11333)
  t762 = extract<47:40>(v11333)
  t763 = extract<39:32>(v11333)
  t764 = extract<31:24>(v11333)
  t765 = extract<23:16>(v11333)
  t766 = extract<15:8>(v11333)
  t767 = extract<63:56>(v11674)
  t768 = extract<55:48>(v11674)
  t769 = extract<47:40>(v11674)
  t770 = extract<39:32>(v11674)
  t771 = extract<31:24>(v11674)
  t772 = extract<23:16>(v11674)
  t773 = extract<15:8>(v11674)
  t774 = extract<63:56>(v11687)
  t775 = extract<55:48>(v11687)
  t776 = extract<47:40>(v11687)
  t777 = extract<39:32>(v11687)
  t778 = extract<31:24>(v11687)
  t779 = extract<23:16>(v11687)
  t780 = extract<15:8>(v11687)
  t781 = extract<63:56>(v11700)
  t782 = extract<55:48>(v11700)
  t783 = extract<47:40>(v11700)
  t784 = extract<39:32>(v11700)
  t785 = extract<31:24>(v11700)
  t786 = extract<23:16>(v11700)
  t787 = extract<15:8>(v11700)
  t788 = extract<63:56>(v11713)
  t789 = extract<55:48>(v11713)
  t790 = extract<47:40>(v11713)
  t791 = extract<39:32>(v11713)
  t792 = extract<31:24>(v11713)
  t793 = extract<23:16>(v11713)
  t794 = extract<15:8>(v11713)
  t795 = extract<63:56>(v11726)
  t796 = extract<55:48>(v11726)
  t797 = extract<47:40>(v11726)
  t798 = extract<39:32>(v11726)
  t799 = extract<31:24>(v11726)
  t800 = extract<23:16>(v11726)
  t801 = extract<15:8>(v11726)
  t802 = extract<63:56>(v11739)
  t803 = extract<55:48>(v11739)
  t804 = extract<47:40>(v11739)
  t805 = extract<39:32>(v11739)
  t806 = extract<31:24>(v11739)
  t807 = extract<23:16>(v11739)
  t808 = extract<15:8>(v11739)
  t809 = extract<63:56>(v11752)
  t810 = extract<55:48>(v11752)
  t811 = extract<47:40>(v11752)
  t812 = extract<39:32>(v11752)
  t813 = extract<31:24>(v11752)
  t814 = extract<23:16>(v11752)
  t815 = extract<15:8>(v11752)
  t816 = extract<63:56>(v11765)
  t817 = extract<55:48>(v11765)
  t818 = extract<47:40>(v11765)
  t819 = extract<39:32>(v11765)
  t820 = extract<31:24>(v11765)
  t821 = extract<23:16>(v11765)
  t822 = extract<15:8>(v11765)
  t823 = extract<63:56>(v11456)
  t824 = extract<55:48>(v11456)
  t825 = extract<47:40>(v11456)
  t826 = extract<39:32>(v11456)
  t827 = extract<31:24>(v11456)
  t828 = extract<23:16>(v11456)
  t829 = extract<15:8>(v11456)
  t830 = extract<63:56>(v11558)
  t831 = extract<55:48>(v11558)
  t832 = extract<47:40>(v11558)
  t833 = extract<39:32>(v11558)
  t834 = extract<31:24>(v11558)
  t835 = extract<23:16>(v11558)
  t836 = extract<15:8>(v11558)
  t837 = extract<63:56>(v11574)
  t838 = extract<55:48>(v11574)
  t839 = extract<47:40>(v11574)
  t840 = extract<39:32>(v11574)
  t841 = extract<31:24>(v11574)
  t842 = extract<23:16>(v11574)
  t843 = extract<15:8>(v11574)
  t844 = extract<63:56>(v11623)
  t845 = extract<55:48>(v11623)
  t846 = extract<47:40>(v11623)
  t847 = extract<39:32>(v11623)
  t848 = extract<31:24>(v11623)
  t849 = extract<23:16>(v11623)
  t850 = extract<15:8>(v11623)
  t851 = (((v11670 == 0) ? 0x1 : 0x0) & 0x10)
  t852 = zext<?>(v11840)
  t853 = (v11841 & v8227)
  t854 = extract<63:56>(v11936)
  t855 = extract<55:48>(v11936)
  t856 = extract<47:40>(v11936)
  t857 = extract<39:32>(v11936)
  t858 = extract<31:24>(v11936)
  t859 = extract<23:16>(v11936)
  t860 = extract<15:8>(v11936)
  t861 = concat(v11755, v11756, v11757, v11758, v11759, v11760, v11761, v11762, v11742, v11743, v11744, v11745, v11746, v11747, v11748, v11749)
  t862 = extract<63:56>(v12279)
  t863 = extract<55:48>(v12279)
  t864 = extract<47:40>(v12279)
  t865 = extract<39:32>(v12279)
  t866 = extract<31:24>(v12279)
  t867 = extract<23:16>(v12279)
  t868 = extract<15:8>(v12279)
  t869 = extract<63:56>(v12287)
  t870 = extract<55:48>(v12287)
  t871 = extract<47:40>(v12287)
  t872 = extract<39:32>(v12287)
  t873 = extract<31:24>(v12287)
  t874 = extract<23:16>(v12287)
  t875 = extract<15:8>(v12287)
  t876 = extract<63:56>(v12320)
  t877 = extract<55:48>(v12320)
  t878 = extract<47:40>(v12320)
  t879 = extract<39:32>(v12320)
  t880 = extract<31:24>(v12320)
  t881 = extract<23:16>(v12320)
  t882 = extract<15:8>(v12320)
  t883 = extract<63:56>(v12318)
  t884 = extract<55:48>(v12318)
  t885 = extract<47:40>(v12318)
  t886 = extract<39:32>(v12318)
  t887 = extract<31:24>(v12318)
  t888 = extract<23:16>(v12318)
  t889 = extract<15:8>(v12318)
  t890 = extract<7:0>(v12466)
  t891 = (0x2 * extract<7:0>(v12466))
  t892 = (0x3 * extract<7:0>(v12466))
  t893 = (0x4 * extract<7:0>(v12466))
  t894 = (0x5 * extract<7:0>(v12466))
  t895 = (0x6 * extract<7:0>(v12466))
  t896 = (0x7 * extract<7:0>(v12466))
  t897 = (0x8 * extract<7:0>(v12466))
  t898 = (0x9 * extract<7:0>(v12466))
  t899 = (0xa * extract<7:0>(v12466))
  t900 = (0xb * extract<7:0>(v12466))
  t901 = (0xc * extract<7:0>(v12466))
  t902 = (0xd * extract<7:0>(v12466))
  t903 = (0xe * extract<7:0>(v12466))
  t904 = (0xf * extract<7:0>(v12466))
  t905 = (0x10 * extract<7:0>(v12466))
  t906 = (0x11 * extract<7:0>(v12466))
  t907 = (0x12 * extract<7:0>(v12466))
  t908 = (0x13 * extract<7:0>(v12466))
  t909 = (0x14 * extract<7:0>(v12466))
  t910 = (0x15 * extract<7:0>(v12466))
  t911 = (0x16 * extract<7:0>(v12466))
  t912 = (0x17 * extract<7:0>(v12466))
  t913 = (0x18 * extract<7:0>(v12466))
  t914 = (0x19 * extract<7:0>(v12466))
  t915 = (0x1a * extract<7:0>(v12466))
  t916 = (0x1b * extract<7:0>(v12466))
  t917 = (0x1c * extract<7:0>(v12466))
  t918 = (0x1d * extract<7:0>(v12466))
  t919 = (0x1e * extract<7:0>(v12466))
  t920 = (0x1f * extract<7:0>(v12466))
  t921 = (0x20 * extract<7:0>(v12466))
  t922 = (0x21 * extract<7:0>(v12466))
  t923 = (0x22 * extract<7:0>(v12466))
  t924 = (0x23 * extract<7:0>(v12466))
  t925 = (0x24 * extract<7:0>(v12466))
  t926 = (0x25 * extract<7:0>(v12466))
  t927 = (0x26 * extract<7:0>(v12466))
  t928 = (0x27 * extract<7:0>(v12466))
  t929 = (0x28 * extract<7:0>(v12466))
  t930 = (0x29 * extract<7:0>(v12466))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141642433: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14142d5c1: mov rbp, rsp
    rbp = v2770;

    // 0x14142d5cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14142d5d6: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14142d5e2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14142d5fa: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14142d619: imul rdi, rsi
    rdi = t1;

    // 0x14142d640: mov r8, rdx
    r8 = v2892;

    // 0x14142d64d: imul r14, rsi
    r14 = t2;

    // 0x14142d651: lea rdx, [r14 + rbp]
    rdx = t3;

    // 0x14142d655: add rdx, -0x210
    rdx = t4;

    // 0x14142d65c: sub rdx, rcx
    rdx = t5;

    // 0x14142d669: add rsi, rdx
    rsi = t6;

    // 0x14142d66c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14142d675: imul rsi, r8
    rsi = v2922;

    // 0x14142d679: mov r13, r8
    r13 = v2894;

    // 0x14142d680: add rcx, rdi
    rcx = t7;

    // 0x14142d683: add rcx, rsi
    rcx = t8;

    // 0x14142d686: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14142d695: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14142d6a4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14142d6d1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14142d6dd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14142d6e9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14142d6f8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14142d704: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14142d713: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14142d722: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14142d749: mov r8, rbx
    r8 = v3134;

    // 0x14142d74c: xor r8, rsi
    r8 = v3136;

    // 0x14142d753: mov rcx, r8
    rcx = v3147;

    // 0x14142d75a: mov rdx, r8
    rdx = v3147;

    // 0x14142d771: mov r9, rbx
    r9 = v3134;

    // 0x14142d774: xor r9, r8
    r9 = v3183;

    // 0x14142d77b: mov rcx, r9
    rcx = v3194;

    // 0x14142d782: mov rax, r9
    rax = v3194;

    // 0x14142d797: mov rcx, rax
    rcx = v3234;

    // 0x14142d7cc: mov r8, rcx
    r8 = v3238;

    // 0x14142d7ea: mov r9, rbx
    r9 = v3134;

    // 0x14142d7ed: xor r9, rdx
    r9 = v3321;

    // 0x14142d7f4: mov rcx, r9
    rcx = v3332;

    // 0x14142d7fb: mov r10, r9
    r10 = v3332;

    // 0x14142d829: or rcx, rsi
    rcx = v3310;

    // 0x14142d839: mov r9, rbx
    r9 = v3134;

    // 0x14142d83c: xor r9, rsi
    r9 = v3419;

    // 0x14142d843: mov rcx, r9
    rcx = v3430;

    // 0x14142d84a: mov r10, r9
    r10 = v3430;

    // 0x14142d887: mov r8, r11
    r8 = v2844;

    // 0x14142d89e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3054;

    // 0x14142d8b7: mov r9, rbx
    r9 = v3134;

    // 0x14142d8ba: xor r9, rsi
    r9 = v3551;

    // 0x14142d8c1: mov rcx, r9
    rcx = v3573;

    // 0x14142d8c8: mov rdx, r9
    rdx = v3573;

    // 0x14142d8d2: add r11, rdi
    r11 = v2857;

    // 0x14142d8e6: mov rdi, rbx
    rdi = v3134;

    // 0x14142d8e9: xor rdi, rsi
    rdi = v3621;

    // 0x14142d8f0: mov rcx, rdi
    rcx = v3632;

    // 0x14142d8f7: mov r9, rdi
    r9 = v3632;

    // 0x14142d932: imul r15, rax
    r15 = v3291;

    // 0x14142d952: mov r12, rdx
    r12 = v3716;

    // 0x14142d95f: imul r12, r13
    r12 = v3748;

    // 0x14142d977: mov r9, r11
    r9 = v3602;

    // 0x14142d97a: and r9, rdx
    r9 = t9;

    // 0x14142d97d: lea r8, [rcx + r11]
    r8 = t10;

    // 0x14142d981: mov rbx, r8
    rbx = v3799;

    // 0x14142d984: and rbx, rdx
    rbx = t11;

    // 0x14142d987: mov esi, r8d
    rsi = t12;

    // 0x14142d98a: sub esi, r13d
    rsi = t13;

    // 0x14142d98d: add esi, 0xffffd60d
    rsi = t14;

    // 0x14142d993: add r14, r10
    r14 = v2898;

    // 0x14142d996: mov r10, r14
    r10 = v3831;

    // 0x14142d999: shr r10, 0x2a
    r10 = t15;

    // 0x14142d9a0: mov rax, r14
    rax = v3831;

    // 0x14142d9a3: and rax, rdx
    rax = t16;

    // 0x14142d9a6: sub r14, rcx
    r14 = t17;

    // 0x14142d9ad: mov r15, r14
    r15 = v3864;

    // 0x14142d9b0: and r15, rdx
    r15 = t18;

    // 0x14142d9b6: adc r10d, 0
    r10 = t19;

    // 0x14142d9be: adc r10d, -1
    r10 = t20;

    // 0x14142d9c2: sub r10d, ecx
    r10 = t20;

    // 0x14142d9c5: add r14, 0xfffc
    r14 = t21;

    // 0x14142d9cc: and r14, rdx
    r14 = t22;

    // 0x14142d9d2: mov edi, r10d
    rdi = t20;

    // 0x14142d9d5: adc edi, 0
    rdi = t23;

    // 0x14142d9d8: shr edi, 0x15
    rdi = t24;

    // 0x14142d9db: and edi, 1
    rdi = t25;

    // 0x14142d9de: shr r11, 0x2a
    r11 = t26;

    // 0x14142d9e5: adc r11d, ecx
    r11 = t27;

    // 0x14142d9e8: shl r10, 0x2a
    r10 = t28;

    // 0x14142d9ec: or r10, r15
    r10 = t29;

    // 0x14142d9ef: shr r11d, 0x15
    r11 = t30;

    // 0x14142d9f3: and r11d, 1
    r11 = t31;

    // 0x14142d9f7: mov eax, r11d
    rax = t31;

    // 0x14142d9fa: and al, dil
    rax = t32;

    // 0x14142da07: mov r14, r10
    r14 = v4011;

    // 0x14142da0a: xor r14, r9
    r14 = t33;

    // 0x14142da0d: imul r14, r9
    r14 = t34;

    // 0x14142da11: mov rcx, r14
    rcx = v4054;

    // 0x14142da14: shr rcx, 0x3c
    rcx = t35;

    // 0x14142da18: mov rbx, r14
    rbx = v4054;

    // 0x14142da1b: shr rbx, 0x20
    rbx = t36;

    // 0x14142da1f: shr rbx, cl
    rbx = t37;

    // 0x14142da22: xor al, dil
    rax = t38;

    // 0x14142da25: xor rbx, r14
    rbx = t39;

    // 0x14142da28: imul rbx, r9
    rbx = t40;

    // 0x14142da36: mov r14, r10
    r14 = v4011;

    // 0x14142da39: xor r14, r9
    r14 = t41;

    // 0x14142da3c: imul r14, r9
    r14 = t42;

    // 0x14142da40: mov rcx, r14
    rcx = v4112;

    // 0x14142da43: shr rcx, 0x3c
    rcx = t43;

    // 0x14142da47: mov rdi, r14
    rdi = v4112;

    // 0x14142da4a: shr rdi, 0x20
    rdi = t44;

    // 0x14142da4e: shr rdi, cl
    rdi = t45;

    // 0x14142da51: xor rdi, r14
    rdi = t46;

    // 0x14142da54: imul rdi, r9
    rdi = t47;

    // 0x14142da58: xor rbx, rdi
    rbx = t48;

    // 0x14142da65: xor r9, rbx
    r9 = t49;

    // 0x14142da72: mov r14, r10
    r14 = v4011;

    // 0x14142da75: xor r14, rbx
    r14 = t50;

    // 0x14142da78: imul r14, rbx
    r14 = t51;

    // 0x14142da7c: mov rcx, r14
    rcx = v4179;

    // 0x14142da7f: shr rcx, 0x3c
    rcx = t52;

    // 0x14142da83: mov r15, r14
    r15 = v4179;

    // 0x14142da86: shr r15, 0x20
    r15 = t53;

    // 0x14142da8a: shr r15, cl
    r15 = t54;

    // 0x14142da8d: xor r15, r14
    r15 = t55;

    // 0x14142da90: imul r15, rbx
    r15 = t56;

    // 0x14142da94: xor r15, rdi
    r15 = t57;

    // 0x14142daa1: xor rbx, r15
    rbx = t58;

    // 0x14142daae: xor r10, r14
    r10 = t59;

    // 0x14142dab1: imul r10, r14
    r10 = t60;

    // 0x14142dab5: mov rcx, r10
    rcx = v4244;

    // 0x14142dab8: shr rcx, 0x3c
    rcx = t61;

    // 0x14142dabc: mov r15, r10
    r15 = v4244;

    // 0x14142dabf: shr r15, 0x20
    r15 = t62;

    // 0x14142dac3: shr r15, cl
    r15 = t63;

    // 0x14142dac6: or rbx, r9
    rbx = t64;

    // 0x14142dac9: xor r15, r10
    r15 = t65;

    // 0x14142dacc: imul r15, r14
    r15 = t66;

    // 0x14142dad0: xor r15, rdi
    r15 = t67;

    // 0x14142dadd: xor rcx, r15
    rcx = t68;

    // 0x14142dae0: or rcx, rbx
    rcx = t69;

    // 0x14142dae3: not al
    rax = t70;

    // 0x14142dae5: setne cl
    rcx = t71;

    // 0x14142dae8: and cl, al
    rcx = t72;

    // 0x14142daea: and r11b, cl
    r11 = t73;

    // 0x14142daed: xor r11b, cl
    r11 = t74;

    // 0x14142daf0: movzx ecx, r11b
    rcx = t75;

    // 0x14142daf4: imul esi, ecx
    rsi = t76;

    // 0x14142daf7: lea eax, [rsi + r13]
    rax = t77;

    // 0x14142dafb: add eax, 0x29f3
    rax = t78;

    // 0x14142db00: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3756;

    // 0x14142db13: mov r11, qword ptr [rbp - 0x70]
    r11 = v2844;

    // 0x14142db1a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2989;

    // 0x14142db21: mov r13, r10
    r13 = v4378;

    // 0x14142db3e: lea esi, [r8 + 4]
    rsi = t79;

    // 0x14142db42: imul esi, ecx
    rsi = t80;

    // 0x14142db45: shr r8d, 0xe
    r8 = t81;

    // 0x14142db49: add r8d, 0x3ffd
    r8 = t82;

    // 0x14142db50: imul r8d, ecx
    r8 = t83;

    // 0x14142db54: mov r14, qword ptr [rbp - 0x30]
    r14 = v3495;

    // 0x14142db58: imul rax, r14
    rax = v4402;

    // 0x14142db5c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3716;

    // 0x14142db60: mov rcx, r15
    rcx = v4446;

    // 0x14142db69: mov r9, qword ptr [rbp - 0x28]
    r9 = v2894;

    // 0x14142db6d: imul rcx, r9
    rcx = v4450;

    // 0x14142db71: add esi, 0x3ffe
    rsi = t84;

    // 0x14142db77: and esi, 0x3fff
    rsi = t85;

    // 0x14142db83: setb dil
    rdi = t86;

    // 0x14142db87: add edi, r8d
    rdi = t87;

    // 0x14142db8a: shl edi, 0xe
    rdi = t88;

    // 0x14142db8d: lea edx, [rdi + rsi]
    rdx = t89;

    // 0x14142db90: add edx, 0xffffc000
    rdx = t90;

    // 0x14142dbb7: imul rcx, r14
    rcx = v4559;

    // 0x14142dbbb: mov rsi, r15
    rsi = v4446;

    // 0x14142dbbe: mov rax, r15
    rax = v4446;

    // 0x14142dbc7: imul rax, r9
    rax = v4575;

    // 0x14142dbcb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3054;

    // 0x14142dbf4: mov r15, r10
    r15 = v4378;

    // 0x14142dc04: imul rdx, r14
    rdx = v4659;

    // 0x14142dc08: mov rdi, rsi
    rdi = v4571;

    // 0x14142dc0b: mov r10, rsi
    r10 = v4571;

    // 0x14142dc14: imul rdi, r9
    rdi = v4675;

    // 0x14142dc3b: mov rsi, rcx
    rsi = v4724;

    // 0x14142dc49: mov r8, rax
    r8 = v4745;

    // 0x14142dc83: imul rcx, r14
    rcx = v4785;

    // 0x14142dc87: mov rsi, r10
    rsi = v4673;

    // 0x14142dc8d: imul rsi, r9
    rsi = v4824;

    // 0x14142dcc9: imul rdi, r14
    rdi = v4900;

    // 0x14142dccd: mov rdx, r10
    rdx = v4673;

    // 0x14142dcd6: imul rdx, r9
    rdx = v4914;

    // 0x14142dd24: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2930;

    // 0x14142dd28: sub rdx, r15
    rdx = t91;

    // 0x14142dd2f: sub rdx, qword ptr [rbp - 0x18]
    rdx = t92;

    // 0x14142dd3d: add rsi, rdx
    rsi = t93;

    // 0x14142dd44: add rsi, qword ptr [rbp - 0x50]
    rsi = v3270;

    // 0x14142dd6d: imul rcx, r14
    rcx = v5113;

    // 0x14142dd71: mov rax, r10
    rax = v4673;

    // 0x14142dd7a: imul rax, r9
    rax = v5127;

    // 0x14142ddae: imul rax, r14
    rax = v5215;

    // 0x14142ddb2: mov rcx, r10
    rcx = v4673;

    // 0x14142ddbb: imul rcx, r9
    rcx = v5229;

    // 0x14142ddec: imul rax, r14
    rax = v5309;

    // 0x14142ddf0: mov rcx, r10
    rcx = v4673;

    // 0x14142de0c: imul rcx, r9
    rcx = v5323;

    // 0x14142de30: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3080;

    // 0x14142de34: sub rsi, rdx
    rsi = t94;

    // 0x14142de41: add rdi, rsi
    rdi = t95;

    // 0x14142de59: add rsi, rdi
    rsi = v5425;

    // 0x14142de64: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3054;

    // 0x14142de68: mov rcx, rdi
    rcx = v5471;

    // 0x14142de79: mov rax, rcx
    rax = v5475;

    // 0x14142de7f: mov rsi, rax
    rsi = v5486;

    // 0x14142de89: add rcx, rdx
    rcx = v5487;

    // 0x14142de99: mov rdi, rax
    rdi = v5507;

    // 0x14142dea0: sub rdi, rax
    rdi = v5516;

    // 0x14142deb0: mov r9, rdx
    r9 = v5534;

    // 0x14142deb3: add r9, rdi
    r9 = v5523;

    // 0x14142deb6: mov rdx, r15
    rdx = v4638;

    // 0x14142dec0: add rax, rsi
    rax = v5491;

    // 0x14142deee: mov r8, rax
    r8 = v5569;

    // 0x14142def5: mov rsi, rax
    rsi = v5569;

    // 0x14142df99: mov r8, rdx
    r8 = v5894;

    // 0x14142dfc1: mov rbx, r11
    rbx = v4369;

    // 0x14142dfdb: mov rdx, rsi
    rdx = v5956;

    // 0x14142dfde: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2989;

    // 0x14142dfeb: mov r9, rsi
    r9 = v5970;

    // 0x14142e001: mov r10, r8
    r10 = v5901;

    // 0x14142e019: add rcx, rsi
    rcx = v6028;

    // 0x14142e029: mov rax, qword ptr [rbp - 0xd0]
    rax = v3002;

    // 0x14142e04a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3495;

    // 0x14142e04e: imul rdi, r14
    rdi = v6075;

    // 0x14142e052: mov r8, qword ptr [rbp - 0x20]
    r8 = v3716;

    // 0x14142e059: mov rsi, r8
    rsi = v6091;

    // 0x14142e05c: mov r11, r8
    r11 = v6091;

    // 0x14142e05f: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6099;

    // 0x14142e090: imul r9, r12
    r9 = v6142;

    // 0x14142e0a5: mov r12, qword ptr [rbp - 0x50]
    r12 = v5550;

    // 0x14142e0a9: mov rsi, r12
    rsi = v6216;

    // 0x14142e0fb: mov r9, r14
    r9 = v6083;

    // 0x14142e0fe: imul rdx, r14
    rdx = v6283;

    // 0x14142e10c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3716;

    // 0x14142e116: mov rax, rdi
    rax = v6326;

    // 0x14142e119: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2894;

    // 0x14142e11d: imul rax, rsi
    rax = v6342;

    // 0x14142e137: mov r14, qword ptr [rbp - 0x18]
    r14 = v5920;

    // 0x14142e13b: imul rdx, r14
    rdx = v6360;

    // 0x14142e166: imul rcx, r9
    rcx = v6436;

    // 0x14142e18a: imul rdx, rsi
    rdx = v6475;

    // 0x14142e1d1: imul rdx, r14
    rdx = v6530;

    // 0x14142e1ef: mov rsi, rax
    rsi = v6606;

    // 0x14142e1f7: mov r13, qword ptr [rbp - 0x58]
    r13 = v3054;

    // 0x14142e1fb: mov rax, r13
    rax = v6618;

    // 0x14142e20f: mov rcx, r10
    rcx = v6643;

    // 0x14142e21d: mov rdx, r12
    rdx = v6656;

    // 0x14142e22b: add rdx, r11
    rdx = v6669;

    // 0x14142e22e: mov r14, rdx
    r14 = v6673;

    // 0x14142e231: add rdx, rcx
    rdx = v6649;

    // 0x14142e234: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4983;

    // 0x14142e238: mov r9, qword ptr [rbp - 0x38]
    r9 = v6197;

    // 0x14142e244: add r15, qword ptr [rbp - 0x48]
    r15 = v6220;

    // 0x14142e24f: add r8, qword ptr [rbp - 0x50]
    r8 = v6239;

    // 0x14142e2da: mov r13, qword ptr [rbp - 0x58]
    r13 = v3054;

    // 0x14142e2de: mov rax, r13
    rax = v6930;

    // 0x14142e2f1: mov r12, rcx
    r12 = v6796;

    // 0x14142e3c4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3002;

    // 0x14142e3e2: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7326;

    // 0x14142e3fc: mov r12, r13
    r12 = v6930;

    // 0x14142e3ff: mov rcx, r13
    rcx = v6930;

    // 0x14142e405: mov rax, r13
    rax = v6930;

    // 0x14142e416: mov r15, r14
    r15 = v7385;

    // 0x14142e42b: add r15, rdi
    r15 = v7398;

    // 0x14142e435: mov r10, r13
    r10 = v7421;

    // 0x14142e43c: add r10, r15
    r10 = v7413;

    // 0x14142e459: mov rbx, r10
    rbx = v7434;

    // 0x14142e45f: add rbx, rbx
    rbx = v7462;

    // 0x14142e462: add r10, rdi
    r10 = v7458;

    // 0x14142e465: mov rdi, r10
    rdi = v7477;

    // 0x14142e468: sub r10, rbx
    r10 = v7477;

    // 0x14142e47b: imul r8, qword ptr [rbp - 0x18]
    r8 = v7348;

    // 0x14142e4b3: mov r9, r11
    r9 = v7451;

    // 0x14142e52a: mov r8, rax
    r8 = v7784;

    // 0x14142e537: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3134;

    // 0x14142e53e: xor rdi, rax
    rdi = v7794;

    // 0x14142e545: mov rcx, rdi
    rcx = v7805;

    // 0x14142e54c: mov rsi, rdi
    rsi = v7805;

    // 0x14142e55b: add r8, rdx
    r8 = v7792;

    // 0x14142e58a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2818;

    // 0x14142e591: mov rsi, r12
    rsi = v7887;

    // 0x14142e594: xor rsi, rdx
    rsi = t96;

    // 0x14142e597: imul rsi, rdx
    rsi = t97;

    // 0x14142e59b: mov rcx, rsi
    rcx = v7898;

    // 0x14142e59e: shr rcx, 0x3c
    rcx = t98;

    // 0x14142e5a2: mov rax, rsi
    rax = v7898;

    // 0x14142e5a5: shr rax, 0x20
    rax = t99;

    // 0x14142e5a9: shr rax, cl
    rax = t100;

    // 0x14142e5ac: xor rax, rsi
    rax = t101;

    // 0x14142e5b9: mov rdi, r12
    rdi = v7887;

    // 0x14142e5bc: xor rdi, rsi
    rdi = t102;

    // 0x14142e5bf: imul rdi, rsi
    rdi = t103;

    // 0x14142e5c3: mov rcx, rdi
    rcx = v7945;

    // 0x14142e5c6: shr rcx, 0x3c
    rcx = t104;

    // 0x14142e5ca: mov r9, rdi
    r9 = v7945;

    // 0x14142e5cd: shr r9, 0x20
    r9 = t105;

    // 0x14142e5d1: shr r9, cl
    r9 = t106;

    // 0x14142e5d4: imul rax, rdx
    rax = t107;

    // 0x14142e5d8: xor r9, rdi
    r9 = t108;

    // 0x14142e5db: imul r9, rsi
    r9 = t109;

    // 0x14142e5df: xor r9, rax
    r9 = t110;

    // 0x14142e5ec: xor rsi, r9
    rsi = t111;

    // 0x14142e600: mov rdi, r12
    rdi = v7887;

    // 0x14142e603: xor rdi, rdx
    rdi = t112;

    // 0x14142e606: imul rdi, rdx
    rdi = t113;

    // 0x14142e60a: mov rcx, rdi
    rcx = v8020;

    // 0x14142e60d: shr rcx, 0x3c
    rcx = t114;

    // 0x14142e611: mov r9, rdi
    r9 = v8020;

    // 0x14142e614: shr r9, 0x20
    r9 = t115;

    // 0x14142e618: shr r9, cl
    r9 = t116;

    // 0x14142e61b: xor r9, rdi
    r9 = t117;

    // 0x14142e61e: imul r9, rdx
    r9 = t118;

    // 0x14142e622: xor r9, rax
    r9 = t119;

    // 0x14142e62f: xor rcx, r9
    rcx = t120;

    // 0x14142e638: or rcx, rsi
    rcx = t121;

    // 0x14142e63b: sete dl
    rdx = t122;

    // 0x14142e648: mov rdi, r12
    rdi = v7887;

    // 0x14142e64b: xor rdi, rsi
    rdi = t123;

    // 0x14142e64e: imul rdi, rsi
    rdi = t124;

    // 0x14142e652: mov rcx, rdi
    rcx = v8107;

    // 0x14142e655: shr rcx, 0x3c
    rcx = t125;

    // 0x14142e659: mov r9, rdi
    r9 = v8107;

    // 0x14142e65c: shr r9, 0x20
    r9 = t126;

    // 0x14142e660: shr r9, cl
    r9 = t127;

    // 0x14142e663: xor r9, rdi
    r9 = t128;

    // 0x14142e666: imul r9, rsi
    r9 = t129;

    // 0x14142e66a: xor r9, rax
    r9 = t130;

    // 0x14142e67d: sete r11b
    r11 = t131;

    // 0x14142e692: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3106;

    // 0x14142e699: mov rsi, rdi
    rsi = v8179;

    // 0x14142e69c: xor rsi, rax
    rsi = t132;

    // 0x14142e69f: imul rsi, rax
    rsi = t133;

    // 0x14142e6a3: mov rcx, rsi
    rcx = v8190;

    // 0x14142e6a6: shr rcx, 0x3c
    rcx = t134;

    // 0x14142e6aa: mov r10, rsi
    r10 = v8190;

    // 0x14142e6ad: shr r10, 0x20
    r10 = t135;

    // 0x14142e6b1: shr r10, cl
    r10 = t136;

    // 0x14142e6b4: and r11d, edx
    r11 = t137;

    // 0x14142e6b7: or r11d, dword ptr [rbp - 0x30]
    r11 = t138;

    // 0x14142e6c2: xor r10, rsi
    r10 = t139;

    // 0x14142e6c5: imul r10, rax
    r10 = t140;

    // 0x14142e6d3: mov rdx, rdi
    rdx = v8179;

    // 0x14142e6d6: xor rdx, rax
    rdx = t141;

    // 0x14142e6d9: imul rdx, rax
    rdx = t142;

    // 0x14142e6dd: mov rcx, rdx
    rcx = v8268;

    // 0x14142e6e0: shr rcx, 0x3c
    rcx = t143;

    // 0x14142e6e4: mov rsi, rdx
    rsi = v8268;

    // 0x14142e6e7: shr rsi, 0x20
    rsi = t144;

    // 0x14142e6eb: shr rsi, cl
    rsi = t145;

    // 0x14142e6ee: xor rsi, rdx
    rsi = t146;

    // 0x14142e6f1: imul rsi, rax
    rsi = t147;

    // 0x14142e6f5: imul r8, r11
    r8 = t148;

    // 0x14142e6f9: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14142e700: mov r9, qword ptr [rbp - 0x28]
    r9 = v2894;

    // 0x14142e718: sub r11, r8
    r11 = t149;

    // 0x14142e71b: imul r11, rax
    r11 = v8338;

    // 0x14142e71f: xor rsi, r10
    rsi = t150;

    // 0x14142e72c: xor rax, rsi
    rax = t151;

    // 0x14142e736: sete bl
    rbx = t152;

    // 0x14142e746: mov rdx, rdi
    rdx = v8179;

    // 0x14142e749: xor rdx, rax
    rdx = t153;

    // 0x14142e74c: imul rdx, rax
    rdx = t154;

    // 0x14142e750: mov rcx, rdx
    rcx = v8394;

    // 0x14142e753: shr rcx, 0x3c
    rcx = t155;

    // 0x14142e757: mov rsi, rdx
    rsi = v8394;

    // 0x14142e75a: shr rsi, 0x20
    rsi = t156;

    // 0x14142e75e: shr rsi, cl
    rsi = t157;

    // 0x14142e761: xor rsi, rdx
    rsi = t158;

    // 0x14142e764: imul rsi, rax
    rsi = t159;

    // 0x14142e768: xor rsi, r10
    rsi = t160;

    // 0x14142e777: xor rax, rsi
    rax = t161;

    // 0x14142e781: sete cl
    rcx = t162;

    // 0x14142e784: mov r12d, ecx
    r12 = t163;

    // 0x14142e797: mov rdx, rdi
    rdx = v8179;

    // 0x14142e79a: mov rsi, rdi
    rsi = v8179;

    // 0x14142e79d: xor rsi, rax
    rsi = t164;

    // 0x14142e7a0: imul rsi, rax
    rsi = t165;

    // 0x14142e7a4: mov rcx, rsi
    rcx = v8493;

    // 0x14142e7a7: shr rcx, 0x3c
    rcx = t166;

    // 0x14142e7ab: mov rdi, rsi
    rdi = v8493;

    // 0x14142e7ae: shr rdi, 0x20
    rdi = t167;

    // 0x14142e7b2: shr rdi, cl
    rdi = t168;

    // 0x14142e7b5: xor rdi, rsi
    rdi = t169;

    // 0x14142e7b8: imul rdi, rax
    rdi = t170;

    // 0x14142e7bc: and bl, r12b
    rbx = t171;

    // 0x14142e7bf: and bl, r9b
    rbx = t172;

    // 0x14142e7c2: xor rdi, r10
    rdi = t173;

    // 0x14142e7d1: xor rax, rdi
    rax = t174;

    // 0x14142e7db: sete cl
    rcx = t175;

    // 0x14142e7de: mov r15d, ecx
    r15 = t176;

    // 0x14142e7f1: mov rdi, rdx
    rdi = v8482;

    // 0x14142e7f4: xor rdi, rsi
    rdi = t177;

    // 0x14142e7f7: imul rdi, rsi
    rdi = t178;

    // 0x14142e7fb: mov rcx, rdi
    rcx = v8604;

    // 0x14142e7fe: shr rcx, 0x3c
    rcx = t179;

    // 0x14142e802: mov r9, rdi
    r9 = v8604;

    // 0x14142e805: shr r9, 0x20
    r9 = t180;

    // 0x14142e809: shr r9, cl
    r9 = t181;

    // 0x14142e80c: mov rax, qword ptr [rbp - 0x88]
    rax = v6178;

    // 0x14142e813: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6695;

    // 0x14142e81b: xor r9, rdi
    r9 = t182;

    // 0x14142e81e: imul r9, rsi
    r9 = t183;

    // 0x14142e822: xor r9, r10
    r9 = t184;

    // 0x14142e825: add r11, r8
    r11 = t185;

    // 0x14142e828: sub r9, r11
    r9 = t186;

    // 0x14142e835: add r12, r9
    r12 = t187;

    // 0x14142e838: movzx eax, bl
    rax = t188;

    // 0x14142e83b: and eax, r15d
    rax = t189;

    // 0x14142e845: imul r12, rax
    r12 = t190;

    // 0x14142e849: add r12, r11
    r12 = t191;

    // 0x14142e856: mov rax, rcx
    rax = v8637;

    // 0x14142e859: mov r9, rcx
    r9 = v8637;

    // 0x14142e85c: xor r9, r8
    r9 = v8718;

    // 0x14142e863: mov rcx, r9
    rcx = v8731;

    // 0x14142e86a: mov rdi, r9
    rdi = v8731;

    // 0x14142e871: shr rdi, cl
    rdi = v8746;

    // 0x14142e87e: mov rbx, rax
    rbx = v8720;

    // 0x14142e881: mov rsi, rax
    rsi = v8720;

    // 0x14142e884: xor rbx, r11
    rbx = v8760;

    // 0x14142e88b: mov rcx, rbx
    rcx = v8773;

    // 0x14142e892: mov r10, rbx
    r10 = v8773;

    // 0x14142e8c4: mov r8, rax
    r8 = v8720;

    // 0x14142e8c7: xor r8, rdi
    r8 = v8840;

    // 0x14142e8ce: mov rcx, r8
    rcx = v8851;

    // 0x14142e8d5: mov r11, r8
    r11 = v8851;

    // 0x14142e8f9: mov r15, r14
    r15 = v8312;

    // 0x14142e8fc: mov rax, qword ptr [rbp - 0x18]
    rax = v5920;

    // 0x14142e90c: sub rdi, r12
    rdi = t192;

    // 0x14142e919: imul rdi, rdx
    rdi = v8922;

    // 0x14142e91d: mov r8, rdi
    r8 = v8943;

    // 0x14142e937: mov r9, rsi
    r9 = v8764;

    // 0x14142e93a: xor r9, rdi
    r9 = v8958;

    // 0x14142e941: mov rcx, r9
    rcx = v8980;

    // 0x14142e948: mov r11, r9
    r11 = v8980;

    // 0x14142e978: mov rdx, rax
    rdx = v9050;

    // 0x14142e989: mov r9, rsi
    r9 = v8764;

    // 0x14142e98c: xor r9, rdi
    r9 = v9070;

    // 0x14142e993: mov rcx, r9
    rcx = v9081;

    // 0x14142e99a: mov rax, r9
    rax = v9081;

    // 0x14142e9b5: mov rcx, rax
    rcx = v9121;

    // 0x14142e9b8: sub rcx, r12
    rcx = t193;

    // 0x14142e9bb: sub rcx, r8
    rcx = t194;

    // 0x14142e9cf: add r10, rcx
    r10 = t195;

    // 0x14142e9dc: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2831;

    // 0x14142e9e3: mov r9, r13
    r9 = v9180;

    // 0x14142e9ed: mov rcx, r9
    rcx = v9191;

    // 0x14142e9f4: mov r11, r9
    r11 = v9191;

    // 0x14142e9fb: shr r11, cl
    r11 = v9206;

    // 0x14142ea0b: mov r14, r13
    r14 = v9180;

    // 0x14142ea15: mov rcx, r14
    rcx = v9238;

    // 0x14142ea1c: mov r9, r14
    r9 = v9238;

    // 0x14142ea3e: mov rbx, r13
    rbx = v9180;

    // 0x14142ea48: mov rcx, rbx
    rcx = v9300;

    // 0x14142ea4f: mov r14, rbx
    r14 = v9300;

    // 0x14142ea8a: mov r9, r13
    r9 = v9180;

    // 0x14142ea94: mov rcx, r9
    rcx = v9383;

    // 0x14142ea9b: mov r14, r9
    r14 = v9383;

    // 0x14142eac0: lea rdi, [r8 + r10]
    rdi = v8947;

    // 0x14142eac4: add rdi, r12
    rdi = t196;

    // 0x14142eac7: mov r8, r15
    r8 = v8909;

    // 0x14142eacd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4983;

    // 0x14142eade: sub r9, rdi
    r9 = t197;

    // 0x14142eae1: add rdi, qword ptr [rbp - 0x130]
    rdi = t198;

    // 0x14142eaf4: add rdi, r9
    rdi = v9476;

    // 0x14142eafc: mov rax, qword ptr [rbp - 0x80]
    rax = v6390;

    // 0x14142eb00: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6748;

    // 0x14142eb23: mov rcx, r13
    rcx = v9551;

    // 0x14142eb2a: mov r15, r13
    r15 = v9551;

    // 0x14142eb3e: sub r15, r12
    r15 = t199;

    // 0x14142eb41: sub r15, qword ptr [rbp - 0xb8]
    r15 = t200;

    // 0x14142eb48: sub r15, r10
    r15 = v9606;

    // 0x14142eb4b: sub r15, r9
    r15 = v9614;

    // 0x14142eb58: add rax, r15
    rax = t201;

    // 0x14142eb61: mov r12, rdx
    r12 = v9640;

    // 0x14142eb64: add rax, rdi
    rax = v9501;

    // 0x14142eb6e: mov r10, r8
    r10 = v9453;

    // 0x14142eb7a: mov rax, qword ptr [rbp - 0x108]
    rax = v8764;

    // 0x14142eb81: mov r8, rax
    r8 = v9691;

    // 0x14142eb91: mov rdi, rsi
    rdi = v9702;

    // 0x14142eb94: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2805;

    // 0x14142eb9b: sub rdi, rdx
    rdi = t202;

    // 0x14142eb9e: add r8, rdi
    r8 = v9708;

    // 0x14142eba1: imul r8, qword ptr [rbp - 0xa0]
    r8 = t203;

    // 0x14142eba9: mov r14, qword ptr [rbp - 0x118]
    r14 = v8688;

    // 0x14142ebb0: mov rcx, r14
    rcx = v9728;

    // 0x14142ebb3: mov r15, qword ptr [rbp - 0x110]
    r15 = v8318;

    // 0x14142ebba: or rcx, r15
    rcx = t204;

    // 0x14142ebc1: mov r9, qword ptr [rbp - 0x60]
    r9 = v3080;

    // 0x14142ebc5: add r9, rdi
    r9 = t205;

    // 0x14142ebc8: sub r9, r8
    r9 = t206;

    // 0x14142ebcb: imul r9, rcx
    r9 = t207;

    // 0x14142ebcf: add r9, r8
    r9 = t208;

    // 0x14142ebdb: mov r8, rax
    r8 = v9691;

    // 0x14142ebe1: mov rax, qword ptr [rbp - 0x38]
    rax = v9050;

    // 0x14142ebe5: mov r11, qword ptr [rbp - 0x88]
    r11 = v8930;

    // 0x14142ebec: or rax, r11
    rax = v9810;

    // 0x14142ebf3: add r8, rdi
    r8 = v9708;

    // 0x14142ebf6: sub r8, r9
    r8 = t209;

    // 0x14142ebf9: imul r8, rax
    r8 = v9838;

    // 0x14142ebfd: add r8, r9
    r8 = t210;

    // 0x14142ec00: add rdi, qword ptr [rbp - 0x128]
    rdi = t211;

    // 0x14142ec07: sub rdi, r8
    rdi = t212;

    // 0x14142ec0a: mov r9, qword ptr [rbp - 0x30]
    r9 = v9484;

    // 0x14142ec12: add rdi, r8
    rdi = v9850;

    // 0x14142ec15: sub rsi, rdi
    rsi = t213;

    // 0x14142ec18: add rdi, rdx
    rdi = t214;

    // 0x14142ec25: add rcx, rdi
    rcx = t215;

    // 0x14142ec2c: add rcx, rsi
    rcx = v9906;

    // 0x14142ec40: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2976;

    // 0x14142ec47: and rcx, rdx
    rcx = t216;

    // 0x14142ec4a: add rcx, rcx
    rcx = t217;

    // 0x14142ec57: lea rdi, [rdx + rsi]
    rdi = t218;

    // 0x14142ec5b: mov r8, rdi
    r8 = v9958;

    // 0x14142ec5e: sub rdi, rcx
    rdi = t219;

    // 0x14142ec6b: and r8, rax
    r8 = t220;

    // 0x14142ec6e: mov r13, rdx
    r13 = v9939;

    // 0x14142ec71: shr r13, 0x2a
    r13 = t221;

    // 0x14142ec75: shr rdx, 0x29
    rdx = t222;

    // 0x14142ec79: and edx, 0x42341
    rdx = t223;

    // 0x14142ec82: adc r13d, 0
    r13 = t224;

    // 0x14142ec86: and rdi, rax
    rdi = t225;

    // 0x14142ec8c: sbb r13d, edx
    r13 = t226;

    // 0x14142ec8f: add r13d, 0x211a0
    r13 = t227;

    // 0x14142ec96: shl r13, 0x2a
    r13 = t228;

    // 0x14142ec9a: or r13, rdi
    r13 = t229;

    // 0x14142ec9d: mov cl, byte ptr [rbp - 0x90]
    rcx = t230;

    // 0x14142eca3: or cl, byte ptr [rbp - 0x40]
    rcx = t231;

    // 0x14142eca6: or cl, byte ptr [rbp - 0x98]
    rcx = t232;

    // 0x14142ecb8: movzx eax, cl
    rax = t233;

    // 0x14142ecbd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2818;

    // 0x14142ecc4: sub r8, r13
    r8 = t234;

    // 0x14142ecc7: mov rdx, r12
    rdx = v9651;

    // 0x14142ecca: mov rcx, r12
    rcx = v9651;

    // 0x14142eccd: mov rbx, r9
    rbx = v9874;

    // 0x14142ecd0: or rcx, r9
    rcx = v9874;

    // 0x14142ecd3: mov r9, rcx
    r9 = v10128;

    // 0x14142ecd6: or r15, r11
    r15 = v9732;

    // 0x14142ecd9: or r15, r14
    r15 = t235;

    // 0x14142ecdc: or r15, rcx
    r15 = v10144;

    // 0x14142ece6: or r15, rax
    r15 = v10151;

    // 0x14142ece9: mov r12, r15
    r12 = v10169;

    // 0x14142ecec: or rax, qword ptr [rbp - 0x20]
    rax = v9734;

    // 0x14142ecf0: mov rcx, rax
    rcx = v10178;

    // 0x14142ecf7: imul rcx, r8
    rcx = t236;

    // 0x14142ecfb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3093;

    // 0x14142ed02: sub rsi, r13
    rsi = t237;

    // 0x14142ed0c: mov r11, rsi
    r11 = v10204;

    // 0x14142ed0f: sub r11, rcx
    r11 = t238;

    // 0x14142ed12: mov r10, qword ptr [rbp - 0x80]
    r10 = v9812;

    // 0x14142ed16: imul r11, r10
    r11 = v10225;

    // 0x14142ed1a: lea rsi, [rcx + r13]
    rsi = t239;

    // 0x14142ed1e: add rcx, r11
    rcx = t240;

    // 0x14142ed21: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2831;

    // 0x14142ed28: mov rdi, r14
    rdi = v10249;

    // 0x14142ed2b: sub rdi, rcx
    rdi = t241;

    // 0x14142ed2e: sub r8, rcx
    r8 = t242;

    // 0x14142ed31: add r11, rsi
    r11 = t243;

    // 0x14142ed34: sub rdi, r13
    rdi = t244;

    // 0x14142ed3b: sub r8, rdi
    r8 = v10261;

    // 0x14142ed3e: add r11, rdi
    r11 = v10269;

    // 0x14142ed45: mov r15, rdx
    r15 = v10122;

    // 0x14142ed4f: add r11, r8
    r11 = v10297;

    // 0x14142ed63: mov rsi, r14
    rsi = v10249;

    // 0x14142ed6d: mov rdi, rax
    rdi = v10178;

    // 0x14142ed70: imul rdi, rsi
    rdi = t245;

    // 0x14142ed74: mov rax, qword ptr [rbp - 0x178]
    rax = v6710;

    // 0x14142ed7b: sub rax, rdi
    rax = t246;

    // 0x14142ed7e: add rax, rcx
    rax = t247;

    // 0x14142ed81: sub rsi, rdi
    rsi = t248;

    // 0x14142ed84: add rdi, qword ptr [rbp - 0x1a8]
    rdi = t249;

    // 0x14142ed8b: imul rax, r10
    rax = v10377;

    // 0x14142ed8f: sub rsi, rax
    rsi = t250;

    // 0x14142ed92: add rdi, rax
    rdi = t251;

    // 0x14142ed99: add rdi, rsi
    rdi = v10413;

    // 0x14142eda3: mov rax, qword ptr [rbp - 0x68]
    rax = v5030;

    // 0x14142eda7: sub rax, qword ptr [rbp - 0x1b8]
    rax = t252;

    // 0x14142edb8: add rcx, rax
    rcx = t253;

    // 0x14142edbb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9050;

    // 0x14142edbf: or r12, rdx
    r12 = v10176;

    // 0x14142edc6: imul rcx, r12
    rcx = t254;

    // 0x14142edca: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t255;

    // 0x14142edd5: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3028;

    // 0x14142eded: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3015;

    // 0x14142ee07: mov eax, dword ptr [rbp - 0xe4]
    rax = t256;

    // 0x14142ee0d: and al, byte ptr [rbp - 4]
    rax = t257;

    // 0x14142ee10: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2894;

    // 0x14142ee14: and al, sil
    rax = t258;

    // 0x14142ee1f: movzx eax, al
    rax = t259;

    // 0x14142ee22: mov r8d, dword ptr [rbp - 0xe8]
    r8 = t260;

    // 0x14142ee29: and r8d, eax
    r8 = t261;

    // 0x14142ee2c: mov al, byte ptr [rbp - 0x90]
    rax = t262;

    // 0x14142ee32: or al, byte ptr [rbp - 0x98]
    rax = t263;

    // 0x14142ee38: or al, byte ptr [rbp - 0x40]
    rax = t264;

    // 0x14142ee3b: mov esi, eax
    rsi = t265;

    // 0x14142ee3d: mov al, byte ptr [rbp - 2]
    rax = t266;

    // 0x14142ee40: or al, byte ptr [rbp - 1]
    rax = t266;

    // 0x14142ee43: or al, byte ptr [rbp - 3]
    rax = t266;

    // 0x14142ee49: movzx esi, sil
    rsi = t267;

    // 0x14142ee58: or eax, r8d
    rax = t268;

    // 0x14142ee5b: or eax, esi
    rax = t268;

    // 0x14142ee5d: or eax, edx
    rax = t268;

    // 0x14142ee63: mul rcx
    rax = t269;
    rdx = t270;

    // 0x14142ee66: add rdx, rdi
    rdx = v10688;

    // 0x14142ee69: add rax, qword ptr [rbp - 0x1c8]
    rax = t271;

    // 0x14142ee74: adc rdx, qword ptr [rbp - 0x1d0]
    rdx = t272;

    // 0x14142ee7f: mov rax, qword ptr [rbp - 0x190]
    rax = v6577;

    // 0x14142ee86: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6763;

    // 0x14142ee8d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7838;

    // 0x14142ee98: mov r11, qword ptr [rbp - 0x108]
    r11 = v8764;

    // 0x14142ee9f: mov rax, r11
    rax = v10755;

    // 0x14142eec3: or r14, rax
    r14 = v10799;

    // 0x14142eec9: mov r12, qword ptr [rbp - 0x120]
    r12 = v3106;

    // 0x14142eed0: or ecx, r12d
    rcx = t273;

    // 0x14142eed3: lea eax, [r11 + r12]
    rax = t274;

    // 0x14142eed7: mov edi, eax
    rdi = t274;

    // 0x14142eedb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3041;

    // 0x14142eedf: sub rcx, r14
    rcx = v10847;

    // 0x14142eee6: imul rcx, qword ptr [rbp - 0x60]
    rcx = t275;

    // 0x14142eeef: add r14, rcx
    r14 = v10868;

    // 0x14142eefc: and edi, edx
    rdi = t276;

    // 0x14142ef06: mov rsi, r12
    rsi = v10824;

    // 0x14142ef09: shr rsi, 0x1f
    rsi = t277;

    // 0x14142ef0d: mov rbx, r11
    rbx = v10755;

    // 0x14142ef1a: lea r9d, [rbx + rsi]
    r9 = t278;

    // 0x14142ef1e: or ebx, esi
    rbx = t279;

    // 0x14142ef24: seta dl
    rdx = t280;

    // 0x14142ef2b: seta cl
    rcx = t281;

    // 0x14142ef2e: add r9d, edx
    r9 = t282;

    // 0x14142ef31: mov r8d, r9d
    r8 = t282;

    // 0x14142ef34: and r8d, r10d
    r8 = t283;

    // 0x14142ef37: sub r9d, ebx
    r9 = t284;

    // 0x14142ef3a: sub r9d, ecx
    r9 = t285;

    // 0x14142ef3d: and r10d, r9d
    r10 = t286;

    // 0x14142ef40: shl r9, 0x1f
    r9 = t287;

    // 0x14142ef44: or rax, r9
    rax = v11036;

    // 0x14142ef4b: mov rdi, r12
    rdi = v10824;

    // 0x14142ef4e: shr rdi, 0x3e
    rdi = t288;

    // 0x14142ef55: or r9b, dil
    r9 = t289;

    // 0x14142ef5b: seta r15b
    r15 = t290;

    // 0x14142ef5f: add esi, edx
    rsi = t291;

    // 0x14142ef67: sete sil
    rsi = t292;

    // 0x14142ef6b: and dl, sil
    rdx = t293;

    // 0x14142ef6e: or dl, r15b
    rdx = t294;

    // 0x14142ef74: seta sil
    rsi = t295;

    // 0x14142ef78: add ebx, ecx
    rbx = t296;

    // 0x14142ef7a: neg ebx
    rbx = t297;

    // 0x14142ef82: sete bl
    rbx = t298;

    // 0x14142ef85: add r11b, dil
    r11 = t289;

    // 0x14142ef88: add r11b, dl
    r11 = t299;

    // 0x14142ef8b: and cl, bl
    rcx = t300;

    // 0x14142ef8d: or cl, sil
    rcx = t301;

    // 0x14142ef90: add cl, r9b
    rcx = t302;

    // 0x14142ef93: sub r11b, cl
    r11 = t303;

    // 0x14142efa0: and rax, rcx
    rax = t304;

    // 0x14142efa3: movzx ecx, r11b
    rcx = t305;

    // 0x14142efa7: shl rcx, 0x3e
    rcx = t306;

    // 0x14142efab: sub rax, r14
    rax = t307;

    // 0x14142efae: add rax, rcx
    rax = t308;

    // 0x14142efb1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9812;

    // 0x14142efb5: imul rax, rbx
    rax = v11228;

    // 0x14142efc3: mov r11, qword ptr [rbp - 0x70]
    r11 = v2844;

    // 0x14142efca: sub rcx, r14
    rcx = t309;

    // 0x14142efcd: sub rcx, rax
    rcx = t310;

    // 0x14142efda: add rdx, rcx
    rdx = t311;

    // 0x14142efdd: add r14, rax
    r14 = t312;

    // 0x14142efe0: add rax, qword ptr [rbp - 0x18]
    rax = t313;

    // 0x14142efe4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10849;

    // 0x14142efe8: sub rcx, rax
    rcx = t314;

    // 0x14142efeb: mov r8, qword ptr [rbp - 0x30]
    r8 = v9484;

    // 0x14142eff3: add r14, rdx
    r14 = v11279;

    // 0x14142eff6: sub rcx, rdx
    rcx = v11297;

    // 0x14142eff9: mov r15, qword ptr [rbp - 0x138]
    r15 = v10122;

    // 0x14142f004: add rcx, r14
    rcx = v11311;

    // 0x14142f00b: mov rax, qword ptr [rbp - 0x58]
    rax = v3054;

    // 0x14142f00f: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7260;

    // 0x14142f016: sub rcx, rax
    rcx = v11354;

    // 0x14142f019: imul rcx, qword ptr [rbp - 0x20]
    rcx = t315;

    // 0x14142f01e: add rax, rcx
    rax = v11364;

    // 0x14142f021: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5901;

    // 0x14142f028: sub r10, rax
    r10 = t316;

    // 0x14142f02b: imul r10, rbx
    r10 = v11378;

    // 0x14142f02f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7724;

    // 0x14142f036: sub rdx, rax
    rdx = t317;

    // 0x14142f039: add rax, r10
    rax = t318;

    // 0x14142f03c: sub rdx, r10
    rdx = t319;

    // 0x14142f03f: add r10, rcx
    r10 = t320;

    // 0x14142f046: add rax, rdx
    rax = v11400;

    // 0x14142f049: add r10, rdx
    r10 = v11416;

    // 0x14142f04c: neg r10
    r10 = t321;

    // 0x14142f053: add r10, rax
    r10 = v11428;

    // 0x14142f060: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3067;

    // 0x14142f067: add rcx, rax
    rcx = t322;

    // 0x14142f06a: add rcx, qword ptr [rbp - 0x50]
    rcx = t323;

    // 0x14142f06e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10178;

    // 0x14142f072: imul rdi, rcx
    rdi = t324;

    // 0x14142f076: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6729;

    // 0x14142f07d: sub rdx, rdi
    rdx = t325;

    // 0x14142f080: add rdx, rax
    rdx = t326;

    // 0x14142f083: imul rdx, rbx
    rdx = v11500;

    // 0x14142f087: sub rcx, rdi
    rcx = t327;

    // 0x14142f08a: sub rcx, rdx
    rcx = t328;

    // 0x14142f095: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v5290;

    // 0x14142f0a3: add r9, rdi
    r9 = t329;

    // 0x14142f0a6: add r9, rdx
    r9 = t330;

    // 0x14142f0a9: add r9, rcx
    r9 = v11550;

    // 0x14142f0ac: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10204;

    // 0x14142f0b3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10466;

    // 0x14142f0b7: imul rdi, rsi
    rdi = t331;

    // 0x14142f0bb: add rdi, r13
    rdi = t332;

    // 0x14142f0cb: sub r12, rcx
    r12 = t333;

    // 0x14142f0d8: add rdx, r12
    rdx = t334;

    // 0x14142f0db: imul rdx, rsi
    rdx = t335;

    // 0x14142f0ec: add rax, rdx
    rax = t336;

    // 0x14142f0ef: mov r8, qword ptr [rbp - 0x160]
    r8 = v8450;

    // 0x14142f0f6: or r8, qword ptr [rbp - 0x168]
    r8 = t337;

    // 0x14142f102: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3119;

    // 0x14142f109: mov r13, qword ptr [rbp - 0x140]
    r13 = v9527;

    // 0x14142f110: sub r13, rsi
    r13 = t338;

    // 0x14142f113: mov dl, byte ptr [rbp - 5]
    rdx = t339;

    // 0x14142f118: or r8, qword ptr [rbp - 0x158]
    r8 = t340;

    // 0x14142f11f: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v2673;

    // 0x14142f126: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9653;

    // 0x14142f130: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9918;

    // 0x14142f13b: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10322;

    // 0x14142f146: mov r12, qword ptr [rbp - 0xb0]
    r12 = v10425;

    // 0x14142f151: mov r12, qword ptr [rbp - 0x68]
    r12 = v10488;

    // 0x14142f159: mov r12, qword ptr [rbp - 0x28]
    r12 = v10700;

    // 0x14142f164: mov r12, qword ptr [rbp - 0x10]
    r12 = v10719;

    // 0x14142f16f: mov r12, qword ptr [rbp - 0x78]
    r12 = v11333;

    // 0x14142f196: mov r12, r8
    r12 = v11672;

    // 0x14142f199: setne al
    rax = t341;

    // 0x14142f19c: or al, dl
    rax = t341;

    // 0x14142f19e: and al, cl
    rax = t342;

    // 0x14142f1a0: movzx eax, al
    rax = t343;

    // 0x14142f1a3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8228;

    // 0x14142f1aa: and eax, edi
    rax = t344;

    // 0x14142f1ac: or rax, rbx
    rax = t345;

    // 0x14142f1af: imul rax, r13
    rax = t346;

    // 0x14142f1c0: sub rcx, rsi
    rcx = t347;

    // 0x14142f1c3: sub rcx, rax
    rcx = t348;

    // 0x14142f1d0: add rdx, rcx
    rdx = t349;

    // 0x14142f1d3: mov r10, qword ptr [rbp - 0x30]
    r10 = v9484;

    // 0x14142f1db: add rdx, rax
    rdx = v11861;

    // 0x14142f1de: mov rax, rsi
    rax = v11644;

    // 0x14142f1e1: add rax, rdx
    rax = t350;

    // 0x14142f1e4: neg rdx
    rdx = t351;

    // 0x14142f1eb: add rdx, rax
    rdx = v11916;

    // 0x14142f1ff: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2792;

    // 0x14142f209: mov r9, qword ptr [rbp - 0x38]
    r9 = v9050;

    // 0x14142f21e: add rcx, rax
    rcx = v11975;

    // 0x14142f24d: imul rax, rdi
    rax = t352;

    // 0x14142f25b: imul rdx, rdi
    rdx = t353;

    // 0x14142f269: add rcx, rdx
    rcx = t354;

    // 0x14142f26c: imul rcx, qword ptr [rbp - 0x110]
    rcx = v12045;

    // 0x14142f274: sub rdx, rcx
    rdx = t355;

    // 0x14142f281: add rsi, rdx
    rsi = t356;

    // 0x14142f284: imul rsi, qword ptr [rbp - 0x118]
    rsi = t357;

    // 0x14142f28c: sub rdx, rsi
    rdx = t358;

    // 0x14142f299: add rdi, rdx
    rdi = t359;

    // 0x14142f29c: imul rdi, qword ptr [rbp - 0x88]
    rdi = v12089;

    // 0x14142f2a4: sub rdx, rdi
    rdx = t360;

    // 0x14142f2b1: add r8, rdx
    r8 = t361;

    // 0x14142f2b8: sub rdx, r8
    rdx = v12101;

    // 0x14142f2c5: add r9, rdx
    r9 = t362;

    // 0x14142f2cc: sub rdx, r9
    rdx = v12123;

    // 0x14142f2d9: add r10, rdx
    r10 = t363;

    // 0x14142f2e0: add rax, qword ptr [rbp - 0xd0]
    rax = t364;

    // 0x14142f2e7: add rax, rcx
    rax = t365;

    // 0x14142f2ea: add rax, rsi
    rax = t366;

    // 0x14142f2ed: add rax, rdi
    rax = t367;

    // 0x14142f2f0: add rax, r8
    rax = v12191;

    // 0x14142f2f3: add rax, r9
    rax = v12199;

    // 0x14142f2f6: add rax, r10
    rax = v12207;

    // 0x14142f303: add rcx, rax
    rcx = t368;

    // 0x14142f306: add rcx, r14
    rcx = t369;

    // 0x14142f310: pop rbp
    rbp = v2057;

    // 0x140416534: mov rsp, r12
    rsp = v11822;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11700;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11713;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11726;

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
    zmm6 = t370;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11765;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11558;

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
    rbx = v11574;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11623;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11936;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12273;

    // 0x14014ff7b: mov rax, rcx
    rax = v12267;

    // 0x14014ff88: mov r10, rsi
    r10 = v12402;

    // 0x14014ff8b: imul r10, r8
    r10 = t371;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12410;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t372;

    // 0x14014ff96: mov rcx, r10
    rcx = v12410;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t373;

    // 0x14014ff9d: shr rbx, cl
    rbx = t374;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12324;

    // 0x14014ffa3: xor rbx, r10
    rbx = t375;

    // 0x14014ffa6: imul rbx, r8
    rbx = t376;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t377;

    // 0x14014ffad: shl rax, 0x30
    rax = t378;

    // 0x14014ffb1: or rax, r9
    rax = t379;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t380;

    // 0x14014ffc9: neg rcx
    rcx = t381;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t382;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t383;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t384;

    // 0x14014fff8: imul rdx, rbx
    rdx = t385;

    // 0x140150003: sub r9, rdx
    r9 = t386;

    // 0x140150006: mov rdx, rax
    rdx = v12466;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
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
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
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
    *(uint8_t*)0x7fff001fee97 = t401;
    *(uint8_t*)0x7fff001fee96 = t402;
    *(uint8_t*)0x7fff001fee95 = t403;
    *(uint8_t*)0x7fff001fee94 = t404;
    *(uint8_t*)0x7fff001fee93 = t405;
    *(uint8_t*)0x7fff001fee92 = t406;
    *(uint8_t*)0x7fff001fee91 = t407;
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
    *(uint8_t*)0x7fff001feecf = t408;
    *(uint8_t*)0x7fff001feece = t409;
    *(uint8_t*)0x7fff001feecd = t410;
    *(uint8_t*)0x7fff001feecc = t411;
    *(uint8_t*)0x7fff001feecb = t412;
    *(uint8_t*)0x7fff001feeca = t413;
    *(uint8_t*)0x7fff001feec9 = t414;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t436;
    *(uint8_t*)0x7fff001fef46 = t437;
    *(uint8_t*)0x7fff001fef45 = t438;
    *(uint8_t*)0x7fff001fef44 = t439;
    *(uint8_t*)0x7fff001fef43 = t440;
    *(uint8_t*)0x7fff001fef42 = t441;
    *(uint8_t*)0x7fff001fef41 = t442;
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
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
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
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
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
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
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

    // 0x14048d265: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141642444: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141642455: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14142d5c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14142d5cf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xaa;
    *(uint8_t*)0x7fff001fed06 = 0xf8;
    *(uint8_t*)0x7fff001fed05 = 0xc;
    *(uint8_t*)0x7fff001fed04 = 0xa8;
    *(uint8_t*)0x7fff001fed03 = 0xb3;
    *(uint8_t*)0x7fff001fed02 = 0x13;
    *(uint8_t*)0x7fff001fed01 = 0x14;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x14142d5db: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t471;
    *(uint8_t*)0x7fff001fed76 = t472;
    *(uint8_t*)0x7fff001fed75 = t473;
    *(uint8_t*)0x7fff001fed74 = t474;
    *(uint8_t*)0x7fff001fed73 = t475;
    *(uint8_t*)0x7fff001fed72 = t476;
    *(uint8_t*)0x7fff001fed71 = t477;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x14142d5e7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x14142d5f3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14142d627: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd59de5ddc1c792f;

    // 0x14142d62a: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14142d63a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd59de5ddc1c7930;

    // 0x14142d671: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v2930;

    // 0x14142d67c: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2894;

    // 0x14142d68e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t492;
    *(uint8_t*)0x7fff001fed6e = t493;
    *(uint8_t*)0x7fff001fed6d = t494;
    *(uint8_t*)0x7fff001fed6c = t495;
    *(uint8_t*)0x7fff001fed6b = t496;
    *(uint8_t*)0x7fff001fed6a = t497;
    *(uint8_t*)0x7fff001fed69 = t498;
    *(uint64_t*)0x7fff001fed68 = v2976;

    // 0x14142d69d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2989;

    // 0x14142d6ac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3002;

    // 0x14142d6bb: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3015;

    // 0x14142d6ca: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3028;

    // 0x14142d6d9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v3041;

    // 0x14142d6e5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3054;

    // 0x14142d6f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t506;
    *(uint8_t*)0x7fff001fed0e = t507;
    *(uint8_t*)0x7fff001fed0d = t508;
    *(uint8_t*)0x7fff001fed0c = t509;
    *(uint8_t*)0x7fff001fed0b = t510;
    *(uint8_t*)0x7fff001fed0a = t511;
    *(uint8_t*)0x7fff001fed09 = t512;
    *(uint64_t*)0x7fff001fed08 = v3067;

    // 0x14142d700: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v3080;

    // 0x14142d70c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v3093;

    // 0x14142d71b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t527;
    *(uint8_t*)0x7fff001fed16 = t528;
    *(uint8_t*)0x7fff001fed15 = t529;
    *(uint8_t*)0x7fff001fed14 = t530;
    *(uint8_t*)0x7fff001fed13 = t531;
    *(uint8_t*)0x7fff001fed12 = t532;
    *(uint8_t*)0x7fff001fed11 = t533;
    *(uint64_t*)0x7fff001fed10 = v3106;

    // 0x14142d72a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t534;
    *(uint8_t*)0x7fff001fec3e = t535;
    *(uint8_t*)0x7fff001fec3d = t536;
    *(uint8_t*)0x7fff001fec3c = t537;
    *(uint8_t*)0x7fff001fec3b = t538;
    *(uint8_t*)0x7fff001fec3a = t539;
    *(uint8_t*)0x7fff001fec39 = t540;
    *(uint64_t*)0x7fff001fec38 = v3119;

    // 0x14142d7a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3242;

    // 0x14142d7bb: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3270;

    // 0x14142d7dc: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14142d80f: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3306;

    // 0x14142d823: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14142d868: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142d873: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14142d879: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3495;

    // 0x14142d88a: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xee;
    *(uint8_t*)0x7fff001fedc6 = 0xb5;
    *(uint8_t*)0x7fff001fedc5 = 0x59;
    *(uint8_t*)0x7fff001fedc4 = 0xe;
    *(uint8_t*)0x7fff001fedc3 = 0x36;
    *(uint8_t*)0x7fff001fedc2 = 0xea;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x14142d8b0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3134;

    // 0x14142d947: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3716;

    // 0x14142d94b: mov qword ptr [rbp - 0x1f0], r12
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v2673;

    // 0x14142d95b: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3756;

    // 0x14142d987: mov esi, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x14142d98a: sub esi, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x14142d98d: add esi, 0xffffd60d
    *(bytes<0>*)<sym> = t543;

    // 0x14142d9b3: cmp r15, rax
    *(bytes<0>*)<sym> = t544;

    // 0x14142d9b6: adc r10d, 0
    *(bytes<0>*)<sym> = t545;

    // 0x14142d9ba: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3fffffffffd;

    // 0x14142d9be: adc r10d, -1
    *(bytes<0>*)<sym> = t546;

    // 0x14142d9cf: cmp r14, r15
    *(bytes<0>*)<sym> = t547;

    // 0x14142d9d5: adc edi, 0
    *(bytes<0>*)<sym> = t548;

    // 0x14142d9d8: shr edi, 0x15
    *(bytes<0>*)<sym> = t549;

    // 0x14142d9db: and edi, 1
    *(bytes<0>*)<sym> = t550;

    // 0x14142d9e2: cmp rbx, r9
    *(bytes<0>*)<sym> = t551;

    // 0x14142d9e5: adc r11d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14142d9ef: shr r11d, 0x15
    *(bytes<0>*)<sym> = t553;

    // 0x14142d9f3: and r11d, 1
    *(bytes<0>*)<sym> = t554;

    // 0x14142daf0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x14142daf4: imul esi, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x14142daf7: lea eax, [rsi + r13]
    *(bytes<0>*)<sym> = t558;

    // 0x14142dafb: add eax, 0x29f3
    *(bytes<0>*)<sym> = t559;

    // 0x14142db04: mov word ptr [r12 + rdx], ax
    *(uint8_t*)0x7fff001fec21 = t560;
    *(uint16_t*)0x7fff001fec20 = t561;

    // 0x14142db3e: lea esi, [r8 + 4]
    *(bytes<0>*)<sym> = t562;

    // 0x14142db42: imul esi, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x14142db45: shr r8d, 0xe
    *(bytes<0>*)<sym> = t564;

    // 0x14142db49: add r8d, 0x3ffd
    *(bytes<0>*)<sym> = t565;

    // 0x14142db50: imul r8d, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x14142db71: add esi, 0x3ffe
    *(bytes<0>*)<sym> = t567;

    // 0x14142db77: and esi, 0x3fff
    *(bytes<0>*)<sym> = t568;

    // 0x14142db7f: cmp si, 2
    *(bytes<0>*)<sym> = t569;

    // 0x14142db87: add edi, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x14142db8a: shl edi, 0xe
    *(bytes<0>*)<sym> = t571;

    // 0x14142db8d: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t572;

    // 0x14142db90: add edx, 0xffffc000
    *(bytes<0>*)<sym> = t573;

    // 0x14142db96: mov word ptr [rcx + rax], dx
    *(uint8_t*)0x7fff001fec21 = t574;
    *(uint16_t*)0x7fff001fec20 = t575;

    // 0x14142dbcf: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec20 = v4595;

    // 0x14142dbe0: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x6e;
    *(uint8_t*)0x7fff001fec7e = 0x76;
    *(uint8_t*)0x7fff001fec7d = 0x92;
    *(uint8_t*)0x7fff001fec7c = 0x53;
    *(uint8_t*)0x7fff001fec7b = 0xac;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x1f;
    *(uint64_t*)0x7fff001fec78 = v4610;

    // 0x14142dbfa: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xd1;
    *(uint8_t*)0x7fff001fec76 = 0x95;
    *(uint8_t*)0x7fff001fec75 = 0xd3;
    *(uint8_t*)0x7fff001fec74 = 0xa0;
    *(uint8_t*)0x7fff001fec73 = 0x1c;
    *(uint8_t*)0x7fff001fec72 = 0x94;
    *(uint8_t*)0x7fff001fec71 = 0xf2;
    *(uint64_t*)0x7fff001fec70 = v4640;

    // 0x14142dc25: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x37;
    *(uint8_t*)0x7fff001fec86 = 0x10;
    *(uint8_t*)0x7fff001fec85 = 0xac;
    *(uint8_t*)0x7fff001fec84 = 0x85;
    *(uint8_t*)0x7fff001fec83 = 0x77;
    *(uint8_t*)0x7fff001fec82 = 0x14;
    *(uint8_t*)0x7fff001fec81 = 0x92;
    *(uint64_t*)0x7fff001fec80 = v4697;

    // 0x14142dc3e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x71;
    *(uint8_t*)0x7fff001fec6e = 0x89;
    *(uint8_t*)0x7fff001fec6d = 0xac;
    *(uint8_t*)0x7fff001fec6c = 0x21;
    *(uint8_t*)0x7fff001fec6b = 0x22;
    *(uint8_t*)0x7fff001fec6a = 0x92;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint64_t*)0x7fff001fec68 = v4724;

    // 0x14142dc4c: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0xff;
    *(uint8_t*)0x7fff001fec66 = 0xff;
    *(uint8_t*)0x7fff001fec65 = 0xff;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint64_t*)0x7fff001fec60 = v4745;

    // 0x14142dce9: mov dword ptr [rdx + rdi], ebx
    *(uint32_t*)0x7fff001fec20 = 0x1d6d02be;

    // 0x14142dcfb: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xfa9f4d74f8cbfa40;

    // 0x14142dd2b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t576;
    *(uint8_t*)0x7fff001fedce = t577;
    *(uint8_t*)0x7fff001fedcd = t578;
    *(uint8_t*)0x7fff001fedcc = t579;
    *(uint8_t*)0x7fff001fedcb = t580;
    *(uint8_t*)0x7fff001fedca = t581;
    *(uint8_t*)0x7fff001fedc9 = t582;
    *(uint64_t*)0x7fff001fedc8 = v5030;

    // 0x14142dd4c: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fec20 = v5071;

    // 0x14142dd90: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5168;

    // 0x14142dda4: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xb2;
    *(uint8_t*)0x7fff001fec8e = 0x69;
    *(uint8_t*)0x7fff001fec8d = 0xe3;
    *(uint8_t*)0x7fff001fec8c = 0x9d;
    *(uint8_t*)0x7fff001fec8b = 0xdc;
    *(uint8_t*)0x7fff001fec8a = 0xaa;
    *(uint8_t*)0x7fff001fec89 = 0xf1;
    *(uint64_t*)0x7fff001fec88 = v5196;

    // 0x14142ddbf: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint8_t*)0x7fff001fec28 = 0xff;
    *(uint128_t*)0x7fff001fec20 = 0xffffffffffffffff7189ac212292ff82;

    // 0x14142ddd1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5270;

    // 0x14142dde2: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0xb1;
    *(uint8_t*)0x7fff001fec5e = 0x88;
    *(uint8_t*)0x7fff001fec5d = 0x93;
    *(uint8_t*)0x7fff001fec5c = 0x9e;
    *(uint8_t*)0x7fff001fec5b = 0xdf;
    *(uint8_t*)0x7fff001fec5a = 0x8a;
    *(uint8_t*)0x7fff001fec59 = 0xfe;
    *(uint64_t*)0x7fff001fec58 = v5290;

    // 0x14142de51: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x14142de60: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fec27 = 0x91;
    *(uint8_t*)0x7fff001fec26 = 0x8c;
    *(uint8_t*)0x7fff001fec25 = 0xab;
    *(uint8_t*)0x7fff001fec24 = 0x1f;
    *(uint8_t*)0x7fff001fec23 = 0x22;
    *(uint8_t*)0x7fff001fec22 = 0x92;
    *(uint8_t*)0x7fff001fec21 = 0xfe;
    *(uint64_t*)0x7fff001fec20 = v5448;

    // 0x14142debc: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5550;

    // 0x14142df04: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142df0d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142df42: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142df50: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142df5a: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142df69: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142dfa9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2311734117781efe;

    // 0x14142dfb0: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5920;

    // 0x14142dfbe: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2311734117781efd;

    // 0x14142e004: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x93;
    *(uint8_t*)0x7fff001fec96 = 0x8f;
    *(uint8_t*)0x7fff001fec95 = 0xf5;
    *(uint8_t*)0x7fff001fec94 = 0x1f;
    *(uint8_t*)0x7fff001fec93 = 0x43;
    *(uint8_t*)0x7fff001fec92 = 0xae;
    *(uint8_t*)0x7fff001fec91 = 0xeb;
    *(uint64_t*)0x7fff001fec90 = v5901;

    // 0x14142e097: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6178;

    // 0x14142e0a1: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6197;

    // 0x14142e0b0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6220;

    // 0x14142e0b8: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x21;
    *(uint8_t*)0x7fff001fede6 = 0x87;
    *(uint8_t*)0x7fff001fede5 = 0x1e;
    *(uint8_t*)0x7fff001fede4 = 0xba;
    *(uint8_t*)0x7fff001fede3 = 0xb6;
    *(uint8_t*)0x7fff001fede2 = 0x27;
    *(uint8_t*)0x7fff001fede1 = 0x1d;
    *(uint64_t*)0x7fff001fede0 = v6239;

    // 0x14142e142: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v6390;

    // 0x14142e1d8: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v6577;

    // 0x14142e240: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6695;

    // 0x14142e248: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x2c;
    *(uint8_t*)0x7fff001fecbe = 0x7e;
    *(uint8_t*)0x7fff001fecbd = 0xa4;
    *(uint8_t*)0x7fff001fecbc = 0xa2;
    *(uint8_t*)0x7fff001fecbb = 0xe7;
    *(uint8_t*)0x7fff001fecba = 0xc5;
    *(uint8_t*)0x7fff001fecb9 = 0xb8;
    *(uint64_t*)0x7fff001fecb8 = v6710;

    // 0x14142e253: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x21;
    *(uint8_t*)0x7fff001fec9e = 0x87;
    *(uint8_t*)0x7fff001fec9d = 0x1e;
    *(uint8_t*)0x7fff001fec9c = 0xba;
    *(uint8_t*)0x7fff001fec9b = 0xb6;
    *(uint8_t*)0x7fff001fec9a = 0x27;
    *(uint8_t*)0x7fff001fec99 = 0x1d;
    *(uint64_t*)0x7fff001fec98 = v6729;

    // 0x14142e25e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6748;

    // 0x14142e266: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6763;

    // 0x14142e2b3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e2bb: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e2fb: cmp r11, r14
    *(bytes<0>*)<sym> = v6669;

    // 0x14142e302: cmp rcx, r14
    *(bytes<0>*)<sym> = v6796;

    // 0x14142e354: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e368: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e372: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e37d: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e3ac: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0x73;
    *(uint8_t*)0x7fff001fecad = 0xee;
    *(uint8_t*)0x7fff001fecac = 0x7a;
    *(uint8_t*)0x7fff001fecab = 0xc7;
    *(uint8_t*)0x7fff001fecaa = 0xc8;
    *(uint8_t*)0x7fff001feca9 = 0xba;
    *(uint64_t*)0x7fff001feca8 = v7260;

    // 0x14142e3ce: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x85;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0x1b;
    *(uint8_t*)0x7fff001fedf4 = 0xb1;
    *(uint8_t*)0x7fff001fedf3 = 0xe8;
    *(uint8_t*)0x7fff001fedf2 = 0xab;
    *(uint8_t*)0x7fff001fedf1 = 0xfd;
    *(uint64_t*)0x7fff001fedf0 = v7297;

    // 0x14142e424: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7398;

    // 0x14142e482: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e4bc: cmp qword ptr [rbp - 0x90], r15
    *(bytes<0>*)<sym> = v7398;

    // 0x14142e4c6: cmp r11, r15
    *(bytes<0>*)<sym> = v7451;

    // 0x14142e4ef: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142e506: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x92;
    *(uint8_t*)0x7fff001fecc6 = 0x3a;
    *(uint8_t*)0x7fff001fecc5 = 0xce;
    *(uint8_t*)0x7fff001fecc4 = 0x79;
    *(uint8_t*)0x7fff001fecc3 = 0x2e;
    *(uint8_t*)0x7fff001fecc2 = 0xcd;
    *(uint8_t*)0x7fff001fecc1 = 0xb7;
    *(uint64_t*)0x7fff001fecc0 = v7724;

    // 0x14142e55e: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v7838;

    // 0x14142e67a: cmp r9, rax
    *(bytes<0>*)<sym> = t583;

    // 0x14142e6b4: and r11d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x14142e6b7: or r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t585;

    // 0x14142e6bb: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t586;
    *(uint8_t*)0x7fff001fed96 = t587;
    *(uint8_t*)0x7fff001fed95 = t588;
    *(uint8_t*)0x7fff001fed94 = t589;
    *(uint8_t*)0x7fff001fed93 = t590;
    *(uint8_t*)0x7fff001fed92 = t591;
    *(uint8_t*)0x7fff001fed91 = t592;
    *(uint64_t*)0x7fff001fed90 = v8228;

    // 0x14142e707: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8318;

    // 0x14142e72f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t593;
    *(uint8_t*)0x7fff001fecce = t594;
    *(uint8_t*)0x7fff001feccd = t595;
    *(uint8_t*)0x7fff001feccc = t596;
    *(uint8_t*)0x7fff001feccb = t597;
    *(uint8_t*)0x7fff001fecca = t598;
    *(uint8_t*)0x7fff001fecc9 = t599;
    *(uint64_t*)0x7fff001fecc8 = v8359;

    // 0x14142e739: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t600;
    *(uint8_t*)0x7fff001fee2c = t600;

    // 0x14142e77a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t601;
    *(uint8_t*)0x7fff001fecd6 = t602;
    *(uint8_t*)0x7fff001fecd5 = t603;
    *(uint8_t*)0x7fff001fecd4 = t604;
    *(uint8_t*)0x7fff001fecd3 = t605;
    *(uint8_t*)0x7fff001fecd2 = t606;
    *(uint8_t*)0x7fff001fecd1 = t607;
    *(uint64_t*)0x7fff001fecd0 = v8450;

    // 0x14142e784: mov r12d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x14142e787: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t609;
    *(uint32_t*)0x7fff001fed48 = t608;

    // 0x14142e7d4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t610;
    *(uint8_t*)0x7fff001fecde = t611;
    *(uint8_t*)0x7fff001fecdd = t612;
    *(uint8_t*)0x7fff001fecdc = t613;
    *(uint8_t*)0x7fff001fecdb = t614;
    *(uint8_t*)0x7fff001fecda = t615;
    *(uint8_t*)0x7fff001fecd9 = t616;
    *(uint64_t*)0x7fff001fecd8 = v8563;

    // 0x14142e7de: mov r15d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x14142e7e1: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t618;
    *(uint32_t*)0x7fff001fed4c = t617;

    // 0x14142e838: movzx eax, bl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x14142e83b: and eax, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x14142e83e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t622;
    *(uint8_t*)0x7fff001fed1e = t623;
    *(uint8_t*)0x7fff001fed1d = t624;
    *(uint8_t*)0x7fff001fed1c = t625;
    *(uint8_t*)0x7fff001fed1b = t626;
    *(uint8_t*)0x7fff001fed1a = t627;
    *(uint8_t*)0x7fff001fed19 = t628;
    *(uint64_t*)0x7fff001fed18 = v8688;

    // 0x14142e912: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8930;

    // 0x14142e930: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8764;

    // 0x14142e968: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b546354a5932692;

    // 0x14142e97b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9050;

    // 0x14142e9ae: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x56;
    *(uint8_t*)0x7fff001fecee = 0xa4;
    *(uint8_t*)0x7fff001feced = 0xda;
    *(uint8_t*)0x7fff001fecec = 0x8c;
    *(uint8_t*)0x7fff001feceb = 0x45;
    *(uint8_t*)0x7fff001fecea = 0x50;
    *(uint8_t*)0x7fff001fece9 = 0x7b;
    *(uint64_t*)0x7fff001fece8 = v9121;

    // 0x14142e9be: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t629;
    *(uint8_t*)0x7fff001fed7e = t630;
    *(uint8_t*)0x7fff001fed7d = t631;
    *(uint8_t*)0x7fff001fed7c = t632;
    *(uint8_t*)0x7fff001fed7b = t633;
    *(uint8_t*)0x7fff001fed7a = t634;
    *(uint8_t*)0x7fff001fed79 = t635;
    *(uint64_t*)0x7fff001fed78 = v8947;

    // 0x14142eaec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9484;

    // 0x14142eb08: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9527;

    // 0x14142eb67: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t636;
    *(uint8_t*)0x7fff001fed7e = t637;
    *(uint8_t*)0x7fff001fed7d = t638;
    *(uint8_t*)0x7fff001fed7c = t639;
    *(uint8_t*)0x7fff001fed7b = t640;
    *(uint8_t*)0x7fff001fed7a = t641;
    *(uint8_t*)0x7fff001fed79 = t642;
    *(uint64_t*)0x7fff001fed78 = v9653;

    // 0x14142ebbd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v9734;

    // 0x14142ebef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9812;

    // 0x14142ec2f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t650;
    *(uint8_t*)0x7fff001fed76 = t651;
    *(uint8_t*)0x7fff001fed75 = t652;
    *(uint8_t*)0x7fff001fed74 = t653;
    *(uint8_t*)0x7fff001fed73 = t654;
    *(uint8_t*)0x7fff001fed72 = t655;
    *(uint8_t*)0x7fff001fed71 = t656;
    *(uint64_t*)0x7fff001fed70 = v9918;

    // 0x14142ec79: and edx, 0x42341
    *(bytes<0>*)<sym> = t657;

    // 0x14142ec7f: cmp r8, rsi
    *(bytes<0>*)<sym> = t658;

    // 0x14142ec82: adc r13d, 0
    *(bytes<0>*)<sym> = t659;

    // 0x14142ec89: cmp r8, rdi
    *(bytes<0>*)<sym> = t660;

    // 0x14142ec8c: sbb r13d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14142ec8f: add r13d, 0x211a0
    *(bytes<0>*)<sym> = t662;

    // 0x14142ecb8: movzx eax, cl
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x14142ecdf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10128;

    // 0x14142ecf3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t665;
    *(uint8_t*)0x7fff001fedd6 = t666;
    *(uint8_t*)0x7fff001fedd5 = t667;
    *(uint8_t*)0x7fff001fedd4 = t668;
    *(uint8_t*)0x7fff001fedd3 = t669;
    *(uint8_t*)0x7fff001fedd2 = t670;
    *(uint8_t*)0x7fff001fedd1 = t671;
    *(uint64_t*)0x7fff001fedd0 = v10178;

    // 0x14142ed05: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t672;
    *(uint8_t*)0x7fff001fed56 = t673;
    *(uint8_t*)0x7fff001fed55 = t674;
    *(uint8_t*)0x7fff001fed54 = t675;
    *(uint8_t*)0x7fff001fed53 = t676;
    *(uint8_t*)0x7fff001fed52 = t677;
    *(uint8_t*)0x7fff001fed51 = t678;
    *(uint64_t*)0x7fff001fed50 = v10204;

    // 0x14142ed48: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10122;

    // 0x14142ed52: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t679;
    *(uint8_t*)0x7fff001fed8e = t680;
    *(uint8_t*)0x7fff001fed8d = t681;
    *(uint8_t*)0x7fff001fed8c = t682;
    *(uint8_t*)0x7fff001fed8b = t683;
    *(uint8_t*)0x7fff001fed8a = t684;
    *(uint8_t*)0x7fff001fed89 = t685;
    *(uint64_t*)0x7fff001fed88 = v10322;

    // 0x14142ed9c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t686;
    *(uint8_t*)0x7fff001fed86 = t687;
    *(uint8_t*)0x7fff001fed85 = t688;
    *(uint8_t*)0x7fff001fed84 = t689;
    *(uint8_t*)0x7fff001fed83 = t690;
    *(uint8_t*)0x7fff001fed82 = t691;
    *(uint8_t*)0x7fff001fed81 = t692;
    *(uint64_t*)0x7fff001fed80 = v10425;

    // 0x14142edc2: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t693;
    *(uint8_t*)0x7fff001fedee = t694;
    *(uint8_t*)0x7fff001feded = t695;
    *(uint8_t*)0x7fff001fedec = t696;
    *(uint8_t*)0x7fff001fedeb = t697;
    *(uint8_t*)0x7fff001fedea = t698;
    *(uint8_t*)0x7fff001fede9 = t699;
    *(uint64_t*)0x7fff001fede8 = v10466;

    // 0x14142edd1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t700;
    *(uint8_t*)0x7fff001fedce = t701;
    *(uint8_t*)0x7fff001fedcd = t702;
    *(uint8_t*)0x7fff001fedcc = t703;
    *(uint8_t*)0x7fff001fedcb = t704;
    *(uint8_t*)0x7fff001fedca = t705;
    *(uint8_t*)0x7fff001fedc9 = t706;
    *(uint64_t*)0x7fff001fedc8 = v10488;

    // 0x14142ee07: mov eax, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t617;

    // 0x14142ee1f: movzx eax, al
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x14142ee22: mov r8d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t608;

    // 0x14142ee29: and r8d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x14142ee3b: mov esi, eax
    *(bytes<0>*)<sym> = t710;

    // 0x14142ee49: movzx esi, sil
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x14142ee58: or eax, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x14142ee70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t714;
    *(uint8_t*)0x7fff001fee0e = t715;
    *(uint8_t*)0x7fff001fee0d = t716;
    *(uint8_t*)0x7fff001fee0c = t717;
    *(uint8_t*)0x7fff001fee0b = t718;
    *(uint8_t*)0x7fff001fee0a = t719;
    *(uint8_t*)0x7fff001fee09 = t720;
    *(uint64_t*)0x7fff001fee08 = v10700;

    // 0x14142ee7b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v10719;

    // 0x14142ee94: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10742;

    // 0x14142eed0: or ecx, r12d
    *(bytes<0>*)<sym> = t728;

    // 0x14142eed3: lea eax, [r11 + r12]
    *(bytes<0>*)<sym> = t728;

    // 0x14142eee2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t729;
    *(uint8_t*)0x7fff001fedbe = t730;
    *(uint8_t*)0x7fff001fedbd = t731;
    *(uint8_t*)0x7fff001fedbc = t732;
    *(uint8_t*)0x7fff001fedbb = t733;
    *(uint8_t*)0x7fff001fedba = t734;
    *(uint8_t*)0x7fff001fedb9 = t735;
    *(uint64_t*)0x7fff001fedb8 = v10849;

    // 0x14142eeeb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t736;
    *(uint8_t*)0x7fff001fee1e = t737;
    *(uint8_t*)0x7fff001fee1d = t738;
    *(uint8_t*)0x7fff001fee1c = t739;
    *(uint8_t*)0x7fff001fee1b = t740;
    *(uint8_t*)0x7fff001fee1a = t741;
    *(uint8_t*)0x7fff001fee19 = t742;
    *(uint64_t*)0x7fff001fee18 = v10868;

    // 0x14142eefc: and edi, edx
    *(bytes<0>*)<sym> = t743;

    // 0x14142ef1a: lea r9d, [rbx + rsi]
    *(bytes<0>*)<sym> = t744;

    // 0x14142ef1e: or ebx, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14142ef22: cmp ecx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x14142ef29: cmp eax, edi
    *(bytes<0>*)<sym> = t745;

    // 0x14142ef2e: add r9d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x14142ef34: and r8d, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x14142ef37: sub r9d, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x14142ef3a: sub r9d, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x14142ef3d: and r10d, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x14142ef58: cmp r15d, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x14142ef5f: add esi, edx
    *(bytes<0>*)<sym> = t752;

    // 0x14142ef61: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t753;

    // 0x14142ef71: cmp r10d, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x14142ef78: add ebx, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x14142ef7a: neg ebx
    *(bytes<0>*)<sym> = t756;

    // 0x14142ef7c: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t757;

    // 0x14142efa3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t758;
    *(bytes<0>*)<sym> = t759;

    // 0x14142f007: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t760;
    *(uint8_t*)0x7fff001fedbe = t761;
    *(uint8_t*)0x7fff001fedbd = t762;
    *(uint8_t*)0x7fff001fedbc = t763;
    *(uint8_t*)0x7fff001fedbb = t764;
    *(uint8_t*)0x7fff001fedba = t765;
    *(uint8_t*)0x7fff001fedb9 = t766;
    *(uint64_t*)0x7fff001fedb8 = v11333;

    // 0x14142f12d: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t767;
    *(uint8_t*)0x7fff001fee46 = t768;
    *(uint8_t*)0x7fff001fee45 = t769;
    *(uint8_t*)0x7fff001fee44 = t770;
    *(uint8_t*)0x7fff001fee43 = t771;
    *(uint8_t*)0x7fff001fee42 = t772;
    *(uint8_t*)0x7fff001fee41 = t773;
    *(uint64_t*)0x7fff001fee40 = v11674;

    // 0x14142f137: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t774;
    *(uint8_t*)0x7fff001fee4e = t775;
    *(uint8_t*)0x7fff001fee4d = t776;
    *(uint8_t*)0x7fff001fee4c = t777;
    *(uint8_t*)0x7fff001fee4b = t778;
    *(uint8_t*)0x7fff001fee4a = t779;
    *(uint8_t*)0x7fff001fee49 = t780;
    *(uint64_t*)0x7fff001fee48 = v11687;

    // 0x14142f142: mov qword ptr [r8 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t781;
    *(uint8_t*)0x7fff001fee76 = t782;
    *(uint8_t*)0x7fff001fee75 = t783;
    *(uint8_t*)0x7fff001fee74 = t784;
    *(uint8_t*)0x7fff001fee73 = t785;
    *(uint8_t*)0x7fff001fee72 = t786;
    *(uint8_t*)0x7fff001fee71 = t787;
    *(uint64_t*)0x7fff001fee70 = v11700;

    // 0x14142f14d: mov qword ptr [r8 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t788;
    *(uint8_t*)0x7fff001fee8e = t789;
    *(uint8_t*)0x7fff001fee8d = t790;
    *(uint8_t*)0x7fff001fee8c = t791;
    *(uint8_t*)0x7fff001fee8b = t792;
    *(uint8_t*)0x7fff001fee8a = t793;
    *(uint8_t*)0x7fff001fee89 = t794;
    *(uint64_t*)0x7fff001fee88 = v11713;

    // 0x14142f155: mov qword ptr [r8 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t795;
    *(uint8_t*)0x7fff001fee96 = t796;
    *(uint8_t*)0x7fff001fee95 = t797;
    *(uint8_t*)0x7fff001fee94 = t798;
    *(uint8_t*)0x7fff001fee93 = t799;
    *(uint8_t*)0x7fff001fee92 = t800;
    *(uint8_t*)0x7fff001fee91 = t801;
    *(uint64_t*)0x7fff001fee90 = v11726;

    // 0x14142f15d: mov qword ptr [r8 + 0xd8], r12
    *(uint8_t*)0x7fff001fef1f = t802;
    *(uint8_t*)0x7fff001fef1e = t803;
    *(uint8_t*)0x7fff001fef1d = t804;
    *(uint8_t*)0x7fff001fef1c = t805;
    *(uint8_t*)0x7fff001fef1b = t806;
    *(uint8_t*)0x7fff001fef1a = t807;
    *(uint8_t*)0x7fff001fef19 = t808;
    *(uint64_t*)0x7fff001fef18 = v11739;

    // 0x14142f168: mov qword ptr [r8 + 0xe0], r12
    *(uint8_t*)0x7fff001fef27 = t809;
    *(uint8_t*)0x7fff001fef26 = t810;
    *(uint8_t*)0x7fff001fef25 = t811;
    *(uint8_t*)0x7fff001fef24 = t812;
    *(uint8_t*)0x7fff001fef23 = t813;
    *(uint8_t*)0x7fff001fef22 = t814;
    *(uint8_t*)0x7fff001fef21 = t815;
    *(uint64_t*)0x7fff001fef20 = v11752;

    // 0x14142f173: mov qword ptr [r8 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v11765;

    // 0x14142f17a: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t823;
    *(uint8_t*)0x7fff001fef36 = t824;
    *(uint8_t*)0x7fff001fef35 = t825;
    *(uint8_t*)0x7fff001fef34 = t826;
    *(uint8_t*)0x7fff001fef33 = t827;
    *(uint8_t*)0x7fff001fef32 = t828;
    *(uint8_t*)0x7fff001fef31 = t829;
    *(uint64_t*)0x7fff001fef30 = v11456;

    // 0x14142f181: mov qword ptr [r8 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t830;
    *(uint8_t*)0x7fff001fef3e = t831;
    *(uint8_t*)0x7fff001fef3d = t832;
    *(uint8_t*)0x7fff001fef3c = t833;
    *(uint8_t*)0x7fff001fef3b = t834;
    *(uint8_t*)0x7fff001fef3a = t835;
    *(uint8_t*)0x7fff001fef39 = t836;
    *(uint64_t*)0x7fff001fef38 = v11558;

    // 0x14142f188: mov qword ptr [r8 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t837;
    *(uint8_t*)0x7fff001fef96 = t838;
    *(uint8_t*)0x7fff001fef95 = t839;
    *(uint8_t*)0x7fff001fef94 = t840;
    *(uint8_t*)0x7fff001fef93 = t841;
    *(uint8_t*)0x7fff001fef92 = t842;
    *(uint8_t*)0x7fff001fef91 = t843;
    *(uint64_t*)0x7fff001fef90 = v11574;

    // 0x14142f18f: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t844;
    *(uint8_t*)0x7fff001fef9e = t845;
    *(uint8_t*)0x7fff001fef9d = t846;
    *(uint8_t*)0x7fff001fef9c = t847;
    *(uint8_t*)0x7fff001fef9b = t848;
    *(uint8_t*)0x7fff001fef9a = t849;
    *(uint8_t*)0x7fff001fef99 = t850;
    *(uint64_t*)0x7fff001fef98 = v11623;

    // 0x14142f1a0: movzx eax, al
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x14142f1aa: and eax, edi
    *(bytes<0>*)<sym> = t853;

    // 0x14142f1ee: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t854;
    *(uint8_t*)0x7fff001fefb6 = t855;
    *(uint8_t*)0x7fff001fefb5 = t856;
    *(uint8_t*)0x7fff001fefb4 = t857;
    *(uint8_t*)0x7fff001fefb3 = t858;
    *(uint8_t*)0x7fff001fefb2 = t859;
    *(uint8_t*)0x7fff001fefb1 = t860;
    *(uint64_t*)0x7fff001fefb0 = v11936;

    // 0x14142f221: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11983;

    // 0x14142f23c: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12012;

    // 0x140416537: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x14041653c;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t861;

    // 0x140416544: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x140416548;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t862;
    *(uint8_t*)0x7fff001feff6 = t863;
    *(uint8_t*)0x7fff001feff5 = t864;
    *(uint8_t*)0x7fff001feff4 = t865;
    *(uint8_t*)0x7fff001feff3 = t866;
    *(uint8_t*)0x7fff001feff2 = t867;
    *(uint8_t*)0x7fff001feff1 = t868;
    *(uint64_t*)0x7fff001feff0 = v12279;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t869;
    *(uint8_t*)0x7fff001fefee = t870;
    *(uint8_t*)0x7fff001fefed = t871;
    *(uint8_t*)0x7fff001fefec = t872;
    *(uint8_t*)0x7fff001fefeb = t873;
    *(uint8_t*)0x7fff001fefea = t874;
    *(uint8_t*)0x7fff001fefe9 = t875;
    *(uint64_t*)0x7fff001fefe8 = v12287;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t876;
    *(uint8_t*)0x7fff001fefe6 = t877;
    *(uint8_t*)0x7fff001fefe5 = t878;
    *(uint8_t*)0x7fff001fefe4 = t879;
    *(uint8_t*)0x7fff001fefe3 = t880;
    *(uint8_t*)0x7fff001fefe2 = t881;
    *(uint8_t*)0x7fff001fefe1 = t882;
    *(uint64_t*)0x7fff001fefe0 = v12320;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t883;
    *(uint8_t*)0x7fff001fefde = t884;
    *(uint8_t*)0x7fff001fefdd = t885;
    *(uint8_t*)0x7fff001fefdc = t886;
    *(uint8_t*)0x7fff001fefdb = t887;
    *(uint8_t*)0x7fff001fefda = t888;
    *(uint8_t*)0x7fff001fefd9 = t889;
    *(uint64_t*)0x7fff001fefd8 = v12318;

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
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;
```
