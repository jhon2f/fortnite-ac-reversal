# Devirtualized pseudocode — chain driver_140441560

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140441560` |
| seed | `0x752f85c83517bdf7` |
| insns_emulated | `3855` |
| expected_insns | `1174` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1140 |
| raw mem_writes | 6518 |
| stmts after lifting | 2578 |
| constant-only writes before fold | 1346 |
| constant-only writes after fold  | 1346 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 767 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a40
```

## CSE common sub-expressions

```
    t1 = (v3863 ^ v3861)
    t2 = (v3865 * v3861)
    t3 = (v3876 >> 0x3c)
    t4 = (v3885 >> 0x20)
    t5 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
    t6 = (v3903 ^ v3901)
    t7 = (v3905 * v3901)
    t8 = (v3916 >> 0x3c)
    t9 = (v3925 >> 0x20)
   t10 = (v3927 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t11 = (v3894 ^ v3872)
   t12 = (v3941 * v3861)
   t13 = (v3934 ^ v3912)
   t14 = (v3952 * v3901)
   t15 = (v3948 ^ v3959)
   t16 = (v3970 ^ v3963)
   t17 = (v4005 ^ v3992)
   t18 = (v4007 * v3992)
   t19 = (v4018 >> 0x3c)
   t20 = (v4027 >> 0x20)
   t21 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t22 = (v4036 ^ v4014)
   t23 = (v4043 * v3992)
   t24 = (v4050 ^ v3959)
   t25 = (v4072 ^ v4054)
   t26 = (v4074 | v3979)
   t27 = concat(0x0, ((v4104 == 1) ? 0x1 : 0x0))
   t28 = (v4110 ^ v4108)
   t29 = (v4112 * v4108)
   t30 = (v4123 >> 0x3c)
   t31 = (v4132 >> 0x20)
   t32 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
   t33 = (v4141 ^ v4119)
   t34 = (v4148 * v4108)
   t35 = (v4155 ^ v3959)
   t36 = (v4166 ^ v4159)
   t37 = concat(0x0, ((v4180 == 1) ? 0x1 : 0x0))
   t38 = (v4201 ^ v4199)
   t39 = (v4203 * v4199)
   t40 = (v4214 >> 0x3c)
   t41 = (v4223 >> 0x20)
   t42 = (v4225 >> (zext<64>(extract<7:0>(v4216)) & 0x3f))
   t43 = zext<?>(v4239)
   t44 = (v4232 ^ v4210)
   t45 = (v4258 * v4199)
   t46 = (v4271 ^ v4269)
   t47 = (v4273 * v4269)
   t48 = (v4284 >> 0x3c)
   t49 = (v4293 >> 0x20)
   t50 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t51 = (v4302 ^ v4280)
   t52 = (v4309 * v4269)
   t53 = (v4265 ^ v4316)
   t54 = (v4327 ^ v4320)
   t55 = (v4338 ^ v4336)
   t56 = (v4351 * v4336)
   t57 = (v4362 >> 0x3c)
   t58 = (v4371 >> 0x20)
   t59 = (v4373 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t60 = (v4380 ^ v4358)
   t61 = (v4387 * v4336)
   t62 = (v4394 ^ v4316)
   t63 = (v4418 ^ v4416)
   t64 = (v4420 * v4416)
   t65 = (v4431 >> 0x3c)
   t66 = (v4440 >> 0x20)
   t67 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t68 = (v4456 ^ v4409)
   t69 = (v4458 | v4329)
   t70 = (v4449 ^ v4427)
   t71 = (v4472 * v4416)
   t72 = (v4479 ^ v4316)
   t73 = (v4490 ^ v4483)
   t74 = (v4492 | v4465)
   t75 = concat(0x0, ((v4533 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4735)
   t77 = (v4776 | v4736)
   t78 = (v4993 | v4240)
   t79 = (v5000 | v4966)
   t80 = (v5025 * v5007)
   t81 = (v5031 + v5027)
   t82 = (v5755 * v5768)
   t83 = (v5785 + v5770)
   t84 = (v5806 * v2403)
   t85 = (v6647 ^ v6645)
   t86 = (v6649 * v6645)
   t87 = (v6660 >> 0x3c)
   t88 = (v6669 >> 0x20)
   t89 = (v6671 >> (zext<64>(extract<7:0>(v6662)) & 0x3f))
   t90 = (v6678 ^ v6656)
   t91 = (v6685 * v6645)
   t92 = (v6692 ^ v3959)
   t93 = (v6696 - v6713)
   t94 = (v6725 + v6717)
   t95 = (v6727 * v6735)
   t96 = (v6743 ^ v6741)
   t97 = (v6745 * v6741)
   t98 = (v6756 >> 0x3c)
   t99 = (v6765 >> 0x20)
  t100 = (v6767 >> (zext<64>(extract<7:0>(v6758)) & 0x3f))
  t101 = (v6737 + v6713)
  t102 = (v6774 ^ v6752)
  t103 = (v6789 * v6741)
  t104 = (v6796 ^ v4316)
  t105 = (v6818 - v6781)
  t106 = (v6832 - v6781)
  t107 = (v6834 - v6828)
  t108 = (v6850 + v6842)
  t109 = (v6852 * v4736)
  t110 = (v6911 - v6781)
  t111 = (v6922 - v6828)
  t112 = (v6930 - v6918)
  t113 = (v6946 + v6938)
  t114 = (v6828 + v6918)
  t115 = (v6960 + v6781)
  t116 = (v6962 + v6956)
  t117 = (v7010 - v6964)
  t118 = (v7031 - v6781)
  t119 = (v7038 - v6828)
  t120 = (v7046 - v6918)
  t121 = (v7054 - v6956)
  t122 = (v7082 + v7074)
  t123 = (v6781 + v6320)
  t124 = (v7092 + v6960)
  t125 = (v7100 + v6956)
  t126 = (v7124 + v7116)
  t127 = (v7159 * v7161)
  t128 = (v7169 * v7167)
  t129 = (v7175 * v7161)
  t130 = (v7214 * v7224)
  t131 = (v7171 - v7231)
  t132 = (v7280 + v7287)
  t133 = (v7182 - v7231)
  t134 = (v7309 - v7305)
  t135 = (v7231 + v7163)
  t136 = (v7346 - v7305)
  t137 = (v7287 + v6346)
  t138 = (v7362 - v7305)
  t139 = (v7338 + v7305)
  t140 = (v7317 * v7386)
  t141 = (v7354 - v7388)
  t142 = (v7370 - v7388)
  t143 = (v7378 + v7388)
  t144 = (v7400 - v7418)
  t145 = (v7408 + v7418)
  t146 = (v7438 * v5007)
  t147 = (v7444 + v7440)
  t148 = (v7446 * v6346)
  t149 = (v7495 + v5770)
  t150 = (v7533 * v7548)
  t151 = (v7525 - v7550)
  t152 = (v7562 + v7550)
  t153 = (v7574 * v7576)
  t154 = (v7584 * v7576)
  t155 = (v7578 + v7566)
  t156 = (v7591 - v7566)
  t157 = (v7548 - v7566)
  t158 = (v7621 * v7386)
  t159 = (v7595 + v7623)
  t160 = (v7619 - v7623)
  t161 = (v7603 - v7623)
  t162 = (v7629 + v7653)
  t163 = (v7645 - v7653)
  t164 = (v7709 - v7700)
  t165 = (v7721 & v7719)
  t166 = (v7730 & v7719)
  t167 = (v7739 >> 0x23)
  t168 = zext<?>(v7759)
  t169 = zext<?>(v7775)
  t170 = (v7719 & v7711)
  t171 = zext<?>(v7799)
  t172 = (v7800 << 0x23)
  t173 = (v7784 - v7815)
  t174 = (v7817 + v7808)
  t175 = (v7825 * v7535)
  t176 = (v7815 + v7833)
  t177 = -(v7837)
  t178 = (v7833 + v7857)
  t179 = -(v7861)
  t180 = (v7877 * v7627)
  t181 = (v7885 & v7883)
  t182 = (v7707 & v7883)
  t183 = (v7698 >> 0x25)
  t184 = zext<?>(v7917)
  t185 = zext<?>(v7933)
  t186 = (v7711 & v7883)
  t187 = zext<?>(v7957)
  t188 = (v7958 << 0x25)
  t189 = (v7942 - v7855)
  t190 = (v7990 - v7857)
  t191 = (v7998 + v7983)
  t192 = (v7857 + v7855)
  t193 = (v8006 - v7879)
  t194 = (v7869 - v7879)
  t195 = (v8014 + v7879)
  t196 = (v8030 - v8046)
  t197 = (v8038 + v8046)
  t198 = (v8116 * v8125)
  t199 = (v8082 - v8127)
  t200 = (v8131 + v6485)
  t201 = (v8127 + v7261)
  t202 = (v8167 | v3972)
  t203 = (v8169 | v4074)
  t204 = concat(0x0, ((v8198 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v8202)
  t206 = (v8212 | v8203)
  t207 = (v8219 | v8114)
  t208 = (v8226 * v8178)
  t209 = zext<?>(v8272)
  t210 = zext<?>(v8282)
  t211 = concat(extract<63:8>(v8072), 0x0)
  t212 = (v8449 * v8445)
  t213 = (v8451 + v8256)
  t214 = (v8473 * v8457)
  t215 = (v8465 - v8475)
  t216 = (v8487 + v8475)
  t217 = (v8501 * v8447)
  t218 = (v8507 * v8447)
  t219 = (v8503 + v8493)
  t220 = (v8514 - v8493)
  t221 = (v8457 - v8493)
  t222 = (v8542 * v8270)
  t223 = (v8518 + v8544)
  t224 = (v8534 - v8544)
  t225 = (v8526 - v8544)
  t226 = (v8548 + v8576)
  t227 = (v8564 - v8576)
  t228 = (v8621 - v8619)
  t229 = (v8631 + v8623)
  t230 = (v8633 * v8270)
  t231 = (v8653 + v8661)
  t232 = (v8700 * v4240)
  t233 = (v8694 - v8708)
  t234 = (v8720 + v8712)
  t235 = (v8712 - v8730)
  t236 = (v8742 + v8734)
  t237 = (v8744 * v8270)
  t238 = (v8734 - v8752)
  t239 = (v8764 + v8756)
  t240 = (v8756 - v8774)
  t241 = (v8786 + v8778)
  t242 = (v8808 + v8800)
  t243 = (v8822 + v8708)
  t244 = (v8830 + v8730)
  t245 = (v8838 + v8752)
  t246 = (v8846 + v8774)
  t247 = (v8878 + v8870)
  t248 = (v8880 + v7140)
  t249 = (v9064 * v9062)
  t250 = (v9070 >> 0x20)
  t251 = (v9079 >> 0x3c)
  t252 = (v9072 >> (zext<64>(extract<7:0>(v9081)) & 0x3f))
  t253 = (v9088 ^ v9066)
  t254 = (v9097 * v9062)
  t255 = (v9104 ^ v9058)
  t256 = (v9060 << 0x30)
  t257 = (v9115 | v8954)
  t258 = (v9129 * v9108)
  t259 = -(v9131)
  t260 = (v9147 * v9108)
  t261 = (v9153 ^ v9058)
  t262 = (v9155 ^ v9149)
  t263 = (v9169 * v9108)
  t264 = (v9175 - v9171)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v3972)
  t350 = extract<55:48>(v3972)
  t351 = extract<47:40>(v3972)
  t352 = extract<39:32>(v3972)
  t353 = extract<31:24>(v3972)
  t354 = extract<23:16>(v3972)
  t355 = extract<15:8>(v3972)
  t356 = extract<63:56>(v3859)
  t357 = extract<55:48>(v3859)
  t358 = extract<47:40>(v3859)
  t359 = extract<39:32>(v3859)
  t360 = extract<31:24>(v3859)
  t361 = extract<23:16>(v3859)
  t362 = extract<15:8>(v3859)
  t363 = extract<63:56>(v3959)
  t364 = extract<55:48>(v3959)
  t365 = extract<47:40>(v3959)
  t366 = extract<39:32>(v3959)
  t367 = extract<31:24>(v3959)
  t368 = extract<23:16>(v3959)
  t369 = extract<15:8>(v3959)
  t370 = extract<63:56>(v4074)
  t371 = extract<55:48>(v4074)
  t372 = extract<47:40>(v4074)
  t373 = extract<39:32>(v4074)
  t374 = extract<31:24>(v4074)
  t375 = extract<23:16>(v4074)
  t376 = extract<15:8>(v4074)
  t377 = extract<63:56>(v4175)
  t378 = extract<55:48>(v4175)
  t379 = extract<47:40>(v4175)
  t380 = extract<39:32>(v4175)
  t381 = extract<31:24>(v4175)
  t382 = extract<23:16>(v4175)
  t383 = extract<15:8>(v4175)
  t384 = (extract<31:0>(v4195) & extract<31:0>(v4106))
  t385 = extract<63:56>(v4240)
  t386 = extract<55:48>(v4240)
  t387 = extract<47:40>(v4240)
  t388 = extract<39:32>(v4240)
  t389 = extract<31:24>(v4239)
  t390 = extract<23:16>(v4239)
  t391 = extract<15:8>(v4239)
  t392 = extract<63:56>(v4197)
  t393 = extract<55:48>(v4197)
  t394 = extract<47:40>(v4197)
  t395 = extract<39:32>(v4197)
  t396 = extract<31:24>(v4197)
  t397 = extract<23:16>(v4197)
  t398 = extract<15:8>(v4197)
  t399 = extract<63:56>(v4316)
  t400 = extract<55:48>(v4316)
  t401 = extract<47:40>(v4316)
  t402 = extract<39:32>(v4316)
  t403 = extract<31:24>(v4316)
  t404 = extract<23:16>(v4316)
  t405 = extract<15:8>(v4316)
  t406 = (extract<31:0>(v4535) & 0x1)
  t407 = extract<63:56>(v4736)
  t408 = extract<55:48>(v4736)
  t409 = extract<47:40>(v4736)
  t410 = extract<39:32>(v4736)
  t411 = extract<31:24>(v4735)
  t412 = extract<23:16>(v4735)
  t413 = extract<15:8>(v4735)
  t414 = extract<63:56>(v4966)
  t415 = extract<55:48>(v4966)
  t416 = extract<47:40>(v4966)
  t417 = extract<39:32>(v4966)
  t418 = extract<31:24>(v4966)
  t419 = extract<23:16>(v4966)
  t420 = extract<15:8>(v4966)
  t421 = extract<63:56>(v5007)
  t422 = extract<55:48>(v5007)
  t423 = extract<47:40>(v5007)
  t424 = extract<39:32>(v5007)
  t425 = extract<31:24>(v5007)
  t426 = extract<23:16>(v5007)
  t427 = extract<15:8>(v5007)
  t428 = extract<63:56>(v5033)
  t429 = extract<55:48>(v5033)
  t430 = extract<47:40>(v5033)
  t431 = extract<39:32>(v5033)
  t432 = extract<31:24>(v5033)
  t433 = extract<23:16>(v5033)
  t434 = extract<15:8>(v5033)
  t435 = extract<63:56>(v5755)
  t436 = extract<55:48>(v5755)
  t437 = extract<47:40>(v5755)
  t438 = extract<39:32>(v5755)
  t439 = extract<31:24>(v5755)
  t440 = extract<23:16>(v5755)
  t441 = extract<15:8>(v5755)
  t442 = extract<63:56>(v5770)
  t443 = extract<55:48>(v5770)
  t444 = extract<47:40>(v5770)
  t445 = extract<39:32>(v5770)
  t446 = extract<31:24>(v5770)
  t447 = extract<23:16>(v5770)
  t448 = extract<15:8>(v5770)
  t449 = extract<63:56>(v5787)
  t450 = extract<55:48>(v5787)
  t451 = extract<47:40>(v5787)
  t452 = extract<39:32>(v5787)
  t453 = extract<31:24>(v5787)
  t454 = extract<23:16>(v5787)
  t455 = extract<15:8>(v5787)
  t456 = extract<63:56>(v5808)
  t457 = extract<55:48>(v5808)
  t458 = extract<47:40>(v5808)
  t459 = extract<39:32>(v5808)
  t460 = extract<31:24>(v5808)
  t461 = extract<23:16>(v5808)
  t462 = extract<15:8>(v5808)
  t463 = extract<63:56>(v6333)
  t464 = extract<55:48>(v6333)
  t465 = extract<47:40>(v6333)
  t466 = extract<39:32>(v6333)
  t467 = extract<31:24>(v6333)
  t468 = extract<23:16>(v6333)
  t469 = extract<15:8>(v6333)
  t470 = extract<63:56>(v6348)
  t471 = extract<55:48>(v6348)
  t472 = extract<47:40>(v6348)
  t473 = extract<39:32>(v6348)
  t474 = extract<31:24>(v6348)
  t475 = extract<23:16>(v6348)
  t476 = extract<15:8>(v6348)
  t477 = extract<63:56>(v6361)
  t478 = extract<55:48>(v6361)
  t479 = extract<47:40>(v6361)
  t480 = extract<39:32>(v6361)
  t481 = extract<31:24>(v6361)
  t482 = extract<23:16>(v6361)
  t483 = extract<15:8>(v6361)
  t484 = extract<63:56>(v6374)
  t485 = extract<55:48>(v6374)
  t486 = extract<47:40>(v6374)
  t487 = extract<39:32>(v6374)
  t488 = extract<31:24>(v6374)
  t489 = extract<23:16>(v6374)
  t490 = extract<15:8>(v6374)
  t491 = extract<63:56>(v6387)
  t492 = extract<55:48>(v6387)
  t493 = extract<47:40>(v6387)
  t494 = extract<39:32>(v6387)
  t495 = extract<31:24>(v6387)
  t496 = extract<23:16>(v6387)
  t497 = extract<15:8>(v6387)
  t498 = extract<63:56>(v6400)
  t499 = extract<55:48>(v6400)
  t500 = extract<47:40>(v6400)
  t501 = extract<39:32>(v6400)
  t502 = extract<31:24>(v6400)
  t503 = extract<23:16>(v6400)
  t504 = extract<15:8>(v6400)
  t505 = extract<63:56>(v6800)
  t506 = extract<55:48>(v6800)
  t507 = extract<47:40>(v6800)
  t508 = extract<39:32>(v6800)
  t509 = extract<31:24>(v6800)
  t510 = extract<23:16>(v6800)
  t511 = extract<15:8>(v6800)
  t512 = extract<63:56>(v7140)
  t513 = extract<55:48>(v7140)
  t514 = extract<47:40>(v7140)
  t515 = extract<39:32>(v7140)
  t516 = extract<31:24>(v7140)
  t517 = extract<23:16>(v7140)
  t518 = extract<15:8>(v7140)
  t519 = extract<63:56>(v7478)
  t520 = extract<55:48>(v7478)
  t521 = extract<47:40>(v7478)
  t522 = extract<39:32>(v7478)
  t523 = extract<31:24>(v7478)
  t524 = extract<23:16>(v7478)
  t525 = extract<15:8>(v7478)
  t526 = extract<63:56>(v7235)
  t527 = extract<55:48>(v7235)
  t528 = extract<47:40>(v7235)
  t529 = extract<39:32>(v7235)
  t530 = extract<63:56>(v7677)
  t531 = extract<55:48>(v7677)
  t532 = extract<47:40>(v7677)
  t533 = extract<39:32>(v7677)
  t534 = extract<31:24>(v7677)
  t535 = extract<23:16>(v7677)
  t536 = extract<15:8>(v7677)
  t537 = extract<31:0>(v7741)
  t538 = (v7732 - v7723)
  t539 = (extract<31:0>(v7741) + zext<?>(v7769))
  t540 = (v7732 - v7784)
  t541 = (v7775 - (v7759 + zext<?>(v7793)))
  t542 = extract<31:0>(v7901)
  t543 = (v7894 - v7942)
  t544 = (v7933 - (v7917 + zext<?>(v7951)))
  t545 = (extract<31:0>(v8200) & 0x1)
  t546 = (v8202 | v4735)
  t547 = (v8272 | 0x1)
  t548 = extract<63:56>(v8299)
  t549 = extract<55:48>(v8299)
  t550 = extract<47:40>(v8299)
  t551 = extract<39:32>(v8299)
  t552 = extract<31:24>(v8299)
  t553 = extract<23:16>(v8299)
  t554 = extract<15:8>(v8299)
  t555 = extract<63:56>(v7517)
  t556 = extract<55:48>(v7517)
  t557 = extract<47:40>(v7517)
  t558 = extract<39:32>(v7517)
  t559 = extract<31:24>(v7517)
  t560 = extract<23:16>(v7517)
  t561 = extract<15:8>(v7517)
  t562 = extract<63:56>(v8323)
  t563 = extract<55:48>(v8323)
  t564 = extract<47:40>(v8323)
  t565 = extract<39:32>(v8323)
  t566 = extract<31:24>(v8323)
  t567 = extract<23:16>(v8323)
  t568 = extract<15:8>(v8323)
  t569 = extract<63:56>(v8336)
  t570 = extract<55:48>(v8336)
  t571 = extract<47:40>(v8336)
  t572 = extract<39:32>(v8336)
  t573 = extract<31:24>(v8336)
  t574 = extract<23:16>(v8336)
  t575 = extract<15:8>(v8336)
  t576 = extract<63:56>(v8072)
  t577 = extract<55:48>(v8072)
  t578 = extract<47:40>(v8072)
  t579 = extract<39:32>(v8072)
  t580 = extract<31:24>(v8072)
  t581 = extract<23:16>(v8072)
  t582 = extract<15:8>(v8072)
  t583 = extract<63:56>(v8159)
  t584 = extract<55:48>(v8159)
  t585 = extract<47:40>(v8159)
  t586 = extract<39:32>(v8159)
  t587 = extract<31:24>(v8159)
  t588 = extract<23:16>(v8159)
  t589 = extract<15:8>(v8159)
  t590 = extract<63:56>(v8245)
  t591 = extract<55:48>(v8245)
  t592 = extract<47:40>(v8245)
  t593 = extract<39:32>(v8245)
  t594 = extract<31:24>(v8245)
  t595 = extract<23:16>(v8245)
  t596 = extract<15:8>(v8245)
  t597 = extract<63:56>(v8432)
  t598 = extract<55:48>(v8432)
  t599 = extract<47:40>(v8432)
  t600 = extract<39:32>(v8432)
  t601 = extract<31:24>(v8432)
  t602 = extract<23:16>(v8432)
  t603 = extract<15:8>(v8432)
  t604 = extract<63:56>(v8600)
  t605 = extract<55:48>(v8600)
  t606 = extract<47:40>(v8600)
  t607 = extract<39:32>(v8600)
  t608 = extract<31:24>(v8600)
  t609 = extract<23:16>(v8600)
  t610 = extract<15:8>(v8600)
  t611 = extract<63:56>(v8665)
  t612 = extract<55:48>(v8665)
  t613 = extract<47:40>(v8665)
  t614 = extract<39:32>(v8665)
  t615 = extract<31:24>(v8665)
  t616 = extract<23:16>(v8665)
  t617 = extract<15:8>(v8665)
  t618 = extract<63:56>(v8936)
  t619 = extract<55:48>(v8936)
  t620 = extract<47:40>(v8936)
  t621 = extract<39:32>(v8936)
  t622 = extract<31:24>(v8936)
  t623 = extract<23:16>(v8936)
  t624 = extract<15:8>(v8936)
  t625 = extract<63:56>(v8944)
  t626 = extract<55:48>(v8944)
  t627 = extract<47:40>(v8944)
  t628 = extract<39:32>(v8944)
  t629 = extract<31:24>(v8944)
  t630 = extract<23:16>(v8944)
  t631 = extract<15:8>(v8944)
  t632 = extract<63:56>(v8976)
  t633 = extract<55:48>(v8976)
  t634 = extract<47:40>(v8976)
  t635 = extract<39:32>(v8976)
  t636 = extract<31:24>(v8976)
  t637 = extract<23:16>(v8976)
  t638 = extract<15:8>(v8976)
  t639 = extract<63:56>(v8974)
  t640 = extract<55:48>(v8974)
  t641 = extract<47:40>(v8974)
  t642 = extract<39:32>(v8974)
  t643 = extract<31:24>(v8974)
  t644 = extract<23:16>(v8974)
  t645 = extract<15:8>(v8974)
  t646 = extract<7:0>(v9122)
  t647 = (0x2 * extract<7:0>(v9122))
  t648 = (0x3 * extract<7:0>(v9122))
  t649 = (0x4 * extract<7:0>(v9122))
  t650 = (0x5 * extract<7:0>(v9122))
  t651 = (0x6 * extract<7:0>(v9122))
  t652 = (0x7 * extract<7:0>(v9122))
  t653 = (0x8 * extract<7:0>(v9122))
  t654 = (0x9 * extract<7:0>(v9122))
  t655 = (0xa * extract<7:0>(v9122))
  t656 = (0xb * extract<7:0>(v9122))
  t657 = (0xc * extract<7:0>(v9122))
  t658 = (0xd * extract<7:0>(v9122))
  t659 = (0xe * extract<7:0>(v9122))
  t660 = (0xf * extract<7:0>(v9122))
  t661 = (0x10 * extract<7:0>(v9122))
  t662 = (0x11 * extract<7:0>(v9122))
  t663 = (0x12 * extract<7:0>(v9122))
  t664 = (0x13 * extract<7:0>(v9122))
  t665 = (0x14 * extract<7:0>(v9122))
  t666 = (0x15 * extract<7:0>(v9122))
  t667 = (0x16 * extract<7:0>(v9122))
  t668 = (0x17 * extract<7:0>(v9122))
  t669 = (0x18 * extract<7:0>(v9122))
  t670 = (0x19 * extract<7:0>(v9122))
  t671 = (0x1a * extract<7:0>(v9122))
  t672 = (0x1b * extract<7:0>(v9122))
  t673 = (0x1c * extract<7:0>(v9122))
  t674 = (0x1d * extract<7:0>(v9122))
  t675 = (0x1e * extract<7:0>(v9122))
  t676 = (0x1f * extract<7:0>(v9122))
  t677 = (0x20 * extract<7:0>(v9122))
  t678 = (0x21 * extract<7:0>(v9122))
  t679 = (0x22 * extract<7:0>(v9122))
  t680 = (0x23 * extract<7:0>(v9122))
  t681 = (0x24 * extract<7:0>(v9122))
  t682 = (0x25 * extract<7:0>(v9122))
  t683 = (0x26 * extract<7:0>(v9122))
  t684 = (0x27 * extract<7:0>(v9122))
  t685 = (0x28 * extract<7:0>(v9122))
  t686 = (0x29 * extract<7:0>(v9122))
  t687 = (0x2a * extract<7:0>(v9122))
  t688 = (0x2b * extract<7:0>(v9122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171c45b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14235fd67: mov rbp, rsp
    rbp = v2770;

    // 0x14235fd71: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14235fd79: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14235fd81: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14235fdb9: mov rdi, r8
    rdi = v2794;

    // 0x14235fdbc: xor rdi, rsi
    rdi = v2850;

    // 0x14235fdc3: mov rcx, rdi
    rcx = v2861;

    // 0x14235fdca: mov rdx, rdi
    rdx = v2861;

    // 0x14235fde8: mov rdi, r8
    rdi = v2794;

    // 0x14235fdeb: xor r8, rsi
    r8 = v2909;

    // 0x14235fdf2: mov rcx, r8
    rcx = v2920;

    // 0x14235fdf9: mov r9, r8
    r9 = v2920;

    // 0x14235fe1a: mov rbx, r9
    rbx = v2966;

    // 0x14235fe3d: mov rsi, rdi
    rsi = v2911;

    // 0x14235fe40: xor rsi, rdx
    rsi = v3008;

    // 0x14235fe47: mov rcx, rsi
    rcx = v3019;

    // 0x14235fe4e: mov r11, rsi
    r11 = v3019;

    // 0x14235fe5f: mov rax, rbx
    rax = v2977;

    // 0x14235fe84: or rcx, r9
    rcx = v2988;

    // 0x14235fe95: mov r11, rdi
    r11 = v2911;

    // 0x14235fe9c: xor r11, r9
    r11 = v3124;

    // 0x14235fea3: mov rcx, r11
    rcx = v3146;

    // 0x14235feaa: mov rbx, r11
    rbx = v3146;

    // 0x14235fedf: mov rbx, rax
    rbx = v3232;

    // 0x14235fee2: imul rbx, r10
    rbx = v2951;

    // 0x14235ff49: mov r11, rdx
    r11 = v3342;

    // 0x14235ff4c: xor r11, rsi
    r11 = v3344;

    // 0x14235ff53: mov rcx, r11
    rcx = v3355;

    // 0x14235ff5a: mov rax, r11
    rax = v3355;

    // 0x14235ff6e: mov r15, rdx
    r15 = v3342;

    // 0x14235ff71: xor r15, r14
    r15 = v3384;

    // 0x14235ff78: mov rcx, r15
    rcx = v3395;

    // 0x14235ff7f: mov rdi, r12
    rdi = v2673;

    // 0x14235ff82: mov r12, r15
    r12 = v3395;

    // 0x14235ffaa: mov r15, rcx
    r15 = v3457;

    // 0x14235ffc5: mov r11, rdx
    r11 = v3342;

    // 0x14235ffc8: xor r11, rsi
    r11 = v3477;

    // 0x14235ffcf: mov rcx, r11
    rcx = v3499;

    // 0x14235ffd6: mov r14, r11
    r14 = v3499;

    // 0x142360007: or rcx, r15
    rcx = v3464;

    // 0x142360018: xor rdx, r11
    rdx = v3593;

    // 0x14236001f: mov rcx, rdx
    rcx = v3602;

    // 0x142360026: mov r15, rdx
    r15 = v3602;

    // 0x142360058: imul r9, rax
    r9 = v3334;

    // 0x14236005c: mov r15, rax
    r15 = v3673;

    // 0x142360066: add r10, r9
    r10 = v3680;

    // 0x142360069: mov r14, r8
    r14 = v3303;

    // 0x14236006c: imul r10, r8
    r10 = v3705;

    // 0x142360082: mov rsi, rax
    rsi = v3736;

    // 0x142360093: mov rdx, qword ptr [rbp - 8]
    rdx = v2792;

    // 0x14236009a: mov rax, qword ptr [rbp - 0x10]
    rax = v2800;

    // 0x1423600be: add rax, rcx
    rax = v3815;

    // 0x1423600c5: mov rsi, rdi
    rsi = v3408;

    // 0x1423600cc: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x1423600dd: mov r10, rax
    r10 = v3859;

    // 0x1423600e0: xor r10, r9
    r10 = t1;

    // 0x1423600e3: imul r10, r9
    r10 = t2;

    // 0x1423600e7: mov rcx, r10
    rcx = v3872;

    // 0x1423600ea: shr rcx, 0x3c
    rcx = t3;

    // 0x1423600ee: mov rdi, r10
    rdi = v3872;

    // 0x1423600f1: shr rdi, 0x20
    rdi = t4;

    // 0x1423600f5: shr rdi, cl
    rdi = t5;

    // 0x142360102: mov rbx, rax
    rbx = v3859;

    // 0x142360105: xor rbx, r11
    rbx = t6;

    // 0x142360108: imul rbx, r11
    rbx = t7;

    // 0x14236010c: mov rcx, rbx
    rcx = v3912;

    // 0x14236010f: shr rcx, 0x3c
    rcx = t8;

    // 0x142360113: mov rdx, rbx
    rdx = v3912;

    // 0x142360116: shr rdx, 0x20
    rdx = t9;

    // 0x14236011a: shr rdx, cl
    rdx = t10;

    // 0x14236011d: xor rdi, r10
    rdi = t11;

    // 0x142360120: imul rdi, r9
    rdi = t12;

    // 0x142360124: xor rdx, rbx
    rdx = t13;

    // 0x142360127: imul rdx, r11
    rdx = t14;

    // 0x14236012b: xor rdi, rdx
    rdi = t15;

    // 0x142360138: xor rcx, rdi
    rcx = t16;

    // 0x14236013b: mov r11, rcx
    r11 = v3972;

    // 0x142360153: mov r9, rax
    r9 = v3859;

    // 0x142360156: xor r9, rdi
    r9 = t17;

    // 0x142360159: imul r9, rdi
    r9 = t18;

    // 0x14236015d: mov rcx, r9
    rcx = v4014;

    // 0x142360160: shr rcx, 0x3c
    rcx = t19;

    // 0x142360164: mov r10, r9
    r10 = v4014;

    // 0x142360167: shr r10, 0x20
    r10 = t20;

    // 0x14236016b: shr r10, cl
    r10 = t21;

    // 0x14236016e: xor r10, r9
    r10 = t22;

    // 0x142360171: imul r10, rdi
    r10 = t23;

    // 0x142360175: xor r10, rdx
    r10 = t24;

    // 0x142360186: xor rcx, r10
    rcx = t25;

    // 0x142360192: or rcx, r11
    rcx = t26;

    // 0x142360195: sete dil
    rdi = t27;

    // 0x1423601a3: mov r10, rax
    r10 = v3859;

    // 0x1423601a6: xor r10, r9
    r10 = t28;

    // 0x1423601a9: imul r10, r9
    r10 = t29;

    // 0x1423601ad: mov rcx, r10
    rcx = v4119;

    // 0x1423601b0: shr rcx, 0x3c
    rcx = t30;

    // 0x1423601b4: mov r11, r10
    r11 = v4119;

    // 0x1423601b7: shr r11, 0x20
    r11 = t31;

    // 0x1423601bb: shr r11, cl
    r11 = t32;

    // 0x1423601be: xor r11, r10
    r11 = t33;

    // 0x1423601c1: imul r11, r9
    r11 = t34;

    // 0x1423601c5: xor r11, rdx
    r11 = t35;

    // 0x1423601d4: xor r9, r11
    r9 = t36;

    // 0x1423601de: sete cl
    rcx = t37;

    // 0x1423601e1: mov rdx, rcx
    rdx = v4193;

    // 0x1423601e4: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1423601f5: mov r11, rax
    r11 = v4197;

    // 0x1423601f8: xor r11, r10
    r11 = t38;

    // 0x1423601fb: imul r11, r10
    r11 = t39;

    // 0x1423601ff: mov rcx, r11
    rcx = v4210;

    // 0x142360202: shr rcx, 0x3c
    rcx = t40;

    // 0x142360206: mov r9, r11
    r9 = v4210;

    // 0x142360209: shr r9, 0x20
    r9 = t41;

    // 0x14236020d: shr r9, cl
    r9 = t42;

    // 0x142360210: and edx, edi
    rdx = t43;

    // 0x142360219: xor r9, r11
    r9 = t44;

    // 0x14236021c: imul r9, r10
    r9 = t45;

    // 0x14236022a: mov r10, rax
    r10 = v4197;

    // 0x14236022d: xor r10, rdi
    r10 = t46;

    // 0x142360230: imul r10, rdi
    r10 = t47;

    // 0x142360234: mov rcx, r10
    rcx = v4280;

    // 0x142360237: shr rcx, 0x3c
    rcx = t48;

    // 0x14236023b: mov rdx, r10
    rdx = v4280;

    // 0x14236023e: shr rdx, 0x20
    rdx = t49;

    // 0x142360242: shr rdx, cl
    rdx = t50;

    // 0x142360245: xor rdx, r10
    rdx = t51;

    // 0x142360248: imul rdx, rdi
    rdx = t52;

    // 0x14236024c: xor r9, rdx
    r9 = t53;

    // 0x142360259: xor rdi, r9
    rdi = t54;

    // 0x142360266: mov r11, rax
    r11 = v4197;

    // 0x142360270: xor r11, r10
    r11 = t55;

    // 0x142360273: imul r11, r10
    r11 = t56;

    // 0x142360277: mov rcx, r11
    rcx = v4358;

    // 0x14236027a: shr rcx, 0x3c
    rcx = t57;

    // 0x14236027e: mov r9, r11
    r9 = v4358;

    // 0x142360281: shr r9, 0x20
    r9 = t58;

    // 0x142360285: shr r9, cl
    r9 = t59;

    // 0x142360288: xor r9, r11
    r9 = t60;

    // 0x14236028b: imul r9, r10
    r9 = t61;

    // 0x142360296: xor r9, rdx
    r9 = t62;

    // 0x1423602a3: mov r11, rax
    r11 = v4197;

    // 0x1423602a6: xor r11, r10
    r11 = t63;

    // 0x1423602a9: imul r11, r10
    r11 = t64;

    // 0x1423602ad: mov rcx, r11
    rcx = v4427;

    // 0x1423602b0: shr rcx, 0x3c
    rcx = t65;

    // 0x1423602b4: mov rbx, r11
    rbx = v4427;

    // 0x1423602b7: shr rbx, 0x20
    rbx = t66;

    // 0x1423602bb: shr rbx, cl
    rbx = t67;

    // 0x1423602c8: xor rcx, r9
    rcx = t68;

    // 0x1423602cb: or rcx, rdi
    rcx = t69;

    // 0x1423602ce: xor rbx, r11
    rbx = t70;

    // 0x1423602d1: imul rbx, r10
    rbx = t71;

    // 0x1423602d5: xor rbx, rdx
    rbx = t72;

    // 0x1423602e2: xor rdi, rbx
    rdi = t73;

    // 0x1423602e8: mov r8, r14
    r8 = v3713;

    // 0x1423602f8: or rdi, rcx
    rdi = t74;

    // 0x1423602fb: sete r14b
    r14 = t75;

    // 0x142360309: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2911;

    // 0x14236030d: mov r9, rdx
    r9 = v4539;

    // 0x142360310: xor r9, rdi
    r9 = v4537;

    // 0x142360317: mov rcx, r9
    rcx = v4550;

    // 0x14236031e: mov rsi, r9
    rsi = v4550;

    // 0x142360332: mov r11, rdx
    r11 = v4539;

    // 0x142360335: xor r11, r10
    r11 = v4579;

    // 0x14236033c: mov rcx, r11
    rcx = v4590;

    // 0x142360343: mov rbx, r11
    rbx = v4590;

    // 0x142360375: mov r10, rdx
    r10 = v4539;

    // 0x142360378: xor r10, r9
    r10 = v4657;

    // 0x14236037f: mov rcx, r10
    rcx = v4668;

    // 0x142360386: mov r11, r10
    r11 = v4668;

    // 0x1423603ae: and r14d, r8d
    r14 = t76;

    // 0x1423603be: mov r15, r8
    r15 = v4501;

    // 0x1423603c5: mov rax, r9
    rax = v4756;

    // 0x1423603cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v3736;

    // 0x1423603e7: xor rdx, r9
    rdx = v4809;

    // 0x1423603ee: mov rcx, rdx
    rcx = v4818;

    // 0x1423603f5: mov r11, rdx
    r11 = v4818;

    // 0x142360431: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3095;

    // 0x142360435: or rdx, qword ptr [rbp - 0x28]
    rdx = v2995;

    // 0x142360439: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3217;

    // 0x14236043d: or rcx, rdx
    rcx = v4908;

    // 0x14236044b: or r12, rdx
    r12 = v4503;

    // 0x142360455: or rax, r14
    rax = t77;

    // 0x14236045f: mov rdx, rcx
    rdx = v4917;

    // 0x142360462: or rdx, r12
    rdx = v4948;

    // 0x142360465: or rdx, r9
    rdx = v4986;

    // 0x142360468: or rdx, qword ptr [rbp - 0xb8]
    rdx = t78;

    // 0x14236046f: or rdx, rax
    rdx = t79;

    // 0x142360483: imul rcx, rdx
    rcx = t80;

    // 0x142360491: add rax, rcx
    rax = t81;

    // 0x142360498: mov rax, qword ptr [rbp - 0x40]
    rax = v3408;

    // 0x14236049c: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x1423604a3: mov rcx, rdx
    rcx = v5054;

    // 0x1423604a6: mov r8, rdx
    r8 = v5054;

    // 0x1423604e0: mov rdx, r10
    rdx = v5106;

    // 0x1423604f3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3232;

    // 0x1423604f7: mov r11, rbx
    r11 = v5134;

    // 0x1423604fa: imul r11, rdx
    r11 = v5126;

    // 0x1423604fe: mov r12, qword ptr [rbp - 0x68]
    r12 = v3673;

    // 0x142360502: imul rcx, r12
    rcx = v5089;

    // 0x142360509: add rdx, rcx
    rdx = v5144;

    // 0x14236050c: imul rdx, r15
    rdx = v5156;

    // 0x14236054f: mov r9, qword ptr [rbp - 0x18]
    r9 = v3736;

    // 0x142360557: add rax, rsi
    rax = v5261;

    // 0x14236056b: mov rsi, r8
    rsi = v5058;

    // 0x14236056e: mov rax, r8
    rax = v5058;

    // 0x142360571: mov r14, qword ptr [rbp - 8]
    r14 = v2792;

    // 0x142360598: imul rdi, r12
    rdi = v5344;

    // 0x1423605b9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2820;

    // 0x1423605d0: imul r8, rbx
    r8 = v5395;

    // 0x1423605d7: mov rsi, r10
    rsi = v5197;

    // 0x1423605da: imul rsi, rbx
    rsi = v5415;

    // 0x1423605e1: mov r10, rsi
    r10 = v5417;

    // 0x1423605f4: mov r11, r8
    r11 = v5407;

    // 0x142360607: mov r8, r14
    r8 = v5307;

    // 0x142360620: mov r8, qword ptr [rbp - 0x70]
    r8 = v4501;

    // 0x142360624: imul rdx, r8
    rdx = v5504;

    // 0x142360635: add r15, rcx
    r15 = v5542;

    // 0x142360645: imul rax, r8
    rax = v5564;

    // 0x142360660: add r11, rcx
    r11 = v5594;

    // 0x14236069b: imul rdx, r12
    rdx = v5664;

    // 0x1423606bf: imul rcx, r8
    rcx = v5703;

    // 0x1423606cc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2911;

    // 0x1423606d0: mov rdi, rcx
    rdi = v5728;

    // 0x1423606dd: mov rax, qword ptr [rbp - 0x40]
    rax = v3408;

    // 0x1423606e1: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x1423606f6: imul rsi, rdx
    rsi = t82;

    // 0x142360701: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x142360708: add rdx, rsi
    rdx = t83;

    // 0x142360712: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5033;

    // 0x142360716: imul rdx, qword ptr [rax + 0x150]
    rdx = t84;

    // 0x142360729: mov r8, r11
    r8 = v5823;

    // 0x14236073b: add r8, rax
    r8 = v5836;

    // 0x142360745: mov rsi, r9
    rsi = v5859;

    // 0x14236074c: add rsi, r8
    rsi = v5851;

    // 0x1423607b2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2911;

    // 0x1423607c6: mov rdi, rdx
    rdi = v5889;

    // 0x14236081a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2796;

    // 0x142360853: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3408;

    // 0x142360857: mov r13, qword ptr [rcx]
    r13 = v2710;

    // 0x142360861: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x142360870: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x14236087b: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x142360889: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x142360897: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1423608a2: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1423608b7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3827;

    // 0x1423608d0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5275;

    // 0x142360915: mov rax, rcx
    rax = v6485;

    // 0x14236093a: mov r9, rax
    r9 = v6545;

    // 0x142360947: mov r15, qword ptr [rbp - 0x30]
    r15 = v2911;

    // 0x14236094b: mov rdi, r15
    rdi = v6557;

    // 0x14236094e: xor rdi, rax
    rdi = v6555;

    // 0x142360955: mov rcx, rdi
    rcx = v6568;

    // 0x14236095c: mov r8, rdi
    r8 = v6568;

    // 0x142360966: add r9, rdx
    r9 = v6553;

    // 0x142360989: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3859;

    // 0x14236098d: xor rdx, rax
    rdx = t85;

    // 0x142360990: imul rdx, rax
    rdx = t86;

    // 0x142360994: mov rcx, rdx
    rcx = v6656;

    // 0x142360997: shr rcx, 0x3c
    rcx = t87;

    // 0x14236099b: mov rdi, rdx
    rdi = v6656;

    // 0x14236099e: shr rdi, 0x20
    rdi = t88;

    // 0x1423609a2: shr rdi, cl
    rdi = t89;

    // 0x1423609a5: xor rdi, rdx
    rdi = t90;

    // 0x1423609a8: imul rdi, rax
    rdi = t91;

    // 0x1423609ac: xor rdi, qword ptr [rbp - 0x78]
    rdi = t92;

    // 0x1423609bd: imul rdx, qword ptr [rbp - 0x50]
    rdx = v6705;

    // 0x1423609c2: sub rdi, rdx
    rdi = t93;

    // 0x1423609cf: add rax, rdi
    rax = t94;

    // 0x1423609d2: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4240;

    // 0x1423609d9: imul rax, rbx
    rax = t95;

    // 0x1423609e7: mov r8, qword ptr [rbp - 0x140]
    r8 = v4197;

    // 0x1423609ee: xor r8, rdi
    r8 = t96;

    // 0x1423609f1: imul r8, rdi
    r8 = t97;

    // 0x1423609f5: mov rcx, r8
    rcx = v6752;

    // 0x1423609f8: shr rcx, 0x3c
    rcx = t98;

    // 0x1423609fc: mov r9, r8
    r9 = v6752;

    // 0x1423609ff: shr r9, 0x20
    r9 = t99;

    // 0x142360a03: shr r9, cl
    r9 = t100;

    // 0x142360a06: add rax, rdx
    rax = t101;

    // 0x142360a09: xor r9, r8
    r9 = t102;

    // 0x142360a0c: imul r9, rdi
    r9 = t103;

    // 0x142360a10: xor r9, qword ptr [rbp - 0x138]
    r9 = t104;

    // 0x142360a28: sub rdx, rax
    rdx = t105;

    // 0x142360a2b: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v6820;

    // 0x142360a33: mov rcx, r9
    rcx = v6800;

    // 0x142360a36: sub rcx, rax
    rcx = t106;

    // 0x142360a39: sub rcx, rdx
    rcx = t107;

    // 0x142360a46: add rdi, rcx
    rdi = t108;

    // 0x142360a53: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3342;

    // 0x142360a5a: xor r11, r8
    r11 = v6860;

    // 0x142360a61: mov rcx, r11
    rcx = v6871;

    // 0x142360a68: mov r9, r11
    r9 = v6871;

    // 0x142360a80: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t109;

    // 0x142360a88: sub r9, rax
    r9 = t110;

    // 0x142360a8b: sub r9, rdx
    r9 = t111;

    // 0x142360a8e: sub r9, rdi
    r9 = t112;

    // 0x142360a9b: add r8, r9
    r8 = t113;

    // 0x142360a9e: imul r8, qword ptr [rbp - 0x48]
    r8 = v6948;

    // 0x142360aa3: lea r9, [rdx + rdi]
    r9 = t114;

    // 0x142360aa7: lea r11, [r9 + rax]
    r11 = t115;

    // 0x142360aab: add r11, r8
    r11 = t116;

    // 0x142360ab8: xor r15, r14
    r15 = v6972;

    // 0x142360abf: mov rcx, r15
    rcx = v6981;

    // 0x142360ac6: mov r12, r15
    r12 = v6981;

    // 0x142360ada: sub rcx, r11
    rcx = t117;

    // 0x142360aeb: sub r12, rax
    r12 = t118;

    // 0x142360aee: sub r12, rdx
    r12 = t119;

    // 0x142360af1: sub r12, rdi
    r12 = t120;

    // 0x142360af9: sub r12, r8
    r12 = t121;

    // 0x142360afc: sub r12, rcx
    r12 = v7066;

    // 0x142360b09: add rdx, r12
    rdx = t122;

    // 0x142360b0c: add rax, r13
    rax = t123;

    // 0x142360b0f: add rax, r9
    rax = t124;

    // 0x142360b12: add rax, r8
    rax = t125;

    // 0x142360b15: add rax, rcx
    rax = v7108;

    // 0x142360b22: add rcx, rax
    rcx = t126;

    // 0x142360b25: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4888;

    // 0x142360b30: add rcx, rdx
    rcx = v7126;

    // 0x142360b41: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6333;

    // 0x142360b48: imul rdi, rcx
    rdi = t127;

    // 0x142360b56: mov rax, rcx
    rax = v7161;

    // 0x142360b59: imul rax, rdx
    rax = t128;

    // 0x142360b60: imul rdx, rcx
    rdx = t129;

    // 0x142360b64: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2796;

    // 0x142360b74: mov r14, rsi
    r14 = v6434;

    // 0x142360b7a: add r14, rax
    r14 = v7171;

    // 0x142360b7d: mov r12, qword ptr [rbp - 0x38]
    r12 = v4917;

    // 0x142360b81: or r12, rbx
    r12 = v6735;

    // 0x142360b84: imul r14, r12
    r14 = t130;

    // 0x142360b88: mov rbx, r12
    rbx = v7224;

    // 0x142360b9f: mov r9, r8
    r9 = v7186;

    // 0x142360bb9: sub rax, r14
    rax = t131;

    // 0x142360bbc: add r8, rax
    r8 = t132;

    // 0x142360bbf: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4503;

    // 0x142360bc6: imul r8, r12
    r8 = v7295;

    // 0x142360bca: sub rdx, r14
    rdx = t133;

    // 0x142360bcd: sub rdx, r8
    rdx = t134;

    // 0x142360bd4: mov r15, r9
    r15 = v7257;

    // 0x142360bd7: mov r9, rsi
    r9 = v6434;

    // 0x142360bdd: add r14, rdi
    r14 = t135;

    // 0x142360be0: add r9, rax
    r9 = v7287;

    // 0x142360be3: sub r9, r8
    r9 = t136;

    // 0x142360be6: add rax, r10
    rax = t137;

    // 0x142360be9: sub rax, r8
    rax = t138;

    // 0x142360bec: add r14, r8
    r14 = t139;

    // 0x142360bef: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4736;

    // 0x142360bf6: imul rdx, r8
    rdx = t140;

    // 0x142360bfa: sub r9, rdx
    r9 = t141;

    // 0x142360bfd: sub rax, rdx
    rax = t142;

    // 0x142360c00: add r14, rdx
    r14 = t143;

    // 0x142360c03: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4756;

    // 0x142360c07: imul r9, rdx
    r9 = v7392;

    // 0x142360c0b: sub rax, r9
    rax = t144;

    // 0x142360c0e: add r14, r9
    r14 = t145;

    // 0x142360c1b: imul rcx, qword ptr [rbp - 0x90]
    rcx = t146;

    // 0x142360c2d: add r9, rcx
    r9 = t147;

    // 0x142360c30: or r13, qword ptr [rbp - 0x28]
    r13 = v4935;

    // 0x142360c3d: imul r9, r10
    r9 = t148;

    // 0x142360c48: mov rdi, r10
    rdi = v6346;

    // 0x142360c56: add r14, rax
    r14 = v7430;

    // 0x142360c59: add rdi, qword ptr [rbp - 0x108]
    rdi = t149;

    // 0x142360c60: mov rax, rbx
    rax = v7235;

    // 0x142360c63: mov r10, rbx
    r10 = v7235;

    // 0x142360c6a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5787;

    // 0x142360c71: imul rax, rcx
    rax = t150;

    // 0x142360c75: sub rdi, rax
    rdi = t151;

    // 0x142360c78: imul rdi, r12
    rdi = v7554;

    // 0x142360c7c: add rdi, rax
    rdi = t152;

    // 0x142360c89: mov r11, qword ptr [rbp - 0x118]
    r11 = v5755;

    // 0x142360c90: imul rax, r11
    rax = t153;

    // 0x142360ca1: imul r9, r11
    r9 = t154;

    // 0x142360ca5: add rax, rdi
    rax = t155;

    // 0x142360ca8: sub r9, rdi
    r9 = t156;

    // 0x142360cab: sub rcx, rdi
    rcx = t157;

    // 0x142360cae: mov rdi, rcx
    rdi = v7611;

    // 0x142360cb1: mov rcx, r9
    rcx = v7603;

    // 0x142360cb4: imul rcx, r8
    rcx = t158;

    // 0x142360cb8: mov r15, r8
    r15 = v7386;

    // 0x142360cbb: add rax, rcx
    rax = t159;

    // 0x142360cbe: sub rdi, rcx
    rdi = t160;

    // 0x142360cc1: sub r9, rcx
    r9 = t161;

    // 0x142360cc4: imul rdi, rdx
    rdi = v7637;

    // 0x142360cc8: add rax, rdi
    rax = t162;

    // 0x142360ccb: sub r9, rdi
    r9 = t163;

    // 0x142360cd2: add r9, rax
    r9 = v7657;

    // 0x142360cd9: mov rax, rsi
    rax = v6434;

    // 0x142360cdc: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6348;

    // 0x142360ce3: or rax, rbx
    rax = v7698;

    // 0x142360ce6: lea r8, [rsi + rbx]
    r8 = v7698;

    // 0x142360cea: mov rdi, r8
    rdi = v7707;

    // 0x142360ced: sub rdi, rax
    rdi = t164;

    // 0x142360cfa: mov rdx, rbx
    rdx = v7698;

    // 0x142360cfd: and rdx, rcx
    rdx = t165;

    // 0x142360d00: mov r9, r8
    r9 = v7707;

    // 0x142360d03: and r9, rcx
    r9 = t166;

    // 0x142360d06: mov r11, rbx
    r11 = v7698;

    // 0x142360d09: shr r11, 0x23
    r11 = t167;

    // 0x142360d0d: mov r13, rsi
    r13 = v6434;

    // 0x142360d17: or eax, r11d
    rax = t168;

    // 0x142360d1d: adc r13d, r11d
    r13 = t169;

    // 0x142360d20: and rcx, rdi
    rcx = t170;

    // 0x142360d26: sbb r13d, eax
    r13 = t171;

    // 0x142360d29: shl r13, 0x23
    r13 = t172;

    // 0x142360d2d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6361;

    // 0x142360d34: sub rcx, rdx
    rcx = t173;

    // 0x142360d37: add rcx, r13
    rcx = t174;

    // 0x142360d3a: imul rcx, r10
    rcx = t175;

    // 0x142360d3e: add rdx, rcx
    rdx = t176;

    // 0x142360d41: mov rax, qword ptr [rbp - 8]
    rax = v6446;

    // 0x142360d45: sub rax, rdx
    rax = t177;

    // 0x142360d48: mov r10, rdx
    r10 = v7837;

    // 0x142360d4b: imul rax, r12
    rax = v7847;

    // 0x142360d4f: add rcx, rax
    rcx = t178;

    // 0x142360d52: neg rcx
    rcx = t179;

    // 0x142360d55: mov r9, rcx
    r9 = v7869;

    // 0x142360d58: imul r9, r15
    r9 = t180;

    // 0x142360d66: mov r11, rbx
    r11 = v7698;

    // 0x142360d69: and r11, rdx
    r11 = t181;

    // 0x142360d6c: and r8, rdx
    r8 = t182;

    // 0x142360d6f: shr rbx, 0x25
    rbx = t183;

    // 0x142360d7a: or r13d, ebx
    r13 = t184;

    // 0x142360d80: adc esi, ebx
    rsi = t185;

    // 0x142360d82: and rdi, rdx
    rdi = t186;

    // 0x142360d88: sbb esi, r13d
    rsi = t187;

    // 0x142360d95: mov r8, qword ptr [rbp - 0x88]
    r8 = v5606;

    // 0x142360d9c: mov r11, qword ptr [rbp - 0x58]
    r11 = v6597;

    // 0x142360da4: shl rsi, 0x25
    rsi = t188;

    // 0x142360da8: sub rdi, r10
    rdi = t189;

    // 0x142360dab: sub rdi, rax
    rdi = t190;

    // 0x142360dae: add rdi, rsi
    rdi = t191;

    // 0x142360db1: add rax, r10
    rax = t192;

    // 0x142360db4: sub rdi, r9
    rdi = t193;

    // 0x142360db7: sub rcx, r9
    rcx = t194;

    // 0x142360dba: add rax, r9
    rax = t195;

    // 0x142360dbd: imul rdi, qword ptr [rbp - 0x48]
    rdi = v8022;

    // 0x142360dc2: sub rcx, rdi
    rcx = t196;

    // 0x142360dc5: add rax, rdi
    rax = t197;

    // 0x142360dc8: mov r12, qword ptr [rbp - 0x78]
    r12 = v7454;

    // 0x142360dd0: add rax, rcx
    rax = v8058;

    // 0x142360de4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2796;

    // 0x142360df3: mov r15, qword ptr [rbp - 0x188]
    r15 = v3273;

    // 0x142360dfa: mov rcx, r15
    rcx = v8103;

    // 0x142360dfd: or rcx, rdx
    rcx = v8096;

    // 0x142360e00: mov r8, qword ptr [rbp - 0x148]
    r8 = v4966;

    // 0x142360e07: or rcx, r8
    rcx = v8114;

    // 0x142360e0a: mov r9, qword ptr [rbp - 0x30]
    r9 = v2911;

    // 0x142360e0e: lea rdx, [rdi + r9]
    rdx = v8082;

    // 0x142360e12: imul rcx, rdx
    rcx = t198;

    // 0x142360e16: sub rdi, rcx
    rdi = t199;

    // 0x142360e19: add rdi, qword ptr [rbp - 0x60]
    rdi = t200;

    // 0x142360e1d: add rcx, qword ptr [rbp - 0xa0]
    rcx = t201;

    // 0x142360e28: add rcx, rdi
    rcx = v8147;

    // 0x142360e2b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4175;

    // 0x142360e32: or rdx, qword ptr [rbp - 0x160]
    rdx = t202;

    // 0x142360e39: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6374;

    // 0x142360e40: sub rsi, r9
    rsi = v8176;

    // 0x142360e45: or rdx, qword ptr [rbp - 0x168]
    rdx = t203;

    // 0x142360e4c: setne dil
    rdi = t204;

    // 0x142360e50: and edi, dword ptr [rbp - 0x50]
    rdi = t205;

    // 0x142360e53: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4948;

    // 0x142360e5a: or rdx, qword ptr [rbp - 0xc0]
    rdx = v8210;

    // 0x142360e61: or rdx, rdi
    rdx = t206;

    // 0x142360e64: or rdx, r8
    rdx = t207;

    // 0x142360e67: imul rdx, rsi
    rdx = t208;

    // 0x142360e6b: add rdx, r9
    rdx = v8233;

    // 0x142360e6e: mov r13, rdx
    r13 = v8237;

    // 0x142360e71: mov r8, qword ptr [rbp - 0x170]
    r8 = v3651;

    // 0x142360e78: or r8, qword ptr [rbp - 0x178]
    r8 = v3457;

    // 0x142360e7f: mov r10, qword ptr [rbp - 0x68]
    r10 = v6387;

    // 0x142360e83: mov rdx, r10
    rdx = v8256;

    // 0x142360e86: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6417;

    // 0x142360e8d: sub rdx, rsi
    rdx = v8258;

    // 0x142360e90: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4736;

    // 0x142360e97: or edi, r11d
    rdi = t209;

    // 0x142360e9a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4503;

    // 0x142360ea1: or edi, r9d
    rdi = t210;

    // 0x142360ea4: or r8, qword ptr [rbp - 0x180]
    r8 = v3559;

    // 0x142360eab: mov r8, qword ptr [rbp - 0x40]
    r8 = v3408;

    // 0x142360eaf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7140;

    // 0x142360eba: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7677;

    // 0x142360ec2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7478;

    // 0x142360ee2: mov rbx, r8
    rbx = v8297;

    // 0x142360ee5: setne al
    rax = t211;

    // 0x142360ef1: or rax, r12
    rax = v8066;

    // 0x142360ef8: add rax, rsi
    rax = v8260;

    // 0x142360f02: mov rax, qword ptr [rbp - 0x20]
    rax = v5808;

    // 0x142360f17: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6400;

    // 0x142360f1b: mov rdx, rsi
    rdx = v8447;

    // 0x142360f1e: imul rdx, rax
    rdx = t212;

    // 0x142360f22: mov r8, qword ptr [rbp - 8]
    r8 = v6446;

    // 0x142360f26: add r8, rdx
    r8 = v8451;

    // 0x142360f29: add rdx, r10
    rdx = t213;

    // 0x142360f2c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7235;

    // 0x142360f30: imul rcx, r8
    rcx = t214;

    // 0x142360f34: sub rdx, rcx
    rdx = t215;

    // 0x142360f37: imul rdx, r9
    rdx = v8479;

    // 0x142360f3b: mov rdi, r9
    rdi = v8280;

    // 0x142360f3e: add rdx, rcx
    rdx = t216;

    // 0x142360f4b: imul rcx, rsi
    rcx = t217;

    // 0x142360f52: imul rax, rsi
    rax = t218;

    // 0x142360f56: add rcx, rdx
    rcx = t219;

    // 0x142360f59: sub rax, rdx
    rax = t220;

    // 0x142360f5c: sub r8, rdx
    r8 = t221;

    // 0x142360f5f: mov rdx, rax
    rdx = v8526;

    // 0x142360f62: imul rdx, r11
    rdx = t222;

    // 0x142360f66: add rcx, rdx
    rcx = t223;

    // 0x142360f69: sub r8, rdx
    r8 = t224;

    // 0x142360f6c: sub rax, rdx
    rax = t225;

    // 0x142360f6f: mov r9, qword ptr [rbp - 0x48]
    r9 = v4756;

    // 0x142360f73: mov rdx, r8
    rdx = v8556;

    // 0x142360f76: imul rdx, r9
    rdx = v8574;

    // 0x142360f7a: add rcx, rdx
    rcx = t226;

    // 0x142360f7d: sub rax, rdx
    rax = t227;

    // 0x142360f84: add rax, rcx
    rax = v8580;

    // 0x142360f8e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6627;

    // 0x142360f92: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6800;

    // 0x142360f99: sub rdx, rcx
    rdx = t228;

    // 0x142360fa6: add rax, rdx
    rax = t229;

    // 0x142360fb0: mov rdx, rcx
    rdx = v8641;

    // 0x142360fc0: imul rax, r11
    rax = t230;

    // 0x142360fc4: add rcx, rax
    rcx = t231;

    // 0x142360fd8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3232;

    // 0x142360fdc: imul rax, rcx
    rax = v8684;

    // 0x142360fea: imul rdx, rcx
    rdx = v8692;

    // 0x142360ffb: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t232;

    // 0x142361003: sub rdx, rcx
    rdx = t233;

    // 0x142361010: add rsi, rdx
    rsi = t234;

    // 0x142361013: imul rsi, rdi
    rsi = v8722;

    // 0x142361017: sub rdx, rsi
    rdx = t235;

    // 0x142361024: add rdi, rdx
    rdi = t236;

    // 0x142361027: imul rdi, r11
    rdi = t237;

    // 0x14236102b: sub rdx, rdi
    rdx = t238;

    // 0x142361038: add r8, rdx
    r8 = t239;

    // 0x14236103b: imul r8, r9
    r8 = v8766;

    // 0x14236103f: sub rdx, r8
    rdx = t240;

    // 0x14236104c: add r9, rdx
    r9 = t241;

    // 0x142361054: sub rdx, r9
    rdx = v8778;

    // 0x142361061: add r10, rdx
    r10 = t242;

    // 0x142361073: add rax, rcx
    rax = t243;

    // 0x142361076: add rax, rsi
    rax = t244;

    // 0x142361079: add rax, rdi
    rax = t245;

    // 0x14236107c: add rax, r8
    rax = t246;

    // 0x14236107f: add rax, r9
    rax = v8854;

    // 0x142361082: add rax, r10
    rax = v8862;

    // 0x14236108f: add rcx, rax
    rcx = t247;

    // 0x142361092: add rcx, qword ptr [rbp - 0x10]
    rcx = t248;

    // 0x142361096: mov r12, rbx
    r12 = v8382;

    // 0x1423610a0: pop rbp
    rbp = v2057;

    // 0x1403a17a8: mov rsp, r12
    rsp = v8896;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8323;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8336;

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
    r9 = v8072;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8159;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8245;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8413;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8432;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8600;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8930;

    // 0x14014ff7b: mov rax, rcx
    rax = v8924;

    // 0x14014ff88: mov r10, rsi
    r10 = v9058;

    // 0x14014ff8b: imul r10, r8
    r10 = t249;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9066;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t250;

    // 0x14014ff96: mov rcx, r10
    rcx = v9066;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t251;

    // 0x14014ff9d: shr rbx, cl
    rbx = t252;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8980;

    // 0x14014ffa3: xor rbx, r10
    rbx = t253;

    // 0x14014ffa6: imul rbx, r8
    rbx = t254;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t255;

    // 0x14014ffad: shl rax, 0x30
    rax = t256;

    // 0x14014ffb1: or rax, r9
    rax = t257;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t258;

    // 0x14014ffc9: neg rcx
    rcx = t259;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t260;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t261;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t262;

    // 0x14014fff8: imul rdx, rbx
    rdx = t263;

    // 0x140150003: sub r9, rdx
    r9 = t264;

    // 0x140150006: mov rdx, rax
    rdx = v9122;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x140441577: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171c46c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171c47d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14235fd66: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14235fd96: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2800;

    // 0x14235fda4: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x14235fda8: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2820;

    // 0x14235fe2f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2995;

    // 0x14235fe62: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2977;

    // 0x14235fe7e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3095;

    // 0x14235fe98: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2911;

    // 0x14235fecc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14235fed2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3217;

    // 0x14235fedb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3232;

    // 0x14235fef2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd50711d5085d1a9;

    // 0x14235fef9: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3273;

    // 0x14235ff0d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd50711d5085d1aa;

    // 0x14235ffad: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3457;

    // 0x14235ffbe: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3342;

    // 0x14235ffe7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3433;

    // 0x14235fffe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3559;

    // 0x142360047: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3651;

    // 0x14236005f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3673;

    // 0x14236007c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2ca760f86aab09c;

    // 0x142360085: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3736;

    // 0x1423600c1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3827;

    // 0x1423600c8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v3408;

    // 0x14236013e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t349;
    *(uint8_t*)0x7fff001fecd6 = t350;
    *(uint8_t*)0x7fff001fecd5 = t351;
    *(uint8_t*)0x7fff001fecd4 = t352;
    *(uint8_t*)0x7fff001fecd3 = t353;
    *(uint8_t*)0x7fff001fecd2 = t354;
    *(uint8_t*)0x7fff001fecd1 = t355;
    *(uint64_t*)0x7fff001fecd0 = v3972;

    // 0x14236014f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v3859;

    // 0x142360178: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v3959;

    // 0x142360189: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t370;
    *(uint8_t*)0x7fff001fecce = t371;
    *(uint8_t*)0x7fff001feccd = t372;
    *(uint8_t*)0x7fff001feccc = t373;
    *(uint8_t*)0x7fff001feccb = t374;
    *(uint8_t*)0x7fff001fecca = t375;
    *(uint8_t*)0x7fff001fecc9 = t376;
    *(uint64_t*)0x7fff001fecc8 = v4074;

    // 0x1423601d7: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t377;
    *(uint8_t*)0x7fff001fecde = t378;
    *(uint8_t*)0x7fff001fecdd = t379;
    *(uint8_t*)0x7fff001fecdc = t380;
    *(uint8_t*)0x7fff001fecdb = t381;
    *(uint8_t*)0x7fff001fecda = t382;
    *(uint8_t*)0x7fff001fecd9 = t383;
    *(uint64_t*)0x7fff001fecd8 = v4175;

    // 0x142360210: and edx, edi
    *(bytes<0>*)<sym> = t384;

    // 0x142360212: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t385;
    *(uint8_t*)0x7fff001fed7e = t386;
    *(uint8_t*)0x7fff001fed7d = t387;
    *(uint8_t*)0x7fff001fed7c = t388;
    *(uint8_t*)0x7fff001fed7b = t389;
    *(uint8_t*)0x7fff001fed7a = t390;
    *(uint8_t*)0x7fff001fed79 = t391;
    *(uint64_t*)0x7fff001fed78 = v4240;

    // 0x142360269: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t392;
    *(uint8_t*)0x7fff001fecf6 = t393;
    *(uint8_t*)0x7fff001fecf5 = t394;
    *(uint8_t*)0x7fff001fecf4 = t395;
    *(uint8_t*)0x7fff001fecf3 = t396;
    *(uint8_t*)0x7fff001fecf2 = t397;
    *(uint8_t*)0x7fff001fecf1 = t398;
    *(uint64_t*)0x7fff001fecf0 = v4197;

    // 0x14236028f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t399;
    *(uint8_t*)0x7fff001fecfe = t400;
    *(uint8_t*)0x7fff001fecfd = t401;
    *(uint8_t*)0x7fff001fecfc = t402;
    *(uint8_t*)0x7fff001fecfb = t403;
    *(uint8_t*)0x7fff001fecfa = t404;
    *(uint8_t*)0x7fff001fecf9 = t405;
    *(uint64_t*)0x7fff001fecf8 = v4316;

    // 0x1423602ee: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4503;

    // 0x14236039a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x40;
    *(uint8_t*)0x7fff001fed06 = 0x8f;
    *(uint8_t*)0x7fff001fed05 = 0xa1;
    *(uint8_t*)0x7fff001fed04 = 0x26;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0x96;
    *(uint8_t*)0x7fff001fed01 = 0x7d;
    *(uint64_t*)0x7fff001fed00 = v4626;

    // 0x1423603ae: and r14d, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x1423603b1: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t407;
    *(uint8_t*)0x7fff001fed66 = t408;
    *(uint8_t*)0x7fff001fed65 = t409;
    *(uint8_t*)0x7fff001fed64 = t410;
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint64_t*)0x7fff001fed60 = v4736;

    // 0x1423603c1: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4501;

    // 0x1423603c8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4756;

    // 0x142360416: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc11189bd17d9ba1b;

    // 0x14236042a: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4888;

    // 0x142360440: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4917;

    // 0x142360447: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4935;

    // 0x14236044e: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4948;

    // 0x142360458: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t414;
    *(uint8_t*)0x7fff001fecee = t415;
    *(uint8_t*)0x7fff001feced = t416;
    *(uint8_t*)0x7fff001fecec = t417;
    *(uint8_t*)0x7fff001feceb = t418;
    *(uint8_t*)0x7fff001fecea = t419;
    *(uint8_t*)0x7fff001fece9 = t420;
    *(uint64_t*)0x7fff001fece8 = v4966;

    // 0x142360472: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t421;
    *(uint8_t*)0x7fff001feda6 = t422;
    *(uint8_t*)0x7fff001feda5 = t423;
    *(uint8_t*)0x7fff001feda4 = t424;
    *(uint8_t*)0x7fff001feda3 = t425;
    *(uint8_t*)0x7fff001feda2 = t426;
    *(uint8_t*)0x7fff001feda1 = t427;
    *(uint64_t*)0x7fff001feda0 = v5007;

    // 0x142360494: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v5033;

    // 0x14236055a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5275;

    // 0x142360610: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v5305;

    // 0x142360663: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x37;
    *(uint8_t*)0x7fff001fedae = 0x89;
    *(uint8_t*)0x7fff001fedad = 0xa3;
    *(uint8_t*)0x7fff001fedac = 0xb1;
    *(uint8_t*)0x7fff001fedab = 0x2d;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x61;
    *(uint64_t*)0x7fff001feda8 = v5606;

    // 0x142360684: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x9c;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0xf;
    *(uint8_t*)0x7fff001fed84 = 0xf6;
    *(uint8_t*)0x7fff001fed83 = 0xcf;
    *(uint8_t*)0x7fff001fed82 = 0x3c;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x1423606c3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x1423606e5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t435;
    *(uint8_t*)0x7fff001fed1e = t436;
    *(uint8_t*)0x7fff001fed1d = t437;
    *(uint8_t*)0x7fff001fed1c = t438;
    *(uint8_t*)0x7fff001fed1b = t439;
    *(uint8_t*)0x7fff001fed1a = t440;
    *(uint8_t*)0x7fff001fed19 = t441;
    *(uint64_t*)0x7fff001fed18 = v5755;

    // 0x1423606fa: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v5770;

    // 0x14236070b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v5787;

    // 0x14236071e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v5808;

    // 0x142360737: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5836;

    // 0x142360792: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423607cf: cmp qword ptr [rbp - 8], r8
    *(bytes<0>*)<sym> = v5836;

    // 0x1423607d6: cmp rdx, r8
    *(bytes<0>*)<sym> = v5889;

    // 0x1423607f9: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x142360836: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360842: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360850: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x73ee7ac;

    // 0x14236085a: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x1f;
    *(uint8_t*)0x7fff001fed36 = 0xec;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xb6;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v6320;

    // 0x142360865: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v6333;

    // 0x142360874: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t470;
    *(uint8_t*)0x7fff001fed46 = t471;
    *(uint8_t*)0x7fff001fed45 = t472;
    *(uint8_t*)0x7fff001fed44 = t473;
    *(uint8_t*)0x7fff001fed43 = t474;
    *(uint8_t*)0x7fff001fed42 = t475;
    *(uint8_t*)0x7fff001fed41 = t476;
    *(uint64_t*)0x7fff001fed40 = v6348;

    // 0x142360882: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v6361;

    // 0x142360890: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t484;
    *(uint8_t*)0x7fff001fed16 = t485;
    *(uint8_t*)0x7fff001fed15 = t486;
    *(uint8_t*)0x7fff001fed14 = t487;
    *(uint8_t*)0x7fff001fed13 = t488;
    *(uint8_t*)0x7fff001fed12 = t489;
    *(uint8_t*)0x7fff001fed11 = t490;
    *(uint64_t*)0x7fff001fed10 = v6374;

    // 0x14236089e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t491;
    *(uint8_t*)0x7fff001fedce = t492;
    *(uint8_t*)0x7fff001fedcd = t493;
    *(uint8_t*)0x7fff001fedcc = t494;
    *(uint8_t*)0x7fff001fedcb = t495;
    *(uint8_t*)0x7fff001fedca = t496;
    *(uint8_t*)0x7fff001fedc9 = t497;
    *(uint64_t*)0x7fff001fedc8 = v6387;

    // 0x1423608a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v6400;

    // 0x1423608bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6417;

    // 0x1423608e9: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6446;

    // 0x142360906: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0x73;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v6485;

    // 0x142360969: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x14;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v6597;

    // 0x14236097b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x26;
    *(uint8_t*)0x7fff001fee1e = 0xdb;
    *(uint8_t*)0x7fff001fee1d = 0x23;
    *(uint8_t*)0x7fff001fee1c = 0x6f;
    *(uint8_t*)0x7fff001fee1b = 0xcf;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0xef;
    *(uint64_t*)0x7fff001fee18 = v6627;

    // 0x142360a17: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t505;
    *(uint8_t*)0x7fff001fed8e = t506;
    *(uint8_t*)0x7fff001fed8d = t507;
    *(uint8_t*)0x7fff001fed8c = t508;
    *(uint8_t*)0x7fff001fed8b = t509;
    *(uint8_t*)0x7fff001fed8a = t510;
    *(uint8_t*)0x7fff001fed89 = t511;
    *(uint64_t*)0x7fff001fed88 = v6800;

    // 0x142360b33: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t512;
    *(uint8_t*)0x7fff001fee26 = t513;
    *(uint8_t*)0x7fff001fee25 = t514;
    *(uint8_t*)0x7fff001fee24 = t515;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
    *(uint64_t*)0x7fff001fee20 = v7140;

    // 0x142360b98: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0xbb;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0xd8;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0x1f;
    *(uint64_t*)0x7fff001fed98 = v7239;

    // 0x142360baf: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v7261;

    // 0x142360c41: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t519;
    *(uint8_t*)0x7fff001feda6 = t520;
    *(uint8_t*)0x7fff001feda5 = t521;
    *(uint8_t*)0x7fff001feda4 = t522;
    *(uint8_t*)0x7fff001feda3 = t523;
    *(uint8_t*)0x7fff001feda2 = t524;
    *(uint8_t*)0x7fff001feda1 = t525;
    *(uint64_t*)0x7fff001feda0 = v7478;

    // 0x142360c52: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7454;

    // 0x142360c66: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t526;
    *(uint8_t*)0x7fff001fedfe = t527;
    *(uint8_t*)0x7fff001fedfd = t528;
    *(uint8_t*)0x7fff001fedfc = t529;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v7235;

    // 0x142360cd5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v7677;

    // 0x142360d17: or eax, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x142360d1a: cmp r9, rdx
    *(bytes<0>*)<sym> = t538;

    // 0x142360d1d: adc r13d, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x142360d23: cmp r9, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x142360d26: sbb r13d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x142360d7a: or r13d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x142360d7d: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360d80: adc esi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x142360d85: cmp r8, rdi
    *(bytes<0>*)<sym> = t543;

    // 0x142360d88: sbb esi, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x142360da0: mov qword ptr [rdx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7970;

    // 0x142360e50: and edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t545;

    // 0x142360e97: or edi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x142360ea1: or edi, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x142360eb3: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v8299;

    // 0x142360eb6: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v7517;

    // 0x142360ebe: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v8323;

    // 0x142360ec9: mov qword ptr [r8 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t569;
    *(uint8_t*)0x7fff001fee8e = t570;
    *(uint8_t*)0x7fff001fee8d = t571;
    *(uint8_t*)0x7fff001fee8c = t572;
    *(uint8_t*)0x7fff001fee8b = t573;
    *(uint8_t*)0x7fff001fee8a = t574;
    *(uint8_t*)0x7fff001fee89 = t575;
    *(uint64_t*)0x7fff001fee88 = v8336;

    // 0x142360ecd: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t576;
    *(uint8_t*)0x7fff001fef2e = t577;
    *(uint8_t*)0x7fff001fef2d = t578;
    *(uint8_t*)0x7fff001fef2c = t579;
    *(uint8_t*)0x7fff001fef2b = t580;
    *(uint8_t*)0x7fff001fef2a = t581;
    *(uint8_t*)0x7fff001fef29 = t582;
    *(uint64_t*)0x7fff001fef28 = v8072;

    // 0x142360ed4: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v8159;

    // 0x142360edb: mov qword ptr [r8 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t590;
    *(uint8_t*)0x7fff001fef3e = t591;
    *(uint8_t*)0x7fff001fef3d = t592;
    *(uint8_t*)0x7fff001fef3c = t593;
    *(uint8_t*)0x7fff001fef3b = t594;
    *(uint8_t*)0x7fff001fef3a = t595;
    *(uint8_t*)0x7fff001fef39 = t596;
    *(uint64_t*)0x7fff001fef38 = v8245;

    // 0x142360efb: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8413;

    // 0x142360f06: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t597;
    *(uint8_t*)0x7fff001fef96 = t598;
    *(uint8_t*)0x7fff001fef95 = t599;
    *(uint8_t*)0x7fff001fef94 = t600;
    *(uint8_t*)0x7fff001fef93 = t601;
    *(uint8_t*)0x7fff001fef92 = t602;
    *(uint8_t*)0x7fff001fef91 = t603;
    *(uint64_t*)0x7fff001fef90 = v8432;

    // 0x142360f87: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v8600;

    // 0x142360fc7: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v8665;

    // 0x1403a17ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403a17b0;

    // 0x1403a17b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403a17bc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t618;
    *(uint8_t*)0x7fff001feff6 = t619;
    *(uint8_t*)0x7fff001feff5 = t620;
    *(uint8_t*)0x7fff001feff4 = t621;
    *(uint8_t*)0x7fff001feff3 = t622;
    *(uint8_t*)0x7fff001feff2 = t623;
    *(uint8_t*)0x7fff001feff1 = t624;
    *(uint64_t*)0x7fff001feff0 = v8936;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t625;
    *(uint8_t*)0x7fff001fefee = t626;
    *(uint8_t*)0x7fff001fefed = t627;
    *(uint8_t*)0x7fff001fefec = t628;
    *(uint8_t*)0x7fff001fefeb = t629;
    *(uint8_t*)0x7fff001fefea = t630;
    *(uint8_t*)0x7fff001fefe9 = t631;
    *(uint64_t*)0x7fff001fefe8 = v8944;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t632;
    *(uint8_t*)0x7fff001fefe6 = t633;
    *(uint8_t*)0x7fff001fefe5 = t634;
    *(uint8_t*)0x7fff001fefe4 = t635;
    *(uint8_t*)0x7fff001fefe3 = t636;
    *(uint8_t*)0x7fff001fefe2 = t637;
    *(uint8_t*)0x7fff001fefe1 = t638;
    *(uint64_t*)0x7fff001fefe0 = v8976;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v8974;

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
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;
```
