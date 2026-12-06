# Devirtualized pseudocode — chain bdll_1803c3ff3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3ff3` |
| seed | `0x840350ef5e05c3d2` |
| insns_emulated | `4000` |
| expected_insns | `1465` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1352` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1362 |
| raw mem_writes | 6389 |
| stmts after lifting | 2885 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 828 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1354
```

## CSE common sub-expressions

```
    t1 = (v2917 ^ v2915)
    t2 = (v2919 * v2915)
    t3 = (v2930 >> 0x3c)
    t4 = (v2939 >> 0x20)
    t5 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
    t6 = (v2948 ^ v2926)
    t7 = (v2964 ^ v2962)
    t8 = (v2966 * v2962)
    t9 = (v2977 >> 0x3c)
   t10 = (v2986 >> 0x20)
   t11 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t12 = (v2955 * v2915)
   t13 = (v2995 ^ v2973)
   t14 = (v3006 * v2962)
   t15 = (v3013 ^ v3002)
   t16 = (v3026 ^ v3024)
   t17 = (v3028 * v3024)
   t18 = (v3039 >> 0x3c)
   t19 = (v3048 >> 0x20)
   t20 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
   t21 = (v3064 + v3017)
   t22 = (v3057 ^ v3035)
   t23 = (v3074 * v3024)
   t24 = (v3081 ^ v3002)
   t25 = (v3092 ^ v3085)
   t26 = (v3103 ^ v3101)
   t27 = (v3105 * v3101)
   t28 = (v3116 >> 0x3c)
   t29 = (v3125 >> 0x20)
   t30 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t31 = (v3134 ^ v3112)
   t32 = (v3141 * v3101)
   t33 = (v3148 ^ v3002)
   t34 = (v3159 ^ v3152)
   t35 = (v3161 | v3094)
   t36 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3184)
   t38 = (v3186 * v3184)
   t39 = (v3197 >> 0x3c)
   t40 = (v3206 >> 0x20)
   t41 = (v3208 >> (zext<64>(extract<7:0>(v3199)) & 0x3f))
   t42 = (v3217 ^ v3193)
   t43 = (v3224 * v3184)
   t44 = (v3231 ^ v3002)
   t45 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3256)
   t47 = (v3257 * v3066)
   t48 = (v3279 + v3264)
   t49 = concat(extract<63:8>(v3152), 0x1)
   t50 = (v3664 ^ v2057)
   t51 = zext<?>(v3765)
   t52 = -(v4060)
   t53 = (v4081 - v4058)
   t54 = (v4083 + 0x424a1)
   t55 = (v4264 - v4058)
   t56 = (v4290 - v4099)
   t57 = (v4300 + v4292)
   t58 = (v4590 - v4393)
   t59 = (v4600 + v4592)
   t60 = (v4871 + v4592)
   t61 = (v4878 - v4623)
   t62 = (v4894 + v4886)
   t63 = (v4592 - v4910)
   t64 = (v4920 + v4912)
   t65 = (v5008 - v3264)
   t66 = (v5023 - v4393)
   t67 = (v5025 - v4623)
   t68 = (v5041 - v5062)
   t69 = (v5087 + v5079)
   t70 = (v4393 + v3281)
   t71 = (v5097 + v4910)
   t72 = (v5105 + v5062)
   t73 = (v5121 + v5113)
   t74 = (v4678 - v5154)
   t75 = (v5156 - v5145)
   t76 = (v5172 + v5164)
   t77 = (v5266 + v5274)
   t78 = (v5297 - v5154)
   t79 = (v5299 - v5288)
   t80 = (v5315 + v5307)
   t81 = (v5339 + v5325)
   t82 = (v5357 - v5355)
   t83 = (v5380 - v5355)
   t84 = (v5403 + v5395)
   t85 = (v5424 + v5420)
   t86 = (v5426 - v5420)
   t87 = (v5461 + v5434)
   t88 = (v5484 ^ v3766)
   t89 = -(v5492)
   t90 = concat(extract<63:8>(v5465), 0x1)
   t91 = concat(extract<63:8>(v5465), 0x0)
   t92 = (v5611 + v5492)
   t93 = (v5749 + v4271)
   t94 = (v5775 + v5767)
   t95 = (v5789 - v5785)
   t96 = (v5805 + v5797)
   t97 = (v5815 + v5785)
   t98 = (v5831 + v5823)
   t99 = (v6030 + v5135)
  t100 = (v6087 ^ v6085)
  t101 = concat(0x0, (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))
  t102 = (v6142 - v6089)
  t103 = (v6150 * v6115)
  t104 = concat(0x0, (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t105 = (v6132 + v6181)
  t106 = (v6194 - v6089)
  t107 = (v6202 - v6158)
  t108 = (v6210 * v6179)
  t109 = (v6089 + v6128)
  t110 = (v6224 + v6158)
  t111 = (v6232 + v6218)
  t112 = concat(0x0, (((~(v6284) & ~(v6288)) == 1) ? 0x1 : 0x0))
  t113 = (v6589 ^ v6587)
  t114 = (v6591 * v6587)
  t115 = (v6602 >> 0x3c)
  t116 = (v6611 >> 0x20)
  t117 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t118 = (v6620 ^ v6598)
  t119 = (v6627 * v6587)
  t120 = (v6640 ^ v6638)
  t121 = (v6642 * v6638)
  t122 = (v6653 >> 0x3c)
  t123 = (v6662 >> 0x20)
  t124 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t125 = (v6671 ^ v6649)
  t126 = (v6678 * v6638)
  t127 = zext<?>(v6725)
  t128 = concat(extract<63:8>(v6726), (extract<7:0>(v6085) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0)))
  t129 = (v6634 ^ v6685)
  t130 = concat(0x0, ((v6761 == 1) ? 0x1 : 0x0))
  t131 = (v6771 ^ v6769)
  t132 = (v6773 * v6769)
  t133 = (v6784 >> 0x3c)
  t134 = (v6793 >> 0x20)
  t135 = (v6795 >> (zext<64>(extract<7:0>(v6786)) & 0x3f))
  t136 = (v6802 ^ v6780)
  t137 = (v6809 * v6769)
  t138 = (v6816 ^ v6685)
  t139 = concat(0x0, ((v6853 == 1) ? 0x1 : 0x0))
  t140 = (v6872 ^ v6870)
  t141 = (v6874 * v6870)
  t142 = (v6885 >> 0x3c)
  t143 = (v6894 >> 0x20)
  t144 = (v6896 >> (zext<64>(extract<7:0>(v6887)) & 0x3f))
  t145 = (v6903 ^ v6881)
  t146 = (v6910 * v6870)
  t147 = zext<?>(v6921)
  t148 = concat(extract<63:8>(v6922), (((v6761 == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v6922), ((((v6761 == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0)))
  t150 = (v6917 ^ v6685)
  t151 = zext<?>(v6955)
  t152 = concat(extract<63:8>(v6956), ~(extract<7:0>(v6085)))
  t153 = concat(0x0, ((v6953 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v6956), (~(extract<7:0>(v6085)) | ((v6263 == 1) ? 0x1 : 0x0)))
  t155 = zext<?>(v6990)
  t156 = zext<?>(v6993)
  t157 = zext<?>(v7013)
  t158 = zext<?>(v7016)
  t159 = zext<?>(v7025)
  t160 = (v6994 | v7026)
  t161 = (v7039 | v7057)
  t162 = (v7082 * v7075)
  t163 = (v7088 + v7084)
  t164 = (v7102 * v6579)
  t165 = (v7115 ^ v7113)
  t166 = (v7119 * v7113)
  t167 = (v7130 >> 0x3c)
  t168 = (v7139 >> 0x20)
  t169 = (v7141 >> (zext<64>(extract<7:0>(v7132)) & 0x3f))
  t170 = (v7157 ^ v7155)
  t171 = (v7159 * v7155)
  t172 = (v7170 >> 0x3c)
  t173 = (v7179 >> 0x20)
  t174 = (v7181 >> (zext<64>(extract<7:0>(v7172)) & 0x3f))
  t175 = (v7148 ^ v7126)
  t176 = (v7195 * v7113)
  t177 = (v7188 ^ v7166)
  t178 = (v7206 * v7155)
  t179 = (v7219 ^ v7217)
  t180 = (v7221 * v7217)
  t181 = (v7232 >> 0x3c)
  t182 = (v7241 >> 0x20)
  t183 = (v7243 >> (zext<64>(extract<7:0>(v7234)) & 0x3f))
  t184 = (v7250 ^ v7228)
  t185 = (v7257 * v7217)
  t186 = (v7098 * v5278)
  t187 = (v7283 ^ v6085)
  t188 = (v7303 - v7285)
  t189 = (v7313 + v7305)
  t190 = (v7305 + v2053)
  t191 = (v7353 ^ v7202)
  t192 = (v7373 + v7355)
  t193 = (v7264 ^ v7202)
  t194 = concat(0x0, ((v7405 == 1) ? 0x1 : 0x0))
  t195 = (v7429 ^ v7416)
  t196 = (v7431 * v7416)
  t197 = (v7442 >> 0x3c)
  t198 = (v7451 >> 0x20)
  t199 = (v7453 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t200 = (v7460 ^ v7438)
  t201 = (v7467 * v7416)
  t202 = (v7474 ^ v7202)
  t203 = concat(extract<63:8>(v7268), ((v7493 == 1) ? 0x1 : 0x0))
  t204 = (v7503 ^ v7501)
  t205 = (v7505 * v7501)
  t206 = (v7516 >> 0x3c)
  t207 = (v7525 >> 0x20)
  t208 = (v7527 >> (zext<64>(extract<7:0>(v7518)) & 0x3f))
  t209 = (v7534 ^ v7512)
  t210 = (v7541 * v7501)
  t211 = (v7548 ^ v7202)
  t212 = zext<?>(v7559)
  t213 = concat(extract<63:8>(v7560), (((v7493 == 1) ? 0x1 : 0x0) & ((v7405 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, ((v7584 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v7588)
  t216 = (v7600 ^ v7598)
  t217 = (v7602 * v7598)
  t218 = (v7613 >> 0x3c)
  t219 = (v7622 >> 0x20)
  t220 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t221 = (v7631 ^ v7609)
  t222 = (v7638 * v7598)
  t223 = (v7651 ^ v7649)
  t224 = (v7653 * v7649)
  t225 = (v7664 >> 0x3c)
  t226 = (v7673 >> 0x20)
  t227 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
  t228 = (v7682 ^ v7660)
  t229 = (v7689 * v7649)
  t230 = zext<?>(v7701)
  t231 = zext<?>(v7704)
  t232 = (v7375 * v7705)
  t233 = (v7696 ^ v7645)
  t234 = concat(extract<63:8>(v7589), ((v7742 == 0) ? 0x1 : 0x0))
  t235 = (v7752 ^ v7750)
  t236 = (v7754 * v7750)
  t237 = (v7765 >> 0x3c)
  t238 = (v7774 >> 0x20)
  t239 = (v7776 >> (zext<64>(extract<7:0>(v7767)) & 0x3f))
  t240 = (v7783 ^ v7761)
  t241 = (v7790 * v7750)
  t242 = (v7797 ^ v7645)
  t243 = concat(extract<63:8>(v7117), ((v7816 == 0) ? 0x1 : 0x0))
  t244 = (v7826 ^ v7824)
  t245 = (v7828 * v7824)
  t246 = (v7839 >> 0x3c)
  t247 = (v7848 >> 0x20)
  t248 = (v7850 >> (zext<64>(extract<7:0>(v7841)) & 0x3f))
  t249 = (v7857 ^ v7835)
  t250 = (v7864 * v7824)
  t251 = (v7871 ^ v7645)
  t252 = zext<?>(v7882)
  t253 = concat(extract<63:8>(v7883), (((v7816 == 0) ? 0x1 : 0x0) | ((v7742 == 0) ? 0x1 : 0x0)))
  t254 = concat(extract<63:8>(v7589), ((v7900 == 0) ? 0x1 : 0x0))
  t255 = zext<?>(v7909)
  t256 = (v7914 ^ v7912)
  t257 = (v7916 * v7912)
  t258 = (v7927 >> 0x3c)
  t259 = (v7936 >> 0x20)
  t260 = (v7938 >> (zext<64>(extract<7:0>(v7929)) & 0x3f))
  t261 = (v7945 ^ v7923)
  t262 = (v7952 * v7912)
  t263 = (v7965 ^ v7963)
  t264 = (v7967 * v7963)
  t265 = (v7978 >> 0x3c)
  t266 = (v7987 >> 0x20)
  t267 = (v7989 >> (zext<64>(extract<7:0>(v7980)) & 0x3f))
  t268 = (v7996 ^ v7974)
  t269 = (v8003 * v7963)
  t270 = concat(extract<63:8>(v7883), ((((v7816 == 0) ? 0x1 : 0x0) | ((v7742 == 0) ? 0x1 : 0x0)) | ((v7900 == 0) ? 0x1 : 0x0)))
  t271 = zext<?>(v8022)
  t272 = zext<?>(v8027)
  t273 = (v8046 - v7723)
  t274 = (v8048 * v8028)
  t275 = (v8010 ^ v7959)
  t276 = concat(extract<63:8>(v8060), ((v8075 == 1) ? 0x1 : 0x0))
  t277 = (v8085 ^ v8083)
  t278 = (v8087 * v8083)
  t279 = (v8098 >> 0x3c)
  t280 = (v8107 >> 0x20)
  t281 = (v8109 >> (zext<64>(extract<7:0>(v8100)) & 0x3f))
  t282 = (v8116 ^ v8094)
  t283 = (v8123 * v8083)
  t284 = (v8130 ^ v7959)
  t285 = concat(0x0, ((v8156 == 1) ? 0x1 : 0x0))
  t286 = (v8169 ^ v8167)
  t287 = (v8171 * v8167)
  t288 = (v8182 >> 0x3c)
  t289 = (v8193 >> 0x20)
  t290 = (v8195 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t291 = (v8202 ^ v8178)
  t292 = (v8209 * v8167)
  t293 = zext<?>(v8220)
  t294 = concat(extract<63:8>(v8221), (((v8075 == 1) ? 0x1 : 0x0) & ((v8156 == 1) ? 0x1 : 0x0)))
  t295 = concat(extract<63:8>(v8221), ((((v8075 == 1) ? 0x1 : 0x0) & ((v8156 == 1) ? 0x1 : 0x0)) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))
  t296 = (v8216 ^ v7959)
  t297 = concat(0x0, ((v8259 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v8263)
  t299 = (v7910 ^ v8273)
  t300 = (v8275 * v8273)
  t301 = (v8286 >> 0x3c)
  t302 = (v8295 >> 0x20)
  t303 = (v8297 >> (zext<64>(extract<7:0>(v8288)) & 0x3f))
  t304 = (v8304 ^ v8282)
  t305 = (v8404 * v8273)
  t306 = (v8411 ^ v7959)
  t307 = (v8056 + v7723)
  t308 = (v8441 - v8433)
  t309 = (v8451 + v8443)
  t310 = zext<?>(v8462)
  t311 = zext<?>(v8465)
  t312 = (v8453 * v8466)
  t313 = (v8484 + v8433)
  t314 = zext<?>(v8556)
  t315 = zext<?>(v8565)
  t316 = (v8579 - v8528)
  t317 = (v8581 * v8566)
  t318 = (v8547 - v8528)
  t319 = (v8593 - v8589)
  t320 = (v8611 * v6579)
  t321 = (v8619 * v8617)
  t322 = (v8625 * v6579)
  t323 = (v8631 * v8617)
  t324 = (v8637 * v6579)
  t325 = (v6579 ^ v8648)
  t326 = (v8650 * v8648)
  t327 = (v8661 >> 0x3c)
  t328 = (v8670 >> 0x20)
  t329 = (v8672 >> (zext<64>(extract<7:0>(v8663)) & 0x3f))
  t330 = (v8686 + v8601)
  t331 = (v8679 ^ v8657)
  t332 = (v8696 * v8648)
  t333 = (v8703 ^ v6685)
  t334 = (v8731 + v8528)
  t335 = (v8741 - v8528)
  t336 = (v8743 - v8589)
  t337 = (v8767 - v8733)
  t338 = (v8733 + v8322)
  t339 = (v8769 * v7026)
  t340 = (v8777 + v8785)
  t341 = (v8759 - v8785)
  t342 = (v8805 + v8797)
  t343 = (v8807 * v6994)
  t344 = (v8815 + v8789)
  t345 = (v8866 * v7057)
  t346 = (v8872 - v8868)
  t347 = (v8868 + v7285)
  t348 = (v8892 + v8890)
  t349 = (v8874 * v8902)
  t350 = (v8894 + v8904)
  t351 = (v8929 * v8931)
  t352 = (v8948 | v8609)
  t353 = (v8957 | v8939)
  t354 = (v8959 * v8931)
  t355 = (v8972 * v8966)
  t356 = (v8974 + v8933)
  t357 = (v8931 * v8970)
  t358 = (v8986 + v6181)
  t359 = (v8966 * v8998)
  t360 = (v9000 + v8990)
  t361 = (v9004 * v8902)
  t362 = (v9012 + v8978)
  t363 = (v8621 + v7117)
  t364 = (v8613 * v9045)
  t365 = (v8627 + v9047)
  t366 = (v9051 * v8946)
  t367 = (v9037 + v9059)
  t368 = (v9047 - v9059)
  t369 = (v8633 + v9071)
  t370 = (v9089 + v9071)
  t371 = (v9079 * v8939)
  t372 = (v9063 + v9105)
  t373 = (v9097 - v9105)
  t374 = (v9117 * v8902)
  t375 = (v9125 + v9109)
  t376 = (v8939 | v8902)
  t377 = (v9148 | v9155)
  t378 = (v9157 | v8950)
  t379 = (v9164 * v9173)
  t380 = zext<?>(v9247)
  t381 = concat(extract<63:8>(v9248), (((v7584 == 1) ? 0x1 : 0x0) & ((v7493 == 1) ? 0x1 : 0x0)))
  t382 = zext<?>(v9258)
  t383 = zext<?>(v9261)
  t384 = zext<?>(v9264)
  t385 = concat(extract<63:8>(v9259), ((v7742 == 0) ? 0x1 : 0x0))
  t386 = concat(extract<63:8>(v9259), (((v7742 == 0) ? 0x1 : 0x0) | ((v7900 == 0) ? 0x1 : 0x0)))
  t387 = concat(extract<63:8>(v9259), ((((v7742 == 0) ? 0x1 : 0x0) | ((v7900 == 0) ? 0x1 : 0x0)) | ((v7816 == 0) ? 0x1 : 0x0)))
  t388 = zext<?>(v9288)
  t389 = concat(extract<63:8>(v9289), (((v8259 == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0)))
  t390 = zext<?>(v9299)
  t391 = zext<?>(v9304)
  t392 = concat(extract<63:8>(v9289), ((((v8259 == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0)) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0)))
  t393 = zext<?>(v9320)
  t394 = zext<?>(v9323)
  t395 = zext<?>(v9326)
  t396 = concat(extract<63:8>(v9321), 0x0)
  t397 = zext<?>(v9354)
  t398 = zext<?>(v9362)
  t399 = zext<?>(v9370)
  t400 = zext<?>(v9378)
  t401 = zext<?>(v9386)
  t402 = zext<?>(v9472)
  t403 = concat(extract<63:8>(v9473), (((v6953 == 1) ? 0x1 : 0x0) & ((v6761 == 1) ? 0x1 : 0x0)))
  t404 = zext<?>(v9486)
  t405 = concat(extract<63:8>(v9473), ((((v6953 == 1) ? 0x1 : 0x0) & ((v6761 == 1) ? 0x1 : 0x0)) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0)))
  t406 = zext<?>(v9502)
  t407 = zext<?>(v9507)
  t408 = zext<?>(v9515)
  t409 = (v9661 + v7355)
  t410 = (v9663 * v9155)
  t411 = (v9677 - v9673)
  t412 = (v9679 * v9687)
  t413 = (v9689 + v9673)
  t414 = (v9693 + v9701)
  t415 = (v9705 - v9703)
  t416 = (v9707 * v9715)
  t417 = (v9721 * v9671)
  t418 = (v9671 * v9727)
  t419 = (v9729 + v9733)
  t420 = (v9733 - v9693)
  t421 = (v9743 - v9717)
  t422 = (v9759 + v9751)
  t423 = (v9769 - v9693)
  t424 = (v9761 * v9779)
  t425 = (v9771 - v9717)
  t426 = (v9785 - v9781)
  t427 = (v9801 + v9793)
  t428 = (v9717 + v9703)
  t429 = (v9811 + v9781)
  t430 = (v9827 + v9819)
  t431 = (v9803 * v9837)
  t432 = (v9829 + v9839)
  t433 = (v9862 + v9701)
  t434 = (v9864 + v8415)
  t435 = (v9891 + v9723)
  t436 = (v9893 * v9687)
  t437 = (v9723 - v9901)
  t438 = (v9913 + v9905)
  t439 = (v9915 * v9715)
  t440 = (v9905 - v9923)
  t441 = (v9935 + v9927)
  t442 = (v9937 * v9779)
  t443 = (v9927 - v9945)
  t444 = (v9957 + v9949)
  t445 = (v9979 + v9971)
  t446 = (v9981 * v7026)
  t447 = (v9971 - v9989)
  t448 = (v9993 + v9727)
  t449 = (v10001 * v9837)
  t450 = (v9735 + v9901)
  t451 = (v10013 + v9923)
  t452 = (v10021 + v9945)
  t453 = (v10037 + v9989)
  t454 = (v10045 + v10009)
  t455 = (v10061 + v10053)
  t456 = (v10063 + v8819)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2048)
  t479 = extract<55:48>(v2048)
  t480 = extract<47:40>(v2048)
  t481 = extract<39:32>(v2048)
  t482 = extract<31:24>(v2048)
  t483 = extract<23:16>(v2048)
  t484 = extract<15:8>(v2048)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2054)
  t500 = extract<55:48>(v2054)
  t501 = extract<47:40>(v2054)
  t502 = extract<39:32>(v2054)
  t503 = extract<31:24>(v2054)
  t504 = extract<23:16>(v2054)
  t505 = extract<15:8>(v2054)
  t506 = extract<63:56>(v2051)
  t507 = extract<55:48>(v2051)
  t508 = extract<47:40>(v2051)
  t509 = extract<39:32>(v2051)
  t510 = extract<31:24>(v2051)
  t511 = extract<23:16>(v2051)
  t512 = extract<15:8>(v2051)
  t513 = extract<63:56>(v2247)
  t514 = extract<55:48>(v2247)
  t515 = extract<47:40>(v2247)
  t516 = extract<39:32>(v2247)
  t517 = extract<31:24>(v2247)
  t518 = extract<23:16>(v2247)
  t519 = extract<15:8>(v2247)
  t520 = extract<63:56>(v2058)
  t521 = extract<55:48>(v2058)
  t522 = extract<47:40>(v2058)
  t523 = extract<39:32>(v2058)
  t524 = extract<31:24>(v2058)
  t525 = extract<23:16>(v2058)
  t526 = extract<15:8>(v2058)
  t527 = extract<63:56>(v2053)
  t528 = extract<55:48>(v2053)
  t529 = extract<47:40>(v2053)
  t530 = extract<39:32>(v2053)
  t531 = extract<31:24>(v2053)
  t532 = extract<23:16>(v2053)
  t533 = extract<15:8>(v2053)
  t534 = extract<63:56>(v2057)
  t535 = extract<55:48>(v2057)
  t536 = extract<47:40>(v2057)
  t537 = extract<39:32>(v2057)
  t538 = extract<31:24>(v2057)
  t539 = extract<23:16>(v2057)
  t540 = extract<15:8>(v2057)
  t541 = (v3235 - v3242)
  t542 = (extract<31:0>(v3254) & extract<31:0>(v3182))
  t543 = extract<63:56>(v3264)
  t544 = extract<55:48>(v3264)
  t545 = extract<47:40>(v3264)
  t546 = extract<39:32>(v3264)
  t547 = extract<31:24>(v3264)
  t548 = extract<23:16>(v3264)
  t549 = extract<15:8>(v3264)
  t550 = extract<63:56>(v3281)
  t551 = extract<55:48>(v3281)
  t552 = extract<47:40>(v3281)
  t553 = extract<39:32>(v3281)
  t554 = extract<31:24>(v3281)
  t555 = extract<23:16>(v3281)
  t556 = extract<15:8>(v3281)
  t557 = extract<63:56>(v3672)
  t558 = extract<55:48>(v3672)
  t559 = extract<47:40>(v3672)
  t560 = extract<39:32>(v3672)
  t561 = extract<31:24>(v3672)
  t562 = extract<23:16>(v3672)
  t563 = extract<15:8>(v3672)
  t564 = (0x98becaf * extract<31:0>(v2247))
  t565 = extract<63:56>(v3766)
  t566 = extract<55:48>(v3766)
  t567 = extract<47:40>(v3766)
  t568 = extract<39:32>(v3766)
  t569 = extract<31:24>(v3765)
  t570 = extract<23:16>(v3765)
  t571 = extract<15:8>(v3765)
  t572 = extract<63:56>(v4062)
  t573 = extract<55:48>(v4062)
  t574 = extract<47:40>(v4062)
  t575 = extract<39:32>(v4062)
  t576 = extract<31:24>(v4062)
  t577 = extract<23:16>(v4062)
  t578 = extract<15:8>(v4062)
  t579 = extract<63:56>(v4271)
  t580 = extract<55:48>(v4271)
  t581 = extract<47:40>(v4271)
  t582 = extract<39:32>(v4271)
  t583 = extract<31:24>(v4271)
  t584 = extract<23:16>(v4271)
  t585 = extract<15:8>(v4271)
  t586 = extract<63:56>(v4693)
  t587 = extract<55:48>(v4693)
  t588 = extract<47:40>(v4693)
  t589 = extract<39:32>(v4693)
  t590 = extract<31:24>(v4693)
  t591 = extract<23:16>(v4693)
  t592 = extract<15:8>(v4693)
  t593 = extract<63:56>(v4706)
  t594 = extract<55:48>(v4706)
  t595 = extract<47:40>(v4706)
  t596 = extract<39:32>(v4706)
  t597 = extract<31:24>(v4706)
  t598 = extract<23:16>(v4706)
  t599 = extract<15:8>(v4706)
  t600 = extract<63:56>(v5135)
  t601 = extract<55:48>(v5135)
  t602 = extract<47:40>(v5135)
  t603 = extract<39:32>(v5135)
  t604 = extract<31:24>(v5135)
  t605 = extract<23:16>(v5135)
  t606 = extract<15:8>(v5135)
  t607 = extract<63:56>(v5278)
  t608 = extract<55:48>(v5278)
  t609 = extract<47:40>(v5278)
  t610 = extract<39:32>(v5278)
  t611 = extract<31:24>(v5278)
  t612 = extract<23:16>(v5278)
  t613 = extract<15:8>(v5278)
  t614 = extract<63:56>(v5347)
  t615 = extract<55:48>(v5347)
  t616 = extract<47:40>(v5347)
  t617 = extract<39:32>(v5347)
  t618 = extract<31:24>(v5347)
  t619 = extract<23:16>(v5347)
  t620 = extract<15:8>(v5347)
  t621 = extract<63:56>(v5465)
  t622 = extract<55:48>(v5465)
  t623 = extract<47:40>(v5465)
  t624 = extract<39:32>(v5465)
  t625 = extract<31:24>(v5465)
  t626 = extract<23:16>(v5465)
  t627 = extract<15:8>(v5465)
  t628 = extract<63:56>(v5615)
  t629 = extract<55:48>(v5615)
  t630 = extract<47:40>(v5615)
  t631 = extract<39:32>(v5615)
  t632 = extract<31:24>(v5615)
  t633 = extract<23:16>(v5615)
  t634 = extract<15:8>(v5615)
  t635 = extract<63:56>(v5845)
  t636 = extract<55:48>(v5845)
  t637 = extract<47:40>(v5845)
  t638 = extract<39:32>(v5845)
  t639 = extract<31:24>(v5845)
  t640 = extract<23:16>(v5845)
  t641 = extract<15:8>(v5845)
  t642 = extract<63:56>(v6056)
  t643 = extract<55:48>(v6056)
  t644 = extract<47:40>(v6056)
  t645 = extract<39:32>(v6056)
  t646 = extract<31:24>(v6056)
  t647 = extract<23:16>(v6056)
  t648 = extract<15:8>(v6056)
  t649 = (v6085 - v6096)
  t650 = (v6085 - v6162)
  t651 = extract<63:56>(v6181)
  t652 = extract<55:48>(v6181)
  t653 = extract<47:40>(v6181)
  t654 = extract<39:32>(v6181)
  t655 = extract<31:24>(v6181)
  t656 = extract<23:16>(v6181)
  t657 = extract<15:8>(v6181)
  t658 = extract<63:56>(v6240)
  t659 = extract<55:48>(v6240)
  t660 = extract<47:40>(v6240)
  t661 = extract<39:32>(v6240)
  t662 = extract<31:24>(v6240)
  t663 = extract<23:16>(v6240)
  t664 = extract<15:8>(v6240)
  t665 = (v6085 - v6259)
  t666 = (v6085 - v6273)
  t667 = extract<31:0>(v6290)
  t668 = extract<31:0>(v6085)
  t669 = (v6746 - v6753)
  t670 = ((v6761 == 1) ? 0x1 : 0x0)
  t671 = extract<63:56>(v6685)
  t672 = extract<55:48>(v6685)
  t673 = extract<47:40>(v6685)
  t674 = extract<39:32>(v6685)
  t675 = extract<31:24>(v6685)
  t676 = extract<23:16>(v6685)
  t677 = extract<15:8>(v6685)
  t678 = (v6820 - v6838)
  t679 = extract<31:0>(v6763)
  t680 = (v6938 - v6945)
  t681 = extract<63:56>(v6085)
  t682 = extract<55:48>(v6085)
  t683 = extract<47:40>(v6085)
  t684 = extract<39:32>(v6085)
  t685 = extract<31:24>(v6085)
  t686 = extract<23:16>(v6085)
  t687 = extract<15:8>(v6085)
  t688 = ((v6953 == 1) ? 0x1 : 0x0)
  t689 = extract<31:0>(v6973)
  t690 = ((((v6761 == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t691 = zext<?>(v6989)
  t692 = (v6990 & extract<31:0>(v6973))
  t693 = extract<63:56>(v6994)
  t694 = extract<55:48>(v6994)
  t695 = extract<47:40>(v6994)
  t696 = extract<39:32>(v6994)
  t697 = extract<31:24>(v6993)
  t698 = extract<23:16>(v6993)
  t699 = extract<15:8>(v6993)
  t700 = (~(extract<7:0>(v6085)) | ((v6263 == 1) ? 0x1 : 0x0))
  t701 = zext<?>(v7012)
  t702 = (v7013 & 0x1)
  t703 = (extract<7:0>(v6085) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t704 = zext<?>(v7024)
  t705 = extract<63:56>(v7026)
  t706 = extract<55:48>(v7026)
  t707 = extract<47:40>(v7026)
  t708 = extract<39:32>(v7026)
  t709 = extract<31:24>(v7025)
  t710 = extract<23:16>(v7025)
  t711 = extract<15:8>(v7025)
  t712 = extract<63:56>(v7039)
  t713 = extract<55:48>(v7039)
  t714 = extract<47:40>(v7039)
  t715 = extract<39:32>(v7039)
  t716 = extract<31:24>(v7039)
  t717 = extract<23:16>(v7039)
  t718 = extract<15:8>(v7039)
  t719 = extract<63:56>(v7057)
  t720 = extract<55:48>(v7057)
  t721 = extract<47:40>(v7057)
  t722 = extract<39:32>(v7057)
  t723 = extract<31:24>(v7016)
  t724 = extract<23:16>(v7016)
  t725 = extract<15:8>(v7016)
  t726 = extract<63:56>(v7268)
  t727 = extract<55:48>(v7268)
  t728 = extract<47:40>(v7268)
  t729 = extract<39:32>(v7268)
  t730 = extract<31:24>(v7268)
  t731 = extract<23:16>(v7268)
  t732 = extract<15:8>(v7268)
  t733 = extract<63:56>(v7285)
  t734 = extract<55:48>(v7285)
  t735 = extract<47:40>(v7285)
  t736 = extract<39:32>(v7285)
  t737 = extract<31:24>(v7285)
  t738 = extract<23:16>(v7285)
  t739 = extract<15:8>(v7285)
  t740 = extract<63:56>(v7315)
  t741 = extract<55:48>(v7315)
  t742 = extract<47:40>(v7315)
  t743 = extract<39:32>(v7315)
  t744 = extract<31:24>(v7315)
  t745 = extract<23:16>(v7315)
  t746 = extract<15:8>(v7315)
  t747 = extract<63:56>(v7334)
  t748 = extract<55:48>(v7334)
  t749 = extract<47:40>(v7334)
  t750 = extract<39:32>(v7334)
  t751 = extract<31:24>(v7334)
  t752 = extract<23:16>(v7334)
  t753 = extract<15:8>(v7334)
  t754 = extract<63:56>(v7355)
  t755 = extract<55:48>(v7355)
  t756 = extract<47:40>(v7355)
  t757 = extract<39:32>(v7355)
  t758 = extract<31:24>(v7355)
  t759 = extract<23:16>(v7355)
  t760 = extract<15:8>(v7355)
  t761 = (v7383 - v7390)
  t762 = extract<31:0>(v7407)
  t763 = extract<63:56>(v7117)
  t764 = extract<55:48>(v7117)
  t765 = extract<47:40>(v7117)
  t766 = extract<39:32>(v7117)
  t767 = extract<31:24>(v7117)
  t768 = extract<23:16>(v7117)
  t769 = extract<15:8>(v7117)
  t770 = (v7478 - v7485)
  t771 = ((v7493 == 1) ? 0x1 : 0x0)
  t772 = extract<31:0>(v7495)
  t773 = (v7552 - v7569)
  t774 = extract<31:0>(v7586)
  t775 = ((v7584 == 1) ? 0x1 : 0x0)
  t776 = (((v7493 == 1) ? 0x1 : 0x0) & ((v7405 == 1) ? 0x1 : 0x0))
  t777 = zext<?>(v7700)
  t778 = (v7701 & v7588)
  t779 = extract<63:56>(v7705)
  t780 = extract<55:48>(v7705)
  t781 = extract<47:40>(v7705)
  t782 = extract<39:32>(v7705)
  t783 = extract<31:24>(v7704)
  t784 = extract<23:16>(v7704)
  t785 = extract<15:8>(v7704)
  t786 = (v7727 - v7734)
  t787 = ((v7742 == 0) ? 0x1 : 0x0)
  t788 = (v7801 - v7808)
  t789 = ((v7816 == 0) ? 0x1 : 0x0)
  t790 = extract<31:0>(v7818)
  t791 = (v7875 - v7892)
  t792 = ((v7900 == 0) ? 0x1 : 0x0)
  t793 = extract<7:0>(v6579)
  t794 = zext<?>(v7908)
  t795 = ((((v7816 == 0) ? 0x1 : 0x0) | ((v7742 == 0) ? 0x1 : 0x0)) | ((v7900 == 0) ? 0x1 : 0x0))
  t796 = zext<?>(v8021)
  t797 = (v8022 & extract<31:0>(v8025))
  t798 = extract<63:56>(v8028)
  t799 = extract<55:48>(v8028)
  t800 = extract<47:40>(v8028)
  t801 = extract<39:32>(v8028)
  t802 = extract<31:24>(v8027)
  t803 = extract<23:16>(v8027)
  t804 = extract<15:8>(v8027)
  t805 = (v8060 - v8067)
  t806 = ((v8075 == 1) ? 0x1 : 0x0)
  t807 = (v8134 - v8141)
  t808 = extract<31:0>(v8158)
  t809 = extract<31:0>(v8077)
  t810 = (v8237 - v8244)
  t811 = extract<31:0>(v8261)
  t812 = ((v8259 == 1) ? 0x1 : 0x0)
  t813 = extract<63:56>(v8322)
  t814 = extract<55:48>(v8322)
  t815 = extract<47:40>(v8322)
  t816 = extract<39:32>(v8322)
  t817 = extract<31:24>(v8322)
  t818 = extract<23:16>(v8322)
  t819 = extract<15:8>(v8322)
  t820 = extract<63:56>(v8335)
  t821 = extract<55:48>(v8335)
  t822 = extract<47:40>(v8335)
  t823 = extract<39:32>(v8335)
  t824 = extract<31:24>(v8335)
  t825 = extract<23:16>(v8335)
  t826 = extract<15:8>(v8335)
  t827 = extract<63:56>(v8348)
  t828 = extract<55:48>(v8348)
  t829 = extract<47:40>(v8348)
  t830 = extract<39:32>(v8348)
  t831 = extract<31:24>(v8348)
  t832 = extract<23:16>(v8348)
  t833 = extract<15:8>(v8348)
  t834 = extract<63:56>(v8415)
  t835 = extract<55:48>(v8415)
  t836 = extract<47:40>(v8415)
  t837 = extract<39:32>(v8415)
  t838 = extract<31:24>(v8415)
  t839 = extract<23:16>(v8415)
  t840 = extract<15:8>(v8415)
  t841 = ((((v8075 == 1) ? 0x1 : 0x0) & ((v8156 == 1) ? 0x1 : 0x0)) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))
  t842 = zext<?>(v8461)
  t843 = (v8462 & v8263)
  t844 = extract<63:56>(v8466)
  t845 = extract<55:48>(v8466)
  t846 = extract<47:40>(v8466)
  t847 = extract<39:32>(v8466)
  t848 = extract<31:24>(v8465)
  t849 = extract<23:16>(v8465)
  t850 = extract<15:8>(v8465)
  t851 = (extract<31:0>(v8554) & extract<31:0>(v6290))
  t852 = extract<7:0>(v8556)
  t853 = zext<?>(v8564)
  t854 = extract<63:56>(v8566)
  t855 = extract<55:48>(v8566)
  t856 = extract<47:40>(v8566)
  t857 = extract<39:32>(v8566)
  t858 = extract<31:24>(v8565)
  t859 = extract<23:16>(v8565)
  t860 = extract<15:8>(v8565)
  t861 = extract<63:56>(v8707)
  t862 = extract<55:48>(v8707)
  t863 = extract<47:40>(v8707)
  t864 = extract<39:32>(v8707)
  t865 = extract<31:24>(v8707)
  t866 = extract<23:16>(v8707)
  t867 = extract<15:8>(v8707)
  t868 = extract<63:56>(v8819)
  t869 = extract<55:48>(v8819)
  t870 = extract<47:40>(v8819)
  t871 = extract<39:32>(v8819)
  t872 = extract<31:24>(v8819)
  t873 = extract<23:16>(v8819)
  t874 = extract<15:8>(v8819)
  t875 = extract<63:56>(v8851)
  t876 = extract<55:48>(v8851)
  t877 = extract<47:40>(v8851)
  t878 = extract<39:32>(v8851)
  t879 = extract<31:24>(v8851)
  t880 = extract<23:16>(v8851)
  t881 = extract<15:8>(v8851)
  t882 = extract<63:56>(v8908)
  t883 = extract<55:48>(v8908)
  t884 = extract<47:40>(v8908)
  t885 = extract<39:32>(v8908)
  t886 = extract<31:24>(v8908)
  t887 = extract<23:16>(v8908)
  t888 = extract<15:8>(v8908)
  t889 = extract<63:56>(v9016)
  t890 = extract<55:48>(v9016)
  t891 = extract<47:40>(v9016)
  t892 = extract<39:32>(v9016)
  t893 = extract<31:24>(v9016)
  t894 = extract<23:16>(v9016)
  t895 = extract<15:8>(v9016)
  t896 = extract<63:56>(v9129)
  t897 = extract<55:48>(v9129)
  t898 = extract<47:40>(v9129)
  t899 = extract<39:32>(v9129)
  t900 = extract<31:24>(v9129)
  t901 = extract<23:16>(v9129)
  t902 = extract<15:8>(v9129)
  t903 = extract<63:56>(v9185)
  t904 = extract<55:48>(v9185)
  t905 = extract<47:40>(v9185)
  t906 = extract<39:32>(v9185)
  t907 = extract<31:24>(v9185)
  t908 = extract<23:16>(v9185)
  t909 = extract<15:8>(v9185)
  t910 = (((v7584 == 1) ? 0x1 : 0x0) & ((v7493 == 1) ? 0x1 : 0x0))
  t911 = zext<?>(v9257)
  t912 = (v9261 & v9258)
  t913 = ((((v7742 == 0) ? 0x1 : 0x0) | ((v7900 == 0) ? 0x1 : 0x0)) | ((v7816 == 0) ? 0x1 : 0x0))
  t914 = zext<?>(v9298)
  t915 = (v9299 & extract<31:0>(v9302))
  t916 = ((((v8259 == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0)) & (((~(v6107) & ~(v6111)) == 1) ? 0x1 : 0x0))
  t917 = zext<?>(v9319)
  t918 = (v9323 & v9320)
  t919 = extract<31:0>(v9352)
  t920 = (v9354 & extract<31:0>(v6290))
  t921 = (v9362 | v9304)
  t922 = (v9370 | v9264)
  t923 = (v9378 | v9326)
  t924 = (extract<31:0>(v9484) & extract<31:0>(v9482))
  t925 = ((((v6953 == 1) ? 0x1 : 0x0) & ((v6761 == 1) ? 0x1 : 0x0)) & (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t926 = zext<?>(v9501)
  t927 = (extract<31:0>(v9505) & v9502)
  t928 = (v9507 | v9486)
  t929 = extract<63:56>(v9843)
  t930 = extract<55:48>(v9843)
  t931 = extract<47:40>(v9843)
  t932 = extract<39:32>(v9843)
  t933 = extract<31:24>(v9843)
  t934 = extract<23:16>(v9843)
  t935 = extract<15:8>(v9843)
  t936 = extract<63:56>(v9872)
  t937 = extract<55:48>(v9872)
  t938 = extract<47:40>(v9872)
  t939 = extract<39:32>(v9872)
  t940 = extract<31:24>(v9872)
  t941 = extract<23:16>(v9872)
  t942 = extract<15:8>(v9872)
  t943 = extract<7:0>(v10159)
  t944 = (0x2 * extract<7:0>(v10159))
  t945 = (0x3 * extract<7:0>(v10159))
  t946 = (0x4 * extract<7:0>(v10159))
  t947 = (0x5 * extract<7:0>(v10159))
  t948 = (0x6 * extract<7:0>(v10159))
  t949 = (0x7 * extract<7:0>(v10159))
  t950 = (0x8 * extract<7:0>(v10159))
  t951 = (0x9 * extract<7:0>(v10159))
  t952 = (0xa * extract<7:0>(v10159))
  t953 = (0xb * extract<7:0>(v10159))
  t954 = (0xc * extract<7:0>(v10159))
  t955 = (0xd * extract<7:0>(v10159))
  t956 = (0xe * extract<7:0>(v10159))
  t957 = (0xf * extract<7:0>(v10159))
  t958 = (0x10 * extract<7:0>(v10159))
  t959 = (0x11 * extract<7:0>(v10159))
  t960 = (0x12 * extract<7:0>(v10159))
  t961 = (0x13 * extract<7:0>(v10159))
  t962 = (0x14 * extract<7:0>(v10159))
  t963 = (0x15 * extract<7:0>(v10159))
  t964 = (0x16 * extract<7:0>(v10159))
  t965 = (0x17 * extract<7:0>(v10159))
  t966 = (0x18 * extract<7:0>(v10159))
  t967 = (0x19 * extract<7:0>(v10159))
  t968 = (0x1a * extract<7:0>(v10159))
  t969 = (0x1b * extract<7:0>(v10159))
  t970 = (0x1c * extract<7:0>(v10159))
  t971 = (0x1d * extract<7:0>(v10159))
  t972 = (0x1e * extract<7:0>(v10159))
  t973 = (0x1f * extract<7:0>(v10159))
  t974 = (0x20 * extract<7:0>(v10159))
  t975 = (0x21 * extract<7:0>(v10159))
  t976 = (0x22 * extract<7:0>(v10159))
  t977 = (0x23 * extract<7:0>(v10159))
  t978 = (0x24 * extract<7:0>(v10159))
  t979 = (0x25 * extract<7:0>(v10159))
  t980 = (0x26 * extract<7:0>(v10159))
  t981 = (0x27 * extract<7:0>(v10159))
  t982 = (0x28 * extract<7:0>(v10159))
  t983 = (0x29 * extract<7:0>(v10159))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d4871b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b01b86: mov rbp, rsp
    rbp = v2770;

    // 0x180b01b90: mov r15, r12
    r15 = v2673;

    // 0x180b01b93: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b01b9b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b01bf3: imul rdi, r12
    rdi = v2860;

    // 0x180b01c1a: mov r8, rax
    r8 = v2794;

    // 0x180b01c1d: xor r8, rdi
    r8 = t1;

    // 0x180b01c20: imul r8, rdi
    r8 = t2;

    // 0x180b01c24: mov rcx, r8
    rcx = v2926;

    // 0x180b01c27: shr rcx, 0x3c
    rcx = t3;

    // 0x180b01c2b: mov rdx, r8
    rdx = v2926;

    // 0x180b01c2e: shr rdx, 0x20
    rdx = t4;

    // 0x180b01c32: shr rdx, cl
    rdx = t5;

    // 0x180b01c35: xor rdx, r8
    rdx = t6;

    // 0x180b01c42: mov r10, rax
    r10 = v2794;

    // 0x180b01c45: xor r10, r9
    r10 = t7;

    // 0x180b01c48: imul r10, r9
    r10 = t8;

    // 0x180b01c4c: mov rcx, r10
    rcx = v2973;

    // 0x180b01c4f: shr rcx, 0x3c
    rcx = t9;

    // 0x180b01c53: mov r8, r10
    r8 = v2973;

    // 0x180b01c56: shr r8, 0x20
    r8 = t10;

    // 0x180b01c5a: shr r8, cl
    r8 = t11;

    // 0x180b01c5d: imul rdx, rdi
    rdx = t12;

    // 0x180b01c61: xor r8, r10
    r8 = t13;

    // 0x180b01c64: imul r8, r9
    r8 = t14;

    // 0x180b01c68: xor r8, rdx
    r8 = t15;

    // 0x180b01c75: mov r10, rax
    r10 = v2794;

    // 0x180b01c78: xor r10, r9
    r10 = t16;

    // 0x180b01c7b: imul r10, r9
    r10 = t17;

    // 0x180b01c7f: mov rcx, r10
    rcx = v3035;

    // 0x180b01c82: shr rcx, 0x3c
    rcx = t18;

    // 0x180b01c86: mov r11, r10
    r11 = v3035;

    // 0x180b01c89: shr r11, 0x20
    r11 = t19;

    // 0x180b01c8d: shr r11, cl
    r11 = t20;

    // 0x180b01c9a: add rdi, r8
    rdi = t21;

    // 0x180b01c9d: xor r11, r10
    r11 = t22;

    // 0x180b01ca0: imul r11, r9
    r11 = t23;

    // 0x180b01ca4: xor r11, rdx
    r11 = t24;

    // 0x180b01cb1: xor r8, r11
    r8 = t25;

    // 0x180b01cbe: mov r10, rax
    r10 = v2794;

    // 0x180b01cc1: xor r10, r9
    r10 = t26;

    // 0x180b01cc4: imul r10, r9
    r10 = t27;

    // 0x180b01cc8: mov rcx, r10
    rcx = v3112;

    // 0x180b01ccb: shr rcx, 0x3c
    rcx = t28;

    // 0x180b01ccf: mov r11, r10
    r11 = v3112;

    // 0x180b01cd2: shr r11, 0x20
    r11 = t29;

    // 0x180b01cd6: shr r11, cl
    r11 = t30;

    // 0x180b01cd9: xor r11, r10
    r11 = t31;

    // 0x180b01cdc: imul r11, r9
    r11 = t32;

    // 0x180b01ce0: xor r11, rdx
    r11 = t33;

    // 0x180b01ced: xor rcx, r11
    rcx = t34;

    // 0x180b01cf2: or rcx, r8
    rcx = t35;

    // 0x180b01cf5: sete bl
    rbx = t36;

    // 0x180b01d02: xor rax, r8
    rax = t37;

    // 0x180b01d05: imul rax, r8
    rax = t38;

    // 0x180b01d09: mov rcx, rax
    rcx = v3193;

    // 0x180b01d0c: shr rcx, 0x3c
    rcx = t39;

    // 0x180b01d10: mov r9, rax
    r9 = v3193;

    // 0x180b01d13: shr r9, 0x20
    r9 = t40;

    // 0x180b01d17: mov r13, qword ptr [r15 + 0x170]
    r13 = v2411;

    // 0x180b01d1e: shr r9, cl
    r9 = t41;

    // 0x180b01d21: xor r9, rax
    r9 = t42;

    // 0x180b01d24: imul r9, r8
    r9 = t43;

    // 0x180b01d28: xor r9, rdx
    r9 = t44;

    // 0x180b01d3d: sete cl
    rcx = t45;

    // 0x180b01d40: and ecx, ebx
    rcx = t46;

    // 0x180b01d42: imul rcx, rdi
    rcx = t47;

    // 0x180b01d4a: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x180b01d4d: add rax, rcx
    rax = t48;

    // 0x180b01d6c: seta r11b
    r11 = t49;

    // 0x180b01d8e: mov rdi, r13
    rdi = v3215;

    // 0x180b01d91: xor rdi, rdx
    rdi = v3341;

    // 0x180b01d98: mov rcx, rdi
    rcx = v3352;

    // 0x180b01d9f: mov r8, rdi
    r8 = v3352;

    // 0x180b01dac: mov r10, r8
    r10 = v3381;

    // 0x180b01db9: mov r8, r13
    r8 = v3215;

    // 0x180b01dbc: xor r8, rdi
    r8 = v3390;

    // 0x180b01dc3: mov rcx, r8
    rcx = v3401;

    // 0x180b01dca: mov r9, r8
    r9 = v3401;

    // 0x180b01e04: mov rdi, r13
    rdi = v3215;

    // 0x180b01e07: xor rdi, rdx
    rdi = v3480;

    // 0x180b01e0e: mov rcx, rdi
    rcx = v3491;

    // 0x180b01e15: mov r8, rdi
    r8 = v3491;

    // 0x180b01e4d: mov rdi, r13
    rdi = v3215;

    // 0x180b01e50: xor rdi, rdx
    rdi = v3565;

    // 0x180b01e57: mov rcx, rdi
    rcx = v3576;

    // 0x180b01e5e: mov r8, rdi
    r8 = v3576;

    // 0x180b01ea5: xor rdi, qword ptr [r15 + 0x178]
    rdi = t50;

    // 0x180b01ec7: or rcx, rax
    rcx = v3699;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    rcx = t51;

    // 0x180b01f12: add rcx, rdx
    rcx = v3792;

    // 0x180b01f15: mov r10, rcx
    r10 = v3794;

    // 0x180b01f29: adc rcx, rax
    rcx = v3815;

    // 0x180b01f3d: mov rdi, r13
    rdi = v3215;

    // 0x180b01f40: xor rdi, rdx
    rdi = v3836;

    // 0x180b01f47: mov rcx, rdi
    rcx = v3847;

    // 0x180b01f4e: mov rax, rdi
    rax = v3847;

    // 0x180b01f65: mov r9, r13
    r9 = v3215;

    // 0x180b01f68: xor r9, r8
    r9 = v3883;

    // 0x180b01f6f: mov rcx, r9
    rcx = v3894;

    // 0x180b01f76: mov rdi, r9
    rdi = v3894;

    // 0x180b01f98: mov r8, r13
    r8 = v3215;

    // 0x180b01f9b: xor r8, rdx
    r8 = v3945;

    // 0x180b01fa2: mov rcx, r8
    rcx = v3956;

    // 0x180b01fa9: mov r9, r8
    r9 = v3956;

    // 0x180b01ff6: mov r15, qword ptr [rbp - 0x10]
    r15 = v3264;

    // 0x180b01ffa: mov rsi, r15
    rsi = v4058;

    // 0x180b01ffd: neg rsi
    rsi = t52;

    // 0x180b0200e: sub rdi, r15
    rdi = t53;

    // 0x180b02011: add rdi, 0x424a1
    rdi = t54;

    // 0x180b02018: imul rdi, r8
    rdi = v4091;

    // 0x180b0202c: mov r9, r13
    r9 = v3215;

    // 0x180b0202f: xor r9, r8
    r9 = v4112;

    // 0x180b02036: mov rcx, r9
    rcx = v4123;

    // 0x180b0203d: mov r10, r9
    r10 = v4123;

    // 0x180b02044: shr r10, cl
    r10 = v4138;

    // 0x180b0206f: mov r9, rdx
    r9 = v4193;

    // 0x180b02080: mov rsi, r13
    rsi = v3215;

    // 0x180b02083: xor rsi, rdx
    rsi = v4213;

    // 0x180b0208a: mov rcx, rsi
    rcx = v4224;

    // 0x180b02091: mov r8, rsi
    r8 = v4224;

    // 0x180b020a5: sub r8, r15
    r8 = t55;

    // 0x180b020af: mov rax, r8
    rax = v4271;

    // 0x180b020b2: sub rax, rdi
    rax = t56;

    // 0x180b020bf: add r8, rax
    r8 = t57;

    // 0x180b020d0: mov r11, r14
    r11 = v2796;

    // 0x180b020f8: mov r9, r13
    r9 = v3215;

    // 0x180b020fb: xor r9, rsi
    r9 = v4353;

    // 0x180b02102: mov rcx, r9
    rcx = v4364;

    // 0x180b02109: mov rax, r9
    rax = v4364;

    // 0x180b02113: add r8, rdi
    r8 = v4099;

    // 0x180b02127: mov rdi, r13
    rdi = v3215;

    // 0x180b0212a: xor rdi, rsi
    rdi = v4412;

    // 0x180b02131: mov rcx, rdi
    rcx = v4423;

    // 0x180b02138: mov r9, rdi
    r9 = v4423;

    // 0x180b02159: mov rdx, rcx
    rdx = v4472;

    // 0x180b0216d: mov rdi, r13
    rdi = v3215;

    // 0x180b02174: xor rdi, rsi
    rdi = v4492;

    // 0x180b0217b: mov rcx, rdi
    rcx = v4514;

    // 0x180b02182: mov r9, rdi
    r9 = v4514;

    // 0x180b021ac: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b021b0: sub rsi, r8
    rsi = t58;

    // 0x180b021bd: add rdi, rsi
    rdi = t59;

    // 0x180b021c7: imul rdi, rcx
    rdi = v4602;

    // 0x180b021cb: mov rcx, rdx
    rcx = v4479;

    // 0x180b021df: xor r13, rdx
    r13 = v4638;

    // 0x180b021e6: mov rcx, r13
    rcx = v4647;

    // 0x180b021ed: mov r12, r13
    r12 = v4647;

    // 0x180b021f7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b021fb: mov r10, qword ptr [r9 + 0x38]
    r10 = v2050;

    // 0x180b021ff: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b02207: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180b0220f: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180b02240: mov r15, qword ptr [rbp - 0x20]
    r15 = v2872;

    // 0x180b02278: mov r14, rdx
    r14 = v4809;

    // 0x180b02285: mov r12, qword ptr [rbp - 0x30]
    r12 = v3215;

    // 0x180b02289: mov r11, r12
    r11 = v4820;

    // 0x180b0228c: xor r11, rdx
    r11 = v4818;

    // 0x180b02293: mov rcx, r11
    rcx = v4831;

    // 0x180b0229a: mov r15, r11
    r15 = v4831;

    // 0x180b022ae: add r15, rsi
    r15 = t60;

    // 0x180b022b1: sub r15, rdi
    r15 = t61;

    // 0x180b022be: add rax, r15
    rax = t62;

    // 0x180b022c5: mov rbx, r14
    rbx = v4816;

    // 0x180b022c8: lea r11, [rdi + rax]
    r11 = v4623;

    // 0x180b022cc: sub rsi, r11
    rsi = t63;

    // 0x180b022d9: add rdx, rsi
    rdx = t64;

    // 0x180b022ec: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3640;

    // 0x180b02300: xor r12, rsi
    r12 = v4959;

    // 0x180b02307: mov rcx, r12
    rcx = v4968;

    // 0x180b0230e: mov r15, r12
    r15 = v4968;

    // 0x180b02326: sub r15, qword ptr [rbp - 0x10]
    r15 = t65;

    // 0x180b0232a: mov rcx, r15
    rcx = v5015;

    // 0x180b0232d: sub rcx, r8
    rcx = t66;

    // 0x180b02330: sub rcx, rdi
    rcx = t67;

    // 0x180b02333: sub rcx, rax
    rcx = v5033;

    // 0x180b02336: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2796;

    // 0x180b02342: imul rdx, rax
    rdx = v4922;

    // 0x180b02346: mov r9, rax
    r9 = v5060;

    // 0x180b0234d: sub rcx, rdx
    rcx = t68;

    // 0x180b0235a: add rax, rcx
    rax = t69;

    // 0x180b0235d: add r8, qword ptr [rbp - 0x60]
    r8 = t70;

    // 0x180b02361: add r8, r11
    r8 = t71;

    // 0x180b02364: add r8, rdx
    r8 = t72;

    // 0x180b02371: add r12, r8
    r12 = t73;

    // 0x180b02378: add r12, rax
    r12 = v5123;

    // 0x180b02388: mov r14, rdi
    r14 = v5049;

    // 0x180b0238b: mov r11, qword ptr [rbp - 0x40]
    r11 = v4680;

    // 0x180b0238f: sub r10, r11
    r10 = t74;

    // 0x180b02392: sub r10, rsi
    r10 = t75;

    // 0x180b0239f: add r8, r10
    r8 = t76;

    // 0x180b023ae: mov rax, rdx
    rax = v5193;

    // 0x180b023b1: or rax, r9
    rax = v5066;

    // 0x180b023b4: mov r9, qword ptr [rbp - 0x38]
    r9 = v4610;

    // 0x180b023bb: or rax, r13
    rax = v5211;

    // 0x180b023be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4193;

    // 0x180b023c2: mov r10, rcx
    r10 = v5225;

    // 0x180b023c5: mov rdi, rbx
    rdi = v4908;

    // 0x180b023cc: or r10, rbx
    r10 = v4908;

    // 0x180b023cf: or r10, rax
    r10 = v5218;

    // 0x180b023e2: imul r8, r10
    r8 = v5174;

    // 0x180b023e6: add rbx, r8
    rbx = t77;

    // 0x180b023f6: mov rsi, r11
    rsi = v5154;

    // 0x180b023f9: mov rax, qword ptr [rbp - 0x70]
    rax = v4693;

    // 0x180b023fd: sub rax, r11
    rax = t78;

    // 0x180b02400: sub rax, r8
    rax = t79;

    // 0x180b0240d: add r11, rax
    r11 = t80;

    // 0x180b02410: imul r11, r10
    r11 = v5317;

    // 0x180b02424: add rsi, r11
    rsi = t81;

    // 0x180b02427: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3672;

    // 0x180b0242e: mov rax, qword ptr [rbp - 0x78]
    rax = v4706;

    // 0x180b02432: sub rax, r11
    rax = t82;

    // 0x180b02435: or rdx, rcx
    rdx = v5225;

    // 0x180b02449: sub r8, r11
    r8 = t83;

    // 0x180b0244c: sub r8, rdx
    r8 = v5387;

    // 0x180b02459: add r10, r8
    r10 = t84;

    // 0x180b0245c: or rdi, r9
    rdi = v5209;

    // 0x180b0245f: imul r10, rdi
    r10 = v5405;

    // 0x180b02463: lea r8, [rdx + r11]
    r8 = v5355;

    // 0x180b02467: sub rax, rdx
    rax = v5359;

    // 0x180b0246a: add r8, r10
    r8 = t85;

    // 0x180b0246d: sub rax, r10
    rax = t86;

    // 0x180b02470: mov rdx, r13
    rdx = v4952;

    // 0x180b02473: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5060;

    // 0x180b02477: or rdx, rcx
    rdx = v5452;

    // 0x180b0247a: imul rax, rdx
    rax = v5442;

    // 0x180b0247e: add rax, r8
    rax = t87;

    // 0x180b0249b: xor r8, qword ptr [rbp - 0xd8]
    r8 = t88;

    // 0x180b024a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v4785;

    // 0x180b024aa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3215;

    // 0x180b024ae: sub r11, r8
    r11 = t89;

    // 0x180b024c3: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b024d9: mov rbx, r9
    rbx = v5536;

    // 0x180b024dc: setne al
    rax = t90;

    // 0x180b024df: or al, dil
    rax = t90;

    // 0x180b024e2: and al, r10b
    rax = t91;

    // 0x180b024e8: or rsi, rdx
    rsi = v5454;

    // 0x180b024eb: mov rax, r11
    rax = v5510;

    // 0x180b024ee: imul rax, rsi
    rax = v5609;

    // 0x180b024f2: add rax, r8
    rax = t92;

    // 0x180b024fc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3817;

    // 0x180b02503: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4719;

    // 0x180b0250e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3794;

    // 0x180b02518: add rdx, r8
    rdx = v5638;

    // 0x180b0251b: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4023;

    // 0x180b0253d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4732;

    // 0x180b02554: imul rdx, rsi
    rdx = v5708;

    // 0x180b02579: add rax, qword ptr [rbp - 0xa8]
    rax = t93;

    // 0x180b02580: mov r8, qword ptr [rbp - 0x50]
    r8 = v4193;

    // 0x180b02588: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b0258c: sub rsi, rax
    rsi = v5765;

    // 0x180b02599: add rdx, rsi
    rdx = t94;

    // 0x180b0259c: imul rdx, rcx
    rdx = v5777;

    // 0x180b025a0: sub r15, rax
    r15 = v5015;

    // 0x180b025a3: sub r15, rdx
    r15 = t95;

    // 0x180b025b0: add rsi, r15
    rsi = t96;

    // 0x180b025b3: add rax, qword ptr [rbp - 0x60]
    rax = v3281;

    // 0x180b025b7: add rax, rdx
    rax = t97;

    // 0x180b025c4: add rdx, rax
    rdx = t98;

    // 0x180b025cb: add rdx, rsi
    rdx = v5833;

    // 0x180b025df: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4040;

    // 0x180b025e6: imul rax, r10
    rax = v5864;

    // 0x180b025f4: imul r10, rdx
    r10 = v5872;

    // 0x180b02609: sub r10, rdx
    r10 = v5874;

    // 0x180b02619: imul rsi, qword ptr [rbp - 0x38]
    rsi = v5902;

    // 0x180b02633: sub r10, r8
    r10 = v5914;

    // 0x180b02643: imul r9, rcx
    r9 = v5946;

    // 0x180b0265f: add rax, rdx
    rax = v5980;

    // 0x180b02665: add rax, r8
    rax = v5996;

    // 0x180b0266b: add rax, rdi
    rax = v6012;

    // 0x180b0267b: add rdx, r12
    rdx = t99;

    // 0x180b0267e: mov r12, rbx
    r12 = v5582;

    // 0x180b02688: pop rbp
    rbp = v2057;

    // 0x18058744e: mov rbp, rsp
    rbp = v6061;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v5845;

    // 0x18058746f: xor r10, r15
    r10 = t100;

    // 0x180587481: seta cl
    rcx = t101;

    // 0x180587484: mov rsi, rcx
    rsi = v6113;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805874aa: sub rdx, r10
    rdx = t102;

    // 0x1805874ad: imul rdx, rsi
    rdx = t103;

    // 0x1805874c1: seta r8b
    r8 = t104;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1805874d4: add rcx, rsi
    rcx = t105;

    // 0x1805874d7: sub rcx, r10
    rcx = t106;

    // 0x1805874da: sub rcx, rdx
    rcx = t107;

    // 0x1805874dd: imul rcx, r8
    rcx = t108;

    // 0x1805874e1: mov r14, r8
    r14 = v6179;

    // 0x1805874e4: add r10, rax
    r10 = t109;

    // 0x1805874e7: add r10, rdx
    r10 = t110;

    // 0x1805874ea: add r10, rcx
    r10 = t111;

    // 0x180587511: seta al
    rax = t112;

    // 0x180587521: mov rdi, r9
    rdi = v6083;

    // 0x18058752b: mov rcx, rdi
    rcx = v6310;

    // 0x180587532: mov rdx, rdi
    rdx = v6310;

    // 0x180587546: mov r10, r9
    r10 = v6083;

    // 0x180587549: mov r11, r9
    r11 = v6083;

    // 0x180587553: mov rcx, r10
    rcx = v6352;

    // 0x18058755a: mov r13, r10
    r13 = v6352;

    // 0x180587598: mov rsi, r9
    rsi = v6083;

    // 0x1805875a2: mov rcx, rsi
    rcx = v6448;

    // 0x1805875a9: mov rdi, rsi
    rdi = v6448;

    // 0x1805875dc: mov rsi, r11
    rsi = v6343;

    // 0x1805875e6: mov rcx, rsi
    rcx = v6522;

    // 0x1805875ed: mov rdi, rsi
    rdi = v6522;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v5615;

    // 0x180587628: mov rdi, rbx
    rdi = v6579;

    // 0x18058762b: xor rdi, rdx
    rdi = t113;

    // 0x18058762e: imul rdi, rdx
    rdi = t114;

    // 0x180587632: mov rcx, rdi
    rcx = v6598;

    // 0x180587635: shr rcx, 0x3c
    rcx = t115;

    // 0x180587639: mov rsi, rdi
    rsi = v6598;

    // 0x18058763c: shr rsi, 0x20
    rsi = t116;

    // 0x180587640: shr rsi, cl
    rsi = t117;

    // 0x180587643: xor rsi, rdi
    rsi = t118;

    // 0x180587646: imul rsi, rdx
    rsi = t119;

    // 0x180587654: mov rdi, rbx
    rdi = v6579;

    // 0x180587657: xor rdi, rdx
    rdi = t120;

    // 0x18058765a: imul rdi, rdx
    rdi = t121;

    // 0x18058765e: mov rcx, rdi
    rcx = v6649;

    // 0x180587661: shr rcx, 0x3c
    rcx = t122;

    // 0x180587665: mov r11, rdi
    r11 = v6649;

    // 0x180587668: shr r11, 0x20
    r11 = t123;

    // 0x18058766c: shr r11, cl
    r11 = t124;

    // 0x18058766f: xor r11, rdi
    r11 = t125;

    // 0x180587672: imul r11, rdx
    r11 = t126;

    // 0x18058768a: mov edx, r15d
    rdx = t127;

    // 0x180587694: and dl, r14b
    rdx = t128;

    // 0x180587697: xor rsi, r11
    rsi = t129;

    // 0x1805876a7: sete al
    rax = t130;

    // 0x1805876b7: mov rdi, rbx
    rdi = v6579;

    // 0x1805876ba: xor rdi, rsi
    rdi = t131;

    // 0x1805876bd: imul rdi, rsi
    rdi = t132;

    // 0x1805876c1: mov rcx, rdi
    rcx = v6780;

    // 0x1805876c4: shr rcx, 0x3c
    rcx = t133;

    // 0x1805876c8: mov r8, rdi
    r8 = v6780;

    // 0x1805876cb: shr r8, 0x20
    r8 = t134;

    // 0x1805876cf: shr r8, cl
    r8 = t135;

    // 0x1805876d2: xor r8, rdi
    r8 = t136;

    // 0x1805876d5: imul r8, rsi
    r8 = t137;

    // 0x1805876d9: xor r8, r11
    r8 = t138;

    // 0x1805876ef: sete sil
    rsi = t139;

    // 0x1805876f3: mov r9, rsi
    r9 = v6855;

    // 0x180587707: mov rdi, rbx
    rdi = v6579;

    // 0x18058770a: xor rdi, rsi
    rdi = t140;

    // 0x18058770d: imul rdi, rsi
    rdi = t141;

    // 0x180587711: mov rcx, rdi
    rcx = v6881;

    // 0x180587714: shr rcx, 0x3c
    rcx = t142;

    // 0x180587718: mov r8, rdi
    r8 = v6881;

    // 0x18058771b: shr r8, 0x20
    r8 = t143;

    // 0x18058771f: shr r8, cl
    r8 = t144;

    // 0x180587722: xor r8, rdi
    r8 = t145;

    // 0x180587725: imul r8, rsi
    r8 = t146;

    // 0x180587729: mov ecx, eax
    rcx = t147;

    // 0x18058772b: and cl, r9b
    rcx = t148;

    // 0x18058772e: and cl, r14b
    rcx = t149;

    // 0x180587731: xor r8, r11
    r8 = t150;

    // 0x180587741: mov esi, r15d
    rsi = t151;

    // 0x180587748: not sil
    rsi = t152;

    // 0x180587750: sete dil
    rdi = t153;

    // 0x180587757: or sil, byte ptr [rbp - 0x20]
    rsi = t154;

    // 0x18058775b: movzx eax, cl
    rax = t155;

    // 0x18058775e: and eax, edi
    rax = t156;

    // 0x180587764: movzx esi, sil
    rsi = t157;

    // 0x180587768: and esi, 1
    rsi = t158;

    // 0x18058776b: movzx ecx, dl
    rcx = t159;

    // 0x180587772: or rax, rcx
    rax = t160;

    // 0x18058777c: or rsi, r10
    rsi = v7017;

    // 0x180587786: or rax, rsi
    rax = t161;

    // 0x180587793: imul rcx, rax
    rcx = t162;

    // 0x1805877a1: add rax, rcx
    rax = t163;

    // 0x1805877a4: mov r11, rax
    r11 = v7090;

    // 0x1805877b4: imul rax, rbx
    rax = t164;

    // 0x1805877c2: mov rsi, rax
    rsi = v7109;

    // 0x1805877c5: mov r10, rax
    r10 = v7109;

    // 0x1805877c8: xor rsi, rdx
    rsi = t165;

    // 0x1805877cb: imul rsi, rdx
    rsi = t166;

    // 0x1805877cf: mov rcx, rsi
    rcx = v7126;

    // 0x1805877d2: shr rcx, 0x3c
    rcx = t167;

    // 0x1805877d6: mov rax, rsi
    rax = v7126;

    // 0x1805877d9: shr rax, 0x20
    rax = t168;

    // 0x1805877dd: shr rax, cl
    rax = t169;

    // 0x1805877ea: mov r8, r10
    r8 = v7117;

    // 0x1805877ed: xor r8, rdi
    r8 = t170;

    // 0x1805877f0: imul r8, rdi
    r8 = t171;

    // 0x1805877f4: mov rcx, r8
    rcx = v7166;

    // 0x1805877f7: shr rcx, 0x3c
    rcx = t172;

    // 0x1805877fb: mov r9, r8
    r9 = v7166;

    // 0x1805877fe: shr r9, 0x20
    r9 = t173;

    // 0x180587802: shr r9, cl
    r9 = t174;

    // 0x180587805: xor rax, rsi
    rax = t175;

    // 0x180587808: imul rax, rdx
    rax = t176;

    // 0x18058780c: xor r9, r8
    r9 = t177;

    // 0x18058780f: imul r9, rdi
    r9 = t178;

    // 0x18058781d: mov rsi, r10
    rsi = v7117;

    // 0x180587820: xor rsi, rdx
    rsi = t179;

    // 0x180587823: imul rsi, rdx
    rsi = t180;

    // 0x180587827: mov rcx, rsi
    rcx = v7228;

    // 0x18058782a: shr rcx, 0x3c
    rcx = t181;

    // 0x18058782e: mov rdi, rsi
    rdi = v7228;

    // 0x180587831: shr rdi, 0x20
    rdi = t182;

    // 0x180587835: shr rdi, cl
    rdi = t183;

    // 0x180587838: xor rdi, rsi
    rdi = t184;

    // 0x18058783b: imul rdi, rdx
    rdi = t185;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = t186;

    // 0x180587856: xor rdx, r15
    rdx = t187;

    // 0x18058786a: sub rcx, rdx
    rcx = t188;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5347;

    // 0x180587872: add rdx, rcx
    rdx = t189;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t190;

    // 0x18058788b: mov rcx, r9
    rcx = v7213;

    // 0x18058788e: xor rcx, rax
    rcx = t191;

    // 0x1805878a2: add r9, rcx
    r9 = t192;

    // 0x1805878a5: xor rdi, rax
    rdi = t193;

    // 0x1805878b7: sete dl
    rdx = t194;

    // 0x1805878ce: mov rdi, r10
    rdi = v7117;

    // 0x1805878d1: xor rdi, rsi
    rdi = t195;

    // 0x1805878d4: imul rdi, rsi
    rdi = t196;

    // 0x1805878d8: mov rcx, rdi
    rcx = v7438;

    // 0x1805878db: shr rcx, 0x3c
    rcx = t197;

    // 0x1805878df: mov r8, rdi
    r8 = v7438;

    // 0x1805878e2: shr r8, 0x20
    r8 = t198;

    // 0x1805878e6: shr r8, cl
    r8 = t199;

    // 0x1805878e9: xor r8, rdi
    r8 = t200;

    // 0x1805878ec: imul r8, rsi
    r8 = t201;

    // 0x1805878f0: xor r8, rax
    r8 = t202;

    // 0x180587900: sete r11b
    r11 = t203;

    // 0x180587912: mov rdi, r10
    rdi = v7117;

    // 0x180587915: xor rdi, rsi
    rdi = t204;

    // 0x180587918: imul rdi, rsi
    rdi = t205;

    // 0x18058791c: mov rcx, rdi
    rcx = v7512;

    // 0x18058791f: shr rcx, 0x3c
    rcx = t206;

    // 0x180587923: mov r8, rdi
    r8 = v7512;

    // 0x180587926: shr r8, 0x20
    r8 = t207;

    // 0x18058792a: shr r8, cl
    r8 = t208;

    // 0x18058792d: xor r8, rdi
    r8 = t209;

    // 0x180587930: imul r8, rsi
    r8 = t210;

    // 0x180587934: xor r8, rax
    r8 = t211;

    // 0x180587937: mov esi, r11d
    rsi = t212;

    // 0x18058793a: and sil, dl
    rsi = t213;

    // 0x18058794c: sete cl
    rcx = t214;

    // 0x18058794f: mov edx, ecx
    rdx = t215;

    // 0x18058795e: mov r8, rbx
    r8 = v6579;

    // 0x180587961: xor r8, rdi
    r8 = t216;

    // 0x180587964: imul r8, rdi
    r8 = t217;

    // 0x180587968: mov rcx, r8
    rcx = v7609;

    // 0x18058796b: shr rcx, 0x3c
    rcx = t218;

    // 0x18058796f: mov rax, r8
    rax = v7609;

    // 0x180587972: shr rax, 0x20
    rax = t219;

    // 0x180587976: shr rax, cl
    rax = t220;

    // 0x180587979: xor rax, r8
    rax = t221;

    // 0x18058797c: imul rax, rdi
    rax = t222;

    // 0x18058798a: mov r8, rbx
    r8 = v6579;

    // 0x18058798d: xor r8, rdi
    r8 = t223;

    // 0x180587990: imul r8, rdi
    r8 = t224;

    // 0x180587994: mov rcx, r8
    rcx = v7660;

    // 0x180587997: shr rcx, 0x3c
    rcx = t225;

    // 0x18058799b: mov r11, r8
    r11 = v7660;

    // 0x18058799e: shr r11, 0x20
    r11 = t226;

    // 0x1805879a2: shr r11, cl
    r11 = t227;

    // 0x1805879a5: xor r11, r8
    r11 = t228;

    // 0x1805879a8: imul r11, rdi
    r11 = t229;

    // 0x1805879ac: movzx ecx, sil
    rcx = t230;

    // 0x1805879b0: and ecx, edx
    rcx = t231;

    // 0x1805879b9: imul r9, rcx
    r9 = t232;

    // 0x1805879bd: xor r11, rax
    r11 = t233;

    // 0x1805879cd: setne dl
    rdx = t234;

    // 0x1805879dd: mov rdi, rbx
    rdi = v6579;

    // 0x1805879e0: xor rdi, rsi
    rdi = t235;

    // 0x1805879e3: imul rdi, rsi
    rdi = t236;

    // 0x1805879e7: mov rcx, rdi
    rcx = v7761;

    // 0x1805879ea: shr rcx, 0x3c
    rcx = t237;

    // 0x1805879ee: mov r8, rdi
    r8 = v7761;

    // 0x1805879f1: shr r8, 0x20
    r8 = t238;

    // 0x1805879f5: shr r8, cl
    r8 = t239;

    // 0x1805879f8: xor r8, rdi
    r8 = t240;

    // 0x1805879fb: imul r8, rsi
    r8 = t241;

    // 0x1805879ff: xor r8, rax
    r8 = t242;

    // 0x180587a0f: setne r10b
    r10 = t243;

    // 0x180587a21: mov rdi, rbx
    rdi = v6579;

    // 0x180587a24: xor rdi, rsi
    rdi = t244;

    // 0x180587a27: imul rdi, rsi
    rdi = t245;

    // 0x180587a2b: mov rcx, rdi
    rcx = v7835;

    // 0x180587a2e: shr rcx, 0x3c
    rcx = t246;

    // 0x180587a32: mov r8, rdi
    r8 = v7835;

    // 0x180587a35: shr r8, 0x20
    r8 = t247;

    // 0x180587a39: shr r8, cl
    r8 = t248;

    // 0x180587a3c: xor r8, rdi
    r8 = t249;

    // 0x180587a3f: imul r8, rsi
    r8 = t250;

    // 0x180587a43: xor r8, rax
    r8 = t251;

    // 0x180587a46: mov esi, r10d
    rsi = t252;

    // 0x180587a49: or sil, dl
    rsi = t253;

    // 0x180587a59: setne dl
    rdx = t254;

    // 0x180587a5f: movzx r11d, bl
    r11 = t255;

    // 0x180587a6d: mov r8, r11
    r8 = v7910;

    // 0x180587a70: xor r8, rdi
    r8 = t256;

    // 0x180587a73: imul r8, rdi
    r8 = t257;

    // 0x180587a77: mov rcx, r8
    rcx = v7923;

    // 0x180587a7a: shr rcx, 0x3c
    rcx = t258;

    // 0x180587a7e: mov rax, r8
    rax = v7923;

    // 0x180587a81: shr rax, 0x20
    rax = t259;

    // 0x180587a85: shr rax, cl
    rax = t260;

    // 0x180587a88: xor rax, r8
    rax = t261;

    // 0x180587a8b: imul rax, rdi
    rax = t262;

    // 0x180587a99: mov r8, r11
    r8 = v7910;

    // 0x180587a9c: xor r8, rdi
    r8 = t263;

    // 0x180587a9f: imul r8, rdi
    r8 = t264;

    // 0x180587aa3: mov rcx, r8
    rcx = v7974;

    // 0x180587aa6: shr rcx, 0x3c
    rcx = t265;

    // 0x180587aaa: mov r15, r8
    r15 = v7974;

    // 0x180587aad: shr r15, 0x20
    r15 = t266;

    // 0x180587ab1: shr r15, cl
    r15 = t267;

    // 0x180587ab4: xor r15, r8
    r15 = t268;

    // 0x180587ab7: imul r15, rdi
    r15 = t269;

    // 0x180587abb: or sil, dl
    rsi = t270;

    // 0x180587abe: movzx ecx, sil
    rcx = t271;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6113;

    // 0x180587ac6: and ecx, edx
    rcx = t272;

    // 0x180587ad6: sub r14, r9
    r14 = t273;

    // 0x180587ad9: imul r14, rcx
    r14 = t274;

    // 0x180587add: xor r15, rax
    r15 = t275;

    // 0x180587aed: sete r15b
    r15 = t276;

    // 0x180587aff: mov rdi, r11
    rdi = v7910;

    // 0x180587b02: xor rdi, rsi
    rdi = t277;

    // 0x180587b05: imul rdi, rsi
    rdi = t278;

    // 0x180587b09: mov rcx, rdi
    rcx = v8094;

    // 0x180587b0c: shr rcx, 0x3c
    rcx = t279;

    // 0x180587b10: mov r8, rdi
    r8 = v8094;

    // 0x180587b13: shr r8, 0x20
    r8 = t280;

    // 0x180587b17: shr r8, cl
    r8 = t281;

    // 0x180587b1a: xor r8, rdi
    r8 = t282;

    // 0x180587b1d: imul r8, rsi
    r8 = t283;

    // 0x180587b21: xor r8, rax
    r8 = t284;

    // 0x180587b33: sete sil
    rsi = t285;

    // 0x180587b44: mov rdi, r11
    rdi = v7910;

    // 0x180587b47: xor rdi, r8
    rdi = t286;

    // 0x180587b4a: imul rdi, r8
    rdi = t287;

    // 0x180587b4e: mov rcx, rdi
    rcx = v8178;

    // 0x180587b51: shr rcx, 0x3c
    rcx = t288;

    // 0x180587b55: mov r10, r12
    r10 = v6046;

    // 0x180587b58: mov r12, rdi
    r12 = v8178;

    // 0x180587b5b: shr r12, 0x20
    r12 = t289;

    // 0x180587b5f: shr r12, cl
    r12 = t290;

    // 0x180587b62: xor r12, rdi
    r12 = t291;

    // 0x180587b65: imul r12, r8
    r12 = t292;

    // 0x180587b69: mov r8d, r15d
    r8 = t293;

    // 0x180587b6c: and r8b, sil
    r8 = t294;

    // 0x180587b6f: and r8b, dl
    r8 = t295;

    // 0x180587b72: xor r12, rax
    r12 = t296;

    // 0x180587b84: sete dl
    rdx = t297;

    // 0x180587b87: mov r15d, edx
    r15 = t298;

    // 0x180587b97: xor r11, rsi
    r11 = t299;

    // 0x180587b9a: imul r11, rsi
    r11 = t300;

    // 0x180587b9e: mov rcx, r11
    rcx = v8282;

    // 0x180587ba1: shr rcx, 0x3c
    rcx = t301;

    // 0x180587ba5: mov rdi, r11
    rdi = v8282;

    // 0x180587ba8: shr rdi, 0x20
    rdi = t302;

    // 0x180587bac: shr rdi, cl
    rdi = t303;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v5135;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v5465;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180587bd9: mov rcx, qword ptr [r10 + 0x188]
    rcx = v5657;

    // 0x180587be7: mov rcx, qword ptr [r10 + 0x180]
    rcx = v5644;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6240;

    // 0x180587c0e: xor rdi, r11
    rdi = t304;

    // 0x180587c11: imul rdi, rsi
    rdi = t305;

    // 0x180587c15: xor rdi, rax
    rdi = t306;

    // 0x180587c1f: add r14, r9
    r14 = t307;

    // 0x180587c22: mov rax, rdi
    rax = v8415;

    // 0x180587c25: sub rax, r14
    rax = t308;

    // 0x180587c32: add rdi, rax
    rdi = t309;

    // 0x180587c35: movzx eax, r8b
    rax = t310;

    // 0x180587c39: and eax, r15d
    rax = t311;

    // 0x180587c40: imul rdi, rax
    rdi = t312;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v6083;

    // 0x180587c59: mov rcx, r8
    rcx = v8499;

    // 0x180587c60: mov rax, r8
    rax = v8499;

    // 0x180587c6a: add rdi, r14
    rdi = t313;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6085;

    // 0x180587c7b: and ecx, dword ptr [rbp - 0x10]
    rcx = t314;

    // 0x180587c7e: movzx ecx, cl
    rcx = t315;

    // 0x180587c8f: sub r10, rdi
    r10 = t316;

    // 0x180587c92: imul r10, rcx
    r10 = t317;

    // 0x180587c96: sub rax, rdi
    rax = t318;

    // 0x180587c99: sub rax, r10
    rax = t319;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8028;

    // 0x180587ca0: mov r13, rdx
    r13 = v8609;

    // 0x180587ca3: imul r13, rbx
    r13 = t320;

    // 0x180587cb1: mov r15, r13
    r15 = v8613;

    // 0x180587cb4: imul r15, r11
    r15 = t321;

    // 0x180587cc2: imul r9, rbx
    r9 = t322;

    // 0x180587cc6: mov r8, rbx
    r8 = v6579;

    // 0x180587cc9: imul r8, r11
    r8 = t323;

    // 0x180587cd0: imul r11, rbx
    r11 = t324;

    // 0x180587cde: xor rbx, rsi
    rbx = t325;

    // 0x180587ce1: imul rbx, rsi
    rbx = t326;

    // 0x180587ce5: mov rcx, rbx
    rcx = v8657;

    // 0x180587ce8: shr rcx, 0x3c
    rcx = t327;

    // 0x180587cec: mov r14, rbx
    r14 = v8657;

    // 0x180587cef: shr r14, 0x20
    r14 = t328;

    // 0x180587cf3: shr r14, cl
    r14 = t329;

    // 0x180587d00: add rcx, rax
    rcx = t330;

    // 0x180587d03: xor r14, rbx
    r14 = t331;

    // 0x180587d06: imul r14, rsi
    r14 = t332;

    // 0x180587d0a: xor r14, qword ptr [rbp - 0x28]
    r14 = t333;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6707;

    // 0x180587d1d: lea rax, [r10 + rcx]
    rax = v8589;

    // 0x180587d21: add rax, rdi
    rax = t334;

    // 0x180587d24: mov rsi, r14
    rsi = v8707;

    // 0x180587d27: sub rsi, rdi
    rsi = t335;

    // 0x180587d2a: sub rsi, r10
    rsi = t336;

    // 0x180587d2d: sub rsi, rcx
    rsi = v8751;

    // 0x180587d3a: sub rcx, rax
    rcx = t337;

    // 0x180587d3d: add rax, r12
    rax = t338;

    // 0x180587d40: imul rcx, qword ptr [rbp - 0x20]
    rcx = t339;

    // 0x180587d45: add rax, rcx
    rax = t340;

    // 0x180587d48: sub rsi, rcx
    rsi = t341;

    // 0x180587d55: add rdi, rsi
    rdi = t342;

    // 0x180587d58: imul rdi, qword ptr [rbp - 0x80]
    rdi = t343;

    // 0x180587d5d: add rdi, rax
    rdi = t344;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8191;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v7268;

    // 0x180587d76: mov rdi, rcx
    rdi = v8838;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v7315;

    // 0x180587d80: imul rax, qword ptr [rbp - 0xf8]
    rax = t345;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7334;

    // 0x180587d8f: sub rsi, rax
    rsi = t346;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = t347;

    // 0x180587d99: mov rcx, rax
    rcx = v8882;

    // 0x180587da6: add rax, rcx
    rax = t348;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v7039;

    // 0x180587db0: imul rsi, r14
    rsi = t349;

    // 0x180587db4: add rax, rsi
    rax = t350;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8335;

    // 0x180587dd0: imul rdi, rcx
    rdi = t351;

    // 0x180587dd4: mov rax, rbx
    rax = v8725;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v8566;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8466;

    // 0x180587ddf: mov rbx, rsi
    rbx = v8946;

    // 0x180587de2: or rbx, rdx
    rbx = t352;

    // 0x180587de5: mov r10, rbx
    r10 = v8950;

    // 0x180587de8: or r10, rax
    r10 = t353;

    // 0x180587deb: imul r10, rcx
    r10 = t354;

    // 0x180587dfe: imul rdx, r10
    rdx = t355;

    // 0x180587e02: add rdx, rdi
    rdx = t356;

    // 0x180587e05: imul rcx, r12
    rcx = t357;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t358;

    // 0x180587e1a: imul r10, rdi
    r10 = t359;

    // 0x180587e1e: add r10, rcx
    r10 = t360;

    // 0x180587e21: imul r10, r14
    r10 = t361;

    // 0x180587e25: add r10, rdx
    r10 = t362;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v8191;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = t363;

    // 0x180587e45: imul r13, rcx
    r13 = t364;

    // 0x180587e49: add r9, r13
    r9 = t365;

    // 0x180587e4c: imul r9, rsi
    r9 = t366;

    // 0x180587e50: add r15, r9
    r15 = t367;

    // 0x180587e53: sub r13, r9
    r13 = t368;

    // 0x180587e56: add r8, r13
    r8 = t369;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8391;

    // 0x180587e60: add r11, rdx
    r11 = v8644;

    // 0x180587e63: add r11, r13
    r11 = t370;

    // 0x180587e66: imul r8, rax
    r8 = t371;

    // 0x180587e6a: add r15, r8
    r15 = t372;

    // 0x180587e6d: sub r11, r8
    r11 = t373;

    // 0x180587e70: imul r11, r14
    r11 = t374;

    // 0x180587e74: add r11, r15
    r11 = t375;

    // 0x180587e7f: or rax, r14
    rax = t376;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v7705;

    // 0x180587e89: or rax, r14
    rax = t377;

    // 0x180587e8c: or rax, rbx
    rax = t378;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8348;

    // 0x180587e96: sub rcx, rdx
    rcx = v9171;

    // 0x180587e99: imul rax, rcx
    rax = t379;

    // 0x180587e9d: add rax, rdx
    rax = v9181;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8374;

    // 0x180587eb9: mov rax, r12
    rax = v9206;

    // 0x180587ebf: mov rcx, rax
    rcx = v9210;

    // 0x180587ecc: mov rax, r12
    rax = v9206;

    // 0x180587ed3: add rdx, rax
    rdx = v9221;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8361;

    // 0x180587ee1: add r11, rdx
    r11 = v9225;

    // 0x180587ee4: mov eax, dword ptr [rbp - 0x3c]
    rax = t380;

    // 0x180587ee7: and al, byte ptr [rbp - 5]
    rax = t381;

    // 0x180587eea: movzx eax, al
    rax = t382;

    // 0x180587eed: mov esi, dword ptr [rbp - 0x40]
    rsi = t383;

    // 0x180587ef0: and esi, eax
    rsi = t384;

    // 0x180587ef2: mov al, byte ptr [rbp - 3]
    rax = t385;

    // 0x180587ef5: or al, byte ptr [rbp - 2]
    rax = t386;

    // 0x180587ef8: or al, byte ptr [rbp - 4]
    rax = t387;

    // 0x180587efb: mov edi, dword ptr [rbp - 0x34]
    rdi = t388;

    // 0x180587efe: and dil, byte ptr [rbp - 1]
    rdi = t389;

    // 0x180587f02: movzx edx, al
    rdx = t390;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v6113;

    // 0x180587f09: and edx, eax
    rdx = t391;

    // 0x180587f0b: and dil, al
    rdi = t392;

    // 0x180587f0e: movzx eax, dil
    rax = t393;

    // 0x180587f12: mov edi, dword ptr [rbp - 0x38]
    rdi = t394;

    // 0x180587f15: and edi, eax
    rdi = t395;

    // 0x180587f17: mov al, byte ptr [rbp - 7]
    rax = t396;

    // 0x180587f1a: and al, byte ptr [rbp - 8]
    rax = t396;

    // 0x180587f1d: and al, byte ptr [rbp - 9]
    rax = t396;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6085;

    // 0x180587f27: or eax, ebx
    rax = t397;

    // 0x180587f29: and eax, dword ptr [rbp - 0x10]
    rax = t398;

    // 0x180587f2c: or eax, edx
    rax = t399;

    // 0x180587f2e: or eax, esi
    rax = t400;

    // 0x180587f30: or eax, edi
    rax = t401;

    // 0x180587f32: mov rsi, rax
    rsi = v9387;

    // 0x180587f3c: mov r10, rax
    r10 = v9400;

    // 0x180587f3f: mov rdi, rdx
    rdi = v9401;

    // 0x180587f42: add rdi, rsi
    rdi = v9396;

    // 0x180587f4f: mov rsi, rdi
    rsi = v9409;

    // 0x180587f59: mov r9, rax
    r9 = v9425;

    // 0x180587f5c: mov r8, rdx
    r8 = v9426;

    // 0x180587f6d: add r8, rax
    r8 = v9436;

    // 0x180587f70: add r8, rsi
    r8 = v9421;

    // 0x180587f73: add r9, rcx
    r9 = v9215;

    // 0x180587f79: mov edx, dword ptr [rbp - 0x44]
    rdx = t402;

    // 0x180587f7c: and dl, byte ptr [rbp - 6]
    rdx = t403;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v6222;

    // 0x180587f86: mov rcx, rbx
    rcx = v9352;

    // 0x180587f89: and ecx, eax
    rcx = t404;

    // 0x180587f8b: and dl, al
    rdx = t405;

    // 0x180587f8d: movzx eax, dl
    rax = t406;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6855;

    // 0x180587f97: and ebx, eax
    rbx = t407;

    // 0x180587f99: or ebx, ecx
    rbx = t408;

    // 0x180587fb3: mov rax, r12
    rax = v9206;

    // 0x180587fb9: mov rcx, rax
    rcx = v9533;

    // 0x180587fbc: add rdx, rsi
    rdx = v9525;

    // 0x180587fbf: mov rax, r15
    rax = v9233;

    // 0x180587fc6: add rax, rdx
    rax = v9540;

    // 0x180587fc9: mov rsi, rax
    rsi = v9554;

    // 0x180587fde: mov rax, r10
    rax = v9405;

    // 0x180587fe4: add rdx, r13
    rdx = v9570;

    // 0x180587fe7: add rdx, rdi
    rdx = v9566;

    // 0x180587fea: add rax, rcx
    rax = v9538;

    // 0x180587ff8: add rax, r9
    rax = v9456;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v8191;

    // 0x18058801c: add rax, qword ptr [rbp - 0x108]
    rax = t409;

    // 0x180588023: mov r8, r14
    r8 = v9155;

    // 0x180588026: imul rax, r14
    rax = t410;

    // 0x180588034: sub rcx, rax
    rcx = t411;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8028;

    // 0x18058803b: imul rcx, rbx
    rcx = t412;

    // 0x18058803f: add rcx, rax
    rcx = t413;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v8322;

    // 0x180588049: lea rdx, [rcx + r14]
    rdx = t414;

    // 0x180588057: sub rax, rdx
    rax = t415;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v8466;

    // 0x18058805e: imul rax, r15
    rax = t416;

    // 0x18058806c: imul rdi, r8
    rdi = t417;

    // 0x18058807a: imul r8, rsi
    r8 = t418;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v6083;

    // 0x180588082: add r8, r9
    r8 = t419;

    // 0x180588085: sub r9, rcx
    r9 = t420;

    // 0x180588088: sub r9, rax
    r9 = t421;

    // 0x180588095: add r10, r9
    r10 = t422;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8707;

    // 0x18058809f: sub r11, rcx
    r11 = t423;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v8566;

    // 0x1805880a6: imul r10, r9
    r10 = t424;

    // 0x1805880aa: sub r11, rax
    r11 = t425;

    // 0x1805880ad: sub r11, r10
    r11 = t426;

    // 0x1805880ba: add rcx, r11
    rcx = t427;

    // 0x1805880bd: add rax, rdx
    rax = t428;

    // 0x1805880c0: add rax, r10
    rax = t429;

    // 0x1805880cd: add rdx, rax
    rdx = t430;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v6994;

    // 0x1805880d4: imul rcx, r11
    rcx = t431;

    // 0x1805880d8: add rdx, rcx
    rdx = t432;

    // 0x1805880ed: add rax, r14
    rax = t433;

    // 0x1805880f0: add rax, qword ptr [rbp - 0xf0]
    rax = t434;

    // 0x180588109: add rax, rdi
    rax = t435;

    // 0x18058810c: imul rax, rbx
    rax = t436;

    // 0x180588110: sub rdi, rax
    rdi = t437;

    // 0x18058811d: add rcx, rdi
    rcx = t438;

    // 0x180588120: imul rcx, r15
    rcx = t439;

    // 0x180588124: sub rdi, rcx
    rdi = t440;

    // 0x180588131: add rdx, rdi
    rdx = t441;

    // 0x180588134: imul rdx, r9
    rdx = t442;

    // 0x180588138: sub rdi, rdx
    rdi = t443;

    // 0x180588145: add r9, rdi
    r9 = t444;

    // 0x18058814d: sub rdi, r9
    rdi = v9949;

    // 0x18058815a: add r10, rdi
    r10 = t445;

    // 0x18058815d: imul r10, qword ptr [rbp - 0x20]
    r10 = t446;

    // 0x180588162: sub rdi, r10
    rdi = t447;

    // 0x180588165: add rdi, rsi
    rdi = t448;

    // 0x180588168: imul rdi, r11
    rdi = t449;

    // 0x18058816c: add r8, rax
    r8 = t450;

    // 0x18058816f: add r8, rcx
    r8 = t451;

    // 0x180588172: add r8, rdx
    r8 = t452;

    // 0x180588175: add r8, r9
    r8 = v10029;

    // 0x180588178: add r8, r10
    r8 = t453;

    // 0x18058817b: add r8, rdi
    r8 = t454;

    // 0x180588188: add rax, r8
    rax = t455;

    // 0x18058818b: add rax, qword ptr [rbp - 0x28]
    rax = t456;

    // 0x180588196: pop rbp
    rbp = v6056;

    // 0x1803ce142: mov rsp, r12
    rsp = v9637;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8851;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8908;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9016;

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
    rax = v9129;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9185;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5730;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee7f = t464;
    *(uint8_t*)0x7fff001fee7e = t465;
    *(uint8_t*)0x7fff001fee7d = t466;
    *(uint8_t*)0x7fff001fee7c = t467;
    *(uint8_t*)0x7fff001fee7b = t468;
    *(uint8_t*)0x7fff001fee7a = t469;
    *(uint8_t*)0x7fff001fee79 = t470;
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
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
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
    *(uint8_t*)0x7fff001feebf = t478;
    *(uint8_t*)0x7fff001feebe = t479;
    *(uint8_t*)0x7fff001feebd = t480;
    *(uint8_t*)0x7fff001feebc = t481;
    *(uint8_t*)0x7fff001feebb = t482;
    *(uint8_t*)0x7fff001feeba = t483;
    *(uint8_t*)0x7fff001feeb9 = t484;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t485;
    *(uint8_t*)0x7fff001feec6 = t486;
    *(uint8_t*)0x7fff001feec5 = t487;
    *(uint8_t*)0x7fff001feec4 = t488;
    *(uint8_t*)0x7fff001feec3 = t489;
    *(uint8_t*)0x7fff001feec2 = t490;
    *(uint8_t*)0x7fff001feec1 = t491;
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
    *(uint8_t*)0x7fff001feee7 = t492;
    *(uint8_t*)0x7fff001feee6 = t493;
    *(uint8_t*)0x7fff001feee5 = t494;
    *(uint8_t*)0x7fff001feee4 = t495;
    *(uint8_t*)0x7fff001feee3 = t496;
    *(uint8_t*)0x7fff001feee2 = t497;
    *(uint8_t*)0x7fff001feee1 = t498;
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
    *(uint8_t*)0x7fff001feeff = t499;
    *(uint8_t*)0x7fff001feefe = t500;
    *(uint8_t*)0x7fff001feefd = t501;
    *(uint8_t*)0x7fff001feefc = t502;
    *(uint8_t*)0x7fff001feefb = t503;
    *(uint8_t*)0x7fff001feefa = t504;
    *(uint8_t*)0x7fff001feef9 = t505;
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
    *(uint8_t*)0x7fff001fef0f = t506;
    *(uint8_t*)0x7fff001fef0e = t507;
    *(uint8_t*)0x7fff001fef0d = t508;
    *(uint8_t*)0x7fff001fef0c = t509;
    *(uint8_t*)0x7fff001fef0b = t510;
    *(uint8_t*)0x7fff001fef0a = t511;
    *(uint8_t*)0x7fff001fef09 = t512;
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
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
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
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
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
    *(uint8_t*)0x7fff001fef7f = t527;
    *(uint8_t*)0x7fff001fef7e = t528;
    *(uint8_t*)0x7fff001fef7d = t529;
    *(uint8_t*)0x7fff001fef7c = t530;
    *(uint8_t*)0x7fff001fef7b = t531;
    *(uint8_t*)0x7fff001fef7a = t532;
    *(uint8_t*)0x7fff001fef79 = t533;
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
    *(uint8_t*)0x7fff001fefbf = t534;
    *(uint8_t*)0x7fff001fefbe = t535;
    *(uint8_t*)0x7fff001fefbd = t536;
    *(uint8_t*)0x7fff001fefbc = t537;
    *(uint8_t*)0x7fff001fefbb = t538;
    *(uint8_t*)0x7fff001fefba = t539;
    *(uint8_t*)0x7fff001fefb9 = t540;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c400a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d4872c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d4873d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b01b85: push rbp
    *(uint8_t*)0x7fff001fee37 = t534;
    *(uint8_t*)0x7fff001fee36 = t535;
    *(uint8_t*)0x7fff001fee35 = t536;
    *(uint8_t*)0x7fff001fee34 = t537;
    *(uint8_t*)0x7fff001fee33 = t538;
    *(uint8_t*)0x7fff001fee32 = t539;
    *(uint8_t*)0x7fff001fee31 = t540;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b01bba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x97e48b46a62889ef;

    // 0x180b01bce: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x97e48b46a62889f0;

    // 0x180b01bfa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x180b01c0d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0xc03312cc;

    // 0x180b01d35: cmp r9, rax
    *(bytes<0>*)<sym> = t541;

    // 0x180b01d40: and ecx, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x180b01d46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x180b01d50: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t550;
    *(uint8_t*)0x7fff001fedd6 = t551;
    *(uint8_t*)0x7fff001fedd5 = t552;
    *(uint8_t*)0x7fff001fedd4 = t553;
    *(uint8_t*)0x7fff001fedd3 = t554;
    *(uint8_t*)0x7fff001fedd2 = t555;
    *(uint8_t*)0x7fff001fedd1 = t556;
    *(uint64_t*)0x7fff001fedd0 = v3281;

    // 0x180b01d69: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d5aa82f87734ef2;

    // 0x180b01d7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d5aa82f87734ef1;

    // 0x180b01dee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7d8065f12b73f7d3;

    // 0x180b01df7: mov dword ptr [rbp - 0x24], edx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180b01e26: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3430;

    // 0x180b01e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca90a5006e8d64da;

    // 0x180b01e7e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xecabda62c2a663e4;

    // 0x180b01e84: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x180b01eac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t557;
    *(uint8_t*)0x7fff001fed6e = t558;
    *(uint8_t*)0x7fff001fed6d = t559;
    *(uint8_t*)0x7fff001fed6c = t560;
    *(uint8_t*)0x7fff001fed6b = t561;
    *(uint8_t*)0x7fff001fed6a = t562;
    *(uint8_t*)0x7fff001fed69 = t563;
    *(uint64_t*)0x7fff001fed68 = v3672;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    *(bytes<0>*)<sym> = t564;

    // 0x180b01efd: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180b01f01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t565;
    *(uint8_t*)0x7fff001fed5e = t566;
    *(uint8_t*)0x7fff001fed5d = t567;
    *(uint8_t*)0x7fff001fed5c = t568;
    *(uint8_t*)0x7fff001fed5b = t569;
    *(uint8_t*)0x7fff001fed5a = t570;
    *(uint8_t*)0x7fff001fed59 = t571;
    *(uint64_t*)0x7fff001fed58 = v3766;

    // 0x180b01f18: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3794;

    // 0x180b01f2c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3817;

    // 0x180b01fe2: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4023;

    // 0x180b01fef: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x180b02000: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t572;
    *(uint8_t*)0x7fff001fedde = t573;
    *(uint8_t*)0x7fff001feddd = t574;
    *(uint8_t*)0x7fff001feddc = t575;
    *(uint8_t*)0x7fff001feddb = t576;
    *(uint8_t*)0x7fff001fedda = t577;
    *(uint8_t*)0x7fff001fedd9 = t578;
    *(uint64_t*)0x7fff001fedd8 = v4062;

    // 0x180b0205e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7b27de57c676be;

    // 0x180b02072: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4193;

    // 0x180b020a8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t579;
    *(uint8_t*)0x7fff001fed8e = t580;
    *(uint8_t*)0x7fff001fed8d = t581;
    *(uint8_t*)0x7fff001fed8c = t582;
    *(uint8_t*)0x7fff001fed8b = t583;
    *(uint8_t*)0x7fff001fed8a = t584;
    *(uint8_t*)0x7fff001fed89 = t585;
    *(uint64_t*)0x7fff001fed88 = v4271;

    // 0x180b020d3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x492911df1980f797;

    // 0x180b020e4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x492911df1980f798;

    // 0x180b020e7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x180b0215c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4472;

    // 0x180b02170: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x180b021a3: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4563;

    // 0x180b021c3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4610;

    // 0x180b02203: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4680;

    // 0x180b0220b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t586;
    *(uint8_t*)0x7fff001fedc6 = t587;
    *(uint8_t*)0x7fff001fedc5 = t588;
    *(uint8_t*)0x7fff001fedc4 = t589;
    *(uint8_t*)0x7fff001fedc3 = t590;
    *(uint8_t*)0x7fff001fedc2 = t591;
    *(uint8_t*)0x7fff001fedc1 = t592;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x180b02216: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t593;
    *(uint8_t*)0x7fff001fedbe = t594;
    *(uint8_t*)0x7fff001fedbd = t595;
    *(uint8_t*)0x7fff001fedbc = t596;
    *(uint8_t*)0x7fff001fedbb = t597;
    *(uint8_t*)0x7fff001fedba = t598;
    *(uint8_t*)0x7fff001fedb9 = t599;
    *(uint64_t*)0x7fff001fedb8 = v4706;

    // 0x180b02221: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4719;

    // 0x180b0222f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4732;

    // 0x180b02248: mov dword ptr [rcx + r15], r14d
    *(uint32_t*)0x7fff001fed4c = 0xc03312cc;

    // 0x180b02266: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4785;

    // 0x180b02349: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5060;

    // 0x180b023c8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4908;

    // 0x180b024c7: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v5135;

    // 0x180b024ca: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t607;
    *(uint8_t*)0x7fff001fee7e = t608;
    *(uint8_t*)0x7fff001fee7d = t609;
    *(uint8_t*)0x7fff001fee7c = t610;
    *(uint8_t*)0x7fff001fee7b = t611;
    *(uint8_t*)0x7fff001fee7a = t612;
    *(uint8_t*)0x7fff001fee79 = t613;
    *(uint64_t*)0x7fff001fee78 = v5278;

    // 0x180b024ce: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t614;
    *(uint8_t*)0x7fff001feebe = t615;
    *(uint8_t*)0x7fff001feebd = t616;
    *(uint8_t*)0x7fff001feebc = t617;
    *(uint8_t*)0x7fff001feebb = t618;
    *(uint8_t*)0x7fff001feeba = t619;
    *(uint8_t*)0x7fff001feeb9 = t620;
    *(uint64_t*)0x7fff001feeb8 = v5347;

    // 0x180b024d2: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t621;
    *(uint8_t*)0x7fff001feec6 = t622;
    *(uint8_t*)0x7fff001feec5 = t623;
    *(uint8_t*)0x7fff001feec4 = t624;
    *(uint8_t*)0x7fff001feec3 = t625;
    *(uint8_t*)0x7fff001feec2 = t626;
    *(uint8_t*)0x7fff001feec1 = t627;
    *(uint64_t*)0x7fff001feec0 = v5465;

    // 0x180b024f5: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v5615;

    // 0x180b02522: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v5644;

    // 0x180b02529: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v5657;

    // 0x180b02568: mov qword ptr [r9 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v5730;

    // 0x180b025ce: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v5845;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t642;
    *(uint8_t*)0x7fff001fee36 = t643;
    *(uint8_t*)0x7fff001fee35 = t644;
    *(uint8_t*)0x7fff001fee34 = t645;
    *(uint8_t*)0x7fff001fee33 = t646;
    *(uint8_t*)0x7fff001fee32 = t647;
    *(uint8_t*)0x7fff001fee31 = t648;
    *(uint64_t*)0x7fff001fee30 = v6056;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = t649;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6113;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = t650;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t651;
    *(uint8_t*)0x7fff001fed16 = t652;
    *(uint8_t*)0x7fff001fed15 = t653;
    *(uint8_t*)0x7fff001fed14 = t654;
    *(uint8_t*)0x7fff001fed13 = t655;
    *(uint8_t*)0x7fff001fed12 = t656;
    *(uint8_t*)0x7fff001fed11 = t657;
    *(uint64_t*)0x7fff001fed10 = v6181;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v6240;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = t665;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = t666;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t667;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587586: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v6083;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6707;

    // 0x18058768a: mov edx, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6222;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = t669;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = t670;
    *(uint8_t*)0x7fff001fee2a = t670;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t671;
    *(uint8_t*)0x7fff001fee0e = t672;
    *(uint8_t*)0x7fff001fee0d = t673;
    *(uint8_t*)0x7fff001fee0c = t674;
    *(uint8_t*)0x7fff001fee0b = t675;
    *(uint8_t*)0x7fff001fee0a = t676;
    *(uint8_t*)0x7fff001fee09 = t677;
    *(uint64_t*)0x7fff001fee08 = v6685;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6855;

    // 0x180587729: mov ecx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = t680;

    // 0x180587741: mov esi, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t681;
    *(uint8_t*)0x7fff001fedc6 = t682;
    *(uint8_t*)0x7fff001fedc5 = t683;
    *(uint8_t*)0x7fff001fedc4 = t684;
    *(uint8_t*)0x7fff001fedc3 = t685;
    *(uint8_t*)0x7fff001fedc2 = t686;
    *(uint8_t*)0x7fff001fedc1 = t687;
    *(uint64_t*)0x7fff001fedc0 = v6085;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t688;
    *(uint32_t*)0x7fff001fedec = t689;

    // 0x18058775b: movzx eax, cl
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x18058775e: and eax, edi
    *(bytes<0>*)<sym> = t692;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t693;
    *(uint8_t*)0x7fff001fedb6 = t694;
    *(uint8_t*)0x7fff001fedb5 = t695;
    *(uint8_t*)0x7fff001fedb4 = t696;
    *(uint8_t*)0x7fff001fedb3 = t697;
    *(uint8_t*)0x7fff001fedb2 = t698;
    *(uint8_t*)0x7fff001fedb1 = t699;
    *(uint64_t*)0x7fff001fedb0 = v6994;

    // 0x180587764: movzx esi, sil
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x180587768: and esi, 1
    *(bytes<0>*)<sym> = t702;

    // 0x18058776b: movzx ecx, dl
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v7026;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t712;
    *(uint8_t*)0x7fff001fed36 = t713;
    *(uint8_t*)0x7fff001fed35 = t714;
    *(uint8_t*)0x7fff001fed34 = t715;
    *(uint8_t*)0x7fff001fed33 = t716;
    *(uint8_t*)0x7fff001fed32 = t717;
    *(uint8_t*)0x7fff001fed31 = t718;
    *(uint64_t*)0x7fff001fed30 = v7039;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t719;
    *(uint8_t*)0x7fff001fed3e = t720;
    *(uint8_t*)0x7fff001fed3d = t721;
    *(uint8_t*)0x7fff001fed3c = t722;
    *(uint8_t*)0x7fff001fed3b = t723;
    *(uint8_t*)0x7fff001fed3a = t724;
    *(uint8_t*)0x7fff001fed39 = t725;
    *(uint64_t*)0x7fff001fed38 = v7057;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t726;
    *(uint8_t*)0x7fff001fed4e = t727;
    *(uint8_t*)0x7fff001fed4d = t728;
    *(uint8_t*)0x7fff001fed4c = t729;
    *(uint8_t*)0x7fff001fed4b = t730;
    *(uint8_t*)0x7fff001fed4a = t731;
    *(uint8_t*)0x7fff001fed49 = t732;
    *(uint64_t*)0x7fff001fed48 = v7268;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t733;
    *(uint8_t*)0x7fff001fed56 = t734;
    *(uint8_t*)0x7fff001fed55 = t735;
    *(uint8_t*)0x7fff001fed54 = t736;
    *(uint8_t*)0x7fff001fed53 = t737;
    *(uint8_t*)0x7fff001fed52 = t738;
    *(uint8_t*)0x7fff001fed51 = t739;
    *(uint64_t*)0x7fff001fed50 = v7285;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t740;
    *(uint8_t*)0x7fff001fed66 = t741;
    *(uint8_t*)0x7fff001fed65 = t742;
    *(uint8_t*)0x7fff001fed64 = t743;
    *(uint8_t*)0x7fff001fed63 = t744;
    *(uint8_t*)0x7fff001fed62 = t745;
    *(uint8_t*)0x7fff001fed61 = t746;
    *(uint64_t*)0x7fff001fed60 = v7315;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t747;
    *(uint8_t*)0x7fff001fed5e = t748;
    *(uint8_t*)0x7fff001fed5d = t749;
    *(uint8_t*)0x7fff001fed5c = t750;
    *(uint8_t*)0x7fff001fed5b = t751;
    *(uint8_t*)0x7fff001fed5a = t752;
    *(uint8_t*)0x7fff001fed59 = t753;
    *(uint64_t*)0x7fff001fed58 = v7334;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t754;
    *(uint8_t*)0x7fff001fed2e = t755;
    *(uint8_t*)0x7fff001fed2d = t756;
    *(uint8_t*)0x7fff001fed2c = t757;
    *(uint8_t*)0x7fff001fed2b = t758;
    *(uint8_t*)0x7fff001fed2a = t759;
    *(uint8_t*)0x7fff001fed29 = t760;
    *(uint64_t*)0x7fff001fed28 = v7355;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t761;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t762;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t763;
    *(uint8_t*)0x7fff001fed6e = t764;
    *(uint8_t*)0x7fff001fed6d = t765;
    *(uint8_t*)0x7fff001fed6c = t766;
    *(uint8_t*)0x7fff001fed6b = t767;
    *(uint8_t*)0x7fff001fed6a = t768;
    *(uint8_t*)0x7fff001fed69 = t769;
    *(uint64_t*)0x7fff001fed68 = v7117;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t771;
    *(uint8_t*)0x7fff001fee2b = t771;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = t773;

    // 0x18058794f: mov edx, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t775;
    *(uint32_t*)0x7fff001fedf4 = t774;

    // 0x1805879ac: movzx ecx, sil
    *(bytes<0>*)<sym> = t776;
    *(bytes<0>*)<sym> = t777;

    // 0x1805879b0: and ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t779;
    *(uint8_t*)0x7fff001fed76 = t780;
    *(uint8_t*)0x7fff001fed75 = t781;
    *(uint8_t*)0x7fff001fed74 = t782;
    *(uint8_t*)0x7fff001fed73 = t783;
    *(uint8_t*)0x7fff001fed72 = t784;
    *(uint8_t*)0x7fff001fed71 = t785;
    *(uint64_t*)0x7fff001fed70 = v7705;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t787;
    *(uint8_t*)0x7fff001fee2d = t787;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = t788;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t789;
    *(uint8_t*)0x7fff001fee2c = t789;

    // 0x180587a46: mov esi, r10d
    *(bytes<0>*)<sym> = t790;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = t791;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t792;
    *(uint8_t*)0x7fff001fee2e = t792;

    // 0x180587a5f: movzx r11d, bl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x180587abe: movzx ecx, sil
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x180587ac6: and ecx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t798;
    *(uint8_t*)0x7fff001fedde = t799;
    *(uint8_t*)0x7fff001feddd = t800;
    *(uint8_t*)0x7fff001feddc = t801;
    *(uint8_t*)0x7fff001feddb = t802;
    *(uint8_t*)0x7fff001fedda = t803;
    *(uint8_t*)0x7fff001fedd9 = t804;
    *(uint64_t*)0x7fff001fedd8 = v8028;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x180587af1: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2f = t806;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t808;

    // 0x180587b69: mov r8d, r15d
    *(bytes<0>*)<sym> = t809;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x180587b87: mov r15d, edx
    *(bytes<0>*)<sym> = t811;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t812;
    *(uint32_t*)0x7fff001fedfc = t811;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v8191;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t813;
    *(uint8_t*)0x7fff001feda6 = t814;
    *(uint8_t*)0x7fff001feda5 = t815;
    *(uint8_t*)0x7fff001feda4 = t816;
    *(uint8_t*)0x7fff001feda3 = t817;
    *(uint8_t*)0x7fff001feda2 = t818;
    *(uint8_t*)0x7fff001feda1 = t819;
    *(uint64_t*)0x7fff001feda0 = v8322;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t820;
    *(uint8_t*)0x7fff001fedae = t821;
    *(uint8_t*)0x7fff001fedad = t822;
    *(uint8_t*)0x7fff001fedac = t823;
    *(uint8_t*)0x7fff001fedab = t824;
    *(uint8_t*)0x7fff001fedaa = t825;
    *(uint8_t*)0x7fff001feda9 = t826;
    *(uint64_t*)0x7fff001feda8 = v8335;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t827;
    *(uint8_t*)0x7fff001fed96 = t828;
    *(uint8_t*)0x7fff001fed95 = t829;
    *(uint8_t*)0x7fff001fed94 = t830;
    *(uint8_t*)0x7fff001fed93 = t831;
    *(uint8_t*)0x7fff001fed92 = t832;
    *(uint8_t*)0x7fff001fed91 = t833;
    *(uint64_t*)0x7fff001fed90 = v8348;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8361;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8374;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8391;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t834;
    *(uint8_t*)0x7fff001fed46 = t835;
    *(uint8_t*)0x7fff001fed45 = t836;
    *(uint8_t*)0x7fff001fed44 = t837;
    *(uint8_t*)0x7fff001fed43 = t838;
    *(uint8_t*)0x7fff001fed42 = t839;
    *(uint8_t*)0x7fff001fed41 = t840;
    *(uint64_t*)0x7fff001fed40 = v8415;

    // 0x180587c35: movzx eax, r8b
    *(bytes<0>*)<sym> = t841;
    *(bytes<0>*)<sym> = t842;

    // 0x180587c39: and eax, r15d
    *(bytes<0>*)<sym> = t843;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t844;
    *(uint8_t*)0x7fff001fede6 = t845;
    *(uint8_t*)0x7fff001fede5 = t846;
    *(uint8_t*)0x7fff001fede4 = t847;
    *(uint8_t*)0x7fff001fede3 = t848;
    *(uint8_t*)0x7fff001fede2 = t849;
    *(uint8_t*)0x7fff001fede1 = t850;
    *(uint64_t*)0x7fff001fede0 = v8466;

    // 0x180587c7b: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t851;

    // 0x180587c7e: movzx ecx, cl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t854;
    *(uint8_t*)0x7fff001fee1e = t855;
    *(uint8_t*)0x7fff001fee1d = t856;
    *(uint8_t*)0x7fff001fee1c = t857;
    *(uint8_t*)0x7fff001fee1b = t858;
    *(uint8_t*)0x7fff001fee1a = t859;
    *(uint8_t*)0x7fff001fee19 = t860;
    *(uint64_t*)0x7fff001fee18 = v8566;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t861;
    *(uint8_t*)0x7fff001fed7e = t862;
    *(uint8_t*)0x7fff001fed7d = t863;
    *(uint8_t*)0x7fff001fed7c = t864;
    *(uint8_t*)0x7fff001fed7b = t865;
    *(uint8_t*)0x7fff001fed7a = t866;
    *(uint8_t*)0x7fff001fed79 = t867;
    *(uint64_t*)0x7fff001fed78 = v8707;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t868;
    *(uint8_t*)0x7fff001fee0e = t869;
    *(uint8_t*)0x7fff001fee0d = t870;
    *(uint8_t*)0x7fff001fee0c = t871;
    *(uint8_t*)0x7fff001fee0b = t872;
    *(uint8_t*)0x7fff001fee0a = t873;
    *(uint8_t*)0x7fff001fee09 = t874;
    *(uint64_t*)0x7fff001fee08 = v8819;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t868;
    *(uint8_t*)0x7fff001fee46 = t869;
    *(uint8_t*)0x7fff001fee45 = t870;
    *(uint8_t*)0x7fff001fee44 = t871;
    *(uint8_t*)0x7fff001fee43 = t872;
    *(uint8_t*)0x7fff001fee42 = t873;
    *(uint8_t*)0x7fff001fee41 = t874;
    *(uint64_t*)0x7fff001fee40 = v8819;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t875;
    *(uint8_t*)0x7fff001fee7e = t876;
    *(uint8_t*)0x7fff001fee7d = t877;
    *(uint8_t*)0x7fff001fee7c = t878;
    *(uint8_t*)0x7fff001fee7b = t879;
    *(uint8_t*)0x7fff001fee7a = t880;
    *(uint8_t*)0x7fff001fee79 = t881;
    *(uint64_t*)0x7fff001fee78 = v8851;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t882;
    *(uint8_t*)0x7fff001feebe = t883;
    *(uint8_t*)0x7fff001feebd = t884;
    *(uint8_t*)0x7fff001feebc = t885;
    *(uint8_t*)0x7fff001feebb = t886;
    *(uint8_t*)0x7fff001feeba = t887;
    *(uint8_t*)0x7fff001feeb9 = t888;
    *(uint64_t*)0x7fff001feeb8 = v8908;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t889;
    *(uint8_t*)0x7fff001feec6 = t890;
    *(uint8_t*)0x7fff001feec5 = t891;
    *(uint8_t*)0x7fff001feec4 = t892;
    *(uint8_t*)0x7fff001feec3 = t893;
    *(uint8_t*)0x7fff001feec2 = t894;
    *(uint8_t*)0x7fff001feec1 = t895;
    *(uint64_t*)0x7fff001feec0 = v9016;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint8_t*)0x7fff001fefb3 = t900;
    *(uint8_t*)0x7fff001fefb2 = t901;
    *(uint8_t*)0x7fff001fefb1 = t902;
    *(uint64_t*)0x7fff001fefb0 = v9129;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t903;
    *(uint8_t*)0x7fff001fefbe = t904;
    *(uint8_t*)0x7fff001fefbd = t905;
    *(uint8_t*)0x7fff001fefbc = t906;
    *(uint8_t*)0x7fff001fefbb = t907;
    *(uint8_t*)0x7fff001fefba = t908;
    *(uint8_t*)0x7fff001fefb9 = t909;
    *(uint64_t*)0x7fff001fefb8 = v9185;

    // 0x180587ee4: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t774;

    // 0x180587eea: movzx eax, al
    *(bytes<0>*)<sym> = t910;
    *(bytes<0>*)<sym> = t911;

    // 0x180587eed: mov esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t762;

    // 0x180587ef0: and esi, eax
    *(bytes<0>*)<sym> = t912;

    // 0x180587efb: mov edi, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t811;

    // 0x180587f02: movzx edx, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x180587f09: and edx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x180587f0e: movzx eax, dil
    *(bytes<0>*)<sym> = t916;
    *(bytes<0>*)<sym> = t917;

    // 0x180587f12: mov edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t808;

    // 0x180587f15: and edi, eax
    *(bytes<0>*)<sym> = t918;

    // 0x180587f27: or eax, ebx
    *(bytes<0>*)<sym> = t919;

    // 0x180587f29: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t920;

    // 0x180587f2c: or eax, edx
    *(bytes<0>*)<sym> = t921;

    // 0x180587f2e: or eax, esi
    *(bytes<0>*)<sym> = t922;

    // 0x180587f30: or eax, edi
    *(bytes<0>*)<sym> = t923;

    // 0x180587f79: mov edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t689;

    // 0x180587f89: and ecx, eax
    *(bytes<0>*)<sym> = t924;

    // 0x180587f8d: movzx eax, dl
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x180587f97: and ebx, eax
    *(bytes<0>*)<sym> = t927;

    // 0x180587f99: or ebx, ecx
    *(bytes<0>*)<sym> = t928;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9621;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9629;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t929;
    *(uint8_t*)0x7fff001fefde = t930;
    *(uint8_t*)0x7fff001fefdd = t931;
    *(uint8_t*)0x7fff001fefdc = t932;
    *(uint8_t*)0x7fff001fefdb = t933;
    *(uint8_t*)0x7fff001fefda = t934;
    *(uint8_t*)0x7fff001fefd9 = t935;
    *(uint64_t*)0x7fff001fefd8 = v9843;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t936;
    *(uint8_t*)0x7fff001fefe6 = t937;
    *(uint8_t*)0x7fff001fefe5 = t938;
    *(uint8_t*)0x7fff001fefe4 = t939;
    *(uint8_t*)0x7fff001fefe3 = t940;
    *(uint8_t*)0x7fff001fefe2 = t941;
    *(uint8_t*)0x7fff001fefe1 = t942;
    *(uint64_t*)0x7fff001fefe0 = v9872;

    // 0x1803ce145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce14a;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce158;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;
```
