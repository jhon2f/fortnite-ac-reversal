# Devirtualized pseudocode — chain driver_140437c53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437c53` |
| seed | `0xc89b38259feec1e7` |
| insns_emulated | `4000` |
| expected_insns | `1684` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25764` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1625 |
| raw mem_writes | 5970 |
| stmts after lifting | 3241 |
| constant-only writes before fold | 1790 |
| constant-only writes after fold  | 1790 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1211 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25766
```

## CSE common sub-expressions

```
    t1 = (v3321 * v3031)
    t2 = (v3353 >> 0x26)
    t3 = zext<?>(v3362)
    t4 = (v3382 & v3371)
    t5 = (0xffffffffffffffff + v3349)
    t6 = concat(0x0, (((~(v3400) & ~(v3404)) == 1) ? 0x1 : 0x0))
    t7 = (v3406 & v3371)
    t8 = zext<?>(v3425)
    t9 = zext<?>(v3428)
   t10 = (v3446 + v3031)
   t11 = (v3448 + v3439)
   t12 = zext<?>(v3464)
   t13 = zext<?>(v3472)
   t14 = zext<?>(v3480)
   t15 = (v3456 >> 0x3f)
   t16 = zext<?>(v3502)
   t17 = concat(0x0, extract<7:0>(v3480))
   t18 = concat(0x0, (extract<7:0>(v3480) & extract<7:0>(v3495)))
   t19 = concat(0x0, ((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))
   t20 = (v3426 << 0x26)
   t21 = (v3533 | v3384)
   t22 = (v3549 ^ v3547)
   t23 = (v3551 * v3547)
   t24 = (v3562 >> 0x3c)
   t25 = (v3571 >> 0x20)
   t26 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t27 = (v3589 ^ v3587)
   t28 = (v3591 * v3587)
   t29 = (v3602 >> 0x3c)
   t30 = (v3611 >> 0x20)
   t31 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t32 = (v3580 ^ v3558)
   t33 = (v3627 * v3547)
   t34 = (v3620 ^ v3598)
   t35 = (v3638 * v3587)
   t36 = (v3645 ^ v3634)
   t37 = (v3656 ^ v3649)
   t38 = (v3667 ^ v3665)
   t39 = (v3669 * v3665)
   t40 = (v3680 >> 0x3c)
   t41 = (v3689 >> 0x20)
   t42 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t43 = (v3698 ^ v3676)
   t44 = (v3705 * v3665)
   t45 = (v3712 ^ v3634)
   t46 = (v3723 ^ v3716)
   t47 = (v3725 | v3658)
   t48 = (v3540 ^ v3739)
   t49 = (v3741 * v3739)
   t50 = (v3752 >> 0x3c)
   t51 = (v3761 >> 0x20)
   t52 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t53 = (v3770 ^ v3748)
   t54 = (v3777 * v3739)
   t55 = (v3784 ^ v3634)
   t56 = (v3795 ^ v3788)
   t57 = (v3797 | v3732)
   t58 = concat(0x0, ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480))))
   t59 = concat(extract<63:8>(v3804), ((v3809 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v3804), (((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))))
   t61 = concat(0x0, (((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))))
   t62 = concat(0x0, ((((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))) & extract<7:0>(v3495)))
   t63 = concat(0x0, (((((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))) & extract<7:0>(v3495)) ^ (((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480))))))
   t64 = zext<?>(v3874)
   t65 = (v3302 * v3875)
   t66 = (v3858 + v3877)
   t67 = concat(extract<63:8>(v3875), v3873)
   t68 = zext<?>(v4809)
   t69 = (v5358 ^ v5354)
   t70 = (v5360 * v5354)
   t71 = (v5371 >> 0x3c)
   t72 = (v5380 >> 0x20)
   t73 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
   t74 = (v5398 ^ v5396)
   t75 = (v5400 * v5396)
   t76 = (v5411 >> 0x3c)
   t77 = (v5420 >> 0x20)
   t78 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t79 = (v5389 ^ v5367)
   t80 = (v5436 * v5354)
   t81 = (v5429 ^ v5407)
   t82 = (v5447 * v5396)
   t83 = (v5443 ^ v5454)
   t84 = (v5465 ^ v5458)
   t85 = (v5476 ^ v5474)
   t86 = (v5478 * v5474)
   t87 = (v5489 >> 0x3c)
   t88 = (v5498 >> 0x20)
   t89 = (v5500 >> (zext<64>(extract<7:0>(v5491)) & 0x3f))
   t90 = (v5507 ^ v5485)
   t91 = (v5514 * v5474)
   t92 = (v5521 ^ v5454)
   t93 = (v5532 ^ v5525)
   t94 = (v5543 ^ v5541)
   t95 = (v5545 * v5541)
   t96 = (v5556 >> 0x3c)
   t97 = (v5565 >> 0x20)
   t98 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t99 = (v5534 | v5467)
  t100 = (v5574 ^ v5552)
  t101 = (v5588 * v5541)
  t102 = (v5595 ^ v5454)
  t103 = (v5606 ^ v5599)
  t104 = (v5608 | v5581)
  t105 = concat(0x0, ((v5648 == 1) ? 0x1 : 0x0))
  t106 = (v5663 - v5356)
  t107 = (v5675 ^ v5673)
  t108 = (v5677 * v5673)
  t109 = (v5688 >> 0x3c)
  t110 = (v5697 >> 0x20)
  t111 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t112 = (v5780 + v5356)
  t113 = (v5706 ^ v5684)
  t114 = (v5794 * v5673)
  t115 = (v5801 ^ v5454)
  t116 = (v5856 + v5848)
  t117 = (v5959 * v5961)
  t118 = (v5967 + v5963)
  t119 = (v5983 * v5961)
  t120 = (v5997 + v5989)
  t121 = (v6264 * v6260)
  t122 = (v6260 + v6266)
  t123 = (v6270 + 0x1)
  t124 = (v6291 * v6289)
  t125 = (v6289 + v6297)
  t126 = (v6305 + 0x1)
  t127 = (v8717 ^ v8713)
  t128 = (v8719 * v8713)
  t129 = (v8730 >> 0x3c)
  t130 = (v8739 >> 0x20)
  t131 = (v8741 >> (zext<64>(extract<7:0>(v8732)) & 0x3f))
  t132 = (v8748 ^ v8726)
  t133 = (v8764 ^ v8762)
  t134 = (v8766 * v8762)
  t135 = (v8777 >> 0x3c)
  t136 = (v8786 >> 0x20)
  t137 = (v8788 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t138 = (v8755 * v8713)
  t139 = (v8795 ^ v8773)
  t140 = (v8806 * v8762)
  t141 = (v8802 ^ v8813)
  t142 = (v8826 ^ v8824)
  t143 = (v8828 * v8824)
  t144 = (v8839 >> 0x3c)
  t145 = (v8848 >> 0x20)
  t146 = (v8850 >> (zext<64>(extract<7:0>(v8841)) & 0x3f))
  t147 = (v8864 ^ v8817)
  t148 = (v8857 ^ v8835)
  t149 = (v8886 * v8824)
  t150 = (v8893 ^ v8813)
  t151 = (v8715 ^ v8904)
  t152 = (v8906 * v8904)
  t153 = (v8917 >> 0x3c)
  t154 = (v8926 >> 0x20)
  t155 = (v8928 >> (zext<64>(extract<7:0>(v8919)) & 0x3f))
  t156 = (v8942 ^ v8897)
  t157 = (v8935 ^ v8913)
  t158 = (v8964 * v8904)
  t159 = (v8971 ^ v8813)
  t160 = (v8982 ^ v8975)
  t161 = (v9055 | v8873)
  t162 = (v9057 | v8991)
  t163 = concat(0x0, ((v9076 == 0) ? 0x1 : 0x0))
  t164 = zext<?>(v9091)
  t165 = (v9114 * v9092)
  t166 = (v9110 + v9122)
  t167 = (v9134 - v9126)
  t168 = (v9586 - v9122)
  t169 = (v9594 - v9431)
  t170 = (v9610 + v9602)
  t171 = (v9628 + v9122)
  t172 = (v9636 + v9431)
  t173 = (v9652 + v9644)
  t174 = (v9687 - v9689)
  t175 = (v9717 - v9705)
  t176 = (v9732 + v9724)
  t177 = (v9691 - v9746)
  t178 = -(v9705)
  t179 = (v9798 - v9742)
  t180 = (v9705 + v9742)
  t181 = (v9856 + v9858)
  t182 = (v9754 - v9858)
  t183 = (v9882 - v9742)
  t184 = (v9890 - v9742)
  t185 = (v9914 - v9852)
  t186 = (v9922 - v9852)
  t187 = (v9946 * v9092)
  t188 = (v9860 + v9948)
  t189 = (v9930 - v9948)
  t190 = (v9938 - v9948)
  t191 = (v9952 + v9978)
  t192 = (v9968 - v9978)
  t193 = (v10021 | v8866)
  t194 = (v10032 - v10030)
  t195 = (v10023 | v8944)
  t196 = concat(0x0, ((v10069 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v9852), 0x0)
  t198 = concat(0x3d5a0dd873b82, (0xbc | ((v10069 == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v10094)
  t200 = zext<?>(v10097)
  t201 = (v10098 | v10051)
  t202 = (v10105 * v10034)
  t203 = (v10112 + v10030)
  t204 = (v10151 & v10149)
  t205 = (v10139 & v10149)
  t206 = (v10126 >> 0x24)
  t207 = zext<?>(v10185)
  t208 = zext<?>(v10201)
  t209 = zext<?>(v10225)
  t210 = (v10226 << 0x24)
  t211 = (v10257 - v10241)
  t212 = (v10287 * v10259)
  t213 = (v10294 + v10241)
  t214 = zext<?>(v10312)
  t215 = zext<?>(v10320)
  t216 = zext<?>(v10335)
  t217 = zext<?>(v10340)
  t218 = zext<?>(v10348)
  t219 = (v10338 >> 0x1b)
  t220 = zext<?>(v10381)
  t221 = zext<?>(v10384)
  t222 = zext<?>(v10392)
  t223 = zext<?>(v10395)
  t224 = concat(0x0, (((~(v10429) & ~(v10433)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v10447)
  t226 = zext<?>(v10463)
  t227 = zext<?>(v10472)
  t228 = (v10464 << 0x1b)
  t229 = (v10512 >> 0x36)
  t230 = zext<?>(v10534)
  t231 = concat(0x0, (((~(v10606) & ~(v10610)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v10653)
  t233 = zext<?>(v10662)
  t234 = concat(0x0, ((v10683 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v10687)
  t236 = zext<?>(v10695)
  t237 = zext<?>(v10703)
  t238 = zext<?>(v10714)
  t239 = zext<?>(v10731)
  t240 = (v10742 & v10487)
  t241 = (v10740 << 0x36)
  t242 = (v10744 | v10751)
  t243 = (v10765 * v10758)
  t244 = (v10758 - v10298)
  t245 = (v10767 - v10298)
  t246 = (v10298 + v10781)
  t247 = (v10785 - v10781)
  t248 = (v10957 - v10959)
  t249 = -(v10959)
  t250 = (v10959 + v11001)
  t251 = (v11007 - v11001)
  t252 = (v10961 - v11001)
  t253 = (v11015 + v11043)
  t254 = (v11031 - v11043)
  t255 = (v11023 - v11043)
  t256 = (v11071 * v10910)
  t257 = (v11047 + v11073)
  t258 = (v11063 - v11073)
  t259 = (v11093 + v11077)
  t260 = (v11120 * v10910)
  t261 = (v11134 - v11128)
  t262 = (v11152 + v11150)
  t263 = (v11162 + v11128)
  t264 = (v11178 + v11170)
  t265 = (v11279 * v10910)
  t266 = (v11269 - v11287)
  t267 = (v11299 + v11291)
  t268 = (v11291 - v11309)
  t269 = (v11321 + v11313)
  t270 = (v11359 + v11287)
  t271 = (v11367 + v11309)
  t272 = (v11391 + v11383)
  t273 = (v11393 + v9668)
  t274 = (v11577 * v11575)
  t275 = (v11583 >> 0x20)
  t276 = (v11592 >> 0x3c)
  t277 = (v11585 >> (zext<64>(extract<7:0>(v11594)) & 0x3f))
  t278 = (v11601 ^ v11579)
  t279 = (v11610 * v11575)
  t280 = (v11617 ^ v11571)
  t281 = (v11573 << 0x30)
  t282 = (v11628 | v11467)
  t283 = (v11642 * v11621)
  t284 = -(v11644)
  t285 = (v11660 * v11621)
  t286 = (v11666 ^ v11571)
  t287 = (v11668 ^ v11662)
  t288 = (v11682 * v11621)
  t289 = (v11688 - v11684)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v2805)
  t375 = extract<55:48>(v2805)
  t376 = extract<47:40>(v2805)
  t377 = extract<39:32>(v2805)
  t378 = extract<31:24>(v2805)
  t379 = extract<23:16>(v2805)
  t380 = extract<15:8>(v2805)
  t381 = extract<63:56>(v2818)
  t382 = extract<55:48>(v2818)
  t383 = extract<47:40>(v2818)
  t384 = extract<39:32>(v2818)
  t385 = extract<31:24>(v2818)
  t386 = extract<23:16>(v2818)
  t387 = extract<15:8>(v2818)
  t388 = extract<63:56>(v2979)
  t389 = extract<55:48>(v2979)
  t390 = extract<47:40>(v2979)
  t391 = extract<39:32>(v2979)
  t392 = extract<31:24>(v2979)
  t393 = extract<23:16>(v2979)
  t394 = extract<15:8>(v2979)
  t395 = extract<63:56>(v3005)
  t396 = extract<55:48>(v3005)
  t397 = extract<47:40>(v3005)
  t398 = extract<39:32>(v3005)
  t399 = extract<31:24>(v3005)
  t400 = extract<23:16>(v3005)
  t401 = extract<15:8>(v3005)
  t402 = extract<63:56>(v3033)
  t403 = extract<55:48>(v3033)
  t404 = extract<47:40>(v3033)
  t405 = extract<39:32>(v3033)
  t406 = extract<31:24>(v3033)
  t407 = extract<23:16>(v3033)
  t408 = extract<15:8>(v3033)
  t409 = extract<63:56>(v3031)
  t410 = extract<55:48>(v3031)
  t411 = extract<47:40>(v3031)
  t412 = extract<39:32>(v3031)
  t413 = extract<31:24>(v3031)
  t414 = extract<23:16>(v3031)
  t415 = extract<15:8>(v3031)
  t416 = extract<31:0>(v3355)
  t417 = -(v3384)
  t418 = (v3410 - v3384)
  t419 = extract<31:0>((v3363 + v3408))
  t420 = ((v3362 + extract<31:0>(v3408)) + zext<?>(v3419))
  t421 = (v3428 - 0x1)
  t422 = (v3464 >> 0x19)
  t423 = (v3472 & 0x1)
  t424 = extract<31:0>(v3495)
  t425 = (((((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))) & extract<7:0>(v3495)) ^ (((v3809 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3480) & extract<7:0>(v3495)) ^ extract<7:0>(v3480)))))
  t426 = zext<?>(v3873)
  t427 = extract<63:56>(v5792)
  t428 = extract<55:48>(v5792)
  t429 = extract<47:40>(v5792)
  t430 = extract<39:32>(v5792)
  t431 = extract<31:24>(v5792)
  t432 = extract<23:16>(v5792)
  t433 = extract<15:8>(v5792)
  t434 = extract<63:56>(v6156)
  t435 = extract<55:48>(v6156)
  t436 = extract<47:40>(v6156)
  t437 = extract<39:32>(v6156)
  t438 = extract<31:24>(v6156)
  t439 = extract<23:16>(v6156)
  t440 = extract<15:8>(v6156)
  t441 = extract<63:56>(v6214)
  t442 = extract<55:48>(v6214)
  t443 = extract<47:40>(v6214)
  t444 = extract<39:32>(v6214)
  t445 = extract<31:24>(v6214)
  t446 = extract<23:16>(v6214)
  t447 = extract<15:8>(v6214)
  t448 = extract<63:56>(v6352)
  t449 = extract<55:48>(v6352)
  t450 = extract<47:40>(v6352)
  t451 = extract<39:32>(v6352)
  t452 = extract<31:24>(v6352)
  t453 = extract<23:16>(v6352)
  t454 = extract<15:8>(v6352)
  t455 = extract<63:56>(v6387)
  t456 = extract<55:48>(v6387)
  t457 = extract<47:40>(v6387)
  t458 = extract<39:32>(v6387)
  t459 = extract<31:24>(v6387)
  t460 = extract<23:16>(v6387)
  t461 = extract<15:8>(v6387)
  t462 = extract<63:56>(v6841)
  t463 = extract<55:48>(v6841)
  t464 = extract<47:40>(v6841)
  t465 = extract<39:32>(v6841)
  t466 = extract<31:24>(v6841)
  t467 = extract<23:16>(v6841)
  t468 = extract<15:8>(v6841)
  t469 = extract<63:56>(v6881)
  t470 = extract<55:48>(v6881)
  t471 = extract<47:40>(v6881)
  t472 = extract<39:32>(v6881)
  t473 = extract<31:24>(v6881)
  t474 = extract<23:16>(v6881)
  t475 = extract<15:8>(v6881)
  t476 = extract<63:56>(v6894)
  t477 = extract<55:48>(v6894)
  t478 = extract<47:40>(v6894)
  t479 = extract<39:32>(v6894)
  t480 = extract<31:24>(v6894)
  t481 = extract<23:16>(v6894)
  t482 = extract<15:8>(v6894)
  t483 = extract<63:56>(v6920)
  t484 = extract<55:48>(v6920)
  t485 = extract<47:40>(v6920)
  t486 = extract<39:32>(v6920)
  t487 = extract<31:24>(v6920)
  t488 = extract<23:16>(v6920)
  t489 = extract<15:8>(v6920)
  t490 = extract<63:56>(v7020)
  t491 = extract<55:48>(v7020)
  t492 = extract<47:40>(v7020)
  t493 = extract<39:32>(v7020)
  t494 = extract<31:24>(v7020)
  t495 = extract<23:16>(v7020)
  t496 = extract<15:8>(v7020)
  t497 = extract<63:56>(v7046)
  t498 = extract<55:48>(v7046)
  t499 = extract<47:40>(v7046)
  t500 = extract<39:32>(v7046)
  t501 = extract<31:24>(v7046)
  t502 = extract<23:16>(v7046)
  t503 = extract<15:8>(v7046)
  t504 = extract<63:56>(v7059)
  t505 = extract<55:48>(v7059)
  t506 = extract<47:40>(v7059)
  t507 = extract<39:32>(v7059)
  t508 = extract<31:24>(v7059)
  t509 = extract<23:16>(v7059)
  t510 = extract<15:8>(v7059)
  t511 = extract<63:56>(v7072)
  t512 = extract<55:48>(v7072)
  t513 = extract<47:40>(v7072)
  t514 = extract<39:32>(v7072)
  t515 = extract<31:24>(v7072)
  t516 = extract<23:16>(v7072)
  t517 = extract<15:8>(v7072)
  t518 = extract<63:56>(v7085)
  t519 = extract<55:48>(v7085)
  t520 = extract<47:40>(v7085)
  t521 = extract<39:32>(v7085)
  t522 = extract<31:24>(v7085)
  t523 = extract<23:16>(v7085)
  t524 = extract<15:8>(v7085)
  t525 = extract<63:56>(v7098)
  t526 = extract<55:48>(v7098)
  t527 = extract<47:40>(v7098)
  t528 = extract<39:32>(v7098)
  t529 = extract<31:24>(v7098)
  t530 = extract<23:16>(v7098)
  t531 = extract<15:8>(v7098)
  t532 = extract<63:56>(v8866)
  t533 = extract<55:48>(v8866)
  t534 = extract<47:40>(v8866)
  t535 = extract<39:32>(v8866)
  t536 = extract<31:24>(v8866)
  t537 = extract<23:16>(v8866)
  t538 = extract<15:8>(v8866)
  t539 = extract<63:56>(v8944)
  t540 = extract<55:48>(v8944)
  t541 = extract<47:40>(v8944)
  t542 = extract<39:32>(v8944)
  t543 = extract<31:24>(v8944)
  t544 = extract<23:16>(v8944)
  t545 = extract<15:8>(v8944)
  t546 = extract<63:56>(v8984)
  t547 = extract<55:48>(v8984)
  t548 = extract<47:40>(v8984)
  t549 = extract<39:32>(v8984)
  t550 = extract<31:24>(v8984)
  t551 = extract<23:16>(v8984)
  t552 = extract<15:8>(v8984)
  t553 = (0x1 & extract<31:0>(v9078))
  t554 = extract<63:56>(v9092)
  t555 = extract<55:48>(v9092)
  t556 = extract<47:40>(v9092)
  t557 = extract<39:32>(v9092)
  t558 = extract<31:24>(v9091)
  t559 = extract<23:16>(v9091)
  t560 = extract<15:8>(v9091)
  t561 = extract<63:56>(v9668)
  t562 = extract<55:48>(v9668)
  t563 = extract<47:40>(v9668)
  t564 = extract<39:32>(v9668)
  t565 = extract<31:24>(v9668)
  t566 = extract<23:16>(v9668)
  t567 = extract<15:8>(v9668)
  t568 = (0xbc | ((v10069 == 1) ? 0x1 : 0x0))
  t569 = zext<?>(v10093)
  t570 = (v10094 & 0x1)
  t571 = extract<31:0>(v10167)
  t572 = (v10160 - v10153)
  t573 = (extract<31:0>(v10167) + zext<?>(v10195))
  t574 = (v10201 - (v10185 + zext<?>(v10219)))
  t575 = extract<31:0>(v10310)
  t576 = (v10335 & 0x7ffffff)
  t577 = (v10320 & 0x7ffffff)
  t578 = extract<31:0>(v10374)
  t579 = (v10381 & 0x7ffffff)
  t580 = -(v10348)
  t581 = (v10392 & 0x7ffffff)
  t582 = -(extract<31:0>(v10435))
  t583 = (0x7ffffff & v10463)
  t584 = extract<63:56>(v10514)
  t585 = extract<55:48>(v10514)
  t586 = extract<47:40>(v10514)
  t587 = extract<39:32>(v10514)
  t588 = extract<31:24>(v10514)
  t589 = extract<23:16>(v10514)
  t590 = extract<15:8>(v10514)
  t591 = extract<31:0>(v10514)
  t592 = (v10472 - v10447)
  t593 = extract<63:56>(v10614)
  t594 = extract<55:48>(v10614)
  t595 = extract<47:40>(v10614)
  t596 = extract<39:32>(v10614)
  t597 = extract<31:24>(v10614)
  t598 = extract<23:16>(v10614)
  t599 = extract<15:8>(v10614)
  t600 = extract<63:56>(v10013)
  t601 = extract<55:48>(v10013)
  t602 = extract<47:40>(v10013)
  t603 = extract<39:32>(v10013)
  t604 = extract<31:24>(v10013)
  t605 = extract<23:16>(v10013)
  t606 = extract<15:8>(v10013)
  t607 = extract<63:56>(v10116)
  t608 = extract<55:48>(v10116)
  t609 = extract<47:40>(v10116)
  t610 = extract<39:32>(v10116)
  t611 = extract<31:24>(v10116)
  t612 = extract<23:16>(v10116)
  t613 = extract<15:8>(v10116)
  t614 = (v10395 + extract<31:0>(v10435))
  t615 = -(v10653)
  t616 = (v10662 & 0x7ffffff)
  t617 = (extract<31:0>(v10685) & extract<31:0>(v10435))
  t618 = (v10687 | extract<31:0>(v10651))
  t619 = (v10695 + v10534)
  t620 = (v10714 - v10703)
  t621 = extract<63:56>(v10815)
  t622 = extract<55:48>(v10815)
  t623 = extract<47:40>(v10815)
  t624 = extract<39:32>(v10815)
  t625 = extract<31:24>(v10815)
  t626 = extract<23:16>(v10815)
  t627 = extract<15:8>(v10815)
  t628 = extract<63:56>(v11097)
  t629 = extract<55:48>(v11097)
  t630 = extract<47:40>(v11097)
  t631 = extract<39:32>(v11097)
  t632 = extract<31:24>(v11097)
  t633 = extract<23:16>(v11097)
  t634 = extract<15:8>(v11097)
  t635 = extract<63:56>(v11192)
  t636 = extract<55:48>(v11192)
  t637 = extract<47:40>(v11192)
  t638 = extract<39:32>(v11192)
  t639 = extract<31:24>(v11192)
  t640 = extract<23:16>(v11192)
  t641 = extract<15:8>(v11192)
  t642 = extract<63:56>(v11449)
  t643 = extract<55:48>(v11449)
  t644 = extract<47:40>(v11449)
  t645 = extract<39:32>(v11449)
  t646 = extract<31:24>(v11449)
  t647 = extract<23:16>(v11449)
  t648 = extract<15:8>(v11449)
  t649 = extract<63:56>(v11457)
  t650 = extract<55:48>(v11457)
  t651 = extract<47:40>(v11457)
  t652 = extract<39:32>(v11457)
  t653 = extract<31:24>(v11457)
  t654 = extract<23:16>(v11457)
  t655 = extract<15:8>(v11457)
  t656 = extract<63:56>(v11489)
  t657 = extract<55:48>(v11489)
  t658 = extract<47:40>(v11489)
  t659 = extract<39:32>(v11489)
  t660 = extract<31:24>(v11489)
  t661 = extract<23:16>(v11489)
  t662 = extract<15:8>(v11489)
  t663 = extract<63:56>(v11487)
  t664 = extract<55:48>(v11487)
  t665 = extract<47:40>(v11487)
  t666 = extract<39:32>(v11487)
  t667 = extract<31:24>(v11487)
  t668 = extract<23:16>(v11487)
  t669 = extract<15:8>(v11487)
  t670 = extract<7:0>(v11635)
  t671 = (0x2 * extract<7:0>(v11635))
  t672 = (0x3 * extract<7:0>(v11635))
  t673 = (0x4 * extract<7:0>(v11635))
  t674 = (0x5 * extract<7:0>(v11635))
  t675 = (0x6 * extract<7:0>(v11635))
  t676 = (0x7 * extract<7:0>(v11635))
  t677 = (0x8 * extract<7:0>(v11635))
  t678 = (0x9 * extract<7:0>(v11635))
  t679 = (0xa * extract<7:0>(v11635))
  t680 = (0xb * extract<7:0>(v11635))
  t681 = (0xc * extract<7:0>(v11635))
  t682 = (0xd * extract<7:0>(v11635))
  t683 = (0xe * extract<7:0>(v11635))
  t684 = (0xf * extract<7:0>(v11635))
  t685 = (0x10 * extract<7:0>(v11635))
  t686 = (0x11 * extract<7:0>(v11635))
  t687 = (0x12 * extract<7:0>(v11635))
  t688 = (0x13 * extract<7:0>(v11635))
  t689 = (0x14 * extract<7:0>(v11635))
  t690 = (0x15 * extract<7:0>(v11635))
  t691 = (0x16 * extract<7:0>(v11635))
  t692 = (0x17 * extract<7:0>(v11635))
  t693 = (0x18 * extract<7:0>(v11635))
  t694 = (0x19 * extract<7:0>(v11635))
  t695 = (0x1a * extract<7:0>(v11635))
  t696 = (0x1b * extract<7:0>(v11635))
  t697 = (0x1c * extract<7:0>(v11635))
  t698 = (0x1d * extract<7:0>(v11635))
  t699 = (0x1e * extract<7:0>(v11635))
  t700 = (0x1f * extract<7:0>(v11635))
  t701 = (0x20 * extract<7:0>(v11635))
  t702 = (0x21 * extract<7:0>(v11635))
  t703 = (0x22 * extract<7:0>(v11635))
  t704 = (0x23 * extract<7:0>(v11635))
  t705 = (0x24 * extract<7:0>(v11635))
  t706 = (0x25 * extract<7:0>(v11635))
  t707 = (0x26 * extract<7:0>(v11635))
  t708 = (0x27 * extract<7:0>(v11635))
  t709 = (0x28 * extract<7:0>(v11635))
  t710 = (0x29 * extract<7:0>(v11635))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410dcbf3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14226a9e4: mov rbp, rsp
    rbp = v2770;

    // 0x14226a9ee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14226a9f9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14226aa02: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14226aa0e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14226aa16: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14226aa3e: mov r9, rsi
    r9 = v2861;

    // 0x14226aa5b: mov r8, rsi
    r8 = v2893;

    // 0x14226aa65: mov rsi, rax
    rsi = v2899;

    // 0x14226aa7c: mov r10, r8
    r10 = v2895;

    // 0x14226aa86: add rcx, rdi
    rcx = v2944;

    // 0x14226aaa3: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14226aab2: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14226aabe: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14226aacd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14226aad9: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14226aae1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14226ab0b: mov rcx, rax
    rcx = v2899;

    // 0x14226ab25: add rsi, rdi
    rsi = v3092;

    // 0x14226ab8b: mov rax, r9
    rax = v2863;

    // 0x14226ab8e: or rax, r10
    rax = v3218;

    // 0x14226ab91: imul rsi, rax
    rsi = v3210;

    // 0x14226abf2: mov rcx, rdi
    rcx = v3260;

    // 0x14226ac00: imul r9, r8
    r9 = t1;

    // 0x14226ac04: mov rax, r9
    rax = v3349;

    // 0x14226ac07: shr rax, 0x26
    rax = t2;

    // 0x14226ac0b: add eax, ecx
    rax = t3;

    // 0x14226ac17: mov r11, rdi
    r11 = v3260;

    // 0x14226ac1d: lea rcx, [r9 + rdi]
    rcx = v3349;

    // 0x14226ac21: and rcx, r10
    rcx = t4;

    // 0x14226ac29: lea r9, [r9 + rdi - 1]
    r9 = t5;

    // 0x14226ac2e: seta bl
    rbx = t6;

    // 0x14226ac31: and r9, r10
    r9 = t7;

    // 0x14226ac37: lea esi, [rax + rbx]
    rsi = t8;

    // 0x14226ac3a: adc eax, ebx
    rax = t9;

    // 0x14226ac53: add r9, r8
    r9 = t10;

    // 0x14226ac56: add r9, r10
    r9 = t11;

    // 0x14226ac59: dec eax
    rax = t12;

    // 0x14226ac5b: shr eax, 0x19
    rax = t13;

    // 0x14226ac5e: and eax, 1
    rax = t14;

    // 0x14226ac65: shr r9, 0x3f
    r9 = t15;

    // 0x14226ac69: xor r9d, edi
    r9 = t16;

    // 0x14226ac6e: xor bl, al
    rbx = t17;

    // 0x14226ac70: and bl, r9b
    rbx = t18;

    // 0x14226ac73: xor bl, al
    rbx = t19;

    // 0x14226ac75: shl rsi, 0x26
    rsi = t20;

    // 0x14226ac79: or rsi, rcx
    rsi = t21;

    // 0x14226ac86: mov r15, rsi
    r15 = v3540;

    // 0x14226ac89: xor r15, r10
    r15 = t22;

    // 0x14226ac8c: imul r15, r10
    r15 = t23;

    // 0x14226ac90: mov rcx, r15
    rcx = v3558;

    // 0x14226ac93: shr rcx, 0x3c
    rcx = t24;

    // 0x14226ac97: mov rax, r15
    rax = v3558;

    // 0x14226ac9a: shr rax, 0x20
    rax = t25;

    // 0x14226ac9e: shr rax, cl
    rax = t26;

    // 0x14226acab: mov rdx, rsi
    rdx = v3540;

    // 0x14226acae: xor rdx, r8
    rdx = t27;

    // 0x14226acb1: imul rdx, r8
    rdx = t28;

    // 0x14226acb5: mov rcx, rdx
    rcx = v3598;

    // 0x14226acb8: shr rcx, 0x3c
    rcx = t29;

    // 0x14226acbc: mov r11, rdx
    r11 = v3598;

    // 0x14226acbf: shr r11, 0x20
    r11 = t30;

    // 0x14226acc3: shr r11, cl
    r11 = t31;

    // 0x14226acc6: xor rax, r15
    rax = t32;

    // 0x14226acc9: imul rax, r10
    rax = t33;

    // 0x14226accd: xor r11, rdx
    r11 = t34;

    // 0x14226acd0: imul r11, r8
    r11 = t35;

    // 0x14226acd4: xor r11, rax
    r11 = t36;

    // 0x14226ace1: xor rdx, r11
    rdx = t37;

    // 0x14226acee: mov r10, rsi
    r10 = v3540;

    // 0x14226acf1: xor r10, r8
    r10 = t38;

    // 0x14226acf4: imul r10, r8
    r10 = t39;

    // 0x14226acf8: mov rcx, r10
    rcx = v3676;

    // 0x14226acfb: shr rcx, 0x3c
    rcx = t40;

    // 0x14226acff: mov r11, r10
    r11 = v3676;

    // 0x14226ad02: shr r11, 0x20
    r11 = t41;

    // 0x14226ad06: shr r11, cl
    r11 = t42;

    // 0x14226ad09: xor r11, r10
    r11 = t43;

    // 0x14226ad0c: imul r11, r8
    r11 = t44;

    // 0x14226ad10: xor r11, rax
    r11 = t45;

    // 0x14226ad1d: xor r8, r11
    r8 = t46;

    // 0x14226ad20: or r8, rdx
    r8 = t47;

    // 0x14226ad2d: xor rsi, rdx
    rsi = t48;

    // 0x14226ad30: imul rsi, rdx
    rsi = t49;

    // 0x14226ad34: mov rcx, rsi
    rcx = v3748;

    // 0x14226ad37: shr rcx, 0x3c
    rcx = t50;

    // 0x14226ad3b: mov r10, rsi
    r10 = v3748;

    // 0x14226ad3e: shr r10, 0x20
    r10 = t51;

    // 0x14226ad42: shr r10, cl
    r10 = t52;

    // 0x14226ad45: xor r10, rsi
    r10 = t53;

    // 0x14226ad48: imul r10, rdx
    r10 = t54;

    // 0x14226ad4c: xor r10, rax
    r10 = t55;

    // 0x14226ad59: xor rax, r10
    rax = t56;

    // 0x14226ad5c: or rax, r8
    rax = t57;

    // 0x14226ad5f: not bl
    rbx = t58;

    // 0x14226ad61: setne al
    rax = t59;

    // 0x14226ad64: and al, bl
    rax = t60;

    // 0x14226ad66: xor dil, al
    rdi = t61;

    // 0x14226ad69: and dil, r9b
    rdi = t62;

    // 0x14226ad6c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x14226ad87: xor dil, al
    rdi = t63;

    // 0x14226ad8a: movzx r12d, dil
    r12 = t64;

    // 0x14226ad8e: imul r14, r12
    r14 = t65;

    // 0x14226ad92: add rdx, r14
    rdx = t66;

    // 0x14226ada2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2992;

    // 0x14226ada6: mov rcx, r9
    rcx = v3898;

    // 0x14226adac: mov rdi, rsi
    rdi = v3838;

    // 0x14226adb2: mov r15, qword ptr [rbp - 0x28]
    r15 = v2895;

    // 0x14226adba: sub rcx, rdx
    rcx = v3912;

    // 0x14226adcf: add rsi, rdx
    rsi = v3922;

    // 0x14226ade4: mov r8, rcx
    r8 = v3973;

    // 0x14226adf7: mov rax, rdi
    rax = v3910;

    // 0x14226ae0a: mov rax, qword ptr [rbp - 0x18]
    rax = v3151;

    // 0x14226ae0e: or rax, r8
    rax = v4014;

    // 0x14226ae11: mov rdi, r8
    rdi = v3975;

    // 0x14226ae18: imul rax, rdx
    rax = v4006;

    // 0x14226ae29: mov r11, qword ptr [rbp - 0x38]
    r11 = v3018;

    // 0x14226ae2d: mov rdx, r11
    rdx = v4050;

    // 0x14226ae30: xor rdx, r8
    rdx = v4048;

    // 0x14226ae37: mov rcx, rdx
    rcx = v4061;

    // 0x14226ae3e: mov r9, rdx
    r9 = v4061;

    // 0x14226ae4b: mov rbx, r9
    rbx = v4090;

    // 0x14226ae58: mov r10, r11
    r10 = v4050;

    // 0x14226ae5b: mov r14, r11
    r14 = v4050;

    // 0x14226ae5e: xor r10, r9
    r10 = v4099;

    // 0x14226ae65: mov rcx, r10
    rcx = v4112;

    // 0x14226ae6c: mov rdx, r10
    rdx = v4112;

    // 0x14226ae8b: mov r9, r11
    r9 = v4050;

    // 0x14226ae8e: xor r9, r8
    r9 = v4156;

    // 0x14226ae95: mov rcx, r9
    rcx = v4167;

    // 0x14226ae9c: mov r11, r9
    r11 = v4167;

    // 0x14226aec7: mov r9, r14
    r9 = v4103;

    // 0x14226aeca: xor r9, r8
    r9 = v4223;

    // 0x14226aed1: mov rcx, r9
    rcx = v4234;

    // 0x14226aed8: mov r11, r9
    r11 = v4234;

    // 0x14226aef9: lea r11, [rsi + rbp]
    r11 = v2782;

    // 0x14226af3e: mov r10, r14
    r10 = v4103;

    // 0x14226af41: xor r10, rsi
    r10 = v4369;

    // 0x14226af48: mov rcx, r10
    rcx = v4380;

    // 0x14226af4f: mov r11, r10
    r11 = v4380;

    // 0x14226af9b: mov r10, r15
    r10 = v3920;

    // 0x14226afa8: sub rcx, r8
    rcx = v4498;

    // 0x14226afaf: add rcx, r8
    rcx = v4472;

    // 0x14226afb2: mov rdi, rcx
    rdi = v4512;

    // 0x14226afbf: mov rsi, r14
    rsi = v4103;

    // 0x14226afc2: xor rsi, rdx
    rsi = v4522;

    // 0x14226afc9: mov rcx, rsi
    rcx = v4533;

    // 0x14226afd0: mov rax, rsi
    rax = v4533;

    // 0x14226afe4: mov r9, r14
    r9 = v4103;

    // 0x14226afe7: xor r9, r8
    r9 = v4562;

    // 0x14226afee: mov rcx, r9
    rcx = v4573;

    // 0x14226aff5: mov r11, r9
    r11 = v4573;

    // 0x14226b027: mov r8, r14
    r8 = v4103;

    // 0x14226b02a: xor r8, rsi
    r8 = v4640;

    // 0x14226b031: mov rcx, r8
    rcx = v4651;

    // 0x14226b038: mov r9, r8
    r9 = v4651;

    // 0x14226b063: mov r9, r14
    r9 = v4103;

    // 0x14226b066: xor r9, r8
    r9 = v4707;

    // 0x14226b06d: mov rcx, r9
    rcx = v4718;

    // 0x14226b074: mov r11, r9
    r11 = v4718;

    // 0x14226b0a2: sub r11, rdi
    r11 = v4781;

    // 0x14226b0a5: mov rbx, rdi
    rbx = v4520;

    // 0x14226b0ae: or r12b, al
    r12 = t67;

    // 0x14226b0b1: movzx edi, r12b
    rdi = t68;

    // 0x14226b0bf: mov rsi, r14
    rsi = v4103;

    // 0x14226b0c2: xor rsi, rdx
    rsi = v4812;

    // 0x14226b0c9: mov rcx, rsi
    rcx = v4823;

    // 0x14226b0d0: mov rax, rsi
    rax = v4823;

    // 0x14226b0dd: mov r9, rdi
    r9 = v4852;

    // 0x14226b0f5: mov rsi, r14
    rsi = v4103;

    // 0x14226b0f8: xor rsi, rdx
    rsi = v4883;

    // 0x14226b0ff: mov rcx, rsi
    rcx = v4894;

    // 0x14226b106: mov rdi, rsi
    rdi = v4894;

    // 0x14226b131: mov rdi, r14
    rdi = v4103;

    // 0x14226b134: xor rdi, rsi
    rdi = v4950;

    // 0x14226b13b: mov rcx, rdi
    rcx = v4961;

    // 0x14226b142: mov r8, rdi
    r8 = v4961;

    // 0x14226b163: mov rdi, r11
    rdi = v4783;

    // 0x14226b16d: mov r9, qword ptr [rbp - 8]
    r9 = v3181;

    // 0x14226b17c: mov r10, rdi
    r10 = v5019;

    // 0x14226b18d: sub r15, r11
    r15 = v5060;

    // 0x14226b1b2: mov rdi, r14
    rdi = v4103;

    // 0x14226b1b5: xor rdi, rsi
    rdi = v5104;

    // 0x14226b1bc: mov rcx, rdi
    rcx = v5115;

    // 0x14226b1c3: mov r8, rdi
    r8 = v5115;

    // 0x14226b1ed: mov r9, rsi
    r9 = v5186;

    // 0x14226b1fa: mov rdi, r14
    rdi = v4103;

    // 0x14226b1fd: xor rdi, rsi
    rdi = v5190;

    // 0x14226b204: mov rcx, rdi
    rcx = v5201;

    // 0x14226b20b: mov r8, rdi
    r8 = v5201;

    // 0x14226b21b: mov rcx, r9
    rcx = v5232;

    // 0x14226b22c: mov rax, r8
    rax = v5252;

    // 0x14226b22f: sub rax, rbx
    rax = v5270;

    // 0x14226b232: sub rax, r10
    rax = v5272;

    // 0x14226b235: sub rax, r15
    rax = v5280;

    // 0x14226b249: mov r14, rcx
    r14 = v5239;

    // 0x14226b258: sub r11, rax
    r11 = v5070;

    // 0x14226b265: add r8, r11
    r8 = v5344;

    // 0x14226b272: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2818;

    // 0x14226b279: mov rsi, r10
    rsi = v5356;

    // 0x14226b27c: xor rsi, r11
    rsi = t69;

    // 0x14226b27f: imul rsi, r11
    rsi = t70;

    // 0x14226b283: mov rcx, rsi
    rcx = v5367;

    // 0x14226b286: shr rcx, 0x3c
    rcx = t71;

    // 0x14226b28a: mov rax, rsi
    rax = v5367;

    // 0x14226b28d: shr rax, 0x20
    rax = t72;

    // 0x14226b291: shr rax, cl
    rax = t73;

    // 0x14226b29e: mov rdx, r10
    rdx = v5356;

    // 0x14226b2a1: xor rdx, r12
    rdx = t74;

    // 0x14226b2a4: imul rdx, r12
    rdx = t75;

    // 0x14226b2a8: mov rcx, rdx
    rcx = v5407;

    // 0x14226b2ab: shr rcx, 0x3c
    rcx = t76;

    // 0x14226b2af: mov rdi, rdx
    rdi = v5407;

    // 0x14226b2b2: shr rdi, 0x20
    rdi = t77;

    // 0x14226b2b6: shr rdi, cl
    rdi = t78;

    // 0x14226b2b9: xor rax, rsi
    rax = t79;

    // 0x14226b2bc: imul rax, r11
    rax = t80;

    // 0x14226b2c0: xor rdi, rdx
    rdi = t81;

    // 0x14226b2c3: imul rdi, r12
    rdi = t82;

    // 0x14226b2c7: xor rax, rdi
    rax = t83;

    // 0x14226b2d4: xor r11, rax
    r11 = t84;

    // 0x14226b2e1: mov rdx, r10
    rdx = v5356;

    // 0x14226b2e4: xor rdx, rax
    rdx = t85;

    // 0x14226b2e7: imul rdx, rax
    rdx = t86;

    // 0x14226b2eb: mov rcx, rdx
    rcx = v5485;

    // 0x14226b2ee: shr rcx, 0x3c
    rcx = t87;

    // 0x14226b2f2: mov rsi, rdx
    rsi = v5485;

    // 0x14226b2f5: shr rsi, 0x20
    rsi = t88;

    // 0x14226b2f9: shr rsi, cl
    rsi = t89;

    // 0x14226b2fc: xor rsi, rdx
    rsi = t90;

    // 0x14226b2ff: imul rsi, rax
    rsi = t91;

    // 0x14226b303: xor rsi, rdi
    rsi = t92;

    // 0x14226b310: xor rax, rsi
    rax = t93;

    // 0x14226b31d: mov rsi, r10
    rsi = v5356;

    // 0x14226b320: xor rsi, rdx
    rsi = t94;

    // 0x14226b323: imul rsi, rdx
    rsi = t95;

    // 0x14226b327: mov rcx, rsi
    rcx = v5552;

    // 0x14226b32a: shr rcx, 0x3c
    rcx = t96;

    // 0x14226b32e: mov r12, rsi
    r12 = v5552;

    // 0x14226b331: shr r12, 0x20
    r12 = t97;

    // 0x14226b335: shr r12, cl
    r12 = t98;

    // 0x14226b338: or rax, r11
    rax = t99;

    // 0x14226b33b: xor r12, rsi
    r12 = t100;

    // 0x14226b33e: imul r12, rdx
    r12 = t101;

    // 0x14226b342: xor r12, rdi
    r12 = t102;

    // 0x14226b34f: xor rcx, r12
    rcx = t103;

    // 0x14226b352: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3975;

    // 0x14226b366: or rcx, rax
    rcx = t104;

    // 0x14226b36e: sete al
    rax = t105;

    // 0x14226b373: mov r12, rax
    r12 = v5654;

    // 0x14226b376: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x14226b37a: sub r11, r10
    r11 = t106;

    // 0x14226b387: mov rdx, r10
    rdx = v5356;

    // 0x14226b38a: xor rdx, rsi
    rdx = t107;

    // 0x14226b38d: imul rdx, rsi
    rdx = t108;

    // 0x14226b391: mov rcx, rdx
    rcx = v5684;

    // 0x14226b394: shr rcx, 0x3c
    rcx = t109;

    // 0x14226b398: mov rax, rdx
    rax = v5684;

    // 0x14226b39b: shr rax, 0x20
    rax = t110;

    // 0x14226b39f: shr rax, cl
    rax = t111;

    // 0x14226b3ac: mov r13, r12
    r13 = v5661;

    // 0x14226b3b3: or r12, rbx
    r12 = v5626;

    // 0x14226b3b6: mov rbx, r12
    rbx = v5737;

    // 0x14226b3bd: mov r12, qword ptr [rbp - 0x18]
    r12 = v3151;

    // 0x14226b3c1: or r12, rcx
    r12 = v5757;

    // 0x14226b3c4: or r12, r14
    r12 = v5759;

    // 0x14226b3c7: or r12, rbx
    r12 = v5766;

    // 0x14226b3ca: imul r12, r11
    r12 = v5665;

    // 0x14226b3ce: add r12, r10
    r12 = t112;

    // 0x14226b3d1: mov r10, r12
    r10 = v5784;

    // 0x14226b3d4: xor rax, rdx
    rax = t113;

    // 0x14226b3d7: imul rax, rsi
    rax = t114;

    // 0x14226b3db: xor rax, rdi
    rax = t115;

    // 0x14226b3de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4791;

    // 0x14226b3e2: sub rax, rsi
    rax = v5805;

    // 0x14226b3e5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5019;

    // 0x14226b3e9: sub rax, rdi
    rax = v5814;

    // 0x14226b3ec: sub rax, r15
    rax = v5824;

    // 0x14226b3ef: sub rax, r9
    rax = v5832;

    // 0x14226b3f2: sub rax, r8
    rax = v5840;

    // 0x14226b3ff: add rdx, rax
    rdx = t116;

    // 0x14226b402: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x14226b409: mov rax, rsi
    rax = v5812;

    // 0x14226b40c: add rax, r12
    rax = v5866;

    // 0x14226b40f: add rax, rdi
    rax = v5870;

    // 0x14226b412: add rax, qword ptr [rbp - 0x68]
    rax = v5878;

    // 0x14226b416: add rax, r8
    rax = v5886;

    // 0x14226b42a: add rax, rdx
    rax = v5908;

    // 0x14226b431: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x14226b447: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2979;

    // 0x14226b44e: imul rax, rbx
    rax = t117;

    // 0x14226b45c: add rdx, rax
    rdx = t118;

    // 0x14226b45f: mov r9, qword ptr [rbp - 0x40]
    r9 = v4478;

    // 0x14226b471: imul rsi, rbx
    rsi = t119;

    // 0x14226b475: sub rsi, rdx
    rsi = v5985;

    // 0x14226b482: add r8, rsi
    r8 = t120;

    // 0x14226b485: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4852;

    // 0x14226b48d: add r8, rdx
    r8 = v5979;

    // 0x14226b490: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2861;

    // 0x14226b497: or r15, rcx
    r15 = v6021;

    // 0x14226b49a: add rbx, r8
    rbx = v5961;

    // 0x14226b49d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5078;

    // 0x14226b4a4: or r15, rcx
    r15 = v6023;

    // 0x14226b4b1: mov r14, qword ptr [rbp - 0x48]
    r14 = v4454;

    // 0x14226b4c3: add rdx, rdi
    rdx = v6055;

    // 0x14226b4ce: sub rdi, rdx
    rdi = v6051;

    // 0x14226b4db: add r11, rdi
    r11 = v6088;

    // 0x14226b4de: mov rdx, rsi
    rdx = v6007;

    // 0x14226b4e5: sub rdi, r11
    rdi = v6080;

    // 0x14226b4f2: add r10, rdi
    r10 = v6112;

    // 0x14226b4f9: mov rsi, qword ptr [rbp - 8]
    rsi = v5239;

    // 0x14226b4fd: or rcx, rsi
    rcx = v6126;

    // 0x14226b500: mov rax, qword ptr [rbp - 0x30]
    rax = v5737;

    // 0x14226b504: or rcx, rax
    rcx = v6135;

    // 0x14226b50e: add r8, rbx
    r8 = v6030;

    // 0x14226b518: or r15, rsi
    r15 = v6040;

    // 0x14226b51b: or r15, rax
    r15 = v6175;

    // 0x14226b51e: or r15, rdx
    r15 = v6182;

    // 0x14226b521: mov r8, rdx
    r8 = v6098;

    // 0x14226b52e: imul rax, r15
    rax = v6198;

    // 0x14226b53f: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v3005;

    // 0x14226b558: imul rax, r15
    rax = v6229;

    // 0x14226b57f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3031;

    // 0x14226b586: mov rsi, rdx
    rsi = v6262;

    // 0x14226b589: imul rsi, rax
    rsi = t121;

    // 0x14226b58d: add rax, rsi
    rax = t122;

    // 0x14226b590: inc rax
    rax = t123;

    // 0x14226b5a1: mov rbx, rdx
    rbx = v6262;

    // 0x14226b5a4: imul rbx, rsi
    rbx = t124;

    // 0x14226b5a8: sub rbx, rax
    rbx = v6293;

    // 0x14226b5ab: add rsi, rbx
    rsi = t125;

    // 0x14226b5ae: inc rsi
    rsi = t126;

    // 0x14226b5b5: add rsi, rax
    rsi = v6285;

    // 0x14226b5b8: add rdx, rsi
    rdx = v6262;

    // 0x14226b5c2: add rsi, rdx
    rsi = v6332;

    // 0x14226b5cc: mov rax, qword ptr [rbp - 0xd0]
    rax = v3033;

    // 0x14226b5d3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4354;

    // 0x14226b5da: sub rax, rcx
    rax = v6371;

    // 0x14226b5dd: imul rax, r15
    rax = v6375;

    // 0x14226b5e1: add rax, rcx
    rax = v6383;

    // 0x14226b5f5: mov r15, r12
    r15 = v5866;

    // 0x14226b610: sub rbx, rsi
    rbx = v6430;

    // 0x14226b631: sub r15, rsi
    r15 = v6408;

    // 0x14226b634: mov r12, r15
    r12 = v6464;

    // 0x14226b637: sub r12, rbx
    r12 = v6472;

    // 0x14226b64b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5252;

    // 0x14226b652: sub rdx, rbx
    rdx = v6498;

    // 0x14226b655: sub rdx, r13
    rdx = v6506;

    // 0x14226b665: mov r9, qword ptr [rbp - 8]
    r9 = v5239;

    // 0x14226b66d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2831;

    // 0x14226b674: sub r15, rbx
    r15 = v6540;

    // 0x14226b677: sub r15, r13
    r15 = v6548;

    // 0x14226b67a: sub r15, r12
    r15 = v6556;

    // 0x14226b68a: add rbx, rsi
    rbx = v6426;

    // 0x14226b68d: add rbx, r13
    rbx = v6492;

    // 0x14226b690: add rbx, r12
    rbx = v6534;

    // 0x14226b69d: add rsi, rbx
    rsi = v6606;

    // 0x14226b6a0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5626;

    // 0x14226b6a8: add rsi, r14
    rsi = v6608;

    // 0x14226b6ab: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14226b6c6: add rsi, rax
    rsi = v6647;

    // 0x14226b6e8: sub rdi, r10
    rdi = v6104;

    // 0x14226b6f5: add rcx, rdi
    rcx = v6693;

    // 0x14226b703: sub rdi, rcx
    rdi = v6685;

    // 0x14226b710: add rsi, rdi
    rsi = v6723;

    // 0x14226b717: sub rdi, rsi
    rdi = v6715;

    // 0x14226b724: add rbx, rdi
    rbx = v6745;

    // 0x14226b72c: add rax, rdx
    rax = v6538;

    // 0x14226b72f: add rax, qword ptr [rbp - 0x18]
    rax = v6759;

    // 0x14226b733: add rax, r11
    rax = v6767;

    // 0x14226b736: add rax, r10
    rax = v6775;

    // 0x14226b739: add rax, rcx
    rax = v6783;

    // 0x14226b73c: add rax, rsi
    rax = v6791;

    // 0x14226b73f: add rax, rbx
    rax = v6799;

    // 0x14226b75a: pop rbp
    rbp = v2057;

    // 0x14091fa19: mov rbp, rsp
    rbp = v6846;

    // 0x14091fa23: mov rax, qword ptr [r12]
    rax = v5916;

    // 0x14091fa2e: mov rax, qword ptr [r12 + 8]
    rax = v5792;

    // 0x14091fa3a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14091fa4f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14091fa58: mov rax, qword ptr [r12 + 0x1a8]
    rax = v6456;

    // 0x14091fa74: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14091fa90: mov rdx, rdi
    rdx = v6954;

    // 0x14091fa93: mov r8, rdi
    r8 = v6954;

    // 0x14091faa9: imul rdi, r15
    rdi = v6989;

    // 0x14091fab5: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14091fabd: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6214;

    // 0x14091facc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6245;

    // 0x14091fad8: mov r9, qword ptr [r12 + 0x100]
    r9 = v6352;

    // 0x14091fae7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14091faf3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14091fb02: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14091fb0e: mov r9, qword ptr [r12 + 0x170]
    r9 = v6387;

    // 0x14091fb1d: mov r9, qword ptr [r12 + 0x198]
    r9 = v6622;

    // 0x14091fb2c: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v6649;

    // 0x14091fb7a: mov r9, rdi
    r9 = v7174;

    // 0x14091fb9d: mov r11, rcx
    r11 = v7124;

    // 0x14091fbae: imul rbx, rsi
    rbx = v7205;

    // 0x14091fbb5: imul r9, r10
    r9 = v7264;

    // 0x14091fc06: imul rbx, rsi
    rbx = v7330;

    // 0x14091fc2e: imul rdi, r10
    rdi = v7371;

    // 0x14091fc49: imul rcx, r15
    rcx = v7303;

    // 0x14091fc51: imul rdx, r15
    rdx = v7439;

    // 0x14091fc59: mov rcx, r15
    rcx = v6952;

    // 0x14091fcc3: imul rbx, rdx
    rbx = v7526;

    // 0x14091fcca: imul r15, rsi
    r15 = v7571;

    // 0x14091fce1: imul rdi, r10
    rdi = v7613;

    // 0x14091fd0b: mov rsi, rcx
    rsi = v7477;

    // 0x14091fd12: imul r14, rcx
    r14 = v7652;

    // 0x14091fd4a: imul rcx, rdx
    rcx = v7740;

    // 0x14091fd6e: imul r11, r10
    r11 = v7779;

    // 0x14091fd72: mov rbx, r10
    rbx = v7161;

    // 0x14091fd82: mov r10, rax
    r10 = v6933;

    // 0x14091fdab: imul r14, rsi
    r14 = v7822;

    // 0x14091fdc0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7033;

    // 0x14091fdc4: mov r15, rdi
    r15 = v7881;

    // 0x14091fdc7: xor r15, r11
    r15 = v7879;

    // 0x14091fdce: mov rcx, r15
    rcx = v7892;

    // 0x14091fdd5: mov r14, r15
    r14 = v7892;

    // 0x14091fdf0: mov r13, rdi
    r13 = v7881;

    // 0x14091fdf3: mov rax, rdi
    rax = v7881;

    // 0x14091fdf6: xor r13, r12
    r13 = v7932;

    // 0x14091fdfd: mov rcx, r13
    rcx = v7945;

    // 0x14091fe04: mov rdi, r13
    rdi = v7945;

    // 0x14091fe36: mov r15, rax
    r15 = v7936;

    // 0x14091fe39: xor r15, r14
    r15 = v8013;

    // 0x14091fe40: mov rcx, r15
    rcx = v8024;

    // 0x14091fe47: mov r12, r15
    r12 = v8024;

    // 0x14091fe4e: shr r12, cl
    r12 = v8039;

    // 0x14091fe72: mov r12, rax
    r12 = v7936;

    // 0x14091fe75: xor r12, r14
    r12 = v8080;

    // 0x14091fe7c: mov rcx, r12
    rcx = v8091;

    // 0x14091fe83: mov r13, r12
    r13 = v8091;

    // 0x14091feb8: mov r12, rax
    r12 = v7936;

    // 0x14091febb: xor r12, r15
    r12 = v8163;

    // 0x14091fec2: mov rcx, r12
    rcx = v8174;

    // 0x14091fec9: mov r13, r12
    r13 = v8174;

    // 0x14091fef0: mov r8, rdi
    r8 = v8238;

    // 0x14091fefd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6907;

    // 0x14091ff01: mov r12, rsi
    r12 = v8244;

    // 0x14091ff0b: mov rcx, r12
    rcx = v8255;

    // 0x14091ff12: mov rdi, r12
    rdi = v8255;

    // 0x14091ff34: mov r12, rsi
    r12 = v8244;

    // 0x14091ff3e: mov rcx, r12
    rcx = v8324;

    // 0x14091ff45: mov r14, r12
    r14 = v8324;

    // 0x14091ff63: mov r12, rsi
    r12 = v8244;

    // 0x14091ff6d: mov rcx, r12
    rcx = v8382;

    // 0x14091ff74: mov r13, r12
    r13 = v8382;

    // 0x14091ffaf: mov r12, rsi
    r12 = v8244;

    // 0x14091ffb9: mov rcx, r12
    rcx = v8465;

    // 0x14091ffc0: mov r13, r12
    r13 = v8465;

    // 0x140920000: sub r14, r11
    r14 = v8556;

    // 0x140920003: imul r14, r8
    r14 = v8558;

    // 0x140920011: mov r12, r8
    r12 = v8584;

    // 0x140920025: mov rcx, rsi
    rcx = v8597;

    // 0x14092002c: mov r8, rsi
    r8 = v8597;

    // 0x14092004e: add r14, r11
    r14 = v8566;

    // 0x140920051: mov rcx, r8
    rcx = v8655;

    // 0x140920068: add r8, r14
    r8 = v8673;

    // 0x140920075: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6920;

    // 0x140920079: mov rsi, rdx
    rsi = v8715;

    // 0x14092007c: xor rsi, r11
    rsi = t127;

    // 0x14092007f: imul rsi, r11
    rsi = t128;

    // 0x140920083: mov rcx, rsi
    rcx = v8726;

    // 0x140920086: shr rcx, 0x3c
    rcx = t129;

    // 0x14092008a: mov rdi, rsi
    rdi = v8726;

    // 0x14092008d: shr rdi, 0x20
    rdi = t130;

    // 0x140920091: shr rdi, cl
    rdi = t131;

    // 0x140920094: xor rdi, rsi
    rdi = t132;

    // 0x1409200a1: mov r15, rdx
    r15 = v8715;

    // 0x1409200a4: xor r15, r14
    r15 = t133;

    // 0x1409200a7: imul r15, r14
    r15 = t134;

    // 0x1409200ab: mov rcx, r15
    rcx = v8773;

    // 0x1409200ae: shr rcx, 0x3c
    rcx = t135;

    // 0x1409200b2: mov rsi, r15
    rsi = v8773;

    // 0x1409200b5: shr rsi, 0x20
    rsi = t136;

    // 0x1409200b9: shr rsi, cl
    rsi = t137;

    // 0x1409200bc: imul rdi, r11
    rdi = t138;

    // 0x1409200c0: xor rsi, r15
    rsi = t139;

    // 0x1409200c3: imul rsi, r14
    rsi = t140;

    // 0x1409200c7: xor rdi, rsi
    rdi = t141;

    // 0x1409200d4: mov r15, rdx
    r15 = v8715;

    // 0x1409200d7: xor r15, r14
    r15 = t142;

    // 0x1409200da: imul r15, r14
    r15 = t143;

    // 0x1409200de: mov rcx, r15
    rcx = v8835;

    // 0x1409200e1: shr rcx, 0x3c
    rcx = t144;

    // 0x1409200e5: mov r11, r15
    r11 = v8835;

    // 0x1409200e8: shr r11, 0x20
    r11 = t145;

    // 0x1409200ec: shr r11, cl
    r11 = t146;

    // 0x1409200f9: xor rcx, rdi
    rcx = t147;

    // 0x1409200fc: mov r12, rcx
    r12 = v8866;

    // 0x140920106: xor r11, r15
    r11 = t148;

    // 0x140920109: imul r11, r14
    r11 = t149;

    // 0x14092010d: xor r11, rsi
    r11 = t150;

    // 0x14092011a: xor rdx, rdi
    rdx = t151;

    // 0x14092011d: imul rdx, rdi
    rdx = t152;

    // 0x140920121: mov rcx, rdx
    rcx = v8913;

    // 0x140920124: shr rcx, 0x3c
    rcx = t153;

    // 0x140920128: mov r14, rdx
    r14 = v8913;

    // 0x14092012b: shr r14, 0x20
    r14 = t154;

    // 0x14092012f: shr r14, cl
    r14 = t155;

    // 0x14092013c: xor rcx, r11
    rcx = t156;

    // 0x14092013f: mov r11, rcx
    r11 = v8944;

    // 0x140920149: xor r14, rdx
    r14 = t157;

    // 0x14092014c: imul r14, rdi
    r14 = t158;

    // 0x140920150: xor r14, rsi
    r14 = t159;

    // 0x14092015d: xor rcx, r14
    rcx = t160;

    // 0x140920160: mov rdi, rcx
    rdi = v8984;

    // 0x14092016a: mov rsi, rbx
    rsi = v7791;

    // 0x140920186: imul rdx, rcx
    rdx = v9017;

    // 0x14092018a: mov r10, rdx
    r10 = v9038;

    // 0x140920194: mov rcx, r11
    rcx = v8951;

    // 0x140920197: or rcx, r12
    rcx = t161;

    // 0x14092019c: or rcx, rdi
    rcx = t162;

    // 0x14092019f: setne dl
    rdx = t163;

    // 0x1409201a2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7233;

    // 0x1409201aa: and edi, edx
    rdi = t164;

    // 0x1409201c1: imul rbx, rdi
    rbx = t165;

    // 0x1409201c5: add rcx, rbx
    rcx = t166;

    // 0x1409201d2: sub r13, rcx
    r13 = t167;

    // 0x1409201df: mov rdi, rax
    rdi = v7936;

    // 0x1409201e2: mov r14, rax
    r14 = v7936;

    // 0x1409201e5: xor r14, rsi
    r14 = v9144;

    // 0x1409201ec: mov rcx, r14
    rcx = v9157;

    // 0x1409201f3: mov r10, r14
    r10 = v9157;

    // 0x140920207: mov r15, rax
    r15 = v7936;

    // 0x14092020a: xor r15, r12
    r15 = v9186;

    // 0x140920211: mov rcx, r15
    rcx = v9197;

    // 0x140920218: mov rax, r15
    rax = v9197;

    // 0x14092024a: mov r14, rdi
    r14 = v9146;

    // 0x14092024d: xor r14, r10
    r14 = v9264;

    // 0x140920254: mov rcx, r14
    rcx = v9275;

    // 0x14092025b: mov r15, r14
    r15 = v9275;

    // 0x140920286: mov r15, rdi
    r15 = v9146;

    // 0x140920289: xor r15, r14
    r15 = v9331;

    // 0x140920290: mov rcx, r15
    rcx = v9342;

    // 0x140920297: mov r12, r15
    r12 = v9342;

    // 0x1409202bb: mov r14, qword ptr [rbp - 0x40]
    r14 = v7477;

    // 0x1409202c2: mov r15, qword ptr [rbp - 0x90]
    r15 = v7802;

    // 0x1409202d3: imul r13, rdx
    r13 = v9136;

    // 0x1409202dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7447;

    // 0x1409202e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7410;

    // 0x1409202ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7462;

    // 0x140920307: xor rdi, rdx
    rdi = v9483;

    // 0x14092030e: mov rcx, rdi
    rcx = v9492;

    // 0x140920315: mov r12, rdi
    r12 = v9492;

    // 0x140920329: mov r10, qword ptr [rbp - 0x48]
    r10 = v7860;

    // 0x14092032d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7693;

    // 0x140920349: mov rax, r12
    rax = v9556;

    // 0x14092034f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9038;

    // 0x140920359: sub rax, rbx
    rax = t168;

    // 0x14092035c: sub rax, r13
    rax = t169;

    // 0x140920369: add rcx, rax
    rcx = t170;

    // 0x140920376: add r8, rbx
    r8 = t171;

    // 0x140920379: add r8, r13
    r8 = t172;

    // 0x140920386: add rax, r8
    rax = t173;

    // 0x14092038d: mov r14, r11
    r14 = v9538;

    // 0x140920390: add rax, rcx
    rax = v9654;

    // 0x140920397: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6881;

    // 0x14092039e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7072;

    // 0x1409203a5: sub r8, r9
    r8 = t174;

    // 0x1409203a8: mov rax, qword ptr [rbp - 0x80]
    rax = v8284;

    // 0x1409203b0: add r9, rax
    r9 = v9689;

    // 0x1409203bd: mov rdx, r15
    rdx = v9409;

    // 0x1409203c3: sub rcx, r9
    rcx = t175;

    // 0x1409203d0: add rsi, rcx
    rsi = t176;

    // 0x1409203d3: imul rsi, qword ptr [rbp - 0x78]
    rsi = v9734;

    // 0x1409203d8: add rax, rsi
    rax = v9742;

    // 0x1409203db: sub r8, rax
    r8 = t177;

    // 0x1409203e0: mov rax, r15
    rax = v9409;

    // 0x1409203e9: mov r11, qword ptr [rbp - 0x10]
    r11 = v9451;

    // 0x1409203ed: mov r15, r11
    r15 = v9781;

    // 0x1409203f3: mov rdi, r8
    rdi = v9754;

    // 0x1409203fb: sub r15, r9
    r15 = t178;

    // 0x1409203fe: sub r15, rsi
    r15 = t179;

    // 0x140920401: mov rcx, rax
    rcx = v9764;

    // 0x14092040d: mov rdx, r11
    rdx = v9781;

    // 0x140920413: sub r15, rdi
    r15 = v9806;

    // 0x140920416: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9025;

    // 0x14092041a: imul r15, rbx
    r15 = v9842;

    // 0x14092041e: lea rcx, [r9 + rsi]
    rcx = t180;

    // 0x140920422: lea rax, [rdi + r15]
    rax = v9852;

    // 0x140920426: add rcx, rax
    rcx = t181;

    // 0x140920429: sub r8, rax
    r8 = t182;

    // 0x14092043a: sub rdx, r9
    rdx = t178;

    // 0x14092043d: sub r10, r9
    r10 = t178;

    // 0x140920440: sub rdx, rsi
    rdx = t183;

    // 0x140920443: sub r10, rsi
    r10 = t184;

    // 0x140920446: sub rdx, rdi
    rdx = v9898;

    // 0x140920449: sub r10, rdi
    r10 = v9906;

    // 0x14092044c: sub rdx, r15
    rdx = t185;

    // 0x14092044f: sub r10, r15
    r10 = t186;

    // 0x140920452: mov rax, r8
    rax = v9868;

    // 0x140920455: imul rax, qword ptr [rbp - 0x18]
    rax = t187;

    // 0x14092045a: add rcx, rax
    rcx = t188;

    // 0x14092045d: sub rdx, rax
    rdx = t189;

    // 0x140920460: sub r10, rax
    r10 = t190;

    // 0x140920463: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9418;

    // 0x140920467: imul rdx, rsi
    rdx = v9960;

    // 0x14092046b: add rcx, rdx
    rcx = t191;

    // 0x14092046e: sub r10, rdx
    r10 = t192;

    // 0x140920479: add r10, rcx
    r10 = v9982;

    // 0x14092047c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8984;

    // 0x140920483: or r8, qword ptr [rbp - 0xa8]
    r8 = t193;

    // 0x14092048a: mov rax, qword ptr [rbp - 0xe0]
    rax = v6894;

    // 0x140920491: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7059;

    // 0x140920495: sub rdx, rax
    rdx = t194;

    // 0x140920498: mov rcx, r14
    rcx = v9666;

    // 0x14092049b: or rcx, rsi
    rcx = v9976;

    // 0x14092049e: mov rdi, rcx
    rdi = v10044;

    // 0x1409204a5: or r8, qword ptr [rbp - 0xb0]
    r8 = t195;

    // 0x1409204ac: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7233;

    // 0x1409204b3: sete cl
    rcx = t196;

    // 0x1409204b6: mov r15b, byte ptr [rbp - 1]
    r15 = t197;

    // 0x1409204bd: or sil, cl
    rsi = t198;

    // 0x1409204c0: movzx r14d, sil
    r14 = t199;

    // 0x1409204c4: and r14d, ebx
    r14 = t200;

    // 0x1409204c7: or r14, rdi
    r14 = t201;

    // 0x1409204ca: imul r14, rdx
    r14 = t202;

    // 0x1409204ce: add r14, rax
    r14 = t203;

    // 0x1409204d1: mov rcx, r11
    rcx = v9781;

    // 0x1409204d4: mov r9, qword ptr [rbp - 0x20]
    r9 = v7085;

    // 0x1409204d8: or rcx, r9
    rcx = v10126;

    // 0x1409204db: lea rdx, [r11 + r9]
    rdx = v10126;

    // 0x1409204df: mov rbx, r11
    rbx = v9781;

    // 0x1409204e2: mov rsi, rdx
    rsi = v10135;

    // 0x1409204f2: mov r8, r9
    r8 = v10126;

    // 0x1409204f5: and r8, rdi
    r8 = t204;

    // 0x1409204f8: and rsi, rdi
    rsi = t205;

    // 0x1409204fb: shr r9, 0x24
    r9 = t206;

    // 0x1409204ff: mov rcx, r11
    rcx = v9781;

    // 0x140920509: or r11d, r9d
    r11 = t207;

    // 0x14092050f: adc ecx, r9d
    rcx = t208;

    // 0x140920518: sbb ecx, r11d
    rcx = t209;

    // 0x14092051b: shl rcx, 0x24
    rcx = t210;

    // 0x14092051f: or rcx, rdx
    rcx = v10234;

    // 0x140920528: mov rax, qword ptr [rbp - 0xe8]
    rax = v7020;

    // 0x14092052f: sub rax, rcx
    rax = t211;

    // 0x14092053e: or r12, qword ptr [rbp - 0x18]
    r12 = v9092;

    // 0x140920542: imul r12, rax
    r12 = t212;

    // 0x140920546: add r12, rcx
    r12 = t213;

    // 0x140920549: mov rax, rbx
    rax = v10137;

    // 0x14092054e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7085;

    // 0x140920552: or ecx, edx
    rcx = t214;

    // 0x140920554: lea r11d, [rbx + rdx]
    r11 = t215;

    // 0x140920558: mov esi, r11d
    rsi = t215;

    // 0x140920564: mov edi, edx
    rdi = t216;

    // 0x140920566: mov r15, rdx
    r15 = v10310;

    // 0x140920569: and edi, r13d
    rdi = t217;

    // 0x14092056c: and esi, r13d
    rsi = t218;

    // 0x140920572: mov rdx, rbx
    rdx = v10137;

    // 0x140920575: mov rcx, rbx
    rcx = v10137;

    // 0x14092057c: shr r15, 0x1b
    r15 = t219;

    // 0x140920580: mov r9d, r15d
    r9 = t220;

    // 0x140920583: and r9d, r13d
    r9 = t221;

    // 0x140920586: lea r8d, [rdx + r15]
    r8 = t222;

    // 0x14092058a: or r15d, edx
    r15 = t223;

    // 0x140920599: seta dil
    rdi = t224;

    // 0x14092059d: add r8d, ebx
    r8 = t222;

    // 0x1409205a0: mov esi, r8d
    rsi = t222;

    // 0x1409205a3: and esi, r13d
    rsi = t225;

    // 0x1409205a9: sub r8d, edi
    r8 = t226;

    // 0x1409205ac: and r13d, r8d
    r13 = t227;

    // 0x1409205af: shl r8, 0x1b
    r8 = t228;

    // 0x1409205b3: or r11, r8
    r11 = v10480;

    // 0x1409205be: mov rax, qword ptr [rbp - 0x20]
    rax = v7085;

    // 0x1409205c2: shr rax, 0x36
    rax = t229;

    // 0x1409205cd: or r8d, eax
    r8 = t230;

    // 0x1409205f2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6630;

    // 0x1409205f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9668;

    // 0x140920608: mov r14, rcx
    r14 = v10612;

    // 0x14092060b: seta al
    rax = t231;

    // 0x14092060e: add r15d, edi
    r15 = t232;

    // 0x140920611: neg r15d
    r15 = t233;

    // 0x14092061d: sete cl
    rcx = t234;

    // 0x140920620: and ecx, edi
    rcx = t235;

    // 0x140920622: or ecx, eax
    rcx = t236;

    // 0x140920624: add ecx, r8d
    rcx = t237;

    // 0x140920627: mov rax, qword ptr [rbp - 0x10]
    rax = v10494;

    // 0x14092062b: add eax, dword ptr [rbp - 0x20]
    rax = t238;

    // 0x14092062e: add eax, r9d
    rax = t238;

    // 0x140920631: sub eax, ecx
    rax = t239;

    // 0x140920633: mov rcx, rax
    rcx = v10732;

    // 0x140920640: and rax, r11
    rax = t240;

    // 0x140920643: shl rcx, 0x36
    rcx = t241;

    // 0x140920647: or rax, rcx
    rax = t242;

    // 0x140920654: imul rcx, rax
    rcx = t243;

    // 0x140920658: sub rax, r12
    rax = t244;

    // 0x14092065b: mov r13, qword ptr [rbp - 0x60]
    r13 = v9418;

    // 0x14092065f: imul rax, r13
    rax = v10771;

    // 0x140920663: sub rcx, r12
    rcx = t245;

    // 0x140920666: add r12, rax
    r12 = t246;

    // 0x140920669: sub rcx, rax
    rcx = t247;

    // 0x14092066c: mov r15, qword ptr [rbp - 0x40]
    r15 = v9666;

    // 0x140920674: add rcx, r12
    rcx = v10793;

    // 0x14092067e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7033;

    // 0x140920682: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7111;

    // 0x14092068c: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7253;

    // 0x140920693: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10269;

    // 0x140920697: or rcx, rdi
    rcx = v10846;

    // 0x14092069a: imul rcx, rdx
    rcx = v10838;

    // 0x1409206a2: mov r8, rcx
    r8 = v10857;

    // 0x1409206ba: imul rcx, rdi
    rcx = v10878;

    // 0x1409206c7: mov r11, qword ptr [rbp - 0x18]
    r11 = v9092;

    // 0x1409206cf: add rax, rcx
    rax = v10912;

    // 0x1409206d2: sub rdx, rcx
    rdx = v10902;

    // 0x1409206d5: mov r12, qword ptr [rbp - 0x58]
    r12 = v10044;

    // 0x1409206dd: add rdx, rax
    rdx = v10916;

    // 0x1409206e7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7098;

    // 0x1409206ee: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7046;

    // 0x1409206f5: sub rdi, rsi
    rdi = t248;

    // 0x140920702: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8284;

    // 0x140920718: mov r8, qword ptr [rbp - 0x78]
    r8 = v8538;

    // 0x14092071c: or rcx, r8
    rcx = v10983;

    // 0x14092071f: mov r9, qword ptr [rbp - 0x30]
    r9 = v8626;

    // 0x140920723: or rcx, r9
    rcx = v10985;

    // 0x140920726: imul rcx, rdi
    rcx = v10961;

    // 0x14092072a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9468;

    // 0x14092072e: sub rbx, rsi
    rbx = t249;

    // 0x140920731: add rsi, rcx
    rsi = t250;

    // 0x140920734: sub rbx, rcx
    rbx = t251;

    // 0x140920737: sub rdi, rcx
    rdi = t252;

    // 0x14092073a: mov rcx, rbx
    rcx = v11023;

    // 0x14092073d: mov r10, qword ptr [rbp - 0x68]
    r10 = v9025;

    // 0x140920741: imul rcx, r10
    rcx = v11039;

    // 0x140920745: add rsi, rcx
    rsi = t253;

    // 0x140920748: sub rdi, rcx
    rdi = t254;

    // 0x14092074b: sub rbx, rcx
    rbx = t255;

    // 0x14092074e: mov rcx, rdi
    rcx = v11055;

    // 0x140920751: imul rcx, r11
    rcx = t256;

    // 0x140920755: add rsi, rcx
    rsi = t257;

    // 0x140920758: sub rbx, rcx
    rbx = t258;

    // 0x14092075b: imul rbx, r12
    rbx = v11085;

    // 0x14092075f: add rbx, rsi
    rbx = t259;

    // 0x140920773: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8655;

    // 0x14092077d: imul rcx, r11
    rcx = t260;

    // 0x140920781: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9556;

    // 0x140920788: sub rsi, rcx
    rsi = t261;

    // 0x14092078b: mov rbx, rsi
    rbx = v11142;

    // 0x140920798: add rsi, rbx
    rsi = t262;

    // 0x1409207a2: add rdi, rcx
    rdi = t263;

    // 0x1409207af: add rcx, rdi
    rcx = t264;

    // 0x1409207b6: add rcx, rsi
    rcx = v11180;

    // 0x1409207ca: add rcx, rdx
    rcx = v11211;

    // 0x1409207cd: imul rcx, r8
    rcx = v11213;

    // 0x1409207e5: sub rdx, rsi
    rdx = v11225;

    // 0x1409207f5: imul rdi, r10
    rdi = v11257;

    // 0x140920809: imul r8, r11
    r8 = t265;

    // 0x14092080d: sub rdx, r8
    rdx = t266;

    // 0x14092081a: add r9, rdx
    r9 = t267;

    // 0x14092081d: imul r9, r13
    r9 = v11301;

    // 0x140920821: sub rdx, r9
    rdx = t268;

    // 0x14092082e: add r10, rdx
    r10 = t269;

    // 0x140920835: add rax, qword ptr [rbp - 0xf8]
    rax = v6969;

    // 0x14092083f: add rax, rsi
    rax = v11343;

    // 0x140920845: add rax, r8
    rax = t270;

    // 0x140920848: add rax, r9
    rax = t271;

    // 0x14092084b: add rax, r10
    rax = v11375;

    // 0x140920858: add rcx, rax
    rcx = t272;

    // 0x14092085b: add rcx, qword ptr [rbp - 0x28]
    rcx = t273;

    // 0x14092085f: mov r12, r14
    r12 = v10649;

    // 0x140920869: pop rbp
    rbp = v6841;

    // 0x14040b59f: mov rsp, r12
    rsp = v11409;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10013;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10116;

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
    rsi = v6156;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10815;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10938;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6352;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v11097;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11443;

    // 0x14014ff7b: mov rax, rcx
    rax = v11437;

    // 0x14014ff88: mov r10, rsi
    r10 = v11571;

    // 0x14014ff8b: imul r10, r8
    r10 = t274;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11579;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t275;

    // 0x14014ff96: mov rcx, r10
    rcx = v11579;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t276;

    // 0x14014ff9d: shr rbx, cl
    rbx = t277;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11493;

    // 0x14014ffa3: xor rbx, r10
    rbx = t278;

    // 0x14014ffa6: imul rbx, r8
    rbx = t279;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t280;

    // 0x14014ffad: shl rax, 0x30
    rax = t281;

    // 0x14014ffb1: or rax, r9
    rax = t282;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t283;

    // 0x14014ffc9: neg rcx
    rcx = t284;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t285;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t286;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t287;

    // 0x14014fff8: imul rdx, rbx
    rdx = t288;

    // 0x140150003: sub r9, rdx
    r9 = t289;

    // 0x140150006: mov rdx, rax
    rdx = v11635;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x140437c6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410dcc04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410dcc15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14226a9e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14226a9f2: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14226a9fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14226aa07: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t381;
    *(uint8_t*)0x7fff001fed96 = t382;
    *(uint8_t*)0x7fff001fed95 = t383;
    *(uint8_t*)0x7fff001fed94 = t384;
    *(uint8_t*)0x7fff001fed93 = t385;
    *(uint8_t*)0x7fff001fed92 = t386;
    *(uint8_t*)0x7fff001fed91 = t387;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x14226aa37: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf602fd48c4c817a9;

    // 0x14226aa41: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2861;

    // 0x14226aa54: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf602fd48c4c817aa;

    // 0x14226aa7f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x14226aaab: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t388;
    *(uint8_t*)0x7fff001fed86 = t389;
    *(uint8_t*)0x7fff001fed85 = t390;
    *(uint8_t*)0x7fff001fed84 = t391;
    *(uint8_t*)0x7fff001fed83 = t392;
    *(uint8_t*)0x7fff001fed82 = t393;
    *(uint8_t*)0x7fff001fed81 = t394;
    *(uint64_t*)0x7fff001fed80 = v2979;

    // 0x14226aaba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x14226aac6: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v3005;

    // 0x14226aad5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3018;

    // 0x14226aae9: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t402;
    *(uint8_t*)0x7fff001fed66 = t403;
    *(uint8_t*)0x7fff001fed65 = t404;
    *(uint8_t*)0x7fff001fed64 = t405;
    *(uint8_t*)0x7fff001fed63 = t406;
    *(uint8_t*)0x7fff001fed62 = t407;
    *(uint8_t*)0x7fff001fed61 = t408;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x14226aafa: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x1403342e7 = 0x0;
    *(uint8_t*)0x1403342e6 = 0x0;
    *(uint8_t*)0x1403342e5 = 0x0;
    *(uint8_t*)0x1403342e4 = 0x0;
    *(uint8_t*)0x1403342e3 = 0x0;
    *(uint8_t*)0x1403342e2 = 0x0;
    *(uint8_t*)0x1403342e1 = 0x0;
    *(uint64_t*)0x1403342e0 = v2971;

    // 0x14226ab4b: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xe29a4c5d7e08c1cb;

    // 0x14226ab52: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3151;

    // 0x14226ab63: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xe29a4c5d7e08c1cc;

    // 0x14226ab6a: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3181;

    // 0x14226ab78: mov byte ptr [rdi + rsi], bl
    *(uint8_t*)0x140334298 = 0x0;

    // 0x14226ab95: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x14226abad: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14226abf9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t409;
    *(uint8_t*)0x7fff001fed76 = t410;
    *(uint8_t*)0x7fff001fed75 = t411;
    *(uint8_t*)0x7fff001fed74 = t412;
    *(uint8_t*)0x7fff001fed73 = t413;
    *(uint8_t*)0x7fff001fed72 = t414;
    *(uint8_t*)0x7fff001fed71 = t415;
    *(uint64_t*)0x7fff001fed70 = v3031;

    // 0x14226ac0b: add eax, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x14226ac26: cmp r11, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x14226ac34: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14226ac37: lea esi, [rax + rbx]
    *(bytes<0>*)<sym> = t419;

    // 0x14226ac3a: adc eax, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x14226ac59: dec eax
    *(bytes<0>*)<sym> = t421;

    // 0x14226ac5b: shr eax, 0x19
    *(bytes<0>*)<sym> = t422;

    // 0x14226ac5e: and eax, 1
    *(bytes<0>*)<sym> = t423;

    // 0x14226ac69: xor r9d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x14226ad8a: movzx r12d, dil
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x14226adde: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc93a52c5270dfbb2;

    // 0x14226ae14: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3975;

    // 0x14226af0b: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4312;

    // 0x14226af29: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4354;

    // 0x14226af63: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fedd0 = v4354;

    // 0x14226af7b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ff0f1da6ef5704e;

    // 0x14226af89: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4454;

    // 0x14226af97: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4478;

    // 0x14226b0b1: movzx edi, r12b
    *(bytes<0>*)<sym> = t426;

    // 0x14226b0e0: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4852;

    // 0x14226b178: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x14226b17f: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5019;

    // 0x14226b197: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5078;

    // 0x14226b1e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x67b5763e79d05414;

    // 0x14226b228: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5252;

    // 0x14226b24c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5239;

    // 0x14226b254: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5323;

    // 0x14226b362: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5626;

    // 0x14226b3af: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5661;

    // 0x14226b3b9: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5737;

    // 0x14226b42d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5916;

    // 0x14226b435: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v5916;

    // 0x14226b439: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v5792;

    // 0x14226b4ca: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6065;

    // 0x14226b511: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t434;
    *(uint8_t*)0x7fff001feece = t435;
    *(uint8_t*)0x7fff001feecd = t436;
    *(uint8_t*)0x7fff001feecc = t437;
    *(uint8_t*)0x7fff001feecb = t438;
    *(uint8_t*)0x7fff001feeca = t439;
    *(uint8_t*)0x7fff001feec9 = t440;
    *(uint64_t*)0x7fff001feec8 = v6156;

    // 0x14226b547: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v6214;

    // 0x14226b56e: mov qword ptr [r13 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6245;

    // 0x14226b5c5: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
    *(uint64_t*)0x7fff001fef40 = v6352;

    // 0x14226b5e4: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v6387;

    // 0x14226b6af: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6622;

    // 0x14226b6c9: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6649;

    // 0x14226b6d1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6456;

    // 0x14091fa18: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v6841;

    // 0x14091fa27: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x5d;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0xae;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0x3b;
    *(uint8_t*)0x7fff001feda9 = 0x24;
    *(uint64_t*)0x7fff001feda8 = v6868;

    // 0x14091fa33: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v6881;

    // 0x14091fa3f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v6894;

    // 0x14091fa4b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6907;

    // 0x14091fa54: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t483;
    *(uint8_t*)0x7fff001fee1e = t484;
    *(uint8_t*)0x7fff001fee1d = t485;
    *(uint8_t*)0x7fff001fee1c = t486;
    *(uint8_t*)0x7fff001fee1b = t487;
    *(uint8_t*)0x7fff001fee1a = t488;
    *(uint8_t*)0x7fff001fee19 = t489;
    *(uint64_t*)0x7fff001fee18 = v6920;

    // 0x14091fa6d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1106afcd2fbd6bbe;

    // 0x14091fac5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t490;
    *(uint8_t*)0x7fff001fed4e = t491;
    *(uint8_t*)0x7fff001fed4d = t492;
    *(uint8_t*)0x7fff001fed4c = t493;
    *(uint8_t*)0x7fff001fed4b = t494;
    *(uint8_t*)0x7fff001fed4a = t495;
    *(uint8_t*)0x7fff001fed49 = t496;
    *(uint64_t*)0x7fff001fed48 = v7020;

    // 0x14091fad4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7033;

    // 0x14091fae0: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t497;
    *(uint8_t*)0x7fff001fed26 = t498;
    *(uint8_t*)0x7fff001fed25 = t499;
    *(uint8_t*)0x7fff001fed24 = t500;
    *(uint8_t*)0x7fff001fed23 = t501;
    *(uint8_t*)0x7fff001fed22 = t502;
    *(uint8_t*)0x7fff001fed21 = t503;
    *(uint64_t*)0x7fff001fed20 = v7046;

    // 0x14091faef: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v7059;

    // 0x14091fafb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t511;
    *(uint8_t*)0x7fff001fed6e = t512;
    *(uint8_t*)0x7fff001fed6d = t513;
    *(uint8_t*)0x7fff001fed6c = t514;
    *(uint8_t*)0x7fff001fed6b = t515;
    *(uint8_t*)0x7fff001fed6a = t516;
    *(uint8_t*)0x7fff001fed69 = t517;
    *(uint64_t*)0x7fff001fed68 = v7072;

    // 0x14091fb0a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v7085;

    // 0x14091fb16: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t525;
    *(uint8_t*)0x7fff001fed2e = t526;
    *(uint8_t*)0x7fff001fed2d = t527;
    *(uint8_t*)0x7fff001fed2c = t528;
    *(uint8_t*)0x7fff001fed2b = t529;
    *(uint8_t*)0x7fff001fed2a = t530;
    *(uint8_t*)0x7fff001fed29 = t531;
    *(uint64_t*)0x7fff001fed28 = v7098;

    // 0x14091fb25: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x59;
    *(uint8_t*)0x7fff001fed36 = 0x55;
    *(uint8_t*)0x7fff001fed35 = 0xca;
    *(uint8_t*)0x7fff001fed34 = 0xcf;
    *(uint8_t*)0x7fff001fed33 = 0x30;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0x51;
    *(uint64_t*)0x7fff001fed30 = v7111;

    // 0x14091fb34: mov byte ptr [rdi + rsi], bl
    *(uint8_t*)0x140334299 = 0x1;

    // 0x14091fb41: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x308d6696358a68c5;

    // 0x14091fb44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14091fb55: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x308d6696358a68c6;

    // 0x14091fb73: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v6969;

    // 0x14091fba4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7233;

    // 0x14091fc0a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7253;

    // 0x14091fc35: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7410;

    // 0x14091fc4d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7447;

    // 0x14091fc55: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7462;

    // 0x14091fc75: cmp rax, r11
    *(bytes<0>*)<sym> = 0x84681844e7601264;

    // 0x14091fd0e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7477;

    // 0x14091fd19: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x8a;
    *(uint8_t*)0x7fff001fed7e = 0x9b;
    *(uint8_t*)0x7fff001fed7d = 0xe;
    *(uint8_t*)0x7fff001fed7c = 0xac;
    *(uint8_t*)0x7fff001fed7b = 0x9;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v7693;

    // 0x14091fdb2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7860;

    // 0x14091fddf: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v6630;

    // 0x14091fee9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75779635d99dfec7;

    // 0x14091ff1f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8284;

    // 0x14091ffe5: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xfe;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0x85;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0xe2;
    *(uint8_t*)0x7fff001feda2 = 0xe9;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v7802;

    // 0x14091fff2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8538;

    // 0x140920039: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8626;

    // 0x140920047: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xcc;
    *(uint8_t*)0x7fff001fed76 = 0xf5;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0x9a;
    *(uint8_t*)0x7fff001fed72 = 0xc;
    *(uint8_t*)0x7fff001fed71 = 0xb0;
    *(uint64_t*)0x7fff001fed70 = v8655;

    // 0x1409200ff: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t532;
    *(uint8_t*)0x7fff001fed8e = t533;
    *(uint8_t*)0x7fff001fed8d = t534;
    *(uint8_t*)0x7fff001fed8c = t535;
    *(uint8_t*)0x7fff001fed8b = t536;
    *(uint8_t*)0x7fff001fed8a = t537;
    *(uint8_t*)0x7fff001fed89 = t538;
    *(uint64_t*)0x7fff001fed88 = v8866;

    // 0x140920142: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t539;
    *(uint8_t*)0x7fff001fed86 = t540;
    *(uint8_t*)0x7fff001fed85 = t541;
    *(uint8_t*)0x7fff001fed84 = t542;
    *(uint8_t*)0x7fff001fed83 = t543;
    *(uint8_t*)0x7fff001fed82 = t544;
    *(uint8_t*)0x7fff001fed81 = t545;
    *(uint64_t*)0x7fff001fed80 = v8944;

    // 0x140920163: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t546;
    *(uint8_t*)0x7fff001fed96 = t547;
    *(uint8_t*)0x7fff001fed95 = t548;
    *(uint8_t*)0x7fff001fed94 = t549;
    *(uint8_t*)0x7fff001fed93 = t550;
    *(uint8_t*)0x7fff001fed92 = t551;
    *(uint8_t*)0x7fff001fed91 = t552;
    *(uint64_t*)0x7fff001fed90 = v8984;

    // 0x140920182: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9025;

    // 0x14092018d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xdb;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0x2a;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x26;
    *(uint8_t*)0x7fff001fed99 = 0x78;
    *(uint64_t*)0x7fff001fed98 = v9038;

    // 0x1409201aa: and edi, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1409201ac: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v9092;

    // 0x1409202cf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9418;

    // 0x1409202e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9451;

    // 0x1409202f5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9468;

    // 0x140920334: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9523;

    // 0x140920345: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x5;
    *(uint8_t*)0x7fff001fedee = 0x70;
    *(uint8_t*)0x7fff001feded = 0x89;
    *(uint8_t*)0x7fff001fedec = 0x27;
    *(uint8_t*)0x7fff001fedeb = 0x22;
    *(uint8_t*)0x7fff001fedea = 0xa4;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v9556;

    // 0x140920393: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v9668;

    // 0x140920471: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9666;

    // 0x1409204a1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10044;

    // 0x1409204c0: movzx r14d, sil
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x1409204c4: and r14d, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x140920509: or r11d, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x14092050c: cmp rsi, r8
    *(bytes<0>*)<sym> = t572;

    // 0x14092050f: adc ecx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x140920515: cmp rsi, rdx
    *(bytes<0>*)<sym> = v10160;

    // 0x140920518: sbb ecx, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x14092053a: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10269;

    // 0x140920552: or ecx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x140920554: lea r11d, [rbx + rdx]
    *(bytes<0>*)<sym> = t575;

    // 0x140920564: mov edi, edx
    *(bytes<0>*)<sym> = t575;

    // 0x140920569: and edi, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x14092056c: and esi, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x140920580: mov r9d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x140920583: and r9d, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x140920586: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t578;

    // 0x14092058a: or r15d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x14092058f: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140920596: cmp r11d, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1409205a3: and esi, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x1409205a9: sub r8d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x1409205ac: and r13d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x1409205ba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10494;

    // 0x1409205c6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t584;
    *(uint8_t*)0x7fff001fee16 = t585;
    *(uint8_t*)0x7fff001fee15 = t586;
    *(uint8_t*)0x7fff001fee14 = t587;
    *(uint8_t*)0x7fff001fee13 = t588;
    *(uint8_t*)0x7fff001fee12 = t589;
    *(uint8_t*)0x7fff001fee11 = t590;
    *(uint64_t*)0x7fff001fee10 = v10514;

    // 0x1409205cd: or r8d, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1409205d2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409205dd: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409205ef: cmp r13d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x1409205fd: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v10614;

    // 0x140920600: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v10013;

    // 0x140920604: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v10116;

    // 0x14092060e: add r15d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x140920611: neg r15d
    *(bytes<0>*)<sym> = t615;

    // 0x140920616: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x140920620: and ecx, edi
    *(bytes<0>*)<sym> = t617;

    // 0x140920622: or ecx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x140920624: add ecx, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x14092062b: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t591;

    // 0x140920631: sub eax, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x140920677: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v10815;

    // 0x1409206e0: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10938;

    // 0x140920762: mov qword ptr [r14 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v11097;

    // 0x1409207b9: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v11192;

    // 0x14040b5a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14040b5a7;

    // 0x14040b5af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x14040b5b3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t642;
    *(uint8_t*)0x7fff001feff6 = t643;
    *(uint8_t*)0x7fff001feff5 = t644;
    *(uint8_t*)0x7fff001feff4 = t645;
    *(uint8_t*)0x7fff001feff3 = t646;
    *(uint8_t*)0x7fff001feff2 = t647;
    *(uint8_t*)0x7fff001feff1 = t648;
    *(uint64_t*)0x7fff001feff0 = v11449;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t649;
    *(uint8_t*)0x7fff001fefee = t650;
    *(uint8_t*)0x7fff001fefed = t651;
    *(uint8_t*)0x7fff001fefec = t652;
    *(uint8_t*)0x7fff001fefeb = t653;
    *(uint8_t*)0x7fff001fefea = t654;
    *(uint8_t*)0x7fff001fefe9 = t655;
    *(uint64_t*)0x7fff001fefe8 = v11457;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t656;
    *(uint8_t*)0x7fff001fefe6 = t657;
    *(uint8_t*)0x7fff001fefe5 = t658;
    *(uint8_t*)0x7fff001fefe4 = t659;
    *(uint8_t*)0x7fff001fefe3 = t660;
    *(uint8_t*)0x7fff001fefe2 = t661;
    *(uint8_t*)0x7fff001fefe1 = t662;
    *(uint64_t*)0x7fff001fefe0 = v11489;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v11487;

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
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;
```
