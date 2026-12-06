# Devirtualized pseudocode — chain bdll_1803a24de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a24de` |
| seed | `0xf2a8cbed57c6b5ca` |
| insns_emulated | `10000` |
| expected_insns | `825` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4976ce79217e76e9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1842 |
| raw mem_writes | 18232 |
| stmts after lifting | 20074 |
| constant-only writes before fold | 18370 |
| constant-only writes after fold  | 18370 |
| byte-stores coalesced | 266 |
| stmts killed by DCE | 17731 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xf783b493d074adda
   rdx = 0xc793c81e29d86140
   r12 = 0x0
   r13 = 0x220
   rsp = 0x7fff001fef48
   rip = 0x4976ce79217e76eb
```

## CSE common sub-expressions

```
    t1 = (v3063 - v3044)
    t2 = (v3048 + v3065)
    t3 = (v3050 + v3065)
    t4 = (v2917 - v3044)
    t5 = (v3152 - v3126)
    t6 = (v3179 + v3171)
    t7 = (v3126 + v3044)
    t8 = (v3619 ^ v3617)
    t9 = (v3621 * v3617)
   t10 = (v3632 >> 0x3c)
   t11 = (v3641 >> 0x20)
   t12 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t13 = (v3650 ^ v3628)
   t14 = (v3675 * v3617)
   t15 = (v3688 ^ v3686)
   t16 = (v3690 * v3686)
   t17 = (v3701 >> 0x3c)
   t18 = (v3710 >> 0x20)
   t19 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t20 = (v3719 ^ v3697)
   t21 = (v3726 * v3686)
   t22 = (v3733 ^ v3682)
   t23 = (v3744 ^ v3737)
   t24 = (v3755 ^ v3753)
   t25 = (v3757 * v3753)
   t26 = (v3768 >> 0x3c)
   t27 = (v3777 >> 0x20)
   t28 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t29 = (v3786 ^ v3764)
   t30 = (v3793 * v3753)
   t31 = (v3800 ^ v3682)
   t32 = (v3811 ^ v3804)
   t33 = (v3813 | v3746)
   t34 = concat(extract<63:8>(v3746), ((v3865 == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v3746), 0x0)
   t36 = (v3878 ^ v3876)
   t37 = (v3880 * v3876)
   t38 = (v3891 >> 0x3c)
   t39 = (v3900 >> 0x20)
   t40 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t41 = (v3909 ^ v3887)
   t42 = (v3916 * v3876)
   t43 = (v3923 ^ v3682)
   t44 = concat(0x0, ((v3942 == 1) ? 0x1 : 0x0))
   t45 = (v3029 ^ v3968)
   t46 = (v3970 * v3968)
   t47 = (v3981 >> 0x3c)
   t48 = (v3990 >> 0x20)
   t49 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t50 = (v3999 ^ v3977)
   t51 = (v4006 * v3968)
   t52 = (v4013 ^ v3682)
   t53 = (v4040 + v4032)
   t54 = (v4095 ^ v4091)
   t55 = (v4097 * v4091)
   t56 = (v4108 >> 0x3c)
   t57 = (v4117 >> 0x20)
   t58 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t59 = (v4126 ^ v4104)
   t60 = (v4141 * v4091)
   t61 = (v4154 ^ v4152)
   t62 = (v4156 * v4152)
   t63 = (v4167 >> 0x3c)
   t64 = (v4176 >> 0x20)
   t65 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t66 = (v4185 ^ v4163)
   t67 = (v4192 * v4152)
   t68 = (v4199 ^ v4148)
   t69 = concat(0x0, ((v4256 == 1) ? 0x1 : 0x0))
   t70 = (v4266 ^ v4264)
   t71 = (v4268 * v4264)
   t72 = (v4279 >> 0x3c)
   t73 = (v4288 >> 0x20)
   t74 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t75 = (v4297 ^ v4275)
   t76 = (v4304 * v4264)
   t77 = (v4311 ^ v4148)
   t78 = concat(extract<63:8>(v4032), ((v4330 == 1) ? 0x1 : 0x0))
   t79 = (v4340 ^ v4338)
   t80 = (v4342 * v4338)
   t81 = (v4353 >> 0x3c)
   t82 = (v4362 >> 0x20)
   t83 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t84 = (v4371 ^ v4349)
   t85 = (v4378 * v4338)
   t86 = (v4385 ^ v4148)
   t87 = zext<?>(v4396)
   t88 = concat(extract<63:8>(v4397), (((v4330 == 1) ? 0x1 : 0x0) & ((v4256 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((v4414 == 1) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v4397), ((((v4330 == 1) ? 0x1 : 0x0) & ((v4256 == 1) ? 0x1 : 0x0)) & ((v4414 == 1) ? 0x1 : 0x0)))
   t91 = zext<?>(v4940)
   t92 = (v5416 + v2818)
   t93 = (v5418 - v5551)
   t94 = (v5674 + v5676)
   t95 = (v5678 + v5551)
   t96 = (v5738 + v5676)
   t97 = (v5769 + v5761)
   t98 = (v5810 - v5551)
   t99 = (v5820 - v5551)
  t100 = (v5938 - v5940)
  t101 = -(v5940)
  t102 = (v6036 + v5676)
  t103 = (v6038 + v6048)
  t104 = concat(0x6000000004, ((v4256 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6065)
  t106 = concat(extract<63:8>(v6066), (((v4256 == 1) ? 0x1 : 0x0) & ((v4414 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v6066), ((((v4256 == 1) ? 0x1 : 0x0) & ((v4414 == 1) ? 0x1 : 0x0)) & ((v4330 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v5982), 0x0)
  t110 = concat(0x0, (((v4330 == 1) ? 0x1 : 0x0) & ((v4414 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, ((((v4330 == 1) ? 0x1 : 0x0) & ((v4414 == 1) ? 0x1 : 0x0)) & ((v4256 == 1) ? 0x1 : 0x0)))
  t112 = zext<?>(v6140)
  t113 = zext<?>(v6159)
  t114 = concat(extract<63:16>(v6160), 0x0)
  t115 = zext<?>(v6168)
  t116 = (v6055 >> 0x8)
  t117 = (v6196 + v6189)
  t118 = (v7953 - v7938)
  t119 = (v7965 - v7944)
  t120 = (v7975 + v7967)
  t121 = (v7944 + v7938)
  t122 = (v8095 - v8088)
  t123 = (v8105 + v8097)
  t124 = (v8088 + v7938)
  t125 = (v8157 - v8150)
  t126 = (v8167 + v8159)
  t127 = (v8150 + v8127)
  t128 = (v8206 - v8199)
  t129 = (v8216 + v8208)
  t130 = (v8199 + v8127)
  t131 = (v7957 - v8259)
  t132 = (v8285 + v8277)
  t133 = (v8259 + v8127)
  t134 = (v8335 - v7955)
  t135 = (v8328 + v8350)
  t136 = (v8366 + v8358)
  t137 = (v8385 - v8127)
  t138 = (v8387 - v8378)
  t139 = (v8456 + v8395)
  t140 = (v8348 + v8528)
  t141 = (v8378 + v8350)
  t142 = (v8780 - v8528)
  t143 = (v8796 + v8788)
  t144 = (v8834 ^ v8832)
  t145 = (v8838 * v8832)
  t146 = (v8849 >> 0x3c)
  t147 = (v8858 >> 0x20)
  t148 = (v8860 >> (zext<64>(extract<7:0>(v8851)) & 0x3f))
  t149 = (v8867 ^ v8845)
  t150 = (v8882 * v8832)
  t151 = (v8895 ^ v8893)
  t152 = (v8897 * v8893)
  t153 = (v8908 >> 0x3c)
  t154 = (v8917 >> 0x20)
  t155 = (v8919 >> (zext<64>(extract<7:0>(v8910)) & 0x3f))
  t156 = (v8926 ^ v8904)
  t157 = (v8942 ^ v8940)
  t158 = (v8944 * v8940)
  t159 = (v8955 >> 0x3c)
  t160 = (v8964 >> 0x20)
  t161 = (v8966 >> (zext<64>(extract<7:0>(v8957)) & 0x3f))
  t162 = (v8933 * v8893)
  t163 = (v8973 ^ v8951)
  t164 = (v8984 * v8940)
  t165 = (v8889 ^ v8980)
  t166 = (v9017 + v8999)
  t167 = (v8991 ^ v8980)
  t168 = concat(extract<63:8>(v8999), ((v9042 == 1) ? 0x1 : 0x0))
  t169 = (v9052 ^ v9050)
  t170 = (v9067 * v9050)
  t171 = (v9078 >> 0x3c)
  t172 = (v9087 >> 0x20)
  t173 = (v9089 >> (zext<64>(extract<7:0>(v9080)) & 0x3f))
  t174 = (v9096 ^ v9074)
  t175 = (v9103 * v9050)
  t176 = (v9110 ^ v8980)
  t177 = concat(0x0, ((v9136 == 1) ? 0x1 : 0x0))
  t178 = (v9261 ^ v9259)
  t179 = (v9263 * v9259)
  t180 = (v9274 >> 0x3c)
  t181 = (v9283 >> 0x20)
  t182 = (v9285 >> (zext<64>(extract<7:0>(v9276)) & 0x3f))
  t183 = (v9292 ^ v9270)
  t184 = (v9308 * v9259)
  t185 = (v9315 ^ v8980)
  t186 = zext<?>(v9326)
  t187 = concat(extract<63:8>(v9327), (((v9136 == 1) ? 0x1 : 0x0) & ((v9042 == 1) ? 0x1 : 0x0)))
  t188 = concat(0x0, ((v9351 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v9355)
  t190 = zext<?>(v9472)
  t191 = zext<?>(v9482)
  t192 = (v9019 * v9483)
  t193 = (v9835 - v9501)
  t194 = (v9845 + v9837)
  t195 = (v10098 - v9921)
  t196 = (v10288 - v9921)
  t197 = (v10295 - v10112)
  t198 = (v10311 + v10303)
  t199 = (v10325 + v9921)
  t200 = (v10357 - v10349)
  t201 = (v10464 - v9921)
  t202 = (v10466 - v10112)
  t203 = (v10538 + v10490)
  t204 = (v10916 - v9921)
  t205 = (v10943 - v10112)
  t206 = (v10983 + v10975)
  t207 = (v9921 + v10925)
  t208 = (v10993 + v10325)
  t209 = (v11025 + v11017)
  t210 = (v11069 * v9483)
  t211 = (v11075 + v11071)
  t212 = (v11108 + v11100)
  t213 = (v11100 - v11120)
  t214 = (v11154 + v11135)
  t215 = (v11297 - v11299)
  t216 = (v11313 * v11299)
  t217 = (v11315 - v11309)
  t218 = (v11299 + v11331)
  t219 = -(v11331)
  t220 = -(v11378)
  t221 = (v11394 * v11378)
  t222 = (v11396 - v11390)
  t223 = (v11378 + v11412)
  t224 = -(v11412)
  t225 = (v11459 * v11461)
  t226 = -(v11501)
  t227 = (v11519 - v11513)
  t228 = (v11501 + v11539)
  t229 = -(v11539)
  t230 = (v11586 + v8127)
  t231 = (v11588 + v11600)
  t232 = concat(0x4ed671, (0xb9 - extract<7:0>(v11607)))
  t233 = zext<?>(v11638)
  t234 = concat(extract<63:8>(v11636), (v9471 & ((v9351 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x4ed6, (zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0)))))
  t236 = zext<?>(v11659)
  t237 = concat(extract<63:8>(v11660), (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607)))
  t238 = concat(0x0, (0xc2 - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607))))
  t239 = concat(0x0, ((v9042 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, (((v9042 == 1) ? 0x1 : 0x0) & ((v9351 == 1) ? 0x1 : 0x0)))
  t241 = zext<?>(v11713)
  t242 = zext<?>(v11718)
  t243 = (v11607 >> 0x8)
  t244 = (v11746 - v11737)
  t245 = (v11753 * v11719)
  t246 = (v11761 + v11737)
  t247 = (v11797 - v11773)
  t248 = concat(0x0, (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607)))
  t249 = concat(0xf9d6051a5096f4, (0x9b - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607))))
  t250 = concat(0x509600, (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607)))
  t251 = concat(0xf9d6051a509600, (0x76 - (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607))))
  t252 = zext<?>(v12048)
  t253 = concat(extract<63:16>(v12049), (zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a))
  t254 = zext<?>(v12055)
  t255 = concat(extract<63:8>(v12056), (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t256 = concat(extract<63:8>(v11660), 0x68)
  t257 = concat(extract<63:8>(v11660), (0x68 - (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t258 = concat(0x0, (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t259 = concat(0x0, (0xa1 - (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t260 = concat(0x0, (0xaf - (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63)))
  t261 = (v12196 + v8999)
  t262 = concat(0x0, (0x62 - extract<7:0>(v12204)))
  t263 = concat(0x0, extract<7:0>(v12204))
  t264 = concat(0x4d62fd, (0x5f - extract<7:0>(v12204)))
  t265 = (v12204 >> 0x8)
  t266 = (v12325 - v12318)
  t267 = (v12367 - v12355)
  t268 = (v12390 - v12355)
  t269 = -(v12426)
  t270 = (v12436 - v11811)
  t271 = (v12466 + v12458)
  t272 = concat(extract<63:8>(v12458), 0x0)
  t273 = concat(extract<63:8>(v12458), (extract<7:0>((zext<16>((0xb9 - extract<7:0>(v11607))) * zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))))) + extract<7:0>(v11607)))
  t274 = (v12504 >> 0x30)
  t275 = (v12480 >> 0x20)
  t276 = (v12552 * v11719)
  t277 = (v12560 + v12536)
  t278 = (v12572 - v12564)
  t279 = -(v12596)
  t280 = (v12606 - v12588)
  t281 = (v12638 + v12630)
  t282 = concat(extract<63:8>(v12622), 0x0)
  t283 = concat(extract<63:8>(v12622), (extract<7:0>((zext<?>((v9471 & ((v9351 == 1) ? 0x1 : 0x0))) * 0x9a)) + 0x63))
  t284 = (v12674 >> 0x30)
  t285 = (v12652 >> 0x20)
  t286 = concat(0x0, (0xa6 - extract<7:0>(v12204)))
  t287 = concat(0x500f4f, (0xad - extract<7:0>(v12204)))
  t288 = zext<?>(v12878)
  t289 = concat(extract<63:16>(v12879), 0x0)
  t290 = (v12921 >> 0x30)
  t291 = (v12913 >> 0x20)
  t292 = (v12953 * v9483)
  t293 = (v12971 + v12963)
  t294 = (v12995 + v12993)
  t295 = (v12955 + v9164)
  t296 = (v13017 + v11120)
  t297 = (v13057 + v13049)
  t298 = (v13059 + v11048)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2247)
  t356 = extract<55:48>(v2247)
  t357 = extract<47:40>(v2247)
  t358 = extract<39:32>(v2247)
  t359 = extract<31:24>(v2247)
  t360 = extract<23:16>(v2247)
  t361 = extract<15:8>(v2247)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2818)
  t384 = extract<55:48>(v2818)
  t385 = extract<47:40>(v2818)
  t386 = extract<39:32>(v2818)
  t387 = extract<31:24>(v2818)
  t388 = extract<23:16>(v2818)
  t389 = extract<15:8>(v2818)
  t390 = extract<63:56>(v2831)
  t391 = extract<55:48>(v2831)
  t392 = extract<47:40>(v2831)
  t393 = extract<39:32>(v2831)
  t394 = extract<31:24>(v2831)
  t395 = extract<23:16>(v2831)
  t396 = extract<15:8>(v2831)
  t397 = extract<63:56>(v2857)
  t398 = extract<55:48>(v2857)
  t399 = extract<47:40>(v2857)
  t400 = extract<39:32>(v2857)
  t401 = extract<31:24>(v2857)
  t402 = extract<23:16>(v2857)
  t403 = extract<15:8>(v2857)
  t404 = extract<63:56>(v2872)
  t405 = extract<55:48>(v2872)
  t406 = extract<47:40>(v2872)
  t407 = extract<39:32>(v2872)
  t408 = extract<31:24>(v2872)
  t409 = extract<23:16>(v2872)
  t410 = extract<15:8>(v2872)
  t411 = extract<63:56>(v2986)
  t412 = extract<55:48>(v2986)
  t413 = extract<47:40>(v2986)
  t414 = extract<39:32>(v2986)
  t415 = extract<31:24>(v2986)
  t416 = extract<23:16>(v2986)
  t417 = extract<15:8>(v2986)
  t418 = extract<63:56>(v3065)
  t419 = extract<55:48>(v3065)
  t420 = extract<47:40>(v3065)
  t421 = extract<39:32>(v3065)
  t422 = extract<31:24>(v3065)
  t423 = extract<23:16>(v3065)
  t424 = extract<15:8>(v3065)
  t425 = extract<63:56>(v3084)
  t426 = extract<55:48>(v3084)
  t427 = extract<47:40>(v3084)
  t428 = extract<39:32>(v3084)
  t429 = extract<31:24>(v3084)
  t430 = extract<23:16>(v3084)
  t431 = extract<15:8>(v3084)
  t432 = extract<63:56>(v3103)
  t433 = extract<55:48>(v3103)
  t434 = extract<47:40>(v3103)
  t435 = extract<39:32>(v3103)
  t436 = extract<31:24>(v3103)
  t437 = extract<23:16>(v3103)
  t438 = extract<15:8>(v3103)
  t439 = extract<63:56>(v3044)
  t440 = extract<55:48>(v3044)
  t441 = extract<47:40>(v3044)
  t442 = extract<39:32>(v3044)
  t443 = extract<31:24>(v3044)
  t444 = extract<23:16>(v3044)
  t445 = extract<15:8>(v3044)
  t446 = (v3927 - v3934)
  t447 = (v4241 - v4248)
  t448 = ((v4256 == 1) ? 0x1 : 0x0)
  t449 = (v4315 - v4322)
  t450 = extract<31:0>(v4332)
  t451 = (v4389 - v4406)
  t452 = ((v4414 == 1) ? 0x1 : 0x0)
  t453 = ((((v4330 == 1) ? 0x1 : 0x0) & ((v4256 == 1) ? 0x1 : 0x0)) & ((v4414 == 1) ? 0x1 : 0x0))
  t454 = zext<?>(v4939)
  t455 = extract<63:56>(v5694)
  t456 = extract<55:48>(v5694)
  t457 = extract<47:40>(v5694)
  t458 = extract<39:32>(v5694)
  t459 = extract<31:24>(v5694)
  t460 = extract<23:16>(v5694)
  t461 = extract<15:8>(v5694)
  t462 = extract<63:56>(v5854)
  t463 = extract<55:48>(v5854)
  t464 = extract<47:40>(v5854)
  t465 = extract<39:32>(v5854)
  t466 = extract<31:24>(v5854)
  t467 = extract<23:16>(v5854)
  t468 = extract<15:8>(v5854)
  t469 = extract<63:56>(v5982)
  t470 = extract<55:48>(v5982)
  t471 = extract<47:40>(v5982)
  t472 = extract<39:32>(v5982)
  t473 = extract<31:24>(v5982)
  t474 = extract<23:16>(v5982)
  t475 = extract<15:8>(v5982)
  t476 = extract<31:0>(v6063)
  t477 = ((((v4330 == 1) ? 0x1 : 0x0) & ((v4414 == 1) ? 0x1 : 0x0)) & ((v4256 == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v6139)
  t479 = extract<31:0>((0xffffffffffffffcd + v6055))
  t480 = extract<31:0>(v6164)
  t481 = extract<63:56>(v6863)
  t482 = extract<55:48>(v6863)
  t483 = extract<47:40>(v6863)
  t484 = extract<39:32>(v6863)
  t485 = extract<31:24>(v6863)
  t486 = extract<23:16>(v6863)
  t487 = extract<15:8>(v6863)
  t488 = extract<63:56>(v6867)
  t489 = extract<55:48>(v6867)
  t490 = extract<47:40>(v6867)
  t491 = extract<39:32>(v6867)
  t492 = extract<31:24>(v6867)
  t493 = extract<23:16>(v6867)
  t494 = extract<63:56>(v6883)
  t495 = extract<55:48>(v6883)
  t496 = extract<47:40>(v6883)
  t497 = extract<39:32>(v6883)
  t498 = extract<31:24>(v6883)
  t499 = extract<23:16>(v6883)
  t500 = extract<15:8>(v6883)
  t501 = extract<63:56>(v6841)
  t502 = extract<55:48>(v6841)
  t503 = extract<47:40>(v6841)
  t504 = extract<39:32>(v6841)
  t505 = extract<31:24>(v6841)
  t506 = extract<23:16>(v6841)
  t507 = extract<15:8>(v6841)
  t508 = extract<63:56>(v6875)
  t509 = extract<55:48>(v6875)
  t510 = extract<47:40>(v6875)
  t511 = extract<39:32>(v6875)
  t512 = extract<31:24>(v6875)
  t513 = extract<23:16>(v6875)
  t514 = extract<15:8>(v6875)
  t515 = extract<63:56>(v7166)
  t516 = extract<55:48>(v7166)
  t517 = extract<47:40>(v7166)
  t518 = extract<39:32>(v7166)
  t519 = extract<31:24>(v7166)
  t520 = extract<23:16>(v7166)
  t521 = extract<15:8>(v7166)
  t522 = extract<63:56>(v7123)
  t523 = extract<55:48>(v7123)
  t524 = extract<47:40>(v7123)
  t525 = extract<39:32>(v7123)
  t526 = extract<31:24>(v7123)
  t527 = extract<23:16>(v7123)
  t528 = extract<15:8>(v7123)
  t529 = extract<63:56>(v7243)
  t530 = extract<55:48>(v7243)
  t531 = extract<47:40>(v7243)
  t532 = extract<39:32>(v7243)
  t533 = extract<31:24>(v7243)
  t534 = extract<23:16>(v7243)
  t535 = extract<15:8>(v7243)
  t536 = extract<63:56>(v7163)
  t537 = extract<55:48>(v7163)
  t538 = extract<47:40>(v7163)
  t539 = extract<39:32>(v7163)
  t540 = extract<31:24>(v7163)
  t541 = extract<23:16>(v7163)
  t542 = extract<15:8>(v7163)
  t543 = extract<63:56>(v7105)
  t544 = extract<55:48>(v7105)
  t545 = extract<47:40>(v7105)
  t546 = extract<39:32>(v7105)
  t547 = extract<31:24>(v7105)
  t548 = extract<23:16>(v7105)
  t549 = extract<15:8>(v7105)
  t550 = extract<63:56>(v7107)
  t551 = extract<55:48>(v7107)
  t552 = extract<47:40>(v7107)
  t553 = extract<39:32>(v7107)
  t554 = extract<31:24>(v7107)
  t555 = extract<23:16>(v7107)
  t556 = extract<15:8>(v7107)
  t557 = extract<63:56>(v7175)
  t558 = extract<55:48>(v7175)
  t559 = extract<47:40>(v7175)
  t560 = extract<39:32>(v7175)
  t561 = extract<31:24>(v7175)
  t562 = extract<23:16>(v7175)
  t563 = extract<15:8>(v7175)
  t564 = extract<63:56>(v7172)
  t565 = extract<55:48>(v7172)
  t566 = extract<47:40>(v7172)
  t567 = extract<39:32>(v7172)
  t568 = extract<31:24>(v7172)
  t569 = extract<23:16>(v7172)
  t570 = extract<15:8>(v7172)
  t571 = extract<63:56>(v7370)
  t572 = extract<55:48>(v7370)
  t573 = extract<47:40>(v7370)
  t574 = extract<39:32>(v7370)
  t575 = extract<31:24>(v7370)
  t576 = extract<23:16>(v7370)
  t577 = extract<15:8>(v7370)
  t578 = extract<63:56>(v7367)
  t579 = extract<55:48>(v7367)
  t580 = extract<47:40>(v7367)
  t581 = extract<39:32>(v7367)
  t582 = extract<31:24>(v7367)
  t583 = extract<23:16>(v7367)
  t584 = extract<15:8>(v7367)
  t585 = extract<63:56>(v7169)
  t586 = extract<55:48>(v7169)
  t587 = extract<47:40>(v7169)
  t588 = extract<39:32>(v7169)
  t589 = extract<31:24>(v7169)
  t590 = extract<23:16>(v7169)
  t591 = extract<15:8>(v7169)
  t592 = extract<63:56>(v6887)
  t593 = extract<55:48>(v6887)
  t594 = extract<47:40>(v6887)
  t595 = extract<39:32>(v6887)
  t596 = extract<31:24>(v6887)
  t597 = extract<23:16>(v6887)
  t598 = extract<15:8>(v6887)
  t599 = extract<63:56>(v7531)
  t600 = extract<55:48>(v7531)
  t601 = extract<47:40>(v7531)
  t602 = extract<39:32>(v7531)
  t603 = extract<31:24>(v7531)
  t604 = extract<23:16>(v7531)
  t605 = extract<15:8>(v7531)
  t606 = extract<63:56>(v6897)
  t607 = extract<55:48>(v6897)
  t608 = extract<47:40>(v6897)
  t609 = extract<39:32>(v6897)
  t610 = extract<31:24>(v6897)
  t611 = extract<23:16>(v6897)
  t612 = extract<15:8>(v6897)
  t613 = extract<63:56>(v8129)
  t614 = extract<55:48>(v8129)
  t615 = extract<47:40>(v8129)
  t616 = extract<39:32>(v8129)
  t617 = extract<31:24>(v8129)
  t618 = extract<23:16>(v8129)
  t619 = extract<15:8>(v8129)
  t620 = extract<63:56>(v8238)
  t621 = extract<55:48>(v8238)
  t622 = extract<47:40>(v8238)
  t623 = extract<39:32>(v8238)
  t624 = extract<31:24>(v8238)
  t625 = extract<23:16>(v8238)
  t626 = extract<15:8>(v8238)
  t627 = extract<63:56>(v8307)
  t628 = extract<55:48>(v8307)
  t629 = extract<47:40>(v8307)
  t630 = extract<39:32>(v8307)
  t631 = extract<31:24>(v8307)
  t632 = extract<23:16>(v8307)
  t633 = extract<15:8>(v8307)
  t634 = extract<63:56>(v8127)
  t635 = extract<55:48>(v8127)
  t636 = extract<47:40>(v8127)
  t637 = extract<39:32>(v8127)
  t638 = extract<31:24>(v8127)
  t639 = extract<23:16>(v8127)
  t640 = extract<15:8>(v8127)
  t641 = extract<63:56>(v8532)
  t642 = extract<55:48>(v8532)
  t643 = extract<47:40>(v8532)
  t644 = extract<39:32>(v8532)
  t645 = extract<31:24>(v8532)
  t646 = extract<23:16>(v8532)
  t647 = extract<15:8>(v8532)
  t648 = extract<63:56>(v8999)
  t649 = extract<55:48>(v8999)
  t650 = extract<47:40>(v8999)
  t651 = extract<39:32>(v8999)
  t652 = extract<31:24>(v8999)
  t653 = extract<23:16>(v8999)
  t654 = extract<15:8>(v8999)
  t655 = (v9027 - v9034)
  t656 = ((v9042 == 1) ? 0x1 : 0x0)
  t657 = extract<63:56>(v8836)
  t658 = extract<55:48>(v8836)
  t659 = extract<47:40>(v8836)
  t660 = extract<39:32>(v8836)
  t661 = extract<31:24>(v8836)
  t662 = extract<23:16>(v8836)
  t663 = extract<15:8>(v8836)
  t664 = (v9114 - v9121)
  t665 = extract<63:56>(v9177)
  t666 = extract<55:48>(v9177)
  t667 = extract<47:40>(v9177)
  t668 = extract<39:32>(v9177)
  t669 = extract<31:24>(v9177)
  t670 = extract<23:16>(v9177)
  t671 = extract<15:8>(v9177)
  t672 = extract<63:56>(v9190)
  t673 = extract<55:48>(v9190)
  t674 = extract<47:40>(v9190)
  t675 = extract<39:32>(v9190)
  t676 = extract<31:24>(v9190)
  t677 = extract<23:16>(v9190)
  t678 = extract<15:8>(v9190)
  t679 = extract<63:56>(v9203)
  t680 = extract<55:48>(v9203)
  t681 = extract<47:40>(v9203)
  t682 = extract<39:32>(v9203)
  t683 = extract<31:24>(v9203)
  t684 = extract<23:16>(v9203)
  t685 = extract<15:8>(v9203)
  t686 = extract<63:56>(v9216)
  t687 = extract<55:48>(v9216)
  t688 = extract<47:40>(v9216)
  t689 = extract<39:32>(v9216)
  t690 = extract<31:24>(v9216)
  t691 = extract<23:16>(v9216)
  t692 = extract<15:8>(v9216)
  t693 = extract<31:0>(v9246)
  t694 = (v9319 - v9336)
  t695 = extract<31:0>(v9353)
  t696 = (((v9136 == 1) ? 0x1 : 0x0) & ((v9042 == 1) ? 0x1 : 0x0))
  t697 = zext<?>(v9471)
  t698 = extract<31:24>(v9472)
  t699 = extract<23:16>(v9472)
  t700 = extract<15:8>(v9472)
  t701 = (v9472 & v9355)
  t702 = extract<63:56>(v9483)
  t703 = extract<55:48>(v9483)
  t704 = extract<47:40>(v9483)
  t705 = extract<39:32>(v9483)
  t706 = extract<31:24>(v9482)
  t707 = extract<23:16>(v9482)
  t708 = extract<15:8>(v9482)
  t709 = extract<63:56>(v10325)
  t710 = extract<55:48>(v10325)
  t711 = extract<47:40>(v10325)
  t712 = extract<39:32>(v10325)
  t713 = extract<31:24>(v10325)
  t714 = extract<23:16>(v10325)
  t715 = extract<15:8>(v10325)
  t716 = extract<63:56>(v10112)
  t717 = extract<55:48>(v10112)
  t718 = extract<47:40>(v10112)
  t719 = extract<39:32>(v10112)
  t720 = extract<31:24>(v10112)
  t721 = extract<23:16>(v10112)
  t722 = extract<15:8>(v10112)
  t723 = extract<63:56>(v11048)
  t724 = extract<55:48>(v11048)
  t725 = extract<47:40>(v11048)
  t726 = extract<39:32>(v11048)
  t727 = extract<31:24>(v11048)
  t728 = extract<23:16>(v11048)
  t729 = extract<15:8>(v11048)
  t730 = extract<63:56>(v11120)
  t731 = extract<55:48>(v11120)
  t732 = extract<47:40>(v11120)
  t733 = extract<39:32>(v11120)
  t734 = extract<31:24>(v11120)
  t735 = extract<23:16>(v11120)
  t736 = extract<15:8>(v11120)
  t737 = extract<63:56>(v11135)
  t738 = extract<55:48>(v11135)
  t739 = extract<47:40>(v11135)
  t740 = extract<39:32>(v11135)
  t741 = extract<31:24>(v11135)
  t742 = extract<23:16>(v11135)
  t743 = extract<15:8>(v11135)
  t744 = extract<63:56>(v11056)
  t745 = extract<55:48>(v11056)
  t746 = extract<47:40>(v11056)
  t747 = extract<39:32>(v11056)
  t748 = extract<31:24>(v11056)
  t749 = extract<23:16>(v11056)
  t750 = extract<15:8>(v11056)
  t751 = extract<63:56>(v11359)
  t752 = extract<55:48>(v11359)
  t753 = extract<47:40>(v11359)
  t754 = extract<39:32>(v11359)
  t755 = extract<31:24>(v11359)
  t756 = extract<23:16>(v11359)
  t757 = extract<15:8>(v11359)
  t758 = extract<63:56>(v11440)
  t759 = extract<55:48>(v11440)
  t760 = extract<47:40>(v11440)
  t761 = extract<39:32>(v11440)
  t762 = extract<31:24>(v11440)
  t763 = extract<23:16>(v11440)
  t764 = extract<15:8>(v11440)
  t765 = extract<63:56>(v11482)
  t766 = extract<55:48>(v11482)
  t767 = extract<47:40>(v11482)
  t768 = extract<39:32>(v11482)
  t769 = extract<31:24>(v11482)
  t770 = extract<23:16>(v11482)
  t771 = extract<15:8>(v11482)
  t772 = extract<63:56>(v11567)
  t773 = extract<55:48>(v11567)
  t774 = extract<47:40>(v11567)
  t775 = extract<39:32>(v11567)
  t776 = extract<31:24>(v11567)
  t777 = extract<23:16>(v11567)
  t778 = extract<15:8>(v11567)
  t779 = extract<31:0>(v11641)
  t780 = extract<31:0>(v11655)
  t781 = (((v9042 == 1) ? 0x1 : 0x0) & ((v9351 == 1) ? 0x1 : 0x0))
  t782 = zext<?>(v11712)
  t783 = (extract<31:0>(v11716) & v11713)
  t784 = extract<63:56>(v11719)
  t785 = extract<55:48>(v11719)
  t786 = extract<47:40>(v11719)
  t787 = extract<39:32>(v11719)
  t788 = extract<31:24>(v11718)
  t789 = extract<23:16>(v11718)
  t790 = extract<15:8>(v11718)
  t791 = extract<31:0>(v12051)
  t792 = extract<7:0>(v12506)
  t793 = extract<31:24>(v12480)
  t794 = extract<23:16>(v12480)
  t795 = extract<15:8>(v12480)
  t796 = extract<7:0>(v12480)
  t797 = extract<31:0>(v12480)
  t798 = extract<15:8>(v12524)
  t799 = extract<7:0>(v12524)
  t800 = extract<15:0>(v12524)
  t801 = extract<7:0>(v12676)
  t802 = extract<31:24>(v12652)
  t803 = extract<23:16>(v12652)
  t804 = extract<15:8>(v12652)
  t805 = extract<7:0>(v12652)
  t806 = extract<31:0>(v12652)
  t807 = extract<15:8>(v12694)
  t808 = extract<7:0>(v12694)
  t809 = extract<15:0>(v12694)
  t810 = extract<31:0>(v12870)
  t811 = extract<7:0>(v12923)
  t812 = extract<31:24>(v12913)
  t813 = extract<23:16>(v12913)
  t814 = extract<15:8>(v12913)
  t815 = extract<7:0>(v12913)
  t816 = extract<31:0>(v12913)
  t817 = extract<15:8>(v12941)
  t818 = extract<7:0>(v12941)
  t819 = extract<15:0>(v12941)
  t820 = extract<63:56>(v13123)
  t821 = extract<55:48>(v13123)
  t822 = extract<47:40>(v13123)
  t823 = extract<39:32>(v13123)
  t824 = extract<31:24>(v13123)
  t825 = extract<23:16>(v13123)
  t826 = extract<15:8>(v13123)
  t827 = extract<63:56>(v13127)
  t828 = extract<55:48>(v13127)
  t829 = extract<47:40>(v13127)
  t830 = extract<39:32>(v13127)
  t831 = extract<31:24>(v13127)
  t832 = extract<23:16>(v13127)
  t833 = extract<63:56>(v13147)
  t834 = extract<55:48>(v13147)
  t835 = extract<47:40>(v13147)
  t836 = extract<39:32>(v13147)
  t837 = extract<31:24>(v13147)
  t838 = extract<23:16>(v13147)
  t839 = extract<15:8>(v13147)
  t840 = extract<63:56>(v13143)
  t841 = extract<55:48>(v13143)
  t842 = extract<47:40>(v13143)
  t843 = extract<39:32>(v13143)
  t844 = extract<31:24>(v13143)
  t845 = extract<23:16>(v13143)
  t846 = extract<15:8>(v13143)
  t847 = extract<63:56>(v13101)
  t848 = extract<55:48>(v13101)
  t849 = extract<47:40>(v13101)
  t850 = extract<39:32>(v13101)
  t851 = extract<31:24>(v13101)
  t852 = extract<23:16>(v13101)
  t853 = extract<15:8>(v13101)
  t854 = extract<63:56>(v13157)
  t855 = extract<55:48>(v13157)
  t856 = extract<47:40>(v13157)
  t857 = extract<39:32>(v13157)
  t858 = extract<31:24>(v13157)
  t859 = extract<23:16>(v13157)
  t860 = extract<15:8>(v13157)
  t861 = extract<63:56>(v13135)
  t862 = extract<55:48>(v13135)
  t863 = extract<47:40>(v13135)
  t864 = extract<39:32>(v13135)
  t865 = extract<31:24>(v13135)
  t866 = extract<23:16>(v13135)
  t867 = extract<15:8>(v13135)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18176f17c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18056bdfa: mov rbp, rsp
    rbp = v2783;

    // 0x18056be04: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18056be0c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18056be15: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18056be21: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18056be2d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18056be3c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18056be44: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18056be53: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x18056be6d: mov rdi, rdx
    rdi = v2904;

    // 0x18056bebf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18056bed2: mov rbx, rdi
    rbx = v2906;

    // 0x18056bee8: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18056bef0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18056befc: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x18056bf04: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x18056bf0c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18056bf11: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18056bf27: sub rdx, r11
    rdx = t1;

    // 0x18056bf2e: add rcx, rdx
    rcx = t2;

    // 0x18056bf38: add r10, rdx
    r10 = t3;

    // 0x18056bf4c: mov rdx, r9
    rdx = v2885;

    // 0x18056bf66: sub rax, r11
    rax = t4;

    // 0x18056bf70: sub rax, rcx
    rax = t5;

    // 0x18056bf7d: add r9, rax
    r9 = t6;

    // 0x18056bf94: sub rax, r9
    rax = v3202;

    // 0x18056bfa4: add rcx, r11
    rcx = t7;

    // 0x18056bfa7: add rcx, r9
    rcx = v3228;

    // 0x18056bfae: add rcx, r10
    rcx = v3236;

    // 0x18056bfc9: mov r11, rax
    r11 = v3258;

    // 0x18056bfcc: xor r11, r9
    r11 = v3260;

    // 0x18056bfd3: mov rcx, r11
    rcx = v3271;

    // 0x18056bfda: mov r10, r11
    r10 = v3271;

    // 0x18056bfee: mov r14, rax
    r14 = v3258;

    // 0x18056bff1: xor r14, rbx
    r14 = v3300;

    // 0x18056bff8: mov rcx, r14
    rcx = v3311;

    // 0x18056bfff: mov r15, r14
    r15 = v3311;

    // 0x18056c006: shr r15, cl
    r15 = v3326;

    // 0x18056c031: mov rbx, rax
    rbx = v3258;

    // 0x18056c034: xor rbx, r11
    rbx = v3379;

    // 0x18056c03b: mov rcx, rbx
    rcx = v3390;

    // 0x18056c042: mov r14, rbx
    r14 = v3390;

    // 0x18056c06d: mov r14, rax
    r14 = v3258;

    // 0x18056c077: xor r14, rbx
    r14 = v3446;

    // 0x18056c07e: mov rcx, r14
    rcx = v3468;

    // 0x18056c085: mov r15, r14
    r15 = v3468;

    // 0x18056c0b8: mov r14, rax
    r14 = v3258;

    // 0x18056c0bb: xor r14, r11
    r14 = v3540;

    // 0x18056c0c2: mov rcx, r14
    rcx = v3551;

    // 0x18056c0c9: mov r15, r14
    r15 = v3551;

    // 0x18056c0f9: mov r14, rsi
    r14 = v3029;

    // 0x18056c0fc: xor r14, r11
    r14 = t8;

    // 0x18056c0ff: imul r14, r11
    r14 = t9;

    // 0x18056c103: mov rcx, r14
    rcx = v3628;

    // 0x18056c106: shr rcx, 0x3c
    rcx = t10;

    // 0x18056c10a: mov r10, r14
    r10 = v3628;

    // 0x18056c10d: shr r10, 0x20
    r10 = t11;

    // 0x18056c111: shr r10, cl
    r10 = t12;

    // 0x18056c11a: xor r10, r14
    r10 = t13;

    // 0x18056c11d: imul r10, r11
    r10 = t14;

    // 0x18056c12b: mov rbx, rsi
    rbx = v3029;

    // 0x18056c12e: xor rbx, r11
    rbx = t15;

    // 0x18056c131: imul rbx, r11
    rbx = t16;

    // 0x18056c135: mov rcx, rbx
    rcx = v3697;

    // 0x18056c138: shr rcx, 0x3c
    rcx = t17;

    // 0x18056c13c: mov r14, rbx
    r14 = v3697;

    // 0x18056c13f: shr r14, 0x20
    r14 = t18;

    // 0x18056c143: shr r14, cl
    r14 = t19;

    // 0x18056c146: xor r14, rbx
    r14 = t20;

    // 0x18056c149: imul r14, r11
    r14 = t21;

    // 0x18056c14d: xor r14, r10
    r14 = t22;

    // 0x18056c15a: xor rbx, r14
    rbx = t23;

    // 0x18056c167: mov r14, rsi
    r14 = v3029;

    // 0x18056c16a: xor r14, r11
    r14 = t24;

    // 0x18056c16d: imul r14, r11
    r14 = t25;

    // 0x18056c171: mov rcx, r14
    rcx = v3764;

    // 0x18056c174: shr rcx, 0x3c
    rcx = t26;

    // 0x18056c178: mov r15, r14
    r15 = v3764;

    // 0x18056c17b: shr r15, 0x20
    r15 = t27;

    // 0x18056c17f: shr r15, cl
    r15 = t28;

    // 0x18056c182: xor r15, r14
    r15 = t29;

    // 0x18056c185: imul r15, r11
    r15 = t30;

    // 0x18056c189: xor r15, r10
    r15 = t31;

    // 0x18056c196: xor rcx, r15
    rcx = t32;

    // 0x18056c1ad: sub r11, r9
    r11 = v3833;

    // 0x18056c1bc: or rcx, rbx
    rcx = t33;

    // 0x18056c1bf: sete bl
    rbx = t34;

    // 0x18056c1c2: and bl, r8b
    rbx = t35;

    // 0x18056c1cf: mov r14, rsi
    r14 = v3029;

    // 0x18056c1d2: xor r14, r8
    r14 = t36;

    // 0x18056c1d5: imul r14, r8
    r14 = t37;

    // 0x18056c1d9: mov rcx, r14
    rcx = v3887;

    // 0x18056c1dc: shr rcx, 0x3c
    rcx = t38;

    // 0x18056c1e0: mov r15, r14
    r15 = v3887;

    // 0x18056c1e3: shr r15, 0x20
    r15 = t39;

    // 0x18056c1e7: shr r15, cl
    r15 = t40;

    // 0x18056c1ea: xor r15, r14
    r15 = t41;

    // 0x18056c1ed: imul r15, r8
    r15 = t42;

    // 0x18056c1f1: xor r15, r10
    r15 = t43;

    // 0x18056c206: sete al
    rax = t44;

    // 0x18056c21c: xor rsi, r8
    rsi = t45;

    // 0x18056c21f: imul rsi, r8
    rsi = t46;

    // 0x18056c223: mov rcx, rsi
    rcx = v3977;

    // 0x18056c226: shr rcx, 0x3c
    rcx = t47;

    // 0x18056c22a: mov rbx, rsi
    rbx = v3977;

    // 0x18056c22d: shr rbx, 0x20
    rbx = t48;

    // 0x18056c231: shr rbx, cl
    rbx = t49;

    // 0x18056c234: xor rbx, rsi
    rbx = t50;

    // 0x18056c237: imul rbx, r8
    rbx = t51;

    // 0x18056c23b: xor rbx, r10
    rbx = t52;

    // 0x18056c23e: add r11, r9
    r11 = v3820;

    // 0x18056c241: sub rbx, r11
    rbx = v4017;

    // 0x18056c24e: add r13, rbx
    r13 = t53;

    // 0x18056c278: mov r10, qword ptr [rbp - 0x18]
    r10 = v2818;

    // 0x18056c27c: mov r9, r10
    r9 = v4093;

    // 0x18056c27f: xor r9, r8
    r9 = t54;

    // 0x18056c282: imul r9, r8
    r9 = t55;

    // 0x18056c286: mov rcx, r9
    rcx = v4104;

    // 0x18056c289: shr rcx, 0x3c
    rcx = t56;

    // 0x18056c28d: mov rsi, r9
    rsi = v4104;

    // 0x18056c290: shr rsi, 0x20
    rsi = t57;

    // 0x18056c294: shr rsi, cl
    rsi = t58;

    // 0x18056c297: add r13, r11
    r13 = v4024;

    // 0x18056c29a: xor rsi, r9
    rsi = t59;

    // 0x18056c29d: imul rsi, r8
    rsi = t60;

    // 0x18056c2ab: mov r9, r10
    r9 = v4093;

    // 0x18056c2ae: xor r9, r8
    r9 = t61;

    // 0x18056c2b1: imul r9, r8
    r9 = t62;

    // 0x18056c2b5: mov rcx, r9
    rcx = v4163;

    // 0x18056c2b8: shr rcx, 0x3c
    rcx = t63;

    // 0x18056c2bc: mov r11, r9
    r11 = v4163;

    // 0x18056c2bf: shr r11, 0x20
    r11 = t64;

    // 0x18056c2c3: shr r11, cl
    r11 = t65;

    // 0x18056c2c6: xor r11, r9
    r11 = t66;

    // 0x18056c2c9: imul r11, r8
    r11 = t67;

    // 0x18056c2db: sub rdx, r13
    rdx = v4212;

    // 0x18056c2e9: mov r14, rdx
    r14 = v4235;

    // 0x18056c2ec: xor r11, rsi
    r11 = t68;

    // 0x18056c2fc: sete al
    rax = t69;

    // 0x18056c30c: mov r9, r10
    r9 = v4093;

    // 0x18056c30f: xor r9, r8
    r9 = t70;

    // 0x18056c312: imul r9, r8
    r9 = t71;

    // 0x18056c316: mov rcx, r9
    rcx = v4275;

    // 0x18056c319: shr rcx, 0x3c
    rcx = t72;

    // 0x18056c31d: mov r11, r9
    r11 = v4275;

    // 0x18056c320: shr r11, 0x20
    r11 = t73;

    // 0x18056c324: shr r11, cl
    r11 = t74;

    // 0x18056c327: xor r11, r9
    r11 = t75;

    // 0x18056c32a: imul r11, r8
    r11 = t76;

    // 0x18056c32e: xor r11, rsi
    r11 = t77;

    // 0x18056c33e: sete bl
    rbx = t78;

    // 0x18056c34e: mov r9, r10
    r9 = v4093;

    // 0x18056c351: xor r9, r8
    r9 = t79;

    // 0x18056c354: imul r9, r8
    r9 = t80;

    // 0x18056c358: mov rcx, r9
    rcx = v4349;

    // 0x18056c35b: shr rcx, 0x3c
    rcx = t81;

    // 0x18056c35f: mov r11, r9
    r11 = v4349;

    // 0x18056c362: shr r11, 0x20
    r11 = t82;

    // 0x18056c366: shr r11, cl
    r11 = t83;

    // 0x18056c369: xor r11, r9
    r11 = t84;

    // 0x18056c36c: imul r11, r8
    r11 = t85;

    // 0x18056c370: xor r11, rsi
    r11 = t86;

    // 0x18056c373: mov r10d, ebx
    r10 = t87;

    // 0x18056c376: and r10b, al
    r10 = t88;

    // 0x18056c386: sete al
    rax = t89;

    // 0x18056c396: mov rsi, rdi
    rsi = v3046;

    // 0x18056c3a0: mov rcx, rsi
    rcx = v4433;

    // 0x18056c3a7: mov r8, rsi
    r8 = v4433;

    // 0x18056c3be: mov r15, rdi
    r15 = v3046;

    // 0x18056c3c8: mov rcx, r15
    rcx = v4480;

    // 0x18056c3cf: mov rsi, r15
    rsi = v4480;

    // 0x18056c3e4: and r10b, al
    r10 = t90;

    // 0x18056c407: mov r9, rdi
    r9 = v3046;

    // 0x18056c411: mov rcx, r9
    rcx = v4565;

    // 0x18056c418: mov r11, r9
    r11 = v4565;

    // 0x18056c44b: mov r9, rdi
    r9 = v3046;

    // 0x18056c455: mov rcx, r9
    rcx = v4639;

    // 0x18056c45c: mov r11, r9
    r11 = v4639;

    // 0x18056c497: mov rcx, rdi
    rcx = v4718;

    // 0x18056c49e: mov rax, rdi
    rax = v4718;

    // 0x18056c4b9: mov r8, rax
    r8 = v4758;

    // 0x18056c4bc: sub r8, r13
    r8 = v4776;

    // 0x18056c4bf: mov r12, r14
    r12 = v4239;

    // 0x18056c4c6: sub r8, r14
    r8 = v4778;

    // 0x18056c4d3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3031;

    // 0x18056c4d7: mov r11, rsi
    r11 = v4809;

    // 0x18056c4da: xor r11, r9
    r11 = v4807;

    // 0x18056c4e1: mov rcx, r11
    rcx = v4820;

    // 0x18056c4e8: mov rdi, r11
    rdi = v4820;

    // 0x18056c510: mov r9, rsi
    r9 = v4809;

    // 0x18056c513: xor r9, r8
    r9 = v4870;

    // 0x18056c51a: mov rcx, r9
    rcx = v4881;

    // 0x18056c521: mov r11, r9
    r11 = v4881;

    // 0x18056c539: or r10b, r15b
    r10 = t90;

    // 0x18056c53c: movzx eax, r10b
    rax = t91;

    // 0x18056c54e: mov rax, qword ptr [rbp - 0x68]
    rax = v3124;

    // 0x18056c554: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2906;

    // 0x18056c55e: add r8, r13
    r8 = v4133;

    // 0x18056c56b: sub r9, r8
    r9 = v4988;

    // 0x18056c5a4: mov rdx, rsi
    rdx = v4809;

    // 0x18056c5a7: mov rax, rsi
    rax = v4809;

    // 0x18056c5aa: xor rdx, r11
    rdx = v5052;

    // 0x18056c5b1: mov rcx, rdx
    rcx = v5065;

    // 0x18056c5b8: mov r15, rdx
    r15 = v5065;

    // 0x18056c5eb: mov r11, rax
    r11 = v5056;

    // 0x18056c5ee: mov rdx, rax
    rdx = v5056;

    // 0x18056c5f1: xor r11, r10
    r11 = v5128;

    // 0x18056c5f8: mov rcx, r11
    rcx = v5141;

    // 0x18056c5ff: mov r15, r11
    r15 = v5141;

    // 0x18056c63d: xor rdx, r10
    rdx = v5232;

    // 0x18056c644: mov rcx, rdx
    rcx = v5241;

    // 0x18056c64b: mov rax, rdx
    rax = v5241;

    // 0x18056c666: mov rcx, rax
    rcx = v5281;

    // 0x18056c669: sub rcx, r13
    rcx = v5299;

    // 0x18056c66c: sub rcx, qword ptr [rbp - 0x20]
    rcx = v5301;

    // 0x18056c670: sub rcx, r14
    rcx = v5309;

    // 0x18056c673: sub rcx, r9
    rcx = v5317;

    // 0x18056c683: add r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x18056c687: add r8, r9
    r8 = v5343;

    // 0x18056c6a1: mov r11, rcx
    r11 = v5371;

    // 0x18056c6a8: add rax, rdx
    rax = v5361;

    // 0x18056c6ab: mov r9, rax
    r9 = v5395;

    // 0x18056c6b2: mov rax, qword ptr [rbp - 0x30]
    rax = v3065;

    // 0x18056c6b6: add rax, qword ptr [rbp - 0x18]
    rax = t92;

    // 0x18056c6ba: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4222;

    // 0x18056c6be: mov rcx, rdx
    rcx = v5426;

    // 0x18056c6c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3843;

    // 0x18056c6c5: or rcx, rdi
    rcx = v5430;

    // 0x18056c6d7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18056c6e8: add r8, rsi
    r8 = v5447;

    // 0x18056c6f3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3950;

    // 0x18056c6f7: or rcx, rdi
    rcx = v5472;

    // 0x18056c6fa: sub rsi, r8
    rsi = v5441;

    // 0x18056c707: add r8, rsi
    r8 = v5489;

    // 0x18056c712: sub rsi, r8
    rsi = v5481;

    // 0x18056c71f: add rdi, rsi
    rdi = v5522;

    // 0x18056c734: mov r14, qword ptr [rbp - 0x68]
    r14 = v3124;

    // 0x18056c73b: sub rax, r8
    rax = t93;

    // 0x18056c73e: sub rsi, rdi
    rsi = v5514;

    // 0x18056c74b: add rdx, rsi
    rdx = v5574;

    // 0x18056c74e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4943;

    // 0x18056c75d: sub rsi, rdx
    rsi = v5566;

    // 0x18056c76a: add rdx, rsi
    rdx = v5609;

    // 0x18056c76d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4998;

    // 0x18056c77c: or rdi, r11
    rdi = v5382;

    // 0x18056c77f: mov rdx, rcx
    rdx = v5474;

    // 0x18056c782: or rdx, rdi
    rdx = v5636;

    // 0x18056c785: or rdx, rbx
    rdx = v5584;

    // 0x18056c79a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3044;

    // 0x18056c7a1: add r15, r9
    r15 = t94;

    // 0x18056c7a4: add r15, r8
    r15 = t95;

    // 0x18056c7a7: add rdx, r15
    rdx = v5686;

    // 0x18056c7af: or rcx, rbx
    rcx = v5584;

    // 0x18056c7b2: mov rax, qword ptr [rbp - 0xf0]
    rax = v2831;

    // 0x18056c7b9: mov r11, qword ptr [rbp - 0x98]
    r11 = v3258;

    // 0x18056c7c0: sub rax, r11
    rax = v5720;

    // 0x18056c7d4: add rdx, r9
    rdx = t96;

    // 0x18056c7d7: sub rdx, r11
    rdx = v5745;

    // 0x18056c7da: sub rdx, rax
    rdx = v5753;

    // 0x18056c7e7: add rbx, rdx
    rbx = t97;

    // 0x18056c7ea: add rax, r11
    rax = v5722;

    // 0x18056c7f1: add rbx, rax
    rbx = v5779;

    // 0x18056c7f9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3084;

    // 0x18056c800: sub rax, r8
    rax = t98;

    // 0x18056c803: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3103;

    // 0x18056c80a: sub rdx, r8
    rdx = t99;

    // 0x18056c811: sub rdx, rax
    rdx = v5822;

    // 0x18056c814: add rax, r15
    rax = v5686;

    // 0x18056c81b: add rax, rdx
    rax = v5842;

    // 0x18056c823: mov rax, qword ptr [rbp - 0xf8]
    rax = v2857;

    // 0x18056c82a: mov r8, qword ptr [rbp - 0x60]
    r8 = v3031;

    // 0x18056c82e: sub rax, r8
    rax = v5873;

    // 0x18056c835: mov rdx, r11
    rdx = v5722;

    // 0x18056c838: sub rdx, r8
    rdx = v5889;

    // 0x18056c83b: sub rdx, rax
    rdx = v5891;

    // 0x18056c83e: add rax, r8
    rax = v5875;

    // 0x18056c845: add rdx, rax
    rdx = v5907;

    // 0x18056c850: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2872;

    // 0x18056c857: mov rax, qword ptr [rbp - 0xe0]
    rax = v2986;

    // 0x18056c85e: sub rdx, rax
    rdx = t100;

    // 0x18056c865: sub r8, rax
    r8 = t101;

    // 0x18056c868: add rax, rdx
    rax = v5940;

    // 0x18056c86b: sub r8, rdx
    r8 = v5954;

    // 0x18056c872: add r8, rax
    r8 = v5962;

    // 0x18056c87d: mov rax, qword ptr [rbp - 0xd8]
    rax = v2956;

    // 0x18056c884: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3016;

    // 0x18056c892: add rax, rcx
    rax = v6003;

    // 0x18056c8a7: add rdi, r9
    rdi = t102;

    // 0x18056c8b7: add rdi, rax
    rdi = t103;

    // 0x18056c8ba: mov cl, byte ptr [rbp - 7]
    rcx = t104;

    // 0x18056c8bd: mov eax, ecx
    rax = t105;

    // 0x18056c8bf: mov bl, byte ptr [rbp - 6]
    rbx = t89;

    // 0x18056c8c2: and al, bl
    rax = t106;

    // 0x18056c8c4: mov dl, byte ptr [rbp - 8]
    rdx = t107;

    // 0x18056c8c7: and al, dl
    rax = t108;

    // 0x18056c8c9: or al, byte ptr [rbp - 2]
    rax = t108;

    // 0x18056c8cc: mov r8b, byte ptr [rbp - 3]
    r8 = t109;

    // 0x18056c8d0: and r8b, byte ptr [rbp - 4]
    r8 = t109;

    // 0x18056c8d4: and r8b, byte ptr [rbp - 5]
    r8 = t109;

    // 0x18056c8d8: and dl, bl
    rdx = t110;

    // 0x18056c8da: and dl, cl
    rdx = t111;

    // 0x18056c8dc: or dl, r8b
    rdx = t111;

    // 0x18056c8e5: movzx r9d, dl
    r9 = t112;

    // 0x18056c8f2: lea eax, [rdi - 0x33]
    rax = t113;

    // 0x18056c8f5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4222;

    // 0x18056c8f9: mul r11b
    rax = t114;

    // 0x18056c8fc: mov edx, eax
    rdx = t115;

    // 0x18056c909: shr rdi, 8
    rdi = t116;

    // 0x18056c917: add rax, rdi
    rax = t117;

    // 0x18056c91a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2906;

    // 0x18056c934: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5039;

    // 0x18056c953: sub r13, rax
    r13 = v6259;

    // 0x18056c95a: add r13, rax
    r13 = v6255;

    // 0x18056c967: sub rax, r13
    rax = v6281;

    // 0x18056c974: add rcx, r13
    rcx = v6291;

    // 0x18056c97b: add rcx, rax
    rcx = v6293;

    // 0x18056c99a: mov rax, rcx
    rax = v6305;

    // 0x18056c9be: mov r13, qword ptr [rbp - 0x108]
    r13 = v2844;

    // 0x18056c9c5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x18056ca0f: add rbx, r15
    rbx = v6471;

    // 0x18056ca23: add rax, rbx
    rax = v6497;

    // 0x18056ca37: add r8, rax
    r8 = v6519;

    // 0x18056ca4d: mov rax, r8
    rax = v6541;

    // 0x18056ca82: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4758;

    // 0x18056ca89: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5281;

    // 0x18056caa4: mov rdx, rcx
    rdx = v6666;

    // 0x18056cab4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5371;

    // 0x18056cabc: add rcx, rax
    rcx = v6678;

    // 0x18056cad6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5621;

    // 0x18056cada: sub rsi, rdi
    rsi = v5601;

    // 0x18056cae7: add rsi, rcx
    rsi = v6727;

    // 0x18056caee: add rax, r13
    rax = v6395;

    // 0x18056caf1: add rax, qword ptr [rbp - 0x18]
    rax = v6741;

    // 0x18056caf5: add rax, qword ptr [rbp - 0x38]
    rax = v6749;

    // 0x18056caf9: add rax, qword ptr [rbp - 0x30]
    rax = v6757;

    // 0x18056cafd: add rax, qword ptr [rbp - 0x28]
    rax = v6765;

    // 0x18056cb01: add rax, rdi
    rax = v6773;

    // 0x18056cb04: add rax, rsi
    rax = v6781;

    // 0x18056cb1f: pop rbp
    rbp = v2057;

    // 0x18039e24a: mov rsp, r12
    rsp = v5445;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5694;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5791;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5854;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5919;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5982;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6017;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000299f: mov rdi, r9
    rdi = v6869;

    // 0x1800029a2: mov rsi, rdx
    rsi = v6857;

    // 0x1800029a5: mov rbx, rcx
    rbx = v6855;

    // 0x1800029c6: mov r11, r8
    r11 = v6847;

    // 0x1800029cd: mov rax, r11
    rax = v7001;

    // 0x1800029d4: mov rcx, r11
    rcx = v7001;

    // 0x1800029de: xor rax, r11
    rax = v7023;

    // 0x1800029e5: xor rax, r8
    rax = v7037;

    // 0x180002a00: xor r10, rcx
    r10 = v7054;

    // 0x180002a10: xor rax, r9
    rax = v6995;

    // 0x180002a17: mov rcx, rbx
    rcx = v6991;

    // 0x180002a1a: mov rdx, rdi
    rdx = v6987;

    // 0x180002a1d: mov r8, rsi
    r8 = v6989;

    // 0x180291f30: mov rax, rcx
    rax = v7105;

    // 0x180002afa: pop rbx
    rbx = v6875;

    // 0x180002afb: pop rdi
    rdi = v6841;

    // 0x180002afc: pop rsi
    rsi = v6883;

    // 0x180002afd: pop r14
    r14 = v6867;

    // 0x180002aff: pop r15
    r15 = v6863;

    // 0x180390143: pop rax
    rax = v7123;

    // 0x18039025e: pop rbx
    rbx = v7163;

    // 0x18039025f: pop rax
    rax = v7243;

    // 0x1803901b4: pop rax
    rax = v7370;

    // 0x1812fcc12: mov rax, qword ptr [r12]
    rax = v7797;

    // 0x18083dfea: mov rbp, rsp
    rbp = v7916;

    // 0x18083dff4: mov r8, qword ptr [r12 + 0x178]
    r8 = v6897;

    // 0x18083dffc: mov rax, qword ptr [r12 + 0x1a8]
    rax = v7877;

    // 0x18083e018: mov rcx, rdx
    rcx = v7951;

    // 0x18083e01b: mov r14, rdx
    r14 = v7951;

    // 0x18083e01e: sub rcx, r8
    rcx = t118;

    // 0x18083e021: mov rdx, rcx
    rdx = v7957;

    // 0x18083e024: sub rdx, r9
    rdx = t119;

    // 0x18083e031: add rsi, rdx
    rsi = t120;

    // 0x18083e07e: add r9, r8
    r9 = t121;

    // 0x18083e081: add r9, rsi
    r9 = v8070;

    // 0x18083e091: mov rdx, rcx
    rdx = v7957;

    // 0x18083e094: sub rdx, r11
    rdx = t122;

    // 0x18083e0a1: add rsi, rdx
    rsi = t123;

    // 0x18083e0a8: add r11, r8
    r11 = t124;

    // 0x18083e0ab: mov rdi, r8
    rdi = v7938;

    // 0x18083e0ae: add r11, rsi
    r11 = v8119;

    // 0x18083e0c2: mov rdx, rcx
    rdx = v7957;

    // 0x18083e0c5: sub rdx, r8
    rdx = t125;

    // 0x18083e0d2: add rsi, rdx
    rsi = t126;

    // 0x18083e0d9: add r8, rdi
    r8 = t127;

    // 0x18083e0dc: add r8, rsi
    r8 = v8181;

    // 0x18083e0ec: mov rdx, rcx
    rdx = v7957;

    // 0x18083e0ef: sub rdx, rsi
    rdx = t128;

    // 0x18083e0fc: add r11, rdx
    r11 = t129;

    // 0x18083e103: add rsi, rdi
    rsi = t130;

    // 0x18083e106: add rsi, r11
    rsi = v8230;

    // 0x18083e11e: sub rcx, rdx
    rcx = t131;

    // 0x18083e12b: add r11, rcx
    r11 = t132;

    // 0x18083e132: add rdx, rdi
    rdx = t133;

    // 0x18083e135: add rdx, r11
    rdx = v8299;

    // 0x18083e149: mov r11, rdi
    r11 = v8127;

    // 0x18083e150: mov rdx, r14
    rdx = v7955;

    // 0x18083e153: sub r11, r14
    r11 = t134;

    // 0x18083e156: add rcx, r11
    rcx = t135;

    // 0x18083e163: add r14, rcx
    r14 = t136;

    // 0x18083e17a: sub r13, rdi
    r13 = t137;

    // 0x18083e17d: sub r13, r15
    r13 = t138;

    // 0x18083e180: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v7862;

    // 0x18083e192: mov r10, rsi
    r10 = v8403;

    // 0x18083e19c: mov rcx, r10
    rcx = v8416;

    // 0x18083e1a3: mov rdi, r10
    rdi = v8416;

    // 0x18083e1be: add r12, r13
    r12 = t139;

    // 0x18083e1d2: mov r10, rsi
    r10 = v8403;

    // 0x18083e1dc: mov rcx, r10
    rcx = v8488;

    // 0x18083e1e3: mov r13, r10
    r13 = v8488;

    // 0x18083e1ea: shr r13, cl
    r13 = v8503;

    // 0x18083e1f4: imul r14, qword ptr [rbp - 0x20]
    r14 = v8368;

    // 0x18083e1f9: add rdx, r14
    rdx = t140;

    // 0x18083e200: mov rdx, rdi
    rdx = v8473;

    // 0x18083e225: mov r10, rsi
    r10 = v8403;

    // 0x18083e236: mov rcx, r10
    rcx = v8608;

    // 0x18083e23d: mov r13, r10
    r13 = v8608;

    // 0x18083e279: mov rcx, rsi
    rcx = v8692;

    // 0x18083e280: mov r13, rsi
    r13 = v8692;

    // 0x18083e298: mov rdi, rdx
    rdi = v8551;

    // 0x18083e2b4: add r15, r11
    r15 = t141;

    // 0x18083e2b7: sub r15, r14
    r15 = t142;

    // 0x18083e2c4: add r14, r15
    r14 = t143;

    // 0x18083e2d1: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7793;

    // 0x18083e2d8: mov rcx, qword ptr [rbx + 8]
    rcx = v7166;

    // 0x18083e2e6: mov r10, rcx
    r10 = v8830;

    // 0x18083e2e9: mov rsi, rcx
    rsi = v8830;

    // 0x18083e2ec: xor r10, rax
    r10 = t144;

    // 0x18083e2ef: imul r10, rax
    r10 = t145;

    // 0x18083e2f3: mov rcx, r10
    rcx = v8845;

    // 0x18083e2f6: shr rcx, 0x3c
    rcx = t146;

    // 0x18083e2fa: mov rdx, r10
    rdx = v8845;

    // 0x18083e2fd: shr rdx, 0x20
    rdx = t147;

    // 0x18083e301: shr rdx, cl
    rdx = t148;

    // 0x18083e304: add r14, r12
    r14 = v8798;

    // 0x18083e307: xor rdx, r10
    rdx = t149;

    // 0x18083e30a: imul rdx, rax
    rdx = t150;

    // 0x18083e318: mov rax, rsi
    rax = v8836;

    // 0x18083e31b: xor rax, r15
    rax = t151;

    // 0x18083e31e: imul rax, r15
    rax = t152;

    // 0x18083e322: mov rcx, rax
    rcx = v8904;

    // 0x18083e325: shr rcx, 0x3c
    rcx = t153;

    // 0x18083e329: mov r11, rax
    r11 = v8904;

    // 0x18083e32c: shr r11, 0x20
    r11 = t154;

    // 0x18083e330: shr r11, cl
    r11 = t155;

    // 0x18083e333: xor r11, rax
    r11 = t156;

    // 0x18083e340: mov r10, rsi
    r10 = v8836;

    // 0x18083e343: xor r10, rax
    r10 = t157;

    // 0x18083e346: imul r10, rax
    r10 = t158;

    // 0x18083e34a: mov rcx, r10
    rcx = v8951;

    // 0x18083e34d: shr rcx, 0x3c
    rcx = t159;

    // 0x18083e351: mov r12, r10
    r12 = v8951;

    // 0x18083e354: shr r12, 0x20
    r12 = t160;

    // 0x18083e358: shr r12, cl
    r12 = t161;

    // 0x18083e35b: imul r11, r15
    r11 = t162;

    // 0x18083e35f: xor r12, r10
    r12 = t163;

    // 0x18083e362: imul r12, rax
    r12 = t164;

    // 0x18083e36b: xor rdx, r11
    rdx = t165;

    // 0x18083e37f: add r15, rdx
    r15 = t166;

    // 0x18083e382: xor r12, r11
    r12 = t167;

    // 0x18083e392: sete dl
    rdx = t168;

    // 0x18083e3a2: mov r10, rsi
    r10 = v8836;

    // 0x18083e3a5: mov r13, rsi
    r13 = v8836;

    // 0x18083e3af: xor r10, rax
    r10 = t169;

    // 0x18083e3b2: imul r10, rax
    r10 = t170;

    // 0x18083e3b6: mov rcx, r10
    rcx = v9074;

    // 0x18083e3b9: shr rcx, 0x3c
    rcx = t171;

    // 0x18083e3bd: mov r12, r10
    r12 = v9074;

    // 0x18083e3c0: shr r12, 0x20
    r12 = t172;

    // 0x18083e3c4: shr r12, cl
    r12 = t173;

    // 0x18083e3c7: xor r12, r10
    r12 = t174;

    // 0x18083e3ca: imul r12, rax
    r12 = t175;

    // 0x18083e3ce: xor r12, r11
    r12 = t176;

    // 0x18083e3e0: mov rcx, qword ptr [rbx]
    rcx = v7830;

    // 0x18083e3e7: mov rcx, qword ptr [rbx + 0x38]
    rcx = v7109;

    // 0x18083e3f2: mov rcx, qword ptr [rbx + 0x50]
    rcx = v7354;

    // 0x18083e3fd: mov rcx, qword ptr [rbx + 0x78]
    rcx = v7105;

    // 0x18083e408: mov rcx, qword ptr [rbx + 0x80]
    rcx = v7107;

    // 0x18083e416: mov rcx, qword ptr [rbx + 0xf0]
    rcx = v7367;

    // 0x18083e424: mov rcx, qword ptr [rbx + 0x170]
    rcx = v7531;

    // 0x18083e42f: mov rcx, qword ptr [rbx + 0x198]
    rcx = v7849;

    // 0x18083e449: sete sil
    rsi = t177;

    // 0x18083e45e: mov r10, r13
    r10 = v9054;

    // 0x18083e461: xor r10, r9
    r10 = t178;

    // 0x18083e464: imul r10, r9
    r10 = t179;

    // 0x18083e468: mov rcx, r10
    rcx = v9270;

    // 0x18083e46b: shr rcx, 0x3c
    rcx = t180;

    // 0x18083e46f: mov r12, r10
    r12 = v9270;

    // 0x18083e472: shr r12, 0x20
    r12 = t181;

    // 0x18083e476: shr r12, cl
    r12 = t182;

    // 0x18083e483: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8129;

    // 0x18083e48b: xor r12, r10
    r12 = t183;

    // 0x18083e48e: imul r12, r9
    r12 = t184;

    // 0x18083e492: xor r12, r11
    r12 = t185;

    // 0x18083e495: mov ebx, esi
    rbx = t186;

    // 0x18083e497: and bl, dl
    rbx = t187;

    // 0x18083e4a8: sete cl
    rcx = t188;

    // 0x18083e4ab: mov esi, ecx
    rsi = t189;

    // 0x18083e4bd: mov r9, qword ptr [rbp - 0x88]
    r9 = v8403;

    // 0x18083e4c4: mov rax, r9
    rax = v9367;

    // 0x18083e4ce: mov rcx, rax
    rcx = v9378;

    // 0x18083e4d5: mov r11, rax
    r11 = v9378;

    // 0x18083e4ec: mov r10, r9
    r10 = v9367;

    // 0x18083e4ef: mov rdx, r9
    rdx = v9367;

    // 0x18083e4f9: mov rcx, r10
    rcx = v9427;

    // 0x18083e500: mov r9, r10
    r9 = v9427;

    // 0x18083e515: movzx eax, bl
    rax = t190;

    // 0x18083e51b: and eax, esi
    rax = t191;

    // 0x18083e524: imul r15, rax
    r15 = t192;

    // 0x18083e53d: mov rsi, rcx
    rsi = v9529;

    // 0x18083e551: mov r12, rdx
    r12 = v9418;

    // 0x18083e554: mov r10, rdx
    r10 = v9418;

    // 0x18083e55e: mov rcx, r10
    rcx = v9557;

    // 0x18083e565: mov r11, r10
    r11 = v9557;

    // 0x18083e5ad: mov r8, rdx
    r8 = v9418;

    // 0x18083e5b7: mov rcx, r8
    rcx = v9646;

    // 0x18083e5be: mov r10, r8
    r10 = v9646;

    // 0x18083e5d2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8238;

    // 0x18083e60f: mov rsi, r12
    rsi = v9546;

    // 0x18083e619: mov rcx, rsi
    rcx = v9756;

    // 0x18083e620: mov rdx, rsi
    rdx = v9756;

    // 0x18083e634: mov r10, qword ptr [rbp - 0x38]
    r10 = v8307;

    // 0x18083e643: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8532;

    // 0x18083e659: mov rax, rdx
    rax = v9817;

    // 0x18083e65c: sub rax, r15
    rax = t193;

    // 0x18083e669: add r13, rax
    r13 = t194;

    // 0x18083e684: mov rdx, rcx
    rdx = v9804;

    // 0x18083e687: mov r8, rcx
    r8 = v9804;

    // 0x18083e68a: xor r8, rax
    r8 = v9879;

    // 0x18083e691: mov rcx, r8
    rcx = v9892;

    // 0x18083e698: mov rsi, r8
    rsi = v9892;

    // 0x18083e6a2: add r13, r15
    r13 = v9501;

    // 0x18083e6b6: mov r9, rdx
    r9 = v9881;

    // 0x18083e6b9: xor r9, r8
    r9 = v9940;

    // 0x18083e6c0: mov rcx, r9
    rcx = v9951;

    // 0x18083e6c7: mov rax, r9
    rax = v9951;

    // 0x18083e6f2: mov r8, rdx
    r8 = v9881;

    // 0x18083e6f5: xor r8, rsi
    r8 = v10007;

    // 0x18083e6fc: mov rcx, r8
    rcx = v10018;

    // 0x18083e703: mov r10, r8
    r10 = v10018;

    // 0x18083e724: mov r10, qword ptr [rbp - 0x58]
    r10 = v7940;

    // 0x18083e72b: mov r11, qword ptr [rbp - 0x20]
    r11 = v8032;

    // 0x18083e743: sub r8, r13
    r8 = t195;

    // 0x18083e746: imul r8, rsi
    r8 = v10100;

    // 0x18083e74a: mov r14, r8
    r14 = v10108;

    // 0x18083e75d: mov r8, rdx
    r8 = v9881;

    // 0x18083e767: xor r8, rsi
    r8 = v10123;

    // 0x18083e76e: mov rcx, r8
    rcx = v10145;

    // 0x18083e775: mov r9, r8
    r9 = v10145;

    // 0x18083e786: mov r8, r11
    r8 = v10078;

    // 0x18083e7ab: mov r11, rsi
    r11 = v10217;

    // 0x18083e7bf: mov r8, rdx
    r8 = v9881;

    // 0x18083e7c2: xor r8, rsi
    r8 = v10237;

    // 0x18083e7c9: mov rcx, r8
    rcx = v10248;

    // 0x18083e7d0: mov r9, r8
    r9 = v10248;

    // 0x18083e7e4: sub r9, r13
    r9 = t196;

    // 0x18083e7e7: sub r9, r14
    r9 = t197;

    // 0x18083e7f4: add rbx, r9
    rbx = t198;

    // 0x18083e7fb: lea rax, [r14 + rbx]
    rax = v10112;

    // 0x18083e807: add rax, r13
    rax = t199;

    // 0x18083e814: sub r8, rax
    r8 = t200;

    // 0x18083e821: mov r9, r12
    r9 = v9546;

    // 0x18083e82b: mov rcx, r9
    rcx = v10378;

    // 0x18083e832: mov rdx, r9
    rdx = v10378;

    // 0x18083e850: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8002;

    // 0x18083e862: mov rdi, rdx
    rdi = v10418;

    // 0x18083e865: sub rdi, r13
    rdi = t201;

    // 0x18083e868: sub rdi, r14
    rdi = t202;

    // 0x18083e86b: sub rdi, rbx
    rdi = v10474;

    // 0x18083e86e: sub rdi, r8
    rdi = v10482;

    // 0x18083e87b: mov r14, r12
    r14 = v9546;

    // 0x18083e885: mov rcx, r14
    rcx = v10509;

    // 0x18083e88c: mov rax, r14
    rax = v10509;

    // 0x18083e8a0: add r9, rdi
    r9 = t203;

    // 0x18083e8b4: mov r14, r12
    r14 = v9546;

    // 0x18083e8be: mov rcx, r14
    rcx = v10570;

    // 0x18083e8c5: mov r10, r14
    r10 = v10570;

    // 0x18083e8d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8806;

    // 0x18083e90d: mov rdi, r12
    rdi = v9546;

    // 0x18083e917: mov rcx, rdi
    rcx = v10680;

    // 0x18083e91e: mov r14, rdi
    r14 = v10680;

    // 0x18083e944: mov rax, rcx
    rax = v10744;

    // 0x18083e955: mov rdi, r12
    rdi = v9546;

    // 0x18083e95f: mov rcx, rdi
    rcx = v10770;

    // 0x18083e966: mov r14, rdi
    r14 = v10770;

    // 0x18083e9b2: mov rcx, r12
    rcx = v10876;

    // 0x18083e9b9: mov rax, r12
    rax = v10876;

    // 0x18083e9d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9138;

    // 0x18083e9e1: sub rax, r13
    rax = t204;

    // 0x18083e9e4: sub rax, qword ptr [rbp - 0x60]
    rax = t205;

    // 0x18083e9e8: sub rax, rbx
    rax = v10951;

    // 0x18083e9eb: sub rax, r8
    rax = v10959;

    // 0x18083e9ee: sub rax, r9
    rax = v10967;

    // 0x18083e9fb: add rcx, rax
    rcx = t206;

    // 0x18083e9fe: add r13, rdi
    r13 = t207;

    // 0x18083ea01: add r13, qword ptr [rbp - 0x68]
    r13 = t208;

    // 0x18083ea05: add r13, r8
    r13 = v11001;

    // 0x18083ea08: add r13, r9
    r13 = v11009;

    // 0x18083ea15: add rdi, r13
    rdi = t209;

    // 0x18083ea22: add rdi, rcx
    rdi = v11027;

    // 0x18083ea25: mov r9, rdi
    r9 = v11048;

    // 0x18083ea36: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t210;

    // 0x18083ea48: add rcx, rsi
    rcx = t211;

    // 0x18083ea54: sub rsi, rcx
    rsi = v11071;

    // 0x18083ea61: add rdx, rsi
    rdx = t212;

    // 0x18083ea64: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10080;

    // 0x18083ea6b: imul rdx, rcx
    rdx = v11110;

    // 0x18083ea73: sub rsi, rdx
    rsi = t213;

    // 0x18083ea87: add rdx, rsi
    rdx = t214;

    // 0x18083ea8a: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v10217;

    // 0x18083ea9c: or rbx, rcx
    rbx = v11118;

    // 0x18083ea9f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9881;

    // 0x18083eaa6: mov rcx, rdi
    rcx = v11188;

    // 0x18083eaa9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9151;

    // 0x18083eab0: sub rcx, rsi
    rcx = v11190;

    // 0x18083eac5: sub rdx, rcx
    rdx = v11208;

    // 0x18083eac8: mov r15, qword ptr [rbp - 0x48]
    r15 = v10447;

    // 0x18083ead0: add rdx, rcx
    rdx = v11202;

    // 0x18083ead3: mov r12, qword ptr [rbp - 0x40]
    r12 = v10612;

    // 0x18083ead7: or r12, rax
    r12 = v11037;

    // 0x18083eada: add rsi, rdx
    rsi = v11226;

    // 0x18083eae4: add rdx, rsi
    rdx = v11243;

    // 0x18083eae7: mov rax, qword ptr [rbp - 0x98]
    rax = v7793;

    // 0x18083eaf5: mov r9, rax
    r9 = v11271;

    // 0x18083eaf8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8836;

    // 0x18083eaff: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9177;

    // 0x18083eb06: sub rcx, rdx
    rcx = t215;

    // 0x18083eb09: imul rcx, rbx
    rcx = v11301;

    // 0x18083eb17: imul rax, rdx
    rax = t216;

    // 0x18083eb1b: sub rax, rcx
    rax = t217;

    // 0x18083eb22: add rax, rcx
    rax = v11309;

    // 0x18083eb25: add rdx, rax
    rdx = t218;

    // 0x18083eb28: neg rax
    rax = t219;

    // 0x18083eb2f: add rax, rdx
    rax = v11339;

    // 0x18083eb36: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9190;

    // 0x18083eb3d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9789;

    // 0x18083eb44: sub rdx, rcx
    rdx = t220;

    // 0x18083eb47: imul rdx, rbx
    rdx = v11382;

    // 0x18083eb55: imul rax, rcx
    rax = t221;

    // 0x18083eb59: sub rax, rdx
    rax = t222;

    // 0x18083eb60: add rax, rdx
    rax = v11390;

    // 0x18083eb63: add rcx, rax
    rcx = t223;

    // 0x18083eb66: neg rax
    rax = t224;

    // 0x18083eb6d: add rax, rcx
    rax = v11420;

    // 0x18083eb81: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9203;

    // 0x18083eb88: imul rax, rcx
    rax = t225;

    // 0x18083eb94: add rax, rcx
    rax = v11461;

    // 0x18083eb9e: mov rax, qword ptr [rbp - 0x70]
    rax = v9216;

    // 0x18083eba2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9616;

    // 0x18083eba9: sub rcx, rax
    rcx = t226;

    // 0x18083ebac: imul rcx, rbx
    rcx = v11505;

    // 0x18083ebb0: mov rdx, rdi
    rdx = v11188;

    // 0x18083ebb3: sub rdx, rax
    rdx = t226;

    // 0x18083ebb6: sub rdx, rcx
    rdx = t227;

    // 0x18083ebbd: add rdx, rcx
    rdx = v11513;

    // 0x18083ebc0: add rax, rdx
    rax = t228;

    // 0x18083ebc3: neg rdx
    rdx = t229;

    // 0x18083ebca: add rdx, rax
    rdx = v11547;

    // 0x18083ebde: add rcx, qword ptr [rbp - 0x80]
    rcx = t230;

    // 0x18083ebec: mov r11, qword ptr [rbp - 0x58]
    r11 = v7940;

    // 0x18083ebf3: add rcx, rax
    rcx = t231;

    // 0x18083ebff: mov r8, qword ptr [rbp - 0x78]
    r8 = v9229;

    // 0x18083ec06: sub al, cl
    rax = t232;

    // 0x18083ec08: mov edi, dword ptr [rbp - 0x10]
    rdi = t190;

    // 0x18083ec0b: mov r9d, dword ptr [rbp - 0xb8]
    r9 = t233;

    // 0x18083ec12: and dil, r9b
    rdi = t234;

    // 0x18083ec18: mul dil
    rax = t235;

    // 0x18083ec1b: mov ebx, eax
    rbx = t236;

    // 0x18083ec1d: add bl, cl
    rbx = t237;

    // 0x18083ec24: mov r10, qword ptr [rbp - 0x90]
    r10 = v9529;

    // 0x18083ec30: sub dl, bl
    rdx = t238;

    // 0x18083ec3d: mov al, byte ptr [rbp - 1]
    rax = t239;

    // 0x18083ec40: and al, r9b
    rax = t240;

    // 0x18083ec43: movzx eax, al
    rax = t241;

    // 0x18083ec46: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9246;

    // 0x18083ec4d: and edx, eax
    rdx = t242;

    // 0x18083ec56: shr rcx, 8
    rcx = t243;

    // 0x18083ec5a: mov rax, r8
    rax = v11624;

    // 0x18083ec61: sub rax, rcx
    rax = t244;

    // 0x18083ec64: imul rax, rdx
    rax = t245;

    // 0x18083ec68: add rax, rcx
    rax = t246;

    // 0x18083ec6b: mov rdx, rax
    rdx = v11765;

    // 0x18083ec72: mov rcx, r10
    rcx = v11674;

    // 0x18083ec88: sub r9, rdx
    r9 = t247;

    // 0x18083ec8f: add r9, rdx
    r9 = v11773;

    // 0x18083ec92: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8767;

    // 0x18083eca9: mov rax, qword ptr [rbp - 0x30]
    rax = v8002;

    // 0x18083ecba: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10744;

    // 0x18083ecdf: mov rax, qword ptr [rbp - 0xc8]
    rax = v9164;

    // 0x18083ece6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9138;

    // 0x18083ecfa: add dil, bl
    rdi = t248;

    // 0x18083ecff: sub al, dil
    rax = t249;

    // 0x18083ed07: add dl, dil
    rdx = t250;

    // 0x18083ed22: sub al, dl
    rax = t251;

    // 0x18083ed29: mov rax, qword ptr [rbp - 0x88]
    rax = v8403;

    // 0x18083ed35: mov eax, dword ptr [rbp - 0x10]
    rax = t252;

    // 0x18083ed38: mul dl
    rax = t253;

    // 0x18083ed3a: mov edx, eax
    rdx = t254;

    // 0x18083ed3c: add dl, r10b
    rdx = t255;

    // 0x18083ed3f: mov bl, 0x68
    rbx = t256;

    // 0x18083ed41: sub bl, dl
    rbx = t257;

    // 0x18083ed4b: add r8b, dl
    r8 = t258;

    // 0x18083ed50: sub al, r8b
    rax = t259;

    // 0x18083ed59: add r13b, r8b
    r13 = t258;

    // 0x18083ed5e: sub al, r13b
    rax = t260;

    // 0x18083ed70: mov rdi, r12
    rdi = v11693;

    // 0x18083ed99: add r12, qword ptr [rbp - 0x138]
    r12 = t261;

    // 0x18083eda0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9817;

    // 0x18083edbc: sub al, r12b
    rax = t262;

    // 0x18083edd1: add bl, r12b
    rbx = t263;

    // 0x18083edd6: sub dl, bl
    rdx = t264;

    // 0x18083edf3: shr r12, 8
    r12 = t265;

    // 0x18083edfb: sub rcx, r12
    rcx = t266;

    // 0x18083ee06: add rcx, r12
    rcx = v12318;

    // 0x18083ee10: sub rdx, rcx
    rdx = t267;

    // 0x18083ee13: mov rax, qword ptr [rbp - 0xa8]
    rax = v11852;

    // 0x18083ee25: sub r14, rcx
    r14 = t268;

    // 0x18083ee28: sub r14, rdx
    r14 = v12397;

    // 0x18083ee2b: mov r8, qword ptr [rbp - 0x20]
    r8 = v11911;

    // 0x18083ee33: or r8, rax
    r8 = v12382;

    // 0x18083ee36: mov rsi, r9
    rsi = v11811;

    // 0x18083ee39: neg rsi
    rsi = t269;

    // 0x18083ee46: sub rax, r9
    rax = t270;

    // 0x18083ee4d: add r9, rax
    r9 = v11811;

    // 0x18083ee50: sub rsi, rax
    rsi = v12428;

    // 0x18083ee5d: add rax, rsi
    rax = t271;

    // 0x18083ee64: add rax, r9
    rax = v12450;

    // 0x18083ee67: mov sil, byte ptr [rbp - 0x78]
    rsi = t272;

    // 0x18083ee6b: add sil, byte ptr [rbp - 0x18]
    rsi = t273;

    // 0x18083ee6f: mov r12, qword ptr [rbp - 0x98]
    r12 = v7793;

    // 0x18083ee7e: mov rsi, rax
    rsi = v12480;

    // 0x18083ee81: shr rsi, 0x30
    rsi = t274;

    // 0x18083ee95: shr rax, 0x20
    rax = t275;

    // 0x18083eea6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8403;

    // 0x18083eeb4: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t276;

    // 0x18083eebc: add rsi, r10
    rsi = t277;

    // 0x18083eec9: sub rax, rsi
    rax = t278;

    // 0x18083eecc: mov r11, qword ptr [rbp - 0x90]
    r11 = v11779;

    // 0x18083eed7: add rax, rsi
    rax = v12564;

    // 0x18083eeda: mov rsi, rax
    rsi = v12588;

    // 0x18083eedd: neg rsi
    rsi = t279;

    // 0x18083eeea: sub r9, rax
    r9 = t280;

    // 0x18083eeed: mov r10, qword ptr [rbp - 0x58]
    r10 = v11895;

    // 0x18083eef5: add rax, r9
    rax = v12588;

    // 0x18083eef8: sub rsi, r9
    rsi = v12598;

    // 0x18083ef05: add r9, rsi
    r9 = t281;

    // 0x18083ef0c: add r9, rax
    r9 = v12622;

    // 0x18083ef0f: mov al, byte ptr [rbp - 0x10]
    rax = t282;

    // 0x18083ef12: add al, r13b
    rax = t283;

    // 0x18083ef1d: mov rax, r9
    rax = v12652;

    // 0x18083ef20: shr rax, 0x30
    rax = t284;

    // 0x18083ef34: shr r9, 0x20
    r9 = t285;

    // 0x18083ef71: sub rsi, rax
    rsi = v12752;

    // 0x18083ef78: add rsi, rax
    rsi = v12748;

    // 0x18083ef85: sub rax, rsi
    rax = v12774;

    // 0x18083ef96: add r8, rsi
    r8 = v12788;

    // 0x18083ef99: add r8, rax
    r8 = v12790;

    // 0x18083ef9c: mov rax, r8
    rax = v12798;

    // 0x18083efc0: add dil, bl
    rdi = t263;

    // 0x18083efc6: sub al, dil
    rax = t286;

    // 0x18083efce: sub r15b, dil
    r15 = t287;

    // 0x18083efd1: sub r15b, al
    r15 = t287;

    // 0x18083efd4: mov eax, r15d
    rax = t288;

    // 0x18083efd7: mul byte ptr [rbp - 0x30]
    rax = t289;

    // 0x18083efda: add rcx, rdx
    rcx = v12355;

    // 0x18083efdd: add dil, bl
    rdi = t263;

    // 0x18083efe0: add dil, al
    rdi = t263;

    // 0x18083efeb: add r14, rcx
    r14 = v12885;

    // 0x18083efee: mov rax, r14
    rax = v12913;

    // 0x18083eff1: shr rax, 0x30
    rax = t290;

    // 0x18083f005: shr r14, 0x20
    r14 = t291;

    // 0x18083f01c: imul rax, qword ptr [rbp - 0xc0]
    rax = t292;

    // 0x18083f024: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11166;

    // 0x18083f02b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11135;

    // 0x18083f032: sub rdx, rsi
    rdx = v12961;

    // 0x18083f03f: add rcx, rdx
    rcx = t293;

    // 0x18083f047: sub rdx, rcx
    rdx = v12963;

    // 0x18083f04a: mov rdi, rdx
    rdi = v12985;

    // 0x18083f057: add rdx, rdi
    rdx = t294;

    // 0x18083f05f: add rax, qword ptr [rbp - 0xc8]
    rax = t295;

    // 0x18083f066: add rax, qword ptr [rbp - 0x28]
    rax = v13009;

    // 0x18083f06a: add rax, qword ptr [rbp - 0x68]
    rax = t296;

    // 0x18083f06e: add rax, rsi
    rax = v13025;

    // 0x18083f071: add rax, rcx
    rax = v13033;

    // 0x18083f074: add rax, rdx
    rax = v13041;

    // 0x18083f081: add rcx, rax
    rcx = t297;

    // 0x18083f084: add rcx, qword ptr [rbp - 0x60]
    rcx = t298;

    // 0x18083f08f: pop rbp
    rbp = v6897;

    // 0x1803b2003: mov rsp, r12
    rsp = v12498;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7166;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11263;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11359;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11440;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7001;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7175;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7172;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7139;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11482;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6877;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7169;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6887;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11567;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6897;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7125;

    // 0x1802068a0: mov r13, rcx
    r13 = v13115;

    // 0x1802068ad: mov r9, r8
    r9 = v13107;

    // 0x1802068b4: mov r12, r9
    r12 = v13289;

    // 0x1802068bb: mov rcx, r9
    rcx = v13289;

    // 0x1802068c5: mov rsi, rdx
    rsi = v13117;

    // 0x1802068c8: xor r12, r9
    r12 = v13311;

    // 0x1802068cf: xor r12, r8
    r12 = v13327;

    // 0x1802068d2: mov r14, qword ptr [rdx + 8]
    r14 = 0x0;

    // 0x18020697a: movabs rbx, 0xb67de9f5a4944513
    rbx = 0xb67de9f5a4944513;

    // 0x180206984: movabs r15, 0x9eec8d480e448849
    r15 = 0x9eec8d480e448849;

    // 0x18020698e: mov rax, r14
    rax = v13338;

    // 0x180206991: sub rax, qword ptr [rsi]
    rax = v13353;

    // 0x1802069ac: xor r10, rcx
    r10 = v13369;

    // 0x1802069d1: xor rcx, rdx
    rcx = v13401;

    // 0x1802069d4: mov r11, rax
    r11 = v13392;

    // 0x1802069da: lea rdi, [rax + rcx]
    rdi = v13403;

    // 0x1802069f6: xor rdx, rcx
    rdx = v13427;

    // 0x1802069f9: mov rcx, rdx
    rcx = v13429;

    // 0x1802069fc: sub rcx, r11
    rcx = v13436;

    // 0x1802069ff: add r11, rax
    r11 = v13392;

    // 0x180206a0a: cmovbe r11, rdi
    r11 = v13419;

    // 0x180206a11: cmova r11, rdx
    r11 = v13473;

    // 0x180206a32: xor rcx, r8
    rcx = v13491;

    // 0x180206a35: xor rcx, rax
    rcx = v13504;

    // 0x180206a42: imul rax, r12
    rax = 0x0;

    // 0x180206a4d: sub r9, rax
    r9 = v13524;

    // 0x180206a50: movabs rdi, 0x1580532eeed0d0e3
    rdi = 0x1580532eeed0d0e3;

    // 0x180206a5f: imul r10, r11
    r10 = 0xc793c81e29d86140;

    // 0x180206a63: mov rdx, r10
    rdx = v13547;

    // 0x180206a66: call r9
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t306;
    *(uint8_t*)0x7fff001fee7e = t307;
    *(uint8_t*)0x7fff001fee7d = t308;
    *(uint8_t*)0x7fff001fee7c = t309;
    *(uint8_t*)0x7fff001fee7b = t310;
    *(uint8_t*)0x7fff001fee7a = t311;
    *(uint8_t*)0x7fff001fee79 = t312;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t320;
    *(uint8_t*)0x7fff001feebe = t321;
    *(uint8_t*)0x7fff001feebd = t322;
    *(uint8_t*)0x7fff001feebc = t323;
    *(uint8_t*)0x7fff001feebb = t324;
    *(uint8_t*)0x7fff001feeba = t325;
    *(uint8_t*)0x7fff001feeb9 = t326;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t327;
    *(uint8_t*)0x7fff001feec6 = t328;
    *(uint8_t*)0x7fff001feec5 = t329;
    *(uint8_t*)0x7fff001feec4 = t330;
    *(uint8_t*)0x7fff001feec3 = t331;
    *(uint8_t*)0x7fff001feec2 = t332;
    *(uint8_t*)0x7fff001feec1 = t333;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t334;
    *(uint8_t*)0x7fff001feee6 = t335;
    *(uint8_t*)0x7fff001feee5 = t336;
    *(uint8_t*)0x7fff001feee4 = t337;
    *(uint8_t*)0x7fff001feee3 = t338;
    *(uint8_t*)0x7fff001feee2 = t339;
    *(uint8_t*)0x7fff001feee1 = t340;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t341;
    *(uint8_t*)0x7fff001feefe = t342;
    *(uint8_t*)0x7fff001feefd = t343;
    *(uint8_t*)0x7fff001feefc = t344;
    *(uint8_t*)0x7fff001feefb = t345;
    *(uint8_t*)0x7fff001feefa = t346;
    *(uint8_t*)0x7fff001feef9 = t347;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t348;
    *(uint8_t*)0x7fff001fef0e = t349;
    *(uint8_t*)0x7fff001fef0d = t350;
    *(uint8_t*)0x7fff001fef0c = t351;
    *(uint8_t*)0x7fff001fef0b = t352;
    *(uint8_t*)0x7fff001fef0a = t353;
    *(uint8_t*)0x7fff001fef09 = t354;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t355;
    *(uint8_t*)0x7fff001fef36 = t356;
    *(uint8_t*)0x7fff001fef35 = t357;
    *(uint8_t*)0x7fff001fef34 = t358;
    *(uint8_t*)0x7fff001fef33 = t359;
    *(uint8_t*)0x7fff001fef32 = t360;
    *(uint8_t*)0x7fff001fef31 = t361;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t369;
    *(uint8_t*)0x7fff001fef7e = t370;
    *(uint8_t*)0x7fff001fef7d = t371;
    *(uint8_t*)0x7fff001fef7c = t372;
    *(uint8_t*)0x7fff001fef7b = t373;
    *(uint8_t*)0x7fff001fef7a = t374;
    *(uint8_t*)0x7fff001fef79 = t375;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t376;
    *(uint8_t*)0x7fff001fefbe = t377;
    *(uint8_t*)0x7fff001fefbd = t378;
    *(uint8_t*)0x7fff001fefbc = t379;
    *(uint8_t*)0x7fff001fefbb = t380;
    *(uint8_t*)0x7fff001fefba = t381;
    *(uint8_t*)0x7fff001fefb9 = t382;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a24f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176f18d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18176f19b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18176f1b0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18056bdf9: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18056be08: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x18056be11: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x18056be1a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t390;
    *(uint8_t*)0x7fff001fed46 = t391;
    *(uint8_t*)0x7fff001fed45 = t392;
    *(uint8_t*)0x7fff001fed44 = t393;
    *(uint8_t*)0x7fff001fed43 = t394;
    *(uint8_t*)0x7fff001fed42 = t395;
    *(uint8_t*)0x7fff001fed41 = t396;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x18056be26: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x18056be35: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v2857;

    // 0x18056be4c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v2872;

    // 0x18056be67: cmp r9, rax
    *(bytes<0>*)<sym> = 0x566b0cbda5120b60;

    // 0x18056beb1: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v2956;

    // 0x18056beb8: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18056bec7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t411;
    *(uint8_t*)0x7fff001fed56 = t412;
    *(uint8_t*)0x7fff001fed55 = t413;
    *(uint8_t*)0x7fff001fed54 = t414;
    *(uint8_t*)0x7fff001fed53 = t415;
    *(uint8_t*)0x7fff001fed52 = t416;
    *(uint8_t*)0x7fff001fed51 = t417;
    *(uint64_t*)0x7fff001fed50 = v2986;

    // 0x18056bed5: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2906;

    // 0x18056bee1: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x18056bef8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3031;

    // 0x18056bf19: mov qword ptr [r8 + rax], rdx
    *(uint64_t*)0x7fff001fed20 = v2956;

    // 0x18056bf2a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v3065;

    // 0x18056bf31: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t429;
    *(uint8_t*)0x7fff001fed62 = t430;
    *(uint8_t*)0x7fff001fed61 = t431;
    *(uint64_t*)0x7fff001fed60 = v3084;

    // 0x18056bf3b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t432;
    *(uint8_t*)0x7fff001fed6e = t433;
    *(uint8_t*)0x7fff001fed6d = t434;
    *(uint8_t*)0x7fff001fed6c = t435;
    *(uint8_t*)0x7fff001fed6b = t436;
    *(uint8_t*)0x7fff001fed6a = t437;
    *(uint8_t*)0x7fff001fed69 = t438;
    *(uint64_t*)0x7fff001fed68 = v3103;

    // 0x18056bf5f: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xad0816fdc02e83a6;

    // 0x18056bf69: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t439;
    *(uint8_t*)0x7fff001fed76 = t440;
    *(uint8_t*)0x7fff001fed75 = t441;
    *(uint8_t*)0x7fff001fed74 = t442;
    *(uint8_t*)0x7fff001fed73 = t443;
    *(uint8_t*)0x7fff001fed72 = t444;
    *(uint8_t*)0x7fff001fed71 = t445;
    *(uint64_t*)0x7fff001fed70 = v3044;

    // 0x18056c070: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3258;

    // 0x18056c0e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5d77e029aec2041b;

    // 0x18056c116: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3657;

    // 0x18056c1b4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3843;

    // 0x18056c1fe: cmp r15, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x18056c20e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3950;

    // 0x18056c261: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3124;

    // 0x18056c265: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8acdcfa83c3ccb82;

    // 0x18056c26b: mov dword ptr [rbp - 0xc], eax
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18056c2e1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4222;

    // 0x18056c2f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x18056c2ff: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = t448;
    *(uint8_t*)0x7fff001fee29 = t448;

    // 0x18056c33b: cmp r11, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x18056c373: mov r10d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x18056c383: cmp r11, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x18056c389: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = t452;
    *(uint8_t*)0x7fff001fee2a = t452;

    // 0x18056c3f4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7cd60fa11ee488f8;

    // 0x18056c436: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68e546837bba0fdc;

    // 0x18056c47d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x99d6dbd77a6a9596;

    // 0x18056c4b2: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4758;

    // 0x18056c4c2: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4239;

    // 0x18056c53c: movzx eax, r10b
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x18056c543: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4943;

    // 0x18056c571: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4998;

    // 0x18056c58c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x743ffada5df966cb;

    // 0x18056c593: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5039;

    // 0x18056c5d6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d2f9b2b568e145f;

    // 0x18056c628: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbbf09f543470bf6;

    // 0x18056c630: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x18056c65f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5281;

    // 0x18056c6a4: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5371;

    // 0x18056c6ae: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5395;

    // 0x18056c6ef: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5457;

    // 0x18056c70e: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5499;

    // 0x18056c726: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5532;

    // 0x18056c759: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x18056c778: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5621;

    // 0x18056c78c: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v5403;

    // 0x18056c7aa: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
    *(uint64_t*)0x7fff001fee48 = v5694;

    // 0x18056c7f4: mov qword ptr [r12 + 0x38], rbx
    *(uint64_t*)0x7fff001fee78 = v5791;

    // 0x18056c81e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v5854;

    // 0x18056c848: mov qword ptr [r12 + 0x80], rdx
    *(uint64_t*)0x7fff001feec0 = v5919;

    // 0x18056c875: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t469;
    *(uint8_t*)0x7fff001fef0e = t470;
    *(uint8_t*)0x7fff001fef0d = t471;
    *(uint8_t*)0x7fff001fef0c = t472;
    *(uint8_t*)0x7fff001fef0b = t473;
    *(uint8_t*)0x7fff001fef0a = t474;
    *(uint8_t*)0x7fff001fef09 = t475;
    *(uint64_t*)0x7fff001fef08 = v5982;

    // 0x18056c895: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v6017;

    // 0x18056c8bd: mov eax, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x18056c8e5: movzx r9d, dl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x18056c8f2: lea eax, [rdi - 0x33]
    *(bytes<0>*)<sym> = t479;

    // 0x18056c8fc: mov edx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x18056cabf: mov qword ptr [r12 + 0x1a9], rcx
    *(uint64_t*)0x7fff001fefe9 = v6692;

    // 0x180002994: push r15
    *(uint8_t*)0x7fff001feff7 = t481;
    *(uint8_t*)0x7fff001feff6 = t482;
    *(uint8_t*)0x7fff001feff5 = t483;
    *(uint8_t*)0x7fff001feff4 = t484;
    *(uint8_t*)0x7fff001feff3 = t485;
    *(uint8_t*)0x7fff001feff2 = t486;
    *(uint8_t*)0x7fff001feff1 = t487;
    *(uint64_t*)0x7fff001feff0 = v6863;

    // 0x180002996: push r14
    *(uint8_t*)0x7fff001fefef = t488;
    *(uint8_t*)0x7fff001fefee = t489;
    *(uint8_t*)0x7fff001fefed = t490;
    *(uint8_t*)0x7fff001fefec = t491;
    *(uint8_t*)0x7fff001fefeb = t492;
    *(uint8_t*)0x7fff001fefea = t493;
    *(uint64_t*)0x7fff001fefe8 = v6867;

    // 0x180002998: push rsi
    *(uint8_t*)0x7fff001fefe7 = t494;
    *(uint8_t*)0x7fff001fefe6 = t495;
    *(uint8_t*)0x7fff001fefe5 = t496;
    *(uint8_t*)0x7fff001fefe4 = t497;
    *(uint8_t*)0x7fff001fefe3 = t498;
    *(uint8_t*)0x7fff001fefe2 = t499;
    *(uint8_t*)0x7fff001fefe1 = t500;
    *(uint64_t*)0x7fff001fefe0 = v6883;

    // 0x180002999: push rdi
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v6841;

    // 0x18000299a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t508;
    *(uint8_t*)0x7fff001fefd6 = t509;
    *(uint8_t*)0x7fff001fefd5 = t510;
    *(uint8_t*)0x7fff001fefd4 = t511;
    *(uint8_t*)0x7fff001fefd3 = t512;
    *(uint8_t*)0x7fff001fefd2 = t513;
    *(uint8_t*)0x7fff001fefd1 = t514;
    *(uint64_t*)0x7fff001fefd0 = v6875;

    // 0x180002a03: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x242e4305b6779f3e;

    // 0x180002a08: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x237 = 0x0;
    *(uint8_t*)0x236 = 0x0;
    *(uint8_t*)0x235 = 0x0;
    *(uint8_t*)0x234 = 0x0;
    *(uint8_t*)0x233 = 0x0;
    *(uint8_t*)0x232 = 0x0;
    *(uint8_t*)0x231 = 0x0;
    *(uint64_t*)0x230 = v6989;

    // 0x180002a13: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x23f = 0xe;
    *(uint8_t*)0x23e = 0xc2;
    *(uint8_t*)0x23d = 0x78;
    *(uint8_t*)0x23c = 0x75;
    *(uint8_t*)0x23b = 0x3a;
    *(uint8_t*)0x23a = 0xd8;
    *(uint8_t*)0x239 = 0xfa;
    *(uint64_t*)0x238 = v7087;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180002a25: mov byte ptr [rbx + rsi], 0
    *(uint8_t*)0x220 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v7166;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v7123;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7229;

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
    *(uint64_t*)0x7fff001fee78 = v7109;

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
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v7243;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint8_t*)0x7fff001fee23 = t540;
    *(uint8_t*)0x7fff001fee22 = t541;
    *(uint8_t*)0x7fff001fee21 = t542;
    *(uint64_t*)0x7fff001fee20 = v7163;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7354;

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
    *(uint8_t*)0x7fff001feebf = t543;
    *(uint8_t*)0x7fff001feebe = t544;
    *(uint8_t*)0x7fff001feebd = t545;
    *(uint8_t*)0x7fff001feebc = t546;
    *(uint8_t*)0x7fff001feebb = t547;
    *(uint8_t*)0x7fff001feeba = t548;
    *(uint8_t*)0x7fff001feeb9 = t549;
    *(uint64_t*)0x7fff001feeb8 = v7105;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t550;
    *(uint8_t*)0x7fff001feec6 = t551;
    *(uint8_t*)0x7fff001feec5 = t552;
    *(uint8_t*)0x7fff001feec4 = t553;
    *(uint8_t*)0x7fff001feec3 = t554;
    *(uint8_t*)0x7fff001feec2 = t555;
    *(uint8_t*)0x7fff001feec1 = t556;
    *(uint64_t*)0x7fff001feec0 = v7107;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7001;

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
    *(uint8_t*)0x7fff001feee7 = t557;
    *(uint8_t*)0x7fff001feee6 = t558;
    *(uint8_t*)0x7fff001feee5 = t559;
    *(uint8_t*)0x7fff001feee4 = t560;
    *(uint8_t*)0x7fff001feee3 = t561;
    *(uint8_t*)0x7fff001feee2 = t562;
    *(uint8_t*)0x7fff001feee1 = t563;
    *(uint64_t*)0x7fff001feee0 = v7175;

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
    *(uint8_t*)0x7fff001feeff = t564;
    *(uint8_t*)0x7fff001feefe = t565;
    *(uint8_t*)0x7fff001feefd = t566;
    *(uint8_t*)0x7fff001feefc = t567;
    *(uint8_t*)0x7fff001feefb = t568;
    *(uint8_t*)0x7fff001feefa = t569;
    *(uint8_t*)0x7fff001feef9 = t570;
    *(uint64_t*)0x7fff001feef8 = v7172;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v7370;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7518;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v7139;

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
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v7367;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6877;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t585;
    *(uint8_t*)0x7fff001fef66 = t586;
    *(uint8_t*)0x7fff001fef65 = t587;
    *(uint8_t*)0x7fff001fef64 = t588;
    *(uint8_t*)0x7fff001fef63 = t589;
    *(uint8_t*)0x7fff001fef62 = t590;
    *(uint8_t*)0x7fff001fef61 = t591;
    *(uint64_t*)0x7fff001fef60 = v7169;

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
    *(uint8_t*)0x7fff001fef7f = t592;
    *(uint8_t*)0x7fff001fef7e = t593;
    *(uint8_t*)0x7fff001fef7d = t594;
    *(uint8_t*)0x7fff001fef7c = t595;
    *(uint8_t*)0x7fff001fef7b = t596;
    *(uint8_t*)0x7fff001fef7a = t597;
    *(uint8_t*)0x7fff001fef79 = t598;
    *(uint64_t*)0x7fff001fef78 = v6887;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v7531;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t606;
    *(uint8_t*)0x7fff001fefbe = t607;
    *(uint8_t*)0x7fff001fefbd = t608;
    *(uint8_t*)0x7fff001fefbc = t609;
    *(uint8_t*)0x7fff001fefbb = t610;
    *(uint8_t*)0x7fff001fefba = t611;
    *(uint8_t*)0x7fff001fefb9 = t612;
    *(uint64_t*)0x7fff001fefb8 = v6897;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7125;

    // 0x18039e276: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7797;

    // 0x1812fcc23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7830;

    // 0x1812fcc31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7849;

    // 0x1812fcc43: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7862;

    // 0x1812fcc58: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7877;

    // 0x18083dfe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t606;
    *(uint8_t*)0x7fff001fee36 = t607;
    *(uint8_t*)0x7fff001fee35 = t608;
    *(uint8_t*)0x7fff001fee34 = t609;
    *(uint8_t*)0x7fff001fee33 = t610;
    *(uint8_t*)0x7fff001fee32 = t611;
    *(uint8_t*)0x7fff001fee31 = t612;
    *(uint64_t*)0x7fff001fee30 = v6897;

    // 0x18083e040: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe0c29d3dfe055056;

    // 0x18083e047: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8002;

    // 0x18083e058: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x27ec243cd6d4dc82;

    // 0x18083e05f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8032;

    // 0x18083e06d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x27ec243cd6d4dc81;

    // 0x18083e0b1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t613;
    *(uint8_t*)0x7fff001fee26 = t614;
    *(uint8_t*)0x7fff001fee25 = t615;
    *(uint8_t*)0x7fff001fee24 = t616;
    *(uint8_t*)0x7fff001fee23 = t617;
    *(uint8_t*)0x7fff001fee22 = t618;
    *(uint8_t*)0x7fff001fee21 = t619;
    *(uint64_t*)0x7fff001fee20 = v8129;

    // 0x18083e109: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t620;
    *(uint8_t*)0x7fff001fedee = t621;
    *(uint8_t*)0x7fff001feded = t622;
    *(uint8_t*)0x7fff001fedec = t623;
    *(uint8_t*)0x7fff001fedeb = t624;
    *(uint8_t*)0x7fff001fedea = t625;
    *(uint8_t*)0x7fff001fede9 = t626;
    *(uint64_t*)0x7fff001fede8 = v8238;

    // 0x18083e11a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7940;

    // 0x18083e138: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t627;
    *(uint8_t*)0x7fff001fedfe = t628;
    *(uint8_t*)0x7fff001fedfd = t629;
    *(uint8_t*)0x7fff001fedfc = t630;
    *(uint8_t*)0x7fff001fedfb = t631;
    *(uint8_t*)0x7fff001fedfa = t632;
    *(uint8_t*)0x7fff001fedf9 = t633;
    *(uint64_t*)0x7fff001fedf8 = v8307;

    // 0x18083e14c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v8127;

    // 0x18083e1ad: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7793;

    // 0x18083e1fc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t641;
    *(uint8_t*)0x7fff001fee0e = t642;
    *(uint8_t*)0x7fff001fee0d = t643;
    *(uint8_t*)0x7fff001fee0c = t644;
    *(uint8_t*)0x7fff001fee0b = t645;
    *(uint8_t*)0x7fff001fee0a = t646;
    *(uint8_t*)0x7fff001fee09 = t647;
    *(uint64_t*)0x7fff001fee08 = v8532;

    // 0x18083e212: cmp r13, rax
    *(bytes<0>*)<sym> = 0x96dd06545ce18457;

    // 0x18083e218: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x18083e228: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0x71;
    *(uint8_t*)0x7fff001fedad = 0x25;
    *(uint8_t*)0x7fff001fedac = 0x8;
    *(uint8_t*)0x7fff001fedab = 0x9f;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0x3e;
    *(uint64_t*)0x7fff001feda8 = v8403;

    // 0x18083e25d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x156d4f6f412be069;

    // 0x18083e265: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18083e2a7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd800f2405298abd;

    // 0x18083e2ad: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v8767;

    // 0x18083e2c9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8806;

    // 0x18083e36e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t648;
    *(uint8_t*)0x7fff001fecfe = t649;
    *(uint8_t*)0x7fff001fecfd = t650;
    *(uint8_t*)0x7fff001fecfc = t651;
    *(uint8_t*)0x7fff001fecfb = t652;
    *(uint8_t*)0x7fff001fecfa = t653;
    *(uint8_t*)0x7fff001fecf9 = t654;
    *(uint64_t*)0x7fff001fecf8 = v8999;

    // 0x18083e38f: cmp r12, rax
    *(bytes<0>*)<sym> = t655;

    // 0x18083e395: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t656;
    *(uint8_t*)0x7fff001fee2f = t656;

    // 0x18083e3a8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t657;
    *(uint8_t*)0x7fff001fed1e = t658;
    *(uint8_t*)0x7fff001fed1d = t659;
    *(uint8_t*)0x7fff001fed1c = t660;
    *(uint8_t*)0x7fff001fed1b = t661;
    *(uint8_t*)0x7fff001fed1a = t662;
    *(uint8_t*)0x7fff001fed19 = t663;
    *(uint64_t*)0x7fff001fed18 = v8836;

    // 0x18083e3dd: cmp r12, rax
    *(bytes<0>*)<sym> = t664;

    // 0x18083e3e3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xf9;
    *(uint8_t*)0x7fff001fede6 = 0xd6;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0x18;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0x97;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v9138;

    // 0x18083e3eb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9151;

    // 0x18083e3f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v9164;

    // 0x18083e401: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t665;
    *(uint8_t*)0x7fff001fed16 = t666;
    *(uint8_t*)0x7fff001fed15 = t667;
    *(uint8_t*)0x7fff001fed14 = t668;
    *(uint8_t*)0x7fff001fed13 = t669;
    *(uint8_t*)0x7fff001fed12 = t670;
    *(uint8_t*)0x7fff001fed11 = t671;
    *(uint64_t*)0x7fff001fed10 = v9177;

    // 0x18083e40f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t672;
    *(uint8_t*)0x7fff001fed0e = t673;
    *(uint8_t*)0x7fff001fed0d = t674;
    *(uint8_t*)0x7fff001fed0c = t675;
    *(uint8_t*)0x7fff001fed0b = t676;
    *(uint8_t*)0x7fff001fed0a = t677;
    *(uint8_t*)0x7fff001fed09 = t678;
    *(uint64_t*)0x7fff001fed08 = v9190;

    // 0x18083e41d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t679;
    *(uint8_t*)0x7fff001fed06 = t680;
    *(uint8_t*)0x7fff001fed05 = t681;
    *(uint8_t*)0x7fff001fed04 = t682;
    *(uint8_t*)0x7fff001fed03 = t683;
    *(uint8_t*)0x7fff001fed02 = t684;
    *(uint8_t*)0x7fff001fed01 = t685;
    *(uint64_t*)0x7fff001fed00 = v9203;

    // 0x18083e42b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t686;
    *(uint8_t*)0x7fff001fedc6 = t687;
    *(uint8_t*)0x7fff001fedc5 = t688;
    *(uint8_t*)0x7fff001fedc4 = t689;
    *(uint8_t*)0x7fff001fedc3 = t690;
    *(uint8_t*)0x7fff001fedc2 = t691;
    *(uint8_t*)0x7fff001fedc1 = t692;
    *(uint64_t*)0x7fff001fedc0 = v9216;

    // 0x18083e436: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9d;
    *(uint8_t*)0x7fff001fedbe = 0x36;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0xc;
    *(uint8_t*)0x7fff001fedbb = 0x4e;
    *(uint8_t*)0x7fff001fedba = 0xd6;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v9229;

    // 0x18083e44d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9246;

    // 0x18083e487: mov word ptr [rcx + rbx], ax
    *(uint8_t*)0x241 = 0x0;
    *(uint8_t*)0x240 = 0x0;
    *(uint16_t*)0x240 = 0x0;

    // 0x18083e495: mov ebx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x18083e4a5: cmp r12, rax
    *(bytes<0>*)<sym> = t694;

    // 0x18083e4ab: mov esi, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x18083e4ad: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = t695;

    // 0x18083e515: movzx eax, bl
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x18083e518: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint32_t*)0x7fff001fee20 = v9472;

    // 0x18083e51b: and eax, esi
    *(bytes<0>*)<sym> = t701;

    // 0x18083e51d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t702;
    *(uint8_t*)0x7fff001fed76 = t703;
    *(uint8_t*)0x7fff001fed75 = t704;
    *(uint8_t*)0x7fff001fed74 = t705;
    *(uint8_t*)0x7fff001fed73 = t706;
    *(uint8_t*)0x7fff001fed72 = t707;
    *(uint8_t*)0x7fff001fed71 = t708;
    *(uint64_t*)0x7fff001fed70 = v9483;

    // 0x18083e537: cmp r11, rax
    *(bytes<0>*)<sym> = 0x16a2521b9ae1d03b;

    // 0x18083e540: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9529;

    // 0x18083e583: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8cdffdbd5faf1f10;

    // 0x18083e594: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9616;

    // 0x18083e59f: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18083e5d6: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x24f = 0x0;
    *(uint8_t*)0x24e = 0x0;
    *(uint8_t*)0x24d = 0x0;
    *(uint8_t*)0x24c = 0x0;
    *(uint8_t*)0x24b = 0x0;
    *(uint8_t*)0x24a = 0x0;
    *(uint8_t*)0x249 = 0x0;
    *(uint64_t*)0x248 = v9616;

    // 0x18083e5f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x626cba1a9162942d;

    // 0x18083e5ff: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18083e63c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9789;

    // 0x18083e655: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9817;

    // 0x18083e672: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9857;

    // 0x18083e732: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10080;

    // 0x18083e760: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9881;

    // 0x18083e799: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc57b52804cebd954;

    // 0x18083e7ae: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10217;

    // 0x18083e7ff: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t709;
    *(uint8_t*)0x7fff001fedce = t710;
    *(uint8_t*)0x7fff001fedcd = t711;
    *(uint8_t*)0x7fff001fedcc = t712;
    *(uint8_t*)0x7fff001fedcb = t713;
    *(uint8_t*)0x7fff001fedca = t714;
    *(uint8_t*)0x7fff001fedc9 = t715;
    *(uint64_t*)0x7fff001fedc8 = v10325;

    // 0x18083e803: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t716;
    *(uint8_t*)0x7fff001fedd6 = t717;
    *(uint8_t*)0x7fff001fedd5 = t718;
    *(uint8_t*)0x7fff001fedd4 = t719;
    *(uint8_t*)0x7fff001fedd3 = t720;
    *(uint8_t*)0x7fff001fedd2 = t721;
    *(uint8_t*)0x7fff001fedd1 = t722;
    *(uint64_t*)0x7fff001fedd0 = v10112;

    // 0x18083e846: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xe4;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0x4f;
    *(uint8_t*)0x7fff001fed5a = 0x33;
    *(uint8_t*)0x7fff001fed59 = 0xa8;
    *(uint64_t*)0x7fff001fed58 = v10418;

    // 0x18083e85a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10447;

    // 0x18083e8dc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10612;

    // 0x18083e8f3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaca979843c46f3dd;

    // 0x18083e8fd: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18083e93e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3a422284f04dcf36;

    // 0x18083e947: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10744;

    // 0x18083e97c: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18083e993: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe314232388dacb91;

    // 0x18083e99b: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18083ea28: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t723;
    *(uint8_t*)0x7fff001fedd6 = t724;
    *(uint8_t*)0x7fff001fedd5 = t725;
    *(uint8_t*)0x7fff001fedd4 = t726;
    *(uint8_t*)0x7fff001fedd3 = t727;
    *(uint8_t*)0x7fff001fedd2 = t728;
    *(uint8_t*)0x7fff001fedd1 = t729;
    *(uint64_t*)0x7fff001fedd0 = v11048;

    // 0x18083ea50: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11085;

    // 0x18083ea6f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t730;
    *(uint8_t*)0x7fff001fedce = t731;
    *(uint8_t*)0x7fff001fedcd = t732;
    *(uint8_t*)0x7fff001fedcc = t733;
    *(uint8_t*)0x7fff001fedcb = t734;
    *(uint8_t*)0x7fff001fedca = t735;
    *(uint8_t*)0x7fff001fedc9 = t736;
    *(uint64_t*)0x7fff001fedc8 = v11120;

    // 0x18083ea76: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t737;
    *(uint8_t*)0x7fff001fed66 = t738;
    *(uint8_t*)0x7fff001fed65 = t739;
    *(uint8_t*)0x7fff001fed64 = t740;
    *(uint8_t*)0x7fff001fed63 = t741;
    *(uint8_t*)0x7fff001fed62 = t742;
    *(uint8_t*)0x7fff001fed61 = t743;
    *(uint64_t*)0x7fff001fed60 = v11135;

    // 0x18083ea95: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11166;

    // 0x18083eaee: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t744;
    *(uint8_t*)0x7fff001fee46 = t745;
    *(uint8_t*)0x7fff001fee45 = t746;
    *(uint8_t*)0x7fff001fee44 = t747;
    *(uint8_t*)0x7fff001fee43 = t748;
    *(uint8_t*)0x7fff001fee42 = t749;
    *(uint8_t*)0x7fff001fee41 = t750;
    *(uint64_t*)0x7fff001fee40 = v11056;

    // 0x18083eaf1: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11263;

    // 0x18083eb32: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t751;
    *(uint8_t*)0x7fff001feebe = t752;
    *(uint8_t*)0x7fff001feebd = t753;
    *(uint8_t*)0x7fff001feebc = t754;
    *(uint8_t*)0x7fff001feebb = t755;
    *(uint8_t*)0x7fff001feeba = t756;
    *(uint8_t*)0x7fff001feeb9 = t757;
    *(uint64_t*)0x7fff001feeb8 = v11359;

    // 0x18083eb70: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t758;
    *(uint8_t*)0x7fff001feec6 = t759;
    *(uint8_t*)0x7fff001feec5 = t760;
    *(uint8_t*)0x7fff001feec4 = t761;
    *(uint8_t*)0x7fff001feec3 = t762;
    *(uint8_t*)0x7fff001feec2 = t763;
    *(uint8_t*)0x7fff001feec1 = t764;
    *(uint64_t*)0x7fff001feec0 = v11440;

    // 0x18083eb90: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11236;

    // 0x18083eb97: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v11482;

    // 0x18083ebcd: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v11567;

    // 0x18083ec0b: mov r9d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t695;

    // 0x18083ec15: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint32_t*)0x7fff001fee20 = t779;

    // 0x18083ec1b: mov ebx, eax
    *(bytes<0>*)<sym> = t780;

    // 0x18083ec43: movzx eax, al
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x18083ec4d: and edx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x18083ec4f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t784;
    *(uint8_t*)0x7fff001fed96 = t785;
    *(uint8_t*)0x7fff001fed95 = t786;
    *(uint8_t*)0x7fff001fed94 = t787;
    *(uint8_t*)0x7fff001fed93 = t788;
    *(uint8_t*)0x7fff001fed92 = t789;
    *(uint8_t*)0x7fff001fed91 = t790;
    *(uint64_t*)0x7fff001fed90 = v11719;

    // 0x18083ec77: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11779;

    // 0x18083ecb3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11852;

    // 0x18083ecdb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11911;

    // 0x18083ed35: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t779;

    // 0x18083ed3a: mov edx, eax
    *(bytes<0>*)<sym> = t791;

    // 0x18083ed73: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11693;

    // 0x18083ed7d: mov byte ptr [rbp - 0x14], al
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x18083ed89: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083eda7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x61;
    *(uint8_t*)0x7fff001fedfe = 0x2c;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xf5;
    *(uint8_t*)0x7fff001fedfb = 0x84;
    *(uint8_t*)0x7fff001fedfa = 0x16;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v12214;

    // 0x18083edfe: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11895;

    // 0x18083ee85: mov byte ptr [r12 + 0x19f], sil
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefdf = t792;

    // 0x18083ee8d: mov dword ptr [r12 + 0x199], eax
    *(uint8_t*)0x7fff001fefdc = t793;
    *(uint8_t*)0x7fff001fefdb = t794;
    *(uint8_t*)0x7fff001fefda = t795;
    *(uint8_t*)0x7fff001fefd9 = t796;
    *(uint32_t*)0x7fff001fefd9 = t797;

    // 0x18083ee99: mov word ptr [r12 + 0x19d], ax
    *(uint8_t*)0x7fff001fefde = t798;
    *(uint8_t*)0x7fff001fefdd = t799;
    *(uint16_t*)0x7fff001fefdd = t800;

    // 0x18083ef24: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t801;
    *(uint8_t*)0x7fff001fefe7 = t801;

    // 0x18083ef2c: mov dword ptr [r12 + 0x1a1], r9d
    *(uint8_t*)0x7fff001fefe4 = t802;
    *(uint8_t*)0x7fff001fefe3 = t803;
    *(uint8_t*)0x7fff001fefe2 = t804;
    *(uint8_t*)0x7fff001fefe1 = t805;
    *(uint32_t*)0x7fff001fefe1 = t806;

    // 0x18083ef38: mov word ptr [r12 + 0x1a5], r9w
    *(uint8_t*)0x7fff001fefe6 = t807;
    *(uint8_t*)0x7fff001fefe5 = t808;
    *(uint16_t*)0x7fff001fefe5 = t809;

    // 0x18083efab: mov dword ptr [r12 + 0x1a9], r8d
    *(uint32_t*)0x7fff001fefe9 = 0x80fda6b;

    // 0x18083efb7: mov word ptr [r12 + 0x1ad], r8w
    *(uint16_t*)0x7fff001fefed = 0x6d5a;

    // 0x18083efd4: mov eax, r15d
    *(bytes<0>*)<sym> = t810;

    // 0x18083eff5: mov byte ptr [r12 + 0x1b7], al
    *(uint8_t*)0x7fff001feff7 = t811;
    *(uint8_t*)0x7fff001feff7 = t811;

    // 0x18083effd: mov dword ptr [r12 + 0x1b1], r14d
    *(uint8_t*)0x7fff001feff4 = t812;
    *(uint8_t*)0x7fff001feff3 = t813;
    *(uint8_t*)0x7fff001feff2 = t814;
    *(uint8_t*)0x7fff001feff1 = t815;
    *(uint32_t*)0x7fff001feff1 = t816;

    // 0x18083f009: mov word ptr [r12 + 0x1b5], r14w
    *(uint8_t*)0x7fff001feff6 = t817;
    *(uint8_t*)0x7fff001feff5 = t818;
    *(uint16_t*)0x7fff001feff5 = t819;

    // 0x1803b2006: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803b200b;

    // 0x1803b2013: call 0x180206890
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2018;

    // 0x180206890: push r15
    *(uint8_t*)0x7fff001feff7 = t820;
    *(uint8_t*)0x7fff001feff6 = t821;
    *(uint8_t*)0x7fff001feff5 = t822;
    *(uint8_t*)0x7fff001feff4 = t823;
    *(uint8_t*)0x7fff001feff3 = t824;
    *(uint8_t*)0x7fff001feff2 = t825;
    *(uint8_t*)0x7fff001feff1 = t826;
    *(uint64_t*)0x7fff001feff0 = v13123;

    // 0x180206892: push r14
    *(uint8_t*)0x7fff001fefef = t827;
    *(uint8_t*)0x7fff001fefee = t828;
    *(uint8_t*)0x7fff001fefed = t829;
    *(uint8_t*)0x7fff001fefec = t830;
    *(uint8_t*)0x7fff001fefeb = t831;
    *(uint8_t*)0x7fff001fefea = t832;
    *(uint64_t*)0x7fff001fefe8 = v13127;

    // 0x180206894: push r13
    *(uint8_t*)0x7fff001fefe7 = t833;
    *(uint8_t*)0x7fff001fefe6 = t834;
    *(uint8_t*)0x7fff001fefe5 = t835;
    *(uint8_t*)0x7fff001fefe4 = t836;
    *(uint8_t*)0x7fff001fefe3 = t837;
    *(uint8_t*)0x7fff001fefe2 = t838;
    *(uint8_t*)0x7fff001fefe1 = t839;
    *(uint64_t*)0x7fff001fefe0 = v13147;

    // 0x180206896: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13137;

    // 0x180206898: push rsi
    *(uint8_t*)0x7fff001fefd7 = t840;
    *(uint8_t*)0x7fff001fefd6 = t841;
    *(uint8_t*)0x7fff001fefd5 = t842;
    *(uint8_t*)0x7fff001fefd4 = t843;
    *(uint8_t*)0x7fff001fefd3 = t844;
    *(uint8_t*)0x7fff001fefd2 = t845;
    *(uint8_t*)0x7fff001fefd1 = t846;
    *(uint64_t*)0x7fff001fefd0 = v13143;

    // 0x180206899: push rdi
    *(uint8_t*)0x7fff001fefcf = t847;
    *(uint8_t*)0x7fff001fefce = t848;
    *(uint8_t*)0x7fff001fefcd = t849;
    *(uint8_t*)0x7fff001fefcc = t850;
    *(uint8_t*)0x7fff001fefcb = t851;
    *(uint8_t*)0x7fff001fefca = t852;
    *(uint8_t*)0x7fff001fefc9 = t853;
    *(uint64_t*)0x7fff001fefc8 = v13101;

    // 0x18020689a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t854;
    *(uint8_t*)0x7fff001fefc6 = t855;
    *(uint8_t*)0x7fff001fefc5 = t856;
    *(uint8_t*)0x7fff001fefc4 = t857;
    *(uint8_t*)0x7fff001fefc3 = t858;
    *(uint8_t*)0x7fff001fefc2 = t859;
    *(uint8_t*)0x7fff001fefc1 = t860;
    *(uint64_t*)0x7fff001fefc0 = v13157;

    // 0x18020689b: push rbx
    *(uint8_t*)0x7fff001fefbf = t861;
    *(uint8_t*)0x7fff001fefbe = t862;
    *(uint8_t*)0x7fff001fefbd = t863;
    *(uint8_t*)0x7fff001fefbc = t864;
    *(uint8_t*)0x7fff001fefbb = t865;
    *(uint8_t*)0x7fff001fefba = t866;
    *(uint8_t*)0x7fff001fefb9 = t867;
    *(uint64_t*)0x7fff001fefb8 = v13135;

    // 0x1802068d6: cmp r14, qword ptr [rdx + 0x10]
    *(bytes<0>*)<sym> = v13338;

    // 0x1802069af: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13355;

    // 0x1802069b4: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180206a02: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7b3056877386cf88;

    // 0x180206a05: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fef9f = 0x84;
    *(uint8_t*)0x7fff001fef9e = 0xcf;
    *(uint8_t*)0x7fff001fef9d = 0xa9;
    *(uint8_t*)0x7fff001fef9c = 0x78;
    *(uint8_t*)0x7fff001fef9b = 0x8c;
    *(uint8_t*)0x7fff001fef9a = 0x79;
    *(uint8_t*)0x7fff001fef99 = 0x30;
    *(uint64_t*)0x7fff001fef98 = v13419;

    // 0x180206a0e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf48d89f8e06a4bab;

    // 0x180206a2d: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13107;

    // 0x180206a5a: mov qword ptr [rsp + 0x50], r11
    *(uint8_t*)0x7fff001fefa7 = 0x84;
    *(uint8_t*)0x7fff001fefa6 = 0xcf;
    *(uint8_t*)0x7fff001fefa5 = 0xa9;
    *(uint8_t*)0x7fff001fefa4 = 0x78;
    *(uint8_t*)0x7fff001fefa3 = 0x8c;
    *(uint8_t*)0x7fff001fefa2 = 0x79;
    *(uint8_t*)0x7fff001fefa1 = 0x30;
    *(uint64_t*)0x7fff001fefa0 = v13483;

    // 0x180206a66: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x20;
    *(uint8_t*)0x7fff001fef49 = 0x6a;
    *(uint64_t*)0x7fff001fef48 = 0x180206a69;

    // 0x4976ce79217e76e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
