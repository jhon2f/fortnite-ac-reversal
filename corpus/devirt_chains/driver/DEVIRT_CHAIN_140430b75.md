# Devirtualized pseudocode — chain driver_140430b75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140430b75` |
| seed | `0x261d75f2f274e9da` |
| insns_emulated | `3573` |
| expected_insns | `960` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6241 |
| stmts after lifting | 2239 |
| constant-only writes before fold | 1061 |
| constant-only writes after fold  | 1061 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259b8
```

## CSE common sub-expressions

```
    t1 = (0x3 + v2818)
    t2 = (v2921 >> 0x3f)
    t3 = (v2930 >> 0x3f)
    t4 = zext<?>(v2941)
    t5 = concat(extract<63:8>(v2942), (extract<7:0>(v2934) ^ 0x97))
    t6 = zext<?>(v2951)
    t7 = concat(extract<63:8>(v2952), (extract<7:0>(v2934) ^ extract<7:0>(v2923)))
    t8 = concat(extract<63:8>(v2952), ((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)))
    t9 = concat(extract<63:8>(v2952), (((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923)))
   t10 = (v2977 ^ v2975)
   t11 = (v2979 * v2975)
   t12 = (v2990 >> 0x3c)
   t13 = (v2999 >> 0x20)
   t14 = (v3001 >> (zext<64>(extract<7:0>(v2992)) & 0x3f))
   t15 = (v3008 ^ v2986)
   t16 = (v3035 ^ v3022)
   t17 = (v3037 * v3022)
   t18 = (v3048 >> 0x3c)
   t19 = (v3057 >> 0x20)
   t20 = (v3059 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t21 = (v3015 * v2975)
   t22 = (v3066 ^ v3044)
   t23 = (v3077 * v3022)
   t24 = (v3084 ^ v3073)
   t25 = (v3097 ^ v3095)
   t26 = (v3110 * v3095)
   t27 = (v3121 >> 0x3c)
   t28 = (v3130 >> 0x20)
   t29 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t30 = (v3146 ^ v3088)
   t31 = (v3139 ^ v3117)
   t32 = (v3155 * v3095)
   t33 = (v3162 ^ v3073)
   t34 = (v3173 ^ v3166)
   t35 = (v3175 | v3148)
   t36 = (v2932 ^ v3189)
   t37 = (v3191 * v3189)
   t38 = (v3202 >> 0x3c)
   t39 = (v3211 >> 0x20)
   t40 = (v3213 >> (zext<64>(extract<7:0>(v3204)) & 0x3f))
   t41 = (v3220 ^ v3198)
   t42 = (v3227 * v3189)
   t43 = (v3234 ^ v3073)
   t44 = (v3245 ^ v3238)
   t45 = (v3247 | v3182)
   t46 = concat(extract<63:8>(v2952), ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))
   t47 = concat(extract<63:8>(v3254), ((v3259 == 0) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v3254), (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923)))))
   t49 = concat(extract<63:8>(v2934), (extract<7:0>(v2934) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))))
   t50 = concat(extract<63:8>(v2934), ((extract<7:0>(v2934) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))) & (extract<7:0>(v2934) ^ 0x97)))
   t51 = concat(extract<63:8>(v2934), (((extract<7:0>(v2934) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))) & (extract<7:0>(v2934) ^ 0x97)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))))
   t52 = zext<?>(v3294)
   t53 = (v2913 * v3295)
   t54 = (v3336 + v3308)
   t55 = (v3314 - v3453)
   t56 = (v3455 - v3360)
   t57 = (v3463 + v3426)
   t58 = (v3694 - v3453)
   t59 = (v3471 - v3717)
   t60 = (v3729 + v3721)
   t61 = (v3443 * v3739)
   t62 = (v3731 + v3741)
   t63 = (v3717 + v3755)
   t64 = (v3763 + v3696)
   t65 = (v4108 * v3739)
   t66 = (v4141 + v4149)
   t67 = (v4153 - v4179)
   t68 = (v4191 + v4183)
   t69 = (v4820 ^ v4816)
   t70 = (v4822 * v4816)
   t71 = (v4833 >> 0x3c)
   t72 = (v4842 >> 0x20)
   t73 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
   t74 = (v4860 ^ v4858)
   t75 = (v4862 * v4858)
   t76 = (v4873 >> 0x3c)
   t77 = (v4882 >> 0x20)
   t78 = (v4884 >> (zext<64>(extract<7:0>(v4875)) & 0x3f))
   t79 = (v4851 ^ v4829)
   t80 = (v4898 * v4816)
   t81 = (v4891 ^ v4869)
   t82 = (v4909 * v4858)
   t83 = (v4916 ^ v4905)
   t84 = (v4927 ^ v4920)
   t85 = (v4951 ^ v4949)
   t86 = (v4953 * v4949)
   t87 = (v4964 >> 0x3c)
   t88 = (v4973 >> 0x20)
   t89 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t90 = (v4982 ^ v4960)
   t91 = (v4989 * v4949)
   t92 = (v4996 ^ v4905)
   t93 = (v5007 ^ v5000)
   t94 = (v5063 | v5009)
   t95 = concat(extract<63:8>(v5009), ((v5070 == 1) ? 0x1 : 0x0))
   t96 = (v5076 ^ v5074)
   t97 = (v5078 * v5074)
   t98 = (v5089 >> 0x3c)
   t99 = (v5098 >> 0x20)
  t100 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
  t101 = (v5107 ^ v5085)
  t102 = (v5114 * v5074)
  t103 = concat(0x0, (0x1 & ((v5070 == 1) ? 0x1 : 0x0)))
  t104 = (v5121 ^ v4905)
  t105 = (v5139 ^ v5132)
  t106 = concat(0x0, ((v5146 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5164)
  t108 = zext<?>(v5167)
  t109 = (v5190 ^ v5188)
  t110 = (v5192 * v5188)
  t111 = (v5203 >> 0x3c)
  t112 = (v5212 >> 0x20)
  t113 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
  t114 = (v5221 ^ v5199)
  t115 = (v5228 * v5188)
  t116 = (v5235 ^ v4905)
  t117 = (v5239 - v4808)
  t118 = (v5246 - v5059)
  t119 = (v5262 + v5254)
  t120 = (v5264 * v5175)
  t121 = (v5059 + v5272)
  t122 = (v5287 + v4808)
  t123 = (v5291 - v5289)
  t124 = (v5289 + v5314)
  t125 = (v5368 - v5318)
  t126 = concat(extract<63:8>(v5525), (v3293 & 0x1))
  t127 = zext<?>(v5535)
  t128 = (v5370 * v5536)
  t129 = (v5758 - v5272)
  t130 = (v5766 - v5314)
  t131 = (v5774 - v5549)
  t132 = (v5790 + v5782)
  t133 = (v5800 + v5287)
  t134 = (v5808 + v5314)
  t135 = (v5816 + v5549)
  t136 = zext<?>(v5857)
  t137 = zext<?>(v5862)
  t138 = zext<?>(v5870)
  t139 = zext<?>(v5879)
  t140 = zext<?>(v5884)
  t141 = (v5893 >> 0x1b)
  t142 = zext<?>(v5911)
  t143 = zext<?>(v5930)
  t144 = zext<?>(v5938)
  t145 = (v5946 >> 0x1c)
  t146 = zext<?>(v5964)
  t147 = concat(0x0, (((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6025)
  t150 = zext<?>(v6036)
  t151 = zext<?>(v6044)
  t152 = zext<?>(v6053)
  t153 = zext<?>(v6062)
  t154 = (v6054 << 0x1c)
  t155 = (v5939 | v6070)
  t156 = (v5855 >> 0x37)
  t157 = (v6093 >> 0x38)
  t158 = concat(0x600, (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6152)
  t160 = concat(extract<63:8>(v6153), ((v6166 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, ((((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0) & ((v6166 == 1) ? 0x1 : 0x0)))
  t162 = concat(0x0, (((((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0) & ((v6166 == 1) ? 0x1 : 0x0)) | (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0)))
  t163 = concat(0x600, (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6194)
  t165 = zext<?>(v6203)
  t166 = concat(0x0, ((v6217 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, (((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v6243), (extract<7:0>(v6243) + (((((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0) & ((v6166 == 1) ? 0x1 : 0x0)) | (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))))
  t170 = (v6259 & v6077)
  t171 = concat(0x190e, (0xb3 * zext<16>((((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0)))))
  t172 = concat(extract<63:8>(v6243), ((extract<7:0>(v6243) + (((((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0) & ((v6166 == 1) ? 0x1 : 0x0)) | (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))) + extract<7:0>((0xb3 * zext<16>((((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0)))))))
  t173 = zext<?>(v6283)
  t174 = (v6284 << 0x38)
  t175 = (v6261 | v6286)
  t176 = (v6300 | v5031)
  t177 = (v6302 | v4085)
  t178 = (v6327 - v6293)
  t179 = (v6320 * v6329)
  t180 = -(v6293)
  t181 = (v6367 + v6293)
  t182 = (v6371 - v6367)
  t183 = (v6389 - v6367)
  t184 = (v6379 + v6399)
  t185 = (v6391 - v6399)
  t186 = (v6411 * v6421)
  t187 = (v6428 + v6403)
  t188 = (v6478 - v6480)
  t189 = (v6482 * v6490)
  t190 = (v6508 + v6480)
  t191 = zext<?>(v6535)
  t192 = zext<?>(v6543)
  t193 = zext<?>(v6567)
  t194 = (v6600 >> 0x1e)
  t195 = zext<?>(v6609)
  t196 = zext<?>(v6612)
  t197 = concat(0x0, (((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6654)
  t200 = zext<?>(v6665)
  t201 = zext<?>(v6673)
  t202 = zext<?>(v6682)
  t203 = zext<?>(v6691)
  t204 = (v6683 << 0x1e)
  t205 = (v6533 >> 0x3c)
  t206 = concat(0x0, extract<7:0>(v6713))
  t207 = concat(0x0, (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6746)
  t209 = concat(extract<63:8>(v6747), ((v6760 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6760 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6760 == 1) ? 0x1 : 0x0)) | (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v6666), (((~(v6780) & ~(v6784)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6788)
  t214 = zext<?>(v6797)
  t215 = concat(extract<63:8>(v6692), ((v6811 == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, (extract<7:0>(v6713) + (((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6760 == 1) ? 0x1 : 0x0)) | (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))))
  t217 = concat(0x0, ((((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0) & ((v6811 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0) & ((v6811 == 1) ? 0x1 : 0x0)) | (((~(v6780) & ~(v6784)) == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, ((((((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0) & ((v6811 == 1) ? 0x1 : 0x0)) | (((~(v6780) & ~(v6784)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6713)))
  t220 = concat(0x0, ((extract<7:0>(v6713) + (((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6760 == 1) ? 0x1 : 0x0)) | (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))) - ((((((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0) & ((v6811 == 1) ? 0x1 : 0x0)) | (((~(v6780) & ~(v6784)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6713))))
  t221 = (v6863 & v6706)
  t222 = zext<?>(v6873)
  t223 = (v6874 << 0x3c)
  t224 = (v6865 | v6876)
  t225 = (v6890 | v4929)
  t226 = (v6899 - v6883)
  t227 = (v6901 * v6490)
  t228 = (v6909 + v6883)
  t229 = (v6945 - v6943)
  t230 = concat(extract<63:8>(v6706), 0x0)
  t231 = (v6892 | v5009)
  t232 = (0x84ac4 + (v6971 + v6973))
  t233 = concat(0x0, ((v6969 == 0) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v6969 == 0) ? 0x1 : 0x0) & 0x96))
  t235 = (v6421 | v5301)
  t236 = zext<?>(v7073)
  t237 = (v7076 | v7074)
  t238 = (v7078 * v6947)
  t239 = (v7085 + v6943)
  t240 = (v7065 | v7190)
  t241 = (v7192 * v7182)
  t242 = (v7222 - v6883)
  t243 = (v7224 * v6490)
  t244 = (v7232 + v6883)
  t245 = (v7255 * v7257)
  t246 = -(v7288)
  t247 = (v7074 | v7300)
  t248 = (v7302 * v7292)
  t249 = (v7313 * v7288)
  t250 = (v7315 - v7309)
  t251 = (v7319 * v7327)
  t252 = (v7329 + v7309)
  t253 = (v7288 + v7333)
  t254 = -(v7333)
  t255 = (v7402 * v7327)
  t256 = (v7410 - v7418)
  t257 = (v7430 + v7422)
  t258 = (v7418 + v7130)
  t259 = (v7448 + v7440)
  t260 = (v7514 * v7190)
  t261 = (v7504 - v7522)
  t262 = (v7534 + v7526)
  t263 = (v7526 - v7544)
  t264 = (v7140 + v7548)
  t265 = (v7556 * v7327)
  t266 = (v7548 - v7564)
  t267 = (v7576 + v7568)
  t268 = (v7598 + v7522)
  t269 = (v7606 + v7544)
  t270 = (v7614 + v7564)
  t271 = (v7638 + v7630)
  t272 = (v7640 + v6975)
  t273 = (v7822 * v7820)
  t274 = (v7828 >> 0x20)
  t275 = (v7837 >> 0x3c)
  t276 = (v7830 >> (zext<64>(extract<7:0>(v7839)) & 0x3f))
  t277 = (v7846 ^ v7824)
  t278 = (v7855 * v7820)
  t279 = (v7862 ^ v7816)
  t280 = (v7818 << 0x30)
  t281 = (v7873 | v7712)
  t282 = (v7887 * v7866)
  t283 = -(v7889)
  t284 = (v7905 * v7866)
  t285 = (v7911 ^ v7816)
  t286 = (v7913 ^ v7907)
  t287 = (v7927 * v7866)
  t288 = (v7933 - v7929)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<31:0>(v2934)
  t374 = extract<63:56>(v2932)
  t375 = extract<55:48>(v2932)
  t376 = extract<47:40>(v2932)
  t377 = extract<39:32>(v2932)
  t378 = extract<31:24>(v2932)
  t379 = extract<23:16>(v2932)
  t380 = extract<15:8>(v2932)
  t381 = (((extract<7:0>(v2934) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923))))) & (extract<7:0>(v2934) ^ 0x97)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2934) ^ extract<7:0>(v2923)) & (extract<7:0>(v2934) ^ 0x97)) ^ extract<7:0>(v2923)))))
  t382 = zext<?>(v3293)
  t383 = extract<63:56>(v3295)
  t384 = extract<55:48>(v3295)
  t385 = extract<47:40>(v3295)
  t386 = extract<39:32>(v3295)
  t387 = extract<31:24>(v3294)
  t388 = extract<23:16>(v3294)
  t389 = extract<15:8>(v3294)
  t390 = extract<63:56>(v3494)
  t391 = extract<55:48>(v3494)
  t392 = extract<47:40>(v3494)
  t393 = extract<39:32>(v3494)
  t394 = extract<31:24>(v3494)
  t395 = extract<23:16>(v3494)
  t396 = extract<15:8>(v3494)
  t397 = extract<63:56>(v3507)
  t398 = extract<55:48>(v3507)
  t399 = extract<47:40>(v3507)
  t400 = extract<39:32>(v3507)
  t401 = extract<31:24>(v3507)
  t402 = extract<23:16>(v3507)
  t403 = extract<15:8>(v3507)
  t404 = extract<63:56>(v3533)
  t405 = extract<55:48>(v3533)
  t406 = extract<47:40>(v3533)
  t407 = extract<39:32>(v3533)
  t408 = extract<31:24>(v3533)
  t409 = extract<23:16>(v3533)
  t410 = extract<15:8>(v3533)
  t411 = extract<63:56>(v3546)
  t412 = extract<55:48>(v3546)
  t413 = extract<47:40>(v3546)
  t414 = extract<39:32>(v3546)
  t415 = extract<31:24>(v3546)
  t416 = extract<23:16>(v3546)
  t417 = extract<15:8>(v3546)
  t418 = extract<63:56>(v3572)
  t419 = extract<55:48>(v3572)
  t420 = extract<47:40>(v3572)
  t421 = extract<39:32>(v3572)
  t422 = extract<31:24>(v3572)
  t423 = extract<23:16>(v3572)
  t424 = extract<15:8>(v3572)
  t425 = extract<63:56>(v3598)
  t426 = extract<55:48>(v3598)
  t427 = extract<47:40>(v3598)
  t428 = extract<39:32>(v3598)
  t429 = extract<31:24>(v3598)
  t430 = extract<23:16>(v3598)
  t431 = extract<15:8>(v3598)
  t432 = extract<63:56>(v3611)
  t433 = extract<55:48>(v3611)
  t434 = extract<47:40>(v3611)
  t435 = extract<39:32>(v3611)
  t436 = extract<31:24>(v3611)
  t437 = extract<23:16>(v3611)
  t438 = extract<15:8>(v3611)
  t439 = extract<63:56>(v3624)
  t440 = extract<55:48>(v3624)
  t441 = extract<47:40>(v3624)
  t442 = extract<39:32>(v3624)
  t443 = extract<31:24>(v3624)
  t444 = extract<23:16>(v3624)
  t445 = extract<15:8>(v3624)
  t446 = extract<63:56>(v3637)
  t447 = extract<55:48>(v3637)
  t448 = extract<47:40>(v3637)
  t449 = extract<39:32>(v3637)
  t450 = extract<31:24>(v3637)
  t451 = extract<23:16>(v3637)
  t452 = extract<15:8>(v3637)
  t453 = extract<63:56>(v3453)
  t454 = extract<55:48>(v3453)
  t455 = extract<47:40>(v3453)
  t456 = extract<39:32>(v3453)
  t457 = extract<31:24>(v3453)
  t458 = extract<23:16>(v3453)
  t459 = extract<15:8>(v3453)
  t460 = extract<63:56>(v4557)
  t461 = extract<55:48>(v4557)
  t462 = extract<47:40>(v4557)
  t463 = extract<39:32>(v4557)
  t464 = extract<31:24>(v4557)
  t465 = extract<23:16>(v4557)
  t466 = extract<15:8>(v4557)
  t467 = extract<63:56>(v4929)
  t468 = extract<55:48>(v4929)
  t469 = extract<47:40>(v4929)
  t470 = extract<39:32>(v4929)
  t471 = extract<31:24>(v4929)
  t472 = extract<23:16>(v4929)
  t473 = extract<15:8>(v4929)
  t474 = extract<63:56>(v5009)
  t475 = extract<55:48>(v5009)
  t476 = extract<47:40>(v5009)
  t477 = extract<39:32>(v5009)
  t478 = extract<31:24>(v5009)
  t479 = extract<23:16>(v5009)
  t480 = extract<15:8>(v5009)
  t481 = extract<63:56>(v5141)
  t482 = extract<55:48>(v5141)
  t483 = extract<47:40>(v5141)
  t484 = extract<39:32>(v5141)
  t485 = extract<31:24>(v5141)
  t486 = extract<23:16>(v5141)
  t487 = extract<15:8>(v5141)
  t488 = (0x1 & ((v5070 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v5163)
  t490 = (extract<31:0>(v5161) & v5164)
  t491 = extract<63:56>(v5168)
  t492 = extract<55:48>(v5168)
  t493 = extract<47:40>(v5168)
  t494 = extract<39:32>(v5168)
  t495 = extract<31:24>(v5167)
  t496 = extract<23:16>(v5167)
  t497 = extract<15:8>(v5167)
  t498 = (v3293 & 0x1)
  t499 = zext<?>(v5534)
  t500 = extract<63:56>(v5536)
  t501 = extract<55:48>(v5536)
  t502 = extract<47:40>(v5536)
  t503 = extract<39:32>(v5536)
  t504 = extract<31:24>(v5535)
  t505 = extract<23:16>(v5535)
  t506 = extract<15:8>(v5535)
  t507 = extract<63:56>(v5836)
  t508 = extract<55:48>(v5836)
  t509 = extract<47:40>(v5836)
  t510 = extract<39:32>(v5836)
  t511 = extract<31:24>(v5836)
  t512 = extract<23:16>(v5836)
  t513 = extract<15:8>(v5836)
  t514 = extract<31:0>(v5855)
  t515 = (v5857 & 0x400)
  t516 = (v5862 + v5862)
  t517 = extract<31:0>((v5855 + v5860))
  t518 = (v5879 - v5870)
  t519 = (extract<31:0>(v5895) & 0xc0000)
  t520 = (v5879 & 0xfffffff)
  t521 = (v5884 & 0xfffffff)
  t522 = extract<31:0>((v5948 + v5957))
  t523 = (0x400 - v5930)
  t524 = (v5938 - v5930)
  t525 = (v5964 + extract<31:0>(v5989))
  t526 = (v6025 & 0xfffffff)
  t527 = (v6025 - v5911)
  t528 = (v6044 - extract<31:0>(v6006))
  t529 = (0xfffffff & v6053)
  t530 = (0x60000 - v6036)
  t531 = (extract<31:0>(v5948) + extract<31:0>(v5989))
  t532 = (v6152 & 0xfffffff)
  t533 = (v6062 - v6036)
  t534 = (v5911 + extract<31:0>(v6006))
  t535 = -(v6194)
  t536 = (v6203 & 0xfffffff)
  t537 = ((extract<7:0>(v6243) + (((((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0) & ((v6166 == 1) ? 0x1 : 0x0)) | (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))) + extract<7:0>((0xb3 * zext<16>((((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6186) & ~(v6190)) == 1) ? 0x1 : 0x0))))))
  t538 = zext<?>(v6282)
  t539 = extract<63:56>(v6302)
  t540 = extract<55:48>(v6302)
  t541 = extract<47:40>(v6302)
  t542 = extract<39:32>(v6302)
  t543 = extract<31:24>(v6302)
  t544 = extract<23:16>(v6302)
  t545 = extract<15:8>(v6302)
  t546 = extract<63:56>(v6432)
  t547 = extract<55:48>(v6432)
  t548 = extract<47:40>(v6432)
  t549 = extract<39:32>(v6432)
  t550 = extract<31:24>(v6432)
  t551 = extract<23:16>(v6432)
  t552 = extract<15:8>(v6432)
  t553 = extract<63:56>(v6490)
  t554 = extract<55:48>(v6490)
  t555 = extract<47:40>(v6490)
  t556 = extract<39:32>(v6490)
  t557 = extract<63:56>(v6512)
  t558 = extract<55:48>(v6512)
  t559 = extract<47:40>(v6512)
  t560 = extract<39:32>(v6512)
  t561 = extract<31:24>(v6512)
  t562 = extract<23:16>(v6512)
  t563 = extract<15:8>(v6512)
  t564 = extract<31:0>(v6533)
  t565 = (v6543 & 0x3fffffff)
  t566 = extract<31:0>(v6602)
  t567 = -(v6567)
  t568 = (v6609 + extract<31:0>(v6635))
  t569 = (v6654 & 0x3fffffff)
  t570 = (v6654 - v6612)
  t571 = (v6673 - extract<31:0>(v6652))
  t572 = (0x3fffffff & v6682)
  t573 = -(v6665)
  t574 = (extract<31:0>(v6602) + extract<31:0>(v6635))
  t575 = (v6746 & 0x3fffffff)
  t576 = (v6691 - v6665)
  t577 = (v6612 + extract<31:0>(v6652))
  t578 = -(v6788)
  t579 = (v6797 & 0x3fffffff)
  t580 = ((extract<7:0>(v6713) + (((((~(v6629) & ~(v6633)) == 1) ? 0x1 : 0x0) & ((v6760 == 1) ? 0x1 : 0x0)) | (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))) - ((((((~(v6646) & ~(v6650)) == 1) ? 0x1 : 0x0) & ((v6811 == 1) ? 0x1 : 0x0)) | (((~(v6780) & ~(v6784)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6713)))
  t581 = zext<?>(v6872)
  t582 = extract<63:56>(v6975)
  t583 = extract<55:48>(v6975)
  t584 = extract<47:40>(v6975)
  t585 = extract<39:32>(v6975)
  t586 = extract<31:24>(v6975)
  t587 = extract<23:16>(v6975)
  t588 = extract<15:8>(v6975)
  t589 = extract<63:56>(v7001)
  t590 = extract<55:48>(v7001)
  t591 = extract<47:40>(v7001)
  t592 = extract<39:32>(v7001)
  t593 = extract<31:24>(v7001)
  t594 = extract<23:16>(v7001)
  t595 = extract<15:8>(v7001)
  t596 = extract<63:56>(v7014)
  t597 = extract<55:48>(v7014)
  t598 = extract<47:40>(v7014)
  t599 = extract<39:32>(v7014)
  t600 = extract<31:24>(v7014)
  t601 = extract<23:16>(v7014)
  t602 = extract<15:8>(v7014)
  t603 = extract<63:56>(v6921)
  t604 = extract<55:48>(v6921)
  t605 = extract<47:40>(v6921)
  t606 = extract<39:32>(v6921)
  t607 = extract<31:24>(v6921)
  t608 = extract<23:16>(v6921)
  t609 = extract<15:8>(v6921)
  t610 = (((v6969 == 0) ? 0x1 : 0x0) & 0x96)
  t611 = zext<?>(v7072)
  t612 = extract<63:56>(v7089)
  t613 = extract<55:48>(v7089)
  t614 = extract<47:40>(v7089)
  t615 = extract<39:32>(v7089)
  t616 = extract<31:24>(v7089)
  t617 = extract<23:16>(v7089)
  t618 = extract<15:8>(v7089)
  t619 = extract<63:56>(v7203)
  t620 = extract<55:48>(v7203)
  t621 = extract<47:40>(v7203)
  t622 = extract<39:32>(v7203)
  t623 = extract<31:24>(v7203)
  t624 = extract<23:16>(v7203)
  t625 = extract<15:8>(v7203)
  t626 = extract<63:56>(v7236)
  t627 = extract<55:48>(v7236)
  t628 = extract<47:40>(v7236)
  t629 = extract<39:32>(v7236)
  t630 = extract<31:24>(v7236)
  t631 = extract<23:16>(v7236)
  t632 = extract<15:8>(v7236)
  t633 = extract<63:56>(v7269)
  t634 = extract<55:48>(v7269)
  t635 = extract<47:40>(v7269)
  t636 = extract<39:32>(v7269)
  t637 = extract<31:24>(v7269)
  t638 = extract<23:16>(v7269)
  t639 = extract<15:8>(v7269)
  t640 = extract<63:56>(v7361)
  t641 = extract<55:48>(v7361)
  t642 = extract<47:40>(v7361)
  t643 = extract<39:32>(v7361)
  t644 = extract<31:24>(v7361)
  t645 = extract<23:16>(v7361)
  t646 = extract<15:8>(v7361)
  t647 = extract<63:56>(v7462)
  t648 = extract<55:48>(v7462)
  t649 = extract<47:40>(v7462)
  t650 = extract<39:32>(v7462)
  t651 = extract<31:24>(v7462)
  t652 = extract<23:16>(v7462)
  t653 = extract<15:8>(v7462)
  t654 = extract<63:56>(v7694)
  t655 = extract<55:48>(v7694)
  t656 = extract<47:40>(v7694)
  t657 = extract<39:32>(v7694)
  t658 = extract<31:24>(v7694)
  t659 = extract<23:16>(v7694)
  t660 = extract<15:8>(v7694)
  t661 = extract<63:56>(v7702)
  t662 = extract<55:48>(v7702)
  t663 = extract<47:40>(v7702)
  t664 = extract<39:32>(v7702)
  t665 = extract<31:24>(v7702)
  t666 = extract<23:16>(v7702)
  t667 = extract<15:8>(v7702)
  t668 = extract<63:56>(v7734)
  t669 = extract<55:48>(v7734)
  t670 = extract<47:40>(v7734)
  t671 = extract<39:32>(v7734)
  t672 = extract<31:24>(v7734)
  t673 = extract<23:16>(v7734)
  t674 = extract<15:8>(v7734)
  t675 = extract<63:56>(v7732)
  t676 = extract<55:48>(v7732)
  t677 = extract<47:40>(v7732)
  t678 = extract<39:32>(v7732)
  t679 = extract<31:24>(v7732)
  t680 = extract<23:16>(v7732)
  t681 = extract<15:8>(v7732)
  t682 = extract<7:0>(v7880)
  t683 = (0x2 * extract<7:0>(v7880))
  t684 = (0x3 * extract<7:0>(v7880))
  t685 = (0x4 * extract<7:0>(v7880))
  t686 = (0x5 * extract<7:0>(v7880))
  t687 = (0x6 * extract<7:0>(v7880))
  t688 = (0x7 * extract<7:0>(v7880))
  t689 = (0x8 * extract<7:0>(v7880))
  t690 = (0x9 * extract<7:0>(v7880))
  t691 = (0xa * extract<7:0>(v7880))
  t692 = (0xb * extract<7:0>(v7880))
  t693 = (0xc * extract<7:0>(v7880))
  t694 = (0xd * extract<7:0>(v7880))
  t695 = (0xe * extract<7:0>(v7880))
  t696 = (0xf * extract<7:0>(v7880))
  t697 = (0x10 * extract<7:0>(v7880))
  t698 = (0x11 * extract<7:0>(v7880))
  t699 = (0x12 * extract<7:0>(v7880))
  t700 = (0x13 * extract<7:0>(v7880))
  t701 = (0x14 * extract<7:0>(v7880))
  t702 = (0x15 * extract<7:0>(v7880))
  t703 = (0x16 * extract<7:0>(v7880))
  t704 = (0x17 * extract<7:0>(v7880))
  t705 = (0x18 * extract<7:0>(v7880))
  t706 = (0x19 * extract<7:0>(v7880))
  t707 = (0x1a * extract<7:0>(v7880))
  t708 = (0x1b * extract<7:0>(v7880))
  t709 = (0x1c * extract<7:0>(v7880))
  t710 = (0x1d * extract<7:0>(v7880))
  t711 = (0x1e * extract<7:0>(v7880))
  t712 = (0x1f * extract<7:0>(v7880))
  t713 = (0x20 * extract<7:0>(v7880))
  t714 = (0x21 * extract<7:0>(v7880))
  t715 = (0x22 * extract<7:0>(v7880))
  t716 = (0x23 * extract<7:0>(v7880))
  t717 = (0x24 * extract<7:0>(v7880))
  t718 = (0x25 * extract<7:0>(v7880))
  t719 = (0x26 * extract<7:0>(v7880))
  t720 = (0x27 * extract<7:0>(v7880))
  t721 = (0x28 * extract<7:0>(v7880))
  t722 = (0x29 * extract<7:0>(v7880))
  t723 = (0x2a * extract<7:0>(v7880))
  t724 = (0x2b * extract<7:0>(v7880))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f000ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14071ece4: mov rbp, rsp
    rbp = v2783;

    // 0x14071ecee: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14071ecfa: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14071ed02: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x14071ed4d: mov rcx, rsi
    rcx = v2893;

    // 0x14071ed60: lea rcx, [r9 + 3]
    rcx = t1;

    // 0x14071ed64: shr rcx, 0x3f
    rcx = t2;

    // 0x14071ed68: mov rdi, r9
    rdi = v2818;

    // 0x14071ed6b: mov rax, r9
    rax = v2818;

    // 0x14071ed6e: shr rdi, 0x3f
    rdi = t3;

    // 0x14071ed72: mov ebx, edi
    rbx = t4;

    // 0x14071ed74: xor bl, r8b
    rbx = t5;

    // 0x14071ed77: mov r9d, edi
    r9 = t6;

    // 0x14071ed7a: xor r9b, cl
    r9 = t7;

    // 0x14071ed7d: and r9b, bl
    r9 = t8;

    // 0x14071ed80: xor r9b, cl
    r9 = t9;

    // 0x14071ed8d: mov r14, rax
    r14 = v2932;

    // 0x14071ed90: xor r14, r11
    r14 = t10;

    // 0x14071ed93: imul r14, r11
    r14 = t11;

    // 0x14071ed97: mov rcx, r14
    rcx = v2986;

    // 0x14071ed9a: shr rcx, 0x3c
    rcx = t12;

    // 0x14071ed9e: mov r10, r14
    r10 = v2986;

    // 0x14071eda1: shr r10, 0x20
    r10 = t13;

    // 0x14071eda5: shr r10, cl
    r10 = t14;

    // 0x14071eda8: xor r10, r14
    r10 = t15;

    // 0x14071edb9: mov r12, rax
    r12 = v2932;

    // 0x14071edbc: xor r12, r15
    r12 = t16;

    // 0x14071edbf: imul r12, r15
    r12 = t17;

    // 0x14071edc3: mov rcx, r12
    rcx = v3044;

    // 0x14071edc6: shr rcx, 0x3c
    rcx = t18;

    // 0x14071edca: mov r14, r12
    r14 = v3044;

    // 0x14071edcd: shr r14, 0x20
    r14 = t19;

    // 0x14071edd1: shr r14, cl
    r14 = t20;

    // 0x14071edd4: imul r10, r11
    r10 = t21;

    // 0x14071edd8: xor r14, r12
    r14 = t22;

    // 0x14071eddb: imul r14, r15
    r14 = t23;

    // 0x14071eddf: xor r14, r10
    r14 = t24;

    // 0x14071edec: mov r15, rax
    r15 = v2932;

    // 0x14071edf6: xor r15, r11
    r15 = t25;

    // 0x14071edf9: imul r15, r11
    r15 = t26;

    // 0x14071edfd: mov rcx, r15
    rcx = v3117;

    // 0x14071ee00: shr rcx, 0x3c
    rcx = t27;

    // 0x14071ee04: mov r12, r15
    r12 = v3117;

    // 0x14071ee07: shr r12, 0x20
    r12 = t28;

    // 0x14071ee0b: shr r12, cl
    r12 = t29;

    // 0x14071ee18: xor rcx, r14
    rcx = t30;

    // 0x14071ee1b: xor r12, r15
    r12 = t31;

    // 0x14071ee1e: imul r12, r11
    r12 = t32;

    // 0x14071ee22: xor r12, r10
    r12 = t33;

    // 0x14071ee2f: xor r11, r12
    r11 = t34;

    // 0x14071ee32: or r11, rcx
    r11 = t35;

    // 0x14071ee3f: xor rax, r14
    rax = t36;

    // 0x14071ee42: imul rax, r14
    rax = t37;

    // 0x14071ee46: mov rcx, rax
    rcx = v3198;

    // 0x14071ee49: shr rcx, 0x3c
    rcx = t38;

    // 0x14071ee4d: mov r12, rax
    r12 = v3198;

    // 0x14071ee50: shr r12, 0x20
    r12 = t39;

    // 0x14071ee54: shr r12, cl
    r12 = t40;

    // 0x14071ee57: xor r12, rax
    r12 = t41;

    // 0x14071ee5a: imul r12, r14
    r12 = t42;

    // 0x14071ee5e: xor r12, r10
    r12 = t43;

    // 0x14071ee6b: xor rcx, r12
    rcx = t44;

    // 0x14071ee6e: or rcx, r11
    rcx = t45;

    // 0x14071ee71: not r9b
    r9 = t46;

    // 0x14071ee74: setne cl
    rcx = t47;

    // 0x14071ee77: and cl, r9b
    rcx = t48;

    // 0x14071ee7a: xor dil, cl
    rdi = t49;

    // 0x14071ee7d: and dil, bl
    rdi = t50;

    // 0x14071ee80: xor dil, cl
    rdi = t51;

    // 0x14071ee83: movzx eax, dil
    rax = t52;

    // 0x14071ee8b: imul rdx, rax
    rdx = t53;

    // 0x14071ee96: mov r10, qword ptr [rbp - 0x60]
    r10 = v2805;

    // 0x14071ee9a: mov rcx, r10
    rcx = v3314;

    // 0x14071eeb0: add rax, rdx
    rax = t54;

    // 0x14071eeb3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2869;

    // 0x14071eeb7: imul rax, rdx
    rax = v3344;

    // 0x14071eef1: mov r12, r9
    r12 = v3409;

    // 0x14071ef15: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x14071ef19: mov r15, qword ptr [rbx + 0x100]
    r15 = v2055;

    // 0x14071ef20: sub r10, r15
    r10 = t55;

    // 0x14071ef23: sub r10, r11
    r10 = t56;

    // 0x14071ef26: add r10, r9
    r10 = t57;

    // 0x14071ef29: mov r8, rbx
    r8 = v3451;

    // 0x14071ef2c: mov rsi, qword ptr [rbx]
    rsi = v2710;

    // 0x14071ef33: mov rsi, qword ptr [rbx + 8]
    rsi = v2048;

    // 0x14071ef3b: mov rsi, qword ptr [rbx + 0x30]
    rsi = v2050;

    // 0x14071ef4e: mov rsi, qword ptr [rbx + 0x50]
    rsi = v2054;

    // 0x14071ef59: mov rsi, qword ptr [rbx + 0x88]
    rsi = v2058;

    // 0x14071ef67: mov rsi, qword ptr [rbx + 0xa8]
    rsi = v2315;

    // 0x14071ef72: mov rsi, qword ptr [rbx + 0xe8]
    rsi = v2051;

    // 0x14071ef80: mov rsi, qword ptr [rbx + 0xf0]
    rsi = v2406;

    // 0x14071ef8e: mov rsi, qword ptr [rbx + 0xf8]
    rsi = v2053;

    // 0x14071ef99: mov rsi, qword ptr [rbx + 0x150]
    rsi = v2403;

    // 0x14071efa4: mov rbx, qword ptr [rbx + 0x158]
    rbx = v2059;

    // 0x14071efb2: mov rbx, qword ptr [r8 + 0x170]
    rbx = v2049;

    // 0x14071efc0: mov rsi, qword ptr [r8 + 0x198]
    rsi = v2729;

    // 0x14071efe9: mov r14, rdi
    r14 = v3686;

    // 0x14071efec: mov rsi, r15
    rsi = v3453;

    // 0x14071eff6: sub r14, r15
    r14 = t58;

    // 0x14071eff9: imul r14, r12
    r14 = v3709;

    // 0x14071effd: sub r10, r14
    r10 = t59;

    // 0x14071f00a: add r15, r10
    r15 = t60;

    // 0x14071f00d: mov r13, qword ptr [rbp - 0x20]
    r13 = v3295;

    // 0x14071f011: imul rcx, r13
    rcx = t61;

    // 0x14071f015: add r15, rcx
    r15 = t62;

    // 0x14071f025: add r14, rbx
    r14 = t63;

    // 0x14071f028: add r14, rsi
    r14 = t64;

    // 0x14071f02b: imul r15, rdx
    r15 = v3745;

    // 0x14071f03d: mov r10, r9
    r10 = v3783;

    // 0x14071f040: xor r10, r14
    r10 = v3785;

    // 0x14071f047: mov rcx, r10
    rcx = v3796;

    // 0x14071f04e: mov r15, r10
    r15 = v3796;

    // 0x14071f055: shr r15, cl
    r15 = v3811;

    // 0x14071f065: mov r10, r9
    r10 = v3783;

    // 0x14071f068: xor r10, r12
    r10 = v3832;

    // 0x14071f06f: mov rcx, r10
    rcx = v3843;

    // 0x14071f076: mov r8, r10
    r8 = v3843;

    // 0x14071f098: mov r14, r9
    r14 = v3783;

    // 0x14071f09b: xor r14, r10
    r14 = v3894;

    // 0x14071f0a2: mov rcx, r14
    rcx = v3905;

    // 0x14071f0a9: mov r12, r14
    r12 = v3905;

    // 0x14071f0de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3559;

    // 0x14071f0eb: or r10, rcx
    r10 = v3936;

    // 0x14071f0fc: mov r15, r9
    r15 = v3783;

    // 0x14071f0ff: xor r15, r10
    r15 = v4006;

    // 0x14071f106: mov rcx, r15
    rcx = v4017;

    // 0x14071f10d: mov r12, r15
    r12 = v4017;

    // 0x14071f139: mov r14, rcx
    r14 = v4078;

    // 0x14071f146: mov r12, qword ptr [rbp - 0x18]
    r12 = v2820;

    // 0x14071f15d: imul rax, r14
    rax = v3982;

    // 0x14071f161: mov r15, r14
    r15 = v4085;

    // 0x14071f16e: imul r10, r13
    r10 = t65;

    // 0x14071f172: add rcx, r10
    rcx = t66;

    // 0x14071f17b: mov r13, qword ptr [rbp - 0x30]
    r13 = v3409;

    // 0x14071f17f: imul rdi, r13
    rdi = v4169;

    // 0x14071f183: sub rcx, rdi
    rcx = t67;

    // 0x14071f190: add rdx, rcx
    rdx = t68;

    // 0x14071f193: mov r14, rdx
    r14 = v4193;

    // 0x14071f1e1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2869;

    // 0x14071f1e5: imul rdx, rbx
    rdx = v4266;

    // 0x14071f1fd: mov rsi, r9
    rsi = v3783;

    // 0x14071f200: xor rsi, rdx
    rsi = v4317;

    // 0x14071f207: mov rcx, rsi
    rcx = v4328;

    // 0x14071f20e: mov rax, rsi
    rax = v4328;

    // 0x14071f225: mov rdi, r9
    rdi = v3783;

    // 0x14071f228: mov r12, r9
    r12 = v3783;

    // 0x14071f22b: xor rdi, rsi
    rdi = v4364;

    // 0x14071f232: mov rcx, rdi
    rcx = v4377;

    // 0x14071f239: mov r10, rdi
    r10 = v4377;

    // 0x14071f24e: mov r11, r10
    r11 = v4417;

    // 0x14071f25b: mov rsi, r9
    rsi = v3783;

    // 0x14071f25e: xor rsi, rdx
    rsi = v4423;

    // 0x14071f265: mov rcx, rsi
    rcx = v4434;

    // 0x14071f26c: mov r10, rsi
    r10 = v4434;

    // 0x14071f297: mov rsi, r9
    rsi = v3783;

    // 0x14071f29a: xor rsi, rdx
    rsi = v4490;

    // 0x14071f2a1: mov rcx, rsi
    rcx = v4501;

    // 0x14071f2a8: mov r10, rsi
    r10 = v4501;

    // 0x14071f2c9: imul r14, rbx
    r14 = v4201;

    // 0x14071f2fe: mov r10, r9
    r10 = v3783;

    // 0x14071f301: xor r10, rdi
    r10 = v4616;

    // 0x14071f308: mov rcx, r10
    rcx = v4627;

    // 0x14071f30f: mov r14, r10
    r14 = v4627;

    // 0x14071f341: mov rdi, r9
    rdi = v3783;

    // 0x14071f344: xor rdi, rax
    rdi = v4693;

    // 0x14071f34b: mov rcx, rdi
    rcx = v4704;

    // 0x14071f352: mov r11, rdi
    r11 = v4704;

    // 0x14071f378: mov rax, r11
    rax = v4762;

    // 0x14071f37b: sub rax, rdx
    rax = v4784;

    // 0x14071f38b: imul r14, r15
    r14 = v4796;

    // 0x14071f38f: add r14, rdx
    r14 = v4804;

    // 0x14071f39c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3598;

    // 0x14071f3a0: mov rsi, r9
    rsi = v4818;

    // 0x14071f3a3: xor rsi, rdx
    rsi = t69;

    // 0x14071f3a6: imul rsi, rdx
    rsi = t70;

    // 0x14071f3aa: mov rcx, rsi
    rcx = v4829;

    // 0x14071f3ad: shr rcx, 0x3c
    rcx = t71;

    // 0x14071f3b1: mov rax, rsi
    rax = v4829;

    // 0x14071f3b4: shr rax, 0x20
    rax = t72;

    // 0x14071f3b8: shr rax, cl
    rax = t73;

    // 0x14071f3c5: mov r8, r9
    r8 = v4818;

    // 0x14071f3c8: xor r8, rdi
    r8 = t74;

    // 0x14071f3cb: imul r8, rdi
    r8 = t75;

    // 0x14071f3cf: mov rcx, r8
    rcx = v4869;

    // 0x14071f3d2: shr rcx, 0x3c
    rcx = t76;

    // 0x14071f3d6: mov r10, r8
    r10 = v4869;

    // 0x14071f3d9: shr r10, 0x20
    r10 = t77;

    // 0x14071f3dd: shr r10, cl
    r10 = t78;

    // 0x14071f3e0: xor rax, rsi
    rax = t79;

    // 0x14071f3e3: imul rax, rdx
    rax = t80;

    // 0x14071f3e7: xor r10, r8
    r10 = t81;

    // 0x14071f3ea: imul r10, rdi
    r10 = t82;

    // 0x14071f3ee: xor r10, rax
    r10 = t83;

    // 0x14071f3fb: xor rcx, r10
    rcx = t84;

    // 0x14071f3fe: mov r8, rcx
    r8 = v4929;

    // 0x14071f412: mov rsi, r9
    rsi = v4818;

    // 0x14071f415: xor rsi, rdx
    rsi = t85;

    // 0x14071f418: imul rsi, rdx
    rsi = t86;

    // 0x14071f41c: mov rcx, rsi
    rcx = v4960;

    // 0x14071f41f: shr rcx, 0x3c
    rcx = t87;

    // 0x14071f423: mov rdi, rsi
    rdi = v4960;

    // 0x14071f426: shr rdi, 0x20
    rdi = t88;

    // 0x14071f42a: shr rdi, cl
    rdi = t89;

    // 0x14071f42d: xor rdi, rsi
    rdi = t90;

    // 0x14071f430: imul rdi, rdx
    rdi = t91;

    // 0x14071f434: xor rdi, rax
    rdi = t92;

    // 0x14071f441: xor rdx, rdi
    rdx = t93;

    // 0x14071f44b: mov r15, qword ptr [rbp - 0x18]
    r15 = v2820;

    // 0x14071f469: imul rbx, rcx
    rbx = v5051;

    // 0x14071f46d: mov rcx, r8
    rcx = v4936;

    // 0x14071f470: or rcx, rdx
    rcx = t94;

    // 0x14071f473: sete dl
    rdx = t95;

    // 0x14071f480: mov r8, r9
    r8 = v4818;

    // 0x14071f483: xor r8, rdi
    r8 = t96;

    // 0x14071f486: imul r8, rdi
    r8 = t97;

    // 0x14071f48a: mov rcx, r8
    rcx = v5085;

    // 0x14071f48d: shr rcx, 0x3c
    rcx = t98;

    // 0x14071f491: mov r10, r8
    r10 = v5085;

    // 0x14071f494: shr r10, 0x20
    r10 = t99;

    // 0x14071f498: shr r10, cl
    r10 = t100;

    // 0x14071f49b: xor r10, r8
    r10 = t101;

    // 0x14071f49e: imul r10, rdi
    r10 = t102;

    // 0x14071f4a2: and r13b, dl
    r13 = t103;

    // 0x14071f4a5: xor r10, rax
    r10 = t104;

    // 0x14071f4b2: xor rcx, r10
    rcx = t105;

    // 0x14071f4c1: sete dl
    rdx = t106;

    // 0x14071f4c4: movzx ecx, r13b
    rcx = t107;

    // 0x14071f4c8: and edx, ecx
    rdx = t108;

    // 0x14071f4ca: mov rsi, rdx
    rsi = v5168;

    // 0x14071f4db: mov r8, r9
    r8 = v4818;

    // 0x14071f4de: xor r8, rdx
    r8 = t109;

    // 0x14071f4e1: imul r8, rdx
    r8 = t110;

    // 0x14071f4e5: mov rcx, r8
    rcx = v5199;

    // 0x14071f4e8: shr rcx, 0x3c
    rcx = t111;

    // 0x14071f4ec: mov rdi, r8
    rdi = v5199;

    // 0x14071f4ef: shr rdi, 0x20
    rdi = t112;

    // 0x14071f4f3: shr rdi, cl
    rdi = t113;

    // 0x14071f4f6: xor rdi, r8
    rdi = t114;

    // 0x14071f4f9: imul rdi, rdx
    rdi = t115;

    // 0x14071f4fd: xor rdi, rax
    rdi = t116;

    // 0x14071f500: sub rdi, r14
    rdi = t117;

    // 0x14071f503: sub rdi, rbx
    rdi = t118;

    // 0x14071f510: add r11, rdi
    r11 = t119;

    // 0x14071f513: imul r11, rsi
    r11 = t120;

    // 0x14071f517: mov r13, qword ptr [rbp - 0x10]
    r13 = v2869;

    // 0x14071f521: lea r8, [rbx + r11]
    r8 = t121;

    // 0x14071f525: lea rdi, [r8 + r14]
    rdi = t122;

    // 0x14071f533: sub r9, rdi
    r9 = t123;

    // 0x14071f53d: imul r9, rax
    r9 = v5293;

    // 0x14071f541: add rdi, r9
    rdi = t124;

    // 0x14071f54e: mov rdx, r12
    rdx = v4368;

    // 0x14071f551: mov r15, r12
    r15 = v4368;

    // 0x14071f554: xor r15, r10
    r15 = v5326;

    // 0x14071f55b: mov rcx, r15
    rcx = v5339;

    // 0x14071f562: mov rax, r15
    rax = v5339;

    // 0x14071f576: sub rsi, rdi
    rsi = t125;

    // 0x14071f58a: mov r15, r12
    r15 = v4368;

    // 0x14071f58d: xor r15, r10
    r15 = v5389;

    // 0x14071f594: mov rcx, r15
    rcx = v5400;

    // 0x14071f59b: mov rdi, r15
    rdi = v5400;

    // 0x14071f5b9: mov r15, r12
    r15 = v4368;

    // 0x14071f5bc: xor r15, r10
    r15 = v5447;

    // 0x14071f5c3: mov rcx, r15
    rcx = v5458;

    // 0x14071f5ca: mov r12, r15
    r12 = v5458;

    // 0x14071f5f8: mov r10, r13
    r10 = v5276;

    // 0x14071f5fb: mov r15, qword ptr [rbp - 0x20]
    r15 = v3295;

    // 0x14071f5ff: and r15b, r10b
    r15 = t126;

    // 0x14071f602: movzx r15d, r15b
    r15 = t127;

    // 0x14071f60a: imul rsi, r15
    rsi = t128;

    // 0x14071f622: mov r15, rdx
    r15 = v5328;

    // 0x14071f62c: xor r15, r10
    r15 = v5569;

    // 0x14071f633: mov rcx, r15
    rcx = v5591;

    // 0x14071f63a: mov r12, r15
    r12 = v5591;

    // 0x14071f662: mov r12, r10
    r12 = v5655;

    // 0x14071f66f: mov r15, rdx
    r15 = v5328;

    // 0x14071f672: xor r15, r10
    r15 = v5659;

    // 0x14071f679: mov rcx, r15
    rcx = v5670;

    // 0x14071f680: mov rdx, r15
    rdx = v5670;

    // 0x14071f6a6: mov rax, rdx
    rax = v5730;

    // 0x14071f6af: sub rax, r11
    rax = t129;

    // 0x14071f6b2: sub rax, r9
    rax = t130;

    // 0x14071f6b5: sub rax, rsi
    rax = t131;

    // 0x14071f6c2: add rcx, rax
    rcx = t132;

    // 0x14071f6c9: add r14, r8
    r14 = t133;

    // 0x14071f6cc: add r14, r9
    r14 = t134;

    // 0x14071f6cf: add r14, rsi
    r14 = t135;

    // 0x14071f6d6: add r14, rcx
    r14 = v5824;

    // 0x14071f6dd: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3546;

    // 0x14071f6e4: mov eax, r12d
    rax = t136;

    // 0x14071f6e7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3520;

    // 0x14071f6ee: and eax, ecx
    rax = t137;

    // 0x14071f6f0: add eax, eax
    rax = t138;

    // 0x14071f6f2: lea r14d, [r12 + rcx]
    r14 = t139;

    // 0x14071f6f6: mov edi, r14d
    rdi = t139;

    // 0x14071f6f9: sub r14d, eax
    r14 = t140;

    // 0x14071f6fc: mov rsi, r12
    rsi = v5855;

    // 0x14071f6ff: shr rsi, 0x1b
    rsi = t141;

    // 0x14071f703: mov rax, rcx
    rax = v5860;

    // 0x14071f70a: and esi, eax
    rsi = t142;

    // 0x14071f717: and edi, r9d
    rdi = t143;

    // 0x14071f71a: and r14d, r9d
    r14 = t144;

    // 0x14071f71d: mov r15, r12
    r15 = v5855;

    // 0x14071f720: shr r15, 0x1c
    r15 = t145;

    // 0x14071f724: mov rax, rcx
    rax = v5860;

    // 0x14071f72b: lea r10d, [r15 + rax]
    r10 = t146;

    // 0x14071f737: seta r8b
    r8 = t147;

    // 0x14071f740: seta dl
    rdx = t148;

    // 0x14071f743: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4219;

    // 0x14071f74a: mov r11, qword ptr [rbp - 0x98]
    r11 = v4298;

    // 0x14071f751: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4557;

    // 0x14071f75c: add r10d, r8d
    r10 = t149;

    // 0x14071f75f: mov edi, r10d
    rdi = t149;

    // 0x14071f762: and edi, r9d
    rdi = t150;

    // 0x14071f765: sub r10d, esi
    r10 = t151;

    // 0x14071f768: sub r10d, edx
    r10 = t152;

    // 0x14071f76b: and r9d, r10d
    r9 = t153;

    // 0x14071f76e: shl r10, 0x1c
    r10 = t154;

    // 0x14071f772: or r14, r10
    r14 = t155;

    // 0x14071f775: mov r10, rcx
    r10 = v5860;

    // 0x14071f77c: mov r11, r12
    r11 = v5855;

    // 0x14071f77f: shr r12, 0x37
    r12 = t156;

    // 0x14071f78a: shr r11, 0x38
    r11 = t157;

    // 0x14071f78e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2820;

    // 0x14071f79d: seta al
    rax = t158;

    // 0x14071f7a0: add r15d, r8d
    r15 = t159;

    // 0x14071f7aa: sete r15b
    r15 = t160;

    // 0x14071f7ae: and r8b, r15b
    r8 = t161;

    // 0x14071f7b1: or r8b, al
    r8 = t162;

    // 0x14071f7b7: seta al
    rax = t163;

    // 0x14071f7ba: add esi, edx
    rsi = t164;

    // 0x14071f7bc: neg esi
    rsi = t165;

    // 0x14071f7c4: sete cl
    rcx = t166;

    // 0x14071f7c7: and dl, cl
    rdx = t167;

    // 0x14071f7c9: or dl, al
    rdx = t168;

    // 0x14071f7cb: add dl, r12b
    rdx = t168;

    // 0x14071f7ce: add r11b, r10b
    r11 = v6116;

    // 0x14071f7d1: add r11b, r8b
    r11 = t169;

    // 0x14071f7de: and rsi, r14
    rsi = t170;

    // 0x14071f7e3: mul dl
    rax = t171;

    // 0x14071f7e5: add r11b, al
    r11 = t172;

    // 0x14071f7e8: movzx eax, r11b
    rax = t173;

    // 0x14071f7ec: shl rax, 0x38
    rax = t174;

    // 0x14071f7f0: or rsi, rax
    rsi = t175;

    // 0x14071f7f3: mov rax, qword ptr [rbp - 0x30]
    rax = v5168;

    // 0x14071f7f7: or rax, qword ptr [rbp - 0x88]
    rax = t176;

    // 0x14071f802: or rax, qword ptr [rbp - 0x68]
    rax = t177;

    // 0x14071f806: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3494;

    // 0x14071f80a: sub rdi, rsi
    rdi = t178;

    // 0x14071f80d: mov r8, r13
    r8 = v6123;

    // 0x14071f819: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3663;

    // 0x14071f820: mov rdx, r12
    rdx = v6356;

    // 0x14071f826: imul rax, rdi
    rax = t179;

    // 0x14071f82a: sub rdx, rsi
    rdx = t180;

    // 0x14071f82d: lea rcx, [rax + rsi]
    rcx = t181;

    // 0x14071f831: sub rdx, rax
    rdx = t182;

    // 0x14071f834: mov rsi, rdi
    rsi = v6329;

    // 0x14071f837: sub rsi, rax
    rsi = t183;

    // 0x14071f83a: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6381;

    // 0x14071f83f: add rcx, rdx
    rcx = t184;

    // 0x14071f842: sub rsi, rdx
    rsi = t185;

    // 0x14071f845: mov r13, qword ptr [rbp - 0x10]
    r13 = v5701;

    // 0x14071f849: or r13, qword ptr [rbp - 0x20]
    r13 = v5536;

    // 0x14071f84d: imul rsi, r13
    rsi = t186;

    // 0x14071f851: add rsi, rcx
    rsi = t187;

    // 0x14071f858: mov rax, r8
    rax = v6337;

    // 0x14071f867: or rdx, qword ptr [rbp - 0x40]
    rdx = v2839;

    // 0x14071f86b: mov rax, qword ptr [rbp - 0x50]
    rax = v3507;

    // 0x14071f86f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3533;

    // 0x14071f876: sub rax, rcx
    rax = t188;

    // 0x14071f879: or rdx, r13
    rdx = v6421;

    // 0x14071f880: imul rax, rdx
    rax = t189;

    // 0x14071f884: add rax, rcx
    rax = t190;

    // 0x14071f88e: mov r14, qword ptr [rbp - 0x70]
    r14 = v3611;

    // 0x14071f892: or eax, r14d
    rax = t191;

    // 0x14071f895: lea edx, [r12 + r14]
    rdx = t192;

    // 0x14071f899: mov ecx, edx
    rcx = t192;

    // 0x14071f8a7: and ecx, esi
    rcx = t193;

    // 0x14071f8ab: mov r8, r12
    r8 = v6356;

    // 0x14071f8b8: mov rdi, r14
    rdi = v6533;

    // 0x14071f8bb: shr rdi, 0x1e
    rdi = t194;

    // 0x14071f8bf: lea r11d, [r8 + rdi]
    r11 = t195;

    // 0x14071f8c3: or r8d, edi
    r8 = t196;

    // 0x14071f8ca: seta bl
    rbx = t197;

    // 0x14071f8d2: seta r9b
    r9 = t198;

    // 0x14071f8d6: add r11d, ebx
    r11 = t199;

    // 0x14071f8d9: mov eax, r11d
    rax = t199;

    // 0x14071f8dc: and eax, esi
    rax = t200;

    // 0x14071f8de: sub r11d, r8d
    r11 = t201;

    // 0x14071f8e1: sub r11d, r9d
    r11 = t202;

    // 0x14071f8e4: and esi, r11d
    rsi = t203;

    // 0x14071f8e7: shl r11, 0x1e
    r11 = t204;

    // 0x14071f8eb: or rdx, r11
    rdx = v6699;

    // 0x14071f8ee: shr r14, 0x3c
    r14 = t205;

    // 0x14071f8f9: or cl, r14b
    rcx = t206;

    // 0x14071f8ff: seta r10b
    r10 = t207;

    // 0x14071f903: add edi, ebx
    rdi = t208;

    // 0x14071f90b: sete dil
    rdi = t209;

    // 0x14071f90f: and bl, dil
    rbx = t210;

    // 0x14071f912: or bl, r10b
    rbx = t211;

    // 0x14071f917: seta al
    rax = t212;

    // 0x14071f91a: add r8d, r9d
    r8 = t213;

    // 0x14071f91d: neg r8d
    r8 = t214;

    // 0x14071f927: sete sil
    rsi = t215;

    // 0x14071f92b: mov rdi, r12
    rdi = v6720;

    // 0x14071f92e: add dil, r14b
    rdi = t206;

    // 0x14071f931: add dil, bl
    rdi = t216;

    // 0x14071f934: and r9b, sil
    r9 = t217;

    // 0x14071f937: or r9b, al
    r9 = t218;

    // 0x14071f93a: add r9b, cl
    r9 = t219;

    // 0x14071f93d: sub dil, r9b
    rdi = t220;

    // 0x14071f94a: and rbx, rdx
    rbx = t221;

    // 0x14071f94d: movzx eax, dil
    rax = t222;

    // 0x14071f951: shl rax, 0x3c
    rax = t223;

    // 0x14071f955: or rbx, rax
    rbx = t224;

    // 0x14071f958: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5141;

    // 0x14071f95f: or r8, qword ptr [rbp - 0xc0]
    r8 = t225;

    // 0x14071f966: mov rax, qword ptr [rbp - 0x108]
    rax = v3572;

    // 0x14071f96d: sub rax, rbx
    rax = t226;

    // 0x14071f970: imul rax, qword ptr [rbp - 0x18]
    rax = t227;

    // 0x14071f975: add rax, rbx
    rax = t228;

    // 0x14071f978: mov rdi, rax
    rdi = v6913;

    // 0x14071f985: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3585;

    // 0x14071f995: add rax, rcx
    rax = v6925;

    // 0x14071f998: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3650;

    // 0x14071f99f: mov r10, qword ptr [rbp - 0x100]
    r10 = v3453;

    // 0x14071f9a6: sub r10, rsi
    r10 = t229;

    // 0x14071f9a9: mov dl, byte ptr [rbp - 1]
    rdx = t230;

    // 0x14071f9af: or r8, qword ptr [rbp - 0xc8]
    r8 = t231;

    // 0x14071f9c0: mov r9, qword ptr [rbp - 0x80]
    r9 = v5836;

    // 0x14071f9c4: lea r9, [r8 + r9 + 0x84ac4]
    r9 = t232;

    // 0x14071f9d0: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x14071f9d8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6432;

    // 0x14071f9e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v6512;

    // 0x14071f9fa: setne al
    rax = t233;

    // 0x14071f9fd: or al, dl
    rax = t233;

    // 0x14071f9ff: and al, r15b
    rax = t234;

    // 0x14071fa02: or r13, qword ptr [rbp - 0x28]
    r13 = t235;

    // 0x14071fa06: movzx r9d, al
    r9 = t236;

    // 0x14071fa0a: mov rax, r13
    rax = v7065;

    // 0x14071fa0d: or rax, r9
    rax = t237;

    // 0x14071fa10: imul rax, r10
    rax = t238;

    // 0x14071fa14: add rax, rsi
    rax = t239;

    // 0x14071fa37: mov rax, qword ptr [rbp - 0x68]
    rax = v4085;

    // 0x14071fa3b: imul rdi, rax
    rdi = v7118;

    // 0x14071fa58: lea r11, [r15 + rsi]
    r11 = v7140;

    // 0x14071fa5c: imul r11, rax
    r11 = v7142;

    // 0x14071fa72: add rcx, r10
    rcx = v7126;

    // 0x14071fa75: mov r14, qword ptr [rbp - 0x130]
    r14 = v2932;

    // 0x14071fa7c: sub r14, r10
    r14 = v7166;

    // 0x14071fa8d: add r10, r14
    r10 = v7168;

    // 0x14071fa90: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6302;

    // 0x14071fa94: or r13, rdx
    r13 = t240;

    // 0x14071fa97: imul r13, r10
    r13 = t241;

    // 0x14071fa9b: add r13, rcx
    r13 = v7199;

    // 0x14071faa6: mov rax, qword ptr [rbp - 0x70]
    rax = v3611;

    // 0x14071faaa: sub rax, rbx
    rax = t242;

    // 0x14071faad: imul rax, qword ptr [rbp - 0x18]
    rax = t243;

    // 0x14071fab2: add rax, rbx
    rax = t244;

    // 0x14071fac7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3624;

    // 0x14071face: imul rax, rcx
    rax = t245;

    // 0x14071fad2: mov r13, qword ptr [rbp - 0x10]
    r13 = v5701;

    // 0x14071fada: add rax, rcx
    rax = v7257;

    // 0x14071fae5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3637;

    // 0x14071faec: mov rax, qword ptr [rbp - 0xb8]
    rax = v5328;

    // 0x14071faf3: sub rax, rcx
    rax = t246;

    // 0x14071faf6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5301;

    // 0x14071fafa: or r9, rbx
    r9 = t247;

    // 0x14071fafd: imul r9, rax
    r9 = t248;

    // 0x14071fb0b: imul rax, rcx
    rax = t249;

    // 0x14071fb0f: sub rax, r9
    rax = t250;

    // 0x14071fb12: mov r14, qword ptr [rbp - 0x20]
    r14 = v5536;

    // 0x14071fb16: imul rax, r14
    rax = t251;

    // 0x14071fb1a: add rax, r9
    rax = t252;

    // 0x14071fb1d: add rcx, rax
    rcx = t253;

    // 0x14071fb20: neg rax
    rax = t254;

    // 0x14071fb27: add rax, rcx
    rax = v7341;

    // 0x14071fb3c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3481;

    // 0x14071fb5a: imul r9, r14
    r9 = t255;

    // 0x14071fb5e: sub rcx, r9
    rcx = t256;

    // 0x14071fb6b: add r10, rcx
    r10 = t257;

    // 0x14071fb6e: add r9, rdi
    r9 = t258;

    // 0x14071fb7b: add rcx, r9
    rcx = t259;

    // 0x14071fb82: add rcx, r10
    rcx = v7450;

    // 0x14071fbb1: imul rax, rdx
    rax = t260;

    // 0x14071fbb5: sub r15, rax
    r15 = t261;

    // 0x14071fbc2: add rcx, r15
    rcx = t262;

    // 0x14071fbc5: imul rcx, rbx
    rcx = v7536;

    // 0x14071fbc9: sub r15, rcx
    r15 = t263;

    // 0x14071fbcc: add rsi, r15
    rsi = t264;

    // 0x14071fbcf: imul rsi, r14
    rsi = t265;

    // 0x14071fbd3: sub r15, rsi
    r15 = t266;

    // 0x14071fbe0: add rdi, r15
    rdi = t267;

    // 0x14071fbe7: add r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x14071fbee: add r8, rax
    r8 = t268;

    // 0x14071fbf1: add r8, rcx
    r8 = t269;

    // 0x14071fbf4: add r8, rsi
    r8 = t270;

    // 0x14071fbf7: add r8, rdi
    r8 = v7622;

    // 0x14071fc04: add rax, r8
    rax = t271;

    // 0x14071fc07: add rax, qword ptr [rbp - 0x40]
    rax = t272;

    // 0x14071fc12: pop rbp
    rbp = v2057;

    // 0x140448b26: mov rsp, r12
    rsp = v6988;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7001;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7014;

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
    r9 = v6921;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6935;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7089;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7203;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7236;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7269;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7361;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7688;

    // 0x14014ff7b: mov rax, rcx
    rax = v7682;

    // 0x14014ff88: mov r10, rsi
    r10 = v7816;

    // 0x14014ff8b: imul r10, r8
    r10 = t273;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7824;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t274;

    // 0x14014ff96: mov rcx, r10
    rcx = v7824;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t275;

    // 0x14014ff9d: shr rbx, cl
    rbx = t276;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7738;

    // 0x14014ffa3: xor rbx, r10
    rbx = t277;

    // 0x14014ffa6: imul rbx, r8
    rbx = t278;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t279;

    // 0x14014ffad: shl rax, 0x30
    rax = t280;

    // 0x14014ffb1: or rax, r9
    rax = t281;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t282;

    // 0x14014ffc9: neg rcx
    rcx = t283;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t284;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t285;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t286;

    // 0x14014fff8: imul rdx, rbx
    rdx = t287;

    // 0x140150003: sub r9, rdx
    r9 = t288;

    // 0x140150006: mov rdx, rax
    rdx = v7880;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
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
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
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
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x140430b8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f000be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f000cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f000e1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14071ece3: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14071ecf6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x14071ed16: cmp r8, rax
    *(bytes<0>*)<sym> = 0x652590b8f6453337;

    // 0x14071ed1c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2839;

    // 0x14071ed2c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x652590b8f6453338;

    // 0x14071ed32: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x14071ed72: mov ebx, edi
    *(bytes<0>*)<sym> = t373;

    // 0x14071ed77: mov r9d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x14071edb5: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14071edef: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t374;
    *(uint8_t*)0x7fff001fed06 = t375;
    *(uint8_t*)0x7fff001fed05 = t376;
    *(uint8_t*)0x7fff001fed04 = t377;
    *(uint8_t*)0x7fff001fed03 = t378;
    *(uint8_t*)0x7fff001fed02 = t379;
    *(uint8_t*)0x7fff001fed01 = t380;
    *(uint64_t*)0x7fff001fed00 = v2932;

    // 0x14071ee83: movzx eax, dil
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x14071ee87: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t383;
    *(uint8_t*)0x7fff001fee16 = t384;
    *(uint8_t*)0x7fff001fee15 = t385;
    *(uint8_t*)0x7fff001fee14 = t386;
    *(uint8_t*)0x7fff001fee13 = t387;
    *(uint8_t*)0x7fff001fee12 = t388;
    *(uint8_t*)0x7fff001fee11 = t389;
    *(uint64_t*)0x7fff001fee10 = v3295;

    // 0x14071eed2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2486b08e8a646b5;

    // 0x14071eed5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14071eee6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2486b08e8a646b6;

    // 0x14071eee9: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x14071eef4: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3409;

    // 0x14071ef2f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xd3;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x2d;
    *(uint8_t*)0x7fff001feddc = 0x20;
    *(uint8_t*)0x7fff001feddb = 0x29;
    *(uint8_t*)0x7fff001fedda = 0x16;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v3481;

    // 0x14071ef37: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v3494;

    // 0x14071ef3f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v3507;

    // 0x14071ef47: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3520;

    // 0x14071ef52: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v3533;

    // 0x14071ef60: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t411;
    *(uint8_t*)0x7fff001fed66 = t412;
    *(uint8_t*)0x7fff001fed65 = t413;
    *(uint8_t*)0x7fff001fed64 = t414;
    *(uint8_t*)0x7fff001fed63 = t415;
    *(uint8_t*)0x7fff001fed62 = t416;
    *(uint8_t*)0x7fff001fed61 = t417;
    *(uint64_t*)0x7fff001fed60 = v3546;

    // 0x14071ef6e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3559;

    // 0x14071ef79: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t418;
    *(uint8_t*)0x7fff001fed2e = t419;
    *(uint8_t*)0x7fff001fed2d = t420;
    *(uint8_t*)0x7fff001fed2c = t421;
    *(uint8_t*)0x7fff001fed2b = t422;
    *(uint8_t*)0x7fff001fed2a = t423;
    *(uint8_t*)0x7fff001fed29 = t424;
    *(uint64_t*)0x7fff001fed28 = v3572;

    // 0x14071ef87: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3585;

    // 0x14071ef95: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v3598;

    // 0x14071efa0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v3611;

    // 0x14071efab: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v3624;

    // 0x14071efb9: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t446;
    *(uint8_t*)0x7fff001fed0e = t447;
    *(uint8_t*)0x7fff001fed0d = t448;
    *(uint8_t*)0x7fff001fed0c = t449;
    *(uint8_t*)0x7fff001fed0b = t450;
    *(uint8_t*)0x7fff001fed0a = t451;
    *(uint8_t*)0x7fff001fed09 = t452;
    *(uint64_t*)0x7fff001fed08 = v3637;

    // 0x14071efc7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xe5;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0x68;
    *(uint8_t*)0x7fff001fed24 = 0xf2;
    *(uint8_t*)0x7fff001fed23 = 0x37;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0x8;
    *(uint64_t*)0x7fff001fed20 = v3650;

    // 0x14071efd2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3663;

    // 0x14071efef: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t453;
    *(uint8_t*)0x7fff001fed36 = t454;
    *(uint8_t*)0x7fff001fed35 = t455;
    *(uint8_t*)0x7fff001fed34 = t456;
    *(uint8_t*)0x7fff001fed33 = t457;
    *(uint8_t*)0x7fff001fed32 = t458;
    *(uint8_t*)0x7fff001fed31 = t459;
    *(uint64_t*)0x7fff001fed30 = v3453;

    // 0x14071f12b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14071f164: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4085;

    // 0x14071f19f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v4219;

    // 0x14071f1ec: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x14;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v4298;

    // 0x14071f2cd: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t460;
    *(uint8_t*)0x7fff001feda6 = t461;
    *(uint8_t*)0x7fff001feda5 = t462;
    *(uint8_t*)0x7fff001feda4 = t463;
    *(uint8_t*)0x7fff001feda3 = t464;
    *(uint8_t*)0x7fff001feda2 = t465;
    *(uint8_t*)0x7fff001feda1 = t466;
    *(uint64_t*)0x7fff001feda0 = v4557;

    // 0x14071f2d7: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x12;
    *(uint8_t*)0x7fff001fed3e = 0x42;
    *(uint8_t*)0x7fff001fed3d = 0x73;
    *(uint8_t*)0x7fff001fed3c = 0xfb;
    *(uint8_t*)0x7fff001fed3b = 0x8a;
    *(uint8_t*)0x7fff001fed3a = 0x25;
    *(uint8_t*)0x7fff001fed39 = 0x63;
    *(uint64_t*)0x7fff001fed38 = v4572;

    // 0x14071f330: cmp r14, rax
    *(bytes<0>*)<sym> = 0x60abba45ce318b56;

    // 0x14071f35f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4733;

    // 0x14071f36d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x7c;
    *(uint8_t*)0x7fff001fed56 = 0x87;
    *(uint8_t*)0x7fff001fed55 = 0x7a;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0x1;
    *(uint8_t*)0x7fff001fed51 = 0xa8;
    *(uint64_t*)0x7fff001fed50 = v4762;

    // 0x14071f401: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v4929;

    // 0x14071f444: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v5009;

    // 0x14071f455: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5031;

    // 0x14071f4b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t481;
    *(uint8_t*)0x7fff001fed8e = t482;
    *(uint8_t*)0x7fff001fed8d = t483;
    *(uint8_t*)0x7fff001fed8c = t484;
    *(uint8_t*)0x7fff001fed8b = t485;
    *(uint8_t*)0x7fff001fed8a = t486;
    *(uint8_t*)0x7fff001fed89 = t487;
    *(uint64_t*)0x7fff001fed88 = v5141;

    // 0x14071f4c4: movzx ecx, r13b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x14071f4c8: and edx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x14071f4cd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v5168;

    // 0x14071f539: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5301;

    // 0x14071f602: movzx r15d, r15b
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x14071f606: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = v5536;

    // 0x14071f625: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5328;

    // 0x14071f65b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfcf57d4e6ace83d9;

    // 0x14071f691: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5701;

    // 0x14071f69f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xbb;
    *(uint8_t*)0x7fff001fed86 = 0x40;
    *(uint8_t*)0x7fff001fed85 = 0xc9;
    *(uint8_t*)0x7fff001fed84 = 0xe0;
    *(uint8_t*)0x7fff001fed83 = 0xd;
    *(uint8_t*)0x7fff001fed82 = 0x11;
    *(uint8_t*)0x7fff001fed81 = 0x87;
    *(uint64_t*)0x7fff001fed80 = v5730;

    // 0x14071f6d9: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t507;
    *(uint8_t*)0x7fff001fedb6 = t508;
    *(uint8_t*)0x7fff001fedb5 = t509;
    *(uint8_t*)0x7fff001fedb4 = t510;
    *(uint8_t*)0x7fff001fedb3 = t511;
    *(uint8_t*)0x7fff001fedb2 = t512;
    *(uint8_t*)0x7fff001fedb1 = t513;
    *(uint64_t*)0x7fff001fedb0 = v5836;

    // 0x14071f6e4: mov eax, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x14071f6ee: and eax, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x14071f6f0: add eax, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14071f6f2: lea r14d, [r12 + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x14071f6f9: sub r14d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x14071f70a: and esi, eax
    *(bytes<0>*)<sym> = t519;

    // 0x14071f717: and edi, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x14071f71a: and r14d, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14071f72b: lea r10d, [r15 + rax]
    *(bytes<0>*)<sym> = t522;

    // 0x14071f735: cmp edx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14071f73d: cmp r14d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x14071f758: mov qword ptr [rbx + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6010;

    // 0x14071f75c: add r10d, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x14071f762: and edi, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x14071f765: sub r10d, esi
    *(bytes<0>*)<sym> = t527;

    // 0x14071f768: sub r10d, edx
    *(bytes<0>*)<sym> = t528;

    // 0x14071f76b: and r9d, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x14071f79b: cmp eax, edi
    *(bytes<0>*)<sym> = t530;

    // 0x14071f7a0: add r15d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x14071f7a3: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t532;

    // 0x14071f7b4: cmp r9d, edi
    *(bytes<0>*)<sym> = t533;

    // 0x14071f7ba: add esi, edx
    *(bytes<0>*)<sym> = t534;

    // 0x14071f7bc: neg esi
    *(bytes<0>*)<sym> = t535;

    // 0x14071f7be: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t536;

    // 0x14071f7e8: movzx eax, r11b
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x14071f7fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v6302;

    // 0x14071f854: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t546;
    *(uint8_t*)0x7fff001fedee = t547;
    *(uint8_t*)0x7fff001feded = t548;
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint8_t*)0x7fff001fedeb = t550;
    *(uint8_t*)0x7fff001fedea = t551;
    *(uint8_t*)0x7fff001fede9 = t552;
    *(uint64_t*)0x7fff001fede8 = v6432;

    // 0x14071f87c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v6490;

    // 0x14071f887: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t557;
    *(uint8_t*)0x7fff001fede6 = t558;
    *(uint8_t*)0x7fff001fede5 = t559;
    *(uint8_t*)0x7fff001fede4 = t560;
    *(uint8_t*)0x7fff001fede3 = t561;
    *(uint8_t*)0x7fff001fede2 = t562;
    *(uint8_t*)0x7fff001fede1 = t563;
    *(uint64_t*)0x7fff001fede0 = v6512;

    // 0x14071f892: or eax, r14d
    *(bytes<0>*)<sym> = t564;

    // 0x14071f895: lea edx, [r12 + r14]
    *(bytes<0>*)<sym> = t564;

    // 0x14071f8a7: and ecx, esi
    *(bytes<0>*)<sym> = t565;

    // 0x14071f8bf: lea r11d, [r8 + rdi]
    *(bytes<0>*)<sym> = t566;

    // 0x14071f8c3: or r8d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x14071f8c8: cmp eax, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x14071f8d0: cmp edx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x14071f8d6: add r11d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14071f8dc: and eax, esi
    *(bytes<0>*)<sym> = t569;

    // 0x14071f8de: sub r11d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x14071f8e1: sub r11d, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x14071f8e4: and esi, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x14071f8fc: cmp r10d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x14071f903: add edi, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x14071f905: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x14071f915: cmp esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x14071f91a: add r8d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x14071f91d: neg r8d
    *(bytes<0>*)<sym> = t578;

    // 0x14071f920: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t579;

    // 0x14071f94d: movzx eax, dil
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x14071f9cc: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t582;
    *(uint8_t*)0x7fff001fedf6 = t583;
    *(uint8_t*)0x7fff001fedf5 = t584;
    *(uint8_t*)0x7fff001fedf4 = t585;
    *(uint8_t*)0x7fff001fedf3 = t586;
    *(uint8_t*)0x7fff001fedf2 = t587;
    *(uint8_t*)0x7fff001fedf1 = t588;
    *(uint64_t*)0x7fff001fedf0 = v6975;

    // 0x14071f9d4: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v6975;

    // 0x14071f9dc: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v7001;

    // 0x14071f9e5: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v7014;

    // 0x14071f9ea: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t603;
    *(uint8_t*)0x7fff001fef2e = t604;
    *(uint8_t*)0x7fff001fef2d = t605;
    *(uint8_t*)0x7fff001fef2c = t606;
    *(uint8_t*)0x7fff001fef2b = t607;
    *(uint8_t*)0x7fff001fef2a = t608;
    *(uint8_t*)0x7fff001fef29 = t609;
    *(uint64_t*)0x7fff001fef28 = v6921;

    // 0x14071f9f2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6935;

    // 0x14071fa06: movzx r9d, al
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x14071fa17: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t612;
    *(uint8_t*)0x7fff001fef46 = t613;
    *(uint8_t*)0x7fff001fef45 = t614;
    *(uint8_t*)0x7fff001fef44 = t615;
    *(uint8_t*)0x7fff001fef43 = t616;
    *(uint8_t*)0x7fff001fef42 = t617;
    *(uint8_t*)0x7fff001fef41 = t618;
    *(uint64_t*)0x7fff001fef40 = v7089;

    // 0x14071fa9e: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t619;
    *(uint8_t*)0x7fff001fef66 = t620;
    *(uint8_t*)0x7fff001fef65 = t621;
    *(uint8_t*)0x7fff001fef64 = t622;
    *(uint8_t*)0x7fff001fef63 = t623;
    *(uint8_t*)0x7fff001fef62 = t624;
    *(uint8_t*)0x7fff001fef61 = t625;
    *(uint64_t*)0x7fff001fef60 = v7203;

    // 0x14071fab5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t626;
    *(uint8_t*)0x7fff001fef96 = t627;
    *(uint8_t*)0x7fff001fef95 = t628;
    *(uint8_t*)0x7fff001fef94 = t629;
    *(uint8_t*)0x7fff001fef93 = t630;
    *(uint8_t*)0x7fff001fef92 = t631;
    *(uint8_t*)0x7fff001fef91 = t632;
    *(uint64_t*)0x7fff001fef90 = v7236;

    // 0x14071fadd: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t633;
    *(uint8_t*)0x7fff001fef9e = t634;
    *(uint8_t*)0x7fff001fef9d = t635;
    *(uint8_t*)0x7fff001fef9c = t636;
    *(uint8_t*)0x7fff001fef9b = t637;
    *(uint8_t*)0x7fff001fef9a = t638;
    *(uint8_t*)0x7fff001fef99 = t639;
    *(uint64_t*)0x7fff001fef98 = v7269;

    // 0x14071fb2a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v7361;

    // 0x14071fb85: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v7462;

    // 0x14071fb94: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7481;

    // 0x140448b29: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x140448b2e;

    // 0x140448b36: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x140448b3a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t654;
    *(uint8_t*)0x7fff001feff6 = t655;
    *(uint8_t*)0x7fff001feff5 = t656;
    *(uint8_t*)0x7fff001feff4 = t657;
    *(uint8_t*)0x7fff001feff3 = t658;
    *(uint8_t*)0x7fff001feff2 = t659;
    *(uint8_t*)0x7fff001feff1 = t660;
    *(uint64_t*)0x7fff001feff0 = v7694;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t661;
    *(uint8_t*)0x7fff001fefee = t662;
    *(uint8_t*)0x7fff001fefed = t663;
    *(uint8_t*)0x7fff001fefec = t664;
    *(uint8_t*)0x7fff001fefeb = t665;
    *(uint8_t*)0x7fff001fefea = t666;
    *(uint8_t*)0x7fff001fefe9 = t667;
    *(uint64_t*)0x7fff001fefe8 = v7702;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t668;
    *(uint8_t*)0x7fff001fefe6 = t669;
    *(uint8_t*)0x7fff001fefe5 = t670;
    *(uint8_t*)0x7fff001fefe4 = t671;
    *(uint8_t*)0x7fff001fefe3 = t672;
    *(uint8_t*)0x7fff001fefe2 = t673;
    *(uint8_t*)0x7fff001fefe1 = t674;
    *(uint64_t*)0x7fff001fefe0 = v7734;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v7732;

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
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;
```
