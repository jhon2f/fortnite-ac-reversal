# Devirtualized pseudocode — chain driver_1403de093

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de093` |
| seed | `0x4e17f1be0ce7103b` |
| insns_emulated | `1840` |
| expected_insns | `876` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1633 |
| raw mem_writes | 2019 |
| stmts after lifting | 3652 |
| constant-only writes before fold | 1729 |
| constant-only writes after fold  | 1729 |
| byte-stores coalesced | 207 |
| stmts killed by DCE | 1226 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3189 ^ v3135)
    t2 = (v4054 ^ v4050)
    t3 = (v4056 * v4050)
    t4 = (v4067 >> 0x3c)
    t5 = (v4076 >> 0x20)
    t6 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
    t7 = (v4085 ^ v4063)
    t8 = (v4104 * v4050)
    t9 = (v4117 ^ v4115)
   t10 = (v4121 * v4115)
   t11 = (v4132 >> 0x3c)
   t12 = (v4141 >> 0x20)
   t13 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t14 = (v4150 ^ v4128)
   t15 = (v4166 ^ v4164)
   t16 = (v4168 * v4164)
   t17 = (v4179 >> 0x3c)
   t18 = (v4188 >> 0x20)
   t19 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t20 = (v4157 * v4115)
   t21 = (v4197 ^ v4175)
   t22 = (v4208 * v4164)
   t23 = (v4215 ^ v4111)
   t24 = (v4228 ^ v4226)
   t25 = (v4230 * v4226)
   t26 = (v4241 >> 0x3c)
   t27 = (v4250 >> 0x20)
   t28 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t29 = (v4266 ^ v4219)
   t30 = (v4259 ^ v4237)
   t31 = (v4275 * v4226)
   t32 = (v4282 ^ v4111)
   t33 = (v4293 ^ v4286)
   t34 = (v4204 ^ v4111)
   t35 = (v4367 + v4349)
   t36 = (v4295 | v4268)
   t37 = concat(0x0, ((v4389 == 1) ? 0x1 : 0x0))
   t38 = (v4395 ^ v4393)
   t39 = (v4397 * v4393)
   t40 = (v4408 >> 0x3c)
   t41 = (v4417 >> 0x20)
   t42 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t43 = (v4426 ^ v4404)
   t44 = (v4433 * v4393)
   t45 = (v4440 ^ v4111)
   t46 = concat(0x0, ((v4459 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4465)
   t48 = (v4369 * v4466)
   t49 = (v4522 - v4484)
   t50 = (v4532 + v4484)
   t51 = -(v4885)
   t52 = (v4895 - v4578)
   t53 = (v5125 - v4905)
   t54 = (v5137 + v5127)
   t55 = (v5175 + v5157)
   t56 = (v4887 - v5165)
   t57 = (v5195 - v5191)
   t58 = (v5211 + v5203)
   t59 = (v5626 + v5157)
   t60 = (v5633 - v5191)
   t61 = (v5657 + v5649)
   t62 = (v4578 + v3044)
   t63 = (v5667 + v5165)
   t64 = (v5675 + v5191)
   t65 = (v5691 + v5703)
   t66 = (v5762 ^ v3135)
   t67 = (v5743 & v5779)
   t68 = (v5804 - v5797)
   t69 = (v5909 + v5797)
   t70 = (v6187 + v4349)
   t71 = (v6169 * v6197)
   t72 = (v6207 * v6197)
   t73 = (v6179 * v6197)
   t74 = (v6189 * v6197)
   t75 = (v6251 * v6197)
   t76 = (v6274 * v6197)
   t77 = (v6197 | v6139)
   t78 = (v6287 | v6029)
   t79 = (v6291 | v5816)
   t80 = (v6389 * v3373)
   t81 = (v6391 - v6395)
   t82 = (v6387 * v6395)
   t83 = (v6409 - v6405)
   t84 = (v6395 + v6425)
   t85 = -(v6425)
   t86 = (v6472 - v6205)
   t87 = (v6488 * v6484)
   t88 = (v6494 + v6490)
   t89 = (v6506 - v6199)
   t90 = (v6516 + v6199)
   t91 = (v6528 - v6215)
   t92 = (v6538 + v6530)
   t93 = (v6548 + v6215)
   t94 = (v6560 - v6234)
   t95 = (v6570 + v6562)
   t96 = (v6582 + v6276)
   t97 = (v6607 - v6520)
   t98 = (v6621 - v6552)
   t99 = (v6635 - v6219)
  t100 = (v6276 - v6592)
  t101 = (v6674 + v6666)
  t102 = (v6666 - v6686)
  t103 = (v6709 + v6701)
  t104 = (v6740 >> 0x3f)
  t105 = (v6756 + v6498)
  t106 = (v6742 + v6498)
  t107 = (v6280 * v6758)
  t108 = (v6766 - v6774)
  t109 = (v6758 - v6774)
  t110 = (v6790 - v6786)
  t111 = (v6484 + v3163)
  t112 = (v6820 * v6812)
  t113 = (v6822 + v6774)
  t114 = (v6826 + v6786)
  t115 = (v6834 + v6810)
  t116 = (v6875 + v6873)
  t117 = (v6873 - v6520)
  t118 = (v6865 + v6893)
  t119 = (v6893 - v6909)
  t120 = (v6921 + v6913)
  t121 = (v6935 + v6909)
  t122 = (v6951 + v6943)
  t123 = (v6980 + v6552)
  t124 = (v7009 + v6219)
  t125 = (v7038 + v6877)
  t126 = (v7075 + v7067)
  t127 = (v7067 - v7085)
  t128 = (v7097 + v7089)
  t129 = (v7111 + v3109)
  t130 = (v7113 + v6592)
  t131 = (v7121 + v6686)
  t132 = (v7137 + v7085)
  t133 = (v7163 + v7161)
  t134 = (v7165 + v5713)
  t135 = (v7233 ^ v7231)
  t136 = (v7235 + v7246)
  t137 = (v7262 + v7254)
  t138 = concat(0x0, ((v7670 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0))
  t140 = (v7655 + v7206)
  t141 = (v7708 + 0xfffffffffffffeb8)
  t142 = (v7718 - v7710)
  t143 = (v7720 * v7706)
  t144 = concat(0x0, (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0))
  t145 = (v7766 ^ v7231)
  t146 = (v7768 + v7246)
  t147 = (v7775 - v7732)
  t148 = (v7783 - v7655)
  t149 = (v7799 + v7791)
  t150 = (v7732 + v7710)
  t151 = (v7830 ^ v7231)
  t152 = (v7852 - v7850)
  t153 = (v7865 + v7832)
  t154 = (v7881 + v7873)
  t155 = (v7883 * v7764)
  t156 = (v7891 + v7850)
  t157 = (v7914 ^ v7231)
  t158 = (v7923 + v7916)
  t159 = (v7925 * v7216)
  t160 = (v7941 & v7939)
  t161 = (v7933 + v7937)
  t162 = (v7950 & v7939)
  t163 = (v7809 * v7764)
  t164 = (v7974 >> 0x25)
  t165 = (v7933 >> 0x25)
  t166 = zext<?>(v8000)
  t167 = (v8001 << 0x25)
  t168 = (v8009 | v7952)
  t169 = (v8025 ^ v8023)
  t170 = (v8027 * v8023)
  t171 = (v8038 >> 0x3c)
  t172 = (v8047 >> 0x20)
  t173 = (v8049 >> (zext<64>(extract<7:0>(v8040)) & 0x3f))
  t174 = (v8056 ^ v8034)
  t175 = (v8072 ^ v8070)
  t176 = (v8074 * v8070)
  t177 = (v8085 >> 0x3c)
  t178 = (v8094 >> 0x20)
  t179 = (v8096 >> (zext<64>(extract<7:0>(v8087)) & 0x3f))
  t180 = (v8063 * v8023)
  t181 = (v8103 ^ v8081)
  t182 = (v8114 * v8070)
  t183 = (v8110 ^ v8121)
  t184 = (v8132 ^ v8125)
  t185 = concat(0x0, ((v8146 == 0) ? 0x1 : 0x0))
  t186 = (v8174 ^ v8172)
  t187 = (v8176 * v8172)
  t188 = (v8187 >> 0x3c)
  t189 = (v8196 >> 0x20)
  t190 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
  t191 = (v8205 ^ v8183)
  t192 = (v8212 * v8172)
  t193 = (v8219 ^ v8121)
  t194 = (v8241 ^ v8223)
  t195 = concat(0x0, ((v8255 == 0) ? 0x1 : 0x0))
  t196 = (v8283 ^ v8281)
  t197 = (v8285 * v8281)
  t198 = (v8296 >> 0x3c)
  t199 = (v8305 >> 0x20)
  t200 = (v8307 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
  t201 = (v8314 ^ v8292)
  t202 = (v8321 * v8281)
  t203 = (v8328 ^ v8121)
  t204 = concat(0x0, ((v8361 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((v8361 == 0) ? 0x1 : 0x0))
  t206 = (v8391 ^ v8389)
  t207 = (v8393 * v8389)
  t208 = (v8404 >> 0x3c)
  t209 = (v8413 >> 0x20)
  t210 = (v8415 >> (zext<64>(extract<7:0>(v8406)) & 0x3f))
  t211 = (v8422 ^ v8400)
  t212 = (v8429 * v8389)
  t213 = (v8442 ^ v8440)
  t214 = (v8444 * v8440)
  t215 = (v8455 >> 0x3c)
  t216 = (v8464 >> 0x20)
  t217 = (v8466 >> (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t218 = (v8473 ^ v8451)
  t219 = (v8480 * v8440)
  t220 = (v8487 ^ v8436)
  t221 = (v8498 ^ v8491)
  t222 = (v8522 ^ v8520)
  t223 = (v8535 * v8520)
  t224 = (v8546 >> 0x3c)
  t225 = (v8555 >> 0x20)
  t226 = (v8557 >> (zext<64>(extract<7:0>(v8548)) & 0x3f))
  t227 = (v8564 ^ v8542)
  t228 = (v8571 * v8520)
  t229 = (v8578 ^ v8436)
  t230 = (v8589 ^ v8582)
  t231 = (v8609 | v8591)
  t232 = concat(extract<63:8>(v8611), ((v8616 == 1) ? 0x1 : 0x0))
  t233 = (v8622 ^ v8620)
  t234 = (v8624 * v8620)
  t235 = (v8635 >> 0x3c)
  t236 = (v8644 >> 0x20)
  t237 = (v8646 >> (zext<64>(extract<7:0>(v8637)) & 0x3f))
  t238 = (v8653 ^ v8631)
  t239 = (v8660 * v8620)
  t240 = concat(extract<63:8>(v8611), (((v8616 == 1) ? 0x1 : 0x0) & (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0)))
  t241 = (v8667 ^ v8436)
  t242 = (v8685 ^ v8678)
  t243 = concat(0x0, ((v8692 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v8710)
  t245 = zext<?>(v8713)
  t246 = (v8749 * v8734)
  t247 = (v8757 ^ v8755)
  t248 = (v8759 * v8755)
  t249 = (v8770 >> 0x3c)
  t250 = (v8779 >> 0x20)
  t251 = (v8781 >> (zext<64>(extract<7:0>(v8772)) & 0x3f))
  t252 = (v8799 ^ v8797)
  t253 = (v8801 * v8797)
  t254 = (v8812 >> 0x3c)
  t255 = (v8821 >> 0x20)
  t256 = (v8823 >> (zext<64>(extract<7:0>(v8814)) & 0x3f))
  t257 = (v8788 ^ v8766)
  t258 = (v8837 * v8755)
  t259 = (v8830 ^ v8808)
  t260 = (v8848 * v8797)
  t261 = (v8844 ^ v8855)
  t262 = (v8866 ^ v8859)
  t263 = (v8877 ^ v8875)
  t264 = (v8879 * v8875)
  t265 = (v8890 >> 0x3c)
  t266 = (v8899 >> 0x20)
  t267 = (v8901 >> (zext<64>(extract<7:0>(v8892)) & 0x3f))
  t268 = (v8908 ^ v8886)
  t269 = (v8915 * v8875)
  t270 = (v8922 ^ v8855)
  t271 = (v8944 ^ v8926)
  t272 = zext<?>(v8955)
  t273 = concat(extract<63:8>(v8956), (extract<7:0>(v8953) & (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0)))
  t274 = (v8946 | v8868)
  t275 = concat(extract<63:8>(v8965), ((v8970 == 1) ? 0x1 : 0x0))
  t276 = (v8976 ^ v8974)
  t277 = (v8978 * v8974)
  t278 = (v8989 >> 0x3c)
  t279 = (v8998 >> 0x20)
  t280 = (v9000 >> (zext<64>(extract<7:0>(v8991)) & 0x3f))
  t281 = concat(extract<63:8>(v8965), (((v8970 == 1) ? 0x1 : 0x0) & (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0)))
  t282 = (v9007 ^ v8985)
  t283 = (v9021 * v8974)
  t284 = (v9028 ^ v8855)
  t285 = concat(0x0, ((v9047 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v9054)
  t287 = zext<?>(v9057)
  t288 = (v9076 | v8159)
  t289 = (v9085 | v8721)
  t290 = zext<?>(v9106)
  t291 = (v9120 | v9107)
  t292 = (v9122 | v9087)
  t293 = (v9129 | v8376)
  t294 = (v9136 | v9078)
  t295 = (v9150 * v9143)
  t296 = (v9198 + v9152)
  t297 = (v9200 * v6075)
  t298 = (v9432 + v2057)
  t299 = zext<?>(v9778)
  t300 = concat(extract<63:8>(v9779), ((((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9781)))
  t301 = zext<?>(v9801)
  t302 = (v9792 * v9802)
  t303 = (v9819 | v8141)
  t304 = concat(extract<63:8>(v9821), ((v9826 == 1) ? 0x1 : 0x0))
  t305 = concat(extract<63:8>(v9821), (((v9826 == 1) ? 0x1 : 0x0) & (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0)))
  t306 = zext<?>(v9838)
  t307 = zext<?>(v9843)
  t308 = (v8016 ^ v9851)
  t309 = (v9853 * v9851)
  t310 = (v9864 >> 0x3c)
  t311 = (v9873 >> 0x20)
  t312 = (v9875 >> (zext<64>(extract<7:0>(v9866)) & 0x3f))
  t313 = (v9882 ^ v9860)
  t314 = (v9889 * v9851)
  t315 = (v9896 ^ v8121)
  t316 = (v9918 - v9768)
  t317 = (v9920 - v9815)
  t318 = (v9936 + v9928)
  t319 = (v9948 ^ v9946)
  t320 = (v9950 * v9946)
  t321 = (v9961 >> 0x3c)
  t322 = (v9970 >> 0x20)
  t323 = (v9972 >> (zext<64>(extract<7:0>(v9963)) & 0x3f))
  t324 = (v9979 ^ v9957)
  t325 = (v9986 * v9946)
  t326 = (v9993 ^ v8436)
  t327 = (v9938 * v9844)
  t328 = (v10019 - v9768)
  t329 = (v10021 - v9815)
  t330 = (v10029 - v10015)
  t331 = (v10045 + v10037)
  t332 = (v10047 * v10055)
  t333 = (v9815 + v10015)
  t334 = (v10061 + v9768)
  t335 = (v10063 + v10057)
  t336 = (v10073 - v10065)
  t337 = (v10085 ^ v10083)
  t338 = (v10087 * v10083)
  t339 = (v10098 >> 0x3c)
  t340 = (v10107 >> 0x20)
  t341 = (v10109 >> (zext<64>(extract<7:0>(v10100)) & 0x3f))
  t342 = (v10116 ^ v10094)
  t343 = (v10123 * v10083)
  t344 = (v10130 ^ v8855)
  t345 = (v10134 - v9768)
  t346 = (v10141 - v9815)
  t347 = (v10149 - v10015)
  t348 = (v10075 * v10165)
  t349 = (v10157 - v10057)
  t350 = (v10171 - v10167)
  t351 = (v10187 + v10179)
  t352 = (v9768 + v9550)
  t353 = (v10197 + v10061)
  t354 = (v10205 + v10057)
  t355 = (v10213 + v10167)
  t356 = (v10229 + v10221)
  t357 = (v10189 * v10239)
  t358 = (v10231 + v10241)
  t359 = concat(0x0, (((v8146 == 0) ? 0x1 : 0x0) | v8386))
  t360 = concat(0x0, (((v8255 == 0) ? 0x1 : 0x0) | ((v7670 == 1) ? 0x1 : 0x0)))
  t361 = concat(0x0, ((((v8255 == 0) ? 0x1 : 0x0) | ((v7670 == 1) ? 0x1 : 0x0)) | (((v8146 == 0) ? 0x1 : 0x0) | v8386)))
  t362 = (v10295 ^ v9781)
  t363 = (v10306 + v10299)
  t364 = (v10316 - v10318)
  t365 = zext<?>(v10329)
  t366 = zext<?>(v10334)
  t367 = zext<?>(v10342)
  t368 = (v10320 * v10343)
  t369 = (v8751 - v10318)
  t370 = (v10365 - v10361)
  t371 = (v10239 | v10165)
  t372 = (v10373 * v10381)
  t373 = (v10388 + v10361)
  t374 = (v10403 + v10318)
  t375 = -(v10299)
  t376 = (v10429 + v10421)
  t377 = (v10439 | v8500)
  t378 = (v10441 | v8591)
  t379 = concat(0x7fff001fee, ((v10453 == 0) ? 0x1 : 0x0))
  t380 = (v10496 ^ v10297)
  t381 = (v10507 ^ v10505)
  t382 = concat(extract<63:8>(v10505), ~(extract<7:0>(v10505)))
  t383 = concat(0x7fff001fee, (((v10453 == 0) ? 0x1 : 0x0) | ((v7670 == 1) ? 0x1 : 0x0)))
  t384 = concat(extract<63:8>(v10505), (~(extract<7:0>(v10505)) | ((v7670 == 1) ? 0x1 : 0x0)))
  t385 = zext<?>(v10544)
  t386 = zext<?>(v10547)
  t387 = zext<?>(v10556)
  t388 = zext<?>(v10559)
  t389 = (v10560 | v10381)
  t390 = (v10567 * v10431)
  t391 = (v10574 + v10308)
  t392 = (v10599 - v10498)
  t393 = (v10609 + v10601)
  t394 = (v10682 * v10332)
  t395 = (v10672 - v10686)
  t396 = (v10709 + v10701)
  t397 = (v10711 * v9844)
  t398 = (v10701 - v10719)
  t399 = (v10680 + v10734)
  t400 = (v10742 * v10055)
  t401 = (v10734 - v10750)
  t402 = (v10762 + v10754)
  t403 = (v10764 * v10772)
  t404 = (v10772 | v10684)
  t405 = (v10778 | v9087)
  t406 = (v10792 | v9844)
  t407 = (v10799 * v10611)
  t408 = (v10825 + v10498)
  t409 = (v10827 + v10823)
  t410 = (v10876 | v10785)
  t411 = (v10885 | v10806)
  t412 = (v10892 * v9436)
  t413 = (v10899 + v10907)
  t414 = (v10932 - v10934)
  t415 = (v10936 * v10944)
  t416 = (v10946 + v10934)
  t417 = (v10934 * v10952)
  t418 = (v10954 - v10946)
  t419 = (v10958 * v10966)
  t420 = (v10968 + v10950)
  t421 = (v10308 - v10991)
  t422 = (v10993 * v10944)
  t423 = (v10905 - v10991)
  t424 = (v10991 + v11001)
  t425 = (v11005 - v11001)
  t426 = (v11021 * v10966)
  t427 = (v11029 + v11013)
  t428 = (v11088 - v11086)
  t429 = (v11076 + v11086)
  t430 = (v11086 - v11078)
  t431 = (v11114 + v10509)
  t432 = (v11122 - v11072)
  t433 = (v11138 + v11130)
  t434 = (v11148 * v9802)
  t435 = (v11078 + v11072)
  t436 = (v11154 + v11150)
  t437 = (v11140 - v11150)
  t438 = (v11178 - v11162)
  t439 = (v11180 * v11188)
  t440 = (v11170 - v11190)
  t441 = (v11190 + v11162)
  t442 = (v11210 + v11202)
  t443 = (v11194 * v11220)
  t444 = (v11212 + v11222)
  t445 = (v11245 + v11090)
  t446 = (v11247 * v11188)
  t447 = (v11259 - v11255)
  t448 = (v11269 + v11261)
  t449 = (v11271 * v11220)
  t450 = (v11098 + v11255)
  t451 = (v11291 + v11283)
  t452 = (v11293 + v11279)
  t453 = (v10754 - v10774)
  t454 = (v11328 + v11320)
  t455 = (v11330 * v9058)
  t456 = (v11342 + v10686)
  t457 = (v11350 + v10719)
  t458 = (v11358 + v10750)
  t459 = (v11366 + v10774)
  t460 = (v11374 + v11338)
  t461 = (v11390 + v11382)
  t462 = (v11392 + v10245)
  t463 = (v11586 * v11584)
  t464 = (v11592 >> 0x20)
  t465 = (v11601 >> 0x3c)
  t466 = (v11610 >> (zext<64>(extract<7:0>(v11603)) & 0x3f))
  t467 = (v11612 ^ v11588)
  t468 = (v11627 * v11584)
  t469 = (v11634 ^ v11582)
  t470 = (v11594 >> (zext<64>(extract<7:0>(v11603)) & 0x3f))
  t471 = (v11645 ^ v11588)
  t472 = (v11652 * v11584)
  t473 = (v11659 ^ v11582)
  t474 = (v11670 * v11663)
  t475 = (v11676 ^ v11672)
  t476 = (v11702 * v11638)
  t477 = -(v11704)
  t478 = (v11735 * v11663)
  t479 = (v11741 ^ v11737)
  t480 = (v11750 * v11638)
  t481 = -(v11752)
  t482 = (v11678 + v11492)
  t483 = (v11787 * v11663)
  t484 = (v11793 ^ v11789)
  t485 = concat(extract<63:8>(v11802), 0x0)
  t486 = concat(extract<63:8>(v11802), 0x8)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2050)
  t495 = extract<55:48>(v2050)
  t496 = extract<47:40>(v2050)
  t497 = extract<39:32>(v2050)
  t498 = extract<31:24>(v2050)
  t499 = extract<23:16>(v2050)
  t500 = extract<15:8>(v2050)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2058)
  t509 = extract<55:48>(v2058)
  t510 = extract<47:40>(v2058)
  t511 = extract<39:32>(v2058)
  t512 = extract<31:24>(v2058)
  t513 = extract<23:16>(v2058)
  t514 = extract<15:8>(v2058)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v2403)
  t551 = extract<55:48>(v2403)
  t552 = extract<47:40>(v2403)
  t553 = extract<39:32>(v2403)
  t554 = extract<31:24>(v2403)
  t555 = extract<23:16>(v2403)
  t556 = extract<15:8>(v2403)
  t557 = extract<63:56>(v2059)
  t558 = extract<55:48>(v2059)
  t559 = extract<47:40>(v2059)
  t560 = extract<39:32>(v2059)
  t561 = extract<31:24>(v2059)
  t562 = extract<23:16>(v2059)
  t563 = extract<15:8>(v2059)
  t564 = extract<63:56>(v2049)
  t565 = extract<55:48>(v2049)
  t566 = extract<47:40>(v2049)
  t567 = extract<39:32>(v2049)
  t568 = extract<31:24>(v2049)
  t569 = extract<23:16>(v2049)
  t570 = extract<15:8>(v2049)
  t571 = extract<63:56>(v3057)
  t572 = extract<55:48>(v3057)
  t573 = extract<47:40>(v3057)
  t574 = extract<39:32>(v3057)
  t575 = extract<31:24>(v3057)
  t576 = extract<23:16>(v3057)
  t577 = extract<15:8>(v3057)
  t578 = extract<63:56>(v3083)
  t579 = extract<55:48>(v3083)
  t580 = extract<47:40>(v3083)
  t581 = extract<39:32>(v3083)
  t582 = extract<31:24>(v3083)
  t583 = extract<23:16>(v3083)
  t584 = extract<15:8>(v3083)
  t585 = extract<63:56>(v3096)
  t586 = extract<55:48>(v3096)
  t587 = extract<47:40>(v3096)
  t588 = extract<39:32>(v3096)
  t589 = extract<31:24>(v3096)
  t590 = extract<23:16>(v3096)
  t591 = extract<15:8>(v3096)
  t592 = extract<63:56>(v3122)
  t593 = extract<55:48>(v3122)
  t594 = extract<47:40>(v3122)
  t595 = extract<39:32>(v3122)
  t596 = extract<31:24>(v3122)
  t597 = extract<23:16>(v3122)
  t598 = extract<15:8>(v3122)
  t599 = extract<63:56>(v3137)
  t600 = extract<55:48>(v3137)
  t601 = extract<47:40>(v3137)
  t602 = extract<39:32>(v3137)
  t603 = extract<31:24>(v3137)
  t604 = extract<23:16>(v3137)
  t605 = extract<15:8>(v3137)
  t606 = extract<63:56>(v3373)
  t607 = extract<55:48>(v3373)
  t608 = extract<47:40>(v3373)
  t609 = extract<39:32>(v3373)
  t610 = extract<31:24>(v3373)
  t611 = extract<23:16>(v3373)
  t612 = extract<15:8>(v3373)
  t613 = extract<63:56>(v3135)
  t614 = extract<55:48>(v3135)
  t615 = extract<47:40>(v3135)
  t616 = extract<39:32>(v3135)
  t617 = extract<31:24>(v3135)
  t618 = extract<23:16>(v3135)
  t619 = extract<15:8>(v3135)
  t620 = extract<63:56>(v3675)
  t621 = extract<55:48>(v3675)
  t622 = extract<47:40>(v3675)
  t623 = extract<39:32>(v3675)
  t624 = extract<31:24>(v3675)
  t625 = extract<23:16>(v3675)
  t626 = extract<15:8>(v3675)
  t627 = extract<63:56>(v3759)
  t628 = extract<55:48>(v3759)
  t629 = extract<47:40>(v3759)
  t630 = extract<39:32>(v3759)
  t631 = extract<31:24>(v3759)
  t632 = extract<23:16>(v3759)
  t633 = extract<15:8>(v3759)
  t634 = extract<63:56>(v4349)
  t635 = extract<55:48>(v4349)
  t636 = extract<47:40>(v4349)
  t637 = extract<39:32>(v4349)
  t638 = extract<31:24>(v4349)
  t639 = extract<23:16>(v4349)
  t640 = extract<15:8>(v4349)
  t641 = (v4444 - v4451)
  t642 = (extract<31:0>(v4463) & extract<31:0>(v4391))
  t643 = extract<63:56>(v4466)
  t644 = extract<55:48>(v4466)
  t645 = extract<47:40>(v4466)
  t646 = extract<39:32>(v4466)
  t647 = extract<31:24>(v4465)
  t648 = extract<23:16>(v4465)
  t649 = extract<15:8>(v4465)
  t650 = extract<63:56>(v5713)
  t651 = extract<55:48>(v5713)
  t652 = extract<47:40>(v5713)
  t653 = extract<39:32>(v5713)
  t654 = extract<31:24>(v5713)
  t655 = extract<23:16>(v5713)
  t656 = extract<15:8>(v5713)
  t657 = extract<63:56>(v5779)
  t658 = extract<55:48>(v5779)
  t659 = extract<47:40>(v5779)
  t660 = extract<39:32>(v5779)
  t661 = extract<31:24>(v5779)
  t662 = extract<23:16>(v5779)
  t663 = extract<15:8>(v5779)
  t664 = extract<63:56>(v5913)
  t665 = extract<55:48>(v5913)
  t666 = extract<47:40>(v5913)
  t667 = extract<39:32>(v5913)
  t668 = extract<31:24>(v5913)
  t669 = extract<23:16>(v5913)
  t670 = extract<15:8>(v5913)
  t671 = extract<63:56>(v6075)
  t672 = extract<55:48>(v6075)
  t673 = extract<47:40>(v6075)
  t674 = extract<39:32>(v6075)
  t675 = extract<31:24>(v6075)
  t676 = extract<23:16>(v6075)
  t677 = extract<15:8>(v6075)
  t678 = extract<63:56>(v6106)
  t679 = extract<55:48>(v6106)
  t680 = extract<47:40>(v6106)
  t681 = extract<39:32>(v6106)
  t682 = extract<31:24>(v6106)
  t683 = extract<23:16>(v6106)
  t684 = extract<15:8>(v6106)
  t685 = extract<63:56>(v6219)
  t686 = extract<55:48>(v6219)
  t687 = extract<47:40>(v6219)
  t688 = extract<39:32>(v6219)
  t689 = extract<31:24>(v6219)
  t690 = extract<23:16>(v6219)
  t691 = extract<15:8>(v6219)
  t692 = extract<63:56>(v6234)
  t693 = extract<55:48>(v6234)
  t694 = extract<47:40>(v6234)
  t695 = extract<39:32>(v6234)
  t696 = extract<31:24>(v6234)
  t697 = extract<23:16>(v6234)
  t698 = extract<15:8>(v6234)
  t699 = extract<63:56>(v6259)
  t700 = extract<55:48>(v6259)
  t701 = extract<47:40>(v6259)
  t702 = extract<39:32>(v6259)
  t703 = extract<31:24>(v6259)
  t704 = extract<23:16>(v6259)
  t705 = extract<15:8>(v6259)
  t706 = extract<63:56>(v6368)
  t707 = extract<55:48>(v6368)
  t708 = extract<47:40>(v6368)
  t709 = extract<39:32>(v6368)
  t710 = extract<31:24>(v6368)
  t711 = extract<23:16>(v6368)
  t712 = extract<15:8>(v6368)
  t713 = extract<63:56>(v6453)
  t714 = extract<55:48>(v6453)
  t715 = extract<47:40>(v6453)
  t716 = extract<39:32>(v6453)
  t717 = extract<31:24>(v6453)
  t718 = extract<23:16>(v6453)
  t719 = extract<15:8>(v6453)
  t720 = extract<63:56>(v6592)
  t721 = extract<55:48>(v6592)
  t722 = extract<47:40>(v6592)
  t723 = extract<39:32>(v6592)
  t724 = extract<31:24>(v6592)
  t725 = extract<23:16>(v6592)
  t726 = extract<15:8>(v6592)
  t727 = extract<63:56>(v6686)
  t728 = extract<55:48>(v6686)
  t729 = extract<47:40>(v6686)
  t730 = extract<39:32>(v6686)
  t731 = extract<31:24>(v6686)
  t732 = extract<23:16>(v6686)
  t733 = extract<15:8>(v6686)
  t734 = extract<63:56>(v6842)
  t735 = extract<55:48>(v6842)
  t736 = extract<47:40>(v6842)
  t737 = extract<39:32>(v6842)
  t738 = extract<31:24>(v6842)
  t739 = extract<23:16>(v6842)
  t740 = extract<15:8>(v6842)
  t741 = extract<63:56>(v6961)
  t742 = extract<55:48>(v6961)
  t743 = extract<47:40>(v6961)
  t744 = extract<39:32>(v6961)
  t745 = extract<31:24>(v6961)
  t746 = extract<23:16>(v6961)
  t747 = extract<15:8>(v6961)
  t748 = extract<63:56>(v6990)
  t749 = extract<55:48>(v6990)
  t750 = extract<47:40>(v6990)
  t751 = extract<39:32>(v6990)
  t752 = extract<31:24>(v6990)
  t753 = extract<23:16>(v6990)
  t754 = extract<15:8>(v6990)
  t755 = extract<63:56>(v7019)
  t756 = extract<55:48>(v7019)
  t757 = extract<47:40>(v7019)
  t758 = extract<39:32>(v7019)
  t759 = extract<31:24>(v7019)
  t760 = extract<23:16>(v7019)
  t761 = extract<15:8>(v7019)
  t762 = extract<63:56>(v7048)
  t763 = extract<55:48>(v7048)
  t764 = extract<47:40>(v7048)
  t765 = extract<39:32>(v7048)
  t766 = extract<31:24>(v7048)
  t767 = extract<23:16>(v7048)
  t768 = extract<15:8>(v7048)
  t769 = extract<63:56>(v7189)
  t770 = extract<55:48>(v7189)
  t771 = extract<47:40>(v7189)
  t772 = extract<39:32>(v7189)
  t773 = extract<31:24>(v7189)
  t774 = extract<23:16>(v7189)
  t775 = extract<15:8>(v7189)
  t776 = (v7231 - v7659)
  t777 = (v7231 - v7689)
  t778 = (v7231 - v7747)
  t779 = extract<63:56>(v7811)
  t780 = extract<55:48>(v7811)
  t781 = extract<47:40>(v7811)
  t782 = extract<39:32>(v7811)
  t783 = extract<31:24>(v7811)
  t784 = extract<23:16>(v7811)
  t785 = extract<15:8>(v7811)
  t786 = extract<63:56>(v7231)
  t787 = extract<55:48>(v7231)
  t788 = extract<47:40>(v7231)
  t789 = extract<39:32>(v7231)
  t790 = extract<31:24>(v7231)
  t791 = extract<23:16>(v7231)
  t792 = extract<15:8>(v7231)
  t793 = extract<63:56>(v7895)
  t794 = extract<55:48>(v7895)
  t795 = extract<47:40>(v7895)
  t796 = extract<39:32>(v7895)
  t797 = extract<31:24>(v7895)
  t798 = extract<23:16>(v7895)
  t799 = extract<15:8>(v7895)
  t800 = extract<63:56>(v7959)
  t801 = extract<55:48>(v7959)
  t802 = extract<47:40>(v7959)
  t803 = extract<39:32>(v7959)
  t804 = extract<31:24>(v7959)
  t805 = extract<23:16>(v7959)
  t806 = extract<15:8>(v7959)
  t807 = (v7952 - v7943)
  t808 = ((extract<31:0>(v7985) + extract<31:0>(v7978)) + zext<?>(v7994))
  t809 = extract<63:56>(v8141)
  t810 = extract<55:48>(v8141)
  t811 = extract<47:40>(v8141)
  t812 = extract<39:32>(v8141)
  t813 = extract<31:24>(v8141)
  t814 = extract<23:16>(v8141)
  t815 = extract<15:8>(v8141)
  t816 = extract<63:56>(v8121)
  t817 = extract<55:48>(v8121)
  t818 = extract<47:40>(v8121)
  t819 = extract<39:32>(v8121)
  t820 = extract<31:24>(v8121)
  t821 = extract<23:16>(v8121)
  t822 = extract<15:8>(v8121)
  t823 = extract<63:56>(v8250)
  t824 = extract<55:48>(v8250)
  t825 = extract<47:40>(v8250)
  t826 = extract<39:32>(v8250)
  t827 = extract<31:24>(v8250)
  t828 = extract<23:16>(v8250)
  t829 = extract<15:8>(v8250)
  t830 = (v8332 - v8339)
  t831 = extract<63:56>(v8500)
  t832 = extract<55:48>(v8500)
  t833 = extract<47:40>(v8500)
  t834 = extract<39:32>(v8500)
  t835 = extract<31:24>(v8500)
  t836 = extract<23:16>(v8500)
  t837 = extract<15:8>(v8500)
  t838 = extract<63:56>(v7976)
  t839 = extract<55:48>(v7976)
  t840 = extract<47:40>(v7976)
  t841 = extract<39:32>(v7976)
  t842 = extract<31:24>(v7976)
  t843 = extract<23:16>(v7976)
  t844 = extract<15:8>(v7976)
  t845 = extract<63:56>(v8591)
  t846 = extract<55:48>(v8591)
  t847 = extract<47:40>(v8591)
  t848 = extract<39:32>(v8591)
  t849 = extract<31:24>(v8591)
  t850 = extract<23:16>(v8591)
  t851 = extract<15:8>(v8591)
  t852 = extract<63:56>(v8687)
  t853 = extract<55:48>(v8687)
  t854 = extract<47:40>(v8687)
  t855 = extract<39:32>(v8687)
  t856 = extract<31:24>(v8687)
  t857 = extract<23:16>(v8687)
  t858 = extract<15:8>(v8687)
  t859 = (((v8616 == 1) ? 0x1 : 0x0) & (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0))
  t860 = zext<?>(v8709)
  t861 = (extract<31:0>(v8707) & v8710)
  t862 = extract<63:56>(v8714)
  t863 = extract<55:48>(v8714)
  t864 = extract<47:40>(v8714)
  t865 = extract<39:32>(v8714)
  t866 = extract<31:24>(v8713)
  t867 = extract<23:16>(v8713)
  t868 = extract<15:8>(v8713)
  t869 = extract<63:56>(v8734)
  t870 = extract<55:48>(v8734)
  t871 = extract<47:40>(v8734)
  t872 = extract<39:32>(v8734)
  t873 = extract<31:24>(v8734)
  t874 = extract<23:16>(v8734)
  t875 = extract<15:8>(v8734)
  t876 = extract<63:56>(v8855)
  t877 = extract<55:48>(v8855)
  t878 = extract<47:40>(v8855)
  t879 = extract<39:32>(v8855)
  t880 = extract<31:24>(v8855)
  t881 = extract<23:16>(v8855)
  t882 = extract<15:8>(v8855)
  t883 = extract<31:0>(v8953)
  t884 = (v9032 - v9039)
  t885 = (((v8970 == 1) ? 0x1 : 0x0) & (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0))
  t886 = zext<?>(v9053)
  t887 = (extract<31:0>(v9051) & v9054)
  t888 = extract<63:56>(v9058)
  t889 = extract<55:48>(v9058)
  t890 = extract<47:40>(v9058)
  t891 = extract<39:32>(v9058)
  t892 = extract<31:24>(v9057)
  t893 = extract<23:16>(v9057)
  t894 = extract<15:8>(v9057)
  t895 = extract<63:56>(v9087)
  t896 = extract<55:48>(v9087)
  t897 = extract<47:40>(v9087)
  t898 = extract<39:32>(v9087)
  t899 = extract<31:24>(v9087)
  t900 = extract<23:16>(v9087)
  t901 = extract<15:8>(v9087)
  t902 = (extract<7:0>(v8953) & (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0))
  t903 = zext<?>(v9105)
  t904 = extract<63:56>(v9107)
  t905 = extract<55:48>(v9107)
  t906 = extract<47:40>(v9107)
  t907 = extract<39:32>(v9107)
  t908 = extract<31:24>(v9106)
  t909 = extract<23:16>(v9106)
  t910 = extract<15:8>(v9106)
  t911 = extract<63:56>(v9415)
  t912 = extract<55:48>(v9415)
  t913 = extract<47:40>(v9415)
  t914 = extract<39:32>(v9415)
  t915 = extract<31:24>(v9415)
  t916 = extract<23:16>(v9415)
  t917 = extract<15:8>(v9415)
  t918 = extract<63:56>(v9436)
  t919 = extract<55:48>(v9436)
  t920 = extract<47:40>(v9436)
  t921 = extract<39:32>(v9436)
  t922 = extract<31:24>(v9436)
  t923 = extract<23:16>(v9436)
  t924 = extract<15:8>(v9436)
  t925 = extract<63:56>(v9550)
  t926 = extract<55:48>(v9550)
  t927 = extract<47:40>(v9550)
  t928 = extract<39:32>(v9550)
  t929 = extract<31:24>(v9550)
  t930 = extract<23:16>(v9550)
  t931 = extract<15:8>(v9550)
  t932 = extract<63:56>(v9563)
  t933 = extract<55:48>(v9563)
  t934 = extract<47:40>(v9563)
  t935 = extract<39:32>(v9563)
  t936 = extract<31:24>(v9563)
  t937 = extract<23:16>(v9563)
  t938 = extract<15:8>(v9563)
  t939 = extract<63:56>(v9576)
  t940 = extract<55:48>(v9576)
  t941 = extract<47:40>(v9576)
  t942 = extract<39:32>(v9576)
  t943 = extract<31:24>(v9576)
  t944 = extract<23:16>(v9576)
  t945 = extract<15:8>(v9576)
  t946 = extract<63:56>(v9589)
  t947 = extract<55:48>(v9589)
  t948 = extract<47:40>(v9589)
  t949 = extract<39:32>(v9589)
  t950 = extract<31:24>(v9589)
  t951 = extract<23:16>(v9589)
  t952 = extract<15:8>(v9589)
  t953 = extract<63:56>(v9604)
  t954 = extract<55:48>(v9604)
  t955 = extract<47:40>(v9604)
  t956 = extract<39:32>(v9604)
  t957 = extract<31:24>(v9604)
  t958 = extract<23:16>(v9604)
  t959 = extract<15:8>(v9604)
  t960 = extract<31:0>(v9776)
  t961 = ((((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9781))
  t962 = zext<?>(v9800)
  t963 = extract<63:56>(v9802)
  t964 = extract<55:48>(v9802)
  t965 = extract<47:40>(v9802)
  t966 = extract<39:32>(v9802)
  t967 = extract<31:24>(v9801)
  t968 = extract<23:16>(v9801)
  t969 = extract<15:8>(v9801)
  t970 = (((v9826 == 1) ? 0x1 : 0x0) & (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0))
  t971 = zext<?>(v9837)
  t972 = (extract<31:0>(v9841) & v9838)
  t973 = extract<63:56>(v9900)
  t974 = extract<55:48>(v9900)
  t975 = extract<47:40>(v9900)
  t976 = extract<39:32>(v9900)
  t977 = extract<31:24>(v9900)
  t978 = extract<23:16>(v9900)
  t979 = extract<15:8>(v9900)
  t980 = extract<63:56>(v9997)
  t981 = extract<55:48>(v9997)
  t982 = extract<47:40>(v9997)
  t983 = extract<39:32>(v9997)
  t984 = extract<31:24>(v9997)
  t985 = extract<23:16>(v9997)
  t986 = extract<15:8>(v9997)
  t987 = extract<63:56>(v10245)
  t988 = extract<55:48>(v10245)
  t989 = extract<47:40>(v10245)
  t990 = extract<39:32>(v10245)
  t991 = extract<31:24>(v10245)
  t992 = extract<23:16>(v10245)
  t993 = extract<15:8>(v10245)
  t994 = ((((v8255 == 0) ? 0x1 : 0x0) | ((v7670 == 1) ? 0x1 : 0x0)) | (((v8146 == 0) ? 0x1 : 0x0) | v8386))
  t995 = zext<?>(v10328)
  t996 = (v10329 & v9801)
  t997 = (v10334 | v8713)
  t998 = extract<63:56>(v10343)
  t999 = extract<55:48>(v10343)
  t1000 = extract<47:40>(v10343)
  t1001 = extract<39:32>(v10343)
  t1002 = extract<31:24>(v10342)
  t1003 = extract<23:16>(v10342)
  t1004 = extract<15:8>(v10342)
  t1005 = extract<63:56>(v10381)
  t1006 = extract<55:48>(v10381)
  t1007 = extract<47:40>(v10381)
  t1008 = extract<39:32>(v10381)
  t1009 = extract<31:24>(v10381)
  t1010 = extract<23:16>(v10381)
  t1011 = extract<15:8>(v10381)
  t1012 = extract<63:56>(v10253)
  t1013 = extract<55:48>(v10253)
  t1014 = extract<47:40>(v10253)
  t1015 = extract<39:32>(v10253)
  t1016 = extract<31:24>(v10253)
  t1017 = extract<23:16>(v10253)
  t1018 = extract<15:8>(v10253)
  t1019 = extract<63:56>(v10411)
  t1020 = extract<55:48>(v10411)
  t1021 = extract<47:40>(v10411)
  t1022 = extract<39:32>(v10411)
  t1023 = extract<31:24>(v10411)
  t1024 = extract<23:16>(v10411)
  t1025 = extract<15:8>(v10411)
  t1026 = extract<63:56>(v10479)
  t1027 = extract<55:48>(v10479)
  t1028 = extract<47:40>(v10479)
  t1029 = extract<39:32>(v10479)
  t1030 = extract<31:24>(v10479)
  t1031 = extract<23:16>(v10479)
  t1032 = extract<15:8>(v10479)
  t1033 = extract<63:56>(v10509)
  t1034 = extract<55:48>(v10509)
  t1035 = extract<47:40>(v10509)
  t1036 = extract<39:32>(v10509)
  t1037 = extract<31:24>(v10509)
  t1038 = extract<23:16>(v10509)
  t1039 = extract<15:8>(v10509)
  t1040 = (~(extract<7:0>(v10505)) | ((v7670 == 1) ? 0x1 : 0x0))
  t1041 = zext<?>(v10543)
  t1042 = (v10544 | v9843)
  t1043 = (((v10453 == 0) ? 0x1 : 0x0) | ((v7670 == 1) ? 0x1 : 0x0))
  t1044 = zext<?>(v10555)
  t1045 = (v10556 & v10547)
  t1046 = extract<63:56>(v10578)
  t1047 = extract<55:48>(v10578)
  t1048 = extract<47:40>(v10578)
  t1049 = extract<39:32>(v10578)
  t1050 = extract<31:24>(v10578)
  t1051 = extract<23:16>(v10578)
  t1052 = extract<15:8>(v10578)
  t1053 = extract<63:56>(v10686)
  t1054 = extract<55:48>(v10686)
  t1055 = extract<47:40>(v10686)
  t1056 = extract<39:32>(v10686)
  t1057 = extract<31:24>(v10686)
  t1058 = extract<23:16>(v10686)
  t1059 = extract<15:8>(v10686)
  t1060 = extract<63:56>(v10719)
  t1061 = extract<55:48>(v10719)
  t1062 = extract<47:40>(v10719)
  t1063 = extract<39:32>(v10719)
  t1064 = extract<31:24>(v10719)
  t1065 = extract<23:16>(v10719)
  t1066 = extract<15:8>(v10719)
  t1067 = extract<63:56>(v9844)
  t1068 = extract<55:48>(v9844)
  t1069 = extract<47:40>(v9844)
  t1070 = extract<39:32>(v9844)
  t1071 = extract<31:24>(v9843)
  t1072 = extract<23:16>(v9843)
  t1073 = extract<15:8>(v9843)
  t1074 = extract<63:56>(v10835)
  t1075 = extract<55:48>(v10835)
  t1076 = extract<47:40>(v10835)
  t1077 = extract<39:32>(v10835)
  t1078 = extract<31:24>(v10835)
  t1079 = extract<23:16>(v10835)
  t1080 = extract<15:8>(v10835)
  t1081 = extract<63:56>(v10911)
  t1082 = extract<55:48>(v10911)
  t1083 = extract<47:40>(v10911)
  t1084 = extract<39:32>(v10911)
  t1085 = extract<31:24>(v10911)
  t1086 = extract<23:16>(v10911)
  t1087 = extract<15:8>(v10911)
  t1088 = extract<63:56>(v10972)
  t1089 = extract<55:48>(v10972)
  t1090 = extract<47:40>(v10972)
  t1091 = extract<39:32>(v10972)
  t1092 = extract<31:24>(v10972)
  t1093 = extract<23:16>(v10972)
  t1094 = extract<15:8>(v10972)
  t1095 = extract<63:56>(v11033)
  t1096 = extract<55:48>(v11033)
  t1097 = extract<47:40>(v11033)
  t1098 = extract<39:32>(v11033)
  t1099 = extract<31:24>(v11033)
  t1100 = extract<23:16>(v11033)
  t1101 = extract<15:8>(v11033)
  t1102 = extract<63:56>(v11226)
  t1103 = extract<55:48>(v11226)
  t1104 = extract<47:40>(v11226)
  t1105 = extract<39:32>(v11226)
  t1106 = extract<31:24>(v11226)
  t1107 = extract<23:16>(v11226)
  t1108 = extract<15:8>(v11226)
  t1109 = extract<63:56>(v11301)
  t1110 = extract<55:48>(v11301)
  t1111 = extract<47:40>(v11301)
  t1112 = extract<39:32>(v11301)
  t1113 = extract<31:24>(v11301)
  t1114 = extract<23:16>(v11301)
  t1115 = extract<15:8>(v11301)
  t1116 = extract<63:56>(v11472)
  t1117 = extract<55:48>(v11472)
  t1118 = extract<47:40>(v11472)
  t1119 = extract<39:32>(v11472)
  t1120 = extract<31:24>(v11472)
  t1121 = extract<23:16>(v11472)
  t1122 = extract<15:8>(v11472)
  t1123 = extract<63:56>(v11448)
  t1124 = extract<55:48>(v11448)
  t1125 = extract<47:40>(v11448)
  t1126 = extract<39:32>(v11448)
  t1127 = extract<31:24>(v11448)
  t1128 = extract<23:16>(v11448)
  t1129 = extract<15:8>(v11448)
  t1130 = extract<63:56>(v11456)
  t1131 = extract<55:48>(v11456)
  t1132 = extract<47:40>(v11456)
  t1133 = extract<39:32>(v11456)
  t1134 = extract<31:24>(v11456)
  t1135 = extract<23:16>(v11456)
  t1136 = extract<15:8>(v11456)
  t1137 = extract<63:56>(v11488)
  t1138 = extract<55:48>(v11488)
  t1139 = extract<47:40>(v11488)
  t1140 = extract<39:32>(v11488)
  t1141 = extract<31:24>(v11488)
  t1142 = extract<23:16>(v11488)
  t1143 = extract<15:8>(v11488)
  t1144 = extract<63:56>(v11486)
  t1145 = extract<55:48>(v11486)
  t1146 = extract<47:40>(v11486)
  t1147 = extract<39:32>(v11486)
  t1148 = extract<31:24>(v11486)
  t1149 = extract<23:16>(v11486)
  t1150 = extract<15:8>(v11486)
  t1151 = extract<63:56>(-(v11743))
  t1152 = extract<55:48>(-(v11743))
  t1153 = extract<47:40>(-(v11743))
  t1154 = extract<39:32>(-(v11743))
  t1155 = extract<31:24>(-(v11743))
  t1156 = extract<23:16>(-(v11743))
  t1157 = extract<15:8>(-(v11743))
  t1158 = -(v11743)
  t1159 = (v11802 - 0x40)
  t1160 = (v11802 - 0x320)
  t1161 = extract<63:56>(v11783)
  t1162 = extract<55:48>(v11783)
  t1163 = extract<47:40>(v11783)
  t1164 = extract<39:32>(v11783)
  t1165 = extract<31:24>(v11783)
  t1166 = extract<23:16>(v11783)
  t1167 = extract<15:8>(v11783)
  t1168 = extract<63:56>(v11802)
  t1169 = extract<55:48>(v11802)
  t1170 = extract<47:40>(v11802)
  t1171 = extract<39:32>(v11802)
  t1172 = extract<31:24>(v11802)
  t1173 = extract<23:16>(v11802)
  t1174 = extract<15:8>(v11802)
  t1175 = extract<63:56>(v11810)
  t1176 = extract<55:48>(v11810)
  t1177 = extract<47:40>(v11810)
  t1178 = extract<39:32>(v11810)
  t1179 = extract<31:24>(v11810)
  t1180 = extract<23:16>(v11810)
  t1181 = extract<15:8>(v11810)
  t1182 = extract<63:56>(v11831)
  t1183 = extract<55:48>(v11831)
  t1184 = extract<47:40>(v11831)
  t1185 = extract<39:32>(v11831)
  t1186 = extract<31:24>(v11831)
  t1187 = extract<23:16>(v11831)
  t1188 = extract<15:8>(v11831)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170c532: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142608f90: mov rbp, rsp
    rbp = v2809;

    // 0x142608f9a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142608fa2: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x142608fc1: mov rdx, r11
    rdx = v2846;

    // 0x142608ff8: mov rdi, rsi
    rdi = v2905;

    // 0x142608fff: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142609041: add rax, rcx
    rax = v2988;

    // 0x14260904e: mov r10, rbx
    r10 = v2920;

    // 0x142609051: xor r10, r9
    r10 = v3004;

    // 0x142609058: mov rcx, r10
    rcx = v3015;

    // 0x14260905f: mov rdx, r10
    rdx = v3015;

    // 0x142609069: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142609074: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142609086: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142609092: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14260909e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1426090ad: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1426090b9: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x1426090c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426090d0: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1426090df: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x1426090ee: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x1426090fa: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142609121: mov r10, rbx
    r10 = v2920;

    // 0x142609124: xor r10, r9
    r10 = v3215;

    // 0x14260912b: mov rcx, r10
    rcx = v3226;

    // 0x142609132: mov rax, r10
    rax = v3226;

    // 0x142609150: mov r10, rbx
    r10 = v2920;

    // 0x142609153: mov rsi, rbx
    rsi = v2920;

    // 0x14260915a: xor r10, r9
    r10 = v3273;

    // 0x142609161: mov rcx, r10
    rcx = v3297;

    // 0x142609168: mov rbx, r10
    rbx = v3297;

    // 0x14260919a: xor rdi, r15
    rdi = t1;

    // 0x1426091ce: or r14, rcx
    r14 = v3328;

    // 0x1426091de: xor rsi, r14
    rsi = v3447;

    // 0x1426091e5: mov rcx, rsi
    rcx = v3456;

    // 0x1426091f3: mov r12, rsi
    r12 = v3456;

    // 0x142609225: imul rcx, r14
    rcx = v3535;

    // 0x142609235: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2971;

    // 0x14260923d: add rax, r10
    rax = v3565;

    // 0x14260924a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3070;

    // 0x142609270: imul r10, r14
    r10 = v3621;

    // 0x142609284: mov rdx, rsi
    rdx = v3573;

    // 0x142609287: add rax, rcx
    rax = v3651;

    // 0x142609294: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3122;

    // 0x1426092ba: imul r10, r14
    r10 = v3707;

    // 0x1426092ce: add rax, rcx
    rax = v3737;

    // 0x1426092db: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3096;

    // 0x142609301: imul r10, r14
    r10 = v3791;

    // 0x142609319: add rax, rcx
    rax = v3832;

    // 0x14260934a: imul r9, r14
    r9 = v3884;

    // 0x14260935b: add r15, rcx
    r15 = v3924;

    // 0x1426093a6: mov r12, rdx
    r12 = v3996;

    // 0x1426093e0: mov rdx, rsi
    rdx = v3759;

    // 0x1426093e3: mov r10, rsi
    r10 = v3759;

    // 0x1426093e6: xor r10, r8
    r10 = t2;

    // 0x1426093e9: imul r10, r8
    r10 = t3;

    // 0x1426093ed: mov rcx, r10
    rcx = v4063;

    // 0x1426093f0: shr rcx, 0x3c
    rcx = t4;

    // 0x1426093f4: mov rsi, r10
    rsi = v4063;

    // 0x1426093f7: shr rsi, 0x20
    rsi = t5;

    // 0x1426093fb: shr rsi, cl
    rsi = t6;

    // 0x14260940b: mov r14, rcx
    r14 = v4094;

    // 0x14260940e: xor rsi, r10
    rsi = t7;

    // 0x142609411: imul rsi, r8
    rsi = t8;

    // 0x14260941f: mov r8, rdx
    r8 = v4052;

    // 0x142609422: mov r11, rdx
    r11 = v4052;

    // 0x142609425: xor r8, rdi
    r8 = t9;

    // 0x142609428: imul r8, rdi
    r8 = t10;

    // 0x14260942c: mov rcx, r8
    rcx = v4128;

    // 0x14260942f: shr rcx, 0x3c
    rcx = t11;

    // 0x142609433: mov rdx, r8
    rdx = v4128;

    // 0x142609436: shr rdx, 0x20
    rdx = t12;

    // 0x14260943a: shr rdx, cl
    rdx = t13;

    // 0x14260943d: xor rdx, r8
    rdx = t14;

    // 0x14260944a: mov rbx, r11
    rbx = v4119;

    // 0x14260944d: xor rbx, r10
    rbx = t15;

    // 0x142609450: imul rbx, r10
    rbx = t16;

    // 0x142609454: mov rcx, rbx
    rcx = v4175;

    // 0x142609457: shr rcx, 0x3c
    rcx = t17;

    // 0x14260945b: mov r8, rbx
    r8 = v4175;

    // 0x14260945e: shr r8, 0x20
    r8 = t18;

    // 0x142609462: shr r8, cl
    r8 = t19;

    // 0x142609465: imul rdx, rdi
    rdx = t20;

    // 0x142609469: xor r8, rbx
    r8 = t21;

    // 0x14260946c: imul r8, r10
    r8 = t22;

    // 0x142609470: xor r8, rsi
    r8 = t23;

    // 0x14260947d: mov r10, r11
    r10 = v4119;

    // 0x142609480: xor r10, rdi
    r10 = t24;

    // 0x142609483: imul r10, rdi
    r10 = t25;

    // 0x142609487: mov rcx, r10
    rcx = v4237;

    // 0x14260948a: shr rcx, 0x3c
    rcx = t26;

    // 0x14260948e: mov rbx, r10
    rbx = v4237;

    // 0x142609491: shr rbx, 0x20
    rbx = t27;

    // 0x142609495: shr rbx, cl
    rbx = t28;

    // 0x1426094a2: xor rcx, r8
    rcx = t29;

    // 0x1426094a5: xor rbx, r10
    rbx = t30;

    // 0x1426094a8: imul rbx, rdi
    rbx = t31;

    // 0x1426094ac: xor rbx, rsi
    rbx = t32;

    // 0x1426094b9: xor r8, rbx
    r8 = t33;

    // 0x1426094bc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2905;

    // 0x1426094db: xor rdx, rsi
    rdx = t34;

    // 0x1426094ef: add rdi, rdx
    rdi = t35;

    // 0x1426094f4: or r8, rcx
    r8 = t36;

    // 0x1426094f7: sete bl
    rbx = t37;

    // 0x142609504: mov r10, r11
    r10 = v4119;

    // 0x142609507: xor r10, r8
    r10 = t38;

    // 0x14260950a: imul r10, r8
    r10 = t39;

    // 0x14260950e: mov rcx, r10
    rcx = v4404;

    // 0x142609511: shr rcx, 0x3c
    rcx = t40;

    // 0x142609515: mov r14, r10
    r14 = v4404;

    // 0x142609518: shr r14, 0x20
    r14 = t41;

    // 0x14260951c: shr r14, cl
    r14 = t42;

    // 0x14260951f: xor r14, r10
    r14 = t43;

    // 0x142609522: imul r14, r8
    r14 = t44;

    // 0x142609526: xor r14, rsi
    r14 = t45;

    // 0x14260953b: sete cl
    rcx = t46;

    // 0x14260953e: and ecx, ebx
    rcx = t47;

    // 0x142609547: imul rdi, rcx
    rdi = t48;

    // 0x14260954b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3176;

    // 0x14260956c: sub r11, rdi
    r11 = t49;

    // 0x14260956f: imul r11, rcx
    r11 = v4524;

    // 0x14260957d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3070;

    // 0x142609581: mov r10, rdx
    r10 = v4538;

    // 0x14260958b: mov rcx, r10
    rcx = v4549;

    // 0x142609592: mov r8, r10
    r8 = v4549;

    // 0x14260959c: add r11, rdi
    r11 = t50;

    // 0x1426095b0: mov r10, rdx
    r10 = v4538;

    // 0x1426095ba: mov rcx, r10
    rcx = v4608;

    // 0x1426095c1: mov rsi, r10
    rsi = v4608;

    // 0x1426095e2: mov r14, rax
    r14 = v4657;

    // 0x1426095f3: mov r10, rdx
    r10 = v4538;

    // 0x1426095fd: mov rcx, r10
    rcx = v4688;

    // 0x142609604: mov rdi, r10
    rdi = v4688;

    // 0x142609622: mov r10, rdx
    r10 = v4538;

    // 0x142609625: mov r12, rdx
    r12 = v4538;

    // 0x14260962f: mov rcx, r10
    rcx = v4748;

    // 0x142609636: mov rbx, r10
    rbx = v4748;

    // 0x14260964d: mov rdx, rcx
    rdx = v4779;

    // 0x14260966e: mov rbx, rcx
    rbx = v4819;

    // 0x142609696: mov rdi, r11
    rdi = v4578;

    // 0x142609699: neg rdi
    rdi = t51;

    // 0x1426096a6: sub r8, r11
    r8 = t52;

    // 0x1426096a9: imul r8, rcx
    r8 = v4897;

    // 0x1426096ad: mov rcx, rdx
    rcx = v4786;

    // 0x1426096cc: mov rcx, r12
    rcx = v4943;

    // 0x1426096d3: mov rbx, r12
    rbx = v4943;

    // 0x1426096fc: mov r14, rdx
    r14 = v4932;

    // 0x142609706: mov r10, qword ptr [rbp - 0x28]
    r10 = v3528;

    // 0x14260971b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2920;

    // 0x14260971f: xor rsi, rax
    rsi = v5054;

    // 0x142609726: mov rcx, rsi
    rcx = v5065;

    // 0x14260972d: mov rdx, rsi
    rdx = v5065;

    // 0x142609742: mov rax, rdx
    rax = v5105;

    // 0x14260974c: mov r9, rdi
    r9 = v4887;

    // 0x14260974f: sub r9, r8
    r9 = t53;

    // 0x14260975f: add rdx, r9
    rdx = t54;

    // 0x142609766: sub r9, rdx
    r9 = v5127;

    // 0x142609769: add rdx, r8
    rdx = v4905;

    // 0x142609779: add rsi, r9
    rsi = t55;

    // 0x14260977c: imul rsi, r10
    rsi = v5183;

    // 0x142609780: sub rdi, rdx
    rdi = t56;

    // 0x142609783: sub rdi, rsi
    rdi = t57;

    // 0x142609790: add r10, rdi
    r10 = t58;

    // 0x14260979a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4304;

    // 0x1426097a9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4319;

    // 0x1426097bb: mov r12, rcx
    r12 = v5240;

    // 0x1426097be: mov rax, rcx
    rax = v5240;

    // 0x1426097c1: xor r12, r14
    r12 = v5242;

    // 0x1426097c8: mov rcx, r12
    rcx = v5255;

    // 0x1426097cf: mov r8, r12
    r8 = v5255;

    // 0x1426097e3: mov rdi, rax
    rdi = v5246;

    // 0x1426097e6: mov rbx, rax
    rbx = v5246;

    // 0x1426097e9: xor rdi, r13
    rdi = v5284;

    // 0x1426097f0: mov rcx, rdi
    rcx = v5297;

    // 0x1426097f7: mov rax, rdi
    rax = v5297;

    // 0x142609829: mov r8, rbx
    r8 = v5288;

    // 0x14260982c: mov r13, rbx
    r13 = v5288;

    // 0x14260982f: xor r8, rdi
    r8 = v5364;

    // 0x142609836: mov rcx, r8
    rcx = v5377;

    // 0x14260983d: mov r12, r8
    r12 = v5377;

    // 0x14260985e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2833;

    // 0x142609868: mov r8, qword ptr [rbp - 0x18]
    r8 = v2905;

    // 0x142609877: mov rbx, rdi
    rbx = v5446;

    // 0x142609892: mov r14, r13
    r14 = v5368;

    // 0x142609899: xor r14, r8
    r14 = v5481;

    // 0x1426098a0: mov rcx, r14
    rcx = v5503;

    // 0x1426098a7: mov r12, r14
    r12 = v5503;

    // 0x1426098d9: mov r12, r8
    r12 = v5566;

    // 0x1426098e6: mov r8, r13
    r8 = v5368;

    // 0x1426098e9: xor r8, rdi
    r8 = v5575;

    // 0x1426098f0: mov rcx, r8
    rcx = v5586;

    // 0x1426098f7: mov r14, r8
    r14 = v5586;

    // 0x14260990b: add r14, r9
    r14 = t59;

    // 0x14260990e: sub r14, rsi
    r14 = t60;

    // 0x142609911: sub r14, r10
    r14 = v5641;

    // 0x14260991e: add rax, r14
    rax = t61;

    // 0x142609921: add r11, qword ptr [rbp - 0x88]
    r11 = t62;

    // 0x142609928: add r11, rdx
    r11 = t63;

    // 0x14260992b: add r11, rsi
    r11 = t64;

    // 0x14260992e: add r11, r10
    r11 = v5683;

    // 0x14260993f: add r11, rcx
    r11 = t65;

    // 0x142609942: add r11, rax
    r11 = v5705;

    // 0x14260997d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4819;

    // 0x142609988: xor rdx, qword ptr [rbp - 0x50]
    rdx = t66;

    // 0x142609990: and rax, rdx
    rax = t67;

    // 0x142609993: mov r8, qword ptr [rbp - 0x80]
    r8 = v3057;

    // 0x142609997: sub r8, rax
    r8 = t68;

    // 0x14260999a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5036;

    // 0x14260999e: or rcx, rbx
    rcx = v5814;

    // 0x1426099a1: mov rdx, rcx
    rdx = v5816;

    // 0x1426099a4: mov r10, rcx
    r10 = v5816;

    // 0x1426099ab: or rdx, r12
    rdx = v5823;

    // 0x1426099ae: mov r9, rdx
    r9 = v5838;

    // 0x1426099c8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4334;

    // 0x1426099e8: or rdx, r9
    rdx = v5845;

    // 0x1426099eb: imul rdx, r8
    rdx = v5806;

    // 0x1426099ef: add rdx, rax
    rdx = t69;

    // 0x1426099f2: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x142609a05: mov rax, qword ptr [rbp - 0x10]
    rax = v3070;

    // 0x142609a09: sub rax, rcx
    rax = v5954;

    // 0x142609a14: mov rdx, r12
    rdx = v5573;

    // 0x142609a1b: or r9, r12
    r9 = v5966;

    // 0x142609a1e: imul rax, r9
    rax = v5956;

    // 0x142609a22: add rax, rcx
    rax = v5993;

    // 0x142609a37: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4867;

    // 0x142609a3e: or rax, r12
    rax = v6029;

    // 0x142609a41: or rax, qword ptr [rbp - 0x48]
    rax = v6031;

    // 0x142609a45: or rax, r10
    rax = v6038;

    // 0x142609a48: or rax, rdx
    rax = v6045;

    // 0x142609a55: imul rcx, rax
    rcx = v6059;

    // 0x142609a66: imul rax, qword ptr [rbp - 0x118]
    rax = v3083;

    // 0x142609a72: mov rax, qword ptr [rbp - 0x40]
    rax = v3096;

    // 0x142609a76: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5225;

    // 0x142609a7d: sub rax, rcx
    rax = v6090;

    // 0x142609a80: imul rax, r9
    rax = v6094;

    // 0x142609a84: add rax, rcx
    rax = v6102;

    // 0x142609a8e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2920;

    // 0x142609a92: mov r15, rcx
    r15 = v6125;

    // 0x142609a95: mov rax, qword ptr [rbp - 0x120]
    rax = v3150;

    // 0x142609a9f: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4504;

    // 0x142609aa6: imul r15, r13
    r15 = v6131;

    // 0x142609abb: add r8, rcx
    r8 = v6125;

    // 0x142609ae3: add rsi, qword ptr [rbp - 0x110]
    rsi = t70;

    // 0x142609aea: mov r10, qword ptr [rbp - 0x108]
    r10 = v4466;

    // 0x142609af1: imul rcx, r10
    rcx = t71;

    // 0x142609aff: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3163;

    // 0x142609b09: imul rbx, r10
    rbx = t72;

    // 0x142609b0d: imul rax, r10
    rax = t73;

    // 0x142609b15: imul rsi, r10
    rsi = t74;

    // 0x142609b2d: imul rax, r10
    rax = t75;

    // 0x142609b3f: imul rdi, r10
    rdi = t76;

    // 0x142609b43: or r10, r13
    r10 = t77;

    // 0x142609b46: mov rsi, r10
    rsi = v6280;

    // 0x142609b49: mov rax, r12
    rax = v6029;

    // 0x142609b4c: or rsi, r12
    rsi = t78;

    // 0x142609b4f: or rsi, qword ptr [rbp - 0x18]
    rsi = t79;

    // 0x142609b53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5016;

    // 0x142609b57: or rsi, rdx
    rsi = v6298;

    // 0x142609b5a: mov r12, qword ptr [rbp - 0x30]
    r12 = v5573;

    // 0x142609b5e: or rsi, r12
    rsi = v6307;

    // 0x142609b73: add r8, rsi
    r8 = v6323;

    // 0x142609b7d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3122;

    // 0x142609b81: mov r8, qword ptr [rbp - 0x68]
    r8 = v5368;

    // 0x142609b85: sub rsi, r8
    rsi = v6352;

    // 0x142609b88: imul rsi, r9
    rsi = v6356;

    // 0x142609b8c: add rsi, r8
    rsi = v6364;

    // 0x142609ba4: imul r8, qword ptr [rbp - 0x128]
    r8 = t80;

    // 0x142609bac: mov r9, qword ptr [rbp - 0x50]
    r9 = v3135;

    // 0x142609bb0: sub r8, r9
    r8 = t81;

    // 0x142609bb3: imul r8, qword ptr [rbp - 0x28]
    r8 = v6397;

    // 0x142609bb8: imul rsi, r9
    rsi = t82;

    // 0x142609bbc: sub rsi, r8
    rsi = t83;

    // 0x142609bc4: add rsi, r8
    rsi = v6405;

    // 0x142609bc7: add r9, rsi
    r9 = t84;

    // 0x142609bca: neg rsi
    rsi = t85;

    // 0x142609bd1: add rsi, r9
    rsi = v6433;

    // 0x142609bdb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3137;

    // 0x142609be2: mov rsi, r11
    rsi = v6205;

    // 0x142609be5: sub r9, r11
    r9 = t86;

    // 0x142609be8: imul r9, r13
    r9 = v6476;

    // 0x142609bfa: imul r12, r9
    r12 = t87;

    // 0x142609bfe: add r12, rsi
    r12 = t88;

    // 0x142609c0b: sub rsi, rcx
    rsi = t89;

    // 0x142609c0e: imul rsi, r13
    rsi = v6508;

    // 0x142609c12: add rsi, rcx
    rsi = t90;

    // 0x142609c15: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3044;

    // 0x142609c1c: sub rcx, rbx
    rcx = t91;

    // 0x142609c29: add r15, rcx
    r15 = t92;

    // 0x142609c2c: imul r15, r13
    r15 = v6540;

    // 0x142609c30: add r15, rbx
    r15 = t93;

    // 0x142609c33: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4996;

    // 0x142609c3a: sub rcx, qword ptr [rbp - 0x20]
    rcx = t94;

    // 0x142609c48: add r11, rcx
    r11 = t95;

    // 0x142609c4b: mov rbx, r11
    rbx = v6572;

    // 0x142609c58: add rcx, rdi
    rcx = t96;

    // 0x142609c5b: imul rcx, r13
    rcx = v6584;

    // 0x142609c6d: sub r14, rsi
    r14 = t97;

    // 0x142609c7e: sub r11, r15
    r11 = t98;

    // 0x142609c8f: sub r8, qword ptr [rbp - 0x10]
    r8 = t99;

    // 0x142609c9f: mov r13, rdx
    r13 = v6305;

    // 0x142609ca2: sub rdi, rcx
    rdi = t100;

    // 0x142609caf: add rcx, rdi
    rcx = t101;

    // 0x142609cb2: mov rdx, rax
    rdx = v6289;

    // 0x142609cb5: imul rcx, rax
    rcx = v6676;

    // 0x142609cbd: sub rdi, rcx
    rdi = t102;

    // 0x142609cca: add rbx, rdi
    rbx = t103;

    // 0x142609cd1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2833;

    // 0x142609cde: mov rax, qword ptr [rbp - 0x70]
    rax = v5779;

    // 0x142609ce2: shr rax, cl
    rax = t104;

    // 0x142609ce5: or r13, rdx
    r13 = v6684;

    // 0x142609ce8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3137;

    // 0x142609cef: add rcx, r12
    rcx = t105;

    // 0x142609cf2: add rax, r12
    rax = t106;

    // 0x142609cf5: imul r10, rcx
    r10 = t107;

    // 0x142609cf9: sub rax, r10
    rax = t108;

    // 0x142609cfc: imul rax, r13
    rax = v6778;

    // 0x142609d00: sub rcx, r10
    rcx = t109;

    // 0x142609d03: sub rcx, rax
    rcx = t110;

    // 0x142609d06: imul rcx, qword ptr [rbp - 0x80]
    rcx = v6798;

    // 0x142609d0b: mov r12, rcx
    r12 = v6806;

    // 0x142609d0e: add r9, qword ptr [rbp - 0xb0]
    r9 = t111;

    // 0x142609d1f: imul rcx, r9
    rcx = t112;

    // 0x142609d23: add rcx, r10
    rcx = t113;

    // 0x142609d26: add rcx, rax
    rcx = t114;

    // 0x142609d29: add rcx, r12
    rcx = t115;

    // 0x142609d2c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x142609d4c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3044;

    // 0x142609d53: mov rax, qword ptr [rbp - 0x20]
    rax = v6234;

    // 0x142609d57: add rax, rdx
    rax = t116;

    // 0x142609d5a: sub rdx, rsi
    rdx = t117;

    // 0x142609d5d: sub rdx, r14
    rdx = v6885;

    // 0x142609d60: add rcx, rdx
    rcx = t118;

    // 0x142609d63: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6901;

    // 0x142609d68: sub rdx, rcx
    rdx = t119;

    // 0x142609d75: add r9, rdx
    r9 = t120;

    // 0x142609d7d: add r14, rsi
    r14 = v6520;

    // 0x142609d80: add r14, rcx
    r14 = t121;

    // 0x142609d8d: add rcx, r14
    rcx = t122;

    // 0x142609d90: add rcx, r9
    rcx = v6953;

    // 0x142609da5: add rcx, r15
    rcx = t123;

    // 0x142609da8: add rcx, r11
    rcx = v6982;

    // 0x142609dbd: add rcx, qword ptr [rbp - 0x10]
    rcx = t124;

    // 0x142609dc1: add rcx, r8
    rcx = v7011;

    // 0x142609dd6: add rcx, rax
    rcx = t125;

    // 0x142609dd9: add rcx, qword ptr [rbp - 0x40]
    rcx = v7040;

    // 0x142609de5: sub rdi, rbx
    rdi = v6701;

    // 0x142609df2: add rcx, rdi
    rcx = t126;

    // 0x142609df5: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7077;

    // 0x142609dfa: sub rdi, rcx
    rdi = t127;

    // 0x142609e07: add rdx, rdi
    rdx = t128;

    // 0x142609e0f: mov rax, qword ptr [rbp - 0x58]
    rax = v6259;

    // 0x142609e13: add rax, qword ptr [rbp - 0xb8]
    rax = t129;

    // 0x142609e1a: add rax, qword ptr [rbp - 0x60]
    rax = t130;

    // 0x142609e1e: add rax, qword ptr [rbp - 0x50]
    rax = t131;

    // 0x142609e22: add rax, rbx
    rax = v7129;

    // 0x142609e25: add rax, rcx
    rax = t132;

    // 0x142609e28: add rax, rdx
    rax = v7145;

    // 0x142609e2b: mov rcx, rax
    rcx = v7153;

    // 0x142609e38: add rax, rcx
    rax = t133;

    // 0x142609e3b: add rax, qword ptr [rbp - 0x78]
    rax = t134;

    // 0x142609e46: pop rbp
    rbp = v2057;

    // 0x141b07e73: mov rbp, rsp
    rbp = v7194;

    // 0x141b07e7d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141b07e85: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6333;

    // 0x141b07e94: mov r11, qword ptr [r12 + 0x198]
    r11 = v6961;

    // 0x141b07ea6: xor rax, r11
    rax = t135;

    // 0x141b07eb0: mov rsi, rdx
    rsi = v7216;

    // 0x141b07eb6: add rax, rsi
    rax = t136;

    // 0x141b07ec3: add rdi, rax
    rdi = t137;

    // 0x141b07ed4: mov r9, rax
    r9 = v7272;

    // 0x141b07ed7: mov rbx, rax
    rbx = v7272;

    // 0x141b07eda: xor r9, r8
    r9 = v7274;

    // 0x141b07ee1: mov rcx, r9
    rcx = v7287;

    // 0x141b07ee8: mov rax, r9
    rax = v7287;

    // 0x141b07eff: mov r10, rbx
    r10 = v7278;

    // 0x141b07f02: mov r14, rbx
    r14 = v7278;

    // 0x141b07f05: xor r10, r9
    r10 = v7323;

    // 0x141b07f0c: mov rcx, r10
    rcx = v7336;

    // 0x141b07f13: mov rbx, r10
    rbx = v7336;

    // 0x141b07f4b: mov r9, r14
    r9 = v7327;

    // 0x141b07f4e: mov r15, r14
    r15 = v7327;

    // 0x141b07f55: xor r9, rax
    r9 = v7416;

    // 0x141b07f5c: mov rcx, r9
    rcx = v7440;

    // 0x141b07f63: mov r10, r9
    r10 = v7440;

    // 0x141b07f74: mov r14, rbx
    r14 = v7376;

    // 0x141b07f99: or rax, r8
    rax = v7396;

    // 0x141b07fa9: mov r8, r15
    r8 = v7420;

    // 0x141b07fac: xor r8, rax
    r8 = v7545;

    // 0x141b07fb3: mov rcx, r8
    rcx = v7556;

    // 0x141b07fba: mov r9, r8
    r9 = v7556;

    // 0x141b07ff8: imul rdi, rax
    rdi = v7264;

    // 0x141b0800b: setb cl
    rcx = t138;

    // 0x141b08021: seta cl
    rcx = t139;

    // 0x141b08024: lea rax, [rdi + rbp]
    rax = t140;

    // 0x141b08028: add rax, -0x148
    rax = t141;

    // 0x141b08035: sub r8, rax
    r8 = t142;

    // 0x141b08038: imul r8, rcx
    r8 = t143;

    // 0x141b0803c: mov r9, r8
    r9 = v7728;

    // 0x141b0803f: mov rbx, rcx
    rbx = v7706;

    // 0x141b08059: seta r8b
    r8 = t144;

    // 0x141b08067: xor rcx, r11
    rcx = t145;

    // 0x141b0806a: add rcx, rsi
    rcx = t146;

    // 0x141b0806d: sub rcx, r9
    rcx = t147;

    // 0x141b08070: sub rcx, rdi
    rcx = t148;

    // 0x141b0807d: add rsi, rcx
    rsi = t149;

    // 0x141b08080: mov rdi, rsi
    rdi = v7801;

    // 0x141b08083: add r9, rax
    r9 = t150;

    // 0x141b08094: xor rax, r11
    rax = t151;

    // 0x141b0809b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6106;

    // 0x141b080a3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141b080b2: sub rsi, rcx
    rsi = t152;

    // 0x141b080b5: add rsi, rax
    rsi = t153;

    // 0x141b080c2: add rax, rsi
    rax = t154;

    // 0x141b080c5: imul rax, r8
    rax = t155;

    // 0x141b080c9: add rax, rcx
    rax = t156;

    // 0x141b080da: xor rax, r11
    rax = t157;

    // 0x141b080e7: add r10, rax
    r10 = t158;

    // 0x141b080ea: imul r10, rdx
    r10 = t159;

    // 0x141b080ee: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141b08100: mov rcx, rsi
    rcx = v7937;

    // 0x141b08103: and rcx, rax
    rcx = t160;

    // 0x141b08106: lea rdx, [r10 + rsi]
    rdx = t161;

    // 0x141b0810a: and rdx, rax
    rdx = t162;

    // 0x141b0810d: imul rdi, r8
    rdi = t163;

    // 0x141b08115: mov rax, rsi
    rax = v7937;

    // 0x141b08118: mov r9, rsi
    r9 = v7937;

    // 0x141b0811b: shr rax, 0x25
    rax = t164;

    // 0x141b0811f: shr r10, 0x25
    r10 = t165;

    // 0x141b08126: adc r10d, eax
    r10 = t166;

    // 0x141b08129: shl r10, 0x25
    r10 = t167;

    // 0x141b0812d: or r10, rdx
    r10 = t168;

    // 0x141b0813a: mov rsi, r10
    rsi = v8016;

    // 0x141b0813d: xor rsi, rdx
    rsi = t169;

    // 0x141b08140: imul rsi, rdx
    rsi = t170;

    // 0x141b08144: mov rcx, rsi
    rcx = v8034;

    // 0x141b08147: shr rcx, 0x3c
    rcx = t171;

    // 0x141b0814b: mov rax, rsi
    rax = v8034;

    // 0x141b0814e: shr rax, 0x20
    rax = t172;

    // 0x141b08152: shr rax, cl
    rax = t173;

    // 0x141b08155: xor rax, rsi
    rax = t174;

    // 0x141b08162: mov rdi, r10
    rdi = v8016;

    // 0x141b08165: xor rdi, rsi
    rdi = t175;

    // 0x141b08168: imul rdi, rsi
    rdi = t176;

    // 0x141b0816c: mov rcx, rdi
    rcx = v8081;

    // 0x141b0816f: shr rcx, 0x3c
    rcx = t177;

    // 0x141b08173: mov r11, rdi
    r11 = v8081;

    // 0x141b08176: shr r11, 0x20
    r11 = t178;

    // 0x141b0817a: shr r11, cl
    r11 = t179;

    // 0x141b0817d: imul rax, rdx
    rax = t180;

    // 0x141b08181: xor r11, rdi
    r11 = t181;

    // 0x141b08184: imul r11, rsi
    r11 = t182;

    // 0x141b08188: xor rax, r11
    rax = t183;

    // 0x141b08197: xor rdx, rax
    rdx = t184;

    // 0x141b0819e: setne cl
    rcx = t185;

    // 0x141b081af: mov rdx, r10
    rdx = v8016;

    // 0x141b081b2: xor rdx, rax
    rdx = t186;

    // 0x141b081b5: imul rdx, rax
    rdx = t187;

    // 0x141b081b9: mov rcx, rdx
    rcx = v8183;

    // 0x141b081bc: shr rcx, 0x3c
    rcx = t188;

    // 0x141b081c0: mov rsi, rdx
    rsi = v8183;

    // 0x141b081c3: shr rsi, 0x20
    rsi = t189;

    // 0x141b081c7: shr rsi, cl
    rsi = t190;

    // 0x141b081ca: xor rsi, rdx
    rsi = t191;

    // 0x141b081cd: imul rsi, rax
    rsi = t192;

    // 0x141b081d1: xor rsi, r11
    rsi = t193;

    // 0x141b081e7: xor rcx, rsi
    rcx = t194;

    // 0x141b081f1: setne al
    rax = t195;

    // 0x141b08202: mov rdx, r10
    rdx = v8016;

    // 0x141b08205: xor rdx, rax
    rdx = t196;

    // 0x141b08208: imul rdx, rax
    rdx = t197;

    // 0x141b0820c: mov rcx, rdx
    rcx = v8292;

    // 0x141b0820f: shr rcx, 0x3c
    rcx = t198;

    // 0x141b08213: mov rsi, rdx
    rsi = v8292;

    // 0x141b08216: shr rsi, 0x20
    rsi = t199;

    // 0x141b0821a: shr rsi, cl
    rsi = t200;

    // 0x141b0821d: xor rsi, rdx
    rsi = t201;

    // 0x141b08220: imul rsi, rax
    rsi = t202;

    // 0x141b08224: xor rsi, r11
    rsi = t203;

    // 0x141b08238: sete cl
    rcx = t204;

    // 0x141b0823f: setne dl
    rdx = t205;

    // 0x141b08250: mov rdx, r9
    rdx = v7976;

    // 0x141b08253: xor rdx, rax
    rdx = t206;

    // 0x141b08256: imul rdx, rax
    rdx = t207;

    // 0x141b0825a: mov rcx, rdx
    rcx = v8400;

    // 0x141b0825d: shr rcx, 0x3c
    rcx = t208;

    // 0x141b08261: mov r13, rdx
    r13 = v8400;

    // 0x141b08264: shr r13, 0x20
    r13 = t209;

    // 0x141b08268: shr r13, cl
    r13 = t210;

    // 0x141b0826b: xor r13, rdx
    r13 = t211;

    // 0x141b0826e: imul r13, rax
    r13 = t212;

    // 0x141b0827c: mov rdx, r9
    rdx = v7976;

    // 0x141b0827f: xor rdx, rax
    rdx = t213;

    // 0x141b08282: imul rdx, rax
    rdx = t214;

    // 0x141b08286: mov rcx, rdx
    rcx = v8451;

    // 0x141b08289: shr rcx, 0x3c
    rcx = t215;

    // 0x141b0828d: mov rsi, rdx
    rsi = v8451;

    // 0x141b08290: shr rsi, 0x20
    rsi = t216;

    // 0x141b08294: shr rsi, cl
    rsi = t217;

    // 0x141b08297: xor rsi, rdx
    rsi = t218;

    // 0x141b0829a: imul rsi, rax
    rsi = t219;

    // 0x141b0829e: xor rsi, r13
    rsi = t220;

    // 0x141b082ab: xor rax, rsi
    rax = t221;

    // 0x141b082ae: mov r11, rax
    r11 = v8500;

    // 0x141b082c2: mov rdx, r9
    rdx = v7976;

    // 0x141b082cc: xor rdx, rax
    rdx = t222;

    // 0x141b082cf: imul rdx, rax
    rdx = t223;

    // 0x141b082d3: mov rcx, rdx
    rcx = v8542;

    // 0x141b082d6: shr rcx, 0x3c
    rcx = t224;

    // 0x141b082da: mov rsi, rdx
    rsi = v8542;

    // 0x141b082dd: shr rsi, 0x20
    rsi = t225;

    // 0x141b082e1: shr rsi, cl
    rsi = t226;

    // 0x141b082e4: xor rsi, rdx
    rsi = t227;

    // 0x141b082e7: imul rsi, rax
    rsi = t228;

    // 0x141b082eb: xor rsi, r13
    rsi = t229;

    // 0x141b082f8: xor rcx, rsi
    rcx = t230;

    // 0x141b08302: mov rax, r11
    rax = v8507;

    // 0x141b08305: or rax, rcx
    rax = t231;

    // 0x141b08308: sete al
    rax = t232;

    // 0x141b08315: mov rsi, r9
    rsi = v7976;

    // 0x141b08318: xor rsi, rdx
    rsi = t233;

    // 0x141b0831b: imul rsi, rdx
    rsi = t234;

    // 0x141b0831f: mov rcx, rsi
    rcx = v8631;

    // 0x141b08322: shr rcx, 0x3c
    rcx = t235;

    // 0x141b08326: mov r9, rsi
    r9 = v8631;

    // 0x141b08329: shr r9, 0x20
    r9 = t236;

    // 0x141b0832d: shr r9, cl
    r9 = t237;

    // 0x141b08330: xor r9, rsi
    r9 = t238;

    // 0x141b08333: imul r9, rdx
    r9 = t239;

    // 0x141b08337: and al, bl
    rax = t240;

    // 0x141b08339: xor r9, r13
    r9 = t241;

    // 0x141b08346: xor rcx, r9
    rcx = t242;

    // 0x141b08355: sete cl
    rcx = t243;

    // 0x141b08358: movzx eax, al
    rax = t244;

    // 0x141b0835b: and ecx, eax
    rcx = t245;

    // 0x141b0835d: mov rdi, rcx
    rdi = v8714;

    // 0x141b08364: mov rax, qword ptr [r12 + 0x150]
    rax = v6453;

    // 0x141b08381: imul r14, rax
    r14 = t246;

    // 0x141b0838f: mov r15, r14
    r15 = v8751;

    // 0x141b08392: xor r15, r9
    r15 = t247;

    // 0x141b08395: imul r15, r9
    r15 = t248;

    // 0x141b08399: mov rcx, r15
    rcx = v8766;

    // 0x141b0839c: shr rcx, 0x3c
    rcx = t249;

    // 0x141b083a0: mov rax, r15
    rax = v8766;

    // 0x141b083a3: shr rax, 0x20
    rax = t250;

    // 0x141b083a7: shr rax, cl
    rax = t251;

    // 0x141b083aa: mov rbx, r12
    rbx = v6850;

    // 0x141b083b7: mov rsi, r14
    rsi = v8751;

    // 0x141b083ba: xor rsi, r12
    rsi = t252;

    // 0x141b083bd: imul rsi, r12
    rsi = t253;

    // 0x141b083c1: mov rcx, rsi
    rcx = v8808;

    // 0x141b083c4: shr rcx, 0x3c
    rcx = t254;

    // 0x141b083c8: mov rdx, rsi
    rdx = v8808;

    // 0x141b083cb: shr rdx, 0x20
    rdx = t255;

    // 0x141b083cf: shr rdx, cl
    rdx = t256;

    // 0x141b083d2: xor rax, r15
    rax = t257;

    // 0x141b083d5: imul rax, r9
    rax = t258;

    // 0x141b083d9: xor rdx, rsi
    rdx = t259;

    // 0x141b083dc: imul rdx, r12
    rdx = t260;

    // 0x141b083e0: xor rax, rdx
    rax = t261;

    // 0x141b083ed: xor rsi, rax
    rsi = t262;

    // 0x141b083fa: mov r9, r14
    r9 = v8751;

    // 0x141b083fd: xor r9, rax
    r9 = t263;

    // 0x141b08400: imul r9, rax
    r9 = t264;

    // 0x141b08404: mov rcx, r9
    rcx = v8886;

    // 0x141b08407: shr rcx, 0x3c
    rcx = t265;

    // 0x141b0840b: mov r15, r9
    r15 = v8886;

    // 0x141b0840e: shr r15, 0x20
    r15 = t266;

    // 0x141b08412: shr r15, cl
    r15 = t267;

    // 0x141b08415: xor r15, r9
    r15 = t268;

    // 0x141b08418: imul r15, rax
    r15 = t269;

    // 0x141b0841c: xor r15, rdx
    r15 = t270;

    // 0x141b08430: xor rax, r15
    rax = t271;

    // 0x141b08433: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7231;

    // 0x141b08437: mov r9d, ecx
    r9 = t272;

    // 0x141b0843a: and r9b, r8b
    r9 = t273;

    // 0x141b0843d: or rax, rsi
    rax = t274;

    // 0x141b08440: sete al
    rax = t275;

    // 0x141b0844d: mov r15, r14
    r15 = v8751;

    // 0x141b08450: xor r15, rsi
    r15 = t276;

    // 0x141b08453: imul r15, rsi
    r15 = t277;

    // 0x141b08457: mov rcx, r15
    rcx = v8985;

    // 0x141b0845a: shr rcx, 0x3c
    rcx = t278;

    // 0x141b0845e: mov r12, r15
    r12 = v8985;

    // 0x141b08461: shr r12, 0x20
    r12 = t279;

    // 0x141b08465: shr r12, cl
    r12 = t280;

    // 0x141b08468: and al, r8b
    rax = t281;

    // 0x141b0846b: xor r12, r15
    r12 = t282;

    // 0x141b0846e: imul r12, rsi
    r12 = t283;

    // 0x141b08472: xor r12, rdx
    r12 = t284;

    // 0x141b08487: sete cl
    rcx = t285;

    // 0x141b0848a: movzx eax, al
    rax = t286;

    // 0x141b0848d: and ecx, eax
    rcx = t287;

    // 0x141b08493: mov rax, qword ptr [rbp - 0x20]
    rax = v8268;

    // 0x141b08497: or rax, qword ptr [rbp - 0x28]
    rax = t288;

    // 0x141b0849b: mov rdx, rcx
    rdx = v9058;

    // 0x141b0849e: or rdx, rdi
    rdx = t289;

    // 0x141b084a8: movzx esi, r9b
    rsi = t290;

    // 0x141b084b0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7676;

    // 0x141b084b4: or rcx, rsi
    rcx = t291;

    // 0x141b084b7: or rcx, rdx
    rcx = t292;

    // 0x141b084ba: or rcx, qword ptr [rbp - 0x18]
    rcx = t293;

    // 0x141b084be: or rcx, rax
    rcx = t294;

    // 0x141b084cb: imul rax, rcx
    rax = t295;

    // 0x141b084cf: mov rdx, qword ptr [rbx + 0x48]
    rdx = v5997;

    // 0x141b084dd: mov r8, rdx
    r8 = v9156;

    // 0x141b084e7: mov rcx, r8
    rcx = v9169;

    // 0x141b084ee: mov r11, r8
    r11 = v9169;

    // 0x141b08502: add rdi, rax
    rdi = t296;

    // 0x141b08516: mov r15, rdx
    r15 = v9156;

    // 0x141b08520: mov rcx, r15
    rcx = v9230;

    // 0x141b08527: mov r8, r15
    r8 = v9230;

    // 0x141b0853b: mov rsi, rdx
    rsi = v9156;

    // 0x141b08545: mov rcx, rsi
    rcx = v9270;

    // 0x141b0854c: mov r12, rsi
    r12 = v9270;

    // 0x141b08585: mov r9, rdx
    r9 = v9156;

    // 0x141b0858f: mov rcx, r9
    rcx = v9359;

    // 0x141b08596: mov r15, r9
    r15 = v9359;

    // 0x141b085b7: imul rdi, qword ptr [rbx + 0x50]
    rdi = t297;

    // 0x141b085d1: add rsi, qword ptr [rbx + 0x120]
    rsi = t298;

    // 0x141b0860a: mov rsi, rdx
    rsi = v9156;

    // 0x141b08614: mov rcx, rsi
    rcx = v9510;

    // 0x141b0861b: mov r12, rsi
    r12 = v9510;

    // 0x141b0862c: mov rcx, qword ptr [rbx]
    rcx = v5713;

    // 0x141b08636: mov rcx, qword ptr [rbx + 8]
    rcx = v5913;

    // 0x141b08641: mov rcx, qword ptr [rbx + 0x100]
    rcx = v6368;

    // 0x141b0864f: mov rcx, qword ptr [rbx + 0x170]
    rcx = v6842;

    // 0x141b0865d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7811;

    // 0x141b08661: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7895;

    // 0x141b08665: mov r11, qword ptr [rbp - 0x38]
    r11 = v7959;

    // 0x141b0868f: mov r8, rax
    r8 = v9651;

    // 0x141b086a0: mov rdx, qword ptr [rbp - 8]
    rdx = v7327;

    // 0x141b086a4: xor rdx, rax
    rdx = v9671;

    // 0x141b086ab: mov rcx, rdx
    rcx = v9682;

    // 0x141b086b2: mov rsi, rdx
    rsi = v9682;

    // 0x141b086cf: mov rcx, rsi
    rcx = v9722;

    // 0x141b086d2: sub rcx, r9
    rcx = v9744;

    // 0x141b086e2: imul rax, qword ptr [rbp - 0x98]
    rax = v9756;

    // 0x141b086ea: add rax, r9
    rax = v9764;

    // 0x141b086ed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7706;

    // 0x141b086f4: mov ecx, edx
    rcx = t299;

    // 0x141b086f6: mov r15, qword ptr [rbp - 0x10]
    r15 = v7231;

    // 0x141b086fa: and cl, r15b
    rcx = t300;

    // 0x141b0870a: movzx ecx, cl
    rcx = t301;

    // 0x141b08711: imul rbx, rcx
    rbx = t302;

    // 0x141b08715: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8250;

    // 0x141b0871c: or rcx, qword ptr [rbp - 0x40]
    rcx = t303;

    // 0x141b08720: sete cl
    rcx = t304;

    // 0x141b08723: and cl, dl
    rcx = t305;

    // 0x141b08725: movzx ecx, cl
    rcx = t306;

    // 0x141b08728: mov r12, qword ptr [rbp - 0x68]
    r12 = v8363;

    // 0x141b0872c: and r12d, ecx
    r12 = t307;

    // 0x141b08739: xor r10, rsi
    r10 = t308;

    // 0x141b0873c: imul r10, rsi
    r10 = t309;

    // 0x141b08740: mov rcx, r10
    rcx = v9860;

    // 0x141b08743: shr rcx, 0x3c
    rcx = t310;

    // 0x141b08747: mov rdx, r10
    rdx = v9860;

    // 0x141b0874a: shr rdx, 0x20
    rdx = t311;

    // 0x141b0874e: shr rdx, cl
    rdx = t312;

    // 0x141b08751: xor rdx, r10
    rdx = t313;

    // 0x141b08754: imul rdx, rsi
    rdx = t314;

    // 0x141b08758: xor rdx, qword ptr [rbp - 0xc8]
    rdx = t315;

    // 0x141b08763: mov rsi, rdx
    rsi = v9900;

    // 0x141b08766: sub rsi, rax
    rsi = t316;

    // 0x141b08769: sub rsi, rbx
    rsi = t317;

    // 0x141b08776: add r8, rsi
    r8 = t318;

    // 0x141b08783: mov r9, qword ptr [rbp - 0x90]
    r9 = v7976;

    // 0x141b0878a: xor r9, rsi
    r9 = t319;

    // 0x141b0878d: imul r9, rsi
    r9 = t320;

    // 0x141b08791: mov rcx, r9
    rcx = v9957;

    // 0x141b08794: shr rcx, 0x3c
    rcx = t321;

    // 0x141b08798: mov rdx, r9
    rdx = v9957;

    // 0x141b0879b: shr rdx, 0x20
    rdx = t322;

    // 0x141b0879f: shr rdx, cl
    rdx = t323;

    // 0x141b087a2: xor rdx, r9
    rdx = t324;

    // 0x141b087a5: imul rdx, rsi
    rdx = t325;

    // 0x141b087a9: xor rdx, r13
    rdx = t326;

    // 0x141b087b0: imul r8, r12
    r8 = t327;

    // 0x141b087b4: mov rcx, rdx
    rcx = v9997;

    // 0x141b087b7: sub rcx, rax
    rcx = t328;

    // 0x141b087ba: sub rcx, rbx
    rcx = t329;

    // 0x141b087bd: sub rcx, r8
    rcx = t330;

    // 0x141b087ca: add rdi, rcx
    rdi = t331;

    // 0x141b087cd: mov r11, qword ptr [rbp - 0x70]
    r11 = v8714;

    // 0x141b087d1: imul rdi, r11
    rdi = t332;

    // 0x141b087d5: lea r9, [rbx + r8]
    r9 = t333;

    // 0x141b087d9: lea rcx, [r9 + rax]
    rcx = t334;

    // 0x141b087dd: add rcx, rdi
    rcx = t335;

    // 0x141b087ea: sub r10, rcx
    r10 = t336;

    // 0x141b087f7: mov rdx, r14
    rdx = v8751;

    // 0x141b087fa: xor rdx, rsi
    rdx = t337;

    // 0x141b087fd: imul rdx, rsi
    rdx = t338;

    // 0x141b08801: mov rcx, rdx
    rcx = v10094;

    // 0x141b08804: shr rcx, 0x3c
    rcx = t339;

    // 0x141b08808: mov r13, rdx
    r13 = v10094;

    // 0x141b0880b: shr r13, 0x20
    r13 = t340;

    // 0x141b0880f: shr r13, cl
    r13 = t341;

    // 0x141b08812: xor r13, rdx
    r13 = t342;

    // 0x141b08815: imul r13, rsi
    r13 = t343;

    // 0x141b08819: xor r13, qword ptr [rbp - 0xb8]
    r13 = t344;

    // 0x141b08820: sub r13, rax
    r13 = t345;

    // 0x141b08823: sub r13, rbx
    r13 = t346;

    // 0x141b08826: sub r13, r8
    r13 = t347;

    // 0x141b08829: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9107;

    // 0x141b0882d: imul r10, rbx
    r10 = t348;

    // 0x141b08831: sub r13, rdi
    r13 = t349;

    // 0x141b08834: sub r13, r10
    r13 = t350;

    // 0x141b08841: add rcx, r13
    rcx = t351;

    // 0x141b08844: add rax, qword ptr [rbp - 0x88]
    rax = t352;

    // 0x141b0884b: add rax, r9
    rax = t353;

    // 0x141b0884e: add rax, rdi
    rax = t354;

    // 0x141b08851: add rax, r10
    rax = t355;

    // 0x141b0885e: add rdx, rax
    rdx = t356;

    // 0x141b08861: mov r8, qword ptr [rbp - 0x80]
    r8 = v9058;

    // 0x141b08865: imul rcx, r8
    rcx = t357;

    // 0x141b08869: add rdx, rcx
    rdx = t358;

    // 0x141b0886c: mov r9, rdx
    r9 = v10245;

    // 0x141b08873: mov rax, qword ptr [rbp - 0x28]
    rax = v8159;

    // 0x141b08877: or al, byte ptr [rbp - 0x18]
    rax = t359;

    // 0x141b0887a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7676;

    // 0x141b0887e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8268;

    // 0x141b08882: or cl, sil
    rcx = t360;

    // 0x141b08885: or cl, al
    rcx = t361;

    // 0x141b08887: mov rdx, rcx
    rdx = v10286;

    // 0x141b08894: mov rdi, r15
    rdi = v9781;

    // 0x141b08897: xor rax, r15
    rax = t362;

    // 0x141b088a4: add r10, rax
    r10 = t363;

    // 0x141b088a7: mov rcx, r10
    rcx = v10308;

    // 0x141b088aa: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9563;

    // 0x141b088b1: sub rcx, r15
    rcx = t364;

    // 0x141b088b4: movzx edx, dl
    rdx = t365;

    // 0x141b088b7: mov r13, qword ptr [rbp - 8]
    r13 = v9802;

    // 0x141b088bb: and edx, r13d
    rdx = t366;

    // 0x141b088be: or edx, r11d
    rdx = t367;

    // 0x141b088c5: imul rcx, rdx
    rcx = t368;

    // 0x141b088c9: sub r14, r15
    r14 = t369;

    // 0x141b088cc: sub r14, rcx
    r14 = t370;

    // 0x141b088cf: or r8, rbx
    r8 = t371;

    // 0x141b088d2: imul r14, r8
    r14 = t372;

    // 0x141b088da: add r14, rcx
    r14 = t373;

    // 0x141b088dd: add r14, r15
    r14 = t374;

    // 0x141b088e0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7218;

    // 0x141b088e7: sub rcx, rax
    rcx = t375;

    // 0x141b088f4: add rax, rcx
    rax = t376;

    // 0x141b088f7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8687;

    // 0x141b088fe: or rcx, qword ptr [rbp - 0x108]
    rcx = t377;

    // 0x141b08905: or rcx, qword ptr [rbp - 0x110]
    rcx = t378;

    // 0x141b0890c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8795;

    // 0x141b0891a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9415;

    // 0x141b08925: mov r9, rcx
    r9 = v10455;

    // 0x141b08928: setne cl
    rcx = t379;

    // 0x141b08935: xor rbx, rdi
    rbx = t380;

    // 0x141b08938: mov rdx, rdi
    rdx = v10297;

    // 0x141b08945: xor rdi, rdx
    rdi = t381;

    // 0x141b0894c: not dl
    rdx = t382;

    // 0x141b0894e: or cl, sil
    rcx = t383;

    // 0x141b08951: or dl, sil
    rdx = t384;

    // 0x141b08954: movzx edx, dl
    rdx = t385;

    // 0x141b08957: or edx, r12d
    rdx = t386;

    // 0x141b0895a: movzx ecx, cl
    rcx = t387;

    // 0x141b0895d: and ecx, edx
    rcx = t388;

    // 0x141b0895f: or rcx, r8
    rcx = t389;

    // 0x141b08962: imul rcx, rax
    rcx = t390;

    // 0x141b08966: add rcx, r10
    rcx = t391;

    // 0x141b08969: mov rdi, r9
    rdi = v10492;

    // 0x141b08973: mov rax, qword ptr [rbp - 0xd0]
    rax = v9576;

    // 0x141b0897a: sub rax, rbx
    rax = t392;

    // 0x141b08987: add r9, rax
    r9 = t393;

    // 0x141b0898a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7403;

    // 0x141b0898e: or rcx, qword ptr [rbp - 0x138]
    rcx = v7516;

    // 0x141b08995: mov rax, qword ptr [rbp - 0x130]
    rax = v7620;

    // 0x141b0899c: or rax, rcx
    rax = v10621;

    // 0x141b089a9: mov r14, qword ptr [rbp - 0x38]
    r14 = v9651;

    // 0x141b089bb: add rcx, rdx
    rcx = v10645;

    // 0x141b089be: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7637;

    // 0x141b089c5: imul rcx, rsi
    rcx = v10647;

    // 0x141b089de: mov rcx, r13
    rcx = v10332;

    // 0x141b089e1: imul r8, r13
    r8 = t394;

    // 0x141b089e9: sub rdx, r8
    rdx = t395;

    // 0x141b089f6: add r8, rdx
    r8 = t396;

    // 0x141b089f9: imul r8, r12
    r8 = t397;

    // 0x141b08a01: sub rdx, r8
    rdx = t398;

    // 0x141b08a04: add r15, rdx
    r15 = t399;

    // 0x141b08a07: imul r15, r11
    r15 = t400;

    // 0x141b08a0b: sub rdx, r15
    rdx = t401;

    // 0x141b08a18: add r13, rdx
    r13 = t402;

    // 0x141b08a1b: mov r11, qword ptr [rbp - 0x78]
    r11 = v9107;

    // 0x141b08a1f: imul r13, r11
    r13 = t403;

    // 0x141b08a23: or r11, rcx
    r11 = t404;

    // 0x141b08a26: or r11, qword ptr [rbp - 0x118]
    r11 = t405;

    // 0x141b08a2d: or rax, r11
    rax = v10785;

    // 0x141b08a30: or rax, r12
    rax = t406;

    // 0x141b08a33: mov r8, r12
    r8 = v9844;

    // 0x141b08a3a: imul rax, r9
    rax = t407;

    // 0x141b08a3e: mov r9, rax
    r9 = v10819;

    // 0x141b08a4b: add rax, rbx
    rax = t408;

    // 0x141b08a4e: add rax, r9
    rax = t409;

    // 0x141b08a51: mov rbx, rdi
    rbx = v10586;

    // 0x141b08a7e: or r14, rsi
    r14 = v10655;

    // 0x141b08a81: mov r12, rsi
    r12 = v10655;

    // 0x141b08a84: or r14, r11
    r14 = t410;

    // 0x141b08a87: or r14, r8
    r14 = t411;

    // 0x141b08a8a: imul r14, qword ptr [rbp - 0x100]
    r14 = t412;

    // 0x141b08a9c: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9156;

    // 0x141b08aa7: add r14, r11
    r14 = t413;

    // 0x141b08ab1: mov r8, rbx
    r8 = v10843;

    // 0x141b08ab4: mov r14, qword ptr [rbp - 0x90]
    r14 = v7976;

    // 0x141b08abb: mov rax, qword ptr [rbp - 0x120]
    rax = v8734;

    // 0x141b08ac2: sub r14, rax
    r14 = t414;

    // 0x141b08ac5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10343;

    // 0x141b08ac9: imul r14, rsi
    r14 = t415;

    // 0x141b08acd: lea r11, [r14 + rax]
    r11 = t416;

    // 0x141b08adb: imul rax, rbx
    rax = t417;

    // 0x141b08adf: sub rax, r14
    rax = t418;

    // 0x141b08ae2: mov r14, qword ptr [rbp - 0x18]
    r14 = v10381;

    // 0x141b08ae6: imul rax, r14
    rax = t419;

    // 0x141b08aea: add rax, r11
    rax = t420;

    // 0x141b08af4: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9589;

    // 0x141b08afb: sub r10, r11
    r10 = t421;

    // 0x141b08afe: imul r10, rsi
    r10 = t422;

    // 0x141b08b02: sub rdi, r11
    rdi = t423;

    // 0x141b08b05: add r11, r10
    r11 = t424;

    // 0x141b08b08: sub rdi, r10
    rdi = t425;

    // 0x141b08b0b: imul rdi, r14
    rdi = t426;

    // 0x141b08b0f: add rdi, r11
    rdi = t427;

    // 0x141b08b19: mov rax, qword ptr [rbp - 0x58]
    rax = v9722;

    // 0x141b08b1d: sub rax, rcx
    rax = v11052;

    // 0x141b08b2d: imul r10, r12
    r10 = v11064;

    // 0x141b08b31: mov r14, qword ptr [rbp - 0x88]
    r14 = v9550;

    // 0x141b08b38: add rcx, r14
    rcx = v11076;

    // 0x141b08b3b: mov r11, qword ptr [rbp - 0x140]
    r11 = v7852;

    // 0x141b08b42: mov r12, qword ptr [rbp - 0x48]
    r12 = v9900;

    // 0x141b08b46: sub r12, r11
    r12 = t428;

    // 0x141b08b49: add r14, r11
    r14 = t429;

    // 0x141b08b4c: add r9, r11
    r9 = v11086;

    // 0x141b08b4f: sub r11, rcx
    r11 = t430;

    // 0x141b08b52: add r11, qword ptr [rbp - 0x20]
    r11 = t431;

    // 0x141b08b56: sub r11, r10
    r11 = t432;

    // 0x141b08b63: add rbx, r11
    rbx = t433;

    // 0x141b08b66: mov r11, rbx
    r11 = v11140;

    // 0x141b08b69: imul r11, qword ptr [rbp - 8]
    r11 = t434;

    // 0x141b08b6e: add rcx, r10
    rcx = t435;

    // 0x141b08b71: add rcx, r11
    rcx = t436;

    // 0x141b08b74: sub rbx, r11
    rbx = t437;

    // 0x141b08b81: sub r10, rcx
    r10 = t438;

    // 0x141b08b84: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9844;

    // 0x141b08b88: imul r10, rsi
    r10 = t439;

    // 0x141b08b8c: sub rbx, r10
    rbx = t440;

    // 0x141b08b8f: add r10, rcx
    r10 = t441;

    // 0x141b08b9c: add rax, r10
    rax = t442;

    // 0x141b08b9f: mov r11, qword ptr [rbp - 0x70]
    r11 = v8714;

    // 0x141b08ba3: imul rbx, r11
    rbx = t443;

    // 0x141b08ba7: add rax, rbx
    rax = t444;

    // 0x141b08bbb: add rax, r12
    rax = t445;

    // 0x141b08bbe: imul rax, rsi
    rax = t446;

    // 0x141b08bc2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9997;

    // 0x141b08bc6: sub rcx, rax
    rcx = t447;

    // 0x141b08bd3: add r10, rcx
    r10 = t448;

    // 0x141b08bd6: imul r10, r11
    r10 = t449;

    // 0x141b08bda: add r14, rax
    r14 = t450;

    // 0x141b08be7: add rax, r14
    rax = t451;

    // 0x141b08bea: add rax, r10
    rax = t452;

    // 0x141b08bf4: sub rdx, r13
    rdx = t453;

    // 0x141b08c01: add rax, rdx
    rax = t454;

    // 0x141b08c04: imul rax, qword ptr [rbp - 0x80]
    rax = t455;

    // 0x141b08c0d: add r9, qword ptr [rbp - 0x10]
    r9 = t456;

    // 0x141b08c11: add r9, qword ptr [rbp - 0x60]
    r9 = t457;

    // 0x141b08c15: add r9, r15
    r9 = t458;

    // 0x141b08c18: add r9, r13
    r9 = t459;

    // 0x141b08c1b: add r9, rax
    r9 = t460;

    // 0x141b08c28: add rax, r9
    rax = t461;

    // 0x141b08c2b: add rax, qword ptr [rbp - 0x40]
    rax = t462;

    // 0x141b08c2f: mov r12, r8
    r12 = v10930;

    // 0x141b08c39: pop rbp
    rbp = v7189;

    // 0x140413489: mov rsp, r12
    rsp = v11408;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10411;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5997;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10479;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6106;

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
    rax = v10578;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10835;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10911;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10972;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11033;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v11436;

    // 0x1401b0df3: mov r8, rcx
    r8 = v11436;

    // 0x1401b0df6: imul r8, rax
    r8 = t463;

    // 0x1401b0dfa: mov r14, r8
    r14 = v11588;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t464;

    // 0x1401b0e01: mov rcx, r8
    rcx = v11588;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t465;

    // 0x1401b0e08: mov r15, r14
    r15 = v11594;

    // 0x1401b0e0b: shr r15, cl
    r15 = t466;

    // 0x1401b0e17: xor r15, r8
    r15 = t467;

    // 0x1401b0e1a: imul r15, rax
    r15 = t468;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t469;

    // 0x1401b0e21: shr r14, cl
    r14 = t470;

    // 0x1401b0e24: xor r14, r8
    r14 = t471;

    // 0x1401b0e27: imul r14, rax
    r14 = t472;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t473;

    // 0x1401b0e38: imul rcx, r14
    rcx = t474;

    // 0x1401b0e46: xor rax, rcx
    rax = t475;

    // 0x1401b0e51: sub r8, rcx
    r8 = v11687;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t476;

    // 0x1401b0e69: neg rcx
    rcx = t477;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t478;

    // 0x1401b0e89: xor r8, rcx
    r8 = t479;

    // 0x1401b0e96: imul rcx, r15
    rcx = t480;

    // 0x1401b0ea1: neg rcx
    rcx = t481;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t482;

    // 0x1401b0eba: imul rcx, r14
    rcx = t483;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t484;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v11795;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v11783;

    // 0x14027c200: mov rax, rcx
    rax = v11810;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t485;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t486;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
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
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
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
    *(uint8_t*)0x7fff001fee97 = t501;
    *(uint8_t*)0x7fff001fee96 = t502;
    *(uint8_t*)0x7fff001fee95 = t503;
    *(uint8_t*)0x7fff001fee94 = t504;
    *(uint8_t*)0x7fff001fee93 = t505;
    *(uint8_t*)0x7fff001fee92 = t506;
    *(uint8_t*)0x7fff001fee91 = t507;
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
    *(uint8_t*)0x7fff001feecf = t508;
    *(uint8_t*)0x7fff001feece = t509;
    *(uint8_t*)0x7fff001feecd = t510;
    *(uint8_t*)0x7fff001feecc = t511;
    *(uint8_t*)0x7fff001feecb = t512;
    *(uint8_t*)0x7fff001feeca = t513;
    *(uint8_t*)0x7fff001feec9 = t514;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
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
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403de0aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170c543: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170c551: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14170c563: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14170c575: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14170c58a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142608f8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142608fde: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfa6dcc1a8e08820d;

    // 0x142608ff1: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfa6dcc1a8e08820e;

    // 0x142608ffb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x142609013: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x4428a05825ed22c4;

    // 0x14260901a: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x142609027: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x4428a05825ed22c3;

    // 0x142609036: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2971;

    // 0x14260906d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3044;

    // 0x142609079: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t571;
    *(uint8_t*)0x7fff001fedb6 = t572;
    *(uint8_t*)0x7fff001fedb5 = t573;
    *(uint8_t*)0x7fff001fedb4 = t574;
    *(uint8_t*)0x7fff001fedb3 = t575;
    *(uint8_t*)0x7fff001fedb2 = t576;
    *(uint8_t*)0x7fff001fedb1 = t577;
    *(uint64_t*)0x7fff001fedb0 = v3057;

    // 0x142609082: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3070;

    // 0x14260908b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t578;
    *(uint8_t*)0x7fff001fed1e = t579;
    *(uint8_t*)0x7fff001fed1d = t580;
    *(uint8_t*)0x7fff001fed1c = t581;
    *(uint8_t*)0x7fff001fed1b = t582;
    *(uint8_t*)0x7fff001fed1a = t583;
    *(uint8_t*)0x7fff001fed19 = t584;
    *(uint64_t*)0x7fff001fed18 = v3083;

    // 0x14260909a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t585;
    *(uint8_t*)0x7fff001fedf6 = t586;
    *(uint8_t*)0x7fff001fedf5 = t587;
    *(uint8_t*)0x7fff001fedf4 = t588;
    *(uint8_t*)0x7fff001fedf3 = t589;
    *(uint8_t*)0x7fff001fedf2 = t590;
    *(uint8_t*)0x7fff001fedf1 = t591;
    *(uint64_t*)0x7fff001fedf0 = v3096;

    // 0x1426090a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3109;

    // 0x1426090b5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v3122;

    // 0x1426090c9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t599;
    *(uint8_t*)0x7fff001fed76 = t600;
    *(uint8_t*)0x7fff001fed75 = t601;
    *(uint8_t*)0x7fff001fed74 = t602;
    *(uint8_t*)0x7fff001fed73 = t603;
    *(uint8_t*)0x7fff001fed72 = t604;
    *(uint8_t*)0x7fff001fed71 = t605;
    *(uint64_t*)0x7fff001fed70 = v3137;

    // 0x1426090d8: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3150;

    // 0x1426090e7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3163;

    // 0x1426090f6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3176;

    // 0x14260910c: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v2920;

    // 0x142609156: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2920;

    // 0x142609189: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3211;

    // 0x14260919d: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t606;
    *(uint8_t*)0x7fff001fed0e = t607;
    *(uint8_t*)0x7fff001fed0d = t608;
    *(uint8_t*)0x7fff001fed0c = t609;
    *(uint8_t*)0x7fff001fed0b = t610;
    *(uint8_t*)0x7fff001fed0a = t611;
    *(uint8_t*)0x7fff001fed09 = t612;
    *(uint64_t*)0x7fff001fed08 = v3373;

    // 0x1426091a4: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t613;
    *(uint8_t*)0x7fff001fede6 = t614;
    *(uint8_t*)0x7fff001fede5 = t615;
    *(uint8_t*)0x7fff001fede4 = t616;
    *(uint8_t*)0x7fff001fede3 = t617;
    *(uint8_t*)0x7fff001fede2 = t618;
    *(uint8_t*)0x7fff001fede1 = t619;
    *(uint64_t*)0x7fff001fede0 = v3135;

    // 0x1426091ec: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142609211: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260924e: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed00 = v3589;

    // 0x142609298: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed07 = t620;
    *(uint8_t*)0x7fff001fed06 = t621;
    *(uint8_t*)0x7fff001fed05 = t622;
    *(uint8_t*)0x7fff001fed04 = t623;
    *(uint8_t*)0x7fff001fed03 = t624;
    *(uint8_t*)0x7fff001fed02 = t625;
    *(uint8_t*)0x7fff001fed01 = t626;
    *(uint64_t*)0x7fff001fed00 = v3675;

    // 0x1426092df: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed07 = t627;
    *(uint8_t*)0x7fff001fed06 = t628;
    *(uint8_t*)0x7fff001fed05 = t629;
    *(uint8_t*)0x7fff001fed04 = t630;
    *(uint8_t*)0x7fff001fed03 = t631;
    *(uint8_t*)0x7fff001fed02 = t632;
    *(uint8_t*)0x7fff001fed01 = t633;
    *(uint64_t*)0x7fff001fed00 = v3759;

    // 0x142609305: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3528;

    // 0x142609326: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed07 = t613;
    *(uint8_t*)0x7fff001fed06 = t614;
    *(uint8_t*)0x7fff001fed05 = t615;
    *(uint8_t*)0x7fff001fed04 = t616;
    *(uint8_t*)0x7fff001fed03 = t617;
    *(uint8_t*)0x7fff001fed02 = t618;
    *(uint8_t*)0x7fff001fed01 = t619;
    *(uint64_t*)0x7fff001fed00 = v3135;

    // 0x1426094c4: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4304;

    // 0x1426094cc: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4319;

    // 0x1426094d4: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v4334;

    // 0x1426094de: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t634;
    *(uint8_t*)0x7fff001fed26 = t635;
    *(uint8_t*)0x7fff001fed25 = t636;
    *(uint8_t*)0x7fff001fed24 = t637;
    *(uint8_t*)0x7fff001fed23 = t638;
    *(uint8_t*)0x7fff001fed22 = t639;
    *(uint8_t*)0x7fff001fed21 = t640;
    *(uint64_t*)0x7fff001fed20 = v4349;

    // 0x142609533: cmp r14, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x14260953e: and ecx, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x142609540: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t643;
    *(uint8_t*)0x7fff001fed2e = t644;
    *(uint8_t*)0x7fff001fed2d = t645;
    *(uint8_t*)0x7fff001fed2c = t646;
    *(uint8_t*)0x7fff001fed2b = t647;
    *(uint8_t*)0x7fff001fed2a = t648;
    *(uint8_t*)0x7fff001fed29 = t649;
    *(uint64_t*)0x7fff001fed28 = v4466;

    // 0x142609552: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x342ec1;

    // 0x14260955b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4504;

    // 0x1426095e5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4657;

    // 0x142609650: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4779;

    // 0x142609671: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4819;

    // 0x142609678: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x14260968f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4867;

    // 0x1426096e7: mov qword ptr [rcx + r15], r9
    *(uint64_t*)0x7fff001fed00 = v3959;

    // 0x1426096f5: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v4996;

    // 0x142609702: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5016;

    // 0x14260970d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5036;

    // 0x142609745: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5105;

    // 0x1426097a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5225;

    // 0x14260987a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x142609895: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v5368;

    // 0x1426098c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x281bdc3b83f46ac1;

    // 0x142609945: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t650;
    *(uint8_t*)0x7fff001fedbe = t651;
    *(uint8_t*)0x7fff001fedbd = t652;
    *(uint8_t*)0x7fff001fedbc = t653;
    *(uint8_t*)0x7fff001fedbb = t654;
    *(uint8_t*)0x7fff001fedba = t655;
    *(uint8_t*)0x7fff001fedb9 = t656;
    *(uint64_t*)0x7fff001fedb8 = v5713;

    // 0x14260998c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t657;
    *(uint8_t*)0x7fff001fedc6 = t658;
    *(uint8_t*)0x7fff001fedc5 = t659;
    *(uint8_t*)0x7fff001fedc4 = t660;
    *(uint8_t*)0x7fff001fedc3 = t661;
    *(uint8_t*)0x7fff001fedc2 = t662;
    *(uint8_t*)0x7fff001fedc1 = t663;
    *(uint64_t*)0x7fff001fedc0 = v5779;

    // 0x1426099a7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5816;

    // 0x1426099b1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5838;

    // 0x1426099f9: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t650;
    *(uint8_t*)0x7fff001fee46 = t651;
    *(uint8_t*)0x7fff001fee45 = t652;
    *(uint8_t*)0x7fff001fee44 = t653;
    *(uint8_t*)0x7fff001fee43 = t654;
    *(uint8_t*)0x7fff001fee42 = t655;
    *(uint8_t*)0x7fff001fee41 = t656;
    *(uint64_t*)0x7fff001fee40 = v5713;

    // 0x1426099fc: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v5913;

    // 0x142609a17: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5573;

    // 0x142609a25: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5997;

    // 0x142609a6e: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t671;
    *(uint8_t*)0x7fff001fee96 = t672;
    *(uint8_t*)0x7fff001fee95 = t673;
    *(uint8_t*)0x7fff001fee94 = t674;
    *(uint8_t*)0x7fff001fee93 = t675;
    *(uint8_t*)0x7fff001fee92 = t676;
    *(uint8_t*)0x7fff001fee91 = t677;
    *(uint64_t*)0x7fff001fee90 = v6075;

    // 0x142609a87: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t678;
    *(uint8_t*)0x7fff001feece = t679;
    *(uint8_t*)0x7fff001feecd = t680;
    *(uint8_t*)0x7fff001feecc = t681;
    *(uint8_t*)0x7fff001feecb = t682;
    *(uint8_t*)0x7fff001feeca = t683;
    *(uint8_t*)0x7fff001feec9 = t684;
    *(uint64_t*)0x7fff001feec8 = v6106;

    // 0x142609b11: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t685;
    *(uint8_t*)0x7fff001fee26 = t686;
    *(uint8_t*)0x7fff001fee25 = t687;
    *(uint8_t*)0x7fff001fee24 = t688;
    *(uint8_t*)0x7fff001fee23 = t689;
    *(uint8_t*)0x7fff001fee22 = t690;
    *(uint8_t*)0x7fff001fee21 = t691;
    *(uint64_t*)0x7fff001fee20 = v6219;

    // 0x142609b19: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t692;
    *(uint8_t*)0x7fff001fee16 = t693;
    *(uint8_t*)0x7fff001fee15 = t694;
    *(uint8_t*)0x7fff001fee14 = t695;
    *(uint8_t*)0x7fff001fee13 = t696;
    *(uint8_t*)0x7fff001fee12 = t697;
    *(uint8_t*)0x7fff001fee11 = t698;
    *(uint64_t*)0x7fff001fee10 = v6234;

    // 0x142609b31: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t699;
    *(uint8_t*)0x7fff001fedde = t700;
    *(uint8_t*)0x7fff001feddd = t701;
    *(uint8_t*)0x7fff001feddc = t702;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v6259;

    // 0x142609b76: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6333;

    // 0x142609b8f: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t706;
    *(uint8_t*)0x7fff001fef46 = t707;
    *(uint8_t*)0x7fff001fef45 = t708;
    *(uint8_t*)0x7fff001fef44 = t709;
    *(uint8_t*)0x7fff001fef43 = t710;
    *(uint8_t*)0x7fff001fef42 = t711;
    *(uint8_t*)0x7fff001fef41 = t712;
    *(uint64_t*)0x7fff001fef40 = v6368;

    // 0x142609bd4: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t713;
    *(uint8_t*)0x7fff001fef96 = t714;
    *(uint8_t*)0x7fff001fef95 = t715;
    *(uint8_t*)0x7fff001fef94 = t716;
    *(uint8_t*)0x7fff001fef93 = t717;
    *(uint8_t*)0x7fff001fef92 = t718;
    *(uint8_t*)0x7fff001fef91 = t719;
    *(uint64_t*)0x7fff001fef90 = v6453;

    // 0x142609c5f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t720;
    *(uint8_t*)0x7fff001fedd6 = t721;
    *(uint8_t*)0x7fff001fedd5 = t722;
    *(uint8_t*)0x7fff001fedd4 = t723;
    *(uint8_t*)0x7fff001fedd3 = t724;
    *(uint8_t*)0x7fff001fedd2 = t725;
    *(uint8_t*)0x7fff001fedd1 = t726;
    *(uint64_t*)0x7fff001fedd0 = v6592;

    // 0x142609c9b: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6649;

    // 0x142609cb9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t727;
    *(uint8_t*)0x7fff001fede6 = t728;
    *(uint8_t*)0x7fff001fede5 = t729;
    *(uint8_t*)0x7fff001fede4 = t730;
    *(uint8_t*)0x7fff001fede3 = t731;
    *(uint8_t*)0x7fff001fede2 = t732;
    *(uint8_t*)0x7fff001fede1 = t733;
    *(uint64_t*)0x7fff001fede0 = v6686;

    // 0x142609d33: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t734;
    *(uint8_t*)0x7fff001fefb6 = t735;
    *(uint8_t*)0x7fff001fefb5 = t736;
    *(uint8_t*)0x7fff001fefb4 = t737;
    *(uint8_t*)0x7fff001fefb3 = t738;
    *(uint8_t*)0x7fff001fefb2 = t739;
    *(uint8_t*)0x7fff001fefb1 = t740;
    *(uint64_t*)0x7fff001fefb0 = v6842;

    // 0x142609d93: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t741;
    *(uint8_t*)0x7fff001fefde = t742;
    *(uint8_t*)0x7fff001fefdd = t743;
    *(uint8_t*)0x7fff001fefdc = t744;
    *(uint8_t*)0x7fff001fefdb = t745;
    *(uint8_t*)0x7fff001fefda = t746;
    *(uint8_t*)0x7fff001fefd9 = t747;
    *(uint64_t*)0x7fff001fefd8 = v6961;

    // 0x142609dab: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t748;
    *(uint8_t*)0x7fff001fefe6 = t749;
    *(uint8_t*)0x7fff001fefe5 = t750;
    *(uint8_t*)0x7fff001fefe4 = t751;
    *(uint8_t*)0x7fff001fefe3 = t752;
    *(uint8_t*)0x7fff001fefe2 = t753;
    *(uint8_t*)0x7fff001fefe1 = t754;
    *(uint64_t*)0x7fff001fefe0 = v6990;

    // 0x142609dc4: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t755;
    *(uint8_t*)0x7fff001fefee = t756;
    *(uint8_t*)0x7fff001fefed = t757;
    *(uint8_t*)0x7fff001fefec = t758;
    *(uint8_t*)0x7fff001fefeb = t759;
    *(uint8_t*)0x7fff001fefea = t760;
    *(uint8_t*)0x7fff001fefe9 = t761;
    *(uint64_t*)0x7fff001fefe8 = v7019;

    // 0x142609ddd: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t762;
    *(uint8_t*)0x7fff001feff6 = t763;
    *(uint8_t*)0x7fff001feff5 = t764;
    *(uint8_t*)0x7fff001feff4 = t765;
    *(uint8_t*)0x7fff001feff3 = t766;
    *(uint8_t*)0x7fff001feff2 = t767;
    *(uint8_t*)0x7fff001feff1 = t768;
    *(uint64_t*)0x7fff001feff0 = v7048;

    // 0x141b07e72: push rbp
    *(uint8_t*)0x7fff001fee37 = t769;
    *(uint8_t*)0x7fff001fee36 = t770;
    *(uint8_t*)0x7fff001fee35 = t771;
    *(uint8_t*)0x7fff001fee34 = t772;
    *(uint8_t*)0x7fff001fee33 = t773;
    *(uint8_t*)0x7fff001fee32 = t774;
    *(uint8_t*)0x7fff001fee31 = t775;
    *(uint64_t*)0x7fff001fee30 = v7189;

    // 0x141b07e8d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7218;

    // 0x141b07f3d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7403;

    // 0x141b07f51: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v7327;

    // 0x141b07f77: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7376;

    // 0x141b07f90: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7516;

    // 0x141b07fda: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b07fe0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7620;

    // 0x141b07ff1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7637;

    // 0x141b08008: cmp r11, rax
    *(bytes<0>*)<sym> = t776;

    // 0x141b0800e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7676;

    // 0x141b0801e: cmp r11, rax
    *(bytes<0>*)<sym> = t777;

    // 0x141b08042: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7706;

    // 0x141b08056: cmp r11, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x141b08086: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t779;
    *(uint8_t*)0x7fff001fede6 = t780;
    *(uint8_t*)0x7fff001fede5 = t781;
    *(uint8_t*)0x7fff001fede4 = t782;
    *(uint8_t*)0x7fff001fede3 = t783;
    *(uint8_t*)0x7fff001fede2 = t784;
    *(uint8_t*)0x7fff001fede1 = t785;
    *(uint64_t*)0x7fff001fede0 = v7811;

    // 0x141b08097: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v7231;

    // 0x141b080ab: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7852;

    // 0x141b080cc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t793;
    *(uint8_t*)0x7fff001fedee = t794;
    *(uint8_t*)0x7fff001feded = t795;
    *(uint8_t*)0x7fff001fedec = t796;
    *(uint8_t*)0x7fff001fedeb = t797;
    *(uint8_t*)0x7fff001fedea = t798;
    *(uint8_t*)0x7fff001fede9 = t799;
    *(uint64_t*)0x7fff001fede8 = v7895;

    // 0x141b08111: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t800;
    *(uint8_t*)0x7fff001fedfe = t801;
    *(uint8_t*)0x7fff001fedfd = t802;
    *(uint8_t*)0x7fff001fedfc = t803;
    *(uint8_t*)0x7fff001fedfb = t804;
    *(uint8_t*)0x7fff001fedfa = t805;
    *(uint8_t*)0x7fff001fedf9 = t806;
    *(uint64_t*)0x7fff001fedf8 = v7959;

    // 0x141b08123: cmp rdx, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x141b08126: adc r10d, eax
    *(bytes<0>*)<sym> = t808;

    // 0x141b0819a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t809;
    *(uint8_t*)0x7fff001fedf6 = t810;
    *(uint8_t*)0x7fff001fedf5 = t811;
    *(uint8_t*)0x7fff001fedf4 = t812;
    *(uint8_t*)0x7fff001fedf3 = t813;
    *(uint8_t*)0x7fff001fedf2 = t814;
    *(uint8_t*)0x7fff001fedf1 = t815;
    *(uint64_t*)0x7fff001fedf0 = v8141;

    // 0x141b081a1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8159;

    // 0x141b081d4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t816;
    *(uint8_t*)0x7fff001fed6e = t817;
    *(uint8_t*)0x7fff001fed6d = t818;
    *(uint8_t*)0x7fff001fed6c = t819;
    *(uint8_t*)0x7fff001fed6b = t820;
    *(uint8_t*)0x7fff001fed6a = t821;
    *(uint8_t*)0x7fff001fed69 = t822;
    *(uint64_t*)0x7fff001fed68 = v8121;

    // 0x141b081ea: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t823;
    *(uint8_t*)0x7fff001fed5e = t824;
    *(uint8_t*)0x7fff001fed5d = t825;
    *(uint8_t*)0x7fff001fed5c = t826;
    *(uint8_t*)0x7fff001fed5b = t827;
    *(uint8_t*)0x7fff001fed5a = t828;
    *(uint8_t*)0x7fff001fed59 = t829;
    *(uint64_t*)0x7fff001fed58 = v8250;

    // 0x141b081f4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8268;

    // 0x141b08235: cmp rsi, rax
    *(bytes<0>*)<sym> = t830;

    // 0x141b0823b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8363;

    // 0x141b08242: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8376;

    // 0x141b082b1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t831;
    *(uint8_t*)0x7fff001fed2e = t832;
    *(uint8_t*)0x7fff001fed2d = t833;
    *(uint8_t*)0x7fff001fed2c = t834;
    *(uint8_t*)0x7fff001fed2b = t835;
    *(uint8_t*)0x7fff001fed2a = t836;
    *(uint8_t*)0x7fff001fed29 = t837;
    *(uint64_t*)0x7fff001fed28 = v8500;

    // 0x141b082c5: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t838;
    *(uint8_t*)0x7fff001feda6 = t839;
    *(uint8_t*)0x7fff001feda5 = t840;
    *(uint8_t*)0x7fff001feda4 = t841;
    *(uint8_t*)0x7fff001feda3 = t842;
    *(uint8_t*)0x7fff001feda2 = t843;
    *(uint8_t*)0x7fff001feda1 = t844;
    *(uint64_t*)0x7fff001feda0 = v7976;

    // 0x141b082fb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t845;
    *(uint8_t*)0x7fff001fed26 = t846;
    *(uint8_t*)0x7fff001fed25 = t847;
    *(uint8_t*)0x7fff001fed24 = t848;
    *(uint8_t*)0x7fff001fed23 = t849;
    *(uint8_t*)0x7fff001fed22 = t850;
    *(uint8_t*)0x7fff001fed21 = t851;
    *(uint64_t*)0x7fff001fed20 = v8591;

    // 0x141b08349: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t852;
    *(uint8_t*)0x7fff001fed3e = t853;
    *(uint8_t*)0x7fff001fed3d = t854;
    *(uint8_t*)0x7fff001fed3c = t855;
    *(uint8_t*)0x7fff001fed3b = t856;
    *(uint8_t*)0x7fff001fed3a = t857;
    *(uint8_t*)0x7fff001fed39 = t858;
    *(uint64_t*)0x7fff001fed38 = v8687;

    // 0x141b08358: movzx eax, al
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x141b0835b: and ecx, eax
    *(bytes<0>*)<sym> = t861;

    // 0x141b08360: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t862;
    *(uint8_t*)0x7fff001fedc6 = t863;
    *(uint8_t*)0x7fff001fedc5 = t864;
    *(uint8_t*)0x7fff001fedc4 = t865;
    *(uint8_t*)0x7fff001fedc3 = t866;
    *(uint8_t*)0x7fff001fedc2 = t867;
    *(uint8_t*)0x7fff001fedc1 = t868;
    *(uint64_t*)0x7fff001fedc0 = v8714;

    // 0x141b0836c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t869;
    *(uint8_t*)0x7fff001fed16 = t870;
    *(uint8_t*)0x7fff001fed15 = t871;
    *(uint8_t*)0x7fff001fed14 = t872;
    *(uint8_t*)0x7fff001fed13 = t873;
    *(uint8_t*)0x7fff001fed12 = t874;
    *(uint8_t*)0x7fff001fed11 = t875;
    *(uint64_t*)0x7fff001fed10 = v8734;

    // 0x141b0841f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t876;
    *(uint8_t*)0x7fff001fed7e = t877;
    *(uint8_t*)0x7fff001fed7d = t878;
    *(uint8_t*)0x7fff001fed7c = t879;
    *(uint8_t*)0x7fff001fed7b = t880;
    *(uint8_t*)0x7fff001fed7a = t881;
    *(uint8_t*)0x7fff001fed79 = t882;
    *(uint64_t*)0x7fff001fed78 = v8855;

    // 0x141b08437: mov r9d, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x141b0847f: cmp r12, rcx
    *(bytes<0>*)<sym> = t884;

    // 0x141b0848a: movzx eax, al
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x141b0848d: and ecx, eax
    *(bytes<0>*)<sym> = t887;

    // 0x141b0848f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t888;
    *(uint8_t*)0x7fff001fedb6 = t889;
    *(uint8_t*)0x7fff001fedb5 = t890;
    *(uint8_t*)0x7fff001fedb4 = t891;
    *(uint8_t*)0x7fff001fedb3 = t892;
    *(uint8_t*)0x7fff001fedb2 = t893;
    *(uint8_t*)0x7fff001fedb1 = t894;
    *(uint64_t*)0x7fff001fedb0 = v9058;

    // 0x141b084a1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t895;
    *(uint8_t*)0x7fff001fed1e = t896;
    *(uint8_t*)0x7fff001fed1d = t897;
    *(uint8_t*)0x7fff001fed1c = t898;
    *(uint8_t*)0x7fff001fed1b = t899;
    *(uint8_t*)0x7fff001fed1a = t900;
    *(uint8_t*)0x7fff001fed19 = t901;
    *(uint64_t*)0x7fff001fed18 = v9087;

    // 0x141b084a8: movzx esi, r9b
    *(bytes<0>*)<sym> = t902;
    *(bytes<0>*)<sym> = t903;

    // 0x141b084ac: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t904;
    *(uint8_t*)0x7fff001fedbe = t905;
    *(uint8_t*)0x7fff001fedbd = t906;
    *(uint8_t*)0x7fff001fedbc = t907;
    *(uint8_t*)0x7fff001fedbb = t908;
    *(uint8_t*)0x7fff001fedba = t909;
    *(uint8_t*)0x7fff001fedb9 = t910;
    *(uint64_t*)0x7fff001fedb8 = v9107;

    // 0x141b0857e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v9156;

    // 0x141b085bc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t911;
    *(uint8_t*)0x7fff001fed86 = t912;
    *(uint8_t*)0x7fff001fed85 = t913;
    *(uint8_t*)0x7fff001fed84 = t914;
    *(uint8_t*)0x7fff001fed83 = t915;
    *(uint8_t*)0x7fff001fed82 = t916;
    *(uint8_t*)0x7fff001fed81 = t917;
    *(uint64_t*)0x7fff001fed80 = v9415;

    // 0x141b085d8: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t918;
    *(uint8_t*)0x7fff001fed36 = t919;
    *(uint8_t*)0x7fff001fed35 = t920;
    *(uint8_t*)0x7fff001fed34 = t921;
    *(uint8_t*)0x7fff001fed33 = t922;
    *(uint8_t*)0x7fff001fed32 = t923;
    *(uint8_t*)0x7fff001fed31 = t924;
    *(uint64_t*)0x7fff001fed30 = v9436;

    // 0x141b085e2: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0x88;
    *(uint8_t*)0x7fff001fed4d = 0xe2;
    *(uint8_t*)0x7fff001fed4c = 0xa9;
    *(uint8_t*)0x7fff001fed4b = 0x94;
    *(uint8_t*)0x7fff001fed4a = 0x26;
    *(uint8_t*)0x7fff001fed49 = 0x82;
    *(uint64_t*)0x7fff001fed48 = v9455;

    // 0x141b08625: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8795;

    // 0x141b0862f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t925;
    *(uint8_t*)0x7fff001fedae = t926;
    *(uint8_t*)0x7fff001fedad = t927;
    *(uint8_t*)0x7fff001fedac = t928;
    *(uint8_t*)0x7fff001fedab = t929;
    *(uint8_t*)0x7fff001fedaa = t930;
    *(uint8_t*)0x7fff001feda9 = t931;
    *(uint64_t*)0x7fff001feda8 = v9550;

    // 0x141b0863a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t932;
    *(uint8_t*)0x7fff001fed96 = t933;
    *(uint8_t*)0x7fff001fed95 = t934;
    *(uint8_t*)0x7fff001fed94 = t935;
    *(uint8_t*)0x7fff001fed93 = t936;
    *(uint8_t*)0x7fff001fed92 = t937;
    *(uint8_t*)0x7fff001fed91 = t938;
    *(uint64_t*)0x7fff001fed90 = v9563;

    // 0x141b08648: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t939;
    *(uint8_t*)0x7fff001fed66 = t940;
    *(uint8_t*)0x7fff001fed65 = t941;
    *(uint8_t*)0x7fff001fed64 = t942;
    *(uint8_t*)0x7fff001fed63 = t943;
    *(uint8_t*)0x7fff001fed62 = t944;
    *(uint8_t*)0x7fff001fed61 = t945;
    *(uint64_t*)0x7fff001fed60 = v9576;

    // 0x141b08656: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t946;
    *(uint8_t*)0x7fff001fed56 = t947;
    *(uint8_t*)0x7fff001fed55 = t948;
    *(uint8_t*)0x7fff001fed54 = t949;
    *(uint8_t*)0x7fff001fed53 = t950;
    *(uint8_t*)0x7fff001fed52 = t951;
    *(uint8_t*)0x7fff001fed51 = t952;
    *(uint64_t*)0x7fff001fed50 = v9589;

    // 0x141b08669: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t953;
    *(uint8_t*)0x7fff001ff00e = t954;
    *(uint8_t*)0x7fff001ff00d = t955;
    *(uint8_t*)0x7fff001ff00c = t956;
    *(uint8_t*)0x7fff001ff00b = t957;
    *(uint8_t*)0x7fff001ff00a = t958;
    *(uint8_t*)0x7fff001ff009 = t959;
    *(uint64_t*)0x7fff001ff008 = v9604;

    // 0x141b08681: cmp r12, rax
    *(bytes<0>*)<sym> = 0x59e0e79e118489b5;

    // 0x141b08692: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9651;

    // 0x141b086c7: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0xe4;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0xb5;
    *(uint8_t*)0x7fff001feddb = 0xa4;
    *(uint8_t*)0x7fff001fedda = 0x61;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v9722;

    // 0x141b086f4: mov ecx, edx
    *(bytes<0>*)<sym> = t960;

    // 0x141b0870a: movzx ecx, cl
    *(bytes<0>*)<sym> = t961;
    *(bytes<0>*)<sym> = t962;

    // 0x141b0870d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t963;
    *(uint8_t*)0x7fff001fee2e = t964;
    *(uint8_t*)0x7fff001fee2d = t965;
    *(uint8_t*)0x7fff001fee2c = t966;
    *(uint8_t*)0x7fff001fee2b = t967;
    *(uint8_t*)0x7fff001fee2a = t968;
    *(uint8_t*)0x7fff001fee29 = t969;
    *(uint64_t*)0x7fff001fee28 = v9802;

    // 0x141b08725: movzx ecx, cl
    *(bytes<0>*)<sym> = t970;
    *(bytes<0>*)<sym> = t971;

    // 0x141b0872c: and r12d, ecx
    *(bytes<0>*)<sym> = t972;

    // 0x141b0875f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t973;
    *(uint8_t*)0x7fff001fedee = t974;
    *(uint8_t*)0x7fff001feded = t975;
    *(uint8_t*)0x7fff001fedec = t976;
    *(uint8_t*)0x7fff001fedeb = t977;
    *(uint8_t*)0x7fff001fedea = t978;
    *(uint8_t*)0x7fff001fede9 = t979;
    *(uint64_t*)0x7fff001fede8 = v9900;

    // 0x141b087ac: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t980;
    *(uint8_t*)0x7fff001fede6 = t981;
    *(uint8_t*)0x7fff001fede5 = t982;
    *(uint8_t*)0x7fff001fede4 = t983;
    *(uint8_t*)0x7fff001fede3 = t984;
    *(uint8_t*)0x7fff001fede2 = t985;
    *(uint8_t*)0x7fff001fede1 = t986;
    *(uint64_t*)0x7fff001fede0 = v9997;

    // 0x141b0886f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t987;
    *(uint8_t*)0x7fff001fedf6 = t988;
    *(uint8_t*)0x7fff001fedf5 = t989;
    *(uint8_t*)0x7fff001fedf4 = t990;
    *(uint8_t*)0x7fff001fedf3 = t991;
    *(uint8_t*)0x7fff001fedf2 = t992;
    *(uint8_t*)0x7fff001fedf1 = t993;
    *(uint64_t*)0x7fff001fedf0 = v10245;

    // 0x141b088b4: movzx edx, dl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x141b088bb: and edx, r13d
    *(bytes<0>*)<sym> = t996;

    // 0x141b088be: or edx, r11d
    *(bytes<0>*)<sym> = t997;

    // 0x141b088c1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t998;
    *(uint8_t*)0x7fff001fee0e = t999;
    *(uint8_t*)0x7fff001fee0d = t1000;
    *(uint8_t*)0x7fff001fee0c = t1001;
    *(uint8_t*)0x7fff001fee0b = t1002;
    *(uint8_t*)0x7fff001fee0a = t1003;
    *(uint8_t*)0x7fff001fee09 = t1004;
    *(uint64_t*)0x7fff001fee08 = v10343;

    // 0x141b088d6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t1005;
    *(uint8_t*)0x7fff001fee1e = t1006;
    *(uint8_t*)0x7fff001fee1d = t1007;
    *(uint8_t*)0x7fff001fee1c = t1008;
    *(uint8_t*)0x7fff001fee1b = t1009;
    *(uint8_t*)0x7fff001fee1a = t1010;
    *(uint8_t*)0x7fff001fee19 = t1011;
    *(uint64_t*)0x7fff001fee18 = v10381;

    // 0x141b08913: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t1012;
    *(uint8_t*)0x7fff001fee46 = t1013;
    *(uint8_t*)0x7fff001fee45 = t1014;
    *(uint8_t*)0x7fff001fee44 = t1015;
    *(uint8_t*)0x7fff001fee43 = t1016;
    *(uint8_t*)0x7fff001fee42 = t1017;
    *(uint8_t*)0x7fff001fee41 = t1018;
    *(uint64_t*)0x7fff001fee40 = v10253;

    // 0x141b08916: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t1019;
    *(uint8_t*)0x7fff001fee4e = t1020;
    *(uint8_t*)0x7fff001fee4d = t1021;
    *(uint8_t*)0x7fff001fee4c = t1022;
    *(uint8_t*)0x7fff001fee4b = t1023;
    *(uint8_t*)0x7fff001fee4a = t1024;
    *(uint8_t*)0x7fff001fee49 = t1025;
    *(uint64_t*)0x7fff001fee48 = v10411;

    // 0x141b08921: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t1026;
    *(uint8_t*)0x7fff001fee96 = t1027;
    *(uint8_t*)0x7fff001fee95 = t1028;
    *(uint8_t*)0x7fff001fee94 = t1029;
    *(uint8_t*)0x7fff001fee93 = t1030;
    *(uint8_t*)0x7fff001fee92 = t1031;
    *(uint8_t*)0x7fff001fee91 = t1032;
    *(uint64_t*)0x7fff001fee90 = v10479;

    // 0x141b08948: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t1033;
    *(uint8_t*)0x7fff001fee16 = t1034;
    *(uint8_t*)0x7fff001fee15 = t1035;
    *(uint8_t*)0x7fff001fee14 = t1036;
    *(uint8_t*)0x7fff001fee13 = t1037;
    *(uint8_t*)0x7fff001fee12 = t1038;
    *(uint8_t*)0x7fff001fee11 = t1039;
    *(uint64_t*)0x7fff001fee10 = v10509;

    // 0x141b08954: movzx edx, dl
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x141b08957: or edx, r12d
    *(bytes<0>*)<sym> = t1042;

    // 0x141b0895a: movzx ecx, cl
    *(bytes<0>*)<sym> = t1043;
    *(bytes<0>*)<sym> = t1044;

    // 0x141b0895d: and ecx, edx
    *(bytes<0>*)<sym> = t1045;

    // 0x141b0896c: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1046;
    *(uint8_t*)0x7fff001fef36 = t1047;
    *(uint8_t*)0x7fff001fef35 = t1048;
    *(uint8_t*)0x7fff001fef34 = t1049;
    *(uint8_t*)0x7fff001fef33 = t1050;
    *(uint8_t*)0x7fff001fef32 = t1051;
    *(uint8_t*)0x7fff001fef31 = t1052;
    *(uint64_t*)0x7fff001fef30 = v10578;

    // 0x141b089c9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0x79;
    *(uint8_t*)0x7fff001fee05 = 0x74;
    *(uint8_t*)0x7fff001fee04 = 0x74;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0x7a;
    *(uint8_t*)0x7fff001fee01 = 0xb8;
    *(uint64_t*)0x7fff001fee00 = v10657;

    // 0x141b089e5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1053;
    *(uint8_t*)0x7fff001fee26 = t1054;
    *(uint8_t*)0x7fff001fee25 = t1055;
    *(uint8_t*)0x7fff001fee24 = t1056;
    *(uint8_t*)0x7fff001fee23 = t1057;
    *(uint8_t*)0x7fff001fee22 = t1058;
    *(uint8_t*)0x7fff001fee21 = t1059;
    *(uint64_t*)0x7fff001fee20 = v10686;

    // 0x141b089fd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1060;
    *(uint8_t*)0x7fff001fedd6 = t1061;
    *(uint8_t*)0x7fff001fedd5 = t1062;
    *(uint8_t*)0x7fff001fedd4 = t1063;
    *(uint8_t*)0x7fff001fedd3 = t1064;
    *(uint8_t*)0x7fff001fedd2 = t1065;
    *(uint8_t*)0x7fff001fedd1 = t1066;
    *(uint64_t*)0x7fff001fedd0 = v10719;

    // 0x141b08a36: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t1067;
    *(uint8_t*)0x7fff001fedce = t1068;
    *(uint8_t*)0x7fff001fedcd = t1069;
    *(uint8_t*)0x7fff001fedcc = t1070;
    *(uint8_t*)0x7fff001fedcb = t1071;
    *(uint8_t*)0x7fff001fedca = t1072;
    *(uint8_t*)0x7fff001fedc9 = t1073;
    *(uint64_t*)0x7fff001fedc8 = v9844;

    // 0x141b08a54: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t1074;
    *(uint8_t*)0x7fff001fef46 = t1075;
    *(uint8_t*)0x7fff001fef45 = t1076;
    *(uint8_t*)0x7fff001fef44 = t1077;
    *(uint8_t*)0x7fff001fef43 = t1078;
    *(uint8_t*)0x7fff001fef42 = t1079;
    *(uint8_t*)0x7fff001fef41 = t1080;
    *(uint64_t*)0x7fff001fef40 = v10835;

    // 0x141b08aaa: mov qword ptr [rbx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t1081;
    *(uint8_t*)0x7fff001fef66 = t1082;
    *(uint8_t*)0x7fff001fef65 = t1083;
    *(uint8_t*)0x7fff001fef64 = t1084;
    *(uint8_t*)0x7fff001fef63 = t1085;
    *(uint8_t*)0x7fff001fef62 = t1086;
    *(uint8_t*)0x7fff001fef61 = t1087;
    *(uint64_t*)0x7fff001fef60 = v10911;

    // 0x141b08aed: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1088;
    *(uint8_t*)0x7fff001fef96 = t1089;
    *(uint8_t*)0x7fff001fef95 = t1090;
    *(uint8_t*)0x7fff001fef94 = t1091;
    *(uint8_t*)0x7fff001fef93 = t1092;
    *(uint8_t*)0x7fff001fef92 = t1093;
    *(uint8_t*)0x7fff001fef91 = t1094;
    *(uint64_t*)0x7fff001fef90 = v10972;

    // 0x141b08b12: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1095;
    *(uint8_t*)0x7fff001fefb6 = t1096;
    *(uint8_t*)0x7fff001fefb5 = t1097;
    *(uint8_t*)0x7fff001fefb4 = t1098;
    *(uint8_t*)0x7fff001fefb3 = t1099;
    *(uint8_t*)0x7fff001fefb2 = t1100;
    *(uint8_t*)0x7fff001fefb1 = t1101;
    *(uint64_t*)0x7fff001fefb0 = v11033;

    // 0x141b08baa: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1102;
    *(uint8_t*)0x7fff001fefde = t1103;
    *(uint8_t*)0x7fff001fefdd = t1104;
    *(uint8_t*)0x7fff001fefdc = t1105;
    *(uint8_t*)0x7fff001fefdb = t1106;
    *(uint8_t*)0x7fff001fefda = t1107;
    *(uint8_t*)0x7fff001fefd9 = t1108;
    *(uint64_t*)0x7fff001fefd8 = v11226;

    // 0x141b08bed: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1109;
    *(uint8_t*)0x7fff001fefe6 = t1110;
    *(uint8_t*)0x7fff001fefe5 = t1111;
    *(uint8_t*)0x7fff001fefe4 = t1112;
    *(uint8_t*)0x7fff001fefe3 = t1113;
    *(uint8_t*)0x7fff001fefe2 = t1114;
    *(uint8_t*)0x7fff001fefe1 = t1115;
    *(uint64_t*)0x7fff001fefe0 = v11301;

    // 0x14041348c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x140413491;

    // 0x140413499: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x14041349d;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t1116;
    *(uint8_t*)0x7fff001feff6 = t1117;
    *(uint8_t*)0x7fff001feff5 = t1118;
    *(uint8_t*)0x7fff001feff4 = t1119;
    *(uint8_t*)0x7fff001feff3 = t1120;
    *(uint8_t*)0x7fff001feff2 = t1121;
    *(uint8_t*)0x7fff001feff1 = t1122;
    *(uint64_t*)0x7fff001feff0 = v11472;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t1123;
    *(uint8_t*)0x7fff001fefee = t1124;
    *(uint8_t*)0x7fff001fefed = t1125;
    *(uint8_t*)0x7fff001fefec = t1126;
    *(uint8_t*)0x7fff001fefeb = t1127;
    *(uint8_t*)0x7fff001fefea = t1128;
    *(uint8_t*)0x7fff001fefe9 = t1129;
    *(uint64_t*)0x7fff001fefe8 = v11448;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1130;
    *(uint8_t*)0x7fff001fefe6 = t1131;
    *(uint8_t*)0x7fff001fefe5 = t1132;
    *(uint8_t*)0x7fff001fefe4 = t1133;
    *(uint8_t*)0x7fff001fefe3 = t1134;
    *(uint8_t*)0x7fff001fefe2 = t1135;
    *(uint8_t*)0x7fff001fefe1 = t1136;
    *(uint64_t*)0x7fff001fefe0 = v11456;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1137;
    *(uint8_t*)0x7fff001fefde = t1138;
    *(uint8_t*)0x7fff001fefdd = t1139;
    *(uint8_t*)0x7fff001fefdc = t1140;
    *(uint8_t*)0x7fff001fefdb = t1141;
    *(uint8_t*)0x7fff001fefda = t1142;
    *(uint8_t*)0x7fff001fefd9 = t1143;
    *(uint64_t*)0x7fff001fefd8 = v11488;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1144;
    *(uint8_t*)0x7fff001fefd6 = t1145;
    *(uint8_t*)0x7fff001fefd5 = t1146;
    *(uint8_t*)0x7fff001fefd4 = t1147;
    *(uint8_t*)0x7fff001fefd3 = t1148;
    *(uint8_t*)0x7fff001fefd2 = t1149;
    *(uint8_t*)0x7fff001fefd1 = t1150;
    *(uint64_t*)0x7fff001fefd0 = v11486;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v11492;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v11694;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t1151;
    *(uint8_t*)0xbd3692db420d234d = t1152;
    *(uint8_t*)0xbd3692db420d234c = t1153;
    *(uint8_t*)0xbd3692db420d234b = t1154;
    *(uint8_t*)0xbd3692db420d234a = t1155;
    *(uint8_t*)0xbd3692db420d2349 = t1156;
    *(uint8_t*)0xbd3692db420d2348 = t1157;
    *(uint64_t*)0xbd3692db420d2347 = t1158;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1159;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1160;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1161;
    *(uint8_t*)0x7fff001fefa6 = t1162;
    *(uint8_t*)0x7fff001fefa5 = t1163;
    *(uint8_t*)0x7fff001fefa4 = t1164;
    *(uint8_t*)0x7fff001fefa3 = t1165;
    *(uint8_t*)0x7fff001fefa2 = t1166;
    *(uint8_t*)0x7fff001fefa1 = t1167;
    *(uint64_t*)0x7fff001fefa0 = v11783;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v11835;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1168;
    *(uint8_t*)0x7fff001fef8e = t1169;
    *(uint8_t*)0x7fff001fef8d = t1170;
    *(uint8_t*)0x7fff001fef8c = t1171;
    *(uint8_t*)0x7fff001fef8b = t1172;
    *(uint8_t*)0x7fff001fef8a = t1173;
    *(uint8_t*)0x7fff001fef89 = t1174;
    *(uint64_t*)0x7fff001fef88 = v11802;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11837;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1175;
    *(uint8_t*)0x7fff001fef7e = t1176;
    *(uint8_t*)0x7fff001fef7d = t1177;
    *(uint8_t*)0x7fff001fef7c = t1178;
    *(uint8_t*)0x7fff001fef7b = t1179;
    *(uint8_t*)0x7fff001fef7a = t1180;
    *(uint8_t*)0x7fff001fef79 = t1181;
    *(uint64_t*)0x7fff001fef78 = v11810;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1182;
    *(uint8_t*)0x7fff001fef76 = t1183;
    *(uint8_t*)0x7fff001fef75 = t1184;
    *(uint8_t*)0x7fff001fef74 = t1185;
    *(uint8_t*)0x7fff001fef73 = t1186;
    *(uint8_t*)0x7fff001fef72 = t1187;
    *(uint8_t*)0x7fff001fef71 = t1188;
    *(uint64_t*)0x7fff001fef70 = v11831;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11785;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
