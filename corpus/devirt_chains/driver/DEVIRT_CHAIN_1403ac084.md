# Devirtualized pseudocode — chain driver_1403ac084

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac084` |
| seed | `0xd9722ee875f81820` |
| insns_emulated | `4000` |
| expected_insns | `2174` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141b1b006` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3508 |
| raw mem_writes | 3803 |
| stmts after lifting | 7311 |
| constant-only writes before fold | 4892 |
| constant-only writes after fold  | 4892 |
| byte-stores coalesced | 430 |
| stmts killed by DCE | 4068 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5a3bc5c7fe60b2d6
   rdx = 0xdd0fd21ae0c3bb2e
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001febe0
   rip = 0x141b1b009
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x1)
    t2 = (v4464 - v4466)
    t3 = (v4468 - v4457)
    t4 = (v4508 + v4487)
    t5 = (v4726 - v4537)
    t6 = (v4736 + v4495)
    t7 = (v4869 + v4871)
    t8 = (v4865 + v4873)
    t9 = (v7182 + v4873)
   t10 = (v7493 - v7495)
   t11 = (v7497 + v7462)
   t12 = (v7505 - v7515)
   t13 = (v7530 + v7522)
   t14 = (v7532 + v7540)
   t15 = (v7515 + v7495)
   t16 = concat(extract<63:8>(v7564), 0x0)
   t17 = (v7826 + v7495)
   t18 = (v7828 - v7836)
   t19 = (v7838 + v7846)
   t20 = concat(extract<63:8>(v7848), 0x0)
   t21 = (v9811 - v9813)
   t22 = (v9823 + v9815)
   t23 = (v9893 + v4728)
   t24 = (v9911 + v9903)
   t25 = (v9913 + v9921)
   t26 = (v12308 * v12310)
   t27 = (v12513 * v12515)
   t28 = (v12546 - v12550)
   t29 = (v12560 + v12552)
   t30 = -(v12570)
   t31 = (v13136 * v13138)
   t32 = (v13167 * v13169)
   t33 = (v13296 * v13298)
   t34 = (v13298 - v13304)
   t35 = (v13300 + v13320)
   t36 = (v13344 + v5991)
   t37 = (v17712 ^ v17708)
   t38 = (v17714 * v17708)
   t39 = (v17725 >> 0x3c)
   t40 = (v17734 >> 0x20)
   t41 = (v17736 >> (zext<64>(extract<7:0>(v17727)) & 0x3f))
   t42 = (v17743 ^ v17721)
   t43 = (v17760 * v17708)
   t44 = (v17773 ^ v17771)
   t45 = (v17777 * v17771)
   t46 = (v17788 >> 0x3c)
   t47 = (v17797 >> 0x20)
   t48 = (v17799 >> (zext<64>(extract<7:0>(v17790)) & 0x3f))
   t49 = (v17806 ^ v17784)
   t50 = (v17813 * v17771)
   t51 = (v17820 ^ v17767)
   t52 = concat(0xbce71c28eabba0, ((v17909 == 1) ? 0x1 : 0x0))
   t53 = (v17919 ^ v17917)
   t54 = (v17923 * v17917)
   t55 = (v17934 >> 0x3c)
   t56 = (v17943 >> 0x20)
   t57 = (v17945 >> (zext<64>(extract<7:0>(v17936)) & 0x3f))
   t58 = (v17952 ^ v17930)
   t59 = (v17959 * v17917)
   t60 = (v17966 ^ v17767)
   t61 = concat(0x0, ((v17992 == 1) ? 0x1 : 0x0))
   t62 = (v18015 ^ v18013)
   t63 = (v18017 * v18013)
   t64 = (v18028 >> 0x3c)
   t65 = (v18037 >> 0x20)
   t66 = (v18039 >> (zext<64>(extract<7:0>(v18030)) & 0x3f))
   t67 = (v18046 ^ v18024)
   t68 = (v18070 * v18013)
   t69 = concat(0xbce71c28eabba0, (((v17909 == 1) ? 0x1 : 0x0) & ((v17992 == 1) ? 0x1 : 0x0)))
   t70 = (v18077 ^ v17767)
   t71 = concat(0x0, ((v18117 == 1) ? 0x1 : 0x0))
   t72 = (v17921 ^ v18121)
   t73 = (v18123 * v18121)
   t74 = (v18134 >> 0x3c)
   t75 = (v18143 >> 0x20)
   t76 = (v18145 >> (zext<64>(extract<7:0>(v18136)) & 0x3f))
   t77 = (v18152 ^ v18130)
   t78 = (v18159 * v18121)
   t79 = (v18166 ^ v17767)
   t80 = (v18177 - v17380)
   t81 = (v18211 + v18203)
   t82 = (v18557 - v18555)
   t83 = (v18567 + v18555)
   t84 = (v18590 - v18592)
   t85 = (v18602 + v18592)
   t86 = concat(extract<63:8>(v18606), 0x0)
   t87 = concat(0x0, (((v18117 == 1) ? 0x1 : 0x0) & ((v17909 == 1) ? 0x1 : 0x0)))
   t88 = zext<?>(v18885)
   t89 = -(v18886)
   t90 = (v18900 + v18886)
   t91 = (v18923 - v18925)
   t92 = (v18935 + v18925)
   t93 = (v18958 - v18960)
   t94 = (v18970 + v18960)
   t95 = (v18993 - v18995)
   t96 = (v19005 + v18995)
   t97 = (v19028 - v19030)
   t98 = (v19040 + v19030)
   t99 = (v19096 * v19098)
  t100 = (v19136 * v19134)
  t101 = (v19138 + v19100)
  t102 = (v19130 * v19094)
  t103 = (v19154 * v19098)
  t104 = (v19156 + v15766)
  t105 = (v19098 * v19134)
  t106 = (v19160 + v19150)
  t107 = (v19168 + v19150)
  t108 = (v19255 + v18170)
  t109 = (v19351 + v19343)
  t110 = zext<?>(v19870)
  t111 = zext<?>(v19985)
  t112 = zext<?>(v20214)
  t113 = zext<?>(v20253)
  t114 = zext<?>(v20292)
  t115 = zext<?>(v20369)
  t116 = zext<?>(v20484)
  t117 = zext<?>(v20561)
  t118 = (v21934 >> 0x21)
  t119 = (v21936 * v21943)
  t120 = extract<127:64>((zext<?>(v21936) * 0x7e9eb4c600000000))
  t121 = (v21954 & v21932)
  t122 = (v21956 * v21963)
  t123 = extract<127:64>((zext<?>(v21956) * 0x5ab1bca83f4f5a63))
  t124 = (v21965 + v21950)
  t125 = zext<?>(v21978)
  t126 = (v21987 & v21970)
  t127 = (v21989 + v21989)
  t128 = (v21970 + v22004)
  t129 = (v22006 - v21996)
  t130 = zext<?>(v22018)
  t131 = (v22026 >> 0x27)
  t132 = zext<?>(v22035)
  t133 = zext<?>(v22043)
  t134 = (v22008 & v22051)
  t135 = (v21970 >> 0x26)
  t136 = zext<?>(v22067)
  t137 = zext<?>(v22083)
  t138 = (v22010 & v22051)
  t139 = zext<?>(v22107)
  t140 = zext<?>(v22116)
  t141 = (v22117 << 0x27)
  t142 = (v22125 | v22092)
  t143 = (v22150 - v22132)
  t144 = (v22219 + v22158)
  t145 = (v22438 + v22166)
  t146 = (v22588 ^ v22584)
  t147 = (v22590 * v22584)
  t148 = (v22601 >> 0x3c)
  t149 = (v22610 >> 0x20)
  t150 = (v22612 >> (zext<64>(extract<7:0>(v22603)) & 0x3f))
  t151 = (v22619 ^ v22597)
  t152 = (v22644 * v22584)
  t153 = (v22657 ^ v22655)
  t154 = (v22659 * v22655)
  t155 = (v22670 >> 0x3c)
  t156 = (v22679 >> 0x20)
  t157 = (v22681 >> (zext<64>(extract<7:0>(v22672)) & 0x3f))
  t158 = (v22688 ^ v22666)
  t159 = (v22695 * v22655)
  t160 = (v22651 ^ v22702)
  t161 = (v22713 ^ v22706)
  t162 = (v22737 ^ v22735)
  t163 = (v22739 * v22735)
  t164 = (v22750 >> 0x3c)
  t165 = (v22759 >> 0x20)
  t166 = (v22761 >> (zext<64>(extract<7:0>(v22752)) & 0x3f))
  t167 = (v22768 ^ v22746)
  t168 = (v22775 * v22735)
  t169 = (v22782 ^ v22702)
  t170 = (v22793 ^ v22786)
  t171 = (v22859 | v22795)
  t172 = concat(extract<63:8>(v22795), ((v22866 == 1) ? 0x1 : 0x0))
  t173 = (v22874 ^ v22870)
  t174 = (v22876 * v22870)
  t175 = (v22887 >> 0x3c)
  t176 = (v22896 >> 0x20)
  t177 = (v22898 >> (zext<64>(extract<7:0>(v22889)) & 0x3f))
  t178 = (v22905 ^ v22883)
  t179 = (v22912 * v22870)
  t180 = concat(0x0, (0x1 & ((v22866 == 1) ? 0x1 : 0x0)))
  t181 = (v22919 ^ v22702)
  t182 = (v22937 ^ v22930)
  t183 = concat(0x0, ((v22944 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v22962)
  t185 = zext<?>(v22965)
  t186 = (v22988 ^ v22986)
  t187 = (v22990 * v22986)
  t188 = (v23001 >> 0x3c)
  t189 = (v23010 >> 0x20)
  t190 = (v23012 >> (zext<64>(extract<7:0>(v23003)) & 0x3f))
  t191 = (v23019 ^ v22997)
  t192 = (v23026 * v22986)
  t193 = (v23033 ^ v22702)
  t194 = (v23063 - v23055)
  t195 = (v23073 + v23065)
  t196 = (v23087 ^ v23083)
  t197 = (v23089 * v23083)
  t198 = (v23100 >> 0x3c)
  t199 = (v23109 >> 0x20)
  t200 = (v23111 >> (zext<64>(extract<7:0>(v23102)) & 0x3f))
  t201 = (v23075 * v22973)
  t202 = (v23125 + v23055)
  t203 = (v23118 ^ v23096)
  t204 = (v23137 * v23083)
  t205 = (v23150 ^ v23148)
  t206 = (v23152 * v23148)
  t207 = (v23163 >> 0x3c)
  t208 = (v23172 >> 0x20)
  t209 = (v23174 >> (zext<64>(extract<7:0>(v23165)) & 0x3f))
  t210 = (v23181 ^ v23159)
  t211 = (v23188 * v23148)
  t212 = (v23144 ^ v23195)
  t213 = (v23208 ^ v23206)
  t214 = (v23212 * v23206)
  t215 = (v23223 >> 0x3c)
  t216 = (v23232 >> 0x20)
  t217 = (v23234 >> (zext<64>(extract<7:0>(v23225)) & 0x3f))
  t218 = (v23248 ^ v23199)
  t219 = (v23241 ^ v23219)
  t220 = (v23257 * v23206)
  t221 = (v23264 ^ v23195)
  t222 = (v23275 ^ v23268)
  t223 = (v23297 - v23129)
  t224 = (v23277 | v23250)
  t225 = concat(extract<63:8>(v23324), ((v23329 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v23324), (((v23329 == 1) ? 0x1 : 0x0) & 0x1))
  t227 = (v23342 ^ v23340)
  t228 = (v23344 * v23340)
  t229 = (v23355 >> 0x3c)
  t230 = (v23364 >> 0x20)
  t231 = (v23366 >> (zext<64>(extract<7:0>(v23357)) & 0x3f))
  t232 = (v23373 ^ v23351)
  t233 = (v23380 * v23340)
  t234 = (v23387 ^ v23195)
  t235 = concat(0x0, ((v23406 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v23413)
  t237 = zext<?>(v23416)
  t238 = (v23428 ^ v23426)
  t239 = (v23430 * v23426)
  t240 = (v23441 >> 0x3c)
  t241 = (v23450 >> 0x20)
  t242 = (v23452 >> (zext<64>(extract<7:0>(v23443)) & 0x3f))
  t243 = (v23459 ^ v23437)
  t244 = (v23466 * v23426)
  t245 = (v23473 ^ v23195)
  t246 = (v23495 - v23129)
  t247 = (v23497 - v23320)
  t248 = (v23513 + v23505)
  t249 = (v23527 ^ v23523)
  t250 = (v23529 * v23523)
  t251 = (v23540 >> 0x3c)
  t252 = (v23549 >> 0x20)
  t253 = (v23551 >> (zext<64>(extract<7:0>(v23542)) & 0x3f))
  t254 = (v23567 ^ v23565)
  t255 = (v23571 * v23565)
  t256 = (v23582 >> 0x3c)
  t257 = (v23591 >> 0x20)
  t258 = (v23593 >> (zext<64>(extract<7:0>(v23584)) & 0x3f))
  t259 = (v23558 ^ v23536)
  t260 = (v23607 * v23523)
  t261 = (v23600 ^ v23578)
  t262 = (v23618 * v23565)
  t263 = (v23614 ^ v23625)
  t264 = (v23636 ^ v23629)
  t265 = (v23647 ^ v23645)
  t266 = (v23649 * v23645)
  t267 = (v23660 >> 0x3c)
  t268 = (v23669 >> 0x20)
  t269 = (v23671 >> (zext<64>(extract<7:0>(v23662)) & 0x3f))
  t270 = (v23678 ^ v23656)
  t271 = (v23685 * v23645)
  t272 = (v23692 ^ v23625)
  t273 = (v23703 ^ v23696)
  t274 = (v23714 ^ v23712)
  t275 = (v23718 * v23712)
  t276 = (v23729 >> 0x3c)
  t277 = (v23738 >> 0x20)
  t278 = (v23740 >> (zext<64>(extract<7:0>(v23731)) & 0x3f))
  t279 = (v23705 | v23638)
  t280 = (v23747 ^ v23725)
  t281 = (v23761 * v23712)
  t282 = (v23768 ^ v23625)
  t283 = (v23779 ^ v23772)
  t284 = (v23515 * v23424)
  t285 = (v23320 + v23801)
  t286 = (v23816 + v23129)
  t287 = (v23826 - v23818)
  t288 = (v23781 | v23754)
  t289 = concat(0x0, ((v23858 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v23864)
  t291 = (v23876 ^ v23874)
  t292 = (v23878 * v23874)
  t293 = (v23889 >> 0x3c)
  t294 = (v23898 >> 0x20)
  t295 = (v23900 >> (zext<64>(extract<7:0>(v23891)) & 0x3f))
  t296 = (v23907 ^ v23885)
  t297 = (v23914 * v23874)
  t298 = (v23921 ^ v23625)
  t299 = (v23943 - v23129)
  t300 = (v23945 - v23320)
  t301 = (v23953 - v23801)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v3474)
  t387 = extract<55:48>(v3474)
  t388 = extract<47:40>(v3474)
  t389 = extract<39:32>(v3474)
  t390 = extract<31:24>(v3474)
  t391 = extract<23:16>(v3474)
  t392 = extract<15:8>(v3474)
  t393 = extract<63:56>(v3513)
  t394 = extract<55:48>(v3513)
  t395 = extract<47:40>(v3513)
  t396 = extract<39:32>(v3513)
  t397 = extract<31:24>(v3513)
  t398 = extract<23:16>(v3513)
  t399 = extract<15:8>(v3513)
  t400 = extract<63:56>(v3526)
  t401 = extract<55:48>(v3526)
  t402 = extract<47:40>(v3526)
  t403 = extract<39:32>(v3526)
  t404 = extract<31:24>(v3526)
  t405 = extract<23:16>(v3526)
  t406 = extract<15:8>(v3526)
  t407 = extract<63:56>(v3539)
  t408 = extract<55:48>(v3539)
  t409 = extract<47:40>(v3539)
  t410 = extract<39:32>(v3539)
  t411 = extract<31:24>(v3539)
  t412 = extract<23:16>(v3539)
  t413 = extract<15:8>(v3539)
  t414 = extract<63:56>(v3565)
  t415 = extract<55:48>(v3565)
  t416 = extract<47:40>(v3565)
  t417 = extract<39:32>(v3565)
  t418 = extract<31:24>(v3565)
  t419 = extract<23:16>(v3565)
  t420 = extract<15:8>(v3565)
  t421 = extract<63:56>(v3578)
  t422 = extract<55:48>(v3578)
  t423 = extract<47:40>(v3578)
  t424 = extract<39:32>(v3578)
  t425 = extract<31:24>(v3578)
  t426 = extract<23:16>(v3578)
  t427 = extract<15:8>(v3578)
  t428 = extract<63:56>(v3617)
  t429 = extract<55:48>(v3617)
  t430 = extract<47:40>(v3617)
  t431 = extract<39:32>(v3617)
  t432 = extract<31:24>(v3617)
  t433 = extract<23:16>(v3617)
  t434 = extract<15:8>(v3617)
  t435 = extract<63:56>(v3630)
  t436 = extract<55:48>(v3630)
  t437 = extract<47:40>(v3630)
  t438 = extract<39:32>(v3630)
  t439 = extract<31:24>(v3630)
  t440 = extract<23:16>(v3630)
  t441 = extract<15:8>(v3630)
  t442 = extract<63:56>(v3669)
  t443 = extract<55:48>(v3669)
  t444 = extract<47:40>(v3669)
  t445 = extract<39:32>(v3669)
  t446 = extract<31:24>(v3669)
  t447 = extract<23:16>(v3669)
  t448 = extract<15:8>(v3669)
  t449 = extract<63:56>(v4468)
  t450 = extract<55:48>(v4468)
  t451 = extract<47:40>(v4468)
  t452 = extract<39:32>(v4468)
  t453 = extract<31:24>(v4468)
  t454 = extract<23:16>(v4468)
  t455 = extract<15:8>(v4468)
  t456 = extract<63:56>(v4510)
  t457 = extract<55:48>(v4510)
  t458 = extract<47:40>(v4510)
  t459 = extract<39:32>(v4510)
  t460 = extract<31:24>(v4510)
  t461 = extract<23:16>(v4510)
  t462 = extract<15:8>(v4510)
  t463 = extract<63:56>(v4728)
  t464 = extract<55:48>(v4728)
  t465 = extract<47:40>(v4728)
  t466 = extract<39:32>(v4728)
  t467 = extract<31:24>(v4728)
  t468 = extract<23:16>(v4728)
  t469 = extract<15:8>(v4728)
  t470 = extract<63:56>(v4873)
  t471 = extract<55:48>(v4873)
  t472 = extract<47:40>(v4873)
  t473 = extract<39:32>(v4873)
  t474 = extract<31:24>(v4873)
  t475 = extract<23:16>(v4873)
  t476 = extract<15:8>(v4873)
  t477 = extract<63:56>(v7848)
  t478 = extract<55:48>(v7848)
  t479 = extract<47:40>(v7848)
  t480 = extract<39:32>(v7848)
  t481 = extract<31:24>(v7848)
  t482 = extract<23:16>(v7848)
  t483 = extract<15:8>(v7848)
  t484 = extract<63:56>(v12525)
  t485 = extract<55:48>(v12525)
  t486 = extract<47:40>(v12525)
  t487 = extract<39:32>(v12525)
  t488 = extract<31:24>(v12525)
  t489 = extract<23:16>(v12525)
  t490 = extract<15:8>(v12525)
  t491 = extract<63:56>(v12646)
  t492 = extract<55:48>(v12646)
  t493 = extract<47:40>(v12646)
  t494 = extract<39:32>(v12646)
  t495 = extract<31:24>(v12646)
  t496 = extract<23:16>(v12646)
  t497 = extract<15:8>(v12646)
  t498 = extract<63:56>(v12688)
  t499 = extract<55:48>(v12688)
  t500 = extract<47:40>(v12688)
  t501 = extract<39:32>(v12688)
  t502 = extract<31:24>(v12688)
  t503 = extract<23:16>(v12688)
  t504 = extract<15:8>(v12688)
  t505 = extract<63:56>(v13148)
  t506 = extract<55:48>(v13148)
  t507 = extract<47:40>(v13148)
  t508 = extract<39:32>(v13148)
  t509 = extract<31:24>(v13148)
  t510 = extract<23:16>(v13148)
  t511 = extract<15:8>(v13148)
  t512 = extract<63:56>(v13179)
  t513 = extract<55:48>(v13179)
  t514 = extract<47:40>(v13179)
  t515 = extract<39:32>(v13179)
  t516 = extract<31:24>(v13179)
  t517 = extract<23:16>(v13179)
  t518 = extract<15:8>(v13179)
  t519 = extract<63:56>(v13454)
  t520 = extract<55:48>(v13454)
  t521 = extract<47:40>(v13454)
  t522 = extract<39:32>(v13454)
  t523 = extract<31:24>(v13454)
  t524 = extract<23:16>(v13454)
  t525 = extract<15:8>(v13454)
  t526 = extract<63:56>(v14002)
  t527 = extract<55:48>(v14002)
  t528 = extract<47:40>(v14002)
  t529 = extract<39:32>(v14002)
  t530 = extract<31:24>(v14002)
  t531 = extract<23:16>(v14002)
  t532 = extract<15:8>(v14002)
  t533 = extract<63:56>(v14010)
  t534 = extract<55:48>(v14010)
  t535 = extract<47:40>(v14010)
  t536 = extract<39:32>(v14010)
  t537 = extract<31:24>(v14010)
  t538 = extract<23:16>(v14010)
  t539 = extract<15:8>(v14010)
  t540 = extract<63:56>(v14040)
  t541 = extract<55:48>(v14040)
  t542 = extract<47:40>(v14040)
  t543 = extract<39:32>(v14040)
  t544 = extract<31:24>(v14040)
  t545 = extract<23:16>(v14040)
  t546 = extract<15:8>(v14040)
  t547 = extract<63:56>(v14020)
  t548 = extract<55:48>(v14020)
  t549 = extract<47:40>(v14020)
  t550 = extract<39:32>(v14020)
  t551 = extract<31:24>(v14020)
  t552 = extract<23:16>(v14020)
  t553 = extract<15:8>(v14020)
  t554 = extract<63:56>(v14024)
  t555 = extract<55:48>(v14024)
  t556 = extract<47:40>(v14024)
  t557 = extract<39:32>(v14024)
  t558 = extract<31:24>(v14024)
  t559 = extract<23:16>(v14024)
  t560 = extract<15:8>(v14024)
  t561 = extract<63:56>(v14026)
  t562 = extract<55:48>(v14026)
  t563 = extract<47:40>(v14026)
  t564 = extract<39:32>(v14026)
  t565 = extract<31:24>(v14026)
  t566 = extract<23:16>(v14026)
  t567 = extract<15:8>(v14026)
  t568 = extract<63:56>(v14032)
  t569 = extract<55:48>(v14032)
  t570 = extract<47:40>(v14032)
  t571 = extract<39:32>(v14032)
  t572 = extract<31:24>(v14032)
  t573 = extract<23:16>(v14032)
  t574 = extract<15:8>(v14032)
  t575 = extract<63:56>(v14412)
  t576 = extract<55:48>(v14412)
  t577 = extract<47:40>(v14412)
  t578 = extract<39:32>(v14412)
  t579 = extract<31:24>(v14412)
  t580 = extract<23:16>(v14412)
  t581 = extract<15:8>(v14412)
  t582 = extract<63:56>(v14042)
  t583 = extract<55:48>(v14042)
  t584 = extract<47:40>(v14042)
  t585 = extract<39:32>(v14042)
  t586 = extract<31:24>(v14042)
  t587 = extract<23:16>(v14042)
  t588 = extract<15:8>(v14042)
  t589 = extract<63:56>(v14046)
  t590 = extract<55:48>(v14046)
  t591 = extract<47:40>(v14046)
  t592 = extract<39:32>(v14046)
  t593 = extract<31:24>(v14046)
  t594 = extract<23:16>(v14046)
  t595 = extract<15:8>(v14046)
  t596 = extract<63:56>(v14840)
  t597 = extract<55:48>(v14840)
  t598 = extract<47:40>(v14840)
  t599 = extract<39:32>(v14840)
  t600 = extract<31:24>(v14840)
  t601 = extract<23:16>(v14840)
  t602 = extract<15:8>(v14840)
  t603 = extract<63:56>(v14853)
  t604 = extract<55:48>(v14853)
  t605 = extract<47:40>(v14853)
  t606 = extract<39:32>(v14853)
  t607 = extract<31:24>(v14853)
  t608 = extract<23:16>(v14853)
  t609 = extract<15:8>(v14853)
  t610 = extract<63:56>(v15032)
  t611 = extract<55:48>(v15032)
  t612 = extract<47:40>(v15032)
  t613 = extract<39:32>(v15032)
  t614 = extract<31:24>(v15032)
  t615 = extract<23:16>(v15032)
  t616 = extract<15:8>(v15032)
  t617 = extract<63:56>(v15045)
  t618 = extract<55:48>(v15045)
  t619 = extract<47:40>(v15045)
  t620 = extract<39:32>(v15045)
  t621 = extract<31:24>(v15045)
  t622 = extract<23:16>(v15045)
  t623 = extract<15:8>(v15045)
  t624 = extract<63:56>(v15058)
  t625 = extract<55:48>(v15058)
  t626 = extract<47:40>(v15058)
  t627 = extract<39:32>(v15058)
  t628 = extract<31:24>(v15058)
  t629 = extract<23:16>(v15058)
  t630 = extract<15:8>(v15058)
  t631 = extract<63:56>(v15071)
  t632 = extract<55:48>(v15071)
  t633 = extract<47:40>(v15071)
  t634 = extract<39:32>(v15071)
  t635 = extract<31:24>(v15071)
  t636 = extract<23:16>(v15071)
  t637 = extract<15:8>(v15071)
  t638 = extract<63:56>(v15084)
  t639 = extract<55:48>(v15084)
  t640 = extract<47:40>(v15084)
  t641 = extract<39:32>(v15084)
  t642 = extract<31:24>(v15084)
  t643 = extract<23:16>(v15084)
  t644 = extract<15:8>(v15084)
  t645 = (v17894 - v17901)
  t646 = ((v17909 == 1) ? 0x1 : 0x0)
  t647 = (v17970 - v17977)
  t648 = (v18095 - v18102)
  t649 = extract<63:56>(v18571)
  t650 = extract<55:48>(v18571)
  t651 = extract<47:40>(v18571)
  t652 = extract<39:32>(v18571)
  t653 = extract<31:24>(v18571)
  t654 = extract<23:16>(v18571)
  t655 = extract<15:8>(v18571)
  t656 = extract<63:56>(v18606)
  t657 = extract<55:48>(v18606)
  t658 = extract<47:40>(v18606)
  t659 = extract<39:32>(v18606)
  t660 = extract<31:24>(v18606)
  t661 = extract<23:16>(v18606)
  t662 = extract<15:8>(v18606)
  t663 = extract<63:56>(v18848)
  t664 = extract<55:48>(v18848)
  t665 = extract<47:40>(v18848)
  t666 = extract<39:32>(v18848)
  t667 = extract<31:24>(v18848)
  t668 = extract<23:16>(v18848)
  t669 = extract<15:8>(v18848)
  t670 = (extract<31:0>(v18883) * 0xeb94a415)
  t671 = extract<63:56>(v18904)
  t672 = extract<55:48>(v18904)
  t673 = extract<47:40>(v18904)
  t674 = extract<39:32>(v18904)
  t675 = extract<31:24>(v18904)
  t676 = extract<23:16>(v18904)
  t677 = extract<15:8>(v18904)
  t678 = extract<63:56>(v18939)
  t679 = extract<55:48>(v18939)
  t680 = extract<47:40>(v18939)
  t681 = extract<39:32>(v18939)
  t682 = extract<31:24>(v18939)
  t683 = extract<23:16>(v18939)
  t684 = extract<15:8>(v18939)
  t685 = extract<63:56>(v18974)
  t686 = extract<55:48>(v18974)
  t687 = extract<47:40>(v18974)
  t688 = extract<39:32>(v18974)
  t689 = extract<31:24>(v18974)
  t690 = extract<23:16>(v18974)
  t691 = extract<15:8>(v18974)
  t692 = extract<63:56>(v19009)
  t693 = extract<55:48>(v19009)
  t694 = extract<47:40>(v19009)
  t695 = extract<39:32>(v19009)
  t696 = extract<31:24>(v19009)
  t697 = extract<23:16>(v19009)
  t698 = extract<15:8>(v19009)
  t699 = extract<63:56>(v19044)
  t700 = extract<55:48>(v19044)
  t701 = extract<47:40>(v19044)
  t702 = extract<39:32>(v19044)
  t703 = extract<31:24>(v19044)
  t704 = extract<23:16>(v19044)
  t705 = extract<15:8>(v19044)
  t706 = extract<63:56>(v19216)
  t707 = extract<55:48>(v19216)
  t708 = extract<47:40>(v19216)
  t709 = extract<39:32>(v19216)
  t710 = extract<31:24>(v19216)
  t711 = extract<23:16>(v19216)
  t712 = extract<15:8>(v19216)
  t713 = concat(v14193, v14194, v14195, v14196, v14197, v14198, v14199, v14200, v18580, v18581, v18582, v18583, v18584, v18585, v18586, v18587)
  t714 = concat(v18851, v18852, v18853, v18854, v18855, v18856, v18857, v18858, v14223, v14224, v14225, v14226, v14227, v14228, v14229, v14230)
  t715 = concat(v14459, v14460, v14461, v14462, v14463, v14464, v14465, v14466, v18862, v18863, v18864, v18865, v18866, v18867, v18868, v18869)
  t716 = concat(v18948, v18949, v18950, v18951, v18952, v18953, v18954, v18955, v18913, v18914, v18915, v18916, v18917, v18918, v18919, v18920)
  t717 = concat(v14503, v14504, v14505, v14506, v14507, v14508, v14509, v14510, v14492, v14493, v14494, v14495, v14496, v14497, v14498, v14499)
  t718 = concat(v14544, v14545, v14546, v14547, v14548, v14549, v14550, v14551, v18983, v18984, v18985, v18986, v18987, v18988, v18989, v18990)
  t719 = concat(v19053, v19054, v19055, v19056, v19057, v19058, v19059, v19060, v19018, v19019, v19020, v19021, v19022, v19023, v19024, v19025)
  t720 = concat(v14653, v14654, v14655, v14656, v14657, v14658, v14659, v14660, v19225, v19226, v19227, v19228, v19229, v19230, v19231, v19232)
  t721 = extract<63:56>(v19643)
  t722 = extract<55:48>(v19643)
  t723 = extract<47:40>(v19643)
  t724 = extract<39:32>(v19643)
  t725 = extract<31:24>(v19643)
  t726 = extract<23:16>(v19643)
  t727 = extract<15:8>(v19643)
  t728 = extract<63:56>(v20931)
  t729 = extract<55:48>(v20931)
  t730 = extract<47:40>(v20931)
  t731 = extract<39:32>(v20931)
  t732 = extract<31:24>(v20931)
  t733 = extract<23:16>(v20931)
  t734 = extract<15:8>(v20931)
  t735 = extract<63:56>(v20950)
  t736 = extract<55:48>(v20950)
  t737 = extract<47:40>(v20950)
  t738 = extract<39:32>(v20950)
  t739 = extract<31:24>(v20950)
  t740 = extract<23:16>(v20950)
  t741 = extract<15:8>(v20950)
  t742 = extract<63:56>(v20976)
  t743 = extract<55:48>(v20976)
  t744 = extract<47:40>(v20976)
  t745 = extract<39:32>(v20976)
  t746 = extract<31:24>(v20976)
  t747 = extract<23:16>(v20976)
  t748 = extract<15:8>(v20976)
  t749 = extract<63:56>(v20989)
  t750 = extract<55:48>(v20989)
  t751 = extract<47:40>(v20989)
  t752 = extract<39:32>(v20989)
  t753 = extract<31:24>(v20989)
  t754 = extract<23:16>(v20989)
  t755 = extract<15:8>(v20989)
  t756 = extract<63:56>(v21002)
  t757 = extract<55:48>(v21002)
  t758 = extract<47:40>(v21002)
  t759 = extract<39:32>(v21002)
  t760 = extract<31:24>(v21002)
  t761 = extract<23:16>(v21002)
  t762 = extract<15:8>(v21002)
  t763 = extract<63:56>(v21015)
  t764 = extract<55:48>(v21015)
  t765 = extract<47:40>(v21015)
  t766 = extract<39:32>(v21015)
  t767 = extract<31:24>(v21015)
  t768 = extract<23:16>(v21015)
  t769 = extract<15:8>(v21015)
  t770 = extract<63:56>(v21028)
  t771 = extract<55:48>(v21028)
  t772 = extract<47:40>(v21028)
  t773 = extract<39:32>(v21028)
  t774 = extract<31:24>(v21028)
  t775 = extract<23:16>(v21028)
  t776 = extract<15:8>(v21028)
  t777 = extract<63:56>(v21041)
  t778 = extract<55:48>(v21041)
  t779 = extract<47:40>(v21041)
  t780 = extract<39:32>(v21041)
  t781 = extract<31:24>(v21041)
  t782 = extract<23:16>(v21041)
  t783 = extract<15:8>(v21041)
  t784 = extract<63:56>(v21054)
  t785 = extract<55:48>(v21054)
  t786 = extract<47:40>(v21054)
  t787 = extract<39:32>(v21054)
  t788 = extract<31:24>(v21054)
  t789 = extract<23:16>(v21054)
  t790 = extract<15:8>(v21054)
  t791 = extract<63:56>(v21067)
  t792 = extract<55:48>(v21067)
  t793 = extract<47:40>(v21067)
  t794 = extract<39:32>(v21067)
  t795 = extract<31:24>(v21067)
  t796 = extract<23:16>(v21067)
  t797 = extract<15:8>(v21067)
  t798 = ((extract<95:64>((zext<?>(v21956) * 0x5ab1bca83f4f5a63)) + extract<95:64>((zext<?>(v21936) * 0x7e9eb4c600000000))) + zext<?>(v21972))
  t799 = (v21978 & 0x3)
  t800 = (v22018 << 0x19)
  t801 = (v22035 | extract<31:0>(v22028))
  t802 = (extract<31:0>(v22060) & 0x1c8aa1b)
  t803 = (v22053 - v22004)
  t804 = (v22043 + zext<?>(v22077))
  t805 = (v22053 - v22092)
  t806 = (v22083 - (v22067 + zext<?>(v22101)))
  t807 = (v22107 + 0xe4550d)
  t808 = extract<63:56>(v22132)
  t809 = extract<55:48>(v22132)
  t810 = extract<47:40>(v22132)
  t811 = extract<39:32>(v22132)
  t812 = extract<31:24>(v22132)
  t813 = extract<23:16>(v22132)
  t814 = extract<15:8>(v22132)
  t815 = extract<63:56>(v22442)
  t816 = extract<55:48>(v22442)
  t817 = extract<47:40>(v22442)
  t818 = extract<39:32>(v22442)
  t819 = extract<31:24>(v22442)
  t820 = extract<23:16>(v22442)
  t821 = extract<15:8>(v22442)
  t822 = extract<63:56>(v22715)
  t823 = extract<55:48>(v22715)
  t824 = extract<47:40>(v22715)
  t825 = extract<39:32>(v22715)
  t826 = extract<31:24>(v22715)
  t827 = extract<23:16>(v22715)
  t828 = extract<15:8>(v22715)
  t829 = extract<63:56>(v22795)
  t830 = extract<55:48>(v22795)
  t831 = extract<47:40>(v22795)
  t832 = extract<39:32>(v22795)
  t833 = extract<31:24>(v22795)
  t834 = extract<23:16>(v22795)
  t835 = extract<15:8>(v22795)
  t836 = extract<63:56>(v22939)
  t837 = extract<55:48>(v22939)
  t838 = extract<47:40>(v22939)
  t839 = extract<39:32>(v22939)
  t840 = extract<31:24>(v22939)
  t841 = extract<23:16>(v22939)
  t842 = extract<15:8>(v22939)
  t843 = (0x1 & ((v22866 == 1) ? 0x1 : 0x0))
  t844 = zext<?>(v22961)
  t845 = (extract<31:0>(v22959) & v22962)
  t846 = extract<63:56>(v22966)
  t847 = extract<55:48>(v22966)
  t848 = extract<47:40>(v22966)
  t849 = extract<39:32>(v22966)
  t850 = extract<31:24>(v22965)
  t851 = extract<23:16>(v22965)
  t852 = extract<15:8>(v22965)
  t853 = extract<63:56>(v23037)
  t854 = extract<55:48>(v23037)
  t855 = extract<47:40>(v23037)
  t856 = extract<39:32>(v23037)
  t857 = extract<31:24>(v23037)
  t858 = extract<23:16>(v23037)
  t859 = extract<15:8>(v23037)
  t860 = (v23391 - v23398)
  t861 = (((v23329 == 1) ? 0x1 : 0x0) & 0x1)
  t862 = zext<?>(v23412)
  t863 = (extract<31:0>(v23410) & v23413)
  t864 = extract<63:56>(v23477)
  t865 = extract<55:48>(v23477)
  t866 = extract<47:40>(v23477)
  t867 = extract<39:32>(v23477)
  t868 = extract<31:24>(v23477)
  t869 = extract<23:16>(v23477)
  t870 = extract<15:8>(v23477)
  t871 = extract<63:56>(v23424)
  t872 = extract<55:48>(v23424)
  t873 = extract<47:40>(v23424)
  t874 = extract<39:32>(v23424)
  t875 = extract<31:24>(v23416)
  t876 = extract<23:16>(v23416)
  t877 = extract<15:8>(v23416)
  t878 = (extract<31:0>(v23862) & 0x1)
  t879 = extract<63:56>(v23925)
  t880 = extract<55:48>(v23925)
  t881 = extract<47:40>(v23925)
  t882 = extract<39:32>(v23925)
  t883 = extract<31:24>(v23925)
  t884 = extract<23:16>(v23925)
  t885 = extract<15:8>(v23925)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413dda89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140eb9337: mov rbp, rsp
    rbp = v2770;

    // 0x140eb9341: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140eb9349: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140eb9358: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140eb93ce: mov rdi, rcx
    rdi = v2924;

    // 0x140eb93d1: mov r10, rcx
    r10 = v2924;

    // 0x140eb93d4: xor rdi, rsi
    rdi = v2926;

    // 0x140eb93db: mov rcx, rdi
    rcx = v2939;

    // 0x140eb93e2: mov r11, rdi
    r11 = v2939;

    // 0x140eb93f6: mov r9, r10
    r9 = v2930;

    // 0x140eb93f9: mov r15, r10
    r15 = v2930;

    // 0x140eb93fc: xor r9, r8
    r9 = v2968;

    // 0x140eb9403: mov rcx, r9
    rcx = v2981;

    // 0x140eb940a: mov r10, r9
    r10 = v2981;

    // 0x140eb9426: mov r9, r12
    r9 = v2673;

    // 0x140eb942c: mov r12, rbx
    r12 = v3036;

    // 0x140eb945e: mov rdi, r15
    rdi = v2972;

    // 0x140eb9461: xor rdi, rsi
    rdi = v3081;

    // 0x140eb9468: mov rcx, rdi
    rcx = v3103;

    // 0x140eb946f: mov r8, rdi
    r8 = v3103;

    // 0x140eb94b0: mov rdi, r15
    rdi = v2972;

    // 0x140eb94b3: xor rdi, rsi
    rdi = v3189;

    // 0x140eb94ba: mov rcx, rdi
    rcx = v3200;

    // 0x140eb94c1: mov r8, rdi
    r8 = v3200;

    // 0x140eb9509: imul rdx, rdi
    rdx = v2916;

    // 0x140eb950d: mov r8, rdi
    r8 = v3311;

    // 0x140eb9528: mov r11, qword ptr [rbp - 0x18]
    r11 = v2876;

    // 0x140eb952c: mov rdx, r11
    rdx = v3363;

    // 0x140eb954f: imul rdi, r8
    rdi = v3377;

    // 0x140eb9563: mov rdi, r11
    rdi = v3363;

    // 0x140eb9576: mov rax, qword ptr [rbp - 0x38]
    rax = v2852;

    // 0x140eb9585: mov rdi, qword ptr [r9]
    rdi = v2710;

    // 0x140eb958f: mov rdi, qword ptr [r9 + 8]
    rdi = v2048;

    // 0x140eb95b0: mov rdi, qword ptr [r9 + 0x30]
    rdi = v2050;

    // 0x140eb95bb: mov rdi, qword ptr [r9 + 0x50]
    rdi = v2054;

    // 0x140eb95c6: mov rdi, qword ptr [r9 + 0x88]
    rdi = v2058;

    // 0x140eb95d4: mov rdi, qword ptr [r9 + 0xc0]
    rdi = v2390;

    // 0x140eb95e2: mov rdi, qword ptr [r9 + 0xe8]
    rdi = v2051;

    // 0x140eb95f0: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x140eb9617: mov rdi, qword ptr [r9 + 0x150]
    rdi = v2403;

    // 0x140eb9625: mov rdi, qword ptr [r9 + 0x158]
    rdi = v2059;

    // 0x140eb964f: mov rdi, qword ptr [r9 + 0x170]
    rdi = v2049;

    // 0x140eb9693: mov rdi, rcx
    rdi = v3716;

    // 0x140eb9696: mov r10, rcx
    r10 = v3716;

    // 0x140eb9699: xor rdi, rsi
    rdi = v3718;

    // 0x140eb96a0: mov rcx, rdi
    rcx = v3731;

    // 0x140eb96a7: mov rbx, rdi
    rbx = v3731;

    // 0x140eb96bb: mov r9, r10
    r9 = v3722;

    // 0x140eb96be: mov r11, r10
    r11 = v3722;

    // 0x140eb96c1: xor r9, r8
    r9 = v3760;

    // 0x140eb96c8: mov rcx, r9
    rcx = v3773;

    // 0x140eb96cf: mov r10, r9
    r10 = v3773;

    // 0x140eb970c: mov rdi, r11
    rdi = v3764;

    // 0x140eb9716: xor rdi, rsi
    rdi = v3855;

    // 0x140eb971d: mov rcx, rdi
    rcx = v3877;

    // 0x140eb9724: mov r8, rdi
    r8 = v3877;

    // 0x140eb972b: shr r8, cl
    r8 = v3892;

    // 0x140eb9753: sete r13b
    r13 = t1;

    // 0x140eb9765: mov r8, rdx
    r8 = v3710;

    // 0x140eb9768: xor r8, rdi
    r8 = v3955;

    // 0x140eb976f: mov rcx, r8
    rcx = v3966;

    // 0x140eb9776: mov rsi, r8
    rsi = v3966;

    // 0x140eb978a: mov r10, rdx
    r10 = v3710;

    // 0x140eb978d: xor r10, r9
    r10 = v3995;

    // 0x140eb9794: mov rcx, r10
    rcx = v4006;

    // 0x140eb979b: mov rax, r10
    rax = v4006;

    // 0x140eb97b6: mov r9, rax
    r9 = v4053;

    // 0x140eb97df: mov rdi, rdx
    rdi = v3710;

    // 0x140eb97e9: xor rdi, rsi
    rdi = v4092;

    // 0x140eb97f0: mov rcx, rdi
    rcx = v4114;

    // 0x140eb97f7: mov r8, rdi
    r8 = v4114;

    // 0x140eb9836: mov rdi, r11
    rdi = v3764;

    // 0x140eb9839: xor rdi, rsi
    rdi = v4198;

    // 0x140eb9840: mov rcx, rdi
    rcx = v4209;

    // 0x140eb9847: mov r8, rdi
    r8 = v4209;

    // 0x140eb9885: xor rdx, rsi
    rdx = v4288;

    // 0x140eb988c: mov rcx, rdx
    rcx = v4297;

    // 0x140eb9893: mov r8, rdx
    r8 = v4297;

    // 0x140eb98ee: imul r12, rax
    r12 = v3436;

    // 0x140eb98f2: mov r14, rax
    r14 = v4434;

    // 0x140eb990d: mov r10, qword ptr [rbp - 0x40]
    r10 = v3578;

    // 0x140eb9911: sub rax, r10
    rax = t2;

    // 0x140eb991b: sub rax, rdx
    rax = t3;

    // 0x140eb991e: mov rbx, rdx
    rbx = v4457;

    // 0x140eb992f: add rdx, rax
    rdx = t4;

    // 0x140eb9932: mov r15, rdx
    r15 = v4510;

    // 0x140eb9939: mov r13, qword ptr [rbp - 0x38]
    r13 = v2852;

    // 0x140eb9953: mov r8, rax
    r8 = v4539;

    // 0x140eb9956: xor r8, rdi
    r8 = v4541;

    // 0x140eb995d: mov rcx, r8
    rcx = v4552;

    // 0x140eb9964: mov rsi, r8
    rsi = v4552;

    // 0x140eb9978: mov r11, rax
    r11 = v4539;

    // 0x140eb997b: xor r11, r9
    r11 = v4581;

    // 0x140eb9982: mov rcx, r11
    rcx = v4592;

    // 0x140eb9989: mov rdx, r11
    rdx = v4592;

    // 0x140eb99bb: mov r8, rax
    r8 = v4539;

    // 0x140eb99be: xor r8, rsi
    r8 = v4659;

    // 0x140eb99c5: mov rcx, r8
    rcx = v4670;

    // 0x140eb99cc: mov r9, r8
    r9 = v4670;

    // 0x140eb99ed: mov rsi, r10
    rsi = v4466;

    // 0x140eb99f0: sub rsi, r12
    rsi = t5;

    // 0x140eb99f3: mov r9, rsi
    r9 = v4728;

    // 0x140eb9a10: xor rax, rdi
    rax = v4765;

    // 0x140eb9a17: mov rcx, rax
    rcx = v4774;

    // 0x140eb9a1e: mov r8, rax
    r8 = v4774;

    // 0x140eb9a4d: imul rcx, r15
    rcx = v4518;

    // 0x140eb9a51: lea rdx, [r9 + rbx]
    rdx = t6;

    // 0x140eb9a5f: add rdx, rax
    rdx = t7;

    // 0x140eb9a69: add rcx, rdx
    rcx = t8;

    // 0x140eb9a6c: mov r11, r13
    r11 = v4531;

    // 0x140eb9a82: mov r15, qword ptr [rbp - 0x68]
    r15 = v2807;

    // 0x140eb9a90: mov r9, rdi
    r9 = v4930;

    // 0x140eb9b14: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2876;

    // 0x140eb9b18: mov rcx, rdi
    rcx = v5150;

    // 0x140eb9b3c: imul rdx, r14
    rdx = v5164;

    // 0x140eb9b50: mov rax, rdi
    rax = v5150;

    // 0x140eb9b7c: mov rdi, rdx
    rdi = v5246;

    // 0x140eb9b86: mov rcx, rdi
    rcx = v5259;

    // 0x140eb9b8d: mov rax, rdi
    rax = v5259;

    // 0x140eb9ba1: mov r9, rdx
    r9 = v5246;

    // 0x140eb9bab: mov rcx, r9
    rcx = v5299;

    // 0x140eb9bb2: mov r11, r9
    r11 = v5299;

    // 0x140eb9be4: mov r8, rdx
    r8 = v5246;

    // 0x140eb9bee: mov rcx, r8
    rcx = v5377;

    // 0x140eb9bf5: mov r9, r8
    r9 = v5377;

    // 0x140eb9c20: mov r9, rdx
    r9 = v5246;

    // 0x140eb9c2a: mov rcx, r9
    rcx = v5444;

    // 0x140eb9c31: mov r11, r9
    r11 = v5444;

    // 0x140eb9c5f: mov r12, rdx
    r12 = v5246;

    // 0x140eb9c6d: mov rcx, r15
    rcx = v4926;

    // 0x140eb9c7f: mov r15, rdx
    r15 = v5246;

    // 0x140eb9cad: mov r14, rdx
    r14 = v5246;

    // 0x140eb9d3c: mov rcx, r14
    rcx = v5634;

    // 0x140eb9d60: or rax, qword ptr [rbp - 0x80]
    rax = v4445;

    // 0x140eb9d64: imul rax, qword ptr [rbp - 0x110]
    rax = v5223;

    // 0x140eb9d97: mov rdx, r11
    rdx = v5991;

    // 0x140eb9da1: mov rcx, rdx
    rcx = v6004;

    // 0x140eb9da8: mov rdi, rdx
    rdi = v6004;

    // 0x140eb9dc3: mov rsi, r11
    rsi = v5991;

    // 0x140eb9dcd: mov rcx, rsi
    rcx = v6055;

    // 0x140eb9dd4: mov rax, rsi
    rax = v6055;

    // 0x140eb9dff: mov r8, r11
    r8 = v5991;

    // 0x140eb9e09: mov rcx, r8
    rcx = v6122;

    // 0x140eb9e10: mov rdi, r8
    rdi = v6122;

    // 0x140eb9e2e: mov r8, r11
    r8 = v5991;

    // 0x140eb9e38: mov rcx, r8
    rcx = v6180;

    // 0x140eb9e3f: mov r10, r8
    r10 = v6180;

    // 0x140eb9e77: mov rcx, r11
    rcx = v5991;

    // 0x140eb9e83: mov rdx, r11
    rdx = v5991;

    // 0x140eb9f15: mov r13, r11
    r13 = v5991;

    // 0x140eb9f32: mov r14, qword ptr [rbp - 0x130]
    r14 = v5246;

    // 0x140eb9f5b: or r14, r15
    r14 = v6620;

    // 0x140eb9fa4: or r14, rcx
    r14 = v6732;

    // 0x140eb9fb1: mov rsi, r14
    rsi = v6748;

    // 0x140eb9fbb: mov rcx, rsi
    rcx = v6766;

    // 0x140eb9fc2: mov rdx, rsi
    rdx = v6766;

    // 0x140eb9fd6: mov r8, r14
    r8 = v6748;

    // 0x140eb9fe0: mov rcx, r8
    rcx = v6806;

    // 0x140eb9fe7: mov r9, r8
    r9 = v6806;

    // 0x140eba032: mov rsi, r14
    rsi = v6748;

    // 0x140eba03c: mov rcx, rsi
    rcx = v6925;

    // 0x140eba043: mov rdi, rsi
    rdi = v6925;

    // 0x140eba085: mov rsi, r14
    rsi = v6748;

    // 0x140eba08f: mov rcx, rsi
    rcx = v7031;

    // 0x140eba096: mov rdi, rsi
    rdi = v7031;

    // 0x140eba09d: shr rdi, cl
    rdi = v7046;

    // 0x140eba0d9: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5935;

    // 0x140eba0f1: mov r15, qword ptr [rbp - 0x80]
    r15 = v4445;

    // 0x140eba0f8: imul rax, qword ptr [rbp - 0x60]
    rax = v4510;

    // 0x140eba0fd: add rax, qword ptr [rbp - 0xc8]
    rax = t9;

    // 0x140eba104: mov r12, qword ptr [rbp - 0x38]
    r12 = v2852;

    // 0x140eba133: mov r10, rsi
    r10 = v7202;

    // 0x140eba196: mov r11, r9
    r11 = v7200;

    // 0x140eba1a3: mov r14, qword ptr [rbp - 0x68]
    r14 = v2807;

    // 0x140eba1aa: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2876;

    // 0x140eba1ae: mov rcx, rbx
    rcx = v7469;

    // 0x140eba1c1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140eba1c8: mov rcx, rdi
    rcx = v7491;

    // 0x140eba1cb: mov r9, qword ptr [rbp - 0x40]
    r9 = v3578;

    // 0x140eba1cf: sub rcx, r9
    rcx = t10;

    // 0x140eba1d2: add rcx, rax
    rcx = t11;

    // 0x140eba1e2: sub rcx, rax
    rcx = t12;

    // 0x140eba1ef: add rsi, rcx
    rsi = t13;

    // 0x140eba1f2: imul rdx, r15
    rdx = v7483;

    // 0x140eba1f6: add rsi, rdx
    rsi = t14;

    // 0x140eba1fd: add rax, r9
    rax = t15;

    // 0x140eba200: add rax, rsi
    rax = v7556;

    // 0x140eba210: mov rsi, rbx
    rsi = v7469;

    // 0x140eba223: imul rdx, r15
    rdx = v7593;

    // 0x140eba24e: add r10, rsi
    r10 = v7644;

    // 0x140eba262: mov rcx, r11
    rcx = v7456;

    // 0x140eba27f: add rsi, rdx
    rsi = v7712;

    // 0x140eba2b1: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4174;

    // 0x140eba2b8: or rcx, qword ptr [rbp - 0xb8]
    rcx = v4068;

    // 0x140eba2bf: or rcx, qword ptr [rbp - 0x170]
    rcx = v4346;

    // 0x140eba2da: or rcx, qword ptr [rbp - 0xd0]
    rcx = v3833;

    // 0x140eba2ef: setne al
    rax = t16;

    // 0x140eba2f2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4457;

    // 0x140eba2f6: add rcx, r9
    rcx = t17;

    // 0x140eba300: sub rcx, rdx
    rcx = t18;

    // 0x140eba30d: add rcx, rdx
    rcx = t19;

    // 0x140eba314: mov cl, byte ptr [rbp - 0x28]
    rcx = t20;

    // 0x140eba317: or cl, byte ptr [rbp - 0xc0]
    rcx = t20;

    // 0x140eba31d: or cl, al
    rcx = t20;

    // 0x140eba322: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3710;

    // 0x140eba329: mov rcx, r9
    rcx = v7887;

    // 0x140eba334: mov rdi, rsi
    rdi = v7822;

    // 0x140eba33b: mov rcx, r9
    rcx = v7887;

    // 0x140eba342: mov r11, rcx
    r11 = v7920;

    // 0x140eba34c: mov rdx, rsi
    rdx = v7822;

    // 0x140eba358: mov r14, rsi
    r14 = v7822;

    // 0x140eba3f2: mov rax, r14
    rax = v7959;

    // 0x140eba3f9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3710;

    // 0x140eba400: mov rsi, r10
    rsi = v8255;

    // 0x140eba41d: mov r15, rsi
    r15 = v8259;

    // 0x140eba432: or r9, rcx
    r9 = v8329;

    // 0x140eba446: or r9, rbx
    r9 = v8343;

    // 0x140eba453: mov rdi, r9
    rdi = v8359;

    // 0x140eba456: xor rdi, rsi
    rdi = v8366;

    // 0x140eba45d: mov rcx, rdi
    rcx = v8377;

    // 0x140eba464: mov rax, rdi
    rax = v8377;

    // 0x140eba47b: mov r13, r9
    r13 = v8359;

    // 0x140eba47e: xor r13, rdi
    r13 = v8413;

    // 0x140eba485: mov rcx, r13
    rcx = v8424;

    // 0x140eba48c: mov rbx, r13
    rbx = v8424;

    // 0x140eba4ae: mov rdi, r9
    rdi = v8359;

    // 0x140eba4b1: xor rdi, rsi
    rdi = v8475;

    // 0x140eba4b8: mov rcx, rdi
    rcx = v8486;

    // 0x140eba4bf: mov r13, rdi
    r13 = v8486;

    // 0x140eba4ed: or rax, rcx
    rax = v8517;

    // 0x140eba4fa: xor r9, rsi
    r9 = v8558;

    // 0x140eba501: mov rcx, r9
    rcx = v8567;

    // 0x140eba508: mov rdi, r9
    rdi = v8567;

    // 0x140eba529: or rcx, rax
    rcx = v8551;

    // 0x140eba536: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7652;

    // 0x140eba54e: mov r14, rcx
    r14 = v8634;

    // 0x140eba555: mov r13, rcx
    r13 = v8634;

    // 0x140eba56e: mov rsi, r10
    rsi = v8255;

    // 0x140eba596: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7920;

    // 0x140eba60b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8634;

    // 0x140eba613: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8259;

    // 0x140eba62c: or r13, rcx
    r13 = v9056;

    // 0x140eba640: or r13, rdi
    r13 = v9079;

    // 0x140eba64d: mov rdi, r13
    rdi = v9086;

    // 0x140eba650: xor rdi, rax
    rdi = v9093;

    // 0x140eba657: mov rcx, rdi
    rcx = v9104;

    // 0x140eba65e: mov rsi, rdi
    rsi = v9104;

    // 0x140eba675: mov r10, r13
    r10 = v9086;

    // 0x140eba678: xor r10, r8
    r10 = v9140;

    // 0x140eba67f: mov rcx, r10
    rcx = v9151;

    // 0x140eba686: mov rdi, r10
    rdi = v9151;

    // 0x140eba6a8: mov r8, r13
    r8 = v9086;

    // 0x140eba6ab: xor r8, rax
    r8 = v9202;

    // 0x140eba6b2: mov rcx, r8
    rcx = v9213;

    // 0x140eba6b9: mov r10, r8
    r10 = v9213;

    // 0x140eba6e7: or rax, rcx
    rax = v9244;

    // 0x140eba6f4: xor r13, rdi
    r13 = v9285;

    // 0x140eba6fb: mov rcx, r13
    rcx = v9294;

    // 0x140eba702: mov r8, r13
    r8 = v9294;

    // 0x140eba723: or rcx, rax
    rcx = v9278;

    // 0x140eba787: mov rdi, rax
    rdi = v9505;

    // 0x140eba791: mov rcx, rdi
    rcx = v9518;

    // 0x140eba798: mov rdx, rdi
    rdx = v9518;

    // 0x140eba79f: shr rdx, cl
    rdx = v9533;

    // 0x140eba7ac: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7720;

    // 0x140eba7b3: mov r9, qword ptr [rbp - 0x160]
    r9 = v7758;

    // 0x140eba7cf: mov rdi, rax
    rdi = v9505;

    // 0x140eba7d9: mov rcx, rdi
    rcx = v9586;

    // 0x140eba7e0: mov r8, rdi
    r8 = v9586;

    // 0x140eba80b: mov r8, rax
    r8 = v9505;

    // 0x140eba815: mov rcx, r8
    rcx = v9653;

    // 0x140eba81c: mov r9, r8
    r9 = v9653;

    // 0x140eba857: mov rcx, rax
    rcx = v9734;

    // 0x140eba85e: mov r8, rax
    r8 = v9734;

    // 0x140eba88b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4468;

    // 0x140eba892: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7795;

    // 0x140eba899: sub rdx, rsi
    rdx = t21;

    // 0x140eba8a6: add rax, rdx
    rax = t22;

    // 0x140eba8a9: add rax, rcx
    rax = v9825;

    // 0x140eba8c9: sub rcx, rax
    rcx = v9867;

    // 0x140eba8d9: mov rcx, rsi
    rcx = v9813;

    // 0x140eba8dc: add rcx, qword ptr [rbp - 0xe8]
    rcx = t23;

    // 0x140eba8e3: add rcx, rax
    rcx = v9895;

    // 0x140eba8f0: add r9, rcx
    r9 = t24;

    // 0x140eba8f3: imul rdx, qword ptr [rbp - 0x70]
    rdx = v9885;

    // 0x140eba8f8: add r9, rdx
    r9 = t25;

    // 0x140eba97a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5003;

    // 0x140ebaa4f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7822;

    // 0x140ebaa53: mov r8, rsi
    r8 = v10487;

    // 0x140ebaa56: xor r8, rdi
    r8 = v10485;

    // 0x140ebaa5d: mov rcx, r8
    rcx = v10498;

    // 0x140ebaa64: mov rdx, r8
    rdx = v10498;

    // 0x140ebaa78: mov r11, rsi
    r11 = v10487;

    // 0x140ebaa7b: mov rbx, rsi
    rbx = v10487;

    // 0x140ebaa7e: xor r11, r10
    r11 = v10527;

    // 0x140ebaa85: mov rcx, r11
    rcx = v10540;

    // 0x140ebaa8c: mov rsi, r11
    rsi = v10540;

    // 0x140ebaaae: mov r10, rbx
    r10 = v10531;

    // 0x140ebaab1: xor r10, r8
    r10 = v10591;

    // 0x140ebaab8: mov rcx, r10
    rcx = v10602;

    // 0x140ebaabf: mov rdi, r10
    rdi = v10602;

    // 0x140ebaadd: mov r10, rbx
    r10 = v10531;

    // 0x140ebaae0: mov r14, rbx
    r14 = v10531;

    // 0x140ebaae3: xor r10, r8
    r10 = v10649;

    // 0x140ebaaea: mov rcx, r10
    rcx = v10662;

    // 0x140ebaaf1: mov r11, r10
    r11 = v10662;

    // 0x140ebab45: mov r10, r14
    r10 = v10653;

    // 0x140ebab48: xor r10, r8
    r10 = v10771;

    // 0x140ebab4f: mov rcx, r10
    rcx = v10782;

    // 0x140ebab56: mov r11, r10
    r11 = v10782;

    // 0x140ebab7c: mov rsi, rdx
    rsi = v10846;

    // 0x140ebab89: mov r10, qword ptr [rbp - 0x138]
    r10 = v3764;

    // 0x140ebab90: xor r10, r8
    r10 = v10850;

    // 0x140ebab97: mov rcx, r10
    rcx = v10861;

    // 0x140ebab9e: mov rdx, r10
    rdx = v10861;

    // 0x140ebabaa: mov r11, rsi
    r11 = v10890;

    // 0x140ebabbe: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3710;

    // 0x140ebabc5: xor r10, r8
    r10 = v10910;

    // 0x140ebabcc: mov rcx, r10
    rcx = v10921;

    // 0x140ebabd3: mov rbx, r10
    rbx = v10921;

    // 0x140ebabf2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2807;

    // 0x140ebac12: mov r13, r11
    r13 = v10897;

    // 0x140ebac19: mov r8, rbx
    r8 = v10998;

    // 0x140ebac1c: sub r8, rdi
    r8 = v11034;

    // 0x140ebac29: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7202;

    // 0x140ebac30: mov rbx, r12
    rbx = v11046;

    // 0x140ebac3a: mov rcx, rbx
    rcx = v11057;

    // 0x140ebac41: mov rdx, rbx
    rdx = v11057;

    // 0x140ebac69: mov r10, r12
    r10 = v11046;

    // 0x140ebac73: mov rcx, r10
    rcx = v11118;

    // 0x140ebac7a: mov rbx, r10
    rbx = v11118;

    // 0x140ebac8d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2852;

    // 0x140ebacbc: mov r14, r12
    r14 = v11046;

    // 0x140ebacc6: mov rcx, r14
    rcx = v11215;

    // 0x140ebaccd: mov r15, r14
    r15 = v11215;

    // 0x140ebad06: mov r14, r12
    r14 = v11046;

    // 0x140ebad10: mov rcx, r14
    rcx = v11295;

    // 0x140ebad17: mov r15, r14
    r15 = v11295;

    // 0x140ebad30: mov r9, rsi
    r9 = v11160;

    // 0x140ebad58: mov r10, rsi
    r10 = v11375;

    // 0x140ebad65: mov rsi, r12
    rsi = v11046;

    // 0x140ebad6f: mov rcx, rsi
    rcx = v11395;

    // 0x140ebad76: mov r14, rsi
    r14 = v11395;

    // 0x140ebad91: add r11, rdi
    r11 = v11017;

    // 0x140ebad94: mov rcx, r14
    rcx = v11435;

    // 0x140ebad97: sub rcx, r11
    rcx = v11461;

    // 0x140ebadab: mov r15, r10
    r15 = v11382;

    // 0x140ebadb2: add rdi, r11
    rdi = v11453;

    // 0x140ebadb5: mov rax, qword ptr [rbp - 0x10]
    rax = v9841;

    // 0x140ebadbf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7111;

    // 0x140ebadcb: mov r11, rcx
    r11 = v11526;

    // 0x140ebadd8: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6748;

    // 0x140ebade6: mov rcx, r8
    rcx = v11546;

    // 0x140ebaded: mov r12, r8
    r12 = v11546;

    // 0x140ebae16: sub r10, rdi
    r10 = v11604;

    // 0x140ebae19: mov rbx, r10
    rbx = v11606;

    // 0x140ebae20: mov rsi, r12
    rsi = v11586;

    // 0x140ebae23: sub rsi, rdi
    rsi = v11620;

    // 0x140ebae26: sub rsi, rbx
    rsi = v11622;

    // 0x140ebae40: mov r8, qword ptr [rbp - 0x198]
    r8 = v2972;

    // 0x140ebae47: xor r8, rsi
    r8 = v11648;

    // 0x140ebae4e: mov rcx, r8
    rcx = v11659;

    // 0x140ebae55: mov r12, r8
    r12 = v11659;

    // 0x140ebae75: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7424;

    // 0x140ebae86: sub r10, rbx
    r10 = v11606;

    // 0x140ebae89: sub r10, r14
    r10 = v11752;

    // 0x140ebae90: mov rcx, r12
    rcx = v11699;

    // 0x140ebae93: sub rcx, rdi
    rcx = v11772;

    // 0x140ebae96: sub rcx, rbx
    rcx = v11774;

    // 0x140ebae99: sub rcx, r14
    rcx = v11782;

    // 0x140ebae9c: sub rcx, r10
    rcx = v11790;

    // 0x140ebaeac: add rdi, qword ptr [rbp - 0x150]
    rdi = v3461;

    // 0x140ebaeb3: add rdi, rbx
    rdi = v11816;

    // 0x140ebaeb6: add rdi, r14
    rdi = v11824;

    // 0x140ebaeb9: add rdi, r10
    rdi = v11832;

    // 0x140ebaec9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3311;

    // 0x140ebaed4: mov rbx, rcx
    rbx = v11860;

    // 0x140ebaedb: add r8, rsi
    r8 = v11850;

    // 0x140ebaef4: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3474;

    // 0x140ebaefb: mov r8, qword ptr [rbp - 0x18]
    r8 = v8634;

    // 0x140ebaeff: sub rdi, r8
    rdi = v11909;

    // 0x140ebaf02: mov rsi, r13
    rsi = v11021;

    // 0x140ebaf05: mov r13, qword ptr [rbp - 0x28]
    r13 = v11162;

    // 0x140ebaf09: or rsi, r13
    rsi = v11923;

    // 0x140ebaf10: sub rcx, r8
    rcx = v11905;

    // 0x140ebaf13: sub rcx, rsi
    rcx = v11936;

    // 0x140ebaf16: sub rdi, rsi
    rdi = v11913;

    // 0x140ebaf19: add rsi, r8
    rsi = v11911;

    // 0x140ebaf20: add rsi, rcx
    rsi = v11968;

    // 0x140ebaf23: sub rdi, rcx
    rdi = v11952;

    // 0x140ebaf26: mov r10, r11
    r10 = v11533;

    // 0x140ebaf29: or r10, rax
    r10 = v11515;

    // 0x140ebaf30: or r10, rbx
    r10 = v11871;

    // 0x140ebaf37: add r10, rsi
    r10 = v11972;

    // 0x140ebaf79: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6888;

    // 0x140ebafb6: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3500;

    // 0x140ebafbd: mov rsi, r8
    rsi = v12184;

    // 0x140ebafc4: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3487;

    // 0x140ebafcb: mov rax, r9
    rax = v12192;

    // 0x140ebafd1: mov rcx, rdx
    rcx = v12197;

    // 0x140ebafd4: add rcx, rsi
    rcx = v12188;

    // 0x140ebaff6: add rdx, rsi
    rdx = v12219;

    // 0x140ebaff9: add rdx, rcx
    rdx = v12213;

    // 0x140ebaffc: add rax, r9
    rax = v12192;

    // 0x140ebb002: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v3034;

    // 0x140ebb009: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11884;

    // 0x140ebb027: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3513;

    // 0x140ebb02e: imul rax, rcx
    rax = t26;

    // 0x140ebb032: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7822;

    // 0x140ebb036: sub rcx, rsi
    rcx = v12310;

    // 0x140ebb03e: sub rax, rsi
    rax = v12312;

    // 0x140ebb041: sub rax, rcx
    rax = v12330;

    // 0x140ebb044: mov rdx, rax
    rdx = v12338;

    // 0x140ebb047: mov r8, qword ptr [rbp - 0x28]
    r8 = v11162;

    // 0x140ebb04f: add rcx, rdx
    rcx = v12350;

    // 0x140ebb052: sub rax, rdx
    rax = v12338;

    // 0x140ebb055: add rsi, rcx
    rsi = v12354;

    // 0x140ebb05b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11990;

    // 0x140ebb05f: or rdi, qword ptr [rbp - 0x48]
    rdi = v11382;

    // 0x140ebb06b: add rsi, rcx
    rsi = v12395;

    // 0x140ebb06e: sub rax, rcx
    rax = v12362;

    // 0x140ebb071: mov r10, qword ptr [rbp - 0x70]
    r10 = v11860;

    // 0x140ebb079: add rax, rsi
    rax = v12410;

    // 0x140ebb08c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6888;

    // 0x140ebb0b3: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3526;

    // 0x140ebb0ba: imul rax, rcx
    rax = t27;

    // 0x140ebb0c2: add rax, rcx
    rax = v12515;

    // 0x140ebb0db: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3539;

    // 0x140ebb0e2: sub rax, rdx
    rax = t28;

    // 0x140ebb0ef: add rcx, rax
    rcx = t29;

    // 0x140ebb0f2: mov rbx, rdx
    rbx = v12550;

    // 0x140ebb0f5: mov r15, rdx
    r15 = v12550;

    // 0x140ebb0f8: neg rbx
    rbx = t30;

    // 0x140ebb0fb: mov rax, r8
    rax = v12348;

    // 0x140ebb102: mov rdx, rbx
    rdx = v12574;

    // 0x140ebb105: sub rdx, rax
    rdx = v12588;

    // 0x140ebb108: add rdx, qword ptr [rbp - 0x18]
    rdx = v12590;

    // 0x140ebb10c: sub rcx, rax
    rcx = v12562;

    // 0x140ebb10f: add rax, r15
    rax = v12572;

    // 0x140ebb116: add rax, rdx
    rax = v12614;

    // 0x140ebb119: sub rcx, rdx
    rcx = v12606;

    // 0x140ebb120: add rcx, rax
    rcx = v12626;

    // 0x140ebb12a: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3565;

    // 0x140ebb131: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3764;

    // 0x140ebb138: sub rax, rcx
    rax = v12665;

    // 0x140ebb13e: imul rsi, rax
    rsi = v12669;

    // 0x140ebb142: add rsi, rcx
    rsi = v12684;

    // 0x140ebb14c: mov rax, qword ptr [rbp - 0x20]
    rax = v10897;

    // 0x140ebb150: mov rcx, qword ptr [rbp - 0x200]
    rcx = v2794;

    // 0x140ebb177: mov rax, rcx
    rax = v12709;

    // 0x140ebb17a: add rdi, rcx
    rdi = v12709;

    // 0x140ebb18b: add rdx, r15
    rdx = v12723;

    // 0x140ebb18e: mov r9, rdx
    r9 = v12743;

    // 0x140ebb1a3: sub r15, r9
    r15 = v12723;

    // 0x140ebb1a6: mov r8, r15
    r8 = v12763;

    // 0x140ebb1a9: sub r8, rax
    r8 = v12771;

    // 0x140ebb1ac: add rcx, r15
    rcx = v12763;

    // 0x140ebb1be: mov r10, qword ptr [rbp - 0x68]
    r10 = v2807;

    // 0x140ebb1c5: add rax, r8
    rax = v12797;

    // 0x140ebb1c8: sub rax, rcx
    rax = v12804;

    // 0x140ebb1e5: add rax, r8
    rax = v12832;

    // 0x140ebb1e8: add r9, rcx
    r9 = v12789;

    // 0x140ebb1eb: sub r15, rcx
    r15 = v12763;

    // 0x140ebb1ee: sub rax, rcx
    rax = v12839;

    // 0x140ebb1f9: sub r15, rsi
    r15 = v12855;

    // 0x140ebb201: sub rax, rsi
    rax = v12863;

    // 0x140ebb204: sub rax, r15
    rax = v12887;

    // 0x140ebb214: add rdi, r9
    rdi = v12847;

    // 0x140ebb217: sub rdx, r9
    rdx = v12743;

    // 0x140ebb21a: add rdi, rsi
    rdi = v12871;

    // 0x140ebb21d: sub rdx, rsi
    rdx = v12921;

    // 0x140ebb220: add rdi, r15
    rdi = v12883;

    // 0x140ebb223: sub rdx, r15
    rdx = v12937;

    // 0x140ebb22b: add rdi, rcx
    rdi = v12961;

    // 0x140ebb22e: sub rdx, rcx
    rdx = v12953;

    // 0x140ebb231: mov r10, qword ptr [rbp - 0x70]
    r10 = v11860;

    // 0x140ebb239: add rdx, rdi
    rdx = v12965;

    // 0x140ebb24d: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3591;

    // 0x140ebb25c: add rax, rcx
    rax = v13008;

    // 0x140ebb274: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3710;

    // 0x140ebb27f: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3604;

    // 0x140ebb286: sub rcx, rsi
    rcx = v13043;

    // 0x140ebb28e: sub rdi, rsi
    rdi = v13041;

    // 0x140ebb299: sub rdi, rcx
    rdi = v13061;

    // 0x140ebb29c: sub rsi, rcx
    rsi = v13071;

    // 0x140ebb29f: mov r9, qword ptr [rbp - 0x38]
    r9 = v12388;

    // 0x140ebb2a7: add rdx, rdi
    rdx = v13093;

    // 0x140ebb2aa: sub rsi, rdi
    rsi = v13083;

    // 0x140ebb2b1: add rsi, rdx
    rsi = v13097;

    // 0x140ebb2c5: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3617;

    // 0x140ebb2cc: imul rax, rcx
    rax = t31;

    // 0x140ebb2d4: add rax, rcx
    rax = v13138;

    // 0x140ebb2e8: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3630;

    // 0x140ebb2ef: imul rax, rcx
    rax = t32;

    // 0x140ebb2f7: add rax, rcx
    rax = v13169;

    // 0x140ebb301: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3643;

    // 0x140ebb308: mov rax, r8
    rax = v13198;

    // 0x140ebb30e: mov rcx, rdx
    rcx = v13203;

    // 0x140ebb311: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v3656;

    // 0x140ebb318: mov rdx, rdi
    rdx = v13209;

    // 0x140ebb31f: add rcx, rdx
    rcx = v13213;

    // 0x140ebb341: add rdx, rsi
    rdx = v13233;

    // 0x140ebb344: add rdx, rcx
    rdx = v13227;

    // 0x140ebb347: add rax, r8
    rax = v13198;

    // 0x140ebb365: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3669;

    // 0x140ebb36c: imul rax, rcx
    rax = t33;

    // 0x140ebb370: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3539;

    // 0x140ebb377: sub rcx, rdi
    rcx = t34;

    // 0x140ebb37a: mov r15, qword ptr [rbp - 0x20]
    r15 = v10897;

    // 0x140ebb382: sub rbx, r15
    rbx = v12574;

    // 0x140ebb385: add rax, rbx
    rax = t35;

    // 0x140ebb388: mov r14, qword ptr [rbp - 0x28]
    r14 = v11162;

    // 0x140ebb38c: mov rdx, r14
    rdx = v13336;

    // 0x140ebb393: sub rbx, rdx
    rbx = v13320;

    // 0x140ebb396: add rbx, qword ptr [rbp - 0x110]
    rbx = t36;

    // 0x140ebb3a1: sub rcx, r15
    rcx = v13306;

    // 0x140ebb3a4: sub rcx, rdx
    rcx = v13364;

    // 0x140ebb3a7: sub rax, rdx
    rax = v13328;

    // 0x140ebb3aa: sub rax, rbx
    rax = v13380;

    // 0x140ebb3ad: add r15, rdi
    r15 = v13304;

    // 0x140ebb3b0: add r15, rdx
    r15 = v13396;

    // 0x140ebb3b3: sub rcx, rbx
    rcx = v13372;

    // 0x140ebb3b6: add r15, rbx
    r15 = v13404;

    // 0x140ebb3b9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11734;

    // 0x140ebb3c1: sub rax, rcx
    rax = v13388;

    // 0x140ebb3c4: add r15, rcx
    r15 = v13420;

    // 0x140ebb3cb: add r15, rax
    r15 = v13442;

    // 0x140ebb3ce: mov r8, qword ptr [rbp - 0x210]
    r8 = v3695;

    // 0x140ebb3d5: mov rsi, r8
    rsi = v13462;

    // 0x140ebb3dc: mov r9, qword ptr [rbp - 0x218]
    r9 = v3682;

    // 0x140ebb3e3: mov rax, r9
    rax = v13470;

    // 0x140ebb3e9: mov rcx, rax
    rcx = v13474;

    // 0x140ebb3ec: mov rdi, rdx
    rdi = v13475;

    // 0x140ebb3ef: add rdi, rsi
    rdi = v13466;

    // 0x140ebb411: add rdx, rsi
    rdx = v13504;

    // 0x140ebb414: add rdx, rdi
    rdx = v13493;

    // 0x140ebb417: add rax, r9
    rax = v13470;

    // 0x140ebb432: mov rax, qword ptr [rbp - 0x40]
    rax = v10727;

    // 0x140ebb436: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10998;

    // 0x140ebb451: add rcx, rax
    rcx = v13573;

    // 0x140ebb454: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11435;

    // 0x140ebb46b: mov r8, qword ptr [rbp - 0x48]
    r8 = v11382;

    // 0x140ebb473: add rax, rcx
    rax = v13599;

    // 0x140ebb480: mov rdx, rdi
    rdx = v13641;

    // 0x140ebb48e: lea rcx, [rax + rdx]
    rcx = v13633;

    // 0x140ebb492: mov r9, qword ptr [rbp - 0x100]
    r9 = v11586;

    // 0x140ebb4b1: sub rcx, rsi
    rcx = v13683;

    // 0x140ebb4be: sub r12, rdx
    r12 = v13711;

    // 0x140ebb4c1: sub r12, rsi
    r12 = v13719;

    // 0x140ebb4c4: sub r12, rcx
    r12 = v13727;

    // 0x140ebb4db: add rax, rdx
    rax = v13753;

    // 0x140ebb4de: add rax, rsi
    rax = v13761;

    // 0x140ebb4e5: add rax, rcx
    rax = v13769;

    // 0x140ebb4f5: add rcx, rdi
    rcx = v13791;

    // 0x140ebb509: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10897;

    // 0x140ebb529: lea rsi, [rcx + rdx]
    rsi = v13832;

    // 0x140ebb531: sub rcx, rsi
    rcx = v13828;

    // 0x140ebb53e: add rdi, rcx
    rdi = v13848;

    // 0x140ebb545: sub rcx, rdi
    rcx = v13840;

    // 0x140ebb552: add r8, rcx
    r8 = v13870;

    // 0x140ebb55a: sub rcx, r8
    rcx = v13862;

    // 0x140ebb55d: add rcx, rdx
    rcx = v13832;

    // 0x140ebb564: add rax, qword ptr [rbp - 0x148]
    rax = v3552;

    // 0x140ebb56b: add rax, rsi
    rax = v13904;

    // 0x140ebb56e: add rax, rdi
    rax = v13912;

    // 0x140ebb571: add rax, r8
    rax = v13920;

    // 0x140ebb574: add rax, rcx
    rax = v13928;

    // 0x140ebb588: mov r12, r13
    r12 = v12260;

    // 0x140ebb592: pop rbp
    rbp = v2057;

    // 0x1403930af: mov rsp, r12
    rsp = v13962;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12019;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12432;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12525;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12646;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12688;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12987;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13018;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13117;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13148;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13179;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13454;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v14022;

    // 0x14038d0c9: pop rax
    rax = v14290;

    // 0x14038d18b: pop rbx
    rbx = v14040;

    // 0x14038d18c: pop rax
    rax = v14337;

    // 0x14149ad32: mov rax, qword ptr [r12]
    rax = v14686;

    // 0x141771f36: mov rbp, rsp
    rbp = v14779;

    // 0x141771f40: mov rax, qword ptr [r12]
    rax = v14719;

    // 0x141771f4b: mov rax, qword ptr [r12 + 8]
    rax = v13990;

    // 0x141771f54: mov rax, qword ptr [r12 + 0x48]
    rax = v14000;

    // 0x141771f60: mov rax, qword ptr [r12 + 0x50]
    rax = v14002;

    // 0x141771f6c: mov rax, qword ptr [r12 + 0x88]
    rax = v14010;

    // 0x141771f78: mov r15, qword ptr [r12 + 0xa8]
    r15 = v14324;

    // 0x141771f80: mov r9, qword ptr [r12 + 0x198]
    r9 = v14740;

    // 0x141771fb2: mov rcx, r10
    rcx = v14900;

    // 0x141771fc5: imul rdx, rdi
    rdx = v14920;

    // 0x141771fc9: mov r8, rdi
    r8 = v14896;

    // 0x141771ff3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v14399;

    // 0x141772020: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v14415;

    // 0x14177202f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v14024;

    // 0x14177203e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v14032;

    // 0x14177204d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v14412;

    // 0x14177205c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v14042;

    // 0x14177206b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14046;

    // 0x141772095: mov rcx, r10
    rcx = v14900;

    // 0x1417720a8: imul rdx, rdi
    rdx = v15131;

    // 0x1417720ce: mov rcx, r10
    rcx = v14900;

    // 0x1417720e1: imul rdx, rdi
    rdx = v15184;

    // 0x1417720f5: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x14177210d: mov rcx, r10
    rcx = v14900;

    // 0x141772120: imul rdx, rdi
    rdx = v15248;

    // 0x141772134: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x14177214c: mov rcx, r10
    rcx = v14900;

    // 0x14177215f: imul rdx, rdi
    rdx = v15312;

    // 0x141772173: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x14177218b: mov rcx, r10
    rcx = v14900;

    // 0x14177219e: imul rdx, rdi
    rdx = v15376;

    // 0x1417721b2: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x1417721ca: mov rcx, r10
    rcx = v14900;

    // 0x1417721dd: imul rdx, rdi
    rdx = v15440;

    // 0x1417721f1: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x141772209: mov rcx, r10
    rcx = v14900;

    // 0x14177221c: imul rdx, rdi
    rdx = v15504;

    // 0x141772230: mov rax, qword ptr [rcx + rax]
    rax = v14961;

    // 0x141772248: mov rax, r10
    rax = v14900;

    // 0x14177225b: mov rdi, rdx
    rdi = v15568;

    // 0x14177225e: imul rdi, r8
    rdi = v15576;

    // 0x141772262: mov rsi, r8
    rsi = v14932;

    // 0x14177228f: mov r11, rax
    r11 = v15626;

    // 0x1417722a3: mov rax, r9
    rax = v14868;

    // 0x1417722de: sub rdx, r9
    rdx = v15712;

    // 0x1417722e1: add rcx, r9
    rcx = v15728;

    // 0x1417722e8: add rcx, rdx
    rcx = v15744;

    // 0x1417722f5: mov r12, qword ptr [rdx + rcx]
    r12 = v14961;

    // 0x14177230e: mov rcx, r10
    rcx = v14900;

    // 0x141772338: mov rcx, r8
    rcx = v15830;

    // 0x141772355: mov rdx, r12
    rdx = v15766;

    // 0x14177235f: mov rcx, rdx
    rcx = v15869;

    // 0x141772366: mov rbx, rdx
    rbx = v15869;

    // 0x14177237d: mov rdx, r12
    rdx = v15766;

    // 0x141772387: mov rcx, rdx
    rcx = v15916;

    // 0x14177238e: mov r13, rdx
    r13 = v15916;

    // 0x1417723b0: mov rdx, r12
    rdx = v15766;

    // 0x1417723ba: mov rcx, rdx
    rcx = v15978;

    // 0x1417723c1: mov r14, rdx
    r14 = v15978;

    // 0x1417723ef: mov rbx, rdi
    rbx = v15811;

    // 0x1417723f2: imul rbx, rsi
    rbx = v16043;

    // 0x14177240c: mov rdx, r12
    rdx = v15766;

    // 0x141772416: mov rcx, rdx
    rcx = v16083;

    // 0x14177241d: mov r14, rdx
    r14 = v16083;

    // 0x141772446: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15781;

    // 0x141772463: mov r9, rsi
    r9 = v16184;

    // 0x14177246a: add rax, r11
    rax = v16176;

    // 0x14177247b: sub rdi, rax
    rdi = v16216;

    // 0x14177247e: add rdx, rax
    rdx = v16232;

    // 0x141772481: mov rcx, qword ptr [rbp - 0x68]
    rcx = v15699;

    // 0x141772489: add rdx, rdi
    rdx = v16252;

    // 0x14177249a: mov r11, qword ptr [rbp - 0x50]
    r11 = v15650;

    // 0x1417724bd: sub rax, r8
    rax = v16314;

    // 0x1417724c3: imul rax, rcx
    rax = v16335;

    // 0x1417724ca: add rsi, r8
    rsi = v16349;

    // 0x141772503: mov r8, r12
    r8 = v15766;

    // 0x14177250d: mov rcx, r8
    rcx = v16433;

    // 0x141772514: mov rdi, r8
    rdi = v16433;

    // 0x141772528: mov r9, r12
    r9 = v15766;

    // 0x141772532: mov rcx, r9
    rcx = v16473;

    // 0x141772539: mov rsi, r9
    rsi = v16473;

    // 0x14177256b: mov rdi, r12
    rdi = v15766;

    // 0x141772575: mov rcx, rdi
    rcx = v16552;

    // 0x14177257c: mov r8, rdi
    r8 = v16552;

    // 0x1417725a7: mov r8, r12
    r8 = v15766;

    // 0x1417725b5: mov rcx, r8
    rcx = v16630;

    // 0x1417725bc: mov r9, r8
    r9 = v16630;

    // 0x1417725f7: mov rcx, r12
    rcx = v16711;

    // 0x1417725fe: mov r9, r12
    r9 = v16711;

    // 0x141772630: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14814;

    // 0x141772634: mov rsi, rbx
    rsi = v16779;

    // 0x141772637: xor rsi, rdx
    rsi = v16777;

    // 0x14177263e: mov rcx, rsi
    rcx = v16790;

    // 0x141772645: mov r8, rsi
    r8 = v16790;

    // 0x141772667: mov rdx, rbx
    rdx = v16779;

    // 0x14177266a: xor rdx, rax
    rdx = v16841;

    // 0x141772671: mov rcx, rdx
    rcx = v16852;

    // 0x141772678: mov rsi, rdx
    rsi = v16852;

    // 0x141772689: mov r12, r11
    r12 = v16287;

    // 0x14177268f: mov r11, qword ptr [rbp - 0x90]
    r11 = v14932;

    // 0x1417726a7: sub rax, r14
    rax = v16916;

    // 0x1417726b1: imul rax, rcx
    rax = v16918;

    // 0x1417726d7: mov rdi, rbx
    rdi = v16779;

    // 0x1417726da: xor rdi, rdx
    rdi = v16964;

    // 0x1417726e1: mov rcx, rdi
    rcx = v16975;

    // 0x1417726e8: mov r8, rdi
    r8 = v16975;

    // 0x14177271b: mov rdi, rbx
    rdi = v16779;

    // 0x14177271e: xor rdi, rdx
    rdi = v17038;

    // 0x141772725: mov rcx, rdi
    rcx = v17049;

    // 0x14177272c: mov r8, rdi
    r8 = v17049;

    // 0x14177275f: xor rbx, rdx
    rbx = v17112;

    // 0x141772766: mov rcx, rbx
    rcx = v17121;

    // 0x14177276d: mov r8, rbx
    r8 = v17121;

    // 0x141772788: add rax, r14
    rax = v16937;

    // 0x14177278b: mov rcx, r8
    rcx = v17161;

    // 0x1417727ab: mov r10, rcx
    r10 = v17223;

    // 0x1417727bf: mov r8, qword ptr [rbp - 0x98]
    r8 = v15019;

    // 0x1417727c6: mov rdi, r8
    rdi = v17245;

    // 0x1417727c9: xor rdi, rdx
    rdi = v17243;

    // 0x1417727d0: mov rcx, rdi
    rcx = v17256;

    // 0x1417727d7: mov rsi, rdi
    rsi = v17256;

    // 0x1417727e5: add rbx, rax
    rbx = v17179;

    // 0x1417727f9: mov rdi, r8
    rdi = v17245;

    // 0x1417727fc: xor rdi, rdx
    rdi = v17308;

    // 0x141772803: mov rcx, rdi
    rcx = v17319;

    // 0x14177280a: mov rax, rdi
    rax = v17319;

    // 0x14177281b: mov r15, qword ptr [rbp - 0x58]
    r15 = v15626;

    // 0x141772832: mov r11, rbx
    r11 = v17289;

    // 0x141772840: mov r9, rdx
    r9 = v17395;

    // 0x141772863: mov rsi, r8
    rsi = v17245;

    // 0x141772866: xor rsi, rdx
    rsi = v17424;

    // 0x14177286d: mov rcx, rsi
    rcx = v17435;

    // 0x141772874: mov rdi, rsi
    rdi = v17435;

    // 0x1417728a7: mov rsi, r8
    rsi = v17245;

    // 0x1417728aa: xor rsi, rdx
    rsi = v17498;

    // 0x1417728b1: mov rcx, rsi
    rcx = v17509;

    // 0x1417728b8: mov rdi, rsi
    rdi = v17509;

    // 0x1417728f0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15766;

    // 0x1417728fb: mov rcx, rsi
    rcx = v17599;

    // 0x141772902: mov rdi, rsi
    rdi = v17599;

    // 0x141772923: mov rdx, rdi
    rdx = v17648;

    // 0x14177292d: mov rdi, r9
    rdi = v17399;

    // 0x141772934: sub rdx, r9
    rdx = v17679;

    // 0x141772941: mov r10, qword ptr [rbp - 0xa8]
    r10 = v15071;

    // 0x141772948: mov r8, r10
    r8 = v17710;

    // 0x14177294b: xor r8, rsi
    r8 = t37;

    // 0x14177294e: imul r8, rsi
    r8 = t38;

    // 0x141772952: mov rcx, r8
    rcx = v17721;

    // 0x141772955: shr rcx, 0x3c
    rcx = t39;

    // 0x141772959: mov rax, r8
    rax = v17721;

    // 0x14177295c: shr rax, 0x20
    rax = t40;

    // 0x141772960: shr rax, cl
    rax = t41;

    // 0x141772970: xor rax, r8
    rax = t42;

    // 0x141772973: imul rax, rsi
    rax = t43;

    // 0x141772981: mov rsi, r10
    rsi = v17710;

    // 0x141772984: mov r14, r10
    r14 = v17710;

    // 0x141772987: xor rsi, rdx
    rsi = t44;

    // 0x14177298a: imul rsi, rdx
    rsi = t45;

    // 0x14177298e: mov rcx, rsi
    rcx = v17784;

    // 0x141772991: shr rcx, 0x3c
    rcx = t46;

    // 0x141772995: mov r8, rsi
    r8 = v17784;

    // 0x141772998: shr r8, 0x20
    r8 = t47;

    // 0x14177299c: shr r8, cl
    r8 = t48;

    // 0x14177299f: xor r8, rsi
    r8 = t49;

    // 0x1417729a2: imul r8, rdx
    r8 = t50;

    // 0x1417729b7: mov r10, qword ptr [rbp - 0x68]
    r10 = v15699;

    // 0x1417729c2: add rdx, r11
    rdx = v17380;

    // 0x1417729dd: xor r8, rax
    r8 = t51;

    // 0x1417729ed: sete r11b
    r11 = t52;

    // 0x1417729ff: mov rbx, r14
    rbx = v17775;

    // 0x141772a02: mov rdi, r14
    rdi = v17775;

    // 0x141772a05: xor rbx, r8
    rbx = t53;

    // 0x141772a08: imul rbx, r8
    rbx = t54;

    // 0x141772a0c: mov rcx, rbx
    rcx = v17930;

    // 0x141772a0f: shr rcx, 0x3c
    rcx = t55;

    // 0x141772a13: mov r15, rbx
    r15 = v17930;

    // 0x141772a16: shr r15, 0x20
    r15 = t56;

    // 0x141772a1a: shr r15, cl
    r15 = t57;

    // 0x141772a1d: xor r15, rbx
    r15 = t58;

    // 0x141772a20: imul r15, r8
    r15 = t59;

    // 0x141772a24: xor r15, rax
    r15 = t60;

    // 0x141772a40: mov r8, qword ptr [rbp - 0x10]
    r8 = v16266;

    // 0x141772a44: mov rcx, qword ptr [rcx + r8]
    rcx = v14961;

    // 0x141772a4c: sete bl
    rbx = t61;

    // 0x141772a59: mov r13, r14
    r13 = v17775;

    // 0x141772a5c: xor r13, r8
    r13 = t62;

    // 0x141772a5f: imul r13, r8
    r13 = t63;

    // 0x141772a63: mov rcx, r13
    rcx = v18024;

    // 0x141772a66: shr rcx, 0x3c
    rcx = t64;

    // 0x141772a6a: mov r15, r13
    r15 = v18024;

    // 0x141772a6d: shr r15, 0x20
    r15 = t65;

    // 0x141772a71: shr r15, cl
    r15 = t66;

    // 0x141772a7e: mov r14, qword ptr [rbp - 0x48]
    r14 = v16365;

    // 0x141772a82: mov r12, qword ptr [rbp - 0x40]
    r12 = v16403;

    // 0x141772a8a: xor r15, r13
    r15 = t67;

    // 0x141772a8d: imul r15, r8
    r15 = t68;

    // 0x141772a91: and r11b, bl
    r11 = t69;

    // 0x141772a97: xor r15, rax
    r15 = t70;

    // 0x141772aaa: sete r13b
    r13 = t71;

    // 0x141772ab8: xor rdi, r15
    rdi = t72;

    // 0x141772abb: imul rdi, r15
    rdi = t73;

    // 0x141772abf: mov rcx, rdi
    rcx = v18130;

    // 0x141772ac2: shr rcx, 0x3c
    rcx = t74;

    // 0x141772ac6: mov r10, rdi
    r10 = v18130;

    // 0x141772ac9: shr r10, 0x20
    r10 = t75;

    // 0x141772acd: shr r10, cl
    r10 = t76;

    // 0x141772ad0: xor r10, rdi
    r10 = t77;

    // 0x141772ad3: imul r10, r15
    r10 = t78;

    // 0x141772ad7: xor r10, rax
    r10 = t79;

    // 0x141772ada: mov rax, r10
    rax = v18170;

    // 0x141772add: sub rax, qword ptr [rbp - 0x30]
    rax = t80;

    // 0x141772ae1: sub rax, qword ptr [rbp - 0x38]
    rax = v18179;

    // 0x141772ae5: sub rax, r9
    rax = v18187;

    // 0x141772ae8: sub rax, rsi
    rax = v18195;

    // 0x141772af5: add rcx, rax
    rcx = t81;

    // 0x141772aff: add rdx, rsi
    rdx = v18221;

    // 0x141772b1a: mov r14, rdx
    r14 = v18249;

    // 0x141772b1d: add rax, rcx
    rax = v18239;

    // 0x141772b20: mov r9, rax
    r9 = v18262;

    // 0x141772b35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14814;

    // 0x141772b3d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v14682;

    // 0x141772b44: mov rax, qword ptr [rbp - 0xa0]
    rax = v17223;

    // 0x141772b4b: or rax, qword ptr [rbp - 0x28]
    rax = v16898;

    // 0x141772b4f: mov rdx, rax
    rdx = v18297;

    // 0x141772b52: mov r15, rax
    r15 = v18297;

    // 0x141772b67: mov rax, rdx
    rax = v18319;

    // 0x141772b6e: add rax, rdi
    rax = v18289;

    // 0x141772b81: add rsi, rdx
    rsi = v18339;

    // 0x141772b84: add rcx, rdx
    rcx = v18339;

    // 0x141772b87: add rsi, qword ptr [rbp - 0x10]
    rsi = v17998;

    // 0x141772b8b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v17382;

    // 0x141772b93: add rax, rsi
    rax = v18379;

    // 0x141772b96: sub rcx, rsi
    rcx = v18361;

    // 0x141772b99: mov rdi, r14
    rdi = v18260;

    // 0x141772ba0: mov r8, r14
    r8 = v18260;

    // 0x141772ba3: mov r11, qword ptr [rbp - 0x18]
    r11 = v17877;

    // 0x141772ba7: or r8, r11
    r8 = v18414;

    // 0x141772bae: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17824;

    // 0x141772bb5: mov r14, rsi
    r14 = v18434;

    // 0x141772bb8: or r14, r8
    r14 = v18416;

    // 0x141772bc3: add rcx, rax
    rcx = v18383;

    // 0x141772bcf: mov rax, qword ptr [rbp - 0x108]
    rax = v14827;

    // 0x141772bd6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15470;

    // 0x141772be0: mov r14, rdx
    r14 = v18377;

    // 0x141772be3: or r14, r11
    r14 = v18414;

    // 0x141772be6: or r14, rdi
    r14 = v18399;

    // 0x141772be9: or r14, r15
    r14 = v18306;

    // 0x141772bec: or r14, rsi
    r14 = v18518;

    // 0x141772bef: imul rax, r14
    rax = v18494;

    // 0x141772bfb: mov rax, qword ptr [rbp - 0x60]
    rax = v15766;

    // 0x141772bff: mov rcx, qword ptr [rbp - 0x110]
    rcx = v14840;

    // 0x141772c06: sub rcx, rax
    rcx = t82;

    // 0x141772c09: imul rcx, r14
    rcx = v18559;

    // 0x141772c0d: add rcx, rax
    rcx = t83;

    // 0x141772c15: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14853;

    // 0x141772c19: mov rax, qword ptr [rbp - 0xe8]
    rax = v15406;

    // 0x141772c20: sub rcx, rax
    rcx = t84;

    // 0x141772c23: imul rcx, r14
    rcx = v18594;

    // 0x141772c27: add rcx, rax
    rcx = t85;

    // 0x141772c2e: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x2e4e2667000000002e4e2667;

    // 0x141772c38: mov r9, qword ptr [rbp - 0xf8]
    r9 = v15006;

    // 0x141772c47: mov rdi, qword ptr [rbp - 0x100]
    rdi = v14993;

    // 0x141772c57: mov cl, byte ptr [rbp - 2]
    rcx = t86;

    // 0x141772c5a: and cl, byte ptr [rbp - 3]
    rcx = t86;

    // 0x141772c5d: and cl, byte ptr [rbp - 4]
    rcx = t86;

    // 0x141772c62: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15650;

    // 0x141772c6e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v15626;

    // 0x141772c7a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14932;

    // 0x141772c86: and r13b, byte ptr [rbp - 1]
    r13 = t87;

    // 0x141772c8a: mov r8, qword ptr [rbp - 0x68]
    r8 = v15699;

    // 0x141772cb3: imul rdi, rax
    rdi = v18643;

    // 0x141772cb7: mul r9
    rax = v18631;

    // 0x141772cba: add rdx, rdi
    rdx = v18815;

    // 0x141772cc3: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18606;

    // 0x141772cdf: mov rdx, qword ptr [rbp - 0x130]
    rdx = v15058;

    // 0x141772ce6: imul eax, edx, 0xeb94a415
    rax = t88;

    // 0x141772cec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15019;

    // 0x141772cf3: sub rcx, rax
    rcx = t89;

    // 0x141772cf6: imul rcx, r14
    rcx = v18892;

    // 0x141772cfa: add rcx, rax
    rcx = t90;

    // 0x141772d05: mov rax, qword ptr [rbp - 0x138]
    rax = v15032;

    // 0x141772d0c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15534;

    // 0x141772d13: sub rax, rcx
    rax = t91;

    // 0x141772d16: imul rax, r14
    rax = v18927;

    // 0x141772d1a: add rax, rcx
    rax = t92;

    // 0x141772d25: mov rax, qword ptr [rbp - 0x140]
    rax = v15045;

    // 0x141772d2c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v15278;

    // 0x141772d33: sub rax, rcx
    rax = t93;

    // 0x141772d36: imul rax, r14
    rax = v18962;

    // 0x141772d3a: add rax, rcx
    rax = t94;

    // 0x141772d45: mov rax, rdx
    rax = v18883;

    // 0x141772d48: mov rcx, qword ptr [rbp - 0x128]
    rcx = v15214;

    // 0x141772d4f: sub rax, rcx
    rax = t95;

    // 0x141772d52: imul rax, r14
    rax = v18997;

    // 0x141772d56: add rax, rcx
    rax = t96;

    // 0x141772d61: mov rax, qword ptr [rbp - 0xa8]
    rax = v15071;

    // 0x141772d68: mov rcx, qword ptr [rbp - 0x118]
    rcx = v15342;

    // 0x141772d6f: sub rax, rcx
    rax = t97;

    // 0x141772d72: imul rax, r14
    rax = v19032;

    // 0x141772d76: add rax, rcx
    rax = t98;

    // 0x141772d8b: mov r15, qword ptr [rbp - 0x50]
    r15 = v15650;

    // 0x141772d92: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17998;

    // 0x141772db4: mov r14, qword ptr [rbp - 0x148]
    r14 = v15084;

    // 0x141772dbb: imul r9, r14
    r9 = t99;

    // 0x141772dbf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18297;

    // 0x141772dc3: imul rax, rcx
    rax = v19086;

    // 0x141772dd1: imul rdx, rcx
    rdx = v19110;

    // 0x141772de6: imul r11, rcx
    r11 = v19118;

    // 0x141772dea: imul rcx, r14
    rcx = v19098;

    // 0x141772df8: mov rbx, rcx
    rbx = v19130;

    // 0x141772dfb: imul rbx, r8
    rbx = t100;

    // 0x141772dff: add rbx, r9
    rbx = t101;

    // 0x141772e02: imul rcx, rdi
    rcx = t102;

    // 0x141772e0a: imul rdi, r14
    rdi = t103;

    // 0x141772e0e: add rdi, qword ptr [rbp - 0x60]
    rdi = t104;

    // 0x141772e12: imul r14, r8
    r14 = t105;

    // 0x141772e16: add rdi, rcx
    rdi = t106;

    // 0x141772e19: add r14, rcx
    r14 = t107;

    // 0x141772e1c: mov rcx, r14
    rcx = v19180;

    // 0x141772e1f: mov r14, qword ptr [rbp - 0x80]
    r14 = v17382;

    // 0x141772e27: add rbx, rdi
    rbx = v19142;

    // 0x141772e2a: sub rcx, rdi
    rcx = v19188;

    // 0x141772e32: add rcx, rbx
    rcx = v19196;

    // 0x141772e3d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v14801;

    // 0x141772e44: mov rcx, r9
    rcx = v19235;

    // 0x141772e64: mov rbx, qword ptr [rbp - 0x88]
    rbx = v17824;

    // 0x141772e6f: mov rdi, rcx
    rdi = v19255;

    // 0x141772e72: sub rdi, rax
    rdi = v19287;

    // 0x141772e87: add rcx, r10
    rcx = t108;

    // 0x141772e8a: add rsi, rax
    rsi = v19247;

    // 0x141772e8d: sub rcx, rax
    rcx = v19311;

    // 0x141772e90: add rsi, r8
    rsi = v19319;

    // 0x141772e93: sub rcx, r8
    rcx = v19327;

    // 0x141772ea0: add rax, rcx
    rax = t109;

    // 0x141772ea8: add rax, rsi
    rax = v19335;

    // 0x141772ec0: mov rsi, r9
    rsi = v19235;

    // 0x141772ec3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v14980;

    // 0x141772eea: imul rdi, qword ptr [rbp - 0x28]
    rdi = v19425;

    // 0x141772f1e: add rax, r8
    rax = v19477;

    // 0x141772f29: add rcx, qword ptr [rbp - 0xd0]
    rcx = v19407;

    // 0x141772f42: mov rsi, r11
    rsi = v19126;

    // 0x141772f4c: sub rsi, rax
    rsi = v19525;

    // 0x141772f60: sub rsi, rcx
    rsi = v19539;

    // 0x141772f63: mov rdi, rsi
    rdi = v19561;

    // 0x141772f7b: add rdx, rax
    rdx = v19585;

    // 0x141772f7e: add rdx, rcx
    rdx = v19593;

    // 0x141772f81: add rdx, rsi
    rdx = v19601;

    // 0x141772f9c: pop rbp
    rbp = v14032;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v19365;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v19485;

    // 0x14038d534: mov rsp, r12
    rsp = v18293;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;

    // 0x14038d56b: mov r12, rsp
    r12 = v19665;

    // 0x141b1a546: mov rbp, rsp
    rbp = v20759;

    // 0x141b1a549: sub rsp, 0x170
    rsp = 0x7fff001febe0;

    // 0x141b1a550: mov rdi, r12
    rdi = v20676;

    // 0x141b1a553: mov rax, qword ptr [r12]
    rax = v20699;

    // 0x141b1a58b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v20720;

    // 0x141b1a5e4: mov rax, qword ptr [rdi + 0x50]
    rax = v18571;

    // 0x141b1a5ec: movups xmm0, xmmword ptr [rdi + 0xd8]
    zmm0 = 0x0;

    // 0x141b1a5f3: imul rsi, rcx
    rsi = v20912;

    // 0x141b1a5f7: mov r8, qword ptr [rdi + 0x88]
    r8 = v18848;

    // 0x141b1a613: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v14020;

    // 0x141b1a61e: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v18904;

    // 0x141b1a629: mov r15, qword ptr [rdi + 0xf8]
    r15 = v18939;

    // 0x141b1a637: mov r14, qword ptr [rdi + 0x100]
    r14 = v14026;

    // 0x141b1a642: mov r10, qword ptr [rdi + 0x120]
    r10 = v18974;

    // 0x141b1a650: mov r11, qword ptr [rdi + 0x150]
    r11 = v19009;

    // 0x141b1a65e: mov r9, qword ptr [rdi + 0x158]
    r9 = v19044;

    // 0x141b1a669: mov rdx, qword ptr [rdi + 0x170]
    rdx = v19216;

    // 0x141b1a698: imul rsi, rcx
    rsi = v21110;

    // 0x141b1a6bd: imul rsi, rcx
    rsi = v21152;

    // 0x141b1a6e2: imul rsi, rcx
    rsi = v21194;

    // 0x141b1a6e6: mov rax, qword ptr [rbp - 0x40]
    rax = v20822;

    // 0x141b1a70b: imul rsi, rcx
    rsi = v21238;

    // 0x141b1a730: imul rsi, rcx
    rsi = v21280;

    // 0x141b1a755: imul rsi, rcx
    rsi = v21322;

    // 0x141b1a77a: imul rsi, rcx
    rsi = v21364;

    // 0x141b1a79f: imul rsi, rcx
    rsi = v21406;

    // 0x141b1a7a3: mov r15, rcx
    r15 = v20881;

    // 0x141b1a7e3: imul rdi, rcx
    rdi = v21471;

    // 0x141b1a7eb: mov r11, qword ptr [rbp - 0x88]
    r11 = v20963;

    // 0x141b1a7f2: mov rsi, r11
    rsi = v21494;

    // 0x141b1a815: mov r8, qword ptr [rbp - 0x18]
    r8 = v20835;

    // 0x141b1a826: imul r10, rcx
    r10 = v21525;

    // 0x141b1a84b: imul rdx, rcx
    rdx = v21596;

    // 0x141b1a884: mov rcx, r12
    rcx = v20883;

    // 0x141b1a8a4: mov r10, r11
    r10 = v21494;

    // 0x141b1a8ad: imul rdi, r14
    rdi = v21670;

    // 0x141b1a8c4: imul rcx, r15
    rcx = v21719;

    // 0x141b1a8e4: mov rdx, r12
    rdx = v20883;

    // 0x141b1a8e7: mov rsi, r12
    rsi = v20883;

    // 0x141b1a8ea: sub rdx, r8
    rdx = v21764;

    // 0x141b1a8ed: imul rdx, r14
    rdx = v21768;

    // 0x141b1a93a: imul rdx, r12
    rdx = v21840;

    // 0x141b1a958: imul rax, r15
    rax = v21898;

    // 0x141b1a967: mov rdi, qword ptr [rbp - 0x20]
    rdi = v20989;

    // 0x141b1a96b: mov rax, rdi
    rax = v21932;

    // 0x141b1a96e: shr rax, 0x21
    rax = t118;

    // 0x141b1a97c: mul rcx
    rax = t119;
    rdx = t120;

    // 0x141b1a97f: mov rcx, rax
    rcx = v21945;

    // 0x141b1a982: mov rsi, rdx
    rsi = v21946;

    // 0x141b1a98f: and rax, rdi
    rax = t121;

    // 0x141b1a99c: mul rdx
    rax = t122;
    rdx = t123;

    // 0x141b1a99f: add rax, rcx
    rax = t124;

    // 0x141b1a9a2: adc edx, esi
    rdx = t125;

    // 0x141b1a9ae: and r10, rax
    r10 = t126;

    // 0x141b1a9b1: add r10, r10
    r10 = t127;

    // 0x141b1a9be: lea rcx, [rax + rsi]
    rcx = t128;

    // 0x141b1a9c2: mov rdi, rcx
    rdi = v22006;

    // 0x141b1a9c5: sub rcx, r10
    rcx = t129;

    // 0x141b1a9c8: and edx, 3
    rdx = t130;

    // 0x141b1a9cb: mov r10, rax
    r10 = v21970;

    // 0x141b1a9ce: shr r10, 0x27
    r10 = t131;

    // 0x141b1a9d2: shl edx, 0x19
    rdx = t132;

    // 0x141b1a9d5: or edx, r10d
    rdx = t133;

    // 0x141b1a9e2: and rdi, r10
    rdi = t134;

    // 0x141b1a9e5: shr rax, 0x26
    rax = t135;

    // 0x141b1a9e9: and eax, 0x1c8aa1b
    rax = t136;

    // 0x141b1a9f1: adc edx, 0
    rdx = t137;

    // 0x141b1a9f4: and rcx, r10
    rcx = t138;

    // 0x141b1a9fa: sbb edx, eax
    rdx = t139;

    // 0x141b1a9fc: add edx, 0xe4550d
    rdx = t140;

    // 0x141b1aa02: shl rdx, 0x27
    rdx = t141;

    // 0x141b1aa06: or rdx, rcx
    rdx = t142;

    // 0x141b1aa16: mov r12, rbx
    r12 = v20848;

    // 0x141b1aa1c: sub rax, rdx
    rax = t143;

    // 0x141b1aa1f: mov rbx, rdx
    rbx = v22132;

    // 0x141b1aa33: mov rdi, r8
    rdi = v21762;

    // 0x141b1aa36: xor rdi, rsi
    rdi = v22179;

    // 0x141b1aa3d: mov rcx, rdi
    rcx = v22190;

    // 0x141b1aa44: mov rdx, rdi
    rdx = v22190;

    // 0x141b1aa58: add r9, rax
    r9 = t144;

    // 0x141b1aa6c: mov rsi, r8
    rsi = v21762;

    // 0x141b1aa6f: mov r13, r8
    r13 = v21762;

    // 0x141b1aa72: xor rsi, rax
    rsi = v22240;

    // 0x141b1aa79: mov rcx, rsi
    rcx = v22253;

    // 0x141b1aa80: mov r8, rsi
    r8 = v22253;

    // 0x141b1aa94: mov r10, r13
    r10 = v22244;

    // 0x141b1aa97: xor r10, rdi
    r10 = v22282;

    // 0x141b1aa9e: mov rcx, r10
    rcx = v22293;

    // 0x141b1aaa5: mov r11, r10
    r11 = v22293;

    // 0x141b1aadb: mov rsi, r13
    rsi = v22244;

    // 0x141b1aade: xor rsi, rax
    rsi = v22360;

    // 0x141b1aae5: mov rcx, rsi
    rcx = v22382;

    // 0x141b1aaec: mov r10, rsi
    r10 = v22382;

    // 0x141b1ab0d: imul r9, r15
    r9 = v22221;

    // 0x141b1ab11: add r9, rbx
    r9 = t145;

    // 0x141b1ab45: mov r10, r13
    r10 = v22244;

    // 0x141b1ab48: xor r10, rdi
    r10 = v22505;

    // 0x141b1ab4f: mov rcx, r10
    rcx = v22516;

    // 0x141b1ab56: mov r11, r10
    r11 = v22516;

    // 0x141b1ab7c: mov r8, rdx
    r8 = v22580;

    // 0x141b1ab89: mov r15, qword ptr [rbp - 0x20]
    r15 = v20989;

    // 0x141b1ab8d: mov r10, r15
    r10 = v22586;

    // 0x141b1ab90: xor r10, rdx
    r10 = t146;

    // 0x141b1ab93: imul r10, rdx
    r10 = t147;

    // 0x141b1ab97: mov rcx, r10
    rcx = v22597;

    // 0x141b1ab9a: shr rcx, 0x3c
    rcx = t148;

    // 0x141b1ab9e: mov rdi, r10
    rdi = v22597;

    // 0x141b1aba1: shr rdi, 0x20
    rdi = t149;

    // 0x141b1aba5: shr rdi, cl
    rdi = t150;

    // 0x141b1abaf: xor rdi, r10
    rdi = t151;

    // 0x141b1abb2: imul rdi, rdx
    rdi = t152;

    // 0x141b1abc0: mov r10, r15
    r10 = v22586;

    // 0x141b1abc3: xor r10, rsi
    r10 = t153;

    // 0x141b1abc6: imul r10, rsi
    r10 = t154;

    // 0x141b1abca: mov rcx, r10
    rcx = v22666;

    // 0x141b1abcd: shr rcx, 0x3c
    rcx = t155;

    // 0x141b1abd1: mov rdx, r10
    rdx = v22666;

    // 0x141b1abd4: shr rdx, 0x20
    rdx = t156;

    // 0x141b1abd8: shr rdx, cl
    rdx = t157;

    // 0x141b1abdb: xor rdx, r10
    rdx = t158;

    // 0x141b1abde: imul rdx, rsi
    rdx = t159;

    // 0x141b1abe2: xor rdi, rdx
    rdi = t160;

    // 0x141b1abef: xor rcx, rdi
    rcx = t161;

    // 0x141b1abf2: mov r9, rcx
    r9 = v22715;

    // 0x141b1ac06: mov rdi, r15
    rdi = v22586;

    // 0x141b1ac09: xor rdi, rsi
    rdi = t162;

    // 0x141b1ac0c: imul rdi, rsi
    rdi = t163;

    // 0x141b1ac10: mov rcx, rdi
    rcx = v22746;

    // 0x141b1ac13: shr rcx, 0x3c
    rcx = t164;

    // 0x141b1ac17: mov r10, rdi
    r10 = v22746;

    // 0x141b1ac1a: shr r10, 0x20
    r10 = t165;

    // 0x141b1ac1e: shr r10, cl
    r10 = t166;

    // 0x141b1ac21: xor r10, rdi
    r10 = t167;

    // 0x141b1ac24: imul r10, rsi
    r10 = t168;

    // 0x141b1ac28: xor r10, rdx
    r10 = t169;

    // 0x141b1ac35: xor rdi, r10
    rdi = t170;

    // 0x141b1ac57: sub rsi, rax
    rsi = v22837;

    // 0x141b1ac61: imul rsi, rcx
    rsi = v22847;

    // 0x141b1ac65: mov rcx, r9
    rcx = v22722;

    // 0x141b1ac68: or rcx, rdi
    rcx = t171;

    // 0x141b1ac6b: sete dil
    rdi = t172;

    // 0x141b1ac79: mov r9, r15
    r9 = v22586;

    // 0x141b1ac7c: mov r11, r15
    r11 = v22586;

    // 0x141b1ac7f: xor r11, r10
    r11 = t173;

    // 0x141b1ac82: imul r11, r10
    r11 = t174;

    // 0x141b1ac86: mov rcx, r11
    rcx = v22883;

    // 0x141b1ac89: shr rcx, 0x3c
    rcx = t175;

    // 0x141b1ac8d: mov r15, r11
    r15 = v22883;

    // 0x141b1ac90: shr r15, 0x20
    r15 = t176;

    // 0x141b1ac94: shr r15, cl
    r15 = t177;

    // 0x141b1ac97: xor r15, r11
    r15 = t178;

    // 0x141b1ac9a: imul r15, r10
    r15 = t179;

    // 0x141b1ac9e: and r14b, dil
    r14 = t180;

    // 0x141b1aca1: xor r15, rdx
    r15 = t181;

    // 0x141b1acae: xor rcx, r15
    rcx = t182;

    // 0x141b1acbd: sete dil
    rdi = t183;

    // 0x141b1acc1: movzx ecx, r14b
    rcx = t184;

    // 0x141b1acc5: and edi, ecx
    rdi = t185;

    // 0x141b1acc7: mov r8, rdi
    r8 = v22966;

    // 0x141b1acd8: mov r10, r9
    r10 = v22872;

    // 0x141b1acdb: xor r10, rdi
    r10 = t186;

    // 0x141b1acde: imul r10, rdi
    r10 = t187;

    // 0x141b1ace2: mov rcx, r10
    rcx = v22997;

    // 0x141b1ace5: shr rcx, 0x3c
    rcx = t188;

    // 0x141b1ace9: mov r9, r10
    r9 = v22997;

    // 0x141b1acec: shr r9, 0x20
    r9 = t189;

    // 0x141b1acf0: shr r9, cl
    r9 = t190;

    // 0x141b1acf3: xor r9, r10
    r9 = t191;

    // 0x141b1acf6: imul r9, rdi
    r9 = t192;

    // 0x141b1acfa: xor r9, rdx
    r9 = t193;

    // 0x141b1ad04: add rsi, rax
    rsi = v22855;

    // 0x141b1ad07: mov rax, r9
    rax = v23037;

    // 0x141b1ad0a: sub rax, rsi
    rax = t194;

    // 0x141b1ad17: add r14, rax
    r14 = t195;

    // 0x141b1ad24: mov r10, qword ptr [rbp - 0x60]
    r10 = v21054;

    // 0x141b1ad28: mov rdi, r10
    rdi = v23085;

    // 0x141b1ad2b: xor rdi, rax
    rdi = t196;

    // 0x141b1ad2e: imul rdi, rax
    rdi = t197;

    // 0x141b1ad32: mov rcx, rdi
    rcx = v23096;

    // 0x141b1ad35: shr rcx, 0x3c
    rcx = t198;

    // 0x141b1ad39: mov rdx, rdi
    rdx = v23096;

    // 0x141b1ad3c: shr rdx, 0x20
    rdx = t199;

    // 0x141b1ad40: shr rdx, cl
    rdx = t200;

    // 0x141b1ad43: imul r14, r8
    r14 = t201;

    // 0x141b1ad47: add r14, rsi
    r14 = t202;

    // 0x141b1ad4a: xor rdx, rdi
    rdx = t203;

    // 0x141b1ad4d: imul rdx, rax
    rdx = t204;

    // 0x141b1ad5b: mov rdi, r10
    rdi = v23085;

    // 0x141b1ad5e: xor rdi, rsi
    rdi = t205;

    // 0x141b1ad61: imul rdi, rsi
    rdi = t206;

    // 0x141b1ad65: mov rcx, rdi
    rcx = v23159;

    // 0x141b1ad68: shr rcx, 0x3c
    rcx = t207;

    // 0x141b1ad6c: mov rax, rdi
    rax = v23159;

    // 0x141b1ad6f: shr rax, 0x20
    rax = t208;

    // 0x141b1ad73: shr rax, cl
    rax = t209;

    // 0x141b1ad76: xor rax, rdi
    rax = t210;

    // 0x141b1ad79: imul rax, rsi
    rax = t211;

    // 0x141b1ad7d: xor rdx, rax
    rdx = t212;

    // 0x141b1ad8a: mov rdi, r10
    rdi = v23085;

    // 0x141b1ad8d: mov r8, r10
    r8 = v23085;

    // 0x141b1ad90: xor rdi, rsi
    rdi = t213;

    // 0x141b1ad93: imul rdi, rsi
    rdi = t214;

    // 0x141b1ad97: mov rcx, rdi
    rcx = v23219;

    // 0x141b1ad9a: shr rcx, 0x3c
    rcx = t215;

    // 0x141b1ad9e: mov r10, rdi
    r10 = v23219;

    // 0x141b1ada1: shr r10, 0x20
    r10 = t216;

    // 0x141b1ada5: shr r10, cl
    r10 = t217;

    // 0x141b1adb2: xor rcx, rdx
    rcx = t218;

    // 0x141b1adb5: xor r10, rdi
    r10 = t219;

    // 0x141b1adb8: imul r10, rsi
    r10 = t220;

    // 0x141b1adbc: xor r10, rax
    r10 = t221;

    // 0x141b1adc9: xor rdx, r10
    rdx = t222;

    // 0x141b1adcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21808;

    // 0x141b1add5: mov r9, r12
    r9 = v22148;

    // 0x141b1ade2: sub r10, r14
    r10 = t223;

    // 0x141b1aded: imul r10, rsi
    r10 = v23299;

    // 0x141b1adf1: or rdx, rcx
    rdx = t224;

    // 0x141b1adf4: sete dl
    rdx = t225;

    // 0x141b1adf7: and dl, dil
    rdx = t226;

    // 0x141b1ae04: mov rdi, r8
    rdi = v23210;

    // 0x141b1ae07: xor rdi, rsi
    rdi = t227;

    // 0x141b1ae0a: imul rdi, rsi
    rdi = t228;

    // 0x141b1ae0e: mov rcx, rdi
    rcx = v23351;

    // 0x141b1ae11: shr rcx, 0x3c
    rcx = t229;

    // 0x141b1ae15: mov r11, rdi
    r11 = v23351;

    // 0x141b1ae18: shr r11, 0x20
    r11 = t230;

    // 0x141b1ae1c: shr r11, cl
    r11 = t231;

    // 0x141b1ae1f: xor r11, rdi
    r11 = t232;

    // 0x141b1ae22: imul r11, rsi
    r11 = t233;

    // 0x141b1ae26: xor r11, rax
    r11 = t234;

    // 0x141b1ae3b: sete sil
    rsi = t235;

    // 0x141b1ae3f: movzx ecx, dl
    rcx = t236;

    // 0x141b1ae42: and esi, ecx
    rsi = t237;

    // 0x141b1ae44: mov rdi, rsi
    rdi = v23417;

    // 0x141b1ae51: mov rsi, r8
    rsi = v23210;

    // 0x141b1ae54: xor rsi, rdx
    rsi = t238;

    // 0x141b1ae57: imul rsi, rdx
    rsi = t239;

    // 0x141b1ae5b: mov rcx, rsi
    rcx = v23437;

    // 0x141b1ae5e: shr rcx, 0x3c
    rcx = t240;

    // 0x141b1ae62: mov r8, rsi
    r8 = v23437;

    // 0x141b1ae65: shr r8, 0x20
    r8 = t241;

    // 0x141b1ae69: shr r8, cl
    r8 = t242;

    // 0x141b1ae6c: xor r8, rsi
    r8 = t243;

    // 0x141b1ae6f: imul r8, rdx
    r8 = t244;

    // 0x141b1ae73: xor r8, rax
    r8 = t245;

    // 0x141b1ae7d: mov rcx, r8
    rcx = v23477;

    // 0x141b1ae80: sub rcx, r14
    rcx = t246;

    // 0x141b1ae83: sub rcx, r10
    rcx = t247;

    // 0x141b1ae90: add rax, rcx
    rax = t248;

    // 0x141b1ae9d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20976;

    // 0x141b1aea1: mov rbx, rdx
    rbx = v23525;

    // 0x141b1aea4: xor rbx, rsi
    rbx = t249;

    // 0x141b1aea7: imul rbx, rsi
    rbx = t250;

    // 0x141b1aeab: mov rcx, rbx
    rcx = v23536;

    // 0x141b1aeae: shr rcx, 0x3c
    rcx = t251;

    // 0x141b1aeb2: mov r11, rbx
    r11 = v23536;

    // 0x141b1aeb5: shr r11, 0x20
    r11 = t252;

    // 0x141b1aeb9: shr r11, cl
    r11 = t253;

    // 0x141b1aec6: mov r13, rdx
    r13 = v23525;

    // 0x141b1aec9: mov r8, rdx
    r8 = v23525;

    // 0x141b1aecc: xor r13, r15
    r13 = t254;

    // 0x141b1aecf: imul r13, r15
    r13 = t255;

    // 0x141b1aed3: mov rcx, r13
    rcx = v23578;

    // 0x141b1aed6: shr rcx, 0x3c
    rcx = t256;

    // 0x141b1aeda: mov rdx, r13
    rdx = v23578;

    // 0x141b1aedd: shr rdx, 0x20
    rdx = t257;

    // 0x141b1aee1: shr rdx, cl
    rdx = t258;

    // 0x141b1aee4: xor r11, rbx
    r11 = t259;

    // 0x141b1aee7: imul r11, rsi
    r11 = t260;

    // 0x141b1aeeb: xor rdx, r13
    rdx = t261;

    // 0x141b1aeee: imul rdx, r15
    rdx = t262;

    // 0x141b1aef2: xor r11, rdx
    r11 = t263;

    // 0x141b1aeff: xor rsi, r11
    rsi = t264;

    // 0x141b1af0c: mov rbx, r8
    rbx = v23569;

    // 0x141b1af0f: xor rbx, r11
    rbx = t265;

    // 0x141b1af12: imul rbx, r11
    rbx = t266;

    // 0x141b1af16: mov rcx, rbx
    rcx = v23656;

    // 0x141b1af19: shr rcx, 0x3c
    rcx = t267;

    // 0x141b1af1d: mov r15, rbx
    r15 = v23656;

    // 0x141b1af20: shr r15, 0x20
    r15 = t268;

    // 0x141b1af24: shr r15, cl
    r15 = t269;

    // 0x141b1af27: xor r15, rbx
    r15 = t270;

    // 0x141b1af2a: imul r15, r11
    r15 = t271;

    // 0x141b1af2e: xor r15, rdx
    r15 = t272;

    // 0x141b1af3b: xor r11, r15
    r11 = t273;

    // 0x141b1af48: mov r15, r8
    r15 = v23569;

    // 0x141b1af4b: mov r12, r8
    r12 = v23569;

    // 0x141b1af4e: xor r15, rbx
    r15 = t274;

    // 0x141b1af51: imul r15, rbx
    r15 = t275;

    // 0x141b1af55: mov rcx, r15
    rcx = v23725;

    // 0x141b1af58: shr rcx, 0x3c
    rcx = t276;

    // 0x141b1af5c: mov r13, r15
    r13 = v23725;

    // 0x141b1af5f: shr r13, 0x20
    r13 = t277;

    // 0x141b1af63: shr r13, cl
    r13 = t278;

    // 0x141b1af66: or r11, rsi
    r11 = t279;

    // 0x141b1af69: xor r13, r15
    r13 = t280;

    // 0x141b1af6c: imul r13, rbx
    r13 = t281;

    // 0x141b1af70: xor r13, rdx
    r13 = t282;

    // 0x141b1af7d: xor rcx, r13
    rcx = t283;

    // 0x141b1af80: mov r13, rdi
    r13 = v23424;

    // 0x141b1af8a: imul rax, rdi
    rax = t284;

    // 0x141b1af8e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21418;

    // 0x141b1af97: lea r15, [r10 + rax]
    r15 = t285;

    // 0x141b1af9b: add r15, r14
    r15 = t286;

    // 0x141b1afa8: sub rsi, r15
    rsi = t287;

    // 0x141b1afb3: imul rsi, r8
    rsi = v23828;

    // 0x141b1afb7: or rcx, r11
    rcx = t288;

    // 0x141b1afbf: sete cl
    rcx = t289;

    // 0x141b1afc2: and ecx, edi
    rcx = t290;

    // 0x141b1afc4: mov rdi, rcx
    rdi = v23865;

    // 0x141b1afc7: movabs r11, 0x18d74a9c45d75499
    r11 = 0x18d74a9c45d75499;

    // 0x141b1afd1: mov rbx, r12
    rbx = v23716;

    // 0x141b1afd4: xor rbx, r11
    rbx = t291;

    // 0x141b1afd7: imul rbx, r11
    rbx = t292;

    // 0x141b1afdb: mov rcx, rbx
    rcx = v23885;

    // 0x141b1afde: shr rcx, 0x3c
    rcx = t293;

    // 0x141b1afe2: mov r8, rbx
    r8 = v23885;

    // 0x141b1afe5: shr r8, 0x20
    r8 = t294;

    // 0x141b1afe9: shr r8, cl
    r8 = t295;

    // 0x141b1afec: xor r8, rbx
    r8 = t296;

    // 0x141b1afef: imul r8, r11
    r8 = t297;

    // 0x141b1aff3: xor r8, rdx
    r8 = t298;

    // 0x141b1affd: mov rcx, r8
    rcx = v23925;

    // 0x141b1b000: sub rcx, r14
    rcx = t299;

    // 0x141b1b003: sub rcx, r10
    rcx = t300;

    // 0x141b1b006: sub rcx, rax
    rcx = t301;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ac09b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413dda9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413ddaab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140eb9336: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140eb9351: mov qword ptr [rbp - 0x200], rsi
    *(uint64_t*)0x7fff001fec30 = v2794;

    // 0x140eb936c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb66c0c3841a2e99b;

    // 0x140eb9372: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140eb9384: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb66c0c3841a2e99c;

    // 0x140eb938a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2852;

    // 0x140eb93a5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x140eb93a9: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x140eb943e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb9447: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140eb9457: mov qword ptr [rbp - 0x198], r15
    *(uint64_t*)0x7fff001fec98 = v2972;

    // 0x140eb9483: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xfe;
    *(uint8_t*)0x7fff001feca6 = 0x92;
    *(uint8_t*)0x7fff001feca5 = 0xae;
    *(uint8_t*)0x7fff001feca4 = 0x10;
    *(uint8_t*)0x7fff001feca3 = 0x3b;
    *(uint8_t*)0x7fff001feca2 = 0x2b;
    *(uint8_t*)0x7fff001feca1 = 0x56;
    *(uint64_t*)0x7fff001feca0 = v3017;

    // 0x140eb9496: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb94a0: mov dword ptr [rbp - 0x94], esi
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x140eb94e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb94ed: mov dword ptr [rbp - 0x8c], esi
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x140eb94f3: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3044;

    // 0x140eb9510: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3311;

    // 0x140eb9521: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x140eb957e: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v3034;

    // 0x140eb9588: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3461;

    // 0x140eb9593: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t386;
    *(uint8_t*)0x7fff001fecae = t387;
    *(uint8_t*)0x7fff001fecad = t388;
    *(uint8_t*)0x7fff001fecac = t389;
    *(uint8_t*)0x7fff001fecab = t390;
    *(uint8_t*)0x7fff001fecaa = t391;
    *(uint8_t*)0x7fff001feca9 = t392;
    *(uint64_t*)0x7fff001feca8 = v3474;

    // 0x140eb959e: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v3487;

    // 0x140eb95a9: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v3500;

    // 0x140eb95b4: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t393;
    *(uint8_t*)0x7fff001fec7e = t394;
    *(uint8_t*)0x7fff001fec7d = t395;
    *(uint8_t*)0x7fff001fec7c = t396;
    *(uint8_t*)0x7fff001fec7b = t397;
    *(uint8_t*)0x7fff001fec7a = t398;
    *(uint8_t*)0x7fff001fec79 = t399;
    *(uint64_t*)0x7fff001fec78 = v3513;

    // 0x140eb95bf: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t400;
    *(uint8_t*)0x7fff001fec76 = t401;
    *(uint8_t*)0x7fff001fec75 = t402;
    *(uint8_t*)0x7fff001fec74 = t403;
    *(uint8_t*)0x7fff001fec73 = t404;
    *(uint8_t*)0x7fff001fec72 = t405;
    *(uint8_t*)0x7fff001fec71 = t406;
    *(uint64_t*)0x7fff001fec70 = v3526;

    // 0x140eb95cd: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t407;
    *(uint8_t*)0x7fff001fecf6 = t408;
    *(uint8_t*)0x7fff001fecf5 = t409;
    *(uint8_t*)0x7fff001fecf4 = t410;
    *(uint8_t*)0x7fff001fecf3 = t411;
    *(uint8_t*)0x7fff001fecf2 = t412;
    *(uint8_t*)0x7fff001fecf1 = t413;
    *(uint64_t*)0x7fff001fecf0 = v3539;

    // 0x140eb95db: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v3552;

    // 0x140eb95e9: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t414;
    *(uint8_t*)0x7fff001fec6e = t415;
    *(uint8_t*)0x7fff001fec6d = t416;
    *(uint8_t*)0x7fff001fec6c = t417;
    *(uint8_t*)0x7fff001fec6b = t418;
    *(uint8_t*)0x7fff001fec6a = t419;
    *(uint8_t*)0x7fff001fec69 = t420;
    *(uint64_t*)0x7fff001fec68 = v3565;

    // 0x140eb95f7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t421;
    *(uint8_t*)0x7fff001fedf6 = t422;
    *(uint8_t*)0x7fff001fedf5 = t423;
    *(uint8_t*)0x7fff001fedf4 = t424;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v3578;

    // 0x140eb9602: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v3591;

    // 0x140eb9610: mov qword ptr [rbp - 0x1d8], rdi
    *(uint64_t*)0x7fff001fec58 = v3604;

    // 0x140eb961e: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t428;
    *(uint8_t*)0x7fff001fec56 = t429;
    *(uint8_t*)0x7fff001fec55 = t430;
    *(uint8_t*)0x7fff001fec54 = t431;
    *(uint8_t*)0x7fff001fec53 = t432;
    *(uint8_t*)0x7fff001fec52 = t433;
    *(uint8_t*)0x7fff001fec51 = t434;
    *(uint64_t*)0x7fff001fec50 = v3617;

    // 0x140eb962c: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t435;
    *(uint8_t*)0x7fff001fec4e = t436;
    *(uint8_t*)0x7fff001fec4d = t437;
    *(uint8_t*)0x7fff001fec4c = t438;
    *(uint8_t*)0x7fff001fec4b = t439;
    *(uint8_t*)0x7fff001fec4a = t440;
    *(uint8_t*)0x7fff001fec49 = t441;
    *(uint64_t*)0x7fff001fec48 = v3630;

    // 0x140eb963a: mov qword ptr [rbp - 0x1f0], rdi
    *(uint64_t*)0x7fff001fec40 = v3643;

    // 0x140eb9648: mov qword ptr [rbp - 0x1f8], rdi
    *(uint64_t*)0x7fff001fec38 = v3656;

    // 0x140eb9656: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t442;
    *(uint8_t*)0x7fff001fec2e = t443;
    *(uint8_t*)0x7fff001fec2d = t444;
    *(uint8_t*)0x7fff001fec2c = t445;
    *(uint8_t*)0x7fff001fec2b = t446;
    *(uint8_t*)0x7fff001fec2a = t447;
    *(uint8_t*)0x7fff001fec29 = t448;
    *(uint64_t*)0x7fff001fec28 = v3669;

    // 0x140eb9664: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v3682;

    // 0x140eb9672: mov qword ptr [rbp - 0x210], rdi
    *(uint64_t*)0x7fff001fec20 = v3695;

    // 0x140eb96f7: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3833;

    // 0x140eb970f: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v3764;

    // 0x140eb9738: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3809;

    // 0x140eb9749: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb97c6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4068;

    // 0x140eb97e2: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3710;

    // 0x140eb980b: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4064;

    // 0x140eb981f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4174;

    // 0x140eb9867: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb9871: mov dword ptr [rbp - 0x11c], esi
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x140eb98b4: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4346;

    // 0x140eb98e3: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x140eb9914: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t449;
    *(uint8_t*)0x7fff001fed3e = t450;
    *(uint8_t*)0x7fff001fed3d = t451;
    *(uint8_t*)0x7fff001fed3c = t452;
    *(uint8_t*)0x7fff001fed3b = t453;
    *(uint8_t*)0x7fff001fed3a = t454;
    *(uint8_t*)0x7fff001fed39 = t455;
    *(uint64_t*)0x7fff001fed38 = v4468;

    // 0x140eb9921: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4457;

    // 0x140eb9935: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v4510;

    // 0x140eb99f6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v4728;

    // 0x140eb9a3e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd2c59e70fab734e6;

    // 0x140eb9a46: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4445;

    // 0x140eb9a62: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t470;
    *(uint8_t*)0x7fff001fed6e = t471;
    *(uint8_t*)0x7fff001fed6d = t472;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint8_t*)0x7fff001fed6b = t474;
    *(uint8_t*)0x7fff001fed6a = t475;
    *(uint8_t*)0x7fff001fed69 = t476;
    *(uint64_t*)0x7fff001fed68 = v4873;

    // 0x140eb9a93: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4930;

    // 0x140eb9a9d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x4;

    // 0x140eb9aa3: mov dword ptr [rbp - 0x114], ebx
    *(uint32_t*)0x7fff001fed1c = 0xd1bf5b04;

    // 0x140eb9ac1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5003;

    // 0x140eb9ae0: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x140eb9aed: cmp dl, 6
    *(bytes<0>*)<sym> = 0xfd;

    // 0x140eb9b63: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5223;

    // 0x140eb9c66: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5520;

    // 0x140eb9c7c: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x2e40e1bb;

    // 0x140eb9c90: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140eb9cb0: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5246;

    // 0x140eb9cd5: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xfa174;

    // 0x140eb9cd8: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0xf05dc4;

    // 0x140eb9cec: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xff989681;

    // 0x140eb9cf9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfa23b;

    // 0x140eb9cff: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v5656;

    // 0x140eb9d0b: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xd1b1d999;

    // 0x140eb9d1c: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xfa23b;

    // 0x140eb9d30: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140eb9d59: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5935;

    // 0x140eb9eb0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfa174;

    // 0x140eb9ec4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xff989681;

    // 0x140eb9ed4: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0xfa23b;

    // 0x140eb9ef1: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfa23b;

    // 0x140eb9f00: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140eb9f0e: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v5991;

    // 0x140eb9f46: cmp dword ptr [rbp - 0x4c], r14d
    *(bytes<0>*)<sym> = 0xc8;

    // 0x140eb9f68: cmp dword ptr [rbp - 0xa0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb9f7f: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfa23c;

    // 0x140eba010: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2447de1d8c21749;

    // 0x140eba017: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6888;

    // 0x140eba02b: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v6748;

    // 0x140eba057: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x69;
    *(uint8_t*)0x7fff001fecb6 = 0xc2;
    *(uint8_t*)0x7fff001fecb5 = 0xc9;
    *(uint8_t*)0x7fff001fecb4 = 0x44;
    *(uint8_t*)0x7fff001fecb3 = 0xbe;
    *(uint8_t*)0x7fff001fecb2 = 0xa3;
    *(uint8_t*)0x7fff001fecb1 = 0x7a;
    *(uint64_t*)0x7fff001fecb0 = v6853;

    // 0x140eba06c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x850540f26fde2eb4;

    // 0x140eba072: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x140eba0b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe3eccf02afbc5ef8;

    // 0x140eba0be: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x140eba0c8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7111;

    // 0x140eba0ce: mov dword ptr [rbp - 0x118], ebx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140eba136: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v7202;

    // 0x140eba140: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x140eba14b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x140eba168: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x140eba175: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba189: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v7424;

    // 0x140eba192: mov dword ptr [rax + r9], ecx
    *(uint32_t*)0x7fff001fedb8 = 0xc8;

    // 0x140eba251: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7652;

    // 0x140eba282: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v7720;

    // 0x140eba2aa: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v7758;

    // 0x140eba2d3: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7795;

    // 0x140eba310: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t477;
    *(uint8_t*)0x7fff001fedee = t478;
    *(uint8_t*)0x7fff001feded = t479;
    *(uint8_t*)0x7fff001fedec = t480;
    *(uint8_t*)0x7fff001fedeb = t481;
    *(uint8_t*)0x7fff001fedea = t482;
    *(uint8_t*)0x7fff001fede9 = t483;
    *(uint64_t*)0x7fff001fede8 = v7848;

    // 0x140eba330: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7891;

    // 0x140eba345: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7920;

    // 0x140eba35b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7822;

    // 0x140eba373: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba381: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xff0fa23c;

    // 0x140eba3a3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba3bf: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xfa23c;

    // 0x140eba3cc: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0xff0fa23c;

    // 0x140eba3dc: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfa23c;

    // 0x140eba420: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8259;

    // 0x140eba558: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8634;

    // 0x140eba582: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba58f: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xff0fa23c;

    // 0x140eba5b2: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba5d5: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xfa23c;

    // 0x140eba5e3: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xff0fa23c;

    // 0x140eba5ec: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xfa23c;

    // 0x140eba73f: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba748: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba758: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba76a: cmp dl, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140eba7ba: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v9551;

    // 0x140eba87e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xec2565ee024af417;

    // 0x140eba8b0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9841;

    // 0x140eba921: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x4;

    // 0x140eba94d: cmp r15b, 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x140eba963: cmp r10b, 6
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140eba974: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eba9b0: test cl, 4
    *(bytes<0>*)<sym> = 0x4;

    // 0x140eba9bc: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebaa02: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ebaa11: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebaa21: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebaa29: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ebab22: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10727;

    // 0x140ebab76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa37f8371e3335cca;

    // 0x140ebac07: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v10998;

    // 0x140ebac15: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v10897;

    // 0x140ebac93: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11162;

    // 0x140ebad43: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd664a1d04bbcc2d;

    // 0x140ebad8a: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v11435;

    // 0x140ebadae: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v11382;

    // 0x140ebae05: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v11586;

    // 0x140ebae71: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v11533;

    // 0x140ebae79: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11515;

    // 0x140ebae82: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11734;

    // 0x140ebaed7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11860;

    // 0x140ebaede: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11884;

    // 0x140ebaf2c: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v11990;

    // 0x140ebb00d: mov qword ptr [r13], rsi
    *(uint64_t*)0x7fff001fee40 = v12262;

    // 0x140ebb011: mov qword ptr [r13 + 8], r10
    *(uint64_t*)0x7fff001fee48 = v12019;

    // 0x140ebb015: mov qword ptr [r13 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v12252;

    // 0x140ebb019: mov qword ptr [r13 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v12244;

    // 0x140ebb067: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v12388;

    // 0x140ebb07c: mov qword ptr [r13 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v12432;

    // 0x140ebb0c5: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
    *(uint64_t*)0x7fff001fee90 = v12525;

    // 0x140ebb123: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
    *(uint64_t*)0x7fff001feec8 = v12646;

    // 0x140ebb145: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v12688;

    // 0x140ebb23c: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v12987;

    // 0x140ebb25f: mov qword ptr [r13 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v13018;

    // 0x140ebb2b4: mov qword ptr [r13 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v13117;

    // 0x140ebb2d7: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v13148;

    // 0x140ebb2fa: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v13179;

    // 0x140ebb34d: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v13266;

    // 0x140ebb354: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v13258;

    // 0x140ebb41d: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v13454;

    // 0x140ebb424: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v13532;

    // 0x140ebb42b: mov qword ptr [r13 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v13524;

    // 0x140ebb4f8: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13799;

    // 0x1403930bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403930c3;

    // 0x140404a6e: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x140404a73;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v13990;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee68 = v13996;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v14000;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t526;
    *(uint8_t*)0x7fff001fee8e = t527;
    *(uint8_t*)0x7fff001fee8d = t528;
    *(uint8_t*)0x7fff001fee8c = t529;
    *(uint8_t*)0x7fff001fee8b = t530;
    *(uint8_t*)0x7fff001fee8a = t531;
    *(uint8_t*)0x7fff001fee89 = t532;
    *(uint64_t*)0x7fff001fee88 = v14002;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t533;
    *(uint8_t*)0x7fff001feec6 = t534;
    *(uint8_t*)0x7fff001feec5 = t535;
    *(uint8_t*)0x7fff001feec4 = t536;
    *(uint8_t*)0x7fff001feec3 = t537;
    *(uint8_t*)0x7fff001feec2 = t538;
    *(uint8_t*)0x7fff001feec1 = t539;
    *(uint64_t*)0x7fff001feec0 = v14010;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v14022;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v14276;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v14290;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v14324;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v14337;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t540;
    *(uint8_t*)0x7fff001fee1e = t541;
    *(uint8_t*)0x7fff001fee1d = t542;
    *(uint8_t*)0x7fff001fee1c = t543;
    *(uint8_t*)0x7fff001fee1b = t544;
    *(uint8_t*)0x7fff001fee1a = t545;
    *(uint8_t*)0x7fff001fee19 = t546;
    *(uint64_t*)0x7fff001fee18 = v14040;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v14399;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t547;
    *(uint8_t*)0x7fff001fef26 = t548;
    *(uint8_t*)0x7fff001fef25 = t549;
    *(uint8_t*)0x7fff001fef24 = t550;
    *(uint8_t*)0x7fff001fef23 = t551;
    *(uint8_t*)0x7fff001fef22 = t552;
    *(uint8_t*)0x7fff001fef21 = t553;
    *(uint64_t*)0x7fff001fef20 = v14020;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v14415;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t554;
    *(uint8_t*)0x7fff001fef36 = t555;
    *(uint8_t*)0x7fff001fef35 = t556;
    *(uint8_t*)0x7fff001fef34 = t557;
    *(uint8_t*)0x7fff001fef33 = t558;
    *(uint8_t*)0x7fff001fef32 = t559;
    *(uint8_t*)0x7fff001fef31 = t560;
    *(uint64_t*)0x7fff001fef30 = v14024;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = t561;
    *(uint8_t*)0x7fff001fef3e = t562;
    *(uint8_t*)0x7fff001fef3d = t563;
    *(uint8_t*)0x7fff001fef3c = t564;
    *(uint8_t*)0x7fff001fef3b = t565;
    *(uint8_t*)0x7fff001fef3a = t566;
    *(uint8_t*)0x7fff001fef39 = t567;
    *(uint64_t*)0x7fff001fef38 = v14026;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v14028;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t568;
    *(uint8_t*)0x7fff001fef5e = t569;
    *(uint8_t*)0x7fff001fef5d = t570;
    *(uint8_t*)0x7fff001fef5c = t571;
    *(uint8_t*)0x7fff001fef5b = t572;
    *(uint8_t*)0x7fff001fef5a = t573;
    *(uint8_t*)0x7fff001fef59 = t574;
    *(uint64_t*)0x7fff001fef58 = v14032;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14034;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t575;
    *(uint8_t*)0x7fff001fef8e = t576;
    *(uint8_t*)0x7fff001fef8d = t577;
    *(uint8_t*)0x7fff001fef8c = t578;
    *(uint8_t*)0x7fff001fef8b = t579;
    *(uint8_t*)0x7fff001fef8a = t580;
    *(uint8_t*)0x7fff001fef89 = t581;
    *(uint64_t*)0x7fff001fef88 = v14412;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t582;
    *(uint8_t*)0x7fff001fef96 = t583;
    *(uint8_t*)0x7fff001fef95 = t584;
    *(uint8_t*)0x7fff001fef94 = t585;
    *(uint8_t*)0x7fff001fef93 = t586;
    *(uint8_t*)0x7fff001fef92 = t587;
    *(uint8_t*)0x7fff001fef91 = t588;
    *(uint64_t*)0x7fff001fef90 = v14042;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefaf = t589;
    *(uint8_t*)0x7fff001fefae = t590;
    *(uint8_t*)0x7fff001fefad = t591;
    *(uint8_t*)0x7fff001fefac = t592;
    *(uint8_t*)0x7fff001fefab = t593;
    *(uint8_t*)0x7fff001fefaa = t594;
    *(uint8_t*)0x7fff001fefa9 = t595;
    *(uint64_t*)0x7fff001fefa8 = v14046;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x140404a7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v14686;

    // 0x14149ad43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v14719;

    // 0x14149ad54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v14740;

    // 0x141771f35: push rbp
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v14032;

    // 0x141771f44: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed70 = v14801;

    // 0x141771f50: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee00 = v14814;

    // 0x141771f59: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed18 = v14827;

    // 0x141771f65: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed17 = t596;
    *(uint8_t*)0x7fff001fed16 = t597;
    *(uint8_t*)0x7fff001fed15 = t598;
    *(uint8_t*)0x7fff001fed14 = t599;
    *(uint8_t*)0x7fff001fed13 = t600;
    *(uint8_t*)0x7fff001fed12 = t601;
    *(uint8_t*)0x7fff001fed11 = t602;
    *(uint64_t*)0x7fff001fed10 = v14840;

    // 0x141771f74: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedb7 = t603;
    *(uint8_t*)0x7fff001fedb6 = t604;
    *(uint8_t*)0x7fff001fedb5 = t605;
    *(uint8_t*)0x7fff001fedb4 = t606;
    *(uint8_t*)0x7fff001fedb3 = t607;
    *(uint8_t*)0x7fff001fedb2 = t608;
    *(uint8_t*)0x7fff001fedb1 = t609;
    *(uint64_t*)0x7fff001fedb0 = v14853;

    // 0x141771fa1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x15f17cb4b499e0f0;

    // 0x141771fec: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v14682;

    // 0x141771ffb: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed68 = v14980;

    // 0x14177200a: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed20 = v14993;

    // 0x141772019: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed28 = v15006;

    // 0x141772028: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed88 = v15019;

    // 0x141772037: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecef = t610;
    *(uint8_t*)0x7fff001fecee = t611;
    *(uint8_t*)0x7fff001feced = t612;
    *(uint8_t*)0x7fff001fecec = t613;
    *(uint8_t*)0x7fff001feceb = t614;
    *(uint8_t*)0x7fff001fecea = t615;
    *(uint8_t*)0x7fff001fece9 = t616;
    *(uint64_t*)0x7fff001fece8 = v15032;

    // 0x141772046: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fece7 = t617;
    *(uint8_t*)0x7fff001fece6 = t618;
    *(uint8_t*)0x7fff001fece5 = t619;
    *(uint8_t*)0x7fff001fece4 = t620;
    *(uint8_t*)0x7fff001fece3 = t621;
    *(uint8_t*)0x7fff001fece2 = t622;
    *(uint8_t*)0x7fff001fece1 = t623;
    *(uint64_t*)0x7fff001fece0 = v15045;

    // 0x141772055: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fecf7 = t624;
    *(uint8_t*)0x7fff001fecf6 = t625;
    *(uint8_t*)0x7fff001fecf5 = t626;
    *(uint8_t*)0x7fff001fecf4 = t627;
    *(uint8_t*)0x7fff001fecf3 = t628;
    *(uint8_t*)0x7fff001fecf2 = t629;
    *(uint8_t*)0x7fff001fecf1 = t630;
    *(uint64_t*)0x7fff001fecf0 = v15058;

    // 0x141772064: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed7f = t631;
    *(uint8_t*)0x7fff001fed7e = t632;
    *(uint8_t*)0x7fff001fed7d = t633;
    *(uint8_t*)0x7fff001fed7c = t634;
    *(uint8_t*)0x7fff001fed7b = t635;
    *(uint8_t*)0x7fff001fed7a = t636;
    *(uint8_t*)0x7fff001fed79 = t637;
    *(uint64_t*)0x7fff001fed78 = v15071;

    // 0x141772073: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecdf = t638;
    *(uint8_t*)0x7fff001fecde = t639;
    *(uint8_t*)0x7fff001fecdd = t640;
    *(uint8_t*)0x7fff001fecdc = t641;
    *(uint8_t*)0x7fff001fecdb = t642;
    *(uint8_t*)0x7fff001fecda = t643;
    *(uint8_t*)0x7fff001fecd9 = t644;
    *(uint64_t*)0x7fff001fecd8 = v15084;

    // 0x141772084: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fecc0 = v14961;

    // 0x1417720f9: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fecf8 = v15214;

    // 0x141772138: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed07 = 0xcd;
    *(uint8_t*)0x7fff001fed06 = 0x44;
    *(uint8_t*)0x7fff001fed05 = 0x7c;
    *(uint8_t*)0x7fff001fed04 = 0xdd;
    *(uint8_t*)0x7fff001fed03 = 0x32;
    *(uint8_t*)0x7fff001fed02 = 0x6b;
    *(uint8_t*)0x7fff001fed01 = 0xa6;
    *(uint64_t*)0x7fff001fed00 = v15278;

    // 0x141772177: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed08 = v15342;

    // 0x1417721b6: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v15406;

    // 0x1417721f5: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed40 = v15470;

    // 0x141772234: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed30 = v15534;

    // 0x141772265: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001fed90 = v14932;

    // 0x141772276: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe137417973cf2c05;

    // 0x141772289: cmp r9, r8
    *(bytes<0>*)<sym> = 0xe137417973cf2c06;

    // 0x141772292: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedc8 = v15626;

    // 0x1417722ca: cmp rax, r8
    *(bytes<0>*)<sym> = 0xc9b53adfbe57f458;

    // 0x1417722d1: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedb8 = v15699;

    // 0x141772303: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fedd0 = v15650;

    // 0x14177230a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee10 = v15781;

    // 0x1417723ff: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14177243d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc64cdd507894c0ec;

    // 0x141772443: mov dword ptr [rbp - 0x74], ecx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x141772466: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee08 = v16184;

    // 0x14177248c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee10 = v16266;

    // 0x1417724d0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fedd8 = v16365;

    // 0x1417724f5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fede0 = v16403;

    // 0x1417725aa: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedc0 = v15766;

    // 0x14177261f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc3b581ddd425d25e;

    // 0x141772699: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v16898;

    // 0x1417726aa: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed50 = v16826;

    // 0x1417726c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1c231269e32cded0;

    // 0x141772706: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4f3cde2ab3a1cb42;

    // 0x14177274a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbb85d549aa0996b9;

    // 0x141772781: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed5f = 0x24;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xc2;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0xf5;
    *(uint8_t*)0x7fff001fed5a = 0xe;
    *(uint8_t*)0x7fff001fed59 = 0xa;
    *(uint64_t*)0x7fff001fed58 = v17161;

    // 0x1417727ae: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed80 = v17223;

    // 0x141772838: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001feda0 = v17382;

    // 0x141772850: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf54a0b50494d6e66;

    // 0x141772892: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfc8463f456d942d9;

    // 0x1417728db: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x40c973d6262232e1;

    // 0x14177291c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed60 = v17648;

    // 0x141772926: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fedf0 = v17380;

    // 0x141772930: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fede8 = v17399;

    // 0x1417729a9: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001fed98 = v17824;

    // 0x1417729d5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee08 = v17877;

    // 0x1417729ea: cmp r8, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x1417729f1: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee1f = t646;
    *(uint8_t*)0x7fff001fee1f = t646;

    // 0x141772a33: cmp r15, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x141772a48: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee10 = v17998;

    // 0x141772a86: mov qword ptr [rcx + r14], r12
    *(uint64_t*)0x7fff001fecc0 = v18057;

    // 0x141772aa7: cmp r15, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x141772b23: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fedd8 = v18262;

    // 0x141772b55: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedf0 = v18297;

    // 0x141772b9c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fede0 = v18260;

    // 0x141772baa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee00 = v18416;

    // 0x141772bbb: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fede8 = v18438;

    // 0x141772bc6: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee38 = v18270;

    // 0x141772bca: mov qword ptr [r12 + 8], rcx
    *(uint64_t*)0x7fff001fee40 = v18460;

    // 0x141772bf6: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee80 = v18536;

    // 0x141772c10: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee8f = t649;
    *(uint8_t*)0x7fff001fee8e = t650;
    *(uint8_t*)0x7fff001fee8d = t651;
    *(uint8_t*)0x7fff001fee8c = t652;
    *(uint8_t*)0x7fff001fee8b = t653;
    *(uint8_t*)0x7fff001fee8a = t654;
    *(uint8_t*)0x7fff001fee89 = t655;
    *(uint64_t*)0x7fff001fee88 = v18571;

    // 0x141772c2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint8_t*)0x7fff001fedb1 = t662;
    *(uint64_t*)0x7fff001fedb0 = v18606;

    // 0x141772cc7: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feec7 = t663;
    *(uint8_t*)0x7fff001feec6 = t664;
    *(uint8_t*)0x7fff001feec5 = t665;
    *(uint8_t*)0x7fff001feec4 = t666;
    *(uint8_t*)0x7fff001feec3 = t667;
    *(uint8_t*)0x7fff001feec2 = t668;
    *(uint8_t*)0x7fff001feec1 = t669;
    *(uint64_t*)0x7fff001feec0 = v18848;

    // 0x141772ccf: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v18840;

    // 0x141772cd7: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v18832;

    // 0x141772ce6: imul eax, edx, 0xeb94a415
    *(bytes<0>*)<sym> = t670;

    // 0x141772cfd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef2f = t671;
    *(uint8_t*)0x7fff001fef2e = t672;
    *(uint8_t*)0x7fff001fef2d = t673;
    *(uint8_t*)0x7fff001fef2c = t674;
    *(uint8_t*)0x7fff001fef2b = t675;
    *(uint8_t*)0x7fff001fef2a = t676;
    *(uint8_t*)0x7fff001fef29 = t677;
    *(uint64_t*)0x7fff001fef28 = v18904;

    // 0x141772d1d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t678;
    *(uint8_t*)0x7fff001fef36 = t679;
    *(uint8_t*)0x7fff001fef35 = t680;
    *(uint8_t*)0x7fff001fef34 = t681;
    *(uint8_t*)0x7fff001fef33 = t682;
    *(uint8_t*)0x7fff001fef32 = t683;
    *(uint8_t*)0x7fff001fef31 = t684;
    *(uint64_t*)0x7fff001fef30 = v18939;

    // 0x141772d3d: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef5f = t685;
    *(uint8_t*)0x7fff001fef5e = t686;
    *(uint8_t*)0x7fff001fef5d = t687;
    *(uint8_t*)0x7fff001fef5c = t688;
    *(uint8_t*)0x7fff001fef5b = t689;
    *(uint8_t*)0x7fff001fef5a = t690;
    *(uint8_t*)0x7fff001fef59 = t691;
    *(uint64_t*)0x7fff001fef58 = v18974;

    // 0x141772d59: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef8f = t692;
    *(uint8_t*)0x7fff001fef8e = t693;
    *(uint8_t*)0x7fff001fef8d = t694;
    *(uint8_t*)0x7fff001fef8c = t695;
    *(uint8_t*)0x7fff001fef8b = t696;
    *(uint8_t*)0x7fff001fef8a = t697;
    *(uint8_t*)0x7fff001fef89 = t698;
    *(uint64_t*)0x7fff001fef88 = v19009;

    // 0x141772d79: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef97 = t699;
    *(uint8_t*)0x7fff001fef96 = t700;
    *(uint8_t*)0x7fff001fef95 = t701;
    *(uint8_t*)0x7fff001fef94 = t702;
    *(uint8_t*)0x7fff001fef93 = t703;
    *(uint8_t*)0x7fff001fef92 = t704;
    *(uint8_t*)0x7fff001fef91 = t705;
    *(uint64_t*)0x7fff001fef90 = v19044;

    // 0x141772e35: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefaf = t706;
    *(uint8_t*)0x7fff001fefae = t707;
    *(uint8_t*)0x7fff001fefad = t708;
    *(uint8_t*)0x7fff001fefac = t709;
    *(uint8_t*)0x7fff001fefab = t710;
    *(uint8_t*)0x7fff001fefaa = t711;
    *(uint8_t*)0x7fff001fefa9 = t712;
    *(uint64_t*)0x7fff001fefa8 = v19216;

    // 0x141772eab: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd0 = v19365;

    // 0x141772f21: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefd8 = v19485;

    // 0x141772f30: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe0 = v19504;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v19647;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0xb6a5e8c3c4979e2b;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v14193;
    *(uint8_t*)0x7fff001fedbe = v14194;
    *(uint8_t*)0x7fff001fedbd = v14195;
    *(uint8_t*)0x7fff001fedbc = v14196;
    *(uint8_t*)0x7fff001fedbb = v14197;
    *(uint8_t*)0x7fff001fedba = v14198;
    *(uint8_t*)0x7fff001fedb9 = v14199;
    *(uint8_t*)0x7fff001fedb7 = v18580;
    *(uint8_t*)0x7fff001fedb6 = v18581;
    *(uint8_t*)0x7fff001fedb5 = v18582;
    *(uint8_t*)0x7fff001fedb4 = v18583;
    *(uint8_t*)0x7fff001fedb3 = v18584;
    *(uint8_t*)0x7fff001fedb2 = v18585;
    *(uint8_t*)0x7fff001fedb1 = v18586;
    *(uint128_t*)0x7fff001fedb0 = v19870;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t714;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v18851;
    *(uint8_t*)0x7fff001fedee = v18852;
    *(uint8_t*)0x7fff001feded = v18853;
    *(uint8_t*)0x7fff001fedec = v18854;
    *(uint8_t*)0x7fff001fedeb = v18855;
    *(uint8_t*)0x7fff001fedea = v18856;
    *(uint8_t*)0x7fff001fede9 = v18857;
    *(uint8_t*)0x7fff001fede7 = v14223;
    *(uint8_t*)0x7fff001fede6 = v14224;
    *(uint8_t*)0x7fff001fede5 = v14225;
    *(uint8_t*)0x7fff001fede4 = v14226;
    *(uint8_t*)0x7fff001fede3 = v14227;
    *(uint8_t*)0x7fff001fede2 = v14228;
    *(uint8_t*)0x7fff001fede1 = v14229;
    *(uint128_t*)0x7fff001fede0 = v19985;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fedf0 = 0x16;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint128_t*)0x7fff001fee20 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v14459;
    *(uint8_t*)0x7fff001fee4e = v14460;
    *(uint8_t*)0x7fff001fee4d = v14461;
    *(uint8_t*)0x7fff001fee4c = v14462;
    *(uint8_t*)0x7fff001fee4b = v14463;
    *(uint8_t*)0x7fff001fee4a = v14464;
    *(uint8_t*)0x7fff001fee49 = v14465;
    *(uint8_t*)0x7fff001fee47 = v18862;
    *(uint8_t*)0x7fff001fee46 = v18863;
    *(uint8_t*)0x7fff001fee45 = v18864;
    *(uint8_t*)0x7fff001fee44 = v18865;
    *(uint8_t*)0x7fff001fee43 = v18866;
    *(uint8_t*)0x7fff001fee42 = v18867;
    *(uint8_t*)0x7fff001fee41 = v18868;
    *(uint128_t*)0x7fff001fee40 = v20214;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t716;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v18948;
    *(uint8_t*)0x7fff001fee5e = v18949;
    *(uint8_t*)0x7fff001fee5d = v18950;
    *(uint8_t*)0x7fff001fee5c = v18951;
    *(uint8_t*)0x7fff001fee5b = v18952;
    *(uint8_t*)0x7fff001fee5a = v18953;
    *(uint8_t*)0x7fff001fee59 = v18954;
    *(uint8_t*)0x7fff001fee57 = v18913;
    *(uint8_t*)0x7fff001fee56 = v18914;
    *(uint8_t*)0x7fff001fee55 = v18915;
    *(uint8_t*)0x7fff001fee54 = v18916;
    *(uint8_t*)0x7fff001fee53 = v18917;
    *(uint8_t*)0x7fff001fee52 = v18918;
    *(uint8_t*)0x7fff001fee51 = v18919;
    *(uint128_t*)0x7fff001fee50 = v20253;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v14503;
    *(uint8_t*)0x7fff001fee6e = v14504;
    *(uint8_t*)0x7fff001fee6d = v14505;
    *(uint8_t*)0x7fff001fee6c = v14506;
    *(uint8_t*)0x7fff001fee6b = v14507;
    *(uint8_t*)0x7fff001fee6a = v14508;
    *(uint8_t*)0x7fff001fee69 = v14509;
    *(uint8_t*)0x7fff001fee67 = v14492;
    *(uint8_t*)0x7fff001fee66 = v14493;
    *(uint8_t*)0x7fff001fee65 = v14494;
    *(uint8_t*)0x7fff001fee64 = v14495;
    *(uint8_t*)0x7fff001fee63 = v14496;
    *(uint8_t*)0x7fff001fee62 = v14497;
    *(uint8_t*)0x7fff001fee61 = v14498;
    *(uint128_t*)0x7fff001fee60 = v20292;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t718;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v14544;
    *(uint8_t*)0x7fff001fee8e = v14545;
    *(uint8_t*)0x7fff001fee8d = v14546;
    *(uint8_t*)0x7fff001fee8c = v14547;
    *(uint8_t*)0x7fff001fee8b = v14548;
    *(uint8_t*)0x7fff001fee8a = v14549;
    *(uint8_t*)0x7fff001fee89 = v14550;
    *(uint8_t*)0x7fff001fee87 = v18983;
    *(uint8_t*)0x7fff001fee86 = v18984;
    *(uint8_t*)0x7fff001fee85 = v18985;
    *(uint8_t*)0x7fff001fee84 = v18986;
    *(uint8_t*)0x7fff001fee83 = v18987;
    *(uint8_t*)0x7fff001fee82 = v18988;
    *(uint8_t*)0x7fff001fee81 = v18989;
    *(uint128_t*)0x7fff001fee80 = v20369;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v19053;
    *(uint8_t*)0x7fff001feebe = v19054;
    *(uint8_t*)0x7fff001feebd = v19055;
    *(uint8_t*)0x7fff001feebc = v19056;
    *(uint8_t*)0x7fff001feebb = v19057;
    *(uint8_t*)0x7fff001feeba = v19058;
    *(uint8_t*)0x7fff001feeb9 = v19059;
    *(uint8_t*)0x7fff001feeb7 = v19018;
    *(uint8_t*)0x7fff001feeb6 = v19019;
    *(uint8_t*)0x7fff001feeb5 = v19020;
    *(uint8_t*)0x7fff001feeb4 = v19021;
    *(uint8_t*)0x7fff001feeb3 = v19022;
    *(uint8_t*)0x7fff001feeb2 = v19023;
    *(uint8_t*)0x7fff001feeb1 = v19024;
    *(uint128_t*)0x7fff001feeb0 = v20484;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v14653;
    *(uint8_t*)0x7fff001feede = v14654;
    *(uint8_t*)0x7fff001feedd = v14655;
    *(uint8_t*)0x7fff001feedc = v14656;
    *(uint8_t*)0x7fff001feedb = v14657;
    *(uint8_t*)0x7fff001feeda = v14658;
    *(uint8_t*)0x7fff001feed9 = v14659;
    *(uint8_t*)0x7fff001feed7 = v19225;
    *(uint8_t*)0x7fff001feed6 = v19226;
    *(uint8_t*)0x7fff001feed5 = v19227;
    *(uint8_t*)0x7fff001feed4 = v19228;
    *(uint8_t*)0x7fff001feed3 = v19229;
    *(uint8_t*)0x7fff001feed2 = v19230;
    *(uint8_t*)0x7fff001feed1 = v19231;
    *(uint128_t*)0x7fff001feed0 = v20561;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0xffffffffffffff280000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14275110b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0xc8;
    *(uint8_t*)0x7fff001fed65 = 0xb3;
    *(uint8_t*)0x7fff001fed64 = 0x12;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0xb;
    *(uint8_t*)0x7fff001fed61 = 0xe3;
    *(uint64_t*)0x7fff001fed60 = v20699;

    // 0x14275111c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001feeff = 0xf3;
    *(uint8_t*)0x7fff001feefe = 0x64;
    *(uint8_t*)0x7fff001feefd = 0xad;
    *(uint8_t*)0x7fff001feefc = 0x9a;
    *(uint8_t*)0x7fff001feefb = 0xbf;
    *(uint8_t*)0x7fff001feefa = 0xea;
    *(uint8_t*)0x7fff001feef9 = 0x30;
    *(uint64_t*)0x7fff001feef8 = v20720;

    // 0x141b1a545: push rbp
    *(uint8_t*)0x7fff001fed57 = t721;
    *(uint8_t*)0x7fff001fed56 = t722;
    *(uint8_t*)0x7fff001fed55 = t723;
    *(uint8_t*)0x7fff001fed54 = t724;
    *(uint8_t*)0x7fff001fed53 = t725;
    *(uint8_t*)0x7fff001fed52 = t726;
    *(uint8_t*)0x7fff001fed51 = t727;
    *(uint64_t*)0x7fff001fed50 = v19643;

    // 0x141b1a557: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fecc7 = 0x58;
    *(uint8_t*)0x7fff001fecc6 = 0xc8;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x12;
    *(uint8_t*)0x7fff001fecc3 = 0xcd;
    *(uint8_t*)0x7fff001fecc2 = 0xb;
    *(uint8_t*)0x7fff001fecc1 = 0xe3;
    *(uint64_t*)0x7fff001fecc0 = v20783;

    // 0x141b1a563: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v20796;

    // 0x141b1a56f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v20809;

    // 0x141b1a57b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v20822;

    // 0x141b1a587: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fed38 = v20835;

    // 0x141b1a59d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x349ad51aaef09ecf;

    // 0x141b1a5b0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x349ad51aaef09ed0;

    // 0x141b1a5dd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xed;
    *(uint64_t*)0x7fff001fec80 = v20781;

    // 0x141b1a5e8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fecff = t728;
    *(uint8_t*)0x7fff001fecfe = t729;
    *(uint8_t*)0x7fff001fecfd = t730;
    *(uint8_t*)0x7fff001fecfc = t731;
    *(uint8_t*)0x7fff001fecfb = t732;
    *(uint8_t*)0x7fff001fecfa = t733;
    *(uint8_t*)0x7fff001fecf9 = t734;
    *(uint64_t*)0x7fff001fecf8 = v20931;

    // 0x141b1a5fe: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fec27 = t735;
    *(uint8_t*)0x7fff001fec26 = t736;
    *(uint8_t*)0x7fff001fec25 = t737;
    *(uint8_t*)0x7fff001fec24 = t738;
    *(uint8_t*)0x7fff001fec23 = t739;
    *(uint8_t*)0x7fff001fec22 = t740;
    *(uint8_t*)0x7fff001fec21 = t741;
    *(uint64_t*)0x7fff001fec20 = v20950;

    // 0x141b1a60c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v20963;

    // 0x141b1a61a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fed1f = t742;
    *(uint8_t*)0x7fff001fed1e = t743;
    *(uint8_t*)0x7fff001fed1d = t744;
    *(uint8_t*)0x7fff001fed1c = t745;
    *(uint8_t*)0x7fff001fed1b = t746;
    *(uint8_t*)0x7fff001fed1a = t747;
    *(uint8_t*)0x7fff001fed19 = t748;
    *(uint64_t*)0x7fff001fed18 = v20976;

    // 0x141b1a625: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fed37 = t749;
    *(uint8_t*)0x7fff001fed36 = t750;
    *(uint8_t*)0x7fff001fed35 = t751;
    *(uint8_t*)0x7fff001fed34 = t752;
    *(uint8_t*)0x7fff001fed33 = t753;
    *(uint8_t*)0x7fff001fed32 = t754;
    *(uint8_t*)0x7fff001fed31 = t755;
    *(uint64_t*)0x7fff001fed30 = v20989;

    // 0x141b1a630: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fec17 = t756;
    *(uint8_t*)0x7fff001fec16 = t757;
    *(uint8_t*)0x7fff001fec15 = t758;
    *(uint8_t*)0x7fff001fec14 = t759;
    *(uint8_t*)0x7fff001fec13 = t760;
    *(uint8_t*)0x7fff001fec12 = t761;
    *(uint8_t*)0x7fff001fec11 = t762;
    *(uint64_t*)0x7fff001fec10 = v21002;

    // 0x141b1a63e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fed27 = t763;
    *(uint8_t*)0x7fff001fed26 = t764;
    *(uint8_t*)0x7fff001fed25 = t765;
    *(uint8_t*)0x7fff001fed24 = t766;
    *(uint8_t*)0x7fff001fed23 = t767;
    *(uint8_t*)0x7fff001fed22 = t768;
    *(uint8_t*)0x7fff001fed21 = t769;
    *(uint64_t*)0x7fff001fed20 = v21015;

    // 0x141b1a649: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fec0f = t770;
    *(uint8_t*)0x7fff001fec0e = t771;
    *(uint8_t*)0x7fff001fec0d = t772;
    *(uint8_t*)0x7fff001fec0c = t773;
    *(uint8_t*)0x7fff001fec0b = t774;
    *(uint8_t*)0x7fff001fec0a = t775;
    *(uint8_t*)0x7fff001fec09 = t776;
    *(uint64_t*)0x7fff001fec08 = v21028;

    // 0x141b1a657: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fec07 = t777;
    *(uint8_t*)0x7fff001fec06 = t778;
    *(uint8_t*)0x7fff001fec05 = t779;
    *(uint8_t*)0x7fff001fec04 = t780;
    *(uint8_t*)0x7fff001fec03 = t781;
    *(uint8_t*)0x7fff001fec02 = t782;
    *(uint8_t*)0x7fff001fec01 = t783;
    *(uint64_t*)0x7fff001fec00 = v21041;

    // 0x141b1a665: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fecf7 = t784;
    *(uint8_t*)0x7fff001fecf6 = t785;
    *(uint8_t*)0x7fff001fecf5 = t786;
    *(uint8_t*)0x7fff001fecf4 = t787;
    *(uint8_t*)0x7fff001fecf3 = t788;
    *(uint8_t*)0x7fff001fecf2 = t789;
    *(uint8_t*)0x7fff001fecf1 = t790;
    *(uint64_t*)0x7fff001fecf0 = v21054;

    // 0x141b1a670: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001febff = t791;
    *(uint8_t*)0x7fff001febfe = t792;
    *(uint8_t*)0x7fff001febfd = t793;
    *(uint8_t*)0x7fff001febfc = t794;
    *(uint8_t*)0x7fff001febfb = t795;
    *(uint8_t*)0x7fff001febfa = t796;
    *(uint8_t*)0x7fff001febf9 = t797;
    *(uint64_t*)0x7fff001febf8 = v21067;

    // 0x141b1a677: mov qword ptr [rsi + r12], r14
    *(uint8_t*)0x7fff001feff7 = t763;
    *(uint8_t*)0x7fff001feff6 = t764;
    *(uint8_t*)0x7fff001feff5 = t765;
    *(uint8_t*)0x7fff001feff4 = t766;
    *(uint8_t*)0x7fff001feff3 = t767;
    *(uint8_t*)0x7fff001feff2 = t768;
    *(uint8_t*)0x7fff001feff1 = t769;
    *(uint64_t*)0x7fff001feff0 = v21015;

    // 0x141b1a69c: mov qword ptr [rsi + r12], rax
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v20931;

    // 0x141b1a6c1: mov qword ptr [rsi + r12], r15
    *(uint8_t*)0x7fff001fefe7 = t756;
    *(uint8_t*)0x7fff001fefe6 = t757;
    *(uint8_t*)0x7fff001fefe5 = t758;
    *(uint8_t*)0x7fff001fefe4 = t759;
    *(uint8_t*)0x7fff001fefe3 = t760;
    *(uint8_t*)0x7fff001fefe2 = t761;
    *(uint8_t*)0x7fff001fefe1 = t762;
    *(uint64_t*)0x7fff001fefe0 = v21002;

    // 0x141b1a6ea: mov qword ptr [rsi + r12], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v21206;

    // 0x141b1a70f: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fefd7 = t735;
    *(uint8_t*)0x7fff001fefd6 = t736;
    *(uint8_t*)0x7fff001fefd5 = t737;
    *(uint8_t*)0x7fff001fefd4 = t738;
    *(uint8_t*)0x7fff001fefd3 = t739;
    *(uint8_t*)0x7fff001fefd2 = t740;
    *(uint8_t*)0x7fff001fefd1 = t741;
    *(uint64_t*)0x7fff001fefd0 = v20950;

    // 0x141b1a734: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001fefcf = t784;
    *(uint8_t*)0x7fff001fefce = t785;
    *(uint8_t*)0x7fff001fefcd = t786;
    *(uint8_t*)0x7fff001fefcc = t787;
    *(uint8_t*)0x7fff001fefcb = t788;
    *(uint8_t*)0x7fff001fefca = t789;
    *(uint8_t*)0x7fff001fefc9 = t790;
    *(uint64_t*)0x7fff001fefc8 = v21054;

    // 0x141b1a759: mov qword ptr [rsi + r12], r10
    *(uint8_t*)0x7fff001fefc7 = t770;
    *(uint8_t*)0x7fff001fefc6 = t771;
    *(uint8_t*)0x7fff001fefc5 = t772;
    *(uint8_t*)0x7fff001fefc4 = t773;
    *(uint8_t*)0x7fff001fefc3 = t774;
    *(uint8_t*)0x7fff001fefc2 = t775;
    *(uint8_t*)0x7fff001fefc1 = t776;
    *(uint64_t*)0x7fff001fefc0 = v21028;

    // 0x141b1a77e: mov qword ptr [rsi + r12], r11
    *(uint8_t*)0x7fff001fefbf = t777;
    *(uint8_t*)0x7fff001fefbe = t778;
    *(uint8_t*)0x7fff001fefbd = t779;
    *(uint8_t*)0x7fff001fefbc = t780;
    *(uint8_t*)0x7fff001fefbb = t781;
    *(uint8_t*)0x7fff001fefba = t782;
    *(uint8_t*)0x7fff001fefb9 = t783;
    *(uint64_t*)0x7fff001fefb8 = v21041;

    // 0x141b1a7a6: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x141b1a7e7: mov qword ptr [rdi + r12], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0xe;
    *(uint8_t*)0x7fff001fef9a = 0xac;
    *(uint8_t*)0x7fff001fef99 = 0x85;
    *(uint64_t*)0x7fff001fef98 = v21450;

    // 0x141b1a81f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xef;
    *(uint64_t*)0x7fff001fec28 = v21543;

    // 0x141b1a82a: mov qword ptr [r10 + r12], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v21543;

    // 0x141b1a866: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb65e76c122870b09;

    // 0x141b1a869: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fed4f = 0x0;

    // 0x141b1a87a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb65e76c122870b0a;

    // 0x141b1a8cf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21747;

    // 0x141b1a8f1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xeb;
    *(uint64_t*)0x7fff001fed08 = v21776;

    // 0x141b1a902: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9a7574b02007b744;

    // 0x141b1a909: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fed40 = v21808;

    // 0x141b1a941: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fec47 = 0x96;
    *(uint8_t*)0x7fff001fec46 = 0x9;
    *(uint8_t*)0x7fff001fec45 = 0xb4;
    *(uint8_t*)0x7fff001fec44 = 0x99;
    *(uint8_t*)0x7fff001fec43 = 0xaf;
    *(uint8_t*)0x7fff001fec42 = 0x60;
    *(uint8_t*)0x7fff001fec41 = 0xce;
    *(uint64_t*)0x7fff001fec40 = v21869;

    // 0x141b1a95c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21418;

    // 0x141b1a960: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fec4f = 0x69;
    *(uint8_t*)0x7fff001fec4e = 0xf6;
    *(uint8_t*)0x7fff001fec4d = 0xcb;
    *(uint8_t*)0x7fff001fec4c = 0x65;
    *(uint8_t*)0x7fff001fec4b = 0x50;
    *(uint8_t*)0x7fff001fec4a = 0xbf;
    *(uint8_t*)0x7fff001fec49 = 0x20;
    *(uint64_t*)0x7fff001fec48 = v21906;

    // 0x141b1a9a2: adc edx, esi
    *(bytes<0>*)<sym> = t798;

    // 0x141b1a9c8: and edx, 3
    *(bytes<0>*)<sym> = t799;

    // 0x141b1a9d2: shl edx, 0x19
    *(bytes<0>*)<sym> = t800;

    // 0x141b1a9d5: or edx, r10d
    *(bytes<0>*)<sym> = t801;

    // 0x141b1a9e9: and eax, 0x1c8aa1b
    *(bytes<0>*)<sym> = t802;

    // 0x141b1a9ee: cmp rdi, rsi
    *(bytes<0>*)<sym> = t803;

    // 0x141b1a9f1: adc edx, 0
    *(bytes<0>*)<sym> = t804;

    // 0x141b1a9f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x141b1a9fa: sbb edx, eax
    *(bytes<0>*)<sym> = t806;

    // 0x141b1a9fc: add edx, 0xe4550d
    *(bytes<0>*)<sym> = t807;

    // 0x141b1aa22: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fec67 = t808;
    *(uint8_t*)0x7fff001fec66 = t809;
    *(uint8_t*)0x7fff001fec65 = t810;
    *(uint8_t*)0x7fff001fec64 = t811;
    *(uint8_t*)0x7fff001fec63 = t812;
    *(uint8_t*)0x7fff001fec62 = t813;
    *(uint8_t*)0x7fff001fec61 = t814;
    *(uint64_t*)0x7fff001fec60 = v22132;

    // 0x141b1aad7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22244;

    // 0x141b1ab14: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fec8f = t815;
    *(uint8_t*)0x7fff001fec8e = t816;
    *(uint8_t*)0x7fff001fec8d = t817;
    *(uint8_t*)0x7fff001fec8c = t818;
    *(uint8_t*)0x7fff001fec8b = t819;
    *(uint8_t*)0x7fff001fec8a = t820;
    *(uint8_t*)0x7fff001fec89 = t821;
    *(uint64_t*)0x7fff001fec88 = v22442;

    // 0x141b1ab1e: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fec3f = 0x95;
    *(uint8_t*)0x7fff001fec3e = 0x39;
    *(uint8_t*)0x7fff001fec3d = 0x75;
    *(uint8_t*)0x7fff001fec3c = 0x78;
    *(uint8_t*)0x7fff001fec3b = 0xcf;
    *(uint8_t*)0x7fff001fec3a = 0xfd;
    *(uint8_t*)0x7fff001fec39 = 0x16;
    *(uint64_t*)0x7fff001fec38 = v22461;

    // 0x141b1ab76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19b93b98eb159931;

    // 0x141b1abab: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22626;

    // 0x141b1abf5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fec6f = t822;
    *(uint8_t*)0x7fff001fec6e = t823;
    *(uint8_t*)0x7fff001fec6d = t824;
    *(uint8_t*)0x7fff001fec6c = t825;
    *(uint8_t*)0x7fff001fec6b = t826;
    *(uint8_t*)0x7fff001fec6a = t827;
    *(uint8_t*)0x7fff001fec69 = t828;
    *(uint64_t*)0x7fff001fec68 = v22715;

    // 0x141b1ac38: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fec77 = t829;
    *(uint8_t*)0x7fff001fec76 = t830;
    *(uint8_t*)0x7fff001fec75 = t831;
    *(uint8_t*)0x7fff001fec74 = t832;
    *(uint8_t*)0x7fff001fec73 = t833;
    *(uint8_t*)0x7fff001fec72 = t834;
    *(uint8_t*)0x7fff001fec71 = t835;
    *(uint64_t*)0x7fff001fec70 = v22795;

    // 0x141b1ac49: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v22819;

    // 0x141b1acb1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fec7f = t836;
    *(uint8_t*)0x7fff001fec7e = t837;
    *(uint8_t*)0x7fff001fec7d = t838;
    *(uint8_t*)0x7fff001fec7c = t839;
    *(uint8_t*)0x7fff001fec7b = t840;
    *(uint8_t*)0x7fff001fec7a = t841;
    *(uint8_t*)0x7fff001fec79 = t842;
    *(uint64_t*)0x7fff001fec78 = v22939;

    // 0x141b1acc1: movzx ecx, r14b
    *(bytes<0>*)<sym> = t843;
    *(bytes<0>*)<sym> = t844;

    // 0x141b1acc5: and edi, ecx
    *(bytes<0>*)<sym> = t845;

    // 0x141b1acca: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fecdf = t846;
    *(uint8_t*)0x7fff001fecde = t847;
    *(uint8_t*)0x7fff001fecdd = t848;
    *(uint8_t*)0x7fff001fecdc = t849;
    *(uint8_t*)0x7fff001fecdb = t850;
    *(uint8_t*)0x7fff001fecda = t851;
    *(uint8_t*)0x7fff001fecd9 = t852;
    *(uint64_t*)0x7fff001fecd8 = v22966;

    // 0x141b1acfd: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fec5f = t853;
    *(uint8_t*)0x7fff001fec5e = t854;
    *(uint8_t*)0x7fff001fec5d = t855;
    *(uint8_t*)0x7fff001fec5c = t856;
    *(uint8_t*)0x7fff001fec5b = t857;
    *(uint8_t*)0x7fff001fec5a = t858;
    *(uint8_t*)0x7fff001fec59 = t859;
    *(uint64_t*)0x7fff001fec58 = v23037;

    // 0x141b1ade9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23307;

    // 0x141b1ae33: cmp r11, rcx
    *(bytes<0>*)<sym> = t860;

    // 0x141b1ae3f: movzx ecx, dl
    *(bytes<0>*)<sym> = t861;
    *(bytes<0>*)<sym> = t862;

    // 0x141b1ae42: and esi, ecx
    *(bytes<0>*)<sym> = t863;

    // 0x141b1ae76: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fec97 = t864;
    *(uint8_t*)0x7fff001fec96 = t865;
    *(uint8_t*)0x7fff001fec95 = t866;
    *(uint8_t*)0x7fff001fec94 = t867;
    *(uint8_t*)0x7fff001fec93 = t868;
    *(uint8_t*)0x7fff001fec92 = t869;
    *(uint8_t*)0x7fff001fec91 = t870;
    *(uint64_t*)0x7fff001fec90 = v23477;

    // 0x141b1af83: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fec9f = t871;
    *(uint8_t*)0x7fff001fec9e = t872;
    *(uint8_t*)0x7fff001fec9d = t873;
    *(uint8_t*)0x7fff001fec9c = t874;
    *(uint8_t*)0x7fff001fec9b = t875;
    *(uint8_t*)0x7fff001fec9a = t876;
    *(uint8_t*)0x7fff001fec99 = t877;
    *(uint64_t*)0x7fff001fec98 = v23424;

    // 0x141b1afaf: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23836;

    // 0x141b1afc2: and ecx, edi
    *(bytes<0>*)<sym> = t878;

    // 0x141b1aff6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fecaf = t879;
    *(uint8_t*)0x7fff001fecae = t880;
    *(uint8_t*)0x7fff001fecad = t881;
    *(uint8_t*)0x7fff001fecac = t882;
    *(uint8_t*)0x7fff001fecab = t883;
    *(uint8_t*)0x7fff001fecaa = t884;
    *(uint8_t*)0x7fff001feca9 = t885;
    *(uint64_t*)0x7fff001feca8 = v23925;
```
