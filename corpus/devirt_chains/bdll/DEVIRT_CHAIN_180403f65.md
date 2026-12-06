# Devirtualized pseudocode — chain bdll_180403f65

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403f65` |
| seed | `0x72815f02ea0413db` |
| insns_emulated | `4000` |
| expected_insns | `1906` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68162d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1828 |
| raw mem_writes | 5850 |
| stmts after lifting | 3836 |
| constant-only writes before fold | 1987 |
| constant-only writes after fold  | 1987 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1409 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db68162f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3338)
    t2 = zext<?>(v3343)
    t3 = (v3351 >> 0x1b)
    t4 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3377)
    t6 = (v3380 << 0x1b)
    t7 = (v3344 | v3382)
    t8 = (v3396 >> 0x36)
    t9 = concat(0x0, ((v3417 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3421)
   t11 = zext<?>(v3537)
   t12 = (v3538 << 0x36)
   t13 = (v3389 & v3604)
   t14 = (v3606 | v3546)
   t15 = (v3787 - v3613)
   t16 = (v3613 - v3250)
   t17 = (v3916 + v3797)
   t18 = zext<?>(v3930)
   t19 = zext<?>(v3941)
   t20 = concat(0x0, ((v3958 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3966)
   t22 = (v3975 << 0x1b)
   t23 = (v3942 | v3977)
   t24 = concat(0x0, ((v4003 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4007)
   t26 = zext<?>(v4015)
   t27 = (v4016 << 0x36)
   t28 = (v3984 & v4031)
   t29 = (v4033 | v4024)
   t30 = (v2864 - v4040)
   t31 = (v4040 - v4059)
   t32 = (v4069 + v4061)
   t33 = (v5694 * v3481)
   t34 = (v5700 >> 0x35)
   t35 = (v5709 >> 0x20)
   t36 = zext<?>(v5731)
   t37 = zext<?>(v5736)
   t38 = concat(extract<63:16>(v5702), (extract<15:0>(v5702) + zext<?>(v5746)))
   t39 = zext<?>(v5760)
   t40 = zext<?>(v5768)
   t41 = zext<?>(v5776)
   t42 = (v5696 >> 0x3f)
   t43 = zext<?>(v5791)
   t44 = concat(extract<63:8>(v5792), (extract<7:0>(v5784) ^ extract<7:0>(v5776)))
   t45 = (v5803 ^ v5801)
   t46 = (v5807 * v5801)
   t47 = (v5818 >> 0x3c)
   t48 = (v5827 >> 0x20)
   t49 = (v5829 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
   t50 = concat(extract<63:8>(v5792), ((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)))
   t51 = concat(extract<63:8>(v5792), (((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776)))
   t52 = (v5836 ^ v5814)
   t53 = (v5857 * v5801)
   t54 = (v5870 ^ v5868)
   t55 = (v5872 * v5868)
   t56 = (v5883 >> 0x3c)
   t57 = (v5892 >> 0x20)
   t58 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
   t59 = (v5901 ^ v5879)
   t60 = (v5908 * v5868)
   t61 = (v5864 ^ v5915)
   t62 = (v5928 ^ v5926)
   t63 = (v5941 * v5926)
   t64 = (v5952 >> 0x3c)
   t65 = (v5961 >> 0x20)
   t66 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t67 = (v5977 ^ v5919)
   t68 = (v5970 ^ v5948)
   t69 = (v5986 * v5926)
   t70 = (v5993 ^ v5915)
   t71 = (v6004 ^ v5997)
   t72 = (v6006 | v5979)
   t73 = (v5805 ^ v6020)
   t74 = (v6022 * v6020)
   t75 = (v6033 >> 0x3c)
   t76 = (v6042 >> 0x20)
   t77 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
   t78 = (v6051 ^ v6029)
   t79 = (v6058 * v6020)
   t80 = (v6065 ^ v5915)
   t81 = (v6076 ^ v6069)
   t82 = (v6078 | v6013)
   t83 = concat(extract<63:8>(v5792), ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))
   t84 = concat(extract<63:8>(v5915), ((v6090 == 0) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v5915), (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776)))))
   t86 = zext<?>(v6141)
   t87 = concat(extract<63:8>(v6142), (extract<7:0>(v5784) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))))
   t88 = concat(extract<63:8>(v6142), ((extract<7:0>(v5784) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))) & extract<7:0>(v5784)))
   t89 = concat(extract<63:8>(v6142), (((extract<7:0>(v5784) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))) & extract<7:0>(v5784)) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))))
   t90 = zext<?>(v6197)
   t91 = zext<?>(v6200)
   t92 = (v6239 * v6201)
   t93 = -(v6247)
   t94 = (v6283 + v6275)
   t95 = (v6275 - v6293)
   t96 = (v6305 + v6297)
   t97 = (v6307 + v6176)
   t98 = (v6416 - v6247)
   t99 = (v6418 - v6293)
  t100 = (v6426 - v6412)
  t101 = (v6442 + v6434)
  t102 = (v6839 - v6247)
  t103 = (v6847 - v6293)
  t104 = (v6855 - v6412)
  t105 = (v6879 + v6871)
  t106 = (v6889 + v6247)
  t107 = (v6897 + v6293)
  t108 = (v6905 + v6412)
  t109 = (v6929 + v6921)
  t110 = (v6931 + v6952)
  t111 = (v6975 * v6977)
  t112 = (v6996 * v6977)
  t113 = (v7004 | v7006)
  t114 = (v7002 + v7006)
  t115 = (v7015 - v7008)
  t116 = zext<?>(v7029)
  t117 = (v7030 + v7019)
  t118 = zext<?>(v7034)
  t119 = (v7032 - v7035)
  t120 = (v7077 + v6983)
  t121 = (v7102 & v7100)
  t122 = (v7017 & v7100)
  t123 = (v7027 & v7100)
  t124 = (v7042 & v7100)
  t125 = (v7002 >> 0x22)
  t126 = (v7139 >> 0x22)
  t127 = zext<?>(v7148)
  t128 = zext<?>(v7151)
  t129 = concat(0x0, (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0))
  t131 = (v7044 & v7100)
  t132 = zext<?>(v7208)
  t133 = zext<?>(v7217)
  t134 = zext<?>(v7234)
  t135 = zext<?>(v7259)
  t136 = (v7260 << 0x22)
  t137 = (v7268 | v7193)
  t138 = (v7291 + 0x1)
  t139 = (v7300 << 0x20)
  t140 = zext<?>(v7309)
  t141 = (v7302 | v7310)
  t142 = zext<?>(v7319)
  t143 = (v7312 & v7100)
  t144 = zext<?>(v7342)
  t145 = (v7343 << 0x22)
  t146 = (v7351 | v7327)
  t147 = (v7358 - v7275)
  t148 = (v7373 + v7275)
  t149 = (v7385 - v7377)
  t150 = (v7395 * v7397)
  t151 = -(v7377)
  t152 = (v7377 + v7399)
  t153 = (v7405 - v7399)
  t154 = (v7387 - v7399)
  t155 = (v7413 + v7437)
  t156 = (v7429 - v7437)
  t157 = (v7477 + v7441)
  t158 = (v7500 * v7502)
  t159 = (v7508 * v7502)
  t160 = (v7514 * v7504)
  t161 = (v7520 * v7504)
  t162 = (v7522 + v7510)
  t163 = (v7516 + v7006)
  t164 = (v7542 + v7534)
  t165 = concat(extract<63:8>(v7534), 0x0)
  t166 = (v7667 - v7661)
  t167 = (v7070 | v7397)
  t168 = (v7675 * v7683)
  t169 = (v7690 + v7661)
  t170 = (v7710 >> 0x11)
  t171 = (v7719 & v7712)
  t172 = zext<?>(v7730)
  t173 = (v7721 | v7731)
  t174 = (v7738 + v7747)
  t175 = (v7749 & v7751)
  t176 = (v7747 + v7738)
  t177 = (v7760 + 0x10)
  t178 = (v7762 & v7751)
  t179 = (v7747 >> 0x22)
  t180 = concat(0x0, (((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7809)
  t182 = (v7006 >> 0x33)
  t183 = zext<?>(v7907)
  t184 = zext<?>(v7916)
  t185 = (v7917 << 0x22)
  t186 = (v7932 + v7925)
  t187 = (v7952 - v7948)
  t188 = (v7954 * v7683)
  t189 = (v7962 + v7968)
  t190 = (v8024 * v7397)
  t191 = (v8046 * v7397)
  t192 = (v8178 - v8032)
  t193 = (v8194 + v8186)
  t194 = (v8208 - v8204)
  t195 = (v8218 + v8210)
  t196 = (v8220 + v6169)
  t197 = (v8186 + v6366)
  t198 = (v8236 - v8204)
  t199 = (v8250 - v8246)
  t200 = (v8266 + v8258)
  t201 = (v8204 + v8032)
  t202 = (v8284 + v8276)
  t203 = (v8294 + v8246)
  t204 = (v8324 - v8316)
  t205 = (v8334 + v8316)
  t206 = (v8336 + v8346)
  t207 = -(v8054)
  t208 = (v8530 + v8522)
  t209 = (v8522 - v8540)
  t210 = (v8552 + v8544)
  t211 = (v8544 - v8562)
  t212 = (v8574 + v8566)
  t213 = (v8596 + v8588)
  t214 = (v8610 + v8054)
  t215 = (v8618 + v8540)
  t216 = (v8626 + v8562)
  t217 = (v8642 + v8606)
  t218 = (v8650 + v6956)
  t219 = (v8666 + v8658)
  t220 = (v8992 ^ v8990)
  t221 = (v8996 * v8990)
  t222 = (v9007 >> 0x3c)
  t223 = (v9016 >> 0x20)
  t224 = (v9018 >> (zext<64>(extract<7:0>(v9009)) & 0x3f))
  t225 = (v9025 ^ v9003)
  t226 = (v9040 * v8990)
  t227 = (v9053 ^ v9051)
  t228 = (v9055 * v9051)
  t229 = (v9066 >> 0x3c)
  t230 = (v9075 >> 0x20)
  t231 = (v9077 >> (zext<64>(extract<7:0>(v9068)) & 0x3f))
  t232 = (v9084 ^ v9062)
  t233 = (v9091 * v9051)
  t234 = (v9098 ^ v9047)
  t235 = (v9111 ^ v9102)
  t236 = (v9122 ^ v9120)
  t237 = (v9137 * v9120)
  t238 = (v9148 >> 0x3c)
  t239 = (v9157 >> 0x20)
  t240 = (v9159 >> (zext<64>(extract<7:0>(v9150)) & 0x3f))
  t241 = (v9166 ^ v9144)
  t242 = (v9173 * v9120)
  t243 = (v9180 ^ v9109)
  t244 = (v9202 ^ v9184)
  t245 = (v9204 | v9113)
  t246 = concat(0x0, ((v9223 == 1) ? 0x1 : 0x0))
  t247 = (v9229 ^ v9227)
  t248 = (v9231 * v9227)
  t249 = (v9242 >> 0x3c)
  t250 = (v9251 >> 0x20)
  t251 = (v9253 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
  t252 = (v9260 ^ v9238)
  t253 = (v9267 * v9227)
  t254 = (v9274 ^ v9109)
  t255 = concat(0x0, ((v9293 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v9299)
  t257 = (v9692 ^ v9690)
  t258 = (v9694 * v9690)
  t259 = (v9705 >> 0x3c)
  t260 = (v9714 >> 0x20)
  t261 = (v9716 >> (zext<64>(extract<7:0>(v9707)) & 0x3f))
  t262 = (v9723 ^ v9701)
  t263 = (v9730 * v9690)
  t264 = (v9743 ^ v9741)
  t265 = (v9745 * v9741)
  t266 = (v9756 >> 0x3c)
  t267 = (v9765 >> 0x20)
  t268 = (v9767 >> (zext<64>(extract<7:0>(v9758)) & 0x3f))
  t269 = (v9774 ^ v9752)
  t270 = (v9781 * v9741)
  t271 = (v9737 ^ v9788)
  t272 = (v9799 ^ v9792)
  t273 = (v9821 ^ v9819)
  t274 = (v9823 * v9819)
  t275 = (v9834 >> 0x3c)
  t276 = (v9843 >> 0x20)
  t277 = (v9845 >> (zext<64>(extract<7:0>(v9836)) & 0x3f))
  t278 = (v9852 ^ v9830)
  t279 = (v9859 * v9819)
  t280 = (v9866 ^ v9788)
  t281 = (v9879 ^ v9877)
  t282 = (v9881 * v9877)
  t283 = (v9892 >> 0x3c)
  t284 = (v9914 >> 0x20)
  t285 = (v9916 >> (zext<64>(extract<7:0>(v9894)) & 0x3f))
  t286 = (v9930 ^ v9870)
  t287 = (v9923 ^ v9888)
  t288 = (v9950 * v9877)
  t289 = (v9957 ^ v9788)
  t290 = (v9968 ^ v9961)
  t291 = (v9932 | v9801)
  t292 = (v9997 | v9970)
  t293 = concat(0x0, ((v10009 == 1) ? 0x1 : 0x0))
  t294 = (v10528 * v10530)
  t295 = (v10532 + v2234)
  t296 = (v10748 ^ v10746)
  t297 = (v10750 * v10746)
  t298 = (v10761 >> 0x3c)
  t299 = (v10770 >> 0x20)
  t300 = (v10772 >> (zext<64>(extract<7:0>(v10763)) & 0x3f))
  t301 = (v10779 ^ v10757)
  t302 = (v10799 * v10746)
  t303 = (v10806 ^ v9109)
  t304 = (v10828 + v10810)
  t305 = (v10830 * v10530)
  t306 = (v10849 - v10838)
  t307 = (v10971 - v10963)
  t308 = (v10981 + v10973)
  t309 = (v9688 ^ v11003)
  t310 = (v11005 * v11003)
  t311 = (v11016 >> 0x3c)
  t312 = (v11025 >> 0x20)
  t313 = (v11027 >> (zext<64>(extract<7:0>(v11018)) & 0x3f))
  t314 = (v11034 ^ v11012)
  t315 = (v11041 * v11003)
  t316 = (v11048 ^ v9788)
  t317 = (v11059 - v10995)
  t318 = (v11052 - v10995)
  t319 = (v11129 + v11081)
  t320 = (v11150 - v10995)
  t321 = (v11206 - v11174)
  t322 = (v11230 + v11222)
  t323 = (v11174 + v10555)
  t324 = (v11256 + v11248)
  t325 = (v11318 * v11320)
  t326 = (v11310 + v11320)
  t327 = (v11332 * v11326)
  t328 = (v11322 + v11310)
  t329 = (v11343 - v11339)
  t330 = (v11326 - v11339)
  t331 = (v11339 + v11385)
  t332 = (v11428 | v9801)
  t333 = (v11430 | v9932)
  t334 = concat(extract<63:8>(v11420), ((v11476 == 0) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v11420), (((v11476 == 0) ? 0x1 : 0x0) | 0x1))
  t336 = concat(extract<63:8>(v11420), ((((v11476 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5))
  t337 = zext<?>(v11528)
  t338 = (v11634 * v11330)
  t339 = (v11656 + v11658)
  t340 = (v11672 + v11636)
  t341 = (v11702 + v11658)
  t342 = (v11723 - v11704)
  t343 = (v11745 + v11737)
  t344 = (v11786 - v11790)
  t345 = (v11837 + v11790)
  t346 = (v11849 * v11841)
  t347 = (v11788 - v11591)
  t348 = (v11779 * v11855)
  t349 = (v11851 - v11591)
  t350 = (v11867 - v11863)
  t351 = (v11887 - v11863)
  t352 = (v11863 + v11591)
  t353 = (v11970 - v11972)
  t354 = (v11982 * v11974)
  t355 = (v11984 + v11972)
  t356 = -(v12099)
  t357 = (v12109 + v12099)
  t358 = (v12125 * v12117)
  t359 = (v12220 + v12232)
  t360 = (v12261 + v12253)
  t361 = (v12285 + v12277)
  t362 = (v12323 + v12315)
  t363 = (v12384 - v12386)
  t364 = (v12406 + v12404)
  t365 = (v12424 + v12416)
  t366 = (v12494 + v12234)
  t367 = (v12537 + v12529)
  t368 = (v12559 + v12551)
  t369 = (v12581 + v12573)
  t370 = (v12603 + v12595)
  t371 = (v12665 + v12657)
  t372 = (v12667 + v11272)
  t373 = (v12903 * v12901)
  t374 = (v12909 >> 0x20)
  t375 = (v12918 >> 0x3c)
  t376 = (v12911 >> (zext<64>(extract<7:0>(v12920)) & 0x3f))
  t377 = (v12905 ^ v12927)
  t378 = (v12965 * v12901)
  t379 = (v12972 ^ v12739)
  t380 = (v13027 * v12976)
  t381 = (v13033 ^ v13029)
  t382 = zext<?>(v13055)
  t383 = (v13065 * v12976)
  t384 = (v13071 ^ v13067)
  t385 = (((~(v13120) & ~(v13124)) == 1) ? v13073 : v13116)
  t386 = (v13128 * v12976)
  t387 = (v13134 ^ v12739)
  t388 = (v13147 ^ v13130)
  t389 = (v13161 * v12976)
  t390 = (v13167 - v13163)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2048)
  t413 = extract<55:48>(v2048)
  t414 = extract<47:40>(v2048)
  t415 = extract<39:32>(v2048)
  t416 = extract<31:24>(v2048)
  t417 = extract<23:16>(v2048)
  t418 = extract<15:8>(v2048)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2054)
  t434 = extract<55:48>(v2054)
  t435 = extract<47:40>(v2054)
  t436 = extract<39:32>(v2054)
  t437 = extract<31:24>(v2054)
  t438 = extract<23:16>(v2054)
  t439 = extract<15:8>(v2054)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2247)
  t448 = extract<55:48>(v2247)
  t449 = extract<47:40>(v2247)
  t450 = extract<39:32>(v2247)
  t451 = extract<31:24>(v2247)
  t452 = extract<23:16>(v2247)
  t453 = extract<15:8>(v2247)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2053)
  t462 = extract<55:48>(v2053)
  t463 = extract<47:40>(v2053)
  t464 = extract<39:32>(v2053)
  t465 = extract<31:24>(v2053)
  t466 = extract<23:16>(v2053)
  t467 = extract<15:8>(v2053)
  t468 = extract<63:56>(v2057)
  t469 = extract<55:48>(v2057)
  t470 = extract<47:40>(v2057)
  t471 = extract<39:32>(v2057)
  t472 = extract<31:24>(v2057)
  t473 = extract<23:16>(v2057)
  t474 = extract<15:8>(v2057)
  t475 = extract<63:56>(v3315)
  t476 = extract<55:48>(v3315)
  t477 = extract<47:40>(v3315)
  t478 = extract<39:32>(v3315)
  t479 = extract<31:24>(v3315)
  t480 = extract<23:16>(v3315)
  t481 = extract<15:8>(v3315)
  t482 = extract<31:0>((v3334 + v3336))
  t483 = (v3338 & 0x7ffffff)
  t484 = (v3343 - 0xa8)
  t485 = extract<31:0>((v3375 + v3353))
  t486 = (v3377 & 0x7ffffff)
  t487 = (extract<31:0>(v3419) & extract<31:0>(v3375))
  t488 = extract<63:56>(v3442)
  t489 = extract<55:48>(v3442)
  t490 = extract<47:40>(v3442)
  t491 = extract<39:32>(v3442)
  t492 = extract<31:24>(v3442)
  t493 = extract<23:16>(v3442)
  t494 = extract<15:8>(v3442)
  t495 = extract<63:56>(v3468)
  t496 = extract<55:48>(v3468)
  t497 = extract<47:40>(v3468)
  t498 = extract<39:32>(v3468)
  t499 = extract<31:24>(v3468)
  t500 = extract<23:16>(v3468)
  t501 = extract<15:8>(v3468)
  t502 = extract<63:56>(v3481)
  t503 = extract<55:48>(v3481)
  t504 = extract<47:40>(v3481)
  t505 = extract<39:32>(v3481)
  t506 = extract<31:24>(v3481)
  t507 = extract<23:16>(v3481)
  t508 = extract<15:8>(v3481)
  t509 = extract<63:56>(v3496)
  t510 = extract<55:48>(v3496)
  t511 = extract<47:40>(v3496)
  t512 = extract<39:32>(v3496)
  t513 = extract<31:24>(v3496)
  t514 = extract<23:16>(v3496)
  t515 = extract<15:8>(v3496)
  t516 = extract<63:56>(v3509)
  t517 = extract<55:48>(v3509)
  t518 = extract<47:40>(v3509)
  t519 = extract<39:32>(v3509)
  t520 = extract<31:24>(v3509)
  t521 = extract<23:16>(v3509)
  t522 = extract<15:8>(v3509)
  t523 = extract<63:56>(v3522)
  t524 = extract<55:48>(v3522)
  t525 = extract<47:40>(v3522)
  t526 = extract<39:32>(v3522)
  t527 = extract<31:24>(v3522)
  t528 = extract<23:16>(v3522)
  t529 = extract<15:8>(v3522)
  t530 = (v3421 + extract<31:0>(v3398))
  t531 = extract<31:0>((v3334 + v3928))
  t532 = (v3930 & 0x7ffffff)
  t533 = (v3941 - 0xb0)
  t534 = (extract<31:0>(v3353) + extract<31:0>(v3964))
  t535 = (v3966 & 0x7ffffff)
  t536 = (extract<31:0>(v4005) & extract<31:0>(v3964))
  t537 = (v4007 + extract<31:0>(v3398))
  t538 = extract<63:56>(v5696)
  t539 = extract<55:48>(v5696)
  t540 = extract<47:40>(v5696)
  t541 = extract<39:32>(v5696)
  t542 = extract<31:24>(v5696)
  t543 = extract<23:16>(v5696)
  t544 = extract<15:8>(v5696)
  t545 = extract<31:0>((v5722 + v5729))
  t546 = (v5731 & 0x1fffff)
  t547 = (v5736 - 0x1ffff9)
  t548 = (extract<31:0>(v5752) - 0x1)
  t549 = (v5760 >> 0xa)
  t550 = (v5768 & 0x1)
  t551 = extract<31:0>(v5784)
  t552 = extract<63:56>(v5805)
  t553 = extract<55:48>(v5805)
  t554 = extract<47:40>(v5805)
  t555 = extract<39:32>(v5805)
  t556 = extract<31:24>(v5805)
  t557 = extract<23:16>(v5805)
  t558 = extract<15:8>(v5805)
  t559 = (((extract<7:0>(v5784) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776))))) & extract<7:0>(v5784)) ^ (((v6090 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5784) ^ extract<7:0>(v5776)) & extract<7:0>(v5784)) ^ extract<7:0>(v5776)))))
  t560 = zext<?>(v6196)
  t561 = (v6197 & 0x1)
  t562 = extract<63:56>(v6201)
  t563 = extract<55:48>(v6201)
  t564 = extract<47:40>(v6201)
  t565 = extract<39:32>(v6201)
  t566 = extract<31:24>(v6200)
  t567 = extract<23:16>(v6200)
  t568 = extract<15:8>(v6200)
  t569 = extract<63:56>(v6956)
  t570 = extract<55:48>(v6956)
  t571 = extract<47:40>(v6956)
  t572 = extract<39:32>(v6956)
  t573 = extract<31:24>(v6956)
  t574 = extract<23:16>(v6956)
  t575 = extract<15:8>(v6956)
  t576 = extract<63:56>(v6979)
  t577 = extract<55:48>(v6979)
  t578 = extract<47:40>(v6979)
  t579 = extract<39:32>(v6979)
  t580 = extract<31:24>(v6979)
  t581 = extract<23:16>(v6979)
  t582 = extract<15:8>(v6979)
  t583 = extract<31:0>((0x1 + v7006))
  t584 = (extract<31:0>(v7019) & v7029)
  t585 = extract<63:56>(v7081)
  t586 = extract<55:48>(v7081)
  t587 = extract<47:40>(v7081)
  t588 = extract<39:32>(v7081)
  t589 = extract<31:24>(v7081)
  t590 = extract<23:16>(v7081)
  t591 = extract<15:8>(v7081)
  t592 = extract<31:0>(v7132)
  t593 = (v7148 | extract<31:0>(v7141))
  t594 = (v7104 - v7111)
  t595 = (v7118 - v7111)
  t596 = (v7125 - v7193)
  t597 = ((extract<31:0>(v7191) + v7151) + zext<?>(v7202))
  t598 = (extract<31:0>(v7132) + extract<31:0>(v7141))
  t599 = (v7125 - v7118)
  t600 = ((v7217 + extract<31:0>(v7174)) + zext<?>(v7228))
  t601 = (v7234 - v7208)
  t602 = extract<31:0>(v7006)
  t603 = (extract<31:0>(v7293) >> 0x2)
  t604 = (v7327 - v7310)
  t605 = (v7319 + zext<?>(v7336))
  t606 = extract<63:56>(v7481)
  t607 = extract<55:48>(v7481)
  t608 = extract<47:40>(v7481)
  t609 = extract<39:32>(v7481)
  t610 = extract<31:24>(v7481)
  t611 = extract<23:16>(v7481)
  t612 = extract<15:8>(v7481)
  t613 = (extract<31:0>(v7728) << 0xf)
  t614 = (v7738 - v7753)
  t615 = (v7770 - v7753)
  t616 = ((extract<31:0>(v7799) + extract<31:0>(v7777)) + zext<?>(v7803))
  t617 = (v7738 - v7745)
  t618 = extract<63:56>(v7835)
  t619 = extract<55:48>(v7835)
  t620 = extract<47:40>(v7835)
  t621 = extract<39:32>(v7835)
  t622 = extract<31:24>(v7835)
  t623 = extract<23:16>(v7835)
  t624 = extract<15:8>(v7835)
  t625 = extract<63:56>(v7848)
  t626 = extract<55:48>(v7848)
  t627 = extract<47:40>(v7848)
  t628 = extract<39:32>(v7848)
  t629 = extract<31:24>(v7848)
  t630 = extract<23:16>(v7848)
  t631 = extract<15:8>(v7848)
  t632 = extract<63:56>(v7861)
  t633 = extract<55:48>(v7861)
  t634 = extract<47:40>(v7861)
  t635 = extract<39:32>(v7861)
  t636 = extract<31:24>(v7861)
  t637 = extract<23:16>(v7861)
  t638 = extract<15:8>(v7861)
  t639 = extract<63:56>(v7546)
  t640 = extract<55:48>(v7546)
  t641 = extract<47:40>(v7546)
  t642 = extract<39:32>(v7546)
  t643 = extract<31:24>(v7546)
  t644 = extract<23:16>(v7546)
  t645 = extract<15:8>(v7546)
  t646 = extract<63:56>(v7626)
  t647 = extract<55:48>(v7626)
  t648 = extract<47:40>(v7626)
  t649 = extract<39:32>(v7626)
  t650 = extract<31:24>(v7626)
  t651 = extract<23:16>(v7626)
  t652 = extract<15:8>(v7626)
  t653 = extract<63:56>(v7702)
  t654 = extract<55:48>(v7702)
  t655 = extract<47:40>(v7702)
  t656 = extract<39:32>(v7702)
  t657 = extract<31:24>(v7702)
  t658 = extract<23:16>(v7702)
  t659 = extract<15:8>(v7702)
  t660 = (extract<31:0>(v7818) + zext<?>(v7827))
  t661 = (v7907 + v7809)
  t662 = extract<63:56>(v7976)
  t663 = extract<55:48>(v7976)
  t664 = extract<47:40>(v7976)
  t665 = extract<39:32>(v7976)
  t666 = extract<31:24>(v7976)
  t667 = extract<23:16>(v7976)
  t668 = extract<15:8>(v7976)
  t669 = extract<63:56>(v8350)
  t670 = extract<55:48>(v8350)
  t671 = extract<47:40>(v8350)
  t672 = extract<39:32>(v8350)
  t673 = extract<31:24>(v8350)
  t674 = extract<23:16>(v8350)
  t675 = extract<15:8>(v8350)
  t676 = extract<63:56>(v8684)
  t677 = extract<55:48>(v8684)
  t678 = extract<47:40>(v8684)
  t679 = extract<39:32>(v8684)
  t680 = extract<31:24>(v8684)
  t681 = extract<23:16>(v8684)
  t682 = extract<15:8>(v8684)
  t683 = extract<63:56>(v8994)
  t684 = extract<55:48>(v8994)
  t685 = extract<47:40>(v8994)
  t686 = extract<39:32>(v8994)
  t687 = extract<31:24>(v8994)
  t688 = extract<23:16>(v8994)
  t689 = extract<15:8>(v8994)
  t690 = extract<63:56>(v9109)
  t691 = extract<55:48>(v9109)
  t692 = extract<47:40>(v9109)
  t693 = extract<39:32>(v9109)
  t694 = extract<31:24>(v9109)
  t695 = extract<23:16>(v9109)
  t696 = extract<15:8>(v9109)
  t697 = (v9278 - v9285)
  t698 = (extract<31:0>(v9297) & extract<31:0>(v9225))
  t699 = extract<63:56>(v9300)
  t700 = extract<55:48>(v9300)
  t701 = extract<47:40>(v9300)
  t702 = extract<39:32>(v9300)
  t703 = extract<31:24>(v9299)
  t704 = extract<23:16>(v9299)
  t705 = extract<15:8>(v9299)
  t706 = extract<63:56>(v9801)
  t707 = extract<55:48>(v9801)
  t708 = extract<47:40>(v9801)
  t709 = extract<39:32>(v9801)
  t710 = extract<31:24>(v9801)
  t711 = extract<23:16>(v9801)
  t712 = extract<15:8>(v9801)
  t713 = extract<63:56>(v9932)
  t714 = extract<55:48>(v9932)
  t715 = extract<47:40>(v9932)
  t716 = extract<39:32>(v9932)
  t717 = extract<31:24>(v9932)
  t718 = extract<23:16>(v9932)
  t719 = extract<15:8>(v9932)
  t720 = extract<63:56>(v9970)
  t721 = extract<55:48>(v9970)
  t722 = extract<47:40>(v9970)
  t723 = extract<39:32>(v9970)
  t724 = extract<31:24>(v9970)
  t725 = extract<23:16>(v9970)
  t726 = extract<15:8>(v9970)
  t727 = extract<63:56>(v10513)
  t728 = extract<55:48>(v10513)
  t729 = extract<47:40>(v10513)
  t730 = extract<39:32>(v10513)
  t731 = extract<31:24>(v10513)
  t732 = extract<23:16>(v10513)
  t733 = extract<15:8>(v10513)
  t734 = extract<63:56>(v10536)
  t735 = extract<55:48>(v10536)
  t736 = extract<47:40>(v10536)
  t737 = extract<39:32>(v10536)
  t738 = extract<31:24>(v10536)
  t739 = extract<23:16>(v10536)
  t740 = extract<15:8>(v10536)
  t741 = extract<63:56>(v10555)
  t742 = extract<55:48>(v10555)
  t743 = extract<47:40>(v10555)
  t744 = extract<39:32>(v10555)
  t745 = extract<31:24>(v10555)
  t746 = extract<23:16>(v10555)
  t747 = extract<15:8>(v10555)
  t748 = extract<63:56>(v10568)
  t749 = extract<55:48>(v10568)
  t750 = extract<47:40>(v10568)
  t751 = extract<39:32>(v10568)
  t752 = extract<31:24>(v10568)
  t753 = extract<23:16>(v10568)
  t754 = extract<15:8>(v10568)
  t755 = extract<63:56>(v10581)
  t756 = extract<55:48>(v10581)
  t757 = extract<47:40>(v10581)
  t758 = extract<39:32>(v10581)
  t759 = extract<31:24>(v10581)
  t760 = extract<23:16>(v10581)
  t761 = extract<15:8>(v10581)
  t762 = extract<63:56>(v10594)
  t763 = extract<55:48>(v10594)
  t764 = extract<47:40>(v10594)
  t765 = extract<39:32>(v10594)
  t766 = extract<31:24>(v10594)
  t767 = extract<23:16>(v10594)
  t768 = extract<15:8>(v10594)
  t769 = extract<63:56>(v10620)
  t770 = extract<55:48>(v10620)
  t771 = extract<47:40>(v10620)
  t772 = extract<39:32>(v10620)
  t773 = extract<31:24>(v10620)
  t774 = extract<23:16>(v10620)
  t775 = extract<15:8>(v10620)
  t776 = extract<63:56>(v10633)
  t777 = extract<55:48>(v10633)
  t778 = extract<47:40>(v10633)
  t779 = extract<39:32>(v10633)
  t780 = extract<31:24>(v10633)
  t781 = extract<23:16>(v10633)
  t782 = extract<15:8>(v10633)
  t783 = extract<63:56>(v10810)
  t784 = extract<55:48>(v10810)
  t785 = extract<47:40>(v10810)
  t786 = extract<39:32>(v10810)
  t787 = extract<31:24>(v10810)
  t788 = extract<23:16>(v10810)
  t789 = extract<15:8>(v10810)
  t790 = extract<63:56>(v11272)
  t791 = extract<55:48>(v11272)
  t792 = extract<47:40>(v11272)
  t793 = extract<39:32>(v11272)
  t794 = extract<31:24>(v11272)
  t795 = extract<23:16>(v11272)
  t796 = extract<15:8>(v11272)
  t797 = extract<63:56>(v11420)
  t798 = extract<55:48>(v11420)
  t799 = extract<47:40>(v11420)
  t800 = extract<39:32>(v11420)
  t801 = extract<31:24>(v11420)
  t802 = extract<23:16>(v11420)
  t803 = extract<15:8>(v11420)
  t804 = ((((v11476 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5)
  t805 = zext<?>(v11527)
  t806 = extract<63:56>(v11616)
  t807 = extract<55:48>(v11616)
  t808 = extract<47:40>(v11616)
  t809 = extract<39:32>(v11616)
  t810 = extract<63:56>(v11704)
  t811 = extract<55:48>(v11704)
  t812 = extract<47:40>(v11704)
  t813 = extract<39:32>(v11704)
  t814 = extract<31:24>(v11704)
  t815 = extract<23:16>(v11704)
  t816 = extract<15:8>(v11704)
  t817 = extract<63:56>(v11923)
  t818 = extract<55:48>(v11923)
  t819 = extract<47:40>(v11923)
  t820 = extract<39:32>(v11923)
  t821 = extract<31:24>(v11923)
  t822 = extract<23:16>(v11923)
  t823 = extract<15:8>(v11923)
  t824 = extract<63:56>(v11957)
  t825 = extract<55:48>(v11957)
  t826 = extract<47:40>(v11957)
  t827 = extract<39:32>(v11957)
  t828 = extract<31:24>(v11957)
  t829 = extract<23:16>(v11957)
  t830 = extract<15:8>(v11957)
  t831 = extract<63:56>(v11988)
  t832 = extract<55:48>(v11988)
  t833 = extract<47:40>(v11988)
  t834 = extract<39:32>(v11988)
  t835 = extract<31:24>(v11988)
  t836 = extract<23:16>(v11988)
  t837 = extract<15:8>(v11988)
  t838 = extract<63:56>(v12234)
  t839 = extract<55:48>(v12234)
  t840 = extract<47:40>(v12234)
  t841 = extract<39:32>(v12234)
  t842 = extract<31:24>(v12234)
  t843 = extract<23:16>(v12234)
  t844 = extract<15:8>(v12234)
  t845 = extract<63:56>(v12438)
  t846 = extract<55:48>(v12438)
  t847 = extract<47:40>(v12438)
  t848 = extract<39:32>(v12438)
  t849 = extract<31:24>(v12438)
  t850 = extract<23:16>(v12438)
  t851 = extract<15:8>(v12438)
  t852 = extract<63:56>(v12508)
  t853 = extract<55:48>(v12508)
  t854 = extract<47:40>(v12508)
  t855 = extract<39:32>(v12508)
  t856 = extract<31:24>(v12508)
  t857 = extract<23:16>(v12508)
  t858 = extract<15:8>(v12508)
  t859 = extract<63:56>(v12733)
  t860 = extract<55:48>(v12733)
  t861 = extract<47:40>(v12733)
  t862 = extract<39:32>(v12733)
  t863 = extract<31:24>(v12733)
  t864 = extract<23:16>(v12733)
  t865 = extract<15:8>(v12733)
  t866 = extract<63:56>(v12737)
  t867 = extract<55:48>(v12737)
  t868 = extract<47:40>(v12737)
  t869 = extract<39:32>(v12737)
  t870 = extract<31:24>(v12737)
  t871 = extract<23:16>(v12737)
  t872 = extract<15:8>(v12737)
  t873 = extract<63:56>(v12757)
  t874 = extract<55:48>(v12757)
  t875 = extract<47:40>(v12757)
  t876 = extract<39:32>(v12757)
  t877 = extract<31:24>(v12757)
  t878 = extract<23:16>(v12757)
  t879 = extract<15:8>(v12757)
  t880 = extract<63:56>(v12753)
  t881 = extract<55:48>(v12753)
  t882 = extract<47:40>(v12753)
  t883 = extract<39:32>(v12753)
  t884 = extract<31:24>(v12753)
  t885 = extract<23:16>(v12753)
  t886 = extract<15:8>(v12753)
  t887 = extract<63:56>(v12711)
  t888 = extract<55:48>(v12711)
  t889 = extract<47:40>(v12711)
  t890 = extract<39:32>(v12711)
  t891 = extract<31:24>(v12711)
  t892 = extract<23:16>(v12711)
  t893 = extract<15:8>(v12711)
  t894 = extract<63:56>(v12767)
  t895 = extract<55:48>(v12767)
  t896 = extract<47:40>(v12767)
  t897 = extract<39:32>(v12767)
  t898 = extract<31:24>(v12767)
  t899 = extract<23:16>(v12767)
  t900 = extract<15:8>(v12767)
  t901 = extract<63:56>(v12745)
  t902 = extract<55:48>(v12745)
  t903 = extract<47:40>(v12745)
  t904 = extract<39:32>(v12745)
  t905 = extract<31:24>(v12745)
  t906 = extract<23:16>(v12745)
  t907 = extract<15:8>(v12745)
  t908 = extract<63:56>(v12893)
  t909 = extract<55:48>(v12893)
  t910 = extract<47:40>(v12893)
  t911 = extract<39:32>(v12893)
  t912 = extract<31:24>(v12893)
  t913 = extract<23:16>(v12893)
  t914 = extract<15:8>(v12893)
  t915 = extract<63:56>(v12895)
  t916 = extract<55:48>(v12895)
  t917 = extract<47:40>(v12895)
  t918 = extract<39:32>(v12895)
  t919 = extract<31:24>(v12895)
  t920 = extract<23:16>(v12895)
  t921 = extract<15:8>(v12895)
  t922 = extract<31:0>(v13035)
  t923 = -(v13082)
  t924 = extract<63:56>(v12739)
  t925 = extract<55:48>(v12739)
  t926 = extract<47:40>(v12739)
  t927 = extract<39:32>(v12739)
  t928 = extract<31:24>(v12739)
  t929 = extract<23:16>(v12739)
  t930 = extract<15:8>(v12739)
  t931 = extract<7:0>(v13163)
  t932 = (0x2 * extract<7:0>(v13163))
  t933 = (0x3 * extract<7:0>(v13163))
  t934 = (0x4 * extract<7:0>(v13163))
  t935 = (0x5 * extract<7:0>(v13163))
  t936 = (0x6 * extract<7:0>(v13163))
  t937 = (0x7 * extract<7:0>(v13163))
  t938 = (0x8 * extract<7:0>(v13163))
  t939 = (0x9 * extract<7:0>(v13163))
  t940 = (0xa * extract<7:0>(v13163))
  t941 = (0xb * extract<7:0>(v13163))
  t942 = (0xc * extract<7:0>(v13163))
  t943 = (0xd * extract<7:0>(v13163))
  t944 = (0xe * extract<7:0>(v13163))
  t945 = (0xf * extract<7:0>(v13163))
  t946 = (0x10 * extract<7:0>(v13163))
  t947 = (0x11 * extract<7:0>(v13163))
  t948 = (0x12 * extract<7:0>(v13163))
  t949 = (0x13 * extract<7:0>(v13163))
  t950 = (0x14 * extract<7:0>(v13163))
  t951 = (0x15 * extract<7:0>(v13163))
  t952 = (0x16 * extract<7:0>(v13163))
  t953 = (0x17 * extract<7:0>(v13163))
  t954 = (0x18 * extract<7:0>(v13163))
  t955 = (0x19 * extract<7:0>(v13163))
  t956 = (0x1a * extract<7:0>(v13163))
  t957 = (0x1b * extract<7:0>(v13163))
  t958 = (0x1c * extract<7:0>(v13163))
  t959 = (0x1d * extract<7:0>(v13163))
  t960 = (0x1e * extract<7:0>(v13163))
  t961 = (0x1f * extract<7:0>(v13163))
  t962 = (0x20 * extract<7:0>(v13163))
  t963 = (0x21 * extract<7:0>(v13163))
  t964 = (0x22 * extract<7:0>(v13163))
  t965 = (0x23 * extract<7:0>(v13163))
  t966 = (0x24 * extract<7:0>(v13163))
  t967 = (0x25 * extract<7:0>(v13163))
  t968 = (0x26 * extract<7:0>(v13163))
  t969 = (0x27 * extract<7:0>(v13163))
  t970 = (0x28 * extract<7:0>(v13163))
  t971 = (0x29 * extract<7:0>(v13163))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181667121: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ce69fe: mov rbp, rsp
    rbp = v2770;

    // 0x180ce6a08: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180ce6a10: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ce6a18: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ce6a4b: mov r15, rsi
    r15 = v2840;

    // 0x180ce6a66: mov rsi, r14
    rsi = v2864;

    // 0x180ce6a7a: mov rdi, rcx
    rdi = v2794;

    // 0x180ce6a8e: mov r10, rdx
    r10 = v2906;

    // 0x180ce6a91: mov r11, rdx
    r11 = v2906;

    // 0x180ce6a94: xor r10, r8
    r10 = v2921;

    // 0x180ce6a9b: mov rcx, r10
    rcx = v2934;

    // 0x180ce6aa2: mov r9, r10
    r9 = v2934;

    // 0x180ce6aca: mov r8, r11
    r8 = v2925;

    // 0x180ce6acd: xor r8, rsi
    r8 = v2984;

    // 0x180ce6ad4: mov rcx, r8
    rcx = v2995;

    // 0x180ce6adb: mov r10, r8
    r10 = v2995;

    // 0x180ce6ae2: shr r10, cl
    r10 = v3010;

    // 0x180ce6b06: mov r10, r11
    r10 = v2925;

    // 0x180ce6b09: mov rbx, r11
    rbx = v2925;

    // 0x180ce6b10: xor r10, rsi
    r10 = v3051;

    // 0x180ce6b17: mov rcx, r10
    rcx = v3075;

    // 0x180ce6b1e: mov r11, r10
    r11 = v3075;

    // 0x180ce6b45: or rcx, r8
    rcx = v3044;

    // 0x180ce6b56: mov r10, rbx
    r10 = v3055;

    // 0x180ce6b59: xor r10, r8
    r10 = v3158;

    // 0x180ce6b60: mov rcx, r10
    rcx = v3169;

    // 0x180ce6b67: mov r11, r10
    r11 = v3169;

    // 0x180ce6b92: mov r8, rcx
    r8 = v3230;

    // 0x180ce6ba0: mov rsi, r13
    rsi = v2792;

    // 0x180ce6bb6: imul rdx, r8
    rdx = v2965;

    // 0x180ce6bbd: imul rcx, r15
    rcx = v3284;

    // 0x180ce6bd3: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ce6bdb: add rax, rdi
    rax = v3313;

    // 0x180ce6be5: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x180ce6bf2: lea edx, [r10 + rsi]
    rdx = t1;

    // 0x180ce6bfb: and edx, eax
    rdx = t2;

    // 0x180ce6bfd: mov r11, r10
    r11 = v3334;

    // 0x180ce6c00: shr r11, 0x1b
    r11 = t3;

    // 0x180ce6c09: setb r8b
    r8 = t4;

    // 0x180ce6c0d: lea esi, [r8 + r11]
    rsi = t5;

    // 0x180ce6c11: mov rbx, rsi
    rbx = v3378;

    // 0x180ce6c14: shl rbx, 0x1b
    rbx = t6;

    // 0x180ce6c18: or rdx, rbx
    rdx = t7;

    // 0x180ce6c1b: mov r13, r10
    r13 = v3334;

    // 0x180ce6c1e: shr r13, 0x36
    r13 = t8;

    // 0x180ce6c2a: sete bl
    rbx = t9;

    // 0x180ce6c2d: and ebx, r8d
    rbx = t10;

    // 0x180ce6c30: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ce6c38: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ce6c44: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ce6c50: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ce6c59: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180ce6c70: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ce6c7f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180ce6c8e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ce6ca1: add ebx, r13d
    rbx = t11;

    // 0x180ce6ca4: shl rbx, 0x36
    rbx = t12;

    // 0x180ce6cb9: mov r12, rdi
    r12 = v3535;

    // 0x180ce6cbc: xor r12, rsi
    r12 = v3553;

    // 0x180ce6cc3: mov rcx, r12
    rcx = v3575;

    // 0x180ce6cca: mov r8, r12
    r8 = v3575;

    // 0x180ce6cde: and rdx, rcx
    rdx = t13;

    // 0x180ce6ce1: or rdx, rbx
    rdx = t14;

    // 0x180ce6cf5: mov r12, rdi
    r12 = v3535;

    // 0x180ce6cf8: xor r12, rsi
    r12 = v3631;

    // 0x180ce6cff: mov rcx, r12
    rcx = v3642;

    // 0x180ce6d06: mov rbx, r12
    rbx = v3642;

    // 0x180ce6d24: mov rax, rdi
    rax = v3535;

    // 0x180ce6d2b: xor rax, rsi
    rax = v3689;

    // 0x180ce6d32: mov rcx, rax
    rcx = v3711;

    // 0x180ce6d39: mov r12, rax
    r12 = v3711;

    // 0x180ce6d6b: mov r12, r14
    r12 = v2864;

    // 0x180ce6d6e: sub r12, rdx
    r12 = t15;

    // 0x180ce6d71: sub rdx, r9
    rdx = t16;

    // 0x180ce6d88: xor rdi, r9
    rdi = v3821;

    // 0x180ce6d8f: mov rcx, rdi
    rcx = v3830;

    // 0x180ce6d96: mov rsi, rdi
    rsi = v3830;

    // 0x180ce6dc9: imul r12, rbx
    r12 = v3789;

    // 0x180ce6dcd: add r12, rdx
    r12 = t17;

    // 0x180ce6dd5: lea eax, [r10 + rcx]
    rax = t18;

    // 0x180ce6dd9: mov r10, qword ptr [rbp - 0x18]
    r10 = v2840;

    // 0x180ce6ddd: imul r12, r10
    r12 = v3920;

    // 0x180ce6de6: and eax, edx
    rax = t19;

    // 0x180ce6dec: setb dl
    rdx = t20;

    // 0x180ce6def: add r11d, edx
    r11 = t21;

    // 0x180ce6df2: mov rcx, r11
    rcx = v3967;

    // 0x180ce6df5: shl rcx, 0x1b
    rcx = t22;

    // 0x180ce6df9: or rax, rcx
    rax = t23;

    // 0x180ce6e05: sete cl
    rcx = t24;

    // 0x180ce6e08: and ecx, edx
    rcx = t25;

    // 0x180ce6e0a: add ecx, r13d
    rcx = t26;

    // 0x180ce6e0d: shl rcx, 0x36
    rcx = t27;

    // 0x180ce6e1b: and rax, rdx
    rax = t28;

    // 0x180ce6e1e: or rax, rcx
    rax = t29;

    // 0x180ce6e21: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3298;

    // 0x180ce6e25: lea r13, [rcx + r14]
    r13 = v2864;

    // 0x180ce6e29: sub r14, rax
    r14 = t30;

    // 0x180ce6e33: sub rax, rcx
    rax = t31;

    // 0x180ce6e36: imul r14, rbx
    r14 = v4051;

    // 0x180ce6e3a: add r14, rax
    r14 = t32;

    // 0x180ce6e59: mov rdx, rcx
    rdx = v4083;

    // 0x180ce6e5c: mov r8, rcx
    r8 = v4083;

    // 0x180ce6e5f: xor rdx, rax
    rdx = v4087;

    // 0x180ce6e66: mov rcx, rdx
    rcx = v4100;

    // 0x180ce6e6d: mov r11, rdx
    r11 = v4100;

    // 0x180ce6e81: mov rdi, r8
    rdi = v4091;

    // 0x180ce6e84: xor rdi, rsi
    rdi = v4129;

    // 0x180ce6e8b: mov rcx, rdi
    rcx = v4140;

    // 0x180ce6e92: mov r9, rdi
    r9 = v4140;

    // 0x180ce6e99: shr r9, cl
    r9 = v4155;

    // 0x180ce6ec8: mov rsi, r8
    rsi = v4091;

    // 0x180ce6ecb: xor rsi, rax
    rsi = v4207;

    // 0x180ce6ed2: mov rcx, rsi
    rcx = v4229;

    // 0x180ce6ed9: mov rdi, rsi
    rdi = v4229;

    // 0x180ce6efa: imul r14, r10
    r14 = v4073;

    // 0x180ce6f00: or rcx, rdx
    rcx = v4200;

    // 0x180ce6f10: mov rsi, r8
    rsi = v4091;

    // 0x180ce6f13: xor rsi, rdx
    rsi = v4305;

    // 0x180ce6f1a: mov rcx, rsi
    rcx = v4316;

    // 0x180ce6f21: mov rdi, rsi
    rdi = v4316;

    // 0x180ce6f73: mov rax, qword ptr [rbp - 0x10]
    rax = v2868;

    // 0x180ce6f8b: imul r13, rdx
    r13 = v4049;

    // 0x180ce6f93: mov r13, rcx
    r13 = v4375;

    // 0x180ce6fb0: mov rdx, r13
    rdx = v4456;

    // 0x180ce6fbe: mov rax, rsi
    rax = v4377;

    // 0x180ce6fee: or r12, rcx
    r12 = v4597;

    // 0x180ce7047: or r12, r14
    r12 = v4774;

    // 0x180ce7054: mov rsi, r12
    rsi = v4781;

    // 0x180ce7057: xor rsi, rdx
    rsi = v4788;

    // 0x180ce705e: mov rcx, rsi
    rcx = v4799;

    // 0x180ce7065: mov rax, rsi
    rax = v4799;

    // 0x180ce7079: mov r9, r12
    r9 = v4781;

    // 0x180ce707c: xor r9, rdi
    r9 = v4828;

    // 0x180ce7083: mov rcx, r9
    rcx = v4839;

    // 0x180ce708a: mov r13, r9
    r13 = v4839;

    // 0x180ce70b2: mov rdi, rcx
    rdi = v4899;

    // 0x180ce70c6: mov rdx, r12
    rdx = v4781;

    // 0x180ce70c9: xor rdx, rax
    rdx = v4919;

    // 0x180ce70d0: mov rcx, rdx
    rcx = v4930;

    // 0x180ce70d7: mov rsi, rdx
    rsi = v4930;

    // 0x180ce7101: or rcx, rdi
    rcx = v4906;

    // 0x180ce7111: mov rsi, r12
    rsi = v4781;

    // 0x180ce7114: xor rsi, rdx
    rsi = v5013;

    // 0x180ce711b: mov rcx, rsi
    rcx = v5024;

    // 0x180ce7122: mov rdi, rsi
    rdi = v5024;

    // 0x180ce715a: imul rbx, qword ptr [rbp - 0x28]
    rbx = v4422;

    // 0x180ce7163: add r10, qword ptr [rbp - 0x40]
    r10 = v5124;

    // 0x180ce7175: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4091;

    // 0x180ce7179: xor rdx, rax
    rdx = v5148;

    // 0x180ce7180: mov rcx, rdx
    rcx = v5159;

    // 0x180ce7187: mov rsi, rdx
    rsi = v5159;

    // 0x180ce71a1: mov r9, rcx
    r9 = v5198;

    // 0x180ce71ab: mov rdi, rsi
    rdi = v5215;

    // 0x180ce71b8: mov rsi, r15
    rsi = v3494;

    // 0x180ce71bb: xor rsi, rax
    rsi = v5221;

    // 0x180ce71c2: mov rcx, rsi
    rcx = v5232;

    // 0x180ce71c9: mov rdx, rsi
    rdx = v5232;

    // 0x180ce71d6: mov r10, rdi
    r10 = v5261;

    // 0x180ce71f1: mov rdi, r15
    rdi = v3494;

    // 0x180ce71f4: xor rdi, rsi
    rdi = v5292;

    // 0x180ce71fb: mov rcx, rdi
    rcx = v5303;

    // 0x180ce7202: mov rax, rdi
    rax = v5303;

    // 0x180ce722d: mov rsi, r15
    rsi = v3494;

    // 0x180ce7230: xor rsi, rdx
    rsi = v5359;

    // 0x180ce7237: mov rcx, rsi
    rcx = v5370;

    // 0x180ce723e: mov r8, rsi
    r8 = v5370;

    // 0x180ce7278: mov r10, qword ptr [rbp - 0x98]
    r10 = v4383;

    // 0x180ce7295: mov rdi, r15
    rdi = v3494;

    // 0x180ce7298: xor rdi, rsi
    rdi = v5473;

    // 0x180ce729f: mov rcx, rdi
    rcx = v5484;

    // 0x180ce72a6: mov r8, rdi
    r8 = v5484;

    // 0x180ce72d1: mov rsi, rcx
    rsi = v5545;

    // 0x180ce72e2: xor r15, rdx
    r15 = v5565;

    // 0x180ce72e9: mov rcx, r15
    rcx = v5574;

    // 0x180ce72f0: mov rdi, r15
    rdi = v5574;

    // 0x180ce7304: sub rdi, r14
    rdi = v5614;

    // 0x180ce730e: mov rax, qword ptr [rbp - 0x80]
    rax = v3429;

    // 0x180ce7312: add rax, r14
    rax = v5640;

    // 0x180ce733e: imul r8, qword ptr [rbp - 0xb8]
    r8 = t33;

    // 0x180ce7346: mov rsi, r8
    rsi = v5696;

    // 0x180ce7349: shr rsi, 0x35
    rsi = t34;

    // 0x180ce734d: mov rdx, r8
    rdx = v5696;

    // 0x180ce7357: shr rdx, 0x20
    rdx = t35;

    // 0x180ce7360: lea ecx, [rdx + rax]
    rcx = t36;

    // 0x180ce7363: mov rdi, rdx
    rdi = v5722;

    // 0x180ce7366: and ecx, 0x1fffff
    rcx = t37;

    // 0x180ce736e: adc si, 0
    rsi = t38;

    // 0x180ce7372: dec esi
    rsi = t39;

    // 0x180ce7374: shr esi, 0xa
    rsi = t40;

    // 0x180ce7377: and esi, 1
    rsi = t41;

    // 0x180ce737a: shr r8, 0x3f
    r8 = t42;

    // 0x180ce737e: mov edx, r8d
    rdx = t43;

    // 0x180ce7381: xor dl, sil
    rdx = t44;

    // 0x180ce738e: mov rbx, rdi
    rbx = v5734;

    // 0x180ce7391: mov rax, rdi
    rax = v5734;

    // 0x180ce7394: xor rbx, r11
    rbx = t45;

    // 0x180ce7397: imul rbx, r11
    rbx = t46;

    // 0x180ce739b: mov rcx, rbx
    rcx = v5814;

    // 0x180ce739e: shr rcx, 0x3c
    rcx = t47;

    // 0x180ce73a2: mov rdi, rbx
    rdi = v5814;

    // 0x180ce73a5: shr rdi, 0x20
    rdi = t48;

    // 0x180ce73a9: shr rdi, cl
    rdi = t49;

    // 0x180ce73ac: and dl, r8b
    rdx = t50;

    // 0x180ce73af: xor dl, sil
    rdx = t51;

    // 0x180ce73b2: xor rdi, rbx
    rdi = t52;

    // 0x180ce73b5: imul rdi, r11
    rdi = t53;

    // 0x180ce73c3: mov rbx, rax
    rbx = v5805;

    // 0x180ce73c6: xor rbx, r11
    rbx = t54;

    // 0x180ce73c9: imul rbx, r11
    rbx = t55;

    // 0x180ce73cd: mov rcx, rbx
    rcx = v5879;

    // 0x180ce73d0: shr rcx, 0x3c
    rcx = t56;

    // 0x180ce73d4: mov rsi, rbx
    rsi = v5879;

    // 0x180ce73d7: shr rsi, 0x20
    rsi = t57;

    // 0x180ce73db: shr rsi, cl
    rsi = t58;

    // 0x180ce73de: xor rsi, rbx
    rsi = t59;

    // 0x180ce73e1: imul rsi, r11
    rsi = t60;

    // 0x180ce73e5: xor rdi, rsi
    rdi = t61;

    // 0x180ce73f2: mov rbx, rax
    rbx = v5805;

    // 0x180ce73fc: xor rbx, r11
    rbx = t62;

    // 0x180ce73ff: imul rbx, r11
    rbx = t63;

    // 0x180ce7403: mov rcx, rbx
    rcx = v5948;

    // 0x180ce7406: shr rcx, 0x3c
    rcx = t64;

    // 0x180ce740a: mov r15, rbx
    r15 = v5948;

    // 0x180ce740d: shr r15, 0x20
    r15 = t65;

    // 0x180ce7411: shr r15, cl
    r15 = t66;

    // 0x180ce741e: xor rcx, rdi
    rcx = t67;

    // 0x180ce7421: xor r15, rbx
    r15 = t68;

    // 0x180ce7424: imul r15, r11
    r15 = t69;

    // 0x180ce7428: xor r15, rsi
    r15 = t70;

    // 0x180ce7435: xor rdi, r15
    rdi = t71;

    // 0x180ce7438: or rdi, rcx
    rdi = t72;

    // 0x180ce7445: xor rax, r11
    rax = t73;

    // 0x180ce7448: imul rax, r11
    rax = t74;

    // 0x180ce744c: mov rcx, rax
    rcx = v6029;

    // 0x180ce744f: shr rcx, 0x3c
    rcx = t75;

    // 0x180ce7453: mov r15, rax
    r15 = v6029;

    // 0x180ce7456: shr r15, 0x20
    r15 = t76;

    // 0x180ce745a: shr r15, cl
    r15 = t77;

    // 0x180ce745d: xor r15, rax
    r15 = t78;

    // 0x180ce7460: imul r15, r11
    r15 = t79;

    // 0x180ce7464: xor r15, rsi
    r15 = t80;

    // 0x180ce7471: xor rcx, r15
    rcx = t81;

    // 0x180ce7474: or rcx, rdi
    rcx = t82;

    // 0x180ce7477: not dl
    rdx = t83;

    // 0x180ce7479: setne sil
    rsi = t84;

    // 0x180ce747d: and sil, dl
    rsi = t85;

    // 0x180ce748a: xor r12, rdx
    r12 = v6103;

    // 0x180ce7491: mov rcx, r12
    rcx = v6112;

    // 0x180ce7498: mov rdi, r12
    rdi = v6112;

    // 0x180ce74a2: mov ecx, r8d
    rcx = t86;

    // 0x180ce74a5: xor cl, sil
    rcx = t87;

    // 0x180ce74a8: and cl, r8b
    rcx = t88;

    // 0x180ce74b5: mov rbx, rdi
    rbx = v6169;

    // 0x180ce74bf: xor cl, sil
    rcx = t89;

    // 0x180ce74c2: movzx eax, cl
    rax = t90;

    // 0x180ce74c5: and eax, r10d
    rax = t91;

    // 0x180ce74cf: mov r11, r14
    r11 = v5661;

    // 0x180ce74d2: sub r11, r9
    r11 = v6219;

    // 0x180ce74e6: add rsi, r11
    rsi = v6231;

    // 0x180ce74e9: imul rsi, rax
    rsi = t92;

    // 0x180ce74ed: mov rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x180ce74f4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2840;

    // 0x180ce7502: mov rcx, r11
    rcx = v6221;

    // 0x180ce7505: sub rcx, rsi
    rcx = t93;

    // 0x180ce7512: add r8, rcx
    r8 = t94;

    // 0x180ce7515: imul r8, rax
    r8 = v6285;

    // 0x180ce7519: sub rcx, r8
    rcx = t95;

    // 0x180ce7526: add rdx, rcx
    rdx = t96;

    // 0x180ce7533: mov rax, qword ptr [rbp - 0x50]
    rax = v3535;

    // 0x180ce7537: xor rax, rdi
    rax = v6315;

    // 0x180ce753e: mov rcx, rax
    rcx = v6326;

    // 0x180ce7545: mov r10, rax
    r10 = v6326;

    // 0x180ce755e: mov rax, qword ptr [rbp - 0x10]
    rax = v5095;

    // 0x180ce7569: add rdx, rbx
    rdx = t97;

    // 0x180ce756c: imul rdx, rax
    rdx = v6404;

    // 0x180ce7570: lea rcx, [r11 + r10]
    rcx = v6366;

    // 0x180ce7574: sub rcx, rsi
    rcx = t98;

    // 0x180ce7577: sub rcx, r8
    rcx = t99;

    // 0x180ce757a: sub rcx, rdx
    rcx = t100;

    // 0x180ce7587: add rdi, rcx
    rdi = t101;

    // 0x180ce7594: mov rax, qword ptr [rbp - 0xb0]
    rax = v4456;

    // 0x180ce759b: mov r10, rax
    r10 = v6454;

    // 0x180ce759e: xor r10, r15
    r10 = v6452;

    // 0x180ce75a5: mov rcx, r10
    rcx = v6465;

    // 0x180ce75ac: mov rbx, r10
    rbx = v6465;

    // 0x180ce75c3: mov r10, rax
    r10 = v6454;

    // 0x180ce75c6: mov r14, rax
    r14 = v6454;

    // 0x180ce75c9: xor r10, r12
    r10 = v6501;

    // 0x180ce75d0: mov rcx, r10
    rcx = v6514;

    // 0x180ce75d7: mov rax, r10
    rax = v6514;

    // 0x180ce75f9: mov r15, r14
    r15 = v6505;

    // 0x180ce75fc: xor r15, r10
    r15 = v6565;

    // 0x180ce7603: mov rcx, r15
    rcx = v6576;

    // 0x180ce760a: mov r12, r15
    r12 = v6576;

    // 0x180ce7611: shr r12, cl
    r12 = v6591;

    // 0x180ce7645: mov r15, r14
    r15 = v6505;

    // 0x180ce7648: xor r15, r10
    r15 = v6648;

    // 0x180ce764f: mov rcx, r15
    rcx = v6659;

    // 0x180ce7656: mov r12, r15
    r12 = v6659;

    // 0x180ce7677: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3891;

    // 0x180ce767b: mov r10, r13
    r10 = v6253;

    // 0x180ce7685: mov r14, rcx
    r14 = v6719;

    // 0x180ce769d: mov r15, rax
    r15 = v6761;

    // 0x180ce76aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v2925;

    // 0x180ce76ae: xor r10, rax
    r10 = v6770;

    // 0x180ce76b5: mov rcx, r10
    rcx = v6781;

    // 0x180ce76bc: mov rbx, r10
    rbx = v6781;

    // 0x180ce76d5: add r11, rbx
    r11 = v6821;

    // 0x180ce76d8: sub r11, rsi
    r11 = t102;

    // 0x180ce76db: sub r11, r8
    r11 = t103;

    // 0x180ce76de: sub r11, rdx
    r11 = t104;

    // 0x180ce76e1: sub r11, rdi
    r11 = v6863;

    // 0x180ce76ee: add rax, r11
    rax = t105;

    // 0x180ce76f1: add r9, qword ptr [rbp - 0x28]
    r9 = v5642;

    // 0x180ce76f5: add r9, rsi
    r9 = t106;

    // 0x180ce76f8: add r9, r8
    r9 = t107;

    // 0x180ce76fb: add r9, rdx
    r9 = t108;

    // 0x180ce76fe: add r9, rdi
    r9 = v6913;

    // 0x180ce770b: add rcx, r9
    rcx = t109;

    // 0x180ce770e: mov rbx, r15
    rbx = v6768;

    // 0x180ce7715: imul rax, r15
    rax = v6881;

    // 0x180ce7719: add rcx, rax
    rcx = t110;

    // 0x180ce772a: mov rax, qword ptr [rbp - 0x120]
    rax = v3442;

    // 0x180ce7731: imul rcx, rax
    rcx = t111;

    // 0x180ce7735: mov r9, rcx
    r9 = v6979;

    // 0x180ce7746: imul rdx, rax
    rdx = t112;

    // 0x180ce774a: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3496;

    // 0x180ce7751: mov rax, rsi
    rax = v7002;

    // 0x180ce7754: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5696;

    // 0x180ce775b: or rax, r15
    rax = t113;

    // 0x180ce775e: lea rdi, [rsi + r15]
    rdi = t114;

    // 0x180ce7762: mov r10, rdi
    r10 = v7015;

    // 0x180ce7765: sub rdi, rax
    rdi = t115;

    // 0x180ce7768: mov r11, rdi
    r11 = v7019;

    // 0x180ce776b: lea eax, [r15 + 1]
    rax = t116;

    // 0x180ce776f: lea rcx, [rax + rdi]
    rcx = t117;

    // 0x180ce7773: and edi, eax
    rdi = t118;

    // 0x180ce7775: mov r8, rcx
    r8 = v7032;

    // 0x180ce7778: sub rcx, rdi
    rcx = t119;

    // 0x180ce777b: or rbx, r14
    rbx = v6939;

    // 0x180ce777e: mov r14, rbx
    r14 = v7052;

    // 0x180ce7781: mov r12, qword ptr [rbp - 0x90]
    r12 = v6255;

    // 0x180ce778b: or r14, qword ptr [rbp - 0x10]
    r14 = v7063;

    // 0x180ce778f: imul rdx, r14
    rdx = v6998;

    // 0x180ce7793: add rdx, r9
    rdx = t120;

    // 0x180ce77a4: mov r9, r15
    r9 = v7006;

    // 0x180ce77a7: and r9, rdi
    r9 = t121;

    // 0x180ce77aa: and r10, rdi
    r10 = t122;

    // 0x180ce77ad: and r11, rdi
    r11 = t123;

    // 0x180ce77b0: and r8, rdi
    r8 = t124;

    // 0x180ce77b3: shr rsi, 0x22
    rsi = t125;

    // 0x180ce77b7: mov r13, r15
    r13 = v7006;

    // 0x180ce77ba: shr r13, 0x22
    r13 = t126;

    // 0x180ce77be: mov eax, esi
    rax = t127;

    // 0x180ce77c0: or eax, r13d
    rax = t128;

    // 0x180ce77c8: seta dl
    rdx = t129;

    // 0x180ce77d1: seta r9b
    r9 = t130;

    // 0x180ce77d5: and rcx, rdi
    rcx = t131;

    // 0x180ce77db: adc r9d, eax
    r9 = t132;

    // 0x180ce77de: add esi, r13d
    rsi = t133;

    // 0x180ce77e4: adc esi, edx
    rsi = t134;

    // 0x180ce77e6: mov rax, qword ptr [rbp - 0x20]
    rax = v4441;

    // 0x180ce77ea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4091;

    // 0x180ce77ee: add rax, rdx
    rax = v7243;

    // 0x180ce77f1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5426;

    // 0x180ce77fc: sub esi, r9d
    rsi = t135;

    // 0x180ce77ff: shl rsi, 0x22
    rsi = t136;

    // 0x180ce7803: or rsi, rcx
    rsi = t137;

    // 0x180ce7806: mov r10, qword ptr [rbp - 0x98]
    r10 = v4383;

    // 0x180ce780d: or r10, qword ptr [rbp - 0x30]
    r10 = v7282;

    // 0x180ce7811: mov rax, qword ptr [rbp - 0xa0]
    rax = v5805;

    // 0x180ce7818: inc rax
    rax = t138;

    // 0x180ce781b: mov rcx, rax
    rcx = v7293;

    // 0x180ce781e: shl rcx, 0x20
    rcx = t139;

    // 0x180ce7822: mov edx, r15d
    rdx = t140;

    // 0x180ce7825: or rcx, rdx
    rcx = t141;

    // 0x180ce7828: shr eax, 2
    rax = t142;

    // 0x180ce782b: and rcx, rdi
    rcx = t143;

    // 0x180ce7831: adc eax, 0
    rax = t144;

    // 0x180ce7834: shl rax, 0x22
    rax = t145;

    // 0x180ce7838: or rax, rcx
    rax = t146;

    // 0x180ce783b: sub rax, rsi
    rax = t147;

    // 0x180ce783e: imul rax, r10
    rax = v7365;

    // 0x180ce7842: add rax, rsi
    rax = t148;

    // 0x180ce7845: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3468;

    // 0x180ce7849: sub rsi, rax
    rsi = t149;

    // 0x180ce784c: mov rcx, rsi
    rcx = v7387;

    // 0x180ce784f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6201;

    // 0x180ce7856: imul rcx, r11
    rcx = t150;

    // 0x180ce785a: mov rdx, r8
    rdx = v7257;

    // 0x180ce785d: sub rdx, rax
    rdx = t151;

    // 0x180ce7860: add rax, rcx
    rax = t152;

    // 0x180ce7863: sub rdx, rcx
    rdx = t153;

    // 0x180ce7866: sub rsi, rcx
    rsi = t154;

    // 0x180ce7869: imul rdx, r12
    rdx = v7421;

    // 0x180ce786d: add rax, rdx
    rax = t155;

    // 0x180ce7870: sub rsi, rdx
    rsi = t156;

    // 0x180ce7873: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6386;

    // 0x180ce787e: imul rsi, rcx
    rsi = v7449;

    // 0x180ce7882: add rsi, rax
    rsi = t157;

    // 0x180ce7889: mov rax, r11
    rax = v7397;

    // 0x180ce788c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3481;

    // 0x180ce7893: imul rax, rcx
    rax = t158;

    // 0x180ce78a1: imul rdx, rcx
    rdx = t159;

    // 0x180ce78af: imul rsi, rax
    rsi = t160;

    // 0x180ce78bd: imul rcx, rax
    rcx = t161;

    // 0x180ce78c1: add rcx, rdx
    rcx = t162;

    // 0x180ce78c4: add rsi, r15
    rsi = t163;

    // 0x180ce78c7: imul rcx, r14
    rcx = v7526;

    // 0x180ce78cb: add rcx, rsi
    rcx = t164;

    // 0x180ce78ce: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5073;

    // 0x180ce78d5: or rdx, qword ptr [rbp - 0x100]
    rdx = v4899;

    // 0x180ce78dc: mov r9, qword ptr [rbp - 0x88]
    r9 = v2796;

    // 0x180ce78e8: mov r13, qword ptr [rbp - 0x130]
    r13 = v3509;

    // 0x180ce78ef: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4377;

    // 0x180ce78f6: sub r13, rdi
    r13 = v7569;

    // 0x180ce78f9: mov sil, byte ptr [rbp - 1]
    rsi = t165;

    // 0x180ce7900: or rdx, qword ptr [rbp - 0x108]
    rdx = v4979;

    // 0x180ce7912: or rax, rbx
    rax = v7052;

    // 0x180ce7915: imul rax, r13
    rax = v7573;

    // 0x180ce7919: add rax, rdi
    rax = v7622;

    // 0x180ce7929: sub rdx, r8
    rdx = v7636;

    // 0x180ce7939: imul rsi, r10
    rsi = v7653;

    // 0x180ce793d: mov r13, qword ptr [rbp - 0x138]
    r13 = v3522;

    // 0x180ce7944: sub r13, r8
    r13 = v7665;

    // 0x180ce7947: sub r13, rsi
    r13 = t166;

    // 0x180ce794a: or r14, r11
    r14 = t167;

    // 0x180ce794d: imul r13, r14
    r13 = t168;

    // 0x180ce7951: add r13, rsi
    r13 = t169;

    // 0x180ce7954: add r13, r8
    r13 = v7694;

    // 0x180ce7957: mov rdx, r15
    rdx = v7006;

    // 0x180ce795a: shr rdx, 0x11
    rdx = t170;

    // 0x180ce7968: and rsi, rdx
    rsi = t171;

    // 0x180ce796b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5805;

    // 0x180ce7972: shl edx, 0xf
    rdx = t172;

    // 0x180ce7975: or rsi, rdx
    rsi = t173;

    // 0x180ce7978: mov rdi, rdx
    rdi = v7731;

    // 0x180ce797b: mov r12, qword ptr [rbp - 0x58]
    r12 = v6979;

    // 0x180ce797f: lea rdx, [rsi + r12]
    rdx = t174;

    // 0x180ce798d: and rdx, rbx
    rdx = t175;

    // 0x180ce7990: lea r8, [r12 + rsi]
    r8 = t176;

    // 0x180ce7994: add r8, 0x10
    r8 = t177;

    // 0x180ce7998: and r8, rbx
    r8 = t178;

    // 0x180ce799b: shr r12, 0x22
    r12 = t179;

    // 0x180ce79a4: seta bl
    rbx = t180;

    // 0x180ce79aa: adc ebx, r12d
    rbx = t181;

    // 0x180ce79ad: shr r15, 0x33
    r15 = t182;

    // 0x180ce79b4: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x180ce79bb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6956;

    // 0x180ce79c3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7081;

    // 0x180ce79cc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7481;

    // 0x180ce79ed: adc r15d, 0
    r15 = t183;

    // 0x180ce79f1: add r15d, ebx
    r15 = t184;

    // 0x180ce79f4: shl r15, 0x22
    r15 = t185;

    // 0x180ce79f8: add r8, qword ptr [rbp - 0x40]
    r8 = v7770;

    // 0x180ce79fc: add r8, r15
    r8 = t186;

    // 0x180ce79ff: imul r8, r10
    r8 = v7940;

    // 0x180ce7a03: mov rax, qword ptr [rbp - 0x148]
    rax = v3315;

    // 0x180ce7a0a: sub rax, r8
    rax = t187;

    // 0x180ce7a0d: imul rax, r14
    rax = t188;

    // 0x180ce7a11: mov r10, qword ptr [rbp - 0x68]
    r10 = v4091;

    // 0x180ce7a15: add r8, r10
    r8 = v7948;

    // 0x180ce7a18: add rax, r8
    rax = t189;

    // 0x180ce7a30: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3429;

    // 0x180ce7a4b: imul rsi, r11
    rsi = t190;

    // 0x180ce7a59: mov r13, qword ptr [rbp - 0x30]
    r13 = v5545;

    // 0x180ce7a6b: add rdi, r8
    rdi = v8044;

    // 0x180ce7a6e: imul rdi, r11
    rdi = t191;

    // 0x180ce7a72: mov rdx, r11
    rdx = v7397;

    // 0x180ce7a75: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2794;

    // 0x180ce7a8e: add r9, r10
    r9 = v7966;

    // 0x180ce7ab1: mov r14, qword ptr [rbp - 0x40]
    r14 = v3298;

    // 0x180ce7ab5: add r14, r11
    r14 = v8088;

    // 0x180ce7ab8: add r14, r10
    r14 = v8082;

    // 0x180ce7acc: add rdx, r11
    rdx = v8088;

    // 0x180ce7acf: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6255;

    // 0x180ce7ada: add r9, r14
    r9 = v8133;

    // 0x180ce7add: sub rdx, r14
    rdx = v8123;

    // 0x180ce7ae5: add rdx, r9
    rdx = v8137;

    // 0x180ce7af0: mov r11, qword ptr [rbp - 0x150]
    r11 = v3455;

    // 0x180ce7afa: sub rcx, rsi
    rcx = t192;

    // 0x180ce7b07: add rdx, rcx
    rdx = t193;

    // 0x180ce7b0a: imul rdx, rbx
    rdx = v8196;

    // 0x180ce7b0e: mov r9, rcx
    r9 = v8186;

    // 0x180ce7b11: sub r9, rdx
    r9 = t194;

    // 0x180ce7b1e: add r10, r9
    r10 = t195;

    // 0x180ce7b21: add r10, qword ptr [rbp - 0xe8]
    r10 = t196;

    // 0x180ce7b28: add rcx, qword ptr [rbp - 0x50]
    rcx = t197;

    // 0x180ce7b2c: mov r14, qword ptr [rbp - 0x10]
    r14 = v6386;

    // 0x180ce7b30: imul r10, r14
    r10 = v8228;

    // 0x180ce7b34: sub rcx, rdx
    rcx = t198;

    // 0x180ce7b37: sub rcx, r10
    rcx = t199;

    // 0x180ce7b44: add r9, rcx
    r9 = t200;

    // 0x180ce7b47: add rdx, rsi
    rdx = t201;

    // 0x180ce7b4d: mov rsi, r11
    rsi = v8176;

    // 0x180ce7b50: add rax, rdx
    rax = t202;

    // 0x180ce7b53: add rax, r10
    rax = t203;

    // 0x180ce7b56: mov r11, qword ptr [rbp - 0x70]
    r11 = v6719;

    // 0x180ce7b5e: add rax, r9
    rax = v8302;

    // 0x180ce7b6b: sub rcx, rax
    rcx = t204;

    // 0x180ce7b78: add rdx, rax
    rdx = t205;

    // 0x180ce7b7b: mov r15, qword ptr [rbp - 0x48]
    r15 = v6768;

    // 0x180ce7b7f: imul rcx, r15
    rcx = v8326;

    // 0x180ce7b83: add rdx, rcx
    rdx = t206;

    // 0x180ce7ba9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3429;

    // 0x180ce7bb4: add rdx, rax
    rdx = v8381;

    // 0x180ce7bb7: mov r10, rsi
    r10 = v8292;

    // 0x180ce7bba: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5661;

    // 0x180ce7bd4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5642;

    // 0x180ce7bdb: add rsi, rax
    rsi = v8435;

    // 0x180ce7beb: imul rdx, r15
    rdx = v8425;

    // 0x180ce7c26: sub r8, rdi
    r8 = t207;

    // 0x180ce7c33: add rcx, r8
    rcx = t208;

    // 0x180ce7c36: imul rcx, rbx
    rcx = v8532;

    // 0x180ce7c3a: sub r8, rcx
    r8 = t209;

    // 0x180ce7c47: add rdx, r8
    rdx = t210;

    // 0x180ce7c4a: imul rdx, r14
    rdx = v8554;

    // 0x180ce7c4e: sub r8, rdx
    r8 = t211;

    // 0x180ce7c5b: add rsi, r8
    rsi = t212;

    // 0x180ce7c62: sub r8, rsi
    r8 = v8566;

    // 0x180ce7c6f: add r9, r8
    r9 = t213;

    // 0x180ce7c72: imul r9, r15
    r9 = v8598;

    // 0x180ce7c76: add rax, r10
    rax = v8403;

    // 0x180ce7c79: add rax, rdi
    rax = t214;

    // 0x180ce7c7c: add rax, rcx
    rax = t215;

    // 0x180ce7c7f: add rax, rdx
    rax = t216;

    // 0x180ce7c82: add rax, rsi
    rax = v8634;

    // 0x180ce7c85: add rax, r9
    rax = t217;

    // 0x180ce7c88: add rax, qword ptr [rbp - 0x18]
    rax = t218;

    // 0x180ce7c96: add rcx, rax
    rcx = t219;

    // 0x180ce7ca0: pop rbp
    rbp = v2057;

    // 0x18080fbea: mov rbp, rsp
    rbp = v8689;

    // 0x18080fbf4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18080fbfc: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v8497;

    // 0x18080fc3c: mov r10, rcx
    r10 = v8771;

    // 0x18080fc65: mov rcx, rdx
    rcx = v8828;

    // 0x18080fca1: sub rsi, rcx
    rsi = v8884;

    // 0x18080fccb: sub rdx, rcx
    rdx = v8828;

    // 0x18080fcd1: add r9, rcx
    r9 = v8952;

    // 0x18080fcd4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7861;

    // 0x18080fcd9: sub rdx, rdi
    rdx = v8944;

    // 0x18080fce0: add r9, rdi
    r9 = v8960;

    // 0x18080fced: mov rdi, rcx
    rdi = v8968;

    // 0x18080fcf0: mov r8, rcx
    r8 = v8968;

    // 0x18080fcf3: xor rdi, rsi
    rdi = t220;

    // 0x18080fcf6: imul rdi, rsi
    rdi = t221;

    // 0x18080fcfa: mov rcx, rdi
    rcx = v9003;

    // 0x18080fcfd: shr rcx, 0x3c
    rcx = t222;

    // 0x18080fd01: mov r10, rdi
    r10 = v9003;

    // 0x18080fd04: shr r10, 0x20
    r10 = t223;

    // 0x18080fd08: shr r10, cl
    r10 = t224;

    // 0x18080fd0b: add r9, rdx
    r9 = v8982;

    // 0x18080fd0e: xor r10, rdi
    r10 = t225;

    // 0x18080fd11: imul r10, rsi
    r10 = t226;

    // 0x18080fd1f: mov rsi, r8
    rsi = v8994;

    // 0x18080fd22: xor rsi, rdx
    rsi = t227;

    // 0x18080fd25: imul rsi, rdx
    rsi = t228;

    // 0x18080fd29: mov rcx, rsi
    rcx = v9062;

    // 0x18080fd2c: shr rcx, 0x3c
    rcx = t229;

    // 0x18080fd30: mov rdi, rsi
    rdi = v9062;

    // 0x18080fd33: shr rdi, 0x20
    rdi = t230;

    // 0x18080fd37: shr rdi, cl
    rdi = t231;

    // 0x18080fd3a: xor rdi, rsi
    rdi = t232;

    // 0x18080fd3d: imul rdi, rdx
    rdi = t233;

    // 0x18080fd41: xor rdi, r10
    rdi = t234;

    // 0x18080fd44: mov rbx, r10
    rbx = v9047;

    // 0x18080fd51: xor rsi, rdi
    rsi = t235;

    // 0x18080fd5e: mov rdi, r8
    rdi = v8994;

    // 0x18080fd61: mov r10, r8
    r10 = v8994;

    // 0x18080fd68: xor rdi, rdx
    rdi = t236;

    // 0x18080fd6b: imul rdi, rdx
    rdi = t237;

    // 0x18080fd6f: mov rcx, rdi
    rcx = v9144;

    // 0x18080fd72: shr rcx, 0x3c
    rcx = t238;

    // 0x18080fd76: mov r8, rdi
    r8 = v9144;

    // 0x18080fd79: shr r8, 0x20
    r8 = t239;

    // 0x18080fd7d: shr r8, cl
    r8 = t240;

    // 0x18080fd80: xor r8, rdi
    r8 = t241;

    // 0x18080fd83: imul r8, rdx
    r8 = t242;

    // 0x18080fd87: xor r8, rbx
    r8 = t243;

    // 0x18080fd98: xor rcx, r8
    rcx = t244;

    // 0x18080fd9d: or rcx, rsi
    rcx = t245;

    // 0x18080fda0: sete dl
    rdx = t246;

    // 0x18080fdad: mov rdi, r10
    rdi = v9124;

    // 0x18080fdb0: xor rdi, rsi
    rdi = t247;

    // 0x18080fdb3: imul rdi, rsi
    rdi = t248;

    // 0x18080fdb7: mov rcx, rdi
    rcx = v9238;

    // 0x18080fdba: shr rcx, 0x3c
    rcx = t249;

    // 0x18080fdbe: mov r8, rdi
    r8 = v9238;

    // 0x18080fdc1: shr r8, 0x20
    r8 = t250;

    // 0x18080fdc5: shr r8, cl
    r8 = t251;

    // 0x18080fdc8: xor r8, rdi
    r8 = t252;

    // 0x18080fdcb: imul r8, rsi
    r8 = t253;

    // 0x18080fdcf: xor r8, rbx
    r8 = t254;

    // 0x18080fde4: sete cl
    rcx = t255;

    // 0x18080fde7: and ecx, edx
    rcx = t256;

    // 0x18080fded: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8157;

    // 0x18080fdff: mov rdi, rcx
    rdi = v9318;

    // 0x18080fe02: mov r10, rcx
    r10 = v9318;

    // 0x18080fe05: xor rdi, rsi
    rdi = v9320;

    // 0x18080fe0c: mov rcx, rdi
    rcx = v9333;

    // 0x18080fe13: mov rdx, rdi
    rdx = v9333;

    // 0x18080fe2a: mov rbx, r10
    rbx = v9324;

    // 0x18080fe2d: xor rbx, r8
    rbx = v9369;

    // 0x18080fe34: mov rcx, rbx
    rcx = v9380;

    // 0x18080fe3b: mov rdi, rbx
    rdi = v9380;

    // 0x18080fe42: shr rdi, cl
    rdi = v9395;

    // 0x18080fe81: mov rsi, r10
    rsi = v9324;

    // 0x18080fe84: xor rsi, rdx
    rsi = v9471;

    // 0x18080fe8b: mov rcx, rsi
    rcx = v9493;

    // 0x18080fe92: mov r8, rsi
    r8 = v9493;

    // 0x18080fe99: shr r8, cl
    r8 = v9508;

    // 0x18080fed0: mov rsi, r10
    rsi = v9324;

    // 0x18080fed3: xor rsi, rdx
    rsi = v9580;

    // 0x18080feda: mov rcx, rsi
    rcx = v9591;

    // 0x18080fee1: mov r8, rsi
    r8 = v9591;

    // 0x18080ff1b: mov r13, qword ptr [r12 + 8]
    r13 = v7848;

    // 0x18080ff2a: mov rbx, r13
    rbx = v9688;

    // 0x18080ff2d: xor rbx, rdx
    rbx = t257;

    // 0x18080ff30: imul rbx, rdx
    rbx = t258;

    // 0x18080ff34: mov rcx, rbx
    rcx = v9701;

    // 0x18080ff37: shr rcx, 0x3c
    rcx = t259;

    // 0x18080ff3b: mov r8, rbx
    r8 = v9701;

    // 0x18080ff3e: shr r8, 0x20
    r8 = t260;

    // 0x18080ff42: shr r8, cl
    r8 = t261;

    // 0x18080ff45: xor r8, rbx
    r8 = t262;

    // 0x18080ff48: imul r8, rdx
    r8 = t263;

    // 0x18080ff56: mov r14, r13
    r14 = v9688;

    // 0x18080ff59: xor r14, rbx
    r14 = t264;

    // 0x18080ff5c: imul r14, rbx
    r14 = t265;

    // 0x18080ff60: mov rcx, r14
    rcx = v9752;

    // 0x18080ff63: shr rcx, 0x3c
    rcx = t266;

    // 0x18080ff67: mov r10, r14
    r10 = v9752;

    // 0x18080ff6a: shr r10, 0x20
    r10 = t267;

    // 0x18080ff6e: shr r10, cl
    r10 = t268;

    // 0x18080ff71: xor r10, r14
    r10 = t269;

    // 0x18080ff74: imul r10, rbx
    r10 = t270;

    // 0x18080ff78: xor r8, r10
    r8 = t271;

    // 0x18080ff85: xor rax, r8
    rax = t272;

    // 0x18080ff99: mov r14, r13
    r14 = v9688;

    // 0x18080ff9c: xor r14, rbx
    r14 = t273;

    // 0x18080ff9f: imul r14, rbx
    r14 = t274;

    // 0x18080ffa3: mov rcx, r14
    rcx = v9830;

    // 0x18080ffa6: shr rcx, 0x3c
    rcx = t275;

    // 0x18080ffaa: mov r8, r14
    r8 = v9830;

    // 0x18080ffad: shr r8, 0x20
    r8 = t276;

    // 0x18080ffb1: shr r8, cl
    r8 = t277;

    // 0x18080ffb4: xor r8, r14
    r8 = t278;

    // 0x18080ffb7: imul r8, rbx
    r8 = t279;

    // 0x18080ffbb: xor r8, r10
    r8 = t280;

    // 0x18080ffc8: mov r14, r13
    r14 = v9688;

    // 0x18080ffcb: xor r14, rbx
    r14 = t281;

    // 0x18080ffce: imul r14, rbx
    r14 = t282;

    // 0x18080ffd2: mov rcx, r14
    rcx = v9888;

    // 0x18080ffd5: shr rcx, 0x3c
    rcx = t283;

    // 0x18080ffd9: mov rdx, r12
    rdx = v7833;

    // 0x18080ffe0: mov r12, r14
    r12 = v9888;

    // 0x18080ffe3: shr r12, 0x20
    r12 = t284;

    // 0x18080ffe7: shr r12, cl
    r12 = t285;

    // 0x18080fff4: xor rcx, r8
    rcx = t286;

    // 0x18080fffe: xor r12, r14
    r12 = t287;

    // 0x180810001: imul r12, rbx
    r12 = t288;

    // 0x180810005: xor r12, r10
    r12 = t289;

    // 0x180810012: xor r8, r12
    r8 = t290;

    // 0x180810022: or rcx, rax
    rcx = t291;

    // 0x180810025: or rcx, r8
    rcx = t292;

    // 0x18081002d: sete al
    rax = t293;

    // 0x180810037: mov rdx, qword ptr [rdx + 0x1a0]
    rdx = v8465;

    // 0x180810048: mov r14, rdx
    r14 = v10033;

    // 0x180810052: mov rcx, r14
    rcx = v10046;

    // 0x180810059: mov r8, r14
    r8 = v10046;

    // 0x180810070: mov rax, rdx
    rax = v10033;

    // 0x18081007a: mov rcx, rax
    rcx = v10093;

    // 0x180810081: mov r14, rax
    r14 = v10093;

    // 0x1808100a3: mov rbx, rdx
    rbx = v10033;

    // 0x1808100b1: mov rcx, rbx
    rcx = v10166;

    // 0x1808100b8: mov r12, rbx
    r12 = v10166;

    // 0x1808100e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v8931;

    // 0x18081010a: mov rcx, rdx
    rcx = v10267;

    // 0x180810111: mov r12, rdx
    r12 = v10267;

    // 0x180810152: mov rsi, rax
    rsi = v10361;

    // 0x180810155: or rsi, rdx
    rsi = v10348;

    // 0x18081015f: mov rax, rcx
    rax = v10330;

    // 0x180810162: or rax, qword ptr [rbp - 0x38]
    rax = v10015;

    // 0x18081016d: or rax, rsi
    rax = v10376;

    // 0x180810170: mov rcx, rax
    rcx = v10414;

    // 0x18081017a: mov rax, qword ptr [rbp - 0xa8]
    rax = v8741;

    // 0x180810188: or rax, qword ptr [rbp - 0x90]
    rax = v10436;

    // 0x180810196: or rax, rcx
    rax = v10450;

    // 0x1808101a3: imul rcx, rax
    rcx = v10464;

    // 0x1808101be: imul rcx, rax
    rcx = v10480;

    // 0x1808101cf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7833;

    // 0x1808101e2: imul rax, qword ptr [rcx + 0xb8]
    rax = v2054;

    // 0x1808101fb: mov r11, qword ptr [rbp - 0x20]
    r11 = v9300;

    // 0x1808101ff: imul rax, r11
    rax = t294;

    // 0x180810203: add rax, qword ptr [rcx + 0x50]
    rax = t295;

    // 0x18081020e: mov rax, qword ptr [rcx]
    rax = v7835;

    // 0x180810215: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x180810220: mov rax, qword ptr [rcx + 0x80]
    rax = v7546;

    // 0x18081022b: mov rax, qword ptr [rcx + 0xc8]
    rax = v7626;

    // 0x180810247: mov rax, qword ptr [rcx + 0x120]
    rax = v7976;

    // 0x180810255: mov rax, qword ptr [rcx + 0x198]
    rax = v8350;

    // 0x180810263: mov rax, qword ptr [rcx + 0x1a8]
    rax = v8484;

    // 0x180810293: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8788;

    // 0x1808102a7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8771;

    // 0x1808102b3: add r9, rax
    r9 = v10709;

    // 0x1808102c3: mov r12, r15
    r12 = v8713;

    // 0x1808102dd: mov r14, qword ptr [rbp - 0x28]
    r14 = v8994;

    // 0x1808102e1: xor r14, rax
    r14 = t296;

    // 0x1808102e4: imul r14, rax
    r14 = t297;

    // 0x1808102e8: mov rcx, r14
    rcx = v10757;

    // 0x1808102eb: shr rcx, 0x3c
    rcx = t298;

    // 0x1808102ef: mov rdx, r14
    rdx = v10757;

    // 0x1808102f2: shr rdx, 0x20
    rdx = t299;

    // 0x1808102f6: shr rdx, cl
    rdx = t300;

    // 0x180810307: xor rdx, r14
    rdx = t301;

    // 0x18081030a: imul rdx, rax
    rdx = t302;

    // 0x18081030e: xor rdx, qword ptr [rbp - 8]
    rdx = t303;

    // 0x180810320: add r14, rdx
    r14 = t304;

    // 0x180810323: imul r14, r11
    r14 = t305;

    // 0x180810334: sub r9, r14
    r9 = t306;

    // 0x18081033b: mov rax, qword ptr [rbp - 0xd8]
    rax = v9549;

    // 0x18081034c: mov rdx, rsi
    rdx = v10874;

    // 0x180810359: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9324;

    // 0x180810360: xor rbx, rax
    rbx = v10883;

    // 0x180810367: mov rcx, rbx
    rcx = v10894;

    // 0x18081036e: mov rsi, rbx
    rsi = v10894;

    // 0x18081037b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9662;

    // 0x180810393: add r9, r14
    r9 = v10838;

    // 0x180810396: mov rax, rsi
    rax = v10945;

    // 0x180810399: sub rax, r9
    rax = t307;

    // 0x1808103a6: add rdi, rax
    rdi = t308;

    // 0x1808103ad: add rdi, r9
    rdi = v10963;

    // 0x1808103ba: xor r13, rax
    r13 = t309;

    // 0x1808103bd: imul r13, rax
    r13 = t310;

    // 0x1808103c1: mov rcx, r13
    rcx = v11012;

    // 0x1808103c4: shr rcx, 0x3c
    rcx = t311;

    // 0x1808103c8: mov r9, r13
    r9 = v11012;

    // 0x1808103cb: shr r9, 0x20
    r9 = t312;

    // 0x1808103cf: shr r9, cl
    r9 = t313;

    // 0x1808103d2: xor r9, r13
    r9 = t314;

    // 0x1808103d5: imul r9, rax
    r9 = t315;

    // 0x1808103d9: xor r9, r10
    r9 = t316;

    // 0x1808103e6: sub rdx, rdi
    rdx = t317;

    // 0x1808103ee: sub r9, rdi
    r9 = t318;

    // 0x1808103f1: sub r9, rdx
    r9 = v11073;

    // 0x1808103fe: mov r10, qword ptr [rbp - 0x80]
    r10 = v10033;

    // 0x180810409: mov rcx, r10
    rcx = v11100;

    // 0x180810410: mov rsi, r10
    rsi = v11100;

    // 0x180810424: add rcx, r9
    rcx = t319;

    // 0x18081043e: add rax, rdi
    rax = v10995;

    // 0x180810441: sub rsi, rdi
    rsi = t320;

    // 0x180810444: sub rsi, rdx
    rsi = v11182;

    // 0x180810447: sub rsi, rcx
    rsi = v11190;

    // 0x180810454: sub rcx, rax
    rcx = t321;

    // 0x180810457: mov r9, qword ptr [rbp - 0x68]
    r9 = v10361;

    // 0x18081045f: sub rsi, rcx
    rsi = v11198;

    // 0x18081046c: add rdx, rsi
    rdx = t322;

    // 0x18081046f: add rax, qword ptr [rbp - 0x78]
    rax = t323;

    // 0x180810473: add rax, rcx
    rax = v11240;

    // 0x180810480: add r10, rax
    r10 = t324;

    // 0x180810483: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10330;

    // 0x18081048b: add r10, rdx
    r10 = v11258;

    // 0x1808104ba: mov rax, qword ptr [rbp - 0xb0]
    rax = v10568;

    // 0x1808104c1: imul rdx, rax
    rdx = t325;

    // 0x1808104c5: lea rsi, [r8 + rax]
    rsi = t326;

    // 0x1808104c9: mov rax, r15
    rax = v10842;

    // 0x1808104cc: mov r14, qword ptr [rbp - 0x20]
    r14 = v9300;

    // 0x1808104d0: or rax, r14
    rax = v11330;

    // 0x1808104d3: imul rax, rsi
    rax = t327;

    // 0x1808104d7: add rdx, r8
    rdx = t328;

    // 0x1808104da: sub rdx, rax
    rdx = t329;

    // 0x1808104e1: sub rsi, rax
    rsi = t330;

    // 0x1808104e4: sub rsi, rdx
    rsi = v11363;

    // 0x180810500: add rax, rbx
    rax = t331;

    // 0x180810503: add rax, rdx
    rax = v11404;

    // 0x180810506: add rax, rsi
    rax = v11412;

    // 0x180810509: mov r13, qword ptr [rbp - 0xf0]
    r13 = v9970;

    // 0x180810510: or r13, qword ptr [rbp - 0xf8]
    r13 = t332;

    // 0x18081051c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8994;

    // 0x180810520: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10661;

    // 0x180810527: sub rsi, r12
    rsi = v11441;

    // 0x18081052a: mov rdx, rdi
    rdx = v11266;

    // 0x18081052d: or rdx, r9
    rdx = v11216;

    // 0x180810535: or r13, qword ptr [rbp - 0x100]
    r13 = t333;

    // 0x18081053c: mov r13, qword ptr [rbp - 0x60]
    r13 = v7833;

    // 0x180810548: setne al
    rax = t334;

    // 0x18081054b: or al, bl
    rax = t335;

    // 0x18081054d: and al, cl
    rax = t336;

    // 0x180810555: movzx eax, al
    rax = t337;

    // 0x18081055a: or rax, rdx
    rax = v11455;

    // 0x180810561: add rax, r12
    rax = v11443;

    // 0x180810568: mov r9, qword ptr [rbp - 0xe0]
    r9 = v10376;

    // 0x18081056f: or r9, r15
    r9 = v10842;

    // 0x180810572: or r9, r11
    r9 = v10927;

    // 0x180810575: or r9, qword ptr [rbp - 0xe8]
    r9 = v10396;

    // 0x18081057c: mov r13, qword ptr [rbp - 0xc8]
    r13 = v10607;

    // 0x18081058e: or r9, r14
    r9 = v11330;

    // 0x18081059f: imul rdi, r14
    rdi = t338;

    // 0x1808105a3: mov r9, qword ptr [rbp - 0x18]
    r9 = v10348;

    // 0x1808105a7: or r14, r9
    r14 = v11330;

    // 0x1808105aa: or r14, r15
    r14 = v11642;

    // 0x1808105b7: mov rax, qword ptr [rbp - 0x78]
    rax = v10555;

    // 0x1808105bb: add r8, rax
    r8 = t339;

    // 0x1808105cc: add rsi, rdi
    rsi = t340;

    // 0x1808105dd: sub r15, r8
    r15 = v11686;

    // 0x1808105e0: mov r10, r11
    r10 = v10927;

    // 0x1808105e7: mov rdx, qword ptr [rbp - 8]
    rdx = v10810;

    // 0x1808105eb: add rdx, rax
    rdx = t341;

    // 0x1808105fc: sub r12, rdx
    r12 = t342;

    // 0x180810603: sub rdi, rsi
    rdi = v11636;

    // 0x180810610: add rax, rdi
    rax = t343;

    // 0x18081061b: mov r11, qword ptr [rbp - 0x38]
    r11 = v10015;

    // 0x18081061f: or r10, r11
    r10 = v11770;

    // 0x180810622: or r14, r10
    r14 = v11649;

    // 0x180810625: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10581;

    // 0x180810629: mov r10, rbx
    r10 = v11786;

    // 0x18081062c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10033;

    // 0x180810630: sub rbx, rcx
    rbx = t344;

    // 0x18081063d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10646;

    // 0x180810651: imul rbx, rdx
    rbx = v11792;

    // 0x180810655: add rbx, rcx
    rbx = t345;

    // 0x180810662: imul rax, rbx
    rax = t346;

    // 0x180810666: sub r10, r13
    r10 = t347;

    // 0x180810669: imul r14, r10
    r14 = t348;

    // 0x18081066d: sub rax, r13
    rax = t349;

    // 0x180810670: sub rax, r14
    rax = t350;

    // 0x180810678: sub r10, rax
    r10 = v11855;

    // 0x18081067b: sub r10, r14
    r10 = t351;

    // 0x18081067e: add r14, r13
    r14 = t352;

    // 0x180810681: add r14, rax
    r14 = v11903;

    // 0x180810689: add r14, r10
    r14 = v11911;

    // 0x18081068c: mov r13, qword ptr [rbp - 0x60]
    r13 = v7833;

    // 0x180810697: mov rax, qword ptr [rbp - 0x128]
    rax = v10498;

    // 0x1808106a5: mov rax, qword ptr [rbp - 0x120]
    rax = v10513;

    // 0x1808106b3: mov rax, qword ptr [rbp - 0x118]
    rax = v10594;

    // 0x1808106ba: mov r10, qword ptr [rbp - 0x110]
    r10 = v10620;

    // 0x1808106c1: sub rax, r10
    rax = t353;

    // 0x1808106c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11616;

    // 0x1808106c8: imul rcx, rax
    rcx = t354;

    // 0x1808106cc: add rcx, r10
    rcx = t355;

    // 0x1808106d6: mov rax, qword ptr [rbp - 0x28]
    rax = v11601;

    // 0x1808106da: add rax, qword ptr [rbp - 0x30]
    rax = v11385;

    // 0x1808106e5: mov rax, qword ptr [rbp - 0xa8]
    rax = v8741;

    // 0x1808106ec: or rax, r9
    rax = v12028;

    // 0x1808106f6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9567;

    // 0x180810704: or rcx, rax
    rcx = v12046;

    // 0x180810715: mov r14, qword ptr [rbp - 0x98]
    r14 = v9324;

    // 0x180810720: or rcx, r11
    rcx = v12053;

    // 0x180810731: mov r11, rcx
    r11 = v12077;

    // 0x180810738: add r11, r9
    r11 = v12066;

    // 0x18081073b: mov r9, r14
    r9 = v12064;

    // 0x18081073e: mov rbx, qword ptr [rbp - 0x130]
    rbx = v10633;

    // 0x180810745: sub r9, rbx
    r9 = t356;

    // 0x180810748: imul r9, rdx
    r9 = v12101;

    // 0x180810750: add r9, rbx
    r9 = t357;

    // 0x18081075d: imul rax, r9
    rax = t358;

    // 0x180810769: add rax, r9
    rax = v12127;

    // 0x180810770: add rax, rcx
    rax = v12137;

    // 0x180810773: mov r10, qword ptr [rbp - 0x68]
    r10 = v10361;

    // 0x18081077b: sub r14, rax
    r14 = v12145;

    // 0x18081077e: add r14, rcx
    r14 = v12113;

    // 0x180810781: add rax, r11
    rax = v12089;

    // 0x180810784: mov r11, qword ptr [rbp - 0x70]
    r11 = v10330;

    // 0x18081078c: add rax, r14
    rax = v12189;

    // 0x180810796: add r15, r8
    r15 = v11668;

    // 0x180810799: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10945;

    // 0x18081079d: mov r14, qword ptr [rbp - 0x40]
    r14 = v11150;

    // 0x1808107a4: mov rax, qword ptr [rbp - 0x78]
    rax = v10555;

    // 0x1808107a8: add rcx, rax
    rcx = t359;

    // 0x1808107af: sub rax, r15
    rax = v12232;

    // 0x1808107bc: add r8, rax
    r8 = t360;

    // 0x1808107bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10348;

    // 0x1808107c7: sub rax, r8
    rax = v12253;

    // 0x1808107d4: add r9, rax
    r9 = t361;

    // 0x1808107db: sub rbx, r15
    rbx = v12099;

    // 0x1808107de: sub rbx, r8
    rbx = v12299;

    // 0x1808107e1: sub rbx, r9
    rbx = v12307;

    // 0x1808107ee: add rax, rbx
    rax = t362;

    // 0x1808107f1: add r8, r15
    r8 = v12212;

    // 0x1808107f4: add r8, r9
    r8 = v12295;

    // 0x180810801: add rcx, r8
    rcx = v12349;

    // 0x180810804: mov r9, r11
    r9 = v12187;

    // 0x18081080b: add rcx, rax
    rcx = v12351;

    // 0x180810815: mov rax, qword ptr [rbp - 0x80]
    rax = v10033;

    // 0x180810819: mov r8, qword ptr [rbp - 8]
    r8 = v11704;

    // 0x18081081d: sub rax, r8
    rax = t363;

    // 0x180810820: sub rax, r12
    rax = v12388;

    // 0x180810823: mov rcx, rax
    rcx = v12396;

    // 0x180810830: add rax, rcx
    rax = t364;

    // 0x180810833: add r12, r8
    r12 = v12386;

    // 0x180810840: add rcx, r12
    rcx = t365;

    // 0x180810847: add rcx, rax
    rcx = v12426;

    // 0x180810851: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11804;

    // 0x180810863: add rax, rcx
    rax = v12463;

    // 0x180810884: add rcx, qword ptr [rbp - 0x10]
    rcx = t366;

    // 0x18081088c: add rcx, rax
    rcx = v12496;

    // 0x180810896: mov r11, qword ptr [rbp - 0x20]
    r11 = v11755;

    // 0x18081089a: sub rdi, r11
    rdi = v11737;

    // 0x1808108a7: add rax, rdi
    rax = t367;

    // 0x1808108ae: sub rdi, rax
    rdi = v12529;

    // 0x1808108bb: add rcx, rdi
    rcx = t368;

    // 0x1808108c3: sub rdi, rcx
    rdi = v12551;

    // 0x1808108d0: add rdx, rdi
    rdx = t369;

    // 0x1808108d7: sub rdi, rdx
    rdi = v12573;

    // 0x1808108e4: add r8, rdi
    r8 = t370;

    // 0x1808108eb: add rsi, qword ptr [rbp - 0x138]
    rsi = v10536;

    // 0x1808108f2: add rsi, r11
    rsi = v12617;

    // 0x1808108f5: add rsi, rax
    rsi = v12625;

    // 0x1808108f8: add rsi, rcx
    rsi = v12633;

    // 0x1808108fb: add rsi, rdx
    rsi = v12641;

    // 0x1808108fe: add rsi, r8
    rsi = v12649;

    // 0x18081090b: add rax, rsi
    rax = t371;

    // 0x18081090e: add rax, qword ptr [rbp - 0x48]
    rax = t372;

    // 0x180810912: mov r12, r13
    r12 = v11931;

    // 0x18081091c: pop rbp
    rbp = v8684;

    // 0x1803a6ced: mov rsp, r12
    rsp = v12683;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7848;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11420;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11549;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11923;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11944;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11957;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11988;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7702;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12009;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7976;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12193;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v12717;

    // 0x180019c53: mov rbp, rdx
    rbp = v12727;

    // 0x180019c56: mov rsi, rcx
    rsi = v12725;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v10738;

    // 0x180019c6b: mov rdi, r9
    rdi = v12739;

    // 0x180019c6e: imul rdi, rdx
    rdi = t373;

    // 0x180019c72: mov r8, rdi
    r8 = v12905;

    // 0x180019c75: shr r8, 0x20
    r8 = t374;

    // 0x180019c79: mov rcx, rdi
    rcx = v12905;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t375;

    // 0x180019c80: shr r8, cl
    r8 = t376;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v12944;

    // 0x180019c97: sub rcx, r12
    rcx = v12946;

    // 0x180019ca3: xor rdi, r8
    rdi = t377;

    // 0x180019ca6: imul rdi, rdx
    rdi = t378;

    // 0x180019caa: xor rdi, r9
    rdi = t379;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v12942;

    // 0x180019cb8: sub rcx, r13
    rcx = v12996;

    // 0x180019cc4: sub rax, r13
    rax = v12944;

    // 0x180019cd1: imul rcx, rdi
    rcx = t380;

    // 0x180019cdf: xor r15, rcx
    r15 = t381;

    // 0x180019ce7: mov rbp, rax
    rbp = v13019;

    // 0x180019cea: mov ecx, r15d
    rcx = t382;

    // 0x180019cfa: imul rcx, rdi
    rcx = t383;

    // 0x180019d08: xor rdx, rcx
    rdx = t384;

    // 0x180019d0b: mov rcx, rdx
    rcx = v13073;

    // 0x180019d0e: xor rcx, rbp
    rcx = v13080;

    // 0x180019d11: add rbp, rax
    rbp = v13019;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v13017;

    // 0x180019d23: cmova rbp, rdx
    rbp = t385;

    // 0x180019d31: imul rax, rdi
    rax = t386;

    // 0x180019d44: xor rcx, r9
    rcx = t387;

    // 0x180019d47: xor rcx, rax
    rcx = t388;

    // 0x180019d54: imul rax, rdi
    rax = t389;

    // 0x180019d5f: sub r8, rax
    r8 = t390;

    // 0x180019d62: mov rdx, rbp
    rdx = v13126;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t398;
    *(uint8_t*)0x7fff001fee7e = t399;
    *(uint8_t*)0x7fff001fee7d = t400;
    *(uint8_t*)0x7fff001fee7c = t401;
    *(uint8_t*)0x7fff001fee7b = t402;
    *(uint8_t*)0x7fff001fee7a = t403;
    *(uint8_t*)0x7fff001fee79 = t404;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t412;
    *(uint8_t*)0x7fff001feebe = t413;
    *(uint8_t*)0x7fff001feebd = t414;
    *(uint8_t*)0x7fff001feebc = t415;
    *(uint8_t*)0x7fff001feebb = t416;
    *(uint8_t*)0x7fff001feeba = t417;
    *(uint8_t*)0x7fff001feeb9 = t418;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t419;
    *(uint8_t*)0x7fff001feec6 = t420;
    *(uint8_t*)0x7fff001feec5 = t421;
    *(uint8_t*)0x7fff001feec4 = t422;
    *(uint8_t*)0x7fff001feec3 = t423;
    *(uint8_t*)0x7fff001feec2 = t424;
    *(uint8_t*)0x7fff001feec1 = t425;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t426;
    *(uint8_t*)0x7fff001feee6 = t427;
    *(uint8_t*)0x7fff001feee5 = t428;
    *(uint8_t*)0x7fff001feee4 = t429;
    *(uint8_t*)0x7fff001feee3 = t430;
    *(uint8_t*)0x7fff001feee2 = t431;
    *(uint8_t*)0x7fff001feee1 = t432;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t433;
    *(uint8_t*)0x7fff001feefe = t434;
    *(uint8_t*)0x7fff001feefd = t435;
    *(uint8_t*)0x7fff001feefc = t436;
    *(uint8_t*)0x7fff001feefb = t437;
    *(uint8_t*)0x7fff001feefa = t438;
    *(uint8_t*)0x7fff001feef9 = t439;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t440;
    *(uint8_t*)0x7fff001fef0e = t441;
    *(uint8_t*)0x7fff001fef0d = t442;
    *(uint8_t*)0x7fff001fef0c = t443;
    *(uint8_t*)0x7fff001fef0b = t444;
    *(uint8_t*)0x7fff001fef0a = t445;
    *(uint8_t*)0x7fff001fef09 = t446;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t447;
    *(uint8_t*)0x7fff001fef36 = t448;
    *(uint8_t*)0x7fff001fef35 = t449;
    *(uint8_t*)0x7fff001fef34 = t450;
    *(uint8_t*)0x7fff001fef33 = t451;
    *(uint8_t*)0x7fff001fef32 = t452;
    *(uint8_t*)0x7fff001fef31 = t453;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t461;
    *(uint8_t*)0x7fff001fef7e = t462;
    *(uint8_t*)0x7fff001fef7d = t463;
    *(uint8_t*)0x7fff001fef7c = t464;
    *(uint8_t*)0x7fff001fef7b = t465;
    *(uint8_t*)0x7fff001fef7a = t466;
    *(uint8_t*)0x7fff001fef79 = t467;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t468;
    *(uint8_t*)0x7fff001fefbe = t469;
    *(uint8_t*)0x7fff001fefbd = t470;
    *(uint8_t*)0x7fff001fefbc = t471;
    *(uint8_t*)0x7fff001fefbb = t472;
    *(uint8_t*)0x7fff001fefba = t473;
    *(uint8_t*)0x7fff001fefb9 = t474;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180403f7c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181667132: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181667143: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ce69fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ce6a20: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x180ce6a31: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcb64782b35c70297;

    // 0x180ce6a44: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcb64782b35c70298;

    // 0x180ce6a4e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x180ce6a6c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x180ce6a70: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180ce6a7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x180ce6b0c: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2925;

    // 0x180ce6b32: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2980;

    // 0x180ce6b85: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce6b95: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3230;

    // 0x180ce6bcf: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3298;

    // 0x180ce6bde: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t475;
    *(uint8_t*)0x7fff001fecee = t476;
    *(uint8_t*)0x7fff001feced = t477;
    *(uint8_t*)0x7fff001fecec = t478;
    *(uint8_t*)0x7fff001feceb = t479;
    *(uint8_t*)0x7fff001fecea = t480;
    *(uint8_t*)0x7fff001fece9 = t481;
    *(uint64_t*)0x7fff001fece8 = v3315;

    // 0x180ce6bf2: lea edx, [r10 + rsi]
    *(bytes<0>*)<sym> = t482;

    // 0x180ce6bfb: and edx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x180ce6c07: cmp edx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x180ce6c0d: lea esi, [r8 + r11]
    *(bytes<0>*)<sym> = t485;

    // 0x180ce6c24: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t486;

    // 0x180ce6c2d: and ebx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x180ce6c34: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3429;

    // 0x180ce6c3d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t488;
    *(uint8_t*)0x7fff001fed16 = t489;
    *(uint8_t*)0x7fff001fed15 = t490;
    *(uint8_t*)0x7fff001fed14 = t491;
    *(uint8_t*)0x7fff001fed13 = t492;
    *(uint8_t*)0x7fff001fed12 = t493;
    *(uint8_t*)0x7fff001fed11 = t494;
    *(uint64_t*)0x7fff001fed10 = v3442;

    // 0x180ce6c49: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3455;

    // 0x180ce6c55: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t495;
    *(uint8_t*)0x7fff001fedbe = t496;
    *(uint8_t*)0x7fff001fedbd = t497;
    *(uint8_t*)0x7fff001fedbc = t498;
    *(uint8_t*)0x7fff001fedbb = t499;
    *(uint8_t*)0x7fff001fedba = t500;
    *(uint8_t*)0x7fff001fedb9 = t501;
    *(uint64_t*)0x7fff001fedb8 = v3468;

    // 0x180ce6c61: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t502;
    *(uint8_t*)0x7fff001fed7e = t503;
    *(uint8_t*)0x7fff001fed7d = t504;
    *(uint8_t*)0x7fff001fed7c = t505;
    *(uint8_t*)0x7fff001fed7b = t506;
    *(uint8_t*)0x7fff001fed7a = t507;
    *(uint8_t*)0x7fff001fed79 = t508;
    *(uint64_t*)0x7fff001fed78 = v3481;

    // 0x180ce6c78: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t509;
    *(uint8_t*)0x7fff001fed0e = t510;
    *(uint8_t*)0x7fff001fed0d = t511;
    *(uint8_t*)0x7fff001fed0c = t512;
    *(uint8_t*)0x7fff001fed0b = t513;
    *(uint8_t*)0x7fff001fed0a = t514;
    *(uint8_t*)0x7fff001fed09 = t515;
    *(uint64_t*)0x7fff001fed08 = v3496;

    // 0x180ce6c87: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t516;
    *(uint8_t*)0x7fff001fed06 = t517;
    *(uint8_t*)0x7fff001fed05 = t518;
    *(uint8_t*)0x7fff001fed04 = t519;
    *(uint8_t*)0x7fff001fed03 = t520;
    *(uint8_t*)0x7fff001fed02 = t521;
    *(uint8_t*)0x7fff001fed01 = t522;
    *(uint64_t*)0x7fff001fed00 = v3509;

    // 0x180ce6c96: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t523;
    *(uint8_t*)0x7fff001fecfe = t524;
    *(uint8_t*)0x7fff001fecfd = t525;
    *(uint8_t*)0x7fff001fecfc = t526;
    *(uint8_t*)0x7fff001fecfb = t527;
    *(uint8_t*)0x7fff001fecfa = t528;
    *(uint8_t*)0x7fff001fecf9 = t529;
    *(uint64_t*)0x7fff001fecf8 = v3522;

    // 0x180ce6ca1: add ebx, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x180ce6cb2: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180ce6d27: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3535;

    // 0x180ce6d5a: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3678;

    // 0x180ce6db4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x81c8c15f1788efdb;

    // 0x180ce6dc2: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3891;

    // 0x180ce6dd5: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t531;

    // 0x180ce6de6: and eax, edx
    *(bytes<0>*)<sym> = t532;

    // 0x180ce6dea: cmp eax, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x180ce6def: add r11d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x180ce6dfe: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t535;

    // 0x180ce6e08: and ecx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x180ce6e0a: add ecx, r13d
    *(bytes<0>*)<sym> = t537;

    // 0x180ce6ec4: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4091;

    // 0x180ce6f3f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce6f5b: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4383;

    // 0x180ce6f87: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4422;

    // 0x180ce6f8f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4441;

    // 0x180ce6fb3: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v4456;

    // 0x180ce6fc1: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4377;

    // 0x180ce6fcf: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce6fd8: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce7005: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce700e: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce7022: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce70b5: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4899;

    // 0x180ce70f8: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4979;

    // 0x180ce7143: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5073;

    // 0x180ce7154: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5095;

    // 0x180ce71d9: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5261;

    // 0x180ce7264: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5426;

    // 0x180ce72c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x50dc6fd24874d9bb;

    // 0x180ce72d4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5545;

    // 0x180ce7307: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5621;

    // 0x180ce7315: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5642;

    // 0x180ce731c: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v5661;

    // 0x180ce7350: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v5696;

    // 0x180ce7360: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t545;

    // 0x180ce7366: and ecx, 0x1fffff
    *(bytes<0>*)<sym> = t546;

    // 0x180ce736c: cmp ecx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x180ce7372: dec esi
    *(bytes<0>*)<sym> = t548;

    // 0x180ce7374: shr esi, 0xa
    *(bytes<0>*)<sym> = t549;

    // 0x180ce7377: and esi, 1
    *(bytes<0>*)<sym> = t550;

    // 0x180ce737e: mov edx, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x180ce73f5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t552;
    *(uint8_t*)0x7fff001fed96 = t553;
    *(uint8_t*)0x7fff001fed95 = t554;
    *(uint8_t*)0x7fff001fed94 = t555;
    *(uint8_t*)0x7fff001fed93 = t556;
    *(uint8_t*)0x7fff001fed92 = t557;
    *(uint8_t*)0x7fff001fed91 = t558;
    *(uint64_t*)0x7fff001fed90 = v5805;

    // 0x180ce74a2: mov ecx, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x180ce74b8: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6169;

    // 0x180ce74c2: movzx eax, cl
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x180ce74c5: and eax, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x180ce74c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t562;
    *(uint8_t*)0x7fff001fed66 = t563;
    *(uint8_t*)0x7fff001fed65 = t564;
    *(uint8_t*)0x7fff001fed64 = t565;
    *(uint8_t*)0x7fff001fed63 = t566;
    *(uint8_t*)0x7fff001fed62 = t567;
    *(uint8_t*)0x7fff001fed61 = t568;
    *(uint64_t*)0x7fff001fed60 = v6201;

    // 0x180ce74fb: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6255;

    // 0x180ce755a: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6366;

    // 0x180ce7565: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6386;

    // 0x180ce7688: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6719;

    // 0x180ce76d1: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6821;

    // 0x180ce7711: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6768;

    // 0x180ce771c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t569;
    *(uint8_t*)0x7fff001fee1e = t570;
    *(uint8_t*)0x7fff001fee1d = t571;
    *(uint8_t*)0x7fff001fee1c = t572;
    *(uint8_t*)0x7fff001fee1b = t573;
    *(uint8_t*)0x7fff001fee1a = t574;
    *(uint8_t*)0x7fff001fee19 = t575;
    *(uint64_t*)0x7fff001fee18 = v6956;

    // 0x180ce7738: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v6979;

    // 0x180ce776b: lea eax, [r15 + 1]
    *(bytes<0>*)<sym> = t583;

    // 0x180ce7773: and edi, eax
    *(bytes<0>*)<sym> = t584;

    // 0x180ce7796: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v7081;

    // 0x180ce77be: mov eax, esi
    *(bytes<0>*)<sym> = t592;

    // 0x180ce77c0: or eax, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x180ce77c5: cmp r9, r10
    *(bytes<0>*)<sym> = t594;

    // 0x180ce77ce: cmp r11, r10
    *(bytes<0>*)<sym> = t595;

    // 0x180ce77d8: cmp r8, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x180ce77db: adc r9d, eax
    *(bytes<0>*)<sym> = t597;

    // 0x180ce77de: add esi, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x180ce77e1: cmp r8, r11
    *(bytes<0>*)<sym> = t599;

    // 0x180ce77e4: adc esi, edx
    *(bytes<0>*)<sym> = t600;

    // 0x180ce77fc: sub esi, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x180ce7822: mov edx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x180ce7828: shr eax, 2
    *(bytes<0>*)<sym> = t603;

    // 0x180ce782e: cmp rcx, rdx
    *(bytes<0>*)<sym> = t604;

    // 0x180ce7831: adc eax, 0
    *(bytes<0>*)<sym> = t605;

    // 0x180ce787a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7459;

    // 0x180ce7885: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t606;
    *(uint8_t*)0x7fff001fedbe = t607;
    *(uint8_t*)0x7fff001fedbd = t608;
    *(uint8_t*)0x7fff001fedbc = t609;
    *(uint8_t*)0x7fff001fedbb = t610;
    *(uint8_t*)0x7fff001fedba = t611;
    *(uint8_t*)0x7fff001fedb9 = t612;
    *(uint64_t*)0x7fff001fedb8 = v7481;

    // 0x180ce7972: shl edx, 0xf
    *(bytes<0>*)<sym> = t613;

    // 0x180ce79a1: cmp rsi, rdx
    *(bytes<0>*)<sym> = t614;

    // 0x180ce79a7: cmp r8, rdx
    *(bytes<0>*)<sym> = t615;

    // 0x180ce79aa: adc ebx, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x180ce79b1: cmp rsi, rdi
    *(bytes<0>*)<sym> = t617;

    // 0x180ce79bf: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t618;
    *(uint8_t*)0x7fff001fee46 = t619;
    *(uint8_t*)0x7fff001fee45 = t620;
    *(uint8_t*)0x7fff001fee44 = t621;
    *(uint8_t*)0x7fff001fee43 = t622;
    *(uint8_t*)0x7fff001fee42 = t623;
    *(uint8_t*)0x7fff001fee41 = t624;
    *(uint64_t*)0x7fff001fee40 = v7835;

    // 0x180ce79c7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t625;
    *(uint8_t*)0x7fff001fee4e = t626;
    *(uint8_t*)0x7fff001fee4d = t627;
    *(uint8_t*)0x7fff001fee4c = t628;
    *(uint8_t*)0x7fff001fee4b = t629;
    *(uint8_t*)0x7fff001fee4a = t630;
    *(uint8_t*)0x7fff001fee49 = t631;
    *(uint64_t*)0x7fff001fee48 = v7848;

    // 0x180ce79d0: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v7861;

    // 0x180ce79d5: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t639;
    *(uint8_t*)0x7fff001feec6 = t640;
    *(uint8_t*)0x7fff001feec5 = t641;
    *(uint8_t*)0x7fff001feec4 = t642;
    *(uint8_t*)0x7fff001feec3 = t643;
    *(uint8_t*)0x7fff001feec2 = t644;
    *(uint8_t*)0x7fff001feec1 = t645;
    *(uint64_t*)0x7fff001feec0 = v7546;

    // 0x180ce79dd: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t646;
    *(uint8_t*)0x7fff001fef0e = t647;
    *(uint8_t*)0x7fff001fef0d = t648;
    *(uint8_t*)0x7fff001fef0c = t649;
    *(uint8_t*)0x7fff001fef0b = t650;
    *(uint8_t*)0x7fff001fef0a = t651;
    *(uint8_t*)0x7fff001fef09 = t652;
    *(uint64_t*)0x7fff001fef08 = v7626;

    // 0x180ce79e5: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t653;
    *(uint8_t*)0x7fff001fef36 = t654;
    *(uint8_t*)0x7fff001fef35 = t655;
    *(uint8_t*)0x7fff001fef34 = t656;
    *(uint8_t*)0x7fff001fef33 = t657;
    *(uint8_t*)0x7fff001fef32 = t658;
    *(uint8_t*)0x7fff001fef31 = t659;
    *(uint64_t*)0x7fff001fef30 = v7702;

    // 0x180ce79ed: adc r15d, 0
    *(bytes<0>*)<sym> = t660;

    // 0x180ce79f1: add r15d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x180ce7a1b: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v7976;

    // 0x180ce7ae8: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8157;

    // 0x180ce7b86: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v8350;

    // 0x180ce7bf2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8465;

    // 0x180ce7c04: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8484;

    // 0x180ce7c10: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8497;

    // 0x18080fbe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t676;
    *(uint8_t*)0x7fff001fee36 = t677;
    *(uint8_t*)0x7fff001fee35 = t678;
    *(uint8_t*)0x7fff001fee34 = t679;
    *(uint8_t*)0x7fff001fee33 = t680;
    *(uint8_t*)0x7fff001fee32 = t681;
    *(uint8_t*)0x7fff001fee31 = t682;
    *(uint64_t*)0x7fff001fee30 = v8684;

    // 0x18080fc1d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcb5f7a87c1ba52db;

    // 0x18080fc23: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8741;

    // 0x18080fc36: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcb5f7a87c1ba52dc;

    // 0x18080fc3f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8771;

    // 0x18080fc4d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8788;

    // 0x18080fc51: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8711;

    // 0x18080fc76: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f2fc2338788a359;

    // 0x18080fc8a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x9f2fc2338788a35a;

    // 0x18080fcc1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x473e7f5652270212;

    // 0x18080fcc7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8931;

    // 0x18080fd64: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t683;
    *(uint8_t*)0x7fff001fee0e = t684;
    *(uint8_t*)0x7fff001fee0d = t685;
    *(uint8_t*)0x7fff001fee0c = t686;
    *(uint8_t*)0x7fff001fee0b = t687;
    *(uint8_t*)0x7fff001fee0a = t688;
    *(uint8_t*)0x7fff001fee09 = t689;
    *(uint64_t*)0x7fff001fee08 = v8994;

    // 0x18080fd8a: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t690;
    *(uint8_t*)0x7fff001fee2e = t691;
    *(uint8_t*)0x7fff001fee2d = t692;
    *(uint8_t*)0x7fff001fee2c = t693;
    *(uint8_t*)0x7fff001fee2b = t694;
    *(uint8_t*)0x7fff001fee2a = t695;
    *(uint8_t*)0x7fff001fee29 = t696;
    *(uint64_t*)0x7fff001fee28 = v9109;

    // 0x18080fddc: cmp r8, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x18080fde7: and ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x18080fde9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t699;
    *(uint8_t*)0x7fff001fee16 = t700;
    *(uint8_t*)0x7fff001fee15 = t701;
    *(uint8_t*)0x7fff001fee14 = t702;
    *(uint8_t*)0x7fff001fee13 = t703;
    *(uint8_t*)0x7fff001fee12 = t704;
    *(uint8_t*)0x7fff001fee11 = t705;
    *(uint64_t*)0x7fff001fee10 = v9300;

    // 0x18080fe62: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9440;

    // 0x18080fe69: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9458;

    // 0x18080fe7a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9324;

    // 0x18080feb5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb;
    *(uint8_t*)0x7fff001fed5e = 0x3f;
    *(uint8_t*)0x7fff001fed5d = 0xda;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0xb6;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v9549;

    // 0x18080febf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9567;

    // 0x18080ff03: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x93a4418376ac5d56;

    // 0x18080ff0a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9662;

    // 0x18080ff14: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9675;

    // 0x18080ff88: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t706;
    *(uint8_t*)0x7fff001fed3e = t707;
    *(uint8_t*)0x7fff001fed3d = t708;
    *(uint8_t*)0x7fff001fed3c = t709;
    *(uint8_t*)0x7fff001fed3b = t710;
    *(uint8_t*)0x7fff001fed3a = t711;
    *(uint8_t*)0x7fff001fed39 = t712;
    *(uint64_t*)0x7fff001fed38 = v9801;

    // 0x18080ffdc: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7833;

    // 0x18080fff7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t713;
    *(uint8_t*)0x7fff001fed36 = t714;
    *(uint8_t*)0x7fff001fed35 = t715;
    *(uint8_t*)0x7fff001fed34 = t716;
    *(uint8_t*)0x7fff001fed33 = t717;
    *(uint8_t*)0x7fff001fed32 = t718;
    *(uint8_t*)0x7fff001fed31 = t719;
    *(uint64_t*)0x7fff001fed30 = v9932;

    // 0x180810015: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t720;
    *(uint8_t*)0x7fff001fed46 = t721;
    *(uint8_t*)0x7fff001fed45 = t722;
    *(uint8_t*)0x7fff001fed44 = t723;
    *(uint8_t*)0x7fff001fed43 = t724;
    *(uint8_t*)0x7fff001fed42 = t725;
    *(uint8_t*)0x7fff001fed41 = t726;
    *(uint64_t*)0x7fff001fed40 = v9970;

    // 0x180810033: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10015;

    // 0x1808100a6: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x22;
    *(uint8_t*)0x7fff001fedb6 = 0x99;
    *(uint8_t*)0x7fff001fedb5 = 0xcd;
    *(uint8_t*)0x7fff001fedb4 = 0xf3;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0x80;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v10033;

    // 0x18081012f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe698669ca25c66e;

    // 0x18081013f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10330;

    // 0x180810147: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10348;

    // 0x18081014e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10361;

    // 0x180810158: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10376;

    // 0x180810166: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10396;

    // 0x180810173: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10414;

    // 0x1808101db: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10498;

    // 0x1808101ea: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t727;
    *(uint8_t*)0x7fff001fed16 = t728;
    *(uint8_t*)0x7fff001fed15 = t729;
    *(uint8_t*)0x7fff001fed14 = t730;
    *(uint8_t*)0x7fff001fed13 = t731;
    *(uint8_t*)0x7fff001fed12 = t732;
    *(uint8_t*)0x7fff001fed11 = t733;
    *(uint64_t*)0x7fff001fed10 = v10513;

    // 0x180810207: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t734;
    *(uint8_t*)0x7fff001fecfe = t735;
    *(uint8_t*)0x7fff001fecfd = t736;
    *(uint8_t*)0x7fff001fecfc = t737;
    *(uint8_t*)0x7fff001fecfb = t738;
    *(uint8_t*)0x7fff001fecfa = t739;
    *(uint8_t*)0x7fff001fecf9 = t740;
    *(uint64_t*)0x7fff001fecf8 = v10536;

    // 0x180810211: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t741;
    *(uint8_t*)0x7fff001fedbe = t742;
    *(uint8_t*)0x7fff001fedbd = t743;
    *(uint8_t*)0x7fff001fedbc = t744;
    *(uint8_t*)0x7fff001fedbb = t745;
    *(uint8_t*)0x7fff001fedba = t746;
    *(uint8_t*)0x7fff001fedb9 = t747;
    *(uint64_t*)0x7fff001fedb8 = v10555;

    // 0x180810219: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t748;
    *(uint8_t*)0x7fff001fed86 = t749;
    *(uint8_t*)0x7fff001fed85 = t750;
    *(uint8_t*)0x7fff001fed84 = t751;
    *(uint8_t*)0x7fff001fed83 = t752;
    *(uint8_t*)0x7fff001fed82 = t753;
    *(uint8_t*)0x7fff001fed81 = t754;
    *(uint64_t*)0x7fff001fed80 = v10568;

    // 0x180810227: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t755;
    *(uint8_t*)0x7fff001fede6 = t756;
    *(uint8_t*)0x7fff001fede5 = t757;
    *(uint8_t*)0x7fff001fede4 = t758;
    *(uint8_t*)0x7fff001fede3 = t759;
    *(uint8_t*)0x7fff001fede2 = t760;
    *(uint8_t*)0x7fff001fede1 = t761;
    *(uint64_t*)0x7fff001fede0 = v10581;

    // 0x180810232: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t762;
    *(uint8_t*)0x7fff001fed1e = t763;
    *(uint8_t*)0x7fff001fed1d = t764;
    *(uint8_t*)0x7fff001fed1c = t765;
    *(uint8_t*)0x7fff001fed1b = t766;
    *(uint8_t*)0x7fff001fed1a = t767;
    *(uint8_t*)0x7fff001fed19 = t768;
    *(uint64_t*)0x7fff001fed18 = v10594;

    // 0x180810240: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v10607;

    // 0x18081024e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t769;
    *(uint8_t*)0x7fff001fed26 = t770;
    *(uint8_t*)0x7fff001fed25 = t771;
    *(uint8_t*)0x7fff001fed24 = t772;
    *(uint8_t*)0x7fff001fed23 = t773;
    *(uint8_t*)0x7fff001fed22 = t774;
    *(uint8_t*)0x7fff001fed21 = t775;
    *(uint64_t*)0x7fff001fed20 = v10620;

    // 0x18081025c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t776;
    *(uint8_t*)0x7fff001fed06 = t777;
    *(uint8_t*)0x7fff001fed05 = t778;
    *(uint8_t*)0x7fff001fed04 = t779;
    *(uint8_t*)0x7fff001fed03 = t780;
    *(uint8_t*)0x7fff001fed02 = t781;
    *(uint8_t*)0x7fff001fed01 = t782;
    *(uint64_t*)0x7fff001fed00 = v10633;

    // 0x18081026a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x40;
    *(uint8_t*)0x7fff001fed2c = 0xb0;
    *(uint8_t*)0x7fff001fed2b = 0x25;
    *(uint8_t*)0x7fff001fed2a = 0xf2;
    *(uint8_t*)0x7fff001fed29 = 0x9b;
    *(uint64_t*)0x7fff001fed28 = v10646;

    // 0x18081027f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10661;

    // 0x180810303: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v10738;

    // 0x180810312: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t783;
    *(uint8_t*)0x7fff001fee2e = t784;
    *(uint8_t*)0x7fff001fee2d = t785;
    *(uint8_t*)0x7fff001fee2c = t786;
    *(uint8_t*)0x7fff001fee2b = t787;
    *(uint8_t*)0x7fff001fee2a = t788;
    *(uint8_t*)0x7fff001fee29 = t789;
    *(uint64_t*)0x7fff001fee28 = v10810;

    // 0x18081038f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10945;

    // 0x180810431: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x9f;
    *(uint8_t*)0x7fff001fedf6 = 0xec;
    *(uint8_t*)0x7fff001fedf5 = 0xe6;
    *(uint8_t*)0x7fff001fedf4 = 0xb4;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0xd0;
    *(uint8_t*)0x7fff001fedf1 = 0x23;
    *(uint64_t*)0x7fff001fedf0 = v11150;

    // 0x18081048e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t790;
    *(uint8_t*)0x7fff001fedee = t791;
    *(uint8_t*)0x7fff001feded = t792;
    *(uint8_t*)0x7fff001fedec = t793;
    *(uint8_t*)0x7fff001fedeb = t794;
    *(uint8_t*)0x7fff001fedea = t795;
    *(uint8_t*)0x7fff001fede9 = t796;
    *(uint64_t*)0x7fff001fede8 = v11272;

    // 0x1808104fc: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v11385;

    // 0x180810540: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t790;
    *(uint8_t*)0x7fff001fee46 = t791;
    *(uint8_t*)0x7fff001fee45 = t792;
    *(uint8_t*)0x7fff001fee44 = t793;
    *(uint8_t*)0x7fff001fee43 = t794;
    *(uint8_t*)0x7fff001fee42 = t795;
    *(uint8_t*)0x7fff001fee41 = t796;
    *(uint64_t*)0x7fff001fee40 = v11272;

    // 0x180810544: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t797;
    *(uint8_t*)0x7fff001fee7e = t798;
    *(uint8_t*)0x7fff001fee7d = t799;
    *(uint8_t*)0x7fff001fee7c = t800;
    *(uint8_t*)0x7fff001fee7b = t801;
    *(uint8_t*)0x7fff001fee7a = t802;
    *(uint8_t*)0x7fff001fee79 = t803;
    *(uint64_t*)0x7fff001fee78 = v11420;

    // 0x180810555: movzx eax, al
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x180810564: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11549;

    // 0x18081058a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11601;

    // 0x180810591: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t806;
    *(uint8_t*)0x7fff001fedde = t807;
    *(uint8_t*)0x7fff001feddd = t808;
    *(uint8_t*)0x7fff001feddc = t809;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v11616;

    // 0x1808105ee: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t810;
    *(uint8_t*)0x7fff001fee2e = t811;
    *(uint8_t*)0x7fff001fee2d = t812;
    *(uint8_t*)0x7fff001fee2c = t813;
    *(uint8_t*)0x7fff001fee2b = t814;
    *(uint8_t*)0x7fff001fee2a = t815;
    *(uint8_t*)0x7fff001fee29 = t816;
    *(uint64_t*)0x7fff001fee28 = v11704;

    // 0x180810617: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11755;

    // 0x180810647: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0xdd;
    *(uint8_t*)0x7fff001fede5 = 0xc3;
    *(uint8_t*)0x7fff001fede4 = 0xde;
    *(uint8_t*)0x7fff001fede3 = 0x67;
    *(uint8_t*)0x7fff001fede2 = 0x77;
    *(uint8_t*)0x7fff001fede1 = 0x7f;
    *(uint64_t*)0x7fff001fede0 = v11804;

    // 0x180810690: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t817;
    *(uint8_t*)0x7fff001feec6 = t818;
    *(uint8_t*)0x7fff001feec5 = t819;
    *(uint8_t*)0x7fff001feec4 = t820;
    *(uint8_t*)0x7fff001feec3 = t821;
    *(uint8_t*)0x7fff001feec2 = t822;
    *(uint8_t*)0x7fff001feec1 = t823;
    *(uint64_t*)0x7fff001feec0 = v11923;

    // 0x18081069e: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11944;

    // 0x1808106ac: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t824;
    *(uint8_t*)0x7fff001feefe = t825;
    *(uint8_t*)0x7fff001feefd = t826;
    *(uint8_t*)0x7fff001feefc = t827;
    *(uint8_t*)0x7fff001feefb = t828;
    *(uint8_t*)0x7fff001feefa = t829;
    *(uint8_t*)0x7fff001feef9 = t830;
    *(uint64_t*)0x7fff001feef8 = v11957;

    // 0x1808106cf: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t831;
    *(uint8_t*)0x7fff001fef0e = t832;
    *(uint8_t*)0x7fff001fef0d = t833;
    *(uint8_t*)0x7fff001fef0c = t834;
    *(uint8_t*)0x7fff001fef0b = t835;
    *(uint8_t*)0x7fff001fef0a = t836;
    *(uint8_t*)0x7fff001fef09 = t837;
    *(uint64_t*)0x7fff001fef08 = v11988;

    // 0x1808106de: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v12009;

    // 0x18081078f: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v12193;

    // 0x1808107ab: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t838;
    *(uint8_t*)0x7fff001fee26 = t839;
    *(uint8_t*)0x7fff001fee25 = t840;
    *(uint8_t*)0x7fff001fee24 = t841;
    *(uint8_t*)0x7fff001fee23 = t842;
    *(uint8_t*)0x7fff001fee22 = t843;
    *(uint8_t*)0x7fff001fee21 = t844;
    *(uint64_t*)0x7fff001fee20 = v12234;

    // 0x18081080e: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12365;

    // 0x18081084a: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t845;
    *(uint8_t*)0x7fff001fefe6 = t846;
    *(uint8_t*)0x7fff001fefe5 = t847;
    *(uint8_t*)0x7fff001fefe4 = t848;
    *(uint8_t*)0x7fff001fefe3 = t849;
    *(uint8_t*)0x7fff001fefe2 = t850;
    *(uint8_t*)0x7fff001fefe1 = t851;
    *(uint64_t*)0x7fff001fefe0 = v12438;

    // 0x180810866: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12465;

    // 0x18081088f: mov qword ptr [r13 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t852;
    *(uint8_t*)0x7fff001feff6 = t853;
    *(uint8_t*)0x7fff001feff5 = t854;
    *(uint8_t*)0x7fff001feff4 = t855;
    *(uint8_t*)0x7fff001feff3 = t856;
    *(uint8_t*)0x7fff001feff2 = t857;
    *(uint8_t*)0x7fff001feff1 = t858;
    *(uint64_t*)0x7fff001feff0 = v12508;

    // 0x1803a6cf0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6cf5;

    // 0x1803a6cfd: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6d02;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t859;
    *(uint8_t*)0x7fff001feff6 = t860;
    *(uint8_t*)0x7fff001feff5 = t861;
    *(uint8_t*)0x7fff001feff4 = t862;
    *(uint8_t*)0x7fff001feff3 = t863;
    *(uint8_t*)0x7fff001feff2 = t864;
    *(uint8_t*)0x7fff001feff1 = t865;
    *(uint64_t*)0x7fff001feff0 = v12733;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t866;
    *(uint8_t*)0x7fff001fefee = t867;
    *(uint8_t*)0x7fff001fefed = t868;
    *(uint8_t*)0x7fff001fefec = t869;
    *(uint8_t*)0x7fff001fefeb = t870;
    *(uint8_t*)0x7fff001fefea = t871;
    *(uint8_t*)0x7fff001fefe9 = t872;
    *(uint64_t*)0x7fff001fefe8 = v12737;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t873;
    *(uint8_t*)0x7fff001fefe6 = t874;
    *(uint8_t*)0x7fff001fefe5 = t875;
    *(uint8_t*)0x7fff001fefe4 = t876;
    *(uint8_t*)0x7fff001fefe3 = t877;
    *(uint8_t*)0x7fff001fefe2 = t878;
    *(uint8_t*)0x7fff001fefe1 = t879;
    *(uint64_t*)0x7fff001fefe0 = v12757;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v12747;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t880;
    *(uint8_t*)0x7fff001fefd6 = t881;
    *(uint8_t*)0x7fff001fefd5 = t882;
    *(uint8_t*)0x7fff001fefd4 = t883;
    *(uint8_t*)0x7fff001fefd3 = t884;
    *(uint8_t*)0x7fff001fefd2 = t885;
    *(uint8_t*)0x7fff001fefd1 = t886;
    *(uint64_t*)0x7fff001fefd0 = v12753;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t887;
    *(uint8_t*)0x7fff001fefce = t888;
    *(uint8_t*)0x7fff001fefcd = t889;
    *(uint8_t*)0x7fff001fefcc = t890;
    *(uint8_t*)0x7fff001fefcb = t891;
    *(uint8_t*)0x7fff001fefca = t892;
    *(uint8_t*)0x7fff001fefc9 = t893;
    *(uint64_t*)0x7fff001fefc8 = v12711;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t894;
    *(uint8_t*)0x7fff001fefc6 = t895;
    *(uint8_t*)0x7fff001fefc5 = t896;
    *(uint8_t*)0x7fff001fefc4 = t897;
    *(uint8_t*)0x7fff001fefc3 = t898;
    *(uint8_t*)0x7fff001fefc2 = t899;
    *(uint8_t*)0x7fff001fefc1 = t900;
    *(uint64_t*)0x7fff001fefc0 = v12767;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t901;
    *(uint8_t*)0x7fff001fefbe = t902;
    *(uint8_t*)0x7fff001fefbd = t903;
    *(uint8_t*)0x7fff001fefbc = t904;
    *(uint8_t*)0x7fff001fefbb = t905;
    *(uint8_t*)0x7fff001fefba = t906;
    *(uint8_t*)0x7fff001fefb9 = t907;
    *(uint64_t*)0x7fff001fefb8 = v12745;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v12899;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v12899;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t908;
    *(uint8_t*)0x7fff001fefb6 = t909;
    *(uint8_t*)0x7fff001fefb5 = t910;
    *(uint8_t*)0x7fff001fefb4 = t911;
    *(uint8_t*)0x7fff001fefb3 = t912;
    *(uint8_t*)0x7fff001fefb2 = t913;
    *(uint8_t*)0x7fff001fefb1 = t914;
    *(uint64_t*)0x7fff001fefb0 = v12893;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12998;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t915;
    *(uint8_t*)0x7fff001fef86 = t916;
    *(uint8_t*)0x7fff001fef85 = t917;
    *(uint8_t*)0x7fff001fef84 = t918;
    *(uint8_t*)0x7fff001fef83 = t919;
    *(uint8_t*)0x7fff001fef82 = t920;
    *(uint8_t*)0x7fff001fef81 = t921;
    *(uint64_t*)0x7fff001fef80 = v12895;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t922;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13017;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t923;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t924;
    *(uint8_t*)0x7fff001fefa6 = t925;
    *(uint8_t*)0x7fff001fefa5 = t926;
    *(uint8_t*)0x7fff001fefa4 = t927;
    *(uint8_t*)0x7fff001fefa3 = t928;
    *(uint8_t*)0x7fff001fefa2 = t929;
    *(uint8_t*)0x7fff001fefa1 = t930;
    *(uint64_t*)0x7fff001fefa0 = v12739;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;
```
