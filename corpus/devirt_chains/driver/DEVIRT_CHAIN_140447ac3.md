# Devirtualized pseudocode — chain driver_140447ac3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447ac3` |
| seed | `0x68a571cd979f8236` |
| insns_emulated | `4000` |
| expected_insns | `4412` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1413bea69` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3586 |
| raw mem_writes | 3283 |
| stmts after lifting | 6862 |
| constant-only writes before fold | 4227 |
| constant-only writes after fold  | 4227 |
| byte-stores coalesced | 321 |
| stmts killed by DCE | 2830 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x51b03200
   r12 = 0x7fff001ff1d8
   r13 = 0x0
   rsp = 0x7fff001ff0d0
   rip = 0x1413bea6c
```

## CSE common sub-expressions

```
    t1 = (v2905 ^ v2903)
    t2 = (v2907 * v2903)
    t3 = (v2918 >> 0x3c)
    t4 = (v2927 >> 0x20)
    t5 = (v2929 >> (zext<64>(extract<7:0>(v2920)) & 0x3f))
    t6 = (v2936 ^ v2914)
    t7 = (v2966 * v2903)
    t8 = (v2979 ^ v2977)
    t9 = (v2981 * v2977)
   t10 = (v2992 >> 0x3c)
   t11 = (v3001 >> 0x20)
   t12 = (v3003 >> (zext<64>(extract<7:0>(v2994)) & 0x3f))
   t13 = (v3010 ^ v2988)
   t14 = (v3017 * v2977)
   t15 = (v2973 ^ v3024)
   t16 = (v3039 ^ v3037)
   t17 = (v3052 * v3037)
   t18 = (v3063 >> 0x3c)
   t19 = (v3072 >> 0x20)
   t20 = (v3074 >> (zext<64>(extract<7:0>(v3065)) & 0x3f))
   t21 = (v3088 ^ v3028)
   t22 = (v3081 ^ v3059)
   t23 = (v3097 * v3037)
   t24 = (v3104 ^ v3035)
   t25 = (v3126 ^ v3108)
   t26 = (v3128 | v3090)
   t27 = concat(0x0, ((v3168 == 1) ? 0x1 : 0x0))
   t28 = (v3174 ^ v3172)
   t29 = (v3176 * v3172)
   t30 = (v3187 >> 0x3c)
   t31 = (v3196 >> 0x20)
   t32 = (v3198 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
   t33 = (v3205 ^ v3183)
   t34 = (v3212 * v3172)
   t35 = (v3219 ^ v3035)
   t36 = concat(0x0, ((v3238 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3244)
   t38 = (v3534 * v2953)
   t39 = (v3536 + v3300)
   t40 = (v3917 * v3532)
   t41 = (v3933 + v3925)
   t42 = (v4754 | v4727)
   t43 = (v4768 * v2945)
   t44 = (v4770 + v3300)
   t45 = (v4907 * v4761)
   t46 = (v4915 + v4919)
   t47 = (v5359 | v3532)
   t48 = (v5386 * v5013)
   t49 = (v5407 + v5393)
   t50 = (v5488 * v3703)
   t51 = (v5494 >> 0x38)
   t52 = (v5557 >> 0x1c)
   t53 = zext<?>(v5575)
   t54 = zext<?>(v5580)
   t55 = concat(0x0, (((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5607)
   t57 = zext<?>(v5628)
   t58 = concat(0x0, (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))
   t59 = concat(extract<63:8>(v5608), ((v5651 == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0)))
   t62 = zext<?>(v5671)
   t63 = zext<?>(v5680)
   t64 = concat(0x0, (((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5705)
   t66 = zext<?>(v5708)
   t67 = zext<?>(v5716)
   t68 = concat(extract<63:8>(v5717), (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0) | (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0)))
   t70 = zext<?>(v5749)
   t71 = concat(extract<63:8>(v5750), extract<7:0>((v5741 + v5509)))
   t72 = concat(extract<63:8>(v5750), (extract<7:0>((v5741 + v5509)) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))))
   t73 = concat(extract<63:8>(v5750), ((extract<7:0>((v5741 + v5509)) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) + ((((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0) | (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0))))
   t74 = concat(extract<63:8>(v5776), (extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))))
   t75 = (v5618 << 0x1c)
   t76 = (v5581 | v5792)
   t77 = zext<?>(v5807)
   t78 = (v5808 << 0x38)
   t79 = (v5799 & v5817)
   t80 = (v5819 | v5810)
   t81 = concat(extract<63:8>(v5750), (((extract<7:0>((v5741 + v5509)) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) + ((((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0) | (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0))) >> 0x7))
   t82 = concat(extract<63:8>(v5776), ((extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) >> 0x7))
   t83 = zext<?>(v5847)
   t84 = concat(extract<63:8>(v5848), (((extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) >> 0x7) ^ (((extract<7:0>((v5741 + v5509)) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) + ((((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0) | (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0))) >> 0x7)))
   t85 = (v5859 ^ v5857)
   t86 = (v5861 * v5857)
   t87 = (v5872 >> 0x3c)
   t88 = (v5881 >> 0x20)
   t89 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
   t90 = concat(extract<63:8>(v5848), ((((extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) >> 0x7) ^ (((extract<7:0>((v5741 + v5509)) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) + ((((~(v5697) & ~(v5701)) == 1) ? 0x1 : 0x0) | (((~(v5726) & ~(v5730)) == 1) ? 0x1 : 0x0))) >> 0x7)) & ((extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))) >> 0x7)))
   t91 = (v5890 ^ v5868)
   t92 = (v5911 * v5857)
   t93 = (v5924 ^ v5922)
   t94 = (v5926 * v5922)
   t95 = (v5937 >> 0x3c)
   t96 = (v5946 >> 0x20)
   t97 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
   t98 = (v5955 ^ v5933)
   t99 = (v5962 * v5922)
  t100 = (v5918 ^ v5969)
  t101 = (v5982 ^ v5980)
  t102 = (v5984 * v5980)
  t103 = (v5995 >> 0x3c)
  t104 = (v6004 >> 0x20)
  t105 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
  t106 = (v6020 ^ v5973)
  t107 = (v6013 ^ v5991)
  t108 = (v6029 * v5980)
  t109 = (v6036 ^ v5969)
  t110 = (v5826 ^ v6047)
  t111 = (v6049 * v6047)
  t112 = (v6060 >> 0x3c)
  t113 = (v6069 >> 0x20)
  t114 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
  t115 = (v6085 ^ v6040)
  t116 = (v6087 | v6022)
  t117 = (v6078 ^ v6056)
  t118 = (v6101 * v6047)
  t119 = (v6108 ^ v5969)
  t120 = (v6119 ^ v6112)
  t121 = (v6121 | v6094)
  t122 = concat(extract<63:8>(v6128), ((v6133 == 0) ? 0x1 : 0x0))
  t123 = zext<?>(v6146)
  t124 = zext<?>(v6171)
  t125 = (v6172 | v6185)
  t126 = (v6187 * v5455)
  t127 = (v6883 - v6194)
  t128 = (v5455 - v6194)
  t129 = (v6907 + v6194)
  t130 = (v6945 + v6937)
  t131 = (v6929 * v6957)
  t132 = (v6947 + v6964)
  t133 = (v7024 * v7014)
  t134 = -(v7026)
  t135 = (v7014 - v7026)
  t136 = (v7026 + v7052)
  t137 = (v7074 * v6957)
  t138 = (v7082 + v7094)
  t139 = (v7096 + v7090)
  t140 = -(v7122)
  t141 = (v7188 * v7180)
  t142 = -(v7192)
  t143 = (v7180 - v7192)
  t144 = (v7218 + v7192)
  t145 = (v7254 + v7246)
  t146 = (v7238 * v6957)
  t147 = (v7256 + v7264)
  t148 = (v7276 * v3703)
  t149 = (v7321 * v7323)
  t150 = -(v7325)
  t151 = (v7323 - v7325)
  t152 = (v7325 + v3300)
  t153 = (v7363 * v6957)
  t154 = (v7371 + v7379)
  t155 = (v7420 * v7412)
  t156 = -(v7422)
  t157 = (v7412 - v7422)
  t158 = (v7450 + v7422)
  t159 = (v7488 + v7480)
  t160 = (v7472 * v6957)
  t161 = (v7490 + v7498)
  t162 = (v7550 * v7542)
  t163 = -(v7552)
  t164 = (v7542 - v7552)
  t165 = (v7591 + v7552)
  t166 = (v7627 + v7619)
  t167 = (v7611 * v6957)
  t168 = (v7629 + v7637)
  t169 = (v7678 * v7670)
  t170 = -(v7680)
  t171 = (v7670 - v7680)
  t172 = (v7710 * v6957)
  t173 = (v7722 + v7680)
  t174 = (v7746 + v7738)
  t175 = (v7748 + v7718)
  t176 = (v8057 * v3703)
  t177 = (v8065 + v8059)
  t178 = concat(extract<63:8>(v8107), 0x0)
  t179 = (v8965 ^ v8963)
  t180 = (v8967 * v8963)
  t181 = (v8978 >> 0x3c)
  t182 = (v8987 >> 0x20)
  t183 = (v8989 >> (zext<64>(extract<7:0>(v8980)) & 0x3f))
  t184 = (v8996 ^ v8974)
  t185 = (v9032 * v8963)
  t186 = (v9039 ^ v3035)
  t187 = (v9136 + v9128)
  t188 = (v9241 * v9243)
  t189 = (v9267 * v9243)
  t190 = (v9313 * v9243)
  t191 = (v9319 * v9243)
  t192 = (v9541 - v9543)
  t193 = (v9617 + v9543)
  t194 = (v9653 * v9649)
  t195 = (v9641 + v9655)
  t196 = (v9667 * v9651)
  t197 = (v9673 * v9651)
  t198 = concat(extract<63:8>(v9529), 0x1)
  t199 = (v9982 * v9984)
  t200 = (v10016 * v9984)
  t201 = (v9984 * v9996)
  t202 = (v10105 - v10103)
  t203 = -(v10175)
  t204 = -(v10523)
  t205 = (v10509 + v10525)
  t206 = (v10083 * v10523)
  t207 = (v10653 + v10645)
  t208 = (v10946 + v10944)
  t209 = -(v16154)
  t210 = (v16945 ^ v16941)
  t211 = (v16947 * v16941)
  t212 = (v16958 >> 0x3c)
  t213 = (v16967 >> 0x20)
  t214 = (v16969 >> (zext<64>(extract<7:0>(v16960)) & 0x3f))
  t215 = (v16985 ^ v16983)
  t216 = (v16989 * v16983)
  t217 = (v17000 >> 0x3c)
  t218 = (v17009 >> 0x20)
  t219 = (v17011 >> (zext<64>(extract<7:0>(v17002)) & 0x3f))
  t220 = (v16976 ^ v16954)
  t221 = (v17025 * v16941)
  t222 = (v17018 ^ v16996)
  t223 = (v17036 * v16983)
  t224 = (v17032 ^ v17043)
  t225 = (v17054 + v17047)
  t226 = (v17066 ^ v17064)
  t227 = (v17068 * v17064)
  t228 = (v17079 >> 0x3c)
  t229 = (v17088 >> 0x20)
  t230 = (v17090 >> (zext<64>(extract<7:0>(v17081)) & 0x3f))
  t231 = (v17097 ^ v17075)
  t232 = (v17104 * v17064)
  t233 = (v17111 ^ v17043)
  t234 = (v17122 ^ v17115)
  t235 = (v17133 ^ v17131)
  t236 = (v17135 * v17131)
  t237 = (v17146 >> 0x3c)
  t238 = (v17155 >> 0x20)
  t239 = (v17157 >> (zext<64>(extract<7:0>(v17148)) & 0x3f))
  t240 = (v17164 ^ v17142)
  t241 = (v17171 * v17131)
  t242 = (v17178 ^ v17043)
  t243 = (v17189 ^ v17182)
  t244 = (v17191 | v17124)
  t245 = concat(0x0, ((v17305 == 1) ? 0x1 : 0x0))
  t246 = (v17311 ^ v17309)
  t247 = (v17313 * v17309)
  t248 = (v17324 >> 0x3c)
  t249 = (v17333 >> 0x20)
  t250 = (v17335 >> (zext<64>(extract<7:0>(v17326)) & 0x3f))
  t251 = (v17342 ^ v17320)
  t252 = (v17349 * v17309)
  t253 = (v17356 ^ v17043)
  t254 = concat(0x0, ((v17382 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v17426)
  t256 = (v17427 * v17056)
  t257 = (v17527 - v17434)
  t258 = (v17540 + 0x10baf5)
  t259 = (v17573 - v17571)
  t260 = (v17611 - v17571)
  t261 = (v17629 + v17621)
  t262 = (v17651 + v17643)
  t263 = (v17736 - v17571)
  t264 = (v17821 + v17762)
  t265 = (v17884 - v17571)
  t266 = (v17926 + v17918)
  t267 = (v18483 - v17571)
  t268 = (v18584 + v18534)
  t269 = (v18627 - v17571)
  t270 = (v18685 + v18677)
  t271 = (v18764 - v17434)
  t272 = (v18864 + v18856)
  t273 = (v17571 + v12119)
  t274 = (v18938 + v18930)
  t275 = (v18995 * v18991)
  t276 = (v19039 * v18993)
  t277 = (v19045 * v18993)
  t278 = (v19988 * v19984)
  t279 = (v19976 + v19990)
  t280 = (v20002 * v19986)
  t281 = (v20008 * v19986)
  t282 = zext<?>(v20134)
  t283 = -(v20135)
  t284 = (v20467 * v20132)
  t285 = -(v20686)
  t286 = -(v20793)
  t287 = -(v20791)
  t288 = (v20989 + v20897)
  t289 = (v21063 + v21055)
  t290 = (v21635 + v17434)
  t291 = (v21868 + v18972)
  t292 = zext<?>(v21982)
  t293 = zext<?>(v22193)
  t294 = zext<?>(v22224)
  t295 = zext<?>(v22255)
  t296 = zext<?>(v22586)
  t297 = zext<?>(v22677)
  t298 = (v22730 + v22728)
  t299 = (v22751 + v22728)
  t300 = (v22732 + 0x140003dc3)
  t301 = (v22780 + v22772)
  t302 = concat(0x0, ((v22829 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, (((~(v22859) & ~(v22863)) == 1) ? 0x1 : 0x0))
  t304 = (v22867 ^ v22816)
  t305 = (v22869 + v22878)
  t306 = (v22905 + v22886)
  t307 = (v22907 * v22865)
  t308 = concat(0x0, (((~(v22941) & ~(v22945)) == 1) ? 0x1 : 0x0))
  t309 = (v22962 ^ v22816)
  t310 = (v22964 + v22878)
  t311 = (v22971 - v22915)
  t312 = (v22987 + v22979)
  t313 = (v22989 * v22947)
  t314 = concat(0x0, (((~(v23037) & ~(v23041)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v23156)
  t316 = zext<?>(v23159)
  t317 = concat(v22236, v22237, v22238, v22239, v22240, v22241, v22242, v22243)
  t318 = (v23450 ^ v23448)
  t319 = (v23452 * v23448)
  t320 = (v23463 >> 0x3c)
  t321 = (v23472 >> 0x20)
  t322 = (v23474 >> (zext<64>(extract<7:0>(v23465)) & 0x3f))
  t323 = (v23490 ^ v23488)
  t324 = (v23492 * v23488)
  t325 = (v23503 >> 0x3c)
  t326 = (v23512 >> 0x20)
  t327 = (v23514 >> (zext<64>(extract<7:0>(v23505)) & 0x3f))
  t328 = (v23481 ^ v23459)
  t329 = (v23528 * v23448)
  t330 = (v23521 ^ v23499)
  t331 = (v23539 * v23488)
  t332 = (v23535 ^ v23546)
  t333 = (v23557 ^ v23550)
  t334 = (v23568 ^ v23566)
  t335 = (v23570 * v23566)
  t336 = (v23581 >> 0x3c)
  t337 = (v23590 >> 0x20)
  t338 = (v23592 >> (zext<64>(extract<7:0>(v23583)) & 0x3f))
  t339 = (v23599 ^ v23577)
  t340 = (v23606 * v23566)
  t341 = (v23613 ^ v23546)
  t342 = (v23635 ^ v23617)
  t343 = zext<?>(v23644)
  t344 = concat(extract<63:8>(v23645), (extract<7:0>(v22816) & (((~(v22859) & ~(v22863)) == 1) ? 0x1 : 0x0)))
  t345 = (v23637 | v23559)
  t346 = concat(0x1518c52623aa58, ((v23663 == 1) ? 0x1 : 0x0))
  t347 = (v23669 ^ v23667)
  t348 = (v23671 * v23667)
  t349 = (v23682 >> 0x3c)
  t350 = (v23691 >> 0x20)
  t351 = (v23693 >> (zext<64>(extract<7:0>(v23684)) & 0x3f))
  t352 = concat(0x1518c52623aa58, (((v23663 == 1) ? 0x1 : 0x0) & (((~(v22859) & ~(v22863)) == 1) ? 0x1 : 0x0)))
  t353 = (v23700 ^ v23678)
  t354 = (v23714 * v23667)
  t355 = (v23721 ^ v23546)
  t356 = concat(0x0, ((v23740 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v23747)
  t358 = zext<?>(v23750)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v2852)
  t444 = extract<55:48>(v2852)
  t445 = extract<47:40>(v2852)
  t446 = extract<39:32>(v2852)
  t447 = extract<31:24>(v2852)
  t448 = extract<23:16>(v2852)
  t449 = extract<15:8>(v2852)
  t450 = extract<63:56>(v3035)
  t451 = extract<55:48>(v3035)
  t452 = extract<47:40>(v3035)
  t453 = extract<39:32>(v3035)
  t454 = extract<31:24>(v3035)
  t455 = extract<23:16>(v3035)
  t456 = extract<15:8>(v3035)
  t457 = (v3223 - v3230)
  t458 = (extract<31:0>(v3242) & extract<31:0>(v3170))
  t459 = extract<63:56>(v3703)
  t460 = extract<55:48>(v3703)
  t461 = extract<47:40>(v3703)
  t462 = extract<39:32>(v3703)
  t463 = extract<31:24>(v3703)
  t464 = extract<23:16>(v3703)
  t465 = extract<15:8>(v3703)
  t466 = extract<63:56>(v3716)
  t467 = extract<55:48>(v3716)
  t468 = extract<47:40>(v3716)
  t469 = extract<39:32>(v3716)
  t470 = extract<31:24>(v3716)
  t471 = extract<23:16>(v3716)
  t472 = extract<15:8>(v3716)
  t473 = extract<63:56>(v3742)
  t474 = extract<55:48>(v3742)
  t475 = extract<47:40>(v3742)
  t476 = extract<39:32>(v3742)
  t477 = extract<31:24>(v3742)
  t478 = extract<23:16>(v3742)
  t479 = extract<15:8>(v3742)
  t480 = extract<63:56>(v3768)
  t481 = extract<55:48>(v3768)
  t482 = extract<47:40>(v3768)
  t483 = extract<39:32>(v3768)
  t484 = extract<31:24>(v3768)
  t485 = extract<23:16>(v3768)
  t486 = extract<15:8>(v3768)
  t487 = extract<63:56>(v3781)
  t488 = extract<55:48>(v3781)
  t489 = extract<47:40>(v3781)
  t490 = extract<39:32>(v3781)
  t491 = extract<31:24>(v3781)
  t492 = extract<23:16>(v3781)
  t493 = extract<15:8>(v3781)
  t494 = extract<63:56>(v3532)
  t495 = extract<55:48>(v3532)
  t496 = extract<47:40>(v3532)
  t497 = extract<39:32>(v3532)
  t498 = extract<31:24>(v3244)
  t499 = extract<23:16>(v3244)
  t500 = extract<15:8>(v3244)
  t501 = extract<63:56>(v4727)
  t502 = extract<55:48>(v4727)
  t503 = extract<47:40>(v4727)
  t504 = extract<39:32>(v4727)
  t505 = extract<63:56>(v5490)
  t506 = extract<55:48>(v5490)
  t507 = extract<47:40>(v5490)
  t508 = extract<39:32>(v5490)
  t509 = extract<31:24>(v5490)
  t510 = extract<23:16>(v5490)
  t511 = extract<15:8>(v5490)
  t512 = extract<31:0>(v5496)
  t513 = (v5575 & 0xfffffff)
  t514 = -(v5580)
  t515 = (extract<31:0>(v5559) + extract<31:0>(v5605))
  t516 = (v5607 & 0xfffffff)
  t517 = -(v5628)
  t518 = (v5575 + 0xffffc00)
  t519 = (v5671 & 0xfffffff)
  t520 = (v5580 - v5680)
  t521 = extract<31:0>((v5618 + v5703))
  t522 = (v5705 - 0x1)
  t523 = (v5708 & 0xfffffff)
  t524 = (v5628 - v5716)
  t525 = extract<31:0>((v5741 + v5509))
  t526 = (extract<7:0>(v5776) + (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5651 == 1) ? 0x1 : 0x0)) | (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0)))
  t527 = zext<?>(v5806)
  t528 = extract<31:0>(v5840)
  t529 = zext<?>(v6170)
  t530 = extract<63:56>(v6172)
  t531 = extract<55:48>(v6172)
  t532 = extract<47:40>(v6172)
  t533 = extract<39:32>(v6172)
  t534 = extract<31:24>(v6171)
  t535 = extract<23:16>(v6171)
  t536 = extract<15:8>(v6171)
  t537 = extract<63:56>(v7136)
  t538 = extract<55:48>(v7136)
  t539 = extract<47:40>(v7136)
  t540 = extract<39:32>(v7136)
  t541 = extract<31:24>(v7136)
  t542 = extract<23:16>(v7136)
  t543 = extract<15:8>(v7136)
  t544 = extract<63:56>(v7294)
  t545 = extract<55:48>(v7294)
  t546 = extract<47:40>(v7294)
  t547 = extract<39:32>(v7294)
  t548 = extract<31:24>(v7294)
  t549 = extract<23:16>(v7294)
  t550 = extract<15:8>(v7294)
  t551 = extract<63:56>(v7502)
  t552 = extract<55:48>(v7502)
  t553 = extract<47:40>(v7502)
  t554 = extract<39:32>(v7502)
  t555 = extract<31:24>(v7502)
  t556 = extract<23:16>(v7502)
  t557 = extract<15:8>(v7502)
  t558 = extract<63:56>(v7756)
  t559 = extract<55:48>(v7756)
  t560 = extract<47:40>(v7756)
  t561 = extract<39:32>(v7756)
  t562 = extract<31:24>(v7756)
  t563 = extract<23:16>(v7756)
  t564 = extract<15:8>(v7756)
  t565 = extract<63:56>(v8067)
  t566 = extract<55:48>(v8067)
  t567 = extract<47:40>(v8067)
  t568 = extract<39:32>(v8067)
  t569 = extract<31:24>(v8067)
  t570 = extract<23:16>(v8067)
  t571 = extract<15:8>(v8067)
  t572 = extract<63:56>(v8363)
  t573 = extract<55:48>(v8363)
  t574 = extract<47:40>(v8363)
  t575 = extract<39:32>(v8363)
  t576 = extract<31:24>(v8363)
  t577 = extract<23:16>(v8363)
  t578 = extract<15:8>(v8363)
  t579 = extract<63:56>(v8376)
  t580 = extract<55:48>(v8376)
  t581 = extract<47:40>(v8376)
  t582 = extract<39:32>(v8376)
  t583 = extract<31:24>(v8376)
  t584 = extract<23:16>(v8376)
  t585 = extract<15:8>(v8376)
  t586 = extract<63:56>(v9050)
  t587 = extract<55:48>(v9050)
  t588 = extract<47:40>(v9050)
  t589 = extract<39:32>(v9050)
  t590 = extract<31:24>(v9050)
  t591 = extract<23:16>(v9050)
  t592 = extract<15:8>(v9050)
  t593 = extract<63:56>(v9529)
  t594 = extract<55:48>(v9529)
  t595 = extract<47:40>(v9529)
  t596 = extract<39:32>(v9529)
  t597 = extract<31:24>(v9529)
  t598 = extract<23:16>(v9529)
  t599 = extract<15:8>(v9529)
  t600 = extract<63:56>(v9621)
  t601 = extract<55:48>(v9621)
  t602 = extract<47:40>(v9621)
  t603 = extract<39:32>(v9621)
  t604 = extract<31:24>(v9621)
  t605 = extract<23:16>(v9621)
  t606 = extract<15:8>(v9621)
  t607 = extract<63:56>(v9768)
  t608 = extract<55:48>(v9768)
  t609 = extract<47:40>(v9768)
  t610 = extract<39:32>(v9768)
  t611 = extract<31:24>(v9768)
  t612 = extract<23:16>(v9768)
  t613 = extract<15:8>(v9768)
  t614 = extract<63:56>(v10056)
  t615 = extract<55:48>(v10056)
  t616 = extract<47:40>(v10056)
  t617 = extract<39:32>(v10056)
  t618 = extract<31:24>(v10056)
  t619 = extract<23:16>(v10056)
  t620 = extract<15:8>(v10056)
  t621 = extract<63:56>(v10175)
  t622 = extract<55:48>(v10175)
  t623 = extract<47:40>(v10175)
  t624 = extract<39:32>(v10175)
  t625 = extract<31:24>(v10175)
  t626 = extract<23:16>(v10175)
  t627 = extract<15:8>(v10175)
  t628 = extract<63:56>(v10352)
  t629 = extract<55:48>(v10352)
  t630 = extract<47:40>(v10352)
  t631 = extract<39:32>(v10352)
  t632 = extract<31:24>(v10352)
  t633 = extract<23:16>(v10352)
  t634 = extract<15:8>(v10352)
  t635 = extract<63:56>(v10755)
  t636 = extract<55:48>(v10755)
  t637 = extract<47:40>(v10755)
  t638 = extract<39:32>(v10755)
  t639 = extract<31:24>(v10755)
  t640 = extract<23:16>(v10755)
  t641 = extract<15:8>(v10755)
  t642 = extract<63:56>(v11187)
  t643 = extract<55:48>(v11187)
  t644 = extract<47:40>(v11187)
  t645 = extract<39:32>(v11187)
  t646 = extract<31:24>(v11187)
  t647 = extract<23:16>(v11187)
  t648 = extract<15:8>(v11187)
  t649 = extract<63:56>(v12132)
  t650 = extract<55:48>(v12132)
  t651 = extract<47:40>(v12132)
  t652 = extract<39:32>(v12132)
  t653 = extract<31:24>(v12132)
  t654 = extract<23:16>(v12132)
  t655 = extract<15:8>(v12132)
  t656 = extract<63:56>(v12145)
  t657 = extract<55:48>(v12145)
  t658 = extract<47:40>(v12145)
  t659 = extract<39:32>(v12145)
  t660 = extract<31:24>(v12145)
  t661 = extract<23:16>(v12145)
  t662 = extract<15:8>(v12145)
  t663 = extract<63:56>(v12171)
  t664 = extract<55:48>(v12171)
  t665 = extract<47:40>(v12171)
  t666 = extract<39:32>(v12171)
  t667 = extract<31:24>(v12171)
  t668 = extract<23:16>(v12171)
  t669 = extract<15:8>(v12171)
  t670 = extract<63:56>(v12184)
  t671 = extract<55:48>(v12184)
  t672 = extract<47:40>(v12184)
  t673 = extract<39:32>(v12184)
  t674 = extract<31:24>(v12184)
  t675 = extract<23:16>(v12184)
  t676 = extract<15:8>(v12184)
  t677 = extract<63:56>(v12236)
  t678 = extract<55:48>(v12236)
  t679 = extract<47:40>(v12236)
  t680 = extract<39:32>(v12236)
  t681 = extract<31:24>(v12236)
  t682 = extract<23:16>(v12236)
  t683 = extract<15:8>(v12236)
  t684 = extract<63:56>(v12249)
  t685 = extract<55:48>(v12249)
  t686 = extract<47:40>(v12249)
  t687 = extract<39:32>(v12249)
  t688 = extract<31:24>(v12249)
  t689 = extract<23:16>(v12249)
  t690 = extract<15:8>(v12249)
  t691 = extract<63:56>(v12262)
  t692 = extract<55:48>(v12262)
  t693 = extract<47:40>(v12262)
  t694 = extract<39:32>(v12262)
  t695 = extract<31:24>(v12262)
  t696 = extract<23:16>(v12262)
  t697 = extract<15:8>(v12262)
  t698 = extract<63:56>(v12275)
  t699 = extract<55:48>(v12275)
  t700 = extract<47:40>(v12275)
  t701 = extract<39:32>(v12275)
  t702 = extract<31:24>(v12275)
  t703 = extract<23:16>(v12275)
  t704 = extract<15:8>(v12275)
  t705 = extract<63:56>(v12288)
  t706 = extract<55:48>(v12288)
  t707 = extract<47:40>(v12288)
  t708 = extract<39:32>(v12288)
  t709 = extract<31:24>(v12288)
  t710 = extract<23:16>(v12288)
  t711 = extract<15:8>(v12288)
  t712 = extract<63:56>(v12301)
  t713 = extract<55:48>(v12301)
  t714 = extract<47:40>(v12301)
  t715 = extract<39:32>(v12301)
  t716 = extract<31:24>(v12301)
  t717 = extract<23:16>(v12301)
  t718 = extract<15:8>(v12301)
  t719 = extract<63:56>(v12314)
  t720 = extract<55:48>(v12314)
  t721 = extract<47:40>(v12314)
  t722 = extract<39:32>(v12314)
  t723 = extract<31:24>(v12314)
  t724 = extract<23:16>(v12314)
  t725 = extract<15:8>(v12314)
  t726 = extract<63:56>(v16168)
  t727 = extract<55:48>(v16168)
  t728 = extract<47:40>(v16168)
  t729 = extract<39:32>(v16168)
  t730 = extract<31:24>(v16168)
  t731 = extract<23:16>(v16168)
  t732 = extract<15:8>(v16168)
  t733 = (v17360 - v17367)
  t734 = (extract<31:0>(v17384) & extract<31:0>(v17307))
  t735 = extract<63:56>(v17434)
  t736 = extract<55:48>(v17434)
  t737 = extract<47:40>(v17434)
  t738 = extract<39:32>(v17434)
  t739 = extract<31:24>(v17434)
  t740 = extract<23:16>(v17434)
  t741 = extract<15:8>(v17434)
  t742 = extract<63:56>(v18173)
  t743 = extract<55:48>(v18173)
  t744 = extract<47:40>(v18173)
  t745 = extract<39:32>(v18173)
  t746 = extract<31:24>(v18173)
  t747 = extract<23:16>(v18173)
  t748 = extract<15:8>(v18173)
  t749 = extract<63:56>(v18972)
  t750 = extract<55:48>(v18972)
  t751 = extract<47:40>(v18972)
  t752 = extract<39:32>(v18972)
  t753 = extract<31:24>(v18972)
  t754 = extract<23:16>(v18972)
  t755 = extract<15:8>(v18972)
  t756 = extract<63:56>(v19378)
  t757 = extract<55:48>(v19378)
  t758 = extract<47:40>(v19378)
  t759 = extract<39:32>(v19378)
  t760 = extract<31:24>(v19378)
  t761 = extract<23:16>(v19378)
  t762 = extract<15:8>(v19378)
  t763 = extract<63:56>(v19552)
  t764 = extract<55:48>(v19552)
  t765 = extract<47:40>(v19552)
  t766 = extract<39:32>(v19552)
  t767 = extract<31:24>(v19552)
  t768 = extract<23:16>(v19552)
  t769 = extract<15:8>(v19552)
  t770 = extract<63:56>(v20107)
  t771 = extract<55:48>(v20107)
  t772 = extract<47:40>(v20107)
  t773 = extract<39:32>(v20107)
  t774 = extract<31:24>(v20107)
  t775 = extract<23:16>(v20107)
  t776 = extract<15:8>(v20107)
  t777 = (extract<31:0>(v20132) * 0xcb60bea9)
  t778 = extract<63:56>(v20343)
  t779 = extract<55:48>(v20343)
  t780 = extract<47:40>(v20343)
  t781 = extract<39:32>(v20343)
  t782 = extract<31:24>(v20134)
  t783 = extract<23:16>(v20134)
  t784 = extract<15:8>(v20134)
  t785 = extract<63:56>(v21295)
  t786 = extract<55:48>(v21295)
  t787 = extract<47:40>(v21295)
  t788 = extract<39:32>(v21295)
  t789 = extract<31:24>(v21295)
  t790 = extract<23:16>(v21295)
  t791 = extract<15:8>(v21295)
  t792 = extract<63:56>(v21643)
  t793 = extract<55:48>(v21643)
  t794 = extract<47:40>(v21643)
  t795 = extract<39:32>(v21643)
  t796 = extract<31:24>(v21643)
  t797 = extract<23:16>(v21643)
  t798 = extract<15:8>(v21643)
  t799 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v21306, v21307, v21308, v21309, v21310, v21311, v21312, v21313)
  t800 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t801 = concat(v20387, v20388, v20389, v20390, v20391, v20392, v20393, v20394, v20352, v20353, v20354, v20355, v20356, v20357, v20358, v20359)
  t802 = concat(v20116, v20117, v20118, v20119, v20120, v20121, v20122, v20123, v19943, v19944, v19945, v19946, v19947, v19948, v19949, v19950)
  t803 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v19561, v19562, v19563, v19564, v19565, v19566, v19567, v19568)
  t804 = concat(v19400, v19401, v19402, v19403, v19404, v19405, v19406, v19407, v19389, v19390, v19391, v19392, v19393, v19394, v19395, v19396)
  t805 = extract<63:56>(v22732)
  t806 = extract<55:48>(v22732)
  t807 = extract<47:40>(v22732)
  t808 = extract<39:32>(v22732)
  t809 = extract<31:24>(v22732)
  t810 = extract<23:16>(v22732)
  t811 = extract<15:8>(v22732)
  t812 = extract<63:56>(v22753)
  t813 = extract<55:48>(v22753)
  t814 = extract<47:40>(v22753)
  t815 = extract<39:32>(v22753)
  t816 = extract<31:24>(v22753)
  t817 = extract<23:16>(v22753)
  t818 = extract<15:8>(v22753)
  t819 = extract<63:56>(v21892)
  t820 = extract<55:48>(v21892)
  t821 = extract<47:40>(v21892)
  t822 = extract<39:32>(v21892)
  t823 = extract<31:24>(v21892)
  t824 = extract<23:16>(v21892)
  t825 = extract<15:8>(v21892)
  t826 = (v22816 - v22818)
  t827 = (v22816 - v22848)
  t828 = extract<63:56>(v22915)
  t829 = extract<55:48>(v22915)
  t830 = extract<47:40>(v22915)
  t831 = extract<39:32>(v22915)
  t832 = extract<31:24>(v22915)
  t833 = extract<23:16>(v22915)
  t834 = extract<15:8>(v22915)
  t835 = (v22816 - v22930)
  t836 = extract<63:56>(v22997)
  t837 = extract<55:48>(v22997)
  t838 = extract<47:40>(v22997)
  t839 = extract<39:32>(v22997)
  t840 = extract<31:24>(v22997)
  t841 = extract<23:16>(v22997)
  t842 = extract<15:8>(v22997)
  t843 = (v22816 - v23012)
  t844 = ((v23016 == 1) ? 0x1 : 0x0)
  t845 = (v22816 - v23026)
  t846 = (((~(v23037) & ~(v23041)) == 1) ? 0x1 : 0x0)
  t847 = extract<31:0>(v23043)
  t848 = extract<31:0>(v22816)
  t849 = (v23156 & extract<31:0>(v23043))
  t850 = extract<63:56>(v23160)
  t851 = extract<55:48>(v23160)
  t852 = extract<47:40>(v23160)
  t853 = extract<39:32>(v23160)
  t854 = extract<31:24>(v23159)
  t855 = extract<23:16>(v23159)
  t856 = extract<15:8>(v23159)
  t857 = extract<63:56>(v23546)
  t858 = extract<55:48>(v23546)
  t859 = extract<47:40>(v23546)
  t860 = extract<39:32>(v23546)
  t861 = extract<31:24>(v23546)
  t862 = extract<23:16>(v23546)
  t863 = extract<15:8>(v23546)
  t864 = (extract<7:0>(v22816) & (((~(v22859) & ~(v22863)) == 1) ? 0x1 : 0x0))
  t865 = (v23725 - v23732)
  t866 = (((v23663 == 1) ? 0x1 : 0x0) & (((~(v22859) & ~(v22863)) == 1) ? 0x1 : 0x0))
  t867 = zext<?>(v23746)
  t868 = (extract<31:0>(v23744) & v23747)
  t869 = extract<63:56>(v23751)
  t870 = extract<55:48>(v23751)
  t871 = extract<47:40>(v23751)
  t872 = extract<39:32>(v23751)
  t873 = extract<31:24>(v23750)
  t874 = extract<23:16>(v23750)
  t875 = extract<15:8>(v23750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140112e92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411e62ba: mov rbp, rsp
    rbp = v2770;

    // 0x1411e62c4: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1411e62cc: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1411e6304: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1411e633b: mov r8, r9
    r8 = v2852;

    // 0x1411e633e: xor r8, rdi
    r8 = t1;

    // 0x1411e6341: imul r8, rdi
    r8 = t2;

    // 0x1411e6345: mov rcx, r8
    rcx = v2914;

    // 0x1411e6348: shr rcx, 0x3c
    rcx = t3;

    // 0x1411e634c: mov rdx, r8
    rdx = v2914;

    // 0x1411e634f: shr rdx, 0x20
    rdx = t4;

    // 0x1411e6353: shr rdx, cl
    rdx = t5;

    // 0x1411e6363: mov r15, rcx
    r15 = v2945;

    // 0x1411e636a: xor rdx, r8
    rdx = t6;

    // 0x1411e636d: imul rdx, rdi
    rdx = t7;

    // 0x1411e637b: mov rdi, r9
    rdi = v2852;

    // 0x1411e637e: xor rdi, rsi
    rdi = t8;

    // 0x1411e6381: imul rdi, rsi
    rdi = t9;

    // 0x1411e6385: mov rcx, rdi
    rcx = v2988;

    // 0x1411e6388: shr rcx, 0x3c
    rcx = t10;

    // 0x1411e638c: mov r8, rdi
    r8 = v2988;

    // 0x1411e638f: shr r8, 0x20
    r8 = t11;

    // 0x1411e6393: shr r8, cl
    r8 = t12;

    // 0x1411e6396: xor r8, rdi
    r8 = t13;

    // 0x1411e6399: imul r8, rsi
    r8 = t14;

    // 0x1411e639d: xor rdx, r8
    rdx = t15;

    // 0x1411e63a0: mov rbx, r8
    rbx = v3024;

    // 0x1411e63ad: mov rdi, r9
    rdi = v2852;

    // 0x1411e63b7: xor rdi, rsi
    rdi = t16;

    // 0x1411e63ba: imul rdi, rsi
    rdi = t17;

    // 0x1411e63be: mov rcx, rdi
    rcx = v3059;

    // 0x1411e63c1: shr rcx, 0x3c
    rcx = t18;

    // 0x1411e63c5: mov r8, rdi
    r8 = v3059;

    // 0x1411e63c8: shr r8, 0x20
    r8 = t19;

    // 0x1411e63cc: shr r8, cl
    r8 = t20;

    // 0x1411e63d9: xor rcx, rdx
    rcx = t21;

    // 0x1411e63dc: xor r8, rdi
    r8 = t22;

    // 0x1411e63df: imul r8, rsi
    r8 = t23;

    // 0x1411e63e3: xor r8, rbx
    r8 = t24;

    // 0x1411e63f7: xor rsi, r8
    rsi = t25;

    // 0x1411e6407: or rsi, rcx
    rsi = t26;

    // 0x1411e640a: sete dl
    rdx = t27;

    // 0x1411e6417: mov rdi, r9
    rdi = v2852;

    // 0x1411e641a: xor rdi, rsi
    rdi = t28;

    // 0x1411e641d: imul rdi, rsi
    rdi = t29;

    // 0x1411e6421: mov rcx, rdi
    rcx = v3183;

    // 0x1411e6424: shr rcx, 0x3c
    rcx = t30;

    // 0x1411e6428: mov r8, rdi
    r8 = v3183;

    // 0x1411e642b: shr r8, 0x20
    r8 = t31;

    // 0x1411e642f: shr r8, cl
    r8 = t32;

    // 0x1411e6432: xor r8, rdi
    r8 = t33;

    // 0x1411e6435: imul r8, rsi
    r8 = t34;

    // 0x1411e6439: xor r8, rbx
    r8 = t35;

    // 0x1411e644e: sete cl
    rcx = t36;

    // 0x1411e6451: and ecx, edx
    rcx = t37;

    // 0x1411e6453: mov rbx, rcx
    rbx = v3245;

    // 0x1411e6469: mov r8, rax
    r8 = v3256;

    // 0x1411e6473: mov rcx, r8
    rcx = v3269;

    // 0x1411e647a: mov rdx, r8
    rdx = v3269;

    // 0x1411e64a6: mov rdi, rax
    rdi = v3256;

    // 0x1411e64b0: mov rcx, rdi
    rcx = v3341;

    // 0x1411e64b7: mov r8, rdi
    r8 = v3341;

    // 0x1411e64e2: mov r9, rax
    r9 = v3256;

    // 0x1411e64ec: mov rcx, r9
    rcx = v3409;

    // 0x1411e64f3: mov rdi, r9
    rdi = v3409;

    // 0x1411e6511: mov r9, rax
    r9 = v3256;

    // 0x1411e651b: mov rcx, r9
    rcx = v3467;

    // 0x1411e6522: mov r10, r9
    r10 = v3467;

    // 0x1411e6550: mov r10, rbx
    r10 = v3252;

    // 0x1411e6553: mov rdi, rbx
    rdi = v3252;

    // 0x1411e6556: imul rdi, r15
    rdi = t38;

    // 0x1411e655a: add rdi, r11
    rdi = t39;

    // 0x1411e657e: mov rcx, rax
    rcx = v3588;

    // 0x1411e6585: mov r9, rax
    r9 = v3588;

    // 0x1411e65bf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411e65c3: add rax, rcx
    rax = v3682;

    // 0x1411e65cd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411e65d6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1411e65e2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1411e65f1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411e6600: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411e660c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1411e661b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1411e6638: mov rdx, rcx
    rdx = v3794;

    // 0x1411e664a: mov rdi, rdx
    rdi = v3833;

    // 0x1411e6651: or rax, rdi
    rax = v3800;

    // 0x1411e667c: or rax, rcx
    rax = v3899;

    // 0x1411e6686: mov rcx, r12
    rcx = v3913;

    // 0x1411e668f: imul rcx, r10
    rcx = t40;

    // 0x1411e6693: mov r11, r10
    r11 = v3532;

    // 0x1411e669a: add rcx, rax
    rcx = t41;

    // 0x1411e66bc: mov rdx, rcx
    rdx = v3977;

    // 0x1411e66bf: mov rsi, rcx
    rsi = v3977;

    // 0x1411e66c2: xor rdx, rax
    rdx = v3984;

    // 0x1411e66c9: mov rcx, rdx
    rcx = v3997;

    // 0x1411e66d0: mov rdi, rdx
    rdi = v3997;

    // 0x1411e66eb: mov rdx, rsi
    rdx = v3988;

    // 0x1411e66ee: mov r8, rsi
    r8 = v3988;

    // 0x1411e66f1: xor rdx, rax
    rdx = v4037;

    // 0x1411e66f8: mov rcx, rdx
    rcx = v4050;

    // 0x1411e66ff: mov rsi, rdx
    rsi = v4050;

    // 0x1411e6713: mov r9, rdi
    r9 = v4033;

    // 0x1411e672f: mov r10, rcx
    r10 = v4126;

    // 0x1411e6743: mov rsi, r8
    rsi = v4041;

    // 0x1411e6746: xor rsi, rdx
    rsi = v4141;

    // 0x1411e674d: mov rcx, rsi
    rcx = v4152;

    // 0x1411e6754: mov rdi, rsi
    rdi = v4152;

    // 0x1411e678a: mov rbx, rdx
    rbx = v4247;

    // 0x1411e679e: mov rsi, r8
    rsi = v4041;

    // 0x1411e67a1: xor rsi, rdx
    rsi = v4262;

    // 0x1411e67a8: mov rcx, rsi
    rcx = v4273;

    // 0x1411e67af: mov rdi, rsi
    rdi = v4273;

    // 0x1411e67dc: mov r15, rcx
    r15 = v4347;

    // 0x1411e67f0: mov r9, r8
    r9 = v4041;

    // 0x1411e67f3: xor r8, rdi
    r8 = v4362;

    // 0x1411e67fa: mov rcx, r8
    rcx = v4373;

    // 0x1411e6801: mov rsi, r8
    rsi = v4373;

    // 0x1411e6818: mov rax, r9
    rax = v4364;

    // 0x1411e681b: mov r14, r9
    r14 = v4364;

    // 0x1411e681e: xor rax, r8
    rax = v4409;

    // 0x1411e6825: mov rcx, rax
    rcx = v4422;

    // 0x1411e682c: mov r9, rax
    r9 = v4422;

    // 0x1411e6844: mov rax, r9
    rax = v4462;

    // 0x1411e6869: mov r8, r14
    r8 = v4413;

    // 0x1411e6873: xor r8, rsi
    r8 = v4500;

    // 0x1411e687a: mov rcx, r8
    rcx = v4522;

    // 0x1411e6881: mov r9, r8
    r9 = v4522;

    // 0x1411e68c8: mov r8, r14
    r8 = v4413;

    // 0x1411e68cb: xor r8, rdi
    r8 = v4621;

    // 0x1411e68d2: mov rcx, r8
    rcx = v4632;

    // 0x1411e68d9: mov r9, r8
    r9 = v4632;

    // 0x1411e6917: or rax, r11
    rax = v3937;

    // 0x1411e6921: mov rcx, rbx
    rcx = v4249;

    // 0x1411e692a: or rcx, rax
    rcx = t42;

    // 0x1411e692d: mov rsi, rcx
    rsi = v4761;

    // 0x1411e6930: imul rsi, qword ptr [rbp - 0x10]
    rsi = t43;

    // 0x1411e6935: add rsi, qword ptr [rbp - 8]
    rsi = t44;

    // 0x1411e6939: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2850;

    // 0x1411e694f: mov r8, rdi
    r8 = v4788;

    // 0x1411e6961: mov r9, r8
    r9 = v4827;

    // 0x1411e6968: or rsi, r9
    rsi = v4794;

    // 0x1411e6994: or rsi, rdi
    rsi = v4893;

    // 0x1411e699a: imul r12, rcx
    r12 = t45;

    // 0x1411e69a1: add r12, rsi
    r12 = t46;

    // 0x1411e69a4: mov r11, r12
    r11 = v4927;

    // 0x1411e69b1: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x1411e69b8: mov r15, qword ptr [rbp - 0x80]
    r15 = v2865;

    // 0x1411e69bc: mov rdi, r15
    rdi = v4948;

    // 0x1411e69d5: mov r10, rax
    r10 = v4962;

    // 0x1411e69d8: mov rbx, rax
    rbx = v4962;

    // 0x1411e69db: xor r10, r8
    r10 = v4969;

    // 0x1411e69e2: mov rcx, r10
    rcx = v4982;

    // 0x1411e69e9: mov rax, r10
    rax = v4982;

    // 0x1411e6a11: mov r8, rbx
    r8 = v4973;

    // 0x1411e6a14: xor r8, rdi
    r8 = v5032;

    // 0x1411e6a1b: mov rcx, r8
    rcx = v5043;

    // 0x1411e6a22: mov r10, r8
    r10 = v5043;

    // 0x1411e6a54: mov r8, rbx
    r8 = v4973;

    // 0x1411e6a5e: xor r8, rdi
    r8 = v5110;

    // 0x1411e6a65: mov rcx, r8
    rcx = v5132;

    // 0x1411e6a6c: mov r10, r8
    r10 = v5132;

    // 0x1411e6a81: mov r12, rdx
    r12 = v4782;

    // 0x1411e6a87: mov rdx, rax
    rdx = v5028;

    // 0x1411e6ab1: mov r10, rbx
    r10 = v4973;

    // 0x1411e6ab4: xor r10, rdi
    r10 = v5227;

    // 0x1411e6abb: mov rcx, r10
    rcx = v5238;

    // 0x1411e6ac2: mov rbx, r10
    rbx = v5238;

    // 0x1411e6aec: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4329;

    // 0x1411e6afd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4234;

    // 0x1411e6b1c: or rax, qword ptr [rbp - 0x70]
    rax = t47;

    // 0x1411e6b20: or rax, qword ptr [rbp - 0x98]
    rax = v5372;

    // 0x1411e6b27: or rax, rdx
    rax = v5379;

    // 0x1411e6b2a: imul rax, r9
    rax = t48;

    // 0x1411e6b3f: add r10, rax
    r10 = t49;

    // 0x1411e6b53: mov rax, r15
    rax = v4948;

    // 0x1411e6b91: imul rax, qword ptr [rbp - 0x20]
    rax = t50;

    // 0x1411e6b96: mov r9, rax
    r9 = v5490;

    // 0x1411e6b99: mov rdi, rax
    rdi = v5490;

    // 0x1411e6ba3: shr r9, 0x38
    r9 = t51;

    // 0x1411e6bae: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3962;

    // 0x1411e6bc7: mov r13, rdi
    r13 = v5496;

    // 0x1411e6bca: shr r13, 0x1c
    r13 = t52;

    // 0x1411e6bd2: lea eax, [rdi + rsi]
    rax = t53;

    // 0x1411e6bd5: mov edi, eax
    rdi = t53;

    // 0x1411e6bd7: and edi, ebx
    rdi = t54;

    // 0x1411e6be3: seta bl
    rbx = t55;

    // 0x1411e6be6: add r13d, ebx
    r13 = t56;

    // 0x1411e6be9: mov esi, r13d
    rsi = t56;

    // 0x1411e6bec: sub esi, r14d
    rsi = t56;

    // 0x1411e6bef: mov ecx, esi
    rcx = t56;

    // 0x1411e6bf1: and ecx, r8d
    rcx = t57;

    // 0x1411e6bf6: seta dl
    rdx = t58;

    // 0x1411e6c00: sete r13b
    r13 = t59;

    // 0x1411e6c04: and bl, r13b
    rbx = t60;

    // 0x1411e6c07: or bl, dl
    rbx = t61;

    // 0x1411e6c0e: add eax, edx
    rax = t62;

    // 0x1411e6c10: and eax, r8d
    rax = t63;

    // 0x1411e6c17: seta dl
    rdx = t64;

    // 0x1411e6c1a: lea eax, [rsi + rdx]
    rax = t65;

    // 0x1411e6c1d: dec eax
    rax = t66;

    // 0x1411e6c1f: and eax, r8d
    rax = t67;

    // 0x1411e6c24: seta al
    rax = t68;

    // 0x1411e6c27: or dl, al
    rdx = t69;

    // 0x1411e6c2d: lea r13d, [r12 + r9]
    r13 = t70;

    // 0x1411e6c31: sub r13b, r14b
    r13 = t71;

    // 0x1411e6c34: add r13b, bl
    r13 = t72;

    // 0x1411e6c37: add r13b, dl
    r13 = t73;

    // 0x1411e6c3a: sub r9b, r14b
    r9 = v5509;

    // 0x1411e6c3d: add r9b, bl
    r9 = t74;

    // 0x1411e6c40: shl rsi, 0x1c
    rsi = t75;

    // 0x1411e6c44: or rdi, rsi
    rdi = t76;

    // 0x1411e6c47: movzx eax, r9b
    rax = t77;

    // 0x1411e6c4b: shl rax, 0x38
    rax = t78;

    // 0x1411e6c59: and rdi, rcx
    rdi = t79;

    // 0x1411e6c5c: or rdi, rax
    rdi = t80;

    // 0x1411e6c5f: shr r13b, 7
    r13 = t81;

    // 0x1411e6c63: shr r9b, 7
    r9 = t82;

    // 0x1411e6c67: mov ebx, r9d
    rbx = t83;

    // 0x1411e6c6a: xor bl, r13b
    rbx = t84;

    // 0x1411e6c77: mov rsi, rdi
    rsi = v5826;

    // 0x1411e6c7a: xor rsi, rax
    rsi = t85;

    // 0x1411e6c7d: imul rsi, rax
    rsi = t86;

    // 0x1411e6c81: mov rcx, rsi
    rcx = v5868;

    // 0x1411e6c84: shr rcx, 0x3c
    rcx = t87;

    // 0x1411e6c88: mov rdx, rsi
    rdx = v5868;

    // 0x1411e6c8b: shr rdx, 0x20
    rdx = t88;

    // 0x1411e6c8f: shr rdx, cl
    rdx = t89;

    // 0x1411e6c92: and bl, r9b
    rbx = t90;

    // 0x1411e6c98: xor rdx, rsi
    rdx = t91;

    // 0x1411e6c9b: imul rdx, rax
    rdx = t92;

    // 0x1411e6ca9: mov rsi, rdi
    rsi = v5826;

    // 0x1411e6cac: xor rsi, rax
    rsi = t93;

    // 0x1411e6caf: imul rsi, rax
    rsi = t94;

    // 0x1411e6cb3: mov rcx, rsi
    rcx = v5933;

    // 0x1411e6cb6: shr rcx, 0x3c
    rcx = t95;

    // 0x1411e6cba: mov r13, rsi
    r13 = v5933;

    // 0x1411e6cbd: shr r13, 0x20
    r13 = t96;

    // 0x1411e6cc1: shr r13, cl
    r13 = t97;

    // 0x1411e6cc4: xor r13, rsi
    r13 = t98;

    // 0x1411e6cc7: imul r13, rax
    r13 = t99;

    // 0x1411e6ccb: xor rdx, r13
    rdx = t100;

    // 0x1411e6cd8: mov r11, rdi
    r11 = v5826;

    // 0x1411e6cdb: xor r11, r8
    r11 = t101;

    // 0x1411e6cde: imul r11, r8
    r11 = t102;

    // 0x1411e6ce2: mov rcx, r11
    rcx = v5991;

    // 0x1411e6ce5: shr rcx, 0x3c
    rcx = t103;

    // 0x1411e6ce9: mov rax, r11
    rax = v5991;

    // 0x1411e6cec: shr rax, 0x20
    rax = t104;

    // 0x1411e6cf0: shr rax, cl
    rax = t105;

    // 0x1411e6cfd: xor rsi, rdx
    rsi = t106;

    // 0x1411e6d00: xor rax, r11
    rax = t107;

    // 0x1411e6d03: imul rax, r8
    rax = t108;

    // 0x1411e6d07: xor rax, r13
    rax = t109;

    // 0x1411e6d14: xor rdi, rdx
    rdi = t110;

    // 0x1411e6d17: imul rdi, rdx
    rdi = t111;

    // 0x1411e6d1b: mov rcx, rdi
    rcx = v6056;

    // 0x1411e6d1e: shr rcx, 0x3c
    rcx = t112;

    // 0x1411e6d22: mov r8, rdi
    r8 = v6056;

    // 0x1411e6d25: shr r8, 0x20
    r8 = t113;

    // 0x1411e6d29: shr r8, cl
    r8 = t114;

    // 0x1411e6d36: xor rcx, rax
    rcx = t115;

    // 0x1411e6d39: or rcx, rsi
    rcx = t116;

    // 0x1411e6d3c: xor r8, rdi
    r8 = t117;

    // 0x1411e6d3f: imul r8, rdx
    r8 = t118;

    // 0x1411e6d43: xor r8, r13
    r8 = t119;

    // 0x1411e6d50: xor rax, r8
    rax = t120;

    // 0x1411e6d53: or rax, rcx
    rax = t121;

    // 0x1411e6d58: setne al
    rax = t122;

    // 0x1411e6d5d: mov ecx, r9d
    rcx = t123;

    // 0x1411e6d67: movzx r11d, cl
    r11 = t124;

    // 0x1411e6d6f: mov r13, qword ptr [rbp - 0x90]
    r13 = v5359;

    // 0x1411e6d76: or r11, r13
    r11 = t125;

    // 0x1411e6d79: imul r11, r15
    r11 = t126;

    // 0x1411e6d7f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5287;

    // 0x1411e6d90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5214;

    // 0x1411e6da9: mov rax, rdi
    rax = v6238;

    // 0x1411e6db0: mov rcx, rdi
    rcx = v6238;

    // 0x1411e6dc8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3962;

    // 0x1411e6e59: or rdi, rcx
    rdi = v6535;

    // 0x1411e6e6d: or rdi, rsi
    rdi = v6558;

    // 0x1411e6e7a: mov r12, rdi
    r12 = v6565;

    // 0x1411e6e7d: xor r12, r10
    r12 = v6572;

    // 0x1411e6e84: mov rcx, r12
    rcx = v6583;

    // 0x1411e6e8b: mov rsi, r12
    rsi = v6583;

    // 0x1411e6e9f: mov r14, rdi
    r14 = v6565;

    // 0x1411e6ea2: xor r14, r8
    r14 = v6612;

    // 0x1411e6ea9: mov rcx, r14
    rcx = v6623;

    // 0x1411e6eb0: mov r9, r14
    r9 = v6623;

    // 0x1411e6ee2: mov r10, rdi
    r10 = v6565;

    // 0x1411e6ee5: xor r10, rsi
    r10 = v6690;

    // 0x1411e6eec: mov rcx, r10
    rcx = v6701;

    // 0x1411e6ef3: mov r14, r10
    r14 = v6701;

    // 0x1411e6f21: xor rdi, r8
    rdi = v6764;

    // 0x1411e6f28: mov rcx, rdi
    rcx = v6773;

    // 0x1411e6f2f: mov r10, rdi
    r10 = v6773;

    // 0x1411e6f65: mov rax, rcx
    rax = v6870;

    // 0x1411e6f68: mov r14, rcx
    r14 = v6870;

    // 0x1411e6f6b: or rax, r13
    rax = v6185;

    // 0x1411e6f6e: imul rax, r15
    rax = v5455;

    // 0x1411e6f72: sub rax, r11
    rax = t127;

    // 0x1411e6f75: sub r15, r11
    r15 = t128;

    // 0x1411e6f78: mov r9, qword ptr [rbp - 0x60]
    r9 = v3137;

    // 0x1411e6f7c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5425;

    // 0x1411e6f83: add rcx, r11
    rcx = t129;

    // 0x1411e6f86: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6218;

    // 0x1411e6f8e: sub r15, rax
    r15 = v6895;

    // 0x1411e6f91: add rcx, rax
    rcx = v6915;

    // 0x1411e6f9e: add rax, rcx
    rax = t130;

    // 0x1411e6fa1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4727;

    // 0x1411e6fa8: or r10, qword ptr [rbp - 0x28]
    r10 = v6955;

    // 0x1411e6fac: imul r15, r10
    r15 = t131;

    // 0x1411e6fb0: add rax, r15
    rax = t132;

    // 0x1411e6fbd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x1411e6fc4: mov r8, qword ptr [rbp - 0x80]
    r8 = v2865;

    // 0x1411e6fc8: mov rcx, r8
    rcx = v6987;

    // 0x1411e6fce: mov rdi, rdx
    rdi = v6980;

    // 0x1411e6fe5: mov r12, qword ptr [rbp - 0x78]
    r12 = v6172;

    // 0x1411e6fe9: mov rcx, r12
    rcx = v7022;

    // 0x1411e6fec: imul rcx, rdx
    rcx = t133;

    // 0x1411e6ff0: mov rsi, r14
    rsi = v6874;

    // 0x1411e6ff7: sub rsi, rcx
    rsi = t134;

    // 0x1411e6ffa: sub rdx, rcx
    rdx = t135;

    // 0x1411e7000: mov r15, r9
    r15 = v6903;

    // 0x1411e7003: add rcx, rdi
    rcx = t136;

    // 0x1411e700a: sub rdx, rsi
    rdx = v7044;

    // 0x1411e700d: add rcx, rsi
    rcx = v7062;

    // 0x1411e7010: imul rdx, r10
    rdx = t137;

    // 0x1411e701e: add rcx, rsi
    rcx = t138;

    // 0x1411e7021: add rcx, rdx
    rcx = t139;

    // 0x1411e7024: mov r9, qword ptr [rbp - 0x30]
    r9 = v2850;

    // 0x1411e7034: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3768;

    // 0x1411e703b: sub rax, rdi
    rax = t140;

    // 0x1411e7042: add rax, rdi
    rax = v7122;

    // 0x1411e705a: mov rdx, r8
    rdx = v6987;

    // 0x1411e706d: mov rdx, r12
    rdx = v7022;

    // 0x1411e7070: mov r13, r12
    r13 = v7022;

    // 0x1411e7073: imul rdx, rcx
    rdx = t141;

    // 0x1411e7077: mov rsi, r14
    rsi = v6874;

    // 0x1411e707e: sub rsi, rdx
    rsi = t142;

    // 0x1411e7081: sub rcx, rdx
    rcx = t143;

    // 0x1411e7087: add rax, rdx
    rax = t144;

    // 0x1411e708e: sub rcx, rsi
    rcx = v7210;

    // 0x1411e7091: add rax, rsi
    rax = v7226;

    // 0x1411e709e: add rdx, rax
    rdx = t145;

    // 0x1411e70a1: imul rcx, r10
    rcx = t146;

    // 0x1411e70a5: add rdx, rcx
    rdx = t147;

    // 0x1411e70b2: imul rax, qword ptr [rbp - 0x20]
    rax = t148;

    // 0x1411e70b7: add rax, qword ptr [rbp - 0x88]
    rax = v7278;

    // 0x1411e70c2: add rax, qword ptr [rbp - 0xb0]
    rax = v5490;

    // 0x1411e70cd: mov r12, r9
    r12 = v7112;

    // 0x1411e70d8: mov rsi, r13
    rsi = v7190;

    // 0x1411e70db: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2945;

    // 0x1411e70df: imul rsi, rcx
    rsi = t149;

    // 0x1411e70e3: mov rax, r14
    rax = v6874;

    // 0x1411e70ea: sub rax, rsi
    rax = t150;

    // 0x1411e70ed: sub rcx, rsi
    rcx = t151;

    // 0x1411e70f0: add rsi, qword ptr [rbp - 8]
    rsi = t152;

    // 0x1411e70f8: sub rcx, rax
    rcx = v7343;

    // 0x1411e70fb: add rsi, rax
    rsi = v7351;

    // 0x1411e70fe: imul rcx, r10
    rcx = t153;

    // 0x1411e7102: add rsi, rcx
    rsi = t154;

    // 0x1411e7112: mov rdx, r8
    rdx = v6987;

    // 0x1411e7125: mov rdx, r13
    rdx = v7190;

    // 0x1411e7128: imul rdx, rcx
    rdx = t155;

    // 0x1411e712c: mov rdi, r14
    rdi = v6874;

    // 0x1411e7133: sub rdi, rdx
    rdi = t156;

    // 0x1411e7136: sub rcx, rdx
    rcx = t157;

    // 0x1411e7139: mov r9, r15
    r9 = v7060;

    // 0x1411e713f: add rax, rdx
    rax = t158;

    // 0x1411e7142: mov r15, rbx
    r15 = v6923;

    // 0x1411e7149: sub rcx, rdi
    rcx = v7440;

    // 0x1411e714c: add rax, rdi
    rax = v7458;

    // 0x1411e7159: add rdx, rax
    rdx = t159;

    // 0x1411e715c: imul rcx, r10
    rcx = t160;

    // 0x1411e7160: add rdx, rcx
    rdx = t161;

    // 0x1411e7174: mov rdx, r8
    rdx = v6987;

    // 0x1411e7187: mov rdx, r13
    rdx = v7190;

    // 0x1411e718a: imul rdx, rcx
    rdx = t162;

    // 0x1411e718e: mov rdi, r14
    rdi = v6874;

    // 0x1411e7191: mov rbx, r14
    rbx = v6874;

    // 0x1411e719f: sub rdi, rdx
    rdi = t163;

    // 0x1411e71a2: sub rcx, rdx
    rcx = t164;

    // 0x1411e71a8: add rax, rdx
    rax = t165;

    // 0x1411e71af: sub rcx, rdi
    rcx = v7583;

    // 0x1411e71b2: add rax, rdi
    rax = v7599;

    // 0x1411e71bf: add r14, rax
    r14 = t166;

    // 0x1411e71c2: imul rcx, r10
    rcx = t167;

    // 0x1411e71c6: add r14, rcx
    r14 = t168;

    // 0x1411e71d6: mov rdx, r8
    rdx = v6987;

    // 0x1411e71e9: mov rdx, r13
    rdx = v7190;

    // 0x1411e71ec: imul rdx, rcx
    rdx = t169;

    // 0x1411e71f0: mov rdi, rbx
    rdi = v7558;

    // 0x1411e71f7: sub rdi, rdx
    rdi = t170;

    // 0x1411e71fe: sub rcx, rdx
    rcx = t171;

    // 0x1411e7201: sub rcx, rdi
    rcx = v7702;

    // 0x1411e7204: imul rcx, r10
    rcx = t172;

    // 0x1411e720b: add rax, rdx
    rax = t173;

    // 0x1411e720e: add rax, rdi
    rax = v7730;

    // 0x1411e721b: add rdx, rax
    rdx = t174;

    // 0x1411e721e: add rdx, rcx
    rdx = t175;

    // 0x1411e722f: mov rcx, r11
    rcx = v6978;

    // 0x1411e7253: mov r13, r12
    r13 = v7306;

    // 0x1411e7259: mov rbx, rcx
    rbx = v7821;

    // 0x1411e726a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3656;

    // 0x1411e726e: sub r12, rdx
    r12 = v7841;

    // 0x1411e727b: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4973;

    // 0x1411e7282: xor r10, rax
    r10 = v7853;

    // 0x1411e7289: mov rcx, r10
    rcx = v7864;

    // 0x1411e7290: mov r11, r10
    r11 = v7864;

    // 0x1411e72af: sub rdi, rdx
    rdi = v7905;

    // 0x1411e72b2: sub rdi, r12
    rdi = v7907;

    // 0x1411e72c3: mov rbx, r11
    rbx = v7934;

    // 0x1411e72d0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3755;

    // 0x1411e72d4: mov r8, r15
    r8 = v7945;

    // 0x1411e72d7: xor r8, r11
    r8 = v7943;

    // 0x1411e72de: mov rcx, r8
    rcx = v7956;

    // 0x1411e72e5: mov r10, r8
    r10 = v7956;

    // 0x1411e72f9: xor r15, rdx
    r15 = v7985;

    // 0x1411e7300: mov rcx, r15
    rcx = v7994;

    // 0x1411e7307: mov rax, r15
    rax = v7994;

    // 0x1411e731f: mov rcx, r13
    rcx = v7819;

    // 0x1411e7326: mov r9, qword ptr [rbp - 0x10]
    r9 = v7502;

    // 0x1411e7338: imul r13, qword ptr [rbp - 0x20]
    r13 = t176;

    // 0x1411e7341: mov rsi, qword ptr [rsi + r8]
    rsi = v7294;

    // 0x1411e7345: add rsi, r13
    rsi = t177;

    // 0x1411e7353: mov rdx, qword ptr [rbp - 8]
    rdx = v7756;

    // 0x1411e735f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6172;

    // 0x1411e7363: and sil, cl
    rsi = t178;

    // 0x1411e737c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6218;

    // 0x1411e7386: mov r11, rcx
    r11 = v8045;

    // 0x1411e7389: sub rbx, qword ptr [rbp - 0x38]
    rbx = v7941;

    // 0x1411e7399: sub rbx, rcx
    rbx = v8166;

    // 0x1411e73da: mov r8, qword ptr [rbp - 0x40]
    r8 = v3755;

    // 0x1411e73de: mov rax, r8
    rax = v8269;

    // 0x1411e73e1: xor rax, rsi
    rax = v8267;

    // 0x1411e73e8: mov rcx, rax
    rcx = v8280;

    // 0x1411e73ef: mov r15, rax
    r15 = v8280;

    // 0x1411e7420: mov rsi, qword ptr [r9 + rcx]
    rsi = v7294;

    // 0x1411e742b: mov rsi, qword ptr [r14 + rcx]
    rsi = v7294;

    // 0x1411e7436: mov r9, rcx
    r9 = v8361;

    // 0x1411e7446: mov r14, r8
    r14 = v8269;

    // 0x1411e7449: xor r14, rsi
    r14 = v8393;

    // 0x1411e7450: mov rcx, r14
    rcx = v8404;

    // 0x1411e7457: mov r15, r14
    r15 = v8404;

    // 0x1411e7461: mov rcx, qword ptr [rbp - 8]
    rcx = v8092;

    // 0x1411e7465: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7796;

    // 0x1411e7499: mov rdi, r8
    rdi = v8269;

    // 0x1411e749c: xor rdi, rsi
    rdi = v8495;

    // 0x1411e74a3: mov rcx, rdi
    rcx = v8506;

    // 0x1411e74aa: mov r14, rdi
    r14 = v8506;

    // 0x1411e74c8: mov r11, qword ptr [rbp - 0x38]
    r11 = v3656;

    // 0x1411e74cc: sub r14, r11
    r14 = v8571;

    // 0x1411e74d3: mov rax, r14
    rax = v8580;

    // 0x1411e74d6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8185;

    // 0x1411e74da: sub rax, rdx
    rax = v8599;

    // 0x1411e74dd: mov r15, qword ptr [rbp - 0x130]
    r15 = v8216;

    // 0x1411e74e4: sub rax, r15
    rax = v8603;

    // 0x1411e74f4: mov rax, qword ptr [rbp - 0x18]
    rax = v8146;

    // 0x1411e74fe: mov r8, rax
    r8 = v8633;

    // 0x1411e7509: sub rbx, r15
    rbx = v8198;

    // 0x1411e750c: sub rbx, rdi
    rbx = v8657;

    // 0x1411e7519: mov r10, qword ptr [rbp - 0x118]
    r10 = v4413;

    // 0x1411e7520: mov r14, r10
    r14 = v8675;

    // 0x1411e7523: xor r14, rax
    r14 = v8673;

    // 0x1411e752a: mov rcx, r14
    rcx = v8686;

    // 0x1411e7531: mov rsi, r14
    rsi = v8686;

    // 0x1411e755a: sub rsi, r11
    rsi = v8736;

    // 0x1411e7564: mov rbx, rsi
    rbx = v8747;

    // 0x1411e7567: sub rbx, rdx
    rbx = v8766;

    // 0x1411e756a: sub rbx, r15
    rbx = v8768;

    // 0x1411e756d: sub rbx, r9
    rbx = v8776;

    // 0x1411e7570: sub rbx, rdi
    rbx = v8784;

    // 0x1411e757d: mov rax, r10
    rax = v8675;

    // 0x1411e7580: xor rax, r8
    rax = v8800;

    // 0x1411e7587: mov rcx, rax
    rcx = v8811;

    // 0x1411e758e: mov rsi, rax
    rsi = v8811;

    // 0x1411e75b3: mov rax, qword ptr [rbp - 0x28]
    rax = v5325;

    // 0x1411e75b7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2850;

    // 0x1411e75c5: sub rsi, r11
    rsi = v8861;

    // 0x1411e75cf: sub rsi, rdx
    rsi = v8894;

    // 0x1411e75d2: sub rsi, r15
    rsi = v8913;

    // 0x1411e75d5: sub rsi, r9
    rsi = v8921;

    // 0x1411e75d8: sub rsi, rdi
    rsi = v8929;

    // 0x1411e75db: sub rsi, r10
    rsi = v8937;

    // 0x1411e75f5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2852;

    // 0x1411e75fc: xor rsi, rax
    rsi = t179;

    // 0x1411e75ff: imul rsi, rax
    rsi = t180;

    // 0x1411e7603: mov rcx, rsi
    rcx = v8974;

    // 0x1411e7606: shr rcx, 0x3c
    rcx = t181;

    // 0x1411e760a: mov r8, rsi
    r8 = v8974;

    // 0x1411e760d: shr r8, 0x20
    r8 = t182;

    // 0x1411e7611: shr r8, cl
    r8 = t183;

    // 0x1411e7614: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4709;

    // 0x1411e761d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3532;

    // 0x1411e7627: xor r8, rsi
    r8 = t184;

    // 0x1411e762a: imul r8, rax
    r8 = t185;

    // 0x1411e762e: xor r8, qword ptr [rbp - 0xe8]
    r8 = t186;

    // 0x1411e7635: sub r8, r11
    r8 = v9043;

    // 0x1411e763f: mov rax, r8
    rax = v9050;

    // 0x1411e7642: sub rax, qword ptr [rbp - 0x60]
    rax = v9069;

    // 0x1411e764a: mov r8, rcx
    r8 = v9005;

    // 0x1411e7654: sub rax, r15
    rax = v9071;

    // 0x1411e7657: sub rax, r9
    rax = v9096;

    // 0x1411e765a: sub rax, rdi
    rax = v9104;

    // 0x1411e765d: sub rax, r10
    rax = v9112;

    // 0x1411e7660: sub rax, r14
    rax = v9120;

    // 0x1411e766d: add rcx, rax
    rcx = t187;

    // 0x1411e7670: add r12, qword ptr [rbp - 0x120]
    r12 = v3684;

    // 0x1411e7677: add r12, qword ptr [rbp - 0x138]
    r12 = v9146;

    // 0x1411e767e: add r12, r15
    r12 = v9154;

    // 0x1411e7681: add r12, rdi
    r12 = v9162;

    // 0x1411e7684: add r12, r9
    r12 = v9170;

    // 0x1411e7687: add r12, r10
    r12 = v9178;

    // 0x1411e768a: add r12, r14
    r12 = v9186;

    // 0x1411e769e: add rax, rcx
    rax = v9204;

    // 0x1411e76c1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3703;

    // 0x1411e76c5: imul rsi, rbx
    rsi = t188;

    // 0x1411e76c9: mov r14, qword ptr [rbp - 0x148]
    r14 = v8067;

    // 0x1411e76d0: mov r10, r14
    r10 = v9249;

    // 0x1411e76d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v7821;

    // 0x1411e76db: add rsi, r10
    rsi = v9245;

    // 0x1411e76e8: imul rcx, rbx
    rcx = t189;

    // 0x1411e76ec: sub rcx, r10
    rcx = v9269;

    // 0x1411e76ef: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8116;

    // 0x1411e76f6: mov rax, r15
    rax = v9281;

    // 0x1411e76fd: add r10, rax
    r10 = v9285;

    // 0x1411e7700: sub r13, r10
    r13 = v8059;

    // 0x1411e7703: add r13, rdx
    r13 = v9297;

    // 0x1411e7710: imul r9, rbx
    r9 = t190;

    // 0x1411e771e: imul rdi, rbx
    rdi = t191;

    // 0x1411e7722: mov rdx, r14
    rdx = v9249;

    // 0x1411e7725: sub rdx, r10
    rdx = v9325;

    // 0x1411e7728: sub r9, r10
    r9 = v9315;

    // 0x1411e772b: sub rdi, r10
    rdi = v9321;

    // 0x1411e772e: mov r14, qword ptr [rbp - 0x18]
    r14 = v8146;

    // 0x1411e7736: mov r10, rdx
    r10 = v9353;

    // 0x1411e7739: add rdx, rax
    rdx = v9285;

    // 0x1411e773c: sub rcx, rdx
    rcx = v9273;

    // 0x1411e773f: add rax, rsi
    rax = v9259;

    // 0x1411e7742: sub r9, r10
    r9 = v9335;

    // 0x1411e7745: sub r13, r10
    r13 = v9305;

    // 0x1411e7748: sub rdi, r10
    rdi = v9343;

    // 0x1411e774b: add rax, r10
    rax = v9375;

    // 0x1411e774e: mov rsi, qword ptr [rbp - 8]
    rsi = v8542;

    // 0x1411e7756: sub r13, r9
    r13 = v9391;

    // 0x1411e7759: sub rdi, r9
    rdi = v9399;

    // 0x1411e775c: sub rcx, r9
    rcx = v9367;

    // 0x1411e775f: add rax, r9
    rax = v9407;

    // 0x1411e7762: mov r12, qword ptr [rbp - 0x10]
    r12 = v8633;

    // 0x1411e776a: sub rdi, r13
    rdi = v9429;

    // 0x1411e776d: sub rcx, r13
    rcx = v9437;

    // 0x1411e7770: add rax, r13
    rax = v9445;

    // 0x1411e7773: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8872;

    // 0x1411e7777: or rdx, r8
    rdx = v9083;

    // 0x1411e7782: sub rcx, rdi
    rcx = v9467;

    // 0x1411e7785: add rax, rdi
    rax = v9475;

    // 0x1411e7788: mov r13, qword ptr [rbp - 0x70]
    r13 = v9014;

    // 0x1411e7790: add rax, rcx
    rax = v9515;

    // 0x1411e779d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3716;

    // 0x1411e77a4: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8376;

    // 0x1411e77ab: sub rdi, r10
    rdi = t192;

    // 0x1411e77ae: or rsi, r13
    rsi = v9523;

    // 0x1411e77b1: or rsi, rdx
    rsi = v9485;

    // 0x1411e77b4: or rsi, r12
    rsi = v9453;

    // 0x1411e77bd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5359;

    // 0x1411e77d4: or rdx, rsi
    rdx = v9603;

    // 0x1411e77d7: imul rdx, rdi
    rdx = v9545;

    // 0x1411e77db: add rdx, r10
    rdx = t193;

    // 0x1411e77de: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6980;

    // 0x1411e7803: mov r9, qword ptr [rbp - 0x178]
    r9 = v3742;

    // 0x1411e780a: mov r8, r9
    r8 = v9651;

    // 0x1411e780d: imul r8, rdi
    r8 = t194;

    // 0x1411e7811: add r10, r8
    r10 = t195;

    // 0x1411e781e: imul r8, r9
    r8 = t196;

    // 0x1411e7825: imul rdi, r9
    rdi = t197;

    // 0x1411e7829: mov r9, r11
    r9 = v9253;

    // 0x1411e7830: add r8, r9
    r8 = v9669;

    // 0x1411e7833: sub rdi, r9
    rdi = v9680;

    // 0x1411e7836: sub r10, r9
    r10 = v9659;

    // 0x1411e7839: mov r9, r15
    r9 = v9281;

    // 0x1411e7840: add r8, r9
    r8 = v9690;

    // 0x1411e7843: sub r10, r9
    r10 = v9706;

    // 0x1411e7846: sub rdi, r9
    rdi = v9698;

    // 0x1411e784d: add r8, r10
    r8 = v9720;

    // 0x1411e7850: sub rdi, r10
    rdi = v9736;

    // 0x1411e7857: add rdi, r8
    rdi = v9748;

    // 0x1411e7876: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4247;

    // 0x1411e7888: mov r8, qword ptr [rbp - 0x158]
    r8 = v4347;

    // 0x1411e7898: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8475;

    // 0x1411e78aa: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x1411e78b1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9216;

    // 0x1411e78c7: setne al
    rax = t198;

    // 0x1411e78dd: mov r12, r13
    r12 = v9523;

    // 0x1411e78ea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3755;

    // 0x1411e78f6: add rcx, rdx
    rcx = v9951;

    // 0x1411e790e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3781;

    // 0x1411e7915: imul rdx, r8
    rdx = t199;

    // 0x1411e7919: mov rdi, r11
    rdi = v9253;

    // 0x1411e792a: mov r10, rdi
    r10 = v9992;

    // 0x1411e7931: add r10, rdx
    r10 = v9986;

    // 0x1411e7942: imul rcx, r8
    rcx = t200;

    // 0x1411e7946: imul r8, rsi
    r8 = t201;

    // 0x1411e794a: add rcx, rdi
    rcx = v10018;

    // 0x1411e794d: add r8, rdi
    r8 = v10022;

    // 0x1411e7950: mov rax, r15
    rax = v9281;

    // 0x1411e7957: add r10, rax
    r10 = v10004;

    // 0x1411e795a: sub r8, rax
    r8 = v10034;

    // 0x1411e7964: sub rcx, rax
    rcx = v10026;

    // 0x1411e7984: sub rax, qword ptr [rbp - 0x38]
    rax = v10091;

    // 0x1411e7988: mov rdx, rax
    rdx = v10093;

    // 0x1411e798b: mov rax, qword ptr [rbp - 0x100]
    rax = v2852;

    // 0x1411e7992: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8363;

    // 0x1411e7999: sub r9, rax
    r9 = t202;

    // 0x1411e799c: mov r8, r9
    r8 = v10107;

    // 0x1411e79a3: mov rsi, r11
    rsi = v9253;

    // 0x1411e79b4: mov rdi, r15
    rdi = v9281;

    // 0x1411e79c9: add r15, rsi
    r15 = v10146;

    // 0x1411e79cc: mov rdx, rsi
    rdx = v10125;

    // 0x1411e79d7: mov rsi, rdi
    rsi = v10129;

    // 0x1411e79da: lea rdi, [r8 + rax]
    rdi = v10103;

    // 0x1411e79e2: sub r14, rdi
    r14 = t203;

    // 0x1411e79e9: add r8, rsi
    r8 = v10196;

    // 0x1411e79ec: sub r9, r8
    r9 = v10107;

    // 0x1411e79ef: mov r13, qword ptr [rbp - 0x18]
    r13 = v8146;

    // 0x1411e7a05: sub rdx, r15
    rdx = v10156;

    // 0x1411e7a0c: add rax, rdx
    rax = v10222;

    // 0x1411e7a13: mov r15, rax
    r15 = v10255;

    // 0x1411e7a16: or r13, qword ptr [rbp - 8]
    r13 = v8542;

    // 0x1411e7a1a: mov rax, qword ptr [rbp - 0xf8]
    rax = v10056;

    // 0x1411e7a25: add r10, r13
    r10 = v10048;

    // 0x1411e7a28: sub rcx, r13
    rcx = v10075;

    // 0x1411e7a2b: sub rax, r13
    rax = v10268;

    // 0x1411e7a2e: mov r13, rcx
    r13 = v10282;

    // 0x1411e7a36: add r10, r13
    r10 = v10274;

    // 0x1411e7a39: sub rax, r13
    rax = v10290;

    // 0x1411e7a3c: sub rcx, r13
    rcx = v10282;

    // 0x1411e7a44: add r10, rax
    r10 = v10304;

    // 0x1411e7a47: sub rcx, rax
    rcx = v10320;

    // 0x1411e7a4e: add rcx, r10
    rcx = v10332;

    // 0x1411e7a51: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x1411e7a69: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4413;

    // 0x1411e7a70: mov rdx, rdi
    rdx = v10375;

    // 0x1411e7a73: xor rdx, r12
    rdx = v10373;

    // 0x1411e7a7a: mov rcx, rdx
    rcx = v10386;

    // 0x1411e7a81: mov r13, rdx
    r13 = v10386;

    // 0x1411e7a8b: sub r14, rsi
    r14 = v10188;

    // 0x1411e7a8e: sub r14, r9
    r14 = v10415;

    // 0x1411e7a9b: xor rdi, r10
    rdi = v10431;

    // 0x1411e7aa2: mov rcx, rdi
    rcx = v10440;

    // 0x1411e7aa9: mov rax, rdi
    rax = v10440;

    // 0x1411e7ae2: mov rax, r8
    rax = v10513;

    // 0x1411e7ae5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2852;

    // 0x1411e7aec: sub r8, rdx
    r8 = t204;

    // 0x1411e7aef: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5473;

    // 0x1411e7af6: add rdi, r8
    rdi = v10525;

    // 0x1411e7af9: add rcx, r8
    rcx = t205;

    // 0x1411e7afc: imul rbx, rdx
    rbx = t206;

    // 0x1411e7b00: sub rax, r9
    rax = v10521;

    // 0x1411e7b03: add rbx, rax
    rbx = v10551;

    // 0x1411e7b06: mov r12, qword ptr [rbp - 8]
    r12 = v8542;

    // 0x1411e7b0e: sub r14, rax
    r14 = v10423;

    // 0x1411e7b11: mov r13, qword ptr [rbp - 0x10]
    r13 = v8633;

    // 0x1411e7b19: sub rdi, r9
    rdi = v10535;

    // 0x1411e7b1c: sub rdi, rax
    rdi = v10591;

    // 0x1411e7b1f: sub rdi, r14
    rdi = v10599;

    // 0x1411e7b22: mov r8, qword ptr [rbp - 0x28]
    r8 = v8872;

    // 0x1411e7b2a: sub rcx, r9
    rcx = v10543;

    // 0x1411e7b2d: sub rcx, rax
    rcx = v10621;

    // 0x1411e7b30: sub rcx, r14
    rcx = v10629;

    // 0x1411e7b33: sub rcx, rdi
    rcx = v10637;

    // 0x1411e7b40: add rdx, rcx
    rdx = t207;

    // 0x1411e7b43: add rsi, qword ptr [rbp - 0x68]
    rsi = v10175;

    // 0x1411e7b47: add rsi, r9
    rsi = v10663;

    // 0x1411e7b4a: sub rbx, rax
    rbx = v10563;

    // 0x1411e7b4d: add rsi, rax
    rsi = v10671;

    // 0x1411e7b50: sub rbx, r14
    rbx = v10679;

    // 0x1411e7b53: add rsi, r14
    rsi = v10687;

    // 0x1411e7b56: sub rbx, rdi
    rbx = v10695;

    // 0x1411e7b59: add rsi, rdi
    rsi = v10703;

    // 0x1411e7b5c: mov r9, qword ptr [rbp - 0x98]
    r9 = v9005;

    // 0x1411e7b67: sub rbx, rdx
    rbx = v10711;

    // 0x1411e7b6a: add rsi, rdx
    rsi = v10719;

    // 0x1411e7b6d: mov r10, qword ptr [rbp - 0x70]
    r10 = v9014;

    // 0x1411e7b75: add rsi, rbx
    rsi = v10741;

    // 0x1411e7b78: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2673;

    // 0x1411e7b86: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8580;

    // 0x1411e7b8a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10131;

    // 0x1411e7b8e: sub rcx, rdx
    rcx = v10776;

    // 0x1411e7ba2: add rax, rdx
    rax = v10778;

    // 0x1411e7ba5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8166;

    // 0x1411e7ba9: sub rdx, rax
    rdx = v10810;

    // 0x1411e7bbd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8747;

    // 0x1411e7bc4: sub rdx, rax
    rdx = v10834;

    // 0x1411e7bc7: sub rdx, rcx
    rdx = v10836;

    // 0x1411e7bca: mov rsi, rdx
    rsi = v10844;

    // 0x1411e7bde: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8894;

    // 0x1411e7be5: sub rsi, rax
    rsi = v10868;

    // 0x1411e7be8: sub rsi, rcx
    rsi = v10870;

    // 0x1411e7beb: sub rsi, rdx
    rsi = v10878;

    // 0x1411e7bee: mov rdi, rsi
    rdi = v10886;

    // 0x1411e7c02: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9050;

    // 0x1411e7c09: sub rdi, rax
    rdi = v10910;

    // 0x1411e7c0c: sub rdi, rcx
    rdi = v10912;

    // 0x1411e7c0f: sub rdi, rdx
    rdi = v10920;

    // 0x1411e7c12: sub rdi, rsi
    rdi = v10928;

    // 0x1411e7c15: mov r8, rdi
    r8 = v10936;

    // 0x1411e7c22: add rdi, r8
    rdi = t208;

    // 0x1411e7c25: add rax, qword ptr [rbp - 0x120]
    rax = v3684;

    // 0x1411e7c2c: add rax, rcx
    rax = v10956;

    // 0x1411e7c2f: add rax, rdx
    rax = v10964;

    // 0x1411e7c32: add rax, rsi
    rax = v10972;

    // 0x1411e7c46: add rcx, rdi
    rcx = v10990;

    // 0x1411e7c50: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10228;

    // 0x1411e7c54: sub rsi, r15
    rsi = v11021;

    // 0x1411e7c61: add rax, rsi
    rax = v11031;

    // 0x1411e7c68: sub rsi, rax
    rsi = v11023;

    // 0x1411e7c75: lea rcx, [rsi + rdi]
    rcx = v11053;

    // 0x1411e7c7d: sub rsi, rcx
    rsi = v11045;

    // 0x1411e7c8a: add rdx, rsi
    rdx = v11069;

    // 0x1411e7c92: sub rsi, rdx
    rsi = v11061;

    // 0x1411e7c95: add rsi, rdi
    rsi = v11053;

    // 0x1411e7c9c: add r11, qword ptr [rbp - 0x128]
    r11 = v3729;

    // 0x1411e7ca3: add r11, qword ptr [rbp - 0x40]
    r11 = v11103;

    // 0x1411e7ca7: add r11, r15
    r11 = v11111;

    // 0x1411e7caa: add r11, rax
    r11 = v11119;

    // 0x1411e7cad: add r11, rcx
    r11 = v11127;

    // 0x1411e7cb0: add r11, rdx
    r11 = v11135;

    // 0x1411e7cb3: add r11, rsi
    r11 = v11143;

    // 0x1411e7cc7: mov r12, r14
    r12 = v10763;

    // 0x1411e7cd1: pop rbp
    rbp = v2057;

    // 0x140f9205f: mov rbp, rsp
    rbp = v11192;

    // 0x140f92069: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140f92071: mov r8, qword ptr [r12 + 0xf0]
    r8 = v9961;

    // 0x140f92080: mov r11, qword ptr [r12 + 0x198]
    r11 = v11002;

    // 0x140f920a8: mov rdi, rsi
    rdi = v11257;

    // 0x140f920b5: mov rcx, rax
    rcx = v11263;

    // 0x140f920d3: add rdx, rsi
    rdx = v11306;

    // 0x140f92119: mov rdi, r9
    rdi = v11214;

    // 0x140f9211f: add rsi, rcx
    rsi = v11396;

    // 0x140f9213a: mov rcx, rdi
    rcx = v11394;

    // 0x140f92173: mov r10, r8
    r10 = v11490;

    // 0x140f92176: mov r14, r8
    r14 = v11490;

    // 0x140f92179: xor r10, r9
    r10 = v11492;

    // 0x140f92180: mov rcx, r10
    rcx = v11505;

    // 0x140f92187: mov r8, r10
    r8 = v11505;

    // 0x140f9219e: mov rbx, r14
    rbx = v11496;

    // 0x140f921a1: xor rbx, r10
    rbx = v11541;

    // 0x140f921a8: mov rcx, rbx
    rcx = v11552;

    // 0x140f921af: mov rax, rbx
    rax = v11552;

    // 0x140f921d8: mov r10, r14
    r10 = v11496;

    // 0x140f921db: xor r10, r9
    r10 = v11603;

    // 0x140f921e2: mov rcx, r10
    rcx = v11625;

    // 0x140f921e9: mov rbx, r10
    rbx = v11625;

    // 0x140f9221e: mov r8, r15
    r8 = v11412;

    // 0x140f9223d: mov r10, r14
    r10 = v11496;

    // 0x140f92240: xor r10, r9
    r10 = v11729;

    // 0x140f92247: mov rcx, r10
    rcx = v11740;

    // 0x140f9224e: mov r14, r10
    r14 = v11740;

    // 0x140f92281: add r11, r8
    r11 = v11705;

    // 0x140f9228e: mov rax, qword ptr [rbp - 0x60]
    rax = v11229;

    // 0x140f92299: mov rcx, r15
    rcx = v11412;

    // 0x140f922bc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11475;

    // 0x140f922cd: mov r10, rdi
    r10 = v11907;

    // 0x140f922d0: xor r10, r8
    r10 = v11914;

    // 0x140f922d7: mov rcx, r10
    rcx = v11925;

    // 0x140f922de: mov r9, r10
    r9 = v11925;

    // 0x140f922f5: mov rbx, rdi
    rbx = v11907;

    // 0x140f922f8: xor rbx, r10
    rbx = v11961;

    // 0x140f922ff: mov rcx, rbx
    rcx = v11972;

    // 0x140f92306: mov r14, rbx
    r14 = v11972;

    // 0x140f9231b: mov r15, qword ptr [rbp - 0x38]
    r15 = v11259;

    // 0x140f92333: mov r13, r14
    r13 = v12012;

    // 0x140f9235b: mov rbx, rdi
    rbx = v11907;

    // 0x140f92365: xor rbx, r9
    rbx = v12068;

    // 0x140f9236c: mov rcx, rbx
    rcx = v12090;

    // 0x140f92373: mov r10, rbx
    r10 = v12090;

    // 0x140f9237d: mov rcx, qword ptr [r12]
    rcx = v9855;

    // 0x140f92388: mov rcx, qword ptr [r12 + 8]
    rcx = v9529;

    // 0x140f92394: mov rcx, qword ptr [r12 + 0x30]
    rcx = v9621;

    // 0x140f923ac: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140f923b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140f923c7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140f923f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9768;

    // 0x140f92403: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140f92412: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140f92421: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140f92430: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140f9243f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v10352;

    // 0x140f9244e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10755;

    // 0x140f92467: mov rax, qword ptr [rbp - 0x58]
    rax = v11333;

    // 0x140f924a4: xor rdi, rdx
    rdi = v12399;

    // 0x140f924ab: mov rcx, rdi
    rcx = v12408;

    // 0x140f924b2: mov r9, rdi
    r9 = v12408;

    // 0x140f924f5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11835;

    // 0x140f92517: mov rcx, rdx
    rcx = v12538;

    // 0x140f9251a: mov r9, rdx
    r9 = v12538;

    // 0x140f92521: imul rcx, qword ptr [rbp - 0x20]
    rcx = v11884;

    // 0x140f92531: add r8, rsi
    r8 = v12576;

    // 0x140f92562: mov rdx, rsi
    rdx = v12609;

    // 0x140f92565: mov rdi, rsi
    rdi = v12609;

    // 0x140f92582: or rax, rdx
    rax = v12624;

    // 0x140f92587: mov rdx, rdi
    rdx = v12633;

    // 0x140f925a4: or rax, rdx
    rax = v12735;

    // 0x140f925b4: imul rcx, r9
    rcx = v12751;

    // 0x140f925c1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11475;

    // 0x140f925e2: mov rsi, rax
    rsi = v12809;

    // 0x140f92610: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11229;

    // 0x140f92632: mov rsi, rcx
    rsi = v12911;

    // 0x140f92635: mov r15, rcx
    r15 = v12911;

    // 0x140f92638: xor rsi, rax
    rsi = v12918;

    // 0x140f9263f: mov rcx, rsi
    rcx = v12931;

    // 0x140f92646: mov rdi, rsi
    rdi = v12931;

    // 0x140f9264d: shr rdi, cl
    rdi = v12946;

    // 0x140f92657: mov r8, rdi
    r8 = v12967;

    // 0x140f92664: mov rsi, r15
    rsi = v12922;

    // 0x140f92667: xor rsi, rax
    rsi = v12973;

    // 0x140f9266e: mov rcx, rsi
    rcx = v12984;

    // 0x140f92675: mov rdi, rsi
    rdi = v12984;

    // 0x140f926b9: mov r9, r15
    r9 = v12922;

    // 0x140f926bc: xor r9, rdi
    r9 = v13068;

    // 0x140f926c3: mov rcx, r9
    rcx = v13079;

    // 0x140f926ca: mov rbx, r9
    rbx = v13079;

    // 0x140f9270e: mov rbx, r15
    rbx = v12922;

    // 0x140f92711: xor rbx, rdi
    rbx = v13172;

    // 0x140f92718: mov rcx, rbx
    rcx = v13183;

    // 0x140f9271f: mov r14, rbx
    r14 = v13183;

    // 0x140f9275f: mov r12, r15
    r12 = v12922;

    // 0x140f92762: xor r12, r14
    r12 = v13265;

    // 0x140f92769: mov rcx, r12
    rcx = v13287;

    // 0x140f92770: mov rbx, r12
    rbx = v13287;

    // 0x140f92787: mov r13, r15
    r13 = v12922;

    // 0x140f9278a: xor r13, r12
    r13 = v13323;

    // 0x140f92791: mov rcx, r13
    rcx = v13334;

    // 0x140f92798: mov rax, r13
    rax = v13334;

    // 0x140f927dc: mov r14, r15
    r14 = v12922;

    // 0x140f927df: xor r14, rbx
    r14 = v13411;

    // 0x140f927e6: mov rcx, r14
    rcx = v13433;

    // 0x140f927ed: mov r12, r14
    r12 = v13433;

    // 0x140f927f4: shr r12, cl
    r12 = v13448;

    // 0x140f9282d: mov r14, r15
    r14 = v12922;

    // 0x140f92830: xor r14, rbx
    r14 = v13519;

    // 0x140f92837: mov rcx, r14
    rcx = v13530;

    // 0x140f9283e: mov r12, r14
    r12 = v13530;

    // 0x140f92873: or rdi, r9
    rdi = v13263;

    // 0x140f92876: or r10, qword ptr [rbp - 0x10]
    r10 = v13066;

    // 0x140f9287a: or rdi, r10
    rdi = v13612;

    // 0x140f9287d: mov r9, qword ptr [rbp - 0x30]
    r9 = v11835;

    // 0x140f9289e: or rdi, rax
    rdi = v13626;

    // 0x140f928a1: mov rcx, rdi
    rcx = v13673;

    // 0x140f928a4: imul rcx, qword ptr [rbp - 0x20]
    rcx = v11884;

    // 0x140f928ac: mov r15, qword ptr [rbp - 0x38]
    r15 = v11259;

    // 0x140f928b4: mov rax, qword ptr [rbp - 0x40]
    rax = v11394;

    // 0x140f928bb: add rsi, r10
    rsi = v13702;

    // 0x140f928d6: mov r8, qword ptr [rbp - 0x60]
    r8 = v11229;

    // 0x140f928e9: mov r10, rsi
    r10 = v13720;

    // 0x140f928ec: mov r11, rsi
    r11 = v13720;

    // 0x140f92906: mov rsi, r10
    rsi = v13783;

    // 0x140f9290d: or rsi, r9
    rsi = v13737;

    // 0x140f92910: mov r9, r11
    r9 = v13746;

    // 0x140f9293c: or rsi, r14
    rsi = v13856;

    // 0x140f92949: imul r9, rdi
    r9 = v13872;

    // 0x140f92967: add r12, rcx
    r12 = v13884;

    // 0x140f92972: mov r15, qword ptr [rbp - 0x80]
    r15 = v11855;

    // 0x140f92976: mov rsi, r15
    rsi = v13946;

    // 0x140f92979: mov r13, qword ptr [rbp - 0x48]
    r13 = v11416;

    // 0x140f9298a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v11907;

    // 0x140f92991: mov r9, r10
    r9 = v13962;

    // 0x140f92994: xor r9, rdi
    r9 = v13960;

    // 0x140f9299b: mov rcx, r9
    rcx = v13973;

    // 0x140f929a2: mov rdx, r9
    rdx = v13973;

    // 0x140f929c0: mov r11, rdx
    r11 = v14019;

    // 0x140f929cd: mov rdi, r10
    rdi = v13962;

    // 0x140f929d0: mov rdx, r10
    rdx = v13962;

    // 0x140f929d3: xor rdi, rsi
    rdi = v14025;

    // 0x140f929da: mov rcx, rdi
    rcx = v14038;

    // 0x140f929e1: mov r10, rdi
    r10 = v14038;

    // 0x140f92a0e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v13655;

    // 0x140f92a18: mov r9, r8
    r9 = v14109;

    // 0x140f92a1f: mov r8, r11
    r8 = v14023;

    // 0x140f92a4e: mov r10, rdx
    r10 = v14029;

    // 0x140f92a51: xor r10, rdi
    r10 = v14173;

    // 0x140f92a58: mov rcx, r10
    rcx = v14184;

    // 0x140f92a5f: mov r11, r10
    r11 = v14184;

    // 0x140f92a73: mov rbx, r8
    rbx = v14129;

    // 0x140f92aa7: mov r10, rdx
    r10 = v14029;

    // 0x140f92aaa: xor r10, rdi
    r10 = v14279;

    // 0x140f92ab1: mov rcx, r10
    rcx = v14290;

    // 0x140f92ab8: mov r11, r10
    r11 = v14290;

    // 0x140f92af0: mov r10, r8
    r10 = v14277;

    // 0x140f92afd: or r10, rcx
    r10 = v14380;

    // 0x140f92b00: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12538;

    // 0x140f92b04: or rcx, r10
    rcx = v14405;

    // 0x140f92b07: or rcx, r9
    rcx = v14407;

    // 0x140f92b0a: imul rcx, rax
    rcx = v14004;

    // 0x140f92b2a: add r14, rax
    r14 = v14455;

    // 0x140f92b37: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11229;

    // 0x140f92b45: mov rax, r15
    rax = v13946;

    // 0x140f92b58: mov r11, rdx
    r11 = v14505;

    // 0x140f92b76: mov r8, qword ptr [rbp - 0x130]
    r8 = v12809;

    // 0x140f92bd5: mov r8, qword ptr [rbp - 0x98]
    r8 = v12813;

    // 0x140f92c1b: mov rsi, r8
    rsi = v14684;

    // 0x140f92c21: or rsi, rcx
    rsi = v14802;

    // 0x140f92c35: or rsi, rax
    rsi = v14825;

    // 0x140f92c42: mov rdx, rsi
    rdx = v14841;

    // 0x140f92c45: xor rdx, r8
    rdx = v14848;

    // 0x140f92c4c: mov rcx, rdx
    rcx = v14859;

    // 0x140f92c53: mov rax, rdx
    rax = v14859;

    // 0x140f92c6a: mov r15, rsi
    r15 = v14841;

    // 0x140f92c6d: xor r15, rdi
    r15 = v14895;

    // 0x140f92c74: mov rcx, r15
    rcx = v14906;

    // 0x140f92c7b: mov rdx, r15
    rdx = v14906;

    // 0x140f92c9d: mov r8, rsi
    r8 = v14841;

    // 0x140f92ca0: xor r8, rdi
    r8 = v14957;

    // 0x140f92ca7: mov rcx, r8
    rcx = v14968;

    // 0x140f92cae: mov r15, r8
    r15 = v14968;

    // 0x140f92ce9: xor rsi, rdi
    rsi = v15040;

    // 0x140f92cf0: mov rcx, rsi
    rcx = v15049;

    // 0x140f92cf7: mov r8, rsi
    r8 = v15049;

    // 0x140f92d65: or rsi, r10
    rsi = v14398;

    // 0x140f92d68: imul rsi, r11
    rsi = v14513;

    // 0x140f92d74: mov r12, rax
    r12 = v15207;

    // 0x140f92d77: mov rcx, r8
    rcx = v15129;

    // 0x140f92d85: mov rdi, rcx
    rdi = v15216;

    // 0x140f92d8c: mov rax, qword ptr [rbp - 0x130]
    rax = v12809;

    // 0x140f92e15: or rax, rdx
    rax = v15444;

    // 0x140f92e31: or rax, rcx
    rax = v15478;

    // 0x140f92e4f: mov r14, rax
    r14 = v15485;

    // 0x140f92e52: xor r14, r8
    r14 = v15529;

    // 0x140f92e59: mov rcx, r14
    rcx = v15540;

    // 0x140f92e60: mov r9, r14
    r9 = v15540;

    // 0x140f92e80: mov r14, rax
    r14 = v15485;

    // 0x140f92e83: xor r14, rdi
    r14 = v15594;

    // 0x140f92e8a: mov rcx, r14
    rcx = v15605;

    // 0x140f92e91: mov r8, r14
    r8 = v15605;

    // 0x140f92eaf: mov r15, rax
    r15 = v15485;

    // 0x140f92eb2: xor r15, rdi
    r15 = v15652;

    // 0x140f92eb9: mov rcx, r15
    rcx = v15663;

    // 0x140f92ec0: mov r14, r15
    r14 = v15663;

    // 0x140f92eeb: xor rax, rdi
    rax = v15719;

    // 0x140f92ef2: mov rcx, rax
    rcx = v15728;

    // 0x140f92ef9: mov r9, rax
    r9 = v15728;

    // 0x140f92f3a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12538;

    // 0x140f92f3e: or rbx, qword ptr [rbp - 0x78]
    rbx = v15834;

    // 0x140f92f48: or r10, r11
    r10 = v14398;

    // 0x140f92f4b: mov rax, qword ptr [rbp - 0xe0]
    rax = v14505;

    // 0x140f92f52: imul r10, rax
    r10 = v15859;

    // 0x140f92f5c: mov rdi, rax
    rdi = v15873;

    // 0x140f92f5f: mov rax, qword ptr [rbp - 0xc0]
    rax = v14475;

    // 0x140f92f66: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14528;

    // 0x140f92f77: sub rdi, r10
    rdi = v15881;

    // 0x140f92f7a: add rax, r10
    rax = v15895;

    // 0x140f92f8e: add rcx, rdi
    rcx = v15925;

    // 0x140f92f91: mov r15, qword ptr [rbp - 0x38]
    r15 = v11259;

    // 0x140f92f99: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11394;

    // 0x140f92f9d: mov rax, rdx
    rax = v15885;

    // 0x140f92fa3: add rax, rcx
    rax = v15955;

    // 0x140f92fc5: mov r14, qword ptr [rbp - 0x60]
    r14 = v11229;

    // 0x140f92fcc: mov r10, qword ptr [rbp - 0x80]
    r10 = v11855;

    // 0x140f92fd0: mov rcx, r10
    rcx = v15997;

    // 0x140f92fd6: mov rdi, rdx
    rdi = v15990;

    // 0x140f92fed: mov rax, rsi
    rax = v15951;

    // 0x140f92ffa: mov r8, qword ptr [rbp - 0x98]
    r8 = v15181;

    // 0x140f93001: mov r13, r8
    r13 = v16044;

    // 0x140f93008: mov rsi, r11
    rsi = v15850;

    // 0x140f9300f: sub rsi, r13
    rsi = v16054;

    // 0x140f93012: sub rdx, r13
    rdx = v16024;

    // 0x140f9301c: add r13, rdi
    r13 = v16074;

    // 0x140f93023: sub rdx, rsi
    rdx = v16066;

    // 0x140f93026: add r13, rsi
    r13 = v16093;

    // 0x140f93029: imul rdx, rbx
    rdx = v16105;

    // 0x140f93041: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12262;

    // 0x140f93048: sub r9, rdx
    r9 = t209;

    // 0x140f9304f: add r9, rdx
    r9 = v16154;

    // 0x140f93066: mov r9, r14
    r9 = v15988;

    // 0x140f93069: mov rdi, r10
    rdi = v15997;

    // 0x140f9306c: mov r13, r10
    r13 = v15997;

    // 0x140f9307f: mov rdi, r8
    rdi = v16044;

    // 0x140f93082: mov r14, r8
    r14 = v16044;

    // 0x140f93089: mov r8, r11
    r8 = v15850;

    // 0x140f93090: sub r8, rdi
    r8 = v16230;

    // 0x140f93093: sub rsi, rdi
    rsi = v16212;

    // 0x140f93099: add rdx, rdi
    rdx = v16250;

    // 0x140f930a0: mov rcx, r12
    rcx = v15214;

    // 0x140f930a3: sub rsi, r8
    rsi = v16242;

    // 0x140f930a6: add rdx, r8
    rdx = v16258;

    // 0x140f930b6: imul rsi, rbx
    rsi = v16272;

    // 0x140f930ce: mov rdx, r14
    rdx = v16222;

    // 0x140f930d1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11884;

    // 0x140f930d9: mov rax, r11
    rax = v15850;

    // 0x140f930e0: mov rsi, r11
    rsi = v15850;

    // 0x140f930e7: sub rsi, rdx
    rsi = v16353;

    // 0x140f930ea: sub rdi, rdx
    rdi = v16332;

    // 0x140f930ed: mov r8, rdi
    r8 = v16365;

    // 0x140f930f0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11835;

    // 0x140f930f7: add rdi, rdx
    rdi = v16377;

    // 0x140f930fe: mov r10, rcx
    r10 = v16270;

    // 0x140f93101: sub r8, rsi
    r8 = v16373;

    // 0x140f93104: add rdi, rsi
    rdi = v16385;

    // 0x140f93114: imul r8, rbx
    r8 = v16399;

    // 0x140f9311f: mov r11, qword ptr [rbp - 0x40]
    r11 = v11394;

    // 0x140f93126: add r12, rdx
    r12 = v16443;

    // 0x140f9313a: mov rcx, r13
    rcx = v16200;

    // 0x140f9313d: mov rdi, r13
    rdi = v16200;

    // 0x140f9315d: mov rdi, r14
    rdi = v16222;

    // 0x140f93164: mov r8, rax
    r8 = v16338;

    // 0x140f9316b: sub r8, rdi
    r8 = v16518;

    // 0x140f9316e: sub rsi, rdi
    rsi = v16493;

    // 0x140f93174: add rdx, rdi
    rdx = v16538;

    // 0x140f9317b: mov r13, r10
    r13 = v16397;

    // 0x140f9317e: sub rsi, r8
    rsi = v16530;

    // 0x140f93181: add rdx, r8
    rdx = v16546;

    // 0x140f93191: imul rsi, rbx
    rsi = v16560;

    // 0x140f9319f: add r12, rdi
    r12 = v16602;

    // 0x140f931b6: mov rdi, rcx
    rdi = v16479;

    // 0x140f931b9: mov r10, rcx
    r10 = v16479;

    // 0x140f931d9: mov rdi, r14
    rdi = v16222;

    // 0x140f931e0: mov r12, qword ptr [rbp - 0x28]
    r12 = v15850;

    // 0x140f931e4: mov r8, r12
    r8 = v16675;

    // 0x140f931eb: sub r8, rdi
    r8 = v16679;

    // 0x140f931ee: sub rsi, rdi
    rsi = v16652;

    // 0x140f931f4: add rdx, rdi
    rdx = v16699;

    // 0x140f931fb: sub rsi, r8
    rsi = v16691;

    // 0x140f931fe: add rdx, r8
    rdx = v16707;

    // 0x140f9320e: imul rsi, rbx
    rsi = v16719;

    // 0x140f9321c: add rax, rdi
    rax = v16761;

    // 0x140f93243: mov rdi, r14
    rdi = v16222;

    // 0x140f9324a: mov r8, r12
    r8 = v16675;

    // 0x140f93251: sub r8, rdi
    r8 = v16823;

    // 0x140f93258: sub rsi, rdi
    rsi = v16807;

    // 0x140f9325b: sub rsi, r8
    rsi = v16839;

    // 0x140f9325e: imul rsi, rbx
    rsi = v16847;

    // 0x140f93266: add rdx, rdi
    rdx = v16859;

    // 0x140f93269: add rdx, r8
    rdx = v16867;

    // 0x140f93289: mov r11, r9
    r11 = v16196;

    // 0x140f932b1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v12171;

    // 0x140f932b8: mov r8, rsi
    r8 = v16943;

    // 0x140f932bb: xor r8, rdx
    r8 = t210;

    // 0x140f932be: imul r8, rdx
    r8 = t211;

    // 0x140f932c2: mov rcx, r8
    rcx = v16954;

    // 0x140f932c5: shr rcx, 0x3c
    rcx = t212;

    // 0x140f932c9: mov rdi, r8
    rdi = v16954;

    // 0x140f932cc: shr rdi, 0x20
    rdi = t213;

    // 0x140f932d0: shr rdi, cl
    rdi = t214;

    // 0x140f932dd: mov r10, rsi
    r10 = v16943;

    // 0x140f932e0: mov rbx, rsi
    rbx = v16943;

    // 0x140f932e3: xor r10, r9
    r10 = t215;

    // 0x140f932e6: imul r10, r9
    r10 = t216;

    // 0x140f932ea: mov rcx, r10
    rcx = v16996;

    // 0x140f932ed: shr rcx, 0x3c
    rcx = t217;

    // 0x140f932f1: mov rsi, r10
    rsi = v16996;

    // 0x140f932f4: shr rsi, 0x20
    rsi = t218;

    // 0x140f932f8: shr rsi, cl
    rsi = t219;

    // 0x140f932fb: xor rdi, r8
    rdi = t220;

    // 0x140f932fe: imul rdi, rdx
    rdi = t221;

    // 0x140f93302: xor rsi, r10
    rsi = t222;

    // 0x140f93305: imul rsi, r9
    rsi = t223;

    // 0x140f93309: xor rdi, rsi
    rdi = t224;

    // 0x140f93316: add rdx, rdi
    rdx = t225;

    // 0x140f93323: mov r8, rbx
    r8 = v16987;

    // 0x140f93326: xor r8, rdi
    r8 = t226;

    // 0x140f93329: imul r8, rdi
    r8 = t227;

    // 0x140f9332d: mov rcx, r8
    rcx = v17075;

    // 0x140f93330: shr rcx, 0x3c
    rcx = t228;

    // 0x140f93334: mov r9, r8
    r9 = v17075;

    // 0x140f93337: shr r9, 0x20
    r9 = t229;

    // 0x140f9333b: shr r9, cl
    r9 = t230;

    // 0x140f9333e: xor r9, r8
    r9 = t231;

    // 0x140f93341: imul r9, rdi
    r9 = t232;

    // 0x140f93345: xor r9, rsi
    r9 = t233;

    // 0x140f93352: xor r8, r9
    r8 = t234;

    // 0x140f9335f: mov r9, rbx
    r9 = v16987;

    // 0x140f93362: xor r9, rdi
    r9 = t235;

    // 0x140f93365: imul r9, rdi
    r9 = t236;

    // 0x140f93369: mov rcx, r9
    rcx = v17142;

    // 0x140f9336c: shr rcx, 0x3c
    rcx = t237;

    // 0x140f93370: mov r10, r9
    r10 = v17142;

    // 0x140f93373: shr r10, 0x20
    r10 = t238;

    // 0x140f93377: shr r10, cl
    r10 = t239;

    // 0x140f9337a: xor r10, r9
    r10 = t240;

    // 0x140f9337d: imul r10, rdi
    r10 = t241;

    // 0x140f93381: xor r10, rsi
    r10 = t242;

    // 0x140f9338e: xor rcx, r10
    rcx = t243;

    // 0x140f93391: mov r9, qword ptr [rbp - 0x18]
    r9 = v16135;

    // 0x140f9339d: mov r9, qword ptr [rbp - 0x10]
    r9 = v16302;

    // 0x140f933b5: mov r10, qword ptr [rbp - 0x48]
    r10 = v15129;

    // 0x140f933b9: sub r10, r9
    r10 = v17245;

    // 0x140f933c0: add r10, r9
    r10 = v17232;

    // 0x140f933d7: or rcx, r8
    rcx = t244;

    // 0x140f933da: sete dil
    rdi = t245;

    // 0x140f933e8: mov r9, rbx
    r9 = v16987;

    // 0x140f933eb: xor r9, r8
    r9 = t246;

    // 0x140f933ee: imul r9, r8
    r9 = t247;

    // 0x140f933f2: mov rcx, r9
    rcx = v17320;

    // 0x140f933f5: shr rcx, 0x3c
    rcx = t248;

    // 0x140f933f9: mov r10, r9
    r10 = v17320;

    // 0x140f933fc: shr r10, 0x20
    r10 = t249;

    // 0x140f93400: shr r10, cl
    r10 = t250;

    // 0x140f93403: xor r10, r9
    r10 = t251;

    // 0x140f93406: imul r10, r8
    r10 = t252;

    // 0x140f9340a: xor r10, rsi
    r10 = t253;

    // 0x140f9341d: sete r9b
    r9 = t254;

    // 0x140f9342b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11907;

    // 0x140f93432: xor r8, rsi
    r8 = v17386;

    // 0x140f93439: mov rcx, r8
    rcx = v17397;

    // 0x140f93440: mov r10, r8
    r10 = v17397;

    // 0x140f9344a: and r9d, edi
    r9 = t255;

    // 0x140f9344d: imul r9, rdx
    r9 = t256;

    // 0x140f93466: mov rsi, r15
    rsi = v15945;

    // 0x140f93479: mov r15, rdx
    r15 = v17489;

    // 0x140f93495: sub rdx, r9
    rdx = t257;

    // 0x140f93498: add rdx, 0x10baf5
    rdx = t258;

    // 0x140f934aa: lea r8, [r9 + rdx]
    r8 = v17434;

    // 0x140f934b8: sub r12, r8
    r12 = t259;

    // 0x140f934bb: mov rax, qword ptr [rbp - 0x98]
    rax = v15181;

    // 0x140f934c5: mov r11, rsi
    r11 = v17467;

    // 0x140f934d3: mov rax, r10
    rax = v17449;

    // 0x140f934d6: sub rax, r8
    rax = t260;

    // 0x140f934d9: sub rax, r12
    rax = v17613;

    // 0x140f934e6: add r14, rax
    r14 = t261;

    // 0x140f934ed: sub rax, r14
    rax = v17621;

    // 0x140f934fa: add r9, rax
    r9 = t262;

    // 0x140f93507: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12922;

    // 0x140f9350e: mov rdx, rsi
    rdx = v17663;

    // 0x140f93511: xor rdx, rax
    rdx = v17661;

    // 0x140f93518: mov rcx, rdx
    rcx = v17674;

    // 0x140f9351f: mov rdi, rdx
    rdi = v17674;

    // 0x140f93542: mov rax, rdi
    rax = v17714;

    // 0x140f93545: sub rax, r8
    rax = t263;

    // 0x140f93548: sub rax, r12
    rax = v17738;

    // 0x140f9354b: sub rax, r14
    rax = v17746;

    // 0x140f9354e: sub rax, r9
    rax = v17754;

    // 0x140f93562: mov rdi, rsi
    rdi = v17663;

    // 0x140f93565: xor rdi, rdx
    rdi = v17781;

    // 0x140f9356c: mov rcx, rdi
    rcx = v17792;

    // 0x140f93573: mov rsi, rdi
    rsi = v17792;

    // 0x140f93587: add r15, rax
    r15 = t264;

    // 0x140f9359f: mov rax, qword ptr [rbp - 0xd0]
    rax = v14089;

    // 0x140f935b4: mov rax, rsi
    rax = v17842;

    // 0x140f935b7: sub rax, r8
    rax = t265;

    // 0x140f935ba: sub rax, r12
    rax = v17886;

    // 0x140f935bd: sub rax, r14
    rax = v17894;

    // 0x140f935c0: sub rax, r9
    rax = v17902;

    // 0x140f935c3: sub rax, r15
    rax = v17910;

    // 0x140f935d0: add rcx, rax
    rcx = t266;

    // 0x140f935d3: mov rbx, rcx
    rbx = v17928;

    // 0x140f935e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v11475;

    // 0x140f935e4: mov rdx, r10
    rdx = v17940;

    // 0x140f935e7: xor rdx, r9
    rdx = v17938;

    // 0x140f935ee: mov rcx, rdx
    rcx = v17951;

    // 0x140f935f5: mov rax, rdx
    rax = v17951;

    // 0x140f9360c: mov rdx, r10
    rdx = v17940;

    // 0x140f9360f: xor rdx, rdi
    rdx = v17987;

    // 0x140f93616: mov rcx, rdx
    rcx = v17998;

    // 0x140f9361d: mov rsi, rdx
    rsi = v17998;

    // 0x140f93632: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11229;

    // 0x140f9363c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13655;

    // 0x140f9366d: mov rax, rdx
    rax = v18114;

    // 0x140f93681: mov rdi, r10
    rdi = v17940;

    // 0x140f93684: mov rdx, r10
    rdx = v17940;

    // 0x140f93687: xor rdx, rbx
    rdx = v18129;

    // 0x140f9368e: mov rcx, rdx
    rcx = v18142;

    // 0x140f93695: mov r9, rdx
    r9 = v18142;

    // 0x140f936a6: mov r10, qword ptr [rbp - 0x88]
    r10 = v16168;

    // 0x140f936ad: mov r13, qword ptr [rbp - 0x18]
    r13 = v17200;

    // 0x140f936b6: mov r10, qword ptr [rbp - 0x10]
    r10 = v17217;

    // 0x140f936ba: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v17259;

    // 0x140f936c5: mov r13, rcx
    r13 = v18171;

    // 0x140f936f0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16451;

    // 0x140f93706: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v16610;

    // 0x140f9372e: mov rdx, rdi
    rdx = v18131;

    // 0x140f93731: xor rdx, rax
    rdx = v18294;

    // 0x140f93738: mov rcx, rdx
    rcx = v18305;

    // 0x140f9373f: mov r9, rdx
    r9 = v18305;

    // 0x140f93753: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v16769;

    // 0x140f93762: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v16922;

    // 0x140f93769: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v17278;

    // 0x140f937a0: mov r10, rax
    r10 = v18414;

    // 0x140f937b1: xor rdi, rax
    rdi = v18434;

    // 0x140f937b8: mov rcx, rdi
    rcx = v18443;

    // 0x140f937bf: mov rbx, rdi
    rbx = v18443;

    // 0x140f937d3: sub rbx, r8
    rbx = t267;

    // 0x140f937d6: sub rbx, r12
    rbx = v18490;

    // 0x140f937d9: sub rbx, r14
    rbx = v18498;

    // 0x140f937dc: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v17732;

    // 0x140f937e3: sub rbx, rdi
    rbx = v18506;

    // 0x140f937e6: sub rbx, r15
    rbx = v18516;

    // 0x140f937e9: mov r11, qword ptr [rbp - 0x198]
    r11 = v18075;

    // 0x140f937f0: sub rbx, r11
    rbx = v18524;

    // 0x140f937fd: mov rax, qword ptr [rbp - 0xa0]
    rax = v11907;

    // 0x140f93804: xor rax, rdx
    rax = v18542;

    // 0x140f9380b: mov rcx, rax
    rcx = v18553;

    // 0x140f93812: mov r9, rax
    r9 = v18553;

    // 0x140f93815: mov rsi, rax
    rsi = v18553;

    // 0x140f93829: add rax, rbx
    rax = t268;

    // 0x140f93845: mov rcx, r9
    rcx = v18605;

    // 0x140f93848: sub rcx, r8
    rcx = t269;

    // 0x140f9384b: sub rcx, r12
    rcx = v18629;

    // 0x140f9384e: sub rcx, r14
    rcx = v18637;

    // 0x140f93851: sub rcx, rdi
    rcx = v18645;

    // 0x140f93854: sub rcx, r15
    rcx = v18653;

    // 0x140f93857: sub rcx, r11
    rcx = v18661;

    // 0x140f9385a: sub rcx, rax
    rcx = v18669;

    // 0x140f93867: add r13, rcx
    r13 = t270;

    // 0x140f93874: mov rsi, qword ptr [rbp - 0x118]
    rsi = v11496;

    // 0x140f9387b: xor rsi, rdx
    rsi = v18695;

    // 0x140f93882: mov rcx, rsi
    rcx = v18706;

    // 0x140f93889: mov r9, rsi
    r9 = v18706;

    // 0x140f938a8: mov rcx, r9
    rcx = v18746;

    // 0x140f938ab: sub rcx, qword ptr [rbp - 0x78]
    rcx = t271;

    // 0x140f938af: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = v18766;

    // 0x140f938b6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12518;

    // 0x140f938ba: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11259;

    // 0x140f938c8: sub rcx, r12
    rcx = v18774;

    // 0x140f938cb: sub rcx, r14
    rcx = v18808;

    // 0x140f938ce: sub rcx, rdi
    rcx = v18816;

    // 0x140f938d1: sub rcx, r15
    rcx = v18824;

    // 0x140f938d4: sub rcx, r11
    rcx = v18832;

    // 0x140f938d7: sub rcx, rax
    rcx = v18840;

    // 0x140f938da: sub rcx, r13
    rcx = v18848;

    // 0x140f938e7: add rdx, rcx
    rdx = t272;

    // 0x140f938ea: add r8, qword ptr [rbp - 0x128]
    r8 = t273;

    // 0x140f938f1: add r8, r12
    r8 = v18874;

    // 0x140f938f4: add r8, r14
    r8 = v18882;

    // 0x140f938f7: add r8, rdi
    r8 = v18890;

    // 0x140f938fa: add r8, r15
    r8 = v18898;

    // 0x140f938fd: add r8, r11
    r8 = v18906;

    // 0x140f93900: add r8, rax
    r8 = v18914;

    // 0x140f93903: add r8, r13
    r8 = v18922;

    // 0x140f93910: add rbx, r8
    rbx = t274;

    // 0x140f93913: mov rax, qword ptr [rbp - 0x68]
    rax = v11801;

    // 0x140f93921: add rbx, rdx
    rbx = v18940;

    // 0x140f93935: mov r10, qword ptr [rbp - 0x108]
    r10 = v12132;

    // 0x140f9393c: mov r9, r10
    r9 = v18993;

    // 0x140f9393f: imul r9, rax
    r9 = t275;

    // 0x140f93943: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18253;

    // 0x140f93947: lea rsi, [rcx + r9]
    rsi = v18997;

    // 0x140f9394b: mov r11, rsi
    r11 = v19003;

    // 0x140f9395d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v17232;

    // 0x140f93964: mov r8, rdi
    r8 = v19013;

    // 0x140f9396b: mov rcx, r9
    rcx = v18997;

    // 0x140f9396e: sub rcx, r11
    rcx = v19021;

    // 0x140f93971: add rcx, r8
    rcx = v19023;

    // 0x140f9397e: imul r8, r10
    r8 = t276;

    // 0x140f93985: imul rax, r10
    rax = t277;

    // 0x140f93989: add r8, r11
    r8 = v19041;

    // 0x140f9398c: mov r10, qword ptr [rbp - 0x80]
    r10 = v17594;

    // 0x140f93994: add r11, r10
    r11 = v19066;

    // 0x140f93997: sub rsi, r11
    rsi = v19003;

    // 0x140f9399a: sub r9, r11
    r9 = v18997;

    // 0x140f9399d: sub rax, r11
    rax = v19052;

    // 0x140f939a0: mov r12, qword ptr [rbp - 0x90]
    r12 = v17469;

    // 0x140f939ab: sub rcx, r10
    rcx = v19031;

    // 0x140f939ae: sub rcx, rsi
    rcx = v19108;

    // 0x140f939b6: add rdx, r9
    rdx = v19086;

    // 0x140f939c7: add r14, r9
    r14 = v19086;

    // 0x140f939d8: add r11, r9
    r11 = v19086;

    // 0x140f939db: add r10, r8
    r10 = v19056;

    // 0x140f939de: sub rdx, rsi
    rdx = v19128;

    // 0x140f939e1: sub r14, rsi
    r14 = v19142;

    // 0x140f939e4: sub rax, rsi
    rax = v19094;

    // 0x140f939e7: sub r11, rsi
    r11 = v19156;

    // 0x140f939ea: add r10, rsi
    r10 = v19164;

    // 0x140f939ed: mov r9, qword ptr [rbp - 0x28]
    r9 = v17489;

    // 0x140f939f5: sub r14, rdx
    r14 = v19180;

    // 0x140f939f8: sub rax, rdx
    rax = v19188;

    // 0x140f939fb: sub rcx, rdx
    rcx = v19116;

    // 0x140f939fe: sub r11, rdx
    r11 = v19196;

    // 0x140f93a01: add r10, rdx
    r10 = v19204;

    // 0x140f93a04: mov r15, qword ptr [rbp - 0xd0]
    r15 = v17862;

    // 0x140f93a0b: mov rdx, r15
    rdx = v19258;

    // 0x140f93a0e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v18057;

    // 0x140f93a15: or rdx, r13
    rdx = v19262;

    // 0x140f93a1c: mov r8, rdx
    r8 = v19264;

    // 0x140f93a26: sub rax, r14
    rax = v19226;

    // 0x140f93a29: sub rcx, r14
    rcx = v19234;

    // 0x140f93a2c: sub r11, r14
    r11 = v19242;

    // 0x140f93a2f: add r10, r14
    r10 = v19250;

    // 0x140f93a32: mov r14, qword ptr [rbp - 0x20]
    r14 = v18414;

    // 0x140f93a3a: sub rcx, rax
    rcx = v19296;

    // 0x140f93a3d: sub r11, rax
    r11 = v19304;

    // 0x140f93a40: add r10, rax
    r10 = v19312;

    // 0x140f93a43: mov rdi, qword ptr [rbp - 0x58]
    rdi = v18786;

    // 0x140f93a4b: sub r11, rcx
    r11 = v19334;

    // 0x140f93a4e: add r10, rcx
    r10 = v19342;

    // 0x140f93a51: mov rsi, qword ptr [rbp - 0x68]
    rsi = v18950;

    // 0x140f93a59: add r10, r11
    r10 = v19364;

    // 0x140f93a5c: mov rax, qword ptr [rbp - 0x168]
    rax = v11177;

    // 0x140f93a6a: mov rbx, rax
    rbx = v19386;

    // 0x140f93a73: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v14365;

    // 0x140f93a82: mov rdx, rcx
    rdx = v19423;

    // 0x140f93a8a: mov r10, qword ptr [rbp - 0x80]
    r10 = v17594;

    // 0x140f93a98: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12145;

    // 0x140f93a9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18338;

    // 0x140f93aa3: sub rdx, rcx
    rdx = v19461;

    // 0x140f93aa6: mov r11, r14
    r11 = v19320;

    // 0x140f93aa9: or r8, r14
    r8 = v19320;

    // 0x140f93aac: mov r14, r8
    r14 = v19475;

    // 0x140f93ab6: mov r8, rsi
    r8 = v19372;

    // 0x140f93ab9: or r8, rdi
    r8 = v19350;

    // 0x140f93abc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v17509;

    // 0x140f93ac0: or rsi, r11
    rsi = v19473;

    // 0x140f93ac3: or rsi, r12
    rsi = v19102;

    // 0x140f93ac6: or rsi, r8
    rsi = v19497;

    // 0x140f93ac9: or r8, r14
    r8 = v19482;

    // 0x140f93acc: or r8, r9
    r8 = v19212;

    // 0x140f93acf: or rax, r8
    rax = v19454;

    // 0x140f93ad2: imul rax, rdx
    rax = v19465;

    // 0x140f93ad6: add rax, rcx
    rax = v19548;

    // 0x140f93add: mov rax, qword ptr [rbp - 0x1f8]
    rax = v12158;

    // 0x140f93ae4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v15973;

    // 0x140f93aeb: sub rax, rdx
    rax = v19571;

    // 0x140f93aee: or rsi, r13
    rsi = v19262;

    // 0x140f93af1: or rsi, r15
    rsi = v19258;

    // 0x140f93af4: or rsi, r10
    rsi = v19441;

    // 0x140f93afb: add rax, rdx
    rax = v19573;

    // 0x140f93b02: mov rax, qword ptr [rbp - 0x160]
    rax = v12171;

    // 0x140f93b09: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v18270;

    // 0x140f93b10: sub rax, rcx
    rax = v19627;

    // 0x140f93b17: add rax, rcx
    rax = v19629;

    // 0x140f93b1e: mov rax, qword ptr [rbp - 0x200]
    rax = v12184;

    // 0x140f93b25: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15129;

    // 0x140f93b29: sub rax, rdx
    rax = v19662;

    // 0x140f93b30: add rax, rdx
    rax = v19664;

    // 0x140f93b33: mov r11, rax
    r11 = v19678;

    // 0x140f93b36: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x140f93b44: mov rdx, qword ptr [rbp - 0x208]
    rdx = v12223;

    // 0x140f93b4b: sub rdx, rax
    rdx = v19703;

    // 0x140f93b53: mov rax, qword ptr [rbp - 0x210]
    rax = v12210;

    // 0x140f93b5a: sbb rax, r9
    rax = v19715;

    // 0x140f93b6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11259;

    // 0x140f93b91: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v18114;

    // 0x140f93bd4: mov r13, qword ptr [rbp - 0x98]
    r13 = v15181;

    // 0x140f93bde: mov r10, qword ptr [rbp - 0x30]
    r10 = v17509;

    // 0x140f93bfb: mov r11, rax
    r11 = v19905;

    // 0x140f93bfe: mov rax, rcx
    rax = v19898;

    // 0x140f93c04: add rdx, r11
    rdx = v19909;

    // 0x140f93c07: add rax, qword ptr [rbp - 0x48]
    rax = v19690;

    // 0x140f93c1c: mov r9, qword ptr [rbp - 0xe8]
    r9 = v15990;

    // 0x140f93c3e: mov rdi, qword ptr [rbp - 0x218]
    rdi = v12236;

    // 0x140f93c45: mov rdx, rdi
    rdx = v19986;

    // 0x140f93c48: imul rdx, rax
    rdx = t278;

    // 0x140f93c4c: add r9, rdx
    r9 = t279;

    // 0x140f93c59: imul rdx, rdi
    rdx = t280;

    // 0x140f93c60: imul rax, rdi
    rax = t281;

    // 0x140f93c64: mov rdi, r10
    rdi = v19854;

    // 0x140f93c6b: add rdx, rdi
    rdx = v20004;

    // 0x140f93c6e: sub rax, rdi
    rax = v20015;

    // 0x140f93c71: sub r9, rdi
    r9 = v19994;

    // 0x140f93c74: mov r14, qword ptr [rbp - 0x80]
    r14 = v17594;

    // 0x140f93c78: mov rdi, r14
    rdi = v20049;

    // 0x140f93c7f: add rdx, rdi
    rdx = v20025;

    // 0x140f93c82: sub r9, rdi
    r9 = v20041;

    // 0x140f93c85: sub rax, rdi
    rax = v20033;

    // 0x140f93c88: mov r11, qword ptr [rbp - 0x90]
    r11 = v17469;

    // 0x140f93c93: add rdx, r9
    rdx = v20057;

    // 0x140f93c96: sub rax, r9
    rax = v20073;

    // 0x140f93c9d: add rax, rdx
    rax = v20087;

    // 0x140f93cb9: mov r9, qword ptr [rbp - 0x228]
    r9 = v12301;

    // 0x140f93cc0: imul edx, r9d, 0xcb60bea9
    rdx = t282;

    // 0x140f93cc7: mov r8, qword ptr [rbp - 0x50]
    r8 = v11475;

    // 0x140f93ccb: sub r8, rdx
    r8 = t283;

    // 0x140f93cce: mov rdi, r10
    rdi = v19854;

    // 0x140f93cd1: mov r15, r10
    r15 = v19854;

    // 0x140f93cd8: sub rax, rdx
    rax = t283;

    // 0x140f93cdb: add rdx, rdi
    rdx = v20135;

    // 0x140f93cde: sub rax, rdi
    rax = v20157;

    // 0x140f93ce1: sub r8, rdi
    r8 = v20141;

    // 0x140f93ce4: mov rdi, r14
    rdi = v20049;

    // 0x140f93ceb: add rdx, rdi
    rdx = v20165;

    // 0x140f93cee: sub r8, rdi
    r8 = v20181;

    // 0x140f93cf1: sub rax, rdi
    rax = v20173;

    // 0x140f93cf4: mov rdi, r8
    rdi = v20203;

    // 0x140f93cfb: add rdx, rdi
    rdx = v20195;

    // 0x140f93cfe: sub rax, rdi
    rax = v20211;

    // 0x140f93d01: sub r8, rdi
    r8 = v20203;

    // 0x140f93d04: mov rdi, rax
    rdi = v20233;

    // 0x140f93d07: mov r10, qword ptr [rbp - 0x28]
    r10 = v17489;

    // 0x140f93d0f: add rdx, rdi
    rdx = v20225;

    // 0x140f93d12: sub r8, rdi
    r8 = v20241;

    // 0x140f93d15: sub rax, rdi
    rax = v20233;

    // 0x140f93d18: mov rdi, r8
    rdi = v20265;

    // 0x140f93d1b: mov r12, qword ptr [rbp - 0x120]
    r12 = v19475;

    // 0x140f93d26: add rdx, rdi
    rdx = v20257;

    // 0x140f93d29: sub rax, rdi
    rax = v20273;

    // 0x140f93d2c: sub r8, rdi
    r8 = v20265;

    // 0x140f93d2f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18786;

    // 0x140f93d37: add rdx, rax
    rdx = v20289;

    // 0x140f93d3a: mov rdi, r8
    rdi = v20305;

    // 0x140f93d3d: sub rdi, rax
    rdi = v20327;

    // 0x140f93d40: mov r8, qword ptr [rbp - 0x68]
    r8 = v18950;

    // 0x140f93d48: add rdi, rdx
    rdi = v20319;

    // 0x140f93d52: mov rax, qword ptr [rbp - 0x230]
    rax = v12249;

    // 0x140f93d59: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18253;

    // 0x140f93d5d: sub rax, rdx
    rax = v20362;

    // 0x140f93d64: add rax, rdx
    rax = v20364;

    // 0x140f93d6e: mov rax, qword ptr [rbp - 0x238]
    rax = v12275;

    // 0x140f93d75: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v13720;

    // 0x140f93d7c: sub rax, rdx
    rax = v20397;

    // 0x140f93d83: add rax, rdx
    rax = v20399;

    // 0x140f93d8d: mov rax, qword ptr [rbp - 0x240]
    rax = v12288;

    // 0x140f93d94: mov rdx, qword ptr [rbp - 0x220]
    rdx = v12609;

    // 0x140f93d9b: sub rax, rdx
    rax = v20432;

    // 0x140f93da2: add rax, rdx
    rax = v20434;

    // 0x140f93db6: mov rax, r9
    rax = v20132;

    // 0x140f93db9: imul rdx, r9
    rdx = t284;

    // 0x140f93dbd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v15114;

    // 0x140f93dc4: sub rax, rdi
    rax = v20469;

    // 0x140f93dc7: mov rsi, rax
    rsi = v20477;

    // 0x140f93dce: sub rdx, rdi
    rdx = v20471;

    // 0x140f93dd1: sub rdx, rsi
    rdx = v20491;

    // 0x140f93dd4: sub rax, rsi
    rax = v20477;

    // 0x140f93dd7: add rsi, rdi
    rsi = v20475;

    // 0x140f93dda: mov rdi, r14
    rdi = v20049;

    // 0x140f93de1: add rsi, rdi
    rsi = v20525;

    // 0x140f93de4: sub rax, rdi
    rax = v20507;

    // 0x140f93de7: sub rdx, rdi
    rdx = v20499;

    // 0x140f93dea: mov rdi, rax
    rdi = v20537;

    // 0x140f93df1: add rsi, rdi
    rsi = v20555;

    // 0x140f93df4: sub rdx, rdi
    rdx = v20545;

    // 0x140f93df7: sub rax, rdi
    rax = v20537;

    // 0x140f93dfa: mov rdi, rdx
    rdi = v20567;

    // 0x140f93e01: add rsi, rdi
    rsi = v20585;

    // 0x140f93e04: sub rax, rdi
    rax = v20575;

    // 0x140f93e07: sub rdx, rdi
    rdx = v20567;

    // 0x140f93e0a: mov rdi, r12
    rdi = v20283;

    // 0x140f93e11: add rsi, rdi
    rsi = v20615;

    // 0x140f93e14: sub rdx, rdi
    rdx = v20605;

    // 0x140f93e17: sub rax, rdi
    rax = v20597;

    // 0x140f93e1e: add rsi, rdx
    rsi = v20643;

    // 0x140f93e21: sub rax, rdx
    rax = v20635;

    // 0x140f93e28: add rax, rsi
    rax = v20647;

    // 0x140f93e32: mov rdx, qword ptr [rbp - 0x248]
    rdx = v12314;

    // 0x140f93e39: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v18270;

    // 0x140f93e40: sub rbx, rdx
    rbx = t285;

    // 0x140f93e43: mov rdi, rbx
    rdi = v20690;

    // 0x140f93e4a: mov r8, qword ptr [rbp - 0x128]
    r8 = v12119;

    // 0x140f93e51: sub r8, qword ptr [rbp - 0x10]
    r8 = v20704;

    // 0x140f93e86: add rax, rsi
    rax = v20756;

    // 0x140f93e89: mov r9, r14
    r9 = v20049;

    // 0x140f93e9e: mov rax, qword ptr [rbp - 0x130]
    rax = v12809;

    // 0x140f93ea9: mov rsi, rdx
    rsi = v20686;

    // 0x140f93eac: lea r14, [rdi + rdx]
    r14 = v20686;

    // 0x140f93eb0: sub rax, r14
    rax = t286;

    // 0x140f93eb7: add rdi, r9
    rdi = v20803;

    // 0x140f93eba: sub rbx, rdi
    rbx = v20690;

    // 0x140f93ec1: sub rax, r9
    rax = v20795;

    // 0x140f93ec4: sub rax, rbx
    rax = v20827;

    // 0x140f93ec7: mov rdx, rax
    rdx = v20835;

    // 0x140f93ed7: mov rax, qword ptr [rbp - 0x158]
    rax = v12922;

    // 0x140f93ede: mov r12, rax
    r12 = v20855;

    // 0x140f93ee1: xor r12, r15
    r12 = v20853;

    // 0x140f93ee8: mov rcx, r12
    rcx = v20866;

    // 0x140f93eef: mov r13, r12
    r13 = v20866;

    // 0x140f93ef9: mov r10, rdi
    r10 = v20845;

    // 0x140f93efc: sub r10, rsi
    r10 = t287;

    // 0x140f93f09: xor rax, r11
    rax = v20905;

    // 0x140f93f10: mov rcx, rax
    rcx = v20914;

    // 0x140f93f13: mov rsi, rax
    rsi = v20914;

    // 0x140f93f49: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15114;

    // 0x140f93f58: mov r11, qword ptr [rbp - 0x28]
    r11 = v17489;

    // 0x140f93f60: add rsi, r10
    rsi = v20897;

    // 0x140f93f63: mov r12, rbx
    r12 = v20823;

    // 0x140f93f66: sub rsi, rbx
    rsi = v20999;

    // 0x140f93f69: sub rsi, rdx
    rsi = v21009;

    // 0x140f93f6c: mov r15, qword ptr [rbp - 0xd0]
    r15 = v17862;

    // 0x140f93f77: add rcx, r10
    rcx = t288;

    // 0x140f93f7a: sub rcx, rbx
    rcx = v21031;

    // 0x140f93f7d: sub rcx, rdx
    rcx = v21039;

    // 0x140f93f80: sub rcx, rsi
    rcx = v21047;

    // 0x140f93f8d: add rax, rcx
    rax = t289;

    // 0x140f93f90: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v17232;

    // 0x140f93fa5: add rcx, r10
    rcx = v20897;

    // 0x140f93fa8: add r10, qword ptr [rbp - 0x258]
    r10 = v20897;

    // 0x140f93faf: add r9, r14
    r9 = v20793;

    // 0x140f93fb2: sub rdi, r12
    rdi = v20845;

    // 0x140f93fb5: sub rcx, r12
    rcx = v21081;

    // 0x140f93fb8: sub r10, r12
    r10 = v21089;

    // 0x140f93fbb: add r9, r12
    r9 = v21097;

    // 0x140f93fbe: sub rdi, rdx
    rdi = v21105;

    // 0x140f93fc1: sub rcx, rdx
    rcx = v21113;

    // 0x140f93fc4: sub r10, rdx
    r10 = v21121;

    // 0x140f93fc7: add r9, rdx
    r9 = v21129;

    // 0x140f93fca: sub rdi, rsi
    rdi = v21137;

    // 0x140f93fcd: sub rcx, rsi
    rcx = v21145;

    // 0x140f93fd0: sub r10, rsi
    r10 = v21153;

    // 0x140f93fd3: add r9, rsi
    r9 = v21161;

    // 0x140f93fd6: mov r14, qword ptr [rbp - 0xa8]
    r14 = v18057;

    // 0x140f93fe1: sub rdi, rax
    rdi = v21169;

    // 0x140f93fe4: sub rcx, rax
    rcx = v21177;

    // 0x140f93fe7: sub r10, rax
    r10 = v21185;

    // 0x140f93fea: add r9, rax
    r9 = v21193;

    // 0x140f93ff2: sub rcx, rdi
    rcx = v21215;

    // 0x140f93ff5: sub r10, rdi
    r10 = v21223;

    // 0x140f93ff8: add r9, rdi
    r9 = v21231;

    // 0x140f93ffb: mov r12, qword ptr [rbp - 0x58]
    r12 = v18786;

    // 0x140f94003: sub r10, rcx
    r10 = v21251;

    // 0x140f94006: add r9, rcx
    r9 = v21259;

    // 0x140f94009: mov r13, qword ptr [rbp - 0x68]
    r13 = v18950;

    // 0x140f94011: add r9, r10
    r9 = v21281;

    // 0x140f94014: mov rbx, qword ptr [rbp - 0x168]
    rbx = v11177;

    // 0x140f94022: mov r10, qword ptr [rbp - 0x10]
    r10 = v18338;

    // 0x140f94026: mov rax, qword ptr [rbp - 0x40]
    rax = v20724;

    // 0x140f9402a: add r10, rax
    r10 = v21318;

    // 0x140f9402d: sub r8, rax
    r8 = v20706;

    // 0x140f94048: mov r9, r11
    r9 = v20993;

    // 0x140f9404b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17714;

    // 0x140f94055: sub rcx, rax
    rcx = v21362;

    // 0x140f94058: mov rdx, rcx
    rdx = v21370;

    // 0x140f9406c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17842;

    // 0x140f94076: sub rdx, rax
    rdx = v21396;

    // 0x140f94079: sub rdx, rcx
    rdx = v21404;

    // 0x140f9408d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v18605;

    // 0x140f94097: sub rdx, rax
    rdx = v21436;

    // 0x140f9409a: sub rdx, rcx
    rdx = v21444;

    // 0x140f9409d: sub rdx, rsi
    rdx = v21452;

    // 0x140f940b4: mov rdx, r10
    rdx = v21320;

    // 0x140f940b7: add rdx, rax
    rdx = v21354;

    // 0x140f940ba: sub r8, rax
    r8 = v21478;

    // 0x140f940bd: add rdx, rcx
    rdx = v21390;

    // 0x140f940c0: sub r8, rcx
    r8 = v21496;

    // 0x140f940c3: add rdx, rsi
    rdx = v21430;

    // 0x140f940c6: sub r8, rsi
    r8 = v21512;

    // 0x140f940cd: mov r11, r12
    r11 = v21267;

    // 0x140f940d0: add rdx, rdi
    rdx = v21536;

    // 0x140f940d3: sub r8, rdi
    r8 = v21528;

    // 0x140f940e7: add rax, rdx
    rax = v21542;

    // 0x140f94113: mov r10, qword ptr [rbp - 0x170]
    r10 = v12197;

    // 0x140f9411a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12119;

    // 0x140f94131: add rax, qword ptr [rbp - 0x78]
    rax = t290;

    // 0x140f9413c: mov r12, rbx
    r12 = v21303;

    // 0x140f9413f: mov rax, qword ptr [rbp - 0x30]
    rax = v17509;

    // 0x140f94151: mov rsi, qword ptr [rbp - 0x38]
    rsi = v20741;

    // 0x140f94155: mov rbx, qword ptr [rbp - 0x50]
    rbx = v20768;

    // 0x140f94159: sub rsi, rbx
    rsi = v21672;

    // 0x140f9415c: add rcx, rsi
    rcx = v21666;

    // 0x140f94167: sub rsi, rcx
    rsi = v21676;

    // 0x140f94174: lea rdx, [rsi + r8]
    rdx = v21704;

    // 0x140f9417c: sub rsi, rdx
    rsi = v21696;

    // 0x140f94189: add rdi, rsi
    rdi = v21720;

    // 0x140f94194: sub rsi, rdi
    rsi = v21712;

    // 0x140f941a1: add r9, rsi
    r9 = v21742;

    // 0x140f941a9: sub rsi, r9
    rsi = v21734;

    // 0x140f941ac: add r8, rsi
    r8 = v21704;

    // 0x140f941b3: sub rsi, r8
    rsi = v21756;

    // 0x140f941b6: mov r11, r8
    r11 = v21772;

    // 0x140f941b9: mov r8, rsi
    r8 = v21776;

    // 0x140f941c6: add rsi, r8
    rsi = v21788;

    // 0x140f941cd: add rax, r10
    rax = v21621;

    // 0x140f941d0: add rax, rbx
    rax = v21802;

    // 0x140f941d3: add rax, rcx
    rax = v21810;

    // 0x140f941d6: add rax, rdx
    rax = v21818;

    // 0x140f941d9: add rax, rdi
    rax = v21826;

    // 0x140f941dc: add rax, r9
    rax = v21834;

    // 0x140f941df: add rax, r11
    rax = v21842;

    // 0x140f941e2: add rax, rsi
    rax = v21850;

    // 0x140f941f2: add rcx, qword ptr [rbp - 0x110]
    rcx = t291;

    // 0x140f94200: pop rbp
    rbp = v11187;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v21602;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v21643;

    // 0x14038d65a: mov rsp, r12
    rsp = v21662;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;

    // 0x14038d691: mov r12, rsp
    r12 = v22700;

    // 0x1418bf1d6: mov rax, qword ptr [r12]
    rax = v18972;

    // 0x1418bf1e4: add rcx, rax
    rcx = t298;

    // 0x1418bf1f5: add rdx, rax
    rdx = t299;

    // 0x1418bf200: add rcx, qword ptr [r12 + 0xc0]
    rcx = t300;

    // 0x1418bf212: add rax, rcx
    rax = t301;

    // 0x1413be727: mov rbp, rsp
    rbp = v22792;

    // 0x1413be72a: sub rsp, 0xf0
    rsp = 0x7fff001ff0d0;

    // 0x1413be739: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v22753;

    // 0x1413be750: setb sil
    rsi = t302;

    // 0x1413be76a: seta dil
    rdi = t303;

    // 0x1413be778: xor rcx, rbx
    rcx = t304;

    // 0x1413be785: add rcx, r9
    rcx = t305;

    // 0x1413be796: add rax, rcx
    rax = t306;

    // 0x1413be799: imul rax, rdi
    rax = t307;

    // 0x1413be7b0: seta dl
    rdx = t308;

    // 0x1413be7c9: xor rcx, rbx
    rcx = t309;

    // 0x1413be7cc: add rcx, r9
    rcx = t310;

    // 0x1413be7cf: sub rcx, rax
    rcx = t311;

    // 0x1413be7dc: add rax, rcx
    rax = t312;

    // 0x1413be7df: imul rax, rdx
    rax = t313;

    // 0x1413be807: seta al
    rax = t314;

    // 0x1413be817: mov r10, r11
    r10 = v22960;

    // 0x1413be81a: xor r10, r9
    r10 = v23052;

    // 0x1413be821: mov rcx, r10
    rcx = v23063;

    // 0x1413be828: mov r8, r10
    r8 = v23063;

    // 0x1413be843: mov r10, r11
    r10 = v22960;

    // 0x1413be846: mov r14, r11
    r14 = v22960;

    // 0x1413be849: xor r10, r9
    r10 = v23103;

    // 0x1413be850: mov rcx, r10
    rcx = v23116;

    // 0x1413be857: mov rsi, r10
    rsi = v23116;

    // 0x1413be868: mov ecx, ebx
    rcx = t315;

    // 0x1413be86a: and ecx, eax
    rcx = t316;

    // 0x1413be88c: mov r11, rax
    r11 = v23212;

    // 0x1413be8a4: mov r9, r14
    r9 = v23107;

    // 0x1413be8a7: xor r9, r8
    r9 = v23227;

    // 0x1413be8ae: mov rcx, r9
    rcx = v23249;

    // 0x1413be8b5: mov r10, r9
    r10 = v23249;

    // 0x1413be8c9: mov r15, rsi
    r15 = v23152;

    // 0x1413be8e9: setne sil
    rsi = 0x1;

    // 0x1413be8f7: mov r9, r14
    r9 = v23107;

    // 0x1413be8fa: xor r9, r8
    r9 = v23338;

    // 0x1413be901: mov rcx, r9
    rcx = v23349;

    // 0x1413be908: mov r10, r9
    r10 = v23349;

    // 0x1413be93d: mov r13, qword ptr [r12 + 0xf0]
    r13 = t317;

    // 0x1413be94f: mov r10, r13
    r10 = v23446;

    // 0x1413be952: xor r10, r9
    r10 = t318;

    // 0x1413be955: imul r10, r9
    r10 = t319;

    // 0x1413be959: mov rcx, r10
    rcx = v23459;

    // 0x1413be95c: shr rcx, 0x3c
    rcx = t320;

    // 0x1413be960: mov r8, r10
    r8 = v23459;

    // 0x1413be963: shr r8, 0x20
    r8 = t321;

    // 0x1413be967: shr r8, cl
    r8 = t322;

    // 0x1413be974: mov rax, r13
    rax = v23446;

    // 0x1413be977: xor rax, r14
    rax = t323;

    // 0x1413be97a: imul rax, r14
    rax = t324;

    // 0x1413be97e: mov rcx, rax
    rcx = v23499;

    // 0x1413be981: shr rcx, 0x3c
    rcx = t325;

    // 0x1413be985: mov r15, rax
    r15 = v23499;

    // 0x1413be988: shr r15, 0x20
    r15 = t326;

    // 0x1413be98c: shr r15, cl
    r15 = t327;

    // 0x1413be98f: xor r8, r10
    r8 = t328;

    // 0x1413be992: imul r8, r9
    r8 = t329;

    // 0x1413be996: xor r15, rax
    r15 = t330;

    // 0x1413be999: imul r15, r14
    r15 = t331;

    // 0x1413be99d: xor r8, r15
    r8 = t332;

    // 0x1413be9aa: xor r9, r8
    r9 = t333;

    // 0x1413be9b7: mov r10, r13
    r10 = v23446;

    // 0x1413be9ba: xor r10, r8
    r10 = t334;

    // 0x1413be9bd: imul r10, r8
    r10 = t335;

    // 0x1413be9c1: mov rcx, r10
    rcx = v23577;

    // 0x1413be9c4: shr rcx, 0x3c
    rcx = t336;

    // 0x1413be9c8: mov r14, r10
    r14 = v23577;

    // 0x1413be9cb: shr r14, 0x20
    r14 = t337;

    // 0x1413be9cf: shr r14, cl
    r14 = t338;

    // 0x1413be9d2: xor r14, r10
    r14 = t339;

    // 0x1413be9d5: imul r14, r8
    r14 = t340;

    // 0x1413be9d9: xor r14, r15
    r14 = t341;

    // 0x1413be9ed: xor rcx, r14
    rcx = t342;

    // 0x1413be9f0: mov edx, ebx
    rdx = t343;

    // 0x1413be9f2: and dl, dil
    rdx = t344;

    // 0x1413be9f8: or rcx, r9
    rcx = t345;

    // 0x1413be9fb: sete r8b
    r8 = t346;

    // 0x1413be9ff: movabs r9, 0xcd951db6e4a5aead
    r9 = 0xcd951db6e4a5aead;

    // 0x1413bea09: mov r10, r13
    r10 = v23446;

    // 0x1413bea0c: xor r10, r9
    r10 = t347;

    // 0x1413bea0f: imul r10, r9
    r10 = t348;

    // 0x1413bea13: mov rcx, r10
    rcx = v23678;

    // 0x1413bea16: shr rcx, 0x3c
    rcx = t349;

    // 0x1413bea1a: mov r14, r10
    r14 = v23678;

    // 0x1413bea1d: shr r14, 0x20
    r14 = t350;

    // 0x1413bea21: shr r14, cl
    r14 = t351;

    // 0x1413bea24: and r8b, dil
    r8 = t352;

    // 0x1413bea27: xor r14, r10
    r14 = t353;

    // 0x1413bea2a: imul r14, r9
    r14 = t354;

    // 0x1413bea2e: xor r14, r15
    r14 = t355;

    // 0x1413bea43: sete dil
    rdi = t356;

    // 0x1413bea47: movzx ecx, r8b
    rcx = t357;

    // 0x1413bea4b: and edi, ecx
    rdi = t358;

    // 0x1413bea4d: mov r14, rdi
    r14 = v23751;

    // 0x1413bea57: mov rax, qword ptr [r12 + 0x48]
    rax = 0x0;

    // 0x1413bea5c: movabs rdi, 0x4dddb6e95ceb9a2d
    rdi = 0x4dddb6e95ceb9a2d;

    // 0x1413bea66: mov r8, rax
    r8 = v23771;

    // 0x1413bea69: mov r10, rax
    r10 = v23771;

    // 0x140447acb: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x140447ad0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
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
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x140447ada: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140112ea3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140112eb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411e62b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411e62d4: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1411e62e4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcdd44a41a81eb735;

    // 0x1411e62ea: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x1411e62fd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcdd44a41a81eb736;

    // 0x1411e6323: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2865;

    // 0x1411e6327: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x1411e6366: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2945;

    // 0x1411e63b0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t443;
    *(uint8_t*)0x7fff001fed36 = t444;
    *(uint8_t*)0x7fff001fed35 = t445;
    *(uint8_t*)0x7fff001fed34 = t446;
    *(uint8_t*)0x7fff001fed33 = t447;
    *(uint8_t*)0x7fff001fed32 = t448;
    *(uint8_t*)0x7fff001fed31 = t449;
    *(uint64_t*)0x7fff001fed30 = v2852;

    // 0x1411e63e6: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t450;
    *(uint8_t*)0x7fff001fed4e = t451;
    *(uint8_t*)0x7fff001fed4d = t452;
    *(uint8_t*)0x7fff001fed4c = t453;
    *(uint8_t*)0x7fff001fed4b = t454;
    *(uint8_t*)0x7fff001fed4a = t455;
    *(uint8_t*)0x7fff001fed49 = t456;
    *(uint64_t*)0x7fff001fed48 = v3035;

    // 0x1411e6401: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3137;

    // 0x1411e6446: cmp r8, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x1411e6451: and ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1411e6491: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3300;

    // 0x1411e655d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x1411e65a3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4d5b712fe88cbf69;

    // 0x1411e65b4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3656;

    // 0x1411e65b8: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1411e65c6: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3684;

    // 0x1411e65d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v3703;

    // 0x1411e65db: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t466;
    *(uint8_t*)0x7fff001fecc6 = t467;
    *(uint8_t*)0x7fff001fecc5 = t468;
    *(uint8_t*)0x7fff001fecc4 = t469;
    *(uint8_t*)0x7fff001fecc3 = t470;
    *(uint8_t*)0x7fff001fecc2 = t471;
    *(uint8_t*)0x7fff001fecc1 = t472;
    *(uint64_t*)0x7fff001fecc0 = v3716;

    // 0x1411e65ea: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3729;

    // 0x1411e65f9: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t473;
    *(uint8_t*)0x7fff001fecbe = t474;
    *(uint8_t*)0x7fff001fecbd = t475;
    *(uint8_t*)0x7fff001fecbc = t476;
    *(uint8_t*)0x7fff001fecbb = t477;
    *(uint8_t*)0x7fff001fecba = t478;
    *(uint8_t*)0x7fff001fecb9 = t479;
    *(uint64_t*)0x7fff001fecb8 = v3742;

    // 0x1411e6608: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3755;

    // 0x1411e6614: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t480;
    *(uint8_t*)0x7fff001fed66 = t481;
    *(uint8_t*)0x7fff001fed65 = t482;
    *(uint8_t*)0x7fff001fed64 = t483;
    *(uint8_t*)0x7fff001fed63 = t484;
    *(uint8_t*)0x7fff001fed62 = t485;
    *(uint8_t*)0x7fff001fed61 = t486;
    *(uint64_t*)0x7fff001fed60 = v3768;

    // 0x1411e6623: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t487;
    *(uint8_t*)0x7fff001fed3e = t488;
    *(uint8_t*)0x7fff001fed3d = t489;
    *(uint8_t*)0x7fff001fed3c = t490;
    *(uint8_t*)0x7fff001fed3b = t491;
    *(uint8_t*)0x7fff001fed3a = t492;
    *(uint8_t*)0x7fff001fed39 = t493;
    *(uint64_t*)0x7fff001fed38 = v3781;

    // 0x1411e6641: cmp eax, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6658: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6696: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v3532;

    // 0x1411e66a6: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3962;

    // 0x1411e6725: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4108;

    // 0x1411e6732: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4126;

    // 0x1411e6768: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4097;

    // 0x1411e677d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb34d6d4b9f5ab156;

    // 0x1411e6783: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4234;

    // 0x1411e678d: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v4247;

    // 0x1411e67d2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4329;

    // 0x1411e67df: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4347;

    // 0x1411e6859: mov dword ptr [rbp - 0x10c], ecx
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x1411e686c: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v4413;

    // 0x1411e6895: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4473;

    // 0x1411e68af: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1411e68f9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x524000d94796eeeb;

    // 0x1411e6900: mov dword ptr [rbp - 0x104], edi
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1411e6910: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4709;

    // 0x1411e691a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t501;
    *(uint8_t*)0x7fff001fed7e = t502;
    *(uint8_t*)0x7fff001fed7d = t503;
    *(uint8_t*)0x7fff001fed7c = t504;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v4727;

    // 0x1411e6958: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e696f: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6a43: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v5092;

    // 0x1411e6a57: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v4973;

    // 0x1411e6a8a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5028;

    // 0x1411e6aa3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5214;

    // 0x1411e6ae3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5287;

    // 0x1411e6b03: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5325;

    // 0x1411e6b15: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5359;

    // 0x1411e6b4f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5425;

    // 0x1411e6b80: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5473;

    // 0x1411e6b9c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t505;
    *(uint8_t*)0x7fff001fed86 = t506;
    *(uint8_t*)0x7fff001fed85 = t507;
    *(uint8_t*)0x7fff001fed84 = t508;
    *(uint8_t*)0x7fff001fed83 = t509;
    *(uint8_t*)0x7fff001fed82 = t510;
    *(uint8_t*)0x7fff001fed81 = t511;
    *(uint64_t*)0x7fff001fed80 = v5490;

    // 0x1411e6bd2: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t512;

    // 0x1411e6bd7: and edi, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1411e6be1: cmp ecx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1411e6be6: add r13d, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x1411e6bf1: and ecx, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1411e6bf4: cmp edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1411e6bf9: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1411e6c0e: add eax, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1411e6c10: and eax, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x1411e6c15: cmp edi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1411e6c1a: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t521;

    // 0x1411e6c1d: dec eax
    *(bytes<0>*)<sym> = t522;

    // 0x1411e6c1f: and eax, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x1411e6c22: cmp ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1411e6c2d: lea r13d, [r12 + r9]
    *(bytes<0>*)<sym> = t525;

    // 0x1411e6c47: movzx eax, r9b
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1411e6c67: mov ebx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x1411e6d5d: mov ecx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x1411e6d67: movzx r11d, cl
    *(bytes<0>*)<sym> = t529;

    // 0x1411e6d6b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t530;
    *(uint8_t*)0x7fff001fedbe = t531;
    *(uint8_t*)0x7fff001fedbd = t532;
    *(uint8_t*)0x7fff001fedbc = t533;
    *(uint8_t*)0x7fff001fedbb = t534;
    *(uint8_t*)0x7fff001fedba = t535;
    *(uint8_t*)0x7fff001fedb9 = t536;
    *(uint64_t*)0x7fff001fedb8 = v6172;

    // 0x1411e6d96: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6218;

    // 0x1411e6da2: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6238;

    // 0x1411e6ddb: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6df1: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6df8: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6e12: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6e1c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e6fd1: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v6980;

    // 0x1411e7049: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v7136;

    // 0x1411e70d4: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v7294;

    // 0x1411e7163: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v7502;

    // 0x1411e7194: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v6874;

    // 0x1411e7221: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t558;
    *(uint8_t*)0x7fff001fee2e = t559;
    *(uint8_t*)0x7fff001fee2d = t560;
    *(uint8_t*)0x7fff001fee2c = t561;
    *(uint8_t*)0x7fff001fee2b = t562;
    *(uint8_t*)0x7fff001fee2a = t563;
    *(uint8_t*)0x7fff001fee29 = t564;
    *(uint64_t*)0x7fff001fee28 = v7756;

    // 0x1411e7249: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7796;

    // 0x1411e725c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7821;

    // 0x1411e7348: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t565;
    *(uint8_t*)0x7fff001fecee = t566;
    *(uint8_t*)0x7fff001feced = t567;
    *(uint8_t*)0x7fff001fecec = t568;
    *(uint8_t*)0x7fff001feceb = t569;
    *(uint8_t*)0x7fff001fecea = t570;
    *(uint8_t*)0x7fff001fece9 = t571;
    *(uint64_t*)0x7fff001fece8 = v8067;

    // 0x1411e735b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8092;

    // 0x1411e736a: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8116;

    // 0x1411e7375: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v8129;

    // 0x1411e7382: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8146;

    // 0x1411e738d: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v8166;

    // 0x1411e7395: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8185;

    // 0x1411e73ad: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v8216;

    // 0x1411e73c6: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v8247;

    // 0x1411e7415: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8343;

    // 0x1411e7424: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t572;
    *(uint8_t*)0x7fff001fed66 = t573;
    *(uint8_t*)0x7fff001fed65 = t574;
    *(uint8_t*)0x7fff001fed64 = t575;
    *(uint8_t*)0x7fff001fed63 = t576;
    *(uint8_t*)0x7fff001fed62 = t577;
    *(uint8_t*)0x7fff001fed61 = t578;
    *(uint64_t*)0x7fff001fed60 = v8363;

    // 0x1411e742f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t579;
    *(uint8_t*)0x7fff001fed8e = t580;
    *(uint8_t*)0x7fff001fed8d = t581;
    *(uint8_t*)0x7fff001fed8c = t582;
    *(uint8_t*)0x7fff001fed8b = t583;
    *(uint8_t*)0x7fff001fed8a = t584;
    *(uint8_t*)0x7fff001fed89 = t585;
    *(uint64_t*)0x7fff001fed88 = v8376;

    // 0x1411e7469: mov qword ptr [rcx + r9], rdi
    *(uint64_t*)0x7fff001fede0 = v8435;

    // 0x1411e7487: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8475;

    // 0x1411e74ba: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8542;

    // 0x1411e74cf: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v8580;

    // 0x1411e7501: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8633;

    // 0x1411e755d: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v8747;

    // 0x1411e75bd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8872;

    // 0x1411e75c8: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v8894;

    // 0x1411e7623: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9014;

    // 0x1411e7638: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t586;
    *(uint8_t*)0x7fff001fed4e = t587;
    *(uint8_t*)0x7fff001fed4d = t588;
    *(uint8_t*)0x7fff001fed4c = t589;
    *(uint8_t*)0x7fff001fed4b = t590;
    *(uint8_t*)0x7fff001fed4a = t591;
    *(uint8_t*)0x7fff001fed49 = t592;
    *(uint64_t*)0x7fff001fed48 = v9050;

    // 0x1411e764d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9005;

    // 0x1411e76a1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9216;

    // 0x1411e777e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9485;

    // 0x1411e78b5: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fee40 = v9855;

    // 0x1411e78b8: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v9529;

    // 0x1411e78bc: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v9621;

    // 0x1411e78c0: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t607;
    *(uint8_t*)0x7fff001fef2e = t608;
    *(uint8_t*)0x7fff001fef2d = t609;
    *(uint8_t*)0x7fff001fef2c = t610;
    *(uint8_t*)0x7fff001fef2b = t611;
    *(uint8_t*)0x7fff001fef2a = t612;
    *(uint8_t*)0x7fff001fef29 = t613;
    *(uint64_t*)0x7fff001fef28 = v9768;

    // 0x1411e78f9: mov qword ptr [rsi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v9961;

    // 0x1411e795d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t614;
    *(uint8_t*)0x7fff001fed3e = t615;
    *(uint8_t*)0x7fff001fed3d = t616;
    *(uint8_t*)0x7fff001fed3c = t617;
    *(uint8_t*)0x7fff001fed3b = t618;
    *(uint8_t*)0x7fff001fed3a = t619;
    *(uint8_t*)0x7fff001fed39 = t620;
    *(uint64_t*)0x7fff001fed38 = v10056;

    // 0x1411e79bb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10131;

    // 0x1411e79d3: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10158;

    // 0x1411e79de: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t621;
    *(uint8_t*)0x7fff001fedce = t622;
    *(uint8_t*)0x7fff001fedcd = t623;
    *(uint8_t*)0x7fff001fedcc = t624;
    *(uint8_t*)0x7fff001fedcb = t625;
    *(uint8_t*)0x7fff001fedca = t626;
    *(uint8_t*)0x7fff001fedc9 = t627;
    *(uint64_t*)0x7fff001fedc8 = v10175;

    // 0x1411e7a08: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10228;

    // 0x1411e7a58: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t628;
    *(uint8_t*)0x7fff001fef9e = t629;
    *(uint8_t*)0x7fff001fef9d = t630;
    *(uint8_t*)0x7fff001fef9c = t631;
    *(uint8_t*)0x7fff001fef9b = t632;
    *(uint8_t*)0x7fff001fef9a = t633;
    *(uint8_t*)0x7fff001fef99 = t634;
    *(uint64_t*)0x7fff001fef98 = v10352;

    // 0x1411e7b7f: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v10755;

    // 0x1411e7c49: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11002;

    // 0x140f9205e: push rbp
    *(uint8_t*)0x7fff001fee37 = t642;
    *(uint8_t*)0x7fff001fee36 = t643;
    *(uint8_t*)0x7fff001fee35 = t644;
    *(uint8_t*)0x7fff001fee34 = t645;
    *(uint8_t*)0x7fff001fee33 = t646;
    *(uint8_t*)0x7fff001fee32 = t647;
    *(uint8_t*)0x7fff001fee31 = t648;
    *(uint64_t*)0x7fff001fee30 = v11187;

    // 0x140f92079: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11216;

    // 0x140f920a1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe639dc4ff662b5e0;

    // 0x140f920cc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11259;

    // 0x140f920f0: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v11333;

    // 0x140f92101: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xb5;
    *(uint8_t*)0x7fff001fedd6 = 0x46;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x77;
    *(uint8_t*)0x7fff001fedd3 = 0x2;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0xd7;
    *(uint64_t*)0x7fff001fedd0 = v11229;

    // 0x140f92136: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v11416;

    // 0x140f9213d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11394;

    // 0x140f92162: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11475;

    // 0x140f921d1: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v11496;

    // 0x140f9220a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11592;

    // 0x140f9226c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x48104ff34c875888;

    // 0x140f92279: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11801;

    // 0x140f92295: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11835;

    // 0x140f9229f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11855;

    // 0x140f922b3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11884;

    // 0x140f92342: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9234b: mov dword ptr [rbp - 0x14c], ebx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x140f9235e: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v11907;

    // 0x140f92381: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb2;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0x7b;
    *(uint8_t*)0x7fff001fed0c = 0xb8;
    *(uint8_t*)0x7fff001fed0b = 0x9d;
    *(uint8_t*)0x7fff001fed0a = 0x25;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint64_t*)0x7fff001fed08 = v12119;

    // 0x140f9238d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t649;
    *(uint8_t*)0x7fff001fed2e = t650;
    *(uint8_t*)0x7fff001fed2d = t651;
    *(uint8_t*)0x7fff001fed2c = t652;
    *(uint8_t*)0x7fff001fed2b = t653;
    *(uint8_t*)0x7fff001fed2a = t654;
    *(uint8_t*)0x7fff001fed29 = t655;
    *(uint64_t*)0x7fff001fed28 = v12132;

    // 0x140f92399: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t656;
    *(uint8_t*)0x7fff001fed16 = t657;
    *(uint8_t*)0x7fff001fed15 = t658;
    *(uint8_t*)0x7fff001fed14 = t659;
    *(uint8_t*)0x7fff001fed13 = t660;
    *(uint8_t*)0x7fff001fed12 = t661;
    *(uint8_t*)0x7fff001fed11 = t662;
    *(uint64_t*)0x7fff001fed10 = v12145;

    // 0x140f923a5: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x60;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v12158;

    // 0x140f923b1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t663;
    *(uint8_t*)0x7fff001fecd6 = t664;
    *(uint8_t*)0x7fff001fecd5 = t665;
    *(uint8_t*)0x7fff001fecd4 = t666;
    *(uint8_t*)0x7fff001fecd3 = t667;
    *(uint8_t*)0x7fff001fecd2 = t668;
    *(uint8_t*)0x7fff001fecd1 = t669;
    *(uint64_t*)0x7fff001fecd0 = v12171;

    // 0x140f923c0: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t670;
    *(uint8_t*)0x7fff001fec36 = t671;
    *(uint8_t*)0x7fff001fec35 = t672;
    *(uint8_t*)0x7fff001fec34 = t673;
    *(uint8_t*)0x7fff001fec33 = t674;
    *(uint8_t*)0x7fff001fec32 = t675;
    *(uint8_t*)0x7fff001fec31 = t676;
    *(uint64_t*)0x7fff001fec30 = v12184;

    // 0x140f923cf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v12197;

    // 0x140f923de: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12210;

    // 0x140f923ed: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12223;

    // 0x140f923fc: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t677;
    *(uint8_t*)0x7fff001fec1e = t678;
    *(uint8_t*)0x7fff001fec1d = t679;
    *(uint8_t*)0x7fff001fec1c = t680;
    *(uint8_t*)0x7fff001fec1b = t681;
    *(uint8_t*)0x7fff001fec1a = t682;
    *(uint8_t*)0x7fff001fec19 = t683;
    *(uint64_t*)0x7fff001fec18 = v12236;

    // 0x140f9240b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t684;
    *(uint8_t*)0x7fff001fec06 = t685;
    *(uint8_t*)0x7fff001fec05 = t686;
    *(uint8_t*)0x7fff001fec04 = t687;
    *(uint8_t*)0x7fff001fec03 = t688;
    *(uint8_t*)0x7fff001fec02 = t689;
    *(uint8_t*)0x7fff001fec01 = t690;
    *(uint64_t*)0x7fff001fec00 = v12249;

    // 0x140f9241a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t691;
    *(uint8_t*)0x7fff001feda6 = t692;
    *(uint8_t*)0x7fff001feda5 = t693;
    *(uint8_t*)0x7fff001feda4 = t694;
    *(uint8_t*)0x7fff001feda3 = t695;
    *(uint8_t*)0x7fff001feda2 = t696;
    *(uint8_t*)0x7fff001feda1 = t697;
    *(uint64_t*)0x7fff001feda0 = v12262;

    // 0x140f92429: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t698;
    *(uint8_t*)0x7fff001febfe = t699;
    *(uint8_t*)0x7fff001febfd = t700;
    *(uint8_t*)0x7fff001febfc = t701;
    *(uint8_t*)0x7fff001febfb = t702;
    *(uint8_t*)0x7fff001febfa = t703;
    *(uint8_t*)0x7fff001febf9 = t704;
    *(uint64_t*)0x7fff001febf8 = v12275;

    // 0x140f92438: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t705;
    *(uint8_t*)0x7fff001febf6 = t706;
    *(uint8_t*)0x7fff001febf5 = t707;
    *(uint8_t*)0x7fff001febf4 = t708;
    *(uint8_t*)0x7fff001febf3 = t709;
    *(uint8_t*)0x7fff001febf2 = t710;
    *(uint8_t*)0x7fff001febf1 = t711;
    *(uint64_t*)0x7fff001febf0 = v12288;

    // 0x140f92447: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t712;
    *(uint8_t*)0x7fff001fec0e = t713;
    *(uint8_t*)0x7fff001fec0d = t714;
    *(uint8_t*)0x7fff001fec0c = t715;
    *(uint8_t*)0x7fff001fec0b = t716;
    *(uint8_t*)0x7fff001fec0a = t717;
    *(uint8_t*)0x7fff001fec09 = t718;
    *(uint64_t*)0x7fff001fec08 = v12301;

    // 0x140f92456: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t719;
    *(uint8_t*)0x7fff001febee = t720;
    *(uint8_t*)0x7fff001febed = t721;
    *(uint8_t*)0x7fff001febec = t722;
    *(uint8_t*)0x7fff001febeb = t723;
    *(uint8_t*)0x7fff001febea = t724;
    *(uint8_t*)0x7fff001febe9 = t725;
    *(uint64_t*)0x7fff001febe8 = v12314;

    // 0x140f9246b: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v12329;

    // 0x140f92479: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x31;
    *(uint8_t*)0x7fff001fec4e = 0x39;
    *(uint8_t*)0x7fff001fec4d = 0xfb;
    *(uint8_t*)0x7fff001fec4c = 0x6c;
    *(uint8_t*)0x7fff001fec4b = 0x77;
    *(uint8_t*)0x7fff001fec4a = 0xcf;
    *(uint8_t*)0x7fff001fec49 = 0xe;
    *(uint64_t*)0x7fff001fec48 = v12038;

    // 0x140f9248c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92494: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x140f924e6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f924ef: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x140f9250e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12518;

    // 0x140f9251d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12538;

    // 0x140f9253f: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12594;

    // 0x140f92568: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12609;

    // 0x140f92577: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140f9258e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f925d9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12813;

    // 0x140f925e0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f925e5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12809;

    // 0x140f925f4: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140f925fe: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140f92614: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe639dc4ff662b5df;

    // 0x140f9261a: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x140f926a5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x11769e5c9cf32f6a;

    // 0x140f926de: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v12971;

    // 0x140f926f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc6ae49295ea312e;

    // 0x140f926fa: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140f92741: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8c102fef9560c546;

    // 0x140f92758: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v11177;

    // 0x140f927bd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa297b1e26328a922;

    // 0x140f927c4: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140f927d5: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12922;

    // 0x140f92801: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v13374;

    // 0x140f92814: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x54a5bbbb0af8af0f;

    // 0x140f9281d: mov dword ptr [rbp - 0x13c], ebx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x140f92865: cmp r12, rbx
    *(bytes<0>*)<sym> = 0xad46da8fce0b439f;

    // 0x140f9286c: mov dword ptr [rbp - 0x134], r11d
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140f92897: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v13655;

    // 0x140f928ef: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13720;

    // 0x140f928fc: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9291a: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9296f: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140f92a07: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v14089;

    // 0x140f92a1b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v14109;

    // 0x140f92a33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e439be98414bf5f;

    // 0x140f92a3a: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140f92a76: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v14129;

    // 0x140f92a8c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23be1a263d9294eb;

    // 0x140f92a93: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140f92ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1141a94c02bf06eb;

    // 0x140f92ae9: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14365;

    // 0x140f92af6: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14380;

    // 0x140f92b3e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v14475;

    // 0x140f92b5b: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v14505;

    // 0x140f92b6f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v14528;

    // 0x140f92b9b: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140f92bbc: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92bc4: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92be5: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92d29: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15114;

    // 0x140f92d56: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140f92d5e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15181;

    // 0x140f92d7a: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v15129;

    // 0x140f92da4: cmp dword ptr [rbp - 0x88], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dc4: cmp dword ptr [rbp - 0x18], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dcd: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92ded: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dfd: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92fb4: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15973;

    // 0x140f92fd9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x23;
    *(uint8_t*)0x7fff001fed4e = 0xb9;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x3c;
    *(uint8_t*)0x7fff001fed4b = 0xea;
    *(uint8_t*)0x7fff001fed4a = 0xee;
    *(uint8_t*)0x7fff001fed49 = 0x32;
    *(uint64_t*)0x7fff001fed48 = v15990;

    // 0x140f93018: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v16036;

    // 0x140f9303d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v16135;

    // 0x140f93052: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t726;
    *(uint8_t*)0x7fff001fedae = t727;
    *(uint8_t*)0x7fff001fedad = t728;
    *(uint8_t*)0x7fff001fedac = t729;
    *(uint8_t*)0x7fff001fedab = t730;
    *(uint8_t*)0x7fff001fedaa = t731;
    *(uint8_t*)0x7fff001feda9 = t732;
    *(uint64_t*)0x7fff001feda8 = v16168;

    // 0x140f930bd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16302;

    // 0x140f930dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v15850;

    // 0x140f93129: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v16451;

    // 0x140f931a2: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x35;
    *(uint8_t*)0x7fff001fed5e = 0xb;
    *(uint8_t*)0x7fff001fed5d = 0x55;
    *(uint8_t*)0x7fff001fed5c = 0x26;
    *(uint64_t*)0x7fff001fed58 = v16610;

    // 0x140f9321f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xd4;
    *(uint8_t*)0x7fff001fec6e = 0xa2;
    *(uint8_t*)0x7fff001fec6d = 0xb9;
    *(uint8_t*)0x7fff001fec6c = 0xac;
    *(uint8_t*)0x7fff001fec6b = 0xe5;
    *(uint8_t*)0x7fff001fec6a = 0xc6;
    *(uint8_t*)0x7fff001fec69 = 0x18;
    *(uint64_t*)0x7fff001fec68 = v16769;

    // 0x140f932a0: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x6b;
    *(uint8_t*)0x7fff001fec76 = 0xae;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0xf9;
    *(uint8_t*)0x7fff001fec73 = 0x6d;
    *(uint8_t*)0x7fff001fec72 = 0x68;
    *(uint8_t*)0x7fff001fec71 = 0xf8;
    *(uint64_t*)0x7fff001fec70 = v16922;

    // 0x140f93399: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v17200;

    // 0x140f933a5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v17217;

    // 0x140f933ae: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17232;

    // 0x140f933c3: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17259;

    // 0x140f933ce: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17278;

    // 0x140f9341a: cmp r10, rcx
    *(bytes<0>*)<sym> = t733;

    // 0x140f9344a: and r9d, edi
    *(bytes<0>*)<sym> = t734;

    // 0x140f9345f: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x2f;
    *(uint8_t*)0x7fff001fed3e = 0x9b;
    *(uint8_t*)0x7fff001fed3d = 0x2d;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x11;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0x4b;
    *(uint64_t*)0x7fff001fed38 = v17449;

    // 0x140f9346f: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17469;

    // 0x140f9347c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17489;

    // 0x140f93483: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17509;

    // 0x140f93491: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t735;
    *(uint8_t*)0x7fff001fedbe = t736;
    *(uint8_t*)0x7fff001fedbd = t737;
    *(uint8_t*)0x7fff001fedbc = t738;
    *(uint8_t*)0x7fff001fedbb = t739;
    *(uint8_t*)0x7fff001fedba = t740;
    *(uint8_t*)0x7fff001fedb9 = t741;
    *(uint64_t*)0x7fff001fedb8 = v17434;

    // 0x140f934a3: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17556;

    // 0x140f934cb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v17594;

    // 0x140f93537: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x31;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x85;
    *(uint8_t*)0x7fff001fed44 = 0xf0;
    *(uint8_t*)0x7fff001fed43 = 0xe0;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0x2f;
    *(uint64_t*)0x7fff001fed40 = v17714;

    // 0x140f93551: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17732;

    // 0x140f93598: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb5;
    *(uint8_t*)0x7fff001fed36 = 0xe8;
    *(uint8_t*)0x7fff001fed35 = 0xf9;
    *(uint8_t*)0x7fff001fed34 = 0x19;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0xba;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v17842;

    // 0x140f935a9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17862;

    // 0x140f93639: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x140f93646: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18057;

    // 0x140f93651: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18075;

    // 0x140f93667: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x90bb68dac45d0048;

    // 0x140f93670: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18114;

    // 0x140f936b1: mov qword ptr [r13 + rcx], r10
    *(uint8_t*)0x7fff001feca7 = t742;
    *(uint8_t*)0x7fff001feca6 = t743;
    *(uint8_t*)0x7fff001feca5 = t744;
    *(uint8_t*)0x7fff001feca4 = t745;
    *(uint8_t*)0x7fff001feca3 = t746;
    *(uint8_t*)0x7fff001feca2 = t747;
    *(uint8_t*)0x7fff001feca1 = t748;
    *(uint64_t*)0x7fff001feca0 = v18173;

    // 0x140f936c1: mov qword ptr [r10 + rcx], r13
    *(uint64_t*)0x7fff001feca0 = v18190;

    // 0x140f936e3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x25e20bfd850e6c33;

    // 0x140f936f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18253;

    // 0x140f93711: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18270;

    // 0x140f9371e: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140f9375e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18338;

    // 0x140f93770: mov qword ptr [r10 + r13], rcx
    *(uint8_t*)0x7fff001feca7 = 0x6b;
    *(uint8_t*)0x7fff001feca6 = 0xae;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0xf9;
    *(uint8_t*)0x7fff001feca3 = 0x6d;
    *(uint8_t*)0x7fff001feca2 = 0x68;
    *(uint8_t*)0x7fff001feca1 = 0xf8;
    *(uint64_t*)0x7fff001feca0 = v18351;

    // 0x140f93788: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe4514fbc4e96f096;

    // 0x140f93793: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140f937a3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18414;

    // 0x140f9383a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x4a;
    *(uint8_t*)0x7fff001fed96 = 0xa;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0x9c;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0xf3;
    *(uint64_t*)0x7fff001fed90 = v18605;

    // 0x140f938a1: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x2d;
    *(uint8_t*)0x7fff001fed1e = 0x55;
    *(uint8_t*)0x7fff001fed1d = 0xdc;
    *(uint8_t*)0x7fff001fed1c = 0x94;
    *(uint8_t*)0x7fff001fed1b = 0xc6;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0x44;
    *(uint64_t*)0x7fff001fed18 = v18746;

    // 0x140f938c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18786;

    // 0x140f93919: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18950;

    // 0x140f93924: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t749;
    *(uint8_t*)0x7fff001fed26 = t750;
    *(uint8_t*)0x7fff001fed25 = t751;
    *(uint8_t*)0x7fff001fed24 = t752;
    *(uint8_t*)0x7fff001fed23 = t753;
    *(uint8_t*)0x7fff001fed22 = t754;
    *(uint8_t*)0x7fff001fed21 = t755;
    *(uint64_t*)0x7fff001fed20 = v18972;

    // 0x140f93a1f: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19264;

    // 0x140f93a63: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t749;
    *(uint8_t*)0x7fff001fee46 = t750;
    *(uint8_t*)0x7fff001fee45 = t751;
    *(uint8_t*)0x7fff001fee44 = t752;
    *(uint8_t*)0x7fff001fee43 = t753;
    *(uint8_t*)0x7fff001fee42 = t754;
    *(uint8_t*)0x7fff001fee41 = t755;
    *(uint64_t*)0x7fff001fee40 = v18972;

    // 0x140f93a66: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t756;
    *(uint8_t*)0x7fff001fee4e = t757;
    *(uint8_t*)0x7fff001fee4d = t758;
    *(uint8_t*)0x7fff001fee4c = t759;
    *(uint8_t*)0x7fff001fee4b = t760;
    *(uint8_t*)0x7fff001fee4a = t761;
    *(uint8_t*)0x7fff001fee49 = t762;
    *(uint64_t*)0x7fff001fee48 = v19378;

    // 0x140f93aaf: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19475;

    // 0x140f93ad9: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t763;
    *(uint8_t*)0x7fff001fee76 = t764;
    *(uint8_t*)0x7fff001fee75 = t765;
    *(uint8_t*)0x7fff001fee74 = t766;
    *(uint8_t*)0x7fff001fee73 = t767;
    *(uint8_t*)0x7fff001fee72 = t768;
    *(uint8_t*)0x7fff001fee71 = t769;
    *(uint64_t*)0x7fff001fee70 = v19552;

    // 0x140f93afe: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v19608;

    // 0x140f93b1a: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v19643;

    // 0x140f93b40: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19690;

    // 0x140f93b5d: mov qword ptr [rbx + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v19686;

    // 0x140f93c0e: mov qword ptr [rbx + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v19934;

    // 0x140f93c15: mov qword ptr [rbx + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v19926;

    // 0x140f93ca0: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t770;
    *(uint8_t*)0x7fff001fef2e = t771;
    *(uint8_t*)0x7fff001fef2d = t772;
    *(uint8_t*)0x7fff001fef2c = t773;
    *(uint8_t*)0x7fff001fef2b = t774;
    *(uint8_t*)0x7fff001fef2a = t775;
    *(uint8_t*)0x7fff001fef29 = t776;
    *(uint64_t*)0x7fff001fef28 = v20107;

    // 0x140f93cc0: imul edx, r9d, 0xcb60bea9
    *(bytes<0>*)<sym> = t777;

    // 0x140f93d4b: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t778;
    *(uint8_t*)0x7fff001fef36 = t779;
    *(uint8_t*)0x7fff001fef35 = t780;
    *(uint8_t*)0x7fff001fef34 = t781;
    *(uint8_t*)0x7fff001fef33 = t782;
    *(uint8_t*)0x7fff001fef32 = t783;
    *(uint8_t*)0x7fff001fef31 = t784;
    *(uint64_t*)0x7fff001fef30 = v20343;

    // 0x140f93d67: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v20378;

    // 0x140f93d86: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v20413;

    // 0x140f93da5: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v20448;

    // 0x140f93e2b: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v20667;

    // 0x140f93e66: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20724;

    // 0x140f93e78: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20741;

    // 0x140f93e90: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20768;

    // 0x140f9401b: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v21295;

    // 0x140f940ea: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v21572;

    // 0x140f9410c: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v21602;

    // 0x140f94135: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t792;
    *(uint8_t*)0x7fff001fefee = t793;
    *(uint8_t*)0x7fff001fefed = t794;
    *(uint8_t*)0x7fff001fefec = t795;
    *(uint8_t*)0x7fff001fefeb = t796;
    *(uint8_t*)0x7fff001fefea = t797;
    *(uint8_t*)0x7fff001fefe9 = t798;
    *(uint64_t*)0x7fff001fefe8 = v21643;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v21896;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint8_t*)0x7fff001ff360 = 0x0;
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint128_t*)0x7fff001ff358 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t799;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff357 = v2644;
    *(uint8_t*)0x7fff001ff356 = v2645;
    *(uint8_t*)0x7fff001ff355 = v2646;
    *(uint8_t*)0x7fff001ff354 = v2647;
    *(uint8_t*)0x7fff001ff353 = v2648;
    *(uint8_t*)0x7fff001ff352 = v2649;
    *(uint8_t*)0x7fff001ff351 = v2650;
    *(uint8_t*)0x7fff001ff350 = v2651;
    *(uint8_t*)0x7fff001ff34f = v21306;
    *(uint8_t*)0x7fff001ff34e = v21307;
    *(uint8_t*)0x7fff001ff34d = v21308;
    *(uint8_t*)0x7fff001ff34c = v21309;
    *(uint8_t*)0x7fff001ff34b = v21310;
    *(uint8_t*)0x7fff001ff34a = v21311;
    *(uint8_t*)0x7fff001ff349 = v21312;
    *(uint128_t*)0x7fff001ff348 = v21982;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint128_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t800;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2e7 = v2494;
    *(uint8_t*)0x7fff001ff2e6 = v2495;
    *(uint8_t*)0x7fff001ff2e5 = v2496;
    *(uint8_t*)0x7fff001ff2e4 = v2497;
    *(uint8_t*)0x7fff001ff2e3 = v2498;
    *(uint8_t*)0x7fff001ff2e2 = v2499;
    *(uint8_t*)0x7fff001ff2e1 = v2500;
    *(uint8_t*)0x7fff001ff2e0 = v2501;
    *(uint8_t*)0x7fff001ff2df = v2483;
    *(uint8_t*)0x7fff001ff2de = v2484;
    *(uint8_t*)0x7fff001ff2dd = v2485;
    *(uint8_t*)0x7fff001ff2dc = v2486;
    *(uint8_t*)0x7fff001ff2db = v2487;
    *(uint8_t*)0x7fff001ff2da = v2488;
    *(uint8_t*)0x7fff001ff2d9 = v2489;
    *(uint128_t*)0x7fff001ff2d8 = v22193;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t801;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v20387;
    *(uint8_t*)0x7fff001ff2d6 = v20388;
    *(uint8_t*)0x7fff001ff2d5 = v20389;
    *(uint8_t*)0x7fff001ff2d4 = v20390;
    *(uint8_t*)0x7fff001ff2d3 = v20391;
    *(uint8_t*)0x7fff001ff2d2 = v20392;
    *(uint8_t*)0x7fff001ff2d1 = v20393;
    *(uint8_t*)0x7fff001ff2d0 = v20394;
    *(uint8_t*)0x7fff001ff2cf = v20352;
    *(uint8_t*)0x7fff001ff2ce = v20353;
    *(uint8_t*)0x7fff001ff2cd = v20354;
    *(uint8_t*)0x7fff001ff2cc = v20355;
    *(uint8_t*)0x7fff001ff2cb = v20356;
    *(uint8_t*)0x7fff001ff2ca = v20357;
    *(uint8_t*)0x7fff001ff2c9 = v20358;
    *(uint128_t*)0x7fff001ff2c8 = v22224;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t802;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2c7 = v20116;
    *(uint8_t*)0x7fff001ff2c6 = v20117;
    *(uint8_t*)0x7fff001ff2c5 = v20118;
    *(uint8_t*)0x7fff001ff2c4 = v20119;
    *(uint8_t*)0x7fff001ff2c3 = v20120;
    *(uint8_t*)0x7fff001ff2c2 = v20121;
    *(uint8_t*)0x7fff001ff2c1 = v20122;
    *(uint8_t*)0x7fff001ff2c0 = v20123;
    *(uint8_t*)0x7fff001ff2bf = v19943;
    *(uint8_t*)0x7fff001ff2be = v19944;
    *(uint8_t*)0x7fff001ff2bd = v19945;
    *(uint8_t*)0x7fff001ff2bc = v19946;
    *(uint8_t*)0x7fff001ff2bb = v19947;
    *(uint8_t*)0x7fff001ff2ba = v19948;
    *(uint8_t*)0x7fff001ff2b9 = v19949;
    *(uint128_t*)0x7fff001ff2b8 = v22255;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x1;
    *(uint8_t*)0x7fff001ff29b = 0x40;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x3d;
    *(uint128_t*)0x7fff001ff298 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x7f;
    *(uint8_t*)0x7fff001ff284 = 0xff;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x1f;
    *(uint8_t*)0x7fff001ff281 = 0xf0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x2;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t803;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2143;
    *(uint8_t*)0x7fff001ff216 = v2144;
    *(uint8_t*)0x7fff001ff215 = v2145;
    *(uint8_t*)0x7fff001ff214 = v2146;
    *(uint8_t*)0x7fff001ff213 = v2147;
    *(uint8_t*)0x7fff001ff212 = v2148;
    *(uint8_t*)0x7fff001ff211 = v2149;
    *(uint8_t*)0x7fff001ff210 = v2150;
    *(uint8_t*)0x7fff001ff20f = v19561;
    *(uint8_t*)0x7fff001ff20e = v19562;
    *(uint8_t*)0x7fff001ff20d = v19563;
    *(uint8_t*)0x7fff001ff20c = v19564;
    *(uint8_t*)0x7fff001ff20b = v19565;
    *(uint8_t*)0x7fff001ff20a = v19566;
    *(uint8_t*)0x7fff001ff209 = v19567;
    *(uint128_t*)0x7fff001ff208 = v22586;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t804;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1e7 = v19400;
    *(uint8_t*)0x7fff001ff1e6 = v19401;
    *(uint8_t*)0x7fff001ff1e5 = v19402;
    *(uint8_t*)0x7fff001ff1e4 = v19403;
    *(uint8_t*)0x7fff001ff1e3 = v19404;
    *(uint8_t*)0x7fff001ff1e2 = v19405;
    *(uint8_t*)0x7fff001ff1e1 = v19406;
    *(uint8_t*)0x7fff001ff1e0 = v19407;
    *(uint8_t*)0x7fff001ff1df = v19389;
    *(uint8_t*)0x7fff001ff1de = v19390;
    *(uint8_t*)0x7fff001ff1dd = v19391;
    *(uint8_t*)0x7fff001ff1dc = v19392;
    *(uint8_t*)0x7fff001ff1db = v19393;
    *(uint8_t*)0x7fff001ff1da = v19394;
    *(uint8_t*)0x7fff001ff1d9 = v19395;
    *(uint128_t*)0x7fff001ff1d8 = v22677;

    // 0x1418bf1e7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff1df = t805;
    *(uint8_t*)0x7fff001ff1de = t806;
    *(uint8_t*)0x7fff001ff1dd = t807;
    *(uint8_t*)0x7fff001ff1dc = t808;
    *(uint8_t*)0x7fff001ff1db = t809;
    *(uint8_t*)0x7fff001ff1da = t810;
    *(uint8_t*)0x7fff001ff1d9 = t811;
    *(uint64_t*)0x7fff001ff1d8 = v22732;

    // 0x1418bf1f8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff37f = t812;
    *(uint8_t*)0x7fff001ff37e = t813;
    *(uint8_t*)0x7fff001ff37d = t814;
    *(uint8_t*)0x7fff001ff37c = t815;
    *(uint8_t*)0x7fff001ff37b = t816;
    *(uint8_t*)0x7fff001ff37a = t817;
    *(uint8_t*)0x7fff001ff379 = t818;
    *(uint64_t*)0x7fff001ff378 = v22753;

    // 0x1413be726: push rbp
    *(uint8_t*)0x7fff001ff1c7 = t819;
    *(uint8_t*)0x7fff001ff1c6 = t820;
    *(uint8_t*)0x7fff001ff1c5 = t821;
    *(uint8_t*)0x7fff001ff1c4 = t822;
    *(uint8_t*)0x7fff001ff1c3 = t823;
    *(uint8_t*)0x7fff001ff1c2 = t824;
    *(uint8_t*)0x7fff001ff1c1 = t825;
    *(uint64_t*)0x7fff001ff1c0 = v21892;

    // 0x1413be74d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t826;

    // 0x1413be754: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v22835;

    // 0x1413be767: cmp rbx, rcx
    *(bytes<0>*)<sym> = t827;

    // 0x1413be788: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001ff18f = 0xff;
    *(uint8_t*)0x7fff001ff18e = 0xff;
    *(uint8_t*)0x7fff001ff18d = 0xff;
    *(uint8_t*)0x7fff001ff18c = 0xff;
    *(uint8_t*)0x7fff001ff18b = 0xff;
    *(uint8_t*)0x7fff001ff18a = 0xff;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v22878;

    // 0x1413be79d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff19f = t828;
    *(uint8_t*)0x7fff001ff19e = t829;
    *(uint8_t*)0x7fff001ff19d = t830;
    *(uint8_t*)0x7fff001ff19c = t831;
    *(uint8_t*)0x7fff001ff19b = t832;
    *(uint8_t*)0x7fff001ff19a = t833;
    *(uint8_t*)0x7fff001ff199 = t834;
    *(uint64_t*)0x7fff001ff198 = v22915;

    // 0x1413be7ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x1413be7b3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint64_t*)0x7fff001ff1a8 = v22947;

    // 0x1413be7e3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff197 = t836;
    *(uint8_t*)0x7fff001ff196 = t837;
    *(uint8_t*)0x7fff001ff195 = t838;
    *(uint8_t*)0x7fff001ff194 = t839;
    *(uint8_t*)0x7fff001ff193 = t840;
    *(uint8_t*)0x7fff001ff192 = t841;
    *(uint8_t*)0x7fff001ff191 = t842;
    *(uint64_t*)0x7fff001ff190 = v22997;

    // 0x1413be7f1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x1413be7f4: setb byte ptr [rbp - 0x10]
    *(uint8_t*)0x7fff001ff1b0 = t844;
    *(uint8_t*)0x7fff001ff1b0 = t844;

    // 0x1413be804: cmp rbx, rcx
    *(bytes<0>*)<sym> = t845;

    // 0x1413be80a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = t846;
    *(uint32_t*)0x7fff001ff1a0 = t847;

    // 0x1413be868: mov ecx, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x1413be86a: and ecx, eax
    *(bytes<0>*)<sym> = t849;

    // 0x1413be86c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff17f = t850;
    *(uint8_t*)0x7fff001ff17e = t851;
    *(uint8_t*)0x7fff001ff17d = t852;
    *(uint8_t*)0x7fff001ff17c = t853;
    *(uint8_t*)0x7fff001ff17b = t854;
    *(uint8_t*)0x7fff001ff17a = t855;
    *(uint8_t*)0x7fff001ff179 = t856;
    *(uint64_t*)0x7fff001ff178 = v23160;

    // 0x1413be882: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001ff11f = 0x3d;
    *(uint8_t*)0x7fff001ff11e = 0xbf;
    *(uint8_t*)0x7fff001ff11d = 0xe5;
    *(uint8_t*)0x7fff001ff11c = 0xa4;
    *(uint8_t*)0x7fff001ff11b = 0x28;
    *(uint8_t*)0x7fff001ff11a = 0x7b;
    *(uint8_t*)0x7fff001ff119 = 0x8a;
    *(uint64_t*)0x7fff001ff118 = v23194;

    // 0x1413be88f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v23212;

    // 0x1413be8a0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v23107;

    // 0x1413be8cc: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001ff0e7 = 0xbf;
    *(uint8_t*)0x7fff001ff0e6 = 0x90;
    *(uint8_t*)0x7fff001ff0e5 = 0xfe;
    *(uint8_t*)0x7fff001ff0e4 = 0xad;
    *(uint8_t*)0x7fff001ff0e3 = 0xc7;
    *(uint8_t*)0x7fff001ff0e2 = 0x29;
    *(uint8_t*)0x7fff001ff0e1 = 0x9e;
    *(uint64_t*)0x7fff001ff0e0 = v23152;

    // 0x1413be8e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff12f = 0x46;
    *(uint8_t*)0x7fff001ff12e = 0xf6;
    *(uint8_t*)0x7fff001ff12d = 0x47;
    *(uint8_t*)0x7fff001ff12c = 0x96;
    *(uint8_t*)0x7fff001ff12b = 0x38;
    *(uint8_t*)0x7fff001ff12a = 0x3;
    *(uint8_t*)0x7fff001ff129 = 0x71;
    *(uint64_t*)0x7fff001ff128 = v23318;

    // 0x1413be92b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa600fb22793121ca;

    // 0x1413be931: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v23420;

    // 0x1413be939: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v23433;

    // 0x1413be9dc: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001ff0ef = t857;
    *(uint8_t*)0x7fff001ff0ee = t858;
    *(uint8_t*)0x7fff001ff0ed = t859;
    *(uint8_t*)0x7fff001ff0ec = t860;
    *(uint8_t*)0x7fff001ff0eb = t861;
    *(uint8_t*)0x7fff001ff0ea = t862;
    *(uint8_t*)0x7fff001ff0e9 = t863;
    *(uint64_t*)0x7fff001ff0e8 = v23546;

    // 0x1413be9f0: mov edx, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x1413be9f5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001ff1bf = t864;
    *(uint8_t*)0x7fff001ff1bf = t864;

    // 0x1413bea3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t865;

    // 0x1413bea47: movzx ecx, r8b
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1413bea4b: and edi, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1413bea50: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001ff127 = t869;
    *(uint8_t*)0x7fff001ff126 = t870;
    *(uint8_t*)0x7fff001ff125 = t871;
    *(uint8_t*)0x7fff001ff124 = t872;
    *(uint8_t*)0x7fff001ff123 = t873;
    *(uint8_t*)0x7fff001ff122 = t874;
    *(uint8_t*)0x7fff001ff121 = t875;
    *(uint64_t*)0x7fff001ff120 = v23751;
```
