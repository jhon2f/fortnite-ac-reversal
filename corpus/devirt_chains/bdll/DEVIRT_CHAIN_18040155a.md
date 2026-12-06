# Devirtualized pseudocode — chain bdll_18040155a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040155a` |
| seed | `0x1e071e5dc5da1dda` |
| insns_emulated | `3648` |
| expected_insns | `916` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b3955` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 914 |
| raw mem_writes | 6342 |
| stmts after lifting | 2088 |
| constant-only writes before fold | 931 |
| constant-only writes after fold  | 931 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 439 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b3957
```

## CSE common sub-expressions

```
    t1 = (v2866 & v2864)
    t2 = (v2875 + v2849)
    t3 = (v2885 >> 0x21)
    t4 = (v2877 & v2864)
    t5 = (v2903 >> 0x3)
    t6 = zext<?>(v2920)
    t7 = zext<?>(v2923)
    t8 = (v2924 << 0x21)
    t9 = (v2943 ^ v2939)
   t10 = (v2945 * v2939)
   t11 = (v2956 >> 0x3c)
   t12 = (v2965 >> 0x20)
   t13 = (v2967 >> (zext<64>(extract<7:0>(v2958)) & 0x3f))
   t14 = (v2932 | v2896)
   t15 = (v2974 ^ v2952)
   t16 = (v2988 * v2939)
   t17 = (v3001 ^ v2999)
   t18 = (v3003 * v2999)
   t19 = (v3014 >> 0x3c)
   t20 = (v3023 >> 0x20)
   t21 = (v3025 >> (zext<64>(extract<7:0>(v3016)) & 0x3f))
   t22 = (v3032 ^ v3010)
   t23 = (v3039 * v2999)
   t24 = (v2995 ^ v3046)
   t25 = (v3057 ^ v3050)
   t26 = (v3068 ^ v3066)
   t27 = (v3072 * v3066)
   t28 = (v3083 >> 0x3c)
   t29 = (v3092 >> 0x20)
   t30 = (v3094 >> (zext<64>(extract<7:0>(v3085)) & 0x3f))
   t31 = (v3101 ^ v3079)
   t32 = (v3108 * v3066)
   t33 = (v3115 ^ v3046)
   t34 = (v3139 ^ v3119)
   t35 = (v3148 - v2981)
   t36 = (v2981 - v3158)
   t37 = (v3141 | v3059)
   t38 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t39 = (v3197 ^ v3195)
   t40 = (v3201 * v3195)
   t41 = (v3212 >> 0x3c)
   t42 = (v3221 >> 0x20)
   t43 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t44 = (v3230 ^ v3208)
   t45 = (v3237 * v3195)
   t46 = (v3244 ^ v3126)
   t47 = (v3255 ^ v3248)
   t48 = concat(0x0, ((v3262 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3279)
   t50 = (v3300 >> 0x21)
   t51 = -(v3309)
   t52 = (v3311 & v2864)
   t53 = (v3326 - v3298)
   t54 = (v3347 & v2864)
   t55 = zext<?>(v3366)
   t56 = zext<?>(v3369)
   t57 = zext<?>(v3386)
   t58 = zext<?>(v3395)
   t59 = (v3328 + v3404)
   t60 = (v3406 & v3356)
   t61 = zext<?>(v3431)
   t62 = zext<?>(v3440)
   t63 = zext<?>(v3448)
   t64 = -(v3456)
   t65 = (v3458 & v3356)
   t66 = (v3298 - v3199)
   t67 = (v3484 & v3356)
   t68 = concat(0x0, (((~(v3530) & ~(v3534)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v3557)
   t70 = zext<?>(v3566)
   t71 = zext<?>(v3586)
   t72 = zext<?>(v3602)
   t73 = zext<?>(v3610)
   t74 = concat(extract<63:8>(v3618), (extract<7:0>(v3610) & extract<7:0>(v3448)))
   t75 = concat(extract<63:8>(v3618), ((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448)))
   t76 = (v3396 << 0x21)
   t77 = (v3634 | v3349)
   t78 = (v3650 ^ v3648)
   t79 = (v3652 * v3648)
   t80 = (v3663 >> 0x3c)
   t81 = (v3672 >> 0x20)
   t82 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t83 = (v3690 ^ v3688)
   t84 = (v3692 * v3688)
   t85 = (v3703 >> 0x3c)
   t86 = (v3712 >> 0x20)
   t87 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t88 = (v3681 ^ v3659)
   t89 = (v3728 * v3648)
   t90 = (v3721 ^ v3699)
   t91 = (v3739 * v3688)
   t92 = (v3735 ^ v3746)
   t93 = (v3757 ^ v3750)
   t94 = (v3768 ^ v3766)
   t95 = (v3770 * v3766)
   t96 = (v3781 >> 0x3c)
   t97 = (v3790 >> 0x20)
   t98 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t99 = (v3799 ^ v3777)
  t100 = (v3806 * v3766)
  t101 = (v3813 ^ v3746)
  t102 = (v3824 ^ v3817)
  t103 = (v3826 | v3759)
  t104 = (v3641 ^ v3840)
  t105 = (v3842 * v3840)
  t106 = (v3853 >> 0x3c)
  t107 = (v3862 >> 0x20)
  t108 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
  t109 = (v3871 ^ v3849)
  t110 = (v3878 * v3840)
  t111 = (v3885 ^ v3746)
  t112 = (v3896 ^ v3889)
  t113 = (v3898 | v3833)
  t114 = concat(extract<63:8>(v3618), ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448))))
  t115 = concat(extract<63:8>(v3905), ((v3910 == 0) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v3905), (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448)))))
  t117 = concat(extract<63:8>(v3611), (extract<7:0>(v3610) & (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448))))))
  t118 = concat(extract<63:8>(v3611), ((extract<7:0>(v3610) & (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448))))) ^ (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448))))))
  t119 = zext<?>(v3938)
  t120 = (v3952 | v3280)
  t121 = (v3954 * v3150)
  t122 = (v4007 + v3160)
  t123 = concat(extract<63:8>(v3817), 0x1)
  t124 = (v4600 ^ v4598)
  t125 = (v4602 * v4598)
  t126 = (v4613 >> 0x3c)
  t127 = (v4622 >> 0x20)
  t128 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
  t129 = (v4631 ^ v4609)
  t130 = (v4653 * v4598)
  t131 = (v4666 ^ v4664)
  t132 = (v4668 * v4664)
  t133 = (v4679 >> 0x3c)
  t134 = (v4688 >> 0x20)
  t135 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
  t136 = (v4706 ^ v4704)
  t137 = (v4708 * v4704)
  t138 = (v4719 >> 0x3c)
  t139 = (v4728 >> 0x20)
  t140 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
  t141 = (v4697 ^ v4675)
  t142 = (v4744 * v4664)
  t143 = (v4751 ^ v4660)
  t144 = (v4762 ^ v4755)
  t145 = (v4737 ^ v4715)
  t146 = (v4771 * v4704)
  t147 = (v4778 ^ v4660)
  t148 = (v4789 ^ v4782)
  t149 = (v4791 | v4764)
  t150 = concat(0x0, ((v4915 == 1) ? 0x1 : 0x0))
  t151 = (v4921 ^ v4919)
  t152 = (v4923 * v4919)
  t153 = (v4934 >> 0x3c)
  t154 = (v4943 >> 0x20)
  t155 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
  t156 = (v4952 ^ v4930)
  t157 = (v4959 * v4919)
  t158 = (v4966 ^ v4660)
  t159 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v4991)
  t161 = (v5014 ^ v5012)
  t162 = (v5027 * v5012)
  t163 = (v5038 >> 0x3c)
  t164 = (v5047 >> 0x20)
  t165 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
  t166 = (v5056 ^ v5034)
  t167 = (v3199 ^ v5072)
  t168 = (v5074 * v5072)
  t169 = (v5085 >> 0x3c)
  t170 = (v5094 >> 0x20)
  t171 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
  t172 = (v5070 * v5012)
  t173 = (v5110 ^ v4660)
  t174 = (v5103 ^ v5081)
  t175 = (v5132 * v5072)
  t176 = (v5139 ^ v3046)
  t177 = (v5169 + v5114)
  t178 = (v5171 + v5165)
  t179 = (v5179 * v4999)
  t180 = concat(extract<63:8>(v5215), 0x0)
  t181 = (v5165 - v5187)
  t182 = (v5263 + v5255)
  t183 = (v5255 + v5143)
  t184 = (v5287 + v5279)
  t185 = (v5303 ^ v5301)
  t186 = (v5305 * v5301)
  t187 = (v5316 >> 0x3c)
  t188 = (v5325 >> 0x20)
  t189 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
  t190 = (v5343 ^ v5341)
  t191 = (v5345 * v5341)
  t192 = (v5356 >> 0x3c)
  t193 = (v5365 >> 0x20)
  t194 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
  t195 = (v5334 ^ v5312)
  t196 = (v5381 * v5301)
  t197 = (v5374 ^ v5352)
  t198 = (v5392 * v5341)
  t199 = (v5399 ^ v5388)
  t200 = (v5410 ^ v5403)
  t201 = (v5421 ^ v5419)
  t202 = (v5423 * v5419)
  t203 = (v5434 >> 0x3c)
  t204 = (v5443 >> 0x20)
  t205 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
  t206 = (v5452 ^ v5430)
  t207 = (v5459 * v5419)
  t208 = (v5466 ^ v5388)
  t209 = (v5477 ^ v5470)
  t210 = (v5479 | v5412)
  t211 = concat(extract<63:8>(v5312), ((v5515 == 1) ? 0x1 : 0x0))
  t212 = (v5532 ^ v5519)
  t213 = (v5534 * v5519)
  t214 = (v5545 >> 0x3c)
  t215 = (v5554 >> 0x20)
  t216 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
  t217 = concat(extract<63:8>(v5312), 0x0)
  t218 = (v5563 ^ v5541)
  t219 = (v5577 * v5519)
  t220 = (v5584 ^ v5388)
  t221 = concat(0x0, ((v5610 == 1) ? 0x1 : 0x0))
  t222 = (v5299 ^ v5616)
  t223 = (v5618 * v5616)
  t224 = (v5629 >> 0x3c)
  t225 = (v5638 >> 0x20)
  t226 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t227 = (v5647 ^ v5625)
  t228 = (v5663 * v5616)
  t229 = (v5670 ^ v5388)
  t230 = (v5674 + v5255)
  t231 = (v5705 + v5697)
  t232 = (v5730 + v5187)
  t233 = (v5762 + v5754)
  t234 = (v5784 | v3175)
  t235 = concat(extract<63:8>(v5786), ((v5791 == 0) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v5786), (((v5791 == 0) ? 0x1 : 0x0) | 0x1))
  t237 = zext<?>(v5803)
  t238 = (v5826 * v5806)
  t239 = (v5832 + v5828)
  t240 = (v5900 + v5776)
  t241 = -(v5968)
  t242 = (v5984 >> 0x3)
  t243 = (v5993 - v5968)
  t244 = -(v5857)
  t245 = zext<?>(v6192)
  t246 = (v6195 | v6067)
  t247 = (v6067 + v6193)
  t248 = -(v6197)
  t249 = (v6193 + v6212)
  t250 = (v6220 + 0x1ff)
  t251 = concat(0x0, (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0))
  t252 = (v6222 & v6127)
  t253 = zext<?>(v6264)
  t254 = (v6265 << 0x21)
  t255 = (v6247 - v5857)
  t256 = (v6280 + v6273)
  t257 = (v5859 - v6190)
  t258 = (v6369 * v6359)
  t259 = (v6375 - v6371)
  t260 = (v6359 - v6371)
  t261 = (v6371 + v6357)
  t262 = (v6412 ^ v5887)
  t263 = (v6377 + v6431)
  t264 = (v6491 - v6493)
  t265 = (v6495 * v6367)
  t266 = (v6503 + v6493)
  t267 = (v6515 + 0x27)
  t268 = (v6517 & v6254)
  t269 = zext<?>(v6544)
  t270 = (v6545 << 0x21)
  t271 = (v6553 | v6525)
  t272 = (v6567 << 0x21)
  t273 = (v6569 | v6532)
  t274 = (v6583 * v6489)
  t275 = (v6589 - v6507)
  t276 = (v6605 - v6507)
  t277 = (v6585 - v6507)
  t278 = (v6560 - v6705)
  t279 = (v6719 - v6705)
  t280 = -(v6788)
  t281 = (v5986 - v6788)
  t282 = (v6854 ^ v6852)
  t283 = (v6856 * v6852)
  t284 = (v6867 >> 0x3c)
  t285 = (v6876 >> 0x20)
  t286 = (v6878 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t287 = (v6885 ^ v6863)
  t288 = (v6911 * v6852)
  t289 = (v6357 ^ v6922)
  t290 = (v6924 * v6922)
  t291 = (v6935 >> 0x3c)
  t292 = (v6944 >> 0x20)
  t293 = (v6946 >> (zext<64>(extract<7:0>(v6937)) & 0x3f))
  t294 = (v6953 ^ v6931)
  t295 = (v6960 * v6922)
  t296 = (v6967 ^ v6918)
  t297 = (v6978 ^ v6971)
  t298 = (v6431 - v6987)
  t299 = (v7011 * v6980)
  t300 = (v7013 - v7003)
  t301 = (v7025 + v7017)
  t302 = (v6980 - v7003)
  t303 = (v7057 + v7049)
  t304 = concat(extract<63:8>(v7081), 0x1)
  t305 = concat(extract<63:8>(v7133), ~(v3937))
  t306 = concat(extract<63:8>(v7133), (~(v3937) | 0x1))
  t307 = concat(extract<63:8>(v7133), ((~(v3937) | 0x1) & 0xbb))
  t308 = zext<?>(v7152)
  t309 = zext<?>(v7155)
  t310 = (v7163 * v7112)
  t311 = (v7170 + v6412)
  t312 = (v7197 + v5143)
  t313 = (v7242 + v5114)
  t314 = (v7297 * v4992)
  t315 = (v7291 - v7305)
  t316 = (v7309 + v7317)
  t317 = (v7333 + v7325)
  t318 = (v7347 + v7317)
  t319 = (v7305 + v7287)
  t320 = (v7399 + v7391)
  t321 = (v7401 + v5908)
  t322 = (v7593 * v7591)
  t323 = (v7599 >> 0x20)
  t324 = (v7608 >> 0x3c)
  t325 = (v7601 >> (zext<64>(extract<7:0>(v7610)) & 0x3f))
  t326 = (v7617 ^ v7595)
  t327 = (v7626 * v7591)
  t328 = (v7633 ^ v7589)
  t329 = (v7644 * v7637)
  t330 = -(v7646)
  t331 = (v7662 * v7637)
  t332 = -(v7664)
  t333 = (v7680 * v7637)
  t334 = -(v7682)
  t335 = (v7698 * v7637)
  t336 = (v7704 ^ v7589)
  t337 = (v7706 ^ v7700)
  t338 = (v7720 * v7637)
  t339 = (v7726 - v7722)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = (extract<31:0>(v2905) - 0x3fffffff)
  t425 = extract<31:0>(v2889)
  t426 = ((v2920 + 0xffffffff) + zext<?>(v2914))
  t427 = extract<63:56>(v3046)
  t428 = extract<55:48>(v3046)
  t429 = extract<47:40>(v3046)
  t430 = extract<39:32>(v3046)
  t431 = extract<31:24>(v3046)
  t432 = extract<23:16>(v3046)
  t433 = extract<15:8>(v3046)
  t434 = extract<63:56>(v3175)
  t435 = extract<55:48>(v3175)
  t436 = extract<47:40>(v3175)
  t437 = extract<39:32>(v3175)
  t438 = extract<31:24>(v3175)
  t439 = extract<23:16>(v3175)
  t440 = extract<15:8>(v3175)
  t441 = extract<63:56>(v3257)
  t442 = extract<55:48>(v3257)
  t443 = extract<47:40>(v3257)
  t444 = extract<39:32>(v3257)
  t445 = extract<31:24>(v3257)
  t446 = extract<23:16>(v3257)
  t447 = extract<15:8>(v3257)
  t448 = (extract<31:0>(v3277) & extract<31:0>(v3193))
  t449 = extract<63:56>(v3280)
  t450 = extract<55:48>(v3280)
  t451 = extract<47:40>(v3280)
  t452 = extract<39:32>(v3280)
  t453 = extract<31:24>(v3279)
  t454 = extract<23:16>(v3279)
  t455 = extract<15:8>(v3279)
  t456 = extract<63:56>(v3298)
  t457 = extract<55:48>(v3298)
  t458 = extract<47:40>(v3298)
  t459 = extract<39:32>(v3298)
  t460 = extract<31:24>(v3298)
  t461 = extract<23:16>(v3298)
  t462 = extract<15:8>(v3298)
  t463 = (v3349 - v2868)
  t464 = (v3366 + zext<?>(v3360))
  t465 = (v3319 - 0x1)
  t466 = ((v3369 + 0xffffffff) + zext<?>(v3380))
  t467 = (v3386 - extract<31:0>(v3302))
  t468 = (v3414 - v3404)
  t469 = (v3395 + zext<?>(v3423))
  t470 = (v3431 >> 0x1e)
  t471 = (v3440 & 0x1)
  t472 = extract<63:56>(v3458)
  t473 = extract<55:48>(v3458)
  t474 = extract<47:40>(v3458)
  t475 = extract<39:32>(v3458)
  t476 = extract<31:24>(v3458)
  t477 = extract<23:16>(v3458)
  t478 = extract<15:8>(v3458)
  t479 = extract<63:56>(v3484)
  t480 = extract<55:48>(v3484)
  t481 = extract<47:40>(v3484)
  t482 = extract<39:32>(v3484)
  t483 = extract<31:24>(v3484)
  t484 = extract<23:16>(v3484)
  t485 = extract<15:8>(v3484)
  t486 = extract<63:56>(v3503)
  t487 = extract<55:48>(v3503)
  t488 = extract<47:40>(v3503)
  t489 = extract<39:32>(v3503)
  t490 = extract<31:24>(v3503)
  t491 = extract<23:16>(v3503)
  t492 = extract<15:8>(v3503)
  t493 = (v3477 - v3503)
  t494 = (v3477 - 0x1)
  t495 = ((extract<31:0>(v3302) + 0xffffffff) + zext<?>(v3551))
  t496 = (v3557 - extract<31:0>(v2889))
  t497 = extract<63:56>(v3567)
  t498 = extract<55:48>(v3567)
  t499 = extract<47:40>(v3567)
  t500 = extract<39:32>(v3567)
  t501 = extract<31:24>(v3566)
  t502 = extract<23:16>(v3566)
  t503 = extract<15:8>(v3566)
  t504 = extract<31:0>((v3567 + v3536))
  t505 = extract<63:56>(v3587)
  t506 = extract<55:48>(v3587)
  t507 = extract<47:40>(v3587)
  t508 = extract<39:32>(v3587)
  t509 = extract<31:24>((v3567 + v3536))
  t510 = extract<23:16>((v3567 + v3536))
  t511 = extract<15:8>((v3567 + v3536))
  t512 = (v3586 >> 0x1e)
  t513 = (v3602 & 0x1)
  t514 = ((extract<7:0>(v3610) & (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448))))) ^ (((v3910 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3610) & extract<7:0>(v3448)) ^ extract<7:0>(v3448)))))
  t515 = zext<?>(v3937)
  t516 = extract<63:56>(v3939)
  t517 = extract<55:48>(v3939)
  t518 = extract<47:40>(v3939)
  t519 = extract<39:32>(v3939)
  t520 = extract<31:24>(v3938)
  t521 = extract<23:16>(v3938)
  t522 = extract<15:8>(v3938)
  t523 = (v4970 - v4977)
  t524 = (extract<31:0>(v4989) & extract<31:0>(v4917))
  t525 = extract<63:56>(v4992)
  t526 = extract<55:48>(v4992)
  t527 = extract<47:40>(v4992)
  t528 = extract<39:32>(v4992)
  t529 = extract<31:24>(v4991)
  t530 = extract<23:16>(v4991)
  t531 = extract<15:8>(v4991)
  t532 = extract<63:56>(v3199)
  t533 = extract<55:48>(v3199)
  t534 = extract<47:40>(v3199)
  t535 = extract<39:32>(v3199)
  t536 = extract<31:24>(v3199)
  t537 = extract<23:16>(v3199)
  t538 = extract<15:8>(v3199)
  t539 = extract<63:56>(v5114)
  t540 = extract<55:48>(v5114)
  t541 = extract<47:40>(v5114)
  t542 = extract<39:32>(v5114)
  t543 = extract<31:24>(v5114)
  t544 = extract<23:16>(v5114)
  t545 = extract<15:8>(v5114)
  t546 = extract<63:56>(v5143)
  t547 = extract<55:48>(v5143)
  t548 = extract<47:40>(v5143)
  t549 = extract<39:32>(v5143)
  t550 = extract<31:24>(v5143)
  t551 = extract<23:16>(v5143)
  t552 = extract<15:8>(v5143)
  t553 = extract<63:56>(v5299)
  t554 = extract<55:48>(v5299)
  t555 = extract<47:40>(v5299)
  t556 = extract<39:32>(v5299)
  t557 = extract<31:24>(v5299)
  t558 = extract<23:16>(v5299)
  t559 = extract<15:8>(v5299)
  t560 = (v5588 - v5595)
  t561 = (((v5791 == 0) ? 0x1 : 0x0) | 0x1)
  t562 = zext<?>(v5802)
  t563 = extract<63:56>(v5861)
  t564 = extract<55:48>(v5861)
  t565 = extract<47:40>(v5861)
  t566 = extract<39:32>(v5861)
  t567 = extract<31:24>(v5861)
  t568 = extract<23:16>(v5861)
  t569 = extract<15:8>(v5861)
  t570 = extract<63:56>(v5887)
  t571 = extract<55:48>(v5887)
  t572 = extract<47:40>(v5887)
  t573 = extract<39:32>(v5887)
  t574 = extract<31:24>(v5887)
  t575 = extract<23:16>(v5887)
  t576 = extract<15:8>(v5887)
  t577 = extract<63:56>(v5908)
  t578 = extract<55:48>(v5908)
  t579 = extract<47:40>(v5908)
  t580 = extract<39:32>(v5908)
  t581 = extract<31:24>(v5908)
  t582 = extract<23:16>(v5908)
  t583 = extract<15:8>(v5908)
  t584 = extract<63:56>(v5776)
  t585 = extract<55:48>(v5776)
  t586 = extract<47:40>(v5776)
  t587 = extract<39:32>(v5776)
  t588 = extract<31:24>(v5776)
  t589 = extract<23:16>(v5776)
  t590 = extract<15:8>(v5776)
  t591 = extract<63:56>(v6057)
  t592 = extract<55:48>(v6057)
  t593 = extract<47:40>(v6057)
  t594 = extract<39:32>(v6057)
  t595 = extract<31:24>(v6057)
  t596 = extract<23:16>(v6057)
  t597 = extract<15:8>(v6057)
  t598 = extract<31:0>(v6190)
  t599 = (v6193 - v6204)
  t600 = (v6204 - v6247)
  t601 = (extract<31:0>(v6245) - zext<?>(v6258))
  t602 = extract<63:56>(v6338)
  t603 = extract<55:48>(v6338)
  t604 = extract<47:40>(v6338)
  t605 = extract<39:32>(v6338)
  t606 = extract<31:24>(v6338)
  t607 = extract<23:16>(v6338)
  t608 = extract<15:8>(v6338)
  t609 = extract<63:56>(v6470)
  t610 = extract<55:48>(v6470)
  t611 = extract<47:40>(v6470)
  t612 = extract<39:32>(v6470)
  t613 = extract<31:24>(v6470)
  t614 = extract<23:16>(v6470)
  t615 = extract<15:8>(v6470)
  t616 = (v6525 - v6532)
  t617 = ((v3566 + concat(v3543, v3544, v3545, v3546)) + zext<?>(v6536))
  t618 = extract<63:56>(v6673)
  t619 = extract<55:48>(v6673)
  t620 = extract<47:40>(v6673)
  t621 = extract<39:32>(v6673)
  t622 = extract<31:24>(v6673)
  t623 = extract<23:16>(v6673)
  t624 = extract<15:8>(v6673)
  t625 = extract<63:56>(v6769)
  t626 = extract<55:48>(v6769)
  t627 = extract<47:40>(v6769)
  t628 = extract<39:32>(v6769)
  t629 = extract<31:24>(v6769)
  t630 = extract<23:16>(v6769)
  t631 = extract<15:8>(v6769)
  t632 = extract<63:56>(v6892)
  t633 = extract<55:48>(v6892)
  t634 = extract<47:40>(v6892)
  t635 = extract<39:32>(v6892)
  t636 = extract<31:24>(v6892)
  t637 = extract<23:16>(v6892)
  t638 = extract<15:8>(v6892)
  t639 = extract<63:56>(v7081)
  t640 = extract<55:48>(v7081)
  t641 = extract<47:40>(v7081)
  t642 = extract<39:32>(v7081)
  t643 = extract<31:24>(v7081)
  t644 = extract<23:16>(v7081)
  t645 = extract<15:8>(v7081)
  t646 = ((~(v3937) | 0x1) & 0xbb)
  t647 = zext<?>(v7151)
  t648 = (v7152 & 0x1)
  t649 = extract<63:56>(v7174)
  t650 = extract<55:48>(v7174)
  t651 = extract<47:40>(v7174)
  t652 = extract<39:32>(v7174)
  t653 = extract<31:24>(v7174)
  t654 = extract<23:16>(v7174)
  t655 = extract<15:8>(v7174)
  t656 = extract<63:56>(v7250)
  t657 = extract<55:48>(v7250)
  t658 = extract<47:40>(v7250)
  t659 = extract<39:32>(v7250)
  t660 = extract<31:24>(v7250)
  t661 = extract<23:16>(v7250)
  t662 = extract<15:8>(v7250)
  t663 = extract<63:56>(v7465)
  t664 = extract<55:48>(v7465)
  t665 = extract<47:40>(v7465)
  t666 = extract<39:32>(v7465)
  t667 = extract<31:24>(v7465)
  t668 = extract<23:16>(v7465)
  t669 = extract<15:8>(v7465)
  t670 = extract<63:56>(v7469)
  t671 = extract<55:48>(v7469)
  t672 = extract<47:40>(v7469)
  t673 = extract<39:32>(v7469)
  t674 = extract<31:24>(v7469)
  t675 = extract<23:16>(v7469)
  t676 = extract<15:8>(v7469)
  t677 = extract<63:56>(v7485)
  t678 = extract<55:48>(v7485)
  t679 = extract<47:40>(v7485)
  t680 = extract<39:32>(v7485)
  t681 = extract<31:24>(v7485)
  t682 = extract<23:16>(v7485)
  t683 = extract<15:8>(v7485)
  t684 = extract<63:56>(v7443)
  t685 = extract<55:48>(v7443)
  t686 = extract<47:40>(v7443)
  t687 = extract<39:32>(v7443)
  t688 = extract<31:24>(v7443)
  t689 = extract<23:16>(v7443)
  t690 = extract<15:8>(v7443)
  t691 = extract<63:56>(v7477)
  t692 = extract<55:48>(v7477)
  t693 = extract<47:40>(v7477)
  t694 = extract<39:32>(v7477)
  t695 = extract<31:24>(v7477)
  t696 = extract<23:16>(v7477)
  t697 = extract<15:8>(v7477)
  t698 = extract<7:0>(v7722)
  t699 = (0x2 * extract<7:0>(v7722))
  t700 = (0x3 * extract<7:0>(v7722))
  t701 = (0x4 * extract<7:0>(v7722))
  t702 = (0x5 * extract<7:0>(v7722))
  t703 = (0x6 * extract<7:0>(v7722))
  t704 = (0x7 * extract<7:0>(v7722))
  t705 = (0x8 * extract<7:0>(v7722))
  t706 = (0x9 * extract<7:0>(v7722))
  t707 = (0xa * extract<7:0>(v7722))
  t708 = (0xb * extract<7:0>(v7722))
  t709 = (0xc * extract<7:0>(v7722))
  t710 = (0xd * extract<7:0>(v7722))
  t711 = (0xe * extract<7:0>(v7722))
  t712 = (0xf * extract<7:0>(v7722))
  t713 = (0x10 * extract<7:0>(v7722))
  t714 = (0x11 * extract<7:0>(v7722))
  t715 = (0x12 * extract<7:0>(v7722))
  t716 = (0x13 * extract<7:0>(v7722))
  t717 = (0x14 * extract<7:0>(v7722))
  t718 = (0x15 * extract<7:0>(v7722))
  t719 = (0x16 * extract<7:0>(v7722))
  t720 = (0x17 * extract<7:0>(v7722))
  t721 = (0x18 * extract<7:0>(v7722))
  t722 = (0x19 * extract<7:0>(v7722))
  t723 = (0x1a * extract<7:0>(v7722))
  t724 = (0x1b * extract<7:0>(v7722))
  t725 = (0x1c * extract<7:0>(v7722))
  t726 = (0x1d * extract<7:0>(v7722))
  t727 = (0x1e * extract<7:0>(v7722))
  t728 = (0x1f * extract<7:0>(v7722))
  t729 = (0x20 * extract<7:0>(v7722))
  t730 = (0x21 * extract<7:0>(v7722))
  t731 = (0x22 * extract<7:0>(v7722))
  t732 = (0x23 * extract<7:0>(v7722))
  t733 = (0x24 * extract<7:0>(v7722))
  t734 = (0x25 * extract<7:0>(v7722))
  t735 = (0x26 * extract<7:0>(v7722))
  t736 = (0x27 * extract<7:0>(v7722))
  t737 = (0x28 * extract<7:0>(v7722))
  t738 = (0x29 * extract<7:0>(v7722))
  t739 = (0x2a * extract<7:0>(v7722))
  t740 = (0x2b * extract<7:0>(v7722))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811e514e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813b3fec: mov rbp, rsp
    rbp = v2770;

    // 0x1813b3ff6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1813b4029: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813b402e: mov r13, r12
    r13 = v2673;

    // 0x1813b403f: mov rdi, rax
    rdi = v2849;

    // 0x1813b4042: and rdi, r8
    rdi = t1;

    // 0x1813b404f: add rdx, rax
    rdx = t2;

    // 0x1813b4052: mov r15, rax
    r15 = v2849;

    // 0x1813b4055: mov rcx, rax
    rcx = v2849;

    // 0x1813b4058: shr r15, 0x21
    r15 = t3;

    // 0x1813b405c: and rdx, r8
    rdx = t4;

    // 0x1813b405f: mov rax, rdx
    rax = v2896;

    // 0x1813b4062: shr rax, 3
    rax = t5;

    // 0x1813b406b: mov r11d, r15d
    r11 = t6;

    // 0x1813b406e: adc r11d, -1
    r11 = t7;

    // 0x1813b4072: shl r11, 0x21
    r11 = t8;

    // 0x1813b4080: mov rax, rcx
    rax = v2887;

    // 0x1813b4083: mov r10, rcx
    r10 = v2887;

    // 0x1813b4086: xor r10, r9
    r10 = t9;

    // 0x1813b4089: imul r10, r9
    r10 = t10;

    // 0x1813b408d: mov rcx, r10
    rcx = v2952;

    // 0x1813b4090: shr rcx, 0x3c
    rcx = t11;

    // 0x1813b4094: mov rsi, r10
    rsi = v2952;

    // 0x1813b4097: shr rsi, 0x20
    rsi = t12;

    // 0x1813b409b: shr rsi, cl
    rsi = t13;

    // 0x1813b409e: or r11, rdx
    r11 = t14;

    // 0x1813b40a1: xor rsi, r10
    rsi = t15;

    // 0x1813b40a4: imul rsi, r9
    rsi = t16;

    // 0x1813b40b2: mov r10, rax
    r10 = v2941;

    // 0x1813b40b5: xor r10, r9
    r10 = t17;

    // 0x1813b40b8: imul r10, r9
    r10 = t18;

    // 0x1813b40bc: mov rcx, r10
    rcx = v3010;

    // 0x1813b40bf: shr rcx, 0x3c
    rcx = t19;

    // 0x1813b40c3: mov rdx, r10
    rdx = v3010;

    // 0x1813b40c6: shr rdx, 0x20
    rdx = t20;

    // 0x1813b40ca: shr rdx, cl
    rdx = t21;

    // 0x1813b40cd: xor rdx, r10
    rdx = t22;

    // 0x1813b40d0: imul rdx, r9
    rdx = t23;

    // 0x1813b40d4: xor rsi, rdx
    rsi = t24;

    // 0x1813b40e1: xor r9, rsi
    r9 = t25;

    // 0x1813b40ee: mov r10, rax
    r10 = v2941;

    // 0x1813b40f1: mov r14, rax
    r14 = v2941;

    // 0x1813b40f4: xor r10, rsi
    r10 = t26;

    // 0x1813b40f7: imul r10, rsi
    r10 = t27;

    // 0x1813b40fb: mov rcx, r10
    rcx = v3079;

    // 0x1813b40fe: shr rcx, 0x3c
    rcx = t28;

    // 0x1813b4102: mov rbx, r10
    rbx = v3079;

    // 0x1813b4105: shr rbx, 0x20
    rbx = t29;

    // 0x1813b4109: shr rbx, cl
    rbx = t30;

    // 0x1813b410c: xor rbx, r10
    rbx = t31;

    // 0x1813b410f: imul rbx, rsi
    rbx = t32;

    // 0x1813b4113: xor rbx, rdx
    rbx = t33;

    // 0x1813b4116: mov r12, rdx
    r12 = v3046;

    // 0x1813b4127: xor rcx, rbx
    rcx = t34;

    // 0x1813b4131: sub rsi, r11
    rsi = t35;

    // 0x1813b413b: sub r11, rax
    r11 = t36;

    // 0x1813b4140: or rcx, r9
    rcx = t37;

    // 0x1813b4147: sete bl
    rbx = t38;

    // 0x1813b4154: mov r10, r14
    r10 = v3070;

    // 0x1813b4157: mov rdx, r14
    rdx = v3070;

    // 0x1813b415a: xor r10, r9
    r10 = t39;

    // 0x1813b415d: imul r10, r9
    r10 = t40;

    // 0x1813b4161: mov rcx, r10
    rcx = v3208;

    // 0x1813b4164: shr rcx, 0x3c
    rcx = t41;

    // 0x1813b4168: mov r14, r10
    r14 = v3208;

    // 0x1813b416b: shr r14, 0x20
    r14 = t42;

    // 0x1813b416f: shr r14, cl
    r14 = t43;

    // 0x1813b4172: xor r14, r10
    r14 = t44;

    // 0x1813b4175: imul r14, r9
    r14 = t45;

    // 0x1813b4179: xor r14, r12
    r14 = t46;

    // 0x1813b4186: xor rax, r14
    rax = t47;

    // 0x1813b4193: sete r12b
    r12 = t48;

    // 0x1813b4197: and r12d, ebx
    r12 = t49;

    // 0x1813b419e: mov rax, qword ptr [r13 + 0xb8]
    rax = v2054;

    // 0x1813b41a5: mov rbx, rax
    rbx = v3298;

    // 0x1813b41a8: shr rbx, 0x21
    rbx = t50;

    // 0x1813b41ac: mov r9, rax
    r9 = v3298;

    // 0x1813b41af: neg r9
    r9 = t51;

    // 0x1813b41b2: and r9, r8
    r9 = t52;

    // 0x1813b41b5: mov r10, rdx
    r10 = v3199;

    // 0x1813b41b8: sub r10, rax
    r10 = t53;

    // 0x1813b41c2: mov rcx, r10
    rcx = v3328;

    // 0x1813b41c5: and rcx, r8
    rcx = t54;

    // 0x1813b41c8: mov r14, r8
    r14 = v2864;

    // 0x1813b41ce: mov r8d, r15d
    r8 = t55;

    // 0x1813b41d1: adc r8d, 0
    r8 = t56;

    // 0x1813b41d9: adc r8d, -1
    r8 = t57;

    // 0x1813b41dd: sub r8d, ebx
    r8 = t58;

    // 0x1813b41e6: add r10, r9
    r10 = t59;

    // 0x1813b41e9: and r10, r14
    r10 = t60;

    // 0x1813b41ef: mov r9d, r8d
    r9 = t58;

    // 0x1813b41f2: adc r9d, 0
    r9 = t61;

    // 0x1813b41f6: shr r9d, 0x1e
    r9 = t62;

    // 0x1813b41fa: and r9d, 1
    r9 = t63;

    // 0x1813b41fe: mov r10, rdx
    r10 = v3199;

    // 0x1813b4201: neg r10
    r10 = t64;

    // 0x1813b4208: and r10, r14
    r10 = t65;

    // 0x1813b420b: sub rax, rdx
    rax = t66;

    // 0x1813b4215: and rax, r14
    rax = t67;

    // 0x1813b4224: seta dil
    rdi = t68;

    // 0x1813b4233: adc ebx, -1
    rbx = t69;

    // 0x1813b4236: sub ebx, r15d
    rbx = t70;

    // 0x1813b4240: lea eax, [rbx + rdi]
    rax = t71;

    // 0x1813b424a: mov ebx, eax
    rbx = t71;

    // 0x1813b424c: shr ebx, 0x1e
    rbx = t72;

    // 0x1813b424f: and ebx, 1
    rbx = t73;

    // 0x1813b4252: mov eax, ebx
    rax = t73;

    // 0x1813b4254: and al, r9b
    rax = t74;

    // 0x1813b4257: xor al, r9b
    rax = t75;

    // 0x1813b425a: shl r8, 0x21
    r8 = t76;

    // 0x1813b425e: or r8, rcx
    r8 = t77;

    // 0x1813b426b: mov r15, r8
    r15 = v3641;

    // 0x1813b426e: xor r15, r14
    r15 = t78;

    // 0x1813b4271: imul r15, r14
    r15 = t79;

    // 0x1813b4275: mov rcx, r15
    rcx = v3659;

    // 0x1813b4278: shr rcx, 0x3c
    rcx = t80;

    // 0x1813b427c: mov r9, r15
    r9 = v3659;

    // 0x1813b427f: shr r9, 0x20
    r9 = t81;

    // 0x1813b4283: shr r9, cl
    r9 = t82;

    // 0x1813b4290: mov rdi, r8
    rdi = v3641;

    // 0x1813b4293: xor rdi, r13
    rdi = t83;

    // 0x1813b4296: imul rdi, r13
    rdi = t84;

    // 0x1813b429a: mov rcx, rdi
    rcx = v3699;

    // 0x1813b429d: shr rcx, 0x3c
    rcx = t85;

    // 0x1813b42a1: mov r10, rdi
    r10 = v3699;

    // 0x1813b42a4: shr r10, 0x20
    r10 = t86;

    // 0x1813b42a8: shr r10, cl
    r10 = t87;

    // 0x1813b42ab: xor r9, r15
    r9 = t88;

    // 0x1813b42ae: imul r9, r14
    r9 = t89;

    // 0x1813b42b2: xor r10, rdi
    r10 = t90;

    // 0x1813b42b5: imul r10, r13
    r10 = t91;

    // 0x1813b42b9: xor r9, r10
    r9 = t92;

    // 0x1813b42c6: xor rdi, r9
    rdi = t93;

    // 0x1813b42d3: mov r14, r8
    r14 = v3641;

    // 0x1813b42d6: xor r14, r9
    r14 = t94;

    // 0x1813b42d9: imul r14, r9
    r14 = t95;

    // 0x1813b42dd: mov rcx, r14
    rcx = v3777;

    // 0x1813b42e0: shr rcx, 0x3c
    rcx = t96;

    // 0x1813b42e4: mov r15, r14
    r15 = v3777;

    // 0x1813b42e7: shr r15, 0x20
    r15 = t97;

    // 0x1813b42eb: shr r15, cl
    r15 = t98;

    // 0x1813b42ee: xor r15, r14
    r15 = t99;

    // 0x1813b42f1: imul r15, r9
    r15 = t100;

    // 0x1813b42f5: xor r15, r10
    r15 = t101;

    // 0x1813b4302: xor r9, r15
    r9 = t102;

    // 0x1813b4305: or r9, rdi
    r9 = t103;

    // 0x1813b4312: xor r8, rdi
    r8 = t104;

    // 0x1813b4315: imul r8, rdi
    r8 = t105;

    // 0x1813b4319: mov rcx, r8
    rcx = v3849;

    // 0x1813b431c: shr rcx, 0x3c
    rcx = t106;

    // 0x1813b4320: mov r14, r8
    r14 = v3849;

    // 0x1813b4323: shr r14, 0x20
    r14 = t107;

    // 0x1813b4327: shr r14, cl
    r14 = t108;

    // 0x1813b432a: xor r14, r8
    r14 = t109;

    // 0x1813b432d: imul r14, rdi
    r14 = t110;

    // 0x1813b4331: xor r14, r10
    r14 = t111;

    // 0x1813b433e: xor rcx, r14
    rcx = t112;

    // 0x1813b4341: or rcx, r9
    rcx = t113;

    // 0x1813b4344: not al
    rax = t114;

    // 0x1813b4346: setne cl
    rcx = t115;

    // 0x1813b4349: and cl, al
    rcx = t116;

    // 0x1813b434b: and bl, cl
    rbx = t117;

    // 0x1813b434d: xor bl, cl
    rbx = t118;

    // 0x1813b434f: movzx eax, bl
    rax = t119;

    // 0x1813b4356: mov r10, rax
    r10 = v3939;

    // 0x1813b4359: or r10, r12
    r10 = t120;

    // 0x1813b435c: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x1813b4360: mov rbx, qword ptr [rax + 0x170]
    rbx = v2411;

    // 0x1813b4373: mov r9, rdi
    r9 = v3965;

    // 0x1813b4376: xor r9, rax
    r9 = v3967;

    // 0x1813b437d: mov rcx, r9
    rcx = v3978;

    // 0x1813b4384: mov r8, r9
    r8 = v3978;

    // 0x1813b438e: imul r10, rsi
    r10 = t121;

    // 0x1813b4392: add r10, r11
    r10 = t122;

    // 0x1813b4395: mov r14, r10
    r14 = v4011;

    // 0x1813b43a9: mov r9, rdi
    r9 = v3965;

    // 0x1813b43ac: xor r9, rsi
    r9 = v4032;

    // 0x1813b43b3: mov rcx, r9
    rcx = v4043;

    // 0x1813b43ba: mov rax, r9
    rax = v4043;

    // 0x1813b43d8: mov r10, rdi
    r10 = v3965;

    // 0x1813b43db: xor r10, r9
    r10 = v4090;

    // 0x1813b43e2: mov rcx, r10
    rcx = v4101;

    // 0x1813b43e9: mov rsi, r10
    rsi = v4101;

    // 0x1813b4414: xor rdi, r8
    rdi = v4157;

    // 0x1813b441b: mov rcx, rdi
    rcx = v4166;

    // 0x1813b4422: mov r9, rdi
    r9 = v4166;

    // 0x1813b445f: setne r15b
    r15 = t123;

    // 0x1813b4463: mov rax, rbx
    rax = v3963;

    // 0x1813b4545: mov r11, rdx
    r11 = v3199;

    // 0x1813b4548: xor r11, r9
    r11 = t124;

    // 0x1813b454b: imul r11, r9
    r11 = t125;

    // 0x1813b454f: mov rcx, r11
    rcx = v4609;

    // 0x1813b4552: shr rcx, 0x3c
    rcx = t126;

    // 0x1813b4556: mov r8, r11
    r8 = v4609;

    // 0x1813b4559: shr r8, 0x20
    r8 = t127;

    // 0x1813b455d: shr r8, cl
    r8 = t128;

    // 0x1813b4566: xor r8, r11
    r8 = t129;

    // 0x1813b4569: imul r8, r9
    r8 = t130;

    // 0x1813b4577: mov r9, rdx
    r9 = v3199;

    // 0x1813b457a: xor r9, rsi
    r9 = t131;

    // 0x1813b457d: imul r9, rsi
    r9 = t132;

    // 0x1813b4581: mov rcx, r9
    rcx = v4675;

    // 0x1813b4584: shr rcx, 0x3c
    rcx = t133;

    // 0x1813b4588: mov r14, r9
    r14 = v4675;

    // 0x1813b458b: shr r14, 0x20
    r14 = t134;

    // 0x1813b458f: shr r14, cl
    r14 = t135;

    // 0x1813b459c: mov r12, rdx
    r12 = v3199;

    // 0x1813b459f: xor r12, r11
    r12 = t136;

    // 0x1813b45a2: imul r12, r11
    r12 = t137;

    // 0x1813b45a6: mov rcx, r12
    rcx = v4715;

    // 0x1813b45a9: shr rcx, 0x3c
    rcx = t138;

    // 0x1813b45ad: mov r13, r12
    r13 = v4715;

    // 0x1813b45b0: shr r13, 0x20
    r13 = t139;

    // 0x1813b45b4: shr r13, cl
    r13 = t140;

    // 0x1813b45b7: xor r14, r9
    r14 = t141;

    // 0x1813b45ba: imul r14, rsi
    r14 = t142;

    // 0x1813b45be: xor r14, r8
    r14 = t143;

    // 0x1813b45cb: xor rcx, r14
    rcx = t144;

    // 0x1813b45ce: xor r13, r12
    r13 = t145;

    // 0x1813b45d1: imul r13, r11
    r13 = t146;

    // 0x1813b45d5: xor r13, r8
    r13 = t147;

    // 0x1813b45e2: xor rsi, r13
    rsi = t148;

    // 0x1813b4622: imul r15, r9
    r15 = v4886;

    // 0x1813b462f: or rsi, rcx
    rsi = t149;

    // 0x1813b4632: sete al
    rax = t150;

    // 0x1813b463f: mov r10, rdx
    r10 = v3199;

    // 0x1813b4642: xor r10, rsi
    r10 = t151;

    // 0x1813b4645: imul r10, rsi
    r10 = t152;

    // 0x1813b4649: mov rcx, r10
    rcx = v4930;

    // 0x1813b464c: shr rcx, 0x3c
    rcx = t153;

    // 0x1813b4650: mov r11, r10
    r11 = v4930;

    // 0x1813b4653: shr r11, 0x20
    r11 = t154;

    // 0x1813b4657: shr r11, cl
    r11 = t155;

    // 0x1813b465a: xor r11, r10
    r11 = t156;

    // 0x1813b465d: imul r11, rsi
    r11 = t157;

    // 0x1813b4661: xor r11, r8
    r11 = t158;

    // 0x1813b4676: sete cl
    rcx = t159;

    // 0x1813b4679: and ecx, eax
    rcx = t160;

    // 0x1813b467b: mov rdi, rcx
    rdi = v4992;

    // 0x1813b468c: mov rax, rdx
    rax = v3199;

    // 0x1813b4696: xor rax, rsi
    rax = t161;

    // 0x1813b4699: imul rax, rsi
    rax = t162;

    // 0x1813b469d: mov rcx, rax
    rcx = v5034;

    // 0x1813b46a0: shr rcx, 0x3c
    rcx = t163;

    // 0x1813b46a4: mov r10, rax
    r10 = v5034;

    // 0x1813b46a7: shr r10, 0x20
    r10 = t164;

    // 0x1813b46ab: shr r10, cl
    r10 = t165;

    // 0x1813b46ae: xor r10, rax
    r10 = t166;

    // 0x1813b46b1: mov r11, r10
    r11 = v5063;

    // 0x1813b46be: xor rdx, rax
    rdx = t167;

    // 0x1813b46c1: imul rdx, rax
    rdx = t168;

    // 0x1813b46c5: mov rcx, rdx
    rcx = v5081;

    // 0x1813b46c8: shr rcx, 0x3c
    rcx = t169;

    // 0x1813b46cc: mov rbx, rdx
    rbx = v5081;

    // 0x1813b46cf: shr rbx, 0x20
    rbx = t170;

    // 0x1813b46d3: shr rbx, cl
    rbx = t171;

    // 0x1813b46d6: imul r11, rsi
    r11 = t172;

    // 0x1813b46da: xor r11, r8
    r11 = t173;

    // 0x1813b46e4: xor rbx, rdx
    rbx = t174;

    // 0x1813b46e7: imul rbx, rax
    rbx = t175;

    // 0x1813b46eb: xor rbx, qword ptr [rbp - 0x18]
    rbx = t176;

    // 0x1813b4700: mov r10, r9
    r10 = v4880;

    // 0x1813b4703: imul r10, rax
    r10 = v5161;

    // 0x1813b4711: add rdx, r11
    rdx = t177;

    // 0x1813b4714: add rdx, r10
    rdx = t178;

    // 0x1813b4717: imul rdx, rdi
    rdx = t179;

    // 0x1813b471b: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x1813b4721: mov r9, qword ptr [rbp - 0x10]
    r9 = v2836;

    // 0x1813b472c: mov rax, qword ptr [rbp - 0x70]
    rax = v3939;

    // 0x1813b4730: and al, r9b
    rax = t180;

    // 0x1813b473a: or rax, rcx
    rax = v5197;

    // 0x1813b4741: sub r10, rdx
    r10 = t181;

    // 0x1813b474e: add rsi, r10
    rsi = t182;

    // 0x1813b4755: lea rax, [r10 + rbx]
    rax = t183;

    // 0x1813b4759: sub rax, rsi
    rax = v5277;

    // 0x1813b4766: add r14, rax
    r14 = t184;

    // 0x1813b4769: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x1813b476d: mov rdi, qword ptr [rax + 0xc8]
    rdi = v2051;

    // 0x1813b477e: mov r13, rdi
    r13 = v5299;

    // 0x1813b4781: xor r13, r8
    r13 = t185;

    // 0x1813b4784: imul r13, r8
    r13 = t186;

    // 0x1813b4788: mov rcx, r13
    rcx = v5312;

    // 0x1813b478b: shr rcx, 0x3c
    rcx = t187;

    // 0x1813b478f: mov rax, r13
    rax = v5312;

    // 0x1813b4792: shr rax, 0x20
    rax = t188;

    // 0x1813b4796: shr rax, cl
    rax = t189;

    // 0x1813b47a3: mov rbx, rdi
    rbx = v5299;

    // 0x1813b47a6: xor rbx, r11
    rbx = t190;

    // 0x1813b47a9: imul rbx, r11
    rbx = t191;

    // 0x1813b47ad: mov rcx, rbx
    rcx = v5352;

    // 0x1813b47b0: shr rcx, 0x3c
    rcx = t192;

    // 0x1813b47b4: mov r12, rbx
    r12 = v5352;

    // 0x1813b47b7: shr r12, 0x20
    r12 = t193;

    // 0x1813b47bb: shr r12, cl
    r12 = t194;

    // 0x1813b47be: xor rax, r13
    rax = t195;

    // 0x1813b47c1: imul rax, r8
    rax = t196;

    // 0x1813b47c5: xor r12, rbx
    r12 = t197;

    // 0x1813b47c8: imul r12, r11
    r12 = t198;

    // 0x1813b47cc: xor r12, rax
    r12 = t199;

    // 0x1813b47d9: xor r8, r12
    r8 = t200;

    // 0x1813b47e6: mov rbx, rdi
    rbx = v5299;

    // 0x1813b47e9: xor rbx, r11
    rbx = t201;

    // 0x1813b47ec: imul rbx, r11
    rbx = t202;

    // 0x1813b47f0: mov rcx, rbx
    rcx = v5430;

    // 0x1813b47f3: shr rcx, 0x3c
    rcx = t203;

    // 0x1813b47f7: mov r12, rbx
    r12 = v5430;

    // 0x1813b47fa: shr r12, 0x20
    r12 = t204;

    // 0x1813b47fe: shr r12, cl
    r12 = t205;

    // 0x1813b4801: xor r12, rbx
    r12 = t206;

    // 0x1813b4804: imul r12, r11
    r12 = t207;

    // 0x1813b4808: xor r12, rax
    r12 = t208;

    // 0x1813b4815: xor rcx, r12
    rcx = t209;

    // 0x1813b4818: mov r11, qword ptr [rbp - 0x20]
    r11 = v3280;

    // 0x1813b4827: or rcx, r8
    rcx = t210;

    // 0x1813b482a: sete r13b
    r13 = t211;

    // 0x1813b483f: mov r11, rdi
    r11 = v5299;

    // 0x1813b4842: xor r11, r8
    r11 = t212;

    // 0x1813b4845: imul r11, r8
    r11 = t213;

    // 0x1813b4849: mov rcx, r11
    rcx = v5541;

    // 0x1813b484c: shr rcx, 0x3c
    rcx = t214;

    // 0x1813b4850: mov rbx, r11
    rbx = v5541;

    // 0x1813b4853: shr rbx, 0x20
    rbx = t215;

    // 0x1813b4857: shr rbx, cl
    rbx = t216;

    // 0x1813b485a: and r13b, r9b
    r13 = t217;

    // 0x1813b485d: xor rbx, r11
    rbx = t218;

    // 0x1813b4860: imul rbx, r8
    rbx = t219;

    // 0x1813b4864: xor rbx, rax
    rbx = t220;

    // 0x1813b4877: sete r8b
    r8 = t221;

    // 0x1813b487b: mov r9, r8
    r9 = v5612;

    // 0x1813b4888: xor rdi, r8
    rdi = t222;

    // 0x1813b488b: imul rdi, r8
    rdi = t223;

    // 0x1813b488f: mov rcx, rdi
    rcx = v5625;

    // 0x1813b4892: shr rcx, 0x3c
    rcx = t224;

    // 0x1813b4896: mov rbx, rdi
    rbx = v5625;

    // 0x1813b4899: shr rbx, 0x20
    rbx = t225;

    // 0x1813b489d: shr rbx, cl
    rbx = t226;

    // 0x1813b48a7: xor rbx, rdi
    rbx = t227;

    // 0x1813b48aa: imul rbx, r8
    rbx = t228;

    // 0x1813b48ae: xor rbx, rax
    rbx = t229;

    // 0x1813b48b1: add rbx, r10
    rbx = t230;

    // 0x1813b48b4: sub rbx, rsi
    rbx = v5681;

    // 0x1813b48b7: sub rbx, r14
    rbx = v5689;

    // 0x1813b48c4: add rcx, rbx
    rcx = t231;

    // 0x1813b48c7: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1813b48cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813b48d9: add r15, rdx
    r15 = t232;

    // 0x1813b48dc: add r15, rsi
    r15 = v5738;

    // 0x1813b48df: add r15, r14
    r15 = v5746;

    // 0x1813b48ec: add rax, r15
    rax = t233;

    // 0x1813b48f3: add rax, rcx
    rax = v5764;

    // 0x1813b48f6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3257;

    // 0x1813b48fa: or rcx, qword ptr [rbp - 0x40]
    rcx = t234;

    // 0x1813b48fe: setne cl
    rcx = t235;

    // 0x1813b4901: or cl, byte ptr [rbp - 1]
    rcx = t236;

    // 0x1813b4904: movzx ecx, cl
    rcx = t237;

    // 0x1813b4907: or rcx, r9
    rcx = v5804;

    // 0x1813b490a: mov r11, r9
    r11 = v5656;

    // 0x1813b491e: imul rdx, rcx
    rdx = t238;

    // 0x1813b492c: add rcx, rdx
    rcx = t239;

    // 0x1813b493c: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x1813b4941: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1813b4946: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1813b495e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1813b496a: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1813b4976: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4238;

    // 0x1813b497e: add r8, rax
    r8 = t240;

    // 0x1813b4989: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x1813b4995: mov rbx, rdi
    rbx = v5906;

    // 0x1813b499b: mov r8, rbx
    r8 = v5959;

    // 0x1813b499e: mov r13, qword ptr [rbp - 0x88]
    r13 = v3199;

    // 0x1813b49a5: sub r8, r13
    r8 = t241;

    // 0x1813b49a8: mov rax, qword ptr [rbp - 0x58]
    rax = v5197;

    // 0x1813b49b0: mov r9, r13
    r9 = v5968;

    // 0x1813b49b3: shr r9, cl
    r9 = t242;

    // 0x1813b49b6: mov r14, r9
    r14 = v5986;

    // 0x1813b49b9: sub r14, r13
    r14 = t243;

    // 0x1813b49bc: sub r14, r8
    r14 = v5995;

    // 0x1813b49bf: mov r15, qword ptr [rbp - 0x60]
    r15 = v5224;

    // 0x1813b49c7: add r14, r8
    r14 = v5980;

    // 0x1813b49ca: or r11, qword ptr [rbp - 0x20]
    r11 = v5488;

    // 0x1813b49d2: lea rcx, [r14 + r13]
    rcx = v5968;

    // 0x1813b49dd: add r14, rcx
    r14 = v6043;

    // 0x1813b49e8: mov rcx, r8
    rcx = v6065;

    // 0x1813b49eb: or rcx, rdi
    rcx = v6067;

    // 0x1813b49f1: add rcx, r8
    rcx = v6078;

    // 0x1813b49fb: add r8, rdi
    r8 = v6067;

    // 0x1813b4a25: sub rcx, r10
    rcx = t244;

    // 0x1813b4a28: add rcx, r11
    rcx = v6170;

    // 0x1813b4a2f: mov rax, r13
    rax = v5968;

    // 0x1813b4a32: mov r8d, eax
    r8 = t245;

    // 0x1813b4a35: mov r11, r8
    r11 = v6193;

    // 0x1813b4a38: or r11, rdi
    r11 = t246;

    // 0x1813b4a3b: add rdi, r8
    rdi = t247;

    // 0x1813b4a3e: neg r11
    r11 = t248;

    // 0x1813b4a41: lea r14, [r8 + r11]
    r14 = t249;

    // 0x1813b4a45: add r14, 0x1ff
    r14 = t250;

    // 0x1813b4a52: seta r11b
    r11 = t251;

    // 0x1813b4a56: and r14, rsi
    r14 = t252;

    // 0x1813b4a59: mov r8, rsi
    r8 = v6127;

    // 0x1813b4a5f: sbb r11d, 0
    r11 = t253;

    // 0x1813b4a63: shl r11, 0x21
    r11 = t254;

    // 0x1813b4a67: sub r14, r10
    r14 = t255;

    // 0x1813b4a6a: add r14, r11
    r14 = t256;

    // 0x1813b4a6d: sub r14, rcx
    r14 = v6288;

    // 0x1813b4a74: add r14, rcx
    r14 = v6186;

    // 0x1813b4a77: add r10, r14
    r10 = v5857;

    // 0x1813b4a7d: mov r13, qword ptr [rbp - 0x30]
    r13 = v6025;

    // 0x1813b4a85: add r14, r10
    r14 = v6316;

    // 0x1813b4a8d: mov r11, rax
    r11 = v6190;

    // 0x1813b4a90: sub rdx, rax
    rdx = t257;

    // 0x1813b4a93: mov rax, qword ptr [rbp - 0x68]
    rax = v4992;

    // 0x1813b4a97: mov rcx, rax
    rcx = v6367;

    // 0x1813b4a9a: imul rcx, rdx
    rcx = t258;

    // 0x1813b4a9e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3458;

    // 0x1813b4aa2: sub rsi, rcx
    rsi = t259;

    // 0x1813b4aa5: sub rdx, rcx
    rdx = t260;

    // 0x1813b4aa8: add rcx, r11
    rcx = t261;

    // 0x1813b4aca: xor r14, qword ptr [rbp - 0x10]
    r14 = t262;

    // 0x1813b4ace: add rsi, r14
    rsi = t263;

    // 0x1813b4ad6: add rcx, rsi
    rcx = v6393;

    // 0x1813b4ad9: sub rdx, rsi
    rdx = v6385;

    // 0x1813b4ae0: add rdx, rcx
    rdx = v6450;

    // 0x1813b4ae8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5861;

    // 0x1813b4aec: mov rcx, rdi
    rcx = v6489;

    // 0x1813b4aef: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5874;

    // 0x1813b4af3: sub rcx, rdx
    rcx = t264;

    // 0x1813b4af6: imul rcx, rax
    rcx = t265;

    // 0x1813b4afa: add rcx, rdx
    rcx = t266;

    // 0x1813b4afd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3484;

    // 0x1813b4b04: add rsi, 0x27
    rsi = t267;

    // 0x1813b4b08: and rsi, r8
    rsi = t268;

    // 0x1813b4b0b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3503;

    // 0x1813b4b15: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3567;

    // 0x1813b4b1c: adc r15d, dword ptr [rbp - 0xd0]
    r15 = t269;

    // 0x1813b4b23: shl r15, 0x21
    r15 = t270;

    // 0x1813b4b27: or r15, rsi
    r15 = t271;

    // 0x1813b4b2a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3587;

    // 0x1813b4b31: shl rsi, 0x21
    rsi = t272;

    // 0x1813b4b35: or rsi, rdx
    rsi = t273;

    // 0x1813b4b42: imul rdx, rdi
    rdx = t274;

    // 0x1813b4b46: mov rdi, r15
    rdi = v6560;

    // 0x1813b4b49: sub rdi, rcx
    rdi = t275;

    // 0x1813b4b4c: mov rax, qword ptr [rbp - 0x58]
    rax = v5197;

    // 0x1813b4b54: mov r8, rsi
    r8 = v6576;

    // 0x1813b4b57: sub r8, rcx
    r8 = t276;

    // 0x1813b4b5a: sub rdx, rcx
    rdx = t277;

    // 0x1813b4b5d: add rcx, rdi
    rcx = v6507;

    // 0x1813b4b60: sub r8, rdi
    r8 = v6607;

    // 0x1813b4b63: sub rdx, rdi
    rdx = v6615;

    // 0x1813b4b66: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5224;

    // 0x1813b4b6e: add rcx, r8
    rcx = v6623;

    // 0x1813b4b71: sub rdx, r8
    rdx = v6639;

    // 0x1813b4b78: add rdx, rcx
    rdx = v6653;

    // 0x1813b4b83: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5842;

    // 0x1813b4b8f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3298;

    // 0x1813b4b96: sub r15, rcx
    r15 = t278;

    // 0x1813b4b9d: mov rdx, rsi
    rdx = v6576;

    // 0x1813b4ba0: sub rdx, rcx
    rdx = t279;

    // 0x1813b4ba3: sub rdx, r15
    rdx = v6721;

    // 0x1813b4baa: add rdx, r15
    rdx = v6715;

    // 0x1813b4bad: add rcx, rdx
    rcx = v6705;

    // 0x1813b4bb7: add rdx, rcx
    rdx = v6749;

    // 0x1813b4bc2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5299;

    // 0x1813b4bc9: sub rbx, rcx
    rbx = t280;

    // 0x1813b4bd0: sub r9, rcx
    r9 = t281;

    // 0x1813b4bd3: sub r9, rbx
    r9 = v6802;

    // 0x1813b4bda: add r9, rbx
    r9 = v6798;

    // 0x1813b4bdd: add rcx, r9
    rcx = v6788;

    // 0x1813b4be0: mov r8, rcx
    r8 = v6830;

    // 0x1813b4bf4: mov rdi, r11
    rdi = v6357;

    // 0x1813b4bf7: xor rdi, rsi
    rdi = t282;

    // 0x1813b4bfa: imul rdi, rsi
    rdi = t283;

    // 0x1813b4bfe: mov rcx, rdi
    rcx = v6863;

    // 0x1813b4c01: shr rcx, 0x3c
    rcx = t284;

    // 0x1813b4c05: mov rdx, rdi
    rdx = v6863;

    // 0x1813b4c08: shr rdx, 0x20
    rdx = t285;

    // 0x1813b4c0c: shr rdx, cl
    rdx = t286;

    // 0x1813b4c0f: add r9, r8
    r9 = v6838;

    // 0x1813b4c1a: xor rdx, rdi
    rdx = t287;

    // 0x1813b4c1d: imul rdx, rsi
    rdx = t288;

    // 0x1813b4c2b: xor r11, rax
    r11 = t289;

    // 0x1813b4c2e: imul r11, rax
    r11 = t290;

    // 0x1813b4c32: mov rcx, r11
    rcx = v6931;

    // 0x1813b4c35: shr rcx, 0x3c
    rcx = t291;

    // 0x1813b4c39: mov rsi, r11
    rsi = v6931;

    // 0x1813b4c3c: shr rsi, 0x20
    rsi = t292;

    // 0x1813b4c40: shr rsi, cl
    rsi = t293;

    // 0x1813b4c43: xor rsi, r11
    rsi = t294;

    // 0x1813b4c46: imul rsi, rax
    rsi = t295;

    // 0x1813b4c4a: xor rsi, rdx
    rsi = t296;

    // 0x1813b4c57: xor rax, rsi
    rax = t297;

    // 0x1813b4c5a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5887;

    // 0x1813b4c5e: sub r14, rcx
    r14 = t298;

    // 0x1813b4c61: mov r9, qword ptr [rbp - 0x18]
    r9 = v5237;

    // 0x1813b4c69: add r14, rcx
    r14 = v6987;

    // 0x1813b4c76: imul rcx, rax
    rcx = t299;

    // 0x1813b4c7a: sub rcx, r14
    rcx = t300;

    // 0x1813b4c87: add rdx, rcx
    rdx = t301;

    // 0x1813b4c8a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5488;

    // 0x1813b4c92: sub rax, r14
    rax = t302;

    // 0x1813b4c95: sub rax, rdx
    rax = v7041;

    // 0x1813b4ca2: add rcx, rax
    rcx = t303;

    // 0x1813b4ca5: add rdx, r14
    rdx = v7003;

    // 0x1813b4ca8: mov r11, qword ptr [rbp - 0x90]
    r11 = v5656;

    // 0x1813b4cb3: add rdx, rcx
    rdx = v7067;

    // 0x1813b4cbe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4262;

    // 0x1813b4cd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x1813b4cdb: mov dl, byte ptr [rbp - 1]
    rdx = t304;

    // 0x1813b4ce0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3939;

    // 0x1813b4ce4: not sil
    rsi = t305;

    // 0x1813b4ce7: or sil, dl
    rsi = t306;

    // 0x1813b4cea: and sil, cl
    rsi = t307;

    // 0x1813b4ced: movzx ecx, sil
    rcx = t308;

    // 0x1813b4cf1: and ecx, 1
    rcx = t309;

    // 0x1813b4cf4: or rcx, r13
    rcx = v7156;

    // 0x1813b4cf7: imul rcx, rax
    rcx = t310;

    // 0x1813b4cfb: add rcx, qword ptr [rbp - 0x48]
    rcx = t311;

    // 0x1813b4d11: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5717;

    // 0x1813b4d1b: add rax, qword ptr [rbp - 0xa8]
    rax = t312;

    // 0x1813b4d26: mov r10, rdi
    r10 = v7035;

    // 0x1813b4d33: add rcx, rax
    rcx = v7219;

    // 0x1813b4d4b: add rax, qword ptr [rbp - 0xb0]
    rax = t313;

    // 0x1813b4d6c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4880;

    // 0x1813b4d73: imul rcx, rdi
    rcx = v7273;

    // 0x1813b4d77: mov r8, rcx
    r8 = v7283;

    // 0x1813b4d84: imul rdi, rax
    rdi = v7289;

    // 0x1813b4d95: imul rax, qword ptr [rbp - 0x68]
    rax = t314;

    // 0x1813b4d9a: sub rdi, rax
    rdi = t315;

    // 0x1813b4da7: lea rdx, [rdi + rcx]
    rdx = t316;

    // 0x1813b4daf: sub rdi, rdx
    rdi = v7309;

    // 0x1813b4dbc: add rsi, rdi
    rsi = t317;

    // 0x1813b4dc3: sub rdi, rsi
    rdi = v7325;

    // 0x1813b4dc6: add rdi, rcx
    rdi = t318;

    // 0x1813b4dcd: add rax, r8
    rax = t319;

    // 0x1813b4dd0: add rax, rdx
    rax = v7367;

    // 0x1813b4dd3: add rax, rsi
    rax = v7375;

    // 0x1813b4dd6: add rax, rdi
    rax = v7383;

    // 0x1813b4de3: add rcx, rax
    rcx = t320;

    // 0x1813b4de6: add rcx, qword ptr [rbp - 0x40]
    rcx = t321;

    // 0x1813b4df1: pop rbp
    rbp = v2057;

    // 0x1803f4766: mov rsp, r12
    rsp = v5715;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6057;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6338;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6470;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6673;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6692;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6769;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6892;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7081;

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
    rax = v7174;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v7457;

    // 0x180198803: mov r8, rcx
    r8 = v7457;

    // 0x180198806: imul r8, rax
    r8 = t322;

    // 0x18019880a: mov r14, r8
    r14 = v7595;

    // 0x18019880d: shr r14, 0x20
    r14 = t323;

    // 0x180198811: mov rcx, r8
    rcx = v7595;

    // 0x180198814: shr rcx, 0x3c
    rcx = t324;

    // 0x180198818: shr r14, cl
    r14 = t325;

    // 0x18019881b: mov rsi, rdx
    rsi = v7459;

    // 0x18019881e: xor r14, r8
    r14 = t326;

    // 0x180198821: imul r14, rax
    r14 = t327;

    // 0x180198825: xor r14, rdi
    r14 = t328;

    // 0x180198832: imul rax, r14
    rax = t329;

    // 0x18019883d: neg rax
    rax = t330;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t331;

    // 0x180198859: neg rax
    rax = t332;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t333;

    // 0x180198875: neg rax
    rax = t334;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t335;

    // 0x180198894: xor r8, rdi
    r8 = t336;

    // 0x180198897: xor r8, rax
    r8 = t337;

    // 0x1801988a4: imul rax, r14
    rax = t338;

    // 0x1801988af: sub r9, rax
    r9 = t339;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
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
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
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
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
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
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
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
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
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
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180401571: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811e515f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811e5170: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813b3feb: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813b3ffe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x56;
    *(uint8_t*)0x7fff001fee0e = 0x65;
    *(uint8_t*)0x7fff001fee0d = 0xd6;
    *(uint8_t*)0x7fff001fee0c = 0xb9;
    *(uint8_t*)0x7fff001fee0b = 0x7e;
    *(uint8_t*)0x7fff001fee0a = 0x2;
    *(uint8_t*)0x7fff001fee09 = 0xce;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1813b400c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc7db77347a55ead5;

    // 0x1813b400f: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1813b401f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc7db77347a55ead6;

    // 0x1813b4025: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x1813b4031: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1813b4066: cmp eax, 0x3fffffff
    *(bytes<0>*)<sym> = t424;

    // 0x1813b406b: mov r11d, r15d
    *(bytes<0>*)<sym> = t425;

    // 0x1813b406e: adc r11d, -1
    *(bytes<0>*)<sym> = t426;

    // 0x1813b4119: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint8_t*)0x7fff001fee1b = t431;
    *(uint8_t*)0x7fff001fee1a = t432;
    *(uint8_t*)0x7fff001fee19 = t433;
    *(uint64_t*)0x7fff001fee18 = v3046;

    // 0x1813b4143: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x1813b4189: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v3257;

    // 0x1813b4197: and r12d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x1813b419a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v3280;

    // 0x1813b41bb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t456;
    *(uint8_t*)0x7fff001fed46 = t457;
    *(uint8_t*)0x7fff001fed45 = t458;
    *(uint8_t*)0x7fff001fed44 = t459;
    *(uint8_t*)0x7fff001fed43 = t460;
    *(uint8_t*)0x7fff001fed42 = t461;
    *(uint8_t*)0x7fff001fed41 = t462;
    *(uint64_t*)0x7fff001fed40 = v3298;

    // 0x1813b41cb: cmp rcx, rdi
    *(bytes<0>*)<sym> = t463;

    // 0x1813b41ce: mov r8d, r15d
    *(bytes<0>*)<sym> = t425;

    // 0x1813b41d1: adc r8d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x1813b41d5: cmp r9, 1
    *(bytes<0>*)<sym> = t465;

    // 0x1813b41d9: adc r8d, -1
    *(bytes<0>*)<sym> = t466;

    // 0x1813b41dd: sub r8d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1813b41ec: cmp r10, r9
    *(bytes<0>*)<sym> = t468;

    // 0x1813b41f2: adc r9d, 0
    *(bytes<0>*)<sym> = t469;

    // 0x1813b41f6: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t470;

    // 0x1813b41fa: and r9d, 1
    *(bytes<0>*)<sym> = t471;

    // 0x1813b4204: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v3458;

    // 0x1813b420e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t479;
    *(uint8_t*)0x7fff001fed5e = t480;
    *(uint8_t*)0x7fff001fed5d = t481;
    *(uint8_t*)0x7fff001fed5c = t482;
    *(uint8_t*)0x7fff001fed5b = t483;
    *(uint8_t*)0x7fff001fed5a = t484;
    *(uint8_t*)0x7fff001fed59 = t485;
    *(uint64_t*)0x7fff001fed58 = v3484;

    // 0x1813b4218: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t486;
    *(uint8_t*)0x7fff001fed56 = t487;
    *(uint8_t*)0x7fff001fed55 = t488;
    *(uint8_t*)0x7fff001fed54 = t489;
    *(uint8_t*)0x7fff001fed53 = t490;
    *(uint8_t*)0x7fff001fed52 = t491;
    *(uint8_t*)0x7fff001fed51 = t492;
    *(uint64_t*)0x7fff001fed50 = v3503;

    // 0x1813b4221: cmp r10, rax
    *(bytes<0>*)<sym> = t493;

    // 0x1813b4228: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3536;

    // 0x1813b422f: cmp r10, 1
    *(bytes<0>*)<sym> = t494;

    // 0x1813b4233: adc ebx, -1
    *(bytes<0>*)<sym> = t495;

    // 0x1813b4236: sub ebx, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x1813b4239: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t497;
    *(uint8_t*)0x7fff001fed6e = t498;
    *(uint8_t*)0x7fff001fed6d = t499;
    *(uint8_t*)0x7fff001fed6c = t500;
    *(uint8_t*)0x7fff001fed6b = t501;
    *(uint8_t*)0x7fff001fed6a = t502;
    *(uint8_t*)0x7fff001fed69 = t503;
    *(uint64_t*)0x7fff001fed68 = v3567;

    // 0x1813b4240: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t504;

    // 0x1813b4243: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t505;
    *(uint8_t*)0x7fff001fed4e = t506;
    *(uint8_t*)0x7fff001fed4d = t507;
    *(uint8_t*)0x7fff001fed4c = t508;
    *(uint8_t*)0x7fff001fed4b = t509;
    *(uint8_t*)0x7fff001fed4a = t510;
    *(uint8_t*)0x7fff001fed49 = t511;
    *(uint64_t*)0x7fff001fed48 = v3587;

    // 0x1813b424c: shr ebx, 0x1e
    *(bytes<0>*)<sym> = t512;

    // 0x1813b424f: and ebx, 1
    *(bytes<0>*)<sym> = t513;

    // 0x1813b434f: movzx eax, bl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1813b4352: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t516;
    *(uint8_t*)0x7fff001fedc6 = t517;
    *(uint8_t*)0x7fff001fedc5 = t518;
    *(uint8_t*)0x7fff001fedc4 = t519;
    *(uint8_t*)0x7fff001fedc3 = t520;
    *(uint8_t*)0x7fff001fedc2 = t521;
    *(uint8_t*)0x7fff001fedc1 = t522;
    *(uint64_t*)0x7fff001fedc0 = v3939;

    // 0x1813b4458: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4238;

    // 0x1813b447a: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b4491: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b44b4: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b44d0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4262;

    // 0x1813b44e9: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b4505: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b450e: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b4527: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x1813b4534: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b4626: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4880;

    // 0x1813b466e: cmp r11, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x1813b4679: and ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1813b467e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t525;
    *(uint8_t*)0x7fff001fedce = t526;
    *(uint8_t*)0x7fff001fedcd = t527;
    *(uint8_t*)0x7fff001fedcc = t528;
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint64_t*)0x7fff001fedc8 = v4992;

    // 0x1813b468f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t532;
    *(uint8_t*)0x7fff001fedae = t533;
    *(uint8_t*)0x7fff001fedad = t534;
    *(uint8_t*)0x7fff001fedac = t535;
    *(uint8_t*)0x7fff001fedab = t536;
    *(uint8_t*)0x7fff001fedaa = t537;
    *(uint8_t*)0x7fff001feda9 = t538;
    *(uint64_t*)0x7fff001feda8 = v3199;

    // 0x1813b46dd: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t539;
    *(uint8_t*)0x7fff001fed86 = t540;
    *(uint8_t*)0x7fff001fed85 = t541;
    *(uint8_t*)0x7fff001fed84 = t542;
    *(uint8_t*)0x7fff001fed83 = t543;
    *(uint8_t*)0x7fff001fed82 = t544;
    *(uint8_t*)0x7fff001fed81 = t545;
    *(uint64_t*)0x7fff001fed80 = v5114;

    // 0x1813b46ef: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t546;
    *(uint8_t*)0x7fff001fed8e = t547;
    *(uint8_t*)0x7fff001fed8d = t548;
    *(uint8_t*)0x7fff001fed8c = t549;
    *(uint8_t*)0x7fff001fed8b = t550;
    *(uint8_t*)0x7fff001fed8a = t551;
    *(uint8_t*)0x7fff001fed89 = t552;
    *(uint64_t*)0x7fff001fed88 = v5143;

    // 0x1813b4728: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5197;

    // 0x1813b4736: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5224;

    // 0x1813b473d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5237;

    // 0x1813b481f: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5488;

    // 0x1813b4838: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t553;
    *(uint8_t*)0x7fff001fed9e = t554;
    *(uint8_t*)0x7fff001fed9d = t555;
    *(uint8_t*)0x7fff001fed9c = t556;
    *(uint8_t*)0x7fff001fed9b = t557;
    *(uint8_t*)0x7fff001fed9a = t558;
    *(uint8_t*)0x7fff001fed99 = t559;
    *(uint64_t*)0x7fff001fed98 = v5299;

    // 0x1813b4874: cmp rbx, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x1813b48cf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xd2;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0x77;
    *(uint8_t*)0x7fff001fed94 = 0x86;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x2f;
    *(uint8_t*)0x7fff001fed91 = 0xbb;
    *(uint64_t*)0x7fff001fed90 = v5717;

    // 0x1813b4904: movzx ecx, cl
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x1813b490d: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5656;

    // 0x1813b4938: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5842;

    // 0x1813b494e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t563;
    *(uint8_t*)0x7fff001fedb6 = t564;
    *(uint8_t*)0x7fff001fedb5 = t565;
    *(uint8_t*)0x7fff001fedb4 = t566;
    *(uint8_t*)0x7fff001fedb3 = t567;
    *(uint8_t*)0x7fff001fedb2 = t568;
    *(uint8_t*)0x7fff001fedb1 = t569;
    *(uint64_t*)0x7fff001fedb0 = v5861;

    // 0x1813b495a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v5874;

    // 0x1813b4966: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v5887;

    // 0x1813b4981: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t577;
    *(uint8_t*)0x7fff001fedf6 = t578;
    *(uint8_t*)0x7fff001fedf5 = t579;
    *(uint8_t*)0x7fff001fedf4 = t580;
    *(uint8_t*)0x7fff001fedf3 = t581;
    *(uint8_t*)0x7fff001fedf2 = t582;
    *(uint8_t*)0x7fff001fedf1 = t583;
    *(uint64_t*)0x7fff001fedf0 = v5908;

    // 0x1813b4985: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v5776;

    // 0x1813b49ce: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6025;

    // 0x1813b4a01: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b4a15: cmp r8, rcx
    *(bytes<0>*)<sym> = v6102;

    // 0x1813b4a1c: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v6057;

    // 0x1813b4a32: mov r8d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1813b4a4f: cmp r8, rdi
    *(bytes<0>*)<sym> = t599;

    // 0x1813b4a5c: cmp rdi, r14
    *(bytes<0>*)<sym> = t600;

    // 0x1813b4a5f: sbb r11d, 0
    *(bytes<0>*)<sym> = t601;

    // 0x1813b4a88: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t602;
    *(uint8_t*)0x7fff001fee7e = t603;
    *(uint8_t*)0x7fff001fee7d = t604;
    *(uint8_t*)0x7fff001fee7c = t605;
    *(uint8_t*)0x7fff001fee7b = t606;
    *(uint8_t*)0x7fff001fee7a = t607;
    *(uint8_t*)0x7fff001fee79 = t608;
    *(uint64_t*)0x7fff001fee78 = v6338;

    // 0x1813b4ac6: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x10;
    *(uint8_t*)0x7fff001fedee = 0xbf;
    *(uint8_t*)0x7fff001feded = 0x5b;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x53;
    *(uint8_t*)0x7fff001fedea = 0xf;
    *(uint8_t*)0x7fff001fede9 = 0x40;
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x1813b4ae3: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t609;
    *(uint8_t*)0x7fff001feebe = t610;
    *(uint8_t*)0x7fff001feebd = t611;
    *(uint8_t*)0x7fff001feebc = t612;
    *(uint8_t*)0x7fff001feebb = t613;
    *(uint8_t*)0x7fff001feeba = t614;
    *(uint8_t*)0x7fff001feeb9 = t615;
    *(uint64_t*)0x7fff001feeb8 = v6470;

    // 0x1813b4b12: cmp rsi, rdx
    *(bytes<0>*)<sym> = t616;

    // 0x1813b4b1c: adc r15d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t617;

    // 0x1813b4b7b: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t618;
    *(uint8_t*)0x7fff001feec6 = t619;
    *(uint8_t*)0x7fff001feec5 = t620;
    *(uint8_t*)0x7fff001feec4 = t621;
    *(uint8_t*)0x7fff001feec3 = t622;
    *(uint8_t*)0x7fff001feec2 = t623;
    *(uint8_t*)0x7fff001feec1 = t624;
    *(uint64_t*)0x7fff001feec0 = v6673;

    // 0x1813b4b87: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6692;

    // 0x1813b4bba: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t625;
    *(uint8_t*)0x7fff001feefe = t626;
    *(uint8_t*)0x7fff001feefd = t627;
    *(uint8_t*)0x7fff001feefc = t628;
    *(uint8_t*)0x7fff001feefb = t629;
    *(uint8_t*)0x7fff001feefa = t630;
    *(uint8_t*)0x7fff001feef9 = t631;
    *(uint64_t*)0x7fff001feef8 = v6769;

    // 0x1813b4c12: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t632;
    *(uint8_t*)0x7fff001fef0e = t633;
    *(uint8_t*)0x7fff001fef0d = t634;
    *(uint8_t*)0x7fff001fef0c = t635;
    *(uint8_t*)0x7fff001fef0b = t636;
    *(uint8_t*)0x7fff001fef0a = t637;
    *(uint8_t*)0x7fff001fef09 = t638;
    *(uint64_t*)0x7fff001fef08 = v6892;

    // 0x1813b4cb6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
    *(uint64_t*)0x7fff001fef60 = v7081;

    // 0x1813b4ced: movzx ecx, sil
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1813b4cf1: and ecx, 1
    *(bytes<0>*)<sym> = t648;

    // 0x1813b4cff: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v7174;

    // 0x1813b4d36: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7221;

    // 0x1813b4d52: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t656;
    *(uint8_t*)0x7fff001fefe6 = t657;
    *(uint8_t*)0x7fff001fefe5 = t658;
    *(uint8_t*)0x7fff001fefe4 = t659;
    *(uint8_t*)0x7fff001fefe3 = t660;
    *(uint8_t*)0x7fff001fefe2 = t661;
    *(uint8_t*)0x7fff001fefe1 = t662;
    *(uint64_t*)0x7fff001fefe0 = v7250;

    // 0x1803f4769: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1803f476e;

    // 0x1803f4776: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1803f477b;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t663;
    *(uint8_t*)0x7fff001feff6 = t664;
    *(uint8_t*)0x7fff001feff5 = t665;
    *(uint8_t*)0x7fff001feff4 = t666;
    *(uint8_t*)0x7fff001feff3 = t667;
    *(uint8_t*)0x7fff001feff2 = t668;
    *(uint8_t*)0x7fff001feff1 = t669;
    *(uint64_t*)0x7fff001feff0 = v7465;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v7469;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t677;
    *(uint8_t*)0x7fff001fefe6 = t678;
    *(uint8_t*)0x7fff001fefe5 = t679;
    *(uint8_t*)0x7fff001fefe4 = t680;
    *(uint8_t*)0x7fff001fefe3 = t681;
    *(uint8_t*)0x7fff001fefe2 = t682;
    *(uint8_t*)0x7fff001fefe1 = t683;
    *(uint64_t*)0x7fff001fefe0 = v7485;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t684;
    *(uint8_t*)0x7fff001fefde = t685;
    *(uint8_t*)0x7fff001fefdd = t686;
    *(uint8_t*)0x7fff001fefdc = t687;
    *(uint8_t*)0x7fff001fefdb = t688;
    *(uint8_t*)0x7fff001fefda = t689;
    *(uint8_t*)0x7fff001fefd9 = t690;
    *(uint64_t*)0x7fff001fefd8 = v7443;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t691;
    *(uint8_t*)0x7fff001fefd6 = t692;
    *(uint8_t*)0x7fff001fefd5 = t693;
    *(uint8_t*)0x7fff001fefd4 = t694;
    *(uint8_t*)0x7fff001fefd3 = t695;
    *(uint8_t*)0x7fff001fefd2 = t696;
    *(uint8_t*)0x7fff001fefd1 = t697;
    *(uint64_t*)0x7fff001fefd0 = v7477;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x8d302f593a2b2523: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x8d302f593a2b2525: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;
```
