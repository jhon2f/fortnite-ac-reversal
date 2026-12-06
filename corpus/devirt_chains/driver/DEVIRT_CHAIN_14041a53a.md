# Devirtualized pseudocode — chain driver_14041a53a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a53a` |
| seed | `0xd21b3eb71b592dfc` |
| insns_emulated | `2418` |
| expected_insns | `2357` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140406703` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2155 |
| raw mem_writes | 2294 |
| stmts after lifting | 4449 |
| constant-only writes before fold | 2733 |
| constant-only writes after fold  | 2733 |
| byte-stores coalesced | 239 |
| stmts killed by DCE | 1939 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x1)
    t2 = (v3364 ^ v3362)
    t3 = (v3366 * v3362)
    t4 = (v3377 >> 0x3c)
    t5 = (v3386 >> 0x20)
    t6 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
    t7 = (v3404 ^ v3402)
    t8 = (v3406 * v3402)
    t9 = (v3417 >> 0x3c)
   t10 = (v3426 >> 0x20)
   t11 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t12 = (v3395 ^ v3373)
   t13 = (v3442 * v3362)
   t14 = (v3435 ^ v3413)
   t15 = (v3453 * v3402)
   t16 = (v3449 ^ v3460)
   t17 = (v3471 + v3464)
   t18 = (v3483 ^ v3481)
   t19 = (v3485 * v3481)
   t20 = (v3496 >> 0x3c)
   t21 = (v3505 >> 0x20)
   t22 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t23 = (v3514 ^ v3492)
   t24 = (v3521 * v3481)
   t25 = (v3528 ^ v3460)
   t26 = (v3539 ^ v3532)
   t27 = (v3550 ^ v3548)
   t28 = (v3552 * v3548)
   t29 = (v3563 >> 0x3c)
   t30 = (v3572 >> 0x20)
   t31 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t32 = (v3581 ^ v3559)
   t33 = (v3588 * v3548)
   t34 = (v3595 ^ v3460)
   t35 = (v3606 ^ v3599)
   t36 = (v3608 | v3541)
   t37 = concat(0x0, ((v3627 == 1) ? 0x1 : 0x0))
   t38 = (v3024 ^ v3631)
   t39 = (v3633 * v3631)
   t40 = (v3644 >> 0x3c)
   t41 = (v3653 >> 0x20)
   t42 = (v3655 >> (zext<64>(extract<7:0>(v3646)) & 0x3f))
   t43 = (v3662 ^ v3640)
   t44 = (v3669 * v3631)
   t45 = (v3676 ^ v3460)
   t46 = concat(0x0, ((v3702 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3706)
   t48 = (v3707 * v3473)
   t49 = (v3938 - v3714)
   t50 = (v3948 + v3714)
   t51 = (v4111 - v4118)
   t52 = (v4134 + v4126)
   t53 = (v4354 - v4148)
   t54 = (v4549 - v4148)
   t55 = (v4551 - v4370)
   t56 = (v4591 + v4570)
   t57 = (v4807 + v4148)
   t58 = (v4817 - v4809)
   t59 = concat(extract<63:8>(v4148), 0x0)
   t60 = (v5023 - v4148)
   t61 = (v5025 - v4370)
   t62 = (v5057 + v5049)
   t63 = (v4809 + v5067)
   t64 = (v5085 + v5077)
   t65 = (v5154 * v5156)
   t66 = (v5162 + v5156)
   t67 = (v5398 - v5396)
   t68 = (v5436 + v5396)
   t69 = (v5636 + v5099)
   t70 = (v9059 + v9049)
   t71 = (v9041 + v9091)
   t72 = (v9143 + v9032)
   t73 = (v9223 + v9235)
   t74 = (v9289 * v9285)
   t75 = (v9277 ^ v6139)
   t76 = (v9295 + v9291)
   t77 = (v9316 * v9287)
   t78 = (v9342 * v9287)
   t79 = (v9348 * v9287)
   t80 = (v9375 + v9385)
   t81 = (v9598 + v9590)
   t82 = (v10120 * v10122)
   t83 = (v10296 * v10298)
   t84 = (v10972 + v10964)
   t85 = (v10996 + v11014)
   t86 = (v11016 + 0xa1ff4)
   t87 = (v11054 + v11046)
   t88 = (v11108 + v11014)
   t89 = (v11239 + v9245)
   t90 = zext<?>(v11353)
   t91 = zext<?>(v11564)
   t92 = zext<?>(v11625)
   t93 = zext<?>(v11956)
   t94 = zext<?>(v12047)
   t95 = (v12100 + v12098)
   t96 = (v12121 + v12098)
   t97 = (v12102 + 0x140003dc3)
   t98 = (v12150 + v12142)
   t99 = concat(0x0, (((~(v12239) & ~(v12243)) == 1) ? 0x1 : 0x0))
  t100 = (v12249 ^ v12212)
  t101 = (v12264 + v12251)
  t102 = (v12280 + v12272)
  t103 = (v12282 * v12245)
  t104 = (v12294 ^ v12212)
  t105 = concat(0x5e83e3251556b9, (((~(v12307) & ~(v12311)) == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v12328) & ~(v12332)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, ((v12347 == 1) ? 0x1 : 0x0))
  t108 = (v12422 - v12296)
  t109 = (v12451 + v12443)
  t110 = concat(0x0, (((v12347 == 1) ? 0x1 : 0x0) | (((~(v12307) & ~(v12311)) == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v12469)
  t112 = (v12453 * v12470)
  t113 = (v12476 ^ v12212)
  t114 = (v12478 - v12296)
  t115 = (v12485 - v12472)
  t116 = (v12501 + v12493)
  t117 = (v12296 + v12430)
  t118 = (v12511 + v12472)
  t119 = (v12503 * v12245)
  t120 = (v12519 + v12538)
  t121 = (v12561 ^ v12212)
  t122 = (v12563 + v12364)
  t123 = -(v12684)
  t124 = (v12700 + v12692)
  t125 = (v12710 + v12684)
  t126 = (v12702 * v12245)
  t127 = (v12712 + v12720)
  t128 = (v12745 ^ v12743)
  t129 = (v12747 * v12743)
  t130 = (v12758 >> 0x3c)
  t131 = (v12767 >> 0x20)
  t132 = (v12769 >> (zext<64>(extract<7:0>(v12760)) & 0x3f))
  t133 = (v12785 ^ v12783)
  t134 = (v12787 * v12783)
  t135 = (v12798 >> 0x3c)
  t136 = (v12807 >> 0x20)
  t137 = (v12809 >> (zext<64>(extract<7:0>(v12800)) & 0x3f))
  t138 = (v12776 ^ v12754)
  t139 = (v12823 * v12743)
  t140 = (v12816 ^ v12794)
  t141 = (v12834 * v12783)
  t142 = (v12830 ^ v12841)
  t143 = (v12852 + v12845)
  t144 = (v12864 ^ v12862)
  t145 = (v12866 * v12862)
  t146 = (v12877 >> 0x3c)
  t147 = (v12886 >> 0x20)
  t148 = (v12888 >> (zext<64>(extract<7:0>(v12879)) & 0x3f))
  t149 = (v12895 ^ v12873)
  t150 = (v12902 * v12862)
  t151 = (v12909 ^ v12841)
  t152 = (v12920 ^ v12913)
  t153 = (v12931 ^ v12929)
  t154 = (v12933 * v12929)
  t155 = (v12944 >> 0x3c)
  t156 = (v12953 >> 0x20)
  t157 = (v12955 >> (zext<64>(extract<7:0>(v12946)) & 0x3f))
  t158 = (v12962 ^ v12940)
  t159 = (v12969 * v12929)
  t160 = (v12976 ^ v12841)
  t161 = (v12987 ^ v12980)
  t162 = (v12989 | v12922)
  t163 = concat(0x0, ((v13008 == 1) ? 0x1 : 0x0))
  t164 = (v12403 ^ v13012)
  t165 = (v13014 * v13012)
  t166 = (v13025 >> 0x3c)
  t167 = (v13034 >> 0x20)
  t168 = (v13036 >> (zext<64>(extract<7:0>(v13027)) & 0x3f))
  t169 = (v13043 ^ v13021)
  t170 = (v13050 * v13012)
  t171 = (v13057 ^ v12841)
  t172 = concat(0x0, ((v13083 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v13087)
  t174 = (v13088 * v12854)
  t175 = zext<?>(v13297)
  t176 = zext<?>(v13300)
  t177 = zext<?>(v13303)
  t178 = (v13322 - v13095)
  t179 = (v13324 * v13304)
  t180 = concat(extract<63:8>(v13301), 0x0)
  t181 = (v13332 + v13095)
  t182 = (v13495 - v13502)
  t183 = (v13518 + v13510)
  t184 = zext<?>(v13729)
  t185 = concat(extract<63:8>(v13730), (extract<7:0>(v13284) & (((~(v12307) & ~(v12311)) == 1) ? 0x1 : 0x0)))
  t186 = (v13739 - v13532)
  t187 = zext<?>(v13750)
  t188 = (v13741 * v13751)
  t189 = (v13936 - v13532)
  t190 = (v13938 - v13757)
  t191 = (v13978 + v13957)
  t192 = zext<?>(v14183)
  t193 = concat(extract<63:8>(v14184), (extract<7:0>(v14181) & (((~(v12239) & ~(v12243)) == 1) ? 0x1 : 0x0)))
  t194 = (v14195 + v13532)
  t195 = (v14205 - v14197)
  t196 = zext<?>(v14216)
  t197 = (v14207 * v14217)
  t198 = concat(extract<63:8>(v13532), 0x0)
  t199 = (v14413 - v13532)
  t200 = (v14415 - v13757)
  t201 = (v14431 - v14230)
  t202 = (v14447 + v14439)
  t203 = (v14197 + v14457)
  t204 = (v14459 + v14230)
  t205 = (v14475 + v14467)
  t206 = zext<?>(v14499)
  t207 = concat(extract<63:8>(v14500), ~(extract<7:0>(v14497)))
  t208 = concat(extract<63:8>(v14500), (~(extract<7:0>(v14497)) | ((v12218 == 1) ? 0x1 : 0x0)))
  t209 = zext<?>(v14523)
  t210 = zext<?>(v14526)
  t211 = zext<?>(v14534)
  t212 = (v14549 * v14551)
  t213 = (v14553 * v14542)
  t214 = (v14557 + v14551)
  t215 = (v14597 * v14542)
  t216 = (v14601 + v14595)
  t217 = concat(extract<63:8>(v14624), (extract<7:0>(v14624) ^ 0x45))
  t218 = concat(extract<63:8>(v14624), ((extract<7:0>(v14624) ^ 0x45) + 0xaf))
  t219 = zext<?>(v14653)
  t220 = (v14656 * v14663)
  t221 = (v14665 - v14247)
  t222 = (v14669 * v13751)
  t223 = (v14679 - v14683)
  t224 = (v14699 + v14247)
  t225 = -(v14707)
  t226 = (v14723 * v14731)
  t227 = (v14707 + v14733)
  t228 = (v14737 - v14733)
  t229 = (v13751 | v14731)
  t230 = (v14812 | v14786)
  t231 = (v14826 * v14797)
  t232 = (v14896 + v14888)
  t233 = (v14929 * v14786)
  t234 = (v14937 * v14786)
  t235 = (v14945 + v14949)
  t236 = (v14951 * v14515)
  t237 = (v14945 - v14953)
  t238 = (v14965 + v14957)
  t239 = (v14967 * v14731)
  t240 = (v14957 - v14975)
  t241 = (v14979 + v14949)
  t242 = (v14931 + v12364)
  t243 = (v14999 + v14953)
  t244 = (v15007 + v14975)
  t245 = (v15031 + v15023)
  t246 = (v15033 + v14489)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v2820)
  t332 = extract<55:48>(v2820)
  t333 = extract<47:40>(v2820)
  t334 = extract<39:32>(v2820)
  t335 = extract<31:24>(v2820)
  t336 = extract<23:16>(v2820)
  t337 = extract<15:8>(v2820)
  t338 = extract<63:56>(v3011)
  t339 = extract<55:48>(v3011)
  t340 = extract<47:40>(v3011)
  t341 = extract<39:32>(v3011)
  t342 = extract<31:24>(v3011)
  t343 = extract<23:16>(v3011)
  t344 = extract<15:8>(v3011)
  t345 = (v3680 - v3687)
  t346 = (extract<31:0>(v3704) & extract<31:0>(v3629))
  t347 = extract<63:56>(v4148)
  t348 = extract<55:48>(v4148)
  t349 = extract<47:40>(v4148)
  t350 = extract<39:32>(v4148)
  t351 = extract<31:24>(v4148)
  t352 = extract<23:16>(v4148)
  t353 = extract<15:8>(v4148)
  t354 = extract<63:56>(v4370)
  t355 = extract<55:48>(v4370)
  t356 = extract<47:40>(v4370)
  t357 = extract<39:32>(v4370)
  t358 = extract<31:24>(v4370)
  t359 = extract<23:16>(v4370)
  t360 = extract<15:8>(v4370)
  t361 = extract<63:56>(v5099)
  t362 = extract<55:48>(v5099)
  t363 = extract<47:40>(v5099)
  t364 = extract<39:32>(v5099)
  t365 = extract<31:24>(v5099)
  t366 = extract<23:16>(v5099)
  t367 = extract<15:8>(v5099)
  t368 = extract<63:56>(v5166)
  t369 = extract<55:48>(v5166)
  t370 = extract<47:40>(v5166)
  t371 = extract<39:32>(v5166)
  t372 = extract<31:24>(v5166)
  t373 = extract<23:16>(v5166)
  t374 = extract<15:8>(v5166)
  t375 = extract<63:56>(v5440)
  t376 = extract<55:48>(v5440)
  t377 = extract<47:40>(v5440)
  t378 = extract<39:32>(v5440)
  t379 = extract<31:24>(v5440)
  t380 = extract<23:16>(v5440)
  t381 = extract<15:8>(v5440)
  t382 = extract<63:56>(v5660)
  t383 = extract<55:48>(v5660)
  t384 = extract<47:40>(v5660)
  t385 = extract<39:32>(v5660)
  t386 = extract<31:24>(v5660)
  t387 = extract<23:16>(v5660)
  t388 = extract<15:8>(v5660)
  t389 = extract<63:56>(v5996)
  t390 = extract<55:48>(v5996)
  t391 = extract<47:40>(v5996)
  t392 = extract<39:32>(v5996)
  t393 = extract<31:24>(v5996)
  t394 = extract<23:16>(v5996)
  t395 = extract<15:8>(v5996)
  t396 = extract<63:56>(v6009)
  t397 = extract<55:48>(v6009)
  t398 = extract<47:40>(v6009)
  t399 = extract<39:32>(v6009)
  t400 = extract<31:24>(v6009)
  t401 = extract<23:16>(v6009)
  t402 = extract<15:8>(v6009)
  t403 = extract<63:56>(v6022)
  t404 = extract<55:48>(v6022)
  t405 = extract<47:40>(v6022)
  t406 = extract<39:32>(v6022)
  t407 = extract<31:24>(v6022)
  t408 = extract<23:16>(v6022)
  t409 = extract<15:8>(v6022)
  t410 = extract<63:56>(v6048)
  t411 = extract<55:48>(v6048)
  t412 = extract<47:40>(v6048)
  t413 = extract<39:32>(v6048)
  t414 = extract<31:24>(v6048)
  t415 = extract<23:16>(v6048)
  t416 = extract<15:8>(v6048)
  t417 = extract<63:56>(v6061)
  t418 = extract<55:48>(v6061)
  t419 = extract<47:40>(v6061)
  t420 = extract<39:32>(v6061)
  t421 = extract<31:24>(v6061)
  t422 = extract<23:16>(v6061)
  t423 = extract<15:8>(v6061)
  t424 = extract<63:56>(v6074)
  t425 = extract<55:48>(v6074)
  t426 = extract<47:40>(v6074)
  t427 = extract<39:32>(v6074)
  t428 = extract<31:24>(v6074)
  t429 = extract<23:16>(v6074)
  t430 = extract<15:8>(v6074)
  t431 = extract<63:56>(v6100)
  t432 = extract<55:48>(v6100)
  t433 = extract<47:40>(v6100)
  t434 = extract<39:32>(v6100)
  t435 = extract<31:24>(v6100)
  t436 = extract<23:16>(v6100)
  t437 = extract<15:8>(v6100)
  t438 = extract<63:56>(v6113)
  t439 = extract<55:48>(v6113)
  t440 = extract<47:40>(v6113)
  t441 = extract<39:32>(v6113)
  t442 = extract<31:24>(v6113)
  t443 = extract<23:16>(v6113)
  t444 = extract<15:8>(v6113)
  t445 = extract<63:56>(v6139)
  t446 = extract<55:48>(v6139)
  t447 = extract<47:40>(v6139)
  t448 = extract<39:32>(v6139)
  t449 = extract<31:24>(v6139)
  t450 = extract<23:16>(v6139)
  t451 = extract<15:8>(v6139)
  t452 = extract<63:56>(v6152)
  t453 = extract<55:48>(v6152)
  t454 = extract<47:40>(v6152)
  t455 = extract<39:32>(v6152)
  t456 = extract<31:24>(v6152)
  t457 = extract<23:16>(v6152)
  t458 = extract<15:8>(v6152)
  t459 = extract<63:56>(v6165)
  t460 = extract<55:48>(v6165)
  t461 = extract<47:40>(v6165)
  t462 = extract<39:32>(v6165)
  t463 = extract<31:24>(v6165)
  t464 = extract<23:16>(v6165)
  t465 = extract<15:8>(v6165)
  t466 = extract<63:56>(v9061)
  t467 = extract<55:48>(v9061)
  t468 = extract<47:40>(v9061)
  t469 = extract<39:32>(v9061)
  t470 = extract<31:24>(v9061)
  t471 = extract<23:16>(v9061)
  t472 = extract<15:8>(v9061)
  t473 = extract<63:56>(v9091)
  t474 = extract<55:48>(v9091)
  t475 = extract<47:40>(v9091)
  t476 = extract<39:32>(v9091)
  t477 = extract<31:24>(v9091)
  t478 = extract<23:16>(v9091)
  t479 = extract<15:8>(v9091)
  t480 = extract<63:56>(v9143)
  t481 = extract<55:48>(v9143)
  t482 = extract<47:40>(v9143)
  t483 = extract<39:32>(v9143)
  t484 = extract<31:24>(v9143)
  t485 = extract<23:16>(v9143)
  t486 = extract<15:8>(v9143)
  t487 = extract<63:56>(v9162)
  t488 = extract<55:48>(v9162)
  t489 = extract<47:40>(v9162)
  t490 = extract<39:32>(v9162)
  t491 = extract<31:24>(v9162)
  t492 = extract<23:16>(v9162)
  t493 = extract<15:8>(v9162)
  t494 = extract<63:56>(v9245)
  t495 = extract<55:48>(v9245)
  t496 = extract<47:40>(v9245)
  t497 = extract<39:32>(v9245)
  t498 = extract<31:24>(v9245)
  t499 = extract<23:16>(v9245)
  t500 = extract<15:8>(v9245)
  t501 = extract<63:56>(v9660)
  t502 = extract<55:48>(v9660)
  t503 = extract<47:40>(v9660)
  t504 = extract<39:32>(v9660)
  t505 = extract<31:24>(v9660)
  t506 = extract<23:16>(v9660)
  t507 = extract<15:8>(v9660)
  t508 = extract<63:56>(v9650)
  t509 = extract<55:48>(v9650)
  t510 = extract<47:40>(v9650)
  t511 = extract<39:32>(v9650)
  t512 = extract<31:24>(v9650)
  t513 = extract<23:16>(v9650)
  t514 = extract<15:8>(v9650)
  t515 = extract<63:56>(v9778)
  t516 = extract<55:48>(v9778)
  t517 = extract<47:40>(v9778)
  t518 = extract<39:32>(v9778)
  t519 = extract<31:24>(v9778)
  t520 = extract<23:16>(v9778)
  t521 = extract<15:8>(v9778)
  t522 = extract<63:56>(v10496)
  t523 = extract<55:48>(v10496)
  t524 = extract<47:40>(v10496)
  t525 = extract<39:32>(v10496)
  t526 = extract<31:24>(v10496)
  t527 = extract<23:16>(v10496)
  t528 = extract<15:8>(v10496)
  t529 = extract<63:56>(v10787)
  t530 = extract<55:48>(v10787)
  t531 = extract<47:40>(v10787)
  t532 = extract<39:32>(v10787)
  t533 = extract<31:24>(v10787)
  t534 = extract<23:16>(v10787)
  t535 = extract<15:8>(v10787)
  t536 = extract<63:56>(v11118)
  t537 = extract<55:48>(v11118)
  t538 = extract<47:40>(v11118)
  t539 = extract<39:32>(v11118)
  t540 = extract<31:24>(v11118)
  t541 = extract<23:16>(v11118)
  t542 = extract<15:8>(v11118)
  t543 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t544 = concat(v10835, v10836, v10837, v10838, v10839, v10840, v10841, v10842, v10792, v10793, v10794, v10795, v10796, v10797, v10798, v10799)
  t545 = concat(v10501, v10502, v10503, v10504, v10505, v10506, v10507, v10508, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t546 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9783, v9784, v9785, v9786, v9787, v9788, v9789, v9790)
  t547 = concat(v9674, v9675, v9676, v9677, v9678, v9679, v9680, v9681, v9663, v9664, v9665, v9666, v9667, v9668, v9669, v9670)
  t548 = extract<63:56>(v12102)
  t549 = extract<55:48>(v12102)
  t550 = extract<47:40>(v12102)
  t551 = extract<39:32>(v12102)
  t552 = extract<31:24>(v12102)
  t553 = extract<23:16>(v12102)
  t554 = extract<15:8>(v12102)
  t555 = extract<63:56>(v12123)
  t556 = extract<55:48>(v12123)
  t557 = extract<47:40>(v12123)
  t558 = extract<39:32>(v12123)
  t559 = extract<31:24>(v12123)
  t560 = extract<23:16>(v12123)
  t561 = extract<15:8>(v12123)
  t562 = extract<63:56>(v11263)
  t563 = extract<55:48>(v11263)
  t564 = extract<47:40>(v11263)
  t565 = extract<39:32>(v11263)
  t566 = extract<31:24>(v11263)
  t567 = extract<23:16>(v11263)
  t568 = extract<15:8>(v11263)
  t569 = extract<63:56>(v12186)
  t570 = extract<55:48>(v12186)
  t571 = extract<47:40>(v12186)
  t572 = extract<39:32>(v12186)
  t573 = extract<31:24>(v12186)
  t574 = extract<23:16>(v12186)
  t575 = extract<15:8>(v12186)
  t576 = extract<63:56>(v12199)
  t577 = extract<55:48>(v12199)
  t578 = extract<47:40>(v12199)
  t579 = extract<39:32>(v12199)
  t580 = extract<31:24>(v12199)
  t581 = extract<23:16>(v12199)
  t582 = extract<15:8>(v12199)
  t583 = (v12212 - v12214)
  t584 = ((v12218 == 1) ? 0x1 : 0x0)
  t585 = (v12212 - v12228)
  t586 = (v12212 - v12303)
  t587 = (v12212 - v12317)
  t588 = extract<31:0>(v12334)
  t589 = (v12212 - v12343)
  t590 = extract<63:56>(v12390)
  t591 = extract<55:48>(v12390)
  t592 = extract<47:40>(v12390)
  t593 = extract<39:32>(v12390)
  t594 = extract<31:24>(v12390)
  t595 = extract<23:16>(v12390)
  t596 = extract<15:8>(v12390)
  t597 = (((v12347 == 1) ? 0x1 : 0x0) | (((~(v12307) & ~(v12311)) == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v12468)
  t599 = extract<63:56>(v12542)
  t600 = extract<55:48>(v12542)
  t601 = extract<47:40>(v12542)
  t602 = extract<39:32>(v12542)
  t603 = extract<31:24>(v12542)
  t604 = extract<23:16>(v12542)
  t605 = extract<15:8>(v12542)
  t606 = extract<63:56>(v12724)
  t607 = extract<55:48>(v12724)
  t608 = extract<47:40>(v12724)
  t609 = extract<39:32>(v12724)
  t610 = extract<31:24>(v12724)
  t611 = extract<23:16>(v12724)
  t612 = extract<15:8>(v12724)
  t613 = (v13061 - v13068)
  t614 = (extract<31:0>(v13085) & extract<31:0>(v13010))
  t615 = extract<63:56>(v12570)
  t616 = extract<55:48>(v12570)
  t617 = extract<47:40>(v12570)
  t618 = extract<39:32>(v12570)
  t619 = extract<31:24>(v12570)
  t620 = extract<23:16>(v12570)
  t621 = extract<15:8>(v12570)
  t622 = extract<31:0>(v13284)
  t623 = (v13297 & v13300)
  t624 = extract<63:56>(v13304)
  t625 = extract<55:48>(v13304)
  t626 = extract<47:40>(v13304)
  t627 = extract<39:32>(v13304)
  t628 = extract<31:24>(v13303)
  t629 = extract<23:16>(v13303)
  t630 = extract<15:8>(v13303)
  t631 = (extract<7:0>(v13284) & (((~(v12307) & ~(v12311)) == 1) ? 0x1 : 0x0))
  t632 = zext<?>(v13749)
  t633 = extract<63:56>(v13532)
  t634 = extract<55:48>(v13532)
  t635 = extract<47:40>(v13532)
  t636 = extract<39:32>(v13532)
  t637 = extract<31:24>(v13532)
  t638 = extract<23:16>(v13532)
  t639 = extract<15:8>(v13532)
  t640 = extract<63:56>(v13757)
  t641 = extract<55:48>(v13757)
  t642 = extract<47:40>(v13757)
  t643 = extract<39:32>(v13757)
  t644 = extract<31:24>(v13757)
  t645 = extract<23:16>(v13757)
  t646 = extract<15:8>(v13757)
  t647 = extract<31:0>(v14181)
  t648 = (extract<7:0>(v14181) & (((~(v12239) & ~(v12243)) == 1) ? 0x1 : 0x0))
  t649 = zext<?>(v14215)
  t650 = extract<63:56>(v14217)
  t651 = extract<55:48>(v14217)
  t652 = extract<47:40>(v14217)
  t653 = extract<39:32>(v14217)
  t654 = extract<31:24>(v14216)
  t655 = extract<23:16>(v14216)
  t656 = extract<15:8>(v14216)
  t657 = extract<63:56>(v14289)
  t658 = extract<55:48>(v14289)
  t659 = extract<47:40>(v14289)
  t660 = extract<39:32>(v14289)
  t661 = extract<31:24>(v14289)
  t662 = extract<23:16>(v14289)
  t663 = extract<15:8>(v14289)
  t664 = extract<31:0>(v14497)
  t665 = (~(extract<7:0>(v14497)) | ((v12218 == 1) ? 0x1 : 0x0))
  t666 = zext<?>(v14522)
  t667 = (v14523 & v13750)
  t668 = (v14526 & 0x1)
  t669 = extract<63:56>(v14489)
  t670 = extract<55:48>(v14489)
  t671 = extract<47:40>(v14489)
  t672 = extract<39:32>(v14489)
  t673 = extract<31:24>(v14489)
  t674 = extract<23:16>(v14489)
  t675 = extract<15:8>(v14489)
  t676 = extract<63:56>(v14561)
  t677 = extract<55:48>(v14561)
  t678 = extract<47:40>(v14561)
  t679 = extract<39:32>(v14561)
  t680 = extract<31:24>(v14561)
  t681 = extract<23:16>(v14561)
  t682 = extract<15:8>(v14561)
  t683 = extract<63:56>(v14605)
  t684 = extract<55:48>(v14605)
  t685 = extract<47:40>(v14605)
  t686 = extract<39:32>(v14605)
  t687 = extract<31:24>(v14605)
  t688 = extract<23:16>(v14605)
  t689 = extract<15:8>(v14605)
  t690 = ((extract<7:0>(v14624) ^ 0x45) + 0xaf)
  t691 = zext<?>(v14652)
  t692 = extract<63:56>(v14765)
  t693 = extract<55:48>(v14765)
  t694 = extract<47:40>(v14765)
  t695 = extract<39:32>(v14765)
  t696 = extract<31:24>(v14765)
  t697 = extract<23:16>(v14765)
  t698 = extract<15:8>(v14765)
  t699 = extract<63:56>(v14837)
  t700 = extract<55:48>(v14837)
  t701 = extract<47:40>(v14837)
  t702 = extract<39:32>(v14837)
  t703 = extract<31:24>(v14837)
  t704 = extract<23:16>(v14837)
  t705 = extract<15:8>(v14837)
  t706 = extract<63:56>(v14910)
  t707 = extract<55:48>(v14910)
  t708 = extract<47:40>(v14910)
  t709 = extract<39:32>(v14910)
  t710 = extract<31:24>(v14910)
  t711 = extract<23:16>(v14910)
  t712 = extract<15:8>(v14910)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dc32d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14015ddc2: mov rbp, rsp
    rbp = v2783;

    // 0x14015ddcc: mov r9, r12
    r9 = v2673;

    // 0x14015ddcf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14015ddda: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14015dde6: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14015de12: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14015de2e: mov rdx, rsi
    rdx = v2868;

    // 0x14015de31: mov r10, rsi
    r10 = v2868;

    // 0x14015de65: seta r13b
    r13 = t1;

    // 0x14015de93: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x14015dea1: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v2406;

    // 0x14015deac: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x14015deba: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14015dec1: mov r8, qword ptr [r9 + 0x198]
    r8 = v2729;

    // 0x14015ded9: mov r15, r10
    r15 = v2883;

    // 0x14015def6: imul r8, rcx
    r8 = v3074;

    // 0x14015df28: add r12, r10
    r12 = v3138;

    // 0x14015df3c: mov r15, r11
    r15 = v2833;

    // 0x14015df47: mov r10, rsi
    r10 = v3191;

    // 0x14015df4a: or r10, r8
    r10 = v3193;

    // 0x14015df50: add r10, rsi
    r10 = v3204;

    // 0x14015df5a: add rsi, r8
    rsi = v3193;

    // 0x14015df7f: or rsi, r11
    rsi = v3278;

    // 0x14015dfaa: add rsi, r8
    rsi = v3331;

    // 0x14015dfbb: mov r11, rdx
    r11 = v3024;

    // 0x14015dfbe: xor r11, r8
    r11 = t2;

    // 0x14015dfc1: imul r11, r8
    r11 = t3;

    // 0x14015dfc5: mov rcx, r11
    rcx = v3373;

    // 0x14015dfc8: shr rcx, 0x3c
    rcx = t4;

    // 0x14015dfcc: mov r10, r11
    r10 = v3373;

    // 0x14015dfcf: shr r10, 0x20
    r10 = t5;

    // 0x14015dfd3: shr r10, cl
    r10 = t6;

    // 0x14015dfe0: mov r14, rdx
    r14 = v3024;

    // 0x14015dfe3: xor r14, rbx
    r14 = t7;

    // 0x14015dfe6: imul r14, rbx
    r14 = t8;

    // 0x14015dfea: mov rcx, r14
    rcx = v3413;

    // 0x14015dfed: shr rcx, 0x3c
    rcx = t9;

    // 0x14015dff1: mov rsi, r14
    rsi = v3413;

    // 0x14015dff4: shr rsi, 0x20
    rsi = t10;

    // 0x14015dff8: shr rsi, cl
    rsi = t11;

    // 0x14015dffb: xor r10, r11
    r10 = t12;

    // 0x14015dffe: imul r10, r8
    r10 = t13;

    // 0x14015e002: xor rsi, r14
    rsi = t14;

    // 0x14015e005: imul rsi, rbx
    rsi = t15;

    // 0x14015e009: xor r10, rsi
    r10 = t16;

    // 0x14015e016: add r8, r10
    r8 = t17;

    // 0x14015e023: mov r11, rdx
    r11 = v3024;

    // 0x14015e026: xor r11, r10
    r11 = t18;

    // 0x14015e029: imul r11, r10
    r11 = t19;

    // 0x14015e02d: mov rcx, r11
    rcx = v3492;

    // 0x14015e030: shr rcx, 0x3c
    rcx = t20;

    // 0x14015e034: mov rbx, r11
    rbx = v3492;

    // 0x14015e037: shr rbx, 0x20
    rbx = t21;

    // 0x14015e03b: shr rbx, cl
    rbx = t22;

    // 0x14015e03e: xor rbx, r11
    rbx = t23;

    // 0x14015e041: imul rbx, r10
    rbx = t24;

    // 0x14015e045: xor rbx, rsi
    rbx = t25;

    // 0x14015e052: xor r10, rbx
    r10 = t26;

    // 0x14015e05f: mov rbx, rdx
    rbx = v3024;

    // 0x14015e062: xor rbx, r11
    rbx = t27;

    // 0x14015e065: imul rbx, r11
    rbx = t28;

    // 0x14015e069: mov rcx, rbx
    rcx = v3559;

    // 0x14015e06c: shr rcx, 0x3c
    rcx = t29;

    // 0x14015e070: mov r14, rbx
    r14 = v3559;

    // 0x14015e073: shr r14, 0x20
    r14 = t30;

    // 0x14015e077: shr r14, cl
    r14 = t31;

    // 0x14015e07a: xor r14, rbx
    r14 = t32;

    // 0x14015e07d: imul r14, r11
    r14 = t33;

    // 0x14015e081: xor r14, rsi
    r14 = t34;

    // 0x14015e08e: xor rcx, r14
    rcx = t35;

    // 0x14015e093: or rcx, r10
    rcx = t36;

    // 0x14015e096: sete bl
    rbx = t37;

    // 0x14015e0a3: xor rdx, r10
    rdx = t38;

    // 0x14015e0a6: imul rdx, r10
    rdx = t39;

    // 0x14015e0aa: mov rcx, rdx
    rcx = v3640;

    // 0x14015e0ad: shr rcx, 0x3c
    rcx = t40;

    // 0x14015e0b1: mov r11, rdx
    r11 = v3640;

    // 0x14015e0b4: shr r11, 0x20
    r11 = t41;

    // 0x14015e0b8: shr r11, cl
    r11 = t42;

    // 0x14015e0bb: xor r11, rdx
    r11 = t43;

    // 0x14015e0be: imul r11, r10
    r11 = t44;

    // 0x14015e0c2: xor r11, rsi
    r11 = t45;

    // 0x14015e0d4: sete dl
    rdx = t46;

    // 0x14015e0d7: and edx, ebx
    rdx = t47;

    // 0x14015e0d9: imul rdx, r8
    rdx = t48;

    // 0x14015e0e7: mov r10, rax
    r10 = v2936;

    // 0x14015e0f1: mov rcx, r10
    rcx = v3729;

    // 0x14015e0f8: mov rsi, r10
    rsi = v3729;

    // 0x14015e10c: mov rbx, rax
    rbx = v2936;

    // 0x14015e116: mov rcx, rbx
    rcx = v3769;

    // 0x14015e11d: mov r14, rbx
    r14 = v3769;

    // 0x14015e14f: mov r11, rax
    r11 = v2936;

    // 0x14015e159: mov rcx, r11
    rcx = v3847;

    // 0x14015e160: mov rbx, r11
    rbx = v3847;

    // 0x14015e181: mov r14, r15
    r14 = v3189;

    // 0x14015e1a0: sub r8, rdx
    r8 = t49;

    // 0x14015e1a3: imul r8, rdi
    r8 = v3940;

    // 0x14015e1b7: mov r11, rax
    r11 = v2936;

    // 0x14015e1c1: mov rcx, r11
    rcx = v3972;

    // 0x14015e1c8: mov r15, r11
    r15 = v3972;

    // 0x14015e1fb: mov r11, rdi
    r11 = v4042;

    // 0x14015e213: mov rcx, rax
    rcx = v4071;

    // 0x14015e21a: mov r10, rax
    r10 = v4071;

    // 0x14015e22e: add r8, rdx
    r8 = t50;

    // 0x14015e231: sub r10, r8
    r10 = t51;

    // 0x14015e23e: add rbx, r10
    rbx = t52;

    // 0x14015e245: add rbx, r8
    rbx = v4118;

    // 0x14015e252: mov r10, qword ptr [rbp - 0x58]
    r10 = v2998;

    // 0x14015e256: mov rsi, r10
    rsi = v4158;

    // 0x14015e259: xor rsi, rdx
    rsi = v4156;

    // 0x14015e260: mov rcx, rsi
    rcx = v4169;

    // 0x14015e267: mov rax, rsi
    rax = v4169;

    // 0x14015e27b: mov r8, r10
    r8 = v4158;

    // 0x14015e27e: mov r9, r10
    r9 = v4158;

    // 0x14015e281: xor r8, rdi
    r8 = v4198;

    // 0x14015e288: mov rcx, r8
    rcx = v4211;

    // 0x14015e28f: mov r10, r8
    r10 = v4211;

    // 0x14015e2c1: mov rdi, r9
    rdi = v4202;

    // 0x14015e2c4: xor rdi, rsi
    rdi = v4278;

    // 0x14015e2cb: mov rcx, rdi
    rcx = v4289;

    // 0x14015e2d2: mov r8, rdi
    r8 = v4289;

    // 0x14015e303: sub rdi, rbx
    rdi = t53;

    // 0x14015e30a: imul rdi, r14
    rdi = v4356;

    // 0x14015e30e: mov r15, rdi
    r15 = v4366;

    // 0x14015e321: mov rdi, r9
    rdi = v4202;

    // 0x14015e324: xor rdi, rsi
    rdi = v4381;

    // 0x14015e32b: mov rcx, rdi
    rcx = v4392;

    // 0x14015e332: mov r10, rdi
    r10 = v4392;

    // 0x14015e374: mov rsi, r9
    rsi = v4202;

    // 0x14015e377: xor rsi, rdx
    rsi = v4480;

    // 0x14015e37e: mov rcx, rsi
    rcx = v4491;

    // 0x14015e385: mov rdi, rsi
    rdi = v4491;

    // 0x14015e39d: mov rax, rdi
    rax = v4531;

    // 0x14015e3a0: sub rax, rbx
    rax = t54;

    // 0x14015e3a7: sub rax, r15
    rax = t55;

    // 0x14015e3aa: mov r10, r15
    r10 = v4370;

    // 0x14015e3bb: add r15, rax
    r15 = t56;

    // 0x14015e3c8: mov rdx, r9
    rdx = v4202;

    // 0x14015e3cb: mov rdi, r9
    rdi = v4202;

    // 0x14015e3ce: xor rdi, r11
    rdi = v4601;

    // 0x14015e3d5: mov rcx, rdi
    rcx = v4614;

    // 0x14015e3dc: mov rsi, rdi
    rsi = v4614;

    // 0x14015e3f0: mov rax, rdx
    rax = v4603;

    // 0x14015e3f3: mov r13, rdx
    r13 = v4603;

    // 0x14015e3f6: xor rax, r9
    rax = v4643;

    // 0x14015e3fd: mov rcx, rax
    rcx = v4656;

    // 0x14015e404: mov rdx, rax
    rdx = v4656;

    // 0x14015e436: mov rdi, r13
    rdi = v4647;

    // 0x14015e439: xor rdi, rsi
    rdi = v4723;

    // 0x14015e440: mov rcx, rdi
    rcx = v4734;

    // 0x14015e447: mov r9, rdi
    r9 = v4734;

    // 0x14015e46c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3189;

    // 0x14015e473: mov r8, qword ptr [rbp - 0x48]
    r8 = v2866;

    // 0x14015e47a: lea rsi, [r10 + r15]
    rsi = v4578;

    // 0x14015e47e: add rsi, rbx
    rsi = t57;

    // 0x14015e48b: sub rdi, rsi
    rdi = t58;

    // 0x14015e49d: sete bl
    rbx = t59;

    // 0x14015e4aa: mov rax, r13
    rax = v4647;

    // 0x14015e4ad: mov r10, r13
    r10 = v4647;

    // 0x14015e4b0: xor rax, r9
    rax = v4853;

    // 0x14015e4b7: mov rcx, rax
    rcx = v4866;

    // 0x14015e4be: mov r11, rax
    r11 = v4866;

    // 0x14015e4d2: mov r13, qword ptr [rbp - 0x70]
    r13 = v3161;

    // 0x14015e4d6: mov r12, qword ptr [rbp - 0x68]
    r12 = v3343;

    // 0x14015e4de: and bl, r8b
    rbx = t59;

    // 0x14015e50f: mov r9, r10
    r9 = v4857;

    // 0x14015e512: xor r9, rax
    r9 = v4965;

    // 0x14015e519: mov rcx, r9
    rcx = v4976;

    // 0x14015e520: mov r11, r9
    r11 = v4976;

    // 0x14015e534: mov rax, r11
    rax = v5016;

    // 0x14015e537: sub rax, qword ptr [rbp - 0x20]
    rax = t60;

    // 0x14015e53b: sub rax, qword ptr [rbp - 0x28]
    rax = t61;

    // 0x14015e53f: sub rax, r15
    rax = v5033;

    // 0x14015e542: sub rax, rdi
    rax = v5041;

    // 0x14015e54f: add rdx, rax
    rdx = t62;

    // 0x14015e552: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2807;

    // 0x14015e559: add rsi, rbx
    rsi = t63;

    // 0x14015e55c: add rsi, rdi
    rsi = v5069;

    // 0x14015e569: add rcx, rsi
    rcx = t64;

    // 0x14015e570: add rcx, rdx
    rcx = v5087;

    // 0x14015e573: mov r9, qword ptr [rbp - 0x18]
    r9 = v3189;

    // 0x14015e57f: mov r8, qword ptr [rbp - 0x30]
    r8 = v4462;

    // 0x14015e583: mov rax, r8
    rax = v5120;

    // 0x14015e586: or rax, r14
    rax = v4364;

    // 0x14015e59e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2820;

    // 0x14015e5a5: imul rsi, rdi
    rsi = t65;

    // 0x14015e5a9: imul rsi, rdx
    rsi = v5158;

    // 0x14015e5ad: add rsi, rdi
    rsi = t66;

    // 0x14015e5b0: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x14015e5c7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2883;

    // 0x14015e5cf: imul rsi, rdx
    rsi = v5202;

    // 0x14015e5de: mov rdx, r9
    rdx = v5107;

    // 0x14015e5e7: mov rsi, rdx
    rsi = v5238;

    // 0x14015e5ea: mov rdx, r10
    rdx = v4857;

    // 0x14015e5f8: or rsi, rdx
    rsi = v5257;

    // 0x14015e605: imul rsi, rdx
    rsi = v5266;

    // 0x14015e609: sub rsi, r10
    rsi = v5268;

    // 0x14015e614: imul rsi, r14
    rsi = v5272;

    // 0x14015e61f: add rdi, rsi
    rdi = v5286;

    // 0x14015e622: add rdi, r10
    rdi = v5302;

    // 0x14015e625: mov r9, qword ptr [rbp - 0x78]
    r9 = v3285;

    // 0x14015e629: mov rsi, r9
    rsi = v5318;

    // 0x14015e633: mov r15, qword ptr [rbp - 0x40]
    r15 = v4827;

    // 0x14015e63e: add rdi, rsi
    rdi = v5310;

    // 0x14015e641: sub r9, rsi
    r9 = v5340;

    // 0x14015e648: add r9, rdi
    r9 = v5348;

    // 0x14015e653: mov r9, qword ptr [rbp - 0x10]
    r9 = v4042;

    // 0x14015e657: or r9, qword ptr [rbp - 0x60]
    r9 = v3920;

    // 0x14015e65b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3026;

    // 0x14015e662: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3011;

    // 0x14015e669: sub rsi, rdx
    rsi = t67;

    // 0x14015e66c: or r14, r15
    r14 = v4364;

    // 0x14015e66f: or r14, r13
    r14 = v5408;

    // 0x14015e675: or r14, r8
    r14 = v5422;

    // 0x14015e678: imul r14, rsi
    r14 = v5400;

    // 0x14015e67c: add r14, rdx
    r14 = t68;

    // 0x14015e699: sub r11, rdx
    r11 = v5016;

    // 0x14015e6a9: add rdx, rbx
    rdx = v5067;

    // 0x14015e6bd: add rdi, rsi
    rdi = v5501;

    // 0x14015e6d2: imul rdx, r9
    rdx = v5532;

    // 0x14015e6e7: imul r8, r9
    r8 = v5540;

    // 0x14015e6f9: imul rdi, rax
    rdi = v5554;

    // 0x14015e711: sub r8, rax
    r8 = v5560;

    // 0x14015e725: add rdx, rax
    rdx = v5610;

    // 0x14015e728: add rdx, r8
    rdx = v5618;

    // 0x14015e738: add rax, rcx
    rax = t69;

    // 0x14015e742: pop rbp
    rbp = v2057;

    // 0x14282b3f2: mov rbp, rsp
    rbp = v5665;

    // 0x14282b3fc: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5210;

    // 0x14282b404: mov r13, qword ptr [r12 + 0x198]
    r13 = v5513;

    // 0x14282b42a: mov r10, rax
    r10 = v5709;

    // 0x14282b44a: mov rdi, rcx
    rdi = v5687;

    // 0x14282b44d: mov r8, rcx
    r8 = v5687;

    // 0x14282b46b: mov r14, rdi
    r14 = v5751;

    // 0x14282b4c1: mov r8, rcx
    r8 = v5853;

    // 0x14282b4c7: sub r8, rdi
    r8 = v5863;

    // 0x14282b4da: add rdx, rdi
    rdx = v5889;

    // 0x14282b4e1: add rdx, r9
    rdx = v5897;

    // 0x14282b4fe: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14282b531: add r8, r9
    r8 = v5984;

    // 0x14282b534: mov rdi, qword ptr [r12]
    rdi = v5099;

    // 0x14282b53c: mov rdi, qword ptr [r12 + 8]
    rdi = v5166;

    // 0x14282b545: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14282b55a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14282b566: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14282b575: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14282b584: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5368;

    // 0x14282b590: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14282b59f: mov rdi, qword ptr [r12 + 0x100]
    rdi = v5440;

    // 0x14282b5bd: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14282b5cc: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14282b5db: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14282b602: mov rdi, rcx
    rdi = v5853;

    // 0x14282b61c: add rdx, r8
    rdx = v6224;

    // 0x14282b641: mov rdi, rcx
    rdi = v5853;

    // 0x14282b65b: add rdx, r8
    rdx = v6288;

    // 0x14282b680: mov rdi, rcx
    rdi = v5853;

    // 0x14282b69a: add rdx, r8
    rdx = v6352;

    // 0x14282b6bf: mov rdi, rcx
    rdi = v5853;

    // 0x14282b6d9: mov r15, r10
    r15 = v5713;

    // 0x14282b6dc: add rdx, r8
    rdx = v6416;

    // 0x14282b701: mov r8, rcx
    r8 = v5853;

    // 0x14282b714: mov r8, rdi
    r8 = v6470;

    // 0x14282b72e: sub r9, r8
    r9 = v6501;

    // 0x14282b754: sub rdi, r8
    rdi = v6470;

    // 0x14282b75a: add rdx, r8
    rdx = v6558;

    // 0x14282b75d: sub rdi, r10
    rdi = v6550;

    // 0x14282b760: add rdx, r10
    rdx = v6566;

    // 0x14282b767: add rdx, rdi
    rdx = v6582;

    // 0x14282b78c: mov r8, rcx
    r8 = v5853;

    // 0x14282b79f: mov r8, rdi
    r8 = v6638;

    // 0x14282b7b9: sub r9, r8
    r9 = v6669;

    // 0x14282b7c9: sub rdi, r8
    rdi = v6638;

    // 0x14282b7cf: add rdx, r8
    rdx = v6703;

    // 0x14282b7d6: sub rdi, r10
    rdi = v6695;

    // 0x14282b7d9: add rdx, r10
    rdx = v6711;

    // 0x14282b7e0: add rdx, rdi
    rdx = v6731;

    // 0x14282b802: mov r8, rcx
    r8 = v5853;

    // 0x14282b815: mov r8, rdi
    r8 = v6787;

    // 0x14282b836: sub r9, r8
    r9 = v6829;

    // 0x14282b846: sub rdi, r8
    rdi = v6787;

    // 0x14282b853: add rdx, r8
    rdx = v6863;

    // 0x14282b85a: sub rdi, r10
    rdi = v6855;

    // 0x14282b85d: add rdx, r10
    rdx = v6882;

    // 0x14282b864: add rdx, rdi
    rdx = v6902;

    // 0x14282b8a3: mov rdi, r14
    rdi = v5772;

    // 0x14282b8ac: sub rcx, rdx
    rcx = v6976;

    // 0x14282b8d0: sub rcx, rdx
    rcx = v7011;

    // 0x14282b8d3: sub rcx, r9
    rcx = v7023;

    // 0x14282b8e6: add r8, rdx
    r8 = v7049;

    // 0x14282b8e9: add r8, r9
    r8 = v7057;

    // 0x14282b8f0: add r8, rdi
    r8 = v7065;

    // 0x14282b8fd: mov r10, rax
    r10 = v6924;

    // 0x14282b900: xor r10, rdi
    r10 = v7085;

    // 0x14282b907: mov rcx, r10
    rcx = v7096;

    // 0x14282b90e: mov r9, r10
    r9 = v7096;

    // 0x14282b922: mov r15, rax
    r15 = v6924;

    // 0x14282b925: xor r15, r14
    r15 = v7125;

    // 0x14282b92c: mov rcx, r15
    rcx = v7136;

    // 0x14282b933: mov rdx, r15
    rdx = v7136;

    // 0x14282b965: mov r10, rax
    r10 = v6924;

    // 0x14282b968: xor r10, r9
    r10 = v7204;

    // 0x14282b96f: mov rcx, r10
    rcx = v7215;

    // 0x14282b976: mov r14, r10
    r14 = v7215;

    // 0x14282b9a1: mov r14, rax
    r14 = v6924;

    // 0x14282b9ab: xor r14, r9
    r14 = v7271;

    // 0x14282b9b2: mov rcx, r14
    rcx = v7293;

    // 0x14282b9b9: mov r15, r14
    r15 = v7293;

    // 0x14282b9ee: mov r14, rax
    r14 = v6924;

    // 0x14282b9f1: xor r14, r10
    r14 = v7365;

    // 0x14282b9f8: mov rcx, r14
    rcx = v7376;

    // 0x14282b9ff: mov r15, r14
    r15 = v7376;

    // 0x14282ba2f: mov r15, qword ptr [rbp - 0x30]
    r15 = v6035;

    // 0x14282ba33: mov r14, r15
    r14 = v7444;

    // 0x14282ba3d: mov rcx, r14
    rcx = v7455;

    // 0x14282ba44: mov rdx, r14
    rdx = v7455;

    // 0x14282ba4b: shr rdx, cl
    rdx = v7470;

    // 0x14282ba66: mov r10, r15
    r10 = v7444;

    // 0x14282ba70: mov rcx, r10
    rcx = v7517;

    // 0x14282ba77: mov rdi, r10
    rdi = v7517;

    // 0x14282ba95: mov r10, r15
    r10 = v7444;

    // 0x14282ba9f: mov rcx, r10
    rcx = v7575;

    // 0x14282baa6: mov r14, r10
    r14 = v7575;

    // 0x14282bae1: mov r10, r15
    r10 = v7444;

    // 0x14282baeb: mov rcx, r10
    rcx = v7658;

    // 0x14282baf2: mov r14, r10
    r14 = v7658;

    // 0x14282bb32: sub rdi, rax
    rdi = v7745;

    // 0x14282bb4d: mov r14, rcx
    r14 = v7789;

    // 0x14282bb5e: mov r10, r15
    r10 = v7444;

    // 0x14282bb68: mov rcx, r10
    rcx = v7820;

    // 0x14282bb6f: mov r9, r10
    r9 = v7820;

    // 0x14282bb83: add rdi, rax
    rdi = v7491;

    // 0x14282bb86: mov rcx, r9
    rcx = v7860;

    // 0x14282bb89: sub rcx, rdi
    rcx = v7875;

    // 0x14282bb9d: mov rdx, rax
    rdx = v7895;

    // 0x14282bbaa: mov r14, r15
    r14 = v7444;

    // 0x14282bbb4: mov rcx, r14
    rcx = v7912;

    // 0x14282bbbb: mov rsi, r14
    rsi = v7912;

    // 0x14282bbc5: add rdx, rdi
    rdx = v7867;

    // 0x14282bbd9: mov r10, r15
    r10 = v7444;

    // 0x14282bbdc: mov rax, r15
    rax = v7444;

    // 0x14282bbe6: mov rcx, r10
    rcx = v7973;

    // 0x14282bbed: mov r14, r10
    r14 = v7973;

    // 0x14282bc1f: mov rcx, r15
    rcx = v8038;

    // 0x14282bc26: mov r10, r15
    r10 = v8038;

    // 0x14282bc44: mov r15, rax
    r15 = v7964;

    // 0x14282bc4e: mov rcx, r15
    rcx = v8096;

    // 0x14282bc59: mov r12, r15
    r12 = v8096;

    // 0x14282bc9a: sub r14, rdx
    r14 = v8188;

    // 0x14282bcc5: mov r11, rcx
    r11 = v8230;

    // 0x14282bcd6: mov r8, rax
    r8 = v7964;

    // 0x14282bce0: mov rcx, r8
    rcx = v8261;

    // 0x14282bce7: mov rax, r8
    rax = v8261;

    // 0x14282bcfb: sub rax, rdx
    rax = v8301;

    // 0x14282bcfe: mov r13, rdx
    r13 = v7941;

    // 0x14282bd01: sub rax, r14
    rax = v8308;

    // 0x14282bd04: mov r12, r14
    r12 = v8211;

    // 0x14282bd15: mov r8, r15
    r8 = v8224;

    // 0x14282bd18: xor r8, rdi
    r8 = v8339;

    // 0x14282bd1f: mov rcx, r8
    rcx = v8350;

    // 0x14282bd26: mov rsi, r8
    rsi = v8350;

    // 0x14282bd2d: shr rsi, cl
    rsi = v8365;

    // 0x14282bd4e: mov r8, r15
    r8 = v8224;

    // 0x14282bd51: xor r8, rdi
    r8 = v8400;

    // 0x14282bd58: mov rcx, r8
    rcx = v8411;

    // 0x14282bd5f: mov rax, r8
    rax = v8411;

    // 0x14282bd7d: mov r8, r15
    r8 = v8224;

    // 0x14282bd80: xor r8, rdi
    r8 = v8458;

    // 0x14282bd87: mov rcx, r8
    rcx = v8469;

    // 0x14282bd8e: mov r10, r8
    r10 = v8469;

    // 0x14282bdc9: mov r8, r15
    r8 = v8224;

    // 0x14282bdcc: xor r8, rdi
    r8 = v8541;

    // 0x14282bdd3: mov rcx, r8
    rcx = v8552;

    // 0x14282bdda: mov r10, r8
    r10 = v8552;

    // 0x14282be17: mov rdi, r15
    rdi = v8224;

    // 0x14282be1a: xor rdi, rax
    rdi = v8639;

    // 0x14282be21: mov rcx, rdi
    rcx = v8650;

    // 0x14282be28: mov rsi, rdi
    rsi = v8650;

    // 0x14282be3c: mov r10, r15
    r10 = v8224;

    // 0x14282be3f: xor r10, r8
    r10 = v8679;

    // 0x14282be46: mov rcx, r10
    rcx = v8690;

    // 0x14282be4d: mov r14, r10
    r14 = v8690;

    // 0x14282be7f: mov r8, r15
    r8 = v8224;

    // 0x14282be82: xor r8, rdi
    r8 = v8757;

    // 0x14282be89: mov rcx, r8
    rcx = v8768;

    // 0x14282be90: mov r10, r8
    r10 = v8768;

    // 0x14282bebc: add rdi, r13
    rdi = v8316;

    // 0x14282bec9: sub r12, rdi
    r12 = v8852;

    // 0x14282bed0: or rcx, rax
    rcx = v8750;

    // 0x14282bee0: mov r10, r15
    r10 = v8224;

    // 0x14282bee3: xor r10, r8
    r10 = v8875;

    // 0x14282beea: mov rcx, r10
    rcx = v8886;

    // 0x14282bef1: mov r14, r10
    r14 = v8886;

    // 0x14282bf19: mov r11, rcx
    r11 = v8957;

    // 0x14282bf26: mov r10, r15
    r10 = v8224;

    // 0x14282bf29: xor r10, r8
    r10 = v8961;

    // 0x14282bf30: mov rcx, r10
    rcx = v8972;

    // 0x14282bf37: mov rax, r10
    rax = v8972;

    // 0x14282bf62: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5996;

    // 0x14282bf66: add rdi, rcx
    rdi = v9049;

    // 0x14282bf69: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5935;

    // 0x14282bf70: add rsi, rcx
    rsi = t70;

    // 0x14282bf81: sub rcx, r15
    rcx = v9049;

    // 0x14282bf88: sub rsi, r15
    rsi = v9061;

    // 0x14282bf8b: add r8, rcx
    r8 = t71;

    // 0x14282bf8e: mov r15, qword ptr [rbp - 0x28]
    r15 = v7789;

    // 0x14282bf9d: sub rsi, r8
    rsi = v9110;

    // 0x14282bfa7: add rsi, rax
    rsi = t72;

    // 0x14282bfb1: sub rax, r13
    rax = v9032;

    // 0x14282bfb4: sub rax, qword ptr [rbp - 0x18]
    rax = v9181;

    // 0x14282bfb8: sub rax, qword ptr [rbp - 0x10]
    rax = v9189;

    // 0x14282bfbc: sub rax, r12
    rax = v9197;

    // 0x14282bfcc: add rdi, r12
    rdi = v9051;

    // 0x14282bfde: add rdi, r12
    rdi = t73;

    // 0x14282bfe1: add rdi, rdx
    rdi = v9237;

    // 0x14282bff2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5689;

    // 0x14282c010: mov r8, qword ptr [rbp - 8]
    r8 = v6009;

    // 0x14282c014: mov r10, r8
    r10 = v9287;

    // 0x14282c017: imul r10, rdi
    r10 = t74;

    // 0x14282c01b: xor rdx, qword ptr [rbp - 0x98]
    rdx = t75;

    // 0x14282c022: add rdx, r10
    rdx = t76;

    // 0x14282c025: mov r9, qword ptr [rbp - 0x58]
    r9 = v7727;

    // 0x14282c037: imul rsi, r8
    rsi = t77;

    // 0x14282c03b: sub rsi, rdx
    rsi = v9318;

    // 0x14282c042: add rsi, rdx
    rsi = v9312;

    // 0x14282c04f: imul r14, r8
    r14 = t78;

    // 0x14282c056: imul rdi, r8
    rdi = t79;

    // 0x14282c05a: add r14, rsi
    r14 = v9344;

    // 0x14282c05d: sub rdi, rsi
    rdi = v9355;

    // 0x14282c060: sub r10, rsi
    r10 = v9291;

    // 0x14282c070: add r10, rdx
    r10 = t80;

    // 0x14282c073: mov rax, r15
    rax = v9126;

    // 0x14282c076: mov rcx, r9
    rcx = v9310;

    // 0x14282c079: or rax, r9
    rax = v9310;

    // 0x14282c084: mov rbx, r9
    rbx = v9310;

    // 0x14282c087: mov r11, r9
    r11 = v9310;

    // 0x14282c08a: mov rdx, r9
    rdx = v9310;

    // 0x14282c09b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8824;

    // 0x14282c09f: mov r13, rsi
    r13 = v9445;

    // 0x14282c0a2: mov r9, qword ptr [rbp - 0x40]
    r9 = v8230;

    // 0x14282c0a6: or r13, r9
    r13 = v9449;

    // 0x14282c0be: lea rdx, [rcx + r12]
    rdx = v9235;

    // 0x14282c0d4: sub rcx, rdx
    rcx = v9441;

    // 0x14282c0e1: add rdx, rcx
    rdx = v9508;

    // 0x14282c0e4: mov r12, qword ptr [rbp - 0x48]
    r12 = v8198;

    // 0x14282c0f3: sub rcx, rdx
    rcx = v9500;

    // 0x14282c0fa: add rax, rcx
    rax = v9458;

    // 0x14282c108: mov rcx, r9
    rcx = v9449;

    // 0x14282c10b: or rcx, r12
    rcx = v9518;

    // 0x14282c112: sub r10, rcx
    r10 = v9392;

    // 0x14282c11f: add r9, r10
    r9 = t81;

    // 0x14282c122: add r14, rcx
    r14 = v9359;

    // 0x14282c125: sub rdi, rcx
    rdi = v9367;

    // 0x14282c12c: add r14, r9
    r14 = v9608;

    // 0x14282c12f: sub rdi, r9
    rdi = v9616;

    // 0x14282c132: mov r9, qword ptr [rbp - 0x38]
    r9 = v9003;

    // 0x14282c13a: add rdi, r14
    rdi = v9628;

    // 0x14282c13d: mov r14, qword ptr [rbp - 0x50]
    r14 = v5174;

    // 0x14282c141: mov rax, qword ptr [rbp - 0x18]
    rax = v9245;

    // 0x14282c156: mov rax, qword ptr [rbp - 0x20]
    rax = v5689;

    // 0x14282c169: or rcx, qword ptr [rbp - 0x130]
    rcx = v5813;

    // 0x14282c170: or rcx, r9
    rcx = v9717;

    // 0x14282c173: mov rsi, r13
    rsi = v9451;

    // 0x14282c17d: or rcx, r13
    rcx = v9724;

    // 0x14282c18e: imul rax, rcx
    rax = v9762;

    // 0x14282c19f: imul rcx, qword ptr [rbp - 0x120]
    rcx = v6022;

    // 0x14282c1ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v6035;

    // 0x14282c1af: mov rax, qword ptr [rbp - 0x110]
    rax = v6604;

    // 0x14282c1b6: sub r13, rax
    r13 = v9793;

    // 0x14282c1b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9310;

    // 0x14282c1bd: or rcx, r12
    rcx = v9518;

    // 0x14282c1c0: mov r8, r15
    r8 = v9126;

    // 0x14282c1c3: or rcx, r15
    rcx = v9126;

    // 0x14282c1c6: or rcx, r9
    rcx = v9644;

    // 0x14282c1c9: or rcx, rsi
    rcx = v9731;

    // 0x14282c1d4: add r13, rax
    r13 = v9795;

    // 0x14282c1e9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6048;

    // 0x14282c1f0: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6924;

    // 0x14282c1f7: sub rdi, r9
    rdi = v9877;

    // 0x14282c1fa: mov rax, rdi
    rax = v9881;

    // 0x14282c202: sub rcx, r9
    rcx = v9873;

    // 0x14282c205: sub rcx, rax
    rcx = v9895;

    // 0x14282c208: sub rdi, rax
    rdi = v9881;

    // 0x14282c20b: add rax, r9
    rax = v9879;

    // 0x14282c212: mov rdx, r12
    rdx = v9518;

    // 0x14282c215: add rax, rcx
    rax = v9927;

    // 0x14282c218: sub rdi, rcx
    rdi = v9911;

    // 0x14282c21b: mov r10, rdi
    r10 = v9941;

    // 0x14282c22c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6087;

    // 0x14282c23e: mov r15, r11
    r15 = v9959;

    // 0x14282c25e: add r9, r11
    r9 = v9995;

    // 0x14282c277: sub r11, r9
    r11 = v9967;

    // 0x14282c27a: add r13, r11
    r13 = v10015;

    // 0x14282c281: add rsi, r11
    rsi = v10035;

    // 0x14282c284: add r12, r13
    r12 = v10027;

    // 0x14282c28b: mov r8, rdx
    r8 = v9931;

    // 0x14282c28e: sub rsi, r12
    rsi = v10039;

    // 0x14282c291: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9451;

    // 0x14282c2a0: mov rsi, rcx
    rsi = v10069;

    // 0x14282c2a3: or rsi, qword ptr [rbp - 0x38]
    rsi = v9003;

    // 0x14282c2ab: add r10, rax
    r10 = v9933;

    // 0x14282c2ae: mov r11, r14
    r11 = v9658;

    // 0x14282c2bf: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6061;

    // 0x14282c2c6: imul rax, rdx
    rax = t82;

    // 0x14282c2ca: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6436;

    // 0x14282c2d1: sub rdx, rcx
    rdx = v10122;

    // 0x14282c2d4: mov rdi, rdx
    rdi = v10130;

    // 0x14282c2d7: mov r14, qword ptr [rbp - 8]
    r14 = v9404;

    // 0x14282c2df: sub rax, rcx
    rax = v10124;

    // 0x14282c2e6: sub rax, rdi
    rax = v10146;

    // 0x14282c2e9: sub rdx, rdi
    rdx = v10130;

    // 0x14282c2ec: mov rcx, r8
    rcx = v10059;

    // 0x14282c2f3: add r10, rax
    r10 = v10174;

    // 0x14282c2f6: sub rdx, rax
    rdx = v10164;

    // 0x14282c2fd: add rdx, r10
    rdx = v10178;

    // 0x14282c307: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5687;

    // 0x14282c320: add rdx, qword ptr [rbp - 0x100]
    rdx = v6424;

    // 0x14282c343: add rax, rbx
    rax = v10239;

    // 0x14282c34b: add rbx, qword ptr [rbp - 0x108]
    rbx = v5772;

    // 0x14282c352: add rdx, rax
    rdx = v10229;

    // 0x14282c359: sub rbx, rax
    rbx = v10261;

    // 0x14282c366: mov r10, qword ptr [rbp - 0x140]
    r10 = v6100;

    // 0x14282c36d: imul rdx, r10
    rdx = t83;

    // 0x14282c371: mov r8, qword ptr [rbp - 0x80]
    r8 = v6753;

    // 0x14282c375: sub r10, r8
    r10 = v10298;

    // 0x14282c378: mov r11, r10
    r11 = v10306;

    // 0x14282c37f: sub rdx, r8
    rdx = v10300;

    // 0x14282c382: sub rdx, r11
    rdx = v10320;

    // 0x14282c389: sub r10, r11
    r10 = v10306;

    // 0x14282c38c: sub r10, rdx
    r10 = v10340;

    // 0x14282c393: mov rax, qword ptr [rbp - 0x70]
    rax = v6165;

    // 0x14282c397: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6370;

    // 0x14282c39e: sub rax, rcx
    rax = v10360;

    // 0x14282c3b7: sub rdi, rcx
    rdi = v10389;

    // 0x14282c3ba: sub rdi, r14
    rdi = v10393;

    // 0x14282c3bd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8198;

    // 0x14282c3c5: sub rax, r14
    rax = v10364;

    // 0x14282c3c8: sub rax, rdi
    rax = v10415;

    // 0x14282c3d3: or rsi, rcx
    rsi = v10409;

    // 0x14282c3da: add rbx, qword ptr [rbp - 0x28]
    rbx = v10269;

    // 0x14282c3de: mov rax, qword ptr [rbp - 0x50]
    rax = v5174;

    // 0x14282c3f3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9744;

    // 0x14282c3f7: imul rsi, rbx
    rsi = v10478;

    // 0x14282c408: imul r8, qword ptr [rbp - 0x148]
    r8 = v6074;

    // 0x14282c425: add r15, qword ptr [rbp - 0x30]
    r15 = v9978;

    // 0x14282c429: add r15, r9
    r15 = v10517;

    // 0x14282c42c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8224;

    // 0x14282c433: mov rsi, r9
    rsi = v10533;

    // 0x14282c440: xor rsi, rax
    rsi = v10537;

    // 0x14282c447: mov rcx, rsi
    rcx = v10546;

    // 0x14282c44e: mov r14, rsi
    r14 = v10546;

    // 0x14282c45b: mov rax, r9
    rax = v10533;

    // 0x14282c468: xor rax, r8
    rax = v10584;

    // 0x14282c46f: mov rcx, rax
    rcx = v10593;

    // 0x14282c476: mov rsi, rax
    rsi = v10593;

    // 0x14282c4a5: add r15, r12
    r15 = v10525;

    // 0x14282c4a8: sub r13, r12
    r13 = v10027;

    // 0x14282c4ae: mov rax, qword ptr [rbp - 0x68]
    rax = v10071;

    // 0x14282c4b2: add r15, rax
    r15 = v10655;

    // 0x14282c4b5: sub r13, rax
    r13 = v10671;

    // 0x14282c4c5: mov r14, qword ptr [rbp - 0x38]
    r14 = v9003;

    // 0x14282c4cd: add rax, r15
    rax = v10681;

    // 0x14282c4d0: mov r12, qword ptr [rbp - 0x50]
    r12 = v5174;

    // 0x14282c4dc: mov rax, qword ptr [rbp - 0x80]
    rax = v6753;

    // 0x14282c4e0: add rax, r11
    rax = v10316;

    // 0x14282c4e3: add rax, rdx
    rax = v10336;

    // 0x14282c4e6: add r10, rax
    r10 = v10744;

    // 0x14282c4fb: imul rax, rbx
    rax = v10771;

    // 0x14282c50c: imul rcx, qword ptr [rbp - 0x168]
    rcx = v6113;

    // 0x14282c52a: add rax, qword ptr [rbp - 0x170]
    rax = v6126;

    // 0x14282c543: add rax, rcx
    rax = v10822;

    // 0x14282c54e: mov rax, qword ptr [rbp - 0x98]
    rax = v6139;

    // 0x14282c555: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6306;

    // 0x14282c55c: sub rax, rcx
    rax = v10845;

    // 0x14282c55f: mov r8, qword ptr [rbp - 0x10]
    r8 = v9830;

    // 0x14282c567: add rax, rcx
    rax = v10847;

    // 0x14282c572: mov rax, qword ptr [rbp - 0x178]
    rax = v6152;

    // 0x14282c579: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6242;

    // 0x14282c580: sub rax, rcx
    rax = v10882;

    // 0x14282c587: add rax, rcx
    rax = v10884;

    // 0x14282c592: mov rax, qword ptr [rbp - 0x90]
    rax = v6370;

    // 0x14282c599: mov rcx, qword ptr [rbp - 8]
    rcx = v10372;

    // 0x14282c59d: add rax, rcx
    rax = v10919;

    // 0x14282c5a0: add rax, rdi
    rax = v10411;

    // 0x14282c5a3: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10431;

    // 0x14282c5a7: add rcx, rax
    rcx = v10929;

    // 0x14282c5b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9128;

    // 0x14282c5bd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9091;

    // 0x14282c5c1: sub rdx, rcx
    rdx = v10962;

    // 0x14282c5ce: add rcx, rdx
    rcx = t84;

    // 0x14282c5d6: add rax, rcx
    rax = v10982;

    // 0x14282c5d9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9143;

    // 0x14282c5e0: sub rdx, rcx
    rdx = v10994;

    // 0x14282c5e3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9162;

    // 0x14282c5ea: sub rsi, rcx
    rsi = v11004;

    // 0x14282c5f7: add rdx, rcx
    rdx = t85;

    // 0x14282c5fa: add rdx, 0xa1ff4
    rdx = t86;

    // 0x14282c601: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8824;

    // 0x14282c609: add rax, rdx
    rax = v11034;

    // 0x14282c60c: sub rsi, rdx
    rsi = v11006;

    // 0x14282c619: add rdx, rsi
    rdx = t87;

    // 0x14282c620: add rdx, rax
    rdx = v11038;

    // 0x14282c641: mov rax, qword ptr [rbp - 0xe8]
    rax = v9061;

    // 0x14282c648: add rax, rcx
    rax = t88;

    // 0x14282c64b: add rax, qword ptr [rbp - 0xf8]
    rax = v11110;

    // 0x14282c65a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9535;

    // 0x14282c65e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9562;

    // 0x14282c665: sub rcx, rsi
    rcx = v11137;

    // 0x14282c672: add rax, rcx
    rax = v11149;

    // 0x14282c679: sub rcx, rax
    rcx = v11141;

    // 0x14282c67c: mov rdx, rcx
    rdx = v11163;

    // 0x14282c689: add rcx, rdx
    rcx = v11173;

    // 0x14282c690: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9460;

    // 0x14282c697: add rdx, qword ptr [rbp - 0x88]
    rdx = v5935;

    // 0x14282c69e: add rdx, qword ptr [rbp - 0xc0]
    rdx = v11189;

    // 0x14282c6a5: add rdx, qword ptr [rbp - 0xb8]
    rdx = v11197;

    // 0x14282c6ac: add rdx, rsi
    rdx = v11205;

    // 0x14282c6af: add rdx, rax
    rdx = v11213;

    // 0x14282c6b2: add rdx, rcx
    rdx = v11221;

    // 0x14282c6c2: add rax, qword ptr [rbp - 0x18]
    rax = t89;

    // 0x14282c6cd: pop rbp
    rbp = v5660;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11089;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11118;

    // 0x14038d65a: mov rsp, r12
    rsp = v10721;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t90;
    zmm0 = t91;
    zmm0 = t92;
    zmm0 = t93;
    zmm0 = t94;

    // 0x14038d691: mov r12, rsp
    r12 = v12070;

    // 0x1412249d7: mov rax, qword ptr [r12]
    rax = v9660;

    // 0x1412249e5: add rcx, rax
    rcx = t95;

    // 0x1412249f6: add rdx, rax
    rdx = t96;

    // 0x141224a01: add rcx, qword ptr [r12 + 0xc0]
    rcx = t97;

    // 0x141224a13: add rax, rcx
    rax = t98;

    // 0x14015ddc2: mov rbp, rsp
    rbp = v12162;

    // 0x14015ddcc: mov r9, r12
    r9 = v12079;

    // 0x14015ddcf: mov rax, qword ptr [r12]
    rax = v12102;

    // 0x14015ddda: mov rax, qword ptr [r12 + 8]
    rax = v9650;

    // 0x14015dde6: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v12123;

    // 0x14015de0e: seta dil
    rdi = t99;

    // 0x14015de24: xor rax, r11
    rax = t100;

    // 0x14015de2e: mov rdx, rsi
    rdx = v12247;

    // 0x14015de31: mov r10, rsi
    r10 = v12247;

    // 0x14015de37: add rdx, rax
    rdx = t101;

    // 0x14015de44: add rsi, rdx
    rsi = t102;

    // 0x14015de47: imul rsi, rdi
    rsi = t103;

    // 0x14015de55: xor r12, r11
    r12 = t104;

    // 0x14015de65: seta r13b
    r13 = t105;

    // 0x14015de7c: seta bl
    rbx = t106;

    // 0x14015deac: mov rdx, qword ptr [r9 + 0x100]
    rdx = v10787;

    // 0x14015deba: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14015ded3: setb bl
    rbx = t107;

    // 0x14015ded9: mov r15, r10
    r15 = v12262;

    // 0x14015dee0: sub rcx, r12
    rcx = t108;

    // 0x14015deed: add r8, rcx
    r8 = t109;

    // 0x14015def0: or bl, r13b
    rbx = t110;

    // 0x14015def3: movzx ecx, bl
    rcx = t111;

    // 0x14015def6: imul r8, rcx
    r8 = t112;

    // 0x14015df04: xor rcx, r11
    rcx = t113;

    // 0x14015df07: sub rcx, r12
    rcx = t114;

    // 0x14015df0a: sub rcx, r8
    rcx = t115;

    // 0x14015df17: add r10, rcx
    r10 = t116;

    // 0x14015df1a: add r12, r15
    r12 = t117;

    // 0x14015df1d: add r12, r8
    r12 = t118;

    // 0x14015df24: imul r10, rdi
    r10 = t119;

    // 0x14015df28: add r12, r10
    r12 = t120;

    // 0x14015df39: xor rcx, r11
    rcx = t121;

    // 0x14015df3c: mov r15, r11
    r15 = v12212;

    // 0x14015df47: mov r10, rsi
    r10 = v12572;

    // 0x14015df4a: or r10, r8
    r10 = v12574;

    // 0x14015df50: add r10, rsi
    r10 = v12585;

    // 0x14015df5a: add rsi, r8
    rsi = v12574;

    // 0x14015df7f: or rsi, r11
    rsi = v12659;

    // 0x14015df86: add rcx, r14
    rcx = t122;

    // 0x14015df89: sub rsi, rcx
    rsi = t123;

    // 0x14015df96: add r8, rsi
    r8 = t124;

    // 0x14015dfa3: add rsi, rcx
    rsi = t125;

    // 0x14015dfa6: imul r8, rdi
    r8 = t126;

    // 0x14015dfaa: add rsi, r8
    rsi = t127;

    // 0x14015dfbb: mov r11, rdx
    r11 = v12403;

    // 0x14015dfbe: xor r11, r8
    r11 = t128;

    // 0x14015dfc1: imul r11, r8
    r11 = t129;

    // 0x14015dfc5: mov rcx, r11
    rcx = v12754;

    // 0x14015dfc8: shr rcx, 0x3c
    rcx = t130;

    // 0x14015dfcc: mov r10, r11
    r10 = v12754;

    // 0x14015dfcf: shr r10, 0x20
    r10 = t131;

    // 0x14015dfd3: shr r10, cl
    r10 = t132;

    // 0x14015dfe0: mov r14, rdx
    r14 = v12403;

    // 0x14015dfe3: xor r14, rbx
    r14 = t133;

    // 0x14015dfe6: imul r14, rbx
    r14 = t134;

    // 0x14015dfea: mov rcx, r14
    rcx = v12794;

    // 0x14015dfed: shr rcx, 0x3c
    rcx = t135;

    // 0x14015dff1: mov rsi, r14
    rsi = v12794;

    // 0x14015dff4: shr rsi, 0x20
    rsi = t136;

    // 0x14015dff8: shr rsi, cl
    rsi = t137;

    // 0x14015dffb: xor r10, r11
    r10 = t138;

    // 0x14015dffe: imul r10, r8
    r10 = t139;

    // 0x14015e002: xor rsi, r14
    rsi = t140;

    // 0x14015e005: imul rsi, rbx
    rsi = t141;

    // 0x14015e009: xor r10, rsi
    r10 = t142;

    // 0x14015e016: add r8, r10
    r8 = t143;

    // 0x14015e023: mov r11, rdx
    r11 = v12403;

    // 0x14015e026: xor r11, r10
    r11 = t144;

    // 0x14015e029: imul r11, r10
    r11 = t145;

    // 0x14015e02d: mov rcx, r11
    rcx = v12873;

    // 0x14015e030: shr rcx, 0x3c
    rcx = t146;

    // 0x14015e034: mov rbx, r11
    rbx = v12873;

    // 0x14015e037: shr rbx, 0x20
    rbx = t147;

    // 0x14015e03b: shr rbx, cl
    rbx = t148;

    // 0x14015e03e: xor rbx, r11
    rbx = t149;

    // 0x14015e041: imul rbx, r10
    rbx = t150;

    // 0x14015e045: xor rbx, rsi
    rbx = t151;

    // 0x14015e052: xor r10, rbx
    r10 = t152;

    // 0x14015e05f: mov rbx, rdx
    rbx = v12403;

    // 0x14015e062: xor rbx, r11
    rbx = t153;

    // 0x14015e065: imul rbx, r11
    rbx = t154;

    // 0x14015e069: mov rcx, rbx
    rcx = v12940;

    // 0x14015e06c: shr rcx, 0x3c
    rcx = t155;

    // 0x14015e070: mov r14, rbx
    r14 = v12940;

    // 0x14015e073: shr r14, 0x20
    r14 = t156;

    // 0x14015e077: shr r14, cl
    r14 = t157;

    // 0x14015e07a: xor r14, rbx
    r14 = t158;

    // 0x14015e07d: imul r14, r11
    r14 = t159;

    // 0x14015e081: xor r14, rsi
    r14 = t160;

    // 0x14015e08e: xor rcx, r14
    rcx = t161;

    // 0x14015e093: or rcx, r10
    rcx = t162;

    // 0x14015e096: sete bl
    rbx = t163;

    // 0x14015e0a3: xor rdx, r10
    rdx = t164;

    // 0x14015e0a6: imul rdx, r10
    rdx = t165;

    // 0x14015e0aa: mov rcx, rdx
    rcx = v13021;

    // 0x14015e0ad: shr rcx, 0x3c
    rcx = t166;

    // 0x14015e0b1: mov r11, rdx
    r11 = v13021;

    // 0x14015e0b4: shr r11, 0x20
    r11 = t167;

    // 0x14015e0b8: shr r11, cl
    r11 = t168;

    // 0x14015e0bb: xor r11, rdx
    r11 = t169;

    // 0x14015e0be: imul r11, r10
    r11 = t170;

    // 0x14015e0c2: xor r11, rsi
    r11 = t171;

    // 0x14015e0d4: sete dl
    rdx = t172;

    // 0x14015e0d7: and edx, ebx
    rdx = t173;

    // 0x14015e0d9: imul rdx, r8
    rdx = t174;

    // 0x14015e0e7: mov r10, rax
    r10 = v12315;

    // 0x14015e0ea: xor r10, r8
    r10 = v13099;

    // 0x14015e0f1: mov rcx, r10
    rcx = v13110;

    // 0x14015e0f8: mov rsi, r10
    rsi = v13110;

    // 0x14015e10c: mov rbx, rax
    rbx = v12315;

    // 0x14015e10f: xor rbx, r11
    rbx = v13139;

    // 0x14015e116: mov rcx, rbx
    rcx = v13150;

    // 0x14015e11d: mov r14, rbx
    r14 = v13150;

    // 0x14015e14f: mov r11, rax
    r11 = v12315;

    // 0x14015e152: xor r11, r8
    r11 = v13217;

    // 0x14015e159: mov rcx, r11
    rcx = v13228;

    // 0x14015e160: mov rbx, r11
    rbx = v13228;

    // 0x14015e181: mov r14, r15
    r14 = v12570;

    // 0x14015e188: mov edi, r14d
    rdi = t175;

    // 0x14015e18b: mov r9d, dword ptr [rbp - 0x10]
    r9 = t176;

    // 0x14015e18f: and edi, r9d
    rdi = t177;

    // 0x14015e1a0: sub r8, rdx
    r8 = t178;

    // 0x14015e1a3: imul r8, rdi
    r8 = t179;

    // 0x14015e1b7: mov r11, rax
    r11 = v12315;

    // 0x14015e1ba: xor r11, r10
    r11 = v13345;

    // 0x14015e1c1: mov rcx, r11
    rcx = v13356;

    // 0x14015e1c8: mov r15, r11
    r15 = v13356;

    // 0x14015e1d9: and r9b, bl
    r9 = t180;

    // 0x14015e1fb: mov r11, rdi
    r11 = v13426;

    // 0x14015e20c: xor rax, rdi
    rax = v13446;

    // 0x14015e213: mov rcx, rax
    rcx = v13455;

    // 0x14015e21a: mov r10, rax
    r10 = v13455;

    // 0x14015e22e: add r8, rdx
    r8 = t181;

    // 0x14015e231: sub r10, r8
    r10 = t182;

    // 0x14015e23e: add rbx, r10
    rbx = t183;

    // 0x14015e245: add rbx, r8
    rbx = v13502;

    // 0x14015e252: mov r10, qword ptr [rbp - 0x58]
    r10 = v12377;

    // 0x14015e256: mov rsi, r10
    rsi = v13542;

    // 0x14015e260: mov rcx, rsi
    rcx = v13553;

    // 0x14015e267: mov rax, rsi
    rax = v13553;

    // 0x14015e27b: mov r8, r10
    r8 = v13542;

    // 0x14015e27e: mov r9, r10
    r9 = v13542;

    // 0x14015e288: mov rcx, r8
    rcx = v13595;

    // 0x14015e28f: mov r10, r8
    r10 = v13595;

    // 0x14015e2c1: mov rdi, r9
    rdi = v13586;

    // 0x14015e2cb: mov rcx, rdi
    rcx = v13673;

    // 0x14015e2d2: mov r8, rdi
    r8 = v13673;

    // 0x14015e2f3: mov esi, r14d
    rsi = t184;

    // 0x14015e2f6: and sil, r13b
    rsi = t185;

    // 0x14015e303: sub rdi, rbx
    rdi = t186;

    // 0x14015e306: movzx r14d, sil
    r14 = t187;

    // 0x14015e30a: imul rdi, r14
    rdi = t188;

    // 0x14015e30e: mov r15, rdi
    r15 = v13753;

    // 0x14015e321: mov rdi, r9
    rdi = v13586;

    // 0x14015e32b: mov rcx, rdi
    rcx = v13779;

    // 0x14015e332: mov r10, rdi
    r10 = v13779;

    // 0x14015e374: mov rsi, r9
    rsi = v13586;

    // 0x14015e37e: mov rcx, rsi
    rcx = v13878;

    // 0x14015e385: mov rdi, rsi
    rdi = v13878;

    // 0x14015e38c: shr rdi, cl
    rdi = v13893;

    // 0x14015e39d: mov rax, rdi
    rax = v13918;

    // 0x14015e3a0: sub rax, rbx
    rax = t189;

    // 0x14015e3a7: sub rax, r15
    rax = t190;

    // 0x14015e3aa: mov r10, r15
    r10 = v13757;

    // 0x14015e3bb: add r15, rax
    r15 = t191;

    // 0x14015e3c8: mov rdx, r9
    rdx = v13586;

    // 0x14015e3cb: mov rdi, r9
    rdi = v13586;

    // 0x14015e3d5: mov rcx, rdi
    rcx = v14001;

    // 0x14015e3dc: mov rsi, rdi
    rsi = v14001;

    // 0x14015e3f0: mov rax, rdx
    rax = v13990;

    // 0x14015e3f3: mov r13, rdx
    r13 = v13990;

    // 0x14015e3fd: mov rcx, rax
    rcx = v14043;

    // 0x14015e404: mov rdx, rax
    rdx = v14043;

    // 0x14015e436: mov rdi, r13
    rdi = v14034;

    // 0x14015e440: mov rcx, rdi
    rcx = v14121;

    // 0x14015e447: mov r9, rdi
    r9 = v14121;

    // 0x14015e46c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12570;

    // 0x14015e470: mov r9d, esi
    r9 = t192;

    // 0x14015e473: mov r8, qword ptr [rbp - 0x48]
    r8 = v12245;

    // 0x14015e477: and r9b, r8b
    r9 = t193;

    // 0x14015e47a: lea rsi, [r10 + r15]
    rsi = v13965;

    // 0x14015e47e: add rsi, rbx
    rsi = t194;

    // 0x14015e48b: sub rdi, rsi
    rdi = t195;

    // 0x14015e48e: movzx r9d, r9b
    r9 = t196;

    // 0x14015e496: imul rdi, r9
    rdi = t197;

    // 0x14015e49d: sete bl
    rbx = t198;

    // 0x14015e4aa: mov rax, r13
    rax = v14034;

    // 0x14015e4ad: mov r10, r13
    r10 = v14034;

    // 0x14015e4b7: mov rcx, rax
    rcx = v14256;

    // 0x14015e4be: mov r11, rax
    r11 = v14256;

    // 0x14015e4d2: mov r13, qword ptr [rbp - 0x70]
    r13 = v12542;

    // 0x14015e4d6: mov r12, qword ptr [rbp - 0x68]
    r12 = v12724;

    // 0x14015e4de: and bl, r8b
    rbx = t198;

    // 0x14015e50f: mov r9, r10
    r9 = v14247;

    // 0x14015e519: mov rcx, r9
    rcx = v14366;

    // 0x14015e520: mov r11, r9
    r11 = v14366;

    // 0x14015e534: mov rax, r11
    rax = v14406;

    // 0x14015e537: sub rax, qword ptr [rbp - 0x20]
    rax = t199;

    // 0x14015e53b: sub rax, qword ptr [rbp - 0x28]
    rax = t200;

    // 0x14015e53f: sub rax, r15
    rax = v14423;

    // 0x14015e542: sub rax, rdi
    rax = t201;

    // 0x14015e54f: add rdx, rax
    rdx = t202;

    // 0x14015e552: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12186;

    // 0x14015e559: add rsi, rbx
    rsi = t203;

    // 0x14015e55c: add rsi, rdi
    rsi = t204;

    // 0x14015e569: add rcx, rsi
    rcx = t205;

    // 0x14015e570: add rcx, rdx
    rcx = v14477;

    // 0x14015e573: mov r9, qword ptr [rbp - 0x18]
    r9 = v12570;

    // 0x14015e577: mov edx, r9d
    rdx = t206;

    // 0x14015e57a: not dl
    rdx = t207;

    // 0x14015e57c: or dl, byte ptr [rbp - 1]
    rdx = t208;

    // 0x14015e57f: mov r8, qword ptr [rbp - 0x30]
    r8 = v13849;

    // 0x14015e583: mov rax, r8
    rax = v14511;

    // 0x14015e586: or rax, r14
    rax = v13751;

    // 0x14015e589: movzx edx, dl
    rdx = t209;

    // 0x14015e58c: and edx, eax
    rdx = t210;

    // 0x14015e58e: and edx, 1
    rdx = t211;

    // 0x14015e591: or edx, r13d
    rdx = t211;

    // 0x14015e59e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12199;

    // 0x14015e5a5: imul rsi, rdi
    rsi = t212;

    // 0x14015e5a9: imul rsi, rdx
    rsi = t213;

    // 0x14015e5ad: add rsi, rdi
    rsi = t214;

    // 0x14015e5b0: mov r12, qword ptr [rbp - 0x50]
    r12 = v12184;

    // 0x14015e5c7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12262;

    // 0x14015e5cf: imul rsi, rdx
    rsi = t215;

    // 0x14015e5d3: add rsi, rdi
    rsi = t216;

    // 0x14015e5de: mov rdx, r9
    rdx = v14497;

    // 0x14015e5e1: xor dl, 0x45
    rdx = t217;

    // 0x14015e5e4: add dl, 0xaf
    rdx = t218;

    // 0x14015e5e7: mov rsi, rdx
    rsi = v14633;

    // 0x14015e5ea: mov rdx, r10
    rdx = v14247;

    // 0x14015e5f4: movzx esi, sil
    rsi = t219;

    // 0x14015e5f8: or rsi, rdx
    rsi = v14654;

    // 0x14015e605: imul rsi, rdx
    rsi = t220;

    // 0x14015e609: sub rsi, r10
    rsi = t221;

    // 0x14015e610: imul rdi, r10
    rdi = v14677;

    // 0x14015e614: imul rsi, r14
    rsi = t222;

    // 0x14015e618: sub rdi, rsi
    rdi = t223;

    // 0x14015e61f: add rdi, rsi
    rdi = v14683;

    // 0x14015e622: add rdi, r10
    rdi = t224;

    // 0x14015e625: mov r9, qword ptr [rbp - 0x78]
    r9 = v12666;

    // 0x14015e629: mov rsi, r9
    rsi = v14715;

    // 0x14015e630: sub rsi, rdi
    rsi = t225;

    // 0x14015e633: mov r15, qword ptr [rbp - 0x40]
    r15 = v14217;

    // 0x14015e637: imul rsi, r15
    rsi = t226;

    // 0x14015e63b: sub r9, rdi
    r9 = t225;

    // 0x14015e63e: add rdi, rsi
    rdi = t227;

    // 0x14015e641: sub r9, rsi
    r9 = t228;

    // 0x14015e648: add r9, rdi
    r9 = v14745;

    // 0x14015e653: mov r9, qword ptr [rbp - 0x10]
    r9 = v13426;

    // 0x14015e657: or r9, qword ptr [rbp - 0x60]
    r9 = v13304;

    // 0x14015e65b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12405;

    // 0x14015e662: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v12390;

    // 0x14015e669: sub rsi, rdx
    rsi = v14795;

    // 0x14015e66c: or r14, r15
    r14 = t229;

    // 0x14015e66f: or r14, r13
    r14 = v14805;

    // 0x14015e672: or r14, r9
    r14 = t230;

    // 0x14015e675: or r14, r8
    r14 = v14819;

    // 0x14015e678: imul r14, rsi
    r14 = t231;

    // 0x14015e67c: add r14, rdx
    r14 = v14833;

    // 0x14015e699: sub r11, rdx
    r11 = v14406;

    // 0x14015e6a9: add rdx, rbx
    rdx = v14457;

    // 0x14015e6b6: add rdi, rdx
    rdi = t232;

    // 0x14015e6bd: add rdi, rsi
    rdi = v14898;

    // 0x14015e6d2: imul rdx, r9
    rdx = t233;

    // 0x14015e6e7: imul r8, r9
    r8 = t234;

    // 0x14015e6f5: lea rdi, [r8 + rsi]
    rdi = t235;

    // 0x14015e6f9: imul rdi, rax
    rdi = t236;

    // 0x14015e6fd: sub r8, rdi
    r8 = t237;

    // 0x14015e70a: add rax, r8
    rax = t238;

    // 0x14015e70d: imul rax, r15
    rax = t239;

    // 0x14015e711: sub r8, rax
    r8 = t240;

    // 0x14015e714: add r8, rsi
    r8 = t241;

    // 0x14015e71b: add rdx, qword ptr [rbp - 0x98]
    rdx = t242;

    // 0x14015e722: add rdx, rdi
    rdx = t243;

    // 0x14015e725: add rdx, rax
    rdx = t244;

    // 0x14015e728: add rdx, r8
    rdx = v15015;

    // 0x14015e735: add rax, rdx
    rax = t245;

    // 0x14015e738: add rax, rcx
    rax = t246;

    // 0x14015e742: pop rbp
    rbp = v11263;

    // 0x1404066f3: mov rsp, r12
    rsp = v14569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14561;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9778;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10496;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14765;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14837;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140406703: ret
    rsp = 0x7fff001ff0f0;

    // 0x14041a542: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14041a547;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041a551: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dc32e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dc32f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141dc330a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14015ddc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14015ddd3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14015dddf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t331;
    *(uint8_t*)0x7fff001feda6 = t332;
    *(uint8_t*)0x7fff001feda5 = t333;
    *(uint8_t*)0x7fff001feda4 = t334;
    *(uint8_t*)0x7fff001feda3 = t335;
    *(uint8_t*)0x7fff001feda2 = t336;
    *(uint8_t*)0x7fff001feda1 = t337;
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x14015ddf8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe461d0ac9ad295fb;

    // 0x14015de0b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe461d0ac9ad295fc;

    // 0x14015de62: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1529db9cf5c10276;

    // 0x14015de79: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x588337bf348931ae;

    // 0x14015de7f: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14015de8c: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x588337bf348931ad;

    // 0x14015de8f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14015de9a: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2985;

    // 0x14015dea8: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x14015deb3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t338;
    *(uint8_t*)0x7fff001fed8e = t339;
    *(uint8_t*)0x7fff001fed8d = t340;
    *(uint8_t*)0x7fff001fed8c = t341;
    *(uint8_t*)0x7fff001fed8b = t342;
    *(uint8_t*)0x7fff001fed8a = t343;
    *(uint8_t*)0x7fff001fed89 = t344;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x14015dec8: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x14015dedc: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2883;

    // 0x14015df20: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2866;

    // 0x14015df2b: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3161;

    // 0x14015df60: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015df67: cmp rsi, r10
    *(bytes<0>*)<sym> = v3228;

    // 0x14015df82: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3285;

    // 0x14015dfad: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3343;

    // 0x14015e0d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x14015e0d7: and edx, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x14015e184: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3189;

    // 0x14015e192: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3920;

    // 0x14015e1e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x48376180ef80e82b;

    // 0x14015e1fe: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4042;

    // 0x14015e353: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76596d7b22d71999;

    // 0x14015e366: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4462;

    // 0x14015e399: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4531;

    // 0x14015e3a3: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v4148;

    // 0x14015e3ad: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v4370;

    // 0x14015e492: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4827;

    // 0x14015e4da: mov qword ptr [rcx + r13], r12
    *(uint64_t*)0x7fff001fed80 = v4899;

    // 0x14015e4f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaf158426a9c015cf;

    // 0x14015e5b4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t361;
    *(uint8_t*)0x7fff001fee46 = t362;
    *(uint8_t*)0x7fff001fee45 = t363;
    *(uint8_t*)0x7fff001fee44 = t364;
    *(uint8_t*)0x7fff001fee43 = t365;
    *(uint8_t*)0x7fff001fee42 = t366;
    *(uint8_t*)0x7fff001fee41 = t367;
    *(uint64_t*)0x7fff001fee40 = v5099;

    // 0x14015e5b8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
    *(uint64_t*)0x7fff001fee48 = v5166;

    // 0x14015e5d6: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v5210;

    // 0x14015e64b: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v5368;

    // 0x14015e67f: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v5440;

    // 0x14015e6c0: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5513;

    // 0x14282b3f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v5660;

    // 0x14282b439: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf8138a027f559952;

    // 0x14282b450: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x79;
    *(uint8_t*)0x7fff001fece6 = 0x32;
    *(uint8_t*)0x7fff001fece5 = 0xec;
    *(uint8_t*)0x7fff001fece4 = 0x74;
    *(uint8_t*)0x7fff001fece3 = 0x39;
    *(uint8_t*)0x7fff001fece2 = 0x32;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v5687;

    // 0x14282b48e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed2bb408fac4d777;

    // 0x14282b494: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5813;

    // 0x14282b4a8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xed2bb408fac4d778;

    // 0x14282b506: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v5935;

    // 0x14282b538: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t389;
    *(uint8_t*)0x7fff001fedd6 = t390;
    *(uint8_t*)0x7fff001fedd5 = t391;
    *(uint8_t*)0x7fff001fedd4 = t392;
    *(uint8_t*)0x7fff001fedd3 = t393;
    *(uint8_t*)0x7fff001fedd2 = t394;
    *(uint8_t*)0x7fff001fedd1 = t395;
    *(uint64_t*)0x7fff001fedd0 = v5996;

    // 0x14282b541: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t396;
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2d = t398;
    *(uint8_t*)0x7fff001fee2c = t399;
    *(uint8_t*)0x7fff001fee2b = t400;
    *(uint8_t*)0x7fff001fee2a = t401;
    *(uint8_t*)0x7fff001fee29 = t402;
    *(uint64_t*)0x7fff001fee28 = v6009;

    // 0x14282b54a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t403;
    *(uint8_t*)0x7fff001fed16 = t404;
    *(uint8_t*)0x7fff001fed15 = t405;
    *(uint8_t*)0x7fff001fed14 = t406;
    *(uint8_t*)0x7fff001fed13 = t407;
    *(uint8_t*)0x7fff001fed12 = t408;
    *(uint8_t*)0x7fff001fed11 = t409;
    *(uint64_t*)0x7fff001fed10 = v6022;

    // 0x14282b556: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6035;

    // 0x14282b55f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v6048;

    // 0x14282b56e: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t417;
    *(uint8_t*)0x7fff001fecfe = t418;
    *(uint8_t*)0x7fff001fecfd = t419;
    *(uint8_t*)0x7fff001fecfc = t420;
    *(uint8_t*)0x7fff001fecfb = t421;
    *(uint8_t*)0x7fff001fecfa = t422;
    *(uint8_t*)0x7fff001fecf9 = t423;
    *(uint64_t*)0x7fff001fecf8 = v6061;

    // 0x14282b57d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t424;
    *(uint8_t*)0x7fff001fecee = t425;
    *(uint8_t*)0x7fff001feced = t426;
    *(uint8_t*)0x7fff001fecec = t427;
    *(uint8_t*)0x7fff001feceb = t428;
    *(uint8_t*)0x7fff001fecea = t429;
    *(uint8_t*)0x7fff001fece9 = t430;
    *(uint64_t*)0x7fff001fece8 = v6074;

    // 0x14282b58c: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6087;

    // 0x14282b598: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t431;
    *(uint8_t*)0x7fff001fecf6 = t432;
    *(uint8_t*)0x7fff001fecf5 = t433;
    *(uint8_t*)0x7fff001fecf4 = t434;
    *(uint8_t*)0x7fff001fecf3 = t435;
    *(uint8_t*)0x7fff001fecf2 = t436;
    *(uint8_t*)0x7fff001fecf1 = t437;
    *(uint64_t*)0x7fff001fecf0 = v6100;

    // 0x14282b5a7: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t438;
    *(uint8_t*)0x7fff001fecce = t439;
    *(uint8_t*)0x7fff001feccd = t440;
    *(uint8_t*)0x7fff001feccc = t441;
    *(uint8_t*)0x7fff001feccb = t442;
    *(uint8_t*)0x7fff001fecca = t443;
    *(uint8_t*)0x7fff001fecc9 = t444;
    *(uint64_t*)0x7fff001fecc8 = v6113;

    // 0x14282b5b6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6126;

    // 0x14282b5c5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v6139;

    // 0x14282b5d4: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t452;
    *(uint8_t*)0x7fff001fecbe = t453;
    *(uint8_t*)0x7fff001fecbd = t454;
    *(uint8_t*)0x7fff001fecbc = t455;
    *(uint8_t*)0x7fff001fecbb = t456;
    *(uint8_t*)0x7fff001fecba = t457;
    *(uint8_t*)0x7fff001fecb9 = t458;
    *(uint64_t*)0x7fff001fecb8 = v6152;

    // 0x14282b5e3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v6165;

    // 0x14282b5f1: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001ff0a0 = v5988;

    // 0x14282b62d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6242;

    // 0x14282b66c: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6306;

    // 0x14282b6ab: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6370;

    // 0x14282b6ed: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6436;

    // 0x14282b74e: cmp r13, r9
    *(bytes<0>*)<sym> = 0xdcea19e472dc71a8;

    // 0x14282b778: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6604;

    // 0x14282b7f1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6753;

    // 0x14282b82c: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x79;
    *(uint8_t*)0x7fff001fed2e = 0x32;
    *(uint8_t*)0x7fff001fed2d = 0x6c;
    *(uint8_t*)0x7fff001fed2c = 0x75;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5772;

    // 0x14282b84c: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v6424;

    // 0x14282b9a4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6924;

    // 0x14282ba1f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa65c8ee918fa462d;

    // 0x14282bb16: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5689;

    // 0x14282bb1d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v7727;

    // 0x14282bb2b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7491;

    // 0x14282bb50: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7789;

    // 0x14282bc55: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v5174;

    // 0x14282bca1: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8198;

    // 0x14282bcc8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8230;

    // 0x14282bd07: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8211;

    // 0x14282bdff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8608;

    // 0x14282beb4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8824;

    // 0x14282bf13: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14282bf47: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9003;

    // 0x14282bf73: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t466;
    *(uint8_t*)0x7fff001fed4e = t467;
    *(uint8_t*)0x7fff001fed4d = t468;
    *(uint8_t*)0x7fff001fed4c = t469;
    *(uint8_t*)0x7fff001fed4b = t470;
    *(uint8_t*)0x7fff001fed4a = t471;
    *(uint8_t*)0x7fff001fed49 = t472;
    *(uint64_t*)0x7fff001fed48 = v9061;

    // 0x14282bf7a: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8224;

    // 0x14282bf84: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t473;
    *(uint8_t*)0x7fff001fedd6 = t474;
    *(uint8_t*)0x7fff001fedd5 = t475;
    *(uint8_t*)0x7fff001fedd4 = t476;
    *(uint8_t*)0x7fff001fedd3 = t477;
    *(uint8_t*)0x7fff001fedd2 = t478;
    *(uint8_t*)0x7fff001fedd1 = t479;
    *(uint64_t*)0x7fff001fedd0 = v9091;

    // 0x14282bf96: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9128;

    // 0x14282bfa0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v9143;

    // 0x14282bfaa: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t487;
    *(uint8_t*)0x7fff001fed66 = t488;
    *(uint8_t*)0x7fff001fed65 = t489;
    *(uint8_t*)0x7fff001fed64 = t490;
    *(uint8_t*)0x7fff001fed63 = t491;
    *(uint8_t*)0x7fff001fed62 = t492;
    *(uint8_t*)0x7fff001fed61 = t493;
    *(uint64_t*)0x7fff001fed60 = v9162;

    // 0x14282bfe4: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t498;
    *(uint8_t*)0x7fff001fee1a = t499;
    *(uint8_t*)0x7fff001fee19 = t500;
    *(uint64_t*)0x7fff001fee18 = v9245;

    // 0x14282c07c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9404;

    // 0x14282c080: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9310;

    // 0x14282c0b7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9460;

    // 0x14282c0cd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9485;

    // 0x14282c0ec: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9520;

    // 0x14282c0f6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9535;

    // 0x14282c101: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9562;

    // 0x14282c145: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v9660;

    // 0x14282c148: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v9650;

    // 0x14282c15d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe1;
    *(uint8_t*)0x7fff001fedf6 = 0xe4;
    *(uint8_t*)0x7fff001fedf5 = 0xed;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0x6e;
    *(uint8_t*)0x7fff001fedf2 = 0x9e;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v9688;

    // 0x14282c176: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9451;

    // 0x14282c180: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9744;

    // 0x14282c1a7: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v9778;

    // 0x14282c1cc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9830;

    // 0x14282c1d7: mov qword ptr [r14 + 0x48], r13
    *(uint64_t*)0x7fff001fee88 = v9852;

    // 0x14282c24c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9978;

    // 0x14282c29c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10071;

    // 0x14282c2b1: mov qword ptr [r14 + 0x50], r10
    *(uint64_t*)0x7fff001fee90 = v10099;

    // 0x14282c300: mov qword ptr [r11 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v10198;

    // 0x14282c355: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v10269;

    // 0x14282c3a5: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10372;

    // 0x14282c3cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10431;

    // 0x14282c3e2: mov qword ptr [rax + 0xa8], rbx
    *(uint64_t*)0x7fff001feee8 = v10457;

    // 0x14282c410: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v10496;

    // 0x14282c4d4: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v10713;

    // 0x14282c4e9: mov qword ptr [r12 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v10752;

    // 0x14282c514: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t529;
    *(uint8_t*)0x7fff001fef46 = t530;
    *(uint8_t*)0x7fff001fef45 = t531;
    *(uint8_t*)0x7fff001fef44 = t532;
    *(uint8_t*)0x7fff001fef43 = t533;
    *(uint8_t*)0x7fff001fef42 = t534;
    *(uint8_t*)0x7fff001fef41 = t535;
    *(uint64_t*)0x7fff001fef40 = v10787;

    // 0x14282c546: mov qword ptr [r12 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v10826;

    // 0x14282c56a: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v10863;

    // 0x14282c58a: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v10898;

    // 0x14282c5aa: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v10939;

    // 0x14282c623: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11068;

    // 0x14282c639: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11089;

    // 0x14282c652: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t536;
    *(uint8_t*)0x7fff001fefee = t537;
    *(uint8_t*)0x7fff001fefed = t538;
    *(uint8_t*)0x7fff001fefec = t539;
    *(uint8_t*)0x7fff001fefeb = t540;
    *(uint8_t*)0x7fff001fefea = t541;
    *(uint8_t*)0x7fff001fefe9 = t542;
    *(uint64_t*)0x7fff001fefe8 = v11118;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11267;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t543;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2644;
    *(uint8_t*)0x7fff001ff0a6 = v2645;
    *(uint8_t*)0x7fff001ff0a5 = v2646;
    *(uint8_t*)0x7fff001ff0a4 = v2647;
    *(uint8_t*)0x7fff001ff0a3 = v2648;
    *(uint8_t*)0x7fff001ff0a2 = v2649;
    *(uint8_t*)0x7fff001ff0a1 = v2650;
    *(uint8_t*)0x7fff001ff09f = v2625;
    *(uint8_t*)0x7fff001ff09e = v2626;
    *(uint8_t*)0x7fff001ff09d = v2627;
    *(uint8_t*)0x7fff001ff09c = v2628;
    *(uint8_t*)0x7fff001ff09b = v2629;
    *(uint8_t*)0x7fff001ff09a = v2630;
    *(uint8_t*)0x7fff001ff099 = v2631;
    *(uint128_t*)0x7fff001ff098 = v11353;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v10835;
    *(uint8_t*)0x7fff001ff036 = v10836;
    *(uint8_t*)0x7fff001ff035 = v10837;
    *(uint8_t*)0x7fff001ff034 = v10838;
    *(uint8_t*)0x7fff001ff033 = v10839;
    *(uint8_t*)0x7fff001ff032 = v10840;
    *(uint8_t*)0x7fff001ff031 = v10841;
    *(uint8_t*)0x7fff001ff030 = v10842;
    *(uint8_t*)0x7fff001ff02f = v10792;
    *(uint8_t*)0x7fff001ff02e = v10793;
    *(uint8_t*)0x7fff001ff02d = v10794;
    *(uint8_t*)0x7fff001ff02c = v10795;
    *(uint8_t*)0x7fff001ff02b = v10796;
    *(uint8_t*)0x7fff001ff02a = v10797;
    *(uint8_t*)0x7fff001ff029 = v10798;
    *(uint128_t*)0x7fff001ff028 = v11564;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x1;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t545;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v10501;
    *(uint8_t*)0x7fff001ff016 = v10502;
    *(uint8_t*)0x7fff001ff015 = v10503;
    *(uint8_t*)0x7fff001ff014 = v10504;
    *(uint8_t*)0x7fff001ff013 = v10505;
    *(uint8_t*)0x7fff001ff012 = v10506;
    *(uint8_t*)0x7fff001ff011 = v10507;
    *(uint8_t*)0x7fff001ff010 = v10508;
    *(uint8_t*)0x7fff001ff00f = v2431;
    *(uint8_t*)0x7fff001ff00e = v2432;
    *(uint8_t*)0x7fff001ff00d = v2433;
    *(uint8_t*)0x7fff001ff00c = v2434;
    *(uint8_t*)0x7fff001ff00b = v2435;
    *(uint8_t*)0x7fff001ff00a = v2436;
    *(uint8_t*)0x7fff001ff009 = v2437;
    *(uint128_t*)0x7fff001ff008 = v11625;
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
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint128_t*)0x7fff001fefe8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefb8 = 0x2;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t546;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2143;
    *(uint8_t*)0x7fff001fef66 = v2144;
    *(uint8_t*)0x7fff001fef65 = v2145;
    *(uint8_t*)0x7fff001fef64 = v2146;
    *(uint8_t*)0x7fff001fef63 = v2147;
    *(uint8_t*)0x7fff001fef62 = v2148;
    *(uint8_t*)0x7fff001fef61 = v2149;
    *(uint8_t*)0x7fff001fef5f = v9783;
    *(uint8_t*)0x7fff001fef5e = v9784;
    *(uint8_t*)0x7fff001fef5d = v9785;
    *(uint8_t*)0x7fff001fef5c = v9786;
    *(uint8_t*)0x7fff001fef5b = v9787;
    *(uint8_t*)0x7fff001fef5a = v9788;
    *(uint8_t*)0x7fff001fef59 = v9789;
    *(uint128_t*)0x7fff001fef58 = v11956;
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
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t547;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v9674;
    *(uint8_t*)0x7fff001fef36 = v9675;
    *(uint8_t*)0x7fff001fef35 = v9676;
    *(uint8_t*)0x7fff001fef34 = v9677;
    *(uint8_t*)0x7fff001fef33 = v9678;
    *(uint8_t*)0x7fff001fef32 = v9679;
    *(uint8_t*)0x7fff001fef31 = v9680;
    *(uint8_t*)0x7fff001fef2f = v9663;
    *(uint8_t*)0x7fff001fef2e = v9664;
    *(uint8_t*)0x7fff001fef2d = v9665;
    *(uint8_t*)0x7fff001fef2c = v9666;
    *(uint8_t*)0x7fff001fef2b = v9667;
    *(uint8_t*)0x7fff001fef2a = v9668;
    *(uint8_t*)0x7fff001fef29 = v9669;
    *(uint128_t*)0x7fff001fef28 = v12047;

    // 0x1412249e8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef2f = t548;
    *(uint8_t*)0x7fff001fef2e = t549;
    *(uint8_t*)0x7fff001fef2d = t550;
    *(uint8_t*)0x7fff001fef2c = t551;
    *(uint8_t*)0x7fff001fef2b = t552;
    *(uint8_t*)0x7fff001fef2a = t553;
    *(uint8_t*)0x7fff001fef29 = t554;
    *(uint64_t*)0x7fff001fef28 = v12102;

    // 0x1412249f9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = t555;
    *(uint8_t*)0x7fff001ff0ce = t556;
    *(uint8_t*)0x7fff001ff0cd = t557;
    *(uint8_t*)0x7fff001ff0cc = t558;
    *(uint8_t*)0x7fff001ff0cb = t559;
    *(uint8_t*)0x7fff001ff0ca = t560;
    *(uint8_t*)0x7fff001ff0c9 = t561;
    *(uint64_t*)0x7fff001ff0c8 = v12123;

    // 0x14015ddc1: push rbp
    *(uint8_t*)0x7fff001fef17 = t562;
    *(uint8_t*)0x7fff001fef16 = t563;
    *(uint8_t*)0x7fff001fef15 = t564;
    *(uint8_t*)0x7fff001fef14 = t565;
    *(uint8_t*)0x7fff001fef13 = t566;
    *(uint8_t*)0x7fff001fef12 = t567;
    *(uint8_t*)0x7fff001fef11 = t568;
    *(uint64_t*)0x7fff001fef10 = v11263;

    // 0x14015ddd3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fee8f = t569;
    *(uint8_t*)0x7fff001fee8e = t570;
    *(uint8_t*)0x7fff001fee8d = t571;
    *(uint8_t*)0x7fff001fee8c = t572;
    *(uint8_t*)0x7fff001fee8b = t573;
    *(uint8_t*)0x7fff001fee8a = t574;
    *(uint8_t*)0x7fff001fee89 = t575;
    *(uint64_t*)0x7fff001fee88 = v12186;

    // 0x14015dddf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee87 = t576;
    *(uint8_t*)0x7fff001fee86 = t577;
    *(uint8_t*)0x7fff001fee85 = t578;
    *(uint8_t*)0x7fff001fee84 = t579;
    *(uint8_t*)0x7fff001fee83 = t580;
    *(uint8_t*)0x7fff001fee82 = t581;
    *(uint8_t*)0x7fff001fee81 = t582;
    *(uint64_t*)0x7fff001fee80 = v12199;

    // 0x14015ddf8: cmp r11, rax
    *(bytes<0>*)<sym> = t583;

    // 0x14015ddfb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = t584;
    *(uint8_t*)0x7fff001fef0f = t584;

    // 0x14015de0b: cmp r11, rax
    *(bytes<0>*)<sym> = t585;

    // 0x14015de62: cmp r11, rax
    *(bytes<0>*)<sym> = t586;

    // 0x14015de79: cmp r11, rdx
    *(bytes<0>*)<sym> = t587;

    // 0x14015de7f: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fef00 = t588;

    // 0x14015de8c: cmp r11, rdx
    *(bytes<0>*)<sym> = t589;

    // 0x14015de8f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xef;
    *(uint64_t*)0x7fff001feec0 = v12184;

    // 0x14015de9a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x3d;
    *(uint64_t*)0x7fff001fee78 = v12364;

    // 0x14015dea8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12377;

    // 0x14015deb3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fee6f = t590;
    *(uint8_t*)0x7fff001fee6e = t591;
    *(uint8_t*)0x7fff001fee6d = t592;
    *(uint8_t*)0x7fff001fee6c = t593;
    *(uint8_t*)0x7fff001fee6b = t594;
    *(uint8_t*)0x7fff001fee6a = t595;
    *(uint8_t*)0x7fff001fee69 = t596;
    *(uint64_t*)0x7fff001fee68 = v12390;

    // 0x14015dec8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12405;

    // 0x14015dedc: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v12262;

    // 0x14015def3: movzx ecx, bl
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x14015df20: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12245;

    // 0x14015df2b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001feea7 = t599;
    *(uint8_t*)0x7fff001feea6 = t600;
    *(uint8_t*)0x7fff001feea5 = t601;
    *(uint8_t*)0x7fff001feea4 = t602;
    *(uint8_t*)0x7fff001feea3 = t603;
    *(uint8_t*)0x7fff001feea2 = t604;
    *(uint8_t*)0x7fff001feea1 = t605;
    *(uint64_t*)0x7fff001feea0 = v12542;

    // 0x14015df60: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015df67: cmp rsi, r10
    *(bytes<0>*)<sym> = v12609;

    // 0x14015df82: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v12666;

    // 0x14015dfad: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = t606;
    *(uint8_t*)0x7fff001feeae = t607;
    *(uint8_t*)0x7fff001feead = t608;
    *(uint8_t*)0x7fff001feeac = t609;
    *(uint8_t*)0x7fff001feeab = t610;
    *(uint8_t*)0x7fff001feeaa = t611;
    *(uint8_t*)0x7fff001feea9 = t612;
    *(uint64_t*)0x7fff001feea8 = v12724;

    // 0x14015e0d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x14015e0d7: and edx, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x14015e184: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001feeff = t615;
    *(uint8_t*)0x7fff001feefe = t616;
    *(uint8_t*)0x7fff001feefd = t617;
    *(uint8_t*)0x7fff001feefc = t618;
    *(uint8_t*)0x7fff001feefb = t619;
    *(uint8_t*)0x7fff001feefa = t620;
    *(uint8_t*)0x7fff001feef9 = t621;
    *(uint64_t*)0x7fff001feef8 = v12570;

    // 0x14015e188: mov edi, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x14015e18b: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t588;

    // 0x14015e18f: and edi, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x14015e192: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001feeb7 = t624;
    *(uint8_t*)0x7fff001feeb6 = t625;
    *(uint8_t*)0x7fff001feeb5 = t626;
    *(uint8_t*)0x7fff001feeb4 = t627;
    *(uint8_t*)0x7fff001feeb3 = t628;
    *(uint8_t*)0x7fff001feeb2 = t629;
    *(uint8_t*)0x7fff001feeb1 = t630;
    *(uint64_t*)0x7fff001feeb0 = v13304;

    // 0x14015e1e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcaf12f0ef4ecb619;

    // 0x14015e1fe: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v13426;

    // 0x14015e2f3: mov esi, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x14015e306: movzx r14d, sil
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x14015e353: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9a2577a769bd9720;

    // 0x14015e366: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v13849;

    // 0x14015e399: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001feedf = 0x35;
    *(uint8_t*)0x7fff001feede = 0xf1;
    *(uint8_t*)0x7fff001feedd = 0x58;
    *(uint8_t*)0x7fff001feedc = 0xde;
    *(uint8_t*)0x7fff001feedb = 0xca;
    *(uint8_t*)0x7fff001feeda = 0xa1;
    *(uint8_t*)0x7fff001feed9 = 0x4f;
    *(uint64_t*)0x7fff001feed8 = v13918;

    // 0x14015e3a3: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001feef7 = t633;
    *(uint8_t*)0x7fff001feef6 = t634;
    *(uint8_t*)0x7fff001feef5 = t635;
    *(uint8_t*)0x7fff001feef4 = t636;
    *(uint8_t*)0x7fff001feef3 = t637;
    *(uint8_t*)0x7fff001feef2 = t638;
    *(uint8_t*)0x7fff001feef1 = t639;
    *(uint64_t*)0x7fff001feef0 = v13532;

    // 0x14015e3ad: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001feeef = t640;
    *(uint8_t*)0x7fff001feeee = t641;
    *(uint8_t*)0x7fff001feeed = t642;
    *(uint8_t*)0x7fff001feeec = t643;
    *(uint8_t*)0x7fff001feeeb = t644;
    *(uint8_t*)0x7fff001feeea = t645;
    *(uint8_t*)0x7fff001feee9 = t646;
    *(uint64_t*)0x7fff001feee8 = v13757;

    // 0x14015e470: mov r9d, esi
    *(bytes<0>*)<sym> = t647;

    // 0x14015e48e: movzx r9d, r9b
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x14015e492: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001feed7 = t650;
    *(uint8_t*)0x7fff001feed6 = t651;
    *(uint8_t*)0x7fff001feed5 = t652;
    *(uint8_t*)0x7fff001feed4 = t653;
    *(uint8_t*)0x7fff001feed3 = t654;
    *(uint8_t*)0x7fff001feed2 = t655;
    *(uint8_t*)0x7fff001feed1 = t656;
    *(uint64_t*)0x7fff001feed0 = v14217;

    // 0x14015e4da: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fee67 = t657;
    *(uint8_t*)0x7fff001fee66 = t658;
    *(uint8_t*)0x7fff001fee65 = t659;
    *(uint8_t*)0x7fff001fee64 = t660;
    *(uint8_t*)0x7fff001fee63 = t661;
    *(uint8_t*)0x7fff001fee62 = t662;
    *(uint8_t*)0x7fff001fee61 = t663;
    *(uint64_t*)0x7fff001fee60 = v14289;

    // 0x14015e4f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7822d63466948272;

    // 0x14015e577: mov edx, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x14015e589: movzx edx, dl
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x14015e58c: and edx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x14015e58e: and edx, 1
    *(bytes<0>*)<sym> = t668;

    // 0x14015e5b4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef2f = t669;
    *(uint8_t*)0x7fff001fef2e = t670;
    *(uint8_t*)0x7fff001fef2d = t671;
    *(uint8_t*)0x7fff001fef2c = t672;
    *(uint8_t*)0x7fff001fef2b = t673;
    *(uint8_t*)0x7fff001fef2a = t674;
    *(uint8_t*)0x7fff001fef29 = t675;
    *(uint64_t*)0x7fff001fef28 = v14489;

    // 0x14015e5b8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fef37 = t676;
    *(uint8_t*)0x7fff001fef36 = t677;
    *(uint8_t*)0x7fff001fef35 = t678;
    *(uint8_t*)0x7fff001fef34 = t679;
    *(uint8_t*)0x7fff001fef33 = t680;
    *(uint8_t*)0x7fff001fef32 = t681;
    *(uint8_t*)0x7fff001fef31 = t682;
    *(uint64_t*)0x7fff001fef30 = v14561;

    // 0x14015e5d6: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001fefd7 = t683;
    *(uint8_t*)0x7fff001fefd6 = t684;
    *(uint8_t*)0x7fff001fefd5 = t685;
    *(uint8_t*)0x7fff001fefd4 = t686;
    *(uint8_t*)0x7fff001fefd3 = t687;
    *(uint8_t*)0x7fff001fefd2 = t688;
    *(uint8_t*)0x7fff001fefd1 = t689;
    *(uint64_t*)0x7fff001fefd0 = v14605;

    // 0x14015e5f4: movzx esi, sil
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x14015e64b: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001ff01f = t692;
    *(uint8_t*)0x7fff001ff01e = t693;
    *(uint8_t*)0x7fff001ff01d = t694;
    *(uint8_t*)0x7fff001ff01c = t695;
    *(uint8_t*)0x7fff001ff01b = t696;
    *(uint8_t*)0x7fff001ff01a = t697;
    *(uint8_t*)0x7fff001ff019 = t698;
    *(uint64_t*)0x7fff001ff018 = v14765;

    // 0x14015e67f: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001ff02f = t699;
    *(uint8_t*)0x7fff001ff02e = t700;
    *(uint8_t*)0x7fff001ff02d = t701;
    *(uint8_t*)0x7fff001ff02c = t702;
    *(uint8_t*)0x7fff001ff02b = t703;
    *(uint8_t*)0x7fff001ff02a = t704;
    *(uint8_t*)0x7fff001ff029 = t705;
    *(uint64_t*)0x7fff001ff028 = v14837;

    // 0x14015e6c0: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff0c7 = t706;
    *(uint8_t*)0x7fff001ff0c6 = t707;
    *(uint8_t*)0x7fff001ff0c5 = t708;
    *(uint8_t*)0x7fff001ff0c4 = t709;
    *(uint8_t*)0x7fff001ff0c3 = t710;
    *(uint8_t*)0x7fff001ff0c2 = t711;
    *(uint8_t*)0x7fff001ff0c1 = t712;
    *(uint64_t*)0x7fff001ff0c0 = v14910;

    // 0x1404066f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x40;
    *(uint8_t*)0x7fff001fef21 = 0x66;
    *(uint64_t*)0x7fff001fef20 = 0x1404066fb;
```
