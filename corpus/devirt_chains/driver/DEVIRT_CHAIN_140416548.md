# Devirtualized pseudocode — chain driver_140416548

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416548` |
| seed | `0xb76f6a0c449d8518` |
| insns_emulated | `4000` |
| expected_insns | `1772` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdc8e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1637 |
| raw mem_writes | 6058 |
| stmts after lifting | 3443 |
| constant-only writes before fold | 1843 |
| constant-only writes after fold  | 1843 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1139 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x80
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdc8e5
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
   t94 = (v5067 + v3270)
   t95 = (v5403 - v5396)
   t96 = (v5413 + v5405)
   t97 = (v5425 + v5444)
   t98 = (v7889 ^ v7885)
   t99 = (v7891 * v7885)
  t100 = (v7902 >> 0x3c)
  t101 = (v7911 >> 0x20)
  t102 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t103 = (v7920 ^ v7898)
  t104 = (v7936 ^ v7934)
  t105 = (v7938 * v7934)
  t106 = (v7949 >> 0x3c)
  t107 = (v7958 >> 0x20)
  t108 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t109 = (v7927 * v7885)
  t110 = (v7967 ^ v7945)
  t111 = (v7978 * v7934)
  t112 = (v7985 ^ v7974)
  t113 = (v7996 ^ v7989)
  t114 = (v8011 ^ v8009)
  t115 = (v8013 * v8009)
  t116 = (v8024 >> 0x3c)
  t117 = (v8033 >> 0x20)
  t118 = (v8035 >> (zext<64>(extract<7:0>(v8026)) & 0x3f))
  t119 = (v8042 ^ v8020)
  t120 = (v8049 * v8009)
  t121 = (v8056 ^ v7974)
  t122 = (v8067 ^ v8060)
  t123 = (v8069 | v7998)
  t124 = concat(0x0, ((v8092 == 1) ? 0x1 : 0x0))
  t125 = (v8098 ^ v8096)
  t126 = (v8100 * v8096)
  t127 = (v8111 >> 0x3c)
  t128 = (v8120 >> 0x20)
  t129 = (v8122 >> (zext<64>(extract<7:0>(v8113)) & 0x3f))
  t130 = (v8129 ^ v8107)
  t131 = (v8136 * v8096)
  t132 = (v8143 ^ v7974)
  t133 = concat(0x0, ((v8169 == 1) ? 0x1 : 0x0))
  t134 = (v8181 ^ v8177)
  t135 = (v8183 * v8177)
  t136 = (v8194 >> 0x3c)
  t137 = (v8203 >> 0x20)
  t138 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t139 = zext<?>(v8219)
  t140 = zext<?>(v8227)
  t141 = (v8212 ^ v8190)
  t142 = (v8246 * v8177)
  t143 = (v8259 ^ v8257)
  t144 = (v8261 * v8257)
  t145 = (v8272 >> 0x3c)
  t146 = (v8281 >> 0x20)
  t147 = (v8283 >> (zext<64>(extract<7:0>(v8274)) & 0x3f))
  t148 = (v8290 ^ v8268)
  t149 = (v8297 * v8257)
  t150 = (v7877 * v8228)
  t151 = (v8336 - v8308)
  t152 = (v8304 ^ v8253)
  t153 = (v8357 ^ v8350)
  t154 = concat(0x0, ((v8364 == 1) ? 0x1 : 0x0))
  t155 = (v8385 ^ v8383)
  t156 = (v8387 * v8383)
  t157 = (v8398 >> 0x3c)
  t158 = (v8407 >> 0x20)
  t159 = (v8409 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t160 = (v8416 ^ v8394)
  t161 = (v8423 * v8383)
  t162 = (v8430 ^ v8253)
  t163 = (v8441 ^ v8434)
  t164 = concat(0x0, ((v8455 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8470)
  t166 = (v8484 ^ v8480)
  t167 = (v8486 * v8480)
  t168 = (v8497 >> 0x3c)
  t169 = (v8506 >> 0x20)
  t170 = (v8508 >> (zext<64>(extract<7:0>(v8499)) & 0x3f))
  t171 = (v8515 ^ v8493)
  t172 = (v8522 * v8480)
  t173 = concat(0x0, (((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, ((((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)) & 0x1))
  t175 = (v8529 ^ v8253)
  t176 = (v8554 ^ v8547)
  t177 = concat(0x0, ((v8568 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8583)
  t179 = (v8595 ^ v8593)
  t180 = (v8597 * v8593)
  t181 = (v8608 >> 0x3c)
  t182 = (v8617 >> 0x20)
  t183 = (v8619 >> (zext<64>(extract<7:0>(v8610)) & 0x3f))
  t184 = (v8626 ^ v8604)
  t185 = (v8639 * v8593)
  t186 = (v8646 ^ v8253)
  t187 = (v8346 + v8308)
  t188 = (v8650 - v8657)
  t189 = (v8673 + v8665)
  t190 = zext<?>(v8684)
  t191 = zext<?>(v8687)
  t192 = (v8675 * v8688)
  t193 = (v8706 + v8657)
  t194 = (v8920 - v8710)
  t195 = (v9139 - v8710)
  t196 = (v9141 - v8947)
  t197 = (v9168 + v9149)
  t198 = (v9443 + v8710)
  t199 = (v9466 - v9445)
  t200 = (v9445 + v2792)
  t201 = (v9476 + v9497)
  t202 = (v9591 - v8710)
  t203 = (v9598 - v8947)
  t204 = (v9614 - v9497)
  t205 = (v9630 + v9622)
  t206 = (v9704 - v9706)
  t207 = (v9695 + v9708)
  t208 = (v9716 * v8228)
  t209 = (v9730 | v9732)
  t210 = (v9752 + v9708)
  t211 = (v9754 - v9724)
  t212 = (v9762 * v9734)
  t213 = (v9770 + v9724)
  t214 = (v9801 + v9708)
  t215 = (v9830 - v9774)
  t216 = (v9846 + v9774)
  t217 = (v9708 + v3067)
  t218 = (v9858 - v9850)
  t219 = (v9876 + v9850)
  t220 = (v9702 - v9880)
  t221 = (v9880 + v9706)
  t222 = (v9904 + v9896)
  t223 = (v9937 & v9939)
  t224 = (v9941 + v9941)
  t225 = (v9939 + v9956)
  t226 = (v9958 - v9948)
  t227 = (v9960 & v9970)
  t228 = (v9979 >> 0x2a)
  t229 = (v9939 >> 0x29)
  t230 = zext<?>(v9995)
  t231 = zext<?>(v10011)
  t232 = (v9962 & v9970)
  t233 = zext<?>(v10035)
  t234 = zext<?>(v10044)
  t235 = (v10045 << 0x2a)
  t236 = (v10053 | v10020)
  t237 = concat(extract<63:8>(v9948), ((v8169 == 0) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v9948), (((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v9948), ((((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)) | ((v8003 == 0) ? 0x1 : 0x0)))
  t240 = zext<?>(v10102)
  t241 = (v10112 - v10060)
  t242 = (v10137 | v9728)
  t243 = (v10144 | v10128)
  t244 = (v10185 * v10114)
  t245 = (v10202 - v10060)
  t246 = (v10223 - v10198)
  t247 = (v10198 + v10060)
  t248 = (v10198 + v10235)
  t249 = (v10251 - v10241)
  t250 = (v10114 - v10241)
  t251 = (v10235 + v10239)
  t252 = (v10253 - v10060)
  t253 = (v10261 - v10285)
  t254 = (v10269 + v10285)
  t255 = (v10361 * v10353)
  t256 = (v10367 - v10363)
  t257 = (v10369 + v10341)
  t258 = (v10353 - v10363)
  t259 = (v10363 + v5196)
  t260 = (v10385 - v10401)
  t261 = (v10393 + v10401)
  t262 = (v10413 + v10421)
  t263 = (v10444 - v4610)
  t264 = (v10454 + v10446)
  t265 = (v10456 * v10466)
  t266 = (v10484 + v4640)
  t267 = zext<?>(v10547)
  t268 = concat(extract<63:8>(v10548), (((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v10548), ((((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)) & 0x1))
  t270 = zext<?>(v10583)
  t271 = zext<?>(v10586)
  t272 = zext<?>(v10589)
  t273 = concat(extract<63:8>(v10584), ((v8169 == 0) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v10584), (((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)))
  t275 = concat(extract<63:8>(v10584), ((((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)) | ((v8074 == 0) ? 0x1 : 0x0)))
  t276 = zext<?>(v10613)
  t277 = concat(extract<63:8>(v10584), 0x0)
  t278 = zext<?>(v10635)
  t279 = zext<?>(v10661)
  t280 = (v10676 * v10531)
  t281 = extract<127:64>((zext<?>(v10676) * 0xa25129b6c69f253a))
  t282 = (v10687 + v4724)
  t283 = ((v10692 + v4745) + zext<?>(v10702))
  t284 = zext<?>(v10826)
  t285 = zext<?>(v10834)
  t286 = zext<?>(v10839)
  t287 = (v10848 - v10815)
  t288 = (v10850 * v10178)
  t289 = (v10815 + v10869)
  t290 = zext<?>(v10903)
  t291 = zext<?>(v10911)
  t292 = (v10921 >> 0x1f)
  t293 = zext<?>(v10948)
  t294 = zext<?>(v10951)
  t295 = concat(0x0, (((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0))
  t296 = concat(0x0, (((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v10993)
  t298 = zext<?>(v11004)
  t299 = zext<?>(v11012)
  t300 = zext<?>(v11021)
  t301 = zext<?>(v11030)
  t302 = (v11022 << 0x1f)
  t303 = (v10912 | v11038)
  t304 = (v11059 >> 0x3e)
  t305 = concat(0x0, (0x1 | extract<7:0>(v11061)))
  t306 = concat(0x3b5dac, (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v11087)
  t308 = concat(extract<63:8>(v11088), ((v11101 == 1) ? 0x1 : 0x0))
  t309 = concat(0x0, ((((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0) & ((v11101 == 1) ? 0x1 : 0x0)))
  t310 = concat(0x0, (((((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0) & ((v11101 == 1) ? 0x1 : 0x0)) | (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0)))
  t311 = concat(extract<63:8>(v11088), (((~(v11121) & ~(v11125)) == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v11129)
  t313 = zext<?>(v11138)
  t314 = concat(extract<63:8>(v11139), ((v11152 == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (0x1 + extract<7:0>(v11061)))
  t316 = concat(0x0, ((0x1 + extract<7:0>(v11061)) + (((((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0) & ((v11101 == 1) ? 0x1 : 0x0)) | (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0))))
  t317 = concat(0x0, ((((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0) & ((v11152 == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, (((((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0) & ((v11152 == 1) ? 0x1 : 0x0)) | (((~(v11121) & ~(v11125)) == 1) ? 0x1 : 0x0)))
  t319 = concat(0x0, ((((((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0) & ((v11152 == 1) ? 0x1 : 0x0)) | (((~(v11121) & ~(v11125)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v11061))))
  t320 = concat(0x0, (((0x1 + extract<7:0>(v11061)) + (((((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0) & ((v11101 == 1) ? 0x1 : 0x0)) | (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0))) - ((((((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0) & ((v11152 == 1) ? 0x1 : 0x0)) | (((~(v11121) & ~(v11125)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v11061)))))
  t321 = (v11045 & v11202)
  t322 = zext<?>(v11212)
  t323 = (v11213 << 0x3e)
  t324 = (v11204 - v10884)
  t325 = (v11222 + v11215)
  t326 = (v11248 - v10884)
  t327 = (v11255 - v11240)
  t328 = (v11271 + v11263)
  t329 = (v10884 + v11240)
  t330 = (v11240 + v10869)
  t331 = (v11297 - v11289)
  t332 = (v11281 + v11309)
  t333 = (v11299 - v11309)
  t334 = (v11358 * v9734)
  t335 = (v11378 - v11370)
  t336 = (v11392 - v11370)
  t337 = (v11370 + v11388)
  t338 = (v11394 - v11388)
  t339 = (v11388 + v11366)
  t340 = (v11402 + v11426)
  t341 = (v11418 + v11426)
  t342 = -(v11438)
  t343 = (v11468 + v11466)
  t344 = (v11470 + v6239)
  t345 = (v11486 * v11478)
  t346 = (v11492 - v11488)
  t347 = (v11494 + v11466)
  t348 = (v11478 - v11488)
  t349 = (v11514 - v11510)
  t350 = (v11536 + v11488)
  t351 = (v11544 + v11510)
  t352 = (v11552 + v11530)
  t353 = (v11568 * v11570)
  t354 = (v11572 + v10060)
  t355 = (v10824 - v11586)
  t356 = (v11601 + v11593)
  t357 = (v11603 * v11570)
  t358 = (v11617 + v11611)
  t359 = (v11633 | v8359)
  t360 = (v11648 - v11646)
  t361 = concat(extract<63:8>(v11611), 0x0)
  t362 = (v11635 | v8563)
  t363 = concat(extract<63:8>(v11625), ((v11672 == 0) ? 0x1 : 0x0))
  t364 = concat(extract<63:8>(v11625), (((v11672 == 0) ? 0x1 : 0x0) & 0x5c))
  t365 = zext<?>(v11843)
  t366 = zext<?>(v11848)
  t367 = (v11849 | v11238)
  t368 = (v11856 * v11650)
  t369 = (v11869 - v11646)
  t370 = (v11876 - v11863)
  t371 = (v11892 + v11884)
  t372 = (v11904 + v11863)
  t373 = (v11916 + v11908)
  t374 = -(v11908)
  t375 = (v12033 * v11846)
  t376 = (v12039 * v11846)
  t377 = (v12045 + v12041)
  t378 = (v12041 - v12055)
  t379 = (v12067 + v12059)
  t380 = (v12069 * v8688)
  t381 = (v12059 - v12077)
  t382 = (v12089 + v12081)
  t383 = (v12081 - v12099)
  t384 = (v12111 + v12103)
  t385 = (v12133 + v12125)
  t386 = (v12125 - v12143)
  t387 = (v12155 + v12147)
  t388 = (v12035 + v3002)
  t389 = (v12169 + v12055)
  t390 = (v12177 + v12077)
  t391 = (v12185 + v12099)
  t392 = (v12201 + v12143)
  t393 = (v12225 + v12217)
  t394 = (v12227 + v11676)
  t395 = zext<?>(v12297)
  t396 = extract<63:56>(v2048)
  t397 = extract<55:48>(v2048)
  t398 = extract<47:40>(v2048)
  t399 = extract<39:32>(v2048)
  t400 = extract<31:24>(v2048)
  t401 = extract<23:16>(v2048)
  t402 = extract<15:8>(v2048)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2054)
  t411 = extract<55:48>(v2054)
  t412 = extract<47:40>(v2054)
  t413 = extract<39:32>(v2054)
  t414 = extract<31:24>(v2054)
  t415 = extract<23:16>(v2054)
  t416 = extract<15:8>(v2054)
  t417 = extract<63:56>(v2058)
  t418 = extract<55:48>(v2058)
  t419 = extract<47:40>(v2058)
  t420 = extract<39:32>(v2058)
  t421 = extract<31:24>(v2058)
  t422 = extract<23:16>(v2058)
  t423 = extract<15:8>(v2058)
  t424 = extract<63:56>(v2056)
  t425 = extract<55:48>(v2056)
  t426 = extract<47:40>(v2056)
  t427 = extract<39:32>(v2056)
  t428 = extract<31:24>(v2056)
  t429 = extract<23:16>(v2056)
  t430 = extract<15:8>(v2056)
  t431 = extract<63:56>(v2051)
  t432 = extract<55:48>(v2051)
  t433 = extract<47:40>(v2051)
  t434 = extract<39:32>(v2051)
  t435 = extract<31:24>(v2051)
  t436 = extract<23:16>(v2051)
  t437 = extract<15:8>(v2051)
  t438 = extract<63:56>(v2053)
  t439 = extract<55:48>(v2053)
  t440 = extract<47:40>(v2053)
  t441 = extract<39:32>(v2053)
  t442 = extract<31:24>(v2053)
  t443 = extract<23:16>(v2053)
  t444 = extract<15:8>(v2053)
  t445 = extract<63:56>(v2055)
  t446 = extract<55:48>(v2055)
  t447 = extract<47:40>(v2055)
  t448 = extract<39:32>(v2055)
  t449 = extract<31:24>(v2055)
  t450 = extract<23:16>(v2055)
  t451 = extract<15:8>(v2055)
  t452 = extract<63:56>(v2057)
  t453 = extract<55:48>(v2057)
  t454 = extract<47:40>(v2057)
  t455 = extract<39:32>(v2057)
  t456 = extract<31:24>(v2057)
  t457 = extract<23:16>(v2057)
  t458 = extract<15:8>(v2057)
  t459 = extract<63:56>(v2403)
  t460 = extract<55:48>(v2403)
  t461 = extract<47:40>(v2403)
  t462 = extract<39:32>(v2403)
  t463 = extract<31:24>(v2403)
  t464 = extract<23:16>(v2403)
  t465 = extract<15:8>(v2403)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2049)
  t474 = extract<55:48>(v2049)
  t475 = extract<47:40>(v2049)
  t476 = extract<39:32>(v2049)
  t477 = extract<31:24>(v2049)
  t478 = extract<23:16>(v2049)
  t479 = extract<15:8>(v2049)
  t480 = extract<63:56>(v2805)
  t481 = extract<55:48>(v2805)
  t482 = extract<47:40>(v2805)
  t483 = extract<39:32>(v2805)
  t484 = extract<31:24>(v2805)
  t485 = extract<23:16>(v2805)
  t486 = extract<15:8>(v2805)
  t487 = extract<63:56>(v2818)
  t488 = extract<55:48>(v2818)
  t489 = extract<47:40>(v2818)
  t490 = extract<39:32>(v2818)
  t491 = extract<31:24>(v2818)
  t492 = extract<23:16>(v2818)
  t493 = extract<15:8>(v2818)
  t494 = extract<63:56>(v2930)
  t495 = extract<55:48>(v2930)
  t496 = extract<47:40>(v2930)
  t497 = extract<39:32>(v2930)
  t498 = extract<31:24>(v2930)
  t499 = extract<23:16>(v2930)
  t500 = extract<15:8>(v2930)
  t501 = extract<63:56>(v2976)
  t502 = extract<55:48>(v2976)
  t503 = extract<47:40>(v2976)
  t504 = extract<39:32>(v2976)
  t505 = extract<31:24>(v2976)
  t506 = extract<23:16>(v2976)
  t507 = extract<15:8>(v2976)
  t508 = extract<63:56>(v3041)
  t509 = extract<55:48>(v3041)
  t510 = extract<47:40>(v3041)
  t511 = extract<39:32>(v3041)
  t512 = extract<31:24>(v3041)
  t513 = extract<23:16>(v3041)
  t514 = extract<15:8>(v3041)
  t515 = extract<63:56>(v3067)
  t516 = extract<55:48>(v3067)
  t517 = extract<47:40>(v3067)
  t518 = extract<39:32>(v3067)
  t519 = extract<31:24>(v3067)
  t520 = extract<23:16>(v3067)
  t521 = extract<15:8>(v3067)
  t522 = extract<63:56>(v3080)
  t523 = extract<55:48>(v3080)
  t524 = extract<47:40>(v3080)
  t525 = extract<39:32>(v3080)
  t526 = extract<31:24>(v3080)
  t527 = extract<23:16>(v3080)
  t528 = extract<15:8>(v3080)
  t529 = extract<63:56>(v3093)
  t530 = extract<55:48>(v3093)
  t531 = extract<47:40>(v3093)
  t532 = extract<39:32>(v3093)
  t533 = extract<31:24>(v3093)
  t534 = extract<23:16>(v3093)
  t535 = extract<15:8>(v3093)
  t536 = extract<63:56>(v3106)
  t537 = extract<55:48>(v3106)
  t538 = extract<47:40>(v3106)
  t539 = extract<39:32>(v3106)
  t540 = extract<31:24>(v3106)
  t541 = extract<23:16>(v3106)
  t542 = extract<15:8>(v3106)
  t543 = extract<63:56>(v3119)
  t544 = extract<55:48>(v3119)
  t545 = extract<47:40>(v3119)
  t546 = extract<39:32>(v3119)
  t547 = extract<31:24>(v3119)
  t548 = extract<23:16>(v3119)
  t549 = extract<15:8>(v3119)
  t550 = extract<31:0>(v3799)
  t551 = (v3810 - 0x33e328c7)
  t552 = (v3813 + 0xffffd60d)
  t553 = (v3881 - v3857)
  t554 = (extract<31:0>(v3841) + zext<?>(v3890))
  t555 = (v3896 + 0xffffffff)
  t556 = (v3938 - v3881)
  t557 = (v3913 + zext<?>(v3947))
  t558 = (v3955 >> 0x15)
  t559 = (v3964 & 0x1)
  t560 = (v3803 - v3792)
  t561 = (extract<31:0>(v3980) + zext<?>(v3989))
  t562 = (v3995 >> 0x15)
  t563 = (v4018 & 0x1)
  t564 = ((extract<7:0>(v4026) & (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972))))) ^ (((v4312 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4026) & extract<7:0>(v3972)) ^ extract<7:0>(v3972)))))
  t565 = zext<?>(v4339)
  t566 = (v3822 * v4340)
  t567 = extract<31:0>((v4344 + v3781))
  t568 = (v4348 + 0x29f3)
  t569 = extract<15:8>(v4351)
  t570 = extract<15:0>(v4351)
  t571 = extract<31:0>((0x4 + v3799))
  t572 = (v4410 * v4340)
  t573 = (extract<31:0>(v3799) >> 0xe)
  t574 = (v4418 + 0x3ffd)
  t575 = (v4426 * v4340)
  t576 = (v4413 + 0x3ffe)
  t577 = (v4472 & 0x3fff)
  t578 = (extract<15:0>(v4481) - 0x2)
  t579 = (extract<31:0>(v4504) + v4435)
  t580 = (v4506 << 0xe)
  t581 = extract<31:0>((v4516 + v4482))
  t582 = (v4523 + 0xffffc000)
  t583 = extract<15:8>(v4526)
  t584 = extract<15:0>(v4526)
  t585 = extract<63:56>(v5030)
  t586 = extract<55:48>(v5030)
  t587 = extract<47:40>(v5030)
  t588 = extract<39:32>(v5030)
  t589 = extract<31:24>(v5030)
  t590 = extract<23:16>(v5030)
  t591 = extract<15:8>(v5030)
  t592 = extract<63:56>(v5071)
  t593 = extract<55:48>(v5071)
  t594 = extract<47:40>(v5071)
  t595 = extract<39:32>(v5071)
  t596 = extract<31:24>(v5071)
  t597 = extract<23:16>(v5071)
  t598 = extract<15:8>(v5071)
  t599 = extract<63:56>(v5448)
  t600 = extract<55:48>(v5448)
  t601 = extract<47:40>(v5448)
  t602 = extract<39:32>(v5448)
  t603 = extract<31:24>(v5448)
  t604 = extract<23:16>(v5448)
  t605 = extract<15:8>(v5448)
  t606 = (v8147 - v8154)
  t607 = (extract<31:0>(v8171) & extract<31:0>(v8094))
  t608 = (v8219 | 0x1)
  t609 = extract<63:56>(v8228)
  t610 = extract<55:48>(v8228)
  t611 = extract<47:40>(v8228)
  t612 = extract<39:32>(v8228)
  t613 = extract<31:24>(v8227)
  t614 = extract<23:16>(v8227)
  t615 = extract<15:8>(v8227)
  t616 = extract<63:56>(v8359)
  t617 = extract<55:48>(v8359)
  t618 = extract<47:40>(v8359)
  t619 = extract<39:32>(v8359)
  t620 = extract<31:24>(v8359)
  t621 = extract<23:16>(v8359)
  t622 = extract<15:8>(v8359)
  t623 = ((v8364 == 1) ? 0x1 : 0x0)
  t624 = extract<63:56>(v8450)
  t625 = extract<55:48>(v8450)
  t626 = extract<47:40>(v8450)
  t627 = extract<39:32>(v8450)
  t628 = extract<31:24>(v8450)
  t629 = extract<23:16>(v8450)
  t630 = extract<15:8>(v8450)
  t631 = extract<31:0>(v8468)
  t632 = ((v8455 == 1) ? 0x1 : 0x0)
  t633 = extract<63:56>(v8563)
  t634 = extract<55:48>(v8563)
  t635 = extract<47:40>(v8563)
  t636 = extract<39:32>(v8563)
  t637 = extract<31:24>(v8563)
  t638 = extract<23:16>(v8563)
  t639 = extract<15:8>(v8563)
  t640 = extract<31:0>(v8581)
  t641 = ((v8568 == 1) ? 0x1 : 0x0)
  t642 = ((((v8364 == 1) ? 0x1 : 0x0) & ((v8455 == 1) ? 0x1 : 0x0)) & 0x1)
  t643 = zext<?>(v8683)
  t644 = (v8684 & v8583)
  t645 = extract<63:56>(v8688)
  t646 = extract<55:48>(v8688)
  t647 = extract<47:40>(v8688)
  t648 = extract<39:32>(v8688)
  t649 = extract<31:24>(v8687)
  t650 = extract<23:16>(v8687)
  t651 = extract<15:8>(v8687)
  t652 = extract<63:56>(v8947)
  t653 = extract<55:48>(v8947)
  t654 = extract<47:40>(v8947)
  t655 = extract<39:32>(v8947)
  t656 = extract<31:24>(v8947)
  t657 = extract<23:16>(v8947)
  t658 = extract<15:8>(v8947)
  t659 = extract<63:56>(v9653)
  t660 = extract<55:48>(v9653)
  t661 = extract<47:40>(v9653)
  t662 = extract<39:32>(v9653)
  t663 = extract<31:24>(v9653)
  t664 = extract<23:16>(v9653)
  t665 = extract<15:8>(v9653)
  t666 = extract<63:56>(v9734)
  t667 = extract<55:48>(v9734)
  t668 = extract<47:40>(v9734)
  t669 = extract<39:32>(v9734)
  t670 = extract<31:24>(v9734)
  t671 = extract<23:16>(v9734)
  t672 = extract<15:8>(v9734)
  t673 = extract<63:56>(v9918)
  t674 = extract<55:48>(v9918)
  t675 = extract<47:40>(v9918)
  t676 = extract<39:32>(v9918)
  t677 = extract<31:24>(v9918)
  t678 = extract<23:16>(v9918)
  t679 = extract<15:8>(v9918)
  t680 = (extract<31:0>(v9988) & 0x42341)
  t681 = (v9972 - v9956)
  t682 = (extract<31:0>(v9981) + zext<?>(v10005))
  t683 = (v9972 - v10020)
  t684 = (v10011 - (v9995 + zext<?>(v10029)))
  t685 = (v10035 + 0x211a0)
  t686 = ((((v8169 == 0) ? 0x1 : 0x0) | ((v8074 == 0) ? 0x1 : 0x0)) | ((v8003 == 0) ? 0x1 : 0x0))
  t687 = zext<?>(v10101)
  t688 = extract<63:56>(v10178)
  t689 = extract<55:48>(v10178)
  t690 = extract<47:40>(v10178)
  t691 = extract<39:32>(v10178)
  t692 = extract<31:24>(v10178)
  t693 = extract<23:16>(v10178)
  t694 = extract<15:8>(v10178)
  t695 = extract<63:56>(v10204)
  t696 = extract<55:48>(v10204)
  t697 = extract<47:40>(v10204)
  t698 = extract<39:32>(v10204)
  t699 = extract<31:24>(v10204)
  t700 = extract<23:16>(v10204)
  t701 = extract<15:8>(v10204)
  t702 = extract<63:56>(v10322)
  t703 = extract<55:48>(v10322)
  t704 = extract<47:40>(v10322)
  t705 = extract<39:32>(v10322)
  t706 = extract<31:24>(v10322)
  t707 = extract<23:16>(v10322)
  t708 = extract<15:8>(v10322)
  t709 = extract<63:56>(v10425)
  t710 = extract<55:48>(v10425)
  t711 = extract<47:40>(v10425)
  t712 = extract<39:32>(v10425)
  t713 = extract<31:24>(v10425)
  t714 = extract<23:16>(v10425)
  t715 = extract<15:8>(v10425)
  t716 = extract<63:56>(v10466)
  t717 = extract<55:48>(v10466)
  t718 = extract<47:40>(v10466)
  t719 = extract<39:32>(v10466)
  t720 = extract<31:24>(v10466)
  t721 = extract<23:16>(v10466)
  t722 = extract<15:8>(v10466)
  t723 = extract<63:56>(v10488)
  t724 = extract<55:48>(v10488)
  t725 = extract<47:40>(v10488)
  t726 = extract<39:32>(v10488)
  t727 = extract<31:24>(v10488)
  t728 = extract<23:16>(v10488)
  t729 = extract<15:8>(v10488)
  t730 = ((((v8568 == 1) ? 0x1 : 0x0) & ((v8364 == 1) ? 0x1 : 0x0)) & 0x1)
  t731 = zext<?>(v10582)
  t732 = (v10586 & v10583)
  t733 = extract<31:0>(v10606)
  t734 = ((((v8169 == 0) ? 0x1 : 0x0) | ((v8003 == 0) ? 0x1 : 0x0)) | ((v8074 == 0) ? 0x1 : 0x0))
  t735 = zext<?>(v10634)
  t736 = (0x1 | v10589)
  t737 = extract<63:56>(v10700)
  t738 = extract<55:48>(v10700)
  t739 = extract<47:40>(v10700)
  t740 = extract<39:32>(v10700)
  t741 = extract<31:24>(v10700)
  t742 = extract<23:16>(v10700)
  t743 = extract<15:8>(v10700)
  t744 = extract<63:56>(v10719)
  t745 = extract<55:48>(v10719)
  t746 = extract<47:40>(v10719)
  t747 = extract<39:32>(v10719)
  t748 = extract<31:24>(v10719)
  t749 = extract<23:16>(v10719)
  t750 = extract<15:8>(v10719)
  t751 = (0x3960dac6 | extract<31:0>(v10824))
  t752 = extract<31:0>((v10755 + v10824))
  t753 = (v10834 - v10826)
  t754 = extract<63:56>(v10850)
  t755 = extract<55:48>(v10850)
  t756 = extract<47:40>(v10850)
  t757 = extract<39:32>(v10850)
  t758 = extract<31:24>(v10850)
  t759 = extract<23:16>(v10850)
  t760 = extract<15:8>(v10850)
  t761 = extract<63:56>(v10869)
  t762 = extract<55:48>(v10869)
  t763 = extract<47:40>(v10869)
  t764 = extract<39:32>(v10869)
  t765 = extract<31:24>(v10869)
  t766 = extract<23:16>(v10869)
  t767 = extract<15:8>(v10869)
  t768 = (v10834 & 0x7fffffff)
  t769 = (v10839 & 0x7fffffff)
  t770 = extract<31:0>((v10932 + v10923))
  t771 = (0xbb5dac92 | extract<31:0>(v10923))
  t772 = (0x3960dac6 - v10903)
  t773 = (v10911 - v10903)
  t774 = (v10948 + extract<31:0>(v10974))
  t775 = (v10993 & 0x7fffffff)
  t776 = (v10993 - v10951)
  t777 = (v11012 - extract<31:0>(v10991))
  t778 = (0x7fffffff & v11021)
  t779 = (0x3b5dac92 - v11004)
  t780 = (extract<31:0>(v10923) + extract<31:0>(v10974))
  t781 = (v11087 & 0x7fffffff)
  t782 = (v11030 - v11004)
  t783 = (v10951 + extract<31:0>(v10991))
  t784 = -(v11129)
  t785 = (v11138 & 0x7fffffff)
  t786 = (((0x1 + extract<7:0>(v11061)) + (((((~(v10968) & ~(v10972)) == 1) ? 0x1 : 0x0) & ((v11101 == 1) ? 0x1 : 0x0)) | (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0))) - ((((((~(v10985) & ~(v10989)) == 1) ? 0x1 : 0x0) & ((v11152 == 1) ? 0x1 : 0x0)) | (((~(v11121) & ~(v11125)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v11061))))
  t787 = zext<?>(v11211)
  t788 = extract<63:56>(v11335)
  t789 = extract<55:48>(v11335)
  t790 = extract<47:40>(v11335)
  t791 = extract<39:32>(v11335)
  t792 = extract<31:24>(v11335)
  t793 = extract<23:16>(v11335)
  t794 = extract<15:8>(v11335)
  t795 = extract<63:56>(v11676)
  t796 = extract<55:48>(v11676)
  t797 = extract<47:40>(v11676)
  t798 = extract<39:32>(v11676)
  t799 = extract<31:24>(v11676)
  t800 = extract<23:16>(v11676)
  t801 = extract<15:8>(v11676)
  t802 = extract<63:56>(v11689)
  t803 = extract<55:48>(v11689)
  t804 = extract<47:40>(v11689)
  t805 = extract<39:32>(v11689)
  t806 = extract<31:24>(v11689)
  t807 = extract<23:16>(v11689)
  t808 = extract<15:8>(v11689)
  t809 = extract<63:56>(v11702)
  t810 = extract<55:48>(v11702)
  t811 = extract<47:40>(v11702)
  t812 = extract<39:32>(v11702)
  t813 = extract<31:24>(v11702)
  t814 = extract<23:16>(v11702)
  t815 = extract<15:8>(v11702)
  t816 = extract<63:56>(v11715)
  t817 = extract<55:48>(v11715)
  t818 = extract<47:40>(v11715)
  t819 = extract<39:32>(v11715)
  t820 = extract<31:24>(v11715)
  t821 = extract<23:16>(v11715)
  t822 = extract<15:8>(v11715)
  t823 = extract<63:56>(v11728)
  t824 = extract<55:48>(v11728)
  t825 = extract<47:40>(v11728)
  t826 = extract<39:32>(v11728)
  t827 = extract<31:24>(v11728)
  t828 = extract<23:16>(v11728)
  t829 = extract<15:8>(v11728)
  t830 = extract<63:56>(v11741)
  t831 = extract<55:48>(v11741)
  t832 = extract<47:40>(v11741)
  t833 = extract<39:32>(v11741)
  t834 = extract<31:24>(v11741)
  t835 = extract<23:16>(v11741)
  t836 = extract<15:8>(v11741)
  t837 = extract<63:56>(v11754)
  t838 = extract<55:48>(v11754)
  t839 = extract<47:40>(v11754)
  t840 = extract<39:32>(v11754)
  t841 = extract<31:24>(v11754)
  t842 = extract<23:16>(v11754)
  t843 = extract<15:8>(v11754)
  t844 = extract<63:56>(v11767)
  t845 = extract<55:48>(v11767)
  t846 = extract<47:40>(v11767)
  t847 = extract<39:32>(v11767)
  t848 = extract<31:24>(v11767)
  t849 = extract<23:16>(v11767)
  t850 = extract<15:8>(v11767)
  t851 = extract<63:56>(v11458)
  t852 = extract<55:48>(v11458)
  t853 = extract<47:40>(v11458)
  t854 = extract<39:32>(v11458)
  t855 = extract<31:24>(v11458)
  t856 = extract<23:16>(v11458)
  t857 = extract<15:8>(v11458)
  t858 = extract<63:56>(v11560)
  t859 = extract<55:48>(v11560)
  t860 = extract<47:40>(v11560)
  t861 = extract<39:32>(v11560)
  t862 = extract<31:24>(v11560)
  t863 = extract<23:16>(v11560)
  t864 = extract<15:8>(v11560)
  t865 = extract<63:56>(v11576)
  t866 = extract<55:48>(v11576)
  t867 = extract<47:40>(v11576)
  t868 = extract<39:32>(v11576)
  t869 = extract<31:24>(v11576)
  t870 = extract<23:16>(v11576)
  t871 = extract<15:8>(v11576)
  t872 = extract<63:56>(v11625)
  t873 = extract<55:48>(v11625)
  t874 = extract<47:40>(v11625)
  t875 = extract<39:32>(v11625)
  t876 = extract<31:24>(v11625)
  t877 = extract<23:16>(v11625)
  t878 = extract<15:8>(v11625)
  t879 = (((v11672 == 0) ? 0x1 : 0x0) & 0x5c)
  t880 = zext<?>(v11842)
  t881 = (v11843 & v8227)
  t882 = extract<63:56>(v11938)
  t883 = extract<55:48>(v11938)
  t884 = extract<47:40>(v11938)
  t885 = extract<39:32>(v11938)
  t886 = extract<31:24>(v11938)
  t887 = extract<23:16>(v11938)
  t888 = extract<15:8>(v11938)
  t889 = concat(v11757, v11758, v11759, v11760, v11761, v11762, v11763, v11764, v11744, v11745, v11746, v11747, v11748, v11749, v11750, v11751)
  t890 = extract<7:0>(v12302)
  t891 = (0x2 * extract<7:0>(v12302))
  t892 = (0x3 * extract<7:0>(v12302))
  t893 = (0x4 * extract<7:0>(v12302))
  t894 = (0x5 * extract<7:0>(v12302))
  t895 = (0x6 * extract<7:0>(v12302))
  t896 = (0x7 * extract<7:0>(v12302))
  t897 = (0x8 * extract<7:0>(v12302))
  t898 = (0x9 * extract<7:0>(v12302))
  t899 = (0xa * extract<7:0>(v12302))
  t900 = (0xb * extract<7:0>(v12302))
  t901 = (0xc * extract<7:0>(v12302))
  t902 = (0xd * extract<7:0>(v12302))
  t903 = (0xe * extract<7:0>(v12302))
  t904 = (0xf * extract<7:0>(v12302))
  t905 = (0x10 * extract<7:0>(v12302))
  t906 = (0x11 * extract<7:0>(v12302))
  t907 = (0x12 * extract<7:0>(v12302))
  t908 = (0x13 * extract<7:0>(v12302))
  t909 = (0x14 * extract<7:0>(v12302))
  t910 = (0x15 * extract<7:0>(v12302))
  t911 = (0x16 * extract<7:0>(v12302))
  t912 = (0x17 * extract<7:0>(v12302))
  t913 = (0x18 * extract<7:0>(v12302))
  t914 = (0x19 * extract<7:0>(v12302))
  t915 = (0x1a * extract<7:0>(v12302))
  t916 = (0x1b * extract<7:0>(v12302))
  t917 = (0x1c * extract<7:0>(v12302))
  t918 = (0x1d * extract<7:0>(v12302))
  t919 = (0x1e * extract<7:0>(v12302))
  t920 = (0x1f * extract<7:0>(v12302))
  t921 = (0x20 * extract<7:0>(v12302))
  t922 = (0x21 * extract<7:0>(v12302))
  t923 = (0x22 * extract<7:0>(v12302))
  t924 = (0x23 * extract<7:0>(v12302))
  t925 = (0x24 * extract<7:0>(v12302))
  t926 = (0x25 * extract<7:0>(v12302))
  t927 = (0x26 * extract<7:0>(v12302))
  t928 = (0x27 * extract<7:0>(v12302))
  t929 = (0x28 * extract<7:0>(v12302))
  t930 = (0x29 * extract<7:0>(v12302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14142ff6c: mov rax, qword ptr [r12]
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

    // 0x14142dd40: imul rsi, rbx
    rsi = v5059;

    // 0x14142dd44: add rsi, qword ptr [rbp - 0x50]
    rsi = t94;

    // 0x14142dd48: imul rcx, rbx
    rcx = v5020;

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
    rsi = t95;

    // 0x14142de41: add rdi, rsi
    rdi = t96;

    // 0x14142de55: imul rdi, rbx
    rdi = v5415;

    // 0x14142de59: add rsi, rdi
    rsi = t97;

    // 0x14142de5c: imul rcx, rbx
    rcx = v5386;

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

    // 0x14142e00e: imul rdx, rax
    rdx = v5997;

    // 0x14142e012: imul rsi, rax
    rsi = v5982;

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

    // 0x14142e23c: imul r9, rcx
    r9 = v6693;

    // 0x14142e25a: imul rdi, rcx
    rdi = v6409;

    // 0x14142e262: imul rsi, rcx
    rsi = v6614;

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

    // 0x14142e556: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7766;

    // 0x14142e58a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2818;

    // 0x14142e591: mov rsi, r12
    rsi = v7887;

    // 0x14142e594: xor rsi, rdx
    rsi = t98;

    // 0x14142e597: imul rsi, rdx
    rsi = t99;

    // 0x14142e59b: mov rcx, rsi
    rcx = v7898;

    // 0x14142e59e: shr rcx, 0x3c
    rcx = t100;

    // 0x14142e5a2: mov rax, rsi
    rax = v7898;

    // 0x14142e5a5: shr rax, 0x20
    rax = t101;

    // 0x14142e5a9: shr rax, cl
    rax = t102;

    // 0x14142e5ac: xor rax, rsi
    rax = t103;

    // 0x14142e5b9: mov rdi, r12
    rdi = v7887;

    // 0x14142e5bc: xor rdi, rsi
    rdi = t104;

    // 0x14142e5bf: imul rdi, rsi
    rdi = t105;

    // 0x14142e5c3: mov rcx, rdi
    rcx = v7945;

    // 0x14142e5c6: shr rcx, 0x3c
    rcx = t106;

    // 0x14142e5ca: mov r9, rdi
    r9 = v7945;

    // 0x14142e5cd: shr r9, 0x20
    r9 = t107;

    // 0x14142e5d1: shr r9, cl
    r9 = t108;

    // 0x14142e5d4: imul rax, rdx
    rax = t109;

    // 0x14142e5d8: xor r9, rdi
    r9 = t110;

    // 0x14142e5db: imul r9, rsi
    r9 = t111;

    // 0x14142e5df: xor r9, rax
    r9 = t112;

    // 0x14142e5ec: xor rsi, r9
    rsi = t113;

    // 0x14142e600: mov rdi, r12
    rdi = v7887;

    // 0x14142e603: xor rdi, rdx
    rdi = t114;

    // 0x14142e606: imul rdi, rdx
    rdi = t115;

    // 0x14142e60a: mov rcx, rdi
    rcx = v8020;

    // 0x14142e60d: shr rcx, 0x3c
    rcx = t116;

    // 0x14142e611: mov r9, rdi
    r9 = v8020;

    // 0x14142e614: shr r9, 0x20
    r9 = t117;

    // 0x14142e618: shr r9, cl
    r9 = t118;

    // 0x14142e61b: xor r9, rdi
    r9 = t119;

    // 0x14142e61e: imul r9, rdx
    r9 = t120;

    // 0x14142e622: xor r9, rax
    r9 = t121;

    // 0x14142e62f: xor rcx, r9
    rcx = t122;

    // 0x14142e638: or rcx, rsi
    rcx = t123;

    // 0x14142e63b: sete dl
    rdx = t124;

    // 0x14142e648: mov rdi, r12
    rdi = v7887;

    // 0x14142e64b: xor rdi, rsi
    rdi = t125;

    // 0x14142e64e: imul rdi, rsi
    rdi = t126;

    // 0x14142e652: mov rcx, rdi
    rcx = v8107;

    // 0x14142e655: shr rcx, 0x3c
    rcx = t127;

    // 0x14142e659: mov r9, rdi
    r9 = v8107;

    // 0x14142e65c: shr r9, 0x20
    r9 = t128;

    // 0x14142e660: shr r9, cl
    r9 = t129;

    // 0x14142e663: xor r9, rdi
    r9 = t130;

    // 0x14142e666: imul r9, rsi
    r9 = t131;

    // 0x14142e66a: xor r9, rax
    r9 = t132;

    // 0x14142e67d: sete r11b
    r11 = t133;

    // 0x14142e692: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3106;

    // 0x14142e699: mov rsi, rdi
    rsi = v8179;

    // 0x14142e69c: xor rsi, rax
    rsi = t134;

    // 0x14142e69f: imul rsi, rax
    rsi = t135;

    // 0x14142e6a3: mov rcx, rsi
    rcx = v8190;

    // 0x14142e6a6: shr rcx, 0x3c
    rcx = t136;

    // 0x14142e6aa: mov r10, rsi
    r10 = v8190;

    // 0x14142e6ad: shr r10, 0x20
    r10 = t137;

    // 0x14142e6b1: shr r10, cl
    r10 = t138;

    // 0x14142e6b4: and r11d, edx
    r11 = t139;

    // 0x14142e6b7: or r11d, dword ptr [rbp - 0x30]
    r11 = t140;

    // 0x14142e6c2: xor r10, rsi
    r10 = t141;

    // 0x14142e6c5: imul r10, rax
    r10 = t142;

    // 0x14142e6d3: mov rdx, rdi
    rdx = v8179;

    // 0x14142e6d6: xor rdx, rax
    rdx = t143;

    // 0x14142e6d9: imul rdx, rax
    rdx = t144;

    // 0x14142e6dd: mov rcx, rdx
    rcx = v8268;

    // 0x14142e6e0: shr rcx, 0x3c
    rcx = t145;

    // 0x14142e6e4: mov rsi, rdx
    rsi = v8268;

    // 0x14142e6e7: shr rsi, 0x20
    rsi = t146;

    // 0x14142e6eb: shr rsi, cl
    rsi = t147;

    // 0x14142e6ee: xor rsi, rdx
    rsi = t148;

    // 0x14142e6f1: imul rsi, rax
    rsi = t149;

    // 0x14142e6f5: imul r8, r11
    r8 = t150;

    // 0x14142e6f9: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14142e700: mov r9, qword ptr [rbp - 0x28]
    r9 = v2894;

    // 0x14142e718: sub r11, r8
    r11 = t151;

    // 0x14142e71b: imul r11, rax
    r11 = v8338;

    // 0x14142e71f: xor rsi, r10
    rsi = t152;

    // 0x14142e72c: xor rax, rsi
    rax = t153;

    // 0x14142e736: sete bl
    rbx = t154;

    // 0x14142e746: mov rdx, rdi
    rdx = v8179;

    // 0x14142e749: xor rdx, rax
    rdx = t155;

    // 0x14142e74c: imul rdx, rax
    rdx = t156;

    // 0x14142e750: mov rcx, rdx
    rcx = v8394;

    // 0x14142e753: shr rcx, 0x3c
    rcx = t157;

    // 0x14142e757: mov rsi, rdx
    rsi = v8394;

    // 0x14142e75a: shr rsi, 0x20
    rsi = t158;

    // 0x14142e75e: shr rsi, cl
    rsi = t159;

    // 0x14142e761: xor rsi, rdx
    rsi = t160;

    // 0x14142e764: imul rsi, rax
    rsi = t161;

    // 0x14142e768: xor rsi, r10
    rsi = t162;

    // 0x14142e777: xor rax, rsi
    rax = t163;

    // 0x14142e781: sete cl
    rcx = t164;

    // 0x14142e784: mov r12d, ecx
    r12 = t165;

    // 0x14142e797: mov rdx, rdi
    rdx = v8179;

    // 0x14142e79a: mov rsi, rdi
    rsi = v8179;

    // 0x14142e79d: xor rsi, rax
    rsi = t166;

    // 0x14142e7a0: imul rsi, rax
    rsi = t167;

    // 0x14142e7a4: mov rcx, rsi
    rcx = v8493;

    // 0x14142e7a7: shr rcx, 0x3c
    rcx = t168;

    // 0x14142e7ab: mov rdi, rsi
    rdi = v8493;

    // 0x14142e7ae: shr rdi, 0x20
    rdi = t169;

    // 0x14142e7b2: shr rdi, cl
    rdi = t170;

    // 0x14142e7b5: xor rdi, rsi
    rdi = t171;

    // 0x14142e7b8: imul rdi, rax
    rdi = t172;

    // 0x14142e7bc: and bl, r12b
    rbx = t173;

    // 0x14142e7bf: and bl, r9b
    rbx = t174;

    // 0x14142e7c2: xor rdi, r10
    rdi = t175;

    // 0x14142e7d1: xor rax, rdi
    rax = t176;

    // 0x14142e7db: sete cl
    rcx = t177;

    // 0x14142e7de: mov r15d, ecx
    r15 = t178;

    // 0x14142e7f1: mov rdi, rdx
    rdi = v8482;

    // 0x14142e7f4: xor rdi, rsi
    rdi = t179;

    // 0x14142e7f7: imul rdi, rsi
    rdi = t180;

    // 0x14142e7fb: mov rcx, rdi
    rcx = v8604;

    // 0x14142e7fe: shr rcx, 0x3c
    rcx = t181;

    // 0x14142e802: mov r9, rdi
    r9 = v8604;

    // 0x14142e805: shr r9, 0x20
    r9 = t182;

    // 0x14142e809: shr r9, cl
    r9 = t183;

    // 0x14142e80c: mov rax, qword ptr [rbp - 0x88]
    rax = v6178;

    // 0x14142e813: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6695;

    // 0x14142e81b: xor r9, rdi
    r9 = t184;

    // 0x14142e81e: imul r9, rsi
    r9 = t185;

    // 0x14142e822: xor r9, r10
    r9 = t186;

    // 0x14142e825: add r11, r8
    r11 = t187;

    // 0x14142e828: sub r9, r11
    r9 = t188;

    // 0x14142e835: add r12, r9
    r12 = t189;

    // 0x14142e838: movzx eax, bl
    rax = t190;

    // 0x14142e83b: and eax, r15d
    rax = t191;

    // 0x14142e845: imul r12, rax
    r12 = t192;

    // 0x14142e849: add r12, r11
    r12 = t193;

    // 0x14142e856: mov rax, rcx
    rax = v8637;

    // 0x14142e859: mov r9, rcx
    r9 = v8637;

    // 0x14142e863: mov rcx, r9
    rcx = v8731;

    // 0x14142e86a: mov rdi, r9
    rdi = v8731;

    // 0x14142e87e: mov rbx, rax
    rbx = v8720;

    // 0x14142e881: mov rsi, rax
    rsi = v8720;

    // 0x14142e88b: mov rcx, rbx
    rcx = v8773;

    // 0x14142e892: mov r10, rbx
    r10 = v8773;

    // 0x14142e8c4: mov r8, rax
    r8 = v8720;

    // 0x14142e8ce: mov rcx, r8
    rcx = v8851;

    // 0x14142e8d5: mov r11, r8
    r11 = v8851;

    // 0x14142e8f9: mov r15, r14
    r15 = v8312;

    // 0x14142e8fc: mov rax, qword ptr [rbp - 0x18]
    rax = v5920;

    // 0x14142e90c: sub rdi, r12
    rdi = t194;

    // 0x14142e919: imul rdi, rdx
    rdi = v8922;

    // 0x14142e91d: mov r8, rdi
    r8 = v8943;

    // 0x14142e937: mov r9, rsi
    r9 = v8764;

    // 0x14142e941: mov rcx, r9
    rcx = v8980;

    // 0x14142e948: mov r11, r9
    r11 = v8980;

    // 0x14142e978: mov rdx, rax
    rdx = v9050;

    // 0x14142e989: mov r9, rsi
    r9 = v8764;

    // 0x14142e993: mov rcx, r9
    rcx = v9081;

    // 0x14142e99a: mov rax, r9
    rax = v9081;

    // 0x14142e9b5: mov rcx, rax
    rcx = v9121;

    // 0x14142e9b8: sub rcx, r12
    rcx = t195;

    // 0x14142e9bb: sub rcx, r8
    rcx = t196;

    // 0x14142e9cf: add r10, rcx
    r10 = t197;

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
    rdi = t198;

    // 0x14142eac7: mov r8, r15
    r8 = v8909;

    // 0x14142eacd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4983;

    // 0x14142eade: sub r9, rdi
    r9 = t199;

    // 0x14142eae1: add rdi, qword ptr [rbp - 0x130]
    rdi = t200;

    // 0x14142eaf0: imul r9, rax
    r9 = v9468;

    // 0x14142eaf4: add rdi, r9
    rdi = t201;

    // 0x14142eafc: mov rax, qword ptr [rbp - 0x80]
    rax = v6390;

    // 0x14142eb00: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6748;

    // 0x14142eb23: mov rcx, r13
    rcx = v9551;

    // 0x14142eb2a: mov r15, r13
    r15 = v9551;

    // 0x14142eb3e: sub r15, r12
    r15 = t202;

    // 0x14142eb41: sub r15, qword ptr [rbp - 0xb8]
    r15 = t203;

    // 0x14142eb48: sub r15, r10
    r15 = v9606;

    // 0x14142eb4b: sub r15, r9
    r15 = t204;

    // 0x14142eb58: add rax, r15
    rax = t205;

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
    rdi = t206;

    // 0x14142eb9e: add r8, rdi
    r8 = t207;

    // 0x14142eba1: imul r8, qword ptr [rbp - 0xa0]
    r8 = t208;

    // 0x14142eba9: mov r14, qword ptr [rbp - 0x118]
    r14 = v8688;

    // 0x14142ebb0: mov rcx, r14
    rcx = v9728;

    // 0x14142ebb3: mov r15, qword ptr [rbp - 0x110]
    r15 = v8318;

    // 0x14142ebba: or rcx, r15
    rcx = t209;

    // 0x14142ebc1: mov r9, qword ptr [rbp - 0x60]
    r9 = v3080;

    // 0x14142ebc5: add r9, rdi
    r9 = t210;

    // 0x14142ebc8: sub r9, r8
    r9 = t211;

    // 0x14142ebcb: imul r9, rcx
    r9 = t212;

    // 0x14142ebcf: add r9, r8
    r9 = t213;

    // 0x14142ebdb: mov r8, rax
    r8 = v9691;

    // 0x14142ebe1: mov rax, qword ptr [rbp - 0x38]
    rax = v9050;

    // 0x14142ebe5: mov r11, qword ptr [rbp - 0x88]
    r11 = v8930;

    // 0x14142ebec: or rax, r11
    rax = v9810;

    // 0x14142ebf3: add r8, rdi
    r8 = t214;

    // 0x14142ebf6: sub r8, r9
    r8 = t215;

    // 0x14142ebf9: imul r8, rax
    r8 = v9838;

    // 0x14142ebfd: add r8, r9
    r8 = t216;

    // 0x14142ec00: add rdi, qword ptr [rbp - 0x128]
    rdi = t217;

    // 0x14142ec07: sub rdi, r8
    rdi = t218;

    // 0x14142ec0a: mov r9, qword ptr [rbp - 0x30]
    r9 = v9484;

    // 0x14142ec0e: imul rdi, r9
    rdi = v9866;

    // 0x14142ec12: add rdi, r8
    rdi = t219;

    // 0x14142ec15: sub rsi, rdi
    rsi = t220;

    // 0x14142ec18: add rdi, rdx
    rdi = t221;

    // 0x14142ec25: add rcx, rdi
    rcx = t222;

    // 0x14142ec2c: add rcx, rsi
    rcx = v9906;

    // 0x14142ec40: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2976;

    // 0x14142ec47: and rcx, rdx
    rcx = t223;

    // 0x14142ec4a: add rcx, rcx
    rcx = t224;

    // 0x14142ec57: lea rdi, [rdx + rsi]
    rdi = t225;

    // 0x14142ec5b: mov r8, rdi
    r8 = v9958;

    // 0x14142ec5e: sub rdi, rcx
    rdi = t226;

    // 0x14142ec6b: and r8, rax
    r8 = t227;

    // 0x14142ec6e: mov r13, rdx
    r13 = v9939;

    // 0x14142ec71: shr r13, 0x2a
    r13 = t228;

    // 0x14142ec75: shr rdx, 0x29
    rdx = t229;

    // 0x14142ec79: and edx, 0x42341
    rdx = t230;

    // 0x14142ec82: adc r13d, 0
    r13 = t231;

    // 0x14142ec86: and rdi, rax
    rdi = t232;

    // 0x14142ec8c: sbb r13d, edx
    r13 = t233;

    // 0x14142ec8f: add r13d, 0x211a0
    r13 = t234;

    // 0x14142ec96: shl r13, 0x2a
    r13 = t235;

    // 0x14142ec9a: or r13, rdi
    r13 = t236;

    // 0x14142ec9d: mov cl, byte ptr [rbp - 0x90]
    rcx = t237;

    // 0x14142eca3: or cl, byte ptr [rbp - 0x40]
    rcx = t238;

    // 0x14142eca6: or cl, byte ptr [rbp - 0x98]
    rcx = t239;

    // 0x14142ecb8: movzx eax, cl
    rax = t240;

    // 0x14142ecbd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2818;

    // 0x14142ecc4: sub r8, r13
    r8 = t241;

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
    r15 = t242;

    // 0x14142ecdc: or r15, rcx
    r15 = t243;

    // 0x14142ece6: or r15, rax
    r15 = v10151;

    // 0x14142ece9: mov r12, r15
    r12 = v10169;

    // 0x14142ecec: or rax, qword ptr [rbp - 0x20]
    rax = v9734;

    // 0x14142ecf0: mov rcx, rax
    rcx = v10178;

    // 0x14142ecf7: imul rcx, r8
    rcx = t244;

    // 0x14142ecfb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3093;

    // 0x14142ed02: sub rsi, r13
    rsi = t245;

    // 0x14142ed0c: mov r11, rsi
    r11 = v10204;

    // 0x14142ed0f: sub r11, rcx
    r11 = t246;

    // 0x14142ed12: mov r10, qword ptr [rbp - 0x80]
    r10 = v9812;

    // 0x14142ed16: imul r11, r10
    r11 = v10225;

    // 0x14142ed1a: lea rsi, [rcx + r13]
    rsi = t247;

    // 0x14142ed1e: add rcx, r11
    rcx = t248;

    // 0x14142ed21: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2831;

    // 0x14142ed28: mov rdi, r14
    rdi = v10249;

    // 0x14142ed2b: sub rdi, rcx
    rdi = t249;

    // 0x14142ed2e: sub r8, rcx
    r8 = t250;

    // 0x14142ed31: add r11, rsi
    r11 = t251;

    // 0x14142ed34: sub rdi, r13
    rdi = t252;

    // 0x14142ed37: imul rdi, rbx
    rdi = v10277;

    // 0x14142ed3b: sub r8, rdi
    r8 = t253;

    // 0x14142ed3e: add r11, rdi
    r11 = t254;

    // 0x14142ed45: mov r15, rdx
    r15 = v10122;

    // 0x14142ed4f: add r11, r8
    r11 = v10297;

    // 0x14142ed63: mov rsi, r14
    rsi = v10249;

    // 0x14142ed6d: mov rdi, rax
    rdi = v10178;

    // 0x14142ed70: imul rdi, rsi
    rdi = t255;

    // 0x14142ed74: mov rax, qword ptr [rbp - 0x178]
    rax = v6710;

    // 0x14142ed7b: sub rax, rdi
    rax = t256;

    // 0x14142ed7e: add rax, rcx
    rax = t257;

    // 0x14142ed81: sub rsi, rdi
    rsi = t258;

    // 0x14142ed84: add rdi, qword ptr [rbp - 0x1a8]
    rdi = t259;

    // 0x14142ed8b: imul rax, r10
    rax = v10377;

    // 0x14142ed8f: sub rsi, rax
    rsi = t260;

    // 0x14142ed92: add rdi, rax
    rdi = t261;

    // 0x14142ed95: imul rsi, r9
    rsi = v10405;

    // 0x14142ed99: add rdi, rsi
    rdi = t262;

    // 0x14142eda3: mov rax, qword ptr [rbp - 0x68]
    rax = v5030;

    // 0x14142eda7: sub rax, qword ptr [rbp - 0x1b8]
    rax = t263;

    // 0x14142edb8: add rcx, rax
    rcx = t264;

    // 0x14142edbb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9050;

    // 0x14142edbf: or r12, rdx
    r12 = v10176;

    // 0x14142edc6: imul rcx, r12
    rcx = t265;

    // 0x14142edca: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t266;

    // 0x14142edd5: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3028;

    // 0x14142eded: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3015;

    // 0x14142ee07: mov eax, dword ptr [rbp - 0xe4]
    rax = t267;

    // 0x14142ee0d: and al, byte ptr [rbp - 4]
    rax = t268;

    // 0x14142ee10: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2894;

    // 0x14142ee14: and al, sil
    rax = t269;

    // 0x14142ee1f: movzx eax, al
    rax = t270;

    // 0x14142ee22: mov r8d, dword ptr [rbp - 0xe8]
    r8 = t271;

    // 0x14142ee29: and r8d, eax
    r8 = t272;

    // 0x14142ee2c: mov al, byte ptr [rbp - 0x90]
    rax = t273;

    // 0x14142ee32: or al, byte ptr [rbp - 0x98]
    rax = t274;

    // 0x14142ee38: or al, byte ptr [rbp - 0x40]
    rax = t275;

    // 0x14142ee3b: mov esi, eax
    rsi = t276;

    // 0x14142ee3d: mov al, byte ptr [rbp - 2]
    rax = t277;

    // 0x14142ee40: or al, byte ptr [rbp - 1]
    rax = t277;

    // 0x14142ee43: or al, byte ptr [rbp - 3]
    rax = t277;

    // 0x14142ee49: movzx esi, sil
    rsi = t278;

    // 0x14142ee58: or eax, r8d
    rax = t279;

    // 0x14142ee5b: or eax, esi
    rax = t279;

    // 0x14142ee5d: or eax, edx
    rax = t279;

    // 0x14142ee63: mul rcx
    rax = t280;
    rdx = t281;

    // 0x14142ee66: add rdx, rdi
    rdx = v10688;

    // 0x14142ee69: add rax, qword ptr [rbp - 0x1c8]
    rax = t282;

    // 0x14142ee74: adc rdx, qword ptr [rbp - 0x1d0]
    rdx = t283;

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

    // 0x14142eec9: mov r12, qword ptr [rbp - 0x120]
    r12 = v3106;

    // 0x14142eed0: or ecx, r12d
    rcx = t284;

    // 0x14142eed3: lea eax, [r11 + r12]
    rax = t285;

    // 0x14142eed7: mov edi, eax
    rdi = t285;

    // 0x14142eed9: sub eax, ecx
    rax = t286;

    // 0x14142eedb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3041;

    // 0x14142eedf: sub rcx, r14
    rcx = t287;

    // 0x14142eee6: imul rcx, qword ptr [rbp - 0x60]
    rcx = t288;

    // 0x14142eeef: add r14, rcx
    r14 = t289;

    // 0x14142eefc: and edi, edx
    rdi = t290;

    // 0x14142eefe: and eax, edx
    rax = t291;

    // 0x14142ef06: mov rsi, r12
    rsi = v10824;

    // 0x14142ef09: shr rsi, 0x1f
    rsi = t292;

    // 0x14142ef0d: mov rbx, r11
    rbx = v10755;

    // 0x14142ef1a: lea r9d, [rbx + rsi]
    r9 = t293;

    // 0x14142ef1e: or ebx, esi
    rbx = t294;

    // 0x14142ef24: seta dl
    rdx = t295;

    // 0x14142ef2b: seta cl
    rcx = t296;

    // 0x14142ef2e: add r9d, edx
    r9 = t297;

    // 0x14142ef31: mov r8d, r9d
    r8 = t297;

    // 0x14142ef34: and r8d, r10d
    r8 = t298;

    // 0x14142ef37: sub r9d, ebx
    r9 = t299;

    // 0x14142ef3a: sub r9d, ecx
    r9 = t300;

    // 0x14142ef3d: and r10d, r9d
    r10 = t301;

    // 0x14142ef40: shl r9, 0x1f
    r9 = t302;

    // 0x14142ef44: or rax, r9
    rax = t303;

    // 0x14142ef4b: mov rdi, r12
    rdi = v10824;

    // 0x14142ef4e: shr rdi, 0x3e
    rdi = t304;

    // 0x14142ef55: or r9b, dil
    r9 = t305;

    // 0x14142ef5b: seta r15b
    r15 = t306;

    // 0x14142ef5f: add esi, edx
    rsi = t307;

    // 0x14142ef67: sete sil
    rsi = t308;

    // 0x14142ef6b: and dl, sil
    rdx = t309;

    // 0x14142ef6e: or dl, r15b
    rdx = t310;

    // 0x14142ef74: seta sil
    rsi = t311;

    // 0x14142ef78: add ebx, ecx
    rbx = t312;

    // 0x14142ef7a: neg ebx
    rbx = t313;

    // 0x14142ef82: sete bl
    rbx = t314;

    // 0x14142ef85: add r11b, dil
    r11 = t315;

    // 0x14142ef88: add r11b, dl
    r11 = t316;

    // 0x14142ef8b: and cl, bl
    rcx = t317;

    // 0x14142ef8d: or cl, sil
    rcx = t318;

    // 0x14142ef90: add cl, r9b
    rcx = t319;

    // 0x14142ef93: sub r11b, cl
    r11 = t320;

    // 0x14142efa0: and rax, rcx
    rax = t321;

    // 0x14142efa3: movzx ecx, r11b
    rcx = t322;

    // 0x14142efa7: shl rcx, 0x3e
    rcx = t323;

    // 0x14142efab: sub rax, r14
    rax = t324;

    // 0x14142efae: add rax, rcx
    rax = t325;

    // 0x14142efb1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9812;

    // 0x14142efb5: imul rax, rbx
    rax = v11230;

    // 0x14142efc3: mov r11, qword ptr [rbp - 0x70]
    r11 = v2844;

    // 0x14142efca: sub rcx, r14
    rcx = t326;

    // 0x14142efcd: sub rcx, rax
    rcx = t327;

    // 0x14142efda: add rdx, rcx
    rdx = t328;

    // 0x14142efdd: add r14, rax
    r14 = t329;

    // 0x14142efe0: add rax, qword ptr [rbp - 0x18]
    rax = t330;

    // 0x14142efe4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10850;

    // 0x14142efe8: sub rcx, rax
    rcx = t331;

    // 0x14142efeb: mov r8, qword ptr [rbp - 0x30]
    r8 = v9484;

    // 0x14142efef: imul rdx, r8
    rdx = v11273;

    // 0x14142eff3: add r14, rdx
    r14 = t332;

    // 0x14142eff6: sub rcx, rdx
    rcx = t333;

    // 0x14142eff9: mov r15, qword ptr [rbp - 0x138]
    r15 = v10122;

    // 0x14142f004: add rcx, r14
    rcx = v11313;

    // 0x14142f00b: mov rax, qword ptr [rbp - 0x58]
    rax = v3054;

    // 0x14142f00f: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7260;

    // 0x14142f016: sub rcx, rax
    rcx = v11356;

    // 0x14142f019: imul rcx, qword ptr [rbp - 0x20]
    rcx = t334;

    // 0x14142f01e: add rax, rcx
    rax = v11366;

    // 0x14142f021: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5901;

    // 0x14142f028: sub r10, rax
    r10 = t335;

    // 0x14142f02b: imul r10, rbx
    r10 = v11380;

    // 0x14142f02f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7724;

    // 0x14142f036: sub rdx, rax
    rdx = t336;

    // 0x14142f039: add rax, r10
    rax = t337;

    // 0x14142f03c: sub rdx, r10
    rdx = t338;

    // 0x14142f03f: add r10, rcx
    r10 = t339;

    // 0x14142f042: imul rdx, r8
    rdx = v11410;

    // 0x14142f046: add rax, rdx
    rax = t340;

    // 0x14142f049: add r10, rdx
    r10 = t341;

    // 0x14142f04c: neg r10
    r10 = t342;

    // 0x14142f053: add r10, rax
    r10 = v11430;

    // 0x14142f060: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3067;

    // 0x14142f067: add rcx, rax
    rcx = t343;

    // 0x14142f06a: add rcx, qword ptr [rbp - 0x50]
    rcx = t344;

    // 0x14142f06e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10178;

    // 0x14142f072: imul rdi, rcx
    rdi = t345;

    // 0x14142f076: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6729;

    // 0x14142f07d: sub rdx, rdi
    rdx = t346;

    // 0x14142f080: add rdx, rax
    rdx = t347;

    // 0x14142f083: imul rdx, rbx
    rdx = v11502;

    // 0x14142f087: sub rcx, rdi
    rcx = t348;

    // 0x14142f08a: sub rcx, rdx
    rcx = t349;

    // 0x14142f08d: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v11522;

    // 0x14142f095: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v5290;

    // 0x14142f0a3: add r9, rdi
    r9 = t350;

    // 0x14142f0a6: add r9, rdx
    r9 = t351;

    // 0x14142f0a9: add r9, rcx
    r9 = t352;

    // 0x14142f0ac: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10204;

    // 0x14142f0b3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10466;

    // 0x14142f0b7: imul rdi, rsi
    rdi = t353;

    // 0x14142f0bb: add rdi, r13
    rdi = t354;

    // 0x14142f0cb: sub r12, rcx
    r12 = t355;

    // 0x14142f0d8: add rdx, r12
    rdx = t356;

    // 0x14142f0db: imul rdx, rsi
    rdx = t357;

    // 0x14142f0ec: add rax, rdx
    rax = t358;

    // 0x14142f0ef: mov r8, qword ptr [rbp - 0x160]
    r8 = v8450;

    // 0x14142f0f6: or r8, qword ptr [rbp - 0x168]
    r8 = t359;

    // 0x14142f102: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3119;

    // 0x14142f109: mov r13, qword ptr [rbp - 0x140]
    r13 = v9527;

    // 0x14142f110: sub r13, rsi
    r13 = t360;

    // 0x14142f113: mov dl, byte ptr [rbp - 5]
    rdx = t361;

    // 0x14142f118: or r8, qword ptr [rbp - 0x158]
    r8 = t362;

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
    r12 = v11335;

    // 0x14142f196: mov r12, r8
    r12 = v11674;

    // 0x14142f199: setne al
    rax = t363;

    // 0x14142f19c: or al, dl
    rax = t363;

    // 0x14142f19e: and al, cl
    rax = t364;

    // 0x14142f1a0: movzx eax, al
    rax = t365;

    // 0x14142f1a3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8228;

    // 0x14142f1aa: and eax, edi
    rax = t366;

    // 0x14142f1ac: or rax, rbx
    rax = t367;

    // 0x14142f1af: imul rax, r13
    rax = t368;

    // 0x14142f1c0: sub rcx, rsi
    rcx = t369;

    // 0x14142f1c3: sub rcx, rax
    rcx = t370;

    // 0x14142f1d0: add rdx, rcx
    rdx = t371;

    // 0x14142f1d3: mov r10, qword ptr [rbp - 0x30]
    r10 = v9484;

    // 0x14142f1d7: imul rdx, r10
    rdx = v11894;

    // 0x14142f1db: add rdx, rax
    rdx = t372;

    // 0x14142f1de: mov rax, rsi
    rax = v11646;

    // 0x14142f1e1: add rax, rdx
    rax = t373;

    // 0x14142f1e4: neg rdx
    rdx = t374;

    // 0x14142f1eb: add rdx, rax
    rdx = v11918;

    // 0x14142f1ff: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2792;

    // 0x14142f209: mov r9, qword ptr [rbp - 0x38]
    r9 = v9050;

    // 0x14142f21e: add rcx, rax
    rcx = v11977;

    // 0x14142f24d: imul rax, rdi
    rax = t375;

    // 0x14142f25b: imul rdx, rdi
    rdx = t376;

    // 0x14142f269: add rcx, rdx
    rcx = t377;

    // 0x14142f26c: imul rcx, qword ptr [rbp - 0x110]
    rcx = v12047;

    // 0x14142f274: sub rdx, rcx
    rdx = t378;

    // 0x14142f281: add rsi, rdx
    rsi = t379;

    // 0x14142f284: imul rsi, qword ptr [rbp - 0x118]
    rsi = t380;

    // 0x14142f28c: sub rdx, rsi
    rdx = t381;

    // 0x14142f299: add rdi, rdx
    rdi = t382;

    // 0x14142f29c: imul rdi, qword ptr [rbp - 0x88]
    rdi = v12091;

    // 0x14142f2a4: sub rdx, rdi
    rdx = t383;

    // 0x14142f2b1: add r8, rdx
    r8 = t384;

    // 0x14142f2b8: sub rdx, r8
    rdx = v12103;

    // 0x14142f2c5: add r9, rdx
    r9 = t385;

    // 0x14142f2c8: imul r9, r10
    r9 = v12135;

    // 0x14142f2cc: sub rdx, r9
    rdx = t386;

    // 0x14142f2d9: add r10, rdx
    r10 = t387;

    // 0x14142f2e0: add rax, qword ptr [rbp - 0xd0]
    rax = t388;

    // 0x14142f2e7: add rax, rcx
    rax = t389;

    // 0x14142f2ea: add rax, rsi
    rax = t390;

    // 0x14142f2ed: add rax, rdi
    rax = t391;

    // 0x14142f2f0: add rax, r8
    rax = v12193;

    // 0x14142f2f3: add rax, r9
    rax = t392;

    // 0x14142f2f6: add rax, r10
    rax = v12209;

    // 0x14142f303: add rcx, rax
    rcx = t393;

    // 0x14142f306: add rcx, r14
    rcx = t394;

    // 0x14142f310: pop rbp
    rbp = v2057;

    // 0x1403c0066: mov rsp, r12
    rsp = v11824;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11702;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11715;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11728;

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
    zmm6 = t395;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11767;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11560;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v11576;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11625;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11938;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c0076: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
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
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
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
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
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
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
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
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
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
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t438;
    *(uint8_t*)0x7fff001fef3e = t439;
    *(uint8_t*)0x7fff001fef3d = t440;
    *(uint8_t*)0x7fff001fef3c = t441;
    *(uint8_t*)0x7fff001fef3b = t442;
    *(uint8_t*)0x7fff001fef3a = t443;
    *(uint8_t*)0x7fff001fef39 = t444;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t445;
    *(uint8_t*)0x7fff001fef46 = t446;
    *(uint8_t*)0x7fff001fef45 = t447;
    *(uint8_t*)0x7fff001fef44 = t448;
    *(uint8_t*)0x7fff001fef43 = t449;
    *(uint8_t*)0x7fff001fef42 = t450;
    *(uint8_t*)0x7fff001fef41 = t451;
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
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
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
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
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
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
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

    // 0x14041655f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14142ff7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14142ff8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14142d5c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t452;
    *(uint8_t*)0x7fff001fee36 = t453;
    *(uint8_t*)0x7fff001fee35 = t454;
    *(uint8_t*)0x7fff001fee34 = t455;
    *(uint8_t*)0x7fff001fee33 = t456;
    *(uint8_t*)0x7fff001fee32 = t457;
    *(uint8_t*)0x7fff001fee31 = t458;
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
    *(uint8_t*)0x7fff001fed77 = t480;
    *(uint8_t*)0x7fff001fed76 = t481;
    *(uint8_t*)0x7fff001fed75 = t482;
    *(uint8_t*)0x7fff001fed74 = t483;
    *(uint8_t*)0x7fff001fed73 = t484;
    *(uint8_t*)0x7fff001fed72 = t485;
    *(uint8_t*)0x7fff001fed71 = t486;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x14142d5e7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t487;
    *(uint8_t*)0x7fff001fed8e = t488;
    *(uint8_t*)0x7fff001fed8d = t489;
    *(uint8_t*)0x7fff001fed8c = t490;
    *(uint8_t*)0x7fff001fed8b = t491;
    *(uint8_t*)0x7fff001fed8a = t492;
    *(uint8_t*)0x7fff001fed89 = t493;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x14142d5f3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14142d627: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc934a876714ea5e3;

    // 0x14142d62a: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14142d63a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc934a876714ea5e4;

    // 0x14142d671: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t494;
    *(uint8_t*)0x7fff001fedce = t495;
    *(uint8_t*)0x7fff001fedcd = t496;
    *(uint8_t*)0x7fff001fedcc = t497;
    *(uint8_t*)0x7fff001fedcb = t498;
    *(uint8_t*)0x7fff001fedca = t499;
    *(uint8_t*)0x7fff001fedc9 = t500;
    *(uint64_t*)0x7fff001fedc8 = v2930;

    // 0x14142d67c: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2894;

    // 0x14142d68e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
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
    *(uint8_t*)0x7fff001fedbf = t508;
    *(uint8_t*)0x7fff001fedbe = t509;
    *(uint8_t*)0x7fff001fedbd = t510;
    *(uint8_t*)0x7fff001fedbc = t511;
    *(uint8_t*)0x7fff001fedbb = t512;
    *(uint8_t*)0x7fff001fedba = t513;
    *(uint8_t*)0x7fff001fedb9 = t514;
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
    *(uint8_t*)0x7fff001fed0f = t515;
    *(uint8_t*)0x7fff001fed0e = t516;
    *(uint8_t*)0x7fff001fed0d = t517;
    *(uint8_t*)0x7fff001fed0c = t518;
    *(uint8_t*)0x7fff001fed0b = t519;
    *(uint8_t*)0x7fff001fed0a = t520;
    *(uint8_t*)0x7fff001fed09 = t521;
    *(uint64_t*)0x7fff001fed08 = v3067;

    // 0x14142d700: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v3080;

    // 0x14142d70c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t529;
    *(uint8_t*)0x7fff001fed56 = t530;
    *(uint8_t*)0x7fff001fed55 = t531;
    *(uint8_t*)0x7fff001fed54 = t532;
    *(uint8_t*)0x7fff001fed53 = t533;
    *(uint8_t*)0x7fff001fed52 = t534;
    *(uint8_t*)0x7fff001fed51 = t535;
    *(uint64_t*)0x7fff001fed50 = v3093;

    // 0x14142d71b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t536;
    *(uint8_t*)0x7fff001fed16 = t537;
    *(uint8_t*)0x7fff001fed15 = t538;
    *(uint8_t*)0x7fff001fed14 = t539;
    *(uint8_t*)0x7fff001fed13 = t540;
    *(uint8_t*)0x7fff001fed12 = t541;
    *(uint8_t*)0x7fff001fed11 = t542;
    *(uint64_t*)0x7fff001fed10 = v3106;

    // 0x14142d72a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t543;
    *(uint8_t*)0x7fff001fec3e = t544;
    *(uint8_t*)0x7fff001fec3d = t545;
    *(uint8_t*)0x7fff001fec3c = t546;
    *(uint8_t*)0x7fff001fec3b = t547;
    *(uint8_t*)0x7fff001fec3a = t548;
    *(uint8_t*)0x7fff001fec39 = t549;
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
    *(uint8_t*)0x7fff001fedc7 = 0xfa;
    *(uint8_t*)0x7fff001fedc6 = 0x90;
    *(uint8_t*)0x7fff001fedc5 = 0x23;
    *(uint8_t*)0x7fff001fedc4 = 0x26;
    *(uint8_t*)0x7fff001fedc3 = 0xcc;
    *(uint8_t*)0x7fff001fedc2 = 0x1c;
    *(uint8_t*)0x7fff001fedc1 = 0x96;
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
    *(bytes<0>*)<sym> = t550;

    // 0x14142d98a: sub esi, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x14142d98d: add esi, 0xffffd60d
    *(bytes<0>*)<sym> = t552;

    // 0x14142d9b3: cmp r15, rax
    *(bytes<0>*)<sym> = t553;

    // 0x14142d9b6: adc r10d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x14142d9ba: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3fffffffffd;

    // 0x14142d9be: adc r10d, -1
    *(bytes<0>*)<sym> = t555;

    // 0x14142d9cf: cmp r14, r15
    *(bytes<0>*)<sym> = t556;

    // 0x14142d9d5: adc edi, 0
    *(bytes<0>*)<sym> = t557;

    // 0x14142d9d8: shr edi, 0x15
    *(bytes<0>*)<sym> = t558;

    // 0x14142d9db: and edi, 1
    *(bytes<0>*)<sym> = t559;

    // 0x14142d9e2: cmp rbx, r9
    *(bytes<0>*)<sym> = t560;

    // 0x14142d9e5: adc r11d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x14142d9ef: shr r11d, 0x15
    *(bytes<0>*)<sym> = t562;

    // 0x14142d9f3: and r11d, 1
    *(bytes<0>*)<sym> = t563;

    // 0x14142daf0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x14142daf4: imul esi, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x14142daf7: lea eax, [rsi + r13]
    *(bytes<0>*)<sym> = t567;

    // 0x14142dafb: add eax, 0x29f3
    *(bytes<0>*)<sym> = t568;

    // 0x14142db04: mov word ptr [r12 + rdx], ax
    *(uint8_t*)0x7fff001fec21 = t569;
    *(uint16_t*)0x7fff001fec20 = t570;

    // 0x14142db3e: lea esi, [r8 + 4]
    *(bytes<0>*)<sym> = t571;

    // 0x14142db42: imul esi, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14142db45: shr r8d, 0xe
    *(bytes<0>*)<sym> = t573;

    // 0x14142db49: add r8d, 0x3ffd
    *(bytes<0>*)<sym> = t574;

    // 0x14142db50: imul r8d, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x14142db71: add esi, 0x3ffe
    *(bytes<0>*)<sym> = t576;

    // 0x14142db77: and esi, 0x3fff
    *(bytes<0>*)<sym> = t577;

    // 0x14142db7f: cmp si, 2
    *(bytes<0>*)<sym> = t578;

    // 0x14142db87: add edi, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x14142db8a: shl edi, 0xe
    *(bytes<0>*)<sym> = t580;

    // 0x14142db8d: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t581;

    // 0x14142db90: add edx, 0xffffc000
    *(bytes<0>*)<sym> = t582;

    // 0x14142db96: mov word ptr [rcx + rax], dx
    *(uint8_t*)0x7fff001fec21 = t583;
    *(uint16_t*)0x7fff001fec20 = t584;

    // 0x14142dbcf: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec20 = v4595;

    // 0x14142dbe0: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x7a;
    *(uint8_t*)0x7fff001fec7e = 0x53;
    *(uint8_t*)0x7fff001fec7d = 0xe8;
    *(uint8_t*)0x7fff001fec7c = 0x7b;
    *(uint8_t*)0x7fff001fec7b = 0x56;
    *(uint8_t*)0x7fff001fec7a = 0xf9;
    *(uint8_t*)0x7fff001fec79 = 0xe0;
    *(uint64_t*)0x7fff001fec78 = v4610;

    // 0x14142dbfa: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xdd;
    *(uint8_t*)0x7fff001fec76 = 0x73;
    *(uint8_t*)0x7fff001fec75 = 0x29;
    *(uint8_t*)0x7fff001fec74 = 0xc7;
    *(uint8_t*)0x7fff001fec73 = 0xc7;
    *(uint8_t*)0x7fff001fec72 = 0x7f;
    *(uint8_t*)0x7fff001fec71 = 0xb2;
    *(uint64_t*)0x7fff001fec70 = v4640;

    // 0x14142dc25: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x23;
    *(uint8_t*)0x7fff001fec86 = 0x35;
    *(uint8_t*)0x7fff001fec85 = 0xd6;
    *(uint8_t*)0x7fff001fec84 = 0xad;
    *(uint8_t*)0x7fff001fec83 = 0x8d;
    *(uint8_t*)0x7fff001fec82 = 0xe2;
    *(uint8_t*)0x7fff001fec81 = 0x6d;
    *(uint64_t*)0x7fff001fec80 = v4697;

    // 0x14142dc3e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x5d;
    *(uint8_t*)0x7fff001fec6e = 0xae;
    *(uint8_t*)0x7fff001fec6d = 0xd6;
    *(uint8_t*)0x7fff001fec6c = 0x49;
    *(uint8_t*)0x7fff001fec6b = 0x39;
    *(uint8_t*)0x7fff001fec6a = 0x60;
    *(uint8_t*)0x7fff001fec69 = 0xda;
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
    *(uint32_t*)0x7fff001fec20 = 0x475e83fa;

    // 0x14142dcfb: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x67a178d8dfe26f4;

    // 0x14142dd2b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v5030;

    // 0x14142dd4c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff02f = t592;
    *(uint8_t*)0x7fff001ff02e = t593;
    *(uint8_t*)0x7fff001ff02d = t594;
    *(uint8_t*)0x7fff001ff02c = t595;
    *(uint8_t*)0x7fff001ff02b = t596;
    *(uint8_t*)0x7fff001ff02a = t597;
    *(uint8_t*)0x7fff001ff029 = t598;
    *(uint64_t*)0x7fff001ff028 = v5071;

    // 0x14142dd90: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5168;

    // 0x14142dda4: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xa6;
    *(uint8_t*)0x7fff001fec8e = 0x8e;
    *(uint8_t*)0x7fff001fec8d = 0xa9;
    *(uint8_t*)0x7fff001fec8c = 0xb6;
    *(uint8_t*)0x7fff001fec8b = 0xa7;
    *(uint8_t*)0x7fff001fec8a = 0x7d;
    *(uint8_t*)0x7fff001fec89 = 0x42;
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
    *(uint8_t*)0x7fff001fec27 = 0x5d;
    *(uint8_t*)0x7fff001fec26 = 0xae;
    *(uint8_t*)0x7fff001fec25 = 0xd6;
    *(uint8_t*)0x7fff001fec24 = 0x49;
    *(uint8_t*)0x7fff001fec23 = 0x39;
    *(uint8_t*)0x7fff001fec22 = 0x60;
    *(uint8_t*)0x7fff001fec21 = 0xda;
    *(uint128_t*)0x7fff001fec20 = 0xffffffffffffffff5daed6493960dac6;

    // 0x14142ddd1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5270;

    // 0x14142dde2: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x9d;
    *(uint8_t*)0x7fff001fec5e = 0x6d;
    *(uint8_t*)0x7fff001fec5d = 0x4d;
    *(uint8_t*)0x7fff001fec5c = 0xc7;
    *(uint8_t*)0x7fff001fec5b = 0x49;
    *(uint8_t*)0x7fff001fec5a = 0x20;
    *(uint8_t*)0x7fff001fec59 = 0x19;
    *(uint64_t*)0x7fff001fec58 = v5290;

    // 0x14142de51: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x14142de60: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff027 = t599;
    *(uint8_t*)0x7fff001ff026 = t600;
    *(uint8_t*)0x7fff001ff025 = t601;
    *(uint8_t*)0x7fff001ff024 = t602;
    *(uint8_t*)0x7fff001ff023 = t603;
    *(uint8_t*)0x7fff001ff022 = t604;
    *(uint8_t*)0x7fff001ff021 = t605;
    *(uint64_t*)0x7fff001ff020 = v5448;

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
    *(bytes<0>*)<sym> = 0x2eec3d59acaa4bb2;

    // 0x14142dfb0: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5920;

    // 0x14142dfbe: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2eec3d59acaa4bb1;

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
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0xa2;
    *(uint8_t*)0x7fff001fede5 = 0x64;
    *(uint8_t*)0x7fff001fede4 = 0x92;
    *(uint8_t*)0x7fff001fede3 = 0x4c;
    *(uint8_t*)0x7fff001fede2 = 0x92;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v6239;

    // 0x14142e142: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v6390;

    // 0x14142e1d8: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xeb;
    *(uint8_t*)0x7fff001feca6 = 0xe3;
    *(uint8_t*)0x7fff001feca5 = 0x46;
    *(uint8_t*)0x7fff001feca4 = 0x27;
    *(uint8_t*)0x7fff001feca3 = 0x36;
    *(uint8_t*)0x7fff001feca2 = 0xee;
    *(uint8_t*)0x7fff001feca1 = 0xbf;
    *(uint64_t*)0x7fff001feca0 = v6577;

    // 0x14142e240: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6695;

    // 0x14142e248: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x96;
    *(uint8_t*)0x7fff001fecbe = 0x8;
    *(uint8_t*)0x7fff001fecbd = 0xb4;
    *(uint8_t*)0x7fff001fecbc = 0xd3;
    *(uint8_t*)0x7fff001fecbb = 0x56;
    *(uint8_t*)0x7fff001fecba = 0x54;
    *(uint8_t*)0x7fff001fecb9 = 0x42;
    *(uint64_t*)0x7fff001fecb8 = v6710;

    // 0x14142e253: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x93;
    *(uint8_t*)0x7fff001fec9e = 0x51;
    *(uint8_t*)0x7fff001fec9d = 0x3a;
    *(uint8_t*)0x7fff001fec9c = 0xdb;
    *(uint8_t*)0x7fff001fec9b = 0x85;
    *(uint8_t*)0x7fff001fec9a = 0xf2;
    *(uint8_t*)0x7fff001fec99 = 0xdd;
    *(uint64_t*)0x7fff001fec98 = v6729;

    // 0x14142e25e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6748;

    // 0x14142e266: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x14;
    *(uint8_t*)0x7fff001fecb6 = 0x1d;
    *(uint8_t*)0x7fff001fecb5 = 0x39;
    *(uint8_t*)0x7fff001fecb4 = 0xd7;
    *(uint8_t*)0x7fff001fecb3 = 0xc9;
    *(uint8_t*)0x7fff001fecb2 = 0x31;
    *(uint8_t*)0x7fff001fecb1 = 0x30;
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
    *(uint8_t*)0x7fff001fedf7 = 0x91;
    *(uint8_t*)0x7fff001fedf6 = 0x65;
    *(uint8_t*)0x7fff001fedf5 = 0x61;
    *(uint8_t*)0x7fff001fedf4 = 0x99;
    *(uint8_t*)0x7fff001fedf3 = 0x92;
    *(uint8_t*)0x7fff001fedf2 = 0x5d;
    *(uint8_t*)0x7fff001fedf1 = 0x7d;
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
    *(uint8_t*)0x7fff001fece7 = 0x92;
    *(uint8_t*)0x7fff001fece6 = 0x3a;
    *(uint8_t*)0x7fff001fece5 = 0xce;
    *(uint8_t*)0x7fff001fece4 = 0x79;
    *(uint8_t*)0x7fff001fece3 = 0x2e;
    *(uint8_t*)0x7fff001fece2 = 0xcd;
    *(uint8_t*)0x7fff001fece1 = 0xb7;
    *(uint64_t*)0x7fff001fece0 = v7838;

    // 0x14142e67a: cmp r9, rax
    *(bytes<0>*)<sym> = t606;

    // 0x14142e6b4: and r11d, edx
    *(bytes<0>*)<sym> = t607;

    // 0x14142e6b7: or r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t608;

    // 0x14142e6bb: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t609;
    *(uint8_t*)0x7fff001fed96 = t610;
    *(uint8_t*)0x7fff001fed95 = t611;
    *(uint8_t*)0x7fff001fed94 = t612;
    *(uint8_t*)0x7fff001fed93 = t613;
    *(uint8_t*)0x7fff001fed92 = t614;
    *(uint8_t*)0x7fff001fed91 = t615;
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
    *(uint8_t*)0x7fff001feccf = t616;
    *(uint8_t*)0x7fff001fecce = t617;
    *(uint8_t*)0x7fff001feccd = t618;
    *(uint8_t*)0x7fff001feccc = t619;
    *(uint8_t*)0x7fff001feccb = t620;
    *(uint8_t*)0x7fff001fecca = t621;
    *(uint8_t*)0x7fff001fecc9 = t622;
    *(uint64_t*)0x7fff001fecc8 = v8359;

    // 0x14142e739: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t623;
    *(uint8_t*)0x7fff001fee2c = t623;

    // 0x14142e77a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t624;
    *(uint8_t*)0x7fff001fecd6 = t625;
    *(uint8_t*)0x7fff001fecd5 = t626;
    *(uint8_t*)0x7fff001fecd4 = t627;
    *(uint8_t*)0x7fff001fecd3 = t628;
    *(uint8_t*)0x7fff001fecd2 = t629;
    *(uint8_t*)0x7fff001fecd1 = t630;
    *(uint64_t*)0x7fff001fecd0 = v8450;

    // 0x14142e784: mov r12d, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14142e787: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t632;
    *(uint32_t*)0x7fff001fed48 = t631;

    // 0x14142e7d4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t633;
    *(uint8_t*)0x7fff001fecde = t634;
    *(uint8_t*)0x7fff001fecdd = t635;
    *(uint8_t*)0x7fff001fecdc = t636;
    *(uint8_t*)0x7fff001fecdb = t637;
    *(uint8_t*)0x7fff001fecda = t638;
    *(uint8_t*)0x7fff001fecd9 = t639;
    *(uint64_t*)0x7fff001fecd8 = v8563;

    // 0x14142e7de: mov r15d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x14142e7e1: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t641;
    *(uint32_t*)0x7fff001fed4c = t640;

    // 0x14142e838: movzx eax, bl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14142e83b: and eax, r15d
    *(bytes<0>*)<sym> = t644;

    // 0x14142e83e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t645;
    *(uint8_t*)0x7fff001fed1e = t646;
    *(uint8_t*)0x7fff001fed1d = t647;
    *(uint8_t*)0x7fff001fed1c = t648;
    *(uint8_t*)0x7fff001fed1b = t649;
    *(uint8_t*)0x7fff001fed1a = t650;
    *(uint8_t*)0x7fff001fed19 = t651;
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
    *(uint8_t*)0x7fff001fed2f = 0x5d;
    *(uint8_t*)0x7fff001fed2e = 0xae;
    *(uint8_t*)0x7fff001fed2d = 0xd6;
    *(uint8_t*)0x7fff001fed2c = 0x49;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x60;
    *(uint8_t*)0x7fff001fed29 = 0xda;
    *(uint64_t*)0x7fff001fed28 = v8764;

    // 0x14142e968: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc4f07eeb135c14a1;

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
    *(uint8_t*)0x7fff001fecef = 0x50;
    *(uint8_t*)0x7fff001fecee = 0xac;
    *(uint8_t*)0x7fff001feced = 0xfa;
    *(uint8_t*)0x7fff001fecec = 0xb1;
    *(uint8_t*)0x7fff001feceb = 0xe1;
    *(uint8_t*)0x7fff001fecea = 0x9c;
    *(uint8_t*)0x7fff001fece9 = 0x4f;
    *(uint64_t*)0x7fff001fece8 = v9121;

    // 0x14142e9be: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t652;
    *(uint8_t*)0x7fff001fed7e = t653;
    *(uint8_t*)0x7fff001fed7d = t654;
    *(uint8_t*)0x7fff001fed7c = t655;
    *(uint8_t*)0x7fff001fed7b = t656;
    *(uint8_t*)0x7fff001fed7a = t657;
    *(uint8_t*)0x7fff001fed79 = t658;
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
    *(uint8_t*)0x7fff001fecf7 = 0x5d;
    *(uint8_t*)0x7fff001fecf6 = 0xae;
    *(uint8_t*)0x7fff001fecf5 = 0xd6;
    *(uint8_t*)0x7fff001fecf4 = 0x49;
    *(uint8_t*)0x7fff001fecf3 = 0x39;
    *(uint8_t*)0x7fff001fecf2 = 0x60;
    *(uint8_t*)0x7fff001fecf1 = 0xda;
    *(uint64_t*)0x7fff001fecf0 = v9527;

    // 0x14142eb67: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t659;
    *(uint8_t*)0x7fff001fed7e = t660;
    *(uint8_t*)0x7fff001fed7d = t661;
    *(uint8_t*)0x7fff001fed7c = t662;
    *(uint8_t*)0x7fff001fed7b = t663;
    *(uint8_t*)0x7fff001fed7a = t664;
    *(uint8_t*)0x7fff001fed79 = t665;
    *(uint64_t*)0x7fff001fed78 = v9653;

    // 0x14142ebbd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t666;
    *(uint8_t*)0x7fff001fee16 = t667;
    *(uint8_t*)0x7fff001fee15 = t668;
    *(uint8_t*)0x7fff001fee14 = t669;
    *(uint8_t*)0x7fff001fee13 = t670;
    *(uint8_t*)0x7fff001fee12 = t671;
    *(uint8_t*)0x7fff001fee11 = t672;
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
    *(uint8_t*)0x7fff001fed77 = t673;
    *(uint8_t*)0x7fff001fed76 = t674;
    *(uint8_t*)0x7fff001fed75 = t675;
    *(uint8_t*)0x7fff001fed74 = t676;
    *(uint8_t*)0x7fff001fed73 = t677;
    *(uint8_t*)0x7fff001fed72 = t678;
    *(uint8_t*)0x7fff001fed71 = t679;
    *(uint64_t*)0x7fff001fed70 = v9918;

    // 0x14142ec79: and edx, 0x42341
    *(bytes<0>*)<sym> = t680;

    // 0x14142ec7f: cmp r8, rsi
    *(bytes<0>*)<sym> = t681;

    // 0x14142ec82: adc r13d, 0
    *(bytes<0>*)<sym> = t682;

    // 0x14142ec89: cmp r8, rdi
    *(bytes<0>*)<sym> = t683;

    // 0x14142ec8c: sbb r13d, edx
    *(bytes<0>*)<sym> = t684;

    // 0x14142ec8f: add r13d, 0x211a0
    *(bytes<0>*)<sym> = t685;

    // 0x14142ecb8: movzx eax, cl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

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
    *(uint8_t*)0x7fff001fedd7 = t688;
    *(uint8_t*)0x7fff001fedd6 = t689;
    *(uint8_t*)0x7fff001fedd5 = t690;
    *(uint8_t*)0x7fff001fedd4 = t691;
    *(uint8_t*)0x7fff001fedd3 = t692;
    *(uint8_t*)0x7fff001fedd2 = t693;
    *(uint8_t*)0x7fff001fedd1 = t694;
    *(uint64_t*)0x7fff001fedd0 = v10178;

    // 0x14142ed05: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t695;
    *(uint8_t*)0x7fff001fed56 = t696;
    *(uint8_t*)0x7fff001fed55 = t697;
    *(uint8_t*)0x7fff001fed54 = t698;
    *(uint8_t*)0x7fff001fed53 = t699;
    *(uint8_t*)0x7fff001fed52 = t700;
    *(uint8_t*)0x7fff001fed51 = t701;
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
    *(uint8_t*)0x7fff001fed8f = t702;
    *(uint8_t*)0x7fff001fed8e = t703;
    *(uint8_t*)0x7fff001fed8d = t704;
    *(uint8_t*)0x7fff001fed8c = t705;
    *(uint8_t*)0x7fff001fed8b = t706;
    *(uint8_t*)0x7fff001fed8a = t707;
    *(uint8_t*)0x7fff001fed89 = t708;
    *(uint64_t*)0x7fff001fed88 = v10322;

    // 0x14142ed9c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t709;
    *(uint8_t*)0x7fff001fed86 = t710;
    *(uint8_t*)0x7fff001fed85 = t711;
    *(uint8_t*)0x7fff001fed84 = t712;
    *(uint8_t*)0x7fff001fed83 = t713;
    *(uint8_t*)0x7fff001fed82 = t714;
    *(uint8_t*)0x7fff001fed81 = t715;
    *(uint64_t*)0x7fff001fed80 = v10425;

    // 0x14142edc2: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t716;
    *(uint8_t*)0x7fff001fedee = t717;
    *(uint8_t*)0x7fff001feded = t718;
    *(uint8_t*)0x7fff001fedec = t719;
    *(uint8_t*)0x7fff001fedeb = t720;
    *(uint8_t*)0x7fff001fedea = t721;
    *(uint8_t*)0x7fff001fede9 = t722;
    *(uint64_t*)0x7fff001fede8 = v10466;

    // 0x14142edd1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t723;
    *(uint8_t*)0x7fff001fedce = t724;
    *(uint8_t*)0x7fff001fedcd = t725;
    *(uint8_t*)0x7fff001fedcc = t726;
    *(uint8_t*)0x7fff001fedcb = t727;
    *(uint8_t*)0x7fff001fedca = t728;
    *(uint8_t*)0x7fff001fedc9 = t729;
    *(uint64_t*)0x7fff001fedc8 = v10488;

    // 0x14142ee07: mov eax, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t640;

    // 0x14142ee1f: movzx eax, al
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x14142ee22: mov r8d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t631;

    // 0x14142ee29: and r8d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x14142ee3b: mov esi, eax
    *(bytes<0>*)<sym> = t733;

    // 0x14142ee49: movzx esi, sil
    *(bytes<0>*)<sym> = t734;
    *(bytes<0>*)<sym> = t735;

    // 0x14142ee58: or eax, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x14142ee70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t737;
    *(uint8_t*)0x7fff001fee0e = t738;
    *(uint8_t*)0x7fff001fee0d = t739;
    *(uint8_t*)0x7fff001fee0c = t740;
    *(uint8_t*)0x7fff001fee0b = t741;
    *(uint8_t*)0x7fff001fee0a = t742;
    *(uint8_t*)0x7fff001fee09 = t743;
    *(uint64_t*)0x7fff001fee08 = v10700;

    // 0x14142ee7b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t744;
    *(uint8_t*)0x7fff001fee26 = t745;
    *(uint8_t*)0x7fff001fee25 = t746;
    *(uint8_t*)0x7fff001fee24 = t747;
    *(uint8_t*)0x7fff001fee23 = t748;
    *(uint8_t*)0x7fff001fee22 = t749;
    *(uint8_t*)0x7fff001fee21 = t750;
    *(uint64_t*)0x7fff001fee20 = v10719;

    // 0x14142ee94: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v10742;

    // 0x14142eed0: or ecx, r12d
    *(bytes<0>*)<sym> = t751;

    // 0x14142eed3: lea eax, [r11 + r12]
    *(bytes<0>*)<sym> = t752;

    // 0x14142eed9: sub eax, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x14142eee2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t754;
    *(uint8_t*)0x7fff001fedbe = t755;
    *(uint8_t*)0x7fff001fedbd = t756;
    *(uint8_t*)0x7fff001fedbc = t757;
    *(uint8_t*)0x7fff001fedbb = t758;
    *(uint8_t*)0x7fff001fedba = t759;
    *(uint8_t*)0x7fff001fedb9 = t760;
    *(uint64_t*)0x7fff001fedb8 = v10850;

    // 0x14142eeeb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t761;
    *(uint8_t*)0x7fff001fee1e = t762;
    *(uint8_t*)0x7fff001fee1d = t763;
    *(uint8_t*)0x7fff001fee1c = t764;
    *(uint8_t*)0x7fff001fee1b = t765;
    *(uint8_t*)0x7fff001fee1a = t766;
    *(uint8_t*)0x7fff001fee19 = t767;
    *(uint64_t*)0x7fff001fee18 = v10869;

    // 0x14142eefc: and edi, edx
    *(bytes<0>*)<sym> = t768;

    // 0x14142eefe: and eax, edx
    *(bytes<0>*)<sym> = t769;

    // 0x14142ef1a: lea r9d, [rbx + rsi]
    *(bytes<0>*)<sym> = t770;

    // 0x14142ef1e: or ebx, esi
    *(bytes<0>*)<sym> = t771;

    // 0x14142ef22: cmp ecx, edi
    *(bytes<0>*)<sym> = t772;

    // 0x14142ef29: cmp eax, edi
    *(bytes<0>*)<sym> = t773;

    // 0x14142ef2e: add r9d, edx
    *(bytes<0>*)<sym> = t774;

    // 0x14142ef34: and r8d, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x14142ef37: sub r9d, ebx
    *(bytes<0>*)<sym> = t776;

    // 0x14142ef3a: sub r9d, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x14142ef3d: and r10d, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x14142ef58: cmp r15d, r8d
    *(bytes<0>*)<sym> = t779;

    // 0x14142ef5f: add esi, edx
    *(bytes<0>*)<sym> = t780;

    // 0x14142ef61: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t781;

    // 0x14142ef71: cmp r10d, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x14142ef78: add ebx, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x14142ef7a: neg ebx
    *(bytes<0>*)<sym> = t784;

    // 0x14142ef7c: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t785;

    // 0x14142efa3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t786;
    *(bytes<0>*)<sym> = t787;

    // 0x14142f007: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t788;
    *(uint8_t*)0x7fff001fedbe = t789;
    *(uint8_t*)0x7fff001fedbd = t790;
    *(uint8_t*)0x7fff001fedbc = t791;
    *(uint8_t*)0x7fff001fedbb = t792;
    *(uint8_t*)0x7fff001fedba = t793;
    *(uint8_t*)0x7fff001fedb9 = t794;
    *(uint64_t*)0x7fff001fedb8 = v11335;

    // 0x14142f12d: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t795;
    *(uint8_t*)0x7fff001fee46 = t796;
    *(uint8_t*)0x7fff001fee45 = t797;
    *(uint8_t*)0x7fff001fee44 = t798;
    *(uint8_t*)0x7fff001fee43 = t799;
    *(uint8_t*)0x7fff001fee42 = t800;
    *(uint8_t*)0x7fff001fee41 = t801;
    *(uint64_t*)0x7fff001fee40 = v11676;

    // 0x14142f137: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t802;
    *(uint8_t*)0x7fff001fee4e = t803;
    *(uint8_t*)0x7fff001fee4d = t804;
    *(uint8_t*)0x7fff001fee4c = t805;
    *(uint8_t*)0x7fff001fee4b = t806;
    *(uint8_t*)0x7fff001fee4a = t807;
    *(uint8_t*)0x7fff001fee49 = t808;
    *(uint64_t*)0x7fff001fee48 = v11689;

    // 0x14142f142: mov qword ptr [r8 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t809;
    *(uint8_t*)0x7fff001fee76 = t810;
    *(uint8_t*)0x7fff001fee75 = t811;
    *(uint8_t*)0x7fff001fee74 = t812;
    *(uint8_t*)0x7fff001fee73 = t813;
    *(uint8_t*)0x7fff001fee72 = t814;
    *(uint8_t*)0x7fff001fee71 = t815;
    *(uint64_t*)0x7fff001fee70 = v11702;

    // 0x14142f14d: mov qword ptr [r8 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t816;
    *(uint8_t*)0x7fff001fee8e = t817;
    *(uint8_t*)0x7fff001fee8d = t818;
    *(uint8_t*)0x7fff001fee8c = t819;
    *(uint8_t*)0x7fff001fee8b = t820;
    *(uint8_t*)0x7fff001fee8a = t821;
    *(uint8_t*)0x7fff001fee89 = t822;
    *(uint64_t*)0x7fff001fee88 = v11715;

    // 0x14142f155: mov qword ptr [r8 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t823;
    *(uint8_t*)0x7fff001fee96 = t824;
    *(uint8_t*)0x7fff001fee95 = t825;
    *(uint8_t*)0x7fff001fee94 = t826;
    *(uint8_t*)0x7fff001fee93 = t827;
    *(uint8_t*)0x7fff001fee92 = t828;
    *(uint8_t*)0x7fff001fee91 = t829;
    *(uint64_t*)0x7fff001fee90 = v11728;

    // 0x14142f15d: mov qword ptr [r8 + 0xd8], r12
    *(uint8_t*)0x7fff001fef1f = t830;
    *(uint8_t*)0x7fff001fef1e = t831;
    *(uint8_t*)0x7fff001fef1d = t832;
    *(uint8_t*)0x7fff001fef1c = t833;
    *(uint8_t*)0x7fff001fef1b = t834;
    *(uint8_t*)0x7fff001fef1a = t835;
    *(uint8_t*)0x7fff001fef19 = t836;
    *(uint64_t*)0x7fff001fef18 = v11741;

    // 0x14142f168: mov qword ptr [r8 + 0xe0], r12
    *(uint8_t*)0x7fff001fef27 = t837;
    *(uint8_t*)0x7fff001fef26 = t838;
    *(uint8_t*)0x7fff001fef25 = t839;
    *(uint8_t*)0x7fff001fef24 = t840;
    *(uint8_t*)0x7fff001fef23 = t841;
    *(uint8_t*)0x7fff001fef22 = t842;
    *(uint8_t*)0x7fff001fef21 = t843;
    *(uint64_t*)0x7fff001fef20 = v11754;

    // 0x14142f173: mov qword ptr [r8 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t844;
    *(uint8_t*)0x7fff001fef2e = t845;
    *(uint8_t*)0x7fff001fef2d = t846;
    *(uint8_t*)0x7fff001fef2c = t847;
    *(uint8_t*)0x7fff001fef2b = t848;
    *(uint8_t*)0x7fff001fef2a = t849;
    *(uint8_t*)0x7fff001fef29 = t850;
    *(uint64_t*)0x7fff001fef28 = v11767;

    // 0x14142f17a: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t851;
    *(uint8_t*)0x7fff001fef36 = t852;
    *(uint8_t*)0x7fff001fef35 = t853;
    *(uint8_t*)0x7fff001fef34 = t854;
    *(uint8_t*)0x7fff001fef33 = t855;
    *(uint8_t*)0x7fff001fef32 = t856;
    *(uint8_t*)0x7fff001fef31 = t857;
    *(uint64_t*)0x7fff001fef30 = v11458;

    // 0x14142f181: mov qword ptr [r8 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t858;
    *(uint8_t*)0x7fff001fef3e = t859;
    *(uint8_t*)0x7fff001fef3d = t860;
    *(uint8_t*)0x7fff001fef3c = t861;
    *(uint8_t*)0x7fff001fef3b = t862;
    *(uint8_t*)0x7fff001fef3a = t863;
    *(uint8_t*)0x7fff001fef39 = t864;
    *(uint64_t*)0x7fff001fef38 = v11560;

    // 0x14142f188: mov qword ptr [r8 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t865;
    *(uint8_t*)0x7fff001fef96 = t866;
    *(uint8_t*)0x7fff001fef95 = t867;
    *(uint8_t*)0x7fff001fef94 = t868;
    *(uint8_t*)0x7fff001fef93 = t869;
    *(uint8_t*)0x7fff001fef92 = t870;
    *(uint8_t*)0x7fff001fef91 = t871;
    *(uint64_t*)0x7fff001fef90 = v11576;

    // 0x14142f18f: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t872;
    *(uint8_t*)0x7fff001fef9e = t873;
    *(uint8_t*)0x7fff001fef9d = t874;
    *(uint8_t*)0x7fff001fef9c = t875;
    *(uint8_t*)0x7fff001fef9b = t876;
    *(uint8_t*)0x7fff001fef9a = t877;
    *(uint8_t*)0x7fff001fef99 = t878;
    *(uint64_t*)0x7fff001fef98 = v11625;

    // 0x14142f1a0: movzx eax, al
    *(bytes<0>*)<sym> = t879;
    *(bytes<0>*)<sym> = t880;

    // 0x14142f1aa: and eax, edi
    *(bytes<0>*)<sym> = t881;

    // 0x14142f1ee: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t882;
    *(uint8_t*)0x7fff001fefb6 = t883;
    *(uint8_t*)0x7fff001fefb5 = t884;
    *(uint8_t*)0x7fff001fefb4 = t885;
    *(uint8_t*)0x7fff001fefb3 = t886;
    *(uint8_t*)0x7fff001fefb2 = t887;
    *(uint8_t*)0x7fff001fefb1 = t888;
    *(uint64_t*)0x7fff001fefb0 = v11938;

    // 0x14142f221: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x1c;
    *(uint8_t*)0x7fff001fefde = 0x22;
    *(uint8_t*)0x7fff001fefdd = 0xf5;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0x7f;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v11985;

    // 0x14142f23c: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x9b;
    *(uint8_t*)0x7fff001fefe6 = 0xb7;
    *(uint8_t*)0x7fff001fefe5 = 0xe9;
    *(uint8_t*)0x7fff001fefe4 = 0x7b;
    *(uint8_t*)0x7fff001fefe3 = 0x26;
    *(uint8_t*)0x7fff001fefe2 = 0xbf;
    *(uint8_t*)0x7fff001fefe1 = 0xcf;
    *(uint64_t*)0x7fff001fefe0 = v12014;

    // 0x1403c0069: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1403c006e;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t889;

    // 0x1403c0076: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1403c007a;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t890;
    *(uint8_t*)0x923ace792ecdb7f7 = t890;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t891;
    *(uint8_t*)0x923ace792ecdb7f7 = t891;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t892;
    *(uint8_t*)0x923ace792ecdb7f7 = t892;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t893;
    *(uint8_t*)0x923ace792ecdb7f7 = t893;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t894;
    *(uint8_t*)0x923ace792ecdb7f7 = t894;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t895;
    *(uint8_t*)0x923ace792ecdb7f7 = t895;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t896;
    *(uint8_t*)0x923ace792ecdb7f7 = t896;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t897;
    *(uint8_t*)0x923ace792ecdb7f7 = t897;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t898;
    *(uint8_t*)0x923ace792ecdb7f7 = t898;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t899;
    *(uint8_t*)0x923ace792ecdb7f7 = t899;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t900;
    *(uint8_t*)0x923ace792ecdb7f7 = t900;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t901;
    *(uint8_t*)0x923ace792ecdb7f7 = t901;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t902;
    *(uint8_t*)0x923ace792ecdb7f7 = t902;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t903;
    *(uint8_t*)0x923ace792ecdb7f7 = t903;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t904;
    *(uint8_t*)0x923ace792ecdb7f7 = t904;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t905;
    *(uint8_t*)0x923ace792ecdb7f7 = t905;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t906;
    *(uint8_t*)0x923ace792ecdb7f7 = t906;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t907;
    *(uint8_t*)0x923ace792ecdb7f7 = t907;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t908;
    *(uint8_t*)0x923ace792ecdb7f7 = t908;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t909;
    *(uint8_t*)0x923ace792ecdb7f7 = t909;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t910;
    *(uint8_t*)0x923ace792ecdb7f7 = t910;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t911;
    *(uint8_t*)0x923ace792ecdb7f7 = t911;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t912;
    *(uint8_t*)0x923ace792ecdb7f7 = t912;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t913;
    *(uint8_t*)0x923ace792ecdb7f7 = t913;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t914;
    *(uint8_t*)0x923ace792ecdb7f7 = t914;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t915;
    *(uint8_t*)0x923ace792ecdb7f7 = t915;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t916;
    *(uint8_t*)0x923ace792ecdb7f7 = t916;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t917;
    *(uint8_t*)0x923ace792ecdb7f7 = t917;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t918;
    *(uint8_t*)0x923ace792ecdb7f7 = t918;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t919;
    *(uint8_t*)0x923ace792ecdb7f7 = t919;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t920;
    *(uint8_t*)0x923ace792ecdb7f7 = t920;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t921;
    *(uint8_t*)0x923ace792ecdb7f7 = t921;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t922;
    *(uint8_t*)0x923ace792ecdb7f7 = t922;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t923;
    *(uint8_t*)0x923ace792ecdb7f7 = t923;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t924;
    *(uint8_t*)0x923ace792ecdb7f7 = t924;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t925;
    *(uint8_t*)0x923ace792ecdb7f7 = t925;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t926;
    *(uint8_t*)0x923ace792ecdb7f7 = t926;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t927;
    *(uint8_t*)0x923ace792ecdb7f7 = t927;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t928;
    *(uint8_t*)0x923ace792ecdb7f7 = t928;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t929;
    *(uint8_t*)0x923ace792ecdb7f7 = t929;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t930;
    *(uint8_t*)0x923ace792ecdb7f7 = t930;
```
