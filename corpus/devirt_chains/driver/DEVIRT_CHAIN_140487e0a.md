# Devirtualized pseudocode — chain driver_140487e0a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487e0a` |
| seed | `0x10a544146876895e` |
| insns_emulated | `4000` |
| expected_insns | `1174` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x358368c77a1d979c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2560 |
| raw mem_writes | 5432 |
| stmts after lifting | 7992 |
| constant-only writes before fold | 5486 |
| constant-only writes after fold  | 5486 |
| byte-stores coalesced | 316 |
| stmts killed by DCE | 4516 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x86a2a3cab26cb8b3
   rdx = 0x0
   r12 = 0x86caf4878f36072a
   r13 = 0x7fff001ff030
   rsp = 0x7fff001fefa8
   rip = 0x358368c77a1d979e
```

## CSE common sub-expressions

```
    t1 = (v4065 * v3472)
    t2 = (v4111 * v3472)
    t3 = (v4113 + v3823)
    t4 = (v4117 - v4058)
    t5 = (v4144 + v4136)
    t6 = concat(extract<63:8>(v4136), 0x1)
    t7 = (v4058 + v4082)
    t8 = (v4169 + v4165)
    t9 = zext<?>(v4200)
   t10 = zext<?>(v4203)
   t11 = (v4211 * v2994)
   t12 = zext<?>(v4217)
   t13 = zext<?>(v4222)
   t14 = zext<?>(v4232)
   t15 = zext<?>(v4241)
   t16 = (v4249 >> 0x17)
   t17 = zext<?>(v4260)
   t18 = zext<?>(v4263)
   t19 = (v4271 >> 0x17)
   t20 = concat(0x0, (((~(v4289) & ~(v4293)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v4297)
   t22 = zext<?>(v4306)
   t23 = zext<?>(v4311)
   t24 = concat(0x0, ((v4339 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4347)
   t26 = (v4356 << 0x17)
   t27 = (v4242 | v4358)
   t28 = (v4372 >> 0x2e)
   t29 = (v4394 >> 0x2e)
   t30 = zext<?>(v4403)
   t31 = concat(0x0, (((~(v4421) & ~(v4425)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v4441 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4445)
   t34 = zext<?>(v4453)
   t35 = concat(0x0, ((v4473 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4477)
   t37 = zext<?>(v4485)
   t38 = zext<?>(v4494)
   t39 = (v4495 << 0x2e)
   t40 = (v4365 & v4510)
   t41 = (v4512 | v4503)
   t42 = zext<?>(v4539)
   t43 = zext<?>(v4542)
   t44 = (v4553 - v4526)
   t45 = zext<?>(v4597)
   t46 = zext<?>(v4613)
   t47 = (v4614 << 0x17)
   t48 = (v4598 | v4624)
   t49 = zext<?>(v4638)
   t50 = zext<?>(v4654)
   t51 = (v4655 << 0x2e)
   t52 = (v4631 & v4510)
   t53 = (v4670 | v4663)
   t54 = (v4695 - v4677)
   t55 = (v5104 ^ v5100)
   t56 = (v5106 * v5100)
   t57 = (v5117 >> 0x3c)
   t58 = (v5126 >> 0x20)
   t59 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t60 = (v5135 ^ v5113)
   t61 = (v5151 ^ v5149)
   t62 = (v5153 * v5149)
   t63 = (v5164 >> 0x3c)
   t64 = (v5173 >> 0x20)
   t65 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
   t66 = (v5142 * v5100)
   t67 = (v5182 ^ v5160)
   t68 = (v5193 * v5149)
   t69 = (v5189 ^ v5200)
   t70 = (v5213 ^ v5211)
   t71 = (v5215 * v5211)
   t72 = (v5226 >> 0x3c)
   t73 = (v5235 >> 0x20)
   t74 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t75 = (v5251 ^ v5204)
   t76 = (v5244 ^ v5222)
   t77 = (v5260 * v5211)
   t78 = (v5267 ^ v5200)
   t79 = (v5278 ^ v5271)
   t80 = (v5280 | v5253)
   t81 = (v5296 ^ v5294)
   t82 = (v5300 * v5294)
   t83 = (v5311 >> 0x3c)
   t84 = (v5320 >> 0x20)
   t85 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t86 = (v5329 ^ v5307)
   t87 = (v5336 * v5294)
   t88 = (v5343 ^ v5200)
   t89 = (v5354 ^ v5347)
   t90 = (v5356 | v5287)
   t91 = concat(0x0, ((v5410 == 1) ? 0x1 : 0x0))
   t92 = (v5438 ^ v5436)
   t93 = (v5440 * v5436)
   t94 = (v5451 >> 0x3c)
   t95 = (v5460 >> 0x20)
   t96 = (v5462 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
   t97 = (v5469 ^ v5447)
   t98 = (v5476 * v5436)
   t99 = (v5483 ^ v5200)
  t100 = (v5534 + v5515)
  t101 = (v5611 * v2994)
  t102 = zext<?>(v5634)
  t103 = zext<?>(v5637)
  t104 = (v5678 >> 0x17)
  t105 = concat(0x0, (((~(v5696) & ~(v5700)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5704)
  t107 = (v5713 << 0x17)
  t108 = (v5638 | v5723)
  t109 = (v5613 >> 0x2e)
  t110 = zext<?>(v5753)
  t111 = zext<?>(v5762)
  t112 = concat(0x0, (((~(v5779) & ~(v5783)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v5805 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5809)
  t115 = zext<?>(v5817)
  t116 = zext<?>(v5825)
  t117 = (v5826 << 0x2e)
  t118 = (v5730 & v5841)
  t119 = (v5843 | v5834)
  t120 = (v5859 ^ v5857)
  t121 = (v5861 * v5857)
  t122 = (v5872 >> 0x3c)
  t123 = (v5881 >> 0x20)
  t124 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
  t125 = (v5890 ^ v5868)
  t126 = (v5908 * v5857)
  t127 = (v5921 ^ v5919)
  t128 = (v5923 * v5919)
  t129 = (v5934 >> 0x3c)
  t130 = (v5943 >> 0x20)
  t131 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
  t132 = (v5952 ^ v5930)
  t133 = (v5959 * v5919)
  t134 = (v5966 ^ v5915)
  t135 = (v5977 ^ v5970)
  t136 = (v5988 ^ v5986)
  t137 = (v5990 * v5986)
  t138 = (v6001 >> 0x3c)
  t139 = (v6010 >> 0x20)
  t140 = (v6012 >> (zext<64>(extract<7:0>(v6003)) & 0x3f))
  t141 = (v6019 ^ v5997)
  t142 = (v6026 * v5986)
  t143 = (v6033 ^ v5915)
  t144 = (v6044 ^ v6037)
  t145 = (v6046 | v5979)
  t146 = concat(extract<63:8>(v5997), ((v6058 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v5997), 0x0)
  t148 = (v6071 ^ v6069)
  t149 = (v6073 * v6069)
  t150 = (v6084 >> 0x3c)
  t151 = (v6093 >> 0x20)
  t152 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t153 = (v6102 ^ v6080)
  t154 = (v6109 * v6069)
  t155 = (v6116 ^ v5915)
  t156 = concat(0x0, ((v6142 == 1) ? 0x1 : 0x0))
  t157 = (v6150 ^ v6148)
  t158 = (v6152 * v6148)
  t159 = (v6163 >> 0x3c)
  t160 = (v6172 >> 0x20)
  t161 = (v6174 >> (zext<64>(extract<7:0>(v6165)) & 0x3f))
  t162 = (v6181 ^ v6159)
  t163 = (v6208 * v6148)
  t164 = (v6215 ^ v5915)
  t165 = (v6266 + v6258)
  t166 = (v6300 ^ v6296)
  t167 = (v6302 * v6296)
  t168 = (v6313 >> 0x3c)
  t169 = (v6322 >> 0x20)
  t170 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
  t171 = (v6331 ^ v6309)
  t172 = (v6348 * v6296)
  t173 = (v6361 ^ v6359)
  t174 = (v6363 * v6359)
  t175 = (v6374 >> 0x3c)
  t176 = (v6383 >> 0x20)
  t177 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
  t178 = (v6392 ^ v6370)
  t179 = (v6399 * v6359)
  t180 = (v6355 ^ v6406)
  t181 = (v6419 ^ v6417)
  t182 = (v6421 * v6417)
  t183 = (v6432 >> 0x3c)
  t184 = (v6441 >> 0x20)
  t185 = (v6443 >> (zext<64>(extract<7:0>(v6434)) & 0x3f))
  t186 = (v6457 ^ v6410)
  t187 = (v6450 ^ v6428)
  t188 = (v6466 * v6417)
  t189 = (v6473 ^ v6406)
  t190 = (v6484 ^ v6477)
  t191 = concat(extract<63:8>(v6477), 0x0)
  t192 = (v6486 | v6459)
  t193 = concat(extract<63:8>(v6510), ((v6515 == 1) ? 0x1 : 0x0))
  t194 = (v6521 ^ v6519)
  t195 = (v6523 * v6519)
  t196 = (v6534 >> 0x3c)
  t197 = (v6543 >> 0x20)
  t198 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t199 = (v6552 ^ v6530)
  t200 = (v6587 * v6519)
  t201 = concat(extract<63:8>(v6510), 0x0)
  t202 = (v6594 ^ v6406)
  t203 = concat(0x0, ((v6627 == 1) ? 0x1 : 0x0))
  t204 = (v6298 ^ v6640)
  t205 = (v6642 * v6640)
  t206 = (v6653 >> 0x3c)
  t207 = (v6662 >> 0x20)
  t208 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t209 = (v6671 ^ v6649)
  t210 = (v6678 * v6640)
  t211 = (v6685 ^ v6406)
  t212 = (v6742 + v6734)
  t213 = (v6827 - v6829)
  t214 = zext<?>(v6855)
  t215 = zext<?>(v6858)
  t216 = (v6866 >> 0x1a)
  t217 = concat(0x0, ((v6886 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6894)
  t219 = (v6903 << 0x1a)
  t220 = (v6859 | v6905)
  t221 = (v6919 >> 0x34)
  t222 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v6944)
  t224 = zext<?>(v6952)
  t225 = (v6961 & v6912)
  t226 = (v6953 << 0x34)
  t227 = (v6963 - v6845)
  t228 = (v6977 + v6970)
  t229 = (v7045 ^ v7043)
  t230 = (v7047 * v7043)
  t231 = (v7058 >> 0x3c)
  t232 = (v7067 >> 0x20)
  t233 = (v7069 >> (zext<64>(extract<7:0>(v7060)) & 0x3f))
  t234 = (v7076 ^ v7054)
  t235 = (v7083 * v7043)
  t236 = (v5850 ^ v7094)
  t237 = (v7096 * v7094)
  t238 = (v7107 >> 0x3c)
  t239 = (v7116 >> 0x20)
  t240 = (v7118 >> (zext<64>(extract<7:0>(v7109)) & 0x3f))
  t241 = (v7125 ^ v7103)
  t242 = (v7132 * v7094)
  t243 = (v7139 ^ v7090)
  t244 = (v7150 ^ v7143)
  t245 = (v7159 + v7152)
  t246 = (v7169 + v7035)
  t247 = (v7191 * v6825)
  t248 = zext<?>(v7197)
  t249 = zext<?>(v7202)
  t250 = zext<?>(v7210)
  t251 = zext<?>(v7213)
  t252 = (v7221 >> 0x17)
  t253 = (v7230 >> 0x17)
  t254 = zext<?>(v7239)
  t255 = zext<?>(v7242)
  t256 = concat(0x0, (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v7267)
  t258 = zext<?>(v7276)
  t259 = zext<?>(v7285)
  t260 = (v7277 << 0x17)
  t261 = (v7214 | v7293)
  t262 = (v7193 >> 0x2e)
  t263 = (v7161 >> 0x2e)
  t264 = zext<?>(v7321)
  t265 = concat(0x0, (((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, ((v7359 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7363)
  t268 = zext<?>(v7371)
  t269 = zext<?>(v7379)
  t270 = (v7300 & v7388)
  t271 = (v7380 << 0x2e)
  t272 = (v7390 | v7397)
  t273 = (v7411 * v7404)
  t274 = (v7413 - v7183)
  t275 = zext<?>(v7482)
  t276 = zext<?>(v7485)
  t277 = zext<?>(v7493)
  t278 = zext<?>(v7496)
  t279 = (v7504 >> 0x1f)
  t280 = zext<?>(v7513)
  t281 = zext<?>(v7516)
  t282 = zext<?>(v7532)
  t283 = zext<?>(v7541)
  t284 = (v7533 << 0x1f)
  t285 = (v7497 | v7549)
  t286 = (v7563 >> 0x3e)
  t287 = concat(extract<63:8>(v7565), (extract<7:0>(v7565) + zext<?>(v7574)))
  t288 = (v7614 & v7556)
  t289 = zext<?>(v7624)
  t290 = (v7625 << 0x3e)
  t291 = (v7616 | v7627)
  t292 = (v7641 - v7634)
  t293 = (v7663 - v7634)
  t294 = (v7686 + v7678)
  t295 = (v7858 - v7856)
  t296 = (v7882 + v7856)
  t297 = (v7856 - v7905)
  t298 = (v8069 - v8067)
  t299 = (v8090 - v8067)
  t300 = (v8067 + v8086)
  t301 = (v8092 - v8086)
  t302 = (v8141 - v8139)
  t303 = (v8151 + v8139)
  t304 = (v8174 - v8176)
  t305 = (v8178 - v8195)
  t306 = (v8207 - v8176)
  t307 = (v8209 - v8195)
  t308 = (v8195 + v8176)
  t309 = (v8229 + v8199)
  t310 = (v8312 - v7808)
  t311 = (v8314 + v8322)
  t312 = (v8495 - v8493)
  t313 = (v8505 + v8497)
  t314 = (v8565 + v6219)
  t315 = (v9053 * v9051)
  t316 = (v9059 >> 0x20)
  t317 = (v9068 >> 0x3c)
  t318 = (v9061 >> (zext<64>(extract<7:0>(v9070)) & 0x3f))
  t319 = (v9077 ^ v9055)
  t320 = (v9084 * v9051)
  t321 = (v9091 ^ v9049)
  t322 = (v9102 * v9095)
  t323 = (v9108 ^ v9104)
  t324 = zext<?>(v9900)
  t325 = zext<?>(v9903)
  t326 = zext<?>(v9918)
  t327 = zext<?>(v9921)
  t328 = (v9929 >> 0x17)
  t329 = zext<?>(v9949)
  t330 = zext<?>(v9952)
  t331 = zext<?>(v9977)
  t332 = zext<?>(v9980)
  t333 = zext<?>(v9991)
  t334 = (v9981 << 0x17)
  t335 = (v9922 | v9999)
  t336 = (v10013 >> 0x2e)
  t337 = zext<?>(v10041)
  t338 = (v10042 << 0x2e)
  t339 = (v10006 & v10057)
  t340 = (v10059 | v10050)
  t341 = (v10119 - v10066)
  t342 = (v10381 + v10362)
  t343 = (v10423 + v10404)
  t344 = zext<?>(v10446)
  t345 = zext<?>(v10451)
  t346 = zext<?>(v10459)
  t347 = zext<?>(v10462)
  t348 = (v10470 >> 0x17)
  t349 = zext<?>(v10481)
  t350 = zext<?>(v10484)
  t351 = zext<?>(v10502)
  t352 = zext<?>(v10505)
  t353 = (v10506 << 0x17)
  t354 = (v10463 | v10518)
  t355 = zext<?>(v10532)
  t356 = (v10540 >> 0x2e)
  t357 = zext<?>(v10570)
  t358 = zext<?>(v10573)
  t359 = (v10574 << 0x2e)
  t360 = (v10525 & v10776)
  t361 = (v10778 | v10769)
  t362 = (v10794 - v10785)
  t363 = zext<?>(v10814)
  t364 = zext<?>(v10817)
  t365 = concat(0x0, ((v10834 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v10844)
  t367 = (v10847 << 0x17)
  t368 = (v10818 | v10849)
  t369 = concat(0x0, ((v10875 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v10879)
  t371 = zext<?>(v10889)
  t372 = (v10890 << 0x2e)
  t373 = (v10856 & v10776)
  t374 = (v10905 | v10898)
  t375 = (v10919 - v10912)
  t376 = zext<?>(v10952)
  t377 = zext<?>(v10955)
  t378 = concat(0x0, ((v10972 == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v10980)
  t380 = (v10989 << 0x17)
  t381 = (v10956 | v10991)
  t382 = concat(0x0, ((v11017 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v11021)
  t384 = zext<?>(v11029)
  t385 = (v11030 << 0x2e)
  t386 = (v10998 & v10776)
  t387 = (v11047 | v11038)
  t388 = (v11061 - v11054)
  t389 = zext<?>(v11088)
  t390 = zext<?>(v11093)
  t391 = zext<?>(v11111)
  t392 = zext<?>(v11114)
  t393 = (v11115 << 0x17)
  t394 = (v11094 | v11125)
  t395 = zext<?>(v11139)
  t396 = zext<?>(v11159)
  t397 = zext<?>(v11162)
  t398 = (v11163 << 0x2e)
  t399 = (v11132 & v11045)
  t400 = (v11180 | v11173)
  t401 = (v11194 - v11187)
  t402 = zext<?>(v11226)
  t403 = zext<?>(v11231)
  t404 = zext<?>(v11247)
  t405 = zext<?>(v11250)
  t406 = (v11251 << 0x17)
  t407 = (v11232 | v11261)
  t408 = zext<?>(v11275)
  t409 = zext<?>(v11295)
  t410 = zext<?>(v11298)
  t411 = (v11299 << 0x2e)
  t412 = (v11268 & v11045)
  t413 = (v11314 | v11307)
  t414 = (v11330 - v11321)
  t415 = concat(extract<63:8>(v11276), 0x1)
  t416 = zext<?>(v11682)
  t417 = zext<?>(v11687)
  t418 = zext<?>(v11692)
  t419 = zext<?>(v11712)
  t420 = (v11713 << 0x17)
  t421 = (v11693 | v11723)
  t422 = zext<?>(v11737)
  t423 = zext<?>(v11755)
  t424 = zext<?>(v11758)
  t425 = (v11759 << 0x2e)
  t426 = (v11730 & v11774)
  t427 = (v11776 | v11767)
  t428 = (v11790 - v11783)
  t429 = zext<?>(v11965)
  t430 = zext<?>(v11970)
  t431 = zext<?>(v11988)
  t432 = (v11989 << 0x17)
  t433 = (v11971 | v11999)
  t434 = zext<?>(v12013)
  t435 = zext<?>(v12029)
  t436 = (v12030 << 0x2e)
  t437 = (v12006 & v11774)
  t438 = (v12045 | v12038)
  t439 = (v12373 + v10697)
  t440 = (v12388 - v12380)
  t441 = (v12363 + v12390)
  t442 = (v12412 - v12380)
  t443 = (v12430 + v12422)
  t444 = (v12473 - v12052)
  t445 = zext<?>(v13661)
  t446 = (v15477 * v15479)
  t447 = (v15682 ^ v10684)
  t448 = (v15697 - v15690)
  t449 = (v15771 - v15690)
  t450 = (v15785 - v15690)
  t451 = (v15918 - v15920)
  t452 = (v15930 + v15920)
  t453 = zext<?>(v15953)
  t454 = extract<63:0>(v11682)
  t455 = extract<63:0>(v15953)
  t456 = (v16004 + zext<?>(v15998))
  t457 = concat(extract<63:8>(v16542), 0x0)
  t458 = (v16893 - v16886)
  t459 = (v16903 + v16895)
  t460 = (v17049 - v17051)
  t461 = (v17063 + v17051)
  t462 = (v17075 - v17077)
  t463 = (v17087 + v17077)
  t464 = -(v17138)
  t465 = -((v17148 + zext<?>(v17142)))
  t466 = (v17148 + zext<?>(v17183))
  t467 = -(v17189)
  t468 = -((v17148 + zext<?>(v17214)))
  t469 = (v17236 - zext<?>(v17230))
  t470 = (v17193 + zext<?>(v17258))
  t471 = zext<?>(v17965)
  t472 = (v18052 * v18050)
  t473 = (v18058 >> 0x20)
  t474 = (v18067 >> 0x3c)
  t475 = (v18060 >> (zext<64>(extract<7:0>(v18069)) & 0x3f))
  t476 = (v18076 ^ v18054)
  t477 = (v18085 * v18050)
  t478 = (v18092 ^ v18046)
  t479 = (v18117 * v18096)
  t480 = -(v18119)
  t481 = (v18135 * v18096)
  t482 = (v18141 ^ v18046)
  t483 = (v18143 ^ v18137)
  t484 = (v18157 * v18096)
  t485 = (v18163 - v18159)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2050)
  t494 = extract<55:48>(v2050)
  t495 = extract<47:40>(v2050)
  t496 = extract<39:32>(v2050)
  t497 = extract<31:24>(v2050)
  t498 = extract<23:16>(v2050)
  t499 = extract<15:8>(v2050)
  t500 = extract<63:56>(v2054)
  t501 = extract<55:48>(v2054)
  t502 = extract<47:40>(v2054)
  t503 = extract<39:32>(v2054)
  t504 = extract<31:24>(v2054)
  t505 = extract<23:16>(v2054)
  t506 = extract<15:8>(v2054)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2056)
  t515 = extract<55:48>(v2056)
  t516 = extract<47:40>(v2056)
  t517 = extract<39:32>(v2056)
  t518 = extract<31:24>(v2056)
  t519 = extract<23:16>(v2056)
  t520 = extract<15:8>(v2056)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2053)
  t529 = extract<55:48>(v2053)
  t530 = extract<47:40>(v2053)
  t531 = extract<39:32>(v2053)
  t532 = extract<31:24>(v2053)
  t533 = extract<23:16>(v2053)
  t534 = extract<15:8>(v2053)
  t535 = extract<63:56>(v2055)
  t536 = extract<55:48>(v2055)
  t537 = extract<47:40>(v2055)
  t538 = extract<39:32>(v2055)
  t539 = extract<31:24>(v2055)
  t540 = extract<23:16>(v2055)
  t541 = extract<15:8>(v2055)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = extract<63:56>(v2403)
  t550 = extract<55:48>(v2403)
  t551 = extract<47:40>(v2403)
  t552 = extract<39:32>(v2403)
  t553 = extract<31:24>(v2403)
  t554 = extract<23:16>(v2403)
  t555 = extract<15:8>(v2403)
  t556 = extract<63:56>(v2059)
  t557 = extract<55:48>(v2059)
  t558 = extract<47:40>(v2059)
  t559 = extract<39:32>(v2059)
  t560 = extract<31:24>(v2059)
  t561 = extract<23:16>(v2059)
  t562 = extract<15:8>(v2059)
  t563 = extract<63:56>(v2049)
  t564 = extract<55:48>(v2049)
  t565 = extract<47:40>(v2049)
  t566 = extract<39:32>(v2049)
  t567 = extract<31:24>(v2049)
  t568 = extract<23:16>(v2049)
  t569 = extract<15:8>(v2049)
  t570 = extract<63:56>(v2994)
  t571 = extract<55:48>(v2994)
  t572 = extract<47:40>(v2994)
  t573 = extract<39:32>(v2994)
  t574 = extract<31:24>(v2994)
  t575 = extract<23:16>(v2994)
  t576 = extract<15:8>(v2994)
  t577 = extract<63:56>(v3009)
  t578 = extract<55:48>(v3009)
  t579 = extract<47:40>(v3009)
  t580 = extract<39:32>(v3009)
  t581 = extract<31:24>(v3009)
  t582 = extract<23:16>(v3009)
  t583 = extract<15:8>(v3009)
  t584 = extract<63:56>(v3052)
  t585 = extract<55:48>(v3052)
  t586 = extract<47:40>(v3052)
  t587 = extract<39:32>(v3052)
  t588 = extract<31:24>(v3052)
  t589 = extract<23:16>(v3052)
  t590 = extract<15:8>(v3052)
  t591 = extract<63:56>(v3078)
  t592 = extract<55:48>(v3078)
  t593 = extract<47:40>(v3078)
  t594 = extract<39:32>(v3078)
  t595 = extract<31:24>(v3078)
  t596 = extract<23:16>(v3078)
  t597 = extract<15:8>(v3078)
  t598 = extract<63:56>(v3091)
  t599 = extract<55:48>(v3091)
  t600 = extract<47:40>(v3091)
  t601 = extract<39:32>(v3091)
  t602 = extract<31:24>(v3091)
  t603 = extract<23:16>(v3091)
  t604 = extract<15:8>(v3091)
  t605 = extract<63:56>(v3104)
  t606 = extract<55:48>(v3104)
  t607 = extract<47:40>(v3104)
  t608 = extract<39:32>(v3104)
  t609 = extract<31:24>(v3104)
  t610 = extract<23:16>(v3104)
  t611 = extract<15:8>(v3104)
  t612 = extract<63:56>(v3117)
  t613 = extract<55:48>(v3117)
  t614 = extract<47:40>(v3117)
  t615 = extract<39:32>(v3117)
  t616 = extract<31:24>(v3117)
  t617 = extract<23:16>(v3117)
  t618 = extract<15:8>(v3117)
  t619 = extract<63:56>(v3132)
  t620 = extract<55:48>(v3132)
  t621 = extract<47:40>(v3132)
  t622 = extract<39:32>(v3132)
  t623 = extract<31:24>(v3132)
  t624 = extract<23:16>(v3132)
  t625 = extract<15:8>(v3132)
  t626 = extract<63:56>(v3035)
  t627 = extract<55:48>(v3035)
  t628 = extract<47:40>(v3035)
  t629 = extract<39:32>(v3035)
  t630 = extract<31:24>(v3035)
  t631 = extract<23:16>(v3035)
  t632 = extract<15:8>(v3035)
  t633 = extract<63:56>(v3037)
  t634 = extract<55:48>(v3037)
  t635 = extract<47:40>(v3037)
  t636 = extract<39:32>(v3037)
  t637 = extract<31:24>(v3037)
  t638 = extract<23:16>(v3037)
  t639 = extract<15:8>(v3037)
  t640 = extract<63:56>(v3130)
  t641 = extract<55:48>(v3130)
  t642 = extract<47:40>(v3130)
  t643 = extract<39:32>(v3130)
  t644 = extract<31:24>(v3130)
  t645 = extract<23:16>(v3130)
  t646 = extract<15:8>(v3130)
  t647 = extract<63:56>(v3536)
  t648 = extract<55:48>(v3536)
  t649 = extract<47:40>(v3536)
  t650 = extract<39:32>(v3536)
  t651 = extract<31:24>(v3536)
  t652 = extract<23:16>(v3536)
  t653 = extract<15:8>(v3536)
  t654 = extract<63:56>(v3472)
  t655 = extract<55:48>(v3472)
  t656 = extract<47:40>(v3472)
  t657 = extract<39:32>(v3472)
  t658 = extract<31:24>(v3472)
  t659 = extract<23:16>(v3472)
  t660 = extract<15:8>(v3472)
  t661 = extract<63:56>(v4078)
  t662 = extract<55:48>(v4078)
  t663 = extract<47:40>(v4078)
  t664 = extract<39:32>(v4078)
  t665 = extract<31:24>(v4078)
  t666 = extract<23:16>(v4078)
  t667 = extract<15:8>(v4078)
  t668 = extract<63:56>(v4117)
  t669 = extract<55:48>(v4117)
  t670 = extract<47:40>(v4117)
  t671 = extract<39:32>(v4117)
  t672 = extract<31:24>(v4117)
  t673 = extract<23:16>(v4117)
  t674 = extract<15:8>(v4117)
  t675 = extract<63:56>(v4177)
  t676 = extract<55:48>(v4177)
  t677 = extract<47:40>(v4177)
  t678 = extract<39:32>(v4177)
  t679 = extract<31:24>(v4177)
  t680 = extract<23:16>(v4177)
  t681 = extract<15:8>(v4177)
  t682 = extract<31:0>(v4198)
  t683 = (v4200 & 0x7fffff)
  t684 = extract<31:0>((v4213 + v3419))
  t685 = (v4217 & 0x7fffff)
  t686 = (v4217 + 0x2e4)
  t687 = (v4232 & 0x7fffff)
  t688 = extract<31:0>(v4253)
  t689 = (v4260 & 0x7fffff)
  t690 = (v4203 - v4222)
  t691 = (extract<31:0>(v4273) + extract<31:0>(v4295))
  t692 = extract<31:0>((v4298 + v4253))
  t693 = (v4306 & 0x7fffff)
  t694 = (v4241 - 0x2e4)
  t695 = (v4306 + extract<31:0>(v4345))
  t696 = extract<63:56>(v4251)
  t697 = extract<55:48>(v4251)
  t698 = extract<47:40>(v4251)
  t699 = extract<39:32>(v4251)
  t700 = extract<31:24>(v4251)
  t701 = extract<23:16>(v4251)
  t702 = extract<15:8>(v4251)
  t703 = (extract<31:0>(v4396) + extract<31:0>(v4387))
  t704 = (v4263 - v4311)
  t705 = (v4297 & 0x7fffff)
  t706 = (extract<31:0>(v4443) & extract<31:0>(v4295))
  t707 = (v4445 | extract<31:0>(v4427))
  t708 = (v4347 & 0x7fffff)
  t709 = (extract<31:0>(v4475) & extract<31:0>(v4345))
  t710 = (v4477 + v4403)
  t711 = (v4485 + v4453)
  t712 = extract<63:56>(v4519)
  t713 = extract<55:48>(v4519)
  t714 = extract<47:40>(v4519)
  t715 = extract<39:32>(v4519)
  t716 = extract<31:24>(v4519)
  t717 = extract<23:16>(v4519)
  t718 = extract<15:8>(v4519)
  t719 = extract<31:0>((v4374 + v4213))
  t720 = (v4539 + 0x2e8)
  t721 = extract<63:56>(v4563)
  t722 = extract<55:48>(v4563)
  t723 = extract<47:40>(v4563)
  t724 = extract<39:32>(v4563)
  t725 = extract<31:24>(v4563)
  t726 = extract<23:16>(v4563)
  t727 = extract<15:8>(v4563)
  t728 = extract<63:56>(v4580)
  t729 = extract<55:48>(v4580)
  t730 = extract<47:40>(v4580)
  t731 = extract<39:32>(v4580)
  t732 = extract<31:24>(v4580)
  t733 = extract<23:16>(v4580)
  t734 = extract<15:8>(v4580)
  t735 = (v4542 & 0x7fffff)
  t736 = (v4597 - v4222)
  t737 = ((v4297 + extract<31:0>(v4253)) + zext<?>(v4607))
  t738 = (v4613 & 0x7fffff)
  t739 = (v4638 - v4311)
  t740 = ((v4453 + v4403) + zext<?>(v4648))
  t741 = extract<63:56>(v4677)
  t742 = extract<55:48>(v4677)
  t743 = extract<47:40>(v4677)
  t744 = extract<39:32>(v4677)
  t745 = extract<31:24>(v4677)
  t746 = extract<23:16>(v4677)
  t747 = extract<15:8>(v4677)
  t748 = extract<63:56>(v4705)
  t749 = extract<55:48>(v4705)
  t750 = extract<47:40>(v4705)
  t751 = extract<39:32>(v4705)
  t752 = extract<31:24>(v4705)
  t753 = extract<23:16>(v4705)
  t754 = extract<15:8>(v4705)
  t755 = extract<63:56>(v5487)
  t756 = extract<55:48>(v5487)
  t757 = extract<47:40>(v5487)
  t758 = extract<39:32>(v5487)
  t759 = extract<31:24>(v5487)
  t760 = extract<23:16>(v5487)
  t761 = extract<15:8>(v5487)
  t762 = extract<31:0>(v5613)
  t763 = (v5634 & 0x7fffff)
  t764 = -(v5637)
  t765 = (extract<31:0>(v5680) + extract<31:0>(v5702))
  t766 = extract<31:0>(v5746)
  t767 = (v5704 & 0x7fffff)
  t768 = -(v5762)
  t769 = (extract<31:0>(v5807) & extract<31:0>(v5702))
  t770 = (v5809 | extract<31:0>(v5791))
  t771 = (v5817 + v5753)
  t772 = (v6120 - v6127)
  t773 = extract<63:56>(v6219)
  t774 = extract<55:48>(v6219)
  t775 = extract<47:40>(v6219)
  t776 = extract<39:32>(v6219)
  t777 = extract<31:24>(v6219)
  t778 = extract<23:16>(v6219)
  t779 = extract<15:8>(v6219)
  t780 = (v6605 - v6612)
  t781 = extract<31:0>((0x4 + v6853))
  t782 = (v6855 & 0x3ffffff)
  t783 = (v6858 - 0x4)
  t784 = (extract<31:0>(v6870) + extract<31:0>(v6892))
  t785 = (v6894 & 0x3ffffff)
  t786 = (extract<31:0>(v6942) & extract<31:0>(v6892))
  t787 = (v6944 + extract<31:0>(v6921))
  t788 = extract<31:0>(v7161)
  t789 = (v7197 & 0x7fffff)
  t790 = extract<31:0>((v7193 + v7161))
  t791 = (v7210 & 0x7fffff)
  t792 = extract<31:0>(v7232)
  t793 = (v7239 & 0x7fffff)
  t794 = (v7202 - v7213)
  t795 = (extract<31:0>(v7223) + extract<31:0>(v7265))
  t796 = (extract<31:0>(v7232) + v7267)
  t797 = (0x7fffff & v7276)
  t798 = (extract<31:0>(v7314) + extract<31:0>(v7307))
  t799 = (v7242 - v7285)
  t800 = (v7267 & 0x7fffff)
  t801 = (extract<31:0>(v7361) & extract<31:0>(v7265))
  t802 = (v7363 | extract<31:0>(v7345))
  t803 = (v7371 + v7321)
  t804 = extract<31:0>(v7480)
  t805 = (v7482 & 0x7fffffff)
  t806 = extract<31:0>((0x160 + v7480))
  t807 = (v7493 & 0x7fffffff)
  t808 = extract<31:0>(v7506)
  t809 = (v7513 & 0x7fffffff)
  t810 = (v7496 - v7485)
  t811 = (extract<31:0>(v7506) + zext<?>(v7526))
  t812 = (0x7fffffff & v7532)
  t813 = (v7541 - v7516)
  t814 = extract<63:56>(v7470)
  t815 = extract<55:48>(v7470)
  t816 = extract<47:40>(v7470)
  t817 = extract<39:32>(v7470)
  t818 = extract<31:24>(v7470)
  t819 = extract<23:16>(v7470)
  t820 = extract<15:8>(v7470)
  t821 = (extract<7:0>(v7565) + zext<?>(v7574))
  t822 = zext<?>(v7623)
  t823 = extract<63:56>(v7785)
  t824 = extract<55:48>(v7785)
  t825 = extract<47:40>(v7785)
  t826 = extract<39:32>(v7785)
  t827 = extract<31:24>(v7785)
  t828 = extract<23:16>(v7785)
  t829 = extract<15:8>(v7785)
  t830 = extract<63:56>(v7886)
  t831 = extract<55:48>(v7886)
  t832 = extract<47:40>(v7886)
  t833 = extract<39:32>(v7886)
  t834 = extract<31:24>(v7886)
  t835 = extract<23:16>(v7886)
  t836 = extract<15:8>(v7886)
  t837 = extract<63:56>(v8120)
  t838 = extract<55:48>(v8120)
  t839 = extract<47:40>(v8120)
  t840 = extract<39:32>(v8120)
  t841 = extract<31:24>(v8120)
  t842 = extract<23:16>(v8120)
  t843 = extract<15:8>(v8120)
  t844 = extract<63:56>(v8155)
  t845 = extract<55:48>(v8155)
  t846 = extract<47:40>(v8155)
  t847 = extract<39:32>(v8155)
  t848 = extract<31:24>(v8155)
  t849 = extract<23:16>(v8155)
  t850 = extract<15:8>(v8155)
  t851 = extract<63:56>(v8293)
  t852 = extract<55:48>(v8293)
  t853 = extract<47:40>(v8293)
  t854 = extract<39:32>(v8293)
  t855 = extract<31:24>(v8293)
  t856 = extract<23:16>(v8293)
  t857 = extract<15:8>(v8293)
  t858 = extract<63:56>(v8913)
  t859 = extract<55:48>(v8913)
  t860 = extract<47:40>(v8913)
  t861 = extract<39:32>(v8913)
  t862 = extract<31:24>(v8913)
  t863 = extract<23:16>(v8913)
  t864 = extract<15:8>(v8913)
  t865 = extract<63:56>(v8889)
  t866 = extract<55:48>(v8889)
  t867 = extract<47:40>(v8889)
  t868 = extract<39:32>(v8889)
  t869 = extract<31:24>(v8889)
  t870 = extract<23:16>(v8889)
  t871 = extract<15:8>(v8889)
  t872 = extract<63:56>(v8897)
  t873 = extract<55:48>(v8897)
  t874 = extract<47:40>(v8897)
  t875 = extract<39:32>(v8897)
  t876 = extract<31:24>(v8897)
  t877 = extract<23:16>(v8897)
  t878 = extract<15:8>(v8897)
  t879 = extract<63:56>(v8929)
  t880 = extract<55:48>(v8929)
  t881 = extract<47:40>(v8929)
  t882 = extract<39:32>(v8929)
  t883 = extract<31:24>(v8929)
  t884 = extract<23:16>(v8929)
  t885 = extract<15:8>(v8929)
  t886 = extract<63:56>(v8919)
  t887 = extract<55:48>(v8919)
  t888 = extract<47:40>(v8919)
  t889 = extract<39:32>(v8919)
  t890 = extract<31:24>(v8919)
  t891 = extract<23:16>(v8919)
  t892 = extract<15:8>(v8919)
  t893 = extract<63:56>(v8927)
  t894 = extract<55:48>(v8927)
  t895 = extract<47:40>(v8927)
  t896 = extract<39:32>(v8927)
  t897 = extract<31:24>(v8927)
  t898 = extract<23:16>(v8927)
  t899 = extract<15:8>(v8927)
  t900 = (v8933 - v9110)
  t901 = extract<63:56>(v9110)
  t902 = extract<55:48>(v9110)
  t903 = extract<47:40>(v9110)
  t904 = extract<39:32>(v9110)
  t905 = extract<31:24>(v9110)
  t906 = extract<23:16>(v9110)
  t907 = extract<15:8>(v9110)
  t908 = extract<63:56>(v9049)
  t909 = extract<55:48>(v9049)
  t910 = extract<47:40>(v9049)
  t911 = extract<39:32>(v9049)
  t912 = extract<31:24>(v9049)
  t913 = extract<23:16>(v9049)
  t914 = extract<15:8>(v9049)
  t915 = extract<63:56>(v9156)
  t916 = extract<55:48>(v9156)
  t917 = extract<47:40>(v9156)
  t918 = extract<39:32>(v9156)
  t919 = extract<31:24>(v9156)
  t920 = extract<23:16>(v9156)
  t921 = extract<15:8>(v9156)
  t922 = extract<63:56>(v9150)
  t923 = extract<55:48>(v9150)
  t924 = extract<47:40>(v9150)
  t925 = extract<39:32>(v9150)
  t926 = extract<31:24>(v9150)
  t927 = extract<23:16>(v9150)
  t928 = extract<15:8>(v9150)
  t929 = extract<63:56>(v9141)
  t930 = extract<55:48>(v9141)
  t931 = extract<47:40>(v9141)
  t932 = extract<39:32>(v9141)
  t933 = extract<31:24>(v9141)
  t934 = extract<23:16>(v9141)
  t935 = extract<15:8>(v9141)
  t936 = extract<63:56>(v8911)
  t937 = extract<55:48>(v8911)
  t938 = extract<47:40>(v8911)
  t939 = extract<39:32>(v8911)
  t940 = extract<31:24>(v8911)
  t941 = extract<23:16>(v8911)
  t942 = extract<15:8>(v8911)
  t943 = extract<63:56>(v9159)
  t944 = extract<55:48>(v9159)
  t945 = extract<47:40>(v9159)
  t946 = extract<39:32>(v9159)
  t947 = extract<31:24>(v9159)
  t948 = extract<23:16>(v9159)
  t949 = extract<15:8>(v9159)
  t950 = extract<63:56>(v9144)
  t951 = extract<55:48>(v9144)
  t952 = extract<47:40>(v9144)
  t953 = extract<39:32>(v9144)
  t954 = extract<31:24>(v9144)
  t955 = extract<23:16>(v9144)
  t956 = extract<15:8>(v9144)
  t957 = extract<63:56>(v9055)
  t958 = extract<55:48>(v9055)
  t959 = extract<47:40>(v9055)
  t960 = extract<39:32>(v9055)
  t961 = extract<31:24>(v9055)
  t962 = extract<23:16>(v9055)
  t963 = extract<15:8>(v9055)
  t964 = extract<63:56>(v9507)
  t965 = extract<55:48>(v9507)
  t966 = extract<47:40>(v9507)
  t967 = extract<39:32>(v9507)
  t968 = extract<31:24>(v9507)
  t969 = extract<23:16>(v9507)
  t970 = extract<15:8>(v9507)
  t971 = extract<63:56>(v9147)
  t972 = extract<55:48>(v9147)
  t973 = extract<47:40>(v9147)
  t974 = extract<39:32>(v9147)
  t975 = extract<31:24>(v9147)
  t976 = extract<23:16>(v9147)
  t977 = extract<15:8>(v9147)
  t978 = extract<31:0>(v9896)
  t979 = (v9900 & 0x7fffff)
  t980 = extract<31:24>(v9903)
  t981 = extract<23:16>(v9903)
  t982 = extract<15:8>(v9903)
  t983 = extract<31:0>((0x108 + v9896))
  t984 = (v9918 & 0x7fffff)
  t985 = extract<63:56>(v9931)
  t986 = extract<55:48>(v9931)
  t987 = extract<47:40>(v9931)
  t988 = extract<39:32>(v9931)
  t989 = extract<31:24>(v9931)
  t990 = extract<23:16>(v9931)
  t991 = extract<15:8>(v9931)
  t992 = extract<31:0>(v9931)
  t993 = (v9949 & 0x7fffff)
  t994 = extract<31:24>(v9952)
  t995 = extract<23:16>(v9952)
  t996 = extract<15:8>(v9952)
  t997 = (v9921 - v9903)
  t998 = (v9977 + zext<?>(v9971))
  t999 = (v9980 & 0x7fffff)
  t1000 = extract<63:56>(v10015)
  t1001 = extract<55:48>(v10015)
  t1002 = extract<47:40>(v10015)
  t1003 = extract<39:32>(v10015)
  t1004 = extract<31:24>(v10015)
  t1005 = extract<23:16>(v10015)
  t1006 = extract<15:8>(v10015)
  t1007 = (v9991 - v9952)
  t1008 = (extract<31:0>(v10015) + zext<?>(v10035))
  t1009 = extract<63:56>(v10383)
  t1010 = extract<55:48>(v10383)
  t1011 = extract<47:40>(v10383)
  t1012 = extract<39:32>(v10383)
  t1013 = extract<31:24>(v10383)
  t1014 = extract<23:16>(v10383)
  t1015 = extract<15:8>(v10383)
  t1016 = extract<63:56>(v10425)
  t1017 = extract<55:48>(v10425)
  t1018 = extract<47:40>(v10425)
  t1019 = extract<39:32>(v10425)
  t1020 = extract<31:24>(v10425)
  t1021 = extract<23:16>(v10425)
  t1022 = extract<15:8>(v10425)
  t1023 = extract<31:0>(v10444)
  t1024 = (v10446 & 0x7fffff)
  t1025 = extract<31:0>((0x60 + v10444))
  t1026 = (v10459 & 0x7fffff)
  t1027 = extract<31:0>(v10474)
  t1028 = (v10481 & 0x7fffff)
  t1029 = (v10462 - v10451)
  t1030 = (v10502 + zext<?>(v10496))
  t1031 = (v10505 & 0x7fffff)
  t1032 = extract<63:56>(v10472)
  t1033 = extract<55:48>(v10472)
  t1034 = extract<47:40>(v10472)
  t1035 = extract<39:32>(v10472)
  t1036 = extract<31:24>(v10472)
  t1037 = extract<23:16>(v10472)
  t1038 = extract<15:8>(v10472)
  t1039 = (v10532 - v10484)
  t1040 = extract<31:0>(v10555)
  t1041 = (v10570 + zext<?>(v10564))
  t1042 = extract<63:56>(v10606)
  t1043 = extract<55:48>(v10606)
  t1044 = extract<47:40>(v10606)
  t1045 = extract<39:32>(v10606)
  t1046 = extract<31:24>(v10606)
  t1047 = extract<23:16>(v10606)
  t1048 = extract<15:8>(v10606)
  t1049 = extract<63:56>(v10619)
  t1050 = extract<55:48>(v10619)
  t1051 = extract<47:40>(v10619)
  t1052 = extract<39:32>(v10619)
  t1053 = extract<31:24>(v10619)
  t1054 = extract<23:16>(v10619)
  t1055 = extract<15:8>(v10619)
  t1056 = extract<63:56>(v10684)
  t1057 = extract<55:48>(v10684)
  t1058 = extract<47:40>(v10684)
  t1059 = extract<39:32>(v10684)
  t1060 = extract<31:24>(v10684)
  t1061 = extract<23:16>(v10684)
  t1062 = extract<15:8>(v10684)
  t1063 = extract<63:56>(v10697)
  t1064 = extract<55:48>(v10697)
  t1065 = extract<47:40>(v10697)
  t1066 = extract<39:32>(v10697)
  t1067 = extract<31:24>(v10697)
  t1068 = extract<23:16>(v10697)
  t1069 = extract<15:8>(v10697)
  t1070 = extract<63:56>(v10710)
  t1071 = extract<55:48>(v10710)
  t1072 = extract<47:40>(v10710)
  t1073 = extract<39:32>(v10710)
  t1074 = extract<31:24>(v10710)
  t1075 = extract<23:16>(v10710)
  t1076 = extract<15:8>(v10710)
  t1077 = extract<31:0>((v10810 + v9896))
  t1078 = (v10814 & 0x7fffff)
  t1079 = (v10817 - 0x10c)
  t1080 = extract<31:0>((v10840 + v10842))
  t1081 = (v10844 & 0x7fffff)
  t1082 = (extract<31:0>(v10877) & extract<31:0>(v10840))
  t1083 = (v10879 + extract<31:0>(v10887))
  t1084 = extract<31:0>((0x70 + v10542))
  t1085 = (v10952 & 0x7fffff)
  t1086 = (v10955 - 0x70)
  t1087 = (extract<31:0>(v10474) + extract<31:0>(v10978))
  t1088 = (v10980 & 0x7fffff)
  t1089 = (extract<31:0>(v11019) & extract<31:0>(v10978))
  t1090 = (v11021 + extract<31:0>(v10555))
  t1091 = extract<63:56>(v10812)
  t1092 = extract<55:48>(v10812)
  t1093 = extract<47:40>(v10812)
  t1094 = extract<39:32>(v10812)
  t1095 = extract<31:24>(v10812)
  t1096 = extract<23:16>(v10812)
  t1097 = extract<15:8>(v10812)
  t1098 = extract<31:0>((0x11c + v10812))
  t1099 = (v11088 & 0x7fffff)
  t1100 = (v11093 - v9903)
  t1101 = extract<31:0>(v10842)
  t1102 = (v11111 + zext<?>(v11105))
  t1103 = (v11114 & 0x7fffff)
  t1104 = (v11139 - v9952)
  t1105 = extract<31:0>(v11157)
  t1106 = (v11159 + zext<?>(v11151))
  t1107 = extract<31:0>((0x260 + v10812))
  t1108 = (v11226 & 0x7fffff)
  t1109 = (v11231 - v9903)
  t1110 = (v11247 + zext<?>(v11241))
  t1111 = (v11250 & 0x7fffff)
  t1112 = (v11275 - v9952)
  t1113 = (v11295 + zext<?>(v11287))
  t1114 = concat(v1247, v1245, v1243, v1241, v1239, v1237, v1235, v1233, v1231, v1229, v1227, v1225, v1223, v1221, v1219, v1217)
  t1115 = extract<31:0>((0x264 + v11685))
  t1116 = (v11687 & 0x7fffff)
  t1117 = (v11692 - v9903)
  t1118 = (extract<31:0>(v11710) + zext<?>(v11704))
  t1119 = (v11712 & 0x7fffff)
  t1120 = (v11737 - v9952)
  t1121 = extract<31:0>(v11753)
  t1122 = (v11755 + zext<?>(v11747))
  t1123 = extract<31:0>((0x274 + v11685))
  t1124 = (v11965 & 0x7fffff)
  t1125 = (v11970 - v9903)
  t1126 = (extract<31:0>(v11986) + zext<?>(v11980))
  t1127 = (v11988 & 0x7fffff)
  t1128 = (v12013 - v9952)
  t1129 = (extract<31:0>(v11753) + zext<?>(v12023))
  t1130 = extract<63:56>(v12454)
  t1131 = extract<55:48>(v12454)
  t1132 = extract<47:40>(v12454)
  t1133 = extract<39:32>(v12454)
  t1134 = extract<31:24>(v12454)
  t1135 = extract<23:16>(v12454)
  t1136 = extract<15:8>(v12454)
  t1137 = concat(v1255, v1253, v1251, v1249)
  t1138 = extract<63:56>(v15752)
  t1139 = extract<55:48>(v15752)
  t1140 = extract<47:40>(v15752)
  t1141 = extract<39:32>(v15752)
  t1142 = extract<31:24>(v15752)
  t1143 = extract<23:16>(v15752)
  t1144 = extract<15:8>(v15752)
  t1145 = extract<63:56>(v15824)
  t1146 = extract<55:48>(v15824)
  t1147 = extract<47:40>(v15824)
  t1148 = extract<39:32>(v15824)
  t1149 = extract<31:24>(v15824)
  t1150 = extract<23:16>(v15824)
  t1151 = extract<15:8>(v15824)
  t1152 = extract<63:56>(v15934)
  t1153 = extract<55:48>(v15934)
  t1154 = extract<47:40>(v15934)
  t1155 = extract<39:32>(v15934)
  t1156 = extract<31:24>(v15934)
  t1157 = extract<23:16>(v15934)
  t1158 = extract<15:8>(v15934)
  t1159 = concat(extract<31:0>((v11682 >> 0x60)), extract<31:0>((v11682 >> 0x40)), extract<31:0>((v11682 >> 0x60)), extract<31:0>((v11682 >> 0x40)))
  t1160 = extract<63:56>(v15962)
  t1161 = extract<55:48>(v15962)
  t1162 = extract<47:40>(v15962)
  t1163 = extract<39:32>(v15962)
  t1164 = extract<31:24>(v15962)
  t1165 = extract<23:16>(v15962)
  t1166 = extract<15:8>(v15962)
  t1167 = extract<31:24>((v11682 >> 0x60))
  t1168 = extract<23:16>((v11682 >> 0x60))
  t1169 = extract<15:8>((v11682 >> 0x60))
  t1170 = extract<7:0>((v11682 >> 0x60))
  t1171 = extract<31:24>((v11682 >> 0x40))
  t1172 = extract<23:16>((v11682 >> 0x40))
  t1173 = extract<15:8>((v11682 >> 0x40))
  t1174 = extract<63:56>(v16503)
  t1175 = extract<55:48>(v16503)
  t1176 = extract<47:40>(v16503)
  t1177 = extract<39:32>(v16503)
  t1178 = extract<31:24>(v16503)
  t1179 = extract<23:16>(v16503)
  t1180 = extract<15:8>(v16503)
  t1181 = extract<63:56>(v16516)
  t1182 = extract<55:48>(v16516)
  t1183 = extract<47:40>(v16516)
  t1184 = extract<39:32>(v16516)
  t1185 = extract<31:24>(v16516)
  t1186 = extract<23:16>(v16516)
  t1187 = extract<15:8>(v16516)
  t1188 = extract<63:56>(v16529)
  t1189 = extract<55:48>(v16529)
  t1190 = extract<47:40>(v16529)
  t1191 = extract<39:32>(v16529)
  t1192 = extract<31:24>(v16529)
  t1193 = extract<23:16>(v16529)
  t1194 = extract<15:8>(v16529)
  t1195 = extract<63:56>(v16542)
  t1196 = extract<55:48>(v16542)
  t1197 = extract<47:40>(v16542)
  t1198 = extract<39:32>(v16542)
  t1199 = extract<31:24>(v16542)
  t1200 = extract<23:16>(v16542)
  t1201 = extract<15:8>(v16542)
  t1202 = extract<63:56>(v17067)
  t1203 = extract<55:48>(v17067)
  t1204 = extract<47:40>(v17067)
  t1205 = extract<39:32>(v17067)
  t1206 = extract<31:24>(v17067)
  t1207 = extract<23:16>(v17067)
  t1208 = extract<15:8>(v17067)
  t1209 = extract<63:56>(v17091)
  t1210 = extract<55:48>(v17091)
  t1211 = extract<47:40>(v17091)
  t1212 = extract<39:32>(v17091)
  t1213 = extract<31:24>(v17091)
  t1214 = extract<23:16>(v17091)
  t1215 = extract<15:8>(v17091)
  t1216 = extract<63:56>(v17264)
  t1217 = extract<55:48>(v17264)
  t1218 = extract<47:40>(v17264)
  t1219 = extract<39:32>(v17264)
  t1220 = extract<31:24>(v17264)
  t1221 = extract<23:16>(v17264)
  t1222 = extract<15:8>(v17264)
  t1223 = concat(v17295, v17296, v17297, v17298, v17299, v17300, v17301, v17302, v17284, v17285, v17286, v17287, v17288, v17289, v17290, v17291)
  t1224 = extract<63:56>(v17923)
  t1225 = extract<55:48>(v17923)
  t1226 = extract<47:40>(v17923)
  t1227 = extract<39:32>(v17923)
  t1228 = extract<31:24>(v17923)
  t1229 = extract<23:16>(v17923)
  t1230 = extract<15:8>(v17923)
  t1231 = extract<63:56>(v17931)
  t1232 = extract<55:48>(v17931)
  t1233 = extract<47:40>(v17931)
  t1234 = extract<39:32>(v17931)
  t1235 = extract<31:24>(v17931)
  t1236 = extract<23:16>(v17931)
  t1237 = extract<15:8>(v17931)
  t1238 = extract<63:56>(v17963)
  t1239 = extract<55:48>(v17963)
  t1240 = extract<47:40>(v17963)
  t1241 = extract<39:32>(v17963)
  t1242 = extract<31:24>(v17963)
  t1243 = extract<23:16>(v17963)
  t1244 = extract<15:8>(v17963)
  t1245 = extract<63:56>(v17961)
  t1246 = extract<55:48>(v17961)
  t1247 = extract<47:40>(v17961)
  t1248 = extract<39:32>(v17961)
  t1249 = extract<31:24>(v17961)
  t1250 = extract<23:16>(v17961)
  t1251 = extract<15:8>(v17961)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cdd905: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142949a7a: mov rbp, rsp
    rbp = v2783;

    // 0x142949a84: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142949a8f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142949a97: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x142949ab6: mov rcx, rdx
    rcx = v2833;

    // 0x142949b21: mov rsi, rdi
    rsi = v2952;

    // 0x142949b24: or rsi, rcx
    rsi = v2965;

    // 0x142949b27: imul rax, rsi
    rax = v2853;

    // 0x142949b31: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142949b43: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142949b58: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142949b5d: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x142949b65: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142949b74: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142949b80: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142949b8c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142949b9b: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x142949baa: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142949bb6: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x142949bc5: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142949bcd: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142949bdc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x142949c06: mov r9, rdx
    r9 = v2833;

    // 0x142949c19: imul r10, rsi
    r10 = v3192;

    // 0x142949c3e: mov r8, rdx
    r8 = v2833;

    // 0x142949c51: imul r9, rsi
    r9 = v3254;

    // 0x142949c76: mov r8, rdx
    r8 = v2833;

    // 0x142949c89: imul r9, rsi
    r9 = v3316;

    // 0x142949cae: mov r8, rdx
    r8 = v2833;

    // 0x142949cc1: imul r9, rsi
    r9 = v3378;

    // 0x142949cd9: mov r10, r15
    r10 = v3037;

    // 0x142949ce9: mov r8, rdx
    r8 = v2833;

    // 0x142949cfc: imul r9, rsi
    r9 = v3442;

    // 0x142949d10: mov r15, rdi
    r15 = v3130;

    // 0x142949d24: mov r8, rdx
    r8 = v2833;

    // 0x142949d37: imul r9, rsi
    r9 = v3506;

    // 0x142949d4b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3104;

    // 0x142949d60: mov rdi, rdx
    rdi = v2833;

    // 0x142949d73: imul r8, rsi
    r8 = v3570;

    // 0x142949d98: mov rdi, rdx
    rdi = v2833;

    // 0x142949dab: imul r8, rsi
    r8 = v3632;

    // 0x142949e12: imul rax, rsi
    rax = v3760;

    // 0x142949e3b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3039;

    // 0x142949e4c: mov rdi, r9
    rdi = v3823;

    // 0x142949e5f: imul r8, rsi
    r8 = v3837;

    // 0x142949e9e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2922;

    // 0x142949ea9: sub rdx, rdi
    rdx = v3912;

    // 0x142949ebc: add rsi, rdi
    rsi = v3938;

    // 0x142949ec4: add rsi, rax
    rsi = v3946;

    // 0x142949f05: add rdx, rdi
    rdx = v4012;

    // 0x142949f35: imul rax, r15
    rax = t1;

    // 0x142949f39: mov rsi, rax
    rsi = v4078;

    // 0x142949f60: imul rax, r15
    rax = t2;

    // 0x142949f64: add rax, r9
    rax = t3;

    // 0x142949f6b: sub rax, rdi
    rax = t4;

    // 0x142949f78: add rdx, rax
    rdx = t5;

    // 0x142949f7b: mov al, byte ptr [rbp - 0x20]
    rax = t6;

    // 0x142949f7e: or al, cl
    rax = t6;

    // 0x142949f84: imul rdx, r11
    rdx = v4146;

    // 0x142949f88: add rdi, rsi
    rdi = t7;

    // 0x142949f8b: add rdi, rdx
    rdi = t8;

    // 0x142949f98: mov rdi, r10
    rdi = v3419;

    // 0x142949f9b: mov eax, edi
    rax = t9;

    // 0x142949f9d: and eax, r9d
    rax = t10;

    // 0x142949faa: imul rsi, qword ptr [rbp - 0x30]
    rsi = t11;

    // 0x142949faf: lea ecx, [rsi + r10]
    rcx = t12;

    // 0x142949fb3: mov edx, ecx
    rdx = t12;

    // 0x142949fb5: and edx, r9d
    rdx = t13;

    // 0x142949fbd: add ecx, ebx
    rcx = t14;

    // 0x142949fbf: and ecx, r9d
    rcx = t15;

    // 0x142949fc2: mov r8, r10
    r8 = v3419;

    // 0x142949fc5: mov r14, r10
    r14 = v3419;

    // 0x142949fc8: shr r8, 0x17
    r8 = t16;

    // 0x142949fcc: mov r13d, r8d
    r13 = t17;

    // 0x142949fcf: and r13d, r9d
    r13 = t18;

    // 0x142949fd2: mov rdi, rsi
    rdi = v4213;

    // 0x142949fd5: shr rdi, 0x17
    rdi = t19;

    // 0x142949fde: seta r15b
    r15 = t20;

    // 0x142949fe2: add edi, r15d
    rdi = t21;

    // 0x142949fe5: lea eax, [rdi + r8]
    rax = t22;

    // 0x142949fe9: mov r10d, eax
    r10 = t22;

    // 0x142949fec: and r10d, r9d
    r10 = t23;

    // 0x142949ffb: setb r12b
    r12 = t24;

    // 0x142949fff: add eax, r12d
    rax = t25;

    // 0x14294a002: mov rbx, rax
    rbx = v4348;

    // 0x14294a005: shl rbx, 0x17
    rbx = t26;

    // 0x14294a009: or rcx, rbx
    rcx = t27;

    // 0x14294a00c: mov rbx, r14
    rbx = v4251;

    // 0x14294a00f: mov r9, r14
    r9 = v4251;

    // 0x14294a016: shr rbx, 0x2e
    rbx = t28;

    // 0x14294a01a: mov r14, rsi
    r14 = v4213;

    // 0x14294a01d: shr r14, 0x2e
    r14 = t29;

    // 0x14294a021: add r14d, ebx
    r14 = t30;

    // 0x14294a029: seta bl
    rbx = t31;

    // 0x14294a035: sete r13b
    r13 = t32;

    // 0x14294a039: and r13d, r15d
    r13 = t33;

    // 0x14294a03c: or r13d, ebx
    r13 = t34;

    // 0x14294a046: sete bl
    rbx = t35;

    // 0x14294a049: and ebx, r12d
    rbx = t36;

    // 0x14294a04c: add ebx, r14d
    rbx = t37;

    // 0x14294a04f: add ebx, r13d
    rbx = t38;

    // 0x14294a052: shl rbx, 0x2e
    rbx = t39;

    // 0x14294a060: and rcx, r15
    rcx = t40;

    // 0x14294a063: or rcx, rbx
    rcx = t41;

    // 0x14294a066: mov rax, rcx
    rax = v4519;

    // 0x14294a070: lea ecx, [r9 + rsi]
    rcx = t42;

    // 0x14294a074: add ecx, 0x2e8
    rcx = t43;

    // 0x14294a081: mov r9, rsi
    r9 = v4551;

    // 0x14294a084: sub r9, rax
    r9 = t44;

    // 0x14294a087: imul r9, r11
    r9 = v4555;

    // 0x14294a092: mov rax, qword ptr [rbp - 0x10]
    rax = v4117;

    // 0x14294a096: imul rax, r11
    rax = v4578;

    // 0x14294a0a3: and ecx, ebx
    rcx = t45;

    // 0x14294a0a7: adc edi, r8d
    rdi = t46;

    // 0x14294a0aa: mov eax, edi
    rax = t46;

    // 0x14294a0ac: shl rdi, 0x17
    rdi = t47;

    // 0x14294a0b0: or rcx, rdi
    rcx = t48;

    // 0x14294a0b3: and eax, ebx
    rax = t49;

    // 0x14294a0b8: adc r13d, r14d
    r13 = t50;

    // 0x14294a0bb: shl r13, 0x2e
    r13 = t51;

    // 0x14294a0bf: and rcx, r15
    rcx = t52;

    // 0x14294a0c2: or rcx, r13
    rcx = t53;

    // 0x14294a0cc: mov rax, rsi
    rax = v4551;

    // 0x14294a0cf: sub rax, rcx
    rax = t54;

    // 0x14294a0d2: imul rax, r11
    rax = v4697;

    // 0x14294a0e7: mov r8, qword ptr [rbp - 0x70]
    r8 = v3065;

    // 0x14294a0eb: mov rsi, r8
    rsi = v4722;

    // 0x14294a0ee: xor rsi, rax
    rsi = v4720;

    // 0x14294a0f5: mov rcx, rsi
    rcx = v4733;

    // 0x14294a0fc: mov rdx, rsi
    rdx = v4733;

    // 0x14294a113: mov rdi, r8
    rdi = v4722;

    // 0x14294a116: mov rbx, r8
    rbx = v4722;

    // 0x14294a119: xor rdi, rsi
    rdi = v4769;

    // 0x14294a120: mov rcx, rdi
    rcx = v4782;

    // 0x14294a127: mov r8, rdi
    r8 = v4782;

    // 0x14294a13c: mov r10, r8
    r10 = v4822;

    // 0x14294a149: mov rsi, rbx
    rsi = v4773;

    // 0x14294a14c: xor rsi, rax
    rsi = v4828;

    // 0x14294a153: mov rcx, rsi
    rcx = v4839;

    // 0x14294a15a: mov r8, rsi
    r8 = v4839;

    // 0x14294a185: mov rsi, rbx
    rsi = v4773;

    // 0x14294a188: xor rsi, rax
    rsi = v4895;

    // 0x14294a18f: mov rcx, rsi
    rcx = v4906;

    // 0x14294a196: mov r8, rsi
    r8 = v4906;

    // 0x14294a1e0: mov r8, rbx
    r8 = v4773;

    // 0x14294a1e3: mov r11, rbx
    r11 = v4773;

    // 0x14294a1e6: xor r8, rdi
    r8 = v5006;

    // 0x14294a1ed: mov rcx, r8
    rcx = v5019;

    // 0x14294a1f4: mov r10, r8
    r10 = v5019;

    // 0x14294a21f: mov r14, rcx
    r14 = v5080;

    // 0x14294a230: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3009;

    // 0x14294a234: mov rdx, rbx
    rdx = v5102;

    // 0x14294a237: xor rdx, rax
    rdx = t55;

    // 0x14294a23a: imul rdx, rax
    rdx = t56;

    // 0x14294a23e: mov rcx, rdx
    rcx = v5113;

    // 0x14294a241: shr rcx, 0x3c
    rcx = t57;

    // 0x14294a245: mov rdi, rdx
    rdi = v5113;

    // 0x14294a248: shr rdi, 0x20
    rdi = t58;

    // 0x14294a24c: shr rdi, cl
    rdi = t59;

    // 0x14294a24f: xor rdi, rdx
    rdi = t60;

    // 0x14294a25c: mov r10, rbx
    r10 = v5102;

    // 0x14294a25f: xor r10, r8
    r10 = t61;

    // 0x14294a262: imul r10, r8
    r10 = t62;

    // 0x14294a266: mov rcx, r10
    rcx = v5160;

    // 0x14294a269: shr rcx, 0x3c
    rcx = t63;

    // 0x14294a26d: mov rdx, r10
    rdx = v5160;

    // 0x14294a270: shr rdx, 0x20
    rdx = t64;

    // 0x14294a274: shr rdx, cl
    rdx = t65;

    // 0x14294a277: imul rdi, rax
    rdi = t66;

    // 0x14294a27b: xor rdx, r10
    rdx = t67;

    // 0x14294a27e: imul rdx, r8
    rdx = t68;

    // 0x14294a282: xor rdi, rdx
    rdi = t69;

    // 0x14294a28f: mov r8, rbx
    r8 = v5102;

    // 0x14294a292: xor r8, rax
    r8 = t70;

    // 0x14294a295: imul r8, rax
    r8 = t71;

    // 0x14294a299: mov rcx, r8
    rcx = v5222;

    // 0x14294a29c: shr rcx, 0x3c
    rcx = t72;

    // 0x14294a2a0: mov r10, r8
    r10 = v5222;

    // 0x14294a2a3: shr r10, 0x20
    r10 = t73;

    // 0x14294a2a7: shr r10, cl
    r10 = t74;

    // 0x14294a2b4: xor rcx, rdi
    rcx = t75;

    // 0x14294a2b7: xor r10, r8
    r10 = t76;

    // 0x14294a2ba: imul r10, rax
    r10 = t77;

    // 0x14294a2be: xor r10, rdx
    r10 = t78;

    // 0x14294a2cb: xor rax, r10
    rax = t79;

    // 0x14294a2ce: or rax, rcx
    rax = t80;

    // 0x14294a2db: mov r8, rbx
    r8 = v5102;

    // 0x14294a2de: mov r9, rbx
    r9 = v5102;

    // 0x14294a2e1: xor r8, rdi
    r8 = t81;

    // 0x14294a2e4: imul r8, rdi
    r8 = t82;

    // 0x14294a2e8: mov rcx, r8
    rcx = v5307;

    // 0x14294a2eb: shr rcx, 0x3c
    rcx = t83;

    // 0x14294a2ef: mov r10, r8
    r10 = v5307;

    // 0x14294a2f2: shr r10, 0x20
    r10 = t84;

    // 0x14294a2f6: shr r10, cl
    r10 = t85;

    // 0x14294a2f9: xor r10, r8
    r10 = t86;

    // 0x14294a2fc: imul r10, rdi
    r10 = t87;

    // 0x14294a300: xor r10, rdx
    r10 = t88;

    // 0x14294a30d: xor rcx, r10
    rcx = t89;

    // 0x14294a314: mov r8, qword ptr [rbp - 0x40]
    r8 = v2820;

    // 0x14294a31b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2922;

    // 0x14294a330: sub rbx, rsi
    rbx = v5391;

    // 0x14294a337: or rcx, rax
    rcx = t90;

    // 0x14294a33f: sete al
    rax = t91;

    // 0x14294a345: mov r10, rax
    r10 = v5416;

    // 0x14294a356: mov rdi, r9
    rdi = v5298;

    // 0x14294a359: xor rdi, rax
    rdi = t92;

    // 0x14294a35c: imul rdi, rax
    rdi = t93;

    // 0x14294a360: mov rcx, rdi
    rcx = v5447;

    // 0x14294a363: shr rcx, 0x3c
    rcx = t94;

    // 0x14294a367: mov r14, rdi
    r14 = v5447;

    // 0x14294a36a: shr r14, 0x20
    r14 = t95;

    // 0x14294a36e: shr r14, cl
    r14 = t96;

    // 0x14294a371: xor r14, rdi
    r14 = t97;

    // 0x14294a374: imul r14, rax
    r14 = t98;

    // 0x14294a378: xor r14, rdx
    r14 = t99;

    // 0x14294a382: add rbx, rsi
    rbx = v5363;

    // 0x14294a385: mov rax, r14
    rax = v5487;

    // 0x14294a388: sub rax, rbx
    rax = v5513;

    // 0x14294a399: add rcx, rax
    rcx = t100;

    // 0x14294a3aa: mov r15, qword ptr [rbp - 0x28]
    r15 = v2892;

    // 0x14294a3b5: mov rdi, r14
    rdi = v5570;

    // 0x14294a3c5: sub rcx, r14
    rcx = v5582;

    // 0x14294a3d3: mov r10, rcx
    r10 = v5605;

    // 0x14294a3e0: imul rax, qword ptr [rbp - 0x30]
    rax = t101;

    // 0x14294a3fc: lea ebx, [rax + rsi]
    rbx = t102;

    // 0x14294a3ff: and ebx, edx
    rbx = t103;

    // 0x14294a401: mov r13, rsi
    r13 = v5619;

    // 0x14294a404: mov r9, rsi
    r9 = v5619;

    // 0x14294a41d: mov r12, rax
    r12 = v5613;

    // 0x14294a420: shr r12, 0x17
    r12 = t104;

    // 0x14294a428: seta dl
    rdx = t105;

    // 0x14294a42b: add r12d, edx
    r12 = t106;

    // 0x14294a42e: add r13d, r12d
    r13 = t106;

    // 0x14294a431: mov ecx, r13d
    rcx = t106;

    // 0x14294a434: shl r13, 0x17
    r13 = t107;

    // 0x14294a438: or rbx, r13
    rbx = t108;

    // 0x14294a43b: mov r13, r9
    r13 = v5647;

    // 0x14294a442: shr rax, 0x2e
    rax = t109;

    // 0x14294a446: add eax, r13d
    rax = t110;

    // 0x14294a449: and ecx, r8d
    rcx = t111;

    // 0x14294a45b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4177;

    // 0x14294a464: seta r13b
    r13 = t112;

    // 0x14294a471: sete cl
    rcx = t113;

    // 0x14294a474: and ecx, edx
    rcx = t114;

    // 0x14294a476: or ecx, r13d
    rcx = t115;

    // 0x14294a479: add ecx, eax
    rcx = t116;

    // 0x14294a47b: shl rcx, 0x2e
    rcx = t117;

    // 0x14294a489: and rbx, rax
    rbx = t118;

    // 0x14294a48c: or rbx, rcx
    rbx = t119;

    // 0x14294a499: mov rsi, rbx
    rsi = v5850;

    // 0x14294a49c: xor rsi, rdx
    rsi = t120;

    // 0x14294a49f: imul rsi, rdx
    rsi = t121;

    // 0x14294a4a3: mov rcx, rsi
    rcx = v5868;

    // 0x14294a4a6: shr rcx, 0x3c
    rcx = t122;

    // 0x14294a4aa: mov rax, rsi
    rax = v5868;

    // 0x14294a4ad: shr rax, 0x20
    rax = t123;

    // 0x14294a4b1: shr rax, cl
    rax = t124;

    // 0x14294a4b4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4519;

    // 0x14294a4bb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4563;

    // 0x14294a4c6: xor rax, rsi
    rax = t125;

    // 0x14294a4c9: imul rax, rdx
    rax = t126;

    // 0x14294a4d7: mov rsi, rbx
    rsi = v5850;

    // 0x14294a4da: xor rsi, rdx
    rsi = t127;

    // 0x14294a4dd: imul rsi, rdx
    rsi = t128;

    // 0x14294a4e1: mov rcx, rsi
    rcx = v5930;

    // 0x14294a4e4: shr rcx, 0x3c
    rcx = t129;

    // 0x14294a4e8: mov r9, rsi
    r9 = v5930;

    // 0x14294a4eb: shr r9, 0x20
    r9 = t130;

    // 0x14294a4ef: shr r9, cl
    r9 = t131;

    // 0x14294a4f2: xor r9, rsi
    r9 = t132;

    // 0x14294a4f5: imul r9, rdx
    r9 = t133;

    // 0x14294a4f9: xor r9, rax
    r9 = t134;

    // 0x14294a506: xor rdx, r9
    rdx = t135;

    // 0x14294a513: mov r9, rbx
    r9 = v5850;

    // 0x14294a516: xor r9, rsi
    r9 = t136;

    // 0x14294a519: imul r9, rsi
    r9 = t137;

    // 0x14294a51d: mov rcx, r9
    rcx = v5997;

    // 0x14294a520: shr rcx, 0x3c
    rcx = t138;

    // 0x14294a524: mov r11, r9
    r11 = v5997;

    // 0x14294a527: shr r11, 0x20
    r11 = t139;

    // 0x14294a52b: shr r11, cl
    r11 = t140;

    // 0x14294a52e: xor r11, r9
    r11 = t141;

    // 0x14294a531: imul r11, rsi
    r11 = t142;

    // 0x14294a535: xor r11, rax
    r11 = t143;

    // 0x14294a542: xor rcx, r11
    rcx = t144;

    // 0x14294a545: or rcx, rdx
    rcx = t145;

    // 0x14294a548: sete r9b
    r9 = t146;

    // 0x14294a54c: and r9b, r15b
    r9 = t147;

    // 0x14294a559: mov rsi, rbx
    rsi = v5850;

    // 0x14294a55c: xor rsi, rdx
    rsi = t148;

    // 0x14294a55f: imul rsi, rdx
    rsi = t149;

    // 0x14294a563: mov rcx, rsi
    rcx = v6080;

    // 0x14294a566: shr rcx, 0x3c
    rcx = t150;

    // 0x14294a56a: mov r11, rsi
    r11 = v6080;

    // 0x14294a56d: shr r11, 0x20
    r11 = t151;

    // 0x14294a571: shr r11, cl
    r11 = t152;

    // 0x14294a574: xor r11, rsi
    r11 = t153;

    // 0x14294a577: imul r11, rdx
    r11 = t154;

    // 0x14294a57b: xor r11, rax
    r11 = t155;

    // 0x14294a58d: sete dl
    rdx = t156;

    // 0x14294a590: mov r8, rdx
    r8 = v6144;

    // 0x14294a59d: mov rsi, rbx
    rsi = v5850;

    // 0x14294a5a0: xor rsi, rdx
    rsi = t157;

    // 0x14294a5a3: imul rsi, rdx
    rsi = t158;

    // 0x14294a5a7: mov rcx, rsi
    rcx = v6159;

    // 0x14294a5aa: shr rcx, 0x3c
    rcx = t159;

    // 0x14294a5ae: mov r11, rsi
    r11 = v6159;

    // 0x14294a5b1: shr r11, 0x20
    r11 = t160;

    // 0x14294a5b5: shr r11, cl
    r11 = t161;

    // 0x14294a5c3: xor r11, rsi
    r11 = t162;

    // 0x14294a5c6: imul r11, rdx
    r11 = t163;

    // 0x14294a5ca: xor r11, rax
    r11 = t164;

    // 0x14294a5d1: mov rax, r11
    rax = v6219;

    // 0x14294a5d4: sub rax, r14
    rax = v6237;

    // 0x14294a5de: sub rax, r10
    rax = v6239;

    // 0x14294a5eb: add r14, rax
    r14 = t165;

    // 0x14294a5f2: sub rdi, r10
    rdi = v5574;

    // 0x14294a5f5: sub rdi, r14
    rdi = v6280;

    // 0x14294a602: mov r8, qword ptr [rbp - 0x68]
    r8 = v3472;

    // 0x14294a606: mov rsi, r8
    rsi = v6298;

    // 0x14294a609: xor rsi, rdx
    rsi = t166;

    // 0x14294a60c: imul rsi, rdx
    rsi = t167;

    // 0x14294a610: mov rcx, rsi
    rcx = v6309;

    // 0x14294a613: shr rcx, 0x3c
    rcx = t168;

    // 0x14294a617: mov rax, rsi
    rax = v6309;

    // 0x14294a61a: shr rax, 0x20
    rax = t169;

    // 0x14294a61e: shr rax, cl
    rax = t170;

    // 0x14294a62b: add r9, rdi
    r9 = v6338;

    // 0x14294a62e: xor rax, rsi
    rax = t171;

    // 0x14294a631: imul rax, rdx
    rax = t172;

    // 0x14294a63f: mov rdi, r8
    rdi = v6298;

    // 0x14294a642: xor rdi, rsi
    rdi = t173;

    // 0x14294a645: imul rdi, rsi
    rdi = t174;

    // 0x14294a649: mov rcx, rdi
    rcx = v6370;

    // 0x14294a64c: shr rcx, 0x3c
    rcx = t175;

    // 0x14294a650: mov rdx, rdi
    rdx = v6370;

    // 0x14294a653: shr rdx, 0x20
    rdx = t176;

    // 0x14294a657: shr rdx, cl
    rdx = t177;

    // 0x14294a65a: xor rdx, rdi
    rdx = t178;

    // 0x14294a65d: imul rdx, rsi
    rdx = t179;

    // 0x14294a661: xor rax, rdx
    rax = t180;

    // 0x14294a66e: mov rdi, r8
    rdi = v6298;

    // 0x14294a671: xor rdi, rsi
    rdi = t181;

    // 0x14294a674: imul rdi, rsi
    rdi = t182;

    // 0x14294a678: mov rcx, rdi
    rcx = v6428;

    // 0x14294a67b: shr rcx, 0x3c
    rcx = t183;

    // 0x14294a67f: mov r11, rdi
    r11 = v6428;

    // 0x14294a682: shr r11, 0x20
    r11 = t184;

    // 0x14294a686: shr r11, cl
    r11 = t185;

    // 0x14294a693: xor rcx, rax
    rcx = t186;

    // 0x14294a696: xor r11, rdi
    r11 = t187;

    // 0x14294a699: imul r11, rsi
    r11 = t188;

    // 0x14294a69d: xor r11, rdx
    r11 = t189;

    // 0x14294a6aa: xor rax, r11
    rax = t190;

    // 0x14294a6ad: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2820;

    // 0x14294a6b1: mov r11b, byte ptr [rbp - 1]
    r11 = t191;

    // 0x14294a6c0: or rax, rcx
    rax = t192;

    // 0x14294a6c3: sete al
    rax = t193;

    // 0x14294a6d0: mov r12, r8
    r12 = v6298;

    // 0x14294a6d3: xor r12, rsi
    r12 = t194;

    // 0x14294a6d6: imul r12, rsi
    r12 = t195;

    // 0x14294a6da: mov rcx, r12
    rcx = v6530;

    // 0x14294a6dd: shr rcx, 0x3c
    rcx = t196;

    // 0x14294a6e1: mov rdi, r12
    rdi = v6530;

    // 0x14294a6e4: shr rdi, 0x20
    rdi = t197;

    // 0x14294a6e8: shr rdi, cl
    rdi = t198;

    // 0x14294a6eb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4078;

    // 0x14294a6f2: mov r15, qword ptr [rbp - 0x10]
    r15 = v4580;

    // 0x14294a6fe: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4677;

    // 0x14294a705: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4705;

    // 0x14294a710: xor rdi, r12
    rdi = t199;

    // 0x14294a713: imul rdi, rsi
    rdi = t200;

    // 0x14294a717: and al, r11b
    rax = t201;

    // 0x14294a71a: xor rdi, rdx
    rdi = t202;

    // 0x14294a72d: sete r12b
    r12 = t203;

    // 0x14294a741: xor r8, rax
    r8 = t204;

    // 0x14294a744: imul r8, rax
    r8 = t205;

    // 0x14294a748: mov rcx, r8
    rcx = v6649;

    // 0x14294a74b: shr rcx, 0x3c
    rcx = t206;

    // 0x14294a74f: mov rdi, r8
    rdi = v6649;

    // 0x14294a752: shr rdi, 0x20
    rdi = t207;

    // 0x14294a756: shr rdi, cl
    rdi = t208;

    // 0x14294a759: xor rdi, r8
    rdi = t209;

    // 0x14294a75c: imul rdi, rax
    rdi = t210;

    // 0x14294a760: xor rdi, rdx
    rdi = t211;

    // 0x14294a763: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5505;

    // 0x14294a767: sub rdi, rdx
    rdi = v6689;

    // 0x14294a76a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5544;

    // 0x14294a771: sub rdi, rcx
    rdi = v6698;

    // 0x14294a774: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5609;

    // 0x14294a77b: sub rdi, rsi
    rdi = v6708;

    // 0x14294a77e: sub rdi, r9
    rdi = v6718;

    // 0x14294a781: sub rdi, r14
    rdi = v6726;

    // 0x14294a78e: add rax, rdi
    rax = t212;

    // 0x14294a791: add rdx, qword ptr [rbp - 0x98]
    rdx = v2805;

    // 0x14294a798: add rdx, rcx
    rdx = v6752;

    // 0x14294a79b: add rdx, rsi
    rdx = v6760;

    // 0x14294a79e: add rdx, r14
    rdx = v6768;

    // 0x14294a7a1: add rdx, r9
    rdx = v6776;

    // 0x14294a7b5: add rdx, rax
    rdx = v6798;

    // 0x14294a7bc: mov r14, qword ptr [rbp - 0x30]
    r14 = v2994;

    // 0x14294a7c0: mov rdi, r14
    rdi = v6825;

    // 0x14294a7c3: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3078;

    // 0x14294a7ca: sub rdi, r11
    rdi = t213;

    // 0x14294a7cd: mov rax, qword ptr [rbp - 0x48]
    rax = v5080;

    // 0x14294a7d5: add r11, rax
    r11 = v6829;

    // 0x14294a7d8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3052;

    // 0x14294a7dc: lea ecx, [rsi + 4]
    rcx = t214;

    // 0x14294a7df: and ecx, 0x3ffffff
    rcx = t215;

    // 0x14294a7e5: mov rdx, rsi
    rdx = v6853;

    // 0x14294a7e8: mov r8, rsi
    r8 = v6853;

    // 0x14294a7eb: shr rdx, 0x1a
    rdx = t216;

    // 0x14294a7f4: setb sil
    rsi = t217;

    // 0x14294a7f8: add edx, esi
    rdx = t218;

    // 0x14294a7fa: mov r9, rdx
    r9 = v6895;

    // 0x14294a7fd: shl r9, 0x1a
    r9 = t219;

    // 0x14294a801: or rcx, r9
    rcx = t220;

    // 0x14294a804: mov r9, r8
    r9 = v6868;

    // 0x14294a807: shr r9, 0x34
    r9 = t221;

    // 0x14294a814: sete r10b
    r10 = t222;

    // 0x14294a818: and r10d, esi
    r10 = t223;

    // 0x14294a81b: add r10d, r9d
    r10 = t224;

    // 0x14294a828: and rdx, rcx
    rdx = t225;

    // 0x14294a82b: shl r10, 0x34
    r10 = t226;

    // 0x14294a82f: sub rdx, r11
    rdx = t227;

    // 0x14294a832: add rdx, r10
    rdx = t228;

    // 0x14294a83a: add r11, rdx
    r11 = v6845;

    // 0x14294a83d: add rdx, rax
    rdx = v6841;

    // 0x14294a840: sub rdi, rdx
    rdi = v6831;

    // 0x14294a843: mov rax, rdi
    rax = v7013;

    // 0x14294a84b: add r11, rax
    r11 = v6997;

    // 0x14294a84e: sub rdi, rax
    rdi = v7013;

    // 0x14294a85b: mov rdx, rbx
    rdx = v5850;

    // 0x14294a85e: xor rdx, rax
    rdx = t229;

    // 0x14294a861: imul rdx, rax
    rdx = t230;

    // 0x14294a865: mov rcx, rdx
    rcx = v7054;

    // 0x14294a868: shr rcx, 0x3c
    rcx = t231;

    // 0x14294a86c: mov rsi, rdx
    rsi = v7054;

    // 0x14294a86f: shr rsi, 0x20
    rsi = t232;

    // 0x14294a873: shr rsi, cl
    rsi = t233;

    // 0x14294a876: xor rsi, rdx
    rsi = t234;

    // 0x14294a879: imul rsi, rax
    rsi = t235;

    // 0x14294a887: xor rbx, rax
    rbx = t236;

    // 0x14294a88a: imul rbx, rax
    rbx = t237;

    // 0x14294a88e: mov rcx, rbx
    rcx = v7103;

    // 0x14294a891: shr rcx, 0x3c
    rcx = t238;

    // 0x14294a895: mov rdx, rbx
    rdx = v7103;

    // 0x14294a898: shr rdx, 0x20
    rdx = t239;

    // 0x14294a89c: shr rdx, cl
    rdx = t240;

    // 0x14294a89f: xor rdx, rbx
    rdx = t241;

    // 0x14294a8a2: imul rdx, rax
    rdx = t242;

    // 0x14294a8a6: xor rdx, rsi
    rdx = t243;

    // 0x14294a8b3: xor rax, rdx
    rax = t244;

    // 0x14294a8c0: add rcx, rax
    rcx = t245;

    // 0x14294a8cd: add rax, rdi
    rax = t246;

    // 0x14294a8d5: add r11, rax
    r11 = v7027;

    // 0x14294a8e2: imul rsi, r14
    rsi = t247;

    // 0x14294a8e6: mov r8d, ecx
    r8 = t248;

    // 0x14294a8ee: and r8d, ebx
    r8 = t249;

    // 0x14294a8f1: lea edx, [rsi + rcx]
    rdx = t250;

    // 0x14294a8f4: and edx, ebx
    rdx = t251;

    // 0x14294a8f6: mov r9, rsi
    r9 = v7193;

    // 0x14294a8f9: shr r9, 0x17
    r9 = t252;

    // 0x14294a8fd: mov r14, rcx
    r14 = v7161;

    // 0x14294a900: shr r14, 0x17
    r14 = t253;

    // 0x14294a904: mov r15d, r14d
    r15 = t254;

    // 0x14294a907: and r15d, ebx
    r15 = t255;

    // 0x14294a910: seta r10b
    r10 = t256;

    // 0x14294a914: add r9d, r10d
    r9 = t257;

    // 0x14294a917: add r14d, r9d
    r14 = t258;

    // 0x14294a91a: and ebx, r14d
    rbx = t259;

    // 0x14294a91d: shl r14, 0x17
    r14 = t260;

    // 0x14294a921: or rdx, r14
    rdx = t261;

    // 0x14294a924: shr rsi, 0x2e
    rsi = t262;

    // 0x14294a928: shr rcx, 0x2e
    rcx = t263;

    // 0x14294a92c: add ecx, esi
    rcx = t264;

    // 0x14294a933: seta sil
    rsi = t265;

    // 0x14294a941: sete r8b
    r8 = t266;

    // 0x14294a945: and r8d, r10d
    r8 = t267;

    // 0x14294a948: or r8d, esi
    r8 = t268;

    // 0x14294a94b: add r8d, ecx
    r8 = t269;

    // 0x14294a958: and rdx, rcx
    rdx = t270;

    // 0x14294a95b: shl r8, 0x2e
    r8 = t271;

    // 0x14294a95f: or rdx, r8
    rdx = t272;

    // 0x14294a96c: imul rcx, rdx
    rcx = t273;

    // 0x14294a970: sub rdi, rax
    rdi = v7035;

    // 0x14294a973: mov rax, r11
    rax = v7183;

    // 0x14294a976: sub rcx, r11
    rcx = t274;

    // 0x14294a979: mov r11, qword ptr [rbp - 0x38]
    r11 = v6190;

    // 0x14294a981: add rax, rcx
    rax = v7425;

    // 0x14294a984: sub rdi, rcx
    rdi = v7417;

    // 0x14294a987: mov rbx, r12
    rbx = v6633;

    // 0x14294a98a: or rbx, r13
    rbx = v6504;

    // 0x14294a991: add rdi, rax
    rdi = v7441;

    // 0x14294a999: mov r14, qword ptr [rbp - 0x78]
    r14 = v4251;

    // 0x14294a99d: mov esi, r14d
    rsi = t275;

    // 0x14294a9a0: and esi, edx
    rsi = t276;

    // 0x14294a9a2: lea ecx, [r14 + 0x160]
    rcx = t277;

    // 0x14294a9a9: and ecx, edx
    rcx = t278;

    // 0x14294a9ab: mov r8, r14
    r8 = v7480;

    // 0x14294a9ae: shr r8, 0x1f
    r8 = t279;

    // 0x14294a9b2: mov r9d, r8d
    r9 = t280;

    // 0x14294a9b5: and r9d, edx
    r9 = t281;

    // 0x14294a9ba: adc r8d, 0
    r8 = t282;

    // 0x14294a9be: and edx, r8d
    rdx = t283;

    // 0x14294a9c1: shl r8, 0x1f
    r8 = t284;

    // 0x14294a9c5: or rcx, r8
    rcx = t285;

    // 0x14294a9c8: mov rsi, r14
    rsi = v7480;

    // 0x14294a9cb: shr rsi, 0x3e
    rsi = t286;

    // 0x14294a9d2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x14294a9d9: mov rax, qword ptr [rbp - 0x18]
    rax = v6806;

    // 0x14294a9e0: adc sil, 0
    rsi = t287;

    // 0x14294a9f2: and rdi, rcx
    rdi = t288;

    // 0x14294a9f5: movzx ecx, sil
    rcx = t289;

    // 0x14294a9f9: shl rcx, 0x3e
    rcx = t290;

    // 0x14294a9fd: or rdi, rcx
    rdi = t291;

    // 0x14294aa00: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3009;

    // 0x14294aa04: sub rdx, rdi
    rdx = t292;

    // 0x14294aa07: mov r10, qword ptr [rbp - 0x48]
    r10 = v5080;

    // 0x14294aa0b: mov rcx, r10
    rcx = v7651;

    // 0x14294aa1c: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x14294aa23: sub rsi, rdi
    rsi = t293;

    // 0x14294aa26: sub rsi, rcx
    rsi = v7670;

    // 0x14294aa33: add r8, rsi
    r8 = t294;

    // 0x14294aa36: lea r9, [rcx + rdi]
    r9 = v7634;

    // 0x14294aa3a: sub rdx, rcx
    rdx = v7643;

    // 0x14294aa3d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5373;

    // 0x14294aa45: add r9, r8
    r9 = v7696;

    // 0x14294aa48: sub rdx, r8
    rdx = v7698;

    // 0x14294aa4b: or rdi, r10
    rdi = v7651;

    // 0x14294aa4e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5416;

    // 0x14294aa52: or rcx, qword ptr [rbp - 0x20]
    rcx = v5592;

    // 0x14294aa56: mov rsi, rcx
    rsi = v7737;

    // 0x14294aa59: or rsi, r13
    rsi = v6504;

    // 0x14294aa5c: or rdi, r12
    rdi = v6633;

    // 0x14294aa5f: or rdi, rsi
    rdi = v7746;

    // 0x14294aa62: or rsi, r12
    rsi = v6633;

    // 0x14294aa65: or rsi, r11
    rsi = v7435;

    // 0x14294aa6c: add rsi, r9
    rsi = v7712;

    // 0x14294aa7d: mov rsi, rax
    rsi = v7661;

    // 0x14294aa9b: or r10, qword ptr [rbp - 0x128]
    r10 = v2952;

    // 0x14294aaa2: or r13, r10
    r13 = v7835;

    // 0x14294aaa5: or r13, r12
    r13 = v7842;

    // 0x14294aaa8: mov r8, qword ptr [rbp - 0x80]
    r8 = v3052;

    // 0x14294aaac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4251;

    // 0x14294aab0: sub rsi, r8
    rsi = t295;

    // 0x14294aab3: or r13, rcx
    r13 = v7849;

    // 0x14294aab6: or r13, r11
    r13 = v7868;

    // 0x14294aab9: imul rsi, r13
    rsi = v7860;

    // 0x14294aabd: add rsi, r8
    rsi = t296;

    // 0x14294aac7: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3022;

    // 0x14294aace: sub r8, rsi
    r8 = t297;

    // 0x14294aad1: or rdi, r11
    rdi = v7435;

    // 0x14294aad4: mov rax, r11
    rax = v7435;

    // 0x14294aadb: add rdi, rsi
    rdi = v7905;

    // 0x14294aae5: mov r8, qword ptr [rbp - 0x70]
    r8 = v3065;

    // 0x14294aafd: mov r14, qword ptr [rbp - 0x110]
    r14 = v3711;

    // 0x14294ab0b: add r14, qword ptr [rbp - 0xd0]
    r14 = v7969;

    // 0x14294ab12: mov rsi, rcx
    rsi = v7737;

    // 0x14294ab15: or rsi, r10
    rsi = v7835;

    // 0x14294ab18: mov rdi, rsi
    rdi = v7987;

    // 0x14294ab1b: imul rdi, r8
    rdi = v7959;

    // 0x14294ab30: sub r8, r14
    r8 = v8008;

    // 0x14294ab33: add rdi, r14
    rdi = v8024;

    // 0x14294ab3a: add rdi, r8
    rdi = v8044;

    // 0x14294ab44: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3009;

    // 0x14294ab48: mov r8, qword ptr [rbp - 0x130]
    r8 = v3091;

    // 0x14294ab4f: sub r8, rdi
    r8 = t298;

    // 0x14294ab52: or rsi, r11
    rsi = v7987;

    // 0x14294ab55: imul rsi, r8
    rsi = v8071;

    // 0x14294ab59: mov r8, qword ptr [rbp - 0x138]
    r8 = v3145;

    // 0x14294ab60: sub r8, rdi
    r8 = t299;

    // 0x14294ab63: add rdi, rsi
    rdi = t300;

    // 0x14294ab66: sub r8, rsi
    r8 = t301;

    // 0x14294ab6d: add r8, rdi
    r8 = v8100;

    // 0x14294ab77: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2994;

    // 0x14294ab7b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3117;

    // 0x14294ab82: sub rdi, rsi
    rdi = t302;

    // 0x14294ab85: imul rdi, r13
    rdi = v8143;

    // 0x14294ab89: add rdi, rsi
    rdi = t303;

    // 0x14294ab93: mov r8, qword ptr [rbp - 0x68]
    r8 = v3472;

    // 0x14294ab97: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3132;

    // 0x14294ab9e: sub r8, rdi
    r8 = t304;

    // 0x14294aba1: mov r14, qword ptr [rbp - 0x58]
    r14 = v5416;

    // 0x14294aba5: or r10, r14
    r10 = v7835;

    // 0x14294aba8: imul r10, r8
    r10 = v8178;

    // 0x14294abac: sub r8, r10
    r8 = t305;

    // 0x14294abaf: mov r11, qword ptr [rbp - 0x88]
    r11 = v4078;

    // 0x14294abb6: sub r11, rdi
    r11 = t306;

    // 0x14294abb9: sub r11, r10
    r11 = t307;

    // 0x14294abbc: lea rsi, [r10 + rdi]
    rsi = t308;

    // 0x14294abc0: mov r10, rdi
    r10 = v8176;

    // 0x14294abcd: add rdi, r8
    rdi = t309;

    // 0x14294abd0: mov r12, qword ptr [rbp - 0x20]
    r12 = v5592;

    // 0x14294abd8: add rsi, rdi
    rsi = v8225;

    // 0x14294abdb: sub r11, rdi
    r11 = v8217;

    // 0x14294abde: sub r8, rdi
    r8 = v8199;

    // 0x14294abe5: add rsi, r11
    rsi = v8245;

    // 0x14294abe8: sub r8, r11
    r8 = v8261;

    // 0x14294abef: add r8, rsi
    r8 = v8273;

    // 0x14294abf9: mov rsi, r10
    rsi = v8227;

    // 0x14294abfc: sub rsi, rdx
    rsi = t310;

    // 0x14294ac09: add rsi, rdi
    rsi = t311;

    // 0x14294ac0c: mov r8, rsi
    r8 = v8324;

    // 0x14294ac0f: mov r10, rsi
    r10 = v8324;

    // 0x14294ac12: mov r13, qword ptr [rbp - 0x48]
    r13 = v5080;

    // 0x14294ac1a: add rdx, r8
    rdx = v7808;

    // 0x14294ac2d: mov r11, qword ptr [rbp - 0x50]
    r11 = v5373;

    // 0x14294ac35: add r8, rsi
    r8 = v8370;

    // 0x14294ac38: sub r10, r8
    r10 = v8334;

    // 0x14294ac4a: add rsi, rdx
    rsi = v8342;

    // 0x14294ac51: add rsi, rcx
    rsi = v8396;

    // 0x14294ac5a: sub r10, rcx
    r10 = v8382;

    // 0x14294ac61: sub r10, r8
    r10 = v8432;

    // 0x14294ac64: add r8, rsi
    r8 = v8408;

    // 0x14294ac78: add rcx, r10
    rcx = v8462;

    // 0x14294ac82: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4962;

    // 0x14294ac89: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5487;

    // 0x14294ac90: sub rdx, r9
    rdx = t312;

    // 0x14294ac9d: add rcx, rdx
    rcx = t313;

    // 0x14294aca4: lea rdx, [r9 + rcx]
    rdx = v8493;

    // 0x14294acab: mov rsi, rdx
    rsi = v8521;

    // 0x14294acae: mov r8, qword ptr [rbp - 0x98]
    r8 = v2805;

    // 0x14294acc9: sub rdx, rdi
    rdx = v8521;

    // 0x14294acd9: add rsi, qword ptr [rbp - 0x28]
    rsi = t314;

    // 0x14294acdd: mov rdx, r9
    rdx = v8493;

    // 0x14294ace3: add rdx, rcx
    rdx = v8583;

    // 0x14294ace6: add rdx, rdi
    rdx = v8591;

    // 0x14294acfa: add rcx, rsi
    rcx = v8609;

    // 0x14294ad1b: mov rcx, r13
    rcx = v8336;

    // 0x14294ad33: add rdx, rsi
    rdx = v8669;

    // 0x14294ad48: sub rsi, rdx
    rsi = v8654;

    // 0x14294ad4b: add rdi, rsi
    rdi = v8683;

    // 0x14294ad52: sub rsi, rdi
    rsi = v8689;

    // 0x14294ad5f: add r8, rsi
    r8 = v8717;

    // 0x14294ad6d: sub rsi, r8
    rsi = v8709;

    // 0x14294ad7a: add r9, rsi
    r9 = v8747;

    // 0x14294ad81: sub rsi, r9
    rsi = v8739;

    // 0x14294ad8e: add r10, rsi
    r10 = v8769;

    // 0x14294ad95: add rcx, qword ptr [rbp - 0x90]
    rcx = v3039;

    // 0x14294ad9c: add rcx, rdx
    rcx = v8783;

    // 0x14294ad9f: add rcx, rdi
    rcx = v8791;

    // 0x14294ada2: add rcx, r8
    rcx = v8799;

    // 0x14294ada5: add rcx, r9
    rcx = v8807;

    // 0x14294ada8: add rcx, r10
    rcx = v8815;

    // 0x14294adbc: mov r12, r15
    r12 = v7580;

    // 0x14294adc6: pop rbp
    rbp = v2057;

    // 0x140442fc0: mov rsp, r12
    rsp = v8849;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7470;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7785;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7886;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8048;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8120;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8155;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8293;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8474;

    // 0x1401f48e6: mov rsi, r8
    rsi = v8883;

    // 0x1401f48e9: mov r8, rcx
    r8 = v8877;

    // 0x1401f48f6: mov r10, rcx
    r10 = v8877;

    // 0x1401f48f9: imul r10, rax
    r10 = t315;

    // 0x1401f48fd: mov r15, r10
    r15 = v9055;

    // 0x1401f4900: shr r15, 0x20
    r15 = t316;

    // 0x1401f4904: mov rcx, r10
    rcx = v9055;

    // 0x1401f4907: shr rcx, 0x3c
    rcx = t317;

    // 0x1401f490b: shr r15, cl
    r15 = t318;

    // 0x1401f490e: xor r15, r10
    r15 = t319;

    // 0x1401f4911: imul r15, rax
    r15 = t320;

    // 0x1401f4915: xor r15, r8
    r15 = t321;

    // 0x1401f4922: imul rax, r15
    rax = t322;

    // 0x1401f4930: xor rcx, rax
    rcx = t323;

    // 0x1401f4aea: pop rbx
    rbx = v8927;

    // 0x1401f4aeb: pop rbp
    rbp = v8919;

    // 0x1401f4aec: pop rdi
    rdi = v8929;

    // 0x1401f4aed: pop rsi
    rsi = v8897;

    // 0x1401f4aee: pop r12
    r12 = v8887;

    // 0x1401f4af0: pop r14
    r14 = v8889;

    // 0x1401f4af2: pop r15
    r15 = v8913;

    // 0x14038d0ae: pop rax
    rax = v9126;

    // 0x14038d0c9: pop rax
    rax = v9385;

    // 0x14038d18b: pop rbx
    rbx = v9141;

    // 0x14038d18c: pop rax
    rax = v9432;

    // 0x1421ed75b: mov rax, qword ptr [r12]
    rax = v9781;

    // 0x14230fde2: mov rbp, rsp
    rbp = v9874;

    // 0x14230fdec: mov r13, qword ptr [r12 + 0x88]
    r13 = v9150;

    // 0x14230fdf9: mov ecx, r13d
    rcx = t324;

    // 0x14230fdfc: and ecx, edi
    rcx = t325;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    rsi = t326;

    // 0x14230fe08: and esi, edi
    rsi = t327;

    // 0x14230fe0a: mov rdx, r13
    rdx = v9896;

    // 0x14230fe0d: shr rdx, 0x17
    rdx = t328;

    // 0x14230fe15: mov eax, edx
    rax = t329;

    // 0x14230fe17: and eax, edi
    rax = t330;

    // 0x14230fe19: mov ebx, eax
    rbx = t330;

    // 0x14230fe20: mov eax, edx
    rax = t331;

    // 0x14230fe22: adc eax, 0
    rax = t332;

    // 0x14230fe25: mov ecx, eax
    rcx = t332;

    // 0x14230fe27: and ecx, edi
    rcx = t333;

    // 0x14230fe29: shl rax, 0x17
    rax = t334;

    // 0x14230fe2d: or rsi, rax
    rsi = t335;

    // 0x14230fe30: mov rax, r13
    rax = v9896;

    // 0x14230fe33: shr rax, 0x2e
    rax = t336;

    // 0x14230fe3d: adc eax, 0
    rax = t337;

    // 0x14230fe40: shl rax, 0x2e
    rax = t338;

    // 0x14230fe4e: and rsi, rcx
    rsi = t339;

    // 0x14230fe51: or rsi, rax
    rsi = t340;

    // 0x14230fe54: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9835;

    // 0x14230fe8c: sub rbx, rsi
    rbx = t341;

    // 0x14230fec5: mov r11, rcx
    r11 = v10181;

    // 0x14230ff32: add rax, rdi
    rax = v10265;

    // 0x14230ff4e: mov rax, qword ptr [r12 + 0xa8]
    rax = v9419;

    // 0x14230ff5d: mov r10, r11
    r10 = v10189;

    // 0x14230ff6a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v8911;

    // 0x14230ff72: add rdi, r10
    rdi = t342;

    // 0x14230ff7c: mov rdi, rcx
    rdi = v10244;

    // 0x14230ff89: mov rax, qword ptr [r12 + 0x120]
    rax = v9144;

    // 0x14230ff91: add rax, rdi
    rax = t343;

    // 0x14230ff9b: mov rax, qword ptr [r12 + 0x50]
    rax = v9156;

    // 0x14230ffa0: mov r11d, eax
    r11 = t344;

    // 0x14230ffa8: and r11d, ecx
    r11 = t345;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    r14 = t346;

    // 0x14230ffaf: and r14d, ecx
    r14 = t347;

    // 0x14230ffb2: mov rdi, rax
    rdi = v10444;

    // 0x14230ffb5: mov r10, rax
    r10 = v10444;

    // 0x14230ffb8: shr rdi, 0x17
    rdi = t348;

    // 0x14230ffbc: mov r15d, edi
    r15 = t349;

    // 0x14230ffbf: and r15d, ecx
    r15 = t350;

    // 0x14230ffcb: mov r11d, edi
    r11 = t351;

    // 0x14230ffce: adc r11d, 0
    r11 = t352;

    // 0x14230ffd2: mov rax, r12
    rax = v9777;

    // 0x14230ffd5: mov r12d, r11d
    r12 = t352;

    // 0x14230ffd8: shl r11, 0x17
    r11 = t353;

    // 0x14230ffdc: or r14, r11
    r14 = t354;

    // 0x14230ffdf: and r12d, r8d
    r12 = t355;

    // 0x14230ffe2: mov r11, r10
    r11 = v10472;

    // 0x14230ffe5: mov rcx, r10
    rcx = v10472;

    // 0x14230ffef: shr r11, 0x2e
    r11 = t356;

    // 0x14230fff6: mov r15d, r11d
    r15 = t357;

    // 0x14230fff9: adc r15d, 0
    r15 = t358;

    // 0x142310004: mov r12, qword ptr [rax]
    r12 = v9814;

    // 0x14231000e: mov r10, qword ptr [rax + 8]
    r10 = v9110;

    // 0x142310019: mov r10, qword ptr [rax + 0x30]
    r10 = v9049;

    // 0x142310024: mov r10, qword ptr [rax + 0x48]
    r10 = v9153;

    // 0x14231002c: mov r10, qword ptr [rax + 0xc0]
    r10 = v9494;

    // 0x14231003a: mov r10, qword ptr [rax + 0xe8]
    r10 = v8907;

    // 0x142310048: mov r10, qword ptr [rax + 0xf0]
    r10 = v9510;

    // 0x142310056: mov r10, qword ptr [rax + 0x100]
    r10 = v9159;

    // 0x142310064: mov r12, qword ptr [rax + 0x150]
    r12 = v9507;

    // 0x142310072: mov r12, qword ptr [rax + 0x158]
    r12 = v9147;

    // 0x14231009c: mov rax, qword ptr [rax + 0x170]
    rax = v8933;

    // 0x1423100ad: shl r15, 0x2e
    r15 = t359;

    // 0x1423100bb: and r14, rax
    r14 = t360;

    // 0x1423100be: or r14, r15
    r14 = t361;

    // 0x1423100c8: mov rsi, r12
    rsi = v10792;

    // 0x1423100cb: sub rsi, r14
    rsi = t362;

    // 0x1423100dc: mov r10, r13
    r10 = v9896;

    // 0x1423100df: lea esi, [rbx + r13]
    rsi = t363;

    // 0x1423100e3: and esi, r8d
    rsi = t364;

    // 0x1423100eb: setb r14b
    r14 = t365;

    // 0x1423100ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9931;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    rbx = t366;

    // 0x1423100f7: mov r15, rbx
    r15 = v10845;

    // 0x1423100fa: shl r15, 0x17
    r15 = t367;

    // 0x1423100fe: or rsi, r15
    rsi = t368;

    // 0x14231010a: sete r15b
    r15 = t369;

    // 0x14231010e: and r15d, r14d
    r15 = t370;

    // 0x142310111: mov r13, qword ptr [rbp - 0x38]
    r13 = v10015;

    // 0x142310115: add r15d, r13d
    r15 = t371;

    // 0x142310118: shl r15, 0x2e
    r15 = t372;

    // 0x14231011c: and rsi, rax
    rsi = t373;

    // 0x14231011f: or rsi, r15
    rsi = t374;

    // 0x142310122: mov rbx, r12
    rbx = v10792;

    // 0x142310125: sub rbx, rsi
    rbx = t375;

    // 0x142310130: lea esi, [rcx + 0x70]
    rsi = t376;

    // 0x142310133: and esi, r8d
    rsi = t377;

    // 0x14231013b: setb bl
    rbx = t378;

    // 0x14231013e: add edi, ebx
    rdi = t379;

    // 0x142310140: mov r14, rdi
    r14 = v10981;

    // 0x142310143: shl r14, 0x17
    r14 = t380;

    // 0x142310147: or rsi, r14
    rsi = t381;

    // 0x142310153: sete r14b
    r14 = t382;

    // 0x142310157: and r14d, ebx
    r14 = t383;

    // 0x14231015a: add r14d, r11d
    r14 = t384;

    // 0x14231015d: shl r14, 0x2e
    r14 = t385;

    // 0x142310161: mov r8, rax
    r8 = v10776;

    // 0x142310164: and rsi, rax
    rsi = t386;

    // 0x142310167: or rsi, r14
    rsi = t387;

    // 0x14231016a: mov r11, r12
    r11 = v10792;

    // 0x14231016d: sub r11, rsi
    r11 = t388;

    // 0x142310174: mov rax, r9
    rax = v10117;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    rdi = t389;

    // 0x142310188: and edi, r9d
    rdi = t390;

    // 0x14231018b: mov ecx, dword ptr [rbp - 0x18]
    rcx = t325;

    // 0x142310190: mov ebx, edx
    rbx = t391;

    // 0x142310192: adc ebx, 0
    rbx = t392;

    // 0x142310195: mov r14d, ebx
    r14 = t392;

    // 0x142310198: shl rbx, 0x17
    rbx = t393;

    // 0x14231019c: or rdi, rbx
    rdi = t394;

    // 0x14231019f: and r14d, r9d
    r14 = t395;

    // 0x1423101a2: mov r15d, dword ptr [rbp - 0x20]
    r15 = t330;

    // 0x1423101a9: mov r9, r13
    r9 = v10887;

    // 0x1423101ac: mov ebx, r9d
    rbx = t396;

    // 0x1423101af: adc ebx, 0
    rbx = t397;

    // 0x1423101b6: shl rbx, 0x2e
    rbx = t398;

    // 0x1423101ba: and rdi, r8
    rdi = t399;

    // 0x1423101bd: or rdi, rbx
    rdi = t400;

    // 0x1423101c0: mov r11, r12
    r11 = v10792;

    // 0x1423101c3: sub r11, rdi
    r11 = t401;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    rsi = t402;

    // 0x1423101df: and esi, r10d
    rsi = t403;

    // 0x1423101e4: mov edi, edx
    rdi = t404;

    // 0x1423101e6: adc edi, 0
    rdi = t405;

    // 0x1423101e9: mov ebx, edi
    rbx = t405;

    // 0x1423101eb: shl rdi, 0x17
    rdi = t406;

    // 0x1423101ef: or rsi, rdi
    rsi = t407;

    // 0x1423101f2: and ebx, r10d
    rbx = t408;

    // 0x1423101fe: mov r10d, r15d
    r10 = t330;

    // 0x142310201: mov edi, r9d
    rdi = t409;

    // 0x142310204: adc edi, 0
    rdi = t410;

    // 0x142310207: shl rdi, 0x2e
    rdi = t411;

    // 0x14231020b: and rsi, r8
    rsi = t412;

    // 0x14231020e: or rsi, rdi
    rsi = t413;

    // 0x142310211: mov r13, r12
    r13 = v10792;

    // 0x142310214: mov rdi, r12
    rdi = v10792;

    // 0x142310217: sub rdi, rsi
    rdi = t414;

    // 0x14231022e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10073;

    // 0x142310248: mov rax, rdi
    rax = v11381;

    // 0x14231024f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10347;

    // 0x142310259: mov rdi, r13
    rdi = v11398;

    // 0x14231026c: mov bl, byte ptr [rbp - 0x78]
    rbx = t415;

    // 0x14231026f: or bl, al
    rbx = t415;

    // 0x142310274: imul r11, rbx
    r11 = v11418;

    // 0x14231027b: mov rax, rcx
    rax = v11396;

    // 0x1423102a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10632;

    // 0x1423102b3: mov rdi, rcx
    rdi = v11491;

    // 0x1423102c8: mov r11, r15
    r11 = v11528;

    // 0x1423102d2: mov r11, rcx
    r11 = v11491;

    // 0x142310311: mov r14, rax
    r14 = v11449;

    // 0x14231031a: mov rax, qword ptr [rbp - 0x48]
    rax = v11075;

    // 0x142310329: mov r14, r9
    r14 = v11650;

    // 0x14231032f: add rsi, r15
    rsi = v11600;

    // 0x142310332: sub r14, r15
    r14 = v11654;

    // 0x14231033a: movdqu xmm0, xmmword ptr [r14 + rsi]
    zmm0 = t416;

    // 0x142310340: mov r8, qword ptr [rbp - 0x80]
    r8 = v10812;

    // 0x142310344: lea esi, [r8 + 0x264]
    rsi = t417;

    // 0x142310351: and esi, r12d
    rsi = t418;

    // 0x142310354: mov edx, dword ptr [rbp - 0x18]
    rdx = t325;

    // 0x142310359: mov r14, qword ptr [rbp - 0x10]
    r14 = v9931;

    // 0x14231035d: adc r14d, 0
    r14 = t419;

    // 0x142310361: mov r15d, r14d
    r15 = t419;

    // 0x142310364: shl r14, 0x17
    r14 = t420;

    // 0x142310368: or rsi, r14
    rsi = t421;

    // 0x14231036b: and r15d, r12d
    r15 = t422;

    // 0x142310371: mov r10, qword ptr [rbp - 0x38]
    r10 = v10015;

    // 0x142310375: mov r14d, r10d
    r14 = t423;

    // 0x142310378: adc r14d, 0
    r14 = t424;

    // 0x14231037c: shl r14, 0x2e
    r14 = t425;

    // 0x14231038a: and rsi, r12
    rsi = t426;

    // 0x14231038d: or rsi, r14
    rsi = t427;

    // 0x142310390: mov r14, r9
    r14 = v11650;

    // 0x142310393: sub r14, rsi
    r14 = t428;

    // 0x1423103b7: mov r15, rdi
    r15 = v11851;

    // 0x1423103e2: mov rcx, r9
    rcx = v11650;

    // 0x1423103ec: mov rdi, rax
    rdi = v11644;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    r15 = t429;

    // 0x1423103ff: and r15d, ecx
    r15 = t430;

    // 0x142310405: mov rax, qword ptr [rbp - 0x10]
    rax = v9931;

    // 0x142310409: adc eax, 0
    rax = t431;

    // 0x14231040c: mov r8d, eax
    r8 = t431;

    // 0x14231040f: shl rax, 0x17
    rax = t432;

    // 0x142310413: or r15, rax
    r15 = t433;

    // 0x142310416: and r8d, ecx
    r8 = t434;

    // 0x14231041d: adc r10d, 0
    r10 = t435;

    // 0x142310421: shl r10, 0x2e
    r10 = t436;

    // 0x142310425: and r15, r12
    r15 = t437;

    // 0x142310428: or r15, r10
    r15 = t438;

    // 0x142310435: mov r10, qword ptr [rbp - 0x50]
    r10 = v10073;

    // 0x14231043c: mov rdx, r13
    rdx = v11398;

    // 0x14231044f: imul r8, rbx
    r8 = v12082;

    // 0x142310453: mov r12, qword ptr [rbp - 0x88]
    r12 = v10347;

    // 0x142310471: mov rdx, r13
    rdx = v11398;

    // 0x142310484: imul r8, rbx
    r8 = v12144;

    // 0x14231049b: mov rdx, r13
    rdx = v11398;

    // 0x1423104ae: imul r8, rbx
    r8 = v12193;

    // 0x1423104cc: mov rdx, r13
    rdx = v11398;

    // 0x1423104df: imul r8, rbx
    r8 = v12253;

    // 0x1423104fd: mov rdx, r13
    rdx = v11398;

    // 0x142310510: imul r8, rbx
    r8 = v12313;

    // 0x142310548: add rdx, qword ptr [rbp - 0x128]
    rdx = t439;

    // 0x14231054f: mov r8, r12
    r8 = v12094;

    // 0x142310552: sub r8, rdx
    r8 = t440;

    // 0x142310555: add rcx, r8
    rcx = t441;

    // 0x14231055c: mov rax, r9
    rax = v11650;

    // 0x14231055f: mov r8, r9
    r8 = v11650;

    // 0x142310562: sub r8, rdx
    r8 = t442;

    // 0x142310565: sub r8, rcx
    r8 = v12414;

    // 0x142310572: add r9, r8
    r9 = t443;

    // 0x142310575: add rcx, rdx
    rcx = v12380;

    // 0x142310578: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11381;

    // 0x142310580: add rcx, r9
    rcx = v12440;

    // 0x14231058a: mov rdx, rax
    rdx = v12410;

    // 0x14231058d: sub rdx, r15
    rdx = t444;

    // 0x142310598: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10181;

    // 0x1423105ee: mov rcx, r12
    rcx = v12094;

    // 0x1423105f1: mov r14, qword ptr [rbp - 0x118]
    r14 = v10645;

    // 0x142310622: mov rdx, rax
    rdx = v12659;

    // 0x142310628: sub rdx, r8
    rdx = v12669;

    // 0x14231063b: add rsi, r8
    rsi = v12695;

    // 0x14231063e: mov r8, rbx
    r8 = v12448;

    // 0x142310645: add rsi, r9
    rsi = v12703;

    // 0x142310683: sub rax, rcx
    rax = v12784;

    // 0x142310696: mov rbx, r14
    rbx = v12610;

    // 0x142310699: add r9, rcx
    r9 = v12810;

    // 0x1423106a0: mov rsi, r8
    rsi = v12711;

    // 0x1423106a3: add r9, rdx
    r9 = v12820;

    // 0x1423106ad: mov r9, qword ptr [rbp - 0x28]
    r9 = v10244;

    // 0x1423106d1: mov rax, r8
    rax = v12882;

    // 0x1423106e8: sub rcx, rax
    rcx = v12905;

    // 0x14231071c: mov r13, rsi
    r13 = v12832;

    // 0x142310739: sub r8, rax
    r8 = v12882;

    // 0x14231073f: add r14, rax
    r14 = v13019;

    // 0x142310742: sub r8, rdx
    r8 = v13011;

    // 0x142310745: add r14, rdx
    r14 = v13027;

    // 0x14231074c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10671;

    // 0x142310753: mov rcx, rsi
    rcx = v13055;

    // 0x142310764: mov rax, rcx
    rax = v13059;

    // 0x14231076a: mov r9, rax
    r9 = v13070;

    // 0x14231076d: add r14, r8
    r14 = v13043;

    // 0x1423107a8: add rax, r9
    rax = v13075;

    // 0x1423107b8: mov r14, rax
    r14 = v13133;

    // 0x1423107be: add r14, r14
    r14 = v13153;

    // 0x1423107c1: lea r10, [rax + r8]
    r10 = v13149;

    // 0x1423107c5: mov r9, r10
    r9 = v13168;

    // 0x1423107c8: sub r10, r14
    r10 = v13168;

    // 0x1423107cb: mov r14, rax
    r14 = v13133;

    // 0x142310814: mov rax, rdx
    rax = v13296;

    // 0x142310842: add rax, rdx
    rax = v13344;

    // 0x142310856: mov r10, qword ptr [rbp - 0x58]
    r10 = v10632;

    // 0x14231085a: mov rdx, r10
    rdx = v13377;

    // 0x142310864: mov rcx, rdx
    rcx = v13388;

    // 0x14231086b: mov r8, rdx
    r8 = v13388;

    // 0x142310878: mov r12, r8
    r12 = v13417;

    // 0x142310885: mov r9, r10
    r9 = v13377;

    // 0x14231088f: mov rcx, r9
    rcx = v13437;

    // 0x142310896: mov rdx, r9
    rdx = v13437;

    // 0x1423108b5: mov r8, r10
    r8 = v13377;

    // 0x1423108bf: mov rcx, r8
    rcx = v13492;

    // 0x1423108c6: mov r14, r8
    r14 = v13492;

    // 0x1423108f1: mov r8, r10
    r8 = v13377;

    // 0x1423108fb: mov rcx, r8
    rcx = v13559;

    // 0x142310902: mov r14, r8
    r14 = v13559;

    // 0x142310940: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11920;

    // 0x142310944: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11948;

    // 0x142310948: mov esi, dword ptr [rsi + rcx]
    rsi = t445;

    // 0x142310959: mov r14, r10
    r14 = v13377;

    // 0x142310963: mov rcx, r14
    rcx = v13677;

    // 0x14231096a: mov r12, r14
    r12 = v13677;

    // 0x142310974: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12483;

    // 0x14231099f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12104;

    // 0x1423109a3: mov rcx, qword ptr [rcx + rsi]
    rcx = v11470;

    // 0x1423109b8: mov rcx, qword ptr [rcx + r11]
    rcx = v11470;

    // 0x1423109bf: mov r9, rdx
    r9 = v13771;

    // 0x1423109cc: mov rdi, rcx
    rdi = v13769;

    // 0x1423109cf: mov r10, rcx
    r10 = v13769;

    // 0x1423109d9: mov rcx, rdi
    rcx = v13788;

    // 0x1423109e0: mov rdx, rdi
    rdx = v13788;

    // 0x142310a05: mov rdi, r10
    rdi = v13779;

    // 0x142310a08: mov r11, r10
    r11 = v13779;

    // 0x142310a12: mov rcx, rdi
    rcx = v13859;

    // 0x142310a19: mov r8, rdi
    r8 = v13859;

    // 0x142310a2e: mov r12, qword ptr [rbp - 0x50]
    r12 = v10073;

    // 0x142310a35: mov r10, qword ptr [rbp - 0x48]
    r10 = v11075;

    // 0x142310a4d: sub rsi, rax
    rsi = v13927;

    // 0x142310a70: mov rbx, rcx
    rbx = v13975;

    // 0x142310a81: mov r8, r11
    r8 = v13850;

    // 0x142310a8b: mov rcx, r8
    rcx = v14001;

    // 0x142310a92: mov r9, r8
    r9 = v14001;

    // 0x142310acc: mov r8, r11
    r8 = v13850;

    // 0x142310add: mov rcx, r8
    rcx = v14096;

    // 0x142310ae4: mov r9, r8
    r9 = v14096;

    // 0x142310b2a: mov r8, r11
    r8 = v13850;

    // 0x142310b34: mov rcx, r8
    rcx = v14206;

    // 0x142310b3b: mov r9, r8
    r9 = v14206;

    // 0x142310b56: add rsi, rax
    rsi = v13899;

    // 0x142310b59: mov rax, r9
    rax = v14246;

    // 0x142310b5c: sub rax, rsi
    rax = v14272;

    // 0x142310b72: mov r9, rax
    r9 = v14294;

    // 0x142310b83: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10671;

    // 0x142310b8a: mov rdi, r8
    rdi = v14316;

    // 0x142310b8d: xor rdi, rdx
    rdi = v14314;

    // 0x142310b94: mov rcx, rdi
    rcx = v14327;

    // 0x142310b9b: mov rax, rdi
    rax = v14327;

    // 0x142310ba9: add r15, rsi
    r15 = v14264;

    // 0x142310bbd: mov rsi, r8
    rsi = v14316;

    // 0x142310bc0: xor rsi, rdx
    rsi = v14379;

    // 0x142310bc7: mov rcx, rsi
    rcx = v14390;

    // 0x142310bce: mov rdi, rsi
    rdi = v14390;

    // 0x142310be2: mov r11, r13
    r11 = v12979;

    // 0x142310bf2: sub rdx, r15
    rdx = v14441;

    // 0x142310c00: mov r10, rdx
    r10 = v14464;

    // 0x142310c21: mov rsi, r8
    rsi = v14316;

    // 0x142310c24: xor rsi, rdx
    rsi = v14491;

    // 0x142310c2b: mov rcx, rsi
    rcx = v14502;

    // 0x142310c32: mov rdi, rsi
    rdi = v14502;

    // 0x142310c61: mov rsi, r8
    rsi = v14316;

    // 0x142310c64: xor rsi, rdx
    rsi = v14563;

    // 0x142310c6b: mov rcx, rsi
    rcx = v14574;

    // 0x142310c72: mov rdi, rsi
    rdi = v14574;

    // 0x142310ca5: mov rsi, r8
    rsi = v14316;

    // 0x142310ca8: xor rsi, rdx
    rsi = v14637;

    // 0x142310caf: mov rcx, rsi
    rcx = v14648;

    // 0x142310cb6: mov rdi, rsi
    rdi = v14648;

    // 0x142310cd1: mov rax, rdi
    rax = v14688;

    // 0x142310cd4: sub rax, r15
    rax = v14706;

    // 0x142310cd7: mov rdi, r10
    rdi = v14468;

    // 0x142310ce1: sub rax, r10
    rax = v14708;

    // 0x142310cee: mov r8, qword ptr [rbp - 0x110]
    r8 = v10749;

    // 0x142310cf5: mov rsi, r8
    rsi = v14739;

    // 0x142310cff: mov rcx, rsi
    rcx = v14750;

    // 0x142310d06: mov r13, rsi
    r13 = v14750;

    // 0x142310d2e: mov rdx, r8
    rdx = v14739;

    // 0x142310d31: mov rbx, r8
    rbx = v14739;

    // 0x142310d3b: mov rcx, rdx
    rcx = v14813;

    // 0x142310d42: mov r10, rdx
    r10 = v14813;

    // 0x142310d70: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12998;

    // 0x142310d7e: add rsi, r15
    rsi = v14360;

    // 0x142310d8b: sub r9, rsi
    r9 = v14914;

    // 0x142310dbb: mov r10, rbx
    r10 = v14804;

    // 0x142310dc5: mov rcx, r10
    rcx = v14975;

    // 0x142310dcc: mov r11, r10
    r11 = v14975;

    // 0x142310df2: mov rax, rcx
    rax = v15039;

    // 0x142310e03: mov r10, rbx
    r10 = v14804;

    // 0x142310e06: mov r12, rbx
    r12 = v14804;

    // 0x142310e10: mov rcx, r10
    rcx = v15067;

    // 0x142310e17: mov r11, r10
    r11 = v15067;

    // 0x142310e4b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12213;

    // 0x142310e52: mov rax, qword ptr [rcx + r8]
    rax = v11470;

    // 0x142310e67: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12273;

    // 0x142310e6e: mov rax, qword ptr [rcx + r8]
    rax = v11470;

    // 0x142310e83: mov r8, qword ptr [rbp - 0xa8]
    r8 = v12333;

    // 0x142310e8a: mov rax, qword ptr [rcx + r8]
    rax = v11470;

    // 0x142310e9f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12454;

    // 0x142310ec4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12533;

    // 0x142310ec8: mov r10, qword ptr [rbp - 0x30]
    r10 = v12508;

    // 0x142310ed1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12956;

    // 0x142310ed5: mov r10, qword ptr [rbp - 0x28]
    r10 = v12931;

    // 0x142310eea: mov rax, r12
    rax = v15058;

    // 0x142310ef4: mov rcx, rax
    rcx = v15272;

    // 0x142310efb: mov r12, rax
    r12 = v15272;

    // 0x142310f0f: mov r10, qword ptr [rbp - 0x98]
    r10 = v12717;

    // 0x142310f2b: sub r12, r15
    r12 = v15318;

    // 0x142310f2e: sub r12, qword ptr [rbp - 0x90]
    r12 = v15336;

    // 0x142310f35: sub r12, r14
    r12 = v15344;

    // 0x142310f38: sub r12, r9
    r12 = v15352;

    // 0x142310f48: add rsi, qword ptr [rbp - 0x140]
    rsi = v10593;

    // 0x142310f4f: add rsi, r9
    rsi = v15378;

    // 0x142310f68: mov r10, rax
    r10 = v15406;

    // 0x142310f72: add rcx, rdi
    rcx = v15396;

    // 0x142310f79: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10073;

    // 0x142310f85: mov rdx, r8
    rdx = v15305;

    // 0x142310f95: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10606;

    // 0x142310f9c: imul rax, rsi
    rax = t446;

    // 0x142310fa0: sub rax, rdx
    rax = v15481;

    // 0x142310fa3: mov r9, qword ptr [rbp - 0x60]
    r9 = v14294;

    // 0x142310fa7: mov rcx, r9
    rcx = v15493;

    // 0x142310faa: mov r11, qword ptr [rbp - 0x160]
    r11 = v13909;

    // 0x142310fb1: or rcx, r11
    rcx = v15497;

    // 0x142310fb8: mov r14, rcx
    r14 = v15499;

    // 0x142310fbf: add rax, rdx
    rax = v15470;

    // 0x142310fd6: mov r15, rdi
    r15 = v15449;

    // 0x142310fd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10347;

    // 0x142310fe0: sub rcx, rax
    rcx = v15553;

    // 0x142310ff3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14451;

    // 0x142310ffb: mov rcx, rsi
    rcx = v15479;

    // 0x142310ffe: sub rcx, rax
    rcx = v15587;

    // 0x142311001: sub rcx, r12
    rcx = v15589;

    // 0x142311004: add r12, rax
    r12 = v15523;

    // 0x142311007: mov rax, r10
    rax = v15417;

    // 0x14231100a: or rax, qword ptr [rbp - 0x68]
    rax = v14924;

    // 0x14231100e: mov r10, rax
    r10 = v15615;

    // 0x142311011: mov rsi, rax
    rsi = v15615;

    // 0x14231101b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14871;

    // 0x142311022: or r10, rdx
    r10 = v15637;

    // 0x142311029: mov r13, r10
    r13 = v15639;

    // 0x142311033: add r12, rcx
    r12 = v15646;

    // 0x142311050: xor rax, qword ptr [rbp - 0x120]
    rax = t447;

    // 0x142311057: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10619;

    // 0x14231105e: sub rcx, rax
    rcx = t448;

    // 0x142311061: mov r10, r11
    r10 = v15497;

    // 0x142311064: or r10, rdi
    r10 = v15581;

    // 0x142311067: or r10, rdx
    r10 = v15637;

    // 0x14231106a: or r10, rsi
    r10 = v15624;

    // 0x14231106d: or r10, r9
    r10 = v15493;

    // 0x14231107b: add rcx, rax
    rcx = v15690;

    // 0x142311085: mov rcx, qword ptr [rbp - 0x148]
    rcx = v15185;

    // 0x14231108c: sub rcx, rax
    rcx = t449;

    // 0x142311093: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10632;

    // 0x142311097: sub rdx, rax
    rdx = t450;

    // 0x14231109a: add rax, rcx
    rax = v15690;

    // 0x14231109d: sub rdx, rcx
    rdx = v15787;

    // 0x1423110a0: mov rcx, r13
    rcx = v15650;

    // 0x1423110a3: or rcx, rdi
    rcx = v15581;

    // 0x1423110aa: add rdx, rax
    rdx = v15795;

    // 0x1423110b1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v14166;

    // 0x1423110c4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10472;

    // 0x1423110cb: sub rdi, r8
    rdi = v15856;

    // 0x1423110e7: or rdx, rcx
    rdx = v15898;

    // 0x1423110f1: mov rax, qword ptr [rbp - 0x80]
    rax = v10812;

    // 0x1423110f5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v15168;

    // 0x1423110fc: sub rax, rcx
    rax = t451;

    // 0x1423110ff: imul rax, rdx
    rax = v15922;

    // 0x142311103: add rax, rcx
    rax = t452;

    // 0x14231110a: pshufd xmm1, xmm0, 0xee
    zmm1 = t453;

    // 0x14231110f: mov rax, rdi
    rax = v15858;

    // 0x142311112: imul rax, rdx
    rax = v15956;

    // 0x142311116: add rax, r8
    rax = v15958;

    // 0x142311120: movq rax, xmm0
    rax = t454;

    // 0x142311129: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10265;

    // 0x142311130: add r14, rax
    r14 = v15981;

    // 0x142311133: movq rax, xmm1
    rax = t455;

    // 0x14231113f: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v10286;

    // 0x142311146: adc rdx, rax
    rdx = t456;

    // 0x142311158: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13975;

    // 0x14231116d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11381;

    // 0x142311173: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12998;

    // 0x14231118e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15039;

    // 0x14231119a: mov r11, rdx
    r11 = v16019;

    // 0x1423111a9: mov rax, qword ptr [rbp - 0x1e8]
    rax = v10307;

    // 0x1423111b0: sub rax, r14
    rax = v16177;

    // 0x1423111b3: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v10328;

    // 0x1423111ba: sbb rcx, r11
    rcx = v16187;

    // 0x1423111c4: or rdx, rcx
    rdx = v16197;

    // 0x1423111c7: add r14, qword ptr [rbp - 0x108]
    r14 = v12561;

    // 0x1423111d5: add r14, rax
    r14 = v16201;

    // 0x1423111e5: mov rbx, r8
    rbx = v15305;

    // 0x1423111f0: mov r10, r8
    r10 = v15305;

    // 0x142311211: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v12834;

    // 0x14231122d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v13077;

    // 0x142311234: mov rsi, qword ptr [rbp - 0x198]
    rsi = v13356;

    // 0x142311257: or rax, rsi
    rax = v16360;

    // 0x14231128d: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v10514;

    // 0x142311294: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15430;

    // 0x14231129f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15752;

    // 0x1423112aa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15824;

    // 0x1423112b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15962;

    // 0x1423112bd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15934;

    // 0x1423112d6: seta cl
    rcx = t457;

    // 0x1423112f9: or rax, rbx
    rax = v16629;

    // 0x1423112fc: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v10658;

    // 0x142311303: sub rcx, rax
    rcx = v16643;

    // 0x142311306: mov r10, qword ptr [rbp - 0x158]
    r10 = v15730;

    // 0x142311311: add rcx, rax
    rcx = v16636;

    // 0x142311325: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10671;

    // 0x142311330: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15202;

    // 0x142311337: sub rax, r8
    rax = v16682;

    // 0x14231133a: mov r11, qword ptr [rbp - 0x28]
    r11 = v15499;

    // 0x142311342: add rax, r8
    rax = v16686;

    // 0x142311345: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v13296;

    // 0x14231134c: sub rdx, rax
    rdx = v16710;

    // 0x14231134f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14451;

    // 0x142311357: sub rcx, rax
    rcx = v16680;

    // 0x14231135a: add rax, rdx
    rax = v16722;

    // 0x14231135d: sub rcx, rdx
    rcx = v16726;

    // 0x142311360: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15639;

    // 0x14231136b: add rcx, rax
    rcx = v16734;

    // 0x142311375: mov rcx, qword ptr [rbp - 0x200]
    rcx = v10362;

    // 0x14231137c: add rcx, r8
    rcx = v16775;

    // 0x142311383: mov rax, qword ptr [rbp - 0x130]
    rax = v10161;

    // 0x14231138a: add rax, rcx
    rax = v16789;

    // 0x14231138d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15533;

    // 0x1423113a8: mov rdx, qword ptr [rbp - 0x208]
    rdx = v10383;

    // 0x1423113af: sub rdx, rax
    rdx = v16823;

    // 0x1423113b2: sub rdx, rcx
    rdx = v16825;

    // 0x1423113b5: add rcx, qword ptr [rbp - 0x38]
    rcx = v12533;

    // 0x1423113b9: add rcx, rax
    rcx = v16841;

    // 0x1423113c0: mov r13, rdi
    r13 = v16750;

    // 0x1423113c3: add rcx, rdx
    rcx = v16849;

    // 0x1423113d7: mov r15, qword ptr [rbp - 0x50]
    r15 = v10073;

    // 0x1423113de: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10684;

    // 0x1423113e5: sub rdx, rax
    rdx = t458;

    // 0x1423113f2: add rcx, rdx
    rcx = t459;

    // 0x142311406: add rdx, rcx
    rdx = v16919;

    // 0x142311410: mov r8, qword ptr [rbp - 0x218]
    r8 = v10404;

    // 0x14231142f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10224;

    // 0x142311436: add rdx, r8
    rdx = v16969;

    // 0x142311439: mov rax, rcx
    rax = v16962;

    // 0x142311450: mov rax, qword ptr [rbp - 0x230]
    rax = v10425;

    // 0x142311457: sub rax, rdx
    rax = v17003;

    // 0x14231145a: sub rax, r8
    rax = v17005;

    // 0x14231145d: add r8, qword ptr [rbp - 0x70]
    r8 = v12956;

    // 0x142311461: add r8, rdx
    r8 = v17021;

    // 0x142311468: add r8, rax
    r8 = v17029;

    // 0x14231146b: mov r14, qword ptr [rbp - 0x128]
    r14 = v10697;

    // 0x142311472: mov rax, qword ptr [rbp - 0x1a0]
    rax = v13754;

    // 0x142311479: sub r14, rax
    r14 = t460;

    // 0x14231147c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15900;

    // 0x142311483: imul r14, rdx
    r14 = v17053;

    // 0x142311487: add r14, rax
    r14 = t461;

    // 0x14231148a: mov r10, qword ptr [rbp - 0x210]
    r10 = v10710;

    // 0x142311491: mov rax, qword ptr [rbp - 0x170]
    rax = v15151;

    // 0x142311498: sub r10, rax
    r10 = t462;

    // 0x14231149b: imul r10, rdx
    r10 = v17079;

    // 0x14231149f: add r10, rax
    r10 = t463;

    // 0x1423114ac: mov rax, qword ptr [rbp - 0x220]
    rax = v10736;

    // 0x1423114c1: mov r11, rax
    r11 = v17101;

    // 0x1423114c7: add rdx, rdi
    rdx = v17103;

    // 0x1423114ca: mov rbx, qword ptr [rbp - 0x228]
    rbx = v10723;

    // 0x1423114d5: add rsi, rdx
    rsi = v17116;

    // 0x1423114d8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v15981;

    // 0x1423114dc: sub rax, rdi
    rax = t464;

    // 0x1423114df: mov r12, qword ptr [rbp - 0xc8]
    r12 = v16004;

    // 0x1423114e6: sbb rsi, r12
    rsi = t465;

    // 0x1423114f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16054;

    // 0x1423114fc: mov rdx, rax
    rdx = v17175;

    // 0x1423114ff: add rdx, rdi
    rdx = v17138;

    // 0x142311502: mov r8, rdi
    r8 = v17138;

    // 0x142311505: mov rdi, rsi
    rdi = v17171;

    // 0x142311508: adc rdi, r12
    rdi = t466;

    // 0x142311512: sub r11, r8
    r11 = t467;

    // 0x142311515: sbb rbx, r12
    rbx = t468;

    // 0x142311518: sub r11, rax
    r11 = v17212;

    // 0x14231151b: mov rax, rbx
    rax = v17220;

    // 0x14231151e: sbb rax, rsi
    rax = t469;

    // 0x142311521: mov rsi, qword ptr [rbp - 0x20]
    rsi = v16138;

    // 0x14231152d: add r11, rdx
    r11 = v17181;

    // 0x142311530: adc rax, rdi
    rax = t470;

    // 0x14231154f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10749;

    // 0x142311556: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16314;

    // 0x14231155a: sub rsi, rdi
    rsi = v17313;

    // 0x14231155d: mov r10, qword ptr [rbp - 0x28]
    r10 = v15499;

    // 0x142311561: mov rax, r10
    rax = v17325;

    // 0x142311568: sub rcx, rdi
    rcx = v17305;

    // 0x14231156b: sub rcx, rax
    rcx = v17333;

    // 0x14231157b: sub rsi, rax
    rsi = v17317;

    // 0x14231157e: add rax, rdi
    rax = v17315;

    // 0x142311581: mov r12, qword ptr [rbp - 0x18]
    r12 = v14451;

    // 0x142311589: add rax, rdx
    rax = v17377;

    // 0x14231158c: sub rsi, rdx
    rsi = v17359;

    // 0x142311593: add rsi, rax
    rsi = v17381;

    // 0x14231159d: mov r8, qword ptr [rbp - 0x140]
    r8 = v10593;

    // 0x1423115a4: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v13615;

    // 0x1423115c3: mov r14, r10
    r14 = v17325;

    // 0x1423115c6: add rdx, rax
    rdx = v17422;

    // 0x1423115c9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v14688;

    // 0x1423115e0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14871;

    // 0x1423115fb: sub rsi, rdx
    rsi = v17493;

    // 0x1423115fe: sub rsi, rax
    rsi = v17501;

    // 0x14231160e: add rax, rcx
    rax = v17424;

    // 0x142311611: add rax, rdx
    rax = v17527;

    // 0x142311621: mov r11, qword ptr [rbp - 0xc0]
    r11 = v15615;

    // 0x14231162c: add rcx, rdi
    rcx = v17545;

    // 0x142311643: mov rdx, r8
    rdx = v17420;

    // 0x142311646: mov r10, qword ptr [rbp - 0x118]
    r10 = v10645;

    // 0x142311672: sub rdx, rsi
    rdx = v17609;

    // 0x142311691: add rsi, rax
    rsi = v17580;

    // 0x1423116a1: add rax, rdi
    rax = v17671;

    // 0x1423116c1: add rcx, rax
    rcx = v17601;

    // 0x1423116d5: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v13817;

    // 0x1423116f8: add rcx, rdx
    rcx = v17745;

    // 0x1423116ff: sub rdx, rcx
    rdx = v17741;

    // 0x14231170c: add rsi, rdx
    rsi = v17767;

    // 0x142311713: sub rdx, rsi
    rdx = v17759;

    // 0x142311720: add rdi, rdx
    rdi = v17789;

    // 0x142311727: sub rdx, rdi
    rdx = v17781;

    // 0x142311734: add r8, rdx
    r8 = v17811;

    // 0x14231173b: add rax, r10
    rax = v17589;

    // 0x14231173e: add rax, rcx
    rax = v17825;

    // 0x142311741: add rax, rsi
    rax = v17833;

    // 0x142311744: add rax, rdi
    rax = v17841;

    // 0x142311747: add rax, r8
    rax = v17849;

    // 0x14231175b: mov r12, r9
    r12 = v16477;

    // 0x142311765: pop rbp
    rbp = v9144;

    // 0x1403d2d92: mov rsp, r12
    rsp = v17883;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16503;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16516;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16529;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16542;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16659;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16756;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v16863;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16927;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8915;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v17041;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9055;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17067;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17091;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t471;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17401;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17917;

    // 0x14014ff7b: mov rax, rcx
    rax = v17911;

    // 0x14014ff88: mov r10, rsi
    r10 = v18046;

    // 0x14014ff8b: imul r10, r8
    r10 = t472;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18054;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t473;

    // 0x14014ff96: mov rcx, r10
    rcx = v18054;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t474;

    // 0x14014ff9d: shr rbx, cl
    rbx = t475;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17968;

    // 0x14014ffa3: xor rbx, r10
    rbx = t476;

    // 0x14014ffa6: imul rbx, r8
    rbx = t477;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t478;

    // 0x14014ffb1: or rax, r9
    rax = v17941;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t479;

    // 0x14014ffc9: neg rcx
    rcx = t480;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t481;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t482;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t483;

    // 0x14014fff8: imul rdx, rbx
    rdx = t484;

    // 0x140150003: sub r9, rdx
    r9 = t485;

    // 0x140150006: mov rdx, rax
    rdx = v18110;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t507;
    *(uint8_t*)0x7fff001feece = t508;
    *(uint8_t*)0x7fff001feecd = t509;
    *(uint8_t*)0x7fff001feecc = t510;
    *(uint8_t*)0x7fff001feecb = t511;
    *(uint8_t*)0x7fff001feeca = t512;
    *(uint8_t*)0x7fff001feec9 = t513;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t514;
    *(uint8_t*)0x7fff001fee26 = t515;
    *(uint8_t*)0x7fff001fee25 = t516;
    *(uint8_t*)0x7fff001fee24 = t517;
    *(uint8_t*)0x7fff001fee23 = t518;
    *(uint8_t*)0x7fff001fee22 = t519;
    *(uint8_t*)0x7fff001fee21 = t520;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t549;
    *(uint8_t*)0x7fff001fef96 = t550;
    *(uint8_t*)0x7fff001fef95 = t551;
    *(uint8_t*)0x7fff001fef94 = t552;
    *(uint8_t*)0x7fff001fef93 = t553;
    *(uint8_t*)0x7fff001fef92 = t554;
    *(uint8_t*)0x7fff001fef91 = t555;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140487e21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cdd916: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cdd924: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141cdd939: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142949a79: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142949a88: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x142949ad3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa9edf7295564617b;

    // 0x142949ae6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa9edf7295564617c;

    // 0x142949aec: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x142949afc: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc24e826ae3851040;

    // 0x142949b03: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x142949b13: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc24e826ae385103f;

    // 0x142949b1a: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v2952;

    // 0x142949b36: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t570;
    *(uint8_t*)0x7fff001fee06 = t571;
    *(uint8_t*)0x7fff001fee05 = t572;
    *(uint8_t*)0x7fff001fee04 = t573;
    *(uint8_t*)0x7fff001fee03 = t574;
    *(uint8_t*)0x7fff001fee02 = t575;
    *(uint8_t*)0x7fff001fee01 = t576;
    *(uint64_t*)0x7fff001fee00 = v2994;

    // 0x142949b48: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t577;
    *(uint8_t*)0x7fff001fedd6 = t578;
    *(uint8_t*)0x7fff001fedd5 = t579;
    *(uint8_t*)0x7fff001fedd4 = t580;
    *(uint8_t*)0x7fff001fedd3 = t581;
    *(uint8_t*)0x7fff001fedd2 = t582;
    *(uint8_t*)0x7fff001fedd1 = t583;
    *(uint64_t*)0x7fff001fedd0 = v3009;

    // 0x142949b51: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v3022;

    // 0x142949b6d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3039;

    // 0x142949b7c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t584;
    *(uint8_t*)0x7fff001fedb6 = t585;
    *(uint8_t*)0x7fff001fedb5 = t586;
    *(uint8_t*)0x7fff001fedb4 = t587;
    *(uint8_t*)0x7fff001fedb3 = t588;
    *(uint8_t*)0x7fff001fedb2 = t589;
    *(uint8_t*)0x7fff001fedb1 = t590;
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x142949b88: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x142949b94: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t591;
    *(uint8_t*)0x7fff001fed4e = t592;
    *(uint8_t*)0x7fff001fed4d = t593;
    *(uint8_t*)0x7fff001fed4c = t594;
    *(uint8_t*)0x7fff001fed4b = t595;
    *(uint8_t*)0x7fff001fed4a = t596;
    *(uint8_t*)0x7fff001fed49 = t597;
    *(uint64_t*)0x7fff001fed48 = v3078;

    // 0x142949ba3: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t598;
    *(uint8_t*)0x7fff001fed06 = t599;
    *(uint8_t*)0x7fff001fed05 = t600;
    *(uint8_t*)0x7fff001fed04 = t601;
    *(uint8_t*)0x7fff001fed03 = t602;
    *(uint8_t*)0x7fff001fed02 = t603;
    *(uint8_t*)0x7fff001fed01 = t604;
    *(uint64_t*)0x7fff001fed00 = v3091;

    // 0x142949bb2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t605;
    *(uint8_t*)0x7fff001fee26 = t606;
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee24 = t608;
    *(uint8_t*)0x7fff001fee23 = t609;
    *(uint8_t*)0x7fff001fee22 = t610;
    *(uint8_t*)0x7fff001fee21 = t611;
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x142949bbe: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t612;
    *(uint8_t*)0x7fff001fed1e = t613;
    *(uint8_t*)0x7fff001fed1d = t614;
    *(uint8_t*)0x7fff001fed1c = t615;
    *(uint8_t*)0x7fff001fed1b = t616;
    *(uint8_t*)0x7fff001fed1a = t617;
    *(uint8_t*)0x7fff001fed19 = t618;
    *(uint64_t*)0x7fff001fed18 = v3117;

    // 0x142949bd5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t619;
    *(uint8_t*)0x7fff001fecf6 = t620;
    *(uint8_t*)0x7fff001fecf5 = t621;
    *(uint8_t*)0x7fff001fecf4 = t622;
    *(uint8_t*)0x7fff001fecf3 = t623;
    *(uint8_t*)0x7fff001fecf2 = t624;
    *(uint8_t*)0x7fff001fecf1 = t625;
    *(uint64_t*)0x7fff001fecf0 = v3132;

    // 0x142949be4: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v3145;

    // 0x142949bf5: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001fece7 = t598;
    *(uint8_t*)0x7fff001fece6 = t599;
    *(uint8_t*)0x7fff001fece5 = t600;
    *(uint8_t*)0x7fff001fece4 = t601;
    *(uint8_t*)0x7fff001fece3 = t602;
    *(uint8_t*)0x7fff001fece2 = t603;
    *(uint8_t*)0x7fff001fece1 = t604;
    *(uint64_t*)0x7fff001fece0 = v3091;

    // 0x142949c2d: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fece7 = t626;
    *(uint8_t*)0x7fff001fece6 = t627;
    *(uint8_t*)0x7fff001fece5 = t628;
    *(uint8_t*)0x7fff001fece4 = t629;
    *(uint8_t*)0x7fff001fece3 = t630;
    *(uint8_t*)0x7fff001fece2 = t631;
    *(uint8_t*)0x7fff001fece1 = t632;
    *(uint64_t*)0x7fff001fece0 = v3035;

    // 0x142949c65: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t591;
    *(uint8_t*)0x7fff001fece6 = t592;
    *(uint8_t*)0x7fff001fece5 = t593;
    *(uint8_t*)0x7fff001fece4 = t594;
    *(uint8_t*)0x7fff001fece3 = t595;
    *(uint8_t*)0x7fff001fece2 = t596;
    *(uint8_t*)0x7fff001fece1 = t597;
    *(uint64_t*)0x7fff001fece0 = v3078;

    // 0x142949c9d: mov qword ptr [r8 + rax], r11
    *(uint64_t*)0x7fff001fece0 = v3022;

    // 0x142949cd5: mov qword ptr [r8 + rax], r15
    *(uint8_t*)0x7fff001fece7 = t633;
    *(uint8_t*)0x7fff001fece6 = t634;
    *(uint8_t*)0x7fff001fece5 = t635;
    *(uint8_t*)0x7fff001fece4 = t636;
    *(uint8_t*)0x7fff001fece3 = t637;
    *(uint8_t*)0x7fff001fece2 = t638;
    *(uint8_t*)0x7fff001fece1 = t639;
    *(uint64_t*)0x7fff001fece0 = v3037;

    // 0x142949d13: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fece7 = t640;
    *(uint8_t*)0x7fff001fece6 = t641;
    *(uint8_t*)0x7fff001fece5 = t642;
    *(uint8_t*)0x7fff001fece4 = t643;
    *(uint8_t*)0x7fff001fece3 = t644;
    *(uint8_t*)0x7fff001fece2 = t645;
    *(uint8_t*)0x7fff001fece1 = t646;
    *(uint64_t*)0x7fff001fece0 = v3130;

    // 0x142949d4f: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t647;
    *(uint8_t*)0x7fff001fece6 = t648;
    *(uint8_t*)0x7fff001fece5 = t649;
    *(uint8_t*)0x7fff001fece4 = t650;
    *(uint8_t*)0x7fff001fece3 = t651;
    *(uint8_t*)0x7fff001fece2 = t652;
    *(uint8_t*)0x7fff001fece1 = t653;
    *(uint64_t*)0x7fff001fece0 = v3536;

    // 0x142949d87: mov qword ptr [rdi + rax], r13
    *(uint8_t*)0x7fff001fece7 = t612;
    *(uint8_t*)0x7fff001fece6 = t613;
    *(uint8_t*)0x7fff001fece5 = t614;
    *(uint8_t*)0x7fff001fece4 = t615;
    *(uint8_t*)0x7fff001fece3 = t616;
    *(uint8_t*)0x7fff001fece2 = t617;
    *(uint8_t*)0x7fff001fece1 = t618;
    *(uint64_t*)0x7fff001fece0 = v3117;

    // 0x142949dbf: movups xmmword ptr [rdi + rax], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x142949df7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3711;

    // 0x142949e01: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3730;

    // 0x142949e08: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x142949e23: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fece0 = v3692;

    // 0x142949e27: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3774;

    // 0x142949e70: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fece0 = v3774;

    // 0x142949f12: mov qword ptr [rax + rsi], rdx
    *(uint64_t*)0x7fff001ff008 = v4024;

    // 0x142949f20: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x142949f31: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t654;
    *(uint8_t*)0x7fff001fedce = t655;
    *(uint8_t*)0x7fff001fedcd = t656;
    *(uint8_t*)0x7fff001fedcc = t657;
    *(uint8_t*)0x7fff001fedcb = t658;
    *(uint8_t*)0x7fff001fedca = t659;
    *(uint8_t*)0x7fff001fedc9 = t660;
    *(uint64_t*)0x7fff001fedc8 = v3472;

    // 0x142949f3c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t661;
    *(uint8_t*)0x7fff001fedae = t662;
    *(uint8_t*)0x7fff001fedad = t663;
    *(uint8_t*)0x7fff001fedac = t664;
    *(uint8_t*)0x7fff001fedab = t665;
    *(uint8_t*)0x7fff001fedaa = t666;
    *(uint8_t*)0x7fff001feda9 = t667;
    *(uint64_t*)0x7fff001feda8 = v4078;

    // 0x142949f4d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x53bad505302ca898;

    // 0x142949f67: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t668;
    *(uint8_t*)0x7fff001fee26 = t669;
    *(uint8_t*)0x7fff001fee25 = t670;
    *(uint8_t*)0x7fff001fee24 = t671;
    *(uint8_t*)0x7fff001fee23 = t672;
    *(uint8_t*)0x7fff001fee22 = t673;
    *(uint8_t*)0x7fff001fee21 = t674;
    *(uint64_t*)0x7fff001fee20 = v4117;

    // 0x142949f8e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t679;
    *(uint8_t*)0x7fff001fedfa = t680;
    *(uint8_t*)0x7fff001fedf9 = t681;
    *(uint64_t*)0x7fff001fedf8 = v4177;

    // 0x142949f9b: mov eax, edi
    *(bytes<0>*)<sym> = t682;

    // 0x142949f9d: and eax, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x142949faf: lea ecx, [rsi + r10]
    *(bytes<0>*)<sym> = t684;

    // 0x142949fb5: and edx, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x142949fbd: add ecx, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x142949fbf: and ecx, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x142949fcc: mov r13d, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x142949fcf: and r13d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x142949fdc: cmp eax, edx
    *(bytes<0>*)<sym> = t690;

    // 0x142949fe2: add edi, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x142949fe5: lea eax, [rdi + r8]
    *(bytes<0>*)<sym> = t692;

    // 0x142949fec: and r10d, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x142949fef: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x142949ff9: cmp ecx, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x142949fff: add eax, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x14294a012: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t696;
    *(uint8_t*)0x7fff001fedbe = t697;
    *(uint8_t*)0x7fff001fedbd = t698;
    *(uint8_t*)0x7fff001fedbc = t699;
    *(uint8_t*)0x7fff001fedbb = t700;
    *(uint8_t*)0x7fff001fedba = t701;
    *(uint8_t*)0x7fff001fedb9 = t702;
    *(uint64_t*)0x7fff001fedb8 = v4251;

    // 0x14294a021: add r14d, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x14294a026: cmp r13d, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x14294a02f: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t705;

    // 0x14294a039: and r13d, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x14294a03c: or r13d, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x14294a041: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t708;

    // 0x14294a049: and ebx, r12d
    *(bytes<0>*)<sym> = t709;

    // 0x14294a04c: add ebx, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x14294a04f: add ebx, r13d
    *(bytes<0>*)<sym> = t711;

    // 0x14294a069: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t712;
    *(uint8_t*)0x7fff001fed7e = t713;
    *(uint8_t*)0x7fff001fed7d = t714;
    *(uint8_t*)0x7fff001fed7c = t715;
    *(uint8_t*)0x7fff001fed7b = t716;
    *(uint8_t*)0x7fff001fed7a = t717;
    *(uint8_t*)0x7fff001fed79 = t718;
    *(uint64_t*)0x7fff001fed78 = v4519;

    // 0x14294a070: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t719;

    // 0x14294a074: add ecx, 0x2e8
    *(bytes<0>*)<sym> = t720;

    // 0x14294a08b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t721;
    *(uint8_t*)0x7fff001fed86 = t722;
    *(uint8_t*)0x7fff001fed85 = t723;
    *(uint8_t*)0x7fff001fed84 = t724;
    *(uint8_t*)0x7fff001fed83 = t725;
    *(uint8_t*)0x7fff001fed82 = t726;
    *(uint8_t*)0x7fff001fed81 = t727;
    *(uint64_t*)0x7fff001fed80 = v4563;

    // 0x14294a09a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t728;
    *(uint8_t*)0x7fff001fee26 = t729;
    *(uint8_t*)0x7fff001fee25 = t730;
    *(uint8_t*)0x7fff001fee24 = t731;
    *(uint8_t*)0x7fff001fee23 = t732;
    *(uint8_t*)0x7fff001fee22 = t733;
    *(uint8_t*)0x7fff001fee21 = t734;
    *(uint64_t*)0x7fff001fee20 = v4580;

    // 0x14294a0a3: and ecx, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x14294a0a5: cmp ecx, edx
    *(bytes<0>*)<sym> = t736;

    // 0x14294a0a7: adc edi, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x14294a0b3: and eax, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x14294a0b5: cmp eax, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x14294a0b8: adc r13d, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x14294a0c5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t741;
    *(uint8_t*)0x7fff001fed6e = t742;
    *(uint8_t*)0x7fff001fed6d = t743;
    *(uint8_t*)0x7fff001fed6c = t744;
    *(uint8_t*)0x7fff001fed6b = t745;
    *(uint8_t*)0x7fff001fed6a = t746;
    *(uint8_t*)0x7fff001fed69 = t747;
    *(uint64_t*)0x7fff001fed68 = v4677;

    // 0x14294a0d6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t748;
    *(uint8_t*)0x7fff001fed76 = t749;
    *(uint8_t*)0x7fff001fed75 = t750;
    *(uint8_t*)0x7fff001fed74 = t751;
    *(uint8_t*)0x7fff001fed73 = t752;
    *(uint8_t*)0x7fff001fed72 = t753;
    *(uint8_t*)0x7fff001fed71 = t754;
    *(uint64_t*)0x7fff001fed70 = v4705;

    // 0x14294a1ba: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4962;

    // 0x14294a212: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1c249bda233295cb;

    // 0x14294a222: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5080;

    // 0x14294a322: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5373;

    // 0x14294a348: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5416;

    // 0x14294a37b: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t755;
    *(uint8_t*)0x7fff001fed5e = t756;
    *(uint8_t*)0x7fff001fed5d = t757;
    *(uint8_t*)0x7fff001fed5c = t758;
    *(uint8_t*)0x7fff001fed5b = t759;
    *(uint8_t*)0x7fff001fed5a = t760;
    *(uint8_t*)0x7fff001fed59 = t761;
    *(uint64_t*)0x7fff001fed58 = v5487;

    // 0x14294a38b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5505;

    // 0x14294a3a0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5544;

    // 0x14294a3cb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5592;

    // 0x14294a3fc: lea ebx, [rax + rsi]
    *(bytes<0>*)<sym> = t762;

    // 0x14294a3ff: and ebx, edx
    *(bytes<0>*)<sym> = t763;

    // 0x14294a407: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5619;

    // 0x14294a426: cmp ecx, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x14294a42b: add r12d, edx
    *(bytes<0>*)<sym> = t765;

    // 0x14294a446: add eax, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x14294a449: and ecx, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x14294a44f: cmp esi, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x14294a46a: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t767;

    // 0x14294a474: and ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x14294a476: or ecx, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x14294a479: add ecx, eax
    *(bytes<0>*)<sym> = t771;

    // 0x14294a58a: cmp r11, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x14294a5bf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6190;

    // 0x14294a5cd: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t773;
    *(uint8_t*)0x7fff001fee0e = t774;
    *(uint8_t*)0x7fff001fee0d = t775;
    *(uint8_t*)0x7fff001fee0c = t776;
    *(uint8_t*)0x7fff001fee0b = t777;
    *(uint8_t*)0x7fff001fee0a = t778;
    *(uint8_t*)0x7fff001fee09 = t779;
    *(uint64_t*)0x7fff001fee08 = v6219;

    // 0x14294a5d7: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5609;

    // 0x14294a6fa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6563;

    // 0x14294a70c: mov dword ptr [r10 + r15], ecx
    *(uint32_t*)0x7fff001fece0 = 0x1c;

    // 0x14294a72a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t780;

    // 0x14294a7b8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6806;

    // 0x14294a7dc: lea ecx, [rsi + 4]
    *(bytes<0>*)<sym> = t781;

    // 0x14294a7df: and ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t782;

    // 0x14294a7f1: cmp ecx, 4
    *(bytes<0>*)<sym> = t783;

    // 0x14294a7f8: add edx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x14294a80e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t785;

    // 0x14294a818: and r10d, esi
    *(bytes<0>*)<sym> = t786;

    // 0x14294a81b: add r10d, r9d
    *(bytes<0>*)<sym> = t787;

    // 0x14294a8e6: mov r8d, ecx
    *(bytes<0>*)<sym> = t788;

    // 0x14294a8ee: and r8d, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x14294a8f1: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t790;

    // 0x14294a8f4: and edx, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x14294a904: mov r15d, r14d
    *(bytes<0>*)<sym> = t792;

    // 0x14294a907: and r15d, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x14294a90d: cmp r8d, edx
    *(bytes<0>*)<sym> = t794;

    // 0x14294a914: add r9d, r10d
    *(bytes<0>*)<sym> = t795;

    // 0x14294a917: add r14d, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x14294a91a: and ebx, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x14294a92c: add ecx, esi
    *(bytes<0>*)<sym> = t798;

    // 0x14294a930: cmp r15d, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x14294a93a: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t800;

    // 0x14294a945: and r8d, r10d
    *(bytes<0>*)<sym> = t801;

    // 0x14294a948: or r8d, esi
    *(bytes<0>*)<sym> = t802;

    // 0x14294a94b: add r8d, ecx
    *(bytes<0>*)<sym> = t803;

    // 0x14294a99d: mov esi, r14d
    *(bytes<0>*)<sym> = t804;

    // 0x14294a9a0: and esi, edx
    *(bytes<0>*)<sym> = t805;

    // 0x14294a9a2: lea ecx, [r14 + 0x160]
    *(bytes<0>*)<sym> = t806;

    // 0x14294a9a9: and ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x14294a9b2: mov r9d, r8d
    *(bytes<0>*)<sym> = t808;

    // 0x14294a9b5: and r9d, edx
    *(bytes<0>*)<sym> = t809;

    // 0x14294a9b8: cmp ecx, esi
    *(bytes<0>*)<sym> = t810;

    // 0x14294a9ba: adc r8d, 0
    *(bytes<0>*)<sym> = t811;

    // 0x14294a9be: and edx, r8d
    *(bytes<0>*)<sym> = t812;

    // 0x14294a9cf: cmp edx, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x14294a9dd: mov qword ptr [r15], rax
    *(uint64_t*)0x7fff001fee40 = v7582;

    // 0x14294a9e4: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t814;
    *(uint8_t*)0x7fff001fee4e = t815;
    *(uint8_t*)0x7fff001fee4d = t816;
    *(uint8_t*)0x7fff001fee4c = t817;
    *(uint8_t*)0x7fff001fee4b = t818;
    *(uint8_t*)0x7fff001fee4a = t819;
    *(uint8_t*)0x7fff001fee49 = t820;
    *(uint64_t*)0x7fff001fee48 = v7470;

    // 0x14294a9f5: movzx ecx, sil
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x14294aa6f: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t823;
    *(uint8_t*)0x7fff001fee76 = t824;
    *(uint8_t*)0x7fff001fee75 = t825;
    *(uint8_t*)0x7fff001fee74 = t826;
    *(uint8_t*)0x7fff001fee73 = t827;
    *(uint8_t*)0x7fff001fee72 = t828;
    *(uint8_t*)0x7fff001fee71 = t829;
    *(uint64_t*)0x7fff001fee70 = v7785;

    // 0x14294aac0: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t830;
    *(uint8_t*)0x7fff001feece = t831;
    *(uint8_t*)0x7fff001feecd = t832;
    *(uint8_t*)0x7fff001feecc = t833;
    *(uint8_t*)0x7fff001feecb = t834;
    *(uint8_t*)0x7fff001feeca = t835;
    *(uint8_t*)0x7fff001feec9 = t836;
    *(uint64_t*)0x7fff001feec8 = v7886;

    // 0x14294aade: mov qword ptr [r15 + 0xe8], rdi
    *(uint64_t*)0x7fff001fef28 = v7928;

    // 0x14294ab3d: mov qword ptr [r15 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8048;

    // 0x14294ab70: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t837;
    *(uint8_t*)0x7fff001fef46 = t838;
    *(uint8_t*)0x7fff001fef45 = t839;
    *(uint8_t*)0x7fff001fef44 = t840;
    *(uint8_t*)0x7fff001fef43 = t841;
    *(uint8_t*)0x7fff001fef42 = t842;
    *(uint8_t*)0x7fff001fef41 = t843;
    *(uint64_t*)0x7fff001fef40 = v8120;

    // 0x14294ab8c: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t844;
    *(uint8_t*)0x7fff001fef96 = t845;
    *(uint8_t*)0x7fff001fef95 = t846;
    *(uint8_t*)0x7fff001fef94 = t847;
    *(uint8_t*)0x7fff001fef93 = t848;
    *(uint8_t*)0x7fff001fef92 = t849;
    *(uint8_t*)0x7fff001fef91 = t850;
    *(uint64_t*)0x7fff001fef90 = v8155;

    // 0x14294abf2: mov qword ptr [r15 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t851;
    *(uint8_t*)0x7fff001fef9e = t852;
    *(uint8_t*)0x7fff001fef9d = t853;
    *(uint8_t*)0x7fff001fef9c = t854;
    *(uint8_t*)0x7fff001fef9b = t855;
    *(uint8_t*)0x7fff001fef9a = t856;
    *(uint8_t*)0x7fff001fef99 = t857;
    *(uint64_t*)0x7fff001fef98 = v8293;

    // 0x14294ac7b: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8474;

    // 0x14294acfd: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8621;

    // 0x14294ad22: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8642;

    // 0x1401f48d8: push r15
    *(uint8_t*)0x7fff001feff7 = t858;
    *(uint8_t*)0x7fff001feff6 = t859;
    *(uint8_t*)0x7fff001feff5 = t860;
    *(uint8_t*)0x7fff001feff4 = t861;
    *(uint8_t*)0x7fff001feff3 = t862;
    *(uint8_t*)0x7fff001feff2 = t863;
    *(uint8_t*)0x7fff001feff1 = t864;
    *(uint64_t*)0x7fff001feff0 = v8913;

    // 0x1401f48da: push r14
    *(uint8_t*)0x7fff001fefef = t865;
    *(uint8_t*)0x7fff001fefee = t866;
    *(uint8_t*)0x7fff001fefed = t867;
    *(uint8_t*)0x7fff001fefec = t868;
    *(uint8_t*)0x7fff001fefeb = t869;
    *(uint8_t*)0x7fff001fefea = t870;
    *(uint8_t*)0x7fff001fefe9 = t871;
    *(uint64_t*)0x7fff001fefe8 = v8889;

    // 0x1401f48dc: push r12
    *(uint64_t*)0x7fff001fefe0 = v8887;

    // 0x1401f48de: push rsi
    *(uint8_t*)0x7fff001fefdf = t872;
    *(uint8_t*)0x7fff001fefde = t873;
    *(uint8_t*)0x7fff001fefdd = t874;
    *(uint8_t*)0x7fff001fefdc = t875;
    *(uint8_t*)0x7fff001fefdb = t876;
    *(uint8_t*)0x7fff001fefda = t877;
    *(uint8_t*)0x7fff001fefd9 = t878;
    *(uint64_t*)0x7fff001fefd8 = v8897;

    // 0x1401f48df: push rdi
    *(uint8_t*)0x7fff001fefd7 = t879;
    *(uint8_t*)0x7fff001fefd6 = t880;
    *(uint8_t*)0x7fff001fefd5 = t881;
    *(uint8_t*)0x7fff001fefd4 = t882;
    *(uint8_t*)0x7fff001fefd3 = t883;
    *(uint8_t*)0x7fff001fefd2 = t884;
    *(uint8_t*)0x7fff001fefd1 = t885;
    *(uint64_t*)0x7fff001fefd0 = v8929;

    // 0x1401f48e0: push rbp
    *(uint8_t*)0x7fff001fefcf = t886;
    *(uint8_t*)0x7fff001fefce = t887;
    *(uint8_t*)0x7fff001fefcd = t888;
    *(uint8_t*)0x7fff001fefcc = t889;
    *(uint8_t*)0x7fff001fefcb = t890;
    *(uint8_t*)0x7fff001fefca = t891;
    *(uint8_t*)0x7fff001fefc9 = t892;
    *(uint64_t*)0x7fff001fefc8 = v8919;

    // 0x1401f48e1: push rbx
    *(uint8_t*)0x7fff001fefc7 = t893;
    *(uint8_t*)0x7fff001fefc6 = t894;
    *(uint8_t*)0x7fff001fefc5 = t895;
    *(uint8_t*)0x7fff001fefc4 = t896;
    *(uint8_t*)0x7fff001fefc3 = t897;
    *(uint8_t*)0x7fff001fefc2 = t898;
    *(uint8_t*)0x7fff001fefc1 = t899;
    *(uint64_t*)0x7fff001fefc0 = v8927;

    // 0x1401f4933: cmp rdx, rcx
    *(bytes<0>*)<sym> = t900;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t901;
    *(uint8_t*)0x7fff001fee4e = t902;
    *(uint8_t*)0x7fff001fee4d = t903;
    *(uint8_t*)0x7fff001fee4c = t904;
    *(uint8_t*)0x7fff001fee4b = t905;
    *(uint8_t*)0x7fff001fee4a = t906;
    *(uint8_t*)0x7fff001fee49 = t907;
    *(uint64_t*)0x7fff001fee48 = v9110;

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
    *(uint8_t*)0x7fff001fee77 = t908;
    *(uint8_t*)0x7fff001fee76 = t909;
    *(uint8_t*)0x7fff001fee75 = t910;
    *(uint8_t*)0x7fff001fee74 = t911;
    *(uint8_t*)0x7fff001fee73 = t912;
    *(uint8_t*)0x7fff001fee72 = t913;
    *(uint8_t*)0x7fff001fee71 = t914;
    *(uint64_t*)0x7fff001fee70 = v9049;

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
    *(uint64_t*)0x7fff001fee88 = v9153;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t915;
    *(uint8_t*)0x7fff001fee96 = t916;
    *(uint8_t*)0x7fff001fee95 = t917;
    *(uint8_t*)0x7fff001fee94 = t918;
    *(uint8_t*)0x7fff001fee93 = t919;
    *(uint8_t*)0x7fff001fee92 = t920;
    *(uint8_t*)0x7fff001fee91 = t921;
    *(uint64_t*)0x7fff001fee90 = v9156;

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
    *(uint8_t*)0x7fff001feecf = t922;
    *(uint8_t*)0x7fff001feece = t923;
    *(uint8_t*)0x7fff001feecd = t924;
    *(uint8_t*)0x7fff001feecc = t925;
    *(uint8_t*)0x7fff001feecb = t926;
    *(uint8_t*)0x7fff001feeca = t927;
    *(uint8_t*)0x7fff001feec9 = t928;
    *(uint64_t*)0x7fff001feec8 = v9150;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9126;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9371;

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
    *(uint64_t*)0x7fff001fee30 = v9385;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9419;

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
    *(uint64_t*)0x7fff001fee28 = v9432;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t929;
    *(uint8_t*)0x7fff001fee26 = t930;
    *(uint8_t*)0x7fff001fee25 = t931;
    *(uint8_t*)0x7fff001fee24 = t932;
    *(uint8_t*)0x7fff001fee23 = t933;
    *(uint8_t*)0x7fff001fee22 = t934;
    *(uint8_t*)0x7fff001fee21 = t935;
    *(uint64_t*)0x7fff001fee20 = v9141;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9494;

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
    *(uint64_t*)0x7fff001fef28 = v8907;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9510;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t936;
    *(uint8_t*)0x7fff001fef3e = t937;
    *(uint8_t*)0x7fff001fef3d = t938;
    *(uint8_t*)0x7fff001fef3c = t939;
    *(uint8_t*)0x7fff001fef3b = t940;
    *(uint8_t*)0x7fff001fef3a = t941;
    *(uint8_t*)0x7fff001fef39 = t942;
    *(uint64_t*)0x7fff001fef38 = v8911;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t943;
    *(uint8_t*)0x7fff001fef46 = t944;
    *(uint8_t*)0x7fff001fef45 = t945;
    *(uint8_t*)0x7fff001fef44 = t946;
    *(uint8_t*)0x7fff001fef43 = t947;
    *(uint8_t*)0x7fff001fef42 = t948;
    *(uint8_t*)0x7fff001fef41 = t949;
    *(uint64_t*)0x7fff001fef40 = v9159;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8915;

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
    *(uint8_t*)0x7fff001fef67 = t950;
    *(uint8_t*)0x7fff001fef66 = t951;
    *(uint8_t*)0x7fff001fef65 = t952;
    *(uint8_t*)0x7fff001fef64 = t953;
    *(uint8_t*)0x7fff001fef63 = t954;
    *(uint8_t*)0x7fff001fef62 = t955;
    *(uint8_t*)0x7fff001fef61 = t956;
    *(uint64_t*)0x7fff001fef60 = v9144;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t957;
    *(uint8_t*)0x7fff001fef6e = t958;
    *(uint8_t*)0x7fff001fef6d = t959;
    *(uint8_t*)0x7fff001fef6c = t960;
    *(uint8_t*)0x7fff001fef6b = t961;
    *(uint8_t*)0x7fff001fef6a = t962;
    *(uint8_t*)0x7fff001fef69 = t963;
    *(uint64_t*)0x7fff001fef68 = v9055;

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
    *(uint8_t*)0x7fff001fef97 = t964;
    *(uint8_t*)0x7fff001fef96 = t965;
    *(uint8_t*)0x7fff001fef95 = t966;
    *(uint8_t*)0x7fff001fef94 = t967;
    *(uint8_t*)0x7fff001fef93 = t968;
    *(uint8_t*)0x7fff001fef92 = t969;
    *(uint8_t*)0x7fff001fef91 = t970;
    *(uint64_t*)0x7fff001fef90 = v9507;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t971;
    *(uint8_t*)0x7fff001fef9e = t972;
    *(uint8_t*)0x7fff001fef9d = t973;
    *(uint8_t*)0x7fff001fef9c = t974;
    *(uint8_t*)0x7fff001fef9b = t975;
    *(uint8_t*)0x7fff001fef9a = t976;
    *(uint8_t*)0x7fff001fef99 = t977;
    *(uint64_t*)0x7fff001fef98 = v9147;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v8933;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140442feb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9781;

    // 0x1421ed76c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9814;

    // 0x1421ed77d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9835;

    // 0x14230fde1: push rbp
    *(uint8_t*)0x7fff001fee37 = t950;
    *(uint8_t*)0x7fff001fee36 = t951;
    *(uint8_t*)0x7fff001fee35 = t952;
    *(uint8_t*)0x7fff001fee34 = t953;
    *(uint8_t*)0x7fff001fee33 = t954;
    *(uint8_t*)0x7fff001fee32 = t955;
    *(uint8_t*)0x7fff001fee31 = t956;
    *(uint64_t*)0x7fff001fee30 = v9144;

    // 0x14230fdf9: mov ecx, r13d
    *(bytes<0>*)<sym> = t978;

    // 0x14230fdfc: and ecx, edi
    *(bytes<0>*)<sym> = t979;

    // 0x14230fdfe: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t980;
    *(uint8_t*)0x7fff001fee1a = t981;
    *(uint8_t*)0x7fff001fee19 = t982;
    *(uint32_t*)0x7fff001fee18 = v9903;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    *(bytes<0>*)<sym> = t983;

    // 0x14230fe08: and esi, edi
    *(bytes<0>*)<sym> = t984;

    // 0x14230fe11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t985;
    *(uint8_t*)0x7fff001fee26 = t986;
    *(uint8_t*)0x7fff001fee25 = t987;
    *(uint8_t*)0x7fff001fee24 = t988;
    *(uint8_t*)0x7fff001fee23 = t989;
    *(uint8_t*)0x7fff001fee22 = t990;
    *(uint8_t*)0x7fff001fee21 = t991;
    *(uint64_t*)0x7fff001fee20 = v9931;

    // 0x14230fe15: mov eax, edx
    *(bytes<0>*)<sym> = t992;

    // 0x14230fe17: and eax, edi
    *(bytes<0>*)<sym> = t993;

    // 0x14230fe1b: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t994;
    *(uint8_t*)0x7fff001fee12 = t995;
    *(uint8_t*)0x7fff001fee11 = t996;
    *(uint32_t*)0x7fff001fee10 = v9952;

    // 0x14230fe1e: cmp esi, ecx
    *(bytes<0>*)<sym> = t997;

    // 0x14230fe20: mov eax, edx
    *(bytes<0>*)<sym> = t992;

    // 0x14230fe22: adc eax, 0
    *(bytes<0>*)<sym> = t998;

    // 0x14230fe27: and ecx, edi
    *(bytes<0>*)<sym> = t999;

    // 0x14230fe37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1000;
    *(uint8_t*)0x7fff001fedfe = t1001;
    *(uint8_t*)0x7fff001fedfd = t1002;
    *(uint8_t*)0x7fff001fedfc = t1003;
    *(uint8_t*)0x7fff001fedfb = t1004;
    *(uint8_t*)0x7fff001fedfa = t1005;
    *(uint8_t*)0x7fff001fedf9 = t1006;
    *(uint64_t*)0x7fff001fedf8 = v10015;

    // 0x14230fe3b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t1007;

    // 0x14230fe3d: adc eax, 0
    *(bytes<0>*)<sym> = t1008;

    // 0x14230fe5c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x5c;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0x88;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0x6;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v10073;

    // 0x14230fe6a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb6561d41bf2029f;

    // 0x14230fe7e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb6561d41bf202a0;

    // 0x14230fea1: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x14;

    // 0x14230feb1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xbd;
    *(uint8_t*)0x7fff001fed06 = 0x3e;
    *(uint8_t*)0x7fff001fed05 = 0xda;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0x26;
    *(uint8_t*)0x7fff001fed02 = 0x58;
    *(uint8_t*)0x7fff001fed01 = 0x83;
    *(uint64_t*)0x7fff001fed00 = v10161;

    // 0x14230fec8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10181;

    // 0x14230fed9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10204;

    // 0x14230feea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa4;
    *(uint8_t*)0x7fff001fecfe = 0xd0;
    *(uint8_t*)0x7fff001fecfd = 0x83;
    *(uint8_t*)0x7fff001fecfc = 0xd1;
    *(uint8_t*)0x7fff001fecfb = 0x61;
    *(uint8_t*)0x7fff001fecfa = 0xeb;
    *(uint8_t*)0x7fff001fecf9 = 0x39;
    *(uint64_t*)0x7fff001fecf8 = v10224;

    // 0x14230fefe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10244;

    // 0x14230ff0f: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10265;

    // 0x14230ff23: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10286;

    // 0x14230ff35: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10307;

    // 0x14230ff47: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10328;

    // 0x14230ff56: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v10347;

    // 0x14230ff63: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0x80;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xe0;
    *(uint8_t*)0x7fff001fec31 = 0xf;
    *(uint64_t*)0x7fff001fec30 = v10362;

    // 0x14230ff75: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t1009;
    *(uint8_t*)0x7fff001fec2e = t1010;
    *(uint8_t*)0x7fff001fec2d = t1011;
    *(uint8_t*)0x7fff001fec2c = t1012;
    *(uint8_t*)0x7fff001fec2b = t1013;
    *(uint8_t*)0x7fff001fec2a = t1014;
    *(uint8_t*)0x7fff001fec29 = t1015;
    *(uint64_t*)0x7fff001fec28 = v10383;

    // 0x14230ff82: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0x80;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xe0;
    *(uint8_t*)0x7fff001fec19 = 0xf;
    *(uint64_t*)0x7fff001fec18 = v10404;

    // 0x14230ff94: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t1016;
    *(uint8_t*)0x7fff001fec06 = t1017;
    *(uint8_t*)0x7fff001fec05 = t1018;
    *(uint8_t*)0x7fff001fec04 = t1019;
    *(uint8_t*)0x7fff001fec03 = t1020;
    *(uint8_t*)0x7fff001fec02 = t1021;
    *(uint8_t*)0x7fff001fec01 = t1022;
    *(uint64_t*)0x7fff001fec00 = v10425;

    // 0x14230ffa0: mov r11d, eax
    *(bytes<0>*)<sym> = t1023;

    // 0x14230ffa8: and r11d, ecx
    *(bytes<0>*)<sym> = t1024;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    *(bytes<0>*)<sym> = t1025;

    // 0x14230ffaf: and r14d, ecx
    *(bytes<0>*)<sym> = t1026;

    // 0x14230ffbc: mov r15d, edi
    *(bytes<0>*)<sym> = t1027;

    // 0x14230ffbf: and r15d, ecx
    *(bytes<0>*)<sym> = t1028;

    // 0x14230ffc8: cmp r14d, r11d
    *(bytes<0>*)<sym> = t1029;

    // 0x14230ffcb: mov r11d, edi
    *(bytes<0>*)<sym> = t1027;

    // 0x14230ffce: adc r11d, 0
    *(bytes<0>*)<sym> = t1030;

    // 0x14230ffdf: and r12d, r8d
    *(bytes<0>*)<sym> = t1031;

    // 0x14230ffe8: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t1032;
    *(uint8_t*)0x7fff001fed5e = t1033;
    *(uint8_t*)0x7fff001fed5d = t1034;
    *(uint8_t*)0x7fff001fed5c = t1035;
    *(uint8_t*)0x7fff001fed5b = t1036;
    *(uint8_t*)0x7fff001fed5a = t1037;
    *(uint8_t*)0x7fff001fed59 = t1038;
    *(uint64_t*)0x7fff001fed58 = v10472;

    // 0x14230fff3: cmp r12d, r15d
    *(bytes<0>*)<sym> = t1039;

    // 0x14230fff6: mov r15d, r11d
    *(bytes<0>*)<sym> = t1040;

    // 0x14230fff9: adc r15d, 0
    *(bytes<0>*)<sym> = t1041;

    // 0x14230fffd: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v10514;

    // 0x142310007: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x95;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x1a;
    *(uint8_t*)0x7fff001fecf4 = 0x5c;
    *(uint8_t*)0x7fff001fecf3 = 0x15;
    *(uint8_t*)0x7fff001fecf2 = 0x12;
    *(uint8_t*)0x7fff001fecf1 = 0x6c;
    *(uint64_t*)0x7fff001fecf0 = v10593;

    // 0x142310012: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t1042;
    *(uint8_t*)0x7fff001fed76 = t1043;
    *(uint8_t*)0x7fff001fed75 = t1044;
    *(uint8_t*)0x7fff001fed74 = t1045;
    *(uint8_t*)0x7fff001fed73 = t1046;
    *(uint8_t*)0x7fff001fed72 = t1047;
    *(uint8_t*)0x7fff001fed71 = t1048;
    *(uint64_t*)0x7fff001fed70 = v10606;

    // 0x14231001d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t1049;
    *(uint8_t*)0x7fff001fed56 = t1050;
    *(uint8_t*)0x7fff001fed55 = t1051;
    *(uint8_t*)0x7fff001fed54 = t1052;
    *(uint8_t*)0x7fff001fed53 = t1053;
    *(uint8_t*)0x7fff001fed52 = t1054;
    *(uint8_t*)0x7fff001fed51 = t1055;
    *(uint64_t*)0x7fff001fed50 = v10619;

    // 0x142310028: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v10632;

    // 0x142310033: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v10645;

    // 0x142310041: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x60;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v10658;

    // 0x14231004f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10671;

    // 0x14231005d: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t1056;
    *(uint8_t*)0x7fff001fed16 = t1057;
    *(uint8_t*)0x7fff001fed15 = t1058;
    *(uint8_t*)0x7fff001fed14 = t1059;
    *(uint8_t*)0x7fff001fed13 = t1060;
    *(uint8_t*)0x7fff001fed12 = t1061;
    *(uint8_t*)0x7fff001fed11 = t1062;
    *(uint64_t*)0x7fff001fed10 = v10684;

    // 0x14231006b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t1063;
    *(uint8_t*)0x7fff001fed0e = t1064;
    *(uint8_t*)0x7fff001fed0d = t1065;
    *(uint8_t*)0x7fff001fed0c = t1066;
    *(uint8_t*)0x7fff001fed0b = t1067;
    *(uint8_t*)0x7fff001fed0a = t1068;
    *(uint8_t*)0x7fff001fed09 = t1069;
    *(uint64_t*)0x7fff001fed08 = v10697;

    // 0x142310079: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = t1070;
    *(uint8_t*)0x7fff001fec26 = t1071;
    *(uint8_t*)0x7fff001fec25 = t1072;
    *(uint8_t*)0x7fff001fec24 = t1073;
    *(uint8_t*)0x7fff001fec23 = t1074;
    *(uint8_t*)0x7fff001fec22 = t1075;
    *(uint8_t*)0x7fff001fec21 = t1076;
    *(uint64_t*)0x7fff001fec20 = v10710;

    // 0x142310087: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10723;

    // 0x142310095: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10736;

    // 0x1423100a3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x1;
    *(uint64_t*)0x7fff001fed20 = v10749;

    // 0x1423100aa: mov dword ptr [rbx + rsi], edx
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x14;
    *(uint32_t*)0x108 = 0x14;

    // 0x1423100df: lea esi, [rbx + r13]
    *(bytes<0>*)<sym> = t1077;

    // 0x1423100e3: and esi, r8d
    *(bytes<0>*)<sym> = t1078;

    // 0x1423100e9: cmp esi, ebx
    *(bytes<0>*)<sym> = t1079;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t1080;

    // 0x142310104: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t1081;

    // 0x14231010e: and r15d, r14d
    *(bytes<0>*)<sym> = t1082;

    // 0x142310115: add r15d, r13d
    *(bytes<0>*)<sym> = t1083;

    // 0x14231012c: movups xmmword ptr [rbx + rsi], xmm0
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint8_t*)0x110 = 0x0;
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint128_t*)0x10c = 0x0;

    // 0x142310130: lea esi, [rcx + 0x70]
    *(bytes<0>*)<sym> = t1084;

    // 0x142310133: and esi, r8d
    *(bytes<0>*)<sym> = t1085;

    // 0x142310138: cmp esi, 0x70
    *(bytes<0>*)<sym> = t1086;

    // 0x14231013e: add edi, ebx
    *(bytes<0>*)<sym> = t1087;

    // 0x14231014d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t1088;

    // 0x142310157: and r14d, ebx
    *(bytes<0>*)<sym> = t1089;

    // 0x14231015a: add r14d, r11d
    *(bytes<0>*)<sym> = t1090;

    // 0x142310177: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t1091;
    *(uint8_t*)0x7fff001fedb6 = t1092;
    *(uint8_t*)0x7fff001fedb5 = t1093;
    *(uint8_t*)0x7fff001fedb4 = t1094;
    *(uint8_t*)0x7fff001fedb3 = t1095;
    *(uint8_t*)0x7fff001fedb2 = t1096;
    *(uint8_t*)0x7fff001fedb1 = t1097;
    *(uint64_t*)0x7fff001fedb0 = v10812;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    *(bytes<0>*)<sym> = t1098;

    // 0x142310188: and edi, r9d
    *(bytes<0>*)<sym> = t1099;

    // 0x14231018e: cmp edi, ecx
    *(bytes<0>*)<sym> = t1100;

    // 0x142310190: mov ebx, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x142310192: adc ebx, 0
    *(bytes<0>*)<sym> = t1102;

    // 0x14231019f: and r14d, r9d
    *(bytes<0>*)<sym> = t1103;

    // 0x1423101a6: cmp r14d, r15d
    *(bytes<0>*)<sym> = t1104;

    // 0x1423101ac: mov ebx, r9d
    *(bytes<0>*)<sym> = t1105;

    // 0x1423101af: adc ebx, 0
    *(bytes<0>*)<sym> = t1106;

    // 0x1423101c6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11075;

    // 0x1423101ce: mov dword ptr [r11 + rdi], esi
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint32_t*)0x11c = 0x0;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    *(bytes<0>*)<sym> = t1107;

    // 0x1423101df: and esi, r10d
    *(bytes<0>*)<sym> = t1108;

    // 0x1423101e2: cmp esi, ecx
    *(bytes<0>*)<sym> = t1109;

    // 0x1423101e4: mov edi, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x1423101e6: adc edi, 0
    *(bytes<0>*)<sym> = t1110;

    // 0x1423101f2: and ebx, r10d
    *(bytes<0>*)<sym> = t1111;

    // 0x1423101fb: cmp ebx, r15d
    *(bytes<0>*)<sym> = t1112;

    // 0x142310201: mov edi, r9d
    *(bytes<0>*)<sym> = t1105;

    // 0x142310204: adc edi, 0
    *(bytes<0>*)<sym> = t1113;

    // 0x142310221: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint8_t*)0x260 = 0x14;
    *(uint32_t*)0x260 = 0x14;

    // 0x142310241: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcd26a3177fe0f39e;

    // 0x14231024b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11381;

    // 0x1423102a5: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001febf7 = 0xf1;
    *(uint8_t*)0x7fff001febf6 = 0x1b;
    *(uint8_t*)0x7fff001febf5 = 0xab;
    *(uint8_t*)0x7fff001febf4 = 0xcc;
    *(uint8_t*)0x7fff001febf3 = 0xd3;
    *(uint8_t*)0x7fff001febf2 = 0x48;
    *(uint8_t*)0x7fff001febf1 = 0x91;
    *(uint64_t*)0x7fff001febf0 = v11470;

    // 0x1423102bd: cmp esi, 0x60
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423102dc: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14231033a: movdqu xmm0, xmmword ptr [r14 + rsi]
    *(bytes<0>*)<sym> = t1114;

    // 0x142310344: lea esi, [r8 + 0x264]
    *(bytes<0>*)<sym> = t1115;

    // 0x142310351: and esi, r12d
    *(bytes<0>*)<sym> = t1116;

    // 0x142310357: cmp esi, edx
    *(bytes<0>*)<sym> = t1117;

    // 0x14231035d: adc r14d, 0
    *(bytes<0>*)<sym> = t1118;

    // 0x14231036b: and r15d, r12d
    *(bytes<0>*)<sym> = t1119;

    // 0x14231036e: cmp r15d, r10d
    *(bytes<0>*)<sym> = t1120;

    // 0x142310375: mov r14d, r10d
    *(bytes<0>*)<sym> = t1121;

    // 0x142310378: adc r14d, 0
    *(bytes<0>*)<sym> = t1122;

    // 0x14231039a: movdqu xmmword ptr [r14 + rsi], xmm0
    *(uint8_t*)0x273 = v1247;
    *(uint8_t*)0x272 = v1245;
    *(uint8_t*)0x271 = v1243;
    *(uint8_t*)0x270 = v1241;
    *(uint8_t*)0x26f = v1239;
    *(uint8_t*)0x26e = v1237;
    *(uint8_t*)0x26d = v1235;
    *(uint8_t*)0x26c = v1233;
    *(uint8_t*)0x26b = v1231;
    *(uint8_t*)0x26a = v1229;
    *(uint8_t*)0x269 = v1227;
    *(uint8_t*)0x268 = v1225;
    *(uint8_t*)0x267 = v1223;
    *(uint8_t*)0x266 = v1221;
    *(uint8_t*)0x265 = v1219;
    *(uint128_t*)0x264 = v11682;

    // 0x1423103ad: cmp esi, 0x70
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423103c4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1423103de: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v11920;

    // 0x1423103ef: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11948;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    *(bytes<0>*)<sym> = t1123;

    // 0x1423103ff: and r15d, ecx
    *(bytes<0>*)<sym> = t1124;

    // 0x142310402: cmp r15d, edx
    *(bytes<0>*)<sym> = t1125;

    // 0x142310409: adc eax, 0
    *(bytes<0>*)<sym> = t1126;

    // 0x142310416: and r8d, ecx
    *(bytes<0>*)<sym> = t1127;

    // 0x142310419: cmp r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1128;

    // 0x14231041d: adc r10d, 0
    *(bytes<0>*)<sym> = t1129;

    // 0x142310460: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12104;

    // 0x1423104b8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v12213;

    // 0x1423104e9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12273;

    // 0x14231051a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v12333;

    // 0x142310583: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1130;
    *(uint8_t*)0x7fff001fed96 = t1131;
    *(uint8_t*)0x7fff001fed95 = t1132;
    *(uint8_t*)0x7fff001fed94 = t1133;
    *(uint8_t*)0x7fff001fed93 = t1134;
    *(uint8_t*)0x7fff001fed92 = t1135;
    *(uint8_t*)0x7fff001fed91 = t1136;
    *(uint64_t*)0x7fff001fed90 = v12454;

    // 0x142310594: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12483;

    // 0x1423105a3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v12508;

    // 0x1423105bb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v12533;

    // 0x1423105cf: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12561;

    // 0x1423105da: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12580;

    // 0x142310648: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v12717;

    // 0x1423106a6: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x75;
    *(uint8_t*)0x7fff001fec76 = 0xf4;
    *(uint8_t*)0x7fff001fec75 = 0x34;
    *(uint8_t*)0x7fff001fec74 = 0x92;
    *(uint8_t*)0x7fff001fec73 = 0x9e;
    *(uint8_t*)0x7fff001fec72 = 0xc8;
    *(uint8_t*)0x7fff001fec71 = 0x7b;
    *(uint64_t*)0x7fff001fec70 = v12834;

    // 0x1423106fc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12931;

    // 0x142310714: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v12956;

    // 0x14231072b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8c68f562b4a7554;

    // 0x142310732: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12998;

    // 0x142310770: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x9c;
    *(uint8_t*)0x7fff001fec8e = 0x9d;
    *(uint8_t*)0x7fff001fec8d = 0x7a;
    *(uint8_t*)0x7fff001fec8c = 0xbd;
    *(uint8_t*)0x7fff001fec8b = 0xf3;
    *(uint8_t*)0x7fff001fec8a = 0xd0;
    *(uint8_t*)0x7fff001fec89 = 0x5c;
    *(uint64_t*)0x7fff001fec88 = v13077;

    // 0x1423107f4: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423107fe: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142310817: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xa5;
    *(uint8_t*)0x7fff001fec7e = 0xee;
    *(uint8_t*)0x7fff001fec7d = 0xb1;
    *(uint8_t*)0x7fff001fec7c = 0xd4;
    *(uint8_t*)0x7fff001fec7b = 0x28;
    *(uint8_t*)0x7fff001fec7a = 0xb6;
    *(uint8_t*)0x7fff001fec79 = 0xfd;
    *(uint64_t*)0x7fff001fec78 = v13296;

    // 0x142310845: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x14;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v13356;

    // 0x142310926: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x46;
    *(uint8_t*)0x7fff001fec6e = 0xc2;
    *(uint8_t*)0x7fff001fec6d = 0x73;
    *(uint8_t*)0x7fff001fec6c = 0x66;
    *(uint8_t*)0x7fff001fec6b = 0xd5;
    *(uint8_t*)0x7fff001fec6a = 0xd4;
    *(uint8_t*)0x7fff001fec69 = 0x7a;
    *(uint64_t*)0x7fff001fec68 = v13615;

    // 0x142310948: mov esi, dword ptr [rsi + rcx]
    *(bytes<0>*)<sym> = t1137;

    // 0x142310978: mov dword ptr [rcx + r15], esi
    *(uint8_t*)0x277 = v1255;
    *(uint8_t*)0x276 = v1253;
    *(uint8_t*)0x275 = v1251;
    *(uint8_t*)0x274 = v1249;
    *(uint32_t*)0x274 = v13661;

    // 0x142310992: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4cba104514cbfb93;

    // 0x1423109a7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xf1;
    *(uint8_t*)0x7fff001fec96 = 0x1b;
    *(uint8_t*)0x7fff001fec95 = 0xab;
    *(uint8_t*)0x7fff001fec94 = 0xcc;
    *(uint8_t*)0x7fff001fec93 = 0xd3;
    *(uint8_t*)0x7fff001fec92 = 0x48;
    *(uint8_t*)0x7fff001fec91 = 0x91;
    *(uint64_t*)0x7fff001fec90 = v13754;

    // 0x1423109ed: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13817;

    // 0x142310a3c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13909;

    // 0x142310a66: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x3a;
    *(uint8_t*)0x7fff001fecb6 = 0x22;
    *(uint8_t*)0x7fff001fecb5 = 0xd6;
    *(uint8_t*)0x7fff001fecb4 = 0x68;
    *(uint8_t*)0x7fff001fecb3 = 0x8a;
    *(uint8_t*)0x7fff001fecb2 = 0xf2;
    *(uint8_t*)0x7fff001fecb1 = 0x17;
    *(uint64_t*)0x7fff001fecb0 = v13957;

    // 0x142310a73: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13975;

    // 0x142310ab3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xc3;
    *(uint8_t*)0x7fff001fecbe = 0xc5;
    *(uint8_t*)0x7fff001fecbd = 0x44;
    *(uint8_t*)0x7fff001fecbc = 0xd1;
    *(uint8_t*)0x7fff001fecbb = 0x82;
    *(uint8_t*)0x7fff001fecba = 0x74;
    *(uint8_t*)0x7fff001fecb9 = 0x51;
    *(uint64_t*)0x7fff001fecb8 = v14050;

    // 0x142310abe: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142310acf: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xf1;
    *(uint8_t*)0x7fff001feca6 = 0x1b;
    *(uint8_t*)0x7fff001feca5 = 0xab;
    *(uint8_t*)0x7fff001feca4 = 0xcc;
    *(uint8_t*)0x7fff001feca3 = 0xd3;
    *(uint8_t*)0x7fff001feca2 = 0x48;
    *(uint8_t*)0x7fff001feca1 = 0x91;
    *(uint64_t*)0x7fff001feca0 = v13850;

    // 0x142310b0d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x55;
    *(uint8_t*)0x7fff001fecce = 0x15;
    *(uint8_t*)0x7fff001feccd = 0xd7;
    *(uint8_t*)0x7fff001feccc = 0x61;
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0xd2;
    *(uint8_t*)0x7fff001fecc9 = 0x28;
    *(uint64_t*)0x7fff001fecc8 = v14166;

    // 0x142310b1a: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142310b4f: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x5;
    *(uint8_t*)0x7fff001fec86 = 0x11;
    *(uint8_t*)0x7fff001fec85 = 0x58;
    *(uint8_t*)0x7fff001fec84 = 0x59;
    *(uint8_t*)0x7fff001fec83 = 0xcb;
    *(uint8_t*)0x7fff001fec82 = 0x81;
    *(uint8_t*)0x7fff001fec81 = 0xaa;
    *(uint64_t*)0x7fff001fec80 = v14246;

    // 0x142310b75: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14294;

    // 0x142310bf8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14451;

    // 0x142310c10: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8ec93bddf844bbb;

    // 0x142310c13: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142310c50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5196c960f83afd92;

    // 0x142310c53: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142310c90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf389450487a1a71;

    // 0x142310c97: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142310cca: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xf1;
    *(uint8_t*)0x7fff001fecae = 0xa2;
    *(uint8_t*)0x7fff001fecad = 0x37;
    *(uint8_t*)0x7fff001fecac = 0xd8;
    *(uint8_t*)0x7fff001fecab = 0x1c;
    *(uint8_t*)0x7fff001fecaa = 0x4d;
    *(uint8_t*)0x7fff001feca9 = 0x8a;
    *(uint64_t*)0x7fff001feca8 = v14688;

    // 0x142310cda: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v14468;

    // 0x142310d62: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14871;

    // 0x142310d91: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14924;

    // 0x142310da6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf87ca854ac30835c;

    // 0x142310dad: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142310dec: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1341944a84ae539c;

    // 0x142310df5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15039;

    // 0x142310e3e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xff0a16e86abf2df;

    // 0x142310e56: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xf1;
    *(uint8_t*)0x7fff001fecc6 = 0x1b;
    *(uint8_t*)0x7fff001fecc5 = 0xab;
    *(uint8_t*)0x7fff001fecc4 = 0xcc;
    *(uint8_t*)0x7fff001fecc3 = 0xd3;
    *(uint8_t*)0x7fff001fecc2 = 0x48;
    *(uint8_t*)0x7fff001fecc1 = 0x91;
    *(uint64_t*)0x7fff001fecc0 = v15151;

    // 0x142310e72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf1;
    *(uint8_t*)0x7fff001fece6 = 0x1b;
    *(uint8_t*)0x7fff001fece5 = 0xab;
    *(uint8_t*)0x7fff001fece4 = 0xcc;
    *(uint8_t*)0x7fff001fece3 = 0xd3;
    *(uint8_t*)0x7fff001fece2 = 0x48;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint64_t*)0x7fff001fece0 = v15168;

    // 0x142310e8e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf1;
    *(uint8_t*)0x7fff001fecee = 0x1b;
    *(uint8_t*)0x7fff001feced = 0xab;
    *(uint8_t*)0x7fff001fecec = 0xcc;
    *(uint8_t*)0x7fff001feceb = 0xd3;
    *(uint8_t*)0x7fff001fecea = 0x48;
    *(uint8_t*)0x7fff001fece9 = 0x91;
    *(uint64_t*)0x7fff001fece8 = v15185;

    // 0x142310eaa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15202;

    // 0x142310ecc: movups xmmword ptr [r10 + rcx], xmm1
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x142310ed9: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v15202;

    // 0x142310f24: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xbc;
    *(uint8_t*)0x7fff001fed7e = 0x96;
    *(uint8_t*)0x7fff001fed7d = 0xe3;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0x43;
    *(uint8_t*)0x7fff001fed7a = 0xe6;
    *(uint8_t*)0x7fff001fed79 = 0x4c;
    *(uint64_t*)0x7fff001fed78 = v15318;

    // 0x142310f6b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15406;

    // 0x142310f75: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xce;
    *(uint8_t*)0x7fff001fee06 = 0xb5;
    *(uint8_t*)0x7fff001fee05 = 0xcb;
    *(uint8_t*)0x7fff001fee04 = 0x99;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0xf5;
    *(uint8_t*)0x7fff001fee01 = 0x90;
    *(uint64_t*)0x7fff001fee00 = v15430;

    // 0x142310fbb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15499;

    // 0x142310fcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb2;
    *(uint8_t*)0x7fff001fed96 = 0x75;
    *(uint8_t*)0x7fff001fed95 = 0x92;
    *(uint8_t*)0x7fff001fed94 = 0x67;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0xcc;
    *(uint64_t*)0x7fff001fed90 = v15533;

    // 0x142311014: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15615;

    // 0x14231102c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15639;

    // 0x142311070: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15730;

    // 0x14231107e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t1138;
    *(uint8_t*)0x7fff001fed56 = t1139;
    *(uint8_t*)0x7fff001fed55 = t1140;
    *(uint8_t*)0x7fff001fed54 = t1141;
    *(uint8_t*)0x7fff001fed53 = t1142;
    *(uint8_t*)0x7fff001fed52 = t1143;
    *(uint8_t*)0x7fff001fed51 = t1144;
    *(uint64_t*)0x7fff001fed50 = v15752;

    // 0x1423110ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t1145;
    *(uint8_t*)0x7fff001fedde = t1146;
    *(uint8_t*)0x7fff001feddd = t1147;
    *(uint8_t*)0x7fff001feddc = t1148;
    *(uint8_t*)0x7fff001feddb = t1149;
    *(uint8_t*)0x7fff001fedda = t1150;
    *(uint8_t*)0x7fff001fedd9 = t1151;
    *(uint64_t*)0x7fff001fedd8 = v15824;

    // 0x1423110ea: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15900;

    // 0x142311106: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1152;
    *(uint8_t*)0x7fff001fedb6 = t1153;
    *(uint8_t*)0x7fff001fedb5 = t1154;
    *(uint8_t*)0x7fff001fedb4 = t1155;
    *(uint8_t*)0x7fff001fedb3 = t1156;
    *(uint8_t*)0x7fff001fedb2 = t1157;
    *(uint8_t*)0x7fff001fedb1 = t1158;
    *(uint64_t*)0x7fff001fedb0 = v15934;

    // 0x14231110a: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t1159;

    // 0x142311119: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1160;
    *(uint8_t*)0x7fff001fed5e = t1161;
    *(uint8_t*)0x7fff001fed5d = t1162;
    *(uint8_t*)0x7fff001fed5c = t1163;
    *(uint8_t*)0x7fff001fed5b = t1164;
    *(uint8_t*)0x7fff001fed5a = t1165;
    *(uint8_t*)0x7fff001fed59 = t1166;
    *(uint64_t*)0x7fff001fed58 = v15962;

    // 0x142311125: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = v1231;
    *(uint8_t*)0x7fff001fedbe = v1229;
    *(uint8_t*)0x7fff001fedbd = v1227;
    *(uint8_t*)0x7fff001fedbc = v1225;
    *(uint8_t*)0x7fff001fedbb = v1223;
    *(uint8_t*)0x7fff001fedba = v1221;
    *(uint8_t*)0x7fff001fedb9 = v1219;
    *(uint64_t*)0x7fff001fedb8 = v15981;

    // 0x142311138: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1167;
    *(uint8_t*)0x7fff001fed6e = t1168;
    *(uint8_t*)0x7fff001fed6d = t1169;
    *(uint8_t*)0x7fff001fed6c = t1170;
    *(uint8_t*)0x7fff001fed6b = t1171;
    *(uint8_t*)0x7fff001fed6a = t1172;
    *(uint8_t*)0x7fff001fed69 = t1173;
    *(uint64_t*)0x7fff001fed68 = v16004;

    // 0x142311196: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16138;

    // 0x14231119d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16054;

    // 0x1423111f7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142311205: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x14231121c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16314;

    // 0x14231123b: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16333;

    // 0x142311272: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231127b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231128a: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142311298: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0xb5;
    *(uint8_t*)0x7fff001fee45 = 0xcb;
    *(uint8_t*)0x7fff001fee44 = 0x99;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0x90;
    *(uint64_t*)0x7fff001fee40 = v16479;

    // 0x14231129b: mov qword ptr [r9 + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15663;

    // 0x1423112a6: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1174;
    *(uint8_t*)0x7fff001fee76 = t1175;
    *(uint8_t*)0x7fff001fee75 = t1176;
    *(uint8_t*)0x7fff001fee74 = t1177;
    *(uint8_t*)0x7fff001fee73 = t1178;
    *(uint8_t*)0x7fff001fee72 = t1179;
    *(uint8_t*)0x7fff001fee71 = t1180;
    *(uint64_t*)0x7fff001fee70 = v16503;

    // 0x1423112ae: mov qword ptr [r9 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t1181;
    *(uint8_t*)0x7fff001fee8e = t1182;
    *(uint8_t*)0x7fff001fee8d = t1183;
    *(uint8_t*)0x7fff001fee8c = t1184;
    *(uint8_t*)0x7fff001fee8b = t1185;
    *(uint8_t*)0x7fff001fee8a = t1186;
    *(uint8_t*)0x7fff001fee89 = t1187;
    *(uint64_t*)0x7fff001fee88 = v16516;

    // 0x1423112b9: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1188;
    *(uint8_t*)0x7fff001fee96 = t1189;
    *(uint8_t*)0x7fff001fee95 = t1190;
    *(uint8_t*)0x7fff001fee94 = t1191;
    *(uint8_t*)0x7fff001fee93 = t1192;
    *(uint8_t*)0x7fff001fee92 = t1193;
    *(uint8_t*)0x7fff001fee91 = t1194;
    *(uint64_t*)0x7fff001fee90 = v16529;

    // 0x1423112c1: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1195;
    *(uint8_t*)0x7fff001feece = t1196;
    *(uint8_t*)0x7fff001feecd = t1197;
    *(uint8_t*)0x7fff001feecc = t1198;
    *(uint8_t*)0x7fff001feecb = t1199;
    *(uint8_t*)0x7fff001feeca = t1200;
    *(uint8_t*)0x7fff001feec9 = t1201;
    *(uint64_t*)0x7fff001feec8 = v16542;

    // 0x1423112c8: mov qword ptr [r9 + 0xd8], r14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16229;

    // 0x1423112cf: mov qword ptr [r9 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v16237;

    // 0x142311314: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v16659;

    // 0x14231136e: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v16756;

    // 0x1423113c6: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v16863;

    // 0x142311409: mov qword ptr [r9 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0xff;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0xff;
    *(uint8_t*)0x7fff001fef42 = 0xff;
    *(uint8_t*)0x7fff001fef41 = 0xff;
    *(uint64_t*)0x7fff001fef40 = v16927;

    // 0x1423114e9: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v17041;

    // 0x14231150b: mov qword ptr [r9 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t1202;
    *(uint8_t*)0x7fff001fef96 = t1203;
    *(uint8_t*)0x7fff001fef95 = t1204;
    *(uint8_t*)0x7fff001fef94 = t1205;
    *(uint8_t*)0x7fff001fef93 = t1206;
    *(uint8_t*)0x7fff001fef92 = t1207;
    *(uint8_t*)0x7fff001fef91 = t1208;
    *(uint64_t*)0x7fff001fef90 = v17067;

    // 0x142311533: mov qword ptr [r9 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t1209;
    *(uint8_t*)0x7fff001fef9e = t1210;
    *(uint8_t*)0x7fff001fef9d = t1211;
    *(uint8_t*)0x7fff001fef9c = t1212;
    *(uint8_t*)0x7fff001fef9b = t1213;
    *(uint8_t*)0x7fff001fef9a = t1214;
    *(uint8_t*)0x7fff001fef99 = t1215;
    *(uint64_t*)0x7fff001fef98 = v17091;

    // 0x14231153a: mov qword ptr [r9 + 0x160], r11
    *(uint8_t*)0x7fff001fefa7 = v1231;
    *(uint8_t*)0x7fff001fefa6 = v1229;
    *(uint8_t*)0x7fff001fefa5 = v1227;
    *(uint8_t*)0x7fff001fefa4 = v1225;
    *(uint8_t*)0x7fff001fefa3 = v1223;
    *(uint8_t*)0x7fff001fefa2 = v1221;
    *(uint8_t*)0x7fff001fefa1 = v1219;
    *(uint64_t*)0x7fff001fefa0 = v17256;

    // 0x142311541: mov qword ptr [r9 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t1216;
    *(uint8_t*)0x7fff001fefae = t1217;
    *(uint8_t*)0x7fff001fefad = t1218;
    *(uint8_t*)0x7fff001fefac = t1219;
    *(uint8_t*)0x7fff001fefab = t1220;
    *(uint8_t*)0x7fff001fefaa = t1221;
    *(uint8_t*)0x7fff001fefa9 = t1222;
    *(uint64_t*)0x7fff001fefa8 = v17264;

    // 0x142311596: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v17401;

    // 0x14231162f: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v17559;

    // 0x1423116a4: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v17679;

    // 0x1423116c4: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v17712;

    // 0x1403d2d95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2d9a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1223;

    // 0x1403d2da2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2da6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1224;
    *(uint8_t*)0x7fff001feff6 = t1225;
    *(uint8_t*)0x7fff001feff5 = t1226;
    *(uint8_t*)0x7fff001feff4 = t1227;
    *(uint8_t*)0x7fff001feff3 = t1228;
    *(uint8_t*)0x7fff001feff2 = t1229;
    *(uint8_t*)0x7fff001feff1 = t1230;
    *(uint64_t*)0x7fff001feff0 = v17923;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1231;
    *(uint8_t*)0x7fff001fefee = t1232;
    *(uint8_t*)0x7fff001fefed = t1233;
    *(uint8_t*)0x7fff001fefec = t1234;
    *(uint8_t*)0x7fff001fefeb = t1235;
    *(uint8_t*)0x7fff001fefea = t1236;
    *(uint8_t*)0x7fff001fefe9 = t1237;
    *(uint64_t*)0x7fff001fefe8 = v17931;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1238;
    *(uint8_t*)0x7fff001fefe6 = t1239;
    *(uint8_t*)0x7fff001fefe5 = t1240;
    *(uint8_t*)0x7fff001fefe4 = t1241;
    *(uint8_t*)0x7fff001fefe3 = t1242;
    *(uint8_t*)0x7fff001fefe2 = t1243;
    *(uint8_t*)0x7fff001fefe1 = t1244;
    *(uint64_t*)0x7fff001fefe0 = v17963;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1245;
    *(uint8_t*)0x7fff001fefde = t1246;
    *(uint8_t*)0x7fff001fefdd = t1247;
    *(uint8_t*)0x7fff001fefdc = t1248;
    *(uint8_t*)0x7fff001fefdb = t1249;
    *(uint8_t*)0x7fff001fefda = t1250;
    *(uint8_t*)0x7fff001fefd9 = t1251;
    *(uint64_t*)0x7fff001fefd8 = v17961;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x358368c77a1d979c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
