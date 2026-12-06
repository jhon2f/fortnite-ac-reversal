# Devirtualized pseudocode — chain driver_140402f95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402f95` |
| seed | `0xc5c4554e303eac2b` |
| insns_emulated | `3997` |
| expected_insns | `1367` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbf64aef43f9f4f6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1282 |
| raw mem_writes | 6484 |
| stmts after lifting | 2710 |
| constant-only writes before fold | 1448 |
| constant-only writes after fold  | 1448 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 760 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0xbf64aef43f9f3b5e
   rcx = 0x0
   rdx = 0x7fff001ff0d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbf64aef43f9f4f70
```

## CSE common sub-expressions

```
    t1 = (v4726 ^ v4724)
    t2 = (v4730 * v4724)
    t3 = (v4741 >> 0x3c)
    t4 = (v4750 >> 0x20)
    t5 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
    t6 = (v4768 ^ v4766)
    t7 = (v4772 * v4766)
    t8 = (v4783 >> 0x3c)
    t9 = (v4792 >> 0x20)
   t10 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t11 = (v4759 ^ v4737)
   t12 = (v4808 * v4724)
   t13 = (v4801 ^ v4779)
   t14 = (v4819 * v4766)
   t15 = (v4815 ^ v4826)
   t16 = (v4879 ^ v4872)
   t17 = concat(0x0, ((v4893 == 0) ? 0x1 : 0x0))
   t18 = (v4910 ^ v4908)
   t19 = (v4912 * v4908)
   t20 = (v4923 >> 0x3c)
   t21 = (v4932 >> 0x20)
   t22 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
   t23 = (v4941 ^ v4919)
   t24 = (v4948 * v4908)
   t25 = (v4955 ^ v4826)
   t26 = (v4966 ^ v4959)
   t27 = concat(0x0, ((v4980 == 0) ? 0x1 : 0x0))
   t28 = (v4975 | v4888)
   t29 = concat(0x0, ((v5000 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v5000 == 1) ? 0x1 : 0x0) & 0x1))
   t31 = (v5024 ^ v5011)
   t32 = (v5026 * v5011)
   t33 = (v5037 >> 0x3c)
   t34 = (v5046 >> 0x20)
   t35 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t36 = (v5055 ^ v5033)
   t37 = (v5062 * v5011)
   t38 = (v5069 ^ v4826)
   t39 = concat(0x0, ((v5095 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5115)
   t42 = zext<?>(v5118)
   t43 = (v5141 ^ v5139)
   t44 = (v5143 * v5139)
   t45 = (v5154 >> 0x3c)
   t46 = (v5163 >> 0x20)
   t47 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t48 = (v5172 ^ v5150)
   t49 = (v5179 * v5139)
   t50 = (v5186 ^ v4826)
   t51 = (v5216 - v5208)
   t52 = (v5226 + v5218)
   t53 = (v5228 * v5126)
   t54 = (v5278 + v5208)
   t55 = (v5363 - v5282)
   t56 = concat(extract<63:8>(v4770), 0x0)
   t57 = (v5628 - v5282)
   t58 = (v5630 - v5386)
   t59 = (v5650 ^ v5648)
   t60 = (v5652 * v5648)
   t61 = (v5663 >> 0x3c)
   t62 = (v5672 >> 0x20)
   t63 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t64 = (v5688 + v5638)
   t65 = (v5681 ^ v5659)
   t66 = (v5698 * v5648)
   t67 = (v5711 ^ v5709)
   t68 = (v5713 * v5709)
   t69 = (v5724 >> 0x3c)
   t70 = (v5733 >> 0x20)
   t71 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
   t72 = (v5742 ^ v5720)
   t73 = (v5749 * v5709)
   t74 = (v5809 + v5282)
   t75 = (v5819 - v5811)
   t76 = (v5705 ^ v5756)
   t77 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
   t78 = (v5871 ^ v5869)
   t79 = (v5873 * v5869)
   t80 = (v5884 >> 0x3c)
   t81 = (v5893 >> 0x20)
   t82 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
   t83 = (v5902 ^ v5880)
   t84 = (v5909 * v5869)
   t85 = (v5916 ^ v5756)
   t86 = concat(0x5d4f58bef04811, ((v5935 == 1) ? 0x1 : 0x0))
   t87 = (v5945 ^ v5943)
   t88 = (v5947 * v5943)
   t89 = (v5958 >> 0x3c)
   t90 = (v5967 >> 0x20)
   t91 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
   t92 = (v5976 ^ v5954)
   t93 = (v5983 * v5943)
   t94 = (v5990 ^ v5756)
   t95 = concat(extract<63:8>(v5994), ((v6009 == 1) ? 0x1 : 0x0))
   t96 = (v5646 ^ v6017)
   t97 = (v6019 * v6017)
   t98 = (v6030 >> 0x3c)
   t99 = (v6039 >> 0x20)
  t100 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
  t101 = (v6048 ^ v6026)
  t102 = (v6055 * v6017)
  t103 = (v6062 ^ v5756)
  t104 = (v6084 - v5282)
  t105 = (v6086 - v5386)
  t106 = (v6118 + v6110)
  t107 = (v5811 + v6128)
  t108 = (v6157 + v6149)
  t109 = concat(0x5d4f58bef04811, (((v5935 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)))
  t110 = concat(0x5d4f58bef04811, ((((v5935 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) & ((v6009 == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v6182)
  t112 = (v6260 >> 0x36)
  t113 = (v6264 + v6310)
  t114 = (v6330 + v6262)
  t115 = (v6338 - v6326)
  t116 = (v6346 + v6296)
  t117 = (v6362 * v6262)
  t118 = (v6364 + v6310)
  t119 = (v6389 * v6368)
  t120 = (v6391 + v6310)
  t121 = (v6403 - v6271)
  t122 = (v6300 + v6405)
  t123 = (v6424 - v6326)
  t124 = (v6381 - v6326)
  t125 = (v6395 - v6326)
  t126 = (v6456 + v6326)
  t127 = (v6472 * v6354)
  t128 = (v6432 - v6474)
  t129 = (v6354 - v6474)
  t130 = (v6440 - v6474)
  t131 = (v6448 - v6474)
  t132 = (v6464 + v6474)
  t133 = (v6486 - v6518)
  t134 = (v6494 - v6518)
  t135 = (v6502 - v6518)
  t136 = (v6510 + v6518)
  t137 = (v6602 + v6594)
  t138 = zext<?>(v6648)
  t139 = zext<?>(v6651)
  t140 = zext<?>(v6661)
  t141 = zext<?>(v6664)
  t142 = zext<?>(v6672)
  t143 = zext<?>(v6681)
  t144 = zext<?>(v6690)
  t145 = zext<?>(v6698)
  t146 = zext<?>(v6707)
  t147 = zext<?>(v6710)
  t148 = zext<?>(v6719)
  t149 = (v6727 >> 0x15)
  t150 = zext<?>(v6736)
  t151 = zext<?>(v6739)
  t152 = (v6747 >> 0x14)
  t153 = zext<?>(v6756)
  t154 = concat(0x0, (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6789)
  t156 = zext<?>(v6800)
  t157 = zext<?>(v6809)
  t158 = (v6810 << 0x15)
  t159 = (v6720 | v6820)
  t160 = zext<?>(v6834)
  t161 = (v6842 >> 0x2a)
  t162 = zext<?>(v6851)
  t163 = zext<?>(v6854)
  t164 = (v6869 >> 0x29)
  t165 = zext<?>(v6878)
  t166 = zext<?>(v6886)
  t167 = concat(0x0, (((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6911)
  t169 = zext<?>(v6919)
  t170 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6944)
  t172 = zext<?>(v6947)
  t173 = zext<?>(v6955)
  t174 = zext<?>(v7003)
  t175 = zext<?>(v7097)
  t176 = zext<?>(v7117)
  t177 = zext<?>(v7126)
  t178 = (v7127 << 0x2a)
  t179 = (v6827 & v7144)
  t180 = (v7146 | v7137)
  t181 = (v7160 >> 0x3e)
  t182 = (v7169 >> 0x3f)
  t183 = zext<?>(v7178)
  t184 = zext<?>(v7186)
  t185 = zext<?>(v7194)
  t186 = concat(extract<63:8>(v7162), (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v7162), ((((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7178)))
  t188 = concat(extract<63:8>(v7179), (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, ((((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0) | (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0))))
  t191 = zext<?>(v7243)
  t192 = zext<?>(v7252)
  t193 = concat(extract<63:8>(v6879), ((v7266 == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6879), (((v7266 == 1) ? 0x1 : 0x0) & ((((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0) | (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0)))))
  t195 = concat(extract<63:8>(v6879), ((((v7266 == 1) ? 0x1 : 0x0) & ((((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0) | (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0)))) | (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v6879), (((((v7266 == 1) ? 0x1 : 0x0) & ((((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0) | (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0)))) | (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7178))))
  t197 = zext<?>(v7292)
  t198 = (v7293 << 0x3f)
  t199 = ((extract<0:0>((v7153 >> 0x3f)) == 0) ? v7153 : (v7153 & (v7153 - 0x8000000000000000)))
  t200 = (v7303 + v7317)
  t201 = (v7319 + v7295)
  t202 = (v7307 + v6644)
  t203 = (v7339 - v7335)
  t204 = (v7347 + v7315)
  t205 = (v7363 * v6644)
  t206 = (v7004 + v7317)
  t207 = (v7365 + v7317)
  t208 = (v7369 - v7335)
  t209 = (v7377 - v7335)
  t210 = (v7403 + v7335)
  t211 = (v7419 * v5119)
  t212 = (v7385 - v7421)
  t213 = (v7355 - v7421)
  t214 = (v7393 - v7421)
  t215 = (v7411 + v7421)
  t216 = (v7433 - v7457)
  t217 = (v7441 - v7457)
  t218 = (v7449 + v7457)
  t219 = (v7525 + v7517)
  t220 = zext<?>(v7562)
  t221 = zext<?>(v7567)
  t222 = zext<?>(v7575)
  t223 = zext<?>(v7580)
  t224 = zext<?>(v7638)
  t225 = zext<?>(v7643)
  t226 = zext<?>(v7651)
  t227 = zext<?>(v7659)
  t228 = (v7669 >> 0x15)
  t229 = (v7678 >> 0x15)
  t230 = zext<?>(v7687)
  t231 = zext<?>(v7690)
  t232 = zext<?>(v7698)
  t233 = zext<?>(v7701)
  t234 = concat(0x0, (((~(v7718) & ~(v7722)) == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v7735) & ~(v7739)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7750)
  t237 = zext<?>(v7759)
  t238 = zext<?>(v7764)
  t239 = zext<?>(v7773)
  t240 = (v7774 << 0x15)
  t241 = (v7660 | v7784)
  t242 = zext<?>(v7798)
  t243 = zext<?>(v7806)
  t244 = (v7565 >> 0x2a)
  t245 = (v7560 >> 0x2a)
  t246 = zext<?>(v7828)
  t247 = zext<?>(v7831)
  t248 = zext<?>(v7846)
  t249 = zext<?>(v7849)
  t250 = concat(0x0, (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7881)
  t252 = concat(0x0, ((v7902 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v7906)
  t254 = zext<?>(v7909)
  t255 = zext<?>(v7917)
  t256 = concat(0x0, (((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v7959)
  t258 = zext<?>(v7962)
  t259 = zext<?>(v7971)
  t260 = concat(0x0, ((v7992 == 1) ? 0x1 : 0x0))
  t261 = (v7791 & v7996)
  t262 = zext<?>(v8005)
  t263 = zext<?>(v8008)
  t264 = zext<?>(v8016)
  t265 = zext<?>(v8024)
  t266 = zext<?>(v8035)
  t267 = zext<?>(v8043)
  t268 = zext<?>(v8052)
  t269 = zext<?>(v8061)
  t270 = (v8053 << 0x2a)
  t271 = (v7998 | v8069)
  t272 = (v8083 >> 0x3f)
  t273 = (v8092 >> 0x3f)
  t274 = zext<?>(v8101)
  t275 = concat(extract<63:8>(v8102), (extract<7:0>(v8094) ^ extract<7:0>(v8085)))
  t276 = concat(extract<63:8>(v8094), (extract<7:0>(v8094) | extract<7:0>(v8085)))
  t277 = concat(extract<63:8>(v8094), ((extract<7:0>(v8094) | extract<7:0>(v8085)) ^ (extract<7:0>(v8094) ^ extract<7:0>(v8085))))
  t278 = concat(extract<63:8>(v8094), (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0))
  t279 = concat(0x0, (((v7902 == 1) ? 0x1 : 0x0) & v7878))
  t280 = concat(0x0, ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878)))
  t281 = zext<?>(v8151)
  t282 = concat(extract<63:8>(v8085), ((v8165 == 1) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v8085), (((v8165 == 1) ? 0x1 : 0x0) & ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878))))
  t284 = concat(extract<63:8>(v8085), ((((v8165 == 1) ? 0x1 : 0x0) & ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878))) | (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0)))
  t285 = concat(extract<63:8>(v8085), (((((v8165 == 1) ? 0x1 : 0x0) & ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878))) | (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8094) | extract<7:0>(v8085)) ^ (extract<7:0>(v8094) ^ extract<7:0>(v8085)))))
  t286 = concat(0x7fff001ff0, (((~(v8192) & ~(v8196)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((v7992 == 1) ? 0x1 : 0x0) & v7747))
  t288 = concat(0x0, ((((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0) | (((v7992 == 1) ? 0x1 : 0x0) & v7747)))
  t289 = zext<?>(v8268)
  t290 = zext<?>(v8277)
  t291 = concat(extract<63:8>(v8152), ((v8291 == 1) ? 0x1 : 0x0))
  t292 = concat(extract<63:8>(v8152), (((v8291 == 1) ? 0x1 : 0x0) & ((((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0) | (((v7992 == 1) ? 0x1 : 0x0) & v7747))))
  t293 = concat(extract<63:8>(v8152), ((((v8291 == 1) ? 0x1 : 0x0) & ((((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0) | (((v7992 == 1) ? 0x1 : 0x0) & v7747))) | (((~(v8192) & ~(v8196)) == 1) ? 0x1 : 0x0)))
  t294 = concat(extract<63:8>(v8152), (((((v8291 == 1) ? 0x1 : 0x0) & ((((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0) | (((v7992 == 1) ? 0x1 : 0x0) & v7747))) | (((~(v8192) & ~(v8196)) == 1) ? 0x1 : 0x0)) ^ (((((v8165 == 1) ? 0x1 : 0x0) & ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878))) | (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8094) | extract<7:0>(v8085)) ^ (extract<7:0>(v8094) ^ extract<7:0>(v8085))))))
  t295 = zext<?>(v8317)
  t296 = (v8318 << 0x3f)
  t297 = ((extract<0:0>((v8076 >> 0x3f)) == 0) ? v8076 : (v8076 & (v8076 - 0x8000000000000000)))
  t298 = (v8328 - v8330)
  t299 = (v8332 + v8340)
  t300 = (v8342 + v8320)
  t301 = (v8360 + v8330)
  t302 = (v8372 - v8364)
  t303 = (v8374 + v8340)
  t304 = (v8392 * v8382)
  t305 = (v8402 - v8364)
  t306 = (v8409 - v8394)
  t307 = (v8425 + v8417)
  t308 = (v8477 - v8394)
  t309 = (v8479 - v8437)
  t310 = (v8394 + v8364)
  t311 = (v8499 + v8437)
  t312 = (v8515 + v8507)
  t313 = (v8593 * v8390)
  t314 = (v8573 + v8601)
  t315 = (v8613 - v8605)
  t316 = (v8577 + v8601)
  t317 = (v8635 - v8601)
  t318 = (v8643 - v8601)
  t319 = (v8651 - v8601)
  t320 = (v8659 + v8693)
  t321 = (v8667 - v8693)
  t322 = (v8675 - v8693)
  t323 = (v8683 - v8693)
  t324 = (v8847 + v8815)
  t325 = (v8463 | v8390)
  t326 = (v8857 * v8849)
  t327 = (v8864 + v8878)
  t328 = (v9018 | v9011)
  t329 = (v9027 | v9020)
  t330 = (v9036 | v9029)
  t331 = concat(0x0, ((v6009 == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, (((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)))
  t333 = concat(0x0, ((((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)) & ((v5861 == 1) ? 0x1 : 0x0)))
  t334 = zext<?>(v9290)
  t335 = (v8811 + v9423)
  t336 = (v9425 + v9415)
  t337 = (v9473 * v9481)
  t338 = (v9481 | v9457)
  t339 = (v9487 * v9433)
  t340 = (v9413 + v9503)
  t341 = (v9496 - v9507)
  t342 = (v9523 + v9515)
  t343 = (v9543 * v9423)
  t344 = (v9549 * v9423)
  t345 = (v9545 + v9535)
  t346 = (v9551 + v9535)
  t347 = (v9433 - v9573)
  t348 = (v9577 - v9503)
  t349 = (v9555 - v9573)
  t350 = (v9593 - v9503)
  t351 = (v9563 - v9573)
  t352 = (v9609 - v9503)
  t353 = (v9503 + v8878)
  t354 = (v9625 + v9573)
  t355 = (v9722 + v9720)
  t356 = (v9726 - v9724)
  t357 = (v9748 - v9740)
  t358 = (v9758 - v9740)
  t359 = (v9780 + v9772)
  t360 = (v9806 + v9798)
  t361 = (v9463 - v9483)
  t362 = (v9884 + v9876)
  t363 = (v9876 - v9894)
  t364 = (v9906 + v9898)
  t365 = (v9928 + v9920)
  t366 = (v9950 + v9942)
  t367 = (v9972 + v9483)
  t368 = (v9980 + v9894)
  t369 = (v10020 + v10012)
  t370 = (v10022 + v6209)
  t371 = extract<63:56>(v2048)
  t372 = extract<55:48>(v2048)
  t373 = extract<47:40>(v2048)
  t374 = extract<39:32>(v2048)
  t375 = extract<31:24>(v2048)
  t376 = extract<23:16>(v2048)
  t377 = extract<15:8>(v2048)
  t378 = extract<63:56>(v2050)
  t379 = extract<55:48>(v2050)
  t380 = extract<47:40>(v2050)
  t381 = extract<39:32>(v2050)
  t382 = extract<31:24>(v2050)
  t383 = extract<23:16>(v2050)
  t384 = extract<15:8>(v2050)
  t385 = extract<63:56>(v2054)
  t386 = extract<55:48>(v2054)
  t387 = extract<47:40>(v2054)
  t388 = extract<39:32>(v2054)
  t389 = extract<31:24>(v2054)
  t390 = extract<23:16>(v2054)
  t391 = extract<15:8>(v2054)
  t392 = extract<63:56>(v2058)
  t393 = extract<55:48>(v2058)
  t394 = extract<47:40>(v2058)
  t395 = extract<39:32>(v2058)
  t396 = extract<31:24>(v2058)
  t397 = extract<23:16>(v2058)
  t398 = extract<15:8>(v2058)
  t399 = extract<63:56>(v2056)
  t400 = extract<55:48>(v2056)
  t401 = extract<47:40>(v2056)
  t402 = extract<39:32>(v2056)
  t403 = extract<31:24>(v2056)
  t404 = extract<23:16>(v2056)
  t405 = extract<15:8>(v2056)
  t406 = extract<63:56>(v2051)
  t407 = extract<55:48>(v2051)
  t408 = extract<47:40>(v2051)
  t409 = extract<39:32>(v2051)
  t410 = extract<31:24>(v2051)
  t411 = extract<23:16>(v2051)
  t412 = extract<15:8>(v2051)
  t413 = extract<63:56>(v2053)
  t414 = extract<55:48>(v2053)
  t415 = extract<47:40>(v2053)
  t416 = extract<39:32>(v2053)
  t417 = extract<31:24>(v2053)
  t418 = extract<23:16>(v2053)
  t419 = extract<15:8>(v2053)
  t420 = extract<63:56>(v2055)
  t421 = extract<55:48>(v2055)
  t422 = extract<47:40>(v2055)
  t423 = extract<39:32>(v2055)
  t424 = extract<31:24>(v2055)
  t425 = extract<23:16>(v2055)
  t426 = extract<15:8>(v2055)
  t427 = extract<63:56>(v2057)
  t428 = extract<55:48>(v2057)
  t429 = extract<47:40>(v2057)
  t430 = extract<39:32>(v2057)
  t431 = extract<31:24>(v2057)
  t432 = extract<23:16>(v2057)
  t433 = extract<15:8>(v2057)
  t434 = extract<63:56>(v2403)
  t435 = extract<55:48>(v2403)
  t436 = extract<47:40>(v2403)
  t437 = extract<39:32>(v2403)
  t438 = extract<31:24>(v2403)
  t439 = extract<23:16>(v2403)
  t440 = extract<15:8>(v2403)
  t441 = extract<63:56>(v2059)
  t442 = extract<55:48>(v2059)
  t443 = extract<47:40>(v2059)
  t444 = extract<39:32>(v2059)
  t445 = extract<31:24>(v2059)
  t446 = extract<23:16>(v2059)
  t447 = extract<15:8>(v2059)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v4770)
  t456 = extract<55:48>(v4770)
  t457 = extract<47:40>(v4770)
  t458 = extract<39:32>(v4770)
  t459 = extract<31:24>(v4770)
  t460 = extract<23:16>(v4770)
  t461 = extract<15:8>(v4770)
  t462 = (v5073 - v5080)
  t463 = (((v5000 == 1) ? 0x1 : 0x0) & 0x1)
  t464 = zext<?>(v5114)
  t465 = (extract<31:0>(v5112) & v5115)
  t466 = extract<63:56>(v5119)
  t467 = extract<55:48>(v5119)
  t468 = extract<47:40>(v5119)
  t469 = extract<39:32>(v5119)
  t470 = extract<31:24>(v5118)
  t471 = extract<23:16>(v5118)
  t472 = extract<15:8>(v5118)
  t473 = extract<63:56>(v5190)
  t474 = extract<55:48>(v5190)
  t475 = extract<47:40>(v5190)
  t476 = extract<39:32>(v5190)
  t477 = extract<31:24>(v5190)
  t478 = extract<23:16>(v5190)
  t479 = extract<15:8>(v5190)
  t480 = (v5846 - v5853)
  t481 = ((v5861 == 1) ? 0x1 : 0x0)
  t482 = (v5920 - v5927)
  t483 = ((v5935 == 1) ? 0x1 : 0x0)
  t484 = (v5994 - v6001)
  t485 = ((v6009 == 1) ? 0x1 : 0x0)
  t486 = extract<63:56>(v6066)
  t487 = extract<55:48>(v6066)
  t488 = extract<47:40>(v6066)
  t489 = extract<39:32>(v6066)
  t490 = extract<31:24>(v6066)
  t491 = extract<23:16>(v6066)
  t492 = extract<15:8>(v6066)
  t493 = ((((v5935 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) & ((v6009 == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v6181)
  t495 = extract<63:56>(v6209)
  t496 = extract<55:48>(v6209)
  t497 = extract<47:40>(v6209)
  t498 = extract<39:32>(v6209)
  t499 = extract<31:24>(v6209)
  t500 = extract<23:16>(v6209)
  t501 = extract<15:8>(v6209)
  t502 = extract<63:56>(v6262)
  t503 = extract<55:48>(v6262)
  t504 = extract<47:40>(v6262)
  t505 = extract<39:32>(v6262)
  t506 = extract<31:24>(v6262)
  t507 = extract<23:16>(v6262)
  t508 = extract<15:8>(v6262)
  t509 = extract<63:56>(v6405)
  t510 = extract<55:48>(v6405)
  t511 = extract<47:40>(v6405)
  t512 = extract<39:32>(v6405)
  t513 = extract<31:24>(v6405)
  t514 = extract<23:16>(v6405)
  t515 = extract<15:8>(v6405)
  t516 = extract<63:56>(v6616)
  t517 = extract<55:48>(v6616)
  t518 = extract<47:40>(v6616)
  t519 = extract<39:32>(v6616)
  t520 = extract<31:24>(v6616)
  t521 = extract<23:16>(v6616)
  t522 = extract<15:8>(v6616)
  t523 = extract<31:0>(v6644)
  t524 = (v6648 & 0x1fffff)
  t525 = (v6661 & 0xf5e36)
  t526 = (v6664 + v6664)
  t527 = (0xf5e36 + extract<31:0>(v6644))
  t528 = (v6681 & 0x1fffff)
  t529 = -(v6672)
  t530 = extract<31:0>((v6644 + v6699))
  t531 = (v6707 + 0xf5e36)
  t532 = (v6710 & 0x1fffff)
  t533 = extract<31:0>(v6729)
  t534 = (v6736 & 0x1fffff)
  t535 = (extract<31:0>(v6749) & 0x10d614)
  t536 = (v6719 - v6690)
  t537 = (v6690 - v6651)
  t538 = ((extract<31:0>(v6729) + 0x186b0a) + zext<?>(v6783))
  t539 = (v6789 - v6756)
  t540 = (v6800 - extract<31:0>(v6779))
  t541 = (v6809 & 0x1fffff)
  t542 = extract<31:0>(v6844)
  t543 = (v6851 & 0x1fffff)
  t544 = extract<31:24>(v6854)
  t545 = extract<23:16>(v6854)
  t546 = extract<15:8>(v6854)
  t547 = extract<7:0>(v6854)
  t548 = (extract<31:0>(v6871) & 0x17c715)
  t549 = (v6789 & 0x1fffff)
  t550 = (v6834 - v6886)
  t551 = (v6756 | extract<31:0>(v6779))
  t552 = -(v6911)
  t553 = (v6919 & 0x1fffff)
  t554 = extract<31:0>(v6942)
  t555 = (v6944 & extract<31:0>(v6779))
  t556 = (v6947 | extract<31:0>(v6909))
  t557 = (v6886 - v6739)
  t558 = extract<63:56>(v6977)
  t559 = extract<55:48>(v6977)
  t560 = extract<47:40>(v6977)
  t561 = extract<39:32>(v6977)
  t562 = extract<31:24>(v6977)
  t563 = extract<23:16>(v6977)
  t564 = extract<15:8>(v6977)
  t565 = extract<63:56>(v6990)
  t566 = extract<55:48>(v6990)
  t567 = extract<47:40>(v6990)
  t568 = extract<39:32>(v6990)
  t569 = extract<31:24>(v6990)
  t570 = extract<23:16>(v6990)
  t571 = extract<15:8>(v6990)
  t572 = extract<31:0>(v2059)
  t573 = ((extract<31:0>(v6844) + 0x1be38a) + zext<?>(v6965))
  t574 = (v7097 - v6878)
  t575 = (v7117 - v6955)
  t576 = (extract<31:0>(v7171) ^ extract<31:0>(v7162))
  t577 = (v7126 & 0x1fffff)
  t578 = (v7097 & 0x1fffff)
  t579 = (v6854 - v7194)
  t580 = (v7186 - v7194)
  t581 = (v6955 + v6878)
  t582 = -(v7243)
  t583 = (v7252 & 0x1fffff)
  t584 = (((((v7266 == 1) ? 0x1 : 0x0) & ((((~(v6903) & ~(v6907)) == 1) ? 0x1 : 0x0) | (((v6940 == 1) ? 0x1 : 0x0) & (((~(v6773) & ~(v6777)) == 1) ? 0x1 : 0x0)))) | (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7178)))
  t585 = zext<?>(v7291)
  t586 = extract<63:56>(v7541)
  t587 = extract<55:48>(v7541)
  t588 = extract<47:40>(v7541)
  t589 = extract<39:32>(v7541)
  t590 = extract<31:24>(v7541)
  t591 = extract<23:16>(v7541)
  t592 = extract<15:8>(v7541)
  t593 = extract<31:0>(v7560)
  t594 = (v7562 | extract<31:0>(v7565))
  t595 = extract<31:0>((v7560 + v7565))
  t596 = (v7575 - v7567)
  t597 = (v7638 & 0x1fffff)
  t598 = (v7575 & 0x1fffff)
  t599 = (v7580 & 0x1fffff)
  t600 = extract<31:0>(v7680)
  t601 = (v7687 & 0x1fffff)
  t602 = extract<31:0>((v7680 + v7671))
  t603 = (extract<31:0>(v7680) | extract<31:0>(v7671))
  t604 = (v7643 - v7651)
  t605 = (v7659 - v7651)
  t606 = extract<31:0>(v7741)
  t607 = (v7698 + extract<31:0>(v7724))
  t608 = extract<31:0>(v7724)
  t609 = (v7750 - v7701)
  t610 = (v7764 - extract<31:0>(v7741))
  t611 = (v7750 & 0x1fffff)
  t612 = (v7773 & 0x1fffff)
  t613 = extract<31:0>(v7821)
  t614 = (v7828 & 0x1fffff)
  t615 = extract<31:24>(v7831)
  t616 = extract<23:16>(v7831)
  t617 = extract<15:8>(v7831)
  t618 = extract<7:0>(v7831)
  t619 = extract<31:0>((v7821 + v7814))
  t620 = (extract<31:0>(v7821) | extract<31:0>(v7814))
  t621 = (v7690 - v7798)
  t622 = (((~(v7718) & ~(v7722)) == 1) ? 0x1 : 0x0)
  t623 = (extract<31:0>(v7671) + v7759)
  t624 = (v7881 & 0x1fffff)
  t625 = extract<31:0>(v7904)
  t626 = (v7906 & v7759)
  t627 = (v7909 | extract<31:0>(v7872))
  t628 = (v7806 - v7798)
  t629 = (v7701 + v7959)
  t630 = -(v7962)
  t631 = (v7971 & 0x1fffff)
  t632 = extract<31:0>(v7994)
  t633 = (v8005 & v7959)
  t634 = (v8008 | extract<31:0>(v7940))
  t635 = (v7846 + v7917)
  t636 = (v8024 & 0x1fffff)
  t637 = (v8024 - v7849)
  t638 = (v8043 - v8016)
  t639 = (0x1fffff & v8052)
  t640 = extract<31:0>(v8094)
  t641 = (v7831 - v8035)
  t642 = (v7917 + extract<31:0>(v7814))
  t643 = (v8151 & 0x1fffff)
  t644 = (v8061 - v8035)
  t645 = extract<63:56>(v8198)
  t646 = extract<55:48>(v8198)
  t647 = extract<47:40>(v8198)
  t648 = extract<39:32>(v8198)
  t649 = extract<31:24>(v8198)
  t650 = extract<23:16>(v8198)
  t651 = extract<15:8>(v8198)
  t652 = extract<63:56>(v8213)
  t653 = extract<55:48>(v8213)
  t654 = extract<47:40>(v8213)
  t655 = extract<39:32>(v8213)
  t656 = extract<31:24>(v8213)
  t657 = extract<23:16>(v8213)
  t658 = extract<15:8>(v8213)
  t659 = extract<63:56>(v8226)
  t660 = extract<55:48>(v8226)
  t661 = extract<47:40>(v8226)
  t662 = extract<39:32>(v8226)
  t663 = extract<31:24>(v8226)
  t664 = extract<23:16>(v8226)
  t665 = extract<15:8>(v8226)
  t666 = (v8016 + v7849)
  t667 = -(v8268)
  t668 = (v8277 & 0x1fffff)
  t669 = (((((v8291 == 1) ? 0x1 : 0x0) & ((((~(v7934) & ~(v7938)) == 1) ? 0x1 : 0x0) | (((v7992 == 1) ? 0x1 : 0x0) & v7747))) | (((~(v8192) & ~(v8196)) == 1) ? 0x1 : 0x0)) ^ (((((v8165 == 1) ? 0x1 : 0x0) & ((((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7878))) | (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8094) | extract<7:0>(v8085)) ^ (extract<7:0>(v8094) ^ extract<7:0>(v8085)))))
  t670 = zext<?>(v8316)
  t671 = extract<63:56>(v8525)
  t672 = extract<55:48>(v8525)
  t673 = extract<47:40>(v8525)
  t674 = extract<39:32>(v8525)
  t675 = extract<31:24>(v8525)
  t676 = extract<23:16>(v8525)
  t677 = extract<15:8>(v8525)
  t678 = extract<63:56>(v8781)
  t679 = extract<55:48>(v8781)
  t680 = extract<47:40>(v8781)
  t681 = extract<39:32>(v8781)
  t682 = extract<31:24>(v8781)
  t683 = extract<23:16>(v8781)
  t684 = extract<15:8>(v8781)
  t685 = extract<63:56>(v8897)
  t686 = extract<55:48>(v8897)
  t687 = extract<47:40>(v8897)
  t688 = extract<39:32>(v8897)
  t689 = extract<31:24>(v8897)
  t690 = extract<23:16>(v8897)
  t691 = extract<15:8>(v8897)
  t692 = ((((v6009 == 1) ? 0x1 : 0x0) & ((v5935 == 1) ? 0x1 : 0x0)) & ((v5861 == 1) ? 0x1 : 0x0))
  t693 = zext<?>(v9289)
  t694 = extract<63:56>(v9699)
  t695 = extract<55:48>(v9699)
  t696 = extract<47:40>(v9699)
  t697 = extract<39:32>(v9699)
  t698 = extract<31:24>(v9699)
  t699 = extract<23:16>(v9699)
  t700 = extract<15:8>(v9699)
  t701 = extract<63:56>(v9820)
  t702 = extract<55:48>(v9820)
  t703 = extract<47:40>(v9820)
  t704 = extract<39:32>(v9820)
  t705 = extract<31:24>(v9820)
  t706 = extract<23:16>(v9820)
  t707 = extract<15:8>(v9820)
  t708 = extract<7:0>(v10096)
  t709 = (0x2 * extract<7:0>(v10096))
  t710 = (0x3 * extract<7:0>(v10096))
  t711 = (0x4 * extract<7:0>(v10096))
  t712 = (0x5 * extract<7:0>(v10096))
  t713 = (0x6 * extract<7:0>(v10096))
  t714 = (0x7 * extract<7:0>(v10096))
  t715 = (0x8 * extract<7:0>(v10096))
  t716 = (0x9 * extract<7:0>(v10096))
  t717 = (0xa * extract<7:0>(v10096))
  t718 = (0xb * extract<7:0>(v10096))
  t719 = (0xc * extract<7:0>(v10096))
  t720 = (0xd * extract<7:0>(v10096))
  t721 = (0xe * extract<7:0>(v10096))
  t722 = (0xf * extract<7:0>(v10096))
  t723 = (0x10 * extract<7:0>(v10096))
  t724 = (0x11 * extract<7:0>(v10096))
  t725 = (0x12 * extract<7:0>(v10096))
  t726 = (0x13 * extract<7:0>(v10096))
  t727 = (0x14 * extract<7:0>(v10096))
  t728 = (0x15 * extract<7:0>(v10096))
  t729 = (0x16 * extract<7:0>(v10096))
  t730 = (0x17 * extract<7:0>(v10096))
  t731 = (0x18 * extract<7:0>(v10096))
  t732 = (0x19 * extract<7:0>(v10096))
  t733 = (0x1a * extract<7:0>(v10096))
  t734 = (0x1b * extract<7:0>(v10096))
  t735 = (0x1c * extract<7:0>(v10096))
  t736 = (0x1d * extract<7:0>(v10096))
  t737 = (0x1e * extract<7:0>(v10096))
  t738 = (0x1f * extract<7:0>(v10096))
  t739 = (0x20 * extract<7:0>(v10096))
  t740 = (0x21 * extract<7:0>(v10096))
  t741 = (0x22 * extract<7:0>(v10096))
  t742 = (0x23 * extract<7:0>(v10096))
  t743 = (0x24 * extract<7:0>(v10096))
  t744 = (0x25 * extract<7:0>(v10096))
  t745 = (0x26 * extract<7:0>(v10096))
  t746 = (0x27 * extract<7:0>(v10096))
  t747 = (0x28 * extract<7:0>(v10096))
  t748 = (0x29 * extract<7:0>(v10096))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142865c0f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141146107: mov rbp, rsp
    rbp = v2770;

    // 0x141146111: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141146119: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141146121: mov r10, r12
    r10 = v2673;

    // 0x14114613a: mov rdx, rcx
    rdx = v2826;

    // 0x141146151: mov rax, rdi
    rax = v2792;

    // 0x141146154: mov r9, rdi
    r9 = v2792;

    // 0x1411461ae: mov r12, r8
    r12 = v2794;

    // 0x14114621f: mov rsi, rdx
    rsi = v2828;

    // 0x14114628f: imul rdi, rdx
    rdi = v3206;

    // 0x1411462cc: imul rcx, rdx
    rcx = v3275;

    // 0x1411462fe: add rdi, rdx
    rdi = v3341;

    // 0x141146308: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2406;

    // 0x141146314: mov rbx, rcx
    rbx = v3372;

    // 0x14114631a: mov r14, rcx
    r14 = v3372;

    // 0x14114631d: mov r13, rcx
    r13 = v3372;

    // 0x14114632e: mov r10, r8
    r10 = v3403;

    // 0x14114633c: add r10, rdx
    r10 = v3416;

    // 0x141146346: mov rax, r11
    rax = v3428;

    // 0x14114634d: add rax, r10
    rax = v3420;

    // 0x14114636a: mov r15, rax
    r15 = v3441;

    // 0x141146370: mov rsi, rax
    rsi = v3441;

    // 0x141146373: add rax, r9
    rax = v3465;

    // 0x141146376: add r15, r15
    r15 = v3469;

    // 0x141146379: mov r9, rax
    r9 = v3478;

    // 0x14114637c: sub rax, r15
    rax = v3478;

    // 0x1411463b7: mov rbx, r13
    rbx = v3387;

    // 0x1411463ca: mov rdi, rcx
    rdi = v3458;

    // 0x14114641c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x141146420: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x141146445: mov rcx, r13
    rcx = v3387;

    // 0x141146456: mov rax, rcx
    rax = v3806;

    // 0x14114645c: mov rsi, rax
    rsi = v3817;

    // 0x14114647c: imul r8, qword ptr [rbp - 0x10]
    r8 = v3785;

    // 0x141146481: add rax, rsi
    rax = v3822;

    // 0x1411464b3: mov r10, rax
    r10 = v3846;

    // 0x1411464ba: mov rsi, rax
    rsi = v3846;

    // 0x141146500: mov r14, rax
    r14 = v3846;

    // 0x14114658e: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x14114659f: imul rax, qword ptr [rbp - 0xa8]
    rax = v4267;

    // 0x1411465bf: add rax, rdx
    rax = v4308;

    // 0x1411465d3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3387;

    // 0x1411465d7: mov rdx, rdi
    rdx = v4359;

    // 0x1411465da: xor rdx, rax
    rdx = v4357;

    // 0x1411465e1: mov rcx, rdx
    rcx = v4370;

    // 0x1411465e8: mov rsi, rdx
    rsi = v4370;

    // 0x1411465ff: mov r9, rdi
    r9 = v4359;

    // 0x141146602: xor r9, r8
    r9 = v4406;

    // 0x141146609: mov rcx, r9
    rcx = v4417;

    // 0x141146610: mov rdx, r9
    rdx = v4417;

    // 0x141146632: mov r9, rdi
    r9 = v4359;

    // 0x141146635: xor r9, r8
    r9 = v4468;

    // 0x14114663c: mov rcx, r9
    rcx = v4479;

    // 0x141146643: mov r10, r9
    r10 = v4479;

    // 0x14114667b: mov r9, rdi
    r9 = v4359;

    // 0x14114667e: xor r9, rsi
    r9 = v4545;

    // 0x141146685: mov rcx, r9
    rcx = v4556;

    // 0x14114668c: mov r10, r9
    r10 = v4556;

    // 0x1411466c0: mov r9, rdi
    r9 = v4359;

    // 0x1411466c3: xor r9, r8
    r9 = v4628;

    // 0x1411466ca: mov rcx, r9
    rcx = v4639;

    // 0x1411466d1: mov r10, r9
    r10 = v4639;

    // 0x1411466fc: mov rdi, rcx
    rdi = v4700;

    // 0x141146706: mov r13, qword ptr [rbp - 0x48]
    r13 = v2673;

    // 0x14114670a: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x14114671b: mov r9, rcx
    r9 = v4722;

    // 0x14114671e: mov rsi, rcx
    rsi = v4722;

    // 0x141146721: xor r9, rdx
    r9 = t1;

    // 0x141146724: imul r9, rdx
    r9 = t2;

    // 0x141146728: mov rcx, r9
    rcx = v4737;

    // 0x14114672b: shr rcx, 0x3c
    rcx = t3;

    // 0x14114672f: mov r8, r9
    r8 = v4737;

    // 0x141146732: shr r8, 0x20
    r8 = t4;

    // 0x141146736: shr r8, cl
    r8 = t5;

    // 0x141146743: mov r11, rsi
    r11 = v4728;

    // 0x141146746: mov r14, rsi
    r14 = v4728;

    // 0x141146749: xor r11, r10
    r11 = t6;

    // 0x14114674c: imul r11, r10
    r11 = t7;

    // 0x141146750: mov rcx, r11
    rcx = v4779;

    // 0x141146753: shr rcx, 0x3c
    rcx = t8;

    // 0x141146757: mov rsi, r11
    rsi = v4779;

    // 0x14114675a: shr rsi, 0x20
    rsi = t9;

    // 0x14114675e: shr rsi, cl
    rsi = t10;

    // 0x141146761: xor r8, r9
    r8 = t11;

    // 0x141146764: imul r8, rdx
    r8 = t12;

    // 0x141146768: xor rsi, r11
    rsi = t13;

    // 0x14114676b: imul rsi, r10
    rsi = t14;

    // 0x141146773: mov r12, qword ptr [rbp - 0x10]
    r12 = v3174;

    // 0x141146787: sub rdx, rax
    rdx = v4845;

    // 0x141146791: imul rdx, rcx
    rdx = v4847;

    // 0x141146795: xor r8, rsi
    r8 = t15;

    // 0x1411467a4: xor r9, r8
    r9 = t16;

    // 0x1411467a7: setne cl
    rcx = t17;

    // 0x1411467bb: mov r10, r14
    r10 = v4770;

    // 0x1411467be: xor r10, r8
    r10 = t18;

    // 0x1411467c1: imul r10, r8
    r10 = t19;

    // 0x1411467c5: mov rcx, r10
    rcx = v4919;

    // 0x1411467c8: shr rcx, 0x3c
    rcx = t20;

    // 0x1411467cc: mov r11, r10
    r11 = v4919;

    // 0x1411467cf: shr r11, 0x20
    r11 = t21;

    // 0x1411467d3: shr r11, cl
    r11 = t22;

    // 0x1411467d6: xor r11, r10
    r11 = t23;

    // 0x1411467d9: imul r11, r8
    r11 = t24;

    // 0x1411467dd: xor r11, rsi
    r11 = t25;

    // 0x1411467ec: xor rcx, r11
    rcx = t26;

    // 0x1411467ef: setne dil
    rdi = t27;

    // 0x1411467fa: or rcx, r9
    rcx = t28;

    // 0x1411467fd: sete bl
    rbx = t29;

    // 0x141146800: and bl, r12b
    rbx = t30;

    // 0x141146814: mov r8, r14
    r8 = v4770;

    // 0x141146817: xor r8, rdi
    r8 = t31;

    // 0x14114681a: imul r8, rdi
    r8 = t32;

    // 0x14114681e: mov rcx, r8
    rcx = v5033;

    // 0x141146821: shr rcx, 0x3c
    rcx = t33;

    // 0x141146825: mov r9, r8
    r9 = v5033;

    // 0x141146828: shr r9, 0x20
    r9 = t34;

    // 0x14114682c: shr r9, cl
    r9 = t35;

    // 0x14114682f: xor r9, r8
    r9 = t36;

    // 0x141146832: imul r9, rdi
    r9 = t37;

    // 0x141146836: xor r9, rsi
    r9 = t38;

    // 0x141146848: setne dil
    rdi = t39;

    // 0x141146858: sete dil
    rdi = t40;

    // 0x14114685c: movzx ecx, bl
    rcx = t41;

    // 0x14114685f: and edi, ecx
    rdi = t42;

    // 0x141146861: mov r10, rdi
    r10 = v5119;

    // 0x141146872: mov r8, r14
    r8 = v4770;

    // 0x141146875: xor r8, rdi
    r8 = t43;

    // 0x141146878: imul r8, rdi
    r8 = t44;

    // 0x14114687c: mov rcx, r8
    rcx = v5150;

    // 0x14114687f: shr rcx, 0x3c
    rcx = t45;

    // 0x141146883: mov r9, r8
    r9 = v5150;

    // 0x141146886: shr r9, 0x20
    r9 = t46;

    // 0x14114688a: shr r9, cl
    r9 = t47;

    // 0x14114688d: xor r9, r8
    r9 = t48;

    // 0x141146890: imul r9, rdi
    r9 = t49;

    // 0x141146894: xor r9, rsi
    r9 = t50;

    // 0x14114689e: add rdx, rax
    rdx = v4868;

    // 0x1411468a1: mov rcx, r9
    rcx = v5190;

    // 0x1411468a4: sub rcx, rdx
    rcx = t51;

    // 0x1411468b1: add rax, rcx
    rax = t52;

    // 0x1411468c2: mov r9, rsi
    r9 = v5236;

    // 0x1411468cc: mov rcx, r9
    rcx = v5249;

    // 0x1411468d3: mov rdi, r9
    rdi = v5249;

    // 0x1411468dd: imul rax, r10
    rax = t53;

    // 0x1411468e1: add rax, rdx
    rax = t54;

    // 0x1411468f5: mov r8, rsi
    r8 = v5236;

    // 0x1411468ff: mov rcx, r8
    rcx = v5312;

    // 0x141146906: mov r9, r8
    r9 = v5312;

    // 0x141146917: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3235;

    // 0x14114692d: sub rdx, rax
    rdx = t55;

    // 0x141146937: imul rdx, rcx
    rdx = v5365;

    // 0x14114694b: sete r14b
    r14 = t56;

    // 0x14114695d: mov r9, rsi
    r9 = v5236;

    // 0x141146967: mov rcx, r9
    rcx = v5424;

    // 0x14114696e: mov r10, r9
    r10 = v5424;

    // 0x1411469a1: mov r9, rsi
    r9 = v5236;

    // 0x1411469ab: mov rcx, r9
    rcx = v5498;

    // 0x1411469b2: mov r10, r9
    r10 = v5498;

    // 0x1411469ec: mov rcx, rsi
    rcx = v5570;

    // 0x1411469f3: mov r9, rsi
    r9 = v5570;

    // 0x141146a0e: mov r8, r9
    r8 = v5610;

    // 0x141146a11: sub r8, rax
    r8 = t57;

    // 0x141146a14: sub r8, rdx
    r8 = t58;

    // 0x141146a17: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141146a28: mov r10, rsi
    r10 = v5646;

    // 0x141146a2b: xor r10, r9
    r10 = t59;

    // 0x141146a2e: imul r10, r9
    r10 = t60;

    // 0x141146a32: mov rcx, r10
    rcx = v5659;

    // 0x141146a35: shr rcx, 0x3c
    rcx = t61;

    // 0x141146a39: mov r11, r10
    r11 = v5659;

    // 0x141146a3c: shr r11, 0x20
    r11 = t62;

    // 0x141146a40: shr r11, cl
    r11 = t63;

    // 0x141146a4d: add rdi, r8
    rdi = t64;

    // 0x141146a50: xor r11, r10
    r11 = t65;

    // 0x141146a53: imul r11, r9
    r11 = t66;

    // 0x141146a61: mov r10, rsi
    r10 = v5646;

    // 0x141146a64: xor r10, r8
    r10 = t67;

    // 0x141146a67: imul r10, r8
    r10 = t68;

    // 0x141146a6b: mov rcx, r10
    rcx = v5720;

    // 0x141146a6e: shr rcx, 0x3c
    rcx = t69;

    // 0x141146a72: mov r9, r10
    r9 = v5720;

    // 0x141146a75: shr r9, 0x20
    r9 = t70;

    // 0x141146a79: shr r9, cl
    r9 = t71;

    // 0x141146a7c: xor r9, r10
    r9 = t72;

    // 0x141146a7f: imul r9, r8
    r9 = t73;

    // 0x141146a99: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2828;

    // 0x141146aa0: lea r8, [rdx + rdi]
    r8 = v5386;

    // 0x141146aa4: add r8, rax
    r8 = t74;

    // 0x141146ab1: sub r10, r8
    r10 = t75;

    // 0x141146abf: xor r11, r9
    r11 = t76;

    // 0x141146acf: sete r12b
    r12 = t77;

    // 0x141146ae1: mov rbx, rsi
    rbx = v5646;

    // 0x141146ae4: xor rbx, r11
    rbx = t78;

    // 0x141146ae7: imul rbx, r11
    rbx = t79;

    // 0x141146aeb: mov rcx, rbx
    rcx = v5880;

    // 0x141146aee: shr rcx, 0x3c
    rcx = t80;

    // 0x141146af2: mov r14, rbx
    r14 = v5880;

    // 0x141146af5: shr r14, 0x20
    r14 = t81;

    // 0x141146af9: shr r14, cl
    r14 = t82;

    // 0x141146afc: xor r14, rbx
    r14 = t83;

    // 0x141146aff: imul r14, r11
    r14 = t84;

    // 0x141146b03: xor r14, r9
    r14 = t85;

    // 0x141146b13: sete r15b
    r15 = t86;

    // 0x141146b25: mov rbx, rsi
    rbx = v5646;

    // 0x141146b28: xor rbx, r11
    rbx = t87;

    // 0x141146b2b: imul rbx, r11
    rbx = t88;

    // 0x141146b2f: mov rcx, rbx
    rcx = v5954;

    // 0x141146b32: shr rcx, 0x3c
    rcx = t89;

    // 0x141146b36: mov r14, rbx
    r14 = v5954;

    // 0x141146b39: shr r14, 0x20
    r14 = t90;

    // 0x141146b3d: shr r14, cl
    r14 = t91;

    // 0x141146b40: xor r14, rbx
    r14 = t92;

    // 0x141146b43: imul r14, r11
    r14 = t93;

    // 0x141146b47: xor r14, r9
    r14 = t94;

    // 0x141146b57: sete r14b
    r14 = t95;

    // 0x141146b69: xor rsi, r11
    rsi = t96;

    // 0x141146b6c: imul rsi, r11
    rsi = t97;

    // 0x141146b70: mov rcx, rsi
    rcx = v6026;

    // 0x141146b73: shr rcx, 0x3c
    rcx = t98;

    // 0x141146b77: mov rbx, rsi
    rbx = v6026;

    // 0x141146b7a: shr rbx, 0x20
    rbx = t99;

    // 0x141146b7e: shr rbx, cl
    rbx = t100;

    // 0x141146b81: xor rbx, rsi
    rbx = t101;

    // 0x141146b84: imul rbx, r11
    rbx = t102;

    // 0x141146b88: xor rbx, r9
    rbx = t103;

    // 0x141146b92: mov rcx, rbx
    rcx = v6066;

    // 0x141146b95: sub rcx, rax
    rcx = t104;

    // 0x141146b98: sub rcx, rdx
    rcx = t105;

    // 0x141146b9b: sub rcx, rdi
    rcx = v6094;

    // 0x141146b9e: sub rcx, r10
    rcx = v6102;

    // 0x141146bab: add rax, rcx
    rax = t106;

    // 0x141146bae: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141146bb9: add r8, rcx
    r8 = t107;

    // 0x141146bbc: add r8, r10
    r8 = v6141;

    // 0x141146bc9: add rdx, r8
    rdx = t108;

    // 0x141146bcc: and r15b, r12b
    r15 = t109;

    // 0x141146bcf: and r15b, r14b
    r15 = t110;

    // 0x141146bd2: movzx ecx, r15b
    rcx = t111;

    // 0x141146bdd: mov rbx, rcx
    rbx = v6185;

    // 0x141146be7: add rdx, rax
    rdx = v6159;

    // 0x141146bfb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x141146c04: mov r10, rdx
    r10 = v6230;

    // 0x141146c0d: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x141146c11: mov rsi, rdx
    rsi = v6258;

    // 0x141146c14: mov r8, rdx
    r8 = v6258;

    // 0x141146c17: shr rsi, cl
    rsi = t112;

    // 0x141146c1a: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x141146c1e: mov rcx, r11
    rcx = v6271;

    // 0x141146c24: mov rdx, rcx
    rdx = v6275;

    // 0x141146c38: mov rcx, rdi
    rcx = v6296;

    // 0x141146c3e: mov r9, rcx
    r9 = v6300;

    // 0x141146c44: add rsi, r9
    rsi = t113;

    // 0x141146c47: imul rsi, qword ptr [rbp - 0x58]
    rsi = v6318;

    // 0x141146c4f: add rdx, r8
    rdx = t114;

    // 0x141146c52: sub rdx, rsi
    rdx = t115;

    // 0x141146c55: add rdx, rdi
    rdx = t116;

    // 0x141146c62: imul rdi, r8
    rdi = t117;

    // 0x141146c66: mov r14, r8
    r14 = v6262;

    // 0x141146c6d: add rdi, r9
    rdi = t118;

    // 0x141146c7a: imul r8, r14
    r8 = t119;

    // 0x141146c7e: add r8, r9
    r8 = t120;

    // 0x141146c81: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x141146c88: sub r9, r11
    r9 = t121;

    // 0x141146c92: add rcx, r9
    rcx = t122;

    // 0x141146c95: sub rcx, rsi
    rcx = t123;

    // 0x141146c98: sub rdi, rsi
    rdi = t124;

    // 0x141146c9b: sub r8, rsi
    r8 = t125;

    // 0x141146ca1: add rax, rsi
    rax = t126;

    // 0x141146ca4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5119;

    // 0x141146ca8: imul rsi, rdx
    rsi = t127;

    // 0x141146cac: sub rcx, rsi
    rcx = t128;

    // 0x141146caf: sub rdx, rsi
    rdx = t129;

    // 0x141146cb2: sub rdi, rsi
    rdi = t130;

    // 0x141146cb5: sub r8, rsi
    r8 = t131;

    // 0x141146cb8: add rax, rsi
    rax = t132;

    // 0x141146cbb: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6478;

    // 0x141146cc0: sub rdx, rcx
    rdx = t133;

    // 0x141146cc3: sub rdi, rcx
    rdi = t134;

    // 0x141146cc6: sub r8, rcx
    r8 = t135;

    // 0x141146cc9: add rax, rcx
    rax = t136;

    // 0x141146cd1: sub rdi, rdx
    rdi = v6530;

    // 0x141146cd4: sub r8, rdx
    r8 = v6538;

    // 0x141146cd7: add rax, rdx
    rax = v6546;

    // 0x141146cdf: sub r8, rdi
    r8 = v6566;

    // 0x141146ce2: add rax, rdi
    rax = v6574;

    // 0x141146cef: add rcx, rax
    rcx = t137;

    // 0x141146cf6: add rcx, r8
    rcx = v6604;

    // 0x141146d0d: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x141146d17: mov eax, r9d
    rax = t138;

    // 0x141146d1a: and eax, r11d
    rax = t139;

    // 0x141146d22: mov edx, r9d
    rdx = t140;

    // 0x141146d25: and edx, esi
    rdx = t141;

    // 0x141146d27: add edx, edx
    rdx = t142;

    // 0x141146d29: add esi, r9d
    rsi = t143;

    // 0x141146d2c: and esi, r11d
    rsi = t144;

    // 0x141146d2f: neg edx
    rdx = t145;

    // 0x141146d31: lea edi, [r9 + rdx]
    rdi = t146;

    // 0x141146d35: add edi, 0xf5e36
    rdi = t147;

    // 0x141146d3b: and edi, r11d
    rdi = t148;

    // 0x141146d3e: mov rdx, r9
    rdx = v6644;

    // 0x141146d41: shr rdx, 0x15
    rdx = t149;

    // 0x141146d45: mov r12d, edx
    r12 = t150;

    // 0x141146d48: and r12d, r11d
    r12 = t151;

    // 0x141146d4b: mov r15, r9
    r15 = v6644;

    // 0x141146d4e: shr r15, 0x14
    r15 = t152;

    // 0x141146d52: and r15d, 0x10d614
    r15 = t153;

    // 0x141146d5e: seta r10b
    r10 = t154;

    // 0x141146d64: adc edx, 0x186b0a
    rdx = t155;

    // 0x141146d6a: mov eax, edx
    rax = t155;

    // 0x141146d6c: sub eax, r15d
    rax = t156;

    // 0x141146d6f: sub eax, r10d
    rax = t157;

    // 0x141146d72: mov r14d, eax
    r14 = t157;

    // 0x141146d75: shl rax, 0x15
    rax = t158;

    // 0x141146d79: or rdi, rax
    rdi = t159;

    // 0x141146d7c: and r14d, r11d
    r14 = t160;

    // 0x141146d7f: mov rsi, r9
    rsi = v6644;

    // 0x141146d82: shr rsi, 0x2a
    rsi = t161;

    // 0x141146d86: mov eax, esi
    rax = t162;

    // 0x141146d88: and eax, r11d
    rax = t163;

    // 0x141146d8e: mov rax, r9
    rax = v6644;

    // 0x141146d91: shr rax, 0x29
    rax = t164;

    // 0x141146d95: and eax, 0x17c715
    rax = t165;

    // 0x141146d9a: and edx, r11d
    rdx = t166;

    // 0x141146da3: seta r8b
    r8 = t167;

    // 0x141146da7: or r15d, r10d
    r15 = t168;

    // 0x141146daa: neg r15d
    r15 = t169;

    // 0x141146db7: sete r14b
    r14 = t170;

    // 0x141146dbb: mov r15d, r14d
    r15 = t171;

    // 0x141146dbe: and r15d, r10d
    r15 = t172;

    // 0x141146dc1: or r15d, r8d
    r15 = t173;

    // 0x141146dda: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141146de8: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141146df3: mov edx, dword ptr [r13 + 0x158]
    rdx = t174;

    // 0x141146e1d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2882;

    // 0x141146e26: mov r12, qword ptr [rbp - 0x98]
    r12 = v2982;

    // 0x141146e32: mov r12, qword ptr [rbp - 0x90]
    r12 = v3024;

    // 0x141146e3e: adc esi, 0x1be38a
    rsi = t175;

    // 0x141146e44: mov r12, qword ptr [rbp - 0x88]
    r12 = v3066;

    // 0x141146e54: mov r12d, esi
    r12 = t175;

    // 0x141146e57: sub r12d, eax
    r12 = t176;

    // 0x141146e5a: sub r12d, r15d
    r12 = t177;

    // 0x141146e5d: mov r13d, r12d
    r13 = t177;

    // 0x141146e60: shl r12, 0x2a
    r12 = t178;

    // 0x141146e6e: and rdi, rcx
    rdi = t179;

    // 0x141146e71: or rdi, r12
    rdi = t180;

    // 0x141146e74: mov r12, r9
    r12 = v6644;

    // 0x141146e77: shr r12, 0x3e
    r12 = t181;

    // 0x141146e7b: mov rcx, r9
    rcx = v6644;

    // 0x141146e7e: shr rcx, 0x3f
    rcx = t182;

    // 0x141146e82: xor ecx, r12d
    rcx = t183;

    // 0x141146e85: and r13d, r11d
    r13 = t184;

    // 0x141146e88: and esi, r11d
    rsi = t185;

    // 0x141146e8e: seta r12b
    r12 = t186;

    // 0x141146e92: xor r12b, cl
    r12 = t187;

    // 0x141146e98: seta cl
    rcx = t188;

    // 0x141146e9b: and r14b, r10b
    r14 = t189;

    // 0x141146e9e: or r8b, r14b
    r8 = t190;

    // 0x141146ea1: add r15d, eax
    r15 = t191;

    // 0x141146ea4: neg r15d
    r15 = t192;

    // 0x141146eae: sete al
    rax = t193;

    // 0x141146eb1: and al, r8b
    rax = t194;

    // 0x141146eb4: or al, cl
    rax = t195;

    // 0x141146eb6: xor al, r12b
    rax = t196;

    // 0x141146eb9: movzx ecx, al
    rcx = t197;

    // 0x141146ebc: shl rcx, 0x3f
    rcx = t198;

    // 0x141146ec0: btr rdi, 0x3f
    rdi = t199;

    // 0x141146ec5: mov rax, qword ptr [rbp - 0xc0]
    rax = v6275;

    // 0x141146edd: add rdi, r8
    rdi = t200;

    // 0x141146ee0: add rdi, rcx
    rdi = t201;

    // 0x141146ee3: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7327;

    // 0x141146ee8: add rax, r9
    rax = t202;

    // 0x141146eeb: sub rax, rdi
    rax = t203;

    // 0x141146eee: add rax, rsi
    rax = t204;

    // 0x141146efb: imul rsi, r9
    rsi = t205;

    // 0x141146eff: add rdx, r8
    rdx = t206;

    // 0x141146f02: add rsi, r8
    rsi = t207;

    // 0x141146f05: sub rdx, rdi
    rdx = t208;

    // 0x141146f08: sub rsi, rdi
    rsi = t209;

    // 0x141146f0b: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x141146f12: add rbx, rdi
    rbx = t210;

    // 0x141146f15: mov rcx, rax
    rcx = v7355;

    // 0x141146f18: imul rcx, qword ptr [rbp - 0x50]
    rcx = t211;

    // 0x141146f1d: sub rdx, rcx
    rdx = t212;

    // 0x141146f20: sub rax, rcx
    rax = t213;

    // 0x141146f23: sub rsi, rcx
    rsi = t214;

    // 0x141146f26: add rbx, rcx
    rbx = t215;

    // 0x141146f29: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7425;

    // 0x141146f2e: sub rax, rdx
    rax = t216;

    // 0x141146f31: sub rsi, rdx
    rsi = t217;

    // 0x141146f34: add rbx, rdx
    rbx = t218;

    // 0x141146f37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5778;

    // 0x141146f3b: or rcx, qword ptr [rbp - 0x78]
    rcx = v5829;

    // 0x141146f4a: sub rsi, rax
    rsi = v7469;

    // 0x141146f4d: add rbx, rax
    rbx = v7477;

    // 0x141146f5a: add rax, rbx
    rax = t219;

    // 0x141146f5d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6185;

    // 0x141146f68: add rax, rsi
    rax = v7527;

    // 0x141146f72: mov r15, qword ptr [rbp - 0x30]
    r15 = v6990;

    // 0x141146f76: mov ecx, r15d
    rcx = t220;

    // 0x141146f79: mov r13, qword ptr [rbp - 0x38]
    r13 = v6262;

    // 0x141146f7d: or ecx, r13d
    rcx = t221;

    // 0x141146f80: lea ebx, [r15 + r13]
    rbx = t222;

    // 0x141146f84: mov eax, ebx
    rax = t222;

    // 0x141146f86: sub ebx, ecx
    rbx = t223;

    // 0x141146f9a: add rsi, r8
    rsi = v7401;

    // 0x141146fb6: mov esi, r15d
    rsi = t224;

    // 0x141146fbe: and esi, ecx
    rsi = t225;

    // 0x141146fc0: and eax, ecx
    rax = t226;

    // 0x141146fc2: and ebx, ecx
    rbx = t227;

    // 0x141146fca: mov rcx, r13
    rcx = v7565;

    // 0x141146fcd: shr rcx, 0x15
    rcx = t228;

    // 0x141146fd1: mov r12, r15
    r12 = v7560;

    // 0x141146fd4: shr r12, 0x15
    r12 = t229;

    // 0x141146fd8: mov edx, r12d
    rdx = t230;

    // 0x141146fdb: and edx, r14d
    rdx = t231;

    // 0x141146fde: lea r8d, [r12 + rcx]
    r8 = t232;

    // 0x141146fe2: or r12d, ecx
    r12 = t233;

    // 0x141146fea: seta r9b
    r9 = t234;

    // 0x141146ff2: seta dil
    rdi = t235;

    // 0x141146ff9: add r8d, r9d
    r8 = t236;

    // 0x141146ffc: mov r10d, r9d
    r10 = t237;

    // 0x141146fff: mov esi, r8d
    rsi = t236;

    // 0x141147002: sub r8d, r12d
    r8 = t238;

    // 0x141147005: sub r8d, edi
    r8 = t239;

    // 0x141147008: mov edi, r8d
    rdi = t239;

    // 0x14114700b: shl r8, 0x15
    r8 = t240;

    // 0x14114700f: or rbx, r8
    rbx = t241;

    // 0x141147012: and esi, r14d
    rsi = t242;

    // 0x141147015: and edi, r14d
    rdi = t243;

    // 0x141147018: shr r13, 0x2a
    r13 = t244;

    // 0x14114701c: shr r15, 0x2a
    r15 = t245;

    // 0x141147020: mov eax, r15d
    rax = t246;

    // 0x141147023: and eax, r14d
    rax = t247;

    // 0x141147029: lea eax, [r15 + r13]
    rax = t248;

    // 0x14114702d: or r15d, r13d
    r15 = t249;

    // 0x141147035: seta r9b
    r9 = t250;

    // 0x141147040: add ecx, r10d
    rcx = t251;

    // 0x14114704c: sete r8b
    r8 = t252;

    // 0x141147050: mov edx, r8d
    rdx = t253;

    // 0x141147053: and edx, r10d
    rdx = t254;

    // 0x141147056: or edx, r9d
    rdx = t255;

    // 0x14114705e: seta r11b
    r11 = t256;

    // 0x14114706c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3353;

    // 0x141147073: mov r10, qword ptr [rbp - 0x108]
    r10 = v4338;

    // 0x14114707e: mov ecx, dword ptr [rbp - 0x20]
    rcx = t257;

    // 0x141147081: add r12d, ecx
    r12 = t258;

    // 0x141147084: neg r12d
    r12 = t259;

    // 0x141147090: sete sil
    rsi = t260;

    // 0x14114709e: and rbx, rdi
    rbx = t261;

    // 0x1411470a1: mov r12d, esi
    r12 = t262;

    // 0x1411470a4: and r12d, ecx
    r12 = t263;

    // 0x1411470a7: or r12d, r11d
    r12 = t264;

    // 0x1411470aa: add eax, edx
    rax = t265;

    // 0x1411470ac: mov edi, eax
    rdi = t265;

    // 0x1411470ae: and edi, r14d
    rdi = t266;

    // 0x1411470b1: sub eax, r15d
    rax = t267;

    // 0x1411470b4: sub eax, r12d
    rax = t268;

    // 0x1411470b7: and r14d, eax
    r14 = t269;

    // 0x1411470ba: shl rax, 0x2a
    rax = t270;

    // 0x1411470be: or rbx, rax
    rbx = t271;

    // 0x1411470c1: mov rax, qword ptr [rbp - 0x30]
    rax = v6990;

    // 0x1411470c5: shr rax, 0x3f
    rax = t272;

    // 0x1411470c9: mov r10, qword ptr [rbp - 0x38]
    r10 = v6262;

    // 0x1411470cd: shr r10, 0x3f
    r10 = t273;

    // 0x1411470d1: mov ecx, r10d
    rcx = t274;

    // 0x1411470d4: xor cl, al
    rcx = t275;

    // 0x1411470d6: or r10b, al
    r10 = t276;

    // 0x1411470d9: xor r10b, cl
    r10 = t277;

    // 0x1411470dc: mov rcx, r10
    rcx = v8118;

    // 0x1411470e2: seta r10b
    r10 = t278;

    // 0x1411470e6: and r8b, byte ptr [rbp - 0xac]
    r8 = t279;

    // 0x1411470ed: or r9b, r8b
    r9 = t280;

    // 0x1411470f0: add edx, r13d
    rdx = t281;

    // 0x1411470f9: sete al
    rax = t282;

    // 0x1411470fc: and al, r9b
    rax = t283;

    // 0x1411470ff: or al, r10b
    rax = t284;

    // 0x141147102: xor al, cl
    rax = t285;

    // 0x141147107: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6209;

    // 0x14114710e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x141147115: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6616;

    // 0x141147120: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7541;

    // 0x14114712b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7599;

    // 0x141147136: seta cl
    rcx = t286;

    // 0x141147139: and sil, byte ptr [rbp - 0x20]
    rsi = t287;

    // 0x14114713d: or r11b, sil
    r11 = t288;

    // 0x141147140: add r12d, r15d
    r12 = t289;

    // 0x141147143: neg r12d
    r12 = t290;

    // 0x14114714d: sete dl
    rdx = t291;

    // 0x141147150: and dl, r11b
    rdx = t292;

    // 0x141147153: or dl, cl
    rdx = t293;

    // 0x141147155: xor dl, al
    rdx = t294;

    // 0x141147157: movzx eax, dl
    rax = t295;

    // 0x14114715a: shl rax, 0x3f
    rax = t296;

    // 0x14114715e: btr rbx, 0x3f
    rbx = t297;

    // 0x141147163: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7620;

    // 0x14114716a: sub rbx, rdx
    rbx = t298;

    // 0x141147177: add rbx, rcx
    rbx = t299;

    // 0x14114717a: add rbx, rax
    rbx = t300;

    // 0x14114717d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4855;

    // 0x141147181: imul rbx, rdi
    rbx = v8350;

    // 0x141147185: add rbx, rdx
    rbx = t301;

    // 0x141147188: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6977;

    // 0x14114718f: sub r10, rbx
    r10 = t302;

    // 0x141147192: add r10, rcx
    r10 = t303;

    // 0x141147195: mov r9, qword ptr [rbp - 0x50]
    r9 = v5119;

    // 0x141147199: mov rax, r9
    rax = v8390;

    // 0x14114719c: imul rax, r10
    rax = t304;

    // 0x1411471aa: mov r11, qword ptr [rbp - 0x28]
    r11 = v2794;

    // 0x1411471b1: sub rdx, rbx
    rdx = t305;

    // 0x1411471b4: sub rdx, rax
    rdx = t306;

    // 0x1411471c1: add rcx, rdx
    rcx = t307;

    // 0x1411471c4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5373;

    // 0x1411471c8: imul rcx, rsi
    rcx = v8427;

    // 0x1411471cc: mov rdx, rsi
    rdx = v8435;

    // 0x1411471cf: mov r12, rsi
    r12 = v8435;

    // 0x1411471d5: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6185;

    // 0x1411471dc: or rdx, r15
    rdx = v8445;

    // 0x1411471df: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7487;

    // 0x1411471e6: or rdx, rsi
    rdx = v8454;

    // 0x1411471e9: or rsi, r15
    rsi = v8452;

    // 0x1411471ec: mov r8, r10
    r8 = v8382;

    // 0x1411471ef: sub r8, rax
    r8 = t308;

    // 0x1411471f2: sub r8, rcx
    r8 = t309;

    // 0x1411471f9: add rax, rbx
    rax = t310;

    // 0x1411471fc: add rax, rcx
    rax = t311;

    // 0x141147209: add rcx, rax
    rcx = t312;

    // 0x14114720c: add rcx, r8
    rcx = v8517;

    // 0x141147223: mov r8, qword ptr [rbp - 0x140]
    r8 = v3736;

    // 0x14114723a: imul rcx, rdi
    rcx = v8565;

    // 0x14114724b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3387;

    // 0x141147256: imul rax, r9
    rax = t313;

    // 0x14114725a: add rcx, rax
    rcx = t314;

    // 0x14114725d: mov r10, qword ptr [rbp - 0x150]
    r10 = v4248;

    // 0x141147264: sub r10, rcx
    r10 = t315;

    // 0x14114728c: add r8, rax
    r8 = t316;

    // 0x14114728f: sub rdi, rax
    rdi = t317;

    // 0x141147292: sub rcx, rax
    rcx = t318;

    // 0x141147295: sub rsi, rax
    rsi = t319;

    // 0x141147298: mov rax, r10
    rax = v8615;

    // 0x14114729b: imul rax, r12
    rax = v8691;

    // 0x14114729f: add r8, rax
    r8 = t320;

    // 0x1411472a2: sub rdi, rax
    rdi = t321;

    // 0x1411472a5: sub rcx, rax
    rcx = t322;

    // 0x1411472a8: sub rsi, rax
    rsi = t323;

    // 0x1411472b0: add r8, rdi
    r8 = v8697;

    // 0x1411472b3: sub rcx, rdi
    rcx = v8713;

    // 0x1411472b6: sub rsi, rdi
    rsi = v8721;

    // 0x1411472be: add r8, rcx
    r8 = v8733;

    // 0x1411472c1: sub rsi, rcx
    rsi = v8749;

    // 0x1411472c8: add rsi, r8
    rsi = v8761;

    // 0x1411472df: mov rdi, r11
    rdi = v8400;

    // 0x1411472ec: mov rcx, r13
    rcx = v8811;

    // 0x1411472f6: mov rsi, rax
    rsi = v8802;

    // 0x1411472fd: mov rax, qword ptr [rbp - 0x100]
    rax = v6405;

    // 0x141147304: add rax, rcx
    rax = t324;

    // 0x141147307: or rdx, r9
    rdx = t325;

    // 0x14114730a: imul rdx, rax
    rdx = t326;

    // 0x141147323: add rdx, rax
    rdx = t327;

    // 0x141147337: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7019;

    // 0x14114733e: mov rcx, r15
    rcx = v8918;

    // 0x14114734f: mov rax, r15
    rax = v8918;

    // 0x141147359: add rdx, rcx
    rdx = v8922;

    // 0x14114735c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7006;

    // 0x141147367: add r11, rdx
    r11 = v8946;

    // 0x141147379: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3235;

    // 0x141147384: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3144;

    // 0x14114738b: or rdx, rcx
    rdx = v9002;

    // 0x14114738e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4895;

    // 0x141147395: or rcx, rdx
    rcx = t328;

    // 0x141147398: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5097;

    // 0x14114739f: or rdx, rcx
    rdx = t329;

    // 0x1411473a2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4982;

    // 0x1411473a9: or rcx, rdx
    rcx = t330;

    // 0x1411473ac: or rax, rcx
    rax = v9038;

    // 0x1411473af: mov rcx, rax
    rcx = v9045;

    // 0x1411473b5: mov r10, rax
    r10 = v9054;

    // 0x1411473b8: mov r9, rdx
    r9 = v9055;

    // 0x1411473bf: add r9, rcx
    r9 = v9063;

    // 0x1411473cc: mov rcx, rax
    rcx = v9054;

    // 0x1411473e0: mov rbx, rax
    rbx = v9085;

    // 0x1411473e3: mov rsi, rdx
    rsi = v9086;

    // 0x1411473e6: add rsi, rcx
    rsi = v9079;

    // 0x1411473e9: mov rax, r9
    rax = v9067;

    // 0x1411473f0: add rsi, rax
    rsi = v9104;

    // 0x1411473f3: add rbx, qword ptr [rbp - 0x20]
    rbx = v8930;

    // 0x141147404: mov rax, r15
    rax = v8918;

    // 0x14114740a: mov r8, rax
    r8 = v9136;

    // 0x141147411: add rdx, r12
    rdx = v9143;

    // 0x141147418: mov r15, r14
    r15 = v8954;

    // 0x14114741b: add rcx, rdx
    rcx = v9147;

    // 0x14114743a: mov rax, r10
    rax = v9059;

    // 0x141147440: mov r11, rax
    r11 = v9183;

    // 0x141147443: mov r10, rdx
    r10 = v9184;

    // 0x141147446: add r10, r14
    r10 = v9177;

    // 0x141147449: add r10, r9
    r10 = v9171;

    // 0x14114744c: mov rax, qword ptr [rbp - 0x70]
    rax = v2828;

    // 0x141147452: add r8, qword ptr [rbp - 0xe0]
    r8 = v2915;

    // 0x141147460: add r8, r11
    r8 = v9217;

    // 0x14114746e: add rbx, r8
    rbx = v9253;

    // 0x141147474: mov dl, byte ptr [rbp - 1]
    rdx = t331;

    // 0x141147477: and dl, byte ptr [rbp - 2]
    rdx = t332;

    // 0x14114747a: and dl, byte ptr [rbp - 4]
    rdx = t333;

    // 0x14114747d: movzx edi, dl
    rdi = t334;

    // 0x141147482: mov rax, qword ptr [rbp - 0xb8]
    rax = v7019;

    // 0x141147496: add rdx, r12
    rdx = v9143;

    // 0x141147499: mov r9, r15
    r9 = v9159;

    // 0x1411474a0: add r9, rdx
    r9 = v9309;

    // 0x1411474a3: add rax, r11
    rax = v9188;

    // 0x1411474a9: sub rax, r8
    rax = v9331;

    // 0x1411474ac: sbb r9, rcx
    r9 = v9339;

    // 0x1411474b7: add rax, rbx
    rax = v9257;

    // 0x1411474bd: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1411474cf: mov rax, qword ptr [rbp - 0xc0]
    rax = v6275;

    // 0x1411474d6: mov r8, qword ptr [rbp - 0x30]
    r8 = v8802;

    // 0x1411474dd: mov r10, qword ptr [rbp - 0x138]
    r10 = v4770;

    // 0x1411474e4: add r13, r10
    r13 = t335;

    // 0x1411474e7: add r13, rax
    r13 = t336;

    // 0x141147506: add r11, rdx
    r11 = v9447;

    // 0x141147509: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4855;

    // 0x14114750d: imul r11, rdi
    r11 = v9449;

    // 0x141147521: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5119;

    // 0x141147525: imul rcx, rsi
    rcx = t337;

    // 0x141147529: or rsi, rdi
    rsi = t338;

    // 0x14114753a: imul rsi, r13
    rsi = t339;

    // 0x14114753e: add r8, rsi
    r8 = t340;

    // 0x141147541: sub rdi, r8
    rdi = t341;

    // 0x14114754e: add r8, rdi
    r8 = t342;

    // 0x141147551: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8815;

    // 0x141147563: imul rdi, r10
    rdi = t343;

    // 0x141147571: imul r9, r10
    r9 = t344;

    // 0x141147575: add rdi, rbx
    rdi = t345;

    // 0x141147578: add r9, rbx
    r9 = t346;

    // 0x14114757b: mov r10, qword ptr [rbp - 0x60]
    r10 = v5373;

    // 0x14114757f: imul r8, r10
    r8 = v9525;

    // 0x141147583: sub r13, r8
    r13 = t347;

    // 0x141147586: sub r13, rsi
    r13 = t348;

    // 0x141147589: sub rdi, r8
    rdi = t349;

    // 0x14114758c: sub rdi, rsi
    rdi = t350;

    // 0x14114758f: sub r9, r8
    r9 = t351;

    // 0x141147592: sub r9, rsi
    r9 = t352;

    // 0x141147595: add rsi, qword ptr [rbp - 0x40]
    rsi = t353;

    // 0x141147599: add rsi, r8
    rsi = t354;

    // 0x14114759c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5778;

    // 0x1411475a4: sub rdi, r13
    rdi = v9601;

    // 0x1411475a7: sub r9, r13
    r9 = v9617;

    // 0x1411475aa: add rsi, r13
    rsi = v9633;

    // 0x1411475ad: mov r14, qword ptr [rbp - 0x78]
    r14 = v5829;

    // 0x1411475b5: sub r9, rdi
    r9 = v9655;

    // 0x1411475b8: add rsi, rdi
    rsi = v9663;

    // 0x1411475bb: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6185;

    // 0x1411475c6: add rsi, r9
    rsi = v9685;

    // 0x1411475c9: mov rax, r15
    rax = v9387;

    // 0x1411475d3: mov r9, qword ptr [rbp - 0x160]
    r9 = v5190;

    // 0x1411475da: mov r12, qword ptr [rbp - 0x110]
    r12 = v6128;

    // 0x1411475e1: lea rsi, [r12 + r9]
    rsi = t355;

    // 0x1411475ef: sub rdi, rsi
    rdi = t356;

    // 0x1411475f6: add r9, rdi
    r9 = v9720;

    // 0x141147603: sub r8, r9
    r8 = t357;

    // 0x141147606: mov r15, qword ptr [rbp - 0x118]
    r15 = v6066;

    // 0x14114760d: sub r15, r9
    r15 = t358;

    // 0x141147614: sub r15, r8
    r15 = v9760;

    // 0x141147621: add r9, r15
    r9 = t359;

    // 0x141147624: add rdi, rsi
    rdi = v9724;

    // 0x141147627: add rdi, r8
    rdi = v9790;

    // 0x141147634: add rsi, rdi
    rsi = t360;

    // 0x14114763b: add rsi, r9
    rsi = v9808;

    // 0x141147660: mov r12, rax
    r12 = v9707;

    // 0x141147675: sub rdx, rcx
    rdx = t361;

    // 0x141147682: add rdi, rdx
    rdi = t362;

    // 0x141147685: imul rdi, r10
    rdi = v9886;

    // 0x141147689: sub rdx, rdi
    rdx = t363;

    // 0x141147696: add r8, rdx
    r8 = t364;

    // 0x14114769d: sub rdx, r8
    rdx = v9898;

    // 0x1411476aa: add r9, rdx
    r9 = t365;

    // 0x1411476b1: sub rdx, r9
    rdx = v9920;

    // 0x1411476be: add r10, rdx
    r10 = t366;

    // 0x1411476c5: add rsi, qword ptr [rbp - 0x170]
    rsi = v3754;

    // 0x1411476cf: add rsi, rcx
    rsi = t367;

    // 0x1411476d2: add rsi, rdi
    rsi = t368;

    // 0x1411476d5: add rsi, r8
    rsi = v9988;

    // 0x1411476d8: add rsi, r9
    rsi = v9996;

    // 0x1411476db: add rsi, r10
    rsi = v10004;

    // 0x1411476e8: add rax, rsi
    rax = t369;

    // 0x1411476eb: add rax, qword ptr [rbp - 0xc8]
    rax = t370;

    // 0x1411476f9: pop rbp
    rbp = v2057;

    // 0x14045f0a7: mov rsp, r12
    rsp = v9868;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8226;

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
    r9 = v8525;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8781;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v8897;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9699;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045f0b7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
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
    *(uint8_t*)0x7fff001fee77 = t378;
    *(uint8_t*)0x7fff001fee76 = t379;
    *(uint8_t*)0x7fff001fee75 = t380;
    *(uint8_t*)0x7fff001fee74 = t381;
    *(uint8_t*)0x7fff001fee73 = t382;
    *(uint8_t*)0x7fff001fee72 = t383;
    *(uint8_t*)0x7fff001fee71 = t384;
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
    *(uint8_t*)0x7fff001fee97 = t385;
    *(uint8_t*)0x7fff001fee96 = t386;
    *(uint8_t*)0x7fff001fee95 = t387;
    *(uint8_t*)0x7fff001fee94 = t388;
    *(uint8_t*)0x7fff001fee93 = t389;
    *(uint8_t*)0x7fff001fee92 = t390;
    *(uint8_t*)0x7fff001fee91 = t391;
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
    *(uint8_t*)0x7fff001feecf = t392;
    *(uint8_t*)0x7fff001feece = t393;
    *(uint8_t*)0x7fff001feecd = t394;
    *(uint8_t*)0x7fff001feecc = t395;
    *(uint8_t*)0x7fff001feecb = t396;
    *(uint8_t*)0x7fff001feeca = t397;
    *(uint8_t*)0x7fff001feec9 = t398;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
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
    *(uint8_t*)0x7fff001fef2f = t406;
    *(uint8_t*)0x7fff001fef2e = t407;
    *(uint8_t*)0x7fff001fef2d = t408;
    *(uint8_t*)0x7fff001fef2c = t409;
    *(uint8_t*)0x7fff001fef2b = t410;
    *(uint8_t*)0x7fff001fef2a = t411;
    *(uint8_t*)0x7fff001fef29 = t412;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t413;
    *(uint8_t*)0x7fff001fef3e = t414;
    *(uint8_t*)0x7fff001fef3d = t415;
    *(uint8_t*)0x7fff001fef3c = t416;
    *(uint8_t*)0x7fff001fef3b = t417;
    *(uint8_t*)0x7fff001fef3a = t418;
    *(uint8_t*)0x7fff001fef39 = t419;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t420;
    *(uint8_t*)0x7fff001fef46 = t421;
    *(uint8_t*)0x7fff001fef45 = t422;
    *(uint8_t*)0x7fff001fef44 = t423;
    *(uint8_t*)0x7fff001fef43 = t424;
    *(uint8_t*)0x7fff001fef42 = t425;
    *(uint8_t*)0x7fff001fef41 = t426;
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
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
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
    *(uint8_t*)0x7fff001fef97 = t434;
    *(uint8_t*)0x7fff001fef96 = t435;
    *(uint8_t*)0x7fff001fef95 = t436;
    *(uint8_t*)0x7fff001fef94 = t437;
    *(uint8_t*)0x7fff001fef93 = t438;
    *(uint8_t*)0x7fff001fef92 = t439;
    *(uint8_t*)0x7fff001fef91 = t440;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t441;
    *(uint8_t*)0x7fff001fef9e = t442;
    *(uint8_t*)0x7fff001fef9d = t443;
    *(uint8_t*)0x7fff001fef9c = t444;
    *(uint8_t*)0x7fff001fef9b = t445;
    *(uint8_t*)0x7fff001fef9a = t446;
    *(uint8_t*)0x7fff001fef99 = t447;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t448;
    *(uint8_t*)0x7fff001fefb6 = t449;
    *(uint8_t*)0x7fff001fefb5 = t450;
    *(uint8_t*)0x7fff001fefb4 = t451;
    *(uint8_t*)0x7fff001fefb3 = t452;
    *(uint8_t*)0x7fff001fefb2 = t453;
    *(uint8_t*)0x7fff001fefb1 = t454;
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

    // 0x140402fac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142865c20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142865c31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141146106: push rbp
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141146124: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141146134: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6a0c398f1f6e1a30;

    // 0x141146157: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141146172: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2882;

    // 0x141146192: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xa6;
    *(uint8_t*)0x7fff001fed56 = 0xc5;
    *(uint8_t*)0x7fff001fed55 = 0xe6;
    *(uint8_t*)0x7fff001fed54 = 0xa6;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0xfd;
    *(uint8_t*)0x7fff001fed51 = 0xa2;
    *(uint64_t*)0x7fff001fed50 = v2915;

    // 0x14114619d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2934;

    // 0x1411461c8: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2982;

    // 0x1411461f0: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3024;

    // 0x141146218: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3066;

    // 0x141146222: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2828;

    // 0x141146233: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0xfb7659e;

    // 0x14114624f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b7f5d9d7e6a8f7d;

    // 0x141146255: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3144;

    // 0x141146268: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b7f5d9d7e6a8f7e;

    // 0x14114626e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x14114629f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x132f2860ed3807de;

    // 0x1411462a5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3235;

    // 0x1411462dd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x5d;
    *(uint8_t*)0x7fff001fee0e = 0x4f;
    *(uint8_t*)0x7fff001fee0d = 0x58;
    *(uint8_t*)0x7fff001fee0c = 0xbe;
    *(uint8_t*)0x7fff001fee0b = 0xf0;
    *(uint8_t*)0x7fff001fee0a = 0x48;
    *(uint8_t*)0x7fff001fee09 = 0x11;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x141146301: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x32;
    *(uint8_t*)0x7fff001fecde = 0x41;
    *(uint8_t*)0x7fff001fecdd = 0x12;
    *(uint8_t*)0x7fff001fecdc = 0x56;
    *(uint8_t*)0x7fff001fecdb = 0x8b;
    *(uint8_t*)0x7fff001fecda = 0x1;
    *(uint8_t*)0x7fff001fecd9 = 0x7f;
    *(uint64_t*)0x7fff001fecd8 = v3353;

    // 0x141146395: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411463d4: cmp rdx, r10
    *(bytes<0>*)<sym> = v3416;

    // 0x1411463db: cmp rcx, r10
    *(bytes<0>*)<sym> = v3458;

    // 0x1411463fb: cmp r9, rsi
    *(bytes<0>*)<sym> = v3513;

    // 0x141146427: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3754;

    // 0x141146441: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3387;

    // 0x1411464ca: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411464d3: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141146516: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141146526: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141146536: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141146545: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141146570: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x1c;
    *(uint8_t*)0x7fff001fecf6 = 0x18;
    *(uint8_t*)0x7fff001fecf5 = 0xdc;
    *(uint8_t*)0x7fff001fecf4 = 0x85;
    *(uint8_t*)0x7fff001fecf3 = 0x17;
    *(uint8_t*)0x7fff001fecf2 = 0xcf;
    *(uint8_t*)0x7fff001fecf1 = 0x9c;
    *(uint64_t*)0x7fff001fecf0 = v3736;

    // 0x14114657a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa3;
    *(uint8_t*)0x7fff001fece6 = 0x4b;
    *(uint8_t*)0x7fff001fece5 = 0xd2;
    *(uint8_t*)0x7fff001fece4 = 0x6f;
    *(uint8_t*)0x7fff001fece3 = 0x27;
    *(uint8_t*)0x7fff001fece2 = 0xcf;
    *(uint8_t*)0x7fff001fece1 = 0x9e;
    *(uint64_t*)0x7fff001fece0 = v4248;

    // 0x1411465c2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbf;
    *(uint8_t*)0x7fff001fed2e = 0x64;
    *(uint8_t*)0x7fff001fed2d = 0xae;
    *(uint8_t*)0x7fff001fed2c = 0xf4;
    *(uint8_t*)0x7fff001fed2b = 0x3f;
    *(uint8_t*)0x7fff001fed2a = 0x9f;
    *(uint8_t*)0x7fff001fed29 = 0x3b;
    *(uint64_t*)0x7fff001fed28 = v4338;

    // 0x1411466ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x27f86b8d52eb89cd;

    // 0x1411466ff: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4700;

    // 0x14114678d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4855;

    // 0x1411467aa: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4895;

    // 0x1411467f3: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4982;

    // 0x14114680d: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t455;
    *(uint8_t*)0x7fff001fecfe = t456;
    *(uint8_t*)0x7fff001fecfd = t457;
    *(uint8_t*)0x7fff001fecfc = t458;
    *(uint8_t*)0x7fff001fecfb = t459;
    *(uint8_t*)0x7fff001fecfa = t460;
    *(uint8_t*)0x7fff001fecf9 = t461;
    *(uint64_t*)0x7fff001fecf8 = v4770;

    // 0x141146845: cmp r9, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x14114684c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5097;

    // 0x14114685c: movzx ecx, bl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x14114685f: and edi, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x141146864: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v5119;

    // 0x141146897: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t473;
    *(uint8_t*)0x7fff001fecd6 = t474;
    *(uint8_t*)0x7fff001fecd5 = t475;
    *(uint8_t*)0x7fff001fecd4 = t476;
    *(uint8_t*)0x7fff001fecd3 = t477;
    *(uint8_t*)0x7fff001fecd2 = t478;
    *(uint8_t*)0x7fff001fecd1 = t479;
    *(uint64_t*)0x7fff001fecd0 = v5190;

    // 0x141146933: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5373;

    // 0x141146948: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe50eac8aceb476f1;

    // 0x14114694f: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14114698c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3ba3bae00f07bb59;

    // 0x141146993: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1411469d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x59e4413c02fe3443;

    // 0x1411469d7: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141146a07: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xe;
    *(uint8_t*)0x7fff001fecee = 0xd3;
    *(uint8_t*)0x7fff001feced = 0xd2;
    *(uint8_t*)0x7fff001fecec = 0xae;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0x42;
    *(uint8_t*)0x7fff001fece9 = 0x9a;
    *(uint64_t*)0x7fff001fece8 = v5610;

    // 0x141146a91: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5778;

    // 0x141146ab7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5829;

    // 0x141146acc: cmp r11, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141146ad3: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t481;
    *(uint8_t*)0x7fff001fee2c = t481;

    // 0x141146b10: cmp r14, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x141146b17: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t483;
    *(uint8_t*)0x7fff001fee2e = t483;

    // 0x141146b54: cmp r14, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x141146b5b: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2f = t485;

    // 0x141146b8b: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t486;
    *(uint8_t*)0x7fff001fed1e = t487;
    *(uint8_t*)0x7fff001fed1d = t488;
    *(uint8_t*)0x7fff001fed1c = t489;
    *(uint8_t*)0x7fff001fed1b = t490;
    *(uint8_t*)0x7fff001fed1a = t491;
    *(uint8_t*)0x7fff001fed19 = t492;
    *(uint64_t*)0x7fff001fed18 = v6066;

    // 0x141146bb2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa3;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0xd9;
    *(uint8_t*)0x7fff001fed24 = 0x79;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xd2;
    *(uint64_t*)0x7fff001fed20 = v6128;

    // 0x141146bd2: movzx ecx, r15b
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x141146be0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6185;

    // 0x141146bea: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t495;
    *(uint8_t*)0x7fff001fed6e = t496;
    *(uint8_t*)0x7fff001fed6d = t497;
    *(uint8_t*)0x7fff001fed6c = t498;
    *(uint8_t*)0x7fff001fed6b = t499;
    *(uint8_t*)0x7fff001fed6a = t500;
    *(uint8_t*)0x7fff001fed69 = t501;
    *(uint64_t*)0x7fff001fed68 = v6209;

    // 0x141146c27: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v6275;

    // 0x141146c69: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
    *(uint64_t*)0x7fff001fedf8 = v6262;

    // 0x141146c8b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t509;
    *(uint8_t*)0x7fff001fed36 = t510;
    *(uint8_t*)0x7fff001fed35 = t511;
    *(uint8_t*)0x7fff001fed34 = t512;
    *(uint8_t*)0x7fff001fed33 = t513;
    *(uint8_t*)0x7fff001fed32 = t514;
    *(uint8_t*)0x7fff001fed31 = t515;
    *(uint64_t*)0x7fff001fed30 = v6405;

    // 0x141146cf9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t516;
    *(uint8_t*)0x7fff001fed46 = t517;
    *(uint8_t*)0x7fff001fed45 = t518;
    *(uint8_t*)0x7fff001fed44 = t519;
    *(uint8_t*)0x7fff001fed43 = t520;
    *(uint8_t*)0x7fff001fed42 = t521;
    *(uint8_t*)0x7fff001fed41 = t522;
    *(uint64_t*)0x7fff001fed40 = v6616;

    // 0x141146d17: mov eax, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x141146d1a: and eax, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x141146d22: mov edx, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x141146d25: and edx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x141146d27: add edx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x141146d29: add esi, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x141146d2c: and esi, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x141146d2f: neg edx
    *(bytes<0>*)<sym> = t529;

    // 0x141146d31: lea edi, [r9 + rdx]
    *(bytes<0>*)<sym> = t530;

    // 0x141146d35: add edi, 0xf5e36
    *(bytes<0>*)<sym> = t531;

    // 0x141146d3b: and edi, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x141146d45: mov r12d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x141146d48: and r12d, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x141146d52: and r15d, 0x10d614
    *(bytes<0>*)<sym> = t535;

    // 0x141146d5c: cmp edi, esi
    *(bytes<0>*)<sym> = t536;

    // 0x141146d62: cmp esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141146d64: adc edx, 0x186b0a
    *(bytes<0>*)<sym> = t538;

    // 0x141146d6c: sub eax, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x141146d6f: sub eax, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x141146d7c: and r14d, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x141146d86: mov eax, esi
    *(bytes<0>*)<sym> = t542;

    // 0x141146d88: and eax, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x141146d8b: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t544;
    *(uint8_t*)0x7fff001fee1e = t545;
    *(uint8_t*)0x7fff001fee1d = t546;
    *(uint8_t*)0x7fff001fee1c = t547;
    *(uint32_t*)0x7fff001fee1c = v6854;

    // 0x141146d95: and eax, 0x17c715
    *(bytes<0>*)<sym> = t548;

    // 0x141146d9a: and edx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x141146da0: cmp r14d, edx
    *(bytes<0>*)<sym> = t550;

    // 0x141146da7: or r15d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x141146daa: neg r15d
    *(bytes<0>*)<sym> = t552;

    // 0x141146db0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t553;

    // 0x141146dbb: mov r15d, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x141146dbe: and r15d, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x141146dc1: or r15d, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x141146dc4: cmp edx, r12d
    *(bytes<0>*)<sym> = t557;

    // 0x141146de1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t558;
    *(uint8_t*)0x7fff001fed4e = t559;
    *(uint8_t*)0x7fff001fed4d = t560;
    *(uint8_t*)0x7fff001fed4c = t561;
    *(uint8_t*)0x7fff001fed4b = t562;
    *(uint8_t*)0x7fff001fed4a = t563;
    *(uint8_t*)0x7fff001fed49 = t564;
    *(uint64_t*)0x7fff001fed48 = v6977;

    // 0x141146def: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t565;
    *(uint8_t*)0x7fff001fee06 = t566;
    *(uint8_t*)0x7fff001fee05 = t567;
    *(uint8_t*)0x7fff001fee04 = t568;
    *(uint8_t*)0x7fff001fee03 = t569;
    *(uint8_t*)0x7fff001fee02 = t570;
    *(uint8_t*)0x7fff001fee01 = t571;
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x141146df3: mov edx, dword ptr [r13 + 0x158]
    *(bytes<0>*)<sym> = t572;

    // 0x141146e01: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7006;

    // 0x141146e0f: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7019;

    // 0x141146e39: movups xmmword ptr [r12 + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0xa6;
    *(uint8_t*)0x7fff001fecb6 = 0xc5;
    *(uint8_t*)0x7fff001fecb5 = 0xe6;
    *(uint8_t*)0x7fff001fecb4 = 0xa6;
    *(uint8_t*)0x7fff001fecb3 = 0xd8;
    *(uint8_t*)0x7fff001fecb2 = 0xfd;
    *(uint128_t*)0x7fff001fecb0 = 0xa6c5e6a6d8fda232;

    // 0x141146e3e: adc esi, 0x1be38a
    *(bytes<0>*)<sym> = t573;

    // 0x141146e4f: mov word ptr [r12 + rcx], r13w
    *(uint8_t*)0x7fff001fecb1 = 0x65;
    *(uint16_t*)0x7fff001fecb0 = 0x659e;

    // 0x141146e57: sub r12d, eax
    *(bytes<0>*)<sym> = t574;

    // 0x141146e5a: sub r12d, r15d
    *(bytes<0>*)<sym> = t575;

    // 0x141146e82: xor ecx, r12d
    *(bytes<0>*)<sym> = t576;

    // 0x141146e85: and r13d, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x141146e88: and esi, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x141146e8b: cmp dword ptr [rbp - 0x14], esi
    *(bytes<0>*)<sym> = t579;

    // 0x141146e95: cmp r13d, esi
    *(bytes<0>*)<sym> = t580;

    // 0x141146ea1: add r15d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x141146ea4: neg r15d
    *(bytes<0>*)<sym> = t582;

    // 0x141146ea7: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t583;

    // 0x141146eb9: movzx ecx, al
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x141146f3f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7487;

    // 0x141146f6b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t586;
    *(uint8_t*)0x7fff001feda6 = t587;
    *(uint8_t*)0x7fff001feda5 = t588;
    *(uint8_t*)0x7fff001feda4 = t589;
    *(uint8_t*)0x7fff001feda3 = t590;
    *(uint8_t*)0x7fff001feda2 = t591;
    *(uint8_t*)0x7fff001feda1 = t592;
    *(uint64_t*)0x7fff001feda0 = v7541;

    // 0x141146f76: mov ecx, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x141146f7d: or ecx, r13d
    *(bytes<0>*)<sym> = t594;

    // 0x141146f80: lea ebx, [r15 + r13]
    *(bytes<0>*)<sym> = t595;

    // 0x141146f86: sub ebx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x141146f9d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7599;

    // 0x141146faf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x79;
    *(uint8_t*)0x7fff001fedae = 0x3b;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0x7e;
    *(uint8_t*)0x7fff001fedab = 0x64;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0x47;
    *(uint64_t*)0x7fff001feda8 = v7620;

    // 0x141146fb6: mov esi, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x141146fbe: and esi, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x141146fc0: and eax, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141146fc2: and ebx, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x141146fd8: mov edx, r12d
    *(bytes<0>*)<sym> = t600;

    // 0x141146fdb: and edx, r14d
    *(bytes<0>*)<sym> = t601;

    // 0x141146fde: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x141146fe2: or r12d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x141146fe8: cmp esi, eax
    *(bytes<0>*)<sym> = t604;

    // 0x141146ff0: cmp ebx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x141146ff6: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = t606;

    // 0x141146ff9: add r8d, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x141146ffc: mov r10d, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x141147002: sub r8d, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x141147005: sub r8d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x141147012: and esi, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x141147015: and edi, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x141147020: mov eax, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x141147023: and eax, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x141147026: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t615;
    *(uint8_t*)0x7fff001fee1e = t616;
    *(uint8_t*)0x7fff001fee1d = t617;
    *(uint8_t*)0x7fff001fee1c = t618;
    *(uint32_t*)0x7fff001fee1c = v7831;

    // 0x141147029: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t619;

    // 0x14114702d: or r15d, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x141147033: cmp edx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x141147039: mov dword ptr [rbp - 0xac], r10d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t622;
    *(uint32_t*)0x7fff001fed84 = v7759;

    // 0x141147040: add ecx, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x141147046: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t624;

    // 0x141147050: mov edx, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x141147053: and edx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x141147056: or edx, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x14114705c: cmp edi, esi
    *(bytes<0>*)<sym> = t628;

    // 0x14114707a: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x9f;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v7946;

    // 0x14114707e: mov ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t606;

    // 0x141147081: add r12d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x141147084: neg r12d
    *(bytes<0>*)<sym> = t630;

    // 0x141147089: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t631;

    // 0x1411470a1: mov r12d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x1411470a4: and r12d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1411470a7: or r12d, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x1411470aa: add eax, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1411470ae: and edi, r14d
    *(bytes<0>*)<sym> = t636;

    // 0x1411470b1: sub eax, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x1411470b4: sub eax, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x1411470b7: and r14d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x1411470d1: mov ecx, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x1411470df: cmp dword ptr [rbp - 0x14], edi
    *(bytes<0>*)<sym> = t641;

    // 0x1411470f0: add edx, r13d
    *(bytes<0>*)<sym> = t642;

    // 0x1411470f3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t643;

    // 0x141147104: cmp r14d, edi
    *(bytes<0>*)<sym> = t644;

    // 0x141147112: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v8198;

    // 0x14114711c: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t652;
    *(uint8_t*)0x7fff001fee4e = t653;
    *(uint8_t*)0x7fff001fee4d = t654;
    *(uint8_t*)0x7fff001fee4c = t655;
    *(uint8_t*)0x7fff001fee4b = t656;
    *(uint8_t*)0x7fff001fee4a = t657;
    *(uint8_t*)0x7fff001fee49 = t658;
    *(uint64_t*)0x7fff001fee48 = v8213;

    // 0x141147127: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t659;
    *(uint8_t*)0x7fff001fee76 = t660;
    *(uint8_t*)0x7fff001fee75 = t661;
    *(uint8_t*)0x7fff001fee74 = t662;
    *(uint8_t*)0x7fff001fee73 = t663;
    *(uint8_t*)0x7fff001fee72 = t664;
    *(uint8_t*)0x7fff001fee71 = t665;
    *(uint64_t*)0x7fff001fee70 = v8226;

    // 0x14114712f: mov qword ptr [r14 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8239;

    // 0x141147140: add r12d, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x141147143: neg r12d
    *(bytes<0>*)<sym> = t667;

    // 0x141147146: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t668;

    // 0x141147157: movzx eax, dl
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x14114720f: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t671;
    *(uint8_t*)0x7fff001fef2e = t672;
    *(uint8_t*)0x7fff001fef2d = t673;
    *(uint8_t*)0x7fff001fef2c = t674;
    *(uint8_t*)0x7fff001fef2b = t675;
    *(uint8_t*)0x7fff001fef2a = t676;
    *(uint8_t*)0x7fff001fef29 = t677;
    *(uint64_t*)0x7fff001fef28 = v8525;

    // 0x1411472cb: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t678;
    *(uint8_t*)0x7fff001fef36 = t679;
    *(uint8_t*)0x7fff001fef35 = t680;
    *(uint8_t*)0x7fff001fef34 = t681;
    *(uint8_t*)0x7fff001fef33 = t682;
    *(uint8_t*)0x7fff001fef32 = t683;
    *(uint8_t*)0x7fff001fef31 = t684;
    *(uint64_t*)0x7fff001fef30 = v8781;

    // 0x1411472f2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x41;
    *(uint8_t*)0x7fff001fedfe = 0xe0;
    *(uint8_t*)0x7fff001fedfd = 0xad;
    *(uint8_t*)0x7fff001fedfc = 0x8d;
    *(uint8_t*)0x7fff001fedfb = 0x50;
    *(uint8_t*)0x7fff001fedfa = 0x15;
    *(uint8_t*)0x7fff001fedf9 = 0x36;
    *(uint64_t*)0x7fff001fedf8 = v8815;

    // 0x1411472f9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x3;
    *(uint8_t*)0x7fff001fee06 = 0xbb;
    *(uint8_t*)0x7fff001fee05 = 0xd6;
    *(uint8_t*)0x7fff001fee04 = 0xd8;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0x6;
    *(uint8_t*)0x7fff001fee01 = 0xea;
    *(uint64_t*)0x7fff001fee00 = v8802;

    // 0x14114731f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0x1f;
    *(uint8_t*)0x7fff001fedf5 = 0xd2;
    *(uint8_t*)0x7fff001fedf4 = 0x71;
    *(uint8_t*)0x7fff001fedf3 = 0xb0;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v8878;

    // 0x141147326: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t685;
    *(uint8_t*)0x7fff001fef96 = t686;
    *(uint8_t*)0x7fff001fef95 = t687;
    *(uint8_t*)0x7fff001fef94 = t688;
    *(uint8_t*)0x7fff001fef93 = t689;
    *(uint8_t*)0x7fff001fef92 = t690;
    *(uint8_t*)0x7fff001fef91 = t691;
    *(uint64_t*)0x7fff001fef90 = v8897;

    // 0x141147355: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8930;

    // 0x14114747d: movzx edi, dl
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x1411474c1: mov qword ptr [r15 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9379;

    // 0x1411474c8: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9371;

    // 0x1411475cc: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t694;
    *(uint8_t*)0x7fff001fefb6 = t695;
    *(uint8_t*)0x7fff001fefb5 = t696;
    *(uint8_t*)0x7fff001fefb4 = t697;
    *(uint8_t*)0x7fff001fefb3 = t698;
    *(uint8_t*)0x7fff001fefb2 = t699;
    *(uint8_t*)0x7fff001fefb1 = t700;
    *(uint64_t*)0x7fff001fefb0 = v9699;

    // 0x14114763e: mov qword ptr [rax + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t701;
    *(uint8_t*)0x7fff001fefde = t702;
    *(uint8_t*)0x7fff001fefdd = t703;
    *(uint8_t*)0x7fff001fefdc = t704;
    *(uint8_t*)0x7fff001fefdb = t705;
    *(uint8_t*)0x7fff001fefda = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v9820;

    // 0x141147659: mov qword ptr [rax + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xf;
    *(uint8_t*)0x7fff001fefe6 = 0x12;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0xed;
    *(uint8_t*)0x7fff001fefe3 = 0xa2;
    *(uint8_t*)0x7fff001fefe2 = 0xaf;
    *(uint8_t*)0x7fff001fefe1 = 0xd9;
    *(uint64_t*)0x7fff001fefe0 = v9849;

    // 0x14045f0aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14045f0af;

    // 0x14045f0b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14045f0bb;

    // 0xbf64aef43f9f3b5e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t708;
    *(uint8_t*)0xbf64aef43f9f3b5e = t708;

    // 0xbf64aef43f9f3b60: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t709;
    *(uint8_t*)0xbf64aef43f9f3b5e = t709;

    // 0xbf64aef43f9f3b62: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t710;
    *(uint8_t*)0xbf64aef43f9f3b5e = t710;

    // 0xbf64aef43f9f3b64: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t711;
    *(uint8_t*)0xbf64aef43f9f3b5e = t711;

    // 0xbf64aef43f9f3b66: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t712;
    *(uint8_t*)0xbf64aef43f9f3b5e = t712;

    // 0xbf64aef43f9f3b68: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t713;
    *(uint8_t*)0xbf64aef43f9f3b5e = t713;

    // 0xbf64aef43f9f3b6a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t714;
    *(uint8_t*)0xbf64aef43f9f3b5e = t714;

    // 0xbf64aef43f9f3b6c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t715;
    *(uint8_t*)0xbf64aef43f9f3b5e = t715;

    // 0xbf64aef43f9f3b6e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t716;
    *(uint8_t*)0xbf64aef43f9f3b5e = t716;

    // 0xbf64aef43f9f3b70: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t717;
    *(uint8_t*)0xbf64aef43f9f3b5e = t717;

    // 0xbf64aef43f9f3b72: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t718;
    *(uint8_t*)0xbf64aef43f9f3b5e = t718;

    // 0xbf64aef43f9f3b74: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t719;
    *(uint8_t*)0xbf64aef43f9f3b5e = t719;

    // 0xbf64aef43f9f3b76: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t720;
    *(uint8_t*)0xbf64aef43f9f3b5e = t720;

    // 0xbf64aef43f9f3b78: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t721;
    *(uint8_t*)0xbf64aef43f9f3b5e = t721;

    // 0xbf64aef43f9f3b7a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t722;
    *(uint8_t*)0xbf64aef43f9f3b5e = t722;

    // 0xbf64aef43f9f3b7c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t723;
    *(uint8_t*)0xbf64aef43f9f3b5e = t723;

    // 0xbf64aef43f9f3b7e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t724;
    *(uint8_t*)0xbf64aef43f9f3b5e = t724;

    // 0xbf64aef43f9f3b80: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t725;
    *(uint8_t*)0xbf64aef43f9f3b5e = t725;

    // 0xbf64aef43f9f3b82: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t726;
    *(uint8_t*)0xbf64aef43f9f3b5e = t726;

    // 0xbf64aef43f9f3b84: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t727;
    *(uint8_t*)0xbf64aef43f9f3b5e = t727;

    // 0xbf64aef43f9f3b86: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t728;
    *(uint8_t*)0xbf64aef43f9f3b5e = t728;

    // 0xbf64aef43f9f3b88: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t729;
    *(uint8_t*)0xbf64aef43f9f3b5e = t729;

    // 0xbf64aef43f9f3b8a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t730;
    *(uint8_t*)0xbf64aef43f9f3b5e = t730;

    // 0xbf64aef43f9f3b8c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t731;
    *(uint8_t*)0xbf64aef43f9f3b5e = t731;

    // 0xbf64aef43f9f3b8e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t732;
    *(uint8_t*)0xbf64aef43f9f3b5e = t732;

    // 0xbf64aef43f9f3b90: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t733;
    *(uint8_t*)0xbf64aef43f9f3b5e = t733;

    // 0xbf64aef43f9f3b92: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t734;
    *(uint8_t*)0xbf64aef43f9f3b5e = t734;

    // 0xbf64aef43f9f3b94: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t735;
    *(uint8_t*)0xbf64aef43f9f3b5e = t735;

    // 0xbf64aef43f9f3b96: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t736;
    *(uint8_t*)0xbf64aef43f9f3b5e = t736;

    // 0xbf64aef43f9f3b98: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t737;
    *(uint8_t*)0xbf64aef43f9f3b5e = t737;

    // 0xbf64aef43f9f3b9a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t738;
    *(uint8_t*)0xbf64aef43f9f3b5e = t738;

    // 0xbf64aef43f9f3b9c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t739;
    *(uint8_t*)0xbf64aef43f9f3b5e = t739;

    // 0xbf64aef43f9f3b9e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t740;
    *(uint8_t*)0xbf64aef43f9f3b5e = t740;

    // 0xbf64aef43f9f3ba0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t741;
    *(uint8_t*)0xbf64aef43f9f3b5e = t741;

    // 0xbf64aef43f9f3ba2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t742;
    *(uint8_t*)0xbf64aef43f9f3b5e = t742;

    // 0xbf64aef43f9f3ba4: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t743;
    *(uint8_t*)0xbf64aef43f9f3b5e = t743;

    // 0xbf64aef43f9f3ba6: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t744;
    *(uint8_t*)0xbf64aef43f9f3b5e = t744;

    // 0xbf64aef43f9f3ba8: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t745;
    *(uint8_t*)0xbf64aef43f9f3b5e = t745;

    // 0xbf64aef43f9f3baa: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t746;
    *(uint8_t*)0xbf64aef43f9f3b5e = t746;

    // 0xbf64aef43f9f3bac: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t747;
    *(uint8_t*)0xbf64aef43f9f3b5e = t747;

    // 0xbf64aef43f9f3bae: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t748;
    *(uint8_t*)0xbf64aef43f9f3b5e = t748;
```
