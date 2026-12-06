# Devirtualized pseudocode — chain driver_14046f525

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f525` |
| seed | `0xe97ecb303edba` |
| insns_emulated | `4000` |
| expected_insns | `1732` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb20004dd8a92618a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1568 |
| raw mem_writes | 6232 |
| stmts after lifting | 7800 |
| constant-only writes before fold | 6522 |
| constant-only writes after fold  | 6522 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 5787 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb20004dd8a92504e
   rcx = 0xb20004dd8a92504e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb20004dd8a92618c
```

## CSE common sub-expressions

```
    t1 = (v2920 * v2794)
    t2 = (v3058 * v2939)
    t3 = (v3060 + v2841)
    t4 = (v3064 - v2913)
    t5 = (v3080 + v3072)
    t6 = (v3103 + v2926)
    t7 = (v3111 + v3099)
    t8 = (v4542 ^ v4538)
    t9 = (v4544 * v4538)
   t10 = (v4555 >> 0x3c)
   t11 = (v4564 >> 0x20)
   t12 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t13 = (v4582 ^ v4580)
   t14 = (v4584 * v4580)
   t15 = (v4595 >> 0x3c)
   t16 = (v4604 >> 0x20)
   t17 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t18 = (v4573 ^ v4551)
   t19 = (v4620 * v4538)
   t20 = (v4613 ^ v4591)
   t21 = (v4631 * v4580)
   t22 = (v4638 ^ v4627)
   t23 = (v4666 ^ v4659)
   t24 = concat(0x0, ((v4680 == 0) ? 0x1 : 0x0))
   t25 = (v4750 ^ v4746)
   t26 = (v4752 * v4746)
   t27 = (v4763 >> 0x3c)
   t28 = (v4772 >> 0x20)
   t29 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t30 = (v4781 ^ v4759)
   t31 = (v4814 * v4746)
   t32 = (v4821 ^ v4627)
   t33 = (v4843 ^ v4836)
   t34 = concat(0x0, ((v4857 == 0) ? 0x1 : 0x0))
   t35 = (v4852 | v4675)
   t36 = concat(0x0, ((v4884 == 1) ? 0x1 : 0x0))
   t37 = (v4890 ^ v4888)
   t38 = (v4892 * v4888)
   t39 = (v4903 >> 0x3c)
   t40 = (v4912 >> 0x20)
   t41 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t42 = (v4921 ^ v4899)
   t43 = (v4949 * v4888)
   t44 = (v4956 ^ v4627)
   t45 = concat(0x0, ((v4982 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v4982 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5001)
   t48 = (v4530 * v5002)
   t49 = (v5020 + v4651)
   t50 = (v5652 ^ v5648)
   t51 = (v5654 * v5648)
   t52 = (v5665 >> 0x3c)
   t53 = (v5674 >> 0x20)
   t54 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
   t55 = (v5650 ^ v5690)
   t56 = (v5692 * v5690)
   t57 = (v5703 >> 0x3c)
   t58 = (v5712 >> 0x20)
   t59 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t60 = zext<?>(v5728)
   t61 = zext<?>(v5736)
   t62 = zext<?>(v5741)
   t63 = zext<?>(v5751)
   t64 = zext<?>(v5756)
   t65 = zext<?>(v5766)
   t66 = zext<?>(v5774)
   t67 = zext<?>(v5785)
   t68 = zext<?>(v5803)
   t69 = zext<?>(v5838)
   t70 = zext<?>(v5848)
   t71 = zext<?>(v5863)
   t72 = zext<?>(v5866)
   t73 = zext<?>(v5874)
   t74 = zext<?>(v5885)
   t75 = zext<?>(v5938)
   t76 = zext<?>(v5958)
   t77 = zext<?>(v5966)
   t78 = zext<?>(v5983)
   t79 = zext<?>(v5991)
   t80 = zext<?>(v6026)
   t81 = zext<?>(v6036)
   t82 = concat(0x0, (((~(v6073) & ~(v6077)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6117)
   t84 = zext<?>(v6150)
   t85 = zext<?>(v6177)
   t86 = zext<?>(v6180)
   t87 = zext<?>(v6196)
   t88 = zext<?>(v6209)
   t89 = zext<?>(v6219)
   t90 = concat(0x0, (((~(v6236) & ~(v6240)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6251)
   t92 = zext<?>(v6260)
   t93 = zext<?>(v6271)
   t94 = zext<?>(v6279)
   t95 = zext<?>(v6289)
   t96 = zext<?>(v6331)
   t97 = zext<?>(v6341)
   t98 = concat(0x0, (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6446)
  t100 = zext<?>(v6460)
  t101 = concat(0x0, ((v6481 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6514)
  t103 = zext<?>(v6522)
  t104 = zext<?>(v6525)
  t105 = zext<?>(v6533)
  t106 = zext<?>(v6536)
  t107 = zext<?>(v6544)
  t108 = zext<?>(v6556)
  t109 = zext<?>(v6564)
  t110 = zext<?>(v6573)
  t111 = zext<?>(v6584)
  t112 = concat(0x0, (((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v6623 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6627)
  t115 = zext<?>(v6630)
  t116 = zext<?>(v6638)
  t117 = zext<?>(v6646)
  t118 = zext<?>(v6655)
  t119 = zext<?>(v6664)
  t120 = zext<?>(v6679)
  t121 = zext<?>(v6689)
  t122 = zext<?>(v6697)
  t123 = concat(0xef935f, (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v6481 == 1) ? 0x1 : 0x0) & v6089))
  t125 = zext<?>(v6801)
  t126 = concat(extract<63:8>(v6802), ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089)))
  t127 = zext<?>(v6811)
  t128 = concat(extract<63:8>(v6812), ((v6825 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6812), (((v6825 == 1) ? 0x1 : 0x0) & ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089))))
  t130 = concat(0x0, v6720)
  t131 = zext<?>(v6852)
  t132 = zext<?>(v6860)
  t133 = concat(extract<63:8>(v6853), (extract<7:0>(v6852) | extract<7:0>((v6844 + v6844))))
  t134 = concat(extract<63:8>(v6853), ((extract<7:0>(v6852) | extract<7:0>((v6844 + v6844))) & 0x7))
  t135 = concat(extract<63:8>(v6812), ((((v6825 == 1) ? 0x1 : 0x0) & ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089))) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0)))
  t136 = concat(0xef935f, (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v6623 == 1) ? 0x1 : 0x0) & v6248))
  t138 = concat(0x0, ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248)))
  t139 = concat(extract<63:8>(v6647), ((v6933 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v6647), (((v6933 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248))))
  t141 = concat(extract<63:8>(v6647), ((((v6933 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248))) | (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v6647), (((((v6933 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248))) | (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6852) | extract<7:0>((v6844 + v6844))) & 0x7)))
  t143 = concat(0x0, (0x3 + v6720))
  t144 = concat(0x0, ((0x3 + v6720) + ((((v6825 == 1) ? 0x1 : 0x0) & ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089))) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0))))
  t145 = concat(0x0, (((0x3 + v6720) + ((((v6825 == 1) ? 0x1 : 0x0) & ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089))) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0))) - (((((v6933 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248))) | (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6852) | extract<7:0>((v6844 + v6844))) & 0x7))))
  t146 = zext<?>(v6984)
  t147 = zext<?>(v6987)
  t148 = zext<?>(v6997)
  t149 = zext<?>(v7005)
  t150 = zext<?>(v7176)
  t151 = zext<?>(v7185)
  t152 = (v7272 * v5002)
  t153 = (v7316 + v7324)
  t154 = (v8325 ^ v8321)
  t155 = (v8327 * v8321)
  t156 = (v8338 >> 0x3c)
  t157 = (v8347 >> 0x20)
  t158 = (v8349 >> (zext<64>(extract<7:0>(v8340)) & 0x3f))
  t159 = (v8356 ^ v8334)
  t160 = (v8386 * v8321)
  t161 = (v8399 ^ v8397)
  t162 = (v8401 * v8397)
  t163 = (v8412 >> 0x3c)
  t164 = (v8421 >> 0x20)
  t165 = (v8423 >> (zext<64>(extract<7:0>(v8414)) & 0x3f))
  t166 = (v8323 ^ v8437)
  t167 = (v8441 * v8437)
  t168 = (v8452 >> 0x3c)
  t169 = (v8461 >> 0x20)
  t170 = (v8463 >> (zext<64>(extract<7:0>(v8454)) & 0x3f))
  t171 = (v8430 ^ v8408)
  t172 = (v8477 * v8397)
  t173 = (v8470 ^ v8448)
  t174 = (v8488 * v8437)
  t175 = (v8484 ^ v8393)
  t176 = (v8517 + v8499)
  t177 = (v8495 ^ v8393)
  t178 = (v8534 ^ v8527)
  t179 = concat(0x0, ((v8548 == 0) ? 0x1 : 0x0))
  t180 = (v8565 ^ v8563)
  t181 = (v8567 * v8563)
  t182 = (v8578 >> 0x3c)
  t183 = (v8587 >> 0x20)
  t184 = (v8589 >> (zext<64>(extract<7:0>(v8580)) & 0x3f))
  t185 = (v8596 ^ v8574)
  t186 = (v8634 * v8563)
  t187 = (v8641 ^ v8393)
  t188 = (v8652 ^ v8645)
  t189 = concat(0x0, ((v8666 == 0) ? 0x1 : 0x0))
  t190 = (v8661 | v8543)
  t191 = concat(0x0, ((v8693 == 1) ? 0x1 : 0x0))
  t192 = (v8699 ^ v8697)
  t193 = (v8701 * v8697)
  t194 = (v8712 >> 0x3c)
  t195 = (v8721 >> 0x20)
  t196 = (v8723 >> (zext<64>(extract<7:0>(v8714)) & 0x3f))
  t197 = (v8730 ^ v8708)
  t198 = (v8750 * v8697)
  t199 = (v8757 ^ v8393)
  t200 = concat(0x0, ((v8783 == 0) ? 0x1 : 0x0))
  t201 = concat(0x0, ((v8783 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8802)
  t203 = (v8519 * v8810)
  t204 = (v9025 - v9012)
  t205 = (v9048 + v9012)
  t206 = (v9244 - v9236)
  t207 = (v9254 + v9246)
  t208 = (v9278 ^ v9276)
  t209 = (v9280 * v9276)
  t210 = (v9291 >> 0x3c)
  t211 = (v9300 >> 0x20)
  t212 = (v9302 >> (zext<64>(extract<7:0>(v9293)) & 0x3f))
  t213 = (v9309 ^ v9287)
  t214 = (v9316 * v9276)
  t215 = (v9323 ^ v4627)
  t216 = (v9367 - v9268)
  t217 = (v9327 - v9268)
  t218 = (v9454 + v9404)
  t219 = (v9857 - v9268)
  t220 = (v9891 + v9883)
  t221 = (v9268 + v3574)
  t222 = (v9956 - v8499)
  t223 = (v9966 + v9958)
  t224 = (v9993 * v9995)
  t225 = (v10001 + v9997)
  t226 = (v9997 - v10013)
  t227 = (v10036 + v10028)
  t228 = (v10082 * v9995)
  t229 = (v10100 - v10088)
  t230 = (v10128 + v10107)
  t231 = (v10084 + v10138)
  t232 = (v10074 - v10144)
  t233 = (v10192 - v10115)
  t234 = (v10207 - v10138)
  t235 = (v10223 + v10215)
  t236 = zext<?>(v10246)
  t237 = zext<?>(v10254)
  t238 = zext<?>(v10265)
  t239 = zext<?>(v10275)
  t240 = zext<?>(v10283)
  t241 = zext<?>(v10293)
  t242 = zext<?>(v10301)
  t243 = zext<?>(v10304)
  t244 = zext<?>(v10312)
  t245 = (v10804 + v10796)
  t246 = (v10883 * v10885)
  t247 = (v10887 - v10876)
  t248 = (v10891 + v10899)
  t249 = (v10901 * v8803)
  t250 = (v10909 + v10876)
  t251 = (v10885 - v10913)
  t252 = (v10921 + v10899)
  t253 = (v10921 - v10931)
  t254 = (v10931 + v10913)
  t255 = (v10951 + v10935)
  t256 = (v10983 - v10967)
  t257 = (v10985 + v10899)
  t258 = (v11021 - v11005)
  t259 = (v11037 + v10899)
  t260 = (v11085 - v11057)
  t261 = (v11110 - v11057)
  t262 = (v11128 + v11120)
  t263 = (v11151 + v11149)
  t264 = (v11153 + 0x8fb1b)
  t265 = (v11180 + v11149)
  t266 = (v11213 + v11205)
  t267 = (v11149 + v11240)
  t268 = (v11268 + v11260)
  t269 = (v10138 + v10088)
  t270 = (v11502 | v8668)
  t271 = (v11511 | v11504)
  t272 = (v11520 | v10142)
  t273 = (v11536 * v11538)
  t274 = (v11527 * v11538)
  t275 = (v11550 * v11548)
  t276 = (v11552 + v11540)
  t277 = (v11564 * v11538)
  t278 = (v11566 + v11282)
  t279 = (v11544 * v11578)
  t280 = (v11584 + v11570)
  t281 = (v11586 + v11580)
  t282 = (v11538 * v11548)
  t283 = (v11606 + v11580)
  t284 = (v11688 - v11690)
  t285 = (v11700 + v11692)
  t286 = (v11710 | v3045)
  t287 = (v11712 | v4733)
  t288 = (v11719 | v4859)
  t289 = (v11733 * v11702)
  t290 = (v11746 + v11740)
  t291 = (v11883 + v11875)
  t292 = (v11912 + v3574)
  t293 = (v11932 + v11930)
  t294 = (v11961 * v8803)
  t295 = (v11963 + v3639)
  t296 = (v11967 + v10013)
  t297 = (v12023 + v12015)
  t298 = (v12025 + v11161)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2922)
  t384 = extract<55:48>(v2922)
  t385 = extract<47:40>(v2922)
  t386 = extract<39:32>(v2922)
  t387 = extract<31:24>(v2922)
  t388 = extract<23:16>(v2922)
  t389 = extract<15:8>(v2922)
  t390 = extract<63:56>(v2794)
  t391 = extract<55:48>(v2794)
  t392 = extract<47:40>(v2794)
  t393 = extract<39:32>(v2794)
  t394 = extract<31:24>(v2794)
  t395 = extract<23:16>(v2794)
  t396 = extract<15:8>(v2794)
  t397 = extract<63:56>(v3587)
  t398 = extract<55:48>(v3587)
  t399 = extract<47:40>(v3587)
  t400 = extract<39:32>(v3587)
  t401 = extract<31:24>(v3587)
  t402 = extract<23:16>(v3587)
  t403 = extract<15:8>(v3587)
  t404 = extract<63:56>(v3600)
  t405 = extract<55:48>(v3600)
  t406 = extract<47:40>(v3600)
  t407 = extract<39:32>(v3600)
  t408 = extract<31:24>(v3600)
  t409 = extract<23:16>(v3600)
  t410 = extract<15:8>(v3600)
  t411 = extract<63:56>(v3626)
  t412 = extract<55:48>(v3626)
  t413 = extract<47:40>(v3626)
  t414 = extract<39:32>(v3626)
  t415 = extract<31:24>(v3626)
  t416 = extract<23:16>(v3626)
  t417 = extract<15:8>(v3626)
  t418 = extract<63:56>(v3652)
  t419 = extract<55:48>(v3652)
  t420 = extract<47:40>(v3652)
  t421 = extract<39:32>(v3652)
  t422 = extract<31:24>(v3652)
  t423 = extract<23:16>(v3652)
  t424 = extract<15:8>(v3652)
  t425 = extract<63:56>(v4627)
  t426 = extract<55:48>(v4627)
  t427 = extract<47:40>(v4627)
  t428 = extract<39:32>(v4627)
  t429 = extract<31:24>(v4627)
  t430 = extract<23:16>(v4627)
  t431 = extract<15:8>(v4627)
  t432 = (v4960 - v4967)
  t433 = (extract<31:0>(v4999) & extract<31:0>(v4886))
  t434 = extract<63:56>(v5002)
  t435 = extract<55:48>(v5002)
  t436 = extract<47:40>(v5002)
  t437 = extract<39:32>(v5002)
  t438 = extract<31:24>(v5001)
  t439 = extract<23:16>(v5001)
  t440 = extract<15:8>(v5001)
  t441 = (extract<31:0>(v5661) ^ extract<31:0>(v5683))
  t442 = (0x4ddd63bb * v5728)
  t443 = (extract<31:0>(v5699) ^ extract<31:0>(v5721))
  t444 = (0x39dcb891 * v5741)
  t445 = (v5751 ^ v5736)
  t446 = (v5756 ^ 0x77b5266e)
  t447 = (v5766 + 0xfa838eef)
  t448 = (0xffff & v5774)
  t449 = (v5774 >> 0x10)
  t450 = (v5756 ^ 0xff7b7eef)
  t451 = (v5838 + 0xcd614b22)
  t452 = extract<31:0>((v5849 + v5123))
  t453 = (v5848 & 0xef935f02)
  t454 = (v5866 + v5866)
  t455 = (v5863 - v5874)
  t456 = extract<31:24>(v5938)
  t457 = extract<23:16>(v5938)
  t458 = extract<15:8>(v5938)
  t459 = (v5938 & 0x3ff)
  t460 = (v5848 & 0x3ff)
  t461 = extract<31:24>(v5966)
  t462 = extract<23:16>(v5966)
  t463 = extract<15:8>(v5966)
  t464 = extract<7:0>(v5966)
  t465 = (v5863 & 0x3ff)
  t466 = (v5885 & 0x3ff)
  t467 = (v5938 >> 0xa)
  t468 = (v6026 & 0x3ff)
  t469 = (0x302 - extract<15:0>(v5983))
  t470 = (0x3be4d7 + v6026)
  t471 = (v5966 >> 0x9)
  t472 = extract<63:56>(v6158)
  t473 = extract<55:48>(v6158)
  t474 = extract<47:40>(v6158)
  t475 = extract<39:32>(v6158)
  t476 = extract<31:24>(v6026)
  t477 = extract<23:16>(v6026)
  t478 = extract<15:8>(v6026)
  t479 = extract<31:0>((v6151 + (v6158 * 0x2)))
  t480 = (v6177 & 0x77c9af)
  t481 = (v6117 + extract<31:0>(v6079))
  t482 = (v6196 & 0x3ff)
  t483 = (extract<15:0>(v5991) - extract<15:0>(v5983))
  t484 = extract<31:0>(v6242)
  t485 = (v6180 + extract<31:0>(v6242))
  t486 = (v6196 - v6251)
  t487 = (v6260 << 0xa)
  t488 = (v6271 | v5991)
  t489 = (v6260 & 0x3ff)
  t490 = extract<31:24>(v6289)
  t491 = extract<23:16>(v6289)
  t492 = extract<15:8>(v6289)
  t493 = extract<7:0>(v6289)
  t494 = (v5938 >> 0x14)
  t495 = (v6331 & 0x3ff)
  t496 = extract<31:24>(v6341)
  t497 = extract<23:16>(v6341)
  t498 = extract<15:8>(v6341)
  t499 = extract<7:0>(v6341)
  t500 = (0xd7 - extract<15:0>(v6209))
  t501 = extract<31:0>(v6444)
  t502 = (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0)
  t503 = (v6026 + extract<31:0>(v6458))
  t504 = (v6460 & 0x3ff)
  t505 = extract<63:56>(v6495)
  t506 = extract<55:48>(v6495)
  t507 = extract<47:40>(v6495)
  t508 = extract<39:32>(v6495)
  t509 = extract<31:24>(v6331)
  t510 = extract<23:16>(v6331)
  t511 = extract<15:8>(v6331)
  t512 = (v6219 >> 0x9)
  t513 = extract<31:0>((v6515 + (v6495 * 0x2)))
  t514 = (v6522 & 0x1df2)
  t515 = extract<31:0>(v6483)
  t516 = (v6533 & extract<31:0>(v6458))
  t517 = (v6536 | v6446)
  t518 = (0xef9 + v6331)
  t519 = (v6564 + v6544)
  t520 = (v6573 & 0x3ff)
  t521 = (extract<15:0>(v6289) - extract<15:0>(v6209))
  t522 = (v6251 & 0x3ff)
  t523 = extract<31:0>(v6625)
  t524 = (v6627 & extract<31:0>(v6242))
  t525 = (v6630 | extract<31:0>(v6609))
  t526 = (v6638 + v6525)
  t527 = (v6573 - v6646)
  t528 = (0x3ff & v6655)
  t529 = extract<31:24>(v6664)
  t530 = extract<23:16>(v6664)
  t531 = extract<15:8>(v6664)
  t532 = extract<7:0>(v6664)
  t533 = (v6655 << 0x14)
  t534 = (v6279 & 0xfffff)
  t535 = (v6689 | v6679)
  t536 = extract<31:24>((v5938 >> 0x1e))
  t537 = extract<23:16>((v5938 >> 0x1e))
  t538 = extract<15:8>((v5938 >> 0x1e))
  t539 = (v5938 >> 0x1e)
  t540 = (0x2f9 - extract<15:0>(v6584))
  t541 = (v6544 + v6331)
  t542 = (v6811 & 0x3ff)
  t543 = (v6556 >> 0x9)
  t544 = extract<31:0>((v6844 + v6844))
  t545 = (extract<15:0>(v6664) - extract<15:0>(v6584))
  t546 = (v6646 & 0x3ff)
  t547 = (((0x3 + v6720) + ((((v6825 == 1) ? 0x1 : 0x0) & ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) | (((v6481 == 1) ? 0x1 : 0x0) & v6089))) | (((~(v6786) & ~(v6790)) == 1) ? 0x1 : 0x0))) - (((((v6933 == 1) ? 0x1 : 0x0) & ((((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0) | (((v6623 == 1) ? 0x1 : 0x0) & v6248))) | (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6852) | extract<7:0>((v6844 + v6844))) & 0x7)))
  t548 = zext<?>(v6983)
  t549 = (v6984 << 0x1e)
  t550 = (v6697 & 0x3fffffff)
  t551 = (v6997 | v6987)
  t552 = (0x38ed0 - v7005)
  t553 = (v7176 + 0xebb00000)
  t554 = extract<31:24>(v7005)
  t555 = extract<23:16>(v7005)
  t556 = extract<15:8>(v7005)
  t557 = extract<63:56>(v8499)
  t558 = extract<55:48>(v8499)
  t559 = extract<47:40>(v8499)
  t560 = extract<39:32>(v8499)
  t561 = extract<31:24>(v8499)
  t562 = extract<23:16>(v8499)
  t563 = extract<15:8>(v8499)
  t564 = (v8761 - v8768)
  t565 = (extract<31:0>(v8800) & extract<31:0>(v8695))
  t566 = extract<63:56>(v8803)
  t567 = extract<55:48>(v8803)
  t568 = extract<47:40>(v8803)
  t569 = extract<39:32>(v8803)
  t570 = extract<31:24>(v8802)
  t571 = extract<23:16>(v8802)
  t572 = extract<15:8>(v8802)
  t573 = extract<63:56>(v9937)
  t574 = extract<55:48>(v9937)
  t575 = extract<47:40>(v9937)
  t576 = extract<39:32>(v9937)
  t577 = extract<31:24>(v9937)
  t578 = extract<23:16>(v9937)
  t579 = extract<15:8>(v9937)
  t580 = extract<63:56>(v10013)
  t581 = extract<55:48>(v10013)
  t582 = extract<47:40>(v10013)
  t583 = extract<39:32>(v10013)
  t584 = extract<31:24>(v10013)
  t585 = extract<23:16>(v10013)
  t586 = extract<15:8>(v10013)
  t587 = extract<63:56>(v10088)
  t588 = extract<55:48>(v10088)
  t589 = extract<47:40>(v10088)
  t590 = extract<39:32>(v10088)
  t591 = extract<31:24>(v10088)
  t592 = extract<23:16>(v10088)
  t593 = extract<15:8>(v10088)
  t594 = extract<63:56>(v10152)
  t595 = extract<55:48>(v10152)
  t596 = extract<47:40>(v10152)
  t597 = extract<39:32>(v10152)
  t598 = extract<31:24>(v10152)
  t599 = extract<23:16>(v10152)
  t600 = extract<15:8>(v10152)
  t601 = extract<63:56>(v10225)
  t602 = extract<55:48>(v10225)
  t603 = extract<47:40>(v10225)
  t604 = extract<39:32>(v10225)
  t605 = extract<31:24>(v10225)
  t606 = extract<23:16>(v10225)
  t607 = extract<15:8>(v10225)
  t608 = (v6026 << 0xa)
  t609 = (v10246 + v5966)
  t610 = (v10254 & 0xfffff)
  t611 = (v6331 << 0x14)
  t612 = (v10265 | v10275)
  t613 = (v10283 & 0x3fffffff)
  t614 = zext<?>(v6871)
  t615 = (v10301 << 0x1e)
  t616 = (v10293 | v10304)
  t617 = extract<63:56>(v10313)
  t618 = extract<55:48>(v10313)
  t619 = extract<47:40>(v10313)
  t620 = extract<39:32>(v10313)
  t621 = extract<31:24>(v10312)
  t622 = extract<23:16>(v10312)
  t623 = extract<15:8>(v10312)
  t624 = extract<63:56>(v11057)
  t625 = extract<55:48>(v11057)
  t626 = extract<47:40>(v11057)
  t627 = extract<39:32>(v11057)
  t628 = extract<31:24>(v11057)
  t629 = extract<23:16>(v11057)
  t630 = extract<15:8>(v11057)
  t631 = extract<63:56>(v11130)
  t632 = extract<55:48>(v11130)
  t633 = extract<47:40>(v11130)
  t634 = extract<39:32>(v11130)
  t635 = extract<31:24>(v11130)
  t636 = extract<23:16>(v11130)
  t637 = extract<15:8>(v11130)
  t638 = extract<63:56>(v11161)
  t639 = extract<55:48>(v11161)
  t640 = extract<47:40>(v11161)
  t641 = extract<39:32>(v11161)
  t642 = extract<31:24>(v11161)
  t643 = extract<23:16>(v11161)
  t644 = extract<15:8>(v11161)
  t645 = extract<63:56>(v11478)
  t646 = extract<55:48>(v11478)
  t647 = extract<47:40>(v11478)
  t648 = extract<39:32>(v11478)
  t649 = extract<31:24>(v11478)
  t650 = extract<23:16>(v11478)
  t651 = extract<15:8>(v11478)
  t652 = extract<63:56>(v11468)
  t653 = extract<55:48>(v11468)
  t654 = extract<47:40>(v11468)
  t655 = extract<39:32>(v11468)
  t656 = extract<31:24>(v11468)
  t657 = extract<23:16>(v11468)
  t658 = extract<15:8>(v11468)
  t659 = extract<63:56>(v11638)
  t660 = extract<55:48>(v11638)
  t661 = extract<47:40>(v11638)
  t662 = extract<39:32>(v11638)
  t663 = extract<31:24>(v11638)
  t664 = extract<23:16>(v11638)
  t665 = extract<15:8>(v11638)
  t666 = extract<63:56>(v11754)
  t667 = extract<55:48>(v11754)
  t668 = extract<47:40>(v11754)
  t669 = extract<39:32>(v11754)
  t670 = extract<31:24>(v11754)
  t671 = extract<23:16>(v11754)
  t672 = extract<15:8>(v11754)
  t673 = extract<63:56>(v11893)
  t674 = extract<55:48>(v11893)
  t675 = extract<47:40>(v11893)
  t676 = extract<39:32>(v11893)
  t677 = extract<31:24>(v11893)
  t678 = extract<23:16>(v11893)
  t679 = extract<15:8>(v11893)
  t680 = extract<63:56>(v11942)
  t681 = extract<55:48>(v11942)
  t682 = extract<47:40>(v11942)
  t683 = extract<39:32>(v11942)
  t684 = extract<31:24>(v11942)
  t685 = extract<23:16>(v11942)
  t686 = extract<15:8>(v11942)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414086cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414ad33d: mov rbp, rsp
    rbp = v2770;

    // 0x1414ad347: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1414ad34f: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1414ad357: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1414ad37e: mov r8, rdx
    r8 = v2824;

    // 0x1414ad38f: mov rdx, rcx
    rdx = v2841;

    // 0x1414ad3a2: imul rsi, r8
    rsi = v2861;

    // 0x1414ad3cb: imul rsi, rdi
    rsi = t1;

    // 0x1414ad3cf: mov r11, rsi
    r11 = v2922;

    // 0x1414ad3d9: mov r8, rdi
    r8 = v2794;

    // 0x1414ad407: mov rbx, rdi
    rbx = v2983;

    // 0x1414ad449: imul rsi, r8
    rsi = t2;

    // 0x1414ad44d: add rsi, rcx
    rsi = t3;

    // 0x1414ad450: sub rsi, rdx
    rsi = t4;

    // 0x1414ad45d: add rcx, rsi
    rcx = t5;

    // 0x1414ad460: mov rsi, rdi
    rsi = v3045;

    // 0x1414ad463: or rsi, rbx
    rsi = v3090;

    // 0x1414ad466: imul rcx, rsi
    rcx = v3082;

    // 0x1414ad46d: add rdx, r11
    rdx = t6;

    // 0x1414ad470: add rdx, rcx
    rdx = t7;

    // 0x1414ad473: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1414ad59c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1414ad5a7: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1414ad5b3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414ad5cb: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1414ad5d7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1414ad5e6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414ad631: mov r13, qword ptr [rbp - 0x50]
    r13 = v2796;

    // 0x1414ad6cb: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2792;

    // 0x1414ad6f3: mov r15, r9
    r15 = v3900;

    // 0x1414ad771: mov r12, rdi
    r12 = v4021;

    // 0x1414ad774: mov r9, qword ptr [rbp - 0x48]
    r9 = v2983;

    // 0x1414ad77c: mov rsi, r10
    rsi = v3710;

    // 0x1414ad796: mov r10, r9
    r10 = v4031;

    // 0x1414ad7b4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3803;

    // 0x1414ad7c0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3841;

    // 0x1414ad81a: mov r11, r13
    r11 = v3701;

    // 0x1414ad83b: mov rdx, rdi
    rdx = v4056;

    // 0x1414ad898: mov rdx, rcx
    rdx = v4398;

    // 0x1414ad8ce: mov r14, qword ptr [rbp - 0x38]
    r14 = v2792;

    // 0x1414ad8f6: mov r11, qword ptr [rbp - 0x88]
    r11 = v2922;

    // 0x1414ad8fd: mov rdx, r11
    rdx = v4540;

    // 0x1414ad900: xor rdx, rax
    rdx = t8;

    // 0x1414ad903: imul rdx, rax
    rdx = t9;

    // 0x1414ad907: mov rcx, rdx
    rcx = v4551;

    // 0x1414ad90a: shr rcx, 0x3c
    rcx = t10;

    // 0x1414ad90e: mov r14, rdx
    r14 = v4551;

    // 0x1414ad911: shr r14, 0x20
    r14 = t11;

    // 0x1414ad915: shr r14, cl
    r14 = t12;

    // 0x1414ad922: mov r9, r11
    r9 = v4540;

    // 0x1414ad925: xor r9, rdi
    r9 = t13;

    // 0x1414ad928: imul r9, rdi
    r9 = t14;

    // 0x1414ad92c: mov rcx, r9
    rcx = v4591;

    // 0x1414ad92f: shr rcx, 0x3c
    rcx = t15;

    // 0x1414ad933: mov rbx, r9
    rbx = v4591;

    // 0x1414ad936: shr rbx, 0x20
    rbx = t16;

    // 0x1414ad93a: shr rbx, cl
    rbx = t17;

    // 0x1414ad93d: xor r14, rdx
    r14 = t18;

    // 0x1414ad940: imul r14, rax
    r14 = t19;

    // 0x1414ad944: xor rbx, r9
    rbx = t20;

    // 0x1414ad947: imul rbx, rdi
    rbx = t21;

    // 0x1414ad959: xor rbx, r14
    rbx = t22;

    // 0x1414ad968: xor r8, rbx
    r8 = t23;

    // 0x1414ad96b: mov rax, qword ptr [rbp - 0x18]
    rax = v4108;

    // 0x1414ad972: mov rax, qword ptr [rbp - 0x28]
    rax = v4125;

    // 0x1414ad980: mov rax, qword ptr [rbp - 0x80]
    rax = v4140;

    // 0x1414ad98e: mov rax, qword ptr [rbp - 0x108]
    rax = v4155;

    // 0x1414ad99c: mov rdx, rdi
    rdx = v4649;

    // 0x1414ad99f: setne cl
    rcx = t24;

    // 0x1414ad9b3: mov rax, r11
    rax = v4540;

    // 0x1414ad9b6: mov rdi, r11
    rdi = v4540;

    // 0x1414ad9b9: xor rdi, rsi
    rdi = t25;

    // 0x1414ad9bc: imul rdi, rsi
    rdi = t26;

    // 0x1414ad9c0: mov rcx, rdi
    rcx = v4759;

    // 0x1414ad9c3: shr rcx, 0x3c
    rcx = t27;

    // 0x1414ad9c7: mov r9, rdi
    r9 = v4759;

    // 0x1414ad9ca: shr r9, 0x20
    r9 = t28;

    // 0x1414ad9ce: shr r9, cl
    r9 = t29;

    // 0x1414ad9d1: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4207;

    // 0x1414ad9d8: mov r11, qword ptr [rbp - 0x58]
    r11 = v4170;

    // 0x1414ad9e0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4226;

    // 0x1414ad9eb: mov r11, rdx
    r11 = v4731;

    // 0x1414ad9ee: xor r9, rdi
    r9 = t30;

    // 0x1414ad9f1: imul r9, rsi
    r9 = t31;

    // 0x1414ad9fc: xor r9, r14
    r9 = t32;

    // 0x1414ada0b: xor rcx, r9
    rcx = t33;

    // 0x1414ada0e: setne dl
    rdx = t34;

    // 0x1414ada1a: or rcx, r8
    rcx = t35;

    // 0x1414ada1d: sete dl
    rdx = t36;

    // 0x1414ada2a: mov rdi, rax
    rdi = v4748;

    // 0x1414ada2d: xor rdi, r8
    rdi = t37;

    // 0x1414ada30: imul rdi, r8
    rdi = t38;

    // 0x1414ada34: mov rcx, rdi
    rcx = v4899;

    // 0x1414ada37: shr rcx, 0x3c
    rcx = t39;

    // 0x1414ada3b: mov r9, rdi
    r9 = v4899;

    // 0x1414ada3e: shr r9, 0x20
    r9 = t40;

    // 0x1414ada42: shr r9, cl
    r9 = t41;

    // 0x1414ada45: mov rax, qword ptr [rbp - 0xf8]
    rax = v4427;

    // 0x1414ada56: mov rax, qword ptr [rbp - 0x60]
    rax = v4258;

    // 0x1414ada5e: xor r9, rdi
    r9 = t42;

    // 0x1414ada61: imul r9, r8
    r9 = t43;

    // 0x1414ada65: xor r9, r14
    r9 = t44;

    // 0x1414ada77: setne cl
    rcx = t45;

    // 0x1414ada86: sete al
    rax = t46;

    // 0x1414ada89: and eax, edx
    rax = t47;

    // 0x1414ada8f: imul r12, rax
    r12 = t48;

    // 0x1414ada93: add r12, r15
    r12 = t49;

    // 0x1414adaa5: mov r13, qword ptr [rbp - 0x50]
    r13 = v2796;

    // 0x1414adaac: mov r9, qword ptr [rbp - 0x30]
    r9 = v3862;

    // 0x1414adab3: sub rax, r12
    rax = v5049;

    // 0x1414adae0: mov rsi, rdx
    rsi = v5094;

    // 0x1414adae3: mov r15, qword ptr [rbp - 0x48]
    r15 = v2983;

    // 0x1414adaeb: lea rax, [r12 + r11]
    rax = v4812;

    // 0x1414adb03: mov r11, rbx
    r11 = v4684;

    // 0x1414adb6e: mov r11, r9
    r11 = v5047;

    // 0x1414adb7e: mov rsi, rcx
    rsi = v5323;

    // 0x1414adb81: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4688;

    // 0x1414adb8a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4039;

    // 0x1414adb96: mov r9, rdi
    r9 = v5333;

    // 0x1414adb99: mov r8, rcx
    r8 = v5337;

    // 0x1414adbb8: mov r10, r8
    r10 = v5403;

    // 0x1414adc35: mov rbx, r10
    rbx = v5601;

    // 0x1414adc48: sub rax, r12
    rax = v5620;

    // 0x1414adc58: mov r11, rcx
    r11 = v5638;

    // 0x1414adc65: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2922;

    // 0x1414adc6c: mov rdx, rdi
    rdx = v5650;

    // 0x1414adc6f: xor rdx, rax
    rdx = t50;

    // 0x1414adc72: imul rdx, rax
    rdx = t51;

    // 0x1414adc76: mov rcx, rdx
    rcx = v5661;

    // 0x1414adc79: shr rcx, 0x3c
    rcx = t52;

    // 0x1414adc7d: mov rsi, rdx
    rsi = v5661;

    // 0x1414adc80: shr rsi, 0x20
    rsi = t53;

    // 0x1414adc84: shr rsi, cl
    rsi = t54;

    // 0x1414adc91: xor rdi, r9
    rdi = t55;

    // 0x1414adc94: imul rdi, r9
    rdi = t56;

    // 0x1414adc98: mov rcx, rdi
    rcx = v5699;

    // 0x1414adc9b: shr rcx, 0x3c
    rcx = t57;

    // 0x1414adc9f: mov r8, rdi
    r8 = v5699;

    // 0x1414adca2: shr r8, 0x20
    r8 = t58;

    // 0x1414adca6: shr r8, cl
    r8 = t59;

    // 0x1414adca9: xor edx, esi
    rdx = t60;

    // 0x1414adcab: imul eax, edx
    rax = t61;

    // 0x1414adcae: xor edi, r8d
    rdi = t62;

    // 0x1414adcb1: mov rdx, r9
    rdx = v5690;

    // 0x1414adcb4: imul edx, edi
    rdx = t63;

    // 0x1414adcb7: xor edx, eax
    rdx = t64;

    // 0x1414adcb9: mov eax, edx
    rax = t64;

    // 0x1414adcbb: xor edx, 0x77b5266e
    rdx = t65;

    // 0x1414adcc1: add edx, 0xfa838eef
    rdx = t66;

    // 0x1414adccc: and ecx, edx
    rcx = t67;

    // 0x1414adcd8: shr edx, 0x10
    rdx = t68;

    // 0x1414adce6: xor eax, 0xff7b7eef
    rax = t69;

    // 0x1414adceb: lea ecx, [rax + rdx]
    rcx = t69;

    // 0x1414adcee: add ecx, 0xcd614b22
    rcx = t70;

    // 0x1414adcf4: mov r13, rdx
    r13 = v5830;

    // 0x1414adcf7: mov esi, ecx
    rsi = t70;

    // 0x1414adcf9: mov r12, r14
    r12 = v5123;

    // 0x1414adcfc: lea edx, [rcx + r14]
    rdx = t71;

    // 0x1414add00: and ecx, r12d
    rcx = t72;

    // 0x1414add03: add ecx, ecx
    rcx = t73;

    // 0x1414add05: mov r10d, edx
    r10 = t71;

    // 0x1414add08: sub edx, ecx
    rdx = t74;

    // 0x1414add2b: add eax, 0xcd614b22
    rax = t75;

    // 0x1414add30: mov ebx, eax
    rbx = t75;

    // 0x1414add32: mov r8d, eax
    r8 = t75;

    // 0x1414add38: and ebx, r9d
    rbx = t76;

    // 0x1414add3b: and esi, r9d
    rsi = t77;

    // 0x1414add3e: mov r11d, esi
    r11 = t77;

    // 0x1414add47: and r10d, r9d
    r10 = t78;

    // 0x1414add4a: and edx, r9d
    rdx = t79;

    // 0x1414add50: mov r15, r14
    r15 = v5123;

    // 0x1414add5e: shr r8d, 0xa
    r8 = t80;

    // 0x1414add62: mov r12d, r8d
    r12 = t80;

    // 0x1414add65: and r12d, r9d
    r12 = t81;

    // 0x1414add79: seta al
    rax = t82;

    // 0x1414add8a: add r8d, r9d
    r8 = t80;

    // 0x1414add8d: add ecx, r8d
    rcx = t83;

    // 0x1414add90: mov r14, r8
    r14 = v6109;

    // 0x1414add9d: mov r8d, r11d
    r8 = t77;

    // 0x1414adda0: shr r8d, 9
    r8 = t84;

    // 0x1414adda4: add r14d, esi
    r14 = t80;

    // 0x1414addab: lea ebx, [r8 + r14*2]
    rbx = t85;

    // 0x1414addaf: and ebx, edi
    rbx = t86;

    // 0x1414addb1: add ecx, esi
    rcx = t83;

    // 0x1414addb3: add ecx, eax
    rcx = t87;

    // 0x1414addb5: mov r8d, ecx
    r8 = t87;

    // 0x1414addbe: and r8d, r11d
    r8 = t88;

    // 0x1414addc1: mov edi, r14d
    rdi = t80;

    // 0x1414addc4: and edi, r11d
    rdi = t89;

    // 0x1414addcd: seta al
    rax = t90;

    // 0x1414addd3: add ebx, eax
    rbx = t91;

    // 0x1414addd5: sub ecx, ebx
    rcx = t92;

    // 0x1414addd7: mov r10d, ecx
    r10 = t92;

    // 0x1414addda: shl ecx, 0xa
    rcx = t93;

    // 0x1414adddd: or ecx, edx
    rcx = t94;

    // 0x1414adde4: and r10d, eax
    r10 = t95;

    // 0x1414ade00: mov edx, dword ptr [rbp - 0x10]
    rdx = t75;

    // 0x1414ade03: shr edx, 0x14
    rdx = t96;

    // 0x1414ade06: mov r11d, edx
    r11 = t96;

    // 0x1414ade09: and r11d, eax
    r11 = t97;

    // 0x1414ade4c: seta al
    rax = t98;

    // 0x1414ade4f: mov r9d, eax
    r9 = t99;

    // 0x1414ade58: mov rax, qword ptr [rbp - 0x18]
    rax = v6158;

    // 0x1414ade5c: mov r12, qword ptr [rbp - 0x58]
    r12 = v6079;

    // 0x1414ade60: add eax, r12d
    rax = t100;

    // 0x1414ade6a: sete sil
    rsi = t101;

    // 0x1414ade71: mov r15, rdx
    r15 = v6332;

    // 0x1414ade74: add r15d, r11d
    r15 = t96;

    // 0x1414ade7b: shr edi, 9
    rdi = t102;

    // 0x1414ade7e: lea edx, [rdi + r15*2]
    rdx = t103;

    // 0x1414ade82: and edx, dword ptr [rbp - 0x1c]
    rdx = t104;

    // 0x1414ade85: mov eax, esi
    rax = t105;

    // 0x1414ade87: and eax, r12d
    rax = t106;

    // 0x1414ade8a: or eax, r9d
    rax = t107;

    // 0x1414ade8d: mov r12d, r15d
    r12 = t96;

    // 0x1414ade95: and r12d, edi
    r12 = t108;

    // 0x1414ade98: add r10d, r15d
    r10 = t109;

    // 0x1414ade9b: add r10d, eax
    r10 = t110;

    // 0x1414ade9e: mov r15d, r10d
    r15 = t110;

    // 0x1414adea1: and r15d, edi
    r15 = t111;

    // 0x1414adeb4: seta dil
    rdi = t112;

    // 0x1414adec1: sete r8b
    r8 = t113;

    // 0x1414adec5: mov ebx, r8d
    rbx = t114;

    // 0x1414adec8: and ebx, dword ptr [rbp - 0x30]
    rbx = t115;

    // 0x1414adecb: or ebx, edi
    rbx = t116;

    // 0x1414adecd: add ebx, edx
    rbx = t117;

    // 0x1414adecf: sub r10d, ebx
    r10 = t118;

    // 0x1414aded2: and r9d, r10d
    r9 = t119;

    // 0x1414aded9: shl r10d, 0x14
    r10 = t120;

    // 0x1414adee2: and ecx, edx
    rcx = t121;

    // 0x1414adee4: or ecx, r10d
    rcx = t122;

    // 0x1414adee7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6001;

    // 0x1414adef6: mov r9, qword ptr [rbp - 0x70]
    r9 = v5857;

    // 0x1414adf2c: seta dl
    rdx = t123;

    // 0x1414adf2f: and sil, byte ptr [rbp - 0x58]
    rsi = t124;

    // 0x1414adf33: mov r14d, dword ptr [rbp - 0x12c]
    r14 = t125;

    // 0x1414adf3a: or r14b, sil
    r14 = t126;

    // 0x1414adf3d: add eax, dword ptr [rbp - 0x68]
    rax = t127;

    // 0x1414adf45: sete al
    rax = t128;

    // 0x1414adf48: and al, r14b
    rax = t129;

    // 0x1414adf4b: add r9b, byte ptr [rbp - 0x10]
    r9 = t130;

    // 0x1414adf4f: add r9b, r11b
    r9 = t130;

    // 0x1414adf52: shr r12d, 9
    r12 = t131;

    // 0x1414adf56: lea esi, [r9 + r9]
    rsi = t132;

    // 0x1414adf5e: or r12b, sil
    r12 = t133;

    // 0x1414adf61: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6001;

    // 0x1414adf68: and r12b, sil
    r12 = t134;

    // 0x1414adf6b: or al, dl
    rax = t135;

    // 0x1414adf72: seta dl
    rdx = t136;

    // 0x1414adf75: and r8b, byte ptr [rbp - 0x30]
    r8 = t137;

    // 0x1414adf79: or dil, r8b
    rdi = t138;

    // 0x1414adf82: sete bl
    rbx = t139;

    // 0x1414adf85: and bl, dil
    rbx = t140;

    // 0x1414adf88: or bl, dl
    rbx = t141;

    // 0x1414adf8a: add bl, r12b
    rbx = t142;

    // 0x1414adf8d: add r10b, r9b
    r10 = t143;

    // 0x1414adf90: add r10b, al
    r10 = t144;

    // 0x1414adf93: sub r10b, bl
    r10 = t145;

    // 0x1414adf96: movzx eax, r10b
    rax = t146;

    // 0x1414adf9a: shl eax, 0x1e
    rax = t147;

    // 0x1414adfa2: and ecx, edx
    rcx = t148;

    // 0x1414adfa4: or ecx, eax
    rcx = t149;

    // 0x1414adfa6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4718;

    // 0x1414adff8: sub r8d, ecx
    r8 = t150;

    // 0x1414adffb: add r8d, 0xebb00000
    r8 = t151;

    // 0x1414ae002: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2983;

    // 0x1414ae00a: add r8d, ecx
    r8 = t149;

    // 0x1414ae01b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x1414ae060: imul r8, qword ptr [rbp - 0x78]
    r8 = v7245;

    // 0x1414ae072: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2792;

    // 0x1414ae079: mov rcx, rax
    rcx = v7304;

    // 0x1414ae089: imul rdx, qword ptr [rbp - 0x28]
    rdx = t152;

    // 0x1414ae08e: add rax, rdx
    rax = t153;

    // 0x1414ae0a6: sub rcx, rax
    rcx = v7349;

    // 0x1414ae0b9: add r8, rax
    r8 = v7375;

    // 0x1414ae0c0: add r8, rdx
    r8 = v7383;

    // 0x1414ae0cf: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3127;

    // 0x1414ae0d6: mov rdx, rcx
    rdx = v7416;

    // 0x1414ae0e0: mov r15, rcx
    r15 = v7416;

    // 0x1414ae102: mov r12, r10
    r12 = v7474;

    // 0x1414ae114: add r12, rax
    r12 = v7487;

    // 0x1414ae11e: mov r11, rsi
    r11 = v7510;

    // 0x1414ae125: add r11, r12
    r11 = v7502;

    // 0x1414ae139: mov r14, r11
    r14 = v7523;

    // 0x1414ae170: mov rdx, r14
    rdx = v7553;

    // 0x1414ae1c2: mov rax, rcx
    rax = v7416;

    // 0x1414ae1d9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7533;

    // 0x1414ae20f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5167;

    // 0x1414ae28c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2796;

    // 0x1414ae2c5: btr r9, 0x3f
    r9 = v8038;

    // 0x1414ae2d1: mov rax, qword ptr [rbp - 0x160]
    rax = v3639;

    // 0x1414ae2d8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7456;

    // 0x1414ae2f0: mov r11, qword ptr [rbp - 0x78]
    r11 = v2824;

    // 0x1414ae2f4: imul rax, r11
    rax = v8193;

    // 0x1414ae318: mov r14, qword ptr [rbp - 0x40]
    r14 = v3015;

    // 0x1414ae32d: mov r12, rbx
    r12 = v8052;

    // 0x1414ae333: sub rdi, rsi
    rdi = v8259;

    // 0x1414ae349: add rax, rsi
    rax = v8293;

    // 0x1414ae359: mov rdi, rcx
    rdi = v8311;

    // 0x1414ae366: mov r9, qword ptr [rbp - 0x148]
    r9 = v3600;

    // 0x1414ae36d: mov r8, r9
    r8 = v8323;

    // 0x1414ae370: xor r8, rax
    r8 = t154;

    // 0x1414ae373: imul r8, rax
    r8 = t155;

    // 0x1414ae377: mov rcx, r8
    rcx = v8334;

    // 0x1414ae37a: shr rcx, 0x3c
    rcx = t156;

    // 0x1414ae37e: mov rsi, r8
    rsi = v8334;

    // 0x1414ae381: shr rsi, 0x20
    rsi = t157;

    // 0x1414ae385: shr rsi, cl
    rsi = t158;

    // 0x1414ae38d: add rdi, rdx
    rdi = v8319;

    // 0x1414ae397: xor rsi, r8
    rsi = t159;

    // 0x1414ae39a: imul rsi, rax
    rsi = t160;

    // 0x1414ae3a8: mov rdx, r9
    rdx = v8323;

    // 0x1414ae3ab: xor rdx, rax
    rdx = t161;

    // 0x1414ae3ae: imul rdx, rax
    rdx = t162;

    // 0x1414ae3b2: mov rcx, rdx
    rcx = v8408;

    // 0x1414ae3b5: shr rcx, 0x3c
    rcx = t163;

    // 0x1414ae3b9: mov r15, rdx
    r15 = v8408;

    // 0x1414ae3bc: shr r15, 0x20
    r15 = t164;

    // 0x1414ae3c0: shr r15, cl
    r15 = t165;

    // 0x1414ae3cd: mov rbx, r9
    rbx = v8323;

    // 0x1414ae3d0: xor r9, r8
    r9 = t166;

    // 0x1414ae3d3: imul r9, r8
    r9 = t167;

    // 0x1414ae3d7: mov rcx, r9
    rcx = v8448;

    // 0x1414ae3da: shr rcx, 0x3c
    rcx = t168;

    // 0x1414ae3de: mov r10, r9
    r10 = v8448;

    // 0x1414ae3e1: shr r10, 0x20
    r10 = t169;

    // 0x1414ae3e5: shr r10, cl
    r10 = t170;

    // 0x1414ae3e8: xor r15, rdx
    r15 = t171;

    // 0x1414ae3eb: imul r15, rax
    r15 = t172;

    // 0x1414ae3ef: xor r10, r9
    r10 = t173;

    // 0x1414ae3f2: imul r10, r8
    r10 = t174;

    // 0x1414ae3f6: xor r15, rsi
    r15 = t175;

    // 0x1414ae407: add rax, r15
    rax = t176;

    // 0x1414ae40a: xor r10, rsi
    r10 = t177;

    // 0x1414ae419: xor r8, r10
    r8 = t178;

    // 0x1414ae41c: setne cl
    rcx = t179;

    // 0x1414ae42d: mov r9, rbx
    r9 = v8439;

    // 0x1414ae430: xor r9, rdx
    r9 = t180;

    // 0x1414ae433: imul r9, rdx
    r9 = t181;

    // 0x1414ae437: mov rcx, r9
    rcx = v8574;

    // 0x1414ae43a: shr rcx, 0x3c
    rcx = t182;

    // 0x1414ae43e: mov r10, r9
    r10 = v8574;

    // 0x1414ae441: shr r10, 0x20
    r10 = t183;

    // 0x1414ae445: shr r10, cl
    r10 = t184;

    // 0x1414ae448: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5551;

    // 0x1414ae44f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5894;

    // 0x1414ae466: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5413;

    // 0x1414ae472: xor r10, r9
    r10 = t185;

    // 0x1414ae475: imul r10, rdx
    r10 = t186;

    // 0x1414ae479: xor r10, rsi
    r10 = t187;

    // 0x1414ae488: xor rcx, r10
    rcx = t188;

    // 0x1414ae48b: setne dl
    rdx = t189;

    // 0x1414ae494: or rcx, r8
    rcx = t190;

    // 0x1414ae497: sete dl
    rdx = t191;

    // 0x1414ae4a4: mov r9, rbx
    r9 = v8439;

    // 0x1414ae4a7: xor r9, r8
    r9 = t192;

    // 0x1414ae4aa: imul r9, r8
    r9 = t193;

    // 0x1414ae4ae: mov rcx, r9
    rcx = v8708;

    // 0x1414ae4b1: shr rcx, 0x3c
    rcx = t194;

    // 0x1414ae4b5: mov r10, r9
    r10 = v8708;

    // 0x1414ae4b8: shr r10, 0x20
    r10 = t195;

    // 0x1414ae4bc: shr r10, cl
    r10 = t196;

    // 0x1414ae4bf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5110;

    // 0x1414ae4c6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5912;

    // 0x1414ae4cd: mov edi, dword ptr [rbp - 0x10]
    rdi = t149;

    // 0x1414ae4d3: xor r10, r9
    r10 = t197;

    // 0x1414ae4d6: imul r10, r8
    r10 = t198;

    // 0x1414ae4da: xor r10, rsi
    r10 = t199;

    // 0x1414ae4ec: setne sil
    rsi = t200;

    // 0x1414ae4fc: sete cl
    rcx = t201;

    // 0x1414ae4ff: and ecx, edx
    rcx = t202;

    // 0x1414ae501: mov r13, rcx
    r13 = v8803;

    // 0x1414ae512: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3127;

    // 0x1414ae519: mov r8, rbx
    r8 = v8825;

    // 0x1414ae51c: xor r8, rsi
    r8 = v8823;

    // 0x1414ae523: mov rcx, r8
    rcx = v8836;

    // 0x1414ae52a: mov rdx, r8
    rdx = v8836;

    // 0x1414ae531: shr rdx, cl
    rdx = v8851;

    // 0x1414ae541: mov r10, rbx
    r10 = v8825;

    // 0x1414ae544: xor r10, r9
    r10 = v8872;

    // 0x1414ae54b: mov rcx, r10
    rcx = v8883;

    // 0x1414ae552: mov r8, r10
    r8 = v8883;

    // 0x1414ae574: mov r9, rbx
    r9 = v8825;

    // 0x1414ae577: mov r15, rbx
    r15 = v8825;

    // 0x1414ae57a: xor r9, rsi
    r9 = v8934;

    // 0x1414ae581: mov rcx, r9
    rcx = v8947;

    // 0x1414ae588: mov r10, r9
    r10 = v8947;

    // 0x1414ae5b6: imul rax, r13
    rax = t203;

    // 0x1414ae5ca: sub rsi, rax
    rsi = t204;

    // 0x1414ae5d8: imul rsi, r9
    rsi = v9027;

    // 0x1414ae5ec: mov r9, r15
    r9 = v8938;

    // 0x1414ae5ef: xor r9, r8
    r9 = v9061;

    // 0x1414ae5f6: mov rcx, r9
    rcx = v9072;

    // 0x1414ae5fd: mov r10, r9
    r10 = v9072;

    // 0x1414ae628: mov rdi, r8
    rdi = v9143;

    // 0x1414ae635: mov r10, r15
    r10 = v8938;

    // 0x1414ae638: xor r10, r9
    r10 = v9147;

    // 0x1414ae63f: mov rcx, r10
    rcx = v9158;

    // 0x1414ae646: mov r8, r10
    r8 = v9158;

    // 0x1414ae66a: add rsi, rax
    rsi = t205;

    // 0x1414ae66d: mov rax, r8
    rax = v9218;

    // 0x1414ae670: sub rax, rsi
    rax = t206;

    // 0x1414ae67d: add r8, rax
    r8 = t207;

    // 0x1414ae684: add r8, rsi
    r8 = v9236;

    // 0x1414ae691: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2922;

    // 0x1414ae698: xor rdx, rax
    rdx = t208;

    // 0x1414ae69b: imul rdx, rax
    rdx = t209;

    // 0x1414ae69f: mov rcx, rdx
    rcx = v9287;

    // 0x1414ae6a2: shr rcx, 0x3c
    rcx = t210;

    // 0x1414ae6a6: mov r10, rdx
    r10 = v9287;

    // 0x1414ae6a9: shr r10, 0x20
    r10 = t211;

    // 0x1414ae6ad: shr r10, cl
    r10 = t212;

    // 0x1414ae6b0: xor r10, rdx
    r10 = t213;

    // 0x1414ae6b3: imul r10, rax
    r10 = t214;

    // 0x1414ae6b7: xor r10, qword ptr [rbp - 0xf0]
    r10 = t215;

    // 0x1414ae6be: mov r9, qword ptr [rbp - 0x28]
    r9 = v5002;

    // 0x1414ae6c2: mov rax, r14
    rax = v8242;

    // 0x1414ae6d1: mov rdi, r12
    rdi = v8257;

    // 0x1414ae6de: sub rax, r8
    rax = t216;

    // 0x1414ae6eb: mov rsi, rax
    rsi = v9369;

    // 0x1414ae6f2: sub r10, r8
    r10 = t217;

    // 0x1414ae6f5: sub r10, rsi
    r10 = v9396;

    // 0x1414ae702: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4688;

    // 0x1414ae709: mov r15, r13
    r15 = v9414;

    // 0x1414ae713: mov rcx, r15
    rcx = v9425;

    // 0x1414ae71a: mov rbx, r15
    rbx = v9425;

    // 0x1414ae72e: add rdx, r10
    rdx = t218;

    // 0x1414ae742: mov r15, r13
    r15 = v9414;

    // 0x1414ae74c: mov rcx, r15
    rcx = v9486;

    // 0x1414ae753: mov r10, r15
    r10 = v9486;

    // 0x1414ae771: mov r15, r13
    r15 = v9414;

    // 0x1414ae77b: mov rcx, r15
    rcx = v9544;

    // 0x1414ae782: mov r12, r15
    r12 = v9544;

    // 0x1414ae7b7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2983;

    // 0x1414ae7be: sub rax, rsi
    rax = v9369;

    // 0x1414ae7c1: sub rax, rdx
    rax = v9624;

    // 0x1414ae7e3: mov r15, r13
    r15 = v9414;

    // 0x1414ae7e6: mov r14, r13
    r14 = v9414;

    // 0x1414ae7f0: mov rcx, r15
    rcx = v9679;

    // 0x1414ae7f7: mov r12, r15
    r12 = v9679;

    // 0x1414ae80b: mov r13, qword ptr [rbp - 0x98]
    r13 = v7395;

    // 0x1414ae812: mov r11, qword ptr [rbp - 0x90]
    r11 = v8367;

    // 0x1414ae845: mov r9, rdi
    r9 = v9766;

    // 0x1414ae859: mov rbx, r14
    rbx = v9670;

    // 0x1414ae85c: mov r13, r14
    r13 = v9670;

    // 0x1414ae866: mov rcx, rbx
    rcx = v9799;

    // 0x1414ae86d: mov r14, rbx
    r14 = v9799;

    // 0x1414ae885: mov rcx, r14
    rcx = v9839;

    // 0x1414ae888: sub rcx, r8
    rcx = t219;

    // 0x1414ae88b: sub rcx, rsi
    rcx = v9859;

    // 0x1414ae88e: sub rcx, rdx
    rcx = v9867;

    // 0x1414ae891: sub rcx, rax
    rcx = v9875;

    // 0x1414ae89e: add rdi, rcx
    rdi = t220;

    // 0x1414ae8a1: add r8, qword ptr [rbp - 0x158]
    r8 = t221;

    // 0x1414ae8a8: add r8, rsi
    r8 = v9901;

    // 0x1414ae8ab: add r8, rdx
    r8 = v9909;

    // 0x1414ae8ae: add r8, rax
    r8 = v9917;

    // 0x1414ae8b5: add r8, rdi
    r8 = v9925;

    // 0x1414ae8bf: mov rax, qword ptr [rbp - 0x78]
    rax = v9218;

    // 0x1414ae8c3: sub rax, qword ptr [rbp - 0x30]
    rax = t222;

    // 0x1414ae8d1: add rcx, rax
    rcx = t223;

    // 0x1414ae8d4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9189;

    // 0x1414ae8ed: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8803;

    // 0x1414ae8f1: imul rax, rdx
    rax = t224;

    // 0x1414ae8ff: add rdi, rax
    rdi = t225;

    // 0x1414ae902: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9035;

    // 0x1414ae909: imul rdi, rcx
    rdi = v10003;

    // 0x1414ae914: sub rax, rdi
    rax = t226;

    // 0x1414ae921: add rdi, rax
    rdi = t227;

    // 0x1414ae92c: or rsi, rcx
    rsi = v10011;

    // 0x1414ae92f: mov r8, rsi
    r8 = v10061;

    // 0x1414ae932: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3587;

    // 0x1414ae939: mov r12, qword ptr [rbp - 0x110]
    r12 = v3680;

    // 0x1414ae940: sub rsi, r12
    rsi = v10070;

    // 0x1414ae943: mov rcx, rsi
    rcx = v10074;

    // 0x1414ae946: imul rcx, rdx
    rcx = t228;

    // 0x1414ae94a: add r12, rcx
    r12 = v10084;

    // 0x1414ae957: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x1414ae95e: sub rdx, r12
    rdx = t229;

    // 0x1414ae961: mov r9, r12
    r9 = v10088;

    // 0x1414ae975: add r14, rdx
    r14 = t230;

    // 0x1414ae978: imul r14, r8
    r14 = v10130;

    // 0x1414ae97c: mov r12, r8
    r12 = v10068;

    // 0x1414ae97f: add rcx, r14
    rcx = t231;

    // 0x1414ae982: sub rsi, rcx
    rsi = t232;

    // 0x1414ae98c: mov rdx, rsi
    rdx = v10152;

    // 0x1414ae98f: mov r15, qword ptr [rbp - 0x88]
    r15 = v9377;

    // 0x1414ae9ae: sub rcx, r9
    rcx = t233;

    // 0x1414ae9b1: sub rcx, rdx
    rcx = v10199;

    // 0x1414ae9b4: sub rcx, r14
    rcx = t234;

    // 0x1414ae9c1: add rdx, rcx
    rdx = t235;

    // 0x1414ae9cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6158;

    // 0x1414ae9cf: shl edx, 0xa
    rdx = t236;

    // 0x1414ae9d2: add edx, dword ptr [rbp - 0x140]
    rdx = t237;

    // 0x1414ae9dd: and edx, ecx
    rdx = t238;

    // 0x1414ae9df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6495;

    // 0x1414ae9e3: shl ecx, 0x14
    rcx = t239;

    // 0x1414ae9e6: or edx, ecx
    rdx = t240;

    // 0x1414ae9ed: and edx, ecx
    rdx = t241;

    // 0x1414ae9ef: movzx ecx, byte ptr [rbp - 0x70]
    rcx = t242;

    // 0x1414ae9f3: shl ecx, 0x1e
    rcx = t243;

    // 0x1414ae9f6: or edx, ecx
    rdx = t244;

    // 0x1414ae9fc: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4703;

    // 0x1414aea05: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4056;

    // 0x1414aea17: mov r8, rsi
    r8 = v10335;

    // 0x1414aea1a: mov rsi, r13
    rsi = v9790;

    // 0x1414aea22: mov r11, qword ptr [rbp - 0x168]
    r11 = v4684;

    // 0x1414aea29: mov r8, r11
    r8 = v10389;

    // 0x1414aea2f: add rdx, rdx
    rdx = v10374;

    // 0x1414aea3c: mov r9, qword ptr [rbp - 0x180]
    r9 = v4064;

    // 0x1414aea5c: add rsi, rsi
    rsi = v10462;

    // 0x1414aea68: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4039;

    // 0x1414aea84: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4718;

    // 0x1414aea91: sub r9, rdx
    r9 = v10587;

    // 0x1414aea97: sub r9, rsi
    r9 = v10603;

    // 0x1414aea9d: add r11, r11
    r11 = v10572;

    // 0x1414aeaa0: sub r9, r11
    r9 = v10619;

    // 0x1414aead1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3127;

    // 0x1414aeadb: or rbx, rcx
    rbx = v10680;

    // 0x1414aeae8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3547;

    // 0x1414aeb01: mov rcx, rsi
    rcx = v10689;

    // 0x1414aeb04: mov r10, rsi
    r10 = v10689;

    // 0x1414aeb0b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8159;

    // 0x1414aeb0f: add rsi, rcx
    rsi = v10727;

    // 0x1414aeb19: imul rsi, r12
    rsi = v10729;

    // 0x1414aeb20: mov r11, rsi
    r11 = v10748;

    // 0x1414aeb35: sub rcx, rdx
    rcx = v10752;

    // 0x1414aeb38: mov r8, qword ptr [rbp - 0x18]
    r8 = v10313;

    // 0x1414aeb3c: add r8, rcx
    r8 = t245;

    // 0x1414aeb3f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9338;

    // 0x1414aeb4b: sub rcx, r8
    rcx = v10796;

    // 0x1414aeb5b: sub r9, rdx
    r9 = v10858;

    // 0x1414aeb76: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2794;

    // 0x1414aeb7d: imul r8, rdx
    r8 = t246;

    // 0x1414aeb81: sub r8, rcx
    r8 = t247;

    // 0x1414aeb8e: add r8, r11
    r8 = t248;

    // 0x1414aeb91: imul r8, qword ptr [rbp - 0x10]
    r8 = t249;

    // 0x1414aeb96: add r8, rcx
    r8 = t250;

    // 0x1414aeb99: sub rdx, r8
    rdx = t251;

    // 0x1414aeb9c: lea r10, [rdx + r11]
    r10 = t252;

    // 0x1414aeba0: imul r10, r12
    r10 = v10929;

    // 0x1414aeba4: sub rdx, r10
    rdx = t253;

    // 0x1414aeba7: add r10, r8
    r10 = t254;

    // 0x1414aebb4: add rcx, rdx
    rcx = t255;

    // 0x1414aebbb: mov r8, r15
    r8 = v10173;

    // 0x1414aebbe: add r10, rcx
    r10 = v10943;

    // 0x1414aebc1: sub rdx, rcx
    rdx = v10935;

    // 0x1414aebc4: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3626;

    // 0x1414aebcb: sub rcx, r10
    rcx = t256;

    // 0x1414aebce: add rcx, r11
    rcx = t257;

    // 0x1414aebd5: add r10, rcx
    r10 = v10967;

    // 0x1414aebd8: sub rdx, rcx
    rdx = v10975;

    // 0x1414aebe5: sub r15, r10
    r15 = t258;

    // 0x1414aebe8: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9640;

    // 0x1414aebf3: sub rdx, r15
    rdx = v11013;

    // 0x1414aebf6: add rdx, r11
    rdx = t259;

    // 0x1414aebf9: mov rdi, rdx
    rdi = v11045;

    // 0x1414aebfc: mov r11, qword ptr [rbp - 0x48]
    r11 = v9978;

    // 0x1414aec00: add r11, qword ptr [rbp - 0x30]
    r11 = v8499;

    // 0x1414aec08: mov rcx, r12
    rcx = v11031;

    // 0x1414aec0b: or rcx, r8
    rcx = v10965;

    // 0x1414aec18: sub rsi, r11
    rsi = t260;

    // 0x1414aec23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9839;

    // 0x1414aec27: sub rcx, r11
    rcx = t261;

    // 0x1414aec2a: sub rcx, rsi
    rcx = v11112;

    // 0x1414aec37: add rsi, rcx
    rsi = t262;

    // 0x1414aec48: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9937;

    // 0x1414aec4f: add rcx, r13
    rcx = t263;

    // 0x1414aec52: add rcx, 0x8fb1b
    rcx = t264;

    // 0x1414aec5d: sub rax, qword ptr [rbp - 0x78]
    rax = v10028;

    // 0x1414aec61: lea rsi, [rax + r13]
    rsi = t265;

    // 0x1414aec70: sub rax, rsi
    rax = v11180;

    // 0x1414aec7d: add rdx, rax
    rdx = t266;

    // 0x1414aec80: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9338;

    // 0x1414aec8c: sub rax, rdx
    rax = v11205;

    // 0x1414aec8f: add r13, rax
    r13 = t267;

    // 0x1414aec96: sub rax, r13
    rax = v11240;

    // 0x1414aeca3: add rdx, rax
    rdx = t268;

    // 0x1414aecb0: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x1414aecd4: sub r9, qword ptr [rbp - 0x18]
    r9 = v10866;

    // 0x1414aecd8: sub r9, rbx
    r9 = v11322;

    // 0x1414aecdb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9766;

    // 0x1414aecec: or rsi, r8
    rsi = v11346;

    // 0x1414aecfa: mov rax, qword ptr [rbp - 0x40]
    rax = v11130;

    // 0x1414aed0e: or r8, r12
    r8 = v11031;

    // 0x1414aed11: add r14, qword ptr [rbp - 0x110]
    r14 = t269;

    // 0x1414aed18: mov rax, qword ptr [rbp - 0xa8]
    rax = v10175;

    // 0x1414aed1f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10152;

    // 0x1414aed26: sub rdx, rax
    rdx = v11424;

    // 0x1414aed29: add r14, rax
    r14 = v11414;

    // 0x1414aed2c: mov rax, qword ptr [rbp - 0xa0]
    rax = v10225;

    // 0x1414aed37: sub rdx, rax
    rdx = v11426;

    // 0x1414aed3a: add r14, rax
    r14 = v11434;

    // 0x1414aed41: add r14, rdx
    r14 = v11456;

    // 0x1414aed44: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x1414aed4b: mov rax, qword ptr [rbp - 0x70]
    rax = v11161;

    // 0x1414aed58: mov rax, qword ptr [rbp - 0x60]
    rax = v8550;

    // 0x1414aed5c: or rax, qword ptr [rbp - 0x58]
    rax = t270;

    // 0x1414aed60: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8785;

    // 0x1414aed67: or rdx, rax
    rdx = t271;

    // 0x1414aed6a: or rdx, qword ptr [rbp - 0x88]
    rdx = v11513;

    // 0x1414aed71: or rdx, qword ptr [rbp - 0xd8]
    rdx = t272;

    // 0x1414aed86: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3600;

    // 0x1414aed8d: imul rcx, rdi
    rcx = t273;

    // 0x1414aed91: imul rdx, rdi
    rdx = t274;

    // 0x1414aed9f: mov rax, rdx
    rax = v11544;

    // 0x1414aeda2: imul rax, r14
    rax = t275;

    // 0x1414aeda6: add rax, rcx
    rax = t276;

    // 0x1414aedad: imul rcx, rdi
    rcx = t277;

    // 0x1414aedb1: add rcx, r11
    rcx = t278;

    // 0x1414aedbe: imul rdx, r11
    rdx = t279;

    // 0x1414aedcc: add r11, rcx
    r11 = t280;

    // 0x1414aedcf: add r11, rdx
    r11 = t281;

    // 0x1414aedd7: imul rdi, r14
    rdi = t282;

    // 0x1414aeddb: add rdi, rdx
    rdi = t283;

    // 0x1414aedde: add rax, r11
    rax = v11556;

    // 0x1414aede1: sub rdi, r11
    rdi = v11610;

    // 0x1414aede8: add rdi, rax
    rdi = v11618;

    // 0x1414aedfa: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3613;

    // 0x1414aee09: add rax, rcx
    rax = v11659;

    // 0x1414aee11: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3652;

    // 0x1414aee18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11291;

    // 0x1414aee1f: sub rcx, rdx
    rcx = t284;

    // 0x1414aee2c: add rax, rcx
    rax = t285;

    // 0x1414aee2f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4984;

    // 0x1414aee36: or rcx, qword ptr [rbp - 0x1b8]
    rcx = t286;

    // 0x1414aee3d: or rcx, qword ptr [rbp - 0x108]
    rcx = t287;

    // 0x1414aee44: or rcx, qword ptr [rbp - 0x100]
    rcx = t288;

    // 0x1414aee4b: or rcx, r8
    rcx = v11726;

    // 0x1414aee4e: imul rcx, rax
    rcx = t289;

    // 0x1414aee5f: add rax, rcx
    rax = t290;

    // 0x1414aee7c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10748;

    // 0x1414aee80: add rcx, rax
    rcx = v11779;

    // 0x1414aee83: add rcx, qword ptr [rbp - 0x120]
    rcx = v11781;

    // 0x1414aee8a: add rcx, qword ptr [rbp - 0x18]
    rcx = v11789;

    // 0x1414aee8e: add rcx, rbx
    rcx = v11797;

    // 0x1414aee91: add rcx, r9
    rcx = v11805;

    // 0x1414aee9c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3665;

    // 0x1414aeeb7: imul rsi, rax
    rsi = v11844;

    // 0x1414aeeca: add r15, r10
    r15 = v11005;

    // 0x1414aeed7: add rax, r15
    rax = t291;

    // 0x1414aeeda: add rax, qword ptr [rbp - 0x128]
    rax = v11885;

    // 0x1414aeee9: mov rax, qword ptr [rbp - 0x48]
    rax = v11057;

    // 0x1414aeeed: add rax, qword ptr [rbp - 0x158]
    rax = t292;

    // 0x1414aeef4: add rax, qword ptr [rbp - 0x68]
    rax = v11914;

    // 0x1414aeef8: mov rcx, rax
    rcx = v11922;

    // 0x1414aef05: add rax, rcx
    rax = t293;

    // 0x1414aef08: add rax, qword ptr [rbp - 0x40]
    rax = v11934;

    // 0x1414aef1e: imul rax, qword ptr [rbp - 0x10]
    rax = t294;

    // 0x1414aef23: add rax, qword ptr [rbp - 0x160]
    rax = t295;

    // 0x1414aef2a: add rax, qword ptr [rbp - 0x90]
    rax = t296;

    // 0x1414aef31: add rax, qword ptr [rbp - 0x78]
    rax = v11975;

    // 0x1414aef35: add rax, qword ptr [rbp - 0xb8]
    rax = v11983;

    // 0x1414aef3c: add rax, qword ptr [rbp - 0x80]
    rax = v11991;

    // 0x1414aef40: add rax, r13
    rax = v11999;

    // 0x1414aef43: add rax, qword ptr [rbp - 0x50]
    rax = v12007;

    // 0x1414aef51: add rcx, rax
    rcx = t297;

    // 0x1414aef54: add rcx, qword ptr [rbp - 0x70]
    rcx = t298;

    // 0x1414aef5f: pop rbp
    rbp = v2057;

    // 0x1403dff8c: mov rsp, r12
    rsp = v11476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11468;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11638;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11669;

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
    r9 = v11754;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11813;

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
    r10 = v11856;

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
    rdx = v11893;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dff9c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x14046f53c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414086e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414086f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414ad33c: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414ad378: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2be310661b0f375a;

    // 0x1414ad381: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x1414ad3a9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1414ad3ba: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x1414ad3d2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v2922;

    // 0x1414ad3dc: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t390;
    *(uint8_t*)0x7fff001fed0e = t391;
    *(uint8_t*)0x7fff001fed0d = t392;
    *(uint8_t*)0x7fff001fed0c = t393;
    *(uint8_t*)0x7fff001fed0b = t394;
    *(uint8_t*)0x7fff001fed0a = t395;
    *(uint8_t*)0x7fff001fed09 = t396;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x1414ad3ed: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xaa44c3c519a4b753;

    // 0x1414ad3f0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414ad400: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xaa44c3c519a4b754;

    // 0x1414ad40a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2983;

    // 0x1414ad41a: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xfca73221be02d3d6;

    // 0x1414ad421: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x1414ad431: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xfca73221be02d3d5;

    // 0x1414ad438: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3045;

    // 0x1414ad47b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3127;

    // 0x1414ad488: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1414ad4c5: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad4d9: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad4fc: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad528: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad536: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad55e: cmp bl, 5
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1414ad590: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v3547;

    // 0x1414ad5a0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0xbb;
    *(uint8_t*)0x7fff001fecdd = 0xf3;
    *(uint8_t*)0x7fff001fecdc = 0x93;
    *(uint8_t*)0x7fff001fecdb = 0x5;
    *(uint8_t*)0x7fff001fecda = 0x27;
    *(uint8_t*)0x7fff001fecd9 = 0x62;
    *(uint64_t*)0x7fff001fecd8 = v3574;

    // 0x1414ad5ac: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v3587;

    // 0x1414ad5b8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t404;
    *(uint8_t*)0x7fff001fecee = t405;
    *(uint8_t*)0x7fff001feced = t406;
    *(uint8_t*)0x7fff001fecec = t407;
    *(uint8_t*)0x7fff001feceb = t408;
    *(uint8_t*)0x7fff001fecea = t409;
    *(uint8_t*)0x7fff001fece9 = t410;
    *(uint64_t*)0x7fff001fece8 = v3600;

    // 0x1414ad5c4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3613;

    // 0x1414ad5d0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t411;
    *(uint8_t*)0x7fff001fec9e = t412;
    *(uint8_t*)0x7fff001fec9d = t413;
    *(uint8_t*)0x7fff001fec9c = t414;
    *(uint8_t*)0x7fff001fec9b = t415;
    *(uint8_t*)0x7fff001fec9a = t416;
    *(uint8_t*)0x7fff001fec99 = t417;
    *(uint64_t*)0x7fff001fec98 = v3626;

    // 0x1414ad5df: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3639;

    // 0x1414ad5ee: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t418;
    *(uint8_t*)0x7fff001fec8e = t419;
    *(uint8_t*)0x7fff001fec8d = t420;
    *(uint8_t*)0x7fff001fec8c = t421;
    *(uint8_t*)0x7fff001fec8b = t422;
    *(uint8_t*)0x7fff001fec8a = t423;
    *(uint8_t*)0x7fff001fec89 = t424;
    *(uint64_t*)0x7fff001fec88 = v3652;

    // 0x1414ad5fd: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3665;

    // 0x1414ad612: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3680;

    // 0x1414ad6a6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3803;

    // 0x1414ad6c7: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3841;

    // 0x1414ad6e2: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3862;

    // 0x1414ad706: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x1414ad783: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4039;

    // 0x1414ad7a6: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4064;

    // 0x1414ad7bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4108;

    // 0x1414ad7c8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4125;

    // 0x1414ad7d0: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4140;

    // 0x1414ad7d8: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4155;

    // 0x1414ad7e3: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4170;

    // 0x1414ad7f4: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x53;
    *(uint8_t*)0x7fff001fecae = 0x61;
    *(uint8_t*)0x7fff001fecad = 0x6;
    *(uint8_t*)0x7fff001fecac = 0x84;
    *(uint8_t*)0x7fff001fecab = 0x4c;
    *(uint8_t*)0x7fff001fecaa = 0xfb;
    *(uint8_t*)0x7fff001feca9 = 0x46;
    *(uint64_t*)0x7fff001feca8 = v4187;

    // 0x1414ad808: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x3b;
    *(uint8_t*)0x7fff001fece6 = 0x4f;
    *(uint8_t*)0x7fff001fece5 = 0x39;
    *(uint8_t*)0x7fff001fece4 = 0xfb;
    *(uint8_t*)0x7fff001fece3 = 0x4c;
    *(uint8_t*)0x7fff001fece2 = 0xb;
    *(uint8_t*)0x7fff001fece1 = 0xf4;
    *(uint64_t*)0x7fff001fece0 = v4207;

    // 0x1414ad813: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v4226;

    // 0x1414ad82f: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4258;

    // 0x1414ad83e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4056;

    // 0x1414ad878: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x148;

    // 0x1414ad87f: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xa4;

    // 0x1414ad89e: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v4427;

    // 0x1414ad8a7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad8ac: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ad8d5: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4501;

    // 0x1414ad979: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4688;

    // 0x1414ad987: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4703;

    // 0x1414ad998: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4718;

    // 0x1414ad9a2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4733;

    // 0x1414ad9dc: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = 0x3b;
    *(uint8_t*)0x7fff001fed6e = 0x4f;
    *(uint8_t*)0x7fff001fed6d = 0x39;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v4788;

    // 0x1414ad9f5: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t425;
    *(uint8_t*)0x7fff001fed46 = t426;
    *(uint8_t*)0x7fff001fed45 = t427;
    *(uint8_t*)0x7fff001fed44 = t428;
    *(uint8_t*)0x7fff001fed43 = t429;
    *(uint8_t*)0x7fff001fed42 = t430;
    *(uint8_t*)0x7fff001fed41 = t431;
    *(uint64_t*)0x7fff001fed40 = v4627;

    // 0x1414ada11: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4859;

    // 0x1414ada74: cmp r9, rax
    *(bytes<0>*)<sym> = t432;

    // 0x1414ada7a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4984;

    // 0x1414ada89: and eax, edx
    *(bytes<0>*)<sym> = t433;

    // 0x1414ada8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t434;
    *(uint8_t*)0x7fff001fee0e = t435;
    *(uint8_t*)0x7fff001fee0d = t436;
    *(uint8_t*)0x7fff001fee0c = t437;
    *(uint8_t*)0x7fff001fee0b = t438;
    *(uint8_t*)0x7fff001fee0a = t439;
    *(uint8_t*)0x7fff001fee09 = t440;
    *(uint64_t*)0x7fff001fee08 = v5002;

    // 0x1414adaef: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5110;

    // 0x1414adb06: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4684;

    // 0x1414adb17: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5167;

    // 0x1414adb45: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414adb4b: cmp edx, edi
    *(bytes<0>*)<sym> = 0xa4;

    // 0x1414adb58: mov dword ptr [rbp - 0x13c], esi
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0x93;
    *(uint8_t*)0x7fff001fecf5 = 0x5f;
    *(uint8_t*)0x7fff001fecf4 = 0xa6;
    *(uint32_t*)0x7fff001fecf4 = 0xef935fa6;

    // 0x1414adbbf: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5413;

    // 0x1414adbf4: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xa4;

    // 0x1414adc0a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x148;

    // 0x1414adc1e: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5551;

    // 0x1414adc25: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414adc2b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x5b47d;

    // 0x1414adca9: xor edx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x1414adcab: imul eax, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1414adcae: xor edi, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x1414adcb4: imul edx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x1414adcb7: xor edx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x1414adcbb: xor edx, 0x77b5266e
    *(bytes<0>*)<sym> = t446;

    // 0x1414adcc1: add edx, 0xfa838eef
    *(bytes<0>*)<sym> = t447;

    // 0x1414adccc: and ecx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1414adcd8: shr edx, 0x10
    *(bytes<0>*)<sym> = t449;

    // 0x1414adce6: xor eax, 0xff7b7eef
    *(bytes<0>*)<sym> = t450;

    // 0x1414adcee: add ecx, 0xcd614b22
    *(bytes<0>*)<sym> = t451;

    // 0x1414adcfc: lea edx, [rcx + r14]
    *(bytes<0>*)<sym> = t452;

    // 0x1414add00: and ecx, r12d
    *(bytes<0>*)<sym> = t453;

    // 0x1414add03: add ecx, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x1414add08: sub edx, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1414add0d: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v5894;

    // 0x1414add18: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5912;

    // 0x1414add2b: add eax, 0xcd614b22
    *(bytes<0>*)<sym> = t451;

    // 0x1414add35: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint32_t*)0x7fff001fee20 = v5938;

    // 0x1414add38: and ebx, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1414add3b: and esi, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x1414add41: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = t461;
    *(uint8_t*)0x7fff001fecf2 = t462;
    *(uint8_t*)0x7fff001fecf1 = t463;
    *(uint8_t*)0x7fff001fecf0 = t464;
    *(uint32_t*)0x7fff001fecf0 = v5966;

    // 0x1414add47: and r10d, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1414add4a: and edx, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x1414add5b: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0xd7;

    // 0x1414add5e: shr r8d, 0xa
    *(bytes<0>*)<sym> = t467;

    // 0x1414add65: and r12d, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1414add6b: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v5857;

    // 0x1414add75: cmp di, r10w
    *(bytes<0>*)<sym> = t469;

    // 0x1414add7c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6079;

    // 0x1414add82: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414add8d: add ecx, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x1414add93: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6001;

    // 0x1414adda0: shr r8d, 9
    *(bytes<0>*)<sym> = t471;

    // 0x1414adda7: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v6158;

    // 0x1414addab: lea ebx, [r8 + r14*2]
    *(bytes<0>*)<sym> = t479;

    // 0x1414addaf: and ebx, edi
    *(bytes<0>*)<sym> = t480;

    // 0x1414addb3: add ecx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1414addbe: and r8d, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1414addc4: and edi, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x1414addc9: cmp dx, r10w
    *(bytes<0>*)<sym> = t483;

    // 0x1414addd0: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = t484;

    // 0x1414addd3: add ebx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1414addd5: sub ecx, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x1414addda: shl ecx, 0xa
    *(bytes<0>*)<sym> = t487;

    // 0x1414adddd: or ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1414adde4: and r10d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1414adde7: mov dword ptr [rbp - 0x130], r10d
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint8_t*)0x7fff001fed00 = t493;
    *(uint32_t*)0x7fff001fed00 = v6289;

    // 0x1414addfa: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x2f9;

    // 0x1414ade03: shr edx, 0x14
    *(bytes<0>*)<sym> = t494;

    // 0x1414ade09: and r11d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1414ade0c: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = t496;
    *(uint8_t*)0x7fff001fecfa = t497;
    *(uint8_t*)0x7fff001fecf9 = t498;
    *(uint8_t*)0x7fff001fecf8 = t499;
    *(uint32_t*)0x7fff001fecf8 = v6341;

    // 0x1414ade1d: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ade25: mov dword ptr [rbp - 0x134], esi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1414ade31: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ade47: cmp word ptr [rbp - 0x68], r8w
    *(bytes<0>*)<sym> = t500;

    // 0x1414ade4f: mov r9d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1414ade52: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = t502;
    *(uint32_t*)0x7fff001fed04 = t501;

    // 0x1414ade60: add eax, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x1414ade65: test eax, 0x3ff
    *(bytes<0>*)<sym> = t504;

    // 0x1414ade77: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t505;
    *(uint8_t*)0x7fff001fedce = t506;
    *(uint8_t*)0x7fff001fedcd = t507;
    *(uint8_t*)0x7fff001fedcc = t508;
    *(uint8_t*)0x7fff001fedcb = t509;
    *(uint8_t*)0x7fff001fedca = t510;
    *(uint8_t*)0x7fff001fedc9 = t511;
    *(uint64_t*)0x7fff001fedc8 = v6495;

    // 0x1414ade7b: shr edi, 9
    *(bytes<0>*)<sym> = t512;

    // 0x1414ade7e: lea edx, [rdi + r15*2]
    *(bytes<0>*)<sym> = t513;

    // 0x1414ade82: and edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t514;

    // 0x1414ade85: mov eax, esi
    *(bytes<0>*)<sym> = t515;

    // 0x1414ade87: and eax, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1414ade8a: or eax, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x1414ade95: and r12d, edi
    *(bytes<0>*)<sym> = t495;

    // 0x1414ade98: add r10d, r15d
    *(bytes<0>*)<sym> = t518;

    // 0x1414ade9b: add r10d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1414adea1: and r15d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x1414adeac: cmp word ptr [rbp - 0x130], r8w
    *(bytes<0>*)<sym> = t521;

    // 0x1414adebb: test ebx, 0x3ff
    *(bytes<0>*)<sym> = t522;

    // 0x1414adec5: mov ebx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x1414adec8: and ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t524;

    // 0x1414adecb: or ebx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x1414adecd: add ebx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1414adecf: sub r10d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x1414aded2: and r9d, r10d
    *(bytes<0>*)<sym> = t528;

    // 0x1414aded5: mov dword ptr [rbp - 0x1c], r9d
    *(uint8_t*)0x7fff001fee17 = t529;
    *(uint8_t*)0x7fff001fee16 = t530;
    *(uint8_t*)0x7fff001fee15 = t531;
    *(uint8_t*)0x7fff001fee14 = t532;
    *(uint32_t*)0x7fff001fee14 = v6664;

    // 0x1414aded9: shl r10d, 0x14
    *(bytes<0>*)<sym> = t533;

    // 0x1414adee2: and ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1414adee4: or ecx, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x1414adef2: shr dword ptr [rbp - 0x10], 0x1e
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint32_t*)0x7fff001fee20 = t539;

    // 0x1414adefe: cmp word ptr [rbp - 0x138], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414adf13: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414adf24: cmp word ptr [rbp - 0xd0], r15w
    *(bytes<0>*)<sym> = t540;

    // 0x1414adf33: mov r14d, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = t501;

    // 0x1414adf3d: add eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t541;

    // 0x1414adf40: test eax, 0x3ff
    *(bytes<0>*)<sym> = t542;

    // 0x1414adf52: shr r12d, 9
    *(bytes<0>*)<sym> = t543;

    // 0x1414adf56: lea esi, [r9 + r9]
    *(bytes<0>*)<sym> = t544;

    // 0x1414adf5a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6844;

    // 0x1414adf6d: cmp word ptr [rbp - 0x1c], r15w
    *(bytes<0>*)<sym> = t545;

    // 0x1414adf7c: test ebx, 0x3ff
    *(bytes<0>*)<sym> = t546;

    // 0x1414adf96: movzx eax, r10b
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x1414adf9a: shl eax, 0x1e
    *(bytes<0>*)<sym> = t549;

    // 0x1414adfa2: and ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x1414adfa4: or ecx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1414adfe0: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffffffb8;

    // 0x1414adfe7: cmp edx, eax
    *(bytes<0>*)<sym> = 0x38e74;

    // 0x1414adff8: sub r8d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1414adffb: add r8d, 0xebb00000
    *(bytes<0>*)<sym> = t553;

    // 0x1414ae00d: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
    *(uint32_t*)0x7fff001fee20 = v7005;

    // 0x1414ae0c3: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v7395;

    // 0x1414ae0dc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v7420;

    // 0x1414ae0f7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7456;

    // 0x1414ae110: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7487;

    // 0x1414ae135: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v7533;

    // 0x1414ae177: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7624;

    // 0x1414ae18c: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ae193: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x12504e;

    // 0x1414ae1b4: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0xec;
    *(uint8_t*)0x7fff001fee14 = 0x54;
    *(uint32_t*)0x7fff001fee14 = 0x6ec54;

    // 0x1414ae1dd: cmp rdx, r14
    *(bytes<0>*)<sym> = v7796;

    // 0x1414ae202: cmp rdx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v7796;

    // 0x1414ae229: cmp r13d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x6ec54;

    // 0x1414ae244: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ae257: cmp dword ptr [rbp - 0x1c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ae293: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xfff37fff;

    // 0x1414ae2a8: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ae2b4: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ae2cd: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8159;

    // 0x1414ae390: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8367;

    // 0x1414ae3f9: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t557;
    *(uint8_t*)0x7fff001fee06 = t558;
    *(uint8_t*)0x7fff001fee05 = t559;
    *(uint8_t*)0x7fff001fee04 = t560;
    *(uint8_t*)0x7fff001fee03 = t561;
    *(uint8_t*)0x7fff001fee02 = t562;
    *(uint8_t*)0x7fff001fee01 = t563;
    *(uint64_t*)0x7fff001fee00 = v8499;

    // 0x1414ae41f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8550;

    // 0x1414ae48e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8668;

    // 0x1414ae4d0: mov dword ptr [rbx + rcx], edi
    *(uint8_t*)0x7fff001fed6b = t554;
    *(uint8_t*)0x7fff001fed6a = t555;
    *(uint8_t*)0x7fff001fed69 = t556;
    *(uint32_t*)0x7fff001fed68 = v7005;

    // 0x1414ae4e9: cmp r10, rcx
    *(bytes<0>*)<sym> = t564;

    // 0x1414ae4f0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8785;

    // 0x1414ae4ff: and ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1414ae504: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v8803;

    // 0x1414ae5d1: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v9035;

    // 0x1414ae621: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc6b1e61986366a25;

    // 0x1414ae655: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v9189;

    // 0x1414ae666: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v9218;

    // 0x1414ae6c8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9338;

    // 0x1414ae6e4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9377;

    // 0x1414ae7c8: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9640;

    // 0x1414ae819: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0xb2;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x4;
    *(uint8_t*)0x7fff001ff00c = 0xdd;
    *(uint8_t*)0x7fff001ff00b = 0x8a;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x50;
    *(uint64_t*)0x7fff001ff008 = v9712;

    // 0x1414ae834: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc54153a5b7181cd2;

    // 0x1414ae848: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9766;

    // 0x1414ae881: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v9839;

    // 0x1414ae8b8: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t573;
    *(uint8_t*)0x7fff001fed9e = t574;
    *(uint8_t*)0x7fff001fed9d = t575;
    *(uint8_t*)0x7fff001fed9c = t576;
    *(uint8_t*)0x7fff001fed9b = t577;
    *(uint8_t*)0x7fff001fed9a = t578;
    *(uint8_t*)0x7fff001fed99 = t579;
    *(uint64_t*)0x7fff001fed98 = v9937;

    // 0x1414ae8df: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9978;

    // 0x1414ae90d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t580;
    *(uint8_t*)0x7fff001feda6 = t581;
    *(uint8_t*)0x7fff001feda5 = t582;
    *(uint8_t*)0x7fff001feda4 = t583;
    *(uint8_t*)0x7fff001feda3 = t584;
    *(uint8_t*)0x7fff001feda2 = t585;
    *(uint8_t*)0x7fff001feda1 = t586;
    *(uint64_t*)0x7fff001feda0 = v10013;

    // 0x1414ae928: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10046;

    // 0x1414ae964: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t587;
    *(uint8_t*)0x7fff001fed26 = t588;
    *(uint8_t*)0x7fff001fed25 = t589;
    *(uint8_t*)0x7fff001fed24 = t590;
    *(uint8_t*)0x7fff001fed23 = t591;
    *(uint8_t*)0x7fff001fed22 = t592;
    *(uint8_t*)0x7fff001fed21 = t593;
    *(uint64_t*)0x7fff001fed20 = v10088;

    // 0x1414ae985: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t594;
    *(uint8_t*)0x7fff001fed1e = t595;
    *(uint8_t*)0x7fff001fed1d = t596;
    *(uint8_t*)0x7fff001fed1c = t597;
    *(uint8_t*)0x7fff001fed1b = t598;
    *(uint8_t*)0x7fff001fed1a = t599;
    *(uint8_t*)0x7fff001fed19 = t600;
    *(uint64_t*)0x7fff001fed18 = v10152;

    // 0x1414ae99a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10175;

    // 0x1414ae9c4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t601;
    *(uint8_t*)0x7fff001fed96 = t602;
    *(uint8_t*)0x7fff001fed95 = t603;
    *(uint8_t*)0x7fff001fed94 = t604;
    *(uint8_t*)0x7fff001fed93 = t605;
    *(uint8_t*)0x7fff001fed92 = t606;
    *(uint8_t*)0x7fff001fed91 = t607;
    *(uint64_t*)0x7fff001fed90 = v10225;

    // 0x1414ae9cf: shl edx, 0xa
    *(bytes<0>*)<sym> = t608;

    // 0x1414ae9d2: add edx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t609;

    // 0x1414ae9dd: and edx, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1414ae9e3: shl ecx, 0x14
    *(bytes<0>*)<sym> = t611;

    // 0x1414ae9e6: or edx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1414ae9ed: and edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1414ae9ef: movzx ecx, byte ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t614;

    // 0x1414ae9f3: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t615;

    // 0x1414ae9f6: or edx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1414ae9f8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v10313;

    // 0x1414aeb12: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10142;

    // 0x1414aeb23: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xb2;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x4;
    *(uint8_t*)0x7fff001fedfc = 0xdd;
    *(uint8_t*)0x7fff001fedfb = 0x8a;
    *(uint8_t*)0x7fff001fedfa = 0x92;
    *(uint8_t*)0x7fff001fedf9 = 0x50;
    *(uint64_t*)0x7fff001fedf8 = v10748;

    // 0x1414aeb2e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10781;

    // 0x1414aeb47: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10816;

    // 0x1414aec04: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t624;
    *(uint8_t*)0x7fff001fedee = t625;
    *(uint8_t*)0x7fff001feded = t626;
    *(uint8_t*)0x7fff001fedec = t627;
    *(uint8_t*)0x7fff001fedeb = t628;
    *(uint8_t*)0x7fff001fedea = t629;
    *(uint8_t*)0x7fff001fede9 = t630;
    *(uint64_t*)0x7fff001fede8 = v11057;

    // 0x1414aec1f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11095;

    // 0x1414aec3a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t631;
    *(uint8_t*)0x7fff001fedf6 = t632;
    *(uint8_t*)0x7fff001fedf5 = t633;
    *(uint8_t*)0x7fff001fedf4 = t634;
    *(uint8_t*)0x7fff001fedf3 = t635;
    *(uint8_t*)0x7fff001fedf2 = t636;
    *(uint8_t*)0x7fff001fedf1 = t637;
    *(uint64_t*)0x7fff001fedf0 = v11130;

    // 0x1414aec59: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t638;
    *(uint8_t*)0x7fff001fedc6 = t639;
    *(uint8_t*)0x7fff001fedc5 = t640;
    *(uint8_t*)0x7fff001fedc4 = t641;
    *(uint8_t*)0x7fff001fedc3 = t642;
    *(uint8_t*)0x7fff001fedc2 = t643;
    *(uint8_t*)0x7fff001fedc1 = t644;
    *(uint64_t*)0x7fff001fedc0 = v11161;

    // 0x1414aec69: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11190;

    // 0x1414aec88: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11225;

    // 0x1414aecc4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7c;
    *(uint8_t*)0x7fff001fed86 = 0xe8;
    *(uint8_t*)0x7fff001fed85 = 0x1d;
    *(uint8_t*)0x7fff001fed84 = 0x18;
    *(uint8_t*)0x7fff001fed83 = 0x1b;
    *(uint8_t*)0x7fff001fed82 = 0xa2;
    *(uint8_t*)0x7fff001fed81 = 0x6d;
    *(uint64_t*)0x7fff001fed80 = v11291;

    // 0x1414aecf3: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11360;

    // 0x1414aed02: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11377;

    // 0x1414aed0a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11392;

    // 0x1414aed4f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v11478;

    // 0x1414aed53: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t652;
    *(uint8_t*)0x7fff001fee4e = t653;
    *(uint8_t*)0x7fff001fee4d = t654;
    *(uint8_t*)0x7fff001fee4c = t655;
    *(uint8_t*)0x7fff001fee4b = t656;
    *(uint8_t*)0x7fff001fee4a = t657;
    *(uint8_t*)0x7fff001fee49 = t658;
    *(uint64_t*)0x7fff001fee48 = v11468;

    // 0x1414aedeb: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t659;
    *(uint8_t*)0x7fff001fee76 = t660;
    *(uint8_t*)0x7fff001fee75 = t661;
    *(uint8_t*)0x7fff001fee74 = t662;
    *(uint8_t*)0x7fff001fee73 = t663;
    *(uint8_t*)0x7fff001fee72 = t664;
    *(uint8_t*)0x7fff001fee71 = t665;
    *(uint64_t*)0x7fff001fee70 = v11638;

    // 0x1414aee0c: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11669;

    // 0x1414aee62: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v11754;

    // 0x1414aee94: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb2;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x4;
    *(uint8_t*)0x7fff001fef34 = 0xdd;
    *(uint8_t*)0x7fff001fef33 = 0x8a;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x50;
    *(uint64_t*)0x7fff001fef30 = v11813;

    // 0x1414aeec2: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11856;

    // 0x1414aeee1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v11893;

    // 0x1414aef0c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v11942;

    // 0x1403dff8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1403dff94;

    // 0x1403dff9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1403dffa0;

    // 0xb20004dd8a92618a: add byte ptr [rax], al
    *(uint8_t*)0xb20004dd8a92504e = 0x72;
```
