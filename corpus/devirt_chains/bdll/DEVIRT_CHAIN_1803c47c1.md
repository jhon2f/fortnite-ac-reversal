# Devirtualized pseudocode — chain bdll_1803c47c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c47c1` |
| seed | `0xc7adf02368cb7dc3` |
| insns_emulated | `3867` |
| expected_insns | `3725` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1118 |
| raw mem_writes | 6633 |
| stmts after lifting | 2627 |
| constant-only writes before fold | 1429 |
| constant-only writes after fold  | 1429 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 760 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b20
```

## CSE common sub-expressions

```
    t1 = (v2969 ^ v2967)
    t2 = (v2973 * v2967)
    t3 = (v2984 >> 0x3c)
    t4 = (v2993 >> 0x20)
    t5 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
    t6 = (v3011 ^ v3009)
    t7 = (v3015 * v3009)
    t8 = (v3026 >> 0x3c)
    t9 = (v3035 >> 0x20)
   t10 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t11 = (v3002 ^ v2980)
   t12 = (v3051 * v2967)
   t13 = (v3044 ^ v3022)
   t14 = (v3062 * v3009)
   t15 = (v3058 ^ v3069)
   t16 = concat(extract<63:8>(v3022), ((v3088 == 1) ? 0x1 : 0x0))
   t17 = (v3107 ^ v3092)
   t18 = (v3109 * v3092)
   t19 = (v3120 >> 0x3c)
   t20 = (v3129 >> 0x20)
   t21 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t22 = (v3138 ^ v3116)
   t23 = (v3145 * v3092)
   t24 = (v3152 ^ v3069)
   t25 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t26 = (v3195 ^ v3193)
   t27 = (v3197 * v3193)
   t28 = (v3208 >> 0x3c)
   t29 = (v3217 >> 0x20)
   t30 = (v3219 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t31 = (v3226 ^ v3204)
   t32 = (v3233 * v3193)
   t33 = (v3240 ^ v3069)
   t34 = concat(0x0, ((v3266 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3299)
   t36 = concat(extract<63:8>(v3300), (((v3088 == 1) ? 0x1 : 0x0) & ((v3266 == 1) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v3300), 0x0)
   t38 = (v3767 & v3754)
   t39 = (0x8 + v3533)
   t40 = (v3776 & v3754)
   t41 = (v3785 >> 0x23)
   t42 = zext<?>(v3802)
   t43 = (v3803 << 0x23)
   t44 = (v3811 | v3778)
   t45 = (v3827 - v3818)
   t46 = (v3843 - v3818)
   t47 = (v3818 + v3837)
   t48 = (v3845 - v3837)
   t49 = concat(0x0, (((v3189 == 1) ? 0x1 : 0x0) & ((v3088 == 1) ? 0x1 : 0x0)))
   t50 = zext<?>(v3914)
   t51 = zext<?>(v3917)
   t52 = (v3898 * v3918)
   t53 = (v3925 + v3861)
   t54 = (v3975 * v3918)
   t55 = (v4219 + v4211)
   t56 = (v4040 * v3918)
   t57 = (v4231 + v4211)
   t58 = (v4097 * v3918)
   t59 = (v4243 + v4211)
   t60 = (v4172 * v3918)
   t61 = (v4255 + v4211)
   t62 = (v4312 * v3918)
   t63 = (v4338 + v4324)
   t64 = (v5347 ^ v5343)
   t65 = (v5349 * v5343)
   t66 = (v5360 >> 0x3c)
   t67 = (v5369 >> 0x20)
   t68 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t69 = (v5378 ^ v5356)
   t70 = (v5395 * v5343)
   t71 = (v5408 ^ v5406)
   t72 = (v5412 * v5406)
   t73 = (v5423 >> 0x3c)
   t74 = (v5432 >> 0x20)
   t75 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
   t76 = (v5441 ^ v5419)
   t77 = (v5448 * v5406)
   t78 = (v5455 ^ v5402)
   t79 = (v5470 ^ v5463)
   t80 = (v5485 ^ v5483)
   t81 = (v5487 * v5483)
   t82 = (v5498 >> 0x3c)
   t83 = (v5507 >> 0x20)
   t84 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t85 = (v5516 ^ v5494)
   t86 = (v5523 * v5483)
   t87 = (v5530 ^ v5402)
   t88 = (v5541 ^ v5534)
   t89 = concat(extract<63:8>(v5494), ((v5548 == 0) ? 0x1 : 0x0))
   t90 = (v5543 | v5472)
   t91 = concat(0x0, ((v5557 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((v5557 == 1) ? 0x1 : 0x0) & 0x1))
   t93 = (v5570 ^ v5568)
   t94 = (v5572 * v5568)
   t95 = (v5583 >> 0x3c)
   t96 = (v5592 >> 0x20)
   t97 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
   t98 = (v5601 ^ v5579)
   t99 = (v5608 * v5568)
  t100 = (v5615 ^ v5402)
  t101 = concat(0x0, ((v5641 == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v5579), ((v5641 == 0) ? 0x1 : 0x0))
  t103 = (v5651 ^ v5649)
  t104 = (v5653 * v5649)
  t105 = (v5664 >> 0x3c)
  t106 = (v5673 >> 0x20)
  t107 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t108 = zext<?>(v5690)
  t109 = zext<?>(v5693)
  t110 = (v5682 ^ v5660)
  t111 = (v5712 * v5649)
  t112 = (v5719 ^ v5402)
  t113 = (v5723 - v5730)
  t114 = (v5748 ^ v5746)
  t115 = (v5750 * v5746)
  t116 = (v5761 >> 0x3c)
  t117 = (v5770 >> 0x20)
  t118 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t119 = (v5786 + v5738)
  t120 = (v5779 ^ v5757)
  t121 = (v5796 * v5746)
  t122 = (v5803 ^ v3069)
  t123 = (v5788 * v5694)
  t124 = (v5807 - v5730)
  t125 = (v5730 + v5814)
  t126 = (v5818 - v5814)
  t127 = (v5865 - v5826)
  t128 = (v5902 + v5894)
  t129 = (v5826 + v3442)
  t130 = (v5928 + v5920)
  t131 = (v5963 ^ v5961)
  t132 = (v5965 * v5961)
  t133 = (v5976 >> 0x3c)
  t134 = (v5985 >> 0x20)
  t135 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
  t136 = (v5410 ^ v6001)
  t137 = (v6003 * v6001)
  t138 = (v6014 >> 0x3c)
  t139 = (v6023 >> 0x20)
  t140 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
  t141 = (v5994 ^ v5972)
  t142 = (v6039 * v5961)
  t143 = (v6032 ^ v6010)
  t144 = (v6050 * v6001)
  t145 = concat(extract<63:8>(v5579), (((v5641 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)))
  t146 = zext<?>(v6081)
  t147 = zext<?>(v6084)
  t148 = concat(extract<63:8>(v6085), (extract<7:0>(v6084) ^ 0x9d))
  t149 = concat(extract<63:8>(v6085), ((extract<7:0>(v6084) ^ 0x9d) + 0x86))
  t150 = (v6109 >> (zext<64>(((extract<7:0>(v6084) ^ 0x9d) + 0x86)) & 0x3f))
  t151 = concat(extract<63:8>(v5579), ((((v5641 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)) | ((v5548 == 0) ? 0x1 : 0x0)))
  t152 = (v6132 - v6111)
  t153 = zext<?>(v6156)
  t154 = (v6157 * v6134)
  t155 = (v6159 + v6142)
  t156 = (v6574 - v6194)
  t157 = (v6057 ^ v6046)
  t158 = (v6801 ^ v6794)
  t159 = (v6810 + v6803)
  t160 = zext<?>(v6820)
  t161 = (v6812 + v6821)
  t162 = (v6812 | v6821)
  t163 = (v6825 - v6827)
  t164 = (v6823 & v6876)
  t165 = (v6834 & v6876)
  t166 = concat(0x0, (((~(v6901) & ~(v6905)) == 1) ? 0x1 : 0x0))
  t167 = (v6836 & v6876)
  t168 = zext<?>(v6924)
  t169 = (v6925 << 0x29)
  t170 = (v6909 - v6957)
  t171 = (v6959 + v6950)
  t172 = (v6975 * v6844)
  t173 = (v6983 - v6872)
  t174 = (v6967 * v6999)
  t175 = (v6977 - v6957)
  t176 = (v6957 + v7001)
  t177 = (v7005 - v7001)
  t178 = (v6991 - v7001)
  t179 = (v7073 * v7075)
  t180 = (v7105 - v7095)
  t181 = (v7107 * v6999)
  t182 = (v7077 - v7095)
  t183 = (v7119 - v7115)
  t184 = (v7141 - v7095)
  t185 = (v7148 - v7115)
  t186 = (v7172 + v7164)
  t187 = (v7115 + v7095)
  t188 = (v7210 * v7212)
  t189 = (v7212 - v7218)
  t190 = (v7232 ^ v6794)
  t191 = (v7228 + v7218)
  t192 = (v7234 - v7241)
  t193 = (v7257 + v7249)
  t194 = (v7259 * v6999)
  t195 = (v7267 + v7241)
  t196 = (v7214 - v7271)
  t197 = (v6567 - v7291)
  t198 = (v7319 * v7321)
  t199 = (v7321 - v7103)
  t200 = (v7345 - v7341)
  t201 = (v7327 - v7359)
  t202 = (v7384 - v7341)
  t203 = (v7386 + v7377)
  t204 = (v7341 + v7355)
  t205 = (v7394 - v7355)
  t206 = (v7416 - v7402)
  t207 = (v7426 * v6999)
  t208 = (v7323 - v7402)
  t209 = (v7446 - v7434)
  t210 = (v7466 - v7434)
  t211 = (v7492 + v7484)
  t212 = (v7502 + v7482)
  t213 = (v7568 - v7542)
  t214 = zext<?>(v7629)
  t215 = zext<?>(v7634)
  t216 = zext<?>(v7642)
  t217 = zext<?>(v7645)
  t218 = (v7653 >> 0x1d)
  t219 = zext<?>(v7662)
  t220 = zext<?>(v7665)
  t221 = zext<?>(v7681)
  t222 = zext<?>(v7692)
  t223 = (v7682 << 0x1d)
  t224 = (v7700 | v7646)
  t225 = (v7714 >> 0x3a)
  t226 = concat(extract<63:8>(v7716), (extract<7:0>(v7716) + zext<?>(v7725)))
  t227 = (v7707 & v7859)
  t228 = zext<?>(v7869)
  t229 = (v7870 << 0x3a)
  t230 = (v7861 | v7872)
  t231 = (v7886 * v7879)
  t232 = (v7888 - v7343)
  t233 = (v7906 - v7343)
  t234 = (v8117 * v8125)
  t235 = (v8107 - v8127)
  t236 = (v8139 + v8131)
  t237 = (v8153 | v8125)
  t238 = (v8230 + v8222)
  t239 = -(v3613)
  t240 = (v8296 * v8289)
  t241 = (v8302 + v8298)
  t242 = (v8304 * v3574)
  t243 = (v8541 + v8127)
  t244 = (v8573 + v8565)
  t245 = (v8575 + v5942)
  t246 = (v8795 * v8793)
  t247 = (v8801 >> 0x20)
  t248 = (v8810 >> 0x3c)
  t249 = zext<?>(v8821)
  t250 = (v8819 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t251 = (v8824 ^ v8797)
  t252 = (v8831 * v8793)
  t253 = (v8838 ^ v8791)
  t254 = (v8789 << 0x9)
  t255 = (v8849 | v8625)
  t256 = zext<?>(v8864)
  t257 = (v8803 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t258 = (v8797 ^ v8867)
  t259 = (v8874 * v8793)
  t260 = (v8881 ^ v8791)
  t261 = (v8892 * v8842)
  t262 = -(v8894)
  t263 = (v8910 * v8842)
  t264 = -(v8912)
  t265 = (v8928 * v8842)
  t266 = -(v8930)
  t267 = (v8946 * v8842)
  t268 = -(v8948)
  t269 = (v8964 * v8885)
  t270 = (v8970 ^ v8791)
  t271 = (v8972 ^ v8966)
  t272 = (v8986 * v8842)
  t273 = (v8992 - v8988)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2247)
  t331 = extract<55:48>(v2247)
  t332 = extract<47:40>(v2247)
  t333 = extract<39:32>(v2247)
  t334 = extract<31:24>(v2247)
  t335 = extract<23:16>(v2247)
  t336 = extract<15:8>(v2247)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = (v3073 - v3080)
  t359 = extract<63:56>(v3013)
  t360 = extract<55:48>(v3013)
  t361 = extract<47:40>(v3013)
  t362 = extract<39:32>(v3013)
  t363 = extract<31:24>(v3013)
  t364 = extract<23:16>(v3013)
  t365 = extract<15:8>(v3013)
  t366 = extract<63:56>(v3069)
  t367 = extract<55:48>(v3069)
  t368 = extract<47:40>(v3069)
  t369 = extract<39:32>(v3069)
  t370 = extract<31:24>(v3069)
  t371 = extract<23:16>(v3069)
  t372 = extract<15:8>(v3069)
  t373 = (v3156 - v3174)
  t374 = (v3244 - v3251)
  t375 = extract<31:0>(v3090)
  t376 = extract<63:56>(v3455)
  t377 = extract<55:48>(v3455)
  t378 = extract<47:40>(v3455)
  t379 = extract<39:32>(v3455)
  t380 = extract<31:24>(v3455)
  t381 = extract<23:16>(v3455)
  t382 = extract<15:8>(v3455)
  t383 = extract<63:56>(v3481)
  t384 = extract<55:48>(v3481)
  t385 = extract<47:40>(v3481)
  t386 = extract<39:32>(v3481)
  t387 = extract<31:24>(v3481)
  t388 = extract<23:16>(v3481)
  t389 = extract<15:8>(v3481)
  t390 = extract<63:56>(v3507)
  t391 = extract<55:48>(v3507)
  t392 = extract<47:40>(v3507)
  t393 = extract<39:32>(v3507)
  t394 = extract<31:24>(v3507)
  t395 = extract<23:16>(v3507)
  t396 = extract<15:8>(v3507)
  t397 = extract<63:56>(v3520)
  t398 = extract<55:48>(v3520)
  t399 = extract<47:40>(v3520)
  t400 = extract<39:32>(v3520)
  t401 = extract<31:24>(v3520)
  t402 = extract<23:16>(v3520)
  t403 = extract<15:8>(v3520)
  t404 = extract<63:56>(v3535)
  t405 = extract<55:48>(v3535)
  t406 = extract<47:40>(v3535)
  t407 = extract<39:32>(v3535)
  t408 = extract<31:24>(v3535)
  t409 = extract<23:16>(v3535)
  t410 = extract<15:8>(v3535)
  t411 = extract<63:56>(v3548)
  t412 = extract<55:48>(v3548)
  t413 = extract<47:40>(v3548)
  t414 = extract<39:32>(v3548)
  t415 = extract<31:24>(v3548)
  t416 = extract<23:16>(v3548)
  t417 = extract<15:8>(v3548)
  t418 = extract<63:56>(v3574)
  t419 = extract<55:48>(v3574)
  t420 = extract<47:40>(v3574)
  t421 = extract<39:32>(v3574)
  t422 = extract<31:24>(v3574)
  t423 = extract<23:16>(v3574)
  t424 = extract<15:8>(v3574)
  t425 = extract<63:56>(v3613)
  t426 = extract<55:48>(v3613)
  t427 = extract<47:40>(v3613)
  t428 = extract<39:32>(v3613)
  t429 = extract<31:24>(v3613)
  t430 = extract<23:16>(v3613)
  t431 = extract<15:8>(v3613)
  t432 = extract<63:56>(v3533)
  t433 = extract<55:48>(v3533)
  t434 = extract<47:40>(v3533)
  t435 = extract<39:32>(v3533)
  t436 = extract<31:24>(v3533)
  t437 = extract<23:16>(v3533)
  t438 = extract<15:8>(v3533)
  t439 = (v3778 - v3769)
  t440 = (extract<31:0>(v3787) + zext<?>(v3796))
  t441 = (((v3189 == 1) ? 0x1 : 0x0) & ((v3088 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v3913)
  t443 = (extract<31:0>(v3268) & v3914)
  t444 = extract<63:56>(v3918)
  t445 = extract<55:48>(v3918)
  t446 = extract<47:40>(v3918)
  t447 = extract<39:32>(v3918)
  t448 = extract<31:24>(v3917)
  t449 = extract<23:16>(v3917)
  t450 = extract<15:8>(v3917)
  t451 = (v5619 - v5626)
  t452 = (((v5557 == 1) ? 0x1 : 0x0) & 0x1)
  t453 = zext<?>(v5689)
  t454 = (extract<31:0>(v5645) & v5690)
  t455 = extract<63:56>(v5694)
  t456 = extract<55:48>(v5694)
  t457 = extract<47:40>(v5694)
  t458 = extract<39:32>(v5694)
  t459 = extract<31:24>(v5693)
  t460 = extract<23:16>(v5693)
  t461 = extract<15:8>(v5693)
  t462 = extract<63:56>(v5942)
  t463 = extract<55:48>(v5942)
  t464 = extract<47:40>(v5942)
  t465 = extract<39:32>(v5942)
  t466 = extract<31:24>(v5942)
  t467 = extract<23:16>(v5942)
  t468 = extract<15:8>(v5942)
  t469 = extract<31:0>(v6057)
  t470 = (v6081 ^ extract<31:0>(v6046))
  t471 = extract<63:56>(v6111)
  t472 = extract<55:48>(v6111)
  t473 = extract<47:40>(v6111)
  t474 = extract<39:32>(v6111)
  t475 = extract<31:24>(v6111)
  t476 = extract<23:16>(v6111)
  t477 = extract<15:8>(v6111)
  t478 = ((((v5641 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)) | ((v5548 == 0) ? 0x1 : 0x0))
  t479 = zext<?>(v6155)
  t480 = extract<63:56>(v6588)
  t481 = extract<55:48>(v6588)
  t482 = extract<47:40>(v6588)
  t483 = extract<39:32>(v6588)
  t484 = extract<31:24>(v6588)
  t485 = extract<23:16>(v6588)
  t486 = extract<15:8>(v6588)
  t487 = extract<31:0>(v3455)
  t488 = (v6878 - v6885)
  t489 = (v6885 - v6909)
  t490 = (extract<31:0>(v6907) - zext<?>(v6918))
  t491 = extract<31:0>(v7343)
  t492 = (v7629 & 0x1fffffff)
  t493 = extract<31:0>((0x1 + v7343))
  t494 = (v7642 & 0x1fffffff)
  t495 = extract<31:0>(v7655)
  t496 = (v7662 & 0x1fffffff)
  t497 = (v7645 - v7634)
  t498 = (extract<31:0>(v7655) + zext<?>(v7675))
  t499 = (v7681 & 0x1fffffff)
  t500 = (v7692 - v7665)
  t501 = extract<63:56>(v7731)
  t502 = extract<55:48>(v7731)
  t503 = extract<47:40>(v7731)
  t504 = extract<39:32>(v7731)
  t505 = extract<31:24>(v7731)
  t506 = extract<23:16>(v7731)
  t507 = extract<15:8>(v7731)
  t508 = extract<63:56>(v7746)
  t509 = extract<55:48>(v7746)
  t510 = extract<47:40>(v7746)
  t511 = extract<39:32>(v7746)
  t512 = extract<31:24>(v7746)
  t513 = extract<23:16>(v7746)
  t514 = extract<15:8>(v7746)
  t515 = extract<63:56>(v7065)
  t516 = extract<55:48>(v7065)
  t517 = extract<47:40>(v7065)
  t518 = extract<39:32>(v7065)
  t519 = extract<31:24>(v7065)
  t520 = extract<23:16>(v7065)
  t521 = extract<15:8>(v7065)
  t522 = extract<63:56>(v7202)
  t523 = extract<55:48>(v7202)
  t524 = extract<47:40>(v7202)
  t525 = extract<39:32>(v7202)
  t526 = extract<31:24>(v7202)
  t527 = extract<23:16>(v7202)
  t528 = extract<15:8>(v7202)
  t529 = extract<63:56>(v7311)
  t530 = extract<55:48>(v7311)
  t531 = extract<47:40>(v7311)
  t532 = extract<39:32>(v7311)
  t533 = extract<31:24>(v7311)
  t534 = extract<23:16>(v7311)
  t535 = extract<15:8>(v7311)
  t536 = extract<63:56>(v7530)
  t537 = extract<55:48>(v7530)
  t538 = extract<47:40>(v7530)
  t539 = extract<39:32>(v7530)
  t540 = extract<31:24>(v7530)
  t541 = extract<23:16>(v7530)
  t542 = extract<15:8>(v7530)
  t543 = extract<63:56>(v7590)
  t544 = extract<55:48>(v7590)
  t545 = extract<47:40>(v7590)
  t546 = extract<39:32>(v7590)
  t547 = extract<31:24>(v7590)
  t548 = extract<23:16>(v7590)
  t549 = extract<15:8>(v7590)
  t550 = (extract<7:0>(v7716) + zext<?>(v7725))
  t551 = zext<?>(v7868)
  t552 = extract<63:56>(v7938)
  t553 = extract<55:48>(v7938)
  t554 = extract<47:40>(v7938)
  t555 = extract<39:32>(v7938)
  t556 = extract<31:24>(v7938)
  t557 = extract<23:16>(v7938)
  t558 = extract<15:8>(v7938)
  t559 = extract<63:56>(v8312)
  t560 = extract<55:48>(v8312)
  t561 = extract<47:40>(v8312)
  t562 = extract<39:32>(v8312)
  t563 = extract<31:24>(v8312)
  t564 = extract<23:16>(v8312)
  t565 = extract<15:8>(v8312)
  t566 = extract<63:56>(v8411)
  t567 = extract<55:48>(v8411)
  t568 = extract<47:40>(v8411)
  t569 = extract<39:32>(v8411)
  t570 = extract<31:24>(v8411)
  t571 = extract<23:16>(v8411)
  t572 = extract<15:8>(v8411)
  t573 = extract<63:56>(v8641)
  t574 = extract<55:48>(v8641)
  t575 = extract<47:40>(v8641)
  t576 = extract<39:32>(v8641)
  t577 = extract<31:24>(v8641)
  t578 = extract<23:16>(v8641)
  t579 = extract<15:8>(v8641)
  t580 = extract<63:56>(v8645)
  t581 = extract<55:48>(v8645)
  t582 = extract<47:40>(v8645)
  t583 = extract<39:32>(v8645)
  t584 = extract<31:24>(v8645)
  t585 = extract<23:16>(v8645)
  t586 = extract<15:8>(v8645)
  t587 = extract<63:56>(v8665)
  t588 = extract<55:48>(v8665)
  t589 = extract<47:40>(v8665)
  t590 = extract<39:32>(v8665)
  t591 = extract<31:24>(v8665)
  t592 = extract<23:16>(v8665)
  t593 = extract<15:8>(v8665)
  t594 = extract<63:56>(v8661)
  t595 = extract<55:48>(v8661)
  t596 = extract<47:40>(v8661)
  t597 = extract<39:32>(v8661)
  t598 = extract<31:24>(v8661)
  t599 = extract<23:16>(v8661)
  t600 = extract<15:8>(v8661)
  t601 = extract<63:56>(v8619)
  t602 = extract<55:48>(v8619)
  t603 = extract<47:40>(v8619)
  t604 = extract<39:32>(v8619)
  t605 = extract<31:24>(v8619)
  t606 = extract<23:16>(v8619)
  t607 = extract<15:8>(v8619)
  t608 = extract<63:56>(v8653)
  t609 = extract<55:48>(v8653)
  t610 = extract<47:40>(v8653)
  t611 = extract<39:32>(v8653)
  t612 = extract<31:24>(v8653)
  t613 = extract<23:16>(v8653)
  t614 = extract<15:8>(v8653)
  t615 = extract<31:0>(v8812)
  t616 = extract<7:0>(v8988)
  t617 = (0x2 * extract<7:0>(v8988))
  t618 = (0x3 * extract<7:0>(v8988))
  t619 = (0x4 * extract<7:0>(v8988))
  t620 = (0x5 * extract<7:0>(v8988))
  t621 = (0x6 * extract<7:0>(v8988))
  t622 = (0x7 * extract<7:0>(v8988))
  t623 = (0x8 * extract<7:0>(v8988))
  t624 = (0x9 * extract<7:0>(v8988))
  t625 = (0xa * extract<7:0>(v8988))
  t626 = (0xb * extract<7:0>(v8988))
  t627 = (0xc * extract<7:0>(v8988))
  t628 = (0xd * extract<7:0>(v8988))
  t629 = (0xe * extract<7:0>(v8988))
  t630 = (0xf * extract<7:0>(v8988))
  t631 = (0x10 * extract<7:0>(v8988))
  t632 = (0x11 * extract<7:0>(v8988))
  t633 = (0x12 * extract<7:0>(v8988))
  t634 = (0x13 * extract<7:0>(v8988))
  t635 = (0x14 * extract<7:0>(v8988))
  t636 = (0x15 * extract<7:0>(v8988))
  t637 = (0x16 * extract<7:0>(v8988))
  t638 = (0x17 * extract<7:0>(v8988))
  t639 = (0x18 * extract<7:0>(v8988))
  t640 = (0x19 * extract<7:0>(v8988))
  t641 = (0x1a * extract<7:0>(v8988))
  t642 = (0x1b * extract<7:0>(v8988))
  t643 = (0x1c * extract<7:0>(v8988))
  t644 = (0x1d * extract<7:0>(v8988))
  t645 = (0x1e * extract<7:0>(v8988))
  t646 = (0x1f * extract<7:0>(v8988))
  t647 = (0x20 * extract<7:0>(v8988))
  t648 = (0x21 * extract<7:0>(v8988))
  t649 = (0x22 * extract<7:0>(v8988))
  t650 = (0x23 * extract<7:0>(v8988))
  t651 = (0x24 * extract<7:0>(v8988))
  t652 = (0x25 * extract<7:0>(v8988))
  t653 = (0x26 * extract<7:0>(v8988))
  t654 = (0x27 * extract<7:0>(v8988))
  t655 = (0x28 * extract<7:0>(v8988))
  t656 = (0x29 * extract<7:0>(v8988))
  t657 = (0x2a * extract<7:0>(v8988))
  t658 = (0x2b * extract<7:0>(v8988))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18104f075: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180612fed: mov rbp, rsp
    rbp = v2770;

    // 0x180612ff7: mov r9, r12
    r9 = v2673;

    // 0x180612ffa: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180613037: mov rdi, qword ptr [r9 + 0xc0]
    rdi = v2398;

    // 0x180613053: mov rax, rcx
    rax = v2864;

    // 0x180613066: imul rcx, rsi
    rcx = v2895;

    // 0x180613088: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x1806130a9: mov r10, rcx
    r10 = v2953;

    // 0x1806130ac: mov rdi, rcx
    rdi = v2953;

    // 0x1806130af: xor r10, r8
    r10 = t1;

    // 0x1806130b2: imul r10, r8
    r10 = t2;

    // 0x1806130b6: mov rcx, r10
    rcx = v2980;

    // 0x1806130b9: shr rcx, 0x3c
    rcx = t3;

    // 0x1806130bd: mov rsi, r10
    rsi = v2980;

    // 0x1806130c0: shr rsi, 0x20
    rsi = t4;

    // 0x1806130c4: shr rsi, cl
    rsi = t5;

    // 0x1806130d1: mov rbx, rdi
    rbx = v2971;

    // 0x1806130d4: mov r15, rdi
    r15 = v2971;

    // 0x1806130d7: xor rbx, r11
    rbx = t6;

    // 0x1806130da: imul rbx, r11
    rbx = t7;

    // 0x1806130de: mov rcx, rbx
    rcx = v3022;

    // 0x1806130e1: shr rcx, 0x3c
    rcx = t8;

    // 0x1806130e5: mov rdi, rbx
    rdi = v3022;

    // 0x1806130e8: shr rdi, 0x20
    rdi = t9;

    // 0x1806130ec: shr rdi, cl
    rdi = t10;

    // 0x1806130ef: xor rsi, r10
    rsi = t11;

    // 0x1806130f2: imul rsi, r8
    rsi = t12;

    // 0x1806130f6: xor rdi, rbx
    rdi = t13;

    // 0x1806130f9: imul rdi, r11
    rdi = t14;

    // 0x1806130fd: xor rsi, rdi
    rsi = t15;

    // 0x18061310d: sete bl
    rbx = t16;

    // 0x18061311a: mov r11, r15
    r11 = v3013;

    // 0x180613124: mov r8, r15
    r8 = v3013;

    // 0x180613127: xor r8, rsi
    r8 = t17;

    // 0x18061312a: imul r8, rsi
    r8 = t18;

    // 0x18061312e: mov rcx, r8
    rcx = v3116;

    // 0x180613131: shr rcx, 0x3c
    rcx = t19;

    // 0x180613135: mov r10, r8
    r10 = v3116;

    // 0x180613138: shr r10, 0x20
    r10 = t20;

    // 0x18061313c: shr r10, cl
    r10 = t21;

    // 0x18061313f: xor r10, r8
    r10 = t22;

    // 0x180613142: imul r10, rsi
    r10 = t23;

    // 0x180613146: xor r10, rdi
    r10 = t24;

    // 0x18061315d: sete r15b
    r15 = t25;

    // 0x18061316b: mov r8, r11
    r8 = v3094;

    // 0x18061316e: xor r8, rsi
    r8 = t26;

    // 0x180613171: imul r8, rsi
    r8 = t27;

    // 0x180613175: mov rcx, r8
    rcx = v3204;

    // 0x180613178: shr rcx, 0x3c
    rcx = t28;

    // 0x18061317c: mov r10, r8
    r10 = v3204;

    // 0x18061317f: shr r10, 0x20
    r10 = t29;

    // 0x180613183: shr r10, cl
    r10 = t30;

    // 0x180613186: xor r10, r8
    r10 = t31;

    // 0x180613189: imul r10, rsi
    r10 = t32;

    // 0x18061318d: xor r10, rdi
    r10 = t33;

    // 0x1806131a0: sete r14b
    r14 = t34;

    // 0x1806131b5: mov ecx, ebx
    rcx = t35;

    // 0x1806131b7: and cl, r14b
    rcx = t36;

    // 0x1806131ba: and cl, r13b
    rcx = t37;

    // 0x1806131c3: or rcx, rax
    rcx = v3292;

    // 0x1806131d0: imul rax, rcx
    rax = v3332;

    // 0x1806131de: imul rsi, rcx
    rsi = v3338;

    // 0x1806131ec: imul r8, rcx
    r8 = v3344;

    // 0x1806131fa: imul r10, rcx
    r10 = v3350;

    // 0x18061320b: mov r10, rcx
    r10 = v3358;

    // 0x18061324e: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x180613258: mov rax, qword ptr [r9 + 8]
    rax = v2059;

    // 0x18061326b: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x180613276: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x180613281: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x18061328c: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x18061329a: mov r11, qword ptr [r9 + 0xb8]
    r11 = v2054;

    // 0x1806132a1: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x1806132af: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x1806132cb: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x1806132e7: mov rax, qword ptr [r9 + 0x170]
    rax = v2411;

    // 0x1806132f5: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x180613334: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2864;

    // 0x180613348: mov r13, qword ptr [rbp - 0x20]
    r13 = v2836;

    // 0x18061334c: imul rdx, r13
    rdx = v3677;

    // 0x180613350: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2849;

    // 0x180613399: mov rax, r11
    rax = v3533;

    // 0x18061339c: and rax, rsi
    rax = t38;

    // 0x18061339f: lea rcx, [r11 + 8]
    rcx = t39;

    // 0x1806133a3: and rcx, rsi
    rcx = t40;

    // 0x1806133a6: mov rdx, r11
    rdx = v3533;

    // 0x1806133a9: shr rdx, 0x23
    rdx = t41;

    // 0x1806133b0: adc edx, 0
    rdx = t42;

    // 0x1806133b3: shl rdx, 0x23
    rdx = t43;

    // 0x1806133b7: or rdx, rcx
    rdx = t44;

    // 0x1806133c1: mov rax, r11
    rax = v3825;

    // 0x1806133c4: sub rax, rdx
    rax = t45;

    // 0x1806133c7: imul rax, r13
    rax = v3829;

    // 0x1806133d2: mov rsi, rcx
    rsi = v3841;

    // 0x1806133d5: sub rsi, rdx
    rsi = t46;

    // 0x1806133d8: add rdx, rax
    rdx = t47;

    // 0x1806133db: sub rsi, rax
    rsi = t48;

    // 0x1806133de: mov rax, r9
    rax = v3691;

    // 0x180613401: and r15b, bl
    r15 = t49;

    // 0x180613404: movzx ebx, r15b
    rbx = t50;

    // 0x180613408: and r14d, ebx
    r14 = t51;

    // 0x18061340b: imul r10, r14
    r10 = t52;

    // 0x18061340f: add r10, rsi
    r10 = t53;

    // 0x180613429: mov rdi, r12
    rdi = v2794;

    // 0x1806134d8: mov r12, r9
    r12 = v3691;

    // 0x1806134ff: mov r9, rsi
    r9 = v4164;

    // 0x18061351c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2864;

    // 0x180613529: imul r15, r14
    r15 = t54;

    // 0x18061352d: add r15, rcx
    r15 = t55;

    // 0x180613530: imul r10, r14
    r10 = t56;

    // 0x180613534: add r10, rcx
    r10 = t57;

    // 0x180613537: imul r13, r14
    r13 = t58;

    // 0x18061353b: add r13, rcx
    r13 = t59;

    // 0x18061353e: imul r9, r14
    r9 = t60;

    // 0x180613546: add r9, rcx
    r9 = t61;

    // 0x180613549: mov rbx, r9
    rbx = v4270;

    // 0x180613559: mov r9, rdi
    r9 = v3956;

    // 0x180613570: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4195;

    // 0x180613575: imul rax, r14
    rax = t62;

    // 0x180613579: mov rdi, r12
    rdi = v4124;

    // 0x180613582: add rdx, rax
    rdx = t63;

    // 0x18061358b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2940;

    // 0x180613593: add r8, rdx
    r8 = v4362;

    // 0x1806135ba: mov r11, rcx
    r11 = v4414;

    // 0x1806135ce: mov r9, qword ptr [rbp - 0x40]
    r9 = v3941;

    // 0x1806135d2: mov rax, r9
    rax = v4437;

    // 0x1806135d5: xor rax, rdx
    rax = v4435;

    // 0x1806135dc: mov rcx, rax
    rcx = v4448;

    // 0x1806135e3: mov rsi, rax
    rsi = v4448;

    // 0x1806135f0: mov rdi, rsi
    rdi = v4477;

    // 0x1806135fd: mov r8, r9
    r8 = v4437;

    // 0x180613600: xor r8, rsi
    r8 = v4486;

    // 0x180613607: mov rcx, r8
    rcx = v4497;

    // 0x18061360e: mov rax, r8
    rax = v4497;

    // 0x18061362d: mov rsi, r9
    rsi = v4437;

    // 0x180613630: xor rsi, rdx
    rsi = v4541;

    // 0x180613637: mov rcx, rsi
    rcx = v4552;

    // 0x18061363e: mov r8, rsi
    r8 = v4552;

    // 0x180613669: mov r8, r9
    r8 = v4437;

    // 0x18061366c: mov r14, r9
    r14 = v4437;

    // 0x18061366f: xor r8, rdx
    r8 = v4608;

    // 0x180613676: mov rcx, r8
    rcx = v4621;

    // 0x18061367d: mov r9, r8
    r9 = v4621;

    // 0x1806136ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3643;

    // 0x1806136ce: sub r11, rdx
    r11 = v4422;

    // 0x1806136d5: mov r13, r12
    r13 = v4370;

    // 0x1806136d8: add r11, rdx
    r11 = v4737;

    // 0x18061370b: mov r8, r14
    r8 = v4612;

    // 0x18061370e: xor r8, rsi
    r8 = v4816;

    // 0x180613715: mov rcx, r8
    rcx = v4827;

    // 0x18061371c: mov r9, r8
    r9 = v4827;

    // 0x180613747: mov rdi, rax
    rdi = v4888;

    // 0x180613758: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3600;

    // 0x18061375f: mov rax, r11
    rax = v4910;

    // 0x180613762: xor rax, r8
    rax = v4908;

    // 0x180613769: mov rcx, rax
    rcx = v4921;

    // 0x180613770: mov rsi, rax
    rsi = v4921;

    // 0x180613787: mov r10, r11
    r10 = v4910;

    // 0x18061378a: xor r10, r9
    r10 = v4957;

    // 0x180613791: mov rcx, r10
    rcx = v4968;

    // 0x180613798: mov rax, r10
    rax = v4968;

    // 0x1806137ba: mov r9, r11
    r9 = v4910;

    // 0x1806137bd: xor r9, r8
    r9 = v5019;

    // 0x1806137c4: mov rcx, r9
    rcx = v5030;

    // 0x1806137cb: mov r10, r9
    r10 = v5030;

    // 0x1806137fd: mov r14, qword ptr [rbp - 0x20]
    r14 = v2836;

    // 0x180613804: mov r12, qword ptr [rbp - 0x30]
    r12 = v3956;

    // 0x180613815: sub r9, rdx
    r9 = v5112;

    // 0x18061381f: imul r9, rdi
    r9 = v5114;

    // 0x180613833: mov r8, r11
    r8 = v4910;

    // 0x180613836: xor r8, rsi
    r8 = v5148;

    // 0x18061383d: mov rcx, r8
    rcx = v5159;

    // 0x180613844: mov r10, r8
    r10 = v5159;

    // 0x18061386e: mov r10, rsi
    r10 = v5230;

    // 0x18061387b: mov r8, r11
    r8 = v4910;

    // 0x18061387e: xor r8, rsi
    r8 = v5234;

    // 0x180613885: mov rcx, r8
    rcx = v5245;

    // 0x18061388c: mov rdi, r8
    rdi = v5245;

    // 0x18061389c: mov rbx, r10
    rbx = v5276;

    // 0x1806138b4: add r9, rdx
    r9 = v5135;

    // 0x1806138b7: mov rax, rdi
    rax = v5307;

    // 0x1806138c7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3013;

    // 0x1806138ce: mov r10, r11
    r10 = v5345;

    // 0x1806138d1: xor r10, r8
    r10 = t64;

    // 0x1806138d4: imul r10, r8
    r10 = t65;

    // 0x1806138d8: mov rcx, r10
    rcx = v5356;

    // 0x1806138db: shr rcx, 0x3c
    rcx = t66;

    // 0x1806138df: mov rdx, r10
    rdx = v5356;

    // 0x1806138e2: shr rdx, 0x20
    rdx = t67;

    // 0x1806138e6: shr rdx, cl
    rdx = t68;

    // 0x1806138f6: xor rdx, r10
    rdx = t69;

    // 0x1806138f9: imul rdx, r8
    rdx = t70;

    // 0x180613907: mov r8, r11
    r8 = v5345;

    // 0x18061390a: mov rdi, r11
    rdi = v5345;

    // 0x18061390d: xor r8, rax
    r8 = t71;

    // 0x180613910: imul r8, rax
    r8 = t72;

    // 0x180613914: mov rcx, r8
    rcx = v5419;

    // 0x180613917: shr rcx, 0x3c
    rcx = t73;

    // 0x18061391b: mov r10, r8
    r10 = v5419;

    // 0x18061391e: shr r10, 0x20
    r10 = t74;

    // 0x180613922: shr r10, cl
    r10 = t75;

    // 0x180613925: xor r10, r8
    r10 = t76;

    // 0x180613928: imul r10, rax
    r10 = t77;

    // 0x180613930: xor r10, rdx
    r10 = t78;

    // 0x18061393d: xor rax, r10
    rax = t79;

    // 0x18061394e: mov r10, r11
    r10 = v5345;

    // 0x180613951: xor r10, r8
    r10 = t80;

    // 0x180613954: imul r10, r8
    r10 = t81;

    // 0x180613958: mov rcx, r10
    rcx = v5494;

    // 0x18061395b: shr rcx, 0x3c
    rcx = t82;

    // 0x18061395f: mov r11, r10
    r11 = v5494;

    // 0x180613962: shr r11, 0x20
    r11 = t83;

    // 0x180613966: shr r11, cl
    r11 = t84;

    // 0x180613969: xor r11, r10
    r11 = t85;

    // 0x18061396c: imul r11, r8
    r11 = t86;

    // 0x180613970: xor r11, rdx
    r11 = t87;

    // 0x18061397d: xor rcx, r11
    rcx = t88;

    // 0x180613980: setne r10b
    r10 = t89;

    // 0x180613984: or rcx, rax
    rcx = t90;

    // 0x180613987: sete bl
    rbx = t91;

    // 0x18061398a: and bl, r14b
    rbx = t92;

    // 0x180613997: mov r8, rdi
    r8 = v5410;

    // 0x18061399a: xor r8, rax
    r8 = t93;

    // 0x18061399d: imul r8, rax
    r8 = t94;

    // 0x1806139a1: mov rcx, r8
    rcx = v5579;

    // 0x1806139a4: shr rcx, 0x3c
    rcx = t95;

    // 0x1806139a8: mov r11, r8
    r11 = v5579;

    // 0x1806139ab: shr r11, 0x20
    r11 = t96;

    // 0x1806139af: shr r11, cl
    r11 = t97;

    // 0x1806139b2: xor r11, r8
    r11 = t98;

    // 0x1806139b5: imul r11, rax
    r11 = t99;

    // 0x1806139b9: xor r11, rdx
    r11 = t100;

    // 0x1806139cb: sete cl
    rcx = t101;

    // 0x1806139ce: mov r15, rcx
    r15 = v5643;

    // 0x1806139d1: setne r8b
    r8 = t102;

    // 0x1806139df: mov r14, rdi
    r14 = v5410;

    // 0x1806139e2: xor r14, r11
    r14 = t103;

    // 0x1806139e5: imul r14, r11
    r14 = t104;

    // 0x1806139e9: mov rcx, r14
    rcx = v5660;

    // 0x1806139ec: shr rcx, 0x3c
    rcx = t105;

    // 0x1806139f0: mov rax, r14
    rax = v5660;

    // 0x1806139f3: shr rax, 0x20
    rax = t106;

    // 0x1806139f7: shr rax, cl
    rax = t107;

    // 0x1806139fa: movzx ecx, bl
    rcx = t108;

    // 0x1806139fd: and r15d, ecx
    r15 = t109;

    // 0x180613a07: xor rax, r14
    rax = t110;

    // 0x180613a0a: imul rax, r11
    rax = t111;

    // 0x180613a0e: xor rax, rdx
    rax = t112;

    // 0x180613a11: add rsi, r9
    rsi = v5325;

    // 0x180613a14: sub rax, rsi
    rax = t113;

    // 0x180613a21: mov r11, rdi
    r11 = v5410;

    // 0x180613a24: xor r11, r9
    r11 = t114;

    // 0x180613a27: imul r11, r9
    r11 = t115;

    // 0x180613a2b: mov rcx, r11
    rcx = v5757;

    // 0x180613a2e: shr rcx, 0x3c
    rcx = t116;

    // 0x180613a32: mov rdx, r11
    rdx = v5757;

    // 0x180613a35: shr rdx, 0x20
    rdx = t117;

    // 0x180613a39: shr rdx, cl
    rdx = t118;

    // 0x180613a46: add rcx, rax
    rcx = t119;

    // 0x180613a49: xor rdx, r11
    rdx = t120;

    // 0x180613a4c: imul rdx, r9
    rdx = t121;

    // 0x180613a50: xor rdx, qword ptr [rbp - 0x60]
    rdx = t122;

    // 0x180613a54: imul rcx, r15
    rcx = t123;

    // 0x180613a58: sub rdx, rsi
    rdx = t124;

    // 0x180613a5b: lea rax, [rsi + rcx]
    rax = t125;

    // 0x180613a5f: sub rdx, rcx
    rdx = t126;

    // 0x180613a62: mov r11, qword ptr [rbp - 0x48]
    r11 = v3918;

    // 0x180613a7d: sub rsi, rax
    rsi = t127;

    // 0x180613a87: mov r9, rcx
    r9 = v5875;

    // 0x180613a8e: sub rdx, rsi
    rdx = v5828;

    // 0x180613a9b: add rcx, rdx
    rcx = t128;

    // 0x180613a9e: add rax, qword ptr [rbp - 0x88]
    rax = t129;

    // 0x180613aa5: add rax, rsi
    rax = v5912;

    // 0x180613ab2: add rdx, rax
    rdx = t130;

    // 0x180613ab9: add rdx, rcx
    rdx = v5930;

    // 0x180613aca: mov rdx, rdi
    rdx = v5410;

    // 0x180613acd: xor rdx, rax
    rdx = t131;

    // 0x180613ad0: imul rdx, rax
    rdx = t132;

    // 0x180613ad4: mov rcx, rdx
    rcx = v5972;

    // 0x180613ad7: shr rcx, 0x3c
    rcx = t133;

    // 0x180613adb: mov r11, rdx
    r11 = v5972;

    // 0x180613ade: shr r11, 0x20
    r11 = t134;

    // 0x180613ae2: shr r11, cl
    r11 = t135;

    // 0x180613aef: xor rdi, rsi
    rdi = t136;

    // 0x180613af2: imul rdi, rsi
    rdi = t137;

    // 0x180613af6: mov rcx, rdi
    rcx = v6010;

    // 0x180613af9: shr rcx, 0x3c
    rcx = t138;

    // 0x180613afd: mov r14, rdi
    r14 = v6010;

    // 0x180613b00: shr r14, 0x20
    r14 = t139;

    // 0x180613b04: shr r14, cl
    r14 = t140;

    // 0x180613b07: xor r11, rdx
    r11 = t141;

    // 0x180613b0a: imul r11, rax
    r11 = t142;

    // 0x180613b0e: xor r14, rdi
    r14 = t143;

    // 0x180613b11: imul r14, rsi
    r14 = t144;

    // 0x180613b1e: or r8b, byte ptr [rbp - 0x58]
    r8 = t145;

    // 0x180613b22: mov ecx, r14d
    rcx = t146;

    // 0x180613b25: xor ecx, r11d
    rcx = t147;

    // 0x180613b28: xor cl, 0x9d
    rcx = t148;

    // 0x180613b2b: add cl, 0x86
    rcx = t149;

    // 0x180613b2e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3455;

    // 0x180613b35: mov rsi, rdx
    rsi = v6107;

    // 0x180613b38: shr rsi, cl
    rsi = t150;

    // 0x180613b3b: or r10b, al
    r10 = t89;

    // 0x180613b3e: or r8b, r10b
    r8 = t151;

    // 0x180613b41: mov rax, rdx
    rax = v6107;

    // 0x180613b44: sub rax, rsi
    rax = t152;

    // 0x180613b47: mov rdi, rsi
    rdi = v6111;

    // 0x180613b4e: movzx r9d, r8b
    r9 = t153;

    // 0x180613b52: imul r9, rax
    r9 = t154;

    // 0x180613b5b: mov r15, qword ptr [rbp - 0x40]
    r15 = v3941;

    // 0x180613b71: add r9, rdi
    r9 = t155;

    // 0x180613b8b: mov r10, r15
    r10 = v6165;

    // 0x180613b92: mov rdx, r15
    rdx = v6165;

    // 0x180613bb4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4002;

    // 0x180613bbb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4677;

    // 0x180613bf0: mov rdi, r15
    rdi = v6165;

    // 0x180613c29: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4059;

    // 0x180613c37: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4692;

    // 0x180613c45: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4126;

    // 0x180613c49: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4707;

    // 0x180613c78: mov rax, r13
    rax = v6567;

    // 0x180613c7b: sub rax, r9
    rax = t156;

    // 0x180613c83: add rax, r9
    rax = v6194;

    // 0x180613c8a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3423;

    // 0x180613c8e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3468;

    // 0x180613c96: mov rax, qword ptr [rbp - 0x118]
    rax = v3402;

    // 0x180613ca4: add rdx, rsi
    rdx = v6611;

    // 0x180613ca7: add rdx, qword ptr [rbp - 0x120]
    rdx = v3724;

    // 0x180613cb2: mov r9, qword ptr [rbp - 0x128]
    r9 = v3711;

    // 0x180613cb9: mov rsi, r9
    rsi = v6660;

    // 0x180613cc9: mov r8, qword ptr [rbp - 0x50]
    r8 = v3643;

    // 0x180613ccd: mov rdi, r8
    rdi = v6673;

    // 0x180613cd6: mov rax, r9
    rax = v6660;

    // 0x180613cd9: sub rax, r8
    rax = v6692;

    // 0x180613cee: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4722;

    // 0x180613cf9: mov rcx, r10
    rcx = v6477;

    // 0x180613d0b: or r9, rax
    r9 = v6702;

    // 0x180613d0e: mov r12, r9
    r12 = v6785;

    // 0x180613d11: xor r14, r11
    r14 = t157;

    // 0x180613d1e: xor rax, r14
    rax = t158;

    // 0x180613d2b: add rdi, rax
    rdi = t159;

    // 0x180613d2e: mov eax, dword ptr [rbp - 0xb8]
    rax = t160;

    // 0x180613d34: mov r9, rdi
    r9 = v6812;

    // 0x180613d37: lea rsi, [rdi + rax]
    rsi = t161;

    // 0x180613d3b: or rdi, rax
    rdi = t162;

    // 0x180613d3e: mov rax, rsi
    rax = v6825;

    // 0x180613d41: sub rsi, rdi
    rsi = t163;

    // 0x180613d44: mov r11, qword ptr [rbp - 0x138]
    r11 = v3481;

    // 0x180613d4b: mov r8, r11
    r8 = v6844;

    // 0x180613d4e: sub r8, r12
    r8 = v6846;

    // 0x180613d51: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5276;

    // 0x180613d55: or rbx, qword ptr [rbp - 0x80]
    rbx = v5122;

    // 0x180613d59: or rbx, qword ptr [rbp - 0x10]
    rbx = v6858;

    // 0x180613d5d: imul r8, rbx
    r8 = v6848;

    // 0x180613d6b: and r9, rdi
    r9 = t164;

    // 0x180613d6e: and rax, rdi
    rax = t165;

    // 0x180613d77: seta r10b
    r10 = t166;

    // 0x180613d7b: and rsi, rdi
    rsi = t167;

    // 0x180613d81: sbb r10d, 0
    r10 = t168;

    // 0x180613d8f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4376;

    // 0x180613d96: mov r9, qword ptr [rbp - 0x100]
    r9 = v4753;

    // 0x180613da1: shl r10, 0x29
    r10 = t169;

    // 0x180613da5: lea rdi, [r8 + r12]
    rdi = v6872;

    // 0x180613da9: sub rsi, rdi
    rsi = t170;

    // 0x180613dac: add rsi, r10
    rsi = t171;

    // 0x180613db9: imul r9, r11
    r9 = t172;

    // 0x180613dbd: mov rax, rcx
    rax = v6752;

    // 0x180613dc0: sub rax, r12
    rax = v6981;

    // 0x180613dc3: sub rax, r8
    rax = t173;

    // 0x180613dc6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5694;

    // 0x180613dcd: imul rsi, rcx
    rsi = t174;

    // 0x180613dd1: sub r9, rdi
    r9 = t175;

    // 0x180613dd4: add rdi, rsi
    rdi = t176;

    // 0x180613dd7: sub r9, rsi
    r9 = t177;

    // 0x180613dda: sub rax, rsi
    rax = t178;

    // 0x180613ddd: mov r15, qword ptr [rbp - 0x28]
    r15 = v5875;

    // 0x180613de5: add rdi, r9
    rdi = v7013;

    // 0x180613de8: sub rax, r9
    rax = v7029;

    // 0x180613deb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5838;

    // 0x180613df3: add rax, rdi
    rax = v7043;

    // 0x180613e00: mov r8, qword ptr [rbp - 0x150]
    r8 = v3507;

    // 0x180613e07: imul rdi, r8
    rdi = t179;

    // 0x180613e0b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3941;

    // 0x180613e0f: sub r8, rsi
    r8 = v7075;

    // 0x180613e12: imul r8, rbx
    r8 = v7083;

    // 0x180613e16: add r8, rsi
    r8 = v7091;

    // 0x180613e19: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3574;

    // 0x180613e20: mov rsi, r12
    rsi = v7103;

    // 0x180613e23: sub rsi, r8
    rsi = t180;

    // 0x180613e26: imul rsi, rcx
    rsi = t181;

    // 0x180613e2a: sub rdi, r8
    rdi = t182;

    // 0x180613e2d: sub rdi, rsi
    rdi = t183;

    // 0x180613e42: sub r9, r8
    r9 = t184;

    // 0x180613e45: sub r9, rsi
    r9 = t185;

    // 0x180613e48: sub r9, rdi
    r9 = v7156;

    // 0x180613e55: add r10, r9
    r10 = t186;

    // 0x180613e58: add rsi, r8
    rsi = t187;

    // 0x180613e5b: add rsi, rdi
    rsi = v7182;

    // 0x180613e62: add rsi, r10
    rsi = v7190;

    // 0x180613e6f: mov r8, qword ptr [rbp - 0x160]
    r8 = v3520;

    // 0x180613e76: imul rdi, r8
    rdi = t188;

    // 0x180613e7a: mov r10, qword ptr [rbp - 0x158]
    r10 = v3533;

    // 0x180613e81: sub r8, r10
    r8 = t189;

    // 0x180613e84: imul r8, rbx
    r8 = v7220;

    // 0x180613e92: xor r9, r14
    r9 = t190;

    // 0x180613e95: add r8, r10
    r8 = t191;

    // 0x180613e98: sub r9, r8
    r9 = t192;

    // 0x180613ea5: add r10, r9
    r10 = t193;

    // 0x180613ea8: imul r10, rcx
    r10 = t194;

    // 0x180613eac: add r10, r8
    r10 = t195;

    // 0x180613eaf: sub rdi, r10
    rdi = t196;

    // 0x180613eb6: add rdi, r10
    rdi = v7271;

    // 0x180613eb9: sub r13, rdi
    r13 = t197;

    // 0x180613ec0: add r13, rdi
    r13 = v7291;

    // 0x180613ecd: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3535;

    // 0x180613ed4: imul r10, rdi
    r10 = t198;

    // 0x180613ed8: sub rdi, r12
    rdi = t199;

    // 0x180613edb: mov r8, qword ptr [rbp - 0x10]
    r8 = v4888;

    // 0x180613ee3: lea r9, [r12 + r8]
    r9 = v7103;

    // 0x180613ee7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3013;

    // 0x180613eee: mov r11, r14
    r11 = v7343;

    // 0x180613ef1: sub r11, r9
    r11 = t200;

    // 0x180613ef4: imul r11, qword ptr [rbp - 0x80]
    r11 = v7347;

    // 0x180613ef9: add r8, r11
    r8 = v7355;

    // 0x180613efc: sub rdi, r8
    rdi = t201;

    // 0x180613f0d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2849;

    // 0x180613f14: sub rbx, r9
    rbx = t202;

    // 0x180613f17: add rbx, r8
    rbx = t203;

    // 0x180613f1a: lea r8, [r9 + r11]
    r8 = t204;

    // 0x180613f1e: sub rbx, r11
    rbx = t205;

    // 0x180613f26: mov r9, qword ptr [rbp - 0x58]
    r9 = v6111;

    // 0x180613f2a: sub r9, r8
    r9 = t206;

    // 0x180613f2d: sub r9, rdi
    r9 = v7418;

    // 0x180613f30: imul r9, rcx
    r9 = t207;

    // 0x180613f34: sub r10, r8
    r10 = t208;

    // 0x180613f37: sub r10, rdi
    r10 = v7438;

    // 0x180613f3a: sub r10, r9
    r10 = t209;

    // 0x180613f41: sub rbx, rdi
    rbx = v7404;

    // 0x180613f44: sub rbx, r9
    rbx = t210;

    // 0x180613f47: mov rcx, r9
    rcx = v7434;

    // 0x180613f4a: sub rbx, r10
    rbx = v7474;

    // 0x180613f57: add r9, rbx
    r9 = t211;

    // 0x180613f5a: add rdi, r8
    rdi = v7402;

    // 0x180613f5d: add rdi, rcx
    rdi = t212;

    // 0x180613f60: add rdi, r10
    rdi = v7510;

    // 0x180613f67: add rdi, r9
    rdi = v7518;

    // 0x180613f6a: mov rcx, r15
    rcx = v7037;

    // 0x180613f6d: mov r8, r15
    r8 = v7037;

    // 0x180613f70: mov r11, qword ptr [rbp - 0x170]
    r11 = v3548;

    // 0x180613f97: add r9, r11
    r9 = v7542;

    // 0x180613f9a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4126;

    // 0x180613f9e: sub r15, r11
    r15 = t213;

    // 0x180613fa1: add r15, r10
    r15 = v7570;

    // 0x180613fa8: add r15, r9
    r15 = v7560;

    // 0x180613fab: mov r9, rdx
    r9 = v7059;

    // 0x180613fae: mov r12, rdx
    r12 = v7059;

    // 0x180613fb1: or r9, rcx
    r9 = v7538;

    // 0x180613fbe: mov r10, qword ptr [rbp - 0x178]
    r10 = v3561;

    // 0x180613fcd: add r8, r10
    r8 = v7611;

    // 0x180613fd0: mov ebx, r14d
    rbx = t214;

    // 0x180613fd8: and ebx, ecx
    rbx = t215;

    // 0x180613fda: lea r10d, [r14 + 1]
    r10 = t216;

    // 0x180613fde: and r10d, ecx
    r10 = t217;

    // 0x180613fe1: mov r9, r14
    r9 = v7343;

    // 0x180613fe4: shr r9, 0x1d
    r9 = t218;

    // 0x180613fe8: mov r11d, r9d
    r11 = t219;

    // 0x180613feb: and r11d, ecx
    r11 = t220;

    // 0x180613ff1: adc r9d, 0
    r9 = t221;

    // 0x180613ff5: mov ebx, r9d
    rbx = t221;

    // 0x180613ff8: and ebx, ecx
    rbx = t222;

    // 0x180613ffa: shl r9, 0x1d
    r9 = t223;

    // 0x180613ffe: or r9, r10
    r9 = t224;

    // 0x180614001: mov r10, r14
    r10 = v7343;

    // 0x180614004: shr r10, 0x3a
    r10 = t225;

    // 0x18061400b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5942;

    // 0x18061400f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2792;

    // 0x180614019: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6588;

    // 0x180614021: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6617;

    // 0x180614029: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6641;

    // 0x180614055: adc r10b, 0
    r10 = t226;

    // 0x180614063: and r9, rax
    r9 = t227;

    // 0x180614066: movzx eax, r10b
    rax = t228;

    // 0x18061406a: shl rax, 0x3a
    rax = t229;

    // 0x18061406e: or r9, rax
    r9 = t230;

    // 0x18061407b: imul rax, r9
    rax = t231;

    // 0x18061407f: sub rax, r14
    rax = t232;

    // 0x180614082: mov r15, qword ptr [rbp - 0x28]
    r15 = v5875;

    // 0x18061408a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4414;

    // 0x180614091: sub rdx, r14
    rdx = t233;

    // 0x180614094: sub rdx, rax
    rdx = v7908;

    // 0x18061409b: mov rsi, r12
    rsi = v7600;

    // 0x18061409e: add rdx, rax
    rdx = v7902;

    // 0x1806140a1: add rdx, r14
    rdx = v7343;

    // 0x1806140b5: mov rax, qword ptr [rbp - 0x148]
    rax = v4772;

    // 0x1806140bf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5122;

    // 0x1806140c3: imul rdi, rcx
    rdi = v7961;

    // 0x1806140ca: mov rax, rdi
    rax = v7975;

    // 0x1806140d0: mov rdx, rax
    rdx = v7985;

    // 0x1806140e7: mov r12, qword ptr [rbp - 0x78]
    r12 = v5276;

    // 0x1806140f3: sub rax, r8
    rax = v7985;

    // 0x180614115: mov r10, qword ptr [rbp - 0x10]
    r10 = v4888;

    // 0x180614127: add r8, rax
    r8 = v8071;

    // 0x18061412a: imul r8, rcx
    r8 = v8073;

    // 0x180614142: sub rax, r13
    rax = v8085;

    // 0x180614152: mov r9, qword ptr [rbp - 0x98]
    r9 = v5694;

    // 0x180614159: imul r14, r9
    r14 = t234;

    // 0x18061415d: sub rax, r14
    rax = t235;

    // 0x18061416a: add rbx, rax
    rbx = t236;

    // 0x180614171: or r15, rcx
    r15 = v7969;

    // 0x180614180: or rdx, r9
    rdx = v8125;

    // 0x180614183: or r15, r9
    r15 = t237;

    // 0x180614186: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3600;

    // 0x18061418d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3643;

    // 0x180614191: sub rcx, r9
    rcx = v8192;

    // 0x180614194: or r15, r12
    r15 = v8185;

    // 0x180614197: or r15, r10
    r15 = v8204;

    // 0x18061419e: sub rax, rbx
    rax = v8131;

    // 0x1806141ab: add r11, rax
    r11 = t238;

    // 0x1806141ae: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4059;

    // 0x1806141b5: sub r10, r9
    r10 = v8240;

    // 0x1806141b8: sub r10, r15
    r10 = v8242;

    // 0x1806141bf: mov r9, qword ptr [rbp - 0x40]
    r9 = v3941;

    // 0x1806141c3: sub r9, qword ptr [rbp - 0xd8]
    r9 = t239;

    // 0x1806141d2: mov rax, rsi
    rax = v7928;

    // 0x1806141d5: or rax, r12
    rax = v8013;

    // 0x1806141d8: or rax, rdx
    rax = v8178;

    // 0x1806141e5: imul rdx, rax
    rdx = t240;

    // 0x1806141f3: add rax, rdx
    rax = t241;

    // 0x1806141f6: imul rax, qword ptr [rbp - 0xd0]
    rax = t242;

    // 0x1806141fe: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x18061420c: mov rax, qword ptr [rbp - 0x180]
    rax = v3358;

    // 0x180614213: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3587;

    // 0x18061421d: mov r12, qword ptr [rbp - 0x198]
    r12 = v3381;

    // 0x180614228: add rdx, r12
    rdx = v8340;

    // 0x18061422b: add rdx, qword ptr [rbp - 0x188]
    rdx = v3739;

    // 0x180614240: mov rax, qword ptr [rbp - 0x50]
    rax = v3643;

    // 0x180614244: add rax, r15
    rax = v8218;

    // 0x180614247: add r10, rax
    r10 = v8384;

    // 0x180614251: add r9, qword ptr [rbp - 0xd8]
    r9 = v3613;

    // 0x18061425f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3442;

    // 0x180614269: add rdi, qword ptr [rbp - 0x30]
    rdi = v8432;

    // 0x18061427a: add rax, qword ptr [rbp - 0x38]
    rax = v8450;

    // 0x1806142c0: add rax, qword ptr [rbp - 0x1a0]
    rax = v3494;

    // 0x1806142ca: add r8, r13
    r8 = v8533;

    // 0x1806142cd: add r8, r14
    r8 = t243;

    // 0x1806142d0: add r8, rbx
    r8 = v8549;

    // 0x1806142d3: add r8, r11
    r8 = v8557;

    // 0x1806142e0: add rax, r8
    rax = t244;

    // 0x1806142e3: add rax, qword ptr [rbp - 0x20]
    rax = t245;

    // 0x1806142e7: mov r12, rsi
    r12 = v8316;

    // 0x1806142f1: pop rbp
    rbp = v2057;

    // 0x1803d58eb: mov rsp, r12
    rsp = v8591;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7746;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7065;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7202;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7311;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7530;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7590;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7621;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7938;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8312;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8392;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8411;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v8647;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8633;

    // 0x180185f57: mov r15, rcx
    r15 = v8633;

    // 0x180185f5a: imul r15, r14
    r15 = t246;

    // 0x180185f5e: mov r13, r15
    r13 = v8797;

    // 0x180185f61: shr r13, 0x20
    r13 = t247;

    // 0x180185f65: mov rbx, r15
    rbx = v8797;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t248;

    // 0x180185f6c: mov r12, r13
    r12 = v8803;

    // 0x180185f6f: mov ecx, ebx
    rcx = t249;

    // 0x180185f71: shr r12, cl
    r12 = t250;

    // 0x180185f74: xor r12, r15
    r12 = t251;

    // 0x180185f77: imul r12, r14
    r12 = t252;

    // 0x180185f7b: xor r12, rdi
    r12 = t253;

    // 0x180185f7e: shl rsi, 9
    rsi = t254;

    // 0x180185f82: or rsi, r8
    rsi = t255;

    // 0x180185f97: mov ecx, ebx
    rcx = t256;

    // 0x180185f99: shr r13, cl
    r13 = t257;

    // 0x180185f9c: xor r15, r13
    r15 = t258;

    // 0x180185f9f: imul r15, r14
    r15 = t259;

    // 0x180185fa3: xor r15, rdi
    r15 = t260;

    // 0x180185fb0: imul rax, r12
    rax = t261;

    // 0x180185fbb: neg rax
    rax = t262;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t263;

    // 0x180185fd7: neg rax
    rax = t264;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t265;

    // 0x180185ff3: neg rax
    rax = t266;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t267;

    // 0x18018600f: neg rax
    rax = t268;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t269;

    // 0x18018602e: xor r8, rdi
    r8 = t270;

    // 0x180186031: xor r8, rax
    r8 = t271;

    // 0x18018603e: imul rax, r12
    rax = t272;

    // 0x180186049: sub r9, rax
    r9 = t273;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee7f = t281;
    *(uint8_t*)0x7fff001fee7e = t282;
    *(uint8_t*)0x7fff001fee7d = t283;
    *(uint8_t*)0x7fff001fee7c = t284;
    *(uint8_t*)0x7fff001fee7b = t285;
    *(uint8_t*)0x7fff001fee7a = t286;
    *(uint8_t*)0x7fff001fee79 = t287;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001feebf = t295;
    *(uint8_t*)0x7fff001feebe = t296;
    *(uint8_t*)0x7fff001feebd = t297;
    *(uint8_t*)0x7fff001feebc = t298;
    *(uint8_t*)0x7fff001feebb = t299;
    *(uint8_t*)0x7fff001feeba = t300;
    *(uint8_t*)0x7fff001feeb9 = t301;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t302;
    *(uint8_t*)0x7fff001feec6 = t303;
    *(uint8_t*)0x7fff001feec5 = t304;
    *(uint8_t*)0x7fff001feec4 = t305;
    *(uint8_t*)0x7fff001feec3 = t306;
    *(uint8_t*)0x7fff001feec2 = t307;
    *(uint8_t*)0x7fff001feec1 = t308;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t309;
    *(uint8_t*)0x7fff001feee6 = t310;
    *(uint8_t*)0x7fff001feee5 = t311;
    *(uint8_t*)0x7fff001feee4 = t312;
    *(uint8_t*)0x7fff001feee3 = t313;
    *(uint8_t*)0x7fff001feee2 = t314;
    *(uint8_t*)0x7fff001feee1 = t315;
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
    *(uint8_t*)0x7fff001feeff = t316;
    *(uint8_t*)0x7fff001feefe = t317;
    *(uint8_t*)0x7fff001feefd = t318;
    *(uint8_t*)0x7fff001feefc = t319;
    *(uint8_t*)0x7fff001feefb = t320;
    *(uint8_t*)0x7fff001feefa = t321;
    *(uint8_t*)0x7fff001feef9 = t322;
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
    *(uint8_t*)0x7fff001fef0f = t323;
    *(uint8_t*)0x7fff001fef0e = t324;
    *(uint8_t*)0x7fff001fef0d = t325;
    *(uint8_t*)0x7fff001fef0c = t326;
    *(uint8_t*)0x7fff001fef0b = t327;
    *(uint8_t*)0x7fff001fef0a = t328;
    *(uint8_t*)0x7fff001fef09 = t329;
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
    *(uint8_t*)0x7fff001fef37 = t330;
    *(uint8_t*)0x7fff001fef36 = t331;
    *(uint8_t*)0x7fff001fef35 = t332;
    *(uint8_t*)0x7fff001fef34 = t333;
    *(uint8_t*)0x7fff001fef33 = t334;
    *(uint8_t*)0x7fff001fef32 = t335;
    *(uint8_t*)0x7fff001fef31 = t336;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef7f = t344;
    *(uint8_t*)0x7fff001fef7e = t345;
    *(uint8_t*)0x7fff001fef7d = t346;
    *(uint8_t*)0x7fff001fef7c = t347;
    *(uint8_t*)0x7fff001fef7b = t348;
    *(uint8_t*)0x7fff001fef7a = t349;
    *(uint8_t*)0x7fff001fef79 = t350;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t351;
    *(uint8_t*)0x7fff001fefbe = t352;
    *(uint8_t*)0x7fff001fefbd = t353;
    *(uint8_t*)0x7fff001fefbc = t354;
    *(uint8_t*)0x7fff001fefbb = t355;
    *(uint8_t*)0x7fff001fefba = t356;
    *(uint8_t*)0x7fff001fefb9 = t357;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c47d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18104f086: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18104f097: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180612fec: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180613019: cmp r12, rax
    *(bytes<0>*)<sym> = 0x12de782dc68901;

    // 0x18061302c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x12de782dc68902;

    // 0x180613033: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x18061303e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2849;

    // 0x18061304f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x18061307d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd595814643d4532e;

    // 0x180613084: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2940;

    // 0x180613099: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd595814643d4532d;

    // 0x18061310a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x18061311d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t359;
    *(uint8_t*)0x7fff001fed96 = t360;
    *(uint8_t*)0x7fff001fed95 = t361;
    *(uint8_t*)0x7fff001fed94 = t362;
    *(uint8_t*)0x7fff001fed93 = t363;
    *(uint8_t*)0x7fff001fed92 = t364;
    *(uint8_t*)0x7fff001fed91 = t365;
    *(uint64_t*)0x7fff001fed90 = v3013;

    // 0x180613149: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t366;
    *(uint8_t*)0x7fff001fedd6 = t367;
    *(uint8_t*)0x7fff001fedd5 = t368;
    *(uint8_t*)0x7fff001fedd4 = t369;
    *(uint8_t*)0x7fff001fedd3 = t370;
    *(uint8_t*)0x7fff001fedd2 = t371;
    *(uint8_t*)0x7fff001fedd1 = t372;
    *(uint64_t*)0x7fff001fedd0 = v3069;

    // 0x18061315a: cmp r10, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x18061319d: cmp r10, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1806131b5: mov ecx, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x18061320e: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3358;

    // 0x180613222: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3381;

    // 0x180613236: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3402;

    // 0x18061324a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3423;

    // 0x180613251: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0xcb;
    *(uint8_t*)0x7fff001fedad = 0x70;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0xd2;
    *(uint8_t*)0x7fff001fedaa = 0xa1;
    *(uint8_t*)0x7fff001feda9 = 0x7f;
    *(uint64_t*)0x7fff001feda8 = v3442;

    // 0x18061325c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t376;
    *(uint8_t*)0x7fff001fed7e = t377;
    *(uint8_t*)0x7fff001fed7d = t378;
    *(uint8_t*)0x7fff001fed7c = t379;
    *(uint8_t*)0x7fff001fed7b = t380;
    *(uint8_t*)0x7fff001fed7a = t381;
    *(uint8_t*)0x7fff001fed79 = t382;
    *(uint64_t*)0x7fff001fed78 = v3455;

    // 0x180613267: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3468;

    // 0x18061326f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t383;
    *(uint8_t*)0x7fff001fecfe = t384;
    *(uint8_t*)0x7fff001fecfd = t385;
    *(uint8_t*)0x7fff001fecfc = t386;
    *(uint8_t*)0x7fff001fecfb = t387;
    *(uint8_t*)0x7fff001fecfa = t388;
    *(uint8_t*)0x7fff001fecf9 = t389;
    *(uint64_t*)0x7fff001fecf8 = v3481;

    // 0x18061327a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3494;

    // 0x180613285: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t390;
    *(uint8_t*)0x7fff001fece6 = t391;
    *(uint8_t*)0x7fff001fece5 = t392;
    *(uint8_t*)0x7fff001fece4 = t393;
    *(uint8_t*)0x7fff001fece3 = t394;
    *(uint8_t*)0x7fff001fece2 = t395;
    *(uint8_t*)0x7fff001fece1 = t396;
    *(uint64_t*)0x7fff001fece0 = v3507;

    // 0x180613293: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t397;
    *(uint8_t*)0x7fff001fecd6 = t398;
    *(uint8_t*)0x7fff001fecd5 = t399;
    *(uint8_t*)0x7fff001fecd4 = t400;
    *(uint8_t*)0x7fff001fecd3 = t401;
    *(uint8_t*)0x7fff001fecd2 = t402;
    *(uint8_t*)0x7fff001fecd1 = t403;
    *(uint64_t*)0x7fff001fecd0 = v3520;

    // 0x1806132a8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t404;
    *(uint8_t*)0x7fff001fecce = t405;
    *(uint8_t*)0x7fff001feccd = t406;
    *(uint8_t*)0x7fff001feccc = t407;
    *(uint8_t*)0x7fff001feccb = t408;
    *(uint8_t*)0x7fff001fecca = t409;
    *(uint8_t*)0x7fff001fecc9 = t410;
    *(uint64_t*)0x7fff001fecc8 = v3535;

    // 0x1806132b6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t411;
    *(uint8_t*)0x7fff001fecc6 = t412;
    *(uint8_t*)0x7fff001fecc5 = t413;
    *(uint8_t*)0x7fff001fecc4 = t414;
    *(uint8_t*)0x7fff001fecc3 = t415;
    *(uint8_t*)0x7fff001fecc2 = t416;
    *(uint8_t*)0x7fff001fecc1 = t417;
    *(uint64_t*)0x7fff001fecc0 = v3548;

    // 0x1806132c4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3561;

    // 0x1806132d2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v3574;

    // 0x1806132e0: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3587;

    // 0x1806132ee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3600;

    // 0x1806132fc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t425;
    *(uint8_t*)0x7fff001fed5e = t426;
    *(uint8_t*)0x7fff001fed5d = t427;
    *(uint8_t*)0x7fff001fed5c = t428;
    *(uint8_t*)0x7fff001fed5b = t429;
    *(uint8_t*)0x7fff001fed5a = t430;
    *(uint8_t*)0x7fff001fed59 = t431;
    *(uint64_t*)0x7fff001fed58 = v3613;

    // 0x180613307: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180613323: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3643;

    // 0x18061336b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3711;

    // 0x180613376: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3724;

    // 0x180613381: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3739;

    // 0x180613392: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t432;
    *(uint8_t*)0x7fff001fecde = t433;
    *(uint8_t*)0x7fff001fecdd = t434;
    *(uint8_t*)0x7fff001fecdc = t435;
    *(uint8_t*)0x7fff001fecdb = t436;
    *(uint8_t*)0x7fff001fecda = t437;
    *(uint8_t*)0x7fff001fecd9 = t438;
    *(uint64_t*)0x7fff001fecd8 = v3533;

    // 0x1806133ad: cmp rcx, rax
    *(bytes<0>*)<sym> = t439;

    // 0x1806133b0: adc edx, 0
    *(bytes<0>*)<sym> = t440;

    // 0x180613404: movzx ebx, r15b
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x180613408: and r14d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x18061341b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3941;

    // 0x18061345c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x80;
    *(uint8_t*)0x7fff001fed2e = 0xc0;
    *(uint8_t*)0x7fff001fed2d = 0x7d;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0xd3;
    *(uint8_t*)0x7fff001fed2a = 0x9e;
    *(uint8_t*)0x7fff001fed29 = 0x8f;
    *(uint64_t*)0x7fff001fed28 = v4002;

    // 0x18061349a: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7f;
    *(uint8_t*)0x7fff001fed86 = 0x3f;
    *(uint8_t*)0x7fff001fed85 = 0xfc;
    *(uint8_t*)0x7fff001fed84 = 0xf9;
    *(uint8_t*)0x7fff001fed83 = 0xe4;
    *(uint8_t*)0x7fff001fed82 = 0x7e;
    *(uint8_t*)0x7fff001fed81 = 0xa1;
    *(uint64_t*)0x7fff001fed80 = v4059;

    // 0x1806134de: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4126;

    // 0x180613542: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t444;
    *(uint8_t*)0x7fff001fedee = t445;
    *(uint8_t*)0x7fff001feded = t446;
    *(uint8_t*)0x7fff001fedec = t447;
    *(uint8_t*)0x7fff001fedeb = t448;
    *(uint8_t*)0x7fff001fedea = t449;
    *(uint8_t*)0x7fff001fede9 = t450;
    *(uint64_t*)0x7fff001fede8 = v3918;

    // 0x18061355c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3956;

    // 0x180613596: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x24;
    *(uint8_t*)0x7fff001fed26 = 0x28;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0x28;
    *(uint8_t*)0x7fff001fed23 = 0xe6;
    *(uint8_t*)0x7fff001fed22 = 0x28;
    *(uint8_t*)0x7fff001fed21 = 0x54;
    *(uint64_t*)0x7fff001fed20 = v4376;

    // 0x1806135bd: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x7e;
    *(uint8_t*)0x7fff001fed06 = 0xc0;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x34;
    *(uint8_t*)0x7fff001fed03 = 0xd3;
    *(uint8_t*)0x7fff001fed02 = 0x9e;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v4414;

    // 0x1806136a2: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4677;

    // 0x1806136ad: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4692;

    // 0x1806136b8: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4707;

    // 0x1806136c3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4722;

    // 0x1806136db: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4753;

    // 0x1806136e5: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x4a;
    *(uint8_t*)0x7fff001fecee = 0x85;
    *(uint8_t*)0x7fff001feced = 0x9d;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0xfa;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0x61;
    *(uint64_t*)0x7fff001fece8 = v4772;

    // 0x18061373a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf9dbb2b6e3e1e99e;

    // 0x18061374a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4888;

    // 0x18061381b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5122;

    // 0x180613867: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24f0ea1af38c582d;

    // 0x18061389f: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5276;

    // 0x1806138ad: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x74;
    *(uint8_t*)0x7fff001fecf6 = 0x1;
    *(uint8_t*)0x7fff001fecf5 = 0xdd;
    *(uint8_t*)0x7fff001fecf4 = 0x1c;
    *(uint8_t*)0x7fff001fecf3 = 0xf7;
    *(uint8_t*)0x7fff001fecf2 = 0xf;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v5307;

    // 0x1806139c8: cmp r11, rax
    *(bytes<0>*)<sym> = t451;

    // 0x1806139fa: movzx ecx, bl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x1806139fd: and r15d, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x180613a00: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t455;
    *(uint8_t*)0x7fff001fed9e = t456;
    *(uint8_t*)0x7fff001fed9d = t457;
    *(uint8_t*)0x7fff001fed9c = t458;
    *(uint8_t*)0x7fff001fed9b = t459;
    *(uint8_t*)0x7fff001fed9a = t460;
    *(uint8_t*)0x7fff001fed99 = t461;
    *(uint64_t*)0x7fff001fed98 = v5694;

    // 0x180613a69: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5838;

    // 0x180613a8a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5875;

    // 0x180613abc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v5942;

    // 0x180613b1b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180613b22: mov ecx, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x180613b25: xor ecx, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x180613b4a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t471;
    *(uint8_t*)0x7fff001fedde = t472;
    *(uint8_t*)0x7fff001feddd = t473;
    *(uint8_t*)0x7fff001feddc = t474;
    *(uint8_t*)0x7fff001feddb = t475;
    *(uint8_t*)0x7fff001fedda = t476;
    *(uint8_t*)0x7fff001fedd9 = t477;
    *(uint64_t*)0x7fff001fedd8 = v6111;

    // 0x180613b4e: movzx r9d, r8b
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x180613b68: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x38;
    *(uint32_t*)0x7fff001fee1c = 0x38;

    // 0x180613ba1: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613ba8: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613bc2: mov qword ptr [rdi + r8], rsi
    *(uint64_t*)0x7fff001feda0 = v6305;

    // 0x180613bff: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613c06: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613c1b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613c26: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180613c3e: mov qword ptr [rdx + r12], r10
    *(uint64_t*)0x7fff001feda0 = v6477;

    // 0x180613c50: mov qword ptr [r8 + r12], rsi
    *(uint64_t*)0x7fff001feda0 = v6496;

    // 0x180613c86: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t480;
    *(uint8_t*)0x7fff001fedd6 = t481;
    *(uint8_t*)0x7fff001fedd5 = t482;
    *(uint8_t*)0x7fff001fedd4 = t483;
    *(uint8_t*)0x7fff001fedd3 = t484;
    *(uint8_t*)0x7fff001fedd2 = t485;
    *(uint8_t*)0x7fff001fedd1 = t486;
    *(uint64_t*)0x7fff001fedd0 = v6588;

    // 0x180613ca0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6617;

    // 0x180613cae: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6641;

    // 0x180613ce7: cmp rax, rsi
    *(bytes<0>*)<sym> = v6702;

    // 0x180613cf5: mov qword ptr [rdx + r12], r10
    *(uint64_t*)0x7fff001feda0 = v6477;

    // 0x180613cfc: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180613d2e: mov eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t487;

    // 0x180613d74: cmp r9, rax
    *(bytes<0>*)<sym> = t488;

    // 0x180613d7e: cmp rax, rsi
    *(bytes<0>*)<sym> = t489;

    // 0x180613d81: sbb r10d, 0
    *(bytes<0>*)<sym> = t490;

    // 0x180613d9d: mov qword ptr [rax + rdi], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6937;

    // 0x180613fd0: mov ebx, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x180613fd8: and ebx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x180613fda: lea r10d, [r14 + 1]
    *(bytes<0>*)<sym> = t493;

    // 0x180613fde: and r10d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x180613fe8: mov r11d, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x180613feb: and r11d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x180613fee: cmp r10d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x180613ff1: adc r9d, 0
    *(bytes<0>*)<sym> = t498;

    // 0x180613ff8: and ebx, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x180614008: cmp ebx, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x180614016: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v7731;

    // 0x18061401d: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7746;

    // 0x180614025: mov qword ptr [r11 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7759;

    // 0x18061402d: mov qword ptr [r11 + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7772;

    // 0x180614031: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t515;
    *(uint8_t*)0x7fff001fee7e = t516;
    *(uint8_t*)0x7fff001fee7d = t517;
    *(uint8_t*)0x7fff001fee7c = t518;
    *(uint8_t*)0x7fff001fee7b = t519;
    *(uint8_t*)0x7fff001fee7a = t520;
    *(uint8_t*)0x7fff001fee79 = t521;
    *(uint64_t*)0x7fff001fee78 = v7065;

    // 0x180614035: mov qword ptr [r11 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t522;
    *(uint8_t*)0x7fff001feebe = t523;
    *(uint8_t*)0x7fff001feebd = t524;
    *(uint8_t*)0x7fff001feebc = t525;
    *(uint8_t*)0x7fff001feebb = t526;
    *(uint8_t*)0x7fff001feeba = t527;
    *(uint8_t*)0x7fff001feeb9 = t528;
    *(uint64_t*)0x7fff001feeb8 = v7202;

    // 0x180614039: mov qword ptr [r11 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t529;
    *(uint8_t*)0x7fff001feec6 = t530;
    *(uint8_t*)0x7fff001feec5 = t531;
    *(uint8_t*)0x7fff001feec4 = t532;
    *(uint8_t*)0x7fff001feec3 = t533;
    *(uint8_t*)0x7fff001feec2 = t534;
    *(uint8_t*)0x7fff001feec1 = t535;
    *(uint64_t*)0x7fff001feec0 = v7311;

    // 0x180614040: mov qword ptr [r11 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t536;
    *(uint8_t*)0x7fff001fef0e = t537;
    *(uint8_t*)0x7fff001fef0d = t538;
    *(uint8_t*)0x7fff001fef0c = t539;
    *(uint8_t*)0x7fff001fef0b = t540;
    *(uint8_t*)0x7fff001fef0a = t541;
    *(uint8_t*)0x7fff001fef09 = t542;
    *(uint64_t*)0x7fff001fef08 = v7530;

    // 0x180614047: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t543;
    *(uint8_t*)0x7fff001fef36 = t544;
    *(uint8_t*)0x7fff001fef35 = t545;
    *(uint8_t*)0x7fff001fef34 = t546;
    *(uint8_t*)0x7fff001fef33 = t547;
    *(uint8_t*)0x7fff001fef32 = t548;
    *(uint8_t*)0x7fff001fef31 = t549;
    *(uint64_t*)0x7fff001fef30 = v7590;

    // 0x18061404e: mov qword ptr [r11 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7621;

    // 0x180614066: movzx eax, r10b
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x1806140a4: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v7938;

    // 0x1806140ef: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8015;

    // 0x180614107: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8048;

    // 0x180614205: mov qword ptr [rsi + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t559;
    *(uint8_t*)0x7fff001fef7e = t560;
    *(uint8_t*)0x7fff001fef7d = t561;
    *(uint8_t*)0x7fff001fef7c = t562;
    *(uint8_t*)0x7fff001fef7b = t563;
    *(uint8_t*)0x7fff001fef7a = t564;
    *(uint8_t*)0x7fff001fef79 = t565;
    *(uint64_t*)0x7fff001fef78 = v8312;

    // 0x180614232: mov qword ptr [rsi + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v8352;

    // 0x180614239: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8333;

    // 0x18061424a: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8392;

    // 0x180614258: mov qword ptr [rsi + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v8411;

    // 0x18061427e: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8458;

    // 0x18061428f: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8477;

    // 0x1806142aa: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8500;

    // 0x1803d58ee: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1803d58f3;

    // 0x1803d58fb: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5900;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v8641;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v8645;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v8665;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8655;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t594;
    *(uint8_t*)0x7fff001fefd6 = t595;
    *(uint8_t*)0x7fff001fefd5 = t596;
    *(uint8_t*)0x7fff001fefd4 = t597;
    *(uint8_t*)0x7fff001fefd3 = t598;
    *(uint8_t*)0x7fff001fefd2 = t599;
    *(uint8_t*)0x7fff001fefd1 = t600;
    *(uint64_t*)0x7fff001fefd0 = v8661;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t601;
    *(uint8_t*)0x7fff001fefce = t602;
    *(uint8_t*)0x7fff001fefcd = t603;
    *(uint8_t*)0x7fff001fefcc = t604;
    *(uint8_t*)0x7fff001fefcb = t605;
    *(uint8_t*)0x7fff001fefca = t606;
    *(uint8_t*)0x7fff001fefc9 = t607;
    *(uint64_t*)0x7fff001fefc8 = v8619;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t608;
    *(uint8_t*)0x7fff001fefc6 = t609;
    *(uint8_t*)0x7fff001fefc5 = t610;
    *(uint8_t*)0x7fff001fefc4 = t611;
    *(uint8_t*)0x7fff001fefc3 = t612;
    *(uint8_t*)0x7fff001fefc2 = t613;
    *(uint8_t*)0x7fff001fefc1 = t614;
    *(uint64_t*)0x7fff001fefc0 = v8653;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;
```
