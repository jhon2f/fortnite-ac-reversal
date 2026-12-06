# Devirtualized pseudocode — chain bdll_1803f3fd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3fd8` |
| seed | `0x99d12eab8972e072` |
| insns_emulated | `1307` |
| expected_insns | `1246` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f897e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1133 |
| raw mem_writes | 1621 |
| stmts after lifting | 2754 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 855 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3058 ^ v3056)
    t2 = (v3060 * v3056)
    t3 = (v3071 >> 0x3c)
    t4 = (v3080 >> 0x20)
    t5 = (v3082 >> (zext<64>(extract<7:0>(v3073)) & 0x3f))
    t6 = (v3098 ^ v3096)
    t7 = (v3100 * v3096)
    t8 = (v3111 >> 0x3c)
    t9 = (v3120 >> 0x20)
   t10 = (v3122 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t11 = (v3089 ^ v3067)
   t12 = (v3136 * v3056)
   t13 = (v3129 ^ v3107)
   t14 = (v3147 * v3096)
   t15 = (v3154 ^ v3143)
   t16 = (v3165 + v3158)
   t17 = (v3177 ^ v3175)
   t18 = (v3179 * v3175)
   t19 = (v3190 >> 0x3c)
   t20 = (v3199 >> 0x20)
   t21 = (v3201 >> (zext<64>(extract<7:0>(v3192)) & 0x3f))
   t22 = (v3208 ^ v3186)
   t23 = (v3215 * v3175)
   t24 = (v3222 ^ v3143)
   t25 = (v3233 ^ v3226)
   t26 = (v3244 ^ v3242)
   t27 = (v3257 * v3242)
   t28 = (v3268 >> 0x3c)
   t29 = (v3277 >> 0x20)
   t30 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t31 = (v3286 ^ v3264)
   t32 = (v3293 * v3242)
   t33 = (v3300 ^ v3143)
   t34 = (v3311 ^ v3304)
   t35 = (v3313 | v3235)
   t36 = concat(0x0, ((v3332 == 1) ? 0x1 : 0x0))
   t37 = (v3338 ^ v3336)
   t38 = (v3340 * v3336)
   t39 = (v3351 >> 0x3c)
   t40 = (v3360 >> 0x20)
   t41 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t42 = (v3369 ^ v3347)
   t43 = (v3376 * v3336)
   t44 = (v3383 ^ v3143)
   t45 = concat(0x0, ((v3409 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3415)
   t47 = (v3416 * v3167)
   t48 = (v3632 - v3423)
   t49 = (v3634 + 0x49ab)
   t50 = (v3650 + v3423)
   t51 = (v3893 - v3900)
   t52 = (v3916 + v3908)
   t53 = (v3958 ^ v3956)
   t54 = (v3960 * v3956)
   t55 = (v3971 >> 0x3c)
   t56 = (v3980 >> 0x20)
   t57 = (v3982 >> (zext<64>(extract<7:0>(v3973)) & 0x3f))
   t58 = (v3998 ^ v3996)
   t59 = (v4000 * v3996)
   t60 = (v4011 >> 0x3c)
   t61 = (v4020 >> 0x20)
   t62 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t63 = (v3989 ^ v3967)
   t64 = (v4036 * v3956)
   t65 = (v4029 ^ v4007)
   t66 = (v4047 * v3996)
   t67 = (v4043 ^ v4054)
   t68 = (v4065 ^ v4058)
   t69 = (v4076 ^ v4074)
   t70 = (v4078 * v4074)
   t71 = (v4089 >> 0x3c)
   t72 = (v4098 >> 0x20)
   t73 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t74 = (v4107 ^ v4085)
   t75 = (v4114 * v4074)
   t76 = (v4121 ^ v4054)
   t77 = (v4132 ^ v4125)
   t78 = (v4150 - v3954)
   t79 = (v4134 | v4067)
   t80 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t81 = (v4188 ^ v4186)
   t82 = (v4190 * v4186)
   t83 = (v4201 >> 0x3c)
   t84 = (v4210 >> 0x20)
   t85 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t86 = (v4219 ^ v4197)
   t87 = (v4226 * v4186)
   t88 = concat(0x0, (((v4182 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v4233 ^ v4054)
   t90 = concat(0x0, ((v4266 == 1) ? 0x1 : 0x0))
   t91 = (v4274 ^ v4272)
   t92 = (v4289 * v4272)
   t93 = (v4300 >> 0x3c)
   t94 = (v4309 >> 0x20)
   t95 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t96 = zext<?>(v4326)
   t97 = zext<?>(v4329)
   t98 = (v4318 ^ v4296)
   t99 = (v4348 * v4272)
  t100 = (v4355 ^ v4054)
  t101 = (v4366 - v3954)
  t102 = (v4368 - v4173)
  t103 = (v4410 + v4402)
  t104 = (v4412 * v4330)
  t105 = concat(extract<63:8>(v4244), 0x1)
  t106 = (v4389 + v4420)
  t107 = (v4653 + v4376)
  t108 = (v4663 - v4655)
  t109 = (v4865 - v3954)
  t110 = (v4867 - v4173)
  t111 = (v4875 - v4420)
  t112 = (v4883 - v4675)
  t113 = (v4899 + v4891)
  t114 = (v4655 + v3714)
  t115 = (v4909 + v4675)
  t116 = (v4925 + v4917)
  t117 = (v4960 + v4359)
  t118 = (v4970 | v4972)
  t119 = (v4962 * v4972)
  t120 = (v5018 - v4992)
  t121 = (v5039 | v4974)
  t122 = (v5062 - v5064)
  t123 = (v5066 * v5053)
  t124 = (v5074 + v5064)
  t125 = (v5064 - v5086)
  t126 = (v5088 * v5053)
  t127 = (v5096 + v5086)
  t128 = (v5130 - v5123)
  t129 = (v5140 + v5132)
  t130 = (v5142 * v5053)
  t131 = (v5152 + v5160)
  t132 = (v5194 - v5060)
  t133 = (v5196 * v5053)
  t134 = (v5204 + v5060)
  t135 = -(v5060)
  t136 = (v5229 * v5053)
  t137 = (v5237 + v5060)
  t138 = (v4858 - v4992)
  t139 = (v5329 - v5028)
  t140 = (v5345 + v5337)
  t141 = (v5363 + v4992)
  t142 = (v5371 + v5028)
  t143 = (v5387 + v5379)
  t144 = (v5439 * v4974)
  t145 = (v5433 - v5447)
  t146 = (v5461 + v5459)
  t147 = (v5475 + v5447)
  t148 = (v5483 + v5471)
  t149 = (v5499 + v5491)
  t150 = (v5501 + v4939)
  t151 = zext<?>(v5617)
  t152 = zext<?>(v5738)
  t153 = zext<?>(v5769)
  t154 = zext<?>(v5860)
  t155 = zext<?>(v5951)
  t156 = zext<?>(v5982)
  t157 = zext<?>(v6013)
  t158 = zext<?>(v6074)
  t159 = zext<?>(v6105)
  t160 = zext<?>(v6226)
  t161 = zext<?>(v6317)
  t162 = (v6370 + v6368)
  t163 = (v6391 + v6368)
  t164 = (v6372 + 0x17fffb669)
  t165 = (v6420 + v6412)
  t166 = (v6460 ^ v6458)
  t167 = concat(0x0, (((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0))
  t168 = (v6498 - v6462)
  t169 = (v6508 + v6500)
  t170 = (v6510 * v6486)
  t171 = (v6462 + v6454)
  t172 = (v6522 + v6518)
  t173 = (v6538 ^ v6458)
  t174 = (v6547 + v6540)
  t175 = (v6557 ^ v6458)
  t176 = (v6566 - v6559)
  t177 = (v6576 + v6568)
  t178 = (v6578 * v6486)
  t179 = (v6559 + v6454)
  t180 = (v6590 + v6586)
  t181 = (v6617 ^ v6458)
  t182 = (v6490 - v6619)
  t183 = (v6634 + v6626)
  t184 = (v6636 * v6486)
  t185 = (v6619 + v6454)
  t186 = (v6648 + v6644)
  t187 = (v6675 ^ v6458)
  t188 = (v6697 + v6677)
  t189 = (v6720 ^ v6718)
  t190 = (v6722 * v6718)
  t191 = (v6733 >> 0x3c)
  t192 = (v6742 >> 0x20)
  t193 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t194 = (v6760 ^ v6758)
  t195 = (v6762 * v6758)
  t196 = (v6773 >> 0x3c)
  t197 = (v6782 >> 0x20)
  t198 = (v6784 >> (zext<64>(extract<7:0>(v6775)) & 0x3f))
  t199 = (v6751 ^ v6729)
  t200 = (v6798 * v6718)
  t201 = (v6791 ^ v6769)
  t202 = (v6809 * v6758)
  t203 = (v6816 ^ v6805)
  t204 = (v6827 + v6820)
  t205 = (v6839 ^ v6837)
  t206 = (v6841 * v6837)
  t207 = (v6852 >> 0x3c)
  t208 = (v6861 >> 0x20)
  t209 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t210 = (v6870 ^ v6848)
  t211 = (v6877 * v6837)
  t212 = (v6884 ^ v6805)
  t213 = (v6895 ^ v6888)
  t214 = (v6906 ^ v6904)
  t215 = (v6919 * v6904)
  t216 = (v6930 >> 0x3c)
  t217 = (v6939 >> 0x20)
  t218 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t219 = (v6948 ^ v6926)
  t220 = (v6955 * v6904)
  t221 = (v6962 ^ v6805)
  t222 = (v6973 ^ v6966)
  t223 = (v6975 | v6897)
  t224 = concat(0x0, ((v6994 == 1) ? 0x1 : 0x0))
  t225 = (v7000 ^ v6998)
  t226 = (v7002 * v6998)
  t227 = (v7013 >> 0x3c)
  t228 = (v7022 >> 0x20)
  t229 = (v7024 >> (zext<64>(extract<7:0>(v7015)) & 0x3f))
  t230 = (v7031 ^ v7009)
  t231 = (v7038 * v6998)
  t232 = (v7045 ^ v6805)
  t233 = concat(0x0, ((v7071 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7077)
  t235 = (v7078 * v6829)
  t236 = (v7091 ^ v7089)
  t237 = (v7093 * v7089)
  t238 = (v7104 >> 0x3c)
  t239 = (v7113 >> 0x20)
  t240 = (v7115 >> (zext<64>(extract<7:0>(v7106)) & 0x3f))
  t241 = (v7122 ^ v7100)
  t242 = (v7138 ^ v7136)
  t243 = (v7140 * v7136)
  t244 = (v7151 >> 0x3c)
  t245 = (v7160 >> 0x20)
  t246 = (v7162 >> (zext<64>(extract<7:0>(v7153)) & 0x3f))
  t247 = (v7129 * v7089)
  t248 = (v7169 ^ v7147)
  t249 = (v7180 * v7136)
  t250 = (v7176 ^ v7187)
  t251 = (v7200 ^ v7198)
  t252 = (v7202 * v7198)
  t253 = (v7213 >> 0x3c)
  t254 = (v7222 >> 0x20)
  t255 = (v7224 >> (zext<64>(extract<7:0>(v7215)) & 0x3f))
  t256 = (v7238 ^ v7191)
  t257 = (v7231 ^ v7209)
  t258 = (v7247 * v7198)
  t259 = (v7254 ^ v7187)
  t260 = (v7265 ^ v7258)
  t261 = zext<?>(v7274)
  t262 = zext<?>(v7277)
  t263 = (v7296 - v7085)
  t264 = (v7298 + 0x49ab)
  t265 = (v7306 * v7278)
  t266 = (v7267 | v7240)
  t267 = concat(extract<63:8>(v7318), ((v7323 == 1) ? 0x1 : 0x0))
  t268 = (v7329 ^ v7327)
  t269 = (v7331 * v7327)
  t270 = (v7342 >> 0x3c)
  t271 = (v7351 >> 0x20)
  t272 = (v7353 >> (zext<64>(extract<7:0>(v7344)) & 0x3f))
  t273 = (v7360 ^ v7338)
  t274 = (v7445 * v7327)
  t275 = concat(0x0, ((((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)))
  t276 = (v7452 ^ v7187)
  t277 = concat(0x0, ((v7478 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7485)
  t279 = zext<?>(v7488)
  t280 = (v7511 ^ v7509)
  t281 = (v7513 * v7509)
  t282 = (v7524 >> 0x3c)
  t283 = (v7533 >> 0x20)
  t284 = (v7535 >> (zext<64>(extract<7:0>(v7526)) & 0x3f))
  t285 = (v7542 ^ v7520)
  t286 = (v7549 * v7509)
  t287 = (v7556 ^ v7187)
  t288 = (v7314 + v7085)
  t289 = (v7560 - v7567)
  t290 = (v7583 + v7575)
  t291 = (v7585 * v7496)
  t292 = concat(0x4325e27a1e7b11, (((~(v7605) & ~(v7609)) == 1) ? 0x1 : 0x0))
  t293 = (v7597 + v7567)
  t294 = (v7625 ^ v7623)
  t295 = (v7627 * v7623)
  t296 = (v7638 >> 0x3c)
  t297 = (v7647 >> 0x20)
  t298 = (v7649 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
  t299 = (v7665 ^ v7663)
  t300 = (v7667 * v7663)
  t301 = (v7678 >> 0x3c)
  t302 = (v7687 >> 0x20)
  t303 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t304 = (v7656 ^ v7634)
  t305 = (v7703 * v7623)
  t306 = (v7696 ^ v7674)
  t307 = (v7714 * v7663)
  t308 = (v7710 ^ v7721)
  t309 = (v7732 ^ v7725)
  t310 = (v7743 ^ v7741)
  t311 = (v7745 * v7741)
  t312 = (v7756 >> 0x3c)
  t313 = (v7765 >> 0x20)
  t314 = (v7767 >> (zext<64>(extract<7:0>(v7758)) & 0x3f))
  t315 = (v7774 ^ v7752)
  t316 = (v7781 * v7741)
  t317 = (v7788 ^ v7721)
  t318 = (v7799 ^ v7792)
  t319 = zext<?>(v7808)
  t320 = concat(extract<63:8>(v7809), (extract<7:0>(v7601) & (((~(v7605) & ~(v7609)) == 1) ? 0x1 : 0x0)))
  t321 = (v7818 - v7621)
  t322 = zext<?>(v7829)
  t323 = (v7820 * v7830)
  t324 = (v7801 | v7734)
  t325 = concat(extract<63:8>(v7830), ((v7852 == 1) ? 0x1 : 0x0))
  t326 = (v7858 ^ v7856)
  t327 = (v7860 * v7856)
  t328 = (v7871 >> 0x3c)
  t329 = (v7880 >> 0x20)
  t330 = (v7882 >> (zext<64>(extract<7:0>(v7873)) & 0x3f))
  t331 = (v7889 ^ v7867)
  t332 = (v7896 * v7856)
  t333 = concat(extract<63:8>(v7830), (((v7852 == 1) ? 0x1 : 0x0) & (((~(v7605) & ~(v7609)) == 1) ? 0x1 : 0x0)))
  t334 = (v7903 ^ v7721)
  t335 = concat(0x0, ((v7936 == 1) ? 0x1 : 0x0))
  t336 = (v7944 ^ v7942)
  t337 = (v7959 * v7942)
  t338 = (v7970 >> 0x3c)
  t339 = (v7979 >> 0x20)
  t340 = (v7981 >> (zext<64>(extract<7:0>(v7972)) & 0x3f))
  t341 = zext<?>(v7996)
  t342 = zext<?>(v7999)
  t343 = (v7988 ^ v7966)
  t344 = (v8018 * v7942)
  t345 = (v8025 ^ v7721)
  t346 = (v8036 - v7621)
  t347 = (v8038 - v7843)
  t348 = (v8080 + v8072)
  t349 = (v8082 * v8000)
  t350 = concat(extract<63:8>(v7914), (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0))
  t351 = (v8114 ^ v8112)
  t352 = (v8116 * v8112)
  t353 = (v8127 >> 0x3c)
  t354 = (v8136 >> 0x20)
  t355 = (v8138 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t356 = (v8145 ^ v8123)
  t357 = (v8167 * v8112)
  t358 = (v8180 ^ v8178)
  t359 = (v8184 * v8178)
  t360 = (v8195 >> 0x3c)
  t361 = (v8204 >> 0x20)
  t362 = (v8206 >> (zext<64>(extract<7:0>(v8197)) & 0x3f))
  t363 = (v8213 ^ v8191)
  t364 = (v8220 * v8178)
  t365 = (v8227 ^ v8174)
  t366 = (v8238 ^ v8231)
  t367 = (v8249 ^ v8247)
  t368 = (v8251 * v8247)
  t369 = (v8262 >> 0x3c)
  t370 = (v8271 >> 0x20)
  t371 = (v8273 >> (zext<64>(extract<7:0>(v8264)) & 0x3f))
  t372 = (v8280 ^ v8258)
  t373 = (v8287 * v8247)
  t374 = (v8294 ^ v8174)
  t375 = (v8305 ^ v8298)
  t376 = zext<?>(v8314)
  t377 = concat(extract<63:8>(v8315), (extract<7:0>(v8096) & (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0)))
  t378 = (v8059 + v8090)
  t379 = (v8324 + v8046)
  t380 = (v8334 - v8326)
  t381 = zext<?>(v8345)
  t382 = (v8336 * v8346)
  t383 = (v8307 | v8240)
  t384 = concat(extract<63:8>(v8240), ((v8357 == 1) ? 0x1 : 0x0))
  t385 = (v8182 ^ v8361)
  t386 = (v8376 * v8361)
  t387 = (v8387 >> 0x3c)
  t388 = (v8396 >> 0x20)
  t389 = (v8398 >> (zext<64>(extract<7:0>(v8389)) & 0x3f))
  t390 = (v8405 ^ v8383)
  t391 = (v8429 * v8361)
  t392 = concat(extract<63:8>(v8240), (((v8357 == 1) ? 0x1 : 0x0) & (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0)))
  t393 = (v8436 ^ v8174)
  t394 = concat(0x0, ((v8469 == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v8474)
  t396 = zext<?>(v8477)
  t397 = (v8363 ^ v8485)
  t398 = (v8487 * v8485)
  t399 = (v8498 >> 0x3c)
  t400 = (v8507 >> 0x20)
  t401 = (v8509 >> (zext<64>(extract<7:0>(v8500)) & 0x3f))
  t402 = (v8516 ^ v8494)
  t403 = (v8523 * v8485)
  t404 = (v8530 ^ v8174)
  t405 = (v8541 - v7621)
  t406 = (v8543 - v7843)
  t407 = (v8551 - v8090)
  t408 = (v8559 - v8348)
  t409 = (v8575 + v8567)
  t410 = (v8326 + v7378)
  t411 = (v8585 + v8348)
  t412 = (v8601 + v8593)
  t413 = (v8577 * v8478)
  t414 = (v8603 + v8611)
  t415 = (v8636 + v8029)
  t416 = (v8646 | v8648)
  t417 = (v8638 * v8648)
  t418 = (v8685 | v8346)
  t419 = (v8694 - v8668)
  t420 = (v8696 * v8346)
  t421 = (v8346 | v7278)
  t422 = (v8708 | v7489)
  t423 = (v8715 | v8650)
  t424 = (v8722 | v8478)
  t425 = (v8738 - v8740)
  t426 = (v8742 * v8729)
  t427 = (v8750 + v8740)
  t428 = (v8740 - v8762)
  t429 = (v8764 * v8729)
  t430 = (v8772 + v8762)
  t431 = (v8795 ^ v8797)
  t432 = (v8806 - v8799)
  t433 = (v8816 + v8808)
  t434 = (v8826 + v8799)
  t435 = (v8818 * v8729)
  t436 = (v8828 + v8836)
  t437 = (v8870 - v8736)
  t438 = (v8872 * v8729)
  t439 = (v8880 + v8736)
  t440 = (v8903 - v8736)
  t441 = (v8905 * v8729)
  t442 = (v8913 + v8736)
  t443 = (v8936 ^ v8797)
  t444 = (v8945 ^ v8797)
  t445 = (v8947 - v8938)
  t446 = (v8962 + v8954)
  t447 = (v8972 + v8938)
  t448 = (v8964 * v8687)
  t449 = (v8974 + v8982)
  t450 = (v8534 - v8668)
  t451 = (v9005 - v8704)
  t452 = (v9021 + v9013)
  t453 = (v9023 * v8478)
  t454 = (v9037 + v9035)
  t455 = (v9039 + v8668)
  t456 = (v9047 + v8704)
  t457 = (v9063 + v9055)
  t458 = (v9065 + v9031)
  t459 = (v9092 | v7278)
  t460 = (v9101 * v9094)
  t461 = (v9094 * v9107)
  t462 = (v9113 + v9109)
  t463 = (v9115 * v8650)
  t464 = (v9109 - v9123)
  t465 = (v9137 + v9135)
  t466 = (v9139 * v8687)
  t467 = (v9103 + v9035)
  t468 = (v9151 + v9123)
  t469 = (v9159 + v9147)
  t470 = (v9175 + v9167)
  t471 = (v9177 + v8615)
  t472 = extract<63:56>(v2059)
  t473 = extract<55:48>(v2059)
  t474 = extract<47:40>(v2059)
  t475 = extract<39:32>(v2059)
  t476 = extract<31:24>(v2059)
  t477 = extract<23:16>(v2059)
  t478 = extract<15:8>(v2059)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2048)
  t494 = extract<55:48>(v2048)
  t495 = extract<47:40>(v2048)
  t496 = extract<39:32>(v2048)
  t497 = extract<31:24>(v2048)
  t498 = extract<23:16>(v2048)
  t499 = extract<15:8>(v2048)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2054)
  t515 = extract<55:48>(v2054)
  t516 = extract<47:40>(v2054)
  t517 = extract<39:32>(v2054)
  t518 = extract<31:24>(v2054)
  t519 = extract<23:16>(v2054)
  t520 = extract<15:8>(v2054)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2247)
  t529 = extract<55:48>(v2247)
  t530 = extract<47:40>(v2247)
  t531 = extract<39:32>(v2247)
  t532 = extract<31:24>(v2247)
  t533 = extract<23:16>(v2247)
  t534 = extract<15:8>(v2247)
  t535 = extract<63:56>(v2058)
  t536 = extract<55:48>(v2058)
  t537 = extract<47:40>(v2058)
  t538 = extract<39:32>(v2058)
  t539 = extract<31:24>(v2058)
  t540 = extract<23:16>(v2058)
  t541 = extract<15:8>(v2058)
  t542 = extract<63:56>(v2053)
  t543 = extract<55:48>(v2053)
  t544 = extract<47:40>(v2053)
  t545 = extract<39:32>(v2053)
  t546 = extract<31:24>(v2053)
  t547 = extract<23:16>(v2053)
  t548 = extract<15:8>(v2053)
  t549 = extract<63:56>(v2057)
  t550 = extract<55:48>(v2057)
  t551 = extract<47:40>(v2057)
  t552 = extract<39:32>(v2057)
  t553 = extract<31:24>(v2057)
  t554 = extract<23:16>(v2057)
  t555 = extract<15:8>(v2057)
  t556 = extract<63:56>(v2794)
  t557 = extract<55:48>(v2794)
  t558 = extract<47:40>(v2794)
  t559 = extract<39:32>(v2794)
  t560 = extract<31:24>(v2794)
  t561 = extract<23:16>(v2794)
  t562 = extract<15:8>(v2794)
  t563 = (v3387 - v3394)
  t564 = (extract<31:0>(v3413) & extract<31:0>(v3334))
  t565 = extract<63:56>(v3727)
  t566 = extract<55:48>(v3727)
  t567 = extract<47:40>(v3727)
  t568 = extract<39:32>(v3727)
  t569 = extract<31:24>(v3727)
  t570 = extract<23:16>(v3727)
  t571 = extract<15:8>(v3727)
  t572 = extract<63:56>(v3755)
  t573 = extract<55:48>(v3755)
  t574 = extract<47:40>(v3755)
  t575 = extract<39:32>(v3755)
  t576 = extract<31:24>(v3755)
  t577 = extract<23:16>(v3755)
  t578 = extract<15:8>(v3755)
  t579 = (v4244 - v4251)
  t580 = extract<63:56>(v3753)
  t581 = extract<55:48>(v3753)
  t582 = extract<47:40>(v3753)
  t583 = extract<39:32>(v3753)
  t584 = extract<31:24>(v3753)
  t585 = extract<23:16>(v3753)
  t586 = extract<15:8>(v3753)
  t587 = (((v4182 == 1) ? 0x1 : 0x0) & 0x1)
  t588 = zext<?>(v4325)
  t589 = (extract<31:0>(v4270) & v4326)
  t590 = extract<63:56>(v4330)
  t591 = extract<55:48>(v4330)
  t592 = extract<47:40>(v4330)
  t593 = extract<39:32>(v4330)
  t594 = extract<31:24>(v4329)
  t595 = extract<23:16>(v4329)
  t596 = extract<15:8>(v4329)
  t597 = extract<63:56>(v3954)
  t598 = extract<55:48>(v3954)
  t599 = extract<47:40>(v3954)
  t600 = extract<39:32>(v3954)
  t601 = extract<31:24>(v3954)
  t602 = extract<23:16>(v3954)
  t603 = extract<15:8>(v3954)
  t604 = extract<63:56>(v4173)
  t605 = extract<55:48>(v4173)
  t606 = extract<47:40>(v4173)
  t607 = extract<39:32>(v4173)
  t608 = extract<31:24>(v4173)
  t609 = extract<23:16>(v4173)
  t610 = extract<15:8>(v4173)
  t611 = extract<63:56>(v4276)
  t612 = extract<55:48>(v4276)
  t613 = extract<47:40>(v4276)
  t614 = extract<39:32>(v4276)
  t615 = extract<31:24>(v4276)
  t616 = extract<23:16>(v4276)
  t617 = extract<15:8>(v4276)
  t618 = extract<63:56>(v4939)
  t619 = extract<55:48>(v4939)
  t620 = extract<47:40>(v4939)
  t621 = extract<39:32>(v4939)
  t622 = extract<31:24>(v4939)
  t623 = extract<23:16>(v4939)
  t624 = extract<15:8>(v4939)
  t625 = extract<63:56>(v4974)
  t626 = extract<55:48>(v4974)
  t627 = extract<47:40>(v4974)
  t628 = extract<39:32>(v4974)
  t629 = extract<31:24>(v4974)
  t630 = extract<23:16>(v4974)
  t631 = extract<15:8>(v4974)
  t632 = extract<63:56>(v4947)
  t633 = extract<55:48>(v4947)
  t634 = extract<47:40>(v4947)
  t635 = extract<39:32>(v4947)
  t636 = extract<31:24>(v4947)
  t637 = extract<23:16>(v4947)
  t638 = extract<15:8>(v4947)
  t639 = extract<63:56>(v5100)
  t640 = extract<55:48>(v5100)
  t641 = extract<47:40>(v5100)
  t642 = extract<39:32>(v5100)
  t643 = extract<31:24>(v5100)
  t644 = extract<23:16>(v5100)
  t645 = extract<15:8>(v5100)
  t646 = extract<63:56>(v5164)
  t647 = extract<55:48>(v5164)
  t648 = extract<47:40>(v5164)
  t649 = extract<39:32>(v5164)
  t650 = extract<31:24>(v5164)
  t651 = extract<23:16>(v5164)
  t652 = extract<15:8>(v5164)
  t653 = extract<63:56>(v5078)
  t654 = extract<55:48>(v5078)
  t655 = extract<47:40>(v5078)
  t656 = extract<39:32>(v5078)
  t657 = extract<31:24>(v5078)
  t658 = extract<23:16>(v5078)
  t659 = extract<15:8>(v5078)
  t660 = extract<63:56>(v5208)
  t661 = extract<55:48>(v5208)
  t662 = extract<47:40>(v5208)
  t663 = extract<39:32>(v5208)
  t664 = extract<31:24>(v5208)
  t665 = extract<23:16>(v5208)
  t666 = extract<15:8>(v5208)
  t667 = extract<63:56>(v5241)
  t668 = extract<55:48>(v5241)
  t669 = extract<47:40>(v5241)
  t670 = extract<39:32>(v5241)
  t671 = extract<31:24>(v5241)
  t672 = extract<23:16>(v5241)
  t673 = extract<15:8>(v5241)
  t674 = extract<63:56>(v5397)
  t675 = extract<55:48>(v5397)
  t676 = extract<47:40>(v5397)
  t677 = extract<39:32>(v5397)
  t678 = extract<31:24>(v5397)
  t679 = extract<23:16>(v5397)
  t680 = extract<15:8>(v5397)
  t681 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5250, v5251, v5252, v5253, v5254, v5255, v5256, v5257)
  t682 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t683 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t684 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t685 = concat(v5217, v5218, v5219, v5220, v5221, v5222, v5223, v5224, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t686 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t687 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t688 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5184, v5185, v5186, v5187, v5188, v5189, v5190, v5191)
  t689 = concat(v5173, v5174, v5175, v5176, v5177, v5178, v5179, v5180, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t690 = concat(v5109, v5110, v5111, v5112, v5113, v5114, v5115, v5116, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t691 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4999, v5000, v5001, v5002, v5003, v5004, v5005, v5006)
  t692 = extract<63:56>(v6372)
  t693 = extract<55:48>(v6372)
  t694 = extract<47:40>(v6372)
  t695 = extract<39:32>(v6372)
  t696 = extract<31:24>(v6372)
  t697 = extract<23:16>(v6372)
  t698 = extract<15:8>(v6372)
  t699 = extract<63:56>(v6393)
  t700 = extract<55:48>(v6393)
  t701 = extract<47:40>(v6393)
  t702 = extract<39:32>(v6393)
  t703 = extract<31:24>(v6393)
  t704 = extract<23:16>(v6393)
  t705 = extract<15:8>(v6393)
  t706 = extract<63:56>(v5527)
  t707 = extract<55:48>(v5527)
  t708 = extract<47:40>(v5527)
  t709 = extract<39:32>(v5527)
  t710 = extract<31:24>(v5527)
  t711 = extract<23:16>(v5527)
  t712 = extract<15:8>(v5527)
  t713 = (v6458 - v6469)
  t714 = extract<63:56>(v6598)
  t715 = extract<55:48>(v6598)
  t716 = extract<47:40>(v6598)
  t717 = extract<39:32>(v6598)
  t718 = extract<31:24>(v6598)
  t719 = extract<23:16>(v6598)
  t720 = extract<15:8>(v6598)
  t721 = extract<63:56>(v6656)
  t722 = extract<55:48>(v6656)
  t723 = extract<47:40>(v6656)
  t724 = extract<39:32>(v6656)
  t725 = extract<31:24>(v6656)
  t726 = extract<23:16>(v6656)
  t727 = extract<15:8>(v6656)
  t728 = extract<63:56>(v6458)
  t729 = extract<55:48>(v6458)
  t730 = extract<47:40>(v6458)
  t731 = extract<39:32>(v6458)
  t732 = extract<31:24>(v6458)
  t733 = extract<23:16>(v6458)
  t734 = extract<15:8>(v6458)
  t735 = extract<63:56>(v6699)
  t736 = extract<55:48>(v6699)
  t737 = extract<47:40>(v6699)
  t738 = extract<39:32>(v6699)
  t739 = extract<31:24>(v6699)
  t740 = extract<23:16>(v6699)
  t741 = extract<15:8>(v6699)
  t742 = extract<63:56>(v6456)
  t743 = extract<55:48>(v6456)
  t744 = extract<47:40>(v6456)
  t745 = extract<39:32>(v6456)
  t746 = extract<31:24>(v6456)
  t747 = extract<23:16>(v6456)
  t748 = extract<15:8>(v6456)
  t749 = (v7049 - v7056)
  t750 = (extract<31:0>(v7075) & extract<31:0>(v6996))
  t751 = extract<31:0>(v6684)
  t752 = (v7274 & extract<31:0>(v6486))
  t753 = extract<63:56>(v7278)
  t754 = extract<55:48>(v7278)
  t755 = extract<47:40>(v7278)
  t756 = extract<39:32>(v7278)
  t757 = extract<31:24>(v7277)
  t758 = extract<23:16>(v7277)
  t759 = extract<15:8>(v7277)
  t760 = extract<63:56>(v7378)
  t761 = extract<55:48>(v7378)
  t762 = extract<47:40>(v7378)
  t763 = extract<39:32>(v7378)
  t764 = extract<31:24>(v7378)
  t765 = extract<23:16>(v7378)
  t766 = extract<15:8>(v7378)
  t767 = extract<63:56>(v7391)
  t768 = extract<55:48>(v7391)
  t769 = extract<47:40>(v7391)
  t770 = extract<39:32>(v7391)
  t771 = extract<31:24>(v7391)
  t772 = extract<23:16>(v7391)
  t773 = extract<15:8>(v7391)
  t774 = extract<63:56>(v7419)
  t775 = extract<55:48>(v7419)
  t776 = extract<47:40>(v7419)
  t777 = extract<39:32>(v7419)
  t778 = extract<31:24>(v7419)
  t779 = extract<23:16>(v7419)
  t780 = extract<15:8>(v7419)
  t781 = extract<63:56>(v6549)
  t782 = extract<55:48>(v6549)
  t783 = extract<47:40>(v6549)
  t784 = extract<39:32>(v6549)
  t785 = extract<31:24>(v6549)
  t786 = extract<23:16>(v6549)
  t787 = extract<15:8>(v6549)
  t788 = (v7463 - v7470)
  t789 = ((((~(v6480) & ~(v6484)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0))
  t790 = zext<?>(v7484)
  t791 = (extract<31:0>(v7482) & v7485)
  t792 = extract<63:56>(v7489)
  t793 = extract<55:48>(v7489)
  t794 = extract<47:40>(v7489)
  t795 = extract<39:32>(v7489)
  t796 = extract<31:24>(v7488)
  t797 = extract<23:16>(v7488)
  t798 = extract<15:8>(v7488)
  t799 = (v7601 - v7599)
  t800 = extract<31:0>(v7601)
  t801 = (extract<7:0>(v7601) & (((~(v7605) & ~(v7609)) == 1) ? 0x1 : 0x0))
  t802 = zext<?>(v7828)
  t803 = extract<63:56>(v7830)
  t804 = extract<55:48>(v7830)
  t805 = extract<47:40>(v7830)
  t806 = extract<39:32>(v7830)
  t807 = extract<31:24>(v7829)
  t808 = extract<23:16>(v7829)
  t809 = extract<15:8>(v7829)
  t810 = (v7914 - v7921)
  t811 = extract<63:56>(v7417)
  t812 = extract<55:48>(v7417)
  t813 = extract<47:40>(v7417)
  t814 = extract<39:32>(v7417)
  t815 = extract<31:24>(v7417)
  t816 = extract<23:16>(v7417)
  t817 = extract<15:8>(v7417)
  t818 = (((v7852 == 1) ? 0x1 : 0x0) & (((~(v7605) & ~(v7609)) == 1) ? 0x1 : 0x0))
  t819 = zext<?>(v7995)
  t820 = (extract<31:0>(v7940) & v7996)
  t821 = extract<63:56>(v8000)
  t822 = extract<55:48>(v8000)
  t823 = extract<47:40>(v8000)
  t824 = extract<39:32>(v8000)
  t825 = extract<31:24>(v7999)
  t826 = extract<23:16>(v7999)
  t827 = extract<15:8>(v7999)
  t828 = extract<63:56>(v7621)
  t829 = extract<55:48>(v7621)
  t830 = extract<47:40>(v7621)
  t831 = extract<39:32>(v7621)
  t832 = extract<31:24>(v7621)
  t833 = extract<23:16>(v7621)
  t834 = extract<15:8>(v7621)
  t835 = extract<63:56>(v7843)
  t836 = extract<55:48>(v7843)
  t837 = extract<47:40>(v7843)
  t838 = extract<39:32>(v7843)
  t839 = extract<31:24>(v7843)
  t840 = extract<23:16>(v7843)
  t841 = extract<15:8>(v7843)
  t842 = (v7601 - v8094)
  t843 = (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0)
  t844 = extract<63:56>(v7946)
  t845 = extract<55:48>(v7946)
  t846 = extract<47:40>(v7946)
  t847 = extract<39:32>(v7946)
  t848 = extract<31:24>(v7946)
  t849 = extract<23:16>(v7946)
  t850 = extract<15:8>(v7946)
  t851 = extract<31:0>(v8096)
  t852 = (extract<7:0>(v8096) & (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0))
  t853 = zext<?>(v8344)
  t854 = extract<63:56>(v8182)
  t855 = extract<55:48>(v8182)
  t856 = extract<47:40>(v8182)
  t857 = extract<39:32>(v8182)
  t858 = extract<31:24>(v8182)
  t859 = extract<23:16>(v8182)
  t860 = extract<15:8>(v8182)
  t861 = extract<63:56>(v8416)
  t862 = extract<55:48>(v8416)
  t863 = extract<47:40>(v8416)
  t864 = extract<39:32>(v8416)
  t865 = extract<31:24>(v8416)
  t866 = extract<23:16>(v8416)
  t867 = extract<15:8>(v8416)
  t868 = (v8447 - v8454)
  t869 = (((v8357 == 1) ? 0x1 : 0x0) & (((~(v8100) & ~(v8104)) == 1) ? 0x1 : 0x0))
  t870 = zext<?>(v8473)
  t871 = (extract<31:0>(v8471) & v8474)
  t872 = extract<63:56>(v8615)
  t873 = extract<55:48>(v8615)
  t874 = extract<47:40>(v8615)
  t875 = extract<39:32>(v8615)
  t876 = extract<31:24>(v8615)
  t877 = extract<23:16>(v8615)
  t878 = extract<15:8>(v8615)
  t879 = extract<63:56>(v8650)
  t880 = extract<55:48>(v8650)
  t881 = extract<47:40>(v8650)
  t882 = extract<39:32>(v8650)
  t883 = extract<31:24>(v8650)
  t884 = extract<23:16>(v8650)
  t885 = extract<15:8>(v8650)
  t886 = extract<63:56>(v8623)
  t887 = extract<55:48>(v8623)
  t888 = extract<47:40>(v8623)
  t889 = extract<39:32>(v8623)
  t890 = extract<31:24>(v8623)
  t891 = extract<23:16>(v8623)
  t892 = extract<15:8>(v8623)
  t893 = extract<63:56>(v8776)
  t894 = extract<55:48>(v8776)
  t895 = extract<47:40>(v8776)
  t896 = extract<39:32>(v8776)
  t897 = extract<31:24>(v8776)
  t898 = extract<23:16>(v8776)
  t899 = extract<15:8>(v8776)
  t900 = extract<63:56>(v8840)
  t901 = extract<55:48>(v8840)
  t902 = extract<47:40>(v8840)
  t903 = extract<39:32>(v8840)
  t904 = extract<31:24>(v8840)
  t905 = extract<23:16>(v8840)
  t906 = extract<15:8>(v8840)
  t907 = extract<63:56>(v8754)
  t908 = extract<55:48>(v8754)
  t909 = extract<47:40>(v8754)
  t910 = extract<39:32>(v8754)
  t911 = extract<31:24>(v8754)
  t912 = extract<23:16>(v8754)
  t913 = extract<15:8>(v8754)
  t914 = extract<63:56>(v8884)
  t915 = extract<55:48>(v8884)
  t916 = extract<47:40>(v8884)
  t917 = extract<39:32>(v8884)
  t918 = extract<31:24>(v8884)
  t919 = extract<23:16>(v8884)
  t920 = extract<15:8>(v8884)
  t921 = extract<63:56>(v8917)
  t922 = extract<55:48>(v8917)
  t923 = extract<47:40>(v8917)
  t924 = extract<39:32>(v8917)
  t925 = extract<31:24>(v8917)
  t926 = extract<23:16>(v8917)
  t927 = extract<15:8>(v8917)
  t928 = extract<63:56>(v8986)
  t929 = extract<55:48>(v8986)
  t930 = extract<47:40>(v8986)
  t931 = extract<39:32>(v8986)
  t932 = extract<31:24>(v8986)
  t933 = extract<23:16>(v8986)
  t934 = extract<15:8>(v8986)
  t935 = extract<63:56>(v9073)
  t936 = extract<55:48>(v9073)
  t937 = extract<47:40>(v9073)
  t938 = extract<39:32>(v9073)
  t939 = extract<31:24>(v9073)
  t940 = extract<23:16>(v9073)
  t941 = extract<15:8>(v9073)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181458c8b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a273a6: mov rbp, rsp
    rbp = v2770;

    // 0x180a273b0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180a273b8: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x180a273c0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180a273f3: mov rax, rdx
    rax = v2828;

    // 0x180a27406: imul rsi, r8
    rsi = v2848;

    // 0x180a27437: mov rsi, rdx
    rsi = v2828;

    // 0x180a2744a: imul rdi, r8
    rdi = v2916;

    // 0x180a27475: imul rsi, r8
    rsi = v2974;

    // 0x180a27490: mov r15, r9
    r15 = v2796;

    // 0x180a274b5: mov rdi, r14
    rdi = v2794;

    // 0x180a274b8: xor rdi, rsi
    rdi = t1;

    // 0x180a274bb: imul rdi, rsi
    rdi = t2;

    // 0x180a274bf: mov rcx, rdi
    rcx = v3067;

    // 0x180a274c2: shr rcx, 0x3c
    rcx = t3;

    // 0x180a274c6: mov rdx, rdi
    rdx = v3067;

    // 0x180a274c9: shr rdx, 0x20
    rdx = t4;

    // 0x180a274cd: shr rdx, cl
    rdx = t5;

    // 0x180a274da: mov r10, r14
    r10 = v2794;

    // 0x180a274dd: xor r10, r9
    r10 = t6;

    // 0x180a274e0: imul r10, r9
    r10 = t7;

    // 0x180a274e4: mov rcx, r10
    rcx = v3107;

    // 0x180a274e7: shr rcx, 0x3c
    rcx = t8;

    // 0x180a274eb: mov r11, r10
    r11 = v3107;

    // 0x180a274ee: shr r11, 0x20
    r11 = t9;

    // 0x180a274f2: shr r11, cl
    r11 = t10;

    // 0x180a274f5: xor rdx, rdi
    rdx = t11;

    // 0x180a274f8: imul rdx, rsi
    rdx = t12;

    // 0x180a274fc: xor r11, r10
    r11 = t13;

    // 0x180a274ff: imul r11, r9
    r11 = t14;

    // 0x180a27503: xor r11, rdx
    r11 = t15;

    // 0x180a27510: add rsi, r11
    rsi = t16;

    // 0x180a2751d: mov r9, r14
    r9 = v2794;

    // 0x180a27520: xor r9, rdi
    r9 = t17;

    // 0x180a27523: imul r9, rdi
    r9 = t18;

    // 0x180a27527: mov rcx, r9
    rcx = v3186;

    // 0x180a2752a: shr rcx, 0x3c
    rcx = t19;

    // 0x180a2752e: mov r10, r9
    r10 = v3186;

    // 0x180a27531: shr r10, 0x20
    r10 = t20;

    // 0x180a27535: shr r10, cl
    r10 = t21;

    // 0x180a27538: xor r10, r9
    r10 = t22;

    // 0x180a2753b: imul r10, rdi
    r10 = t23;

    // 0x180a2753f: xor r10, rdx
    r10 = t24;

    // 0x180a2754c: xor r9, r10
    r9 = t25;

    // 0x180a27559: mov r10, r14
    r10 = v2794;

    // 0x180a27563: xor r10, rdi
    r10 = t26;

    // 0x180a27566: imul r10, rdi
    r10 = t27;

    // 0x180a2756a: mov rcx, r10
    rcx = v3264;

    // 0x180a2756d: shr rcx, 0x3c
    rcx = t28;

    // 0x180a27571: mov r11, r10
    r11 = v3264;

    // 0x180a27574: shr r11, 0x20
    r11 = t29;

    // 0x180a27578: shr r11, cl
    r11 = t30;

    // 0x180a2757b: xor r11, r10
    r11 = t31;

    // 0x180a2757e: imul r11, rdi
    r11 = t32;

    // 0x180a27582: xor r11, rdx
    r11 = t33;

    // 0x180a2758f: xor rcx, r11
    rcx = t34;

    // 0x180a27594: or rcx, r9
    rcx = t35;

    // 0x180a27597: sete dil
    rdi = t36;

    // 0x180a275a5: mov r10, r14
    r10 = v2794;

    // 0x180a275a8: xor r10, r9
    r10 = t37;

    // 0x180a275ab: imul r10, r9
    r10 = t38;

    // 0x180a275af: mov rcx, r10
    rcx = v3347;

    // 0x180a275b2: shr rcx, 0x3c
    rcx = t39;

    // 0x180a275b6: mov r11, r10
    r11 = v3347;

    // 0x180a275b9: shr r11, 0x20
    r11 = t40;

    // 0x180a275bd: shr r11, cl
    r11 = t41;

    // 0x180a275c0: xor r11, r10
    r11 = t42;

    // 0x180a275c3: imul r11, r9
    r11 = t43;

    // 0x180a275c7: xor r11, rdx
    r11 = t44;

    // 0x180a275d9: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180a275e1: sete dl
    rdx = t45;

    // 0x180a275e4: and edx, edi
    rdx = t46;

    // 0x180a275e6: imul rdx, rsi
    rdx = t47;

    // 0x180a275f4: mov rsi, r13
    rsi = v3411;

    // 0x180a275f7: xor rsi, r9
    rsi = v3427;

    // 0x180a275fe: mov rcx, rsi
    rcx = v3438;

    // 0x180a27605: mov rdi, rsi
    rdi = v3438;

    // 0x180a2761c: mov r14, r13
    r14 = v3411;

    // 0x180a2761f: xor r14, r10
    r14 = v3474;

    // 0x180a27626: mov rcx, r14
    rcx = v3485;

    // 0x180a2762d: mov rsi, r14
    rsi = v3485;

    // 0x180a2764f: mov r10, r13
    r10 = v3411;

    // 0x180a27652: xor r10, r9
    r10 = v3536;

    // 0x180a27659: mov rcx, r10
    rcx = v3547;

    // 0x180a27660: mov r14, r10
    r14 = v3547;

    // 0x180a276a2: sub r10, rdx
    r10 = t48;

    // 0x180a276a5: add r10, 0x49ab
    r10 = t49;

    // 0x180a276ac: imul r10, r9
    r10 = v3642;

    // 0x180a276c1: mov r14, r13
    r14 = v3411;

    // 0x180a276c4: xor r14, r9
    r14 = v3663;

    // 0x180a276cb: mov rcx, r14
    rcx = v3674;

    // 0x180a276d2: mov r15, r14
    r15 = v3674;

    // 0x180a276e0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a276e8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180a276f1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a276fd: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x180a27702: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a27744: mov r9, rcx
    r9 = v3822;

    // 0x180a27755: mov rdi, r13
    rdi = v3411;

    // 0x180a27758: xor rdi, rax
    rdi = v3842;

    // 0x180a2775f: mov rcx, rdi
    rcx = v3853;

    // 0x180a27766: mov r8, rdi
    r8 = v3853;

    // 0x180a2777a: add r10, rdx
    r10 = t50;

    // 0x180a2777d: sub r8, r10
    r8 = t51;

    // 0x180a2778a: add rax, r8
    rax = t52;

    // 0x180a27791: mov rcx, rax
    rcx = v3926;

    // 0x180a2779e: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x180a277a8: add rcx, r10
    rcx = v3900;

    // 0x180a277ab: mov rbx, rcx
    rbx = v3946;

    // 0x180a277b8: mov r8, r11
    r8 = v3753;

    // 0x180a277bb: xor r8, rdi
    r8 = t53;

    // 0x180a277be: imul r8, rdi
    r8 = t54;

    // 0x180a277c2: mov rcx, r8
    rcx = v3967;

    // 0x180a277c5: shr rcx, 0x3c
    rcx = t55;

    // 0x180a277c9: mov rdx, r8
    rdx = v3967;

    // 0x180a277cc: shr rdx, 0x20
    rdx = t56;

    // 0x180a277d0: shr rdx, cl
    rdx = t57;

    // 0x180a277dd: mov r14, r11
    r14 = v3753;

    // 0x180a277e0: xor r14, r10
    r14 = t58;

    // 0x180a277e3: imul r14, r10
    r14 = t59;

    // 0x180a277e7: mov rcx, r14
    rcx = v4007;

    // 0x180a277ea: shr rcx, 0x3c
    rcx = t60;

    // 0x180a277ee: mov rsi, r14
    rsi = v4007;

    // 0x180a277f1: shr rsi, 0x20
    rsi = t61;

    // 0x180a277f5: shr rsi, cl
    rsi = t62;

    // 0x180a277f8: xor rdx, r8
    rdx = t63;

    // 0x180a277fb: imul rdx, rdi
    rdx = t64;

    // 0x180a277ff: xor rsi, r14
    rsi = t65;

    // 0x180a27802: imul rsi, r10
    rsi = t66;

    // 0x180a27806: xor rdx, rsi
    rdx = t67;

    // 0x180a27813: xor rdi, rdx
    rdi = t68;

    // 0x180a27820: mov r8, r11
    r8 = v3753;

    // 0x180a27823: xor r8, rdx
    r8 = t69;

    // 0x180a27826: imul r8, rdx
    r8 = t70;

    // 0x180a2782a: mov rcx, r8
    rcx = v4085;

    // 0x180a2782d: shr rcx, 0x3c
    rcx = t71;

    // 0x180a27831: mov r10, r8
    r10 = v4085;

    // 0x180a27834: shr r10, 0x20
    r10 = t72;

    // 0x180a27838: shr r10, cl
    r10 = t73;

    // 0x180a2783b: xor r10, r8
    r10 = t74;

    // 0x180a2783e: imul r10, rdx
    r10 = t75;

    // 0x180a27842: xor r10, rsi
    r10 = t76;

    // 0x180a2784f: xor rcx, r10
    rcx = t77;

    // 0x180a27861: sub r9, rbx
    r9 = t78;

    // 0x180a2786b: imul r9, rdx
    r9 = v4152;

    // 0x180a2786f: or rcx, rdi
    rcx = t79;

    // 0x180a27872: sete dl
    rdx = t80;

    // 0x180a2787f: mov r8, r11
    r8 = v3753;

    // 0x180a27882: xor r8, rdi
    r8 = t81;

    // 0x180a27885: imul r8, rdi
    r8 = t82;

    // 0x180a27889: mov rcx, r8
    rcx = v4197;

    // 0x180a2788c: shr rcx, 0x3c
    rcx = t83;

    // 0x180a27890: mov r15, r8
    r15 = v4197;

    // 0x180a27893: shr r15, 0x20
    r15 = t84;

    // 0x180a27897: shr r15, cl
    r15 = t85;

    // 0x180a2789a: xor r15, r8
    r15 = t86;

    // 0x180a2789d: imul r15, rdi
    r15 = t87;

    // 0x180a278a1: and dl, al
    rdx = t88;

    // 0x180a278a3: xor r15, rsi
    r15 = t89;

    // 0x180a278b5: sete cl
    rcx = t90;

    // 0x180a278b8: mov rdi, rcx
    rdi = v4268;

    // 0x180a278c5: mov r8, r11
    r8 = v3753;

    // 0x180a278c8: mov r14, r11
    r14 = v3753;

    // 0x180a278cf: xor r8, rax
    r8 = t91;

    // 0x180a278d2: imul r8, rax
    r8 = t92;

    // 0x180a278d6: mov rcx, r8
    rcx = v4296;

    // 0x180a278d9: shr rcx, 0x3c
    rcx = t93;

    // 0x180a278dd: mov r11, r8
    r11 = v4296;

    // 0x180a278e0: shr r11, 0x20
    r11 = t94;

    // 0x180a278e4: shr r11, cl
    r11 = t95;

    // 0x180a278e7: movzx ecx, dl
    rcx = t96;

    // 0x180a278ea: and edi, ecx
    rdi = t97;

    // 0x180a278f0: xor r11, r8
    r11 = t98;

    // 0x180a278f3: imul r11, rax
    r11 = t99;

    // 0x180a278f7: xor r11, rsi
    r11 = t100;

    // 0x180a278fa: mov rax, r11
    rax = v4359;

    // 0x180a278fd: sub rax, rbx
    rax = t101;

    // 0x180a27900: mov r10, rbx
    r10 = v3954;

    // 0x180a27907: mov r8, r9
    r8 = v4173;

    // 0x180a2790e: sub rax, r9
    rax = t102;

    // 0x180a2791b: add rbx, rax
    rbx = t103;

    // 0x180a2791e: imul rbx, rdi
    rbx = t104;

    // 0x180a2792c: mov r9, r12
    r9 = v3934;

    // 0x180a27932: seta r15b
    r15 = t105;

    // 0x180a27944: mov rsi, r13
    rsi = v3411;

    // 0x180a27947: xor rsi, rax
    rsi = v4442;

    // 0x180a2794e: mov rcx, rsi
    rcx = v4453;

    // 0x180a27955: mov rdi, rsi
    rdi = v4453;

    // 0x180a27969: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2936;

    // 0x180a27982: mov rsi, r13
    rsi = v3411;

    // 0x180a27985: mov rdx, r13
    rdx = v3411;

    // 0x180a27988: xor rsi, rax
    rsi = v4508;

    // 0x180a2798f: mov rcx, rsi
    rcx = v4521;

    // 0x180a27996: mov r12, rsi
    r12 = v4521;

    // 0x180a2799d: shr r12, cl
    r12 = v4536;

    // 0x180a279c1: mov rsi, rdx
    rsi = v4512;

    // 0x180a279c4: xor rsi, rax
    rsi = v4577;

    // 0x180a279cb: mov rcx, rsi
    rcx = v4588;

    // 0x180a279d2: mov r12, rsi
    r12 = v4588;

    // 0x180a279f9: lea rsi, [r8 + rbx]
    rsi = t106;

    // 0x180a279fd: add rsi, r10
    rsi = t107;

    // 0x180a27a0a: sub r8, rsi
    r8 = t108;

    // 0x180a27a11: imul r8, r12
    r8 = v4665;

    // 0x180a27a26: mov r9, rdx
    r9 = v4512;

    // 0x180a27a2d: xor rdx, r10
    rdx = v4688;

    // 0x180a27a34: mov rcx, rdx
    rcx = v4710;

    // 0x180a27a3b: mov rax, rdx
    rax = v4710;

    // 0x180a27a4f: mov r15, qword ptr [rbp - 0x10]
    r15 = v2994;

    // 0x180a27a53: mov r14, qword ptr [rbp - 0x90]
    r14 = v3037;

    // 0x180a27a91: xor r9, rax
    r9 = v4809;

    // 0x180a27a98: mov rcx, r9
    rcx = v4818;

    // 0x180a27a9f: mov r13, r9
    r13 = v4818;

    // 0x180a27ab3: mov rax, r13
    rax = v4858;

    // 0x180a27ab6: sub rax, qword ptr [rbp - 0x40]
    rax = t109;

    // 0x180a27aba: sub rax, qword ptr [rbp - 0x48]
    rax = t110;

    // 0x180a27abe: sub rax, rbx
    rax = t111;

    // 0x180a27ac1: sub rax, r8
    rax = t112;

    // 0x180a27ace: add rdx, rax
    rdx = t113;

    // 0x180a27ad1: add rsi, qword ptr [rbp - 0x38]
    rsi = t114;

    // 0x180a27ad5: add rsi, r8
    rsi = t115;

    // 0x180a27ae2: add rax, rsi
    rax = t116;

    // 0x180a27ae9: add rax, rdx
    rax = v4927;

    // 0x180a27aec: mov rsi, rax
    rsi = v4939;

    // 0x180a27afd: add rdx, r11
    rdx = t117;

    // 0x180a27b00: mov rax, qword ptr [rbp - 0x18]
    rax = v4160;

    // 0x180a27b04: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4330;

    // 0x180a27b08: or rax, rcx
    rax = t118;

    // 0x180a27b0f: imul rdx, rcx
    rdx = t119;

    // 0x180a27b13: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x180a27b1a: mov r15, r14
    r15 = v4802;

    // 0x180a27b1d: or r15, r12
    r15 = v4673;

    // 0x180a27b27: sub rsi, rdx
    rsi = t120;

    // 0x180a27b2a: imul rsi, r12
    rsi = v5020;

    // 0x180a27b2e: or r12, qword ptr [rbp - 0x30]
    r12 = v4673;

    // 0x180a27b32: or r12, qword ptr [rbp - 0x28]
    r12 = v5032;

    // 0x180a27b36: or r12, rax
    r12 = t121;

    // 0x180a27b39: or r12, r14
    r12 = v5046;

    // 0x180a27b3c: mov rax, qword ptr [rbp - 0x70]
    rax = v3755;

    // 0x180a27b40: mov rdi, rax
    rdi = v5060;

    // 0x180a27b43: mov r8, qword ptr [rbp - 0x78]
    r8 = v3727;

    // 0x180a27b47: sub rdi, r8
    rdi = t122;

    // 0x180a27b4a: imul rdi, r12
    rdi = t123;

    // 0x180a27b4e: add rdi, r8
    rdi = t124;

    // 0x180a27b51: mov r11, qword ptr [rbp - 0x98]
    r11 = v2794;

    // 0x180a27b58: sub r8, r11
    r8 = t125;

    // 0x180a27b5b: imul r8, r12
    r8 = t126;

    // 0x180a27b5f: add r8, r11
    r8 = t127;

    // 0x180a27b70: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2796;

    // 0x180a27b77: mov r10, qword ptr [rbp - 0x60]
    r10 = v3753;

    // 0x180a27b7b: sub r10, r8
    r10 = t128;

    // 0x180a27b88: add r9, r10
    r9 = t129;

    // 0x180a27b98: imul r9, r12
    r9 = t130;

    // 0x180a27b9c: add r10, r9
    r10 = t131;

    // 0x180a27baa: mov rdi, r11
    rdi = v5086;

    // 0x180a27bad: sub rdi, rax
    rdi = t132;

    // 0x180a27bb0: imul rdi, r12
    rdi = t133;

    // 0x180a27bb4: add rdi, rax
    rdi = t134;

    // 0x180a27bbe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4512;

    // 0x180a27bc2: sub rdi, rax
    rdi = t135;

    // 0x180a27bc5: imul rdi, r12
    rdi = t136;

    // 0x180a27bc9: add rdi, rax
    rdi = t137;

    // 0x180a27c0a: imul r9, r15
    r9 = v5288;

    // 0x180a27c18: sub r13, rdx
    r13 = t138;

    // 0x180a27c1b: sub r13, rsi
    r13 = t139;

    // 0x180a27c28: add rdi, r13
    rdi = t140;

    // 0x180a27c2f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3740;

    // 0x180a27c36: mov r9, qword ptr [rbp - 0x38]
    r9 = v3714;

    // 0x180a27c3d: add r9, rdx
    r9 = t141;

    // 0x180a27c40: add r9, rsi
    r9 = t142;

    // 0x180a27c4d: add rdx, r9
    rdx = t143;

    // 0x180a27c50: add rdx, rdi
    rdx = v5389;

    // 0x180a27c5a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3822;

    // 0x180a27c5e: or rdi, qword ptr [rbp - 0x30]
    rdi = v3614;

    // 0x180a27c6c: imul rdx, rdi
    rdx = v5425;

    // 0x180a27c7a: imul rdi, rsi
    rdi = v5431;

    // 0x180a27c8b: imul rsi, qword ptr [rbp - 0x18]
    rsi = t144;

    // 0x180a27c90: sub rdi, rsi
    rdi = t145;

    // 0x180a27c93: mov r9, rdi
    r9 = v5451;

    // 0x180a27ca0: add rdi, r9
    rdi = t146;

    // 0x180a27ca3: imul rdi, r15
    rdi = v5463;

    // 0x180a27caa: add rdx, rsi
    rdx = t147;

    // 0x180a27cad: add rdx, rdi
    rdx = t148;

    // 0x180a27cba: add rax, rdx
    rax = t149;

    // 0x180a27cbd: add rax, qword ptr [rbp - 0x10]
    rax = t150;

    // 0x180a27cc1: mov r12, rcx
    r12 = v4996;

    // 0x180a27ccb: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5310;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5397;

    // 0x18039059f: mov rsp, r12
    rsp = v5517;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;

    // 0x1803905d6: mov r12, rsp
    r12 = v6340;

    // 0x181142a6e: mov rax, qword ptr [r12]
    rax = v4947;

    // 0x181142a7c: add rcx, rax
    rcx = t162;

    // 0x181142a8d: add rdx, rax
    rdx = t163;

    // 0x181142a98: add rcx, qword ptr [r12 + 0x50]
    rcx = t164;

    // 0x181142aa7: add rax, rcx
    rax = t165;

    // 0x180a273a6: mov rbp, rsp
    rbp = v6432;

    // 0x180a273b8: mov r14, qword ptr [r12 + 0xc8]
    r14 = v5208;

    // 0x180a273c0: mov r9, qword ptr [r12 + 0x198]
    r9 = v6393;

    // 0x180a273d2: xor rbx, r9
    rbx = t166;

    // 0x180a273e5: seta r8b
    r8 = t167;

    // 0x180a273f3: mov rax, rdx
    rax = v6490;

    // 0x180a273f6: sub rax, rbx
    rax = t168;

    // 0x180a27403: add rsi, rax
    rsi = t169;

    // 0x180a27406: imul rsi, r8
    rsi = t170;

    // 0x180a2740a: add rbx, rcx
    rbx = t171;

    // 0x180a2740d: add rbx, rsi
    rbx = t172;

    // 0x180a2741a: xor rsi, r9
    rsi = t173;

    // 0x180a27427: add rax, rsi
    rax = t174;

    // 0x180a27434: xor r10, r9
    r10 = t175;

    // 0x180a27437: mov rsi, rdx
    rsi = v6490;

    // 0x180a2743a: sub rsi, r10
    rsi = t176;

    // 0x180a27447: add rdi, rsi
    rdi = t177;

    // 0x180a2744a: imul rdi, r8
    rdi = t178;

    // 0x180a2744e: add r10, rcx
    r10 = t179;

    // 0x180a27451: add r10, rdi
    r10 = t180;

    // 0x180a27462: xor rdi, r9
    rdi = t181;

    // 0x180a27465: sub rdx, rdi
    rdx = t182;

    // 0x180a27472: add rsi, rdx
    rsi = t183;

    // 0x180a27475: imul rsi, r8
    rsi = t184;

    // 0x180a27479: add rdi, rcx
    rdi = t185;

    // 0x180a2747c: add rdi, rsi
    rdi = t186;

    // 0x180a2748d: xor rcx, r9
    rcx = t187;

    // 0x180a27490: mov r15, r9
    r15 = v6458;

    // 0x180a274a1: add rdx, rcx
    rdx = t188;

    // 0x180a274b5: mov rdi, r14
    rdi = v6456;

    // 0x180a274b8: xor rdi, rsi
    rdi = t189;

    // 0x180a274bb: imul rdi, rsi
    rdi = t190;

    // 0x180a274bf: mov rcx, rdi
    rcx = v6729;

    // 0x180a274c2: shr rcx, 0x3c
    rcx = t191;

    // 0x180a274c6: mov rdx, rdi
    rdx = v6729;

    // 0x180a274c9: shr rdx, 0x20
    rdx = t192;

    // 0x180a274cd: shr rdx, cl
    rdx = t193;

    // 0x180a274da: mov r10, r14
    r10 = v6456;

    // 0x180a274dd: xor r10, r9
    r10 = t194;

    // 0x180a274e0: imul r10, r9
    r10 = t195;

    // 0x180a274e4: mov rcx, r10
    rcx = v6769;

    // 0x180a274e7: shr rcx, 0x3c
    rcx = t196;

    // 0x180a274eb: mov r11, r10
    r11 = v6769;

    // 0x180a274ee: shr r11, 0x20
    r11 = t197;

    // 0x180a274f2: shr r11, cl
    r11 = t198;

    // 0x180a274f5: xor rdx, rdi
    rdx = t199;

    // 0x180a274f8: imul rdx, rsi
    rdx = t200;

    // 0x180a274fc: xor r11, r10
    r11 = t201;

    // 0x180a274ff: imul r11, r9
    r11 = t202;

    // 0x180a27503: xor r11, rdx
    r11 = t203;

    // 0x180a27510: add rsi, r11
    rsi = t204;

    // 0x180a2751d: mov r9, r14
    r9 = v6456;

    // 0x180a27520: xor r9, rdi
    r9 = t205;

    // 0x180a27523: imul r9, rdi
    r9 = t206;

    // 0x180a27527: mov rcx, r9
    rcx = v6848;

    // 0x180a2752a: shr rcx, 0x3c
    rcx = t207;

    // 0x180a2752e: mov r10, r9
    r10 = v6848;

    // 0x180a27531: shr r10, 0x20
    r10 = t208;

    // 0x180a27535: shr r10, cl
    r10 = t209;

    // 0x180a27538: xor r10, r9
    r10 = t210;

    // 0x180a2753b: imul r10, rdi
    r10 = t211;

    // 0x180a2753f: xor r10, rdx
    r10 = t212;

    // 0x180a2754c: xor r9, r10
    r9 = t213;

    // 0x180a27559: mov r10, r14
    r10 = v6456;

    // 0x180a27563: xor r10, rdi
    r10 = t214;

    // 0x180a27566: imul r10, rdi
    r10 = t215;

    // 0x180a2756a: mov rcx, r10
    rcx = v6926;

    // 0x180a2756d: shr rcx, 0x3c
    rcx = t216;

    // 0x180a27571: mov r11, r10
    r11 = v6926;

    // 0x180a27574: shr r11, 0x20
    r11 = t217;

    // 0x180a27578: shr r11, cl
    r11 = t218;

    // 0x180a2757b: xor r11, r10
    r11 = t219;

    // 0x180a2757e: imul r11, rdi
    r11 = t220;

    // 0x180a27582: xor r11, rdx
    r11 = t221;

    // 0x180a2758f: xor rcx, r11
    rcx = t222;

    // 0x180a27594: or rcx, r9
    rcx = t223;

    // 0x180a27597: sete dil
    rdi = t224;

    // 0x180a275a5: mov r10, r14
    r10 = v6456;

    // 0x180a275a8: xor r10, r9
    r10 = t225;

    // 0x180a275ab: imul r10, r9
    r10 = t226;

    // 0x180a275af: mov rcx, r10
    rcx = v7009;

    // 0x180a275b2: shr rcx, 0x3c
    rcx = t227;

    // 0x180a275b6: mov r11, r10
    r11 = v7009;

    // 0x180a275b9: shr r11, 0x20
    r11 = t228;

    // 0x180a275bd: shr r11, cl
    r11 = t229;

    // 0x180a275c0: xor r11, r10
    r11 = t230;

    // 0x180a275c3: imul r11, r9
    r11 = t231;

    // 0x180a275c7: xor r11, rdx
    r11 = t232;

    // 0x180a275d9: mov r13, qword ptr [r12 + 0x170]
    r13 = v5241;

    // 0x180a275e1: sete dl
    rdx = t233;

    // 0x180a275e4: and edx, edi
    rdx = t234;

    // 0x180a275e6: imul rdx, rsi
    rdx = t235;

    // 0x180a275f4: mov rsi, r13
    rsi = v7073;

    // 0x180a275f7: xor rsi, r9
    rsi = t236;

    // 0x180a275fa: imul rsi, r9
    rsi = t237;

    // 0x180a275fe: mov rcx, rsi
    rcx = v7100;

    // 0x180a27601: shr rcx, 0x3c
    rcx = t238;

    // 0x180a27605: mov rdi, rsi
    rdi = v7100;

    // 0x180a27608: shr rdi, 0x20
    rdi = t239;

    // 0x180a2760c: shr rdi, cl
    rdi = t240;

    // 0x180a2760f: xor rdi, rsi
    rdi = t241;

    // 0x180a2761c: mov r14, r13
    r14 = v7073;

    // 0x180a2761f: xor r14, r10
    r14 = t242;

    // 0x180a27622: imul r14, r10
    r14 = t243;

    // 0x180a27626: mov rcx, r14
    rcx = v7147;

    // 0x180a27629: shr rcx, 0x3c
    rcx = t244;

    // 0x180a2762d: mov rsi, r14
    rsi = v7147;

    // 0x180a27630: shr rsi, 0x20
    rsi = t245;

    // 0x180a27634: shr rsi, cl
    rsi = t246;

    // 0x180a27637: imul rdi, r9
    rdi = t247;

    // 0x180a2763b: xor rsi, r14
    rsi = t248;

    // 0x180a2763e: imul rsi, r10
    rsi = t249;

    // 0x180a27642: xor rdi, rsi
    rdi = t250;

    // 0x180a2764f: mov r10, r13
    r10 = v7073;

    // 0x180a27652: xor r10, r9
    r10 = t251;

    // 0x180a27655: imul r10, r9
    r10 = t252;

    // 0x180a27659: mov rcx, r10
    rcx = v7209;

    // 0x180a2765c: shr rcx, 0x3c
    rcx = t253;

    // 0x180a27660: mov r14, r10
    r14 = v7209;

    // 0x180a27663: shr r14, 0x20
    r14 = t254;

    // 0x180a27667: shr r14, cl
    r14 = t255;

    // 0x180a27674: xor rcx, rdi
    rcx = t256;

    // 0x180a27677: xor r14, r10
    r14 = t257;

    // 0x180a2767a: imul r14, r9
    r14 = t258;

    // 0x180a2767e: xor r14, rsi
    r14 = t259;

    // 0x180a2768b: xor rdi, r14
    rdi = t260;

    // 0x180a2768e: mov r9d, r15d
    r9 = t261;

    // 0x180a27691: and r9d, r8d
    r9 = t262;

    // 0x180a276a2: sub r10, rdx
    r10 = t263;

    // 0x180a276a5: add r10, 0x49ab
    r10 = t264;

    // 0x180a276ac: imul r10, r9
    r10 = t265;

    // 0x180a276b0: or rdi, rcx
    rdi = t266;

    // 0x180a276b3: sete dil
    rdi = t267;

    // 0x180a276c1: mov r14, r13
    r14 = v7073;

    // 0x180a276c4: xor r14, r9
    r14 = t268;

    // 0x180a276c7: imul r14, r9
    r14 = t269;

    // 0x180a276cb: mov rcx, r14
    rcx = v7338;

    // 0x180a276ce: shr rcx, 0x3c
    rcx = t270;

    // 0x180a276d2: mov r15, r14
    r15 = v7338;

    // 0x180a276d5: shr r15, 0x20
    r15 = t271;

    // 0x180a276d9: shr r15, cl
    r15 = t272;

    // 0x180a276e0: mov rcx, qword ptr [r12]
    rcx = v6372;

    // 0x180a276e8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5100;

    // 0x180a276fd: mov r11, qword ptr [r12 + 0x78]
    r11 = v5164;

    // 0x180a27702: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5078;

    // 0x180a2771c: xor r15, r14
    r15 = t273;

    // 0x180a2771f: imul r15, r9
    r15 = t274;

    // 0x180a27723: and r8b, dil
    r8 = t275;

    // 0x180a27726: xor r15, rsi
    r15 = t276;

    // 0x180a2773b: sete cl
    rcx = t277;

    // 0x180a2773e: movzx eax, r8b
    rax = t278;

    // 0x180a27742: and ecx, eax
    rcx = t279;

    // 0x180a27744: mov r9, rcx
    r9 = v7489;

    // 0x180a27755: mov rdi, r13
    rdi = v7073;

    // 0x180a27758: xor rdi, rax
    rdi = t280;

    // 0x180a2775b: imul rdi, rax
    rdi = t281;

    // 0x180a2775f: mov rcx, rdi
    rcx = v7520;

    // 0x180a27762: shr rcx, 0x3c
    rcx = t282;

    // 0x180a27766: mov r8, rdi
    r8 = v7520;

    // 0x180a27769: shr r8, 0x20
    r8 = t283;

    // 0x180a2776d: shr r8, cl
    r8 = t284;

    // 0x180a27770: xor r8, rdi
    r8 = t285;

    // 0x180a27773: imul r8, rax
    r8 = t286;

    // 0x180a27777: xor r8, rsi
    r8 = t287;

    // 0x180a2777a: add r10, rdx
    r10 = t288;

    // 0x180a2777d: sub r8, r10
    r8 = t289;

    // 0x180a2778a: add rax, r8
    rax = t290;

    // 0x180a2778d: imul rax, r9
    rax = t291;

    // 0x180a27791: mov rcx, rax
    rcx = v7593;

    // 0x180a2779e: mov r12, qword ptr [rbp - 0x20]
    r12 = v6458;

    // 0x180a277a5: seta al
    rax = t292;

    // 0x180a277a8: add rcx, r10
    rcx = t293;

    // 0x180a277ab: mov rbx, rcx
    rbx = v7613;

    // 0x180a277b8: mov r8, r11
    r8 = v7417;

    // 0x180a277bb: xor r8, rdi
    r8 = t294;

    // 0x180a277be: imul r8, rdi
    r8 = t295;

    // 0x180a277c2: mov rcx, r8
    rcx = v7634;

    // 0x180a277c5: shr rcx, 0x3c
    rcx = t296;

    // 0x180a277c9: mov rdx, r8
    rdx = v7634;

    // 0x180a277cc: shr rdx, 0x20
    rdx = t297;

    // 0x180a277d0: shr rdx, cl
    rdx = t298;

    // 0x180a277dd: mov r14, r11
    r14 = v7417;

    // 0x180a277e0: xor r14, r10
    r14 = t299;

    // 0x180a277e3: imul r14, r10
    r14 = t300;

    // 0x180a277e7: mov rcx, r14
    rcx = v7674;

    // 0x180a277ea: shr rcx, 0x3c
    rcx = t301;

    // 0x180a277ee: mov rsi, r14
    rsi = v7674;

    // 0x180a277f1: shr rsi, 0x20
    rsi = t302;

    // 0x180a277f5: shr rsi, cl
    rsi = t303;

    // 0x180a277f8: xor rdx, r8
    rdx = t304;

    // 0x180a277fb: imul rdx, rdi
    rdx = t305;

    // 0x180a277ff: xor rsi, r14
    rsi = t306;

    // 0x180a27802: imul rsi, r10
    rsi = t307;

    // 0x180a27806: xor rdx, rsi
    rdx = t308;

    // 0x180a27813: xor rdi, rdx
    rdi = t309;

    // 0x180a27820: mov r8, r11
    r8 = v7417;

    // 0x180a27823: xor r8, rdx
    r8 = t310;

    // 0x180a27826: imul r8, rdx
    r8 = t311;

    // 0x180a2782a: mov rcx, r8
    rcx = v7752;

    // 0x180a2782d: shr rcx, 0x3c
    rcx = t312;

    // 0x180a27831: mov r10, r8
    r10 = v7752;

    // 0x180a27834: shr r10, 0x20
    r10 = t313;

    // 0x180a27838: shr r10, cl
    r10 = t314;

    // 0x180a2783b: xor r10, r8
    r10 = t315;

    // 0x180a2783e: imul r10, rdx
    r10 = t316;

    // 0x180a27842: xor r10, rsi
    r10 = t317;

    // 0x180a2784f: xor rcx, r10
    rcx = t318;

    // 0x180a27852: mov edx, r12d
    rdx = t319;

    // 0x180a27855: and dl, al
    rdx = t320;

    // 0x180a27861: sub r9, rbx
    r9 = t321;

    // 0x180a27864: movzx edx, dl
    rdx = t322;

    // 0x180a2786b: imul r9, rdx
    r9 = t323;

    // 0x180a2786f: or rcx, rdi
    rcx = t324;

    // 0x180a27872: sete dl
    rdx = t325;

    // 0x180a2787f: mov r8, r11
    r8 = v7417;

    // 0x180a27882: xor r8, rdi
    r8 = t326;

    // 0x180a27885: imul r8, rdi
    r8 = t327;

    // 0x180a27889: mov rcx, r8
    rcx = v7867;

    // 0x180a2788c: shr rcx, 0x3c
    rcx = t328;

    // 0x180a27890: mov r15, r8
    r15 = v7867;

    // 0x180a27893: shr r15, 0x20
    r15 = t329;

    // 0x180a27897: shr r15, cl
    r15 = t330;

    // 0x180a2789a: xor r15, r8
    r15 = t331;

    // 0x180a2789d: imul r15, rdi
    r15 = t332;

    // 0x180a278a1: and dl, al
    rdx = t333;

    // 0x180a278a3: xor r15, rsi
    r15 = t334;

    // 0x180a278b5: sete cl
    rcx = t335;

    // 0x180a278b8: mov rdi, rcx
    rdi = v7938;

    // 0x180a278c5: mov r8, r11
    r8 = v7417;

    // 0x180a278c8: mov r14, r11
    r14 = v7417;

    // 0x180a278cf: xor r8, rax
    r8 = t336;

    // 0x180a278d2: imul r8, rax
    r8 = t337;

    // 0x180a278d6: mov rcx, r8
    rcx = v7966;

    // 0x180a278d9: shr rcx, 0x3c
    rcx = t338;

    // 0x180a278dd: mov r11, r8
    r11 = v7966;

    // 0x180a278e0: shr r11, 0x20
    r11 = t339;

    // 0x180a278e4: shr r11, cl
    r11 = t340;

    // 0x180a278e7: movzx ecx, dl
    rcx = t341;

    // 0x180a278ea: and edi, ecx
    rdi = t342;

    // 0x180a278f0: xor r11, r8
    r11 = t343;

    // 0x180a278f3: imul r11, rax
    r11 = t344;

    // 0x180a278f7: xor r11, rsi
    r11 = t345;

    // 0x180a278fa: mov rax, r11
    rax = v8029;

    // 0x180a278fd: sub rax, rbx
    rax = t346;

    // 0x180a27900: mov r10, rbx
    r10 = v7621;

    // 0x180a27907: mov r8, r9
    r8 = v7843;

    // 0x180a2790e: sub rax, r9
    rax = t347;

    // 0x180a2791b: add rbx, rax
    rbx = t348;

    // 0x180a2791e: imul rbx, rdi
    rbx = t349;

    // 0x180a2792c: mov r9, r12
    r9 = v7601;

    // 0x180a27932: seta r15b
    r15 = t350;

    // 0x180a27944: mov rsi, r13
    rsi = v7073;

    // 0x180a27947: xor rsi, rax
    rsi = t351;

    // 0x180a2794a: imul rsi, rax
    rsi = t352;

    // 0x180a2794e: mov rcx, rsi
    rcx = v8123;

    // 0x180a27951: shr rcx, 0x3c
    rcx = t353;

    // 0x180a27955: mov rdi, rsi
    rdi = v8123;

    // 0x180a27958: shr rdi, 0x20
    rdi = t354;

    // 0x180a2795c: shr rdi, cl
    rdi = t355;

    // 0x180a27969: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6598;

    // 0x180a27971: xor rdi, rsi
    rdi = t356;

    // 0x180a27974: imul rdi, rax
    rdi = t357;

    // 0x180a27982: mov rsi, r13
    rsi = v7073;

    // 0x180a27985: mov rdx, r13
    rdx = v7073;

    // 0x180a27988: xor rsi, rax
    rsi = t358;

    // 0x180a2798b: imul rsi, rax
    rsi = t359;

    // 0x180a2798f: mov rcx, rsi
    rcx = v8191;

    // 0x180a27992: shr rcx, 0x3c
    rcx = t360;

    // 0x180a27996: mov r12, rsi
    r12 = v8191;

    // 0x180a27999: shr r12, 0x20
    r12 = t361;

    // 0x180a2799d: shr r12, cl
    r12 = t362;

    // 0x180a279a0: xor r12, rsi
    r12 = t363;

    // 0x180a279a3: imul r12, rax
    r12 = t364;

    // 0x180a279a7: xor r12, rdi
    r12 = t365;

    // 0x180a279b4: xor r13, r12
    r13 = t366;

    // 0x180a279c1: mov rsi, rdx
    rsi = v8182;

    // 0x180a279c4: xor rsi, rax
    rsi = t367;

    // 0x180a279c7: imul rsi, rax
    rsi = t368;

    // 0x180a279cb: mov rcx, rsi
    rcx = v8258;

    // 0x180a279ce: shr rcx, 0x3c
    rcx = t369;

    // 0x180a279d2: mov r12, rsi
    r12 = v8258;

    // 0x180a279d5: shr r12, 0x20
    r12 = t370;

    // 0x180a279d9: shr r12, cl
    r12 = t371;

    // 0x180a279dc: xor r12, rsi
    r12 = t372;

    // 0x180a279df: imul r12, rax
    r12 = t373;

    // 0x180a279e3: xor r12, rdi
    r12 = t374;

    // 0x180a279f0: xor rcx, r12
    rcx = t375;

    // 0x180a279f3: mov r12d, r9d
    r12 = t376;

    // 0x180a279f6: and r12b, r15b
    r12 = t377;

    // 0x180a279f9: lea rsi, [r8 + rbx]
    rsi = t378;

    // 0x180a279fd: add rsi, r10
    rsi = t379;

    // 0x180a27a0a: sub r8, rsi
    r8 = t380;

    // 0x180a27a0d: movzx r12d, r12b
    r12 = t381;

    // 0x180a27a11: imul r8, r12
    r8 = t382;

    // 0x180a27a15: or rcx, r13
    rcx = t383;

    // 0x180a27a18: sete r13b
    r13 = t384;

    // 0x180a27a26: mov r9, rdx
    r9 = v8182;

    // 0x180a27a2d: xor rdx, r10
    rdx = t385;

    // 0x180a27a30: imul rdx, r10
    rdx = t386;

    // 0x180a27a34: mov rcx, rdx
    rcx = v8383;

    // 0x180a27a37: shr rcx, 0x3c
    rcx = t387;

    // 0x180a27a3b: mov rax, rdx
    rax = v8383;

    // 0x180a27a3e: shr rax, 0x20
    rax = t388;

    // 0x180a27a42: shr rax, cl
    rax = t389;

    // 0x180a27a4f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6656;

    // 0x180a27a53: mov r14, qword ptr [rbp - 0x90]
    r14 = v6699;

    // 0x180a27a5e: xor rax, rdx
    rax = t390;

    // 0x180a27a61: imul rax, r10
    rax = t391;

    // 0x180a27a65: and r13b, byte ptr [rbp - 1]
    r13 = t392;

    // 0x180a27a69: xor rax, rdi
    rax = t393;

    // 0x180a27a7c: sete r14b
    r14 = t394;

    // 0x180a27a80: movzx eax, r13b
    rax = t395;

    // 0x180a27a84: and r14d, eax
    r14 = t396;

    // 0x180a27a91: xor r9, rax
    r9 = t397;

    // 0x180a27a94: imul r9, rax
    r9 = t398;

    // 0x180a27a98: mov rcx, r9
    rcx = v8494;

    // 0x180a27a9b: shr rcx, 0x3c
    rcx = t399;

    // 0x180a27a9f: mov r13, r9
    r13 = v8494;

    // 0x180a27aa2: shr r13, 0x20
    r13 = t400;

    // 0x180a27aa6: shr r13, cl
    r13 = t401;

    // 0x180a27aa9: xor r13, r9
    r13 = t402;

    // 0x180a27aac: imul r13, rax
    r13 = t403;

    // 0x180a27ab0: xor r13, rdi
    r13 = t404;

    // 0x180a27ab3: mov rax, r13
    rax = v8534;

    // 0x180a27ab6: sub rax, qword ptr [rbp - 0x40]
    rax = t405;

    // 0x180a27aba: sub rax, qword ptr [rbp - 0x48]
    rax = t406;

    // 0x180a27abe: sub rax, rbx
    rax = t407;

    // 0x180a27ac1: sub rax, r8
    rax = t408;

    // 0x180a27ace: add rdx, rax
    rdx = t409;

    // 0x180a27ad1: add rsi, qword ptr [rbp - 0x38]
    rsi = t410;

    // 0x180a27ad5: add rsi, r8
    rsi = t411;

    // 0x180a27ae2: add rax, rsi
    rax = t412;

    // 0x180a27ae5: imul rdx, r14
    rdx = t413;

    // 0x180a27ae9: add rax, rdx
    rax = t414;

    // 0x180a27aec: mov rsi, rax
    rsi = v8615;

    // 0x180a27afd: add rdx, r11
    rdx = t415;

    // 0x180a27b00: mov rax, qword ptr [rbp - 0x18]
    rax = v7830;

    // 0x180a27b04: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8000;

    // 0x180a27b08: or rax, rcx
    rax = t416;

    // 0x180a27b0f: imul rdx, rcx
    rdx = t417;

    // 0x180a27b13: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6349;

    // 0x180a27b1a: mov r15, r14
    r15 = v8478;

    // 0x180a27b1d: or r15, r12
    r15 = t418;

    // 0x180a27b27: sub rsi, rdx
    rsi = t419;

    // 0x180a27b2a: imul rsi, r12
    rsi = t420;

    // 0x180a27b2e: or r12, qword ptr [rbp - 0x30]
    r12 = t421;

    // 0x180a27b32: or r12, qword ptr [rbp - 0x28]
    r12 = t422;

    // 0x180a27b36: or r12, rax
    r12 = t423;

    // 0x180a27b39: or r12, r14
    r12 = t424;

    // 0x180a27b3c: mov rax, qword ptr [rbp - 0x70]
    rax = v7419;

    // 0x180a27b40: mov rdi, rax
    rdi = v8736;

    // 0x180a27b43: mov r8, qword ptr [rbp - 0x78]
    r8 = v7391;

    // 0x180a27b47: sub rdi, r8
    rdi = t425;

    // 0x180a27b4a: imul rdi, r12
    rdi = t426;

    // 0x180a27b4e: add rdi, r8
    rdi = t427;

    // 0x180a27b51: mov r11, qword ptr [rbp - 0x98]
    r11 = v6456;

    // 0x180a27b58: sub r8, r11
    r8 = t428;

    // 0x180a27b5b: imul r8, r12
    r8 = t429;

    // 0x180a27b5f: add r8, r11
    r8 = t430;

    // 0x180a27b70: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6458;

    // 0x180a27b74: xor r8, rbx
    r8 = t431;

    // 0x180a27b77: mov r10, qword ptr [rbp - 0x60]
    r10 = v7417;

    // 0x180a27b7b: sub r10, r8
    r10 = t432;

    // 0x180a27b88: add r9, r10
    r9 = t433;

    // 0x180a27b95: add r10, r8
    r10 = t434;

    // 0x180a27b98: imul r9, r12
    r9 = t435;

    // 0x180a27b9c: add r10, r9
    r10 = t436;

    // 0x180a27baa: mov rdi, r11
    rdi = v8762;

    // 0x180a27bad: sub rdi, rax
    rdi = t437;

    // 0x180a27bb0: imul rdi, r12
    rdi = t438;

    // 0x180a27bb4: add rdi, rax
    rdi = t439;

    // 0x180a27bbe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8182;

    // 0x180a27bc2: sub rdi, rax
    rdi = t440;

    // 0x180a27bc5: imul rdi, r12
    rdi = t441;

    // 0x180a27bc9: add rdi, rax
    rdi = t442;

    // 0x180a27bdd: xor rdi, rbx
    rdi = t443;

    // 0x180a27bea: xor r8, rbx
    r8 = t444;

    // 0x180a27bed: sub r8, rdi
    r8 = t445;

    // 0x180a27bfa: add r9, r8
    r9 = t446;

    // 0x180a27c07: add r8, rdi
    r8 = t447;

    // 0x180a27c0a: imul r9, r15
    r9 = t448;

    // 0x180a27c0e: add r8, r9
    r8 = t449;

    // 0x180a27c18: sub r13, rdx
    r13 = t450;

    // 0x180a27c1b: sub r13, rsi
    r13 = t451;

    // 0x180a27c28: add rdi, r13
    rdi = t452;

    // 0x180a27c2b: imul rdi, r14
    rdi = t453;

    // 0x180a27c2f: mov r8, qword ptr [rbp - 0x88]
    r8 = v7404;

    // 0x180a27c36: mov r9, qword ptr [rbp - 0x38]
    r9 = v7378;

    // 0x180a27c3a: add r9, r8
    r9 = t454;

    // 0x180a27c3d: add r9, rdx
    r9 = t455;

    // 0x180a27c40: add r9, rsi
    r9 = t456;

    // 0x180a27c4d: add rdx, r9
    rdx = t457;

    // 0x180a27c50: add rdx, rdi
    rdx = t458;

    // 0x180a27c5a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7489;

    // 0x180a27c5e: or rdi, qword ptr [rbp - 0x30]
    rdi = t459;

    // 0x180a27c6c: imul rdx, rdi
    rdx = t460;

    // 0x180a27c7a: imul rdi, rsi
    rdi = t461;

    // 0x180a27c88: add rsi, rdi
    rsi = t462;

    // 0x180a27c8b: imul rsi, qword ptr [rbp - 0x18]
    rsi = t463;

    // 0x180a27c90: sub rdi, rsi
    rdi = t464;

    // 0x180a27c93: mov r9, rdi
    r9 = v9127;

    // 0x180a27ca0: add rdi, r9
    rdi = t465;

    // 0x180a27ca3: imul rdi, r15
    rdi = t466;

    // 0x180a27ca7: add rdx, r8
    rdx = t467;

    // 0x180a27caa: add rdx, rsi
    rdx = t468;

    // 0x180a27cad: add rdx, rdi
    rdx = t469;

    // 0x180a27cba: add rax, rdx
    rax = t470;

    // 0x180a27cbd: add rax, qword ptr [rbp - 0x10]
    rax = t471;

    // 0x180a27cc1: mov r12, rcx
    r12 = v8672;

    // 0x180a27ccb: pop rbp
    rbp = v5527;

    // 0x1803f896e: mov rsp, r12
    rsp = v9193;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8776;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8840;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8754;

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
    r9 = v8884;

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
    rsi = v2058;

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
    rax = v8917;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f897e: ret
    rsp = 0x7fff001ff050;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t479;
    *(uint8_t*)0x7fff001fee7e = t480;
    *(uint8_t*)0x7fff001fee7d = t481;
    *(uint8_t*)0x7fff001fee7c = t482;
    *(uint8_t*)0x7fff001fee7b = t483;
    *(uint8_t*)0x7fff001fee7a = t484;
    *(uint8_t*)0x7fff001fee79 = t485;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t493;
    *(uint8_t*)0x7fff001feebe = t494;
    *(uint8_t*)0x7fff001feebd = t495;
    *(uint8_t*)0x7fff001feebc = t496;
    *(uint8_t*)0x7fff001feebb = t497;
    *(uint8_t*)0x7fff001feeba = t498;
    *(uint8_t*)0x7fff001feeb9 = t499;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t500;
    *(uint8_t*)0x7fff001feec6 = t501;
    *(uint8_t*)0x7fff001feec5 = t502;
    *(uint8_t*)0x7fff001feec4 = t503;
    *(uint8_t*)0x7fff001feec3 = t504;
    *(uint8_t*)0x7fff001feec2 = t505;
    *(uint8_t*)0x7fff001feec1 = t506;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t507;
    *(uint8_t*)0x7fff001feee6 = t508;
    *(uint8_t*)0x7fff001feee5 = t509;
    *(uint8_t*)0x7fff001feee4 = t510;
    *(uint8_t*)0x7fff001feee3 = t511;
    *(uint8_t*)0x7fff001feee2 = t512;
    *(uint8_t*)0x7fff001feee1 = t513;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t514;
    *(uint8_t*)0x7fff001feefe = t515;
    *(uint8_t*)0x7fff001feefd = t516;
    *(uint8_t*)0x7fff001feefc = t517;
    *(uint8_t*)0x7fff001feefb = t518;
    *(uint8_t*)0x7fff001feefa = t519;
    *(uint8_t*)0x7fff001feef9 = t520;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t521;
    *(uint8_t*)0x7fff001fef0e = t522;
    *(uint8_t*)0x7fff001fef0d = t523;
    *(uint8_t*)0x7fff001fef0c = t524;
    *(uint8_t*)0x7fff001fef0b = t525;
    *(uint8_t*)0x7fff001fef0a = t526;
    *(uint8_t*)0x7fff001fef09 = t527;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t528;
    *(uint8_t*)0x7fff001fef36 = t529;
    *(uint8_t*)0x7fff001fef35 = t530;
    *(uint8_t*)0x7fff001fef34 = t531;
    *(uint8_t*)0x7fff001fef33 = t532;
    *(uint8_t*)0x7fff001fef32 = t533;
    *(uint8_t*)0x7fff001fef31 = t534;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t535;
    *(uint8_t*)0x7fff001fef66 = t536;
    *(uint8_t*)0x7fff001fef65 = t537;
    *(uint8_t*)0x7fff001fef64 = t538;
    *(uint8_t*)0x7fff001fef63 = t539;
    *(uint8_t*)0x7fff001fef62 = t540;
    *(uint8_t*)0x7fff001fef61 = t541;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t542;
    *(uint8_t*)0x7fff001fef7e = t543;
    *(uint8_t*)0x7fff001fef7d = t544;
    *(uint8_t*)0x7fff001fef7c = t545;
    *(uint8_t*)0x7fff001fef7b = t546;
    *(uint8_t*)0x7fff001fef7a = t547;
    *(uint8_t*)0x7fff001fef79 = t548;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t549;
    *(uint8_t*)0x7fff001fefbe = t550;
    *(uint8_t*)0x7fff001fefbd = t551;
    *(uint8_t*)0x7fff001fefbc = t552;
    *(uint8_t*)0x7fff001fefbb = t553;
    *(uint8_t*)0x7fff001fefba = t554;
    *(uint8_t*)0x7fff001fefb9 = t555;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f3fef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181458c9c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181458cad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a273a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t549;
    *(uint8_t*)0x7fff001fee36 = t550;
    *(uint8_t*)0x7fff001fee35 = t551;
    *(uint8_t*)0x7fff001fee34 = t552;
    *(uint8_t*)0x7fff001fee33 = t553;
    *(uint8_t*)0x7fff001fee32 = t554;
    *(uint8_t*)0x7fff001fee31 = t555;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a273e2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6e6458ffb35488fc;

    // 0x180a27454: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xe0;
    *(uint8_t*)0x7fff001fedb6 = 0x82;
    *(uint8_t*)0x7fff001fedb5 = 0xb6;
    *(uint8_t*)0x7fff001fedb4 = 0x4a;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x1e;
    *(uint8_t*)0x7fff001fedb1 = 0xa5;
    *(uint64_t*)0x7fff001fedb0 = v2936;

    // 0x180a2747f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2994;

    // 0x180a27493: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x180a274a4: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x8c;
    *(uint8_t*)0x7fff001feda6 = 0x59;
    *(uint8_t*)0x7fff001feda5 = 0xd6;
    *(uint8_t*)0x7fff001feda4 = 0xd3;
    *(uint8_t*)0x7fff001feda3 = 0xbf;
    *(uint8_t*)0x7fff001feda2 = 0x9e;
    *(uint8_t*)0x7fff001feda1 = 0x3b;
    *(uint64_t*)0x7fff001feda0 = v3037;

    // 0x180a2755c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t556;
    *(uint8_t*)0x7fff001fed9e = t557;
    *(uint8_t*)0x7fff001fed9d = t558;
    *(uint8_t*)0x7fff001fed9c = t559;
    *(uint8_t*)0x7fff001fed9b = t560;
    *(uint8_t*)0x7fff001fed9a = t561;
    *(uint8_t*)0x7fff001fed99 = t562;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x180a275d6: cmp r11, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x180a275e4: and edx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x180a27694: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3614;

    // 0x180a276dc: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x180a276e4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3714;

    // 0x180a276ed: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v3727;

    // 0x180a276f6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3740;

    // 0x180a2770a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v3755;

    // 0x180a27718: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fed90 = v2887;

    // 0x180a27733: cmp r15, rax
    *(bytes<0>*)<sym> = 0x46c65db62b17a8f5;

    // 0x180a27747: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3822;

    // 0x180a277a2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6795e1bd95e71fe8;

    // 0x180a27867: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4160;

    // 0x180a278b2: cmp r15, rax
    *(bytes<0>*)<sym> = t579;

    // 0x180a278cb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v3753;

    // 0x180a278e7: movzx ecx, dl
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x180a278ea: and edi, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x180a278ec: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v4330;

    // 0x180a27903: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t597;
    *(uint8_t*)0x7fff001fedf6 = t598;
    *(uint8_t*)0x7fff001fedf5 = t599;
    *(uint8_t*)0x7fff001fedf4 = t600;
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint64_t*)0x7fff001fedf0 = v3954;

    // 0x180a2790a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t604;
    *(uint8_t*)0x7fff001fedee = t605;
    *(uint8_t*)0x7fff001feded = t606;
    *(uint8_t*)0x7fff001fedec = t607;
    *(uint8_t*)0x7fff001fedeb = t608;
    *(uint8_t*)0x7fff001fedea = t609;
    *(uint8_t*)0x7fff001fede9 = t610;
    *(uint64_t*)0x7fff001fede8 = v4173;

    // 0x180a2792f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x103ca0889713265e;

    // 0x180a2796d: mov qword ptr [rcx + rdx], r14
    *(uint8_t*)0x7fff001fed97 = t611;
    *(uint8_t*)0x7fff001fed96 = t612;
    *(uint8_t*)0x7fff001fed95 = t613;
    *(uint8_t*)0x7fff001fed94 = t614;
    *(uint8_t*)0x7fff001fed93 = t615;
    *(uint8_t*)0x7fff001fed92 = t616;
    *(uint8_t*)0x7fff001fed91 = t617;
    *(uint64_t*)0x7fff001fed90 = v4276;

    // 0x180a27a29: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4512;

    // 0x180a27a5a: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fed97 = 0x8c;
    *(uint8_t*)0x7fff001fed96 = 0x59;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0xd3;
    *(uint8_t*)0x7fff001fed93 = 0xbf;
    *(uint8_t*)0x7fff001fed92 = 0x9e;
    *(uint8_t*)0x7fff001fed91 = 0x3b;
    *(uint64_t*)0x7fff001fed90 = v4743;

    // 0x180a27a79: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb08b090d1d6671e1;

    // 0x180a27aef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t618;
    *(uint8_t*)0x7fff001fee26 = t619;
    *(uint8_t*)0x7fff001fee25 = t620;
    *(uint8_t*)0x7fff001fee24 = t621;
    *(uint8_t*)0x7fff001fee23 = t622;
    *(uint8_t*)0x7fff001fee22 = t623;
    *(uint8_t*)0x7fff001fee21 = t624;
    *(uint64_t*)0x7fff001fee20 = v4939;

    // 0x180a27b0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t625;
    *(uint8_t*)0x7fff001fee1e = t626;
    *(uint8_t*)0x7fff001fee1d = t627;
    *(uint8_t*)0x7fff001fee1c = t628;
    *(uint8_t*)0x7fff001fee1b = t629;
    *(uint8_t*)0x7fff001fee1a = t630;
    *(uint8_t*)0x7fff001fee19 = t631;
    *(uint64_t*)0x7fff001fee18 = v4974;

    // 0x180a27b17: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v4947;

    // 0x180a27b62: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t639;
    *(uint8_t*)0x7fff001fee7e = t640;
    *(uint8_t*)0x7fff001fee7d = t641;
    *(uint8_t*)0x7fff001fee7c = t642;
    *(uint8_t*)0x7fff001fee7b = t643;
    *(uint8_t*)0x7fff001fee7a = t644;
    *(uint8_t*)0x7fff001fee79 = t645;
    *(uint64_t*)0x7fff001fee78 = v5100;

    // 0x180a27b9f: mov qword ptr [rcx + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t646;
    *(uint8_t*)0x7fff001feebe = t647;
    *(uint8_t*)0x7fff001feebd = t648;
    *(uint8_t*)0x7fff001feebc = t649;
    *(uint8_t*)0x7fff001feebb = t650;
    *(uint8_t*)0x7fff001feeba = t651;
    *(uint8_t*)0x7fff001feeb9 = t652;
    *(uint64_t*)0x7fff001feeb8 = v5164;

    // 0x180a27ba3: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t653;
    *(uint8_t*)0x7fff001feec6 = t654;
    *(uint8_t*)0x7fff001feec5 = t655;
    *(uint8_t*)0x7fff001feec4 = t656;
    *(uint8_t*)0x7fff001feec3 = t657;
    *(uint8_t*)0x7fff001feec2 = t658;
    *(uint8_t*)0x7fff001feec1 = t659;
    *(uint64_t*)0x7fff001feec0 = v5078;

    // 0x180a27bb7: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t660;
    *(uint8_t*)0x7fff001fef0e = t661;
    *(uint8_t*)0x7fff001fef0d = t662;
    *(uint8_t*)0x7fff001fef0c = t663;
    *(uint8_t*)0x7fff001fef0b = t664;
    *(uint8_t*)0x7fff001fef0a = t665;
    *(uint8_t*)0x7fff001fef09 = t666;
    *(uint64_t*)0x7fff001fef08 = v5208;

    // 0x180a27bcc: mov qword ptr [rcx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v5241;

    // 0x180a27c11: mov qword ptr [rcx + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v5310;

    // 0x180a27c53: mov qword ptr [rcx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v5397;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5531;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2633;
    *(uint8_t*)0x7fff001ff006 = v2634;
    *(uint8_t*)0x7fff001ff005 = v2635;
    *(uint8_t*)0x7fff001ff004 = v2636;
    *(uint8_t*)0x7fff001ff003 = v2637;
    *(uint8_t*)0x7fff001ff002 = v2638;
    *(uint8_t*)0x7fff001ff001 = v2639;
    *(uint8_t*)0x7fff001ff000 = v2640;
    *(uint8_t*)0x7fff001fefff = v5250;
    *(uint8_t*)0x7fff001feffe = v5251;
    *(uint8_t*)0x7fff001feffd = v5252;
    *(uint8_t*)0x7fff001feffc = v5253;
    *(uint8_t*)0x7fff001feffb = v5254;
    *(uint8_t*)0x7fff001feffa = v5255;
    *(uint8_t*)0x7fff001feff9 = v5256;
    *(uint128_t*)0x7fff001feff8 = v5617;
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
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2554;
    *(uint8_t*)0x7fff001fefc6 = v2555;
    *(uint8_t*)0x7fff001fefc5 = v2556;
    *(uint8_t*)0x7fff001fefc4 = v2557;
    *(uint8_t*)0x7fff001fefc3 = v2558;
    *(uint8_t*)0x7fff001fefc2 = v2559;
    *(uint8_t*)0x7fff001fefc1 = v2560;
    *(uint8_t*)0x7fff001fefbf = v2535;
    *(uint8_t*)0x7fff001fefbe = v2536;
    *(uint8_t*)0x7fff001fefbd = v2537;
    *(uint8_t*)0x7fff001fefbc = v2538;
    *(uint8_t*)0x7fff001fefbb = v2539;
    *(uint8_t*)0x7fff001fefba = v2540;
    *(uint8_t*)0x7fff001fefb9 = v2541;
    *(uint128_t*)0x7fff001fefb8 = v5738;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2543;
    *(uint8_t*)0x7fff001fefb6 = v2544;
    *(uint8_t*)0x7fff001fefb5 = v2545;
    *(uint8_t*)0x7fff001fefb4 = v2546;
    *(uint8_t*)0x7fff001fefb3 = v2547;
    *(uint8_t*)0x7fff001fefb2 = v2548;
    *(uint8_t*)0x7fff001fefb1 = v2549;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v5769;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2475;
    *(uint8_t*)0x7fff001fef86 = v2476;
    *(uint8_t*)0x7fff001fef85 = v2477;
    *(uint8_t*)0x7fff001fef84 = v2478;
    *(uint8_t*)0x7fff001fef83 = v2479;
    *(uint8_t*)0x7fff001fef82 = v2480;
    *(uint8_t*)0x7fff001fef81 = v2481;
    *(uint8_t*)0x7fff001fef7f = v2464;
    *(uint8_t*)0x7fff001fef7e = v2465;
    *(uint8_t*)0x7fff001fef7d = v2466;
    *(uint8_t*)0x7fff001fef7c = v2467;
    *(uint8_t*)0x7fff001fef7b = v2468;
    *(uint8_t*)0x7fff001fef7a = v2469;
    *(uint8_t*)0x7fff001fef79 = v2470;
    *(uint128_t*)0x7fff001fef78 = v5860;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v5217;
    *(uint8_t*)0x7fff001fef56 = v5218;
    *(uint8_t*)0x7fff001fef55 = v5219;
    *(uint8_t*)0x7fff001fef54 = v5220;
    *(uint8_t*)0x7fff001fef53 = v5221;
    *(uint8_t*)0x7fff001fef52 = v5222;
    *(uint8_t*)0x7fff001fef51 = v5223;
    *(uint8_t*)0x7fff001fef4f = v2401;
    *(uint8_t*)0x7fff001fef4e = v2402;
    *(uint8_t*)0x7fff001fef4d = v2403;
    *(uint8_t*)0x7fff001fef4c = v2404;
    *(uint8_t*)0x7fff001fef4b = v2405;
    *(uint8_t*)0x7fff001fef4a = v2406;
    *(uint8_t*)0x7fff001fef49 = v2407;
    *(uint128_t*)0x7fff001fef48 = v5951;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2376;
    *(uint8_t*)0x7fff001fef46 = v2377;
    *(uint8_t*)0x7fff001fef45 = v2378;
    *(uint8_t*)0x7fff001fef44 = v2379;
    *(uint8_t*)0x7fff001fef43 = v2380;
    *(uint8_t*)0x7fff001fef42 = v2381;
    *(uint8_t*)0x7fff001fef41 = v2382;
    *(uint8_t*)0x7fff001fef3f = v2357;
    *(uint8_t*)0x7fff001fef3e = v2358;
    *(uint8_t*)0x7fff001fef3d = v2359;
    *(uint8_t*)0x7fff001fef3c = v2360;
    *(uint8_t*)0x7fff001fef3b = v2361;
    *(uint8_t*)0x7fff001fef3a = v2362;
    *(uint8_t*)0x7fff001fef39 = v2363;
    *(uint128_t*)0x7fff001fef38 = v5982;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2365;
    *(uint8_t*)0x7fff001fef36 = v2366;
    *(uint8_t*)0x7fff001fef35 = v2367;
    *(uint8_t*)0x7fff001fef34 = v2368;
    *(uint8_t*)0x7fff001fef33 = v2369;
    *(uint8_t*)0x7fff001fef32 = v2370;
    *(uint8_t*)0x7fff001fef31 = v2371;
    *(uint8_t*)0x7fff001fef2f = v2346;
    *(uint8_t*)0x7fff001fef2e = v2347;
    *(uint8_t*)0x7fff001fef2d = v2348;
    *(uint8_t*)0x7fff001fef2c = v2349;
    *(uint8_t*)0x7fff001fef2b = v2350;
    *(uint8_t*)0x7fff001fef2a = v2351;
    *(uint8_t*)0x7fff001fef29 = v2352;
    *(uint128_t*)0x7fff001fef28 = v6013;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2316;
    *(uint8_t*)0x7fff001fef16 = v2317;
    *(uint8_t*)0x7fff001fef15 = v2318;
    *(uint8_t*)0x7fff001fef14 = v2319;
    *(uint8_t*)0x7fff001fef13 = v2320;
    *(uint8_t*)0x7fff001fef12 = v2321;
    *(uint8_t*)0x7fff001fef11 = v2322;
    *(uint8_t*)0x7fff001fef0f = v5184;
    *(uint8_t*)0x7fff001fef0e = v5185;
    *(uint8_t*)0x7fff001fef0d = v5186;
    *(uint8_t*)0x7fff001fef0c = v5187;
    *(uint8_t*)0x7fff001fef0b = v5188;
    *(uint8_t*)0x7fff001fef0a = v5189;
    *(uint8_t*)0x7fff001fef09 = v5190;
    *(uint128_t*)0x7fff001fef08 = v6074;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5173;
    *(uint8_t*)0x7fff001fef06 = v5174;
    *(uint8_t*)0x7fff001fef05 = v5175;
    *(uint8_t*)0x7fff001fef04 = v5176;
    *(uint8_t*)0x7fff001fef03 = v5177;
    *(uint8_t*)0x7fff001fef02 = v5178;
    *(uint8_t*)0x7fff001fef01 = v5179;
    *(uint8_t*)0x7fff001feeff = v2275;
    *(uint8_t*)0x7fff001feefe = v2276;
    *(uint8_t*)0x7fff001feefd = v2277;
    *(uint8_t*)0x7fff001feefc = v2278;
    *(uint8_t*)0x7fff001feefb = v2279;
    *(uint8_t*)0x7fff001feefa = v2280;
    *(uint8_t*)0x7fff001feef9 = v2281;
    *(uint128_t*)0x7fff001feef8 = v6105;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint128_t*)0x7fff001feed8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v5109;
    *(uint8_t*)0x7fff001feec6 = v5110;
    *(uint8_t*)0x7fff001feec5 = v5111;
    *(uint8_t*)0x7fff001feec4 = v5112;
    *(uint8_t*)0x7fff001feec3 = v5113;
    *(uint8_t*)0x7fff001feec2 = v5114;
    *(uint8_t*)0x7fff001feec1 = v5115;
    *(uint8_t*)0x7fff001feebf = v2146;
    *(uint8_t*)0x7fff001feebe = v2147;
    *(uint8_t*)0x7fff001feebd = v2148;
    *(uint8_t*)0x7fff001feebc = v2149;
    *(uint8_t*)0x7fff001feebb = v2150;
    *(uint8_t*)0x7fff001feeba = v2151;
    *(uint8_t*)0x7fff001feeb9 = v2152;
    *(uint128_t*)0x7fff001feeb8 = v6226;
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
    *(uint128_t*)0x7fff001fee98 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v4999;
    *(uint8_t*)0x7fff001fee8e = v5000;
    *(uint8_t*)0x7fff001fee8d = v5001;
    *(uint8_t*)0x7fff001fee8c = v5002;
    *(uint8_t*)0x7fff001fee8b = v5003;
    *(uint8_t*)0x7fff001fee8a = v5004;
    *(uint8_t*)0x7fff001fee89 = v5005;
    *(uint128_t*)0x7fff001fee88 = v6317;

    // 0x181142a7f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t692;
    *(uint8_t*)0x7fff001fee8e = t693;
    *(uint8_t*)0x7fff001fee8d = t694;
    *(uint8_t*)0x7fff001fee8c = t695;
    *(uint8_t*)0x7fff001fee8b = t696;
    *(uint8_t*)0x7fff001fee8a = t697;
    *(uint8_t*)0x7fff001fee89 = t698;
    *(uint64_t*)0x7fff001fee88 = v6372;

    // 0x181142a90: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t699;
    *(uint8_t*)0x7fff001ff026 = t700;
    *(uint8_t*)0x7fff001ff025 = t701;
    *(uint8_t*)0x7fff001ff024 = t702;
    *(uint8_t*)0x7fff001ff023 = t703;
    *(uint8_t*)0x7fff001ff022 = t704;
    *(uint8_t*)0x7fff001ff021 = t705;
    *(uint64_t*)0x7fff001ff020 = v6393;

    // 0x180a273a5: push rbp
    *(uint8_t*)0x7fff001fee77 = t706;
    *(uint8_t*)0x7fff001fee76 = t707;
    *(uint8_t*)0x7fff001fee75 = t708;
    *(uint8_t*)0x7fff001fee74 = t709;
    *(uint8_t*)0x7fff001fee73 = t710;
    *(uint8_t*)0x7fff001fee72 = t711;
    *(uint8_t*)0x7fff001fee71 = t712;
    *(uint64_t*)0x7fff001fee70 = v5527;

    // 0x180a273e2: cmp r9, rax
    *(bytes<0>*)<sym> = t713;

    // 0x180a27454: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedf7 = t714;
    *(uint8_t*)0x7fff001fedf6 = t715;
    *(uint8_t*)0x7fff001fedf5 = t716;
    *(uint8_t*)0x7fff001fedf4 = t717;
    *(uint8_t*)0x7fff001fedf3 = t718;
    *(uint8_t*)0x7fff001fedf2 = t719;
    *(uint8_t*)0x7fff001fedf1 = t720;
    *(uint64_t*)0x7fff001fedf0 = v6598;

    // 0x180a2747f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee67 = t721;
    *(uint8_t*)0x7fff001fee66 = t722;
    *(uint8_t*)0x7fff001fee65 = t723;
    *(uint8_t*)0x7fff001fee64 = t724;
    *(uint8_t*)0x7fff001fee63 = t725;
    *(uint8_t*)0x7fff001fee62 = t726;
    *(uint8_t*)0x7fff001fee61 = t727;
    *(uint64_t*)0x7fff001fee60 = v6656;

    // 0x180a27493: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee57 = t728;
    *(uint8_t*)0x7fff001fee56 = t729;
    *(uint8_t*)0x7fff001fee55 = t730;
    *(uint8_t*)0x7fff001fee54 = t731;
    *(uint8_t*)0x7fff001fee53 = t732;
    *(uint8_t*)0x7fff001fee52 = t733;
    *(uint8_t*)0x7fff001fee51 = t734;
    *(uint64_t*)0x7fff001fee50 = v6458;

    // 0x180a274a4: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fede7 = t735;
    *(uint8_t*)0x7fff001fede6 = t736;
    *(uint8_t*)0x7fff001fede5 = t737;
    *(uint8_t*)0x7fff001fede4 = t738;
    *(uint8_t*)0x7fff001fede3 = t739;
    *(uint8_t*)0x7fff001fede2 = t740;
    *(uint8_t*)0x7fff001fede1 = t741;
    *(uint64_t*)0x7fff001fede0 = v6699;

    // 0x180a2755c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001feddf = t742;
    *(uint8_t*)0x7fff001fedde = t743;
    *(uint8_t*)0x7fff001feddd = t744;
    *(uint8_t*)0x7fff001feddc = t745;
    *(uint8_t*)0x7fff001feddb = t746;
    *(uint8_t*)0x7fff001fedda = t747;
    *(uint8_t*)0x7fff001fedd9 = t748;
    *(uint64_t*)0x7fff001fedd8 = v6456;

    // 0x180a275d6: cmp r11, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x180a275e4: and edx, edi
    *(bytes<0>*)<sym> = t750;

    // 0x180a2768e: mov r9d, r15d
    *(bytes<0>*)<sym> = t751;

    // 0x180a27691: and r9d, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x180a27694: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee47 = t753;
    *(uint8_t*)0x7fff001fee46 = t754;
    *(uint8_t*)0x7fff001fee45 = t755;
    *(uint8_t*)0x7fff001fee44 = t756;
    *(uint8_t*)0x7fff001fee43 = t757;
    *(uint8_t*)0x7fff001fee42 = t758;
    *(uint8_t*)0x7fff001fee41 = t759;
    *(uint64_t*)0x7fff001fee40 = v7278;

    // 0x180a276dc: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v6349;

    // 0x180a276e4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee3f = t760;
    *(uint8_t*)0x7fff001fee3e = t761;
    *(uint8_t*)0x7fff001fee3d = t762;
    *(uint8_t*)0x7fff001fee3c = t763;
    *(uint8_t*)0x7fff001fee3b = t764;
    *(uint8_t*)0x7fff001fee3a = t765;
    *(uint8_t*)0x7fff001fee39 = t766;
    *(uint64_t*)0x7fff001fee38 = v7378;

    // 0x180a276ed: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedff = t767;
    *(uint8_t*)0x7fff001fedfe = t768;
    *(uint8_t*)0x7fff001fedfd = t769;
    *(uint8_t*)0x7fff001fedfc = t770;
    *(uint8_t*)0x7fff001fedfb = t771;
    *(uint8_t*)0x7fff001fedfa = t772;
    *(uint8_t*)0x7fff001fedf9 = t773;
    *(uint64_t*)0x7fff001fedf8 = v7391;

    // 0x180a276f6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v7404;

    // 0x180a2770a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee07 = t774;
    *(uint8_t*)0x7fff001fee06 = t775;
    *(uint8_t*)0x7fff001fee05 = t776;
    *(uint8_t*)0x7fff001fee04 = t777;
    *(uint8_t*)0x7fff001fee03 = t778;
    *(uint8_t*)0x7fff001fee02 = t779;
    *(uint8_t*)0x7fff001fee01 = t780;
    *(uint64_t*)0x7fff001fee00 = v7419;

    // 0x180a27718: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fedd7 = t781;
    *(uint8_t*)0x7fff001fedd6 = t782;
    *(uint8_t*)0x7fff001fedd5 = t783;
    *(uint8_t*)0x7fff001fedd4 = t784;
    *(uint8_t*)0x7fff001fedd3 = t785;
    *(uint8_t*)0x7fff001fedd2 = t786;
    *(uint8_t*)0x7fff001fedd1 = t787;
    *(uint64_t*)0x7fff001fedd0 = v6549;

    // 0x180a27733: cmp r15, rax
    *(bytes<0>*)<sym> = t788;

    // 0x180a2773e: movzx eax, r8b
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x180a27742: and ecx, eax
    *(bytes<0>*)<sym> = t791;

    // 0x180a27747: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee4f = t792;
    *(uint8_t*)0x7fff001fee4e = t793;
    *(uint8_t*)0x7fff001fee4d = t794;
    *(uint8_t*)0x7fff001fee4c = t795;
    *(uint8_t*)0x7fff001fee4b = t796;
    *(uint8_t*)0x7fff001fee4a = t797;
    *(uint8_t*)0x7fff001fee49 = t798;
    *(uint64_t*)0x7fff001fee48 = v7489;

    // 0x180a277a2: cmp r12, rax
    *(bytes<0>*)<sym> = t799;

    // 0x180a27852: mov edx, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x180a27864: movzx edx, dl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x180a27867: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = t803;
    *(uint8_t*)0x7fff001fee5e = t804;
    *(uint8_t*)0x7fff001fee5d = t805;
    *(uint8_t*)0x7fff001fee5c = t806;
    *(uint8_t*)0x7fff001fee5b = t807;
    *(uint8_t*)0x7fff001fee5a = t808;
    *(uint8_t*)0x7fff001fee59 = t809;
    *(uint64_t*)0x7fff001fee58 = v7830;

    // 0x180a278b2: cmp r15, rax
    *(bytes<0>*)<sym> = t810;

    // 0x180a278cb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee17 = t811;
    *(uint8_t*)0x7fff001fee16 = t812;
    *(uint8_t*)0x7fff001fee15 = t813;
    *(uint8_t*)0x7fff001fee14 = t814;
    *(uint8_t*)0x7fff001fee13 = t815;
    *(uint8_t*)0x7fff001fee12 = t816;
    *(uint8_t*)0x7fff001fee11 = t817;
    *(uint64_t*)0x7fff001fee10 = v7417;

    // 0x180a278e7: movzx ecx, dl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x180a278ea: and edi, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x180a278ec: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee0f = t821;
    *(uint8_t*)0x7fff001fee0e = t822;
    *(uint8_t*)0x7fff001fee0d = t823;
    *(uint8_t*)0x7fff001fee0c = t824;
    *(uint8_t*)0x7fff001fee0b = t825;
    *(uint8_t*)0x7fff001fee0a = t826;
    *(uint8_t*)0x7fff001fee09 = t827;
    *(uint64_t*)0x7fff001fee08 = v8000;

    // 0x180a27903: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fee37 = t828;
    *(uint8_t*)0x7fff001fee36 = t829;
    *(uint8_t*)0x7fff001fee35 = t830;
    *(uint8_t*)0x7fff001fee34 = t831;
    *(uint8_t*)0x7fff001fee33 = t832;
    *(uint8_t*)0x7fff001fee32 = t833;
    *(uint8_t*)0x7fff001fee31 = t834;
    *(uint64_t*)0x7fff001fee30 = v7621;

    // 0x180a2790a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee2f = t835;
    *(uint8_t*)0x7fff001fee2e = t836;
    *(uint8_t*)0x7fff001fee2d = t837;
    *(uint8_t*)0x7fff001fee2c = t838;
    *(uint8_t*)0x7fff001fee2b = t839;
    *(uint8_t*)0x7fff001fee2a = t840;
    *(uint8_t*)0x7fff001fee29 = t841;
    *(uint64_t*)0x7fff001fee28 = v7843;

    // 0x180a2792f: cmp r12, rax
    *(bytes<0>*)<sym> = t842;

    // 0x180a27936: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee6f = t843;
    *(uint8_t*)0x7fff001fee6f = t843;

    // 0x180a2796d: mov qword ptr [rcx + rdx], r14
    *(uint8_t*)0x7fff001fedd7 = t844;
    *(uint8_t*)0x7fff001fedd6 = t845;
    *(uint8_t*)0x7fff001fedd5 = t846;
    *(uint8_t*)0x7fff001fedd4 = t847;
    *(uint8_t*)0x7fff001fedd3 = t848;
    *(uint8_t*)0x7fff001fedd2 = t849;
    *(uint8_t*)0x7fff001fedd1 = t850;
    *(uint64_t*)0x7fff001fedd0 = v7946;

    // 0x180a279f3: mov r12d, r9d
    *(bytes<0>*)<sym> = t851;

    // 0x180a27a0d: movzx r12d, r12b
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x180a27a29: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee27 = t854;
    *(uint8_t*)0x7fff001fee26 = t855;
    *(uint8_t*)0x7fff001fee25 = t856;
    *(uint8_t*)0x7fff001fee24 = t857;
    *(uint8_t*)0x7fff001fee23 = t858;
    *(uint8_t*)0x7fff001fee22 = t859;
    *(uint8_t*)0x7fff001fee21 = t860;
    *(uint64_t*)0x7fff001fee20 = v8182;

    // 0x180a27a5a: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fedd7 = t861;
    *(uint8_t*)0x7fff001fedd6 = t862;
    *(uint8_t*)0x7fff001fedd5 = t863;
    *(uint8_t*)0x7fff001fedd4 = t864;
    *(uint8_t*)0x7fff001fedd3 = t865;
    *(uint8_t*)0x7fff001fedd2 = t866;
    *(uint8_t*)0x7fff001fedd1 = t867;
    *(uint64_t*)0x7fff001fedd0 = v8416;

    // 0x180a27a79: cmp rax, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x180a27a80: movzx eax, r13b
    *(bytes<0>*)<sym> = t869;
    *(bytes<0>*)<sym> = t870;

    // 0x180a27a84: and r14d, eax
    *(bytes<0>*)<sym> = t871;

    // 0x180a27aef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee67 = t872;
    *(uint8_t*)0x7fff001fee66 = t873;
    *(uint8_t*)0x7fff001fee65 = t874;
    *(uint8_t*)0x7fff001fee64 = t875;
    *(uint8_t*)0x7fff001fee63 = t876;
    *(uint8_t*)0x7fff001fee62 = t877;
    *(uint8_t*)0x7fff001fee61 = t878;
    *(uint64_t*)0x7fff001fee60 = v8615;

    // 0x180a27b0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t879;
    *(uint8_t*)0x7fff001fee5e = t880;
    *(uint8_t*)0x7fff001fee5d = t881;
    *(uint8_t*)0x7fff001fee5c = t882;
    *(uint8_t*)0x7fff001fee5b = t883;
    *(uint8_t*)0x7fff001fee5a = t884;
    *(uint8_t*)0x7fff001fee59 = t885;
    *(uint64_t*)0x7fff001fee58 = v8650;

    // 0x180a27b17: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee8f = t886;
    *(uint8_t*)0x7fff001fee8e = t887;
    *(uint8_t*)0x7fff001fee8d = t888;
    *(uint8_t*)0x7fff001fee8c = t889;
    *(uint8_t*)0x7fff001fee8b = t890;
    *(uint8_t*)0x7fff001fee8a = t891;
    *(uint8_t*)0x7fff001fee89 = t892;
    *(uint64_t*)0x7fff001fee88 = v8623;

    // 0x180a27b62: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001feec7 = t893;
    *(uint8_t*)0x7fff001feec6 = t894;
    *(uint8_t*)0x7fff001feec5 = t895;
    *(uint8_t*)0x7fff001feec4 = t896;
    *(uint8_t*)0x7fff001feec3 = t897;
    *(uint8_t*)0x7fff001feec2 = t898;
    *(uint8_t*)0x7fff001feec1 = t899;
    *(uint64_t*)0x7fff001feec0 = v8776;

    // 0x180a27b9f: mov qword ptr [rcx + 0x78], r10
    *(uint8_t*)0x7fff001fef07 = t900;
    *(uint8_t*)0x7fff001fef06 = t901;
    *(uint8_t*)0x7fff001fef05 = t902;
    *(uint8_t*)0x7fff001fef04 = t903;
    *(uint8_t*)0x7fff001fef03 = t904;
    *(uint8_t*)0x7fff001fef02 = t905;
    *(uint8_t*)0x7fff001fef01 = t906;
    *(uint64_t*)0x7fff001fef00 = v8840;

    // 0x180a27ba3: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001fef0f = t907;
    *(uint8_t*)0x7fff001fef0e = t908;
    *(uint8_t*)0x7fff001fef0d = t909;
    *(uint8_t*)0x7fff001fef0c = t910;
    *(uint8_t*)0x7fff001fef0b = t911;
    *(uint8_t*)0x7fff001fef0a = t912;
    *(uint8_t*)0x7fff001fef09 = t913;
    *(uint64_t*)0x7fff001fef08 = v8754;

    // 0x180a27bb7: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef57 = t914;
    *(uint8_t*)0x7fff001fef56 = t915;
    *(uint8_t*)0x7fff001fef55 = t916;
    *(uint8_t*)0x7fff001fef54 = t917;
    *(uint8_t*)0x7fff001fef53 = t918;
    *(uint8_t*)0x7fff001fef52 = t919;
    *(uint8_t*)0x7fff001fef51 = t920;
    *(uint64_t*)0x7fff001fef50 = v8884;

    // 0x180a27bcc: mov qword ptr [rcx + 0x170], rdi
    *(uint8_t*)0x7fff001fefff = t921;
    *(uint8_t*)0x7fff001feffe = t922;
    *(uint8_t*)0x7fff001feffd = t923;
    *(uint8_t*)0x7fff001feffc = t924;
    *(uint8_t*)0x7fff001feffb = t925;
    *(uint8_t*)0x7fff001feffa = t926;
    *(uint8_t*)0x7fff001feff9 = t927;
    *(uint64_t*)0x7fff001feff8 = v8917;

    // 0x180a27c11: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001ff027 = t928;
    *(uint8_t*)0x7fff001ff026 = t929;
    *(uint8_t*)0x7fff001ff025 = t930;
    *(uint8_t*)0x7fff001ff024 = t931;
    *(uint8_t*)0x7fff001ff023 = t932;
    *(uint8_t*)0x7fff001ff022 = t933;
    *(uint8_t*)0x7fff001ff021 = t934;
    *(uint64_t*)0x7fff001ff020 = v8986;

    // 0x180a27c53: mov qword ptr [rcx + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff02f = t935;
    *(uint8_t*)0x7fff001ff02e = t936;
    *(uint8_t*)0x7fff001ff02d = t937;
    *(uint8_t*)0x7fff001ff02c = t938;
    *(uint8_t*)0x7fff001ff02b = t939;
    *(uint8_t*)0x7fff001ff02a = t940;
    *(uint8_t*)0x7fff001ff029 = t941;
    *(uint64_t*)0x7fff001ff028 = v9073;

    // 0x1803f8971: call 0x180390039
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x3f;
    *(uint8_t*)0x7fff001fee81 = 0x89;
    *(uint64_t*)0x7fff001fee80 = 0x1803f8976;
```
