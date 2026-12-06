# Devirtualized pseudocode — chain bdll_1803e94da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e94da` |
| seed | `0xe01eb2506cd9d0a` |
| insns_emulated | `3652` |
| expected_insns | `991` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x415f93bcff9298e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 931 |
| raw mem_writes | 6377 |
| stmts after lifting | 2194 |
| constant-only writes before fold | 917 |
| constant-only writes after fold  | 917 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 434 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x415f93bcff928493
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x415f93bcff9298e3
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (0x60 + v2805)
    t3 = (v2818 & v2807)
    t4 = (v2827 >> 0x24)
    t5 = zext<?>(v2857)
    t6 = (v2858 << 0x24)
    t7 = (v2868 | v2820)
    t8 = (v2988 - v2875)
    t9 = (v3002 ^ v3000)
   t10 = (v3004 * v3000)
   t11 = (v3015 >> 0x3c)
   t12 = (v3024 >> 0x20)
   t13 = (v3026 >> (zext<64>(extract<7:0>(v3017)) & 0x3f))
   t14 = (v3033 ^ v3011)
   t15 = (v3057 * v3000)
   t16 = (v3070 ^ v3068)
   t17 = (v3072 * v3068)
   t18 = (v3083 >> 0x3c)
   t19 = (v3092 >> 0x20)
   t20 = (v3094 >> (zext<64>(extract<7:0>(v3085)) & 0x3f))
   t21 = (v3101 ^ v3079)
   t22 = (v3108 * v3068)
   t23 = (v3064 ^ v3115)
   t24 = (v3128 ^ v3119)
   t25 = (v3139 ^ v3137)
   t26 = (v3141 * v3137)
   t27 = (v3152 >> 0x3c)
   t28 = (v3161 >> 0x20)
   t29 = (v3163 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t30 = (v3170 ^ v3148)
   t31 = (v3177 * v3137)
   t32 = (v3184 ^ v3126)
   t33 = (v2792 ^ v3208)
   t34 = (v3210 * v3208)
   t35 = (v3221 >> 0x3c)
   t36 = (v3230 >> 0x20)
   t37 = (v3232 >> (zext<64>(extract<7:0>(v3223)) & 0x3f))
   t38 = (v3246 ^ v3188)
   t39 = (v3239 ^ v3217)
   t40 = (v3255 * v3208)
   t41 = (v3262 ^ v3195)
   t42 = (v3273 ^ v3266)
   t43 = (v3248 | v3130)
   t44 = (v3573 | v3275)
   t45 = concat(0x0, ((v3599 == 1) ? 0x1 : 0x0))
   t46 = (v3682 ^ v3680)
   t47 = (v3684 * v3680)
   t48 = (v3695 >> 0x3c)
   t49 = (v3704 >> 0x20)
   t50 = (v3706 >> (zext<64>(extract<7:0>(v3697)) & 0x3f))
   t51 = (v3722 ^ v3720)
   t52 = (v3724 * v3720)
   t53 = (v3735 >> 0x3c)
   t54 = (v3744 >> 0x20)
   t55 = (v3746 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t56 = (v3713 ^ v3691)
   t57 = (v3760 * v3680)
   t58 = (v3753 ^ v3731)
   t59 = (v3771 * v3720)
   t60 = (v3767 ^ v3778)
   t61 = (v3791 ^ v3782)
   t62 = (v3802 ^ v3800)
   t63 = (v3815 * v3800)
   t64 = (v3826 >> 0x3c)
   t65 = (v3835 >> 0x20)
   t66 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t67 = (v3844 ^ v3822)
   t68 = (v3851 * v3800)
   t69 = (v3858 ^ v3789)
   t70 = (v3880 ^ v3862)
   t71 = (v3882 | v3793)
   t72 = concat(extract<63:8>(v3793), ((v3903 == 1) ? 0x1 : 0x0))
   t73 = (v3909 ^ v3907)
   t74 = (v3911 * v3907)
   t75 = (v3922 >> 0x3c)
   t76 = (v3931 >> 0x20)
   t77 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t78 = (v3940 ^ v3918)
   t79 = (v3947 * v3907)
   t80 = concat(extract<63:8>(v3793), 0x0)
   t81 = (v3954 ^ v3789)
   t82 = concat(0x0, ((v3980 == 1) ? 0x1 : 0x0))
   t83 = (v4077 ^ v4075)
   t84 = (v4079 * v4075)
   t85 = (v4090 >> 0x3c)
   t86 = (v4099 >> 0x20)
   t87 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t88 = (v4108 ^ v4086)
   t89 = (v4127 * v4075)
   t90 = (v4140 ^ v4138)
   t91 = (v4142 * v4138)
   t92 = (v4153 >> 0x3c)
   t93 = (v4162 >> 0x20)
   t94 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t95 = (v4171 ^ v4149)
   t96 = (v4178 * v4138)
   t97 = (v4134 ^ v4185)
   t98 = (v4198 ^ v4196)
   t99 = (v4200 * v4196)
  t100 = (v4211 >> 0x3c)
  t101 = (v4220 >> 0x20)
  t102 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
  t103 = (v4236 + v4189)
  t104 = (v4229 ^ v4207)
  t105 = (v4246 * v4196)
  t106 = (v4253 ^ v4185)
  t107 = (v4264 ^ v4257)
  t108 = (v4290 ^ v4288)
  t109 = (v4292 * v4288)
  t110 = (v4303 >> 0x3c)
  t111 = (v4312 >> 0x20)
  t112 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
  t113 = (v4321 ^ v4299)
  t114 = (v4328 * v4288)
  t115 = (v4335 ^ v4185)
  t116 = (v4346 ^ v4339)
  t117 = (v4348 | v4266)
  t118 = concat(0x0, ((v4367 == 1) ? 0x1 : 0x0))
  t119 = (v4373 ^ v4371)
  t120 = (v4375 * v4371)
  t121 = (v4386 >> 0x3c)
  t122 = (v4395 >> 0x20)
  t123 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
  t124 = (v4404 ^ v4382)
  t125 = (v4411 * v4371)
  t126 = (v4418 ^ v4185)
  t127 = concat(0x0, ((v4437 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v4443)
  t129 = (v4444 * v4238)
  t130 = (v4459 ^ v4457)
  t131 = (v4461 * v4457)
  t132 = (v4472 >> 0x3c)
  t133 = (v4481 >> 0x20)
  t134 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
  t135 = zext<?>(v4521)
  t136 = (v4490 ^ v4468)
  t137 = (v4540 * v4457)
  t138 = (v4547 ^ v3126)
  t139 = (v4584 - v4455)
  t140 = (v4597 + 0xad51)
  t141 = (v4455 + v4613)
  t142 = (v4619 - v4617)
  t143 = (v4629 + v4621)
  t144 = (v4631 * v4522)
  t145 = concat(extract<63:8>(v4558), 0x1)
  t146 = zext<?>(v4645)
  t147 = concat(extract<63:8>(v4646), 0x1)
  t148 = (v4617 + v4639)
  t149 = (v4663 - v4655)
  t150 = zext<?>(v4755)
  t151 = concat(extract<63:8>(v4771), 0x0)
  t152 = (v4884 - v4655)
  t153 = (v4886 - v4675)
  t154 = (v4902 + v4894)
  t155 = (v4914 ^ v4912)
  t156 = (v4916 * v4912)
  t157 = (v4927 >> 0x3c)
  t158 = (v4936 >> 0x20)
  t159 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t160 = (v4958 - v4655)
  t161 = (v4960 - v4956)
  t162 = (v4945 ^ v4923)
  t163 = (v4976 * v4912)
  t164 = (v4983 ^ v3789)
  t165 = (v4987 - v4655)
  t166 = (v5005 - v4675)
  t167 = (v5041 + v5033)
  t168 = (v5053 + v5051)
  t169 = (v4613 + v5055)
  t170 = (v5074 + v4639)
  t171 = (v5082 + v4956)
  t172 = (v5106 + v5098)
  t173 = (v4073 - v5143)
  t174 = (v5158 + v5150)
  t175 = concat(extract<63:8>(v5051), 0x0)
  t176 = concat(0x0, ((v3599 == 0) ? 0x1 : 0x0))
  t177 = concat(0x0, (((v3599 == 0) ? 0x1 : 0x0) & 0x64))
  t178 = zext<?>(v5207)
  t179 = (v5214 | v5199)
  t180 = (v5160 * v5221)
  t181 = (v5230 + v5238)
  t182 = (v5261 & v4701)
  t183 = (v5263 + v5263)
  t184 = (v4701 + v5278)
  t185 = (v5280 - v5270)
  t186 = (v5282 & v5292)
  t187 = (v5301 >> 0x24)
  t188 = (v4701 >> 0x23)
  t189 = zext<?>(v5317)
  t190 = zext<?>(v5333)
  t191 = (v5284 & v5292)
  t192 = zext<?>(v5357)
  t193 = zext<?>(v5366)
  t194 = (v5367 << 0x24)
  t195 = (v5342 - v5382)
  t196 = (v5384 + v5375)
  t197 = (v5400 | v4571)
  t198 = (v5402 * v5392)
  t199 = (v5413 - v5382)
  t200 = (v5415 - v5409)
  t201 = (v5409 + v5444)
  t202 = (v5423 - v5444)
  t203 = (v5464 + v5448)
  t204 = -(v5448)
  t205 = (v5525 * v5527)
  t206 = (v5208 | v4673)
  t207 = (v5543 * v5535)
  t208 = (v5554 - v5550)
  t209 = (v5535 - v5550)
  t210 = (0x50 + v5629)
  t211 = (v5631 & v5292)
  t212 = zext<?>(v5650)
  t213 = (v5651 << 0x24)
  t214 = (v5659 | v5633)
  t215 = (v5673 - v5666)
  t216 = (v5675 * v5221)
  t217 = (v5683 + v5666)
  t218 = (v5818 >> 0x19)
  t219 = zext<?>(v5829)
  t220 = zext<?>(v5832)
  t221 = zext<?>(v5881)
  t222 = (v5893 << 0x19)
  t223 = zext<?>(v5910)
  t224 = zext<?>(v5913)
  t225 = (v5914 | v5903)
  t226 = zext<?>(v5928)
  t227 = zext<?>(v5936)
  t228 = (v5816 >> 0x32)
  t229 = concat(0x0, extract<15:0>(v5944))
  t230 = zext<?>(v5999)
  t231 = (v6000 << 0x32)
  t232 = zext<?>(v6015)
  t233 = zext<?>(v6018)
  t234 = zext<?>(v6026)
  t235 = (v5921 & v6035)
  t236 = (v6037 | v6008)
  t237 = (v6051 & v6044)
  t238 = (v6044 >> 0x23)
  t239 = zext<?>(v6067)
  t240 = (v6060 * v6072)
  t241 = extract<127:64>((zext<?>(v6060) * 0x42a9008800000000))
  t242 = (v6085 * v6083)
  t243 = extract<127:64>((zext<?>(v6085) * 0xc74be00668552011))
  t244 = zext<?>(v6092)
  t245 = zext<?>(v6101)
  t246 = (v6087 + v6079)
  t247 = zext<?>(v6118)
  t248 = zext<?>(v6127)
  t249 = zext<?>(v6130)
  t250 = zext<?>(v6138)
  t251 = zext<?>(v6141)
  t252 = zext<?>(v6149)
  t253 = zext<?>(v6158)
  t254 = zext<?>(v6161)
  t255 = zext<?>(v6169)
  t256 = zext<?>(v6178)
  t257 = zext<?>(v6181)
  t258 = zext<?>(v6190)
  t259 = (v6198 >> 0x19)
  t260 = zext<?>(v6207)
  t261 = zext<?>(v6210)
  t262 = (v6218 >> 0x18)
  t263 = zext<?>(v6227)
  t264 = concat(0x0, (((~(v6244) & ~(v6248)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v6260)
  t266 = zext<?>(v6271)
  t267 = zext<?>(v6280)
  t268 = (v6281 << 0x19)
  t269 = (v6291 | v6191)
  t270 = zext<?>(v6305)
  t271 = (v6313 >> 0x32)
  t272 = zext<?>(v6322)
  t273 = zext<?>(v6330)
  t274 = zext<?>(v6338)
  t275 = (v6110 >> 0x31)
  t276 = zext<?>(v6353)
  t277 = zext<?>(v6361)
  t278 = zext<?>(v6370)
  t279 = concat(0x0, ((v6391 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v6395)
  t281 = concat(0x0, (((~(v6412) & ~(v6416)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v6420)
  t283 = zext<?>(v6428)
  t284 = concat(extract<63:16>(v6323), (extract<15:0>(v6322) + zext<?>(v6439)))
  t285 = zext<?>(v6453)
  t286 = (v6298 & v6035)
  t287 = zext<?>(v6469)
  t288 = (v6470 << 0x32)
  t289 = (v6485 + v6478)
  t290 = -(v6542)
  t291 = (v6637 >> 0x1b)
  t292 = zext<?>(v6689)
  t293 = (v6701 << 0x1b)
  t294 = zext<?>(v6720)
  t295 = zext<?>(v6723)
  t296 = (v6724 | v6711)
  t297 = zext<?>(v6747)
  t298 = zext<?>(v6755)
  t299 = (v6718 >> 0x36)
  t300 = concat(0x0, (extract<15:0>(v6763) + zext<?>(v6804)))
  t301 = zext<?>(v6818)
  t302 = (v6827 << 0x36)
  t303 = (v6731 & v6836)
  t304 = (v6838 | v6829)
  t305 = (v6854 & v6852)
  t306 = (v6845 >> 0x1d)
  t307 = (v6863 & v6852)
  t308 = (v6870 * 0x1818e353)
  t309 = (v6877 << 0x1d)
  t310 = (v6856 * 0x1818e353)
  t311 = (v6892 + v6899)
  t312 = (v6856 * 0x1210b6a)
  t313 = (v6926 << 0x1d)
  t314 = (v6928 + v6914)
  t315 = (v6914 & v6943)
  t316 = (v6943 & v6935)
  t317 = zext<?>(v6959)
  t318 = zext<?>(v6964)
  t319 = zext<?>(v6974)
  t320 = zext<?>(v6977)
  t321 = zext<?>(v6985)
  t322 = zext<?>(v6994)
  t323 = zext<?>(v7003)
  t324 = zext<?>(v7011)
  t325 = zext<?>(v7020)
  t326 = zext<?>(v7023)
  t327 = zext<?>(v7032)
  t328 = (v7040 >> 0x1b)
  t329 = zext<?>(v7049)
  t330 = zext<?>(v7054)
  t331 = (v6935 >> 0x1a)
  t332 = zext<?>(v7076)
  t333 = concat(0x0, (((~(v7093) & ~(v7097)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v7109)
  t335 = zext<?>(v7120)
  t336 = zext<?>(v7129)
  t337 = (v7130 << 0x1b)
  t338 = (v7033 | v7140)
  t339 = zext<?>(v7156)
  t340 = zext<?>(v7164)
  t341 = zext<?>(v7172)
  t342 = zext<?>(v7177)
  t343 = zext<?>(v7185)
  t344 = zext<?>(v7193)
  t345 = zext<?>(v7198)
  t346 = zext<?>(v7207)
  t347 = zext<?>(v7212)
  t348 = (v6922 >> 0x1d)
  t349 = zext<?>(v7228)
  t350 = (v7237 >> 0x1d)
  t351 = zext<?>(v7246)
  t352 = (v7255 >> 0x36)
  t353 = concat(0x0, (((~(v7273) & ~(v7277)) == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v7289)
  t355 = (v6952 >> 0x35)
  t356 = zext<?>(v7307)
  t357 = zext<?>(v7315)
  t358 = zext<?>(v7323)
  t359 = zext<?>(v7331)
  t360 = concat(0x0, (((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0))
  t361 = zext<?>(v7356)
  t362 = zext<?>(v7364)
  t363 = concat(0x0, ((v7385 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v7389)
  t365 = zext<?>(v7397)
  t366 = zext<?>(v7405)
  t367 = zext<?>(v7414)
  t368 = concat(extract<63:16>(v7415), (extract<15:0>(v7414) + zext<?>(v7424)))
  t369 = zext<?>(v7518)
  t370 = (v7147 & v7527)
  t371 = zext<?>(v7544)
  t372 = (v7545 << 0x36)
  t373 = (v7536 + v7553)
  t374 = (v7560 - v6542)
  t375 = (v7628 + v4551)
  t376 = (v7636 * v7652)
  t377 = (v7644 - v7654)
  t378 = (v7668 + v7666)
  t379 = (v7654 + v7609)
  t380 = (v7700 - v7692)
  t381 = (v7710 + v7692)
  t382 = (v7745 - v4455)
  t383 = (v7747 - v7755)
  t384 = (v7767 + v7765)
  t385 = (v7777 + v7755)
  t386 = (v7787 + v7779)
  t387 = (v7836 * v7652)
  t388 = (v7830 - v7844)
  t389 = (v7856 + v7848)
  t390 = (v7848 - v7866)
  t391 = (v7878 + v7870)
  t392 = (v7900 + v7892)
  t393 = (v7924 + v7922)
  t394 = (v7938 + v7844)
  t395 = (v7946 + v7866)
  t396 = (v7986 + v7978)
  t397 = (v7988 + v7432)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2056)
  t413 = extract<55:48>(v2056)
  t414 = extract<47:40>(v2056)
  t415 = extract<39:32>(v2056)
  t416 = extract<31:24>(v2056)
  t417 = extract<23:16>(v2056)
  t418 = extract<15:8>(v2056)
  t419 = extract<63:56>(v2048)
  t420 = extract<55:48>(v2048)
  t421 = extract<47:40>(v2048)
  t422 = extract<39:32>(v2048)
  t423 = extract<31:24>(v2048)
  t424 = extract<23:16>(v2048)
  t425 = extract<15:8>(v2048)
  t426 = extract<63:56>(v2049)
  t427 = extract<55:48>(v2049)
  t428 = extract<47:40>(v2049)
  t429 = extract<39:32>(v2049)
  t430 = extract<31:24>(v2049)
  t431 = extract<23:16>(v2049)
  t432 = extract<15:8>(v2049)
  t433 = extract<63:56>(v2055)
  t434 = extract<55:48>(v2055)
  t435 = extract<47:40>(v2055)
  t436 = extract<39:32>(v2055)
  t437 = extract<31:24>(v2055)
  t438 = extract<23:16>(v2055)
  t439 = extract<15:8>(v2055)
  t440 = extract<63:56>(v2054)
  t441 = extract<55:48>(v2054)
  t442 = extract<47:40>(v2054)
  t443 = extract<39:32>(v2054)
  t444 = extract<31:24>(v2054)
  t445 = extract<23:16>(v2054)
  t446 = extract<15:8>(v2054)
  t447 = extract<63:56>(v2051)
  t448 = extract<55:48>(v2051)
  t449 = extract<47:40>(v2051)
  t450 = extract<39:32>(v2051)
  t451 = extract<31:24>(v2051)
  t452 = extract<23:16>(v2051)
  t453 = extract<15:8>(v2051)
  t454 = extract<63:56>(v2247)
  t455 = extract<55:48>(v2247)
  t456 = extract<47:40>(v2247)
  t457 = extract<39:32>(v2247)
  t458 = extract<31:24>(v2247)
  t459 = extract<23:16>(v2247)
  t460 = extract<15:8>(v2247)
  t461 = extract<63:56>(v2058)
  t462 = extract<55:48>(v2058)
  t463 = extract<47:40>(v2058)
  t464 = extract<39:32>(v2058)
  t465 = extract<31:24>(v2058)
  t466 = extract<23:16>(v2058)
  t467 = extract<15:8>(v2058)
  t468 = extract<63:56>(v2053)
  t469 = extract<55:48>(v2053)
  t470 = extract<47:40>(v2053)
  t471 = extract<39:32>(v2053)
  t472 = extract<31:24>(v2053)
  t473 = extract<23:16>(v2053)
  t474 = extract<15:8>(v2053)
  t475 = extract<63:56>(v2057)
  t476 = extract<55:48>(v2057)
  t477 = extract<47:40>(v2057)
  t478 = extract<39:32>(v2057)
  t479 = extract<31:24>(v2057)
  t480 = extract<23:16>(v2057)
  t481 = extract<15:8>(v2057)
  t482 = extract<63:56>(v2792)
  t483 = extract<55:48>(v2792)
  t484 = extract<47:40>(v2792)
  t485 = extract<39:32>(v2792)
  t486 = extract<31:24>(v2792)
  t487 = extract<23:16>(v2792)
  t488 = extract<15:8>(v2792)
  t489 = extract<63:56>(v2831)
  t490 = extract<55:48>(v2831)
  t491 = extract<47:40>(v2831)
  t492 = extract<39:32>(v2831)
  t493 = extract<31:24>(v2831)
  t494 = extract<23:16>(v2831)
  t495 = extract<15:8>(v2831)
  t496 = (v2820 - v2811)
  t497 = (extract<31:0>(v2831) + zext<?>(v2851))
  t498 = extract<63:56>(v2875)
  t499 = extract<55:48>(v2875)
  t500 = extract<47:40>(v2875)
  t501 = extract<39:32>(v2875)
  t502 = extract<31:24>(v2875)
  t503 = extract<23:16>(v2875)
  t504 = extract<15:8>(v2875)
  t505 = extract<63:56>(v3042)
  t506 = extract<55:48>(v3042)
  t507 = extract<47:40>(v3042)
  t508 = extract<39:32>(v3042)
  t509 = extract<31:24>(v3042)
  t510 = extract<23:16>(v3042)
  t511 = extract<15:8>(v3042)
  t512 = extract<63:56>(v3126)
  t513 = extract<55:48>(v3126)
  t514 = extract<47:40>(v3126)
  t515 = extract<39:32>(v3126)
  t516 = extract<31:24>(v3126)
  t517 = extract<23:16>(v3126)
  t518 = extract<15:8>(v3126)
  t519 = extract<63:56>(v2829)
  t520 = extract<55:48>(v2829)
  t521 = extract<47:40>(v2829)
  t522 = extract<39:32>(v2829)
  t523 = extract<31:24>(v2829)
  t524 = extract<23:16>(v2829)
  t525 = extract<15:8>(v2829)
  t526 = extract<63:56>(v3789)
  t527 = extract<55:48>(v3789)
  t528 = extract<47:40>(v3789)
  t529 = extract<39:32>(v3789)
  t530 = extract<31:24>(v3789)
  t531 = extract<23:16>(v3789)
  t532 = extract<15:8>(v3789)
  t533 = (v3965 - v3972)
  t534 = (v4422 - v4429)
  t535 = (extract<31:0>(v4441) & extract<31:0>(v4369))
  t536 = (extract<31:0>(v4519) & 0x1)
  t537 = extract<63:56>(v4522)
  t538 = extract<55:48>(v4522)
  t539 = extract<47:40>(v4522)
  t540 = extract<39:32>(v4522)
  t541 = extract<31:24>(v4521)
  t542 = extract<23:16>(v4521)
  t543 = extract<15:8>(v4521)
  t544 = extract<63:56>(v4551)
  t545 = extract<55:48>(v4551)
  t546 = extract<47:40>(v4551)
  t547 = extract<39:32>(v4551)
  t548 = extract<31:24>(v4551)
  t549 = extract<23:16>(v4551)
  t550 = extract<15:8>(v4551)
  t551 = extract<63:56>(v4455)
  t552 = extract<55:48>(v4455)
  t553 = extract<47:40>(v4455)
  t554 = extract<39:32>(v4455)
  t555 = extract<31:24>(v4455)
  t556 = extract<23:16>(v4455)
  t557 = extract<15:8>(v4455)
  t558 = extract<31:0>(v4643)
  t559 = extract<63:56>(v4716)
  t560 = extract<55:48>(v4716)
  t561 = extract<47:40>(v4716)
  t562 = extract<39:32>(v4716)
  t563 = extract<31:24>(v4716)
  t564 = extract<23:16>(v4716)
  t565 = extract<15:8>(v4716)
  t566 = extract<63:56>(v4729)
  t567 = extract<55:48>(v4729)
  t568 = extract<47:40>(v4729)
  t569 = extract<39:32>(v4729)
  t570 = extract<31:24>(v4729)
  t571 = extract<23:16>(v4729)
  t572 = extract<15:8>(v4729)
  t573 = extract<63:56>(v4742)
  t574 = extract<55:48>(v4742)
  t575 = extract<47:40>(v4742)
  t576 = extract<39:32>(v4742)
  t577 = extract<31:24>(v4742)
  t578 = extract<23:16>(v4742)
  t579 = extract<15:8>(v4742)
  t580 = extract<31:0>(v2057)
  t581 = extract<63:56>(v4756)
  t582 = extract<55:48>(v4756)
  t583 = extract<47:40>(v4756)
  t584 = extract<39:32>(v4756)
  t585 = extract<63:56>(v4987)
  t586 = extract<55:48>(v4987)
  t587 = extract<47:40>(v4987)
  t588 = extract<39:32>(v4987)
  t589 = extract<31:24>(v4987)
  t590 = extract<23:16>(v4987)
  t591 = extract<15:8>(v4987)
  t592 = extract<63:56>(v5055)
  t593 = extract<55:48>(v5055)
  t594 = extract<47:40>(v5055)
  t595 = extract<39:32>(v5055)
  t596 = extract<31:24>(v5055)
  t597 = extract<23:16>(v5055)
  t598 = extract<15:8>(v5055)
  t599 = extract<63:56>(v5120)
  t600 = extract<55:48>(v5120)
  t601 = extract<47:40>(v5120)
  t602 = extract<39:32>(v5120)
  t603 = extract<31:24>(v5120)
  t604 = extract<23:16>(v5120)
  t605 = extract<15:8>(v5120)
  t606 = (((v3599 == 0) ? 0x1 : 0x0) & 0x64)
  t607 = zext<?>(v5206)
  t608 = extract<63:56>(v5242)
  t609 = extract<55:48>(v5242)
  t610 = extract<47:40>(v5242)
  t611 = extract<39:32>(v5242)
  t612 = extract<31:24>(v5242)
  t613 = extract<23:16>(v5242)
  t614 = extract<15:8>(v5242)
  t615 = (extract<31:0>(v5310) & 0xa0c54eb)
  t616 = (v5294 - v5278)
  t617 = (extract<31:0>(v5303) + zext<?>(v5327))
  t618 = (v5294 - v5342)
  t619 = (v5333 - (v5317 + zext<?>(v5351)))
  t620 = (v5357 + 0xd062a75)
  t621 = extract<63:56>(v5506)
  t622 = extract<55:48>(v5506)
  t623 = extract<47:40>(v5506)
  t624 = extract<39:32>(v5506)
  t625 = extract<31:24>(v5506)
  t626 = extract<23:16>(v5506)
  t627 = extract<15:8>(v5506)
  t628 = extract<63:56>(v5610)
  t629 = extract<55:48>(v5610)
  t630 = extract<47:40>(v5610)
  t631 = extract<39:32>(v5610)
  t632 = extract<31:24>(v5610)
  t633 = extract<23:16>(v5610)
  t634 = extract<15:8>(v5610)
  t635 = (v5633 - 0x50)
  t636 = (extract<31:0>(v5648) + zext<?>(v5642))
  t637 = extract<63:56>(v5687)
  t638 = extract<55:48>(v5687)
  t639 = extract<47:40>(v5687)
  t640 = extract<39:32>(v5687)
  t641 = extract<31:24>(v5687)
  t642 = extract<23:16>(v5687)
  t643 = extract<15:8>(v5687)
  t644 = extract<31:0>(v5820)
  t645 = (v5829 & 0x1ffffff)
  t646 = extract<31:0>(v5816)
  t647 = (v5910 & 0x1ffffff)
  t648 = (v5881 & 0x1ffffff)
  t649 = extract<31:0>(v5991)
  t650 = extract<31:0>(v5921)
  t651 = (v6015 << 0x6)
  t652 = (v6018 - extract<31:0>(v5921))
  t653 = (extract<31:0>(v6060) * 0x33)
  t654 = (extract<95:64>((zext<?>(v6060) * 0x42a9008800000000)) + v6067)
  t655 = (extract<95:64>((zext<?>(v6085) * 0xc74be00668552011)) + v6026)
  t656 = ((v6101 + v6092) + zext<?>(v6112))
  t657 = extract<31:0>(v6110)
  t658 = (v6127 & 0x1ffffff)
  t659 = (v6138 & 0x928493)
  t660 = (v6141 + v6141)
  t661 = extract<31:0>((0x1928493 + v6110))
  t662 = (v6158 & 0x1ffffff)
  t663 = -(v6149)
  t664 = extract<31:0>((v6110 + v6170))
  t665 = (v6178 + 0x1928493)
  t666 = (v6181 & 0x1ffffff)
  t667 = extract<31:0>(v6200)
  t668 = (v6207 & 0x1ffffff)
  t669 = (extract<31:0>(v6220) & 0x193bcff)
  t670 = (v6190 - v6161)
  t671 = (v6161 - v6130)
  t672 = ((extract<31:0>(v6200) + 0x1c9de7f) + zext<?>(v6254))
  t673 = (v6260 - v6227)
  t674 = (v6271 - extract<31:0>(v6250))
  t675 = (v6118 << 0xe)
  t676 = (extract<31:0>(v6315) | v6305)
  t677 = (v6280 & 0x1ffffff)
  t678 = (v6260 & 0x1ffffff)
  t679 = (extract<31:0>(v6346) & 0x20af)
  t680 = (v6227 + extract<31:0>(v6250))
  t681 = -(v6361)
  t682 = (v6370 & 0x1ffffff)
  t683 = (extract<31:0>(v6393) & extract<31:0>(v6250))
  t684 = (v6330 - v6338)
  t685 = (extract<31:0>(v6418) | v6395)
  t686 = (v6420 + v6353)
  t687 = (v6338 - v6210)
  t688 = (extract<31:0>(v6445) - v6428)
  t689 = (v6453 + 0x1057)
  t690 = extract<63:56>(v6577)
  t691 = extract<55:48>(v6577)
  t692 = extract<47:40>(v6577)
  t693 = extract<39:32>(v6577)
  t694 = extract<31:24>(v6577)
  t695 = extract<23:16>(v6577)
  t696 = extract<15:8>(v6577)
  t697 = extract<31:0>(v6639)
  t698 = extract<31:0>(v6718)
  t699 = (v6720 & 0x7ffffff)
  t700 = (v6689 & 0x7ffffff)
  t701 = extract<31:0>(v6810)
  t702 = extract<63:56>(v6877)
  t703 = extract<55:48>(v6877)
  t704 = extract<47:40>(v6877)
  t705 = extract<39:32>(v6877)
  t706 = extract<31:24>(v6877)
  t707 = extract<23:16>(v6877)
  t708 = extract<15:8>(v6877)
  t709 = extract<63:56>(v6899)
  t710 = extract<55:48>(v6899)
  t711 = extract<47:40>(v6899)
  t712 = extract<39:32>(v6899)
  t713 = extract<31:24>(v6899)
  t714 = extract<23:16>(v6899)
  t715 = extract<15:8>(v6899)
  t716 = extract<31:0>(v6935)
  t717 = (v6959 & 0x7ffffff)
  t718 = (v6974 & 0x460cb9)
  t719 = (v6977 + v6977)
  t720 = (0x460cb9 + extract<31:0>(v6935))
  t721 = (v6994 & 0x7ffffff)
  t722 = -(v6985)
  t723 = extract<31:0>((v7012 + v6935))
  t724 = (v7020 + 0x460cb9)
  t725 = (v7023 & 0x7ffffff)
  t726 = extract<31:0>(v7042)
  t727 = (v7049 & 0x7ffffff)
  t728 = extract<31:24>(v7054)
  t729 = extract<23:16>(v7054)
  t730 = extract<15:8>(v7054)
  t731 = (extract<31:0>(v7069) & 0x527138c)
  t732 = (v7032 - v7003)
  t733 = (v7003 - v6964)
  t734 = ((extract<31:0>(v7042) + 0x69389c6) + zext<?>(v7103))
  t735 = (v7109 - v7076)
  t736 = (v7120 - extract<31:0>(v7099))
  t737 = (v7129 & 0x7ffffff)
  t738 = (v7109 & 0x7ffffff)
  t739 = (extract<31:0>(v6856) * 0x1fffffea)
  t740 = (v6818 >> 0x4)
  t741 = (v7177 & 0x3f)
  t742 = (v7185 * 0x1818e353)
  t743 = (v7193 + v7172)
  t744 = (extract<31:0>(v6870) * 0x1210b6a)
  t745 = (v7207 + v7198)
  t746 = (extract<31:0>(v7221) + v7212)
  t747 = (extract<31:0>(v7239) + v7228)
  t748 = (v6899 - v6945)
  t749 = (v6952 - v6945)
  t750 = ((extract<31:0>(v7279) + v7246) + zext<?>(v7283))
  t751 = (v7289 << 0x5)
  t752 = (extract<31:0>(v7298) | v7307)
  t753 = (v7289 << 0x4)
  t754 = (v7315 & 0xd3)
  t755 = (v7156 - v7164)
  t756 = (v7076 | extract<31:0>(v7099))
  t757 = -(v7356)
  t758 = (v7364 & 0x7ffffff)
  t759 = (extract<31:0>(v7387) & extract<31:0>(v7099))
  t760 = (v7389 | extract<31:0>(v7354))
  t761 = (v7397 + v7331)
  t762 = (extract<31:0>(v7257) | v7323)
  t763 = (v7164 - v7054)
  t764 = extract<63:56>(v7432)
  t765 = extract<55:48>(v7432)
  t766 = extract<47:40>(v7432)
  t767 = extract<39:32>(v7432)
  t768 = extract<31:24>(v7432)
  t769 = extract<23:16>(v7432)
  t770 = extract<15:8>(v7432)
  t771 = extract<63:56>(v7445)
  t772 = extract<55:48>(v7445)
  t773 = extract<47:40>(v7445)
  t774 = extract<39:32>(v7445)
  t775 = extract<31:24>(v7445)
  t776 = extract<23:16>(v7445)
  t777 = extract<15:8>(v7445)
  t778 = extract<63:56>(v7458)
  t779 = extract<55:48>(v7458)
  t780 = extract<47:40>(v7458)
  t781 = extract<39:32>(v7458)
  t782 = extract<31:24>(v7458)
  t783 = extract<23:16>(v7458)
  t784 = extract<15:8>(v7458)
  t785 = extract<63:56>(v7471)
  t786 = extract<55:48>(v7471)
  t787 = extract<47:40>(v7471)
  t788 = extract<39:32>(v7471)
  t789 = extract<31:24>(v7471)
  t790 = extract<23:16>(v7471)
  t791 = extract<15:8>(v7471)
  t792 = extract<63:56>(v7497)
  t793 = extract<55:48>(v7497)
  t794 = extract<47:40>(v7497)
  t795 = extract<39:32>(v7497)
  t796 = extract<31:24>(v7497)
  t797 = extract<23:16>(v7497)
  t798 = extract<15:8>(v7497)
  t799 = (extract<31:0>(v7510) - v7405)
  t800 = (v7518 + 0x69)
  t801 = extract<63:56>(v7588)
  t802 = extract<55:48>(v7588)
  t803 = extract<47:40>(v7588)
  t804 = extract<39:32>(v7588)
  t805 = extract<31:24>(v7588)
  t806 = extract<23:16>(v7588)
  t807 = extract<15:8>(v7588)
  t808 = extract<63:56>(v7726)
  t809 = extract<55:48>(v7726)
  t810 = extract<47:40>(v7726)
  t811 = extract<39:32>(v7726)
  t812 = extract<31:24>(v7726)
  t813 = extract<23:16>(v7726)
  t814 = extract<15:8>(v7726)
  t815 = extract<63:56>(v7801)
  t816 = extract<55:48>(v7801)
  t817 = extract<47:40>(v7801)
  t818 = extract<39:32>(v7801)
  t819 = extract<31:24>(v7801)
  t820 = extract<23:16>(v7801)
  t821 = extract<15:8>(v7801)
  t822 = extract<7:0>(v8086)
  t823 = (0x2 * extract<7:0>(v8086))
  t824 = (0x3 * extract<7:0>(v8086))
  t825 = (0x4 * extract<7:0>(v8086))
  t826 = (0x5 * extract<7:0>(v8086))
  t827 = (0x6 * extract<7:0>(v8086))
  t828 = (0x7 * extract<7:0>(v8086))
  t829 = (0x8 * extract<7:0>(v8086))
  t830 = (0x9 * extract<7:0>(v8086))
  t831 = (0xa * extract<7:0>(v8086))
  t832 = (0xb * extract<7:0>(v8086))
  t833 = (0xc * extract<7:0>(v8086))
  t834 = (0xd * extract<7:0>(v8086))
  t835 = (0xe * extract<7:0>(v8086))
  t836 = (0xf * extract<7:0>(v8086))
  t837 = (0x10 * extract<7:0>(v8086))
  t838 = (0x11 * extract<7:0>(v8086))
  t839 = (0x12 * extract<7:0>(v8086))
  t840 = (0x13 * extract<7:0>(v8086))
  t841 = (0x14 * extract<7:0>(v8086))
  t842 = (0x15 * extract<7:0>(v8086))
  t843 = (0x16 * extract<7:0>(v8086))
  t844 = (0x17 * extract<7:0>(v8086))
  t845 = (0x18 * extract<7:0>(v8086))
  t846 = (0x19 * extract<7:0>(v8086))
  t847 = (0x1a * extract<7:0>(v8086))
  t848 = (0x1b * extract<7:0>(v8086))
  t849 = (0x1c * extract<7:0>(v8086))
  t850 = (0x1d * extract<7:0>(v8086))
  t851 = (0x1e * extract<7:0>(v8086))
  t852 = (0x1f * extract<7:0>(v8086))
  t853 = (0x20 * extract<7:0>(v8086))
  t854 = (0x21 * extract<7:0>(v8086))
  t855 = (0x22 * extract<7:0>(v8086))
  t856 = (0x23 * extract<7:0>(v8086))
  t857 = (0x24 * extract<7:0>(v8086))
  t858 = (0x25 * extract<7:0>(v8086))
  t859 = (0x26 * extract<7:0>(v8086))
  t860 = (0x27 * extract<7:0>(v8086))
  t861 = (0x28 * extract<7:0>(v8086))
  t862 = (0x29 * extract<7:0>(v8086))
  t863 = (0x2a * extract<7:0>(v8086))
  t864 = (0x2b * extract<7:0>(v8086))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c26330: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e12870: mov rbp, rsp
    rbp = v2770;

    // 0x180e1287a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180e12883: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e12895: mov rax, rdx
    rax = v2805;

    // 0x180e12898: and rax, rsi
    rax = t1;

    // 0x180e1289b: lea rcx, [rdx + 0x60]
    rcx = t2;

    // 0x180e1289f: and rcx, rsi
    rcx = t3;

    // 0x180e128a2: mov rsi, rdx
    rsi = v2805;

    // 0x180e128a5: mov r10, rdx
    r10 = v2805;

    // 0x180e128a8: shr rsi, 0x24
    rsi = t4;

    // 0x180e128b6: adc esi, 0
    rsi = t5;

    // 0x180e128b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180e128c1: shl rsi, 0x24
    rsi = t6;

    // 0x180e128c5: or rsi, rcx
    rsi = t7;

    // 0x180e1292a: sub rcx, rsi
    rcx = t8;

    // 0x180e1292d: mov r9, rcx
    r9 = v2990;

    // 0x180e1293a: mov rdi, r8
    rdi = v2792;

    // 0x180e1293d: xor rdi, rsi
    rdi = t9;

    // 0x180e12940: imul rdi, rsi
    rdi = t10;

    // 0x180e12944: mov rcx, rdi
    rcx = v3011;

    // 0x180e12947: shr rcx, 0x3c
    rcx = t11;

    // 0x180e1294b: mov rdx, rdi
    rdx = v3011;

    // 0x180e1294e: shr rdx, 0x20
    rdx = t12;

    // 0x180e12952: shr rdx, cl
    rdx = t13;

    // 0x180e12958: imul r9, rax
    r9 = v2998;

    // 0x180e12960: xor rdx, rdi
    rdx = t14;

    // 0x180e12963: imul rdx, rsi
    rdx = t15;

    // 0x180e12971: mov rsi, r8
    rsi = v2792;

    // 0x180e12974: xor rsi, rax
    rsi = t16;

    // 0x180e12977: imul rsi, rax
    rsi = t17;

    // 0x180e1297b: mov rcx, rsi
    rcx = v3079;

    // 0x180e1297e: shr rcx, 0x3c
    rcx = t18;

    // 0x180e12982: mov rdi, rsi
    rdi = v3079;

    // 0x180e12985: shr rdi, 0x20
    rdi = t19;

    // 0x180e12989: shr rdi, cl
    rdi = t20;

    // 0x180e1298c: xor rdi, rsi
    rdi = t21;

    // 0x180e1298f: imul rdi, rax
    rdi = t22;

    // 0x180e12993: xor rdx, rdi
    rdx = t23;

    // 0x180e12996: mov r9, rdi
    r9 = v3115;

    // 0x180e129a3: xor rax, rdx
    rax = t24;

    // 0x180e129b0: mov rdi, r8
    rdi = v2792;

    // 0x180e129b3: xor rdi, rsi
    rdi = t25;

    // 0x180e129b6: imul rdi, rsi
    rdi = t26;

    // 0x180e129ba: mov rcx, rdi
    rcx = v3148;

    // 0x180e129bd: shr rcx, 0x3c
    rcx = t27;

    // 0x180e129c1: mov rdx, rdi
    rdx = v3148;

    // 0x180e129c4: shr rdx, 0x20
    rdx = t28;

    // 0x180e129c8: shr rdx, cl
    rdx = t29;

    // 0x180e129cb: xor rdx, rdi
    rdx = t30;

    // 0x180e129ce: imul rdx, rsi
    rdx = t31;

    // 0x180e129d2: xor rdx, r9
    rdx = t32;

    // 0x180e129d5: mov r11, r9
    r11 = v3126;

    // 0x180e129e6: xor r8, rsi
    r8 = t33;

    // 0x180e129e9: imul r8, rsi
    r8 = t34;

    // 0x180e129ed: mov rcx, r8
    rcx = v3217;

    // 0x180e129f0: shr rcx, 0x3c
    rcx = t35;

    // 0x180e129f4: mov r9, r8
    r9 = v3217;

    // 0x180e129f7: shr r9, 0x20
    r9 = t36;

    // 0x180e129fb: shr r9, cl
    r9 = t37;

    // 0x180e12a08: xor rdi, rdx
    rdi = t38;

    // 0x180e12a0b: xor r9, r8
    r9 = t39;

    // 0x180e12a0e: imul r9, rsi
    r9 = t40;

    // 0x180e12a12: xor r9, r11
    r9 = t41;

    // 0x180e12a1f: xor r8, r9
    r8 = t42;

    // 0x180e12a22: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e12a34: mov r9, rcx
    r9 = v3282;

    // 0x180e12a37: mov rbx, rcx
    rbx = v3282;

    // 0x180e12a3a: xor r9, rsi
    r9 = v3284;

    // 0x180e12a41: mov rcx, r9
    rcx = v3297;

    // 0x180e12a48: mov rdx, r9
    rdx = v3297;

    // 0x180e12a5f: mov r11, rbx
    r11 = v3288;

    // 0x180e12a62: xor r11, r9
    r11 = v3333;

    // 0x180e12a69: mov rcx, r11
    rcx = v3344;

    // 0x180e12a70: mov r15, r11
    r15 = v3344;

    // 0x180e12aaa: mov r9, rbx
    r9 = v3288;

    // 0x180e12ab4: xor r9, rdx
    r9 = v3424;

    // 0x180e12abb: mov rcx, r9
    rcx = v3446;

    // 0x180e12ac2: mov r11, r9
    r11 = v3446;

    // 0x180e12afb: mov r11, rbx
    r11 = v3288;

    // 0x180e12afe: xor r11, rdx
    r11 = v3522;

    // 0x180e12b05: mov rcx, r11
    rcx = v3533;

    // 0x180e12b0c: mov rbx, r11
    rbx = v3533;

    // 0x180e12b1d: or rdi, rax
    rdi = t43;

    // 0x180e12b25: or rdi, r8
    rdi = t44;

    // 0x180e12b28: sete al
    rax = t45;

    // 0x180e12b70: mov rdx, r10
    rdx = v2829;

    // 0x180e12b73: xor rdx, r12
    rdx = t46;

    // 0x180e12b76: imul rdx, r12
    rdx = t47;

    // 0x180e12b7a: mov rcx, rdx
    rcx = v3691;

    // 0x180e12b7d: shr rcx, 0x3c
    rcx = t48;

    // 0x180e12b81: mov rdi, rdx
    rdi = v3691;

    // 0x180e12b84: shr rdi, 0x20
    rdi = t49;

    // 0x180e12b88: shr rdi, cl
    rdi = t50;

    // 0x180e12b95: mov r8, r10
    r8 = v2829;

    // 0x180e12b98: xor r8, r11
    r8 = t51;

    // 0x180e12b9b: imul r8, r11
    r8 = t52;

    // 0x180e12b9f: mov rcx, r8
    rcx = v3731;

    // 0x180e12ba2: shr rcx, 0x3c
    rcx = t53;

    // 0x180e12ba6: mov rax, r8
    rax = v3731;

    // 0x180e12ba9: shr rax, 0x20
    rax = t54;

    // 0x180e12bad: shr rax, cl
    rax = t55;

    // 0x180e12bb0: xor rdi, rdx
    rdi = t56;

    // 0x180e12bb3: imul rdi, r12
    rdi = t57;

    // 0x180e12bb7: xor rax, r8
    rax = t58;

    // 0x180e12bba: imul rax, r11
    rax = t59;

    // 0x180e12bbe: xor rdi, rax
    rdi = t60;

    // 0x180e12bc1: mov rdx, rax
    rdx = v3778;

    // 0x180e12bce: xor rax, rdi
    rax = t61;

    // 0x180e12bdb: mov r8, r10
    r8 = v2829;

    // 0x180e12be2: xor r8, rdi
    r8 = t62;

    // 0x180e12be5: imul r8, rdi
    r8 = t63;

    // 0x180e12be9: mov rcx, r8
    rcx = v3822;

    // 0x180e12bec: shr rcx, 0x3c
    rcx = t64;

    // 0x180e12bf0: mov r11, r8
    r11 = v3822;

    // 0x180e12bf3: shr r11, 0x20
    r11 = t65;

    // 0x180e12bf7: shr r11, cl
    r11 = t66;

    // 0x180e12bfa: xor r11, r8
    r11 = t67;

    // 0x180e12bfd: imul r11, rdi
    r11 = t68;

    // 0x180e12c01: xor r11, rdx
    r11 = t69;

    // 0x180e12c12: xor rcx, r11
    rcx = t70;

    // 0x180e12c1b: or rcx, rax
    rcx = t71;

    // 0x180e12c1e: sete al
    rax = t72;

    // 0x180e12c2b: mov r11, r10
    r11 = v2829;

    // 0x180e12c2e: xor r11, r8
    r11 = t73;

    // 0x180e12c31: imul r11, r8
    r11 = t74;

    // 0x180e12c35: mov rcx, r11
    rcx = v3918;

    // 0x180e12c38: shr rcx, 0x3c
    rcx = t75;

    // 0x180e12c3c: mov r12, r11
    r12 = v3918;

    // 0x180e12c3f: shr r12, 0x20
    r12 = t76;

    // 0x180e12c43: shr r12, cl
    r12 = t77;

    // 0x180e12c46: xor r12, r11
    r12 = t78;

    // 0x180e12c49: imul r12, r8
    r12 = t79;

    // 0x180e12c4d: and al, bl
    rax = t80;

    // 0x180e12c4f: xor r12, rdx
    r12 = t81;

    // 0x180e12c64: sete cl
    rcx = t82;

    // 0x180e12c73: or r9, qword ptr [rbp - 0x30]
    r9 = v3520;

    // 0x180e12c7a: or r14, rsi
    r14 = v3422;

    // 0x180e12c85: or rcx, rax
    rcx = v4027;

    // 0x180e12c8f: or r14, rcx
    r14 = v4020;

    // 0x180e12c9c: imul rax, r14
    rax = v4065;

    // 0x180e12ca0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x180e12ca7: mov r11, qword ptr [r14 + 0x38]
    r11 = v2050;

    // 0x180e12cb5: mov rdi, r11
    rdi = v4073;

    // 0x180e12cb8: xor rdi, rdx
    rdi = t83;

    // 0x180e12cbb: imul rdi, rdx
    rdi = t84;

    // 0x180e12cbf: mov rcx, rdi
    rcx = v4086;

    // 0x180e12cc2: shr rcx, 0x3c
    rcx = t85;

    // 0x180e12cc6: mov rsi, rdi
    rsi = v4086;

    // 0x180e12cc9: shr rsi, 0x20
    rsi = t86;

    // 0x180e12ccd: shr rsi, cl
    rsi = t87;

    // 0x180e12cdd: mov rbx, rcx
    rbx = v4117;

    // 0x180e12ce0: xor rsi, rdi
    rsi = t88;

    // 0x180e12ce3: imul rsi, rdx
    rsi = t89;

    // 0x180e12cf1: mov rdi, r11
    rdi = v4073;

    // 0x180e12cf4: xor rdi, rdx
    rdi = t90;

    // 0x180e12cf7: imul rdi, rdx
    rdi = t91;

    // 0x180e12cfb: mov rcx, rdi
    rcx = v4149;

    // 0x180e12cfe: shr rcx, 0x3c
    rcx = t92;

    // 0x180e12d02: mov rax, rdi
    rax = v4149;

    // 0x180e12d05: shr rax, 0x20
    rax = t93;

    // 0x180e12d09: shr rax, cl
    rax = t94;

    // 0x180e12d0c: xor rax, rdi
    rax = t95;

    // 0x180e12d0f: imul rax, rdx
    rax = t96;

    // 0x180e12d13: xor rsi, rax
    rsi = t97;

    // 0x180e12d20: mov r8, r11
    r8 = v4073;

    // 0x180e12d23: xor r8, rdi
    r8 = t98;

    // 0x180e12d26: imul r8, rdi
    r8 = t99;

    // 0x180e12d2a: mov rcx, r8
    rcx = v4207;

    // 0x180e12d2d: shr rcx, 0x3c
    rcx = t100;

    // 0x180e12d31: mov r9, r8
    r9 = v4207;

    // 0x180e12d34: shr r9, 0x20
    r9 = t101;

    // 0x180e12d38: shr r9, cl
    r9 = t102;

    // 0x180e12d45: add rdx, rsi
    rdx = t103;

    // 0x180e12d48: xor r9, r8
    r9 = t104;

    // 0x180e12d4b: imul r9, rdi
    r9 = t105;

    // 0x180e12d4f: xor r9, rax
    r9 = t106;

    // 0x180e12d5c: xor rdi, r9
    rdi = t107;

    // 0x180e12d78: mov rsi, r11
    rsi = v4073;

    // 0x180e12d7b: xor rsi, rbx
    rsi = t108;

    // 0x180e12d7e: imul rsi, rbx
    rsi = t109;

    // 0x180e12d82: mov rcx, rsi
    rcx = v4299;

    // 0x180e12d85: shr rcx, 0x3c
    rcx = t110;

    // 0x180e12d89: mov r8, rsi
    r8 = v4299;

    // 0x180e12d8c: shr r8, 0x20
    r8 = t111;

    // 0x180e12d90: shr r8, cl
    r8 = t112;

    // 0x180e12d93: xor r8, rsi
    r8 = t113;

    // 0x180e12d96: imul r8, rbx
    r8 = t114;

    // 0x180e12d9a: xor r8, rax
    r8 = t115;

    // 0x180e12da7: xor rcx, r8
    rcx = t116;

    // 0x180e12dac: or rcx, rdi
    rcx = t117;

    // 0x180e12daf: sete sil
    rsi = t118;

    // 0x180e12dbd: mov r8, r11
    r8 = v4073;

    // 0x180e12dc0: xor r8, rdi
    r8 = t119;

    // 0x180e12dc3: imul r8, rdi
    r8 = t120;

    // 0x180e12dc7: mov rcx, r8
    rcx = v4382;

    // 0x180e12dca: shr rcx, 0x3c
    rcx = t121;

    // 0x180e12dce: mov r9, r8
    r9 = v4382;

    // 0x180e12dd1: shr r9, 0x20
    r9 = t122;

    // 0x180e12dd5: shr r9, cl
    r9 = t123;

    // 0x180e12dd8: xor r9, r8
    r9 = t124;

    // 0x180e12ddb: imul r9, rdi
    r9 = t125;

    // 0x180e12ddf: xor r9, rax
    r9 = t126;

    // 0x180e12df4: sete al
    rax = t127;

    // 0x180e12df7: and eax, esi
    rax = t128;

    // 0x180e12df9: imul rax, rdx
    rax = t129;

    // 0x180e12dfd: mov rdi, rax
    rdi = v4451;

    // 0x180e12e0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180e12e0e: xor rdx, rax
    rdx = t130;

    // 0x180e12e11: imul rdx, rax
    rdx = t131;

    // 0x180e12e15: mov rcx, rdx
    rcx = v4468;

    // 0x180e12e18: shr rcx, 0x3c
    rcx = t132;

    // 0x180e12e1c: mov r8, rdx
    r8 = v4468;

    // 0x180e12e1f: shr r8, 0x20
    r8 = t133;

    // 0x180e12e23: shr r8, cl
    r8 = t134;

    // 0x180e12e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3601;

    // 0x180e12e3b: and esi, r9d
    rsi = t135;

    // 0x180e12e42: xor r8, rdx
    r8 = t136;

    // 0x180e12e45: imul r8, rax
    r8 = t137;

    // 0x180e12e49: xor r8, qword ptr [rbp - 0x28]
    r8 = t138;

    // 0x180e12e4d: mov r9, r8
    r9 = v4551;

    // 0x180e12e6f: sub r8, rdi
    r8 = t139;

    // 0x180e12e72: add r8, 0xad51
    r8 = t140;

    // 0x180e12e79: imul r8, rcx
    r8 = v4605;

    // 0x180e12e7d: lea rdx, [rdi + r8]
    rdx = t141;

    // 0x180e12e81: mov rcx, r9
    rcx = v4558;

    // 0x180e12e84: sub rcx, rdx
    rcx = t142;

    // 0x180e12e91: add rdi, rcx
    rdi = t143;

    // 0x180e12e94: imul rdi, rsi
    rdi = t144;

    // 0x180e12e98: mov r9b, byte ptr [rbp - 0x80]
    r9 = t145;

    // 0x180e12e9c: mov ecx, r9d
    rcx = t146;

    // 0x180e12e9f: and cl, r13b
    rcx = t147;

    // 0x180e12ea2: add rdx, rdi
    rdx = t148;

    // 0x180e12eaf: sub r12, rdx
    r12 = t149;

    // 0x180e12eb6: imul r12, r13
    r12 = v4665;

    // 0x180e12eba: mov rax, qword ptr [rbp - 0x98]
    rax = v3502;

    // 0x180e12ec5: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x180e12ecc: mov r10, qword ptr [r14 + 8]
    r10 = v2059;

    // 0x180e12ed0: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180e12edb: mov rax, qword ptr [r14 + 0x80]
    rax = v2049;

    // 0x180e12ee6: mov rax, qword ptr [r14 + 0xf0]
    rax = v2247;

    // 0x180e12ef4: mov rax, qword ptr [r14 + 0x138]
    rax = v2053;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    rax = t150;

    // 0x180e12f0a: mov rax, qword ptr [rbp - 0x90]
    rax = v2875;

    // 0x180e12f11: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3042;

    // 0x180e12f1d: sete cl
    rcx = t151;

    // 0x180e12f20: and cl, r9b
    rcx = t151;

    // 0x180e12f26: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3642;

    // 0x180e12f30: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3288;

    // 0x180e12f37: xor r9, rbx
    r9 = v4288;

    // 0x180e12f3e: mov rcx, r9
    rcx = v4826;

    // 0x180e12f45: mov rax, r9
    rax = v4826;

    // 0x180e12f60: mov rcx, rax
    rcx = v4866;

    // 0x180e12f63: sub rcx, rdx
    rcx = t152;

    // 0x180e12f66: sub rcx, r12
    rcx = t153;

    // 0x180e12f73: add r9, rcx
    r9 = t154;

    // 0x180e12f80: mov rax, qword ptr [rbp - 0x38]
    rax = v2829;

    // 0x180e12f84: xor rax, r14
    rax = t155;

    // 0x180e12f87: imul rax, r14
    rax = t156;

    // 0x180e12f8b: mov rcx, rax
    rcx = v4923;

    // 0x180e12f8e: shr rcx, 0x3c
    rcx = t157;

    // 0x180e12f92: mov r15, rax
    r15 = v4923;

    // 0x180e12f95: shr r15, 0x20
    r15 = t158;

    // 0x180e12f99: shr r15, cl
    r15 = t159;

    // 0x180e12fa0: lea rsi, [r12 + r9]
    rsi = v4675;

    // 0x180e12fae: sub rbx, rdx
    rbx = t160;

    // 0x180e12fb1: sub rbx, rsi
    rbx = t161;

    // 0x180e12fb4: xor r15, rax
    r15 = t162;

    // 0x180e12fb7: imul r15, r14
    r15 = t163;

    // 0x180e12fbb: xor r15, qword ptr [rbp - 0x70]
    r15 = t164;

    // 0x180e12fc3: sub r15, rdx
    r15 = t165;

    // 0x180e12fc6: sub r15, r12
    r15 = t166;

    // 0x180e12fc9: sub r15, r9
    r15 = v5013;

    // 0x180e12fd1: sub r15, rbx
    r15 = v5021;

    // 0x180e12fde: add rdx, r15
    rdx = t167;

    // 0x180e12fe1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4455;

    // 0x180e12fe8: mov rax, qword ptr [rbp - 0x20]
    rax = v4688;

    // 0x180e12fec: add rax, rcx
    rax = t168;

    // 0x180e12ff3: add r8, rax
    r8 = t169;

    // 0x180e12ff6: add r8, rdi
    r8 = t170;

    // 0x180e12ff9: add r8, rsi
    r8 = t171;

    // 0x180e12ffc: add r8, rbx
    r8 = v5090;

    // 0x180e13009: add rax, r8
    rax = t172;

    // 0x180e13014: add rax, rdx
    rax = v5108;

    // 0x180e13025: mov rax, qword ptr [rbp - 0xb8]
    rax = v2866;

    // 0x180e1302f: sub r11, rdx
    r11 = t173;

    // 0x180e1303c: add rsi, r11
    rsi = t174;

    // 0x180e13041: mov cl, byte ptr [rbp - 0x68]
    rcx = t175;

    // 0x180e13046: mov bl, byte ptr [rbp - 0x58]
    rbx = t176;

    // 0x180e13049: or bl, cl
    rbx = t176;

    // 0x180e1304b: and bl, al
    rbx = t177;

    // 0x180e1304d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4040;

    // 0x180e13054: mov rdi, r8
    rdi = v5195;

    // 0x180e13057: or rdi, r13
    rdi = v4673;

    // 0x180e1305a: movzx eax, bl
    rax = t178;

    // 0x180e1305d: mov rcx, rax
    rcx = v5208;

    // 0x180e13060: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4799;

    // 0x180e13064: or rcx, rbx
    rcx = v5210;

    // 0x180e13067: or rcx, rdi
    rcx = t179;

    // 0x180e13077: imul rsi, rcx
    rsi = t180;

    // 0x180e1307b: add rdi, rsi
    rdi = t181;

    // 0x180e1308c: and rsi, r10
    rsi = t182;

    // 0x180e1308f: add rsi, rsi
    rsi = t183;

    // 0x180e1309c: lea rdx, [r10 + rdi]
    rdx = t184;

    // 0x180e130a0: mov r9, rdx
    r9 = v5280;

    // 0x180e130a3: sub rdx, rsi
    rdx = t185;

    // 0x180e130b0: and r9, r11
    r9 = t186;

    // 0x180e130b3: mov rsi, r10
    rsi = v4701;

    // 0x180e130b6: shr rsi, 0x24
    rsi = t187;

    // 0x180e130ba: shr r10, 0x23
    r10 = t188;

    // 0x180e130be: and r10d, 0xa0c54eb
    r10 = t189;

    // 0x180e130c8: adc esi, 0
    rsi = t190;

    // 0x180e130cb: and rdx, r11
    rdx = t191;

    // 0x180e130d1: sbb esi, r10d
    rsi = t192;

    // 0x180e130d4: add esi, 0xd062a75
    rsi = t193;

    // 0x180e130da: shl rsi, 0x24
    rsi = t194;

    // 0x180e130de: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2792;

    // 0x180e130e2: sub rdx, rdi
    rdx = t195;

    // 0x180e130e5: add rdx, rsi
    rdx = t196;

    // 0x180e130e8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4522;

    // 0x180e130ec: or rsi, qword ptr [rbp - 0x28]
    rsi = t197;

    // 0x180e130f0: imul rsi, rdx
    rsi = t198;

    // 0x180e130f4: mov r10, qword ptr [rbp - 8]
    r10 = v4756;

    // 0x180e130f8: sub r10, rdi
    r10 = t199;

    // 0x180e130fb: sub r10, rsi
    r10 = t200;

    // 0x180e130fe: mov rdx, r10
    rdx = v5423;

    // 0x180e13108: imul rdx, r13
    rdx = v5431;

    // 0x180e1310c: add rsi, rdx
    rsi = t201;

    // 0x180e1310f: sub r10, rdx
    r10 = t202;

    // 0x180e13112: mov rdx, rdi
    rdx = v5382;

    // 0x180e13115: add rdx, rsi
    rdx = t203;

    // 0x180e13118: neg rsi
    rsi = t204;

    // 0x180e1311f: add rdx, rsi
    rdx = v5466;

    // 0x180e13122: sub r10, rsi
    r10 = v5456;

    // 0x180e13129: add r10, rdx
    r10 = v5486;

    // 0x180e1313a: mov r10, qword ptr [rbp - 0x50]
    r10 = v4716;

    // 0x180e1313e: imul rdx, r10
    rdx = t205;

    // 0x180e13142: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4773;

    // 0x180e13146: sub r10, rsi
    r10 = v5527;

    // 0x180e13149: or rax, r13
    rax = t206;

    // 0x180e1314c: imul rax, r10
    rax = t207;

    // 0x180e13150: sub rdx, rsi
    rdx = v5529;

    // 0x180e13153: add rsi, rax
    rsi = v5550;

    // 0x180e13156: sub rdx, rax
    rdx = t208;

    // 0x180e13159: sub r10, rax
    r10 = t209;

    // 0x180e13160: add rsi, rdx
    rsi = v5562;

    // 0x180e13163: sub r10, rdx
    r10 = v5578;

    // 0x180e1316a: add r10, rsi
    r10 = v5590;

    // 0x180e13171: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2829;

    // 0x180e13175: lea rax, [rsi + 0x50]
    rax = t210;

    // 0x180e13179: and rax, r11
    rax = t211;

    // 0x180e13180: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x180e13187: adc edx, 0
    rdx = t212;

    // 0x180e1318a: shl rdx, 0x24
    rdx = t213;

    // 0x180e1318e: or rdx, rax
    rdx = t214;

    // 0x180e13191: mov rax, rsi
    rax = v5629;

    // 0x180e13194: sub rax, rdx
    rax = t215;

    // 0x180e13197: imul rax, rcx
    rax = t216;

    // 0x180e1319b: add rax, rdx
    rax = t217;

    // 0x180e131a2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3288;

    // 0x180e131bc: mov rcx, r14
    rcx = v5706;

    // 0x180e131e9: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4729;

    // 0x180e131f0: mov rdi, r13
    rdi = v5816;

    // 0x180e131f3: shr rdi, 0x19
    rdi = t218;

    // 0x180e131fd: mov edx, edi
    rdx = t219;

    // 0x180e131ff: and edx, r15d
    rdx = t220;

    // 0x180e13212: lea r8d, [rdi + rax]
    r8 = t221;

    // 0x180e13218: mov esi, r8d
    rsi = t221;

    // 0x180e1321b: sub r8d, eax
    r8 = t221;

    // 0x180e1321e: mov edi, r8d
    rdi = t221;

    // 0x180e13221: shl r8, 0x19
    r8 = t222;

    // 0x180e13225: mov eax, r13d
    rax = t223;

    // 0x180e13228: and eax, 0x1ffffff
    rax = t224;

    // 0x180e1322d: or rax, r8
    rax = t225;

    // 0x180e13230: and esi, r15d
    rsi = t226;

    // 0x180e13233: and edi, r15d
    rdi = t227;

    // 0x180e13236: shr r13, 0x32
    r13 = t228;

    // 0x180e1324a: adc cx, r13w
    rcx = t229;

    // 0x180e1324e: sub ecx, ebx
    rcx = t230;

    // 0x180e13250: shl rcx, 0x32
    rcx = t231;

    // 0x180e13254: mov ebx, eax
    rbx = t232;

    // 0x180e13256: shl ebx, 6
    rbx = t233;

    // 0x180e13259: sub ebx, eax
    rbx = t234;

    // 0x180e13265: and rax, r11
    rax = t235;

    // 0x180e13268: or rax, rcx
    rax = t236;

    // 0x180e13275: and rcx, rax
    rcx = t237;

    // 0x180e13278: shr rax, 0x23
    rax = t238;

    // 0x180e1327c: imul r8d, eax, 0x33
    r8 = t239;

    // 0x180e1328a: mul rdx
    rax = t240;
    rdx = t241;

    // 0x180e1328d: mov rsi, rax
    rsi = v6074;

    // 0x180e13290: mov rdi, rdx
    rdi = v6075;

    // 0x180e1329d: mov rax, rcx
    rax = v6053;

    // 0x180e132a0: mul rdx
    rax = t242;
    rdx = t243;

    // 0x180e132a3: add edi, r8d
    rdi = t244;

    // 0x180e132a6: add edx, ebx
    rdx = t245;

    // 0x180e132a8: add rax, rsi
    rax = t246;

    // 0x180e132ab: adc edx, edi
    rdx = t247;

    // 0x180e132ad: mov edi, eax
    rdi = t248;

    // 0x180e132af: and edi, r15d
    rdi = t249;

    // 0x180e132b2: mov ecx, eax
    rcx = t250;

    // 0x180e132b4: and ecx, 0x928493
    rcx = t251;

    // 0x180e132ba: add ecx, ecx
    rcx = t252;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    r10 = t253;

    // 0x180e132c3: and r10d, r15d
    r10 = t254;

    // 0x180e132c6: neg ecx
    rcx = t255;

    // 0x180e132c8: lea r8d, [rax + rcx]
    r8 = t256;

    // 0x180e132cc: add r8d, 0x1928493
    r8 = t257;

    // 0x180e132d3: and r8d, r15d
    r8 = t258;

    // 0x180e132d6: mov rcx, rax
    rcx = v6110;

    // 0x180e132d9: shr rcx, 0x19
    rcx = t259;

    // 0x180e132dd: mov esi, ecx
    rsi = t260;

    // 0x180e132df: and esi, r15d
    rsi = t261;

    // 0x180e132e2: mov r9, rax
    r9 = v6110;

    // 0x180e132e5: shr r9, 0x18
    r9 = t262;

    // 0x180e132e9: and r9d, 0x193bcff
    r9 = t263;

    // 0x180e132f5: seta bl
    rbx = t264;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    rcx = t265;

    // 0x180e13301: mov r12d, ecx
    r12 = t265;

    // 0x180e13304: sub r12d, r9d
    r12 = t266;

    // 0x180e13307: sub r12d, ebx
    r12 = t267;

    // 0x180e1330a: mov r10d, r12d
    r10 = t267;

    // 0x180e1330d: shl r12, 0x19
    r12 = t268;

    // 0x180e13311: or r12, r8
    r12 = t269;

    // 0x180e13314: shl edx, 0xe
    rdx = t270;

    // 0x180e13317: mov r8, rax
    r8 = v6110;

    // 0x180e1331a: shr r8, 0x32
    r8 = t271;

    // 0x180e1331e: or r8d, edx
    r8 = t272;

    // 0x180e13321: and r10d, r15d
    r10 = t273;

    // 0x180e13324: and ecx, r15d
    rcx = t274;

    // 0x180e13327: shr rax, 0x31
    rax = t275;

    // 0x180e1332b: and eax, 0x20af
    rax = t276;

    // 0x180e13330: add r9d, ebx
    r9 = t277;

    // 0x180e13333: neg r9d
    r9 = t278;

    // 0x180e1333f: sete dl
    rdx = t279;

    // 0x180e13342: and edx, ebx
    rdx = t280;

    // 0x180e13349: seta dil
    rdi = t281;

    // 0x180e1334d: or edi, edx
    rdi = t282;

    // 0x180e1334f: add edi, eax
    rdi = t283;

    // 0x180e13353: adc r8w, 0
    r8 = t284;

    // 0x180e13358: sub r8d, edi
    r8 = t285;

    // 0x180e1335b: and r12, r11
    r12 = t286;

    // 0x180e1335e: add r8d, 0x1057
    r8 = t287;

    // 0x180e13365: shl r8, 0x32
    r8 = t288;

    // 0x180e13369: sub r12, r14
    r12 = v6462;

    // 0x180e1336c: add r12, r8
    r12 = t289;

    // 0x180e1336f: mov rdx, r14
    rdx = v5706;

    // 0x180e13372: mov rax, r14
    rax = v5706;

    // 0x180e13386: imul r12, qword ptr [rbp - 0xa8]
    r12 = v6493;

    // 0x180e1339c: sub rax, r12
    rax = t290;

    // 0x180e133a8: lea rcx, [r12 + r14]
    rcx = v6542;

    // 0x180e133ac: add rcx, rax
    rcx = v6575;

    // 0x180e133cd: mov r9, qword ptr [rbp - 0x60]
    r9 = v4742;

    // 0x180e133d1: mov rdx, r9
    rdx = v6635;

    // 0x180e133d4: shr rdx, 0x1b
    rdx = t291;

    // 0x180e133ee: lea edi, [r8 + rdx]
    rdi = t292;

    // 0x180e133f5: mov ecx, edi
    rcx = t292;

    // 0x180e133f7: sub edi, r8d
    rdi = t292;

    // 0x180e133fa: mov edx, edi
    rdx = t292;

    // 0x180e133fc: shl rdi, 0x1b
    rdi = t293;

    // 0x180e13400: mov r8, r9
    r8 = v6635;

    // 0x180e13403: mov r14d, r8d
    r14 = t294;

    // 0x180e13406: and r14d, 0x7ffffff
    r14 = t295;

    // 0x180e1340d: or r14, rdi
    r14 = t296;

    // 0x180e1341a: and ecx, edi
    rcx = t297;

    // 0x180e1341c: and edx, edi
    rdx = t298;

    // 0x180e1341e: shr r8, 0x36
    r8 = t299;

    // 0x180e13432: adc si, r8w
    rsi = t300;

    // 0x180e13436: sub esi, edi
    rsi = t301;

    // 0x180e13438: mov rax, rsi
    rax = v6819;

    // 0x180e1343b: shl rax, 0x36
    rax = t302;

    // 0x180e13449: and r14, rcx
    r14 = t303;

    // 0x180e1344c: or r14, rax
    r14 = t304;

    // 0x180e13454: mov rdi, r14
    rdi = v6845;

    // 0x180e13457: and rdi, rax
    rdi = t305;

    // 0x180e1345a: shr r14, 0x1d
    r14 = t306;

    // 0x180e1345e: and r14, rax
    r14 = t307;

    // 0x180e13461: imul r10, r14, 0x1818e353
    r10 = t308;

    // 0x180e1346c: shl r10, 0x1d
    r10 = t309;

    // 0x180e13470: imul rax, rdi, 0x1818e353
    rax = t310;

    // 0x180e1347b: add r10, rax
    r10 = t311;

    // 0x180e1347e: imul rcx, rdi, 0x1210b6a
    rcx = t312;

    // 0x180e13485: mov r13, rcx
    r13 = v6922;

    // 0x180e13488: shl r13, 0x1d
    r13 = t313;

    // 0x180e1348c: add r13, r10
    r13 = t314;

    // 0x180e13499: and r10, r15
    r10 = t315;

    // 0x180e1349c: and r15, r13
    r15 = t316;

    // 0x180e1349f: mov r9d, r13d
    r9 = t317;

    // 0x180e134a7: and r9d, ebx
    r9 = t318;

    // 0x180e134af: mov edx, r13d
    rdx = t319;

    // 0x180e134b2: and edx, eax
    rdx = t320;

    // 0x180e134b4: add edx, edx
    rdx = t321;

    // 0x180e134b6: add eax, r13d
    rax = t322;

    // 0x180e134b9: and eax, ebx
    rax = t323;

    // 0x180e134bb: neg edx
    rdx = t324;

    // 0x180e134bd: lea r11d, [rdx + r13]
    r11 = t325;

    // 0x180e134c1: add r11d, 0x460cb9
    r11 = t326;

    // 0x180e134c8: and r11d, ebx
    r11 = t327;

    // 0x180e134cb: mov rdx, r15
    rdx = v6952;

    // 0x180e134ce: shr rdx, 0x1b
    rdx = t328;

    // 0x180e134d2: mov ebx, edx
    rbx = t329;

    // 0x180e134da: and ebx, r8d
    rbx = t330;

    // 0x180e134e0: shr r13, 0x1a
    r13 = t331;

    // 0x180e134e4: and r13d, 0x527138c
    r13 = t332;

    // 0x180e134f0: seta bl
    rbx = t333;

    // 0x180e134f6: adc edx, 0x69389c6
    rdx = t334;

    // 0x180e134fc: mov eax, edx
    rax = t334;

    // 0x180e134fe: sub eax, r13d
    rax = t335;

    // 0x180e13501: sub eax, ebx
    rax = t336;

    // 0x180e13503: mov r9d, eax
    r9 = t336;

    // 0x180e13506: shl rax, 0x1b
    rax = t337;

    // 0x180e1350a: or r11, rax
    r11 = t338;

    // 0x180e13512: and r9d, eax
    r9 = t339;

    // 0x180e13515: and edx, eax
    rdx = t340;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    rax = t341;

    // 0x180e1351d: shr esi, 4
    rsi = t342;

    // 0x180e13520: and esi, 0x3f
    rsi = t343;

    // 0x180e13523: imul esi, esi, 0x1818e353
    rsi = t344;

    // 0x180e13529: add esi, eax
    rsi = t345;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    rax = t346;

    // 0x180e13532: add eax, esi
    rax = t347;

    // 0x180e13534: shr rcx, 0x1d
    rcx = t348;

    // 0x180e13538: add ecx, eax
    rcx = t349;

    // 0x180e1353a: mov rax, qword ptr [rbp - 0x48]
    rax = v6877;

    // 0x180e1353e: shr rax, 0x1d
    rax = t350;

    // 0x180e13542: add eax, ecx
    rax = t351;

    // 0x180e13544: mov rcx, r15
    rcx = v6952;

    // 0x180e13547: shr rcx, 0x36
    rcx = t352;

    // 0x180e13551: seta sil
    rsi = t353;

    // 0x180e13558: adc esi, eax
    rsi = t354;

    // 0x180e1355a: shr r15, 0x35
    r15 = t355;

    // 0x180e1355e: mov eax, esi
    rax = t354;

    // 0x180e13560: shl esi, 5
    rsi = t356;

    // 0x180e13563: or r15d, esi
    r15 = t357;

    // 0x180e13566: shl eax, 4
    rax = t358;

    // 0x180e13569: and r15d, 0xd3
    r15 = t359;

    // 0x180e13575: seta sil
    rsi = t360;

    // 0x180e13579: or r13d, ebx
    r13 = t361;

    // 0x180e1357c: neg r13d
    r13 = t362;

    // 0x180e13588: sete dil
    rdi = t363;

    // 0x180e1358c: and edi, ebx
    rdi = t364;

    // 0x180e1358e: or edi, esi
    rdi = t365;

    // 0x180e13590: add edi, r15d
    rdi = t366;

    // 0x180e13593: or ecx, eax
    rcx = t367;

    // 0x180e13598: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2673;

    // 0x180e1359f: mov r14, qword ptr [rbp - 0x70]
    r14 = v5120;

    // 0x180e135a6: mov rax, qword ptr [rbp - 0x68]
    rax = v5242;

    // 0x180e135ae: mov rax, qword ptr [rbp - 8]
    rax = v5506;

    // 0x180e135b6: mov rax, qword ptr [rbp - 0x18]
    rax = v5610;

    // 0x180e135c1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4273;

    // 0x180e135cf: mov rax, qword ptr [rbp - 0x38]
    rax = v5687;

    // 0x180e135da: adc cx, 0
    rcx = t368;

    // 0x180e135de: sub ecx, edi
    rcx = t369;

    // 0x180e135ea: and r11, rax
    r11 = t370;

    // 0x180e135ed: sub r11, qword ptr [rbp - 0xa0]
    r11 = v7529;

    // 0x180e135f4: add ecx, 0x69
    rcx = t371;

    // 0x180e135f7: shl rcx, 0x36
    rcx = t372;

    // 0x180e135fb: add r11, rcx
    r11 = t373;

    // 0x180e135fe: sub r11, r12
    r11 = t374;

    // 0x180e13601: sub r11, qword ptr [rbp - 0x58]
    r11 = v7568;

    // 0x180e1360d: add r11, qword ptr [rbp - 0x88]
    r11 = v6577;

    // 0x180e1362c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4688;

    // 0x180e13640: add rax, qword ptr [rbp - 0xe0]
    rax = t375;

    // 0x180e1364e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4522;

    // 0x180e13652: imul rax, rsi
    rax = t376;

    // 0x180e13656: sub rdx, rax
    rdx = t377;

    // 0x180e13659: mov rdi, rdx
    rdi = v7658;

    // 0x180e13666: add rdx, rdi
    rdx = t378;

    // 0x180e13669: add rax, rcx
    rax = t379;

    // 0x180e1366c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4799;

    // 0x180e13674: add rax, rdx
    rax = v7678;

    // 0x180e13681: sub rcx, rax
    rcx = t380;

    // 0x180e1368e: add rdx, rax
    rdx = t381;

    // 0x180e13691: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3988;

    // 0x180e1369c: add rdx, rcx
    rdx = v7712;

    // 0x180e136a6: mov rax, qword ptr [rbp - 0x80]
    rax = v4987;

    // 0x180e136aa: sub rax, qword ptr [rbp - 0xc8]
    rax = t382;

    // 0x180e136b1: mov r11, qword ptr [rbp - 0x98]
    r11 = v4703;

    // 0x180e136b8: sub rax, r11
    rax = t383;

    // 0x180e136bb: mov rcx, rax
    rcx = v7757;

    // 0x180e136c8: add rax, rcx
    rax = t384;

    // 0x180e136cb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5055;

    // 0x180e136cf: add rdx, r11
    rdx = t385;

    // 0x180e136dc: add rcx, rdx
    rcx = t386;

    // 0x180e136e3: add rcx, rax
    rcx = v7789;

    // 0x180e136f7: mov r8, qword ptr [rbp - 0x28]
    r8 = v4571;

    // 0x180e136fb: imul rax, r8
    rax = v7820;

    // 0x180e13709: imul r8, rcx
    r8 = v7828;

    // 0x180e1371a: imul rcx, rsi
    rcx = t387;

    // 0x180e1371e: sub r8, rcx
    r8 = t388;

    // 0x180e1372b: add rdx, r8
    rdx = t389;

    // 0x180e1372e: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v7858;

    // 0x180e13736: sub r8, rdx
    r8 = t390;

    // 0x180e13743: add rsi, r8
    rsi = t391;

    // 0x180e1374a: sub r8, rsi
    r8 = v7870;

    // 0x180e13757: add rdi, r8
    rdi = t392;

    // 0x180e1375f: sub r8, rdi
    r8 = v7892;

    // 0x180e13762: mov r10, r8
    r10 = v7914;

    // 0x180e1376f: add r8, r10
    r8 = t393;

    // 0x180e13779: add rax, rcx
    rax = t394;

    // 0x180e1377c: add rax, rdx
    rax = t395;

    // 0x180e1377f: add rax, rsi
    rax = v7954;

    // 0x180e13782: add rax, rdi
    rax = v7962;

    // 0x180e13785: add rax, r8
    rax = v7970;

    // 0x180e13792: add rcx, rax
    rcx = t396;

    // 0x180e13795: add rcx, r14
    rcx = t397;

    // 0x180e13798: mov r12, rbx
    r12 = v7430;

    // 0x180e137a2: pop rbp
    rbp = v2057;

    // 0x180399f94: mov rsp, r12
    rsp = v8004;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7445;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7458;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7471;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7484;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7497;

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
    rax = v7588;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180399fa4: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee7f = t405;
    *(uint8_t*)0x7fff001fee7e = t406;
    *(uint8_t*)0x7fff001fee7d = t407;
    *(uint8_t*)0x7fff001fee7c = t408;
    *(uint8_t*)0x7fff001fee7b = t409;
    *(uint8_t*)0x7fff001fee7a = t410;
    *(uint8_t*)0x7fff001fee79 = t411;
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
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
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
    *(uint8_t*)0x7fff001feebf = t419;
    *(uint8_t*)0x7fff001feebe = t420;
    *(uint8_t*)0x7fff001feebd = t421;
    *(uint8_t*)0x7fff001feebc = t422;
    *(uint8_t*)0x7fff001feebb = t423;
    *(uint8_t*)0x7fff001feeba = t424;
    *(uint8_t*)0x7fff001feeb9 = t425;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t426;
    *(uint8_t*)0x7fff001feec6 = t427;
    *(uint8_t*)0x7fff001feec5 = t428;
    *(uint8_t*)0x7fff001feec4 = t429;
    *(uint8_t*)0x7fff001feec3 = t430;
    *(uint8_t*)0x7fff001feec2 = t431;
    *(uint8_t*)0x7fff001feec1 = t432;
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
    *(uint8_t*)0x7fff001feee7 = t433;
    *(uint8_t*)0x7fff001feee6 = t434;
    *(uint8_t*)0x7fff001feee5 = t435;
    *(uint8_t*)0x7fff001feee4 = t436;
    *(uint8_t*)0x7fff001feee3 = t437;
    *(uint8_t*)0x7fff001feee2 = t438;
    *(uint8_t*)0x7fff001feee1 = t439;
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
    *(uint8_t*)0x7fff001feeff = t440;
    *(uint8_t*)0x7fff001feefe = t441;
    *(uint8_t*)0x7fff001feefd = t442;
    *(uint8_t*)0x7fff001feefc = t443;
    *(uint8_t*)0x7fff001feefb = t444;
    *(uint8_t*)0x7fff001feefa = t445;
    *(uint8_t*)0x7fff001feef9 = t446;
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
    *(uint8_t*)0x7fff001fef0f = t447;
    *(uint8_t*)0x7fff001fef0e = t448;
    *(uint8_t*)0x7fff001fef0d = t449;
    *(uint8_t*)0x7fff001fef0c = t450;
    *(uint8_t*)0x7fff001fef0b = t451;
    *(uint8_t*)0x7fff001fef0a = t452;
    *(uint8_t*)0x7fff001fef09 = t453;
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
    *(uint8_t*)0x7fff001fef37 = t454;
    *(uint8_t*)0x7fff001fef36 = t455;
    *(uint8_t*)0x7fff001fef35 = t456;
    *(uint8_t*)0x7fff001fef34 = t457;
    *(uint8_t*)0x7fff001fef33 = t458;
    *(uint8_t*)0x7fff001fef32 = t459;
    *(uint8_t*)0x7fff001fef31 = t460;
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
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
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
    *(uint8_t*)0x7fff001fef7f = t468;
    *(uint8_t*)0x7fff001fef7e = t469;
    *(uint8_t*)0x7fff001fef7d = t470;
    *(uint8_t*)0x7fff001fef7c = t471;
    *(uint8_t*)0x7fff001fef7b = t472;
    *(uint8_t*)0x7fff001fef7a = t473;
    *(uint8_t*)0x7fff001fef79 = t474;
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
    *(uint8_t*)0x7fff001fefbf = t475;
    *(uint8_t*)0x7fff001fefbe = t476;
    *(uint8_t*)0x7fff001fefbd = t477;
    *(uint8_t*)0x7fff001fefbc = t478;
    *(uint8_t*)0x7fff001fefbb = t479;
    *(uint8_t*)0x7fff001fefba = t480;
    *(uint8_t*)0x7fff001fefb9 = t481;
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

    // 0x1803e94f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c26341: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c26352: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e1286f: push rbp
    *(uint8_t*)0x7fff001fee37 = t475;
    *(uint8_t*)0x7fff001fee36 = t476;
    *(uint8_t*)0x7fff001fee35 = t477;
    *(uint8_t*)0x7fff001fee34 = t478;
    *(uint8_t*)0x7fff001fee33 = t479;
    *(uint8_t*)0x7fff001fee32 = t480;
    *(uint8_t*)0x7fff001fee31 = t481;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e1287f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t482;
    *(uint8_t*)0x7fff001fee1e = t483;
    *(uint8_t*)0x7fff001fee1d = t484;
    *(uint8_t*)0x7fff001fee1c = t485;
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180e128ac: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t489;
    *(uint8_t*)0x7fff001fedae = t490;
    *(uint8_t*)0x7fff001fedad = t491;
    *(uint8_t*)0x7fff001fedac = t492;
    *(uint8_t*)0x7fff001fedab = t493;
    *(uint8_t*)0x7fff001fedaa = t494;
    *(uint8_t*)0x7fff001feda9 = t495;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x180e128b3: cmp rcx, rax
    *(bytes<0>*)<sym> = t496;

    // 0x180e128b6: adc esi, 0
    *(bytes<0>*)<sym> = t497;

    // 0x180e128c8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x180e128db: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb18e6dd92fb7103;

    // 0x180e128e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x180e128ef: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb18e6dd92fb7104;

    // 0x180e12904: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4c4d711474f1b98c;

    // 0x180e1290b: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180e12918: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4c4d711474f1b98b;

    // 0x180e1295c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x180e129d8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t512;
    *(uint8_t*)0x7fff001fee0e = t513;
    *(uint8_t*)0x7fff001fee0d = t514;
    *(uint8_t*)0x7fff001fee0c = t515;
    *(uint8_t*)0x7fff001fee0b = t516;
    *(uint8_t*)0x7fff001fee0a = t517;
    *(uint8_t*)0x7fff001fee09 = t518;
    *(uint64_t*)0x7fff001fee08 = v3126;

    // 0x180e12a98: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3404;

    // 0x180e12aad: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3288;

    // 0x180e12ae6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3502;

    // 0x180e12b2b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3601;

    // 0x180e12b41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x655d3be58c20d4ea;

    // 0x180e12b47: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3642;

    // 0x180e12b59: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc12056bf35a293e4;

    // 0x180e12b5f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180e12bde: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t519;
    *(uint8_t*)0x7fff001fedfe = t520;
    *(uint8_t*)0x7fff001fedfd = t521;
    *(uint8_t*)0x7fff001fedfc = t522;
    *(uint8_t*)0x7fff001fedfb = t523;
    *(uint8_t*)0x7fff001fedfa = t524;
    *(uint8_t*)0x7fff001fedf9 = t525;
    *(uint64_t*)0x7fff001fedf8 = v2829;

    // 0x180e12c04: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t526;
    *(uint8_t*)0x7fff001fedc6 = t527;
    *(uint8_t*)0x7fff001fedc5 = t528;
    *(uint8_t*)0x7fff001fedc4 = t529;
    *(uint8_t*)0x7fff001fedc3 = t530;
    *(uint8_t*)0x7fff001fedc2 = t531;
    *(uint8_t*)0x7fff001fedc1 = t532;
    *(uint64_t*)0x7fff001fedc0 = v3789;

    // 0x180e12c5c: cmp r12, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x180e12c6c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3988;

    // 0x180e12c81: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4027;

    // 0x180e12c88: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4040;

    // 0x180e12d67: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4273;

    // 0x180e12dec: cmp r9, rax
    *(bytes<0>*)<sym> = t534;

    // 0x180e12df7: and eax, esi
    *(bytes<0>*)<sym> = t535;

    // 0x180e12e26: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0x4e;
    *(uint8_t*)0x7fff001fed7d = 0xde;
    *(uint8_t*)0x7fff001fed7c = 0xe7;
    *(uint8_t*)0x7fff001fed7b = 0xab;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0x70;
    *(uint64_t*)0x7fff001fed78 = v2866;

    // 0x180e12e3b: and esi, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x180e12e3e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t537;
    *(uint8_t*)0x7fff001fedf6 = t538;
    *(uint8_t*)0x7fff001fedf5 = t539;
    *(uint8_t*)0x7fff001fedf4 = t540;
    *(uint8_t*)0x7fff001fedf3 = t541;
    *(uint8_t*)0x7fff001fedf2 = t542;
    *(uint8_t*)0x7fff001fedf1 = t543;
    *(uint64_t*)0x7fff001fedf0 = v4522;

    // 0x180e12e50: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t544;
    *(uint8_t*)0x7fff001fed56 = t545;
    *(uint8_t*)0x7fff001fed55 = t546;
    *(uint8_t*)0x7fff001fed54 = t547;
    *(uint8_t*)0x7fff001fed53 = t548;
    *(uint8_t*)0x7fff001fed52 = t549;
    *(uint8_t*)0x7fff001fed51 = t550;
    *(uint64_t*)0x7fff001fed50 = v4551;

    // 0x180e12e5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4571;

    // 0x180e12e68: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v4455;

    // 0x180e12e9c: mov ecx, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x180e12ec8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1;
    *(uint8_t*)0x7fff001fee16 = 0x94;
    *(uint8_t*)0x7fff001fee15 = 0x4e;
    *(uint8_t*)0x7fff001fee14 = 0x16;
    *(uint8_t*)0x7fff001fee13 = 0xe7;
    *(uint8_t*)0x7fff001fee12 = 0x50;
    *(uint8_t*)0x7fff001fee11 = 0x6e;
    *(uint64_t*)0x7fff001fee10 = v4688;

    // 0x180e12ed4: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v4703;

    // 0x180e12ee2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t559;
    *(uint8_t*)0x7fff001fede6 = t560;
    *(uint8_t*)0x7fff001fede5 = t561;
    *(uint8_t*)0x7fff001fede4 = t562;
    *(uint8_t*)0x7fff001fede3 = t563;
    *(uint8_t*)0x7fff001fede2 = t564;
    *(uint8_t*)0x7fff001fede1 = t565;
    *(uint64_t*)0x7fff001fede0 = v4716;

    // 0x180e12eed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t566;
    *(uint8_t*)0x7fff001fed5e = t567;
    *(uint8_t*)0x7fff001fed5d = t568;
    *(uint8_t*)0x7fff001fed5c = t569;
    *(uint8_t*)0x7fff001fed5b = t570;
    *(uint8_t*)0x7fff001fed5a = t571;
    *(uint8_t*)0x7fff001fed59 = t572;
    *(uint64_t*)0x7fff001fed58 = v4729;

    // 0x180e12efb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t573;
    *(uint8_t*)0x7fff001fedd6 = t574;
    *(uint8_t*)0x7fff001fedd5 = t575;
    *(uint8_t*)0x7fff001fedd4 = t576;
    *(uint8_t*)0x7fff001fedd3 = t577;
    *(uint8_t*)0x7fff001fedd2 = t578;
    *(uint8_t*)0x7fff001fedd1 = t579;
    *(uint64_t*)0x7fff001fedd0 = v4742;

    // 0x180e12eff: mov eax, dword ptr [r14 + 0x178]
    *(bytes<0>*)<sym> = t580;

    // 0x180e12f06: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t581;
    *(uint8_t*)0x7fff001fee2e = t582;
    *(uint8_t*)0x7fff001fee2d = t583;
    *(uint8_t*)0x7fff001fee2c = t584;
    *(uint8_t*)0x7fff001fee2b = t479;
    *(uint8_t*)0x7fff001fee2a = t480;
    *(uint8_t*)0x7fff001fee29 = t481;
    *(uint64_t*)0x7fff001fee28 = v4756;

    // 0x180e12f19: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4773;

    // 0x180e12f2c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4799;

    // 0x180e12f59: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x6f;
    *(uint8_t*)0x7fff001feda5 = 0xd6;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0x8f;
    *(uint64_t*)0x7fff001feda0 = v4866;

    // 0x180e12fbf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v4987;

    // 0x180e12fef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t592;
    *(uint8_t*)0x7fff001fedbe = t593;
    *(uint8_t*)0x7fff001fedbd = t594;
    *(uint8_t*)0x7fff001fedbc = t595;
    *(uint8_t*)0x7fff001fedbb = t596;
    *(uint8_t*)0x7fff001fedba = t597;
    *(uint8_t*)0x7fff001fedb9 = t598;
    *(uint64_t*)0x7fff001fedb8 = v5055;

    // 0x180e13017: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t599;
    *(uint8_t*)0x7fff001fedc6 = t600;
    *(uint8_t*)0x7fff001fedc5 = t601;
    *(uint8_t*)0x7fff001fedc4 = t602;
    *(uint8_t*)0x7fff001fedc3 = t603;
    *(uint8_t*)0x7fff001fedc2 = t604;
    *(uint8_t*)0x7fff001fedc1 = t605;
    *(uint64_t*)0x7fff001fedc0 = v5120;

    // 0x180e1305a: movzx eax, bl
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x180e1307e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t608;
    *(uint8_t*)0x7fff001fedce = t609;
    *(uint8_t*)0x7fff001fedcd = t610;
    *(uint8_t*)0x7fff001fedcc = t611;
    *(uint8_t*)0x7fff001fedcb = t612;
    *(uint8_t*)0x7fff001fedca = t613;
    *(uint8_t*)0x7fff001fedc9 = t614;
    *(uint64_t*)0x7fff001fedc8 = v5242;

    // 0x180e130be: and r10d, 0xa0c54eb
    *(bytes<0>*)<sym> = t615;

    // 0x180e130c5: cmp r9, rdi
    *(bytes<0>*)<sym> = t616;

    // 0x180e130c8: adc esi, 0
    *(bytes<0>*)<sym> = t617;

    // 0x180e130ce: cmp r9, rdx
    *(bytes<0>*)<sym> = t618;

    // 0x180e130d1: sbb esi, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x180e130d4: add esi, 0xd062a75
    *(bytes<0>*)<sym> = t620;

    // 0x180e13101: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4673;

    // 0x180e1312c: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t621;
    *(uint8_t*)0x7fff001fee2e = t622;
    *(uint8_t*)0x7fff001fee2d = t623;
    *(uint8_t*)0x7fff001fee2c = t624;
    *(uint8_t*)0x7fff001fee2b = t625;
    *(uint8_t*)0x7fff001fee2a = t626;
    *(uint8_t*)0x7fff001fee29 = t627;
    *(uint64_t*)0x7fff001fee28 = v5506;

    // 0x180e1316d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t628;
    *(uint8_t*)0x7fff001fee1e = t629;
    *(uint8_t*)0x7fff001fee1d = t630;
    *(uint8_t*)0x7fff001fee1c = t631;
    *(uint8_t*)0x7fff001fee1b = t632;
    *(uint8_t*)0x7fff001fee1a = t633;
    *(uint8_t*)0x7fff001fee19 = t634;
    *(uint64_t*)0x7fff001fee18 = v5610;

    // 0x180e1317c: cmp rax, 0x50
    *(bytes<0>*)<sym> = t635;

    // 0x180e13187: adc edx, 0
    *(bytes<0>*)<sym> = t636;

    // 0x180e1319e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t637;
    *(uint8_t*)0x7fff001fedfe = t638;
    *(uint8_t*)0x7fff001fedfd = t639;
    *(uint8_t*)0x7fff001fedfc = t640;
    *(uint8_t*)0x7fff001fedfb = t641;
    *(uint8_t*)0x7fff001fedfa = t642;
    *(uint8_t*)0x7fff001fedf9 = t643;
    *(uint64_t*)0x7fff001fedf8 = v5687;

    // 0x180e131fd: mov edx, edi
    *(bytes<0>*)<sym> = t644;

    // 0x180e131ff: and edx, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x180e13206: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13212: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t644;

    // 0x180e13225: mov eax, r13d
    *(bytes<0>*)<sym> = t646;

    // 0x180e13228: and eax, 0x1ffffff
    *(bytes<0>*)<sym> = t647;

    // 0x180e13230: and esi, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x180e13233: and edi, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x180e13242: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13248: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1324e: sub ecx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x180e13254: mov ebx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x180e13256: shl ebx, 6
    *(bytes<0>*)<sym> = t651;

    // 0x180e13259: sub ebx, eax
    *(bytes<0>*)<sym> = t652;

    // 0x180e1327c: imul r8d, eax, 0x33
    *(bytes<0>*)<sym> = t653;

    // 0x180e132a3: add edi, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x180e132a6: add edx, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x180e132ab: adc edx, edi
    *(bytes<0>*)<sym> = t656;

    // 0x180e132ad: mov edi, eax
    *(bytes<0>*)<sym> = t657;

    // 0x180e132af: and edi, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x180e132b2: mov ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x180e132b4: and ecx, 0x928493
    *(bytes<0>*)<sym> = t659;

    // 0x180e132ba: add ecx, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x180e132bc: lea r10d, [rax + 0x1928493]
    *(bytes<0>*)<sym> = t661;

    // 0x180e132c3: and r10d, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x180e132c6: neg ecx
    *(bytes<0>*)<sym> = t663;

    // 0x180e132c8: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x180e132cc: add r8d, 0x1928493
    *(bytes<0>*)<sym> = t665;

    // 0x180e132d3: and r8d, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x180e132dd: mov esi, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x180e132df: and esi, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x180e132e9: and r9d, 0x193bcff
    *(bytes<0>*)<sym> = t669;

    // 0x180e132f2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x180e132f8: cmp r10d, edi
    *(bytes<0>*)<sym> = t671;

    // 0x180e132fb: adc ecx, 0x1c9de7f
    *(bytes<0>*)<sym> = t672;

    // 0x180e13304: sub r12d, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x180e13307: sub r12d, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x180e13314: shl edx, 0xe
    *(bytes<0>*)<sym> = t675;

    // 0x180e1331e: or r8d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x180e13321: and r10d, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x180e13324: and ecx, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x180e1332b: and eax, 0x20af
    *(bytes<0>*)<sym> = t679;

    // 0x180e13330: add r9d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x180e13333: neg r9d
    *(bytes<0>*)<sym> = t681;

    // 0x180e13338: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t682;

    // 0x180e13342: and edx, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x180e13346: cmp r10d, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x180e1334d: or edi, edx
    *(bytes<0>*)<sym> = t685;

    // 0x180e1334f: add edi, eax
    *(bytes<0>*)<sym> = t686;

    // 0x180e13351: cmp ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x180e13358: sub r8d, edi
    *(bytes<0>*)<sym> = t688;

    // 0x180e1335e: add r8d, 0x1057
    *(bytes<0>*)<sym> = t689;

    // 0x180e133a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6560;

    // 0x180e133af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t690;
    *(uint8_t*)0x7fff001fedae = t691;
    *(uint8_t*)0x7fff001fedad = t692;
    *(uint8_t*)0x7fff001fedac = t693;
    *(uint8_t*)0x7fff001fedab = t694;
    *(uint8_t*)0x7fff001fedaa = t695;
    *(uint8_t*)0x7fff001feda9 = t696;
    *(uint64_t*)0x7fff001feda8 = v6577;

    // 0x180e133dc: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e133ee: lea edi, [r8 + rdx]
    *(bytes<0>*)<sym> = t697;

    // 0x180e13403: mov r14d, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x180e13406: and r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t699;

    // 0x180e1341a: and ecx, edi
    *(bytes<0>*)<sym> = t700;

    // 0x180e1341c: and edx, edi
    *(bytes<0>*)<sym> = t700;

    // 0x180e1342a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e13430: cmp ecx, eax
    *(bytes<0>*)<sym> = v6747;

    // 0x180e13436: sub esi, edi
    *(bytes<0>*)<sym> = t701;

    // 0x180e13468: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t702;
    *(uint8_t*)0x7fff001fedee = t703;
    *(uint8_t*)0x7fff001feded = t704;
    *(uint8_t*)0x7fff001fedec = t705;
    *(uint8_t*)0x7fff001fedeb = t706;
    *(uint8_t*)0x7fff001fedea = t707;
    *(uint8_t*)0x7fff001fede9 = t708;
    *(uint64_t*)0x7fff001fede8 = v6877;

    // 0x180e13477: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t709;
    *(uint8_t*)0x7fff001fede6 = t710;
    *(uint8_t*)0x7fff001fede5 = t711;
    *(uint8_t*)0x7fff001fede4 = t712;
    *(uint8_t*)0x7fff001fede3 = t713;
    *(uint8_t*)0x7fff001fede2 = t714;
    *(uint8_t*)0x7fff001fede1 = t715;
    *(uint64_t*)0x7fff001fede0 = v6899;

    // 0x180e1349f: mov r9d, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x180e134a7: and r9d, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x180e134af: mov edx, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x180e134b2: and edx, eax
    *(bytes<0>*)<sym> = t718;

    // 0x180e134b4: add edx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x180e134b6: add eax, r13d
    *(bytes<0>*)<sym> = t720;

    // 0x180e134b9: and eax, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x180e134bb: neg edx
    *(bytes<0>*)<sym> = t722;

    // 0x180e134bd: lea r11d, [rdx + r13]
    *(bytes<0>*)<sym> = t723;

    // 0x180e134c1: add r11d, 0x460cb9
    *(bytes<0>*)<sym> = t724;

    // 0x180e134c8: and r11d, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x180e134d2: mov ebx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x180e134da: and ebx, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x180e134dd: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t728;
    *(uint8_t*)0x7fff001fedd2 = t729;
    *(uint8_t*)0x7fff001fedd1 = t730;
    *(uint32_t*)0x7fff001fedd0 = v7054;

    // 0x180e134e4: and r13d, 0x527138c
    *(bytes<0>*)<sym> = t731;

    // 0x180e134ed: cmp r11d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x180e134f3: cmp eax, r9d
    *(bytes<0>*)<sym> = t733;

    // 0x180e134f6: adc edx, 0x69389c6
    *(bytes<0>*)<sym> = t734;

    // 0x180e134fe: sub eax, r13d
    *(bytes<0>*)<sym> = t735;

    // 0x180e13501: sub eax, ebx
    *(bytes<0>*)<sym> = t736;

    // 0x180e13512: and r9d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x180e13515: and edx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x180e13517: imul eax, edi, 0x1fffffea
    *(bytes<0>*)<sym> = t739;

    // 0x180e1351d: shr esi, 4
    *(bytes<0>*)<sym> = t740;

    // 0x180e13520: and esi, 0x3f
    *(bytes<0>*)<sym> = t741;

    // 0x180e13523: imul esi, esi, 0x1818e353
    *(bytes<0>*)<sym> = t742;

    // 0x180e13529: add esi, eax
    *(bytes<0>*)<sym> = t743;

    // 0x180e1352b: imul eax, r14d, 0x1210b6a
    *(bytes<0>*)<sym> = t744;

    // 0x180e13532: add eax, esi
    *(bytes<0>*)<sym> = t745;

    // 0x180e13538: add ecx, eax
    *(bytes<0>*)<sym> = t746;

    // 0x180e13542: add eax, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x180e1354d: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = t748;

    // 0x180e13555: cmp r15, r10
    *(bytes<0>*)<sym> = t749;

    // 0x180e13558: adc esi, eax
    *(bytes<0>*)<sym> = t750;

    // 0x180e13560: shl esi, 5
    *(bytes<0>*)<sym> = t751;

    // 0x180e13563: or r15d, esi
    *(bytes<0>*)<sym> = t752;

    // 0x180e13566: shl eax, 4
    *(bytes<0>*)<sym> = t753;

    // 0x180e13569: and r15d, 0xd3
    *(bytes<0>*)<sym> = t754;

    // 0x180e13572: cmp r9d, edx
    *(bytes<0>*)<sym> = t755;

    // 0x180e13579: or r13d, ebx
    *(bytes<0>*)<sym> = t756;

    // 0x180e1357c: neg r13d
    *(bytes<0>*)<sym> = t757;

    // 0x180e13581: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t758;

    // 0x180e1358c: and edi, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x180e1358e: or edi, esi
    *(bytes<0>*)<sym> = t760;

    // 0x180e13590: add edi, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x180e13593: or ecx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x180e13595: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t763;

    // 0x180e135a3: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t764;
    *(uint8_t*)0x7fff001fee46 = t765;
    *(uint8_t*)0x7fff001fee45 = t766;
    *(uint8_t*)0x7fff001fee44 = t767;
    *(uint8_t*)0x7fff001fee43 = t768;
    *(uint8_t*)0x7fff001fee42 = t769;
    *(uint8_t*)0x7fff001fee41 = t770;
    *(uint64_t*)0x7fff001fee40 = v7432;

    // 0x180e135aa: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t771;
    *(uint8_t*)0x7fff001fee7e = t772;
    *(uint8_t*)0x7fff001fee7d = t773;
    *(uint8_t*)0x7fff001fee7c = t774;
    *(uint8_t*)0x7fff001fee7b = t775;
    *(uint8_t*)0x7fff001fee7a = t776;
    *(uint8_t*)0x7fff001fee79 = t777;
    *(uint64_t*)0x7fff001fee78 = v7445;

    // 0x180e135b2: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t778;
    *(uint8_t*)0x7fff001feebe = t779;
    *(uint8_t*)0x7fff001feebd = t780;
    *(uint8_t*)0x7fff001feebc = t781;
    *(uint8_t*)0x7fff001feebb = t782;
    *(uint8_t*)0x7fff001feeba = t783;
    *(uint8_t*)0x7fff001feeb9 = t784;
    *(uint64_t*)0x7fff001feeb8 = v7458;

    // 0x180e135ba: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t785;
    *(uint8_t*)0x7fff001feec6 = t786;
    *(uint8_t*)0x7fff001feec5 = t787;
    *(uint8_t*)0x7fff001feec4 = t788;
    *(uint8_t*)0x7fff001feec3 = t789;
    *(uint8_t*)0x7fff001feec2 = t790;
    *(uint8_t*)0x7fff001feec1 = t791;
    *(uint64_t*)0x7fff001feec0 = v7471;

    // 0x180e135c8: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7484;

    // 0x180e135d3: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t792;
    *(uint8_t*)0x7fff001fef66 = t793;
    *(uint8_t*)0x7fff001fef65 = t794;
    *(uint8_t*)0x7fff001fef64 = t795;
    *(uint8_t*)0x7fff001fef63 = t796;
    *(uint8_t*)0x7fff001fef62 = t797;
    *(uint8_t*)0x7fff001fef61 = t798;
    *(uint64_t*)0x7fff001fef60 = v7497;

    // 0x180e135de: sub ecx, edi
    *(bytes<0>*)<sym> = t799;

    // 0x180e135f4: add ecx, 0x69
    *(bytes<0>*)<sym> = t800;

    // 0x180e13614: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t801;
    *(uint8_t*)0x7fff001fefb6 = t802;
    *(uint8_t*)0x7fff001fefb5 = t803;
    *(uint8_t*)0x7fff001fefb4 = t804;
    *(uint8_t*)0x7fff001fefb3 = t805;
    *(uint8_t*)0x7fff001fefb2 = t806;
    *(uint8_t*)0x7fff001fefb1 = t807;
    *(uint64_t*)0x7fff001fefb0 = v7588;

    // 0x180e1369f: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefde = t809;
    *(uint8_t*)0x7fff001fefdd = t810;
    *(uint8_t*)0x7fff001fefdc = t811;
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint64_t*)0x7fff001fefd8 = v7726;

    // 0x180e136e6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v7801;

    // 0x180399f97: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x180399f9c;

    // 0x180399fa4: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x180399fa6;

    // 0x415f93bcff928493: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t822;
    *(uint8_t*)0x415f93bcff928493 = t822;

    // 0x415f93bcff928495: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t823;
    *(uint8_t*)0x415f93bcff928493 = t823;

    // 0x415f93bcff928497: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t824;
    *(uint8_t*)0x415f93bcff928493 = t824;

    // 0x415f93bcff928499: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t825;
    *(uint8_t*)0x415f93bcff928493 = t825;

    // 0x415f93bcff92849b: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t826;
    *(uint8_t*)0x415f93bcff928493 = t826;

    // 0x415f93bcff92849d: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t827;
    *(uint8_t*)0x415f93bcff928493 = t827;

    // 0x415f93bcff92849f: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t828;
    *(uint8_t*)0x415f93bcff928493 = t828;

    // 0x415f93bcff9284a1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t829;
    *(uint8_t*)0x415f93bcff928493 = t829;

    // 0x415f93bcff9284a3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t830;
    *(uint8_t*)0x415f93bcff928493 = t830;

    // 0x415f93bcff9284a5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t831;
    *(uint8_t*)0x415f93bcff928493 = t831;

    // 0x415f93bcff9284a7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t832;
    *(uint8_t*)0x415f93bcff928493 = t832;

    // 0x415f93bcff9284a9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t833;
    *(uint8_t*)0x415f93bcff928493 = t833;

    // 0x415f93bcff9284ab: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t834;
    *(uint8_t*)0x415f93bcff928493 = t834;

    // 0x415f93bcff9284ad: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t835;
    *(uint8_t*)0x415f93bcff928493 = t835;

    // 0x415f93bcff9284af: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t836;
    *(uint8_t*)0x415f93bcff928493 = t836;

    // 0x415f93bcff9284b1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t837;
    *(uint8_t*)0x415f93bcff928493 = t837;

    // 0x415f93bcff9284b3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t838;
    *(uint8_t*)0x415f93bcff928493 = t838;

    // 0x415f93bcff9284b5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t839;
    *(uint8_t*)0x415f93bcff928493 = t839;

    // 0x415f93bcff9284b7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t840;
    *(uint8_t*)0x415f93bcff928493 = t840;

    // 0x415f93bcff9284b9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t841;
    *(uint8_t*)0x415f93bcff928493 = t841;

    // 0x415f93bcff9284bb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t842;
    *(uint8_t*)0x415f93bcff928493 = t842;

    // 0x415f93bcff9284bd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t843;
    *(uint8_t*)0x415f93bcff928493 = t843;

    // 0x415f93bcff9284bf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t844;
    *(uint8_t*)0x415f93bcff928493 = t844;

    // 0x415f93bcff9284c1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t845;
    *(uint8_t*)0x415f93bcff928493 = t845;

    // 0x415f93bcff9284c3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t846;
    *(uint8_t*)0x415f93bcff928493 = t846;

    // 0x415f93bcff9284c5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t847;
    *(uint8_t*)0x415f93bcff928493 = t847;

    // 0x415f93bcff9284c7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t848;
    *(uint8_t*)0x415f93bcff928493 = t848;

    // 0x415f93bcff9284c9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t849;
    *(uint8_t*)0x415f93bcff928493 = t849;

    // 0x415f93bcff9284cb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t850;
    *(uint8_t*)0x415f93bcff928493 = t850;

    // 0x415f93bcff9284cd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t851;
    *(uint8_t*)0x415f93bcff928493 = t851;

    // 0x415f93bcff9284cf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t852;
    *(uint8_t*)0x415f93bcff928493 = t852;

    // 0x415f93bcff9284d1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t853;
    *(uint8_t*)0x415f93bcff928493 = t853;

    // 0x415f93bcff9284d3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t854;
    *(uint8_t*)0x415f93bcff928493 = t854;

    // 0x415f93bcff9284d5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t855;
    *(uint8_t*)0x415f93bcff928493 = t855;

    // 0x415f93bcff9284d7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t856;
    *(uint8_t*)0x415f93bcff928493 = t856;

    // 0x415f93bcff9284d9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t857;
    *(uint8_t*)0x415f93bcff928493 = t857;

    // 0x415f93bcff9284db: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t858;
    *(uint8_t*)0x415f93bcff928493 = t858;

    // 0x415f93bcff9284dd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t859;
    *(uint8_t*)0x415f93bcff928493 = t859;

    // 0x415f93bcff9284df: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t860;
    *(uint8_t*)0x415f93bcff928493 = t860;

    // 0x415f93bcff9284e1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t861;
    *(uint8_t*)0x415f93bcff928493 = t861;

    // 0x415f93bcff9284e3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t862;
    *(uint8_t*)0x415f93bcff928493 = t862;

    // 0x415f93bcff9284e5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t863;
    *(uint8_t*)0x415f93bcff928493 = t863;

    // 0x415f93bcff9284e7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t864;
    *(uint8_t*)0x415f93bcff928493 = t864;
```
