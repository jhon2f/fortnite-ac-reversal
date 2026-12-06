# Devirtualized pseudocode — chain bdll_1803ccac2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ccac2` |
| seed | `0xb85c631f6cbc5578` |
| insns_emulated | `4000` |
| expected_insns | `8736` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811d06cb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3500 |
| raw mem_writes | 3526 |
| stmts after lifting | 7026 |
| constant-only writes before fold | 4154 |
| constant-only writes after fold  | 4154 |
| byte-stores coalesced | 386 |
| stmts killed by DCE | 3278 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x32e55d39781a6269
   rcx = 0xa
   rdx = 0x0
   r12 = 0x0
   r13 = 0xffffff20
   rsp = 0x7fff001feb28
   rip = 0x1811d06cf
```

## CSE common sub-expressions

```
    t1 = (v2966 ^ v2964)
    t2 = (v2968 * v2964)
    t3 = (v2979 >> 0x3c)
    t4 = (v2988 >> 0x20)
    t5 = (v2990 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
    t6 = (v2997 ^ v2975)
    t7 = (v3013 ^ v3011)
    t8 = (v3015 * v3011)
    t9 = (v3026 >> 0x3c)
   t10 = (v3035 >> 0x20)
   t11 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t12 = (v3004 * v2964)
   t13 = (v3044 ^ v3022)
   t14 = (v3055 * v3011)
   t15 = (v3081 + v2058)
   t16 = (v3051 ^ v3075)
   t17 = concat(0x7fff001ff0, ((v3153 == 1) ? 0x1 : 0x0))
   t18 = (v3163 ^ v3161)
   t19 = (v3176 * v3161)
   t20 = (v3187 >> 0x3c)
   t21 = (v3196 >> 0x20)
   t22 = (v3198 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
   t23 = (v3205 ^ v3183)
   t24 = (v3212 * v3161)
   t25 = (v3219 ^ v3143)
   t26 = concat(extract<63:8>(v2247), ((v3249 == 1) ? 0x1 : 0x0))
   t27 = (v2831 ^ v3257)
   t28 = (v3259 * v3257)
   t29 = (v3270 >> 0x3c)
   t30 = (v3279 >> 0x20)
   t31 = (v3281 >> (zext<64>(extract<7:0>(v3272)) & 0x3f))
   t32 = (v3288 ^ v3266)
   t33 = (v3295 * v3257)
   t34 = (v3302 ^ v3143)
   t35 = concat(0xeacaaad3aa7523, ((v3321 == 1) ? 0x1 : 0x0))
   t36 = concat(extract<63:8>(v2247), (((v3249 == 1) ? 0x1 : 0x0) & ((v3153 == 1) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v2247), ((((v3249 == 1) ? 0x1 : 0x0) & ((v3153 == 1) ? 0x1 : 0x0)) & ((v3321 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v3368)
   t39 = (v3467 + v2048)
   t40 = (v3840 - v3099)
   t41 = concat(extract<63:8>(v2247), 0x1)
   t42 = (v3842 + v4054)
   t43 = (v3842 + v4058)
   t44 = (v4068 + v3099)
   t45 = (v4113 - v4109)
   t46 = (v4109 + v4070)
   t47 = (v4060 - v4552)
   t48 = (v4552 + v4070)
   t49 = (v5759 ^ v5755)
   t50 = (v5761 * v5755)
   t51 = (v5772 >> 0x3c)
   t52 = (v5781 >> 0x20)
   t53 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
   t54 = (v5790 ^ v5768)
   t55 = (v5809 * v5755)
   t56 = (v5822 ^ v5820)
   t57 = (v5824 * v5820)
   t58 = (v5835 >> 0x3c)
   t59 = (v5844 >> 0x20)
   t60 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
   t61 = (v5853 ^ v5831)
   t62 = (v5860 * v5820)
   t63 = (v5867 ^ v5816)
   t64 = concat(0xccf086e267fd77, ((v5924 == 1) ? 0x1 : 0x0))
   t65 = (v5934 ^ v5932)
   t66 = (v5936 * v5932)
   t67 = (v5947 >> 0x3c)
   t68 = (v5956 >> 0x20)
   t69 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t70 = (v5965 ^ v5943)
   t71 = (v5989 * v5932)
   t72 = (v5996 ^ v5816)
   t73 = concat(0x1802f3f, ((v6015 == 1) ? 0x1 : 0x0))
   t74 = (v6025 ^ v6023)
   t75 = (v6027 * v6023)
   t76 = (v6038 >> 0x3c)
   t77 = (v6047 >> 0x20)
   t78 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t79 = (v6056 ^ v6034)
   t80 = (v6078 * v6023)
   t81 = (v6085 ^ v5816)
   t82 = concat(0x7fff001ff0, ((v6104 == 1) ? 0x1 : 0x0))
   t83 = (v5757 ^ v6143)
   t84 = (v6145 * v6143)
   t85 = (v6156 >> 0x3c)
   t86 = (v6165 >> 0x20)
   t87 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
   t88 = (v6174 ^ v6152)
   t89 = (v6181 * v6143)
   t90 = (v6188 ^ v5816)
   t91 = (v6228 + v6220)
   t92 = (v6240 ^ v6238)
   t93 = (v6242 * v6238)
   t94 = (v6253 >> 0x3c)
   t95 = (v6262 >> 0x20)
   t96 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
   t97 = (v6271 ^ v6249)
   t98 = (v6278 * v6238)
   t99 = (v6285 ^ v3143)
  t100 = concat(0x1802f3f, (((v6015 == 1) ? 0x1 : 0x0) & ((v5924 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x1802f3f, ((((v6015 == 1) ? 0x1 : 0x0) & ((v5924 == 1) ? 0x1 : 0x0)) & ((v6104 == 1) ? 0x1 : 0x0)))
  t102 = zext<?>(v6322)
  t103 = (v6396 + v6388)
  t104 = (v6459 * v6461)
  t105 = (v6461 + v6467)
  t106 = (v6463 - v6515)
  t107 = (v6519 + v6467)
  t108 = (v6469 - v6515)
  t109 = (v6563 + v6555)
  t110 = (v6611 + v3471)
  t111 = (v6690 + v6678)
  t112 = -(v6719)
  t113 = -(v6806)
  t114 = (v6719 - v6824)
  t115 = (v6834 + v6824)
  t116 = (v6846 * v6838)
  t117 = (v6848 + v6788)
  t118 = (v6854 - v6806)
  t119 = (v6862 - v6820)
  t120 = (v6810 - v6820)
  t121 = (v6902 * v6852)
  t122 = (v6904 + v6788)
  t123 = (v6778 + v6806)
  t124 = (v6908 - v6806)
  t125 = (v6916 + v6820)
  t126 = (v6924 - v6820)
  t127 = (v7146 * v7142)
  t128 = (v7148 + v7140)
  t129 = (v7160 * v7140)
  t130 = (v7166 * v7142)
  t131 = (v7162 + v7168)
  t132 = concat(0x0, ((v5924 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, (((v5924 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)))
  t134 = concat(0x0, ((((v5924 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)) & ((v6015 == 1) ? 0x1 : 0x0)))
  t135 = zext<?>(v7690)
  t136 = concat(0x0, ((v3153 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v3153 == 1) ? 0x1 : 0x0) & ((v3321 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((v3153 == 1) ? 0x1 : 0x0) & ((v3321 == 1) ? 0x1 : 0x0)) & ((v3249 == 1) ? 0x1 : 0x0)))
  t139 = zext<?>(v7726)
  t140 = concat(extract<63:8>(v7691), 0x0)
  t141 = concat(0x8e1e00, ((v6015 == 1) ? 0x1 : 0x0))
  t142 = concat(0x8e1e00, (((v6015 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x8e1e00, ((((v6015 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)) & ((v5924 == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v8131)
  t145 = concat(0xb1b87ccb1700, ((v3321 == 1) ? 0x1 : 0x0))
  t146 = concat(0xb1b87ccb1700, (((v3321 == 1) ? 0x1 : 0x0) & ((v3249 == 1) ? 0x1 : 0x0)))
  t147 = (v8920 - v8912)
  t148 = (v8930 + v8922)
  t149 = (v8944 - v8912)
  t150 = (v8964 + v8962)
  t151 = (v9471 * v7258)
  t152 = (v9947 - v10037)
  t153 = (v10227 + v10220)
  t154 = (v10243 + v10235)
  t155 = (v14001 - v14003)
  t156 = (v14062 + v14003)
  t157 = -(v14076)
  t158 = (v14228 + v14102)
  t159 = (v14264 + v14102)
  t160 = (v14242 + v14279)
  t161 = (v14315 + v14307)
  t162 = (v14361 + v14353)
  t163 = (v14403 - v14416)
  t164 = (v14418 + v14426)
  t165 = -(v14416)
  t166 = (v14396 - v14578)
  t167 = (v14578 * v14590)
  t168 = (v14604 + v14616)
  t169 = (v15060 + v9947)
  t170 = (v15062 + v14917)
  t171 = (v15070 >> 0x38)
  t172 = concat(extract<63:8>(v15323), (extract<7:0>(v15323) - 0xb6))
  t173 = zext<?>(v15348)
  t174 = concat(extract<63:16>(v15349), zext<16>((extract<7:0>(v15323) - 0xb6)))
  t175 = zext<?>(v15355)
  t176 = concat(extract<63:8>(v15356), ((extract<7:0>(v15323) - 0xb6) + 0xb6))
  t177 = -(v15745)
  t178 = (v15781 + v15771)
  t179 = (v15783 + v15779)
  t180 = (v15791 + v15799)
  t181 = (v15852 + v15842)
  t182 = (v15892 + v15882)
  t183 = (v15930 + v15922)
  t184 = (v15965 - v15967)
  t185 = (v15983 - v15979)
  t186 = (v15991 + v15999)
  t187 = (v15979 + v15967)
  t188 = (v15969 - v15979)
  t189 = (v16363 - v16365)
  t190 = (v16377 + v16365)
  t191 = (v16503 - v16505)
  t192 = (v16515 + v16505)
  t193 = (v16743 - v16703)
  t194 = (v16768 - v16703)
  t195 = (v16811 - v16783)
  t196 = (v16983 - v16838)
  t197 = (v17089 >> 0x30)
  t198 = (v17049 >> 0x20)
  t199 = concat(extract<63:8>(v16838), ((extract<7:0>(v15323) - 0xb6) + 0xb6))
  t200 = concat(0x0, (0x90 - ((extract<7:0>(v15323) - 0xb6) + 0xb6)))
  t201 = concat(0x0, ((extract<7:0>(v15323) - 0xb6) + 0xb6))
  t202 = concat(0x41b17d, (0x9e - ((extract<7:0>(v15323) - 0xb6) + 0xb6)))
  t203 = zext<?>(v17166)
  t204 = concat(extract<63:16>(v17167), 0x0)
  t205 = zext<?>(v17173)
  t206 = concat(0x0, (0xa4 - ((extract<7:0>(v15323) - 0xb6) + 0xb6)))
  t207 = zext<?>(v17331)
  t208 = concat(extract<63:16>(v17332), 0x0)
  t209 = zext<?>(v17340)
  t210 = zext<?>(v17351)
  t211 = concat(extract<63:16>(v17352), 0x0)
  t212 = concat(v17391, v17099, v17117, v17118, v17103, v17104, v17105, v17106)
  t213 = (v17888 * v17853)
  t214 = (v17929 * v17853)
  t215 = (v17931 + v17935)
  t216 = (v17937 - v17927)
  t217 = (v17964 - v17881)
  t218 = (v17974 + v17966)
  t219 = (v18003 ^ v18001)
  t220 = (v18005 * v18001)
  t221 = (v18016 >> 0x3c)
  t222 = (v18025 >> 0x20)
  t223 = (v18027 >> (zext<64>(extract<7:0>(v18018)) & 0x3f))
  t224 = (v17927 + v17890)
  t225 = (v17881 + v18041)
  t226 = (v18049 + v17984)
  t227 = (v18034 ^ v18012)
  t228 = (v18065 * v18001)
  t229 = (v17890 ^ v18076)
  t230 = (v18080 * v18076)
  t231 = (v18091 >> 0x3c)
  t232 = (v18100 >> 0x20)
  t233 = (v18102 >> (zext<64>(extract<7:0>(v18093)) & 0x3f))
  t234 = (v18118 ^ v18116)
  t235 = (v18133 * v18116)
  t236 = (v18144 >> 0x3c)
  t237 = (v18153 >> 0x20)
  t238 = (v18155 >> (zext<64>(extract<7:0>(v18146)) & 0x3f))
  t239 = (v18109 ^ v18087)
  t240 = (v18169 * v18076)
  t241 = (v18162 ^ v18140)
  t242 = (v18180 * v18116)
  t243 = (v18193 ^ v18191)
  t244 = (v18195 * v18191)
  t245 = (v18206 >> 0x3c)
  t246 = (v18215 >> 0x20)
  t247 = (v18217 >> (zext<64>(extract<7:0>(v18208)) & 0x3f))
  t248 = (v18224 ^ v18202)
  t249 = (v18231 * v18191)
  t250 = (v18176 ^ v18072)
  t251 = (v18187 ^ v18072)
  t252 = (v18238 ^ v18072)
  t253 = concat(0x0, ((v18296 == 0) ? 0x1 : 0x0))
  t254 = concat(0x0, ((v18296 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, ((v18335 == 0) ? 0x1 : 0x0))
  t256 = concat(0x0, ((v18335 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v18380 == 0) ? 0x1 : 0x0))
  t258 = concat(0x9bbaca0d15f67e, ((v18380 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v18401)
  t260 = concat(extract<63:8>(v18402), (((v18335 == 1) ? 0x1 : 0x0) & ((v18380 == 1) ? 0x1 : 0x0)))
  t261 = zext<?>(v18412)
  t262 = zext<?>(v18415)
  t263 = (v18434 * v18416)
  t264 = (v18436 + v2234)
  t265 = concat(extract<63:8>(v18440), 0x0)
  t266 = (v17945 - v18627)
  t267 = (v18642 + v18634)
  t268 = (v18627 + v18041)
  t269 = (v18660 + v18710)
  t270 = (v18775 * v18556)
  t271 = concat(0x51b434, (0xe3 & extract<7:0>(v18777)))
  t272 = concat(0x3ec, (0xe3 & extract<7:0>(v18777)))
  t273 = zext<?>(v20254)
  t274 = concat(extract<63:8>(v20262), 0x0)
  t275 = zext<?>(v20279)
  t276 = concat(extract<63:8>(v20273), (extract<7:0>(v20254) - extract<7:0>((v20266 + v20266))))
  t277 = concat(extract<63:8>(v20277), (extract<7:0>(v20254) & 0x1f))
  t278 = concat(extract<63:8>(v20255), (extract<7:0>(v20254) >> 0x5))
  t279 = concat(extract<63:8>(v20255), ((extract<7:0>(v20254) >> 0x5) + zext<?>(v20340)))
  t280 = concat(extract<63:8>(v20273), ((extract<7:0>(v20254) - extract<7:0>((v20266 + v20266))) & 0x1f))
  t281 = concat(extract<63:8>(v20255), (((extract<7:0>(v20254) >> 0x5) + zext<?>(v20340)) - zext<?>(v20363)))
  t282 = concat(extract<63:8>(v20255), ((((extract<7:0>(v20254) >> 0x5) + zext<?>(v20340)) - zext<?>(v20363)) << 0x5))
  t283 = concat(extract<63:8>(v20255), (((((extract<7:0>(v20254) >> 0x5) + zext<?>(v20340)) - zext<?>(v20363)) << 0x5) | ((extract<7:0>(v20254) - extract<7:0>((v20266 + v20266))) & 0x1f)))
  t284 = (v20677 - v20429)
  t285 = zext<?>(v20704)
  t286 = zext<?>(v20709)
  t287 = zext<?>(v20726)
  t288 = zext<?>(v20729)
  t289 = (v20737 >> 0x16)
  t290 = zext<?>(v20748)
  t291 = zext<?>(v20751)
  t292 = zext<?>(v20778)
  t293 = zext<?>(v20781)
  t294 = (v20782 << 0x16)
  t295 = (v20792 | v20730)
  t296 = zext<?>(v20806)
  t297 = (v20814 >> 0x2c)
  t298 = zext<?>(v20831)
  t299 = zext<?>(v20845)
  t300 = (v20846 << 0x2c)
  t301 = (v20799 & v20861)
  t302 = (v20863 - v20429)
  t303 = (v20870 + v20854)
  t304 = zext<?>(v20925)
  t305 = zext<?>(v20928)
  t306 = concat(0x0, ((v20945 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v20953)
  t308 = (v20969 << 0x16)
  t309 = (v20971 | v20929)
  t310 = concat(0x0, ((v20997 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v21001)
  t312 = zext<?>(v21009)
  t313 = (v21010 << 0x2c)
  t314 = (v20978 & v20861)
  t315 = (v21025 - v20429)
  t316 = (v21032 + v21018)
  t317 = zext<?>(v21050)
  t318 = zext<?>(v21053)
  t319 = zext<?>(v21058)
  t320 = zext<?>(v21066)
  t321 = zext<?>(v21086)
  t322 = zext<?>(v21095)
  t323 = zext<?>(v21108)
  t324 = zext<?>(v21118)
  t325 = zext<?>(v21129)
  t326 = zext<?>(v21150)
  t327 = zext<?>(v21158)
  t328 = zext<?>(v21167)
  t329 = zext<?>(v21175)
  t330 = zext<?>(v21216)
  t331 = zext<?>(v21224)
  t332 = zext<?>(v21234)
  t333 = zext<?>(v21242)
  t334 = zext<?>(v21251)
  t335 = zext<?>(v21261)
  t336 = concat(extract<63:16>(v21176), (extract<15:0>(v21175) + zext<?>(v21272)))
  t337 = concat(extract<63:16>(v21176), ((extract<15:0>(v21175) + zext<?>(v21272)) - zext<?>(v21288)))
  t338 = zext<?>(v21302)
  t339 = zext<?>(v21305)
  t340 = zext<?>(v21314)
  t341 = zext<?>(v21317)
  t342 = zext<?>(v21325)
  t343 = concat(0x0, (((~(v21353) & ~(v21357)) == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v21369)
  t345 = concat(extract<63:16>(v21176), (((extract<15:0>(v21175) + zext<?>(v21272)) - zext<?>(v21288)) + zext<?>(v21363)))
  t346 = zext<?>(v21380)
  t347 = zext<?>(v21389)
  t348 = zext<?>(v21408)
  t349 = zext<?>(v21413)
  t350 = zext<?>(v21429)
  t351 = zext<?>(v21432)
  t352 = (v21433 << 0x16)
  t353 = (v21443 | v21414)
  t354 = zext<?>(v21457)
  t355 = zext<?>(v21475)
  t356 = (v21476 << 0x2c)
  t357 = (v21450 & v21491)
  t358 = (v21493 - v20429)
  t359 = (v21500 + v21484)
  t360 = zext<?>(v21518)
  t361 = zext<?>(v21521)
  t362 = zext<?>(v21524)
  t363 = zext<?>(v21534)
  t364 = zext<?>(v21542)
  t365 = zext<?>(v21545)
  t366 = zext<?>(v21553)
  t367 = zext<?>(v21561)
  t368 = zext<?>(v21577)
  t369 = zext<?>(v21598)
  t370 = zext<?>(v21605)
  t371 = zext<?>(v21624)
  t372 = zext<?>(v21629)
  t373 = zext<?>(v21645)
  t374 = zext<?>(v21667)
  t375 = zext<?>(v21675)
  t376 = zext<?>(v21684)
  t377 = zext<?>(v21689)
  t378 = zext<?>(v21719)
  t379 = zext<?>(v21729)
  t380 = zext<?>(v21737)
  t381 = zext<?>(v21745)
  t382 = zext<?>(v21757)
  t383 = zext<?>(v21765)
  t384 = zext<?>(v21774)
  t385 = zext<?>(v21783)
  t386 = zext<?>(v21786)
  t387 = zext<?>(v21808)
  t388 = zext<?>(v21816)
  t389 = zext<?>(v21825)
  t390 = zext<?>(v21848)
  t391 = concat(extract<63:16>(v21849), (extract<15:0>(v21848) + zext<?>(v21858)))
  t392 = zext<?>(v21872)
  t393 = zext<?>(v21877)
  t394 = zext<?>(v21882)
  t395 = zext<?>(v21893)
  t396 = zext<?>(v21901)
  t397 = (v21909 >> 0x18)
  t398 = zext<?>(v21920)
  t399 = zext<?>(v21928)
  t400 = zext<?>(v21935)
  t401 = concat(0x0, (((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v21960)
  t403 = zext<?>(v21969)
  t404 = zext<?>(v21978)
  t405 = zext<?>(v22006)
  t406 = zext<?>(v22028)
  t407 = zext<?>(v22036)
  t408 = zext<?>(v22046)
  t409 = zext<?>(v22056)
  t410 = zext<?>(v22064)
  t411 = zext<?>(v22074)
  t412 = zext<?>(v22082)
  t413 = zext<?>(v22090)
  t414 = zext<?>(v22099)
  t415 = zext<?>(v22110)
  t416 = concat(extract<63:16>(v22100), (extract<15:0>(v22099) - zext<?>(v22120)))
  t417 = zext<?>(v22134)
  t418 = zext<?>(v22137)
  t419 = zext<?>(v22149)
  t420 = concat(extract<63:16>(v22138), (extract<15:0>(v22137) + zext<?>(v22170)))
  t421 = concat(extract<63:16>(v22100), ((extract<15:0>(v22099) - zext<?>(v22120)) + zext<?>(v22186)))
  t422 = zext<?>(v22200)
  t423 = zext<?>(v22209)
  t424 = zext<?>(v22230)
  t425 = zext<?>(v22235)
  t426 = concat(0x0, ((v22252 == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v22262)
  t428 = (v22265 << 0x16)
  t429 = (v22267 | v22236)
  t430 = concat(0x0, ((v22293 == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v22297)
  t432 = zext<?>(v22307)
  t433 = (v22308 << 0x2c)
  t434 = (v22274 & v22323)
  t435 = (v22325 - v22332)
  t436 = (v22334 + v22316)
  t437 = zext<?>(v22354)
  t438 = zext<?>(v22359)
  t439 = zext<?>(v22366)
  t440 = zext<?>(v22374)
  t441 = zext<?>(v22411)
  t442 = zext<?>(v22420)
  t443 = zext<?>(v22433)
  t444 = zext<?>(v22443)
  t445 = zext<?>(v22473)
  t446 = zext<?>(v22481)
  t447 = zext<?>(v22491)
  t448 = zext<?>(v22499)
  t449 = zext<?>(v22508)
  t450 = zext<?>(v22516)
  t451 = zext<?>(v22525)
  t452 = zext<?>(v22533)
  t453 = zext<?>(v22541)
  t454 = concat(extract<63:16>(v22542), (extract<15:0>(v22541) + zext<?>(v22551)))
  t455 = zext<?>(v22573)
  t456 = concat(extract<63:16>(v22534), ((extract<15:0>(v22533) + extract<15:0>(v22525)) + zext<?>(v22567)))
  t457 = zext<?>(v22584)
  t458 = zext<?>(v22595)
  t459 = zext<?>(v22603)
  t460 = concat(0x0, (((~(v22631) & ~(v22635)) == 1) ? 0x1 : 0x0))
  t461 = zext<?>(v22647)
  t462 = concat(extract<63:16>(v22585), (extract<15:0>(v22584) + zext<?>(v22641)))
  t463 = zext<?>(v22658)
  t464 = zext<?>(v22667)
  t465 = zext<?>(v22686)
  t466 = zext<?>(v22691)
  t467 = zext<?>(v22707)
  t468 = zext<?>(v22710)
  t469 = (v22711 << 0x16)
  t470 = (v22721 | v22692)
  t471 = zext<?>(v22735)
  t472 = zext<?>(v22751)
  t473 = zext<?>(v22754)
  t474 = (v22755 << 0x2c)
  t475 = (v22728 & v22770)
  t476 = (v22772 - v22779)
  t477 = (v22781 + v22763)
  t478 = zext<?>(v22801)
  t479 = zext<?>(v22994)
  t480 = zext<?>(v23018)
  t481 = zext<?>(v23028)
  t482 = zext<?>(v23040)
  t483 = zext<?>(v23048)
  t484 = zext<?>(v23059)
  t485 = zext<?>(v23070)
  t486 = zext<?>(v23078)
  t487 = zext<?>(v23087)
  t488 = concat(extract<63:16>(v23088), extract<15:0>(v23087))
  t489 = zext<?>(v23119)
  t490 = zext<?>(v23313)
  t491 = zext<?>(v23330)
  t492 = concat(0x0, (((~(v23358) & ~(v23362)) == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v23366)
  t494 = zext<?>(v23377)
  t495 = concat(extract<63:16>(v23367), (extract<15:0>(v23087) + zext<?>(v23389)))
  t496 = zext<?>(v23403)
  t497 = zext<?>(v23406)
  t498 = zext<?>(v23417)
  t499 = zext<?>(v23426)
  t500 = zext<?>(v23447)
  t501 = zext<?>(v23465)
  t502 = (v23466 << 0x16)
  t503 = (v23476 | v23448)
  t504 = zext<?>(v23490)
  t505 = zext<?>(v23508)
  t506 = (v23509 << 0x2c)
  t507 = (v23483 & v23526)
  t508 = (v23528 - v23535)
  t509 = (v23537 + v23524)
  t510 = (v23589 ^ v23587)
  t511 = (v23591 * v23587)
  t512 = (v23602 >> 0x3c)
  t513 = (v23611 >> 0x20)
  t514 = (v23613 >> (zext<64>(extract<7:0>(v23604)) & 0x3f))
  t515 = (v23620 ^ v23598)
  t516 = (v23640 ^ v23636)
  t517 = (v23642 * v23636)
  t518 = (v23653 >> 0x3c)
  t519 = (v23662 >> 0x20)
  t520 = (v23664 >> (zext<64>(extract<7:0>(v23655)) & 0x3f))
  t521 = (v23634 * v23587)
  t522 = (v23678 ^ v18072)
  t523 = (v23671 ^ v23649)
  t524 = (v23700 * v23636)
  t525 = (v23713 ^ v23711)
  t526 = (v23717 * v23711)
  t527 = (v23728 >> 0x3c)
  t528 = (v23737 >> 0x20)
  t529 = (v23739 >> (zext<64>(extract<7:0>(v23730)) & 0x3f))
  t530 = (v23746 ^ v23724)
  t531 = (v23753 * v23711)
  t532 = (v23781 + v23682)
  t533 = (v23783 * v18416)
  t534 = (v23806 - v23791)
  t535 = (v23760 ^ v23707)
  t536 = (v23840 ^ v23833)
  t537 = concat(0x0, ((v23847 == 1) ? 0x1 : 0x0))
  t538 = (v23868 ^ v23866)
  t539 = (v23870 * v23866)
  t540 = (v23881 >> 0x3c)
  t541 = (v23890 >> 0x20)
  t542 = (v23892 >> (zext<64>(extract<7:0>(v23883)) & 0x3f))
  t543 = (v23899 ^ v23877)
  t544 = (v23906 * v23866)
  t545 = (v23913 ^ v23707)
  t546 = (v23924 ^ v23917)
  t547 = concat(0x0, ((v23931 == 1) ? 0x1 : 0x0))
  t548 = (v23952 ^ v23950)
  t549 = (v23954 * v23950)
  t550 = (v23965 >> 0x3c)
  t551 = (v23974 >> 0x20)
  t552 = (v23976 >> (zext<64>(extract<7:0>(v23967)) & 0x3f))
  t553 = (v23983 ^ v23961)
  t554 = (v23990 * v23950)
  t555 = extract<63:56>(v2059)
  t556 = extract<55:48>(v2059)
  t557 = extract<47:40>(v2059)
  t558 = extract<39:32>(v2059)
  t559 = extract<31:24>(v2059)
  t560 = extract<23:16>(v2059)
  t561 = extract<15:8>(v2059)
  t562 = extract<63:56>(v2050)
  t563 = extract<55:48>(v2050)
  t564 = extract<47:40>(v2050)
  t565 = extract<39:32>(v2050)
  t566 = extract<31:24>(v2050)
  t567 = extract<23:16>(v2050)
  t568 = extract<15:8>(v2050)
  t569 = extract<63:56>(v2056)
  t570 = extract<55:48>(v2056)
  t571 = extract<47:40>(v2056)
  t572 = extract<39:32>(v2056)
  t573 = extract<31:24>(v2056)
  t574 = extract<23:16>(v2056)
  t575 = extract<15:8>(v2056)
  t576 = extract<63:56>(v2048)
  t577 = extract<55:48>(v2048)
  t578 = extract<47:40>(v2048)
  t579 = extract<39:32>(v2048)
  t580 = extract<31:24>(v2048)
  t581 = extract<23:16>(v2048)
  t582 = extract<15:8>(v2048)
  t583 = extract<63:56>(v2049)
  t584 = extract<55:48>(v2049)
  t585 = extract<47:40>(v2049)
  t586 = extract<39:32>(v2049)
  t587 = extract<31:24>(v2049)
  t588 = extract<23:16>(v2049)
  t589 = extract<15:8>(v2049)
  t590 = extract<63:56>(v2055)
  t591 = extract<55:48>(v2055)
  t592 = extract<47:40>(v2055)
  t593 = extract<39:32>(v2055)
  t594 = extract<31:24>(v2055)
  t595 = extract<23:16>(v2055)
  t596 = extract<15:8>(v2055)
  t597 = extract<63:56>(v2054)
  t598 = extract<55:48>(v2054)
  t599 = extract<47:40>(v2054)
  t600 = extract<39:32>(v2054)
  t601 = extract<31:24>(v2054)
  t602 = extract<23:16>(v2054)
  t603 = extract<15:8>(v2054)
  t604 = extract<63:56>(v2051)
  t605 = extract<55:48>(v2051)
  t606 = extract<47:40>(v2051)
  t607 = extract<39:32>(v2051)
  t608 = extract<31:24>(v2051)
  t609 = extract<23:16>(v2051)
  t610 = extract<15:8>(v2051)
  t611 = extract<63:56>(v2247)
  t612 = extract<55:48>(v2247)
  t613 = extract<47:40>(v2247)
  t614 = extract<39:32>(v2247)
  t615 = extract<31:24>(v2247)
  t616 = extract<23:16>(v2247)
  t617 = extract<15:8>(v2247)
  t618 = extract<63:56>(v2058)
  t619 = extract<55:48>(v2058)
  t620 = extract<47:40>(v2058)
  t621 = extract<39:32>(v2058)
  t622 = extract<31:24>(v2058)
  t623 = extract<23:16>(v2058)
  t624 = extract<15:8>(v2058)
  t625 = extract<63:56>(v2053)
  t626 = extract<55:48>(v2053)
  t627 = extract<47:40>(v2053)
  t628 = extract<39:32>(v2053)
  t629 = extract<31:24>(v2053)
  t630 = extract<23:16>(v2053)
  t631 = extract<15:8>(v2053)
  t632 = extract<63:56>(v2057)
  t633 = extract<55:48>(v2057)
  t634 = extract<47:40>(v2057)
  t635 = extract<39:32>(v2057)
  t636 = extract<31:24>(v2057)
  t637 = extract<23:16>(v2057)
  t638 = extract<15:8>(v2057)
  t639 = (v3136 - v3145)
  t640 = ((v3153 == 1) ? 0x1 : 0x0)
  t641 = extract<63:56>(v2831)
  t642 = extract<55:48>(v2831)
  t643 = extract<47:40>(v2831)
  t644 = extract<39:32>(v2831)
  t645 = extract<31:24>(v2831)
  t646 = extract<23:16>(v2831)
  t647 = extract<15:8>(v2831)
  t648 = extract<63:56>(v3143)
  t649 = extract<55:48>(v3143)
  t650 = extract<47:40>(v3143)
  t651 = extract<39:32>(v3143)
  t652 = extract<31:24>(v3143)
  t653 = extract<23:16>(v3143)
  t654 = extract<15:8>(v3143)
  t655 = (v3223 - v3241)
  t656 = ((v3249 == 1) ? 0x1 : 0x0)
  t657 = (v3306 - v3313)
  t658 = ((v3321 == 1) ? 0x1 : 0x0)
  t659 = ((((v3249 == 1) ? 0x1 : 0x0) & ((v3153 == 1) ? 0x1 : 0x0)) & ((v3321 == 1) ? 0x1 : 0x0))
  t660 = zext<?>(v3367)
  t661 = extract<31:24>(v3368)
  t662 = extract<23:16>(v3368)
  t663 = extract<15:8>(v3368)
  t664 = extract<63:56>(v3471)
  t665 = extract<55:48>(v3471)
  t666 = extract<47:40>(v3471)
  t667 = extract<39:32>(v3471)
  t668 = extract<31:24>(v3471)
  t669 = extract<23:16>(v3471)
  t670 = extract<15:8>(v3471)
  t671 = extract<63:56>(v3518)
  t672 = extract<55:48>(v3518)
  t673 = extract<47:40>(v3518)
  t674 = extract<39:32>(v3518)
  t675 = extract<31:24>(v3518)
  t676 = extract<23:16>(v3518)
  t677 = extract<15:8>(v3518)
  t678 = extract<63:56>(v3531)
  t679 = extract<55:48>(v3531)
  t680 = extract<47:40>(v3531)
  t681 = extract<39:32>(v3531)
  t682 = extract<31:24>(v3531)
  t683 = extract<23:16>(v3531)
  t684 = extract<15:8>(v3531)
  t685 = extract<63:56>(v3544)
  t686 = extract<55:48>(v3544)
  t687 = extract<47:40>(v3544)
  t688 = extract<39:32>(v3544)
  t689 = extract<31:24>(v3544)
  t690 = extract<23:16>(v3544)
  t691 = extract<15:8>(v3544)
  t692 = extract<63:56>(v3557)
  t693 = extract<55:48>(v3557)
  t694 = extract<47:40>(v3557)
  t695 = extract<39:32>(v3557)
  t696 = extract<31:24>(v3557)
  t697 = extract<23:16>(v3557)
  t698 = extract<15:8>(v3557)
  t699 = extract<63:56>(v3570)
  t700 = extract<55:48>(v3570)
  t701 = extract<47:40>(v3570)
  t702 = extract<39:32>(v3570)
  t703 = extract<31:24>(v3570)
  t704 = extract<23:16>(v3570)
  t705 = extract<15:8>(v3570)
  t706 = (v5909 - v5916)
  t707 = ((v5924 == 1) ? 0x1 : 0x0)
  t708 = (v6000 - v6007)
  t709 = ((v6015 == 1) ? 0x1 : 0x0)
  t710 = (v6089 - v6096)
  t711 = extract<63:56>(v6128)
  t712 = extract<55:48>(v6128)
  t713 = extract<47:40>(v6128)
  t714 = extract<39:32>(v6128)
  t715 = extract<31:24>(v6128)
  t716 = extract<23:16>(v6128)
  t717 = extract<15:8>(v6128)
  t718 = extract<63:56>(v6192)
  t719 = extract<55:48>(v6192)
  t720 = extract<47:40>(v6192)
  t721 = extract<39:32>(v6192)
  t722 = extract<31:24>(v6192)
  t723 = extract<23:16>(v6192)
  t724 = extract<15:8>(v6192)
  t725 = extract<63:56>(v6289)
  t726 = extract<55:48>(v6289)
  t727 = extract<47:40>(v6289)
  t728 = extract<39:32>(v6289)
  t729 = extract<31:24>(v6289)
  t730 = extract<23:16>(v6289)
  t731 = extract<15:8>(v6289)
  t732 = ((((v6015 == 1) ? 0x1 : 0x0) & ((v5924 == 1) ? 0x1 : 0x0)) & ((v6104 == 1) ? 0x1 : 0x0))
  t733 = zext<?>(v6321)
  t734 = extract<63:56>(v6579)
  t735 = extract<55:48>(v6579)
  t736 = extract<47:40>(v6579)
  t737 = extract<39:32>(v6579)
  t738 = extract<31:24>(v6579)
  t739 = extract<23:16>(v6579)
  t740 = extract<15:8>(v6579)
  t741 = extract<63:56>(v6698)
  t742 = extract<55:48>(v6698)
  t743 = extract<47:40>(v6698)
  t744 = extract<39:32>(v6698)
  t745 = extract<31:24>(v6698)
  t746 = extract<23:16>(v6698)
  t747 = extract<15:8>(v6698)
  t748 = extract<63:56>(v7014)
  t749 = extract<55:48>(v7014)
  t750 = extract<47:40>(v7014)
  t751 = extract<39:32>(v7014)
  t752 = extract<31:24>(v7014)
  t753 = extract<23:16>(v7014)
  t754 = extract<15:8>(v7014)
  t755 = extract<63:56>(v7087)
  t756 = extract<55:48>(v7087)
  t757 = extract<47:40>(v7087)
  t758 = extract<39:32>(v7087)
  t759 = extract<31:24>(v7087)
  t760 = extract<23:16>(v7087)
  t761 = extract<15:8>(v7087)
  t762 = extract<63:56>(v7258)
  t763 = extract<55:48>(v7258)
  t764 = extract<47:40>(v7258)
  t765 = extract<39:32>(v7258)
  t766 = extract<31:24>(v7258)
  t767 = extract<23:16>(v7258)
  t768 = extract<15:8>(v7258)
  t769 = extract<63:56>(v7277)
  t770 = extract<55:48>(v7277)
  t771 = extract<47:40>(v7277)
  t772 = extract<39:32>(v7277)
  t773 = extract<31:24>(v7277)
  t774 = extract<23:16>(v7277)
  t775 = extract<15:8>(v7277)
  t776 = ((((v5924 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)) & ((v6015 == 1) ? 0x1 : 0x0))
  t777 = zext<?>(v7689)
  t778 = ((((v3153 == 1) ? 0x1 : 0x0) & ((v3321 == 1) ? 0x1 : 0x0)) & ((v3249 == 1) ? 0x1 : 0x0))
  t779 = zext<?>(v7725)
  t780 = ((((v6015 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)) & ((v5924 == 1) ? 0x1 : 0x0))
  t781 = zext<?>(v8130)
  t782 = extract<63:56>(v9175)
  t783 = extract<55:48>(v9175)
  t784 = extract<47:40>(v9175)
  t785 = extract<39:32>(v9175)
  t786 = extract<31:24>(v9175)
  t787 = extract<23:16>(v9175)
  t788 = extract<15:8>(v9175)
  t789 = extract<63:56>(v9473)
  t790 = extract<55:48>(v9473)
  t791 = extract<47:40>(v9473)
  t792 = extract<39:32>(v9473)
  t793 = extract<31:24>(v9473)
  t794 = extract<23:16>(v9473)
  t795 = extract<15:8>(v9473)
  t796 = extract<63:56>(v9856)
  t797 = extract<55:48>(v9856)
  t798 = extract<47:40>(v9856)
  t799 = extract<39:32>(v9856)
  t800 = extract<31:24>(v9856)
  t801 = extract<23:16>(v9856)
  t802 = extract<15:8>(v9856)
  t803 = extract<63:56>(v9869)
  t804 = extract<55:48>(v9869)
  t805 = extract<47:40>(v9869)
  t806 = extract<39:32>(v9869)
  t807 = extract<31:24>(v9869)
  t808 = extract<23:16>(v9869)
  t809 = extract<15:8>(v9869)
  t810 = extract<63:56>(v9895)
  t811 = extract<55:48>(v9895)
  t812 = extract<47:40>(v9895)
  t813 = extract<39:32>(v9895)
  t814 = extract<31:24>(v9895)
  t815 = extract<23:16>(v9895)
  t816 = extract<15:8>(v9895)
  t817 = extract<63:56>(v9908)
  t818 = extract<55:48>(v9908)
  t819 = extract<47:40>(v9908)
  t820 = extract<39:32>(v9908)
  t821 = extract<31:24>(v9908)
  t822 = extract<23:16>(v9908)
  t823 = extract<15:8>(v9908)
  t824 = extract<63:56>(v9921)
  t825 = extract<55:48>(v9921)
  t826 = extract<47:40>(v9921)
  t827 = extract<39:32>(v9921)
  t828 = extract<31:24>(v9921)
  t829 = extract<23:16>(v9921)
  t830 = extract<15:8>(v9921)
  t831 = extract<63:56>(v9934)
  t832 = extract<55:48>(v9934)
  t833 = extract<47:40>(v9934)
  t834 = extract<39:32>(v9934)
  t835 = extract<31:24>(v9934)
  t836 = extract<23:16>(v9934)
  t837 = extract<15:8>(v9934)
  t838 = extract<63:56>(v9947)
  t839 = extract<55:48>(v9947)
  t840 = extract<47:40>(v9947)
  t841 = extract<39:32>(v9947)
  t842 = extract<31:24>(v9947)
  t843 = extract<23:16>(v9947)
  t844 = extract<15:8>(v9947)
  t845 = extract<63:56>(v9973)
  t846 = extract<55:48>(v9973)
  t847 = extract<47:40>(v9973)
  t848 = extract<39:32>(v9973)
  t849 = extract<31:24>(v9973)
  t850 = extract<23:16>(v9973)
  t851 = extract<15:8>(v9973)
  t852 = extract<63:56>(v14066)
  t853 = extract<55:48>(v14066)
  t854 = extract<47:40>(v14066)
  t855 = extract<39:32>(v14066)
  t856 = extract<31:24>(v14066)
  t857 = extract<23:16>(v14066)
  t858 = extract<15:8>(v14066)
  t859 = extract<63:56>(v14375)
  t860 = extract<55:48>(v14375)
  t861 = extract<47:40>(v14375)
  t862 = extract<39:32>(v14375)
  t863 = extract<31:24>(v14375)
  t864 = extract<23:16>(v14375)
  t865 = extract<15:8>(v14375)
  t866 = extract<63:56>(v14557)
  t867 = extract<55:48>(v14557)
  t868 = extract<47:40>(v14557)
  t869 = extract<39:32>(v14557)
  t870 = extract<31:24>(v14557)
  t871 = extract<23:16>(v14557)
  t872 = extract<15:8>(v14557)
  t873 = extract<63:56>(v14735)
  t874 = extract<55:48>(v14735)
  t875 = extract<47:40>(v14735)
  t876 = extract<39:32>(v14735)
  t877 = extract<31:24>(v14735)
  t878 = extract<23:16>(v14735)
  t879 = extract<15:8>(v14735)
  t880 = extract<63:56>(v14460)
  t881 = extract<55:48>(v14460)
  t882 = extract<47:40>(v14460)
  t883 = extract<39:32>(v14460)
  t884 = extract<31:24>(v14460)
  t885 = extract<23:16>(v14460)
  t886 = extract<15:8>(v14460)
  t887 = extract<31:0>(v15330)
  t888 = extract<31:0>(v15351)
  t889 = extract<63:56>(v15464)
  t890 = extract<55:48>(v15464)
  t891 = extract<47:40>(v15464)
  t892 = extract<39:32>(v15464)
  t893 = extract<31:24>(v15464)
  t894 = extract<23:16>(v15464)
  t895 = extract<15:8>(v15464)
  t896 = ((extract<7:0>(v15323) - 0xb6) + 0xb6)
  t897 = extract<63:56>(v15944)
  t898 = extract<55:48>(v15944)
  t899 = extract<47:40>(v15944)
  t900 = extract<39:32>(v15944)
  t901 = extract<31:24>(v15944)
  t902 = extract<23:16>(v15944)
  t903 = extract<15:8>(v15944)
  t904 = extract<63:56>(v16035)
  t905 = extract<55:48>(v16035)
  t906 = extract<47:40>(v16035)
  t907 = extract<39:32>(v16035)
  t908 = extract<31:24>(v16035)
  t909 = extract<23:16>(v16035)
  t910 = extract<15:8>(v16035)
  t911 = extract<63:56>(v16342)
  t912 = extract<55:48>(v16342)
  t913 = extract<47:40>(v16342)
  t914 = extract<39:32>(v16342)
  t915 = extract<31:24>(v16342)
  t916 = extract<23:16>(v16342)
  t917 = extract<15:8>(v16342)
  t918 = extract<63:56>(v16381)
  t919 = extract<55:48>(v16381)
  t920 = extract<47:40>(v16381)
  t921 = extract<39:32>(v16381)
  t922 = extract<31:24>(v16381)
  t923 = extract<23:16>(v16381)
  t924 = extract<15:8>(v16381)
  t925 = extract<63:56>(v16519)
  t926 = extract<55:48>(v16519)
  t927 = extract<47:40>(v16519)
  t928 = extract<39:32>(v16519)
  t929 = extract<31:24>(v16519)
  t930 = extract<23:16>(v16519)
  t931 = extract<15:8>(v16519)
  t932 = extract<7:0>(v17091)
  t933 = extract<31:24>(v17049)
  t934 = extract<23:16>(v17049)
  t935 = extract<15:8>(v17049)
  t936 = extract<31:0>(v17049)
  t937 = extract<15:8>(v17109)
  t938 = extract<7:0>(v17109)
  t939 = extract<15:0>(v17109)
  t940 = extract<31:0>(v17158)
  t941 = extract<31:0>(v17169)
  t942 = extract<31:0>(v17292)
  t943 = extract<31:0>(v17336)
  t944 = extract<31:0>(v17343)
  t945 = extract<63:56>(v17853)
  t946 = extract<55:48>(v17853)
  t947 = extract<47:40>(v17853)
  t948 = extract<39:32>(v17853)
  t949 = extract<31:24>(v17853)
  t950 = extract<23:16>(v17853)
  t951 = extract<15:8>(v17853)
  t952 = extract<63:56>(v18078)
  t953 = extract<55:48>(v18078)
  t954 = extract<47:40>(v18078)
  t955 = extract<39:32>(v18078)
  t956 = extract<31:24>(v18078)
  t957 = extract<23:16>(v18078)
  t958 = extract<15:8>(v18078)
  t959 = extract<63:56>(v18072)
  t960 = extract<55:48>(v18072)
  t961 = extract<47:40>(v18072)
  t962 = extract<39:32>(v18072)
  t963 = extract<31:24>(v18072)
  t964 = extract<23:16>(v18072)
  t965 = extract<15:8>(v18072)
  t966 = (v18267 - v18274)
  t967 = extract<31:0>(v18311)
  t968 = (v18260 - v18320)
  t969 = (v18253 - v18365)
  t970 = ((v18380 == 1) ? 0x1 : 0x0)
  t971 = extract<31:0>(v18352)
  t972 = (((v18335 == 1) ? 0x1 : 0x0) & ((v18380 == 1) ? 0x1 : 0x0))
  t973 = zext<?>(v18411)
  t974 = (v18412 & extract<31:0>(v18311))
  t975 = extract<63:56>(v18416)
  t976 = extract<55:48>(v18416)
  t977 = extract<47:40>(v18416)
  t978 = extract<39:32>(v18416)
  t979 = extract<31:24>(v18415)
  t980 = extract<23:16>(v18415)
  t981 = extract<15:8>(v18415)
  t982 = extract<63:56>(v18440)
  t983 = extract<55:48>(v18440)
  t984 = extract<47:40>(v18440)
  t985 = extract<39:32>(v18440)
  t986 = extract<31:24>(v18440)
  t987 = extract<23:16>(v18440)
  t988 = extract<15:8>(v18440)
  t989 = extract<63:56>(v18478)
  t990 = extract<55:48>(v18478)
  t991 = extract<47:40>(v18478)
  t992 = extract<39:32>(v18478)
  t993 = extract<31:24>(v18478)
  t994 = extract<23:16>(v18478)
  t995 = extract<15:8>(v18478)
  t996 = extract<63:56>(v18491)
  t997 = extract<55:48>(v18491)
  t998 = extract<47:40>(v18491)
  t999 = extract<39:32>(v18491)
  t1000 = extract<31:24>(v18491)
  t1001 = extract<23:16>(v18491)
  t1002 = extract<15:8>(v18491)
  t1003 = extract<63:56>(v18504)
  t1004 = extract<55:48>(v18504)
  t1005 = extract<47:40>(v18504)
  t1006 = extract<39:32>(v18504)
  t1007 = extract<31:24>(v18504)
  t1008 = extract<23:16>(v18504)
  t1009 = extract<15:8>(v18504)
  t1010 = extract<63:56>(v18530)
  t1011 = extract<55:48>(v18530)
  t1012 = extract<47:40>(v18530)
  t1013 = extract<39:32>(v18530)
  t1014 = extract<31:24>(v18530)
  t1015 = extract<23:16>(v18530)
  t1016 = extract<15:8>(v18530)
  t1017 = extract<63:56>(v18543)
  t1018 = extract<55:48>(v18543)
  t1019 = extract<47:40>(v18543)
  t1020 = extract<39:32>(v18543)
  t1021 = extract<31:24>(v18543)
  t1022 = extract<23:16>(v18543)
  t1023 = extract<15:8>(v18543)
  t1024 = extract<63:56>(v18556)
  t1025 = extract<55:48>(v18556)
  t1026 = extract<47:40>(v18556)
  t1027 = extract<39:32>(v18556)
  t1028 = extract<31:24>(v18556)
  t1029 = extract<23:16>(v18556)
  t1030 = extract<15:8>(v18556)
  t1031 = extract<63:56>(v18569)
  t1032 = extract<55:48>(v18569)
  t1033 = extract<47:40>(v18569)
  t1034 = extract<39:32>(v18569)
  t1035 = extract<31:24>(v18569)
  t1036 = extract<23:16>(v18569)
  t1037 = extract<15:8>(v18569)
  t1038 = extract<63:56>(v18714)
  t1039 = extract<55:48>(v18714)
  t1040 = extract<47:40>(v18714)
  t1041 = extract<39:32>(v18714)
  t1042 = extract<31:24>(v18714)
  t1043 = extract<23:16>(v18714)
  t1044 = extract<15:8>(v18714)
  t1045 = extract<63:56>(v18777)
  t1046 = extract<55:48>(v18777)
  t1047 = extract<47:40>(v18777)
  t1048 = extract<39:32>(v18777)
  t1049 = extract<31:24>(v18777)
  t1050 = extract<23:16>(v18777)
  t1051 = extract<15:8>(v18777)
  t1052 = (0x77b3ec72 >> (zext<32>((0xe3 & extract<7:0>(v18777))) & 0x1f))
  t1053 = extract<31:0>((v20266 + v20266))
  t1054 = (extract<7:0>(v20254) & 0x1f)
  t1055 = ((extract<7:0>(v20254) & 0x1f) - ((extract<7:0>(v20254) - extract<7:0>((v20266 + v20266))) & 0x1f))
  t1056 = extract<31:0>(v20675)
  t1057 = (v20704 & 0x3fffff)
  t1058 = extract<31:24>(v20709)
  t1059 = extract<23:16>(v20709)
  t1060 = extract<15:8>(v20709)
  t1061 = extract<31:0>((0x8 + v20675))
  t1062 = (v20726 & 0x3fffff)
  t1063 = extract<31:0>(v20741)
  t1064 = (v20748 & 0x3fffff)
  t1065 = extract<31:24>(v20751)
  t1066 = extract<23:16>(v20751)
  t1067 = extract<15:8>(v20751)
  t1068 = (v20729 - v20709)
  t1069 = (v20778 + zext<?>(v20772))
  t1070 = (v20781 & 0x3fffff)
  t1071 = (v20806 - v20751)
  t1072 = extract<31:0>(v20816)
  t1073 = extract<63:56>(v20816)
  t1074 = extract<55:48>(v20816)
  t1075 = extract<47:40>(v20816)
  t1076 = extract<39:32>(v20816)
  t1077 = extract<31:24>(v20816)
  t1078 = extract<23:16>(v20816)
  t1079 = extract<15:8>(v20816)
  t1080 = (v20831 + zext<?>(v20825))
  t1081 = extract<31:0>((0xc + v20739))
  t1082 = (v20925 & 0x3fffff)
  t1083 = (v20928 - 0xc)
  t1084 = extract<31:0>((v20951 + v20741))
  t1085 = extract<63:56>(v20741)
  t1086 = extract<55:48>(v20741)
  t1087 = extract<47:40>(v20741)
  t1088 = extract<39:32>(v20741)
  t1089 = extract<31:24>(v20741)
  t1090 = extract<23:16>(v20741)
  t1091 = extract<15:8>(v20741)
  t1092 = (v20953 & 0x3fffff)
  t1093 = (extract<31:0>(v20999) & extract<31:0>(v20951))
  t1094 = (v21001 + extract<31:0>(v20816))
  t1095 = concat(v15107, v15108, v15109, v20396)
  t1096 = (v21053 & v21050)
  t1097 = extract<31:0>((v21054 + v21051))
  t1098 = extract<63:56>(v21054)
  t1099 = extract<55:48>(v21054)
  t1100 = extract<47:40>(v21054)
  t1101 = extract<39:32>(v21054)
  t1102 = (v21066 - v21058)
  t1103 = (v21086 - v21058)
  t1104 = (v21095 & 0xb340)
  t1105 = (v21095 + 0xb340)
  t1106 = (v21053 >> 0x12)
  t1107 = extract<63:56>(v21069)
  t1108 = extract<55:48>(v21069)
  t1109 = extract<47:40>(v21069)
  t1110 = extract<39:32>(v21069)
  t1111 = (v21050 >> 0x12)
  t1112 = (v21150 + v21129)
  t1113 = (v21058 >> 0x11)
  t1114 = (v21158 - v21167)
  t1115 = (v21050 & 0x3ffff)
  t1116 = (v21066 & 0x3ffff)
  t1117 = (v21095 & 0x3ffff)
  t1118 = (v21108 + v21108)
  t1119 = (v21118 & 0x3ffff)
  t1120 = -(v21242)
  t1121 = (v21224 - v21216)
  t1122 = (v21224 - v21234)
  t1123 = extract<31:0>((v21096 + v21262))
  t1124 = (v21302 + 0xb340)
  t1125 = extract<31:0>(v21294)
  t1126 = (v21314 & 0x10d6)
  t1127 = (v21305 & 0x3ffff)
  t1128 = extract<63:56>(v21326)
  t1129 = extract<55:48>(v21326)
  t1130 = extract<47:40>(v21326)
  t1131 = extract<39:32>(v21326)
  t1132 = extract<31:24>(v21325)
  t1133 = extract<23:16>(v21325)
  t1134 = extract<15:8>(v21325)
  t1135 = (v21325 - v21251)
  t1136 = (v21251 - v21234)
  t1137 = extract<31:0>((v21359 + (v21318 * 0x2)))
  t1138 = (extract<31:0>(v21372) - v21369)
  t1139 = (v21380 << 0x12)
  t1140 = extract<63:56>(v21390)
  t1141 = extract<55:48>(v21390)
  t1142 = extract<47:40>(v21390)
  t1143 = extract<39:32>(v21390)
  t1144 = extract<31:24>(v21389)
  t1145 = extract<23:16>(v21389)
  t1146 = extract<15:8>(v21389)
  t1147 = extract<31:0>((0x10 + v20739))
  t1148 = (v21408 & 0x3fffff)
  t1149 = (v21413 - v20709)
  t1150 = extract<31:0>(v20956)
  t1151 = (v21429 + zext<?>(v21423))
  t1152 = (v21432 & 0x3fffff)
  t1153 = (v21457 - v20751)
  t1154 = (extract<31:0>(v21473) + zext<?>(v21467))
  t1155 = extract<31:0>(v20739)
  t1156 = (v21521 >> 0x2)
  t1157 = (v21524 & 0x7ff)
  t1158 = (v21542 >> 0xd)
  t1159 = (v21545 & 0x7ff)
  t1160 = (v21553 * 0x439)
  t1161 = extract<63:56>(v21562)
  t1162 = extract<55:48>(v21562)
  t1163 = extract<47:40>(v21562)
  t1164 = extract<39:32>(v21562)
  t1165 = extract<31:24>(v21561)
  t1166 = extract<23:16>(v21561)
  t1167 = extract<15:8>(v21561)
  t1168 = (v21561 << 0xb)
  t1169 = extract<63:56>(v21578)
  t1170 = extract<55:48>(v21578)
  t1171 = extract<47:40>(v21578)
  t1172 = extract<39:32>(v21578)
  t1173 = extract<31:24>(v21577)
  t1174 = extract<23:16>(v21577)
  t1175 = extract<15:8>(v21577)
  t1176 = (v21534 * 0x1b6)
  t1177 = (v21598 << 0xb)
  t1178 = extract<63:56>(v21606)
  t1179 = extract<55:48>(v21606)
  t1180 = extract<47:40>(v21606)
  t1181 = extract<39:32>(v21606)
  t1182 = extract<31:24>(v21605)
  t1183 = extract<23:16>(v21605)
  t1184 = extract<15:8>(v21605)
  t1185 = (v21534 * 0x439)
  t1186 = extract<31:0>((v21606 + v21625))
  t1187 = extract<63:56>(v21625)
  t1188 = extract<55:48>(v21625)
  t1189 = extract<47:40>(v21625)
  t1190 = extract<39:32>(v21625)
  t1191 = extract<31:24>(v21624)
  t1192 = extract<23:16>(v21624)
  t1193 = extract<15:8>(v21624)
  t1194 = (v21629 + v21577)
  t1195 = extract<63:56>(v21646)
  t1196 = extract<55:48>(v21646)
  t1197 = extract<47:40>(v21646)
  t1198 = extract<39:32>(v21646)
  t1199 = extract<31:24>(v21645)
  t1200 = extract<23:16>(v21645)
  t1201 = extract<15:8>(v21645)
  t1202 = (v21518 & v21645)
  t1203 = (v21667 + v21667)
  t1204 = extract<31:0>((v21665 + v21646))
  t1205 = (v21684 - v21675)
  t1206 = (v21518 & 0x3ffff)
  t1207 = (v21629 & 0x3fffff)
  t1208 = (v21645 & 0x3fffff)
  t1209 = (v21684 & 0x3ffff)
  t1210 = (v21689 & 0x1db44)
  t1211 = (v21757 + v21757)
  t1212 = -(v21765)
  t1213 = extract<31:0>((v21775 + v21690))
  t1214 = (v21783 + 0x3db44)
  t1215 = extract<63:56>(v21787)
  t1216 = extract<55:48>(v21787)
  t1217 = extract<47:40>(v21787)
  t1218 = extract<39:32>(v21787)
  t1219 = extract<31:24>(v21786)
  t1220 = extract<23:16>(v21786)
  t1221 = extract<15:8>(v21786)
  t1222 = (v21689 & 0x3ffff)
  t1223 = (v21689 + 0x3db44)
  t1224 = (v21816 & 0x3ffff)
  t1225 = extract<63:56>(v21715)
  t1226 = extract<55:48>(v21715)
  t1227 = extract<47:40>(v21715)
  t1228 = extract<39:32>(v21715)
  t1229 = (v21518 >> 0x12)
  t1230 = (v21745 - v21719)
  t1231 = (v21534 * 0x1ea)
  t1232 = (v21553 * 0x1b6)
  t1233 = (v21877 + v21872)
  t1234 = (v21737 >> 0x12)
  t1235 = (v21598 >> 0xb)
  t1236 = (extract<31:0>(v21911) & 0x3ff)
  t1237 = (v21920 * 0x439)
  t1238 = (v21561 >> 0xb)
  t1239 = (v21624 - v21729)
  t1240 = (v21928 + v21882)
  t1241 = (v21935 + v21901)
  t1242 = (v21969 + v21960)
  t1243 = extract<63:56>(v21738)
  t1244 = extract<55:48>(v21738)
  t1245 = extract<47:40>(v21738)
  t1246 = extract<39:32>(v21738)
  t1247 = extract<31:24>(v21737)
  t1248 = extract<23:16>(v21737)
  t1249 = extract<15:8>(v21737)
  t1250 = (v21737 - v21729)
  t1251 = ((v21978 + extract<31:0>(v21958)) + zext<?>(v22000))
  t1252 = extract<63:56>(v22007)
  t1253 = extract<55:48>(v22007)
  t1254 = extract<47:40>(v22007)
  t1255 = extract<39:32>(v22007)
  t1256 = extract<31:24>(v22006)
  t1257 = extract<23:16>(v22006)
  t1258 = extract<15:8>(v22006)
  t1259 = (v22006 << 0x4)
  t1260 = (v22028 | v21893)
  t1261 = (v21737 >> 0x11)
  t1262 = (v22006 << 0x5)
  t1263 = (v22056 | v22046)
  t1264 = (v21518 >> 0x11)
  t1265 = (v22064 & v22074)
  t1266 = (extract<31:0>(v21864) - v22082)
  t1267 = (v22090 + v22036)
  t1268 = (v21808 >> 0x11)
  t1269 = (v21745 - v21808)
  t1270 = extract<31:0>((v22111 + (v22126 * 0x2)))
  t1271 = (v22134 & 0xe4d)
  t1272 = (v21786 & 0x3ffff)
  t1273 = extract<63:56>(v22150)
  t1274 = extract<55:48>(v22150)
  t1275 = extract<47:40>(v22150)
  t1276 = extract<39:32>(v22150)
  t1277 = extract<31:24>(v22149)
  t1278 = extract<23:16>(v22149)
  t1279 = extract<15:8>(v22149)
  t1280 = (v21825 - v22149)
  t1281 = (v21825 - v21808)
  t1282 = (extract<31:0>(v22192) - extract<31:0>(v22176))
  t1283 = (v22200 << 0x12)
  t1284 = extract<63:56>(v22210)
  t1285 = extract<55:48>(v22210)
  t1286 = extract<47:40>(v22210)
  t1287 = extract<39:32>(v22210)
  t1288 = extract<31:24>(v22209)
  t1289 = extract<23:16>(v22209)
  t1290 = extract<15:8>(v22209)
  t1291 = extract<31:0>((0x14 + v22228))
  t1292 = (v22230 & 0x3fffff)
  t1293 = (v22235 - 0x14)
  t1294 = extract<31:0>((v22258 + v22260))
  t1295 = (v22262 & 0x3fffff)
  t1296 = (extract<31:0>(v22295) & extract<31:0>(v22258))
  t1297 = (v22297 + extract<31:0>(v22305))
  t1298 = (v22359 & v22354)
  t1299 = (v22354 + v22359)
  t1300 = extract<63:56>(v22360)
  t1301 = extract<55:48>(v22360)
  t1302 = extract<47:40>(v22360)
  t1303 = extract<39:32>(v22360)
  t1304 = extract<63:56>(v22364)
  t1305 = extract<55:48>(v22364)
  t1306 = extract<47:40>(v22364)
  t1307 = extract<39:32>(v22364)
  t1308 = (v22374 - v22366)
  t1309 = (v22411 - v22366)
  t1310 = (v22420 & 0x113b1)
  t1311 = (v22420 + 0x113b1)
  t1312 = (v22359 & 0x3ffff)
  t1313 = (v22374 & 0x3ffff)
  t1314 = (v22420 & 0x3ffff)
  t1315 = (v22433 + v22433)
  t1316 = (v22443 & 0x3ffff)
  t1317 = -(v22499)
  t1318 = (v22359 >> 0x12)
  t1319 = (v22354 >> 0x12)
  t1320 = (v22366 >> 0x11)
  t1321 = (v22481 - v22491)
  t1322 = (v22481 - v22473)
  t1323 = extract<31:0>((0x113b1 + (v22421 + v22517)))
  t1324 = (extract<31:0>(v22576) - extract<31:0>(v22557))
  t1325 = (v22584 & 0x16ad)
  t1326 = (v22573 & 0x3ffff)
  t1327 = extract<63:56>(v22604)
  t1328 = extract<55:48>(v22604)
  t1329 = extract<47:40>(v22604)
  t1330 = extract<39:32>(v22604)
  t1331 = extract<31:24>(v22603)
  t1332 = extract<23:16>(v22603)
  t1333 = extract<15:8>(v22603)
  t1334 = (v22603 - v22508)
  t1335 = (v22508 - v22491)
  t1336 = extract<31:0>((v22637 + (v22596 * 0x2)))
  t1337 = (extract<31:0>(v22650) - v22647)
  t1338 = (v22658 << 0x12)
  t1339 = extract<63:56>(v22668)
  t1340 = extract<55:48>(v22668)
  t1341 = extract<47:40>(v22668)
  t1342 = extract<39:32>(v22668)
  t1343 = extract<31:24>(v22667)
  t1344 = extract<23:16>(v22667)
  t1345 = extract<15:8>(v22667)
  t1346 = extract<31:0>((0x18 + v22228))
  t1347 = (v22686 & 0x3fffff)
  t1348 = (v22691 - v20709)
  t1349 = extract<31:0>(v22260)
  t1350 = (v22707 + zext<?>(v22701))
  t1351 = (v22710 & 0x3fffff)
  t1352 = (v22735 - v20751)
  t1353 = extract<31:0>(v22305)
  t1354 = (v22751 + zext<?>(v22745))
  t1355 = extract<63:56>(v22802)
  t1356 = extract<55:48>(v22802)
  t1357 = extract<47:40>(v22802)
  t1358 = extract<39:32>(v22802)
  t1359 = (v22801 & 0x3ffff)
  t1360 = (v22801 & 0x13f78)
  t1361 = (v23040 + v23040)
  t1362 = (v22801 + 0x13f78)
  t1363 = (v23059 & 0x3ffff)
  t1364 = -(v23048)
  t1365 = (v22801 >> 0x12)
  t1366 = extract<31:0>((0x13f78 + (v22956 + v23079)))
  t1367 = (v22801 >> 0x11)
  t1368 = (v23119 & 0x3ffff)
  t1369 = extract<63:56>(v23331)
  t1370 = extract<55:48>(v23331)
  t1371 = extract<47:40>(v23331)
  t1372 = extract<39:32>(v23331)
  t1373 = extract<31:24>(v23330)
  t1374 = extract<23:16>(v23330)
  t1375 = extract<15:8>(v23330)
  t1376 = (v23330 - v23070)
  t1377 = extract<31:0>(v23122)
  t1378 = (v23366 & 0x1422)
  t1379 = (v23070 - 0x13f78)
  t1380 = extract<31:0>((v23364 + (v23378 * 0x2)))
  t1381 = (extract<31:0>(v23395) - v23403)
  t1382 = (extract<31:0>(v23415) + 0x1c)
  t1383 = (v23406 << 0x12)
  t1384 = extract<63:56>(v23427)
  t1385 = extract<55:48>(v23427)
  t1386 = extract<47:40>(v23427)
  t1387 = extract<39:32>(v23427)
  t1388 = extract<31:24>(v23426)
  t1389 = extract<23:16>(v23426)
  t1390 = extract<15:8>(v23426)
  t1391 = (v23417 & 0x3fffff)
  t1392 = (v23447 - v20709)
  t1393 = (extract<31:0>(v23463) + zext<?>(v23457))
  t1394 = (v23465 & 0x3fffff)
  t1395 = (v23490 - v20751)
  t1396 = (extract<31:0>(v23506) + zext<?>(v23500))
  t1397 = extract<63:56>(v23682)
  t1398 = extract<55:48>(v23682)
  t1399 = extract<47:40>(v23682)
  t1400 = extract<39:32>(v23682)
  t1401 = extract<31:24>(v23682)
  t1402 = extract<23:16>(v23682)
  t1403 = extract<15:8>(v23682)
  t1404 = extract<63:56>(v23842)
  t1405 = extract<55:48>(v23842)
  t1406 = extract<47:40>(v23842)
  t1407 = extract<39:32>(v23842)
  t1408 = extract<31:24>(v23842)
  t1409 = extract<23:16>(v23842)
  t1410 = extract<15:8>(v23842)
  t1411 = ((v23847 == 1) ? 0x1 : 0x0)
  t1412 = extract<63:56>(v23926)
  t1413 = extract<55:48>(v23926)
  t1414 = extract<47:40>(v23926)
  t1415 = extract<39:32>(v23926)
  t1416 = extract<31:24>(v23926)
  t1417 = extract<23:16>(v23926)
  t1418 = extract<15:8>(v23926)
  t1419 = ((v23931 == 1) ? 0x1 : 0x0)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18134d923: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e74c1d: mov rbp, rsp
    rbp = v2809;

    // 0x180e74c27: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180e74c2c: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x180e74c64: mov rdi, rdx
    rdi = v2875;

    // 0x180e74c67: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180e74c98: mov rax, rdi
    rax = v2877;

    // 0x180e74ca5: add r11, rsi
    r11 = v2948;

    // 0x180e74cb2: mov rdi, r14
    rdi = v2831;

    // 0x180e74cb5: xor rdi, rsi
    rdi = t1;

    // 0x180e74cb8: imul rdi, rsi
    rdi = t2;

    // 0x180e74cbc: mov rcx, rdi
    rcx = v2975;

    // 0x180e74cbf: shr rcx, 0x3c
    rcx = t3;

    // 0x180e74cc3: mov r8, rdi
    r8 = v2975;

    // 0x180e74cc6: shr r8, 0x20
    r8 = t4;

    // 0x180e74cca: shr r8, cl
    r8 = t5;

    // 0x180e74ccd: xor r8, rdi
    r8 = t6;

    // 0x180e74cda: mov r9, r14
    r9 = v2831;

    // 0x180e74cdd: xor r9, rdi
    r9 = t7;

    // 0x180e74ce0: imul r9, rdi
    r9 = t8;

    // 0x180e74ce4: mov rcx, r9
    rcx = v3022;

    // 0x180e74ce7: shr rcx, 0x3c
    rcx = t9;

    // 0x180e74ceb: mov r10, r9
    r10 = v3022;

    // 0x180e74cee: shr r10, 0x20
    r10 = t10;

    // 0x180e74cf2: shr r10, cl
    r10 = t11;

    // 0x180e74cf5: imul r8, rsi
    r8 = t12;

    // 0x180e74cf9: xor r10, r9
    r10 = t13;

    // 0x180e74cfc: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x180e74d0b: imul r10, rdi
    r10 = t14;

    // 0x180e74d23: add rsi, qword ptr [r12 + 0x120]
    rsi = t15;

    // 0x180e74d30: mov r15, rcx
    r15 = v3107;

    // 0x180e74d3a: xor r8, r10
    r8 = t16;

    // 0x180e74d3d: mov rax, r10
    rax = v3075;

    // 0x180e74d4d: sete dl
    rdx = t17;

    // 0x180e74d5d: mov r9, r14
    r9 = v2831;

    // 0x180e74d64: xor r9, r8
    r9 = t18;

    // 0x180e74d67: imul r9, r8
    r9 = t19;

    // 0x180e74d6b: mov rcx, r9
    rcx = v3183;

    // 0x180e74d6e: shr rcx, 0x3c
    rcx = t20;

    // 0x180e74d72: mov r10, r9
    r10 = v3183;

    // 0x180e74d75: shr r10, 0x20
    r10 = t21;

    // 0x180e74d79: shr r10, cl
    r10 = t22;

    // 0x180e74d7c: xor r10, r9
    r10 = t23;

    // 0x180e74d7f: imul r10, r8
    r10 = t24;

    // 0x180e74d83: xor r10, rax
    r10 = t25;

    // 0x180e74d97: sete bl
    rbx = t26;

    // 0x180e74da7: xor r14, r8
    r14 = t27;

    // 0x180e74daa: imul r14, r8
    r14 = t28;

    // 0x180e74dae: mov rcx, r14
    rcx = v3266;

    // 0x180e74db1: shr rcx, 0x3c
    rcx = t29;

    // 0x180e74db5: mov r10, r14
    r10 = v3266;

    // 0x180e74db8: shr r10, 0x20
    r10 = t30;

    // 0x180e74dbc: shr r10, cl
    r10 = t31;

    // 0x180e74dbf: xor r10, r14
    r10 = t32;

    // 0x180e74dc2: imul r10, r8
    r10 = t33;

    // 0x180e74dc6: xor r10, rax
    r10 = t34;

    // 0x180e74ddb: sete r8b
    r8 = t35;

    // 0x180e74de6: and bl, dl
    rbx = t36;

    // 0x180e74de8: and bl, r8b
    rbx = t37;

    // 0x180e74df3: movzx edi, bl
    rdi = t38;

    // 0x180e74dfc: mov edx, edi
    rdx = t38;

    // 0x180e74e0d: or rax, rdx
    rax = v3400;

    // 0x180e74e1e: imul rcx, rax
    rcx = v3425;

    // 0x180e74e36: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e74e50: add rax, qword ptr [r12 + 0x78]
    rax = t39;

    // 0x180e74e69: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e74e74: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e74e80: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e74e8f: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e74e9e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180e74ead: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180e74eb9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e74ee6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180e74ef5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x180e74f24: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2894;

    // 0x180e74f38: mov r13, qword ptr [rbp - 0x90]
    r13 = v2877;

    // 0x180e74f4a: add rax, rdi
    rax = v3698;

    // 0x180e74f61: or rax, rdx
    rax = v3650;

    // 0x180e74f6e: mov r8, rax
    r8 = v3727;

    // 0x180e74f71: mov rdx, rax
    rdx = v3727;

    // 0x180e74f74: xor r8, rdi
    r8 = v3734;

    // 0x180e74f7b: mov rcx, r8
    rcx = v3747;

    // 0x180e74f82: mov rax, r8
    rax = v3747;

    // 0x180e74f9d: mov r8, rdx
    r8 = v3738;

    // 0x180e74fa0: mov r9, rdx
    r9 = v3738;

    // 0x180e74fa3: xor r8, rdi
    r8 = v3787;

    // 0x180e74faa: mov rcx, r8
    rcx = v3800;

    // 0x180e74fb1: mov rdx, r8
    rdx = v3800;

    // 0x180e74fcc: sub r8, rsi
    r8 = t40;

    // 0x180e74fd2: mov r11, rdx
    r11 = v3836;

    // 0x180e74fef: mov rdx, r9
    rdx = v3791;

    // 0x180e74ff6: xor r9, rdi
    r9 = v3871;

    // 0x180e74ffd: mov rcx, r9
    rcx = v3893;

    // 0x180e75004: mov r10, r9
    r10 = v3893;

    // 0x180e75029: sete bl
    rbx = t41;

    // 0x180e75036: mov r9, rdx
    r9 = v3873;

    // 0x180e75039: xor r9, rdi
    r9 = v3963;

    // 0x180e75040: mov rcx, r9
    rcx = v3974;

    // 0x180e75047: mov r10, r9
    r10 = v3974;

    // 0x180e75058: and bl, al
    rbx = t41;

    // 0x180e7507c: lea rdi, [r8 + r15]
    rdi = t42;

    // 0x180e75087: add r8, rax
    r8 = t43;

    // 0x180e75094: add rdx, rsi
    rdx = t44;

    // 0x180e750a6: mov rcx, r12
    rcx = v4089;

    // 0x180e750b0: imul rcx, rdi
    rcx = v4056;

    // 0x180e750b4: mov rsi, r8
    rsi = v4060;

    // 0x180e750b7: sub rsi, rcx
    rsi = t45;

    // 0x180e750be: add rcx, rdx
    rcx = t46;

    // 0x180e750cf: mov r9, rcx
    r9 = v4135;

    // 0x180e750d2: mov r10, rcx
    r10 = v4135;

    // 0x180e750d5: xor r9, rsi
    r9 = v4137;

    // 0x180e750dc: mov rcx, r9
    rcx = v4150;

    // 0x180e750e3: mov rax, r9
    rax = v4150;

    // 0x180e750fe: mov r9, r10
    r9 = v4141;

    // 0x180e75101: mov r14, r10
    r14 = v4141;

    // 0x180e75104: xor r9, rsi
    r9 = v4190;

    // 0x180e7510b: mov rcx, r9
    rcx = v4203;

    // 0x180e75112: mov r11, r9
    r11 = v4203;

    // 0x180e75126: mov rbx, rax
    rbx = v4186;

    // 0x180e75146: mov r10, r9
    r10 = v4285;

    // 0x180e7515a: mov r9, r14
    r9 = v4194;

    // 0x180e7515d: mov rax, r14
    rax = v4194;

    // 0x180e75164: xor r9, rsi
    r9 = v4300;

    // 0x180e7516b: mov rcx, r9
    rcx = v4324;

    // 0x180e75172: mov r11, r9
    r11 = v4324;

    // 0x180e751a0: mov r14, rsi
    r14 = v4399;

    // 0x180e751b8: xor rax, rsi
    rax = v4418;

    // 0x180e751bf: mov rcx, rax
    rcx = v4427;

    // 0x180e751c6: mov r11, rax
    r11 = v4427;

    // 0x180e7520c: or r9, rsi
    r9 = v4495;

    // 0x180e75216: mov rcx, r12
    rcx = v4089;

    // 0x180e75219: or rcx, r9
    rcx = v4543;

    // 0x180e7521c: imul rdi, rcx
    rdi = v4056;

    // 0x180e75220: sub r8, rdi
    r8 = t47;

    // 0x180e75223: add rdi, rdx
    rdi = t48;

    // 0x180e75226: mov r9, r13
    r9 = v3692;

    // 0x180e7522d: mov r13, qword ptr [rbp - 0x98]
    r13 = v2833;

    // 0x180e7524e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2879;

    // 0x180e75269: imul rsi, rcx
    rsi = v4630;

    // 0x180e7526d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2894;

    // 0x180e75281: add r11, rdx
    r11 = v4662;

    // 0x180e75305: imul rsi, rcx
    rsi = v4816;

    // 0x180e75319: add rax, rdx
    rax = v4846;

    // 0x180e7534c: imul rbx, rcx
    rbx = v4915;

    // 0x180e7536d: imul r15, rcx
    r15 = v4940;

    // 0x180e7538a: mov r8, qword ptr [rbp - 0x40]
    r8 = v3650;

    // 0x180e7538e: mov rsi, r8
    rsi = v4994;

    // 0x180e75391: xor rsi, rax
    rsi = v4992;

    // 0x180e75398: mov rcx, rsi
    rcx = v5005;

    // 0x180e7539f: mov r15, rsi
    r15 = v5005;

    // 0x180e753ad: add r14, rdx
    r14 = v4984;

    // 0x180e753c1: mov rax, r8
    rax = v4994;

    // 0x180e753c4: xor rax, r10
    rax = v5057;

    // 0x180e753cb: mov rcx, rax
    rcx = v5068;

    // 0x180e753d2: mov rdx, rax
    rdx = v5068;

    // 0x180e753d9: shr rdx, cl
    rdx = v5083;

    // 0x180e753e6: mov r13, r8
    r13 = v4994;

    // 0x180e753e9: xor r13, rsi
    r13 = v5097;

    // 0x180e753f0: mov rcx, r13
    rcx = v5108;

    // 0x180e753f7: mov r12, r13
    r12 = v5108;

    // 0x180e75457: mov r12, r8
    r12 = v4994;

    // 0x180e7545a: xor r12, r10
    r12 = v5243;

    // 0x180e75461: mov rcx, r12
    rcx = v5254;

    // 0x180e75468: mov r13, r12
    r13 = v5254;

    // 0x180e754b5: xor r8, rax
    r8 = v5355;

    // 0x180e754bc: mov rcx, r8
    rcx = v5364;

    // 0x180e754c3: mov r10, r8
    r10 = v5364;

    // 0x180e754f0: movsd xmm1, qword ptr [rbp - 0xf0]
    zmm1 = 0x0;

    // 0x180e754f8: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x180e75518: mov r8, qword ptr [rbp - 0x60]
    r8 = v4194;

    // 0x180e7551c: xor r8, rax
    r8 = v5465;

    // 0x180e75523: mov rcx, r8
    rcx = v5476;

    // 0x180e7552a: mov rdx, r8
    rdx = v5476;

    // 0x180e7556a: mov rcx, rdx
    rcx = v5556;

    // 0x180e7556d: sub rcx, rsi
    rcx = v5598;

    // 0x180e75587: mov r8, qword ptr [rbp - 0x38]
    r8 = v3791;

    // 0x180e7558b: xor r8, rdx
    r8 = v5618;

    // 0x180e75592: mov rcx, r8
    rcx = v5629;

    // 0x180e75599: mov rdi, r8
    rdi = v5629;

    // 0x180e755a0: shr rdi, cl
    rdi = v5644;

    // 0x180e755c8: imul rax, rcx
    rax = v5610;

    // 0x180e755cc: add rax, rsi
    rax = v5723;

    // 0x180e755cf: mov rcx, rdi
    rcx = v5669;

    // 0x180e755ec: mov r9, qword ptr [rbp - 0x58]
    r9 = v3570;

    // 0x180e755f0: mov r8, r9
    r8 = v5757;

    // 0x180e755f3: xor r8, rdi
    r8 = t49;

    // 0x180e755f6: imul r8, rdi
    r8 = t50;

    // 0x180e755fa: mov rcx, r8
    rcx = v5768;

    // 0x180e755fd: shr rcx, 0x3c
    rcx = t51;

    // 0x180e75601: mov rsi, r8
    rsi = v5768;

    // 0x180e75604: shr rsi, 0x20
    rsi = t52;

    // 0x180e75608: shr rsi, cl
    rsi = t53;

    // 0x180e7560b: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v5747;

    // 0x180e75616: xor rsi, r8
    rsi = t54;

    // 0x180e75619: imul rsi, rdi
    rsi = t55;

    // 0x180e75627: mov rdi, r9
    rdi = v5757;

    // 0x180e7562a: xor rdi, rax
    rdi = t56;

    // 0x180e7562d: imul rdi, rax
    rdi = t57;

    // 0x180e75631: mov rcx, rdi
    rcx = v5831;

    // 0x180e75634: shr rcx, 0x3c
    rcx = t58;

    // 0x180e75638: mov r8, rdi
    r8 = v5831;

    // 0x180e7563b: shr r8, 0x20
    r8 = t59;

    // 0x180e7563f: shr r8, cl
    r8 = t60;

    // 0x180e75642: xor r8, rdi
    r8 = t61;

    // 0x180e75645: imul r8, rax
    r8 = t62;

    // 0x180e75649: mov r12, qword ptr [rbp - 0x98]
    r12 = v2833;

    // 0x180e75653: mov r15, qword ptr [rbp - 0x90]
    r15 = v2877;

    // 0x180e7566b: sub rax, rdx
    rax = v5895;

    // 0x180e75672: xor r8, rsi
    r8 = t63;

    // 0x180e75682: sete r13b
    r13 = t64;

    // 0x180e75694: mov r8, r9
    r8 = v5757;

    // 0x180e75697: xor r8, rdi
    r8 = t65;

    // 0x180e7569a: imul r8, rdi
    r8 = t66;

    // 0x180e7569e: mov rcx, r8
    rcx = v5943;

    // 0x180e756a1: shr rcx, 0x3c
    rcx = t67;

    // 0x180e756a5: mov r10, r8
    r10 = v5943;

    // 0x180e756a8: shr r10, 0x20
    r10 = t68;

    // 0x180e756ac: shr r10, cl
    r10 = t69;

    // 0x180e756b9: mov r11, qword ptr [rbp - 0x50]
    r11 = v4858;

    // 0x180e756bd: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4896;

    // 0x180e756c8: xor r10, r8
    r10 = t70;

    // 0x180e756cb: imul r10, rdi
    r10 = t71;

    // 0x180e756cf: xor r10, rsi
    r10 = t72;

    // 0x180e756df: sete bl
    rbx = t73;

    // 0x180e756ef: mov r8, r9
    r8 = v5757;

    // 0x180e756f2: xor r8, rdi
    r8 = t74;

    // 0x180e756f5: imul r8, rdi
    r8 = t75;

    // 0x180e756f9: mov rcx, r8
    rcx = v6034;

    // 0x180e756fc: shr rcx, 0x3c
    rcx = t76;

    // 0x180e75700: mov r10, r8
    r10 = v6034;

    // 0x180e75703: shr r10, 0x20
    r10 = t77;

    // 0x180e75707: shr r10, cl
    r10 = t78;

    // 0x180e75714: mov r11, qword ptr [rbp - 0x20]
    r11 = v4778;

    // 0x180e7571c: xor r10, r8
    r10 = t79;

    // 0x180e7571f: imul r10, rdi
    r10 = t80;

    // 0x180e75723: xor r10, rsi
    r10 = t81;

    // 0x180e75733: sete r11b
    r11 = t82;

    // 0x180e75745: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6112;

    // 0x180e75757: imul rdi, r9
    rdi = v5757;

    // 0x180e75769: xor r9, r10
    r9 = t83;

    // 0x180e7576c: imul r9, r10
    r9 = t84;

    // 0x180e75770: mov rcx, r9
    rcx = v6152;

    // 0x180e75773: shr rcx, 0x3c
    rcx = t85;

    // 0x180e75777: mov rdi, r9
    rdi = v6152;

    // 0x180e7577a: shr rdi, 0x20
    rdi = t86;

    // 0x180e7577e: shr rdi, cl
    rdi = t87;

    // 0x180e75781: xor rdi, r9
    rdi = t88;

    // 0x180e75784: imul rdi, r10
    rdi = t89;

    // 0x180e75788: xor rdi, rsi
    rdi = t90;

    // 0x180e7578f: mov rcx, rdi
    rcx = v6192;

    // 0x180e75792: sub rcx, rdx
    rcx = v6210;

    // 0x180e75795: sub rcx, rax
    rcx = v6212;

    // 0x180e757a2: add rsi, rcx
    rsi = t91;

    // 0x180e757af: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x180e757b3: xor rdi, r10
    rdi = t92;

    // 0x180e757b6: imul rdi, r10
    rdi = t93;

    // 0x180e757ba: mov rcx, rdi
    rcx = v6249;

    // 0x180e757bd: shr rcx, 0x3c
    rcx = t94;

    // 0x180e757c1: mov r8, rdi
    r8 = v6249;

    // 0x180e757c4: shr r8, 0x20
    r8 = t95;

    // 0x180e757c8: shr r8, cl
    r8 = t96;

    // 0x180e757cb: xor r8, rdi
    r8 = t97;

    // 0x180e757ce: imul r8, r10
    r8 = t98;

    // 0x180e757d2: xor r8, qword ptr [rbp - 0x70]
    r8 = t99;

    // 0x180e757da: and bl, r13b
    rbx = t100;

    // 0x180e757dd: and bl, r11b
    rbx = t101;

    // 0x180e757e0: movzx ebx, bl
    rbx = t102;

    // 0x180e757ee: add rcx, rdx
    rcx = v5801;

    // 0x180e757f1: mov r11, r8
    r11 = v6289;

    // 0x180e757f4: sub r11, rdx
    r11 = v6346;

    // 0x180e757f7: sub r11, rax
    r11 = v6348;

    // 0x180e757fa: sub r11, rsi
    r11 = v6356;

    // 0x180e75807: sub rax, rcx
    rax = v6372;

    // 0x180e7580a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3354;

    // 0x180e75812: sub r11, rax
    r11 = v6364;

    // 0x180e7581f: add rdx, r11
    rdx = t103;

    // 0x180e75822: add rcx, qword ptr [rbp - 0xc0]
    rcx = v3505;

    // 0x180e75829: add rcx, rax
    rcx = v6406;

    // 0x180e75839: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3380;

    // 0x180e75844: add rax, rdx
    rax = v6424;

    // 0x180e75847: mov r15, rax
    r15 = v6438;

    // 0x180e75858: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3518;

    // 0x180e7585f: imul rax, rdx
    rax = t104;

    // 0x180e7586d: add rdx, rcx
    rdx = t105;

    // 0x180e75870: mov r8, qword ptr [rbp - 0x30]
    r8 = v5877;

    // 0x180e75874: mov rsi, r8
    rsi = v6477;

    // 0x180e75877: or rsi, rbx
    rsi = v6325;

    // 0x180e7587a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4495;

    // 0x180e75881: or rsi, r9
    rsi = v6488;

    // 0x180e75884: mov r14, qword ptr [rbp - 0x120]
    r14 = v4508;

    // 0x180e7588b: or rsi, r14
    rsi = v6497;

    // 0x180e7588e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4089;

    // 0x180e75895: or rsi, r11
    rsi = v6506;

    // 0x180e75898: imul rsi, rdx
    rsi = v6469;

    // 0x180e7589c: sub rax, rsi
    rax = t106;

    // 0x180e7589f: add rax, rcx
    rax = t107;

    // 0x180e758a6: sub rdx, rsi
    rdx = t108;

    // 0x180e758a9: sub rdx, rax
    rdx = v6539;

    // 0x180e758ac: add rax, rsi
    rax = v6515;

    // 0x180e758b9: add rcx, rax
    rcx = t109;

    // 0x180e758bc: mov rsi, rdi
    rsi = v6432;

    // 0x180e758c3: add rcx, rdx
    rcx = v6565;

    // 0x180e758c6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x180e758de: add rax, qword ptr [rbp - 0x78]
    rax = t110;

    // 0x180e758e2: mov rdx, r10
    rdx = v6382;

    // 0x180e758e5: or rdx, r8
    rdx = v6477;

    // 0x180e758e8: mov r10, r8
    r10 = v6477;

    // 0x180e758eb: or rdx, rbx
    rdx = v6325;

    // 0x180e758ee: or rdx, rsi
    rdx = v6573;

    // 0x180e758f1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5441;

    // 0x180e758f5: or rcx, rdx
    rcx = v6646;

    // 0x180e758f8: or rdx, r9
    rdx = v6488;

    // 0x180e758fb: or rdx, r14
    rdx = v6497;

    // 0x180e758fe: or rdx, r11
    rdx = v6506;

    // 0x180e75901: mov r9, r11
    r9 = v6506;

    // 0x180e75904: imul rdx, rax
    rdx = v6613;

    // 0x180e75927: add rsi, rdx
    rsi = t111;

    // 0x180e7592e: mov rax, qword ptr [rbp - 0x10]
    rax = v5576;

    // 0x180e75932: mov r13, qword ptr [rbp - 0x150]
    r13 = v3531;

    // 0x180e75973: mov rax, qword ptr [rbp - 0x48]
    rax = v3107;

    // 0x180e7597a: mov r8, rax
    r8 = v6758;

    // 0x180e75981: add rdx, r13
    rdx = v6719;

    // 0x180e75984: mov r14, rsi
    r14 = v6733;

    // 0x180e75987: sub r14, r13
    r14 = t112;

    // 0x180e7598a: add r11, r14
    r11 = v6788;

    // 0x180e7598d: mov rax, qword ptr [rbp - 0x38]
    rax = v5705;

    // 0x180e75991: imul r11, rax
    r11 = v6796;

    // 0x180e75995: sub rsi, r11
    rsi = t113;

    // 0x180e75998: mov r15, rsi
    r15 = v6810;

    // 0x180e7599b: imul r15, r9
    r15 = v6818;

    // 0x180e7599f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3635;

    // 0x180e759a6: sub r13, rdi
    r13 = t114;

    // 0x180e759a9: imul r13, r8
    r13 = v6826;

    // 0x180e759ad: add r13, rdi
    r13 = t115;

    // 0x180e759ba: imul r12, r13
    r12 = t116;

    // 0x180e759be: mov rdi, r13
    rdi = v6838;

    // 0x180e759c1: add r12, r14
    r12 = t117;

    // 0x180e759c4: sub r12, r11
    r12 = t118;

    // 0x180e759c7: sub r12, r15
    r12 = t119;

    // 0x180e759ca: mov r13, r12
    r13 = v6870;

    // 0x180e759d1: mov r8, r10
    r8 = v6630;

    // 0x180e759d4: sub rsi, r15
    rsi = t120;

    // 0x180e759d7: sub rsi, r13
    rsi = v6886;

    // 0x180e759e4: imul r10, rdi
    r10 = t121;

    // 0x180e759e8: add r10, r14
    r10 = t122;

    // 0x180e759eb: add rdx, r11
    rdx = t123;

    // 0x180e759ee: sub r10, r11
    r10 = t124;

    // 0x180e759f1: add rdx, r15
    rdx = t125;

    // 0x180e759f4: sub r10, r15
    r10 = t126;

    // 0x180e759fb: sub r10, r13
    r10 = v6940;

    // 0x180e75a02: sub r10, rsi
    r10 = v6952;

    // 0x180e75a05: add rdx, r11
    rdx = v6932;

    // 0x180e75a08: sub r12, r11
    r12 = v6870;

    // 0x180e75a0b: mov r15, qword ptr [rbp - 0x18]
    r15 = v3354;

    // 0x180e75a13: add rdx, r10
    rdx = v6970;

    // 0x180e75a16: sub r12, r10
    r12 = v6978;

    // 0x180e75a19: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3380;

    // 0x180e75a24: add r12, rdx
    r12 = v6992;

    // 0x180e75a27: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2673;

    // 0x180e75a35: mov r11, qword ptr [rbp - 0x110]
    r11 = v5317;

    // 0x180e75a3f: mov r10, qword ptr [rbp - 0x118]
    r10 = v5230;

    // 0x180e75a49: mov rsi, r9
    rsi = v6676;

    // 0x180e75a52: mov r12, rax
    r12 = v6804;

    // 0x180e75a5f: imul rdx, rcx
    rdx = v7071;

    // 0x180e75a70: imul rcx, qword ptr [rbp - 0x160]
    rcx = v3544;

    // 0x180e75a7f: mov r9, r14
    r9 = v7022;

    // 0x180e75a82: mov rcx, r11
    rcx = v7035;

    // 0x180e75a88: mov rax, r10
    rax = v7044;

    // 0x180e75a98: mov r13, rsi
    r13 = v7053;

    // 0x180e75a9b: mov rax, qword ptr [rbp - 0x168]
    rax = v3557;

    // 0x180e75aa2: imul rcx, rax
    rcx = v7140;

    // 0x180e75ab0: imul rdx, rcx
    rdx = t127;

    // 0x180e75ab4: add rdx, rax
    rdx = t128;

    // 0x180e75ac1: imul rsi, rax
    rsi = t129;

    // 0x180e75acf: imul r10, rcx
    r10 = t130;

    // 0x180e75ad3: add rsi, r10
    rsi = t131;

    // 0x180e75ad6: mov rcx, rsi
    rcx = v7172;

    // 0x180e75add: mov r11, rbx
    r11 = v6325;

    // 0x180e75ae0: mov r14, rbx
    r14 = v6325;

    // 0x180e75ae7: or r11, r15
    r11 = v6986;

    // 0x180e75aea: sub r10, rcx
    r10 = v7168;

    // 0x180e75af1: add rdx, rcx
    rdx = v7152;

    // 0x180e75af4: sub rsi, rcx
    rsi = v7172;

    // 0x180e75af7: add rdx, r10
    rdx = v7220;

    // 0x180e75afa: sub rsi, r10
    rsi = v7228;

    // 0x180e75b01: mov r15, rdi
    r15 = v7008;

    // 0x180e75b04: add rsi, rdx
    rsi = v7236;

    // 0x180e75b0e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6128;

    // 0x180e75b23: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3583;

    // 0x180e75b2e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5576;

    // 0x180e75b44: add rcx, rdx
    rcx = v7294;

    // 0x180e75b71: mov r11, rdi
    r11 = v7292;

    // 0x180e75b78: add rbx, r11
    rbx = v7320;

    // 0x180e75b88: add r10, rsi
    r10 = v7348;

    // 0x180e75b8b: imul r10, r12
    r10 = v7356;

    // 0x180e75b8f: add rcx, r10
    rcx = v7364;

    // 0x180e75b9c: mov r10, rdi
    r10 = v7292;

    // 0x180e75b9f: mov r12, qword ptr [rbp - 0x178]
    r12 = v3622;

    // 0x180e75ba9: imul r10, qword ptr [rbp - 0x78]
    r10 = v7399;

    // 0x180e75bcd: add r11, rsi
    r11 = v7376;

    // 0x180e75bd0: add rax, r11
    rax = v7431;

    // 0x180e75bd3: add rbx, r11
    rbx = v7431;

    // 0x180e75bd6: add rdx, rsi
    rdx = v7376;

    // 0x180e75bd9: imul rsi, r13
    rsi = v7376;

    // 0x180e75be9: mov rsi, rax
    rsi = v7475;

    // 0x180e75bf0: sub rdx, rsi
    rdx = v7483;

    // 0x180e75bf7: sub rbx, rsi
    rbx = v7491;

    // 0x180e75bfa: add rsi, rdx
    rsi = v7513;

    // 0x180e75bfd: sub rbx, rdx
    rbx = v7517;

    // 0x180e75c00: add rcx, rsi
    rcx = v7525;

    // 0x180e75c03: sub rax, rsi
    rax = v7475;

    // 0x180e75c0b: add rcx, rbx
    rcx = v7557;

    // 0x180e75c0e: sub rax, rbx
    rax = v7549;

    // 0x180e75c15: add rax, rcx
    rax = v7561;

    // 0x180e75c1f: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3609;

    // 0x180e75c37: mov r10, qword ptr [rbp - 0x188]
    r10 = v3596;

    // 0x180e75c51: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3107;

    // 0x180e75c55: mov r11, qword ptr [rbp - 0x90]
    r11 = v2877;

    // 0x180e75c5f: mov rax, rdx
    rax = v7644;

    // 0x180e75c62: mov rsi, rdx
    rsi = v7644;

    // 0x180e75c69: or rax, r8
    rax = v6884;

    // 0x180e75c6c: mov dl, byte ptr [rbp - 1]
    rdx = t132;

    // 0x180e75c6f: and dl, byte ptr [rbp - 0x20]
    rdx = t133;

    // 0x180e75c72: and dl, byte ptr [rbp - 2]
    rdx = t134;

    // 0x180e75c75: movzx r8d, dl
    r8 = t135;

    // 0x180e75c79: mov edx, r8d
    rdx = t135;

    // 0x180e75c7f: or rdx, rax
    rdx = v7666;

    // 0x180e75c82: mov al, byte ptr [rbp - 4]
    rax = t136;

    // 0x180e75c85: and al, byte ptr [rbp - 3]
    rax = t137;

    // 0x180e75c88: and al, byte ptr [rbp - 5]
    rax = t138;

    // 0x180e75c8b: movzx edi, al
    rdi = t139;

    // 0x180e75c90: or rdi, rdx
    rdi = v7702;

    // 0x180e75c93: or rdi, qword ptr [rbp - 0x148]
    rdi = v4285;

    // 0x180e75c9a: mov rax, qword ptr [rbp - 0x158]
    rax = v4399;

    // 0x180e75ca1: or rax, qword ptr [rbp - 0xe8]
    rax = v4495;

    // 0x180e75ca8: or rax, rdi
    rax = v7743;

    // 0x180e75cab: or rax, r13
    rax = v7138;

    // 0x180e75cb5: add rdx, r10
    rdx = v7773;

    // 0x180e75cb8: add rax, qword ptr [rbp - 0xf8]
    rax = v4711;

    // 0x180e75cd4: mov rax, qword ptr [rbp - 0x190]
    rax = v3490;

    // 0x180e75cec: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3505;

    // 0x180e75d6c: mov rdx, r11
    rdx = v7642;

    // 0x180e75d6f: mov rax, qword ptr [rbp - 0x98]
    rax = v2833;

    // 0x180e75d89: and r8b, dl
    r8 = t140;

    // 0x180e75da6: add r14, r15
    r14 = v8080;

    // 0x180e75da9: mov al, byte ptr [rbp - 2]
    rax = t141;

    // 0x180e75dac: and al, byte ptr [rbp - 0x20]
    rax = t142;

    // 0x180e75daf: and al, byte ptr [rbp - 1]
    rax = t143;

    // 0x180e75db2: movzx r15d, al
    r15 = t144;

    // 0x180e75dc6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5705;

    // 0x180e75dca: imul r11, rdi
    r11 = v8143;

    // 0x180e75dec: mov rbx, rdx
    rbx = v8197;

    // 0x180e75dfc: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4089;

    // 0x180e75e03: imul r13, r14
    r13 = v8172;

    // 0x180e75e1d: mov r10, r11
    r10 = v8265;

    // 0x180e75e24: sub r12, r10
    r12 = v8247;

    // 0x180e75e2b: sub rbx, r10
    rbx = v8255;

    // 0x180e75e2e: sub rbx, r12
    rbx = v8291;

    // 0x180e75e31: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7644;

    // 0x180e75e3f: add rax, r10
    rax = v8239;

    // 0x180e75e42: sub r11, r10
    r11 = v8265;

    // 0x180e75e45: add rax, r12
    rax = v8320;

    // 0x180e75e48: sub r11, r12
    r11 = v8328;

    // 0x180e75e4b: add rax, rbx
    rax = v8336;

    // 0x180e75e4e: sub r11, rbx
    r11 = v8344;

    // 0x180e75e55: add r11, rax
    r11 = v8352;

    // 0x180e75e5c: mov r12, qword ptr [rbp - 0x18]
    r12 = v3354;

    // 0x180e75e67: mov al, byte ptr [rbp - 3]
    rax = t145;

    // 0x180e75e6a: and al, byte ptr [rbp - 5]
    rax = t146;

    // 0x180e75e6d: mov r10b, byte ptr [rbp - 4]
    r10 = t136;

    // 0x180e75e74: mov r13, r12
    r13 = v8390;

    // 0x180e75e83: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x180e75e92: mov rax, r11
    rax = v8372;

    // 0x180e75ecd: mov r11, qword ptr [rbp - 0x100]
    r11 = v3635;

    // 0x180e75f06: mov rcx, r11
    rcx = v8532;

    // 0x180e75f28: add rax, rcx
    rax = v8645;

    // 0x180e75f3d: sub rcx, rax
    rcx = v8655;

    // 0x180e75f40: add rcx, rdx
    rcx = v8671;

    // 0x180e75f47: add rax, r9
    rax = v8673;

    // 0x180e75f54: add rdx, rax
    rdx = v8705;

    // 0x180e75f57: add rdx, rcx
    rdx = v8707;

    // 0x180e75f5a: mov rax, rdx
    rax = v8715;

    // 0x180e75f99: mov r13, qword ptr [rbp - 0x10]
    r13 = v5576;

    // 0x180e75fab: lea rdx, [rcx + r9]
    rdx = v8773;

    // 0x180e75faf: imul rdx, rdi
    rdx = v8775;

    // 0x180e75fb6: mov rsi, rcx
    rsi = v8781;

    // 0x180e75fb9: imul rsi, r14
    rsi = v8789;

    // 0x180e75fc7: mov r14, qword ptr [rbp - 0x30]
    r14 = v5877;

    // 0x180e75fd9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5556;

    // 0x180e75fea: lea r11, [rcx + r9]
    r11 = v8773;

    // 0x180e76000: add rax, r10
    rax = v8757;

    // 0x180e76003: mov r8, qword ptr [rbp - 0x58]
    r8 = v6325;

    // 0x180e7600b: sub r10, rax
    r10 = v8799;

    // 0x180e7600e: add r10, r15
    r10 = v8833;

    // 0x180e76011: add rax, r14
    rax = v8835;

    // 0x180e7601e: add r14, rax
    r14 = v8877;

    // 0x180e76021: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3380;

    // 0x180e7602c: add r14, r10
    r14 = v8879;

    // 0x180e76037: add rbx, rdi
    rbx = v8805;

    // 0x180e7603a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6192;

    // 0x180e7603e: sub rdi, rbx
    rdi = t147;

    // 0x180e7604b: add rax, rdi
    rax = t148;

    // 0x180e76052: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6289;

    // 0x180e76056: sub rdi, rbx
    rdi = t149;

    // 0x180e76059: sub rdi, rax
    rdi = v8946;

    // 0x180e7605c: mov r10, rdi
    r10 = v8954;

    // 0x180e76069: add rdi, r10
    rdi = t150;

    // 0x180e76073: add rbx, rax
    rbx = v8974;

    // 0x180e76087: add rax, rdi
    rax = v8992;

    // 0x180e760a0: sub rcx, r11
    rcx = v8819;

    // 0x180e760ad: add rdi, rcx
    rdi = v9037;

    // 0x180e760b4: sub rcx, rdi
    rcx = v9029;

    // 0x180e760c1: add r8, rcx
    r8 = v9059;

    // 0x180e760c9: sub rcx, r8
    rcx = v9051;

    // 0x180e760cc: add rcx, r9
    rcx = v8773;

    // 0x180e760d3: add rax, qword ptr [rbp - 0xc8]
    rax = v3452;

    // 0x180e760e0: add rax, r11
    rax = v9109;

    // 0x180e760e3: add rax, rdi
    rax = v9117;

    // 0x180e760e6: add rax, r8
    rax = v9125;

    // 0x180e760e9: add rax, rcx
    rax = v9133;

    // 0x180e76104: pop rbp
    rbp = v2057;

    // 0x180c8b56a: mov rbp, rsp
    rbp = v9180;

    // 0x180c8b574: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180c8b5b3: mov rcx, rsi
    rcx = v9230;

    // 0x180c8b5b6: mov r8, rsi
    r8 = v9230;

    // 0x180c8b5ce: mov r10, rcx
    r10 = v9260;

    // 0x180c8b5df: mov rcx, r8
    rcx = v9258;

    // 0x180c8b5e2: mov r9, r8
    r9 = v9258;

    // 0x180c8b5f5: mov r11, rcx
    r11 = v9334;

    // 0x180c8b654: imul r8, rdi
    r8 = v9457;

    // 0x180c8b658: mov r13, rdi
    r13 = v9423;

    // 0x180c8b665: imul rax, qword ptr [r12 + 0xb8]
    rax = t151;

    // 0x180c8b675: mov rax, r9
    rax = v9332;

    // 0x180c8b689: mov rcx, r10
    rcx = v9297;

    // 0x180c8b6cd: mov r9, r12
    r9 = v9589;

    // 0x180c8b6d3: imul r9, r13
    r9 = v9593;

    // 0x180c8b703: mov r15, rbx
    r15 = v9657;

    // 0x180c8b72e: mov rbx, r12
    rbx = v9589;

    // 0x180c8b731: mov rdi, r12
    rdi = v9589;

    // 0x180c8b737: imul rbx, r13
    rbx = v9748;

    // 0x180c8b742: mov r13, rax
    r13 = v9488;

    // 0x180c8b76f: mov rax, qword ptr [rbp - 0xd0]
    rax = v8455;

    // 0x180c8b776: mov r11, qword ptr [rax]
    r11 = v6446;

    // 0x180c8b780: mov r11, qword ptr [rax + 8]
    r11 = v2059;

    // 0x180c8b78b: mov r11, qword ptr [rax + 0x38]
    r11 = v6579;

    // 0x180c8b796: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180c8b79e: mov r11, qword ptr [rax + 0x78]
    r11 = v6698;

    // 0x180c8b7a9: mov r11, qword ptr [rax + 0x80]
    r11 = v7014;

    // 0x180c8b7b7: mov r11, qword ptr [rax + 0xc8]
    r11 = v7277;

    // 0x180c8b7c5: mov r11, qword ptr [rax + 0xf0]
    r11 = v2247;

    // 0x180c8b7d3: mov r11, qword ptr [rax + 0x120]
    r11 = v2058;

    // 0x180c8b7e1: mov r12, qword ptr [rax + 0x170]
    r12 = v7581;

    // 0x180c8b7ef: mov r12, qword ptr [rax + 0x178]
    r12 = v2057;

    // 0x180c8b7fd: mov r12, qword ptr [rax + 0x190]
    r12 = v7828;

    // 0x180c8b80b: mov rax, qword ptr [rbp - 0x88]
    rax = v9436;

    // 0x180c8b82e: mov r12, rdi
    r12 = v9746;

    // 0x180c8b834: mov r9, qword ptr [rbp - 0x50]
    r9 = v9469;

    // 0x180c8b838: imul rdi, r9
    rdi = v10039;

    // 0x180c8b84d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9509;

    // 0x180c8b865: mov rax, qword ptr [rbp - 0x80]
    rax = v9601;

    // 0x180c8b869: mov rax, qword ptr [rax + rsi]
    rax = v9999;

    // 0x180c8b874: mov rax, qword ptr [rbx + r10]
    rax = v9999;

    // 0x180c8b87f: mov r13, qword ptr [rbp - 0x48]
    r13 = v9360;

    // 0x180c8b888: mov rcx, qword ptr [rdi + r14]
    rcx = v9999;

    // 0x180c8b8a0: mov rax, r12
    rax = v10037;

    // 0x180c8b8a6: imul rax, r9
    rax = v10191;

    // 0x180c8b8aa: mov rax, qword ptr [rax + rdx]
    rax = v9999;

    // 0x180c8b8bf: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9215;

    // 0x180c8b8c6: sub r11, r12
    r11 = t152;

    // 0x180c8b8c9: add r11, rax
    r11 = t153;

    // 0x180c8b8d6: add rax, r11
    rax = t154;

    // 0x180c8b8d9: imul rax, r9
    rax = v10245;

    // 0x180c8b8e2: mov r14, r12
    r14 = v10037;

    // 0x180c8b8ec: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9882;

    // 0x180c8b90d: mov rdi, rax
    rdi = v10257;

    // 0x180c8b910: mov r10, rax
    r10 = v10257;

    // 0x180c8b913: xor rdi, rsi
    rdi = v10290;

    // 0x180c8b91a: mov rcx, rdi
    rcx = v10303;

    // 0x180c8b921: mov r9, rdi
    r9 = v10303;

    // 0x180c8b949: mov rsi, r10
    rsi = v10294;

    // 0x180c8b94c: mov r11, r10
    r11 = v10294;

    // 0x180c8b94f: xor rsi, rdx
    rsi = v10353;

    // 0x180c8b956: mov rcx, rsi
    rcx = v10366;

    // 0x180c8b95d: mov rdi, rsi
    rdi = v10366;

    // 0x180c8b96e: mov r8, r12
    r8 = v10261;

    // 0x180c8b97b: mov r10, r9
    r10 = v10349;

    // 0x180c8b9a7: mov rsi, r11
    rsi = v10357;

    // 0x180c8b9aa: mov r14, r11
    r14 = v10357;

    // 0x180c8b9b1: xor rsi, rdx
    rsi = v10462;

    // 0x180c8b9b8: mov rcx, rsi
    rcx = v10486;

    // 0x180c8b9bf: mov rdi, rsi
    rdi = v10486;

    // 0x180c8b9f9: mov rsi, r14
    rsi = v10466;

    // 0x180c8b9fc: xor rsi, rdx
    rsi = v10559;

    // 0x180c8ba03: mov rcx, rsi
    rcx = v10570;

    // 0x180c8ba0a: mov rdi, rsi
    rdi = v10570;

    // 0x180c8ba52: mov r9, rcx
    r9 = v10666;

    // 0x180c8ba59: add rax, r8
    rax = v10408;

    // 0x180c8ba5c: mov r10, qword ptr [rbp - 0x50]
    r10 = v9469;

    // 0x180c8ba60: imul rax, r10
    rax = v10690;

    // 0x180c8ba69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9488;

    // 0x180c8ba7e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9509;

    // 0x180c8ba84: mov rdi, rdx
    rdi = v10744;

    // 0x180c8bab5: mov rdx, r12
    rdx = v10261;

    // 0x180c8bac5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9215;

    // 0x180c8bae0: add rbx, rdx
    rbx = v10819;

    // 0x180c8baf3: imul rbx, r10
    rbx = v10860;

    // 0x180c8bb05: mov rcx, rax
    rcx = v10880;

    // 0x180c8bb12: mov rsi, rax
    rsi = v10880;

    // 0x180c8bb15: mov r11, rax
    r11 = v10880;

    // 0x180c8bb26: or rsi, rdx
    rsi = v10895;

    // 0x180c8bb47: xor rax, rdi
    rax = v10968;

    // 0x180c8bb4e: mov rcx, rax
    rcx = v10977;

    // 0x180c8bb55: mov r9, rax
    r9 = v10977;

    // 0x180c8bb5c: shr r9, cl
    r9 = v10992;

    // 0x180c8bb7d: mov rdi, r11
    rdi = v10904;

    // 0x180c8bb80: mov r13, r11
    r13 = v10904;

    // 0x180c8bb83: xor rdi, rax
    rdi = v11027;

    // 0x180c8bb8a: mov rcx, rdi
    rcx = v11040;

    // 0x180c8bb91: mov rbx, rdi
    rbx = v11040;

    // 0x180c8bbba: mov r11, rcx
    r11 = v11112;

    // 0x180c8bbcb: mov rdi, r13
    rdi = v11031;

    // 0x180c8bbce: mov rax, r13
    rax = v11031;

    // 0x180c8bbd5: xor rdi, r10
    rdi = v11127;

    // 0x180c8bbdc: mov rcx, rdi
    rcx = v11151;

    // 0x180c8bbe3: mov rbx, rdi
    rbx = v11151;

    // 0x180c8bbf7: mov r10, r9
    r10 = v11023;

    // 0x180c8bc26: xor rax, r9
    rax = v11239;

    // 0x180c8bc2d: mov rcx, rax
    rcx = v11248;

    // 0x180c8bc34: mov rbx, rax
    rbx = v11248;

    // 0x180c8bc71: imul rdx, rcx
    rdx = v11008;

    // 0x180c8bc7d: add rdx, qword ptr [rbp - 0x130]
    rdx = v10408;

    // 0x180c8bc89: mov rax, qword ptr [rbp - 0x28]
    rax = v9488;

    // 0x180c8bc96: mov r10, qword ptr [rbp - 0x50]
    r10 = v9469;

    // 0x180c8bc9a: imul rdx, r10
    rdx = v11359;

    // 0x180c8bca6: mov r9, qword ptr [rbp - 0x18]
    r9 = v9509;

    // 0x180c8bcad: mov rsi, r9
    rsi = v11413;

    // 0x180c8bce0: mov r11, qword ptr [rbp - 0x58]
    r11 = v9882;

    // 0x180c8bd21: or rdi, rcx
    rdi = v11553;

    // 0x180c8bd24: imul r9, rdi
    r9 = v11516;

    // 0x180c8bd31: mov r9, r10
    r9 = v11388;

    // 0x180c8bd34: imul r8, r10
    r8 = v11582;

    // 0x180c8bd3c: mov rax, rsi
    rax = v11596;

    // 0x180c8bd53: mov rdx, rsi
    rdx = v11596;

    // 0x180c8bd56: mov r8, rsi
    r8 = v11596;

    // 0x180c8bd6d: or rsi, rcx
    rsi = v11611;

    // 0x180c8bd70: mov rax, r12
    rax = v10261;

    // 0x180c8bd79: imul rax, rdi
    rax = v11674;

    // 0x180c8bd80: imul rax, r9
    rax = v11694;

    // 0x180c8bd84: mov r14, r9
    r14 = v11590;

    // 0x180c8bd99: or rdx, rcx
    rdx = v11710;

    // 0x180c8bd9f: imul r12, rdi
    r12 = v11747;

    // 0x180c8bdc2: mov rdi, rcx
    rdi = v11769;

    // 0x180c8bdc5: mov r9, rcx
    r9 = v11769;

    // 0x180c8bdc8: xor rdi, rsi
    rdi = v11773;

    // 0x180c8bdcf: mov rcx, rdi
    rcx = v11786;

    // 0x180c8bdd6: mov r8, rdi
    r8 = v11786;

    // 0x180c8bdea: mov r10, r8
    r10 = v11830;

    // 0x180c8bdf7: mov rdi, r9
    rdi = v11777;

    // 0x180c8bdfa: xor rdi, rdx
    rdi = v11836;

    // 0x180c8be01: mov rcx, rdi
    rcx = v11847;

    // 0x180c8be08: mov rsi, rdi
    rsi = v11847;

    // 0x180c8be1f: mov r8, r9
    r8 = v11777;

    // 0x180c8be22: mov r11, r9
    r11 = v11777;

    // 0x180c8be25: xor r8, rdi
    r8 = v11883;

    // 0x180c8be2c: mov rcx, r8
    rcx = v11896;

    // 0x180c8be33: mov r9, r8
    r9 = v11896;

    // 0x180c8be48: imul r12, r14
    r12 = v11815;

    // 0x180c8be79: mov r10, rdi
    r10 = v11996;

    // 0x180c8be8d: mov r8, r11
    r8 = v11887;

    // 0x180c8be97: xor r8, rdi
    r8 = v12011;

    // 0x180c8be9e: mov rcx, r8
    rcx = v12033;

    // 0x180c8bea5: mov r9, r8
    r9 = v12033;

    // 0x180c8bed6: mov r8, r11
    r8 = v11887;

    // 0x180c8bed9: xor r8, rdi
    r8 = v12096;

    // 0x180c8bee0: mov rcx, r8
    rcx = v12107;

    // 0x180c8bee7: mov r9, r8
    r9 = v12107;

    // 0x180c8bf35: mov rdi, r13
    rdi = v12164;

    // 0x180c8bf38: xor rdi, rsi
    rdi = v12202;

    // 0x180c8bf3f: mov rcx, rdi
    rcx = v12213;

    // 0x180c8bf46: mov r8, rdi
    r8 = v12213;

    // 0x180c8bf65: mov rsi, r13
    rsi = v12164;

    // 0x180c8bf68: xor rsi, rdx
    rsi = v12257;

    // 0x180c8bf6f: mov rcx, rsi
    rcx = v12268;

    // 0x180c8bf76: mov rdi, rsi
    rdi = v12268;

    // 0x180c8bf91: sub r11, rax
    r11 = v12308;

    // 0x180c8bf9b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9215;

    // 0x180c8bfa6: imul r11, rcx
    r11 = v12318;

    // 0x180c8bfca: mov r8, r13
    r8 = v12164;

    // 0x180c8bfcd: xor r8, rdx
    r8 = v12373;

    // 0x180c8bfd4: mov rcx, r8
    rcx = v12384;

    // 0x180c8bfdb: mov r9, r8
    r9 = v12384;

    // 0x180c8c001: mov rsi, rdx
    rsi = v12448;

    // 0x180c8c015: mov r8, r13
    r8 = v12164;

    // 0x180c8c018: xor r8, rdx
    r8 = v12463;

    // 0x180c8c01f: mov rcx, r8
    rcx = v12474;

    // 0x180c8c026: mov r9, r8
    r9 = v12474;

    // 0x180c8c068: mov r10, r13
    r10 = v12164;

    // 0x180c8c06b: xor r10, rdx
    r10 = v12569;

    // 0x180c8c072: mov rcx, r10
    rcx = v12580;

    // 0x180c8c079: mov rsi, r10
    rsi = v12580;

    // 0x180c8c099: add r11, rax
    r11 = v12346;

    // 0x180c8c09c: mov rax, rsi
    rax = v12622;

    // 0x180c8c0b9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10357;

    // 0x180c8c0bd: xor rsi, rax
    rsi = v12668;

    // 0x180c8c0c4: mov rcx, rsi
    rcx = v12679;

    // 0x180c8c0cb: mov rdx, rsi
    rdx = v12679;

    // 0x180c8c0fc: mov rax, qword ptr [rbp - 0x10]
    rax = v10666;

    // 0x180c8c107: mov r8, rdx
    r8 = v12719;

    // 0x180c8c10d: sub r8, rdi
    r8 = v12794;

    // 0x180c8c121: mov rax, r8
    rax = v12802;

    // 0x180c8c124: sub rax, r15
    rax = v12824;

    // 0x180c8c15d: mov rax, r13
    rax = v12164;

    // 0x180c8c164: sub rax, r13
    rax = v12916;

    // 0x180c8c16e: add rdi, rax
    rdi = v12923;

    // 0x180c8c171: mov r9, rax
    r9 = v12923;

    // 0x180c8c178: add r9, rdi
    r9 = v12935;

    // 0x180c8c186: add rax, r12
    rax = v12967;

    // 0x180c8c1af: add rbx, rsi
    rbx = v12994;

    // 0x180c8c1cb: xor rdx, r9
    rdx = v13030;

    // 0x180c8c1d2: or r13, r14
    r13 = v12981;

    // 0x180c8c1d8: mov r9, rcx
    r9 = v12907;

    // 0x180c8c1e8: mov r14, r9
    r14 = v13073;

    // 0x180c8c1ee: sub r13, rcx
    r13 = v13057;

    // 0x180c8c207: add r13, r9
    r13 = v13139;

    // 0x180c8c24e: or rdx, r12
    rdx = v13100;

    // 0x180c8c25b: mov r13, rdx
    r13 = v13242;

    // 0x180c8c25e: xor r13, r10
    r13 = v13249;

    // 0x180c8c265: mov rcx, r13
    rcx = v13260;

    // 0x180c8c26c: mov r12, r13
    r12 = v13260;

    // 0x180c8c287: mov r10, rdx
    r10 = v13242;

    // 0x180c8c28a: xor r10, rax
    r10 = v13300;

    // 0x180c8c291: mov rcx, r10
    rcx = v13311;

    // 0x180c8c298: mov r13, r10
    r13 = v13311;

    // 0x180c8c2c3: mov rax, rdx
    rax = v13242;

    // 0x180c8c2c6: xor rax, rsi
    rax = v13367;

    // 0x180c8c2cd: mov rcx, rax
    rcx = v13378;

    // 0x180c8c2d4: mov r13, rax
    r13 = v13378;

    // 0x180c8c2ff: xor rdx, rsi
    rdx = v13434;

    // 0x180c8c306: mov rcx, rdx
    rcx = v13443;

    // 0x180c8c30d: mov r13, rdx
    r13 = v13443;

    // 0x180c8c347: imul rbx, rax
    rbx = v12996;

    // 0x180c8c3ab: mov r10, qword ptr [rbp - 0x10]
    r10 = v12774;

    // 0x180c8c3cc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11031;

    // 0x180c8c3d0: xor rsi, rdx
    rsi = v13725;

    // 0x180c8c3d7: mov rcx, rsi
    rcx = v13736;

    // 0x180c8c3de: mov rdi, rsi
    rdi = v13736;

    // 0x180c8c40c: mov r14, qword ptr [rbp - 0x20]
    r14 = v9215;

    // 0x180c8c42c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12836;

    // 0x180c8c43a: sub r8, r15
    r8 = v13868;

    // 0x180c8c43d: sub r8, rcx
    r8 = v13876;

    // 0x180c8c440: mov rsi, rcx
    rsi = v13864;

    // 0x180c8c454: sub r8, rax
    r8 = v13884;

    // 0x180c8c46b: add r11, qword ptr [rbp - 0x108]
    r11 = v13926;

    // 0x180c8c472: add r11, r15
    r11 = v13934;

    // 0x180c8c475: add r11, rsi
    r11 = v13942;

    // 0x180c8c478: add r11, rax
    r11 = v13950;

    // 0x180c8c48c: add rax, rcx
    rax = v13968;

    // 0x180c8c48f: mov r15, rax
    r15 = v13980;

    // 0x180c8c499: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9856;

    // 0x180c8c4a0: mov rax, qword ptr [rbp - 0xf8]
    rax = v10153;

    // 0x180c8c4a7: sub r12, rax
    r12 = t155;

    // 0x180c8c4aa: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12739;

    // 0x180c8c4ae: mov rdi, rcx
    rdi = v14013;

    // 0x180c8c4b1: or rdi, qword ptr [rbp - 0x18]
    rdi = v12328;

    // 0x180c8c4bc: mov rsi, r9
    rsi = v13765;

    // 0x180c8c4bf: or rsi, r10
    rsi = v13703;

    // 0x180c8c4c2: or rsi, rdi
    rsi = v14017;

    // 0x180c8c4cc: imul r12, rsi
    r12 = v14005;

    // 0x180c8c4d0: add r12, rax
    r12 = t156;

    // 0x180c8c4d3: mov rax, rcx
    rax = v14013;

    // 0x180c8c4d6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9869;

    // 0x180c8c4fd: add rax, rsi
    rax = v14076;

    // 0x180c8c500: sub rdx, rsi
    rdx = t157;

    // 0x180c8c50a: mov r8, rsi
    r8 = v14110;

    // 0x180c8c52d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8455;

    // 0x180c8c550: or r8, r11
    r8 = v14214;

    // 0x180c8c55a: lea rsi, [r8 + rdx]
    rsi = t158;

    // 0x180c8c562: add rax, rsi
    rax = v14094;

    // 0x180c8c56f: mov r15, r14
    r15 = v13819;

    // 0x180c8c575: add rdi, rdx
    rdi = t159;

    // 0x180c8c578: sub rdx, rsi
    rdx = v14102;

    // 0x180c8c57b: sub rdi, rsi
    rdi = v14271;

    // 0x180c8c57e: add rcx, rdx
    rcx = t160;

    // 0x180c8c585: sub rdi, rcx
    rdi = v14287;

    // 0x180c8c592: add rsi, rdi
    rsi = t161;

    // 0x180c8c595: add rax, rcx
    rax = v14252;

    // 0x180c8c598: sub rdx, rcx
    rdx = v14279;

    // 0x180c8c59f: add rax, rsi
    rax = v14325;

    // 0x180c8c5a2: sub rdx, rsi
    rdx = v14333;

    // 0x180c8c5af: add rcx, rdx
    rcx = t162;

    // 0x180c8c5b6: add rcx, rax
    rcx = v14345;

    // 0x180c8c5ca: mov rax, rdi
    rax = v14396;

    // 0x180c8c5d4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9895;

    // 0x180c8c5db: sub rax, rsi
    rax = t163;

    // 0x180c8c5e8: add rax, rcx
    rax = t164;

    // 0x180c8c5eb: mov rcx, r10
    rcx = v13703;

    // 0x180c8c5f2: mov r8, qword ptr [rbp - 0x120]
    r8 = v9473;

    // 0x180c8c5f9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11031;

    // 0x180c8c5fd: sub r8, rdx
    r8 = v14442;

    // 0x180c8c600: mov r14, qword ptr [rbp - 0xb0]
    r14 = v14044;

    // 0x180c8c607: imul r8, r14
    r8 = v14446;

    // 0x180c8c60b: add r8, rdx
    r8 = v14456;

    // 0x180c8c60e: sub rdx, rsi
    rdx = t165;

    // 0x180c8c611: sub rdx, rcx
    rdx = v14468;

    // 0x180c8c61f: sub rax, rcx
    rax = v14428;

    // 0x180c8c622: sub rax, rdx
    rax = v14499;

    // 0x180c8c625: add rdx, rcx
    rdx = v14438;

    // 0x180c8c62c: add rdx, rax
    rdx = v14523;

    // 0x180c8c62f: mov rax, rsi
    rax = v14416;

    // 0x180c8c632: add rax, rdx
    rax = v14535;

    // 0x180c8c63c: add rdx, rax
    rdx = v14537;

    // 0x180c8c643: mov rax, qword ptr [rbp - 0x60]
    rax = v12739;

    // 0x180c8c647: mov r11, qword ptr [rbp - 0x118]
    r11 = v9908;

    // 0x180c8c66e: add rax, r11
    rax = v14578;

    // 0x180c8c671: sub rdi, r11
    rdi = t166;

    // 0x180c8c674: imul r11, rdx
    r11 = t167;

    // 0x180c8c682: add rdi, rdx
    rdi = t168;

    // 0x180c8c685: add rdi, rcx
    rdi = v14618;

    // 0x180c8c688: add r11, rcx
    r11 = v14612;

    // 0x180c8c68b: mov rcx, rdi
    rcx = v14626;

    // 0x180c8c692: add rax, rcx
    rax = v14596;

    // 0x180c8c695: sub r11, rcx
    r11 = v14634;

    // 0x180c8c698: sub rdi, rcx
    rdi = v14626;

    // 0x180c8c69f: add rax, r13
    rax = v14648;

    // 0x180c8c6a2: sub rdi, r13
    rdi = v14664;

    // 0x180c8c6a5: sub r11, r13
    r11 = v14656;

    // 0x180c8c6b0: add rax, rdi
    rax = v14676;

    // 0x180c8c6b3: sub r11, rdi
    r11 = v14692;

    // 0x180c8c6ba: add r11, rax
    r11 = v14715;

    // 0x180c8c6dd: imul rax, r14
    rax = v14767;

    // 0x180c8c700: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v13191;

    // 0x180c8c717: mov rax, qword ptr [rbp - 0xe8]
    rax = v13216;

    // 0x180c8c722: add rdx, rax
    rdx = v14826;

    // 0x180c8c725: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v14843;

    // 0x180c8c78b: mov r15, qword ptr [rbp - 0x48]
    r15 = v11596;

    // 0x180c8c794: mov r9, qword ptr [rbp - 0x50]
    r9 = v9469;

    // 0x180c8c7cf: mov r8, qword ptr [rbp - 0x58]
    r8 = v9882;

    // 0x180c8c7d9: mov rbx, rdi
    rbx = v15039;

    // 0x180c8c7ed: add rdi, qword ptr [rbp - 0x160]
    rdi = t169;

    // 0x180c8c7f4: add rdi, rcx
    rdi = t170;

    // 0x180c8c804: mov rcx, r9
    rcx = v14962;

    // 0x180c8c856: mov rax, qword ptr [rbp - 0xb8]
    rax = v13806;

    // 0x180c8c868: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11112;

    // 0x180c8c89b: mov rsi, rdi
    rsi = v15070;

    // 0x180c8c89e: shr rdi, 0x38
    rdi = t171;

    // 0x180c8c8a2: sub dil, r14b
    rdi = t172;

    // 0x180c8c8ad: mov eax, edi
    rax = t173;

    // 0x180c8c8af: mul r12b
    rax = t174;

    // 0x180c8c8b2: mov ebx, eax
    rbx = t175;

    // 0x180c8c8b4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12739;

    // 0x180c8c8b8: mov rdi, rdx
    rdi = v15358;

    // 0x180c8c8bb: mov rax, qword ptr [rbp - 0x158]
    rax = v9986;

    // 0x180c8c8db: sub rcx, rax
    rcx = v15381;

    // 0x180c8c8e5: mov rax, r15
    rax = v14944;

    // 0x180c8c8e8: add rcx, r15
    rcx = v14944;

    // 0x180c8c8fe: sub rsi, rax
    rsi = v15321;

    // 0x180c8c901: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12328;

    // 0x180c8c905: imul rsi, rcx
    rsi = v15454;

    // 0x180c8c91a: mov rax, qword ptr [rbp - 0xc8]
    rax = v9843;

    // 0x180c8c94d: add bl, r14b
    rbx = t176;

    // 0x180c8c956: mov rsi, rax
    rsi = v15556;

    // 0x180c8c982: imul rax, rcx
    rax = v15616;

    // 0x180c8c98a: mov rax, rcx
    rax = v15462;

    // 0x180c8c997: imul r13, rcx
    r13 = v15641;

    // 0x180c8c99b: mov r8, rcx
    r8 = v15462;

    // 0x180c8c9a8: imul rax, rcx
    rax = v15649;

    // 0x180c8c9ac: mov rdi, rax
    rdi = v15651;

    // 0x180c8c9bd: mov rax, qword ptr [rbp - 0x90]
    rax = v9960;

    // 0x180c8c9c8: mov r14, qword ptr [rbp - 0x100]
    r14 = v14396;

    // 0x180c8c9cf: mov r9, r14
    r9 = v15676;

    // 0x180c8c9df: add r14, rbx
    r14 = v15672;

    // 0x180c8c9f4: sub rsi, r8
    rsi = v15704;

    // 0x180c8ca13: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v9921;

    // 0x180c8ca3a: add rdx, r10
    rdx = v15745;

    // 0x180c8ca3d: sub rcx, r10
    rcx = t177;

    // 0x180c8ca40: mov r15, qword ptr [rbp - 0x128]
    r15 = v14796;

    // 0x180c8ca51: add rax, rcx
    rax = t178;

    // 0x180c8ca54: add rax, r15
    rax = t179;

    // 0x180c8ca57: mov r10, qword ptr [rbp - 0xe8]
    r10 = v14851;

    // 0x180c8ca5e: add rax, r10
    rax = t180;

    // 0x180c8ca6b: mov r10, qword ptr [rbp - 0x10]
    r10 = v12774;

    // 0x180c8ca73: add rdx, rax
    rdx = v15763;

    // 0x180c8ca76: sub rcx, rax
    rcx = v15771;

    // 0x180c8ca86: add rax, rcx
    rax = t181;

    // 0x180c8ca89: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v13855;

    // 0x180c8ca94: add rdx, rax
    rdx = v15834;

    // 0x180c8ca97: sub rcx, rax
    rcx = v15842;

    // 0x180c8caab: add rax, rcx
    rax = t182;

    // 0x180c8caae: mov rdi, qword ptr [rbp - 0x68]
    rdi = v13765;

    // 0x180c8cab6: add rdx, rax
    rdx = v15874;

    // 0x180c8cab9: sub rcx, rax
    rcx = v15882;

    // 0x180c8cac6: add rax, rcx
    rax = t183;

    // 0x180c8cacd: add rax, rdx
    rax = v15914;

    // 0x180c8cad0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8455;

    // 0x180c8cade: mov rdi, qword ptr [rbp - 0x138]
    rdi = v9934;

    // 0x180c8cae5: mov rax, qword ptr [rbp - 0x1d8]
    rax = v10115;

    // 0x180c8caec: sub rdi, rax
    rdi = t184;

    // 0x180c8caef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14017;

    // 0x180c8caf6: imul rcx, rdi
    rcx = v15969;

    // 0x180c8cafd: sub r9, rcx
    r9 = t185;

    // 0x180c8cb0a: add r9, rdx
    r9 = t186;

    // 0x180c8cb0d: lea r11, [rcx + rax]
    r11 = t187;

    // 0x180c8cb11: sub rdi, rcx
    rdi = t188;

    // 0x180c8cb14: mov rax, r9
    rax = v16001;

    // 0x180c8cb1b: mov rdx, r10
    rdx = v15828;

    // 0x180c8cb1e: add r11, rax
    r11 = v16009;

    // 0x180c8cb21: sub rdi, rax
    rdi = v16011;

    // 0x180c8cb2b: sub r9, rax
    r9 = v16001;

    // 0x180c8cb35: add r8, rsi
    r8 = v15716;

    // 0x180c8cb38: sub r14, r8
    r14 = v15690;

    // 0x180c8cb3b: sub rbx, r8
    rbx = v15672;

    // 0x180c8cb5d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v12992;

    // 0x180c8cb64: add rax, rcx
    rax = v16111;

    // 0x180c8cb79: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15406;

    // 0x180c8cb85: mov rax, qword ptr [rbp - 0x18]
    rax = v15651;

    // 0x180c8cb89: sub rax, qword ptr [rbp - 0xa0]
    rax = v16159;

    // 0x180c8cbad: sub rbx, rdx
    rbx = v16095;

    // 0x180c8cbb0: add rcx, rbx
    rcx = v16138;

    // 0x180c8cbb3: mov r10, r12
    r10 = v15868;

    // 0x180c8cbc4: mov r12, qword ptr [rbp - 0x170]
    r12 = v14944;

    // 0x180c8cbcf: add r12, qword ptr [rbp - 0xa8]
    r12 = v15385;

    // 0x180c8cbd6: sub r12, rdi
    r12 = v16222;

    // 0x180c8cbdd: sub rax, r15
    rax = v16161;

    // 0x180c8cbf9: mov rax, qword ptr [rbp - 0x138]
    rax = v16035;

    // 0x180c8cc04: add r11, r10
    r11 = v16027;

    // 0x180c8cc07: sub r9, r10
    r9 = v16054;

    // 0x180c8cc0a: sub rax, r10
    rax = v16286;

    // 0x180c8cc0d: mov r15, qword ptr [rbp - 0x68]
    r15 = v13765;

    // 0x180c8cc15: add r11, r9
    r11 = v16292;

    // 0x180c8cc18: sub rax, r9
    rax = v16308;

    // 0x180c8cc1f: add rax, r11
    rax = v16322;

    // 0x180c8cc22: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8455;

    // 0x180c8cc30: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9947;

    // 0x180c8cc37: mov rax, qword ptr [rbp - 0x1e8]
    rax = v10203;

    // 0x180c8cc3e: sub rdi, rax
    rdi = t189;

    // 0x180c8cc41: mov r9, qword ptr [rbp - 0xb0]
    r9 = v14044;

    // 0x180c8cc48: imul rdi, r9
    rdi = v16367;

    // 0x180c8cc4c: add rdi, rax
    rdi = t190;

    // 0x180c8cc56: sub r14, rdx
    r14 = v16087;

    // 0x180c8cc59: sub r14, rcx
    r14 = v16400;

    // 0x180c8cc60: sub rbx, rcx
    rbx = v16192;

    // 0x180c8cc63: sub rbx, r14
    rbx = v16420;

    // 0x180c8cc70: add rdi, rbx
    rdi = v16436;

    // 0x180c8cc73: add rsi, qword ptr [rbp - 0xc0]
    rsi = v15698;

    // 0x180c8cc7a: add rsi, rdx
    rsi = v16188;

    // 0x180c8cc7d: add rsi, rcx
    rsi = v16210;

    // 0x180c8cc80: add rsi, r14
    rsi = v16416;

    // 0x180c8cc87: add rsi, rdi
    rsi = v16478;

    // 0x180c8cc8a: mov r11, r10
    r11 = v16350;

    // 0x180c8cc94: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v9973;

    // 0x180c8cc9b: mov rax, qword ptr [rbp - 0x1f0]
    rax = v10128;

    // 0x180c8cca2: sub rcx, rax
    rcx = t191;

    // 0x180c8cca5: imul rcx, r9
    rcx = v16507;

    // 0x180c8cca9: add rcx, rax
    rcx = t192;

    // 0x180c8ccbf: mov r9, qword ptr [rbp - 0x58]
    r9 = v9882;

    // 0x180c8ccc3: mov rax, qword ptr [rbp - 0x118]
    rax = v14888;

    // 0x180c8cccd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15385;

    // 0x180c8ccd4: add rax, rdi
    rax = v16548;

    // 0x180c8ccd7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16144;

    // 0x180c8ccdb: sub rax, rsi
    rax = v16558;

    // 0x180c8ccde: sub rax, r12
    rax = v16568;

    // 0x180c8ccf2: add r8, rdi
    r8 = v16594;

    // 0x180c8ccf9: sub r8, rsi
    r8 = v16598;

    // 0x180c8ccfc: mov rax, rsi
    rax = v16566;

    // 0x180c8ccff: sub r8, r12
    r8 = v16610;

    // 0x180c8cd02: sub r8, rdx
    r8 = v16620;

    // 0x180c8cd12: add rcx, qword ptr [rbp - 0x158]
    rcx = v9986;

    // 0x180c8cd19: add rcx, rax
    rcx = v16618;

    // 0x180c8cd1c: add rcx, r12
    rcx = v16238;

    // 0x180c8cd1f: add rcx, rdx
    rcx = v16606;

    // 0x180c8cd26: add rcx, rsi
    rcx = v16678;

    // 0x180c8cd30: mov r8, qword ptr [rbp - 0x188]
    r8 = v15464;

    // 0x180c8cd37: add r8, qword ptr [rbp - 0x48]
    r8 = v16701;

    // 0x180c8cd3b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15483;

    // 0x180c8cd4e: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v12448;

    // 0x180c8cd57: mov rax, rdx
    rax = v16713;

    // 0x180c8cd5a: sub rax, r8
    rax = t193;

    // 0x180c8cd61: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15115;

    // 0x180c8cd6b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v15039;

    // 0x180c8cd76: sub rsi, r8
    rsi = t194;

    // 0x180c8cd79: add r8, rcx
    r8 = v16703;

    // 0x180c8cd7c: sub rsi, rcx
    rsi = v16775;

    // 0x180c8cd7f: mov rax, rsi
    rax = v16791;

    // 0x180c8cd82: mov r14, rsi
    r14 = v16791;

    // 0x180c8cd89: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v12719;

    // 0x180c8cd90: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15504;

    // 0x180c8cd9b: sub rcx, r8
    rcx = t195;

    // 0x180c8cd9e: mov rbx, r8
    rbx = v16783;

    // 0x180c8cda1: sub rcx, rax
    rcx = v16830;

    // 0x180c8cda4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v13806;

    // 0x180c8cdae: mov rsi, rdx
    rsi = v16759;

    // 0x180c8cdb5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15624;

    // 0x180c8cdce: mov r12, qword ptr [rbp - 0xc8]
    r12 = v15556;

    // 0x180c8cddb: mov r8, rdi
    r8 = v16807;

    // 0x180c8cdf4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15232;

    // 0x180c8cdfa: sub r14, rax
    r14 = v16801;

    // 0x180c8cdfd: sub r14, r9
    r14 = v16945;

    // 0x180c8ce00: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v13838;

    // 0x180c8ce0a: mov r10, qword ptr [rbp - 0x190]
    r10 = v15525;

    // 0x180c8ce14: mov r8, rcx
    r8 = v16963;

    // 0x180c8ce17: mov rcx, r10
    rcx = v16973;

    // 0x180c8ce1a: sub rcx, rbx
    rcx = t196;

    // 0x180c8ce1d: lea rsi, [rbx + rax]
    rsi = v16838;

    // 0x180c8ce21: sub rcx, rax
    rcx = v16985;

    // 0x180c8ce24: mov rax, rdi
    rax = v16938;

    // 0x180c8ce2b: sub rcx, r14
    rcx = v16995;

    // 0x180c8ce2e: mov rdi, r9
    rdi = v16859;

    // 0x180c8ce31: sub rcx, r9
    rcx = v17009;

    // 0x180c8ce34: add rdi, rsi
    rdi = v16993;

    // 0x180c8ce37: add rdi, r14
    rdi = v17027;

    // 0x180c8ce3e: mov rsi, rax
    rsi = v17003;

    // 0x180c8ce41: add rdi, rcx
    rdi = v17035;

    // 0x180c8ce62: mov rax, rdi
    rax = v17049;

    // 0x180c8ce65: shr rax, 0x30
    rax = t197;

    // 0x180c8ce77: shr rdi, 0x20
    rdi = t198;

    // 0x180c8ce83: mov rax, qword ptr [rbp - 0x28]
    rax = v16713;

    // 0x180c8ce8b: mov bl, byte ptr [rbp - 2]
    rbx = t199;

    // 0x180c8ce8e: sub al, bl
    rax = t200;

    // 0x180c8ce90: mov rcx, rax
    rcx = v17132;

    // 0x180c8ce9a: add cl, bl
    rcx = t201;

    // 0x180c8ce9c: sub r15b, cl
    r15 = t202;

    // 0x180c8ce9f: mov eax, r15d
    rax = t203;

    // 0x180c8cea2: mul byte ptr [rbp - 0x88]
    rax = t204;

    // 0x180c8cea8: mov ebx, eax
    rbx = t205;

    // 0x180c8cec1: mov rax, qword ptr [rbp - 0x40]
    rax = v16865;

    // 0x180c8cec8: add rax, rdx
    rax = v17203;

    // 0x180c8cecb: sub rdi, rdx
    rdi = v17205;

    // 0x180c8ced2: add rdi, rax
    rdi = v17213;

    // 0x180c8ced5: mov rax, qword ptr [rbp - 0x20]
    rax = v16811;

    // 0x180c8cedd: sub al, cl
    rax = t206;

    // 0x180c8cedf: sub al, bl
    rax = t206;

    // 0x180c8cee1: mov rdx, rax
    rdx = v17258;

    // 0x180c8ceeb: sub r8b, cl
    r8 = t202;

    // 0x180c8ceee: sub r8b, bl
    r8 = t202;

    // 0x180c8cef1: sub r8b, al
    r8 = t202;

    // 0x180c8cef8: sub r10b, cl
    r10 = t206;

    // 0x180c8cefb: sub r10b, bl
    r10 = t206;

    // 0x180c8cefe: sub r10b, al
    r10 = t206;

    // 0x180c8cf01: mov eax, r8d
    rax = t207;

    // 0x180c8cf07: mul dl
    rax = t208;

    // 0x180c8cf09: mov r8d, eax
    r8 = t209;

    // 0x180c8cf0c: sub r10b, al
    r10 = t206;

    // 0x180c8cf0f: mov eax, r10d
    rax = t210;

    // 0x180c8cf12: mul dl
    rax = t211;

    // 0x180c8cf14: add cl, bl
    rcx = t201;

    // 0x180c8cf16: add cl, sil
    rcx = t201;

    // 0x180c8cf19: add cl, r8b
    rcx = t201;

    // 0x180c8cf1c: add cl, al
    rcx = t201;

    // 0x180c8cf25: mov rax, rdi
    rax = v17233;

    // 0x180c8cf87: mov rax, qword ptr [rbp - 0x198]
    rax = v15597;

    // 0x180c8cfaa: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v11996;

    // 0x180c8cfc9: add rdx, rsi
    rdx = v17548;

    // 0x180c8cfcc: mov rax, rdx
    rax = v17578;

    // 0x180c8cfed: mov rax, qword ptr [rbp - 0x18]
    rax = v16242;

    // 0x180c8cff1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16271;

    // 0x180c8cff5: sub rax, rsi
    rax = v17618;

    // 0x180c8d005: mov rdi, qword ptr [rbp - 0x68]
    rdi = v13765;

    // 0x180c8d00d: sub rax, rcx
    rax = v17622;

    // 0x180c8d010: mov rdx, rcx
    rdx = v17642;

    // 0x180c8d028: add r13, qword ptr [rbp - 0xa0]
    r13 = v17670;

    // 0x180c8d02f: add r13, qword ptr [rbp - 0x90]
    r13 = v17678;

    // 0x180c8d036: add r13, rsi
    r13 = v17686;

    // 0x180c8d039: add r13, rdx
    r13 = v17694;

    // 0x180c8d03c: add r13, rax
    r13 = v17702;

    // 0x180c8d053: mov r12, r11
    r12 = v16490;

    // 0x180c8d05d: pop rbp
    rbp = v9175;

    // 0x1803ca256: mov rbx, qword ptr [r12 + 0x199]
    rbx = t212;

    // 0x1809aa03e: mov rax, qword ptr [r12]
    rax = v13988;

    // 0x1811cf596: mov rbp, rsp
    rbp = v17831;

    // 0x1811cf599: sub rsp, 0x308
    rsp = 0x7fff001feb28;

    // 0x1811cf5a0: mov rsi, qword ptr [r12 + 0x80]
    rsi = v14735;

    // 0x1811cf5af: mov rdi, qword ptr [r12 + 0x199]
    rdi = v17792;

    // 0x1811cf5d5: imul r10, rsi
    r10 = t213;

    // 0x1811cf5ff: mov r9, qword ptr [r12 + 0xc0]
    r9 = v14775;

    // 0x1811cf611: imul r8, rsi
    r8 = t214;

    // 0x1811cf619: add r8, rsi
    r8 = t215;

    // 0x1811cf61c: sub r8, r9
    r8 = t216;

    // 0x1811cf626: mov rax, r8
    rax = v17945;

    // 0x1811cf629: sub rax, rdx
    rax = t217;

    // 0x1811cf636: add rsi, rax
    rsi = t218;

    // 0x1811cf639: imul rsi, rcx
    rsi = v17976;

    // 0x1811cf63d: mov r15, rcx
    r15 = v17925;

    // 0x1811cf651: mov rdi, r10
    rdi = v17890;

    // 0x1811cf654: xor rdi, rax
    rdi = t219;

    // 0x1811cf657: imul rdi, rax
    rdi = t220;

    // 0x1811cf65b: mov rcx, rdi
    rcx = v18012;

    // 0x1811cf65e: shr rcx, 0x3c
    rcx = t221;

    // 0x1811cf662: mov r13, rdi
    r13 = v18012;

    // 0x1811cf665: shr r13, 0x20
    r13 = t222;

    // 0x1811cf669: shr r13, cl
    r13 = t223;

    // 0x1811cf66c: add r9, r10
    r9 = t224;

    // 0x1811cf66f: add rdx, r9
    rdx = t225;

    // 0x1811cf672: add rdx, rsi
    rdx = t226;

    // 0x1811cf675: xor r13, rdi
    r13 = t227;

    // 0x1811cf678: imul r13, rax
    r13 = t228;

    // 0x1811cf686: mov rsi, r10
    rsi = v17890;

    // 0x1811cf689: xor r10, rdi
    r10 = t229;

    // 0x1811cf68c: imul r10, rdi
    r10 = t230;

    // 0x1811cf690: mov rcx, r10
    rcx = v18087;

    // 0x1811cf693: shr rcx, 0x3c
    rcx = t231;

    // 0x1811cf697: mov rax, r10
    rax = v18087;

    // 0x1811cf69a: shr rax, 0x20
    rax = t232;

    // 0x1811cf69e: shr rax, cl
    rax = t233;

    // 0x1811cf6ab: mov rbx, rsi
    rbx = v18078;

    // 0x1811cf6ae: mov r14, rsi
    r14 = v18078;

    // 0x1811cf6b5: xor rbx, r11
    rbx = t234;

    // 0x1811cf6b8: imul rbx, r11
    rbx = t235;

    // 0x1811cf6bc: mov rcx, rbx
    rcx = v18140;

    // 0x1811cf6bf: shr rcx, 0x3c
    rcx = t236;

    // 0x1811cf6c3: mov rsi, rbx
    rsi = v18140;

    // 0x1811cf6c6: shr rsi, 0x20
    rsi = t237;

    // 0x1811cf6ca: shr rsi, cl
    rsi = t238;

    // 0x1811cf6cd: xor rax, r10
    rax = t239;

    // 0x1811cf6d0: imul rax, rdi
    rax = t240;

    // 0x1811cf6d4: xor rsi, rbx
    rsi = t241;

    // 0x1811cf6d7: imul rsi, r11
    rsi = t242;

    // 0x1811cf6e5: mov r10, r14
    r10 = v18120;

    // 0x1811cf6e8: xor r10, rdi
    r10 = t243;

    // 0x1811cf6eb: imul r10, rdi
    r10 = t244;

    // 0x1811cf6ef: mov rcx, r10
    rcx = v18202;

    // 0x1811cf6f2: shr rcx, 0x3c
    rcx = t245;

    // 0x1811cf6f6: mov r11, r10
    r11 = v18202;

    // 0x1811cf6f9: shr r11, 0x20
    r11 = t246;

    // 0x1811cf6fd: shr r11, cl
    r11 = t247;

    // 0x1811cf700: xor r11, r10
    r11 = t248;

    // 0x1811cf703: imul r11, rdi
    r11 = t249;

    // 0x1811cf70e: xor rax, r13
    rax = t250;

    // 0x1811cf711: xor rsi, r13
    rsi = t251;

    // 0x1811cf714: xor r11, r13
    r11 = t252;

    // 0x1811cf729: setne r10b
    r10 = t253;

    // 0x1811cf734: sete dil
    rdi = t254;

    // 0x1811cf74e: setne r10b
    r10 = t255;

    // 0x1811cf75e: sete sil
    rsi = t256;

    // 0x1811cf779: setne r10b
    r10 = t257;

    // 0x1811cf784: sete cl
    rcx = t258;

    // 0x1811cf78a: mov eax, esi
    rax = t259;

    // 0x1811cf78c: and al, cl
    rax = t260;

    // 0x1811cf78e: movzx ecx, al
    rcx = t261;

    // 0x1811cf791: and ecx, edi
    rcx = t262;

    // 0x1811cf7a4: imul rax, rcx
    rax = t263;

    // 0x1811cf7a8: add rax, qword ptr [r12 + 0x50]
    rax = t264;

    // 0x1811cf7b4: mov al, byte ptr [r12 + 0x198]
    rax = t265;

    // 0x1811cf7c2: mov rax, qword ptr [r12]
    rax = v17771;

    // 0x1811cf7cd: mov rax, qword ptr [r12 + 8]
    rax = v14066;

    // 0x1811cf7d6: mov rax, qword ptr [r12 + 0x38]
    rax = v14375;

    // 0x1811cf7e2: mov rax, qword ptr [r12 + 0x78]
    rax = v14557;

    // 0x1811cf7fd: mov rax, qword ptr [r12 + 0xb8]
    rax = v14460;

    // 0x1811cf809: mov rax, qword ptr [r12 + 0xc8]
    rax = v15944;

    // 0x1811cf818: mov r10, qword ptr [r12 + 0xf0]
    r10 = v16342;

    // 0x1811cf824: mov rax, qword ptr [r12 + 0x120]
    rax = v16381;

    // 0x1811cf833: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16482;

    // 0x1811cf842: mov rax, qword ptr [r12 + 0x190]
    rax = v16682;

    // 0x1811cf86d: mov r11, qword ptr [rbp - 0x90]
    r11 = v17866;

    // 0x1811cf877: sub r8, rax
    r8 = t266;

    // 0x1811cf884: add rdx, r8
    rdx = t267;

    // 0x1811cf887: add rax, r9
    rax = t268;

    // 0x1811cf88a: mov rsi, rax
    rsi = v18652;

    // 0x1811cf8b2: imul rdx, r15
    rdx = v18644;

    // 0x1811cf8b6: add rsi, rdx
    rsi = t269;

    // 0x1811cf8e1: imul rsi, r10
    rsi = t270;

    // 0x1811cf8f5: and bl, sil
    rbx = t271;

    // 0x1811cfc86: mov cl, byte ptr [rbp - 0x80]
    rcx = t272;

    // 0x1811cfc89: shr eax, cl
    rax = t273;

    // 0x1811cfc8b: mov ecx, eax
    rcx = t273;

    // 0x1811cfc8d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18610;

    // 0x1811cfc91: and cl, sil
    rcx = t274;

    // 0x1811cfc94: lea edx, [rax + rsi]
    rdx = t273;

    // 0x1811cfc97: mov r8, rsi
    r8 = v20264;

    // 0x1811cfc9a: mov ebx, edx
    rbx = t273;

    // 0x1811cfc9c: lea esi, [rcx + rcx]
    rsi = t275;

    // 0x1811cfc9f: sub dl, sil
    rdx = t276;

    // 0x1811cfcac: and bl, 0x1f
    rbx = t277;

    // 0x1811cfcb6: shr al, 5
    rax = t278;

    // 0x1811cfcb9: shr cl, 4
    rcx = t274;

    // 0x1811cfcc2: adc al, sil
    rax = t279;

    // 0x1811cfcc5: and dl, 0x1f
    rdx = t280;

    // 0x1811cfcca: sbb al, cl
    rax = t281;

    // 0x1811cfccc: shl al, 5
    rax = t282;

    // 0x1811cfccf: or al, dl
    rax = t283;

    // 0x1811cfcdb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18714;

    // 0x1811cfcee: mov rdi, qword ptr [rbp - 0x90]
    rdi = v17866;

    // 0x1811cfd73: mov r10, rsi
    r10 = v20522;

    // 0x1811cfd93: mov r11, rsi
    r11 = v20551;

    // 0x1811cfdfb: mov rsi, qword ptr [rbp - 8]
    rsi = v18478;

    // 0x1811cfdff: mov rax, rsi
    rax = v20675;

    // 0x1811cfe02: sub rax, rbx
    rax = t284;

    // 0x1811cfe10: mov rdx, rcx
    rdx = v20418;

    // 0x1811cfe13: mov eax, esi
    rax = t285;

    // 0x1811cfe1a: and eax, ecx
    rax = t286;

    // 0x1811cfe1c: mov r11d, eax
    r11 = t286;

    // 0x1811cfe25: lea eax, [rsi + 8]
    rax = t287;

    // 0x1811cfe28: and eax, ecx
    rax = t288;

    // 0x1811cfe2a: mov r14, rsi
    r14 = v20675;

    // 0x1811cfe2d: mov r13, rsi
    r13 = v20675;

    // 0x1811cfe30: shr r14, 0x16
    r14 = t289;

    // 0x1811cfe34: mov esi, r14d
    rsi = t290;

    // 0x1811cfe37: and esi, ecx
    rsi = t291;

    // 0x1811cfe39: mov r10d, esi
    r10 = t291;

    // 0x1811cfe4b: mov esi, r14d
    rsi = t292;

    // 0x1811cfe4e: adc esi, 0
    rsi = t293;

    // 0x1811cfe51: mov ecx, esi
    rcx = t293;

    // 0x1811cfe53: shl rsi, 0x16
    rsi = t294;

    // 0x1811cfe57: or rsi, rax
    rsi = t295;

    // 0x1811cfe5a: and ecx, r12d
    rcx = t296;

    // 0x1811cfe5d: mov r11, r13
    r11 = v20739;

    // 0x1811cfe60: shr r11, 0x2c
    r11 = t297;

    // 0x1811cfe67: mov eax, r11d
    rax = t298;

    // 0x1811cfe71: adc eax, 0
    rax = t299;

    // 0x1811cfe74: shl rax, 0x2c
    rax = t300;

    // 0x1811cfe82: and rsi, r10
    rsi = t301;

    // 0x1811cfe85: sub rsi, rbx
    rsi = t302;

    // 0x1811cfe88: add rsi, rax
    rsi = t303;

    // 0x1811cfea8: lea eax, [r13 + 0xc]
    rax = t304;

    // 0x1811cfeac: and eax, r12d
    rax = t305;

    // 0x1811cfeb4: setb cl
    rcx = t306;

    // 0x1811cfeb7: lea esi, [rcx + r14]
    rsi = t307;

    // 0x1811cfebb: mov r12, r14
    r12 = v20741;

    // 0x1811cfec2: mov rdi, rsi
    rdi = v20954;

    // 0x1811cfec5: shl rdi, 0x16
    rdi = t308;

    // 0x1811cfec9: or rdi, rax
    rdi = t309;

    // 0x1811cfed4: sete al
    rax = t310;

    // 0x1811cfed7: and eax, ecx
    rax = t311;

    // 0x1811cfed9: add eax, r11d
    rax = t312;

    // 0x1811cfedc: shl rax, 0x2c
    rax = t313;

    // 0x1811cfee0: and rdi, r10
    rdi = t314;

    // 0x1811cfee3: sub rdi, rbx
    rdi = t315;

    // 0x1811cfee6: add rdi, rax
    rdi = t316;

    // 0x1811cfee9: mov r11, rdi
    r11 = v21040;

    // 0x1811cfeec: mov esi, dword ptr [r8 + rbx]
    rsi = t317;

    // 0x1811cfef0: mov ecx, dword ptr [r15 + rbx]
    rcx = t318;

    // 0x1811cfef4: mov r14d, ecx
    r14 = t318;

    // 0x1811cfef7: and r14d, esi
    r14 = t319;

    // 0x1811cfefa: lea eax, [rcx + rsi]
    rax = t320;

    // 0x1811cfefd: mov r10, rsi
    r10 = v21051;

    // 0x1811cff00: mov rdi, rcx
    rdi = v21054;

    // 0x1811cff0a: mov ecx, eax
    rcx = t320;

    // 0x1811cff0c: sub eax, r14d
    rax = t321;

    // 0x1811cff0f: sub eax, r14d
    rax = t322;

    // 0x1811cff18: mov r8d, eax
    r8 = t322;

    // 0x1811cff1b: and r8d, r15d
    r8 = t323;

    // 0x1811cff1e: mov esi, eax
    rsi = t322;

    // 0x1811cff20: add esi, r15d
    rsi = t324;

    // 0x1811cff23: mov r15d, edi
    r15 = t318;

    // 0x1811cff26: shr r15d, 0x12
    r15 = t325;

    // 0x1811cff31: mov edi, r10d
    rdi = t317;

    // 0x1811cff34: shr edi, 0x12
    rdi = t326;

    // 0x1811cff37: add edi, r15d
    rdi = t327;

    // 0x1811cff3a: shr r14d, 0x11
    r14 = t328;

    // 0x1811cff3e: sub edi, r14d
    rdi = t329;

    // 0x1811cff4c: mov r11, rdx
    r11 = v20702;

    // 0x1811cff56: mov r14d, r10d
    r14 = t317;

    // 0x1811cff5e: and r14d, edx
    r14 = t330;

    // 0x1811cff61: and ecx, edx
    rcx = t331;

    // 0x1811cff63: mov r15d, eax
    r15 = t322;

    // 0x1811cff66: and r15d, edx
    r15 = t332;

    // 0x1811cff69: add r8d, r8d
    r8 = t333;

    // 0x1811cff6c: and esi, edx
    rsi = t334;

    // 0x1811cff74: neg r8d
    r8 = t335;

    // 0x1811cff7a: adc di, 0
    rdi = t336;

    // 0x1811cff81: sbb di, 0
    rdi = t337;

    // 0x1811cff85: lea edx, [rax + r8]
    rdx = t338;

    // 0x1811cff89: add edx, 0xb340
    rdx = t339;

    // 0x1811cff8f: mov eax, edi
    rax = t340;

    // 0x1811cff91: and eax, 0x10d6
    rax = t341;

    // 0x1811cff96: and edx, r10d
    rdx = t342;

    // 0x1811cffa4: seta cl
    rcx = t343;

    // 0x1811cffaa: lea eax, [rcx + rax*2]
    rax = t344;

    // 0x1811cffad: adc di, 0
    rdi = t345;

    // 0x1811cffb1: sub edi, eax
    rdi = t346;

    // 0x1811cffb3: shl edi, 0x12
    rdi = t347;

    // 0x1811cffbd: lea eax, [r13 + 0x10]
    rax = t348;

    // 0x1811cffc6: and eax, esi
    rax = t349;

    // 0x1811cffce: mov edx, r12d
    rdx = t350;

    // 0x1811cffd1: adc edx, 0
    rdx = t351;

    // 0x1811cffd4: mov ecx, edx
    rcx = t351;

    // 0x1811cffd6: shl rdx, 0x16
    rdx = t352;

    // 0x1811cffda: or rdx, rax
    rdx = t353;

    // 0x1811cffdd: and ecx, esi
    rcx = t354;

    // 0x1811cffe5: mov rax, qword ptr [rbp - 0xb0]
    rax = v20816;

    // 0x1811cffec: adc eax, 0
    rax = t355;

    // 0x1811cffef: shl rax, 0x2c
    rax = t356;

    // 0x1811cfffd: and rdx, rcx
    rdx = t357;

    // 0x1811d0000: sub rdx, rbx
    rdx = t358;

    // 0x1811d0003: add rdx, rax
    rdx = t359;

    // 0x1811d0006: mov rdi, rdx
    rdi = v21508;

    // 0x1811d0009: mov esi, dword ptr [r9 + rbx]
    rsi = t360;

    // 0x1811d000d: mov eax, r13d
    rax = t361;

    // 0x1811d0010: shr eax, 2
    rax = t362;

    // 0x1811d0018: and eax, edx
    rax = t363;

    // 0x1811d001a: mov ecx, r13d
    rcx = t364;

    // 0x1811d001d: shr ecx, 0xd
    rcx = t365;

    // 0x1811d0020: and ecx, edx
    rcx = t366;

    // 0x1811d0022: imul edx, ecx, 0x439
    rdx = t367;

    // 0x1811d002f: shl edx, 0xb
    rdx = t368;

    // 0x1811d0032: mov r8, rdx
    r8 = v21578;

    // 0x1811d003c: imul r9d, eax, 0x1b6
    r9 = t369;

    // 0x1811d0043: mov edx, r9d
    rdx = t369;

    // 0x1811d0046: shl edx, 0xb
    rdx = t370;

    // 0x1811d0050: imul r12d, eax, 0x439
    r12 = t371;

    // 0x1811d0057: lea r10d, [rdx + r12]
    r10 = t372;

    // 0x1811d0062: mov r14d, r10d
    r14 = t372;

    // 0x1811d0065: add r10d, r8d
    r10 = t373;

    // 0x1811d006f: mov rdx, rsi
    rdx = v21519;

    // 0x1811d0072: and esi, r10d
    rsi = t374;

    // 0x1811d0075: add esi, esi
    rsi = t375;

    // 0x1811d0077: lea r13d, [rdx + r10]
    r13 = t376;

    // 0x1811d007b: mov ebx, r13d
    rbx = t376;

    // 0x1811d007e: sub r13d, esi
    r13 = t377;

    // 0x1811d008c: mov esi, edx
    rsi = t360;

    // 0x1811d008e: mov rdi, rdx
    rdi = v21665;

    // 0x1811d0097: and esi, r11d
    rsi = t378;

    // 0x1811d00a0: and r14d, r8d
    r14 = t379;

    // 0x1811d00a3: and r10d, r8d
    r10 = t380;

    // 0x1811d00a6: and ebx, r11d
    rbx = t381;

    // 0x1811d00ae: mov r15d, r13d
    r15 = t377;

    // 0x1811d00b1: and r15d, 0x1db44
    r15 = t382;

    // 0x1811d00b8: add r15d, r15d
    r15 = t383;

    // 0x1811d00bb: neg r15d
    r15 = t384;

    // 0x1811d00be: lea r8d, [r15 + r13]
    r8 = t385;

    // 0x1811d00c2: add r8d, 0x3db44
    r8 = t386;

    // 0x1811d00cd: mov r15d, r13d
    r15 = t377;

    // 0x1811d00d0: and r13d, edx
    r13 = t387;

    // 0x1811d00d3: add r15d, 0x3db44
    r15 = t388;

    // 0x1811d00da: and r15d, edx
    r15 = t389;

    // 0x1811d00dd: mov r8d, edi
    r8 = t360;

    // 0x1811d00e0: mov r11, rdi
    r11 = v21715;

    // 0x1811d00ea: shr r8d, 0x12
    r8 = t390;

    // 0x1811d00f0: adc r8w, 0
    r8 = t391;

    // 0x1811d00f5: imul eax, eax, 0x1ea
    rax = t392;

    // 0x1811d00fb: imul ecx, ecx, 0x1b6
    rcx = t393;

    // 0x1811d0101: add ecx, eax
    rcx = t394;

    // 0x1811d0103: mov edx, r10d
    rdx = t380;

    // 0x1811d0106: shr edx, 0x12
    rdx = t395;

    // 0x1811d0109: shr r9d, 0xb
    r9 = t396;

    // 0x1811d010d: mov rsi, qword ptr [rbp - 8]
    rsi = v18478;

    // 0x1811d0111: shr rsi, 0x18
    rsi = t397;

    // 0x1811d011a: and esi, eax
    rsi = t398;

    // 0x1811d011c: imul esi, esi, 0x439
    rsi = t399;

    // 0x1811d0122: mov rdi, qword ptr [rbp - 0x88]
    rdi = v21562;

    // 0x1811d0129: shr edi, 0xb
    rdi = t400;

    // 0x1811d0131: seta al
    rax = t401;

    // 0x1811d0134: add esi, ecx
    rsi = t402;

    // 0x1811d0136: add edi, r9d
    rdi = t403;

    // 0x1811d0139: add edi, esi
    rdi = t404;

    // 0x1811d0145: adc edi, eax
    rdi = t405;

    // 0x1811d0147: mov eax, edi
    rax = t405;

    // 0x1811d0150: shl eax, 4
    rax = t406;

    // 0x1811d0153: or eax, edx
    rax = t407;

    // 0x1811d0155: mov ecx, r10d
    rcx = t380;

    // 0x1811d0158: shr ecx, 0x11
    rcx = t408;

    // 0x1811d015b: mov edx, edi
    rdx = t405;

    // 0x1811d015d: shl edx, 5
    rdx = t409;

    // 0x1811d0160: or edx, ecx
    rdx = t410;

    // 0x1811d0162: mov ecx, r11d
    rcx = t360;

    // 0x1811d0165: shr ecx, 0x11
    rcx = t411;

    // 0x1811d0168: and edx, ecx
    rdx = t412;

    // 0x1811d016a: sub r8d, edx
    r8 = t413;

    // 0x1811d016d: add r8d, eax
    r8 = t414;

    // 0x1811d0170: mov eax, r13d
    rax = t387;

    // 0x1811d0173: shr eax, 0x11
    rax = t415;

    // 0x1811d0179: sbb r8w, 0
    r8 = t416;

    // 0x1811d017e: lea eax, [rax + r8*2]
    rax = t417;

    // 0x1811d0182: and eax, 0xe4d
    rax = t418;

    // 0x1811d0187: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21787;

    // 0x1811d0190: and ecx, edx
    rcx = t419;

    // 0x1811d0199: adc ax, 0
    rax = t420;

    // 0x1811d01a0: adc r8w, 0
    r8 = t421;

    // 0x1811d01a5: sub r8d, eax
    r8 = t422;

    // 0x1811d01a8: shl r8d, 0x12
    r8 = t423;

    // 0x1811d01b3: mov r14, qword ptr [rbp - 8]
    r14 = v18478;

    // 0x1811d01b7: lea eax, [r14 + 0x14]
    rax = t424;

    // 0x1811d01c0: and eax, ecx
    rax = t425;

    // 0x1811d01c7: setb cl
    rcx = t426;

    // 0x1811d01ca: mov r13, qword ptr [rbp - 0x80]
    r13 = v20741;

    // 0x1811d01ce: lea edx, [rcx + r13]
    rdx = t427;

    // 0x1811d01d2: mov rsi, rdx
    rsi = v22263;

    // 0x1811d01d5: shl rsi, 0x16
    rsi = t428;

    // 0x1811d01d9: or rsi, rax
    rsi = t429;

    // 0x1811d01e4: sete al
    rax = t430;

    // 0x1811d01e7: and eax, ecx
    rax = t431;

    // 0x1811d01e9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v20816;

    // 0x1811d01f0: add eax, ebx
    rax = t432;

    // 0x1811d01f2: shl rax, 0x2c
    rax = t433;

    // 0x1811d0200: and rsi, rcx
    rsi = t434;

    // 0x1811d0207: sub rsi, rcx
    rsi = t435;

    // 0x1811d020a: add rsi, rax
    rsi = t436;

    // 0x1811d020d: mov r8, rsi
    r8 = v22342;

    // 0x1811d0210: mov rax, qword ptr [rbp - 0x28]
    rax = v20630;

    // 0x1811d0214: mov edx, dword ptr [rax + rcx]
    rdx = t437;

    // 0x1811d0217: mov rax, qword ptr [rbp - 0xe0]
    rax = v20645;

    // 0x1811d021e: mov esi, dword ptr [rax + rcx]
    rsi = t438;

    // 0x1811d0221: mov eax, esi
    rax = t438;

    // 0x1811d0223: mov rcx, rdx
    rcx = v22355;

    // 0x1811d0226: and eax, ecx
    rax = t439;

    // 0x1811d0228: add edx, esi
    rdx = t440;

    // 0x1811d022a: mov r11, rsi
    r11 = v22360;

    // 0x1811d0231: mov r12, rcx
    r12 = v22364;

    // 0x1811d023b: mov esi, edx
    rsi = t440;

    // 0x1811d023d: sub edx, eax
    rdx = t441;

    // 0x1811d023f: sub edx, eax
    rdx = t442;

    // 0x1811d0246: mov r9d, edx
    r9 = t442;

    // 0x1811d0249: and r9d, edi
    r9 = t443;

    // 0x1811d024c: mov ecx, edx
    rcx = t442;

    // 0x1811d024e: add ecx, edi
    rcx = t444;

    // 0x1811d0250: mov r15, qword ptr [rbp - 0x230]
    r15 = v20702;

    // 0x1811d0262: mov edi, r11d
    rdi = t438;

    // 0x1811d026b: and edi, r10d
    rdi = t445;

    // 0x1811d026e: and esi, r10d
    rsi = t446;

    // 0x1811d0271: mov r8d, edx
    r8 = t442;

    // 0x1811d0274: and r8d, r10d
    r8 = t447;

    // 0x1811d0277: add r9d, r9d
    r9 = t448;

    // 0x1811d027a: and ecx, r10d
    rcx = t449;

    // 0x1811d027d: neg r9d
    r9 = t450;

    // 0x1811d0280: shr r11d, 0x12
    r11 = t451;

    // 0x1811d0284: shr r12d, 0x12
    r12 = t452;

    // 0x1811d0288: shr eax, 0x11
    rax = t453;

    // 0x1811d028e: adc ax, 0
    rax = t454;

    // 0x1811d0294: lea esi, [rdx + r9 + 0x113b1]
    rsi = t455;

    // 0x1811d029c: adc r12w, r11w
    r12 = t456;

    // 0x1811d02a0: sub r12d, eax
    r12 = t457;

    // 0x1811d02a3: mov eax, r12d
    rax = t457;

    // 0x1811d02a6: and eax, 0x16ad
    rax = t458;

    // 0x1811d02ab: and esi, r10d
    rsi = t459;

    // 0x1811d02b9: seta dl
    rdx = t460;

    // 0x1811d02bf: lea eax, [rdx + rax*2]
    rax = t461;

    // 0x1811d02c2: adc r12w, 0
    r12 = t462;

    // 0x1811d02c7: sub r12d, eax
    r12 = t463;

    // 0x1811d02ca: shl r12d, 0x12
    r12 = t464;

    // 0x1811d02d5: lea eax, [r14 + 0x18]
    rax = t465;

    // 0x1811d02de: and eax, esi
    rax = t466;

    // 0x1811d02e6: mov edx, r13d
    rdx = t467;

    // 0x1811d02e9: adc edx, 0
    rdx = t468;

    // 0x1811d02ec: mov ecx, edx
    rcx = t468;

    // 0x1811d02ee: shl rdx, 0x16
    rdx = t469;

    // 0x1811d02f2: or rdx, rax
    rdx = t470;

    // 0x1811d02f5: and ecx, esi
    rcx = t471;

    // 0x1811d02fd: mov eax, ebx
    rax = t472;

    // 0x1811d02ff: adc eax, 0
    rax = t473;

    // 0x1811d0302: shl rax, 0x2c
    rax = t474;

    // 0x1811d0310: and rdx, rcx
    rdx = t475;

    // 0x1811d0317: sub rdx, rbx
    rdx = t476;

    // 0x1811d031a: add rdx, rax
    rdx = t477;

    // 0x1811d031d: mov r11, rdx
    r11 = v22789;

    // 0x1811d0320: mov rax, qword ptr [rbp - 0x48]
    rax = v20660;

    // 0x1811d0324: mov r12d, dword ptr [rax + rbx]
    r12 = t478;

    // 0x1811d035d: mov rdi, rax
    rdi = v22841;

    // 0x1811d0398: mov edi, r12d
    rdi = t478;

    // 0x1811d039f: lea ecx, [r12 + rbx]
    rcx = t478;

    // 0x1811d03aa: mov esi, ecx
    rsi = t478;

    // 0x1811d03ac: sub ecx, edi
    rcx = t478;

    // 0x1811d03b9: mov edi, r12d
    rdi = t478;

    // 0x1811d03c5: and edi, edx
    rdi = t479;

    // 0x1811d03d3: and esi, edx
    rsi = t480;

    // 0x1811d03d5: mov r15d, ecx
    r15 = t478;

    // 0x1811d03d8: and r15d, edx
    r15 = t481;

    // 0x1811d03db: mov r13d, ecx
    r13 = t478;

    // 0x1811d03e3: and r13d, edx
    r13 = t482;

    // 0x1811d03e6: add r13d, r13d
    r13 = t483;

    // 0x1811d03e9: mov r11d, ecx
    r11 = t478;

    // 0x1811d03ec: add r11d, edx
    r11 = t484;

    // 0x1811d03f4: and r11d, edx
    r11 = t485;

    // 0x1811d03f7: neg r13d
    r13 = t486;

    // 0x1811d03fa: shr r12d, 0x12
    r12 = t487;

    // 0x1811d0400: adc r12w, 0
    r12 = t488;

    // 0x1811d0408: lea r15d, [rcx + r13 + 0x13f78]
    r15 = t489;

    // 0x1811d0410: sbb r12w, 0
    r12 = t488;

    // 0x1811d0489: mov rcx, qword ptr [rbp - 0x48]
    rcx = v22802;

    // 0x1811d048d: shr ecx, 0x11
    rcx = t490;

    // 0x1811d0497: and r15d, ecx
    r15 = t491;

    // 0x1811d04a6: seta cl
    rcx = t492;

    // 0x1811d04a9: sub r12d, edx
    r12 = t493;

    // 0x1811d04ac: lea edx, [r12 + rax]
    rdx = t493;

    // 0x1811d04b0: and edx, 0x1422
    rdx = t494;

    // 0x1811d04be: adc r12w, ax
    r12 = t495;

    // 0x1811d04c2: lea eax, [rcx + rdx*2]
    rax = t496;

    // 0x1811d04c5: sub r12d, eax
    r12 = t497;

    // 0x1811d04c8: mov rax, qword ptr [rbp - 8]
    rax = v18478;

    // 0x1811d04cc: add eax, 0x1c
    rax = t498;

    // 0x1811d04cf: shl r12d, 0x12
    r12 = t499;

    // 0x1811d04df: and eax, esi
    rax = t500;

    // 0x1811d04e7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v20741;

    // 0x1811d04eb: adc edx, 0
    rdx = t501;

    // 0x1811d04ee: mov ecx, edx
    rcx = t501;

    // 0x1811d04f0: shl rdx, 0x16
    rdx = t502;

    // 0x1811d04f4: or rdx, rax
    rdx = t503;

    // 0x1811d04f7: and ecx, esi
    rcx = t504;

    // 0x1811d04ff: mov rax, qword ptr [rbp - 0xb0]
    rax = v20816;

    // 0x1811d0506: adc eax, 0
    rax = t505;

    // 0x1811d0509: shl rax, 0x2c
    rax = t506;

    // 0x1811d050d: mov rcx, rax
    rcx = v23517;

    // 0x1811d051a: and rdx, rax
    rdx = t507;

    // 0x1811d0521: sub rdx, rax
    rdx = t508;

    // 0x1811d0524: add rdx, rcx
    rdx = t509;

    // 0x1811d0527: mov r9, rdx
    r9 = v23545;

    // 0x1811d0534: mov r15, qword ptr [rbp - 0x90]
    r15 = v17866;

    // 0x1811d055c: mov rax, qword ptr [rbp - 0x60]
    rax = v18078;

    // 0x1811d0560: xor rax, rdx
    rax = t510;

    // 0x1811d0563: imul rax, rdx
    rax = t511;

    // 0x1811d0567: mov rcx, rax
    rcx = v23598;

    // 0x1811d056a: shr rcx, 0x3c
    rcx = t512;

    // 0x1811d056e: mov rsi, rax
    rsi = v23598;

    // 0x1811d0571: shr rsi, 0x20
    rsi = t513;

    // 0x1811d0575: shr rsi, cl
    rsi = t514;

    // 0x1811d0578: xor rsi, rax
    rsi = t515;

    // 0x1811d057b: mov r8, rsi
    r8 = v23627;

    // 0x1811d0588: mov r10, qword ptr [rbp - 0x38]
    r10 = v18530;

    // 0x1811d058c: mov rdi, r10
    rdi = v23638;

    // 0x1811d058f: xor rdi, rsi
    rdi = t516;

    // 0x1811d0592: imul rdi, rsi
    rdi = t517;

    // 0x1811d0596: mov rcx, rdi
    rcx = v23649;

    // 0x1811d0599: shr rcx, 0x3c
    rcx = t518;

    // 0x1811d059d: mov rax, rdi
    rax = v23649;

    // 0x1811d05a0: shr rax, 0x20
    rax = t519;

    // 0x1811d05a4: shr rax, cl
    rax = t520;

    // 0x1811d05a7: imul r8, rdx
    r8 = t521;

    // 0x1811d05ab: xor r8, qword ptr [rbp - 0x150]
    r8 = t522;

    // 0x1811d05b9: xor rax, rdi
    rax = t523;

    // 0x1811d05bc: imul rax, rsi
    rax = t524;

    // 0x1811d05ca: mov rsi, r10
    rsi = v23638;

    // 0x1811d05cd: mov r11, r10
    r11 = v23638;

    // 0x1811d05d0: xor rsi, rdx
    rsi = t525;

    // 0x1811d05d3: imul rsi, rdx
    rsi = t526;

    // 0x1811d05d7: mov rcx, rsi
    rcx = v23724;

    // 0x1811d05da: shr rcx, 0x3c
    rcx = t527;

    // 0x1811d05de: mov rdi, rsi
    rdi = v23724;

    // 0x1811d05e1: shr rdi, 0x20
    rdi = t528;

    // 0x1811d05e5: shr rdi, cl
    rdi = t529;

    // 0x1811d05e8: xor rdi, rsi
    rdi = t530;

    // 0x1811d05eb: imul rdi, rdx
    rdi = t531;

    // 0x1811d05ef: mov r12, qword ptr [rbp - 0x230]
    r12 = v20702;

    // 0x1811d0608: add rdx, r8
    rdx = t532;

    // 0x1811d060b: imul rdx, qword ptr [rbp - 0x128]
    rdx = t533;

    // 0x1811d0613: mov r10, qword ptr [rbp - 0x270]
    r10 = v17925;

    // 0x1811d062a: sub rsi, rdx
    rsi = t534;

    // 0x1811d0637: imul rsi, rcx
    rsi = v23808;

    // 0x1811d063b: xor rdi, rax
    rdi = t535;

    // 0x1811d0648: xor rcx, rdi
    rcx = t536;

    // 0x1811d0652: sete bl
    rbx = t537;

    // 0x1811d0662: mov r8, r11
    r8 = v23715;

    // 0x1811d0665: xor r8, rdi
    r8 = t538;

    // 0x1811d0668: imul r8, rdi
    r8 = t539;

    // 0x1811d066c: mov rcx, r8
    rcx = v23877;

    // 0x1811d066f: shr rcx, 0x3c
    rcx = t540;

    // 0x1811d0673: mov r9, r8
    r9 = v23877;

    // 0x1811d0676: shr r9, 0x20
    r9 = t541;

    // 0x1811d067a: shr r9, cl
    r9 = t542;

    // 0x1811d067d: xor r9, r8
    r9 = t543;

    // 0x1811d0680: imul r9, rdi
    r9 = t544;

    // 0x1811d0684: xor r9, rax
    r9 = t545;

    // 0x1811d0691: xor rcx, r9
    rcx = t546;

    // 0x1811d069b: sete r14b
    r14 = t547;

    // 0x1811d06a3: movabs rdi, 0x6a4e2c76b727758b
    rdi = 0x6a4e2c76b727758b;

    // 0x1811d06ad: mov r8, r11
    r8 = v23715;

    // 0x1811d06b0: xor r8, rdi
    r8 = t548;

    // 0x1811d06b3: imul r8, rdi
    r8 = t549;

    // 0x1811d06b7: mov rcx, r8
    rcx = v23961;

    // 0x1811d06ba: shr rcx, 0x3c
    rcx = t550;

    // 0x1811d06be: mov r9, r8
    r9 = v23961;

    // 0x1811d06c1: shr r9, 0x20
    r9 = t551;

    // 0x1811d06c5: shr r9, cl
    r9 = t552;

    // 0x1811d06c8: xor r9, r8
    r9 = t553;

    // 0x1811d06cb: imul r9, rdi
    r9 = t554;

    // 0x1803ccaca: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803ccacf;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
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
    *(uint8_t*)0x7fff001fee7f = t562;
    *(uint8_t*)0x7fff001fee7e = t563;
    *(uint8_t*)0x7fff001fee7d = t564;
    *(uint8_t*)0x7fff001fee7c = t565;
    *(uint8_t*)0x7fff001fee7b = t566;
    *(uint8_t*)0x7fff001fee7a = t567;
    *(uint8_t*)0x7fff001fee79 = t568;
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
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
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
    *(uint8_t*)0x7fff001feebf = t576;
    *(uint8_t*)0x7fff001feebe = t577;
    *(uint8_t*)0x7fff001feebd = t578;
    *(uint8_t*)0x7fff001feebc = t579;
    *(uint8_t*)0x7fff001feebb = t580;
    *(uint8_t*)0x7fff001feeba = t581;
    *(uint8_t*)0x7fff001feeb9 = t582;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t583;
    *(uint8_t*)0x7fff001feec6 = t584;
    *(uint8_t*)0x7fff001feec5 = t585;
    *(uint8_t*)0x7fff001feec4 = t586;
    *(uint8_t*)0x7fff001feec3 = t587;
    *(uint8_t*)0x7fff001feec2 = t588;
    *(uint8_t*)0x7fff001feec1 = t589;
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
    *(uint8_t*)0x7fff001feee7 = t590;
    *(uint8_t*)0x7fff001feee6 = t591;
    *(uint8_t*)0x7fff001feee5 = t592;
    *(uint8_t*)0x7fff001feee4 = t593;
    *(uint8_t*)0x7fff001feee3 = t594;
    *(uint8_t*)0x7fff001feee2 = t595;
    *(uint8_t*)0x7fff001feee1 = t596;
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
    *(uint8_t*)0x7fff001feeff = t597;
    *(uint8_t*)0x7fff001feefe = t598;
    *(uint8_t*)0x7fff001feefd = t599;
    *(uint8_t*)0x7fff001feefc = t600;
    *(uint8_t*)0x7fff001feefb = t601;
    *(uint8_t*)0x7fff001feefa = t602;
    *(uint8_t*)0x7fff001feef9 = t603;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t604;
    *(uint8_t*)0x7fff001fef0e = t605;
    *(uint8_t*)0x7fff001fef0d = t606;
    *(uint8_t*)0x7fff001fef0c = t607;
    *(uint8_t*)0x7fff001fef0b = t608;
    *(uint8_t*)0x7fff001fef0a = t609;
    *(uint8_t*)0x7fff001fef09 = t610;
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
    *(uint8_t*)0x7fff001fef37 = t611;
    *(uint8_t*)0x7fff001fef36 = t612;
    *(uint8_t*)0x7fff001fef35 = t613;
    *(uint8_t*)0x7fff001fef34 = t614;
    *(uint8_t*)0x7fff001fef33 = t615;
    *(uint8_t*)0x7fff001fef32 = t616;
    *(uint8_t*)0x7fff001fef31 = t617;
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
    *(uint8_t*)0x7fff001fef67 = t618;
    *(uint8_t*)0x7fff001fef66 = t619;
    *(uint8_t*)0x7fff001fef65 = t620;
    *(uint8_t*)0x7fff001fef64 = t621;
    *(uint8_t*)0x7fff001fef63 = t622;
    *(uint8_t*)0x7fff001fef62 = t623;
    *(uint8_t*)0x7fff001fef61 = t624;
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
    *(uint8_t*)0x7fff001fef7f = t625;
    *(uint8_t*)0x7fff001fef7e = t626;
    *(uint8_t*)0x7fff001fef7d = t627;
    *(uint8_t*)0x7fff001fef7c = t628;
    *(uint8_t*)0x7fff001fef7b = t629;
    *(uint8_t*)0x7fff001fef7a = t630;
    *(uint8_t*)0x7fff001fef79 = t631;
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
    *(uint8_t*)0x7fff001fefbf = t632;
    *(uint8_t*)0x7fff001fefbe = t633;
    *(uint8_t*)0x7fff001fefbd = t634;
    *(uint8_t*)0x7fff001fefbc = t635;
    *(uint8_t*)0x7fff001fefbb = t636;
    *(uint8_t*)0x7fff001fefba = t637;
    *(uint8_t*)0x7fff001fefb9 = t638;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ccad9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18134d934: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18134d942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18134d954: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18134d966: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18134d97b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180e74c1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t632;
    *(uint8_t*)0x7fff001fee36 = t633;
    *(uint8_t*)0x7fff001fee35 = t634;
    *(uint8_t*)0x7fff001fee34 = t635;
    *(uint8_t*)0x7fff001fee33 = t636;
    *(uint8_t*)0x7fff001fee32 = t637;
    *(uint8_t*)0x7fff001fee31 = t638;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e74c4b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x97db90109ae3d267;

    // 0x180e74c5e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x97db90109ae3d268;

    // 0x180e74c6f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2879;

    // 0x180e74c80: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x180e74c9b: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2877;

    // 0x180e74d04: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3062;

    // 0x180e74d1c: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x180e74d33: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3107;

    // 0x180e74d4a: cmp r8, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x180e74d50: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t640;
    *(uint8_t*)0x7fff001fee2c = t640;

    // 0x180e74d60: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t641;
    *(uint8_t*)0x7fff001fedb6 = t642;
    *(uint8_t*)0x7fff001fedb5 = t643;
    *(uint8_t*)0x7fff001fedb4 = t644;
    *(uint8_t*)0x7fff001fedb3 = t645;
    *(uint8_t*)0x7fff001fedb2 = t646;
    *(uint8_t*)0x7fff001fedb1 = t647;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x180e74d86: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t648;
    *(uint8_t*)0x7fff001fedc6 = t649;
    *(uint8_t*)0x7fff001fedc5 = t650;
    *(uint8_t*)0x7fff001fedc4 = t651;
    *(uint8_t*)0x7fff001fedc3 = t652;
    *(uint8_t*)0x7fff001fedc2 = t653;
    *(uint8_t*)0x7fff001fedc1 = t654;
    *(uint64_t*)0x7fff001fedc0 = v3143;

    // 0x180e74d94: cmp r10, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x180e74d9a: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t656;
    *(uint8_t*)0x7fff001fee2b = t656;

    // 0x180e74dd3: cmp r10, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x180e74ddf: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t658;
    *(uint8_t*)0x7fff001fee2d = t658;

    // 0x180e74def: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x180e74df3: movzx edi, bl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x180e74df6: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = t661;
    *(uint8_t*)0x7fff001fed52 = t662;
    *(uint8_t*)0x7fff001fed51 = t663;
    *(uint32_t*)0x7fff001fed50 = v3368;

    // 0x180e74e00: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3380;

    // 0x180e74e10: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3407;

    // 0x180e74e2f: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180e74e3b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3452;

    // 0x180e74e55: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v3471;

    // 0x180e74e62: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v3490;

    // 0x180e74e6d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3505;

    // 0x180e74e79: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t671;
    *(uint8_t*)0x7fff001fecf6 = t672;
    *(uint8_t*)0x7fff001fecf5 = t673;
    *(uint8_t*)0x7fff001fecf4 = t674;
    *(uint8_t*)0x7fff001fecf3 = t675;
    *(uint8_t*)0x7fff001fecf2 = t676;
    *(uint8_t*)0x7fff001fecf1 = t677;
    *(uint64_t*)0x7fff001fecf0 = v3518;

    // 0x180e74e88: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t678;
    *(uint8_t*)0x7fff001fece6 = t679;
    *(uint8_t*)0x7fff001fece5 = t680;
    *(uint8_t*)0x7fff001fece4 = t681;
    *(uint8_t*)0x7fff001fece3 = t682;
    *(uint8_t*)0x7fff001fece2 = t683;
    *(uint8_t*)0x7fff001fece1 = t684;
    *(uint64_t*)0x7fff001fece0 = v3531;

    // 0x180e74e97: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t685;
    *(uint8_t*)0x7fff001fecd6 = t686;
    *(uint8_t*)0x7fff001fecd5 = t687;
    *(uint8_t*)0x7fff001fecd4 = t688;
    *(uint8_t*)0x7fff001fecd3 = t689;
    *(uint8_t*)0x7fff001fecd2 = t690;
    *(uint8_t*)0x7fff001fecd1 = t691;
    *(uint64_t*)0x7fff001fecd0 = v3544;

    // 0x180e74ea6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t692;
    *(uint8_t*)0x7fff001fecce = t693;
    *(uint8_t*)0x7fff001feccd = t694;
    *(uint8_t*)0x7fff001feccc = t695;
    *(uint8_t*)0x7fff001feccb = t696;
    *(uint8_t*)0x7fff001fecca = t697;
    *(uint8_t*)0x7fff001fecc9 = t698;
    *(uint64_t*)0x7fff001fecc8 = v3557;

    // 0x180e74eb5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t699;
    *(uint8_t*)0x7fff001fedde = t700;
    *(uint8_t*)0x7fff001feddd = t701;
    *(uint8_t*)0x7fff001feddc = t702;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v3570;

    // 0x180e74ec1: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3583;

    // 0x180e74ed0: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3596;

    // 0x180e74edf: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3609;

    // 0x180e74eee: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3622;

    // 0x180e74efd: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3635;

    // 0x180e74f13: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3650;

    // 0x180e74fdf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74ff2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3791;

    // 0x180e75018: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3857;

    // 0x180e75026: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e75069: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7506f: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x180e7509a: mov dword ptr [rbp - 0xdc], esi
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x180e750a9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4089;

    // 0x180e75138: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7513f: mov dword ptr [rbp - 0x24], esi
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x180e75149: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v4285;

    // 0x180e75160: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4194;

    // 0x180e75186: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4250;

    // 0x180e75199: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e751a3: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4399;

    // 0x180e751ea: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e751f6: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4495;

    // 0x180e75201: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v4508;

    // 0x180e7520f: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v4525;

    // 0x180e75291: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v4684;

    // 0x180e752a7: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4711;

    // 0x180e752b2: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4730;

    // 0x180e752e3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4778;

    // 0x180e7531c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4858;

    // 0x180e75341: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4896;

    // 0x180e7541d: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v5179;

    // 0x180e75446: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5230;

    // 0x180e75490: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5317;

    // 0x180e754a4: mov dword ptr [rbp - 0xd4], r10d
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180e754e5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf0cc73c6f4ccc4d6;

    // 0x180e754fe: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5441;

    // 0x180e75543: movups xmmword ptr [rdi + rbx], xmm0
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180e75555: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5556;

    // 0x180e75562: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5576;

    // 0x180e755ae: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5669;

    // 0x180e755c4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5705;

    // 0x180e7565d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5877;

    // 0x180e7567f: cmp r8, rcx
    *(bytes<0>*)<sym> = t706;

    // 0x180e75686: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t707;
    *(uint8_t*)0x7fff001fee2f = t707;

    // 0x180e756c4: mov qword ptr [rcx + r11], rbx
    *(uint64_t*)0x7fff001fec70 = v5976;

    // 0x180e756dc: cmp r10, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x180e756e2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t709;
    *(uint8_t*)0x7fff001fee2e = t709;

    // 0x180e75718: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fec70 = v6065;

    // 0x180e75730: cmp r10, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x180e7575b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t711;
    *(uint8_t*)0x7fff001fede6 = t712;
    *(uint8_t*)0x7fff001fede5 = t713;
    *(uint8_t*)0x7fff001fede4 = t714;
    *(uint8_t*)0x7fff001fede3 = t715;
    *(uint8_t*)0x7fff001fede2 = t716;
    *(uint8_t*)0x7fff001fede1 = t717;
    *(uint64_t*)0x7fff001fede0 = v6128;

    // 0x180e7578b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t718;
    *(uint8_t*)0x7fff001fedce = t719;
    *(uint8_t*)0x7fff001fedcd = t720;
    *(uint8_t*)0x7fff001fedcc = t721;
    *(uint8_t*)0x7fff001fedcb = t722;
    *(uint8_t*)0x7fff001fedca = t723;
    *(uint8_t*)0x7fff001fedc9 = t724;
    *(uint64_t*)0x7fff001fedc8 = v6192;

    // 0x180e757d6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t725;
    *(uint8_t*)0x7fff001fedc6 = t726;
    *(uint8_t*)0x7fff001fedc5 = t727;
    *(uint8_t*)0x7fff001fedc4 = t728;
    *(uint8_t*)0x7fff001fedc3 = t729;
    *(uint8_t*)0x7fff001fedc2 = t730;
    *(uint8_t*)0x7fff001fedc1 = t731;
    *(uint64_t*)0x7fff001fedc0 = v6289;

    // 0x180e757e0: movzx ebx, bl
    *(bytes<0>*)<sym> = t732;
    *(bytes<0>*)<sym> = t733;

    // 0x180e7584a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6438;

    // 0x180e758cd: mov qword ptr [rdi], r15
    *(uint64_t*)0x7fff001fee40 = v6446;

    // 0x180e758d0: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t734;
    *(uint8_t*)0x7fff001fee7e = t735;
    *(uint8_t*)0x7fff001fee7d = t736;
    *(uint8_t*)0x7fff001fee7c = t737;
    *(uint8_t*)0x7fff001fee7b = t738;
    *(uint8_t*)0x7fff001fee7a = t739;
    *(uint8_t*)0x7fff001fee79 = t740;
    *(uint64_t*)0x7fff001fee78 = v6579;

    // 0x180e7592a: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t741;
    *(uint8_t*)0x7fff001feebe = t742;
    *(uint8_t*)0x7fff001feebd = t743;
    *(uint8_t*)0x7fff001feebc = t744;
    *(uint8_t*)0x7fff001feebb = t745;
    *(uint8_t*)0x7fff001feeba = t746;
    *(uint8_t*)0x7fff001feeb9 = t747;
    *(uint64_t*)0x7fff001feeb8 = v6698;

    // 0x180e7597d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6758;

    // 0x180e75a2e: mov qword ptr [r14 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t748;
    *(uint8_t*)0x7fff001feec6 = t749;
    *(uint8_t*)0x7fff001feec5 = t750;
    *(uint8_t*)0x7fff001feec4 = t751;
    *(uint8_t*)0x7fff001feec3 = t752;
    *(uint8_t*)0x7fff001feec2 = t753;
    *(uint8_t*)0x7fff001feec1 = t754;
    *(uint64_t*)0x7fff001feec0 = v7014;

    // 0x180e75a78: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t755;
    *(uint8_t*)0x7fff001feee6 = t756;
    *(uint8_t*)0x7fff001feee5 = t757;
    *(uint8_t*)0x7fff001feee4 = t758;
    *(uint8_t*)0x7fff001feee3 = t759;
    *(uint8_t*)0x7fff001feee2 = t760;
    *(uint8_t*)0x7fff001feee1 = t761;
    *(uint64_t*)0x7fff001feee0 = v7087;

    // 0x180e75ae3: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6325;

    // 0x180e75b07: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t762;
    *(uint8_t*)0x7fff001feefe = t763;
    *(uint8_t*)0x7fff001feefd = t764;
    *(uint8_t*)0x7fff001feefc = t765;
    *(uint8_t*)0x7fff001feefb = t766;
    *(uint8_t*)0x7fff001feefa = t767;
    *(uint8_t*)0x7fff001feef9 = t768;
    *(uint64_t*)0x7fff001feef8 = v7258;

    // 0x180e75b12: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t769;
    *(uint8_t*)0x7fff001fef0e = t770;
    *(uint8_t*)0x7fff001fef0d = t771;
    *(uint8_t*)0x7fff001fef0c = t772;
    *(uint8_t*)0x7fff001fef0b = t773;
    *(uint8_t*)0x7fff001fef0a = t774;
    *(uint8_t*)0x7fff001fef09 = t775;
    *(uint64_t*)0x7fff001fef08 = v7277;

    // 0x180e75c18: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7581;

    // 0x180e75c65: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7644;

    // 0x180e75c75: movzx r8d, dl
    *(bytes<0>*)<sym> = t776;
    *(bytes<0>*)<sym> = t777;

    // 0x180e75c8b: movzx edi, al
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x180e75cc6: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7798;

    // 0x180e75ccd: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7790;

    // 0x180e75cdb: mov qword ptr [r9 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7828;

    // 0x180e75db2: movzx r15d, al
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x180e7602f: mov qword ptr [r12 + 0x1a8], r14
    *(uint64_t*)0x7fff001fefe8 = v8893;

    // 0x180e7608a: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x23;
    *(uint8_t*)0x7fff001feff6 = 0xa0;
    *(uint8_t*)0x7fff001feff5 = 0xfc;
    *(uint8_t*)0x7fff001feff4 = 0xad;
    *(uint8_t*)0x7fff001feff3 = 0x86;
    *(uint8_t*)0x7fff001feff2 = 0x2;
    *(uint8_t*)0x7fff001feff1 = 0xc4;
    *(uint64_t*)0x7fff001feff0 = v9004;

    // 0x180c8b569: push rbp
    *(uint8_t*)0x7fff001fee37 = t782;
    *(uint8_t*)0x7fff001fee36 = t783;
    *(uint8_t*)0x7fff001fee35 = t784;
    *(uint8_t*)0x7fff001fee34 = t785;
    *(uint8_t*)0x7fff001fee33 = t786;
    *(uint8_t*)0x7fff001fee32 = t787;
    *(uint8_t*)0x7fff001fee31 = t788;
    *(uint64_t*)0x7fff001fee30 = v9175;

    // 0x180c8b57c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v9202;

    // 0x180c8b58b: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v8455;

    // 0x180c8b5c4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x88;

    // 0x180c8b5c9: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x11a21000;

    // 0x180c8b5e9: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b5ef: mov dword ptr [rbp - 0x30], r11d
    *(uint32_t*)0x7fff001fee00 = 0x12dd1df0;

    // 0x180c8b61e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9215;

    // 0x180c8b622: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x3f316bf726339e34;

    // 0x180c8b643: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9436;

    // 0x180c8b66e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t789;
    *(uint8_t*)0x7fff001fed16 = t790;
    *(uint8_t*)0x7fff001fed15 = t791;
    *(uint8_t*)0x7fff001fed14 = t792;
    *(uint8_t*)0x7fff001fed13 = t793;
    *(uint8_t*)0x7fff001fed12 = t794;
    *(uint8_t*)0x7fff001fed11 = t795;
    *(uint64_t*)0x7fff001fed10 = v9473;

    // 0x180c8b686: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x298;

    // 0x180c8b6a5: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b6d7: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9601;

    // 0x180c8b6db: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v9469;

    // 0x180c8b6f4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8b6ff: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9509;

    // 0x180c8b70d: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8b71c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9360;

    // 0x180c8b745: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9488;

    // 0x180c8b74c: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x180c8b764: cmp r12d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b779: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v9843;

    // 0x180c8b784: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t796;
    *(uint8_t*)0x7fff001fed86 = t797;
    *(uint8_t*)0x7fff001fed85 = t798;
    *(uint8_t*)0x7fff001fed84 = t799;
    *(uint8_t*)0x7fff001fed83 = t800;
    *(uint8_t*)0x7fff001fed82 = t801;
    *(uint8_t*)0x7fff001fed81 = t802;
    *(uint64_t*)0x7fff001fed80 = v9856;

    // 0x180c8b78f: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t803;
    *(uint8_t*)0x7fff001fed36 = t804;
    *(uint8_t*)0x7fff001fed35 = t805;
    *(uint8_t*)0x7fff001fed34 = t806;
    *(uint8_t*)0x7fff001fed33 = t807;
    *(uint8_t*)0x7fff001fed32 = t808;
    *(uint8_t*)0x7fff001fed31 = t809;
    *(uint64_t*)0x7fff001fed30 = v9869;

    // 0x180c8b79a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v9882;

    // 0x180c8b7a2: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t810;
    *(uint8_t*)0x7fff001fed26 = t811;
    *(uint8_t*)0x7fff001fed25 = t812;
    *(uint8_t*)0x7fff001fed24 = t813;
    *(uint8_t*)0x7fff001fed23 = t814;
    *(uint8_t*)0x7fff001fed22 = t815;
    *(uint8_t*)0x7fff001fed21 = t816;
    *(uint64_t*)0x7fff001fed20 = v9895;

    // 0x180c8b7b0: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t817;
    *(uint8_t*)0x7fff001fed1e = t818;
    *(uint8_t*)0x7fff001fed1d = t819;
    *(uint8_t*)0x7fff001fed1c = t820;
    *(uint8_t*)0x7fff001fed1b = t821;
    *(uint8_t*)0x7fff001fed1a = t822;
    *(uint8_t*)0x7fff001fed19 = t823;
    *(uint64_t*)0x7fff001fed18 = v9908;

    // 0x180c8b7be: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t824;
    *(uint8_t*)0x7fff001fec56 = t825;
    *(uint8_t*)0x7fff001fec55 = t826;
    *(uint8_t*)0x7fff001fec54 = t827;
    *(uint8_t*)0x7fff001fec53 = t828;
    *(uint8_t*)0x7fff001fec52 = t829;
    *(uint8_t*)0x7fff001fec51 = t830;
    *(uint64_t*)0x7fff001fec50 = v9921;

    // 0x180c8b7cc: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t831;
    *(uint8_t*)0x7fff001fecfe = t832;
    *(uint8_t*)0x7fff001fecfd = t833;
    *(uint8_t*)0x7fff001fecfc = t834;
    *(uint8_t*)0x7fff001fecfb = t835;
    *(uint8_t*)0x7fff001fecfa = t836;
    *(uint8_t*)0x7fff001fecf9 = t837;
    *(uint64_t*)0x7fff001fecf8 = v9934;

    // 0x180c8b7da: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t838;
    *(uint8_t*)0x7fff001fecd6 = t839;
    *(uint8_t*)0x7fff001fecd5 = t840;
    *(uint8_t*)0x7fff001fecd4 = t841;
    *(uint8_t*)0x7fff001fecd3 = t842;
    *(uint8_t*)0x7fff001fecd2 = t843;
    *(uint8_t*)0x7fff001fecd1 = t844;
    *(uint64_t*)0x7fff001fecd0 = v9947;

    // 0x180c8b7e8: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v9960;

    // 0x180c8b7f6: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = t845;
    *(uint8_t*)0x7fff001fec3e = t846;
    *(uint8_t*)0x7fff001fec3d = t847;
    *(uint8_t*)0x7fff001fec3c = t848;
    *(uint8_t*)0x7fff001fec3b = t849;
    *(uint8_t*)0x7fff001fec3a = t850;
    *(uint8_t*)0x7fff001fec39 = t851;
    *(uint64_t*)0x7fff001fec38 = v9973;

    // 0x180c8b804: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v9986;

    // 0x180c8b812: mov qword ptr [r8 + rdx], rax
    *(uint64_t*)0x7fff001fecf0 = v9999;

    // 0x180c8b84a: cmp edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x180c8b861: cmp r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8b86d: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v10115;

    // 0x180c8b878: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v10128;

    // 0x180c8b88c: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v10153;

    // 0x180c8b8ae: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v10203;

    // 0x180c8b974: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v10408;

    // 0x180c8b98e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xb5;
    *(uint8_t*)0x7fff001fedbe = 0x1f;
    *(uint8_t*)0x7fff001fedbd = 0x28;
    *(uint8_t*)0x7fff001fedbc = 0x3b;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0xb8;
    *(uint8_t*)0x7fff001fedb9 = 0xf3;
    *(uint64_t*)0x7fff001fedb8 = v10438;

    // 0x180c8b9ad: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v10357;

    // 0x180c8b9d3: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v10427;

    // 0x180c8ba31: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x73;
    *(uint64_t*)0x7fff001fedc0 = v10628;

    // 0x180c8ba3d: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180c8ba46: mov dword ptr [rbp - 0x14c], ecx
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180c8ba55: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10666;

    // 0x180c8ba78: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8ba8e: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8bb1c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v10895;

    // 0x180c8bbb4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bbbd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11112;

    // 0x180c8bbd1: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v11031;

    // 0x180c8bbfa: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v11023;

    // 0x180c8bc0d: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bc16: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x180c8bc58: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8bc64: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180c8bca0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x11a21000;

    // 0x180c8bcb7: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x12dd1df0;

    // 0x180c8bd59: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v11596;

    // 0x180c8bd61: cmp rcx, rax
    *(bytes<0>*)<sym> = v11611;

    // 0x180c8bd8e: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8be4f: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v11944;

    // 0x180c8be72: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x102c903c0e9eb083;

    // 0x180c8be7c: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v11996;

    // 0x180c8be90: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v11887;

    // 0x180c8bec3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5444888a4548154;

    // 0x180c8bf05: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfc1ffc7dd8f04b87;

    // 0x180c8bf15: mov dword ptr [rbp - 0x144], ecx
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180c8bf23: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180c8bfa2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12328;

    // 0x180c8bfb7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc7b1f6d63a303166;

    // 0x180c8bffb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x208ceb1e94ad6214;

    // 0x180c8c004: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v12448;

    // 0x180c8c053: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x38a1f4e13baa2659;

    // 0x180c8c092: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v12622;

    // 0x180c8c0e0: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v12719;

    // 0x180c8c0ed: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12739;

    // 0x180c8c0f5: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v12757;

    // 0x180c8c103: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12774;

    // 0x180c8c134: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v12836;

    // 0x180c8c153: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c1b2: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v12992;

    // 0x180c8c1bb: cmp r12, r14
    *(bytes<0>*)<sym> = v12967;

    // 0x180c8c1f4: cmp r12, r14
    *(bytes<0>*)<sym> = v13100;

    // 0x180c8c1fa: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c8c217: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c225: cmp rcx, rsi
    *(bytes<0>*)<sym> = v12907;

    // 0x180c8c22d: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v13191;

    // 0x180c8c23c: cmp rcx, 0xd
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8c243: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13216;

    // 0x180c8c340: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13524;

    // 0x180c8c384: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180c8c390: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffff0010;

    // 0x180c8c396: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x180c8c39d: cmp ecx, 0x201
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180c8c405: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13806;

    // 0x180c8c41f: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x8b;
    *(uint8_t*)0x7fff001fec8e = 0xcd;
    *(uint8_t*)0x7fff001fec8d = 0xe2;
    *(uint8_t*)0x7fff001fec8c = 0x41;
    *(uint8_t*)0x7fff001fec8b = 0xd;
    *(uint8_t*)0x7fff001fec8a = 0x7b;
    *(uint8_t*)0x7fff001fec89 = 0x8a;
    *(uint64_t*)0x7fff001fec88 = v13838;

    // 0x180c8c492: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v13980;

    // 0x180c8c4b5: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v14017;

    // 0x180c8c4c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v14044;

    // 0x180c8c523: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x180c8c52a: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x180c8c534: mov qword ptr [rbx], r15
    *(uint64_t*)0x7fff001fee40 = v13988;

    // 0x180c8c53b: mov qword ptr [rbx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t852;
    *(uint8_t*)0x7fff001fee4e = t853;
    *(uint8_t*)0x7fff001fee4d = t854;
    *(uint8_t*)0x7fff001fee4c = t855;
    *(uint8_t*)0x7fff001fee4b = t856;
    *(uint8_t*)0x7fff001fee4a = t857;
    *(uint8_t*)0x7fff001fee49 = t858;
    *(uint64_t*)0x7fff001fee48 = v14066;

    // 0x180c8c5b9: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t859;
    *(uint8_t*)0x7fff001fee7e = t860;
    *(uint8_t*)0x7fff001fee7d = t861;
    *(uint8_t*)0x7fff001fee7c = t862;
    *(uint8_t*)0x7fff001fee7b = t863;
    *(uint8_t*)0x7fff001fee7a = t864;
    *(uint8_t*)0x7fff001fee79 = t865;
    *(uint64_t*)0x7fff001fee78 = v14375;

    // 0x180c8c5cd: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v14396;

    // 0x180c8c614: mov qword ptr [rbp - 0x1a0], r13
    *(uint64_t*)0x7fff001fec90 = v13855;

    // 0x180c8c63f: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t866;
    *(uint8_t*)0x7fff001feebe = t867;
    *(uint8_t*)0x7fff001feebd = t868;
    *(uint8_t*)0x7fff001feebc = t869;
    *(uint8_t*)0x7fff001feebb = t870;
    *(uint8_t*)0x7fff001feeba = t871;
    *(uint8_t*)0x7fff001feeb9 = t872;
    *(uint64_t*)0x7fff001feeb8 = v14557;

    // 0x180c8c6a8: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v13765;

    // 0x180c8c6bd: mov qword ptr [rbx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t873;
    *(uint8_t*)0x7fff001feec6 = t874;
    *(uint8_t*)0x7fff001feec5 = t875;
    *(uint8_t*)0x7fff001feec4 = t876;
    *(uint8_t*)0x7fff001feec3 = t877;
    *(uint8_t*)0x7fff001feec2 = t878;
    *(uint8_t*)0x7fff001feec1 = t879;
    *(uint64_t*)0x7fff001feec0 = v14735;

    // 0x180c8c6c4: mov qword ptr [rbx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t880;
    *(uint8_t*)0x7fff001feefe = t881;
    *(uint8_t*)0x7fff001feefd = t882;
    *(uint8_t*)0x7fff001feefc = t883;
    *(uint8_t*)0x7fff001feefb = t884;
    *(uint8_t*)0x7fff001feefa = t885;
    *(uint8_t*)0x7fff001feef9 = t886;
    *(uint64_t*)0x7fff001feef8 = v14460;

    // 0x180c8c6e5: mov qword ptr [rbx + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v14775;

    // 0x180c8c6f9: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v14796;

    // 0x180c8c72d: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v14851;

    // 0x180c8c741: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v14868;

    // 0x180c8c755: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v14888;

    // 0x180c8c7dc: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x80;
    *(uint8_t*)0x7fff001fecb2 = 0x34;
    *(uint8_t*)0x7fff001fecb1 = 0xf;
    *(uint64_t*)0x7fff001fecb0 = v15039;

    // 0x180c8c812: mov dword ptr [rbp - 0x70], r11d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180c8c81e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15115;

    // 0x180c8c86e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15232;

    // 0x180c8c88f: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c8c8ad: mov eax, edi
    *(bytes<0>*)<sym> = t887;

    // 0x180c8c8b2: mov ebx, eax
    *(bytes<0>*)<sym> = t888;

    // 0x180c8c8c6: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v15364;

    // 0x180c8c8de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15385;

    // 0x180c8c8eb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15406;

    // 0x180c8c8ef: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14944;

    // 0x180c8c8fa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15436;

    // 0x180c8c909: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t889;
    *(uint8_t*)0x7fff001fecae = t890;
    *(uint8_t*)0x7fff001fecad = t891;
    *(uint8_t*)0x7fff001fecac = t892;
    *(uint8_t*)0x7fff001fecab = t893;
    *(uint8_t*)0x7fff001fecaa = t894;
    *(uint8_t*)0x7fff001feca9 = t895;
    *(uint64_t*)0x7fff001feca8 = v15464;

    // 0x180c8c924: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v15483;

    // 0x180c8c935: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15504;

    // 0x180c8c946: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v15525;

    // 0x180c8c950: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t896;
    *(uint8_t*)0x7fff001fee2e = t896;

    // 0x180c8c959: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v15556;

    // 0x180c8c964: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x5a;
    *(uint8_t*)0x7fff001feccd = 0x7c;
    *(uint8_t*)0x7fff001feccc = 0x1c;
    *(uint8_t*)0x7fff001feccb = 0x3b;
    *(uint8_t*)0x7fff001fecca = 0xfc;
    *(uint8_t*)0x7fff001fecc9 = 0x7b;
    *(uint64_t*)0x7fff001fecc8 = v15577;

    // 0x180c8c978: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v15597;

    // 0x180c8c986: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15624;

    // 0x180c8c9af: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15651;

    // 0x180c8ca0c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v15730;

    // 0x180c8cad7: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t897;
    *(uint8_t*)0x7fff001fef0e = t898;
    *(uint8_t*)0x7fff001fef0d = t899;
    *(uint8_t*)0x7fff001fef0c = t900;
    *(uint8_t*)0x7fff001fef0b = t901;
    *(uint8_t*)0x7fff001fef0a = t902;
    *(uint8_t*)0x7fff001fef09 = t903;
    *(uint64_t*)0x7fff001fef08 = v15944;

    // 0x180c8cb24: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t904;
    *(uint8_t*)0x7fff001fecfe = t905;
    *(uint8_t*)0x7fff001fecfd = t906;
    *(uint8_t*)0x7fff001fecfc = t907;
    *(uint8_t*)0x7fff001fecfb = t908;
    *(uint8_t*)0x7fff001fecfa = t909;
    *(uint8_t*)0x7fff001fecf9 = t910;
    *(uint64_t*)0x7fff001fecf8 = v16035;

    // 0x180c8cb2e: add qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15698;

    // 0x180c8cb81: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v16144;

    // 0x180c8cba2: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v16173;

    // 0x180c8cbe0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16242;

    // 0x180c8cbf5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16271;

    // 0x180c8cc29: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t911;
    *(uint8_t*)0x7fff001fef36 = t912;
    *(uint8_t*)0x7fff001fef35 = t913;
    *(uint8_t*)0x7fff001fef34 = t914;
    *(uint8_t*)0x7fff001fef33 = t915;
    *(uint8_t*)0x7fff001fef32 = t916;
    *(uint8_t*)0x7fff001fef31 = t917;
    *(uint64_t*)0x7fff001fef30 = v16342;

    // 0x180c8cc4f: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t918;
    *(uint8_t*)0x7fff001fef66 = t919;
    *(uint8_t*)0x7fff001fef65 = t920;
    *(uint8_t*)0x7fff001fef64 = t921;
    *(uint8_t*)0x7fff001fef63 = t922;
    *(uint8_t*)0x7fff001fef62 = t923;
    *(uint8_t*)0x7fff001fef61 = t924;
    *(uint64_t*)0x7fff001fef60 = v16381;

    // 0x180c8cc8d: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16482;

    // 0x180c8ccac: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t925;
    *(uint8_t*)0x7fff001fefbe = t926;
    *(uint8_t*)0x7fff001fefbd = t927;
    *(uint8_t*)0x7fff001fefbc = t928;
    *(uint8_t*)0x7fff001fefbb = t929;
    *(uint8_t*)0x7fff001fefba = t930;
    *(uint8_t*)0x7fff001fefb9 = t931;
    *(uint64_t*)0x7fff001fefb8 = v16519;

    // 0x180c8cd29: mov qword ptr [r10 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16682;

    // 0x180c8cd46: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v16713;

    // 0x180c8cd97: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0x89;
    *(uint8_t*)0x7fff001fee15 = 0x46;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v16811;

    // 0x180c8cdc0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16865;

    // 0x180c8ce69: mov byte ptr [r11 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t932;
    *(uint8_t*)0x7fff001fefdf = t932;

    // 0x180c8ce70: mov dword ptr [r11 + 0x199], edi
    *(uint8_t*)0x7fff001fefdc = t933;
    *(uint8_t*)0x7fff001fefdb = t934;
    *(uint8_t*)0x7fff001fefda = t935;
    *(uint32_t*)0x7fff001fefd9 = t936;

    // 0x180c8ce7b: mov word ptr [r11 + 0x19d], di
    *(uint8_t*)0x7fff001fefde = t937;
    *(uint8_t*)0x7fff001fefdd = t938;
    *(uint16_t*)0x7fff001fefdd = t939;

    // 0x180c8ce9f: mov eax, r15d
    *(bytes<0>*)<sym> = t940;

    // 0x180c8cea8: mov ebx, eax
    *(bytes<0>*)<sym> = t941;

    // 0x180c8cf01: mov eax, r8d
    *(bytes<0>*)<sym> = t942;

    // 0x180c8cf09: mov r8d, eax
    *(bytes<0>*)<sym> = t943;

    // 0x180c8cf0f: mov eax, r10d
    *(bytes<0>*)<sym> = t944;

    // 0x180c8cf2c: mov byte ptr [r11 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x180c8cf33: mov dword ptr [r11 + 0x1a1], edi
    *(uint8_t*)0x7fff001fefe4 = 0x80;
    *(uint8_t*)0x7fff001fefe3 = 0x3b;
    *(uint8_t*)0x7fff001fefe2 = 0x54;
    *(uint8_t*)0x7fff001fefe1 = 0x42;
    *(uint32_t*)0x7fff001fefe1 = 0x803b5442;

    // 0x180c8cf3e: mov word ptr [r11 + 0x1a5], di
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint16_t*)0x7fff001fefe5 = 0x1;

    // 0x180c8cfd3: mov byte ptr [r11 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = 0x0;

    // 0x180c8cfda: mov dword ptr [r11 + 0x1a9], edx
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0xce;
    *(uint32_t*)0x7fff001fefe9 = 0x1803fce;

    // 0x180c8cfe5: mov word ptr [r11 + 0x1ad], dx
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint16_t*)0x7fff001fefed = 0x0;

    // 0x1803ca25e: xchg byte ptr [rbx], al
    *(uint8_t*)0x7a = 0x0;

    // 0x1809aa04f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0x47;
    *(uint8_t*)0x7fff001fee44 = 0xda;
    *(uint8_t*)0x7fff001fee43 = 0xab;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0x9b;
    *(uint64_t*)0x7fff001fee40 = v17771;

    // 0x1809aa060: mov qword ptr [r12 + 0x199], rdx
    *(uint8_t*)0x7fff001fefdf = 0x62;
    *(uint8_t*)0x7fff001fefde = 0x35;
    *(uint8_t*)0x7fff001fefdd = 0x8;
    *(uint8_t*)0x7fff001fefdc = 0x51;
    *(uint8_t*)0x7fff001fefdb = 0xb4;
    *(uint8_t*)0x7fff001fefda = 0x34;
    *(uint64_t*)0x7fff001fefd9 = v17792;

    // 0x1811cf595: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3b;
    *(uint8_t*)0x7fff001fee31 = 0x54;
    *(uint64_t*)0x7fff001fee30 = v17750;

    // 0x1811cf5a8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t945;
    *(uint8_t*)0x7fff001fed4e = t946;
    *(uint8_t*)0x7fff001fed4d = t947;
    *(uint8_t*)0x7fff001fed4c = t948;
    *(uint8_t*)0x7fff001fed4b = t949;
    *(uint8_t*)0x7fff001fed4a = t950;
    *(uint8_t*)0x7fff001fed49 = t951;
    *(uint64_t*)0x7fff001fed48 = v17853;

    // 0x1811cf5b7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x62;
    *(uint8_t*)0x7fff001feda6 = 0x62;
    *(uint8_t*)0x7fff001feda5 = 0x35;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0xb4;
    *(uint8_t*)0x7fff001feda1 = 0x34;
    *(uint64_t*)0x7fff001feda0 = v17866;

    // 0x1811cf5e3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcdee249b855a567;

    // 0x1811cf5e6: setb byte ptr [rbp - 0x228]
    *(uint8_t*)0x7fff001fec08 = 0x0;

    // 0x1811cf5f9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcdee249b855a568;

    // 0x1811cf61f: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xf0;
    *(uint64_t*)0x7fff001fec10 = v17927;

    // 0x1811cf640: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v17925;

    // 0x1811cf6b1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t952;
    *(uint8_t*)0x7fff001fedd6 = t953;
    *(uint8_t*)0x7fff001fedd5 = t954;
    *(uint8_t*)0x7fff001fedd4 = t955;
    *(uint8_t*)0x7fff001fedd3 = t956;
    *(uint8_t*)0x7fff001fedd2 = t957;
    *(uint8_t*)0x7fff001fedd1 = t958;
    *(uint64_t*)0x7fff001fedd0 = v18078;

    // 0x1811cf707: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t959;
    *(uint8_t*)0x7fff001fece6 = t960;
    *(uint8_t*)0x7fff001fece5 = t961;
    *(uint8_t*)0x7fff001fece4 = t962;
    *(uint8_t*)0x7fff001fece3 = t963;
    *(uint8_t*)0x7fff001fece2 = t964;
    *(uint8_t*)0x7fff001fece1 = t965;
    *(uint64_t*)0x7fff001fece0 = v18072;

    // 0x1811cf726: cmp r11, rcx
    *(bytes<0>*)<sym> = t966;

    // 0x1811cf72d: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18298;

    // 0x1811cf738: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t967;

    // 0x1811cf74b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t968;

    // 0x1811cf752: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18337;

    // 0x1811cf762: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v18352;

    // 0x1811cf776: cmp rax, rcx
    *(bytes<0>*)<sym> = t969;

    // 0x1811cf77d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18382;

    // 0x1811cf787: mov byte ptr [rbp - 0x1e], cl
    *(uint8_t*)0x7fff001fee12 = t970;
    *(uint8_t*)0x7fff001fee12 = t970;

    // 0x1811cf78a: mov eax, esi
    *(bytes<0>*)<sym> = t971;

    // 0x1811cf78e: movzx ecx, al
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x1811cf791: and ecx, edi
    *(bytes<0>*)<sym> = t974;

    // 0x1811cf793: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t975;
    *(uint8_t*)0x7fff001fed0e = t976;
    *(uint8_t*)0x7fff001fed0d = t977;
    *(uint8_t*)0x7fff001fed0c = t978;
    *(uint8_t*)0x7fff001fed0b = t979;
    *(uint8_t*)0x7fff001fed0a = t980;
    *(uint8_t*)0x7fff001fed09 = t981;
    *(uint64_t*)0x7fff001fed08 = v18416;

    // 0x1811cf7ad: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t982;
    *(uint8_t*)0x7fff001feb2e = t983;
    *(uint8_t*)0x7fff001feb2d = t984;
    *(uint8_t*)0x7fff001feb2c = t985;
    *(uint8_t*)0x7fff001feb2b = t986;
    *(uint8_t*)0x7fff001feb2a = t987;
    *(uint8_t*)0x7fff001feb29 = t988;
    *(uint64_t*)0x7fff001feb28 = v18440;

    // 0x1811cf7c6: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0xb9;
    *(uint8_t*)0x7fff001febae = 0xa3;
    *(uint8_t*)0x7fff001febad = 0x47;
    *(uint8_t*)0x7fff001febac = 0xda;
    *(uint8_t*)0x7fff001febab = 0xab;
    *(uint8_t*)0x7fff001febaa = 0x73;
    *(uint8_t*)0x7fff001feba9 = 0x9b;
    *(uint64_t*)0x7fff001feba8 = v18465;

    // 0x1811cf7d2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t989;
    *(uint8_t*)0x7fff001fee2e = t990;
    *(uint8_t*)0x7fff001fee2d = t991;
    *(uint8_t*)0x7fff001fee2c = t992;
    *(uint8_t*)0x7fff001fee2b = t993;
    *(uint8_t*)0x7fff001fee2a = t994;
    *(uint8_t*)0x7fff001fee29 = t995;
    *(uint64_t*)0x7fff001fee28 = v18478;

    // 0x1811cf7db: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t996;
    *(uint8_t*)0x7fff001fec6e = t997;
    *(uint8_t*)0x7fff001fec6d = t998;
    *(uint8_t*)0x7fff001fec6c = t999;
    *(uint8_t*)0x7fff001fec6b = t1000;
    *(uint8_t*)0x7fff001fec6a = t1001;
    *(uint8_t*)0x7fff001fec69 = t1002;
    *(uint64_t*)0x7fff001fec68 = v18491;

    // 0x1811cf7e7: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t1003;
    *(uint8_t*)0x7fff001fecf6 = t1004;
    *(uint8_t*)0x7fff001fecf5 = t1005;
    *(uint8_t*)0x7fff001fecf4 = t1006;
    *(uint8_t*)0x7fff001fecf3 = t1007;
    *(uint8_t*)0x7fff001fecf2 = t1008;
    *(uint8_t*)0x7fff001fecf1 = t1009;
    *(uint64_t*)0x7fff001fecf0 = v18504;

    // 0x1811cf7f6: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18517;

    // 0x1811cf805: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1010;
    *(uint8_t*)0x7fff001fedfe = t1011;
    *(uint8_t*)0x7fff001fedfd = t1012;
    *(uint8_t*)0x7fff001fedfc = t1013;
    *(uint8_t*)0x7fff001fedfb = t1014;
    *(uint8_t*)0x7fff001fedfa = t1015;
    *(uint8_t*)0x7fff001fedf9 = t1016;
    *(uint64_t*)0x7fff001fedf8 = v18530;

    // 0x1811cf811: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t1017;
    *(uint8_t*)0x7fff001fec3e = t1018;
    *(uint8_t*)0x7fff001fec3d = t1019;
    *(uint8_t*)0x7fff001fec3c = t1020;
    *(uint8_t*)0x7fff001fec3b = t1021;
    *(uint8_t*)0x7fff001fec3a = t1022;
    *(uint8_t*)0x7fff001fec39 = t1023;
    *(uint64_t*)0x7fff001fec38 = v18543;

    // 0x1811cf820: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t1024;
    *(uint8_t*)0x7fff001fedce = t1025;
    *(uint8_t*)0x7fff001fedcd = t1026;
    *(uint8_t*)0x7fff001fedcc = t1027;
    *(uint8_t*)0x7fff001fedcb = t1028;
    *(uint8_t*)0x7fff001fedca = t1029;
    *(uint8_t*)0x7fff001fedc9 = t1030;
    *(uint64_t*)0x7fff001fedc8 = v18556;

    // 0x1811cf82c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t1031;
    *(uint8_t*)0x7fff001fec86 = t1032;
    *(uint8_t*)0x7fff001fec85 = t1033;
    *(uint8_t*)0x7fff001fec84 = t1034;
    *(uint8_t*)0x7fff001fec83 = t1035;
    *(uint8_t*)0x7fff001fec82 = t1036;
    *(uint8_t*)0x7fff001fec81 = t1037;
    *(uint64_t*)0x7fff001fec80 = v18569;

    // 0x1811cf83b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18582;

    // 0x1811cf84a: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v18595;

    // 0x1811cf85f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18610;

    // 0x1811cf89b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18664;

    // 0x1811cf8a4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18681;

    // 0x1811cf8b9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t1038;
    *(uint8_t*)0x7fff001fee0e = t1039;
    *(uint8_t*)0x7fff001fee0d = t1040;
    *(uint8_t*)0x7fff001fee0c = t1041;
    *(uint8_t*)0x7fff001fee0b = t1042;
    *(uint8_t*)0x7fff001fee0a = t1043;
    *(uint8_t*)0x7fff001fee09 = t1044;
    *(uint64_t*)0x7fff001fee08 = v18714;

    // 0x1811cf8e5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t1045;
    *(uint8_t*)0x7fff001fed36 = t1046;
    *(uint8_t*)0x7fff001fed35 = t1047;
    *(uint8_t*)0x7fff001fed34 = t1048;
    *(uint8_t*)0x7fff001fed33 = t1049;
    *(uint8_t*)0x7fff001fed32 = t1050;
    *(uint8_t*)0x7fff001fed31 = t1051;
    *(uint64_t*)0x7fff001fed30 = v18777;

    // 0x1811cf904: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1811cf914: mov dword ptr [rbp - 0xc], esi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1811cf925: mov dword ptr [rbp - 0x98], r9d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1811cf935: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cf93b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cf971: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1811cf979: mov qword ptr [rbp - 0x278], r12
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x7f;
    *(uint8_t*)0x7fff001febbc = 0xff;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xee;
    *(uint64_t*)0x7fff001febb8 = v17736;

    // 0x1811cf9ae: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0xffff8000;

    // 0x1811cf9ec: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1811cfa07: cmp dword ptr [rbp - 0x18], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cfa1d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cfa22: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cfa7f: cmp edx, edi
    *(bytes<0>*)<sym> = 0x8000;

    // 0x1811cfa86: cmp edx, esi
    *(bytes<0>*)<sym> = 0x55ed3;

    // 0x1811cfaf4: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x73ed3;

    // 0x1811cfafc: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x68a6;

    // 0x1811cfb18: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x14000;

    // 0x1811cfb5a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfffa0200;

    // 0x1811cfb61: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfff97100;

    // 0x1811cfc10: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffd3e800;

    // 0x1811cfc16: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffe44000;

    // 0x1811cfc1b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x230e8;

    // 0x1811cfc5e: mov dword ptr [rbp - 0x4c], r12d
    *(uint8_t*)0x7fff001fede7 = 0x77;
    *(uint8_t*)0x7fff001fede6 = 0xb3;
    *(uint8_t*)0x7fff001fede5 = 0xec;
    *(uint8_t*)0x7fff001fede4 = 0x72;
    *(uint32_t*)0x7fff001fede4 = 0x77b3ec72;

    // 0x1811cfc6a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x38000;

    // 0x1811cfc6c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x3;
    *(uint8_t*)0x7fff001fec99 = 0xec;
    *(uint64_t*)0x7fff001fec98 = v20196;

    // 0x1811cfc7c: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x77;
    *(uint8_t*)0x7fff001fec92 = 0xb0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20232;

    // 0x1811cfc89: shr eax, cl
    *(bytes<0>*)<sym> = t1052;

    // 0x1811cfc9c: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t1053;

    // 0x1811cfca5: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0xe;
    *(uint64_t*)0x7fff001feca0 = v20290;

    // 0x1811cfcbc: cmp bl, byte ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1054;

    // 0x1811cfcc8: cmp bl, dl
    *(bytes<0>*)<sym> = t1055;

    // 0x1811cfcf5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9549f3f35142effe;

    // 0x1811cfdcd: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xf5;
    *(uint8_t*)0x7fff001fec76 = 0x32;
    *(uint8_t*)0x7fff001fec75 = 0x2;
    *(uint8_t*)0x7fff001fec74 = 0x4c;
    *(uint8_t*)0x7fff001fec73 = 0x1a;
    *(uint8_t*)0x7fff001fec72 = 0x15;
    *(uint8_t*)0x7fff001fec71 = 0x6b;
    *(uint64_t*)0x7fff001fec70 = v20599;

    // 0x1811cfde4: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v20630;

    // 0x1811cfdec: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v20645;

    // 0x1811cfdf7: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v20660;

    // 0x1811cfe09: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20687;

    // 0x1811cfe13: mov eax, esi
    *(bytes<0>*)<sym> = t1056;

    // 0x1811cfe1a: and eax, ecx
    *(bytes<0>*)<sym> = t1057;

    // 0x1811cfe1f: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t1058;
    *(uint8_t*)0x7fff001fed7a = t1059;
    *(uint8_t*)0x7fff001fed79 = t1060;
    *(uint32_t*)0x7fff001fed78 = v20709;

    // 0x1811cfe25: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t1061;

    // 0x1811cfe28: and eax, ecx
    *(bytes<0>*)<sym> = t1062;

    // 0x1811cfe34: mov esi, r14d
    *(bytes<0>*)<sym> = t1063;

    // 0x1811cfe37: and esi, ecx
    *(bytes<0>*)<sym> = t1064;

    // 0x1811cfe3c: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = t1065;
    *(uint8_t*)0x7fff001fed72 = t1066;
    *(uint8_t*)0x7fff001fed71 = t1067;
    *(uint32_t*)0x7fff001fed70 = v20751;

    // 0x1811cfe48: cmp eax, r11d
    *(bytes<0>*)<sym> = t1068;

    // 0x1811cfe4b: mov esi, r14d
    *(bytes<0>*)<sym> = t1063;

    // 0x1811cfe4e: adc esi, 0
    *(bytes<0>*)<sym> = t1069;

    // 0x1811cfe5a: and ecx, r12d
    *(bytes<0>*)<sym> = t1070;

    // 0x1811cfe64: cmp ecx, r10d
    *(bytes<0>*)<sym> = t1071;

    // 0x1811cfe67: mov eax, r11d
    *(bytes<0>*)<sym> = t1072;

    // 0x1811cfe6a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t1073;
    *(uint8_t*)0x7fff001fed86 = t1074;
    *(uint8_t*)0x7fff001fed85 = t1075;
    *(uint8_t*)0x7fff001fed84 = t1076;
    *(uint8_t*)0x7fff001fed83 = t1077;
    *(uint8_t*)0x7fff001fed82 = t1078;
    *(uint8_t*)0x7fff001fed81 = t1079;
    *(uint64_t*)0x7fff001fed80 = v20816;

    // 0x1811cfe71: adc eax, 0
    *(bytes<0>*)<sym> = t1080;

    // 0x1811cfe8f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20886;

    // 0x1811cfea2: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x5b;
    *(uint8_t*)0x7fff001fed65 = 0x55;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint32_t*)0x7fff001fed64 = 0x3a5b5589;

    // 0x1811cfea8: lea eax, [r13 + 0xc]
    *(bytes<0>*)<sym> = t1081;

    // 0x1811cfeac: and eax, r12d
    *(bytes<0>*)<sym> = t1082;

    // 0x1811cfeb1: cmp eax, 0xc
    *(bytes<0>*)<sym> = t1083;

    // 0x1811cfeb7: lea esi, [rcx + r14]
    *(bytes<0>*)<sym> = t1084;

    // 0x1811cfebe: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t1085;
    *(uint8_t*)0x7fff001fedb6 = t1086;
    *(uint8_t*)0x7fff001fedb5 = t1087;
    *(uint8_t*)0x7fff001fedb4 = t1088;
    *(uint8_t*)0x7fff001fedb3 = t1089;
    *(uint8_t*)0x7fff001fedb2 = t1090;
    *(uint8_t*)0x7fff001fedb1 = t1091;
    *(uint64_t*)0x7fff001fedb0 = v20741;

    // 0x1811cfece: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t1092;

    // 0x1811cfed7: and eax, ecx
    *(bytes<0>*)<sym> = t1093;

    // 0x1811cfed9: add eax, r11d
    *(bytes<0>*)<sym> = t1094;

    // 0x1811cfeec: mov esi, dword ptr [r8 + rbx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811cfef0: mov ecx, dword ptr [r15 + rbx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811cfef7: and r14d, esi
    *(bytes<0>*)<sym> = t1096;

    // 0x1811cfefa: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t1097;

    // 0x1811cff03: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1098;
    *(uint8_t*)0x7fff001fed6e = t1099;
    *(uint8_t*)0x7fff001fed6d = t1100;
    *(uint8_t*)0x7fff001fed6c = t1101;
    *(uint8_t*)0x7fff001fed6b = v15107;
    *(uint8_t*)0x7fff001fed6a = v15108;
    *(uint8_t*)0x7fff001fed69 = v15109;
    *(uint64_t*)0x7fff001fed68 = v21054;

    // 0x1811cff0c: sub eax, r14d
    *(bytes<0>*)<sym> = t1102;

    // 0x1811cff0f: sub eax, r14d
    *(bytes<0>*)<sym> = t1103;

    // 0x1811cff1b: and r8d, r15d
    *(bytes<0>*)<sym> = t1104;

    // 0x1811cff20: add esi, r15d
    *(bytes<0>*)<sym> = t1105;

    // 0x1811cff26: shr r15d, 0x12
    *(bytes<0>*)<sym> = t1106;

    // 0x1811cff2a: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t1107;
    *(uint8_t*)0x7fff001fecee = t1108;
    *(uint8_t*)0x7fff001feced = t1109;
    *(uint8_t*)0x7fff001fecec = t1110;
    *(uint8_t*)0x7fff001feceb = v15107;
    *(uint8_t*)0x7fff001fecea = v15108;
    *(uint8_t*)0x7fff001fece9 = v15109;
    *(uint64_t*)0x7fff001fece8 = v21069;

    // 0x1811cff34: shr edi, 0x12
    *(bytes<0>*)<sym> = t1111;

    // 0x1811cff37: add edi, r15d
    *(bytes<0>*)<sym> = t1112;

    // 0x1811cff3a: shr r14d, 0x11
    *(bytes<0>*)<sym> = t1113;

    // 0x1811cff3e: sub edi, r14d
    *(bytes<0>*)<sym> = t1114;

    // 0x1811cff45: mov qword ptr [rbp - 0x2a8], r11
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v21184;

    // 0x1811cff4f: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v20702;

    // 0x1811cff5e: and r14d, edx
    *(bytes<0>*)<sym> = t1115;

    // 0x1811cff61: and ecx, edx
    *(bytes<0>*)<sym> = t1116;

    // 0x1811cff66: and r15d, edx
    *(bytes<0>*)<sym> = t1117;

    // 0x1811cff69: add r8d, r8d
    *(bytes<0>*)<sym> = t1118;

    // 0x1811cff6c: and esi, edx
    *(bytes<0>*)<sym> = t1119;

    // 0x1811cff74: neg r8d
    *(bytes<0>*)<sym> = t1120;

    // 0x1811cff77: cmp ecx, r14d
    *(bytes<0>*)<sym> = t1121;

    // 0x1811cff7e: cmp ecx, r15d
    *(bytes<0>*)<sym> = t1122;

    // 0x1811cff85: lea edx, [rax + r8]
    *(bytes<0>*)<sym> = t1123;

    // 0x1811cff89: add edx, 0xb340
    *(bytes<0>*)<sym> = t1124;

    // 0x1811cff8f: mov eax, edi
    *(bytes<0>*)<sym> = t1125;

    // 0x1811cff91: and eax, 0x10d6
    *(bytes<0>*)<sym> = t1126;

    // 0x1811cff96: and edx, r10d
    *(bytes<0>*)<sym> = t1127;

    // 0x1811cff99: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t1128;
    *(uint8_t*)0x7fff001fec66 = t1129;
    *(uint8_t*)0x7fff001fec65 = t1130;
    *(uint8_t*)0x7fff001fec64 = t1131;
    *(uint8_t*)0x7fff001fec63 = t1132;
    *(uint8_t*)0x7fff001fec62 = t1133;
    *(uint8_t*)0x7fff001fec61 = t1134;
    *(uint64_t*)0x7fff001fec60 = v21326;

    // 0x1811cffa2: cmp edx, esi
    *(bytes<0>*)<sym> = t1135;

    // 0x1811cffa7: cmp esi, r15d
    *(bytes<0>*)<sym> = t1136;

    // 0x1811cffaa: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t1137;

    // 0x1811cffb1: sub edi, eax
    *(bytes<0>*)<sym> = t1138;

    // 0x1811cffb3: shl edi, 0x12
    *(bytes<0>*)<sym> = t1139;

    // 0x1811cffb6: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = t1140;
    *(uint8_t*)0x7fff001feb9e = t1141;
    *(uint8_t*)0x7fff001feb9d = t1142;
    *(uint8_t*)0x7fff001feb9c = t1143;
    *(uint8_t*)0x7fff001feb9b = t1144;
    *(uint8_t*)0x7fff001feb9a = t1145;
    *(uint8_t*)0x7fff001feb99 = t1146;
    *(uint64_t*)0x7fff001feb98 = v21390;

    // 0x1811cffbd: lea eax, [r13 + 0x10]
    *(bytes<0>*)<sym> = t1147;

    // 0x1811cffc6: and eax, esi
    *(bytes<0>*)<sym> = t1148;

    // 0x1811cffc8: cmp eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1149;

    // 0x1811cffce: mov edx, r12d
    *(bytes<0>*)<sym> = t1150;

    // 0x1811cffd1: adc edx, 0
    *(bytes<0>*)<sym> = t1151;

    // 0x1811cffdd: and ecx, esi
    *(bytes<0>*)<sym> = t1152;

    // 0x1811cffdf: cmp ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1153;

    // 0x1811cffec: adc eax, 0
    *(bytes<0>*)<sym> = t1154;

    // 0x1811d0009: mov esi, dword ptr [r9 + rbx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811d000d: mov eax, r13d
    *(bytes<0>*)<sym> = t1155;

    // 0x1811d0010: shr eax, 2
    *(bytes<0>*)<sym> = t1156;

    // 0x1811d0018: and eax, edx
    *(bytes<0>*)<sym> = t1157;

    // 0x1811d001a: mov ecx, r13d
    *(bytes<0>*)<sym> = t1155;

    // 0x1811d001d: shr ecx, 0xd
    *(bytes<0>*)<sym> = t1158;

    // 0x1811d0020: and ecx, edx
    *(bytes<0>*)<sym> = t1159;

    // 0x1811d0022: imul edx, ecx, 0x439
    *(bytes<0>*)<sym> = t1160;

    // 0x1811d0028: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t1161;
    *(uint8_t*)0x7fff001fedae = t1162;
    *(uint8_t*)0x7fff001fedad = t1163;
    *(uint8_t*)0x7fff001fedac = t1164;
    *(uint8_t*)0x7fff001fedab = t1165;
    *(uint8_t*)0x7fff001fedaa = t1166;
    *(uint8_t*)0x7fff001feda9 = t1167;
    *(uint64_t*)0x7fff001feda8 = v21562;

    // 0x1811d002f: shl edx, 0xb
    *(bytes<0>*)<sym> = t1168;

    // 0x1811d0035: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t1169;
    *(uint8_t*)0x7fff001febf6 = t1170;
    *(uint8_t*)0x7fff001febf5 = t1171;
    *(uint8_t*)0x7fff001febf4 = t1172;
    *(uint8_t*)0x7fff001febf3 = t1173;
    *(uint8_t*)0x7fff001febf2 = t1174;
    *(uint8_t*)0x7fff001febf1 = t1175;
    *(uint64_t*)0x7fff001febf0 = v21578;

    // 0x1811d003c: imul r9d, eax, 0x1b6
    *(bytes<0>*)<sym> = t1176;

    // 0x1811d0046: shl edx, 0xb
    *(bytes<0>*)<sym> = t1177;

    // 0x1811d0049: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t1178;
    *(uint8_t*)0x7fff001fecfe = t1179;
    *(uint8_t*)0x7fff001fecfd = t1180;
    *(uint8_t*)0x7fff001fecfc = t1181;
    *(uint8_t*)0x7fff001fecfb = t1182;
    *(uint8_t*)0x7fff001fecfa = t1183;
    *(uint8_t*)0x7fff001fecf9 = t1184;
    *(uint64_t*)0x7fff001fecf8 = v21606;

    // 0x1811d0050: imul r12d, eax, 0x439
    *(bytes<0>*)<sym> = t1185;

    // 0x1811d0057: lea r10d, [rdx + r12]
    *(bytes<0>*)<sym> = t1186;

    // 0x1811d005b: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t1187;
    *(uint8_t*)0x7fff001fed96 = t1188;
    *(uint8_t*)0x7fff001fed95 = t1189;
    *(uint8_t*)0x7fff001fed94 = t1190;
    *(uint8_t*)0x7fff001fed93 = t1191;
    *(uint8_t*)0x7fff001fed92 = t1192;
    *(uint8_t*)0x7fff001fed91 = t1193;
    *(uint64_t*)0x7fff001fed90 = v21625;

    // 0x1811d0065: add r10d, r8d
    *(bytes<0>*)<sym> = t1194;

    // 0x1811d0068: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t1195;
    *(uint8_t*)0x7fff001fed06 = t1196;
    *(uint8_t*)0x7fff001fed05 = t1197;
    *(uint8_t*)0x7fff001fed04 = t1198;
    *(uint8_t*)0x7fff001fed03 = t1199;
    *(uint8_t*)0x7fff001fed02 = t1200;
    *(uint8_t*)0x7fff001fed01 = t1201;
    *(uint64_t*)0x7fff001fed00 = v21646;

    // 0x1811d0072: and esi, r10d
    *(bytes<0>*)<sym> = t1202;

    // 0x1811d0075: add esi, esi
    *(bytes<0>*)<sym> = t1203;

    // 0x1811d0077: lea r13d, [rdx + r10]
    *(bytes<0>*)<sym> = t1204;

    // 0x1811d007e: sub r13d, esi
    *(bytes<0>*)<sym> = t1205;

    // 0x1811d0085: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v21698;

    // 0x1811d0097: and esi, r11d
    *(bytes<0>*)<sym> = t1206;

    // 0x1811d00a0: and r14d, r8d
    *(bytes<0>*)<sym> = t1207;

    // 0x1811d00a3: and r10d, r8d
    *(bytes<0>*)<sym> = t1208;

    // 0x1811d00a6: and ebx, r11d
    *(bytes<0>*)<sym> = t1209;

    // 0x1811d00b1: and r15d, 0x1db44
    *(bytes<0>*)<sym> = t1210;

    // 0x1811d00b8: add r15d, r15d
    *(bytes<0>*)<sym> = t1211;

    // 0x1811d00bb: neg r15d
    *(bytes<0>*)<sym> = t1212;

    // 0x1811d00be: lea r8d, [r15 + r13]
    *(bytes<0>*)<sym> = t1213;

    // 0x1811d00c2: add r8d, 0x3db44
    *(bytes<0>*)<sym> = t1214;

    // 0x1811d00c9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t1215;
    *(uint8_t*)0x7fff001fee1e = t1216;
    *(uint8_t*)0x7fff001fee1d = t1217;
    *(uint8_t*)0x7fff001fee1c = t1218;
    *(uint8_t*)0x7fff001fee1b = t1219;
    *(uint8_t*)0x7fff001fee1a = t1220;
    *(uint8_t*)0x7fff001fee19 = t1221;
    *(uint64_t*)0x7fff001fee18 = v21787;

    // 0x1811d00d0: and r13d, edx
    *(bytes<0>*)<sym> = t1222;

    // 0x1811d00d3: add r15d, 0x3db44
    *(bytes<0>*)<sym> = t1223;

    // 0x1811d00da: and r15d, edx
    *(bytes<0>*)<sym> = t1224;

    // 0x1811d00e3: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = t1225;
    *(uint8_t*)0x7fff001febfe = t1226;
    *(uint8_t*)0x7fff001febfd = t1227;
    *(uint8_t*)0x7fff001febfc = t1228;
    *(uint8_t*)0x7fff001febfb = v15107;
    *(uint8_t*)0x7fff001febfa = v15108;
    *(uint8_t*)0x7fff001febf9 = v15109;
    *(uint64_t*)0x7fff001febf8 = v21715;

    // 0x1811d00ea: shr r8d, 0x12
    *(bytes<0>*)<sym> = t1229;

    // 0x1811d00ee: cmp ebx, esi
    *(bytes<0>*)<sym> = t1230;

    // 0x1811d00f5: imul eax, eax, 0x1ea
    *(bytes<0>*)<sym> = t1231;

    // 0x1811d00fb: imul ecx, ecx, 0x1b6
    *(bytes<0>*)<sym> = t1232;

    // 0x1811d0101: add ecx, eax
    *(bytes<0>*)<sym> = t1233;

    // 0x1811d0106: shr edx, 0x12
    *(bytes<0>*)<sym> = t1234;

    // 0x1811d0109: shr r9d, 0xb
    *(bytes<0>*)<sym> = t1235;

    // 0x1811d011a: and esi, eax
    *(bytes<0>*)<sym> = t1236;

    // 0x1811d011c: imul esi, esi, 0x439
    *(bytes<0>*)<sym> = t1237;

    // 0x1811d0129: shr edi, 0xb
    *(bytes<0>*)<sym> = t1238;

    // 0x1811d012e: cmp r12d, r14d
    *(bytes<0>*)<sym> = t1239;

    // 0x1811d0134: add esi, ecx
    *(bytes<0>*)<sym> = t1240;

    // 0x1811d0136: add edi, r9d
    *(bytes<0>*)<sym> = t1241;

    // 0x1811d0139: add edi, esi
    *(bytes<0>*)<sym> = t1242;

    // 0x1811d013b: mov qword ptr [rbp - 0x300], r10
    *(uint8_t*)0x7fff001feb37 = t1243;
    *(uint8_t*)0x7fff001feb36 = t1244;
    *(uint8_t*)0x7fff001feb35 = t1245;
    *(uint8_t*)0x7fff001feb34 = t1246;
    *(uint8_t*)0x7fff001feb33 = t1247;
    *(uint8_t*)0x7fff001feb32 = t1248;
    *(uint8_t*)0x7fff001feb31 = t1249;
    *(uint64_t*)0x7fff001feb30 = v21738;

    // 0x1811d0142: cmp r10d, r14d
    *(bytes<0>*)<sym> = t1250;

    // 0x1811d0145: adc edi, eax
    *(bytes<0>*)<sym> = t1251;

    // 0x1811d0149: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1252;
    *(uint8_t*)0x7fff001fedae = t1253;
    *(uint8_t*)0x7fff001fedad = t1254;
    *(uint8_t*)0x7fff001fedac = t1255;
    *(uint8_t*)0x7fff001fedab = t1256;
    *(uint8_t*)0x7fff001fedaa = t1257;
    *(uint8_t*)0x7fff001feda9 = t1258;
    *(uint64_t*)0x7fff001feda8 = v22007;

    // 0x1811d0150: shl eax, 4
    *(bytes<0>*)<sym> = t1259;

    // 0x1811d0153: or eax, edx
    *(bytes<0>*)<sym> = t1260;

    // 0x1811d0158: shr ecx, 0x11
    *(bytes<0>*)<sym> = t1261;

    // 0x1811d015d: shl edx, 5
    *(bytes<0>*)<sym> = t1262;

    // 0x1811d0160: or edx, ecx
    *(bytes<0>*)<sym> = t1263;

    // 0x1811d0165: shr ecx, 0x11
    *(bytes<0>*)<sym> = t1264;

    // 0x1811d0168: and edx, ecx
    *(bytes<0>*)<sym> = t1265;

    // 0x1811d016a: sub r8d, edx
    *(bytes<0>*)<sym> = t1266;

    // 0x1811d016d: add r8d, eax
    *(bytes<0>*)<sym> = t1267;

    // 0x1811d0173: shr eax, 0x11
    *(bytes<0>*)<sym> = t1268;

    // 0x1811d0176: cmp ebx, r13d
    *(bytes<0>*)<sym> = t1269;

    // 0x1811d017e: lea eax, [rax + r8*2]
    *(bytes<0>*)<sym> = t1270;

    // 0x1811d0182: and eax, 0xe4d
    *(bytes<0>*)<sym> = t1271;

    // 0x1811d0190: and ecx, edx
    *(bytes<0>*)<sym> = t1272;

    // 0x1811d0192: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1273;
    *(uint8_t*)0x7fff001fee1e = t1274;
    *(uint8_t*)0x7fff001fee1d = t1275;
    *(uint8_t*)0x7fff001fee1c = t1276;
    *(uint8_t*)0x7fff001fee1b = t1277;
    *(uint8_t*)0x7fff001fee1a = t1278;
    *(uint8_t*)0x7fff001fee19 = t1279;
    *(uint64_t*)0x7fff001fee18 = v22150;

    // 0x1811d0196: cmp r15d, ecx
    *(bytes<0>*)<sym> = t1280;

    // 0x1811d019d: cmp r15d, r13d
    *(bytes<0>*)<sym> = t1281;

    // 0x1811d01a5: sub r8d, eax
    *(bytes<0>*)<sym> = t1282;

    // 0x1811d01a8: shl r8d, 0x12
    *(bytes<0>*)<sym> = t1283;

    // 0x1811d01ac: mov qword ptr [rbp - 0x2a0], r8
    *(uint8_t*)0x7fff001feb97 = t1284;
    *(uint8_t*)0x7fff001feb96 = t1285;
    *(uint8_t*)0x7fff001feb95 = t1286;
    *(uint8_t*)0x7fff001feb94 = t1287;
    *(uint8_t*)0x7fff001feb93 = t1288;
    *(uint8_t*)0x7fff001feb92 = t1289;
    *(uint8_t*)0x7fff001feb91 = t1290;
    *(uint64_t*)0x7fff001feb90 = v22210;

    // 0x1811d01b7: lea eax, [r14 + 0x14]
    *(bytes<0>*)<sym> = t1291;

    // 0x1811d01c0: and eax, ecx
    *(bytes<0>*)<sym> = t1292;

    // 0x1811d01c4: cmp eax, 0x14
    *(bytes<0>*)<sym> = t1293;

    // 0x1811d01ce: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t1294;

    // 0x1811d01de: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t1295;

    // 0x1811d01e7: and eax, ecx
    *(bytes<0>*)<sym> = t1296;

    // 0x1811d01f0: add eax, ebx
    *(bytes<0>*)<sym> = t1297;

    // 0x1811d0214: mov edx, dword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811d021e: mov esi, dword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811d0226: and eax, ecx
    *(bytes<0>*)<sym> = t1298;

    // 0x1811d0228: add edx, esi
    *(bytes<0>*)<sym> = t1299;

    // 0x1811d022d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t1300;
    *(uint8_t*)0x7fff001fee0e = t1301;
    *(uint8_t*)0x7fff001fee0d = t1302;
    *(uint8_t*)0x7fff001fee0c = t1303;
    *(uint8_t*)0x7fff001fee0b = v15107;
    *(uint8_t*)0x7fff001fee0a = v15108;
    *(uint8_t*)0x7fff001fee09 = v15109;
    *(uint64_t*)0x7fff001fee08 = v22360;

    // 0x1811d0234: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1304;
    *(uint8_t*)0x7fff001fed16 = t1305;
    *(uint8_t*)0x7fff001fed15 = t1306;
    *(uint8_t*)0x7fff001fed14 = t1307;
    *(uint8_t*)0x7fff001fed13 = v15107;
    *(uint8_t*)0x7fff001fed12 = v15108;
    *(uint8_t*)0x7fff001fed11 = v15109;
    *(uint64_t*)0x7fff001fed10 = v22364;

    // 0x1811d023d: sub edx, eax
    *(bytes<0>*)<sym> = t1308;

    // 0x1811d023f: sub edx, eax
    *(bytes<0>*)<sym> = t1309;

    // 0x1811d0249: and r9d, edi
    *(bytes<0>*)<sym> = t1310;

    // 0x1811d024e: add ecx, edi
    *(bytes<0>*)<sym> = t1311;

    // 0x1811d025b: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v22454;

    // 0x1811d026b: and edi, r10d
    *(bytes<0>*)<sym> = t1312;

    // 0x1811d026e: and esi, r10d
    *(bytes<0>*)<sym> = t1313;

    // 0x1811d0274: and r8d, r10d
    *(bytes<0>*)<sym> = t1314;

    // 0x1811d0277: add r9d, r9d
    *(bytes<0>*)<sym> = t1315;

    // 0x1811d027a: and ecx, r10d
    *(bytes<0>*)<sym> = t1316;

    // 0x1811d027d: neg r9d
    *(bytes<0>*)<sym> = t1317;

    // 0x1811d0280: shr r11d, 0x12
    *(bytes<0>*)<sym> = t1318;

    // 0x1811d0284: shr r12d, 0x12
    *(bytes<0>*)<sym> = t1319;

    // 0x1811d0288: shr eax, 0x11
    *(bytes<0>*)<sym> = t1320;

    // 0x1811d028b: cmp esi, r8d
    *(bytes<0>*)<sym> = t1321;

    // 0x1811d0292: cmp esi, edi
    *(bytes<0>*)<sym> = t1322;

    // 0x1811d0294: lea esi, [rdx + r9 + 0x113b1]
    *(bytes<0>*)<sym> = t1323;

    // 0x1811d02a0: sub r12d, eax
    *(bytes<0>*)<sym> = t1324;

    // 0x1811d02a6: and eax, 0x16ad
    *(bytes<0>*)<sym> = t1325;

    // 0x1811d02ab: and esi, r10d
    *(bytes<0>*)<sym> = t1326;

    // 0x1811d02ae: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = t1327;
    *(uint8_t*)0x7fff001feb7e = t1328;
    *(uint8_t*)0x7fff001feb7d = t1329;
    *(uint8_t*)0x7fff001feb7c = t1330;
    *(uint8_t*)0x7fff001feb7b = t1331;
    *(uint8_t*)0x7fff001feb7a = t1332;
    *(uint8_t*)0x7fff001feb79 = t1333;
    *(uint64_t*)0x7fff001feb78 = v22604;

    // 0x1811d02b7: cmp esi, ecx
    *(bytes<0>*)<sym> = t1334;

    // 0x1811d02bc: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1335;

    // 0x1811d02bf: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t1336;

    // 0x1811d02c7: sub r12d, eax
    *(bytes<0>*)<sym> = t1337;

    // 0x1811d02ca: shl r12d, 0x12
    *(bytes<0>*)<sym> = t1338;

    // 0x1811d02ce: mov qword ptr [rbp - 0x2b0], r12
    *(uint8_t*)0x7fff001feb87 = t1339;
    *(uint8_t*)0x7fff001feb86 = t1340;
    *(uint8_t*)0x7fff001feb85 = t1341;
    *(uint8_t*)0x7fff001feb84 = t1342;
    *(uint8_t*)0x7fff001feb83 = t1343;
    *(uint8_t*)0x7fff001feb82 = t1344;
    *(uint8_t*)0x7fff001feb81 = t1345;
    *(uint64_t*)0x7fff001feb80 = v22668;

    // 0x1811d02d5: lea eax, [r14 + 0x18]
    *(bytes<0>*)<sym> = t1346;

    // 0x1811d02de: and eax, esi
    *(bytes<0>*)<sym> = t1347;

    // 0x1811d02e0: cmp eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1348;

    // 0x1811d02e6: mov edx, r13d
    *(bytes<0>*)<sym> = t1349;

    // 0x1811d02e9: adc edx, 0
    *(bytes<0>*)<sym> = t1350;

    // 0x1811d02f5: and ecx, esi
    *(bytes<0>*)<sym> = t1351;

    // 0x1811d02f7: cmp ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1352;

    // 0x1811d02fd: mov eax, ebx
    *(bytes<0>*)<sym> = t1353;

    // 0x1811d02ff: adc eax, 0
    *(bytes<0>*)<sym> = t1354;

    // 0x1811d0324: mov r12d, dword ptr [rax + rbx]
    *(bytes<0>*)<sym> = t1095;

    // 0x1811d0354: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1811d0360: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v22841;

    // 0x1811d037c: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1811d0389: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22897;

    // 0x1811d03a3: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22916;

    // 0x1811d03b2: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v22964;

    // 0x1811d03bc: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t1355;
    *(uint8_t*)0x7fff001fedee = t1356;
    *(uint8_t*)0x7fff001feded = t1357;
    *(uint8_t*)0x7fff001fedec = t1358;
    *(uint8_t*)0x7fff001fedeb = v15107;
    *(uint8_t*)0x7fff001fedea = v15108;
    *(uint8_t*)0x7fff001fede9 = v15109;
    *(uint64_t*)0x7fff001fede8 = v22802;

    // 0x1811d03c5: and edi, edx
    *(bytes<0>*)<sym> = t1359;

    // 0x1811d03d3: and esi, edx
    *(bytes<0>*)<sym> = t1359;

    // 0x1811d03d8: and r15d, edx
    *(bytes<0>*)<sym> = t1359;

    // 0x1811d03e3: and r13d, edx
    *(bytes<0>*)<sym> = t1360;

    // 0x1811d03e6: add r13d, r13d
    *(bytes<0>*)<sym> = t1361;

    // 0x1811d03ec: add r11d, edx
    *(bytes<0>*)<sym> = t1362;

    // 0x1811d03f4: and r11d, edx
    *(bytes<0>*)<sym> = t1363;

    // 0x1811d03f7: neg r13d
    *(bytes<0>*)<sym> = t1364;

    // 0x1811d03fa: shr r12d, 0x12
    *(bytes<0>*)<sym> = t1365;

    // 0x1811d03fe: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d0405: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d0408: lea r15d, [rcx + r13 + 0x13f78]
    *(bytes<0>*)<sym> = t1366;

    // 0x1811d044d: cmp dword ptr [rbp - 0x118], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d0460: mov qword ptr [rbp - 0x2e0], rbx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v23011;

    // 0x1811d0467: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d0470: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v23251;

    // 0x1811d048d: shr ecx, 0x11
    *(bytes<0>*)<sym> = t1367;

    // 0x1811d0497: and r15d, ecx
    *(bytes<0>*)<sym> = t1368;

    // 0x1811d049a: mov qword ptr [rbp - 0x2d0], r15
    *(uint8_t*)0x7fff001feb67 = t1369;
    *(uint8_t*)0x7fff001feb66 = t1370;
    *(uint8_t*)0x7fff001feb65 = t1371;
    *(uint8_t*)0x7fff001feb64 = t1372;
    *(uint8_t*)0x7fff001feb63 = t1373;
    *(uint8_t*)0x7fff001feb62 = t1374;
    *(uint8_t*)0x7fff001feb61 = t1375;
    *(uint64_t*)0x7fff001feb60 = v23331;

    // 0x1811d04a3: cmp r15d, r11d
    *(bytes<0>*)<sym> = t1376;

    // 0x1811d04a9: sub r12d, edx
    *(bytes<0>*)<sym> = t1377;

    // 0x1811d04b0: and edx, 0x1422
    *(bytes<0>*)<sym> = t1378;

    // 0x1811d04bb: cmp r11d, esi
    *(bytes<0>*)<sym> = t1379;

    // 0x1811d04c2: lea eax, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t1380;

    // 0x1811d04c5: sub r12d, eax
    *(bytes<0>*)<sym> = t1381;

    // 0x1811d04cc: add eax, 0x1c
    *(bytes<0>*)<sym> = t1382;

    // 0x1811d04cf: shl r12d, 0x12
    *(bytes<0>*)<sym> = t1383;

    // 0x1811d04d3: mov qword ptr [rbp - 0x2c8], r12
    *(uint8_t*)0x7fff001feb6f = t1384;
    *(uint8_t*)0x7fff001feb6e = t1385;
    *(uint8_t*)0x7fff001feb6d = t1386;
    *(uint8_t*)0x7fff001feb6c = t1387;
    *(uint8_t*)0x7fff001feb6b = t1388;
    *(uint8_t*)0x7fff001feb6a = t1389;
    *(uint8_t*)0x7fff001feb69 = t1390;
    *(uint64_t*)0x7fff001feb68 = v23427;

    // 0x1811d04df: and eax, esi
    *(bytes<0>*)<sym> = t1391;

    // 0x1811d04e1: cmp eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1392;

    // 0x1811d04eb: adc edx, 0
    *(bytes<0>*)<sym> = t1393;

    // 0x1811d04f7: and ecx, esi
    *(bytes<0>*)<sym> = t1394;

    // 0x1811d04f9: cmp ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1395;

    // 0x1811d0506: adc eax, 0
    *(bytes<0>*)<sym> = t1396;

    // 0x1811d054b: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0xe0;
    *(uint8_t*)0x7fff001feb5e = 0xab;
    *(uint8_t*)0x7fff001feb5d = 0xda;
    *(uint8_t*)0x7fff001feb5c = 0x71;
    *(uint8_t*)0x7fff001feb5b = 0xfd;
    *(uint8_t*)0x7fff001feb5a = 0xa6;
    *(uint8_t*)0x7fff001feb59 = 0x2c;
    *(uint64_t*)0x7fff001feb58 = v23568;

    // 0x1811d05b2: mov qword ptr [rbp - 0x2f0], r8
    *(uint8_t*)0x7fff001feb47 = t1397;
    *(uint8_t*)0x7fff001feb46 = t1398;
    *(uint8_t*)0x7fff001feb45 = t1399;
    *(uint8_t*)0x7fff001feb44 = t1400;
    *(uint8_t*)0x7fff001feb43 = t1401;
    *(uint8_t*)0x7fff001feb42 = t1402;
    *(uint8_t*)0x7fff001feb41 = t1403;
    *(uint64_t*)0x7fff001feb40 = v23682;

    // 0x1811d05fa: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23766;

    // 0x1811d0630: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23816;

    // 0x1811d064b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t1404;
    *(uint8_t*)0x7fff001fecae = t1405;
    *(uint8_t*)0x7fff001fecad = t1406;
    *(uint8_t*)0x7fff001fecac = t1407;
    *(uint8_t*)0x7fff001fecab = t1408;
    *(uint8_t*)0x7fff001fecaa = t1409;
    *(uint8_t*)0x7fff001feca9 = t1410;
    *(uint64_t*)0x7fff001feca8 = v23842;

    // 0x1811d0655: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = t1411;
    *(uint8_t*)0x7fff001fee14 = t1411;

    // 0x1811d0694: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1412;
    *(uint8_t*)0x7fff001fed46 = t1413;
    *(uint8_t*)0x7fff001fed45 = t1414;
    *(uint8_t*)0x7fff001fed44 = t1415;
    *(uint8_t*)0x7fff001fed43 = t1416;
    *(uint8_t*)0x7fff001fed42 = t1417;
    *(uint8_t*)0x7fff001fed41 = t1418;
    *(uint64_t*)0x7fff001fed40 = v23926;

    // 0x1811d069f: mov byte ptr [rbp - 0x1d], r14b
    *(uint8_t*)0x7fff001fee13 = t1419;
    *(uint8_t*)0x7fff001fee13 = t1419;
```
