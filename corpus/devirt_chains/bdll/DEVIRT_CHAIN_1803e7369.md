# Devirtualized pseudocode — chain bdll_1803e7369

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7369` |
| seed | `0xed72c46cce24c16d` |
| insns_emulated | `1352` |
| expected_insns | `1258` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1194 |
| raw mem_writes | 1412 |
| stmts after lifting | 2606 |
| constant-only writes before fold | 1348 |
| constant-only writes after fold  | 1348 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3154 * v3141)
    t2 = (v3213 + v3156)
    t3 = (v3942 ^ v3938)
    t4 = (v3944 * v3938)
    t5 = (v3955 >> 0x3c)
    t6 = (v3964 >> 0x20)
    t7 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
    t8 = (v3973 ^ v3951)
    t9 = (v3989 ^ v3987)
   t10 = (v3993 * v3987)
   t11 = (v4004 >> 0x3c)
   t12 = (v4013 >> 0x20)
   t13 = (v4015 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
   t14 = (v3980 * v3938)
   t15 = (v4022 ^ v4000)
   t16 = (v4033 * v3987)
   t17 = (v4029 ^ v4040)
   t18 = (v4057 ^ v4053)
   t19 = (v4059 * v4053)
   t20 = (v4070 >> 0x3c)
   t21 = (v4079 >> 0x20)
   t22 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t23 = (v4095 ^ v4044)
   t24 = (v4088 ^ v4066)
   t25 = (v4104 * v4053)
   t26 = (v4111 ^ v4051)
   t27 = (v4133 ^ v4115)
   t28 = (v4135 | v4097)
   t29 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t30 = (v4183 ^ v4181)
   t31 = (v4185 * v4181)
   t32 = (v4196 >> 0x3c)
   t33 = (v4205 >> 0x20)
   t34 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t35 = (v4214 ^ v4192)
   t36 = (v4221 * v4181)
   t37 = (v4228 ^ v4051)
   t38 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4253)
   t40 = (v4276 ^ v4274)
   t41 = (v4278 * v4274)
   t42 = (v4289 >> 0x3c)
   t43 = (v4298 >> 0x20)
   t44 = (v4300 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
   t45 = (v4055 ^ v4314)
   t46 = (v4316 * v4314)
   t47 = (v4327 >> 0x3c)
   t48 = (v4336 >> 0x20)
   t49 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t50 = zext<?>(v4352)
   t51 = zext<?>(v4360)
   t52 = zext<?>(v4365)
   t53 = zext<?>(v4373)
   t54 = zext<?>(v4378)
   t55 = zext<?>(v4388)
   t56 = zext<?>(v4396)
   t57 = zext<?>(v4405)
   t58 = zext<?>(v4423)
   t59 = (v3930 * v4261)
   t60 = (v4458 + v4152)
   t61 = zext<?>(v4485)
   t62 = zext<?>(v4497)
   t63 = zext<?>(v4508)
   t64 = zext<?>(v4511)
   t65 = zext<?>(v4519)
   t66 = zext<?>(v4530)
   t67 = zext<?>(v4539)
   t68 = zext<?>(v4546)
   t69 = zext<?>(v4554)
   t70 = zext<?>(v4562)
   t71 = zext<?>(v4570)
   t72 = zext<?>(v4602)
   t73 = zext<?>(v4612)
   t74 = concat(0x0, (((~(v4638) & ~(v4642)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, (((~(v4662) & ~(v4666)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4670)
   t77 = zext<?>(v4680)
   t78 = zext<?>(v4689)
   t79 = zext<?>(v4707)
   t80 = zext<?>(v4715)
   t81 = zext<?>(v4727)
   t82 = zext<?>(v4735)
   t83 = zext<?>(v4746)
   t84 = concat(0x0, (((~(v4770) & ~(v4774)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4785)
   t86 = zext<?>(v4794)
   t87 = zext<?>(v4805)
   t88 = zext<?>(v4813)
   t89 = zext<?>(v4828)
   t90 = zext<?>(v4878)
   t91 = zext<?>(v4888)
   t92 = concat(0x0, (((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v4948 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4952)
   t95 = zext<?>(v4955)
   t96 = zext<?>(v4963)
   t97 = concat(0x0, (((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4988)
   t99 = concat(0x0, ((v5011 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5023)
  t101 = zext<?>(v5041)
  t102 = zext<?>(v5049)
  t103 = zext<?>(v5059)
  t104 = zext<?>(v5062)
  t105 = zext<?>(v5070)
  t106 = zext<?>(v5086)
  t107 = zext<?>(v5094)
  t108 = zext<?>(v5105)
  t109 = concat(0x0, (((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((v5153 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5157)
  t112 = zext<?>(v5160)
  t113 = zext<?>(v5168)
  t114 = zext<?>(v5188)
  t115 = zext<?>(v5196)
  t116 = zext<?>(v5205)
  t117 = zext<?>(v5220)
  t118 = zext<?>(v5228)
  t119 = zext<?>(v5256)
  t120 = concat(0x0, (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v5011 == 1) ? 0x1 : 0x0) & v4677))
  t122 = concat(0x0, ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677)))
  t123 = concat(extract<63:8>(v5295), ((v5308 == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v5295), (((v5308 == 1) ? 0x1 : 0x0) & ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677))))
  t125 = concat(extract<63:8>(v5295), ((((v5308 == 1) ? 0x1 : 0x0) & ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677))) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v5206), (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v4948 == 1) ? 0x1 : 0x0) & v4650))
  t128 = zext<?>(v5343)
  t129 = concat(extract<63:8>(v5344), ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650)))
  t130 = concat(0x0, ((v5358 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))))
  t132 = concat(0x0, extract<7:0>(v5256))
  t133 = concat(0x0, ((((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0)))
  t134 = zext<?>(v5384)
  t135 = zext<?>(v5392)
  t136 = concat(extract<63:8>(v5393), (0x2 * extract<7:0>((v5369 + v5377))))
  t137 = concat(extract<63:8>(v5385), (extract<7:0>(v5384) | (0x2 * extract<7:0>((v5369 + v5377)))))
  t138 = concat(extract<63:8>(v5385), 0x0)
  t139 = concat(extract<63:8>(v5426), (((~(v5430) & ~(v5434)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((v5153 == 1) ? 0x1 : 0x0) & v4782))
  t141 = concat(0x0, ((((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0) | (((v5153 == 1) ? 0x1 : 0x0) & v4782)))
  t142 = concat(extract<63:8>(v5176), ((v5457 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5176), (((v5457 == 1) ? 0x1 : 0x0) & ((((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0) | (((v5153 == 1) ? 0x1 : 0x0) & v4782))))
  t144 = concat(extract<63:8>(v5176), ((((v5457 == 1) ? 0x1 : 0x0) & ((((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0) | (((v5153 == 1) ? 0x1 : 0x0) & v4782))) | (((~(v5430) & ~(v5434)) == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (extract<7:0>(v5256) + ((((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))))
  t146 = zext<?>(v5503)
  t147 = concat(0x0, ((extract<7:0>(v5256) + ((((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))) + ((((v5308 == 1) ? 0x1 : 0x0) & ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677))) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))))
  t148 = concat(0x0, (((extract<7:0>(v5256) + ((((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))) + ((((v5308 == 1) ? 0x1 : 0x0) & ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677))) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))) - ((((v5457 == 1) ? 0x1 : 0x0) & ((((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0) | (((v5153 == 1) ? 0x1 : 0x0) & v4782))) | (((~(v5430) & ~(v5434)) == 1) ? 0x1 : 0x0))))
  t149 = zext<?>(v5528)
  t150 = zext<?>(v5531)
  t151 = zext<?>(v5539)
  t152 = (v5589 * v5634)
  t153 = (v5640 + v5636)
  t154 = (v5732 * v5634)
  t155 = (v5740 + v4144)
  t156 = (v6123 ^ v6119)
  t157 = (v6125 * v6119)
  t158 = (v6136 >> 0x3c)
  t159 = (v6145 >> 0x20)
  t160 = (v6147 >> (zext<64>(extract<7:0>(v6138)) & 0x3f))
  t161 = (v6154 ^ v6132)
  t162 = (v6181 * v6119)
  t163 = (v6194 ^ v6192)
  t164 = (v6196 * v6192)
  t165 = (v6207 >> 0x3c)
  t166 = (v6216 >> 0x20)
  t167 = (v6218 >> (zext<64>(extract<7:0>(v6209)) & 0x3f))
  t168 = (v6225 ^ v6203)
  t169 = (v6232 * v6192)
  t170 = (v6239 ^ v6188)
  t171 = (v6252 ^ v6250)
  t172 = (v6254 * v6250)
  t173 = (v6265 >> 0x3c)
  t174 = (v6274 >> 0x20)
  t175 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
  t176 = (v6290 ^ v6243)
  t177 = (v6283 ^ v6261)
  t178 = (v6299 * v6250)
  t179 = (v6306 ^ v6188)
  t180 = (v6317 ^ v6310)
  t181 = (v6319 | v6292)
  t182 = (v6335 ^ v6333)
  t183 = (v6337 * v6333)
  t184 = (v6348 >> 0x3c)
  t185 = (v6357 >> 0x20)
  t186 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t187 = (v6366 ^ v6344)
  t188 = (v6373 * v6333)
  t189 = (v6380 ^ v6188)
  t190 = (v6391 ^ v6384)
  t191 = (v6393 | v6326)
  t192 = concat(0x0, ((v6458 == 1) ? 0x1 : 0x0))
  t193 = (v6486 ^ v6484)
  t194 = (v6488 * v6484)
  t195 = (v6499 >> 0x3c)
  t196 = (v6508 >> 0x20)
  t197 = (v6510 >> (zext<64>(extract<7:0>(v6501)) & 0x3f))
  t198 = (v6517 ^ v6495)
  t199 = (v6524 * v6484)
  t200 = (v6531 ^ v6188)
  t201 = (v6571 + v6563)
  t202 = (v6644 ^ v6642)
  t203 = (v6646 * v6642)
  t204 = (v6657 >> 0x3c)
  t205 = (v6666 >> 0x20)
  t206 = (v6668 >> (zext<64>(extract<7:0>(v6659)) & 0x3f))
  t207 = (v6675 ^ v6653)
  t208 = (v6691 ^ v6689)
  t209 = (v6693 * v6689)
  t210 = (v6704 >> 0x3c)
  t211 = (v6713 >> 0x20)
  t212 = (v6715 >> (zext<64>(extract<7:0>(v6706)) & 0x3f))
  t213 = (v6682 * v6642)
  t214 = (v6722 ^ v6700)
  t215 = (v6733 * v6689)
  t216 = (v6729 ^ v6740)
  t217 = (v6753 ^ v6751)
  t218 = (v6755 * v6751)
  t219 = (v6766 >> 0x3c)
  t220 = (v6775 >> 0x20)
  t221 = (v6777 >> (zext<64>(extract<7:0>(v6768)) & 0x3f))
  t222 = (v6791 ^ v6744)
  t223 = (v6784 ^ v6762)
  t224 = (v6800 * v6751)
  t225 = (v6807 ^ v6740)
  t226 = (v6818 ^ v6811)
  t227 = (v6820 | v6793)
  t228 = (v6836 ^ v6834)
  t229 = (v6838 * v6834)
  t230 = (v6849 >> 0x3c)
  t231 = (v6858 >> 0x20)
  t232 = (v6860 >> (zext<64>(extract<7:0>(v6851)) & 0x3f))
  t233 = (v6867 ^ v6845)
  t234 = (v6874 * v6834)
  t235 = (v6881 ^ v6740)
  t236 = (v6892 ^ v6885)
  t237 = (v6894 | v6827)
  t238 = concat(0x0, ((v6942 == 1) ? 0x1 : 0x0))
  t239 = (v6957 ^ v6955)
  t240 = (v6959 * v6955)
  t241 = (v6970 >> 0x3c)
  t242 = (v6979 >> 0x20)
  t243 = (v6981 >> (zext<64>(extract<7:0>(v6972)) & 0x3f))
  t244 = (v6988 ^ v6966)
  t245 = (v6995 * v6955)
  t246 = (v7002 ^ v6740)
  t247 = (v7042 + v7034)
  t248 = (v7380 ^ v7378)
  t249 = (v7382 * v7378)
  t250 = (v7393 >> 0x3c)
  t251 = (v7402 >> 0x20)
  t252 = (v7404 >> (zext<64>(extract<7:0>(v7395)) & 0x3f))
  t253 = (v7411 ^ v7389)
  t254 = (v7425 * v7378)
  t255 = (v7432 ^ v4051)
  t256 = (v7475 + v7467)
  t257 = (v7599 - v7601)
  t258 = (v7648 - v7601)
  t259 = (v7679 + v7671)
  t260 = zext<?>(v7825)
  t261 = zext<?>(v7828)
  t262 = (v7829 + v7829)
  t263 = (v7823 + v7844)
  t264 = (v7846 & v7848)
  t265 = -(v7836)
  t266 = (v7857 + v7823)
  t267 = (v7865 + 0x44bed887)
  t268 = (v7873 & v7848)
  t269 = (v7910 >> 0x21)
  t270 = (v7919 >> 0x20)
  t271 = zext<?>(v7928)
  t272 = concat(0x0, (((~(v7945) & ~(v7949)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7966)
  t274 = zext<?>(v7990)
  t275 = zext<?>(v7993)
  t276 = zext<?>(v8015)
  t277 = zext<?>(v8032)
  t278 = (v8033 << 0x21)
  t279 = (v8024 + v8041)
  t280 = zext<?>(v8142)
  t281 = zext<?>(v8145)
  t282 = (v8146 + v8146)
  t283 = (v8161 + v7823)
  t284 = (v8163 - v8153)
  t285 = (v8183 & v8181)
  t286 = (v8171 & v8181)
  t287 = (v8173 & v8181)
  t288 = (v7823 >> 0x22)
  t289 = zext<?>(v8251)
  t290 = concat(0x0, (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v8276)
  t292 = zext<?>(v8346)
  t293 = zext<?>(v8355)
  t294 = zext<?>(v8364)
  t295 = (v8365 << 0x22)
  t296 = (v8373 | v8199)
  t297 = (v8407 - v8380)
  t298 = (v8473 + v8380)
  t299 = (v8579 + v8571)
  t300 = (v8776 - v8778)
  t301 = (v8780 + v3123)
  t302 = (v9034 - v9032)
  t303 = (v9044 + v9036)
  t304 = (v9066 - v9058)
  t305 = (v9058 + v3377)
  t306 = (v9084 + v9076)
  t307 = (v9467 * v9465)
  t308 = (v9473 >> 0x20)
  t309 = (v9482 >> 0x3c)
  t310 = (v9475 >> (zext<64>(extract<7:0>(v9484)) & 0x3f))
  t311 = (v9491 ^ v9469)
  t312 = (v9498 * v9465)
  t313 = (v9505 ^ v9353)
  t314 = (v9516 * v9509)
  t315 = (v9522 ^ v9518)
  t316 = (v9531 * v9509)
  t317 = (v9537 ^ v9533)
  t318 = (v9546 * v9509)
  t319 = (v9552 ^ v9548)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2247)
  t377 = extract<55:48>(v2247)
  t378 = extract<47:40>(v2247)
  t379 = extract<39:32>(v2247)
  t380 = extract<31:24>(v2247)
  t381 = extract<23:16>(v2247)
  t382 = extract<15:8>(v2247)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v3141)
  t405 = extract<55:48>(v3141)
  t406 = extract<47:40>(v3141)
  t407 = extract<39:32>(v3141)
  t408 = extract<31:24>(v3141)
  t409 = extract<23:16>(v3141)
  t410 = extract<15:8>(v3141)
  t411 = extract<63:56>(v3156)
  t412 = extract<55:48>(v3156)
  t413 = extract<47:40>(v3156)
  t414 = extract<39:32>(v3156)
  t415 = extract<31:24>(v3156)
  t416 = extract<23:16>(v3156)
  t417 = extract<15:8>(v3156)
  t418 = extract<63:56>(v3390)
  t419 = extract<55:48>(v3390)
  t420 = extract<47:40>(v3390)
  t421 = extract<39:32>(v3390)
  t422 = extract<31:24>(v3390)
  t423 = extract<23:16>(v3390)
  t424 = extract<15:8>(v3390)
  t425 = extract<63:56>(v3403)
  t426 = extract<55:48>(v3403)
  t427 = extract<47:40>(v3403)
  t428 = extract<39:32>(v3403)
  t429 = extract<31:24>(v3403)
  t430 = extract<23:16>(v3403)
  t431 = extract<15:8>(v3403)
  t432 = extract<63:56>(v3416)
  t433 = extract<55:48>(v3416)
  t434 = extract<47:40>(v3416)
  t435 = extract<39:32>(v3416)
  t436 = extract<31:24>(v3416)
  t437 = extract<23:16>(v3416)
  t438 = extract<15:8>(v3416)
  t439 = extract<63:56>(v3429)
  t440 = extract<55:48>(v3429)
  t441 = extract<47:40>(v3429)
  t442 = extract<39:32>(v3429)
  t443 = extract<31:24>(v3429)
  t444 = extract<23:16>(v3429)
  t445 = extract<15:8>(v3429)
  t446 = extract<63:56>(v3442)
  t447 = extract<55:48>(v3442)
  t448 = extract<47:40>(v3442)
  t449 = extract<39:32>(v3442)
  t450 = extract<31:24>(v3442)
  t451 = extract<23:16>(v3442)
  t452 = extract<15:8>(v3442)
  t453 = extract<63:56>(v3455)
  t454 = extract<55:48>(v3455)
  t455 = extract<47:40>(v3455)
  t456 = extract<39:32>(v3455)
  t457 = extract<31:24>(v3455)
  t458 = extract<23:16>(v3455)
  t459 = extract<15:8>(v3455)
  t460 = extract<63:56>(v3468)
  t461 = extract<55:48>(v3468)
  t462 = extract<47:40>(v3468)
  t463 = extract<39:32>(v3468)
  t464 = extract<31:24>(v3468)
  t465 = extract<23:16>(v3468)
  t466 = extract<15:8>(v3468)
  t467 = extract<63:56>(v3494)
  t468 = extract<55:48>(v3494)
  t469 = extract<47:40>(v3494)
  t470 = extract<39:32>(v3494)
  t471 = extract<31:24>(v3494)
  t472 = extract<23:16>(v3494)
  t473 = extract<15:8>(v3494)
  t474 = extract<63:56>(v3507)
  t475 = extract<55:48>(v3507)
  t476 = extract<47:40>(v3507)
  t477 = extract<39:32>(v3507)
  t478 = extract<31:24>(v3507)
  t479 = extract<23:16>(v3507)
  t480 = extract<15:8>(v3507)
  t481 = extract<63:56>(v4051)
  t482 = extract<55:48>(v4051)
  t483 = extract<47:40>(v4051)
  t484 = extract<39:32>(v4051)
  t485 = extract<31:24>(v4051)
  t486 = extract<23:16>(v4051)
  t487 = extract<15:8>(v4051)
  t488 = (v4232 - v4239)
  t489 = (extract<31:0>(v4251) & extract<31:0>(v4179))
  t490 = extract<63:56>(v4254)
  t491 = extract<55:48>(v4254)
  t492 = extract<47:40>(v4254)
  t493 = extract<39:32>(v4254)
  t494 = extract<31:24>(v4253)
  t495 = extract<23:16>(v4253)
  t496 = extract<15:8>(v4253)
  t497 = (extract<31:0>(v4285) ^ extract<31:0>(v4307))
  t498 = (0x6e8db2c5 * v4352)
  t499 = (extract<31:0>(v4323) ^ extract<31:0>(v4345))
  t500 = (0xca375b63 * v4365)
  t501 = (v4373 ^ v4360)
  t502 = (v4378 ^ 0x14c7be3d)
  t503 = (v4388 + 0x1975d00d)
  t504 = (0xffff & v4396)
  t505 = (v4396 >> 0x10)
  t506 = (v4378 ^ 0xea804c22)
  t507 = (v4485 + 0x341f57e)
  t508 = extract<31:0>((v4498 + v4493))
  t509 = (v4497 & 0x86)
  t510 = (v4511 + v4511)
  t511 = (v4508 - v4519)
  t512 = extract<31:0>((0x341f57e + v4486))
  t513 = (v4539 & 0x3ff)
  t514 = (v4497 & 0x3ff)
  t515 = (v4508 & 0x3ff)
  t516 = (v4530 & 0x3ff)
  t517 = extract<31:24>((0x341f57e + v4486))
  t518 = extract<23:16>((0x341f57e + v4486))
  t519 = extract<15:8>((0x341f57e + v4486))
  t520 = (v4539 >> 0xa)
  t521 = (v4602 & 0x3ff)
  t522 = (extract<15:0>(v4546) - extract<15:0>(v4554))
  t523 = extract<31:0>(v4644)
  t524 = (extract<15:0>(v4554) - extract<15:0>(v4562))
  t525 = extract<31:0>(v4668)
  t526 = (v4602 + v4680)
  t527 = (v4554 >> 0x9)
  t528 = extract<31:0>((v4708 + (v4690 * 0x2)))
  t529 = (v4689 & 0x3ff)
  t530 = (v4689 + v4670)
  t531 = (v4735 & 0x3ff)
  t532 = extract<31:24>(v4746)
  t533 = extract<23:16>(v4746)
  t534 = extract<15:8>(v4746)
  t535 = extract<7:0>(v4746)
  t536 = (extract<15:0>(v4570) - extract<15:0>(v4562))
  t537 = extract<31:0>(v4776)
  t538 = (v4735 - v4785)
  t539 = (v4794 << 0xa)
  t540 = (v4805 | v4570)
  t541 = extract<31:24>(v4813)
  t542 = extract<23:16>(v4813)
  t543 = extract<15:8>(v4813)
  t544 = (v4794 & 0x3ff)
  t545 = extract<31:24>(v4828)
  t546 = extract<23:16>(v4828)
  t547 = extract<15:8>(v4828)
  t548 = extract<7:0>(v4828)
  t549 = (v4539 >> 0x14)
  t550 = (v4878 & 0x3ff)
  t551 = extract<31:24>(v4888)
  t552 = extract<23:16>(v4888)
  t553 = extract<15:8>(v4888)
  t554 = (extract<15:0>(v4612) - extract<15:0>(v4727))
  t555 = extract<31:0>(v4927)
  t556 = (v4680 & 0x3ff)
  t557 = extract<31:0>(v4950)
  t558 = (v4952 & extract<31:0>(v4644))
  t559 = (v4955 | extract<31:0>(v4927))
  t560 = (extract<15:0>(v4727) - extract<15:0>(v4746))
  t561 = (v4988 & 0x3ff)
  t562 = (v4878 + v4963)
  t563 = (v4727 >> 0x9)
  t564 = extract<31:0>((v5042 + (v5024 * 0x2)))
  t565 = extract<31:0>(v5013)
  t566 = (v5059 & v4988)
  t567 = (v5062 | extract<31:0>(v4986))
  t568 = (v5023 & 0x3ff)
  t569 = (v5023 + v5070)
  t570 = (v5094 & 0x3ff)
  t571 = extract<31:24>(v5105)
  t572 = extract<23:16>(v5105)
  t573 = extract<15:8>(v5105)
  t574 = (extract<15:0>(v4828) - extract<15:0>(v4746))
  t575 = (v4785 & 0x3ff)
  t576 = extract<31:0>(v5155)
  t577 = (v5157 & extract<31:0>(v4776))
  t578 = (v5160 | extract<31:0>(v5139))
  t579 = (v4813 & 0xfffff)
  t580 = (v5094 - v5168)
  t581 = (0x3ff & v5196)
  t582 = extract<31:24>(v5205)
  t583 = extract<23:16>(v5205)
  t584 = extract<15:8>(v5205)
  t585 = extract<7:0>(v5205)
  t586 = (v5196 << 0x14)
  t587 = (v5188 | v5220)
  t588 = extract<31:24>(v5228)
  t589 = extract<23:16>(v5228)
  t590 = extract<15:8>(v5228)
  t591 = (v4539 >> 0x1e)
  t592 = (extract<15:0>(v5086) - extract<15:0>(v5105))
  t593 = (v5070 & 0x3ff)
  t594 = (extract<15:0>(v4888) - extract<15:0>(v5086))
  t595 = (v4963 & 0x3ff)
  t596 = (v5086 >> 0x9)
  t597 = extract<31:0>((v5369 + v5377))
  t598 = (extract<15:0>(v5205) - extract<15:0>(v5105))
  t599 = (v5168 & 0x3ff)
  t600 = (v5228 & 0x3fffffff)
  t601 = (((extract<7:0>(v5256) + ((((v5358 == 1) ? 0x1 : 0x0) & ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) | (((v4948 == 1) ? 0x1 : 0x0) & v4650))) | (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))) + ((((v5308 == 1) ? 0x1 : 0x0) & ((((~(v4980) & ~(v4984)) == 1) ? 0x1 : 0x0) | (((v5011 == 1) ? 0x1 : 0x0) & v4677))) | (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))) - ((((v5457 == 1) ? 0x1 : 0x0) & ((((~(v5133) & ~(v5137)) == 1) ? 0x1 : 0x0) | (((v5153 == 1) ? 0x1 : 0x0) & v4782))) | (((~(v5430) & ~(v5434)) == 1) ? 0x1 : 0x0)))
  t602 = zext<?>(v5527)
  t603 = (v5528 << 0x1e)
  t604 = (v5503 | v5531)
  t605 = extract<31:24>(v5539)
  t606 = extract<23:16>(v5539)
  t607 = extract<15:8>(v5539)
  t608 = extract<63:56>(v6535)
  t609 = extract<55:48>(v6535)
  t610 = extract<47:40>(v6535)
  t611 = extract<39:32>(v6535)
  t612 = extract<31:24>(v6535)
  t613 = extract<23:16>(v6535)
  t614 = extract<15:8>(v6535)
  t615 = extract<63:56>(v7006)
  t616 = extract<55:48>(v7006)
  t617 = extract<47:40>(v7006)
  t618 = extract<39:32>(v7006)
  t619 = extract<31:24>(v7006)
  t620 = extract<23:16>(v7006)
  t621 = extract<15:8>(v7006)
  t622 = extract<63:56>(v7693)
  t623 = extract<55:48>(v7693)
  t624 = extract<47:40>(v7693)
  t625 = extract<39:32>(v7693)
  t626 = extract<31:24>(v7693)
  t627 = extract<23:16>(v7693)
  t628 = extract<15:8>(v7693)
  t629 = extract<31:0>(v7823)
  t630 = (v7825 & 0x44bed887)
  t631 = (extract<31:0>(v7921) & 0x5939624a)
  t632 = (v7881 - v7850)
  t633 = (extract<31:0>(v7951) | v7928)
  t634 = (v7850 - v7974)
  t635 = extract<31:0>(v7912)
  t636 = (v7990 + zext<?>(v7978))
  t637 = (v7993 - v7966)
  t638 = (v8015 + 0x6c9cb125)
  t639 = (v8142 & 0xda95ede4)
  t640 = extract<63:56>(v8208)
  t641 = extract<55:48>(v8208)
  t642 = extract<47:40>(v8208)
  t643 = extract<39:32>(v8208)
  t644 = extract<31:24>(v8208)
  t645 = extract<23:16>(v8208)
  t646 = extract<15:8>(v8208)
  t647 = (extract<31:0>(v7912) & 0x3fc330ae)
  t648 = (v8199 - v8192)
  t649 = (extract<31:0>(v8274) | v8251)
  t650 = (v8192 - v8185)
  t651 = extract<63:56>(v8322)
  t652 = extract<55:48>(v8322)
  t653 = extract<47:40>(v8322)
  t654 = extract<39:32>(v8322)
  t655 = extract<31:24>(v8322)
  t656 = extract<23:16>(v8322)
  t657 = extract<15:8>(v8322)
  t658 = (extract<31:0>(v8244) + zext<?>(v8286))
  t659 = (v8346 - v8276)
  t660 = (v8355 + 0x1fe19857)
  t661 = extract<63:56>(v8477)
  t662 = extract<55:48>(v8477)
  t663 = extract<47:40>(v8477)
  t664 = extract<39:32>(v8477)
  t665 = extract<31:24>(v8477)
  t666 = extract<23:16>(v8477)
  t667 = extract<15:8>(v8477)
  t668 = extract<63:56>(v8800)
  t669 = extract<55:48>(v8800)
  t670 = extract<47:40>(v8800)
  t671 = extract<39:32>(v8800)
  t672 = extract<31:24>(v8800)
  t673 = extract<23:16>(v8800)
  t674 = extract<15:8>(v8800)
  t675 = extract<63:56>(v8884)
  t676 = extract<55:48>(v8884)
  t677 = extract<47:40>(v8884)
  t678 = extract<39:32>(v8884)
  t679 = extract<31:24>(v8884)
  t680 = extract<23:16>(v8884)
  t681 = extract<15:8>(v8884)
  t682 = extract<63:56>(v9098)
  t683 = extract<55:48>(v9098)
  t684 = extract<47:40>(v9098)
  t685 = extract<39:32>(v9098)
  t686 = extract<31:24>(v9098)
  t687 = extract<23:16>(v9098)
  t688 = extract<15:8>(v9098)
  t689 = extract<63:56>(v9389)
  t690 = extract<55:48>(v9389)
  t691 = extract<47:40>(v9389)
  t692 = extract<39:32>(v9389)
  t693 = extract<31:24>(v9389)
  t694 = extract<23:16>(v9389)
  t695 = extract<15:8>(v9389)
  t696 = extract<63:56>(v9347)
  t697 = extract<55:48>(v9347)
  t698 = extract<47:40>(v9347)
  t699 = extract<39:32>(v9347)
  t700 = extract<31:24>(v9347)
  t701 = extract<23:16>(v9347)
  t702 = extract<15:8>(v9347)
  t703 = extract<63:56>(v9381)
  t704 = extract<55:48>(v9381)
  t705 = extract<47:40>(v9381)
  t706 = extract<39:32>(v9381)
  t707 = extract<31:24>(v9381)
  t708 = extract<23:16>(v9381)
  t709 = extract<15:8>(v9381)
  t710 = (v9539 & v9524)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811617e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b7a04e: mov rbp, rsp
    rbp = v2770;

    // 0x180b7a058: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180b7a064: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b7a073: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180b7a0ba: mov rcx, rax
    rcx = v2878;

    // 0x180b7a0bd: mov r15, rax
    r15 = v2878;

    // 0x180b7a0c3: mov rax, rcx
    rax = v2884;

    // 0x180b7a0c6: mov r9, rcx
    r9 = v2884;

    // 0x180b7a0e4: mov rdi, rdx
    rdi = v2876;

    // 0x180b7a0f1: add r10, rcx
    r10 = v2942;

    // 0x180b7a101: mov rax, r9
    rax = v2894;

    // 0x180b7a11b: add rcx, rdx
    rcx = v2991;

    // 0x180b7a12d: mov r14, r11
    r14 = v2818;

    // 0x180b7a13a: mov r11, rdx
    r11 = v3037;

    // 0x180b7a196: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180b7a1af: imul rsi, rdx
    rsi = t1;

    // 0x180b7a1b7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180b7a1dd: add r14, rsi
    r14 = t2;

    // 0x180b7a23d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b7a248: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b7a254: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b7a260: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b7a26c: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b7a27b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b7a28a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b7a299: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b7a2b7: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180b7a2c6: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180b7a3d2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3171;

    // 0x180b7a408: mov r10, qword ptr [rbp - 0x68]
    r10 = v3156;

    // 0x180b7a40c: mov rsi, r10
    rsi = v3940;

    // 0x180b7a40f: xor rsi, rdx
    rsi = t3;

    // 0x180b7a412: imul rsi, rdx
    rsi = t4;

    // 0x180b7a416: mov rcx, rsi
    rcx = v3951;

    // 0x180b7a419: shr rcx, 0x3c
    rcx = t5;

    // 0x180b7a41d: mov rax, rsi
    rax = v3951;

    // 0x180b7a420: shr rax, 0x20
    rax = t6;

    // 0x180b7a424: shr rax, cl
    rax = t7;

    // 0x180b7a427: xor rax, rsi
    rax = t8;

    // 0x180b7a434: mov r9, r10
    r9 = v3940;

    // 0x180b7a437: mov r11, r10
    r11 = v3940;

    // 0x180b7a43a: xor r9, rsi
    r9 = t9;

    // 0x180b7a43d: imul r9, rsi
    r9 = t10;

    // 0x180b7a441: mov rcx, r9
    rcx = v4000;

    // 0x180b7a444: shr rcx, 0x3c
    rcx = t11;

    // 0x180b7a448: mov r10, r9
    r10 = v4000;

    // 0x180b7a44b: shr r10, 0x20
    r10 = t12;

    // 0x180b7a44f: shr r10, cl
    r10 = t13;

    // 0x180b7a452: imul rax, rdx
    rax = t14;

    // 0x180b7a456: xor r10, r9
    r10 = t15;

    // 0x180b7a459: imul r10, rsi
    r10 = t16;

    // 0x180b7a45d: xor rax, r10
    rax = t17;

    // 0x180b7a460: mov r14, r10
    r14 = v4040;

    // 0x180b7a46d: mov r10, r11
    r10 = v3991;

    // 0x180b7a470: mov rsi, r11
    rsi = v3991;

    // 0x180b7a473: xor rsi, rdx
    rsi = t18;

    // 0x180b7a476: imul rsi, rdx
    rsi = t19;

    // 0x180b7a47a: mov rcx, rsi
    rcx = v4066;

    // 0x180b7a47d: shr rcx, 0x3c
    rcx = t20;

    // 0x180b7a481: mov r9, rsi
    r9 = v4066;

    // 0x180b7a484: shr r9, 0x20
    r9 = t21;

    // 0x180b7a488: shr r9, cl
    r9 = t22;

    // 0x180b7a495: xor rcx, rax
    rcx = t23;

    // 0x180b7a498: xor r9, rsi
    r9 = t24;

    // 0x180b7a49b: imul r9, rdx
    r9 = t25;

    // 0x180b7a49f: xor r9, r14
    r9 = t26;

    // 0x180b7a4b3: xor rdx, r9
    rdx = t27;

    // 0x180b7a4b6: mov rax, r15
    rax = v3888;

    // 0x180b7a4bc: mov r15, rax
    r15 = v4144;

    // 0x180b7a4c8: or rdx, rcx
    rdx = t28;

    // 0x180b7a4cb: sete al
    rax = t29;

    // 0x180b7a4d8: mov rsi, r11
    rsi = v3991;

    // 0x180b7a4db: xor rsi, rdx
    rsi = t30;

    // 0x180b7a4de: imul rsi, rdx
    rsi = t31;

    // 0x180b7a4e2: mov rcx, rsi
    rcx = v4192;

    // 0x180b7a4e5: shr rcx, 0x3c
    rcx = t32;

    // 0x180b7a4e9: mov r9, rsi
    r9 = v4192;

    // 0x180b7a4ec: shr r9, 0x20
    r9 = t33;

    // 0x180b7a4f0: shr r9, cl
    r9 = t34;

    // 0x180b7a4f3: xor r9, rsi
    r9 = t35;

    // 0x180b7a4f6: imul r9, rdx
    r9 = t36;

    // 0x180b7a4fa: xor r9, r14
    r9 = t37;

    // 0x180b7a50f: sete cl
    rcx = t38;

    // 0x180b7a512: and ecx, eax
    rcx = t39;

    // 0x180b7a514: mov r14, rcx
    r14 = v4254;

    // 0x180b7a525: mov r9, r11
    r9 = v3991;

    // 0x180b7a528: xor r9, rdx
    r9 = t40;

    // 0x180b7a52b: imul r9, rdx
    r9 = t41;

    // 0x180b7a52f: mov rcx, r9
    rcx = v4285;

    // 0x180b7a532: shr rcx, 0x3c
    rcx = t42;

    // 0x180b7a536: mov rsi, r9
    rsi = v4285;

    // 0x180b7a539: shr rsi, 0x20
    rsi = t43;

    // 0x180b7a53d: shr rsi, cl
    rsi = t44;

    // 0x180b7a54a: xor r10, rax
    r10 = t45;

    // 0x180b7a54d: imul r10, rax
    r10 = t46;

    // 0x180b7a551: mov rcx, r10
    rcx = v4323;

    // 0x180b7a554: shr rcx, 0x3c
    rcx = t47;

    // 0x180b7a558: mov r11, r10
    r11 = v4323;

    // 0x180b7a55b: shr r11, 0x20
    r11 = t48;

    // 0x180b7a55f: shr r11, cl
    r11 = t49;

    // 0x180b7a562: xor r9d, esi
    r9 = t50;

    // 0x180b7a565: imul edx, r9d
    rdx = t51;

    // 0x180b7a569: xor r10d, r11d
    r10 = t52;

    // 0x180b7a56c: imul eax, r10d
    rax = t53;

    // 0x180b7a570: xor eax, edx
    rax = t54;

    // 0x180b7a572: mov ecx, eax
    rcx = t54;

    // 0x180b7a574: xor eax, 0x14c7be3d
    rax = t55;

    // 0x180b7a579: add eax, 0x1975d00d
    rax = t56;

    // 0x180b7a57e: and r8d, eax
    r8 = t57;

    // 0x180b7a586: mov edx, eax
    rdx = t56;

    // 0x180b7a58c: shr edx, 0x10
    rdx = t58;

    // 0x180b7a59b: imul rbx, r14
    rbx = t59;

    // 0x180b7a59f: add rbx, r15
    rbx = t60;

    // 0x180b7a5ae: xor ecx, 0xea804c22
    rcx = t61;

    // 0x180b7a5b8: lea esi, [rcx + rax]
    rsi = t61;

    // 0x180b7a5bb: add esi, 0x341f57e
    rsi = t62;

    // 0x180b7a5c1: mov edi, esi
    rdi = t62;

    // 0x180b7a5c3: lea edx, [rsi + r8]
    rdx = t63;

    // 0x180b7a5c7: and esi, r8d
    rsi = t64;

    // 0x180b7a5ca: add esi, esi
    rsi = t65;

    // 0x180b7a5cc: mov r10d, edx
    r10 = t63;

    // 0x180b7a5cf: sub edx, esi
    rdx = t66;

    // 0x180b7a5d1: lea esi, [rcx + 0x341f57e]
    rsi = t67;

    // 0x180b7a5d7: mov ebx, esi
    rbx = t67;

    // 0x180b7a5de: and ebx, ecx
    rbx = t68;

    // 0x180b7a5e0: and edi, ecx
    rdi = t69;

    // 0x180b7a5e2: and r10d, ecx
    r10 = t70;

    // 0x180b7a5e5: and edx, ecx
    rdx = t71;

    // 0x180b7a5f0: mov r15, r8
    r15 = v4493;

    // 0x180b7a5f6: mov r9d, esi
    r9 = t67;

    // 0x180b7a5f9: mov r13d, esi
    r13 = t67;

    // 0x180b7a5ff: shr r9d, 0xa
    r9 = t72;

    // 0x180b7a603: mov r11d, r9d
    r11 = t72;

    // 0x180b7a606: and r11d, r14d
    r11 = t73;

    // 0x180b7a614: seta r8b
    r8 = t74;

    // 0x180b7a622: seta bl
    rbx = t75;

    // 0x180b7a625: mov r12d, ebx
    r12 = t76;

    // 0x180b7a62b: add esi, r8d
    rsi = t77;

    // 0x180b7a62e: add r9d, esi
    r9 = t78;

    // 0x180b7a638: shr edi, 9
    rdi = t79;

    // 0x180b7a63b: lea ebx, [rdi + r9*2]
    rbx = t80;

    // 0x180b7a642: lea edi, [r9 + rcx]
    rdi = t78;

    // 0x180b7a646: and r9d, r14d
    r9 = t81;

    // 0x180b7a649: add edi, r12d
    rdi = t82;

    // 0x180b7a64c: mov r8d, edi
    r8 = t82;

    // 0x180b7a64f: and r8d, r14d
    r8 = t83;

    // 0x180b7a660: seta r12b
    r12 = t84;

    // 0x180b7a668: add ebx, r12d
    rbx = t85;

    // 0x180b7a66b: sub edi, ebx
    rdi = t86;

    // 0x180b7a66d: mov r10d, edi
    r10 = t86;

    // 0x180b7a670: shl edi, 0xa
    rdi = t87;

    // 0x180b7a673: or edi, edx
    rdi = t88;

    // 0x180b7a678: and r10d, r14d
    r10 = t89;

    // 0x180b7a682: mov rdx, r15
    rdx = v4582;

    // 0x180b7a690: mov r12d, r13d
    r12 = t67;

    // 0x180b7a693: shr r12d, 0x14
    r12 = t90;

    // 0x180b7a697: mov edi, r12d
    rdi = t90;

    // 0x180b7a69a: and edi, r14d
    rdi = t91;

    // 0x180b7a6b0: seta dil
    rdi = t92;

    // 0x180b7a6c0: sete r13b
    r13 = t93;

    // 0x180b7a6c4: mov r11d, r13d
    r11 = t94;

    // 0x180b7a6c7: and r11d, dword ptr [rbp - 0x38]
    r11 = t95;

    // 0x180b7a6cb: or r11d, edi
    r11 = t96;

    // 0x180b7a6d5: seta r10b
    r10 = t97;

    // 0x180b7a6d9: mov edi, dword ptr [rbp - 0x28]
    rdi = t98;

    // 0x180b7a6dc: add ecx, edi
    rcx = t98;

    // 0x180b7a6e7: sete r8b
    r8 = t99;

    // 0x180b7a6eb: add r11d, r14d
    r11 = t96;

    // 0x180b7a6ee: add r12d, r11d
    r12 = t100;

    // 0x180b7a6f6: shr r9d, 9
    r9 = t101;

    // 0x180b7a6fa: lea edx, [r9 + r12*2]
    rdx = t102;

    // 0x180b7a700: mov esi, r8d
    rsi = t103;

    // 0x180b7a703: and esi, edi
    rsi = t104;

    // 0x180b7a705: or esi, r10d
    rsi = t105;

    // 0x180b7a708: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4858;

    // 0x180b7a70c: lea r14d, [r12 + rcx]
    r14 = t100;

    // 0x180b7a710: mov ecx, r12d
    rcx = t100;

    // 0x180b7a719: and ecx, r9d
    rcx = t106;

    // 0x180b7a71c: add r14d, esi
    r14 = t107;

    // 0x180b7a71f: mov edi, r14d
    rdi = t107;

    // 0x180b7a722: and edi, r9d
    rdi = t108;

    // 0x180b7a730: mov r9d, dword ptr [rbp - 0xc4]
    r9 = t83;

    // 0x180b7a73c: seta r15b
    r15 = t109;

    // 0x180b7a749: sete r9b
    r9 = t110;

    // 0x180b7a74d: mov ebx, r9d
    rbx = t111;

    // 0x180b7a750: and ebx, dword ptr [rbp - 0x10]
    rbx = t112;

    // 0x180b7a753: or ebx, r15d
    rbx = t113;

    // 0x180b7a756: add ebx, edx
    rbx = t113;

    // 0x180b7a758: mov edx, dword ptr [rbp - 8]
    rdx = t88;

    // 0x180b7a761: and edx, r12d
    rdx = t114;

    // 0x180b7a764: sub r14d, ebx
    r14 = t115;

    // 0x180b7a767: and edi, r14d
    rdi = t116;

    // 0x180b7a76d: shl r14d, 0x14
    r14 = t117;

    // 0x180b7a771: or edx, r14d
    rdx = t118;

    // 0x180b7a777: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4582;

    // 0x180b7a782: mov r12d, dword ptr [rbp - 0x78]
    r12 = t67;

    // 0x180b7a786: shr r12d, 0x1e
    r12 = t119;

    // 0x180b7a791: seta dl
    rdx = t120;

    // 0x180b7a794: and r8b, byte ptr [rbp - 0x28]
    r8 = t121;

    // 0x180b7a798: or r10b, r8b
    r10 = t122;

    // 0x180b7a79b: add esi, dword ptr [rbp - 0x58]
    rsi = t105;

    // 0x180b7a7a4: sete sil
    rsi = t123;

    // 0x180b7a7a8: and sil, r10b
    rsi = t124;

    // 0x180b7a7ab: or sil, dl
    rsi = t125;

    // 0x180b7a7b5: seta dil
    rdi = t126;

    // 0x180b7a7b9: and r13b, byte ptr [rbp - 0x38]
    r13 = t127;

    // 0x180b7a7bd: mov r8d, dword ptr [rbp - 0x80]
    r8 = t128;

    // 0x180b7a7c1: or r8b, r13b
    r8 = t129;

    // 0x180b7a7cb: sete dl
    rdx = t130;

    // 0x180b7a7ce: and dl, r8b
    rdx = t131;

    // 0x180b7a7d1: add al, r12b
    rax = t132;

    // 0x180b7a7d4: or dl, dil
    rdx = t133;

    // 0x180b7a7d7: shr ecx, 9
    rcx = t134;

    // 0x180b7a7da: lea edi, [rax + rdx]
    rdi = t135;

    // 0x180b7a7dd: add dil, dil
    rdi = t136;

    // 0x180b7a7e0: or cl, dil
    rcx = t137;

    // 0x180b7a7e3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4582;

    // 0x180b7a7ea: and cl, dil
    rcx = t138;

    // 0x180b7a7ed: mov edi, dword ptr [rbp - 0x1c]
    rdi = t116;

    // 0x180b7a7f4: seta dil
    rdi = t139;

    // 0x180b7a7f8: and r9b, byte ptr [rbp - 0x10]
    r9 = t140;

    // 0x180b7a7fc: or r15b, r9b
    r15 = t141;

    // 0x180b7a805: sete bl
    rbx = t142;

    // 0x180b7a808: and bl, r15b
    rbx = t143;

    // 0x180b7a80b: or bl, dil
    rbx = t144;

    // 0x180b7a80e: add bl, cl
    rbx = t144;

    // 0x180b7a810: add al, r14b
    rax = t132;

    // 0x180b7a813: add al, dl
    rax = t145;

    // 0x180b7a815: mov ecx, dword ptr [rbp - 8]
    rcx = t118;

    // 0x180b7a81d: and ecx, edx
    rcx = t146;

    // 0x180b7a81f: add al, sil
    rax = t147;

    // 0x180b7a822: sub al, bl
    rax = t148;

    // 0x180b7a824: movzx eax, al
    rax = t149;

    // 0x180b7a827: shl eax, 0x1e
    rax = t150;

    // 0x180b7a82a: or ecx, eax
    rcx = t151;

    // 0x180b7a839: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2818;

    // 0x180b7a843: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x180b7a84a: mov rcx, rdx
    rcx = v5565;

    // 0x180b7a881: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2884;

    // 0x180b7a88e: mov r8, qword ptr [rbp - 0x60]
    r8 = v4254;

    // 0x180b7a892: imul rax, r8
    rax = t152;

    // 0x180b7a899: add rcx, rax
    rcx = t153;

    // 0x180b7a89c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2876;

    // 0x180b7a8a3: mov rax, rsi
    rax = v5618;

    // 0x180b7a8aa: sub rcx, rax
    rcx = v5648;

    // 0x180b7a8b0: add rdi, rax
    rdi = v5672;

    // 0x180b7a8b3: mov r15, qword ptr [rbp - 0x48]
    r15 = v3037;

    // 0x180b7a8bb: add rdi, rcx
    rdi = v5680;

    // 0x180b7a8e0: imul rcx, r8
    rcx = t154;

    // 0x180b7a8e4: add rcx, qword ptr [rbp - 0x90]
    rcx = t155;

    // 0x180b7a8eb: mov rbx, rcx
    rbx = v5744;

    // 0x180b7a8f8: mov r14, qword ptr [rbp - 0x40]
    r14 = v3522;

    // 0x180b7a8fc: mov rsi, r14
    rsi = v5756;

    // 0x180b7a8ff: xor rsi, rax
    rsi = v5754;

    // 0x180b7a906: mov rcx, rsi
    rcx = v5767;

    // 0x180b7a90d: mov rdx, rsi
    rdx = v5767;

    // 0x180b7a924: mov r8, r14
    r8 = v5756;

    // 0x180b7a927: xor r8, rdi
    r8 = v5803;

    // 0x180b7a92e: mov rcx, r8
    rcx = v5814;

    // 0x180b7a935: mov rsi, r8
    rsi = v5814;

    // 0x180b7a957: mov r8, r14
    r8 = v5756;

    // 0x180b7a95a: xor r8, rdi
    r8 = v5865;

    // 0x180b7a961: mov rcx, r8
    rcx = v5876;

    // 0x180b7a968: mov r9, r8
    r9 = v5876;

    // 0x180b7a9a0: mov r8, r14
    r8 = v5756;

    // 0x180b7a9a3: xor r8, rsi
    r8 = v5942;

    // 0x180b7a9aa: mov rcx, r8
    rcx = v5953;

    // 0x180b7a9b1: mov r9, r8
    r9 = v5953;

    // 0x180b7a9f0: mov r8, r14
    r8 = v5756;

    // 0x180b7a9f3: xor r8, rdi
    r8 = v6040;

    // 0x180b7a9fa: mov rcx, r8
    rcx = v6051;

    // 0x180b7aa01: mov r9, r8
    r9 = v6051;

    // 0x180b7aa27: mov r9, rdx
    r9 = v6115;

    // 0x180b7aa34: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3390;

    // 0x180b7aa3b: mov r8, rbx
    r8 = v6121;

    // 0x180b7aa3e: xor r8, rdi
    r8 = t156;

    // 0x180b7aa41: imul r8, rdi
    r8 = t157;

    // 0x180b7aa45: mov rcx, r8
    rcx = v6132;

    // 0x180b7aa48: shr rcx, 0x3c
    rcx = t158;

    // 0x180b7aa4c: mov rdx, r8
    rdx = v6132;

    // 0x180b7aa4f: shr rdx, 0x20
    rdx = t159;

    // 0x180b7aa53: shr rdx, cl
    rdx = t160;

    // 0x180b7aa59: mov r14, r9
    r14 = v6161;

    // 0x180b7aa60: xor rdx, r8
    rdx = t161;

    // 0x180b7aa63: imul rdx, rdi
    rdx = t162;

    // 0x180b7aa71: mov r8, rbx
    r8 = v6121;

    // 0x180b7aa74: xor r8, rdi
    r8 = t163;

    // 0x180b7aa77: imul r8, rdi
    r8 = t164;

    // 0x180b7aa7b: mov rcx, r8
    rcx = v6203;

    // 0x180b7aa7e: shr rcx, 0x3c
    rcx = t165;

    // 0x180b7aa82: mov rsi, r8
    rsi = v6203;

    // 0x180b7aa85: shr rsi, 0x20
    rsi = t166;

    // 0x180b7aa89: shr rsi, cl
    rsi = t167;

    // 0x180b7aa8c: xor rsi, r8
    rsi = t168;

    // 0x180b7aa8f: imul rsi, rdi
    rsi = t169;

    // 0x180b7aa93: xor rsi, rdx
    rsi = t170;

    // 0x180b7aaa0: mov r8, rbx
    r8 = v6121;

    // 0x180b7aaa3: xor r8, rdi
    r8 = t171;

    // 0x180b7aaa6: imul r8, rdi
    r8 = t172;

    // 0x180b7aaaa: mov rcx, r8
    rcx = v6261;

    // 0x180b7aaad: shr rcx, 0x3c
    rcx = t173;

    // 0x180b7aab1: mov r9, r8
    r9 = v6261;

    // 0x180b7aab4: shr r9, 0x20
    r9 = t174;

    // 0x180b7aab8: shr r9, cl
    r9 = t175;

    // 0x180b7aac5: xor rcx, rsi
    rcx = t176;

    // 0x180b7aac8: xor r9, r8
    r9 = t177;

    // 0x180b7aacb: imul r9, rdi
    r9 = t178;

    // 0x180b7aacf: xor r9, rdx
    r9 = t179;

    // 0x180b7aadc: xor rsi, r9
    rsi = t180;

    // 0x180b7aadf: or rsi, rcx
    rsi = t181;

    // 0x180b7aaec: mov r8, rbx
    r8 = v6121;

    // 0x180b7aaef: xor r8, rdi
    r8 = t182;

    // 0x180b7aaf2: imul r8, rdi
    r8 = t183;

    // 0x180b7aaf6: mov rcx, r8
    rcx = v6344;

    // 0x180b7aaf9: shr rcx, 0x3c
    rcx = t184;

    // 0x180b7aafd: mov r9, r8
    r9 = v6344;

    // 0x180b7ab00: shr r9, 0x20
    r9 = t185;

    // 0x180b7ab04: shr r9, cl
    r9 = t186;

    // 0x180b7ab07: xor r9, r8
    r9 = t187;

    // 0x180b7ab0a: imul r9, rdi
    r9 = t188;

    // 0x180b7ab0e: xor r9, rdx
    r9 = t189;

    // 0x180b7ab1b: xor rcx, r9
    rcx = t190;

    // 0x180b7ab33: mov r8, r11
    r8 = v5656;

    // 0x180b7ab47: sub rdi, rax
    rdi = v6439;

    // 0x180b7ab4e: or rcx, rsi
    rcx = t191;

    // 0x180b7ab56: sete cl
    rcx = t192;

    // 0x180b7ab5c: mov r11, rcx
    r11 = v6464;

    // 0x180b7ab6d: mov r8, rbx
    r8 = v6121;

    // 0x180b7ab70: xor r8, rsi
    r8 = t193;

    // 0x180b7ab73: imul r8, rsi
    r8 = t194;

    // 0x180b7ab77: mov rcx, r8
    rcx = v6495;

    // 0x180b7ab7a: shr rcx, 0x3c
    rcx = t195;

    // 0x180b7ab7e: mov r9, r8
    r9 = v6495;

    // 0x180b7ab81: shr r9, 0x20
    r9 = t196;

    // 0x180b7ab85: shr r9, cl
    r9 = t197;

    // 0x180b7ab88: xor r9, r8
    r9 = t198;

    // 0x180b7ab8b: imul r9, rsi
    r9 = t199;

    // 0x180b7ab8f: xor r9, rdx
    r9 = t200;

    // 0x180b7ab96: add rdi, rax
    rdi = v6400;

    // 0x180b7ab99: mov rax, r9
    rax = v6535;

    // 0x180b7ab9c: sub rax, rdi
    rax = v6561;

    // 0x180b7aba9: add r13, rax
    r13 = t201;

    // 0x180b7abd8: add r13, rdi
    r13 = v6553;

    // 0x180b7abe5: mov r8, rbx
    r8 = v6121;

    // 0x180b7abe8: xor r8, rdi
    r8 = t202;

    // 0x180b7abeb: imul r8, rdi
    r8 = t203;

    // 0x180b7abef: mov rcx, r8
    rcx = v6653;

    // 0x180b7abf2: shr rcx, 0x3c
    rcx = t204;

    // 0x180b7abf6: mov rax, r8
    rax = v6653;

    // 0x180b7abf9: shr rax, 0x20
    rax = t205;

    // 0x180b7abfd: shr rax, cl
    rax = t206;

    // 0x180b7ac00: xor rax, r8
    rax = t207;

    // 0x180b7ac0d: mov r9, rbx
    r9 = v6121;

    // 0x180b7ac10: xor r9, r8
    r9 = t208;

    // 0x180b7ac13: imul r9, r8
    r9 = t209;

    // 0x180b7ac17: mov rcx, r9
    rcx = v6700;

    // 0x180b7ac1a: shr rcx, 0x3c
    rcx = t210;

    // 0x180b7ac1e: mov r10, r9
    r10 = v6700;

    // 0x180b7ac21: shr r10, 0x20
    r10 = t211;

    // 0x180b7ac25: shr r10, cl
    r10 = t212;

    // 0x180b7ac28: imul rax, rdi
    rax = t213;

    // 0x180b7ac2c: xor r10, r9
    r10 = t214;

    // 0x180b7ac2f: imul r10, r8
    r10 = t215;

    // 0x180b7ac33: xor rax, r10
    rax = t216;

    // 0x180b7ac40: mov r8, rbx
    r8 = v6121;

    // 0x180b7ac43: xor r8, rdi
    r8 = t217;

    // 0x180b7ac46: imul r8, rdi
    r8 = t218;

    // 0x180b7ac4a: mov rcx, r8
    rcx = v6762;

    // 0x180b7ac4d: shr rcx, 0x3c
    rcx = t219;

    // 0x180b7ac51: mov r9, r8
    r9 = v6762;

    // 0x180b7ac54: shr r9, 0x20
    r9 = t220;

    // 0x180b7ac58: shr r9, cl
    r9 = t221;

    // 0x180b7ac65: xor rcx, rax
    rcx = t222;

    // 0x180b7ac68: xor r9, r8
    r9 = t223;

    // 0x180b7ac6b: imul r9, rdi
    r9 = t224;

    // 0x180b7ac6f: xor r9, r10
    r9 = t225;

    // 0x180b7ac7c: xor rdi, r9
    rdi = t226;

    // 0x180b7ac7f: or rdi, rcx
    rdi = t227;

    // 0x180b7ac8c: mov r8, rbx
    r8 = v6121;

    // 0x180b7ac8f: xor r8, rax
    r8 = t228;

    // 0x180b7ac92: imul r8, rax
    r8 = t229;

    // 0x180b7ac96: mov rcx, r8
    rcx = v6845;

    // 0x180b7ac99: shr rcx, 0x3c
    rcx = t230;

    // 0x180b7ac9d: mov r9, r8
    r9 = v6845;

    // 0x180b7aca0: shr r9, 0x20
    r9 = t231;

    // 0x180b7aca4: shr r9, cl
    r9 = t232;

    // 0x180b7aca7: xor r9, r8
    r9 = t233;

    // 0x180b7acaa: imul r9, rax
    r9 = t234;

    // 0x180b7acae: xor r9, r10
    r9 = t235;

    // 0x180b7acbb: xor rcx, r9
    rcx = t236;

    // 0x180b7acd4: sub rax, r13
    rax = v6923;

    // 0x180b7acdb: or rcx, rdi
    rcx = t237;

    // 0x180b7ace4: sete r14b
    r14 = t238;

    // 0x180b7acf5: mov rdi, rbx
    rdi = v6121;

    // 0x180b7acf8: xor rdi, rdx
    rdi = t239;

    // 0x180b7acfb: imul rdi, rdx
    rdi = t240;

    // 0x180b7acff: mov rcx, rdi
    rcx = v6966;

    // 0x180b7ad02: shr rcx, 0x3c
    rcx = t241;

    // 0x180b7ad06: mov r8, rdi
    r8 = v6966;

    // 0x180b7ad09: shr r8, 0x20
    r8 = t242;

    // 0x180b7ad0d: shr r8, cl
    r8 = t243;

    // 0x180b7ad10: xor r8, rdi
    r8 = t244;

    // 0x180b7ad13: imul r8, rdx
    r8 = t245;

    // 0x180b7ad17: xor r8, r10
    r8 = t246;

    // 0x180b7ad21: mov rcx, r8
    rcx = v7006;

    // 0x180b7ad24: sub rcx, r13
    rcx = v7024;

    // 0x180b7ad27: sub rcx, rax
    rcx = v7026;

    // 0x180b7ad34: add r11, rcx
    r11 = t247;

    // 0x180b7ad41: mov r15, qword ptr [rbp - 0x70]
    r15 = v3054;

    // 0x180b7ad45: mov rdx, r15
    rdx = v7054;

    // 0x180b7ad48: xor rdx, r8
    rdx = v7052;

    // 0x180b7ad4f: mov rcx, rdx
    rcx = v7065;

    // 0x180b7ad56: mov rdi, rdx
    rdi = v7065;

    // 0x180b7ad6d: mov r10, r15
    r10 = v7054;

    // 0x180b7ad70: xor r10, r9
    r10 = v7101;

    // 0x180b7ad77: mov rcx, r10
    rcx = v7112;

    // 0x180b7ad7e: mov rdx, r10
    rdx = v7112;

    // 0x180b7ada0: mov r9, r15
    r9 = v7054;

    // 0x180b7ada3: xor r9, r8
    r9 = v7163;

    // 0x180b7adaa: mov rcx, r9
    rcx = v7174;

    // 0x180b7adb1: mov r10, r9
    r10 = v7174;

    // 0x180b7adec: mov r10, r15
    r10 = v7054;

    // 0x180b7adef: xor r10, r8
    r10 = v7246;

    // 0x180b7adf6: mov rcx, r10
    rcx = v7257;

    // 0x180b7adfd: mov r9, r10
    r9 = v7257;

    // 0x180b7ae1e: mov r15, r14
    r15 = v6948;

    // 0x180b7ae25: mov r9, qword ptr [rbp - 0x48]
    r9 = v3037;

    // 0x180b7ae2c: mov r14, r12
    r14 = v5556;

    // 0x180b7ae36: add rsi, r13
    rsi = v6634;

    // 0x180b7ae43: sub rdx, rsi
    rdx = v7342;

    // 0x180b7ae59: or ecx, dword ptr [rbp - 0x60]
    rcx = t39;

    // 0x180b7ae5c: mov r12, rcx
    r12 = v7369;

    // 0x180b7ae69: mov r10, qword ptr [rbp - 0x68]
    r10 = v3156;

    // 0x180b7ae6d: xor r10, rdi
    r10 = t248;

    // 0x180b7ae70: imul r10, rdi
    r10 = t249;

    // 0x180b7ae74: mov rcx, r10
    rcx = v7389;

    // 0x180b7ae77: shr rcx, 0x3c
    rcx = t250;

    // 0x180b7ae7b: mov r8, r10
    r8 = v7389;

    // 0x180b7ae7e: shr r8, 0x20
    r8 = t251;

    // 0x180b7ae82: shr r8, cl
    r8 = t252;

    // 0x180b7ae88: xor r8, r10
    r8 = t253;

    // 0x180b7ae8b: imul r8, rdi
    r8 = t254;

    // 0x180b7ae8f: xor r8, qword ptr [rbp - 0x100]
    r8 = t255;

    // 0x180b7ae96: sub r8, r13
    r8 = v7436;

    // 0x180b7ae99: sub r8, rax
    r8 = v7443;

    // 0x180b7ae9c: sub r8, r11
    r8 = v7451;

    // 0x180b7ae9f: sub r8, rdx
    r8 = v7459;

    // 0x180b7aeac: add rax, r8
    rax = t256;

    // 0x180b7aeaf: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3377;

    // 0x180b7aeb6: add rsi, rdx
    rsi = v7485;

    // 0x180b7aebd: mov r8, r12
    r8 = v7418;

    // 0x180b7aec4: add rsi, rax
    rsi = v7493;

    // 0x180b7aecb: mov rax, rbx
    rax = v7352;

    // 0x180b7aed5: mov r9, qword ptr [rbp - 0x30]
    r9 = v6910;

    // 0x180b7aed9: or rax, r9
    rax = v7550;

    // 0x180b7aedc: mov rsi, r15
    rsi = v7313;

    // 0x180b7aee3: mov r12, qword ptr [rbp - 0x38]
    r12 = v6464;

    // 0x180b7aee7: or rsi, r12
    rsi = v7572;

    // 0x180b7aeea: or rsi, rax
    rsi = v7552;

    // 0x180b7aef1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3403;

    // 0x180b7aef8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3468;

    // 0x180b7aeff: sub rdx, rcx
    rdx = t257;

    // 0x180b7af02: mov rax, rsi
    rax = v7581;

    // 0x180b7af05: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6421;

    // 0x180b7af09: or rax, rdi
    rax = v7613;

    // 0x180b7af0c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6161;

    // 0x180b7af10: or rax, rsi
    rax = v7622;

    // 0x180b7af28: sub rax, rcx
    rax = t258;

    // 0x180b7af2b: add rcx, rdx
    rcx = v7601;

    // 0x180b7af2e: sub rax, rdx
    rax = v7655;

    // 0x180b7af3b: add rdx, rax
    rdx = t259;

    // 0x180b7af42: add rdx, rcx
    rdx = v7663;

    // 0x180b7af4c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3416;

    // 0x180b7af53: mov rax, qword ptr [rbp - 0x40]
    rax = v3522;

    // 0x180b7af57: sub r10, rax
    r10 = v7712;

    // 0x180b7af5a: mov r14, rsi
    r14 = v7622;

    // 0x180b7af61: add rax, r14
    rax = v7726;

    // 0x180b7af6b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3429;

    // 0x180b7af72: sub rsi, rax
    rsi = v7749;

    // 0x180b7af75: mov r11, rsi
    r11 = v7751;

    // 0x180b7af7c: sub r10, r14
    r10 = v7716;

    // 0x180b7af7f: sub r10, r11
    r10 = v7765;

    // 0x180b7af82: mov r8, r10
    r8 = v7773;

    // 0x180b7af89: sub rsi, r11
    rsi = v7751;

    // 0x180b7af8c: sub rsi, r8
    rsi = v7787;

    // 0x180b7af93: sub r10, r8
    r10 = v7773;

    // 0x180b7af96: sub r10, rsi
    r10 = v7807;

    // 0x180b7af99: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3390;

    // 0x180b7afa0: mov eax, r9d
    rax = t260;

    // 0x180b7afa3: and eax, 0x44bed887
    rax = t261;

    // 0x180b7afa8: add rax, rax
    rax = t262;

    // 0x180b7afb0: lea rdi, [r9 + rcx]
    rdi = t263;

    // 0x180b7afbe: and rdi, rcx
    rdi = t264;

    // 0x180b7afc1: neg rax
    rax = t265;

    // 0x180b7afc4: add rax, r9
    rax = t266;

    // 0x180b7afc7: add rax, 0x44bed887
    rax = t267;

    // 0x180b7afcd: and rax, rcx
    rax = t268;

    // 0x180b7afd0: or r15, rbx
    r15 = v7352;

    // 0x180b7afdb: mov rbx, r9
    rbx = v7823;

    // 0x180b7afde: shr rbx, 0x21
    rbx = t269;

    // 0x180b7afe2: mov rcx, r9
    rcx = v7823;

    // 0x180b7afe5: shr rcx, 0x20
    rcx = t270;

    // 0x180b7afe9: and ecx, 0x5939624a
    rcx = t271;

    // 0x180b7aff4: seta dl
    rdx = t272;

    // 0x180b7affe: mov r13, qword ptr [rbp - 0x108]
    r13 = v4470;

    // 0x180b7b005: mov r12d, dword ptr [rbp - 8]
    r12 = t151;

    // 0x180b7b00e: or edx, ecx
    rdx = t273;

    // 0x180b7b022: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5694;

    // 0x180b7b02a: mov ecx, ebx
    rcx = t274;

    // 0x180b7b02c: adc ecx, 0
    rcx = t275;

    // 0x180b7b02f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6009;

    // 0x180b7b03a: sub ecx, edx
    rcx = t276;

    // 0x180b7b03c: sub rax, qword ptr [rbp - 0xb0]
    rax = v7881;

    // 0x180b7b043: add ecx, 0x6c9cb125
    rcx = t277;

    // 0x180b7b049: shl rcx, 0x21
    rcx = t278;

    // 0x180b7b04d: add rax, rcx
    rax = t279;

    // 0x180b7b050: sub rax, r11
    rax = v8048;

    // 0x180b7b053: add r11, qword ptr [rbp - 0x40]
    r11 = v3522;

    // 0x180b7b057: add r11, r14
    r11 = v7726;

    // 0x180b7b05a: sub rax, rsi
    rax = v8056;

    // 0x180b7b05d: sub rax, r8
    rax = v8080;

    // 0x180b7b060: add r11, r8
    r11 = v7783;

    // 0x180b7b063: add r11, rsi
    r11 = v7803;

    // 0x180b7b066: sub rax, r10
    rax = v8088;

    // 0x180b7b069: add r11, r10
    r11 = v7906;

    // 0x180b7b06c: mov r8, qword ptr [rbp - 0x78]
    r8 = v7418;

    // 0x180b7b074: add r11, rax
    r11 = v8130;

    // 0x180b7b077: mov ecx, r9d
    rcx = t280;

    // 0x180b7b07a: and ecx, 0xda95ede4
    rcx = t281;

    // 0x180b7b080: add rcx, rcx
    rcx = t282;

    // 0x180b7b088: add rax, r9
    rax = t283;

    // 0x180b7b08b: mov rdx, rax
    rdx = v8163;

    // 0x180b7b08e: sub rax, rcx
    rax = t284;

    // 0x180b7b09b: mov rsi, r9
    rsi = v7823;

    // 0x180b7b09e: and rsi, rcx
    rsi = t285;

    // 0x180b7b0a1: and rdx, rcx
    rdx = t286;

    // 0x180b7b0a4: and rax, rcx
    rax = t287;

    // 0x180b7b0a7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3141;

    // 0x180b7b0ae: sub rcx, r13
    rcx = v8206;

    // 0x180b7b0bc: mov r14, qword ptr [rbp - 0x10]
    r14 = v6161;

    // 0x180b7b0c4: shr r9, 0x22
    r9 = t288;

    // 0x180b7b0c8: and ebx, 0x3fc330ae
    rbx = t289;

    // 0x180b7b0d3: seta cl
    rcx = t290;

    // 0x180b7b0d6: or ecx, ebx
    rcx = t291;

    // 0x180b7b0e5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7518;

    // 0x180b7b0f5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x180b7b0ff: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7693;

    // 0x180b7b10e: adc r9d, 0
    r9 = t292;

    // 0x180b7b112: sub r9d, ecx
    r9 = t293;

    // 0x180b7b115: add r9d, 0x1fe19857
    r9 = t294;

    // 0x180b7b11c: shl r9, 0x22
    r9 = t295;

    // 0x180b7b120: or r9, rax
    r9 = t296;

    // 0x180b7b12d: mov rcx, rax
    rcx = v8387;

    // 0x180b7b134: or r10, qword ptr [rbp - 0x68]
    r10 = v7888;

    // 0x180b7b138: mov rax, qword ptr [rbp - 0x118]
    rax = v3442;

    // 0x180b7b13f: mov rdx, rax
    rdx = v8407;

    // 0x180b7b142: sub rax, r9
    rax = t297;

    // 0x180b7b145: mov rsi, qword ptr [rbp - 0x168]
    rsi = v2846;

    // 0x180b7b153: mov r12, qword ptr [rbp - 0x30]
    r12 = v6910;

    // 0x180b7b157: or rsi, r12
    rsi = v8419;

    // 0x180b7b15a: mov r15, qword ptr [rbp - 0x38]
    r15 = v6464;

    // 0x180b7b15e: or rsi, r15
    rsi = v8441;

    // 0x180b7b161: or rsi, r10
    rsi = v8450;

    // 0x180b7b164: mov rcx, r8
    rcx = v8128;

    // 0x180b7b167: or rsi, r8
    rsi = v8457;

    // 0x180b7b16a: imul rsi, rax
    rsi = v8411;

    // 0x180b7b16e: add rsi, r9
    rsi = t298;

    // 0x180b7b171: mov rdi, r9
    rdi = v8380;

    // 0x180b7b178: sub rdi, r8
    rdi = v8485;

    // 0x180b7b180: add r14, rdi
    r14 = v8497;

    // 0x180b7b183: mov rax, qword ptr [rbp - 0xc0]
    rax = v8208;

    // 0x180b7b18a: sub rax, r14
    rax = v8509;

    // 0x180b7b18d: mov r9, rax
    r9 = v8511;

    // 0x180b7b194: sub rdx, r8
    rdx = v8409;

    // 0x180b7b197: sub rdx, rdi
    rdx = v8525;

    // 0x180b7b19a: sub rdx, r9
    rdx = v8533;

    // 0x180b7b1a5: sub rax, r11
    rax = v8511;

    // 0x180b7b1a8: mov rbx, rax
    rbx = v8555;

    // 0x180b7b1ab: mov r13, qword ptr [rbp - 0x80]
    r13 = v7313;

    // 0x180b7b1b3: sub rax, rbx
    rax = v8555;

    // 0x180b7b1c0: add r14, rax
    r14 = t299;

    // 0x180b7b1d4: sub rax, r8
    rax = v8591;

    // 0x180b7b1d7: sub rax, rdi
    rax = v8598;

    // 0x180b7b1da: sub rax, r9
    rax = v8606;

    // 0x180b7b1dd: sub rax, rdx
    rax = v8614;

    // 0x180b7b1e0: mov r9, qword ptr [rbp - 0x88]
    r9 = v7352;

    // 0x180b7b1eb: sub rax, rbx
    rax = v8622;

    // 0x180b7b1ee: sub rax, r14
    rax = v8636;

    // 0x180b7b1fe: add rdi, r8
    rdi = v8487;

    // 0x180b7b201: add rdi, r11
    rdi = v8553;

    // 0x180b7b204: add rdi, rbx
    rdi = v8567;

    // 0x180b7b207: add rdi, r14
    rdi = v8632;

    // 0x180b7b20a: mov r11, rcx
    r11 = v8464;

    // 0x180b7b211: add rdi, rdx
    rdi = v8696;

    // 0x180b7b214: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x180b7b222: mov rax, qword ptr [rbp - 0xe8]
    rax = v3429;

    // 0x180b7b229: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3641;

    // 0x180b7b230: sub rax, rdx
    rax = v8721;

    // 0x180b7b233: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7624;

    // 0x180b7b237: or rdi, rcx
    rdi = v8464;

    // 0x180b7b23e: add rdi, rdx
    rdi = v8723;

    // 0x180b7b24f: mov rax, qword ptr [rbp - 0x158]
    rax = v3186;

    // 0x180b7b256: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3455;

    // 0x180b7b25d: sub rax, rdx
    rax = t300;

    // 0x180b7b260: add rax, qword ptr [rbp - 0x150]
    rax = t301;

    // 0x180b7b26b: add rax, rdx
    rax = v8778;

    // 0x180b7b27f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3481;

    // 0x180b7b28e: add rax, rdx
    rax = v8821;

    // 0x180b7b298: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6602;

    // 0x180b7b29c: or rsi, r10
    rsi = v8850;

    // 0x180b7b29f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2805;

    // 0x180b7b2a8: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3494;

    // 0x180b7b2af: sub rcx, rax
    rcx = v8863;

    // 0x180b7b2b2: or rsi, r11
    rsi = v8852;

    // 0x180b7b2b5: imul rsi, rcx
    rsi = v8865;

    // 0x180b7b2b9: add rsi, rax
    rsi = v8880;

    // 0x180b7b2c3: mov r10, r8
    r10 = v8708;

    // 0x180b7b2d8: sub rcx, rdx
    rcx = v8907;

    // 0x180b7b2df: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7988;

    // 0x180b7b2e3: sub rsi, rdx
    rsi = v8923;

    // 0x180b7b2e6: add rdx, rcx
    rdx = v8919;

    // 0x180b7b2e9: sub rsi, rcx
    rsi = v8925;

    // 0x180b7b2f0: add rsi, rdx
    rsi = v8933;

    // 0x180b7b2fe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6161;

    // 0x180b7b304: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7581;

    // 0x180b7b308: or rdx, r11
    rdx = v8694;

    // 0x180b7b30b: or rdx, rcx
    rdx = v8976;

    // 0x180b7b30e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3507;

    // 0x180b7b315: sub rcx, rax
    rcx = v8999;

    // 0x180b7b31c: add rdx, rax
    rdx = v8861;

    // 0x180b7b326: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6535;

    // 0x180b7b32a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7006;

    // 0x180b7b331: sub rdx, rcx
    rdx = t302;

    // 0x180b7b33e: add rax, rdx
    rax = t303;

    // 0x180b7b345: add rax, rcx
    rax = v9032;

    // 0x180b7b352: sub rcx, rax
    rcx = t304;

    // 0x180b7b355: add rax, qword ptr [rbp - 0xf0]
    rax = t305;

    // 0x180b7b366: add rdx, rax
    rdx = t306;

    // 0x180b7b36d: add rdx, rcx
    rdx = v9086;

    // 0x180b7b39d: add rcx, rdx
    rcx = v9129;

    // 0x180b7b3a5: sub rdx, rcx
    rdx = v9125;

    // 0x180b7b3b2: lea rsi, [rdx + r14]
    rsi = v9151;

    // 0x180b7b3ba: sub rdx, rsi
    rdx = v9143;

    // 0x180b7b3c7: add rdi, rdx
    rdi = v9167;

    // 0x180b7b3ce: sub rdx, rdi
    rdx = v9159;

    // 0x180b7b3db: add r8, rdx
    r8 = v9189;

    // 0x180b7b3e2: sub rdx, r8
    rdx = v9181;

    // 0x180b7b3e5: add r14, rdx
    r14 = v9151;

    // 0x180b7b3ec: sub rdx, r14
    rdx = v9203;

    // 0x180b7b3f9: add r9, rdx
    r9 = v9231;

    // 0x180b7b400: add rax, qword ptr [rbp - 0xd8]
    rax = v2792;

    // 0x180b7b407: add rax, rcx
    rax = v9245;

    // 0x180b7b40a: add rax, rsi
    rax = v9253;

    // 0x180b7b40d: add rax, rdi
    rax = v9261;

    // 0x180b7b410: add rax, r8
    rax = v9269;

    // 0x180b7b413: add rax, r14
    rax = v9277;

    // 0x180b7b416: add rax, r9
    rax = v9285;

    // 0x180b7b42a: mov r12, r10
    r12 = v8903;

    // 0x180b7b434: pop rbp
    rbp = v2057;

    // 0x1803fce7b: mov rsp, r12
    rsp = v9319;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8322;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8134;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8700;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8746;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8477;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8800;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8831;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8884;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8953;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9013;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v9363;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9361;

    // 0x18000fb89: mov rdx, r8
    rdx = v9353;

    // 0x18000fb8c: imul rdx, rax
    rdx = t307;

    // 0x18000fb90: mov r10, rdx
    r10 = v9469;

    // 0x18000fb93: shr r10, 0x20
    r10 = t308;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9469;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t309;

    // 0x18000fb9e: shr r10, cl
    r10 = t310;

    // 0x18000fba1: xor r10, rdx
    r10 = t311;

    // 0x18000fba4: imul r10, rax
    r10 = t312;

    // 0x18000fba8: xor r10, r8
    r10 = t313;

    // 0x18000fbb5: imul rax, r10
    rax = t314;

    // 0x18000fbc3: xor rcx, rax
    rcx = t315;

    // 0x18000fbd0: imul rax, r10
    rax = t316;

    // 0x18000fbde: xor r8, rax
    r8 = t317;

    // 0x18000fbeb: imul rax, r10
    rax = t318;

    // 0x18000fbf9: xor rsi, rax
    rsi = t319;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9524;

    // 0x18000fc04: mov rax, r10
    rax = v9561;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee7f = t327;
    *(uint8_t*)0x7fff001fee7e = t328;
    *(uint8_t*)0x7fff001fee7d = t329;
    *(uint8_t*)0x7fff001fee7c = t330;
    *(uint8_t*)0x7fff001fee7b = t331;
    *(uint8_t*)0x7fff001fee7a = t332;
    *(uint8_t*)0x7fff001fee79 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001feebf = t341;
    *(uint8_t*)0x7fff001feebe = t342;
    *(uint8_t*)0x7fff001feebd = t343;
    *(uint8_t*)0x7fff001feebc = t344;
    *(uint8_t*)0x7fff001feebb = t345;
    *(uint8_t*)0x7fff001feeba = t346;
    *(uint8_t*)0x7fff001feeb9 = t347;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t348;
    *(uint8_t*)0x7fff001feec6 = t349;
    *(uint8_t*)0x7fff001feec5 = t350;
    *(uint8_t*)0x7fff001feec4 = t351;
    *(uint8_t*)0x7fff001feec3 = t352;
    *(uint8_t*)0x7fff001feec2 = t353;
    *(uint8_t*)0x7fff001feec1 = t354;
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
    *(uint8_t*)0x7fff001feee7 = t355;
    *(uint8_t*)0x7fff001feee6 = t356;
    *(uint8_t*)0x7fff001feee5 = t357;
    *(uint8_t*)0x7fff001feee4 = t358;
    *(uint8_t*)0x7fff001feee3 = t359;
    *(uint8_t*)0x7fff001feee2 = t360;
    *(uint8_t*)0x7fff001feee1 = t361;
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
    *(uint8_t*)0x7fff001feeff = t362;
    *(uint8_t*)0x7fff001feefe = t363;
    *(uint8_t*)0x7fff001feefd = t364;
    *(uint8_t*)0x7fff001feefc = t365;
    *(uint8_t*)0x7fff001feefb = t366;
    *(uint8_t*)0x7fff001feefa = t367;
    *(uint8_t*)0x7fff001feef9 = t368;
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
    *(uint8_t*)0x7fff001fef0f = t369;
    *(uint8_t*)0x7fff001fef0e = t370;
    *(uint8_t*)0x7fff001fef0d = t371;
    *(uint8_t*)0x7fff001fef0c = t372;
    *(uint8_t*)0x7fff001fef0b = t373;
    *(uint8_t*)0x7fff001fef0a = t374;
    *(uint8_t*)0x7fff001fef09 = t375;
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
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef7f = t390;
    *(uint8_t*)0x7fff001fef7e = t391;
    *(uint8_t*)0x7fff001fef7d = t392;
    *(uint8_t*)0x7fff001fef7c = t393;
    *(uint8_t*)0x7fff001fef7b = t394;
    *(uint8_t*)0x7fff001fef7a = t395;
    *(uint8_t*)0x7fff001fef79 = t396;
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
    *(uint8_t*)0x7fff001fefbf = t397;
    *(uint8_t*)0x7fff001fefbe = t398;
    *(uint8_t*)0x7fff001fefbd = t399;
    *(uint8_t*)0x7fff001fefbc = t400;
    *(uint8_t*)0x7fff001fefbb = t401;
    *(uint8_t*)0x7fff001fefba = t402;
    *(uint8_t*)0x7fff001fefb9 = t403;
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

    // 0x1803e7380: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811617f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181161808: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b7a04d: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b7a05d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x180b7a06c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x180b7a094: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1c97df5719d5f57;

    // 0x180b7a09a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2846;

    // 0x180b7a0ad: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1c97df5719d5f58;

    // 0x180b7a0c9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xfd;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x20;
    *(uint8_t*)0x7fff001fed99 = 0x36;
    *(uint64_t*)0x7fff001fed98 = v2884;

    // 0x180b7a0e7: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2876;

    // 0x180b7a12a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa9d5b7bfadfd8d0c;

    // 0x180b7a130: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xa0;
    *(uint8_t*)0x7fff001fed7e = 0xc3;
    *(uint8_t*)0x7fff001fed7d = 0xc;
    *(uint8_t*)0x7fff001fed7c = 0xb1;
    *(uint8_t*)0x7fff001fed7b = 0xf2;
    *(uint8_t*)0x7fff001fed7a = 0x50;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x180b7a13d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3037;

    // 0x180b7a14f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x180b7a18f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x57;
    *(uint8_t*)0x7fff001fece6 = 0x1e;
    *(uint8_t*)0x7fff001fece5 = 0x68;
    *(uint8_t*)0x7fff001fece4 = 0x39;
    *(uint8_t*)0x7fff001fece3 = 0x46;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0x97;
    *(uint64_t*)0x7fff001fece0 = v3123;

    // 0x180b7a19e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t404;
    *(uint8_t*)0x7fff001fed76 = t405;
    *(uint8_t*)0x7fff001fed75 = t406;
    *(uint8_t*)0x7fff001fed74 = t407;
    *(uint8_t*)0x7fff001fed73 = t408;
    *(uint8_t*)0x7fff001fed72 = t409;
    *(uint8_t*)0x7fff001fed71 = t410;
    *(uint64_t*)0x7fff001fed70 = v3141;

    // 0x180b7a1b3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t411;
    *(uint8_t*)0x7fff001fedce = t412;
    *(uint8_t*)0x7fff001fedcd = t413;
    *(uint8_t*)0x7fff001fedcc = t414;
    *(uint8_t*)0x7fff001fedcb = t415;
    *(uint8_t*)0x7fff001fedca = t416;
    *(uint8_t*)0x7fff001fedc9 = t417;
    *(uint64_t*)0x7fff001fedc8 = v3156;

    // 0x180b7a1bf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3171;

    // 0x180b7a1d0: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0xf7;
    *(uint8_t*)0x7fff001fecde = 0x13;
    *(uint8_t*)0x7fff001fecdd = 0xe1;
    *(uint8_t*)0x7fff001fecdc = 0xa5;
    *(uint8_t*)0x7fff001fecdb = 0x93;
    *(uint8_t*)0x7fff001fecda = 0xcb;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v3186;

    // 0x180b7a207: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x1a7;

    // 0x180b7a21b: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x378;

    // 0x180b7a239: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x1f2;

    // 0x180b7a241: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa2;
    *(uint8_t*)0x7fff001fed46 = 0x4b;
    *(uint8_t*)0x7fff001fed45 = 0xfd;
    *(uint8_t*)0x7fff001fed44 = 0x7f;
    *(uint8_t*)0x7fff001fed43 = 0x58;
    *(uint8_t*)0x7fff001fed42 = 0x1;
    *(uint8_t*)0x7fff001fed41 = 0x3b;
    *(uint64_t*)0x7fff001fed40 = v3377;

    // 0x180b7a24d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v3390;

    // 0x180b7a259: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t425;
    *(uint8_t*)0x7fff001fed8e = t426;
    *(uint8_t*)0x7fff001fed8d = t427;
    *(uint8_t*)0x7fff001fed8c = t428;
    *(uint8_t*)0x7fff001fed8b = t429;
    *(uint8_t*)0x7fff001fed8a = t430;
    *(uint8_t*)0x7fff001fed89 = t431;
    *(uint64_t*)0x7fff001fed88 = v3403;

    // 0x180b7a265: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
    *(uint64_t*)0x7fff001fed80 = v3416;

    // 0x180b7a274: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t439;
    *(uint8_t*)0x7fff001fed4e = t440;
    *(uint8_t*)0x7fff001fed4d = t441;
    *(uint8_t*)0x7fff001fed4c = t442;
    *(uint8_t*)0x7fff001fed4b = t443;
    *(uint8_t*)0x7fff001fed4a = t444;
    *(uint8_t*)0x7fff001fed49 = t445;
    *(uint64_t*)0x7fff001fed48 = v3429;

    // 0x180b7a283: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t446;
    *(uint8_t*)0x7fff001fed1e = t447;
    *(uint8_t*)0x7fff001fed1d = t448;
    *(uint8_t*)0x7fff001fed1c = t449;
    *(uint8_t*)0x7fff001fed1b = t450;
    *(uint8_t*)0x7fff001fed1a = t451;
    *(uint8_t*)0x7fff001fed19 = t452;
    *(uint64_t*)0x7fff001fed18 = v3442;

    // 0x180b7a292: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t453;
    *(uint8_t*)0x7fff001fed06 = t454;
    *(uint8_t*)0x7fff001fed05 = t455;
    *(uint8_t*)0x7fff001fed04 = t456;
    *(uint8_t*)0x7fff001fed03 = t457;
    *(uint8_t*)0x7fff001fed02 = t458;
    *(uint8_t*)0x7fff001fed01 = t459;
    *(uint64_t*)0x7fff001fed00 = v3455;

    // 0x180b7a2a1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t460;
    *(uint8_t*)0x7fff001fed26 = t461;
    *(uint8_t*)0x7fff001fed25 = t462;
    *(uint8_t*)0x7fff001fed24 = t463;
    *(uint8_t*)0x7fff001fed23 = t464;
    *(uint8_t*)0x7fff001fed22 = t465;
    *(uint8_t*)0x7fff001fed21 = t466;
    *(uint64_t*)0x7fff001fed20 = v3468;

    // 0x180b7a2b0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3481;

    // 0x180b7a2bf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t467;
    *(uint8_t*)0x7fff001fecf6 = t468;
    *(uint8_t*)0x7fff001fecf5 = t469;
    *(uint8_t*)0x7fff001fecf4 = t470;
    *(uint8_t*)0x7fff001fecf3 = t471;
    *(uint8_t*)0x7fff001fecf2 = t472;
    *(uint8_t*)0x7fff001fecf1 = t473;
    *(uint64_t*)0x7fff001fecf0 = v3494;

    // 0x180b7a2ce: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t474;
    *(uint8_t*)0x7fff001fecee = t475;
    *(uint8_t*)0x7fff001feced = t476;
    *(uint8_t*)0x7fff001fecec = t477;
    *(uint8_t*)0x7fff001feceb = t478;
    *(uint8_t*)0x7fff001fecea = t479;
    *(uint8_t*)0x7fff001fece9 = t480;
    *(uint64_t*)0x7fff001fece8 = v3507;

    // 0x180b7a2e3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3522;

    // 0x180b7a310: cmp r9b, 7
    *(bytes<0>*)<sym> = 0xfe;

    // 0x180b7a314: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180b7a31f: cmp r11b, 5
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b7a326: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b7a33b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3641;

    // 0x180b7a35d: test r10b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b7a367: cmp r13b, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b7a372: cmp r15b, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x180b7a37d: cmp al, r13b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180b7a3a5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x1f;
    *(uint8_t*)0x7fff001fed12 = 0x2d;
    *(uint8_t*)0x7fff001fed11 = 0xe1;
    *(uint64_t*)0x7fff001fed10 = v3819;

    // 0x180b7a3d9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3892;

    // 0x180b7a4a2: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t481;
    *(uint8_t*)0x7fff001fed36 = t482;
    *(uint8_t*)0x7fff001fed35 = t483;
    *(uint8_t*)0x7fff001fed34 = t484;
    *(uint8_t*)0x7fff001fed33 = t485;
    *(uint8_t*)0x7fff001fed32 = t486;
    *(uint8_t*)0x7fff001fed31 = t487;
    *(uint64_t*)0x7fff001fed30 = v4051;

    // 0x180b7a4bf: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4144;

    // 0x180b7a507: cmp r9, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x180b7a512: and ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x180b7a517: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t490;
    *(uint8_t*)0x7fff001fedd6 = t491;
    *(uint8_t*)0x7fff001fedd5 = t492;
    *(uint8_t*)0x7fff001fedd4 = t493;
    *(uint8_t*)0x7fff001fedd3 = t494;
    *(uint8_t*)0x7fff001fedd2 = t495;
    *(uint8_t*)0x7fff001fedd1 = t496;
    *(uint64_t*)0x7fff001fedd0 = v4254;

    // 0x180b7a562: xor r9d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x180b7a565: imul edx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x180b7a569: xor r10d, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x180b7a56c: imul eax, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x180b7a570: xor eax, edx
    *(bytes<0>*)<sym> = t501;

    // 0x180b7a574: xor eax, 0x14c7be3d
    *(bytes<0>*)<sym> = t502;

    // 0x180b7a579: add eax, 0x1975d00d
    *(bytes<0>*)<sym> = t503;

    // 0x180b7a57e: and r8d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x180b7a58c: shr edx, 0x10
    *(bytes<0>*)<sym> = t505;

    // 0x180b7a5a7: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4470;

    // 0x180b7a5ae: xor ecx, 0xea804c22
    *(bytes<0>*)<sym> = t506;

    // 0x180b7a5bb: add esi, 0x341f57e
    *(bytes<0>*)<sym> = t507;

    // 0x180b7a5c3: lea edx, [rsi + r8]
    *(bytes<0>*)<sym> = t508;

    // 0x180b7a5c7: and esi, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x180b7a5ca: add esi, esi
    *(bytes<0>*)<sym> = t510;

    // 0x180b7a5cf: sub edx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x180b7a5d1: lea esi, [rcx + 0x341f57e]
    *(bytes<0>*)<sym> = t512;

    // 0x180b7a5de: and ebx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x180b7a5e0: and edi, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x180b7a5e2: and r10d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x180b7a5e5: and edx, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180b7a5fc: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = t517;
    *(uint8_t*)0x7fff001fedba = t518;
    *(uint8_t*)0x7fff001fedb9 = t519;
    *(uint32_t*)0x7fff001fedb8 = v4539;

    // 0x180b7a5ff: shr r9d, 0xa
    *(bytes<0>*)<sym> = t520;

    // 0x180b7a606: and r11d, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x180b7a611: cmp bx, di
    *(bytes<0>*)<sym> = t522;

    // 0x180b7a618: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = t523;

    // 0x180b7a61e: cmp di, r10w
    *(bytes<0>*)<sym> = t524;

    // 0x180b7a625: mov r12d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x180b7a628: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = t525;

    // 0x180b7a62b: add esi, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x180b7a62e: add r9d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x180b7a638: shr edi, 9
    *(bytes<0>*)<sym> = t527;

    // 0x180b7a63b: lea ebx, [rdi + r9*2]
    *(bytes<0>*)<sym> = t528;

    // 0x180b7a646: and r9d, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x180b7a649: add edi, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x180b7a64f: and r8d, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x180b7a652: mov dword ptr [rbp - 0xc4], r8d
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint32_t*)0x7fff001fed6c = v4746;

    // 0x180b7a65c: cmp dx, r10w
    *(bytes<0>*)<sym> = t536;

    // 0x180b7a664: mov dword ptr [rbp - 0x10], r12d
    *(uint32_t*)0x7fff001fee20 = t537;

    // 0x180b7a668: add ebx, r12d
    *(bytes<0>*)<sym> = t537;

    // 0x180b7a66b: sub edi, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x180b7a670: shl edi, 0xa
    *(bytes<0>*)<sym> = t539;

    // 0x180b7a673: or edi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x180b7a675: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = t541;
    *(uint8_t*)0x7fff001fee2a = t542;
    *(uint8_t*)0x7fff001fee29 = t543;
    *(uint32_t*)0x7fff001fee28 = v4813;

    // 0x180b7a678: and r10d, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x180b7a67b: mov dword ptr [rbp - 0x1c], r10d
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint32_t*)0x7fff001fee14 = v4828;

    // 0x180b7a685: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4582;

    // 0x180b7a68c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4858;

    // 0x180b7a693: shr r12d, 0x14
    *(bytes<0>*)<sym> = t549;

    // 0x180b7a69a: and edi, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x180b7a69d: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = t551;
    *(uint8_t*)0x7fff001fedaa = t552;
    *(uint8_t*)0x7fff001feda9 = t553;
    *(uint32_t*)0x7fff001feda8 = v4888;

    // 0x180b7a6ac: cmp r11w, r9w
    *(bytes<0>*)<sym> = t554;

    // 0x180b7a6b4: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = t555;

    // 0x180b7a6ba: test esi, 0x3ff
    *(bytes<0>*)<sym> = t556;

    // 0x180b7a6c4: mov r11d, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x180b7a6c7: and r11d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t558;

    // 0x180b7a6cb: or r11d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x180b7a6d1: cmp r9w, r8w
    *(bytes<0>*)<sym> = t560;

    // 0x180b7a6d9: mov edi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t525;

    // 0x180b7a6e1: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t561;

    // 0x180b7a6ee: add r12d, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x180b7a6f6: shr r9d, 9
    *(bytes<0>*)<sym> = t563;

    // 0x180b7a6fa: lea edx, [r9 + r12*2]
    *(bytes<0>*)<sym> = t564;

    // 0x180b7a700: mov esi, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x180b7a703: and esi, edi
    *(bytes<0>*)<sym> = t566;

    // 0x180b7a705: or esi, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x180b7a719: and ecx, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x180b7a71c: add r14d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x180b7a722: and edi, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x180b7a725: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = t571;
    *(uint8_t*)0x7fff001fede2 = t572;
    *(uint8_t*)0x7fff001fede1 = t573;
    *(uint32_t*)0x7fff001fede0 = v5105;

    // 0x180b7a737: cmp word ptr [rbp - 0x1c], r9w
    *(bytes<0>*)<sym> = t574;

    // 0x180b7a743: test ebx, 0x3ff
    *(bytes<0>*)<sym> = t575;

    // 0x180b7a74d: mov ebx, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x180b7a750: and ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t577;

    // 0x180b7a753: or ebx, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x180b7a761: and edx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x180b7a764: sub r14d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x180b7a767: and edi, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x180b7a76a: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = t582;
    *(uint8_t*)0x7fff001fee16 = t583;
    *(uint8_t*)0x7fff001fee15 = t584;
    *(uint8_t*)0x7fff001fee14 = t585;
    *(uint32_t*)0x7fff001fee14 = v5205;

    // 0x180b7a76d: shl r14d, 0x14
    *(bytes<0>*)<sym> = t586;

    // 0x180b7a771: or edx, r14d
    *(bytes<0>*)<sym> = t587;

    // 0x180b7a774: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t588;
    *(uint8_t*)0x7fff001fee2a = t589;
    *(uint8_t*)0x7fff001fee29 = t590;
    *(uint32_t*)0x7fff001fee28 = v5228;

    // 0x180b7a786: shr r12d, 0x1e
    *(bytes<0>*)<sym> = t591;

    // 0x180b7a78d: cmp cx, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t592;

    // 0x180b7a79e: test esi, 0x3ff
    *(bytes<0>*)<sym> = t593;

    // 0x180b7a7ae: cmp word ptr [rbp - 0x88], cx
    *(bytes<0>*)<sym> = t594;

    // 0x180b7a7bd: mov r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t555;

    // 0x180b7a7c4: test r11d, 0x3ff
    *(bytes<0>*)<sym> = t595;

    // 0x180b7a7d7: shr ecx, 9
    *(bytes<0>*)<sym> = t596;

    // 0x180b7a7da: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t597;

    // 0x180b7a7f0: cmp di, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t598;

    // 0x180b7a7ff: test ebx, 0x3ff
    *(bytes<0>*)<sym> = t599;

    // 0x180b7a81d: and ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x180b7a824: movzx eax, al
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x180b7a827: shl eax, 0x1e
    *(bytes<0>*)<sym> = t603;

    // 0x180b7a82a: or ecx, eax
    *(bytes<0>*)<sym> = t604;

    // 0x180b7a82c: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t605;
    *(uint8_t*)0x7fff001fee2a = t606;
    *(uint8_t*)0x7fff001fee29 = t607;
    *(uint32_t*)0x7fff001fee28 = v5539;

    // 0x180b7a8be: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5694;

    // 0x180b7a9d6: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6009;

    // 0x180b7aa21: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb77a46e47d9e7368;

    // 0x180b7aa5c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6161;

    // 0x180b7ab39: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6421;

    // 0x180b7ab5f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6464;

    // 0x180b7ab92: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t608;
    *(uint8_t*)0x7fff001fedde = t609;
    *(uint8_t*)0x7fff001feddd = t610;
    *(uint8_t*)0x7fff001feddc = t611;
    *(uint8_t*)0x7fff001feddb = t612;
    *(uint8_t*)0x7fff001fedda = t613;
    *(uint8_t*)0x7fff001fedd9 = t614;
    *(uint64_t*)0x7fff001fedd8 = v6535;

    // 0x180b7abbc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc0f5608fd3db1a29;

    // 0x180b7abc2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6602;

    // 0x180b7abd2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc0f5608fd3db1a2a;

    // 0x180b7acc6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6910;

    // 0x180b7ad1a: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v7006;

    // 0x180b7aec0: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7418;

    // 0x180b7aec7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xa2;
    *(uint8_t*)0x7fff001fedd6 = 0x4b;
    *(uint8_t*)0x7fff001fedd5 = 0xfd;
    *(uint8_t*)0x7fff001fedd4 = 0x7f;
    *(uint8_t*)0x7fff001fedd3 = 0x58;
    *(uint8_t*)0x7fff001fedd2 = 0x1;
    *(uint8_t*)0x7fff001fedd1 = 0x3b;
    *(uint64_t*)0x7fff001fedd0 = v7518;

    // 0x180b7aece: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7352;

    // 0x180b7aedf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7313;

    // 0x180b7aeed: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7581;

    // 0x180b7af13: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7624;

    // 0x180b7af45: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t622;
    *(uint8_t*)0x7fff001fed8e = t623;
    *(uint8_t*)0x7fff001fed8d = t624;
    *(uint8_t*)0x7fff001fed8c = t625;
    *(uint8_t*)0x7fff001fed8b = t626;
    *(uint8_t*)0x7fff001fed8a = t627;
    *(uint8_t*)0x7fff001fed89 = t628;
    *(uint64_t*)0x7fff001fed88 = v7693;

    // 0x180b7af64: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7730;

    // 0x180b7afa0: mov eax, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x180b7afa3: and eax, 0x44bed887
    *(bytes<0>*)<sym> = t630;

    // 0x180b7afd3: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7888;

    // 0x180b7afe9: and ecx, 0x5939624a
    *(bytes<0>*)<sym> = t631;

    // 0x180b7aff1: cmp rax, rdi
    *(bytes<0>*)<sym> = t632;

    // 0x180b7b009: mov dword ptr [r13 + r15], r12d
    *(uint8_t*)0x7fff001fed3b = t605;
    *(uint8_t*)0x7fff001fed3a = t606;
    *(uint8_t*)0x7fff001fed39 = t607;
    *(uint32_t*)0x7fff001fed38 = v5539;

    // 0x180b7b00e: or edx, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x180b7b015: cmp rdi, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x180b7b02a: mov ecx, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x180b7b02c: adc ecx, 0
    *(bytes<0>*)<sym> = t636;

    // 0x180b7b036: mov qword ptr [rdi + r15], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7988;

    // 0x180b7b03a: sub ecx, edx
    *(bytes<0>*)<sym> = t637;

    // 0x180b7b043: add ecx, 0x6c9cb125
    *(bytes<0>*)<sym> = t638;

    // 0x180b7b077: mov ecx, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x180b7b07a: and ecx, 0xda95ede4
    *(bytes<0>*)<sym> = t639;

    // 0x180b7b0b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t640;
    *(uint8_t*)0x7fff001fed76 = t641;
    *(uint8_t*)0x7fff001fed75 = t642;
    *(uint8_t*)0x7fff001fed74 = t643;
    *(uint8_t*)0x7fff001fed73 = t644;
    *(uint8_t*)0x7fff001fed72 = t645;
    *(uint8_t*)0x7fff001fed71 = t646;
    *(uint64_t*)0x7fff001fed70 = v8208;

    // 0x180b7b0b8: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7988;

    // 0x180b7b0c8: and ebx, 0x3fc330ae
    *(bytes<0>*)<sym> = t647;

    // 0x180b7b0d0: cmp rax, rdx
    *(bytes<0>*)<sym> = t648;

    // 0x180b7b0d6: or ecx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x180b7b0d8: cmp rdx, rsi
    *(bytes<0>*)<sym> = t650;

    // 0x180b7b0f1: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xcc;
    *(uint8_t*)0x7fff001fee2e = 0x8a;
    *(uint8_t*)0x7fff001fee2d = 0x51;
    *(uint8_t*)0x7fff001fee2c = 0x60;
    *(uint8_t*)0x7fff001fee2b = 0x8;
    *(uint8_t*)0x7fff001fee2a = 0x47;
    *(uint8_t*)0x7fff001fee29 = 0xf9;
    *(uint64_t*)0x7fff001fee28 = v8296;

    // 0x180b7b0fc: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0x8a;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0x60;
    *(uint8_t*)0x7fff001fee43 = 0x8;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v8296;

    // 0x180b7b106: mov qword ptr [rsi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t651;
    *(uint8_t*)0x7fff001fee7e = t652;
    *(uint8_t*)0x7fff001fee7d = t653;
    *(uint8_t*)0x7fff001fee7c = t654;
    *(uint8_t*)0x7fff001fee7b = t655;
    *(uint8_t*)0x7fff001fee7a = t656;
    *(uint8_t*)0x7fff001fee79 = t657;
    *(uint64_t*)0x7fff001fee78 = v8322;

    // 0x180b7b10a: mov qword ptr [rsi + 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8134;

    // 0x180b7b10e: adc r9d, 0
    *(bytes<0>*)<sym> = t658;

    // 0x180b7b112: sub r9d, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x180b7b115: add r9d, 0x1fe19857
    *(bytes<0>*)<sym> = t660;

    // 0x180b7b14f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8421;

    // 0x180b7b21b: mov qword ptr [r8 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8700;

    // 0x180b7b241: mov qword ptr [r8 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v8746;

    // 0x180b7b248: mov qword ptr [r8 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t661;
    *(uint8_t*)0x7fff001feefe = t662;
    *(uint8_t*)0x7fff001feefd = t663;
    *(uint8_t*)0x7fff001feefc = t664;
    *(uint8_t*)0x7fff001feefb = t665;
    *(uint8_t*)0x7fff001feefa = t666;
    *(uint8_t*)0x7fff001feef9 = t667;
    *(uint64_t*)0x7fff001feef8 = v8477;

    // 0x180b7b26e: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t668;
    *(uint8_t*)0x7fff001fef0e = t669;
    *(uint8_t*)0x7fff001fef0d = t670;
    *(uint8_t*)0x7fff001fef0c = t671;
    *(uint8_t*)0x7fff001fef0b = t672;
    *(uint8_t*)0x7fff001fef0a = t673;
    *(uint8_t*)0x7fff001fef09 = t674;
    *(uint64_t*)0x7fff001fef08 = v8800;

    // 0x180b7b291: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8831;

    // 0x180b7b2bc: mov qword ptr [r8 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t675;
    *(uint8_t*)0x7fff001fef7e = t676;
    *(uint8_t*)0x7fff001fef7d = t677;
    *(uint8_t*)0x7fff001fef7c = t678;
    *(uint8_t*)0x7fff001fef7b = t679;
    *(uint8_t*)0x7fff001fef7a = t680;
    *(uint8_t*)0x7fff001fef79 = t681;
    *(uint64_t*)0x7fff001fef78 = v8884;

    // 0x180b7b2f3: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8953;

    // 0x180b7b31f: mov qword ptr [r8 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9013;

    // 0x180b7b370: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t682;
    *(uint8_t*)0x7fff001fefde = t683;
    *(uint8_t*)0x7fff001fefdd = t684;
    *(uint8_t*)0x7fff001fefdc = t685;
    *(uint8_t*)0x7fff001fefdb = t686;
    *(uint8_t*)0x7fff001fefda = t687;
    *(uint8_t*)0x7fff001fefd9 = t688;
    *(uint64_t*)0x7fff001fefd8 = v9098;

    // 0x1803fce7e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1803fce83;

    // 0x1803fce8b: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1803fce90;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t689;
    *(uint8_t*)0x7fff001feff6 = t690;
    *(uint8_t*)0x7fff001feff5 = t691;
    *(uint8_t*)0x7fff001feff4 = t692;
    *(uint8_t*)0x7fff001feff3 = t693;
    *(uint8_t*)0x7fff001feff2 = t694;
    *(uint8_t*)0x7fff001feff1 = t695;
    *(uint64_t*)0x7fff001feff0 = v9389;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t696;
    *(uint8_t*)0x7fff001fefee = t697;
    *(uint8_t*)0x7fff001fefed = t698;
    *(uint8_t*)0x7fff001fefec = t699;
    *(uint8_t*)0x7fff001fefeb = t700;
    *(uint8_t*)0x7fff001fefea = t701;
    *(uint8_t*)0x7fff001fefe9 = t702;
    *(uint64_t*)0x7fff001fefe8 = v9347;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t703;
    *(uint8_t*)0x7fff001fefe6 = t704;
    *(uint8_t*)0x7fff001fefe5 = t705;
    *(uint8_t*)0x7fff001fefe4 = t706;
    *(uint8_t*)0x7fff001fefe3 = t707;
    *(uint8_t*)0x7fff001fefe2 = t708;
    *(uint8_t*)0x7fff001fefe1 = t709;
    *(uint64_t*)0x7fff001fefe0 = v9381;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t710;
```
