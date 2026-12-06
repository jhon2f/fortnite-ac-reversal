# Devirtualized pseudocode — chain bdll_1803f535a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f535a` |
| seed | `0x203bab7b27fb0ead` |
| insns_emulated | `2088` |
| expected_insns | `2027` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ea238` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1814 |
| raw mem_writes | 2319 |
| stmts after lifting | 4133 |
| constant-only writes before fold | 2302 |
| constant-only writes after fold  | 2302 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 1101 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff700
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2923 - v2831)
    t2 = (v2933 - v2837)
    t3 = (v2943 + v2935)
    t4 = (v2837 + v2831)
    t5 = (v2925 - v3215)
    t6 = (v3230 + v3222)
    t7 = (v3215 + v2831)
    t8 = (v3723 ^ v3719)
    t9 = (v3725 * v3719)
   t10 = (v3736 >> 0x3c)
   t11 = (v3745 >> 0x20)
   t12 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t13 = (v3774 ^ v3761)
   t14 = (v3778 * v3761)
   t15 = (v3789 >> 0x3c)
   t16 = (v3798 >> 0x20)
   t17 = (v3800 >> (zext<64>(extract<7:0>(v3791)) & 0x3f))
   t18 = (v3754 ^ v3732)
   t19 = (v3814 * v3719)
   t20 = (v3807 ^ v3785)
   t21 = (v3825 * v3761)
   t22 = (v3838 ^ v3836)
   t23 = (v3840 * v3836)
   t24 = (v3851 >> 0x3c)
   t25 = (v3860 >> 0x20)
   t26 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t27 = (v3869 ^ v3847)
   t28 = (v3876 * v3836)
   t29 = (v3883 ^ v3832)
   t30 = (v3896 ^ v3894)
   t31 = (v3898 * v3894)
   t32 = (v3909 >> 0x3c)
   t33 = (v3918 >> 0x20)
   t34 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t35 = (v3934 ^ v3887)
   t36 = (v3927 ^ v3905)
   t37 = (v3943 * v3894)
   t38 = (v3950 ^ v3832)
   t39 = (v3961 ^ v3954)
   t40 = (v3821 ^ v3832)
   t41 = (v3988 + v3970)
   t42 = (v3963 | v3936)
   t43 = concat(0x0, ((v4010 == 1) ? 0x1 : 0x0))
   t44 = (v4016 ^ v4014)
   t45 = (v4018 * v4014)
   t46 = (v4029 >> 0x3c)
   t47 = (v4038 >> 0x20)
   t48 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t49 = (v4047 ^ v4025)
   t50 = (v4054 * v4014)
   t51 = (v4061 ^ v3832)
   t52 = concat(0x0, ((v4080 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4086)
   t54 = (v3990 * v4087)
   t55 = (v4592 - v4292)
   t56 = (v4602 + v4594)
   t57 = (v4767 - v4658)
   t58 = (v4658 + v4792)
   t59 = (v5102 - v5083)
   t60 = (v5112 + v5104)
   t61 = (v5126 - v5083)
   t62 = (v5150 ^ v5146)
   t63 = (v5152 * v5146)
   t64 = (v5163 >> 0x3c)
   t65 = (v5172 >> 0x20)
   t66 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t67 = (v5190 ^ v5188)
   t68 = (v5192 * v5188)
   t69 = (v5203 >> 0x3c)
   t70 = (v5212 >> 0x20)
   t71 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t72 = (v5181 ^ v5159)
   t73 = (v5228 * v5146)
   t74 = (v5221 ^ v5199)
   t75 = (v5239 * v5188)
   t76 = (v5235 ^ v5246)
   t77 = (v5314 ^ v5312)
   t78 = (v5316 * v5312)
   t79 = (v5327 >> 0x3c)
   t80 = (v5336 >> 0x20)
   t81 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t82 = (v5345 ^ v5323)
   t83 = (v5352 * v5312)
   t84 = (v5359 ^ v5246)
   t85 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
   t86 = (v5388 ^ v5386)
   t87 = (v5390 * v5386)
   t88 = (v5401 >> 0x3c)
   t89 = (v5410 >> 0x20)
   t90 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t91 = (v5419 ^ v5397)
   t92 = (v5426 * v5386)
   t93 = (v5433 ^ v5246)
   t94 = concat(extract<63:8>(v5199), ((v5452 == 1) ? 0x1 : 0x0))
   t95 = (v5462 ^ v5460)
   t96 = (v5464 * v5460)
   t97 = (v5475 >> 0x3c)
   t98 = (v5484 >> 0x20)
   t99 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t100 = (v5493 ^ v5471)
  t101 = (v5500 * v5460)
  t102 = (v5507 ^ v5246)
  t103 = (v5529 - v4658)
  t104 = (v5531 - v4792)
  t105 = (v5605 + v5555)
  t106 = zext<?>(v5677)
  t107 = concat(extract<63:8>(v5678), (((v5378 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)))
  t108 = concat(extract<63:8>(v5678), ((((v5378 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)) & ((v5452 == 1) ? 0x1 : 0x0)))
  t109 = zext<?>(v5695)
  t110 = (v5991 - v4658)
  t111 = (v5993 - v4792)
  t112 = (v6035 + v6027)
  t113 = (v5083 + v2818)
  t114 = (v6077 + v6069)
  t115 = concat(extract<63:8>(v6113), 0x0)
  t116 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((v5452 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((((v5452 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)) & ((v5378 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v6526)
  t120 = zext<?>(v6529)
  t121 = zext<?>(v6616)
  t122 = zext<?>(v6619)
  t123 = zext<?>(v6629)
  t124 = zext<?>(v6632)
  t125 = (v6614 >> 0x1e)
  t126 = zext<?>(v6647)
  t127 = zext<?>(v6655)
  t128 = (v6673 * v4087)
  t129 = (v6667 - v6685)
  t130 = -(v6743)
  t131 = zext<?>(v6774)
  t132 = zext<?>(v6782)
  t133 = zext<?>(v6792)
  t134 = zext<?>(v6800)
  t135 = zext<?>(v6805)
  t136 = zext<?>(v6813)
  t137 = zext<?>(v6826)
  t138 = zext<?>(v6839)
  t139 = zext<?>(v6847)
  t140 = zext<?>(v6855)
  t141 = zext<?>(v6888)
  t142 = zext<?>(v6896)
  t143 = zext<?>(v6904)
  t144 = zext<?>(v6909)
  t145 = zext<?>(v6917)
  t146 = zext<?>(v6940)
  t147 = concat(0x0, (((~(v6934) & ~(v6938)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6952)
  t149 = zext<?>(v6961)
  t150 = zext<?>(v6977)
  t151 = zext<?>(v6988)
  t152 = zext<?>(v6996)
  t153 = zext<?>(v7007)
  t154 = zext<?>(v7023)
  t155 = zext<?>(v7032)
  t156 = (v7024 << 0x1e)
  t157 = (v6856 | v7040)
  t158 = concat(extract<63:8>(v7040), (((~(v7076) & ~(v7080)) == 1) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v6848), ((v7089 == 1) ? 0x1 : 0x0))
  t160 = (v7093 >> 0x3c)
  t161 = zext<?>(v7102)
  t162 = zext<?>(v7105)
  t163 = zext<?>(v7113)
  t164 = concat(0x0, ((((~(v6934) & ~(v6938)) == 1) ? 0x1 : 0x0) & ((v7089 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v6934) & ~(v6938)) == 1) ? 0x1 : 0x0) & ((v7089 == 1) ? 0x1 : 0x0)) | (((~(v7076) & ~(v7080)) == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, (((~(v7139) & ~(v7143)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7147)
  t168 = concat(0x0, (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7173)
  t170 = concat(extract<63:8>(v7174), (extract<7:0>(v7173) + zext<?>(v7184)))
  t171 = concat(extract<63:8>(v7174), ((extract<7:0>(v7173) + zext<?>(v7184)) + (((((~(v6934) & ~(v6938)) == 1) ? 0x1 : 0x0) & ((v7089 == 1) ? 0x1 : 0x0)) | (((~(v7076) & ~(v7080)) == 1) ? 0x1 : 0x0))))
  t172 = (v7338 & v7047)
  t173 = zext<?>(v7348)
  t174 = (v7349 << 0x3c)
  t175 = (v7340 - v7358)
  t176 = (v7360 + v7351)
  t177 = (v7378 - v6759)
  t178 = (v7358 + v7386)
  t179 = (v6698 - v7386)
  t180 = (v7476 + v7469)
  t181 = (v7498 - v7478)
  t182 = (v7508 + v7500)
  t183 = (v7510 + v3970)
  t184 = (v7518 * v7536)
  t185 = (v7486 - v7478)
  t186 = (v7550 - v7538)
  t187 = (v7528 + v7552)
  t188 = -(v7478)
  t189 = (v7570 - v7538)
  t190 = (v7600 + v7592)
  t191 = (v7620 - v7610)
  t192 = (v7627 - v7469)
  t193 = (v7635 - v7645)
  t194 = (v7657 + v7649)
  t195 = (v7671 - v7610)
  t196 = (v7673 + v5973)
  t197 = (v7681 - v7645)
  t198 = (v7707 + v7705)
  t199 = (v7610 + v7478)
  t200 = (v7717 + v7645)
  t201 = (v7741 + v7733)
  t202 = (v7823 - v7801)
  t203 = (v7843 + v7841)
  t204 = (v7953 * v7536)
  t205 = (v7959 * v7536)
  t206 = (v7961 + v7965)
  t207 = (v7981 + v7973)
  t208 = (v7973 - v7991)
  t209 = (v8003 + v7995)
  t210 = (v8025 + v8017)
  t211 = (v8039 + v7965)
  t212 = (v7955 + v3016)
  t213 = (v8067 + v7991)
  t214 = (v8107 + v8099)
  t215 = (v8109 + v6113)
  t216 = zext<?>(v8163)
  t217 = zext<?>(v8224)
  t218 = zext<?>(v8555)
  t219 = zext<?>(v8676)
  t220 = zext<?>(v8707)
  t221 = zext<?>(v8828)
  t222 = zext<?>(v8919)
  t223 = (v8972 + v8970)
  t224 = (v9019 + v8970)
  t225 = (v8974 + 0x17fffb669)
  t226 = (v9048 + v9040)
  t227 = (v9086 ^ v9084)
  t228 = (v9097 - v9088)
  t229 = (v9124 + v9116)
  t230 = concat(0x0, (((~(v9159) & ~(v9163)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v9167)
  t232 = concat(0x0, (((~(v9188) & ~(v9192)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, ((v9209 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v9209 == 1) ? 0x1 : 0x0) | (((~(v9159) & ~(v9163)) == 1) ? 0x1 : 0x0)))
  t235 = zext<?>(v9232)
  t236 = (v9233 * v9126)
  t237 = concat(0x0, (((~(v9261) & ~(v9265)) == 1) ? 0x1 : 0x0))
  t238 = (v9280 ^ v9084)
  t239 = (v9282 - v9088)
  t240 = (v9289 - v9235)
  t241 = (v9305 + v9297)
  t242 = (v9307 * v9267)
  t243 = (v9088 + v9082)
  t244 = (v9319 + v9235)
  t245 = (v9327 + v9315)
  t246 = (v9196 ^ v9343)
  t247 = (v9347 * v9343)
  t248 = (v9358 >> 0x3c)
  t249 = (v9367 >> 0x20)
  t250 = (v9369 >> (zext<64>(extract<7:0>(v9360)) & 0x3f))
  t251 = (v9385 ^ v9383)
  t252 = (v9389 * v9383)
  t253 = (v9400 >> 0x3c)
  t254 = (v9409 >> 0x20)
  t255 = (v9411 >> (zext<64>(extract<7:0>(v9402)) & 0x3f))
  t256 = (v9376 ^ v9354)
  t257 = (v9425 * v9343)
  t258 = (v9418 ^ v9396)
  t259 = (v9436 * v9383)
  t260 = (v9432 ^ v9443)
  t261 = (v9454 + v9447)
  t262 = (v9466 ^ v9464)
  t263 = (v9468 * v9464)
  t264 = (v9479 >> 0x3c)
  t265 = (v9488 >> 0x20)
  t266 = (v9490 >> (zext<64>(extract<7:0>(v9481)) & 0x3f))
  t267 = (v9497 ^ v9475)
  t268 = (v9504 * v9464)
  t269 = (v9511 ^ v9443)
  t270 = (v9522 ^ v9515)
  t271 = (v9533 ^ v9531)
  t272 = (v9546 * v9531)
  t273 = (v9557 >> 0x3c)
  t274 = (v9566 >> 0x20)
  t275 = (v9568 >> (zext<64>(extract<7:0>(v9559)) & 0x3f))
  t276 = (v9575 ^ v9553)
  t277 = (v9582 * v9531)
  t278 = (v9589 ^ v9443)
  t279 = (v9600 ^ v9593)
  t280 = (v9602 | v9524)
  t281 = concat(0x0, ((v9621 == 1) ? 0x1 : 0x0))
  t282 = (v9627 ^ v9625)
  t283 = (v9629 * v9625)
  t284 = (v9640 >> 0x3c)
  t285 = (v9649 >> 0x20)
  t286 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
  t287 = (v9658 ^ v9636)
  t288 = (v9665 * v9625)
  t289 = (v9672 ^ v9443)
  t290 = concat(0x0, ((v9698 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v9702)
  t292 = (v9703 * v9456)
  t293 = zext<?>(v10154)
  t294 = (v10173 - v9712)
  t295 = (v10175 * v10155)
  t296 = (v10183 + v9712)
  t297 = (v10535 - v10187)
  t298 = (v10545 + v10537)
  t299 = concat(0x0, ((((~(v9188) & ~(v9192)) == 1) ? 0x1 : 0x0) & 0x1))
  t300 = zext<?>(v10804)
  t301 = zext<?>(v10847)
  t302 = (v10547 * v10848)
  t303 = zext<?>(v10945)
  t304 = zext<?>(v10948)
  t305 = (v10928 + v10187)
  t306 = (v10975 - v10967)
  t307 = -(v10967)
  t308 = (v10977 * v10949)
  t309 = (v11253 ^ v11249)
  t310 = (v11255 * v11249)
  t311 = (v11266 >> 0x3c)
  t312 = (v11275 >> 0x20)
  t313 = (v11277 >> (zext<64>(extract<7:0>(v11268)) & 0x3f))
  t314 = (v11293 ^ v11291)
  t315 = (v11297 * v11291)
  t316 = (v11308 >> 0x3c)
  t317 = (v11317 >> 0x20)
  t318 = (v11319 >> (zext<64>(extract<7:0>(v11310)) & 0x3f))
  t319 = (v11284 ^ v11262)
  t320 = (v11333 * v11249)
  t321 = (v11326 ^ v11304)
  t322 = (v11344 * v11291)
  t323 = (v11351 ^ v11340)
  t324 = (v11362 ^ v11355)
  t325 = (v11373 ^ v11371)
  t326 = (v11375 * v11371)
  t327 = (v11386 >> 0x3c)
  t328 = (v11395 >> 0x20)
  t329 = (v11397 >> (zext<64>(extract<7:0>(v11388)) & 0x3f))
  t330 = (v11404 ^ v11382)
  t331 = (v11411 * v11371)
  t332 = (v11418 ^ v11340)
  t333 = (v11429 ^ v11422)
  t334 = (v11442 ^ v11440)
  t335 = (v11444 * v11440)
  t336 = (v11455 >> 0x3c)
  t337 = (v11464 >> 0x20)
  t338 = (v11466 >> (zext<64>(extract<7:0>(v11457)) & 0x3f))
  t339 = (v11438 | v11364)
  t340 = (v11473 ^ v11451)
  t341 = (v11498 * v11440)
  t342 = (v11505 ^ v11340)
  t343 = (v11516 ^ v11509)
  t344 = concat(0x0, ((v11530 == 1) ? 0x1 : 0x0))
  t345 = (v11525 | v11480)
  t346 = concat(extract<63:8>(v11534), ((v11539 == 0) ? 0x1 : 0x0))
  t347 = concat(extract<63:8>(v10946), 0x0)
  t348 = (v11664 - v10187)
  t349 = (v11666 - v10928)
  t350 = (v11674 - v11682)
  t351 = (v11692 + v11684)
  t352 = (v10985 - v11706)
  t353 = (v11727 + v11719)
  t354 = concat(0x0, ((((~(v9261) & ~(v9265)) == 1) ? 0x1 : 0x0) & v9256))
  t355 = zext<?>(v12008)
  t356 = (v11729 * v12009)
  t357 = (v12041 ^ v12037)
  t358 = (v12043 * v12037)
  t359 = (v12054 >> 0x3c)
  t360 = (v12063 >> 0x20)
  t361 = (v12065 >> (zext<64>(extract<7:0>(v12056)) & 0x3f))
  t362 = (v12081 ^ v12079)
  t363 = (v12083 * v12079)
  t364 = (v12094 >> 0x3c)
  t365 = (v12103 >> 0x20)
  t366 = (v12105 >> (zext<64>(extract<7:0>(v12096)) & 0x3f))
  t367 = (v12072 ^ v12050)
  t368 = (v12119 * v12037)
  t369 = (v12112 ^ v12090)
  t370 = (v12130 * v12079)
  t371 = (v12126 ^ v12137)
  t372 = (v12148 ^ v12141)
  t373 = (v12159 ^ v12157)
  t374 = (v12161 * v12157)
  t375 = (v12172 >> 0x3c)
  t376 = (v12181 >> 0x20)
  t377 = (v12183 >> (zext<64>(extract<7:0>(v12174)) & 0x3f))
  t378 = (v12190 ^ v12168)
  t379 = (v12197 * v12157)
  t380 = (v12204 ^ v12137)
  t381 = (v12215 ^ v12208)
  t382 = (v12217 | v12150)
  t383 = (v12039 ^ v12231)
  t384 = (v12233 * v12231)
  t385 = (v12244 >> 0x3c)
  t386 = (v12253 >> 0x20)
  t387 = (v12255 >> (zext<64>(extract<7:0>(v12246)) & 0x3f))
  t388 = (v12262 ^ v12240)
  t389 = (v12269 * v12231)
  t390 = (v12276 ^ v12137)
  t391 = (v12287 ^ v12280)
  t392 = (v12289 | v12224)
  t393 = concat(extract<63:8>(v12224), ((v12301 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v12353)
  t395 = zext<?>(v12356)
  t396 = (v12384 - v10187)
  t397 = (v12386 - v12394)
  t398 = (v12396 - v10993)
  t399 = (v12412 - v12022)
  t400 = (v12428 + v12420)
  t401 = (v10187 + v9905)
  t402 = (v12438 + v12394)
  t403 = (v12446 + v11706)
  t404 = (v12454 + v12022)
  t405 = (v12470 + v12462)
  t406 = (v12430 * v12364)
  t407 = (v12472 + v12491)
  t408 = concat(extract<63:8>(v12505), (v12007 | ((v9138 == 1) ? 0x1 : 0x0)))
  t409 = concat(extract<63:8>(v12514), ~(extract<7:0>(v12514)))
  t410 = (v12520 - v12518)
  t411 = zext<?>(v12531)
  t412 = zext<?>(v12534)
  t413 = zext<?>(v12552)
  t414 = (v12535 | v12553)
  t415 = (v12555 | v12544)
  t416 = (v12562 * v12522)
  t417 = (v12569 + v12518)
  t418 = (v12593 | v12503)
  t419 = zext<?>(v12629)
  t420 = concat(extract<63:8>(v12573), 0x0)
  t421 = concat(extract<63:8>(v12630), ((v9209 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v12682)
  t423 = zext<?>(v12685)
  t424 = (v12595 | v12544)
  t425 = (v12686 | v12693)
  t426 = (v12730 * v12700)
  t427 = (v12736 + v12732)
  t428 = (v12763 * v12700)
  t429 = (v12776 + v12774)
  t430 = (v12811 + v9387)
  t431 = concat(0x0, ((v12836 == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v12840)
  t433 = (v12841 | v12553)
  t434 = (v12848 | v11223)
  t435 = (v12855 | v11032)
  t436 = (v12862 | v11124)
  t437 = (v12869 | v12876)
  t438 = (v12878 * v12815)
  t439 = (v12885 + v12805)
  t440 = (v12910 - v12518)
  t441 = (v12693 | v12920)
  t442 = (v12922 | v12929)
  t443 = (v12931 * v12912)
  t444 = (v12938 + v12518)
  t445 = (v12961 ^ v9084)
  t446 = (v12972 - v12970)
  t447 = (v12974 + v12963)
  t448 = (v12990 - v12970)
  t449 = (v12992 * v12929)
  t450 = (v12982 - v13000)
  t451 = (v13012 + v13004)
  t452 = (v13014 * v13022)
  t453 = (v13024 + v13000)
  t454 = (v13036 - v13028)
  t455 = (v13046 + v13038)
  t456 = (v13064 - v13028)
  t457 = (v13082 + v13074)
  t458 = (v13084 * v13092)
  t459 = (v12377 - v13028)
  t460 = (v13106 - v13094)
  t461 = (v13122 + v13114)
  t462 = (v13028 + v12970)
  t463 = (v13140 + v13094)
  t464 = (v13156 + v13148)
  t465 = (v13124 * v12876)
  t466 = (v13158 + v13166)
  t467 = (v13193 * v12920)
  t468 = (v13201 * v13189)
  t469 = (v13207 + v13062)
  t470 = (v13219 + v12970)
  t471 = (v13221 + v13062)
  t472 = (v13229 * v13022)
  t473 = (v13241 + v13237)
  t474 = (v13275 + v12970)
  t475 = (v13277 + v10517)
  t476 = (v13304 + v13203)
  t477 = (v13306 * v10848)
  t478 = (v13203 - v13314)
  t479 = (v13326 + v13318)
  t480 = (v13328 * v13022)
  t481 = (v13318 - v13336)
  t482 = (v13348 + v13340)
  t483 = (v13370 + v13362)
  t484 = (v13372 * v13092)
  t485 = (v13362 - v13380)
  t486 = (v13384 + v13189)
  t487 = (v13392 * v12876)
  t488 = (v13211 + v13314)
  t489 = (v13404 + v13336)
  t490 = (v13420 + v13380)
  t491 = (v13428 + v13400)
  t492 = (v13444 + v13436)
  t493 = (v13446 + v12495)
  t494 = extract<63:56>(v2059)
  t495 = extract<55:48>(v2059)
  t496 = extract<47:40>(v2059)
  t497 = extract<39:32>(v2059)
  t498 = extract<31:24>(v2059)
  t499 = extract<23:16>(v2059)
  t500 = extract<15:8>(v2059)
  t501 = extract<63:56>(v2050)
  t502 = extract<55:48>(v2050)
  t503 = extract<47:40>(v2050)
  t504 = extract<39:32>(v2050)
  t505 = extract<31:24>(v2050)
  t506 = extract<23:16>(v2050)
  t507 = extract<15:8>(v2050)
  t508 = extract<63:56>(v2056)
  t509 = extract<55:48>(v2056)
  t510 = extract<47:40>(v2056)
  t511 = extract<39:32>(v2056)
  t512 = extract<31:24>(v2056)
  t513 = extract<23:16>(v2056)
  t514 = extract<15:8>(v2056)
  t515 = extract<63:56>(v2048)
  t516 = extract<55:48>(v2048)
  t517 = extract<47:40>(v2048)
  t518 = extract<39:32>(v2048)
  t519 = extract<31:24>(v2048)
  t520 = extract<23:16>(v2048)
  t521 = extract<15:8>(v2048)
  t522 = extract<63:56>(v2049)
  t523 = extract<55:48>(v2049)
  t524 = extract<47:40>(v2049)
  t525 = extract<39:32>(v2049)
  t526 = extract<31:24>(v2049)
  t527 = extract<23:16>(v2049)
  t528 = extract<15:8>(v2049)
  t529 = extract<63:56>(v2055)
  t530 = extract<55:48>(v2055)
  t531 = extract<47:40>(v2055)
  t532 = extract<39:32>(v2055)
  t533 = extract<31:24>(v2055)
  t534 = extract<23:16>(v2055)
  t535 = extract<15:8>(v2055)
  t536 = extract<63:56>(v2054)
  t537 = extract<55:48>(v2054)
  t538 = extract<47:40>(v2054)
  t539 = extract<39:32>(v2054)
  t540 = extract<31:24>(v2054)
  t541 = extract<23:16>(v2054)
  t542 = extract<15:8>(v2054)
  t543 = extract<63:56>(v2051)
  t544 = extract<55:48>(v2051)
  t545 = extract<47:40>(v2051)
  t546 = extract<39:32>(v2051)
  t547 = extract<31:24>(v2051)
  t548 = extract<23:16>(v2051)
  t549 = extract<15:8>(v2051)
  t550 = extract<63:56>(v2247)
  t551 = extract<55:48>(v2247)
  t552 = extract<47:40>(v2247)
  t553 = extract<39:32>(v2247)
  t554 = extract<31:24>(v2247)
  t555 = extract<23:16>(v2247)
  t556 = extract<15:8>(v2247)
  t557 = extract<63:56>(v2058)
  t558 = extract<55:48>(v2058)
  t559 = extract<47:40>(v2058)
  t560 = extract<39:32>(v2058)
  t561 = extract<31:24>(v2058)
  t562 = extract<23:16>(v2058)
  t563 = extract<15:8>(v2058)
  t564 = extract<63:56>(v2053)
  t565 = extract<55:48>(v2053)
  t566 = extract<47:40>(v2053)
  t567 = extract<39:32>(v2053)
  t568 = extract<31:24>(v2053)
  t569 = extract<23:16>(v2053)
  t570 = extract<15:8>(v2053)
  t571 = extract<63:56>(v2057)
  t572 = extract<55:48>(v2057)
  t573 = extract<47:40>(v2057)
  t574 = extract<39:32>(v2057)
  t575 = extract<31:24>(v2057)
  t576 = extract<23:16>(v2057)
  t577 = extract<15:8>(v2057)
  t578 = extract<63:56>(v2831)
  t579 = extract<55:48>(v2831)
  t580 = extract<47:40>(v2831)
  t581 = extract<39:32>(v2831)
  t582 = extract<31:24>(v2831)
  t583 = extract<23:16>(v2831)
  t584 = extract<15:8>(v2831)
  t585 = extract<63:56>(v3003)
  t586 = extract<55:48>(v3003)
  t587 = extract<47:40>(v3003)
  t588 = extract<39:32>(v3003)
  t589 = extract<31:24>(v3003)
  t590 = extract<23:16>(v3003)
  t591 = extract<15:8>(v3003)
  t592 = extract<63:56>(v3029)
  t593 = extract<55:48>(v3029)
  t594 = extract<47:40>(v3029)
  t595 = extract<39:32>(v3029)
  t596 = extract<31:24>(v3029)
  t597 = extract<23:16>(v3029)
  t598 = extract<15:8>(v3029)
  t599 = extract<63:56>(v3042)
  t600 = extract<55:48>(v3042)
  t601 = extract<47:40>(v3042)
  t602 = extract<39:32>(v3042)
  t603 = extract<31:24>(v3042)
  t604 = extract<23:16>(v3042)
  t605 = extract<15:8>(v3042)
  t606 = extract<63:56>(v3055)
  t607 = extract<55:48>(v3055)
  t608 = extract<47:40>(v3055)
  t609 = extract<39:32>(v3055)
  t610 = extract<31:24>(v3055)
  t611 = extract<23:16>(v3055)
  t612 = extract<15:8>(v3055)
  t613 = extract<63:56>(v3068)
  t614 = extract<55:48>(v3068)
  t615 = extract<47:40>(v3068)
  t616 = extract<39:32>(v3068)
  t617 = extract<31:24>(v3068)
  t618 = extract<23:16>(v3068)
  t619 = extract<15:8>(v3068)
  t620 = extract<63:56>(v3083)
  t621 = extract<55:48>(v3083)
  t622 = extract<47:40>(v3083)
  t623 = extract<39:32>(v3083)
  t624 = extract<31:24>(v3083)
  t625 = extract<23:16>(v3083)
  t626 = extract<15:8>(v3083)
  t627 = extract<63:56>(v3109)
  t628 = extract<55:48>(v3109)
  t629 = extract<47:40>(v3109)
  t630 = extract<39:32>(v3109)
  t631 = extract<31:24>(v3109)
  t632 = extract<23:16>(v3109)
  t633 = extract<15:8>(v3109)
  t634 = extract<63:56>(v3122)
  t635 = extract<55:48>(v3122)
  t636 = extract<47:40>(v3122)
  t637 = extract<39:32>(v3122)
  t638 = extract<31:24>(v3122)
  t639 = extract<23:16>(v3122)
  t640 = extract<15:8>(v3122)
  t641 = extract<63:56>(v3970)
  t642 = extract<55:48>(v3970)
  t643 = extract<47:40>(v3970)
  t644 = extract<39:32>(v3970)
  t645 = extract<31:24>(v3970)
  t646 = extract<23:16>(v3970)
  t647 = extract<15:8>(v3970)
  t648 = (v4065 - v4072)
  t649 = (extract<31:0>(v4084) & extract<31:0>(v4012))
  t650 = extract<63:56>(v4087)
  t651 = extract<55:48>(v4087)
  t652 = extract<47:40>(v4087)
  t653 = extract<39:32>(v4087)
  t654 = extract<31:24>(v4086)
  t655 = extract<23:16>(v4086)
  t656 = extract<15:8>(v4086)
  t657 = extract<63:56>(v4658)
  t658 = extract<55:48>(v4658)
  t659 = extract<47:40>(v4658)
  t660 = extract<39:32>(v4658)
  t661 = extract<31:24>(v4658)
  t662 = extract<23:16>(v4658)
  t663 = extract<15:8>(v4658)
  t664 = extract<63:56>(v4792)
  t665 = extract<55:48>(v4792)
  t666 = extract<47:40>(v4792)
  t667 = extract<39:32>(v4792)
  t668 = extract<31:24>(v4792)
  t669 = extract<23:16>(v4792)
  t670 = extract<15:8>(v4792)
  t671 = (v5291 - v5298)
  t672 = (v5363 - v5370)
  t673 = ((v5378 == 1) ? 0x1 : 0x0)
  t674 = (v5437 - v5444)
  t675 = ((v5452 == 1) ? 0x1 : 0x0)
  t676 = extract<63:56>(v5511)
  t677 = extract<55:48>(v5511)
  t678 = extract<47:40>(v5511)
  t679 = extract<39:32>(v5511)
  t680 = extract<31:24>(v5511)
  t681 = extract<23:16>(v5511)
  t682 = extract<15:8>(v5511)
  t683 = extract<31:0>(v5380)
  t684 = ((((v5378 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)) & ((v5452 == 1) ? 0x1 : 0x0))
  t685 = zext<?>(v5694)
  t686 = extract<63:56>(v6113)
  t687 = extract<55:48>(v6113)
  t688 = extract<47:40>(v6113)
  t689 = extract<39:32>(v6113)
  t690 = extract<31:24>(v6113)
  t691 = extract<23:16>(v6113)
  t692 = extract<15:8>(v6113)
  t693 = ((((v5452 == 1) ? 0x1 : 0x0) & ((v5306 == 1) ? 0x1 : 0x0)) & ((v5378 == 1) ? 0x1 : 0x0))
  t694 = zext<?>(v6525)
  t695 = (v6526 | 0x2311bd23)
  t696 = extract<31:0>(v6614)
  t697 = (v6616 & 0x3fff8000)
  t698 = (v6629 & 0x7fff)
  t699 = (0x3fff8000 & extract<31:0>(v6640))
  t700 = (extract<31:0>(v6640) & 0x7fff)
  t701 = extract<63:56>(v6685)
  t702 = extract<55:48>(v6685)
  t703 = extract<47:40>(v6685)
  t704 = extract<39:32>(v6685)
  t705 = extract<31:24>(v6685)
  t706 = extract<23:16>(v6685)
  t707 = extract<15:8>(v6685)
  t708 = (v6632 << 0x2)
  t709 = extract<31:0>((v6775 + (v6775 * 0x8)))
  t710 = extract<31:24>((v6775 + (v6775 * 0x8)))
  t711 = extract<23:16>((v6775 + (v6775 * 0x8)))
  t712 = extract<15:8>((v6775 + (v6775 * 0x8)))
  t713 = (v6619 >> 0xd)
  t714 = extract<31:0>((v6793 + (v6793 * 0x8)))
  t715 = (v6800 << 0xf)
  t716 = (v6805 + v6782)
  t717 = (v6813 + 0x60)
  t718 = (v6813 & 0x3ffffffc)
  t719 = (v6813 & 0x3fffffff)
  t720 = (v6826 & 0x3fffffff)
  t721 = (v6655 << 0x2)
  t722 = (v6647 >> 0xd)
  t723 = extract<31:0>((v6897 + (v6897 * 0x8)))
  t724 = (v6904 << 0xf)
  t725 = (v6800 >> 0xf)
  t726 = -(v6847)
  t727 = extract<31:0>((v6889 + (v6889 * 0x8)))
  t728 = extract<31:24>((v6889 + (v6889 * 0x8)))
  t729 = extract<23:16>((v6889 + (v6889 * 0x8)))
  t730 = extract<15:8>((v6889 + (v6889 * 0x8)))
  t731 = (v6909 + v6940)
  t732 = (0x3ffffffc & v6952)
  t733 = (v6839 - v6782)
  t734 = ((v6952 + v6917) + zext<?>(v6971))
  t735 = (v6977 & 0x3fffffff)
  t736 = (v6977 + extract<31:0>(v6950))
  t737 = (v6996 & 0x3fffffff)
  t738 = (v6855 - v6847)
  t739 = (v6996 + zext<?>(v7017))
  t740 = (0x3fffffff & v7023)
  t741 = extract<63:56>(v7047)
  t742 = extract<55:48>(v7047)
  t743 = extract<47:40>(v7047)
  t744 = extract<39:32>(v7047)
  t745 = extract<31:24>(v7047)
  t746 = extract<23:16>(v7047)
  t747 = extract<15:8>(v7047)
  t748 = -(v7007)
  t749 = extract<31:0>((v7095 + (v7095 * 0x8)))
  t750 = (v6904 >> 0xf)
  t751 = extract<31:0>((v7106 + (v7103 * 0x4)))
  t752 = (v6940 - v6961)
  t753 = (extract<31:0>(v7145) + v7113)
  t754 = (v6961 - v6988)
  t755 = (extract<31:0>(v7171) + v7147)
  t756 = (v7032 - v7007)
  t757 = extract<63:56>(v7192)
  t758 = extract<55:48>(v7192)
  t759 = extract<47:40>(v7192)
  t760 = extract<39:32>(v7192)
  t761 = extract<31:24>(v7192)
  t762 = extract<23:16>(v7192)
  t763 = extract<15:8>(v7192)
  t764 = ((extract<7:0>(v7173) + zext<?>(v7184)) + (((((~(v6934) & ~(v6938)) == 1) ? 0x1 : 0x0) & ((v7089 == 1) ? 0x1 : 0x0)) | (((~(v7076) & ~(v7080)) == 1) ? 0x1 : 0x0)))
  t765 = zext<?>(v7347)
  t766 = extract<63:56>(v7446)
  t767 = extract<55:48>(v7446)
  t768 = extract<47:40>(v7446)
  t769 = extract<39:32>(v7446)
  t770 = extract<31:24>(v7446)
  t771 = extract<23:16>(v7446)
  t772 = extract<15:8>(v7446)
  t773 = extract<63:56>(v7755)
  t774 = extract<55:48>(v7755)
  t775 = extract<47:40>(v7755)
  t776 = extract<39:32>(v7755)
  t777 = extract<31:24>(v7755)
  t778 = extract<23:16>(v7755)
  t779 = extract<15:8>(v7755)
  t780 = concat(v7764, v7765, v7766, v7767, v7768, v7769, v7770, v7771, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t781 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7455, v7456, v7457, v7458, v7459, v7460, v7461, v7462)
  t782 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t783 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t784 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t785 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t786 = concat(v7208, v7209, v7210, v7211, v7212, v7213, v7214, v7215, v7195, v7196, v7197, v7198, v7199, v7200, v7201, v7202)
  t787 = extract<63:56>(v8974)
  t788 = extract<55:48>(v8974)
  t789 = extract<47:40>(v8974)
  t790 = extract<39:32>(v8974)
  t791 = extract<31:24>(v8974)
  t792 = extract<23:16>(v8974)
  t793 = extract<15:8>(v8974)
  t794 = extract<63:56>(v9021)
  t795 = extract<55:48>(v9021)
  t796 = extract<47:40>(v9021)
  t797 = extract<39:32>(v9021)
  t798 = extract<31:24>(v9021)
  t799 = extract<23:16>(v9021)
  t800 = extract<15:8>(v9021)
  t801 = extract<63:56>(v8133)
  t802 = extract<55:48>(v8133)
  t803 = extract<47:40>(v8133)
  t804 = extract<39:32>(v8133)
  t805 = extract<31:24>(v8133)
  t806 = extract<23:16>(v8133)
  t807 = extract<15:8>(v8133)
  t808 = (v9084 - v9134)
  t809 = ((v9138 == 1) ? 0x1 : 0x0)
  t810 = (v9084 - v9148)
  t811 = extract<31:0>(v9165)
  t812 = (v9084 - v9177)
  t813 = (v9084 - v9198)
  t814 = ((v9209 == 1) ? 0x1 : 0x0)
  t815 = extract<31:0>(v9215)
  t816 = (((v9209 == 1) ? 0x1 : 0x0) | (((~(v9159) & ~(v9163)) == 1) ? 0x1 : 0x0))
  t817 = zext<?>(v9231)
  t818 = extract<63:56>(v9084)
  t819 = extract<55:48>(v9084)
  t820 = extract<47:40>(v9084)
  t821 = extract<39:32>(v9084)
  t822 = extract<31:24>(v9084)
  t823 = extract<23:16>(v9084)
  t824 = extract<15:8>(v9084)
  t825 = (v9084 - v9239)
  t826 = extract<63:56>(v9387)
  t827 = extract<55:48>(v9387)
  t828 = extract<47:40>(v9387)
  t829 = extract<39:32>(v9387)
  t830 = extract<31:24>(v9387)
  t831 = extract<23:16>(v9387)
  t832 = extract<15:8>(v9387)
  t833 = (v9676 - v9683)
  t834 = (extract<31:0>(v9700) & extract<31:0>(v9623))
  t835 = extract<63:56>(v9905)
  t836 = extract<55:48>(v9905)
  t837 = extract<47:40>(v9905)
  t838 = extract<39:32>(v9905)
  t839 = extract<31:24>(v9905)
  t840 = extract<23:16>(v9905)
  t841 = extract<15:8>(v9905)
  t842 = extract<63:56>(v9918)
  t843 = extract<55:48>(v9918)
  t844 = extract<47:40>(v9918)
  t845 = extract<39:32>(v9918)
  t846 = extract<31:24>(v9918)
  t847 = extract<23:16>(v9918)
  t848 = extract<15:8>(v9918)
  t849 = extract<63:56>(v9931)
  t850 = extract<55:48>(v9931)
  t851 = extract<47:40>(v9931)
  t852 = extract<39:32>(v9931)
  t853 = extract<31:24>(v9931)
  t854 = extract<23:16>(v9931)
  t855 = extract<15:8>(v9931)
  t856 = extract<63:56>(v9970)
  t857 = extract<55:48>(v9970)
  t858 = extract<47:40>(v9970)
  t859 = extract<39:32>(v9970)
  t860 = extract<31:24>(v9970)
  t861 = extract<23:16>(v9970)
  t862 = extract<15:8>(v9970)
  t863 = extract<63:56>(v9983)
  t864 = extract<55:48>(v9983)
  t865 = extract<47:40>(v9983)
  t866 = extract<39:32>(v9983)
  t867 = extract<31:24>(v9983)
  t868 = extract<23:16>(v9983)
  t869 = extract<15:8>(v9983)
  t870 = (0x1 & extract<31:0>(v9194))
  t871 = extract<63:56>(v10155)
  t872 = extract<55:48>(v10155)
  t873 = extract<47:40>(v10155)
  t874 = extract<39:32>(v10155)
  t875 = extract<31:24>(v10154)
  t876 = extract<23:16>(v10154)
  t877 = extract<15:8>(v10154)
  t878 = ((((~(v9188) & ~(v9192)) == 1) ? 0x1 : 0x0) & 0x1)
  t879 = zext<?>(v10803)
  t880 = (0x1 & v10804)
  t881 = extract<63:56>(v10848)
  t882 = extract<55:48>(v10848)
  t883 = extract<47:40>(v10848)
  t884 = extract<39:32>(v10848)
  t885 = extract<31:24>(v10847)
  t886 = extract<23:16>(v10847)
  t887 = extract<15:8>(v10847)
  t888 = extract<63:56>(v10928)
  t889 = extract<55:48>(v10928)
  t890 = extract<47:40>(v10928)
  t891 = extract<39:32>(v10928)
  t892 = extract<31:24>(v10928)
  t893 = extract<23:16>(v10928)
  t894 = extract<15:8>(v10928)
  t895 = (extract<31:0>(v10943) & v10945)
  t896 = extract<63:56>(v10949)
  t897 = extract<55:48>(v10949)
  t898 = extract<47:40>(v10949)
  t899 = extract<39:32>(v10949)
  t900 = extract<31:24>(v10948)
  t901 = extract<23:16>(v10948)
  t902 = extract<15:8>(v10948)
  t903 = extract<63:56>(v10993)
  t904 = extract<55:48>(v10993)
  t905 = extract<47:40>(v10993)
  t906 = extract<39:32>(v10993)
  t907 = extract<31:24>(v10993)
  t908 = extract<23:16>(v10993)
  t909 = extract<15:8>(v10993)
  t910 = extract<63:56>(v11480)
  t911 = extract<55:48>(v11480)
  t912 = extract<47:40>(v11480)
  t913 = extract<39:32>(v11480)
  t914 = extract<31:24>(v11480)
  t915 = extract<23:16>(v11480)
  t916 = extract<15:8>(v11480)
  t917 = extract<63:56>(v11706)
  t918 = extract<55:48>(v11706)
  t919 = extract<47:40>(v11706)
  t920 = extract<39:32>(v11706)
  t921 = extract<31:24>(v11706)
  t922 = extract<23:16>(v11706)
  t923 = extract<15:8>(v11706)
  t924 = ((((~(v9261) & ~(v9265)) == 1) ? 0x1 : 0x0) & v9256)
  t925 = zext<?>(v12007)
  t926 = extract<63:56>(v12009)
  t927 = extract<55:48>(v12009)
  t928 = extract<47:40>(v12009)
  t929 = extract<39:32>(v12009)
  t930 = extract<31:24>(v12008)
  t931 = extract<23:16>(v12008)
  t932 = extract<15:8>(v12008)
  t933 = ((v12301 == 1) ? 0x1 : 0x0)
  t934 = zext<?>(v12352)
  t935 = (v12353 & concat(v9274, v9275, v9276, v9277))
  t936 = extract<63:56>(v12364)
  t937 = extract<55:48>(v12364)
  t938 = extract<47:40>(v12364)
  t939 = extract<39:32>(v12364)
  t940 = extract<31:24>(v12356)
  t941 = extract<23:16>(v12356)
  t942 = extract<15:8>(v12356)
  t943 = ~(extract<7:0>(v12514))
  t944 = zext<?>(v12530)
  t945 = (v12531 & 0x1)
  t946 = (v12007 | ((v9138 == 1) ? 0x1 : 0x0))
  t947 = zext<?>(v12551)
  t948 = extract<63:56>(v12495)
  t949 = extract<55:48>(v12495)
  t950 = extract<47:40>(v12495)
  t951 = extract<39:32>(v12495)
  t952 = extract<31:24>(v12495)
  t953 = extract<23:16>(v12495)
  t954 = extract<15:8>(v12495)
  t955 = extract<63:56>(v12573)
  t956 = extract<55:48>(v12573)
  t957 = extract<47:40>(v12573)
  t958 = extract<39:32>(v12573)
  t959 = extract<31:24>(v12573)
  t960 = extract<23:16>(v12573)
  t961 = extract<15:8>(v12573)
  t962 = zext<?>(v12681)
  t963 = (v12682 & v12629)
  t964 = (extract<31:0>(v11532) & extract<31:0>(v12838))
  t965 = extract<63:56>(v12889)
  t966 = extract<55:48>(v12889)
  t967 = extract<47:40>(v12889)
  t968 = extract<39:32>(v12889)
  t969 = extract<31:24>(v12889)
  t970 = extract<23:16>(v12889)
  t971 = extract<15:8>(v12889)
  t972 = extract<63:56>(v12942)
  t973 = extract<55:48>(v12942)
  t974 = extract<47:40>(v12942)
  t975 = extract<39:32>(v12942)
  t976 = extract<31:24>(v12942)
  t977 = extract<23:16>(v12942)
  t978 = extract<15:8>(v12942)
  t979 = extract<63:56>(v13170)
  t980 = extract<55:48>(v13170)
  t981 = extract<47:40>(v13170)
  t982 = extract<39:32>(v13170)
  t983 = extract<31:24>(v13170)
  t984 = extract<23:16>(v13170)
  t985 = extract<15:8>(v13170)
  t986 = extract<63:56>(v13243)
  t987 = extract<55:48>(v13243)
  t988 = extract<47:40>(v13243)
  t989 = extract<39:32>(v13243)
  t990 = extract<31:24>(v13243)
  t991 = extract<23:16>(v13243)
  t992 = extract<15:8>(v13243)
  t993 = extract<63:56>(v13285)
  t994 = extract<55:48>(v13285)
  t995 = extract<47:40>(v13285)
  t996 = extract<39:32>(v13285)
  t997 = extract<31:24>(v13285)
  t998 = extract<23:16>(v13285)
  t999 = extract<15:8>(v13285)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180050186: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a12ddc: mov rbp, rsp
    rbp = v2796;

    // 0x180a12de6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a12df1: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180a12df9: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x180a12e5a: mov rdi, rsi
    rdi = v2921;

    // 0x180a12e5d: sub rdi, r10
    rdi = t1;

    // 0x180a12e60: mov rax, rdi
    rax = v2925;

    // 0x180a12e63: sub rax, rdx
    rax = t2;

    // 0x180a12e70: add r8, rax
    r8 = t3;

    // 0x180a12e77: add rdx, r10
    rdx = t4;

    // 0x180a12e81: add rdx, r8
    rdx = v2957;

    // 0x180a12e9e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a12ea7: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a12eb3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a12ebc: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180a12ecb: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a12eda: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180a12ee9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180a12ef1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180a12f0f: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180a12f1e: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180a12f45: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180a12f54: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x180a12f63: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2742;

    // 0x180a12f8a: sub rdi, rdx
    rdi = t5;

    // 0x180a12f97: add r8, rdi
    r8 = t6;

    // 0x180a12f9e: add rdx, r10
    rdx = t7;

    // 0x180a12fa1: add rdx, r8
    rdx = v3244;

    // 0x180a12fc3: mov rdx, rsi
    rdx = v3273;

    // 0x180a12fdd: add r8, rdi
    r8 = v3305;

    // 0x180a12ff1: mov rdx, rsi
    rdx = v3273;

    // 0x180a1300b: add r8, rdi
    r8 = v3365;

    // 0x180a1301f: mov rdx, rsi
    rdx = v3273;

    // 0x180a13039: add r8, rdi
    r8 = v3425;

    // 0x180a1304d: mov rdx, rsi
    rdx = v3273;

    // 0x180a13067: add r8, rdi
    r8 = v3485;

    // 0x180a13078: mov rdi, r11
    rdi = v2833;

    // 0x180a1307e: mov rdx, rsi
    rdx = v3273;

    // 0x180a13098: add r14, r11
    r14 = v3547;

    // 0x180a130a8: mov rdx, rsi
    rdx = v3273;

    // 0x180a130c2: add r10, rbx
    r10 = v3596;

    // 0x180a130d9: mov rdx, rsi
    rdx = v3273;

    // 0x180a130f3: add rbx, r15
    rbx = v3656;

    // 0x180a1311a: add r13, rdx
    r13 = v3703;

    // 0x180a13127: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3003;

    // 0x180a1312b: mov r15, rdi
    r15 = v3721;

    // 0x180a1312e: xor r15, rsi
    r15 = t8;

    // 0x180a13131: imul r15, rsi
    r15 = t9;

    // 0x180a13135: mov rcx, r15
    rcx = v3732;

    // 0x180a13138: shr rcx, 0x3c
    rcx = t10;

    // 0x180a1313c: mov rax, r15
    rax = v3732;

    // 0x180a1313f: shr rax, 0x20
    rax = t11;

    // 0x180a13143: shr rax, cl
    rax = t12;

    // 0x180a13157: mov r12, rdi
    r12 = v3721;

    // 0x180a1315a: mov r8, rdi
    r8 = v3721;

    // 0x180a1315d: xor r12, rdx
    r12 = t13;

    // 0x180a13160: imul r12, rdx
    r12 = t14;

    // 0x180a13164: mov rcx, r12
    rcx = v3785;

    // 0x180a13167: shr rcx, 0x3c
    rcx = t15;

    // 0x180a1316b: mov rdi, r12
    rdi = v3785;

    // 0x180a1316e: shr rdi, 0x20
    rdi = t16;

    // 0x180a13172: shr rdi, cl
    rdi = t17;

    // 0x180a13175: xor rax, r15
    rax = t18;

    // 0x180a13178: imul rax, rsi
    rax = t19;

    // 0x180a1317c: xor rdi, r12
    rdi = t20;

    // 0x180a1317f: imul rdi, rdx
    rdi = t21;

    // 0x180a1318d: mov r15, r8
    r15 = v3776;

    // 0x180a13190: xor r15, rdx
    r15 = t22;

    // 0x180a13193: imul r15, rdx
    r15 = t23;

    // 0x180a13197: mov rcx, r15
    rcx = v3847;

    // 0x180a1319a: shr rcx, 0x3c
    rcx = t24;

    // 0x180a1319e: mov rsi, r15
    rsi = v3847;

    // 0x180a131a1: shr rsi, 0x20
    rsi = t25;

    // 0x180a131a5: shr rsi, cl
    rsi = t26;

    // 0x180a131a8: xor rsi, r15
    rsi = t27;

    // 0x180a131ab: imul rsi, rdx
    rsi = t28;

    // 0x180a131af: xor rsi, rdi
    rsi = t29;

    // 0x180a131bc: mov r15, r8
    r15 = v3776;

    // 0x180a131bf: xor r15, rdx
    r15 = t30;

    // 0x180a131c2: imul r15, rdx
    r15 = t31;

    // 0x180a131c6: mov rcx, r15
    rcx = v3905;

    // 0x180a131c9: shr rcx, 0x3c
    rcx = t32;

    // 0x180a131cd: mov r12, r15
    r12 = v3905;

    // 0x180a131d0: shr r12, 0x20
    r12 = t33;

    // 0x180a131d4: shr r12, cl
    r12 = t34;

    // 0x180a131e1: xor rcx, rsi
    rcx = t35;

    // 0x180a131e4: xor r12, r15
    r12 = t36;

    // 0x180a131e7: imul r12, rdx
    r12 = t37;

    // 0x180a131eb: xor r12, rdi
    r12 = t38;

    // 0x180a131f8: xor rdx, r12
    rdx = t39;

    // 0x180a131fb: xor rax, rdi
    rax = t40;

    // 0x180a1320f: add r11, rax
    r11 = t41;

    // 0x180a13215: or rdx, rcx
    rdx = t42;

    // 0x180a13218: sete r15b
    r15 = t43;

    // 0x180a13226: mov rax, r8
    rax = v3776;

    // 0x180a13229: xor rax, rdx
    rax = t44;

    // 0x180a1322c: imul rax, rdx
    rax = t45;

    // 0x180a13230: mov rcx, rax
    rcx = v4025;

    // 0x180a13233: shr rcx, 0x3c
    rcx = t46;

    // 0x180a13237: mov r12, rax
    r12 = v4025;

    // 0x180a1323a: shr r12, 0x20
    r12 = t47;

    // 0x180a1323e: shr r12, cl
    r12 = t48;

    // 0x180a13241: xor r12, rax
    r12 = t49;

    // 0x180a13244: imul r12, rdx
    r12 = t50;

    // 0x180a13248: xor r12, rdi
    r12 = t51;

    // 0x180a1325e: sete r9b
    r9 = t52;

    // 0x180a13262: and r9d, r15d
    r9 = t53;

    // 0x180a13276: mov r8, qword ptr [rbp - 0x20]
    r8 = v3187;

    // 0x180a1327a: mov rax, r8
    rax = v4107;

    // 0x180a13284: mov rcx, rax
    rcx = v4118;

    // 0x180a1328b: mov r15, rax
    r15 = v4118;

    // 0x180a1329f: mov rdx, r8
    rdx = v4107;

    // 0x180a132a9: mov rcx, rdx
    rcx = v4158;

    // 0x180a132b0: mov rsi, rdx
    rsi = v4158;

    // 0x180a132e2: mov rdi, r8
    rdi = v4107;

    // 0x180a132ec: mov rcx, rdi
    rcx = v4236;

    // 0x180a132f3: mov r15, rdi
    r15 = v4236;

    // 0x180a13314: imul r11, r9
    r11 = t54;

    // 0x180a1332c: mov rdx, r8
    rdx = v4107;

    // 0x180a1332f: mov r9, r8
    r9 = v4107;

    // 0x180a13339: mov rcx, rdx
    rcx = v4325;

    // 0x180a13340: mov rdi, rdx
    rdi = v4325;

    // 0x180a1336b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3313;

    // 0x180a13384: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3373;

    // 0x180a1339d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3433;

    // 0x180a133b3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3493;

    // 0x180a13417: mov rdi, rax
    rdi = v4503;

    // 0x180a13428: mov rdx, r9
    rdx = v4316;

    // 0x180a13432: mov rcx, rdx
    rcx = v4534;

    // 0x180a13439: mov r10, rdx
    r10 = v4534;

    // 0x180a13454: mov rax, r10
    rax = v4574;

    // 0x180a13457: sub rax, r11
    rax = t55;

    // 0x180a13464: add rcx, rax
    rcx = t56;

    // 0x180a1346b: mov r10, rcx
    r10 = v4612;

    // 0x180a13478: mov rsi, r8
    rsi = v4497;

    // 0x180a1347b: xor rsi, rdx
    rsi = v4618;

    // 0x180a13482: mov rcx, rsi
    rcx = v4629;

    // 0x180a13489: mov rax, rsi
    rax = v4629;

    // 0x180a13493: add r10, r11
    r10 = v4292;

    // 0x180a134a7: mov rsi, r8
    rsi = v4497;

    // 0x180a134aa: xor rsi, rdx
    rsi = v4677;

    // 0x180a134b1: mov rcx, rsi
    rcx = v4688;

    // 0x180a134b8: mov rdi, rsi
    rdi = v4688;

    // 0x180a134c9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3514;

    // 0x180a134da: mov r14, rcx
    r14 = v4728;

    // 0x180a134f0: sub rcx, r10
    rcx = t57;

    // 0x180a134f7: imul rcx, rdx
    rcx = v4769;

    // 0x180a134fb: mov r11, rcx
    r11 = v4788;

    // 0x180a1351c: mov rdi, r8
    rdi = v4497;

    // 0x180a1351f: mov r9, r8
    r9 = v4497;

    // 0x180a13522: xor rdi, rsi
    rdi = v4814;

    // 0x180a13529: mov rcx, rdi
    rcx = v4827;

    // 0x180a13530: mov r8, rdi
    r8 = v4827;

    // 0x180a13565: mov rdi, r9
    rdi = v4818;

    // 0x180a1356f: xor rdi, rsi
    rdi = v4896;

    // 0x180a13576: mov rcx, rdi
    rcx = v4918;

    // 0x180a1357d: mov r8, rdi
    r8 = v4918;

    // 0x180a135b5: mov rdi, rdx
    rdi = v4994;

    // 0x180a135c6: mov rsi, r9
    rsi = v4818;

    // 0x180a135c9: xor rsi, rdx
    rsi = v5014;

    // 0x180a135d0: mov rcx, rsi
    rcx = v5025;

    // 0x180a135d7: mov r8, rsi
    r8 = v5025;

    // 0x180a135f2: add r10, r11
    r10 = t58;

    // 0x180a135fc: mov rax, r8
    rax = v5065;

    // 0x180a135ff: sub rax, r10
    rax = t59;

    // 0x180a1360c: add r13, rax
    r13 = t60;

    // 0x180a1361d: sub rcx, r10
    rcx = t61;

    // 0x180a13620: sub rcx, r13
    rcx = v5128;

    // 0x180a13623: mov r15, rcx
    r15 = v5136;

    // 0x180a13630: mov r8, qword ptr [rbp - 0x38]
    r8 = v3029;

    // 0x180a13634: mov rdi, r8
    rdi = v5148;

    // 0x180a13637: xor rdi, rsi
    rdi = t62;

    // 0x180a1363a: imul rdi, rsi
    rdi = t63;

    // 0x180a1363e: mov rcx, rdi
    rcx = v5159;

    // 0x180a13641: shr rcx, 0x3c
    rcx = t64;

    // 0x180a13645: mov rdx, rdi
    rdx = v5159;

    // 0x180a13648: shr rdx, 0x20
    rdx = t65;

    // 0x180a1364c: shr rdx, cl
    rdx = t66;

    // 0x180a13659: mov rbx, r8
    rbx = v5148;

    // 0x180a1365c: xor rbx, r9
    rbx = t67;

    // 0x180a1365f: imul rbx, r9
    rbx = t68;

    // 0x180a13663: mov rcx, rbx
    rcx = v5199;

    // 0x180a13666: shr rcx, 0x3c
    rcx = t69;

    // 0x180a1366a: mov rax, rbx
    rax = v5199;

    // 0x180a1366d: shr rax, 0x20
    rax = t70;

    // 0x180a13671: shr rax, cl
    rax = t71;

    // 0x180a13674: xor rdx, rdi
    rdx = t72;

    // 0x180a13677: imul rdx, rsi
    rdx = t73;

    // 0x180a1367b: xor rax, rbx
    rax = t74;

    // 0x180a1367e: imul rax, r9
    rax = t75;

    // 0x180a13697: mov r9, r15
    r9 = v5274;

    // 0x180a136a1: xor rdx, rax
    rdx = t76;

    // 0x180a136bf: mov rsi, r8
    rsi = v5148;

    // 0x180a136c2: xor rsi, rdx
    rsi = t77;

    // 0x180a136c5: imul rsi, rdx
    rsi = t78;

    // 0x180a136c9: mov rcx, rsi
    rcx = v5323;

    // 0x180a136cc: shr rcx, 0x3c
    rcx = t79;

    // 0x180a136d0: mov rdi, rsi
    rdi = v5323;

    // 0x180a136d3: shr rdi, 0x20
    rdi = t80;

    // 0x180a136d7: shr rdi, cl
    rdi = t81;

    // 0x180a136da: xor rdi, rsi
    rdi = t82;

    // 0x180a136dd: imul rdi, rdx
    rdi = t83;

    // 0x180a136e1: xor rdi, rax
    rdi = t84;

    // 0x180a136f1: sete r15b
    r15 = t85;

    // 0x180a13703: mov rsi, r8
    rsi = v5148;

    // 0x180a13706: xor rsi, rdx
    rsi = t86;

    // 0x180a13709: imul rsi, rdx
    rsi = t87;

    // 0x180a1370d: mov rcx, rsi
    rcx = v5397;

    // 0x180a13710: shr rcx, 0x3c
    rcx = t88;

    // 0x180a13714: mov rdi, rsi
    rdi = v5397;

    // 0x180a13717: shr rdi, 0x20
    rdi = t89;

    // 0x180a1371b: shr rdi, cl
    rdi = t90;

    // 0x180a1371e: xor rdi, rsi
    rdi = t91;

    // 0x180a13721: imul rdi, rdx
    rdi = t92;

    // 0x180a13725: xor rdi, rax
    rdi = t93;

    // 0x180a13735: sete bl
    rbx = t94;

    // 0x180a13745: mov rsi, r8
    rsi = v5148;

    // 0x180a13748: xor rsi, rdx
    rsi = t95;

    // 0x180a1374b: imul rsi, rdx
    rsi = t96;

    // 0x180a1374f: mov rcx, rsi
    rcx = v5471;

    // 0x180a13752: shr rcx, 0x3c
    rcx = t97;

    // 0x180a13756: mov rdi, rsi
    rdi = v5471;

    // 0x180a13759: shr rdi, 0x20
    rdi = t98;

    // 0x180a1375d: shr rdi, cl
    rdi = t99;

    // 0x180a13760: xor rdi, rsi
    rdi = t100;

    // 0x180a13763: imul rdi, rdx
    rdi = t101;

    // 0x180a13767: xor rdi, rax
    rdi = t102;

    // 0x180a13771: mov rdx, rdi
    rdx = v5511;

    // 0x180a13774: sub rdx, qword ptr [rbp - 0x30]
    rdx = t103;

    // 0x180a13778: sub rdx, r11
    rdx = t104;

    // 0x180a1377b: sub rdx, r9
    rdx = v5539;

    // 0x180a1377e: sub rdx, r13
    rdx = v5547;

    // 0x180a1378b: mov r11, qword ptr [rbp - 0x20]
    r11 = v3187;

    // 0x180a1378f: mov r9, r11
    r9 = v5565;

    // 0x180a13799: mov rcx, r9
    rcx = v5576;

    // 0x180a137a0: mov rsi, r9
    rsi = v5576;

    // 0x180a137b4: add r8, rdx
    r8 = t105;

    // 0x180a137c8: mov rdi, r11
    rdi = v5565;

    // 0x180a137d2: mov rcx, rdi
    rcx = v5637;

    // 0x180a137d9: mov r9, rdi
    r9 = v5637;

    // 0x180a137ea: mov ecx, r15d
    rcx = t106;

    // 0x180a137ed: and cl, byte ptr [rbp - 0x10]
    rcx = t107;

    // 0x180a137f0: and cl, bl
    rcx = t108;

    // 0x180a137f2: movzx eax, cl
    rax = t109;

    // 0x180a13824: mov r9, r11
    r9 = v5565;

    // 0x180a1382e: mov rcx, r9
    rcx = v5759;

    // 0x180a13835: mov r14, r9
    r14 = v5759;

    // 0x180a13867: mov r9, r11
    r9 = v5565;

    // 0x180a13871: mov rcx, r9
    rcx = v5836;

    // 0x180a13878: mov r14, r9
    r14 = v5836;

    // 0x180a138b4: mov rdx, r11
    rdx = v5565;

    // 0x180a138be: mov rax, rdx
    rax = v5931;

    // 0x180a138c5: mov r11, rdx
    r11 = v5931;

    // 0x180a138e2: mov rax, r11
    rax = v5973;

    // 0x180a138e5: sub rax, qword ptr [rbp - 0x30]
    rax = t110;

    // 0x180a138e9: sub rax, qword ptr [rbp - 0xf8]
    rax = t111;

    // 0x180a138f0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5274;

    // 0x180a138f7: sub rax, rdx
    rax = v6001;

    // 0x180a138fa: sub rax, r13
    rax = v6011;

    // 0x180a138fd: sub rax, r8
    rax = v6019;

    // 0x180a1390a: add rcx, rax
    rcx = t112;

    // 0x180a1390d: add r10, qword ptr [rbp - 0xe8]
    r10 = t113;

    // 0x180a13914: add r10, r13
    r10 = v6045;

    // 0x180a13917: add r10, rdx
    r10 = v6053;

    // 0x180a1391a: add r10, r8
    r10 = v6061;

    // 0x180a13927: add rax, r10
    rax = t114;

    // 0x180a13934: mov rsi, rdx
    rsi = v6089;

    // 0x180a1393b: add rax, rcx
    rax = v6079;

    // 0x180a13948: mov al, byte ptr [rbp - 0x70]
    rax = t115;

    // 0x180a1395b: mov rax, qword ptr [rbp - 0x38]
    rax = v5698;

    // 0x180a1395f: or rax, qword ptr [rbp - 0x40]
    rax = v5261;

    // 0x180a13967: mov rdx, rsi
    rdx = v6100;

    // 0x180a1396a: or rdx, rax
    rdx = v6179;

    // 0x180a13970: mov rax, rcx
    rax = v6206;

    // 0x180a13973: or rax, rdx
    rax = v6199;

    // 0x180a13976: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3003;

    // 0x180a1397a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4403;

    // 0x180a13981: sub rdx, rsi
    rdx = v6217;

    // 0x180a13988: add rdx, rsi
    rdx = v6219;

    // 0x180a1398f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3055;

    // 0x180a13996: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4482;

    // 0x180a1399d: sub rdx, rsi
    rdx = v6252;

    // 0x180a139a4: add rdx, rsi
    rdx = v6254;

    // 0x180a139ae: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3068;

    // 0x180a139b5: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4467;

    // 0x180a139bc: sub rdx, rsi
    rdx = v6287;

    // 0x180a139c3: add rdx, rsi
    rdx = v6289;

    // 0x180a139cd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3083;

    // 0x180a139d4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4386;

    // 0x180a139db: sub rdx, rsi
    rdx = v6322;

    // 0x180a139e2: add rdx, rsi
    rdx = v6324;

    // 0x180a139ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3096;

    // 0x180a139f3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4437;

    // 0x180a139fa: sub rdx, rsi
    rdx = v6357;

    // 0x180a13a01: add rdx, rsi
    rdx = v6359;

    // 0x180a13a0b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3109;

    // 0x180a13a12: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4420;

    // 0x180a13a16: sub rdx, rsi
    rdx = v6392;

    // 0x180a13a1d: add rdx, rsi
    rdx = v6394;

    // 0x180a13a27: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3122;

    // 0x180a13a2e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4452;

    // 0x180a13a32: sub rdx, rsi
    rdx = v6427;

    // 0x180a13a39: add rdx, rsi
    rdx = v6429;

    // 0x180a13a4d: mov r11, qword ptr [rbp - 0x78]
    r11 = v3148;

    // 0x180a13a51: sub r11, rsi
    r11 = v6466;

    // 0x180a13a59: mov r10, qword ptr [rbp - 0x80]
    r10 = v3135;

    // 0x180a13a5d: sbb r10, r8
    r10 = v6478;

    // 0x180a13a69: mov al, byte ptr [rbp - 1]
    rax = t116;

    // 0x180a13a6c: and al, byte ptr [rbp - 0x10]
    rax = t117;

    // 0x180a13a6f: and al, byte ptr [rbp - 2]
    rax = t118;

    // 0x180a13a72: movzx eax, al
    rax = t119;

    // 0x180a13a75: or eax, dword ptr [rbp - 0x90]
    rax = t120;

    // 0x180a13a80: or rax, rcx
    rax = v6206;

    // 0x180a13a8a: or rdx, r10
    rdx = v6558;

    // 0x180a13a8d: add rax, rsi
    rax = v6464;

    // 0x180a13aa1: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3042;

    // 0x180a13aa8: mov ecx, r10d
    rcx = t121;

    // 0x180a13aab: and ecx, r11d
    rcx = t122;

    // 0x180a13ab3: mov r8d, r10d
    r8 = t123;

    // 0x180a13ab6: and r8d, eax
    r8 = t124;

    // 0x180a13ab9: shr r10, 0x1e
    r10 = t125;

    // 0x180a13abd: and r11d, r10d
    r11 = t126;

    // 0x180a13ac0: and r10d, eax
    r10 = t127;

    // 0x180a13acd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3174;

    // 0x180a13ad8: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3161;

    // 0x180a13adf: sub rdi, r14
    rdi = v6665;

    // 0x180a13ae2: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t128;

    // 0x180a13aea: lea rax, [rdi + r14]
    rax = v6681;

    // 0x180a13af5: sub rsi, rax
    rsi = t129;

    // 0x180a13af8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4503;

    // 0x180a13b04: mov rax, qword ptr [rbp - 0x28]
    rax = v4749;

    // 0x180a13b08: or rax, qword ptr [rbp - 0x48]
    rax = v6723;

    // 0x180a13b10: add rdi, rdx
    rdi = v6681;

    // 0x180a13b13: neg rdi
    rdi = t130;

    // 0x180a13b16: imul rdi, rax
    rdi = v6751;

    // 0x180a13b26: shl r8d, 2
    r8 = t131;

    // 0x180a13b2a: lea ebx, [r8 + r8*8]
    rbx = t132;

    // 0x180a13b31: shr ecx, 0xd
    rcx = t133;

    // 0x180a13b34: lea edx, [rcx + rcx*8]
    rdx = t134;

    // 0x180a13b37: mov eax, edx
    rax = t134;

    // 0x180a13b39: shl eax, 0xf
    rax = t135;

    // 0x180a13b3c: add eax, ebx
    rax = t136;

    // 0x180a13b3e: lea ebx, [rax + r14]
    rbx = t136;

    // 0x180a13b42: lea r12d, [r14 + rax]
    r12 = t136;

    // 0x180a13b46: add r12d, 0x60
    r12 = t137;

    // 0x180a13b4a: mov r8d, eax
    r8 = t136;

    // 0x180a13b53: and r8d, r13d
    r8 = t138;

    // 0x180a13b56: and ebx, r15d
    rbx = t139;

    // 0x180a13b59: and r12d, r15d
    r12 = t140;

    // 0x180a13b5c: mov rax, r14
    rax = v6671;

    // 0x180a13b6b: shl r10d, 2
    r10 = t141;

    // 0x180a13b6f: shr r11d, 0xd
    r11 = t142;

    // 0x180a13b73: lea r14d, [r11 + r11*8]
    r14 = t143;

    // 0x180a13b77: mov r11d, r14d
    r11 = t143;

    // 0x180a13b7a: shl r11d, 0xf
    r11 = t144;

    // 0x180a13b7e: shr edx, 0xf
    rdx = t145;

    // 0x180a13b86: lea r9d, [r10 + r10*8]
    r9 = t146;

    // 0x180a13b8e: seta cl
    rcx = t147;

    // 0x180a13b91: add r11d, r9d
    r11 = t148;

    // 0x180a13b94: and r13d, r11d
    r13 = t149;

    // 0x180a13b9b: adc r11d, edx
    r11 = t150;

    // 0x180a13b9e: mov r10d, r11d
    r10 = t150;

    // 0x180a13ba1: and r10d, r15d
    r10 = t151;

    // 0x180a13ba4: add r11d, ecx
    r11 = t152;

    // 0x180a13ba7: lea edx, [r11 + rax]
    rdx = t152;

    // 0x180a13bab: and edx, r15d
    rdx = t153;

    // 0x180a13bb1: adc eax, r11d
    rax = t154;

    // 0x180a13bb4: and r15d, eax
    r15 = t155;

    // 0x180a13bb7: shl rax, 0x1e
    rax = t156;

    // 0x180a13bbb: or r12, rax
    r12 = t157;

    // 0x180a13bc2: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3161;

    // 0x180a13bd0: seta al
    rax = t158;

    // 0x180a13bda: sete bl
    rbx = t159;

    // 0x180a13bdd: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3042;

    // 0x180a13be4: shr r8, 0x3c
    r8 = t160;

    // 0x180a13be8: lea r8d, [r8 + r8*8]
    r8 = t161;

    // 0x180a13bec: shr r14d, 0xf
    r14 = t162;

    // 0x180a13bf0: lea r8d, [r14 + r8*4]
    r8 = t163;

    // 0x180a13bf4: and cl, bl
    rcx = t164;

    // 0x180a13bf6: or cl, al
    rcx = t165;

    // 0x180a13bfe: seta bl
    rbx = t166;

    // 0x180a13c01: add ebx, r8d
    rbx = t167;

    // 0x180a13c09: seta al
    rax = t168;

    // 0x180a13c0c: add eax, ebx
    rax = t169;

    // 0x180a13c11: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x180a13c18: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6113;

    // 0x180a13c20: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6233;

    // 0x180a13c29: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6268;

    // 0x180a13c38: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6303;

    // 0x180a13c47: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6338;

    // 0x180a13c56: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6373;

    // 0x180a13c65: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6408;

    // 0x180a13c74: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6443;

    // 0x180a13c83: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6574;

    // 0x180a13c8f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6593;

    // 0x180a13c9b: adc al, r9b
    rax = t170;

    // 0x180a13c9e: add al, cl
    rax = t171;

    // 0x180a13caa: and rcx, qword ptr [rbp - 0x18]
    rcx = t172;

    // 0x180a13cae: movzx eax, al
    rax = t173;

    // 0x180a13cb1: shl rax, 0x3c
    rax = t174;

    // 0x180a13cb5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6685;

    // 0x180a13cbc: sub rcx, rdx
    rcx = t175;

    // 0x180a13cbf: add rcx, rax
    rcx = t176;

    // 0x180a13cc2: mov rax, qword ptr [rbp - 0x78]
    rax = v6708;

    // 0x180a13cc6: sub rcx, rax
    rcx = v7368;

    // 0x180a13cc9: add rax, rdi
    rax = v6759;

    // 0x180a13ccc: sub rcx, rdi
    rcx = t177;

    // 0x180a13ccf: add rdx, rax
    rdx = t178;

    // 0x180a13cd2: sub rsi, rax
    rsi = t179;

    // 0x180a13cd5: mov r11, qword ptr [rbp - 0x70]
    r11 = v6179;

    // 0x180a13cdd: add rdx, rcx
    rdx = v7402;

    // 0x180a13ce0: sub rsi, rcx
    rsi = v7410;

    // 0x180a13ce3: mov r10, qword ptr [rbp - 0x30]
    r10 = v6089;

    // 0x180a13ceb: add rsi, rdx
    rsi = v7424;

    // 0x180a13d00: mov r15, qword ptr [rbp - 0x90]
    r15 = v3514;

    // 0x180a13d0a: mov r9, qword ptr [rbp - 0x160]
    r9 = v2831;

    // 0x180a13d11: add r9, rdx
    r9 = t180;

    // 0x180a13d14: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2818;

    // 0x180a13d1b: mov rax, qword ptr [rbp - 0xe0]
    rax = v3016;

    // 0x180a13d25: mov rcx, rax
    rcx = v7490;

    // 0x180a13d28: sub rcx, r9
    rcx = t181;

    // 0x180a13d35: add rdi, rcx
    rdi = t182;

    // 0x180a13d38: add rdi, qword ptr [rbp - 0x150]
    rdi = t183;

    // 0x180a13d50: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4087;

    // 0x180a13d57: imul rdi, r13
    rdi = t184;

    // 0x180a13d5b: sub r8, r9
    r8 = t185;

    // 0x180a13d5e: mov rsi, r8
    rsi = v7542;

    // 0x180a13d61: sub rsi, rdi
    rsi = t186;

    // 0x180a13d64: add rcx, rsi
    rcx = t187;

    // 0x180a13d67: mov r14, qword ptr [rbp - 0x138]
    r14 = v4818;

    // 0x180a13d6e: sub r14, r9
    r14 = t188;

    // 0x180a13d71: sub r14, rdi
    r14 = t189;

    // 0x180a13d74: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4503;

    // 0x180a13d7c: sub r14, rcx
    r14 = v7578;

    // 0x180a13d89: add rsi, r14
    rsi = t190;

    // 0x180a13d8c: add rcx, rdi
    rcx = v7538;

    // 0x180a13d9c: sub rdi, rcx
    rdi = t191;

    // 0x180a13d9f: sub rdi, rdx
    rdi = t192;

    // 0x180a13da2: mov r14, qword ptr [rbp - 0x28]
    r14 = v6725;

    // 0x180a13da6: imul rsi, r14
    rsi = v7602;

    // 0x180a13daa: sub rdi, rsi
    rdi = t193;

    // 0x180a13db7: add rdx, rdi
    rdx = t194;

    // 0x180a13dbe: mov rdi, r8
    rdi = v7542;

    // 0x180a13dc1: sub rdi, rcx
    rdi = t195;

    // 0x180a13dc4: add rdi, qword ptr [rbp - 0x100]
    rdi = t196;

    // 0x180a13dcb: sub rdi, rsi
    rdi = t197;

    // 0x180a13dce: sub rdi, rdx
    rdi = v7689;

    // 0x180a13dd1: mov r8, rdi
    r8 = v7697;

    // 0x180a13dde: add rdi, r8
    rdi = t198;

    // 0x180a13de1: add rcx, r9
    rcx = t199;

    // 0x180a13de4: add rcx, rsi
    rcx = t200;

    // 0x180a13de7: add rcx, rdx
    rcx = v7725;

    // 0x180a13df4: add rdx, rcx
    rdx = t201;

    // 0x180a13dfb: add rdx, rdi
    rdx = v7743;

    // 0x180a13e23: imul rdx, r14
    rdx = v7793;

    // 0x180a13e27: mov r8, r14
    r8 = v7643;

    // 0x180a13e34: mov r9, qword ptr [rbp - 0x40]
    r9 = v5261;

    // 0x180a13e3c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5511;

    // 0x180a13e43: sub rsi, rdx
    rsi = t202;

    // 0x180a13e46: sub rsi, rcx
    rsi = v7825;

    // 0x180a13e49: mov rdi, rsi
    rdi = v7833;

    // 0x180a13e56: add rsi, rdi
    rsi = t203;

    // 0x180a13e5c: add rdx, rcx
    rdx = v7853;

    // 0x180a13e5f: mov r14, qword ptr [rbp - 0x38]
    r14 = v5698;

    // 0x180a13e67: add rdx, rsi
    rdx = v7861;

    // 0x180a13e9f: add rax, rdx
    rax = v7926;

    // 0x180a13eb4: imul rax, r13
    rax = t204;

    // 0x180a13ec2: imul rcx, r13
    rcx = t205;

    // 0x180a13ed0: lea rdx, [rcx + rdi]
    rdx = t206;

    // 0x180a13ed8: sub rcx, rdx
    rcx = v7961;

    // 0x180a13ee5: add rsi, rcx
    rsi = t207;

    // 0x180a13ee8: imul rsi, r8
    rsi = v7983;

    // 0x180a13eec: sub rcx, rsi
    rcx = t208;

    // 0x180a13ef9: add r8, rcx
    r8 = t209;

    // 0x180a13f00: sub rcx, r8
    rcx = v7995;

    // 0x180a13f0d: add r9, rcx
    r9 = t210;

    // 0x180a13f14: sub rcx, r9
    rcx = v8017;

    // 0x180a13f17: add rcx, rdi
    rcx = t211;

    // 0x180a13f1e: add rax, qword ptr [rbp - 0xe0]
    rax = t212;

    // 0x180a13f25: add rax, rdx
    rax = v8059;

    // 0x180a13f28: add rax, rsi
    rax = t213;

    // 0x180a13f2b: add rax, r8
    rax = v8075;

    // 0x180a13f2e: add rax, r9
    rax = v8083;

    // 0x180a13f31: add rax, rcx
    rax = v8091;

    // 0x180a13f3e: add rcx, rax
    rcx = t214;

    // 0x180a13f41: add rcx, qword ptr [rbp - 0x20]
    rcx = t215;

    // 0x180a13f4c: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7893;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7934;

    // 0x180390c4e: mov rsp, r12
    rsp = v7190;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;

    // 0x180390c85: mov r12, rsp
    r12 = v8942;

    // 0x181301b20: mov rax, qword ptr [r12]
    rax = v7192;

    // 0x181301b2e: add rcx, rax
    rcx = t223;

    // 0x181301b63: add rdx, rax
    rdx = t224;

    // 0x181301b6e: add rcx, qword ptr [r12 + 0x50]
    rcx = t225;

    // 0x181301b7d: add rax, rcx
    rax = t226;

    // 0x18141bdcc: mov rbp, rsp
    rbp = v9060;

    // 0x18141bddb: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v9021;

    // 0x18141bded: xor rdx, rdi
    rdx = t227;

    // 0x18141be01: sub rax, rdx
    rax = t228;

    // 0x18141be0e: add rcx, rax
    rcx = t229;

    // 0x18141be31: seta sil
    rsi = t230;

    // 0x18141be35: mov eax, esi
    rax = t231;

    // 0x18141be4a: seta r13b
    r13 = t232;

    // 0x18141be4e: mov r9, qword ptr [r12 + 0x170]
    r9 = v7446;

    // 0x18141be65: setb bl
    rbx = t233;

    // 0x18141be6b: or bl, al
    rbx = t234;

    // 0x18141be6d: movzx esi, bl
    rsi = t235;

    // 0x18141be70: imul rsi, rcx
    rsi = t236;

    // 0x18141be88: seta r10b
    r10 = t237;

    // 0x18141be9a: xor rcx, rdi
    rcx = t238;

    // 0x18141be9d: sub rcx, rdx
    rcx = t239;

    // 0x18141bea0: sub rcx, rsi
    rcx = t240;

    // 0x18141bead: add rdi, rcx
    rdi = t241;

    // 0x18141beb0: imul rdi, r10
    rdi = t242;

    // 0x18141beb4: add rdx, r8
    rdx = t243;

    // 0x18141beb7: add rdx, rsi
    rdx = t244;

    // 0x18141beba: add rdx, rdi
    rdx = t245;

    // 0x18141bec7: mov rsi, r9
    rsi = v9196;

    // 0x18141beca: xor r9, rdi
    r9 = t246;

    // 0x18141becd: imul r9, rdi
    r9 = t247;

    // 0x18141bed1: mov rcx, r9
    rcx = v9354;

    // 0x18141bed4: shr rcx, 0x3c
    rcx = t248;

    // 0x18141bed8: mov r8, r9
    r8 = v9354;

    // 0x18141bedb: shr r8, 0x20
    r8 = t249;

    // 0x18141bedf: shr r8, cl
    r8 = t250;

    // 0x18141beec: mov rbx, rsi
    rbx = v9345;

    // 0x18141beef: mov rax, rsi
    rax = v9345;

    // 0x18141bef2: xor rbx, r10
    rbx = t251;

    // 0x18141bef5: imul rbx, r10
    rbx = t252;

    // 0x18141bef9: mov rcx, rbx
    rcx = v9396;

    // 0x18141befc: shr rcx, 0x3c
    rcx = t253;

    // 0x18141bf00: mov rsi, rbx
    rsi = v9396;

    // 0x18141bf03: shr rsi, 0x20
    rsi = t254;

    // 0x18141bf07: shr rsi, cl
    rsi = t255;

    // 0x18141bf0a: xor r8, r9
    r8 = t256;

    // 0x18141bf0d: imul r8, rdi
    r8 = t257;

    // 0x18141bf11: xor rsi, rbx
    rsi = t258;

    // 0x18141bf14: imul rsi, r10
    rsi = t259;

    // 0x18141bf18: xor r8, rsi
    r8 = t260;

    // 0x18141bf25: add rdi, r8
    rdi = t261;

    // 0x18141bf32: mov r9, rax
    r9 = v9387;

    // 0x18141bf35: xor r9, r8
    r9 = t262;

    // 0x18141bf38: imul r9, r8
    r9 = t263;

    // 0x18141bf3c: mov rcx, r9
    rcx = v9475;

    // 0x18141bf3f: shr rcx, 0x3c
    rcx = t264;

    // 0x18141bf43: mov r10, r9
    r10 = v9475;

    // 0x18141bf46: shr r10, 0x20
    r10 = t265;

    // 0x18141bf4a: shr r10, cl
    r10 = t266;

    // 0x18141bf4d: xor r10, r9
    r10 = t267;

    // 0x18141bf50: imul r10, r8
    r10 = t268;

    // 0x18141bf54: xor r10, rsi
    r10 = t269;

    // 0x18141bf61: xor r8, r10
    r8 = t270;

    // 0x18141bf6e: mov r10, rax
    r10 = v9387;

    // 0x18141bf75: xor r10, r9
    r10 = t271;

    // 0x18141bf78: imul r10, r9
    r10 = t272;

    // 0x18141bf7c: mov rcx, r10
    rcx = v9553;

    // 0x18141bf7f: shr rcx, 0x3c
    rcx = t273;

    // 0x18141bf83: mov rbx, r10
    rbx = v9553;

    // 0x18141bf86: shr rbx, 0x20
    rbx = t274;

    // 0x18141bf8a: shr rbx, cl
    rbx = t275;

    // 0x18141bf8d: xor rbx, r10
    rbx = t276;

    // 0x18141bf90: imul rbx, r9
    rbx = t277;

    // 0x18141bf94: xor rbx, rsi
    rbx = t278;

    // 0x18141bfa1: xor rcx, rbx
    rcx = t279;

    // 0x18141bfa6: or rcx, r8
    rcx = t280;

    // 0x18141bfa9: sete bl
    rbx = t281;

    // 0x18141bfb6: mov r9, rax
    r9 = v9387;

    // 0x18141bfb9: xor r9, r8
    r9 = t282;

    // 0x18141bfbc: imul r9, r8
    r9 = t283;

    // 0x18141bfc0: mov rcx, r9
    rcx = v9636;

    // 0x18141bfc3: shr rcx, 0x3c
    rcx = t284;

    // 0x18141bfc7: mov r10, r9
    r10 = v9636;

    // 0x18141bfca: shr r10, 0x20
    r10 = t285;

    // 0x18141bfce: shr r10, cl
    r10 = t286;

    // 0x18141bfd1: xor r10, r9
    r10 = t287;

    // 0x18141bfd4: imul r10, r8
    r10 = t288;

    // 0x18141bfd8: xor r10, rsi
    r10 = t289;

    // 0x18141bfea: sete sil
    rsi = t290;

    // 0x18141bfee: and esi, ebx
    rsi = t291;

    // 0x18141bff8: imul rsi, rdi
    rsi = t292;

    // 0x18141c006: mov r9, rcx
    r9 = v9710;

    // 0x18141c009: mov r11, rcx
    r11 = v9710;

    // 0x18141c00c: xor r9, r8
    r9 = v9716;

    // 0x18141c013: mov rcx, r9
    rcx = v9729;

    // 0x18141c01a: mov rdi, r9
    rdi = v9729;

    // 0x18141c031: mov r10, r11
    r10 = v9720;

    // 0x18141c034: xor r10, r9
    r10 = v9765;

    // 0x18141c03b: mov rcx, r10
    rcx = v9776;

    // 0x18141c042: mov rbx, r10
    rbx = v9776;

    // 0x18141c079: mov rbx, r11
    rbx = v9720;

    // 0x18141c07c: mov r14, r11
    r14 = v9720;

    // 0x18141c086: xor rbx, r10
    rbx = v9852;

    // 0x18141c08d: mov rcx, rbx
    rcx = v9876;

    // 0x18141c094: mov r9, rbx
    r9 = v9876;

    // 0x18141c09e: mov rax, qword ptr [r12]
    rax = v8974;

    // 0x18141c0a6: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18141c0b2: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18141c0df: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18141c0ee: mov rax, qword ptr [r12 + 0x198]
    rax = v7755;

    // 0x18141c0fd: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v8993;

    // 0x18141c10c: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v9006;

    // 0x18141c136: mov r10, r14
    r10 = v9856;

    // 0x18141c139: xor r10, rdx
    r10 = v10033;

    // 0x18141c140: mov rcx, r10
    rcx = v10044;

    // 0x18141c147: mov rbx, r10
    rbx = v10044;

    // 0x18141c18e: and ecx, r13d
    rcx = t293;

    // 0x18141c1a2: sub r14, rsi
    r14 = t294;

    // 0x18141c1a5: imul r14, rcx
    r14 = t295;

    // 0x18141c1a9: add r14, rsi
    r14 = t296;

    // 0x18141c1b6: mov rcx, r15
    rcx = v9957;

    // 0x18141c1cd: mov rdi, rax
    rdi = v10013;

    // 0x18141c1db: mov r9, rcx
    r9 = v10199;

    // 0x18141c1fc: or rsi, r9
    rsi = v10301;

    // 0x18141c23a: or rdx, r9
    rdx = v10401;

    // 0x18141c247: mov r8, rdx
    r8 = v10408;

    // 0x18141c24a: xor r8, rdi
    r8 = v10415;

    // 0x18141c251: mov rcx, r8
    rcx = v10426;

    // 0x18141c258: mov rsi, r8
    rsi = v10426;

    // 0x18141c26f: mov r9, rdx
    r9 = v10408;

    // 0x18141c272: xor r9, r8
    r9 = v10462;

    // 0x18141c279: mov rcx, r9
    rcx = v10473;

    // 0x18141c280: mov r10, r9
    r10 = v10473;

    // 0x18141c29f: mov rcx, r10
    rcx = v10517;

    // 0x18141c2a2: sub rcx, r14
    rcx = t297;

    // 0x18141c2af: add r10, rcx
    r10 = t298;

    // 0x18141c2bc: mov r9, rdx
    r9 = v10408;

    // 0x18141c2bf: xor r9, r8
    r9 = v10555;

    // 0x18141c2c6: mov rcx, r9
    rcx = v10566;

    // 0x18141c2cd: mov rdi, r9
    rdi = v10566;

    // 0x18141c2eb: mov r9, rdx
    r9 = v10408;

    // 0x18141c2ee: xor r9, r8
    r9 = v10613;

    // 0x18141c2f5: mov rcx, r9
    rcx = v10624;

    // 0x18141c2fc: mov rbx, r9
    rbx = v10624;

    // 0x18141c32a: or rax, rcx
    rax = v10655;

    // 0x18141c341: xor rdx, rdi
    rdx = v10709;

    // 0x18141c348: mov rcx, rdx
    rcx = v10718;

    // 0x18141c34f: mov r8, rdx
    r8 = v10718;

    // 0x18141c363: and r13b, bl
    r13 = t299;

    // 0x18141c37f: mov r9, rax
    r9 = v10799;

    // 0x18141c382: movzx eax, r13b
    rax = t300;

    // 0x18141c390: mov rsi, r11
    rsi = v10009;

    // 0x18141c39a: mov rcx, rsi
    rcx = v10818;

    // 0x18141c3a1: mov rdi, rsi
    rdi = v10818;

    // 0x18141c3ab: and r9d, eax
    r9 = t301;

    // 0x18141c3c3: mov rdx, r11
    rdx = v10009;

    // 0x18141c3cd: mov rcx, rdx
    rcx = v10888;

    // 0x18141c3d4: mov r8, rdx
    r8 = v10888;

    // 0x18141c3e5: imul r10, r9
    r10 = t302;

    // 0x18141c3ed: mov rax, qword ptr [rbp - 0x28]
    rax = v9084;

    // 0x18141c3f1: mov r15d, dword ptr [rbp - 0x10]
    r15 = t303;

    // 0x18141c3f5: and eax, r15d
    rax = t304;

    // 0x18141c3fc: add r10, r14
    r10 = t305;

    // 0x18141c409: sub rcx, r10
    rcx = t306;

    // 0x18141c40c: neg r10
    r10 = t307;

    // 0x18141c40f: imul rcx, rax
    rcx = t308;

    // 0x18141c441: mov rdx, r11
    rdx = v10009;

    // 0x18141c44b: mov rcx, rdx
    rcx = v11060;

    // 0x18141c452: mov r8, rdx
    r8 = v11060;

    // 0x18141c48d: mov rdx, r11
    rdx = v10009;

    // 0x18141c497: mov rcx, rdx
    rcx = v11152;

    // 0x18141c49e: mov r8, rdx
    r8 = v11152;

    // 0x18141c4de: mov r13, qword ptr [rbp - 0x58]
    r13 = v9387;

    // 0x18141c4e2: mov r8, r13
    r8 = v11251;

    // 0x18141c4e5: xor r8, rsi
    r8 = t309;

    // 0x18141c4e8: imul r8, rsi
    r8 = t310;

    // 0x18141c4ec: mov rcx, r8
    rcx = v11262;

    // 0x18141c4ef: shr rcx, 0x3c
    rcx = t311;

    // 0x18141c4f3: mov rdx, r8
    rdx = v11262;

    // 0x18141c4f6: shr rdx, 0x20
    rdx = t312;

    // 0x18141c4fa: shr rdx, cl
    rdx = t313;

    // 0x18141c507: mov rax, r13
    rax = v11251;

    // 0x18141c50a: mov r9, r13
    r9 = v11251;

    // 0x18141c50d: xor rax, rbx
    rax = t314;

    // 0x18141c510: imul rax, rbx
    rax = t315;

    // 0x18141c514: mov rcx, rax
    rcx = v11304;

    // 0x18141c517: shr rcx, 0x3c
    rcx = t316;

    // 0x18141c51b: mov r13, rax
    r13 = v11304;

    // 0x18141c51e: shr r13, 0x20
    r13 = t317;

    // 0x18141c522: shr r13, cl
    r13 = t318;

    // 0x18141c525: xor rdx, r8
    rdx = t319;

    // 0x18141c528: imul rdx, rsi
    rdx = t320;

    // 0x18141c52c: xor r13, rax
    r13 = t321;

    // 0x18141c52f: imul r13, rbx
    r13 = t322;

    // 0x18141c533: xor r13, rdx
    r13 = t323;

    // 0x18141c540: xor rax, r13
    rax = t324;

    // 0x18141c54d: mov r8, r9
    r8 = v11295;

    // 0x18141c550: xor r8, rsi
    r8 = t325;

    // 0x18141c553: imul r8, rsi
    r8 = t326;

    // 0x18141c557: mov rcx, r8
    rcx = v11382;

    // 0x18141c55a: shr rcx, 0x3c
    rcx = t327;

    // 0x18141c55e: mov rbx, r8
    rbx = v11382;

    // 0x18141c561: shr rbx, 0x20
    rbx = t328;

    // 0x18141c565: shr rbx, cl
    rbx = t329;

    // 0x18141c568: xor rbx, r8
    rbx = t330;

    // 0x18141c56b: imul rbx, rsi
    rbx = t331;

    // 0x18141c56f: xor rbx, rdx
    rbx = t332;

    // 0x18141c57c: xor rcx, rbx
    rcx = t333;

    // 0x18141c57f: mov r13, rcx
    r13 = v11431;

    // 0x18141c58c: mov r8, r9
    r8 = v11295;

    // 0x18141c58f: xor r8, rsi
    r8 = t334;

    // 0x18141c592: imul r8, rsi
    r8 = t335;

    // 0x18141c596: mov rcx, r8
    rcx = v11451;

    // 0x18141c599: shr rcx, 0x3c
    rcx = t336;

    // 0x18141c59d: mov rbx, r8
    rbx = v11451;

    // 0x18141c5a0: shr rbx, 0x20
    rbx = t337;

    // 0x18141c5a4: shr rbx, cl
    rbx = t338;

    // 0x18141c5a7: or r13, rax
    r13 = t339;

    // 0x18141c5ae: xor rbx, r8
    rbx = t340;

    // 0x18141c5b1: imul rbx, rsi
    rbx = t341;

    // 0x18141c5b5: xor rbx, rdx
    rbx = t342;

    // 0x18141c5c5: xor rax, rbx
    rax = t343;

    // 0x18141c5c8: sete r9b
    r9 = t344;

    // 0x18141c5cc: or rax, r13
    rax = t345;

    // 0x18141c5cf: setne al
    rax = t346;

    // 0x18141c5d2: and r15b, byte ptr [rbp - 0x38]
    r15 = t347;

    // 0x18141c5d6: and r15b, byte ptr [rbp - 0x30]
    r15 = t347;

    // 0x18141c5da: and r15b, al
    r15 = t347;

    // 0x18141c5ee: mov rcx, r11
    rcx = v11573;

    // 0x18141c5f9: mov rsi, r11
    rsi = v11573;

    // 0x18141c607: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11236;

    // 0x18141c61f: mov rax, rsi
    rax = v11646;

    // 0x18141c622: sub rax, r14
    rax = t348;

    // 0x18141c625: sub rax, qword ptr [rbp - 0x50]
    rax = t349;

    // 0x18141c629: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10993;

    // 0x18141c62d: sub rax, rcx
    rax = t350;

    // 0x18141c63a: add rbx, rax
    rbx = t351;

    // 0x18141c641: lea rax, [rcx + rbx]
    rax = v11682;

    // 0x18141c649: sub r10, rax
    r10 = t352;

    // 0x18141c656: add r15, r10
    r15 = t353;

    // 0x18141c663: mov r12, qword ptr [rbp - 0x88]
    r12 = v10013;

    // 0x18141c66a: mov rdx, r12
    rdx = v11739;

    // 0x18141c66d: xor rdx, rax
    rdx = v11737;

    // 0x18141c674: mov rcx, rdx
    rcx = v11750;

    // 0x18141c67b: mov r11, rdx
    r11 = v11750;

    // 0x18141c68f: mov r10, r12
    r10 = v11739;

    // 0x18141c692: xor r10, rdi
    r10 = v11779;

    // 0x18141c699: mov rcx, r10
    rcx = v11790;

    // 0x18141c6a0: mov r8, r10
    r8 = v11790;

    // 0x18141c6d2: mov rdi, r12
    rdi = v11739;

    // 0x18141c6d5: xor rdi, rdx
    rdi = v11857;

    // 0x18141c6dc: mov rcx, rdi
    rcx = v11868;

    // 0x18141c6e3: mov r10, rdi
    r10 = v11868;

    // 0x18141c70e: mov rdi, r12
    rdi = v11739;

    // 0x18141c711: xor rdi, rdx
    rdi = v11924;

    // 0x18141c718: mov rcx, rdi
    rcx = v11935;

    // 0x18141c71f: mov r10, rdi
    r10 = v11935;

    // 0x18141c726: shr r10, cl
    r10 = v11950;

    // 0x18141c743: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9267;

    // 0x18141c747: and cl, byte ptr [rbp - 0x28]
    rcx = t354;

    // 0x18141c74a: movzx ecx, cl
    rcx = t355;

    // 0x18141c751: imul r15, rcx
    r15 = t356;

    // 0x18141c766: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9931;

    // 0x18141c76d: mov r13, r11
    r13 = v12039;

    // 0x18141c770: xor r13, rdi
    r13 = t357;

    // 0x18141c773: imul r13, rdi
    r13 = t358;

    // 0x18141c777: mov rcx, r13
    rcx = v12050;

    // 0x18141c77a: shr rcx, 0x3c
    rcx = t359;

    // 0x18141c77e: mov rax, r13
    rax = v12050;

    // 0x18141c781: shr rax, 0x20
    rax = t360;

    // 0x18141c785: shr rax, cl
    rax = t361;

    // 0x18141c792: mov rdx, r11
    rdx = v12039;

    // 0x18141c795: xor rdx, r10
    rdx = t362;

    // 0x18141c798: imul rdx, r10
    rdx = t363;

    // 0x18141c79c: mov rcx, rdx
    rcx = v12090;

    // 0x18141c79f: shr rcx, 0x3c
    rcx = t364;

    // 0x18141c7a3: mov rsi, rdx
    rsi = v12090;

    // 0x18141c7a6: shr rsi, 0x20
    rsi = t365;

    // 0x18141c7aa: shr rsi, cl
    rsi = t366;

    // 0x18141c7ad: xor rax, r13
    rax = t367;

    // 0x18141c7b0: imul rax, rdi
    rax = t368;

    // 0x18141c7b4: xor rsi, rdx
    rsi = t369;

    // 0x18141c7b7: imul rsi, r10
    rsi = t370;

    // 0x18141c7bb: xor rax, rsi
    rax = t371;

    // 0x18141c7c8: xor rdx, rax
    rdx = t372;

    // 0x18141c7d5: mov rdi, r11
    rdi = v12039;

    // 0x18141c7d8: xor rdi, rax
    rdi = t373;

    // 0x18141c7db: imul rdi, rax
    rdi = t374;

    // 0x18141c7df: mov rcx, rdi
    rcx = v12168;

    // 0x18141c7e2: shr rcx, 0x3c
    rcx = t375;

    // 0x18141c7e6: mov r10, rdi
    r10 = v12168;

    // 0x18141c7e9: shr r10, 0x20
    r10 = t376;

    // 0x18141c7ed: shr r10, cl
    r10 = t377;

    // 0x18141c7f0: xor r10, rdi
    r10 = t378;

    // 0x18141c7f3: imul r10, rax
    r10 = t379;

    // 0x18141c7f7: xor r10, rsi
    r10 = t380;

    // 0x18141c804: xor rax, r10
    rax = t381;

    // 0x18141c807: or rax, rdx
    rax = t382;

    // 0x18141c814: xor r11, rdx
    r11 = t383;

    // 0x18141c817: imul r11, rdx
    r11 = t384;

    // 0x18141c81b: mov rcx, r11
    rcx = v12240;

    // 0x18141c81e: shr rcx, 0x3c
    rcx = t385;

    // 0x18141c822: mov rdi, r11
    rdi = v12240;

    // 0x18141c825: shr rdi, 0x20
    rdi = t386;

    // 0x18141c829: shr rdi, cl
    rdi = t387;

    // 0x18141c82c: xor rdi, r11
    rdi = t388;

    // 0x18141c82f: imul rdi, rdx
    rdi = t389;

    // 0x18141c833: xor rdi, rsi
    rdi = t390;

    // 0x18141c840: xor rcx, rdi
    rcx = t391;

    // 0x18141c843: or rcx, rax
    rcx = t392;

    // 0x18141c846: sete al
    rax = t393;

    // 0x18141c849: or al, byte ptr [rbp - 1]
    rax = t393;

    // 0x18141c856: mov rsi, r12
    rsi = v11739;

    // 0x18141c859: xor rsi, rdx
    rsi = v12312;

    // 0x18141c860: mov rcx, rsi
    rcx = v12323;

    // 0x18141c867: mov r11, rsi
    r11 = v12323;

    // 0x18141c871: movzx eax, al
    rax = t394;

    // 0x18141c874: and eax, dword ptr [rbp - 0x18]
    rax = t395;

    // 0x18141c877: mov r10, rax
    r10 = v12357;

    // 0x18141c884: mov rax, r11
    rax = v12377;

    // 0x18141c887: sub rax, r14
    rax = t396;

    // 0x18141c88a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10928;

    // 0x18141c88e: sub rax, rcx
    rax = t397;

    // 0x18141c891: sub rax, qword ptr [rbp - 0x48]
    rax = t398;

    // 0x18141c895: sub rax, rbx
    rax = v12404;

    // 0x18141c898: sub rax, r15
    rax = t399;

    // 0x18141c8a5: add rdx, rax
    rdx = t400;

    // 0x18141c8a8: add r14, qword ptr [rbp - 0x70]
    r14 = t401;

    // 0x18141c8ac: add r14, rcx
    r14 = t402;

    // 0x18141c8af: add r14, qword ptr [rbp - 0x78]
    r14 = t403;

    // 0x18141c8b3: add r14, r15
    r14 = t404;

    // 0x18141c8c0: add rsi, r14
    rsi = t405;

    // 0x18141c8c7: imul rdx, r10
    rdx = t406;

    // 0x18141c8cb: add rsi, rdx
    rsi = t407;

    // 0x18141c8ce: mov r8, qword ptr [rbp - 0x10]
    r8 = v12009;

    // 0x18141c8d2: mov edx, r8d
    rdx = t355;

    // 0x18141c8d5: or dl, byte ptr [rbp - 2]
    rdx = t408;

    // 0x18141c8d8: mov rax, qword ptr [rbp - 0x28]
    rax = v9084;

    // 0x18141c8dc: not al
    rax = t409;

    // 0x18141c8de: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9983;

    // 0x18141c8e5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9918;

    // 0x18141c8ec: sub rcx, r15
    rcx = t410;

    // 0x18141c8ef: movzx ebx, al
    rbx = t411;

    // 0x18141c8f2: and ebx, 1
    rbx = t412;

    // 0x18141c8f5: mov rax, r10
    rax = v12364;

    // 0x18141c8f8: or rax, qword ptr [rbp - 0x20]
    rax = v12542;

    // 0x18141c8fc: movzx r13d, dl
    r13 = t413;

    // 0x18141c900: or rbx, r13
    rbx = t414;

    // 0x18141c903: or rbx, rax
    rbx = t415;

    // 0x18141c906: imul rbx, rcx
    rbx = t416;

    // 0x18141c90a: add rbx, r15
    rbx = t417;

    // 0x18141c90d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9720;

    // 0x18141c914: sub rcx, r12
    rcx = v12581;

    // 0x18141c917: mov rdx, r12
    rdx = v11739;

    // 0x18141c91a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10949;

    // 0x18141c91e: or rdi, r8
    rdi = t418;

    // 0x18141c924: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10113;

    // 0x18141c93d: mov r8d, dword ptr [rbp - 0x40]
    r8 = t419;

    // 0x18141c941: or r10d, r8d
    r10 = t419;

    // 0x18141c944: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10781;

    // 0x18141c94b: or r14, qword ptr [rbp - 0xb0]
    r14 = v10689;

    // 0x18141c952: mov r12, qword ptr [rbp - 0x30]
    r12 = v8951;

    // 0x18141c95f: setne bl
    rbx = t420;

    // 0x18141c962: or r8b, bl
    r8 = t421;

    // 0x18141c965: movzx r8d, r8b
    r8 = t422;

    // 0x18141c969: and r8d, r10d
    r8 = t423;

    // 0x18141c96c: or rdi, rax
    rdi = t424;

    // 0x18141c96f: or r8, rdi
    r8 = t425;

    // 0x18141c976: add rcx, rdx
    rcx = v12591;

    // 0x18141c98b: imul rax, r8
    rax = t426;

    // 0x18141c999: add r10, rax
    r10 = t427;

    // 0x18141c9b9: imul rax, r8
    rax = t428;

    // 0x18141c9bd: mov rcx, rax
    rcx = v12770;

    // 0x18141c9ca: add rax, rcx
    rax = t429;

    // 0x18141c9e7: mov r8, qword ptr [rbp - 0x100]
    r8 = v9996;

    // 0x18141ca00: add rbx, qword ptr [rbp - 0x58]
    rbx = t430;

    // 0x18141ca0c: sete r8b
    r8 = t431;

    // 0x18141ca10: and r9d, r8d
    r9 = t432;

    // 0x18141ca13: or r9, r13
    r9 = t433;

    // 0x18141ca16: or r9, qword ptr [rbp - 0x90]
    r9 = t434;

    // 0x18141ca1d: or r9, qword ptr [rbp - 0xa0]
    r9 = t435;

    // 0x18141ca24: or r9, qword ptr [rbp - 0x98]
    r9 = t436;

    // 0x18141ca2b: mov r13, qword ptr [rbp - 0x18]
    r13 = v12364;

    // 0x18141ca2f: or r9, r13
    r9 = t437;

    // 0x18141ca32: imul r9, rbx
    r9 = t438;

    // 0x18141ca36: add r9, rax
    r9 = t439;

    // 0x18141ca41: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9970;

    // 0x18141ca48: mov rax, rdx
    rax = v12908;

    // 0x18141ca4b: sub rax, r15
    rax = t440;

    // 0x18141ca4e: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10155;

    // 0x18141ca55: or rdi, rbx
    rdi = t441;

    // 0x18141ca58: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10848;

    // 0x18141ca5c: or rdi, rcx
    rdi = t442;

    // 0x18141ca5f: imul rdi, rax
    rdi = t443;

    // 0x18141ca63: add rdi, r15
    rdi = t444;

    // 0x18141ca78: xor rax, qword ptr [rbp - 0x28]
    rax = t445;

    // 0x18141ca7c: mov r10, qword ptr [rbp - 0x70]
    r10 = v9905;

    // 0x18141ca80: mov rdi, rdx
    rdi = v12908;

    // 0x18141ca83: sub rdi, r10
    rdi = t446;

    // 0x18141ca86: add rdi, rax
    rdi = t447;

    // 0x18141ca93: sub rdx, r10
    rdx = t448;

    // 0x18141ca96: imul rdx, rcx
    rdx = t449;

    // 0x18141ca9a: sub rdi, rdx
    rdi = t450;

    // 0x18141caa7: add rax, rdi
    rax = t451;

    // 0x18141caaa: mov r14, qword ptr [rbp - 0x60]
    r14 = v10949;

    // 0x18141caae: imul rax, r14
    rax = t452;

    // 0x18141cab2: add rax, rdx
    rax = t453;

    // 0x18141cab5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11646;

    // 0x18141cab9: sub rdi, rax
    rdi = t454;

    // 0x18141cac6: add rdx, rdi
    rdx = t455;

    // 0x18141cac9: mov r15, qword ptr [rbp - 0x20]
    r15 = v11617;

    // 0x18141cad1: mov r9, qword ptr [rbp - 0x118]
    r9 = v9082;

    // 0x18141cad8: mov rdi, r9
    rdi = v13062;

    // 0x18141cadb: sub rdi, rax
    rdi = t456;

    // 0x18141cade: sub rdi, rdx
    rdi = v13066;

    // 0x18141caeb: add r8, rdi
    r8 = t457;

    // 0x18141caee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12009;

    // 0x18141caf2: imul r8, rcx
    r8 = t458;

    // 0x18141caf6: sub r11, rax
    r11 = t459;

    // 0x18141caf9: sub r11, rdx
    r11 = v13098;

    // 0x18141cafc: sub r11, r8
    r11 = t460;

    // 0x18141cb09: add rdi, r11
    rdi = t461;

    // 0x18141cb0c: add rax, r10
    rax = t462;

    // 0x18141cb0f: add rax, rdx
    rax = v13132;

    // 0x18141cb12: add rax, r8
    rax = t463;

    // 0x18141cb1f: add rdx, rax
    rdx = t464;

    // 0x18141cb22: imul rdi, r13
    rdi = t465;

    // 0x18141cb26: add rdx, rdi
    rdx = t466;

    // 0x18141cb4c: mov rax, rbx
    rax = v12920;

    // 0x18141cb4f: imul r11, rbx
    r11 = t467;

    // 0x18141cb53: imul rax, rdx
    rax = t468;

    // 0x18141cb57: add rax, r9
    rax = t469;

    // 0x18141cb64: add r8, r10
    r8 = t470;

    // 0x18141cb67: add r8, r9
    r8 = t471;

    // 0x18141cb6a: imul r8, r14
    r8 = t472;

    // 0x18141cb78: add rdi, r8
    rdi = t473;

    // 0x18141cb9f: add rdi, r10
    rdi = t474;

    // 0x18141cba2: add rdi, qword ptr [rbp - 0x108]
    rdi = t475;

    // 0x18141cbbb: add rdi, r11
    rdi = t476;

    // 0x18141cbbe: imul rdi, qword ptr [rbp - 0x68]
    rdi = t477;

    // 0x18141cbc3: sub r11, rdi
    r11 = t478;

    // 0x18141cbd0: add r8, r11
    r8 = t479;

    // 0x18141cbd3: imul r8, r14
    r8 = t480;

    // 0x18141cbd7: sub r11, r8
    r11 = t481;

    // 0x18141cbe4: add r9, r11
    r9 = t482;

    // 0x18141cbeb: sub r11, r9
    r11 = v13340;

    // 0x18141cbf8: add r10, r11
    r10 = t483;

    // 0x18141cbfb: imul r10, rcx
    r10 = t484;

    // 0x18141cbff: sub r11, r10
    r11 = t485;

    // 0x18141cc02: add r11, rdx
    r11 = t486;

    // 0x18141cc05: imul r11, r13
    r11 = t487;

    // 0x18141cc09: add rax, rdi
    rax = t488;

    // 0x18141cc0c: add rax, r8
    rax = t489;

    // 0x18141cc0f: add rax, r9
    rax = v13412;

    // 0x18141cc12: add rax, r10
    rax = t490;

    // 0x18141cc15: add rax, r11
    rax = t491;

    // 0x18141cc22: add rcx, rax
    rcx = t492;

    // 0x18141cc25: add rcx, rsi
    rcx = t493;

    // 0x18141cc2f: pop rbp
    rbp = v8133;

    // 0x1803ea228: mov rsp, r12
    rsp = v12648;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12573;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = 0x0;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12711;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12746;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12786;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12889;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12942;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ea238: ret
    rsp = 0x7fff001ff700;

    // 0x1803f5362: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5367;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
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
    *(uint8_t*)0x7fff001fee7f = t501;
    *(uint8_t*)0x7fff001fee7e = t502;
    *(uint8_t*)0x7fff001fee7d = t503;
    *(uint8_t*)0x7fff001fee7c = t504;
    *(uint8_t*)0x7fff001fee7b = t505;
    *(uint8_t*)0x7fff001fee7a = t506;
    *(uint8_t*)0x7fff001fee79 = t507;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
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
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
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
    *(uint8_t*)0x7fff001feee7 = t529;
    *(uint8_t*)0x7fff001feee6 = t530;
    *(uint8_t*)0x7fff001feee5 = t531;
    *(uint8_t*)0x7fff001feee4 = t532;
    *(uint8_t*)0x7fff001feee3 = t533;
    *(uint8_t*)0x7fff001feee2 = t534;
    *(uint8_t*)0x7fff001feee1 = t535;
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
    *(uint8_t*)0x7fff001feeff = t536;
    *(uint8_t*)0x7fff001feefe = t537;
    *(uint8_t*)0x7fff001feefd = t538;
    *(uint8_t*)0x7fff001feefc = t539;
    *(uint8_t*)0x7fff001feefb = t540;
    *(uint8_t*)0x7fff001feefa = t541;
    *(uint8_t*)0x7fff001feef9 = t542;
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
    *(uint8_t*)0x7fff001fef0f = t543;
    *(uint8_t*)0x7fff001fef0e = t544;
    *(uint8_t*)0x7fff001fef0d = t545;
    *(uint8_t*)0x7fff001fef0c = t546;
    *(uint8_t*)0x7fff001fef0b = t547;
    *(uint8_t*)0x7fff001fef0a = t548;
    *(uint8_t*)0x7fff001fef09 = t549;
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
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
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
    *(uint8_t*)0x7fff001fef7f = t564;
    *(uint8_t*)0x7fff001fef7e = t565;
    *(uint8_t*)0x7fff001fef7d = t566;
    *(uint8_t*)0x7fff001fef7c = t567;
    *(uint8_t*)0x7fff001fef7b = t568;
    *(uint8_t*)0x7fff001fef7a = t569;
    *(uint8_t*)0x7fff001fef79 = t570;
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
    *(uint8_t*)0x7fff001fefbf = t571;
    *(uint8_t*)0x7fff001fefbe = t572;
    *(uint8_t*)0x7fff001fefbd = t573;
    *(uint8_t*)0x7fff001fefbc = t574;
    *(uint8_t*)0x7fff001fefbb = t575;
    *(uint8_t*)0x7fff001fefba = t576;
    *(uint8_t*)0x7fff001fefb9 = t577;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f5371: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180050197: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800501a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800501b7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800501cc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x180a12ddb: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a12dea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x4e;
    *(uint8_t*)0x7fff001fed4c = 0x7c;
    *(uint8_t*)0x7fff001fed4b = 0xa0;
    *(uint8_t*)0x7fff001fed4a = 0x77;
    *(uint8_t*)0x7fff001fed49 = 0xf8;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x180a12e1a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcd78955a642e7316;

    // 0x180a12e30: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2cccfdde6e5925ea;

    // 0x180a12e37: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x180a12e44: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2cccfdde6e5925e9;

    // 0x180a12e7a: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t578;
    *(uint8_t*)0x7fff001fecd6 = t579;
    *(uint8_t*)0x7fff001fecd5 = t580;
    *(uint8_t*)0x7fff001fecd4 = t581;
    *(uint8_t*)0x7fff001fecd3 = t582;
    *(uint8_t*)0x7fff001fecd2 = t583;
    *(uint8_t*)0x7fff001fecd1 = t584;
    *(uint64_t*)0x7fff001fecd0 = v2831;

    // 0x180a12ea3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t585;
    *(uint8_t*)0x7fff001fedde = t586;
    *(uint8_t*)0x7fff001feddd = t587;
    *(uint8_t*)0x7fff001feddc = t588;
    *(uint8_t*)0x7fff001feddb = t589;
    *(uint8_t*)0x7fff001fedda = t590;
    *(uint8_t*)0x7fff001fedd9 = t591;
    *(uint64_t*)0x7fff001fedd8 = v3003;

    // 0x180a12eac: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3016;

    // 0x180a12eb8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t592;
    *(uint8_t*)0x7fff001fedfe = t593;
    *(uint8_t*)0x7fff001fedfd = t594;
    *(uint8_t*)0x7fff001fedfc = t595;
    *(uint8_t*)0x7fff001fedfb = t596;
    *(uint8_t*)0x7fff001fedfa = t597;
    *(uint8_t*)0x7fff001fedf9 = t598;
    *(uint64_t*)0x7fff001fedf8 = v3029;

    // 0x180a12ec4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t599;
    *(uint8_t*)0x7fff001fed66 = t600;
    *(uint8_t*)0x7fff001fed65 = t601;
    *(uint8_t*)0x7fff001fed64 = t602;
    *(uint8_t*)0x7fff001fed63 = t603;
    *(uint8_t*)0x7fff001fed62 = t604;
    *(uint8_t*)0x7fff001fed61 = t605;
    *(uint64_t*)0x7fff001fed60 = v3042;

    // 0x180a12ed3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t606;
    *(uint8_t*)0x7fff001fed9e = t607;
    *(uint8_t*)0x7fff001fed9d = t608;
    *(uint8_t*)0x7fff001fed9c = t609;
    *(uint8_t*)0x7fff001fed9b = t610;
    *(uint8_t*)0x7fff001fed9a = t611;
    *(uint8_t*)0x7fff001fed99 = t612;
    *(uint64_t*)0x7fff001fed98 = v3055;

    // 0x180a12ee2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t613;
    *(uint8_t*)0x7fff001fed96 = t614;
    *(uint8_t*)0x7fff001fed95 = t615;
    *(uint8_t*)0x7fff001fed94 = t616;
    *(uint8_t*)0x7fff001fed93 = t617;
    *(uint8_t*)0x7fff001fed92 = t618;
    *(uint8_t*)0x7fff001fed91 = t619;
    *(uint64_t*)0x7fff001fed90 = v3068;

    // 0x180a12ef9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t620;
    *(uint8_t*)0x7fff001fed8e = t621;
    *(uint8_t*)0x7fff001fed8d = t622;
    *(uint8_t*)0x7fff001fed8c = t623;
    *(uint8_t*)0x7fff001fed8b = t624;
    *(uint8_t*)0x7fff001fed8a = t625;
    *(uint8_t*)0x7fff001fed89 = t626;
    *(uint64_t*)0x7fff001fed88 = v3083;

    // 0x180a12f08: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3096;

    // 0x180a12f17: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t627;
    *(uint8_t*)0x7fff001fed7e = t628;
    *(uint8_t*)0x7fff001fed7d = t629;
    *(uint8_t*)0x7fff001fed7c = t630;
    *(uint8_t*)0x7fff001fed7b = t631;
    *(uint8_t*)0x7fff001fed7a = t632;
    *(uint8_t*)0x7fff001fed79 = t633;
    *(uint64_t*)0x7fff001fed78 = v3109;

    // 0x180a12f26: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t634;
    *(uint8_t*)0x7fff001fed76 = t635;
    *(uint8_t*)0x7fff001fed75 = t636;
    *(uint8_t*)0x7fff001fed74 = t637;
    *(uint8_t*)0x7fff001fed73 = t638;
    *(uint8_t*)0x7fff001fed72 = t639;
    *(uint8_t*)0x7fff001fed71 = t640;
    *(uint64_t*)0x7fff001fed70 = v3122;

    // 0x180a12f35: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x180a12f41: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3148;

    // 0x180a12f4d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3161;

    // 0x180a12f5c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x180a12f6b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3187;

    // 0x180a12f79: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x59f = 0x0;
    *(uint8_t*)0x59e = 0x0;
    *(uint8_t*)0x59d = 0x0;
    *(uint8_t*)0x59c = 0x0;
    *(uint8_t*)0x59b = 0x0;
    *(uint8_t*)0x59a = 0x0;
    *(uint8_t*)0x599 = 0x0;
    *(uint64_t*)0x598 = v2995;

    // 0x180a12fe0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3313;

    // 0x180a1300e: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3373;

    // 0x180a1303c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3433;

    // 0x180a1306a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3493;

    // 0x180a130d2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xb6;
    *(uint8_t*)0x7fff001feda6 = 0x20;
    *(uint8_t*)0x7fff001feda5 = 0xd;
    *(uint8_t*)0x7fff001feda4 = 0x59;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x11;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v3514;

    // 0x180a13150: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180a131fe: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t641;
    *(uint8_t*)0x7fff001fece6 = t642;
    *(uint8_t*)0x7fff001fece5 = t643;
    *(uint8_t*)0x7fff001fece4 = t644;
    *(uint8_t*)0x7fff001fece3 = t645;
    *(uint8_t*)0x7fff001fece2 = t646;
    *(uint8_t*)0x7fff001fece1 = t647;
    *(uint64_t*)0x7fff001fece0 = v3970;

    // 0x180a13255: cmp r12, rax
    *(bytes<0>*)<sym> = t648;

    // 0x180a13262: and r9d, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x180a13265: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t650;
    *(uint8_t*)0x7fff001fed6e = t651;
    *(uint8_t*)0x7fff001fed6d = t652;
    *(uint8_t*)0x7fff001fed6c = t653;
    *(uint8_t*)0x7fff001fed6b = t654;
    *(uint8_t*)0x7fff001fed6a = t655;
    *(uint8_t*)0x7fff001fed69 = t656;
    *(uint64_t*)0x7fff001fed68 = v4087;

    // 0x180a1335e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5c55b40d0088f42f;

    // 0x180a13373: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4386;

    // 0x180a1338c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4403;

    // 0x180a133a5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4420;

    // 0x180a133bb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4437;

    // 0x180a133d0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4452;

    // 0x180a133e2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4467;

    // 0x180a133f7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4482;

    // 0x180a1341a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4503;

    // 0x180a1344d: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0xde;
    *(uint8_t*)0x7fff001fecee = 0x68;
    *(uint8_t*)0x7fff001feced = 0x81;
    *(uint8_t*)0x7fff001fecec = 0x3f;
    *(uint8_t*)0x7fff001feceb = 0xfa;
    *(uint8_t*)0x7fff001fecea = 0xd0;
    *(uint8_t*)0x7fff001fece9 = 0x7;
    *(uint64_t*)0x7fff001fece8 = v4574;

    // 0x180a134d5: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x22;

    // 0x180a134e2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4749;

    // 0x180a134f3: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t657;
    *(uint8_t*)0x7fff001fee06 = t658;
    *(uint8_t*)0x7fff001fee05 = t659;
    *(uint8_t*)0x7fff001fee04 = t660;
    *(uint8_t*)0x7fff001fee03 = t661;
    *(uint8_t*)0x7fff001fee02 = t662;
    *(uint8_t*)0x7fff001fee01 = t663;
    *(uint64_t*)0x7fff001fee00 = v4658;

    // 0x180a1350e: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180a13551: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180a13568: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4818;

    // 0x180a135a0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x475d4713d98494ee;

    // 0x180a135af: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180a135b8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4994;

    // 0x180a135eb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x76;
    *(uint8_t*)0x7fff001fecf6 = 0xa;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0xa;
    *(uint8_t*)0x7fff001fecf3 = 0xf;
    *(uint8_t*)0x7fff001fecf2 = 0x7c;
    *(uint8_t*)0x7fff001fecf1 = 0x2b;
    *(uint64_t*)0x7fff001fecf0 = v5065;

    // 0x180a135f5: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t664;
    *(uint8_t*)0x7fff001fed3e = t665;
    *(uint8_t*)0x7fff001fed3d = t666;
    *(uint8_t*)0x7fff001fed3c = t667;
    *(uint8_t*)0x7fff001fed3b = t668;
    *(uint8_t*)0x7fff001fed3a = t669;
    *(uint8_t*)0x7fff001fed39 = t670;
    *(uint64_t*)0x7fff001fed38 = v4792;

    // 0x180a1368f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5261;

    // 0x180a1369a: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5274;

    // 0x180a136ae: cmp rdx, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x180a136ee: cmp rdi, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x180a136f5: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t673;
    *(uint8_t*)0x7fff001fee2e = t673;

    // 0x180a13732: cmp rdi, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x180a13738: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t675;
    *(uint8_t*)0x7fff001fee2f = t675;

    // 0x180a1376a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t676;
    *(uint8_t*)0x7fff001fed06 = t677;
    *(uint8_t*)0x7fff001fed05 = t678;
    *(uint8_t*)0x7fff001fed04 = t679;
    *(uint8_t*)0x7fff001fed03 = t680;
    *(uint8_t*)0x7fff001fed02 = t681;
    *(uint8_t*)0x7fff001fed01 = t682;
    *(uint64_t*)0x7fff001fed00 = v5511;

    // 0x180a137ea: mov ecx, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x180a137f2: movzx eax, cl
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x180a137f8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5698;

    // 0x180a13813: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb4f2dc478d2c4f46;

    // 0x180a13856: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdcadedf0ad7f49c7;

    // 0x180a138a3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc16ac36755f192d0;

    // 0x180a138db: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x84;
    *(uint8_t*)0x7fff001fed36 = 0x21;
    *(uint8_t*)0x7fff001fed35 = 0xea;
    *(uint8_t*)0x7fff001fed34 = 0x17;
    *(uint8_t*)0x7fff001fed33 = 0x18;
    *(uint8_t*)0x7fff001fed32 = 0x84;
    *(uint8_t*)0x7fff001fed31 = 0xcc;
    *(uint64_t*)0x7fff001fed30 = v5973;

    // 0x180a13937: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6089;

    // 0x180a1393e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t686;
    *(uint8_t*)0x7fff001fee16 = t687;
    *(uint8_t*)0x7fff001fee15 = t688;
    *(uint8_t*)0x7fff001fee14 = t689;
    *(uint8_t*)0x7fff001fee13 = t690;
    *(uint8_t*)0x7fff001fee12 = t691;
    *(uint8_t*)0x7fff001fee11 = t692;
    *(uint64_t*)0x7fff001fee10 = v6113;

    // 0x180a13963: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6179;

    // 0x180a1398b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6233;

    // 0x180a139a7: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6268;

    // 0x180a139c6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6303;

    // 0x180a139e5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6338;

    // 0x180a13a04: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6373;

    // 0x180a13a20: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6408;

    // 0x180a13a3c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6443;

    // 0x180a13a72: movzx eax, al
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x180a13a75: or eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t695;

    // 0x180a13a90: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6574;

    // 0x180a13a97: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6593;

    // 0x180a13aa8: mov ecx, r10d
    *(bytes<0>*)<sym> = t696;

    // 0x180a13aab: and ecx, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x180a13ab3: mov r8d, r10d
    *(bytes<0>*)<sym> = t696;

    // 0x180a13ab6: and r8d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x180a13abd: and r11d, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x180a13ac0: and r10d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x180a13aee: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t701;
    *(uint8_t*)0x7fff001fedae = t702;
    *(uint8_t*)0x7fff001fedad = t703;
    *(uint8_t*)0x7fff001fedac = t704;
    *(uint8_t*)0x7fff001fedab = t705;
    *(uint8_t*)0x7fff001fedaa = t706;
    *(uint8_t*)0x7fff001feda9 = t707;
    *(uint64_t*)0x7fff001feda8 = v6685;

    // 0x180a13b00: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6708;

    // 0x180a13b0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6725;

    // 0x180a13b26: shl r8d, 2
    *(bytes<0>*)<sym> = t708;

    // 0x180a13b2a: lea ebx, [r8 + r8*8]
    *(bytes<0>*)<sym> = t709;

    // 0x180a13b2e: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint32_t*)0x7fff001fee18 = v6782;

    // 0x180a13b31: shr ecx, 0xd
    *(bytes<0>*)<sym> = t713;

    // 0x180a13b34: lea edx, [rcx + rcx*8]
    *(bytes<0>*)<sym> = t714;

    // 0x180a13b39: shl eax, 0xf
    *(bytes<0>*)<sym> = t715;

    // 0x180a13b3c: add eax, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x180a13b46: add r12d, 0x60
    *(bytes<0>*)<sym> = t717;

    // 0x180a13b53: and r8d, r13d
    *(bytes<0>*)<sym> = t718;

    // 0x180a13b56: and ebx, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x180a13b59: and r12d, r15d
    *(bytes<0>*)<sym> = t720;

    // 0x180a13b68: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180a13b6b: shl r10d, 2
    *(bytes<0>*)<sym> = t721;

    // 0x180a13b6f: shr r11d, 0xd
    *(bytes<0>*)<sym> = t722;

    // 0x180a13b73: lea r14d, [r11 + r11*8]
    *(bytes<0>*)<sym> = t723;

    // 0x180a13b7a: shl r11d, 0xf
    *(bytes<0>*)<sym> = t724;

    // 0x180a13b7e: shr edx, 0xf
    *(bytes<0>*)<sym> = t725;

    // 0x180a13b83: cmp r9d, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x180a13b86: lea r9d, [r10 + r10*8]
    *(bytes<0>*)<sym> = t727;

    // 0x180a13b8a: mov dword ptr [rbp - 0x68], r9d
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint32_t*)0x7fff001fedc8 = v6940;

    // 0x180a13b91: add r11d, r9d
    *(bytes<0>*)<sym> = t731;

    // 0x180a13b94: and r13d, r11d
    *(bytes<0>*)<sym> = t732;

    // 0x180a13b97: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t733;

    // 0x180a13b9b: adc r11d, edx
    *(bytes<0>*)<sym> = t734;

    // 0x180a13ba1: and r10d, r15d
    *(bytes<0>*)<sym> = t735;

    // 0x180a13ba4: add r11d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x180a13bab: and edx, r15d
    *(bytes<0>*)<sym> = t737;

    // 0x180a13bae: cmp r12d, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x180a13bb1: adc eax, r11d
    *(bytes<0>*)<sym> = t739;

    // 0x180a13bb4: and r15d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x180a13bbe: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t741;
    *(uint8_t*)0x7fff001fee1e = t742;
    *(uint8_t*)0x7fff001fee1d = t743;
    *(uint8_t*)0x7fff001fee1c = t744;
    *(uint8_t*)0x7fff001fee1b = t745;
    *(uint8_t*)0x7fff001fee1a = t746;
    *(uint8_t*)0x7fff001fee19 = t747;
    *(uint64_t*)0x7fff001fee18 = v7047;

    // 0x180a13bcd: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = t748;

    // 0x180a13bd3: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t737;

    // 0x180a13be8: lea r8d, [r8 + r8*8]
    *(bytes<0>*)<sym> = t749;

    // 0x180a13bec: shr r14d, 0xf
    *(bytes<0>*)<sym> = t750;

    // 0x180a13bf0: lea r8d, [r14 + r8*4]
    *(bytes<0>*)<sym> = t751;

    // 0x180a13bfa: cmp dword ptr [rbp - 0x68], r13d
    *(bytes<0>*)<sym> = t752;

    // 0x180a13c01: add ebx, r8d
    *(bytes<0>*)<sym> = t753;

    // 0x180a13c06: cmp r13d, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x180a13c0c: add eax, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x180a13c0e: cmp r15d, edx
    *(bytes<0>*)<sym> = t756;

    // 0x180a13c1c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v7192;

    // 0x180a13c24: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7205;

    // 0x180a13c30: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v7218;

    // 0x180a13c3f: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7231;

    // 0x180a13c4e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7244;

    // 0x180a13c5d: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7257;

    // 0x180a13c6c: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7270;

    // 0x180a13c7b: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7283;

    // 0x180a13c87: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7296;

    // 0x180a13c93: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7309;

    // 0x180a13cae: movzx eax, al
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x180a13cee: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t766;
    *(uint8_t*)0x7fff001fefb6 = t767;
    *(uint8_t*)0x7fff001fefb5 = t768;
    *(uint8_t*)0x7fff001fefb4 = t769;
    *(uint8_t*)0x7fff001fefb3 = t770;
    *(uint8_t*)0x7fff001fefb2 = t771;
    *(uint8_t*)0x7fff001fefb1 = t772;
    *(uint64_t*)0x7fff001fefb0 = v7446;

    // 0x180a13dfe: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t773;
    *(uint8_t*)0x7fff001fefde = t774;
    *(uint8_t*)0x7fff001fefdd = t775;
    *(uint8_t*)0x7fff001fefdc = t776;
    *(uint8_t*)0x7fff001fefdb = t777;
    *(uint8_t*)0x7fff001fefda = t778;
    *(uint8_t*)0x7fff001fefd9 = t779;
    *(uint64_t*)0x7fff001fefd8 = v7755;

    // 0x180a13e7e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x6;
    *(uint64_t*)0x7fff001fefe0 = v7893;

    // 0x180a13ea2: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x3;
    *(uint64_t*)0x7fff001fefe8 = v7934;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8137;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t780;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff6d7 = v7764;
    *(uint8_t*)0x7fff001ff6d6 = v7765;
    *(uint8_t*)0x7fff001ff6d5 = v7766;
    *(uint8_t*)0x7fff001ff6d4 = v7767;
    *(uint8_t*)0x7fff001ff6d3 = v7768;
    *(uint8_t*)0x7fff001ff6d2 = v7769;
    *(uint8_t*)0x7fff001ff6d1 = v7770;
    *(uint8_t*)0x7fff001ff6cf = v2663;
    *(uint8_t*)0x7fff001ff6ce = v2664;
    *(uint8_t*)0x7fff001ff6cd = v2665;
    *(uint8_t*)0x7fff001ff6cc = v2666;
    *(uint8_t*)0x7fff001ff6cb = v2667;
    *(uint8_t*)0x7fff001ff6ca = v2668;
    *(uint8_t*)0x7fff001ff6c9 = v2669;
    *(uint128_t*)0x7fff001ff6c8 = v8163;
    *(uint8_t*)0x7fff001ff6c7 = 0x0;
    *(uint8_t*)0x7fff001ff6c6 = 0x0;
    *(uint8_t*)0x7fff001ff6c5 = 0x0;
    *(uint8_t*)0x7fff001ff6c4 = 0x0;
    *(uint8_t*)0x7fff001ff6c3 = 0x0;
    *(uint8_t*)0x7fff001ff6c2 = 0x0;
    *(uint8_t*)0x7fff001ff6c1 = 0x0;
    *(uint8_t*)0x7fff001ff6c0 = 0x0;
    *(uint8_t*)0x7fff001ff6bf = 0x0;
    *(uint8_t*)0x7fff001ff6be = 0x0;
    *(uint8_t*)0x7fff001ff6bd = 0x0;
    *(uint8_t*)0x7fff001ff6bc = 0x0;
    *(uint8_t*)0x7fff001ff6bb = 0x0;
    *(uint8_t*)0x7fff001ff6ba = 0x0;
    *(uint8_t*)0x7fff001ff6b9 = 0x0;
    *(uint128_t*)0x7fff001ff6b8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff6b7 = v2633;
    *(uint8_t*)0x7fff001ff6b6 = v2634;
    *(uint8_t*)0x7fff001ff6b5 = v2635;
    *(uint8_t*)0x7fff001ff6b4 = v2636;
    *(uint8_t*)0x7fff001ff6b3 = v2637;
    *(uint8_t*)0x7fff001ff6b2 = v2638;
    *(uint8_t*)0x7fff001ff6b1 = v2639;
    *(uint8_t*)0x7fff001ff6af = v7455;
    *(uint8_t*)0x7fff001ff6ae = v7456;
    *(uint8_t*)0x7fff001ff6ad = v7457;
    *(uint8_t*)0x7fff001ff6ac = v7458;
    *(uint8_t*)0x7fff001ff6ab = v7459;
    *(uint8_t*)0x7fff001ff6aa = v7460;
    *(uint8_t*)0x7fff001ff6a9 = v7461;
    *(uint128_t*)0x7fff001ff6a8 = v8224;
    *(uint8_t*)0x7fff001ff6a7 = 0x0;
    *(uint8_t*)0x7fff001ff6a6 = 0x0;
    *(uint8_t*)0x7fff001ff6a5 = 0x0;
    *(uint8_t*)0x7fff001ff6a4 = 0x0;
    *(uint8_t*)0x7fff001ff6a3 = 0x0;
    *(uint8_t*)0x7fff001ff6a2 = 0x0;
    *(uint8_t*)0x7fff001ff6a1 = 0x0;
    *(uint8_t*)0x7fff001ff6a0 = 0x0;
    *(uint8_t*)0x7fff001ff69f = 0x0;
    *(uint8_t*)0x7fff001ff69e = 0x0;
    *(uint8_t*)0x7fff001ff69d = 0x0;
    *(uint8_t*)0x7fff001ff69c = 0x0;
    *(uint8_t*)0x7fff001ff69b = 0x0;
    *(uint8_t*)0x7fff001ff69a = 0x0;
    *(uint8_t*)0x7fff001ff699 = 0x0;
    *(uint128_t*)0x7fff001ff698 = 0x0;
    *(uint8_t*)0x7fff001ff697 = 0x0;
    *(uint8_t*)0x7fff001ff696 = 0x0;
    *(uint8_t*)0x7fff001ff695 = 0x0;
    *(uint8_t*)0x7fff001ff694 = 0x0;
    *(uint8_t*)0x7fff001ff693 = 0x0;
    *(uint8_t*)0x7fff001ff692 = 0x0;
    *(uint8_t*)0x7fff001ff691 = 0x0;
    *(uint8_t*)0x7fff001ff690 = 0x0;
    *(uint8_t*)0x7fff001ff68f = 0x0;
    *(uint8_t*)0x7fff001ff68e = 0x0;
    *(uint8_t*)0x7fff001ff68d = 0x0;
    *(uint8_t*)0x7fff001ff68c = 0x0;
    *(uint8_t*)0x7fff001ff68b = 0x0;
    *(uint8_t*)0x7fff001ff68a = 0x0;
    *(uint8_t*)0x7fff001ff689 = 0x0;
    *(uint128_t*)0x7fff001ff688 = 0x0;
    *(uint8_t*)0x7fff001ff687 = 0x0;
    *(uint8_t*)0x7fff001ff686 = 0x0;
    *(uint8_t*)0x7fff001ff685 = 0x0;
    *(uint8_t*)0x7fff001ff684 = 0x0;
    *(uint8_t*)0x7fff001ff683 = 0x0;
    *(uint8_t*)0x7fff001ff682 = 0x0;
    *(uint8_t*)0x7fff001ff681 = 0x0;
    *(uint8_t*)0x7fff001ff680 = 0x0;
    *(uint8_t*)0x7fff001ff67f = 0x0;
    *(uint8_t*)0x7fff001ff67e = 0x0;
    *(uint8_t*)0x7fff001ff67d = 0x0;
    *(uint8_t*)0x7fff001ff67c = 0x0;
    *(uint8_t*)0x7fff001ff67b = 0x0;
    *(uint8_t*)0x7fff001ff67a = 0x0;
    *(uint8_t*)0x7fff001ff679 = 0x0;
    *(uint128_t*)0x7fff001ff678 = 0x0;
    *(uint8_t*)0x7fff001ff66f = 0x0;
    *(uint8_t*)0x7fff001ff66e = 0x0;
    *(uint8_t*)0x7fff001ff66d = 0x0;
    *(uint8_t*)0x7fff001ff66c = 0x0;
    *(uint8_t*)0x7fff001ff66b = 0x0;
    *(uint8_t*)0x7fff001ff66a = 0x0;
    *(uint8_t*)0x7fff001ff669 = 0x0;
    *(uint128_t*)0x7fff001ff668 = 0x0;
    *(uint8_t*)0x7fff001ff667 = 0x0;
    *(uint8_t*)0x7fff001ff666 = 0x0;
    *(uint8_t*)0x7fff001ff665 = 0x0;
    *(uint8_t*)0x7fff001ff664 = 0x0;
    *(uint8_t*)0x7fff001ff663 = 0x0;
    *(uint8_t*)0x7fff001ff662 = 0x0;
    *(uint8_t*)0x7fff001ff661 = 0x0;
    *(uint8_t*)0x7fff001ff660 = 0x0;
    *(uint8_t*)0x7fff001ff65f = 0x0;
    *(uint8_t*)0x7fff001ff65e = 0x0;
    *(uint8_t*)0x7fff001ff65d = 0x0;
    *(uint8_t*)0x7fff001ff65c = 0x0;
    *(uint8_t*)0x7fff001ff65b = 0x0;
    *(uint8_t*)0x7fff001ff65a = 0x0;
    *(uint8_t*)0x7fff001ff659 = 0x0;
    *(uint128_t*)0x7fff001ff658 = 0x0;
    *(uint8_t*)0x7fff001ff657 = 0x0;
    *(uint8_t*)0x7fff001ff656 = 0x0;
    *(uint8_t*)0x7fff001ff655 = 0x0;
    *(uint8_t*)0x7fff001ff654 = 0x0;
    *(uint8_t*)0x7fff001ff653 = 0x0;
    *(uint8_t*)0x7fff001ff652 = 0x0;
    *(uint8_t*)0x7fff001ff651 = 0x0;
    *(uint8_t*)0x7fff001ff650 = 0x0;
    *(uint8_t*)0x7fff001ff64f = 0x0;
    *(uint8_t*)0x7fff001ff64e = 0x0;
    *(uint8_t*)0x7fff001ff64d = 0x0;
    *(uint8_t*)0x7fff001ff64c = 0x0;
    *(uint8_t*)0x7fff001ff64b = 0x0;
    *(uint8_t*)0x7fff001ff64a = 0x0;
    *(uint8_t*)0x7fff001ff649 = 0x0;
    *(uint128_t*)0x7fff001ff648 = 0x0;
    *(uint8_t*)0x7fff001ff647 = 0x0;
    *(uint8_t*)0x7fff001ff646 = 0x0;
    *(uint8_t*)0x7fff001ff645 = 0x0;
    *(uint8_t*)0x7fff001ff644 = 0x0;
    *(uint8_t*)0x7fff001ff643 = 0x0;
    *(uint8_t*)0x7fff001ff642 = 0x0;
    *(uint8_t*)0x7fff001ff641 = 0x0;
    *(uint8_t*)0x7fff001ff640 = 0x0;
    *(uint8_t*)0x7fff001ff63f = 0x0;
    *(uint8_t*)0x7fff001ff63e = 0x0;
    *(uint8_t*)0x7fff001ff63d = 0x0;
    *(uint8_t*)0x7fff001ff63c = 0x0;
    *(uint8_t*)0x7fff001ff63b = 0x0;
    *(uint8_t*)0x7fff001ff63a = 0x0;
    *(uint8_t*)0x7fff001ff639 = 0x0;
    *(uint128_t*)0x7fff001ff638 = 0x0;
    *(uint8_t*)0x7fff001ff62f = 0x0;
    *(uint8_t*)0x7fff001ff62e = 0x0;
    *(uint8_t*)0x7fff001ff62d = 0x0;
    *(uint8_t*)0x7fff001ff62c = 0x0;
    *(uint8_t*)0x7fff001ff62b = 0x0;
    *(uint8_t*)0x7fff001ff62a = 0x0;
    *(uint8_t*)0x7fff001ff629 = 0x0;
    *(uint128_t*)0x7fff001ff628 = 0x0;
    *(uint8_t*)0x7fff001ff627 = 0x0;
    *(uint8_t*)0x7fff001ff626 = 0x0;
    *(uint8_t*)0x7fff001ff625 = 0x0;
    *(uint8_t*)0x7fff001ff624 = 0x0;
    *(uint8_t*)0x7fff001ff623 = 0x0;
    *(uint8_t*)0x7fff001ff622 = 0x0;
    *(uint8_t*)0x7fff001ff621 = 0x0;
    *(uint8_t*)0x7fff001ff620 = 0x0;
    *(uint8_t*)0x7fff001ff61f = 0x0;
    *(uint8_t*)0x7fff001ff61e = 0x0;
    *(uint8_t*)0x7fff001ff61d = 0x0;
    *(uint8_t*)0x7fff001ff61c = 0x0;
    *(uint8_t*)0x7fff001ff61b = 0x0;
    *(uint8_t*)0x7fff001ff61a = 0x0;
    *(uint8_t*)0x7fff001ff619 = 0x0;
    *(uint128_t*)0x7fff001ff618 = 0x0;
    *(uint8_t*)0x7fff001ff617 = 0x0;
    *(uint8_t*)0x7fff001ff616 = 0x0;
    *(uint8_t*)0x7fff001ff615 = 0x0;
    *(uint8_t*)0x7fff001ff614 = 0x0;
    *(uint8_t*)0x7fff001ff613 = 0x0;
    *(uint8_t*)0x7fff001ff612 = 0x0;
    *(uint8_t*)0x7fff001ff611 = 0x0;
    *(uint8_t*)0x7fff001ff610 = 0x0;
    *(uint8_t*)0x7fff001ff60f = 0x0;
    *(uint8_t*)0x7fff001ff60e = 0x0;
    *(uint8_t*)0x7fff001ff60d = 0x0;
    *(uint8_t*)0x7fff001ff60c = 0x0;
    *(uint8_t*)0x7fff001ff60b = 0x0;
    *(uint8_t*)0x7fff001ff60a = 0x0;
    *(uint8_t*)0x7fff001ff609 = 0x0;
    *(uint128_t*)0x7fff001ff608 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff607 = v2415;
    *(uint8_t*)0x7fff001ff606 = v2416;
    *(uint8_t*)0x7fff001ff605 = v2417;
    *(uint8_t*)0x7fff001ff604 = v2418;
    *(uint8_t*)0x7fff001ff603 = v2419;
    *(uint8_t*)0x7fff001ff602 = v2420;
    *(uint8_t*)0x7fff001ff601 = v2421;
    *(uint8_t*)0x7fff001ff600 = v2422;
    *(uint8_t*)0x7fff001ff5ff = v2401;
    *(uint8_t*)0x7fff001ff5fe = v2402;
    *(uint8_t*)0x7fff001ff5fd = v2403;
    *(uint8_t*)0x7fff001ff5fc = v2404;
    *(uint8_t*)0x7fff001ff5fb = v2405;
    *(uint8_t*)0x7fff001ff5fa = v2406;
    *(uint8_t*)0x7fff001ff5f9 = v2407;
    *(uint128_t*)0x7fff001ff5f8 = v8555;
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint128_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint8_t*)0x7fff001ff5e0 = 0x0;
    *(uint8_t*)0x7fff001ff5df = 0x0;
    *(uint8_t*)0x7fff001ff5de = 0x0;
    *(uint8_t*)0x7fff001ff5dd = 0x0;
    *(uint8_t*)0x7fff001ff5dc = 0x0;
    *(uint8_t*)0x7fff001ff5db = 0x0;
    *(uint8_t*)0x7fff001ff5da = 0x0;
    *(uint8_t*)0x7fff001ff5d9 = 0x0;
    *(uint128_t*)0x7fff001ff5d8 = 0x0;
    *(uint8_t*)0x7fff001ff5d7 = 0x0;
    *(uint8_t*)0x7fff001ff5d6 = 0x0;
    *(uint8_t*)0x7fff001ff5d5 = 0x0;
    *(uint8_t*)0x7fff001ff5d4 = 0x0;
    *(uint8_t*)0x7fff001ff5d3 = 0x0;
    *(uint8_t*)0x7fff001ff5d2 = 0x0;
    *(uint8_t*)0x7fff001ff5d1 = 0x0;
    *(uint8_t*)0x7fff001ff5d0 = 0x0;
    *(uint8_t*)0x7fff001ff5cf = 0x0;
    *(uint8_t*)0x7fff001ff5ce = 0x0;
    *(uint8_t*)0x7fff001ff5cd = 0x0;
    *(uint8_t*)0x7fff001ff5cc = 0x0;
    *(uint8_t*)0x7fff001ff5cb = 0x0;
    *(uint8_t*)0x7fff001ff5ca = 0x0;
    *(uint8_t*)0x7fff001ff5c9 = 0x0;
    *(uint128_t*)0x7fff001ff5c8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff5c7 = v2316;
    *(uint8_t*)0x7fff001ff5c6 = v2317;
    *(uint8_t*)0x7fff001ff5c5 = v2318;
    *(uint8_t*)0x7fff001ff5c4 = v2319;
    *(uint8_t*)0x7fff001ff5c3 = v2320;
    *(uint8_t*)0x7fff001ff5c2 = v2321;
    *(uint8_t*)0x7fff001ff5c1 = v2322;
    *(uint8_t*)0x7fff001ff5c0 = v2323;
    *(uint8_t*)0x7fff001ff5bf = v2305;
    *(uint8_t*)0x7fff001ff5be = v2306;
    *(uint8_t*)0x7fff001ff5bd = v2307;
    *(uint8_t*)0x7fff001ff5bc = v2308;
    *(uint8_t*)0x7fff001ff5bb = v2309;
    *(uint8_t*)0x7fff001ff5ba = v2310;
    *(uint8_t*)0x7fff001ff5b9 = v2311;
    *(uint128_t*)0x7fff001ff5b8 = v8676;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff5b7 = v2294;
    *(uint8_t*)0x7fff001ff5b6 = v2295;
    *(uint8_t*)0x7fff001ff5b5 = v2296;
    *(uint8_t*)0x7fff001ff5b4 = v2297;
    *(uint8_t*)0x7fff001ff5b3 = v2298;
    *(uint8_t*)0x7fff001ff5b2 = v2299;
    *(uint8_t*)0x7fff001ff5b1 = v2300;
    *(uint8_t*)0x7fff001ff5af = v2275;
    *(uint8_t*)0x7fff001ff5ae = v2276;
    *(uint8_t*)0x7fff001ff5ad = v2277;
    *(uint8_t*)0x7fff001ff5ac = v2278;
    *(uint8_t*)0x7fff001ff5ab = v2279;
    *(uint8_t*)0x7fff001ff5aa = v2280;
    *(uint8_t*)0x7fff001ff5a9 = v2281;
    *(uint128_t*)0x7fff001ff5a8 = v8707;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint8_t*)0x7fff001ff5a0 = 0x0;
    *(uint8_t*)0x7fff001ff59f = 0x0;
    *(uint8_t*)0x7fff001ff59e = 0x0;
    *(uint8_t*)0x7fff001ff59d = 0x0;
    *(uint8_t*)0x7fff001ff59c = 0x0;
    *(uint8_t*)0x7fff001ff59b = 0x0;
    *(uint8_t*)0x7fff001ff59a = 0x0;
    *(uint8_t*)0x7fff001ff599 = 0x0;
    *(uint128_t*)0x7fff001ff598 = 0x0;
    *(uint8_t*)0x7fff001ff597 = 0x0;
    *(uint8_t*)0x7fff001ff596 = 0x0;
    *(uint8_t*)0x7fff001ff595 = 0x0;
    *(uint8_t*)0x7fff001ff594 = 0x0;
    *(uint8_t*)0x7fff001ff593 = 0x0;
    *(uint8_t*)0x7fff001ff592 = 0x0;
    *(uint8_t*)0x7fff001ff591 = 0x0;
    *(uint8_t*)0x7fff001ff590 = 0x0;
    *(uint8_t*)0x7fff001ff58f = 0x0;
    *(uint8_t*)0x7fff001ff58e = 0x0;
    *(uint8_t*)0x7fff001ff58d = 0x0;
    *(uint8_t*)0x7fff001ff58c = 0x1;
    *(uint8_t*)0x7fff001ff58b = 0x7f;
    *(uint8_t*)0x7fff001ff58a = 0xff;
    *(uint8_t*)0x7fff001ff589 = 0xb6;
    *(uint128_t*)0x7fff001ff588 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff587 = 0x0;
    *(uint8_t*)0x7fff001ff586 = 0x0;
    *(uint8_t*)0x7fff001ff585 = 0x0;
    *(uint8_t*)0x7fff001ff584 = 0x0;
    *(uint8_t*)0x7fff001ff583 = 0x0;
    *(uint8_t*)0x7fff001ff582 = 0x0;
    *(uint8_t*)0x7fff001ff581 = 0x0;
    *(uint8_t*)0x7fff001ff580 = 0x0;
    *(uint8_t*)0x7fff001ff57f = 0x0;
    *(uint8_t*)0x7fff001ff57e = 0x0;
    *(uint8_t*)0x7fff001ff57d = 0x0;
    *(uint8_t*)0x7fff001ff57c = 0x0;
    *(uint8_t*)0x7fff001ff57b = 0x0;
    *(uint8_t*)0x7fff001ff57a = 0x0;
    *(uint8_t*)0x7fff001ff579 = 0x0;
    *(uint128_t*)0x7fff001ff578 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t785;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff577 = v2165;
    *(uint8_t*)0x7fff001ff576 = v2166;
    *(uint8_t*)0x7fff001ff575 = v2167;
    *(uint8_t*)0x7fff001ff574 = v2168;
    *(uint8_t*)0x7fff001ff573 = v2169;
    *(uint8_t*)0x7fff001ff572 = v2170;
    *(uint8_t*)0x7fff001ff571 = v2171;
    *(uint8_t*)0x7fff001ff570 = v2172;
    *(uint8_t*)0x7fff001ff56f = v2146;
    *(uint8_t*)0x7fff001ff56e = v2147;
    *(uint8_t*)0x7fff001ff56d = v2148;
    *(uint8_t*)0x7fff001ff56c = v2149;
    *(uint8_t*)0x7fff001ff56b = v2150;
    *(uint8_t*)0x7fff001ff56a = v2151;
    *(uint8_t*)0x7fff001ff569 = v2152;
    *(uint128_t*)0x7fff001ff568 = v8828;
    *(uint8_t*)0x7fff001ff567 = 0x0;
    *(uint8_t*)0x7fff001ff566 = 0x0;
    *(uint8_t*)0x7fff001ff565 = 0x0;
    *(uint8_t*)0x7fff001ff564 = 0x0;
    *(uint8_t*)0x7fff001ff563 = 0x0;
    *(uint8_t*)0x7fff001ff562 = 0x0;
    *(uint8_t*)0x7fff001ff561 = 0x0;
    *(uint8_t*)0x7fff001ff560 = 0x0;
    *(uint8_t*)0x7fff001ff55f = 0x0;
    *(uint8_t*)0x7fff001ff55e = 0x0;
    *(uint8_t*)0x7fff001ff55d = 0x0;
    *(uint8_t*)0x7fff001ff55c = 0x0;
    *(uint8_t*)0x7fff001ff55b = 0x0;
    *(uint8_t*)0x7fff001ff55a = 0x0;
    *(uint8_t*)0x7fff001ff559 = 0x0;
    *(uint128_t*)0x7fff001ff558 = 0x0;
    *(uint8_t*)0x7fff001ff557 = 0x0;
    *(uint8_t*)0x7fff001ff556 = 0x0;
    *(uint8_t*)0x7fff001ff555 = 0x0;
    *(uint8_t*)0x7fff001ff554 = 0x0;
    *(uint8_t*)0x7fff001ff553 = 0x0;
    *(uint8_t*)0x7fff001ff552 = 0x0;
    *(uint8_t*)0x7fff001ff551 = 0x0;
    *(uint8_t*)0x7fff001ff550 = 0x0;
    *(uint8_t*)0x7fff001ff54f = 0x0;
    *(uint8_t*)0x7fff001ff54e = 0x0;
    *(uint8_t*)0x7fff001ff54d = 0x0;
    *(uint8_t*)0x7fff001ff54c = 0x0;
    *(uint8_t*)0x7fff001ff54b = 0x0;
    *(uint8_t*)0x7fff001ff54a = 0x0;
    *(uint8_t*)0x7fff001ff549 = 0x0;
    *(uint128_t*)0x7fff001ff548 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t786;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff547 = v7208;
    *(uint8_t*)0x7fff001ff546 = v7209;
    *(uint8_t*)0x7fff001ff545 = v7210;
    *(uint8_t*)0x7fff001ff544 = v7211;
    *(uint8_t*)0x7fff001ff543 = v7212;
    *(uint8_t*)0x7fff001ff542 = v7213;
    *(uint8_t*)0x7fff001ff541 = v7214;
    *(uint8_t*)0x7fff001ff540 = v7215;
    *(uint8_t*)0x7fff001ff53f = v7195;
    *(uint8_t*)0x7fff001ff53e = v7196;
    *(uint8_t*)0x7fff001ff53d = v7197;
    *(uint8_t*)0x7fff001ff53c = v7198;
    *(uint8_t*)0x7fff001ff53b = v7199;
    *(uint8_t*)0x7fff001ff53a = v7200;
    *(uint8_t*)0x7fff001ff539 = v7201;
    *(uint128_t*)0x7fff001ff538 = v8919;

    // 0x181301b31: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff53f = t787;
    *(uint8_t*)0x7fff001ff53e = t788;
    *(uint8_t*)0x7fff001ff53d = t789;
    *(uint8_t*)0x7fff001ff53c = t790;
    *(uint8_t*)0x7fff001ff53b = t791;
    *(uint8_t*)0x7fff001ff53a = t792;
    *(uint8_t*)0x7fff001ff539 = t793;
    *(uint64_t*)0x7fff001ff538 = v8974;

    // 0x181301b3f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff6d8 = v8993;

    // 0x181301b51: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff6e0 = v9006;

    // 0x181301b66: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001ff6ef = t794;
    *(uint8_t*)0x7fff001ff6ee = t795;
    *(uint8_t*)0x7fff001ff6ed = t796;
    *(uint8_t*)0x7fff001ff6ec = t797;
    *(uint8_t*)0x7fff001ff6eb = t798;
    *(uint8_t*)0x7fff001ff6ea = t799;
    *(uint8_t*)0x7fff001ff6e9 = t800;
    *(uint64_t*)0x7fff001ff6e8 = v9021;

    // 0x18141bdcb: push rbp
    *(uint8_t*)0x7fff001ff527 = t801;
    *(uint8_t*)0x7fff001ff526 = t802;
    *(uint8_t*)0x7fff001ff525 = t803;
    *(uint8_t*)0x7fff001ff524 = t804;
    *(uint8_t*)0x7fff001ff523 = t805;
    *(uint8_t*)0x7fff001ff522 = t806;
    *(uint8_t*)0x7fff001ff521 = t807;
    *(uint64_t*)0x7fff001ff520 = v8133;

    // 0x18141bdfa: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x1;
    *(uint8_t*)0x7fff001ff40b = 0x7f;
    *(uint8_t*)0x7fff001ff40a = 0xff;
    *(uint8_t*)0x7fff001ff409 = 0xb6;
    *(uint64_t*)0x7fff001ff408 = v9082;

    // 0x18141be1b: cmp rdi, rax
    *(bytes<0>*)<sym> = t808;

    // 0x18141be1e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff51e = t809;
    *(uint8_t*)0x7fff001ff51e = t809;

    // 0x18141be2e: cmp rdi, rax
    *(bytes<0>*)<sym> = t810;

    // 0x18141be35: mov eax, esi
    *(bytes<0>*)<sym> = t811;

    // 0x18141be37: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001ff510 = t811;

    // 0x18141be47: cmp rdi, rsi
    *(bytes<0>*)<sym> = t812;

    // 0x18141be62: cmp rdi, rsi
    *(bytes<0>*)<sym> = t813;

    // 0x18141be68: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001ff4e3 = 0x0;
    *(uint8_t*)0x7fff001ff4e2 = 0x0;
    *(uint8_t*)0x7fff001ff4e1 = 0x0;
    *(uint8_t*)0x7fff001ff4e0 = t814;
    *(uint32_t*)0x7fff001ff4e0 = t815;

    // 0x18141be6d: movzx esi, bl
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x18141be81: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001ff4ff = t818;
    *(uint8_t*)0x7fff001ff4fe = t819;
    *(uint8_t*)0x7fff001ff4fd = t820;
    *(uint8_t*)0x7fff001ff4fc = t821;
    *(uint8_t*)0x7fff001ff4fb = t822;
    *(uint8_t*)0x7fff001ff4fa = t823;
    *(uint8_t*)0x7fff001ff4f9 = t824;
    *(uint64_t*)0x7fff001ff4f8 = v9084;

    // 0x18141be85: cmp rdi, rcx
    *(bytes<0>*)<sym> = t825;

    // 0x18141be8c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001ff508 = v9267;

    // 0x18141bf71: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001ff4cf = t826;
    *(uint8_t*)0x7fff001ff4ce = t827;
    *(uint8_t*)0x7fff001ff4cd = t828;
    *(uint8_t*)0x7fff001ff4cc = t829;
    *(uint8_t*)0x7fff001ff4cb = t830;
    *(uint8_t*)0x7fff001ff4ca = t831;
    *(uint8_t*)0x7fff001ff4c9 = t832;
    *(uint64_t*)0x7fff001ff4c8 = v9387;

    // 0x18141bfe7: cmp r10, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x18141bfee: and esi, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x18141c06c: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001ff4e7 = 0x0;
    *(uint8_t*)0x7fff001ff4e6 = 0x0;
    *(uint8_t*)0x7fff001ff4e5 = 0x0;
    *(uint8_t*)0x7fff001ff4e4 = 0x0;
    *(uint32_t*)0x7fff001ff4e4 = 0x0;

    // 0x18141c07f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint64_t*)0x7fff001ff448 = v9720;

    // 0x18141c0a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001ff4b7 = t835;
    *(uint8_t*)0x7fff001ff4b6 = t836;
    *(uint8_t*)0x7fff001ff4b5 = t837;
    *(uint8_t*)0x7fff001ff4b4 = t838;
    *(uint8_t*)0x7fff001ff4b3 = t839;
    *(uint8_t*)0x7fff001ff4b2 = t840;
    *(uint8_t*)0x7fff001ff4b1 = t841;
    *(uint64_t*)0x7fff001ff4b0 = v9905;

    // 0x18141c0ab: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001ff447 = t842;
    *(uint8_t*)0x7fff001ff446 = t843;
    *(uint8_t*)0x7fff001ff445 = t844;
    *(uint8_t*)0x7fff001ff444 = t845;
    *(uint8_t*)0x7fff001ff443 = t846;
    *(uint8_t*)0x7fff001ff442 = t847;
    *(uint8_t*)0x7fff001ff441 = t848;
    *(uint64_t*)0x7fff001ff440 = v9918;

    // 0x18141c0ba: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001ff46f = t849;
    *(uint8_t*)0x7fff001ff46e = t850;
    *(uint8_t*)0x7fff001ff46d = t851;
    *(uint8_t*)0x7fff001ff46c = t852;
    *(uint8_t*)0x7fff001ff46b = t853;
    *(uint8_t*)0x7fff001ff46a = t854;
    *(uint8_t*)0x7fff001ff469 = t855;
    *(uint64_t*)0x7fff001ff468 = v9931;

    // 0x18141c0c9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint64_t*)0x7fff001ff428 = v9944;

    // 0x18141c0d8: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint64_t*)0x7fff001ff438 = v9957;

    // 0x18141c0e7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001ff417 = t856;
    *(uint8_t*)0x7fff001ff416 = t857;
    *(uint8_t*)0x7fff001ff415 = t858;
    *(uint8_t*)0x7fff001ff414 = t859;
    *(uint8_t*)0x7fff001ff413 = t860;
    *(uint8_t*)0x7fff001ff412 = t861;
    *(uint8_t*)0x7fff001ff411 = t862;
    *(uint64_t*)0x7fff001ff410 = v9970;

    // 0x18141c0f6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001ff457 = t863;
    *(uint8_t*)0x7fff001ff456 = t864;
    *(uint8_t*)0x7fff001ff455 = t865;
    *(uint8_t*)0x7fff001ff454 = t866;
    *(uint8_t*)0x7fff001ff453 = t867;
    *(uint8_t*)0x7fff001ff452 = t868;
    *(uint8_t*)0x7fff001ff451 = t869;
    *(uint64_t*)0x7fff001ff450 = v9983;

    // 0x18141c105: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001ff427 = 0xc2;
    *(uint8_t*)0x7fff001ff426 = 0xca;
    *(uint8_t*)0x7fff001ff425 = 0x90;
    *(uint8_t*)0x7fff001ff424 = 0xfc;
    *(uint8_t*)0x7fff001ff423 = 0x69;
    *(uint8_t*)0x7fff001ff422 = 0x29;
    *(uint8_t*)0x7fff001ff421 = 0x8a;
    *(uint64_t*)0x7fff001ff420 = v9996;

    // 0x18141c15e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001ff45f = 0x70;
    *(uint8_t*)0x7fff001ff45e = 0xc0;
    *(uint8_t*)0x7fff001ff45d = 0x9;
    *(uint8_t*)0x7fff001ff45c = 0x31;
    *(uint8_t*)0x7fff001ff45b = 0xf3;
    *(uint8_t*)0x7fff001ff45a = 0xb8;
    *(uint8_t*)0x7fff001ff459 = 0x22;
    *(uint64_t*)0x7fff001ff458 = v10075;

    // 0x18141c17c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001ff467 = 0x2c;
    *(uint8_t*)0x7fff001ff466 = 0x6c;
    *(uint8_t*)0x7fff001ff465 = 0xa6;
    *(uint8_t*)0x7fff001ff464 = 0xae;
    *(uint8_t*)0x7fff001ff463 = 0x51;
    *(uint8_t*)0x7fff001ff462 = 0xe9;
    *(uint8_t*)0x7fff001ff461 = 0xce;
    *(uint64_t*)0x7fff001ff460 = v10113;

    // 0x18141c18e: and ecx, r13d
    *(bytes<0>*)<sym> = t870;

    // 0x18141c191: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001ff437 = t871;
    *(uint8_t*)0x7fff001ff436 = t872;
    *(uint8_t*)0x7fff001ff435 = t873;
    *(uint8_t*)0x7fff001ff434 = t874;
    *(uint8_t*)0x7fff001ff433 = t875;
    *(uint8_t*)0x7fff001ff432 = t876;
    *(uint8_t*)0x7fff001ff431 = t877;
    *(uint64_t*)0x7fff001ff430 = v10155;

    // 0x18141c1d0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001ff49f = 0x0;
    *(uint8_t*)0x7fff001ff49e = 0x0;
    *(uint8_t*)0x7fff001ff49d = 0x0;
    *(uint8_t*)0x7fff001ff49c = 0x0;
    *(uint8_t*)0x7fff001ff49b = 0x0;
    *(uint8_t*)0x7fff001ff49a = 0x0;
    *(uint8_t*)0x7fff001ff499 = 0x0;
    *(uint64_t*)0x7fff001ff498 = v10013;

    // 0x18141c1ea: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18141c20c: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18141c216: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18141c298: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001ff41f = 0xe8;
    *(uint8_t*)0x7fff001ff41e = 0xea;
    *(uint8_t*)0x7fff001ff41d = 0x27;
    *(uint8_t*)0x7fff001ff41c = 0x7;
    *(uint8_t*)0x7fff001ff41b = 0x25;
    *(uint8_t*)0x7fff001ff41a = 0xe0;
    *(uint8_t*)0x7fff001ff419 = 0xc6;
    *(uint64_t*)0x7fff001ff418 = v10517;

    // 0x18141c32d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint64_t*)0x7fff001ff470 = v10689;

    // 0x18141c375: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint64_t*)0x7fff001ff478 = v10781;

    // 0x18141c382: movzx eax, r13b
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x18141c3ab: and r9d, eax
    *(bytes<0>*)<sym> = t880;

    // 0x18141c3ae: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001ff4bf = t881;
    *(uint8_t*)0x7fff001ff4be = t882;
    *(uint8_t*)0x7fff001ff4bd = t883;
    *(uint8_t*)0x7fff001ff4bc = t884;
    *(uint8_t*)0x7fff001ff4bb = t885;
    *(uint8_t*)0x7fff001ff4ba = t886;
    *(uint8_t*)0x7fff001ff4b9 = t887;
    *(uint64_t*)0x7fff001ff4b8 = v10848;

    // 0x18141c3e9: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001ff4d7 = t888;
    *(uint8_t*)0x7fff001ff4d6 = t889;
    *(uint8_t*)0x7fff001ff4d5 = t890;
    *(uint8_t*)0x7fff001ff4d4 = t891;
    *(uint8_t*)0x7fff001ff4d3 = t892;
    *(uint8_t*)0x7fff001ff4d2 = t893;
    *(uint8_t*)0x7fff001ff4d1 = t894;
    *(uint64_t*)0x7fff001ff4d0 = v10928;

    // 0x18141c3f1: mov r15d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t811;

    // 0x18141c3f5: and eax, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x18141c3f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001ff4c7 = t896;
    *(uint8_t*)0x7fff001ff4c6 = t897;
    *(uint8_t*)0x7fff001ff4c5 = t898;
    *(uint8_t*)0x7fff001ff4c4 = t899;
    *(uint8_t*)0x7fff001ff4c3 = t900;
    *(uint8_t*)0x7fff001ff4c2 = t901;
    *(uint8_t*)0x7fff001ff4c1 = t902;
    *(uint64_t*)0x7fff001ff4c0 = v10949;

    // 0x18141c413: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff4df = t903;
    *(uint8_t*)0x7fff001ff4de = t904;
    *(uint8_t*)0x7fff001ff4dd = t905;
    *(uint8_t*)0x7fff001ff4dc = t906;
    *(uint8_t*)0x7fff001ff4db = t907;
    *(uint8_t*)0x7fff001ff4da = t908;
    *(uint8_t*)0x7fff001ff4d9 = t909;
    *(uint64_t*)0x7fff001ff4d8 = v10993;

    // 0x18141c426: cmp r8, rax
    *(bytes<0>*)<sym> = 0x85d75431a6d2520;

    // 0x18141c42c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001ff487 = 0x0;
    *(uint8_t*)0x7fff001ff486 = 0x0;
    *(uint8_t*)0x7fff001ff485 = 0x0;
    *(uint8_t*)0x7fff001ff484 = 0x0;
    *(uint8_t*)0x7fff001ff483 = 0x0;
    *(uint8_t*)0x7fff001ff482 = 0x0;
    *(uint8_t*)0x7fff001ff481 = 0x0;
    *(uint64_t*)0x7fff001ff480 = v11032;

    // 0x18141c472: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbaa9d3eee128d149;

    // 0x18141c478: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001ff48f = 0x0;
    *(uint8_t*)0x7fff001ff48e = 0x0;
    *(uint8_t*)0x7fff001ff48d = 0x0;
    *(uint8_t*)0x7fff001ff48c = 0x0;
    *(uint8_t*)0x7fff001ff48b = 0x0;
    *(uint8_t*)0x7fff001ff48a = 0x0;
    *(uint8_t*)0x7fff001ff489 = 0x0;
    *(uint64_t*)0x7fff001ff488 = v11124;

    // 0x18141c4c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x55e7b4d7b5044abc;

    // 0x18141c4c6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001ff497 = 0x0;
    *(uint8_t*)0x7fff001ff496 = 0x0;
    *(uint8_t*)0x7fff001ff495 = 0x0;
    *(uint8_t*)0x7fff001ff494 = 0x0;
    *(uint8_t*)0x7fff001ff493 = 0x0;
    *(uint8_t*)0x7fff001ff492 = 0x0;
    *(uint8_t*)0x7fff001ff491 = 0x0;
    *(uint64_t*)0x7fff001ff490 = v11223;

    // 0x18141c4d0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff500 = v11236;

    // 0x18141c5aa: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001ff4a7 = t910;
    *(uint8_t*)0x7fff001ff4a6 = t911;
    *(uint8_t*)0x7fff001ff4a5 = t912;
    *(uint8_t*)0x7fff001ff4a4 = t913;
    *(uint8_t*)0x7fff001ff4a3 = t914;
    *(uint8_t*)0x7fff001ff4a2 = t915;
    *(uint8_t*)0x7fff001ff4a1 = t916;
    *(uint64_t*)0x7fff001ff4a0 = v11480;

    // 0x18141c5f5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001ff4f7 = 0x0;
    *(uint8_t*)0x7fff001ff4f6 = 0x0;
    *(uint8_t*)0x7fff001ff4f5 = 0x7f;
    *(uint8_t*)0x7fff001ff4f4 = 0xff;
    *(uint8_t*)0x7fff001ff4f3 = 0x0;
    *(uint8_t*)0x7fff001ff4f2 = 0x1f;
    *(uint8_t*)0x7fff001ff4f1 = 0xf5;
    *(uint64_t*)0x7fff001ff4f0 = v8951;

    // 0x18141c60d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint64_t*)0x7fff001ff500 = v11617;

    // 0x18141c61b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001ff4ef = 0x95;
    *(uint8_t*)0x7fff001ff4ee = 0xf5;
    *(uint8_t*)0x7fff001ff4ed = 0x10;
    *(uint8_t*)0x7fff001ff4ec = 0xe9;
    *(uint8_t*)0x7fff001ff4eb = 0x12;
    *(uint8_t*)0x7fff001ff4ea = 0x91;
    *(uint8_t*)0x7fff001ff4e9 = 0x8d;
    *(uint64_t*)0x7fff001ff4e8 = v11646;

    // 0x18141c645: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001ff4af = t917;
    *(uint8_t*)0x7fff001ff4ae = t918;
    *(uint8_t*)0x7fff001ff4ad = t919;
    *(uint8_t*)0x7fff001ff4ac = t920;
    *(uint8_t*)0x7fff001ff4ab = t921;
    *(uint8_t*)0x7fff001ff4aa = t922;
    *(uint8_t*)0x7fff001ff4a9 = t923;
    *(uint64_t*)0x7fff001ff4a8 = v11706;

    // 0x18141c74a: movzx ecx, cl
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x18141c74d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff517 = t926;
    *(uint8_t*)0x7fff001ff516 = t927;
    *(uint8_t*)0x7fff001ff515 = t928;
    *(uint8_t*)0x7fff001ff514 = t929;
    *(uint8_t*)0x7fff001ff513 = t930;
    *(uint8_t*)0x7fff001ff512 = t931;
    *(uint8_t*)0x7fff001ff511 = t932;
    *(uint64_t*)0x7fff001ff510 = v12009;

    // 0x18141c758: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff51f = 0x0;

    // 0x18141c871: movzx eax, al
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x18141c874: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t935;

    // 0x18141c8c3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001ff50f = t936;
    *(uint8_t*)0x7fff001ff50e = t937;
    *(uint8_t*)0x7fff001ff50d = t938;
    *(uint8_t*)0x7fff001ff50c = t939;
    *(uint8_t*)0x7fff001ff50b = t940;
    *(uint8_t*)0x7fff001ff50a = t941;
    *(uint8_t*)0x7fff001ff509 = t942;
    *(uint64_t*)0x7fff001ff508 = v12364;

    // 0x18141c8ef: movzx ebx, al
    *(bytes<0>*)<sym> = t943;
    *(bytes<0>*)<sym> = t944;

    // 0x18141c8f2: and ebx, 1
    *(bytes<0>*)<sym> = t945;

    // 0x18141c8fc: movzx r13d, dl
    *(bytes<0>*)<sym> = t946;
    *(bytes<0>*)<sym> = t947;

    // 0x18141c93d: mov r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t815;

    // 0x18141c956: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001ff53f = t948;
    *(uint8_t*)0x7fff001ff53e = t949;
    *(uint8_t*)0x7fff001ff53d = t950;
    *(uint8_t*)0x7fff001ff53c = t951;
    *(uint8_t*)0x7fff001ff53b = t952;
    *(uint8_t*)0x7fff001ff53a = t953;
    *(uint8_t*)0x7fff001ff539 = t954;
    *(uint64_t*)0x7fff001ff538 = v12495;

    // 0x18141c95a: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001ff5b7 = t955;
    *(uint8_t*)0x7fff001ff5b6 = t956;
    *(uint8_t*)0x7fff001ff5b5 = t957;
    *(uint8_t*)0x7fff001ff5b4 = t958;
    *(uint8_t*)0x7fff001ff5b3 = t959;
    *(uint8_t*)0x7fff001ff5b2 = t960;
    *(uint8_t*)0x7fff001ff5b1 = t961;
    *(uint64_t*)0x7fff001ff5b0 = v12573;

    // 0x18141c965: movzx r8d, r8b
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t962;

    // 0x18141c969: and r8d, r10d
    *(bytes<0>*)<sym> = t963;

    // 0x18141c979: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001ff5f7 = 0x0;
    *(uint8_t*)0x7fff001ff5f6 = 0x0;
    *(uint8_t*)0x7fff001ff5f5 = 0x0;
    *(uint8_t*)0x7fff001ff5f4 = 0x0;
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint64_t*)0x7fff001ff5f0 = v12711;

    // 0x18141c9a4: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001ff637 = 0x0;
    *(uint8_t*)0x7fff001ff636 = 0x0;
    *(uint8_t*)0x7fff001ff635 = 0x0;
    *(uint8_t*)0x7fff001ff634 = 0x0;
    *(uint8_t*)0x7fff001ff633 = 0x0;
    *(uint8_t*)0x7fff001ff632 = 0x0;
    *(uint8_t*)0x7fff001ff631 = 0x0;
    *(uint64_t*)0x7fff001ff630 = v12746;

    // 0x18141c9d5: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001ff677 = 0x0;
    *(uint8_t*)0x7fff001ff676 = 0x0;
    *(uint8_t*)0x7fff001ff675 = 0x0;
    *(uint8_t*)0x7fff001ff674 = 0x0;
    *(uint8_t*)0x7fff001ff673 = 0x0;
    *(uint8_t*)0x7fff001ff672 = 0x0;
    *(uint8_t*)0x7fff001ff671 = 0x0;
    *(uint64_t*)0x7fff001ff670 = v12786;

    // 0x18141ca07: cmp qword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = v11480;

    // 0x18141ca10: and r9d, r8d
    *(bytes<0>*)<sym> = t964;

    // 0x18141ca39: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001ff6af = t965;
    *(uint8_t*)0x7fff001ff6ae = t966;
    *(uint8_t*)0x7fff001ff6ad = t967;
    *(uint8_t*)0x7fff001ff6ac = t968;
    *(uint8_t*)0x7fff001ff6ab = t969;
    *(uint8_t*)0x7fff001ff6aa = t970;
    *(uint8_t*)0x7fff001ff6a9 = t971;
    *(uint64_t*)0x7fff001ff6a8 = v12889;

    // 0x18141ca66: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001ff6b7 = t972;
    *(uint8_t*)0x7fff001ff6b6 = t973;
    *(uint8_t*)0x7fff001ff6b5 = t974;
    *(uint8_t*)0x7fff001ff6b4 = t975;
    *(uint8_t*)0x7fff001ff6b3 = t976;
    *(uint8_t*)0x7fff001ff6b2 = t977;
    *(uint8_t*)0x7fff001ff6b1 = t978;
    *(uint64_t*)0x7fff001ff6b0 = v12942;

    // 0x18141cb29: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff6d7 = t979;
    *(uint8_t*)0x7fff001ff6d6 = t980;
    *(uint8_t*)0x7fff001ff6d5 = t981;
    *(uint8_t*)0x7fff001ff6d4 = t982;
    *(uint8_t*)0x7fff001ff6d3 = t983;
    *(uint8_t*)0x7fff001ff6d2 = t984;
    *(uint8_t*)0x7fff001ff6d1 = t985;
    *(uint64_t*)0x7fff001ff6d0 = v13170;

    // 0x18141cb7b: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001ff6df = t986;
    *(uint8_t*)0x7fff001ff6de = t987;
    *(uint8_t*)0x7fff001ff6dd = t988;
    *(uint8_t*)0x7fff001ff6dc = t989;
    *(uint8_t*)0x7fff001ff6db = t990;
    *(uint8_t*)0x7fff001ff6da = t991;
    *(uint8_t*)0x7fff001ff6d9 = t992;
    *(uint64_t*)0x7fff001ff6d8 = v13243;

    // 0x18141cb8d: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001ff6e7 = 0x8f;
    *(uint8_t*)0x7fff001ff6e6 = 0x64;
    *(uint8_t*)0x7fff001ff6e5 = 0x6b;
    *(uint8_t*)0x7fff001ff6e4 = 0x8c;
    *(uint8_t*)0x7fff001ff6e3 = 0xac;
    *(uint8_t*)0x7fff001ff6e2 = 0x7a;
    *(uint8_t*)0x7fff001ff6e1 = 0x97;
    *(uint64_t*)0x7fff001ff6e0 = v13262;

    // 0x18141cba9: mov qword ptr [r12 + 0x1b0], rdi
    *(uint8_t*)0x7fff001ff6ef = t993;
    *(uint8_t*)0x7fff001ff6ee = t994;
    *(uint8_t*)0x7fff001ff6ed = t995;
    *(uint8_t*)0x7fff001ff6ec = t996;
    *(uint8_t*)0x7fff001ff6eb = t997;
    *(uint8_t*)0x7fff001ff6ea = t998;
    *(uint8_t*)0x7fff001ff6e9 = t999;
    *(uint64_t*)0x7fff001ff6e8 = v13285;

    // 0x1803ea22b: call 0x180390039
    *(uint8_t*)0x7fff001ff537 = 0x0;
    *(uint8_t*)0x7fff001ff536 = 0x0;
    *(uint8_t*)0x7fff001ff535 = 0x0;
    *(uint8_t*)0x7fff001ff534 = 0x1;
    *(uint8_t*)0x7fff001ff533 = 0x80;
    *(uint8_t*)0x7fff001ff532 = 0x3e;
    *(uint8_t*)0x7fff001ff531 = 0xa2;
    *(uint64_t*)0x7fff001ff530 = 0x1803ea230;
```
