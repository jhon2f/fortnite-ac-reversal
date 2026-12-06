# Devirtualized pseudocode — chain driver_1403b2bf0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b2bf0` |
| seed | `0xb4b4aa8b74d83c3` |
| insns_emulated | `4000` |
| expected_insns | `1367` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb101` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1282 |
| raw mem_writes | 6487 |
| stmts after lifting | 7769 |
| constant-only writes before fold | 6707 |
| constant-only writes after fold  | 6707 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 5930 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff078
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb103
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
   t30 = (v5024 ^ v5011)
   t31 = (v5026 * v5011)
   t32 = (v5037 >> 0x3c)
   t33 = (v5046 >> 0x20)
   t34 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t35 = (v5055 ^ v5033)
   t36 = (v5062 * v5011)
   t37 = (v5069 ^ v4826)
   t38 = concat(0x0, ((v5095 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t40 = (v5138 ^ v5136)
   t41 = (v5140 * v5136)
   t42 = (v5151 >> 0x3c)
   t43 = (v5160 >> 0x20)
   t44 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t45 = (v5169 ^ v5147)
   t46 = (v5176 * v5136)
   t47 = (v5183 ^ v4826)
   t48 = (v5223 + v5215)
   t49 = concat(extract<63:8>(v4770), 0x0)
   t50 = (v5647 ^ v5645)
   t51 = (v5649 * v5645)
   t52 = (v5660 >> 0x3c)
   t53 = (v5669 >> 0x20)
   t54 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
   t55 = (v5678 ^ v5656)
   t56 = (v5695 * v5645)
   t57 = (v5708 ^ v5706)
   t58 = (v5710 * v5706)
   t59 = (v5721 >> 0x3c)
   t60 = (v5730 >> 0x20)
   t61 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
   t62 = (v5739 ^ v5717)
   t63 = (v5746 * v5706)
   t64 = (v5702 ^ v5753)
   t65 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
   t66 = (v5868 ^ v5866)
   t67 = (v5870 * v5866)
   t68 = (v5881 >> 0x3c)
   t69 = (v5890 >> 0x20)
   t70 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
   t71 = (v5899 ^ v5877)
   t72 = (v5906 * v5866)
   t73 = (v5913 ^ v5753)
   t74 = concat(0x1b680a03a052da, ((v5932 == 1) ? 0x1 : 0x0))
   t75 = (v5942 ^ v5940)
   t76 = (v5944 * v5940)
   t77 = (v5955 >> 0x3c)
   t78 = (v5964 >> 0x20)
   t79 = (v5966 >> (zext<64>(extract<7:0>(v5957)) & 0x3f))
   t80 = (v5973 ^ v5951)
   t81 = (v5980 * v5940)
   t82 = (v5987 ^ v5753)
   t83 = concat(extract<63:8>(v5991), ((v6006 == 1) ? 0x1 : 0x0))
   t84 = (v5643 ^ v6014)
   t85 = (v6016 * v6014)
   t86 = (v6027 >> 0x3c)
   t87 = (v6036 >> 0x20)
   t88 = (v6038 >> (zext<64>(extract<7:0>(v6029)) & 0x3f))
   t89 = (v6045 ^ v6023)
   t90 = (v6052 * v6014)
   t91 = (v6059 ^ v5753)
   t92 = (v6115 + v6107)
   t93 = concat(0x1b680a03a052da, (((v5932 == 1) ? 0x1 : 0x0) & ((v5858 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x1b680a03a052da, ((((v5932 == 1) ? 0x1 : 0x0) & ((v5858 == 1) ? 0x1 : 0x0)) & ((v6006 == 1) ? 0x1 : 0x0)))
   t95 = zext<?>(v6179)
   t96 = (v6257 >> 0x10)
   t97 = (v6261 + v6307)
   t98 = (v6327 + v6259)
   t99 = (v6343 + v6293)
  t100 = (v6359 * v6259)
  t101 = (v6361 + v6307)
  t102 = (v6386 * v6365)
  t103 = (v6388 + v6307)
  t104 = (v6400 - v6268)
  t105 = (v6297 + v6402)
  t106 = zext<?>(v6645)
  t107 = zext<?>(v6648)
  t108 = zext<?>(v6658)
  t109 = zext<?>(v6661)
  t110 = zext<?>(v6669)
  t111 = zext<?>(v6678)
  t112 = zext<?>(v6687)
  t113 = zext<?>(v6695)
  t114 = zext<?>(v6704)
  t115 = zext<?>(v6707)
  t116 = zext<?>(v6716)
  t117 = (v6724 >> 0x15)
  t118 = zext<?>(v6733)
  t119 = zext<?>(v6736)
  t120 = (v6744 >> 0x14)
  t121 = zext<?>(v6753)
  t122 = concat(0x0, (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6786)
  t124 = zext<?>(v6797)
  t125 = zext<?>(v6806)
  t126 = (v6807 << 0x15)
  t127 = (v6717 | v6817)
  t128 = zext<?>(v6831)
  t129 = (v6839 >> 0x2a)
  t130 = zext<?>(v6848)
  t131 = zext<?>(v6851)
  t132 = (v6866 >> 0x29)
  t133 = zext<?>(v6875)
  t134 = zext<?>(v6883)
  t135 = concat(0x0, (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6908)
  t137 = zext<?>(v6916)
  t138 = concat(0x0, ((v6937 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6941)
  t140 = zext<?>(v6944)
  t141 = zext<?>(v6952)
  t142 = zext<?>(v7000)
  t143 = zext<?>(v7094)
  t144 = zext<?>(v7114)
  t145 = zext<?>(v7123)
  t146 = (v7124 << 0x2a)
  t147 = (v6824 & v7141)
  t148 = (v7143 | v7134)
  t149 = (v7157 >> 0x3e)
  t150 = (v7166 >> 0x3f)
  t151 = zext<?>(v7175)
  t152 = zext<?>(v7183)
  t153 = zext<?>(v7191)
  t154 = concat(extract<63:8>(v7159), (((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v7159), ((((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7175)))
  t156 = concat(extract<63:8>(v7176), (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0)))
  t158 = concat(0x0, ((((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0) | (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0))))
  t159 = zext<?>(v7240)
  t160 = zext<?>(v7249)
  t161 = concat(extract<63:8>(v6876), ((v7263 == 1) ? 0x1 : 0x0))
  t162 = concat(extract<63:8>(v6876), (((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0) | (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0)))))
  t163 = concat(extract<63:8>(v6876), ((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0) | (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0)))) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0)))
  t164 = concat(extract<63:8>(v6876), (((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0) | (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0)))) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7175))))
  t165 = zext<?>(v7289)
  t166 = (v7290 << 0x3f)
  t167 = ((extract<0:0>((v7150 >> 0x3f)) == 0) ? v7150 : (v7150 & (v7150 - 0x8000000000000000)))
  t168 = (v7300 + v7314)
  t169 = (v7316 + v7292)
  t170 = (v7304 + v6641)
  t171 = (v7344 + v7312)
  t172 = (v7360 * v6641)
  t173 = (v7001 + v7314)
  t174 = (v7362 + v7314)
  t175 = zext<?>(v7559)
  t176 = zext<?>(v7564)
  t177 = zext<?>(v7572)
  t178 = zext<?>(v7577)
  t179 = zext<?>(v7635)
  t180 = zext<?>(v7640)
  t181 = zext<?>(v7648)
  t182 = zext<?>(v7656)
  t183 = (v7666 >> 0x15)
  t184 = (v7675 >> 0x15)
  t185 = zext<?>(v7684)
  t186 = zext<?>(v7687)
  t187 = zext<?>(v7695)
  t188 = zext<?>(v7698)
  t189 = concat(0x0, (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v7732) & ~(v7736)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7747)
  t192 = zext<?>(v7756)
  t193 = zext<?>(v7761)
  t194 = zext<?>(v7770)
  t195 = (v7771 << 0x15)
  t196 = (v7657 | v7781)
  t197 = zext<?>(v7795)
  t198 = zext<?>(v7803)
  t199 = (v7562 >> 0x2a)
  t200 = (v7557 >> 0x2a)
  t201 = zext<?>(v7825)
  t202 = zext<?>(v7828)
  t203 = zext<?>(v7843)
  t204 = zext<?>(v7846)
  t205 = concat(0x0, (((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7878)
  t207 = concat(0x0, ((v7899 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7903)
  t209 = zext<?>(v7906)
  t210 = zext<?>(v7914)
  t211 = concat(0x0, (((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7956)
  t213 = zext<?>(v7959)
  t214 = zext<?>(v7968)
  t215 = concat(0x0, ((v7989 == 1) ? 0x1 : 0x0))
  t216 = (v7788 & v7993)
  t217 = zext<?>(v8002)
  t218 = zext<?>(v8005)
  t219 = zext<?>(v8013)
  t220 = zext<?>(v8021)
  t221 = zext<?>(v8032)
  t222 = zext<?>(v8040)
  t223 = zext<?>(v8049)
  t224 = zext<?>(v8058)
  t225 = (v8050 << 0x2a)
  t226 = (v7995 | v8066)
  t227 = (v8080 >> 0x3f)
  t228 = (v8089 >> 0x3f)
  t229 = zext<?>(v8098)
  t230 = concat(extract<63:8>(v8099), (extract<7:0>(v8091) ^ extract<7:0>(v8082)))
  t231 = concat(extract<63:8>(v8091), (extract<7:0>(v8091) | extract<7:0>(v8082)))
  t232 = concat(extract<63:8>(v8091), ((extract<7:0>(v8091) | extract<7:0>(v8082)) ^ (extract<7:0>(v8091) ^ extract<7:0>(v8082))))
  t233 = concat(extract<63:8>(v8091), (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v7899 == 1) ? 0x1 : 0x0) & v7875))
  t235 = concat(0x0, ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875)))
  t236 = zext<?>(v8148)
  t237 = concat(extract<63:8>(v8082), ((v8162 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v8082), (((v8162 == 1) ? 0x1 : 0x0) & ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875))))
  t239 = concat(extract<63:8>(v8082), ((((v8162 == 1) ? 0x1 : 0x0) & ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0)))
  t240 = concat(extract<63:8>(v8082), (((((v8162 == 1) ? 0x1 : 0x0) & ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8091) | extract<7:0>(v8082)) ^ (extract<7:0>(v8091) ^ extract<7:0>(v8082)))))
  t241 = concat(0x7fff001ff0, (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v7989 == 1) ? 0x1 : 0x0) & v7744))
  t243 = concat(0x0, ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) | (((v7989 == 1) ? 0x1 : 0x0) & v7744)))
  t244 = zext<?>(v8265)
  t245 = zext<?>(v8274)
  t246 = concat(extract<63:8>(v8149), ((v8288 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v8149), (((v8288 == 1) ? 0x1 : 0x0) & ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) | (((v7989 == 1) ? 0x1 : 0x0) & v7744))))
  t248 = concat(extract<63:8>(v8149), ((((v8288 == 1) ? 0x1 : 0x0) & ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) | (((v7989 == 1) ? 0x1 : 0x0) & v7744))) | (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v8149), (((((v8288 == 1) ? 0x1 : 0x0) & ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) | (((v7989 == 1) ? 0x1 : 0x0) & v7744))) | (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0)) ^ (((((v8162 == 1) ? 0x1 : 0x0) & ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8091) | extract<7:0>(v8082)) ^ (extract<7:0>(v8091) ^ extract<7:0>(v8082))))))
  t250 = zext<?>(v8314)
  t251 = (v8315 << 0x3f)
  t252 = ((extract<0:0>((v8073 >> 0x3f)) == 0) ? v8073 : (v8073 & (v8073 - 0x8000000000000000)))
  t253 = (v8325 - v8327)
  t254 = (v8329 + v8337)
  t255 = (v8339 + v8317)
  t256 = (v8369 - v8361)
  t257 = (v8371 + v8337)
  t258 = (v8844 + v8812)
  t259 = (v9015 | v9008)
  t260 = (v9024 | v9017)
  t261 = (v9033 | v9026)
  t262 = concat(0x0, ((v6006 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v6006 == 1) ? 0x1 : 0x0) & ((v5932 == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((v6006 == 1) ? 0x1 : 0x0) & ((v5932 == 1) ? 0x1 : 0x0)) & ((v5858 == 1) ? 0x1 : 0x0)))
  t265 = zext<?>(v9287)
  t266 = (v8808 + v9420)
  t267 = (v9422 + v9412)
  t268 = (v9540 * v9420)
  t269 = (v9546 * v9420)
  t270 = (v9542 + v9532)
  t271 = (v9548 + v9532)
  t272 = (v9719 + v9717)
  t273 = (v9723 - v9721)
  t274 = (v9745 - v9737)
  t275 = (v9755 - v9737)
  t276 = (v9777 + v9769)
  t277 = (v9803 + v9795)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<63:56>(v4770)
  t363 = extract<55:48>(v4770)
  t364 = extract<47:40>(v4770)
  t365 = extract<39:32>(v4770)
  t366 = extract<31:24>(v4770)
  t367 = extract<23:16>(v4770)
  t368 = extract<15:8>(v4770)
  t369 = (v5073 - v5080)
  t370 = extract<63:56>(v5187)
  t371 = extract<55:48>(v5187)
  t372 = extract<47:40>(v5187)
  t373 = extract<39:32>(v5187)
  t374 = extract<31:24>(v5187)
  t375 = extract<23:16>(v5187)
  t376 = extract<15:8>(v5187)
  t377 = (v5843 - v5850)
  t378 = ((v5858 == 1) ? 0x1 : 0x0)
  t379 = (v5917 - v5924)
  t380 = ((v5932 == 1) ? 0x1 : 0x0)
  t381 = (v5991 - v5998)
  t382 = ((v6006 == 1) ? 0x1 : 0x0)
  t383 = extract<63:56>(v6063)
  t384 = extract<55:48>(v6063)
  t385 = extract<47:40>(v6063)
  t386 = extract<39:32>(v6063)
  t387 = extract<31:24>(v6063)
  t388 = extract<23:16>(v6063)
  t389 = extract<15:8>(v6063)
  t390 = ((((v5932 == 1) ? 0x1 : 0x0) & ((v5858 == 1) ? 0x1 : 0x0)) & ((v6006 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v6178)
  t392 = extract<63:56>(v6259)
  t393 = extract<55:48>(v6259)
  t394 = extract<47:40>(v6259)
  t395 = extract<39:32>(v6259)
  t396 = extract<31:24>(v6259)
  t397 = extract<23:16>(v6259)
  t398 = extract<15:8>(v6259)
  t399 = extract<63:56>(v6402)
  t400 = extract<55:48>(v6402)
  t401 = extract<47:40>(v6402)
  t402 = extract<39:32>(v6402)
  t403 = extract<31:24>(v6402)
  t404 = extract<23:16>(v6402)
  t405 = extract<15:8>(v6402)
  t406 = extract<31:0>(v6641)
  t407 = (v6645 & 0x1fffff)
  t408 = (v6658 & 0xf5e36)
  t409 = (v6661 + v6661)
  t410 = (0xf5e36 + extract<31:0>(v6641))
  t411 = (v6678 & 0x1fffff)
  t412 = -(v6669)
  t413 = extract<31:0>((v6641 + v6696))
  t414 = (v6704 + 0xf5e36)
  t415 = (v6707 & 0x1fffff)
  t416 = extract<31:0>(v6726)
  t417 = (v6733 & 0x1fffff)
  t418 = (extract<31:0>(v6746) & 0x10d614)
  t419 = (v6716 - v6687)
  t420 = (v6687 - v6648)
  t421 = ((extract<31:0>(v6726) + 0x186b0a) + zext<?>(v6780))
  t422 = (v6786 - v6753)
  t423 = (v6797 - extract<31:0>(v6776))
  t424 = (v6806 & 0x1fffff)
  t425 = extract<31:0>(v6841)
  t426 = (v6848 & 0x1fffff)
  t427 = extract<31:24>(v6851)
  t428 = extract<23:16>(v6851)
  t429 = extract<15:8>(v6851)
  t430 = extract<7:0>(v6851)
  t431 = (extract<31:0>(v6868) & 0x17c715)
  t432 = (v6786 & 0x1fffff)
  t433 = (v6831 - v6883)
  t434 = (v6753 | extract<31:0>(v6776))
  t435 = -(v6908)
  t436 = (v6916 & 0x1fffff)
  t437 = extract<31:0>(v6939)
  t438 = (v6941 & extract<31:0>(v6776))
  t439 = (v6944 | extract<31:0>(v6906))
  t440 = (v6883 - v6736)
  t441 = extract<63:56>(v6974)
  t442 = extract<55:48>(v6974)
  t443 = extract<47:40>(v6974)
  t444 = extract<39:32>(v6974)
  t445 = extract<31:24>(v6974)
  t446 = extract<23:16>(v6974)
  t447 = extract<15:8>(v6974)
  t448 = extract<63:56>(v6987)
  t449 = extract<55:48>(v6987)
  t450 = extract<47:40>(v6987)
  t451 = extract<39:32>(v6987)
  t452 = extract<31:24>(v6987)
  t453 = extract<23:16>(v6987)
  t454 = extract<15:8>(v6987)
  t455 = extract<31:0>(v2059)
  t456 = ((extract<31:0>(v6841) + 0x1be38a) + zext<?>(v6962))
  t457 = (v7094 - v6875)
  t458 = (v7114 - v6952)
  t459 = (extract<31:0>(v7168) ^ extract<31:0>(v7159))
  t460 = (v7123 & 0x1fffff)
  t461 = (v7094 & 0x1fffff)
  t462 = (v6851 - v7191)
  t463 = (v7183 - v7191)
  t464 = (v6952 + v6875)
  t465 = -(v7240)
  t466 = (v7249 & 0x1fffff)
  t467 = (((((v7263 == 1) ? 0x1 : 0x0) & ((((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0) | (((v6937 == 1) ? 0x1 : 0x0) & (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0)))) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7201) & ~(v7205)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7175)))
  t468 = zext<?>(v7288)
  t469 = extract<31:0>(v7557)
  t470 = (v7559 | extract<31:0>(v7562))
  t471 = extract<31:0>((v7557 + v7562))
  t472 = (v7572 - v7564)
  t473 = (v7635 & 0x1fffff)
  t474 = (v7572 & 0x1fffff)
  t475 = (v7577 & 0x1fffff)
  t476 = extract<31:0>(v7677)
  t477 = (v7684 & 0x1fffff)
  t478 = extract<31:0>((v7677 + v7668))
  t479 = (extract<31:0>(v7677) | extract<31:0>(v7668))
  t480 = (v7640 - v7648)
  t481 = (v7656 - v7648)
  t482 = extract<31:0>(v7738)
  t483 = (v7695 + extract<31:0>(v7721))
  t484 = extract<31:0>(v7721)
  t485 = (v7747 - v7698)
  t486 = (v7761 - extract<31:0>(v7738))
  t487 = (v7747 & 0x1fffff)
  t488 = (v7770 & 0x1fffff)
  t489 = extract<31:0>(v7818)
  t490 = (v7825 & 0x1fffff)
  t491 = extract<31:24>(v7828)
  t492 = extract<23:16>(v7828)
  t493 = extract<15:8>(v7828)
  t494 = extract<7:0>(v7828)
  t495 = extract<31:0>((v7818 + v7811))
  t496 = (extract<31:0>(v7818) | extract<31:0>(v7811))
  t497 = (v7687 - v7795)
  t498 = (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0)
  t499 = (extract<31:0>(v7668) + v7756)
  t500 = (v7878 & 0x1fffff)
  t501 = extract<31:0>(v7901)
  t502 = (v7903 & v7756)
  t503 = (v7906 | extract<31:0>(v7869))
  t504 = (v7803 - v7795)
  t505 = (v7698 + v7956)
  t506 = -(v7959)
  t507 = (v7968 & 0x1fffff)
  t508 = extract<31:0>(v7991)
  t509 = (v8002 & v7956)
  t510 = (v8005 | extract<31:0>(v7937))
  t511 = (v7843 + v7914)
  t512 = (v8021 & 0x1fffff)
  t513 = (v8021 - v7846)
  t514 = (v8040 - v8013)
  t515 = (0x1fffff & v8049)
  t516 = extract<31:0>(v8091)
  t517 = (v7828 - v8032)
  t518 = (v7914 + extract<31:0>(v7811))
  t519 = (v8148 & 0x1fffff)
  t520 = (v8058 - v8032)
  t521 = (v8013 + v7846)
  t522 = -(v8265)
  t523 = (v8274 & 0x1fffff)
  t524 = (((((v8288 == 1) ? 0x1 : 0x0) & ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) | (((v7989 == 1) ? 0x1 : 0x0) & v7744))) | (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0)) ^ (((((v8162 == 1) ? 0x1 : 0x0) & ((((~(v7863) & ~(v7867)) == 1) ? 0x1 : 0x0) | (((v7899 == 1) ? 0x1 : 0x0) & v7875))) | (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v8091) | extract<7:0>(v8082)) ^ (extract<7:0>(v8091) ^ extract<7:0>(v8082)))))
  t525 = zext<?>(v8313)
  t526 = ((((v6006 == 1) ? 0x1 : 0x0) & ((v5932 == 1) ? 0x1 : 0x0)) & ((v5858 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v9286)
  t528 = extract<63:56>(v9817)
  t529 = extract<55:48>(v9817)
  t530 = extract<47:40>(v9817)
  t531 = extract<39:32>(v9817)
  t532 = extract<31:24>(v9817)
  t533 = extract<23:16>(v9817)
  t534 = extract<15:8>(v9817)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a00a3e: mov rax, qword ptr [r12]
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

    // 0x1411462ac: add rdi, rax
    rdi = v3120;

    // 0x1411462e4: sub rax, rcx
    rax = v3307;

    // 0x1411462f7: add rdi, rcx
    rdi = v3333;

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

    // 0x141146481: add rax, rsi
    rax = v3822;

    // 0x1411464b3: mov r10, rax
    r10 = v3846;

    // 0x1411464ba: mov rsi, rax
    rsi = v3846;

    // 0x141146500: mov r14, rax
    r14 = v3846;

    // 0x141146581: sub rax, r8
    rax = v4248;

    // 0x14114658e: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x141146598: sub rcx, r8
    rcx = v4286;

    // 0x14114659b: lea rdx, [r8 + rdi]
    rdx = v3736;

    // 0x1411465a7: add rdx, rax
    rdx = v4302;

    // 0x1411465aa: sub rcx, rax
    rcx = v4294;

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

    // 0x141146814: mov r8, r14
    r8 = v4770;

    // 0x141146817: xor r8, rdi
    r8 = t30;

    // 0x14114681a: imul r8, rdi
    r8 = t31;

    // 0x14114681e: mov rcx, r8
    rcx = v5033;

    // 0x141146821: shr rcx, 0x3c
    rcx = t32;

    // 0x141146825: mov r9, r8
    r9 = v5033;

    // 0x141146828: shr r9, 0x20
    r9 = t33;

    // 0x14114682c: shr r9, cl
    r9 = t34;

    // 0x14114682f: xor r9, r8
    r9 = t35;

    // 0x141146832: imul r9, rdi
    r9 = t36;

    // 0x141146836: xor r9, rsi
    r9 = t37;

    // 0x141146848: setne dil
    rdi = t38;

    // 0x141146858: sete dil
    rdi = t39;

    // 0x141146861: mov r10, rdi
    r10 = v5116;

    // 0x141146872: mov r8, r14
    r8 = v4770;

    // 0x141146875: xor r8, rdi
    r8 = t40;

    // 0x141146878: imul r8, rdi
    r8 = t41;

    // 0x14114687c: mov rcx, r8
    rcx = v5147;

    // 0x14114687f: shr rcx, 0x3c
    rcx = t42;

    // 0x141146883: mov r9, r8
    r9 = v5147;

    // 0x141146886: shr r9, 0x20
    r9 = t43;

    // 0x14114688a: shr r9, cl
    r9 = t44;

    // 0x14114688d: xor r9, r8
    r9 = t45;

    // 0x141146890: imul r9, rdi
    r9 = t46;

    // 0x141146894: xor r9, rsi
    r9 = t47;

    // 0x14114689e: add rdx, rax
    rdx = v4830;

    // 0x1411468a1: mov rcx, r9
    rcx = v5187;

    // 0x1411468a4: sub rcx, rdx
    rcx = v5213;

    // 0x1411468b1: add rax, rcx
    rax = t48;

    // 0x1411468c2: mov r9, rsi
    r9 = v5233;

    // 0x1411468cc: mov rcx, r9
    rcx = v5246;

    // 0x1411468d3: mov rdi, r9
    rdi = v5246;

    // 0x1411468e1: add rax, rdx
    rax = v5205;

    // 0x1411468f5: mov r8, rsi
    r8 = v5233;

    // 0x1411468ff: mov rcx, r8
    rcx = v5309;

    // 0x141146906: mov r9, r8
    r9 = v5309;

    // 0x141146917: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3235;

    // 0x14114692d: sub rdx, rax
    rdx = v5360;

    // 0x14114694b: sete r14b
    r14 = t49;

    // 0x14114695d: mov r9, rsi
    r9 = v5233;

    // 0x141146967: mov rcx, r9
    rcx = v5421;

    // 0x14114696e: mov r10, r9
    r10 = v5421;

    // 0x1411469a1: mov r9, rsi
    r9 = v5233;

    // 0x1411469ab: mov rcx, r9
    rcx = v5495;

    // 0x1411469b2: mov r10, r9
    r10 = v5495;

    // 0x1411469ec: mov rcx, rsi
    rcx = v5567;

    // 0x1411469f3: mov r9, rsi
    r9 = v5567;

    // 0x141146a0e: mov r8, r9
    r8 = v5607;

    // 0x141146a11: sub r8, rax
    r8 = v5625;

    // 0x141146a14: sub r8, rdx
    r8 = v5627;

    // 0x141146a17: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141146a28: mov r10, rsi
    r10 = v5643;

    // 0x141146a2b: xor r10, r9
    r10 = t50;

    // 0x141146a2e: imul r10, r9
    r10 = t51;

    // 0x141146a32: mov rcx, r10
    rcx = v5656;

    // 0x141146a35: shr rcx, 0x3c
    rcx = t52;

    // 0x141146a39: mov r11, r10
    r11 = v5656;

    // 0x141146a3c: shr r11, 0x20
    r11 = t53;

    // 0x141146a40: shr r11, cl
    r11 = t54;

    // 0x141146a50: xor r11, r10
    r11 = t55;

    // 0x141146a53: imul r11, r9
    r11 = t56;

    // 0x141146a61: mov r10, rsi
    r10 = v5643;

    // 0x141146a64: xor r10, r8
    r10 = t57;

    // 0x141146a67: imul r10, r8
    r10 = t58;

    // 0x141146a6b: mov rcx, r10
    rcx = v5717;

    // 0x141146a6e: shr rcx, 0x3c
    rcx = t59;

    // 0x141146a72: mov r9, r10
    r9 = v5717;

    // 0x141146a75: shr r9, 0x20
    r9 = t60;

    // 0x141146a79: shr r9, cl
    r9 = t61;

    // 0x141146a7c: xor r9, r10
    r9 = t62;

    // 0x141146a7f: imul r9, r8
    r9 = t63;

    // 0x141146a99: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2828;

    // 0x141146aa4: add r8, rax
    r8 = v5279;

    // 0x141146ab1: sub r10, r8
    r10 = v5816;

    // 0x141146abf: xor r11, r9
    r11 = t64;

    // 0x141146acf: sete r12b
    r12 = t65;

    // 0x141146ae1: mov rbx, rsi
    rbx = v5643;

    // 0x141146ae4: xor rbx, r11
    rbx = t66;

    // 0x141146ae7: imul rbx, r11
    rbx = t67;

    // 0x141146aeb: mov rcx, rbx
    rcx = v5877;

    // 0x141146aee: shr rcx, 0x3c
    rcx = t68;

    // 0x141146af2: mov r14, rbx
    r14 = v5877;

    // 0x141146af5: shr r14, 0x20
    r14 = t69;

    // 0x141146af9: shr r14, cl
    r14 = t70;

    // 0x141146afc: xor r14, rbx
    r14 = t71;

    // 0x141146aff: imul r14, r11
    r14 = t72;

    // 0x141146b03: xor r14, r9
    r14 = t73;

    // 0x141146b13: sete r15b
    r15 = t74;

    // 0x141146b25: mov rbx, rsi
    rbx = v5643;

    // 0x141146b28: xor rbx, r11
    rbx = t75;

    // 0x141146b2b: imul rbx, r11
    rbx = t76;

    // 0x141146b2f: mov rcx, rbx
    rcx = v5951;

    // 0x141146b32: shr rcx, 0x3c
    rcx = t77;

    // 0x141146b36: mov r14, rbx
    r14 = v5951;

    // 0x141146b39: shr r14, 0x20
    r14 = t78;

    // 0x141146b3d: shr r14, cl
    r14 = t79;

    // 0x141146b40: xor r14, rbx
    r14 = t80;

    // 0x141146b43: imul r14, r11
    r14 = t81;

    // 0x141146b47: xor r14, r9
    r14 = t82;

    // 0x141146b57: sete r14b
    r14 = t83;

    // 0x141146b69: xor rsi, r11
    rsi = t84;

    // 0x141146b6c: imul rsi, r11
    rsi = t85;

    // 0x141146b70: mov rcx, rsi
    rcx = v6023;

    // 0x141146b73: shr rcx, 0x3c
    rcx = t86;

    // 0x141146b77: mov rbx, rsi
    rbx = v6023;

    // 0x141146b7a: shr rbx, 0x20
    rbx = t87;

    // 0x141146b7e: shr rbx, cl
    rbx = t88;

    // 0x141146b81: xor rbx, rsi
    rbx = t89;

    // 0x141146b84: imul rbx, r11
    rbx = t90;

    // 0x141146b88: xor rbx, r9
    rbx = t91;

    // 0x141146b92: mov rcx, rbx
    rcx = v6063;

    // 0x141146b95: sub rcx, rax
    rcx = v6081;

    // 0x141146b98: sub rcx, rdx
    rcx = v6083;

    // 0x141146b9b: sub rcx, rdi
    rcx = v6091;

    // 0x141146b9e: sub rcx, r10
    rcx = v6099;

    // 0x141146bab: add rax, rcx
    rax = t92;

    // 0x141146bae: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141146bb9: add r8, rcx
    r8 = v6125;

    // 0x141146bbc: add r8, r10
    r8 = v6138;

    // 0x141146bcc: and r15b, r12b
    r15 = t93;

    // 0x141146bcf: and r15b, r14b
    r15 = t94;

    // 0x141146bd2: movzx ecx, r15b
    rcx = t95;

    // 0x141146bdd: mov rbx, rcx
    rbx = v6182;

    // 0x141146be7: add rdx, rax
    rdx = v6156;

    // 0x141146bfb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x141146c04: mov r10, rdx
    r10 = v6227;

    // 0x141146c0d: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x141146c11: mov rsi, rdx
    rsi = v6255;

    // 0x141146c14: mov r8, rdx
    r8 = v6255;

    // 0x141146c17: shr rsi, cl
    rsi = t96;

    // 0x141146c1a: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x141146c1e: mov rcx, r11
    rcx = v6268;

    // 0x141146c24: mov rdx, rcx
    rdx = v6272;

    // 0x141146c38: mov rcx, rdi
    rcx = v6293;

    // 0x141146c3e: mov r9, rcx
    r9 = v6297;

    // 0x141146c44: add rsi, r9
    rsi = t97;

    // 0x141146c4f: add rdx, r8
    rdx = t98;

    // 0x141146c52: sub rdx, rsi
    rdx = v6335;

    // 0x141146c55: add rdx, rdi
    rdx = t99;

    // 0x141146c62: imul rdi, r8
    rdi = t100;

    // 0x141146c66: mov r14, r8
    r14 = v6259;

    // 0x141146c6d: add rdi, r9
    rdi = t101;

    // 0x141146c7a: imul r8, r14
    r8 = t102;

    // 0x141146c7e: add r8, r9
    r8 = t103;

    // 0x141146c81: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x141146c88: sub r9, r11
    r9 = t104;

    // 0x141146c92: add rcx, r9
    rcx = t105;

    // 0x141146c95: sub rcx, rsi
    rcx = v6421;

    // 0x141146c98: sub rdi, rsi
    rdi = v6378;

    // 0x141146c9b: sub r8, rsi
    r8 = v6392;

    // 0x141146ca1: add rax, rsi
    rax = v6453;

    // 0x141146ca4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5116;

    // 0x141146cac: sub rcx, rsi
    rcx = v6429;

    // 0x141146caf: sub rdx, rsi
    rdx = v6351;

    // 0x141146cb2: sub rdi, rsi
    rdi = v6437;

    // 0x141146cb5: sub r8, rsi
    r8 = v6445;

    // 0x141146cb8: add rax, rsi
    rax = v6461;

    // 0x141146cc0: sub rdx, rcx
    rdx = v6483;

    // 0x141146cc3: sub rdi, rcx
    rdi = v6491;

    // 0x141146cc6: sub r8, rcx
    r8 = v6499;

    // 0x141146cc9: add rax, rcx
    rax = v6507;

    // 0x141146cd1: sub rdi, rdx
    rdi = v6527;

    // 0x141146cd4: sub r8, rdx
    r8 = v6535;

    // 0x141146cd7: add rax, rdx
    rax = v6543;

    // 0x141146cdf: sub r8, rdi
    r8 = v6563;

    // 0x141146ce2: add rax, rdi
    rax = v6571;

    // 0x141146cf6: add rcx, r8
    rcx = v6601;

    // 0x141146d0d: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x141146d17: mov eax, r9d
    rax = t106;

    // 0x141146d1a: and eax, r11d
    rax = t107;

    // 0x141146d22: mov edx, r9d
    rdx = t108;

    // 0x141146d25: and edx, esi
    rdx = t109;

    // 0x141146d27: add edx, edx
    rdx = t110;

    // 0x141146d29: add esi, r9d
    rsi = t111;

    // 0x141146d2c: and esi, r11d
    rsi = t112;

    // 0x141146d2f: neg edx
    rdx = t113;

    // 0x141146d31: lea edi, [r9 + rdx]
    rdi = t114;

    // 0x141146d35: add edi, 0xf5e36
    rdi = t115;

    // 0x141146d3b: and edi, r11d
    rdi = t116;

    // 0x141146d3e: mov rdx, r9
    rdx = v6641;

    // 0x141146d41: shr rdx, 0x15
    rdx = t117;

    // 0x141146d45: mov r12d, edx
    r12 = t118;

    // 0x141146d48: and r12d, r11d
    r12 = t119;

    // 0x141146d4b: mov r15, r9
    r15 = v6641;

    // 0x141146d4e: shr r15, 0x14
    r15 = t120;

    // 0x141146d52: and r15d, 0x10d614
    r15 = t121;

    // 0x141146d5e: seta r10b
    r10 = t122;

    // 0x141146d64: adc edx, 0x186b0a
    rdx = t123;

    // 0x141146d6a: mov eax, edx
    rax = t123;

    // 0x141146d6c: sub eax, r15d
    rax = t124;

    // 0x141146d6f: sub eax, r10d
    rax = t125;

    // 0x141146d72: mov r14d, eax
    r14 = t125;

    // 0x141146d75: shl rax, 0x15
    rax = t126;

    // 0x141146d79: or rdi, rax
    rdi = t127;

    // 0x141146d7c: and r14d, r11d
    r14 = t128;

    // 0x141146d7f: mov rsi, r9
    rsi = v6641;

    // 0x141146d82: shr rsi, 0x2a
    rsi = t129;

    // 0x141146d86: mov eax, esi
    rax = t130;

    // 0x141146d88: and eax, r11d
    rax = t131;

    // 0x141146d8e: mov rax, r9
    rax = v6641;

    // 0x141146d91: shr rax, 0x29
    rax = t132;

    // 0x141146d95: and eax, 0x17c715
    rax = t133;

    // 0x141146d9a: and edx, r11d
    rdx = t134;

    // 0x141146da3: seta r8b
    r8 = t135;

    // 0x141146da7: or r15d, r10d
    r15 = t136;

    // 0x141146daa: neg r15d
    r15 = t137;

    // 0x141146db7: sete r14b
    r14 = t138;

    // 0x141146dbb: mov r15d, r14d
    r15 = t139;

    // 0x141146dbe: and r15d, r10d
    r15 = t140;

    // 0x141146dc1: or r15d, r8d
    r15 = t141;

    // 0x141146dda: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141146de8: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141146df3: mov edx, dword ptr [r13 + 0x158]
    rdx = t142;

    // 0x141146e1d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2882;

    // 0x141146e26: mov r12, qword ptr [rbp - 0x98]
    r12 = v2982;

    // 0x141146e32: mov r12, qword ptr [rbp - 0x90]
    r12 = v3024;

    // 0x141146e3e: adc esi, 0x1be38a
    rsi = t143;

    // 0x141146e44: mov r12, qword ptr [rbp - 0x88]
    r12 = v3066;

    // 0x141146e54: mov r12d, esi
    r12 = t143;

    // 0x141146e57: sub r12d, eax
    r12 = t144;

    // 0x141146e5a: sub r12d, r15d
    r12 = t145;

    // 0x141146e5d: mov r13d, r12d
    r13 = t145;

    // 0x141146e60: shl r12, 0x2a
    r12 = t146;

    // 0x141146e6e: and rdi, rcx
    rdi = t147;

    // 0x141146e71: or rdi, r12
    rdi = t148;

    // 0x141146e74: mov r12, r9
    r12 = v6641;

    // 0x141146e77: shr r12, 0x3e
    r12 = t149;

    // 0x141146e7b: mov rcx, r9
    rcx = v6641;

    // 0x141146e7e: shr rcx, 0x3f
    rcx = t150;

    // 0x141146e82: xor ecx, r12d
    rcx = t151;

    // 0x141146e85: and r13d, r11d
    r13 = t152;

    // 0x141146e88: and esi, r11d
    rsi = t153;

    // 0x141146e8e: seta r12b
    r12 = t154;

    // 0x141146e92: xor r12b, cl
    r12 = t155;

    // 0x141146e98: seta cl
    rcx = t156;

    // 0x141146e9b: and r14b, r10b
    r14 = t157;

    // 0x141146e9e: or r8b, r14b
    r8 = t158;

    // 0x141146ea1: add r15d, eax
    r15 = t159;

    // 0x141146ea4: neg r15d
    r15 = t160;

    // 0x141146eae: sete al
    rax = t161;

    // 0x141146eb1: and al, r8b
    rax = t162;

    // 0x141146eb4: or al, cl
    rax = t163;

    // 0x141146eb6: xor al, r12b
    rax = t164;

    // 0x141146eb9: movzx ecx, al
    rcx = t165;

    // 0x141146ebc: shl rcx, 0x3f
    rcx = t166;

    // 0x141146ec0: btr rdi, 0x3f
    rdi = t167;

    // 0x141146ec5: mov rax, qword ptr [rbp - 0xc0]
    rax = v6272;

    // 0x141146edd: add rdi, r8
    rdi = t168;

    // 0x141146ee0: add rdi, rcx
    rdi = t169;

    // 0x141146ee8: add rax, r9
    rax = t170;

    // 0x141146eeb: sub rax, rdi
    rax = v7336;

    // 0x141146eee: add rax, rsi
    rax = t171;

    // 0x141146efb: imul rsi, r9
    rsi = t172;

    // 0x141146eff: add rdx, r8
    rdx = t173;

    // 0x141146f02: add rsi, r8
    rsi = t174;

    // 0x141146f05: sub rdx, rdi
    rdx = v7366;

    // 0x141146f08: sub rsi, rdi
    rsi = v7374;

    // 0x141146f0b: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x141146f12: add rbx, rdi
    rbx = v7400;

    // 0x141146f15: mov rcx, rax
    rcx = v7352;

    // 0x141146f1d: sub rdx, rcx
    rdx = v7382;

    // 0x141146f20: sub rax, rcx
    rax = v7352;

    // 0x141146f23: sub rsi, rcx
    rsi = v7390;

    // 0x141146f26: add rbx, rcx
    rbx = v7408;

    // 0x141146f2e: sub rax, rdx
    rax = v7430;

    // 0x141146f31: sub rsi, rdx
    rsi = v7438;

    // 0x141146f34: add rbx, rdx
    rbx = v7446;

    // 0x141146f37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5775;

    // 0x141146f3b: or rcx, qword ptr [rbp - 0x78]
    rcx = v5826;

    // 0x141146f4a: sub rsi, rax
    rsi = v7466;

    // 0x141146f4d: add rbx, rax
    rbx = v7474;

    // 0x141146f5d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6182;

    // 0x141146f68: add rax, rsi
    rax = v7524;

    // 0x141146f72: mov r15, qword ptr [rbp - 0x30]
    r15 = v6987;

    // 0x141146f76: mov ecx, r15d
    rcx = t175;

    // 0x141146f79: mov r13, qword ptr [rbp - 0x38]
    r13 = v6259;

    // 0x141146f7d: or ecx, r13d
    rcx = t176;

    // 0x141146f80: lea ebx, [r15 + r13]
    rbx = t177;

    // 0x141146f84: mov eax, ebx
    rax = t177;

    // 0x141146f86: sub ebx, ecx
    rbx = t178;

    // 0x141146f9a: add rsi, r8
    rsi = v7398;

    // 0x141146fb6: mov esi, r15d
    rsi = t179;

    // 0x141146fbe: and esi, ecx
    rsi = t180;

    // 0x141146fc0: and eax, ecx
    rax = t181;

    // 0x141146fc2: and ebx, ecx
    rbx = t182;

    // 0x141146fca: mov rcx, r13
    rcx = v7562;

    // 0x141146fcd: shr rcx, 0x15
    rcx = t183;

    // 0x141146fd1: mov r12, r15
    r12 = v7557;

    // 0x141146fd4: shr r12, 0x15
    r12 = t184;

    // 0x141146fd8: mov edx, r12d
    rdx = t185;

    // 0x141146fdb: and edx, r14d
    rdx = t186;

    // 0x141146fde: lea r8d, [r12 + rcx]
    r8 = t187;

    // 0x141146fe2: or r12d, ecx
    r12 = t188;

    // 0x141146fea: seta r9b
    r9 = t189;

    // 0x141146ff2: seta dil
    rdi = t190;

    // 0x141146ff9: add r8d, r9d
    r8 = t191;

    // 0x141146ffc: mov r10d, r9d
    r10 = t192;

    // 0x141146fff: mov esi, r8d
    rsi = t191;

    // 0x141147002: sub r8d, r12d
    r8 = t193;

    // 0x141147005: sub r8d, edi
    r8 = t194;

    // 0x141147008: mov edi, r8d
    rdi = t194;

    // 0x14114700b: shl r8, 0x15
    r8 = t195;

    // 0x14114700f: or rbx, r8
    rbx = t196;

    // 0x141147012: and esi, r14d
    rsi = t197;

    // 0x141147015: and edi, r14d
    rdi = t198;

    // 0x141147018: shr r13, 0x2a
    r13 = t199;

    // 0x14114701c: shr r15, 0x2a
    r15 = t200;

    // 0x141147020: mov eax, r15d
    rax = t201;

    // 0x141147023: and eax, r14d
    rax = t202;

    // 0x141147029: lea eax, [r15 + r13]
    rax = t203;

    // 0x14114702d: or r15d, r13d
    r15 = t204;

    // 0x141147035: seta r9b
    r9 = t205;

    // 0x141147040: add ecx, r10d
    rcx = t206;

    // 0x14114704c: sete r8b
    r8 = t207;

    // 0x141147050: mov edx, r8d
    rdx = t208;

    // 0x141147053: and edx, r10d
    rdx = t209;

    // 0x141147056: or edx, r9d
    rdx = t210;

    // 0x14114705e: seta r11b
    r11 = t211;

    // 0x14114706c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3353;

    // 0x141147073: mov r10, qword ptr [rbp - 0x108]
    r10 = v4338;

    // 0x14114707e: mov ecx, dword ptr [rbp - 0x20]
    rcx = t212;

    // 0x141147081: add r12d, ecx
    r12 = t213;

    // 0x141147084: neg r12d
    r12 = t214;

    // 0x141147090: sete sil
    rsi = t215;

    // 0x14114709e: and rbx, rdi
    rbx = t216;

    // 0x1411470a1: mov r12d, esi
    r12 = t217;

    // 0x1411470a4: and r12d, ecx
    r12 = t218;

    // 0x1411470a7: or r12d, r11d
    r12 = t219;

    // 0x1411470aa: add eax, edx
    rax = t220;

    // 0x1411470ac: mov edi, eax
    rdi = t220;

    // 0x1411470ae: and edi, r14d
    rdi = t221;

    // 0x1411470b1: sub eax, r15d
    rax = t222;

    // 0x1411470b4: sub eax, r12d
    rax = t223;

    // 0x1411470b7: and r14d, eax
    r14 = t224;

    // 0x1411470ba: shl rax, 0x2a
    rax = t225;

    // 0x1411470be: or rbx, rax
    rbx = t226;

    // 0x1411470c1: mov rax, qword ptr [rbp - 0x30]
    rax = v6987;

    // 0x1411470c5: shr rax, 0x3f
    rax = t227;

    // 0x1411470c9: mov r10, qword ptr [rbp - 0x38]
    r10 = v6259;

    // 0x1411470cd: shr r10, 0x3f
    r10 = t228;

    // 0x1411470d1: mov ecx, r10d
    rcx = t229;

    // 0x1411470d4: xor cl, al
    rcx = t230;

    // 0x1411470d6: or r10b, al
    r10 = t231;

    // 0x1411470d9: xor r10b, cl
    r10 = t232;

    // 0x1411470dc: mov rcx, r10
    rcx = v8115;

    // 0x1411470e2: seta r10b
    r10 = t233;

    // 0x1411470e6: and r8b, byte ptr [rbp - 0xac]
    r8 = t234;

    // 0x1411470ed: or r9b, r8b
    r9 = t235;

    // 0x1411470f0: add edx, r13d
    rdx = t236;

    // 0x1411470f9: sete al
    rax = t237;

    // 0x1411470fc: and al, r9b
    rax = t238;

    // 0x1411470ff: or al, r10b
    rax = t239;

    // 0x141147102: xor al, cl
    rax = t240;

    // 0x141147107: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6206;

    // 0x14114710e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x141147115: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6613;

    // 0x141147120: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7538;

    // 0x14114712b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7596;

    // 0x141147136: seta cl
    rcx = t241;

    // 0x141147139: and sil, byte ptr [rbp - 0x20]
    rsi = t242;

    // 0x14114713d: or r11b, sil
    r11 = t243;

    // 0x141147140: add r12d, r15d
    r12 = t244;

    // 0x141147143: neg r12d
    r12 = t245;

    // 0x14114714d: sete dl
    rdx = t246;

    // 0x141147150: and dl, r11b
    rdx = t247;

    // 0x141147153: or dl, cl
    rdx = t248;

    // 0x141147155: xor dl, al
    rdx = t249;

    // 0x141147157: movzx eax, dl
    rax = t250;

    // 0x14114715a: shl rax, 0x3f
    rax = t251;

    // 0x14114715e: btr rbx, 0x3f
    rbx = t252;

    // 0x141147163: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7617;

    // 0x14114716a: sub rbx, rdx
    rbx = t253;

    // 0x141147177: add rbx, rcx
    rbx = t254;

    // 0x14114717a: add rbx, rax
    rbx = t255;

    // 0x14114717d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4855;

    // 0x141147185: add rbx, rdx
    rbx = v8327;

    // 0x141147188: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6974;

    // 0x14114718f: sub r10, rbx
    r10 = t256;

    // 0x141147192: add r10, rcx
    r10 = t257;

    // 0x141147195: mov r9, qword ptr [rbp - 0x50]
    r9 = v5116;

    // 0x141147199: mov rax, r9
    rax = v8387;

    // 0x1411471aa: mov r11, qword ptr [rbp - 0x28]
    r11 = v2794;

    // 0x1411471b4: sub rdx, rax
    rdx = v8406;

    // 0x1411471c4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5370;

    // 0x1411471cc: mov rdx, rsi
    rdx = v8432;

    // 0x1411471cf: mov r12, rsi
    r12 = v8432;

    // 0x1411471d2: or rdx, rdi
    rdx = v8355;

    // 0x1411471d5: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6182;

    // 0x1411471dc: or rdx, r15
    rdx = v8449;

    // 0x1411471df: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7484;

    // 0x1411471e6: or rdx, rsi
    rdx = v8458;

    // 0x1411471e9: or rsi, r15
    rsi = v8449;

    // 0x1411471ec: mov r8, r10
    r8 = v8379;

    // 0x1411471ef: sub r8, rax
    r8 = v8474;

    // 0x1411471f2: sub r8, rcx
    r8 = v8476;

    // 0x1411471f9: add rax, rbx
    rax = v8361;

    // 0x1411471fc: add rax, rcx
    rax = v8496;

    // 0x14114720c: add rcx, r8
    rcx = v8492;

    // 0x141147223: mov r8, qword ptr [rbp - 0x140]
    r8 = v3736;

    // 0x14114723e: add r8, rcx
    r8 = v8550;

    // 0x14114724b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3387;

    // 0x14114725a: add rcx, rax
    rcx = v8598;

    // 0x14114725d: mov r10, qword ptr [rbp - 0x150]
    r10 = v4248;

    // 0x141147264: sub r10, rcx
    r10 = v8610;

    // 0x14114728c: add r8, rax
    r8 = v8574;

    // 0x14114728f: sub rdi, rax
    rdi = v8632;

    // 0x141147292: sub rcx, rax
    rcx = v8640;

    // 0x141147295: sub rsi, rax
    rsi = v8648;

    // 0x141147298: mov rax, r10
    rax = v8612;

    // 0x14114729f: add r8, rax
    r8 = v8656;

    // 0x1411472a2: sub rdi, rax
    rdi = v8664;

    // 0x1411472a5: sub rcx, rax
    rcx = v8672;

    // 0x1411472a8: sub rsi, rax
    rsi = v8680;

    // 0x1411472b0: add r8, rdi
    r8 = v8694;

    // 0x1411472b3: sub rcx, rdi
    rcx = v8710;

    // 0x1411472b6: sub rsi, rdi
    rsi = v8718;

    // 0x1411472be: add r8, rcx
    r8 = v8730;

    // 0x1411472c1: sub rsi, rcx
    rsi = v8746;

    // 0x1411472c8: add rsi, r8
    rsi = v8758;

    // 0x1411472df: mov rdi, r11
    rdi = v8397;

    // 0x1411472ec: mov rcx, r13
    rcx = v8808;

    // 0x1411472f6: mov rsi, rax
    rsi = v8799;

    // 0x1411472fd: mov rax, qword ptr [rbp - 0x100]
    rax = v6402;

    // 0x141147304: add rax, rcx
    rax = t258;

    // 0x141147307: or rdx, r9
    rdx = v8387;

    // 0x141147323: add rdx, rax
    rdx = v8875;

    // 0x141147337: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7016;

    // 0x14114733e: mov rcx, r15
    rcx = v8915;

    // 0x14114734f: mov rax, r15
    rax = v8915;

    // 0x141147359: add rdx, rcx
    rdx = v8919;

    // 0x14114735c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7003;

    // 0x141147367: add r11, rdx
    r11 = v8943;

    // 0x141147379: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3235;

    // 0x141147384: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3144;

    // 0x14114738b: or rdx, rcx
    rdx = v9006;

    // 0x14114738e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4895;

    // 0x141147395: or rcx, rdx
    rcx = t259;

    // 0x141147398: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5097;

    // 0x14114739f: or rdx, rcx
    rdx = t260;

    // 0x1411473a2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4982;

    // 0x1411473a9: or rcx, rdx
    rcx = t261;

    // 0x1411473ac: or rax, rcx
    rax = v9035;

    // 0x1411473af: mov rcx, rax
    rcx = v9042;

    // 0x1411473b5: mov r10, rax
    r10 = v9051;

    // 0x1411473b8: mov r9, rdx
    r9 = v9052;

    // 0x1411473bf: add r9, rcx
    r9 = v9060;

    // 0x1411473cc: mov rcx, rax
    rcx = v9051;

    // 0x1411473e0: mov rbx, rax
    rbx = v9082;

    // 0x1411473e3: mov rsi, rdx
    rsi = v9083;

    // 0x1411473e6: add rsi, rcx
    rsi = v9076;

    // 0x1411473e9: mov rax, r9
    rax = v9064;

    // 0x1411473f0: add rsi, rax
    rsi = v9101;

    // 0x1411473f3: add rbx, qword ptr [rbp - 0x20]
    rbx = v8927;

    // 0x141147404: mov rax, r15
    rax = v8915;

    // 0x14114740a: mov r8, rax
    r8 = v9133;

    // 0x141147411: add rdx, r12
    rdx = v9140;

    // 0x141147418: mov r15, r14
    r15 = v8951;

    // 0x14114741b: add rcx, rdx
    rcx = v9144;

    // 0x14114743a: mov rax, r10
    rax = v9056;

    // 0x141147440: mov r11, rax
    r11 = v9180;

    // 0x141147443: mov r10, rdx
    r10 = v9181;

    // 0x141147446: add r10, r14
    r10 = v9174;

    // 0x141147449: add r10, r9
    r10 = v9168;

    // 0x14114744c: mov rax, qword ptr [rbp - 0x70]
    rax = v2828;

    // 0x141147452: add r8, qword ptr [rbp - 0xe0]
    r8 = v2915;

    // 0x141147460: add r8, r11
    r8 = v9214;

    // 0x14114746e: add rbx, r8
    rbx = v9250;

    // 0x141147474: mov dl, byte ptr [rbp - 1]
    rdx = t262;

    // 0x141147477: and dl, byte ptr [rbp - 2]
    rdx = t263;

    // 0x14114747a: and dl, byte ptr [rbp - 4]
    rdx = t264;

    // 0x14114747d: movzx edi, dl
    rdi = t265;

    // 0x141147482: mov rax, qword ptr [rbp - 0xb8]
    rax = v7016;

    // 0x141147496: add rdx, r12
    rdx = v9140;

    // 0x141147499: mov r9, r15
    r9 = v9156;

    // 0x1411474a0: add r9, rdx
    r9 = v9306;

    // 0x1411474a3: add rax, r11
    rax = v9185;

    // 0x1411474a9: sub rax, r8
    rax = v9328;

    // 0x1411474ac: sbb r9, rcx
    r9 = v9336;

    // 0x1411474b7: add rax, rbx
    rax = v9254;

    // 0x1411474bd: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1411474cf: mov rax, qword ptr [rbp - 0xc0]
    rax = v6272;

    // 0x1411474d6: mov r8, qword ptr [rbp - 0x30]
    r8 = v8799;

    // 0x1411474dd: mov r10, qword ptr [rbp - 0x138]
    r10 = v4770;

    // 0x1411474e4: add r13, r10
    r13 = t266;

    // 0x1411474e7: add r13, rax
    r13 = t267;

    // 0x141147506: add r11, rdx
    r11 = v9444;

    // 0x141147509: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4855;

    // 0x141147511: sub rdx, r11
    rdx = v9440;

    // 0x14114751e: add rcx, rdx
    rcx = v9468;

    // 0x141147521: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5116;

    // 0x141147529: or rsi, rdi
    rsi = v9454;

    // 0x14114753e: add r8, rsi
    r8 = v9410;

    // 0x141147551: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8812;

    // 0x141147563: imul rdi, r10
    rdi = t268;

    // 0x141147571: imul r9, r10
    r9 = t269;

    // 0x141147575: add rdi, rbx
    rdi = t270;

    // 0x141147578: add r9, rbx
    r9 = t271;

    // 0x14114757b: mov r10, qword ptr [rbp - 0x60]
    r10 = v5370;

    // 0x141147583: sub r13, r8
    r13 = v9430;

    // 0x141147586: sub r13, rsi
    r13 = v9574;

    // 0x141147589: sub rdi, r8
    rdi = v9552;

    // 0x14114758c: sub rdi, rsi
    rdi = v9590;

    // 0x14114758f: sub r9, r8
    r9 = v9560;

    // 0x141147592: sub r9, rsi
    r9 = v9606;

    // 0x141147595: add rsi, qword ptr [rbp - 0x40]
    rsi = v8875;

    // 0x141147599: add rsi, r8
    rsi = v9622;

    // 0x14114759c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5775;

    // 0x1411475a4: sub rdi, r13
    rdi = v9598;

    // 0x1411475a7: sub r9, r13
    r9 = v9614;

    // 0x1411475aa: add rsi, r13
    rsi = v9630;

    // 0x1411475ad: mov r14, qword ptr [rbp - 0x78]
    r14 = v5826;

    // 0x1411475b5: sub r9, rdi
    r9 = v9652;

    // 0x1411475b8: add rsi, rdi
    rsi = v9660;

    // 0x1411475bb: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6182;

    // 0x1411475c6: add rsi, r9
    rsi = v9682;

    // 0x1411475c9: mov rax, r15
    rax = v9384;

    // 0x1411475d3: mov r9, qword ptr [rbp - 0x160]
    r9 = v5187;

    // 0x1411475da: mov r12, qword ptr [rbp - 0x110]
    r12 = v6125;

    // 0x1411475e1: lea rsi, [r12 + r9]
    rsi = t272;

    // 0x1411475ef: sub rdi, rsi
    rdi = t273;

    // 0x1411475f6: add r9, rdi
    r9 = v9717;

    // 0x141147603: sub r8, r9
    r8 = t274;

    // 0x141147606: mov r15, qword ptr [rbp - 0x118]
    r15 = v6063;

    // 0x14114760d: sub r15, r9
    r15 = t275;

    // 0x141147614: sub r15, r8
    r15 = v9757;

    // 0x141147621: add r9, r15
    r9 = t276;

    // 0x141147624: add rdi, rsi
    rdi = v9721;

    // 0x141147627: add rdi, r8
    rdi = v9787;

    // 0x141147634: add rsi, rdi
    rsi = t277;

    // 0x14114763b: add rsi, r9
    rsi = v9805;

    // 0x141147660: mov r12, rax
    r12 = v9704;

    // 0x141147675: sub rdx, rcx
    rdx = v9460;

    // 0x141147682: add rdi, rdx
    rdi = v9881;

    // 0x141147689: sub rdx, rdi
    rdx = v9873;

    // 0x141147696: add r8, rdx
    r8 = v9903;

    // 0x14114769d: sub rdx, r8
    rdx = v9895;

    // 0x1411476aa: add r9, rdx
    r9 = v9925;

    // 0x1411476b1: sub rdx, r9
    rdx = v9917;

    // 0x1411476be: add r10, rdx
    r10 = v9947;

    // 0x1411476c5: add rsi, qword ptr [rbp - 0x170]
    rsi = v3754;

    // 0x1411476cc: add rsi, r11
    rsi = v9961;

    // 0x1411476cf: add rsi, rcx
    rsi = v9969;

    // 0x1411476d2: add rsi, rdi
    rsi = v9977;

    // 0x1411476d5: add rsi, r8
    rsi = v9985;

    // 0x1411476d8: add rsi, r9
    rsi = v9993;

    // 0x1411476db: add rsi, r10
    rsi = v10001;

    // 0x1411476f9: pop rbp
    rbp = v2057;

    // 0x14048163a: mov rsp, r12
    rsp = v9865;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8210;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8223;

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
    r9 = v8522;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8778;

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
    rbx = v8894;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9696;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048164a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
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

    // 0x1403b2c07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a00a4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a00a60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141146106: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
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
    *(bytes<0>*)<sym> = 0x2824ead3cf78e28e;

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
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0x52;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0xe3;
    *(uint8_t*)0x7fff001fed51 = 0x5a;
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
    *(uint32_t*)0x7fff001fedb0 = 0x5facad78;

    // 0x14114624f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9980ee22e7557db;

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
    *(bytes<0>*)<sym> = 0xf9980ee22e7557dc;

    // 0x14114626e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x14114629f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd147d9a59d42d03c;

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
    *(uint8_t*)0x7fff001fee0f = 0x1b;
    *(uint8_t*)0x7fff001fee0e = 0x68;
    *(uint8_t*)0x7fff001fee0d = 0xa;
    *(uint8_t*)0x7fff001fee0c = 0x3;
    *(uint8_t*)0x7fff001fee0b = 0xa0;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0xda;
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
    *(uint8_t*)0x7fff001fed2f = 0x1c;
    *(uint8_t*)0x7fff001fed2e = 0x18;
    *(uint8_t*)0x7fff001fed2d = 0xdc;
    *(uint8_t*)0x7fff001fed2c = 0x85;
    *(uint8_t*)0x7fff001fed2b = 0x17;
    *(uint8_t*)0x7fff001fed2a = 0xcf;
    *(uint8_t*)0x7fff001fed29 = 0x9c;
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
    *(uint8_t*)0x7fff001fecff = t362;
    *(uint8_t*)0x7fff001fecfe = t363;
    *(uint8_t*)0x7fff001fecfd = t364;
    *(uint8_t*)0x7fff001fecfc = t365;
    *(uint8_t*)0x7fff001fecfb = t366;
    *(uint8_t*)0x7fff001fecfa = t367;
    *(uint8_t*)0x7fff001fecf9 = t368;
    *(uint64_t*)0x7fff001fecf8 = v4770;

    // 0x141146845: cmp r9, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x14114684c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5097;

    // 0x141146864: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5116;

    // 0x141146897: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t370;
    *(uint8_t*)0x7fff001fecd6 = t371;
    *(uint8_t*)0x7fff001fecd5 = t372;
    *(uint8_t*)0x7fff001fecd4 = t373;
    *(uint8_t*)0x7fff001fecd3 = t374;
    *(uint8_t*)0x7fff001fecd2 = t375;
    *(uint8_t*)0x7fff001fecd1 = t376;
    *(uint64_t*)0x7fff001fecd0 = v5187;

    // 0x141146933: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5370;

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
    *(uint64_t*)0x7fff001fece8 = v5607;

    // 0x141146a91: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5775;

    // 0x141146ab7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5826;

    // 0x141146acc: cmp r11, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x141146ad3: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t378;
    *(uint8_t*)0x7fff001fee2c = t378;

    // 0x141146b10: cmp r14, rcx
    *(bytes<0>*)<sym> = t379;

    // 0x141146b17: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2e = t380;

    // 0x141146b54: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x141146b5b: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t382;
    *(uint8_t*)0x7fff001fee2f = t382;

    // 0x141146b8b: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t383;
    *(uint8_t*)0x7fff001fed1e = t384;
    *(uint8_t*)0x7fff001fed1d = t385;
    *(uint8_t*)0x7fff001fed1c = t386;
    *(uint8_t*)0x7fff001fed1b = t387;
    *(uint8_t*)0x7fff001fed1a = t388;
    *(uint8_t*)0x7fff001fed19 = t389;
    *(uint64_t*)0x7fff001fed18 = v6063;

    // 0x141146bb2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa3;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0xd9;
    *(uint8_t*)0x7fff001fed24 = 0x79;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xd2;
    *(uint64_t*)0x7fff001fed20 = v6125;

    // 0x141146bd2: movzx ecx, r15b
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x141146be0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6182;

    // 0x141146bea: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x34;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0xc5;
    *(uint8_t*)0x7fff001fed6c = 0x50;
    *(uint8_t*)0x7fff001fed6b = 0x1e;
    *(uint8_t*)0x7fff001fed6a = 0x57;
    *(uint8_t*)0x7fff001fed69 = 0x1d;
    *(uint64_t*)0x7fff001fed68 = v6206;

    // 0x141146c27: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v6272;

    // 0x141146c69: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v6259;

    // 0x141146c8b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t399;
    *(uint8_t*)0x7fff001fed36 = t400;
    *(uint8_t*)0x7fff001fed35 = t401;
    *(uint8_t*)0x7fff001fed34 = t402;
    *(uint8_t*)0x7fff001fed33 = t403;
    *(uint8_t*)0x7fff001fed32 = t404;
    *(uint8_t*)0x7fff001fed31 = t405;
    *(uint64_t*)0x7fff001fed30 = v6402;

    // 0x141146cf9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v6613;

    // 0x141146d17: mov eax, r9d
    *(bytes<0>*)<sym> = t406;

    // 0x141146d1a: and eax, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x141146d22: mov edx, r9d
    *(bytes<0>*)<sym> = t406;

    // 0x141146d25: and edx, esi
    *(bytes<0>*)<sym> = t408;

    // 0x141146d27: add edx, edx
    *(bytes<0>*)<sym> = t409;

    // 0x141146d29: add esi, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x141146d2c: and esi, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x141146d2f: neg edx
    *(bytes<0>*)<sym> = t412;

    // 0x141146d31: lea edi, [r9 + rdx]
    *(bytes<0>*)<sym> = t413;

    // 0x141146d35: add edi, 0xf5e36
    *(bytes<0>*)<sym> = t414;

    // 0x141146d3b: and edi, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x141146d45: mov r12d, edx
    *(bytes<0>*)<sym> = t416;

    // 0x141146d48: and r12d, r11d
    *(bytes<0>*)<sym> = t417;

    // 0x141146d52: and r15d, 0x10d614
    *(bytes<0>*)<sym> = t418;

    // 0x141146d5c: cmp edi, esi
    *(bytes<0>*)<sym> = t419;

    // 0x141146d62: cmp esi, eax
    *(bytes<0>*)<sym> = t420;

    // 0x141146d64: adc edx, 0x186b0a
    *(bytes<0>*)<sym> = t421;

    // 0x141146d6c: sub eax, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x141146d6f: sub eax, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x141146d7c: and r14d, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x141146d86: mov eax, esi
    *(bytes<0>*)<sym> = t425;

    // 0x141146d88: and eax, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141146d8b: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint32_t*)0x7fff001fee1c = v6851;

    // 0x141146d95: and eax, 0x17c715
    *(bytes<0>*)<sym> = t431;

    // 0x141146d9a: and edx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x141146da0: cmp r14d, edx
    *(bytes<0>*)<sym> = t433;

    // 0x141146da7: or r15d, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x141146daa: neg r15d
    *(bytes<0>*)<sym> = t435;

    // 0x141146db0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t436;

    // 0x141146dbb: mov r15d, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x141146dbe: and r15d, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x141146dc1: or r15d, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x141146dc4: cmp edx, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x141146de1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t441;
    *(uint8_t*)0x7fff001fed4e = t442;
    *(uint8_t*)0x7fff001fed4d = t443;
    *(uint8_t*)0x7fff001fed4c = t444;
    *(uint8_t*)0x7fff001fed4b = t445;
    *(uint8_t*)0x7fff001fed4a = t446;
    *(uint8_t*)0x7fff001fed49 = t447;
    *(uint64_t*)0x7fff001fed48 = v6974;

    // 0x141146def: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v6987;

    // 0x141146df3: mov edx, dword ptr [r13 + 0x158]
    *(bytes<0>*)<sym> = t455;

    // 0x141146e01: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7003;

    // 0x141146e0f: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7016;

    // 0x141146e39: movups xmmword ptr [r12 + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0xec;
    *(uint8_t*)0x7fff001fecb6 = 0xa9;
    *(uint8_t*)0x7fff001fecb5 = 0x38;
    *(uint8_t*)0x7fff001fecb4 = 0x52;
    *(uint8_t*)0x7fff001fecb3 = 0x8;
    *(uint8_t*)0x7fff001fecb2 = 0xe3;
    *(uint128_t*)0x7fff001fecb0 = 0xeca9385208e35a98;

    // 0x141146e3e: adc esi, 0x1be38a
    *(bytes<0>*)<sym> = t456;

    // 0x141146e4f: mov word ptr [r12 + rcx], r13w
    *(uint8_t*)0x7fff001fecb1 = 0xad;
    *(uint16_t*)0x7fff001fecb0 = 0xad78;

    // 0x141146e57: sub r12d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x141146e5a: sub r12d, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x141146e82: xor ecx, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x141146e85: and r13d, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x141146e88: and esi, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x141146e8b: cmp dword ptr [rbp - 0x14], esi
    *(bytes<0>*)<sym> = t462;

    // 0x141146e95: cmp r13d, esi
    *(bytes<0>*)<sym> = t463;

    // 0x141146ea1: add r15d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x141146ea4: neg r15d
    *(bytes<0>*)<sym> = t465;

    // 0x141146ea7: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t466;

    // 0x141146eb9: movzx ecx, al
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x141146f3f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7484;

    // 0x141146f6b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7538;

    // 0x141146f76: mov ecx, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x141146f7d: or ecx, r13d
    *(bytes<0>*)<sym> = t470;

    // 0x141146f80: lea ebx, [r15 + r13]
    *(bytes<0>*)<sym> = t471;

    // 0x141146f86: sub ebx, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x141146f9d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7596;

    // 0x141146faf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x3f;
    *(uint8_t*)0x7fff001fedae = 0x1c;
    *(uint8_t*)0x7fff001fedad = 0x83;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x34;
    *(uint8_t*)0x7fff001fedaa = 0xda;
    *(uint8_t*)0x7fff001feda9 = 0x8c;
    *(uint64_t*)0x7fff001feda8 = v7617;

    // 0x141146fb6: mov esi, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x141146fbe: and esi, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x141146fc0: and eax, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x141146fc2: and ebx, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x141146fd8: mov edx, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x141146fdb: and edx, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x141146fde: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t478;

    // 0x141146fe2: or r12d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141146fe8: cmp esi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x141146ff0: cmp ebx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x141146ff6: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = t482;

    // 0x141146ff9: add r8d, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x141146ffc: mov r10d, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x141147002: sub r8d, r12d
    *(bytes<0>*)<sym> = t485;

    // 0x141147005: sub r8d, edi
    *(bytes<0>*)<sym> = t486;

    // 0x141147012: and esi, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x141147015: and edi, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x141147020: mov eax, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x141147023: and eax, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x141147026: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint32_t*)0x7fff001fee1c = v7828;

    // 0x141147029: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t495;

    // 0x14114702d: or r15d, r13d
    *(bytes<0>*)<sym> = t496;

    // 0x141147033: cmp edx, esi
    *(bytes<0>*)<sym> = t497;

    // 0x141147039: mov dword ptr [rbp - 0xac], r10d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t498;
    *(uint32_t*)0x7fff001fed84 = v7756;

    // 0x141147040: add ecx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x141147046: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t500;

    // 0x141147050: mov edx, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x141147053: and edx, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x141147056: or edx, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x14114705c: cmp edi, esi
    *(bytes<0>*)<sym> = t504;

    // 0x14114707a: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v7943;

    // 0x14114707e: mov ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t482;

    // 0x141147081: add r12d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141147084: neg r12d
    *(bytes<0>*)<sym> = t506;

    // 0x141147089: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t507;

    // 0x1411470a1: mov r12d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1411470a4: and r12d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x1411470a7: or r12d, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1411470aa: add eax, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1411470ae: and edi, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x1411470b1: sub eax, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x1411470b4: sub eax, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1411470b7: and r14d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1411470d1: mov ecx, r10d
    *(bytes<0>*)<sym> = t516;

    // 0x1411470df: cmp dword ptr [rbp - 0x14], edi
    *(bytes<0>*)<sym> = t517;

    // 0x1411470f0: add edx, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x1411470f3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t519;

    // 0x141147104: cmp r14d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x141147112: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0x34;
    *(uint8_t*)0x7fff001fee46 = 0x37;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x50;
    *(uint8_t*)0x7fff001fee43 = 0x1e;
    *(uint8_t*)0x7fff001fee42 = 0x57;
    *(uint8_t*)0x7fff001fee41 = 0x1d;
    *(uint64_t*)0x7fff001fee40 = v8195;

    // 0x14114711c: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v8210;

    // 0x141147127: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v8223;

    // 0x14114712f: mov qword ptr [r14 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8236;

    // 0x141147140: add r12d, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x141147143: neg r12d
    *(bytes<0>*)<sym> = t522;

    // 0x141147146: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t523;

    // 0x141147157: movzx eax, dl
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x14114720f: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8522;

    // 0x1411472cb: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x1c;
    *(uint8_t*)0x7fff001fef36 = 0x18;
    *(uint8_t*)0x7fff001fef35 = 0xdc;
    *(uint8_t*)0x7fff001fef34 = 0x85;
    *(uint8_t*)0x7fff001fef33 = 0x17;
    *(uint8_t*)0x7fff001fef32 = 0xcf;
    *(uint8_t*)0x7fff001fef31 = 0x9c;
    *(uint64_t*)0x7fff001fef30 = v8778;

    // 0x1411472f2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xff;
    *(uint8_t*)0x7fff001fedfe = 0xff;
    *(uint8_t*)0x7fff001fedfd = 0xff;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v8812;

    // 0x1411472f9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x45;
    *(uint8_t*)0x7fff001fee06 = 0x9c;
    *(uint8_t*)0x7fff001fee05 = 0x84;
    *(uint8_t*)0x7fff001fee04 = 0x65;
    *(uint8_t*)0x7fff001fee03 = 0x5f;
    *(uint8_t*)0x7fff001fee02 = 0x1c;
    *(uint8_t*)0x7fff001fee01 = 0x21;
    *(uint64_t*)0x7fff001fee00 = v8799;

    // 0x14114731f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8875;

    // 0x141147326: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v8894;

    // 0x141147355: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8927;

    // 0x14114747d: movzx edi, dl
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1411474c1: mov qword ptr [r15 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9376;

    // 0x1411474c8: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9368;

    // 0x1411475cc: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9696;

    // 0x14114763e: mov qword ptr [rax + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t528;
    *(uint8_t*)0x7fff001fefde = t529;
    *(uint8_t*)0x7fff001fefdd = t530;
    *(uint8_t*)0x7fff001fefdc = t531;
    *(uint8_t*)0x7fff001fefdb = t532;
    *(uint8_t*)0x7fff001fefda = t533;
    *(uint8_t*)0x7fff001fefd9 = t534;
    *(uint64_t*)0x7fff001fefd8 = v9817;

    // 0x141147659: mov qword ptr [rax + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xf;
    *(uint8_t*)0x7fff001fefe6 = 0x12;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0xed;
    *(uint8_t*)0x7fff001fefe3 = 0xa2;
    *(uint8_t*)0x7fff001fefe2 = 0xaf;
    *(uint8_t*)0x7fff001fefe1 = 0xd9;
    *(uint64_t*)0x7fff001fefe0 = v9846;

    // 0x14048163d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140481642;

    // 0x14048164a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x14048164e;

    // 0x1c18dc8517cfb101: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = 0x4;
```
