# Devirtualized pseudocode — chain driver_1403b0e73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b0e73` |
| seed | `0x762a917c51a403e` |
| insns_emulated | `2467` |
| expected_insns | `2406` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403bfbb9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2179 |
| raw mem_writes | 2397 |
| stmts after lifting | 4576 |
| constant-only writes before fold | 2847 |
| constant-only writes after fold  | 2847 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 1970 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff130
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x1)
    t2 = zext<?>(v3331)
    t3 = concat(extract<63:8>(v3332), 0x1)
    t4 = (v4494 ^ v4490)
    t5 = (v4496 * v4490)
    t6 = (v4507 >> 0x3c)
    t7 = (v4516 >> 0x20)
    t8 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
    t9 = (v4525 ^ v4503)
   t10 = (v4548 * v4490)
   t11 = (v4561 ^ v4559)
   t12 = (v4563 * v4559)
   t13 = (v4574 >> 0x3c)
   t14 = (v4583 >> 0x20)
   t15 = (v4585 >> (zext<64>(extract<7:0>(v4576)) & 0x3f))
   t16 = (v4592 ^ v4570)
   t17 = (v4599 * v4559)
   t18 = (v4555 ^ v4606)
   t19 = (v4619 ^ v4617)
   t20 = (v4621 * v4617)
   t21 = (v4632 >> 0x3c)
   t22 = (v4641 >> 0x20)
   t23 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t24 = (v4657 ^ v4610)
   t25 = (v4650 ^ v4628)
   t26 = (v4666 * v4617)
   t27 = (v4673 ^ v4606)
   t28 = (v4684 ^ v4677)
   t29 = (v4686 | v4659)
   t30 = concat(0x28c6fa, ((v4760 == 1) ? 0x1 : 0x0))
   t31 = (v4766 ^ v4764)
   t32 = (v4768 * v4764)
   t33 = (v4779 >> 0x3c)
   t34 = (v4788 >> 0x20)
   t35 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t36 = (v4797 ^ v4775)
   t37 = (v4811 * v4764)
   t38 = (v4818 ^ v4606)
   t39 = concat(0x0, ((v4837 == 1) ? 0x1 : 0x0))
   t40 = (v4867 ^ v4865)
   t41 = (v4869 * v4865)
   t42 = (v4880 >> 0x3c)
   t43 = (v4889 >> 0x20)
   t44 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t45 = (v4898 ^ v4876)
   t46 = (v4905 * v4865)
   t47 = (v4912 ^ v4606)
   t48 = (v4981 + v4989)
   t49 = (v5033 ^ v5031)
   t50 = (v5035 * v5031)
   t51 = (v5046 >> 0x3c)
   t52 = (v5055 >> 0x20)
   t53 = (v5057 >> (zext<64>(extract<7:0>(v5048)) & 0x3f))
   t54 = (v5084 ^ v5071)
   t55 = (v5086 * v5071)
   t56 = (v5097 >> 0x3c)
   t57 = (v5106 >> 0x20)
   t58 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t59 = (v5064 ^ v5042)
   t60 = (v5122 * v5031)
   t61 = (v5115 ^ v5093)
   t62 = (v5133 * v5071)
   t63 = (v5140 ^ v5129)
   t64 = (v5151 ^ v5144)
   t65 = (v5162 ^ v5160)
   t66 = (v5164 * v5160)
   t67 = (v5175 >> 0x3c)
   t68 = (v5184 >> 0x20)
   t69 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t70 = (v5193 ^ v5171)
   t71 = (v5200 * v5160)
   t72 = (v5207 ^ v5129)
   t73 = (v5218 ^ v5211)
   t74 = (v5220 | v5153)
   t75 = concat(extract<63:8>(v5153), ((v5268 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v5153), 0x0)
   t77 = (v5281 ^ v5279)
   t78 = (v5283 * v5279)
   t79 = (v5294 >> 0x3c)
   t80 = (v5303 >> 0x20)
   t81 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t82 = (v5312 ^ v5290)
   t83 = (v5319 * v5279)
   t84 = (v5326 ^ v5129)
   t85 = concat(0x0, ((v5352 == 1) ? 0x1 : 0x0))
   t86 = (v5360 ^ v5358)
   t87 = (v5362 * v5358)
   t88 = (v5373 >> 0x3c)
   t89 = (v5382 >> 0x20)
   t90 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
   t91 = (v5391 ^ v5369)
   t92 = (v5418 * v5358)
   t93 = (v5425 ^ v5129)
   t94 = (v5468 + v5460)
   t95 = zext<?>(v5501)
   t96 = zext<?>(v5504)
   t97 = zext<?>(v5512)
   t98 = zext<?>(v5523)
   t99 = zext<?>(v5528)
  t100 = zext<?>(v5536)
  t101 = zext<?>(v5545)
  t102 = zext<?>(v5554)
  t103 = zext<?>(v5563)
  t104 = (v5571 >> 0x1d)
  t105 = (v5580 >> 0x1c)
  t106 = zext<?>(v5589)
  t107 = concat(0x0, ((v5606 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5631)
  t110 = zext<?>(v5642)
  t111 = zext<?>(v5647)
  t112 = zext<?>(v5655)
  t113 = zext<?>(v5664)
  t114 = zext<?>(v5673)
  t115 = (v5665 << 0x1d)
  t116 = (v5564 | v5681)
  t117 = (v5695 >> 0x3a)
  t118 = (v4492 >> 0x39)
  t119 = concat(extract<63:8>(v5704), (extract<7:0>(v5704) & 0x1e))
  t120 = concat(0x6e43b, ((v5720 == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v5632), ((v5733 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, ((((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)) | ((v5720 == 1) ? 0x1 : 0x0)))
  t124 = zext<?>(v5751)
  t125 = zext<?>(v5760)
  t126 = concat(extract<63:8>(v5761), ((v5774 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x4a1dd6a4168545, (((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x4a1dd6a4168545, ((((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0) | ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0))))
  t130 = concat(0x4a1dd6a4168545, (((((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0) | ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x1e)))
  t131 = concat(0x0, (((((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)) | ((v5720 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)))
  t132 = (v5868 & v5688)
  t133 = concat(0x0, ((((((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)) | ((v5720 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - (((((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0) | ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x1e))))
  t134 = concat(0x0, (((((((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)) | ((v5720 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - (((((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0) | ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x1e))) + 0xf))
  t135 = zext<?>(v5894)
  t136 = (v5895 << 0x3a)
  t137 = (v5870 | v5897)
  t138 = concat(extract<63:8>(v5897), 0x1)
  t139 = concat(extract<63:8>(v5897), 0x6f)
  t140 = (v5938 - v5904)
  t141 = (v5954 - v5904)
  t142 = (v5956 - v5948)
  t143 = (v5985 + v5904)
  t144 = (v6003 - v6005)
  t145 = concat(extract<63:8>(v6019), 0x1)
  t146 = (v6227 - v6075)
  t147 = (v6237 + v6075)
  t148 = (v6260 - v6262)
  t149 = (v6272 + v6262)
  t150 = (v6295 - v6297)
  t151 = (v6307 + v6297)
  t152 = (v6332 - v6334)
  t153 = (v6344 + v6334)
  t154 = (v6367 - v6330)
  t155 = (v6385 - v6330)
  t156 = (v6377 + v6330)
  t157 = (v6392 - v6377)
  t158 = (v6410 + v6402)
  t159 = (v6475 + v6483)
  t160 = (v8487 ^ v8483)
  t161 = (v8489 * v8483)
  t162 = (v8500 >> 0x3c)
  t163 = (v8509 >> 0x20)
  t164 = (v8511 >> (zext<64>(extract<7:0>(v8502)) & 0x3f))
  t165 = (v8518 ^ v8496)
  t166 = (v8541 * v8483)
  t167 = (v8554 ^ v8552)
  t168 = (v8556 * v8552)
  t169 = (v8567 >> 0x3c)
  t170 = (v8576 >> 0x20)
  t171 = (v8578 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t172 = (v8585 ^ v8563)
  t173 = (v8592 * v8552)
  t174 = (v8548 ^ v8599)
  t175 = (v8612 ^ v8610)
  t176 = (v8614 * v8610)
  t177 = (v8625 >> 0x3c)
  t178 = (v8634 >> 0x20)
  t179 = (v8636 >> (zext<64>(extract<7:0>(v8627)) & 0x3f))
  t180 = (v8650 ^ v8603)
  t181 = (v8643 ^ v8621)
  t182 = (v8659 * v8610)
  t183 = (v8666 ^ v8599)
  t184 = (v8677 ^ v8670)
  t185 = (v8679 | v8652)
  t186 = concat(0x2bdf11, ((v8753 == 1) ? 0x1 : 0x0))
  t187 = (v8759 ^ v8757)
  t188 = (v8761 * v8757)
  t189 = (v8772 >> 0x3c)
  t190 = (v8781 >> 0x20)
  t191 = (v8783 >> (zext<64>(extract<7:0>(v8774)) & 0x3f))
  t192 = (v8790 ^ v8768)
  t193 = (v8804 * v8757)
  t194 = (v8811 ^ v8599)
  t195 = concat(0x0, ((v8830 == 1) ? 0x1 : 0x0))
  t196 = (v8860 ^ v8858)
  t197 = (v8862 * v8858)
  t198 = (v8873 >> 0x3c)
  t199 = (v8882 >> 0x20)
  t200 = (v8884 >> (zext<64>(extract<7:0>(v8875)) & 0x3f))
  t201 = (v8891 ^ v8869)
  t202 = (v8898 * v8858)
  t203 = (v8905 ^ v8599)
  t204 = (v8935 - v8525)
  t205 = (v8974 + v8982)
  t206 = (v9026 ^ v9024)
  t207 = (v9028 * v9024)
  t208 = (v9039 >> 0x3c)
  t209 = (v9048 >> 0x20)
  t210 = (v9050 >> (zext<64>(extract<7:0>(v9041)) & 0x3f))
  t211 = (v9077 ^ v9064)
  t212 = (v9079 * v9064)
  t213 = (v9090 >> 0x3c)
  t214 = (v9099 >> 0x20)
  t215 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t216 = (v9057 ^ v9035)
  t217 = (v9115 * v9024)
  t218 = (v9108 ^ v9086)
  t219 = (v9126 * v9064)
  t220 = (v9133 ^ v9122)
  t221 = (v9144 ^ v9137)
  t222 = (v9155 ^ v9153)
  t223 = (v9157 * v9153)
  t224 = (v9168 >> 0x3c)
  t225 = (v9177 >> 0x20)
  t226 = (v9179 >> (zext<64>(extract<7:0>(v9170)) & 0x3f))
  t227 = (v9186 ^ v9164)
  t228 = (v9193 * v9153)
  t229 = (v9200 ^ v9122)
  t230 = (v9211 ^ v9204)
  t231 = (v9213 | v9146)
  t232 = concat(extract<63:8>(v9146), ((v9261 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v9146), 0x0)
  t234 = (v9274 ^ v9272)
  t235 = (v9276 * v9272)
  t236 = (v9287 >> 0x3c)
  t237 = (v9296 >> 0x20)
  t238 = (v9298 >> (zext<64>(extract<7:0>(v9289)) & 0x3f))
  t239 = (v9305 ^ v9283)
  t240 = (v9312 * v9272)
  t241 = (v9319 ^ v9122)
  t242 = concat(0x0, ((v9345 == 1) ? 0x1 : 0x0))
  t243 = (v9353 ^ v9351)
  t244 = (v9355 * v9351)
  t245 = (v9366 >> 0x3c)
  t246 = (v9375 >> 0x20)
  t247 = (v9377 >> (zext<64>(extract<7:0>(v9368)) & 0x3f))
  t248 = (v9384 ^ v9362)
  t249 = (v9411 * v9351)
  t250 = (v9418 ^ v9122)
  t251 = (v9422 - v8533)
  t252 = (v9461 + v9453)
  t253 = zext<?>(v9494)
  t254 = zext<?>(v9497)
  t255 = zext<?>(v9505)
  t256 = zext<?>(v9516)
  t257 = zext<?>(v9521)
  t258 = zext<?>(v9529)
  t259 = zext<?>(v9538)
  t260 = zext<?>(v9547)
  t261 = zext<?>(v9556)
  t262 = (v9564 >> 0x1d)
  t263 = (v9573 >> 0x1c)
  t264 = zext<?>(v9582)
  t265 = concat(0x0, ((v9599 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, (((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v9624)
  t268 = zext<?>(v9635)
  t269 = zext<?>(v9640)
  t270 = zext<?>(v9648)
  t271 = zext<?>(v9657)
  t272 = zext<?>(v9666)
  t273 = (v9658 << 0x1d)
  t274 = (v9557 | v9674)
  t275 = (v9688 >> 0x3a)
  t276 = (v8485 >> 0x39)
  t277 = concat(extract<63:8>(v9697), (extract<7:0>(v9697) & 0x1e))
  t278 = concat(0x6e43b, ((v9713 == 1) ? 0x1 : 0x0))
  t279 = concat(extract<63:8>(v9625), ((v9726 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, ((((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)) | ((v9713 == 1) ? 0x1 : 0x0)))
  t282 = zext<?>(v9744)
  t283 = zext<?>(v9753)
  t284 = concat(extract<63:8>(v9754), ((v9767 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0)))
  t286 = concat(0x4a1dd6a4168545, (((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x4a1dd6a4168545, ((((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0) | ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0))))
  t288 = concat(0x4a1dd6a4168545, (((((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0) | ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9697) & 0x1e)))
  t289 = concat(0x0, (((((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)) | ((v9713 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9690)))
  t290 = (v9861 & v9681)
  t291 = concat(0x0, ((((((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)) | ((v9713 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9690)) - (((((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0) | ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9697) & 0x1e))))
  t292 = concat(0x0, (((((((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)) | ((v9713 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9690)) - (((((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0) | ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9697) & 0x1e))) + 0xf))
  t293 = zext<?>(v9887)
  t294 = (v9888 << 0x3a)
  t295 = (v9863 | v9890)
  t296 = concat(extract<63:8>(v9890), 0x1)
  t297 = concat(extract<63:8>(v9890), 0x7f)
  t298 = (v9931 - v9897)
  t299 = (v9947 - v9897)
  t300 = (v9949 - v9941)
  t301 = (v9978 + v9897)
  t302 = (v9996 - v9998)
  t303 = concat(extract<63:8>(v10012), 0x1)
  t304 = concat(extract<63:8>(v10012), 0x0)
  t305 = (v10360 - v10323)
  t306 = (v10378 - v10323)
  t307 = (v10370 + v10323)
  t308 = (v10385 - v10370)
  t309 = (v10403 + v10395)
  t310 = (v8927 - v10464)
  t311 = (v10468 + v10476)
  t312 = zext<?>(v10842)
  t313 = zext<?>(v10993)
  t314 = zext<?>(v11054)
  t315 = zext<?>(v11085)
  t316 = zext<?>(v11116)
  t317 = zext<?>(v11447)
  t318 = zext<?>(v11538)
  t319 = (v14028 - v14344)
  t320 = (v14450 - v14399)
  t321 = (v14399 + v14344)
  t322 = (v14472 - v14470)
  t323 = (v14389 - v14498)
  t324 = (v14550 - v14431)
  t325 = (v14560 + v14552)
  t326 = concat(extract<63:8>(v14552), 0x1)
  t327 = (v14627 + v14440)
  t328 = (v15075 - v14648)
  t329 = (v15077 + v14740)
  t330 = (v14740 - v15087)
  t331 = (v15091 + v15099)
  t332 = (v14732 + v15099)
  t333 = (v15099 + v15077)
  t334 = (v15087 + v14826)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v3177)
  t420 = extract<55:48>(v3177)
  t421 = extract<47:40>(v3177)
  t422 = extract<39:32>(v3177)
  t423 = extract<31:24>(v3177)
  t424 = extract<23:16>(v3177)
  t425 = extract<15:8>(v3177)
  t426 = extract<63:56>(v3190)
  t427 = extract<55:48>(v3190)
  t428 = extract<47:40>(v3190)
  t429 = extract<39:32>(v3190)
  t430 = extract<31:24>(v3190)
  t431 = extract<23:16>(v3190)
  t432 = extract<15:8>(v3190)
  t433 = extract<63:56>(v3216)
  t434 = extract<55:48>(v3216)
  t435 = extract<47:40>(v3216)
  t436 = extract<39:32>(v3216)
  t437 = extract<31:24>(v3216)
  t438 = extract<23:16>(v3216)
  t439 = extract<15:8>(v3216)
  t440 = extract<63:56>(v3229)
  t441 = extract<55:48>(v3229)
  t442 = extract<47:40>(v3229)
  t443 = extract<39:32>(v3229)
  t444 = extract<31:24>(v3229)
  t445 = extract<23:16>(v3229)
  t446 = extract<15:8>(v3229)
  t447 = extract<63:56>(v3244)
  t448 = extract<55:48>(v3244)
  t449 = extract<47:40>(v3244)
  t450 = extract<39:32>(v3244)
  t451 = extract<31:24>(v3244)
  t452 = extract<23:16>(v3244)
  t453 = extract<15:8>(v3244)
  t454 = extract<63:56>(v3257)
  t455 = extract<55:48>(v3257)
  t456 = extract<47:40>(v3257)
  t457 = extract<39:32>(v3257)
  t458 = extract<31:24>(v3257)
  t459 = extract<23:16>(v3257)
  t460 = extract<15:8>(v3257)
  t461 = extract<63:56>(v3270)
  t462 = extract<55:48>(v3270)
  t463 = extract<47:40>(v3270)
  t464 = extract<39:32>(v3270)
  t465 = extract<31:24>(v3270)
  t466 = extract<23:16>(v3270)
  t467 = extract<15:8>(v3270)
  t468 = extract<31:0>(v2804)
  t469 = (v4822 - v4829)
  t470 = (v5330 - v5337)
  t471 = extract<31:0>(v4492)
  t472 = (v5501 & 0x1790b8a)
  t473 = (v5504 + v5504)
  t474 = extract<31:0>((v5521 + v4492))
  t475 = (v5523 & 0x1fffffff)
  t476 = -(v5512)
  t477 = (v5536 + extract<31:0>(v4492))
  t478 = (v5545 + 0x11790b8a)
  t479 = (v5554 & 0x1fffffff)
  t480 = (extract<31:0>(v5582) & 0xdc876db)
  t481 = (v5528 - 0x11790b8a)
  t482 = (v5563 - v5528)
  t483 = (extract<31:0>(v5573) + extract<31:0>(v5612))
  t484 = extract<31:0>((v5632 + v5640))
  t485 = (v5642 & 0x1fffffff)
  t486 = (v5642 - v5589)
  t487 = (v5655 - extract<31:0>(v5629))
  t488 = (0x1fffffff & v5664)
  t489 = (v5647 - 0x6e43b6d)
  t490 = (v5631 & 0x1fffffff)
  t491 = (v5589 + extract<31:0>(v5629))
  t492 = -(v5751)
  t493 = (v5760 & 0x1fffffff)
  t494 = (v5673 - v5647)
  t495 = (((((((v5606 == 1) ? 0x1 : 0x0) & ((v5733 == 1) ? 0x1 : 0x0)) | ((v5720 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - (((((~(v5787) & ~(v5791)) == 1) ? 0x1 : 0x0) | ((((~(v5623) & ~(v5627)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x1e))) + 0xf)
  t496 = zext<?>(v5893)
  t497 = extract<63:56>(v5993)
  t498 = extract<55:48>(v5993)
  t499 = extract<47:40>(v5993)
  t500 = extract<39:32>(v5993)
  t501 = extract<31:24>(v5993)
  t502 = extract<23:16>(v5993)
  t503 = extract<15:8>(v5993)
  t504 = extract<63:56>(v6019)
  t505 = extract<55:48>(v6019)
  t506 = extract<47:40>(v6019)
  t507 = extract<39:32>(v6019)
  t508 = extract<31:24>(v6019)
  t509 = extract<23:16>(v6019)
  t510 = extract<15:8>(v6019)
  t511 = extract<63:56>(v6241)
  t512 = extract<55:48>(v6241)
  t513 = extract<47:40>(v6241)
  t514 = extract<39:32>(v6241)
  t515 = extract<31:24>(v6241)
  t516 = extract<23:16>(v6241)
  t517 = extract<15:8>(v6241)
  t518 = extract<63:56>(v6276)
  t519 = extract<55:48>(v6276)
  t520 = extract<47:40>(v6276)
  t521 = extract<39:32>(v6276)
  t522 = extract<31:24>(v6276)
  t523 = extract<23:16>(v6276)
  t524 = extract<15:8>(v6276)
  t525 = extract<63:56>(v6311)
  t526 = extract<55:48>(v6311)
  t527 = extract<47:40>(v6311)
  t528 = extract<39:32>(v6311)
  t529 = extract<31:24>(v6311)
  t530 = extract<23:16>(v6311)
  t531 = extract<15:8>(v6311)
  t532 = extract<63:56>(v6348)
  t533 = extract<55:48>(v6348)
  t534 = extract<47:40>(v6348)
  t535 = extract<39:32>(v6348)
  t536 = extract<31:24>(v6348)
  t537 = extract<23:16>(v6348)
  t538 = extract<15:8>(v6348)
  t539 = extract<63:56>(v6424)
  t540 = extract<55:48>(v6424)
  t541 = extract<47:40>(v6424)
  t542 = extract<39:32>(v6424)
  t543 = extract<31:24>(v6424)
  t544 = extract<23:16>(v6424)
  t545 = extract<15:8>(v6424)
  t546 = extract<63:56>(v6759)
  t547 = extract<55:48>(v6759)
  t548 = extract<47:40>(v6759)
  t549 = extract<39:32>(v6759)
  t550 = extract<31:24>(v6759)
  t551 = extract<23:16>(v6759)
  t552 = extract<15:8>(v6759)
  t553 = extract<63:56>(v7171)
  t554 = extract<55:48>(v7171)
  t555 = extract<47:40>(v7171)
  t556 = extract<39:32>(v7171)
  t557 = extract<31:24>(v7171)
  t558 = extract<23:16>(v7171)
  t559 = extract<15:8>(v7171)
  t560 = extract<63:56>(v7184)
  t561 = extract<55:48>(v7184)
  t562 = extract<47:40>(v7184)
  t563 = extract<39:32>(v7184)
  t564 = extract<31:24>(v7184)
  t565 = extract<23:16>(v7184)
  t566 = extract<15:8>(v7184)
  t567 = extract<63:56>(v7210)
  t568 = extract<55:48>(v7210)
  t569 = extract<47:40>(v7210)
  t570 = extract<39:32>(v7210)
  t571 = extract<31:24>(v7210)
  t572 = extract<23:16>(v7210)
  t573 = extract<15:8>(v7210)
  t574 = extract<63:56>(v7223)
  t575 = extract<55:48>(v7223)
  t576 = extract<47:40>(v7223)
  t577 = extract<39:32>(v7223)
  t578 = extract<31:24>(v7223)
  t579 = extract<23:16>(v7223)
  t580 = extract<15:8>(v7223)
  t581 = extract<63:56>(v7238)
  t582 = extract<55:48>(v7238)
  t583 = extract<47:40>(v7238)
  t584 = extract<39:32>(v7238)
  t585 = extract<31:24>(v7238)
  t586 = extract<23:16>(v7238)
  t587 = extract<15:8>(v7238)
  t588 = extract<63:56>(v7251)
  t589 = extract<55:48>(v7251)
  t590 = extract<47:40>(v7251)
  t591 = extract<39:32>(v7251)
  t592 = extract<31:24>(v7251)
  t593 = extract<23:16>(v7251)
  t594 = extract<15:8>(v7251)
  t595 = extract<63:56>(v7264)
  t596 = extract<55:48>(v7264)
  t597 = extract<47:40>(v7264)
  t598 = extract<39:32>(v7264)
  t599 = extract<31:24>(v7264)
  t600 = extract<23:16>(v7264)
  t601 = extract<15:8>(v7264)
  t602 = (v8815 - v8822)
  t603 = (v9323 - v9330)
  t604 = extract<31:0>(v8485)
  t605 = (v9494 & 0x1790b8a)
  t606 = (v9497 + v9497)
  t607 = extract<31:0>((v9514 + v8485))
  t608 = (v9516 & 0x1fffffff)
  t609 = -(v9505)
  t610 = (v9529 + extract<31:0>(v8485))
  t611 = (v9538 + 0x11790b8a)
  t612 = (v9547 & 0x1fffffff)
  t613 = (extract<31:0>(v9575) & 0xdc876db)
  t614 = (v9521 - 0x11790b8a)
  t615 = (v9556 - v9521)
  t616 = (extract<31:0>(v9566) + extract<31:0>(v9605))
  t617 = extract<31:0>((v9625 + v9633))
  t618 = (v9635 & 0x1fffffff)
  t619 = (v9635 - v9582)
  t620 = (v9648 - extract<31:0>(v9622))
  t621 = (0x1fffffff & v9657)
  t622 = (v9640 - 0x6e43b6d)
  t623 = (v9624 & 0x1fffffff)
  t624 = (v9582 + extract<31:0>(v9622))
  t625 = -(v9744)
  t626 = (v9753 & 0x1fffffff)
  t627 = (v9666 - v9640)
  t628 = (((((((v9599 == 1) ? 0x1 : 0x0) & ((v9726 == 1) ? 0x1 : 0x0)) | ((v9713 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9690)) - (((((~(v9780) & ~(v9784)) == 1) ? 0x1 : 0x0) | ((((~(v9616) & ~(v9620)) == 1) ? 0x1 : 0x0) & ((v9767 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9697) & 0x1e))) + 0xf)
  t629 = zext<?>(v9886)
  t630 = extract<63:56>(v9986)
  t631 = extract<55:48>(v9986)
  t632 = extract<47:40>(v9986)
  t633 = extract<39:32>(v9986)
  t634 = extract<31:24>(v9986)
  t635 = extract<23:16>(v9986)
  t636 = extract<15:8>(v9986)
  t637 = extract<63:56>(v10012)
  t638 = extract<55:48>(v10012)
  t639 = extract<47:40>(v10012)
  t640 = extract<39:32>(v10012)
  t641 = extract<31:24>(v10012)
  t642 = extract<23:16>(v10012)
  t643 = extract<15:8>(v10012)
  t644 = extract<63:56>(v10417)
  t645 = extract<55:48>(v10417)
  t646 = extract<47:40>(v10417)
  t647 = extract<39:32>(v10417)
  t648 = extract<31:24>(v10417)
  t649 = extract<23:16>(v10417)
  t650 = extract<15:8>(v10417)
  t651 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10426, v10427, v10428, v10429, v10430, v10431, v10432, v10433)
  t652 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t653 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t654 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t655 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t656 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10103, v10104, v10105, v10106, v10107, v10108, v10109, v10110)
  t657 = concat(v10092, v10093, v10094, v10095, v10096, v10097, v10098, v10099, v10081, v10082, v10083, v10084, v10085, v10086, v10087, v10088)
  t658 = extract<63:56>(v10752)
  t659 = extract<55:48>(v10752)
  t660 = extract<47:40>(v10752)
  t661 = extract<39:32>(v10752)
  t662 = extract<31:24>(v10752)
  t663 = extract<23:16>(v10752)
  t664 = extract<15:8>(v10752)
  t665 = extract<63:56>(v14030)
  t666 = extract<55:48>(v14030)
  t667 = extract<47:40>(v14030)
  t668 = extract<39:32>(v14030)
  t669 = extract<31:24>(v14030)
  t670 = extract<23:16>(v14030)
  t671 = extract<15:8>(v14030)
  t672 = extract<63:56>(v14056)
  t673 = extract<55:48>(v14056)
  t674 = extract<47:40>(v14056)
  t675 = extract<39:32>(v14056)
  t676 = extract<31:24>(v14056)
  t677 = extract<23:16>(v14056)
  t678 = extract<15:8>(v14056)
  t679 = extract<63:56>(v14069)
  t680 = extract<55:48>(v14069)
  t681 = extract<47:40>(v14069)
  t682 = extract<39:32>(v14069)
  t683 = extract<31:24>(v14069)
  t684 = extract<23:16>(v14069)
  t685 = extract<15:8>(v14069)
  t686 = extract<63:56>(v14082)
  t687 = extract<55:48>(v14082)
  t688 = extract<47:40>(v14082)
  t689 = extract<39:32>(v14082)
  t690 = extract<31:24>(v14082)
  t691 = extract<23:16>(v14082)
  t692 = extract<15:8>(v14082)
  t693 = extract<63:56>(v14713)
  t694 = extract<55:48>(v14713)
  t695 = extract<47:40>(v14713)
  t696 = extract<39:32>(v14713)
  t697 = extract<31:24>(v14713)
  t698 = extract<23:16>(v14713)
  t699 = extract<15:8>(v14713)
  t700 = extract<63:56>(v14542)
  t701 = extract<55:48>(v14542)
  t702 = extract<47:40>(v14542)
  t703 = extract<39:32>(v14542)
  t704 = extract<31:24>(v14542)
  t705 = extract<23:16>(v14542)
  t706 = extract<15:8>(v14542)
  t707 = extract<63:56>(v14631)
  t708 = extract<55:48>(v14631)
  t709 = extract<47:40>(v14631)
  t710 = extract<39:32>(v14631)
  t711 = extract<31:24>(v14631)
  t712 = extract<23:16>(v14631)
  t713 = extract<15:8>(v14631)
  t714 = extract<63:56>(v14949)
  t715 = extract<55:48>(v14949)
  t716 = extract<47:40>(v14949)
  t717 = extract<39:32>(v14949)
  t718 = extract<31:24>(v14949)
  t719 = extract<23:16>(v14949)
  t720 = extract<15:8>(v14949)
  t721 = extract<63:56>(v15195)
  t722 = extract<55:48>(v15195)
  t723 = extract<47:40>(v15195)
  t724 = extract<39:32>(v15195)
  t725 = extract<31:24>(v15195)
  t726 = extract<23:16>(v15195)
  t727 = extract<15:8>(v15195)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e5e758: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14075ebb6: mov rbp, rsp
    rbp = v2770;

    // 0x14075ebc0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14075ebd5: setb r14b
    r14 = t1;

    // 0x14075ebef: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14075ebfe: mov rdi, rcx
    rdi = v2829;

    // 0x14075ec25: lea rsi, [r9 + r8]
    rsi = v2831;

    // 0x14075ec5b: sub rdi, r9
    rdi = v2835;

    // 0x14075ec72: add rsi, r9
    rsi = v2874;

    // 0x14075ec87: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14075eca6: sub r10, r9
    r10 = v2997;

    // 0x14075ecfb: sub rbx, r10
    rbx = v3076;

    // 0x14075ed0b: add r10, rdi
    r10 = v3044;

    // 0x14075ed1b: mov rdi, rax
    rdi = v2973;

    // 0x14075ed26: add rbx, r11
    rbx = v3127;

    // 0x14075ed29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14075ed35: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14075ed41: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14075ed56: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14075ed62: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14075ed6e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14075ed76: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x14075ed85: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14075ed94: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14075edb7: mov r9, r8
    r9 = v3303;

    // 0x14075edca: mov ebx, r14d
    rbx = t2;

    // 0x14075edcd: or bl, r13b
    rbx = t3;

    // 0x14075edd4: imul r10, r9
    r10 = v3323;

    // 0x14075edeb: mov r10, r8
    r10 = v3303;

    // 0x14075edfe: imul r11, r9
    r11 = v3384;

    // 0x14075ee19: mov r10, r8
    r10 = v3303;

    // 0x14075ee2c: imul r11, r9
    r11 = v3444;

    // 0x14075ee47: mov r10, r8
    r10 = v3303;

    // 0x14075ee5a: imul r11, r9
    r11 = v3504;

    // 0x14075ee75: mov r10, r8
    r10 = v3303;

    // 0x14075ee88: imul r11, r9
    r11 = v3564;

    // 0x14075eeb6: imul r10, r9
    r10 = v3622;

    // 0x14075eebd: mov rax, r11
    rax = v3634;

    // 0x14075eeca: mov r11, rdi
    r11 = v3242;

    // 0x14075eecd: xor r11, r9
    r11 = v3644;

    // 0x14075eed4: mov rcx, r11
    rcx = v3655;

    // 0x14075eedb: mov r8, r11
    r8 = v3655;

    // 0x14075ef00: mov r10, rdi
    r10 = v3242;

    // 0x14075ef03: xor r10, r9
    r10 = v3714;

    // 0x14075ef0a: mov rcx, r10
    rcx = v3725;

    // 0x14075ef11: mov r11, r10
    r11 = v3725;

    // 0x14075ef3c: mov rbx, rdi
    rbx = v3242;

    // 0x14075ef3f: xor rbx, r11
    rbx = v3782;

    // 0x14075ef46: mov rcx, rbx
    rcx = v3793;

    // 0x14075ef4d: mov r10, rbx
    r10 = v3793;

    // 0x14075ef6b: mov rbx, rdi
    rbx = v3242;

    // 0x14075ef6e: xor rbx, r11
    rbx = v3840;

    // 0x14075ef75: mov rcx, rbx
    rcx = v3851;

    // 0x14075ef7c: mov r14, rbx
    r14 = v3851;

    // 0x14075efbc: xor rdi, r10
    rdi = v3932;

    // 0x14075efc3: mov rcx, rdi
    rcx = v3941;

    // 0x14075efca: mov r11, rdi
    r11 = v3941;

    // 0x14075eff5: mov rax, qword ptr [rcx + rsi]
    rax = v3152;

    // 0x14075f007: mov r14, rcx
    r14 = v4013;

    // 0x14075f014: mov rsi, rax
    rsi = v4000;

    // 0x14075f01e: mov rcx, rsi
    rcx = v4030;

    // 0x14075f025: mov rdi, rsi
    rdi = v4030;

    // 0x14075f03c: mov r10, rax
    r10 = v4000;

    // 0x14075f046: mov rcx, r10
    rcx = v4077;

    // 0x14075f04d: mov rsi, r10
    rsi = v4077;

    // 0x14075f06f: mov r9, rax
    r9 = v4000;

    // 0x14075f079: mov rcx, r9
    rcx = v4139;

    // 0x14075f080: mov r10, r9
    r10 = v4139;

    // 0x14075f097: mov rdi, rcx
    rdi = v4170;

    // 0x14075f0d5: sub r11, r14
    r11 = v4248;

    // 0x14075f0dc: mov rcx, rdi
    rcx = v4177;

    // 0x14075f0f6: mov r8, rax
    r8 = v4000;

    // 0x14075f100: mov rcx, r8
    rcx = v4295;

    // 0x14075f107: mov r9, r8
    r9 = v4295;

    // 0x14075f13c: mov r9, rdi
    r9 = v4375;

    // 0x14075f150: mov rdi, rax
    rdi = v4000;

    // 0x14075f15a: mov rcx, rdi
    rcx = v4406;

    // 0x14075f161: mov rax, rdi
    rax = v4406;

    // 0x14075f180: mov rcx, rax
    rcx = v4446;

    // 0x14075f183: sub rcx, rdx
    rcx = v4466;

    // 0x14075f1a1: mov r13, qword ptr [rbp - 0x48]
    r13 = v3229;

    // 0x14075f1a5: mov r9, r13
    r9 = v4492;

    // 0x14075f1a8: xor r9, rdi
    r9 = t4;

    // 0x14075f1ab: imul r9, rdi
    r9 = t5;

    // 0x14075f1af: mov rcx, r9
    rcx = v4503;

    // 0x14075f1b2: shr rcx, 0x3c
    rcx = t6;

    // 0x14075f1b6: mov rsi, r9
    rsi = v4503;

    // 0x14075f1b9: shr rsi, 0x20
    rsi = t7;

    // 0x14075f1bd: shr rsi, cl
    rsi = t8;

    // 0x14075f1c0: add r11, r8
    r11 = v4486;

    // 0x14075f1c3: add r8, rdx
    r8 = v4464;

    // 0x14075f1c6: xor rsi, r9
    rsi = t9;

    // 0x14075f1c9: imul rsi, rdi
    rsi = t10;

    // 0x14075f1d7: mov r9, r13
    r9 = v4492;

    // 0x14075f1da: xor r9, rdi
    r9 = t11;

    // 0x14075f1dd: imul r9, rdi
    r9 = t12;

    // 0x14075f1e1: mov rcx, r9
    rcx = v4570;

    // 0x14075f1e4: shr rcx, 0x3c
    rcx = t13;

    // 0x14075f1e8: mov rdx, r9
    rdx = v4570;

    // 0x14075f1eb: shr rdx, 0x20
    rdx = t14;

    // 0x14075f1ef: shr rdx, cl
    rdx = t15;

    // 0x14075f1f2: xor rdx, r9
    rdx = t16;

    // 0x14075f1f5: imul rdx, rdi
    rdx = t17;

    // 0x14075f1f9: xor rsi, rdx
    rsi = t18;

    // 0x14075f206: mov r9, r13
    r9 = v4492;

    // 0x14075f209: xor r9, rdi
    r9 = t19;

    // 0x14075f20c: imul r9, rdi
    r9 = t20;

    // 0x14075f210: mov rcx, r9
    rcx = v4628;

    // 0x14075f213: shr rcx, 0x3c
    rcx = t21;

    // 0x14075f217: mov r10, r9
    r10 = v4628;

    // 0x14075f21a: shr r10, 0x20
    r10 = t22;

    // 0x14075f21e: shr r10, cl
    r10 = t23;

    // 0x14075f22b: xor rcx, rsi
    rcx = t24;

    // 0x14075f22e: xor r10, r9
    r10 = t25;

    // 0x14075f231: imul r10, rdi
    r10 = t26;

    // 0x14075f235: xor r10, rdx
    r10 = t27;

    // 0x14075f242: xor rsi, r10
    rsi = t28;

    // 0x14075f254: mov rax, qword ptr [rbp - 0x18]
    rax = v2907;

    // 0x14075f264: sub r9, r8
    r9 = v4728;

    // 0x14075f275: or rsi, rcx
    rsi = t29;

    // 0x14075f278: sete bl
    rbx = t30;

    // 0x14075f285: mov rdi, r13
    rdi = v4492;

    // 0x14075f288: xor rdi, rsi
    rdi = t31;

    // 0x14075f28b: imul rdi, rsi
    rdi = t32;

    // 0x14075f28f: mov rcx, rdi
    rcx = v4775;

    // 0x14075f292: shr rcx, 0x3c
    rcx = t33;

    // 0x14075f296: mov r10, rdi
    r10 = v4775;

    // 0x14075f299: shr r10, 0x20
    r10 = t34;

    // 0x14075f29d: shr r10, cl
    r10 = t35;

    // 0x14075f2a2: xor r10, rdi
    r10 = t36;

    // 0x14075f2a5: imul r10, rsi
    r10 = t37;

    // 0x14075f2a9: xor r10, rdx
    r10 = t38;

    // 0x14075f2be: sete cl
    rcx = t39;

    // 0x14075f2c6: mov rdi, rcx
    rdi = v4845;

    // 0x14075f2d7: mov rsi, r13
    rsi = v4492;

    // 0x14075f2da: xor rsi, rax
    rsi = t40;

    // 0x14075f2dd: imul rsi, rax
    rsi = t41;

    // 0x14075f2e1: mov rcx, rsi
    rcx = v4876;

    // 0x14075f2e4: shr rcx, 0x3c
    rcx = t42;

    // 0x14075f2e8: mov r10, rsi
    r10 = v4876;

    // 0x14075f2eb: shr r10, 0x20
    r10 = t43;

    // 0x14075f2ef: shr r10, cl
    r10 = t44;

    // 0x14075f2f2: xor r10, rsi
    r10 = t45;

    // 0x14075f2f5: imul r10, rax
    r10 = t46;

    // 0x14075f2f9: xor r10, rdx
    r10 = t47;

    // 0x14075f300: sub r10, r14
    r10 = v4916;

    // 0x14075f303: mov rsi, r10
    rsi = v4934;

    // 0x14075f306: sub rsi, r11
    rsi = v4942;

    // 0x14075f309: mov rax, qword ptr [rbp - 0x60]
    rax = v3160;

    // 0x14075f30d: add rax, r14
    rax = v4952;

    // 0x14075f314: add r11, rax
    r11 = v4954;

    // 0x14075f317: sub rsi, r9
    rsi = v4944;

    // 0x14075f324: add rsi, rax
    rsi = t48;

    // 0x14075f32f: add r11, rax
    r11 = v4973;

    // 0x14075f332: add rax, r8
    rax = v4540;

    // 0x14075f33f: sub rdi, rax
    rdi = v5021;

    // 0x14075f34c: mov rbx, r13
    rbx = v4492;

    // 0x14075f34f: xor rbx, rdx
    rbx = t49;

    // 0x14075f352: imul rbx, rdx
    rbx = t50;

    // 0x14075f356: mov rcx, rbx
    rcx = v5042;

    // 0x14075f359: shr rcx, 0x3c
    rcx = t51;

    // 0x14075f35d: mov rax, rbx
    rax = v5042;

    // 0x14075f360: shr rax, 0x20
    rax = t52;

    // 0x14075f364: shr rax, cl
    rax = t53;

    // 0x14075f375: mov r12, r13
    r12 = v4492;

    // 0x14075f378: xor r12, r14
    r12 = t54;

    // 0x14075f37b: imul r12, r14
    r12 = t55;

    // 0x14075f37f: mov rcx, r12
    rcx = v5093;

    // 0x14075f382: shr rcx, 0x3c
    rcx = t56;

    // 0x14075f386: mov r15, r12
    r15 = v5093;

    // 0x14075f389: shr r15, 0x20
    r15 = t57;

    // 0x14075f38d: shr r15, cl
    r15 = t58;

    // 0x14075f390: xor rax, rbx
    rax = t59;

    // 0x14075f393: imul rax, rdx
    rax = t60;

    // 0x14075f397: xor r15, r12
    r15 = t61;

    // 0x14075f39a: imul r15, r14
    r15 = t62;

    // 0x14075f39e: xor r15, rax
    r15 = t63;

    // 0x14075f3ab: xor rdx, r15
    rdx = t64;

    // 0x14075f3b8: mov r14, r13
    r14 = v4492;

    // 0x14075f3bb: xor r14, rbx
    r14 = t65;

    // 0x14075f3be: imul r14, rbx
    r14 = t66;

    // 0x14075f3c2: mov rcx, r14
    rcx = v5171;

    // 0x14075f3c5: shr rcx, 0x3c
    rcx = t67;

    // 0x14075f3c9: mov r15, r14
    r15 = v5171;

    // 0x14075f3cc: shr r15, 0x20
    r15 = t68;

    // 0x14075f3d0: shr r15, cl
    r15 = t69;

    // 0x14075f3d3: xor r15, r14
    r15 = t70;

    // 0x14075f3d6: imul r15, rbx
    r15 = t71;

    // 0x14075f3da: xor r15, rax
    r15 = t72;

    // 0x14075f3e7: xor rcx, r15
    rcx = t73;

    // 0x14075f3ea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x14075f3ee: mov r14, qword ptr [rbp - 0x10]
    r14 = v2973;

    // 0x14075f400: add r11, rdi
    r11 = v5005;

    // 0x14075f403: or rcx, rdx
    rcx = t74;

    // 0x14075f406: sete dl
    rdx = t75;

    // 0x14075f409: and dl, r14b
    rdx = t76;

    // 0x14075f416: mov r14, r13
    r14 = v4492;

    // 0x14075f419: xor r14, rbx
    r14 = t77;

    // 0x14075f41c: imul r14, rbx
    r14 = t78;

    // 0x14075f420: mov rcx, r14
    rcx = v5290;

    // 0x14075f423: shr rcx, 0x3c
    rcx = t79;

    // 0x14075f427: mov r15, r14
    r15 = v5290;

    // 0x14075f42a: shr r15, 0x20
    r15 = t80;

    // 0x14075f42e: shr r15, cl
    r15 = t81;

    // 0x14075f431: xor r15, r14
    r15 = t82;

    // 0x14075f434: imul r15, rbx
    r15 = t83;

    // 0x14075f438: xor r15, rax
    r15 = t84;

    // 0x14075f44a: sete bl
    rbx = t85;

    // 0x14075f44d: mov r12, rbx
    r12 = v5354;

    // 0x14075f45a: mov r14, r13
    r14 = v4492;

    // 0x14075f45d: xor r14, rbx
    r14 = t86;

    // 0x14075f460: imul r14, rbx
    r14 = t87;

    // 0x14075f464: mov rcx, r14
    rcx = v5369;

    // 0x14075f467: shr rcx, 0x3c
    rcx = t88;

    // 0x14075f46b: mov r15, r14
    r15 = v5369;

    // 0x14075f46e: shr r15, 0x20
    r15 = t89;

    // 0x14075f472: shr r15, cl
    r15 = t90;

    // 0x14075f47f: xor r15, r14
    r15 = t91;

    // 0x14075f482: imul r15, rbx
    r15 = t92;

    // 0x14075f486: xor r15, rax
    r15 = t93;

    // 0x14075f489: sub r15, r8
    r15 = v5429;

    // 0x14075f48c: sub r15, r9
    r15 = v5436;

    // 0x14075f48f: sub r15, rsi
    r15 = v5444;

    // 0x14075f492: sub r15, rdi
    r15 = v5452;

    // 0x14075f49f: add rax, r15
    rax = t94;

    // 0x14075f4a6: add rax, r11
    rax = v5255;

    // 0x14075f4ad: mov eax, r13d
    rax = t95;

    // 0x14075f4b0: and eax, 0x1790b8a
    rax = t96;

    // 0x14075f4b5: add eax, eax
    rax = t97;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    rbx = t98;

    // 0x14075f4c5: and ebx, esi
    rbx = t99;

    // 0x14075f4c7: neg eax
    rax = t100;

    // 0x14075f4c9: add eax, r13d
    rax = t101;

    // 0x14075f4cc: add eax, 0x11790b8a
    rax = t102;

    // 0x14075f4d1: and eax, esi
    rax = t103;

    // 0x14075f4d3: mov r11, r13
    r11 = v4492;

    // 0x14075f4d6: shr r11, 0x1d
    r11 = t104;

    // 0x14075f4da: mov r9, r13
    r9 = v4492;

    // 0x14075f4dd: shr r9, 0x1c
    r9 = t105;

    // 0x14075f4e1: and r9d, 0xdc876db
    r9 = t106;

    // 0x14075f4ec: setb cl
    rcx = t107;

    // 0x14075f4f4: seta r8b
    r8 = t108;

    // 0x14075f4f8: add r11d, ecx
    r11 = t109;

    // 0x14075f501: lea ebx, [r11 + r15]
    rbx = t110;

    // 0x14075f505: mov edi, ebx
    rdi = t110;

    // 0x14075f507: and edi, esi
    rdi = t111;

    // 0x14075f509: sub ebx, r9d
    rbx = t112;

    // 0x14075f50c: sub ebx, r8d
    rbx = t113;

    // 0x14075f50f: and esi, ebx
    rsi = t114;

    // 0x14075f511: shl rbx, 0x1d
    rbx = t115;

    // 0x14075f515: or rax, rbx
    rax = t116;

    // 0x14075f518: mov rbx, r13
    rbx = v4492;

    // 0x14075f51b: shr rbx, 0x3a
    rbx = t117;

    // 0x14075f51f: shr r13, 0x39
    r13 = t118;

    // 0x14075f523: and r13b, 0x1e
    r13 = t119;

    // 0x14075f52a: setb r15b
    r15 = t120;

    // 0x14075f535: sete r11b
    r11 = t121;

    // 0x14075f539: and cl, r11b
    rcx = t122;

    // 0x14075f53c: or cl, r15b
    rcx = t123;

    // 0x14075f53f: add r9d, r8d
    r9 = t124;

    // 0x14075f542: neg r9d
    r9 = t125;

    // 0x14075f54c: sete r9b
    r9 = t126;

    // 0x14075f550: and r8b, r9b
    r8 = t127;

    // 0x14075f55f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3404;

    // 0x14075f563: mov rdx, qword ptr [rsi + rdi]
    rdx = v3152;

    // 0x14075f575: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3464;

    // 0x14075f579: mov rdx, qword ptr [rsi + rdi]
    rdx = v3152;

    // 0x14075f581: seta sil
    rsi = t128;

    // 0x14075f58f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3524;

    // 0x14075f593: mov r9, qword ptr [rdi + rdx]
    r9 = v3152;

    // 0x14075f59b: or sil, r8b
    rsi = t129;

    // 0x14075f59e: or sil, r13b
    rsi = t130;

    // 0x14075f5a1: add cl, bl
    rcx = t131;

    // 0x14075f5ad: and r8, rax
    r8 = t132;

    // 0x14075f5b0: sub cl, sil
    rcx = t133;

    // 0x14075f5b3: add cl, 0xf
    rcx = t134;

    // 0x14075f5b6: movzx eax, cl
    rax = t135;

    // 0x14075f5b9: shl rax, 0x3a
    rax = t136;

    // 0x14075f5bd: or r8, rax
    r8 = t137;

    // 0x14075f5c0: mov al, byte ptr [rbp - 3]
    rax = t138;

    // 0x14075f5c6: or al, dl
    rax = t139;

    // 0x14075f5ce: or rax, qword ptr [rbp - 0x18]
    rax = v5924;

    // 0x14075f5d2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3177;

    // 0x14075f5d9: sub rsi, r8
    rsi = t140;

    // 0x14075f5dc: imul rsi, rax
    rsi = v5940;

    // 0x14075f5e0: mov r14, qword ptr [rbp - 0x38]
    r14 = v3203;

    // 0x14075f5e4: mov rdi, r14
    rdi = v5952;

    // 0x14075f5e7: sub rdi, r8
    rdi = t141;

    // 0x14075f5ea: sub rdi, rsi
    rdi = t142;

    // 0x14075f5ed: mov r11, qword ptr [rbp - 0x40]
    r11 = v5400;

    // 0x14075f5f1: or r11, qword ptr [rbp - 0x50]
    r11 = v5238;

    // 0x14075f5f9: add rdi, rsi
    rdi = v5948;

    // 0x14075f5fc: add rdi, r8
    rdi = t143;

    // 0x14075f5ff: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3216;

    // 0x14075f606: mov r8, rbx
    r8 = v6001;

    // 0x14075f609: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3190;

    // 0x14075f610: sub r8, rcx
    r8 = t144;

    // 0x14075f617: add r8, rcx
    r8 = v6005;

    // 0x14075f61a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4351;

    // 0x14075f644: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3584;

    // 0x14075f64b: mov rsi, qword ptr [rcx + rsi]
    rsi = v3152;

    // 0x14075f659: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3684;

    // 0x14075f660: mov rcx, qword ptr [rcx + r15]
    rcx = v3152;

    // 0x14075f664: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x14075f668: mov r14, qword ptr [rbp - 0x10]
    r14 = v5482;

    // 0x14075f67a: setne r8b
    r8 = t145;

    // 0x14075f67e: or r8b, r9b
    r8 = t145;

    // 0x14075f681: and r8b, dl
    r8 = t145;

    // 0x14075f684: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4230;

    // 0x14075f68b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4375;

    // 0x14075f692: or r14, r13
    r14 = v6138;

    // 0x14075f6b4: add r9, r15
    r9 = v6161;

    // 0x14075f6b7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4738;

    // 0x14075f6c2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4845;

    // 0x14075f6c6: or rdi, rdx
    rdi = v6177;

    // 0x14075f6c9: or rdi, r11
    rdi = v5974;

    // 0x14075f6d0: or rdi, r8
    rdi = v6193;

    // 0x14075f6d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v6036;

    // 0x14075f6d7: imul r8, rdi
    r8 = v6202;

    // 0x14075f6e4: mov r8, rbx
    r8 = v6001;

    // 0x14075f6e7: sub r8, rsi
    r8 = t146;

    // 0x14075f6ea: imul r8, rdi
    r8 = v6229;

    // 0x14075f6ee: add r8, rsi
    r8 = t147;

    // 0x14075f6f6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3229;

    // 0x14075f6fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5814;

    // 0x14075f6fe: sub rsi, r8
    rsi = t148;

    // 0x14075f701: imul rsi, rdi
    rsi = v6264;

    // 0x14075f705: add rsi, r8
    rsi = t149;

    // 0x14075f710: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3244;

    // 0x14075f717: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4000;

    // 0x14075f71e: sub rsi, r8
    rsi = t150;

    // 0x14075f721: imul rsi, rdi
    rsi = v6299;

    // 0x14075f725: add rsi, r8
    rsi = t151;

    // 0x14075f730: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3257;

    // 0x14075f737: mov rsi, r8
    rsi = v6330;

    // 0x14075f73a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5797;

    // 0x14075f73e: sub rsi, rbx
    rsi = t152;

    // 0x14075f741: imul rsi, rdi
    rsi = v6336;

    // 0x14075f745: add rsi, rbx
    rsi = t153;

    // 0x14075f750: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3270;

    // 0x14075f757: sub rdi, r8
    rdi = t154;

    // 0x14075f75a: imul rdi, rax
    rdi = v6369;

    // 0x14075f768: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x14075f76f: sub rax, r8
    rax = t155;

    // 0x14075f772: lea rsi, [rdi + r8]
    rsi = t156;

    // 0x14075f776: sub rax, rdi
    rax = t157;

    // 0x14075f783: add rdi, rax
    rdi = t158;

    // 0x14075f78a: add rdi, rsi
    rdi = v6400;

    // 0x14075f795: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3160;

    // 0x14075f79c: sub rcx, qword ptr [rbp - 0x70]
    rcx = v6445;

    // 0x14075f7b1: sub r10, rax
    r10 = v4934;

    // 0x14075f7be: add r10, rcx
    r10 = t159;

    // 0x14075f7c1: add rax, qword ptr [rbp - 0x78]
    rax = v4954;

    // 0x14075f7d6: add rcx, r10
    rcx = v6503;

    // 0x14075f818: mov r8, qword ptr [rbp - 0x100]
    r8 = v2975;

    // 0x14075f81f: mov rcx, rsi
    rcx = v6443;

    // 0x14075f825: add rcx, rax
    rcx = v6582;

    // 0x14075f828: mov rax, rcx
    rax = v6590;

    // 0x14075f854: mov rdi, r15
    rdi = v6157;

    // 0x14075f857: sub rdi, r9
    rdi = v6635;

    // 0x14075f85e: sub rdi, rdx
    rdi = v6637;

    // 0x14075f86b: add rsi, rdi
    rsi = v6657;

    // 0x14075f873: sub rdi, rsi
    rdi = v6649;

    // 0x14075f876: mov r10, rdi
    r10 = v6671;

    // 0x14075f883: add rdi, r10
    rdi = v6681;

    // 0x14075f88b: add rax, r8
    rax = v6578;

    // 0x14075f88e: add rax, r9
    rax = v6695;

    // 0x14075f891: add rax, rdx
    rax = v6703;

    // 0x14075f894: add rax, rsi
    rax = v6711;

    // 0x14075f897: add rax, rdi
    rax = v6719;

    // 0x14075f8a8: pop rbp
    rbp = v2057;

    // 0x14075ebb6: mov rbp, rsp
    rbp = v6764;

    // 0x14075ebc0: mov r15, qword ptr [r12 + 0x198]
    r15 = v6515;

    // 0x14075ebef: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14075ebfe: mov rdi, rcx
    rdi = v6823;

    // 0x14075ec21: imul r9, rdx
    r9 = v6856;

    // 0x14075ec72: add rsi, r9
    rsi = v6868;

    // 0x14075ec87: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14075eca6: sub r10, r9
    r10 = v6991;

    // 0x14075ecfb: sub rbx, r10
    rbx = v7070;

    // 0x14075ed0b: add r10, rdi
    r10 = v7038;

    // 0x14075ed1b: mov rdi, rax
    rdi = v6967;

    // 0x14075ed26: add rbx, r11
    rbx = v7142;

    // 0x14075ed29: mov rax, qword ptr [r12]
    rax = v6085;

    // 0x14075ed35: mov rdi, qword ptr [r12 + 8]
    rdi = v5993;

    // 0x14075ed41: mov rdi, qword ptr [r12 + 0x30]
    rdi = v6019;

    // 0x14075ed4d: mov rdi, qword ptr [r12 + 0x48]
    rdi = v6208;

    // 0x14075ed56: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6241;

    // 0x14075ed62: mov rax, qword ptr [r12 + 0x88]
    rax = v6276;

    // 0x14075ed6e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14075ed76: mov r10, qword ptr [r12 + 0x150]
    r10 = v6311;

    // 0x14075ed85: mov r10, qword ptr [r12 + 0x158]
    r10 = v6348;

    // 0x14075ed94: mov r10, qword ptr [r12 + 0x170]
    r10 = v6424;

    // 0x14075edb7: mov r9, r8
    r9 = v7297;

    // 0x14075eddb: add rsi, r10
    rsi = v7340;

    // 0x14075edeb: mov r10, r8
    r10 = v7297;

    // 0x14075ee05: add rbx, r11
    rbx = v7389;

    // 0x14075ee19: mov r10, r8
    r10 = v7297;

    // 0x14075ee33: add rax, r11
    rax = v7449;

    // 0x14075ee47: mov r10, r8
    r10 = v7297;

    // 0x14075ee61: add rax, r11
    rax = v7509;

    // 0x14075ee75: mov r10, r8
    r10 = v7297;

    // 0x14075ee8f: add rbx, r11
    rbx = v7569;

    // 0x14075eebd: mov rax, r11
    rax = v7627;

    // 0x14075eeca: mov r11, rdi
    r11 = v7236;

    // 0x14075eecd: xor r11, r9
    r11 = v7637;

    // 0x14075eed4: mov rcx, r11
    rcx = v7648;

    // 0x14075eedb: mov r8, r11
    r8 = v7648;

    // 0x14075eee5: add rax, r10
    rax = v7635;

    // 0x14075ef00: mov r10, rdi
    r10 = v7236;

    // 0x14075ef03: xor r10, r9
    r10 = v7707;

    // 0x14075ef0a: mov rcx, r10
    rcx = v7718;

    // 0x14075ef11: mov r11, r10
    r11 = v7718;

    // 0x14075ef3c: mov rbx, rdi
    rbx = v7236;

    // 0x14075ef3f: xor rbx, r11
    rbx = v7775;

    // 0x14075ef46: mov rcx, rbx
    rcx = v7786;

    // 0x14075ef4d: mov r10, rbx
    r10 = v7786;

    // 0x14075ef6b: mov rbx, rdi
    rbx = v7236;

    // 0x14075ef6e: xor rbx, r11
    rbx = v7833;

    // 0x14075ef75: mov rcx, rbx
    rcx = v7844;

    // 0x14075ef7c: mov r14, rbx
    r14 = v7844;

    // 0x14075efbc: xor rdi, r10
    rdi = v7925;

    // 0x14075efc3: mov rcx, rdi
    rcx = v7934;

    // 0x14075efca: mov r11, rdi
    r11 = v7934;

    // 0x14075f007: mov r14, rcx
    r14 = v8006;

    // 0x14075f014: mov rsi, rax
    rsi = v7993;

    // 0x14075f017: xor rsi, r8
    rsi = v8012;

    // 0x14075f01e: mov rcx, rsi
    rcx = v8023;

    // 0x14075f025: mov rdi, rsi
    rdi = v8023;

    // 0x14075f03c: mov r10, rax
    r10 = v7993;

    // 0x14075f03f: xor r10, r9
    r10 = v8059;

    // 0x14075f046: mov rcx, r10
    rcx = v8070;

    // 0x14075f04d: mov rsi, r10
    rsi = v8070;

    // 0x14075f06f: mov r9, rax
    r9 = v7993;

    // 0x14075f072: xor r9, r8
    r9 = v8121;

    // 0x14075f079: mov rcx, r9
    rcx = v8132;

    // 0x14075f080: mov r10, r9
    r10 = v8132;

    // 0x14075f097: mov rdi, rcx
    rdi = v8163;

    // 0x14075f0d5: sub r11, r14
    r11 = v8241;

    // 0x14075f0d8: imul r11, rcx
    r11 = v8243;

    // 0x14075f0dc: mov rcx, rdi
    rcx = v8170;

    // 0x14075f0f6: mov r8, rax
    r8 = v7993;

    // 0x14075f0f9: xor r8, rdi
    r8 = v8266;

    // 0x14075f100: mov rcx, r8
    rcx = v8288;

    // 0x14075f107: mov r9, r8
    r9 = v8288;

    // 0x14075f10e: shr r9, cl
    r9 = v8303;

    // 0x14075f13c: mov r9, rdi
    r9 = v8368;

    // 0x14075f150: mov rdi, rax
    rdi = v7993;

    // 0x14075f153: xor rdi, rdx
    rdi = v8388;

    // 0x14075f15a: mov rcx, rdi
    rcx = v8399;

    // 0x14075f161: mov rax, rdi
    rax = v8399;

    // 0x14075f17c: lea rdx, [r14 + r11]
    rdx = v8251;

    // 0x14075f180: mov rcx, rax
    rcx = v8439;

    // 0x14075f1a1: mov r13, qword ptr [rbp - 0x48]
    r13 = v7223;

    // 0x14075f1a5: mov r9, r13
    r9 = v8485;

    // 0x14075f1a8: xor r9, rdi
    r9 = t160;

    // 0x14075f1ab: imul r9, rdi
    r9 = t161;

    // 0x14075f1af: mov rcx, r9
    rcx = v8496;

    // 0x14075f1b2: shr rcx, 0x3c
    rcx = t162;

    // 0x14075f1b6: mov rsi, r9
    rsi = v8496;

    // 0x14075f1b9: shr rsi, 0x20
    rsi = t163;

    // 0x14075f1bd: shr rsi, cl
    rsi = t164;

    // 0x14075f1c0: add r11, r8
    r11 = v8251;

    // 0x14075f1c3: add r8, rdx
    r8 = v8457;

    // 0x14075f1c6: xor rsi, r9
    rsi = t165;

    // 0x14075f1c9: imul rsi, rdi
    rsi = t166;

    // 0x14075f1d7: mov r9, r13
    r9 = v8485;

    // 0x14075f1da: xor r9, rdi
    r9 = t167;

    // 0x14075f1dd: imul r9, rdi
    r9 = t168;

    // 0x14075f1e1: mov rcx, r9
    rcx = v8563;

    // 0x14075f1e4: shr rcx, 0x3c
    rcx = t169;

    // 0x14075f1e8: mov rdx, r9
    rdx = v8563;

    // 0x14075f1eb: shr rdx, 0x20
    rdx = t170;

    // 0x14075f1ef: shr rdx, cl
    rdx = t171;

    // 0x14075f1f2: xor rdx, r9
    rdx = t172;

    // 0x14075f1f5: imul rdx, rdi
    rdx = t173;

    // 0x14075f1f9: xor rsi, rdx
    rsi = t174;

    // 0x14075f206: mov r9, r13
    r9 = v8485;

    // 0x14075f209: xor r9, rdi
    r9 = t175;

    // 0x14075f20c: imul r9, rdi
    r9 = t176;

    // 0x14075f210: mov rcx, r9
    rcx = v8621;

    // 0x14075f213: shr rcx, 0x3c
    rcx = t177;

    // 0x14075f217: mov r10, r9
    r10 = v8621;

    // 0x14075f21a: shr r10, 0x20
    r10 = t178;

    // 0x14075f21e: shr r10, cl
    r10 = t179;

    // 0x14075f22b: xor rcx, rsi
    rcx = t180;

    // 0x14075f22e: xor r10, r9
    r10 = t181;

    // 0x14075f231: imul r10, rdi
    r10 = t182;

    // 0x14075f235: xor r10, rdx
    r10 = t183;

    // 0x14075f242: xor rsi, r10
    rsi = t184;

    // 0x14075f254: mov rax, qword ptr [rbp - 0x18]
    rax = v6901;

    // 0x14075f275: or rsi, rcx
    rsi = t185;

    // 0x14075f278: sete bl
    rbx = t186;

    // 0x14075f285: mov rdi, r13
    rdi = v8485;

    // 0x14075f288: xor rdi, rsi
    rdi = t187;

    // 0x14075f28b: imul rdi, rsi
    rdi = t188;

    // 0x14075f28f: mov rcx, rdi
    rcx = v8768;

    // 0x14075f292: shr rcx, 0x3c
    rcx = t189;

    // 0x14075f296: mov r10, rdi
    r10 = v8768;

    // 0x14075f299: shr r10, 0x20
    r10 = t190;

    // 0x14075f29d: shr r10, cl
    r10 = t191;

    // 0x14075f2a2: xor r10, rdi
    r10 = t192;

    // 0x14075f2a5: imul r10, rsi
    r10 = t193;

    // 0x14075f2a9: xor r10, rdx
    r10 = t194;

    // 0x14075f2be: sete cl
    rcx = t195;

    // 0x14075f2c6: mov rdi, rcx
    rdi = v8838;

    // 0x14075f2d7: mov rsi, r13
    rsi = v8485;

    // 0x14075f2da: xor rsi, rax
    rsi = t196;

    // 0x14075f2dd: imul rsi, rax
    rsi = t197;

    // 0x14075f2e1: mov rcx, rsi
    rcx = v8869;

    // 0x14075f2e4: shr rcx, 0x3c
    rcx = t198;

    // 0x14075f2e8: mov r10, rsi
    r10 = v8869;

    // 0x14075f2eb: shr r10, 0x20
    r10 = t199;

    // 0x14075f2ef: shr r10, cl
    r10 = t200;

    // 0x14075f2f2: xor r10, rsi
    r10 = t201;

    // 0x14075f2f5: imul r10, rax
    r10 = t202;

    // 0x14075f2f9: xor r10, rdx
    r10 = t203;

    // 0x14075f300: sub r10, r14
    r10 = v8909;

    // 0x14075f303: mov rsi, r10
    rsi = v8927;

    // 0x14075f306: sub rsi, r11
    rsi = t204;

    // 0x14075f309: mov rax, qword ptr [rbp - 0x60]
    rax = v7154;

    // 0x14075f30d: add rax, r14
    rax = v8945;

    // 0x14075f317: sub rsi, r9
    rsi = v8937;

    // 0x14075f324: add rsi, rax
    rsi = t205;

    // 0x14075f32f: add r11, rax
    r11 = v8966;

    // 0x14075f332: add rax, r8
    rax = v8533;

    // 0x14075f34c: mov rbx, r13
    rbx = v8485;

    // 0x14075f34f: xor rbx, rdx
    rbx = t206;

    // 0x14075f352: imul rbx, rdx
    rbx = t207;

    // 0x14075f356: mov rcx, rbx
    rcx = v9035;

    // 0x14075f359: shr rcx, 0x3c
    rcx = t208;

    // 0x14075f35d: mov rax, rbx
    rax = v9035;

    // 0x14075f360: shr rax, 0x20
    rax = t209;

    // 0x14075f364: shr rax, cl
    rax = t210;

    // 0x14075f375: mov r12, r13
    r12 = v8485;

    // 0x14075f378: xor r12, r14
    r12 = t211;

    // 0x14075f37b: imul r12, r14
    r12 = t212;

    // 0x14075f37f: mov rcx, r12
    rcx = v9086;

    // 0x14075f382: shr rcx, 0x3c
    rcx = t213;

    // 0x14075f386: mov r15, r12
    r15 = v9086;

    // 0x14075f389: shr r15, 0x20
    r15 = t214;

    // 0x14075f38d: shr r15, cl
    r15 = t215;

    // 0x14075f390: xor rax, rbx
    rax = t216;

    // 0x14075f393: imul rax, rdx
    rax = t217;

    // 0x14075f397: xor r15, r12
    r15 = t218;

    // 0x14075f39a: imul r15, r14
    r15 = t219;

    // 0x14075f39e: xor r15, rax
    r15 = t220;

    // 0x14075f3ab: xor rdx, r15
    rdx = t221;

    // 0x14075f3b8: mov r14, r13
    r14 = v8485;

    // 0x14075f3bb: xor r14, rbx
    r14 = t222;

    // 0x14075f3be: imul r14, rbx
    r14 = t223;

    // 0x14075f3c2: mov rcx, r14
    rcx = v9164;

    // 0x14075f3c5: shr rcx, 0x3c
    rcx = t224;

    // 0x14075f3c9: mov r15, r14
    r15 = v9164;

    // 0x14075f3cc: shr r15, 0x20
    r15 = t225;

    // 0x14075f3d0: shr r15, cl
    r15 = t226;

    // 0x14075f3d3: xor r15, r14
    r15 = t227;

    // 0x14075f3d6: imul r15, rbx
    r15 = t228;

    // 0x14075f3da: xor r15, rax
    r15 = t229;

    // 0x14075f3e7: xor rcx, r15
    rcx = t230;

    // 0x14075f3ea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6786;

    // 0x14075f3ee: mov r14, qword ptr [rbp - 0x10]
    r14 = v6967;

    // 0x14075f400: add r11, rdi
    r11 = v8998;

    // 0x14075f403: or rcx, rdx
    rcx = t231;

    // 0x14075f406: sete dl
    rdx = t232;

    // 0x14075f409: and dl, r14b
    rdx = t233;

    // 0x14075f416: mov r14, r13
    r14 = v8485;

    // 0x14075f419: xor r14, rbx
    r14 = t234;

    // 0x14075f41c: imul r14, rbx
    r14 = t235;

    // 0x14075f420: mov rcx, r14
    rcx = v9283;

    // 0x14075f423: shr rcx, 0x3c
    rcx = t236;

    // 0x14075f427: mov r15, r14
    r15 = v9283;

    // 0x14075f42a: shr r15, 0x20
    r15 = t237;

    // 0x14075f42e: shr r15, cl
    r15 = t238;

    // 0x14075f431: xor r15, r14
    r15 = t239;

    // 0x14075f434: imul r15, rbx
    r15 = t240;

    // 0x14075f438: xor r15, rax
    r15 = t241;

    // 0x14075f44a: sete bl
    rbx = t242;

    // 0x14075f44d: mov r12, rbx
    r12 = v9347;

    // 0x14075f45a: mov r14, r13
    r14 = v8485;

    // 0x14075f45d: xor r14, rbx
    r14 = t243;

    // 0x14075f460: imul r14, rbx
    r14 = t244;

    // 0x14075f464: mov rcx, r14
    rcx = v9362;

    // 0x14075f467: shr rcx, 0x3c
    rcx = t245;

    // 0x14075f46b: mov r15, r14
    r15 = v9362;

    // 0x14075f46e: shr r15, 0x20
    r15 = t246;

    // 0x14075f472: shr r15, cl
    r15 = t247;

    // 0x14075f47f: xor r15, r14
    r15 = t248;

    // 0x14075f482: imul r15, rbx
    r15 = t249;

    // 0x14075f486: xor r15, rax
    r15 = t250;

    // 0x14075f489: sub r15, r8
    r15 = t251;

    // 0x14075f48c: sub r15, r9
    r15 = v9429;

    // 0x14075f48f: sub r15, rsi
    r15 = v9437;

    // 0x14075f492: sub r15, rdi
    r15 = v9445;

    // 0x14075f49f: add rax, r15
    rax = t252;

    // 0x14075f4a6: add rax, r11
    rax = v9248;

    // 0x14075f4ad: mov eax, r13d
    rax = t253;

    // 0x14075f4b0: and eax, 0x1790b8a
    rax = t254;

    // 0x14075f4b5: add eax, eax
    rax = t255;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    rbx = t256;

    // 0x14075f4c5: and ebx, esi
    rbx = t257;

    // 0x14075f4c7: neg eax
    rax = t258;

    // 0x14075f4c9: add eax, r13d
    rax = t259;

    // 0x14075f4cc: add eax, 0x11790b8a
    rax = t260;

    // 0x14075f4d1: and eax, esi
    rax = t261;

    // 0x14075f4d3: mov r11, r13
    r11 = v8485;

    // 0x14075f4d6: shr r11, 0x1d
    r11 = t262;

    // 0x14075f4da: mov r9, r13
    r9 = v8485;

    // 0x14075f4dd: shr r9, 0x1c
    r9 = t263;

    // 0x14075f4e1: and r9d, 0xdc876db
    r9 = t264;

    // 0x14075f4ec: setb cl
    rcx = t265;

    // 0x14075f4f4: seta r8b
    r8 = t266;

    // 0x14075f4f8: add r11d, ecx
    r11 = t267;

    // 0x14075f501: lea ebx, [r11 + r15]
    rbx = t268;

    // 0x14075f505: mov edi, ebx
    rdi = t268;

    // 0x14075f507: and edi, esi
    rdi = t269;

    // 0x14075f509: sub ebx, r9d
    rbx = t270;

    // 0x14075f50c: sub ebx, r8d
    rbx = t271;

    // 0x14075f50f: and esi, ebx
    rsi = t272;

    // 0x14075f511: shl rbx, 0x1d
    rbx = t273;

    // 0x14075f515: or rax, rbx
    rax = t274;

    // 0x14075f518: mov rbx, r13
    rbx = v8485;

    // 0x14075f51b: shr rbx, 0x3a
    rbx = t275;

    // 0x14075f51f: shr r13, 0x39
    r13 = t276;

    // 0x14075f523: and r13b, 0x1e
    r13 = t277;

    // 0x14075f52a: setb r15b
    r15 = t278;

    // 0x14075f535: sete r11b
    r11 = t279;

    // 0x14075f539: and cl, r11b
    rcx = t280;

    // 0x14075f53c: or cl, r15b
    rcx = t281;

    // 0x14075f53f: add r9d, r8d
    r9 = t282;

    // 0x14075f542: neg r9d
    r9 = t283;

    // 0x14075f54c: sete r9b
    r9 = t284;

    // 0x14075f550: and r8b, r9b
    r8 = t285;

    // 0x14075f55f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7397;

    // 0x14075f575: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7457;

    // 0x14075f581: seta sil
    rsi = t286;

    // 0x14075f58f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7517;

    // 0x14075f59b: or sil, r8b
    rsi = t287;

    // 0x14075f59e: or sil, r13b
    rsi = t288;

    // 0x14075f5a1: add cl, bl
    rcx = t289;

    // 0x14075f5ad: and r8, rax
    r8 = t290;

    // 0x14075f5b0: sub cl, sil
    rcx = t291;

    // 0x14075f5b3: add cl, 0xf
    rcx = t292;

    // 0x14075f5b6: movzx eax, cl
    rax = t293;

    // 0x14075f5b9: shl rax, 0x3a
    rax = t294;

    // 0x14075f5bd: or r8, rax
    r8 = t295;

    // 0x14075f5c0: mov al, byte ptr [rbp - 3]
    rax = t296;

    // 0x14075f5c6: or al, dl
    rax = t297;

    // 0x14075f5ce: or rax, qword ptr [rbp - 0x18]
    rax = v9917;

    // 0x14075f5d2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7171;

    // 0x14075f5d9: sub rsi, r8
    rsi = t298;

    // 0x14075f5dc: imul rsi, rax
    rsi = v9933;

    // 0x14075f5e0: mov r14, qword ptr [rbp - 0x38]
    r14 = v7197;

    // 0x14075f5e4: mov rdi, r14
    rdi = v9945;

    // 0x14075f5e7: sub rdi, r8
    rdi = t299;

    // 0x14075f5ea: sub rdi, rsi
    rdi = t300;

    // 0x14075f5ed: mov r11, qword ptr [rbp - 0x40]
    r11 = v9393;

    // 0x14075f5f1: or r11, qword ptr [rbp - 0x50]
    r11 = v9231;

    // 0x14075f5f9: add rdi, rsi
    rdi = v9941;

    // 0x14075f5fc: add rdi, r8
    rdi = t301;

    // 0x14075f5ff: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7210;

    // 0x14075f606: mov r8, rbx
    r8 = v9994;

    // 0x14075f609: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7184;

    // 0x14075f610: sub r8, rcx
    r8 = t302;

    // 0x14075f617: add r8, rcx
    r8 = v9998;

    // 0x14075f61a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8344;

    // 0x14075f625: sub r14, r9
    r14 = v9945;

    // 0x14075f644: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7577;

    // 0x14075f659: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7677;

    // 0x14075f664: mov r12, qword ptr [rbp - 0x68]
    r12 = v6083;

    // 0x14075f668: mov r14, qword ptr [rbp - 0x10]
    r14 = v9475;

    // 0x14075f67a: setne r8b
    r8 = t303;

    // 0x14075f67e: or r8b, r9b
    r8 = t303;

    // 0x14075f681: and r8b, dl
    r8 = t304;

    // 0x14075f684: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8223;

    // 0x14075f68b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8368;

    // 0x14075f692: or r14, r13
    r14 = v10129;

    // 0x14075f6a6: imul r15, r14
    r15 = v10142;

    // 0x14075f6b7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8731;

    // 0x14075f6c2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8838;

    // 0x14075f6c6: or rdi, rdx
    rdi = v10170;

    // 0x14075f6c9: or rdi, r11
    rdi = v9967;

    // 0x14075f6d0: or rdi, r8
    rdi = v10186;

    // 0x14075f6d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v10029;

    // 0x14075f6db: add r8, qword ptr [rbp - 0x20]
    r8 = v9826;

    // 0x14075f6e4: mov r8, rbx
    r8 = v9994;

    // 0x14075f6e7: sub r8, rsi
    r8 = v10220;

    // 0x14075f6ee: add r8, rsi
    r8 = v10068;

    // 0x14075f6f6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7223;

    // 0x14075f6fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v9807;

    // 0x14075f6fe: sub rsi, r8
    rsi = v10253;

    // 0x14075f705: add rsi, r8
    rsi = v10255;

    // 0x14075f710: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7238;

    // 0x14075f717: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7993;

    // 0x14075f71e: sub rsi, r8
    rsi = v10288;

    // 0x14075f725: add rsi, r8
    rsi = v10290;

    // 0x14075f730: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7251;

    // 0x14075f737: mov rsi, r8
    rsi = v10323;

    // 0x14075f73a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9790;

    // 0x14075f73e: sub rsi, rbx
    rsi = v10325;

    // 0x14075f745: add rsi, rbx
    rsi = v10327;

    // 0x14075f750: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7264;

    // 0x14075f757: sub rdi, r8
    rdi = t305;

    // 0x14075f75a: imul rdi, rax
    rdi = v10362;

    // 0x14075f768: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6786;

    // 0x14075f76f: sub rax, r8
    rax = t306;

    // 0x14075f772: lea rsi, [rdi + r8]
    rsi = t307;

    // 0x14075f776: sub rax, rdi
    rax = t308;

    // 0x14075f783: add rdi, rax
    rdi = t309;

    // 0x14075f78a: add rdi, rsi
    rdi = v10393;

    // 0x14075f795: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7154;

    // 0x14075f79c: sub rcx, qword ptr [rbp - 0x70]
    rcx = v10438;

    // 0x14075f7ad: imul rax, r14
    rax = v10456;

    // 0x14075f7b1: sub r10, rax
    r10 = t310;

    // 0x14075f7be: add r10, rcx
    r10 = t311;

    // 0x14075f7d6: add rcx, r10
    rcx = v10504;

    // 0x14075f818: mov r8, qword ptr [rbp - 0x100]
    r8 = v6969;

    // 0x14075f81f: mov rcx, rsi
    rcx = v10436;

    // 0x14075f825: add rcx, rax
    rcx = v10575;

    // 0x14075f828: mov rax, rcx
    rax = v10583;

    // 0x14075f850: imul rax, r14
    rax = v10622;

    // 0x14075f854: mov rdi, r15
    rdi = v10150;

    // 0x14075f857: sub rdi, r9
    rdi = v10628;

    // 0x14075f85e: sub rdi, rdx
    rdi = v10630;

    // 0x14075f873: sub rdi, rsi
    rdi = v10642;

    // 0x14075f876: mov r10, rdi
    r10 = v10664;

    // 0x14075f88e: add rax, r9
    rax = v10688;

    // 0x14075f891: add rax, rdx
    rax = v10696;

    // 0x14075f894: add rax, rsi
    rax = v10704;

    // 0x14075f897: add rax, rdi
    rax = v10712;

    // 0x14075f8a8: pop rbp
    rbp = v6759;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10538;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10603;

    // 0x14038d65a: mov rsp, r12
    rsp = v10076;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;
    zmm0 = t316;
    zmm0 = t317;
    zmm0 = t318;

    // 0x14038d691: mov r12, rsp
    r12 = v11561;

    // 0x142219893: mov rbp, rsp
    rbp = v11653;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v11614;

    // 0x142219902: add rdi, rsi
    rdi = v11723;

    // 0x142219905: mov r9, rdi
    r9 = v11764;

    // 0x142219938: sub rcx, rsi
    rcx = v11725;

    // 0x14221994f: add r9, rsi
    r9 = v11772;

    // 0x14221997a: sub rdi, rsi
    rdi = v11893;

    // 0x14221998a: mov r14, rcx
    r14 = v11911;

    // 0x1422199cb: sub rsi, rdi
    rsi = v11970;

    // 0x1422199ed: add rcx, rdi
    rcx = v12009;

    // 0x142219a09: mov r13, r9
    r13 = v11882;

    // 0x142219a10: add rdi, r8
    rdi = v12027;

    // 0x142219a21: mov r10, rsi
    r10 = v12035;

    // 0x142219a24: xor r10, r8
    r10 = v12073;

    // 0x142219a2b: mov rcx, r10
    rcx = v12084;

    // 0x142219a32: mov r9, r10
    r9 = v12084;

    // 0x142219a46: mov rbx, rsi
    rbx = v12035;

    // 0x142219a49: xor rbx, r11
    rbx = v12113;

    // 0x142219a50: mov rcx, rbx
    rcx = v12124;

    // 0x142219a57: mov rdi, rbx
    rdi = v12124;

    // 0x142219a89: mov r10, rsi
    r10 = v12035;

    // 0x142219a8c: xor r10, r9
    r10 = v12192;

    // 0x142219a93: mov rcx, r10
    rcx = v12203;

    // 0x142219a9a: mov r11, r10
    r11 = v12203;

    // 0x142219ac5: mov r11, rsi
    r11 = v12035;

    // 0x142219ac8: xor r11, r10
    r11 = v12259;

    // 0x142219acf: mov rcx, r11
    rcx = v12270;

    // 0x142219ad6: mov rbx, r11
    rbx = v12270;

    // 0x142219b14: xor rsi, r9
    rsi = v12357;

    // 0x142219b1b: mov rcx, rsi
    rcx = v12366;

    // 0x142219b22: mov r10, rsi
    r10 = v12366;

    // 0x142219b61: mov r9, r13
    r9 = v12443;

    // 0x142219b64: xor r9, r8
    r9 = v12445;

    // 0x142219b6b: mov rcx, r9
    rcx = v12456;

    // 0x142219b72: mov rdi, r9
    rdi = v12456;

    // 0x142219b86: mov r11, r13
    r11 = v12443;

    // 0x142219b89: xor r11, r10
    r11 = v12485;

    // 0x142219b90: mov rcx, r11
    rcx = v12496;

    // 0x142219b97: mov rbx, r11
    rbx = v12496;

    // 0x142219bc9: mov r10, r13
    r10 = v12443;

    // 0x142219bcc: xor r10, r9
    r10 = v12563;

    // 0x142219bd3: mov rcx, r10
    rcx = v12574;

    // 0x142219bda: mov r11, r10
    r11 = v12574;

    // 0x142219c05: mov r11, r13
    r11 = v12443;

    // 0x142219c08: xor r11, r10
    r11 = v12630;

    // 0x142219c0f: mov rcx, r11
    rcx = v12641;

    // 0x142219c16: mov rbx, r11
    rbx = v12641;

    // 0x142219c49: sub r8, rsi
    r8 = v12713;

    // 0x142219c70: mov r10, rcx
    r10 = v12763;

    // 0x142219c81: mov r9, r13
    r9 = v12443;

    // 0x142219c84: xor r9, rdx
    r9 = v12783;

    // 0x142219c8b: mov rcx, r9
    rcx = v12794;

    // 0x142219c92: mov r11, r9
    r11 = v12794;

    // 0x142219cad: add r8, rsi
    r8 = v12439;

    // 0x142219cb0: mov rcx, r11
    rcx = v12834;

    // 0x142219cb3: sub rcx, r8
    rcx = v12860;

    // 0x142219cc3: mov r11, r12
    r11 = v11570;

    // 0x142219cdc: mov r9, rdx
    r9 = v12893;

    // 0x142219cdf: xor r9, rsi
    r9 = v12895;

    // 0x142219ce6: mov rcx, r9
    rcx = v12906;

    // 0x142219ced: mov rdi, r9
    rdi = v12906;

    // 0x142219cfb: add r14, r8
    r14 = v12852;

    // 0x142219d0f: mov r9, rdx
    r9 = v12893;

    // 0x142219d12: xor r9, r8
    r9 = v12958;

    // 0x142219d19: mov rcx, r9
    rcx = v12969;

    // 0x142219d20: mov rsi, r9
    rsi = v12969;

    // 0x142219d3e: mov r9, rdx
    r9 = v12893;

    // 0x142219d41: xor r9, r8
    r9 = v13016;

    // 0x142219d48: mov rcx, r9
    rcx = v13027;

    // 0x142219d4f: mov r10, r9
    r10 = v13027;

    // 0x142219d66: mov rdi, rcx
    rdi = v13058;

    // 0x142219d9d: sub r12, r14
    r12 = v13125;

    // 0x142219dab: mov rcx, rdi
    rcx = v13065;

    // 0x142219dc0: mov rdi, rdx
    rdi = v12893;

    // 0x142219dc3: xor rdi, rax
    rdi = v13170;

    // 0x142219dca: mov rcx, rdi
    rcx = v13181;

    // 0x142219dd1: mov r8, rdi
    r8 = v13181;

    // 0x142219e06: mov rdi, rcx
    rdi = v13254;

    // 0x142219e17: xor rdx, rax
    rdx = v13274;

    // 0x142219e1e: mov rcx, rdx
    rcx = v13283;

    // 0x142219e25: mov r8, rdx
    r8 = v13283;

    // 0x142219e40: mov rdx, r8
    rdx = v13323;

    // 0x142219e43: sub rdx, r14
    rdx = v13341;

    // 0x142219e46: sub rdx, r12
    rdx = v13343;

    // 0x142219e57: mov r10, rax
    r10 = v13359;

    // 0x142219e5a: xor r10, rsi
    r10 = v13361;

    // 0x142219e61: mov rcx, r10
    rcx = v13372;

    // 0x142219e68: mov r8, r10
    r8 = v13372;

    // 0x142219e90: mov rsi, rax
    rsi = v13359;

    // 0x142219e93: xor rsi, rdx
    rsi = v13422;

    // 0x142219e9a: mov rcx, rsi
    rcx = v13433;

    // 0x142219ea1: mov r10, rsi
    r10 = v13433;

    // 0x142219ecc: mov r11, rax
    r11 = v13359;

    // 0x142219ecf: xor r11, r10
    r11 = v13489;

    // 0x142219ed6: mov rcx, r11
    rcx = v13500;

    // 0x142219edd: mov rsi, r11
    rsi = v13500;

    // 0x142219efb: mov r11, rax
    r11 = v13359;

    // 0x142219efe: xor r11, r10
    r11 = v13547;

    // 0x142219f05: mov rcx, r11
    rcx = v13558;

    // 0x142219f0c: mov rbx, r11
    rbx = v13558;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11882;

    // 0x142219f5c: add rdx, r14
    rdx = v12939;

    // 0x142219f69: sub rsi, rdx
    rsi = v13675;

    // 0x142219f82: mov r15, r11
    r15 = v13716;

    // 0x142219f8f: xor rax, r10
    rax = v13720;

    // 0x142219f96: mov rcx, rax
    rcx = v13729;

    // 0x142219f9d: mov r11, rax
    r11 = v13729;

    // 0x142219fbf: mov rax, r11
    rax = v13787;

    // 0x142219fc2: sub rax, r14
    rax = v13805;

    // 0x142219fc5: sub rax, r12
    rax = v13807;

    // 0x142219fc8: sub rax, r9
    rax = v13815;

    // 0x142219fcb: sub rax, rsi
    rax = v13823;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v11570;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v11593;

    // 0x142219fe9: add rdx, rax
    rdx = v13851;

    // 0x142219fec: add rdx, rsi
    rdx = v13864;

    // 0x14221a000: add rax, rcx
    rax = v13882;

    // 0x14221a035: mov rax, r13
    rax = v12443;

    // 0x14221a040: mov rdi, r13
    rdi = v12443;

    // 0x14221a043: mov r14, r13
    r14 = v12443;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v9986;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v10012;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v2051;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v10417;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v11846;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v12054;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v12326;

    // 0x14221a0d1: mov r8, r14
    r8 = v13995;

    // 0x14221a0d8: mov rdx, r14
    rdx = v13995;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v14364;

    // 0x14221a144: sub r13, r10
    r13 = t319;

    // 0x14221a147: mov rsi, r13
    rsi = v14389;

    // 0x14221a14a: imul rsi, rax
    rsi = v14397;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v13254;

    // 0x14221a152: mov rax, r14
    rax = v14403;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v13135;

    // 0x14221a159: or rax, r12
    rax = v14407;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v11675;

    // 0x14221a181: mov r8, rcx
    r8 = v14440;

    // 0x14221a187: sub r8, rsi
    r8 = t320;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t321;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v14069;

    // 0x14221a196: sub r11, r9
    r11 = t322;

    // 0x14221a199: add r9, r8
    r9 = v14470;

    // 0x14221a19c: sub r11, r8
    r11 = v14474;

    // 0x14221a19f: add r8, rsi
    r8 = v14399;

    // 0x14221a1a2: sub r13, r8
    r13 = t323;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v13685;

    // 0x14221a1ad: add r9, r11
    r9 = v14482;

    // 0x14221a1b0: sub r13, r11
    r13 = v14506;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v13758;

    // 0x14221a1bb: add r13, r9
    r13 = v14520;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14030;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t324;

    // 0x14221a1cf: add r8, rsi
    r8 = t325;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13230;

    // 0x14221a1e0: or r11, rax
    r11 = v14514;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t326;

    // 0x14221a1fc: or rdx, r11
    rdx = v14618;

    // 0x14221a1ff: imul r8, rdx
    r8 = v14562;

    // 0x14221a203: add r8, rcx
    r8 = t327;

    // 0x14221a227: mov rax, r11
    rax = v14579;

    // 0x14221a22a: or rax, r12
    rax = v14407;

    // 0x14221a22d: or rcx, r14
    rcx = v14672;

    // 0x14221a230: or rcx, rax
    rcx = v14683;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v14056;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v14043;

    // 0x14221a23e: sub rax, rdi
    rax = v14697;

    // 0x14221a241: imul rax, rdx
    rax = v14701;

    // 0x14221a245: add rax, rdi
    rax = v14709;

    // 0x14221a25d: imul rcx, rax
    rcx = v14742;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v12763;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = v12731;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = v14344;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v13995;

    // 0x14221a27f: mov r9, rax
    r9 = v14771;

    // 0x14221a285: add r9, r9
    r9 = v14775;

    // 0x14221a288: add rdx, rax
    rdx = v14769;

    // 0x14221a28b: mov rsi, rdx
    rsi = v14790;

    // 0x14221a28e: sub rdx, r9
    rdx = v14790;

    // 0x14221a2b1: mov r15, rax
    r15 = v14771;

    // 0x14221a2c1: mov r12, rax
    r12 = v14858;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11570;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v13894;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14713;

    // 0x14221a2fe: mov r13, rsi
    r13 = v14901;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = v14095;

    // 0x14221a31a: mov rax, r15
    rax = v14995;

    // 0x14221a31d: sub rax, r10
    rax = v15010;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14409;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14069;

    // 0x14221a32c: sub rcx, r10
    rcx = v15026;

    // 0x14221a32f: sub rcx, rax
    rcx = v15028;

    // 0x14221a336: add rax, r10
    rax = v15002;

    // 0x14221a339: add rax, rcx
    rax = v15044;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14082;

    // 0x14221a34a: sub rcx, rbx
    rcx = t328;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t329;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = v15085;

    // 0x14221a359: sub r14, rax
    r14 = t330;

    // 0x14221a35c: add r15, r14
    r15 = t331;

    // 0x14221a363: add rdi, r14
    rdi = t332;

    // 0x14221a366: add r14, rcx
    r14 = t333;

    // 0x14221a369: add rax, r9
    rax = t334;

    // 0x14221a36c: sub rdi, r15
    rdi = v15119;

    // 0x14221a36f: sub r14, r15
    r14 = v15127;

    // 0x14221a372: add rax, r15
    rax = v15135;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v13685;

    // 0x14221a37d: sub r14, rdi
    r14 = v15151;

    // 0x14221a380: add rax, rdi
    rax = v15159;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v13758;

    // 0x14221a38b: add rax, r14
    rax = v15181;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v12834;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13323;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13254;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13787;

    // 0x14221a3c5: sub rcx, rax
    rcx = v15244;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v15252;

    // 0x14221a3df: add rdx, rax
    rdx = v15272;

    // 0x14221a3f3: add rax, rcx
    rax = v15290;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v12731;

    // 0x14221a427: add rcx, r8
    rcx = v15335;

    // 0x14221a42f: sub r8, rcx
    r8 = v15331;

    // 0x14221a43c: add rdx, r8
    rdx = v15357;

    // 0x14221a444: sub r8, rdx
    r8 = v15349;

    // 0x14221a451: add rsi, r8
    rsi = v15379;

    // 0x14221a458: sub r8, rsi
    r8 = v15371;

    // 0x14221a465: add rdi, r8
    rdi = v15401;

    // 0x14221a46c: sub r8, rdi
    r8 = v15393;

    // 0x14221a46f: mov r9, r8
    r9 = v15415;

    // 0x14221a47c: add r8, r9
    r8 = v15425;

    // 0x14221a483: add rax, qword ptr [rbp - 0xe8]
    rax = v11996;

    // 0x14221a48a: add rax, rcx
    rax = v15439;

    // 0x14221a48d: add rax, rdx
    rax = v15447;

    // 0x14221a490: add rax, rsi
    rax = v15455;

    // 0x14221a493: add rax, rdi
    rax = v15463;

    // 0x14221a496: add rax, r8
    rax = v15471;

    // 0x14221a4aa: mov r12, r13
    r12 = v14962;

    // 0x14221a4b4: pop rbp
    rbp = v10752;

    // 0x1403bfba9: mov rsp, r12
    rsp = v15505;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14542;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14631;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14834;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14949;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15056;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15195;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bfbb9: ret
    rsp = 0x7fff001ff130;

    // 0x1403b0e7b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x1403b0e80;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403b0e8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e5e769: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e5e77a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14075ebb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14075ebd2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe8c6d3d0cee92375;

    // 0x14075ebe9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe8c6d3d0cee92376;

    // 0x14075ec33: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbaf2337a3b2d07af;

    // 0x14075ec47: cmp r15, r10
    *(bytes<0>*)<sym> = 0xbaf2337a3b2d07b0;

    // 0x14075ec81: cmp r15, r10
    *(bytes<0>*)<sym> = 0x904079e443a80f8e;

    // 0x14075ec8f: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v2975;

    // 0x14075ecf7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x14075ed1e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x14075ed2d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3160;

    // 0x14075ed3a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t419;
    *(uint8_t*)0x7fff001fed66 = t420;
    *(uint8_t*)0x7fff001fed65 = t421;
    *(uint8_t*)0x7fff001fed64 = t422;
    *(uint8_t*)0x7fff001fed63 = t423;
    *(uint8_t*)0x7fff001fed62 = t424;
    *(uint8_t*)0x7fff001fed61 = t425;
    *(uint64_t*)0x7fff001fed60 = v3177;

    // 0x14075ed46: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t426;
    *(uint8_t*)0x7fff001fed56 = t427;
    *(uint8_t*)0x7fff001fed55 = t428;
    *(uint8_t*)0x7fff001fed54 = t429;
    *(uint8_t*)0x7fff001fed53 = t430;
    *(uint8_t*)0x7fff001fed52 = t431;
    *(uint8_t*)0x7fff001fed51 = t432;
    *(uint64_t*)0x7fff001fed50 = v3190;

    // 0x14075ed52: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3203;

    // 0x14075ed5b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v3216;

    // 0x14075ed6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v3229;

    // 0x14075ed7e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t447;
    *(uint8_t*)0x7fff001fed4e = t448;
    *(uint8_t*)0x7fff001fed4d = t449;
    *(uint8_t*)0x7fff001fed4c = t450;
    *(uint8_t*)0x7fff001fed4b = t451;
    *(uint8_t*)0x7fff001fed4a = t452;
    *(uint8_t*)0x7fff001fed49 = t453;
    *(uint64_t*)0x7fff001fed48 = v3244;

    // 0x14075ed8d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v3257;

    // 0x14075ed9c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v3270;

    // 0x14075eda3: mov qword ptr [r9 + rsi], rbx
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xe8;
    *(uint8_t*)0x7fff001fed2d = 0xe;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0x3;
    *(uint8_t*)0x7fff001fed2a = 0x8;
    *(uint8_t*)0x7fff001fed29 = 0x24;
    *(uint64_t*)0x7fff001fed28 = v3152;

    // 0x14075edca: mov ebx, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x14075ee08: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3404;

    // 0x14075ee36: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3464;

    // 0x14075ee64: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3524;

    // 0x14075ee92: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v3584;

    // 0x14075eee8: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3684;

    // 0x14075efe8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5a1a95403190f2d;

    // 0x14075f09a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4170;

    // 0x14075f0b8: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4210;

    // 0x14075f0c4: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4230;

    // 0x14075f0ef: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4000;

    // 0x14075f12a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4351;

    // 0x14075f13f: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4375;

    // 0x14075f175: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4446;

    // 0x14075f245: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14075f26a: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4738;

    // 0x14075f2b6: cmp r10, rax
    *(bytes<0>*)<sym> = t469;

    // 0x14075f2c9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4845;

    // 0x14075f2fc: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4017;

    // 0x14075f310: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4954;

    // 0x14075f371: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14075f3f8: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5238;

    // 0x14075f447: cmp r15, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x14075f47b: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v5400;

    // 0x14075f4a9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5482;

    // 0x14075f4ad: mov eax, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x14075f4b0: and eax, 0x1790b8a
    *(bytes<0>*)<sym> = t472;

    // 0x14075f4b5: add eax, eax
    *(bytes<0>*)<sym> = t473;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    *(bytes<0>*)<sym> = t474;

    // 0x14075f4c5: and ebx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x14075f4c7: neg eax
    *(bytes<0>*)<sym> = t476;

    // 0x14075f4c9: add eax, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x14075f4cc: add eax, 0x11790b8a
    *(bytes<0>*)<sym> = t478;

    // 0x14075f4d1: and eax, esi
    *(bytes<0>*)<sym> = t479;

    // 0x14075f4e1: and r9d, 0xdc876db
    *(bytes<0>*)<sym> = t480;

    // 0x14075f4ea: cmp ebx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x14075f4f2: cmp eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x14075f4f8: add r11d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x14075f501: lea ebx, [r11 + r15]
    *(bytes<0>*)<sym> = t484;

    // 0x14075f507: and edi, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14075f509: sub ebx, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x14075f50c: sub ebx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x14075f50f: and esi, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x14075f527: cmp edi, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x14075f52e: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x14075f53f: add r9d, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x14075f542: neg r9d
    *(bytes<0>*)<sym> = t492;

    // 0x14075f545: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t493;

    // 0x14075f553: cmp esi, edi
    *(bytes<0>*)<sym> = t494;

    // 0x14075f567: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5797;

    // 0x14075f57d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5814;

    // 0x14075f597: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5833;

    // 0x14075f5b6: movzx eax, cl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x14075f628: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6036;

    // 0x14075f66c: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v6085;

    // 0x14075f670: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t497;
    *(uint8_t*)0x7fff001fee4e = t498;
    *(uint8_t*)0x7fff001fee4d = t499;
    *(uint8_t*)0x7fff001fee4c = t500;
    *(uint8_t*)0x7fff001fee4b = t501;
    *(uint8_t*)0x7fff001fee4a = t502;
    *(uint8_t*)0x7fff001fee49 = t503;
    *(uint64_t*)0x7fff001fee48 = v5993;

    // 0x14075f675: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t504;
    *(uint8_t*)0x7fff001fee76 = t505;
    *(uint8_t*)0x7fff001fee75 = t506;
    *(uint8_t*)0x7fff001fee74 = t507;
    *(uint8_t*)0x7fff001fee73 = t508;
    *(uint8_t*)0x7fff001fee72 = t509;
    *(uint8_t*)0x7fff001fee71 = t510;
    *(uint64_t*)0x7fff001fee70 = v6019;

    // 0x14075f6df: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v6208;

    // 0x14075f6f1: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t511;
    *(uint8_t*)0x7fff001fee96 = t512;
    *(uint8_t*)0x7fff001fee95 = t513;
    *(uint8_t*)0x7fff001fee94 = t514;
    *(uint8_t*)0x7fff001fee93 = t515;
    *(uint8_t*)0x7fff001fee92 = t516;
    *(uint8_t*)0x7fff001fee91 = t517;
    *(uint64_t*)0x7fff001fee90 = v6241;

    // 0x14075f708: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t518;
    *(uint8_t*)0x7fff001feece = t519;
    *(uint8_t*)0x7fff001feecd = t520;
    *(uint8_t*)0x7fff001feecc = t521;
    *(uint8_t*)0x7fff001feecb = t522;
    *(uint8_t*)0x7fff001feeca = t523;
    *(uint8_t*)0x7fff001feec9 = t524;
    *(uint64_t*)0x7fff001feec8 = v6276;

    // 0x14075f728: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v6311;

    // 0x14075f748: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v6348;

    // 0x14075f78d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v6424;

    // 0x14075f7d9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6515;

    // 0x14075f7fb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6545;

    // 0x14075f83e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6610;

    // 0x14075ebb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t546;
    *(uint8_t*)0x7fff001fee36 = t547;
    *(uint8_t*)0x7fff001fee35 = t548;
    *(uint8_t*)0x7fff001fee34 = t549;
    *(uint8_t*)0x7fff001fee33 = t550;
    *(uint8_t*)0x7fff001fee32 = t551;
    *(uint8_t*)0x7fff001fee31 = t552;
    *(uint64_t*)0x7fff001fee30 = v6759;

    // 0x14075ebd2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x279ec674d2013a85;

    // 0x14075ebd9: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14075ebe9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x279ec674d2013a86;

    // 0x14075ec33: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9ca261e3e451ebf;

    // 0x14075ec36: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14075ec47: cmp r15, r10
    *(bytes<0>*)<sym> = 0xf9ca261e3e451ec0;

    // 0x14075ec81: cmp r15, r10
    *(bytes<0>*)<sym> = 0xcf186c8846c0269e;

    // 0x14075ec8f: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v6969;

    // 0x14075ecf7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6901;

    // 0x14075ed1e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6967;

    // 0x14075ed2d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0x5f;
    *(uint8_t*)0x7fff001fedd5 = 0xa9;
    *(uint8_t*)0x7fff001fedd4 = 0x80;
    *(uint8_t*)0x7fff001fedd3 = 0x82;
    *(uint8_t*)0x7fff001fedd2 = 0x3c;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v7154;

    // 0x14075ed3a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t553;
    *(uint8_t*)0x7fff001fed66 = t554;
    *(uint8_t*)0x7fff001fed65 = t555;
    *(uint8_t*)0x7fff001fed64 = t556;
    *(uint8_t*)0x7fff001fed63 = t557;
    *(uint8_t*)0x7fff001fed62 = t558;
    *(uint8_t*)0x7fff001fed61 = t559;
    *(uint64_t*)0x7fff001fed60 = v7171;

    // 0x14075ed46: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t560;
    *(uint8_t*)0x7fff001fed56 = t561;
    *(uint8_t*)0x7fff001fed55 = t562;
    *(uint8_t*)0x7fff001fed54 = t563;
    *(uint8_t*)0x7fff001fed53 = t564;
    *(uint8_t*)0x7fff001fed52 = t565;
    *(uint8_t*)0x7fff001fed51 = t566;
    *(uint64_t*)0x7fff001fed50 = v7184;

    // 0x14075ed52: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7197;

    // 0x14075ed5b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t567;
    *(uint8_t*)0x7fff001fed5e = t568;
    *(uint8_t*)0x7fff001fed5d = t569;
    *(uint8_t*)0x7fff001fed5c = t570;
    *(uint8_t*)0x7fff001fed5b = t571;
    *(uint8_t*)0x7fff001fed5a = t572;
    *(uint8_t*)0x7fff001fed59 = t573;
    *(uint64_t*)0x7fff001fed58 = v7210;

    // 0x14075ed6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v7223;

    // 0x14075ed7e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t581;
    *(uint8_t*)0x7fff001fed4e = t582;
    *(uint8_t*)0x7fff001fed4d = t583;
    *(uint8_t*)0x7fff001fed4c = t584;
    *(uint8_t*)0x7fff001fed4b = t585;
    *(uint8_t*)0x7fff001fed4a = t586;
    *(uint8_t*)0x7fff001fed49 = t587;
    *(uint64_t*)0x7fff001fed48 = v7238;

    // 0x14075ed8d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t588;
    *(uint8_t*)0x7fff001fed46 = t589;
    *(uint8_t*)0x7fff001fed45 = t590;
    *(uint8_t*)0x7fff001fed44 = t591;
    *(uint8_t*)0x7fff001fed43 = t592;
    *(uint8_t*)0x7fff001fed42 = t593;
    *(uint8_t*)0x7fff001fed41 = t594;
    *(uint64_t*)0x7fff001fed40 = v7251;

    // 0x14075ed9c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v7264;

    // 0x14075eda3: mov qword ptr [r9 + rsi], rbx
    *(uint64_t*)0x7fff001ff0f0 = v7146;

    // 0x14075ee08: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7397;

    // 0x14075ee36: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7457;

    // 0x14075ee64: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7517;

    // 0x14075ee92: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x7c;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x5c;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x88;
    *(uint64_t*)0x7fff001fed68 = v7577;

    // 0x14075eee8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0x4a;
    *(uint8_t*)0x7fff001fed75 = 0x5a;
    *(uint8_t*)0x7fff001fed74 = 0xb8;
    *(uint8_t*)0x7fff001fed73 = 0x76;
    *(uint8_t*)0x7fff001fed72 = 0x3;
    *(uint8_t*)0x7fff001fed71 = 0xc7;
    *(uint64_t*)0x7fff001fed70 = v7677;

    // 0x14075efe8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5a1a95403190f2d;

    // 0x14075f09a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x62;
    *(uint8_t*)0x7fff001fed9e = 0x48;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x64;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0x62;
    *(uint8_t*)0x7fff001fed99 = 0x51;
    *(uint64_t*)0x7fff001fed98 = v8163;

    // 0x14075f0b8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x36;
    *(uint8_t*)0x7fff001feda6 = 0xe7;
    *(uint8_t*)0x7fff001feda5 = 0x2e;
    *(uint8_t*)0x7fff001feda4 = 0x85;
    *(uint8_t*)0x7fff001feda3 = 0x9;
    *(uint8_t*)0x7fff001feda2 = 0x7d;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v8203;

    // 0x14075f0c4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8223;

    // 0x14075f0ef: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7993;

    // 0x14075f12a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x53;
    *(uint8_t*)0x7fff001fedb6 = 0xd8;
    *(uint8_t*)0x7fff001fedb5 = 0x8f;
    *(uint8_t*)0x7fff001fedb4 = 0x20;
    *(uint8_t*)0x7fff001fedb3 = 0x5;
    *(uint8_t*)0x7fff001fedb2 = 0x97;
    *(uint8_t*)0x7fff001fedb1 = 0x16;
    *(uint64_t*)0x7fff001fedb0 = v8344;

    // 0x14075f13f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8368;

    // 0x14075f175: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x59;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0xad;
    *(uint8_t*)0x7fff001fed7c = 0x36;
    *(uint8_t*)0x7fff001fed7b = 0x8c;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v8439;

    // 0x14075f245: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x72;
    *(uint8_t*)0x7fff001fedde = 0x2e;
    *(uint8_t*)0x7fff001feddd = 0xdf;
    *(uint8_t*)0x7fff001feddc = 0xb6;
    *(uint8_t*)0x7fff001feddb = 0x2b;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0x11;
    *(uint64_t*)0x7fff001fedd8 = v6786;

    // 0x14075f24e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x14075f26a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8731;

    // 0x14075f2b6: cmp r10, rax
    *(bytes<0>*)<sym> = t602;

    // 0x14075f2c9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8838;

    // 0x14075f2fc: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8010;

    // 0x14075f310: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xac;
    *(uint8_t*)0x7fff001fedbe = 0x5f;
    *(uint8_t*)0x7fff001fedbd = 0xa9;
    *(uint8_t*)0x7fff001fedbc = 0x80;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0x3c;
    *(uint8_t*)0x7fff001fedb9 = 0x40;
    *(uint64_t*)0x7fff001fedb8 = v8947;

    // 0x14075f371: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v6083;

    // 0x14075f3f8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9231;

    // 0x14075f447: cmp r15, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x14075f47b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9393;

    // 0x14075f4a9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x7c;
    *(uint8_t*)0x7fff001fee26 = 0x3d;
    *(uint8_t*)0x7fff001fee25 = 0x2d;
    *(uint8_t*)0x7fff001fee24 = 0x5c;
    *(uint8_t*)0x7fff001fee23 = 0x64;
    *(uint8_t*)0x7fff001fee22 = 0xa8;
    *(uint8_t*)0x7fff001fee21 = 0xc5;
    *(uint64_t*)0x7fff001fee20 = v9475;

    // 0x14075f4ad: mov eax, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x14075f4b0: and eax, 0x1790b8a
    *(bytes<0>*)<sym> = t605;

    // 0x14075f4b5: add eax, eax
    *(bytes<0>*)<sym> = t606;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    *(bytes<0>*)<sym> = t607;

    // 0x14075f4c5: and ebx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x14075f4c7: neg eax
    *(bytes<0>*)<sym> = t609;

    // 0x14075f4c9: add eax, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x14075f4cc: add eax, 0x11790b8a
    *(bytes<0>*)<sym> = t611;

    // 0x14075f4d1: and eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x14075f4e1: and r9d, 0xdc876db
    *(bytes<0>*)<sym> = t613;

    // 0x14075f4ea: cmp ebx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x14075f4f2: cmp eax, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x14075f4f8: add r11d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x14075f501: lea ebx, [r11 + r15]
    *(bytes<0>*)<sym> = t617;

    // 0x14075f507: and edi, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14075f509: sub ebx, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x14075f50c: sub ebx, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x14075f50f: and esi, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x14075f527: cmp edi, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x14075f52e: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t623;

    // 0x14075f53f: add r9d, r8d
    *(bytes<0>*)<sym> = t624;

    // 0x14075f542: neg r9d
    *(bytes<0>*)<sym> = t625;

    // 0x14075f545: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t626;

    // 0x14075f553: cmp esi, edi
    *(bytes<0>*)<sym> = t627;

    // 0x14075f567: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9790;

    // 0x14075f57d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9807;

    // 0x14075f597: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9826;

    // 0x14075f5b6: movzx eax, cl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x14075f628: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v10029;

    // 0x14075f66c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0x5c;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0xa8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v10078;

    // 0x14075f670: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t630;
    *(uint8_t*)0x7fff001fee4e = t631;
    *(uint8_t*)0x7fff001fee4d = t632;
    *(uint8_t*)0x7fff001fee4c = t633;
    *(uint8_t*)0x7fff001fee4b = t634;
    *(uint8_t*)0x7fff001fee4a = t635;
    *(uint8_t*)0x7fff001fee49 = t636;
    *(uint64_t*)0x7fff001fee48 = v9986;

    // 0x14075f675: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t637;
    *(uint8_t*)0x7fff001fee76 = t638;
    *(uint8_t*)0x7fff001fee75 = t639;
    *(uint8_t*)0x7fff001fee74 = t640;
    *(uint8_t*)0x7fff001fee73 = t641;
    *(uint8_t*)0x7fff001fee72 = t642;
    *(uint8_t*)0x7fff001fee71 = t643;
    *(uint64_t*)0x7fff001fee70 = v10012;

    // 0x14075f6df: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v10201;

    // 0x14075f6f1: mov qword ptr [r12 + 0x50], r8
    *(uint64_t*)0x7fff001fee90 = v10234;

    // 0x14075f708: mov qword ptr [r12 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v10269;

    // 0x14075f728: mov qword ptr [r12 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v10304;

    // 0x14075f748: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v10341;

    // 0x14075f78d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v10417;

    // 0x14075f7d9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10508;

    // 0x14075f7fb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10538;

    // 0x14075f83e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10603;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10756;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v2644;
    *(uint8_t*)0x7fff001ff0e6 = v2645;
    *(uint8_t*)0x7fff001ff0e5 = v2646;
    *(uint8_t*)0x7fff001ff0e4 = v2647;
    *(uint8_t*)0x7fff001ff0e3 = v2648;
    *(uint8_t*)0x7fff001ff0e2 = v2649;
    *(uint8_t*)0x7fff001ff0e1 = v2650;
    *(uint8_t*)0x7fff001ff0e0 = v2651;
    *(uint8_t*)0x7fff001ff0df = v10426;
    *(uint8_t*)0x7fff001ff0de = v10427;
    *(uint8_t*)0x7fff001ff0dd = v10428;
    *(uint8_t*)0x7fff001ff0dc = v10429;
    *(uint8_t*)0x7fff001ff0db = v10430;
    *(uint8_t*)0x7fff001ff0da = v10431;
    *(uint8_t*)0x7fff001ff0d9 = v10432;
    *(uint128_t*)0x7fff001ff0d8 = v10842;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2535;
    *(uint8_t*)0x7fff001ff096 = v2536;
    *(uint8_t*)0x7fff001ff095 = v2537;
    *(uint8_t*)0x7fff001ff094 = v2538;
    *(uint8_t*)0x7fff001ff093 = v2539;
    *(uint8_t*)0x7fff001ff092 = v2540;
    *(uint8_t*)0x7fff001ff091 = v2541;
    *(uint8_t*)0x7fff001ff090 = v2542;
    *(uint8_t*)0x7fff001ff08f = v2524;
    *(uint8_t*)0x7fff001ff08e = v2525;
    *(uint8_t*)0x7fff001ff08d = v2526;
    *(uint8_t*)0x7fff001ff08c = v2527;
    *(uint8_t*)0x7fff001ff08b = v2528;
    *(uint8_t*)0x7fff001ff08a = v2529;
    *(uint8_t*)0x7fff001ff089 = v2530;
    *(uint128_t*)0x7fff001ff088 = v10993;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t653;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2494;
    *(uint8_t*)0x7fff001ff076 = v2495;
    *(uint8_t*)0x7fff001ff075 = v2496;
    *(uint8_t*)0x7fff001ff074 = v2497;
    *(uint8_t*)0x7fff001ff073 = v2498;
    *(uint8_t*)0x7fff001ff072 = v2499;
    *(uint8_t*)0x7fff001ff071 = v2500;
    *(uint8_t*)0x7fff001ff070 = v2501;
    *(uint8_t*)0x7fff001ff06f = v2483;
    *(uint8_t*)0x7fff001ff06e = v2484;
    *(uint8_t*)0x7fff001ff06d = v2485;
    *(uint8_t*)0x7fff001ff06c = v2486;
    *(uint8_t*)0x7fff001ff06b = v2487;
    *(uint8_t*)0x7fff001ff06a = v2488;
    *(uint8_t*)0x7fff001ff069 = v2489;
    *(uint128_t*)0x7fff001ff068 = v11054;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2472;
    *(uint8_t*)0x7fff001ff066 = v2473;
    *(uint8_t*)0x7fff001ff065 = v2474;
    *(uint8_t*)0x7fff001ff064 = v2475;
    *(uint8_t*)0x7fff001ff063 = v2476;
    *(uint8_t*)0x7fff001ff062 = v2477;
    *(uint8_t*)0x7fff001ff061 = v2478;
    *(uint8_t*)0x7fff001ff060 = v2479;
    *(uint8_t*)0x7fff001ff05f = v2461;
    *(uint8_t*)0x7fff001ff05e = v2462;
    *(uint8_t*)0x7fff001ff05d = v2463;
    *(uint8_t*)0x7fff001ff05c = v2464;
    *(uint8_t*)0x7fff001ff05b = v2465;
    *(uint8_t*)0x7fff001ff05a = v2466;
    *(uint8_t*)0x7fff001ff059 = v2467;
    *(uint128_t*)0x7fff001ff058 = v11085;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t655;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2450;
    *(uint8_t*)0x7fff001ff056 = v2451;
    *(uint8_t*)0x7fff001ff055 = v2452;
    *(uint8_t*)0x7fff001ff054 = v2453;
    *(uint8_t*)0x7fff001ff053 = v2454;
    *(uint8_t*)0x7fff001ff052 = v2455;
    *(uint8_t*)0x7fff001ff051 = v2456;
    *(uint8_t*)0x7fff001ff04f = v2431;
    *(uint8_t*)0x7fff001ff04e = v2432;
    *(uint8_t*)0x7fff001ff04d = v2433;
    *(uint8_t*)0x7fff001ff04c = v2434;
    *(uint8_t*)0x7fff001ff04b = v2435;
    *(uint8_t*)0x7fff001ff04a = v2436;
    *(uint8_t*)0x7fff001ff049 = v2437;
    *(uint128_t*)0x7fff001ff048 = v11116;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x3d;
    *(uint128_t*)0x7fff001ff028 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x7f;
    *(uint8_t*)0x7fff001ff014 = 0xff;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x1f;
    *(uint8_t*)0x7fff001ff011 = 0xf0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x2;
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
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t656;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2143;
    *(uint8_t*)0x7fff001fefa6 = v2144;
    *(uint8_t*)0x7fff001fefa5 = v2145;
    *(uint8_t*)0x7fff001fefa4 = v2146;
    *(uint8_t*)0x7fff001fefa3 = v2147;
    *(uint8_t*)0x7fff001fefa2 = v2148;
    *(uint8_t*)0x7fff001fefa1 = v2149;
    *(uint8_t*)0x7fff001fef9f = v10103;
    *(uint8_t*)0x7fff001fef9e = v10104;
    *(uint8_t*)0x7fff001fef9d = v10105;
    *(uint8_t*)0x7fff001fef9c = v10106;
    *(uint8_t*)0x7fff001fef9b = v10107;
    *(uint8_t*)0x7fff001fef9a = v10108;
    *(uint8_t*)0x7fff001fef99 = v10109;
    *(uint128_t*)0x7fff001fef98 = v11447;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t657;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v10092;
    *(uint8_t*)0x7fff001fef76 = v10093;
    *(uint8_t*)0x7fff001fef75 = v10094;
    *(uint8_t*)0x7fff001fef74 = v10095;
    *(uint8_t*)0x7fff001fef73 = v10096;
    *(uint8_t*)0x7fff001fef72 = v10097;
    *(uint8_t*)0x7fff001fef71 = v10098;
    *(uint8_t*)0x7fff001fef6f = v10081;
    *(uint8_t*)0x7fff001fef6e = v10082;
    *(uint8_t*)0x7fff001fef6d = v10083;
    *(uint8_t*)0x7fff001fef6c = v10084;
    *(uint8_t*)0x7fff001fef6b = v10085;
    *(uint8_t*)0x7fff001fef6a = v10086;
    *(uint8_t*)0x7fff001fef69 = v10087;
    *(uint128_t*)0x7fff001fef68 = v11538;

    // 0x141958aa2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef68 = v11593;

    // 0x141958ab3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff10f = 0x5f;
    *(uint8_t*)0x7fff001ff10e = 0x9a;
    *(uint8_t*)0x7fff001ff10d = 0x5a;
    *(uint8_t*)0x7fff001ff10c = 0x19;
    *(uint8_t*)0x7fff001ff10b = 0xe0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x19;
    *(uint64_t*)0x7fff001ff108 = v11614;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fef57 = t658;
    *(uint8_t*)0x7fff001fef56 = t659;
    *(uint8_t*)0x7fff001fef55 = t660;
    *(uint8_t*)0x7fff001fef54 = t661;
    *(uint8_t*)0x7fff001fef53 = t662;
    *(uint8_t*)0x7fff001fef52 = t663;
    *(uint8_t*)0x7fff001fef51 = t664;
    *(uint64_t*)0x7fff001fef50 = v10752;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6bd4f7b81259ea7;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef4f = 0x1;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6bd4f7b81259ea8;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v11710;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb1752dbf7fd3c429;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef4d = 0x1;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb1752dbf7fd3c42a;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fef30 = v11846;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x9b2cac9299bd9954;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x40;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x3d;
    *(uint64_t*)0x7fff001fee68 = v11996;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fef40 = v11882;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fef38 = v12054;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v12326;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd50f5b678116fa26;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v12731;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef4e = 0x1;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12763;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fee7f = 0x40;
    *(uint8_t*)0x7fff001fee7e = 0x16;
    *(uint8_t*)0x7fff001fee7d = 0xb9;
    *(uint8_t*)0x7fff001fee7c = 0x5a;
    *(uint8_t*)0x7fff001fee7b = 0xd3;
    *(uint8_t*)0x7fff001fee7a = 0x5c;
    *(uint8_t*)0x7fff001fee79 = 0x67;
    *(uint64_t*)0x7fff001fee78 = v12834;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xef;
    *(uint64_t*)0x7fff001fef08 = v11570;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee97 = 0xe2;
    *(uint8_t*)0x7fff001fee96 = 0x90;
    *(uint8_t*)0x7fff001fee95 = 0x2d;
    *(uint8_t*)0x7fff001fee94 = 0xcc;
    *(uint8_t*)0x7fff001fee93 = 0x75;
    *(uint8_t*)0x7fff001fee92 = 0x74;
    *(uint8_t*)0x7fff001fee91 = 0x30;
    *(uint64_t*)0x7fff001fee90 = v13058;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fee9f = 0x32;
    *(uint8_t*)0x7fff001fee9e = 0x3d;
    *(uint8_t*)0x7fff001fee9d = 0xb4;
    *(uint8_t*)0x7fff001fee9c = 0x9;
    *(uint8_t*)0x7fff001fee9b = 0x36;
    *(uint8_t*)0x7fff001fee9a = 0x78;
    *(uint8_t*)0x7fff001fee99 = 0xc8;
    *(uint64_t*)0x7fff001fee98 = v13098;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v13135;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001feeb7 = 0x72;
    *(uint8_t*)0x7fff001feeb6 = 0xc9;
    *(uint8_t*)0x7fff001feeb5 = 0xba;
    *(uint8_t*)0x7fff001feeb4 = 0xa6;
    *(uint8_t*)0x7fff001feeb3 = 0x23;
    *(uint8_t*)0x7fff001feeb2 = 0x54;
    *(uint8_t*)0x7fff001feeb1 = 0x22;
    *(uint64_t*)0x7fff001feeb0 = v13230;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13254;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fee8f = 0x37;
    *(uint8_t*)0x7fff001fee8e = 0xdf;
    *(uint8_t*)0x7fff001fee8d = 0x81;
    *(uint8_t*)0x7fff001fee8c = 0x47;
    *(uint8_t*)0x7fff001fee8b = 0x42;
    *(uint8_t*)0x7fff001fee8a = 0xd0;
    *(uint8_t*)0x7fff001fee89 = 0xfa;
    *(uint64_t*)0x7fff001fee88 = v13323;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001feecf = 0x5f;
    *(uint8_t*)0x7fff001feece = 0x9a;
    *(uint8_t*)0x7fff001feecd = 0x5a;
    *(uint8_t*)0x7fff001feecc = 0x19;
    *(uint8_t*)0x7fff001feecb = 0xe0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x19;
    *(uint64_t*)0x7fff001feec8 = v11675;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v13685;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v13758;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001feea7 = 0x38;
    *(uint8_t*)0x7fff001feea6 = 0x68;
    *(uint8_t*)0x7fff001feea5 = 0x17;
    *(uint8_t*)0x7fff001feea4 = 0xea;
    *(uint8_t*)0x7fff001feea3 = 0xeb;
    *(uint8_t*)0x7fff001feea2 = 0xbb;
    *(uint8_t*)0x7fff001feea1 = 0xf8;
    *(uint64_t*)0x7fff001feea0 = v13787;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feeaf = 0x28;
    *(uint8_t*)0x7fff001feeae = 0x56;
    *(uint8_t*)0x7fff001feead = 0x59;
    *(uint8_t*)0x7fff001feeac = 0xfa;
    *(uint8_t*)0x7fff001feeab = 0xbb;
    *(uint8_t*)0x7fff001feeaa = 0x1d;
    *(uint8_t*)0x7fff001feea9 = 0x9d;
    *(uint64_t*)0x7fff001feea8 = v13851;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feef7 = 0xde;
    *(uint8_t*)0x7fff001feef6 = 0x89;
    *(uint8_t*)0x7fff001feef5 = 0x7e;
    *(uint8_t*)0x7fff001feef4 = 0xb3;
    *(uint8_t*)0x7fff001feef3 = 0x3b;
    *(uint8_t*)0x7fff001feef2 = 0xd2;
    *(uint8_t*)0x7fff001feef1 = 0x1;
    *(uint64_t*)0x7fff001feef0 = v13894;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001feedf = t665;
    *(uint8_t*)0x7fff001feede = t666;
    *(uint8_t*)0x7fff001feedd = t667;
    *(uint8_t*)0x7fff001feedc = t668;
    *(uint8_t*)0x7fff001feedb = t669;
    *(uint8_t*)0x7fff001feeda = t670;
    *(uint8_t*)0x7fff001feed9 = t671;
    *(uint64_t*)0x7fff001feed8 = v14030;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14043;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fef47 = t672;
    *(uint8_t*)0x7fff001fef46 = t673;
    *(uint8_t*)0x7fff001fef45 = t674;
    *(uint8_t*)0x7fff001fef44 = t675;
    *(uint8_t*)0x7fff001fef43 = t676;
    *(uint8_t*)0x7fff001fef42 = t677;
    *(uint8_t*)0x7fff001fef41 = t678;
    *(uint64_t*)0x7fff001fef40 = v14056;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feeff = t679;
    *(uint8_t*)0x7fff001feefe = t680;
    *(uint8_t*)0x7fff001feefd = t681;
    *(uint8_t*)0x7fff001feefc = t682;
    *(uint8_t*)0x7fff001feefb = t683;
    *(uint8_t*)0x7fff001feefa = t684;
    *(uint8_t*)0x7fff001feef9 = t685;
    *(uint64_t*)0x7fff001feef8 = v14069;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001feebf = t686;
    *(uint8_t*)0x7fff001feebe = t687;
    *(uint8_t*)0x7fff001feebd = t688;
    *(uint8_t*)0x7fff001feebc = t689;
    *(uint8_t*)0x7fff001feebb = t690;
    *(uint8_t*)0x7fff001feeba = t691;
    *(uint8_t*)0x7fff001feeb9 = t692;
    *(uint64_t*)0x7fff001feeb8 = v14082;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v14095;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fee67 = 0x1d;
    *(uint8_t*)0x7fff001fee66 = 0x50;
    *(uint8_t*)0x7fff001fee65 = 0xee;
    *(uint8_t*)0x7fff001fee64 = 0x7a;
    *(uint8_t*)0x7fff001fee63 = 0x27;
    *(uint8_t*)0x7fff001fee62 = 0x95;
    *(uint8_t*)0x7fff001fee61 = 0x2a;
    *(uint64_t*)0x7fff001fee60 = v14110;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x344918;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13995;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x39abaf;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14371;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14409;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v14713;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fef6f = 0xde;
    *(uint8_t*)0x7fff001fef6e = 0x89;
    *(uint8_t*)0x7fff001fef6d = 0x7e;
    *(uint8_t*)0x7fff001fef6c = 0xb3;
    *(uint8_t*)0x7fff001fef6b = 0x3b;
    *(uint8_t*)0x7fff001fef6a = 0xd2;
    *(uint8_t*)0x7fff001fef69 = 0x1;
    *(uint64_t*)0x7fff001fef68 = v14903;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fef77 = t700;
    *(uint8_t*)0x7fff001fef76 = t701;
    *(uint8_t*)0x7fff001fef75 = t702;
    *(uint8_t*)0x7fff001fef74 = t703;
    *(uint8_t*)0x7fff001fef73 = t704;
    *(uint8_t*)0x7fff001fef72 = t705;
    *(uint8_t*)0x7fff001fef71 = t706;
    *(uint64_t*)0x7fff001fef70 = v14542;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v14631;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14834;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001ff057 = t714;
    *(uint8_t*)0x7fff001ff056 = t715;
    *(uint8_t*)0x7fff001ff055 = t716;
    *(uint8_t*)0x7fff001ff054 = t717;
    *(uint8_t*)0x7fff001ff053 = t718;
    *(uint8_t*)0x7fff001ff052 = t719;
    *(uint8_t*)0x7fff001ff051 = t720;
    *(uint64_t*)0x7fff001ff050 = v14949;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v15056;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff0df = t721;
    *(uint8_t*)0x7fff001ff0de = t722;
    *(uint8_t*)0x7fff001ff0dd = t723;
    *(uint8_t*)0x7fff001ff0dc = t724;
    *(uint8_t*)0x7fff001ff0db = t725;
    *(uint8_t*)0x7fff001ff0da = t726;
    *(uint8_t*)0x7fff001ff0d9 = t727;
    *(uint64_t*)0x7fff001ff0d8 = v15195;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff107 = 0x13;
    *(uint8_t*)0x7fff001ff106 = 0x23;
    *(uint8_t*)0x7fff001ff105 = 0xe9;
    *(uint8_t*)0x7fff001ff104 = 0x1;
    *(uint8_t*)0x7fff001ff103 = 0x33;
    *(uint8_t*)0x7fff001ff102 = 0x52;
    *(uint8_t*)0x7fff001ff101 = 0x23;
    *(uint64_t*)0x7fff001ff100 = v15302;

    // 0x1403bfbac: call 0x14038d18e
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x40;
    *(uint8_t*)0x7fff001fef62 = 0x3b;
    *(uint8_t*)0x7fff001fef61 = 0xfb;
    *(uint64_t*)0x7fff001fef60 = 0x1403bfbb1;
```
