# Devirtualized pseudocode — chain driver_140431504

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140431504` |
| seed | `0x743ecb9966c24de1` |
| insns_emulated | `4000` |
| expected_insns | `6309` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141867597` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3456 |
| raw mem_writes | 3275 |
| stmts after lifting | 6731 |
| constant-only writes before fold | 4922 |
| constant-only writes after fold  | 4922 |
| byte-stores coalesced | 346 |
| stmts killed by DCE | 3658 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x3fffff
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x7
   rsp = 0x7fff001feac0
   rip = 0x14186759a
```

## CSE common sub-expressions

```
    t1 = (v3871 * v3828)
    t2 = (v3903 * v3901)
    t3 = (v3905 + v3909)
    t4 = (v3905 + v3726)
    t5 = (v3917 - v3913)
    t6 = (v3913 + v3888)
    t7 = concat(extract<63:8>(v3933), 0x0)
    t8 = zext<?>(v4004)
    t9 = concat(extract<63:8>(v4005), 0x0)
   t10 = (v4472 & v4474)
   t11 = (0x11 + v4470)
   t12 = (v4483 & v4474)
   t13 = (v4492 >> 0x29)
   t14 = zext<?>(v4509)
   t15 = zext<?>(v4512)
   t16 = (v4513 << 0x29)
   t17 = (v4521 | v4485)
   t18 = (v4537 - v4528)
   t19 = (v4551 - v4528)
   t20 = (v4528 + v4547)
   t21 = (v4553 - v4547)
   t22 = concat(extract<63:8>(v4577), 0x0)
   t23 = zext<?>(v4638)
   t24 = concat(extract<63:8>(v4639), 0x0)
   t25 = (0x12 + v5149)
   t26 = (v5151 & v5153)
   t27 = zext<?>(v5170)
   t28 = (v5171 << 0x29)
   t29 = (v5179 | v5155)
   t30 = (v5195 - v5186)
   t31 = (v5211 + v5149)
   t32 = (v5218 - v5186)
   t33 = (v5205 + v5186)
   t34 = (v5226 - v5205)
   t35 = (v5244 + v5236)
   t36 = (v6724 ^ v6720)
   t37 = (v6726 * v6720)
   t38 = (v6737 >> 0x3c)
   t39 = (v6746 >> 0x20)
   t40 = (v6748 >> (zext<64>(extract<7:0>(v6739)) & 0x3f))
   t41 = (v6755 ^ v6733)
   t42 = (v6771 ^ v6769)
   t43 = (v6773 * v6769)
   t44 = (v6784 >> 0x3c)
   t45 = (v6793 >> 0x20)
   t46 = (v6795 >> (zext<64>(extract<7:0>(v6786)) & 0x3f))
   t47 = (v6762 * v6720)
   t48 = (v6802 ^ v6780)
   t49 = (v6813 * v6769)
   t50 = (v6809 ^ v6820)
   t51 = (v6833 ^ v6831)
   t52 = (v6835 * v6831)
   t53 = (v6846 >> 0x3c)
   t54 = (v6855 >> 0x20)
   t55 = (v6857 >> (zext<64>(extract<7:0>(v6848)) & 0x3f))
   t56 = (v6871 ^ v6824)
   t57 = (v6864 ^ v6842)
   t58 = (v6880 * v6831)
   t59 = (v6887 ^ v6820)
   t60 = (v6898 ^ v6891)
   t61 = (v6900 | v6873)
   t62 = concat(0x0, ((v6923 == 1) ? 0x1 : 0x0))
   t63 = (v6940 ^ v6938)
   t64 = (v6942 * v6938)
   t65 = (v6953 >> 0x3c)
   t66 = (v6962 >> 0x20)
   t67 = (v6964 >> (zext<64>(extract<7:0>(v6955)) & 0x3f))
   t68 = (v6971 ^ v6949)
   t69 = (v6978 * v6938)
   t70 = (v6985 ^ v6820)
   t71 = (v6996 ^ v6989)
   t72 = concat(0x0, ((v7003 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v7020)
   t74 = (v7043 ^ v7041)
   t75 = (v7045 * v7041)
   t76 = (v7056 >> 0x3c)
   t77 = (v7065 >> 0x20)
   t78 = (v7067 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
   t79 = (v7074 ^ v7052)
   t80 = (v7081 * v7041)
   t81 = (v7088 ^ v6820)
   t82 = (v7092 - v7099)
   t83 = (v7115 + v7107)
   t84 = (v7117 * v7028)
   t85 = (v7125 + v7099)
   t86 = (v7418 - v7129)
   t87 = (v7434 + v7129)
   t88 = (v7436 + v7430)
   t89 = (v7549 - v7129)
   t90 = (v7556 - v7430)
   t91 = (v7572 + v7564)
   t92 = (v7420 - v7430)
   t93 = (v7675 & v7673)
   t94 = (v7692 * v7684)
   t95 = (v7698 * v7684)
   t96 = (v6722 + v7700)
   t97 = (v7694 + v7767)
   t98 = (v7781 - v7767)
   t99 = (v7713 - v7767)
  t100 = (v7805 | v7021)
  t101 = (v7789 * v7807)
  t102 = (v7771 + v7814)
  t103 = (v7826 - v7814)
  t104 = (v7856 + v7818)
  t105 = (v7881 * v7883)
  t106 = (v7889 | v7725)
  t107 = (v7907 * v7883)
  t108 = (v7920 * v7914)
  t109 = (v7922 + v7885)
  t110 = (v7914 * v7879)
  t111 = (v7938 * v7883)
  t112 = (v7940 + v7934)
  t113 = (v7918 * v7883)
  t114 = (v7952 + v7934)
  t115 = (v7926 + v7964)
  t116 = zext<?>(v7976)
  t117 = (v7979 * v7977)
  t118 = (v7981 + v7956)
  t119 = (v7956 + v7977)
  t120 = (v7993 - v7964)
  t121 = (v7985 - v7964)
  t122 = (v8228 | v6918)
  t123 = concat(0x0, ((v8235 == 0) ? 0x1 : 0x0))
  t124 = (v8316 * v3828)
  t125 = (v8345 + v3884)
  t126 = (v7891 | v7849)
  t127 = (v8389 * v8382)
  t128 = (v8395 + v8391)
  t129 = zext<?>(v8420)
  t130 = (v8421 * v8423)
  t131 = (v8425 - v8429)
  t132 = (v8439 + v8429)
  t133 = (v7977 * v8423)
  t134 = (v8453 - v8445)
  t135 = (v8455 - v8445)
  t136 = (v8527 - v8520)
  t137 = (v8537 + v8529)
  t138 = (v8560 + v8554)
  t139 = (v8738 * v7021)
  t140 = (v8728 - v8746)
  t141 = (v8758 + v8750)
  t142 = (v8750 - v8768)
  t143 = (v8944 + v8936)
  t144 = (v8958 + v8966)
  t145 = (v8988 + v8746)
  t146 = (v8996 + v8768)
  t147 = (v9028 + v9020)
  t148 = (v9030 + v7654)
  t149 = (v9141 * v9094)
  t150 = zext<?>(v9159)
  t151 = (v9164 ^ v9162)
  t152 = (v9168 * v9162)
  t153 = (v9179 >> 0x3c)
  t154 = (v9188 >> 0x20)
  t155 = (v9190 >> (zext<64>(extract<7:0>(v9181)) & 0x3f))
  t156 = (v9197 ^ v9175)
  t157 = (v9214 * v9162)
  t158 = (v9227 ^ v9225)
  t159 = (v9231 * v9225)
  t160 = (v9242 >> 0x3c)
  t161 = (v9251 >> 0x20)
  t162 = (v9253 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
  t163 = (v9260 ^ v9238)
  t164 = (v9275 * v9225)
  t165 = (v9221 ^ v9282)
  t166 = concat(0x0, ((v9308 == 1) ? 0x1 : 0x0))
  t167 = (v9321 ^ v9319)
  t168 = (v9334 * v9319)
  t169 = (v9345 >> 0x3c)
  t170 = (v9354 >> 0x20)
  t171 = (v9356 >> (zext<64>(extract<7:0>(v9347)) & 0x3f))
  t172 = (v9363 ^ v9341)
  t173 = (v9370 * v9319)
  t174 = (v9377 ^ v9282)
  t175 = concat(0x0, ((v9414 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v9418)
  t177 = (v9430 ^ v9428)
  t178 = (v9432 * v9428)
  t179 = (v9443 >> 0x3c)
  t180 = (v9452 >> 0x20)
  t181 = (v9454 >> (zext<64>(extract<7:0>(v9445)) & 0x3f))
  t182 = (v9461 ^ v9439)
  t183 = (v9468 * v9428)
  t184 = zext<?>(v9481)
  t185 = (v9475 ^ v9282)
  t186 = concat(0x0, ((v9506 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v9519)
  t188 = (v9540 >> 0x24)
  t189 = -(v9551)
  t190 = (v9553 & v9561)
  t191 = -(v9538)
  t192 = zext<?>(v9627)
  t193 = zext<?>(v9630)
  t194 = (v9639 & v9561)
  t195 = zext<?>(v9656)
  t196 = zext<?>(v9665)
  t197 = (v9598 - 0x1)
  t198 = (v9674 & v9561)
  t199 = zext<?>(v9698)
  t200 = (0x1 + v9606)
  t201 = (v9707 & v9561)
  t202 = zext<?>(v9727)
  t203 = zext<?>(v9735)
  t204 = zext<?>(v9751)
  t205 = (v9666 << 0x24)
  t206 = (v9771 | v9641)
  t207 = zext<?>(v9787)
  t208 = zext<?>(v9795)
  t209 = concat(extract<63:8>(v9803), (extract<7:0>(v9795) & extract<7:0>(v9735)))
  t210 = (v9816 ^ v9812)
  t211 = (v9818 * v9812)
  t212 = (v9829 >> 0x3c)
  t213 = (v9838 >> 0x20)
  t214 = (v9840 >> (zext<64>(extract<7:0>(v9831)) & 0x3f))
  t215 = concat(extract<63:8>(v9803), ((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735)))
  t216 = (v9847 ^ v9825)
  t217 = (v9861 * v9812)
  t218 = (v9874 ^ v9872)
  t219 = (v9876 * v9872)
  t220 = (v9887 >> 0x3c)
  t221 = (v9896 >> 0x20)
  t222 = (v9898 >> (zext<64>(extract<7:0>(v9889)) & 0x3f))
  t223 = (v9905 ^ v9883)
  t224 = (v9912 * v9872)
  t225 = (v9868 ^ v9919)
  t226 = (v9930 ^ v9923)
  t227 = (v9941 ^ v9939)
  t228 = (v9943 * v9939)
  t229 = (v9954 >> 0x3c)
  t230 = (v9963 >> 0x20)
  t231 = (v9965 >> (zext<64>(extract<7:0>(v9956)) & 0x3f))
  t232 = (v9972 ^ v9950)
  t233 = (v9979 * v9939)
  t234 = (v9986 ^ v9919)
  t235 = (v9997 ^ v9990)
  t236 = (v9778 ^ v10006)
  t237 = (v10008 * v10006)
  t238 = (v10019 >> 0x3c)
  t239 = (v10028 >> 0x20)
  t240 = (v10030 >> (zext<64>(extract<7:0>(v10021)) & 0x3f))
  t241 = (v9999 | v9932)
  t242 = (v10037 ^ v10015)
  t243 = (v10051 * v10006)
  t244 = (v10058 ^ v9919)
  t245 = (v10069 ^ v10062)
  t246 = (v10071 | v10044)
  t247 = concat(extract<63:8>(v9803), ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735))))
  t248 = concat(extract<63:8>(v10078), ((v10083 == 0) ? 0x1 : 0x0))
  t249 = concat(extract<63:8>(v10078), (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735)))))
  t250 = concat(extract<63:8>(v9796), (extract<7:0>(v9795) & (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735))))))
  t251 = concat(extract<63:8>(v9796), ((extract<7:0>(v9795) & (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735))))) ^ (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735))))))
  t252 = zext<?>(v10111)
  t253 = (v10112 | v9520)
  t254 = (v10125 * v9267)
  t255 = (v10194 - v10132)
  t256 = (v10202 + v10132)
  t257 = (v11031 ^ v11029)
  t258 = (v11033 * v11029)
  t259 = (v11044 >> 0x3c)
  t260 = (v11053 >> 0x20)
  t261 = (v11055 >> (zext<64>(extract<7:0>(v11046)) & 0x3f))
  t262 = (v11062 ^ v11040)
  t263 = (v11069 * v11029)
  t264 = (v11082 ^ v11080)
  t265 = (v11084 * v11080)
  t266 = (v11095 >> 0x3c)
  t267 = (v11104 >> 0x20)
  t268 = (v11106 >> (zext<64>(extract<7:0>(v11097)) & 0x3f))
  t269 = (v11113 ^ v11091)
  t270 = (v11120 * v11080)
  t271 = (v11127 ^ v11076)
  t272 = concat(0x0, ((v11180 == 1) ? 0x1 : 0x0))
  t273 = (v11190 ^ v11188)
  t274 = (v11205 * v11188)
  t275 = (v11216 >> 0x3c)
  t276 = (v11225 >> 0x20)
  t277 = (v11227 >> (zext<64>(extract<7:0>(v11218)) & 0x3f))
  t278 = (v11234 ^ v11212)
  t279 = (v11241 * v11188)
  t280 = (v11248 ^ v11076)
  t281 = concat(extract<63:8>(v11027), ((v11267 == 1) ? 0x1 : 0x0))
  t282 = (v11277 ^ v11275)
  t283 = (v11279 * v11275)
  t284 = (v11290 >> 0x3c)
  t285 = (v11299 >> 0x20)
  t286 = (v11301 >> (zext<64>(extract<7:0>(v11292)) & 0x3f))
  t287 = (v11308 ^ v11286)
  t288 = (v11315 * v11275)
  t289 = (v11322 ^ v11076)
  t290 = concat(0xd5b54a71238aca, ((v11341 == 1) ? 0x1 : 0x0))
  t291 = concat(extract<63:8>(v11027), (((v11267 == 1) ? 0x1 : 0x0) & ((v11180 == 1) ? 0x1 : 0x0)))
  t292 = concat(extract<63:8>(v11027), ((((v11267 == 1) ? 0x1 : 0x0) & ((v11180 == 1) ? 0x1 : 0x0)) & ((v11341 == 1) ? 0x1 : 0x0)))
  t293 = zext<?>(v11364)
  t294 = (v11449 ^ v11447)
  t295 = (v11451 * v11447)
  t296 = (v11462 >> 0x3c)
  t297 = (v11471 >> 0x20)
  t298 = (v11473 >> (zext<64>(extract<7:0>(v11464)) & 0x3f))
  t299 = (v11480 ^ v11458)
  t300 = (v11499 * v11447)
  t301 = (v11506 ^ v9282)
  t302 = (v11497 * v8045)
  t303 = (v11734 * v11736)
  t304 = (v11738 + v2390)
  t305 = (v11761 + v11559)
  t306 = (v11763 * v11736)
  t307 = (v11775 - v11771)
  t308 = (v11777 * v10112)
  t309 = (v11771 + v11785)
  t310 = (v11951 - v11958)
  t311 = (v11968 + v11960)
  t312 = (v11982 - v11958)
  t313 = (v12075 - v11958)
  t314 = (v12139 + v12093)
  t315 = (v12182 - v11958)
  t316 = (v12218 ^ v12216)
  t317 = (v12220 * v12216)
  t318 = (v12231 >> 0x3c)
  t319 = (v12240 >> 0x20)
  t320 = (v12242 >> (zext<64>(extract<7:0>(v12233)) & 0x3f))
  t321 = (v12256 + v12208)
  t322 = (v12249 ^ v12227)
  t323 = (v12266 * v12216)
  t324 = (v12273 ^ v11076)
  t325 = (v12277 - v11958)
  t326 = (v12341 + v12333)
  t327 = (v11771 + v12353)
  t328 = (v12366 + v11785)
  t329 = (v12406 + v12420)
  t330 = (v12798 - v12813)
  t331 = (v12794 * v12813)
  t332 = (v13030 & 0xffffffffffff0000)
  t333 = (v13039 | v13032)
  t334 = (v13048 * v13041)
  t335 = (v13054 * v13041)
  t336 = (v13060 * v13028)
  t337 = (v13062 + v13056)
  t338 = (v13066 * v9520)
  t339 = (v13050 + v13074)
  t340 = (v13056 - v13074)
  t341 = (v13094 * v13028)
  t342 = (v13096 + v13086)
  t343 = (v13086 + v13028)
  t344 = (v13100 * v10112)
  t345 = (v13078 + v13116)
  t346 = (v13108 - v13116)
  t347 = (v14443 - v14449)
  t348 = (v17823 - v17831)
  t349 = (v21678 - v21682)
  t350 = (v21918 * v21914)
  t351 = (v21920 + v14449)
  t352 = (v21932 * v21916)
  t353 = (v21988 << 0x24)
  t354 = (v21990 + v9709)
  t355 = (v22005 * v21997)
  t356 = (v22015 * v21779)
  t357 = (v22035 * v22011)
  t358 = (v22037 - v22027)
  t359 = (v22041 * v21833)
  t360 = (v22053 - v22027)
  t361 = (v22027 + v22049)
  t362 = (v22055 - v22049)
  t363 = (v22209 - v22213)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v3763)
  t449 = extract<55:48>(v3763)
  t450 = extract<47:40>(v3763)
  t451 = extract<39:32>(v3763)
  t452 = extract<31:24>(v3763)
  t453 = extract<23:16>(v3763)
  t454 = extract<15:8>(v3763)
  t455 = extract<63:56>(v3789)
  t456 = extract<55:48>(v3789)
  t457 = extract<47:40>(v3789)
  t458 = extract<39:32>(v3789)
  t459 = extract<31:24>(v3789)
  t460 = extract<23:16>(v3789)
  t461 = extract<15:8>(v3789)
  t462 = extract<63:56>(v3830)
  t463 = extract<55:48>(v3830)
  t464 = extract<47:40>(v3830)
  t465 = extract<39:32>(v3830)
  t466 = extract<31:24>(v3830)
  t467 = extract<23:16>(v3830)
  t468 = extract<15:8>(v3830)
  t469 = extract<63:56>(v3843)
  t470 = extract<55:48>(v3843)
  t471 = extract<47:40>(v3843)
  t472 = extract<39:32>(v3843)
  t473 = extract<31:24>(v3843)
  t474 = extract<23:16>(v3843)
  t475 = extract<15:8>(v3843)
  t476 = extract<63:56>(v3856)
  t477 = extract<55:48>(v3856)
  t478 = extract<47:40>(v3856)
  t479 = extract<39:32>(v3856)
  t480 = extract<31:24>(v3856)
  t481 = extract<23:16>(v3856)
  t482 = extract<15:8>(v3856)
  t483 = extract<63:56>(v3828)
  t484 = extract<55:48>(v3828)
  t485 = extract<47:40>(v3828)
  t486 = extract<39:32>(v3828)
  t487 = extract<31:24>(v3828)
  t488 = extract<23:16>(v3828)
  t489 = extract<15:8>(v3828)
  t490 = extract<63:56>(v3884)
  t491 = extract<55:48>(v3884)
  t492 = extract<47:40>(v3884)
  t493 = extract<39:32>(v3884)
  t494 = extract<31:24>(v3884)
  t495 = extract<23:16>(v3884)
  t496 = extract<15:8>(v3884)
  t497 = extract<31:0>(v3945)
  t498 = (v4485 - v4476)
  t499 = extract<31:0>(v4494)
  t500 = (v4509 + zext<?>(v4503))
  t501 = extract<31:0>(v4583)
  t502 = (v5155 - 0x12)
  t503 = (extract<31:0>(v4494) + zext<?>(v5164))
  t504 = extract<63:56>(v6918)
  t505 = extract<55:48>(v6918)
  t506 = extract<47:40>(v6918)
  t507 = extract<39:32>(v6918)
  t508 = extract<31:24>(v6918)
  t509 = extract<23:16>(v6918)
  t510 = extract<15:8>(v6918)
  t511 = extract<63:56>(v6998)
  t512 = extract<55:48>(v6998)
  t513 = extract<47:40>(v6998)
  t514 = extract<39:32>(v6998)
  t515 = extract<31:24>(v6998)
  t516 = extract<23:16>(v6998)
  t517 = extract<15:8>(v6998)
  t518 = (extract<31:0>(v7018) & extract<31:0>(v6936))
  t519 = extract<63:56>(v7021)
  t520 = extract<55:48>(v7021)
  t521 = extract<47:40>(v7021)
  t522 = extract<39:32>(v7021)
  t523 = extract<31:24>(v7020)
  t524 = extract<23:16>(v7020)
  t525 = extract<15:8>(v7020)
  t526 = extract<63:56>(v7654)
  t527 = extract<55:48>(v7654)
  t528 = extract<47:40>(v7654)
  t529 = extract<39:32>(v7654)
  t530 = extract<31:24>(v7654)
  t531 = extract<23:16>(v7654)
  t532 = extract<15:8>(v7654)
  t533 = extract<63:56>(v7860)
  t534 = extract<55:48>(v7860)
  t535 = extract<47:40>(v7860)
  t536 = extract<39:32>(v7860)
  t537 = extract<31:24>(v7860)
  t538 = extract<23:16>(v7860)
  t539 = extract<15:8>(v7860)
  t540 = zext<?>(v3853)
  t541 = extract<63:56>(v8257)
  t542 = extract<55:48>(v8257)
  t543 = extract<47:40>(v8257)
  t544 = extract<39:32>(v8257)
  t545 = extract<31:24>(v8257)
  t546 = extract<23:16>(v8257)
  t547 = extract<15:8>(v8257)
  t548 = extract<63:56>(v8270)
  t549 = extract<55:48>(v8270)
  t550 = extract<47:40>(v8270)
  t551 = extract<39:32>(v8270)
  t552 = extract<31:24>(v8270)
  t553 = extract<23:16>(v8270)
  t554 = extract<15:8>(v8270)
  t555 = extract<63:56>(v8045)
  t556 = extract<55:48>(v8045)
  t557 = extract<47:40>(v8045)
  t558 = extract<39:32>(v8045)
  t559 = extract<31:24>(v8045)
  t560 = extract<23:16>(v8045)
  t561 = extract<15:8>(v8045)
  t562 = extract<63:56>(v8349)
  t563 = extract<55:48>(v8349)
  t564 = extract<47:40>(v8349)
  t565 = extract<39:32>(v8349)
  t566 = extract<31:24>(v8349)
  t567 = extract<23:16>(v8349)
  t568 = extract<15:8>(v8349)
  t569 = extract<31:0>(v3789)
  t570 = extract<63:56>(v8499)
  t571 = extract<55:48>(v8499)
  t572 = extract<47:40>(v8499)
  t573 = extract<39:32>(v8499)
  t574 = extract<31:24>(v8499)
  t575 = extract<23:16>(v8499)
  t576 = extract<15:8>(v8499)
  t577 = extract<63:56>(v8568)
  t578 = extract<55:48>(v8568)
  t579 = extract<47:40>(v8568)
  t580 = extract<39:32>(v8568)
  t581 = extract<31:24>(v8568)
  t582 = extract<23:16>(v8568)
  t583 = extract<15:8>(v8568)
  t584 = extract<63:56>(v9054)
  t585 = extract<55:48>(v9054)
  t586 = extract<47:40>(v9054)
  t587 = extract<39:32>(v9054)
  t588 = extract<31:24>(v9054)
  t589 = extract<23:16>(v9054)
  t590 = extract<15:8>(v9054)
  t591 = extract<63:56>(v9094)
  t592 = extract<55:48>(v9094)
  t593 = extract<47:40>(v9094)
  t594 = extract<39:32>(v9094)
  t595 = extract<31:24>(v9094)
  t596 = extract<23:16>(v9094)
  t597 = extract<15:8>(v9094)
  t598 = extract<63:56>(v9143)
  t599 = extract<55:48>(v9143)
  t600 = extract<47:40>(v9143)
  t601 = extract<39:32>(v9143)
  t602 = extract<31:24>(v9143)
  t603 = extract<23:16>(v9143)
  t604 = extract<15:8>(v9143)
  t605 = extract<7:0>(v9143)
  t606 = zext<?>(v9158)
  t607 = (v9286 - v9293)
  t608 = ((v9308 == 1) ? 0x1 : 0x0)
  t609 = extract<31:0>(v9310)
  t610 = extract<63:56>(v9229)
  t611 = extract<55:48>(v9229)
  t612 = extract<47:40>(v9229)
  t613 = extract<39:32>(v9229)
  t614 = extract<31:24>(v9159)
  t615 = extract<23:16>(v9159)
  t616 = extract<15:8>(v9159)
  t617 = extract<63:56>(v9282)
  t618 = extract<55:48>(v9282)
  t619 = extract<47:40>(v9282)
  t620 = extract<39:32>(v9282)
  t621 = extract<31:24>(v9282)
  t622 = extract<23:16>(v9282)
  t623 = extract<15:8>(v9282)
  t624 = (v9381 - v9399)
  t625 = extract<31:0>(v9416)
  t626 = ((v9414 == 1) ? 0x1 : 0x0)
  t627 = (v9418 & extract<31:0>(v9310))
  t628 = (v9491 - v9498)
  t629 = ((v9506 == 1) ? 0x1 : 0x0)
  t630 = extract<31:0>(v9510)
  t631 = (v9481 & extract<31:0>(v9510))
  t632 = extract<63:56>(v9520)
  t633 = extract<55:48>(v9520)
  t634 = extract<47:40>(v9520)
  t635 = extract<39:32>(v9520)
  t636 = extract<31:24>(v9519)
  t637 = extract<23:16>(v9519)
  t638 = extract<15:8>(v9519)
  t639 = extract<63:56>(v9538)
  t640 = extract<55:48>(v9538)
  t641 = extract<47:40>(v9538)
  t642 = extract<39:32>(v9538)
  t643 = extract<31:24>(v9538)
  t644 = extract<23:16>(v9538)
  t645 = extract<15:8>(v9538)
  t646 = (v9563 - 0x1)
  t647 = extract<31:0>(v9549)
  t648 = (v9627 - (0xffffffff + zext<?>(v9621)))
  t649 = (v9630 - zext<?>(v9650))
  t650 = -(v9656)
  t651 = (v9681 - v9641)
  t652 = ((v9665 + 0xffffffff) + zext<?>(v9690))
  t653 = extract<63:56>(v9709)
  t654 = extract<55:48>(v9709)
  t655 = extract<47:40>(v9709)
  t656 = extract<39:32>(v9709)
  t657 = extract<31:24>(v9709)
  t658 = extract<23:16>(v9709)
  t659 = extract<15:8>(v9709)
  t660 = (v9698 >> 0x1b)
  t661 = (v9727 & 0x1)
  t662 = (v9709 - 0x1)
  t663 = (extract<31:0>(v9549) + zext<?>(v9745))
  t664 = extract<63:56>(v9752)
  t665 = extract<55:48>(v9752)
  t666 = extract<47:40>(v9752)
  t667 = extract<39:32>(v9752)
  t668 = extract<31:24>(v9751)
  t669 = extract<23:16>(v9751)
  t670 = extract<15:8>(v9751)
  t671 = (v9751 >> 0x1b)
  t672 = (v9787 & 0x1)
  t673 = ((extract<7:0>(v9795) & (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735))))) ^ (((v10083 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9795) & extract<7:0>(v9735)) ^ extract<7:0>(v9735)))))
  t674 = zext<?>(v10110)
  t675 = extract<63:56>(v10112)
  t676 = extract<55:48>(v10112)
  t677 = extract<47:40>(v10112)
  t678 = extract<39:32>(v10112)
  t679 = extract<31:24>(v10111)
  t680 = extract<23:16>(v10111)
  t681 = extract<15:8>(v10111)
  t682 = extract<63:56>(v10314)
  t683 = extract<55:48>(v10314)
  t684 = extract<47:40>(v10314)
  t685 = extract<39:32>(v10314)
  t686 = extract<31:24>(v10314)
  t687 = extract<23:16>(v10314)
  t688 = extract<15:8>(v10314)
  t689 = (v11165 - v11172)
  t690 = ((v11180 == 1) ? 0x1 : 0x0)
  t691 = extract<63:56>(v11027)
  t692 = extract<55:48>(v11027)
  t693 = extract<47:40>(v11027)
  t694 = extract<39:32>(v11027)
  t695 = extract<31:24>(v11027)
  t696 = extract<23:16>(v11027)
  t697 = extract<15:8>(v11027)
  t698 = (v11252 - v11259)
  t699 = ((v11267 == 1) ? 0x1 : 0x0)
  t700 = (v11326 - v11333)
  t701 = ((v11341 == 1) ? 0x1 : 0x0)
  t702 = ((((v11267 == 1) ? 0x1 : 0x0) & ((v11180 == 1) ? 0x1 : 0x0)) & ((v11341 == 1) ? 0x1 : 0x0))
  t703 = zext<?>(v11363)
  t704 = extract<63:56>(v11552)
  t705 = extract<55:48>(v11552)
  t706 = extract<47:40>(v11552)
  t707 = extract<39:32>(v11552)
  t708 = extract<31:24>(v11552)
  t709 = extract<23:16>(v11552)
  t710 = extract<15:8>(v11552)
  t711 = extract<63:56>(v11719)
  t712 = extract<55:48>(v11719)
  t713 = extract<47:40>(v11719)
  t714 = extract<39:32>(v11719)
  t715 = extract<31:24>(v11719)
  t716 = extract<23:16>(v11719)
  t717 = extract<15:8>(v11719)
  t718 = extract<63:56>(v11742)
  t719 = extract<55:48>(v11742)
  t720 = extract<47:40>(v11742)
  t721 = extract<39:32>(v11742)
  t722 = extract<31:24>(v11742)
  t723 = extract<23:16>(v11742)
  t724 = extract<15:8>(v11742)
  t725 = extract<63:56>(v12277)
  t726 = extract<55:48>(v12277)
  t727 = extract<47:40>(v12277)
  t728 = extract<39:32>(v12277)
  t729 = extract<31:24>(v12277)
  t730 = extract<23:16>(v12277)
  t731 = extract<15:8>(v12277)
  t732 = extract<63:56>(v12353)
  t733 = extract<55:48>(v12353)
  t734 = extract<47:40>(v12353)
  t735 = extract<39:32>(v12353)
  t736 = extract<31:24>(v12353)
  t737 = extract<23:16>(v12353)
  t738 = extract<15:8>(v12353)
  t739 = extract<63:56>(v12430)
  t740 = extract<55:48>(v12430)
  t741 = extract<47:40>(v12430)
  t742 = extract<39:32>(v12430)
  t743 = extract<31:24>(v12430)
  t744 = extract<23:16>(v12430)
  t745 = extract<15:8>(v12430)
  t746 = extract<63:56>(v12871)
  t747 = extract<55:48>(v12871)
  t748 = extract<47:40>(v12871)
  t749 = extract<39:32>(v12871)
  t750 = extract<31:24>(v12871)
  t751 = extract<23:16>(v12871)
  t752 = extract<15:8>(v12871)
  t753 = extract<63:56>(v12996)
  t754 = extract<55:48>(v12996)
  t755 = extract<47:40>(v12996)
  t756 = extract<39:32>(v12996)
  t757 = extract<31:24>(v12996)
  t758 = extract<23:16>(v12996)
  t759 = extract<15:8>(v12996)
  t760 = extract<63:56>(v13160)
  t761 = extract<55:48>(v13160)
  t762 = extract<47:40>(v13160)
  t763 = extract<39:32>(v13160)
  t764 = extract<31:24>(v13160)
  t765 = extract<23:16>(v13160)
  t766 = extract<15:8>(v13160)
  t767 = extract<63:56>(v14449)
  t768 = extract<55:48>(v14449)
  t769 = extract<47:40>(v14449)
  t770 = extract<39:32>(v14449)
  t771 = extract<31:24>(v14449)
  t772 = extract<23:16>(v14449)
  t773 = extract<15:8>(v14449)
  t774 = extract<63:56>(v17831)
  t775 = extract<55:48>(v17831)
  t776 = extract<47:40>(v17831)
  t777 = extract<39:32>(v17831)
  t778 = extract<31:24>(v17831)
  t779 = extract<23:16>(v17831)
  t780 = extract<15:8>(v17831)
  t781 = extract<63:56>(v21356)
  t782 = extract<55:48>(v21356)
  t783 = extract<47:40>(v21356)
  t784 = extract<39:32>(v21356)
  t785 = extract<31:24>(v21356)
  t786 = extract<23:16>(v21356)
  t787 = extract<15:8>(v21356)
  t788 = extract<63:56>(v21752)
  t789 = extract<55:48>(v21752)
  t790 = extract<47:40>(v21752)
  t791 = extract<39:32>(v21752)
  t792 = extract<31:24>(v21752)
  t793 = extract<23:16>(v21752)
  t794 = extract<15:8>(v21752)
  t795 = extract<63:56>(v21969)
  t796 = extract<55:48>(v21969)
  t797 = extract<47:40>(v21969)
  t798 = extract<39:32>(v21969)
  t799 = extract<31:24>(v21969)
  t800 = extract<23:16>(v21969)
  t801 = extract<15:8>(v21969)
  t802 = extract<63:56>(v22083)
  t803 = extract<55:48>(v22083)
  t804 = extract<47:40>(v22083)
  t805 = extract<39:32>(v22083)
  t806 = extract<31:24>(v22083)
  t807 = extract<23:16>(v22083)
  t808 = extract<15:8>(v22083)
  t809 = extract<63:56>(v22454)
  t810 = extract<55:48>(v22454)
  t811 = extract<47:40>(v22454)
  t812 = extract<39:32>(v22454)
  t813 = extract<31:24>(v22454)
  t814 = extract<23:16>(v22454)
  t815 = extract<15:8>(v22454)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402228e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409d0246: mov rbp, rsp
    rbp = v2770;

    // 0x1409d0250: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409d0262: mov rdx, rcx
    rdx = v2792;

    // 0x1409d026f: mov rsi, rcx
    rsi = v2792;

    // 0x1409d0272: mov rbx, rcx
    rbx = v2792;

    // 0x1409d027f: mov rdi, rsi
    rdi = v2818;

    // 0x1409d028a: or r8, rax
    r8 = v2807;

    // 0x1409d0297: mov r9, rcx
    r9 = v2792;

    // 0x1409d029a: xor r9, rsi
    r9 = v2859;

    // 0x1409d02a1: mov rcx, r9
    rcx = v2870;

    // 0x1409d02a8: mov rax, r9
    rax = v2870;

    // 0x1409d02bc: mov r11, rbx
    r11 = v2816;

    // 0x1409d02bf: xor r11, r10
    r11 = v2899;

    // 0x1409d02c6: mov rcx, r11
    rcx = v2910;

    // 0x1409d02cd: mov r14, r11
    r14 = v2910;

    // 0x1409d02f5: mov r10, rcx
    r10 = v2970;

    // 0x1409d0309: mov rsi, rbx
    rsi = v2816;

    // 0x1409d030c: xor rsi, rax
    rsi = v2990;

    // 0x1409d0313: mov rcx, rsi
    rcx = v3001;

    // 0x1409d031a: mov r9, rsi
    r9 = v3001;

    // 0x1409d033f: mov r11, rax
    r11 = v3061;

    // 0x1409d0353: mov rax, rbx
    rax = v2816;

    // 0x1409d035a: xor rax, rsi
    rax = v3081;

    // 0x1409d0361: mov rcx, rax
    rcx = v3103;

    // 0x1409d0368: mov r9, rax
    r9 = v3103;

    // 0x1409d037c: mov rax, rcx
    rax = v3132;

    // 0x1409d03a9: mov rsi, r11
    rsi = v3068;

    // 0x1409d03ac: or rsi, r10
    rsi = v2977;

    // 0x1409d03b5: mov r15, r9
    r15 = v3204;

    // 0x1409d03cb: mov rcx, r10
    rcx = v3224;

    // 0x1409d03d4: mov r9, rbx
    r9 = v2816;

    // 0x1409d03d7: sub r9, r10
    r9 = v3254;

    // 0x1409d03fb: or rsi, r9
    rsi = v3271;

    // 0x1409d0408: mov r9, rsi
    r9 = v3338;

    // 0x1409d040b: xor r9, rdx
    r9 = v3345;

    // 0x1409d0412: mov rcx, r9
    rcx = v3356;

    // 0x1409d0419: mov r11, r9
    r11 = v3356;

    // 0x1409d042d: mov rbx, rsi
    rbx = v3338;

    // 0x1409d0430: xor rbx, r10
    rbx = v3385;

    // 0x1409d0437: mov rcx, rbx
    rcx = v3396;

    // 0x1409d043e: mov r14, rbx
    r14 = v3396;

    // 0x1409d0474: mov r10, rsi
    r10 = v3338;

    // 0x1409d0477: xor r10, rdx
    r10 = v3463;

    // 0x1409d047e: mov rcx, r10
    rcx = v3485;

    // 0x1409d0485: mov rbx, r10
    rbx = v3485;

    // 0x1409d04ac: or rcx, r9
    rcx = v3456;

    // 0x1409d04c3: mov r10, rsi
    r10 = v3338;

    // 0x1409d04c6: xor r10, r9
    r10 = v3579;

    // 0x1409d04cd: mov rcx, r10
    rcx = v3590;

    // 0x1409d04d4: mov rbx, r10
    rbx = v3590;

    // 0x1409d0510: imul rax, r11
    rax = v3143;

    // 0x1409d0514: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1409d053a: mov rcx, rdx
    rcx = v3722;

    // 0x1409d053d: mov rbx, rdx
    rbx = v3722;

    // 0x1409d054a: imul rcx, rsi
    rcx = v3738;

    // 0x1409d054e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409d0559: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409d056e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1409d057a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1409d0586: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1409d0595: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1409d059d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1409d05a9: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1409d05b8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1409d05dc: imul rax, r8
    rax = t1;

    // 0x1409d05e0: mov rdx, rax
    rdx = v3884;

    // 0x1409d05f4: mov rax, r8
    rax = v3828;

    // 0x1409d05f7: imul rax, rcx
    rax = t2;

    // 0x1409d0602: lea rcx, [rax + r14]
    rcx = t3;

    // 0x1409d0606: imul rcx, r11
    rcx = v3911;

    // 0x1409d060a: add rax, rbx
    rax = t4;

    // 0x1409d060d: sub rax, rcx
    rax = t5;

    // 0x1409d0610: add rcx, rdx
    rcx = t6;

    // 0x1409d0613: imul rax, rsi
    rax = v3925;

    // 0x1409d0617: mov cl, byte ptr [rax + rcx]
    rcx = t7;

    // 0x1409d061a: mov rax, qword ptr [rbp - 0x20]
    rax = v2816;

    // 0x1409d0634: or r8, rax
    r8 = v3957;

    // 0x1409d063a: mov ebx, ecx
    rbx = t8;

    // 0x1409d063c: neg bl
    rbx = t9;

    // 0x1409d063e: and bl, 0x1f
    rbx = t9;

    // 0x1409d064b: shr cl, 5
    rcx = t7;

    // 0x1409d0683: mov rbx, rax
    rbx = v4111;

    // 0x1409d0686: xor rbx, r12
    rbx = v4124;

    // 0x1409d068d: mov rcx, rbx
    rcx = v4135;

    // 0x1409d0694: mov r15, rbx
    r15 = v4135;

    // 0x1409d06ab: mov rbx, rax
    rbx = v4111;

    // 0x1409d06ae: xor rbx, r13
    rbx = v4171;

    // 0x1409d06b5: mov rcx, rbx
    rcx = v4182;

    // 0x1409d06bc: mov rdx, rbx
    rdx = v4182;

    // 0x1409d06f2: mov r15, rax
    r15 = v4111;

    // 0x1409d06f9: xor r15, rbx
    r15 = v4252;

    // 0x1409d0700: mov rcx, r15
    rcx = v4274;

    // 0x1409d0707: mov r13, r15
    r13 = v4274;

    // 0x1409d0718: or r12, r11
    r12 = v3679;

    // 0x1409d073c: xor rax, rbx
    rax = v4347;

    // 0x1409d0743: mov rcx, rax
    rcx = v4356;

    // 0x1409d074a: mov r13, rax
    r13 = v4356;

    // 0x1409d0770: or rcx, r15
    rcx = v4345;

    // 0x1409d0773: or rcx, r12
    rcx = v4314;

    // 0x1409d0776: imul r14, rcx
    r14 = v3996;

    // 0x1409d0781: mov rax, r15
    rax = v4440;

    // 0x1409d078e: mov r14, rsi
    r14 = v3720;

    // 0x1409d0791: imul rax, rsi
    rax = v4454;

    // 0x1409d0799: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3830;

    // 0x1409d079d: mov rax, rsi
    rax = v4470;

    // 0x1409d07aa: and rax, rdi
    rax = t10;

    // 0x1409d07ad: lea rdx, [rsi + 0x11]
    rdx = t11;

    // 0x1409d07b1: and rdx, rdi
    rdx = t12;

    // 0x1409d07b4: mov r8, rsi
    r8 = v4470;

    // 0x1409d07b7: shr r8, 0x29
    r8 = t13;

    // 0x1409d07be: mov eax, r8d
    rax = t14;

    // 0x1409d07c1: adc eax, 0
    rax = t15;

    // 0x1409d07c4: shl rax, 0x29
    rax = t16;

    // 0x1409d07c8: or rax, rdx
    rax = t17;

    // 0x1409d07d2: mov rdx, rbx
    rdx = v4535;

    // 0x1409d07d5: sub rdx, rax
    rdx = t18;

    // 0x1409d07d8: imul rdx, rcx
    rdx = v4539;

    // 0x1409d07dc: mov rcx, r15
    rcx = v4440;

    // 0x1409d07df: sub rcx, rax
    rcx = t19;

    // 0x1409d07e2: add rax, rdx
    rax = t20;

    // 0x1409d07e5: sub rcx, rdx
    rcx = t21;

    // 0x1409d07e8: imul rcx, r14
    rcx = v4569;

    // 0x1409d07ec: mov rsi, r14
    rsi = v4462;

    // 0x1409d07ef: mov cl, byte ptr [rcx + rax]
    rcx = t22;

    // 0x1409d07f2: mov r12, qword ptr [rbp - 0x20]
    r12 = v2816;

    // 0x1409d0802: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2835;

    // 0x1409d080d: or rdi, rax
    rdi = v4589;

    // 0x1409d0810: mov r14, rbx
    r14 = v4535;

    // 0x1409d0816: mov eax, ecx
    rax = t23;

    // 0x1409d0818: neg al
    rax = t24;

    // 0x1409d081a: and al, 0x1f
    rax = t24;

    // 0x1409d0828: shr cl, 5
    rcx = t22;

    // 0x1409d0872: mov rdx, rax
    rdx = v4792;

    // 0x1409d0875: xor rdx, rbx
    rdx = v4799;

    // 0x1409d087c: mov rcx, rdx
    rcx = v4810;

    // 0x1409d0883: mov r15, rdx
    r15 = v4810;

    // 0x1409d089a: mov r10, rax
    r10 = v4792;

    // 0x1409d089d: xor r10, r9
    r10 = v4846;

    // 0x1409d08a4: mov rcx, r10
    rcx = v4857;

    // 0x1409d08ab: mov rdx, r10
    rdx = v4857;

    // 0x1409d08df: mov r10, rax
    r10 = v4792;

    // 0x1409d08e2: xor r10, r9
    r10 = v4927;

    // 0x1409d08e9: mov rcx, r10
    rcx = v4938;

    // 0x1409d08f0: mov r15, r10
    r15 = v4938;

    // 0x1409d08fa: or rbx, r11
    rbx = v3679;

    // 0x1409d0925: mov r11, rax
    r11 = v4792;

    // 0x1409d0928: xor r11, r10
    r11 = v5011;

    // 0x1409d092f: mov rcx, r11
    rcx = v5022;

    // 0x1409d0936: mov r15, r11
    r15 = v5022;

    // 0x1409d095c: or rcx, r9
    rcx = v5009;

    // 0x1409d095f: or rcx, rbx
    rcx = v4967;

    // 0x1409d0962: imul r14, rcx
    r14 = v4630;

    // 0x1409d097d: imul rdx, rsi
    rdx = v5124;

    // 0x1409d0986: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3830;

    // 0x1409d098a: lea rdx, [rdi + 0x12]
    rdx = t25;

    // 0x1409d0998: and rdx, r9
    rdx = t26;

    // 0x1409d099f: adc r8d, 0
    r8 = t27;

    // 0x1409d09a3: shl r8, 0x29
    r8 = t28;

    // 0x1409d09a7: or r8, rdx
    r8 = t29;

    // 0x1409d09b1: mov rdx, r11
    rdx = v5193;

    // 0x1409d09b4: sub rdx, r8
    rdx = t30;

    // 0x1409d09b7: imul rdx, rcx
    rdx = v5197;

    // 0x1409d09c9: add rcx, rdi
    rcx = t31;

    // 0x1409d09cc: sub rcx, r8
    rcx = t32;

    // 0x1409d09cf: lea rdi, [rdx + r8]
    rdi = t33;

    // 0x1409d09d3: sub rcx, rdx
    rcx = t34;

    // 0x1409d09e0: add rdx, rcx
    rdx = t35;

    // 0x1409d09e3: imul rdx, rsi
    rdx = v5246;

    // 0x1409d09f0: mov rdi, r10
    rdi = v5147;

    // 0x1409d0a05: mov r8, r12
    r8 = v4585;

    // 0x1409d0a0b: mov rsi, r11
    rsi = v5193;

    // 0x1409d0a60: mov r11, r10
    r11 = v5440;

    // 0x1409d0a63: xor r11, r14
    r11 = v5447;

    // 0x1409d0a6a: mov rcx, r11
    rcx = v5458;

    // 0x1409d0a71: mov r15, r11
    r15 = v5458;

    // 0x1409d0a88: mov r12, r10
    r12 = v5440;

    // 0x1409d0a8b: xor r12, r11
    r12 = v5494;

    // 0x1409d0a92: mov rcx, r12
    rcx = v5505;

    // 0x1409d0a99: mov rbx, r12
    rbx = v5505;

    // 0x1409d0acf: mov r15, r10
    r15 = v5440;

    // 0x1409d0ad2: xor r15, r11
    r15 = v5575;

    // 0x1409d0ad9: mov rcx, r15
    rcx = v5586;

    // 0x1409d0ae0: mov r12, r15
    r12 = v5586;

    // 0x1409d0af1: or r14, qword ptr [rbp - 0x50]
    r14 = v3204;

    // 0x1409d0b16: xor r10, r11
    r10 = v5659;

    // 0x1409d0b1d: mov rcx, r10
    rcx = v5668;

    // 0x1409d0b24: mov r12, r10
    r12 = v5668;

    // 0x1409d0b4a: or rcx, r15
    rcx = v5657;

    // 0x1409d0b4d: or rcx, r14
    rcx = v5626;

    // 0x1409d0b50: imul rcx, r8
    rcx = v5303;

    // 0x1409d0b54: mov r10, qword ptr [rbp - 0x18]
    r10 = v3802;

    // 0x1409d0b65: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3690;

    // 0x1409d0b6f: mov r14, r10
    r14 = v5754;

    // 0x1409d0b8c: mov r12, rax
    r12 = v5803;

    // 0x1409d0b95: mov r8, qword ptr [rbp - 0x80]
    r8 = v3661;

    // 0x1409d0b99: imul r10, r8
    r10 = v5793;

    // 0x1409d0b9d: add rcx, r10
    rcx = v5831;

    // 0x1409d0bc4: imul r10, r8
    r10 = v5881;

    // 0x1409d0bd5: mov r14, rax
    r14 = v5912;

    // 0x1409d0c40: mov r9, rdx
    r9 = v6048;

    // 0x1409d0c43: xor r9, rdi
    r9 = v6055;

    // 0x1409d0c4a: mov rcx, r9
    rcx = v6066;

    // 0x1409d0c51: mov rax, r9
    rax = v6066;

    // 0x1409d0c68: mov r10, rdx
    r10 = v6048;

    // 0x1409d0c6b: xor r10, r9
    r10 = v6102;

    // 0x1409d0c72: mov rcx, r10
    rcx = v6113;

    // 0x1409d0c79: mov r11, r10
    r11 = v6113;

    // 0x1409d0c98: mov r9, rdx
    r9 = v6048;

    // 0x1409d0c9b: xor r9, rdi
    r9 = v6157;

    // 0x1409d0ca2: mov rcx, r9
    rcx = v6168;

    // 0x1409d0ca9: mov r10, r9
    r10 = v6168;

    // 0x1409d0cba: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4581;

    // 0x1409d0cc1: imul r12, r13
    r12 = v5854;

    // 0x1409d0cc5: imul r14, r13
    r14 = v5920;

    // 0x1409d0d0e: mov r10, rdx
    r10 = v6048;

    // 0x1409d0d11: xor r10, rdi
    r10 = v6300;

    // 0x1409d0d18: mov rcx, r10
    rcx = v6311;

    // 0x1409d0d1f: mov r11, r10
    r11 = v6311;

    // 0x1409d0d60: xor rdx, rdi
    rdx = v6406;

    // 0x1409d0d67: mov rcx, rdx
    rcx = v6415;

    // 0x1409d0d6e: mov r10, rdx
    r10 = v6415;

    // 0x1409d0db8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2816;

    // 0x1409d0dbc: xor rdi, rdx
    rdi = v6519;

    // 0x1409d0dc3: mov rcx, rdi
    rcx = v6530;

    // 0x1409d0dca: mov rsi, rdi
    rsi = v6530;

    // 0x1409d0df2: imul r9, rax
    r9 = v6249;

    // 0x1409d0df6: mov rcx, rsi
    rcx = v6570;

    // 0x1409d0e13: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3338;

    // 0x1409d0e17: xor rsi, rdx
    rsi = v6632;

    // 0x1409d0e1e: mov rcx, rsi
    rcx = v6643;

    // 0x1409d0e25: mov rdi, rsi
    rdi = v6643;

    // 0x1409d0e3a: imul rax, qword ptr [rbp - 0x50]
    rax = v6624;

    // 0x1409d0e42: sub rdi, rax
    rdi = v6683;

    // 0x1409d0e5c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3763;

    // 0x1409d0e63: mov rsi, rbx
    rsi = v6722;

    // 0x1409d0e66: xor rsi, r9
    rsi = t36;

    // 0x1409d0e69: imul rsi, r9
    rsi = t37;

    // 0x1409d0e6d: mov rcx, rsi
    rcx = v6733;

    // 0x1409d0e70: shr rcx, 0x3c
    rcx = t38;

    // 0x1409d0e74: mov rdi, rsi
    rdi = v6733;

    // 0x1409d0e77: shr rdi, 0x20
    rdi = t39;

    // 0x1409d0e7b: shr rdi, cl
    rdi = t40;

    // 0x1409d0e7e: xor rdi, rsi
    rdi = t41;

    // 0x1409d0e8b: mov r11, rbx
    r11 = v6722;

    // 0x1409d0e8e: xor r11, r10
    r11 = t42;

    // 0x1409d0e91: imul r11, r10
    r11 = t43;

    // 0x1409d0e95: mov rcx, r11
    rcx = v6780;

    // 0x1409d0e98: shr rcx, 0x3c
    rcx = t44;

    // 0x1409d0e9c: mov rsi, r11
    rsi = v6780;

    // 0x1409d0e9f: shr rsi, 0x20
    rsi = t45;

    // 0x1409d0ea3: shr rsi, cl
    rsi = t46;

    // 0x1409d0ea6: imul rdi, r9
    rdi = t47;

    // 0x1409d0eaa: xor rsi, r11
    rsi = t48;

    // 0x1409d0ead: imul rsi, r10
    rsi = t49;

    // 0x1409d0eb1: xor rdi, rsi
    rdi = t50;

    // 0x1409d0ebe: mov r10, rbx
    r10 = v6722;

    // 0x1409d0ec1: xor r10, r9
    r10 = t51;

    // 0x1409d0ec4: imul r10, r9
    r10 = t52;

    // 0x1409d0ec8: mov rcx, r10
    rcx = v6842;

    // 0x1409d0ecb: shr rcx, 0x3c
    rcx = t53;

    // 0x1409d0ecf: mov r11, r10
    r11 = v6842;

    // 0x1409d0ed2: shr r11, 0x20
    r11 = t54;

    // 0x1409d0ed6: shr r11, cl
    r11 = t55;

    // 0x1409d0ee3: xor rcx, rdi
    rcx = t56;

    // 0x1409d0ee6: xor r11, r10
    r11 = t57;

    // 0x1409d0ee9: imul r11, r9
    r11 = t58;

    // 0x1409d0eed: xor r11, rsi
    r11 = t59;

    // 0x1409d0efa: xor r9, r11
    r9 = t60;

    // 0x1409d0efd: imul rdx, r8
    rdx = v6712;

    // 0x1409d0f03: or r9, rcx
    r9 = t61;

    // 0x1409d0f0a: sete dil
    rdi = t62;

    // 0x1409d0f18: mov r10, rbx
    r10 = v6722;

    // 0x1409d0f1b: xor r10, r9
    r10 = t63;

    // 0x1409d0f1e: imul r10, r9
    r10 = t64;

    // 0x1409d0f22: mov rcx, r10
    rcx = v6949;

    // 0x1409d0f25: shr rcx, 0x3c
    rcx = t65;

    // 0x1409d0f29: mov r11, r10
    r11 = v6949;

    // 0x1409d0f2c: shr r11, 0x20
    r11 = t66;

    // 0x1409d0f30: shr r11, cl
    r11 = t67;

    // 0x1409d0f33: xor r11, r10
    r11 = t68;

    // 0x1409d0f36: imul r11, r9
    r11 = t69;

    // 0x1409d0f3a: xor r11, rsi
    r11 = t70;

    // 0x1409d0f47: xor rcx, r11
    rcx = t71;

    // 0x1409d0f56: sete cl
    rcx = t72;

    // 0x1409d0f59: and ecx, edi
    rcx = t73;

    // 0x1409d0f5b: mov r11, rcx
    r11 = v7021;

    // 0x1409d0f6c: mov r9, rbx
    r9 = v6722;

    // 0x1409d0f6f: xor r9, rdi
    r9 = t74;

    // 0x1409d0f72: imul r9, rdi
    r9 = t75;

    // 0x1409d0f76: mov rcx, r9
    rcx = v7052;

    // 0x1409d0f79: shr rcx, 0x3c
    rcx = t76;

    // 0x1409d0f7d: mov r10, r9
    r10 = v7052;

    // 0x1409d0f80: shr r10, 0x20
    r10 = t77;

    // 0x1409d0f84: shr r10, cl
    r10 = t78;

    // 0x1409d0f87: xor r10, r9
    r10 = t79;

    // 0x1409d0f8a: imul r10, rdi
    r10 = t80;

    // 0x1409d0f8e: xor r10, rsi
    r10 = t81;

    // 0x1409d0f91: add rdx, rax
    rdx = v6907;

    // 0x1409d0f94: sub r10, rdx
    r10 = t82;

    // 0x1409d0fa1: add r8, r10
    r8 = t83;

    // 0x1409d0fa4: imul r8, r11
    r8 = t84;

    // 0x1409d0fa8: add r8, rdx
    r8 = t85;

    // 0x1409d0fb5: mov rax, qword ptr [rbp - 0x30]
    rax = v3776;

    // 0x1409d0fb9: mov rsi, rax
    rsi = v7139;

    // 0x1409d0fc3: mov rcx, rsi
    rcx = v7150;

    // 0x1409d0fca: mov r9, rsi
    r9 = v7150;

    // 0x1409d0fde: mov r10, rax
    r10 = v7139;

    // 0x1409d0fe8: mov rcx, r10
    rcx = v7190;

    // 0x1409d0fef: mov r11, r10
    r11 = v7190;

    // 0x1409d1021: mov rdi, rax
    rdi = v7139;

    // 0x1409d102b: mov rcx, rdi
    rcx = v7268;

    // 0x1409d1032: mov r10, rdi
    r10 = v7268;

    // 0x1409d105d: mov r10, rax
    r10 = v7139;

    // 0x1409d1067: mov rcx, r10
    rcx = v7335;

    // 0x1409d106e: mov r11, r10
    r11 = v7335;

    // 0x1409d1092: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3690;

    // 0x1409d10aa: sub r15, r8
    r15 = t86;

    // 0x1409d10ad: mov rsi, r15
    rsi = v7420;

    // 0x1409d10b0: imul rsi, rdx
    rsi = v7428;

    // 0x1409d10b4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3750;

    // 0x1409d10bb: add rdx, r8
    rdx = t87;

    // 0x1409d10be: add rdx, rsi
    rdx = t88;

    // 0x1409d10dc: mov rcx, rax
    rcx = v7477;

    // 0x1409d10e3: mov r10, rax
    r10 = v7477;

    // 0x1409d10ed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5835;

    // 0x1409d10f9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5893;

    // 0x1409d1100: mov r12, qword ptr [rbp - 0x100]
    r12 = v5941;

    // 0x1409d1107: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6214;

    // 0x1409d111c: sub r10, r8
    r10 = t89;

    // 0x1409d111f: sub r10, rsi
    r10 = t90;

    // 0x1409d112c: add rax, r10
    rax = t91;

    // 0x1409d1132: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2816;

    // 0x1409d113c: sub r15, rsi
    r15 = t92;

    // 0x1409d1143: mov rdi, r11
    rdi = v7582;

    // 0x1409d114a: add rdx, rax
    rdx = v7444;

    // 0x1409d114d: sub r15, rax
    r15 = v7605;

    // 0x1409d1158: mov r9, rax
    r9 = v7646;

    // 0x1409d115b: add r15, rdx
    r15 = v7630;

    // 0x1409d1169: mov rdx, rbx
    rdx = v6722;

    // 0x1409d116c: and rdx, rax
    rdx = t93;

    // 0x1409d116f: add rdx, qword ptr [rbp - 0x68]
    rdx = v7677;

    // 0x1409d117d: imul rax, rdx
    rax = t94;

    // 0x1409d118b: imul rcx, rdx
    rcx = t95;

    // 0x1409d118f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6281;

    // 0x1409d1193: or rdx, qword ptr [rbp - 0xe8]
    rdx = v6495;

    // 0x1409d119a: add rbx, rcx
    rbx = t96;

    // 0x1409d119d: mov r12, qword ptr [rbp - 0x38]
    r12 = v6382;

    // 0x1409d11a1: mov r8, r12
    r8 = v7721;

    // 0x1409d11a4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3204;

    // 0x1409d11a8: or r8, rsi
    r8 = v7725;

    // 0x1409d11ab: or r8, rdx
    r8 = v7727;

    // 0x1409d11b2: mov r11, rdx
    r11 = v7706;

    // 0x1409d11b9: mov rdx, r8
    rdx = v7734;

    // 0x1409d11bc: imul rdx, rbx
    rdx = v7713;

    // 0x1409d11c0: add rax, rdx
    rax = t97;

    // 0x1409d11c3: mov r15, qword ptr [rbp - 0x58]
    r15 = v7508;

    // 0x1409d11c7: add rcx, r15
    rcx = v7700;

    // 0x1409d11ca: sub rcx, rdx
    rcx = t98;

    // 0x1409d11cd: sub rbx, rdx
    rbx = t99;

    // 0x1409d11d0: mov r10, qword ptr [rbp - 0x80]
    r10 = v3661;

    // 0x1409d11d4: or r10, qword ptr [rbp - 0x40]
    r10 = t100;

    // 0x1409d11d8: imul rcx, r10
    rcx = t101;

    // 0x1409d11dc: add rax, rcx
    rax = t102;

    // 0x1409d11df: mov rdx, rbx
    rdx = v7797;

    // 0x1409d11e2: sub rdx, rcx
    rdx = t103;

    // 0x1409d11e5: mov r8, r9
    r8 = v7652;

    // 0x1409d11e8: mov r14, r9
    r14 = v7652;

    // 0x1409d11eb: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7400;

    // 0x1409d11f2: or r8, r13
    r8 = v7840;

    // 0x1409d11f5: or r8, rdi
    r8 = v7842;

    // 0x1409d11f8: imul rdx, r8
    rdx = v7828;

    // 0x1409d11fc: add rdx, rax
    rdx = t104;

    // 0x1409d1214: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3789;

    // 0x1409d121b: imul rdi, rbx
    rdi = t105;

    // 0x1409d121f: mov r9, r10
    r9 = v7807;

    // 0x1409d1222: or r9, rsi
    r9 = t106;

    // 0x1409d1225: mov rsi, r9
    rsi = v7891;

    // 0x1409d1228: or rsi, r12
    rsi = v7898;

    // 0x1409d122b: or rsi, r11
    rsi = v7900;

    // 0x1409d122e: imul rsi, rbx
    rsi = t107;

    // 0x1409d1240: imul rcx, rsi
    rcx = t108;

    // 0x1409d1244: add rcx, rdi
    rcx = t109;

    // 0x1409d1247: imul rsi, rax
    rsi = t110;

    // 0x1409d1255: imul rax, rbx
    rax = t111;

    // 0x1409d1259: add rax, rsi
    rax = t112;

    // 0x1409d125c: imul rdx, rbx
    rdx = t113;

    // 0x1409d1260: add rdx, rsi
    rdx = t114;

    // 0x1409d1263: imul rax, r13
    rax = v7944;

    // 0x1409d1267: add rcx, rax
    rcx = t115;

    // 0x1409d126a: movzx edi, byte ptr [rbp - 0xb8]
    rdi = t116;

    // 0x1409d127b: imul rsi, rdi
    rsi = t117;

    // 0x1409d127f: add rsi, rdx
    rsi = t118;

    // 0x1409d1282: add rdx, rdi
    rdx = t119;

    // 0x1409d1285: sub rdx, rax
    rdx = t120;

    // 0x1409d1288: sub rsi, rax
    rsi = t121;

    // 0x1409d128b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7582;

    // 0x1409d1293: add rcx, rdx
    rcx = v7968;

    // 0x1409d1296: sub rsi, rdx
    rsi = v8009;

    // 0x1409d129d: mov r11, r14
    r11 = v7838;

    // 0x1409d12a0: add rsi, rcx
    rsi = v8023;

    // 0x1409d12a3: mov r12, qword ptr [rbp - 0x148]
    r12 = v3164;

    // 0x1409d12aa: or r12, qword ptr [rbp - 0x140]
    r12 = v2970;

    // 0x1409d12b1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2816;

    // 0x1409d12b5: mov rcx, rdx
    rcx = v8062;

    // 0x1409d12b8: sub rcx, r15
    rcx = v8064;

    // 0x1409d12bd: or r12, qword ptr [rbp - 0x150]
    r12 = v3061;

    // 0x1409d12cd: or rax, r10
    rax = v7807;

    // 0x1409d12d4: mov r10, rdx
    r10 = v8062;

    // 0x1409d12e1: add r10, qword ptr [rbp - 0x78]
    r10 = v5258;

    // 0x1409d12e5: add rax, r15
    rax = v7779;

    // 0x1409d12f6: sub rcx, rax
    rcx = v8137;

    // 0x1409d12f9: mov rdx, rcx
    rdx = v8141;

    // 0x1409d1300: sub r10, rax
    r10 = v8119;

    // 0x1409d1303: sub r10, rdx
    r10 = v8155;

    // 0x1409d1306: sub rcx, rdx
    rcx = v8141;

    // 0x1409d1309: add rdx, rax
    rdx = v8127;

    // 0x1409d130c: mov rax, r10
    rax = v8163;

    // 0x1409d1313: sub rcx, rax
    rcx = v8171;

    // 0x1409d1316: add rdx, rax
    rdx = v8189;

    // 0x1409d131d: add rdx, rcx
    rdx = v8209;

    // 0x1409d1322: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6998;

    // 0x1409d1329: or rcx, qword ptr [rbp - 0x60]
    rcx = t122;

    // 0x1409d132d: setne al
    rax = t123;

    // 0x1409d1332: mov r10, qword ptr [rbp - 0x128]
    r10 = v3639;

    // 0x1409d1339: or r10, qword ptr [rbp - 0x130]
    r10 = v3559;

    // 0x1409d1340: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1409d1347: mov r10, qword ptr [rbp - 0x30]
    r10 = v7654;

    // 0x1409d134f: mov r10, qword ptr [rbp - 0x88]
    r10 = v7860;

    // 0x1409d137a: imul rdx, qword ptr [rbp - 0x120]
    rdx = t124;

    // 0x1409d1384: mov r15, qword ptr [rbp - 0x68]
    r15 = v7734;

    // 0x1409d138b: or rcx, r8
    rcx = v7849;

    // 0x1409d138e: imul rdx, rcx
    rdx = v8323;

    // 0x1409d1392: add rdx, qword ptr [rbp - 0x118]
    rdx = t125;

    // 0x1409d13a1: or r9, r8
    r9 = t126;

    // 0x1409d13a4: or r9, qword ptr [rbp - 0x38]
    r9 = v8368;

    // 0x1409d13a8: or r9, qword ptr [rbp - 0x18]
    r9 = v8375;

    // 0x1409d13b6: imul rcx, r9
    rcx = t127;

    // 0x1409d13c4: add rdx, rcx
    rdx = t128;

    // 0x1409d13d7: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t129;

    // 0x1409d13e7: imul rcx, rdx
    rcx = t130;

    // 0x1409d13eb: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3843;

    // 0x1409d13f2: sub rcx, rsi
    rcx = t131;

    // 0x1409d13f5: imul rcx, r13
    rcx = v8431;

    // 0x1409d13f9: mov r9, r13
    r9 = v7840;

    // 0x1409d13fc: add rcx, rsi
    rcx = t132;

    // 0x1409d13ff: mov rsi, rdi
    rsi = v7977;

    // 0x1409d1402: imul rdi, rdx
    rdi = t133;

    // 0x1409d1406: sub rsi, rcx
    rsi = t134;

    // 0x1409d140d: sub rdi, rcx
    rdi = t135;

    // 0x1409d1410: add rcx, rsi
    rcx = v8445;

    // 0x1409d1413: sub rdi, rsi
    rdi = v8471;

    // 0x1409d141a: add rdi, rcx
    rdi = v8479;

    // 0x1409d1433: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3856;

    // 0x1409d143a: sub rsi, rcx
    rsi = t136;

    // 0x1409d1447: add rdx, rsi
    rdx = t137;

    // 0x1409d144a: or r8, rax
    r8 = v7849;

    // 0x1409d144d: imul r8, rdx
    r8 = v8539;

    // 0x1409d145e: add rax, r8
    rax = t138;

    // 0x1409d1487: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3750;

    // 0x1409d14c3: mov r13, qword ptr [rbp - 0x50]
    r13 = v3204;

    // 0x1409d14d7: imul r8, r15
    r8 = v8708;

    // 0x1409d14e8: imul rbx, qword ptr [rbp - 0x80]
    rbx = v8716;

    // 0x1409d14fd: imul r14, qword ptr [rbp - 0x40]
    r14 = t139;

    // 0x1409d1502: sub r8, r14
    r8 = t140;

    // 0x1409d150f: add rdi, r8
    rdi = t141;

    // 0x1409d1512: imul rdi, r9
    rdi = v8760;

    // 0x1409d1588: imul rax, r15
    rax = v8930;

    // 0x1409d158c: sub r8, rdi
    r8 = t142;

    // 0x1409d1599: add rcx, r8
    rcx = t143;

    // 0x1409d15a1: sub r8, rcx
    r8 = v8936;

    // 0x1409d15ae: add r8, rdx
    r8 = t144;

    // 0x1409d15bf: add rax, r14
    rax = t145;

    // 0x1409d15c2: add rax, rdi
    rax = t146;

    // 0x1409d15c5: add rax, rcx
    rax = v9004;

    // 0x1409d15c8: add rax, r8
    rax = v9012;

    // 0x1409d15d5: add rcx, rax
    rcx = t147;

    // 0x1409d15d8: add rcx, qword ptr [rbp - 0x30]
    rcx = t148;

    // 0x1409d15e3: pop rbp
    rbp = v2057;

    // 0x141864b13: mov rbp, rsp
    rbp = v9059;

    // 0x141864b16: sub rsp, 0x370
    rsp = 0x7fff001feac0;

    // 0x141864b1d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141864b29: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8499;

    // 0x141864b4d: mov rbx, rax
    rbx = v9111;

    // 0x141864b6b: imul rcx, rsi
    rcx = t149;

    // 0x141864b76: movzx ecx, cl
    rcx = t150;

    // 0x141864b83: mov r10, rcx
    r10 = v9160;

    // 0x141864b86: mov rdi, rcx
    rdi = v9160;

    // 0x141864b89: xor r10, rsi
    r10 = t151;

    // 0x141864b8c: imul r10, rsi
    r10 = t152;

    // 0x141864b90: mov rcx, r10
    rcx = v9175;

    // 0x141864b93: shr rcx, 0x3c
    rcx = t153;

    // 0x141864b97: mov r9, r10
    r9 = v9175;

    // 0x141864b9a: shr r9, 0x20
    r9 = t154;

    // 0x141864b9e: shr r9, cl
    r9 = t155;

    // 0x141864bab: xor r9, r10
    r9 = t156;

    // 0x141864bae: imul r9, rsi
    r9 = t157;

    // 0x141864bbc: mov r11, rdi
    r11 = v9166;

    // 0x141864bbf: mov rsi, rdi
    rsi = v9166;

    // 0x141864bc2: xor r11, r10
    r11 = t158;

    // 0x141864bc5: imul r11, r10
    r11 = t159;

    // 0x141864bc9: mov rcx, r11
    rcx = v9238;

    // 0x141864bcc: shr rcx, 0x3c
    rcx = t160;

    // 0x141864bd0: mov rdi, r11
    rdi = v9238;

    // 0x141864bd3: shr rdi, 0x20
    rdi = t161;

    // 0x141864bd7: shr rdi, cl
    rdi = t162;

    // 0x141864bdd: xor rdi, r11
    rdi = t163;

    // 0x141864be0: imul rdi, r10
    rdi = t164;

    // 0x141864be4: xor r9, rdi
    r9 = t165;

    // 0x141864bf6: sete bl
    rbx = t166;

    // 0x141864c09: mov r10, rsi
    r10 = v9229;

    // 0x141864c10: xor r10, r9
    r10 = t167;

    // 0x141864c13: imul r10, r9
    r10 = t168;

    // 0x141864c17: mov rcx, r10
    rcx = v9341;

    // 0x141864c1a: shr rcx, 0x3c
    rcx = t169;

    // 0x141864c1e: mov r11, r10
    r11 = v9341;

    // 0x141864c21: shr r11, 0x20
    r11 = t170;

    // 0x141864c25: shr r11, cl
    r11 = t171;

    // 0x141864c28: xor r11, r10
    r11 = t172;

    // 0x141864c2b: imul r11, r9
    r11 = t173;

    // 0x141864c2f: xor r11, rdi
    r11 = t174;

    // 0x141864c46: sete r9b
    r9 = t175;

    // 0x141864c4a: mov r14d, r9d
    r14 = t176;

    // 0x141864c5e: mov r10, rsi
    r10 = v9229;

    // 0x141864c61: xor r10, r9
    r10 = t177;

    // 0x141864c64: imul r10, r9
    r10 = t178;

    // 0x141864c68: mov rcx, r10
    rcx = v9439;

    // 0x141864c6b: shr rcx, 0x3c
    rcx = t179;

    // 0x141864c6f: mov r11, r10
    r11 = v9439;

    // 0x141864c72: shr r11, 0x20
    r11 = t180;

    // 0x141864c76: shr r11, cl
    r11 = t181;

    // 0x141864c79: xor r11, r10
    r11 = t182;

    // 0x141864c7c: imul r11, r9
    r11 = t183;

    // 0x141864c80: mov ecx, r14d
    rcx = t176;

    // 0x141864c83: and ecx, ebx
    rcx = t184;

    // 0x141864c85: mov rsi, rcx
    rsi = v9482;

    // 0x141864c88: xor r11, rdi
    r11 = t185;

    // 0x141864c9d: sete cl
    rcx = t186;

    // 0x141864ca6: and esi, ecx
    rsi = t187;

    // 0x141864caf: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141864cb7: mov rcx, r9
    rcx = v9538;

    // 0x141864cba: shr rcx, 0x24
    rcx = t188;

    // 0x141864cbe: mov r15, rcx
    r15 = v9542;

    // 0x141864cc1: mov rcx, r9
    rcx = v9538;

    // 0x141864cc4: neg rcx
    rcx = t189;

    // 0x141864cd1: and rcx, r10
    rcx = t190;

    // 0x141864cd4: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8213;

    // 0x141864cf2: mov rbx, r11
    rbx = v9589;

    // 0x141864cf5: sub rbx, r9
    rbx = t191;

    // 0x141864cf8: mov r14, r9
    r14 = v9538;

    // 0x141864d06: mov r9d, r15d
    r9 = t192;

    // 0x141864d09: sbb r9d, -1
    r9 = t193;

    // 0x141864d0d: mov rcx, rbx
    rcx = v9598;

    // 0x141864d10: and rcx, r10
    rcx = t194;

    // 0x141864d16: sbb r9d, 0
    r9 = t195;

    // 0x141864d1a: neg r9d
    r9 = t196;

    // 0x141864d1d: dec rbx
    rbx = t197;

    // 0x141864d20: and rbx, r10
    rbx = t198;

    // 0x141864d26: mov r11d, r9d
    r11 = t196;

    // 0x141864d29: adc r11d, -1
    r11 = t199;

    // 0x141864d2d: lea rbx, [r14 + 1]
    rbx = t200;

    // 0x141864d31: and rbx, r10
    rbx = t201;

    // 0x141864d3b: shr r11d, 0x1b
    r11 = t202;

    // 0x141864d3f: and r11d, 1
    r11 = t203;

    // 0x141864d47: adc r15d, 0
    r15 = t204;

    // 0x141864d52: shl r9, 0x24
    r9 = t205;

    // 0x141864d56: or r9, rcx
    r9 = t206;

    // 0x141864d59: mov ebx, r15d
    rbx = t204;

    // 0x141864d5c: shr ebx, 0x1b
    rbx = t207;

    // 0x141864d5f: and ebx, 1
    rbx = t208;

    // 0x141864d62: mov r10d, ebx
    r10 = t208;

    // 0x141864d65: and r10b, r11b
    r10 = t209;

    // 0x141864d72: mov rdi, r12
    rdi = v8255;

    // 0x141864d75: mov r12, r9
    r12 = v9778;

    // 0x141864d78: xor r12, r14
    r12 = t210;

    // 0x141864d7b: imul r12, r14
    r12 = t211;

    // 0x141864d7f: mov rcx, r12
    rcx = v9825;

    // 0x141864d82: shr rcx, 0x3c
    rcx = t212;

    // 0x141864d86: mov r15, r12
    r15 = v9825;

    // 0x141864d89: shr r15, 0x20
    r15 = t213;

    // 0x141864d8d: shr r15, cl
    r15 = t214;

    // 0x141864d90: xor r10b, r11b
    r10 = t215;

    // 0x141864d93: xor r15, r12
    r15 = t216;

    // 0x141864d96: imul r15, r14
    r15 = t217;

    // 0x141864da4: mov r12, r9
    r12 = v9778;

    // 0x141864da7: xor r12, r14
    r12 = t218;

    // 0x141864daa: imul r12, r14
    r12 = t219;

    // 0x141864dae: mov rcx, r12
    rcx = v9883;

    // 0x141864db1: shr rcx, 0x3c
    rcx = t220;

    // 0x141864db5: mov r11, r12
    r11 = v9883;

    // 0x141864db8: shr r11, 0x20
    r11 = t221;

    // 0x141864dbc: shr r11, cl
    r11 = t222;

    // 0x141864dbf: xor r11, r12
    r11 = t223;

    // 0x141864dc2: imul r11, r14
    r11 = t224;

    // 0x141864dc6: xor r15, r11
    r15 = t225;

    // 0x141864dd3: xor r14, r15
    r14 = t226;

    // 0x141864de0: mov r12, r9
    r12 = v9778;

    // 0x141864de3: xor r12, r15
    r12 = t227;

    // 0x141864de6: imul r12, r15
    r12 = t228;

    // 0x141864dea: mov rcx, r12
    rcx = v9950;

    // 0x141864ded: shr rcx, 0x3c
    rcx = t229;

    // 0x141864df1: mov r13, r12
    r13 = v9950;

    // 0x141864df4: shr r13, 0x20
    r13 = t230;

    // 0x141864df8: shr r13, cl
    r13 = t231;

    // 0x141864dfb: xor r13, r12
    r13 = t232;

    // 0x141864dfe: imul r13, r15
    r13 = t233;

    // 0x141864e02: xor r13, r11
    r13 = t234;

    // 0x141864e0f: xor r15, r13
    r15 = t235;

    // 0x141864e1c: xor r9, r12
    r9 = t236;

    // 0x141864e1f: imul r9, r12
    r9 = t237;

    // 0x141864e23: mov rcx, r9
    rcx = v10015;

    // 0x141864e26: shr rcx, 0x3c
    rcx = t238;

    // 0x141864e2a: mov r13, r9
    r13 = v10015;

    // 0x141864e2d: shr r13, 0x20
    r13 = t239;

    // 0x141864e31: shr r13, cl
    r13 = t240;

    // 0x141864e34: or r15, r14
    r15 = t241;

    // 0x141864e37: xor r13, r9
    r13 = t242;

    // 0x141864e3a: imul r13, r12
    r13 = t243;

    // 0x141864e3e: xor r13, r11
    r13 = t244;

    // 0x141864e4b: xor rcx, r13
    rcx = t245;

    // 0x141864e4e: or rcx, r15
    rcx = t246;

    // 0x141864e51: not r10b
    r10 = t247;

    // 0x141864e54: setne cl
    rcx = t248;

    // 0x141864e57: and cl, r10b
    rcx = t249;

    // 0x141864e5a: and bl, cl
    rbx = t250;

    // 0x141864e5c: xor bl, cl
    rbx = t251;

    // 0x141864e5e: movzx ecx, bl
    rcx = t252;

    // 0x141864e68: or rcx, rsi
    rcx = t253;

    // 0x141864e6b: imul rcx, r8
    rcx = t254;

    // 0x141864e93: mov rsi, rdx
    rsi = v9107;

    // 0x141864eab: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9111;

    // 0x141864eb6: sub rax, rcx
    rax = t255;

    // 0x141864eb9: add rdx, rcx
    rdx = t256;

    // 0x141864ebc: mov r10, rdx
    r10 = v10218;

    // 0x141864ec9: mov r13, rdi
    r13 = v9814;

    // 0x141864eed: mov r8, rcx
    r8 = v10265;

    // 0x141864ef0: mov r12, rcx
    r12 = v10265;

    // 0x141864efa: mov rcx, r8
    rcx = v10285;

    // 0x141864f01: mov rbx, r8
    rbx = v10285;

    // 0x141864f0b: add r10, rax
    r10 = v10226;

    // 0x141864f23: mov rdx, r12
    rdx = v10276;

    // 0x141864f2d: mov rcx, rdx
    rcx = v10355;

    // 0x141864f34: mov r8, rdx
    r8 = v10355;

    // 0x141864f74: mov r8, r12
    r8 = v10276;

    // 0x141864f7e: mov rcx, r8
    rcx = v10462;

    // 0x141864f85: mov r9, r8
    r9 = v10462;

    // 0x141864fbc: mov r9, r12
    r9 = v10276;

    // 0x141864fc6: mov rcx, r9
    rcx = v10556;

    // 0x141864fcd: mov r10, r9
    r10 = v10556;

    // 0x141865003: mov r10, r12
    r10 = v10276;

    // 0x14186500d: mov rcx, r10
    rcx = v10643;

    // 0x141865014: mov r8, r10
    r8 = v10643;

    // 0x14186501b: shr r8, cl
    r8 = v10658;

    // 0x141865024: mov r15, r11
    r15 = v10679;

    // 0x14186503f: mov r9, r12
    r9 = v10276;

    // 0x141865049: mov rcx, r9
    rcx = v10721;

    // 0x141865050: mov r11, r9
    r11 = v10721;

    // 0x14186508a: mov r8, r12
    r8 = v10276;

    // 0x14186509b: mov rcx, r8
    rcx = v10826;

    // 0x1418650a2: mov r9, r8
    r9 = v10826;

    // 0x1418650e9: mov r8, r12
    r8 = v10276;

    // 0x1418650f3: mov rcx, r8
    rcx = v10940;

    // 0x1418650fa: mov r9, r8
    r9 = v10940;

    // 0x14186512f: mov r12, r13
    r12 = v10234;

    // 0x141865132: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x141865140: mov r9, rax
    r9 = v11027;

    // 0x141865143: xor r9, r8
    r9 = t257;

    // 0x141865146: imul r9, r8
    r9 = t258;

    // 0x14186514a: mov rcx, r9
    rcx = v11040;

    // 0x14186514d: shr rcx, 0x3c
    rcx = t259;

    // 0x141865151: mov r13, r9
    r13 = v11040;

    // 0x141865154: shr r13, 0x20
    r13 = t260;

    // 0x141865158: shr r13, cl
    r13 = t261;

    // 0x14186515b: xor r13, r9
    r13 = t262;

    // 0x14186515e: imul r13, r8
    r13 = t263;

    // 0x14186516c: mov r9, rax
    r9 = v11027;

    // 0x14186516f: xor r9, r8
    r9 = t264;

    // 0x141865172: imul r9, r8
    r9 = t265;

    // 0x141865176: mov rcx, r9
    rcx = v11091;

    // 0x141865179: shr rcx, 0x3c
    rcx = t266;

    // 0x14186517d: mov r10, r9
    r10 = v11091;

    // 0x141865180: shr r10, 0x20
    r10 = t267;

    // 0x141865184: shr r10, cl
    r10 = t268;

    // 0x141865187: xor r10, r9
    r10 = t269;

    // 0x14186518a: imul r10, r8
    r10 = t270;

    // 0x141865198: mov rdi, rsi
    rdi = v11145;

    // 0x1418651a2: xor r10, r13
    r10 = t271;

    // 0x1418651b2: sete dl
    rdx = t272;

    // 0x1418651c5: mov r9, rax
    r9 = v11027;

    // 0x1418651c8: mov rsi, rax
    rsi = v11027;

    // 0x1418651cf: xor r9, r8
    r9 = t273;

    // 0x1418651d2: imul r9, r8
    r9 = t274;

    // 0x1418651d6: mov rcx, r9
    rcx = v11212;

    // 0x1418651d9: shr rcx, 0x3c
    rcx = t275;

    // 0x1418651dd: mov r10, r9
    r10 = v11212;

    // 0x1418651e0: shr r10, 0x20
    r10 = t276;

    // 0x1418651e4: shr r10, cl
    r10 = t277;

    // 0x1418651e7: xor r10, r9
    r10 = t278;

    // 0x1418651ea: imul r10, r8
    r10 = t279;

    // 0x1418651ee: xor r10, r13
    r10 = t280;

    // 0x1418651fe: sete al
    rax = t281;

    // 0x141865211: mov r9, rsi
    r9 = v11192;

    // 0x141865214: xor r9, r8
    r9 = t282;

    // 0x141865217: imul r9, r8
    r9 = t283;

    // 0x14186521b: mov rcx, r9
    rcx = v11286;

    // 0x14186521e: shr rcx, 0x3c
    rcx = t284;

    // 0x141865222: mov r10, r9
    r10 = v11286;

    // 0x141865225: shr r10, 0x20
    r10 = t285;

    // 0x141865229: shr r10, cl
    r10 = t286;

    // 0x14186522c: xor r10, r9
    r10 = t287;

    // 0x14186522f: imul r10, r8
    r10 = t288;

    // 0x141865233: xor r10, r13
    r10 = t289;

    // 0x141865243: sete r8b
    r8 = t290;

    // 0x14186524e: and al, dl
    rax = t291;

    // 0x141865250: and al, r8b
    rax = t292;

    // 0x141865253: movzx ecx, al
    rcx = t293;

    // 0x141865260: or r15, qword ptr [rbp - 0x78]
    r15 = v10397;

    // 0x141865268: mov rax, r15
    rax = v11385;

    // 0x14186526b: or rax, rdi
    rax = v11152;

    // 0x141865275: or rax, rcx
    rax = v11367;

    // 0x141865297: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9229;

    // 0x14186529b: xor rdx, r10
    rdx = t294;

    // 0x14186529e: imul rdx, r10
    rdx = t295;

    // 0x1418652a2: mov rcx, rdx
    rcx = v11458;

    // 0x1418652a5: shr rcx, 0x3c
    rcx = t296;

    // 0x1418652a9: mov rax, rdx
    rax = v11458;

    // 0x1418652ac: shr rax, 0x20
    rax = t297;

    // 0x1418652b0: shr rax, cl
    rax = t298;

    // 0x1418652bd: add rcx, r8
    rcx = v11487;

    // 0x1418652c0: mov r14, rcx
    r14 = v11489;

    // 0x1418652c3: xor rax, rdx
    rax = t299;

    // 0x1418652c6: imul rax, r10
    rax = t300;

    // 0x1418652d9: mov r15, rdx
    r15 = v11510;

    // 0x1418652e3: mov rcx, r15
    rcx = v11523;

    // 0x1418652ea: mov r10, r15
    r10 = v11523;

    // 0x1418652f4: xor rax, qword ptr [rbp - 0x60]
    rax = t301;

    // 0x1418652f8: mov r9, rax
    r9 = v11552;

    // 0x141865313: mov r15, rdx
    r15 = v11510;

    // 0x14186531d: mov rcx, r15
    rcx = v11594;

    // 0x141865324: mov r8, r15
    r8 = v11594;

    // 0x14186534f: mov rdi, rdx
    rdi = v11510;

    // 0x141865359: mov rcx, rdi
    rcx = v11661;

    // 0x141865360: mov r10, rdi
    r10 = v11661;

    // 0x141865381: mov rsi, r12
    rsi = v11025;

    // 0x141865384: imul r14, qword ptr [r12 + 0x50]
    r14 = t302;

    // 0x14186539b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v9520;

    // 0x1418653a2: imul rdi, rax
    rdi = t303;

    // 0x1418653a6: add rdi, qword ptr [r12 + 0xc0]
    rdi = t304;

    // 0x1418653bf: add r14, r9
    r14 = t305;

    // 0x1418653c2: imul r14, rax
    r14 = t306;

    // 0x1418653d0: sub r12, r14
    r12 = t307;

    // 0x1418653d3: imul r12, qword ptr [rbp - 0x190]
    r12 = t308;

    // 0x1418653ef: mov rax, rdx
    rax = v11510;

    // 0x1418653f9: mov rcx, rax
    rcx = v11816;

    // 0x141865400: mov r15, rax
    r15 = v11816;

    // 0x141865426: mov rdi, rcx
    rdi = v11880;

    // 0x14186543a: mov rcx, rdx
    rcx = v11893;

    // 0x141865441: mov r15, rdx
    r15 = v11893;

    // 0x14186545f: lea r10, [r14 + r12]
    r10 = t309;

    // 0x141865463: sub r15, r10
    r15 = t310;

    // 0x141865470: add r8, r15
    r8 = t311;

    // 0x141865481: sub r9, r10
    r9 = t312;

    // 0x141865484: sub r9, r8
    r9 = v11984;

    // 0x141865491: mov r15, qword ptr [rbp - 0x138]
    r15 = v10276;

    // 0x141865498: mov rdx, r15
    rdx = v12002;

    // 0x1418654a2: mov rcx, rdx
    rcx = v12013;

    // 0x1418654a9: mov rdi, rdx
    rdi = v12013;

    // 0x1418654c9: mov rax, rdi
    rax = v12053;

    // 0x1418654cc: sub rax, r10
    rax = t313;

    // 0x1418654cf: sub rax, r8
    rax = v12077;

    // 0x1418654d2: sub rax, r9
    rax = v12085;

    // 0x1418654e6: mov rcx, r15
    rcx = v12110;

    // 0x1418654ed: mov rdi, r15
    rdi = v12110;

    // 0x141865501: add rbx, rax
    rbx = t314;

    // 0x14186551d: mov rdx, rdi
    rdx = v12160;

    // 0x141865520: sub rdx, r10
    rdx = t315;

    // 0x141865523: sub rdx, r8
    rdx = v12184;

    // 0x141865526: sub rdx, r9
    rdx = v12192;

    // 0x141865529: sub rdx, rbx
    rdx = v12200;

    // 0x141865536: mov rax, qword ptr [rbp - 0x40]
    rax = v11027;

    // 0x14186553a: xor rax, r11
    rax = t316;

    // 0x14186553d: imul rax, r11
    rax = t317;

    // 0x141865541: mov rcx, rax
    rcx = v12227;

    // 0x141865544: shr rcx, 0x3c
    rcx = t318;

    // 0x141865548: mov r15, rax
    r15 = v12227;

    // 0x14186554b: shr r15, 0x20
    r15 = t319;

    // 0x14186554f: shr r15, cl
    r15 = t320;

    // 0x14186555c: add rdi, rdx
    rdi = t321;

    // 0x14186555f: xor r15, rax
    r15 = t322;

    // 0x141865562: imul r15, r11
    r15 = t323;

    // 0x141865566: xor r15, r13
    r15 = t324;

    // 0x141865570: sub r15, r10
    r15 = t325;

    // 0x141865573: mov r10, qword ptr [rbp - 0x228]
    r10 = v11145;

    // 0x14186557e: sub r15, r8
    r15 = v12295;

    // 0x141865581: sub r15, r9
    r15 = v12309;

    // 0x141865584: sub r15, rbx
    r15 = v12317;

    // 0x141865587: sub r15, rdi
    r15 = v12325;

    // 0x141865594: add rdx, r15
    rdx = t326;

    // 0x141865597: mov r11, rsi
    r11 = v11717;

    // 0x14186559a: mov rax, qword ptr [rsi]
    rax = v8257;

    // 0x1418655a4: add r14, rax
    r14 = t327;

    // 0x1418655a7: add r14, r12
    r14 = t328;

    // 0x1418655aa: add r14, r8
    r14 = v12374;

    // 0x1418655ad: add r14, r9
    r14 = v12382;

    // 0x1418655b0: add r14, rbx
    r14 = v12390;

    // 0x1418655b3: add r14, rdi
    r14 = v12398;

    // 0x1418655b6: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v11367;

    // 0x1418655cb: add r14, rax
    r14 = t329;

    // 0x1418655ce: add r14, rdx
    r14 = v12422;

    // 0x141865602: mov r12, r8
    r12 = v12493;

    // 0x141865631: mov r14, r8
    r14 = v12525;

    // 0x141865653: mov rax, rcx
    rax = v12614;

    // 0x141865656: mov r8, rcx
    r8 = v12614;

    // 0x14186568a: lea rax, [r14 + rax]
    rax = v12586;

    // 0x1418656ad: or rax, rcx
    rax = v12780;

    // 0x1418656c9: mov rax, qword ptr [r11 + 8]
    rax = v8270;

    // 0x1418656cd: sub rcx, rax
    rcx = t330;

    // 0x1418656d5: imul r8, rax
    r8 = t331;

    // 0x1418656d9: sub r8, rcx
    r8 = v12827;

    // 0x1418656e0: add r8, rcx
    r8 = v12823;

    // 0x1418656e3: add rax, r8
    rax = v12813;

    // 0x1418656ed: add r8, rax
    r8 = v12851;

    // 0x1418656f7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10612;

    // 0x1418656ff: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v9107;

    // 0x14186571d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10996;

    // 0x141865750: imul rax, rcx
    rax = v12980;

    // 0x141865761: imul rcx, qword ptr [rbp - 0x40]
    rcx = v11027;

    // 0x14186577a: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x141865781: mov rdx, rcx
    rdx = v13028;

    // 0x141865784: and rdx, 0xffffffffffff0000
    rdx = t332;

    // 0x14186578e: or rdi, rdx
    rdi = t333;

    // 0x14186579b: imul rax, rdi
    rax = t334;

    // 0x1418657a9: imul r8, rdi
    r8 = t335;

    // 0x1418657b7: imul rdx, rcx
    rdx = t336;

    // 0x1418657bb: add rdx, r8
    rdx = t337;

    // 0x1418657be: imul rdx, qword ptr [rbp - 0x1c8]
    rdx = t338;

    // 0x1418657c6: add rax, rdx
    rax = t339;

    // 0x1418657c9: sub r8, rdx
    r8 = t340;

    // 0x1418657d6: imul rdx, rcx
    rdx = t341;

    // 0x1418657da: add rdx, r8
    rdx = t342;

    // 0x1418657dd: add r8, rcx
    r8 = t343;

    // 0x1418657e0: imul rdx, qword ptr [rbp - 0x190]
    rdx = t344;

    // 0x1418657e8: add rax, rdx
    rax = t345;

    // 0x1418657eb: sub r8, rdx
    r8 = t346;

    // 0x1418657ee: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v11423;

    // 0x1418657f5: or rcx, qword ptr [rbp - 0x230]
    rcx = v11922;

    // 0x141865807: add r8, rax
    r8 = v13120;

    // 0x14186581e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10245;

    // 0x14186586f: mov rdx, rax
    rdx = v13335;

    // 0x1418658dc: mov r10, r8
    r10 = v13474;

    // 0x1418658ec: mov r8, rcx
    r8 = v13488;

    // 0x14186593e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v12453;

    // 0x141865966: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12614;

    // 0x141865a66: or rdi, r12
    rdi = v13661;

    // 0x141865af4: or rdi, r14
    rdi = v14405;

    // 0x141865af7: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v12493;

    // 0x141865afe: mov rax, qword ptr [rbp - 0x98]
    rax = v13342;

    // 0x141865b08: mov r13, qword ptr [rbp - 0x40]
    r13 = v13474;

    // 0x141865b1d: mov rax, qword ptr [rbp - 0x1d8]
    rax = v12351;

    // 0x141865b24: mov rax, qword ptr [rax + 0xe8]
    rax = v2051;

    // 0x141865b32: sub rdi, rax
    rdi = t347;

    // 0x141865b4b: mov r9, qword ptr [rbp - 0x18]
    r9 = v13225;

    // 0x141865b68: mov rcx, rsi
    rcx = v14543;

    // 0x141865b6f: or r9, rcx
    r9 = v14498;

    // 0x141865ba6: or r9, rcx
    r9 = v14667;

    // 0x141865bb3: mov rsi, r9
    rsi = v14674;

    // 0x141865bbd: mov rcx, rsi
    rcx = v14692;

    // 0x141865bc4: mov rax, rsi
    rax = v14692;

    // 0x141865be2: mov rcx, r9
    rcx = v14737;

    // 0x141865be9: mov rdi, r9
    rdi = v14737;

    // 0x141865bf0: shr rdi, cl
    rdi = v14752;

    // 0x141865bfe: mov rdx, rdi
    rdx = v14777;

    // 0x141865c7f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13488;

    // 0x141865c90: mov rax, rsi
    rax = v14812;

    // 0x141865c98: mov r11, r13
    r11 = v14972;

    // 0x141865c9e: mov r9, rax
    r9 = v14963;

    // 0x141865d01: mov rbx, r15
    rbx = v14831;

    // 0x141865d0f: mov rax, qword ptr [rbp - 0xf0]
    rax = v13966;

    // 0x141865d16: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12614;

    // 0x141865d35: mov rcx, r12
    rcx = v14850;

    // 0x141865d45: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13375;

    // 0x141865d4f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v13879;

    // 0x141865d7d: mov r12, qword ptr [rbp - 0x70]
    r12 = v14903;

    // 0x141865df0: mov rsi, rcx
    rsi = v15583;

    // 0x141865e04: mov r15, qword ptr [rbp - 0x100]
    r15 = v15245;

    // 0x141865e80: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12614;

    // 0x141865e89: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v15415;

    // 0x141865ea5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14831;

    // 0x141865eb3: mov r8, rcx
    r8 = v15847;

    // 0x141865f05: mov r11, rsi
    r11 = v15784;

    // 0x141865f16: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v15535;

    // 0x141865f27: mov r14, qword ptr [rbp - 0x180]
    r14 = v15583;

    // 0x141865f70: mov r14, r11
    r14 = v16150;

    // 0x141865f73: mov r11, r15
    r11 = v15810;

    // 0x141865f9f: mov r15, qword ptr [rbp - 0xf0]
    r15 = v13966;

    // 0x141865fa6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15276;

    // 0x141865ff3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15491;

    // 0x14186601d: mov rax, qword ptr [rbp - 0xb0]
    rax = v14831;

    // 0x14186603a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15276;

    // 0x141866119: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12752;

    // 0x141866125: mov r9, qword ptr [rbp - 0xf8]
    r9 = v15944;

    // 0x141866190: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14831;

    // 0x1418661ec: mov r14, qword ptr [rbp - 0xf0]
    r14 = v16527;

    // 0x1418661ff: mov r15, qword ptr [rbp - 0x48]
    r15 = v16805;

    // 0x141866268: mov r11, qword ptr [rbp - 0x40]
    r11 = v16415;

    // 0x14186627c: mov r8, qword ptr [rbp - 0x138]
    r8 = v10276;

    // 0x141866283: mov rax, r8
    rax = v17363;

    // 0x14186628d: mov rcx, rax
    rcx = v17374;

    // 0x141866294: mov rsi, rax
    rsi = v17374;

    // 0x1418662a1: mov rdi, rsi
    rdi = v17403;

    // 0x1418662ae: mov rax, r8
    rax = v17363;

    // 0x1418662b8: mov rcx, rax
    rcx = v17423;

    // 0x1418662bb: mov r8, rax
    r8 = v17423;

    // 0x1418662d4: mov rdx, rax
    rdx = v17463;

    // 0x1418662da: mov r10, rdi
    r10 = v17452;

    // 0x141866311: mov r8, rsi
    r8 = v17508;

    // 0x141866332: mov rdi, rsi
    rdi = v17540;

    // 0x141866346: mov rsi, rdx
    rsi = v17469;

    // 0x141866362: mov r8, rdx
    r8 = v17469;

    // 0x141866375: mov rdx, r10
    rdx = v17476;

    // 0x141866381: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v9107;

    // 0x1418663cb: mov rdx, rax
    rdx = v17762;

    // 0x1418663e6: mov rax, r11
    rax = v17354;

    // 0x1418663f7: mov rdi, qword ptr [rbp - 0x170]
    rdi = v14449;

    // 0x1418663fe: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v14470;

    // 0x141866405: add rdi, r8
    rdi = v17827;

    // 0x14186640f: sub rax, rdi
    rax = t348;

    // 0x14186641e: mov r8, r14
    r8 = v17489;

    // 0x141866444: mov rdi, r10
    rdi = v17699;

    // 0x1418664d3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v17742;

    // 0x141866530: mov rsi, rcx
    rsi = v18295;

    // 0x14186657b: mov r9, qword ptr [rbp - 0x20]
    r9 = v17540;

    // 0x141866587: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17762;

    // 0x14186658e: mov rdi, qword ptr [rbp - 0x140]
    rdi = v13357;

    // 0x1418665b5: mov rdx, qword ptr [rbp - 0x138]
    rdx = v18136;

    // 0x1418665fd: mov r8, qword ptr [rbp - 0x18]
    r8 = v17508;

    // 0x14186661e: mov rax, r8
    rax = v18610;

    // 0x141866629: mov r11, qword ptr [rbp - 0x48]
    r11 = v17489;

    // 0x1418666a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v17623;

    // 0x1418666ae: mov rdi, qword ptr [rbp - 0x158]
    rdi = v17699;

    // 0x141866711: mov r8, rax
    r8 = v19041;

    // 0x14186673b: mov r10, qword ptr [rbp - 0x150]
    r10 = v18402;

    // 0x141866794: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18696;

    // 0x141866816: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17540;

    // 0x14186681e: mov r8, qword ptr [rbp - 0x150]
    r8 = v18402;

    // 0x141866851: mov rax, qword ptr [rbp - 0x120]
    rax = v19140;

    // 0x141866894: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v17742;

    // 0x1418668be: mov r8, qword ptr [rbp - 0x210]
    r8 = v18163;

    // 0x14186693b: mov rbx, qword ptr [rbp - 0x1e8]
    rbx = v18748;

    // 0x1418669a9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v18344;

    // 0x1418669b7: mov r8, rbx
    r8 = v19792;

    // 0x1418669d3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17508;

    // 0x1418669ec: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v18984;

    // 0x141866a02: mov r8, qword ptr [rbp - 0x118]
    r8 = v19041;

    // 0x141866a23: mov r12, qword ptr [rbp - 0x120]
    r12 = v19140;

    // 0x141866a6c: mov r13, qword ptr [rbp - 0x38]
    r13 = v18831;

    // 0x141866ac4: mov rax, qword ptr [rbp - 0x30]
    rax = v18676;

    // 0x141866ad8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19867;

    // 0x141866b36: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17540;

    // 0x141866c39: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v19536;

    // 0x141866c51: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18710;

    // 0x141866c72: mov rdx, rdi
    rdx = v20910;

    // 0x141866c83: mov r11, r10
    r11 = v20635;

    // 0x141866d0c: mov rax, qword ptr [rbp - 0x20]
    rax = v17540;

    // 0x141866d6e: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v12351;

    // 0x141866d75: mov rcx, qword ptr [rcx + 0x170]
    rcx = v8568;

    // 0x141866d8a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10314;

    // 0x141866db0: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v20544;

    // 0x141866df8: mov rax, r15
    rax = v21500;

    // 0x141866e34: mov rcx, rax
    rcx = v21649;

    // 0x141866e41: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20449;

    // 0x141866e59: mov rax, qword ptr [rbp - 0x2b8]
    rax = v17831;

    // 0x141866e60: sub rdx, rax
    rdx = t349;

    // 0x141866e63: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17858;

    // 0x141866e67: add rax, rcx
    rax = v21682;

    // 0x141866e6a: sub rdx, rcx
    rdx = v21684;

    // 0x141866e6d: add rcx, qword ptr [rbp - 0x1a8]
    rcx = v14470;

    // 0x141866e7c: add rax, rdx
    rax = v21694;

    // 0x141866e7f: add rcx, rdx
    rcx = v21718;

    // 0x141866e85: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v11367;

    // 0x141866e90: add rcx, rax
    rcx = v21722;

    // 0x141866ea1: mov rdi, qword ptr [rbp - 0x2f0]
    rdi = v9570;

    // 0x141866eac: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v9520;

    // 0x141866eb3: mov rdx, r8
    rdx = v21779;

    // 0x141866ec8: add rax, rcx
    rax = v21775;

    // 0x141866f03: add r10, rcx
    r10 = v21803;

    // 0x141866f06: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10112;

    // 0x141866f11: sub rcx, r10
    rcx = v21803;

    // 0x141866f14: add rdx, rcx
    rdx = v21839;

    // 0x141866f17: add rsi, rcx
    rsi = v21839;

    // 0x141866f22: sub rsi, rdx
    rsi = v21855;

    // 0x141866f2d: add r10, rax
    r10 = v21793;

    // 0x141866f30: add r10, rdx
    r10 = v21863;

    // 0x141866f33: add r10, rsi
    r10 = v21875;

    // 0x141866f47: mov rcx, qword ptr [rbp - 0x308]
    rcx = v9094;

    // 0x141866f4e: mov rax, rcx
    rax = v21916;

    // 0x141866f51: imul rax, rdx
    rax = t350;

    // 0x141866f55: add rax, qword ptr [rbp - 0x170]
    rax = t351;

    // 0x141866f5f: imul rdx, rcx
    rdx = t352;

    // 0x141866f6b: mov rcx, qword ptr [rbp - 0x310]
    rcx = v9143;

    // 0x141866f72: add rcx, rax
    rcx = v21947;

    // 0x141866f75: sub rdx, rax
    rdx = v21939;

    // 0x141866f7c: add rdx, rcx
    rdx = v21949;

    // 0x141866f86: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v9752;

    // 0x141866f8d: shl rcx, 0x24
    rcx = t353;

    // 0x141866f91: add rcx, qword ptr [rbp - 0x300]
    rcx = t354;

    // 0x141866fa2: imul rax, rcx
    rax = t355;

    // 0x141866fa6: mov rdx, rcx
    rdx = v21997;

    // 0x141866fa9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21373;

    // 0x141866fad: sub rax, rcx
    rax = v22007;

    // 0x141866fb0: imul rax, r8
    rax = t356;

    // 0x141866fb4: add rax, rcx
    rax = v22023;

    // 0x141866fc1: imul rcx, rdx
    rcx = t357;

    // 0x141866fc5: sub rcx, rax
    rcx = t358;

    // 0x141866fc8: imul rcx, rdi
    rcx = t359;

    // 0x141866fcc: mov rdx, qword ptr [rbp - 0x220]
    rdx = v9538;

    // 0x141866fd3: sub rdx, rax
    rdx = t360;

    // 0x141866fd6: add rax, rcx
    rax = t361;

    // 0x141866fd9: sub rdx, rcx
    rdx = t362;

    // 0x141866fe4: add rdx, rax
    rdx = v22063;

    // 0x141866ffc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13488;

    // 0x141867029: or rbx, rax
    rbx = v22193;

    // 0x14186703a: mov r9, qword ptr [rbp - 0x48]
    r9 = v21356;

    // 0x14186703e: sub rbx, r9
    rbx = t363;

    // 0x14186706b: mov r11, rcx
    r11 = v22249;

    // 0x141867072: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13879;

    // 0x14186707c: mov r10, qword ptr [rbp - 0x98]
    r10 = v13342;

    // 0x1418670a4: mov rax, qword ptr [rbp - 0x2c8]
    rax = v14858;

    // 0x1418670bf: mov r14, qword ptr [rbp - 0x70]
    r14 = v14903;

    // 0x1418670d3: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v12493;

    // 0x1418670ed: mov rsi, r11
    rsi = v22414;

    // 0x1418670fd: mov r11, r8
    r11 = v22381;

    // 0x14186710a: add r9, rbx
    r9 = v22213;

    // 0x14186712d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v22328;

    // 0x14186714a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13419;

    // 0x141867163: mov rsi, qword ptr [rbp - 0x178]
    rsi = v12453;

    // 0x1418671d5: mov rcx, r14
    rcx = v22350;

    // 0x141867228: mov rbx, rax
    rbx = v22898;

    // 0x14186725c: mov rax, qword ptr [rbp - 0xc8]
    rax = v22573;

    // 0x141867263: mov rdx, qword ptr [rbp - 0x98]
    rdx = v22290;

    // 0x141867282: mov rax, rbx
    rax = v23030;

    // 0x1418672ea: mov r12, qword ptr [rbp - 0xd8]
    r12 = v15535;

    // 0x14186730c: mov r10, qword ptr [rbp - 0x70]
    r10 = v22766;

    // 0x1418673da: mov rdi, r11
    rdi = v23559;

    // 0x1418673e4: mov rcx, rdi
    rcx = v23577;

    // 0x1418673eb: mov rax, rdi
    rax = v23577;

    // 0x1418673ff: mov r9, r11
    r9 = v23559;

    // 0x141867409: mov rcx, r9
    rcx = v23617;

    // 0x141867410: mov rdx, r9
    rdx = v23617;

    // 0x141867445: mov rdi, r11
    rdi = v23559;

    // 0x14186744f: mov rcx, rdi
    rcx = v23698;

    // 0x141867456: mov r8, rdi
    r8 = v23698;

    // 0x14186748f: mov rcx, r11
    rcx = v23773;

    // 0x141867496: mov rdi, r11
    rdi = v23773;

    // 0x1418674e6: mov r8d, 0x7ff
    r8 = 0x7ff;

    // 0x1418674f1: mov ebx, dword ptr [rbp - 0x30]
    rbx = 0x0;

    // 0x141867505: mov r13d, edi
    r13 = 0x7;

    // 0x14186750b: mov edi, esi
    rdi = 0x0;

    // 0x141867512: shr r12d, 0xb
    r12 = 0x0;

    // 0x14186753c: add r10d, ecx
    r10 = 0x0;

    // 0x14186754b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v22529;

    // 0x141867554: and dl, al
    rdx = 0x0;

    // 0x141867560: add r15d, dword ptr [rbp - 0x24]
    r15 = 0x0;

    // 0x141867564: mov eax, 0x3fffff
    rax = 0x3fffff;

    // 0x141867569: and r14d, eax
    r14 = 0x0;

    // 0x141867576: mov rsi, qword ptr [rbp - 0x18]
    rsi = v22421;

    // 0x141867581: and r9d, r11d
    r9 = 0x380000;

    // 0x141867584: and esi, r8d
    rsi = 0x0;

    // 0x141867591: imul ecx, esi
    rcx = 0x0;

    // 0x141867594: mov r11d, ecx
    r11 = 0x0;

    // 0x14043150c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x140431511;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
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
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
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
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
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
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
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
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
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
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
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

    // 0x14043151b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402228f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022290a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409d0245: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409d0279: cmp rax, rdx
    *(bytes<0>*)<sym> = v2807;

    // 0x1409d02f8: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x1409d032e: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2957;

    // 0x1409d0342: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3061;

    // 0x1409d0356: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2816;

    // 0x1409d0396: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3164;

    // 0x1409d03b8: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3204;

    // 0x1409d03c4: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v3224;

    // 0x1409d03e1: cmp r9, rdx
    *(bytes<0>*)<sym> = v3271;

    // 0x1409d03e6: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1409d03ed: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1409d0470: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3338;

    // 0x1409d0496: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3432;

    // 0x1409d04af: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3559;

    // 0x1409d04f5: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3639;

    // 0x1409d0509: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3661;

    // 0x1409d051c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3690;

    // 0x1409d052c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x23474a31b80cb902;

    // 0x1409d0552: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3750;

    // 0x1409d055e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t448;
    *(uint8_t*)0x7fff001fedae = t449;
    *(uint8_t*)0x7fff001fedad = t450;
    *(uint8_t*)0x7fff001fedac = t451;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v3763;

    // 0x1409d056a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3776;

    // 0x1409d0573: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t455;
    *(uint8_t*)0x7fff001fed86 = t456;
    *(uint8_t*)0x7fff001fed85 = t457;
    *(uint8_t*)0x7fff001fed84 = t458;
    *(uint8_t*)0x7fff001fed83 = t459;
    *(uint8_t*)0x7fff001fed82 = t460;
    *(uint8_t*)0x7fff001fed81 = t461;
    *(uint64_t*)0x7fff001fed80 = v3789;

    // 0x1409d0582: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3802;

    // 0x1409d058e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3815;

    // 0x1409d05a5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v3830;

    // 0x1409d05b1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t469;
    *(uint8_t*)0x7fff001fed7e = t470;
    *(uint8_t*)0x7fff001fed7d = t471;
    *(uint8_t*)0x7fff001fed7c = t472;
    *(uint8_t*)0x7fff001fed7b = t473;
    *(uint8_t*)0x7fff001fed7a = t474;
    *(uint8_t*)0x7fff001fed79 = t475;
    *(uint64_t*)0x7fff001fed78 = v3843;

    // 0x1409d05c0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t476;
    *(uint8_t*)0x7fff001fecfe = t477;
    *(uint8_t*)0x7fff001fecfd = t478;
    *(uint8_t*)0x7fff001fecfc = t479;
    *(uint8_t*)0x7fff001fecfb = t480;
    *(uint8_t*)0x7fff001fecfa = t481;
    *(uint8_t*)0x7fff001fecf9 = t482;
    *(uint64_t*)0x7fff001fecf8 = v3856;

    // 0x1409d05d5: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t483;
    *(uint8_t*)0x7fff001fed16 = t484;
    *(uint8_t*)0x7fff001fed15 = t485;
    *(uint8_t*)0x7fff001fed14 = t486;
    *(uint8_t*)0x7fff001fed13 = t487;
    *(uint8_t*)0x7fff001fed12 = t488;
    *(uint8_t*)0x7fff001fed11 = t489;
    *(uint64_t*)0x7fff001fed10 = v3828;

    // 0x1409d05e3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t490;
    *(uint8_t*)0x7fff001fed1e = t491;
    *(uint8_t*)0x7fff001fed1d = t492;
    *(uint8_t*)0x7fff001fed1c = t493;
    *(uint8_t*)0x7fff001fed1b = t494;
    *(uint8_t*)0x7fff001fed1a = t495;
    *(uint8_t*)0x7fff001fed19 = t496;
    *(uint64_t*)0x7fff001fed18 = v3884;

    // 0x1409d0625: cmp rax, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d063a: mov ebx, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1409d0655: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d065c: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1409d0672: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1409d06e1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d06f5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4111;

    // 0x1409d072b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d076a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d07bb: cmp rdx, rax
    *(bytes<0>*)<sym> = t498;

    // 0x1409d07be: mov eax, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1409d07c1: adc eax, 0
    *(bytes<0>*)<sym> = t500;

    // 0x1409d07fe: cmp rax, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0816: mov eax, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x1409d082e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0834: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1409d08cf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0914: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0956: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0976: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4581;

    // 0x1409d099b: cmp rdx, 0x12
    *(bytes<0>*)<sym> = t502;

    // 0x1409d099f: adc r8d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x1409d09ec: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5258;

    // 0x1409d0a10: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5271;

    // 0x1409d0a29: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0a2f: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1409d0abe: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0b05: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0b44: cmp r12, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0ba0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5835;

    // 0x1409d0bcb: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v5893;

    // 0x1409d0bf9: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5941;

    // 0x1409d0cc9: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v6214;

    // 0x1409d0cd3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v6229;

    // 0x1409d0cf3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0cfa: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6281;

    // 0x1409d0d41: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0d48: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6382;

    // 0x1409d0d95: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d0d9c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v6495;

    // 0x1409d0da8: mov dword ptr [rbp - 0xa4], edx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1409d0ddf: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6570;

    // 0x1409d0deb: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6590;

    // 0x1409d0f06: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t504;
    *(uint8_t*)0x7fff001fedd6 = t505;
    *(uint8_t*)0x7fff001fedd5 = t506;
    *(uint8_t*)0x7fff001fedd4 = t507;
    *(uint8_t*)0x7fff001fedd3 = t508;
    *(uint8_t*)0x7fff001fedd2 = t509;
    *(uint8_t*)0x7fff001fedd1 = t510;
    *(uint64_t*)0x7fff001fedd0 = v6918;

    // 0x1409d0f4a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t511;
    *(uint8_t*)0x7fff001fed46 = t512;
    *(uint8_t*)0x7fff001fed45 = t513;
    *(uint8_t*)0x7fff001fed44 = t514;
    *(uint8_t*)0x7fff001fed43 = t515;
    *(uint8_t*)0x7fff001fed42 = t516;
    *(uint8_t*)0x7fff001fed41 = t517;
    *(uint64_t*)0x7fff001fed40 = v6998;

    // 0x1409d0f59: and ecx, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1409d0f5e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v7021;

    // 0x1409d1099: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v7400;

    // 0x1409d10f5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7508;

    // 0x1409d110e: mov qword ptr [r14 + rcx], r12
    *(uint64_t*)0x7fff001fed90 = v7523;

    // 0x1409d1146: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7582;

    // 0x1409d115e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v7654;

    // 0x1409d11ae: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v7734;

    // 0x1409d11b5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7706;

    // 0x1409d11ff: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t533;
    *(uint8_t*)0x7fff001fedae = t534;
    *(uint8_t*)0x7fff001fedad = t535;
    *(uint8_t*)0x7fff001fedac = t536;
    *(uint8_t*)0x7fff001fedab = t537;
    *(uint8_t*)0x7fff001fedaa = t538;
    *(uint8_t*)0x7fff001feda9 = t539;
    *(uint64_t*)0x7fff001feda8 = v7860;

    // 0x1409d126a: movzx edi, byte ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t540;

    // 0x1409d134b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v8257;

    // 0x1409d1356: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v8270;

    // 0x1409d135b: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t555;
    *(uint8_t*)0x7fff001fee96 = t556;
    *(uint8_t*)0x7fff001fee95 = t557;
    *(uint8_t*)0x7fff001fee94 = t558;
    *(uint8_t*)0x7fff001fee93 = t559;
    *(uint8_t*)0x7fff001fee92 = t560;
    *(uint8_t*)0x7fff001fee91 = t561;
    *(uint64_t*)0x7fff001fee90 = v8045;

    // 0x1409d1360: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8213;

    // 0x1409d1399: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t562;
    *(uint8_t*)0x7fff001fef3e = t563;
    *(uint8_t*)0x7fff001fef3d = t564;
    *(uint8_t*)0x7fff001fef3c = t565;
    *(uint8_t*)0x7fff001fef3b = t566;
    *(uint8_t*)0x7fff001fef3a = t567;
    *(uint8_t*)0x7fff001fef39 = t568;
    *(uint64_t*)0x7fff001fef38 = v8349;

    // 0x1409d13cf: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8405;

    // 0x1409d13d7: mov ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t569;

    // 0x1409d141d: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v8499;

    // 0x1409d1461: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v8568;

    // 0x1409d1529: mov dword ptr [r12 + 0x198], r10d
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0x5c;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint32_t*)0x7fff001fefd8 = 0x6e5ca78a;

    // 0x1409d156a: mov dword ptr [r12 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = 0xbd;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0xcc;
    *(uint8_t*)0x7fff001fefdc = 0x83;
    *(uint32_t*)0x7fff001fefdc = 0xbd84cc83;

    // 0x1409d1576: mov dword ptr [r12 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0x75;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0x31;
    *(uint8_t*)0x7fff001fefe0 = 0x6;
    *(uint32_t*)0x7fff001fefe0 = 0x756d3106;

    // 0x141864b12: push rbp
    *(uint8_t*)0x7fff001fee37 = t584;
    *(uint8_t*)0x7fff001fee36 = t585;
    *(uint8_t*)0x7fff001fee35 = t586;
    *(uint8_t*)0x7fff001fee34 = t587;
    *(uint8_t*)0x7fff001fee33 = t588;
    *(uint8_t*)0x7fff001fee32 = t589;
    *(uint8_t*)0x7fff001fee31 = t590;
    *(uint64_t*)0x7fff001fee30 = v9054;

    // 0x141864b25: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9081;

    // 0x141864b31: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = t591;
    *(uint8_t*)0x7fff001feb2e = t592;
    *(uint8_t*)0x7fff001feb2d = t593;
    *(uint8_t*)0x7fff001feb2c = t594;
    *(uint8_t*)0x7fff001feb2b = t595;
    *(uint8_t*)0x7fff001feb2a = t596;
    *(uint8_t*)0x7fff001feb29 = t597;
    *(uint64_t*)0x7fff001feb28 = v9094;

    // 0x141864b50: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9111;

    // 0x141864b6f: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t598;
    *(uint8_t*)0x7fff001feb26 = t599;
    *(uint8_t*)0x7fff001feb25 = t600;
    *(uint8_t*)0x7fff001feb24 = t601;
    *(uint8_t*)0x7fff001feb23 = t602;
    *(uint8_t*)0x7fff001feb22 = t603;
    *(uint8_t*)0x7fff001feb21 = t604;
    *(uint64_t*)0x7fff001feb20 = v9143;

    // 0x141864b76: movzx ecx, cl
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x141864bf3: cmp r9, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x141864bf9: mov dword ptr [rbp - 0x278], ebx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = t608;
    *(uint32_t*)0x7fff001febb8 = t609;

    // 0x141864c0c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t610;
    *(uint8_t*)0x7fff001fee16 = t611;
    *(uint8_t*)0x7fff001fee15 = t612;
    *(uint8_t*)0x7fff001fee14 = t613;
    *(uint8_t*)0x7fff001fee13 = t614;
    *(uint8_t*)0x7fff001fee12 = t615;
    *(uint8_t*)0x7fff001fee11 = t616;
    *(uint64_t*)0x7fff001fee10 = v9229;

    // 0x141864c32: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t617;
    *(uint8_t*)0x7fff001fedd6 = t618;
    *(uint8_t*)0x7fff001fedd5 = t619;
    *(uint8_t*)0x7fff001fedd4 = t620;
    *(uint8_t*)0x7fff001fedd3 = t621;
    *(uint8_t*)0x7fff001fedd2 = t622;
    *(uint8_t*)0x7fff001fedd1 = t623;
    *(uint64_t*)0x7fff001fedd0 = v9282;

    // 0x141864c43: cmp r11, rcx
    *(bytes<0>*)<sym> = t624;

    // 0x141864c4a: mov r14d, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x141864c4d: mov dword ptr [rbp - 0x27c], r9d
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = t626;
    *(uint32_t*)0x7fff001febb4 = t625;

    // 0x141864c83: and ecx, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x141864c95: cmp r11, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x141864ca0: mov dword ptr [rbp - 0x164], ecx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = t629;
    *(uint32_t*)0x7fff001feccc = t630;

    // 0x141864ca6: and esi, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x141864ca8: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t632;
    *(uint8_t*)0x7fff001fec6e = t633;
    *(uint8_t*)0x7fff001fec6d = t634;
    *(uint8_t*)0x7fff001fec6c = t635;
    *(uint8_t*)0x7fff001fec6b = t636;
    *(uint8_t*)0x7fff001fec6a = t637;
    *(uint8_t*)0x7fff001fec69 = t638;
    *(uint64_t*)0x7fff001fec68 = v9520;

    // 0x141864cdc: mov qword ptr [rbp - 0x2f0], r11
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v9570;

    // 0x141864cfb: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = t639;
    *(uint8_t*)0x7fff001fec16 = t640;
    *(uint8_t*)0x7fff001fec15 = t641;
    *(uint8_t*)0x7fff001fec14 = t642;
    *(uint8_t*)0x7fff001fec13 = t643;
    *(uint8_t*)0x7fff001fec12 = t644;
    *(uint8_t*)0x7fff001fec11 = t645;
    *(uint64_t*)0x7fff001fec10 = v9538;

    // 0x141864d02: cmp rcx, 1
    *(bytes<0>*)<sym> = t646;

    // 0x141864d06: mov r9d, r15d
    *(bytes<0>*)<sym> = t647;

    // 0x141864d09: sbb r9d, -1
    *(bytes<0>*)<sym> = t648;

    // 0x141864d13: cmp rcx, r11
    *(bytes<0>*)<sym> = v9641;

    // 0x141864d16: sbb r9d, 0
    *(bytes<0>*)<sym> = t649;

    // 0x141864d1a: neg r9d
    *(bytes<0>*)<sym> = t650;

    // 0x141864d23: cmp rbx, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x141864d29: adc r11d, -1
    *(bytes<0>*)<sym> = t652;

    // 0x141864d34: mov qword ptr [rbp - 0x300], rbx
    *(uint8_t*)0x7fff001feb37 = t653;
    *(uint8_t*)0x7fff001feb36 = t654;
    *(uint8_t*)0x7fff001feb35 = t655;
    *(uint8_t*)0x7fff001feb34 = t656;
    *(uint8_t*)0x7fff001feb33 = t657;
    *(uint8_t*)0x7fff001feb32 = t658;
    *(uint8_t*)0x7fff001feb31 = t659;
    *(uint64_t*)0x7fff001feb30 = v9709;

    // 0x141864d3b: shr r11d, 0x1b
    *(bytes<0>*)<sym> = t660;

    // 0x141864d3f: and r11d, 1
    *(bytes<0>*)<sym> = t661;

    // 0x141864d43: cmp rbx, 1
    *(bytes<0>*)<sym> = t662;

    // 0x141864d47: adc r15d, 0
    *(bytes<0>*)<sym> = t663;

    // 0x141864d4b: mov qword ptr [rbp - 0x2f8], r15
    *(uint8_t*)0x7fff001feb3f = t664;
    *(uint8_t*)0x7fff001feb3e = t665;
    *(uint8_t*)0x7fff001feb3d = t666;
    *(uint8_t*)0x7fff001feb3c = t667;
    *(uint8_t*)0x7fff001feb3b = t668;
    *(uint8_t*)0x7fff001feb3a = t669;
    *(uint8_t*)0x7fff001feb39 = t670;
    *(uint64_t*)0x7fff001feb38 = v9752;

    // 0x141864d5c: shr ebx, 0x1b
    *(bytes<0>*)<sym> = t671;

    // 0x141864d5f: and ebx, 1
    *(bytes<0>*)<sym> = t672;

    // 0x141864e5e: movzx ecx, bl
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x141864e61: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t675;
    *(uint8_t*)0x7fff001feca6 = t676;
    *(uint8_t*)0x7fff001feca5 = t677;
    *(uint8_t*)0x7fff001feca4 = t678;
    *(uint8_t*)0x7fff001feca3 = t679;
    *(uint8_t*)0x7fff001feca2 = t680;
    *(uint8_t*)0x7fff001feca1 = t681;
    *(uint64_t*)0x7fff001feca0 = v10112;

    // 0x141864e79: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xca9b18a4e140ee3d;

    // 0x141864e90: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xca9b18a4e140ee3e;

    // 0x141864e96: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x75;
    *(uint8_t*)0x7fff001fec66 = 0x6d;
    *(uint8_t*)0x7fff001fec65 = 0x31;
    *(uint8_t*)0x7fff001fec64 = 0x6;
    *(uint8_t*)0x7fff001fec63 = 0xbd;
    *(uint8_t*)0x7fff001fec62 = 0x84;
    *(uint8_t*)0x7fff001fec61 = 0xcc;
    *(uint64_t*)0x7fff001fec60 = v9107;

    // 0x141864ecc: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x6e;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0xa7;
    *(uint8_t*)0x7fff001fed74 = 0x8a;
    *(uint32_t*)0x7fff001fed74 = 0x6e5ca78a;

    // 0x141864ed7: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v10245;

    // 0x141864f0e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t682;
    *(uint8_t*)0x7fff001fedce = t683;
    *(uint8_t*)0x7fff001fedcd = t684;
    *(uint8_t*)0x7fff001fedcc = t685;
    *(uint8_t*)0x7fff001fedcb = t686;
    *(uint8_t*)0x7fff001fedca = t687;
    *(uint8_t*)0x7fff001fedc9 = t688;
    *(uint64_t*)0x7fff001fedc8 = v10314;

    // 0x141864f4a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10397;

    // 0x141864f60: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10431;

    // 0x141864fab: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10525;

    // 0x141864ff1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10612;

    // 0x141865027: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10679;

    // 0x141865073: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10777;

    // 0x14186508d: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v10276;

    // 0x1418650b5: mov qword ptr [rbp - 0x358], r14
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v10180;

    // 0x1418650d1: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v10902;

    // 0x14186511d: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v10996;

    // 0x141865129: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14186519b: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11145;

    // 0x1418651af: cmp r10, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x1418651b5: mov byte ptr [rbp - 0x82], dl
    *(uint8_t*)0x7fff001fedae = t690;
    *(uint8_t*)0x7fff001fedae = t690;

    // 0x1418651cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t691;
    *(uint8_t*)0x7fff001fedf6 = t692;
    *(uint8_t*)0x7fff001fedf5 = t693;
    *(uint8_t*)0x7fff001fedf4 = t694;
    *(uint8_t*)0x7fff001fedf3 = t695;
    *(uint8_t*)0x7fff001fedf2 = t696;
    *(uint8_t*)0x7fff001fedf1 = t697;
    *(uint64_t*)0x7fff001fedf0 = v11027;

    // 0x1418651fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t698;

    // 0x141865201: mov byte ptr [rbp - 0x83], al
    *(uint8_t*)0x7fff001fedad = t699;
    *(uint8_t*)0x7fff001fedad = t699;

    // 0x141865240: cmp r10, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x141865247: mov byte ptr [rbp - 0x81], r8b
    *(uint8_t*)0x7fff001fedaf = t701;
    *(uint8_t*)0x7fff001fedaf = t701;

    // 0x141865253: movzx ecx, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x141865259: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11367;

    // 0x141865264: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v11385;

    // 0x14186526e: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11405;

    // 0x141865278: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v11423;

    // 0x1418652fb: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t704;
    *(uint8_t*)0x7fff001feaee = t705;
    *(uint8_t*)0x7fff001feaed = t706;
    *(uint8_t*)0x7fff001feaec = t707;
    *(uint8_t*)0x7fff001feaeb = t708;
    *(uint8_t*)0x7fff001feaea = t709;
    *(uint8_t*)0x7fff001feae9 = t710;
    *(uint64_t*)0x7fff001feae8 = v11552;

    // 0x14186538a: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = t711;
    *(uint8_t*)0x7fff001feb06 = t712;
    *(uint8_t*)0x7fff001feb05 = t713;
    *(uint8_t*)0x7fff001feb04 = t714;
    *(uint8_t*)0x7fff001feb03 = t715;
    *(uint8_t*)0x7fff001feb02 = t716;
    *(uint8_t*)0x7fff001feb01 = t717;
    *(uint64_t*)0x7fff001feb00 = v11719;

    // 0x1418653ae: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001fead7 = t718;
    *(uint8_t*)0x7fff001fead6 = t719;
    *(uint8_t*)0x7fff001fead5 = t720;
    *(uint8_t*)0x7fff001fead4 = t721;
    *(uint8_t*)0x7fff001fead3 = t722;
    *(uint8_t*)0x7fff001fead2 = t723;
    *(uint8_t*)0x7fff001fead1 = t724;
    *(uint64_t*)0x7fff001fead0 = v11742;

    // 0x141865420: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf39b2fe2d645fa88;

    // 0x14186544e: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11922;

    // 0x1418654bd: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x4f;
    *(uint8_t*)0x7fff001feaf6 = 0x4d;
    *(uint8_t*)0x7fff001feaf5 = 0xbc;
    *(uint8_t*)0x7fff001feaf4 = 0xd2;
    *(uint8_t*)0x7fff001feaf3 = 0x1d;
    *(uint8_t*)0x7fff001feaf2 = 0x15;
    *(uint8_t*)0x7fff001feaf1 = 0xb7;
    *(uint64_t*)0x7fff001feaf0 = v12053;

    // 0x14186550e: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0xaa;
    *(uint8_t*)0x7fff001feafe = 0x72;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0x45;
    *(uint8_t*)0x7fff001feafb = 0xf6;
    *(uint8_t*)0x7fff001feafa = 0x62;
    *(uint8_t*)0x7fff001feaf9 = 0x66;
    *(uint64_t*)0x7fff001feaf8 = v12160;

    // 0x141865569: mov qword ptr [rbp - 0x350], r15
    *(uint8_t*)0x7fff001feae7 = t725;
    *(uint8_t*)0x7fff001feae6 = t726;
    *(uint8_t*)0x7fff001feae5 = t727;
    *(uint8_t*)0x7fff001feae4 = t728;
    *(uint8_t*)0x7fff001feae3 = t729;
    *(uint8_t*)0x7fff001feae2 = t730;
    *(uint8_t*)0x7fff001feae1 = t731;
    *(uint64_t*)0x7fff001feae0 = v12277;

    // 0x14186559d: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t732;
    *(uint8_t*)0x7fff001febae = t733;
    *(uint8_t*)0x7fff001febad = t734;
    *(uint8_t*)0x7fff001febac = t735;
    *(uint8_t*)0x7fff001febab = t736;
    *(uint8_t*)0x7fff001febaa = t737;
    *(uint8_t*)0x7fff001feba9 = t738;
    *(uint64_t*)0x7fff001feba8 = v12353;

    // 0x1418655d1: mov qword ptr [rbp - 0x290], r14
    *(uint8_t*)0x7fff001feba7 = t739;
    *(uint8_t*)0x7fff001feba6 = t740;
    *(uint8_t*)0x7fff001feba5 = t741;
    *(uint8_t*)0x7fff001feba4 = t742;
    *(uint8_t*)0x7fff001feba3 = t743;
    *(uint8_t*)0x7fff001feba2 = t744;
    *(uint8_t*)0x7fff001feba1 = t745;
    *(uint64_t*)0x7fff001feba0 = v12430;

    // 0x1418655f4: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v12453;

    // 0x141865605: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v12493;

    // 0x14186561c: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x6;
    *(uint8_t*)0x7fff001febc2 = 0xe5;
    *(uint8_t*)0x7fff001febc1 = 0xca;
    *(uint8_t*)0x7fff001febc0 = 0x87;
    *(uint32_t*)0x7fff001febc0 = 0x6e5ca87;

    // 0x141865626: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x14186562e: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xffda3581;

    // 0x141865634: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v12525;

    // 0x141865640: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12569;

    // 0x141865659: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12614;

    // 0x14186566b: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xffffffe5;

    // 0x141865688: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865691: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141865698: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12752;

    // 0x1418656c2: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v12351;

    // 0x1418656f0: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = t746;
    *(uint8_t*)0x7fff001feb0e = t747;
    *(uint8_t*)0x7fff001feb0d = t748;
    *(uint8_t*)0x7fff001feb0c = t749;
    *(uint8_t*)0x7fff001feb0b = t750;
    *(uint8_t*)0x7fff001feb0a = t751;
    *(uint8_t*)0x7fff001feb09 = t752;
    *(uint64_t*)0x7fff001feb08 = v12871;

    // 0x141865766: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t753;
    *(uint8_t*)0x7fff001feb16 = t754;
    *(uint8_t*)0x7fff001feb15 = t755;
    *(uint8_t*)0x7fff001feb14 = t756;
    *(uint8_t*)0x7fff001feb13 = t757;
    *(uint8_t*)0x7fff001feb12 = t758;
    *(uint8_t*)0x7fff001feb11 = t759;
    *(uint64_t*)0x7fff001feb10 = v12996;

    // 0x1418657fc: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v13138;

    // 0x14186580a: mov qword ptr [rbp - 0x318], r8
    *(uint8_t*)0x7fff001feb1f = t760;
    *(uint8_t*)0x7fff001feb1e = t761;
    *(uint8_t*)0x7fff001feb1d = t762;
    *(uint8_t*)0x7fff001feb1c = t763;
    *(uint8_t*)0x7fff001feb1b = t764;
    *(uint8_t*)0x7fff001feb1a = t765;
    *(uint8_t*)0x7fff001feb19 = t766;
    *(uint64_t*)0x7fff001feb18 = v13160;

    // 0x141865832: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13225;

    // 0x141865854: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfff1;

    // 0x14186585d: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x141865886: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13357;

    // 0x141865890: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v13375;

    // 0x14186589c: cmp di, ax
    *(bytes<0>*)<sym> = 0xfff1;

    // 0x1418658a7: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v13419;

    // 0x1418658df: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v13474;

    // 0x1418658e3: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v13342;

    // 0x1418658ef: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v13488;

    // 0x141865950: cmp edx, 0x61
    *(bytes<0>*)<sym> = 0x8;

    // 0x141865959: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865960: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14186598b: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865996: cmp word ptr [rbp - 0xa8], r11w
    *(bytes<0>*)<sym> = 0xfa35;

    // 0x1418659a6: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x235;

    // 0x1418659bf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13879;

    // 0x1418659c9: mov dword ptr [rbp - 0x274], edx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x1418659e4: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v13938;

    // 0x1418659ef: mov dword ptr [rbp - 0x24], ebx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1418659fd: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v13966;

    // 0x141865a07: cmp ecx, 0x19
    *(bytes<0>*)<sym> = 0x7;

    // 0x141865a13: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xffffff97;

    // 0x141865a1b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x141865a52: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x141865a72: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865a7b: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865a85: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865a92: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865aaa: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865ab5: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865ac4: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865acd: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865b2b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t767;
    *(uint8_t*)0x7fff001fecc6 = t768;
    *(uint8_t*)0x7fff001fecc5 = t769;
    *(uint8_t*)0x7fff001fecc4 = t770;
    *(uint8_t*)0x7fff001fecc3 = t771;
    *(uint8_t*)0x7fff001fecc2 = t772;
    *(uint8_t*)0x7fff001fecc1 = t773;
    *(uint64_t*)0x7fff001fecc0 = v14449;

    // 0x141865b3a: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14470;

    // 0x141865b54: cmp eax, 0xf
    *(bytes<0>*)<sym> = 0x2e5ca7;

    // 0x141865b5e: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffd1a351;

    // 0x141865b8c: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141865c11: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0xee;
    *(uint8_t*)0x7fff001feb4e = 0x95;
    *(uint8_t*)0x7fff001feb4d = 0x64;
    *(uint8_t*)0x7fff001feb4c = 0xd7;
    *(uint8_t*)0x7fff001feb4b = 0x70;
    *(uint8_t*)0x7fff001feb4a = 0xc1;
    *(uint8_t*)0x7fff001feb49 = 0xac;
    *(uint64_t*)0x7fff001feb48 = v14783;

    // 0x141865c5b: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x70;
    *(uint8_t*)0x7fff001feb6a = 0xc1;
    *(uint8_t*)0x7fff001feb69 = 0xac;
    *(uint64_t*)0x7fff001feb68 = v14858;

    // 0x141865ca1: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v14903;

    // 0x141865ca5: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x22e211a8;

    // 0x141865d04: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v14831;

    // 0x141865d1f: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v15207;

    // 0x141865d2a: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v15245;

    // 0x141865d31: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v14850;

    // 0x141865d3c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x1;
    *(uint8_t*)0x7fff001fee24 = 0xc0;
    *(uint64_t*)0x7fff001fee20 = v15276;

    // 0x141865d97: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v15415;

    // 0x141865dbf: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v15491;

    // 0x141865dc9: mov dword ptr [rbp - 0x150], r13d
    *(uint32_t*)0x7fff001fece0 = 0x35aba4;

    // 0x141865ddb: cmp dword ptr [rbp - 0x50], edx
    *(bytes<0>*)<sym> = 0xffeb7c2e;

    // 0x141865de1: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141865deb: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffe98349;

    // 0x141865df3: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15583;

    // 0x141865dfd: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v15535;

    // 0x141865e10: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x141865e16: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141865e25: cmp dword ptr [rbp - 0xa0], ebx
    *(bytes<0>*)<sym> = 0xfffdeb4f;

    // 0x141865e31: cmp dword ptr [rbp - 0x30], edi
    *(bytes<0>*)<sym> = 0xffe00309;

    // 0x141865e3b: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffdeb47;

    // 0x141865e4b: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v15706;

    // 0x141865e90: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141865e9c: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xffeb7c2b;

    // 0x141865ee7: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141865ef2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15944;

    // 0x141865efb: cmp r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0xffffd6b0;

    // 0x141865f02: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141865f76: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15810;

    // 0x141865f99: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x3b680c;

    // 0x141865fe8: mov dword ptr [rbp - 0x1a0], ecx
    *(uint32_t*)0x7fff001fec90 = 0x35abb0;

    // 0x141865ff7: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xffefffef;

    // 0x141865ffe: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141866004: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v16379;

    // 0x141866014: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16415;

    // 0x141866033: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xfffa43a4;

    // 0x141866046: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x5bc5c;

    // 0x141866059: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v16527;

    // 0x141866069: cmp dword ptr [rbp - 0xd8], edi
    *(bytes<0>*)<sym> = 0xffc963ac;

    // 0x141866075: test dword ptr [rbp - 0x120], 0x3fffff
    *(bytes<0>*)<sym> = 0x369c54;

    // 0x141866093: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418660b0: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1418660b8: cmp dword ptr [rbp - 0x7c], edi
    *(bytes<0>*)<sym> = 0xffc96389;

    // 0x1418660cd: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x96389;

    // 0x1418660e7: cmp dword ptr [rbp - 0x10c], r12d
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x141866103: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x14;

    // 0x14186611f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v16805;

    // 0x14186612c: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866135: test dword ptr [rbp - 0x158], 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866154: cmp dword ptr [rbp - 0x150], r14d
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x14186616b: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x14;

    // 0x1418661a6: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x5bc5c;

    // 0x1418661c3: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfffa43a4;

    // 0x1418661cd: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x1418661d5: test dword ptr [rbp - 0xe0], 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffff8;

    // 0x141866214: cmp dword ptr [rbp - 0x80], r9d
    *(bytes<0>*)<sym> = 0xfffa57f0;

    // 0x14186621e: test dword ptr [rbp - 0x20], 0x3fffff
    *(bytes<0>*)<sym> = 0x5a810;

    // 0x141866314: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v17508;

    // 0x141866335: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v17540;

    // 0x14186637a: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x6c;
    *(uint8_t*)0x7fff001feb62 = 0x9;
    *(uint8_t*)0x7fff001feb61 = 0x60;
    *(uint64_t*)0x7fff001feb60 = v17632;

    // 0x14186638c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xec;
    *(uint8_t*)0x7fff001fecae = 0x8c;
    *(uint8_t*)0x7fff001fecad = 0xa8;
    *(uint8_t*)0x7fff001fecac = 0xae;
    *(uint8_t*)0x7fff001fecab = 0x6c;
    *(uint8_t*)0x7fff001fecaa = 0x9;
    *(uint8_t*)0x7fff001feca9 = 0x60;
    *(uint64_t*)0x7fff001feca8 = v17602;

    // 0x1418663b7: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v17742;

    // 0x1418663ce: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xd1;
    *(uint8_t*)0x7fff001fed32 = 0xe8;
    *(uint8_t*)0x7fff001fed31 = 0xf9;
    *(uint64_t*)0x7fff001fed30 = v17762;

    // 0x141866408: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = t774;
    *(uint8_t*)0x7fff001feb7e = t775;
    *(uint8_t*)0x7fff001feb7d = t776;
    *(uint8_t*)0x7fff001feb7c = t777;
    *(uint8_t*)0x7fff001feb7b = t778;
    *(uint8_t*)0x7fff001feb7a = t779;
    *(uint8_t*)0x7fff001feb79 = t780;
    *(uint64_t*)0x7fff001feb78 = v17831;

    // 0x14186641a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17858;

    // 0x141866421: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v17489;

    // 0x14186643d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0xb9;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v17623;

    // 0x141866447: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x6;
    *(uint8_t*)0x7fff001fecd9 = 0xe5;
    *(uint64_t*)0x7fff001fecd8 = v17699;

    // 0x1418664a8: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x4d;
    *(uint8_t*)0x7fff001fed26 = 0x68;
    *(uint8_t*)0x7fff001fed25 = 0xe6;
    *(uint8_t*)0x7fff001fed24 = 0x49;
    *(uint32_t*)0x7fff001fed24 = 0x4d68e649;

    // 0x1418664b5: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x6;
    *(uint8_t*)0x7fff001febc4 = 0x49;
    *(uint32_t*)0x7fff001febc4 = 0x649;

    // 0x1418664cc: mov dword ptr [rbp - 0x180], r8d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x5;
    *(uint32_t*)0x7fff001fecb0 = 0x51c;

    // 0x1418664e2: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v18163;

    // 0x1418664e9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0xad;
    *(uint64_t*)0x7fff001fecf8 = v18136;

    // 0x1418664fb: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x11b;

    // 0x141866503: mov dword ptr [rbp - 0x208], r8d
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x14186650c: cmp si, r9w
    *(bytes<0>*)<sym> = 0x113;

    // 0x141866516: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x1;

    // 0x141866543: mov dword ptr [rbp - 0x1f8], edx
    *(uint32_t*)0x7fff001fec38 = 0x51d;

    // 0x14186654b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18344;

    // 0x141866574: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v18402;

    // 0x1418665a6: cmp di, r11w
    *(bytes<0>*)<sym> = 0xf9b7;

    // 0x1418665ae: mov qword ptr [rbp - 0x200], r8
    *(uint64_t*)0x7fff001fec30 = v18481;

    // 0x1418665c8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x4d;
    *(uint8_t*)0x7fff001fed42 = 0x68;
    *(uint8_t*)0x7fff001fed41 = 0xe7;
    *(uint64_t*)0x7fff001fed40 = v18513;

    // 0x1418665d1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x6;
    *(uint64_t*)0x7fff001fed88 = v18302;

    // 0x1418665f3: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v18552;

    // 0x1418665fa: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x6;
    *(uint32_t*)0x7fff001fedb0 = 0x641;

    // 0x141866625: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v18676;

    // 0x141866639: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x8c;
    *(uint64_t*)0x7fff001fed08 = v18710;

    // 0x141866651: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18748;

    // 0x141866676: mov dword ptr [rbp - 0x1f0], esi
    *(uint32_t*)0x7fff001fec40 = 0x189c16;

    // 0x141866682: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v18831;

    // 0x141866689: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v18696;

    // 0x14186668f: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x32;
    *(uint8_t*)0x7fff001febc9 = 0x33;
    *(uint8_t*)0x7fff001febc8 = 0x4b;
    *(uint32_t*)0x7fff001febc8 = 0x32334b;

    // 0x14186669a: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0xb;
    *(uint8_t*)0x7fff001febcd = 0xb5;
    *(uint8_t*)0x7fff001febcc = 0x53;
    *(uint32_t*)0x7fff001febcc = 0xbb553;

    // 0x1418666c0: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v18930;

    // 0x1418666d1: cmp dword ptr [rbp - 0x118], r8d
    *(bytes<0>*)<sym> = 0x68d62;

    // 0x1418666e5: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = 0xfff91a36;

    // 0x1418666ec: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18984;

    // 0x1418666f5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18913;

    // 0x1418666fc: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x52;
    *(uint8_t*)0x7fff001fed2e = 0xb2;
    *(uint8_t*)0x7fff001fed2d = 0x33;
    *(uint8_t*)0x7fff001fed2c = 0x4b;
    *(uint32_t*)0x7fff001fed2c = 0x52b2334b;

    // 0x14186670b: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x60921;

    // 0x141866714: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19041;

    // 0x141866723: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfff97ff6;

    // 0x14186672f: cmp dword ptr [rbp - 0x120], ebx
    *(bytes<0>*)<sym> = 0xffe80016;

    // 0x141866742: cmp r10d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x181561;

    // 0x14186674c: mov dword ptr [rbp - 0x244], eax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint32_t*)0x7fff001febec = 0x1;

    // 0x141866754: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186675a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19140;

    // 0x141866761: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18896;

    // 0x14186676c: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x5e;
    *(uint8_t*)0x7fff001febe6 = 0xcb;
    *(uint8_t*)0x7fff001febe5 = 0xb5;
    *(uint8_t*)0x7fff001febe4 = 0x59;
    *(uint32_t*)0x7fff001febe4 = 0x5ecbb559;

    // 0x14186677c: mov dword ptr [rbp - 0x260], r10d
    *(uint8_t*)0x7fff001febd3 = 0xa1;
    *(uint8_t*)0x7fff001febd2 = 0x34;
    *(uint8_t*)0x7fff001febd1 = 0x4a;
    *(uint8_t*)0x7fff001febd0 = 0xa8;
    *(uint32_t*)0x7fff001febd0 = 0xa1344aa8;

    // 0x141866786: mov dword ptr [rbp - 0x198], r14d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x14186679b: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v19215;

    // 0x1418667ad: mov dword ptr [rbp - 0x254], eax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x32;
    *(uint8_t*)0x7fff001febdd = 0x33;
    *(uint8_t*)0x7fff001febdc = 0x4b;
    *(uint32_t*)0x7fff001febdc = 0x32334b;

    // 0x1418667be: mov dword ptr [rbp - 0x108], r11d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1418667c5: mov dword ptr [rbp - 0x25c], edi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1418667d0: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1418667dc: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19300;

    // 0x1418667e6: mov dword ptr [rbp - 0x258], r8d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x2;
    *(uint32_t*)0x7fff001febd8 = 0x2;

    // 0x1418667f5: cmp edi, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0xffe765a9;

    // 0x1418667fb: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141866803: cmp r13d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x327acc;

    // 0x14186680d: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x14186686f: mov dword ptr [rbp - 0x248], ecx
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x2;
    *(uint32_t*)0x7fff001febe8 = 0x2;

    // 0x141866877: mov dword ptr [rbp - 0x250], esi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x141866880: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v19536;

    // 0x1418668ac: cmp word ptr [rbp - 0x180], r9w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1418668cb: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418668dc: mov dword ptr [rbp - 0x210], r10d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1418668e5: cmp word ptr [rbp - 0x148], r9w
    *(bytes<0>*)<sym> = 0xfae3;

    // 0x141866906: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x2e3;

    // 0x141866919: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x1;
    *(uint64_t*)0x7fff001fece0 = v19558;

    // 0x141866923: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v19711;

    // 0x141866932: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x1;
    *(uint64_t*)0x7fff001fec18 = v19766;

    // 0x141866942: test ebx, ebx
    *(bytes<0>*)<sym> = 0x51c;

    // 0x14186695c: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v19830;

    // 0x141866963: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19758;

    // 0x14186696e: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14186697b: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v19867;

    // 0x141866984: cmp r13d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x2763ea;

    // 0x14186698f: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x14186699d: cmp edi, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0xfffffb7e;

    // 0x1418669a6: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1418669c1: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x1;
    *(uint64_t*)0x7fff001fec40 = v19957;

    // 0x141866a64: mov dword ptr [rbp - 0x1e8], edi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0x81;
    *(uint32_t*)0x7fff001fec48 = 0x1f817d;

    // 0x141866a70: cmp r13d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x27e7fc;

    // 0x141866a7b: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x141866acb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20351;

    // 0x141866ae8: mov dword ptr [rbp - 0x238], ebx
    *(uint8_t*)0x7fff001febfb = 0xbc;
    *(uint8_t*)0x7fff001febfa = 0xd4;
    *(uint8_t*)0x7fff001febf9 = 0x4c;
    *(uint8_t*)0x7fff001febf8 = 0xb3;
    *(uint32_t*)0x7fff001febf8 = 0xbcd44cb3;

    // 0x141866af7: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0xb0;
    *(uint8_t*)0x7fff001fed52 = 0xc0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint32_t*)0x7fff001fed50 = 0xb0c00482;

    // 0x141866b08: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x2f;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0xdf;
    *(uint64_t*)0x7fff001fedf8 = v20449;

    // 0x141866b16: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0xfffffffb;

    // 0x141866b1b: mov dword ptr [rbp - 0x234], esi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x14;
    *(uint8_t*)0x7fff001febfd = 0x4c;
    *(uint8_t*)0x7fff001febfc = 0xb3;
    *(uint32_t*)0x7fff001febfc = 0x144cb3;

    // 0x141866b25: mov dword ptr [rbp - 0x23c], edx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x14;
    *(uint8_t*)0x7fff001febf5 = 0x4c;
    *(uint8_t*)0x7fff001febf4 = 0xb3;
    *(uint32_t*)0x7fff001febf4 = 0x144cb3;

    // 0x141866b30: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0x7c;
    *(uint8_t*)0x7fff001febf0 = 0xfb;
    *(uint32_t*)0x7fff001febf0 = 0x1f7cfb;

    // 0x141866b3e: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x2;
    *(uint8_t*)0x7fff001feb91 = 0x32;
    *(uint64_t*)0x7fff001feb90 = v20544;

    // 0x141866b5c: cmp dword ptr [rbp - 0x264], edi
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x141866b85: cmp dword ptr [rbp - 0x268], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866b90: cmp dword ptr [rbp - 0x2a8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866bad: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfff44aa8;

    // 0x141866bb5: test dword ptr [rbp - 0x260], 0x3fffff
    *(bytes<0>*)<sym> = 0x344aa8;

    // 0x141866bc9: mov dword ptr [rbp - 0xa0], r9d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141866bdd: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866bf1: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866bfd: cmp dword ptr [rbp - 0x15c], esi
    *(bytes<0>*)<sym> = 0xffcdccb5;

    // 0x141866c18: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0xdccb5;

    // 0x141866c27: test dword ptr [rbp - 0x250], 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866c40: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866c4b: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141866c5d: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0xb34cc;

    // 0x141866c6f: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfff4cb34;

    // 0x141866c8c: mov dword ptr [rbp - 0xf8], r13d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141866ca7: cmp dword ptr [rbp - 0xd0], r9d
    *(bytes<0>*)<sym> = 0xffebb34d;

    // 0x141866cb4: test dword ptr [rbp - 0x30], 0x3fffff
    *(bytes<0>*)<sym> = 0x144cb3;

    // 0x141866ccb: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x141866cd3: test dword ptr [rbp - 0x48], 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffffb;

    // 0x141866cf5: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141866d21: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xffebb34c;

    // 0x141866d39: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x144cb4;

    // 0x141866d4a: cmp dword ptr [rbp - 0x23c], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866d57: cmp dword ptr [rbp - 4], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141866d68: cmp dword ptr [rbp - 0x240], edx
    *(bytes<0>*)<sym> = 0xfffffb7e;

    // 0x141866d7c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t781;
    *(uint8_t*)0x7fff001fedee = t782;
    *(uint8_t*)0x7fff001feded = t783;
    *(uint8_t*)0x7fff001fedec = t784;
    *(uint8_t*)0x7fff001fedeb = t785;
    *(uint8_t*)0x7fff001fedea = t786;
    *(uint8_t*)0x7fff001fede9 = t787;
    *(uint64_t*)0x7fff001fede8 = v21356;

    // 0x141866d92: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v21373;

    // 0x141866d9b: test dword ptr [rbp - 0xe0], 0x3fffff
    *(bytes<0>*)<sym> = 0x482;

    // 0x141866e93: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t788;
    *(uint8_t*)0x7fff001fedf6 = t789;
    *(uint8_t*)0x7fff001fedf5 = t790;
    *(uint8_t*)0x7fff001fedf4 = t791;
    *(uint8_t*)0x7fff001fedf3 = t792;
    *(uint8_t*)0x7fff001fedf2 = t793;
    *(uint8_t*)0x7fff001fedf1 = t794;
    *(uint64_t*)0x7fff001fedf0 = v21752;

    // 0x141866f36: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21895;

    // 0x141866f7f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t795;
    *(uint8_t*)0x7fff001fed66 = t796;
    *(uint8_t*)0x7fff001fed65 = t797;
    *(uint8_t*)0x7fff001fed64 = t798;
    *(uint8_t*)0x7fff001fed63 = t799;
    *(uint8_t*)0x7fff001fed62 = t800;
    *(uint8_t*)0x7fff001fed61 = t801;
    *(uint64_t*)0x7fff001fed60 = v21969;

    // 0x141866fe7: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t802;
    *(uint8_t*)0x7fff001fec16 = t803;
    *(uint8_t*)0x7fff001fec15 = t804;
    *(uint8_t*)0x7fff001fec14 = t805;
    *(uint8_t*)0x7fff001fec13 = t806;
    *(uint8_t*)0x7fff001fec12 = t807;
    *(uint8_t*)0x7fff001fec11 = t808;
    *(uint64_t*)0x7fff001fec10 = v22083;

    // 0x14186701c: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141867046: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22223;

    // 0x14186706e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xba;
    *(uint8_t*)0x7fff001fee16 = 0x2;
    *(uint8_t*)0x7fff001fee15 = 0xe3;
    *(uint8_t*)0x7fff001fee14 = 0xbe;
    *(uint8_t*)0x7fff001fee13 = 0x77;
    *(uint8_t*)0x7fff001fee12 = 0x8c;
    *(uint8_t*)0x7fff001fee11 = 0x22;
    *(uint64_t*)0x7fff001fee10 = v22249;

    // 0x14186708e: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22290;

    // 0x14186709e: mov dword ptr [rbp - 0x110], edi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1418670af: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v22328;

    // 0x14186710d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t809;
    *(uint8_t*)0x7fff001fedee = t810;
    *(uint8_t*)0x7fff001feded = t811;
    *(uint8_t*)0x7fff001fedec = t812;
    *(uint8_t*)0x7fff001fedeb = t813;
    *(uint8_t*)0x7fff001fedea = t814;
    *(uint8_t*)0x7fff001fede9 = t815;
    *(uint64_t*)0x7fff001fede8 = v22454;

    // 0x141867116: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x18;
    *(uint8_t*)0x7fff001fee1e = 0x44;
    *(uint8_t*)0x7fff001fee1d = 0xbe;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22421;

    // 0x14186711e: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14186712a: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14186713d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xf6;
    *(uint8_t*)0x7fff001fedba = 0xf3;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v22529;

    // 0x141867157: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22573;

    // 0x14186717c: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x4b9;

    // 0x141867188: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint32_t*)0x7fff001fee20 = 0x4b9;

    // 0x14186719f: cmp si, dx
    *(bytes<0>*)<sym> = 0xfff1;

    // 0x1418671a9: cmp r13w, dx
    *(bytes<0>*)<sym> = 0xfd81;

    // 0x1418671de: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22766;

    // 0x1418671e7: cmp bx, ax
    *(bytes<0>*)<sym> = 0x30f;

    // 0x1418671f0: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x309;

    // 0x141867203: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xfb4f;

    // 0x14186720c: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141867232: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x130;

    // 0x141867243: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x1;
    *(uint32_t*)0x7fff001fed08 = 0x130;

    // 0x14186724e: cmp word ptr [rbp - 0x10], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141867259: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14186726c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22995;

    // 0x14186727b: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0xa1;
    *(uint64_t*)0x7fff001fecb8 = v23030;

    // 0x1418672a2: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x130;

    // 0x1418672bd: cmp word ptr [rbp - 4], r10w
    *(bytes<0>*)<sym> = 0xfb47;

    // 0x1418672cc: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x347;

    // 0x1418672da: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141867301: cmp word ptr [rbp - 0x170], r13w
    *(bytes<0>*)<sym> = 0xfe8d;

    // 0x141867316: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x173;

    // 0x141867329: cmp word ptr [rbp - 0x128], r13w
    *(bytes<0>*)<sym> = 0xfe0d;

    // 0x141867336: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x1f3;

    // 0x141867350: cmp word ptr [rbp - 4], r13w
    *(bytes<0>*)<sym> = 0xfed0;

    // 0x141867365: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x130;

    // 0x141867387: cmp word ptr [rbp - 0x1a8], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141867395: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418673b5: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23524;

    // 0x141867435: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x677a5b96906faf32;

    // 0x141867477: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8a70726b30dedbf4;

    // 0x1418674b6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x68e6489848837da5;

    // 0x1418674c6: mov dword ptr [rbp - 4], esi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1418674d5: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x7;

    // 0x1418674fa: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14186756f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v24092;

    // 0x141867587: mov dword ptr [rbp - 0x170], r13d
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x7;

    // 0x141867597: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;
```
