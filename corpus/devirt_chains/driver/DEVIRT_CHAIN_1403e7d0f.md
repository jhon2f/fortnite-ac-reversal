# Devirtualized pseudocode — chain driver_1403e7d0f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e7d0f` |
| seed | `0xf561511195a1402` |
| insns_emulated | `3445` |
| expected_insns | `861` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x29e77de976a6f266` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 841 |
| raw mem_writes | 6109 |
| stmts after lifting | 2044 |
| constant-only writes before fold | 768 |
| constant-only writes after fold  | 768 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 286 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x10de4269b0f2feda
   rcx = 0x72514fd2b1a08dae
   rdx = 0x29e77de976a6dee8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x29e77de976a6f268
```

## CSE common sub-expressions

```
    t1 = (v3089 ^ v3087)
    t2 = (v3091 * v3087)
    t3 = (v3102 >> 0x3c)
    t4 = (v3111 >> 0x20)
    t5 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
    t6 = (v3120 ^ v3098)
    t7 = (v3136 ^ v3134)
    t8 = (v3138 * v3134)
    t9 = (v3149 >> 0x3c)
   t10 = (v3158 >> 0x20)
   t11 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t12 = (v3127 * v3087)
   t13 = (v3167 ^ v3145)
   t14 = (v3178 * v3134)
   t15 = (v3185 ^ v3174)
   t16 = (v3198 ^ v3196)
   t17 = (v3211 * v3196)
   t18 = (v3222 >> 0x3c)
   t19 = (v3231 >> 0x20)
   t20 = (v3233 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
   t21 = (v3247 ^ v3189)
   t22 = (v3240 ^ v3218)
   t23 = (v3256 * v3196)
   t24 = (v3263 ^ v3174)
   t25 = (v3274 ^ v3267)
   t26 = (v3276 | v3249)
   t27 = (v3292 ^ v3290)
   t28 = (v3294 * v3290)
   t29 = (v3305 >> 0x3c)
   t30 = (v3314 >> 0x20)
   t31 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t32 = (v3323 ^ v3301)
   t33 = (v3330 * v3290)
   t34 = (v3337 ^ v3174)
   t35 = (v3348 ^ v3341)
   t36 = (v3350 | v3283)
   t37 = concat(0x0, ((v3382 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3388)
   t39 = (v3422 ^ v3420)
   t40 = (v3426 * v3420)
   t41 = (v3437 >> 0x3c)
   t42 = (v3446 >> 0x20)
   t43 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t44 = (v3464 ^ v3462)
   t45 = (v3468 * v3462)
   t46 = (v3479 >> 0x3c)
   t47 = (v3488 >> 0x20)
   t48 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t49 = (v3455 ^ v3433)
   t50 = (v3504 * v3420)
   t51 = (v3497 ^ v3475)
   t52 = (v3515 * v3462)
   t53 = (v3522 ^ v3511)
   t54 = (v3533 ^ v3526)
   t55 = (v3557 ^ v3542)
   t56 = (v3559 * v3542)
   t57 = (v3570 >> 0x3c)
   t58 = (v3579 >> 0x20)
   t59 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
   t60 = (v3588 ^ v3566)
   t61 = (v3595 * v3542)
   t62 = (v3602 ^ v3511)
   t63 = (v3613 ^ v3606)
   t64 = (v3615 | v3535)
   t65 = concat(extract<63:8>(v3466), ((v3647 == 1) ? 0x1 : 0x0))
   t66 = (v3653 ^ v3651)
   t67 = (v3655 * v3651)
   t68 = (v3666 >> 0x3c)
   t69 = (v3675 >> 0x20)
   t70 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t71 = concat(extract<63:8>(v3466), (((v3647 == 1) ? 0x1 : 0x0) & 0x1))
   t72 = (v3684 ^ v3662)
   t73 = (v3698 * v3651)
   t74 = (v3705 ^ v3511)
   t75 = concat(0x0, ((v3724 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3731)
   t77 = zext<?>(v3734)
   t78 = (v3748 ^ v3746)
   t79 = (v3750 * v3746)
   t80 = (v3761 >> 0x3c)
   t81 = (v3770 >> 0x20)
   t82 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t83 = (v3788 ^ v3786)
   t84 = (v3790 * v3786)
   t85 = (v3801 >> 0x3c)
   t86 = (v3810 >> 0x20)
   t87 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t88 = (v3779 ^ v3757)
   t89 = (v3826 * v3746)
   t90 = (v3819 ^ v3797)
   t91 = (v3837 * v3786)
   t92 = (v3833 ^ v3844)
   t93 = (v3855 ^ v3848)
   t94 = (v3866 ^ v3864)
   t95 = (v3868 * v3864)
   t96 = (v3879 >> 0x3c)
   t97 = (v3888 >> 0x20)
   t98 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t99 = (v3897 ^ v3875)
  t100 = (v3904 * v3864)
  t101 = (v3911 ^ v3844)
  t102 = (v3922 ^ v3915)
  t103 = (v3933 ^ v3931)
  t104 = (v3935 * v3931)
  t105 = (v3946 >> 0x3c)
  t106 = (v3955 >> 0x20)
  t107 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
  t108 = (v3924 | v3857)
  t109 = (v3964 ^ v3942)
  t110 = (v3978 * v3931)
  t111 = (v3985 ^ v3844)
  t112 = (v3996 ^ v3989)
  t113 = (v3998 | v3971)
  t114 = concat(0x0, ((v4019 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4025)
  t116 = (v4057 | v4044)
  t117 = (v4094 | v3742)
  t118 = (v4112 | v4059)
  t119 = (v4119 | v4126)
  t120 = (v4135 * v4128)
  t121 = (v4143 ^ v4141)
  t122 = (v4145 * v4141)
  t123 = (v4156 >> 0x3c)
  t124 = (v4165 >> 0x20)
  t125 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
  t126 = (v4181 + v4137)
  t127 = (v4174 ^ v4152)
  t128 = (v4193 * v4141)
  t129 = (v4206 ^ v4204)
  t130 = (v4208 * v4204)
  t131 = (v4219 >> 0x3c)
  t132 = (v4228 >> 0x20)
  t133 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
  t134 = (v4237 ^ v4215)
  t135 = (v4244 * v4204)
  t136 = (v4251 ^ v4200)
  t137 = (v4262 + v4255)
  t138 = (v4274 ^ v4272)
  t139 = (v4276 * v4272)
  t140 = (v4287 >> 0x3c)
  t141 = (v4296 >> 0x20)
  t142 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
  t143 = (v4305 ^ v4283)
  t144 = (v4312 * v4272)
  t145 = (v4319 ^ v4200)
  t146 = (v4332 ^ v4330)
  t147 = (v4345 * v4330)
  t148 = (v4356 >> 0x3c)
  t149 = (v4365 >> 0x20)
  t150 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
  t151 = (v4381 ^ v4323)
  t152 = (v4374 ^ v4352)
  t153 = (v4390 * v4330)
  t154 = (v4397 ^ v4200)
  t155 = (v4408 ^ v4401)
  t156 = (v4191 * v2051)
  t157 = (v4410 | v4383)
  t158 = concat(0x0, ((v4446 == 1) ? 0x1 : 0x0))
  t159 = (v3744 ^ v4450)
  t160 = (v4452 * v4450)
  t161 = (v4463 >> 0x3c)
  t162 = (v4472 >> 0x20)
  t163 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
  t164 = (v4481 ^ v4459)
  t165 = (v4488 * v4450)
  t166 = (v4495 ^ v4200)
  t167 = concat(0x0, ((v4514 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v4520)
  t169 = (v4521 * v4264)
  t170 = (v4534 ^ v4532)
  t171 = (v4536 * v4532)
  t172 = (v4547 >> 0x3c)
  t173 = (v4556 >> 0x20)
  t174 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
  t175 = (v4565 ^ v4543)
  t176 = (v4572 * v4532)
  t177 = (v4579 ^ v3174)
  t178 = (v4601 - v4528)
  t179 = (v4528 + v4613)
  t180 = (v4629 - v4619)
  t181 = (v4639 + v4631)
  t182 = (v4651 ^ v4649)
  t183 = (v4653 * v4649)
  t184 = (v4664 >> 0x3c)
  t185 = (v4673 >> 0x20)
  t186 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
  t187 = (v4682 ^ v4660)
  t188 = (v4689 * v4649)
  t189 = (v4696 ^ v3511)
  t190 = (v4641 * v4126)
  t191 = (v4619 + v4709)
  t192 = (v4709 + v4613)
  t193 = (v4729 - v4713)
  t194 = (v4700 - v4627)
  t195 = (v4775 - v4721)
  t196 = (v4777 - v4739)
  t197 = (v4793 + v4785)
  t198 = (v4795 * v3742)
  t199 = (v4739 + v4803)
  t200 = (v4809 - v4713)
  t201 = (v4811 - v4807)
  t202 = (v4829 ^ v4827)
  t203 = (v4831 * v4827)
  t204 = (v4842 >> 0x3c)
  t205 = (v4851 >> 0x20)
  t206 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
  t207 = (v4860 ^ v4838)
  t208 = (v4867 * v4827)
  t209 = (v4874 ^ v3844)
  t210 = (v4878 - v4713)
  t211 = (v4885 - v4739)
  t212 = (v4893 - v4803)
  t213 = (v4901 - v4909)
  t214 = (v4921 + v4913)
  t215 = (v4762 + v4933)
  t216 = (v4721 + v4946)
  t217 = (v4959 + v4807)
  t218 = (v4967 + v4909)
  t219 = (v4923 * v4026)
  t220 = (v4975 + v4987)
  t221 = (v4989 + v4983)
  t222 = (v5020 * v5016)
  t223 = (v5026 | v4707)
  t224 = (v5028 * v5016)
  t225 = (v5063 * v5061)
  t226 = (v5065 + v5022)
  t227 = (v5046 * v5018)
  t228 = (v5092 * v5016)
  t229 = (v5094 + v5088)
  t230 = zext<?>(v5142)
  t231 = zext<?>(v5145)
  t232 = zext<?>(v5153)
  t233 = zext<?>(v5156)
  t234 = zext<?>(v5164)
  t235 = zext<?>(v5184)
  t236 = zext<?>(v5187)
  t237 = zext<?>(v5198)
  t238 = zext<?>(v5207)
  t239 = (v5217 >> 0x15)
  t240 = zext<?>(v5226)
  t241 = zext<?>(v5229)
  t242 = (v5237 >> 0x14)
  t243 = zext<?>(v5246)
  t244 = zext<?>(v5254)
  t245 = zext<?>(v5265)
  t246 = zext<?>(v5281)
  t247 = zext<?>(v5292)
  t248 = concat(0x0, (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v5335)
  t250 = zext<?>(v5346)
  t251 = zext<?>(v5355)
  t252 = zext<?>(v5368)
  t253 = (v5376 << 0x15)
  t254 = (v5378 | v5309)
  t255 = (v5392 >> 0x2a)
  t256 = zext<?>(v5401)
  t257 = zext<?>(v5404)
  t258 = (v5414 >> 0x29)
  t259 = zext<?>(v5434)
  t260 = zext<?>(v5453)
  t261 = zext<?>(v5469)
  t262 = zext<?>(v5472)
  t263 = zext<?>(v5494)
  t264 = concat(0x0, (((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v5529)
  t266 = zext<?>(v5532)
  t267 = concat(0x0, ((v5539 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v5543)
  t269 = zext<?>(v5546)
  t270 = zext<?>(v5554)
  t271 = zext<?>(v5562)
  t272 = zext<?>(v5595)
  t273 = (v5596 << 0x2a)
  t274 = (v5385 & v5607)
  t275 = (v5609 | v5600)
  t276 = zext<?>(v5625)
  t277 = (v5633 >> 0x3f)
  t278 = zext<?>(v5644)
  t279 = zext<?>(v5655)
  t280 = concat(extract<63:8>(v5405), (((~(v5665) & ~(v5669)) == 1) ? 0x1 : 0x0))
  t281 = concat(extract<63:8>(v5405), ((((~(v5665) & ~(v5669)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5635)))
  t282 = concat(0x0, (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0)))
  t283 = concat(0x0, ((((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0) | (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0))))
  t284 = zext<?>(v5698)
  t285 = zext<?>(v5707)
  t286 = concat(extract<63:8>(v5708), ((v5721 == 1) ? 0x1 : 0x0))
  t287 = concat(extract<63:8>(v5708), (((v5721 == 1) ? 0x1 : 0x0) & ((((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0) | (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0)))))
  t288 = concat(extract<63:8>(v5656), (((~(v5734) & ~(v5738)) == 1) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v5656), ((((~(v5734) & ~(v5738)) == 1) ? 0x1 : 0x0) | (((v5721 == 1) ? 0x1 : 0x0) & ((((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0) | (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0))))))
  t290 = concat(extract<63:8>(v5656), (((((~(v5734) & ~(v5738)) == 1) ? 0x1 : 0x0) | (((v5721 == 1) ? 0x1 : 0x0) & ((((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0) | (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5665) & ~(v5669)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5635))))
  t291 = zext<?>(v5757)
  t292 = (v5758 << 0x3f)
  t293 = ((extract<0:0>((v5616 >> 0x3f)) == 0) ? v5616 : (v5616 & (v5616 - 0x8000000000000000)))
  t294 = (v5768 | v5760)
  t295 = concat(extract<63:8>(v5760), 0xa6)
  t296 = (v5770 >> 0x26)
  t297 = (v5786 * v5788)
  t298 = (v5779 + v5794)
  t299 = (v5088 - v5804)
  t300 = (v5808 + v5790)
  t301 = (v5828 & v5824)
  t302 = (v5830 + v5830)
  t303 = (v5824 + v5826)
  t304 = (v5845 - v5837)
  t305 = (v5816 * v3742)
  t306 = (v5867 & v5871)
  t307 = (v5853 & v5871)
  t308 = zext<?>(v5889)
  t309 = (v5855 & v5871)
  t310 = concat(0x0, (((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v5921)
  t312 = zext<?>(v5937)
  t313 = zext<?>(v5946)
  t314 = zext<?>(v5955)
  t315 = (v5956 << 0x2a)
  t316 = (v5964 + v5897)
  t317 = (v5971 + v5794)
  t318 = (v5979 - v5863)
  t319 = (v5987 - v5804)
  t320 = (v5804 + v5069)
  t321 = (v6003 + v5863)
  t322 = (v5995 * v4059)
  t323 = (v6011 + v6019)
  t324 = zext<?>(v6033)
  t325 = zext<?>(v6042)
  t326 = zext<?>(v6051)
  t327 = zext<?>(v6062)
  t328 = concat(0x0, ((v6083 == 0) ? 0x1 : 0x0))
  t329 = zext<?>(v6087)
  t330 = concat(0x0, (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v6175)
  t332 = zext<?>(v6186)
  t333 = zext<?>(v6196)
  t334 = zext<?>(v6207)
  t335 = zext<?>(v6216)
  t336 = (v6217 << 0x15)
  t337 = (v6227 | v6103)
  t338 = zext<?>(v6243)
  t339 = zext<?>(v6251)
  t340 = zext<?>(v6259)
  t341 = concat(0x0, ((v6276 == 1) ? 0x1 : 0x0))
  t342 = concat(0x0, ((v6297 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v6301)
  t344 = zext<?>(v6304)
  t345 = zext<?>(v6312)
  t346 = zext<?>(v6320)
  t347 = zext<?>(v6329)
  t348 = concat(0x0, ((v6350 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v6354)
  t350 = zext<?>(v6357)
  t351 = concat(0x0, (((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0))
  t352 = (v6234 & v6382)
  t353 = zext<?>(v6391)
  t354 = zext<?>(v6401)
  t355 = zext<?>(v6410)
  t356 = (v6411 << 0x2a)
  t357 = (v6384 | v6421)
  t358 = concat(0x0, (((v6297 == 1) ? 0x1 : 0x0) & ((v6083 == 0) ? 0x1 : 0x0)))
  t359 = concat(0x0, (((v6276 == 1) ? 0x1 : 0x0) | (((v6297 == 1) ? 0x1 : 0x0) & ((v6083 == 0) ? 0x1 : 0x0))))
  t360 = zext<?>(v6451)
  t361 = zext<?>(v6461)
  t362 = concat(extract<63:8>(v6462), ((v6477 == 1) ? 0x1 : 0x0))
  t363 = concat(extract<63:8>(v6462), (((v6477 == 1) ? 0x1 : 0x0) & (((v6276 == 1) ? 0x1 : 0x0) | (((v6297 == 1) ? 0x1 : 0x0) & ((v6083 == 0) ? 0x1 : 0x0)))))
  t364 = zext<?>(v6490)
  t365 = zext<?>(v6499)
  t366 = concat(0x1fff, (((~(v6509) & ~(v6513)) == 1) ? 0x1 : 0x0))
  t367 = concat(0x0, (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))
  t368 = concat(0x0, ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))))
  t369 = zext<?>(v6533)
  t370 = zext<?>(v6542)
  t371 = zext<?>(v6551)
  t372 = zext<?>(v6560)
  t373 = concat(extract<63:8>(v6561), ((v6574 == 1) ? 0x1 : 0x0))
  t374 = concat(extract<63:8>(v6561), (((v6574 == 1) ? 0x1 : 0x0) & ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))))
  t375 = concat(extract<63:8>(v6561), ((((v6574 == 1) ? 0x1 : 0x0) & ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))) | (((~(v6509) & ~(v6513)) == 1) ? 0x1 : 0x0)))
  t376 = concat(extract<63:8>(v6561), (((((v6574 == 1) ? 0x1 : 0x0) & ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))) | (((~(v6509) & ~(v6513)) == 1) ? 0x1 : 0x0)) ^ (((v6477 == 1) ? 0x1 : 0x0) & (((v6276 == 1) ? 0x1 : 0x0) | (((v6297 == 1) ? 0x1 : 0x0) & ((v6083 == 0) ? 0x1 : 0x0))))))
  t377 = zext<?>(v6624)
  t378 = (v6625 << 0x3f)
  t379 = ((extract<0:0>((v6428 >> 0x3f)) == 0) ? v6428 : (v6428 & (v6428 - 0x8000000000000000)))
  t380 = (v6635 | v6627)
  t381 = -(v6682)
  t382 = (v6684 * v6692)
  t383 = (v6702 - v6700)
  t384 = (v6704 * v6675)
  t385 = (v6716 - v6700)
  t386 = (v6718 - v6712)
  t387 = (v6726 * v6692)
  t388 = (v6692 | v6675)
  t389 = (v6745 - v6637)
  t390 = (v6747 * v6738)
  t391 = (v6755 + v6637)
  t392 = (v6698 + v6682)
  t393 = (v6734 + v6712)
  t394 = (v6810 + v6700)
  t395 = (v6839 - v4627)
  t396 = (v6855 + v6847)
  t397 = (v6857 * v6865)
  t398 = (v6871 - v6867)
  t399 = (v6881 + v6873)
  t400 = (v6867 + v4946)
  t401 = (v6899 + v6891)
  t402 = (v6883 * v6673)
  t403 = (v6901 + v6909)
  t404 = (v6932 + v4583)
  t405 = (v6934 * v3389)
  t406 = (v6960 + v6942)
  t407 = (v6987 * v6865)
  t408 = (v6995 * v6865)
  t409 = (v7007 + v7003)
  t410 = (v7003 - v7017)
  t411 = (v7029 + v7021)
  t412 = (v7031 + 0x2f55c)
  t413 = (v7039 * v6673)
  t414 = (v7021 - v7047)
  t415 = (v7059 + v7051)
  t416 = (v7051 - v7069)
  t417 = (v7083 + v7081)
  t418 = (v7085 * v4026)
  t419 = (v6989 + v6946)
  t420 = (v7097 + v7017)
  t421 = (v7105 + v7047)
  t422 = (v7113 + v7069)
  t423 = (v7121 + v7093)
  t424 = (v7137 + v7129)
  t425 = (v7139 + v6576)
  t426 = (v7297 * v7295)
  t427 = (v7303 >> 0x20)
  t428 = (v7312 >> 0x3c)
  t429 = (v7305 >> (zext<64>(extract<7:0>(v7314)) & 0x3f))
  t430 = (v7321 ^ v7299)
  t431 = (v7328 * v7295)
  t432 = (v7335 ^ v7293)
  t433 = concat(extract<63:8>(v7233), vip_ctx_208)
  t434 = (v7350 * v7339)
  t435 = (v7356 ^ v7293)
  t436 = (v7358 ^ v7352)
  t437 = (v7372 * v7339)
  t438 = (v7378 - v7374)
  t439 = extract<63:56>(v2048)
  t440 = extract<55:48>(v2048)
  t441 = extract<47:40>(v2048)
  t442 = extract<39:32>(v2048)
  t443 = extract<31:24>(v2048)
  t444 = extract<23:16>(v2048)
  t445 = extract<15:8>(v2048)
  t446 = extract<63:56>(v2050)
  t447 = extract<55:48>(v2050)
  t448 = extract<47:40>(v2050)
  t449 = extract<39:32>(v2050)
  t450 = extract<31:24>(v2050)
  t451 = extract<23:16>(v2050)
  t452 = extract<15:8>(v2050)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2056)
  t468 = extract<55:48>(v2056)
  t469 = extract<47:40>(v2056)
  t470 = extract<39:32>(v2056)
  t471 = extract<31:24>(v2056)
  t472 = extract<23:16>(v2056)
  t473 = extract<15:8>(v2056)
  t474 = extract<63:56>(v2051)
  t475 = extract<55:48>(v2051)
  t476 = extract<47:40>(v2051)
  t477 = extract<39:32>(v2051)
  t478 = extract<31:24>(v2051)
  t479 = extract<23:16>(v2051)
  t480 = extract<15:8>(v2051)
  t481 = extract<63:56>(v2053)
  t482 = extract<55:48>(v2053)
  t483 = extract<47:40>(v2053)
  t484 = extract<39:32>(v2053)
  t485 = extract<31:24>(v2053)
  t486 = extract<23:16>(v2053)
  t487 = extract<15:8>(v2053)
  t488 = extract<63:56>(v2055)
  t489 = extract<55:48>(v2055)
  t490 = extract<47:40>(v2055)
  t491 = extract<39:32>(v2055)
  t492 = extract<31:24>(v2055)
  t493 = extract<23:16>(v2055)
  t494 = extract<15:8>(v2055)
  t495 = extract<63:56>(v2057)
  t496 = extract<55:48>(v2057)
  t497 = extract<47:40>(v2057)
  t498 = extract<39:32>(v2057)
  t499 = extract<31:24>(v2057)
  t500 = extract<23:16>(v2057)
  t501 = extract<15:8>(v2057)
  t502 = extract<63:56>(v2403)
  t503 = extract<55:48>(v2403)
  t504 = extract<47:40>(v2403)
  t505 = extract<39:32>(v2403)
  t506 = extract<31:24>(v2403)
  t507 = extract<23:16>(v2403)
  t508 = extract<15:8>(v2403)
  t509 = extract<63:56>(v2059)
  t510 = extract<55:48>(v2059)
  t511 = extract<47:40>(v2059)
  t512 = extract<39:32>(v2059)
  t513 = extract<31:24>(v2059)
  t514 = extract<23:16>(v2059)
  t515 = extract<15:8>(v2059)
  t516 = extract<63:56>(v2049)
  t517 = extract<55:48>(v2049)
  t518 = extract<47:40>(v2049)
  t519 = extract<39:32>(v2049)
  t520 = extract<31:24>(v2049)
  t521 = extract<23:16>(v2049)
  t522 = extract<15:8>(v2049)
  t523 = extract<63:56>(v2792)
  t524 = extract<55:48>(v2792)
  t525 = extract<47:40>(v2792)
  t526 = extract<39:32>(v2792)
  t527 = extract<31:24>(v2792)
  t528 = extract<23:16>(v2792)
  t529 = extract<15:8>(v2792)
  t530 = (extract<31:0>(v3386) & 0x1)
  t531 = extract<63:56>(v3389)
  t532 = extract<55:48>(v3389)
  t533 = extract<47:40>(v3389)
  t534 = extract<39:32>(v3389)
  t535 = extract<31:24>(v3388)
  t536 = extract<23:16>(v3388)
  t537 = extract<15:8>(v3388)
  t538 = extract<63:56>(v3466)
  t539 = extract<55:48>(v3466)
  t540 = extract<47:40>(v3466)
  t541 = extract<39:32>(v3466)
  t542 = extract<31:24>(v3466)
  t543 = extract<23:16>(v3466)
  t544 = extract<15:8>(v3466)
  t545 = (v3709 - v3716)
  t546 = (((v3647 == 1) ? 0x1 : 0x0) & 0x1)
  t547 = zext<?>(v3730)
  t548 = (extract<31:0>(v3728) & v3731)
  t549 = (extract<31:0>(v4023) & 0x1)
  t550 = extract<63:56>(v4026)
  t551 = extract<55:48>(v4026)
  t552 = extract<47:40>(v4026)
  t553 = extract<39:32>(v4026)
  t554 = extract<31:24>(v4025)
  t555 = extract<23:16>(v4025)
  t556 = extract<15:8>(v4025)
  t557 = extract<63:56>(v4059)
  t558 = extract<55:48>(v4059)
  t559 = extract<47:40>(v4059)
  t560 = extract<39:32>(v4059)
  t561 = extract<31:24>(v4059)
  t562 = extract<23:16>(v4059)
  t563 = extract<15:8>(v4059)
  t564 = extract<63:56>(v3742)
  t565 = extract<55:48>(v3742)
  t566 = extract<47:40>(v3742)
  t567 = extract<39:32>(v3742)
  t568 = extract<31:24>(v3734)
  t569 = extract<23:16>(v3734)
  t570 = extract<15:8>(v3734)
  t571 = extract<63:56>(v3744)
  t572 = extract<55:48>(v3744)
  t573 = extract<47:40>(v3744)
  t574 = extract<39:32>(v3744)
  t575 = extract<31:24>(v3744)
  t576 = extract<23:16>(v3744)
  t577 = extract<15:8>(v3744)
  t578 = extract<63:56>(v4419)
  t579 = extract<55:48>(v4419)
  t580 = extract<47:40>(v4419)
  t581 = extract<39:32>(v4419)
  t582 = extract<31:24>(v4419)
  t583 = extract<23:16>(v4419)
  t584 = extract<15:8>(v4419)
  t585 = (v4499 - v4506)
  t586 = (extract<31:0>(v4518) & extract<31:0>(v4448))
  t587 = extract<63:56>(v4583)
  t588 = extract<55:48>(v4583)
  t589 = extract<47:40>(v4583)
  t590 = extract<39:32>(v4583)
  t591 = extract<31:24>(v4583)
  t592 = extract<23:16>(v4583)
  t593 = extract<15:8>(v4583)
  t594 = extract<63:56>(v4743)
  t595 = extract<55:48>(v4743)
  t596 = extract<47:40>(v4743)
  t597 = extract<39:32>(v4743)
  t598 = extract<31:24>(v4743)
  t599 = extract<23:16>(v4743)
  t600 = extract<15:8>(v4743)
  t601 = extract<63:56>(v4627)
  t602 = extract<55:48>(v4627)
  t603 = extract<47:40>(v4627)
  t604 = extract<39:32>(v4627)
  t605 = extract<31:24>(v4627)
  t606 = extract<23:16>(v4627)
  t607 = extract<15:8>(v4627)
  t608 = extract<63:56>(v4946)
  t609 = extract<55:48>(v4946)
  t610 = extract<47:40>(v4946)
  t611 = extract<39:32>(v4946)
  t612 = extract<31:24>(v4946)
  t613 = extract<23:16>(v4946)
  t614 = extract<15:8>(v4946)
  t615 = extract<63:56>(v4997)
  t616 = extract<55:48>(v4997)
  t617 = extract<47:40>(v4997)
  t618 = extract<39:32>(v4997)
  t619 = extract<31:24>(v4997)
  t620 = extract<23:16>(v4997)
  t621 = extract<15:8>(v4997)
  t622 = extract<63:56>(v5028)
  t623 = extract<55:48>(v5028)
  t624 = extract<47:40>(v5028)
  t625 = extract<39:32>(v5028)
  t626 = extract<31:24>(v5028)
  t627 = extract<23:16>(v5028)
  t628 = extract<15:8>(v5028)
  t629 = extract<63:56>(v5016)
  t630 = extract<55:48>(v5016)
  t631 = extract<47:40>(v5016)
  t632 = extract<39:32>(v5016)
  t633 = extract<31:24>(v5016)
  t634 = extract<23:16>(v5016)
  t635 = extract<15:8>(v5016)
  t636 = extract<63:56>(v5069)
  t637 = extract<55:48>(v5069)
  t638 = extract<47:40>(v5069)
  t639 = extract<39:32>(v5069)
  t640 = extract<31:24>(v5069)
  t641 = extract<23:16>(v5069)
  t642 = extract<15:8>(v5069)
  t643 = extract<63:56>(v5098)
  t644 = extract<55:48>(v5098)
  t645 = extract<47:40>(v5098)
  t646 = extract<39:32>(v5098)
  t647 = extract<31:24>(v5098)
  t648 = extract<23:16>(v5098)
  t649 = extract<15:8>(v5098)
  t650 = extract<31:0>(v5140)
  t651 = (v5142 & 0x1fffff)
  t652 = (v5153 & 0x2b610)
  t653 = (v5156 + v5156)
  t654 = extract<63:56>(v5165)
  t655 = extract<55:48>(v5165)
  t656 = extract<47:40>(v5165)
  t657 = extract<39:32>(v5165)
  t658 = extract<31:24>(v5164)
  t659 = extract<23:16>(v5164)
  t660 = extract<15:8>(v5164)
  t661 = (v5184 - v5164)
  t662 = (v5187 + 0x12b610)
  t663 = (v5198 & 0x1fffff)
  t664 = extract<31:0>(v5219)
  t665 = (v5226 & 0x1fffff)
  t666 = (extract<31:0>(v5239) & 0x2da5)
  t667 = (0x12b610 + extract<31:0>(v5140))
  t668 = (v5254 & 0x1fffff)
  t669 = (v5265 - v5145)
  t670 = (extract<31:0>(v5219) + zext<?>(v5275))
  t671 = (v5281 - v5246)
  t672 = (v5207 - v5265)
  t673 = extract<63:56>(v5215)
  t674 = extract<55:48>(v5215)
  t675 = extract<47:40>(v5215)
  t676 = extract<39:32>(v5215)
  t677 = extract<31:24>(v5207)
  t678 = extract<23:16>(v5207)
  t679 = extract<15:8>(v5207)
  t680 = (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0)
  t681 = extract<31:0>(v5324)
  t682 = (v5292 - extract<31:0>(v5324))
  t683 = (v5335 + 0x16d2)
  t684 = (v5281 + 0x16d2)
  t685 = (v5346 & 0x1fffff)
  t686 = extract<31:0>(v5394)
  t687 = (v5401 & 0x1fffff)
  t688 = extract<63:56>(v5416)
  t689 = extract<55:48>(v5416)
  t690 = extract<47:40>(v5416)
  t691 = extract<39:32>(v5416)
  t692 = extract<31:24>(v5416)
  t693 = extract<23:16>(v5416)
  t694 = extract<15:8>(v5416)
  t695 = (extract<31:0>(v5416) & 0x1e37ea)
  t696 = extract<63:56>(v5435)
  t697 = extract<55:48>(v5435)
  t698 = extract<47:40>(v5435)
  t699 = extract<39:32>(v5435)
  t700 = extract<31:24>(v5434)
  t701 = extract<23:16>(v5434)
  t702 = extract<15:8>(v5434)
  t703 = (v5355 & 0x1fffff)
  t704 = (v5453 - v5229)
  t705 = (v5469 + zext<?>(v5463))
  t706 = extract<63:56>(v5473)
  t707 = extract<55:48>(v5473)
  t708 = extract<47:40>(v5473)
  t709 = extract<39:32>(v5473)
  t710 = extract<31:24>(v5472)
  t711 = extract<23:16>(v5472)
  t712 = extract<15:8>(v5472)
  t713 = (v5472 - v5434)
  t714 = (v5368 - v5453)
  t715 = (v5246 + v5529)
  t716 = extract<31:0>(v5541)
  t717 = (v5543 & v5529)
  t718 = (v5546 | extract<31:0>(v5520))
  t719 = (v5494 - v5554)
  t720 = extract<63:56>(v5563)
  t721 = extract<55:48>(v5563)
  t722 = extract<47:40>(v5563)
  t723 = extract<39:32>(v5563)
  t724 = extract<31:24>(v5562)
  t725 = extract<23:16>(v5562)
  t726 = extract<15:8>(v5562)
  t727 = extract<63:56>(v5555)
  t728 = extract<55:48>(v5555)
  t729 = extract<47:40>(v5555)
  t730 = extract<39:32>(v5555)
  t731 = extract<31:24>(v5554)
  t732 = extract<23:16>(v5554)
  t733 = extract<15:8>(v5554)
  t734 = extract<31:0>((v5563 + v5593))
  t735 = (v5595 & 0x1fffff)
  t736 = (0xf1bf5 + v5472)
  t737 = (v5644 & 0x1fffff)
  t738 = (v5404 - v5655)
  t739 = (v5434 + v5554)
  t740 = -(v5698)
  t741 = (v5707 & 0x1fffff)
  t742 = (v5625 - v5655)
  t743 = (((((~(v5734) & ~(v5738)) == 1) ? 0x1 : 0x0) | (((v5721 == 1) ? 0x1 : 0x0) & ((((~(v5514) & ~(v5518)) == 1) ? 0x1 : 0x0) | (((v5539 == 1) ? 0x1 : 0x0) & (((~(v5303) & ~(v5307)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5665) & ~(v5669)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5635)))
  t744 = zext<?>(v5756)
  t745 = (extract<31:0>(v5887) & 0x4e8f2)
  t746 = (v5897 - v5880)
  t747 = (extract<31:0>(v5919) | v5889)
  t748 = (v5880 - v5873)
  t749 = (extract<31:0>(v5394) + zext<?>(v5931))
  t750 = (v5937 - v5921)
  t751 = (v5946 + 0x27479)
  t752 = -(v5164)
  t753 = (v6033 + extract<31:0>(v5869))
  t754 = (v6042 + 0x12b60f)
  t755 = (v6051 & 0x1fffff)
  t756 = (v6062 - 0x1fffff)
  t757 = (v5292 + extract<31:0>(v6085))
  t758 = (v5207 - v6062)
  t759 = extract<63:56>(v6132)
  t760 = extract<55:48>(v6132)
  t761 = extract<47:40>(v6132)
  t762 = extract<39:32>(v6132)
  t763 = extract<31:24>(v6132)
  t764 = extract<23:16>(v6132)
  t765 = extract<15:8>(v6132)
  t766 = extract<63:56>(v6145)
  t767 = extract<55:48>(v6145)
  t768 = extract<47:40>(v6145)
  t769 = extract<39:32>(v6145)
  t770 = extract<31:24>(v6145)
  t771 = extract<23:16>(v6145)
  t772 = extract<15:8>(v6145)
  t773 = (v6087 - v5529)
  t774 = (v5346 | 0x1fff)
  t775 = (v6175 + 0x36d1)
  t776 = (v6196 - extract<31:0>(v6113))
  t777 = (v6207 - v6186)
  t778 = (v6175 & 0x1fffff)
  t779 = (v6196 & 0x1fffff)
  t780 = (v6216 & 0x1fffff)
  t781 = (v6251 - 0x1fff)
  t782 = (v6243 - 0x1fe92e)
  t783 = extract<31:0>(v6299)
  t784 = (v6301 & extract<31:0>(v6085))
  t785 = (v6304 | extract<31:0>(v6282))
  t786 = (v6186 + extract<31:0>(v6113))
  t787 = -(v6320)
  t788 = (v6329 & 0x1fffff)
  t789 = extract<31:0>(v6352)
  t790 = (v6354 & extract<31:0>(v6113))
  t791 = (v6259 - v6251)
  t792 = (v6357 | extract<31:0>(v6380))
  t793 = (v5562 + v6312)
  t794 = (v6312 - v6391)
  t795 = (v6410 & 0x1fffff)
  t796 = (v6401 & 0x1fffff)
  t797 = (v6461 - 0x10e40b)
  t798 = (v6401 + 0xf1bf5)
  t799 = (v6490 & 0x1fffff)
  t800 = (v6451 - v6499)
  t801 = (v5434 - v5472)
  t802 = (v6533 + v5554)
  t803 = (v6542 - v6391)
  t804 = (v6551 & 0x1fffff)
  t805 = (v6560 - 0xf1bf5)
  t806 = extract<63:56>(v6576)
  t807 = extract<55:48>(v6576)
  t808 = extract<47:40>(v6576)
  t809 = extract<39:32>(v6576)
  t810 = extract<31:24>(v6576)
  t811 = extract<23:16>(v6576)
  t812 = extract<15:8>(v6576)
  t813 = extract<63:56>(v6023)
  t814 = extract<55:48>(v6023)
  t815 = extract<47:40>(v6023)
  t816 = extract<39:32>(v6023)
  t817 = extract<31:24>(v6023)
  t818 = extract<23:16>(v6023)
  t819 = extract<15:8>(v6023)
  t820 = (((((v6574 == 1) ? 0x1 : 0x0) & ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))) | (((~(v6509) & ~(v6513)) == 1) ? 0x1 : 0x0)) ^ (((v6477 == 1) ? 0x1 : 0x0) & (((v6276 == 1) ? 0x1 : 0x0) | (((v6297 == 1) ? 0x1 : 0x0) & ((v6083 == 0) ? 0x1 : 0x0)))))
  t821 = zext<?>(v6623)
  t822 = extract<63:56>(v6759)
  t823 = extract<55:48>(v6759)
  t824 = extract<47:40>(v6759)
  t825 = extract<39:32>(v6759)
  t826 = extract<31:24>(v6759)
  t827 = extract<23:16>(v6759)
  t828 = extract<15:8>(v6759)
  t829 = extract<63:56>(v6778)
  t830 = extract<55:48>(v6778)
  t831 = extract<47:40>(v6778)
  t832 = extract<39:32>(v6778)
  t833 = extract<31:24>(v6778)
  t834 = extract<23:16>(v6778)
  t835 = extract<15:8>(v6778)
  t836 = extract<63:56>(v6791)
  t837 = extract<55:48>(v6791)
  t838 = extract<47:40>(v6791)
  t839 = extract<39:32>(v6791)
  t840 = extract<31:24>(v6791)
  t841 = extract<23:16>(v6791)
  t842 = extract<15:8>(v6791)
  t843 = extract<63:56>(v6818)
  t844 = extract<55:48>(v6818)
  t845 = extract<47:40>(v6818)
  t846 = extract<39:32>(v6818)
  t847 = extract<31:24>(v6818)
  t848 = extract<23:16>(v6818)
  t849 = extract<15:8>(v6818)
  t850 = extract<63:56>(v6913)
  t851 = extract<55:48>(v6913)
  t852 = extract<47:40>(v6913)
  t853 = extract<39:32>(v6913)
  t854 = extract<31:24>(v6913)
  t855 = extract<23:16>(v6913)
  t856 = extract<15:8>(v6913)
  t857 = extract<63:56>(v6968)
  t858 = extract<55:48>(v6968)
  t859 = extract<47:40>(v6968)
  t860 = extract<39:32>(v6968)
  t861 = extract<31:24>(v6968)
  t862 = extract<23:16>(v6968)
  t863 = extract<15:8>(v6968)
  t864 = extract<63:56>(v7203)
  t865 = extract<55:48>(v7203)
  t866 = extract<47:40>(v7203)
  t867 = extract<39:32>(v7203)
  t868 = extract<31:24>(v7203)
  t869 = extract<23:16>(v7203)
  t870 = extract<15:8>(v7203)
  t871 = extract<63:56>(v7233)
  t872 = extract<55:48>(v7233)
  t873 = extract<47:40>(v7233)
  t874 = extract<39:32>(v7233)
  t875 = extract<31:24>(v7233)
  t876 = extract<23:16>(v7233)
  t877 = extract<15:8>(v7233)
  t878 = extract<7:0>(v7374)
  t879 = (0x2 * extract<7:0>(v7374))
  t880 = (0x3 * extract<7:0>(v7374))
  t881 = (0x4 * extract<7:0>(v7374))
  t882 = (0x5 * extract<7:0>(v7374))
  t883 = (0x6 * extract<7:0>(v7374))
  t884 = (0x7 * extract<7:0>(v7374))
  t885 = (0x8 * extract<7:0>(v7374))
  t886 = (0x9 * extract<7:0>(v7374))
  t887 = (0xa * extract<7:0>(v7374))
  t888 = (0xb * extract<7:0>(v7374))
  t889 = (0xc * extract<7:0>(v7374))
  t890 = (0xd * extract<7:0>(v7374))
  t891 = (0xe * extract<7:0>(v7374))
  t892 = (0xf * extract<7:0>(v7374))
  t893 = (0x10 * extract<7:0>(v7374))
  t894 = (0x11 * extract<7:0>(v7374))
  t895 = (0x12 * extract<7:0>(v7374))
  t896 = (0x13 * extract<7:0>(v7374))
  t897 = (0x14 * extract<7:0>(v7374))
  t898 = (0x15 * extract<7:0>(v7374))
  t899 = (0x16 * extract<7:0>(v7374))
  t900 = (0x17 * extract<7:0>(v7374))
  t901 = (0x18 * extract<7:0>(v7374))
  t902 = (0x19 * extract<7:0>(v7374))
  t903 = (0x1a * extract<7:0>(v7374))
  t904 = (0x1b * extract<7:0>(v7374))
  t905 = (0x1c * extract<7:0>(v7374))
  t906 = (0x1d * extract<7:0>(v7374))
  t907 = (0x1e * extract<7:0>(v7374))
  t908 = (0x1f * extract<7:0>(v7374))
  t909 = (0x20 * extract<7:0>(v7374))
  t910 = (0x21 * extract<7:0>(v7374))
  t911 = (0x22 * extract<7:0>(v7374))
  t912 = (0x23 * extract<7:0>(v7374))
  t913 = (0x24 * extract<7:0>(v7374))
  t914 = (0x25 * extract<7:0>(v7374))
  t915 = (0x26 * extract<7:0>(v7374))
  t916 = (0x27 * extract<7:0>(v7374))
  t917 = (0x28 * extract<7:0>(v7374))
  t918 = (0x29 * extract<7:0>(v7374))
  t919 = (0x2a * extract<7:0>(v7374))
  t920 = (0x2b * extract<7:0>(v7374))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141092221: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14170964f: mov rbp, rsp
    rbp = v2770;

    // 0x141709659: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x14170965e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141709666: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14170969a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1417096a2: mov r15, r12
    r15 = v2673;

    // 0x1417096d3: imul rdi, rsi
    rdi = v2891;

    // 0x141709713: imul rax, rdx
    rax = v2968;

    // 0x141709748: imul rdi, rdx
    rdi = v3019;

    // 0x141709783: mov r9, rbx
    r9 = v2792;

    // 0x141709786: xor r9, r8
    r9 = t1;

    // 0x141709789: imul r9, r8
    r9 = t2;

    // 0x14170978d: mov rcx, r9
    rcx = v3098;

    // 0x141709790: shr rcx, 0x3c
    rcx = t3;

    // 0x141709794: mov r12, r9
    r12 = v3098;

    // 0x141709797: shr r12, 0x20
    r12 = t4;

    // 0x14170979b: shr r12, cl
    r12 = t5;

    // 0x14170979e: xor r12, r9
    r12 = t6;

    // 0x1417097ab: mov r11, rbx
    r11 = v2792;

    // 0x1417097ae: xor r11, r10
    r11 = t7;

    // 0x1417097b1: imul r11, r10
    r11 = t8;

    // 0x1417097b5: mov rcx, r11
    rcx = v3145;

    // 0x1417097b8: shr rcx, 0x3c
    rcx = t9;

    // 0x1417097bc: mov r9, r11
    r9 = v3145;

    // 0x1417097bf: shr r9, 0x20
    r9 = t10;

    // 0x1417097c3: shr r9, cl
    r9 = t11;

    // 0x1417097c6: imul r12, r8
    r12 = t12;

    // 0x1417097ca: xor r9, r11
    r9 = t13;

    // 0x1417097cd: imul r9, r10
    r9 = t14;

    // 0x1417097d1: xor r9, r12
    r9 = t15;

    // 0x1417097de: mov r10, rbx
    r10 = v2792;

    // 0x1417097e8: xor r10, r8
    r10 = t16;

    // 0x1417097eb: imul r10, r8
    r10 = t17;

    // 0x1417097ef: mov rcx, r10
    rcx = v3218;

    // 0x1417097f2: shr rcx, 0x3c
    rcx = t18;

    // 0x1417097f6: mov r11, r10
    r11 = v3218;

    // 0x1417097f9: shr r11, 0x20
    r11 = t19;

    // 0x1417097fd: shr r11, cl
    r11 = t20;

    // 0x14170980a: xor rcx, r9
    rcx = t21;

    // 0x14170980d: xor r11, r10
    r11 = t22;

    // 0x141709810: imul r11, r8
    r11 = t23;

    // 0x141709814: xor r11, r12
    r11 = t24;

    // 0x141709821: xor r8, r11
    r8 = t25;

    // 0x141709824: or r8, rcx
    r8 = t26;

    // 0x141709831: mov r10, rbx
    r10 = v2792;

    // 0x141709834: xor r10, r9
    r10 = t27;

    // 0x141709837: imul r10, r9
    r10 = t28;

    // 0x14170983b: mov rcx, r10
    rcx = v3301;

    // 0x14170983e: shr rcx, 0x3c
    rcx = t29;

    // 0x141709842: mov r11, r10
    r11 = v3301;

    // 0x141709845: shr r11, 0x20
    r11 = t30;

    // 0x141709849: shr r11, cl
    r11 = t31;

    // 0x14170984c: xor r11, r10
    r11 = t32;

    // 0x14170984f: imul r11, r9
    r11 = t33;

    // 0x141709853: xor r11, r12
    r11 = t34;

    // 0x141709860: xor rcx, r11
    rcx = t35;

    // 0x14170986c: or rcx, r8
    rcx = t36;

    // 0x141709874: sete al
    rax = t37;

    // 0x141709877: and eax, edi
    rax = t38;

    // 0x141709881: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141709892: mov r8, rcx
    r8 = v3418;

    // 0x141709895: mov r11, rcx
    r11 = v3418;

    // 0x141709898: xor r8, rdi
    r8 = t39;

    // 0x14170989b: imul r8, rdi
    r8 = t40;

    // 0x14170989f: mov rcx, r8
    rcx = v3433;

    // 0x1417098a2: shr rcx, 0x3c
    rcx = t41;

    // 0x1417098a6: mov r13, r8
    r13 = v3433;

    // 0x1417098a9: shr r13, 0x20
    r13 = t42;

    // 0x1417098ad: shr r13, cl
    r13 = t43;

    // 0x1417098ba: mov r10, r11
    r10 = v3424;

    // 0x1417098bd: mov rbx, r11
    rbx = v3424;

    // 0x1417098c0: xor r10, r9
    r10 = t44;

    // 0x1417098c3: imul r10, r9
    r10 = t45;

    // 0x1417098c7: mov rcx, r10
    rcx = v3475;

    // 0x1417098ca: shr rcx, 0x3c
    rcx = t46;

    // 0x1417098ce: mov r11, r10
    r11 = v3475;

    // 0x1417098d1: shr r11, 0x20
    r11 = t47;

    // 0x1417098d5: shr r11, cl
    r11 = t48;

    // 0x1417098d8: xor r13, r8
    r13 = t49;

    // 0x1417098db: imul r13, rdi
    r13 = t50;

    // 0x1417098df: xor r11, r10
    r11 = t51;

    // 0x1417098e2: imul r11, r9
    r11 = t52;

    // 0x1417098e6: xor r11, r13
    r11 = t53;

    // 0x1417098f3: xor r8, r11
    r8 = t54;

    // 0x141709900: mov r11, rbx
    r11 = v3466;

    // 0x141709907: mov r9, rbx
    r9 = v3466;

    // 0x14170990a: xor r9, rdi
    r9 = t55;

    // 0x14170990d: imul r9, rdi
    r9 = t56;

    // 0x141709911: mov rcx, r9
    rcx = v3566;

    // 0x141709914: shr rcx, 0x3c
    rcx = t57;

    // 0x141709918: mov r10, r9
    r10 = v3566;

    // 0x14170991b: shr r10, 0x20
    r10 = t58;

    // 0x14170991f: shr r10, cl
    r10 = t59;

    // 0x141709922: xor r10, r9
    r10 = t60;

    // 0x141709925: imul r10, rdi
    r10 = t61;

    // 0x141709929: xor r10, r13
    r10 = t62;

    // 0x141709936: xor rcx, r10
    rcx = t63;

    // 0x141709943: or rcx, r8
    rcx = t64;

    // 0x141709946: sete bl
    rbx = t65;

    // 0x141709953: mov r9, r11
    r9 = v3544;

    // 0x141709956: xor r9, r8
    r9 = t66;

    // 0x141709959: imul r9, r8
    r9 = t67;

    // 0x14170995d: mov rcx, r9
    rcx = v3662;

    // 0x141709960: shr rcx, 0x3c
    rcx = t68;

    // 0x141709964: mov r10, r9
    r10 = v3662;

    // 0x141709967: shr r10, 0x20
    r10 = t69;

    // 0x14170996b: shr r10, cl
    r10 = t70;

    // 0x14170996e: and bl, sil
    rbx = t71;

    // 0x141709971: xor r10, r9
    r10 = t72;

    // 0x141709974: imul r10, r8
    r10 = t73;

    // 0x141709978: xor r10, r13
    r10 = t74;

    // 0x14170998d: sete sil
    rsi = t75;

    // 0x141709991: movzx ecx, bl
    rcx = t76;

    // 0x141709994: and esi, ecx
    rsi = t77;

    // 0x141709996: mov rbx, rsi
    rbx = v3735;

    // 0x141709999: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x1417099a7: mov r9, rax
    r9 = v3744;

    // 0x1417099aa: xor r9, rsi
    r9 = t78;

    // 0x1417099ad: imul r9, rsi
    r9 = t79;

    // 0x1417099b1: mov rcx, r9
    rcx = v3757;

    // 0x1417099b4: shr rcx, 0x3c
    rcx = t80;

    // 0x1417099b8: mov r8, r9
    r8 = v3757;

    // 0x1417099bb: shr r8, 0x20
    r8 = t81;

    // 0x1417099bf: shr r8, cl
    r8 = t82;

    // 0x1417099cc: mov r11, rax
    r11 = v3744;

    // 0x1417099cf: xor r11, r10
    r11 = t83;

    // 0x1417099d2: imul r11, r10
    r11 = t84;

    // 0x1417099d6: mov rcx, r11
    rcx = v3797;

    // 0x1417099d9: shr rcx, 0x3c
    rcx = t85;

    // 0x1417099dd: mov r15, r11
    r15 = v3797;

    // 0x1417099e0: shr r15, 0x20
    r15 = t86;

    // 0x1417099e4: shr r15, cl
    r15 = t87;

    // 0x1417099e7: xor r8, r9
    r8 = t88;

    // 0x1417099ea: imul r8, rsi
    r8 = t89;

    // 0x1417099ee: xor r15, r11
    r15 = t90;

    // 0x1417099f1: imul r15, r10
    r15 = t91;

    // 0x1417099f5: xor r8, r15
    r8 = t92;

    // 0x141709a02: xor rsi, r8
    rsi = t93;

    // 0x141709a0f: mov r9, rax
    r9 = v3744;

    // 0x141709a12: xor r9, r8
    r9 = t94;

    // 0x141709a15: imul r9, r8
    r9 = t95;

    // 0x141709a19: mov rcx, r9
    rcx = v3875;

    // 0x141709a1c: shr rcx, 0x3c
    rcx = t96;

    // 0x141709a20: mov r10, r9
    r10 = v3875;

    // 0x141709a23: shr r10, 0x20
    r10 = t97;

    // 0x141709a27: shr r10, cl
    r10 = t98;

    // 0x141709a2a: xor r10, r9
    r10 = t99;

    // 0x141709a2d: imul r10, r8
    r10 = t100;

    // 0x141709a31: xor r10, r15
    r10 = t101;

    // 0x141709a3e: xor r8, r10
    r8 = t102;

    // 0x141709a4b: mov r10, rax
    r10 = v3744;

    // 0x141709a4e: xor r10, r9
    r10 = t103;

    // 0x141709a51: imul r10, r9
    r10 = t104;

    // 0x141709a55: mov rcx, r10
    rcx = v3942;

    // 0x141709a58: shr rcx, 0x3c
    rcx = t105;

    // 0x141709a5c: mov r11, r10
    r11 = v3942;

    // 0x141709a5f: shr r11, 0x20
    r11 = t106;

    // 0x141709a63: shr r11, cl
    r11 = t107;

    // 0x141709a66: or r8, rsi
    r8 = t108;

    // 0x141709a69: xor r11, r10
    r11 = t109;

    // 0x141709a6c: imul r11, r9
    r11 = t110;

    // 0x141709a70: xor r11, r15
    r11 = t111;

    // 0x141709a7d: xor rcx, r11
    rcx = t112;

    // 0x141709a85: or rcx, r8
    rcx = t113;

    // 0x141709a8d: sete cl
    rcx = t114;

    // 0x141709a90: and ecx, edx
    rcx = t115;

    // 0x141709a9e: mov rsi, rcx
    rsi = v4026;

    // 0x141709aa1: or rsi, rdx
    rsi = t116;

    // 0x141709ab0: mov r11, qword ptr [rbp - 0x30]
    r11 = v3359;

    // 0x141709ab4: mov rcx, r11
    rcx = v4090;

    // 0x141709abe: or rcx, rbx
    rcx = t117;

    // 0x141709ac1: or rcx, rsi
    rcx = t118;

    // 0x141709ac4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3389;

    // 0x141709ac8: or rcx, rbx
    rcx = t119;

    // 0x141709ad5: imul rsi, rcx
    rsi = t120;

    // 0x141709ae3: mov r8, rax
    r8 = v3744;

    // 0x141709ae6: xor r8, rdi
    r8 = t121;

    // 0x141709ae9: imul r8, rdi
    r8 = t122;

    // 0x141709aed: mov rcx, r8
    rcx = v4152;

    // 0x141709af0: shr rcx, 0x3c
    rcx = t123;

    // 0x141709af4: mov rdx, r8
    rdx = v4152;

    // 0x141709af7: shr rdx, 0x20
    rdx = t124;

    // 0x141709afb: shr rdx, cl
    rdx = t125;

    // 0x141709b08: add rcx, rsi
    rcx = t126;

    // 0x141709b0b: mov r14, rcx
    r14 = v4183;

    // 0x141709b0e: xor rdx, r8
    rdx = t127;

    // 0x141709b11: imul rdx, rdi
    rdx = t128;

    // 0x141709b1f: mov rdi, rax
    rdi = v3744;

    // 0x141709b22: xor rdi, rsi
    rdi = t129;

    // 0x141709b25: imul rdi, rsi
    rdi = t130;

    // 0x141709b29: mov rcx, rdi
    rcx = v4215;

    // 0x141709b2c: shr rcx, 0x3c
    rcx = t131;

    // 0x141709b30: mov r8, rdi
    r8 = v4215;

    // 0x141709b33: shr r8, 0x20
    r8 = t132;

    // 0x141709b37: shr r8, cl
    r8 = t133;

    // 0x141709b3a: xor r8, rdi
    r8 = t134;

    // 0x141709b3d: imul r8, rsi
    r8 = t135;

    // 0x141709b41: xor r8, rdx
    r8 = t136;

    // 0x141709b4e: add rsi, r8
    rsi = t137;

    // 0x141709b5b: mov r9, rax
    r9 = v3744;

    // 0x141709b5e: xor r9, r8
    r9 = t138;

    // 0x141709b61: imul r9, r8
    r9 = t139;

    // 0x141709b65: mov rcx, r9
    rcx = v4283;

    // 0x141709b68: shr rcx, 0x3c
    rcx = t140;

    // 0x141709b6c: mov rdi, r9
    rdi = v4283;

    // 0x141709b6f: shr rdi, 0x20
    rdi = t141;

    // 0x141709b73: shr rdi, cl
    rdi = t142;

    // 0x141709b76: xor rdi, r9
    rdi = t143;

    // 0x141709b79: imul rdi, r8
    rdi = t144;

    // 0x141709b7d: xor rdi, rdx
    rdi = t145;

    // 0x141709b8a: mov r9, rax
    r9 = v3744;

    // 0x141709b91: xor r9, r8
    r9 = t146;

    // 0x141709b94: imul r9, r8
    r9 = t147;

    // 0x141709b98: mov rcx, r9
    rcx = v4352;

    // 0x141709b9b: shr rcx, 0x3c
    rcx = t148;

    // 0x141709b9f: mov r10, r9
    r10 = v4352;

    // 0x141709ba2: shr r10, 0x20
    r10 = t149;

    // 0x141709ba6: shr r10, cl
    r10 = t150;

    // 0x141709bb3: xor rcx, rdi
    rcx = t151;

    // 0x141709bb6: xor r10, r9
    r10 = t152;

    // 0x141709bb9: imul r10, r8
    r10 = t153;

    // 0x141709bbd: xor r10, rdx
    r10 = t154;

    // 0x141709bca: xor r8, r10
    r8 = t155;

    // 0x141709bcd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2849;

    // 0x141709bd1: imul r14, qword ptr [rdi + 0xe8]
    r14 = t156;

    // 0x141709be2: or r8, rcx
    r8 = t157;

    // 0x141709be5: sete dil
    rdi = t158;

    // 0x141709bf3: xor rax, r8
    rax = t159;

    // 0x141709bf6: imul rax, r8
    rax = t160;

    // 0x141709bfa: mov rcx, rax
    rcx = v4459;

    // 0x141709bfd: shr rcx, 0x3c
    rcx = t161;

    // 0x141709c01: mov r10, rax
    r10 = v4459;

    // 0x141709c04: shr r10, 0x20
    r10 = t162;

    // 0x141709c08: shr r10, cl
    r10 = t163;

    // 0x141709c0b: xor r10, rax
    r10 = t164;

    // 0x141709c0e: imul r10, r8
    r10 = t165;

    // 0x141709c12: xor r10, rdx
    r10 = t166;

    // 0x141709c27: sete al
    rax = t167;

    // 0x141709c2a: and eax, edi
    rax = t168;

    // 0x141709c2c: imul rax, rsi
    rax = t169;

    // 0x141709c3a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x141709c41: xor rsi, rdx
    rsi = t170;

    // 0x141709c44: imul rsi, rdx
    rsi = t171;

    // 0x141709c48: mov rcx, rsi
    rcx = v4543;

    // 0x141709c4b: shr rcx, 0x3c
    rcx = t172;

    // 0x141709c4f: mov rdi, rsi
    rdi = v4543;

    // 0x141709c52: shr rdi, 0x20
    rdi = t173;

    // 0x141709c56: shr rdi, cl
    rdi = t174;

    // 0x141709c59: xor rdi, rsi
    rdi = t175;

    // 0x141709c5c: imul rdi, rdx
    rdi = t176;

    // 0x141709c60: xor rdi, r12
    rdi = t177;

    // 0x141709c74: mov rcx, rax
    rcx = v4528;

    // 0x141709c77: sub rdx, rax
    rdx = t178;

    // 0x141709c7a: imul rdx, r11
    rdx = v4605;

    // 0x141709c7e: mov r12, r11
    r12 = v4090;

    // 0x141709c81: add rax, rdx
    rax = t179;

    // 0x141709c84: mov r8, rcx
    r8 = v4603;

    // 0x141709c87: mov rcx, rdi
    rcx = v4583;

    // 0x141709c8a: sub rcx, rax
    rcx = t180;

    // 0x141709c97: add r14, rcx
    r14 = t181;

    // 0x141709ca4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3466;

    // 0x141709ca8: xor rdi, rsi
    rdi = t182;

    // 0x141709cab: imul rdi, rsi
    rdi = t183;

    // 0x141709caf: mov rcx, rdi
    rcx = v4660;

    // 0x141709cb2: shr rcx, 0x3c
    rcx = t184;

    // 0x141709cb6: mov r9, rdi
    r9 = v4660;

    // 0x141709cb9: shr r9, 0x20
    r9 = t185;

    // 0x141709cbd: shr r9, cl
    r9 = t186;

    // 0x141709cc0: xor r9, rdi
    r9 = t187;

    // 0x141709cc3: imul r9, rsi
    r9 = t188;

    // 0x141709cc7: xor r9, r13
    r9 = t189;

    // 0x141709cca: mov r13, rbx
    r13 = v4126;

    // 0x141709ccd: imul r14, rbx
    r14 = t190;

    // 0x141709cd1: add rax, r14
    rax = t191;

    // 0x141709cd4: add r14, rdx
    r14 = t192;

    // 0x141709ce1: sub rdi, rax
    rdi = t193;

    // 0x141709ce4: imul rdi, qword ptr [rbp - 0x40]
    rdi = v4731;

    // 0x141709ce9: sub r9, r8
    r9 = t194;

    // 0x141709cf3: mov rbx, r8
    rbx = v4627;

    // 0x141709cfd: mov rcx, r9
    rcx = v4743;

    // 0x141709d00: sub rcx, r14
    rcx = t195;

    // 0x141709d03: sub rcx, rdi
    rcx = t196;

    // 0x141709d10: add r8, rcx
    r8 = t197;

    // 0x141709d13: imul r8, qword ptr [rbp - 0x38]
    r8 = t198;

    // 0x141709d18: lea rdx, [rdi + r8]
    rdx = t199;

    // 0x141709d26: sub rsi, rax
    rsi = t200;

    // 0x141709d29: sub rsi, rdx
    rsi = t201;

    // 0x141709d36: mov r10, qword ptr [rbp - 0x60]
    r10 = v3744;

    // 0x141709d3a: xor r10, r9
    r10 = t202;

    // 0x141709d3d: imul r10, r9
    r10 = t203;

    // 0x141709d41: mov rcx, r10
    rcx = v4838;

    // 0x141709d44: shr rcx, 0x3c
    rcx = t204;

    // 0x141709d48: mov r11, r10
    r11 = v4838;

    // 0x141709d4b: shr r11, 0x20
    r11 = t205;

    // 0x141709d4f: shr r11, cl
    r11 = t206;

    // 0x141709d52: xor r11, r10
    r11 = t207;

    // 0x141709d55: imul r11, r9
    r11 = t208;

    // 0x141709d59: xor r11, r15
    r11 = t209;

    // 0x141709d5c: sub r11, rax
    r11 = t210;

    // 0x141709d5f: sub r11, rdi
    r11 = t211;

    // 0x141709d62: sub r11, r8
    r11 = t212;

    // 0x141709d65: imul rsi, qword ptr [rbp - 0x78]
    rsi = v4819;

    // 0x141709d6a: sub r11, rsi
    r11 = t213;

    // 0x141709d77: add rax, r11
    rax = t214;

    // 0x141709d7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2849;

    // 0x141709d7e: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x141709d88: lea rdi, [rbx + rcx]
    rdi = t215;

    // 0x141709d93: add r14, rdi
    r14 = t216;

    // 0x141709d96: add r14, rdx
    r14 = t217;

    // 0x141709d99: add r14, rsi
    r14 = t218;

    // 0x141709d9c: imul rax, qword ptr [rbp - 0x80]
    rax = t219;

    // 0x141709dab: add r14, rcx
    r14 = t220;

    // 0x141709dae: add r14, rax
    r14 = t221;

    // 0x141709db8: mov rdi, qword ptr [r8 + 8]
    rdi = v2048;

    // 0x141709dca: imul rcx, rdi
    rcx = t222;

    // 0x141709dce: mov r10, r12
    r10 = v4617;

    // 0x141709dd1: or r10, r13
    r10 = t223;

    // 0x141709dd8: imul r10, rdi
    r10 = t224;

    // 0x141709ded: mov rdx, r10
    rdx = v5046;

    // 0x141709df0: imul rdx, rsi
    rdx = t225;

    // 0x141709df4: add rdx, rcx
    rdx = t226;

    // 0x141709dfb: imul r10, rax
    r10 = t227;

    // 0x141709e03: imul rax, rdi
    rax = t228;

    // 0x141709e07: add rax, r10
    rax = t229;

    // 0x141709e11: mov rax, qword ptr [rbp - 0x70]
    rax = v2796;

    // 0x141709e22: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3466;

    // 0x141709e26: mov eax, ecx
    rax = t230;

    // 0x141709e28: and eax, r9d
    rax = t231;

    // 0x141709e2b: mov esi, ecx
    rsi = t232;

    // 0x141709e2d: and esi, 0x2b610
    rsi = t233;

    // 0x141709e33: add esi, esi
    rsi = t234;

    // 0x141709e39: mov edx, ecx
    rdx = t235;

    // 0x141709e3b: sub edx, esi
    rdx = t236;

    // 0x141709e42: add edx, esi
    rdx = t237;

    // 0x141709e44: and edx, r9d
    rdx = t238;

    // 0x141709e47: mov rdi, rdx
    rdi = v5208;

    // 0x141709e4a: mov rdx, rcx
    rdx = v5140;

    // 0x141709e4d: shr rdx, 0x15
    rdx = t239;

    // 0x141709e51: mov ebx, edx
    rbx = t240;

    // 0x141709e53: and ebx, r9d
    rbx = t241;

    // 0x141709e56: mov r8, rcx
    r8 = v5140;

    // 0x141709e59: shr r8, 0x14
    r8 = t242;

    // 0x141709e5d: and r8d, 0x2da5
    r8 = t243;

    // 0x141709e64: add esi, ecx
    rsi = t244;

    // 0x141709e66: mov r15, rcx
    r15 = v5140;

    // 0x141709e69: and esi, r9d
    rsi = t245;

    // 0x141709e6e: adc edx, 0
    rdx = t246;

    // 0x141709e71: mov r9d, edx
    r9 = t246;

    // 0x141709e74: sub r9d, r8d
    r9 = t247;

    // 0x141709e79: mov r14, rdi
    r14 = v5215;

    // 0x141709e88: seta al
    rax = t248;

    // 0x141709e8e: mov r11d, r9d
    r11 = t247;

    // 0x141709e91: sub r11d, eax
    r11 = t249;

    // 0x141709e99: add r11d, eax
    r11 = t250;

    // 0x141709e9c: add edx, eax
    rdx = t251;

    // 0x141709e9e: mov ecx, r11d
    rcx = t250;

    // 0x141709ea6: and ecx, esi
    rcx = t252;

    // 0x141709ea8: mov rdi, r11
    rdi = v5347;

    // 0x141709eab: shl rdi, 0x15
    rdi = t253;

    // 0x141709eaf: or rdi, r14
    rdi = t254;

    // 0x141709eb2: mov rax, r15
    rax = v5263;

    // 0x141709eb5: shr rax, 0x2a
    rax = t255;

    // 0x141709eb9: mov r14d, eax
    r14 = t256;

    // 0x141709ebc: and r14d, esi
    r14 = t257;

    // 0x141709ec5: mov rsi, r15
    rsi = v5263;

    // 0x141709ec8: shr rsi, 0x29
    rsi = t258;

    // 0x141709ed3: and esi, 0x1e37ea
    rsi = t259;

    // 0x141709edd: and edx, r12d
    rdx = t260;

    // 0x141709ee2: mov r13d, eax
    r13 = t261;

    // 0x141709ee5: adc r13d, 0
    r13 = t262;

    // 0x141709ee9: mov r15d, r13d
    r15 = t262;

    // 0x141709ef3: sub r15d, esi
    r15 = t263;

    // 0x141709ef6: mov rbx, r15
    rbx = v5495;

    // 0x141709efd: seta sil
    rsi = t264;

    // 0x141709f03: mov r15d, dword ptr [rbp - 0x44]
    r15 = t265;

    // 0x141709f07: add r8d, r15d
    r8 = t266;

    // 0x141709f0a: sete dl
    rdx = t267;

    // 0x141709f0d: mov r12d, edx
    r12 = t268;

    // 0x141709f10: and r12d, r15d
    r12 = t269;

    // 0x141709f13: or r12d, esi
    r12 = t270;

    // 0x141709f16: sub ebx, r12d
    rbx = t271;

    // 0x141709f2c: lea r8d, [rbx + rcx]
    r8 = t272;

    // 0x141709f30: mov ebx, r8d
    rbx = t272;

    // 0x141709f33: shl r8, 0x2a
    r8 = t273;

    // 0x141709f41: and rdi, rcx
    rdi = t274;

    // 0x141709f44: or rdi, r8
    rdi = t275;

    // 0x141709f4c: and ebx, ecx
    rbx = t276;

    // 0x141709f4e: mov r8, qword ptr [rbp - 0x10]
    r8 = v3466;

    // 0x141709f52: shr r8, 0x3f
    r8 = t277;

    // 0x141709f5b: add ecx, r13d
    rcx = t278;

    // 0x141709f64: and ecx, r13d
    rcx = t279;

    // 0x141709f6a: seta r14b
    r14 = t280;

    // 0x141709f6e: xor r14b, r8b
    r14 = t281;

    // 0x141709f71: and dl, r15b
    rdx = t282;

    // 0x141709f74: mov r13d, r15d
    r13 = t265;

    // 0x141709f77: or sil, dl
    rsi = t283;

    // 0x141709f7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5435;

    // 0x141709f7e: add edx, r12d
    rdx = t284;

    // 0x141709f81: neg edx
    rdx = t285;

    // 0x141709f89: sete dl
    rdx = t286;

    // 0x141709f8c: and dl, sil
    rdx = t287;

    // 0x141709f91: seta cl
    rcx = t288;

    // 0x141709f94: or cl, dl
    rcx = t289;

    // 0x141709f96: xor cl, r14b
    rcx = t290;

    // 0x141709f99: movzx ecx, cl
    rcx = t291;

    // 0x141709f9c: shl rcx, 0x3f
    rcx = t292;

    // 0x141709fa0: btr rdi, 0x3f
    rdi = t293;

    // 0x141709fa5: or rdi, rcx
    rdi = t294;

    // 0x141709fa8: mov cl, byte ptr [rbp - 1]
    rcx = t295;

    // 0x141709fab: shr rdi, cl
    rdi = t296;

    // 0x141709fae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5016;

    // 0x141709fbf: imul rcx, rdx
    rcx = t297;

    // 0x141709fc3: mov r8, qword ptr [rbp - 0x98]
    r8 = v5098;

    // 0x141709fca: add rdi, r8
    rdi = t298;

    // 0x141709fcd: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5796;

    // 0x141709fd2: sub r10, rdi
    r10 = t299;

    // 0x141709fd5: add r10, rcx
    r10 = t300;

    // 0x141709fe2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3466;

    // 0x141709fe6: mov rdx, rbx
    rdx = v5826;

    // 0x141709fe9: and rdx, rcx
    rdx = t301;

    // 0x141709fec: add rdx, rdx
    rdx = t302;

    // 0x141709fef: add rcx, rbx
    rcx = t303;

    // 0x141709ff2: mov rsi, rcx
    rsi = v5845;

    // 0x141709ff5: sub rcx, rdx
    rcx = t304;

    // 0x141709ff8: imul r10, qword ptr [rbp - 0x38]
    r10 = t305;

    // 0x141709ffd: mov rdx, rbx
    rdx = v5826;

    // 0x14170a000: mov r14, rbx
    r14 = v5826;

    // 0x14170a00d: and rdx, rbx
    rdx = t306;

    // 0x14170a010: and rsi, rbx
    rsi = t307;

    // 0x14170a013: mov r15, qword ptr [rbp - 0x90]
    r15 = v5416;

    // 0x14170a01a: and r15d, 0x4e8f2
    r15 = t308;

    // 0x14170a021: and rcx, rbx
    rcx = t309;

    // 0x14170a029: seta bl
    rbx = t310;

    // 0x14170a02c: or ebx, r15d
    rbx = t311;

    // 0x14170a032: adc eax, 0
    rax = t312;

    // 0x14170a035: sub eax, ebx
    rax = t313;

    // 0x14170a037: add eax, 0x27479
    rax = t314;

    // 0x14170a03c: shl rax, 0x2a
    rax = t315;

    // 0x14170a040: add rax, rcx
    rax = t316;

    // 0x14170a043: add rax, r8
    rax = t317;

    // 0x14170a046: sub rax, r10
    rax = t318;

    // 0x14170a049: sub rax, rdi
    rax = t319;

    // 0x14170a04c: add rdi, qword ptr [rbp - 0x20]
    rdi = t320;

    // 0x14170a050: add rdi, r10
    rdi = t321;

    // 0x14170a053: imul rax, qword ptr [rbp - 0x68]
    rax = t322;

    // 0x14170a058: add rdi, rax
    rdi = t323;

    // 0x14170a05b: mov rax, qword ptr [rbp - 0x18]
    rax = v5165;

    // 0x14170a05f: neg eax
    rax = t324;

    // 0x14170a061: add eax, r14d
    rax = t325;

    // 0x14170a064: add eax, 0x12b60f
    rax = t326;

    // 0x14170a06e: and eax, ecx
    rax = t327;

    // 0x14170a075: setne r12b
    r12 = t328;

    // 0x14170a079: add r9d, r12d
    r9 = t329;

    // 0x14170a07f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5215;

    // 0x14170a089: seta r8b
    r8 = t330;

    // 0x14170a08d: mov r14, qword ptr [rbp - 0x28]
    r14 = v2849;

    // 0x14170a0a0: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x14170a0ab: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14170a0b6: mov rax, qword ptr [rbp - 0x110]
    rax = v2903;

    // 0x14170a0bd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2976;

    // 0x14170a0c4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3049;

    // 0x14170a0cf: sub r9d, r13d
    r9 = t331;

    // 0x14170a0d7: or r11d, eax
    r11 = t332;

    // 0x14170a0da: mov ebx, r9d
    rbx = t331;

    // 0x14170a0dd: add r9d, 0x36d1
    r9 = t333;

    // 0x14170a0e4: mov edx, r9d
    rdx = t333;

    // 0x14170a0e7: sub r9d, r8d
    r9 = t334;

    // 0x14170a0ea: sub r9d, r11d
    r9 = t335;

    // 0x14170a0ed: mov esi, r9d
    rsi = t335;

    // 0x14170a0f0: shl r9, 0x15
    r9 = t336;

    // 0x14170a0f4: or r9, r10
    r9 = t337;

    // 0x14170a0fc: and ebx, ecx
    rbx = t338;

    // 0x14170a0fe: and edx, ecx
    rdx = t339;

    // 0x14170a100: and esi, ecx
    rsi = t340;

    // 0x14170a107: setb r10b
    r10 = t341;

    // 0x14170a113: sete cl
    rcx = t342;

    // 0x14170a116: mov eax, ecx
    rax = t343;

    // 0x14170a118: and eax, r12d
    rax = t344;

    // 0x14170a11b: or eax, r10d
    rax = t345;

    // 0x14170a11e: add r11d, r8d
    r11 = t346;

    // 0x14170a121: neg r11d
    r11 = t347;

    // 0x14170a12e: sete r13b
    r13 = t348;

    // 0x14170a132: mov r11d, r13d
    r11 = t349;

    // 0x14170a135: and r11d, r8d
    r11 = t350;

    // 0x14170a13c: seta bl
    rbx = t351;

    // 0x14170a149: and r9, rdx
    r9 = t352;

    // 0x14170a14c: or r11d, ebx
    r11 = t353;

    // 0x14170a14f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5563;

    // 0x14170a156: add esi, eax
    rsi = t354;

    // 0x14170a158: sub eax, r11d
    rax = t355;

    // 0x14170a15b: mov edx, eax
    rdx = t355;

    // 0x14170a15d: shl rax, 0x2a
    rax = t356;

    // 0x14170a161: or r9, rax
    r9 = t357;

    // 0x14170a164: and cl, r12b
    rcx = t358;

    // 0x14170a167: or r10b, cl
    r10 = t359;

    // 0x14170a16f: and edx, ecx
    rdx = t360;

    // 0x14170a171: mov eax, esi
    rax = t354;

    // 0x14170a173: and eax, ecx
    rax = t361;

    // 0x14170a180: sete al
    rax = t362;

    // 0x14170a183: and al, r10b
    rax = t363;

    // 0x14170a18c: add esi, r10d
    rsi = t364;

    // 0x14170a18f: and esi, r12d
    rsi = t365;

    // 0x14170a194: seta cl
    rcx = t366;

    // 0x14170a197: and r13b, r8b
    r13 = t367;

    // 0x14170a19a: or bl, r13b
    rbx = t368;

    // 0x14170a19d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5435;

    // 0x14170a1a1: sub edx, dword ptr [rbp - 0xc0]
    rdx = t369;

    // 0x14170a1a7: add edx, dword ptr [rbp - 0xb0]
    rdx = t370;

    // 0x14170a1ad: sub edx, r11d
    rdx = t371;

    // 0x14170a1b0: and edx, r12d
    rdx = t372;

    // 0x14170a1b6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4997;

    // 0x14170a1c4: sete dl
    rdx = t373;

    // 0x14170a1c7: and dl, bl
    rdx = t374;

    // 0x14170a1c9: or dl, cl
    rdx = t375;

    // 0x14170a1cb: xor dl, al
    rdx = t376;

    // 0x14170a1cd: movzx eax, dl
    rax = t377;

    // 0x14170a1d0: shl rax, 0x3f
    rax = t378;

    // 0x14170a1d4: btr r9, 0x3f
    r9 = t379;

    // 0x14170a1d9: or r9, rax
    r9 = t380;

    // 0x14170a1e6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2796;

    // 0x14170a1f5: or rcx, qword ptr [rbp - 0x120]
    rcx = v2815;

    // 0x14170a1fc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3742;

    // 0x14170a200: or rcx, rsi
    rcx = v6673;

    // 0x14170a203: mov r12, qword ptr [rbp - 0x18]
    r12 = v6132;

    // 0x14170a207: sub r15, r12
    r15 = t381;

    // 0x14170a20a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4059;

    // 0x14170a20e: imul r15, rdx
    r15 = t382;

    // 0x14170a212: mov r11, r15
    r11 = v6694;

    // 0x14170a215: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3744;

    // 0x14170a219: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6145;

    // 0x14170a21d: sub rbx, rdi
    rbx = t383;

    // 0x14170a220: imul rbx, rcx
    rbx = t384;

    // 0x14170a224: mov r15, qword ptr [rbp - 0x10]
    r15 = v6117;

    // 0x14170a228: sub r15, rdi
    r15 = t385;

    // 0x14170a22b: sub r15, rbx
    r15 = t386;

    // 0x14170a22e: imul r15, rdx
    r15 = t387;

    // 0x14170a232: or rdx, rcx
    rdx = t388;

    // 0x14170a235: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x14170a23c: sub rcx, r9
    rcx = t389;

    // 0x14170a23f: imul rcx, rdx
    rcx = t390;

    // 0x14170a243: add rcx, r9
    rcx = t391;

    // 0x14170a24a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4419;

    // 0x14170a258: add r11, r12
    r11 = t392;

    // 0x14170a262: add r15, rbx
    r15 = t393;

    // 0x14170a265: add r15, rdi
    r15 = t394;

    // 0x14170a26f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4933;

    // 0x14170a279: sub rax, qword ptr [rbp - 0xd8]
    rax = t395;

    // 0x14170a28a: add rcx, rax
    rcx = t396;

    // 0x14170a28d: mov r9, qword ptr [rbp - 0x30]
    r9 = v5028;

    // 0x14170a291: imul rcx, r9
    rcx = t397;

    // 0x14170a295: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4743;

    // 0x14170a29c: sub rdx, rcx
    rdx = t398;

    // 0x14170a2a9: add rax, rdx
    rax = t399;

    // 0x14170a2ac: add rcx, qword ptr [rbp - 0xe0]
    rcx = t400;

    // 0x14170a2bd: add rdx, rcx
    rdx = t401;

    // 0x14170a2c0: imul rax, rsi
    rax = t402;

    // 0x14170a2c4: add rdx, rax
    rdx = t403;

    // 0x14170a2d8: add rax, qword ptr [rbp - 0xf0]
    rax = t404;

    // 0x14170a2df: imul rax, qword ptr [rbp - 0x58]
    rax = t405;

    // 0x14170a2e4: mov r8, qword ptr [rbp - 0x118]
    r8 = v2847;

    // 0x14170a2eb: mov rdx, rdi
    rdx = v6837;

    // 0x14170a2fe: add rcx, rax
    rcx = t406;

    // 0x14170a312: imul rax, r9
    rax = t407;

    // 0x14170a327: imul rdi, r9
    rdi = t408;

    // 0x14170a335: add rcx, rdi
    rcx = t409;

    // 0x14170a338: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7009;

    // 0x14170a33d: sub rdi, rcx
    rdi = t410;

    // 0x14170a34a: add rdx, rdi
    rdx = t411;

    // 0x14170a34d: add rdx, 0x2f55c
    rdx = t412;

    // 0x14170a354: imul rdx, rsi
    rdx = t413;

    // 0x14170a358: sub rdi, rdx
    rdi = t414;

    // 0x14170a365: add rsi, rdi
    rsi = t415;

    // 0x14170a368: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7061;

    // 0x14170a36d: sub rdi, rsi
    rdi = t416;

    // 0x14170a370: mov r9, rdi
    r9 = v7073;

    // 0x14170a37d: add rdi, r9
    rdi = t417;

    // 0x14170a380: imul rdi, qword ptr [rbp - 0x80]
    rdi = t418;

    // 0x14170a385: add rax, r8
    rax = t419;

    // 0x14170a388: add rax, rcx
    rax = t420;

    // 0x14170a38b: add rax, rdx
    rax = t421;

    // 0x14170a38e: add rax, rsi
    rax = t422;

    // 0x14170a391: add rax, rdi
    rax = t423;

    // 0x14170a39e: add rcx, rax
    rcx = t424;

    // 0x14170a3a1: add rcx, r10
    rcx = t425;

    // 0x14170a3a4: mov r12, r14
    r12 = v6115;

    // 0x14170a3ae: pop rbp
    rbp = v2057;

    // 0x1403dcd93: mov rsp, r12
    rsp = v7155;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6759;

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
    r9 = v6778;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6791;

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
    rdx = v6818;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v7183;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v7183;

    // 0x14008fb6e: imul r9, r8
    r9 = t426;

    // 0x14008fb72: mov r10, r9
    r10 = v7299;

    // 0x14008fb75: shr r10, 0x20
    r10 = t427;

    // 0x14008fb79: mov rcx, r9
    rcx = v7299;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t428;

    // 0x14008fb80: shr r10, cl
    r10 = t429;

    // 0x14008fb83: xor r10, r9
    r10 = t430;

    // 0x14008fb86: imul r10, r8
    r10 = t431;

    // 0x14008fb8a: xor r10, rax
    r10 = t432;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t433;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t434;

    // 0x14008fbb1: xor rcx, rax
    rcx = t435;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t436;

    // 0x14008fbc1: imul rax, r10
    rax = t437;

    // 0x14008fbcc: sub rdx, rax
    rdx = t438;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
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
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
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
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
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
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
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
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t488;
    *(uint8_t*)0x7fff001fef46 = t489;
    *(uint8_t*)0x7fff001fef45 = t490;
    *(uint8_t*)0x7fff001fef44 = t491;
    *(uint8_t*)0x7fff001fef43 = t492;
    *(uint8_t*)0x7fff001fef42 = t493;
    *(uint8_t*)0x7fff001fef41 = t494;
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
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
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
    *(uint8_t*)0x7fff001fef97 = t502;
    *(uint8_t*)0x7fff001fef96 = t503;
    *(uint8_t*)0x7fff001fef95 = t504;
    *(uint8_t*)0x7fff001fef94 = t505;
    *(uint8_t*)0x7fff001fef93 = t506;
    *(uint8_t*)0x7fff001fef92 = t507;
    *(uint8_t*)0x7fff001fef91 = t508;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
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
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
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

    // 0x1403e7d26: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141092232: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141092243: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14170964e: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14170967a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x47c01b671c3de6eb;

    // 0x141709680: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2815;

    // 0x141709693: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x47c01b671c3de6ec;

    // 0x1417096a5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2847;

    // 0x1417096da: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xf7;
    *(uint8_t*)0x7fff001fed26 = 0x7e;
    *(uint8_t*)0x7fff001fed25 = 0x61;
    *(uint8_t*)0x7fff001fed24 = 0xc0;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0xf3;
    *(uint8_t*)0x7fff001fed21 = 0x14;
    *(uint64_t*)0x7fff001fed20 = v2903;

    // 0x1417096ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2922bf5bb16b36ea;

    // 0x141709717: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x8;
    *(uint8_t*)0x7fff001fed2e = 0x82;
    *(uint8_t*)0x7fff001fed2d = 0x1e;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0xdb;
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x14170975f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x8;
    *(uint8_t*)0x7fff001fed31 = 0xfb;
    *(uint64_t*)0x7fff001fed30 = v3049;

    // 0x141709772: cmp r14, rax
    *(bytes<0>*)<sym> = 0x56c8398cd7a68066;

    // 0x1417097e1: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141709868: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3359;

    // 0x141709877: and eax, edi
    *(bytes<0>*)<sym> = t530;

    // 0x141709879: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t531;
    *(uint8_t*)0x7fff001fedde = t532;
    *(uint8_t*)0x7fff001feddd = t533;
    *(uint8_t*)0x7fff001feddc = t534;
    *(uint8_t*)0x7fff001feddb = t535;
    *(uint8_t*)0x7fff001fedda = t536;
    *(uint8_t*)0x7fff001fedd9 = t537;
    *(uint64_t*)0x7fff001fedd8 = v3389;

    // 0x14170987d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2849;

    // 0x141709903: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v3466;

    // 0x14170993c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0xc9;
    *(uint8_t*)0x7fff001fedc5 = 0xb0;
    *(uint8_t*)0x7fff001fedc4 = 0xcf;
    *(uint8_t*)0x7fff001fedc3 = 0xac;
    *(uint8_t*)0x7fff001fedc2 = 0x9c;
    *(uint8_t*)0x7fff001fedc1 = 0xf5;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x141709985: cmp r10, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x141709991: movzx ecx, bl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x141709994: and esi, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x141709a90: and ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141709a92: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t550;
    *(uint8_t*)0x7fff001fedb6 = t551;
    *(uint8_t*)0x7fff001fedb5 = t552;
    *(uint8_t*)0x7fff001fedb4 = t553;
    *(uint8_t*)0x7fff001fedb3 = t554;
    *(uint8_t*)0x7fff001fedb2 = t555;
    *(uint8_t*)0x7fff001fedb1 = t556;
    *(uint64_t*)0x7fff001fedb0 = v4026;

    // 0x141709a9a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4044;

    // 0x141709aa4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v4059;

    // 0x141709aac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4077;

    // 0x141709aba: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v3742;

    // 0x141709b8d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t571;
    *(uint8_t*)0x7fff001fedd6 = t572;
    *(uint8_t*)0x7fff001fedd5 = t573;
    *(uint8_t*)0x7fff001fedd4 = t574;
    *(uint8_t*)0x7fff001fedd3 = t575;
    *(uint8_t*)0x7fff001fedd2 = t576;
    *(uint8_t*)0x7fff001fedd1 = t577;
    *(uint64_t*)0x7fff001fedd0 = v3744;

    // 0x141709bd9: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t578;
    *(uint8_t*)0x7fff001fed3e = t579;
    *(uint8_t*)0x7fff001fed3d = t580;
    *(uint8_t*)0x7fff001fed3c = t581;
    *(uint8_t*)0x7fff001fed3b = t582;
    *(uint8_t*)0x7fff001fed3a = t583;
    *(uint8_t*)0x7fff001fed39 = t584;
    *(uint64_t*)0x7fff001fed38 = v4419;

    // 0x141709c1f: cmp r10, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x141709c2a: and eax, edi
    *(bytes<0>*)<sym> = t586;

    // 0x141709c63: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t587;
    *(uint8_t*)0x7fff001fed46 = t588;
    *(uint8_t*)0x7fff001fed45 = t589;
    *(uint8_t*)0x7fff001fed44 = t590;
    *(uint8_t*)0x7fff001fed43 = t591;
    *(uint8_t*)0x7fff001fed42 = t592;
    *(uint8_t*)0x7fff001fed41 = t593;
    *(uint64_t*)0x7fff001fed40 = v4583;

    // 0x141709cec: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t594;
    *(uint8_t*)0x7fff001fed4e = t595;
    *(uint8_t*)0x7fff001fed4d = t596;
    *(uint8_t*)0x7fff001fed4c = t597;
    *(uint8_t*)0x7fff001fed4b = t598;
    *(uint8_t*)0x7fff001fed4a = t599;
    *(uint8_t*)0x7fff001fed49 = t600;
    *(uint64_t*)0x7fff001fed48 = v4743;

    // 0x141709cf6: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t601;
    *(uint8_t*)0x7fff001fed5e = t602;
    *(uint8_t*)0x7fff001fed5d = t603;
    *(uint8_t*)0x7fff001fed5c = t604;
    *(uint8_t*)0x7fff001fed5b = t605;
    *(uint8_t*)0x7fff001fed5a = t606;
    *(uint8_t*)0x7fff001fed59 = t607;
    *(uint64_t*)0x7fff001fed58 = v4627;

    // 0x141709d81: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x3c;
    *(uint8_t*)0x7fff001fed66 = 0x43;
    *(uint8_t*)0x7fff001fed65 = 0xb0;
    *(uint8_t*)0x7fff001fed64 = 0x7e;
    *(uint8_t*)0x7fff001fed63 = 0x7b;
    *(uint8_t*)0x7fff001fed62 = 0x7f;
    *(uint8_t*)0x7fff001fed61 = 0x76;
    *(uint64_t*)0x7fff001fed60 = v4933;

    // 0x141709d8c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t608;
    *(uint8_t*)0x7fff001fed56 = t609;
    *(uint8_t*)0x7fff001fed55 = t610;
    *(uint8_t*)0x7fff001fed54 = t611;
    *(uint8_t*)0x7fff001fed53 = t612;
    *(uint8_t*)0x7fff001fed52 = t613;
    *(uint8_t*)0x7fff001fed51 = t614;
    *(uint64_t*)0x7fff001fed50 = v4946;

    // 0x141709db1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t615;
    *(uint8_t*)0x7fff001fed6e = t616;
    *(uint8_t*)0x7fff001fed6d = t617;
    *(uint8_t*)0x7fff001fed6c = t618;
    *(uint8_t*)0x7fff001fed6b = t619;
    *(uint8_t*)0x7fff001fed6a = t620;
    *(uint8_t*)0x7fff001fed69 = t621;
    *(uint64_t*)0x7fff001fed68 = v4997;

    // 0x141709dd4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v5028;

    // 0x141709ddc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t629;
    *(uint8_t*)0x7fff001fed96 = t630;
    *(uint8_t*)0x7fff001fed95 = t631;
    *(uint8_t*)0x7fff001fed94 = t632;
    *(uint8_t*)0x7fff001fed93 = t633;
    *(uint8_t*)0x7fff001fed92 = t634;
    *(uint8_t*)0x7fff001fed91 = t635;
    *(uint64_t*)0x7fff001fed90 = v5016;

    // 0x141709df7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t636;
    *(uint8_t*)0x7fff001fee16 = t637;
    *(uint8_t*)0x7fff001fee15 = t638;
    *(uint8_t*)0x7fff001fee14 = t639;
    *(uint8_t*)0x7fff001fee13 = t640;
    *(uint8_t*)0x7fff001fee12 = t641;
    *(uint8_t*)0x7fff001fee11 = t642;
    *(uint64_t*)0x7fff001fee10 = v5069;

    // 0x141709e0a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t643;
    *(uint8_t*)0x7fff001fed9e = t644;
    *(uint8_t*)0x7fff001fed9d = t645;
    *(uint8_t*)0x7fff001fed9c = t646;
    *(uint8_t*)0x7fff001fed9b = t647;
    *(uint8_t*)0x7fff001fed9a = t648;
    *(uint8_t*)0x7fff001fed99 = t649;
    *(uint64_t*)0x7fff001fed98 = v5098;

    // 0x141709e19: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xa6;

    // 0x141709e26: mov eax, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x141709e28: and eax, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x141709e2b: mov esi, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x141709e2d: and esi, 0x2b610
    *(bytes<0>*)<sym> = t652;

    // 0x141709e33: add esi, esi
    *(bytes<0>*)<sym> = t653;

    // 0x141709e35: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t654;
    *(uint8_t*)0x7fff001fee1e = t655;
    *(uint8_t*)0x7fff001fee1d = t656;
    *(uint8_t*)0x7fff001fee1c = t657;
    *(uint8_t*)0x7fff001fee1b = t658;
    *(uint8_t*)0x7fff001fee1a = t659;
    *(uint8_t*)0x7fff001fee19 = t660;
    *(uint64_t*)0x7fff001fee18 = v5165;

    // 0x141709e39: mov edx, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x141709e3b: sub edx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141709e42: add edx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x141709e44: and edx, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x141709e51: mov ebx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x141709e53: and ebx, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x141709e5d: and r8d, 0x2da5
    *(bytes<0>*)<sym> = t666;

    // 0x141709e64: add esi, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x141709e69: and esi, r9d
    *(bytes<0>*)<sym> = t668;

    // 0x141709e6c: cmp esi, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141709e6e: adc edx, 0
    *(bytes<0>*)<sym> = t670;

    // 0x141709e74: sub r9d, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x141709e77: cmp edi, esi
    *(bytes<0>*)<sym> = t672;

    // 0x141709e7c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t673;
    *(uint8_t*)0x7fff001fed8e = t674;
    *(uint8_t*)0x7fff001fed8d = t675;
    *(uint8_t*)0x7fff001fed8c = t676;
    *(uint8_t*)0x7fff001fed8b = t677;
    *(uint8_t*)0x7fff001fed8a = t678;
    *(uint8_t*)0x7fff001fed89 = t679;
    *(uint64_t*)0x7fff001fed88 = v5215;

    // 0x141709e8b: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t680;
    *(uint32_t*)0x7fff001fedec = t681;

    // 0x141709e91: sub r11d, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141709e99: add r11d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x141709e9c: add edx, eax
    *(bytes<0>*)<sym> = t684;

    // 0x141709ea6: and ecx, esi
    *(bytes<0>*)<sym> = t685;

    // 0x141709eb9: mov r14d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141709ebc: and r14d, esi
    *(bytes<0>*)<sym> = t687;

    // 0x141709ecc: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t688;
    *(uint8_t*)0x7fff001feda6 = t689;
    *(uint8_t*)0x7fff001feda5 = t690;
    *(uint8_t*)0x7fff001feda4 = t691;
    *(uint8_t*)0x7fff001feda3 = t692;
    *(uint8_t*)0x7fff001feda2 = t693;
    *(uint8_t*)0x7fff001feda1 = t694;
    *(uint64_t*)0x7fff001feda0 = v5416;

    // 0x141709ed3: and esi, 0x1e37ea
    *(bytes<0>*)<sym> = t695;

    // 0x141709ed9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t696;
    *(uint8_t*)0x7fff001fede6 = t697;
    *(uint8_t*)0x7fff001fede5 = t698;
    *(uint8_t*)0x7fff001fede4 = t699;
    *(uint8_t*)0x7fff001fede3 = t700;
    *(uint8_t*)0x7fff001fede2 = t701;
    *(uint8_t*)0x7fff001fede1 = t702;
    *(uint64_t*)0x7fff001fede0 = v5435;

    // 0x141709edd: and edx, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x141709ee0: cmp edx, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x141709ee2: mov r13d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141709ee5: adc r13d, 0
    *(bytes<0>*)<sym> = t705;

    // 0x141709eec: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t706;
    *(uint8_t*)0x7fff001fed76 = t707;
    *(uint8_t*)0x7fff001fed75 = t708;
    *(uint8_t*)0x7fff001fed74 = t709;
    *(uint8_t*)0x7fff001fed73 = t710;
    *(uint8_t*)0x7fff001fed72 = t711;
    *(uint8_t*)0x7fff001fed71 = t712;
    *(uint64_t*)0x7fff001fed70 = v5473;

    // 0x141709ef3: sub r15d, esi
    *(bytes<0>*)<sym> = t713;

    // 0x141709efb: cmp ecx, edx
    *(bytes<0>*)<sym> = t714;

    // 0x141709f03: mov r15d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t681;

    // 0x141709f07: add r8d, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x141709f0d: mov r12d, edx
    *(bytes<0>*)<sym> = t716;

    // 0x141709f10: and r12d, r15d
    *(bytes<0>*)<sym> = t717;

    // 0x141709f13: or r12d, esi
    *(bytes<0>*)<sym> = t718;

    // 0x141709f16: sub ebx, r12d
    *(bytes<0>*)<sym> = t719;

    // 0x141709f19: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t720;
    *(uint8_t*)0x7fff001fed7e = t721;
    *(uint8_t*)0x7fff001fed7d = t722;
    *(uint8_t*)0x7fff001fed7c = t723;
    *(uint8_t*)0x7fff001fed7b = t724;
    *(uint8_t*)0x7fff001fed7a = t725;
    *(uint8_t*)0x7fff001fed79 = t726;
    *(uint64_t*)0x7fff001fed78 = v5563;

    // 0x141709f20: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t727;
    *(uint8_t*)0x7fff001fed86 = t728;
    *(uint8_t*)0x7fff001fed85 = t729;
    *(uint8_t*)0x7fff001fed84 = t730;
    *(uint8_t*)0x7fff001fed83 = t731;
    *(uint8_t*)0x7fff001fed82 = t732;
    *(uint8_t*)0x7fff001fed81 = t733;
    *(uint64_t*)0x7fff001fed80 = v5555;

    // 0x141709f2c: lea r8d, [rbx + rcx]
    *(bytes<0>*)<sym> = t734;

    // 0x141709f4c: and ebx, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x141709f5b: add ecx, r13d
    *(bytes<0>*)<sym> = t736;

    // 0x141709f64: and ecx, r13d
    *(bytes<0>*)<sym> = t737;

    // 0x141709f67: cmp r14d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x141709f7e: add edx, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x141709f81: neg edx
    *(bytes<0>*)<sym> = t740;

    // 0x141709f83: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t741;

    // 0x141709f8f: cmp ebx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x141709f99: movzx ecx, cl
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x14170a01a: and r15d, 0x4e8f2
    *(bytes<0>*)<sym> = t745;

    // 0x14170a026: cmp rcx, rsi
    *(bytes<0>*)<sym> = t746;

    // 0x14170a02c: or ebx, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x14170a02f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t748;

    // 0x14170a032: adc eax, 0
    *(bytes<0>*)<sym> = t749;

    // 0x14170a035: sub eax, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x14170a037: add eax, 0x27479
    *(bytes<0>*)<sym> = t751;

    // 0x14170a05f: neg eax
    *(bytes<0>*)<sym> = t752;

    // 0x14170a061: add eax, r14d
    *(bytes<0>*)<sym> = t753;

    // 0x14170a064: add eax, 0x12b60f
    *(bytes<0>*)<sym> = t754;

    // 0x14170a06e: and eax, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x14170a073: cmp eax, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x14170a079: add r9d, r12d
    *(bytes<0>*)<sym> = t757;

    // 0x14170a086: cmp r10d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x14170a095: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v6117;

    // 0x14170a0a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t759;
    *(uint8_t*)0x7fff001fee1e = t760;
    *(uint8_t*)0x7fff001fee1d = t761;
    *(uint8_t*)0x7fff001fee1c = t762;
    *(uint8_t*)0x7fff001fee1b = t763;
    *(uint8_t*)0x7fff001fee1a = t764;
    *(uint8_t*)0x7fff001fee19 = t765;
    *(uint64_t*)0x7fff001fee18 = v6132;

    // 0x14170a0b2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t766;
    *(uint8_t*)0x7fff001fee16 = t767;
    *(uint8_t*)0x7fff001fee15 = t768;
    *(uint8_t*)0x7fff001fee14 = t769;
    *(uint8_t*)0x7fff001fee13 = t770;
    *(uint8_t*)0x7fff001fee12 = t771;
    *(uint8_t*)0x7fff001fee11 = t772;
    *(uint64_t*)0x7fff001fee10 = v6145;

    // 0x14170a0cb: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6162;

    // 0x14170a0cf: sub r9d, r13d
    *(bytes<0>*)<sym> = t773;

    // 0x14170a0d7: or r11d, eax
    *(bytes<0>*)<sym> = t774;

    // 0x14170a0dd: add r9d, 0x36d1
    *(bytes<0>*)<sym> = t775;

    // 0x14170a0e7: sub r9d, r8d
    *(bytes<0>*)<sym> = t776;

    // 0x14170a0ea: sub r9d, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x14170a0fc: and ebx, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x14170a0fe: and edx, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x14170a100: and esi, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x14170a105: cmp edx, eax
    *(bytes<0>*)<sym> = t781;

    // 0x14170a10d: cmp ebx, 0x1fe92e
    *(bytes<0>*)<sym> = t782;

    // 0x14170a116: mov eax, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x14170a118: and eax, r12d
    *(bytes<0>*)<sym> = t784;

    // 0x14170a11b: or eax, r10d
    *(bytes<0>*)<sym> = t785;

    // 0x14170a11e: add r11d, r8d
    *(bytes<0>*)<sym> = t786;

    // 0x14170a121: neg r11d
    *(bytes<0>*)<sym> = t787;

    // 0x14170a127: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t788;

    // 0x14170a132: mov r11d, r13d
    *(bytes<0>*)<sym> = t789;

    // 0x14170a135: and r11d, r8d
    *(bytes<0>*)<sym> = t790;

    // 0x14170a13a: cmp esi, edx
    *(bytes<0>*)<sym> = t791;

    // 0x14170a14c: or r11d, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x14170a156: add esi, eax
    *(bytes<0>*)<sym> = t793;

    // 0x14170a158: sub eax, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x14170a16f: and edx, ecx
    *(bytes<0>*)<sym> = t795;

    // 0x14170a173: and eax, ecx
    *(bytes<0>*)<sym> = t796;

    // 0x14170a17b: cmp eax, 0x10e40b
    *(bytes<0>*)<sym> = t797;

    // 0x14170a18c: add esi, r10d
    *(bytes<0>*)<sym> = t798;

    // 0x14170a18f: and esi, r12d
    *(bytes<0>*)<sym> = t799;

    // 0x14170a192: cmp edx, esi
    *(bytes<0>*)<sym> = t800;

    // 0x14170a1a1: sub edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t801;

    // 0x14170a1a7: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t802;

    // 0x14170a1ad: sub edx, r11d
    *(bytes<0>*)<sym> = t803;

    // 0x14170a1b0: and edx, r12d
    *(bytes<0>*)<sym> = t804;

    // 0x14170a1b3: cmp edx, r10d
    *(bytes<0>*)<sym> = t805;

    // 0x14170a1bd: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v6576;

    // 0x14170a1c0: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v6023;

    // 0x14170a1cd: movzx eax, dl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x14170a246: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t822;
    *(uint8_t*)0x7fff001fee76 = t823;
    *(uint8_t*)0x7fff001fee75 = t824;
    *(uint8_t*)0x7fff001fee74 = t825;
    *(uint8_t*)0x7fff001fee73 = t826;
    *(uint8_t*)0x7fff001fee72 = t827;
    *(uint8_t*)0x7fff001fee71 = t828;
    *(uint64_t*)0x7fff001fee70 = v6759;

    // 0x14170a251: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t829;
    *(uint8_t*)0x7fff001fef2e = t830;
    *(uint8_t*)0x7fff001fef2d = t831;
    *(uint8_t*)0x7fff001fef2c = t832;
    *(uint8_t*)0x7fff001fef2b = t833;
    *(uint8_t*)0x7fff001fef2a = t834;
    *(uint8_t*)0x7fff001fef29 = t835;
    *(uint64_t*)0x7fff001fef28 = v6778;

    // 0x14170a25b: mov qword ptr [r14 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t836;
    *(uint8_t*)0x7fff001fef66 = t837;
    *(uint8_t*)0x7fff001fef65 = t838;
    *(uint8_t*)0x7fff001fef64 = t839;
    *(uint8_t*)0x7fff001fef63 = t840;
    *(uint8_t*)0x7fff001fef62 = t841;
    *(uint8_t*)0x7fff001fef61 = t842;
    *(uint64_t*)0x7fff001fef60 = v6791;

    // 0x14170a268: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v6818;

    // 0x14170a2c7: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t850;
    *(uint8_t*)0x7fff001fefde = t851;
    *(uint8_t*)0x7fff001fefdd = t852;
    *(uint8_t*)0x7fff001fefdc = t853;
    *(uint8_t*)0x7fff001fefdb = t854;
    *(uint8_t*)0x7fff001fefda = t855;
    *(uint8_t*)0x7fff001fefd9 = t856;
    *(uint64_t*)0x7fff001fefd8 = v6913;

    // 0x14170a301: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t857;
    *(uint8_t*)0x7fff001fefe6 = t858;
    *(uint8_t*)0x7fff001fefe5 = t859;
    *(uint8_t*)0x7fff001fefe4 = t860;
    *(uint8_t*)0x7fff001fefe3 = t861;
    *(uint8_t*)0x7fff001fefe2 = t862;
    *(uint8_t*)0x7fff001fefe1 = t863;
    *(uint64_t*)0x7fff001fefe0 = v6968;

    // 0x1403dcd96: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1403dcd9b;

    // 0x1403dcda3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1403dcda7;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t864;
    *(uint8_t*)0x7fff001feff6 = t865;
    *(uint8_t*)0x7fff001feff5 = t866;
    *(uint8_t*)0x7fff001feff4 = t867;
    *(uint8_t*)0x7fff001feff3 = t868;
    *(uint8_t*)0x7fff001feff2 = t869;
    *(uint8_t*)0x7fff001feff1 = t870;
    *(uint64_t*)0x7fff001feff0 = v7203;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t871;
    *(uint8_t*)0x7fff001fefee = t872;
    *(uint8_t*)0x7fff001fefed = t873;
    *(uint8_t*)0x7fff001fefec = t874;
    *(uint8_t*)0x7fff001fefeb = t875;
    *(uint8_t*)0x7fff001fefea = t876;
    *(uint8_t*)0x7fff001fefe9 = t877;
    *(uint64_t*)0x7fff001fefe8 = v7233;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x29e77de976a6dee8: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t878;
    *(uint8_t*)0x10de4269b0f2feda = t878;

    // 0x29e77de976a6deea: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t879;
    *(uint8_t*)0x10de4269b0f2feda = t879;

    // 0x29e77de976a6deec: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t880;
    *(uint8_t*)0x10de4269b0f2feda = t880;

    // 0x29e77de976a6deee: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t881;
    *(uint8_t*)0x10de4269b0f2feda = t881;

    // 0x29e77de976a6def0: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t882;
    *(uint8_t*)0x10de4269b0f2feda = t882;

    // 0x29e77de976a6def2: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t883;
    *(uint8_t*)0x10de4269b0f2feda = t883;

    // 0x29e77de976a6def4: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t884;
    *(uint8_t*)0x10de4269b0f2feda = t884;

    // 0x29e77de976a6def6: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t885;
    *(uint8_t*)0x10de4269b0f2feda = t885;

    // 0x29e77de976a6def8: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t886;
    *(uint8_t*)0x10de4269b0f2feda = t886;

    // 0x29e77de976a6defa: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t887;
    *(uint8_t*)0x10de4269b0f2feda = t887;

    // 0x29e77de976a6defc: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t888;
    *(uint8_t*)0x10de4269b0f2feda = t888;

    // 0x29e77de976a6defe: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t889;
    *(uint8_t*)0x10de4269b0f2feda = t889;

    // 0x29e77de976a6df00: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t890;
    *(uint8_t*)0x10de4269b0f2feda = t890;

    // 0x29e77de976a6df02: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t891;
    *(uint8_t*)0x10de4269b0f2feda = t891;

    // 0x29e77de976a6df04: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t892;
    *(uint8_t*)0x10de4269b0f2feda = t892;

    // 0x29e77de976a6df06: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t893;
    *(uint8_t*)0x10de4269b0f2feda = t893;

    // 0x29e77de976a6df08: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t894;
    *(uint8_t*)0x10de4269b0f2feda = t894;

    // 0x29e77de976a6df0a: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t895;
    *(uint8_t*)0x10de4269b0f2feda = t895;

    // 0x29e77de976a6df0c: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t896;
    *(uint8_t*)0x10de4269b0f2feda = t896;

    // 0x29e77de976a6df0e: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t897;
    *(uint8_t*)0x10de4269b0f2feda = t897;

    // 0x29e77de976a6df10: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t898;
    *(uint8_t*)0x10de4269b0f2feda = t898;

    // 0x29e77de976a6df12: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t899;
    *(uint8_t*)0x10de4269b0f2feda = t899;

    // 0x29e77de976a6df14: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t900;
    *(uint8_t*)0x10de4269b0f2feda = t900;

    // 0x29e77de976a6df16: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t901;
    *(uint8_t*)0x10de4269b0f2feda = t901;

    // 0x29e77de976a6df18: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t902;
    *(uint8_t*)0x10de4269b0f2feda = t902;

    // 0x29e77de976a6df1a: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t903;
    *(uint8_t*)0x10de4269b0f2feda = t903;

    // 0x29e77de976a6df1c: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t904;
    *(uint8_t*)0x10de4269b0f2feda = t904;

    // 0x29e77de976a6df1e: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t905;
    *(uint8_t*)0x10de4269b0f2feda = t905;

    // 0x29e77de976a6df20: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t906;
    *(uint8_t*)0x10de4269b0f2feda = t906;

    // 0x29e77de976a6df22: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t907;
    *(uint8_t*)0x10de4269b0f2feda = t907;

    // 0x29e77de976a6df24: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t908;
    *(uint8_t*)0x10de4269b0f2feda = t908;

    // 0x29e77de976a6df26: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t909;
    *(uint8_t*)0x10de4269b0f2feda = t909;

    // 0x29e77de976a6df28: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t910;
    *(uint8_t*)0x10de4269b0f2feda = t910;

    // 0x29e77de976a6df2a: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t911;
    *(uint8_t*)0x10de4269b0f2feda = t911;

    // 0x29e77de976a6df2c: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t912;
    *(uint8_t*)0x10de4269b0f2feda = t912;

    // 0x29e77de976a6df2e: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t913;
    *(uint8_t*)0x10de4269b0f2feda = t913;

    // 0x29e77de976a6df30: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t914;
    *(uint8_t*)0x10de4269b0f2feda = t914;

    // 0x29e77de976a6df32: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t915;
    *(uint8_t*)0x10de4269b0f2feda = t915;

    // 0x29e77de976a6df34: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t916;
    *(uint8_t*)0x10de4269b0f2feda = t916;

    // 0x29e77de976a6df36: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t917;
    *(uint8_t*)0x10de4269b0f2feda = t917;

    // 0x29e77de976a6df38: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t918;
    *(uint8_t*)0x10de4269b0f2feda = t918;

    // 0x29e77de976a6df3a: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t919;
    *(uint8_t*)0x10de4269b0f2feda = t919;

    // 0x29e77de976a6df3c: add byte ptr [rax], al
    *(uint8_t*)0x10de4269b0f2feda = t920;
    *(uint8_t*)0x10de4269b0f2feda = t920;
```
