# Devirtualized pseudocode — chain driver_1403be925

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be925` |
| seed | `0x3782e106c1b8cfdc` |
| insns_emulated | `3863` |
| expected_insns | `1396` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd5d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1307 |
| raw mem_writes | 6170 |
| stmts after lifting | 2747 |
| constant-only writes before fold | 1098 |
| constant-only writes after fold  | 1098 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.12 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd5f
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = (v2828 * v2792)
    t3 = (v2835 + v2811)
    t4 = (v2811 ^ v2901)
    t5 = (v2905 * v2901)
    t6 = (v2916 >> 0x3c)
    t7 = (v2925 >> 0x20)
    t8 = (v2927 >> (zext<64>(extract<7:0>(v2918)) & 0x3f))
    t9 = (v2934 ^ v2912)
   t10 = (v2941 * v2901)
   t11 = (v2954 ^ v2952)
   t12 = (v2958 * v2952)
   t13 = (v2969 >> 0x3c)
   t14 = (v2978 >> 0x20)
   t15 = (v2980 >> (zext<64>(extract<7:0>(v2971)) & 0x3f))
   t16 = (v2987 ^ v2965)
   t17 = (v3003 ^ v3001)
   t18 = (v3016 * v3001)
   t19 = (v3027 >> 0x3c)
   t20 = (v3036 >> 0x20)
   t21 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t22 = (v2994 * v2952)
   t23 = (v3045 ^ v3023)
   t24 = (v3056 * v3001)
   t25 = (v3069 ^ v3067)
   t26 = (v3071 * v3067)
   t27 = (v3082 >> 0x3c)
   t28 = (v3091 >> 0x20)
   t29 = (v3093 >> (zext<64>(extract<7:0>(v3084)) & 0x3f))
   t30 = (v3100 ^ v3078)
   t31 = (v3107 * v3067)
   t32 = (v3263 * v2794)
   t33 = (v2792 * v3280)
   t34 = (v3282 + v3286)
   t35 = (v3288 + v3265)
   t36 = (v2948 ^ v3052)
   t37 = (v3063 ^ v3052)
   t38 = (v3186 ^ v3052)
   t39 = (v3398 ^ v3344)
   t40 = concat(0x0, ((v3412 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3460 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3460 == 1) ? 0x1 : 0x0))
   t43 = (v3488 ^ v3330)
   t44 = concat(0x0, ((v3502 == 0) ? 0x1 : 0x0))
   t45 = (v4007 * v3994)
   t46 = (v4013 >> 0x3f)
   t47 = (v4022 >> 0x2e)
   t48 = (v4031 >> 0x17)
   t49 = zext<?>(v4040)
   t50 = zext<?>(v4043)
   t51 = zext<?>(v4051)
   t52 = zext<?>(v4054)
   t53 = zext<?>(v4062)
   t54 = zext<?>(v4065)
   t55 = zext<?>(v4098)
   t56 = zext<?>(v4109)
   t57 = zext<?>(v4164)
   t58 = zext<?>(v4167)
   t59 = zext<?>(v4176)
   t60 = concat(0x0, (((~(v4204) & ~(v4208)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4212)
   t62 = zext<?>(v4221)
   t63 = zext<?>(v4241)
   t64 = concat(extract<63:8>(v4177), (((~(v4251) & ~(v4255)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4259)
   t66 = concat(0x0, ((((~(v4204) & ~(v4208)) == 1) ? 0x1 : 0x0) | (((~(v4251) & ~(v4255)) == 1) ? 0x1 : 0x0)))
   t67 = zext<?>(v4284)
   t68 = zext<?>(v4287)
   t69 = zext<?>(v4296)
   t70 = zext<?>(v4316)
   t71 = zext<?>(v4324)
   t72 = concat(extract<63:8>(v4325), (extract<7:0>(v4324) ^ extract<7:0>(v4015)))
   t73 = zext<?>(v4339)
   t74 = concat(extract<63:8>(v4340), extract<7:0>(v4015))
   t75 = concat(extract<63:8>(v4340), (extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))))
   t76 = concat(extract<63:8>(v4340), ((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1))
   t77 = concat(extract<63:8>(v4340), (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1))
   t78 = concat(extract<63:8>(v4015), (extract<7:0>(v4015) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1)))
   t79 = concat(extract<63:8>(v4015), ((extract<7:0>(v4015) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1)) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))))
   t80 = concat(extract<63:8>(v4015), (((extract<7:0>(v4015) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1)) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1)))
   t81 = (v4405 | v3407)
   t82 = concat(0x0, ((v4412 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4458)
   t84 = concat(extract<63:8>(v4242), 0x0)
   t85 = (v4738 + v4730)
   t86 = (v4740 - v4710)
   t87 = (v4758 + v4756)
   t88 = (v4774 + v2956)
   t89 = (v4782 + v4770)
   t90 = zext<?>(v4798)
   t91 = concat(extract<63:8>(v4799), 0x0)
   t92 = zext<?>(v4816)
   t93 = concat(extract<63:8>(v4817), extract<7:0>((0x2 + v4702)))
   t94 = zext<?>(v4830)
   t95 = zext<?>(v4857)
   t96 = zext<?>(v4865)
   t97 = (v4459 * v4884)
   t98 = (v4901 * v4884)
   t99 = (v4907 * v4886)
  t100 = (v4903 + v4909)
  t101 = (v4913 * v4866)
  t102 = (v4909 - v4921)
  t103 = (v4955 - v4884)
  t104 = (v4696 + v4957)
  t105 = zext<?>(v4997)
  t106 = concat(extract<63:8>(v4998), 0x0)
  t107 = concat(extract<63:8>(v4819), (extract<7:0>((0x2 + v4702)) & 0x7))
  t108 = concat(extract<63:8>(v4817), (extract<7:0>((0x2 + v4702)) & 0x7))
  t109 = zext<?>(v5028)
  t110 = zext<?>(v5031)
  t111 = concat(extract<63:8>(v5029), 0x0)
  t112 = zext<?>(v5045)
  t113 = concat(extract<63:8>(v5046), 0x0)
  t114 = concat(extract<63:8>(v5095), (0x3 + zext<?>(v5089)))
  t115 = zext<?>(v5105)
  t116 = concat(extract<63:8>(v5106), (0x3 + zext<?>(v5089)))
  t117 = zext<?>(v5124)
  t118 = concat(extract<63:8>(v5106), ((0x3 + zext<?>(v5089)) << 0x3))
  t119 = concat(extract<63:8>(v5106), (((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)))
  t120 = concat(extract<63:8>(v5125), ((0x3 + zext<?>(v5089)) & 0x7))
  t121 = zext<?>(v5148)
  t122 = concat(extract<63:8>(v5149), 0x0)
  t123 = zext<?>(v5158)
  t124 = concat(extract<63:8>(v5095), ((0x3 + zext<?>(v5089)) & 0x7))
  t125 = concat(extract<63:8>(v5046), 0xdd)
  t126 = concat(extract<63:8>(v5046), 0x23)
  t127 = concat(extract<63:8>(v5046), 0x3)
  t128 = concat(extract<63:8>(v5269), zext<?>(v5263))
  t129 = (v5312 | v3515)
  t130 = (v5314 | v3425)
  t131 = (v5332 | v4831)
  t132 = (v5339 * v5346)
  t133 = (v5352 - v5348)
  t134 = (v5368 + v5348)
  t135 = (v5378 + v5386)
  t136 = concat(extract<63:8>(v5269), (zext<?>(v5263) << 0x6))
  t137 = concat(extract<63:8>(v5106), ((((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)) & 0x3f))
  t138 = concat(extract<63:8>(v5106), (((((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)) & 0x3f) | (zext<?>(v5263) << 0x6)))
  t139 = concat(extract<63:8>(v5106), ((((((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)) & 0x3f) | (zext<?>(v5263) << 0x6)) + 0x40))
  t140 = (v5471 ^ v5467)
  t141 = (v5473 * v5467)
  t142 = (v5484 >> 0x3c)
  t143 = (v5493 >> 0x20)
  t144 = (v5495 >> (zext<64>(extract<7:0>(v5486)) & 0x3f))
  t145 = (v5502 ^ v5480)
  t146 = (v5515 * v5467)
  t147 = (v5528 ^ v5526)
  t148 = (v5530 * v5526)
  t149 = (v5541 >> 0x3c)
  t150 = (v5550 >> 0x20)
  t151 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t152 = (v5559 ^ v5537)
  t153 = (v5566 * v5526)
  t154 = (v5573 ^ v5522)
  t155 = (v5595 ^ v5577)
  t156 = (v5615 + v5469)
  t157 = (v5617 + v5597)
  t158 = concat(extract<63:8>(v5625), ((((((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)) & 0x3f) | (zext<?>(v5263) << 0x6)) + 0x40))
  t159 = zext<?>(v5755)
  t160 = zext<?>(v5762)
  t161 = zext<?>(v5770)
  t162 = zext<?>(v5778)
  t163 = zext<?>(v5783)
  t164 = zext<?>(v5788)
  t165 = (v5799 ^ v5797)
  t166 = (v5803 * v5797)
  t167 = (v5814 >> 0x3c)
  t168 = (v5823 >> 0x20)
  t169 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t170 = (v5832 ^ v5810)
  t171 = (v5848 ^ v5846)
  t172 = (v5850 * v5846)
  t173 = (v5861 >> 0x3c)
  t174 = (v5870 >> 0x20)
  t175 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t176 = (v5839 * v5797)
  t177 = (v5879 ^ v5857)
  t178 = (v5890 * v5846)
  t179 = (v5886 ^ v5897)
  t180 = (v5910 ^ v5908)
  t181 = (v5923 * v5908)
  t182 = (v5934 >> 0x3c)
  t183 = (v5943 >> 0x20)
  t184 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
  t185 = (v5959 ^ v5901)
  t186 = (v5952 ^ v5930)
  t187 = (v5968 * v5908)
  t188 = (v5975 ^ v5897)
  t189 = (v5997 ^ v5979)
  t190 = (v5999 | v5961)
  t191 = concat(0x0, ((v6041 == 1) ? 0x1 : 0x0))
  t192 = (v6047 ^ v6045)
  t193 = (v6049 * v6045)
  t194 = (v6060 >> 0x3c)
  t195 = (v6069 >> 0x20)
  t196 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
  t197 = (v6078 ^ v6056)
  t198 = (v6085 * v6045)
  t199 = (v6092 ^ v5897)
  t200 = concat(0x0, ((v6111 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6117)
  t202 = (v5743 * v6118)
  t203 = (v6154 + v6162)
  t204 = (v6578 ^ v6576)
  t205 = (v6580 * v6576)
  t206 = (v6591 >> 0x3c)
  t207 = (v6600 >> 0x20)
  t208 = (v6602 >> (zext<64>(extract<7:0>(v6593)) & 0x3f))
  t209 = (v6609 ^ v6587)
  t210 = (v6616 * v6576)
  t211 = (v6623 ^ v3052)
  t212 = (v6645 + v6627)
  t213 = (v6647 * v4459)
  t214 = (v6659 - v6655)
  t215 = (v6669 + v6661)
  t216 = (v6671 * v4866)
  t217 = (v6679 + v6655)
  t218 = (v6695 ^ v6691)
  t219 = (v6697 * v6691)
  t220 = (v6708 >> 0x3c)
  t221 = (v6717 >> 0x20)
  t222 = (v6719 >> (zext<64>(extract<7:0>(v6710)) & 0x3f))
  t223 = (v6735 ^ v6733)
  t224 = (v6737 * v6733)
  t225 = (v6748 >> 0x3c)
  t226 = (v6757 >> 0x20)
  t227 = (v6759 >> (zext<64>(extract<7:0>(v6750)) & 0x3f))
  t228 = (v6726 ^ v6704)
  t229 = (v6773 * v6691)
  t230 = (v6766 ^ v6744)
  t231 = (v6784 * v6733)
  t232 = (v6780 ^ v6791)
  t233 = (v6802 ^ v6795)
  t234 = (v6813 ^ v6811)
  t235 = (v6815 * v6811)
  t236 = (v6826 >> 0x3c)
  t237 = (v6835 >> 0x20)
  t238 = (v6837 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t239 = (v6844 ^ v6822)
  t240 = (v6851 * v6811)
  t241 = (v6858 ^ v6791)
  t242 = (v6869 ^ v6862)
  t243 = (v6880 ^ v6878)
  t244 = (v6882 * v6878)
  t245 = (v6893 >> 0x3c)
  t246 = (v6902 >> 0x20)
  t247 = (v6904 >> (zext<64>(extract<7:0>(v6895)) & 0x3f))
  t248 = (v6871 | v6804)
  t249 = (v6911 ^ v6889)
  t250 = (v6925 * v6878)
  t251 = (v6932 ^ v6791)
  t252 = (v6943 ^ v6936)
  t253 = (v7001 - v6683)
  t254 = (v6945 | v6918)
  t255 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
  t256 = (v6693 ^ v7033)
  t257 = (v7035 * v7033)
  t258 = (v7046 >> 0x3c)
  t259 = (v7055 >> 0x20)
  t260 = (v7057 >> (zext<64>(extract<7:0>(v7048)) & 0x3f))
  t261 = zext<?>(v7071)
  t262 = (v7064 ^ v7042)
  t263 = (v7090 * v7033)
  t264 = (v7097 ^ v6791)
  t265 = (v7119 - v6683)
  t266 = (v7121 - v7011)
  t267 = (v7137 + v7129)
  t268 = (v7139 * v7072)
  t269 = (v6683 + v7151)
  t270 = (v7011 + v7147)
  t271 = (v7153 + v7155)
  t272 = (v7155 + v6683)
  t273 = (v7173 - v7165)
  t274 = (v7185 ^ v7183)
  t275 = (v7187 * v7183)
  t276 = (v7198 >> 0x3c)
  t277 = (v7207 >> 0x20)
  t278 = (v7209 >> (zext<64>(extract<7:0>(v7200)) & 0x3f))
  t279 = (v7216 ^ v7194)
  t280 = (v7223 * v7183)
  t281 = (v7230 ^ v5897)
  t282 = (v7278 - v6683)
  t283 = (v7280 - v7011)
  t284 = (v7288 - v7147)
  t285 = (v7316 ^ v7312)
  t286 = (v7318 * v7312)
  t287 = (v7329 >> 0x3c)
  t288 = (v7338 >> 0x20)
  t289 = (v7340 >> (zext<64>(extract<7:0>(v7331)) & 0x3f))
  t290 = (v7354 + v7304)
  t291 = (v7347 ^ v7325)
  t292 = (v7364 * v7312)
  t293 = (v7377 ^ v7375)
  t294 = (v7381 * v7375)
  t295 = (v7392 >> 0x3c)
  t296 = (v7401 >> 0x20)
  t297 = (v7403 >> (zext<64>(extract<7:0>(v7394)) & 0x3f))
  t298 = (v7410 ^ v7388)
  t299 = (v7417 * v7375)
  t300 = (v7371 ^ v7424)
  t301 = (v7437 ^ v7435)
  t302 = (v7439 * v7435)
  t303 = (v7450 >> 0x3c)
  t304 = (v7459 >> 0x20)
  t305 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
  t306 = (v7475 ^ v7428)
  t307 = (v7468 ^ v7446)
  t308 = (v7484 * v7435)
  t309 = (v7491 ^ v7424)
  t310 = (v7502 ^ v7495)
  t311 = (v7504 | v7477)
  t312 = (v7520 ^ v7518)
  t313 = (v7522 * v7518)
  t314 = (v7533 >> 0x3c)
  t315 = (v7542 >> 0x20)
  t316 = (v7544 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
  t317 = (v7551 ^ v7529)
  t318 = (v7558 * v7518)
  t319 = (v7565 ^ v7424)
  t320 = (v7576 ^ v7569)
  t321 = (v7578 | v7511)
  t322 = concat(0x0, ((v7623 == 1) ? 0x1 : 0x0))
  t323 = (v7640 ^ v7638)
  t324 = (v7642 * v7638)
  t325 = (v7653 >> 0x3c)
  t326 = (v7662 >> 0x20)
  t327 = (v7664 >> (zext<64>(extract<7:0>(v7655)) & 0x3f))
  t328 = (v7671 ^ v7649)
  t329 = (v7678 * v7638)
  t330 = (v7685 ^ v7424)
  t331 = (v7707 - v6683)
  t332 = (v7709 - v7011)
  t333 = (v7717 - v7147)
  t334 = (v7749 + v7741)
  t335 = (v7784 * v4886)
  t336 = (v7786 + v3994)
  t337 = (v7802 & v7798)
  t338 = (v7804 + v7804)
  t339 = (v7798 + v7800)
  t340 = (v7819 - v7811)
  t341 = (v7839 & v7837)
  t342 = (v7827 & v7837)
  t343 = (v7829 & v7837)
  t344 = (v7870 - v7866)
  t345 = (v7880 * v7072)
  t346 = (v7886 >> 0x23)
  t347 = (v7800 >> 0x22)
  t348 = zext<?>(v7902)
  t349 = concat(0x0, (((~(v7919) & ~(v7923)) == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v7927)
  t351 = zext<?>(v7943)
  t352 = zext<?>(v7969)
  t353 = zext<?>(v7978)
  t354 = (v7979 << 0x23)
  t355 = (v7987 | v7855)
  t356 = (v8001 * v7994)
  t357 = (v8007 + v7994)
  t358 = (v8003 + v8007)
  t359 = (v8009 - v7866)
  t360 = (v8019 - v7882)
  t361 = (v8011 - v7866)
  t362 = (v8041 - v7882)
  t363 = (v7790 + v4921)
  t364 = (v8073 + v7866)
  t365 = (v8089 - v8057)
  t366 = (v8081 + v8057)
  t367 = (v8167 * v8169)
  t368 = (v8175 * v8171)
  t369 = (v8177 + v8169)
  t370 = (v8189 * v8169)
  t371 = (v8197 * v8171)
  t372 = (v8191 + v8204)
  t373 = (v8208 * v4866)
  t374 = (v8181 + v8218)
  t375 = (v8216 - v8218)
  t376 = (v8240 | v8249)
  t377 = (v8230 * v8280)
  t378 = (v8298 + v8222)
  t379 = (v7864 | v8249)
  t380 = (v8366 | v5314)
  t381 = concat(extract<63:8>(v8398), (v4829 ^ 0x1))
  t382 = zext<?>(v8408)
  t383 = (v8373 | v8411)
  t384 = (v8420 | v8409)
  t385 = (v8388 * v8427)
  t386 = (v8390 - v8434)
  t387 = (v8434 + v8323)
  t388 = (v8454 + v8446)
  t389 = (v8260 | v3515)
  t390 = (v8539 | v8411)
  t391 = (v8541 | v8532)
  t392 = (v8548 | v8409)
  t393 = (v8569 * v8562)
  t394 = (v8575 + v8571)
  t395 = (v8577 * v4629)
  t396 = concat(extract<63:8>(v8589), (extract<7:0>(v8589) ^ 0xe7))
  t397 = concat(extract<63:8>(v8589), ((extract<7:0>(v8589) ^ 0xe7) + 0x97))
  t398 = zext<?>(v8608)
  t399 = concat(extract<63:8>(v8609), extract<7:0>((v8598 + v8606)))
  t400 = zext<?>(v8638)
  t401 = concat(extract<63:8>(v8639), (((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x2))
  t402 = concat(extract<63:8>(v8639), 0x0)
  t403 = zext<?>(v8655)
  t404 = concat(extract<63:8>(v8656), (((extract<7:0>(v8589) ^ 0xe7) + 0x97) & 0x7))
  t405 = concat(extract<63:8>(v8628), (extract<7:0>((v8598 + v8606)) & 0x7))
  t406 = zext<?>(v8672)
  t407 = concat(extract<63:8>(v8673), (((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3))
  t408 = zext<?>(v8682)
  t409 = concat(extract<63:8>(v8683), ((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) & 0x7))
  t410 = concat(0xb473ee7ac7c8ba, (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0))
  t411 = concat(extract<63:8>(v8609), (extract<7:0>((v8598 + v8606)) & 0x7))
  t412 = concat(extract<63:8>(v8673), ((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)))
  t413 = zext<?>(v8737)
  t414 = zext<?>(v8756)
  t415 = concat(extract<63:8>(v8673), (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) << 0x3))
  t416 = concat(extract<63:8>(v8673), ((((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v8598 + v8606)) & 0x7)))
  t417 = zext<?>(v8773)
  t418 = concat(extract<63:8>(v8589), (((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x5))
  t419 = concat(extract<63:8>(v8589), 0x0)
  t420 = concat(extract<63:8>(v8738), (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) & 0x7))
  t421 = concat(extract<63:8>(v8757), (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) & 0x7))
  t422 = concat(extract<63:8>(v8774), (((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x6))
  t423 = concat(extract<63:8>(v8683), (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))
  t424 = concat(0x0, (0x23 + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)))
  t425 = concat(0x0, ((0x23 + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) & 0x7))
  t426 = concat(0x0, ((v8865 == 1) ? 0x1 : 0x0))
  t427 = concat(0x0, (((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)))
  t428 = concat(0x0, ((((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) | (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))
  t429 = concat(extract<63:8>(v8738), 0x0)
  t430 = concat(extract<63:8>(v8639), 0xdd)
  t431 = concat(extract<63:8>(v8639), 0x22)
  t432 = concat(extract<63:8>(v8757), 0x0)
  t433 = concat(extract<63:8>(v8774), ((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x6) + ((((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) | (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))))
  t434 = concat(extract<63:8>(v8774), (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x6) + ((((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) | (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))) << 0x6))
  t435 = concat(extract<63:8>(v8673), (((((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v8598 + v8606)) & 0x7)) & 0x3f))
  t436 = concat(extract<63:8>(v8673), ((((((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v8598 + v8606)) & 0x7)) & 0x3f) | (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x6) + ((((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) | (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t437 = (v8989 & 0xffffffffffffff00)
  t438 = zext<?>(v8999)
  t439 = (v9000 | v8991)
  t440 = (v9009 * v9002)
  t441 = (v9015 * v9002)
  t442 = (v9011 - v8987)
  t443 = (v9021 * v9029)
  t444 = (v9017 - v8987)
  t445 = (v9035 - v9031)
  t446 = (v9043 * v9051)
  t447 = (v9053 + v9031)
  t448 = (v9065 * v8987)
  t449 = (v9057 + v8987)
  t450 = (v9067 - v9057)
  t451 = -(v9057)
  t452 = (v9090 * v9075)
  t453 = (v9071 + v9098)
  t454 = (v9082 - v9098)
  t455 = (v9145 << 0x17)
  t456 = (v9154 | v9147)
  t457 = (v9163 & v9156)
  t458 = (v9172 << 0x2e)
  t459 = (v9165 | v9174)
  t460 = (v9188 * v9181)
  t461 = (v9196 * v9029)
  t462 = -(v9204)
  t463 = (v9214 * v9051)
  t464 = (v9204 + v9222)
  t465 = -(v9230)
  t466 = (v9256 + v9248)
  t467 = (v9266 * v9268)
  t468 = (v9268 + v9248)
  t469 = (v9270 + v9248)
  t470 = (v9238 - v9292)
  t471 = (v9306 * v9308)
  t472 = (v9274 - v9304)
  t473 = (v9314 - v9310)
  t474 = (v9282 - v9304)
  t475 = (v9334 - v9310)
  t476 = (v9222 + v9228)
  t477 = (v9366 + v9304)
  t478 = (v9296 - v9350)
  t479 = (v9374 + v9350)
  t480 = (v9454 + v9462)
  t481 = (v9464 * v8427)
  t482 = (v9470 * v9462)
  t483 = (v9472 + v9454)
  t484 = (v9476 - v9466)
  t485 = (v9466 + v9445)
  t486 = (v9504 + v9496)
  t487 = (v9533 * v5635)
  t488 = (v9539 * v5597)
  t489 = (v9545 * v9547)
  t490 = (v9541 + v9549)
  t491 = (v9535 - v9547)
  t492 = (v9561 + v9569)
  t493 = (v9571 * v9029)
  t494 = (v9553 - v9579)
  t495 = (v9591 + v9583)
  t496 = (v9593 * v9226)
  t497 = (v9601 + v9579)
  t498 = (v9569 - v9605)
  t499 = (v9613 * v8280)
  t500 = (v9605 + v9547)
  t501 = (v9633 + v9625)
  t502 = (v9635 + v9621)
  t503 = (v9662 + v9664)
  t504 = (v9666 * v9029)
  t505 = (v9664 - v9674)
  t506 = (v9686 + v9678)
  t507 = (v9688 * v9226)
  t508 = (v9674 + v9696)
  t509 = (v9702 - v9700)
  t510 = (v9712 + v9704)
  t511 = (v9714 * v9308)
  t512 = (v9728 - v9700)
  t513 = (v9730 - v9724)
  t514 = (v9748 + v9746)
  t515 = (v9758 - v9700)
  t516 = (v9760 - v9724)
  t517 = (v9788 + v9780)
  t518 = (v9674 + v4603)
  t519 = (v9798 + v9696)
  t520 = (v9806 + v9724)
  t521 = (v9830 + v9822)
  t522 = (v9863 * v9029)
  t523 = (v9869 * v9029)
  t524 = (v9875 + v9871)
  t525 = (v9877 * v9226)
  t526 = (v9871 - v9885)
  t527 = (v9897 + v9889)
  t528 = (v9889 - v9907)
  t529 = (v9919 + v9911)
  t530 = (v9921 * v9722)
  t531 = (v9911 - v9929)
  t532 = (v9941 + v9933)
  t533 = (v9963 + v9955)
  t534 = (v9985 + v9977)
  t535 = (v9865 + v4657)
  t536 = (v9999 + v9885)
  t537 = (v10007 + v9907)
  t538 = (v10015 + v9929)
  t539 = (v10055 + v10047)
  t540 = (v10057 + v7765)
  t541 = extract<63:56>(v2048)
  t542 = extract<55:48>(v2048)
  t543 = extract<47:40>(v2048)
  t544 = extract<39:32>(v2048)
  t545 = extract<31:24>(v2048)
  t546 = extract<23:16>(v2048)
  t547 = extract<15:8>(v2048)
  t548 = extract<63:56>(v2050)
  t549 = extract<55:48>(v2050)
  t550 = extract<47:40>(v2050)
  t551 = extract<39:32>(v2050)
  t552 = extract<31:24>(v2050)
  t553 = extract<23:16>(v2050)
  t554 = extract<15:8>(v2050)
  t555 = extract<63:56>(v2054)
  t556 = extract<55:48>(v2054)
  t557 = extract<47:40>(v2054)
  t558 = extract<39:32>(v2054)
  t559 = extract<31:24>(v2054)
  t560 = extract<23:16>(v2054)
  t561 = extract<15:8>(v2054)
  t562 = extract<63:56>(v2058)
  t563 = extract<55:48>(v2058)
  t564 = extract<47:40>(v2058)
  t565 = extract<39:32>(v2058)
  t566 = extract<31:24>(v2058)
  t567 = extract<23:16>(v2058)
  t568 = extract<15:8>(v2058)
  t569 = extract<63:56>(v2056)
  t570 = extract<55:48>(v2056)
  t571 = extract<47:40>(v2056)
  t572 = extract<39:32>(v2056)
  t573 = extract<31:24>(v2056)
  t574 = extract<23:16>(v2056)
  t575 = extract<15:8>(v2056)
  t576 = extract<63:56>(v2051)
  t577 = extract<55:48>(v2051)
  t578 = extract<47:40>(v2051)
  t579 = extract<39:32>(v2051)
  t580 = extract<31:24>(v2051)
  t581 = extract<23:16>(v2051)
  t582 = extract<15:8>(v2051)
  t583 = extract<63:56>(v2053)
  t584 = extract<55:48>(v2053)
  t585 = extract<47:40>(v2053)
  t586 = extract<39:32>(v2053)
  t587 = extract<31:24>(v2053)
  t588 = extract<23:16>(v2053)
  t589 = extract<15:8>(v2053)
  t590 = extract<63:56>(v2055)
  t591 = extract<55:48>(v2055)
  t592 = extract<47:40>(v2055)
  t593 = extract<39:32>(v2055)
  t594 = extract<31:24>(v2055)
  t595 = extract<23:16>(v2055)
  t596 = extract<15:8>(v2055)
  t597 = extract<63:56>(v2057)
  t598 = extract<55:48>(v2057)
  t599 = extract<47:40>(v2057)
  t600 = extract<39:32>(v2057)
  t601 = extract<31:24>(v2057)
  t602 = extract<23:16>(v2057)
  t603 = extract<15:8>(v2057)
  t604 = extract<63:56>(v2403)
  t605 = extract<55:48>(v2403)
  t606 = extract<47:40>(v2403)
  t607 = extract<39:32>(v2403)
  t608 = extract<31:24>(v2403)
  t609 = extract<23:16>(v2403)
  t610 = extract<15:8>(v2403)
  t611 = extract<63:56>(v2059)
  t612 = extract<55:48>(v2059)
  t613 = extract<47:40>(v2059)
  t614 = extract<39:32>(v2059)
  t615 = extract<31:24>(v2059)
  t616 = extract<23:16>(v2059)
  t617 = extract<15:8>(v2059)
  t618 = extract<63:56>(v2049)
  t619 = extract<55:48>(v2049)
  t620 = extract<47:40>(v2049)
  t621 = extract<39:32>(v2049)
  t622 = extract<31:24>(v2049)
  t623 = extract<23:16>(v2049)
  t624 = extract<15:8>(v2049)
  t625 = extract<63:56>(v2794)
  t626 = extract<55:48>(v2794)
  t627 = extract<47:40>(v2794)
  t628 = extract<39:32>(v2794)
  t629 = extract<31:24>(v2794)
  t630 = extract<23:16>(v2794)
  t631 = extract<15:8>(v2794)
  t632 = extract<63:56>(v2792)
  t633 = extract<55:48>(v2792)
  t634 = extract<47:40>(v2792)
  t635 = extract<39:32>(v2792)
  t636 = extract<31:24>(v2792)
  t637 = extract<23:16>(v2792)
  t638 = extract<15:8>(v2792)
  t639 = extract<63:56>(v2850)
  t640 = extract<55:48>(v2850)
  t641 = extract<47:40>(v2850)
  t642 = extract<39:32>(v2850)
  t643 = extract<31:24>(v2850)
  t644 = extract<23:16>(v2850)
  t645 = extract<15:8>(v2850)
  t646 = extract<63:56>(v2956)
  t647 = extract<55:48>(v2956)
  t648 = extract<47:40>(v2956)
  t649 = extract<39:32>(v2956)
  t650 = extract<31:24>(v2956)
  t651 = extract<23:16>(v2956)
  t652 = extract<15:8>(v2956)
  t653 = extract<63:56>(v3265)
  t654 = extract<55:48>(v3265)
  t655 = extract<47:40>(v3265)
  t656 = extract<39:32>(v3265)
  t657 = extract<31:24>(v3265)
  t658 = extract<23:16>(v3265)
  t659 = extract<15:8>(v3265)
  t660 = extract<63:56>(v3304)
  t661 = extract<55:48>(v3304)
  t662 = extract<47:40>(v3304)
  t663 = extract<39:32>(v3304)
  t664 = extract<31:24>(v3304)
  t665 = extract<23:16>(v3304)
  t666 = extract<15:8>(v3304)
  t667 = extract<63:56>(v3052)
  t668 = extract<55:48>(v3052)
  t669 = extract<47:40>(v3052)
  t670 = extract<39:32>(v3052)
  t671 = extract<31:24>(v3052)
  t672 = extract<23:16>(v3052)
  t673 = extract<15:8>(v3052)
  t674 = extract<63:56>(v3407)
  t675 = extract<55:48>(v3407)
  t676 = extract<47:40>(v3407)
  t677 = extract<39:32>(v3407)
  t678 = extract<31:24>(v3407)
  t679 = extract<23:16>(v3407)
  t680 = extract<15:8>(v3407)
  t681 = (v3337 - v3438)
  t682 = extract<63:56>(v3497)
  t683 = extract<55:48>(v3497)
  t684 = extract<47:40>(v3497)
  t685 = extract<39:32>(v3497)
  t686 = extract<31:24>(v3497)
  t687 = extract<23:16>(v3497)
  t688 = extract<15:8>(v3497)
  t689 = extract<63:56>(v3994)
  t690 = extract<55:48>(v3994)
  t691 = extract<47:40>(v3994)
  t692 = extract<39:32>(v3994)
  t693 = extract<31:24>(v3994)
  t694 = extract<23:16>(v3994)
  t695 = extract<15:8>(v3994)
  t696 = extract<31:0>(v4033)
  t697 = (v4040 & 0x7fffff)
  t698 = extract<31:0>(v4009)
  t699 = (v4051 & 0x7fffff)
  t700 = (v4062 & 0x7fffff)
  t701 = (v4098 & 0x7fffff)
  t702 = (v4164 + 0x7fffed)
  t703 = (v4167 & 0x7fffff)
  t704 = extract<63:56>(v4177)
  t705 = extract<55:48>(v4177)
  t706 = extract<47:40>(v4177)
  t707 = extract<39:32>(v4177)
  t708 = extract<31:24>(v4176)
  t709 = extract<23:16>(v4176)
  t710 = extract<15:8>(v4176)
  t711 = (v4065 - v4176)
  t712 = (v4098 + extract<31:0>(v4210))
  t713 = (v4212 + 0x7fffff)
  t714 = extract<63:56>(v4222)
  t715 = extract<55:48>(v4222)
  t716 = extract<47:40>(v4222)
  t717 = extract<39:32>(v4222)
  t718 = extract<31:24>(v4221)
  t719 = extract<23:16>(v4221)
  t720 = extract<15:8>(v4221)
  t721 = (0x7fffff & v4221)
  t722 = (v4109 - v4241)
  t723 = extract<31:0>(v4024)
  t724 = ((((~(v4204) & ~(v4208)) == 1) ? 0x1 : 0x0) | (((~(v4251) & ~(v4255)) == 1) ? 0x1 : 0x0))
  t725 = zext<?>(v4283)
  t726 = (v4284 + v4259)
  t727 = (v4287 + 0x3ffff)
  t728 = extract<63:56>(v4297)
  t729 = extract<55:48>(v4297)
  t730 = extract<47:40>(v4297)
  t731 = extract<39:32>(v4297)
  t732 = extract<31:24>(v4296)
  t733 = extract<23:16>(v4296)
  t734 = extract<15:8>(v4296)
  t735 = (v4296 >> 0x11)
  t736 = (v4316 & 0x1)
  t737 = extract<31:0>(v4015)
  t738 = (extract<31:0>(v4456) & extract<31:0>(v4414))
  t739 = extract<63:56>(v4629)
  t740 = extract<55:48>(v4629)
  t741 = extract<47:40>(v4629)
  t742 = extract<39:32>(v4629)
  t743 = extract<31:24>(v4629)
  t744 = extract<23:16>(v4629)
  t745 = extract<15:8>(v4629)
  t746 = extract<63:56>(v4642)
  t747 = extract<55:48>(v4642)
  t748 = extract<47:40>(v4642)
  t749 = extract<39:32>(v4642)
  t750 = extract<31:24>(v4642)
  t751 = extract<23:16>(v4642)
  t752 = extract<15:8>(v4642)
  t753 = extract<63:56>(v4670)
  t754 = extract<55:48>(v4670)
  t755 = extract<47:40>(v4670)
  t756 = extract<39:32>(v4670)
  t757 = extract<31:24>(v4670)
  t758 = extract<23:16>(v4670)
  t759 = extract<15:8>(v4670)
  t760 = extract<63:56>(v4683)
  t761 = extract<55:48>(v4683)
  t762 = extract<47:40>(v4683)
  t763 = extract<39:32>(v4683)
  t764 = extract<31:24>(v4683)
  t765 = extract<23:16>(v4683)
  t766 = extract<15:8>(v4683)
  t767 = extract<31:0>(v4702)
  t768 = extract<31:0>((0x2 + v4702))
  t769 = (((extract<7:0>(v4015) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1)) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ (((extract<7:0>(v4015) & (extract<7:0>(v4324) ^ extract<7:0>(v4015))) ^ 0x1) & 0x1))
  t770 = zext<?>(v4829)
  t771 = extract<63:56>(v4831)
  t772 = extract<55:48>(v4831)
  t773 = extract<47:40>(v4831)
  t774 = extract<39:32>(v4831)
  t775 = extract<31:24>(v4830)
  t776 = extract<23:16>(v4830)
  t777 = extract<15:8>(v4830)
  t778 = extract<63:56>(v4459)
  t779 = extract<55:48>(v4459)
  t780 = extract<47:40>(v4459)
  t781 = extract<39:32>(v4459)
  t782 = extract<31:24>(v4458)
  t783 = extract<23:16>(v4458)
  t784 = extract<15:8>(v4458)
  t785 = (0x1 & v4458)
  t786 = (v4857 & v4830)
  t787 = extract<63:56>(v4866)
  t788 = extract<55:48>(v4866)
  t789 = extract<47:40>(v4866)
  t790 = extract<39:32>(v4866)
  t791 = extract<31:24>(v4865)
  t792 = extract<23:16>(v4865)
  t793 = extract<15:8>(v4865)
  t794 = extract<63:56>(v4886)
  t795 = extract<55:48>(v4886)
  t796 = extract<47:40>(v4886)
  t797 = extract<39:32>(v4886)
  t798 = extract<31:24>(v4886)
  t799 = extract<23:16>(v4886)
  t800 = extract<15:8>(v4886)
  t801 = extract<63:56>(v4921)
  t802 = extract<55:48>(v4921)
  t803 = extract<47:40>(v4921)
  t804 = extract<39:32>(v4921)
  t805 = extract<31:24>(v4921)
  t806 = extract<23:16>(v4921)
  t807 = extract<15:8>(v4921)
  t808 = extract<63:56>(v4936)
  t809 = extract<55:48>(v4936)
  t810 = extract<47:40>(v4936)
  t811 = extract<39:32>(v4936)
  t812 = extract<31:24>(v4936)
  t813 = extract<23:16>(v4936)
  t814 = extract<15:8>(v4936)
  t815 = extract<63:56>(v4957)
  t816 = extract<55:48>(v4957)
  t817 = extract<47:40>(v4957)
  t818 = extract<39:32>(v4957)
  t819 = extract<31:24>(v4957)
  t820 = extract<23:16>(v4957)
  t821 = extract<15:8>(v4957)
  t822 = extract<63:56>(v4976)
  t823 = extract<55:48>(v4976)
  t824 = extract<47:40>(v4976)
  t825 = extract<39:32>(v4976)
  t826 = extract<31:24>(v4976)
  t827 = extract<23:16>(v4976)
  t828 = extract<15:8>(v4976)
  t829 = extract<31:0>(v4995)
  t830 = extract<31:0>(v5021)
  t831 = extract<63:56>(v4242)
  t832 = extract<55:48>(v4242)
  t833 = extract<47:40>(v4242)
  t834 = extract<39:32>(v4242)
  t835 = extract<31:24>(v4241)
  t836 = extract<23:16>(v4241)
  t837 = extract<15:8>(v4241)
  t838 = (extract<7:0>((0x2 + v4702)) & 0x7)
  t839 = extract<31:0>(v5097)
  t840 = extract<31:0>(v5116)
  t841 = extract<31:0>(v5151)
  t842 = ((0x3 + zext<?>(v5089)) & 0x7)
  t843 = extract<63:56>(v5314)
  t844 = extract<55:48>(v5314)
  t845 = extract<47:40>(v5314)
  t846 = extract<39:32>(v5314)
  t847 = extract<31:24>(v5314)
  t848 = extract<23:16>(v5314)
  t849 = extract<15:8>(v5314)
  t850 = ((((((0x3 + zext<?>(v5089)) << 0x3) | (extract<7:0>((0x2 + v4702)) & 0x7)) & 0x3f) | (zext<?>(v5263) << 0x6)) + 0x40)
  t851 = extract<63:56>(v5577)
  t852 = extract<55:48>(v5577)
  t853 = extract<47:40>(v5577)
  t854 = extract<39:32>(v5577)
  t855 = extract<31:24>(v5577)
  t856 = extract<23:16>(v5577)
  t857 = extract<15:8>(v5577)
  t858 = extract<63:56>(v5597)
  t859 = extract<55:48>(v5597)
  t860 = extract<47:40>(v5597)
  t861 = extract<39:32>(v5597)
  t862 = extract<31:24>(v5597)
  t863 = extract<23:16>(v5597)
  t864 = extract<15:8>(v5597)
  t865 = extract<63:56>(v5625)
  t866 = extract<55:48>(v5625)
  t867 = extract<47:40>(v5625)
  t868 = extract<39:32>(v5625)
  t869 = extract<31:24>(v5625)
  t870 = extract<23:16>(v5625)
  t871 = extract<15:8>(v5625)
  t872 = concat(0x0, 0x0, 0x0, v5512)
  t873 = (v5755 & 0x1ffff)
  t874 = (v5755 >> 0x11)
  t875 = (v5770 * 0xe07a0000)
  t876 = (v5762 * 0x7b7f03d)
  t877 = (v5783 + v5778)
  t878 = extract<63:56>(v5801)
  t879 = extract<55:48>(v5801)
  t880 = extract<47:40>(v5801)
  t881 = extract<39:32>(v5801)
  t882 = extract<31:24>(v5788)
  t883 = extract<23:16>(v5788)
  t884 = extract<15:8>(v5788)
  t885 = extract<63:56>(v5897)
  t886 = extract<55:48>(v5897)
  t887 = extract<47:40>(v5897)
  t888 = extract<39:32>(v5897)
  t889 = extract<31:24>(v5897)
  t890 = extract<23:16>(v5897)
  t891 = extract<15:8>(v5897)
  t892 = (v6096 - v6103)
  t893 = (extract<31:0>(v6115) & extract<31:0>(v6043))
  t894 = extract<63:56>(v6118)
  t895 = extract<55:48>(v6118)
  t896 = extract<47:40>(v6118)
  t897 = extract<39:32>(v6118)
  t898 = extract<31:24>(v6117)
  t899 = extract<23:16>(v6117)
  t900 = extract<15:8>(v6117)
  t901 = extract<63:56>(v6627)
  t902 = extract<55:48>(v6627)
  t903 = extract<47:40>(v6627)
  t904 = extract<39:32>(v6627)
  t905 = extract<31:24>(v6627)
  t906 = extract<23:16>(v6627)
  t907 = extract<15:8>(v6627)
  t908 = (extract<31:0>(v7031) & 0x1)
  t909 = extract<63:56>(v7072)
  t910 = extract<55:48>(v7072)
  t911 = extract<47:40>(v7072)
  t912 = extract<39:32>(v7072)
  t913 = extract<31:24>(v7071)
  t914 = extract<23:16>(v7071)
  t915 = extract<15:8>(v7071)
  t916 = extract<63:56>(v7101)
  t917 = extract<55:48>(v7101)
  t918 = extract<47:40>(v7101)
  t919 = extract<39:32>(v7101)
  t920 = extract<31:24>(v7101)
  t921 = extract<23:16>(v7101)
  t922 = extract<15:8>(v7101)
  t923 = extract<63:56>(v7234)
  t924 = extract<55:48>(v7234)
  t925 = extract<47:40>(v7234)
  t926 = extract<39:32>(v7234)
  t927 = extract<31:24>(v7234)
  t928 = extract<23:16>(v7234)
  t929 = extract<15:8>(v7234)
  t930 = extract<63:56>(v7689)
  t931 = extract<55:48>(v7689)
  t932 = extract<47:40>(v7689)
  t933 = extract<39:32>(v7689)
  t934 = extract<31:24>(v7689)
  t935 = extract<23:16>(v7689)
  t936 = extract<15:8>(v7689)
  t937 = extract<63:56>(v7765)
  t938 = extract<55:48>(v7765)
  t939 = extract<47:40>(v7765)
  t940 = extract<39:32>(v7765)
  t941 = extract<31:24>(v7765)
  t942 = extract<23:16>(v7765)
  t943 = extract<15:8>(v7765)
  t944 = (extract<31:0>(v7895) & 0xda40034)
  t945 = (v7855 - v7848)
  t946 = (extract<31:0>(v7925) | v7902)
  t947 = (v7848 - v7841)
  t948 = (extract<31:0>(v7888) + zext<?>(v7937))
  t949 = (v7943 - v7927)
  t950 = (v7969 + 0x16d2001a)
  t951 = extract<63:56>(v8135)
  t952 = extract<55:48>(v8135)
  t953 = extract<47:40>(v8135)
  t954 = extract<39:32>(v8135)
  t955 = extract<31:24>(v8135)
  t956 = extract<23:16>(v8135)
  t957 = extract<15:8>(v8135)
  t958 = extract<63:56>(v8280)
  t959 = extract<55:48>(v8280)
  t960 = extract<47:40>(v8280)
  t961 = extract<39:32>(v8280)
  t962 = extract<31:24>(v8280)
  t963 = extract<23:16>(v8280)
  t964 = extract<15:8>(v8280)
  t965 = extract<63:56>(v8302)
  t966 = extract<55:48>(v8302)
  t967 = extract<47:40>(v8302)
  t968 = extract<39:32>(v8302)
  t969 = extract<31:24>(v8302)
  t970 = extract<23:16>(v8302)
  t971 = extract<15:8>(v8302)
  t972 = (v4829 ^ 0x1)
  t973 = zext<?>(v8407)
  t974 = extract<63:56>(v8504)
  t975 = extract<55:48>(v8504)
  t976 = extract<47:40>(v8504)
  t977 = extract<39:32>(v8504)
  t978 = extract<31:24>(v8504)
  t979 = extract<23:16>(v8504)
  t980 = extract<15:8>(v8504)
  t981 = extract<31:0>((v8598 + v8606))
  t982 = extract<31:0>(v8598)
  t983 = extract<31:0>(v8675)
  t984 = ((((extract<7:0>(v8589) ^ 0xe7) + 0x97) & 0x7) - (extract<7:0>((v8598 + v8606)) & 0x7))
  t985 = extract<31:0>(v8729)
  t986 = extract<31:0>(v8748)
  t987 = (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) & 0x7) - (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) & 0x7))
  t988 = extract<63:56>(v8585)
  t989 = extract<55:48>(v8585)
  t990 = extract<47:40>(v8585)
  t991 = extract<39:32>(v8585)
  t992 = extract<31:24>(v8585)
  t993 = extract<23:16>(v8585)
  t994 = extract<15:8>(v8585)
  t995 = (((0x23 + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) & 0x7) - 0x1)
  t996 = ((((((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x3) + (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v8598 + v8606)) & 0x7)) & 0x3f) | (((((extract<7:0>(v8589) ^ 0xe7) + 0x97) >> 0x6) + ((((v8865 == 1) ? 0x1 : 0x0) & (((~(v8704) & ~(v8708)) == 1) ? 0x1 : 0x0)) | (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))) << 0x6))
  t997 = zext<?>(v8998)
  t998 = extract<63:56>(v9124)
  t999 = extract<55:48>(v9124)
  t1000 = extract<47:40>(v9124)
  t1001 = extract<39:32>(v9124)
  t1002 = extract<31:24>(v9124)
  t1003 = extract<23:16>(v9124)
  t1004 = extract<15:8>(v9124)
  t1005 = extract<63:56>(v9424)
  t1006 = extract<55:48>(v9424)
  t1007 = extract<47:40>(v9424)
  t1008 = extract<39:32>(v9424)
  t1009 = extract<31:24>(v9424)
  t1010 = extract<23:16>(v9424)
  t1011 = extract<15:8>(v9424)
  t1012 = extract<63:56>(v9514)
  t1013 = extract<55:48>(v9514)
  t1014 = extract<47:40>(v9514)
  t1015 = extract<39:32>(v9514)
  t1016 = extract<31:24>(v9514)
  t1017 = extract<23:16>(v9514)
  t1018 = extract<15:8>(v9514)
  t1019 = extract<63:56>(v9643)
  t1020 = extract<55:48>(v9643)
  t1021 = extract<47:40>(v9643)
  t1022 = extract<39:32>(v9643)
  t1023 = extract<31:24>(v9643)
  t1024 = extract<23:16>(v9643)
  t1025 = extract<15:8>(v9643)
  t1026 = extract<63:56>(v9844)
  t1027 = extract<55:48>(v9844)
  t1028 = extract<47:40>(v9844)
  t1029 = extract<39:32>(v9844)
  t1030 = extract<31:24>(v9844)
  t1031 = extract<23:16>(v9844)
  t1032 = extract<15:8>(v9844)
  t1033 = extract<7:0>(v10133)
  t1034 = (0x2 * extract<7:0>(v10133))
  t1035 = (0x3 * extract<7:0>(v10133))
  t1036 = (0x4 * extract<7:0>(v10133))
  t1037 = (0x5 * extract<7:0>(v10133))
  t1038 = (0x6 * extract<7:0>(v10133))
  t1039 = (0x7 * extract<7:0>(v10133))
  t1040 = (0x8 * extract<7:0>(v10133))
  t1041 = (0x9 * extract<7:0>(v10133))
  t1042 = (0xa * extract<7:0>(v10133))
  t1043 = (0xb * extract<7:0>(v10133))
  t1044 = (0xc * extract<7:0>(v10133))
  t1045 = (0xd * extract<7:0>(v10133))
  t1046 = (0xe * extract<7:0>(v10133))
  t1047 = (0xf * extract<7:0>(v10133))
  t1048 = (0x10 * extract<7:0>(v10133))
  t1049 = (0x11 * extract<7:0>(v10133))
  t1050 = (0x12 * extract<7:0>(v10133))
  t1051 = (0x13 * extract<7:0>(v10133))
  t1052 = (0x14 * extract<7:0>(v10133))
  t1053 = (0x15 * extract<7:0>(v10133))
  t1054 = (0x16 * extract<7:0>(v10133))
  t1055 = (0x17 * extract<7:0>(v10133))
  t1056 = (0x18 * extract<7:0>(v10133))
  t1057 = (0x19 * extract<7:0>(v10133))
  t1058 = (0x1a * extract<7:0>(v10133))
  t1059 = (0x1b * extract<7:0>(v10133))
  t1060 = (0x1c * extract<7:0>(v10133))
  t1061 = (0x1d * extract<7:0>(v10133))
  t1062 = (0x1e * extract<7:0>(v10133))
  t1063 = (0x1f * extract<7:0>(v10133))
  t1064 = (0x20 * extract<7:0>(v10133))
  t1065 = (0x21 * extract<7:0>(v10133))
  t1066 = (0x22 * extract<7:0>(v10133))
  t1067 = (0x23 * extract<7:0>(v10133))
  t1068 = (0x24 * extract<7:0>(v10133))
  t1069 = (0x25 * extract<7:0>(v10133))
  t1070 = (0x26 * extract<7:0>(v10133))
  t1071 = (0x27 * extract<7:0>(v10133))
  t1072 = (0x28 * extract<7:0>(v10133))
  t1073 = (0x29 * extract<7:0>(v10133))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14157a86a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e0e3c7: mov rbp, rsp
    rbp = v2770;

    // 0x140e0e3d1: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x140e0e3d6: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140e0e3de: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140e0e3f4: imul rdx, r9
    rdx = t1;

    // 0x140e0e40c: imul rax, r10
    rax = t2;

    // 0x140e0e417: add rax, rdx
    rax = t3;

    // 0x140e0e430: mov rbx, rcx
    rbx = v2886;

    // 0x140e0e441: mov rsi, rdx
    rsi = v2811;

    // 0x140e0e444: xor rdx, rax
    rdx = t4;

    // 0x140e0e447: imul rdx, rax
    rdx = t5;

    // 0x140e0e44b: mov rcx, rdx
    rcx = v2912;

    // 0x140e0e44e: shr rcx, 0x3c
    rcx = t6;

    // 0x140e0e452: mov r14, rdx
    r14 = v2912;

    // 0x140e0e455: shr r14, 0x20
    r14 = t7;

    // 0x140e0e459: shr r14, cl
    r14 = t8;

    // 0x140e0e45c: xor r14, rdx
    r14 = t9;

    // 0x140e0e45f: imul r14, rax
    r14 = t10;

    // 0x140e0e46d: mov rax, rsi
    rax = v2903;

    // 0x140e0e470: mov r8, rsi
    r8 = v2903;

    // 0x140e0e473: xor rax, rdx
    rax = t11;

    // 0x140e0e476: imul rax, rdx
    rax = t12;

    // 0x140e0e47a: mov rcx, rax
    rcx = v2965;

    // 0x140e0e47d: shr rcx, 0x3c
    rcx = t13;

    // 0x140e0e481: mov r11, rax
    r11 = v2965;

    // 0x140e0e484: shr r11, 0x20
    r11 = t14;

    // 0x140e0e488: shr r11, cl
    r11 = t15;

    // 0x140e0e48b: xor r11, rax
    r11 = t16;

    // 0x140e0e498: mov rdi, r8
    rdi = v2956;

    // 0x140e0e49f: xor rdi, rsi
    rdi = t17;

    // 0x140e0e4a2: imul rdi, rsi
    rdi = t18;

    // 0x140e0e4a6: mov rcx, rdi
    rcx = v3023;

    // 0x140e0e4a9: shr rcx, 0x3c
    rcx = t19;

    // 0x140e0e4ad: mov rax, rdi
    rax = v3023;

    // 0x140e0e4b0: shr rax, 0x20
    rax = t20;

    // 0x140e0e4b4: shr rax, cl
    rax = t21;

    // 0x140e0e4b7: imul r11, rdx
    r11 = t22;

    // 0x140e0e4bb: xor rax, rdi
    rax = t23;

    // 0x140e0e4be: imul rax, rsi
    rax = t24;

    // 0x140e0e4cc: mov rsi, r8
    rsi = v2956;

    // 0x140e0e4cf: xor rsi, rdx
    rsi = t25;

    // 0x140e0e4d2: imul rsi, rdx
    rsi = t26;

    // 0x140e0e4d6: mov rcx, rsi
    rcx = v3078;

    // 0x140e0e4d9: shr rcx, 0x3c
    rcx = t27;

    // 0x140e0e4dd: mov rdi, rsi
    rdi = v3078;

    // 0x140e0e4e0: shr rdi, 0x20
    rdi = t28;

    // 0x140e0e4e4: shr rdi, cl
    rdi = t29;

    // 0x140e0e4e7: xor rdi, rsi
    rdi = t30;

    // 0x140e0e4ea: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140e0e515: mov r8, r15
    r8 = v3131;

    // 0x140e0e518: xor r8, rsi
    r8 = v3135;

    // 0x140e0e51f: mov rcx, r8
    rcx = v3146;

    // 0x140e0e52d: mov r12, r8
    r12 = v3146;

    // 0x140e0e537: imul rdi, rdx
    rdi = t31;

    // 0x140e0e550: mov rsi, r15
    rsi = v3131;

    // 0x140e0e553: xor rsi, rdx
    rsi = v3212;

    // 0x140e0e55a: mov rcx, rsi
    rcx = v3223;

    // 0x140e0e561: mov r8, rsi
    r8 = v3223;

    // 0x140e0e57c: imul rdx, r9
    rdx = t32;

    // 0x140e0e58e: imul r10, rcx
    r10 = t33;

    // 0x140e0e599: add r10, rcx
    r10 = t34;

    // 0x140e0e59c: add r10, rdx
    r10 = t35;

    // 0x140e0e59f: imul r10, rbx
    r10 = v3296;

    // 0x140e0e5ab: xor r14, r11
    r14 = t36;

    // 0x140e0e5ae: xor rax, r11
    rax = t37;

    // 0x140e0e5b1: xor rdi, r11
    rdi = t38;

    // 0x140e0e5e0: xor rdx, rdi
    rdx = t39;

    // 0x140e0e5e7: setne cl
    rcx = t40;

    // 0x140e0e602: setne dl
    rdx = t41;

    // 0x140e0e60c: sete sil
    rsi = t42;

    // 0x140e0e620: xor rcx, r14
    rcx = t43;

    // 0x140e0e627: setne al
    rax = t44;

    // 0x140e0e63b: mov rdx, r15
    rdx = v3131;

    // 0x140e0e63e: xor rdx, rax
    rdx = v3528;

    // 0x140e0e645: mov rcx, rdx
    rcx = v3539;

    // 0x140e0e64c: mov rsi, rdx
    rsi = v3539;

    // 0x140e0e667: mov rdi, r15
    rdi = v3131;

    // 0x140e0e66a: xor rdi, rdx
    rdi = v3579;

    // 0x140e0e671: mov rcx, rdi
    rcx = v3590;

    // 0x140e0e678: mov rax, rdi
    rax = v3590;

    // 0x140e0e6a3: mov r8, r15
    r8 = v3131;

    // 0x140e0e6a6: xor r8, rdi
    r8 = v3646;

    // 0x140e0e6ad: mov rcx, r8
    rcx = v3657;

    // 0x140e0e6b4: mov rsi, r8
    rsi = v3657;

    // 0x140e0e6d2: mov r8, r15
    r8 = v3131;

    // 0x140e0e6d5: xor r8, rdi
    r8 = v3704;

    // 0x140e0e6dc: mov rcx, r8
    rcx = v3715;

    // 0x140e0e6e3: mov r9, r8
    r9 = v3715;

    // 0x140e0e71b: mov r12, r15
    r12 = v3131;

    // 0x140e0e722: mov r13, r15
    r13 = v3131;

    // 0x140e0e78f: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x140e0e796: mov rax, qword ptr [rax + 8]
    rax = v2048;

    // 0x140e0e7a8: imul r14, rax
    r14 = t45;

    // 0x140e0e7ac: mov r10, r14
    r10 = v4009;

    // 0x140e0e7af: shr r10, 0x3f
    r10 = t46;

    // 0x140e0e7b3: mov r8, r14
    r8 = v4009;

    // 0x140e0e7b6: shr r8, 0x2e
    r8 = t47;

    // 0x140e0e7ba: mov r11, r14
    r11 = v4009;

    // 0x140e0e7bd: shr r11, 0x17
    r11 = t48;

    // 0x140e0e7c1: mov eax, r11d
    rax = t49;

    // 0x140e0e7c4: and eax, r9d
    rax = t50;

    // 0x140e0e7c7: mov edx, r14d
    rdx = t51;

    // 0x140e0e7ca: and edx, r9d
    rdx = t52;

    // 0x140e0e7cd: lea ebx, [r15 + r14]
    rbx = t53;

    // 0x140e0e7d1: and ebx, r9d
    rbx = t54;

    // 0x140e0e7de: add r11d, r13d
    r11 = t55;

    // 0x140e0e7e1: mov edi, r11d
    rdi = t55;

    // 0x140e0e7e4: and edi, r9d
    rdi = t56;

    // 0x140e0e7fe: lea edx, [r15 + r14]
    rdx = t57;

    // 0x140e0e802: add edx, 0x7fffed
    rdx = t58;

    // 0x140e0e808: and edx, r9d
    rdx = t59;

    // 0x140e0e816: seta cl
    rcx = t60;

    // 0x140e0e819: add r11d, ecx
    r11 = t61;

    // 0x140e0e81c: add r11d, r9d
    r11 = t62;

    // 0x140e0e826: and r9d, r11d
    r9 = t63;

    // 0x140e0e82c: seta dl
    rdx = t64;

    // 0x140e0e82f: add r8d, r12d
    r8 = t65;

    // 0x140e0e832: add r8d, eax
    r8 = t65;

    // 0x140e0e835: or cl, dl
    rcx = t66;

    // 0x140e0e837: movzx eax, cl
    rax = t67;

    // 0x140e0e83a: add eax, r8d
    rax = t68;

    // 0x140e0e83d: add eax, 0x3ffff
    rax = t69;

    // 0x140e0e849: shr eax, 0x11
    rax = t70;

    // 0x140e0e84c: and eax, 1
    rax = t71;

    // 0x140e0e84f: xor al, r10b
    rax = t72;

    // 0x140e0e852: mov ecx, r10d
    rcx = t73;

    // 0x140e0e855: xor cl, sil
    rcx = t74;

    // 0x140e0e858: and cl, al
    rcx = t75;

    // 0x140e0e85a: xor cl, sil
    rcx = t75;

    // 0x140e0e85d: xor cl, 1
    rcx = t76;

    // 0x140e0e860: and cl, byte ptr [rbp - 0x58]
    rcx = t77;

    // 0x140e0e863: xor r10b, cl
    r10 = t78;

    // 0x140e0e866: and r10b, al
    r10 = t79;

    // 0x140e0e869: xor r10b, cl
    r10 = t80;

    // 0x140e0e86e: mov rax, qword ptr [rbp - 0x60]
    rax = v3497;

    // 0x140e0e872: or rax, qword ptr [rbp - 0x20]
    rax = t81;

    // 0x140e0e876: sete dl
    rdx = t82;

    // 0x140e0e883: mov rdi, r15
    rdi = v3131;

    // 0x140e0e886: xor rdi, rsi
    rdi = v4416;

    // 0x140e0e88d: mov rcx, rdi
    rcx = v4427;

    // 0x140e0e894: mov rax, rdi
    rax = v4427;

    // 0x140e0e89e: mov r14, qword ptr [rbp - 0x48]
    r14 = v3475;

    // 0x140e0e8a2: and r14d, edx
    r14 = t83;

    // 0x140e0e8ac: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3197;

    // 0x140e0e8bd: xor r15, rdx
    r15 = v4486;

    // 0x140e0e8c4: mov rcx, r15
    rcx = v4495;

    // 0x140e0e8cb: mov rsi, r15
    rsi = v4495;

    // 0x140e0e909: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x140e0e910: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140e0e922: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140e0e92a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140e0e935: mov r8, qword ptr [rax + 0xa8]
    r8 = v2315;

    // 0x140e0e93c: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140e0e947: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140e0e955: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140e0e963: mov r11, qword ptr [rax + 0x158]
    r11 = v2059;

    // 0x140e0e96a: mov rax, qword ptr [rbp - 0x38]
    rax = v2850;

    // 0x140e0e96e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3304;

    // 0x140e0e972: mov r9b, byte ptr [rcx + rax]
    r9 = t84;

    // 0x140e0e984: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2796;

    // 0x140e0e99c: mov rax, qword ptr [rbp - 0x30]
    rax = v3265;

    // 0x140e0e9a0: add rax, r15
    rax = t85;

    // 0x140e0e9a3: sub rax, rsi
    rax = t86;

    // 0x140e0e9a6: mov rcx, rax
    rcx = v4748;

    // 0x140e0e9b3: add rax, rcx
    rax = t87;

    // 0x140e0e9b6: mov r12, qword ptr [rbp - 0x10]
    r12 = v2886;

    // 0x140e0e9ba: imul rax, r12
    rax = v4760;

    // 0x140e0e9c1: add rsi, qword ptr [rbp - 0x18]
    rsi = t88;

    // 0x140e0e9c5: add rsi, rax
    rsi = t89;

    // 0x140e0e9c8: mov eax, r9d
    rax = t90;

    // 0x140e0e9cb: and al, 2
    rax = t91;

    // 0x140e0e9cd: add al, al
    rax = t91;

    // 0x140e0e9cf: lea r8d, [r9 + 2]
    r8 = t92;

    // 0x140e0e9d3: mov ebx, r8d
    rbx = t92;

    // 0x140e0e9d6: add r8b, al
    r8 = t93;

    // 0x140e0e9d9: movzx ecx, r10b
    rcx = t94;

    // 0x140e0e9e1: mov rax, r14
    rax = v4459;

    // 0x140e0e9e8: and edi, eax
    rdi = t95;

    // 0x140e0e9ea: and edi, ecx
    rdi = t96;

    // 0x140e0e9f0: mov rax, qword ptr [rbp - 0x68]
    rax = v3994;

    // 0x140e0e9f4: imul r14, rax
    r14 = t97;

    // 0x140e0ea09: imul r10, rax
    r10 = t98;

    // 0x140e0ea17: imul rcx, r14
    rcx = t99;

    // 0x140e0ea1b: add r10, rcx
    r10 = t100;

    // 0x140e0ea1e: imul r10, rdi
    r10 = t101;

    // 0x140e0ea29: sub rcx, r10
    rcx = t102;

    // 0x140e0ea33: mov rdi, rcx
    rdi = v4936;

    // 0x140e0ea36: sub rdi, rax
    rdi = t103;

    // 0x140e0ea40: add r11, rdi
    r11 = t104;

    // 0x140e0ea4a: mov r14, r9
    r14 = v4702;

    // 0x140e0ea4d: mov edi, r14d
    rdi = t105;

    // 0x140e0ea50: and dil, 7
    rdi = t106;

    // 0x140e0ea54: and bl, 7
    rbx = t107;

    // 0x140e0ea57: and r8b, 7
    r8 = t108;

    // 0x140e0ea5b: shr r9b, 3
    r9 = t84;

    // 0x140e0ea5f: mov ecx, r9d
    rcx = t109;

    // 0x140e0ea62: mov r11d, r9d
    r11 = t110;

    // 0x140e0ea69: and cl, 7
    rcx = t111;

    // 0x140e0ea6c: mov r10d, r14d
    r10 = t112;

    // 0x140e0ea76: shr r10b, 2
    r10 = t113;

    // 0x140e0ea7e: and r10b, 6
    r10 = t113;

    // 0x140e0ea85: seta r9b
    r9 = t84;

    // 0x140e0ea8c: mov edi, r11d
    rdi = t110;

    // 0x140e0ea8f: adc dil, 3
    rdi = t114;

    // 0x140e0ea93: mov ebx, edi
    rbx = t115;

    // 0x140e0ea95: sub bl, r10b
    rbx = t116;

    // 0x140e0ea98: sub bl, r9b
    rbx = t116;

    // 0x140e0ea9b: mov r11d, ebx
    r11 = t117;

    // 0x140e0ea9e: shl bl, 3
    rbx = t118;

    // 0x140e0eaa1: or bl, r8b
    rbx = t119;

    // 0x140e0eaa4: and r11b, 7
    r11 = t120;

    // 0x140e0eaa8: mov r8d, r14d
    r8 = t121;

    // 0x140e0eaab: shr r8b, 6
    r8 = t122;

    // 0x140e0eaaf: mov r13d, r8d
    r13 = t123;

    // 0x140e0eab6: shr r14b, 5
    r14 = t84;

    // 0x140e0eabe: and r14b, 2
    r14 = t84;

    // 0x140e0eac2: and dil, 7
    rdi = t124;

    // 0x140e0eac6: or r10b, r9b
    r10 = t113;

    // 0x140e0eac9: add r10b, dl
    r10 = t125;

    // 0x140e0eacc: neg r10b
    r10 = t126;

    // 0x140e0eacf: and r10b, 7
    r10 = t127;

    // 0x140e0ead7: sete r10b
    r10 = t113;

    // 0x140e0eadb: and r10b, r9b
    r10 = t113;

    // 0x140e0eae1: seta r8b
    r8 = t122;

    // 0x140e0eae5: or r8b, r10b
    r8 = t122;

    // 0x140e0eae8: or r8b, r14b
    r8 = t122;

    // 0x140e0eaee: mov r9d, r13d
    r9 = t123;

    // 0x140e0eaf1: adc r9b, 0
    r9 = t128;

    // 0x140e0eaff: mov r13, rdx
    r13 = v4708;

    // 0x140e0eb0c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4655;

    // 0x140e0eb23: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3462;

    // 0x140e0eb2a: or r11, qword ptr [rbp - 0xb0]
    r11 = t129;

    // 0x140e0eb38: or r11, qword ptr [rbp - 0xa8]
    r11 = t130;

    // 0x140e0eb3f: or r11, qword ptr [rbp - 0x20]
    r11 = t131;

    // 0x140e0eb47: imul r11, r14
    r11 = t132;

    // 0x140e0eb4e: sub r10, r11
    r10 = t133;

    // 0x140e0eb54: mov r14, rcx
    r14 = v5292;

    // 0x140e0eb57: add rax, r11
    rax = t134;

    // 0x140e0eb5a: imul r10, r12
    r10 = v5360;

    // 0x140e0eb5e: add rax, r10
    rax = t135;

    // 0x140e0eb61: sub r9b, r8b
    r9 = t128;

    // 0x140e0eb64: shl r9b, 6
    r9 = t136;

    // 0x140e0eb68: and bl, 0x3f
    rbx = t137;

    // 0x140e0eb6b: or bl, r9b
    rbx = t138;

    // 0x140e0eb6e: add bl, 0x40
    rbx = t139;

    // 0x140e0eb83: mov r12, rdx
    r12 = v5452;

    // 0x140e0eb94: mov r15, qword ptr [rbp - 0x18]
    r15 = v2956;

    // 0x140e0eb98: mov r10, r15
    r10 = v5469;

    // 0x140e0eb9b: xor r10, r9
    r10 = t140;

    // 0x140e0eb9e: imul r10, r9
    r10 = t141;

    // 0x140e0eba2: mov rcx, r10
    rcx = v5480;

    // 0x140e0eba5: shr rcx, 0x3c
    rcx = t142;

    // 0x140e0eba9: mov r8, r10
    r8 = v5480;

    // 0x140e0ebac: shr r8, 0x20
    r8 = t143;

    // 0x140e0ebb0: shr r8, cl
    r8 = t144;

    // 0x140e0ebc0: xor r8, r10
    r8 = t145;

    // 0x140e0ebc3: imul r8, r9
    r8 = t146;

    // 0x140e0ebd1: mov r9, r15
    r9 = v5469;

    // 0x140e0ebd4: xor r9, rsi
    r9 = t147;

    // 0x140e0ebd7: imul r9, rsi
    r9 = t148;

    // 0x140e0ebdb: mov rcx, r9
    rcx = v5537;

    // 0x140e0ebde: shr rcx, 0x3c
    rcx = t149;

    // 0x140e0ebe2: mov rdx, r9
    rdx = v5537;

    // 0x140e0ebe5: shr rdx, 0x20
    rdx = t150;

    // 0x140e0ebe9: shr rdx, cl
    rdx = t151;

    // 0x140e0ebec: xor rdx, r9
    rdx = t152;

    // 0x140e0ebef: imul rdx, rsi
    rdx = t153;

    // 0x140e0ebf3: xor rdx, r8
    rdx = t154;

    // 0x140e0ec07: xor rcx, rdx
    rcx = t155;

    // 0x140e0ec1b: add rsi, r15
    rsi = t156;

    // 0x140e0ec1e: add rsi, rcx
    rsi = t157;

    // 0x140e0ec2b: mov sil, byte ptr [rcx + rax]
    rsi = t158;

    // 0x140e0ec43: mov r15, qword ptr [rbp - 0x78]
    r15 = v4657;

    // 0x140e0ec47: mov rcx, r15
    rcx = v5657;

    // 0x140e0eca5: mov eax, dword ptr [rax + rdx]
    rax = t159;

    // 0x140e0eca8: mov r12, rdx
    r12 = v5661;

    // 0x140e0ecab: mov ecx, eax
    rcx = t159;

    // 0x140e0ecad: and ecx, 0x1ffff
    rcx = t160;

    // 0x140e0ecb3: shr eax, 0x11
    rax = t161;

    // 0x140e0ecb6: imul eax, eax, 0xe07a0000
    rax = t162;

    // 0x140e0ecbc: imul ecx, ecx, 0x7b7f03d
    rcx = t163;

    // 0x140e0ecc2: add ecx, eax
    rcx = t164;

    // 0x140e0ecce: mov rax, rcx
    rax = v5789;

    // 0x140e0ecd1: mov rdx, rcx
    rdx = v5789;

    // 0x140e0ecd4: xor rax, r9
    rax = t165;

    // 0x140e0ecd7: imul rax, r9
    rax = t166;

    // 0x140e0ecdb: mov rcx, rax
    rcx = v5810;

    // 0x140e0ecde: shr rcx, 0x3c
    rcx = t167;

    // 0x140e0ece2: mov rdi, rax
    rdi = v5810;

    // 0x140e0ece5: shr rdi, 0x20
    rdi = t168;

    // 0x140e0ece9: shr rdi, cl
    rdi = t169;

    // 0x140e0ecec: xor rdi, rax
    rdi = t170;

    // 0x140e0ecf9: mov r11, rdx
    r11 = v5801;

    // 0x140e0ecfc: xor r11, r10
    r11 = t171;

    // 0x140e0ecff: imul r11, r10
    r11 = t172;

    // 0x140e0ed03: mov rcx, r11
    rcx = v5857;

    // 0x140e0ed06: shr rcx, 0x3c
    rcx = t173;

    // 0x140e0ed0a: mov rax, r11
    rax = v5857;

    // 0x140e0ed0d: shr rax, 0x20
    rax = t174;

    // 0x140e0ed11: shr rax, cl
    rax = t175;

    // 0x140e0ed14: imul rdi, r9
    rdi = t176;

    // 0x140e0ed18: xor rax, r11
    rax = t177;

    // 0x140e0ed1b: imul rax, r10
    rax = t178;

    // 0x140e0ed1f: xor rdi, rax
    rdi = t179;

    // 0x140e0ed2c: mov r10, rdx
    r10 = v5801;

    // 0x140e0ed33: xor r10, r9
    r10 = t180;

    // 0x140e0ed36: imul r10, r9
    r10 = t181;

    // 0x140e0ed3a: mov rcx, r10
    rcx = v5930;

    // 0x140e0ed3d: shr rcx, 0x3c
    rcx = t182;

    // 0x140e0ed41: mov r11, r10
    r11 = v5930;

    // 0x140e0ed44: shr r11, 0x20
    r11 = t183;

    // 0x140e0ed48: shr r11, cl
    r11 = t184;

    // 0x140e0ed55: xor rcx, rdi
    rcx = t185;

    // 0x140e0ed58: xor r11, r10
    r11 = t186;

    // 0x140e0ed5b: imul r11, r9
    r11 = t187;

    // 0x140e0ed5f: xor r11, rax
    r11 = t188;

    // 0x140e0ed73: xor r9, r11
    r9 = t189;

    // 0x140e0ed76: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5716;

    // 0x140e0ed87: or r9, rcx
    r9 = t190;

    // 0x140e0ed8a: sete dil
    rdi = t191;

    // 0x140e0ed98: mov r10, rdx
    r10 = v5801;

    // 0x140e0ed9b: xor r10, r9
    r10 = t192;

    // 0x140e0ed9e: imul r10, r9
    r10 = t193;

    // 0x140e0eda2: mov rcx, r10
    rcx = v6056;

    // 0x140e0eda5: shr rcx, 0x3c
    rcx = t194;

    // 0x140e0eda9: mov r11, r10
    r11 = v6056;

    // 0x140e0edac: shr r11, 0x20
    r11 = t195;

    // 0x140e0edb0: shr r11, cl
    r11 = t196;

    // 0x140e0edb3: xor r11, r10
    r11 = t197;

    // 0x140e0edb6: imul r11, r9
    r11 = t198;

    // 0x140e0edba: xor r11, rax
    r11 = t199;

    // 0x140e0edcf: sete al
    rax = t200;

    // 0x140e0edd2: and eax, edi
    rax = t201;

    // 0x140e0edeb: imul rbx, rax
    rbx = t202;

    // 0x140e0edef: add rcx, rbx
    rcx = t203;

    // 0x140e0edf2: mov rax, rcx
    rax = v6166;

    // 0x140e0edfa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3114;

    // 0x140e0ee01: mov r10, rdx
    r10 = v6178;

    // 0x140e0ee07: mov rbx, rdx
    rbx = v6178;

    // 0x140e0ee0a: mov r13, rdx
    r13 = v6178;

    // 0x140e0ee1b: mov r8, r9
    r8 = v6207;

    // 0x140e0ee29: add r8, rsi
    r8 = v6220;

    // 0x140e0ee33: mov rcx, r11
    rcx = v6232;

    // 0x140e0ee3a: add rcx, r8
    rcx = v6224;

    // 0x140e0ee4a: add r12, r12
    r12 = v6255;

    // 0x140e0ee57: add rdx, rcx
    rdx = v6270;

    // 0x140e0ee5a: mov rdi, rdx
    rdi = v6272;

    // 0x140e0ee5d: sub rdx, r12
    rdx = v6272;

    // 0x140e0ee74: mov r10, r13
    r10 = v6191;

    // 0x140e0eeae: mov r11, rcx
    r11 = v6245;

    // 0x140e0eeb7: mov r12, r9
    r12 = v6377;

    // 0x140e0ef03: mov r9, qword ptr [rbp - 0x40]
    r9 = v2796;

    // 0x140e0ef10: mov r15, r12
    r15 = v6519;

    // 0x140e0ef31: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2956;

    // 0x140e0ef35: xor rsi, rdx
    rsi = t204;

    // 0x140e0ef38: imul rsi, rdx
    rsi = t205;

    // 0x140e0ef3c: mov rcx, rsi
    rcx = v6587;

    // 0x140e0ef3f: shr rcx, 0x3c
    rcx = t206;

    // 0x140e0ef43: mov rdi, rsi
    rdi = v6587;

    // 0x140e0ef46: shr rdi, 0x20
    rdi = t207;

    // 0x140e0ef4a: shr rdi, cl
    rdi = t208;

    // 0x140e0ef4d: xor rdi, rsi
    rdi = t209;

    // 0x140e0ef50: imul rdi, rdx
    rdi = t210;

    // 0x140e0ef54: xor rdi, qword ptr [rbp - 0x28]
    rdi = t211;

    // 0x140e0ef69: add rcx, rdi
    rcx = t212;

    // 0x140e0ef6c: imul rcx, qword ptr [rbp - 0x48]
    rcx = t213;

    // 0x140e0ef71: mov rdx, rdi
    rdx = v6627;

    // 0x140e0ef74: sub rdx, rcx
    rdx = t214;

    // 0x140e0ef81: add r14, rdx
    r14 = t215;

    // 0x140e0ef84: imul r14, qword ptr [rbp - 0x38]
    r14 = t216;

    // 0x140e0ef89: add r14, rcx
    r14 = t217;

    // 0x140e0ef96: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4642;

    // 0x140e0ef9a: mov r8, rbx
    r8 = v6693;

    // 0x140e0ef9d: xor r8, rsi
    r8 = t218;

    // 0x140e0efa0: imul r8, rsi
    r8 = t219;

    // 0x140e0efa4: mov rcx, r8
    rcx = v6704;

    // 0x140e0efa7: shr rcx, 0x3c
    rcx = t220;

    // 0x140e0efab: mov rdi, r8
    rdi = v6704;

    // 0x140e0efae: shr rdi, 0x20
    rdi = t221;

    // 0x140e0efb2: shr rdi, cl
    rdi = t222;

    // 0x140e0efbf: mov r11, rbx
    r11 = v6693;

    // 0x140e0efc2: xor r11, r10
    r11 = t223;

    // 0x140e0efc5: imul r11, r10
    r11 = t224;

    // 0x140e0efc9: mov rcx, r11
    rcx = v6744;

    // 0x140e0efcc: shr rcx, 0x3c
    rcx = t225;

    // 0x140e0efd0: mov rdx, r11
    rdx = v6744;

    // 0x140e0efd3: shr rdx, 0x20
    rdx = t226;

    // 0x140e0efd7: shr rdx, cl
    rdx = t227;

    // 0x140e0efda: xor rdi, r8
    rdi = t228;

    // 0x140e0efdd: imul rdi, rsi
    rdi = t229;

    // 0x140e0efe1: xor rdx, r11
    rdx = t230;

    // 0x140e0efe4: imul rdx, r10
    rdx = t231;

    // 0x140e0efe8: xor rdi, rdx
    rdi = t232;

    // 0x140e0eff5: xor rsi, rdi
    rsi = t233;

    // 0x140e0f002: mov r8, rbx
    r8 = v6693;

    // 0x140e0f005: xor r8, rdi
    r8 = t234;

    // 0x140e0f008: imul r8, rdi
    r8 = t235;

    // 0x140e0f00c: mov rcx, r8
    rcx = v6822;

    // 0x140e0f00f: shr rcx, 0x3c
    rcx = t236;

    // 0x140e0f013: mov r10, r8
    r10 = v6822;

    // 0x140e0f016: shr r10, 0x20
    r10 = t237;

    // 0x140e0f01a: shr r10, cl
    r10 = t238;

    // 0x140e0f01d: xor r10, r8
    r10 = t239;

    // 0x140e0f020: imul r10, rdi
    r10 = t240;

    // 0x140e0f024: xor r10, rdx
    r10 = t241;

    // 0x140e0f031: xor rdi, r10
    rdi = t242;

    // 0x140e0f03e: mov r10, rbx
    r10 = v6693;

    // 0x140e0f041: xor r10, r8
    r10 = t243;

    // 0x140e0f044: imul r10, r8
    r10 = t244;

    // 0x140e0f048: mov rcx, r10
    rcx = v6889;

    // 0x140e0f04b: shr rcx, 0x3c
    rcx = t245;

    // 0x140e0f04f: mov r11, r10
    r11 = v6889;

    // 0x140e0f052: shr r11, 0x20
    r11 = t246;

    // 0x140e0f056: shr r11, cl
    r11 = t247;

    // 0x140e0f059: or rdi, rsi
    rdi = t248;

    // 0x140e0f05c: xor r11, r10
    r11 = t249;

    // 0x140e0f05f: imul r11, r8
    r11 = t250;

    // 0x140e0f063: xor r11, rdx
    r11 = t251;

    // 0x140e0f070: xor rcx, r11
    rcx = t252;

    // 0x140e0f073: mov r12, qword ptr [rbp - 0x50]
    r12 = v5452;

    // 0x140e0f07b: add rax, r15
    rax = v6553;

    // 0x140e0f088: mov r13, r9
    r13 = v6528;

    // 0x140e0f08b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2886;

    // 0x140e0f0a0: sub r15, r14
    r15 = t253;

    // 0x140e0f0a3: imul r15, rax
    r15 = v7003;

    // 0x140e0f0a9: or rcx, rdi
    rcx = t254;

    // 0x140e0f0ac: sete sil
    rsi = t255;

    // 0x140e0f0b0: mov rax, rsi
    rax = v7029;

    // 0x140e0f0bd: xor rbx, rsi
    rbx = t256;

    // 0x140e0f0c0: imul rbx, rsi
    rbx = t257;

    // 0x140e0f0c4: mov rcx, rbx
    rcx = v7042;

    // 0x140e0f0c7: shr rcx, 0x3c
    rcx = t258;

    // 0x140e0f0cb: mov r10, rbx
    r10 = v7042;

    // 0x140e0f0ce: shr r10, 0x20
    r10 = t259;

    // 0x140e0f0d2: shr r10, cl
    r10 = t260;

    // 0x140e0f0d5: and eax, r8d
    rax = t261;

    // 0x140e0f0dc: xor r10, rbx
    r10 = t262;

    // 0x140e0f0df: imul r10, rsi
    r10 = t263;

    // 0x140e0f0e3: xor r10, rdx
    r10 = t264;

    // 0x140e0f0ed: mov rcx, r10
    rcx = v7101;

    // 0x140e0f0f0: sub rcx, r14
    rcx = t265;

    // 0x140e0f0f3: sub rcx, r15
    rcx = t266;

    // 0x140e0f100: add r10, rcx
    r10 = t267;

    // 0x140e0f103: imul r10, rax
    r10 = t268;

    // 0x140e0f107: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4603;

    // 0x140e0f10b: lea r11, [r14 + rcx]
    r11 = t269;

    // 0x140e0f10f: lea rcx, [r15 + r10]
    rcx = t270;

    // 0x140e0f113: add r11, rcx
    r11 = t271;

    // 0x140e0f116: add rcx, r14
    rcx = t272;

    // 0x140e0f123: sub r9, rcx
    r9 = t273;

    // 0x140e0f130: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5801;

    // 0x140e0f134: xor rsi, rdx
    rsi = t274;

    // 0x140e0f137: imul rsi, rdx
    rsi = t275;

    // 0x140e0f13b: mov rcx, rsi
    rcx = v7194;

    // 0x140e0f13e: shr rcx, 0x3c
    rcx = t276;

    // 0x140e0f142: mov rdi, rsi
    rdi = v7194;

    // 0x140e0f145: shr rdi, 0x20
    rdi = t277;

    // 0x140e0f149: shr rdi, cl
    rdi = t278;

    // 0x140e0f14c: xor rdi, rsi
    rdi = t279;

    // 0x140e0f14f: imul rdi, rdx
    rdi = t280;

    // 0x140e0f153: xor rdi, qword ptr [rbp - 0x88]
    rdi = t281;

    // 0x140e0f172: mov rdx, rdi
    rdx = v7234;

    // 0x140e0f175: sub rdx, r14
    rdx = t282;

    // 0x140e0f178: sub rdx, r15
    rdx = t283;

    // 0x140e0f17b: sub rdx, r10
    rdx = t284;

    // 0x140e0f17e: sub rdx, r9
    rdx = v7296;

    // 0x140e0f18b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4629;

    // 0x140e0f18f: mov rax, r8
    rax = v7314;

    // 0x140e0f192: xor rax, rbx
    rax = t285;

    // 0x140e0f195: imul rax, rbx
    rax = t286;

    // 0x140e0f199: mov rcx, rax
    rcx = v7325;

    // 0x140e0f19c: shr rcx, 0x3c
    rcx = t287;

    // 0x140e0f1a0: mov rsi, rax
    rsi = v7325;

    // 0x140e0f1a3: shr rsi, 0x20
    rsi = t288;

    // 0x140e0f1a7: shr rsi, cl
    rsi = t289;

    // 0x140e0f1b4: add rdi, rdx
    rdi = t290;

    // 0x140e0f1b7: xor rsi, rax
    rsi = t291;

    // 0x140e0f1ba: imul rsi, rbx
    rsi = t292;

    // 0x140e0f1c8: mov rbx, r8
    rbx = v7314;

    // 0x140e0f1cb: mov r13, r8
    r13 = v7314;

    // 0x140e0f1ce: xor rbx, rax
    rbx = t293;

    // 0x140e0f1d1: imul rbx, rax
    rbx = t294;

    // 0x140e0f1d5: mov rcx, rbx
    rcx = v7388;

    // 0x140e0f1d8: shr rcx, 0x3c
    rcx = t295;

    // 0x140e0f1dc: mov rdx, rbx
    rdx = v7388;

    // 0x140e0f1df: shr rdx, 0x20
    rdx = t296;

    // 0x140e0f1e3: shr rdx, cl
    rdx = t297;

    // 0x140e0f1e6: xor rdx, rbx
    rdx = t298;

    // 0x140e0f1e9: imul rdx, rax
    rdx = t299;

    // 0x140e0f1ed: xor rsi, rdx
    rsi = t300;

    // 0x140e0f1fa: mov rax, r13
    rax = v7379;

    // 0x140e0f1fd: xor rax, r8
    rax = t301;

    // 0x140e0f200: imul rax, r8
    rax = t302;

    // 0x140e0f204: mov rcx, rax
    rcx = v7446;

    // 0x140e0f207: shr rcx, 0x3c
    rcx = t303;

    // 0x140e0f20b: mov rbx, rax
    rbx = v7446;

    // 0x140e0f20e: shr rbx, 0x20
    rbx = t304;

    // 0x140e0f212: shr rbx, cl
    rbx = t305;

    // 0x140e0f21f: xor rcx, rsi
    rcx = t306;

    // 0x140e0f222: xor rbx, rax
    rbx = t307;

    // 0x140e0f225: imul rbx, r8
    rbx = t308;

    // 0x140e0f229: xor rbx, rdx
    rbx = t309;

    // 0x140e0f236: xor rax, rbx
    rax = t310;

    // 0x140e0f239: or rax, rcx
    rax = t311;

    // 0x140e0f246: mov r8, r13
    r8 = v7379;

    // 0x140e0f249: xor r8, rsi
    r8 = t312;

    // 0x140e0f24c: imul r8, rsi
    r8 = t313;

    // 0x140e0f250: mov rcx, r8
    rcx = v7529;

    // 0x140e0f253: shr rcx, 0x3c
    rcx = t314;

    // 0x140e0f257: mov rbx, r8
    rbx = v7529;

    // 0x140e0f25a: shr rbx, 0x20
    rbx = t315;

    // 0x140e0f25e: shr rbx, cl
    rbx = t316;

    // 0x140e0f261: xor rbx, r8
    rbx = t317;

    // 0x140e0f264: imul rbx, rsi
    rbx = t318;

    // 0x140e0f268: xor rbx, rdx
    rbx = t319;

    // 0x140e0f275: xor rcx, rbx
    rcx = t320;

    // 0x140e0f278: add r11, r9
    r11 = v7157;

    // 0x140e0f27b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6118;

    // 0x140e0f27f: mov r8, r12
    r8 = v6952;

    // 0x140e0f289: mov r12, rsi
    r12 = v7597;

    // 0x140e0f28c: add r11, rdi
    r11 = v7585;

    // 0x140e0f28f: or rcx, rax
    rcx = t321;

    // 0x140e0f297: sete al
    rax = t322;

    // 0x140e0f29d: mov rbx, rax
    rbx = v7629;

    // 0x140e0f2aa: mov rsi, r13
    rsi = v7379;

    // 0x140e0f2ad: xor rsi, rax
    rsi = t323;

    // 0x140e0f2b0: imul rsi, rax
    rsi = t324;

    // 0x140e0f2b4: mov rcx, rsi
    rcx = v7649;

    // 0x140e0f2b7: shr rcx, 0x3c
    rcx = t325;

    // 0x140e0f2bb: mov r8, rsi
    r8 = v7649;

    // 0x140e0f2be: shr r8, 0x20
    r8 = t326;

    // 0x140e0f2c2: shr r8, cl
    r8 = t327;

    // 0x140e0f2c5: xor r8, rsi
    r8 = t328;

    // 0x140e0f2c8: imul r8, rax
    r8 = t329;

    // 0x140e0f2cc: xor r8, rdx
    r8 = t330;

    // 0x140e0f2d6: mov rax, r8
    rax = v7689;

    // 0x140e0f2d9: sub rax, r14
    rax = t331;

    // 0x140e0f2dc: sub rax, r15
    rax = t332;

    // 0x140e0f2df: sub rax, r10
    rax = t333;

    // 0x140e0f2e2: sub rax, r9
    rax = v7725;

    // 0x140e0f2e5: sub rax, rdi
    rax = v7733;

    // 0x140e0f2f2: add r13, rax
    r13 = t334;

    // 0x140e0f2f9: mov r14, rbx
    r14 = v7636;

    // 0x140e0f2fc: add r13, r11
    r13 = v7610;

    // 0x140e0f30d: imul rax, qword ptr [rbp - 0x100]
    rax = t335;

    // 0x140e0f315: add rax, qword ptr [rbp - 0x68]
    rax = t336;

    // 0x140e0f323: mov r10, qword ptr [rbp - 0x58]
    r10 = v4642;

    // 0x140e0f327: mov rsi, r10
    rsi = v7800;

    // 0x140e0f32a: and rsi, rdx
    rsi = t337;

    // 0x140e0f32d: add rsi, rsi
    rsi = t338;

    // 0x140e0f330: add rdx, r10
    rdx = t339;

    // 0x140e0f333: mov rcx, rdx
    rcx = v7819;

    // 0x140e0f336: sub rdx, rsi
    rdx = t340;

    // 0x140e0f343: mov r8, r10
    r8 = v7800;

    // 0x140e0f346: and r8, rsi
    r8 = t341;

    // 0x140e0f349: and rcx, rsi
    rcx = t342;

    // 0x140e0f34c: and rdx, rsi
    rdx = t343;

    // 0x140e0f34f: mov r9, qword ptr [rbp - 0x108]
    r9 = v4976;

    // 0x140e0f356: mov r15, qword ptr [rbp - 0x28]
    r15 = v6983;

    // 0x140e0f35a: imul r9, r15
    r9 = v7862;

    // 0x140e0f35e: mov r11, qword ptr [rbp - 0x110]
    r11 = v4936;

    // 0x140e0f365: sub r11, r9
    r11 = t344;

    // 0x140e0f368: mov rsi, r11
    rsi = v7872;

    // 0x140e0f36b: imul rsi, qword ptr [rbp - 0x10]
    rsi = t345;

    // 0x140e0f370: mov rdi, r10
    rdi = v7800;

    // 0x140e0f373: shr rdi, 0x23
    rdi = t346;

    // 0x140e0f377: shr r10, 0x22
    r10 = t347;

    // 0x140e0f37b: and r10d, 0xda40034
    r10 = t348;

    // 0x140e0f387: seta bl
    rbx = t349;

    // 0x140e0f38a: or ebx, r10d
    rbx = t350;

    // 0x140e0f390: adc edi, 0
    rdi = t351;

    // 0x140e0f393: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6010;

    // 0x140e0f39a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6353;

    // 0x140e0f3a1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6958;

    // 0x140e0f3ac: sub edi, ebx
    rdi = t352;

    // 0x140e0f3ae: add edi, 0x16d2001a
    rdi = t353;

    // 0x140e0f3b4: shl rdi, 0x23
    rdi = t354;

    // 0x140e0f3b8: or rdi, rdx
    rdi = t355;

    // 0x140e0f3c5: imul rcx, rdi
    rcx = t356;

    // 0x140e0f3c9: mov r8, qword ptr [rbp - 0x120]
    r8 = v4957;

    // 0x140e0f3d0: lea rdx, [r8 + rdi]
    rdx = t357;

    // 0x140e0f3d4: add rcx, r8
    rcx = t358;

    // 0x140e0f3d7: sub rdx, r9
    rdx = t359;

    // 0x140e0f3da: sub rdx, rsi
    rdx = t360;

    // 0x140e0f3dd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7261;

    // 0x140e0f3e5: sub rcx, r9
    rcx = t361;

    // 0x140e0f3e8: sub rcx, rsi
    rcx = t362;

    // 0x140e0f3eb: add rsi, rdx
    rsi = v7882;

    // 0x140e0f3ee: sub rcx, rdx
    rcx = v8049;

    // 0x140e0f3f1: add rax, qword ptr [rbp - 0x130]
    rax = t363;

    // 0x140e0f3f8: add rax, r9
    rax = t364;

    // 0x140e0f3fb: mov rdx, r11
    rdx = v7872;

    // 0x140e0f3fe: sub rdx, rsi
    rdx = t365;

    // 0x140e0f401: add rax, rsi
    rax = t366;

    // 0x140e0f404: mov rbx, r12
    rbx = v7608;

    // 0x140e0f40b: sub rcx, rdx
    rcx = v8065;

    // 0x140e0f40e: add rax, rdx
    rax = v8099;

    // 0x140e0f411: mov r11, r14
    r11 = v7763;

    // 0x140e0f418: add rax, rcx
    rax = v8121;

    // 0x140e0f41b: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140e0f429: mov rax, qword ptr [rbp - 0x48]
    rax = v4459;

    // 0x140e0f42d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v2792;

    // 0x140e0f434: imul rax, rsi
    rax = t367;

    // 0x140e0f442: imul rdx, rax
    rdx = t368;

    // 0x140e0f446: add rdx, rsi
    rdx = t369;

    // 0x140e0f453: imul rcx, rsi
    rcx = t370;

    // 0x140e0f464: imul rsi, rax
    rsi = t371;

    // 0x140e0f468: add rcx, rsi
    rcx = t372;

    // 0x140e0f46b: mov rax, rsi
    rax = v8204;

    // 0x140e0f46e: imul rcx, qword ptr [rbp - 0x38]
    rcx = t373;

    // 0x140e0f473: add rdx, rcx
    rdx = t374;

    // 0x140e0f476: sub rax, rcx
    rax = t375;

    // 0x140e0f479: mov r13, r15
    r13 = v7864;

    // 0x140e0f47c: or r13, rdi
    r13 = v8238;

    // 0x140e0f47f: mov r12, rdi
    r12 = v8035;

    // 0x140e0f482: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7072;

    // 0x140e0f486: or r13, rcx
    r13 = t376;

    // 0x140e0f489: mov rsi, r13
    rsi = v8251;

    // 0x140e0f48c: or rsi, r11
    rsi = v8258;

    // 0x140e0f496: mov rdi, rsi
    rdi = v8260;

    // 0x140e0f499: or rdi, rbx
    rdi = v8278;

    // 0x140e0f4a0: imul rax, rdi
    rax = t377;

    // 0x140e0f4a4: add rax, rdx
    rax = t378;

    // 0x140e0f4d3: mov r9, qword ptr [rbp - 0x180]
    r9 = v3385;

    // 0x140e0f4dd: or r15, rcx
    r15 = t379;

    // 0x140e0f4e0: or r15, qword ptr [rbp - 0x128]
    r15 = t380;

    // 0x140e0f4f1: mov rax, qword ptr [rbp - 0x148]
    rax = v4616;

    // 0x140e0f503: mov rax, qword ptr [rbp - 0x20]
    rax = v4831;

    // 0x140e0f507: xor al, 1
    rax = t381;

    // 0x140e0f509: movzx eax, al
    rax = t382;

    // 0x140e0f50c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3425;

    // 0x140e0f513: or r15, rdi
    r15 = t383;

    // 0x140e0f516: or r15, r9
    r15 = v8413;

    // 0x140e0f519: or r15, rax
    r15 = t384;

    // 0x140e0f51c: imul r8, r15
    r8 = t385;

    // 0x140e0f520: sub rcx, r8
    rcx = t386;

    // 0x140e0f523: add r8, rdx
    r8 = t387;

    // 0x140e0f530: add rdx, r8
    rdx = t388;

    // 0x140e0f533: or r11, r12
    r11 = v8247;

    // 0x140e0f53a: or r11, rbx
    r11 = v8107;

    // 0x140e0f545: add rdx, rcx
    rdx = v8456;

    // 0x140e0f54c: mov r12, r14
    r12 = v8143;

    // 0x140e0f54f: or rsi, qword ptr [rbp - 0xb0]
    rsi = t389;

    // 0x140e0f556: or rsi, r9
    rsi = v8525;

    // 0x140e0f559: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3462;

    // 0x140e0f560: or rcx, rdi
    rcx = t390;

    // 0x140e0f563: or rcx, rsi
    rcx = t391;

    // 0x140e0f566: or rcx, rax
    rcx = t392;

    // 0x140e0f569: or rcx, rbx
    rcx = v8555;

    // 0x140e0f576: imul rax, rcx
    rax = t393;

    // 0x140e0f584: add rdi, rax
    rdi = t394;

    // 0x140e0f587: imul rdi, qword ptr [rbp - 0x60]
    rdi = t395;

    // 0x140e0f58c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5577;

    // 0x140e0f593: xor dl, 0xe7
    rdx = t396;

    // 0x140e0f596: add dl, 0x97
    rdx = t397;

    // 0x140e0f599: mov rax, qword ptr [rbp - 0x138]
    rax = v4995;

    // 0x140e0f5a0: lea r9d, [rdx + rax]
    r9 = t398;

    // 0x140e0f5a4: and al, dl
    rax = t84;

    // 0x140e0f5a6: add al, al
    rax = t84;

    // 0x140e0f5a8: mov rcx, rax
    rcx = v8618;

    // 0x140e0f5ab: mov eax, r9d
    rax = t398;

    // 0x140e0f5ae: sub r9b, cl
    r9 = t399;

    // 0x140e0f5b1: mov r8d, edx
    r8 = t400;

    // 0x140e0f5b4: shr r8b, 2
    r8 = t401;

    // 0x140e0f5b8: and r8b, byte ptr [rbp - 1]
    r8 = t402;

    // 0x140e0f5bc: mov ecx, edx
    rcx = t403;

    // 0x140e0f5be: and cl, 7
    rcx = t404;

    // 0x140e0f5c1: and al, 7
    rax = t405;

    // 0x140e0f5c3: mov esi, edx
    rsi = t406;

    // 0x140e0f5c5: shr sil, 3
    rsi = t407;

    // 0x140e0f5c9: mov ebx, esi
    rbx = t408;

    // 0x140e0f5cb: and bl, 7
    rbx = t409;

    // 0x140e0f5d2: add sil, r11b
    rsi = t407;

    // 0x140e0f5d7: seta r10b
    r10 = t410;

    // 0x140e0f5db: and r9b, 7
    r9 = t411;

    // 0x140e0f5e6: add sil, r10b
    rsi = t412;

    // 0x140e0f5e9: mov eax, esi
    rax = t413;

    // 0x140e0f5eb: sub sil, r8b
    rsi = t412;

    // 0x140e0f5ee: sub sil, r14b
    rsi = t412;

    // 0x140e0f5f1: mov ecx, esi
    rcx = t414;

    // 0x140e0f5f3: shl sil, 3
    rsi = t415;

    // 0x140e0f5f7: or sil, r9b
    rsi = t416;

    // 0x140e0f5fa: mov r9d, edx
    r9 = t417;

    // 0x140e0f5fd: shr dl, 5
    rdx = t418;

    // 0x140e0f600: and dl, byte ptr [rbp - 3]
    rdx = t419;

    // 0x140e0f603: and al, 7
    rax = t420;

    // 0x140e0f605: and cl, 7
    rcx = t421;

    // 0x140e0f608: shr r9b, 6
    r9 = t422;

    // 0x140e0f60e: seta bl
    rbx = t423;

    // 0x140e0f619: mov r11, qword ptr [rbp - 0x40]
    r11 = v2796;

    // 0x140e0f620: add dil, r10b
    rdi = t424;

    // 0x140e0f623: and dil, 7
    rdi = t425;

    // 0x140e0f62b: sete dil
    rdi = t426;

    // 0x140e0f62f: and dil, r10b
    rdi = t427;

    // 0x140e0f632: or dil, bl
    rdi = t428;

    // 0x140e0f637: seta al
    rax = t429;

    // 0x140e0f63a: add r8b, r11b
    r8 = t430;

    // 0x140e0f63d: add r8b, r14b
    r8 = t430;

    // 0x140e0f640: not r8b
    r8 = t431;

    // 0x140e0f647: sete cl
    rcx = t432;

    // 0x140e0f64a: and cl, r14b
    rcx = t432;

    // 0x140e0f64d: or cl, al
    rcx = t432;

    // 0x140e0f64f: add cl, dl
    rcx = t432;

    // 0x140e0f651: add r9b, byte ptr [rbp - 4]
    r9 = t422;

    // 0x140e0f655: add r9b, dil
    r9 = t433;

    // 0x140e0f658: sub r9b, cl
    r9 = t433;

    // 0x140e0f65b: shl r9b, 6
    r9 = t434;

    // 0x140e0f65f: and sil, 0x3f
    rsi = t435;

    // 0x140e0f663: or sil, r9b
    rsi = t436;

    // 0x140e0f666: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4670;

    // 0x140e0f66d: mov rax, rdi
    rax = v8987;

    // 0x140e0f670: and rax, 0xffffffffffffff00
    rax = t437;

    // 0x140e0f676: movzx ecx, sil
    rcx = t438;

    // 0x140e0f67a: or rcx, rax
    rcx = t439;

    // 0x140e0f687: imul rdx, rcx
    rdx = t440;

    // 0x140e0f695: imul rax, rcx
    rax = t441;

    // 0x140e0f699: sub rdx, rdi
    rdx = t442;

    // 0x140e0f69c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4459;

    // 0x140e0f6a0: imul rdx, r9
    rdx = t443;

    // 0x140e0f6a4: sub rax, rdi
    rax = t444;

    // 0x140e0f6a7: sub rax, rdx
    rax = t445;

    // 0x140e0f6aa: mov r10, qword ptr [rbp - 0x38]
    r10 = v4866;

    // 0x140e0f6ae: imul rax, r10
    rax = t446;

    // 0x140e0f6b2: add rax, rdx
    rax = t447;

    // 0x140e0f6bf: imul rcx, rdi
    rcx = t448;

    // 0x140e0f6c3: lea rdx, [rax + rdi]
    rdx = t449;

    // 0x140e0f6c7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8107;

    // 0x140e0f6cb: or r13, rdi
    r13 = v8251;

    // 0x140e0f6ce: sub rcx, rax
    rcx = t450;

    // 0x140e0f6d1: neg rax
    rax = t451;

    // 0x140e0f6d4: imul rax, r13
    rax = t452;

    // 0x140e0f6d8: add rdx, rax
    rdx = t453;

    // 0x140e0f6db: sub rcx, rax
    rcx = t454;

    // 0x140e0f6de: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8129;

    // 0x140e0f6e9: add rcx, rdx
    rcx = v9102;

    // 0x140e0f6ec: mov r11, r12
    r11 = v8523;

    // 0x140e0f6f7: mov rax, qword ptr [rbp - 0x188]
    rax = v4222;

    // 0x140e0f6fe: shl rax, 0x17
    rax = t455;

    // 0x140e0f702: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4177;

    // 0x140e0f709: or rcx, rax
    rcx = t456;

    // 0x140e0f716: and rax, rcx
    rax = t457;

    // 0x140e0f719: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4297;

    // 0x140e0f720: shl rcx, 0x2e
    rcx = t458;

    // 0x140e0f724: or rax, rcx
    rax = t459;

    // 0x140e0f731: imul rsi, rax
    rsi = t460;

    // 0x140e0f735: mov rax, qword ptr [rbp - 0xa0]
    rax = v3114;

    // 0x140e0f73c: sub rsi, rax
    rsi = v9190;

    // 0x140e0f73f: imul rsi, r9
    rsi = t461;

    // 0x140e0f751: sub r8, rsi
    r8 = t462;

    // 0x140e0f754: imul r8, r10
    r8 = t463;

    // 0x140e0f758: mov r12, r10
    r12 = v9051;

    // 0x140e0f75b: lea r13, [rsi + rax]
    r13 = v9204;

    // 0x140e0f75f: add rsi, r8
    rsi = t464;

    // 0x140e0f762: neg rsi
    rsi = t465;

    // 0x140e0f765: mov rcx, rsi
    rcx = v9238;

    // 0x140e0f768: sub rcx, rax
    rcx = v9246;

    // 0x140e0f76b: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6519;

    // 0x140e0f772: add rbx, rcx
    rbx = t466;

    // 0x140e0f77f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5801;

    // 0x140e0f783: imul rax, rdx
    rax = t467;

    // 0x140e0f787: add rdx, rcx
    rdx = t468;

    // 0x140e0f78a: add rax, rcx
    rax = t469;

    // 0x140e0f78d: mov rcx, rbx
    rcx = v9258;

    // 0x140e0f790: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9290;

    // 0x140e0f795: sub rsi, rcx
    rsi = t470;

    // 0x140e0f798: mov rbx, rcx
    rbx = v9292;

    // 0x140e0f79b: mov rcx, rsi
    rcx = v9296;

    // 0x140e0f79e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7072;

    // 0x140e0f7a2: imul rcx, r10
    rcx = t471;

    // 0x140e0f7a6: sub rdx, rbx
    rdx = t472;

    // 0x140e0f7a9: sub rdx, rcx
    rdx = t473;

    // 0x140e0f7b1: sub rax, rbx
    rax = t474;

    // 0x140e0f7b4: sub rax, rcx
    rax = t475;

    // 0x140e0f7b7: add rcx, rdx
    rcx = v9310;

    // 0x140e0f7ba: sub rax, rdx
    rax = v9342;

    // 0x140e0f7bd: add r8, r13
    r8 = t476;

    // 0x140e0f7c0: add r8, rbx
    r8 = t477;

    // 0x140e0f7c3: sub rsi, rcx
    rsi = t478;

    // 0x140e0f7c6: add r8, rcx
    r8 = t479;

    // 0x140e0f7cd: mov r13, rdi
    r13 = v9073;

    // 0x140e0f7d0: sub rax, rsi
    rax = v9358;

    // 0x140e0f7d3: add r8, rsi
    r8 = v9390;

    // 0x140e0f7da: add r8, rax
    r8 = v9412;

    // 0x140e0f7ff: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4683;

    // 0x140e0f806: lea rdx, [rcx + rdi]
    rdx = t480;

    // 0x140e0f80a: imul rdx, r15
    rdx = t481;

    // 0x140e0f818: imul rsi, rdi
    rsi = t482;

    // 0x140e0f81c: add rsi, rcx
    rsi = t483;

    // 0x140e0f81f: sub rsi, rdx
    rsi = t484;

    // 0x140e0f827: add rdx, rax
    rdx = t485;

    // 0x140e0f834: add rax, rdx
    rax = t486;

    // 0x140e0f837: add rax, rsi
    rax = v9506;

    // 0x140e0f84b: imul rax, qword ptr [rbp - 0x150]
    rax = t487;

    // 0x140e0f85d: imul rcx, qword ptr [rbp - 0x158]
    rcx = t488;

    // 0x140e0f86f: mov rdi, qword ptr [rbp - 0x198]
    rdi = v2794;

    // 0x140e0f876: imul rdx, rdi
    rdx = t489;

    // 0x140e0f87a: add rcx, rdx
    rcx = t490;

    // 0x140e0f87d: sub rax, rdi
    rax = t491;

    // 0x140e0f88a: add rax, rdx
    rax = t492;

    // 0x140e0f88d: imul rax, r9
    rax = t493;

    // 0x140e0f891: sub rcx, rax
    rcx = t494;

    // 0x140e0f89e: add rsi, rcx
    rsi = t495;

    // 0x140e0f8a1: imul rsi, r12
    rsi = t496;

    // 0x140e0f8a5: add rsi, rax
    rsi = t497;

    // 0x140e0f8a8: sub rdx, rsi
    rdx = t498;

    // 0x140e0f8ab: imul rdx, qword ptr [rbp - 0x68]
    rdx = t499;

    // 0x140e0f8b0: add rsi, rdi
    rsi = t500;

    // 0x140e0f8bd: add rax, rsi
    rax = t501;

    // 0x140e0f8c0: add rax, rdx
    rax = t502;

    // 0x140e0f8d4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6627;

    // 0x140e0f8db: add rax, rcx
    rax = t503;

    // 0x140e0f8de: imul rax, r9
    rax = t504;

    // 0x140e0f8e2: sub rcx, rax
    rcx = t505;

    // 0x140e0f8ef: add rdx, rcx
    rdx = t506;

    // 0x140e0f8f2: imul rdx, r12
    rdx = t507;

    // 0x140e0f8f6: lea rsi, [rax + rdx]
    rsi = t508;

    // 0x140e0f8fa: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7101;

    // 0x140e0f901: sub rdi, rsi
    rdi = t509;

    // 0x140e0f90e: add rcx, rdi
    rcx = t510;

    // 0x140e0f911: mov r15, r10
    r15 = v9308;

    // 0x140e0f914: imul rcx, r10
    rcx = t511;

    // 0x140e0f918: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7234;

    // 0x140e0f91f: sub rdi, rsi
    rdi = t512;

    // 0x140e0f922: sub rdi, rcx
    rdi = t513;

    // 0x140e0f925: mov r10, rdi
    r10 = v9738;

    // 0x140e0f932: add rdi, r10
    rdi = t514;

    // 0x140e0f935: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7689;

    // 0x140e0f93c: sub rbx, rsi
    rbx = t515;

    // 0x140e0f943: sub rbx, rcx
    rbx = t516;

    // 0x140e0f946: sub rbx, rdi
    rbx = v9772;

    // 0x140e0f953: add rsi, rbx
    rsi = t517;

    // 0x140e0f956: add rax, qword ptr [rbp - 0x80]
    rax = t518;

    // 0x140e0f95a: add rax, rdx
    rax = t519;

    // 0x140e0f95d: add rax, rcx
    rax = t520;

    // 0x140e0f960: add rax, rdi
    rax = v9814;

    // 0x140e0f96d: add rcx, rax
    rcx = t521;

    // 0x140e0f974: add rcx, rsi
    rcx = v9832;

    // 0x140e0f988: imul rax, r9
    rax = t522;

    // 0x140e0f996: imul rsi, r9
    rsi = t523;

    // 0x140e0f9a4: add rdx, rsi
    rdx = t524;

    // 0x140e0f9a7: imul rdx, r12
    rdx = t525;

    // 0x140e0f9ab: sub rsi, rdx
    rsi = t526;

    // 0x140e0f9b8: add rdi, rsi
    rdi = t527;

    // 0x140e0f9bb: imul rdi, qword ptr [rbp - 0x28]
    rdi = v9899;

    // 0x140e0f9c0: sub rsi, rdi
    rsi = t528;

    // 0x140e0f9cd: add rcx, rsi
    rcx = t529;

    // 0x140e0f9d0: imul rcx, r15
    rcx = t530;

    // 0x140e0f9d4: sub rsi, rcx
    rsi = t531;

    // 0x140e0f9e1: add r8, rsi
    r8 = t532;

    // 0x140e0f9e9: sub rsi, r8
    rsi = v9933;

    // 0x140e0f9f6: add r9, rsi
    r9 = t533;

    // 0x140e0f9fd: sub rsi, r9
    rsi = v9955;

    // 0x140e0fa0a: add r10, rsi
    r10 = t534;

    // 0x140e0fa11: add rax, qword ptr [rbp - 0x78]
    rax = t535;

    // 0x140e0fa15: add rax, rdx
    rax = t536;

    // 0x140e0fa18: add rax, rdi
    rax = t537;

    // 0x140e0fa1b: add rax, rcx
    rax = t538;

    // 0x140e0fa1e: add rax, r8
    rax = v10023;

    // 0x140e0fa21: add rax, r9
    rax = v10031;

    // 0x140e0fa24: add rax, r10
    rax = v10039;

    // 0x140e0fa31: add rcx, rax
    rcx = t539;

    // 0x140e0fa34: add rcx, qword ptr [rbp - 0x50]
    rcx = t540;

    // 0x140e0fa38: mov r12, r11
    r12 = v9132;

    // 0x140e0fa42: pop rbp
    rbp = v2057;

    // 0x140447195: mov rsp, r12
    rsp = v10073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8135;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8302;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8504;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8585;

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
    r9 = v9124;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9424;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9514;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v9643;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404471a5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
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
    *(uint8_t*)0x7fff001fee77 = t548;
    *(uint8_t*)0x7fff001fee76 = t549;
    *(uint8_t*)0x7fff001fee75 = t550;
    *(uint8_t*)0x7fff001fee74 = t551;
    *(uint8_t*)0x7fff001fee73 = t552;
    *(uint8_t*)0x7fff001fee72 = t553;
    *(uint8_t*)0x7fff001fee71 = t554;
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
    *(uint8_t*)0x7fff001fee97 = t555;
    *(uint8_t*)0x7fff001fee96 = t556;
    *(uint8_t*)0x7fff001fee95 = t557;
    *(uint8_t*)0x7fff001fee94 = t558;
    *(uint8_t*)0x7fff001fee93 = t559;
    *(uint8_t*)0x7fff001fee92 = t560;
    *(uint8_t*)0x7fff001fee91 = t561;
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
    *(uint8_t*)0x7fff001feecf = t562;
    *(uint8_t*)0x7fff001feece = t563;
    *(uint8_t*)0x7fff001feecd = t564;
    *(uint8_t*)0x7fff001feecc = t565;
    *(uint8_t*)0x7fff001feecb = t566;
    *(uint8_t*)0x7fff001feeca = t567;
    *(uint8_t*)0x7fff001feec9 = t568;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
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
    *(uint8_t*)0x7fff001fef2f = t576;
    *(uint8_t*)0x7fff001fef2e = t577;
    *(uint8_t*)0x7fff001fef2d = t578;
    *(uint8_t*)0x7fff001fef2c = t579;
    *(uint8_t*)0x7fff001fef2b = t580;
    *(uint8_t*)0x7fff001fef2a = t581;
    *(uint8_t*)0x7fff001fef29 = t582;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t583;
    *(uint8_t*)0x7fff001fef3e = t584;
    *(uint8_t*)0x7fff001fef3d = t585;
    *(uint8_t*)0x7fff001fef3c = t586;
    *(uint8_t*)0x7fff001fef3b = t587;
    *(uint8_t*)0x7fff001fef3a = t588;
    *(uint8_t*)0x7fff001fef39 = t589;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t590;
    *(uint8_t*)0x7fff001fef46 = t591;
    *(uint8_t*)0x7fff001fef45 = t592;
    *(uint8_t*)0x7fff001fef44 = t593;
    *(uint8_t*)0x7fff001fef43 = t594;
    *(uint8_t*)0x7fff001fef42 = t595;
    *(uint8_t*)0x7fff001fef41 = t596;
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
    *(uint8_t*)0x7fff001fef67 = t597;
    *(uint8_t*)0x7fff001fef66 = t598;
    *(uint8_t*)0x7fff001fef65 = t599;
    *(uint8_t*)0x7fff001fef64 = t600;
    *(uint8_t*)0x7fff001fef63 = t601;
    *(uint8_t*)0x7fff001fef62 = t602;
    *(uint8_t*)0x7fff001fef61 = t603;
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
    *(uint8_t*)0x7fff001fef97 = t604;
    *(uint8_t*)0x7fff001fef96 = t605;
    *(uint8_t*)0x7fff001fef95 = t606;
    *(uint8_t*)0x7fff001fef94 = t607;
    *(uint8_t*)0x7fff001fef93 = t608;
    *(uint8_t*)0x7fff001fef92 = t609;
    *(uint8_t*)0x7fff001fef91 = t610;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t611;
    *(uint8_t*)0x7fff001fef9e = t612;
    *(uint8_t*)0x7fff001fef9d = t613;
    *(uint8_t*)0x7fff001fef9c = t614;
    *(uint8_t*)0x7fff001fef9b = t615;
    *(uint8_t*)0x7fff001fef9a = t616;
    *(uint8_t*)0x7fff001fef99 = t617;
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
    *(uint8_t*)0x7fff001fefb7 = t618;
    *(uint8_t*)0x7fff001fefb6 = t619;
    *(uint8_t*)0x7fff001fefb5 = t620;
    *(uint8_t*)0x7fff001fefb4 = t621;
    *(uint8_t*)0x7fff001fefb3 = t622;
    *(uint8_t*)0x7fff001fefb2 = t623;
    *(uint8_t*)0x7fff001fefb1 = t624;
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

    // 0x1403be93c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14157a87b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14157a88c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e0e3c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t597;
    *(uint8_t*)0x7fff001fee36 = t598;
    *(uint8_t*)0x7fff001fee35 = t599;
    *(uint8_t*)0x7fff001fee34 = t600;
    *(uint8_t*)0x7fff001fee33 = t601;
    *(uint8_t*)0x7fff001fee32 = t602;
    *(uint8_t*)0x7fff001fee31 = t603;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e0e3e6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xd0;
    *(uint8_t*)0x7fff001fedf6 = 0x15;
    *(uint8_t*)0x7fff001fedf5 = 0xea;
    *(uint8_t*)0x7fff001fedf4 = 0xcf;
    *(uint8_t*)0x7fff001fedf3 = 0xd0;
    *(uint8_t*)0x7fff001fedf2 = 0x9;
    *(uint8_t*)0x7fff001fedf1 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x140e0e3f8: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t625;
    *(uint8_t*)0x7fff001fec9e = t626;
    *(uint8_t*)0x7fff001fec9d = t627;
    *(uint8_t*)0x7fff001fec9c = t628;
    *(uint8_t*)0x7fff001fec9b = t629;
    *(uint8_t*)0x7fff001fec9a = t630;
    *(uint8_t*)0x7fff001fec99 = t631;
    *(uint64_t*)0x7fff001fec98 = v2794;

    // 0x140e0e410: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t632;
    *(uint8_t*)0x7fff001fecce = t633;
    *(uint8_t*)0x7fff001feccd = t634;
    *(uint8_t*)0x7fff001feccc = t635;
    *(uint8_t*)0x7fff001feccb = t636;
    *(uint8_t*)0x7fff001fecca = t637;
    *(uint8_t*)0x7fff001fecc9 = t638;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x140e0e41a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t639;
    *(uint8_t*)0x7fff001fedfe = t640;
    *(uint8_t*)0x7fff001fedfd = t641;
    *(uint8_t*)0x7fff001fedfc = t642;
    *(uint8_t*)0x7fff001fedfb = t643;
    *(uint8_t*)0x7fff001fedfa = t644;
    *(uint8_t*)0x7fff001fedf9 = t645;
    *(uint64_t*)0x7fff001fedf8 = v2850;

    // 0x140e0e42a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x307c05212a6d1f0c;

    // 0x140e0e433: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x140e0e49b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t646;
    *(uint8_t*)0x7fff001fee1e = t647;
    *(uint8_t*)0x7fff001fee1d = t648;
    *(uint8_t*)0x7fff001fee1c = t649;
    *(uint8_t*)0x7fff001fee1b = t650;
    *(uint8_t*)0x7fff001fee1a = t651;
    *(uint8_t*)0x7fff001fee19 = t652;
    *(uint64_t*)0x7fff001fee18 = v2956;

    // 0x140e0e4f2: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3114;

    // 0x140e0e526: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140e0e542: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3197;

    // 0x140e0e580: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t653;
    *(uint8_t*)0x7fff001fee06 = t654;
    *(uint8_t*)0x7fff001fee05 = t655;
    *(uint8_t*)0x7fff001fee04 = t656;
    *(uint8_t*)0x7fff001fee03 = t657;
    *(uint8_t*)0x7fff001fee02 = t658;
    *(uint8_t*)0x7fff001fee01 = t659;
    *(uint64_t*)0x7fff001fee00 = v3265;

    // 0x140e0e5a3: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t660;
    *(uint8_t*)0x7fff001fedc6 = t661;
    *(uint8_t*)0x7fff001fedc5 = t662;
    *(uint8_t*)0x7fff001fedc4 = t663;
    *(uint8_t*)0x7fff001fedc3 = t664;
    *(uint8_t*)0x7fff001fedc2 = t665;
    *(uint8_t*)0x7fff001fedc1 = t666;
    *(uint64_t*)0x7fff001fedc0 = v3304;

    // 0x140e0e5a7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t667;
    *(uint8_t*)0x7fff001fee0e = t668;
    *(uint8_t*)0x7fff001fee0d = t669;
    *(uint8_t*)0x7fff001fee0c = t670;
    *(uint8_t*)0x7fff001fee0b = t671;
    *(uint8_t*)0x7fff001fee0a = t672;
    *(uint8_t*)0x7fff001fee09 = t673;
    *(uint64_t*)0x7fff001fee08 = v3052;

    // 0x140e0e5c6: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3367;

    // 0x140e0e5cd: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3385;

    // 0x140e0e5e3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t674;
    *(uint8_t*)0x7fff001fee16 = t675;
    *(uint8_t*)0x7fff001fee15 = t676;
    *(uint8_t*)0x7fff001fee14 = t677;
    *(uint8_t*)0x7fff001fee13 = t678;
    *(uint8_t*)0x7fff001fee12 = t679;
    *(uint8_t*)0x7fff001fee11 = t680;
    *(uint64_t*)0x7fff001fee10 = v3407;

    // 0x140e0e5ea: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3425;

    // 0x140e0e5ff: cmp rax, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x140e0e605: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3462;

    // 0x140e0e610: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3475;

    // 0x140e0e623: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t682;
    *(uint8_t*)0x7fff001fedd6 = t683;
    *(uint8_t*)0x7fff001fedd5 = t684;
    *(uint8_t*)0x7fff001fedd4 = t685;
    *(uint8_t*)0x7fff001fedd3 = t686;
    *(uint8_t*)0x7fff001fedd2 = t687;
    *(uint8_t*)0x7fff001fedd1 = t688;
    *(uint64_t*)0x7fff001fedd0 = v3497;

    // 0x140e0e62a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x140e0e730: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e744: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e768: cmp ecx, 0x13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e777: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e79a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t689;
    *(uint8_t*)0x7fff001fedce = t690;
    *(uint8_t*)0x7fff001fedcd = t691;
    *(uint8_t*)0x7fff001fedcc = t692;
    *(uint8_t*)0x7fff001fedcb = t693;
    *(uint8_t*)0x7fff001fedca = t694;
    *(uint8_t*)0x7fff001fedc9 = t695;
    *(uint64_t*)0x7fff001fedc8 = v3994;

    // 0x140e0e7c1: mov eax, r11d
    *(bytes<0>*)<sym> = t696;

    // 0x140e0e7c4: and eax, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x140e0e7c7: mov edx, r14d
    *(bytes<0>*)<sym> = t698;

    // 0x140e0e7ca: and edx, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x140e0e7cd: lea ebx, [r15 + r14]
    *(bytes<0>*)<sym> = t698;

    // 0x140e0e7d1: and ebx, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x140e0e7d6: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e7de: add r11d, r13d
    *(bytes<0>*)<sym> = t696;

    // 0x140e0e7e4: and edi, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x140e0e7e9: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e7f0: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0e7fe: lea edx, [r15 + r14]
    *(bytes<0>*)<sym> = t698;

    // 0x140e0e802: add edx, 0x7fffed
    *(bytes<0>*)<sym> = t702;

    // 0x140e0e808: and edx, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x140e0e80b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t704;
    *(uint8_t*)0x7fff001feca6 = t705;
    *(uint8_t*)0x7fff001feca5 = t706;
    *(uint8_t*)0x7fff001feca4 = t707;
    *(uint8_t*)0x7fff001feca3 = t708;
    *(uint8_t*)0x7fff001feca2 = t709;
    *(uint8_t*)0x7fff001feca1 = t710;
    *(uint64_t*)0x7fff001feca0 = v4177;

    // 0x140e0e814: cmp ebx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x140e0e819: add r11d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x140e0e81c: add r11d, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x140e0e81f: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t714;
    *(uint8_t*)0x7fff001fecae = t715;
    *(uint8_t*)0x7fff001fecad = t716;
    *(uint8_t*)0x7fff001fecac = t717;
    *(uint8_t*)0x7fff001fecab = t718;
    *(uint8_t*)0x7fff001fecaa = t719;
    *(uint8_t*)0x7fff001feca9 = t720;
    *(uint64_t*)0x7fff001feca8 = v4222;

    // 0x140e0e826: and r9d, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x140e0e829: cmp edi, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x140e0e82f: add r8d, r12d
    *(bytes<0>*)<sym> = t723;

    // 0x140e0e837: movzx eax, cl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x140e0e83a: add eax, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x140e0e83d: add eax, 0x3ffff
    *(bytes<0>*)<sym> = t727;

    // 0x140e0e842: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t728;
    *(uint8_t*)0x7fff001fecbe = t729;
    *(uint8_t*)0x7fff001fecbd = t730;
    *(uint8_t*)0x7fff001fecbc = t731;
    *(uint8_t*)0x7fff001fecbb = t732;
    *(uint8_t*)0x7fff001fecba = t733;
    *(uint8_t*)0x7fff001fecb9 = t734;
    *(uint64_t*)0x7fff001fecb8 = v4297;

    // 0x140e0e849: shr eax, 0x11
    *(bytes<0>*)<sym> = t735;

    // 0x140e0e84c: and eax, 1
    *(bytes<0>*)<sym> = t736;

    // 0x140e0e852: mov ecx, r10d
    *(bytes<0>*)<sym> = t737;

    // 0x140e0e8a2: and r14d, edx
    *(bytes<0>*)<sym> = t738;

    // 0x140e0e8fc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xfb;
    *(uint8_t*)0x7fff001fecf6 = 0x57;
    *(uint8_t*)0x7fff001fecf5 = 0x3f;
    *(uint8_t*)0x7fff001fecf4 = 0xfc;
    *(uint8_t*)0x7fff001fecf3 = 0xab;
    *(uint8_t*)0x7fff001fecf2 = 0x7d;
    *(uint8_t*)0x7fff001fecf1 = 0xfe;
    *(uint64_t*)0x7fff001fecf0 = v4560;

    // 0x140e0e913: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xfd;
    *(uint8_t*)0x7fff001fedb6 = 0x73;
    *(uint8_t*)0x7fff001fedb5 = 0xd6;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x6b;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0x30;
    *(uint64_t*)0x7fff001fedb0 = v4603;

    // 0x140e0e91b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4616;

    // 0x140e0e926: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t739;
    *(uint8_t*)0x7fff001fedd6 = t740;
    *(uint8_t*)0x7fff001fedd5 = t741;
    *(uint8_t*)0x7fff001fedd4 = t742;
    *(uint8_t*)0x7fff001fedd3 = t743;
    *(uint8_t*)0x7fff001fedd2 = t744;
    *(uint8_t*)0x7fff001fedd1 = t745;
    *(uint64_t*)0x7fff001fedd0 = v4629;

    // 0x140e0e931: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t746;
    *(uint8_t*)0x7fff001fedde = t747;
    *(uint8_t*)0x7fff001feddd = t748;
    *(uint8_t*)0x7fff001feddc = t749;
    *(uint8_t*)0x7fff001feddb = t750;
    *(uint8_t*)0x7fff001fedda = t751;
    *(uint8_t*)0x7fff001fedd9 = t752;
    *(uint64_t*)0x7fff001fedd8 = v4642;

    // 0x140e0e943: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4657;

    // 0x140e0e94e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t753;
    *(uint8_t*)0x7fff001fecd6 = t754;
    *(uint8_t*)0x7fff001fecd5 = t755;
    *(uint8_t*)0x7fff001fecd4 = t756;
    *(uint8_t*)0x7fff001fecd3 = t757;
    *(uint8_t*)0x7fff001fecd2 = t758;
    *(uint8_t*)0x7fff001fecd1 = t759;
    *(uint64_t*)0x7fff001fecd0 = v4670;

    // 0x140e0e95c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t760;
    *(uint8_t*)0x7fff001fecc6 = t761;
    *(uint8_t*)0x7fff001fecc5 = t762;
    *(uint8_t*)0x7fff001fecc4 = t763;
    *(uint8_t*)0x7fff001fecc3 = t764;
    *(uint8_t*)0x7fff001fecc2 = t765;
    *(uint8_t*)0x7fff001fecc1 = t766;
    *(uint64_t*)0x7fff001fecc0 = v4683;

    // 0x140e0e992: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4655;

    // 0x140e0e9c8: mov eax, r9d
    *(bytes<0>*)<sym> = t767;

    // 0x140e0e9cf: lea r8d, [r9 + 2]
    *(bytes<0>*)<sym> = t768;

    // 0x140e0e9d9: movzx ecx, r10b
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x140e0e9dd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t771;
    *(uint8_t*)0x7fff001fee16 = t772;
    *(uint8_t*)0x7fff001fee15 = t773;
    *(uint8_t*)0x7fff001fee14 = t774;
    *(uint8_t*)0x7fff001fee13 = t775;
    *(uint8_t*)0x7fff001fee12 = t776;
    *(uint8_t*)0x7fff001fee11 = t777;
    *(uint64_t*)0x7fff001fee10 = v4831;

    // 0x140e0e9e4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t778;
    *(uint8_t*)0x7fff001fedee = t779;
    *(uint8_t*)0x7fff001feded = t780;
    *(uint8_t*)0x7fff001fedec = t781;
    *(uint8_t*)0x7fff001fedeb = t782;
    *(uint8_t*)0x7fff001fedea = t783;
    *(uint8_t*)0x7fff001fede9 = t784;
    *(uint64_t*)0x7fff001fede8 = v4459;

    // 0x140e0e9e8: and edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x140e0e9ea: and edi, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x140e0e9ec: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t787;
    *(uint8_t*)0x7fff001fedfe = t788;
    *(uint8_t*)0x7fff001fedfd = t789;
    *(uint8_t*)0x7fff001fedfc = t790;
    *(uint8_t*)0x7fff001fedfb = t791;
    *(uint8_t*)0x7fff001fedfa = t792;
    *(uint8_t*)0x7fff001fedf9 = t793;
    *(uint64_t*)0x7fff001fedf8 = v4866;

    // 0x140e0e9f8: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t794;
    *(uint8_t*)0x7fff001fed36 = t795;
    *(uint8_t*)0x7fff001fed35 = t796;
    *(uint8_t*)0x7fff001fed34 = t797;
    *(uint8_t*)0x7fff001fed33 = t798;
    *(uint8_t*)0x7fff001fed32 = t799;
    *(uint8_t*)0x7fff001fed31 = t800;
    *(uint64_t*)0x7fff001fed30 = v4886;

    // 0x140e0ea22: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t801;
    *(uint8_t*)0x7fff001fed06 = t802;
    *(uint8_t*)0x7fff001fed05 = t803;
    *(uint8_t*)0x7fff001fed04 = t804;
    *(uint8_t*)0x7fff001fed03 = t805;
    *(uint8_t*)0x7fff001fed02 = t806;
    *(uint8_t*)0x7fff001fed01 = t807;
    *(uint64_t*)0x7fff001fed00 = v4921;

    // 0x140e0ea2c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t808;
    *(uint8_t*)0x7fff001fed26 = t809;
    *(uint8_t*)0x7fff001fed25 = t810;
    *(uint8_t*)0x7fff001fed24 = t811;
    *(uint8_t*)0x7fff001fed23 = t812;
    *(uint8_t*)0x7fff001fed22 = t813;
    *(uint8_t*)0x7fff001fed21 = t814;
    *(uint64_t*)0x7fff001fed20 = v4936;

    // 0x140e0ea39: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t815;
    *(uint8_t*)0x7fff001fed16 = t816;
    *(uint8_t*)0x7fff001fed15 = t817;
    *(uint8_t*)0x7fff001fed14 = t818;
    *(uint8_t*)0x7fff001fed13 = t819;
    *(uint8_t*)0x7fff001fed12 = t820;
    *(uint8_t*)0x7fff001fed11 = t821;
    *(uint64_t*)0x7fff001fed10 = v4957;

    // 0x140e0ea43: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t822;
    *(uint8_t*)0x7fff001fed2e = t823;
    *(uint8_t*)0x7fff001fed2d = t824;
    *(uint8_t*)0x7fff001fed2c = t825;
    *(uint8_t*)0x7fff001fed2b = t826;
    *(uint8_t*)0x7fff001fed2a = t827;
    *(uint8_t*)0x7fff001fed29 = t828;
    *(uint64_t*)0x7fff001fed28 = v4976;

    // 0x140e0ea4d: mov edi, r14d
    *(bytes<0>*)<sym> = t829;

    // 0x140e0ea5f: mov ecx, r9d
    *(bytes<0>*)<sym> = t830;

    // 0x140e0ea62: mov r11d, r9d
    *(bytes<0>*)<sym> = t830;

    // 0x140e0ea65: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e0ea6c: mov r10d, r14d
    *(bytes<0>*)<sym> = t829;

    // 0x140e0ea6f: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t831;
    *(uint8_t*)0x7fff001fecfe = t832;
    *(uint8_t*)0x7fff001fecfd = t833;
    *(uint8_t*)0x7fff001fecfc = t834;
    *(uint8_t*)0x7fff001fecfb = t835;
    *(uint8_t*)0x7fff001fecfa = t836;
    *(uint8_t*)0x7fff001fecf9 = t837;
    *(uint64_t*)0x7fff001fecf8 = v4995;

    // 0x140e0ea7a: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e0ea82: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0ea89: cmp bl, dil
    *(bytes<0>*)<sym> = t838;

    // 0x140e0ea93: mov ebx, edi
    *(bytes<0>*)<sym> = t839;

    // 0x140e0ea9b: mov r11d, ebx
    *(bytes<0>*)<sym> = t840;

    // 0x140e0eaa8: mov r8d, r14d
    *(bytes<0>*)<sym> = t829;

    // 0x140e0eaaf: mov r13d, r8d
    *(bytes<0>*)<sym> = t841;

    // 0x140e0eab2: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140e0eaba: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140e0ead3: cmp r10b, 1
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e0eade: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0eaeb: cmp dil, cl
    *(bytes<0>*)<sym> = t842;

    // 0x140e0eb31: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t843;
    *(uint8_t*)0x7fff001fed0e = t844;
    *(uint8_t*)0x7fff001fed0d = t845;
    *(uint8_t*)0x7fff001fed0c = t846;
    *(uint8_t*)0x7fff001fed0b = t847;
    *(uint8_t*)0x7fff001fed0a = t848;
    *(uint8_t*)0x7fff001fed09 = t849;
    *(uint64_t*)0x7fff001fed08 = v5314;

    // 0x140e0eb7d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfd7605eaf6fac0a2;

    // 0x140e0eb86: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5452;

    // 0x140e0ebbd: mov byte ptr [rcx + rsi], bl
    *(uint8_t*)0x7fff001fed70 = t850;
    *(uint8_t*)0x7fff001fed70 = t850;

    // 0x140e0ebf6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t851;
    *(uint8_t*)0x7fff001fed1e = t852;
    *(uint8_t*)0x7fff001fed1d = t853;
    *(uint8_t*)0x7fff001fed1c = t854;
    *(uint8_t*)0x7fff001fed1b = t855;
    *(uint8_t*)0x7fff001fed1a = t856;
    *(uint8_t*)0x7fff001fed19 = t857;
    *(uint64_t*)0x7fff001fed18 = v5577;

    // 0x140e0ec0a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t858;
    *(uint8_t*)0x7fff001fecde = t859;
    *(uint8_t*)0x7fff001fecdd = t860;
    *(uint8_t*)0x7fff001fecdc = t861;
    *(uint8_t*)0x7fff001fecdb = t862;
    *(uint8_t*)0x7fff001fecda = t863;
    *(uint8_t*)0x7fff001fecd9 = t864;
    *(uint64_t*)0x7fff001fecd8 = v5597;

    // 0x140e0ec2f: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t865;
    *(uint8_t*)0x7fff001fece6 = t866;
    *(uint8_t*)0x7fff001fece5 = t867;
    *(uint8_t*)0x7fff001fece4 = t868;
    *(uint8_t*)0x7fff001fece3 = t869;
    *(uint8_t*)0x7fff001fece2 = t870;
    *(uint8_t*)0x7fff001fece1 = t871;
    *(uint64_t*)0x7fff001fece0 = v5635;

    // 0x140e0eca5: mov eax, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t872;

    // 0x140e0ecad: and ecx, 0x1ffff
    *(bytes<0>*)<sym> = t873;

    // 0x140e0ecb3: shr eax, 0x11
    *(bytes<0>*)<sym> = t874;

    // 0x140e0ecb6: imul eax, eax, 0xe07a0000
    *(bytes<0>*)<sym> = t875;

    // 0x140e0ecbc: imul ecx, ecx, 0x7b7f03d
    *(bytes<0>*)<sym> = t876;

    // 0x140e0ecc2: add ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x140e0ed2f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t878;
    *(uint8_t*)0x7fff001fedc6 = t879;
    *(uint8_t*)0x7fff001fedc5 = t880;
    *(uint8_t*)0x7fff001fedc4 = t881;
    *(uint8_t*)0x7fff001fedc3 = t882;
    *(uint8_t*)0x7fff001fedc2 = t883;
    *(uint8_t*)0x7fff001fedc1 = t884;
    *(uint64_t*)0x7fff001fedc0 = v5801;

    // 0x140e0ed62: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t885;
    *(uint8_t*)0x7fff001fedae = t886;
    *(uint8_t*)0x7fff001fedad = t887;
    *(uint8_t*)0x7fff001fedac = t888;
    *(uint8_t*)0x7fff001fedab = t889;
    *(uint8_t*)0x7fff001fedaa = t890;
    *(uint8_t*)0x7fff001feda9 = t891;
    *(uint64_t*)0x7fff001feda8 = v5897;

    // 0x140e0ed7e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v6010;

    // 0x140e0edc7: cmp r11, rcx
    *(bytes<0>*)<sym> = t892;

    // 0x140e0edd2: and eax, edi
    *(bytes<0>*)<sym> = t893;

    // 0x140e0edd4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t894;
    *(uint8_t*)0x7fff001fee06 = t895;
    *(uint8_t*)0x7fff001fee05 = t896;
    *(uint8_t*)0x7fff001fee04 = t897;
    *(uint8_t*)0x7fff001fee03 = t898;
    *(uint8_t*)0x7fff001fee02 = t899;
    *(uint8_t*)0x7fff001fee01 = t900;
    *(uint64_t*)0x7fff001fee00 = v6118;

    // 0x140e0ee8d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6353;

    // 0x140e0eec1: cmp rsi, r8
    *(bytes<0>*)<sym> = v6220;

    // 0x140e0eec8: cmp r9, r8
    *(bytes<0>*)<sym> = v6377;

    // 0x140e0eedc: cmp rdi, r11
    *(bytes<0>*)<sym> = v6395;

    // 0x140e0eee5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0ef13: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0x73;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xc8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v6519;

    // 0x140e0ef58: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t901;
    *(uint8_t*)0x7fff001feda6 = t902;
    *(uint8_t*)0x7fff001feda5 = t903;
    *(uint8_t*)0x7fff001feda4 = t904;
    *(uint8_t*)0x7fff001feda3 = t905;
    *(uint8_t*)0x7fff001feda2 = t906;
    *(uint8_t*)0x7fff001feda1 = t907;
    *(uint64_t*)0x7fff001feda0 = v6627;

    // 0x140e0f07e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v6958;

    // 0x140e0f092: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6983;

    // 0x140e0f0d5: and eax, r8d
    *(bytes<0>*)<sym> = t908;

    // 0x140e0f0d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t909;
    *(uint8_t*)0x7fff001fee26 = t910;
    *(uint8_t*)0x7fff001fee25 = t911;
    *(uint8_t*)0x7fff001fee24 = t912;
    *(uint8_t*)0x7fff001fee23 = t913;
    *(uint8_t*)0x7fff001fee22 = t914;
    *(uint8_t*)0x7fff001fee21 = t915;
    *(uint64_t*)0x7fff001fee20 = v7072;

    // 0x140e0f0e6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t916;
    *(uint8_t*)0x7fff001fed3e = t917;
    *(uint8_t*)0x7fff001fed3d = t918;
    *(uint8_t*)0x7fff001fed3c = t919;
    *(uint8_t*)0x7fff001fed3b = t920;
    *(uint8_t*)0x7fff001fed3a = t921;
    *(uint8_t*)0x7fff001fed39 = t922;
    *(uint64_t*)0x7fff001fed38 = v7101;

    // 0x140e0f15a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t923;
    *(uint8_t*)0x7fff001fedae = t924;
    *(uint8_t*)0x7fff001fedad = t925;
    *(uint8_t*)0x7fff001fedac = t926;
    *(uint8_t*)0x7fff001fedab = t927;
    *(uint8_t*)0x7fff001fedaa = t928;
    *(uint8_t*)0x7fff001feda9 = t929;
    *(uint64_t*)0x7fff001feda8 = v7234;

    // 0x140e0f16a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7261;

    // 0x140e0f2cf: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t930;
    *(uint8_t*)0x7fff001fed66 = t931;
    *(uint8_t*)0x7fff001fed65 = t932;
    *(uint8_t*)0x7fff001fed64 = t933;
    *(uint8_t*)0x7fff001fed63 = t934;
    *(uint8_t*)0x7fff001fed62 = t935;
    *(uint8_t*)0x7fff001fed61 = t936;
    *(uint64_t*)0x7fff001fed60 = v7689;

    // 0x140e0f2ff: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t937;
    *(uint8_t*)0x7fff001fede6 = t938;
    *(uint8_t*)0x7fff001fede5 = t939;
    *(uint8_t*)0x7fff001fede4 = t940;
    *(uint8_t*)0x7fff001fede3 = t941;
    *(uint8_t*)0x7fff001fede2 = t942;
    *(uint8_t*)0x7fff001fede1 = t943;
    *(uint64_t*)0x7fff001fede0 = v7765;

    // 0x140e0f37b: and r10d, 0xda40034
    *(bytes<0>*)<sym> = t944;

    // 0x140e0f384: cmp rdx, rcx
    *(bytes<0>*)<sym> = t945;

    // 0x140e0f38a: or ebx, r10d
    *(bytes<0>*)<sym> = t946;

    // 0x140e0f38d: cmp rcx, r8
    *(bytes<0>*)<sym> = t947;

    // 0x140e0f390: adc edi, 0
    *(bytes<0>*)<sym> = t948;

    // 0x140e0f3a8: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v7956;

    // 0x140e0f3ac: sub edi, ebx
    *(bytes<0>*)<sym> = t949;

    // 0x140e0f3ae: add edi, 0x16d2001a
    *(bytes<0>*)<sym> = t950;

    // 0x140e0f422: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t937;
    *(uint8_t*)0x7fff001fee46 = t938;
    *(uint8_t*)0x7fff001fee45 = t939;
    *(uint8_t*)0x7fff001fee44 = t940;
    *(uint8_t*)0x7fff001fee43 = t941;
    *(uint8_t*)0x7fff001fee42 = t942;
    *(uint8_t*)0x7fff001fee41 = t943;
    *(uint64_t*)0x7fff001fee40 = v7765;

    // 0x140e0f425: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t951;
    *(uint8_t*)0x7fff001fee4e = t952;
    *(uint8_t*)0x7fff001fee4d = t953;
    *(uint8_t*)0x7fff001fee4c = t954;
    *(uint8_t*)0x7fff001fee4b = t955;
    *(uint8_t*)0x7fff001fee4a = t956;
    *(uint8_t*)0x7fff001fee49 = t957;
    *(uint64_t*)0x7fff001fee48 = v8135;

    // 0x140e0f48f: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8129;

    // 0x140e0f49c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t958;
    *(uint8_t*)0x7fff001fedce = t959;
    *(uint8_t*)0x7fff001fedcd = t960;
    *(uint8_t*)0x7fff001fedcc = t961;
    *(uint8_t*)0x7fff001fedcb = t962;
    *(uint8_t*)0x7fff001fedca = t963;
    *(uint8_t*)0x7fff001fedc9 = t964;
    *(uint64_t*)0x7fff001fedc8 = v8280;

    // 0x140e0f4a7: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t965;
    *(uint8_t*)0x7fff001fee76 = t966;
    *(uint8_t*)0x7fff001fee75 = t967;
    *(uint8_t*)0x7fff001fee74 = t968;
    *(uint8_t*)0x7fff001fee73 = t969;
    *(uint8_t*)0x7fff001fee72 = t970;
    *(uint8_t*)0x7fff001fee71 = t971;
    *(uint64_t*)0x7fff001fee70 = v8302;

    // 0x140e0f4c8: cmp qword ptr [rbp - 0x140], 0
    *(bytes<0>*)<sym> = v4560;

    // 0x140e0f509: movzx eax, al
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x140e0f536: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8107;

    // 0x140e0f53d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8482;

    // 0x140e0f548: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t974;
    *(uint8_t*)0x7fff001fee8e = t975;
    *(uint8_t*)0x7fff001fee8d = t976;
    *(uint8_t*)0x7fff001fee8c = t977;
    *(uint8_t*)0x7fff001fee8b = t978;
    *(uint8_t*)0x7fff001fee8a = t979;
    *(uint8_t*)0x7fff001fee89 = t980;
    *(uint64_t*)0x7fff001fee88 = v8504;

    // 0x140e0f5a0: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t981;

    // 0x140e0f5b1: mov r8d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x140e0f5bc: mov ecx, edx
    *(bytes<0>*)<sym> = t982;

    // 0x140e0f5c3: mov esi, edx
    *(bytes<0>*)<sym> = t982;

    // 0x140e0f5c9: mov ebx, esi
    *(bytes<0>*)<sym> = t983;

    // 0x140e0f5d5: cmp cl, al
    *(bytes<0>*)<sym> = t984;

    // 0x140e0f5df: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0f5e9: mov eax, esi
    *(bytes<0>*)<sym> = t985;

    // 0x140e0f5f1: mov ecx, esi
    *(bytes<0>*)<sym> = t986;

    // 0x140e0f5fa: mov r9d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x140e0f60c: cmp bl, al
    *(bytes<0>*)<sym> = t987;

    // 0x140e0f611: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t988;
    *(uint8_t*)0x7fff001fee96 = t989;
    *(uint8_t*)0x7fff001fee95 = t990;
    *(uint8_t*)0x7fff001fee94 = t991;
    *(uint8_t*)0x7fff001fee93 = t992;
    *(uint8_t*)0x7fff001fee92 = t993;
    *(uint8_t*)0x7fff001fee91 = t994;
    *(uint64_t*)0x7fff001fee90 = v8585;

    // 0x140e0f627: cmp dil, 1
    *(bytes<0>*)<sym> = t995;

    // 0x140e0f635: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0f643: test r8b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e0f676: movzx ecx, sil
    *(bytes<0>*)<sym> = t996;
    *(bytes<0>*)<sym> = t997;

    // 0x140e0f6ef: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t998;
    *(uint8_t*)0x7fff001fef2e = t999;
    *(uint8_t*)0x7fff001fef2d = t1000;
    *(uint8_t*)0x7fff001fef2c = t1001;
    *(uint8_t*)0x7fff001fef2b = t1002;
    *(uint8_t*)0x7fff001fef2a = t1003;
    *(uint8_t*)0x7fff001fef29 = t1004;
    *(uint64_t*)0x7fff001fef28 = v9124;

    // 0x140e0f7dd: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1005;
    *(uint8_t*)0x7fff001fef36 = t1006;
    *(uint8_t*)0x7fff001fef35 = t1007;
    *(uint8_t*)0x7fff001fef34 = t1008;
    *(uint8_t*)0x7fff001fef33 = t1009;
    *(uint8_t*)0x7fff001fef32 = t1010;
    *(uint8_t*)0x7fff001fef31 = t1011;
    *(uint64_t*)0x7fff001fef30 = v9424;

    // 0x140e0f83a: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1012;
    *(uint8_t*)0x7fff001fef3e = t1013;
    *(uint8_t*)0x7fff001fef3d = t1014;
    *(uint8_t*)0x7fff001fef3c = t1015;
    *(uint8_t*)0x7fff001fef3b = t1016;
    *(uint8_t*)0x7fff001fef3a = t1017;
    *(uint8_t*)0x7fff001fef39 = t1018;
    *(uint64_t*)0x7fff001fef38 = v9514;

    // 0x140e0f8c3: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1019;
    *(uint8_t*)0x7fff001fefb6 = t1020;
    *(uint8_t*)0x7fff001fefb5 = t1021;
    *(uint8_t*)0x7fff001fefb4 = t1022;
    *(uint8_t*)0x7fff001fefb3 = t1023;
    *(uint8_t*)0x7fff001fefb2 = t1024;
    *(uint8_t*)0x7fff001fefb1 = t1025;
    *(uint64_t*)0x7fff001fefb0 = v9643;

    // 0x140e0f977: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1026;
    *(uint8_t*)0x7fff001fefde = t1027;
    *(uint8_t*)0x7fff001fefdd = t1028;
    *(uint8_t*)0x7fff001fefdc = t1029;
    *(uint8_t*)0x7fff001fefdb = t1030;
    *(uint8_t*)0x7fff001fefda = t1031;
    *(uint8_t*)0x7fff001fefd9 = t1032;
    *(uint64_t*)0x7fff001fefd8 = v9844;

    // 0x140447198: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x14044719d;

    // 0x1404471a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1404471a9;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1033;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1033;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1034;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1034;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1035;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1035;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1036;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1036;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1037;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1037;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1038;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1038;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1039;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1039;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1040;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1040;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1041;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1041;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1042;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1042;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1043;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1043;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1044;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1044;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1045;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1045;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1046;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1046;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1047;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1047;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1048;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1048;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1049;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1049;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1050;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1050;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1051;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1051;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1052;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1052;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1053;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1053;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1054;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1054;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1055;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1055;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1056;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1056;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1057;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1057;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1058;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1058;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1059;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1059;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1060;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1060;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1061;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1061;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1062;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1062;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1063;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1063;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1064;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1064;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1065;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1065;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1066;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1066;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1067;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1067;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1068;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1068;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1069;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1069;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1070;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1070;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1071;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1071;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1072;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1072;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1073;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t1073;
```
