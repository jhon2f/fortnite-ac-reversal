# Devirtualized pseudocode — chain driver_1403e3310

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3310` |
| seed | `0xba95c0c61d054d7b` |
| insns_emulated | `1553` |
| expected_insns | `1492` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14041f1ee` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1348 |
| raw mem_writes | 1885 |
| stmts after lifting | 3233 |
| constant-only writes before fold | 1481 |
| constant-only writes after fold  | 1481 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1075 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v3211 - v3190)
    t3 = (v3213 - v3294)
    t4 = (v3308 + v3294)
    t5 = (v3312 + v2795)
    t6 = (v3796 + 0xffffffffffffff80)
    t7 = -(v3312)
    t8 = (v3926 ^ v3922)
    t9 = (v3928 * v3922)
   t10 = (v3939 >> 0x3c)
   t11 = (v3948 >> 0x20)
   t12 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t13 = (v3966 ^ v3964)
   t14 = (v3970 * v3964)
   t15 = (v3981 >> 0x3c)
   t16 = (v3990 >> 0x20)
   t17 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t18 = (v3957 ^ v3935)
   t19 = (v4006 * v3922)
   t20 = (v3999 ^ v3977)
   t21 = (v4017 * v3964)
   t22 = (v4024 ^ v4013)
   t23 = (v4035 ^ v4028)
   t24 = (v4046 ^ v4044)
   t25 = (v4048 * v4044)
   t26 = (v4059 >> 0x3c)
   t27 = (v4068 >> 0x20)
   t28 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t29 = (v4077 ^ v4055)
   t30 = (v4084 * v4044)
   t31 = (v4091 ^ v4013)
   t32 = (v4102 ^ v4095)
   t33 = (v4104 | v4037)
   t34 = concat(extract<63:8>(v4037), ((v4154 == 1) ? 0x1 : 0x0))
   t35 = (v4160 ^ v4158)
   t36 = (v4162 * v4158)
   t37 = (v4173 >> 0x3c)
   t38 = (v4182 >> 0x20)
   t39 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t40 = (v4191 ^ v4169)
   t41 = (v4198 * v4158)
   t42 = concat(0x0, (0x1 & ((v4154 == 1) ? 0x1 : 0x0)))
   t43 = (v4205 ^ v4013)
   t44 = concat(0x0, ((v4238 == 1) ? 0x1 : 0x0))
   t45 = (v4246 ^ v4244)
   t46 = (v4248 * v4244)
   t47 = (v4259 >> 0x3c)
   t48 = (v4268 >> 0x20)
   t49 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t50 = zext<?>(v4285)
   t51 = zext<?>(v4288)
   t52 = (v4277 ^ v4255)
   t53 = (v4307 * v4244)
   t54 = (v4314 ^ v4013)
   t55 = (v4344 - v4336)
   t56 = (v4354 + v4346)
   t57 = (v4356 * v4289)
   t58 = (v4364 + v4336)
   t59 = (v4576 - v4368)
   t60 = (v4795 - v4368)
   t61 = (v4797 - v4599)
   t62 = (v4813 + v4805)
   t63 = (v4827 ^ v4823)
   t64 = (v4829 * v4823)
   t65 = (v4840 >> 0x3c)
   t66 = (v4849 >> 0x20)
   t67 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t68 = (v4858 ^ v4836)
   t69 = (v4874 ^ v4872)
   t70 = (v4876 * v4872)
   t71 = (v4887 >> 0x3c)
   t72 = (v4896 >> 0x20)
   t73 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t74 = (v4865 * v4823)
   t75 = (v4905 ^ v4883)
   t76 = (v4916 * v4872)
   t77 = (v4923 ^ v4912)
   t78 = (v4936 ^ v4934)
   t79 = (v4938 * v4934)
   t80 = (v4949 >> 0x3c)
   t81 = (v4958 >> 0x20)
   t82 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t83 = (v4974 ^ v4927)
   t84 = (v4967 ^ v4945)
   t85 = (v4983 * v4934)
   t86 = (v4990 ^ v4912)
   t87 = (v5001 ^ v4994)
   t88 = (v5025 + v4368)
   t89 = (v5035 - v5027)
   t90 = (v5003 | v4976)
   t91 = concat(extract<63:8>(v5062), ((v5067 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v5062), 0x0)
   t93 = (v5080 ^ v5078)
   t94 = (v5082 * v5078)
   t95 = (v5093 >> 0x3c)
   t96 = (v5102 >> 0x20)
   t97 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t98 = (v5111 ^ v5089)
   t99 = (v5118 * v5078)
  t100 = (v5125 ^ v4912)
  t101 = concat(0x0, ((v5151 == 1) ? 0x1 : 0x0))
  t102 = (v5191 ^ v5189)
  t103 = (v5193 * v5189)
  t104 = (v5204 >> 0x3c)
  t105 = (v5213 >> 0x20)
  t106 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
  t107 = (v5222 ^ v5200)
  t108 = (v5229 * v5189)
  t109 = (v5236 ^ v4912)
  t110 = (v5247 - v5249)
  t111 = (v5251 + v5240)
  t112 = (v5240 - v4368)
  t113 = (v5269 - v4599)
  t114 = (v5301 + v5293)
  t115 = (v5027 + v5311)
  t116 = (v5363 - v5356)
  t117 = (v5373 + v5365)
  t118 = (v5448 - v5249)
  t119 = (v5464 + v5456)
  t120 = (v5259 - v5503)
  t121 = (v5515 + v5507)
  t122 = (v5261 - v5503)
  t123 = (v5558 + v5550)
  t124 = (v5609 | v4289)
  t125 = (v5375 * v5616)
  t126 = (v5594 + v5623)
  t127 = (v5637 + v5635)
  t128 = (v5639 + 0x2e8b4)
  t129 = (v5708 - v5690)
  t130 = (v5710 - v5704)
  t131 = (v5796 * v5804)
  t132 = (v5792 - v5806)
  t133 = (v5818 + v5810)
  t134 = (v5810 - v5828)
  t135 = (v5842 + v5840)
  t136 = (v5860 | v5804)
  t137 = (v5867 * v5737)
  t138 = (v5874 + v5718)
  t139 = (v5921 * v5616)
  t140 = (v5939 + v5947)
  t141 = (v5970 - v5972)
  t142 = (v5982 + v5974)
  t143 = (v5984 * v5616)
  t144 = (v5998 + v5992)
  t145 = (v6056 + v6054)
  t146 = (v6058 + v5503)
  t147 = (v6084 + v6082)
  t148 = (v6174 + v5806)
  t149 = (v6182 + v5828)
  t150 = (v6206 + v6198)
  t151 = (v6208 + v5647)
  t152 = (v6224 + v6238)
  t153 = zext<?>(v6324)
  t154 = zext<?>(v6385)
  t155 = zext<?>(v6476)
  t156 = zext<?>(v6537)
  t157 = zext<?>(v6568)
  t158 = zext<?>(v6599)
  t159 = zext<?>(v6780)
  t160 = zext<?>(v6871)
  t161 = zext<?>(v6932)
  t162 = zext<?>(v7023)
  t163 = (v6244 + v6238)
  t164 = (v7046 & 0xfffffffffffffff0)
  t165 = (v7057 - 0x8)
  t166 = (v7076 + v7074)
  t167 = (v7097 + v7074)
  t168 = (v7078 + 0x140003dc3)
  t169 = (v7126 + v7118)
  t170 = (v7064 - 0x8)
  t171 = (v7138 - 0xc0)
  t172 = (v7177 ^ v7175)
  t173 = (0xffffffffffffff80 + v7150)
  t174 = (v7186 - v7173)
  t175 = (v7196 - v7179)
  t176 = (v7206 + v7198)
  t177 = concat(extract<63:8>(v5878), ((v7220 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((v7301 == 1) ? 0x1 : 0x0))
  t181 = (v7320 | v7247)
  t182 = (v7208 * v7322)
  t183 = (v7179 + v7173)
  t184 = (v7335 + v7329)
  t185 = (v7431 ^ v7175)
  t186 = (v7440 - v7433)
  t187 = (v7450 + v7442)
  t188 = (v7462 + v7433)
  t189 = (v7478 ^ v7175)
  t190 = (v7487 + v7480)
  t191 = (v7452 * v7322)
  t192 = (v7523 ^ v7175)
  t193 = (v7532 - v7545)
  t194 = (v7566 - v7545)
  t195 = (v7545 - v7366)
  t196 = (v7576 - v7525)
  t197 = (v7592 + v7584)
  t198 = (v7594 * v7322)
  t199 = (v7525 + v7366)
  t200 = (v7606 + v7602)
  t201 = (v7622 ^ v7175)
  t202 = (v7547 + v7624)
  t203 = (v7639 + v7631)
  t204 = (v7641 * v7277)
  t205 = (v7568 - v7649)
  t206 = (v7653 * v7661)
  t207 = (v7663 + v7649)
  t208 = concat(0x0, (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0))
  t209 = (v7709 ^ v7175)
  t210 = (v7718 ^ v7175)
  t211 = (v7720 - v7366)
  t212 = (v7749 - v7711)
  t213 = (v7765 + v7757)
  t214 = (v7711 + v7366)
  t215 = (v7783 + v7775)
  t216 = (v7767 * v7661)
  t217 = (v7785 + v7793)
  t218 = (v7816 ^ v7175)
  t219 = (v7188 - v7818)
  t220 = (v7833 + v7825)
  t221 = concat(extract<63:8>(v5878), (((v7220 == 1) ? 0x1 : 0x0) | (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0)))
  t222 = zext<?>(v7864)
  t223 = (v7865 * v7835)
  t224 = (v7818 + v7333)
  t225 = (v7871 + v7867)
  t226 = (v7902 ^ v7898)
  t227 = (v7904 * v7898)
  t228 = (v7915 >> 0x3c)
  t229 = (v7924 >> 0x20)
  t230 = (v7926 >> (zext<64>(extract<7:0>(v7917)) & 0x3f))
  t231 = (v7942 ^ v7940)
  t232 = (v7944 * v7940)
  t233 = (v7955 >> 0x3c)
  t234 = (v7964 >> 0x20)
  t235 = (v7966 >> (zext<64>(extract<7:0>(v7957)) & 0x3f))
  t236 = (v7933 ^ v7911)
  t237 = (v7980 * v7898)
  t238 = (v7973 ^ v7951)
  t239 = (v7991 * v7940)
  t240 = (v7987 ^ v7998)
  t241 = (v8009 + v8002)
  t242 = (v8021 ^ v8019)
  t243 = (v8023 * v8019)
  t244 = (v8034 >> 0x3c)
  t245 = (v8043 >> 0x20)
  t246 = (v8045 >> (zext<64>(extract<7:0>(v8036)) & 0x3f))
  t247 = (v8052 ^ v8030)
  t248 = (v8059 * v8019)
  t249 = (v8066 ^ v7998)
  t250 = (v8077 ^ v8070)
  t251 = (v8088 ^ v8086)
  t252 = (v8090 * v8086)
  t253 = (v8101 >> 0x3c)
  t254 = (v8110 >> 0x20)
  t255 = (v8112 >> (zext<64>(extract<7:0>(v8103)) & 0x3f))
  t256 = (v8119 ^ v8097)
  t257 = (v8126 * v8086)
  t258 = (v8133 ^ v7998)
  t259 = (v8144 ^ v8137)
  t260 = (v7667 + v7150)
  t261 = (v8153 + 0xffffffffffffff80)
  t262 = -(v7667)
  t263 = (v8163 * v7850)
  t264 = (v8146 | v8079)
  t265 = concat(0x0, ((v8187 == 1) ? 0x1 : 0x0))
  t266 = (v8193 ^ v8191)
  t267 = (v8195 * v8191)
  t268 = (v8206 >> 0x3c)
  t269 = (v8215 >> 0x20)
  t270 = (v8217 >> (zext<64>(extract<7:0>(v8208)) & 0x3f))
  t271 = (v8224 ^ v8202)
  t272 = (v8231 * v8191)
  t273 = (v8238 ^ v7998)
  t274 = concat(0x0, ((v8264 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v8268)
  t276 = (v8269 * v8011)
  t277 = (v8284 ^ v8280)
  t278 = (v8286 * v8280)
  t279 = (v8297 >> 0x3c)
  t280 = (v8306 >> 0x20)
  t281 = (v8308 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t282 = (v8324 ^ v8322)
  t283 = (v8328 * v8322)
  t284 = (v8339 >> 0x3c)
  t285 = (v8348 >> 0x20)
  t286 = (v8350 >> (zext<64>(extract<7:0>(v8341)) & 0x3f))
  t287 = (v8315 ^ v8293)
  t288 = (v8364 * v8280)
  t289 = (v8357 ^ v8335)
  t290 = (v8375 * v8322)
  t291 = (v8382 ^ v8371)
  t292 = (v8393 ^ v8386)
  t293 = (v8404 ^ v8402)
  t294 = (v8406 * v8402)
  t295 = (v8417 >> 0x3c)
  t296 = (v8426 >> 0x20)
  t297 = (v8428 >> (zext<64>(extract<7:0>(v8419)) & 0x3f))
  t298 = (v8435 ^ v8413)
  t299 = (v8442 * v8402)
  t300 = (v8449 ^ v8371)
  t301 = (v8460 ^ v8453)
  t302 = zext<?>(v8471)
  t303 = zext<?>(v8476)
  t304 = (v8495 - v8276)
  t305 = (v8497 * v8477)
  t306 = (v8462 | v8395)
  t307 = concat(extract<63:8>(v8395), ((v8514 == 1) ? 0x1 : 0x0))
  t308 = (v8520 ^ v8518)
  t309 = (v8522 * v8518)
  t310 = (v8533 >> 0x3c)
  t311 = (v8542 >> 0x20)
  t312 = (v8544 >> (zext<64>(extract<7:0>(v8535)) & 0x3f))
  t313 = (v8551 ^ v8529)
  t314 = (v8558 * v8518)
  t315 = concat(0x0, ((((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)))
  t316 = (v8565 ^ v8371)
  t317 = concat(0x0, ((v8598 == 1) ? 0x1 : 0x0))
  t318 = (v8606 ^ v8604)
  t319 = (v8608 * v8604)
  t320 = (v8619 >> 0x3c)
  t321 = (v8628 >> 0x20)
  t322 = (v8630 >> (zext<64>(extract<7:0>(v8621)) & 0x3f))
  t323 = zext<?>(v8645)
  t324 = zext<?>(v8648)
  t325 = (v8637 ^ v8615)
  t326 = (v8667 * v8604)
  t327 = (v8674 ^ v8371)
  t328 = (v8505 + v8276)
  t329 = (v8704 - v8696)
  t330 = (v8714 + v8706)
  t331 = (v8716 * v8649)
  t332 = (v8724 + v8696)
  t333 = (v8738 ^ v8736)
  t334 = (v8740 * v8736)
  t335 = (v8751 >> 0x3c)
  t336 = (v8760 >> 0x20)
  t337 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
  t338 = (v8778 ^ v8776)
  t339 = (v8780 * v8776)
  t340 = (v8791 >> 0x3c)
  t341 = (v8800 >> 0x20)
  t342 = (v8802 >> (zext<64>(extract<7:0>(v8793)) & 0x3f))
  t343 = (v8769 ^ v8747)
  t344 = (v8816 * v8736)
  t345 = (v8809 ^ v8787)
  t346 = (v8827 * v8776)
  t347 = (v8823 ^ v8834)
  t348 = (v8845 ^ v8838)
  t349 = (v8856 ^ v8854)
  t350 = (v8860 * v8854)
  t351 = (v8871 >> 0x3c)
  t352 = (v8880 >> 0x20)
  t353 = (v8882 >> (zext<64>(extract<7:0>(v8873)) & 0x3f))
  t354 = (v8889 ^ v8867)
  t355 = (v8896 * v8854)
  t356 = (v8903 ^ v8834)
  t357 = (v8914 ^ v8907)
  t358 = zext<?>(v8923)
  t359 = concat(extract<63:8>(v8924), (extract<7:0>(v8469) & (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0)))
  t360 = (v8937 - v8728)
  t361 = zext<?>(v8948)
  t362 = (v8939 * v8949)
  t363 = (v8916 | v8847)
  t364 = concat(extract<63:8>(v8924), ((v8971 == 1) ? 0x1 : 0x0))
  t365 = (v8977 ^ v8975)
  t366 = (v8979 * v8975)
  t367 = (v8990 >> 0x3c)
  t368 = (v8999 >> 0x20)
  t369 = (v9001 >> (zext<64>(extract<7:0>(v8992)) & 0x3f))
  t370 = concat(extract<63:8>(v8924), (((v8971 == 1) ? 0x1 : 0x0) & (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0)))
  t371 = (v9008 ^ v8986)
  t372 = (v9035 * v8975)
  t373 = (v9042 ^ v8834)
  t374 = concat(0x0, ((v9061 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v9068)
  t376 = zext<?>(v9071)
  t377 = (v9094 ^ v9092)
  t378 = (v9096 * v9092)
  t379 = (v9107 >> 0x3c)
  t380 = (v9116 >> 0x20)
  t381 = (v9118 >> (zext<64>(extract<7:0>(v9109)) & 0x3f))
  t382 = (v9125 ^ v9103)
  t383 = (v9132 * v9092)
  t384 = (v9139 ^ v8834)
  t385 = (v9161 - v8728)
  t386 = (v9163 - v8962)
  t387 = (v9179 + v9171)
  t388 = (v9193 ^ v9189)
  t389 = (v9195 * v9189)
  t390 = (v9206 >> 0x3c)
  t391 = (v9215 >> 0x20)
  t392 = (v9217 >> (zext<64>(extract<7:0>(v9208)) & 0x3f))
  t393 = (v9224 ^ v9202)
  t394 = (v9240 ^ v9238)
  t395 = (v9242 * v9238)
  t396 = (v9253 >> 0x3c)
  t397 = (v9262 >> 0x20)
  t398 = (v9264 >> (zext<64>(extract<7:0>(v9255)) & 0x3f))
  t399 = (v9231 * v9189)
  t400 = (v9271 ^ v9249)
  t401 = (v9282 * v9238)
  t402 = (v9289 ^ v9278)
  t403 = (v9302 ^ v9300)
  t404 = (v9304 * v9300)
  t405 = (v9315 >> 0x3c)
  t406 = (v9324 >> 0x20)
  t407 = (v9326 >> (zext<64>(extract<7:0>(v9317)) & 0x3f))
  t408 = (v9340 ^ v9293)
  t409 = (v9333 ^ v9311)
  t410 = (v9349 * v9300)
  t411 = (v9356 ^ v9278)
  t412 = (v9367 ^ v9360)
  t413 = (v9181 * v9079)
  t414 = zext<?>(v9380)
  t415 = concat(extract<63:8>(v9381), (extract<7:0>(v8926) & (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0)))
  t416 = (v8962 + v9376)
  t417 = (v9392 + v8728)
  t418 = (v9402 - v9394)
  t419 = zext<?>(v9413)
  t420 = (v9404 * v9414)
  t421 = (v9369 | v9342)
  t422 = concat(extract<63:8>(v9431), ((v9436 == 1) ? 0x1 : 0x0))
  t423 = concat(extract<63:8>(v9431), (((v9436 == 1) ? 0x1 : 0x0) & (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0)))
  t424 = (v9449 ^ v9447)
  t425 = (v9451 * v9447)
  t426 = (v9462 >> 0x3c)
  t427 = (v9471 >> 0x20)
  t428 = (v9473 >> (zext<64>(extract<7:0>(v9464)) & 0x3f))
  t429 = (v9480 ^ v9458)
  t430 = (v9487 * v9447)
  t431 = (v9494 ^ v9278)
  t432 = concat(0x0, ((v9520 == 1) ? 0x1 : 0x0))
  t433 = (v9526 + v9015)
  t434 = zext<?>(v9550)
  t435 = zext<?>(v9553)
  t436 = (v9563 ^ v9561)
  t437 = (v9565 * v9561)
  t438 = (v9576 >> 0x3c)
  t439 = (v9585 >> 0x20)
  t440 = (v9587 >> (zext<64>(extract<7:0>(v9578)) & 0x3f))
  t441 = (v9594 ^ v9572)
  t442 = (v9601 * v9561)
  t443 = (v9608 ^ v9278)
  t444 = (v9619 - v9621)
  t445 = (v9623 + v9612)
  t446 = (v9612 - v8728)
  t447 = (v9641 - v8962)
  t448 = (v9649 - v9376)
  t449 = (v9657 - v9427)
  t450 = (v9673 + v9665)
  t451 = (v9394 + v9683)
  t452 = (v9685 + v9427)
  t453 = (v9675 * v9554)
  t454 = (v9693 + v9701)
  t455 = (v9724 ^ v8926)
  t456 = (v9735 - v9728)
  t457 = (v9745 + v9737)
  t458 = (v9755 ^ v8926)
  t459 = (v9764 ^ v8926)
  t460 = (v9784 ^ v8926)
  t461 = (v9793 ^ v8926)
  t462 = concat(extract<63:8>(v9726), ~(extract<7:0>(v9726)))
  t463 = zext<?>(v9805)
  t464 = zext<?>(v9808)
  t465 = (v9809 | v7307)
  t466 = (v9795 - v9683)
  t467 = (v9823 - v9621)
  t468 = (v9839 + v9831)
  t469 = (v9816 | v9849)
  t470 = (v9849 | v9858)
  t471 = (v9841 * v9860)
  t472 = (v9631 - v9878)
  t473 = (v9890 + v9882)
  t474 = (v9892 * v9900)
  t475 = (v9633 - v9878)
  t476 = (v9917 - v9902)
  t477 = (v9933 + v9925)
  t478 = (v9935 * v9554)
  t479 = (v9958 | v9900)
  t480 = (v9967 + v9728)
  t481 = (v9851 | v9858)
  t482 = (v9977 | v9960)
  t483 = (v9984 | v8649)
  t484 = (v9747 * v9991)
  t485 = (v9969 + v9998)
  t486 = (v10012 + v10010)
  t487 = (v10014 + 0x2e8b4)
  t488 = (v10069 * v10077)
  t489 = (v10085 - v10079)
  t490 = (v10120 * v10122)
  t491 = (v9786 - v10124)
  t492 = (v10147 + v10139)
  t493 = (v10159 * v10077)
  t494 = (v10010 + v10167)
  t495 = (v10171 * v10179)
  t496 = (v10167 - v10181)
  t497 = (v10193 + v10185)
  t498 = (v10195 * v10122)
  t499 = (v10185 - v10203)
  t500 = (v10217 + v10215)
  t501 = (v10149 * v9960)
  t502 = (v10219 * v9960)
  t503 = (v9960 | v10122)
  t504 = (v10235 | v10179)
  t505 = (v10242 * v10112)
  t506 = (v10249 + v10093)
  t507 = (v10274 - v10272)
  t508 = (v10276 - v9757)
  t509 = (v10294 + v10292)
  t510 = (v9757 + v10272)
  t511 = (v10312 + v10304)
  t512 = (v10296 * v9991)
  t513 = (v10314 + v10322)
  t514 = (v10345 - v10347)
  t515 = (v10357 + v10349)
  t516 = (v10359 * v9991)
  t517 = (v10371 + v10347)
  t518 = (v10373 + v10367)
  t519 = (v10400 + v10124)
  t520 = (v10402 + v10227)
  t521 = (v10431 + v10429)
  t522 = (v10433 + v9878)
  t523 = (v10441 + v9902)
  t524 = (v10459 + v10457)
  t525 = (v10461 + v9943)
  t526 = (v10488 + v9143)
  t527 = (v10490 * v9072)
  t528 = (v10429 + v10502)
  t529 = (v10514 + v10512)
  t530 = (v10516 + v10498)
  t531 = (v10543 * v8477)
  t532 = (v10545 + v10502)
  t533 = (v10549 + v10181)
  t534 = (v10557 + v10203)
  t535 = (v10565 + v10231)
  t536 = (v10581 + v10573)
  t537 = (v10583 + v10022)
  t538 = (v7152 + 0xc0)
  t539 = (v10601 + 0x8)
  t540 = (v10613 - 0x8)
  t541 = (v10615 + 0x8)
  t542 = (0x1c0 + v10690)
  t543 = (v10691 + 0x8)
  t544 = extract<63:56>(v2048)
  t545 = extract<55:48>(v2048)
  t546 = extract<47:40>(v2048)
  t547 = extract<39:32>(v2048)
  t548 = extract<31:24>(v2048)
  t549 = extract<23:16>(v2048)
  t550 = extract<15:8>(v2048)
  t551 = extract<63:56>(v2050)
  t552 = extract<55:48>(v2050)
  t553 = extract<47:40>(v2050)
  t554 = extract<39:32>(v2050)
  t555 = extract<31:24>(v2050)
  t556 = extract<23:16>(v2050)
  t557 = extract<15:8>(v2050)
  t558 = extract<63:56>(v2054)
  t559 = extract<55:48>(v2054)
  t560 = extract<47:40>(v2054)
  t561 = extract<39:32>(v2054)
  t562 = extract<31:24>(v2054)
  t563 = extract<23:16>(v2054)
  t564 = extract<15:8>(v2054)
  t565 = extract<63:56>(v2058)
  t566 = extract<55:48>(v2058)
  t567 = extract<47:40>(v2058)
  t568 = extract<39:32>(v2058)
  t569 = extract<31:24>(v2058)
  t570 = extract<23:16>(v2058)
  t571 = extract<15:8>(v2058)
  t572 = extract<63:56>(v2056)
  t573 = extract<55:48>(v2056)
  t574 = extract<47:40>(v2056)
  t575 = extract<39:32>(v2056)
  t576 = extract<31:24>(v2056)
  t577 = extract<23:16>(v2056)
  t578 = extract<15:8>(v2056)
  t579 = extract<63:56>(v2051)
  t580 = extract<55:48>(v2051)
  t581 = extract<47:40>(v2051)
  t582 = extract<39:32>(v2051)
  t583 = extract<31:24>(v2051)
  t584 = extract<23:16>(v2051)
  t585 = extract<15:8>(v2051)
  t586 = extract<63:56>(v2053)
  t587 = extract<55:48>(v2053)
  t588 = extract<47:40>(v2053)
  t589 = extract<39:32>(v2053)
  t590 = extract<31:24>(v2053)
  t591 = extract<23:16>(v2053)
  t592 = extract<15:8>(v2053)
  t593 = extract<63:56>(v2055)
  t594 = extract<55:48>(v2055)
  t595 = extract<47:40>(v2055)
  t596 = extract<39:32>(v2055)
  t597 = extract<31:24>(v2055)
  t598 = extract<23:16>(v2055)
  t599 = extract<15:8>(v2055)
  t600 = extract<63:56>(v2057)
  t601 = extract<55:48>(v2057)
  t602 = extract<47:40>(v2057)
  t603 = extract<39:32>(v2057)
  t604 = extract<31:24>(v2057)
  t605 = extract<23:16>(v2057)
  t606 = extract<15:8>(v2057)
  t607 = extract<63:56>(v2403)
  t608 = extract<55:48>(v2403)
  t609 = extract<47:40>(v2403)
  t610 = extract<39:32>(v2403)
  t611 = extract<31:24>(v2403)
  t612 = extract<23:16>(v2403)
  t613 = extract<15:8>(v2403)
  t614 = extract<63:56>(v2059)
  t615 = extract<55:48>(v2059)
  t616 = extract<47:40>(v2059)
  t617 = extract<39:32>(v2059)
  t618 = extract<31:24>(v2059)
  t619 = extract<23:16>(v2059)
  t620 = extract<15:8>(v2059)
  t621 = extract<63:56>(v2049)
  t622 = extract<55:48>(v2049)
  t623 = extract<47:40>(v2049)
  t624 = extract<39:32>(v2049)
  t625 = extract<31:24>(v2049)
  t626 = extract<23:16>(v2049)
  t627 = extract<15:8>(v2049)
  t628 = extract<63:56>(v2996)
  t629 = extract<55:48>(v2996)
  t630 = extract<47:40>(v2996)
  t631 = extract<39:32>(v2996)
  t632 = extract<31:24>(v2996)
  t633 = extract<23:16>(v2996)
  t634 = extract<15:8>(v2996)
  t635 = extract<63:56>(v3026)
  t636 = extract<55:48>(v3026)
  t637 = extract<47:40>(v3026)
  t638 = extract<39:32>(v3026)
  t639 = extract<31:24>(v3026)
  t640 = extract<23:16>(v3026)
  t641 = extract<15:8>(v3026)
  t642 = extract<63:56>(v3009)
  t643 = extract<55:48>(v3009)
  t644 = extract<47:40>(v3009)
  t645 = extract<39:32>(v3009)
  t646 = extract<31:24>(v3009)
  t647 = extract<23:16>(v3009)
  t648 = extract<15:8>(v3009)
  t649 = (v4216 - v4223)
  t650 = (0x1 & ((v4154 == 1) ? 0x1 : 0x0))
  t651 = zext<?>(v4284)
  t652 = (extract<31:0>(v4242) & v4285)
  t653 = extract<63:56>(v4289)
  t654 = extract<55:48>(v4289)
  t655 = extract<47:40>(v4289)
  t656 = extract<39:32>(v4289)
  t657 = extract<31:24>(v4288)
  t658 = extract<23:16>(v4288)
  t659 = extract<15:8>(v4288)
  t660 = extract<63:56>(v4318)
  t661 = extract<55:48>(v4318)
  t662 = extract<47:40>(v4318)
  t663 = extract<39:32>(v4318)
  t664 = extract<31:24>(v4318)
  t665 = extract<23:16>(v4318)
  t666 = extract<15:8>(v4318)
  t667 = (v5129 - v5136)
  t668 = extract<63:56>(v5333)
  t669 = extract<55:48>(v5333)
  t670 = extract<47:40>(v5333)
  t671 = extract<39:32>(v5333)
  t672 = extract<31:24>(v5333)
  t673 = extract<23:16>(v5333)
  t674 = extract<15:8>(v5333)
  t675 = extract<63:56>(v5647)
  t676 = extract<55:48>(v5647)
  t677 = extract<47:40>(v5647)
  t678 = extract<39:32>(v5647)
  t679 = extract<31:24>(v5647)
  t680 = extract<23:16>(v5647)
  t681 = extract<15:8>(v5647)
  t682 = extract<63:56>(v5627)
  t683 = extract<55:48>(v5627)
  t684 = extract<47:40>(v5627)
  t685 = extract<39:32>(v5627)
  t686 = extract<31:24>(v5627)
  t687 = extract<23:16>(v5627)
  t688 = extract<15:8>(v5627)
  t689 = extract<63:56>(v5878)
  t690 = extract<55:48>(v5878)
  t691 = extract<47:40>(v5878)
  t692 = extract<39:32>(v5878)
  t693 = extract<31:24>(v5878)
  t694 = extract<23:16>(v5878)
  t695 = extract<15:8>(v5878)
  t696 = extract<63:56>(v5951)
  t697 = extract<55:48>(v5951)
  t698 = extract<47:40>(v5951)
  t699 = extract<39:32>(v5951)
  t700 = extract<31:24>(v5951)
  t701 = extract<23:16>(v5951)
  t702 = extract<15:8>(v5951)
  t703 = extract<63:56>(v6006)
  t704 = extract<55:48>(v6006)
  t705 = extract<47:40>(v6006)
  t706 = extract<39:32>(v6006)
  t707 = extract<31:24>(v6006)
  t708 = extract<23:16>(v6006)
  t709 = extract<15:8>(v6006)
  t710 = extract<63:56>(v6094)
  t711 = extract<55:48>(v6094)
  t712 = extract<47:40>(v6094)
  t713 = extract<39:32>(v6094)
  t714 = extract<31:24>(v6094)
  t715 = extract<23:16>(v6094)
  t716 = extract<15:8>(v6094)
  t717 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6015, v6016, v6017, v6018, v6019, v6020, v6021, v6022)
  t718 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t719 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t720 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t721 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5960, v5961, v5962, v5963, v5964, v5965, v5966, v5967)
  t722 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t723 = concat(v5887, v5888, v5889, v5890, v5891, v5892, v5893, v5894, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t724 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t725 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t726 = concat(v5680, v5681, v5682, v5683, v5684, v5685, v5686, v5687, v5669, v5670, v5671, v5672, v5673, v5674, v5675, v5676)
  t727 = extract<63:56>(v7078)
  t728 = extract<55:48>(v7078)
  t729 = extract<47:40>(v7078)
  t730 = extract<39:32>(v7078)
  t731 = extract<31:24>(v7078)
  t732 = extract<23:16>(v7078)
  t733 = extract<15:8>(v7078)
  t734 = extract<63:56>(v7099)
  t735 = extract<55:48>(v7099)
  t736 = extract<47:40>(v7099)
  t737 = extract<39:32>(v7099)
  t738 = extract<31:24>(v7099)
  t739 = extract<23:16>(v7099)
  t740 = extract<15:8>(v7099)
  t741 = extract<63:56>(v6234)
  t742 = extract<55:48>(v6234)
  t743 = extract<47:40>(v6234)
  t744 = extract<39:32>(v6234)
  t745 = extract<31:24>(v6234)
  t746 = extract<23:16>(v6234)
  t747 = extract<15:8>(v6234)
  t748 = extract<63:56>(v7160)
  t749 = extract<55:48>(v7160)
  t750 = extract<47:40>(v7160)
  t751 = extract<39:32>(v7160)
  t752 = extract<31:24>(v7160)
  t753 = extract<23:16>(v7160)
  t754 = extract<15:8>(v7160)
  t755 = (v7175 - v7216)
  t756 = (v7175 - v7228)
  t757 = (v7175 - v7260)
  t758 = (v7175 - v7290)
  t759 = extract<63:56>(v7351)
  t760 = extract<55:48>(v7351)
  t761 = extract<47:40>(v7351)
  t762 = extract<39:32>(v7351)
  t763 = extract<31:24>(v7351)
  t764 = extract<23:16>(v7351)
  t765 = extract<15:8>(v7351)
  t766 = extract<63:56>(v7368)
  t767 = extract<55:48>(v7368)
  t768 = extract<47:40>(v7368)
  t769 = extract<39:32>(v7368)
  t770 = extract<31:24>(v7368)
  t771 = extract<23:16>(v7368)
  t772 = extract<15:8>(v7368)
  t773 = extract<63:56>(v7381)
  t774 = extract<55:48>(v7381)
  t775 = extract<47:40>(v7381)
  t776 = extract<39:32>(v7381)
  t777 = extract<31:24>(v7381)
  t778 = extract<23:16>(v7381)
  t779 = extract<15:8>(v7381)
  t780 = extract<63:56>(v7364)
  t781 = extract<55:48>(v7364)
  t782 = extract<47:40>(v7364)
  t783 = extract<39:32>(v7364)
  t784 = extract<31:24>(v7364)
  t785 = extract<23:16>(v7364)
  t786 = extract<15:8>(v7364)
  t787 = extract<63:56>(v7489)
  t788 = extract<55:48>(v7489)
  t789 = extract<47:40>(v7489)
  t790 = extract<39:32>(v7489)
  t791 = extract<31:24>(v7489)
  t792 = extract<23:16>(v7489)
  t793 = extract<15:8>(v7489)
  t794 = extract<63:56>(v7470)
  t795 = extract<55:48>(v7470)
  t796 = extract<47:40>(v7470)
  t797 = extract<39:32>(v7470)
  t798 = extract<31:24>(v7470)
  t799 = extract<23:16>(v7470)
  t800 = extract<15:8>(v7470)
  t801 = extract<63:56>(v7055)
  t802 = extract<55:48>(v7055)
  t803 = extract<47:40>(v7055)
  t804 = extract<39:32>(v7055)
  t805 = extract<31:24>(v7055)
  t806 = extract<23:16>(v7055)
  t807 = extract<15:8>(v7055)
  t808 = (v7175 - v7675)
  t809 = extract<63:56>(v7175)
  t810 = extract<55:48>(v7175)
  t811 = extract<47:40>(v7175)
  t812 = extract<39:32>(v7175)
  t813 = extract<31:24>(v7175)
  t814 = extract<23:16>(v7175)
  t815 = extract<15:8>(v7175)
  t816 = extract<63:56>(v7797)
  t817 = extract<55:48>(v7797)
  t818 = extract<47:40>(v7797)
  t819 = extract<39:32>(v7797)
  t820 = extract<31:24>(v7797)
  t821 = extract<23:16>(v7797)
  t822 = extract<15:8>(v7797)
  t823 = (((v7220 == 1) ? 0x1 : 0x0) | (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0))
  t824 = zext<?>(v7863)
  t825 = extract<63:56>(v7879)
  t826 = extract<55:48>(v7879)
  t827 = extract<47:40>(v7879)
  t828 = extract<39:32>(v7879)
  t829 = extract<31:24>(v7879)
  t830 = extract<23:16>(v7879)
  t831 = extract<15:8>(v7879)
  t832 = (v8242 - v8249)
  t833 = (extract<31:0>(v8266) & extract<31:0>(v8189))
  t834 = extract<31:0>(v8469)
  t835 = (v8471 & extract<31:0>(v8474))
  t836 = extract<63:56>(v8477)
  t837 = extract<55:48>(v8477)
  t838 = extract<47:40>(v8477)
  t839 = extract<39:32>(v8477)
  t840 = extract<31:24>(v8476)
  t841 = extract<23:16>(v8476)
  t842 = extract<15:8>(v8476)
  t843 = (v8576 - v8583)
  t844 = ((((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0))
  t845 = zext<?>(v8644)
  t846 = (extract<31:0>(v8602) & v8645)
  t847 = extract<63:56>(v8649)
  t848 = extract<55:48>(v8649)
  t849 = extract<47:40>(v8649)
  t850 = extract<39:32>(v8649)
  t851 = extract<31:24>(v8648)
  t852 = extract<23:16>(v8648)
  t853 = extract<15:8>(v8648)
  t854 = extract<63:56>(v8678)
  t855 = extract<55:48>(v8678)
  t856 = extract<47:40>(v8678)
  t857 = extract<39:32>(v8678)
  t858 = extract<31:24>(v8678)
  t859 = extract<23:16>(v8678)
  t860 = extract<15:8>(v8678)
  t861 = (extract<7:0>(v8469) & (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t862 = zext<?>(v8947)
  t863 = extract<63:56>(v8949)
  t864 = extract<55:48>(v8949)
  t865 = extract<47:40>(v8949)
  t866 = extract<39:32>(v8949)
  t867 = extract<31:24>(v8948)
  t868 = extract<23:16>(v8948)
  t869 = extract<15:8>(v8948)
  t870 = extract<63:56>(v9015)
  t871 = extract<55:48>(v9015)
  t872 = extract<47:40>(v9015)
  t873 = extract<39:32>(v9015)
  t874 = extract<31:24>(v9015)
  t875 = extract<23:16>(v9015)
  t876 = extract<15:8>(v9015)
  t877 = (v9046 - v9053)
  t878 = (((v8971 == 1) ? 0x1 : 0x0) & (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t879 = zext<?>(v9067)
  t880 = (extract<31:0>(v9065) & v9068)
  t881 = extract<63:56>(v9072)
  t882 = extract<55:48>(v9072)
  t883 = extract<47:40>(v9072)
  t884 = extract<39:32>(v9072)
  t885 = extract<31:24>(v9071)
  t886 = extract<23:16>(v9071)
  t887 = extract<15:8>(v9071)
  t888 = extract<63:56>(v9143)
  t889 = extract<55:48>(v9143)
  t890 = extract<47:40>(v9143)
  t891 = extract<39:32>(v9143)
  t892 = extract<31:24>(v9143)
  t893 = extract<23:16>(v9143)
  t894 = extract<15:8>(v9143)
  t895 = extract<31:0>(v8926)
  t896 = (extract<7:0>(v8926) & (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0))
  t897 = zext<?>(v9412)
  t898 = extract<63:56>(v9414)
  t899 = extract<55:48>(v9414)
  t900 = extract<47:40>(v9414)
  t901 = extract<39:32>(v9414)
  t902 = extract<31:24>(v9413)
  t903 = extract<23:16>(v9413)
  t904 = extract<15:8>(v9413)
  t905 = (v9498 - v9505)
  t906 = extract<63:56>(v9530)
  t907 = extract<55:48>(v9530)
  t908 = extract<47:40>(v9530)
  t909 = extract<39:32>(v9530)
  t910 = extract<31:24>(v9530)
  t911 = extract<23:16>(v9530)
  t912 = extract<15:8>(v9530)
  t913 = (((v9436 == 1) ? 0x1 : 0x0) & (((~(v7686) & ~(v7690)) == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v9549)
  t915 = (extract<31:0>(v9522) & v9550)
  t916 = extract<63:56>(v9705)
  t917 = extract<55:48>(v9705)
  t918 = extract<47:40>(v9705)
  t919 = extract<39:32>(v9705)
  t920 = extract<31:24>(v9705)
  t921 = extract<23:16>(v9705)
  t922 = extract<15:8>(v9705)
  t923 = extract<63:56>(v9766)
  t924 = extract<55:48>(v9766)
  t925 = extract<47:40>(v9766)
  t926 = extract<39:32>(v9766)
  t927 = extract<31:24>(v9766)
  t928 = extract<23:16>(v9766)
  t929 = extract<15:8>(v9766)
  t930 = ~(extract<7:0>(v9726))
  t931 = zext<?>(v9804)
  t932 = (v9805 & 0x1)
  t933 = extract<63:56>(v9860)
  t934 = extract<55:48>(v9860)
  t935 = extract<47:40>(v9860)
  t936 = extract<39:32>(v9860)
  t937 = extract<31:24>(v9860)
  t938 = extract<23:16>(v9860)
  t939 = extract<15:8>(v9860)
  t940 = extract<63:56>(v9902)
  t941 = extract<55:48>(v9902)
  t942 = extract<47:40>(v9902)
  t943 = extract<39:32>(v9902)
  t944 = extract<31:24>(v9902)
  t945 = extract<23:16>(v9902)
  t946 = extract<15:8>(v9902)
  t947 = extract<63:56>(v9943)
  t948 = extract<55:48>(v9943)
  t949 = extract<47:40>(v9943)
  t950 = extract<39:32>(v9943)
  t951 = extract<31:24>(v9943)
  t952 = extract<23:16>(v9943)
  t953 = extract<15:8>(v9943)
  t954 = extract<63:56>(v10022)
  t955 = extract<55:48>(v10022)
  t956 = extract<47:40>(v10022)
  t957 = extract<39:32>(v10022)
  t958 = extract<31:24>(v10022)
  t959 = extract<23:16>(v10022)
  t960 = extract<15:8>(v10022)
  t961 = extract<63:56>(v10002)
  t962 = extract<55:48>(v10002)
  t963 = extract<47:40>(v10002)
  t964 = extract<39:32>(v10002)
  t965 = extract<31:24>(v10002)
  t966 = extract<23:16>(v10002)
  t967 = extract<15:8>(v10002)
  t968 = extract<63:56>(v10093)
  t969 = extract<55:48>(v10093)
  t970 = extract<47:40>(v10093)
  t971 = extract<39:32>(v10093)
  t972 = extract<31:24>(v10093)
  t973 = extract<23:16>(v10093)
  t974 = extract<15:8>(v10093)
  t975 = extract<63:56>(v10124)
  t976 = extract<55:48>(v10124)
  t977 = extract<47:40>(v10124)
  t978 = extract<39:32>(v10124)
  t979 = extract<31:24>(v10124)
  t980 = extract<23:16>(v10124)
  t981 = extract<15:8>(v10124)
  t982 = extract<63:56>(v10253)
  t983 = extract<55:48>(v10253)
  t984 = extract<47:40>(v10253)
  t985 = extract<39:32>(v10253)
  t986 = extract<31:24>(v10253)
  t987 = extract<23:16>(v10253)
  t988 = extract<15:8>(v10253)
  t989 = extract<63:56>(v10326)
  t990 = extract<55:48>(v10326)
  t991 = extract<47:40>(v10326)
  t992 = extract<39:32>(v10326)
  t993 = extract<31:24>(v10326)
  t994 = extract<23:16>(v10326)
  t995 = extract<15:8>(v10326)
  t996 = extract<63:56>(v10381)
  t997 = extract<55:48>(v10381)
  t998 = extract<47:40>(v10381)
  t999 = extract<39:32>(v10381)
  t1000 = extract<31:24>(v10381)
  t1001 = extract<23:16>(v10381)
  t1002 = extract<15:8>(v10381)
  t1003 = extract<63:56>(v10410)
  t1004 = extract<55:48>(v10410)
  t1005 = extract<47:40>(v10410)
  t1006 = extract<39:32>(v10410)
  t1007 = extract<31:24>(v10410)
  t1008 = extract<23:16>(v10410)
  t1009 = extract<15:8>(v10410)
  t1010 = extract<63:56>(v10469)
  t1011 = extract<55:48>(v10469)
  t1012 = extract<47:40>(v10469)
  t1013 = extract<39:32>(v10469)
  t1014 = extract<31:24>(v10469)
  t1015 = extract<23:16>(v10469)
  t1016 = extract<15:8>(v10469)
  t1017 = extract<63:56>(v10524)
  t1018 = extract<55:48>(v10524)
  t1019 = extract<47:40>(v10524)
  t1020 = extract<39:32>(v10524)
  t1021 = extract<31:24>(v10524)
  t1022 = extract<23:16>(v10524)
  t1023 = extract<15:8>(v10524)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14297f846: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411ad65a: mov rbp, rsp
    rbp = v2783;

    // 0x1411ad664: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411ad66c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1411ad674: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x1411ad690: mov rdx, r15
    rdx = v2833;

    // 0x1411ad6b0: setb r13b
    r13 = t1;

    // 0x1411ad6c6: mov rdx, rax
    rdx = v2890;

    // 0x1411ad6fb: mov rsi, rax
    rsi = v2952;

    // 0x1411ad6fe: or rsi, rdx
    rsi = v2892;

    // 0x1411ad701: imul r8, rsi
    r8 = v2853;

    // 0x1411ad705: mov r14, r9
    r14 = v2818;

    // 0x1411ad70e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411ad717: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1411ad71f: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1411ad727: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411ad733: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1411ad73f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x1411ad76d: mov r8, r15
    r8 = v2833;

    // 0x1411ad7aa: imul r9, rsi
    r9 = v3097;

    // 0x1411ad7c6: mov r8, r14
    r8 = v2978;

    // 0x1411ad7de: mov r12, rdx
    r12 = v3009;

    // 0x1411ad7e1: sub r12, rax
    r12 = t2;

    // 0x1411ad7f7: imul r9, rsi
    r9 = v3239;

    // 0x1411ad81e: imul rax, r11
    rax = v3286;

    // 0x1411ad822: sub r12, rax
    r12 = t3;

    // 0x1411ad825: mov r9, qword ptr [rbp - 8]
    r9 = v2890;

    // 0x1411ad829: imul r12, r9
    r12 = v3298;

    // 0x1411ad82d: add r12, rax
    r12 = t4;

    // 0x1411ad842: mov r8, rdx
    r8 = v3337;

    // 0x1411ad89b: imul rdi, r9
    rdi = v3412;

    // 0x1411ad8c3: or r13b, r8b
    r13 = t1;

    // 0x1411ad8c6: mov r15, r8
    r15 = v3339;

    // 0x1411ad8d8: add rdx, rcx
    rdx = v3514;

    // 0x1411ad8e9: mov r10, qword ptr [rbp - 0x50]
    r10 = v3013;

    // 0x1411ad8ed: mov r8, r10
    r8 = v3543;

    // 0x1411ad8f0: xor r8, rsi
    r8 = v3541;

    // 0x1411ad8f7: mov rcx, r8
    rcx = v3554;

    // 0x1411ad8fe: mov rdi, r8
    rdi = v3554;

    // 0x1411ad912: mov rbx, r10
    rbx = v3543;

    // 0x1411ad915: xor rbx, r9
    rbx = v3583;

    // 0x1411ad91c: mov rcx, rbx
    rcx = v3594;

    // 0x1411ad923: mov rdx, rbx
    rdx = v3594;

    // 0x1411ad955: mov r8, r10
    r8 = v3543;

    // 0x1411ad958: xor r8, rdi
    r8 = v3662;

    // 0x1411ad95f: mov rcx, r8
    rcx = v3673;

    // 0x1411ad966: mov r9, r8
    r9 = v3673;

    // 0x1411ad991: mov r9, r10
    r9 = v3543;

    // 0x1411ad994: xor r9, rdi
    r9 = v3729;

    // 0x1411ad99b: mov rcx, r9
    rcx = v3740;

    // 0x1411ad9a2: mov rbx, r9
    rbx = v3740;

    // 0x1411ad9c3: lea rdi, [r12 + rbp]
    rdi = t5;

    // 0x1411ad9c7: add rdi, -0x80
    rdi = t6;

    // 0x1411ad9cb: neg r12
    r12 = t7;

    // 0x1411ad9e4: mov r9, r10
    r9 = v3543;

    // 0x1411ad9e7: xor r9, r8
    r9 = v3834;

    // 0x1411ad9ee: mov rcx, r9
    rcx = v3845;

    // 0x1411ad9f5: mov r14, r9
    r14 = v3845;

    // 0x1411ada2e: mov r13, qword ptr [rbp - 0x68]
    r13 = v3026;

    // 0x1411ada32: mov r9, r13
    r9 = v3924;

    // 0x1411ada35: xor r9, rsi
    r9 = t8;

    // 0x1411ada38: imul r9, rsi
    r9 = t9;

    // 0x1411ada3c: mov rcx, r9
    rcx = v3935;

    // 0x1411ada3f: shr rcx, 0x3c
    rcx = t10;

    // 0x1411ada43: mov rdx, r9
    rdx = v3935;

    // 0x1411ada46: shr rdx, 0x20
    rdx = t11;

    // 0x1411ada4a: shr rdx, cl
    rdx = t12;

    // 0x1411ada57: mov r14, r13
    r14 = v3924;

    // 0x1411ada5a: mov r11, r13
    r11 = v3924;

    // 0x1411ada5d: xor r14, rbx
    r14 = t13;

    // 0x1411ada60: imul r14, rbx
    r14 = t14;

    // 0x1411ada64: mov rcx, r14
    rcx = v3977;

    // 0x1411ada67: shr rcx, 0x3c
    rcx = t15;

    // 0x1411ada6b: mov r13, r14
    r13 = v3977;

    // 0x1411ada6e: shr r13, 0x20
    r13 = t16;

    // 0x1411ada72: shr r13, cl
    r13 = t17;

    // 0x1411ada75: xor rdx, r9
    rdx = t18;

    // 0x1411ada78: imul rdx, rsi
    rdx = t19;

    // 0x1411ada7c: xor r13, r14
    r13 = t20;

    // 0x1411ada7f: imul r13, rbx
    r13 = t21;

    // 0x1411ada83: xor r13, rdx
    r13 = t22;

    // 0x1411ada90: xor rsi, r13
    rsi = t23;

    // 0x1411ada9d: mov rbx, r11
    rbx = v3968;

    // 0x1411adaa0: xor rbx, r9
    rbx = t24;

    // 0x1411adaa3: imul rbx, r9
    rbx = t25;

    // 0x1411adaa7: mov rcx, rbx
    rcx = v4055;

    // 0x1411adaaa: shr rcx, 0x3c
    rcx = t26;

    // 0x1411adaae: mov r14, rbx
    r14 = v4055;

    // 0x1411adab1: shr r14, 0x20
    r14 = t27;

    // 0x1411adab5: shr r14, cl
    r14 = t28;

    // 0x1411adab8: xor r14, rbx
    r14 = t29;

    // 0x1411adabb: imul r14, r9
    r14 = t30;

    // 0x1411adabf: xor r14, rdx
    r14 = t31;

    // 0x1411adacc: xor rcx, r14
    rcx = t32;

    // 0x1411adacf: mov rax, qword ptr [rbp - 0x90]
    rax = v2820;

    // 0x1411adad9: mov r15, qword ptr [rbp - 0x10]
    r15 = v2922;

    // 0x1411adaee: sub rbx, r8
    rbx = v4135;

    // 0x1411adaf1: imul rbx, r9
    rbx = v4137;

    // 0x1411adaf5: or rcx, rsi
    rcx = t33;

    // 0x1411adaf8: sete sil
    rsi = t34;

    // 0x1411adb06: mov r14, r11
    r14 = v3968;

    // 0x1411adb09: xor r14, r9
    r14 = t35;

    // 0x1411adb0c: imul r14, r9
    r14 = t36;

    // 0x1411adb10: mov rcx, r14
    rcx = v4169;

    // 0x1411adb13: shr rcx, 0x3c
    rcx = t37;

    // 0x1411adb17: mov r13, r14
    r13 = v4169;

    // 0x1411adb1a: shr r13, 0x20
    r13 = t38;

    // 0x1411adb1e: shr r13, cl
    r13 = t39;

    // 0x1411adb21: xor r13, r14
    r13 = t40;

    // 0x1411adb24: imul r13, r9
    r13 = t41;

    // 0x1411adb28: and r15b, sil
    r15 = t42;

    // 0x1411adb2b: xor r13, rdx
    r13 = t43;

    // 0x1411adb3d: sete sil
    rsi = t44;

    // 0x1411adb41: mov r14, rsi
    r14 = v4240;

    // 0x1411adb4e: mov r9, r11
    r9 = v3968;

    // 0x1411adb51: xor r9, rsi
    r9 = t45;

    // 0x1411adb54: imul r9, rsi
    r9 = t46;

    // 0x1411adb58: mov rcx, r9
    rcx = v4255;

    // 0x1411adb5b: shr rcx, 0x3c
    rcx = t47;

    // 0x1411adb5f: mov r11, r9
    r11 = v4255;

    // 0x1411adb62: shr r11, 0x20
    r11 = t48;

    // 0x1411adb66: shr r11, cl
    r11 = t49;

    // 0x1411adb69: movzx ecx, r15b
    rcx = t50;

    // 0x1411adb6d: and r14d, ecx
    r14 = t51;

    // 0x1411adb74: xor r11, r9
    r11 = t52;

    // 0x1411adb77: imul r11, rsi
    r11 = t53;

    // 0x1411adb7b: xor r11, rdx
    r11 = t54;

    // 0x1411adb82: add rbx, r8
    rbx = v4145;

    // 0x1411adb85: mov rcx, r11
    rcx = v4318;

    // 0x1411adb88: sub rcx, rbx
    rcx = t55;

    // 0x1411adb95: add r11, rcx
    r11 = t56;

    // 0x1411adb98: imul r11, r14
    r11 = t57;

    // 0x1411adb9c: add r11, rbx
    r11 = t58;

    // 0x1411adba9: mov r9, r10
    r9 = v3543;

    // 0x1411adbac: xor r9, r8
    r9 = v4376;

    // 0x1411adbb3: mov rcx, r9
    rcx = v4387;

    // 0x1411adbba: mov rsi, r9
    rsi = v4387;

    // 0x1411adbce: mov r14, r10
    r14 = v3543;

    // 0x1411adbd1: xor r14, rbx
    r14 = v4416;

    // 0x1411adbd8: mov rcx, r14
    rcx = v4427;

    // 0x1411adbdf: mov rdx, r14
    rdx = v4427;

    // 0x1411adc11: mov r9, r10
    r9 = v3543;

    // 0x1411adc14: mov r15, r10
    r15 = v3543;

    // 0x1411adc17: xor r9, rsi
    r9 = v4494;

    // 0x1411adc1e: mov rcx, r9
    rcx = v4507;

    // 0x1411adc25: mov rbx, r9
    rbx = v4507;

    // 0x1411adc48: mov r10, rax
    r10 = v4111;

    // 0x1411adc4b: mov r13, qword ptr [rbp - 8]
    r13 = v2890;

    // 0x1411adc5c: sub r14, r11
    r14 = t59;

    // 0x1411adc66: imul r14, rax
    r14 = v4578;

    // 0x1411adc7a: mov r8, r15
    r8 = v4498;

    // 0x1411adc7d: xor r8, rsi
    r8 = v4612;

    // 0x1411adc84: mov rcx, r8
    rcx = v4623;

    // 0x1411adc8b: mov r9, r8
    r9 = v4623;

    // 0x1411adc95: mov rax, qword ptr [rbp - 0x18]
    rax = v3442;

    // 0x1411adcc4: mov r8, rcx
    r8 = v4706;

    // 0x1411adcd5: mov rsi, r15
    rsi = v4498;

    // 0x1411adcd8: xor rsi, rax
    rsi = v4726;

    // 0x1411adcdf: mov rcx, rsi
    rcx = v4737;

    // 0x1411adce6: mov rdi, rsi
    rdi = v4737;

    // 0x1411add01: mov rax, rdi
    rax = v4777;

    // 0x1411add04: sub rax, r11
    rax = t60;

    // 0x1411add07: sub rax, r14
    rax = t61;

    // 0x1411add14: add r15, rax
    r15 = t62;

    // 0x1411add21: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2996;

    // 0x1411add25: mov rdx, rbx
    rdx = v4825;

    // 0x1411add28: xor rdx, rax
    rdx = t63;

    // 0x1411add2b: imul rdx, rax
    rdx = t64;

    // 0x1411add2f: mov rcx, rdx
    rcx = v4836;

    // 0x1411add32: shr rcx, 0x3c
    rcx = t65;

    // 0x1411add36: mov r13, rdx
    r13 = v4836;

    // 0x1411add39: shr r13, 0x20
    r13 = t66;

    // 0x1411add3d: shr r13, cl
    r13 = t67;

    // 0x1411add40: xor r13, rdx
    r13 = t68;

    // 0x1411add4d: mov rdi, rbx
    rdi = v4825;

    // 0x1411add50: xor rdi, rsi
    rdi = t69;

    // 0x1411add53: imul rdi, rsi
    rdi = t70;

    // 0x1411add57: mov rcx, rdi
    rcx = v4883;

    // 0x1411add5a: shr rcx, 0x3c
    rcx = t71;

    // 0x1411add5e: mov rdx, rdi
    rdx = v4883;

    // 0x1411add61: shr rdx, 0x20
    rdx = t72;

    // 0x1411add65: shr rdx, cl
    rdx = t73;

    // 0x1411add68: imul r13, rax
    r13 = t74;

    // 0x1411add6c: xor rdx, rdi
    rdx = t75;

    // 0x1411add6f: imul rdx, rsi
    rdx = t76;

    // 0x1411add73: xor rdx, r13
    rdx = t77;

    // 0x1411add80: mov rsi, rbx
    rsi = v4825;

    // 0x1411add83: xor rsi, rax
    rsi = t78;

    // 0x1411add86: imul rsi, rax
    rsi = t79;

    // 0x1411add8a: mov rcx, rsi
    rcx = v4945;

    // 0x1411add8d: shr rcx, 0x3c
    rcx = t80;

    // 0x1411add91: mov rdi, rsi
    rdi = v4945;

    // 0x1411add94: shr rdi, 0x20
    rdi = t81;

    // 0x1411add98: shr rdi, cl
    rdi = t82;

    // 0x1411adda5: xor rcx, rdx
    rcx = t83;

    // 0x1411adda8: xor rdi, rsi
    rdi = t84;

    // 0x1411addab: imul rdi, rax
    rdi = t85;

    // 0x1411addaf: xor rdi, r13
    rdi = t86;

    // 0x1411addbc: xor rax, rdi
    rax = t87;

    // 0x1411addc6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3339;

    // 0x1411addcd: lea r12, [r14 + r15]
    r12 = v4599;

    // 0x1411addd1: add r12, r11
    r12 = t88;

    // 0x1411addde: sub r8, r12
    r8 = t89;

    // 0x1411addef: or rax, rcx
    rax = t90;

    // 0x1411addf2: sete al
    rax = t91;

    // 0x1411addf5: and al, sil
    rax = t92;

    // 0x1411ade02: mov rdi, rbx
    rdi = v4825;

    // 0x1411ade05: xor rdi, rdx
    rdi = t93;

    // 0x1411ade08: imul rdi, rdx
    rdi = t94;

    // 0x1411ade0c: mov rcx, rdi
    rcx = v5089;

    // 0x1411ade0f: shr rcx, 0x3c
    rcx = t95;

    // 0x1411ade13: mov r9, rdi
    r9 = v5089;

    // 0x1411ade16: shr r9, 0x20
    r9 = t96;

    // 0x1411ade1a: shr r9, cl
    r9 = t97;

    // 0x1411ade1d: xor r9, rdi
    r9 = t98;

    // 0x1411ade20: imul r9, rdx
    r9 = t99;

    // 0x1411ade24: xor r9, r13
    r9 = t100;

    // 0x1411ade36: sete dil
    rdi = t101;

    // 0x1411ade4e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3522;

    // 0x1411ade52: add rsi, qword ptr [rcx + rdx]
    rsi = v5157;

    // 0x1411ade69: mov r9, rbx
    r9 = v4825;

    // 0x1411ade6c: xor r9, rdx
    r9 = t102;

    // 0x1411ade6f: imul r9, rdx
    r9 = t103;

    // 0x1411ade73: mov rcx, r9
    rcx = v5200;

    // 0x1411ade76: shr rcx, 0x3c
    rcx = t104;

    // 0x1411ade7a: mov rax, r9
    rax = v5200;

    // 0x1411ade7d: shr rax, 0x20
    rax = t105;

    // 0x1411ade81: shr rax, cl
    rax = t106;

    // 0x1411ade84: xor rax, r9
    rax = t107;

    // 0x1411ade87: imul rax, rdx
    rax = t108;

    // 0x1411ade8b: xor rax, r13
    rax = t109;

    // 0x1411ade8e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3011;

    // 0x1411ade92: mov r9, qword ptr [rbp - 0x48]
    r9 = v4318;

    // 0x1411ade96: sub rcx, r9
    rcx = t110;

    // 0x1411ade99: mov r13, rcx
    r13 = v5251;

    // 0x1411ade9c: add rcx, rax
    rcx = t111;

    // 0x1411ade9f: sub rax, r11
    rax = t112;

    // 0x1411adea2: sub rax, r14
    rax = t113;

    // 0x1411adea5: sub rax, r15
    rax = v5277;

    // 0x1411adea8: sub rax, r8
    rax = v5285;

    // 0x1411adeb5: add rdx, rax
    rdx = t114;

    // 0x1411adeb8: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x1411adebc: add r12, rax
    r12 = t115;

    // 0x1411adebf: add r12, r8
    r12 = v5313;

    // 0x1411adec6: add r12, rdx
    r12 = v5321;

    // 0x1411adeda: mov r8, r10
    r8 = v4565;

    // 0x1411adee0: mov rdx, rbx
    rdx = v4825;

    // 0x1411adee3: sub rdx, rsi
    rdx = t116;

    // 0x1411adef0: add r12, rdx
    r12 = t117;

    // 0x1411adf36: or r14, qword ptr [rbp - 0x38]
    r14 = v2952;

    // 0x1411adf3d: sub r15, r9
    r15 = t118;

    // 0x1411adf4a: add r10, r15
    r10 = t119;

    // 0x1411adf4d: mov rax, qword ptr [rbp - 0x10]
    rax = v4586;

    // 0x1411adf51: or r14, rax
    r14 = v5474;

    // 0x1411adf54: mov r8, qword ptr [rbp - 0x18]
    r8 = v4706;

    // 0x1411adf58: or rax, r8
    rax = v5474;

    // 0x1411adf5f: imul r10, rax
    r10 = v5466;

    // 0x1411adf63: sub r13, r10
    r13 = t120;

    // 0x1411adf70: add r9, r13
    r9 = t121;

    // 0x1411adf73: mov rax, qword ptr [rbp - 0x98]
    rax = v5045;

    // 0x1411adf82: sub rcx, r10
    rcx = t122;

    // 0x1411adf85: sub rcx, r9
    rcx = v5542;

    // 0x1411adf92: add r9, rcx
    r9 = t123;

    // 0x1411adf9d: mov r13, rdi
    r13 = v5182;

    // 0x1411adfa0: or r13, rax
    r13 = v5525;

    // 0x1411adfb0: or r14, r8
    r14 = v5476;

    // 0x1411adfb3: or r14, r13
    r14 = v5602;

    // 0x1411adfb6: or r14, qword ptr [rbp - 0x58]
    r14 = t124;

    // 0x1411adfba: imul r12, r14
    r12 = t125;

    // 0x1411adfbe: add rcx, r12
    rcx = t126;

    // 0x1411adfcb: mov rax, qword ptr [rbp - 0x88]
    rax = v5333;

    // 0x1411adfd2: add rax, rbx
    rax = t127;

    // 0x1411adfd5: add rax, 0x2e8b4
    rax = t128;

    // 0x1411adfdf: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x1411adfed: mov rax, qword ptr [rbp - 0x40]
    rax = v3039;

    // 0x1411adff1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3115;

    // 0x1411adffb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4117;

    // 0x1411adfff: imul rcx, rdi
    rcx = v5694;

    // 0x1411ae003: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3009;

    // 0x1411ae00a: sub r12, rax
    r12 = t129;

    // 0x1411ae014: sub r12, rcx
    r12 = t130;

    // 0x1411ae017: mov rax, qword ptr [rbp - 8]
    rax = v5161;

    // 0x1411ae01b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5485;

    // 0x1411ae01f: imul rax, rsi
    rax = v5745;

    // 0x1411ae048: imul rcx, rdi
    rcx = v5784;

    // 0x1411ae04f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4289;

    // 0x1411ae053: imul rbx, rdi
    rbx = t131;

    // 0x1411ae057: sub rcx, rbx
    rcx = t132;

    // 0x1411ae064: add r8, rcx
    r8 = t133;

    // 0x1411ae067: imul r8, rsi
    r8 = v5820;

    // 0x1411ae06b: sub rcx, r8
    rcx = t134;

    // 0x1411ae06e: mov rdx, rcx
    rdx = v5832;

    // 0x1411ae07b: add rcx, rdx
    rcx = t135;

    // 0x1411ae086: or r13, rsi
    r13 = v5747;

    // 0x1411ae089: or r13, rdi
    r13 = t136;

    // 0x1411ae08c: imul r13, r12
    r13 = t137;

    // 0x1411ae090: add r13, qword ptr [rbp - 0x40]
    r13 = t138;

    // 0x1411ae09b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2978;

    // 0x1411ae0a2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3013;

    // 0x1411ae0ac: mov r12, rsi
    r12 = v5909;

    // 0x1411ae0cc: imul rsi, r14
    rsi = t139;

    // 0x1411ae0d0: add r12, rsi
    r12 = t140;

    // 0x1411ae0da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3026;

    // 0x1411ae0de: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5394;

    // 0x1411ae0e2: sub rdx, rdi
    rdx = t141;

    // 0x1411ae0ef: add rsi, rdx
    rsi = t142;

    // 0x1411ae0f2: imul rsi, r14
    rsi = t143;

    // 0x1411ae103: add r11, rsi
    r11 = t144;

    // 0x1411ae11b: add rsi, r9
    rsi = v5852;

    // 0x1411ae125: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x1411ae129: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4318;

    // 0x1411ae12d: add rdx, rsi
    rdx = t145;

    // 0x1411ae130: add rdx, r10
    rdx = t146;

    // 0x1411ae133: add rdx, qword ptr [rbp - 0x20]
    rdx = v6066;

    // 0x1411ae137: mov rdi, rdx
    rdi = v6074;

    // 0x1411ae144: add rdx, rdi
    rdx = t147;

    // 0x1411ae147: add rdx, qword ptr [rbp - 0x28]
    rdx = v6086;

    // 0x1411ae168: mov r10, qword ptr [rbp - 0x70]
    r10 = v3011;

    // 0x1411ae16f: mov rax, rsi
    rax = v6129;

    // 0x1411ae17f: add rsi, rdx
    rsi = v6141;

    // 0x1411ae193: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6168;

    // 0x1411ae19b: add rdx, rbx
    rdx = t148;

    // 0x1411ae19e: add rdx, r8
    rdx = t149;

    // 0x1411ae1a1: add rdx, rcx
    rdx = v6190;

    // 0x1411ae1ae: add rax, rdx
    rax = t150;

    // 0x1411ae1b1: add rax, qword ptr [rbp - 0x38]
    rax = t151;

    // 0x1411ae1b5: mov r12, r15
    r12 = v5666;

    // 0x1411ae1bf: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6094;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6149;

    // 0x14038d65a: mov rsp, r12
    rsp = v6224;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t152;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;

    // 0x14038d675: add rsp, rax
    rsp = t163;

    // 0x14038d691: mov r12, rsp
    r12 = v7046;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t164;

    // 0x14038d698: sub rsp, 8
    rsp = t165;

    // 0x1425aea73: mov rax, qword ptr [r12]
    rax = v5647;

    // 0x1425aea81: add rcx, rax
    rcx = t166;

    // 0x1425aea92: add rdx, rax
    rdx = t167;

    // 0x1425aea9d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t168;

    // 0x1425aeaaf: add rax, rcx
    rax = t169;

    // 0x1411ad659: push rbp
    rsp = t170;

    // 0x1411ad65a: mov rbp, rsp
    rbp = v7138;

    // 0x1411ad65d: sub rsp, 0xc0
    rsp = t171;

    // 0x1411ad664: mov rax, qword ptr [r12]
    rax = v7078;

    // 0x1411ad674: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v7099;

    // 0x1411ad686: xor rdi, rcx
    rdi = t172;

    // 0x1411ad689: lea r15, [rbp - 0x80]
    r15 = t173;

    // 0x1411ad68d: sub r15, r9
    r15 = t174;

    // 0x1411ad690: mov rdx, r15
    rdx = v7188;

    // 0x1411ad693: sub rdx, rdi
    rdx = t175;

    // 0x1411ad6a0: add r8, rdx
    r8 = t176;

    // 0x1411ad6b0: setb r13b
    r13 = t177;

    // 0x1411ad6c3: seta al
    rax = t178;

    // 0x1411ad6c6: mov rdx, rax
    rdx = v7245;

    // 0x1411ad6dd: seta r11b
    r11 = t179;

    // 0x1411ad6f4: setb al
    rax = t180;

    // 0x1411ad6fb: mov rsi, rax
    rsi = v7307;

    // 0x1411ad6fe: or rsi, rdx
    rsi = t181;

    // 0x1411ad701: imul r8, rsi
    r8 = t182;

    // 0x1411ad705: mov r14, r9
    r14 = v7173;

    // 0x1411ad708: add rdi, r9
    rdi = t183;

    // 0x1411ad70b: add rdi, r8
    rdi = t184;

    // 0x1411ad70e: mov rax, qword ptr [r12 + 8]
    rax = v5627;

    // 0x1411ad717: mov rdx, qword ptr [r12 + 0x88]
    rdx = v5878;

    // 0x1411ad727: mov rax, qword ptr [r12 + 0xf0]
    rax = v5951;

    // 0x1411ad733: mov rax, qword ptr [r12 + 0x170]
    rax = v6006;

    // 0x1411ad76a: xor rdi, rcx
    rdi = t185;

    // 0x1411ad76d: mov r8, r15
    r8 = v7188;

    // 0x1411ad770: sub r8, rdi
    r8 = t186;

    // 0x1411ad77d: add r9, r8
    r9 = t187;

    // 0x1411ad78d: add r10, rdi
    r10 = t188;

    // 0x1411ad79a: xor rdi, rcx
    rdi = t189;

    // 0x1411ad7a7: add r8, rdi
    r8 = t190;

    // 0x1411ad7aa: imul r9, rsi
    r9 = t191;

    // 0x1411ad7c3: xor rdi, rcx
    rdi = t192;

    // 0x1411ad7c6: mov r8, r14
    r8 = v7333;

    // 0x1411ad7d0: lea rax, [rbp - 0x80]
    rax = t173;

    // 0x1411ad7d4: sub r8, rax
    r8 = t193;

    // 0x1411ad7de: mov r12, rdx
    r12 = v7364;

    // 0x1411ad7e1: sub r12, rax
    r12 = t194;

    // 0x1411ad7e4: sub rax, rbx
    rax = t195;

    // 0x1411ad7e7: sub rax, rdi
    rax = t196;

    // 0x1411ad7f4: add r9, rax
    r9 = t197;

    // 0x1411ad7f7: imul r9, rsi
    r9 = t198;

    // 0x1411ad7fb: add rdi, rbx
    rdi = t199;

    // 0x1411ad7fe: add rdi, r9
    rdi = t200;

    // 0x1411ad80b: xor rax, rcx
    rax = t201;

    // 0x1411ad80e: add r8, rax
    r8 = t202;

    // 0x1411ad81b: add rax, r8
    rax = t203;

    // 0x1411ad81e: imul rax, r11
    rax = t204;

    // 0x1411ad822: sub r12, rax
    r12 = t205;

    // 0x1411ad825: mov r9, qword ptr [rbp - 8]
    r9 = v7245;

    // 0x1411ad829: imul r12, r9
    r12 = t206;

    // 0x1411ad82d: add r12, rax
    r12 = t207;

    // 0x1411ad83f: seta dl
    rdx = t208;

    // 0x1411ad842: mov r8, rdx
    r8 = v7692;

    // 0x1411ad85d: xor rsi, rcx
    rsi = t209;

    // 0x1411ad86a: xor rax, rcx
    rax = t210;

    // 0x1411ad878: sub rax, rbx
    rax = t211;

    // 0x1411ad87b: sub rax, rsi
    rax = t212;

    // 0x1411ad888: add rdi, rax
    rdi = t213;

    // 0x1411ad88b: add rsi, rbx
    rsi = t214;

    // 0x1411ad898: add rax, rsi
    rax = t215;

    // 0x1411ad89b: imul rdi, r9
    rdi = t216;

    // 0x1411ad89f: add rax, rdi
    rax = t217;

    // 0x1411ad8b0: xor rdx, rcx
    rdx = t218;

    // 0x1411ad8b3: sub r15, rdx
    r15 = t219;

    // 0x1411ad8c0: add rsi, r15
    rsi = t220;

    // 0x1411ad8c3: or r13b, r8b
    r13 = t221;

    // 0x1411ad8c6: mov r15, r8
    r15 = v7694;

    // 0x1411ad8cd: movzx ecx, r13b
    rcx = t222;

    // 0x1411ad8d1: imul rcx, rsi
    rcx = t223;

    // 0x1411ad8d5: add rdx, r14
    rdx = t224;

    // 0x1411ad8d8: add rdx, rcx
    rdx = t225;

    // 0x1411ad8e9: mov r10, qword ptr [rbp - 0x50]
    r10 = v7368;

    // 0x1411ad8ed: mov r8, r10
    r8 = v7900;

    // 0x1411ad8f0: xor r8, rsi
    r8 = t226;

    // 0x1411ad8f3: imul r8, rsi
    r8 = t227;

    // 0x1411ad8f7: mov rcx, r8
    rcx = v7911;

    // 0x1411ad8fa: shr rcx, 0x3c
    rcx = t228;

    // 0x1411ad8fe: mov rdi, r8
    rdi = v7911;

    // 0x1411ad901: shr rdi, 0x20
    rdi = t229;

    // 0x1411ad905: shr rdi, cl
    rdi = t230;

    // 0x1411ad912: mov rbx, r10
    rbx = v7900;

    // 0x1411ad915: xor rbx, r9
    rbx = t231;

    // 0x1411ad918: imul rbx, r9
    rbx = t232;

    // 0x1411ad91c: mov rcx, rbx
    rcx = v7951;

    // 0x1411ad91f: shr rcx, 0x3c
    rcx = t233;

    // 0x1411ad923: mov rdx, rbx
    rdx = v7951;

    // 0x1411ad926: shr rdx, 0x20
    rdx = t234;

    // 0x1411ad92a: shr rdx, cl
    rdx = t235;

    // 0x1411ad92d: xor rdi, r8
    rdi = t236;

    // 0x1411ad930: imul rdi, rsi
    rdi = t237;

    // 0x1411ad934: xor rdx, rbx
    rdx = t238;

    // 0x1411ad937: imul rdx, r9
    rdx = t239;

    // 0x1411ad93b: xor rdi, rdx
    rdi = t240;

    // 0x1411ad948: add rsi, rdi
    rsi = t241;

    // 0x1411ad955: mov r8, r10
    r8 = v7900;

    // 0x1411ad958: xor r8, rdi
    r8 = t242;

    // 0x1411ad95b: imul r8, rdi
    r8 = t243;

    // 0x1411ad95f: mov rcx, r8
    rcx = v8030;

    // 0x1411ad962: shr rcx, 0x3c
    rcx = t244;

    // 0x1411ad966: mov r9, r8
    r9 = v8030;

    // 0x1411ad969: shr r9, 0x20
    r9 = t245;

    // 0x1411ad96d: shr r9, cl
    r9 = t246;

    // 0x1411ad970: xor r9, r8
    r9 = t247;

    // 0x1411ad973: imul r9, rdi
    r9 = t248;

    // 0x1411ad977: xor r9, rdx
    r9 = t249;

    // 0x1411ad984: xor r8, r9
    r8 = t250;

    // 0x1411ad991: mov r9, r10
    r9 = v7900;

    // 0x1411ad994: xor r9, rdi
    r9 = t251;

    // 0x1411ad997: imul r9, rdi
    r9 = t252;

    // 0x1411ad99b: mov rcx, r9
    rcx = v8097;

    // 0x1411ad99e: shr rcx, 0x3c
    rcx = t253;

    // 0x1411ad9a2: mov rbx, r9
    rbx = v8097;

    // 0x1411ad9a5: shr rbx, 0x20
    rbx = t254;

    // 0x1411ad9a9: shr rbx, cl
    rbx = t255;

    // 0x1411ad9ac: xor rbx, r9
    rbx = t256;

    // 0x1411ad9af: imul rbx, rdi
    rbx = t257;

    // 0x1411ad9b3: xor rbx, rdx
    rbx = t258;

    // 0x1411ad9c0: xor rcx, rbx
    rcx = t259;

    // 0x1411ad9c3: lea rdi, [r12 + rbp]
    rdi = t260;

    // 0x1411ad9c7: add rdi, -0x80
    rdi = t261;

    // 0x1411ad9cb: neg r12
    r12 = t262;

    // 0x1411ad9ce: imul r12, r15
    r12 = t263;

    // 0x1411ad9d4: or rcx, r8
    rcx = t264;

    // 0x1411ad9d7: sete bl
    rbx = t265;

    // 0x1411ad9e4: mov r9, r10
    r9 = v7900;

    // 0x1411ad9e7: xor r9, r8
    r9 = t266;

    // 0x1411ad9ea: imul r9, r8
    r9 = t267;

    // 0x1411ad9ee: mov rcx, r9
    rcx = v8202;

    // 0x1411ad9f1: shr rcx, 0x3c
    rcx = t268;

    // 0x1411ad9f5: mov r14, r9
    r14 = v8202;

    // 0x1411ad9f8: shr r14, 0x20
    r14 = t269;

    // 0x1411ad9fc: shr r14, cl
    r14 = t270;

    // 0x1411ad9ff: xor r14, r9
    r14 = t271;

    // 0x1411ada02: imul r14, r8
    r14 = t272;

    // 0x1411ada06: xor r14, rdx
    r14 = t273;

    // 0x1411ada19: sete r8b
    r8 = t274;

    // 0x1411ada1d: and r8d, ebx
    r8 = t275;

    // 0x1411ada20: imul r8, rsi
    r8 = t276;

    // 0x1411ada2e: mov r13, qword ptr [rbp - 0x68]
    r13 = v7381;

    // 0x1411ada32: mov r9, r13
    r9 = v8282;

    // 0x1411ada35: xor r9, rsi
    r9 = t277;

    // 0x1411ada38: imul r9, rsi
    r9 = t278;

    // 0x1411ada3c: mov rcx, r9
    rcx = v8293;

    // 0x1411ada3f: shr rcx, 0x3c
    rcx = t279;

    // 0x1411ada43: mov rdx, r9
    rdx = v8293;

    // 0x1411ada46: shr rdx, 0x20
    rdx = t280;

    // 0x1411ada4a: shr rdx, cl
    rdx = t281;

    // 0x1411ada57: mov r14, r13
    r14 = v8282;

    // 0x1411ada5a: mov r11, r13
    r11 = v8282;

    // 0x1411ada5d: xor r14, rbx
    r14 = t282;

    // 0x1411ada60: imul r14, rbx
    r14 = t283;

    // 0x1411ada64: mov rcx, r14
    rcx = v8335;

    // 0x1411ada67: shr rcx, 0x3c
    rcx = t284;

    // 0x1411ada6b: mov r13, r14
    r13 = v8335;

    // 0x1411ada6e: shr r13, 0x20
    r13 = t285;

    // 0x1411ada72: shr r13, cl
    r13 = t286;

    // 0x1411ada75: xor rdx, r9
    rdx = t287;

    // 0x1411ada78: imul rdx, rsi
    rdx = t288;

    // 0x1411ada7c: xor r13, r14
    r13 = t289;

    // 0x1411ada7f: imul r13, rbx
    r13 = t290;

    // 0x1411ada83: xor r13, rdx
    r13 = t291;

    // 0x1411ada90: xor rsi, r13
    rsi = t292;

    // 0x1411ada9d: mov rbx, r11
    rbx = v8326;

    // 0x1411adaa0: xor rbx, r9
    rbx = t293;

    // 0x1411adaa3: imul rbx, r9
    rbx = t294;

    // 0x1411adaa7: mov rcx, rbx
    rcx = v8413;

    // 0x1411adaaa: shr rcx, 0x3c
    rcx = t295;

    // 0x1411adaae: mov r14, rbx
    r14 = v8413;

    // 0x1411adab1: shr r14, 0x20
    r14 = t296;

    // 0x1411adab5: shr r14, cl
    r14 = t297;

    // 0x1411adab8: xor r14, rbx
    r14 = t298;

    // 0x1411adabb: imul r14, r9
    r14 = t299;

    // 0x1411adabf: xor r14, rdx
    r14 = t300;

    // 0x1411adacc: xor rcx, r14
    rcx = t301;

    // 0x1411adacf: mov rax, qword ptr [rbp - 0x90]
    rax = v7175;

    // 0x1411adad6: mov r9d, eax
    r9 = t302;

    // 0x1411adad9: mov r15, qword ptr [rbp - 0x10]
    r15 = v7277;

    // 0x1411adadd: and r9d, r15d
    r9 = t303;

    // 0x1411adaee: sub rbx, r8
    rbx = t304;

    // 0x1411adaf1: imul rbx, r9
    rbx = t305;

    // 0x1411adaf5: or rcx, rsi
    rcx = t306;

    // 0x1411adaf8: sete sil
    rsi = t307;

    // 0x1411adb06: mov r14, r11
    r14 = v8326;

    // 0x1411adb09: xor r14, r9
    r14 = t308;

    // 0x1411adb0c: imul r14, r9
    r14 = t309;

    // 0x1411adb10: mov rcx, r14
    rcx = v8529;

    // 0x1411adb13: shr rcx, 0x3c
    rcx = t310;

    // 0x1411adb17: mov r13, r14
    r13 = v8529;

    // 0x1411adb1a: shr r13, 0x20
    r13 = t311;

    // 0x1411adb1e: shr r13, cl
    r13 = t312;

    // 0x1411adb21: xor r13, r14
    r13 = t313;

    // 0x1411adb24: imul r13, r9
    r13 = t314;

    // 0x1411adb28: and r15b, sil
    r15 = t315;

    // 0x1411adb2b: xor r13, rdx
    r13 = t316;

    // 0x1411adb3d: sete sil
    rsi = t317;

    // 0x1411adb41: mov r14, rsi
    r14 = v8600;

    // 0x1411adb4e: mov r9, r11
    r9 = v8326;

    // 0x1411adb51: xor r9, rsi
    r9 = t318;

    // 0x1411adb54: imul r9, rsi
    r9 = t319;

    // 0x1411adb58: mov rcx, r9
    rcx = v8615;

    // 0x1411adb5b: shr rcx, 0x3c
    rcx = t320;

    // 0x1411adb5f: mov r11, r9
    r11 = v8615;

    // 0x1411adb62: shr r11, 0x20
    r11 = t321;

    // 0x1411adb66: shr r11, cl
    r11 = t322;

    // 0x1411adb69: movzx ecx, r15b
    rcx = t323;

    // 0x1411adb6d: and r14d, ecx
    r14 = t324;

    // 0x1411adb74: xor r11, r9
    r11 = t325;

    // 0x1411adb77: imul r11, rsi
    r11 = t326;

    // 0x1411adb7b: xor r11, rdx
    r11 = t327;

    // 0x1411adb82: add rbx, r8
    rbx = t328;

    // 0x1411adb85: mov rcx, r11
    rcx = v8678;

    // 0x1411adb88: sub rcx, rbx
    rcx = t329;

    // 0x1411adb95: add r11, rcx
    r11 = t330;

    // 0x1411adb98: imul r11, r14
    r11 = t331;

    // 0x1411adb9c: add r11, rbx
    r11 = t332;

    // 0x1411adba9: mov r9, r10
    r9 = v7900;

    // 0x1411adbac: xor r9, r8
    r9 = t333;

    // 0x1411adbaf: imul r9, r8
    r9 = t334;

    // 0x1411adbb3: mov rcx, r9
    rcx = v8747;

    // 0x1411adbb6: shr rcx, 0x3c
    rcx = t335;

    // 0x1411adbba: mov rsi, r9
    rsi = v8747;

    // 0x1411adbbd: shr rsi, 0x20
    rsi = t336;

    // 0x1411adbc1: shr rsi, cl
    rsi = t337;

    // 0x1411adbce: mov r14, r10
    r14 = v7900;

    // 0x1411adbd1: xor r14, rbx
    r14 = t338;

    // 0x1411adbd4: imul r14, rbx
    r14 = t339;

    // 0x1411adbd8: mov rcx, r14
    rcx = v8787;

    // 0x1411adbdb: shr rcx, 0x3c
    rcx = t340;

    // 0x1411adbdf: mov rdx, r14
    rdx = v8787;

    // 0x1411adbe2: shr rdx, 0x20
    rdx = t341;

    // 0x1411adbe6: shr rdx, cl
    rdx = t342;

    // 0x1411adbe9: xor rsi, r9
    rsi = t343;

    // 0x1411adbec: imul rsi, r8
    rsi = t344;

    // 0x1411adbf0: xor rdx, r14
    rdx = t345;

    // 0x1411adbf3: imul rdx, rbx
    rdx = t346;

    // 0x1411adbf7: xor rsi, rdx
    rsi = t347;

    // 0x1411adc04: xor r8, rsi
    r8 = t348;

    // 0x1411adc11: mov r9, r10
    r9 = v7900;

    // 0x1411adc14: mov r15, r10
    r15 = v7900;

    // 0x1411adc17: xor r9, rsi
    r9 = t349;

    // 0x1411adc1a: imul r9, rsi
    r9 = t350;

    // 0x1411adc1e: mov rcx, r9
    rcx = v8867;

    // 0x1411adc21: shr rcx, 0x3c
    rcx = t351;

    // 0x1411adc25: mov rbx, r9
    rbx = v8867;

    // 0x1411adc28: shr rbx, 0x20
    rbx = t352;

    // 0x1411adc2c: shr rbx, cl
    rbx = t353;

    // 0x1411adc2f: xor rbx, r9
    rbx = t354;

    // 0x1411adc32: imul rbx, rsi
    rbx = t355;

    // 0x1411adc36: xor rbx, rdx
    rbx = t356;

    // 0x1411adc43: xor rcx, rbx
    rcx = t357;

    // 0x1411adc46: mov ebx, eax
    rbx = t358;

    // 0x1411adc48: mov r10, rax
    r10 = v8469;

    // 0x1411adc4b: mov r13, qword ptr [rbp - 8]
    r13 = v7245;

    // 0x1411adc4f: and bl, r13b
    rbx = t359;

    // 0x1411adc5c: sub r14, r11
    r14 = t360;

    // 0x1411adc5f: movzx eax, bl
    rax = t361;

    // 0x1411adc66: imul r14, rax
    r14 = t362;

    // 0x1411adc6a: or rcx, r8
    rcx = t363;

    // 0x1411adc6d: sete bl
    rbx = t364;

    // 0x1411adc7a: mov r8, r15
    r8 = v8858;

    // 0x1411adc7d: xor r8, rsi
    r8 = t365;

    // 0x1411adc80: imul r8, rsi
    r8 = t366;

    // 0x1411adc84: mov rcx, r8
    rcx = v8986;

    // 0x1411adc87: shr rcx, 0x3c
    rcx = t367;

    // 0x1411adc8b: mov r9, r8
    r9 = v8986;

    // 0x1411adc8e: shr r9, 0x20
    r9 = t368;

    // 0x1411adc92: shr r9, cl
    r9 = t369;

    // 0x1411adc95: mov rax, qword ptr [rbp - 0x18]
    rax = v7797;

    // 0x1411adc9d: and bl, r13b
    rbx = t370;

    // 0x1411adca0: xor r9, r8
    r9 = t371;

    // 0x1411adca3: imul r9, rsi
    r9 = t372;

    // 0x1411adca7: xor r9, rdx
    r9 = t373;

    // 0x1411adcbc: sete cl
    rcx = t374;

    // 0x1411adcbf: movzx eax, bl
    rax = t375;

    // 0x1411adcc2: and ecx, eax
    rcx = t376;

    // 0x1411adcc4: mov r8, rcx
    r8 = v9072;

    // 0x1411adcd5: mov rsi, r15
    rsi = v8858;

    // 0x1411adcd8: xor rsi, rax
    rsi = t377;

    // 0x1411adcdb: imul rsi, rax
    rsi = t378;

    // 0x1411adcdf: mov rcx, rsi
    rcx = v9103;

    // 0x1411adce2: shr rcx, 0x3c
    rcx = t379;

    // 0x1411adce6: mov rdi, rsi
    rdi = v9103;

    // 0x1411adce9: shr rdi, 0x20
    rdi = t380;

    // 0x1411adced: shr rdi, cl
    rdi = t381;

    // 0x1411adcf0: xor rdi, rsi
    rdi = t382;

    // 0x1411adcf3: imul rdi, rax
    rdi = t383;

    // 0x1411adcf7: xor rdi, rdx
    rdi = t384;

    // 0x1411add01: mov rax, rdi
    rax = v9143;

    // 0x1411add04: sub rax, r11
    rax = t385;

    // 0x1411add07: sub rax, r14
    rax = t386;

    // 0x1411add14: add r15, rax
    r15 = t387;

    // 0x1411add21: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7351;

    // 0x1411add25: mov rdx, rbx
    rdx = v9191;

    // 0x1411add28: xor rdx, rax
    rdx = t388;

    // 0x1411add2b: imul rdx, rax
    rdx = t389;

    // 0x1411add2f: mov rcx, rdx
    rcx = v9202;

    // 0x1411add32: shr rcx, 0x3c
    rcx = t390;

    // 0x1411add36: mov r13, rdx
    r13 = v9202;

    // 0x1411add39: shr r13, 0x20
    r13 = t391;

    // 0x1411add3d: shr r13, cl
    r13 = t392;

    // 0x1411add40: xor r13, rdx
    r13 = t393;

    // 0x1411add4d: mov rdi, rbx
    rdi = v9191;

    // 0x1411add50: xor rdi, rsi
    rdi = t394;

    // 0x1411add53: imul rdi, rsi
    rdi = t395;

    // 0x1411add57: mov rcx, rdi
    rcx = v9249;

    // 0x1411add5a: shr rcx, 0x3c
    rcx = t396;

    // 0x1411add5e: mov rdx, rdi
    rdx = v9249;

    // 0x1411add61: shr rdx, 0x20
    rdx = t397;

    // 0x1411add65: shr rdx, cl
    rdx = t398;

    // 0x1411add68: imul r13, rax
    r13 = t399;

    // 0x1411add6c: xor rdx, rdi
    rdx = t400;

    // 0x1411add6f: imul rdx, rsi
    rdx = t401;

    // 0x1411add73: xor rdx, r13
    rdx = t402;

    // 0x1411add80: mov rsi, rbx
    rsi = v9191;

    // 0x1411add83: xor rsi, rax
    rsi = t403;

    // 0x1411add86: imul rsi, rax
    rsi = t404;

    // 0x1411add8a: mov rcx, rsi
    rcx = v9311;

    // 0x1411add8d: shr rcx, 0x3c
    rcx = t405;

    // 0x1411add91: mov rdi, rsi
    rdi = v9311;

    // 0x1411add94: shr rdi, 0x20
    rdi = t406;

    // 0x1411add98: shr rdi, cl
    rdi = t407;

    // 0x1411adda5: xor rcx, rdx
    rcx = t408;

    // 0x1411adda8: xor rdi, rsi
    rdi = t409;

    // 0x1411addab: imul rdi, rax
    rdi = t410;

    // 0x1411addaf: xor rdi, r13
    rdi = t411;

    // 0x1411addbc: xor rax, rdi
    rax = t412;

    // 0x1411addbf: imul r15, r8
    r15 = t413;

    // 0x1411addc3: mov edx, r10d
    rdx = t414;

    // 0x1411addc6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7694;

    // 0x1411addca: and dl, sil
    rdx = t415;

    // 0x1411addcd: lea r12, [r14 + r15]
    r12 = t416;

    // 0x1411addd1: add r12, r11
    r12 = t417;

    // 0x1411addde: sub r8, r12
    r8 = t418;

    // 0x1411adde1: movzx edx, dl
    rdx = t419;

    // 0x1411addeb: imul r8, rdx
    r8 = t420;

    // 0x1411addef: or rax, rcx
    rax = t421;

    // 0x1411addf2: sete al
    rax = t422;

    // 0x1411addf5: and al, sil
    rax = t423;

    // 0x1411ade02: mov rdi, rbx
    rdi = v9191;

    // 0x1411ade05: xor rdi, rdx
    rdi = t424;

    // 0x1411ade08: imul rdi, rdx
    rdi = t425;

    // 0x1411ade0c: mov rcx, rdi
    rcx = v9458;

    // 0x1411ade0f: shr rcx, 0x3c
    rcx = t426;

    // 0x1411ade13: mov r9, rdi
    r9 = v9458;

    // 0x1411ade16: shr r9, 0x20
    r9 = t427;

    // 0x1411ade1a: shr r9, cl
    r9 = t428;

    // 0x1411ade1d: xor r9, rdi
    r9 = t429;

    // 0x1411ade20: imul r9, rdx
    r9 = t430;

    // 0x1411ade24: xor r9, r13
    r9 = t431;

    // 0x1411ade36: sete dil
    rdi = t432;

    // 0x1411ade4e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7879;

    // 0x1411ade52: add rsi, qword ptr [rcx + rdx]
    rsi = t433;

    // 0x1411ade5a: movzx eax, al
    rax = t434;

    // 0x1411ade5d: and edi, eax
    rdi = t435;

    // 0x1411ade69: mov r9, rbx
    r9 = v9191;

    // 0x1411ade6c: xor r9, rdx
    r9 = t436;

    // 0x1411ade6f: imul r9, rdx
    r9 = t437;

    // 0x1411ade73: mov rcx, r9
    rcx = v9572;

    // 0x1411ade76: shr rcx, 0x3c
    rcx = t438;

    // 0x1411ade7a: mov rax, r9
    rax = v9572;

    // 0x1411ade7d: shr rax, 0x20
    rax = t439;

    // 0x1411ade81: shr rax, cl
    rax = t440;

    // 0x1411ade84: xor rax, r9
    rax = t441;

    // 0x1411ade87: imul rax, rdx
    rax = t442;

    // 0x1411ade8b: xor rax, r13
    rax = t443;

    // 0x1411ade8e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7366;

    // 0x1411ade92: mov r9, qword ptr [rbp - 0x48]
    r9 = v8678;

    // 0x1411ade96: sub rcx, r9
    rcx = t444;

    // 0x1411ade99: mov r13, rcx
    r13 = v9623;

    // 0x1411ade9c: add rcx, rax
    rcx = t445;

    // 0x1411ade9f: sub rax, r11
    rax = t446;

    // 0x1411adea2: sub rax, r14
    rax = t447;

    // 0x1411adea5: sub rax, r15
    rax = t448;

    // 0x1411adea8: sub rax, r8
    rax = t449;

    // 0x1411adeb5: add rdx, rax
    rdx = t450;

    // 0x1411adeb8: mov rax, qword ptr [rbp - 0x78]
    rax = v7160;

    // 0x1411adebc: add r12, rax
    r12 = t451;

    // 0x1411adebf: add r12, r8
    r12 = t452;

    // 0x1411adec2: imul rdx, rdi
    rdx = t453;

    // 0x1411adec6: add r12, rdx
    r12 = t454;

    // 0x1411adeda: mov r8, r10
    r8 = v8926;

    // 0x1411adedd: xor rsi, r10
    rsi = t455;

    // 0x1411adee0: mov rdx, rbx
    rdx = v9191;

    // 0x1411adee3: sub rdx, rsi
    rdx = t456;

    // 0x1411adef0: add r12, rdx
    r12 = t457;

    // 0x1411adefd: xor r11, r10
    r11 = t458;

    // 0x1411adf0a: xor rdx, r10
    rdx = t459;

    // 0x1411adf1b: xor rdx, r10
    rdx = t460;

    // 0x1411adf28: xor r15, r10
    r15 = t461;

    // 0x1411adf2b: not r8b
    r8 = t462;

    // 0x1411adf2e: movzx r14d, r8b
    r14 = t463;

    // 0x1411adf32: and r14d, 1
    r14 = t464;

    // 0x1411adf36: or r14, qword ptr [rbp - 0x38]
    r14 = t465;

    // 0x1411adf3a: sub r15, rax
    r15 = t466;

    // 0x1411adf3d: sub r15, r9
    r15 = t467;

    // 0x1411adf4a: add r10, r15
    r10 = t468;

    // 0x1411adf4d: mov rax, qword ptr [rbp - 0x10]
    rax = v8949;

    // 0x1411adf51: or r14, rax
    r14 = t469;

    // 0x1411adf54: mov r8, qword ptr [rbp - 0x18]
    r8 = v9072;

    // 0x1411adf58: or rax, r8
    rax = t470;

    // 0x1411adf5f: imul r10, rax
    r10 = t471;

    // 0x1411adf63: sub r13, r10
    r13 = t472;

    // 0x1411adf70: add r9, r13
    r9 = t473;

    // 0x1411adf73: mov rax, qword ptr [rbp - 0x98]
    rax = v9414;

    // 0x1411adf7a: imul r9, rax
    r9 = t474;

    // 0x1411adf82: sub rcx, r10
    rcx = t475;

    // 0x1411adf85: sub rcx, r9
    rcx = t476;

    // 0x1411adf92: add r9, rcx
    r9 = t477;

    // 0x1411adf95: imul r9, rdi
    r9 = t478;

    // 0x1411adf9d: mov r13, rdi
    r13 = v9554;

    // 0x1411adfa0: or r13, rax
    r13 = t479;

    // 0x1411adfad: add rcx, rsi
    rcx = t480;

    // 0x1411adfb0: or r14, r8
    r14 = t481;

    // 0x1411adfb3: or r14, r13
    r14 = t482;

    // 0x1411adfb6: or r14, qword ptr [rbp - 0x58]
    r14 = t483;

    // 0x1411adfba: imul r12, r14
    r12 = t484;

    // 0x1411adfbe: add rcx, r12
    rcx = t485;

    // 0x1411adfcb: mov rax, qword ptr [rbp - 0x88]
    rax = v9705;

    // 0x1411adfd2: add rax, rbx
    rax = t486;

    // 0x1411adfd5: add rax, 0x2e8b4
    rax = t487;

    // 0x1411adfdf: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7055;

    // 0x1411adfed: mov rax, qword ptr [rbp - 0x40]
    rax = v7394;

    // 0x1411adff1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7470;

    // 0x1411adff8: sub rcx, rax
    rcx = v10067;

    // 0x1411adffb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8477;

    // 0x1411adfff: imul rcx, rdi
    rcx = t488;

    // 0x1411ae003: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7364;

    // 0x1411ae00a: sub r12, rax
    r12 = v10083;

    // 0x1411ae00d: add rax, rcx
    rax = v10079;

    // 0x1411ae014: sub r12, rcx
    r12 = t489;

    // 0x1411ae017: mov rax, qword ptr [rbp - 8]
    rax = v9530;

    // 0x1411ae01b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9860;

    // 0x1411ae01f: imul rax, rsi
    rax = t490;

    // 0x1411ae027: sub rdx, rax
    rdx = t491;

    // 0x1411ae034: add r9, rdx
    r9 = t492;

    // 0x1411ae048: imul rcx, rdi
    rcx = t493;

    // 0x1411ae04c: add rbx, rcx
    rbx = t494;

    // 0x1411ae04f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8649;

    // 0x1411ae053: imul rbx, rdi
    rbx = t495;

    // 0x1411ae057: sub rcx, rbx
    rcx = t496;

    // 0x1411ae064: add r8, rcx
    r8 = t497;

    // 0x1411ae067: imul r8, rsi
    r8 = t498;

    // 0x1411ae06b: sub rcx, r8
    rcx = t499;

    // 0x1411ae06e: mov rdx, rcx
    rdx = v10207;

    // 0x1411ae07b: add rcx, rdx
    rcx = t500;

    // 0x1411ae07e: imul r9, r13
    r9 = t501;

    // 0x1411ae082: imul rcx, r13
    rcx = t502;

    // 0x1411ae086: or r13, rsi
    r13 = t503;

    // 0x1411ae089: or r13, rdi
    r13 = t504;

    // 0x1411ae08c: imul r13, r12
    r13 = t505;

    // 0x1411ae090: add r13, qword ptr [rbp - 0x40]
    r13 = t506;

    // 0x1411ae09b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7333;

    // 0x1411ae0a2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7368;

    // 0x1411ae0a6: sub rsi, rdx
    rsi = t507;

    // 0x1411ae0a9: sub rsi, r11
    rsi = t508;

    // 0x1411ae0ac: mov r12, rsi
    r12 = v10284;

    // 0x1411ae0b9: add rsi, r12
    rsi = t509;

    // 0x1411ae0bc: add r11, rdx
    r11 = t510;

    // 0x1411ae0c9: add r12, r11
    r12 = t511;

    // 0x1411ae0cc: imul rsi, r14
    rsi = t512;

    // 0x1411ae0d0: add r12, rsi
    r12 = t513;

    // 0x1411ae0da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7381;

    // 0x1411ae0de: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9766;

    // 0x1411ae0e2: sub rdx, rdi
    rdx = t514;

    // 0x1411ae0ef: add rsi, rdx
    rsi = t515;

    // 0x1411ae0f2: imul rsi, r14
    rsi = t516;

    // 0x1411ae100: add r11, rdi
    r11 = t517;

    // 0x1411ae103: add r11, rsi
    r11 = t518;

    // 0x1411ae117: add rsi, qword ptr [rbp - 8]
    rsi = t519;

    // 0x1411ae11b: add rsi, r9
    rsi = t520;

    // 0x1411ae125: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7160;

    // 0x1411ae129: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8678;

    // 0x1411ae12d: add rdx, rsi
    rdx = t521;

    // 0x1411ae130: add rdx, r10
    rdx = t522;

    // 0x1411ae133: add rdx, qword ptr [rbp - 0x20]
    rdx = t523;

    // 0x1411ae137: mov rdi, rdx
    rdi = v10449;

    // 0x1411ae144: add rdx, rdi
    rdx = t524;

    // 0x1411ae147: add rdx, qword ptr [rbp - 0x28]
    rdx = t525;

    // 0x1411ae15c: add rdx, qword ptr [rbp - 0xa0]
    rdx = t526;

    // 0x1411ae163: imul rdx, qword ptr [rbp - 0x18]
    rdx = t527;

    // 0x1411ae168: mov r10, qword ptr [rbp - 0x70]
    r10 = v7366;

    // 0x1411ae16c: add rsi, r10
    rsi = t528;

    // 0x1411ae16f: mov rax, rsi
    rax = v10504;

    // 0x1411ae17c: add rsi, rax
    rsi = t529;

    // 0x1411ae17f: add rsi, rdx
    rsi = t530;

    // 0x1411ae193: imul rdx, qword ptr [rbp - 0x60]
    rdx = t531;

    // 0x1411ae198: add rdx, r10
    rdx = t532;

    // 0x1411ae19b: add rdx, rbx
    rdx = t533;

    // 0x1411ae19e: add rdx, r8
    rdx = t534;

    // 0x1411ae1a1: add rdx, rcx
    rdx = t535;

    // 0x1411ae1ae: add rax, rdx
    rax = t536;

    // 0x1411ae1b1: add rax, qword ptr [rbp - 0x38]
    rax = t537;

    // 0x1411ae1b5: mov r12, r15
    r12 = v10041;

    // 0x1411ae1b8: add rsp, 0xc0
    rsp = t538;

    // 0x1411ae1bf: pop rbp
    rbp = v6234;
    rsp = t539;

    // 0x14041f1de: mov rsp, r12
    rsp = v10599;

    // 0x14041f1e1: call 0x14038d18e
    rsp = t540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10002;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v10253;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10326;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10381;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t541;

    // 0x14041f1e6: lea rsp, [rsp + 0x1c0]
    rsp = t542;

    // 0x14041f1ee: ret
    rsp = t543;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t558;
    *(uint8_t*)0x7fff001fee96 = t559;
    *(uint8_t*)0x7fff001fee95 = t560;
    *(uint8_t*)0x7fff001fee94 = t561;
    *(uint8_t*)0x7fff001fee93 = t562;
    *(uint8_t*)0x7fff001fee92 = t563;
    *(uint8_t*)0x7fff001fee91 = t564;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t565;
    *(uint8_t*)0x7fff001feece = t566;
    *(uint8_t*)0x7fff001feecd = t567;
    *(uint8_t*)0x7fff001feecc = t568;
    *(uint8_t*)0x7fff001feecb = t569;
    *(uint8_t*)0x7fff001feeca = t570;
    *(uint8_t*)0x7fff001feec9 = t571;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t572;
    *(uint8_t*)0x7fff001fee26 = t573;
    *(uint8_t*)0x7fff001fee25 = t574;
    *(uint8_t*)0x7fff001fee24 = t575;
    *(uint8_t*)0x7fff001fee23 = t576;
    *(uint8_t*)0x7fff001fee22 = t577;
    *(uint8_t*)0x7fff001fee21 = t578;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t579;
    *(uint8_t*)0x7fff001fef2e = t580;
    *(uint8_t*)0x7fff001fef2d = t581;
    *(uint8_t*)0x7fff001fef2c = t582;
    *(uint8_t*)0x7fff001fef2b = t583;
    *(uint8_t*)0x7fff001fef2a = t584;
    *(uint8_t*)0x7fff001fef29 = t585;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t593;
    *(uint8_t*)0x7fff001fef46 = t594;
    *(uint8_t*)0x7fff001fef45 = t595;
    *(uint8_t*)0x7fff001fef44 = t596;
    *(uint8_t*)0x7fff001fef43 = t597;
    *(uint8_t*)0x7fff001fef42 = t598;
    *(uint8_t*)0x7fff001fef41 = t599;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t600;
    *(uint8_t*)0x7fff001fef66 = t601;
    *(uint8_t*)0x7fff001fef65 = t602;
    *(uint8_t*)0x7fff001fef64 = t603;
    *(uint8_t*)0x7fff001fef63 = t604;
    *(uint8_t*)0x7fff001fef62 = t605;
    *(uint8_t*)0x7fff001fef61 = t606;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t607;
    *(uint8_t*)0x7fff001fef96 = t608;
    *(uint8_t*)0x7fff001fef95 = t609;
    *(uint8_t*)0x7fff001fef94 = t610;
    *(uint8_t*)0x7fff001fef93 = t611;
    *(uint8_t*)0x7fff001fef92 = t612;
    *(uint8_t*)0x7fff001fef91 = t613;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t614;
    *(uint8_t*)0x7fff001fef9e = t615;
    *(uint8_t*)0x7fff001fef9d = t616;
    *(uint8_t*)0x7fff001fef9c = t617;
    *(uint8_t*)0x7fff001fef9b = t618;
    *(uint8_t*)0x7fff001fef9a = t619;
    *(uint8_t*)0x7fff001fef99 = t620;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e3327: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14297f857: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14297f865: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14297f87a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411ad659: push rbp
    *(uint8_t*)0x7fff001fee37 = t600;
    *(uint8_t*)0x7fff001fee36 = t601;
    *(uint8_t*)0x7fff001fee35 = t602;
    *(uint8_t*)0x7fff001fee34 = t603;
    *(uint8_t*)0x7fff001fee33 = t604;
    *(uint8_t*)0x7fff001fee32 = t605;
    *(uint8_t*)0x7fff001fee31 = t606;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411ad668: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xe9;
    *(uint8_t*)0x7fff001fedbd = 0xbc;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0x4;
    *(uint8_t*)0x7fff001fedb9 = 0xd1;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1411ad6ad: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xb0da5bede6ba479;

    // 0x1411ad6c0: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xb0da5bede6ba47a;

    // 0x1411ad6c9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2890;

    // 0x1411ad6da: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x439676cf1c239804;

    // 0x1411ad6e1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2922;

    // 0x1411ad6f1: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x439676cf1c239803;

    // 0x1411ad6f7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2952;

    // 0x1411ad713: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t628;
    *(uint8_t*)0x7fff001fee0e = t629;
    *(uint8_t*)0x7fff001fee0d = t630;
    *(uint8_t*)0x7fff001fee0c = t631;
    *(uint8_t*)0x7fff001fee0b = t632;
    *(uint8_t*)0x7fff001fee0a = t633;
    *(uint8_t*)0x7fff001fee09 = t634;
    *(uint64_t*)0x7fff001fee08 = v2996;

    // 0x1411ad72f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3013;

    // 0x1411ad73b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t635;
    *(uint8_t*)0x7fff001fedce = t636;
    *(uint8_t*)0x7fff001fedcd = t637;
    *(uint8_t*)0x7fff001fedcc = t638;
    *(uint8_t*)0x7fff001fedcb = t639;
    *(uint8_t*)0x7fff001fedca = t640;
    *(uint8_t*)0x7fff001fedc9 = t641;
    *(uint64_t*)0x7fff001fedc8 = v3026;

    // 0x1411ad747: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3039;

    // 0x1411ad755: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v3009;

    // 0x1411ad759: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t642;
    *(uint8_t*)0x7fff001fed76 = t643;
    *(uint8_t*)0x7fff001fed75 = t644;
    *(uint8_t*)0x7fff001fed74 = t645;
    *(uint8_t*)0x7fff001fed73 = t646;
    *(uint8_t*)0x7fff001fed72 = t647;
    *(uint8_t*)0x7fff001fed71 = t648;
    *(uint64_t*)0x7fff001fed70 = v3009;

    // 0x1411ad7ae: mov qword ptr [r9 + r10], r8
    *(uint64_t*)0x7fff001fedb0 = v3134;

    // 0x1411ad7b2: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x2a;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0x54;
    *(uint8_t*)0x7fff001fed8c = 0x50;
    *(uint8_t*)0x7fff001fed8b = 0x14;
    *(uint8_t*)0x7fff001fed8a = 0x1a;
    *(uint8_t*)0x7fff001fed89 = 0x75;
    *(uint64_t*)0x7fff001fed88 = v3115;

    // 0x1411ad7c9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2978;

    // 0x1411ad7d7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1411ad83c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf3f7ab030de88806;

    // 0x1411ad84f: mov qword ptr [rax + rdi], r10
    *(uint8_t*)0x7fff001fedb7 = 0x2a;
    *(uint8_t*)0x7fff001fedb6 = 0xc2;
    *(uint8_t*)0x7fff001fedb5 = 0x54;
    *(uint8_t*)0x7fff001fedb4 = 0x50;
    *(uint8_t*)0x7fff001fedb3 = 0x14;
    *(uint8_t*)0x7fff001fedb2 = 0x1a;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v3115;

    // 0x1411ad86d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe1;
    *(uint8_t*)0x7fff001feda6 = 0xf5;
    *(uint8_t*)0x7fff001feda5 = 0xf6;
    *(uint8_t*)0x7fff001feda4 = 0xe6;
    *(uint8_t*)0x7fff001feda3 = 0x2;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0x17;
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x1411ad874: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3011;

    // 0x1411ad8a2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3442;

    // 0x1411ad8c9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3339;

    // 0x1411ad8db: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x1411ada16: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x86dc6c4c37cbb2fa;

    // 0x1411adae0: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4117;

    // 0x1411adb3a: cmp r13, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x1411adb69: movzx ecx, r15b
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x1411adb6d: and r14d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1411adb70: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t653;
    *(uint8_t*)0x7fff001fedde = t654;
    *(uint8_t*)0x7fff001feddd = t655;
    *(uint8_t*)0x7fff001feddc = t656;
    *(uint8_t*)0x7fff001feddb = t657;
    *(uint8_t*)0x7fff001fedda = t658;
    *(uint8_t*)0x7fff001fedd9 = t659;
    *(uint64_t*)0x7fff001fedd8 = v4289;

    // 0x1411adb7e: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t660;
    *(uint8_t*)0x7fff001fedee = t661;
    *(uint8_t*)0x7fff001feded = t662;
    *(uint8_t*)0x7fff001fedec = t663;
    *(uint8_t*)0x7fff001fedeb = t664;
    *(uint8_t*)0x7fff001fedea = t665;
    *(uint8_t*)0x7fff001fede9 = t666;
    *(uint64_t*)0x7fff001fede8 = v4318;

    // 0x1411adc62: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4586;

    // 0x1411adc99: mov qword ptr [r12 + rdi], rax
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4652;

    // 0x1411adcb4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf165dcd8ec7c4f22;

    // 0x1411adcc7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4706;

    // 0x1411adcfa: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x3;
    *(uint8_t*)0x7fff001fed96 = 0xd2;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0xb6;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x6d;
    *(uint64_t*)0x7fff001fed90 = v4777;

    // 0x1411adde4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5045;

    // 0x1411ade33: cmp r9, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x1411ade56: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5161;

    // 0x1411adec9: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t668;
    *(uint8_t*)0x7fff001fedae = t669;
    *(uint8_t*)0x7fff001fedad = t670;
    *(uint8_t*)0x7fff001fedac = t671;
    *(uint8_t*)0x7fff001fedab = t672;
    *(uint8_t*)0x7fff001fedaa = t673;
    *(uint8_t*)0x7fff001feda9 = t674;
    *(uint64_t*)0x7fff001feda8 = v5333;

    // 0x1411adf0d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5394;

    // 0x1411adf5b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5485;

    // 0x1411adf7e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5527;

    // 0x1411adf99: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5568;

    // 0x1411adfdb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t679;
    *(uint8_t*)0x7fff001fedfa = t680;
    *(uint8_t*)0x7fff001fedf9 = t681;
    *(uint64_t*)0x7fff001fedf8 = v5647;

    // 0x1411adfe6: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v5647;

    // 0x1411adfe9: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v5627;

    // 0x1411ae010: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5718;

    // 0x1411ae023: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5749;

    // 0x1411ae094: mov qword ptr [r15 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t689;
    *(uint8_t*)0x7fff001feece = t690;
    *(uint8_t*)0x7fff001feecd = t691;
    *(uint8_t*)0x7fff001feecc = t692;
    *(uint8_t*)0x7fff001feecb = t693;
    *(uint8_t*)0x7fff001feeca = t694;
    *(uint8_t*)0x7fff001feec9 = t695;
    *(uint64_t*)0x7fff001feec8 = v5878;

    // 0x1411ae0d3: mov qword ptr [r15 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v5951;

    // 0x1411ae106: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v6006;

    // 0x1411ae11e: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6035;

    // 0x1411ae14b: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v6094;

    // 0x1411ae182: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6149;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6238;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v6015;
    *(uint8_t*)0x7fff001ff00e = v6016;
    *(uint8_t*)0x7fff001ff00d = v6017;
    *(uint8_t*)0x7fff001ff00c = v6018;
    *(uint8_t*)0x7fff001ff00b = v6019;
    *(uint8_t*)0x7fff001ff00a = v6020;
    *(uint8_t*)0x7fff001ff009 = v6021;
    *(uint128_t*)0x7fff001ff008 = v6324;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6385;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6476;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6537;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5960;
    *(uint8_t*)0x7fff001fef8e = v5961;
    *(uint8_t*)0x7fff001fef8d = v5962;
    *(uint8_t*)0x7fff001fef8c = v5963;
    *(uint8_t*)0x7fff001fef8b = v5964;
    *(uint8_t*)0x7fff001fef8a = v5965;
    *(uint8_t*)0x7fff001fef89 = v5966;
    *(uint128_t*)0x7fff001fef88 = v6568;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6599;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5887;
    *(uint8_t*)0x7fff001fef26 = v5888;
    *(uint8_t*)0x7fff001fef25 = v5889;
    *(uint8_t*)0x7fff001fef24 = v5890;
    *(uint8_t*)0x7fff001fef23 = v5891;
    *(uint8_t*)0x7fff001fef22 = v5892;
    *(uint8_t*)0x7fff001fef21 = v5893;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6780;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t724;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6871;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t725;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6932;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t726;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5680;
    *(uint8_t*)0x7fff001feea6 = v5681;
    *(uint8_t*)0x7fff001feea5 = v5682;
    *(uint8_t*)0x7fff001feea4 = v5683;
    *(uint8_t*)0x7fff001feea3 = v5684;
    *(uint8_t*)0x7fff001feea2 = v5685;
    *(uint8_t*)0x7fff001feea1 = v5686;
    *(uint8_t*)0x7fff001fee9f = v5669;
    *(uint8_t*)0x7fff001fee9e = v5670;
    *(uint8_t*)0x7fff001fee9d = v5671;
    *(uint8_t*)0x7fff001fee9c = v5672;
    *(uint8_t*)0x7fff001fee9b = v5673;
    *(uint8_t*)0x7fff001fee9a = v5674;
    *(uint8_t*)0x7fff001fee99 = v5675;
    *(uint128_t*)0x7fff001fee98 = v7023;

    // 0x1425aea84: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t727;
    *(uint8_t*)0x7fff001fee9e = t728;
    *(uint8_t*)0x7fff001fee9d = t729;
    *(uint8_t*)0x7fff001fee9c = t730;
    *(uint8_t*)0x7fff001fee9b = t731;
    *(uint8_t*)0x7fff001fee9a = t732;
    *(uint8_t*)0x7fff001fee99 = t733;
    *(uint64_t*)0x7fff001fee98 = v7078;

    // 0x1425aea95: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t734;
    *(uint8_t*)0x7fff001ff03e = t735;
    *(uint8_t*)0x7fff001ff03d = t736;
    *(uint8_t*)0x7fff001ff03c = t737;
    *(uint8_t*)0x7fff001ff03b = t738;
    *(uint8_t*)0x7fff001ff03a = t739;
    *(uint8_t*)0x7fff001ff039 = t740;
    *(uint64_t*)0x7fff001ff038 = v7099;

    // 0x1411ad659: push rbp
    *(uint8_t*)0x7fff001fee87 = t741;
    *(uint8_t*)0x7fff001fee86 = t742;
    *(uint8_t*)0x7fff001fee85 = t743;
    *(uint8_t*)0x7fff001fee84 = t744;
    *(uint8_t*)0x7fff001fee83 = t745;
    *(uint8_t*)0x7fff001fee82 = t746;
    *(uint8_t*)0x7fff001fee81 = t747;
    *(uint64_t*)0x7fff001fee80 = v6234;

    // 0x1411ad668: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t748;
    *(uint8_t*)0x7fff001fee0e = t749;
    *(uint8_t*)0x7fff001fee0d = t750;
    *(uint8_t*)0x7fff001fee0c = t751;
    *(uint8_t*)0x7fff001fee0b = t752;
    *(uint8_t*)0x7fff001fee0a = t753;
    *(uint8_t*)0x7fff001fee09 = t754;
    *(uint64_t*)0x7fff001fee08 = v7160;

    // 0x1411ad6ad: cmp rcx, rdx
    *(bytes<0>*)<sym> = t755;

    // 0x1411ad6c0: cmp rcx, rsi
    *(bytes<0>*)<sym> = t756;

    // 0x1411ad6c9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee78 = v7245;

    // 0x1411ad6da: cmp rcx, rsi
    *(bytes<0>*)<sym> = t757;

    // 0x1411ad6e1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee70 = v7277;

    // 0x1411ad6f1: cmp rcx, rsi
    *(bytes<0>*)<sym> = t758;

    // 0x1411ad6f7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fee48 = v7307;

    // 0x1411ad713: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t759;
    *(uint8_t*)0x7fff001fee5e = t760;
    *(uint8_t*)0x7fff001fee5d = t761;
    *(uint8_t*)0x7fff001fee5c = t762;
    *(uint8_t*)0x7fff001fee5b = t763;
    *(uint8_t*)0x7fff001fee5a = t764;
    *(uint8_t*)0x7fff001fee59 = t765;
    *(uint64_t*)0x7fff001fee58 = v7351;

    // 0x1411ad72f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = t766;
    *(uint8_t*)0x7fff001fee36 = t767;
    *(uint8_t*)0x7fff001fee35 = t768;
    *(uint8_t*)0x7fff001fee34 = t769;
    *(uint8_t*)0x7fff001fee33 = t770;
    *(uint8_t*)0x7fff001fee32 = t771;
    *(uint8_t*)0x7fff001fee31 = t772;
    *(uint64_t*)0x7fff001fee30 = v7368;

    // 0x1411ad73b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee1f = t773;
    *(uint8_t*)0x7fff001fee1e = t774;
    *(uint8_t*)0x7fff001fee1d = t775;
    *(uint8_t*)0x7fff001fee1c = t776;
    *(uint8_t*)0x7fff001fee1b = t777;
    *(uint8_t*)0x7fff001fee1a = t778;
    *(uint8_t*)0x7fff001fee19 = t779;
    *(uint64_t*)0x7fff001fee18 = v7381;

    // 0x1411ad747: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fee40 = v7394;

    // 0x1411ad755: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fee07 = t780;
    *(uint8_t*)0x7fff001fee06 = t781;
    *(uint8_t*)0x7fff001fee05 = t782;
    *(uint8_t*)0x7fff001fee04 = t783;
    *(uint8_t*)0x7fff001fee03 = t784;
    *(uint8_t*)0x7fff001fee02 = t785;
    *(uint8_t*)0x7fff001fee01 = t786;
    *(uint64_t*)0x7fff001fee00 = v7364;

    // 0x1411ad759: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fedc7 = t780;
    *(uint8_t*)0x7fff001fedc6 = t781;
    *(uint8_t*)0x7fff001fedc5 = t782;
    *(uint8_t*)0x7fff001fedc4 = t783;
    *(uint8_t*)0x7fff001fedc3 = t784;
    *(uint8_t*)0x7fff001fedc2 = t785;
    *(uint8_t*)0x7fff001fedc1 = t786;
    *(uint64_t*)0x7fff001fedc0 = v7364;

    // 0x1411ad7ae: mov qword ptr [r9 + r10], r8
    *(uint8_t*)0x7fff001fee07 = t787;
    *(uint8_t*)0x7fff001fee06 = t788;
    *(uint8_t*)0x7fff001fee05 = t789;
    *(uint8_t*)0x7fff001fee04 = t790;
    *(uint8_t*)0x7fff001fee03 = t791;
    *(uint8_t*)0x7fff001fee02 = t792;
    *(uint8_t*)0x7fff001fee01 = t793;
    *(uint64_t*)0x7fff001fee00 = v7489;

    // 0x1411ad7b2: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001feddf = t794;
    *(uint8_t*)0x7fff001fedde = t795;
    *(uint8_t*)0x7fff001feddd = t796;
    *(uint8_t*)0x7fff001feddc = t797;
    *(uint8_t*)0x7fff001feddb = t798;
    *(uint8_t*)0x7fff001fedda = t799;
    *(uint8_t*)0x7fff001fedd9 = t800;
    *(uint64_t*)0x7fff001fedd8 = v7470;

    // 0x1411ad7c9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7333;

    // 0x1411ad7d7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fedcf = t801;
    *(uint8_t*)0x7fff001fedce = t802;
    *(uint8_t*)0x7fff001fedcd = t803;
    *(uint8_t*)0x7fff001fedcc = t804;
    *(uint8_t*)0x7fff001fedcb = t805;
    *(uint8_t*)0x7fff001fedca = t806;
    *(uint8_t*)0x7fff001fedc9 = t807;
    *(uint64_t*)0x7fff001fedc8 = v7055;

    // 0x1411ad83c: cmp rcx, rax
    *(bytes<0>*)<sym> = t808;

    // 0x1411ad84f: mov qword ptr [rax + rdi], r10
    *(uint8_t*)0x7fff001fee07 = t794;
    *(uint8_t*)0x7fff001fee06 = t795;
    *(uint8_t*)0x7fff001fee05 = t796;
    *(uint8_t*)0x7fff001fee04 = t797;
    *(uint8_t*)0x7fff001fee03 = t798;
    *(uint8_t*)0x7fff001fee02 = t799;
    *(uint8_t*)0x7fff001fee01 = t800;
    *(uint64_t*)0x7fff001fee00 = v7470;

    // 0x1411ad86d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedf7 = t809;
    *(uint8_t*)0x7fff001fedf6 = t810;
    *(uint8_t*)0x7fff001fedf5 = t811;
    *(uint8_t*)0x7fff001fedf4 = t812;
    *(uint8_t*)0x7fff001fedf3 = t813;
    *(uint8_t*)0x7fff001fedf2 = t814;
    *(uint8_t*)0x7fff001fedf1 = t815;
    *(uint64_t*)0x7fff001fedf0 = v7175;

    // 0x1411ad874: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v7366;

    // 0x1411ad8a2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t816;
    *(uint8_t*)0x7fff001fee6e = t817;
    *(uint8_t*)0x7fff001fee6d = t818;
    *(uint8_t*)0x7fff001fee6c = t819;
    *(uint8_t*)0x7fff001fee6b = t820;
    *(uint8_t*)0x7fff001fee6a = t821;
    *(uint8_t*)0x7fff001fee69 = t822;
    *(uint64_t*)0x7fff001fee68 = v7797;

    // 0x1411ad8c9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee60 = v7694;

    // 0x1411ad8cd: movzx ecx, r13b
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x1411ad8db: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee57 = t825;
    *(uint8_t*)0x7fff001fee56 = t826;
    *(uint8_t*)0x7fff001fee55 = t827;
    *(uint8_t*)0x7fff001fee54 = t828;
    *(uint8_t*)0x7fff001fee53 = t829;
    *(uint8_t*)0x7fff001fee52 = t830;
    *(uint8_t*)0x7fff001fee51 = t831;
    *(uint64_t*)0x7fff001fee50 = v7879;

    // 0x1411ada16: cmp r14, rcx
    *(bytes<0>*)<sym> = t832;

    // 0x1411ada1d: and r8d, ebx
    *(bytes<0>*)<sym> = t833;

    // 0x1411adad6: mov r9d, eax
    *(bytes<0>*)<sym> = t834;

    // 0x1411adadd: and r9d, r15d
    *(bytes<0>*)<sym> = t835;

    // 0x1411adae0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = v8477;

    // 0x1411adb3a: cmp r13, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x1411adb69: movzx ecx, r15b
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x1411adb6d: and r14d, ecx
    *(bytes<0>*)<sym> = t846;

    // 0x1411adb70: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee2f = t847;
    *(uint8_t*)0x7fff001fee2e = t848;
    *(uint8_t*)0x7fff001fee2d = t849;
    *(uint8_t*)0x7fff001fee2c = t850;
    *(uint8_t*)0x7fff001fee2b = t851;
    *(uint8_t*)0x7fff001fee2a = t852;
    *(uint8_t*)0x7fff001fee29 = t853;
    *(uint64_t*)0x7fff001fee28 = v8649;

    // 0x1411adb7e: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee3f = t854;
    *(uint8_t*)0x7fff001fee3e = t855;
    *(uint8_t*)0x7fff001fee3d = t856;
    *(uint8_t*)0x7fff001fee3c = t857;
    *(uint8_t*)0x7fff001fee3b = t858;
    *(uint8_t*)0x7fff001fee3a = t859;
    *(uint8_t*)0x7fff001fee39 = t860;
    *(uint64_t*)0x7fff001fee38 = v8678;

    // 0x1411adc46: mov ebx, eax
    *(bytes<0>*)<sym> = t834;

    // 0x1411adc5f: movzx eax, bl
    *(bytes<0>*)<sym> = t861;
    *(bytes<0>*)<sym> = t862;

    // 0x1411adc62: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t863;
    *(uint8_t*)0x7fff001fee76 = t864;
    *(uint8_t*)0x7fff001fee75 = t865;
    *(uint8_t*)0x7fff001fee74 = t866;
    *(uint8_t*)0x7fff001fee73 = t867;
    *(uint8_t*)0x7fff001fee72 = t868;
    *(uint8_t*)0x7fff001fee71 = t869;
    *(uint64_t*)0x7fff001fee70 = v8949;

    // 0x1411adc99: mov qword ptr [r12 + rdi], rax
    *(uint8_t*)0x7fff001fee07 = t870;
    *(uint8_t*)0x7fff001fee06 = t871;
    *(uint8_t*)0x7fff001fee05 = t872;
    *(uint8_t*)0x7fff001fee04 = t873;
    *(uint8_t*)0x7fff001fee03 = t874;
    *(uint8_t*)0x7fff001fee02 = t875;
    *(uint8_t*)0x7fff001fee01 = t876;
    *(uint64_t*)0x7fff001fee00 = v9015;

    // 0x1411adcb4: cmp r9, rax
    *(bytes<0>*)<sym> = t877;

    // 0x1411adcbf: movzx eax, bl
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x1411adcc2: and ecx, eax
    *(bytes<0>*)<sym> = t880;

    // 0x1411adcc7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t881;
    *(uint8_t*)0x7fff001fee6e = t882;
    *(uint8_t*)0x7fff001fee6d = t883;
    *(uint8_t*)0x7fff001fee6c = t884;
    *(uint8_t*)0x7fff001fee6b = t885;
    *(uint8_t*)0x7fff001fee6a = t886;
    *(uint8_t*)0x7fff001fee69 = t887;
    *(uint64_t*)0x7fff001fee68 = v9072;

    // 0x1411adcfa: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fede7 = t888;
    *(uint8_t*)0x7fff001fede6 = t889;
    *(uint8_t*)0x7fff001fede5 = t890;
    *(uint8_t*)0x7fff001fede4 = t891;
    *(uint8_t*)0x7fff001fede3 = t892;
    *(uint8_t*)0x7fff001fede2 = t893;
    *(uint8_t*)0x7fff001fede1 = t894;
    *(uint64_t*)0x7fff001fede0 = v9143;

    // 0x1411addc3: mov edx, r10d
    *(bytes<0>*)<sym> = t895;

    // 0x1411adde1: movzx edx, dl
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x1411adde4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = t898;
    *(uint8_t*)0x7fff001fedee = t899;
    *(uint8_t*)0x7fff001feded = t900;
    *(uint8_t*)0x7fff001fedec = t901;
    *(uint8_t*)0x7fff001fedeb = t902;
    *(uint8_t*)0x7fff001fedea = t903;
    *(uint8_t*)0x7fff001fede9 = t904;
    *(uint64_t*)0x7fff001fede8 = v9414;

    // 0x1411ade33: cmp r9, rcx
    *(bytes<0>*)<sym> = t905;

    // 0x1411ade56: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee7f = t906;
    *(uint8_t*)0x7fff001fee7e = t907;
    *(uint8_t*)0x7fff001fee7d = t908;
    *(uint8_t*)0x7fff001fee7c = t909;
    *(uint8_t*)0x7fff001fee7b = t910;
    *(uint8_t*)0x7fff001fee7a = t911;
    *(uint8_t*)0x7fff001fee79 = t912;
    *(uint64_t*)0x7fff001fee78 = v9530;

    // 0x1411ade5a: movzx eax, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x1411ade5d: and edi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x1411adec9: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedff = t916;
    *(uint8_t*)0x7fff001fedfe = t917;
    *(uint8_t*)0x7fff001fedfd = t918;
    *(uint8_t*)0x7fff001fedfc = t919;
    *(uint8_t*)0x7fff001fedfb = t920;
    *(uint8_t*)0x7fff001fedfa = t921;
    *(uint8_t*)0x7fff001fedf9 = t922;
    *(uint64_t*)0x7fff001fedf8 = v9705;

    // 0x1411adf0d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee57 = t923;
    *(uint8_t*)0x7fff001fee56 = t924;
    *(uint8_t*)0x7fff001fee55 = t925;
    *(uint8_t*)0x7fff001fee54 = t926;
    *(uint8_t*)0x7fff001fee53 = t927;
    *(uint8_t*)0x7fff001fee52 = t928;
    *(uint8_t*)0x7fff001fee51 = t929;
    *(uint64_t*)0x7fff001fee50 = v9766;

    // 0x1411adf2e: movzx r14d, r8b
    *(bytes<0>*)<sym> = t930;
    *(bytes<0>*)<sym> = t931;

    // 0x1411adf32: and r14d, 1
    *(bytes<0>*)<sym> = t932;

    // 0x1411adf5b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t933;
    *(uint8_t*)0x7fff001fee76 = t934;
    *(uint8_t*)0x7fff001fee75 = t935;
    *(uint8_t*)0x7fff001fee74 = t936;
    *(uint8_t*)0x7fff001fee73 = t937;
    *(uint8_t*)0x7fff001fee72 = t938;
    *(uint8_t*)0x7fff001fee71 = t939;
    *(uint64_t*)0x7fff001fee70 = v9860;

    // 0x1411adf7e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee67 = t940;
    *(uint8_t*)0x7fff001fee66 = t941;
    *(uint8_t*)0x7fff001fee65 = t942;
    *(uint8_t*)0x7fff001fee64 = t943;
    *(uint8_t*)0x7fff001fee63 = t944;
    *(uint8_t*)0x7fff001fee62 = t945;
    *(uint8_t*)0x7fff001fee61 = t946;
    *(uint64_t*)0x7fff001fee60 = v9902;

    // 0x1411adf99: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee5f = t947;
    *(uint8_t*)0x7fff001fee5e = t948;
    *(uint8_t*)0x7fff001fee5d = t949;
    *(uint8_t*)0x7fff001fee5c = t950;
    *(uint8_t*)0x7fff001fee5b = t951;
    *(uint8_t*)0x7fff001fee5a = t952;
    *(uint8_t*)0x7fff001fee59 = t953;
    *(uint64_t*)0x7fff001fee58 = v9943;

    // 0x1411adfdb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = t954;
    *(uint8_t*)0x7fff001fee4e = t955;
    *(uint8_t*)0x7fff001fee4d = t956;
    *(uint8_t*)0x7fff001fee4c = t957;
    *(uint8_t*)0x7fff001fee4b = t958;
    *(uint8_t*)0x7fff001fee4a = t959;
    *(uint8_t*)0x7fff001fee49 = t960;
    *(uint64_t*)0x7fff001fee48 = v10022;

    // 0x1411adfe6: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee9f = t954;
    *(uint8_t*)0x7fff001fee9e = t955;
    *(uint8_t*)0x7fff001fee9d = t956;
    *(uint8_t*)0x7fff001fee9c = t957;
    *(uint8_t*)0x7fff001fee9b = t958;
    *(uint8_t*)0x7fff001fee9a = t959;
    *(uint8_t*)0x7fff001fee99 = t960;
    *(uint64_t*)0x7fff001fee98 = v10022;

    // 0x1411adfe9: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001feea7 = t961;
    *(uint8_t*)0x7fff001feea6 = t962;
    *(uint8_t*)0x7fff001feea5 = t963;
    *(uint8_t*)0x7fff001feea4 = t964;
    *(uint8_t*)0x7fff001feea3 = t965;
    *(uint8_t*)0x7fff001feea2 = t966;
    *(uint8_t*)0x7fff001feea1 = t967;
    *(uint64_t*)0x7fff001feea0 = v10002;

    // 0x1411ae010: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t968;
    *(uint8_t*)0x7fff001fee46 = t969;
    *(uint8_t*)0x7fff001fee45 = t970;
    *(uint8_t*)0x7fff001fee44 = t971;
    *(uint8_t*)0x7fff001fee43 = t972;
    *(uint8_t*)0x7fff001fee42 = t973;
    *(uint8_t*)0x7fff001fee41 = t974;
    *(uint64_t*)0x7fff001fee40 = v10093;

    // 0x1411ae023: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee7f = t975;
    *(uint8_t*)0x7fff001fee7e = t976;
    *(uint8_t*)0x7fff001fee7d = t977;
    *(uint8_t*)0x7fff001fee7c = t978;
    *(uint8_t*)0x7fff001fee7b = t979;
    *(uint8_t*)0x7fff001fee7a = t980;
    *(uint8_t*)0x7fff001fee79 = t981;
    *(uint64_t*)0x7fff001fee78 = v10124;

    // 0x1411ae094: mov qword ptr [r15 + 0x88], r13
    *(uint8_t*)0x7fff001fef27 = t982;
    *(uint8_t*)0x7fff001fef26 = t983;
    *(uint8_t*)0x7fff001fef25 = t984;
    *(uint8_t*)0x7fff001fef24 = t985;
    *(uint8_t*)0x7fff001fef23 = t986;
    *(uint8_t*)0x7fff001fef22 = t987;
    *(uint8_t*)0x7fff001fef21 = t988;
    *(uint64_t*)0x7fff001fef20 = v10253;

    // 0x1411ae0d3: mov qword ptr [r15 + 0xf0], r12
    *(uint8_t*)0x7fff001fef8f = t989;
    *(uint8_t*)0x7fff001fef8e = t990;
    *(uint8_t*)0x7fff001fef8d = t991;
    *(uint8_t*)0x7fff001fef8c = t992;
    *(uint8_t*)0x7fff001fef8b = t993;
    *(uint8_t*)0x7fff001fef8a = t994;
    *(uint8_t*)0x7fff001fef89 = t995;
    *(uint64_t*)0x7fff001fef88 = v10326;

    // 0x1411ae106: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001ff00f = t996;
    *(uint8_t*)0x7fff001ff00e = t997;
    *(uint8_t*)0x7fff001ff00d = t998;
    *(uint8_t*)0x7fff001ff00c = t999;
    *(uint8_t*)0x7fff001ff00b = t1000;
    *(uint8_t*)0x7fff001ff00a = t1001;
    *(uint8_t*)0x7fff001ff009 = t1002;
    *(uint64_t*)0x7fff001ff008 = v10381;

    // 0x1411ae11e: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t1003;
    *(uint8_t*)0x7fff001ff036 = t1004;
    *(uint8_t*)0x7fff001ff035 = t1005;
    *(uint8_t*)0x7fff001ff034 = t1006;
    *(uint8_t*)0x7fff001ff033 = t1007;
    *(uint8_t*)0x7fff001ff032 = t1008;
    *(uint8_t*)0x7fff001ff031 = t1009;
    *(uint64_t*)0x7fff001ff030 = v10410;

    // 0x1411ae14b: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t1010;
    *(uint8_t*)0x7fff001ff03e = t1011;
    *(uint8_t*)0x7fff001ff03d = t1012;
    *(uint8_t*)0x7fff001ff03c = t1013;
    *(uint8_t*)0x7fff001ff03b = t1014;
    *(uint8_t*)0x7fff001ff03a = t1015;
    *(uint8_t*)0x7fff001ff039 = t1016;
    *(uint64_t*)0x7fff001ff038 = v10469;

    // 0x1411ae182: mov qword ptr [r15 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff047 = t1017;
    *(uint8_t*)0x7fff001ff046 = t1018;
    *(uint8_t*)0x7fff001ff045 = t1019;
    *(uint8_t*)0x7fff001ff044 = t1020;
    *(uint8_t*)0x7fff001ff043 = t1021;
    *(uint8_t*)0x7fff001ff042 = t1022;
    *(uint8_t*)0x7fff001ff041 = t1023;
    *(uint64_t*)0x7fff001ff040 = v10524;

    // 0x14041f1e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x41;
    *(uint8_t*)0x7fff001fee91 = 0xf1;
    *(uint64_t*)0x7fff001fee90 = 0x14041f1e6;
```
